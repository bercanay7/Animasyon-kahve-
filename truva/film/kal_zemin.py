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
    gc = gec.astype(f32); dis = cv2.GaussianBlur(1-gc, (0, 0), tuy*k*.5); a_ = np.where(gec > 0, np.maximum(np.clip(dis*2.2-.1, 0, 1)*u, u if ust else 0), 1.)*(alan > 0)*ic; kn = cv2.GaussianBlur((alan > 0).astype(f32), (0, 0), 1.2*k); a_ = a_*np.clip(kn*2-.9, 0, 1) if ust else a_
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
    for i, g in enumerate((1668, 1752, 1836, 1920)): ortu(o, X0, Y0, (2050, 1572, 2300, 1684), alt & R(2030, 1652, 2306, 2016), gec, git=((-6 if i % 2 else 4), g-1572), ayna=bool(i % 2 == 0), tuy=9, kaynak=T)
    for g in (1668, 1766, 1864, 1962): ortu(o, X0, Y0, (2294, 1446, 2392, 1566), alt & R(2300, 1652, 2386, 2016), gec, git=(-3 if g > 1700 else -1, g-1446), tuy=8, kaynak=am)
    for g in (1664, 1806, 1948): ortu(o, X0, Y0, (2380, 1446, 2470, 1612), alt & R(2384, 1652, 2466, 2016), gec, git=(-2, g-1446), tuy=8, kaynak=am)
    for g in (1664, 1806, 1948): ortu(o, X0, Y0, (2456, 1446, 2606, 1612), alt & R(2462, 1652, 2600, 2016), gec, git=(-4 if g < 1800 else -6, g-1446), tuy=8, kaynak=am)
    for i, g in enumerate((1580, 1664, 1748, 1832, 1916)): ortu(o, X0, Y0, (2476, 1500, 2540, 1612), R(2596, 1596, 2716, 2016) & st, gec, git=(2656-2508+(5 if i % 2 else 0), g-1500), sx=2.05, ayna=bool(i % 2), tuy=8, kaynak=am)
    y = np.arange(H)[:, None]/k+Y0; e = egri(np.array(B.SUR_TABAN), 200); yy_ = np.interp(np.arange(W)/k+X0, e[:, 0], e[:, 1]); g = 1-.45*np.exp(-np.clip(yy_[None]-y, 0, None)/16.)*(np.arange(W)[None]/k+X0 < 2706); o = np.where((st > 0)[..., None], o*g[..., None], o).astype(np.uint8); tum[(Y0-YY)*k:(Y1-YY)*k, (X0-XX)*k:(X1-XX)*k] = o; kaydet('sur_b', tum, XX, YY)
def kaya():
    """kayalar ve arkasındaki yeşil tepe: sopalar ve alttaki başlar silinir"""
    X0, Y0, X1, Y1 = 1470, 1290, 2110, 1960; o = al(X0, Y0, X1, Y1, 4); d = B.delik(True, 2, 5); z = B.bolge(2); dl = kesit(d, X0, Y0, X1, Y1, 2); s3 = (kesit(z, X0, Y0, X1, Y1, 2) == 3).astype(np.uint8); h = dl & genis(s3, 24); ky = cv2.erode(s3 & (1-dl), np.ones((9, 9), np.uint8)); R = lambda x0, y0, x1, y1: maske(np.array([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], f32), X0, Y0, h.shape[1], h.shape[0], 4); t = time.time()
    ust = h & R(1470, 1290, 2110, 1800); n, lab, st, _ = cv2.connectedComponentsWithStats(ust)
    for i in range(1, n):
        if st[i, 4] > 100: o, a = doldur_yakin(o, (lab == i).astype(np.uint8), ky, kes_=2, r=10, ton=1., kirp=14, ara=110, pay=110); print('kaya', st[i, :4]//4, len(a), round(time.time()-t, 1), flush=True)
    ky |= cv2.erode(ust, np.ones((5, 5), np.uint8)); o, a = doldur_yakin(o, h & (1-ust), ky, kes_=2, r=10, ton=1., kirp=14, ara=130, pay=140); print('alt', len(a), round(time.time()-t, 1)); kaydet('kaya', o, X0, Y0)
def birlestir():
    """dört bölge -> VERI/kal/z_tum.npy (4x iç resim, gemisiz) ; yalnız gemili deniz penceresi ayrı kalır"""
    k = 4; w, h = 3170*k, 3375*k; t = time.time(); q = [c for c in levha('levha').d if c[0] == 4][0]; o = np.lib.format.open_memmap(f'{CIK}/z_tum.npy', 'w+', np.uint8, (h, w, 3)); o[:] = q[3][:]; z = B.bolge(k); print('kopya', round(time.time()-t, 1), flush=True)
    for r, ad in ((1, 'gemisiz'), (3, 'kaya'), (2, 'sur_b'), (4, 'toprak')):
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
    o.flush(); a = cv2.resize(np.ascontiguousarray(o[::2, ::2]), None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA); cv2.imwrite(f'{CIK}/ztum.jpg', a, [1, 88]); print('bitti', round(time.time()-t, 1), a.shape, flush=True)
if __name__ == '__main__':
    for q in sys.argv[1:]: globals()[q]()
