"""Filmin eşyası: dalga, kule, saray, gemi, fener, fişek, güneş, bulut, balık; kamera, sayfa dönüşü."""
from deniz import *
def kam(c, cx, cy, z=1., d=1., a=0.): zz = 1+(z-1)*d; c.translate(W/2, H/2); (c.rotate(a) if a else None); c.scale(zz, zz); c.translate(-cx*d, -cy*d)
def ara(t, K):
    """K: [(zaman, değer), ...]; aralar yumuşak. Değer sayı ya da demet."""
    if t <= K[0][0]: return K[0][1]
    for (a, u), (b, v) in zip(K, K[1:]):
        if t <= b: q = sm(t, a, b); return tuple(x+(y-x)*q for x, y in zip(u, v)) if isinstance(u, tuple) else u+(v-u)*q
    return K[-1][1]
def morf(P, Q, u): return [(a[0]+(b[0]-a[0])*u, a[1]+(b[1]-a[1])*u) for a, b in zip(P, Q)]
def parla(c, x, y, r, col=ALTIN, a=.4): c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x, y), r, [renk(col, a), renk(col, a*.35), renk(col, 0)], [0, .4, 1])))
# ---- esinti: hep sağ alttan
def esin(t, G, x=None, hiz=1500., s=.9):
    """G: esinti anları. x verilirse dalga sağdan sola yürür."""
    d = 0 if x is None else (W-x)/hiz; v = 0.
    for g in G: u = t-g-d; v += 0 if u <= 0 else math.exp(-u/s*2.2)*min(1, u/.16)*(1+.35*math.sin(u*13))
    return v
def cevir(t, T, sure=1.25, once=.95):
    """Sayfa dönüş oranı: önce köşe kıpırdar, iner; sonra yaprak döner."""
    if t < T: return .075*math.sin(math.pi*ln(t, T-once, T-.12))**1.5 if t > T-once else 0.
    u = ln(t, T, T+sure); return u*u*(3-2*u)*.55+.45*u**1.35
def sayfa(t, T, U, A, S, sure=1.25, once=.95):
    """U(t), A(t): sahne çizen işlevler (kanvas alır). Dönüş dışındaysa yalnız gereken çizilir."""
    u = cevir(t, T, sure, once)
    if t < T and u <= 1e-4: return ciz(U, t, S)
    if u >= 1: return ciz(A, t, S)
    return kivir(ciz(U, t, S), ciz(A, t, S), u)
_T = {}
def ciz(f, t, S=1.):
    if S not in _T: _T[S] = tuval(S)
    y = _T[S]; c = y.getCanvas(); c.restoreToCount(1); c.save(); c.clear(skia.ColorBLACK); c.scale(S, S); f(c, t); c.restoreToCount(1); return oku(y)[..., :3].copy()
# ---- dalga ve gök
def dalga_kati(c, y0, A, L, faz, col, h=18, kop=9, x0=-140, x1=W+140, isik=None, alt=H+200, tohum=1):
    """Sivri tepeli dalga yaprağı; tepesinde ince köpük şeridi."""
    n = int((x1-x0+2*L)/(L/30.)); a = np.linspace(x0-L, x1+L, n); k = 2*np.pi/L; g = 1+.35*np.sin(a*k*.37+tohum*2.1); X = a-np.minimum(A*.95*g, .80/k)*np.sin(k*a+faz); Y = y0-A*g*np.cos(k*a+faz)+A*.3*np.sin(a*k*.23+tohum)
    P = list(zip(X, Y)); p = yol([(X[0], alt)]+P+[(X[-1], alt)], True)
    if kop: kagit(c, p, KOPUK, h, kenar=.8); q = yol([(X[0], alt)]+[(x, y+kop*(.75+.5*math.sin(x*.013+tohum))) for x, y in P]+[(X[-1], alt)], True); sur(c, q, col, 1., isik); return
    kagit(c, p, col, h, isik=isik)
