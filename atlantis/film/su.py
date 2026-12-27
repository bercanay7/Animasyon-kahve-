"""Ebru teknesi: bütün film suyun üstünde yüzen boyadır.
Tek fizik: damla boyayı iter (alan korunur), iğne ve tarak boyayı sürükler, batan boya suyun dibine iner.
Harita işlevleri TERS çalışır: çıktı pikseli p, kaynakta nereden geldi (matematiksel ebru: damla, çizgi, girdap)."""
import os, math, functools, zlib
import numpy as np, cv2, skia
from numba import njit, prange
f32 = np.float32
W, H = 1920, 1080
YER = os.path.dirname(os.path.abspath(__file__)); DOKU = os.environ.get('AT_DOKU', '/tmp/claude-0/s/591165240433/scratchpad/at/doku'); os.makedirs(DOKU, exist_ok=True)

# ---- toprak boyalar
R = dict(su='#e9dfc6', krem='#f3ead4', beyaz='#fbf6e8', is_='#1b1a1f', gece='#0b1230', civit='#18285c', lacivert='#22408a', mavi='#3f74b4', acik='#8fb9cf', turkuaz='#1f8287', yesim='#5fae9f',
         zeytin='#55652f', yesil='#2f5a3b', fistik='#93a052', asi='#8c3f24', kiremit='#b9603a', toprak='#6b4226', bal='#c98b3a', kum='#dcbc86', zirnik='#e8a92c', altin='#d99a22', isik='#ffd866',
         tunc='#a5682a', kalay='#aab4bb', gumus='#d6dbdd', gulbahar='#8e1f2c', nar='#c4392f', mercan='#e2694a', gul='#dd9a8d', ten='#d9a27c', ten2='#b27650', tenk='#8a5235', mor='#4b2c52', kor='#ff7a2a')
def rgb(c):
    if isinstance(c, str): c = R.get(c, c); return tuple(int(c[i:i+2], 16) for i in (1, 3, 5))
    return tuple(c)
def ren(c, a=1.): r, g, b = rgb(c); return skia.Color(int(r), int(g), int(b), int(round(255*max(0, min(1, a)))))
def kar(a, b, u): a, b = rgb(a), rgb(b); return tuple(a[i]+(b[i]-a[i])*u for i in range(3))
def yumusak(u): u = max(0., min(1., u)); return u*u*(3-2*u)
def ara(t, a, b): return yumusak((t-a)/(b-a)) if b != a else float(t >= a)
def gecis(t, a, b, c, d): return ara(t, a, b)*(1-ara(t, c, d))

# ---- ebru desenleri: tekneye sırayla atılan damla ve çekilen taraklar
@njit(parallel=True, fastmath=True, cache=True)
def _desen(N, ops, sx, sy):
    out = np.zeros((N, N), np.uint8); m = ops.shape[0]
    for j in prange(N):
        for i in range(N):
            x = (i+.5)/N*sx; y = (j+.5)/N*sy; c = 0
            for k in range(m-1, -1, -1):
                o = ops[k]; q = o[0]
                if q == 0:
                    dx = x-o[1]; dy = y-o[2]; dx -= math.floor(dx+.5); dy -= math.floor(dy+.5); d = dx*dx+dy*dy; r = o[3]*o[3]
                    if d < r: c = int(o[4]); break
                    q2 = min(.2, 110*r)
                    if d > q2: continue
                    g = (d/q2-.3)/.7; g = 1. if g < 0 else 1-g*g*(3-2*g); s = (math.sqrt(1-r/d)-1)*g; x += dx*s; y += dy*s
                elif q == 1:
                    ca = math.cos(o[1]); sa = math.sin(o[1]); u = -x*sa+y*ca-o[3]; d = abs((u/o[2]) % 1.0-.5)*o[2]; f = o[4]*math.exp(-(o[2]*.5-d)/o[5]); x -= ca*f; y -= sa*f
                elif q == 2:
                    dx = x-o[1]; dy = y-o[2]; dx -= math.floor(dx+.5); dy -= math.floor(dy+.5); d = math.sqrt(dx*dx+dy*dy); a = -o[3]*math.exp(-d/o[4]); ca = math.cos(a); sa = math.sin(a); x += dx*ca-dy*sa-dx; y += dx*sa+dy*ca-dy
                elif q == 3:
                    ca = math.cos(o[1]); sa = math.sin(o[1]); u = x*ca+y*sa; f = o[3]*math.sin(u/o[2]*6.2832+o[4]); x -= -sa*f; y -= ca*f
            out[j, i] = c
    return out
