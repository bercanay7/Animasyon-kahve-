"""Pencereden görünen gece şehri, bin penceresi, dağ yolu; fener ve telefon. Fenerin delikleri = şehirde sönen pencereler."""
from kisi import *
N_K = 1000
VEV = np.array([1238., 700., 10.]); SARAY = np.array([612., 556., 14.])  # vezirin evi, saraydaki pencere
OZEL = {4: [(SARAY, 176, 112, 1)], 7: [(VEV, 92, 62, 0)]}
def _kur():
    r = np.random.default_rng(19); E, P = [], []; n = 13
    for s in range(n):
        u = s/(n-1); b = kar(24, 104, u**1.25); x = -60+r.uniform(0, b)
        while x < 1990:
            w, h = b*r.uniform(.75, 1.55), b*r.uniform(.75, 1.45); yb = 505+455*u**1.18-46*(1-u)*math.cos((x-820)/620)+r.uniform(-.12, .12)*b; tip = r.uniform(); E.append((x, yb, w, h, u, 1 if tip < .13 else 2 if tip < .22 else 0, r.uniform(-1, 1)))
            nx, ny = max(1, int(w/(b*.27))), max(1, int(h/(b*.36)))
            for i in range(nx):
                for j in range(ny):
                    if r.uniform() < .84: P.append((x+w*(i+.5)/nx+r.uniform(-.03, .03)*b, yb-h+h*(j+.55)/ny, b*.075, s, len(E)-1))
            x += w*r.uniform(.94, 1.1)
        if s in OZEL: [E.append((x-w*.5, y+h*.55, w, h, u, tip, .4)) for (x, y, b), w, h, tip in OZEL[s]]
    S = np.array([[e[0], e[1], e[2], e[3], round(e[4]*(n-1))] for e in E]); G = []
    for x, y, b, s, e in P:
        o = S[(S[:, 4] > s) | ((np.arange(len(S)) != e) & (S[:, 4] == s) & (np.arange(len(S)) > e))]; b_ = b*1.2
        if 6 < x < 1914 and y < 942 and not ((o[:, 0] < x+b_) & (o[:, 0]+o[:, 2] > x-b_) & (o[:, 1]-o[:, 3] < y+b_*1.4)).any(): G.append((x, y, b))
    G = np.array(G); i = r.permutation(len(G)); return E, G[i]
EV, _P = _kur(); PK, PB = _P[:N_K], _P[N_K:N_K+260]                     # PK: üç yılın kızları; PB: kaçıp dönenler
YOLU = [(1180, 520), (1290, 478), (1400, 470), (1500, 440), (1440, 408), (1350, 392), (1300, 366), (1345, 342), (1400, 322), (1385, 300), (1352, 284), (1366, 264)]          # sırtın çizgisinde biter; göğe taşmaz
def _bakis(cx, cy, z): return lambda P: (np.asarray(P, float)-(cx, cy))*z+(960, 540)
def _ev(c, e, gun):
    x, y, w, h, u, tip, a = e; k = skia.Paint(AntiAlias=True); t0, t1 = np.array((44, 58, 96.)), np.array((22, 27, 50.)); g0, g1 = np.array((214, 176, 160.)), np.array((150, 104, 84.)); f = kar(kar(t0, t1, u), kar(g0, g1, u), gun)*(1+.13*a); R_ = lambda q: skia.Color(*(int(min(255, max(0, v))) for v in q))
    k.setShader(skia.GradientShader.MakeLinear([skia.Point(x, y-h), skia.Point(x+w*.4, y+h*.5)], [R_(f*1.22), R_(f*.62)])); q = skia.Path(); q.addRect(skia.Rect(x, y-h, x+w, y+260))
    if tip == 1: q.addPath(egri([(x+w*.14, y-h+2), (x+w*.2, y-h-w*.24), (x+w*.5, y-h-w*.40), (x+w*.8, y-h-w*.24), (x+w*.86, y-h+2)], True, .6))
    if tip == 2: q.addRect(skia.Rect(x+w*.55, y-h-w*.34, x+w*.95, y-h+2))
    c.drawPath(q, k); k = skia.Paint(AntiAlias=True, Color=R_(f*1.5)); c.drawRect(skia.Rect(x-w*.015, y-h-w*.035, x+w*1.015, y-h+w*.02), k)