def gunes(c, x, y, r, t=0., col=(MERCAN, rgb('f07d57'), SEFT), n=26, h=10, a=1., ac=1.):
    """Kesme güneş: iç içe üç halka, kenarı yaprak yaprak."""
    for j, (rr, cc) in enumerate(((1., col[0]), (.80, col[1]), (.58, col[2]))):
        m = n*6; b = np.linspace(0, 2*np.pi, m, endpoint=False); q = r*rr*(1+(.055 if j < 2 else .02)*np.abs(np.sin(b*n/2+t*.05*(1 if j % 2 else -1)))*ac); kagit(c, yol(list(zip(x+q*np.cos(b), y+q*np.sin(b))), True), cc, h, a)
def yildiz(c, x, y, r, col=KREM, a=1., n=5, don_=0.): c.drawPath(yol([(x+math.cos(don_+i*math.pi/n)*r*(1 if i % 2 == 0 else .42), y+math.sin(don_+i*math.pi/n)*r*(1 if i % 2 == 0 else .42)) for i in range(2*n)], True), duz(col, a))
def yildizlar(c, t, n=60, tohum=4, y1=600, a=1., don_=0.):
    r = np.random.default_rng(tohum)
    for i in range(n): x, y, q, f = r.uniform(0, W), r.uniform(0, y1), r.uniform(3.5, 9.5), r.uniform(0, 6.3); yildiz(c, x, y, q, kar(KREM, ALTIN, r.random()*.6), a*(.65+.35*math.sin(t*1.7+f)), 5 if q > 6 else 4, f)
def don_(c, t, T, x, A, B, s=.13):
    """Kâğıt figür T anında dikey ekseninde döner: önce A, sonra B yüzü."""
    k = max(.05, math.sin(math.pi/2*min(1., abs(t-T)/s))); c.save(); c.translate(x, 0); c.scale(k, 1); c.translate(-x, 0); (A if t < T else B)(); c.restore()
def bulut(c, x, y, s, col=KOPUK, h=9, tohum=0, a=1.):
    r = np.random.default_rng(tohum+50); p = skia.Path(); n = 6
    for i in range(n): u = i/(n-1); q = (34+44*math.sin(math.pi*u)*r.uniform(.8, 1.15))*s; p.addCircle(x+(u-.5)*310*s, y-q*.55, q)
    p.addRoundRect(skia.Rect.MakeLTRB(x-190*s, y-32*s, x+190*s, y+8*s), 20*s, 20*s); p.setFillType(skia.PathFillType.kWinding); p = skia.Simplify(p) or p; k = skia.Path(); k.addRect(skia.Rect.MakeLTRB(x-400*s, y-300*s, x+400*s, y+4*s)); p = skia.Op(p, k, skia.PathOp.kIntersect_PathOp) or p; kagit(c, p, col, h, a)
def balik(c, x, y, s, yon=1, t=0., col=GUL, h=4): 
    c.save(); c.translate(x, y); c.scale(s*yon, s); c.rotate(6*math.sin(t*4)); p = yaprak(-34, 0, 0, 76, 21); p.addPath(yol([(-28, 0), (-56, -17+5*math.sin(t*9)), (-48, 0), (-56, 17+5*math.sin(t*9))], True)); p.setFillType(skia.PathFillType.kWinding); kagit(c, p, col, h); c.drawCircle(24, -4, 3.6, duz(MUR)); c.drawPath(yaprak(4, -9, 1.2, 17, 2.6), duz(kar(col, MUR, .35))); c.restore()
def balik_surusu(c, x, y, n, t, s=.6, yon=1, tohum=0, col=GUL, yay_=170):
    r = np.random.default_rng(tohum+9)
    for i in range(n): balik(c, x+r.normal(0, yay_)+10*math.sin(t*1.1+i), y+r.normal(0, yay_*.35)+8*math.sin(t*1.7+i*2), s*r.uniform(.6, 1.15), yon, t+i, kar(col, ALTIN, r.random()*.5))
