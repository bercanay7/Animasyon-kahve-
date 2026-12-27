"""Geçişler: hiçbiri kesme değildir, hepsi suda olur. A ve B opak resim, u 0→1."""
from su import *
from su import _izgara
def _gi(u): return u*u*(3-2*u)
def damla(A, B, u, S, t, x=W/2, y=H/2, serpme=0, s=0, ters=False, esnek=1.):
    """B bir damlanın içinde açılır, A kenara itilip ince damar olur. serpme: önce küçük damlalar serpilir"""
    m = Harita(S, A.shape[1]/S, A.shape[0]/S); m.dalga(t*1.7, 5*math.sin(u*math.pi)); R_ = math.hypot(max(x, W-x), max(y, H-y))*1.12; M = np.zeros_like(m.x); r = np.random.default_rng(s+5); D = []
    for i in range(serpme): z = .05+.38*i/serpme; D.append((r.uniform(60, W-60), r.uniform(50, H-50), z, r.uniform(70, 210)))
    D.append((x, y, .0 if not serpme else .30, None)); xs, ys = m.x.copy(), m.y.copy()
    for X, Y, z, b in sorted(D, key=lambda q: -q[2]):
        v = max(0, (u-z)/(1-z)); q = R_*v**1.55 if b is None else b*(1-(1-min(1, v*2.6))**3)
        if q > 1: k = m.damla(X, Y, q); M = np.maximum(M, k)
    if esnek < 1: m.x = (xs+(m.x-xs)*esnek).astype(f32); m.y = (ys+(m.y-ys)*esnek).astype(f32)                                        # yüz bükülmesin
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
def tarak(A, B, u, S, t, aci=0., ar=54, guc=430, keskin=11, L=1500, duzA=False, duzB=False):
    """tarak A'yı çizgilere çeker, çizgiler durulunca B'dir. duzA/duzB: o resimde yüz var, boyası çekilmez; dişler yalnız önünden geçer"""
    m = Harita(S, A.shape[1]/S, A.shape[0]/S); a = math.radians(aci); c = [q[0]*math.cos(a)+q[1]*math.sin(a) for q in ((0, 0), (W, 0), (0, H), (W, H))]; on = min(c)-ar+(max(c)-min(c)+L+ar)*(u*.35+.65*_gi(u)); X, Y, M = _cephe(m.x, m.y, a, ar, 0, 0. if duzA else guc, keskin, on, L, 1.); m.x, m.y = X, Y; n = Harita(S, A.shape[1]/S, A.shape[0]/S); X, Y, _ = _cephe(n.x, n.y, a, ar, 0, 0. if duzB else guc, keskin, on, L, -1.); n.x, n.y = X, Y
    if duzA or duzB: M = np.clip((M-.47)/.05, 0, 1); e = cv2.GaussianBlur(M, (0, 0), 3*S); return _kenar(karistir(m.bas(A), n.bas(B), M), (np.clip(4*e*(1-e), 0, 1)**2).astype(f32), np.array(rgb('krem'), f32))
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
@functools.lru_cache(2)
def bos_kagit(w, h, S):
    """aharlı kâğıt: krem, lifli, hafif bulutlu"""
    r = np.random.default_rng(12); n = cv2.resize(cv2.GaussianBlur(r.standard_normal((68, 120)).astype(f32), (0, 0), 2), (w, h), interpolation=cv2.INTER_CUBIC); f = cv2.GaussianBlur(r.standard_normal((h, w)).astype(f32), (0, 0), .8*max(1, S), sigmaY=.5); lif = np.zeros((h, w), f32)
    for _ in range(340): x, y, a, u = r.uniform(0, w), r.uniform(0, h), r.uniform(0, 6.3), r.uniform(14, 46)*S; cv2.line(lif, (int(x), int(y)), (int(x+u*math.cos(a)), int(y+u*math.sin(a))), float(r.uniform(.3, 1)), 1, cv2.LINE_AA)
    return np.clip(np.array(rgb('#f4ead2'), f32)*(1+.05*n+.018*f/f.std())[..., None]-lif[..., None]*np.array((13, 16, 22), f32), 0, 255).astype(np.uint8)
