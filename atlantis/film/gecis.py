"""Geçişler: hiçbiri kesme değildir, hepsi suda olur. A ve B opak resim, u 0→1."""
from su import *
from su import _izgara
def _gi(u): return u*u*(3-2*u)
def damla(A, B, u, S, t, x=W/2, y=H/2, serpme=0, s=0, ters=False):
    """B bir damlanın içinde açılır, A kenara itilip ince damar olur. serpme: önce küçük damlalar serpilir"""
    m = Harita(S, A.shape[1]/S, A.shape[0]/S); m.dalga(t*1.7, 5*math.sin(u*math.pi)); R_ = math.hypot(max(x, W-x), max(y, H-y))*1.12; M = np.zeros_like(m.x); r = np.random.default_rng(s+5); D = []
    for i in range(serpme): z = .05+.38*i/serpme; D.append((r.uniform(60, W-60), r.uniform(50, H-50), z, r.uniform(70, 210)))
    D.append((x, y, .0 if not serpme else .30, None)); xs, ys = m.x.copy(), m.y.copy()
    for X, Y, z, b in sorted(D, key=lambda q: -q[2]):
        v = max(0, (u-z)/(1-z)); q = R_*v**1.55 if b is None else b*(1-(1-min(1, v*2.6))**3)
        if q > 1: k = m.damla(X, Y, q); M = np.maximum(M, k)
    O = karistir(m.bas(A), B, M); e = cv2.GaussianBlur(M, (0, 0), 5*S); kn = np.clip(4*e*(1-e), 0, 1)**3; return _kenar(O, kn.astype(f32), np.array(rgb('krem'), f32))
@njit(parallel=True, fastmath=True, cache=True)
def _kenar(O, k, c):
    for j in prange(O.shape[0]):
        for i in range(O.shape[1]):
            for q in range(3): O[j, i, q] = int(O[j, i, q]+(c[q]-O[j, i, q])*k[j, i]*.85)
    return O
@njit(parallel=True, fastmath=True, cache=True)
def _cephe(X, Y, a, ar, kay, guc, keskin, on, L, isaret):
    """tarağın cephesi ilerler; arkasında boya sürüklenmiş kalır"""
    h, w = X.shape; A = np.empty_like(X); B = np.empty_like(X); M = np.empty_like(X); ca = math.cos(a); sa = math.sin(a)
    for j in prange(h):
        for i in range(w):
            x = X[j, i]; y = Y[j, i]; u = -x*sa+y*ca-kay; k = math.floor(u/ar); d = abs((u/ar) % 1.0-.5)*ar; e = math.exp(-(ar*.5-d)/keskin); v = (on-(x*ca+y*sa)+e*ar*.9)/L; v = 0. if v < 0 else 1. if v > 1 else v; M[j, i] = v
            g = v*2 if v < .5 else 2-2*v; g = g*g*(3-2*g); f = guc*g*(e-.25)*isaret; A[j, i] = x-ca*f; B[j, i] = y-sa*f
    return A, B, M
def tarak(A, B, u, S, t, aci=0., ar=54, guc=430, keskin=11, L=1500):
    """tarak A'yı çizgilere çeker, çizgiler durulunca B'dir"""
    m = Harita(S, A.shape[1]/S, A.shape[0]/S); a = math.radians(aci); c = [q[0]*math.cos(a)+q[1]*math.sin(a) for q in ((0, 0), (W, 0), (0, H), (W, H))]; on = min(c)-ar+(max(c)-min(c)+L+ar)*(u*.35+.65*_gi(u)); X, Y, M = _cephe(m.x, m.y, a, ar, 0, guc, keskin, on, L, 1.); m.x, m.y = X, Y; n = Harita(S, A.shape[1]/S, A.shape[0]/S); X, Y, _ = _cephe(n.x, n.y, a, ar, 0, guc, keskin, on, L, -1.); n.x, n.y = X, Y
    return karistir(m.bas(A), n.bas(B), np.clip((M-.40)/.2, 0, 1))
def girdap(A, B, u, S, t, x=W/2, y=H/2, tur=2.6, r=520):
    """su döner, A girdaba dolanır, çözülünce B'dir"""
    g = math.sin(u*math.pi); g = g*g; a = Harita(S, A.shape[1]/S, A.shape[0]/S).girdap(x, y, tur*6.283*_gi(min(1, u*1.0))*g, r); b = Harita(S, A.shape[1]/S, A.shape[0]/S).girdap(x, y, -tur*6.283*_gi(1-u)*g, r); d = np.hypot(a.x*0+_izgara(a.w, a.h, S)[0]-x, _izgara(a.w, a.h, S)[1]-y)/r; return karistir(a.bas(A), b.bas(B), np.clip((u-.5)/.16+.5+(.8-d)*.5*g, 0, 1))
def bat(A, B, u, S, t):
    """A dibe iner, bulanır, kararır; B dipten yüze çıkar"""
    def in_(I, q):
        if q <= 0: return I
        m = Harita(S, I.shape[1]/S, I.shape[0]/S).dalga(t*1.6, 14*q); m.kamera(W/2, H/2, 1/(1+.16*q)); O = m.bas(I); O = cv2.GaussianBlur(O, (0, 0), max(.01, 16*q*S)); return karistir(O, np.full_like(O, 0)+np.array(rgb('civit'), np.uint8), .75*q)
    return karistir(in_(A, _gi(min(1, u*1.7))), in_(B, _gi(min(1, (1-u)*1.7))), _gi(max(0, min(1, (u-.35)/.3))))
GEC = dict(damla=damla, tarak=tarak, girdap=girdap, bat=bat)