# ---- kuleler (boy 700, taban ortası (0,0))
def _d(x0, y0, x1, y1, r=0): return skia.Path().addRoundRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)
def _pen(x, y, w, h): p = skia.Path(); p.moveTo(x-w/2, y); p.lineTo(x-w/2, y-h*.6); p.cubicTo(x-w/2, y-h, x+w/2, y-h, x+w/2, y-h*.6); p.lineTo(x+w/2, y); p.close(); return p
def kule(c, tip, x, y, s=1., koyu=0., a=0.):
    K = lambda q: kar(q, rgb('0e3440'), koyu); Kg = lambda p, q, h=6: kagit(c, p, K(q), h); c.save(); c.translate(x, y); c.rotate(D2(a)); c.scale(s, s)
    if tip == 0:                                                                          # deniz feneri
        Kg(yol([(-95, 0), (-66, -520), (66, -520), (95, 0)], True), AK); [Kg(yol([(-95+29*u, -520*u), (-95+29*(u+.13), -520*(u+.13)), (95-29*(u+.13), -520*(u+.13)), (95-29*u, -520*u)], True), rgb('c9574a'), 3) for u in (.12, .40, .68)]; Kg(_d(-92, -540, 92, -512, 6), MUR); Kg(_d(-48, -612, 48, -540, 4), ALTIN); [c.drawRect(skia.Rect.MakeLTRB(q-3, -612, q+3, -540), duz(K(MUR))) for q in (-46, -16, 16, 46)]; Kg(yol([(-66, -608), (0, -690), (66, -608)], True), rgb('c9574a')); Kg(_pen(0, 0, 54, 92), KAHVE, 2)
    elif tip == 1:                                                                        # yuvarlak taş kule, sivri külah
        Kg(yol([(-108, 0), (-100, -470), (100, -470), (108, 0)], True), rgb('cbb795')); [Kg(_pen(q, -120-150*j, 26, 50), KAHVE, 1.5) for j in range(2) for q in (-56, 0, 56)]; Kg(_d(-116, -500, 116, -462, 5), rgb('b39c78')); [Kg(_pen(-84+42*i, -380, 25, 62), KAHVE, 1.5) for i in range(5)]; Kg(yol([(-124, -498), (0, -720), (124, -498)], True), rgb('5a7383')); [c.drawPath(yol([(0, -716), (q, -500)]), kalem(K(rgb('40586a')), 3)) for q in (-62, 0, 62)]
    elif tip == 2:                                                                        # mazgallı hisar
        q = [(-104, 0), (-96, -560), (-126, -590), (-126, -690)]; [q.extend([(-126+36*i, -690), (-126+36*i, -650 if i % 2 else -690)]) if i % 2 == 0 else q.extend([(-126+36*i, -690), (-126+36*i, -650)]) for i in range(1, 7)]; q = [(-104, 0), (-96, -560), (-126, -590)]+[(-126+252*i/9+dx, -690 if i % 2 == 0 else -652) for i in range(9) for dx in (0, 28)]+[(126, -590), (96, -560), (104, 0)]; Kg(yol(q, True), rgb('8b8fa0')); [Kg(_pen(q_, y_, 22, 74), MUR, 1.5) for q_, y_ in ((-48, -430), (48, -430), (0, -270), (-48, -120), (48, -120))]; [c.drawPath(yol([(-90+30*(j % 3), -200-90*j), (-40+30*(j % 3), -200-90*j)]), kalem(K(rgb('6c7082')), 4)) for j in range(5)]
    elif tip == 3:                                                                        # saat kulesi
        Kg(_d(-92, -560, 92, 0), rgb('d99a72')); Kg(_d(-106, -400, 106, -378, 3), rgb('b97a55')); Kg(_d(-106, -578, 106, -552, 3), rgb('b97a55')); Kg(skia.Path().addCircle(0, -478, 62), AK, 4); c.drawPath(yol([(0, -478), (0, -520)]), kalem(K(MUR), 6)); c.drawPath(yol([(0, -478), (28, -462)]), kalem(K(MUR), 6)); Kg(yol([(-116, -574), (-58, -660), (58, -660), (116, -574)], True), rgb('4b7a72')); Kg(yol([(-40, -658), (0, -712), (40, -658)], True), rgb('4b7a72')); [Kg(_pen(q, -200, 34, 96), KAHVE, 1.5) for q in (-42, 42)]; Kg(_pen(0, 0, 60, 110), KAHVE, 1.5)
    elif tip == 4:                                                                        # katlı kule
        for i in range(5): w_, y_ = 104-13*i, -132*i; Kg(_d(-w_*.72, y_-118, w_*.72, y_), KREM); [Kg(_pen(q*w_*.36, y_-14, 24, 58), KAHVE, 1.5) for q in (-1, 0, 1)]; Kg(egri([(-w_*1.32, y_-112, 's'), (-w_*.8, y_-128), (0, y_-136), (w_*.8, y_-128), (w_*1.32, y_-112, 's'), (w_*.7, y_-154), (0, y_-160), (-w_*.7, y_-154)], True), rgb('a5483d'), 6)
        Kg(yaprak(0, -670, -math.pi/2, 48, 9), ALTIN, 2)
    elif tip == 5:                                                                        # eğik, kemerli
        for i in range(6): y_ = -110*i; w_ = 98-(14 if i == 5 else 0); Kg(_d(-w_, y_-104, w_, y_), AK if i % 2 == 0 else KREM); [Kg(_pen(-w_+(2*w_)*(j+.5)/5, y_-12, 26, 70), rgb('6c7f86'), 1.5) for j in range(5)]; Kg(_d(-w_-8, y_-112, w_+8, y_-100, 3), rgb('d8cbb0'), 3)
    c.restore()
