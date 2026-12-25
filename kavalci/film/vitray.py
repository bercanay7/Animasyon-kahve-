"""Kurşunlu cam motoru. İki kat çizilir: C geçirgenlik (camın rengi + üstüne sürülen boya), K kurşun maskesi.
isik() ikisini arkadan gelen ışıkla birleştirir: ışık camdan geçer, kurşunun üstüne taşar."""
import skia, numpy as np, cv2, math, os, random
from contextlib import contextmanager
W, H = 1920, 1080; f32 = np.float32
OLC = float(os.environ.get('OLC', 1)); PW, PH = round(W*OLC), round(H*OLC)
def R(h, a=255): return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
# camların rengi (tam ışıkta geçirgenlik)
KOBALT, GOK, ACIK, YAKUT, KIZIL, ZUMRUT, YOSUN, SARI, KEHRI, MOR, VISNE, TEN, AK, SUT, TURKU, KAHVE, GECE = \
    '1C3CB4', '3F7FD6', '8FC0EC', 'B80E1C', 'DC3A22', '0E8248', '5F9A34', 'F4BC2C', 'D9861C', '6E2A86', '8C3350', 'DDB08C', 'E9EEE0', 'CFD8CC', '1C9C9E', '7A4A26', '12205C'
BOYA = R('1A0F0A')
ss = lambda u: (lambda v: v*v*(3-2*v))(min(1., max(0., u)))
def karis(a, b, u): return ''.join('%02X' % round(int(a[i:i+2], 16)*(1-u)+int(b[i:i+2], 16)*u) for i in (0, 2, 4))
def ton(h, k): return ''.join('%02X' % min(255, max(0, round(int(h[i:i+2], 16)*k))) for i in (0, 2, 4))
def egri(P, kapali=False, g=.5):
    P = [np.array(p, float) for p in P]; n = len(P); q = skia.Path(); q.moveTo(*map(float, P[0]))
    for i in range(n if kapali else n-1):
        p1, p2 = P[i], P[(i+1) % n]; p0 = P[i-1] if (kapali or i > 0) else p1; p3 = P[(i+2) % n] if (kapali or i+2 < n) else p2
        a, b = p1+(p2-p0)*g/3, p2-(p3-p1)*g/3; q.cubicTo(*map(float, (*a, *b, *p2)))
    if kapali: q.close()
    return q
def ara(P, u):
    """noktalardan geçen yumuşak eğrinin u (0..1) yerindeki nokta"""
    P = np.asarray(P, float); n = len(P)-1; x = min(.99999, max(0., u))*n; i = int(x); f = x-i
    p1, p2 = P[i], P[i+1]; p0 = P[i-1] if i > 0 else 2*p1-p2; p3 = P[i+2] if i+2 <= n else 2*p2-p1
    return .5*((2*p1)+(p2-p0)*f+(2*p0-5*p1+4*p2-p3)*f*f+(3*p1-p0-3*p2+p3)*f**3)
def cok(P, kapali=True): q = skia.Path(); q.addPoly([skia.Point(float(x), float(y)) for x, y in P], kapali); return q
def elips(x, y, a, b=None): q = skia.Path(); b = b or a; q.addOval(skia.Rect(x-a, y-b, x+a, y+b)); return q
def _doku(n=1024, s=5):
    """dikişsiz cam dokusu: akıntı, dalga, kabarcık, çiçek bozuğu"""
    r = np.random.default_rng(s); fy = np.fft.fftfreq(n)[:, None]*n; fx = np.fft.fftfreq(n)[None]*n
    def g(sx, sy, p=1.):
        f = np.exp(-((fx/sx)**2+(fy/sy)**2)**p); a = np.fft.ifft2(np.fft.fft2(r.standard_normal((n, n)))*f).real; return (a-a.mean())/a.std()
    a = .055*g(4, 26)+.05*g(7, 7)+.03*g(20, 90)+.022*g(130, 130)
    pit = np.zeros((n, n), f32)
    for _ in range(620): x, y = r.integers(0, n, 2); cv2.circle(pit, (int(x), int(y)), int(r.integers(1, 4)), float(r.uniform(.15, .55)), -1, cv2.LINE_AA)
    kab = np.zeros((n, n), f32)
    for _ in range(230): x, y = r.integers(0, n, 2); cv2.ellipse(kab, (int(x), int(y)), (int(r.integers(1, 3)), int(r.integers(2, 8))), float(r.uniform(-12, 12)), 0, 360, float(r.uniform(.05, .16)), -1, cv2.LINE_AA)
    a = .82+a-.30*cv2.GaussianBlur(pit, (0, 0), .8)+cv2.GaussianBlur(kab, (0, 0), .7)
    return np.clip(a, .3, 1.)
