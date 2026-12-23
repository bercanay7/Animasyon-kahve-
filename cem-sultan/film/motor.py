"""Tahta baskı motoru (cv2 + numpy). Sayfa taramasından mürekkep ayrılır, kâğıda basılır; altın ve mühür 3B parçalardır.
Ortam: HAM (sayfalar cao/N.jpg), VAR (parmak/goz/muhur png)."""
import cv2, numpy as np, os, json, re, math
from PIL import Image, ImageDraw, ImageFont
cv2.setNumThreads(1); W, H = 1920, 1080; KOK = os.environ.get('CEM', '/tmp/claude-0/s/168265060195/scratchpad/cem'); BU = os.path.dirname(os.path.abspath(__file__))
KAGIT = np.array((172, 211, 230), np.float32)/255; MUR = np.array((14, 19, 28), np.float32)/255          # BGR
f32 = np.float32
# ── zaman ──
_z = open(BU+'/../zaman.js').read(); CUES = json.loads(re.search(r'CUES=(\{.*?\});', _z)[1]); WORDS = json.loads(re.search(r'WORDS=(\[.*?\]);', _z, re.S)[1])
C = lambda k: CUES[k]['s']; CE = lambda k: CUES[k]['e']
def A(s): k, w = s.split('@'); return next(q['s'] for q in WORDS if q['id'] == k and q['w'].startswith(w))
cl = lambda x, a=0., b=1.: max(a, min(b, x)); sg = lambda t, a, b: cl((t-a)/max(1e-6, b-a)); io = lambda u: u*u*(3-2*u); io3 = lambda u: 4*u**3 if u < .5 else 1-(-2*u+2)**3/2; ou = lambda u: 1-(1-u)**3; in2 = lambda u: u*u
lerp = lambda a, b, u: a+(b-a)*u
def ob(u, s=1.6): u -= 1; return 1+u*u*((s+1)*u+s)
def kf(t, K):
    if t <= K[0][0]: return K[0][1]
    for a, b in zip(K, K[1:]):
        if t < b[0]: u = (b[2] if len(b) > 2 else io)(sg(t, a[0], b[0])); return tuple(lerp(p, q, u) for p, q in zip(a[1], b[1])) if isinstance(a[1], tuple) else lerp(a[1], b[1], u)
    return K[-1][1]
