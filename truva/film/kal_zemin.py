"""levha_z / levha_zg: insansız zemin. Aşamalar ayrı dosyaya yazılır (VERI/kal/z_*.npy, 4x, pencere koordinatlı).
python kal_zemin.py deniz | gemi | sur | kaya | toprak | birlestir"""
import sys, time
from kal_deniz import *; import kal_bolge as B
IC = (700, 700, 3870, 4075)
def kaydet(ad, im, x0, y0, m=None): np.save(f'{CIK}/z_{ad}.npy', im); json.dump(dict(x0=x0, y0=y0, h=im.shape[0], w=im.shape[1]), open(f'{CIK}/z_{ad}.json', 'w')); (np.save(f'{CIK}/z_{ad}_m.npy', m) if m is not None else None); print('yazıldı', ad, im.shape, flush=True)
def yukle(ad): return np.load(f'{CIK}/z_{ad}.npy'), json.load(open(f'{CIK}/z_{ad}.json'))
def kesit(M, x0, y0, x1, y1, k, kk=4):      # iç resim maskesinden (k) kk ölçeğinde pencere
    q = M[int((y0-700)*k):int((y1-700)*k), int((x0-700)*k):int((x1-700)*k)]; return cv2.resize(q.astype(np.uint8), (int((x1-x0)*kk), int((y1-y0)*kk)), interpolation=cv2.INTER_NEAREST)
def genis(m, r): return cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*int(r)+1,)*2))
def deniz():
    x0, y0, x1, y1 = 704, 1160, 1970, 1968; im = al(x0, y0, x1, y1, 4); d = B.delik(False, 2, 4); z = B.bolge(2); dl = kesit(d, x0, y0, x1, y1, 2); zz = kesit(z, x0, y0, x1, y1, 2); gm = kesit(genis(maske(np.asarray(B.GEMI, f32), 700, 700, 6340, 6750, 2), 8), x0, y0, x1, y1, 2)
    den = (zz == 1).astype(np.uint8); h = dl & genis(den, 40); kay = den & (1-dl) & (1-gm); kay = cv2.erode(kay, np.ones((17, 17), np.uint8)); kay[:4*80] = 0; h[:4*80] = 0      # üstte uzak dağın eteği
    n, lab, st, _ = cv2.connectedComponentsWithStats(genis(h, 60)); o = im
    for i in sorted(range(1, n), key=lambda i: st[i, 4]):
        q = (h & (lab == i)).astype(np.uint8)
        if q.sum() < 200: continue
        t = time.time(); u, v, w, hh, _ = st[i]; p = 4*150; a, b, c, e = max(0, u-p), max(0, v-p), min(im.shape[1], u+w+p), min(im.shape[0], v+hh+p); a -= a % 4; b -= b % 4; s = np.s_[b:e, a:c]; o = o.copy(); o[s] = deniz_doldur(o[s], q[s], kay[s] & (1-q[s]), tohum=i); print('delik', i, st[i, :4]//4, round(time.time()-t, 1), flush=True)
    kaydet('deniz', o, x0, y0)
def gemi():
    o, j = yukle('deniz'); x0, y0 = j['x0'], j['y0']; x1, y1 = x0+j['w']//4, y0+j['h']//4; g = maske(np.asarray(B.GEMI, f32), x0, y0, j['w'], j['h'], 4); g = genis(g, 4*4); z = kesit(B.bolge(2), x0, y0, x1, y1, 2); kay = cv2.erode((z == 1).astype(np.uint8), np.ones((33, 33), np.uint8)); kay[:4*85] = 0; kay[genis(g, 12) > 0] = 0
    ys, xs = np.nonzero(g); p = 4*170; a, b, c, e = max(0, xs.min()-p), max(0, ys.min()-p), min(o.shape[1], xs.max()+p), min(o.shape[0], ys.max()+p); a -= a % 4; b -= b % 4; s = np.s_[b:e, a:c]; o[s] = deniz_doldur(o[s], g[s], kay[s], tohum=7); kaydet('gemisiz', o, x0, y0)
if __name__ == '__main__':
    for q in sys.argv[1:]: globals()[q]()