def damlalar(r, n, rmin, rmax, renk=(1, 2, 3, 4), alan=1.25, us=1.6): o = []; [o.append((0, r.random(), r.random(), rmin+(rmax-rmin)*r.random()**us, renk[i % len(renk)], 0)) for i in range(n)]; return o
def tara(aci, ara_, kay, guc, keskin): return (1, math.radians(aci), ara_, kay, guc, keskin)
def girdaplar(k, A, r_, kaydir=.5): return [(2, (i+.5+(kaydir if j % 2 else 0))/k, (j+.5)/k, A*(1 if (i+j) % 2 else -1), r_, 0) for j in range(k) for i in range(k)]
def _ops(ad):
    r = np.random.default_rng(zlib.crc32(ad.encode())); B = damlalar(r, 420, .012, .062)
    gg = [tara(0, 1/8, 0, .16, .018), tara(180, 1/8, 1/16, .16, .018)]
    return dict(battal=B, iri=damlalar(r, 150, .02, .11), ince=damlalar(r, 1500, .006, .026),
        kumlu=damlalar(r, 260, .03, .09, (1, 1, 2))+damlalar(r, 2600, .002, .0065, (3, 4, 3)),
        gelgit=B+gg, dalga=damlalar(r, 700, .008, .04)+[tara(0, 1/14, 0, .22, .012), tara(180, 1/14, 1/28, .22, .012), (3, 0, .25, .011, 0, 0)],
        tarakli=B+gg+[tara(90, 1/32, 0, .05, .006)], kumas=damlalar(r, 700, .008, .034)+[tara(90, 1/20, 0, .5, .012), tara(90, 1/48, .01, .25, .005)],
        sal=B+gg+[tara(90, 1/24, 0, .06, .008)]+girdaplar(4, 1.9, .055), bulbul=B+gg+girdaplar(6, 6.5, .034), hafif=damlalar(r, 90, .04, .2),
        sacak=damlalar(r, 900, .006, .03)+[tara(90, 1/32, 0, .7, .007), (3, math.pi/2, 1/3, .02, 0, 0)], tas=damlalar(r, 900, .012, .034, (1, 2, 3, 1, 4))).get(ad)
@functools.lru_cache(None)
def pay(ad, N=2048):
    p = f'{DOKU}/{ad}_{N}t.npz'
    if os.path.exists(p): return np.load(p)['a']
    d = _desen(N*2, np.array([tuple(list(o)+[0]*(6-len(o))) for o in _ops(ad)], np.float64), 1., 1.); a = np.stack([cv2.resize((d == k).astype(f32), (N, N), interpolation=cv2.INTER_AREA) for k in range(5)], -1); np.savez_compressed(p, a=a.astype(np.float16)); return a
def _dikissiz(r, N, s): g = np.tile(r.standard_normal((N, N)).astype(f32), (1, 1)); g = cv2.copyMakeBorder(g, 4*s, 4*s, 4*s, 4*s, cv2.BORDER_WRAP); return cv2.GaussianBlur(g, (0, 0), s)[4*s:-4*s, 4*s:-4*s]
@functools.lru_cache(None)
def zerre(N=2048):
    r = np.random.default_rng(5); a = cv2.GaussianBlur(r.standard_normal((N, N)).astype(f32), (0, 0), 1.5); b = _dikissiz(r, N, 28); a /= a.std(); b /= b.std(); return a*.022+b*.028