# ── gürültü ve kâğıt ──
_r = np.random.default_rng(5)
def gur(w, h, s, o=1): return cv2.GaussianBlur(cv2.resize(_r.normal(0, 1, (max(2, h//s), max(2, w//s))).astype(f32), (w, h), interpolation=cv2.INTER_CUBIC), (0, 0), max(.5, s/3))*o
LIF = 1+.035*gur(2400, 1500, 90)+.028*gur(2400, 1500, 7)+.018*gur(2400, 1500, 2); LEKE = np.clip(gur(2400, 1500, 260), 0, 2)*.05
KG = (KAGIT[None, None]*(LIF[..., None]-LEKE[..., None]*np.array((1.5, 1., .6), f32))).astype(f32)
ACI = cv2.resize(_r.random((270, 480)).astype(f32), (W, H), interpolation=cv2.INTER_CUBIC); ACI = (cv2.GaussianBlur(ACI, (0, 0), 7)); ACI = ((ACI-ACI.min())/(ACI.max()-ACI.min())).astype(f32)
yy, xx = np.mgrid[0:H, 0:W].astype(f32)
BOIL = []
for i in range(3): BOIL.append(cv2.convertMaps(xx+gur(W, H, 26, 1.5), yy+gur(W, H, 26, 1.5), cv2.CV_16SC2))
def kagit(dx=0, dy=0, ton=1.): x, y = int(dx) % 480, int(dy) % 420; return KG[y:y+H, x:x+W]*ton
def kaynat(F, t, hz=7): m = BOIL[int(t*hz) % 3]; return cv2.remap(F, m[0], m[1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def isik(F, x=960, y=470, r=.62, k=.75, renk=(.86, .95, 1.04)):
    xs, ys = xx[::4, ::4], yy[::4, ::4]; q = np.sqrt(((xs-x)/W)**2+((ys-y)/W*1.25)**2); g = cv2.resize(np.clip(1-(np.clip(q-r*.35, 0, None)/r)**1.6*k, .06, 1).astype(f32), (W, H), interpolation=cv2.INTER_LINEAR); cv2.multiply(F, cv2.merge((g, g, g)).astype(f32), dst=F); return F
# ── sayfadan parça ──
_S = {}
def sayfa(n):
    if n not in _S: im = cv2.imread(f'{KOK}/ham/cao/{n}.jpg'); g = im.min(axis=2).astype(f32); bg = cv2.GaussianBlur(cv2.dilate(cv2.resize(g, None, fx=.125, fy=.125, interpolation=cv2.INTER_AREA), np.ones((9, 9))), (0, 0), 6); g /= np.maximum(cv2.resize(bg, (g.shape[1], g.shape[0])), 60); _S[n] = 1-np.clip((g-.42)/.40, 0, 1)
    if n == 9: _S[n][1066:1238, 1046:1091] = 0       # evlerin arasındaki direkli figür küçük ekranda asılı insan okunuyordu
    if n == 45: _S[n][1612:1752, 1172:1206] = 0      # mürekkep lekesi
    return _S[n]
class P:   # ink: mürekkep 0..1, mask: kâğıt kesiği (None: bütün dikdörtgen), o: sayfadaki köşe, k: büyütme
    def __init__(s, ink, mask=None, o=(0, 0), k=1.): s.ink, s.mask, s.o, s.k = ink, mask, o, k
    def yer(s, x, y): return ((x-s.o[0])*s.k, (y-s.o[1])*s.k)
def keskin(a, k, g=2.6): b = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); b = cv2.GaussianBlur(b, (0, 0), max(.5, k*.32)); return np.clip((b-.5)*g+.5, 0, 1).astype(f32)
def blok(n, x0, y0, x1, y1, k): return P(keskin(sayfa(n)[y0:y1, x0:x1], k), None, (x0, y0), k)
def kes(n, poly, k, pay=5, temiz=()):
    q = np.array(poly, f32); x0, y0 = (q.min(0)-pay*2).astype(int); x1, y1 = (q.max(0)+pay*2).astype(int); a = sayfa(n)[y0:y1, x0:x1].copy()
    m = np.zeros(a.shape, np.uint8); cv2.fillPoly(m, [np.round((q-(x0, y0))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); a *= (m/255.).astype(f32)
    for z in temiz: cv2.fillPoly(a, [np.round(np.array(z)-(x0, y0)).astype(np.int32)], 0)
    M = cv2.GaussianBlur(cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (pay*2+1,)*2)).astype(f32)/255, (0, 0), 1.2); return P(keskin(a, k), np.clip((cv2.resize(M, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)-.5)*4+.5, 0, 1).astype(f32), (x0, y0), k)
def MT(p, dx, dy, X, Y, s=1., r=0., sx=1., sy=1.):   # sayfa noktası (dx,dy) ekranda (X,Y); s: sayfa pikseli başına ekran pikseli
    q = s/p.k; c, n = math.cos(r)*q, math.sin(r)*q; a, b = p.yer(dx, dy); return np.array(((c*sx, -n*sy, X-c*sx*a+n*sy*b), (n*sx, c*sy, Y-n*sx*a-c*sy*b)), f32)
def warp(a, M): return cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR if abs(M[0, 0])+abs(M[0, 1]) > .55 else cv2.INTER_AREA)
def warpk(a, M, k): x0, y0, x1, y1 = k; N = M.copy(); N[0, 2] -= x0; N[1, 2] -= y0; return cv2.warpAffine(a, N, (x1-x0, y1-y0), flags=cv2.INTER_LINEAR if abs(M[0, 0])+abs(M[0, 1]) > .55 else cv2.INTER_AREA)
def carp(D, m): cv2.multiply(D, cv2.merge((m, m, m)), dst=D); return D
def bas(F, p, M, a=1., acil=1., ton=1.05, golge=.45, renk=MUR, off=(10, 14)):
    """parçayı kâğıda basar (yalnız kapladığı alanda); acil 0..1: mürekkep lekeler hâlinde belirir"""
    h, w = p.ink.shape; q = np.array([M@np.array((x, y, 1), f32) for x in (0, w) for y in (0, h)]); e = 36 if p.mask is not None and golge else 2
    k = (max(0, int(q[:, 0].min())-e), max(0, int(q[:, 1].min())-e), min(W, int(q[:, 0].max())+e+2), min(H, int(q[:, 1].max())+e+2))
    if k[2]-k[0] < 3 or k[3]-k[1] < 3: return F
    x0, y0, x1, y1 = k; D = F[y0:y1, x0:x1]; D = np.ascontiguousarray(D); i = warpk(p.ink, M, k)
    if p.mask is not None:
        m = warpk(p.mask, M, k)
        if a != 1: m *= a
        if golge:
            z = (max(2, (x1-x0)//4), max(2, (y1-y0)//4)); g = cv2.GaussianBlur(cv2.warpAffine(cv2.resize(m, z), np.array(((1, 0, off[0]/4), (0, 1, off[1]/4)), f32), z), (0, 0), 3.2); carp(D, 1-golge*cv2.resize(g, (x1-x0, y1-y0)))
        carp(D, 1-m); K = KG[200+y0:200+y1, 100+x0:100+x1]*f32(ton); D += carp(K, m)
    if acil < 1: i = i*np.clip((acil*1.35-ACI[y0:y1, x0:x1])*6, 0, 1)
    if a != 1: i = i*f32(a)
    carp(D, 1-i); D += cv2.merge([i*f32(c) for c in renk]); F[y0:y1, x0:x1] = D; return F
# ── renkli parça (altın, mühür) ──
class R:
    def __init__(s, yol, kirp=None, boy=None, carp=1.):
        im = Image.open(yol).convert('RGBA'); im = im.crop(kirp) if kirp else im; im = im.resize(boy, Image.LANCZOS) if boy else im; a = np.asarray(im).astype(f32)/255; s.a = a[..., 3].copy(); s.c = a[..., 2::-1]*s.a[..., None]*carp; s.w, s.h = im.size
def koy(F, r, X, Y, s=1., rot=0., sx=1., sy=1., a=1., par=1., golge=.5, off=(8, 12), d=None):
    dx, dy = d or (r.w/2, r.h/2); c, n = math.cos(rot)*s, math.sin(rot)*s; M = np.array(((c*sx, -n*sy, 0), (n*sx, c*sy, 0)), f32); M[:, 2] = (X-M[0, 0]*dx-M[0, 1]*dy, Y-M[1, 0]*dx-M[1, 1]*dy)
    k = np.array([M@np.array((p, q, 1), f32) for p in (0, r.w) for q in (0, r.h)]); x0, y0 = np.floor(k.min(0)-28).astype(int); x1, y1 = np.ceil(k.max(0)+40).astype(int); x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x1-x0 < 2 or y1-y0 < 2: return F
    M[:, 2] -= (x0, y0); z = (x1-x0, y1-y0); fl = cv2.INTER_AREA if s < .5 else cv2.INTER_LINEAR; m = cv2.warpAffine(r.a, M, z, flags=fl)*a; q = cv2.warpAffine(r.c, M, z, flags=fl)*(a*par); D = F[y0:y1, x0:x1]
    if golge: g = cv2.GaussianBlur(cv2.warpAffine(m, np.array(((1, 0, off[0]), (0, 1, off[1])), f32), z), (0, 0), 7); D *= (1-golge*g)[..., None]
    D *= (1-m)[..., None]; D += q; return F
# ── yazı ──
FT = {}
def font(ad, b):
    if (ad, b) not in FT: FT[ad, b] = ImageFont.truetype(f'{KOK}/pilot/{ad}.ttf', b)
    return FT[ad, b]
_Y = {}
def yazi(F, s, x, y, b=60, ad='serif', a=1., renk=(30, 20, 14), hiza='m', serit=False, aralik=0):
    if a <= 0: return F
    k = (s, b, ad, renk, serit, aralik)
    if k not in _Y:
        f = font(ad, b); L = [f.getlength(c)+aralik for c in s] if aralik else [f.getlength(s)]; w = int(sum(L))+60; h = int(b*1.5); im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        if serit: d.rectangle((0, 0, w, h), fill=(236, 219, 184, 255))
        X = 30
        if aralik:
            for c, l in zip(s, L): d.text((X, h*.5), c, font=f, fill=renk+(255,), anchor='lm'); X += l
        else: d.text((X, h*.5), s, font=f, fill=renk+(255,), anchor='lm')
        q = np.asarray(im).astype(f32)/255; r = R.__new__(R); r.a = q[..., 3].copy(); r.c = q[..., 2::-1]*r.a[..., None]; r.w, r.h = w, h; _Y[k] = r
    r = _Y[k]; return koy(F, r, x+(r.w/2 if hiza == 'l' else 0), y, a=a, golge=.35 if serit else 0, off=(5, 7))
kunye = lambda F, t, a, b, s, x=60, y=104, bo=74: yazi(F, s, x, y+14*(1-ou(sg(t, a, a+.35))), bo, 'serif', sg(t, a, a+.3)*(1-sg(t, b-.3, b)), hiza='l', serit=True)