def _pen(c, x, y, b, r, al=1.): q = skia.Path(); q.moveTo(x-b, y+b*1.5); q.lineTo(x-b, y-b*.4); q.cubicTo(x-b, y-b*1.3, x-b*.3, y-b*1.6, x, y-b*1.9); q.cubicTo(x+b*.3, y-b*1.6, x+b, y-b*1.3, x+b, y-b*.4); q.lineTo(x+b, y+b*1.5); q.close(); c.drawPath(q, skia.Paint(AntiAlias=True, Color=skia.ColorSetA(r, int(255*al))))
def _yuzey(): s = skia.Surface(PW, PH); c = s.getCanvas(); c.clear(0xFF000000); c.scale(OLC, OLC); return s, c
def _dizi(s): return LIN[s.toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)[..., :3]]
def _senlik():
    """ışık dizilerinin yeri: üst üste binip çam ağacına benzemesin diye aralıklı"""
    r = np.random.default_rng(31); L = []
    for _ in range(900):
        x, y = r.uniform(110, 1800), r.uniform(600, 905); w = kar(50, 190, (y-600)/300)
        if all(abs(y-b) > 26+(y-600)*.11 or x > a+c+26 or a > x+w+26 for a, b, c in L): L.append((x, y, w))
        if len(L) >= 26: break
    return L
