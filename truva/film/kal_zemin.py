"""levha_z / levha_zg: insansız zemin. Aşamalar ayrı dosyaya yazılır (VERI/kal/z_*.npy, 4x, pencere koordinatlı).
python kal_zemin.py deniz | gemi | sur | kaya | toprak | birlestir"""
import sys, time
from kal_dalga import *; import kal_bolge as B
IC = (700, 700, 3870, 4075)
def kaydet(ad, im, x0, y0, m=None): np.save(f'{CIK}/z_{ad}.npy', im); json.dump(dict(x0=x0, y0=y0, h=im.shape[0], w=im.shape[1]), open(f'{CIK}/z_{ad}.json', 'w')); (np.save(f'{CIK}/z_{ad}_m.npy', m) if m is not None else None); print('yazıldı', ad, im.shape, flush=True)
def yukle(ad): return np.load(f'{CIK}/z_{ad}.npy'), json.load(open(f'{CIK}/z_{ad}.json'))
def kesit(M, x0, y0, x1, y1, k, kk=4):      # iç resim maskesinden (k) kk ölçeğinde pencere
    q = M[int((y0-700)*k):int((y1-700)*k), int((x0-700)*k):int((x1-700)*k)]; return cv2.resize(q.astype(np.uint8), (int((x1-x0)*kk), int((y1-y0)*kk)), interpolation=cv2.INTER_NEAREST)