# ---- mercan saray (simetrik: katlanıp kesilmiş kâğıt)
def midye(c, x, y, r, a, col, h=6, ac=1.):
    """Yelpaze biçimli kabuk dam; ac: açılma."""
    n = 7; p = skia.Path(); p.moveTo(x, y)
    for i in range(n+1): b = a+(i/n-.5)*2.5*ac; q = r*(1-.10*abs(i/n-.5)); (p.lineTo if i == 0 else (lambda X, Y: p.quadTo(x+math.cos(b-1.25/n*ac)*q*1.13, y+math.sin(b-1.25/n*ac)*q*1.13, X, Y)))(x+math.cos(b)*q, y+math.sin(b)*q)
    p.close(); kagit(c, p, col, h); [c.drawPath(yol([(x+math.cos(b)*r*.2, y+math.sin(b)*r*.2), (x+math.cos(b)*r*.9, y+math.sin(b)*r*.9)]), kalem(kar(col, AK, .35), 2.4)) for i in range(1, n) for b in [a+(i/n-.5)*2.5*ac]]
def saray(c, x, y, s=1., t=0., isik=1., kapi=0., koyu=.0):
    K = lambda q: kar(q, rgb('0e3440'), koyu); D1, D2_, D3, DAM, CAM = rgb('8d6f8f'), rgb('b98399'), rgb('d9a3a0'), rgb('35416b'), kar(rgb('8a5a2a'), rgb('ffd071'), isik); c.save(); c.translate(x, y); c.scale(s, s)
    parla(c, 0, -300, 900, ALTIN, .30*isik)
    for z in (-1, 1):
        for u, L, k in ((430, 95, 21), (540, 70, 23)): mercan(c, z*u, 10, L, K(kar(D1, DENIZ, .35)), k, 6, 5, 17)
    def govde(z, u, w, hh, col, n, dam):
        q = z*u; kagit(c, yol([(q-w, 0), (q-w*.86, -hh), (q+w*.86, -hh), (q+w, 0)], True), K(col), 9); midye(c, q, -hh+16, dam, -math.pi/2, K(DAM), 8, 1+.03*math.sin(t*1.1+u)); kagit(c, skia.Path().addCircle(q, -hh-dam*1.02, 9), K(AK), 3)
        for j in range(n): p = _pen(q, -hh+92+118*j, w*.62, 82); kagit(c, p, CAM, 1.5); c.drawPath(p, kalem(K(kar(col, MUR, .3)), 4))
    for z in (-1, 1): govde(z, 335, 62, 330, D1, 2, 100)
    for z in (-1, 1): govde(z, 205, 72, 450, D2_, 3, 118)
    kagit(c, yol([(-150, 0), (-132, -400), (132, -400), (150, 0)], True), K(D3), 10); midye(c, 0, -384, 205, -math.pi/2, K(DAM), 10, 1+.03*math.sin(t)); kagit(c, skia.Path().addCircle(0, -596, 14), K(AK), 3)
    for q in (-78, 0, 78): p = _pen(q, -258, 44, 104); kagit(c, p, CAM, 1.5); c.drawPath(p, kalem(K(kar(D3, MUR, .3)), 4))
    p = _pen(0, 0, 150, 214); kagit(c, p, kar(rgb('30202c'), rgb('ffdf98'), max(.25*isik, kapi)), 1); 
    if kapi > 0: parla(c, 0, -90, 260, rgb('ffe3a0'), .5*kapi)
    for z in (-1, 1): q = 75*(1-.86*kapi); r_ = skia.Path(); r_.moveTo(z*75, 0); r_.lineTo(z*75, -128); r_.cubicTo(z*75, -178, z*(75-q*.55), -212, z*(75-q), -214); r_.lineTo(z*(75-q), 0); r_.close(); kagit(c, r_, K(kar(D1, MUR, .12)), 5)
    c.restore()
