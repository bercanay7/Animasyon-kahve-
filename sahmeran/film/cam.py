"""Camaltı motoru: boya camın arkasında, folyo onun da arkasında, ışık camın önünde.
Cam nesnesine iki kat çizilir: B boya, Y folyo (boyasız bırakılan yer). isle() ikisini ışıkla birleştirir."""
import skia, numpy as np, cv2, math
from contextlib import contextmanager
W, H = 1920, 1080; f32 = np.float32
def R(h, a=255): return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
SIYAH, ZUMRUT, YESIL, NARC, KIRMIZI, LAC, MAVI, SARI, TEN, AK, PEMBE, MOR = map(R, ('120D12', '0B5A45', '1E8A5C', 'C2461E', 'B3161C', '10285E', '1F62A8', 'E9AE2B', 'EFC49C', 'F4EBD6', 'E58A92', '5A2358'))
ALTIN, GUMUS, KIZILF, YESILF = (1., .74, .26), (.90, .93, .97), (1., .30, .20), (.35, .95, .60)
ss = lambda u: (lambda v: v*v*(3-2*v))(min(1., max(0., u)))
def egri(P, kapali=False, g=.5):
    """noktalardan yumuşak yol (Catmull-Rom)"""
    P = [np.array(p, float) for p in P]; n = len(P); q = skia.Path(); q.moveTo(*map(float, P[0])); K = n if kapali else n-1
    for i in range(K):
        p1, p2 = P[i], P[(i+1) % n]; p0 = P[i-1] if (kapali or i > 0) else p1; p3 = P[(i+2) % n] if (kapali or i+2 < n) else p2; a, b = p1+(p2-p0)*g/3*1., p2-(p3-p1)*g/3*1.; q.cubicTo(*map(float, (*a, *b, *p2)))
    if kapali: q.close()
    return q
def cok(P, kapali=True): q = skia.Path(); q.addPoly([skia.Point(float(x), float(y)) for x, y in P], kapali); return q
def ornekle(q, n=60):
    m = skia.PathMeasure(q, False); L = m.getLength(); return np.array([[(lambda p: (p.x(), p.y()))(m.getPosTan(L*i/(n-1))[0]) for i in range(n)]][0]) if L > 0 else np.zeros((n, 2))
class Cam:
    def __init__(s): s.sb, s.sy = skia.Surface(W, H), skia.Surface(W, H); s.B, s.Y = s.sb.getCanvas(), s.sy.getCanvas(); s.B.clear(0); s.Y.clear(0); s.T = (s.B, s.Y)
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
    def cz(s, q, w=6., r=SIYAH, uc=.25, ucb=.25, n=None):
        """fırça çizgisi: uçları incelen, kalınlığı oynayan çizgi"""
        m = skia.PathMeasure(q, False)
        while True:
            L = m.getLength()
            if L > 1:
                k = n or max(20, int(L/8)); P, N, G = [], [], []
                for i in range(k+1):
                    u = i/k; p, t = m.getPosTan(L*u); P.append((p.x(), p.y())); N.append((-t.y(), t.x())); e = 1. if m.isClosed() else min(1., uc+(1-uc)*min(1., u/.16))*min(1., ucb+(1-ucb)*min(1., (1-u)/.16)); G.append(w*.5*e*(1+.16*math.sin(u*L*.021+P[0][0])+.08*math.sin(u*L*.067+P[0][1])))
                P, N, G = np.array(P), np.array(N), np.array(G)[:, None]; s.dol(cok(np.vstack([P+N*G, (P-N*G)[::-1]])), r)
            if not m.nextContour(): break
    def konturlu(s, q, r, w=6., cr=SIYAH): s.dol(q, r); s.cz(q, w, cr)
    def yaldizli(s, q, ton=ALTIN, w=6.): s.yal(q, ton); s.cz(q, w)
    def diz(s):
        b = np.asarray(s.sb.toarray(colorType=skia.kBGRA_8888_ColorType), f32)/255; y = np.asarray(s.sy.toarray(colorType=skia.kBGRA_8888_ColorType), f32)/255; return b, y