def genis(m, r): return cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*int(r)+1,)*2))
def deniz():
    x0, y0, x1, y1 = 704, 1160, 1970, 1968; im = al(x0, y0, x1, y1, 4); d = B.delik(False, 2, 4); z = B.bolge(2); dl = kesit(d, x0, y0, x1, y1, 2); zz = kesit(z, x0, y0, x1, y1, 2); gm = kesit(genis(maske(np.asarray(B.GEMI, f32), 700, 700, 6340, 6750, 2), 8), x0, y0, x1, y1, 2)
    den = (zz == 1).astype(np.uint8); h = dl & genis(den, 40); kay = den & (1-dl) & (1-gm); kay = cv2.erode(kay, np.ones((17, 17), np.uint8)); h &= genis(den, 40)
    n, lab, st, _ = cv2.connectedComponentsWithStats(genis(h, 60)); o = im
    for i in sorted(range(1, n), key=lambda i: st[i, 4]):
        q = (h & (lab == i)).astype(np.uint8)
        if q.sum() < 200: continue
        t = time.time(); u, v, w, hh, _ = st[i]; p = 4*150; a, b, c, e = max(0, u-p), max(0, v-p), min(im.shape[1], u+w+p), min(im.shape[0], v+hh+p); a -= a % 4; b -= b % 4; s = np.s_[b:e, a:c]; o = o.copy(); o[s], nl, nr, ne = deniz_ciz(o[s], q[s], den[s], tohum=i, yasak=(h | gm)[s]); print('delik', i, st[i, :4]//4, nl, nr, ne, round(time.time()-t, 1), flush=True)
    kaydet('deniz', o, x0, y0)
def gemi():
    o, j = yukle('deniz'); x0, y0 = j['x0'], j['y0']; x1, y1 = x0+j['w']//4, y0+j['h']//4; g = maske(np.asarray(B.GEMI, f32), x0, y0, j['w'], j['h'], 4); g = genis(g, 4*4); z = kesit(B.bolge(2), x0, y0, x1, y1, 2); kay = cv2.erode((z == 1).astype(np.uint8), np.ones((33, 33), np.uint8)); kay[:4*85] = 0; kay[genis(g, 12) > 0] = 0
    ys, xs = np.nonzero(g); p = 4*170; a, b, c, e = max(0, xs.min()-p), max(0, ys.min()-p), min(o.shape[1], xs.max()+p), min(o.shape[0], ys.max()+p); a -= a % 4; b -= b % 4; s = np.s_[b:e, a:c]; o[s], nl, nr, ne = deniz_ciz(o[s], g[s], (z[s] == 1).astype(np.uint8), tohum=7); print(nl, nr, ne); g2 = g & (1-genis((z == 1).astype(np.uint8), 2)); g2[4*120:] = 0; q2 = np.s_[0:4*70, 4*430:4*860]; o[q2], _ = doldur(o[q2], g2[q2], (1-genis(g, 6)[q2]) & (z[q2] == 0), kes_=2, r=7, ton=1.); kaydet('gemisiz', o, x0, y0)
def tasi(o, X0, Y0, kutu, hedef, git=(0, 0), ayna=False, sx=1., sy=1., tuy=5., ton=(1, 1, 1), k=4, kaynak=None):
    """kutu: (x0,y0,x1,y1) dünya; yamayı git kadar kaydırıp (ayna, ölçek kutu merkezinden) yalnız 'hedef' maskesine, yumuşak kenarla koyar. Döner: o, konan maske"""
    x0, y0, x1, y1 = kutu; S = (kaynak if kaynak is not None else o)[int((y0-Y0)*k):int((y1-Y0)*k), int((x0-X0)*k):int((x1-X0)*k)].astype(f32); h, w = S.shape[:2]; cx, cy = (x0+x1)/2+git[0], (y0+y1)/2+git[1]; sx_ = -sx if ayna else sx; M = np.array([[sx_, 0, (cx-X0)*k-sx_*w/2], [0, sy, (cy-Y0)*k-sy*h/2]], f32); a = np.zeros((h, w), f32); t = int(tuy*k); a[t:h-t, t:w-t] = 1; a = cv2.GaussianBlur(a, (0, 0), t*.45)
    q = cv2.warpAffine(np.dstack([S, a]), M, (o.shape[1], o.shape[0]), flags=cv2.INTER_CUBIC); al_ = np.clip(q[..., 3], 0, 1)*cv2.GaussianBlur(hedef.astype(f32), (0, 0), 1.*k); al_ = np.where(hedef > 0, np.clip(q[..., 3], 0, 1), al_*0); e = cv2.GaussianBlur(al_, (0, 0), .8*k); al_ = np.where(hedef > 0, np.maximum(al_, 0), e)[..., None]
    return np.clip(o*(1-al_)+np.clip(q[..., :3]*np.array(ton, f32), 0, 255)*al_, 0, 255).astype(np.uint8), (al_[..., 0] > .5).astype(np.uint8)
def ortu(o, X0, Y0, kutu, alan, gec, git=(0, 0), ayna=False, sx=1., sy=1., tuy=5., k=4, kaynak=None, ust=False, ton=None):
    """yamayı 'alan' maskesine koyar: geçersiz yerde (gec=0) tam, geçerli yerde yalnız dikiş boyunca yumuşak. ust: geçerlinin üstüne de (kenarı tuy kadar yumuşak) biner. o, gec'i yerinde değiştirir"""
    x0, y0, x1, y1 = kutu; S = (kaynak if kaynak is not None else o)[int((y0-Y0)*k):int((y1-Y0)*k), int((x0-X0)*k):int((x1-X0)*k)].astype(f32); h, w = S.shape[:2]; cx, cy = (x0+x1)/2+git[0], (y0+y1)/2+git[1]; q = -sx if ayna else sx; M = np.array([[q, 0, (cx-X0)*k-q*w/2], [0, sy, (cy-Y0)*k-sy*h/2]], f32); P = cv2.warpAffine(S, M, (o.shape[1], o.shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    ic = np.zeros((h, w), f32); ic[2:-2, 2:-2] = 1; ic = cv2.warpAffine(ic, M, (o.shape[1], o.shape[0])) > .5; t = int(tuy*k); u = np.zeros((h, w), f32); u[t:h-t, t:w-t] = 1; u = np.clip(cv2.warpAffine(cv2.GaussianBlur(u, (0, 0), t*.45), M, (o.shape[1], o.shape[0])), 0, 1)
    gc = gec.astype(f32); dis = cv2.GaussianBlur(1-gc, (0, 0), tuy*k*.5); a_ = np.where(gec > 0, np.maximum(np.clip(dis*2.2-.1, 0, 1)*u, u if ust else 0), 1.)*((alan > 0) | (cv2.dilate(alan, np.ones((int(2*tuy*k)+1,)*2, np.uint8)) > 0) & (not ust))*ic; kn = cv2.GaussianBlur((alan > 0).astype(f32), (0, 0), 1.2*k); a_ = a_*np.clip(kn*2-.9, 0, 1) if ust else a_
    if ton is not None: P = P*np.array(ton, f32)
    o[:] = np.clip(o*(1-a_[..., None])+np.clip(P, 0, 255)*a_[..., None], 0, 255).astype(np.uint8); gec[(alan > 0) & ic] = 1
def sur():
    """surların üstündeki sopalar, mızrak, başlar ve Laokoon: önce ince delikler, sonra dik yapılar ve tuğla özgün yerinden, en son dikişler"""
    X0, Y0, X1, Y1 = 1940, 1440, 3720, 2620; o = al(X0, Y0, X1, Y1, 4); k = 4; d = B.delik(True, 2, 4); lk = maske(np.asarray(B.D['laokoon'], f32), 700, 700, d.shape[1], d.shape[0], 2); d |= genis(lk, 22); z = B.bolge(2); dl = kesit(d, X0, Y0, X1, Y1, 2); s2 = (kesit(z, X0, Y0, X1, Y1, 2) == 2).astype(np.uint8); H, W = dl.shape; R = lambda x0, y0, x1, y1: maske(np.array([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], f32), X0, Y0, W, H, k); lk = kesit(genis(lk, 22), X0, Y0, X1, Y1, 2)
    t = time.time(); alan = genis(s2, 60); gec = np.where((s2 > 0) & (dl == 0), 1, 0).astype(np.uint8)
    def dol(q, kes_=2, r=11, ara=120, pay=130, kirp=10, D=1., ky=None):
        q = q & alan & (1-gec); n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(q, np.ones((9, 9), np.uint8)))
        for i in range(1, n):
            u = q & (lab == i).astype(np.uint8)
            if u.sum() > 40: o[:], a = doldur_yakin(o, u, cv2.erode((gec if ky is None else ky) & s2, np.ones((9, 9), np.uint8)) & (1-u), pay=pay, kes_=kes_, r=r, ton=1., kirp=kirp, ara=ara, D=D); print('  dol', st[i, :4]//4, len(a), round(time.time()-t, 1), flush=True)
        gec[q > 0] = 1
    dol(R(1940, 1440, 2712, 1686)); alt = R(1940, 1660, 2712, 2016) & (1-gec)
    for g in (112, 224, 336): ortu(o, X0, Y0, (2036, 1570, 2714, 1686), alt, gec, git=(0, g), tuy=7)
    dol(R(1940, 1660, 2712, 2016), r=9); dol(R(2740, 1770, 3135, 2110) & (1-lk), r=9); kaydet('sur1', o, X0, Y0)
    ky = R(3100, 2120, 3300, 2470)
    ortu(o, X0, Y0, (3526, 2134, 3632, 2446), R(3130, 2120, 3236, 2470), gec, git=(-393, 0), ayna=True, sx=.86, tuy=4)
    ortu(o, X0, Y0, (3436, 2150, 3536, 2446), R(3230, 2120, 3292, 2470), gec, git=(3266-3486, 0), ayna=True, sx=.42, tuy=2)
    dol(R(3284, 2100, 3440, 2480), r=9, ky=cv2.erode(R(3300, 2085, 3436, 2446) & (1-dl), np.ones((9, 9), np.uint8)))
    # tuğla: sol kule yüzü (kemerin üst sağının aynası), köşenin sağı (kemerin üst solu)
    kay0 = o.copy()
    for i, g in enumerate((2166, 2268, 2370, 2472)): ortu(o, X0, Y0, (3446, 1844, 3710, 1956), R(2716, 2090, 2992, 2620), gec, git=((-712 if i % 2 else -728), g-1844), ayna=True, tuy=6, kaynak=kay0)
    for i, g in enumerate((2006, 2176, 2346, 2500)): ortu(o, X0, Y0, (3124, 1738, 3312, 1922), R(2988, 1990, 3180, 2620), gec, git=(-140+(18 if i % 2 else 0), g-1738), ayna=bool(i % 2), tuy=6, kaynak=kay0)
    for g in (165, 310, 440): ortu(o, X0, Y0, (2964, 1804, 3022, 1968), genis(lk, 10) & R(2964, 1990, 3022, 2470), gec, git=(0, g), tuy=6, ust=True, kaynak=kay0)
    kaydet('sur2', o, X0, Y0); dol(R(1940, 1440, 3720, 2620)); kaydet('sur', o, X0, Y0)
def cizik_sil(im, k=4, en=2.):      # iri beyaz çizikler (tekrar belli etmesin)
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); ak = ((hsv[..., 2] > 112) & (hsv[..., 1] < 78)).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(ak); b = np.isin(lab, [j for j in range(1, n) if max(st[j, 2:4]) > en*k and st[j, 4] < 260*k]).astype(np.uint8); return cv2.inpaint(im, cv2.dilate(b, np.ones((7, 7), np.uint8)), 5, cv2.INPAINT_TELEA) if b.any() else im
def sur_alt():
    """soldaki kapının ve duvarın dibi: her sütun kendi temiz yerinden aşağı uzatılır (örtüşen karolar)"""
    XX, YY = 1940, 1440; tum, _ = yukle('sur'); k = 4; X0, Y0, X1, Y1 = 2020, 1440, 2732, 2040; o = tum[(Y0-YY)*k:(Y1-YY)*k, (X0-XX)*k:(X1-XX)*k].copy(); am = cizik_sil(al(X0, Y0, X1, Y1, 4)); T = cizik_sil(o.copy()); d = B.delik(True, 2, 6); dl = kesit(d, X0, Y0, X1, Y1, 2); s2 = (kesit(B.bolge(2), X0, Y0, X1, Y1, 2) == 2).astype(np.uint8); H, W = dl.shape; R = lambda x0, y0, x1, y1: maske(np.array([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], f32), X0, Y0, W, H, k); st = genis(s2, 60)
    alt = R(2030, 1652, 2714, 2016) & st; gec = np.where(alt > 0, (dl == 0) & (R(2030, 1652, 2714, 1690) > 0), 1).astype(np.uint8); gec[(R(2596, 1596, 2714, 2016) > 0)] = 0; gec[(R(2300, 1690, 2460, 2016) > 0)] = 0
    for i, g in enumerate((1668, 1752, 1836, 1920)): ortu(o, X0, Y0, (2050, 1572, 2284, 1684), alt & R(2030, 1652, 2306, 2016), gec, git=((-2 if i % 2 else 22), g-1572), ayna=bool(i % 2 == 0), tuy=13, kaynak=T)
    for i, g in enumerate((1668, 1752, 1836, 1920)): ortu(o, X0, Y0, (2150, 1572, 2284, 1684), alt & R(2030, 1652, 2306, 2016), gec, git=((24 if i % 2 else -118), g-1572+20), ayna=bool(i % 2), tuy=13, kaynak=T)
    for g in (1668, 1766, 1864, 1962): ortu(o, X0, Y0, (2294, 1446, 2392, 1566), alt & R(2300, 1652, 2386, 2016), gec, git=(-3 if g > 1700 else -1, g-1446), tuy=8, kaynak=am)
    for g in (1664, 1806, 1948): ortu(o, X0, Y0, (2380, 1446, 2470, 1612), alt & R(2384, 1652, 2466, 2016), gec, git=(-2, g-1446), tuy=8, kaynak=am)
    for g in (1664, 1806, 1948): ortu(o, X0, Y0, (2456, 1446, 2606, 1612), alt & R(2462, 1652, 2600, 2016), gec, git=(-4 if g < 1800 else -6, g-1446), tuy=8, kaynak=am)
    for i, g in enumerate((1584, 1672, 1760, 1848, 1936)):
        for kx, dx in enumerate((118, 172, 214)): ortu(o, X0, Y0, (2478, 1500, 2540, 1612), R(2596, 1600, 2716, 2016) & st, gec, git=(dx, g-1500+(0, 37, -21)[kx]), sx=1.06, ayna=bool((i+kx) % 2), tuy=9, kaynak=am)
    y = np.arange(H)[:, None]/k+Y0; e = egri(np.array(B.SUR_TABAN), 200); yy_ = np.interp(np.arange(W)/k+X0, e[:, 0], e[:, 1]); g = 1-.45*np.exp(-np.clip(yy_[None]-y, 0, None)/16.)*(np.arange(W)[None]/k+X0 < 2706); o = np.where((st > 0)[..., None], o*g[..., None], o).astype(np.uint8); tum[(Y0-YY)*k:(Y1-YY)*k, (X0-XX)*k:(X1-XX)*k] = o
    # Laokoon'un giysisinden kalan mavi zerreler ve söve dibindeki açık parça
    q = np.s_[(2280-YY)*k:(2600-YY)*k, (2960-XX)*k:(3260-XX)*k]; u = tum[q]; f = cv2.GaussianBlur(u, (0, 0), 2.).astype(f32); mv = ((f[..., 0] > f[..., 2]+4) & (f[..., 0] > f[..., 1]+5)).astype(np.uint8); mv = cv2.morphologyEx(mv, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)); mv = genis(mv, 9); mv[(2436-2280)*k:(2470-2280)*k, (3232-2960)*k:(3250-2960)*k] = 1; mv[(2470-2280)*k:, (3090-2960)*k:] = 0
    if mv.any(): tum[q], a = doldur_yakin(u.copy(), mv, cv2.erode(1-genis(mv, 6), np.ones((9, 9), np.uint8)), kes_=2, r=8, ton=1., kirp=10, ara=70, pay=70); print('mavi', len(a))
    kaydet('sur_b', tum, XX, YY)
def kaya():
    """kayalar ve arkasındaki yeşil tepe: sopalar ve alttaki başlar silinir"""
    X0, Y0, X1, Y1 = 1470, 1290, 2110, 1960; o = al(X0, Y0, X1, Y1, 4); d = B.delik(True, 2, 5); z = B.bolge(2); dl = kesit(d, X0, Y0, X1, Y1, 2); s3 = (kesit(z, X0, Y0, X1, Y1, 2) == 3).astype(np.uint8); h = dl & genis(s3, 24); ky = cv2.erode(s3 & (1-dl), np.ones((9, 9), np.uint8)); R = lambda x0, y0, x1, y1: maske(np.array([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], f32), X0, Y0, h.shape[1], h.shape[0], 4); t = time.time()
    ust = h & R(1470, 1290, 2110, 1800); n, lab, st, _ = cv2.connectedComponentsWithStats(ust)
    for i in range(1, n):
        if st[i, 4] > 100: o, a = doldur_yakin(o, (lab == i).astype(np.uint8), ky, kes_=2, r=10, ton=1., kirp=14, ara=110, pay=110); print('kaya', st[i, :4]//4, len(a), round(time.time()-t, 1), flush=True)
    ky |= cv2.erode(ust, np.ones((5, 5), np.uint8)); o, a = doldur_yakin(o, h & (1-ust), ky, kes_=2, r=10, ton=1., kirp=14, ara=130, pay=140); print('alt', len(a), round(time.time()-t, 1)); kaydet('kaya', o, X0, Y0)
def kaya_alt():
    """kayanın dibi: kendi altın taramalı koyu yüzünden örtüşen karolar"""
    o, j = yukle('kaya'); X0, Y0 = j['x0'], j['y0']; k = 4; H, W = o.shape[:2]; X1, Y1 = X0+W//k, Y0+H//k; s3 = (kesit(B.bolge(2), X0, Y0, X1, Y1, 2) == 3).astype(np.uint8); st = genis(s3, 40); T = cizik_sil(o.copy()); M = lambda q: maske(np.asarray(P(q), f32), X0, Y0, W, H, k); P = B.P
    A = M("1604,1960 1604,1836 1636,1812 1690,1802 1740,1800 1790,1806 1836,1800 1870,1790 1870,1960") & st; C = M("1838,1960 1838,1806 1880,1770 1900,1728 1940,1726 1960,1770 1975,1800 1960,1960") & st; D_ = M("1496,1850 1512,1826 1560,1850 1606,1836 1612,1960 1496,1960") & st; gec = (1-(A | C | D_)).astype(np.uint8)
    for dx, dy in ((-66, 104), (-20, 92), (52, 99), (118, 90), (-44, 164), (24, 158), (92, 168), (140, 150), (-90, 160)): ortu(o, X0, Y0, (1664, 1694, 1786, 1796), A, gec, git=(dx, dy), tuy=16, kaynak=T)
    for dx, dy in ((172, 62), (236, 58), (196, 128), (150, 160), (262, 120)): ortu(o, X0, Y0, (1664, 1694, 1786, 1796), C, gec, git=(dx, dy), tuy=24, kaynak=T, ton=(.96, .98, .94))
    xx_ = np.arange(W)[None]/k+X0; yg_ = np.arange(H)[:, None]/k+Y0; kr = 1-.30*np.clip((xx_-1835)/120, 0, 1)*np.clip((yg_-1752)/50, 0, 1); o[:] = np.clip(o*np.where(s3 > 0, kr, 1)[..., None], 0, 255)
    for dx, dy in ((-128, 96), (-60, 128), (-160, 150)): ortu(o, X0, Y0, (1664, 1694, 1786, 1796), D_, gec, git=(dx, dy), tuy=15, kaynak=T)
    rs = np.random.default_rng(4); n = cv2.resize(cv2.GaussianBlur(rs.normal(size=(H//140+6, W//140+6)).astype(f32), (0, 0), .9), (W, H), interpolation=cv2.INTER_CUBIC); n = 1+.17*n/n.std()*cv2.GaussianBlur((A | C | D_).astype(f32), (0, 0), 14*k); o = np.clip(o*n[..., None], 0, 255)
    y = np.arange(H)[:, None]/k+Y0; e = egri(np.array(B.KAYA_TABAN), 200); yy_ = np.interp(np.arange(W)/k+X0, e[:, 0], e[:, 1]); g = 1-.55*np.exp(-np.clip(yy_[None]-y, 0, None)/24.); o = np.where((st > 0)[..., None], o*g[..., None], o).astype(np.uint8); kaydet('kaya_b', o, X0, Y0)
def birlestir():
    """dört bölge -> VERI/kal/z_tum.npy (4x iç resim, gemisiz) ; yalnız gemili deniz penceresi ayrı kalır"""
    k = 4; w, h = 3170*k, 3375*k; t = time.time(); q = [c for c in levha('levha').d if c[0] == 4][0]; o = np.lib.format.open_memmap(f'{CIK}/z_tum.npy', 'w+', np.uint8, (h, w, 3)); o[:] = q[3][:]; z = B.bolge(k); print('kopya', round(time.time()-t, 1), flush=True)
    for r, ad in ((1, 'gemisiz'), (3, 'kaya_b'), (2, 'sur_b'), (4, 'toprak')):
        P_ = np.load(f'{CIK}/z_{ad}.npy', mmap_mode='r'); j = json.load(open(f'{CIK}/z_{ad}.json')); X, Y = int((j['x0']-700)*k), int((j['y0']-700)*k); H_, W_ = j['h'], j['w']
        for y in range(0, H_, 1200):
            e = min(H_, y+1200); a, b = max(0, y-16), min(H_, e+16); m = (z[Y+a:Y+b, X:X+W_] == r).astype(f32); m = cv2.GaussianBlur(m, (0, 0), 2.4)
            if r != 4: m = np.where(z[Y+a:Y+b, X:X+W_] == 0, 0, m)
            m = m[y-a:y-a+e-y, :, None]; s = o[Y+y:Y+e, X:X+W_].astype(f32); o[Y+y:Y+e, X:X+W_] = (s*(1-m)+np.array(P_[y:e]).astype(f32)*m+.5).astype(np.uint8)
        print(ad, round(time.time()-t, 1), flush=True)
    # sınır çizgileri: yer ile duvar, yer ile kaya
    d = B.delik(True, 1, 8)
    for q_, kl, gc in ((B.KAYA_TABAN, 7., .80), (B.SUR_TABAN, 8., .80), (B.SAG_TABAN, 7., .72)):
        e = egri(np.array(q_), 500); x0, y0, x1, y1 = [int(v) for v in (e[:, 0].min()-20, e[:, 1].min()-20, min(3712, e[:, 0].max()+20), e[:, 1].max()+20)]; T = np.zeros(((y1-y0)*k, (x1-x0)*k), np.uint8); cv2.polylines(T, [np.round((e-(x0, y0))*k*16).astype(np.int32)], False, 255, int(kl*k), cv2.LINE_AA, 4); T = cv2.GaussianBlur(T.astype(f32)/255, (0, 0), 1.3*k); dl = cv2.GaussianBlur(cv2.resize(d[y0-700:y1-700, x0-700:x1-700], (T.shape[1], T.shape[0]), interpolation=cv2.INTER_NEAREST).astype(f32), (0, 0), 5*k); T = (T*gc*np.clip(dl*1.3, 0, 1))[..., None]; s = np.s_[(y0-700)*k:(y1-700)*k, (x0-700)*k:(x1-700)*k]; o[s] = np.clip(o[s]*(1-T)+np.array([26, 24, 26], f32)*T, 0, 255).astype(np.uint8)
    # çerçeve ve iç kenar olduğu gibi kalır
    u = np.arange(0, 12*k)[None, :, None]/k; ke = np.interp(np.arange(h)/k+700, [700, 1500, 2000, 2300, 3000, 3600, 3900, 4075], [5.4, 5.2, 6., 5.2, 4.1, 3.8, 3.3, 3.2])[:, None, None]; m = np.clip((ke+.5-u)/1.2, 0, 1).astype(f32); o[:, :12*k] = (o[:, :12*k].astype(f32)*(1-m)+np.array(q[3][:, :12*k]).astype(f32)*m+.5).astype(np.uint8)
    u = np.arange(0, 3170*k)[None, :, None]/k+700; m = np.clip((u-3713.5)/3, 0, 1).astype(f32)
    for y in range((1700-700)*k, h, 1500): o[y:y+1500, 2990*k:] = (o[y:y+1500, 2990*k:].astype(f32)*(1-m[:, 2990*k:])+np.array(q[3][y:y+1500, 2990*k:]).astype(f32)*m[:, 2990*k:]+.5).astype(np.uint8)
    o.flush(); a = cv2.resize(np.ascontiguousarray(o[::2, ::2]), None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA); cv2.imwrite(f'{CIK}/ztum.jpg', a, [1, 88]); print('bitti', round(time.time()-t, 1), a.shape, flush=True)
def dikis():
    """birlestir'den sonra: duvar ve kayadaki yatay dikişler yeniden dokunur, söve taşı arasına koyu derz, sütundaki parlaklık basamağı düzlenir"""
    k = 4; o = np.load(f'{CIK}/z_tum.npy', mmap_mode='r+'); t = time.time(); rs = np.random.default_rng(6)
    def bant(kut, pen, r=8, tekrar=0):
        x0, y0, x1, y1 = pen; s = np.s_[(y0-700)*k:(y1-700)*k, (x0-700)*k:(x1-700)*k]; im = np.ascontiguousarray(o[s]); H, W = im.shape[:2]; d = np.zeros((H, W), np.uint8)
        for a, b, c, e in kut:      # kenarı dalgalı bant: düz çizgi izi kalmasın
            xs = np.linspace(a, c, 24); u = np.stack([xs, b+rs.uniform(-3.5, 3.5, 24)], 1); v = np.stack([xs, e+rs.uniform(-3.5, 3.5, 24)], 1)[::-1]; d |= maske(np.vstack([u, v]).astype(f32), x0, y0, W, H, k)
        q, ad = doldur(im, d, None, kes_=2, r=r, ton=1., kirp=12, k=k, ara=110, D=1.1, tohum=tekrar); o[s] = q; print('bant', kut[0], len(ad), round(time.time()-t, 1), flush=True)
    bant([(2050, 1658, 2306, 1680)], (2050, 1575, 2306, 1790)); bant([(1838, 1743, 1978, 1763)], (1838, 1680, 1992, 1830))
    # söve taşları: üstteki dar taş ile alttaki geniş taş arasına derz
    x0, y0, x1, y1 = 2384, 1640, 2470, 1700; s = np.s_[(y0-700)*k:(y1-700)*k, (x0-700)*k:(x1-700)*k]; im = np.array(o[s]).astype(f32); m = np.zeros(im.shape[:2], np.uint8); P = np.array([(2401, 1667.2), (2410, 1666), (2422, 1667.2), (2436, 1665.8), (2446, 1666.8)], f32); cv2.polylines(m, [np.round((egri(P, 40)-(x0, y0))*k*16).astype(np.int32)], False, 255, int(4.6*k), cv2.LINE_AA, 4); a = cv2.GaussianBlur(m.astype(f32)/255, (0, 0), .7*k)[..., None]*.94; o[s] = np.clip(im*(1-a)+np.array([27, 22, 30], f32)*a, 0, 255).astype(np.uint8)
    # sütunlar: satır parlaklığındaki basamak
    for x0, x1, u0, u1 in ((2300, 2352, 2311, 2333), (2540, 2602, 2558, 2584)):
        y0, y1 = 1600, 1972; s = np.s_[(y0-700)*k:(y1-700)*k, (x0-700)*k:(x1-700)*k]; im = np.array(o[s]).astype(f32); r = im[:, (u0-x0)*k:(u1-x0)*k].mean((1, 2)); g = lambda v, sg_: cv2.GaussianBlur(cv2.copyMakeBorder(v[:, None], int(4*sg_), int(4*sg_), 0, 0, cv2.BORDER_REFLECT), (0, 0), sigmaX=.01, sigmaY=sg_)[int(4*sg_):-int(4*sg_), 0]
        c = np.clip(g(r, 40*k)/np.maximum(g(r, 2.2*k), 1), .72, 1.35); yv = np.arange(len(r))/k+y0; c = 1+(c-1)*np.clip((yv-1625)/40, 0, 1); xv = np.arange(im.shape[1])/k+x0; w = np.clip(np.minimum(xv-x0, x1-xv)/5, 0, 1)[None, :, None]; e = egri(np.array(B.SUR_TABAN), 300); yt = np.interp(xv, e[:, 0], e[:, 1])[None]; w = w*np.clip((yt-6-yv[:, None])/4, 0, 1)[..., None]; r = im[:, (u0-x0)*k:(u1-x0)*k].mean((1, 2)); o[s] = np.clip(im*(1+(c[:, None, None]-1)*w), 0, 255).astype(np.uint8)
    o.flush(); print('dikiş', round(time.time()-t, 1))
def piramit():
    """levha_z (gemisiz) ve levha_zg (gemili): duzey.py biçiminde 4x, 2x, 1x, 0.5 ..."""
    import duzey as DZ; q = [c for c in levha('levha').d if c[0] == 1][0]; ana = np.array(q[3]); k = 4; dz, j = yukle('deniz'); gx0, gy0, gx1, gy1 = 1150, 1160, 1535, 1470
    for ad in ('levha_z', 'levha_zg'):
        t = time.time(); L = []; d = np.load(f'{CIK}/z_tum.npy')
        if ad == 'levha_zg':
            g = maske(np.asarray(B.GEMI, f32), gx0, gy0, (gx1-gx0)*k, (gy1-gy0)*k, k); g = np.clip(cv2.GaussianBlur(genis(g, 9*k).astype(f32), (0, 0), 3*k), 0, 1)[..., None]; s = np.s_[(gy0-700)*k:(gy1-700)*k, (gx0-700)*k:(gx1-700)*k]; e = dz[(gy0-j['y0'])*k:(gy1-j['y0'])*k, (gx0-j['x0'])*k:(gx1-j['x0'])*k].astype(f32); d[s] = (d[s]*(1-g)+e*g+.5).astype(np.uint8)
        h, w = d.shape[:2]; x0 = y0 = 700; DZ.yaz(ad, d, 4, x0, y0, L); i2 = cv2.resize(d, (w//2, h//2), interpolation=cv2.INTER_AREA); del d; DZ.yaz(ad, i2, 2, x0, y0, L); i1 = cv2.resize(i2, (w//4, h//4), interpolation=cv2.INTER_AREA); del i2; a = ana.copy(); m = np.zeros(a.shape[:2], np.float32); m[y0:y0+h//4, x0:x0+w//4] = 1; m = np.clip((cv2.blur(m, (41, 41))-.5)*2, 0, 1)[..., None]; b = a.copy(); b[y0:y0+h//4, x0:x0+w//4] = i1; ic = np.zeros(a.shape[:2], np.float32); ic[y0+4:y0+h//4-4, x0+4:x0+w//4-4] = 1; m = np.maximum(m, cv2.blur(ic, (5, 5))[..., None]); a = (a*(1-m)+b*m).astype(np.uint8); kk = 1
        while min(a.shape[:2]) > 200: DZ.yaz(ad, a, kk, 0, 0, L); a = cv2.resize(a, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); kk = kk/2
        json.dump(sorted(L, key=lambda q: -q['olcek']), open(f'{VERI}/duzey/{ad}.json', 'w'), indent=1); print(ad, round(time.time()-t, 1), flush=True)
if __name__ == '__main__':
    for q in sys.argv[1:]: globals()[q]()