# ---- gemi: (x,y) su kesiminin ortası
FEN = (ALTIN, GUL, LIM, SIG, SEFT)
def fener(c, x, y, r, col, yan=1.): 
    if yan > .02: parla(c, x, y, r*4.2, col, .42*yan)
    p = egri([(x, y-r, 's'), (x+r*.82, y-r*.35), (x+r*.82, y+r*.45), (x, y+r, 's'), (x-r*.82, y+r*.45), (x-r*.82, y-r*.35)], True); kagit(c, p, kar(kar(col, (40, 44, 70), .62), kar(col, (255, 246, 214), .30), yan), 2.5, kenar=.7)
YEL = [(-196, 372), (6, 470), (200, 350)]
def yelken(x, y0, y1, w0, w1, sis, yir=0.):
    """Kabaran yelken; sis: kabarma (sağa artı)."""
    p = skia.Path(); p.moveTo(x-w0, y0); p.quadTo(x+sis*.25, y0-10, x+w0, y0); p.quadTo(x+w0+sis, (y0+y1)/2, x+w1+sis*.35, y1); p.quadTo(x+sis*.6, y1+16+abs(sis)*.18, x-w1+sis*.35, y1); p.quadTo(x-w0+sis*.72, (y0+y1)/2, x-w0, y0); p.close(); return p