_SENLIK = _senlik()
def sehir(t, k_=None, b_=None, saray=0., vezir=1., kervan=None, gun=0., bak=(960, 540, 1.), kivil=None, senlik=0., gos=0., parla=None, ek=None, ek0=None):
    """k_: 1000 pencerenin yanması 0..1; b_: dönenlerin pencereleri; kervan: yoldaki fenerlerin yeri (0..1 dizi);
    gos: sönük kalan pencerelerin görünürlüğü 0..1; parla: her sönük pencerenin soğuk parıltısı -> doğrusal kare"""
    cx, cy, z = bak; s, c = _yuzey(); p = skia.Paint(AntiAlias=True); R_ = lambda a, b: skia.Color(*(int(kar(v, w, gun)) for v, w in zip(a, b)))
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 600)], [R_((10, 13, 34), (118, 130, 178)), R_((34, 44, 82), (246, 186, 160))])); c.drawPaint(p); c.translate(960-cx*z, 540-cy*z); c.scale(z, z)
    r = np.random.default_rng(8)
    if gun < .9:
        for i in range(170): x, y, a = r.uniform(-60, 1980), r.uniform(-40, 330), r.uniform(.2, 1.); c.drawCircle(x, y, .8+a*.9, skia.Paint(AntiAlias=True, Color=skia.Color(210, 214, 235, int(255*a*(1-gun)*(.55+.35*math.sin(t*1.5+i))))))
    for i, (y0, am, g0, g1) in enumerate(((300, 74, (27, 35, 70), (176, 150, 176)), (392, 60, (21, 28, 58), (150, 120, 146)), (470, 40, (17, 22, 46), (128, 96, 112)))):
        P = [(-200, 900)]+[(x, y0-am*(math.sin(x*.0061+i*2.1)+.5*math.sin(x*.0143+i)+.3*math.sin(x*.031+i*3))*(.45+.55*min(1, abs(x-700)/800))) for x in range(-200, 2160, 40)]+[(2160, 900)]; c.drawPath(egri(P, True), skia.Paint(AntiAlias=True, Color=R_(g0, g1)))
    yl = egri(YOLU); c.drawPath(yl, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=5, Color=R_((40, 50, 88), (208, 170, 160)), StrokeCap=skia.Paint.kRound_Cap))
    for e in EV: _ev(c, e, gun)
    kara, ko = R_((10, 12, 26), (84, 60, 62)), 1.
    for x, y, b in PK: _pen(c, x, y, b, kara, .9)
    for x, y, b in PB: _pen(c, x, y, b, kara, .9)
    _pen(c, *SARAY, kara); _pen(c, *VEV, kara); ek0 and ek0(c); im = _dizi(s); im = im*(.9 if gun < .5 else 1.05)
    # ışık katı
    s, c = _yuzey(); c.translate(960-cx*z, 540-cy*z); c.scale(z, z); A_ = skia.Color(255, 178, 84); ti = lambda i: .82+.18*math.sin(t*(2.1+i % 5*.4)+i)
    if k_ is not None:
        for i, ((x, y, b), g) in enumerate(zip(PK, k_)):
            if g > .02: _pen(c, x, y, b, A_, g*ti(i))
    if b_ is not None:
        for i, ((x, y, b), g) in enumerate(zip(PB, b_)):
            if g > .02: _pen(c, x, y, b, skia.Color(255, 190, 104), g*ti(i+7))
    if saray > .02: _pen(c, *SARAY, A_, saray)
    if vezir > .02: _pen(c, *VEV, A_, vezir*ti(3))
    if ek: ek(c)
    if kervan is not None:
        m = skia.PathMeasure(yl, False); L = m.getLength()
        for i, q in enumerate(kervan):
            if 0 < q < 1: o = m.getPosTan(q*L)[0]; g = min(1., q*12, (1-q)*9); c.drawCircle(o.x()+2*math.sin(i*3.3), o.y()-5-1.6*abs(math.sin(t*5+i)), kar(3.6, 1.7, q), skia.Paint(AntiAlias=True, Color=skia.Color(255, 196, 110, int(255*g))))
    if senlik > 0:                                                        # sokaklara gerilmiş ışık dizileri, sofralar
        r = np.random.default_rng(31)
        for i, (x, y, w) in enumerate(_SENLIK):
            g = min(1., max(0., senlik*len(_SENLIK)-i)); [c.drawCircle(x+w*j/9, y+w*.16*math.sin(math.pi*j/9), kar(1.8, 3.6, (y-600)/300), skia.Paint(AntiAlias=True, Color=(skia.Color(255, 206, 120, int(255*g)), skia.Color(255, 140, 84, int(255*g)), skia.Color(255, 226, 170, int(255*g)))[(i+j) % 3])) for j in range(10)]
    if kivil is not None:
        for x, y, b, g in kivil: c.drawCircle(x, y, b, skia.Paint(AntiAlias=True, Color=skia.Color(255, 200, 120, int(255*min(1, g)))))
    I = _dizi(s); im = im+I*2.0+yay_buyuk(I, 9)*1.5+yay_buyuk(I, 46)*1.3
    if gos > 0:                                                           # sönük kalanlar: yerlerinde soğuk, ince bir çerçeve
        s, c = _yuzey(); c.translate(960-cx*z, 540-cy*z); c.scale(z, z)
        for i, (x, y, b) in enumerate(PK): g = gos if parla is None else gos*parla[i]; g > .02 and _pen(c, x, y, b*1.05, skia.Color(150, 178, 232), g)
        I = _dizi(s); im = im+I*.55+yay_buyuk(I, 12)*.5
    return im