_d = _doku(); _D8 = np.dstack([(_d*255).astype(np.uint8)]*3+[np.full(_d.shape, 255, np.uint8)]); DOKU = skia.Image.fromarray(_D8.copy(), colorType=skia.kBGRA_8888_ColorType)
def _parsomen(n=1024, s=9):
    r = np.random.default_rng(s); fy = np.fft.fftfreq(n)[:, None]*n; fx = np.fft.fftfreq(n)[None]*n; fr = np.hypot(fx, fy)
    g = lambda k, p=1.: (lambda a: (a-a.mean())/a.std())(np.fft.ifft2(np.fft.fft2(r.standard_normal((n, n)))*np.exp(-(fr/k)**(2*p))).real)
    a = .90+.030*g(5)+.022*g(22)+.016*g(150); d = np.zeros((n, n), f32)
    for _ in range(420): x, y = r.integers(0, n, 2); an = r.uniform(0, 3.14); L = r.uniform(5, 16); cv2.line(d, (int(x), int(y)), (int(x+L*math.cos(an)), int(y+L*math.sin(an))), float(r.uniform(.05, .16)), 1, cv2.LINE_AA)
    return np.clip(a-cv2.GaussianBlur(d, (0, 0), .7), .4, 1.)
_p8 = (_parsomen()*255).astype(np.uint8); PARDOKU = skia.Image.fromarray(np.dstack([_p8]*3+[np.full(_p8.shape, 255, np.uint8)]).copy(), colorType=skia.kBGRA_8888_ColorType)
_so = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear); _sd = skia.SamplingOptions(skia.FilterMode.kLinear)
class Levha:
    def __init__(s, C, K, w, h, k): s.C, s.K, s.w, s.h, s.k = C, K, w, h, k
