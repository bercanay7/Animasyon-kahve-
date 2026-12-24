"""1502 Strasbourg Vergilius'u, yaprak 159r: mine ustasının örnek aldığı sayfa. Resmin altındaki dize Laokoon'un sözü: "Quicquid id est: timeo danaos: & dona ferentes."
Sayfa levhayla aynı dünyaya oturur (agac resmi levhanın yerine gelir); iki resim ortak noktalarından (at, kral, şeritler, kapı, Laokoon) birbirine bükülür.
  sayfa(kam, g, yan)   -> (kare, ek): g 0 baskının kendi biçimi .. 1 levhanın biçimi; yan: dizenin altınla dolan payı 0..1
  bukum(F, kam, g)     -> levha karesini baskının biçimine doğru büker (g=1'de olduğu gibi kalır)
python s_B_sayfa.py kur     sayfa/ altındaki büyütülmüş parçalardan düzeyleri yazar"""
import cv2, numpy as np, functools, os, sys, motor as M
from motor import f32, VERI
KS = f'{VERI}/sayfa'; k_ = 3375/1445.
dunya = lambda p: ((np.asarray(p, np.float64)[..., 0]-917.5)*k_+2285, (np.asarray(p, np.float64)[..., 1]-300)*k_+700)
# sayfa pikseli -> levha dünyası: ortak noktalar
CIFT = np.array([(671, 932, 1584, 2140), (812, 937, 1881, 2190), (744, 942, 1740, 2252), (733, 1018, 1690, 2365), (791, 1015, 1807, 2376), (754, 1127, 1764, 2534), (623, 1224, 1368, 2916), (744, 1395, 1629, 3254), (686, 1706, 1566, 3839), (793, 1706, 1701, 3861), (846, 1612, 1949, 3737), (963, 1589, 2084, 3749), (1027, 1224, 2365, 2736), (929, 1093, 2117, 2527),
    (885, 1336, 2140, 2871), (1192, 927, 2770, 2185), (1275, 976, 3017, 2196), (1275, 913, 3033, 2043), (1357, 1273, 3197, 2815), (1104, 631, 2646, 1206), (1027, 835, 2455, 1679), (1250, 319, 3013, 767), (1255, 816, 2961, 1566), (1460, 806, 3670, 1555), (1380, 679, 3445, 1161), (1090, 331, 2264, 734), (447, 733, 941, 1667), (540, 796, 1267, 1735),
    (447, 884, 925, 1926), (525, 908, 1229, 1949), (579, 1015, 1296, 2286), (574, 850, 1420, 1769), (885, 485, 2162, 880), (370, 597, 711, 1127), (555, 655, 1352, 1375), (744, 699, 1791, 1375), (399, 1229, 880, 2815), (520, 1370, 1229, 3040), (545, 1711, 1229, 3895), (462, 1366, 1060, 3029), (1017, 1327, 2320, 3040), (1090, 1336, 2511, 3017), (1207, 1346, 2747, 3062),
    (1265, 1366, 2882, 3107), (1362, 1390, 3186, 3107), (1455, 1380, 3557, 3040), (1027, 1716, 2275, 3906), (1387, 1711, 3332, 3940), (365, 300, 700, 700), (1470, 300, 3700, 700), (365, 1745, 700, 4060), (1470, 1745, 3700, 4060), (1056, 874, 2500, 1757), (793, 874, 1937, 1836), (881, 864, 2140, 1870), (958, 874, 2241, 1825)], np.float64)