def gemi(c, x, y, s=1., t=0., egim=0., yan=0., sis=26., yanan=1., koyu=0., govde=rgb('6d3b2e'), yel=1., pencere=True, h=8, en=1.):
    """yan: gece ışığı; yanan: yanan fener oranı; yel: yelken açıklığı."""
    K = lambda q: kar(q, rgb('10182f'), koyu); c.save(); c.translate(x, y); c.rotate(egim); c.scale(s, s); Y0 = -96
    for (mx, mh), w in zip(YEL, (80, 102, 78)):
        kagit(c, yol([(mx-6, Y0+20), (mx-3, Y0-mh), (mx+3, Y0-mh), (mx+6, Y0+20)], True), K(KAHVE), h*.6)
        b = Y0-mh; f_ = 10*math.sin(t*5+mx); kagit(c, egri([(mx, b-26, 's'), (mx+22+sis*.3, b-30+f_*.3), (mx+52+sis*.4, b-20+f_, 's'), (mx+24+sis*.3, b-12+f_*.3), (mx, b-6, 's')], True), K(GUL), h*.5)
        for q0, q1, a, b_ in ((.10, .44, .74, .92), (.48, .90, .94, 1.12)):
            if yel > .02: kagit(c, yelken(mx, b+mh*q0, b+mh*(q0+(q1-q0)*yel), w*a*en, w*b_*en, (sis+3*math.sin(t*1.8+mx))*en), K(kar(KREM, SEFT, .25*(q0 > .3))), h)
    p = egri([(-392, Y0-46, 's'), (-352, Y0+6), (-300, Y0+2), (280, Y0+2), (352, Y0-22), (436, Y0-62, 's'), (398, Y0+22), (330, 46), (270, 72, 's'), (-268, 72, 's'), (-338, 30)], True); kagit(c, p, K(govde), h*1.2); c.save(); c.clipPath(p, True); c.drawPath(egri([(-420, Y0+34), (-200, Y0+42), (260, Y0+40), (460, Y0-14)], False), kalem(K(ALTIN), 9)); c.drawPath(egri([(-420, Y0+118), (0, Y0+126), (460, Y0+96)], False), kalem(K(kar(govde, MUR, .35)), 5)); c.restore()
    if pencere:
        for i in range(7): q = -268+88*i; kagit(c, skia.Path().addCircle(q, Y0+78, 19), K(ALTIN), 2); c.drawPath(skia.Path().addCircle(q, Y0+78, 13.5), boya(kar(K(rgb('2a3646')), rgb('ffd87f'), yan))); (parla(c, q, Y0+78, 46, ALTIN, .35*yan) if yan > .02 else None)
    if yanan > 0 or yan > 0:                                                               # fener dizileri
        U = [(-392, Y0-44)]+[(mx, Y0-mh+4) for mx, mh in YEL]+[(436, Y0-60)]; k = 0; n = 0; L = []
        for (ax, ay), (bx, by) in zip(U, U[1:]):
            m = 9; q = [((1-u)*ax+u*bx, (1-u)*ay+u*by+62*4*u*(1-u)+4*math.sin(t*1.6+u*5)) for u in np.linspace(0, 1, m)]; c.drawPath(egri(q, False), kalem(K(KAHVE), 2.2)); L += q[1:-1]
        L += [(-330+94*i, Y0-6+6*math.sin(t*1.4+i)) for i in range(8)]
        for i, (fx, fy) in enumerate(L): fener(c, fx, fy+15, 13.5, FEN[i % 5], yan*(1 if (i*7919 % 97)/97. < yanan else 0.))
    c.restore()
def yansima(c, x, y, s, t, yan=1., n=44, tohum=3, gen=430, der=250):
    """Sudaki fener ışıkları: titreyen kısa kâğıt şeritler."""
    r = np.random.default_rng(tohum)
    for i in range(n):
        u = r.random(); q = r.uniform(-1, 1)*gen*(1-.25*u); yy = y+12+der*u**1.3; w = (16+30*u)*(.6+.4*math.sin(t*2.6+i*1.9)); 
        if yan > .02: c.drawPath(yaprak(x+q*s-w*s, yy, 0, 2*w*s, (3.2+3*u)*s), duz(kar(FEN[i % 5], (255, 240, 200), .2), yan*(.85-.45*u)))
