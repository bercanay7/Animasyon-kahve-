"""Portrelerin ve serbest ellerin boya takımı (portre.py bunun yazdığı parçaları oynatır).
Kaynak: Cleveland 1974.40 tam boy TIFF (CC0). Yumuşak tonlama ham pikselden gelir; kenar, göz, ağız, saç vektörle yeniden çekilir."""
import os, json, math, functools, numpy as np, cv2
from motor import VERI, KLASOR, f32
cv2.setNumThreads(1)
# ---------- ham piksel
@functools.lru_cache(None)
def tif():
    p = f'{VERI}/portre_is/tif.npy'
    if not os.path.exists(p): os.makedirs(os.path.dirname(p), exist_ok=True); np.save(p, cv2.imread(f'{VERI}/kaynak/mine_full.tif'))
    return np.load(p, mmap_mode='r')
def ham(x0, y0, x1, y1, k=8, yumusak=.35, renk=1.1):
    """ham bölge, k kat; merceğin renk kayması düzeltilir (ölçüldü: R -0.19/+0.09, B -0.24/+0.03 px), renk gürültüsü yumuşar. float 0..1"""
    p = 6; q = tif()[y0-p:y1+p, x0-p:x1+p].astype(f32)/255; h, w = q.shape[:2]
    for c, dx, dy in ((2, -.19, .09), (0, -.24, .03)): q[..., c] = cv2.warpAffine(q[..., c], np.float32([[1, 0, dx], [0, 1, dy]]), (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    Y = q @ np.array([.114, .587, .299], f32); C = q-Y[..., None]; C = cv2.GaussianBlur(C, (0, 0), renk) if renk else C; Y = cv2.GaussianBlur(Y, (0, 0), yumusak) if yumusak else Y; q = Y[..., None]+C
    M = np.float32([[k, 0, (.5-p)*k-.5], [0, k, (.5-p)*k-.5]]); return np.clip(cv2.warpAffine(q, M, ((x1-x0)*k, (y1-y0)*k), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT), 0, 1)      # piksel ortası = dünya+.5
def yonlu(im, n=4, s=9, st=25, blend=.5):
    """kenarı kendi yönünde keskinleştirir (Weickert şok süzgeci): fırça izi gibi akar, düz leke yapmaz"""
    im = im.copy(); h, w = im.shape[:2]
    for _ in range(n):
        g = im @ np.array([.114, .587, .299], f32); g = cv2.GaussianBlur(g, (0, 0), 1.); e = cv2.cornerEigenValsAndVecs(g, st, 3).reshape(h, w, 3, 2); x, y = e[..., 1, 0], e[..., 1, 1]
        gxx, gxy, gyy = cv2.Sobel(g, cv2.CV_32F, 2, 0, ksize=s), cv2.Sobel(g, cv2.CV_32F, 1, 1, ksize=s), cv2.Sobel(g, cv2.CV_32F, 0, 2, ksize=s); v = x*x*gxx+2*x*y*gxy+y*y*gyy; E, D = cv2.erode(im, None), cv2.dilate(im, None); im = im*(1-blend)+np.where((v < 0)[..., None], D, E)*blend
    return im
# ---------- doku araçları
R = lambda *q: np.array(q, f32)
def yum(x, a, b): u = np.clip((x-a)/(b-a), 0, 1); return u*u*(3-2*u)
def bula(q, s):
    """bulanıklık; büyük yarıçapta küçülterek (hız)"""
    if s <= 0: return q
    if s < 7: return cv2.GaussianBlur(q, (0, 0), s)
    f = int(s/2.6); h, w = q.shape[:2]; a = cv2.resize(q, (max(2, w//f), max(2, h//f)), interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(a, (0, 0), s/f, borderType=cv2.BORDER_REPLICATE), (w, h), interpolation=cv2.INTER_CUBIC if s < 20 else cv2.INTER_LINEAR)
def gurultu(h, w, s, tohum=0):
    """ortalaması 0, sapması 1 yumuşak gürültü; s: leke boyu (px)"""
    B = _banka(); a, b = int(h/s)+5, int(w/s)+5; r = np.random.default_rng(tohum); i, j = int(r.integers(0, 1024)), int(r.integers(0, 1024))
    g = B[i:i+a, j:j+b] if a <= 1024 and b <= 1024 else cv2.GaussianBlur(r.normal(size=(a, b)).astype(f32), (0, 0), .8)/.355
    if a <= 24 or b <= 24: g = (g-g.mean())/max(1e-3, float(g.std()))
    return cv2.warpAffine(g, np.float32([[s, 0, -s], [0, s, -s]]), (w, h), flags=cv2.INTER_CUBIC if s < 40 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
@functools.lru_cache(None)
def _banka(): g = cv2.GaussianBlur(np.random.default_rng(99).normal(size=(2048, 2048)).astype(f32), (0, 0), .8); return (g-g.mean())/g.std()
def yon(g, s=1.5, st=6.):
    """yerel çizgi yönü (birim vektör alanı): g gri, st: pencere"""
    g = bula(g, s); gx, gy = cv2.Sobel(g, cv2.CV_32F, 1, 0), cv2.Sobel(g, cv2.CV_32F, 0, 1); a, b, c = bula(gx*gx, st), bula(gx*gy, st), bula(gy*gy, st); t = .5*np.arctan2(2*b, a-c)+math.pi/2; return np.cos(t), np.sin(t)
def akan(h, w, ux, uy, s=1., boy=14, adim=2., tohum=0):
    """yön alanı boyunca çekilmiş gürültü (LIC): fırça kılı izi"""
    n = gurultu(h, w, max(1., s), tohum); yy, xx = np.mgrid[0:h, 0:w].astype(f32); T = n.copy()
    for i in (1, -1):
        x, y, px, py = xx.copy(), yy.copy(), ux*i, uy*i
        for _ in range(boy):
            x += px*adim; y += py*adim; vx, vy = cv2.remap(ux, x, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE), cv2.remap(uy, x, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); t = np.where(vx*px+vy*py < 0, -1, 1).astype(f32); px, py = vx*t, vy*t; T += cv2.remap(n, x, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return (T-T.mean())/T.std()
def altin_kapsam(q): return np.clip((q[..., 1]-q[..., 0]-.075)/.165, 0, 1)
ALTIN_K = (R(.16, .31, .43), R(.33, .55, .68), R(.50, .73, .83))      # koyu, orta, ışıklı altın (levhadaki mat kabuk altını)
def altin_boya(h, w, m, tohum=0, lif=None, kab=.35):
    """keskin kapsam m için altın rengi: aşınmış lekeler, kıl izi, hafif kabarık kenar"""
    n1, n2, n3 = gurultu(h, w, 46, tohum), gurultu(h, w, 9, tohum+1), gurultu(h, w, 1.5, tohum+2); u = .52+.09*n1+.08*n2+.05*n3+(.07*lif if lif is not None else 0); u = np.clip(u, 0, 1)[..., None]; C = np.where(u < .5, ALTIN_K[0]+(ALTIN_K[1]-ALTIN_K[0])*u*2, ALTIN_K[1]+(ALTIN_K[2]-ALTIN_K[1])*(u-.5)*2)
    b = bula(m, 1.3); k = b-cv2.warpAffine(b, np.float32([[1, 0, 1.1], [0, 1, 1.4]]), (w, h), borderMode=cv2.BORDER_REPLICATE); return np.clip(C*(1+np.clip(k*kab, -.22, .16))[..., None], 0, 1)
def surukle(g, ux, uy, boy=8, adim=2.):
    """g'yi yön boyunca yumuşatır: kesik noktalar tele döner"""
    h, w = g.shape; yy, xx = np.mgrid[0:h, 0:w].astype(f32); T = g*1.; A = 1.
    for i in (1, -1):
        x, y, px, py = xx.copy(), yy.copy(), ux*i, uy*i
        for j in range(boy):
            x += px*adim; y += py*adim; vx, vy = cv2.remap(ux, x, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE), cv2.remap(uy, x, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); t = np.where(vx*px+vy*py < 0, -1, 1).astype(f32); px, py = vx*t, vy*t; a = 1-(j+1)/(boy+1); T += a*cv2.remap(g, x, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); A += a
    return T/A
def keskin(g, n, esik=.5, gen=.10, guc=.16): return yum(g+n*guc, esik-gen, esik+gen)
def kazima(T, g, aci, p1=5., p2=3.2, tohum=0, titre=.16, alt=.10):
    """ustanın kazıma örgüsü: altın sürülür, içi iki yönde çizilir; g (0..1 kapsam) düştükçe altın ufak çizgi parçalarına ayrılır.
    aci: çizginin yönü (radyan; sayı ya da alan), p1: parça boyu, p2: sıra aralığı (dünya birimi)"""
    h, w = g.shape; yy, xx = np.mgrid[0:h, 0:w].astype(f32); yy /= T.k; xx /= T.k; n1, n2 = gurultu(h, w, 5*T.k, tohum), gurultu(h, w, 1.6*T.k, tohum+1); c, s = np.cos(aci), np.sin(aci); a = xx*c+yy*s+(n1*1.6+n2*.45)*titre*4; b = -xx*s+yy*c+(np.roll(n1, 37, 0)*1.6+np.roll(n2, 23, 1)*.35)*titre*4
    b = b/p2; j = np.floor(b); r = np.random.default_rng(tohum+2).random(4096).astype(f32); a = a/p1+.5*(j % 2)+.35*r[(j.astype(np.int32)) % 4096]; i = np.floor(a); q = r[(i.astype(np.int32)*57+j.astype(np.int32)*131) % 4096]-.5; G = np.clip(g+q*.22, 0, 1.2); ra, rb = .5*(.30+.92*G), .5*(.26+.98*G); v = np.maximum(np.abs(a-i-.5)/ra, np.abs(b-j-.5)/rb); v = v+n2*.05; e = 1.1/(T.k*p2*.5)
    m = yum(1+e-v, 0, 2*e)*yum(g, alt, alt+.10); return np.maximum(m, yum(g, .93, 1.05))
def zemin_al(q, g, s=10., us=2.5):
    """altının altındaki mine: altın olmayan piksellerden yayılır"""
    a = np.clip(1-g, .002, 1)**us; w = bula(a, s); return bula(q*a[..., None], s)/np.maximum(w, 1e-5)[..., None]
# ---------- vektör
def egri_ac(P, n=14):
    """noktalardan geçen yumuşak açık eğri (merkezcil Catmull-Rom yerine düz; nokta başına n örnek). P sütunları: x, y[, kalınlık...]"""
    P = np.asarray(P, np.float64); Q = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []
    for i in range(1, len(Q)-2):
        u = np.linspace(0, 1, n, endpoint=i == len(Q)-3)[:, None]; a, b, c, d = Q[i-1:i+3]; o.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    return np.vstack(o)
def egri_kapa(P, n=12):
    P = np.asarray(P, np.float64); L = len(P); o = []
    for i in range(L):
        u = np.linspace(0, 1, n, endpoint=False)[:, None]; a, b, c, d = P[i-1], P[i], P[(i+1) % L], P[(i+2) % L]; o.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    return np.vstack(o)
class Tuval:
    """dünya birimiyle çizilen boya yüzeyi. C: renk 0..1 BGR, A: kesik alfası"""
    def __init__(s, x0, y0, x1, y1, k=8): s.x0, s.y0, s.x1, s.y1, s.k = x0, y0, x1, y1, k; s.w, s.h = int((x1-x0)*k), int((y1-y0)*k); s.C = np.zeros((s.h, s.w, 3), f32); s.A = np.zeros((s.h, s.w), f32)
    def ham(s, yumusak=.6, renk=1.1): return ham(int(s.x0), int(s.y0), int(s.x1), int(s.y1), s.k, yumusak, renk)
    def _p(s, P): return ((np.asarray(P, np.float64)[:, :2]-(s.x0, s.y0))*s.k-.5)
    def maske(s, P, yum_=0., duz=False, us=1):
        """kapalı çokgen maskesi 0..1. yum_: kenar yumuşaklığı (dünya birimi)"""
        Q = np.asarray(P, np.float64) if duz else egri_kapa(P); m = np.zeros((s.h, s.w), np.uint8); cv2.fillPoly(m, [np.round(s._p(Q)*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(f32)/255; return bula(m, yum_*s.k) if yum_ else m
    def firca(s, L, m=None, tohum=0, titre=.10):
        """L: [(noktalar, kalınlık|[kalınlıklar][, (uç0, uç1)])]; hepsi tek maskeye. kalınlık dünya birimi, uçlar 0=sivri 1=küt"""
        m = np.zeros((s.h, s.w), np.uint8) if m is None else m; r = np.random.default_rng(tohum)
        for q in L:
            P, w = q[0], q[1]; uc = q[2] if len(q) > 2 else (.15, .1); P = np.asarray(P, np.float64); n = len(P); w = np.broadcast_to(np.asarray(w, np.float64), (n,)) if np.ndim(w) == 0 or len(w) == n else np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(w)), w)
            Q = egri_ac(np.column_stack([P, w]), 12) if n > 2 else np.column_stack([np.linspace(P[0], P[1], 12), np.linspace(w[0], w[1], 12)]); X, W = s._p(Q), Q[:, 2]*s.k; t = np.linspace(0, 1, len(Q)); W = W*np.minimum(1, uc[0]+(1-uc[0])*np.clip(t*5, 0, 1)**.7)*np.minimum(1, uc[1]+(1-uc[1])*np.clip((1-t)*5, 0, 1)**.7)
            if titre: W = W*(1+titre*np.interp(t*len(t)/9, np.arange(40), r.normal(size=40)))
            d = np.gradient(X, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); N = np.stack([-d[:, 1], d[:, 0]], 1)*(np.maximum(W, .35)/2)[:, None]; cv2.fillPoly(m, [np.round(np.vstack([X+N, (X-N)[::-1]])*16).astype(np.int32)], 255, cv2.LINE_AA, 4)
            for j in (0, -1):
                if W[j] > 1.5: cv2.circle(m, tuple(int(v) for v in np.round(X[j]*16)), int(W[j]*8), 255, -1, cv2.LINE_AA, 4)
        return m
    def sur(s, m, renk, a=1.):
        m = (m.astype(f32)/255 if m.dtype == np.uint8 else m)*f32(a); m = m[..., None]; C = s.C; C *= 1-m; C += np.asarray(renk, f32)*m
    def alt(s, P, pay=6.):
        """P noktalarını içine alan küçük görünüm: aynı boyaya yazar, hız için"""
        P = np.asarray(P, np.float64)[:, :2]; a = max(0, int((P[:, 0].min()-pay-s.x0)*s.k)); b = max(0, int((P[:, 1].min()-pay-s.y0)*s.k)); c = min(s.w, int((P[:, 0].max()+pay-s.x0)*s.k)+1); d = min(s.h, int((P[:, 1].max()+pay-s.y0)*s.k)+1); t = object.__new__(Tuval); t.k = s.k; t.x0, t.y0 = s.x0+a/s.k, s.y0+b/s.k; t.w, t.h = max(1, c-a), max(1, d-b); t.x1, t.y1 = t.x0+t.w/s.k, t.y0+t.h/s.k; t.C = s.C[b:b+t.h, a:a+t.w]; t.A = s.A[b:b+t.h, a:a+t.w]; t.dilim = (slice(b, b+t.h), slice(a, a+t.w)); return t
def puruz(m, tohum=0, guc=.16, s=2.4, yum_=.9):
    """maskenin kenarını fırça gibi hafif bozar"""
    m = m.astype(f32)/255 if m.dtype == np.uint8 else m; h, w = m.shape; return yum(bula(m, yum_)+gurultu(h, w, s, tohum)*guc*.5+gurultu(h, w, s*3, tohum+1)*guc*.35, .30, .70)
def bolge_rengi(U, M, k, ic=1.3, s=2.2):
    """bölgenin rengi: kenardan 'ic' birim içeride ham piksel, kenara doğru içeriden yayılan renk (dışarının rengi sızmaz)"""
    d = cv2.distanceTransform((M > .5).astype(np.uint8), cv2.DIST_L2, 5)/k; g = yum(d, ic*.55, ic*1.35); o = 0; a = 0
    for q, p in ((s, 1.), (s*3, .02), (s*9, .0004)): w = bula(g, q*k); o = o+bula(U*g[..., None], q*k)*p; a = a+w*p
    E = o/np.maximum(a, 1e-7)[..., None]; t = g[..., None]; return U*t+E*(1-t)
def mine_dokusu(C, k=8, tohum=0, guc=1., cukur=1., leke=1.):
    """gerçek mine yüzeyi: ince beyaz tozunun taneleri, iğne delikleri, camdaki beyaz zerreler"""
    h, w = C.shape[:2]; q = k/8; L = C @ R(.114, .587, .299); n = .55*gurultu(h, w, 1.25*q, tohum)+.55*gurultu(h, w, 2.7*q, tohum+1)+.35*gurultu(h, w, 7*q, tohum+2); a = (.040*np.exp(-((L-.46)/.24)**2)+.010+.010*np.clip(L, 0, 1))*guc; C = C*(1+(n*a/np.maximum(L, .12))[..., None]); r = np.random.default_rng(tohum+5); al = h*w/(k*k)
    P = np.zeros((h, w), np.uint8); H_ = np.zeros((h, w), np.uint8)
    for _ in range(int(al/170*cukur)):
        x, y, rr = r.integers(0, w), r.integers(0, h), r.uniform(.07, .24)*k*(1.7 if r.random() < .08 else 1); cv2.circle(H_, (int(x*16), int(y*16)), int((rr+1.6*q)*16), 255, -1, cv2.LINE_AA, 4); cv2.circle(P, (int(x*16), int(y*16)), int(rr*16), int(r.uniform(130, 255)), -1, cv2.LINE_AA, 4)
    p, hh = bula(P.astype(f32)/255, .6*q)[..., None], bula(H_.astype(f32)/255, 1.2*q)[..., None]; ac = yum(L, .30, .55)[..., None]; C = C*(1+.055*hh*ac); C = C*(1-p*ac*.72)
    P = np.zeros((h, w), np.uint8)
    for _ in range(int(al/230*leke)): x, y, rr = r.integers(0, w), r.integers(0, h), r.uniform(.08, .26)*k; cv2.ellipse(P, ((float(x), float(y)), (float(rr*2), float(rr*2*r.uniform(.5, 1))), float(r.uniform(0, 180))), int(r.uniform(70, 245)), -1, cv2.LINE_AA)
    p = bula(P.astype(f32)/255, .7*q)[..., None]*yum(.34-L, 0, .16)[..., None]; return np.clip(C*(1-p)+R(.80, .82, .84)*p, 0, 1)
MUREKKEP = R(.115, .085, .10)
def yaz_parca(ad, T, mil, ek=None, C=None, A=None, olcek=None):
    """parca/AD.png + json (motor.Parca biçimi)"""
    C = T.C if C is None else C; A = T.A if A is None else A; im = (np.clip(np.dstack([C, A]), 0, 1)*255+.5).astype(np.uint8); im[im[..., 3] == 0] = 0; ys, xs = np.where(im[..., 3] > 0); p = 6; a, b, c, d = max(0, ys.min()-p), min(im.shape[0], ys.max()+p+1), max(0, xs.min()-p), min(im.shape[1], xs.max()+p+1); im = im[a:b, c:d]
    os.makedirs(KLASOR, exist_ok=True); cv2.imwrite(f'{KLASOR}/{ad}.png', im, [cv2.IMWRITE_PNG_COMPRESSION, 7]); j = dict(olcek=float(T.k), x0=float(T.x0+c/T.k), y0=float(T.y0+a/T.k), mil=[float(v) for v in mil], kaynak='levha'); j.update(ek or {}); json.dump(j, open(f'{KLASOR}/{ad}.json', 'w')); print(ad, im.shape, f'{os.path.getsize(f"{KLASOR}/{ad}.png")/1e6:.1f} MB', flush=True)
def lule(T, G, n=17, tel=6, dalga_y=1934., lam=15., gen=2.3, tohum=0, sarmal=1., ters=True, sik=.80, kalin=None, kir=0., uc=16, sivri=0.):
    """lüle lüle altın saç. G: kılavuz eğriler (hepsi aynı sayıda nokta), tepeden uca. dalga_y: dalganın başladığı yükseklik. sarmal: uç kıvrımı
    döner: (tel maskesi 0..1, ton 0..1, lülelerin toplam yeri)"""
    r = np.random.default_rng(tohum); K = np.array([egri_ac(g, 34) for g in G]); m = len(K); S = K.shape[1]; h, w = T.h, T.w; M = np.zeros((h, w), np.uint8); B = np.zeros((h, w), np.uint8); YR = np.zeros((h, w), np.uint8); KR = np.zeros((h, w), np.uint8)
    def ara(u): a = np.clip(u, 0, 1)*(m-1); i = min(int(a), m-2); f = a-i; return K[i]*(1-f)+K[i+1]*f
    def serit_(X, W): d = np.gradient(X, axis=0); d = np.column_stack([cv2.GaussianBlur(d[:, c:c+1], (1, 9), 0) for c in (0, 1)]); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); N = np.stack([-d[:, 1], d[:, 0]], 1); return X+N*W[:, None], X-N*W[:, None], N
    def yavas(n_, sd): return np.interp(np.linspace(0, 1, n_), np.linspace(0, 1, 12), r.normal(0, sd, 12))
    def ciz(X, W, b, kr=0):
        a, c, _ = serit_(X, np.maximum(W/2, .03)); cv2.fillPoly(M, [np.round(T._p(np.vstack([a, c[::-1]]))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); p = np.round(T._p(X)*16).astype(np.int32); q = 5
        for i in range(0, len(p)-q, q):
            for D_, v_ in ((B, int(np.clip(b[i], 0, 1)*255)), (KR, kr)): cv2.line(D_, tuple(int(v) for v in p[i]), tuple(int(v) for v in p[i+q]), v_, max(1, int(W[i]*T.k+2)), 8, 4)
    J = sorted(range(n), key=lambda j: (-1 if ters else 1)*(j+r.normal(0, .7)))
    for j in J:
        u = (j+.5)/n; C = ara(u+r.normal(0, .15/n)); sol, sag = ara(max(0, u-.5/n)), ara(min(1, u+.5/n)); yar = .5*np.linalg.norm(sag-sol, axis=1)*1.12
        if kalin is not None: yar = np.minimum(yar, kalin)
        ra = np.clip((C[:, 1]-dalga_y-r.uniform(-6, 6))/16, 0, 1); ra = ra*ra*(3-2*ra); ds = np.r_[0, np.linalg.norm(np.diff(C, axis=0), axis=1)]; la = lam*r.uniform(.86, 1.18); fi = np.cumsum(2*math.pi*ds*(ra > 0)/(la*(1+yavas(S, .13))))+j*math.pi*.93+r.uniform(-.5, .5); A = ra*np.minimum(gen, 1.3*yar+.5)*np.clip(1+yavas(S, .22), .5, 1.5); _, _, N = serit_(C, yar); X0 = C+N*(A*np.sin(fi))[:, None]; b_ = r.uniform(.82, 1.08); e = np.zeros(S)
        if sarmal:                                   # uç: daralan sarmal
            ne = 90; d = X0[-1]-X0[-12]; ac = math.atan2(d[1], d[0]); yn = (1 if j % 2 else -1); x = X0[-1].copy(); L = r.uniform(15, 24)*sarmal; Q = []
            for t in np.linspace(0, 1, ne): ac += yn*(.012+.125*t**1.2); x = x+np.array([math.cos(ac), math.sin(ac)])*L/ne*(1-.55*t); Q.append(x.copy())
            X0 = np.vstack([X0, Q]); yar = np.r_[yar, yar[-1]*np.linspace(1, .22, ne)]; ra = np.r_[ra, np.ones(ne)]; fi = np.r_[fi, fi[-1]+np.linspace(0, 3.5, ne)]; e = np.r_[e, np.linspace(0, 1, ne)]
        s_ = len(X0); u_ = np.linspace(0, 1, s_); pin = yar*(1-.30*ra*(.5+.5*np.cos(2*fi))); son = np.clip((1-u_)*(uc if sarmal else 7), 0, 1)**.6; bas = np.clip(u_*9+.25, 0, 1); bs = np.clip(u_/sivri, 0, 1) if sivri else np.ones(s_); a, c, N0 = serit_(X0, (pin*1.12*np.maximum(son, .15)+.20*ra)*np.maximum(bs, .02)); P = np.round(T._p(np.vstack([a, c[::-1]]))*16).astype(np.int32); sil = np.zeros((h, w), np.uint8); cv2.fillPoly(sil, [P], 255, cv2.LINE_AA, 4); M[:] = (M.astype(np.uint16)*(255-sil)//255).astype(np.uint8); YR[:] = np.maximum(YR, sil)
        for q in range(tel):
            o = -1+2*(q+.5)/tel+r.normal(0, .05); X = X0+N0*(o*pin*.92*(.35+.65*son))[:, None]; X = X+np.column_stack([yavas(s_, .10) for _ in (0, 1)]); i0, i1 = int(r.uniform(0, max(.05, sivri*.8))*s_), int(s_*(r.uniform(.72, .97) if q in (0, tel-1) else r.uniform(.9, 1))); W = 2*pin/tel*sik*r.uniform(.75, 1.18)*bas*(.25+.75*son)*(1+.5*e)*(.35+.65*bs); b = b_*(.72+.22*math.cos(o*1.3))*(1-.30*ra*(.5+.5*np.sin(fi+.6+o*.7)))*r.uniform(.86, 1.1); W = W*np.clip((np.arange(s_)-i0)/(.05*s_)+.12, 0, 1)**.7; ciz(X[i0:i1], W[i0:i1], b[i0:i1], 255 if r.random() < kir else 0)
    return (M.astype(f32)/255, bula(B.astype(f32)/255, 1.), YR.astype(f32)/255)+((bula(KR.astype(f32)/255, .8),) if kir else ())

class Ressam:
    """bir portrenin ortak boya işleri (dünya birimiyle)"""
    def __init__(s, *kutu, k=8, yumusak=.7):
        s.T = T = Tuval(*kutu, k); s.k = k; s.h, s.w = T.h, T.w; s.U = T.ham(yumusak); yy, xx = np.mgrid[0:s.h, 0:s.w].astype(f32); s.X, s.Y = xx/k+T.x0, yy/k+T.y0; s.kn = gurultu(s.h, s.w, 9*k, 77); s.cn = gurultu(s.h, s.w, 1.6, 5)*.55+gurultu(s.h, s.w, 4, 6)*.45; s.g = altin_kapsam(s.U); s.A = np.zeros((s.h, s.w), f32); s.SM = np.zeros((s.h, s.w), f32)
    def genis(s, m, r): d = cv2.distanceTransform((m < .5).astype(np.uint8), cv2.DIST_L2, 5)/s.k; return yum(r*(1+.22*s.kn)-d, -.12, .12)
    def taban(s, renk=(.105, .075, .085)): s.T.C = np.zeros((s.h, s.w, 3), f32)+R(*renk); s.T.C *= (1+.10*gurultu(s.h, s.w, 5*s.k, 3))[..., None]; s.A = np.zeros((s.h, s.w), f32)
    def _alt(s, L): return s.T.alt(np.vstack([np.asarray(q[0], np.float64)[:, :2] for q in L]), 3+max(np.max(q[1]) for q in L))
    def ic(s, L, a=.95, renk=MUREKKEP, t=0, p=.14, y=0.): T = s._alt(L); T.sur(bula(puruz(T.firca(L, tohum=t), t, p), y*s.k), renk, a)
    def altin(s, m, t=0, ton=1., lif=None, kab=.35): s.T.sur(m, altin_boya(s.h, s.w, m, t, lif, kab)*(ton if np.ndim(ton) == 0 else ton[..., None]))
    def altin_cizgi(s, L, t=0, ton=1., p=.10): T = s._alt(L); m = puruz(T.firca(L, tohum=t), t, p, 2., .6); T.sur(m, altin_boya(T.h, T.w, m, t)*ton)
    def isik(s, alanlar, kollar):
        """ışıklı yerlerin kapsamı 0..1: alanlar [(çokgen, yumuşaklık, güç)], kollar [(eğri, genişlikler, güç, yumuşaklık)]"""
        g = np.zeros((s.h, s.w), f32)
        for P, y, q in alanlar: g = np.maximum(g, s.T.maske(P, y)*q)
        for P, W, q, y in kollar: g = np.maximum(g, bula(s.T.firca([(P, W, (.3, .3))], titre=0).astype(f32)/255, y*s.k)*q)
        return g*(1+.10*gurultu(s.h, s.w, 7*s.k, 15))
    def kumas(s, m, renk, g=None, golge=None, aci=0., p=(4.4, 2.15), t=11, acik=.45, altin=1., doku=.13):
        """cam kumaş: renk, ışık kapsamı g (altın kazıma), golge 0..1 (kat gölgesi)"""
        g = np.zeros((s.h, s.w), f32) if g is None else g; Z = (R(*renk) if np.ndim(renk) == 1 else renk)*(1+acik*np.clip(g, 0, 1)+.10*gurultu(s.h, s.w, 11*s.k, t+5)+doku*s.cn)[..., None]
        if golge is not None: Z = Z*(1-np.clip(golge, 0, .92))[..., None]
        s.T.sur(puruz(m, t), np.clip(Z, 0, 1))
        if altin > 0 and g.max() > .05: a = np.zeros((s.h, s.w), f32)+aci; mk = puruz(kazima(s.T, np.clip(g, 0, 1), a, p[0], p[1], t, .12, .06), t+1, .12, 2., .5)*m; lif = akan(s.h, s.w, np.cos(a+1.2).astype(f32), np.sin(a+1.2).astype(f32), 1.4, 8, 2., 8); s.altin(mk*altin, t+10, .74+.28*np.clip(g, 0, 1), lif)
    def dokusu(s, t, guc=.72): return mine_dokusu(s.T.C, s.k, t, guc), s.A
