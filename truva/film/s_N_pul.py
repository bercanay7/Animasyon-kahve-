"""Kralın minesi pul pul dökülür (s_L_pul.py'nin N kopyası): yalnız figürün kendi pulları kopar, altında siyah kalır.
  dok(F, A, al, t, t0, tc, ...)   F: zemin (yerinde değişir), A/al: figür katı ve örtüsü; tc: ilk çatlak, t0: ilk pul"""
from motor import *
@functools.lru_cache(1)
def ARKA():
    r = np.random.default_rng(6); g = cv2.GaussianBlur(r.normal(size=(H, W)).astype(f32), (0, 0), 1.6*max(.5, S)); g /= g.std(); b = cv2.GaussianBlur(r.normal(size=(H, W)).astype(f32), (0, 0), 14*S); b /= b.std(); return (np.array((.20, .155, .18), f32)*(1+.16*b+.10*g)[..., None]+np.array((.20, .20, .22), f32)*(np.clip(g-2.1, 0, 1))[..., None]).astype(f32)
@functools.lru_cache(4)
def _hucre(hucre, tohum):
    """her pikselin pul numarası, pul sınırı uzaklığı ve pulların kutuları"""
    r = np.random.default_rng(tohum); q = 1 if S <= 1 else 3; c = hucre*S/q; h, w = H//q+1, W//q+1; gw, gh = int(w/c)+3, int(h/c)+3; sx = (np.arange(gw)[None]-.5)*c+r.uniform(-.42, .42, (gh, gw))*c; sy = (np.arange(gh)[:, None]-.5)*c+r.uniform(-.42, .42, (gh, gw))*c; y, x = np.mgrid[0:h, 0:w].astype(f32)
    n = cv2.resize(cv2.GaussianBlur(r.normal(size=(h//6+3, w//6+3)).astype(f32), (0, 0), 1.), (w, h), interpolation=cv2.INTER_CUBIC)*c*.16; m = cv2.resize(cv2.GaussianBlur(r.normal(size=(h//6+3, w//6+3)).astype(f32), (0, 0), 1.), (w, h), interpolation=cv2.INTER_CUBIC)*c*.16; X, Y = x+n, y+m; b1 = np.full(x.shape, 1e9, f32); b2 = b1.copy(); L = np.zeros(x.shape, np.int32)
    a, b = np.clip((X/c+.5).astype(int), 0, gw-1), np.clip((Y/c+.5).astype(int), 0, gh-1)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            u, v = np.clip(a+dx, 0, gw-1), np.clip(b+dy, 0, gh-1); d = np.hypot(sx[v, u]-X, sy[v, u]-Y); i = v*gw+u; ayni = i == L; k = (d < b1) & ~ayni; b2 = np.where(k, b1, np.where((d < b2) & ~ayni, d, b2)); L = np.where(k, i, L); b1 = np.where(k, d, b1)
    L = L[:H, :W].copy() if q == 1 else cv2.remap(L.astype(f32), (xx/q).astype(f32), (yy/q).astype(f32), cv2.INTER_NEAREST).astype(np.int32); kn = cv2.resize(np.clip((b2-b1)/2, 0, None)*q, (W, H), interpolation=cv2.INTER_LINEAR); K = {}
    from scipy.ndimage import find_objects
    for i, o in enumerate(find_objects(L+1)):
        if o is not None: K[i] = (o[0].start, o[0].stop, o[1].start, o[1].stop)
    return L, kn, K, r.random((gw*gh, 5))
def dok(F, A, al, t, t0, tc, merkez=(900, 760), sure=.42, hucre=92, tohum=4, omur=.80, sac=.16, kenar=(.50, .80, .98), isk=1.):
    L, kn, K, r = _hucre(hucre, tohum); cx, cy = merkez[0]*S, merkez[1]*S; en = 620*S; n = len(r); say = np.bincount(L.ravel(), minlength=n)[:n]; ort = np.bincount(L.ravel(), weights=al.ravel(), minlength=n)[:n]/np.maximum(say, 1); bas = np.full(n, 1e9, f32); cat = np.full(n, 1e9, f32)
    for i, (a, b, c, d) in K.items():
        if ort[i] > .02: q = math.hypot((c+d)/2-cx, (a+b)/2-cy)/en; bas[i] = t0+sure*q**.85+sac*(r[i, 0]-.35); cat[i] = tc+(t0-tc)*.95*min(1.15, q)+.05*r[i, 1]
    M, C = bas[L], cat[L]; dur = (M > t); m = (dur*al)[..., None]; F *= 1-m; F += A*m
    ck = np.clip((t-C)/.10, 0, 1)*dur*al; ince = np.clip(1.25-kn/(1.7*S+.5), 0, 1)*ck; F *= (1-.92*ince)[..., None]; pa = np.clip(1-np.abs(kn-2.9*S-.5)/(1.5*S+.3), 0, 1)*ck*np.clip(1-(M-t)/.45, .25, 1); F *= (1-.7*pa)[..., None]; F += (pa*.7)[..., None]*np.array(kenar, f32)*isk
    for i in sorted((i for i in K if 0 < t-bas[i] < omur), key=lambda i: -bas[i]):
        a, b, c, d = K[i]; u = t-bas[i]; g = 2500.*S; px, py = (c+d)/2, (a+b)/2; dx = ((px-cx)/en*230+(r[i, 1]-.5)*200)*S*u; dy = (-70*r[i, 2]-10)*S*u+.5*g*u*u; th = (r[i, 3]-.5)*5.*u; ta = math.cos(u*(4+7*r[i, 4])); ta = math.copysign(max(.14, abs(ta)), ta); mk = (L[a:b, c:d] == i).astype(f32)*al[a:b, c:d]; h, w = mk.shape
        if h < 3 or w < 3 or a+dy > H: continue
        R = int(math.hypot(h, w)*.55)+6; X, Y = int(px+dx), int(py+dy); x0, y0, x1, y1 = max(0, X-R), max(0, Y-R), min(W, X+R), min(H, Y+R)
        if x1-x0 < 3 or y1-y0 < 3: continue
        cs, sn = math.cos(th), math.sin(th); N = np.array([[cs, -sn*ta, 0], [sn, cs*ta, 0]], np.float64); N[:, 2] = (px+dx-x0, py+dy-y0)-N[:, :2] @ (w/2, h/2); bo = (x1-x0, y1-y0); mm = cv2.warpAffine(mk, N, bo, flags=cv2.INTER_LINEAR); N2 = N.copy(); N2[:, 2] += (2.4*S, 3.2*S); k2 = cv2.warpAffine(mk, N2, bo, flags=cv2.INTER_LINEAR); P = cv2.warpAffine(A[a:b, c:d], N, bo, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); f = F[y0:y1, x0:x1]
        if ta < 0: P = np.zeros_like(P)+np.array((.21, .165, .19), f32)*isk
        f *= (1-k2)[..., None]; f += k2[..., None]*np.array(kenar, f32)*.75*isk; f *= (1-mm)[..., None]; f += (P*(.62+.75*abs(ta))+.04*isk)*mm[..., None]
    return F