def cerceve(T, z=1., gun=0., isik=1.):
    """kralın penceresi: iç duvar, sivri kemer, taş eşik. z: yaklaşınca dışarı taşar"""
    F = lambda f: f*isik
    with T.yer(960, 924-384*z, z):
        ic = egri([(-690, 520), (-700, 60), (-690, -190), (-560, -400), (-300, -540), (0, -640), (300, -540), (560, -400), (690, -190), (700, 60), (690, 520)]); ic.lineTo(690, 900); ic.lineTo(-690, 900); ic.close(); d = skia.Path(); d.addRect(skia.Rect(-1500, -1100, 1500, 1100)); q = skia.Op(d, ic, skia.PathOp.kDifference_PathOp); T.dol(q, R('6a6058'), ((-960, 0), (-600, 0), F(.34), F(.16)), .25)
        k = [(-690, 520), (-700, 60), (-690, -190), (-560, -400), (-300, -540), (0, -640), (300, -540), (560, -400), (690, -190), (700, 60), (690, 520)]; T.cz(k, 46, R('27566a'), .95, .95, F(.42), .4); T.cz(k, 34, R('1c3a57'), .95, .95, F(.42), .35); T.cz([(x*1.032, y*1.032) for x, y in k], 6, ALT, .9, .9, F(.55), .5); T.cz([(x*.968, y*.968) for x, y in k], 6, ALT, .9, .9, F(.5), .5)
        for p in ornek(egri(k), 60): T.dol(egri([(p[0], p[1]-9), (p[0]+8, p[1]), (p[0], p[1]+9), (p[0]-8, p[1])], True, .3), ALT, F(.45), .45, al=.8)
        T.dol(egri([(-1100, 396), (0, 384), (1100, 396), (1100, 700), (-1100, 700)], True, .05), R('8a7c6e'), ((0, 390), (0, 560), F(.40), F(.16)), .5); T.isik(egri([(-1100, 396), (0, 384), (1100, 396), (1100, 412), (0, 401), (-1100, 412)], True, .05), F(.75), .8, .6, 3)
