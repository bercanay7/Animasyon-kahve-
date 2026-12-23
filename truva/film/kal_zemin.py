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
def sur():
    """surların üstündeki sopalar, mızrak, başlar ve Laokoon: önce ince delikler, sonra dik yapılar özgün yerinden, en son tuğla arası"""
    X0, Y0, X1, Y1 = 1940, 1440, 3720, 2620; o = al(X0, Y0, X1, Y1, 4); k = 4; d = B.delik(True, 2, 4); z = B.bolge(2); dl = kesit(d, X0, Y0, X1, Y1, 2); s2 = (kesit(z, X0, Y0, X1, Y1, 2) == 2).astype(np.uint8); H, W = dl.shape; R = lambda x0, y0, x1, y1: maske(np.array([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], f32), X0, Y0, W, H, k)
    t = time.time(); h = dl & genis(s2, 60); kay = cv2.erode(s2 & (1-dl), np.ones((9, 9), np.uint8))
    def dol(q, kes_=2, r=11, ara=120, pay=130, kirp=22, D=1., ky=None):
        nonlocal o, h, kay
        q = q & h
        if q.sum() < 50: return
        n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(q, np.ones((9, 9), np.uint8))); 
        for i in range(1, n):
            u = q & (lab == i).astype(np.uint8)
            if u.sum(): o, a = doldur_yakin(o, u, (kay if ky is None else ky) & (1-u), pay=pay, kes_=kes_, r=r, ton=1., kirp=kirp, ara=ara, D=D); print('  dol', st[i, :4]//4, len(a), round(time.time()-t, 1), flush=True)
        h = h & (1-q); kay = kay | cv2.erode(q, np.ones((5, 5), np.uint8)) & s2
    ust = R(1940, 1440, 2712, 1702); dol(ust)                          # sopa başları, topuz, yaba ucu
    bant_ = [((2036, 1566, 2716, 1702), (0, 122)), ((2036, 1566, 2716, 1702), (0, 244)), ((2036, 1566, 2716, 1702), (0, 330))]
    for q, g in bant_: o, m = tasi(o, X0, Y0, q, h & R(1940, 1690, 2712, 2010), git=g, tuy=6); h = h & (1-m); kay |= m & s2
    dol(R(1940, 1690, 2712, 2010), r=9)
    kaydet('sur1', o, X0, Y0)
    dol(R(2740, 1770, 3135, 2110) & (1-maske(np.asarray(B.D['laokoon'], f32), X0, Y0, W, H, k)), r=9)      # mızrağın üst yarısı
    # kemerin sol sövesi: sağın aynası
    o, m = tasi(o, X0, Y0, (3528, 2134, 3632, 2440), h, git=(-393, 0), ayna=True, sx=.86, tuy=4); h = h & (1-m); kay |= m
    o, m = tasi(o, X0, Y0, (3436, 2150, 3534, 2440), h, git=(-3485+3268, 0), ayna=True, sx=.50, tuy=2.5); h = h & (1-m); kay |= m
    dol(R(3284, 2150, 3440, 2470), r=9, ky=cv2.erode(R(3300, 2085, 3436, 2446) & (1-dl), np.ones((9, 9), np.uint8)))
    # kule köşesi
    for g in (170, 330, 470): o, m = tasi(o, X0, Y0, (2962, 1802, 3024, 1990), h & R(2940, 1980, 3060, 2600), git=(0, g), tuy=5); h = h & (1-m); kay |= m
    kaydet('sur2', o, X0, Y0, h); dol(R(2700, 1760, 3300, 2620), kes_=1, r=8, ara=110, pay=150, kirp=16); dol(R(1940, 1440, 3720, 2620)); kaydet('sur', o, X0, Y0)
if __name__ == '__main__':
    for q in sys.argv[1:]: globals()[q]()