_F = {}
def folyo():
    """buruşuk folyonun yüzey yönü: parça parça düzlemler ve ince kırışık"""
    if not _F:
        from scipy.spatial import cKDTree; g = np.random.default_rng(4); w, h = W+240, H+240; P = np.stack([g.uniform(0, w, 2600), g.uniform(0, h, 2600)], 1); Y, X = np.mgrid[0:h, 0:w].astype(f32); wx = cv2.GaussianBlur(g.standard_normal((h, w), f32), (0, 0), 22)*620; wy = cv2.GaussianBlur(g.standard_normal((h, w), f32), (0, 0), 22)*620; i = cKDTree(P).query(np.stack([(X+wx).ravel(), (Y+wy).ravel()], 1), workers=-1)[1].reshape(h, w); V = g.normal(0, .34, (2600, 2)).astype(f32); n = V[i]; e = cv2.GaussianBlur(g.standard_normal((h, w), f32), (0, 0), 3.2); gx = cv2.Sobel(e, cv2.CV_32F, 1, 0)*1.1; gy = cv2.Sobel(e, cv2.CV_32F, 0, 1)*1.1; n = cv2.GaussianBlur(n, (0, 0), 1.6)+np.stack([gx, gy], -1); _F['n'] = n
        t = cv2.GaussianBlur(g.standard_normal((H, W), f32), (0, 0), sigmaX=26, sigmaY=1.3); t2 = cv2.GaussianBlur(g.standard_normal((H, W), f32), (0, 0), sigmaX=1.4, sigmaY=22); _F['fir'] = .6*t/t.std()+.4*t2/t2.std(); b = cv2.GaussianBlur(g.standard_normal((H, W), f32), (0, 0), 60); _F['bulut'] = b/b.std(); q = cv2.GaussianBlur(g.standard_normal((H//2, W//2), f32), (0, 0), sigmaX=30, sigmaY=5); q = q/q.std(); Yq, Xq = np.mgrid[0:H//2, 0:W//2].astype(f32); q = cv2.remap(q, Xq, Yq+34*np.sin(Xq/190.+1.3)+18*np.sin(Xq/71.), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); _F['akis'] = cv2.resize(np.clip(q, -2, 2), (W, H), interpolation=cv2.INTER_CUBIC); _F['toz'] = cv2.GaussianBlur((g.random((H, W)) > .99985).astype(f32), (0, 0), 1.1)*5
        Yy, Xx = np.mgrid[0:H, 0:W].astype(f32); _F['vin'] = np.clip(1.12-.42*(((Xx/W-.5)*1.25)**2+((Yy/H-.5)*1.25)**2)**.9*1.9, .4, 1.05); _F['X'], _F['Y'] = Xx, Yy
    return _F
def isle(c, isik=(.0, -.1), t=0., kx=0., ky=0., parlak=1., arka=0.):
    """isik: ışığın yönü (-1..1); kx, ky: kameranın camla yaptığı küçük kayma (folyo ve yansıma ters yöne kayar)"""
    F = folyo(); b, y = c.diz(); ox, oy = int(120+kx*46), int(120+ky*46); n = F['n'][oy:oy+H, ox:ox+W]; al = b[..., 3:]; X, Y = F['X'], F['Y']
    lx, ly = isik; s = np.zeros((H, W), f32); d = np.clip(.5+.9*(n[..., 0]*lx+n[..., 1]*ly), 0, 1.2)
    for (ax, ay, k, sg) in ((lx, ly, 1., .045), (-lx*.6+.25, ly*.5+.3, .55, .03), (lx*.4-.35, -.25-ly*.4, .45, .03)): px = ax+.55*(X/W-.5); py = ay+.45*(Y/H-.5); s += k*np.exp(-((n[..., 0]-px)**2+(n[..., 1]-py)**2)/sg)
    ton = y[..., :3]; ya = y[..., 3:]; g = cv2.GaussianBlur(al[..., 0], (0, 0), 7); g = np.roll(g, (7, 5), (0, 1)); fo = (ton*(.30+.78*d[..., None])+(ton*.42+.58)*np.minimum(1.6, s)[..., None]*1.35*parlak)*(1-.42*np.clip(g[..., None], 0, 1))
    r = b[..., :3]; ic = cv2.GaussianBlur(al[..., 0], (0, 0), 3.); bo = r*(1+.020*F['fir'][..., None]+.055*F['bulut'][..., None]+.05*F['akis'][..., None])*(1+arka)
    im = bo+fo*np.minimum(ya, 1-al)
    v = np.clip(1-np.abs((X-W*(.30+.35*lx)+.55*(Y-H/2))/330), 0, 1); v2 = np.clip(1-np.abs((X-W*(.56+.35*lx)+.55*(Y-H/2))/90), 0, 1); im = im*F['vin'][..., None]+(.085*v*v*(3-2*v)+.055*v2)[..., None]*np.array([1., .97, .90], f32)*(.35+.65*np.clip(1-Y/H*.75, 0, 1))[..., None]; im += F['toz'][..., None]*.08
    return pus(im)
def pus(im, g=.55):
    """yaldızın ışığı camda hafifçe taşar"""
    k = cv2.resize(np.clip(im-.86, 0, 1), (W//4, H//4), interpolation=cv2.INTER_AREA); k = cv2.GaussianBlur(k, (0, 0), 7)*1.0+cv2.GaussianBlur(k, (0, 0), 26)*.8; return im+cv2.resize(k, (W, H))*g
def yaz(im, p): cv2.imwrite(p, (np.clip(im, 0, 1)*255).astype(np.uint8), [1, 92])