# ---------------------------------------------------------------- fener
FX, FY = 960., 520.
def _fener_yeri():
    """1000 delik: şaşırtmalı sıralar, baklava göbekler (büyüyen delikler). Üçüncü sütun bakış açısı, dördüncü delik boyu"""
    n = 37; v = np.linspace(0, 1, n); a = np.interp(v, [0, .12, .3, .5, .7, .88, 1], [112, 158, 194, 206, 200, 168, 122]); k = np.maximum(1, np.round(a/a.sum()*N_K)).astype(int); k[n//2] += N_K-k.sum(); P = np.zeros((N_K, 4)); sir = np.argsort(PK[:, 1])[::-1]; i = 0
    for j in range(n):
        g = sir[i:i+k[j]]; g = g[np.argsort(PK[g, 0])]; ad = 2.5/k[n//2]; th = (np.arange(k[j])-(k[j]-1)/2+(.25 if j % 2 else -.25))*2.5/k[j]; P[g, 0] = FX+a[j]*np.sin(th); P[g, 1] = FY+226-444*v[j]-12*np.cos(th)*(1-v[j]*2); P[g, 2] = np.cos(th)
        d = np.abs(((th/.82+.5) % 1)-.5)*2+np.abs(((v[j]*3) % 1)-.5)*2; P[g, 3] = np.where(np.abs(d-1.) < .16, 1.55, np.where(d < .34, 1.8, .82)); i += k[j]
    return P
FP = _fener_yeri(); SON_DELIK = (960., 232.)
def fener_govde(T, al=1., isik=1.):
    F = lambda f: f*isik; X = FX; y = FY; PR = R('5a3c1a'); PK_ = R('2c1a0c')
    g = egri([(X-70, y+262), (X-150, y+216), (X-206, y+110), (X-216, y+10), (X-190, y-104), (X-128, y-196), (X-66, y-244), (X+66, y-244), (X+128, y-196), (X+190, y-104), (X+216, y+10), (X+206, y+110), (X+150, y+216), (X+70, y+262)], True); T.dol(g, PR, ((X-220, 0), (X+220, 0), F(.34), F(.62)), .6, al=al)
    with T.icinde(g): T.isik(egri([(X-240, y-280), (X-150, y-280), (X-150, y+300), (X-240, y+300)], True), F(.06), .2, .7*al, 40); T.isik(egri([(X+240, y-280), (X+150, y-280), (X+150, y+300), (X+240, y+300)], True), F(.06), .2, .7*al, 40)
    for a, w in ((y+266, 86), (y-246, 78)): T.dol(egri([(X-w, a-13), (X+w, a-13), (X+w+10, a+4), (X+w, a+15), (X-w, a+15), (X-w-10, a+4)], True, .3), ALT, ((X-90, 0), (X+90, 0), F(.35), F(.7)), .6, al=al)
    T.dol(egri([(X-74, y-258), (X-60, y-296), (X-30, y-322), (X, y-352), (X+30, y-322), (X+60, y-296), (X+74, y-258)], True), PR, ((X-70, 0), (X+70, 0), F(.24), F(.5)), .5, al=al); T.dol(elips(X, y-356, 11, 13), ALT, F(.6), .6, al=al)
    for a in (-1, 0, 1): T.dol(uzuv([(X+a*66, y+276), (X+a*82, y+312), (X+a*96, y+318)], [22, 16, 12]), ALT, F(.5), .5, al=al)
# ---------------------------------------------------------------- telefon
EKR = (262., 128., 1658., 913.3)                                       # ekranın yeri (16:9)
def telefon_yap(ekran, t, u=1., T=None, ekisik=1.):
    """ekran: bitmiş kare (bgr u8). Karanlıkta iki elin tuttuğu telefon. u: 0 kare tam ekran, 1 telefonun içinde -> bgr"""
    x0, y0, x1, y1 = [kar(a, b, u) for a, b in zip((0., 0., 1920., 1080.), EKR)]; w, h = round((x1-x0)*OLC), round((y1-y0)*OLC); im = np.zeros((PH, PW, 3), f32)+np.array([.0022, .0030, .0060], f32); r = 12*u; pay = 20*u; yan = 196*u                    # uzun gövde: 16:9 görüntünün iki yanında, telefonda video izlerkenki siyah pay
    s, c = _yuzey(); R_ = lambda d: skia.RRect.MakeRectXY(skia.Rect(x0-yan-d, y0-pay*.35-d, x1+yan+d, y1+pay*.35+d), 74*u+d, 74*u+d); c.drawRRect(R_(15*u), skia.Paint(AntiAlias=True, Color=skia.Color(62, 66, 80))); c.drawRRect(R_(15*u), skia.Paint(AntiAlias=True, Color=skia.Color(158, 168, 192), Style=skia.Paint.kStroke_Style, StrokeWidth=4)); c.drawRRect(R_(2*u), skia.Paint(AntiAlias=True, Color=skia.Color(9, 10, 15))); c.drawCircle(x0-yan*.76, (y0+y1)/2, 11*u, skia.Paint(AntiAlias=True, Color=skia.Color(26, 30, 42))); c.drawCircle(x0-yan*.76-3*u, (y0+y1)/2-3*u, 3.5*u, skia.Paint(AntiAlias=True, Color=skia.Color(66, 78, 110))); g = _dizi(s); im = np.maximum(im, g)
    s, c = _yuzey(); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), r, r), skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)); m = _dizi(s)[..., :1]; e = cv2.resize(ekran, (w, h), interpolation=cv2.INTER_AREA); a, b = round(x0*OLC), round(y0*OLC); E = np.zeros((PH, PW, 3), f32); q = E[max(0, b):b+h, max(0, a):a+w]; q[:] = ac(e[:q.shape[0], :q.shape[1]])/1.35; im = im*(1-m)+E*m*ekisik
    ya = yay_buyuk(E*m, 120)*.9*u; im = im*1.0+ya*.16*(1-m)
    return im, ya

__all__ = [n for n in dir() if not n.startswith('__')]
