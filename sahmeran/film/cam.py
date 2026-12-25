"""Camaltı motoru: boya camın arkasında, folyo onun da arkasında, ışık camın önünde.
Cam nesnesine iki kat çizilir: B boya, Y folyo (boyasız bırakılan yer). isle() ikisini ışıkla birleştirir."""
import skia, numpy as np, cv2, math, os
from contextlib import contextmanager
W, H = 1920, 1080; f32 = np.float32; OLC = float(os.environ.get('OLC', 1)); PW, PH = round(W*OLC), round(H*OLC)
def R(h, a=255): return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
SIYAH, ZUMRUT, YESIL, NARC, KIRMIZI, LAC, MAVI, SARI, TEN, AK, PEMBE, MOR = map(R, ('120D12', '0B5A45', '1E8A5C', 'C2461E', 'B3161C', '10285E', '1F62A8', 'E9AE2B', 'EFC49C', 'F4EBD6', 'E58A92', '5A2358'))
ALTIN, GUMUS, KIZILF, YESILF = (1., .74, .26), (.90, .93, .97), (1., .30, .20), (.35, .95, .60)
ss = lambda u: (lambda v: v*v*(3-2*v))(min(1., max(0., u)))
def egri(P, kapali=False, g=.5):
    """noktalardan yumuşak yol (Catmull-Rom)"""
    P = [np.array(p, float) for p in P]; n = len(P); q = skia.Path(); q.moveTo(*map(float, P[0])); K = n if kapali else n-1
    for i in range(K):
        p1, p2 = P[i], P[(i+1) % n]; p0 = P[i-1] if (kapali or i > 0) else p1; p3 = P[(i+2) % n] if (kapali or i+2 < n) else p2; k = .167*(1+.5*(g-.5)); a, b = p1+(p2-p0)*k, p2-(p3-p1)*k; q.cubicTo(*map(float, (*a, *b, *p2)))
    if kapali: q.close()
    return q
def cok(P, kapali=True): q = skia.Path(); q.addPoly([skia.Point(float(x), float(y)) for x, y in P], kapali); return q
def ornekle(q, n=60):
    m = skia.PathMeasure(q, False); L = m.getLength(); return np.array([[(lambda p: (p.x(), p.y()))(m.getPosTan(L*i/(n-1))[0]) for i in range(n)]][0]) if L > 0 else np.zeros((n, 2))
class Levha:
    def __init__(s, B, Y, w, h, k): s.B, s.Y, s.w, s.h, s.k = B, Y, w, h, k
