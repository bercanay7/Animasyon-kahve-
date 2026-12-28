"""Kesilmiş kâğıt motoru. Her şey kâğıt parçasıdır: gövde rengi, lif dokusu, ince kesik kenarı ve yüksekliğine göre gölgesi vardır.
Işık soldan yukarıdan gelir. Yükseklik h büyüdükçe gölge uzaklaşır ve yumuşar; kâğıdın kalkması böyle görünür."""
import math, os, numpy as np, skia
W, H = 1920, 1080
YER = os.path.dirname(os.path.abspath(__file__))
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
# renkler
DERIN, PETROL, DENIZ, TURK, SIG, KOPUK = rgb('0b2530'), rgb('114450'), rgb('1b6b73'), rgb('3a9c99'), rgb('86cdbf'), rgb('d8efe2')
AK, KREM, MERCAN, MERK, ALTIN, BAL, MUR, GECE, LILA = rgb('fbf4e6'), rgb('f3e3c6'), rgb('e8503a'), rgb('b5322a'), rgb('f2b24a'), rgb('d98a2b'), rgb('1d1b26'), rgb('1a2145'), rgb('7a6a9a')
SEFT, GUL, ZEY, LIM, KAHVE, KRAFT = rgb('f6c39c'), rgb('ef9b86'), rgb('6f8f4e'), rgb('f3d85a'), rgb('4a2f25'), rgb('b98a5e')
def kar(a, b, u): u = max(0., min(1., u)); return tuple(int(round(a[i]*(1-u)+b[i]*u)) for i in range(3))
def sm(t, a, b): u = (t-a)/(b-a) if b != a else float(t >= a); u = max(0., min(1., u)); return u*u*(3-2*u)
def ln(t, a, b): return max(0., min(1., (t-a)/(b-a)))
def yay(u): return 0. if u <= 0 else 1-math.exp(-5.2*u)*math.cos(6.3*u)                    # hafif sekerek oturur
def _doku(n=1024):
    import cv2; r = np.random.default_rng(7); g = np.zeros((n, n), np.float32)
    def gur(s): a = np.fft.ifft2(np.fft.fft2(r.standard_normal((n, n)))*np.exp(-2*(np.pi*s)**2*(np.fft.fftfreq(n)[:, None]**2+np.fft.fftfreq(n)[None]**2))).real; return a/a.std()
    g = .55*gur(.8)+.50*gur(2.2)+.55*gur(9)+.55*gur(60); L = np.zeros((n, n), np.uint8)
    for i in range(900):
        x, y, q, u = r.uniform(0, n), r.uniform(0, n), r.uniform(0, 6.3), r.uniform(10, 34); P = np.array([[x+math.cos(q+b*k)*u*k, y+math.sin(q+b*k)*u*k] for b in [r.uniform(-.8, .8)] for k in np.linspace(0, 1, 7)])
        for dx in (-n, 0, n): cv2.polylines(L, [np.int32((P+[dx, 0])*16)], False, int(r.uniform(60, 200)), 1, cv2.LINE_AA, 4)
    g = g*.0135-.030*(L/255.)*np.where(r.random((n, n)) > .5, 1, 1)+.968; g = np.clip(g, .84, 1.); a = np.dstack([(g*255)]*3+[np.full((n, n), 255.)]).astype(np.uint8); return skia.Image.fromarray(a, skia.kRGBA_8888_ColorType).withDefaultMipmaps()
_D = {}; SO = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
def doku():
    if 'd' not in _D: _D['d'] = _doku()
    return _D['d']
def renk(col, a=1.): return skia.Color(int(col[0]), int(col[1]), int(col[2]), int(255*max(0., min(1., a))))
def boya(col, a=1., isik=None):
    """Kâğıt boyası. isik: (x0,y0,x1,y1,renk2) doğrusal ton geçişi ya da ('r',x,y,r,renk2) ışık lekesi."""
    if isik is None: k = ('b', tuple(col)); 
    else: k = None
    if k in _D and a >= 1: return _D[k]
    if 'ds' not in _D: _D['ds'] = doku().makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, SO)
    ds = _D['ds']
    if isik is None: cs = skia.Shaders.Color(renk(col))
    elif isik[0] == 'r': cs = skia.GradientShader.MakeRadial((isik[1], isik[2]), isik[3], [renk(isik[4]), renk(col)])
    else: cs = skia.GradientShader.MakeLinear([(isik[0], isik[1]), (isik[2], isik[3])], [renk(col), renk(isik[4])])
    if k and k in _D: p = skia.Paint(_D[k])
    else:
        p = skia.Paint(AntiAlias=True, Shader=skia.Shaders.Blend(skia.BlendMode.kModulate, cs, ds))
        if k: _D[k] = skia.Paint(p)
    p.setAlphaf(max(0., min(1., a))); return p