def fisek(c, x, y, r, u, col, col2=KREM, n=14, tohum=0):
    """Gökte açılan kesme çiçek; u 0..1 açılır, 1..2 dağılıp iner."""
    if u <= 0 or u >= 2: return
    rr = np.random.default_rng(tohum+8); g = 1-(1-min(1, u))**3; d = max(0, u-1); a = 1-d**1.5
    if a <= 0: return
    parla(c, x, y, r*1.5, col, .34*a*min(1, u*3))
    for k, (R, cc, m) in enumerate(((1., col, n), (.62, col2, n), (.34, col, n//2))):
        p = skia.Path()
        for i in range(m): b = 2*math.pi*(i+.5*(k % 2))/m+tohum; q0 = r*R*(.22*g+.55*d); dx, dy = math.cos(b)*q0, math.sin(b)*q0+d*d*r*rr.uniform(.35, 1.0); p.addPath(yaprak(x+dx, y+dy, b+d*rr.uniform(-1, 1), r*R*.78*g*(1-.55*d), r*R*.085*(1-.4*d)))
        p.setFillType(skia.PathFillType.kWinding); kagit(c, p, cc, 7*g, a)
def kirpinti(c, t, T0, n, x0, y0, vx=-520, vy=-160, tohum=0, col=(AK, KREM, SEFT), sure=1.8, yay_=(500, 260), s=1.):
    """Esintiyle savrulan kâğıt kırpıntıları (sağ alttan sol üste)."""
    r = np.random.default_rng(tohum+70)
    for i in range(n):
        g = r.uniform(0, .5); u = (t-T0-g)/sure; f, k, a0 = r.uniform(0, 6.3), r.uniform(.6, 1.4), r.uniform(0, 6.3); dx, dy, w = r.normal(0, yay_[0]), r.normal(0, yay_[1]), r.uniform(9, 22)*s
        if not 0 < u < 1: continue
        x = x0+dx+vx*k*u*sure; y = y0+dy+vy*k*u*sure+40*math.sin(u*7+f); q = math.sin(u*14*k+f); c.save(); c.translate(x, y); c.rotate(D2(a0+u*5*k)); c.scale(1, .25+.75*abs(q)); kagit(c, yol([(-w, -w*.5), (w*.7, -w*.8), (w, w*.5), (-w*.6, w*.7)], True), kar(col[i % len(col)], (120, 130, 150), .25*(q < 0)), 6+10*abs(q), min(1, u*8, (1-u)*5)); c.restore()
def balina(c, x, y, s, t, col=rgb('2f6f84'), yon=1, a=1.):
    """Ağır ağır geçen büyük kâğıt balina."""
    k = 14*math.sin(t*1.1); c.save(); c.translate(x, y+10*math.sin(t*.7)); c.scale(s*yon, s); c.rotate(2.5*math.sin(t*.7))
    kagit(c, egri([(-330, 6, 's'), (-420, -40-k), (-520, -92-2*k, 's'), (-470, -30-k), (-452, 8-k), (-500, 70-2*k, 's'), (-400, 40-k)], True), kar(col, MUR, .08), 9, a)
    p = egri([(-350, 10, 's'), (-220, -70), (-40, -128), (170, -120), (300, -50), (318, 30), (262, 92), (90, 128), (-90, 104), (-240, 50)], True); kagit(c, p, col, 12, a); c.save(); c.clipPath(p, True); kagit(c, egri([(330, 40, 's'), (200, 58), (60, 72), (-120, 78), (-260, 50, 's'), (-100, 180), (330, 180)], True), rgb('b9d6cf'), 3, a); [c.drawPath(egri([(320, 58+15*i), (180, 74+13*i), (20, 88+10*i)], False), kalem(rgb('7fa8a8'), 2.6, .8*a)) for i in range(5)]; c.restore()
    c.drawCircle(226, 12, 8.5, duz(MUR, a)); c.drawCircle(229, 9, 2.8, duz(AK, a)); c.drawPath(egri([(208, -2), (226, -10), (244, -2)], False), kalem(kar(col, MUR, .5), 3, a)); kagit(c, egri([(110, 84, 's'), (70, 150+k), (0, 196+1.6*k, 's'), (16, 130+k), (50, 78)], True), kar(col, MUR, .10), 9, a); c.restore()
def deniz_anasi(c, x, y, s, t, col=SEFT, a=1.):
    u = .5+.5*math.sin(t*2.4); c.save(); c.translate(x, y-10*u); c.scale(s*(1+.10*u), s*(1-.08*u)); r = skia.Path()
    for i in range(6): q = -48+19*i; yy = np.linspace(0, 1, 14); r.addPath(serit(np.stack([q+13*np.sin(yy*6-t*2.2+i)*yy, 4+yy*(120+18*(i % 3))], 1), 8*(1-.6*yy)))
    r.setFillType(skia.PathFillType.kWinding); kagit(c, r, kar(col, AK, .3), 4, a); kagit(c, egri([(-70, 6, 's'), (-66, -34), (-36, -66), (0, -74), (36, -66), (66, -34), (70, 6, 's'), (47, -5), (24, 7, 's'), (0, -5), (-24, 7, 's'), (-47, -5)], True), col, 7, a); [c.drawPath(yaprak(q, -14, -math.pi/2, 34, 5), duz(kar(col, MERK, .25), .6*a)) for q in (-34, 0, 34)]; c.restore()
# ---- kurdele (ses), makas, kesik
def kurdele(c, P, w=26., faz=0., tur=3., h=7., col=(MERCAN, MERK), uc=True, a=1.):
    """Dönen şerit: P orta çizgi; enine dönüşü tur kez. Ön yüz col[0], arka yüz col[1]."""
    P = np.asarray(P, float); n = len(P)
    if n < 4: return
    s = np.linspace(0, 1, n); g = np.cos(faz+s*tur*math.pi); W_ = w*(.30+.70*np.abs(g))
    if uc: W_ = W_*np.minimum(1, (1-s)*n/7.+.02)
    i = 0
    while i < n-2:
        j = i+1
        while j < n-1 and (g[j] > 0) == (g[i] > 0): j += 1
        q = P[max(0, i-1):j+1]; kagit(c, serit(q, W_[max(0, i-1):j+1]), col[0] if g[min(i+1, n-1)] > 0 else col[1], h, a, kenar=.8); i = j
def makas(c, x, y, a, s=1., ac=.3, h=10., col=rgb('c9cfd6'), sap=rgb('2b2536')):
    """Pimi (x,y), uçları a yönünde; ac: kolların açısı (rad)."""
    c.save(); c.translate(x, y); c.rotate(D2(a)); c.scale(s, s)
    for z in (1, -1):
        c.save(); c.rotate(D2(z*ac*.5)); p = egri([(-16, -9*z, 's'), (30, -13*z), (150, -7*z), (214, 1*z, 's'), (140, 5*z), (0, 8*z), (-16, 6*z, 's')], True); kagit(c, p, col if z < 0 else kar(col, (90, 100, 116), .28), h); c.drawPath(yol([(6, 3*z), (196, 1.5*z)]), kalem((255, 255, 255), 1.6, .6))
        k = egri([(-10, 2*z, 's'), (-54, 10*z), (-86, 16*z), (-128, 12*z), (-150, 38*z), (-122, 66*z), (-80, 60*z), (-66, 38*z), (-40, 22*z), (-10, 12*z, 's')], True); k.addPath(skia.Path().addOval(skia.Rect.MakeLTRB(-134, min(22*z, 55*z), -84, max(22*z, 55*z)))); k.setFillType(skia.PathFillType.kEvenOdd); kagit(c, k, sap, h); c.restore()
    c.drawCircle(0, 0, 7, duz(rgb('f2d58a'))); c.drawCircle(-1.5, -2, 2.4, duz((255, 255, 255), .8)); c.restore()
def kesik(c, x, y, L, a=0., ac=1., en=.17, alt=MERCAN):
    """Kâğıtta ince, dişli yırtık: altından mercan kat görünür."""
    if ac <= .02: return
    c.save(); c.translate(x, y); c.rotate(D2(a)); r = L*en*ac*.62; q = L*.5*min(1, ac*1.6); n = 11; Z_ = [(-q+2*q*i/n, math.sin(math.pi*i/n)**.6*r*(.95+.42*math.sin(i*2.4+L))) for i in range(1, n)]; p = yol([(-q, 0)]+[(u_, -v_) for u_, v_ in Z_]+[(q, 0)]+[(u_+q/n, v_*(1.+.35*math.sin(i*2.9+L))) for i, (u_, v_) in enumerate(Z_[::-1])], True); c.drawPath(p, boya(alt)); c.save(); c.clipPath(p, True); u = skia.Path(p); u.offset(0, r*.62); g = skia.Path(); g.addRect(skia.Rect.MakeLTRB(-L, -4*r, L, 4*r)); g.addPath(u); g.setFillType(skia.PathFillType.kEvenOdd); c.drawPath(g, skia.Paint(AntiAlias=True, Color=skia.Color(50, 6, 12, 150), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, max(.6, r*.22)))); c.restore()
    c.drawPath(p, kalem((255, 252, 240), 1.3, .55)); c.restore()