class Cam:
    def __init__(s, w=W, h=H, k=1.):
        k *= OLC; s.w, s.h, s.k = w, h, k; s.pw, s.ph = round(w*k), round(h*k); s.sb, s.sy = skia.Surface(s.pw, s.ph), skia.Surface(s.pw, s.ph); s.B, s.Y = s.sb.getCanvas(), s.sy.getCanvas(); s.T = (s.B, s.Y)
        for c in s.T: c.clear(0); c.scale(k, k)
    def temiz(s):
        for c in s.T: c.clear(0)
        return s
    def levha(s): return Levha(s.sb.makeImageSnapshot(), s.sy.makeImageSnapshot(), s.w, s.h, s.k)
    def koy(s, L, x=0, y=0, sc=1., rot=0., ayna=1, al=1., mx=0., my=0.):
        """hazır levhayı koyar; (mx, my) levhanın tutulan noktası"""
        with s.yer(x, y, sc, rot, ayna):
            o = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear); r = skia.Rect.MakeXYWH(-mx, -my, L.w, L.h); src = skia.Rect(0, 0, L.B.width(), L.B.height()); A = int(255*min(1., max(0., al))); cl = skia.Paint(BlendMode=skia.BlendMode.kDstOut, Alpha=A); no = skia.Paint(Alpha=A)
            for c, ust, alt in ((s.B, L.B, L.Y), (s.Y, L.Y, L.B)): c.drawImageRect(alt, src, r, o, cl); c.drawImageRect(ust, src, r, o, no)
    @contextmanager
    def yer(s, x=0, y=0, sc=1., rot=0., ayna=1):
        for c in s.T: c.save(); c.translate(x, y); c.rotate(math.degrees(rot)); c.scale(sc*ayna, sc)
        yield
        for c in s.T: c.restore()
    @contextmanager
    def icinde(s, q):
        for c in s.T: c.save(); c.clipPath(q, doAntiAlias=True)
        yield
        for c in s.T: c.restore()
    def dol(s, q, r): p = skia.Paint(AntiAlias=True, Color=r); s.B.drawPath(q, p); s.Y.drawPath(q, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kDstOut, Color=skia.Color(0, 0, 0, skia.ColorGetA(r))))
    def gecis(s, q, p0, p1, r0, r1): g = skia.GradientShader.MakeLinear([skia.Point(*p0), skia.Point(*p1)], [r0, r1]); s.B.drawPath(q, skia.Paint(AntiAlias=True, Shader=g)); s.Y.drawPath(q, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kDstOut))
    def yal(s, q, ton=ALTIN): s.B.drawPath(q, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kClear)); s.Y.drawPath(q, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*ton, 1.)))
    def allik(s, x, y, r, h, a): s.B.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(skia.Point(x, y), r, [R(h, a), R(h, 0)])))
    def cz(s, q, w=6., r=SIYAH, uc=.25, ucb=.25, n=None):
        """fırça çizgisi: uçları incelen, kalınlığı oynayan çizgi"""
        m = skia.PathMeasure(q, False); M = s.B.getTotalMatrix(); olc = math.hypot(M.getScaleX(), M.getSkewY())/s.k
        while True:
            L = m.getLength()
            if L > 1:
                k = n or max(14, int(L*olc/5.5)); P, N, G = [], [], []
                for i in range(k+1):
                    u = i/k; p, t = m.getPosTan(L*u); P.append((p.x(), p.y())); N.append((-t.y(), t.x())); e = 1. if m.isClosed() else min(1., uc+(1-uc)*min(1., u/.16))*min(1., ucb+(1-ucb)*min(1., (1-u)/.16)); G.append(w*.5*e*(1+.16*math.sin(u*L*.021+P[0][0])+.08*math.sin(u*L*.067+P[0][1])))
                P, N, G = np.array(P), np.array(N), np.array(G)[:, None]; s.dol(cok(np.vstack([P+N*G, (P-N*G)[::-1]])), r)
            if not m.nextContour(): break
    def konturlu(s, q, r, w=6., cr=SIYAH): s.dol(q, r); s.cz(q, w, cr)
    def yaldizli(s, q, ton=ALTIN, w=6.): s.yal(q, ton); s.cz(q, w)
    def diz(s):
        b = np.asarray(s.sb.toarray(colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType), f32)/255; y = np.asarray(s.sy.toarray(colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType), f32)/255; return b, y