def duz(col, a=1.): return skia.Paint(AntiAlias=True, Color=renk(col, a))
def kalem(col, w, a=1.): return skia.Paint(AntiAlias=True, Color=renk(col, a), Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
def golge(c, p, h, a=1.):
    if h <= 0 or a <= 0: return
    c.save(); c.translate(h*.16, h*.26); c.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.Color(6, 14, 24, int(105*a)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, .8+h*.14))); c.restore()
    c.save(); c.translate(h*.55, h*.95); c.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.Color(6, 14, 24, int(92*a)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 1.5+h*.55))); c.restore()
def kagit(c, p, col, h=5., a=1., isik=None, kenar=1., gol=1.):
    """Bir kâğıt parçası basar. p: skia.Path (delikler EvenOdd)."""
    golge(c, p, h, gol*a)
    if kenar > 0:
        k = kenar; c.save(); c.translate(.8*k, 1.25*k); c.drawPath(p, duz(kar(col, (20, 24, 34), .42), a)); c.restore(); c.save(); c.translate(-.55*k, -.9*k); c.drawPath(p, duz(kar(col, (255, 252, 240), .62), a)); c.restore()
    c.drawPath(p, boya(col, a, isik))
# yol kurucular
def yol(P, kapali=False):
    p = skia.Path(); p.moveTo(*map(float, P[0])); [p.lineTo(float(x), float(y)) for x, y in P[1:]]
    if kapali: p.close()
    return p
def egri(P, kapali=True, g=1.1):
    """Noktalardan geçen yumuşak eğri (Catmull-Rom). g gerginlik; nokta (x,y,'s') ise köşe sivri kalır."""
    Q = [(float(q[0]), float(q[1])) for q in P]; S = [len(q) > 2 for q in P]; n = len(Q); p = skia.Path(); p.moveTo(*Q[0]); k = g/3
    def teg(i):
        if S[i % n]: return (0., 0.)
        a, b = (Q[(i-1) % n], Q[(i+1) % n]) if kapali else (Q[max(0, i-1)], Q[min(n-1, i+1)]); return ((b[0]-a[0])*k*.5, (b[1]-a[1])*k*.5)
    for i in range(n if kapali else n-1):
        a, b = Q[i], Q[(i+1) % n]; ta, tb = teg(i), teg(i+1); p.cubicTo(a[0]+ta[0], a[1]+ta[1], b[0]-tb[0], b[1]-tb[1], *b)
    if kapali: p.close()
    return p
def ekle(p, *D):
    for d in D: p.addPath(d)
    p.setFillType(skia.PathFillType.kEvenOdd); return p
def yaprak(x, y, a, L, en, kiv=0.):
    """Tabanı (x,y), yönü a olan yaprak biçimi."""
    ca, sa = math.cos(a), math.sin(a); f = lambda u, v: (x+(u*ca-v*sa), y+(u*sa+v*ca)); p = skia.Path(); p.moveTo(x, y); u = f(L, kiv*L)
    p.cubicTo(*f(L*.28, -en), *f(L*.72, -en*.8+kiv*L*.6), *u); p.cubicTo(*f(L*.72, en*.8+kiv*L*.6), *f(L*.28, en), x, y); p.close(); return p
def serit(P, w):
    """P orta çizgisi boyunca w genişlikli kâğıt şerit; w sayı ya da dizi (tam en)."""
    P = np.asarray(P, float); n = len(P); d = np.gradient(P, axis=0); d /= np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-6)[:, None]; N = np.stack([-d[:, 1], d[:, 0]], 1); w = np.broadcast_to(np.asarray(w, float), (n,))[:, None]*.5
    return yol(np.concatenate([P+N*w, (P-N*w)[::-1]]), True)