class Vit:
    def __init__(s, w=W, h=H, k=1.):
        k *= OLC; s.w, s.h, s.k = w, h, k; s.pw, s.ph = round(w*k), round(h*k); s.sc, s.sk = skia.Surface(s.pw, s.ph), skia.Surface(s.pw, s.ph)
        s.C, s.K = s.sc.getCanvas(), s.sk.getCanvas(); s.T = (s.C, s.K); s.kur = 9.; s.doku = None; s.soluk = 0.; s.tohum = 1
        for c in s.T: c.clear(0); c.scale(k, k)
    def levha(s): return Levha(s.sc.makeImageSnapshot(), s.sk.makeImageSnapshot(), s.w, s.h, s.k)
    def koy(s, L, x=0, y=0, sc=1., al=1.):
        r = skia.Rect.MakeXYWH(x, y, L.w*sc, L.h*sc); src = skia.Rect(0, 0, L.C.width(), L.C.height()); A = int(255*al)
        s.K.drawImageRect(L.C, src, r, _so, skia.Paint(BlendMode=skia.BlendMode.kDstOut, Alpha=A)); s.C.drawImageRect(L.C, src, r, _so, skia.Paint(Alpha=A)); s.K.drawImageRect(L.K, src, r, _so, skia.Paint(Alpha=A))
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
    @contextmanager
    def kat(s, al):
        """içeride çizilenler toplu hâlde al kadar görünür (çocuğun düz cama dönmesi)"""
        for c in s.T: c.saveLayerAlpha(None, int(255*min(1, max(0, al))))
        yield
        for c in s.T: c.restore()
    def cam(s, q, renk, kur=None, tohum=None, yon=None, oyna=.16, doku=None):
        """bir parça cam: renk + iç ton kayması + doku, çevresinde kurşun"""
        doku = doku or s.doku
        s.tohum += 1; r = random.Random(tohum if tohum is not None else s.tohum*7919); b = q.computeTightBounds()
        k = 1+r.uniform(-oyna, oyna)*.8; a = yon if yon is not None else r.uniform(0, 6.283); cx, cy = b.centerX(), b.centerY(); d = max(b.width(), b.height())*.55+1
        dx, dy = math.cos(a)*d, math.sin(a)*d; g = skia.GradientShader.MakeLinear([skia.Point(cx-dx, cy-dy), skia.Point(cx+dx, cy+dy)], [R(ton(renk, k*(1-oyna*.9))), R(ton(renk, k*(1+oyna)))])
        m = skia.Matrix(); m.setRotate(r.uniform(-25, 25)+(90 if r.random() < .3 else 0)); m.postScale(.55, .55); m.postTranslate(cx+r.uniform(0, 900), cy+r.uniform(0, 900))
        s.K.drawPath(q, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kClear)); s.C.drawPath(q, skia.Paint(AntiAlias=True, Shader=g))
        s.C.drawPath(q, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kModulate, Shader=(doku or DOKU).makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, _sd, m)))  # Shaders.Blend her çağrıda derleniyor (170 ms), iki çizim 1 ms
        w = s.kur if kur is None else kur
        if w > 0: s.kursun(q, w)
    def kursun(s, q, w=None):
        w = w or s.kur
        s.C.drawPath(q, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeJoin=skia.Paint.kRound_Join, StrokeCap=skia.Paint.kRound_Cap, Color=R('050506')))
        s.K.drawPath(q, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeJoin=skia.Paint.kRound_Join, StrokeCap=skia.Paint.kRound_Cap, Color=R('FFFFFF')))
    def cz(s, q, w=5., uc=.2, ucb=.2, a=235, r=None):
        """fırçayla sürülmüş boya çizgisi (camın üstünde, kurşun değil)"""
        m = skia.PathMeasure(q, False); p = skia.Paint(AntiAlias=True, Color=r or skia.ColorSetA(BOYA, a))
        while True:
            L = m.getLength()
            if L > .5:
                n = max(8, min(90, int(L/6))); P, N, G = [], [], []
                for i in range(n+1):
                    u = i/n; o, t = m.getPosTan(L*u); P.append((o.x(), o.y())); N.append((-t.y(), t.x())); e = 1. if m.isClosed() else min(1., uc+(1-uc)*min(1., u/.2))*min(1., ucb+(1-ucb)*min(1., (1-u)/.2))
                    G.append(w*.5*e*(1+.18*math.sin(u*L*.03+P[0][0])))
                P, N, G = np.array(P), np.array(N), np.array(G)[:, None]; s.C.drawPath(cok(np.vstack([P+N*G, (P-N*G)[::-1]])), p)
            if not m.nextContour(): break
    def golge(s, q, p0, p1, a=150):
        """sulandırılmış boya: p0'da koyu, p1'de yok"""
        s.C.drawPath(q, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(*p0), skia.Point(*p1)], [skia.ColorSetA(BOYA, a), skia.ColorSetA(BOYA, 0)])))
    def boya(s, q, a=235): s.C.drawPath(q, skia.Paint(AntiAlias=True, Color=skia.ColorSetA(BOYA, a)))
    def kazi(s, q, renk, w=3.): s.C.drawPath(q, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, Color=R(renk, 220)))
    def diz(s): return tuple(np.asarray(q.toarray(colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType)) for q in (s.sc, s.sk))
