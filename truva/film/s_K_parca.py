"""K ve N sahnelerinin kendi parçaları: python s_K_parca.py [ad ...]  -> ../parca/sK_*.png/.json, ../parca/sN_*.png/.json
  gemi    k_direk'teki dört gemi ayrı ayrı (sK_gemi_1..4, soldan sağa), 156v koordinatında
  yama    166r'deki şerefeli ince kulenin tepesini ağaçla örten yama (küçük boyda minare okunuyordu)
  kapi    166r'nin büyük kapısının ahşap kanadı (sN_kapi) ve arkasındaki karanlık kemer (sN_kemer)"""
import sys, json, numpy as np, cv2
from motor import levha, KLASOR
f32 = np.float32
def yaz(ad, im, k, x0, y0, mil, **ek):
    cv2.imwrite(f'{KLASOR}/{ad}.png', im, [cv2.IMWRITE_PNG_COMPRESSION, 7]); json.dump(dict(olcek=k, x0=float(x0), y0=float(y0), mil=[float(v) for v in mil], **ek), open(f'{KLASOR}/{ad}.json', 'w')); print(ad, im.shape, mil)
def cokgen(h, w, P, k, x0, y0, tuy=0.):
    m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round((np.asarray(P, np.float64)-(x0, y0))*k*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(m, (0, 0), tuy*k) if tuy else m
def kirp(im, k, x0, y0, pay=3):
    ys, xs = np.where(im[..., 3] > 6); a, b, c, d = max(0, xs.min()-pay), max(0, ys.min()-pay), xs.max()+pay, ys.max()+pay; return im[b:d, a:c], x0+a/k, y0+b/k
def gemi():
    im = cv2.imread(f'{KLASOR}/k_direk.png', -1); j = json.load(open(f'{KLASOR}/k_direk.json')); k, x0, y0 = j['olcek'], j['x0'], j['y0']; h, w = im.shape[:2]      # parça pikseli = 4*(x-x0)
    L = {1: [(-5, -5), (118, -5), (118, 205), (-5, 205)],
         2: [(119, -5), (183, -5), (184, 62), (190, 88), (194, 101), (189, 108), (192, 120), (199, 142), (202, 146), (208.5, 145), (208.6, 158), (206.6, 165), (205, 205), (119, 205)],
         3: [(183, -5), (184, 62), (190, 88), (194, 101), (189, 108), (192, 120), (199, 142), (202, 146), (208.5, 145), (208.6, 158), (206.6, 165), (205, 205), (276.5, 205), (276.5, 158.5), (270, 157), (268, 152), (262, 138), (253, 106), (251.5, 93), (252.5, 60), (250, -5)],
         4: [(250, -5), (252.5, 60), (251.5, 93), (253, 106), (262, 138), (268, 152), (270, 157), (276.5, 158.5), (276.5, 205), (355, 205), (355, -5)]}
    g = im.copy(); g[:int(146.5*k)] = 0; g[:, int(118*k):] = 0; g[cokgen(h, w, [(x+x0, y+y0) for x, y in ((9, 100), (82, 100), (79, 158), (9, 158.8))], k, x0, y0) > 128] = 0      # birinci geminin boş teknesi
    for i, P in L.items():
        m = cokgen(h, w, [(x+x0, y+y0) for x, y in P], k, x0, y0); q = im.copy(); q[..., 3] = (q[..., 3].astype(int)*m.astype(int)//255).astype(np.uint8)
        if i > 2:                                      # kesikte yarım kalan tekne yerine bütün tekne
            q[int(159*k):] = 0; q[int(145*k):, :int((219 if i == 3 else 279)*k)] = 0; dx = int(((240 if i == 3 else 300)-48)*k); t = np.roll(g, dx, 1); al = t[..., 3:].astype(f32)/255; q = np.dstack([q[..., :3]*(1-al)+t[..., :3]*al, np.maximum(q[..., 3], t[..., 3])]).astype(np.uint8)
        n, e, st, _ = cv2.connectedComponentsWithStats((q[..., 3] > 40).astype(np.uint8)); ana = 1+int(np.argmax(st[1:, 4])); q[cv2.dilate((e == ana).astype(np.uint8), np.ones((5, 5), np.uint8)) == 0] = 0
        q, a, b = kirp(q, k, x0, y0); yaz(f'sK_gemi_{i}', q, k, a, b, (a+q.shape[1]/k/2, b+q.shape[0]/k-3))
def yama():
    P = [d for d in levha('166r_z').d if d[0] == 4][0]; k, ox, oy, A = P[:4]; x0, y0, x1, y1 = 496, 172, 556, 274; al = lambda dx, dy: np.asarray(A[int((y0+dy-oy)*k):int((y1+dy-oy)*k), int((x0+dx-ox)*k):int((x1+dx-ox)*k)]).copy()
    S = al(42, -6); h, w = S.shape[:2]; m = cokgen(h, w, [(503, 268), (503, 236), (508, 228), (502, 206), (501, 192), (514, 178), (528, 178), (535, 196), (533, 226), (546, 234), (546, 268)], k, x0, y0, .9); yaz('sK_yama', np.dstack([S, m]), k, x0, y0, ((x0+x1)/2, (y0+y1)/2))
KEMER = [(700, 1419), (700, 1272), (703, 1262), (707, 1252), (713, 1240), (720, 1229.5), (730, 1219.5), (742, 1211.5), (756, 1207), (772, 1205.5), (788, 1206), (799, 1209), (808, 1217), (815, 1229), (820.5, 1242), (823.5, 1256), (824, 1272), (824, 1419)]
def kapi():
    P = [d for d in levha('166r_z').d if d[0] == 4][0]; k, ox, oy, A = P[:4]; x0, y0, x1, y1 = 694, 1200, 830, 1419; S = np.asarray(A[int((y0-oy)*k):int((y1-oy)*k), int((x0-ox)*k):int((x1-ox)*k)]).copy(); h, w = S.shape[:2]; m = cokgen(h, w, KEMER, k, x0, y0, .15); yaz('sN_kapi', np.dstack([S, m]), k, x0, y0, (824, 1419))
    n = cv2.GaussianBlur(np.random.default_rng(4).normal(size=(h, w)).astype(f32), (0, 0), 9)*14; C = np.clip(np.dstack([np.full((h, w), v, f32) for v in (13, 9, 9)])+n[..., None], 2, 40).astype(np.uint8); yaz('sN_kemer', np.dstack([C, m]), k, x0, y0, (762, 1419))
if __name__ == '__main__': [globals()[a]() for a in (sys.argv[1:] or ('gemi', 'yama', 'kapi'))]