DIZE = (603, 1257, 1922, 1984)                          # altınla dolan dize (sayfa pikseli: x0, x1, y0, y1)
@functools.lru_cache(1)
def _alan():
    """D(e): levha noktası e'nin baskıdaki yerine (dünyada) uzaklığı; kaba ızgara"""
    e = CIFT[:, 2:]; X, Y = dunya(CIFT[:, :2]); D = np.stack([X, Y], 1)-e; s = 1000.; P = e/s; r2 = ((P[:, None]-P[None])**2).sum(-1); U = lambda r: r*np.log(r+1e-9)*.5; n = len(P); K = U(r2)+np.eye(n)*.012; Q = np.hstack([np.ones((n, 1)), P]); A = np.block([[K, Q], [Q.T, np.zeros((3, 3))]]); c = np.linalg.solve(A, np.vstack([D, np.zeros((3, 2))]))
    gx, gy = np.meshgrid(np.linspace(-600, 5200, 146), np.linspace(-400, 5400, 146)); G = np.stack([gx.ravel(), gy.ravel()], 1)/s; q = np.clip(G, (.70, .70), (3.70, 4.06)); r = ((q[:, None]-P[None])**2).sum(-1); d = U(r) @ c[:n]+np.hstack([np.ones((len(q), 1)), q]) @ c[n:]; uz = np.hypot(*(G-q).T)[:, None]; d = d*np.exp(-(uz/.9)**2); return d.reshape(146, 146, 2).astype(f32)