@functools.lru_cache(40)          # her biri 16 MB; sınırsızken dört işlem belleği doldurdu
def _desen_im(ad, renkler, goz):
    a = np.asarray(pay(ad), f32); k = np.array([rgb(c) for c in renkler], f32); im = (a[..., :len(k), None]*k[None, None]).sum(2); im *= (1+zerre())[..., None]
    if goz:                                                                    # öd gözleri: suyun boyayı açtığı iğne başı delikler
        r = np.random.default_rng(zlib.crc32(ad.encode())+7); m = np.zeros(im.shape[:2], f32)
        for _ in range(goz): cv2.circle(m, (int(r.integers(0, m.shape[1]*8)), int(r.integers(0, m.shape[0]*8))), int(16*(.7+2.6*r.random()**3)), 1., -1, cv2.LINE_AA, 3)
        im = im*(1-m[..., None]*.8)+np.array(rgb('krem'), f32)*m[..., None]*.8
    o = np.dstack([np.clip(im, 0, 255), np.full(im.shape[:2], 255, f32)]).astype(np.uint8); return skia.Image.fromarray(np.ascontiguousarray(o), colorType=skia.kRGBA_8888_ColorType).makeRasterImage()
def boya(ad, renkler, k=1., aci=0., x=0., y=0., goz=110):
    """desen boyası: k=1 iken 1024 piksellik desen 1024 birim"""
    renkler = tuple((list(renkler)+[renkler[-1]]*5)[:5]); m = skia.Matrix(); m.setRotate(aci); m.preScale(k/2, k/2); m.postTranslate(x, y)
    return skia.Paint(AntiAlias=True, Shader=_desen_im(ad, renkler, goz).makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), m))
def duz(c, a=1.): return skia.Paint(AntiAlias=True, Color=ren(c, a))

# ---- yol yardımcıları
def yol(P, kapali=True, ger=.5):
    """noktalardan geçen yumuşak eğri (Catmull-Rom); (x,y,1) köşe demektir"""
    P = [tuple(p)+(0,)*(3-len(p)) for p in P]; n = len(P); p = skia.Path(); p.moveTo(P[0][0], P[0][1])
    for i in range(n if kapali else n-1):
        a, b, c, d = (P[(i-1) % n] if kapali or i else P[0]), P[i], P[(i+1) % n], (P[(i+2) % n] if kapali or i+2 < n else P[n-1])
        k1 = 0 if b[2] else ger/3*2*.5; k2 = 0 if c[2] else ger/3*2*.5
        p.cubicTo(b[0]+(c[0]-a[0])*k1, b[1]+(c[1]-a[1])*k1, c[0]-(d[0]-b[0])*k2, c[1]-(d[1]-b[1])*k2, c[0], c[1])
    if kapali: p.close()
    return p
def cizgi(P, **k): return yol(P, False, **k)
def daire(x, y, r, ry=None): p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x-r, y-(ry or r), x+r, y+(ry or r))); return p
def halka(x, y, r1, r2, ry=1.): p = daire(x, y, r1, r1*ry); p.addPath(daire(x, y, r2, r2*ry)); p.setFillType(skia.PathFillType.kEvenOdd); return p
def dik(x, y, w, h, r=0.): p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)); return p
def serit(P, G, n=24):
    """değişken kalınlıkta fırça: P orta çizgi, G yarı kalınlıklar"""
    P = np.array(P, float); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; s /= s[-1]; u = np.linspace(0, 1, n)
    from numpy import interp
    if len(P) > 2:
        m = np.gradient(P, s, axis=0); q = np.empty((n, 2))
        for i, v in enumerate(u):
            k = min(max(np.searchsorted(s, v)-1, 0), len(s)-2); h = s[k+1]-s[k]; w = (v-s[k])/h; q[i] = (2*w**3-3*w**2+1)*P[k]+(w**3-2*w**2+w)*h*m[k]+(-2*w**3+3*w**2)*P[k+1]+(w**3-w**2)*h*m[k+1]
    else: q = P[0]+(P[1]-P[0])*u[:, None]
    g = interp(u, np.linspace(0, 1, len(G)), G); d = np.gradient(q, axis=0); L = np.hypot(*d.T)+1e-6; N = np.c_[-d[:, 1]/L, d[:, 0]/L]*g[:, None]; o = np.r_[q+N, (q-N)[::-1]]; p = skia.Path(); p.moveTo(*o[0]); [p.lineTo(*v) for v in o[1:]]; p.close(); return p

class Kat:
    """suyun yüzünde bir boya katı"""
    def __init__(s, S=1., w=W, h=H): s.S = S; s.w, s.h = int(round(w*S)), int(round(h*S)); s.yuzey = skia.Surface(s.w, s.h); s.c = s.yuzey.getCanvas(); s.c.clear(0); s.c.scale(S, S)
    def al(s): return s.yuzey.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