# ---- ışık
_G = {}
def izgara():
    if 'X' not in _G: Y, X = np.mgrid[0:PH//4, 0:PW//4].astype(f32)*4/OLC; _G['X'], _G['Y'] = X, Y
    return _G['X'], _G['Y']
def buyut(a): return cv2.resize(a, (PW, PH), interpolation=cv2.INTER_LINEAR)
def _bulut(t, s=3):
    if s not in _G: r = np.random.default_rng(s); a = r.standard_normal((512, 512)).astype(f32); F = np.fft.fft2(a); f = np.hypot(np.fft.fftfreq(512)[:, None], np.fft.fftfreq(512)[None])*512; b = np.fft.ifft2(F*np.exp(-(f/9)**1.1)).real; _G[s] = ((b-b.mean())/b.std()).astype(f32)
    X, Y = izgara(); return cv2.remap(_G[s], (X*.16+t*7) % 511, (Y*.22+t*1.5) % 511, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
def _dal(t):
    """pencerenin dışındaki ağacın yumuşak gölgesi: hafifçe sallanır"""
    if 'dal' not in _G:
        r = np.random.default_rng(12); a = np.zeros((640, 1100), f32)
        for i in range(7):
            x, y = r.uniform(0, 1100), -20.; w = r.uniform(9, 16); d = r.uniform(.9, 2.2)
            for j in range(60):
                nx, ny = x+13*math.cos(d), y+13*math.sin(d); cv2.line(a, (int(x), int(y)), (int(nx), int(ny)), .8, max(1, int(w))); x, y = nx, ny; w *= .97; d += r.normal(0, .12)
                for _ in range(3): cv2.ellipse(a, (int(x+r.normal(0, 34)), int(y+r.normal(0, 30))), (int(r.uniform(9, 20)), int(r.uniform(4, 9))), r.uniform(0, 180), 0, 360, .75, -1)
        _G['dal'] = cv2.GaussianBlur(a, (0, 0), 7)
    X, Y = izgara(); x = X*.5+40+(14*math.sin(t*.7)+6*math.sin(t*1.9+1))*(1-Y/1400); y = Y*.5+20+7*math.sin(t*.9+.6)+3*math.sin(t*2.3); return cv2.remap(_G['dal'], x.astype(f32), y.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
_LUT = ((np.arange(256)/255.)**2.55).astype(f32)  # 2,2'den dik: cam kalınmış gibi doygun ve koyu
def isik(v, t=0., E=1.15, renk=(1., .97, .90), odak=None, bulut=.22, hale=.15, ic=.004, kenar=.62, sus=None, dal=0., soguk=.85):
    """v'yi arkadan aydınlatır. renk RGB; odak [(x, y, yarıçap, güç)]; sus: 0..1 ek ışık haritası (PH//4 boyunda)"""
    C, K = v.diz(); X, Y = izgara()
    L = E*(1+bulut*_bulut(t))*(1.06-.16*(Y/H))
    if dal: L = L*(1-dal*_dal(t))
    for (x, y, r, g) in odak or []: L = L+g*np.exp(-((X-x)**2+(Y-y)**2)/(2*r*r))
    if sus is not None: L = L*sus
    k = K[..., 0].astype(f32)/255; kk = cv2.resize(k, (PW//4, PH//4), interpolation=cv2.INTER_AREA)
    # kurşun dibinde biriken kir: camın kenarı koyu
    L = L*(1-kenar*np.clip(cv2.GaussianBlur(kk, (0, 0), 5*OLC)*1.5, 0, 1)); L = buyut(L)
    T = _LUT[C[..., :3]]; rb = np.array(renk[::-1], f32); O = T*(L[..., None]*rb)
    # hale: ışık kurşunun üstüne taşar
    s = cv2.resize(O, (PW//4, PH//4), interpolation=cv2.INTER_AREA); h1 = cv2.GaussianBlur(s, (0, 0), 3.2*OLC); h2 = cv2.GaussianBlur(cv2.resize(s, (PW//16, PH//16), interpolation=cv2.INTER_AREA), (0, 0), 6*OLC)
    O += buyut(h1)*hale*.55+buyut(cv2.resize(h2, (PW//4, PH//4)))*hale*.5
    if sus is not None and soguk > 0:                                  # karanlıkta renk de çekilir: ten kararıp başka renge dönmez, maviye kayar
        k_ = buyut(np.clip(1-sus*1.6, 0, 1).astype(f32))[..., None]*soguk; g_ = O@np.array([.10, .62, .28], f32); O = O*(1-k_)+g_[..., None]*np.array([1.9, 1.35, 1.0], f32)*k_
    # kurşun: içeriden çok az ışık, kabarık sırt
    if ic > 0:
        kb = cv2.GaussianBlur(k, (0, 0), 1.6*OLC); gx = cv2.Sobel(kb, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(kb, cv2.CV_32F, 0, 1, ksize=3); O += (k*(ic+np.clip(-gx*.7-gy, 0, 1)*ic*3.2))[..., None]*np.array([1.05, 1., .95], f32)
    O = O*1.08; O = (O*(2.51*O+.03))/(O*(2.43*O+.59)+.14)  # filmsi eğri
    return (np.clip(O, 0, 1)**(1/2.2)*255+.5).astype(np.uint8)
# ---- zemin camları
def mozaik(v, alan, n, renkler, tohum=1, kur=None, yass=1., oyna=.2, gevset=3):
    """alan (x0,y0,x1,y1) içini Voronoi parçalarıyla döşer"""
    r = np.random.default_rng(tohum); x0, y0, x1, y1 = alan; P = np.c_[r.uniform(x0, x1, n), r.uniform(y0*yass, y1*yass, n)]; rect = (int(x0)-3000, int(y0*yass)-3000, int(x1-x0)+6000, int((y1-y0)*yass)+6000); pr = random.Random(tohum)
    for k in range(gevset+1):
        sd = cv2.Subdiv2D(rect)
        for p in P: sd.insert((float(p[0]), float(p[1])))
        F, C_ = sd.getVoronoiFacetList([]); P = np.array([[min(x1-1, max(x0+1, f[:, 0].mean())), min(y1*yass-1, max(y0*yass+1, f[:, 1].mean()))] if k < gevset else c for f, c in zip(F, C_)])
    with v.icinde(cok([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])):
        for i, f in enumerate(F): f = f.copy(); f[:, 1] /= yass; v.cam(cok(f), pr.choice(renkler), kur, tohum*1000+i, oyna=oyna)

# ---- boyalı bezek: kobaltın üstüne sürülüp kazınmış sarmaşık (1410 Avusturya camlarındaki gibi)
def _sarmasik(n=640):
    y = skia.Surface(n, n); c = y.getCanvas(); c.clear(R('FFFFFF')); p = skia.Paint(AntiAlias=True, Color=R('2A2630', 150)); c.drawRect(skia.Rect(0, 0, n, n), p)
    a = skia.Paint(AntiAlias=True, Color=R('FFFFFF'), Style=skia.Paint.kStroke_Style, StrokeWidth=6.5, StrokeCap=skia.Paint.kRound_Cap); d = skia.Paint(AntiAlias=True, Color=R('FFFFFF')); g = n/4
    for i in range(-1, 5):
        for j in range(-1, 5):
            cx, cy = (i+.5)*g, (j+.5)*g; yn = 1 if (i+j) % 2 == 0 else -1; P = [(cx+yn*(g*.50-g*.42*u)*math.cos(u*8.2+(0 if yn > 0 else math.pi)), cy+(g*.50-g*.42*u)*math.sin(u*8.2)) for u in np.linspace(0, 1, 26)]; c.drawPath(egri(P), a)
            for k in range(2, 24, 3):
                x, z = P[k]; an = k*.33*yn+1.1; c.save(); c.translate(x, z); c.rotate(math.degrees(an)); c.drawPath(egri([(0, 0), (11, -9), (25, -4), (29, 0), (25, 5), (11, 9)], True), d); c.restore()
            c.drawCircle(*P[-1], 9, d)
    return y.makeImageSnapshot()
BEZEK = _sarmasik()
def bezekli(v, q, sc=.5, dx=0, dy=0, al=1.):
    m = skia.Matrix(); m.setScale(sc, sc); m.postTranslate(dx, dy); v.C.drawPath(q, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kMultiply, Alpha=int(255*al), Shader=BEZEK.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, _sd, m)))
def inci(v, P, r=8, ar=2.35, kur=0, renk=AK):
    """kara şerit üstünde kazınmış inci dizisi (12-13. yüzyıl kenar bezeği); P kapalı ya da açık eğri"""
    q = egri(P) if not isinstance(P, skia.Path) else P
    v.C.drawPath(q, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=r*3.1, Color=R('0A0807'))); m = skia.PathMeasure(q, False); L = m.getLength(); n = max(2, int(L/(r*ar))); p = skia.Paint(AntiAlias=True, Color=R(renk))
    for i in range(n): o = m.getPosTan(L*(i+.5)/n)[0]; v.C.drawCircle(o.x(), o.y(), r*(.82+.16*math.sin(i*2.7)), p)
def serit(v, P, w, renkler, adim, kur=None, tohum=1):
    """eğri boyunca parçalara bölünmüş cam kenar (beyaz file, renkli bordür)"""
    P = np.array(P, float); n = max(2, int(sum(np.hypot(*(P[1:]-P[:-1]).T))/adim)); r = random.Random(tohum)
    for i in range(n):
        A, B = [], []
        for j in range(5):
            u = (i+j/4)/n; o = ara(P, u); d = ara(P, min(1, u+.004))-ara(P, max(0, u-.004)); d /= np.hypot(*d)+1e-6; N = np.array([-d[1], d[0]])*w/2; A.append(o+N); B.append(o-N)
        v.cam(cok(A+B[::-1]), renkler[i % len(renkler)] if r.random() > .12 else r.choice(renkler), kur, tohum*100+i)

def halkali(v, w, h, renkler, tohum=1, kur=None, mx=None, my=None, adim=(120, 175), dilim=210, bez=True, oyna=.13):
    """gökyüzü ve duvar: bir merkezden açılan halkalar, her halka kendi dilimlerine bölünmüş (rastgele çokgen değil, usta işi bölme)"""
    r = random.Random(tohum); mx = w*.5 if mx is None else mx; my = h*1.35 if my is None else my; R0 = 80; Rm = max(math.hypot(x-mx, y-my) for x in (0, w) for y in (0, h))+60; i = 0
    while R0 < Rm:
        R1 = R0+r.uniform(*adim); n = max(6, round(2*math.pi*(R0+R1)/2/(dilim*r.uniform(.85, 1.35)))); o = r.uniform(0, 1); c = renkler[(i*2+tohum) % len(renkler)]
        for j in range(n):
            a, b = [(j+o+k)*2*math.pi/n for k in (0, 1)]; am = (a+b)/2; X_, Y_ = mx+(R0+R1)/2*math.cos(am), my+(R0+R1)/2*math.sin(am)
            if not (-dilim*1.4 < X_ < w+dilim*1.4 and -dilim*1.4 < Y_ < h+dilim*1.4): continue
            P = [(mx+R0*math.cos(a+(b-a)*k/6), my+R0*math.sin(a+(b-a)*k/6)) for k in range(7)]+[(mx+R1*math.cos(b-(b-a)*k/6), my+R1*math.sin(b-(b-a)*k/6)) for k in range(7)]; q = cok(P); c2 = c if r.random() < .72 else r.choice(renkler); v.cam(q, c2, (kur or v.kur)*r.uniform(.8, 1.25), tohum*997+i*61+j, oyna=oyna)
            if bez and i % 2 == 0: bezekli(v, q, .40 if i % 4 else .30, dx=i*37)
            elif i % 2 and r.random() < .8:                              # sade halkada fırçayla tarama
                for k in (.25, .5, .75): e = a+(b-a)*k; v.cz(egri([(mx+(R0+14)*math.cos(e), my+(R0+14)*math.sin(e)), (mx+(R1-26-20*(k == .5))*math.cos(e), my+(R1-26-20*(k == .5))*math.sin(e))]), 3.2, .9, .1, a=70)
        R0 = R1; i += 1