def tuval(S=1.): return skia.Surface.MakeRaster(skia.ImageInfo.Make(int(W*S), int(H*S), skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType))
def oku(y): return y.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
_K = {}
def katman(ad, f, S=1., w=W, h=H, x0=0, y0=0):
    """Durağan parçayı bir kez çizer. f(c) sahne ölçüsünde; (x0,y0) resmin sol üst köşesi."""
    k = (ad, round(S, 3), w, h)
    if k not in _K:
        y = skia.Surface.MakeRasterN32Premul(max(1, int(w*S)), max(1, int(h*S))); c = y.getCanvas(); c.clear(0); c.scale(S, S); c.translate(-x0, -y0); f(c); _K[k] = y.makeImageSnapshot()
    return _K[k]
def bas(c, im, x, y, S=1., a=1.): c.save(); c.translate(x, y); c.scale(1/S, 1/S); c.drawImage(im, 0, 0, SO, skia.Paint(Alphaf=max(0., min(1., a)))); c.restore()
# esinti: bir kareyi yaprak gibi kıvırır
def kivir(U, A, u, aci=-.42, r=150., dal=26., faz=0., golg=.5):
    """U: üstteki yaprak (HxWx3), A: alttaki. u 0..1 dönme oranı; aci kıvrım yönü (rad); r silindir yarıçapı."""
    import cv2
    if u <= 0: return U
    if u >= 1: return A
    h, w = U.shape[:2]; s = w/1920.; r = r*s; ca, sa = math.cos(aci), math.sin(aci); X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); K = np.array([[0, 0], [w, 0], [0, h], [w, h]], np.float32); D = K@np.array([ca, sa], np.float32); d0, d1 = D.min(), D.max()
    q = X*ca+Y*sa; v = -X*sa+Y*ca; e = d1-(d1-d0+math.pi*r+dal*s*2)*u; ek = e+dal*s*np.sin(v/(260*s)+faz)*min(1, u*4)*min(1, (1-u)*4+.3); x = q-ek       # x: kıvrım çizgisine uzaklık
    im = A.astype(np.float32); g = np.exp(-np.maximum(x-r*.2, 0)/(r*.9))*(x > -r)*golg*min(1, (1-u)*3); im *= (1-g*(x > 0))[..., None]                 # açılan yere düşen gölge
    def al(qq): return cv2.remap(U, (qq*ca-v*sa).astype(np.float32), (qq*sa+v*ca).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0)), ((qq*ca-v*sa >= 0)&(qq*ca-v*sa <= w-1)&(qq*sa+v*ca >= 0)&(qq*sa+v*ca <= h-1))
    m = x <= 0; im[m] = U[m]; t = np.clip(x/r, 0, 1); as_ = np.arcsin(t); o, mo = al(ek+r*as_); k = (x > 0)&(x < r)&mo; sh = (1-.34*t**2)[..., None]; im = np.where(k[..., None], o*sh, im)    # yükselen ön yüz
    a_, ma = al(ek+r*(math.pi-as_)); k = (x > 0)&(x < r)&ma; ar = (a_.astype(np.float32)*.22+np.array([240, 231, 212], np.float32)*.78); im = np.where(k[..., None], ar*(.70+.34*np.sqrt(np.maximum(1-t*t, 0)))[..., None], im)
    b_, mb = al(ek+r*math.pi-x); k = (x <= 0)&mb; ku = cv2.GaussianBlur(k.astype(np.float32), (0, 0), 16*s); ku = np.roll(ku, (int(14*s), int(9*s)), (0, 1)); im = im*(1-.42*ku*(~k))[..., None]; ab = (b_.astype(np.float32)*.22+np.array([240, 231, 212], np.float32)*.78)*(1.02-.10*np.exp(x/(r*1.2)))[..., None]; im = np.where(k[..., None], ab, im)
    return np.clip(im, 0, 255).astype(np.uint8)
def isikla(im, kos=.30, sic=(1.02, 1., .965)):
    """Bütün karenin üstündeki yumuşak ışık ve köşe kararması."""
    k = ('v', im.shape[:2], kos)
    if k not in _D: h, w = im.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype(np.float32); r = np.hypot((x-w*.46)/w*1.05, (y-h*.44)/h*.9); _D[k] = ((1.03-kos*np.clip(r-.22, 0, 1)**1.35*2)[..., None]*np.array(sic, np.float32)).astype(np.float32)
    return np.clip(im.astype(np.float32)*_D[k], 0, 255).astype(np.uint8)
