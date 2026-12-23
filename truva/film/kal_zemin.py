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
if __name__ == '__main__':
    for q in sys.argv[1:]: globals()[q]()