def koy(c, p, dolgu, bant=(), kontur=None, a=1.):
    """şekil: desen dolgu, içeride iç içe damla bantları (geniş → dar), dışta ince çizgi"""
    if a < 1: c.saveLayerAlpha(None, int(255*max(0, a)))
    c.drawPath(p, dolgu)
    if bant:
        c.save(); c.clipPath(p, True)
        for r_, w in bant: q = r_ if isinstance(r_, skia.Paint) else duz(r_); q = skia.Paint(q); q.setStyle(skia.Paint.kStroke_Style); q.setStrokeWidth(2*w); q.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(p, q)
        c.restore()
    if kontur: c.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=kontur[1], Color=ren(kontur[0]), StrokeJoin=skia.Paint.kRound_Join, StrokeCap=skia.Paint.kRound_Cap))
    if a < 1: c.restore()
def ciz(c, p, renk, w, a=1.): c.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color=ren(renk, a), StrokeJoin=skia.Paint.kRound_Join, StrokeCap=skia.Paint.kRound_Cap))

# ---- su yüzü: haritalar (ters) ve gözün gördüğü kare
class Harita:
    def __init__(s, S=1., w=W, h=H): s.S = S; s.w, s.h = int(round(w*S)), int(round(h*S)); s.x, s.y = _izgara(s.w, s.h, S)
    def damla(s, cx, cy, r):
        """(cx,cy) noktasına r yarıçaplı damla düştü: eski boya dışarı itilir. Damlanın içi maske olarak döner."""
        if r <= 0: return np.zeros_like(s.x)
        s.x, s.y, m = _damla(s.x, s.y, cx, cy, r, 1.2/s.S); return m
    def tarak(s, aci, ara_, kay, guc, keskin): s.x, s.y = _tarak(s.x, s.y, math.radians(aci), ara_, kay, guc, keskin); return s
    def igne(s, x0, y0, aci, guc, en): s.x, s.y = _igne(s.x, s.y, x0, y0, math.radians(aci), guc, en); return s
    def girdap(s, cx, cy, A, r): s.x, s.y = _girdap(s.x, s.y, cx, cy, A, r); return s
    def kamera(s, x, y, k, aci=0.): a = math.radians(aci); X = (s.x-W/2)/k; Y = (s.y-H/2)/k; s.x = (X*math.cos(a)-Y*math.sin(a)+x).astype(f32); s.y = (X*math.sin(a)+Y*math.cos(a)+y).astype(f32); return s
    def dalga(s, t, guc=1.): g = _dalgacik(s.w, s.h, s.S, t); s.x = s.x+g[0]*2.4*guc; s.y = s.y+g[1]*2.4*guc; return s
    def bas(s, im, S=None): S = S or s.S; return cv2.remap(im, (s.x*S-.5).astype(f32), (s.y*S-.5).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
@functools.lru_cache(4)
def _izg(w, h, S): return np.meshgrid(((np.arange(w)+.5)/S).astype(f32), ((np.arange(h)+.5)/S).astype(f32))
def _izgara(w, h, S): x, y = _izg(w, h, S); return x.copy(), y.copy()
@njit(parallel=True, fastmath=True, cache=True)
def _damla(X, Y, cx, cy, r, kenar):
    h, w = X.shape; A = np.empty_like(X); B = np.empty_like(X); M = np.zeros_like(X); r2 = r*r
    for j in prange(h):
        for i in range(w):
            dx = X[j, i]-cx; dy = Y[j, i]-cy; d2 = dx*dx+dy*dy; d = math.sqrt(d2); M[j, i] = min(1., max(0., (r-d)/kenar+.5))
            if d2 <= r2*1.0001: s = 0.012
            else: s = math.sqrt(1-r2/d2)
            A[j, i] = cx+dx*s; B[j, i] = cy+dy*s
    return A, B, M
@njit(parallel=True, fastmath=True, cache=True)
def _tarak(X, Y, a, ar, kay, guc, keskin):
    h, w = X.shape; A = np.empty_like(X); B = np.empty_like(X); ca = math.cos(a); sa = math.sin(a)
    for j in prange(h):
        for i in range(w): u = -X[j, i]*sa+Y[j, i]*ca-kay; d = abs((u/ar) % 1.0-.5)*ar; f = guc*math.exp(-(ar*.5-d)/keskin); A[j, i] = X[j, i]-ca*f; B[j, i] = Y[j, i]-sa*f
    return A, B
@njit(parallel=True, fastmath=True, cache=True)
def _igne(X, Y, x0, y0, a, guc, en):
    h, w = X.shape; A = np.empty_like(X); B = np.empty_like(X); ca = math.cos(a); sa = math.sin(a)
    for j in prange(h):
        for i in range(w): u = abs(-(X[j, i]-x0)*sa+(Y[j, i]-y0)*ca); f = guc*math.exp(-u/en); A[j, i] = X[j, i]-ca*f; B[j, i] = Y[j, i]-sa*f
    return A, B
@njit(parallel=True, fastmath=True, cache=True)
def _girdap(X, Y, cx, cy, G, r):
    h, w = X.shape; A = np.empty_like(X); B = np.empty_like(X)
    for j in prange(h):
        for i in range(w): dx = X[j, i]-cx; dy = Y[j, i]-cy; d = math.sqrt(dx*dx+dy*dy); a = -G*math.exp(-(d/r)**2*.5); c = math.cos(a); s = math.sin(a); A[j, i] = cx+dx*c-dy*s; B[j, i] = cy+dx*s+dy*c
    return A, B
_D = [(.0031, .0052, .31, .4, 1.), (-.0061, .0037, .43, 1.7, .8), (.0093, -.0048, .37, 3.1, .55), (.0047, .0121, .52, 5.2, .45), (-.0163, .0102, .61, 2.2, .3), (.0212, .0147, .71, 4.4, .22), (.0121, -.0236, .66, .9, .2), (-.0310, -.0118, .83, 3.7, .13)]
@functools.lru_cache(2)
def _dalgacik(w, h, S, t):
    """küçük boyda hesaplanan yavaş su eğimi: (gx, gy)"""
    n = 8; x = np.arange(0, W+n, n, f32)[None]; y = np.arange(0, H+n, n, f32)[:, None]; gx = np.zeros((y.size, x.size), f32); gy = gx.copy()
    for a, b, o, f, g in _D: s = np.cos(x*a*1.25+y*b*1.25+t*o*1.35+f)*g; k = math.hypot(a, b); gx += s*a/k; gy += s*b/k
    M = np.array([[1/(n*S), 0, .5/(n*S)-.0], [0, 1/(n*S), .5/(n*S)]], f32); q = lambda v: cv2.warpAffine(v, M, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE); return q(gx), q(gy)
@njit(parallel=True, fastmath=True, cache=True)
def _taban(U, B, su, golge):
    """U: boya (premul RGBA u8), B: boyanın bulanık alfası (dipteki gölge)"""
    h, w = U.shape[:2]; O = np.empty((h, w, 3), np.uint8)
    for j in prange(h):
        for i in range(w):
            a = U[j, i, 3]/255.; k = 1-golge*B[j, i]/255.*(1-a)
            for c in range(3): O[j, i, c] = int(min(255., max(0., su[j, i, c]*k*(1-a)+U[j, i, c]+.5)))
    return O
@njit(parallel=True, fastmath=True, cache=True)
def _parla(R, G1, G2, par, isik):
    h, w = R.shape[:2]; O = np.empty((h, w, 3), np.uint8)
    for j in prange(h):
        for i in range(w):
            gx = G1[j, i]; gy = G2[j, i]; e = gx*.8-gy*.6; p = max(0., 1-abs(e-1.05)/.34); p = p*p*(3-2*p)*par; q = 1+.035*(gx+gy)
            for c in range(3): v = R[j, i, c]*q; v = v+(isik[c]-v)*p; O[j, i, c] = 0 if v < 0 else 255 if v > 255 else int(v+.5)
    return O
@njit(parallel=True, fastmath=True, cache=True)
def _halkalar(X, Y, L):
    """düşen damlanın halka dalgaları: L satırı (x, y, yaş, güç)"""
    h, w = X.shape; A = np.zeros_like(X); B = np.zeros_like(X)
    for j in prange(h):
        for i in range(w):
            for k in range(L.shape[0]):
                dx = X[j, i]-L[k, 0]; dy = Y[j, i]-L[k, 1]; d = math.sqrt(dx*dx+dy*dy)+1e-3; y = L[k, 2]; f = d-y*330.; g = L[k, 3]*math.exp(-(f/95.)**2)*math.exp(-y*.85)*math.sin(f*.085)/(1+d*.0016); A[j, i] += dx/d*g; B[j, i] += dy/d*g
    return A, B
@functools.lru_cache(8)
def su_rengi(w, h, a='su', b='kum', guc=.35):
    """kitreli suyun kendisi: süt gibi, kenarlara doğru koyulur"""
    y, x = np.mgrid[0:h, 0:w].astype(f32); r = np.random.default_rng(3); n = cv2.resize(cv2.GaussianBlur(r.standard_normal((36, 64)).astype(f32), (0, 0), 2.2), (w, h), interpolation=cv2.INTER_CUBIC); d = np.hypot((x/w-.5)*1.05, (y/h-.5)*.95); m = np.clip((d-.25)/.55, 0, 1)[..., None]*guc+np.clip(n, -1, 1)[..., None]*.10
    return (np.array(rgb(a), f32)*(1-m)+np.array(rgb(b), f32)*m).astype(f32)
def taban(U, S=1., su=('su', 'kum', .35), golge=.42):
    """boya katı + su → opak resim (parıltısız)"""
    h, w = U.shape[:2]; k = 4; A = cv2.resize(U[..., 3], (w//k, h//k), interpolation=cv2.INTER_AREA)
    if A.min() == 255: return U[..., :3].copy()
    A = cv2.GaussianBlur(A, (0, 0), 9*S/k*2); A = cv2.warpAffine(A, np.array([[1, 0, 14*S/k], [0, 1, 20*S/k]], f32), (w//k, h//k)); return _taban(U, cv2.resize(A, (w, h), interpolation=cv2.INTER_LINEAR), su_rengi(w, h, *su), golge)
def parla(I, t, S=1., par=.13, isik=(255, 252, 240), halkalar=()):
    """suyun kendi kıpırtısı ve ışığı; en son uygulanır. halkalar: [(x, y, düşme anı, güç)]"""
    h, w = I.shape[:2]; g1, g2 = _dalgacik(w, h, S, t); m = Harita(S, w/S, h/S).dalga(t); L = [(x, y, t-t0, k) for x, y, t0, k in halkalar if 0 <= t-t0 < 6]
    if L: a, b = _halkalar(m.x, m.y, np.array(L, f32)); m.x = m.x+a*5; m.y = m.y+b*5; g1 = g1+a*1.3; g2 = g2+b*1.3
    return _parla(m.bas(I), g1, g2, par, np.array(isik, f32))
def goz(U, t, S=1., **k): return parla(taban(U, S, **{q: k[q] for q in ('su', 'golge') if q in k}), t, S, **{q: k[q] for q in ('par', 'isik', 'halkalar') if q in k})
def ustune(A, B, m=None):
    """B, A'nın üstüne (premul). m: 0..1 maske"""
    return _ust(A, B, np.ones(A.shape[:2], f32) if m is None else m.astype(f32))
@njit(parallel=True, fastmath=True, cache=True)
def _ust(A, B, m):
    h, w = A.shape[:2]; O = np.empty_like(A)
    for j in prange(h):
        for i in range(w):
            k = m[j, i]; a = 1-B[j, i, 3]/255.*k
            for c in range(4): O[j, i, c] = int(min(255., A[j, i, c]*a+B[j, i, c]*k+.5))
    return O
def karistir(A, B, m): """m: maske; içeride B, dışarıda A (iki tam sahne)"""; return _kar(A, B, m.astype(f32) if isinstance(m, np.ndarray) else np.full(A.shape[:2], m, f32))
@njit(parallel=True, fastmath=True, cache=True)
def _kar(A, B, m):
    h, w = A.shape[:2]; O = np.empty_like(A)
    for j in prange(h):
        for i in range(w):
            k = m[j, i]
            for c in range(A.shape[2]): O[j, i, c] = int(A[j, i, c]*(1-k)+B[j, i, c]*k+.5)
    return O
def yaz(im, p): cv2.imwrite(p, im[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 92])
