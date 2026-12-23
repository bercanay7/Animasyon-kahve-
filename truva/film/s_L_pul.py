"""Mine pul pul dökülür: üstteki resim (A) hücre hücre kopup düşer, altından B çıkar. Kalkan her pulun kalınlığı, altında gölgesi vardır.
  dok(A, B, t, t0, merkez=(x,y), sure=.7, hucre=120)   A, B: BGR 0..1 kare; merkez: ilk çatlağın ekran yeri (1080p). t0'dan ~sure+.7 sn sonra yalnız B kalır."""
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
def dok(A, B, t, t0, merkez=(1300, 600), sure=.75, hucre=125, tohum=4, omur=.62, sac=.22, kenar=(.42, .70, .86)):
    if t <= t0-.10: return A
    L, kn, K, r = _hucre(hucre, tohum); T = {}; cx, cy = merkez[0]*S, merkez[1]*S; en = math.hypot(max(cx, W-cx), max(cy, H-cy)); bas = np.full(len(r), 1e9, f32)
    for i, (a, b, c, d) in K.items(): bas[i] = t0+sure*(math.hypot((c+d)/2-cx, (a+b)/2-cy)/en)**.85+sac*(r[i, 0]-.35)
    if t >= float(max(bas[i] for i in K))+omur: return B
    M = bas[L]; dur = (M > t); m = dur[..., None]; O = B*(1-m)+A*m; go = cv2.GaussianBlur(dur.astype(f32), (0, 0), 7*S); O *= 1-((~dur)*np.clip(go, 0, 1)*.55)[..., None]                       # duran minenin kenarı alttakine gölge düşürür
    ct = np.clip(1-np.abs(M-t-.05)/.12, 0, 1)*dur*np.clip(1-kn/(2.4*S), 0, 1); O = O*(1-ct[..., None])+ct[..., None]*np.array(kenar, f32); ke = np.clip(1-kn/(2.2*S), 0, 1)*np.clip(1-(M-t)/.5, 0, 1)*dur*.6; O *= (1-ke)[..., None]
    for i in sorted((i for i in K if 0 < t-bas[i] < omur), key=lambda i: -bas[i]):                       # düşen pullar
        a, b, c, d = K[i]; u = t-bas[i]; v = u/omur; g = 2600.*S; px, py = (c+d)/2, (a+b)/2; dx = ((px-cx)/en*260+(r[i, 1]-.5)*260)*S*u; dy = (-90*r[i, 2]-30)*S*u+.5*g*u*u; th = (r[i, 3]-.5)*5.5*u; ta = math.cos(u*(4+7*r[i, 4])); ta = math.copysign(max(.12, abs(ta)), ta); mk = (L[a:b, c:d] == i).astype(f32); h, w = mk.shape
        if h < 3 or w < 3 or a+dy > H: continue
        R = int(math.hypot(h, w)*.55)+6; X, Y = int(px+dx), int(py+dy); x0, y0, x1, y1 = max(0, X-R), max(0, Y-R), min(W, X+R), min(H, Y+R)
        if x1-x0 < 3 or y1-y0 < 3: continue
        cs, sn = math.cos(th), math.sin(th); bu = 1+.16*math.sin(min(1, v*2)*1.5); N = np.array([[cs*bu, -sn*ta*bu, 0], [sn*bu, cs*ta*bu, 0]], np.float64); N[:, 2] = (px+dx-x0, py+dy-y0)-N[:, :2] @ (w/2, h/2); bo = (x1-x0, y1-y0); mm = cv2.warpAffine(mk, N, bo, flags=cv2.INTER_LINEAR); N2 = N.copy(); N2[:, 2] += (2.6*S, 3.4*S); k2 = cv2.warpAffine(mk, N2, bo, flags=cv2.INTER_LINEAR); gm = cv2.GaussianBlur(cv2.warpAffine(mk, N+np.array([[0, 0, 16*S], [0, 0, 26*S]]), bo), (0, 0), 7*S); C = cv2.warpAffine(A[a:b, c:d], N, bo, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); f = O[y0:y1, x0:x1]
        if ta < 0: C = ARKA()[a:a+(y1-y0), c:c+(x1-x0)] if a+(y1-y0) <= H and c+(x1-x0) <= W else np.zeros_like(C)+np.array((.21, .165, .19), f32)      # pulun arkası: koyu, benekli karşı mine
        isk = .62+.75*abs(ta); f *= 1-(gm*.35)[..., None]; f *= (1-k2)[..., None]; f += k2[..., None]*np.array(kenar, f32)*.75; f *= (1-mm)[..., None]; f += (C*isk+.05)*mm[..., None]
    return O