def kagit(A, B, u, S, t, yon=1):
    """kâğıt suya yatırılır: kenarı kıvrılarak ilerler, ıslandıkça boya arkasından görünür (B: baskılı kâğıt)"""
    h, w = A.shape[:2]; K = bos_kagit(w, h, S); X, Y = _izgara(w, h, S); q = X if yon > 0 else W-X; on = -260+(W+900)*_gi(min(1, u/.8)); e = on+34*np.sin(Y*.0031+1.2)+16*np.sin(Y*.0083); d = e-q                                  # d>0: kâğıdın altında
    m = np.clip(d/3+.5, 0, 1); isl = np.clip((d-360)/420+max(0, u-.72)*3.2, 0, 1); isl = isl*isl*(3-2*isl); O = karistir(K, B, isl.astype(f32)); kiv = np.exp(-(np.clip(d, 0, None)/70)**2)*np.where(d > 0, 1, 0); O = np.clip(O*(1-.30*np.exp(-((d-96)/44)**2)*(d > 0))[..., None]+kiv[..., None]*26, 0, 255).astype(np.uint8)
    g = (1-.42*np.exp(-np.clip(-d, 0, None)/60)*(d <= 0))[..., None]; return karistir(np.clip(A*g, 0, 255).astype(np.uint8), O, m.astype(f32))
def kalk(A, B, u, S, t):
    """kâğıt sudan kaldırılır: yukarı çekilir, altından su yüzü (B) çıkar"""
    h, w = A.shape[:2]; X, Y = _izgara(w, h, S); v = _gi(u); on = H*1.16-(H*1.34)*v+18*np.sin(X*.0036+.8); d = on-Y; m = np.clip(d/3+.5, 0, 1).astype(f32); M = np.array([[1, 0, 0], [0, 1, -90*v*S]], f32); K = cv2.warpAffine(A, M, (w, h), borderMode=cv2.BORDER_REPLICATE); k = np.exp(-(np.clip(d, 0, None)/60)**2)
    K = np.clip(K*(1-.28*np.exp(-((d-86)/40)**2))[..., None]+k[..., None]*24, 0, 255).astype(np.uint8); g = 1-.45*np.exp(-np.clip(-d, 0, None)/80); return karistir(np.clip(B*g[..., None], 0, 255).astype(np.uint8), K, m)
def erit(A, B, u, S, t, guc=26):
    """su bulanır, durulunca öteki resimdir"""
    g = guc*math.sin(u*math.pi); a = Harita(S, A.shape[1]/S, A.shape[0]/S).dalga(t*2.1, g*.6); return karistir(a.bas(A), a.bas(B), _gi(u))
def kap(A, B, u, S, t, x=W/2, y=H, rx=600, ry=143, ters=False):
    """çanağın suyu: A küçülüp kabın içine iner, çevresinde B kalır. ters: B kabın suyundan açılır, bütün kareyi kaplar"""
    if ters: return kap(B, A, 1-u, S, t, x, y, rx, ry)
    v = _gi(u); R1 = 1500*(rx/1500)**v; R2 = 1500*(ry/1500)**v; q = v**1.2; X0 = W/2+(x-W/2)*q; Y0 = H/2+(y-H/2)*q; m = Harita(S, A.shape[1]/S, A.shape[0]/S); X, Y = m.x.copy(), m.y.copy(); dx, dy = X-X0, Y-Y0; gx, gy = min(R1*1.03, max(X0, W-X0)), min(R2*1.03, max(Y0, H-Y0)); ks = max(gx/960, .30, gy/540*(1-q)); ky = max(gy/540, ks*(1-.4*q)); d = np.sqrt((dx/R1)**2+(dy/R2)**2); th = np.arctan2(dy, dx); d = d*(1+.012*np.sin(th*5+t*2)+.008*np.sin(th*9-t*3))
    m.x = (W/2+dx/ks).astype(f32); m.y = (H/2+dy/ky).astype(f32); O = m.bas(A); w = np.clip((1-d)*min(R1, R2*2)/3+.5, 0, 1)*(1-_gi(max(0, (u-.86)/.14))); O = karistir(B, O, w.astype(f32)); e = np.exp(-(((1-d)*min(R1, R2*2)-7)/9)**2)*(1-_gi(max(0, (u-.86)/.14)))*min(1, u*8); return _kenar(O, e.astype(f32), np.array(rgb('krem'), f32))
GEC = dict(kap=kap, damla=damla, tarak=tarak, girdap=girdap, bat=bat, kagit=kagit, kalk=kalk, erit=erit)
