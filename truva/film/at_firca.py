"""Fırça: minenin üstüne çekilmiş boya çizgisi (kenarı titrek, içi lifli, ucu incelen). Atın içi, atın tamamlanan yerleri ve gözleri bununla boyanır.
firca(C, P, w, renk, ...)  C: BGR float32 0..1 (yerinde değişir); P: denetim noktaları (piksel); w: kalınlık (sayı ya da yol boyunca dizi)"""
import numpy as np, cv2, math
from scipy.spatial import cKDTree
from scipy.ndimage import map_coordinates
f32 = np.float32
_r = np.random.default_rng(11); _n = _r.normal(size=(512, 1024)).astype(f32); _lif = cv2.GaussianBlur(np.tile(_n, (2, 2)), (0, 0), sigmaX=22, sigmaY=.9)[256:768, 512:1536]; _lif = (_lif-_lif.mean())/_lif.std()
_u = cv2.GaussianBlur(np.tile(_r.normal(size=(1, 4096)).astype(f32), (1, 2)), (0, 0), sigmaX=9, sigmaY=.1)[0, 2048:6144]; _u = (_u-_u.mean())/_u.std()
def gurultu(h, w, olcek, tohum=0):
    r = np.random.default_rng(tohum); g = cv2.resize(cv2.GaussianBlur(r.normal(size=(int(h/olcek)+4, int(w/olcek)+4)).astype(f32), (0, 0), 1.), (w, h), interpolation=cv2.INTER_CUBIC); return g/max(1e-6, g.std())
def egri(P, adim=1.5):
    """noktalardan geçen yumuşak eğri, yaklaşık eşit aralıklı örnek"""
    P = np.asarray(P, np.float64)
    if len(P) == 2: n = max(2, int(np.linalg.norm(P[1]-P[0])/adim)); u = np.linspace(0, 1, n)[:, None]; return P[0]*(1-u)+P[1]*u
    Q = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []
    for i in range(1, len(Q)-2):
        a, b, c, d = Q[i-1:i+3]; n = max(2, int(np.linalg.norm(c-b)/adim)); u = np.linspace(0, 1, n, endpoint=i == len(Q)-3)[:, None]; o.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    return np.vstack(o)
def iz(s, P, w, kuru=.3, uc=(.12, .2), tohum=0, yum=1.1, titre=.10, soluk=False, tane=1.):
    """çizginin saydamlık haritası: (alfa, dilimler, normal açısı). s: resmin (h,w)'si. tane: titreme ve lifin büyüklüğü (1: piksele bağlı; yakın planda k/8 ver ki çizgi her yakınlıkta aynı kalsın)"""
    h_, w_ = s; Q = egri(P); d = np.diff(Q, axis=0); L = np.r_[0, np.cumsum(np.hypot(d[:, 0], d[:, 1]))]; top = max(L[-1], 1e-6); u = L/top; W = np.interp(u, np.linspace(0, 1, len(w)), w) if np.ndim(w) else np.full(len(Q), float(w))
    en_az = .55 if soluk else .12; sf = np.ones(len(Q))      # soluk: uç incelmek yerine saydamlaşır (mürekkep biter)
    if uc[0] > 0: W = W*np.clip(u/uc[0], en_az, 1)**.8; sf = sf*np.clip(u/uc[0]+.04, 0, 1) if soluk else sf
    if uc[1] > 0: W = W*np.clip((1-u)/uc[1], en_az, 1)**.8; sf = sf*np.clip((1-u)/uc[1]+.04, 0, 1) if soluk else sf
    q_ = np.arange(len(Q))*1.5/tane+tohum*137; W = W*(1+titre*(_u[q_.astype(int) % 4096] if tane == 1 else np.interp(q_ % 4095, np.arange(4096), _u))); m = float(W.max())/2+yum+2; x0, y0 = max(0, int(Q[:, 0].min()-m)), max(0, int(Q[:, 1].min()-m)); x1, y1 = min(w_, int(Q[:, 0].max()+m)+2), min(h_, int(Q[:, 1].max()+m)+2)
    if x1-x0 < 2 or y1-y0 < 2: return None
    k = np.zeros((y1-y0, x1-x0), np.uint8); cv2.polylines(k, [np.round((Q-(x0, y0))*8).astype(np.int32)], False, 1, int(2*m)+1, cv2.LINE_8, 3); ys, xs = np.nonzero(k); D, i = cKDTree(Q).query(np.c_[xs+x0, ys+y0].astype(np.float64), workers=1); t = np.gradient(Q, axis=0); t /= np.maximum(np.hypot(t[:, 0], t[:, 1]), 1e-9)[:, None]; sg = (xs+x0-Q[i, 0])*-t[i, 1]+(ys+y0-Q[i, 1])*t[i, 0]
    a = np.clip((W[i]/2-D)/yum+.5, 0, 1)*sf[i]
    if kuru > 0: v = sg/np.maximum(W[i]/2, .5); l = _lif[((v*26+tohum*61).astype(int)) % 512, ((L[i]*.9+tohum*211).astype(int)) % 1024] if tane == 1 else map_coordinates(_lif, [(v*26+tohum*61) % 511, (L[i]*.9/tane+tohum*211) % 1023], order=1); a = a*(1-kuru*np.clip(.5+l*.6, 0, 1))
    A = np.zeros((y1-y0, x1-x0), f32); A[ys, xs] = a; return A, (slice(y0, y1), slice(x0, x1))
def firca(C, P, w, renk, a=1., kuru=.3, uc=(.12, .2), tohum=0, yum=1.1, titre=.10, carp=False, soluk=False, tane=1.):
    """çizgiyi C'ye boyar. carp: rengi üstüne koymak yerine çarpar (ince gölge taraması)"""
    q = iz(C.shape[:2], P, w, kuru, uc, tohum, yum, titre, soluk, tane)
    if q is None: return C
    A, sl = q; A = A[..., None]*a; R = np.asarray(renk, f32); f = C[sl]; f *= (1-A*(1-R)) if carp else (1-A)
    if not carp: f += A*R
    return C