def _D(x, y): a = _alan(); m = lambda v, o: ((v-o)/5800*145).astype(f32); return cv2.remap(a, m(x, -600), m(y, -400), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def _izgara(kam, n=12): X, Y, z = kam; z *= M.S; w, h = M.W//n+2, M.H//n+2; u, v = np.meshgrid(np.arange(w)*n, np.arange(h)*n); return X+(u-M.W/2)/z, Y+(v-M.H/2)/z, z, n
def _yay(q, n): h, w = q.shape[:2]; return cv2.resize(q, (w*n, h*n), interpolation=cv2.INTER_LINEAR)
def _kayma(kam, g):
    """çıktı pikseli w için: e (levhadaki yeri) - w ve p (baskıdaki yeri) - w, dünya birimi, kaba"""
    x, y, z, n = _izgara(kam); ex, ey = x.copy(), y.copy()
    for _ in range(7): d = _D(ex, ey); ex, ey = x-(1-g)*d[..., 0], y-(1-g)*d[..., 1]
    d = _D(ex, ey); return np.dstack([ex-x, ey-y]), g*d, z, n
def _harita(o, z, n):                                   # kaba kayma -> tam boy remap haritası
    h, w = o.shape[:2]; c = lambda i: cv2.warpAffine(o[..., i].astype(f32), np.float32([[1/n, 0, 0], [0, 1/n, 0]]), (M.W, M.H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE); return M.xx+c(0)*z, M.yy+c(1)*z
def bukum(F, kam, g):
    if g >= .999: return F
    e, p, z, n = _kayma(kam, g); a, b = _harita(e, z, n); return cv2.remap(F, a, b, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)
@functools.lru_cache(1)
def _duzey(): return [(4, 260, 1690, np.load(f'{KS}/yazi4.npy', mmap_mode='r')), (2, 0, 0, np.load(f'{KS}/s2.npy', mmap_mode='r')), (1, 0, 0, np.load(f'{KS}/s1.npy', mmap_mode='r')), (.5, 0, 0, np.load(f'{KS}/s05.npy', mmap_mode='r'))]
KAGIT, MUREK = np.array((.56, .72, .82), f32), np.array((.055, .045, .05), f32)
def sayfa(kam, g=0., yan=0., isik_=1.):
    X, Y, z = kam; zs = z*M.S; e, p, _, n = _kayma(kam, g) if g > .001 else (None, None, 0, 0); mx, my = _harita(p, zs, n) if g > .001 else (M.xx, M.yy)
    px, py = ((mx-M.W/2)/zs+X-2285)/k_+917.5, ((my-M.H/2)/zs+Y-700)/k_+300; q = zs*k_; L = _duzey(); x0, x1, y0, y1 = px.min(), px.max(), py.min(), py.max()
    d = min([l for l in L[1:] if l[0] >= q*.98] or [L[1]], key=lambda l: l[0]); al = lambda l: cv2.remap(np.asarray(l[3]), ((px-l[1])*l[0]+(l[0]-1)/2).astype(f32), ((py-l[2])*l[0]+(l[0]-1)/2).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(f32)/255
    A = al(d); m, leke = A[..., 0], A[..., 1]
    if q > 1.9:                                         # yazının yakın planı: dört kat büyütülmüş parça
        l = L[0]; h, w = l[3].shape[:2]; ic = (px-l[1])*l[0], (py-l[2])*l[0]; y_ = cv2.remap(np.asarray(l[3]), ic[0].astype(f32), ic[1].astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(f32)/255; k = np.clip(np.minimum(np.minimum(ic[0], w-ic[0]), np.minimum(ic[1], h-ic[1]))/60, 0, 1); m = m*(1-k)+y_*k
    mur = np.clip((.90-m)/.52, 0, 1)**.9; F = KAGIT*(leke**.9)[..., None]*isik_; F = F*(1-mur[..., None])+MUREK*mur[..., None]
    yer = np.minimum(np.minimum(px-222, 1838-px), np.minimum(py-132, 2552-py)); sy = np.clip(yer/6+.5, 0, 1); sirt = np.clip((px-222)/120, 0, 1)**.5; F = F*(sy*(.35+.65*sirt)+np.clip(-(px-222)/8, 0, 1)*(px > -50)*.28)[..., None]
    E = np.dstack([np.zeros_like(m), np.full_like(m, .5), np.full_like(m, .5)])
    if yan > 0:
        a, b, c, e_ = DIZE; u = np.clip((a-30+(b-a+60)*yan-px)/26, 0, 1)*np.clip((py-c)/5, 0, 1)*np.clip((e_-py)/5, 0, 1)*(px > a-8)*(px < b+8); al_ = (mur*u)[..., None]; F = F*(1-al_)+np.array((.30, .84, 1.30), f32)*al_; pr = cv2.GaussianBlur((mur*u).astype(f32), (0, 0), 9*M.S); F += (pr*.60)[..., None]*np.array((.10, .44, .88), f32); E[..., 0] = mur*u
    return F, E
if __name__ == '__main__':
    n = np.load(f'{KS}/oran.npy').astype(np.float32); im = cv2.cvtColor(cv2.imread(f'{VERI}/kaynak/vergil1502/159r.jpg'), cv2.COLOR_BGR2GRAY).astype(f32); ar = im/np.maximum(n, .05); ar = cv2.GaussianBlur(np.where(n > .8, im, np.nan_to_num(ar)), (0, 0), 7); ic = ar[300:2400, 300:1750]; leke = np.clip(ar/np.percentile(ic, 60), .15, 1.12)/1.12
    h, w = n.shape; n2 = cv2.resize(n, (w*2, h*2), interpolation=cv2.INTER_CUBIC)
    for ad, (y0, x0) in (('yazi', (1690, 260)), ('resim', (270, 330))):
        q = cv2.imread(f'{KS}/{ad}_4x.png', 0); q2 = cv2.resize(q, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA).astype(f32)/255; H, W = q2.shape; k = np.zeros((H, W), f32); k[8:-8, 8:-8] = 1; k = cv2.blur(k, (15, 15)); s = np.s_[y0*2:y0*2+H, x0*2:x0*2+W]; n2[s] = n2[s]*(1-k)+q2*k
        if ad == 'yazi': np.save(f'{KS}/yazi4.npy', q)
    l2 = cv2.resize(leke, (w*2, h*2), interpolation=cv2.INTER_LINEAR); s2 = np.dstack([np.clip(n2, 0, 1), l2]); np.save(f'{KS}/s2.npy', (s2*255+.5).astype(np.uint8)); s1 = cv2.resize(s2, (w, h), interpolation=cv2.INTER_AREA); np.save(f'{KS}/s1.npy', (s1*255+.5).astype(np.uint8)); s05 = cv2.resize(s1, (w//2, h//2), interpolation=cv2.INTER_AREA); np.save(f'{KS}/s05.npy', (s05*255+.5).astype(np.uint8)); print('yazıldı', s2.shape)