# ---- katlar (dizi düzeyi): L = (b, y), önceden çarpılmış BGRA
def ust(a, b, golge=.0, dx=9, dy=13, bl=13):
    """a kat, b katın önünde; araya yumuşak gölge düşer"""
    al = np.minimum(1, a[0][..., 3:]+a[1][..., 3:]); k = 1-al; b0, b1 = b
    if golge > 0: g = cv2.GaussianBlur(cv2.resize(al[..., 0], (PW//4, PH//4), interpolation=cv2.INTER_AREA), (0, 0), max(.6, bl*OLC/4)); g = cv2.warpAffine(g, np.array([[1, 0, dx*OLC/4], [0, 1, dy*OLC/4]], f32), (PW//4, PH//4)); g = 1-golge*cv2.resize(g, (PW, PH))[..., None]; g = np.concatenate([g, g, g, np.ones_like(g)], 2); b0, b1 = b0*g, b1*g
    return a[0]+b0*k, a[1]+b1*k
def bulan(L, s): s *= OLC; return tuple(cv2.GaussianBlur(q, (0, 0), s) for q in L) if s > .3 else L
def kis(L, k, r=(0, 0, 0)):
    """katı karartır (k 0..1), r'ye doğru"""
    o = np.array([*r, 0], f32); f = np.array([k, k, k, 1], f32); return L[0]*f+L[0][..., 3:]*o*(1-k), L[1]*f
def karis(a, b, m):
    """m=1 yerde a, m=0 yerde b (tek camda iki boya)"""
    m = m[..., None] if m.ndim == 2 else m; return a[0]*m+b[0]*(1-m), a[1]*m+b[1]*(1-m)
def tarama(a, b, m): return ust((a[0]*m[..., None], a[1]*m[..., None]), b)
_G = {}
def izgara():
    if 'X' not in _G: Y, X = np.mgrid[0:PH, 0:PW].astype(f32)/OLC; _G['X'], _G['Y'] = X, Y
    return _G['X'], _G['Y']
def gurultu(tohum=0, s=60, s2=None):
    k = ('g', tohum, s, s2)
    if k not in _G: g = np.random.default_rng(tohum); q = max(1, int(s*OLC/6)); n = cv2.GaussianBlur(g.standard_normal((PH//q+2, PW//q+2), f32), (0, 0), sigmaX=max(.8, s*OLC/q), sigmaY=max(.8, (s2 or s)*OLC/q)); n = cv2.resize(n, (PW, PH), interpolation=cv2.INTER_CUBIC); _G[k] = n/n.std()
    return _G[k]
def yayil(u, x, y, boy=1400., puru=70., yum=26., tohum=3, firca=.5):
    """boya bir noktadan yayılır: u 0..1 -> maske"""
    X, Y = izgara(); d = np.hypot(X-x, (Y-y)*1.06)+gurultu(tohum, 46)*puru+gurultu(tohum+9, 3.2, 40)*puru*firca*.5; r = -puru*2.4+u*(boy+puru*4.8); return np.clip((r-d)/yum+.5, 0, 1)
def sil(u, yon=(1., .25), tohum=5, puru=46., yum=20.):
    """elin tersiyle ya da bezle silme: u 0..1 -> maske (1 = silinmiş)"""
    X, Y = izgara(); n = math.hypot(*yon); p = (X*yon[0]+Y*yon[1])/n; a, b = min(0, W*yon[0], H*yon[1], W*yon[0]+H*yon[1])/n, max(0, W*yon[0], H*yon[1], W*yon[0]+H*yon[1])/n; q = (-X*yon[1]+Y*yon[0])/n; p = p+gurultu(tohum, 90)*puru*.8+np.interp(q, np.linspace(-1200, 2300, 300), np.random.default_rng(tohum).normal(0, puru*.35, 300)).astype(f32); return np.clip((a-puru*3+u*(b-a+puru*6)-p)/yum+.5, 0, 1)
_F = {}
def folyo():
    """buruşuk folyonun yüzey yönü: parça parça düzlemler ve ince kırışık (1920'lik düzende kurulur, istenen boya küçültülür)"""
    if not _F:
        yol = '/tmp/claude-0/s/168265060195/scratchpad/sahmeran/veri/folyo.npy'; w, h = W+240, H+240
        if os.path.exists(yol): n = np.load(yol)
        else: from scipy.spatial import cKDTree; g = np.random.default_rng(4); P = np.stack([g.uniform(0, w, 2600), g.uniform(0, h, 2600)], 1); Y, X = np.mgrid[0:h, 0:w].astype(f32); wx = cv2.GaussianBlur(g.standard_normal((h, w), f32), (0, 0), 22)*620; wy = cv2.GaussianBlur(g.standard_normal((h, w), f32), (0, 0), 22)*620; i = cKDTree(P).query(np.stack([(X+wx).ravel(), (Y+wy).ravel()], 1), workers=-1)[1].reshape(h, w); V = g.normal(0, .34, (2600, 2)).astype(f32); n = V[i]; e = cv2.GaussianBlur(g.standard_normal((h, w), f32), (0, 0), 3.2); n = cv2.GaussianBlur(n, (0, 0), 1.6)+np.stack([cv2.Sobel(e, cv2.CV_32F, 1, 0)*1.1, cv2.Sobel(e, cv2.CV_32F, 0, 1)*1.1], -1); np.save(yol+f'.{os.getpid()}.npy', n); os.replace(yol+f'.{os.getpid()}.npy', yol)
        _F['n'] = n if OLC == 1 else cv2.resize(n, (round(w*OLC), round(h*OLC)), interpolation=cv2.INTER_AREA)
        t = gurultu(41, 26, 1.3); t2 = gurultu(42, 1.4, 22); _F['fir'] = .6*t+.4*t2; _F['bulut'] = gurultu(43, 60); q = np.clip(gurultu(44, 60, 10), -2, 2); X, Y = izgara(); _F['akis'] = cv2.remap(q, X*OLC, (Y+34*np.sin(X/380+1.3)+18*np.sin(X/142))*OLC, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); g = np.random.default_rng(7); T = np.zeros((PH, PW), f32); [cv2.circle(T, (int(a*OLC), int(b*OLC)), 1, float(k), -1) for a, b, k in zip(g.uniform(0, W, 260), g.uniform(0, H, 260), g.uniform(.3, 1, 260))]; _F['toz'] = cv2.GaussianBlur(T, (0, 0), max(.5, 1.0*OLC)); _F['vin'] = np.clip(1.12-.42*(((X/W-.5)*1.25)**2+((Y/H-.5)*1.25)**2)**.9*1.9, .4, 1.05); _F['X'], _F['Y'] = X, Y
    return _F
def isle(c, isik=(.0, -.1), t=0., kx=0., ky=0., parlak=1., arka=0., goz=None, vin=1., cam=1.):
    """isik: ışığın yönü (-1..1); kx, ky: kameranın camla yaptığı küçük kayma (folyo ve yansıma ters yöne kayar); goz: (x, y, r, karanlık) ışık halkası"""
    F = folyo(); b, y = c if isinstance(c, tuple) else c.diz(); ox, oy = int((120+kx*46)*OLC), int((120+ky*46)*OLC); n = F['n'][oy:oy+PH, ox:ox+PW]; al = b[..., 3:]; X, Y = F['X'], F['Y']
    lx, ly = isik; s = np.zeros((PH, PW), f32); d = np.clip(.5+.9*(n[..., 0]*lx+n[..., 1]*ly), 0, 1.2)
    for (ax, ay, k, sg) in ((lx, ly, 1., .045), (-lx*.6+.25, ly*.5+.3, .55, .03), (lx*.4-.35, -.25-ly*.4, .45, .03)): px = ax+.55*(X/W-.5); py = ay+.45*(Y/H-.5); s += k*np.exp(-((n[..., 0]-px)**2+(n[..., 1]-py)**2)/sg)
    ton = y[..., :3]; ya = y[..., 3:]; g = cv2.GaussianBlur(al[..., 0], (0, 0), 7*OLC); g = np.roll(g, (round(7*OLC), round(5*OLC)), (0, 1)); fo = (ton*(.30+.78*d[..., None])+(ton*.42+ya*.58)*np.minimum(1.6, s)[..., None]*1.35*parlak)*(1-.42*np.clip(g[..., None], 0, 1))
    j = int(t*8) % 4; fir = np.roll(F['fir'], (j*37, j*61), (0, 1)); bo = b[..., :3]*(1+.020*fir[..., None]+.055*F['bulut'][..., None]+.05*F['akis'][..., None])*(1+arka); im = bo+fo
    if goz is not None: gx, gy, gr, gk = goz; m = np.exp(-(((X-gx)**2+(Y-gy)**2)/(gr*gr))**1.0); im = im*(gk+(1.12-gk)*m)[..., None]
    v = np.clip(1-np.abs((X-W*(.30+.35*lx)+.55*(Y-H/2))/330), 0, 1); v2 = np.clip(1-np.abs((X-W*(.56+.35*lx)+.55*(Y-H/2))/90), 0, 1); im = im*(1-(1-F['vin'][..., None])*vin)+cam*(.085*v*v*(3-2*v)+.055*v2)[..., None]*np.array([.90, .97, 1.], f32)*(.35+.65*np.clip(1-Y/H*.75, 0, 1))[..., None]; im += F['toz'][..., None]*.07*cam
    return pus(im)
def pus(im, g=.55):
    """yaldızın ışığı camda hafifçe taşar"""
    k = cv2.resize(np.clip(im-.86, 0, 1), (PW//4, PH//4), interpolation=cv2.INTER_AREA); k = cv2.GaussianBlur(k, (0, 0), 7*OLC)*1.0+cv2.GaussianBlur(k, (0, 0), 26*OLC)*.8; return im+cv2.resize(k, (PW, PH))*g
def yaz(im, p): cv2.imwrite(p, (np.clip(im, 0, 1)*255).astype(np.uint8), [1, 92])
