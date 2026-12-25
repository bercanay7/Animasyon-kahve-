"""C: fare yok. Parçalar camdan düşer; yirmi sekiz pencere; kontun mürekkebi; zeminde kasaba."""
from ortak import *; from ortak import _yol
def _delik(v, q, kur=8): v.cam(q, 'FFFFFF', kur, 1, oyna=0)
SF, SP, SI = sz('C01', 'fare')+.05, sz('C01', 'Para')+.05, sz('C01', 'intikam')+.05
def C1(t):
    v = Vit(); kay = 14*(t-B['C']-3); v.koy(gokyuzu(33, 2300, 900, MOR, 1, 70), -kay*.4-100, 0); v.koy(yer_(6, 2600), -kay-90, 0); v.kur = 9
    for i in range(6): x = 70+i*372-kay; q = kemer(x-150, 760, 300, 664); v.cam(q, (ton(MOR, .8), VISNE)[i % 2], 11, i); bezekli(v, q, .42); inci(v, kemer(x-172, 762, 344, 696), 6)
    with v.yer(KX-kay, KY-10, .92): kiz(v)
    for i, (x, y, s) in enumerate(((430, 880, .92), (590, 960, 1.), (740, 872, .9))):
        c = COC[(i*3+2) % 10]
        with v.yer(x-kay, y, s): cocuk(v, t, *c[:3], etek=c[3], sacb='uzun' if c[3] else 'kase', kol=((.5, -.4), (-.6, .7), (.3, 1.1))[i], tohum=i+2)
    with v.yer(1560-kay, 1000, .80): v.kur = 10; kavalci(v, t)
    v.kur = 9
    def govde(): yetiskin(v, t, VISNE, KEHRI, '3A2414', 'bone', KOBALT, kas=-1.3, goz=(.5, 0), kol=(-.5, .5), genis=1.45, tohum=61)
    with v.yer(1010-kay, 930, .92):
        if t < SI: govde()
        else: yetiskin(v, t, baslik='bone', kol=(-.5, .5), genis=1.45, tohum=61, bos='FFFFFF')
    if t >= SI:
        dx, dy, dr = duser(t, SI, 5)
        with v.yer(1010-kay+dx, 930+dy-300, .92, dr):
            with v.yer(0, 326): govde()
    v.cam(kutu(1160-kay, 700, 230, 34), KEHRI, 9, 5); v.cam(kutu(1196-kay, 734, 34, 190), KAHVE, 9, 6); v.cam(kutu(1320-kay, 734, 34, 190), KAHVE, 9, 7)
    for i in range(7):                                                 # masada dizili altınlar
        x, y = (1200, 1258, 1316, 1360, 1229, 1287, 1258)[i]-kay, (668, 668, 668, 668, 618, 618, 568)[i]; ti = SP+i*.05
        if t >= ti: _delik(v, elips(x, y, 30), 7)
        dx, dy, dr = duser(t, ti, 20+i); 
        if y+dy < 1200: v.cam(elips(x+dx*.6, y+dy, 30*abs(math.cos(dr*3))+2, 30), SARI, 7, 9+i); v.cz(elips(x+dx*.6, y+dy, 16*abs(math.cos(dr*3))+1, 16), 3)
    for i in range(8):                                                 # fareler
        x, y = 660+i*150-(i % 2)*40-kay, 985-(i % 3)*44; ti = SF+i*.045
        if t >= ti:
            with v.yer(x, y, .95): _delik(v, egri(FARE_B[::2].tolist(), True, .4), 9)
        dx, dy, dr = duser(t, ti, 40+i)
        if y+dy < 1200:
            with v.yer(x+dx, y+dy, .95, dr): fare(v, t, ('8A8F98', 'A79A86', '6E7680')[i % 3], tohum=i, kos=.3)
    return dict(v=v, kay=kay, odak=[(960, 500, 700, .35), sagdan(t)], E=1.15)
YP = 382; T2 = Z['C02'][0]-.35
@bellek
def _sut_pen(i): v = Vit(YP, 1080); v.cam(kutu(-10, -10, YP+20, 1100), '15140F', 0, 1, oyna=0); return v.levha()
@bellek
def _penc(i):
    """dar pencere: i. on yıl"""
    v = Vit(YP, 1080); v.kur = 7; r = R_(i); v.cam(kutu(-10, -10, YP+20, 1100), '15140F', 0, 1, oyna=0); q = kemer(40, 1010, YP-80, 920); c = (KOBALT, KEHRI, ZUMRUT, GECE, YAKUT, TURKU, MOR)[i % 7]; v.cam(q, c, 10, 2)
    with v.icinde(q):
        mozaik(v, (30, 80, YP-30, 1020), 22, [c, ton(c, 1.18), ton(c, .84)], 50+i, 7, oyna=.12); bezekli(v, q, .42); tas(v, 800, 1020, 3, [ton(YOSUN, .8), ZUMRUT, 'A08A3C'], i, YP)
        if i % 4 == 1: ev(v, 120, 800, 150, 210, *EVLER[i % 8], tohum=i)
        elif i % 4 == 3: v.cz(egri([(190, 802), (186, 640), (196, 520)]), 22); [v.cam(elips(190+70*math.cos(a), 500+64*math.sin(a), 52, 46), (YOSUN, SARI, KIZIL, SUT)[(i//4) % 4], 7, k) for k, a in enumerate(np.linspace(0, 5.2, 6))]
        elif i % 4 == 2: v.cam(elips(YP/2, 420, 66), (SARI, AK)[(i//4) % 2], 8, 5)
        if i == 26:
            with v.yer(YP/2, 800, .92): kiz(v)
    v.kur = 7
    if i > 28:
        for j in range(i-27): 
            with v.yer(110+j*70, 772-(j % 2)*30, .62): fare(v, 0, ('8A8F98', 'A79A86')[j % 2], kos=0, tohum=j)
    v.C.drawPath(kemer(20, 1032, YP-40, 962), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=11, Color=R(SUT))); v.kursun(kemer(12, 1040, YP-24, 980), 7); return v.levha()
def C2(t):
    u = ara_(t, T2+.25, Z['C02'][1]-.05); s = ss(ss(u)*.5+u*.5); X0 = s*28*YP; v = Vit(); v.cam(kutu(-10, -10, 1940, 1100), '15140F', 0, 1, oyna=0); hz = 0.
    for i in range(-3, 31):
        x = 960-YP/2+i*YP-X0-10*max(0, t-Z['C02'][1])
        if -YP < x < 1920: v.koy(_penc(i) if i >= 0 else _sut_pen(i), x, 0)
    x = 960-YP/2+28*YP-X0-10*max(0, t-Z['C02'][1])
    if x < 1900:
        v.kur = 8
        with v.yer(x+YP*.5+kar(130, 40, ss(ara_(t, Z['C02'][1]-.7, Z['C02'][1]+.2))), 780, .9): 
            with v.icinde(kutu(-YP, -300, YP+YP*.5, 400)): fare(v, t, tohum=3, kos=1-ara_(t, Z['C02'][1], Z['C02'][1]+.3))
    d = 28*YP*(ss(ss(min(1, u+.004))*.5+min(1, u+.004)*.5)-ss(ss(max(0, u-.004))*.5+max(0, u-.004)*.5))/.008/(Z['C02'][1]-.05-T2-.25)/30*.42; n = int(d*OLC)|1
    yil = 1284+int(min(280, max(0, X0/YP*10))); v2 = Vit(); q = egri([(664, 60), (960, 44), (1256, 60), (1276, 150), (1256, 240), (960, 256), (664, 240), (644, 150)], True, .35); v2.cam(q, AK, 13, 5, oyna=.04, doku=PARDOKU); inci(v2, egri([(690, 80), (960, 66), (1230, 80), (1246, 150), (1230, 220), (960, 234), (690, 220), (674, 150)], True, .35), 5.5); yazi(v2, str(yil), 960, 205, 158, R('8E1420' if yil < 1560 else '24140C')); al = (np.asarray(v2.sc.toarray(colorType=skia.kBGRA_8888_ColorType))[..., 3:].astype(f32)/255); L2 = isik(v2, t, 1.3, dal=.2)
    def son(im): im = cv2.blur(im, (n, 1)) if n > 2 else im; return (im*(1-al)+L2*al).astype(np.uint8)
    return dict(v=v, kenar_=False, odak=[(960, 480, 600, .3), sagdan(t)], son=son)
T3 = Z['C03'][0]-.4
SATIR = ('durch alle gasen der Stat', 'mit eim pfeifle gangen,', 'da haben sich alle', 'ratzen')
def C3(t):
    v = Vit(); kay = 12*(t-T3-2.4); u = t-Z['C03'][0]; v.koy(gokyuzu(41, 2200, 1120, YAKUT, 1, 60), -kay*.4-100, -10); v.kur = 10
    v.cam(egri([(60-kay, 1120), (40-kay, 150), (700-kay, 118), (1500-kay, 140), (1530-kay, 1120)], True, .2), 'F0DDB0', 13, 3, oyna=.05, doku=PARDOKU)
    mozaik_ = kutu(96-kay, 330, 236, 560); v.cam(mozaik_, KOBALT, 10, 6); bezekli(v, mozaik_, .4); inci(v, kutu(110-kay, 344, 208, 532), 6)
    with v.yer(KX+18-kay, KY-10, .92): kiz(v)
    yaz = [(.0, .8), (.8, 1.6), (1.6, 2.3), (2.4, 3.2)]; uc = None
    for i, s in enumerate(SATIR):
        w = _yol(s, 98, 'fr')[1]; a, b = yaz[i]; k = ara_(u, a, b); x0, y = 390-kay, 330+i*170
        if k <= 0: continue
        if k < 1: uc = (x0+w*k, y-20)
        v.C.save(); v.C.clipRect(skia.Rect(x0-20, y-150, x0+w*k+4, y+70)); yazi(v, s, x0, y, 98, R('24140C'), 'fr', orta=False); v.C.restore()
    n = [sz('C03', 'fareleriyle')-.55+i*.11 for i in range(14)]
    for i, a in enumerate(n):
        if t > a: q = t-a; x = 640-kay+q*(620+i*14); y = 850+(i % 3)*52-30*abs(math.sin(q*3+i)); v.kur = 8; m = min(1, q/.35)
        else: continue
        with v.yer(x, y, .9*m+.05): fare(v, t, karis('1A120C', ('8A8F98', 'A79A86', '6E7680')[i % 3], ara_(x, 1300, 1560)), tohum=i)
    if uc is None: q = yumusak(u, 3.2, 3.9); uc = (kar(640, 1080, q)-kay, kar(820, 560, q))
    ux, uy = uc[0], uc[1]+12*math.sin(t*22); v.kur = 11       # tüy ve el
    with v.yer(ux, uy, 1.25):
        P_ = [(0, 0), (70, -120), (150, -300), (300, -520)]; v.cam(uzuv(P_, [5, 12, 96, 20], 14), AK, 9, 5); v.cz(egri(P_), 5); [v.cz(egri([ara(P_, .45+j*.06), ara(P_, .45+j*.06)+np.array([44, 16])]), 3.4, a=150) for j in range(8)]
        v.cam(uzuv([(1500, 900), (820, 520), (420, 220), (176, 40)], [330, 260, 170, 96], 12), KOBALT, None, 6); [v.cz(egri([(420+j*170, 160+j*92), (440+j*170, 250+j*100), (400+j*170, 330+j*96)]), 8, .2, .4, a=170) for j in range(5)]; v.cam(uzuv([(210, 70), (168, 34)], [124, 112], 3), AK, 9, 7); v.cam(egri([(176, 66), (96, 20), (62, -40), (76, -96), (120, -110), (176, -84), (216, -10)], True), TEN, None, 8, oyna=.05); v.cam(uzuv([(150, -78), (84, -104), (44, -66)], [40, 38, 26], 6), TEN, 9, 9, oyna=.05); v.cam(uzuv([(120, 14), (66, -14), (42, -48)], [40, 36, 26], 6), TEN, 9, 10, oyna=.05); v.cz(egri([(110, -60), (150, -48), (176, -20)]), 4)
    return dict(v=v, kay=kay, odak=[(1000, 520, 600, .35), sagdan(t)], E=1.12)
# ---- taş zemine düşen ışık
@bellek
def _zeminT(tohum=3):
    r = np.random.default_rng(tohum); a = cv2.GaussianBlur(r.standard_normal((PH, PW)).astype(f32), (0, 0), 1.6*OLC); b = cv2.GaussianBlur(r.standard_normal((PH, PW)).astype(f32), (0, 0), 26*OLC); y = .62+.07*a/a.std()+.09*b/b.std(); y = np.clip(y, .2, 1); m = np.zeros((PH, PW), f32); H0, VY = 0, np.array([960, -900])
    ys = [0, 120, 262, 430, 628, 860, 1130]
    for i, y0 in enumerate(ys):
        cv2.line(m, (0, round(y0*OLC)), (PW, round(y0*OLC)), 1., max(1, round((3+i)*OLC)), cv2.LINE_AA)
        if i < 6:
            for j in range(-9, 11):
                x = 960+(j+(.5 if i % 2 else 0))*300; f = lambda yy: VY[0]+(x-VY[0])*(yy-VY[1])/(1080-VY[1]); cv2.line(m, (round(f(y0)*OLC), round(y0*OLC)), (round(f(ys[i+1])*OLC), round(ys[i+1]*OLC)), 1., max(1, round((3+i)*OLC)), cv2.LINE_AA)
    return (y*(1-.72*cv2.GaussianBlur(m, (0, 0), .8*OLC)))[..., None]*np.array([.86, .93, 1.], f32)
def yere(v, t, yum=5., guc=1.9, ort=.045, tohum=3, sis=None):
    """v'nin renkleri taş zemine düşen ışık olur"""
    C, K = v.diz(); L = _LUT_[C[..., :3]]; L = cv2.GaussianBlur(L, (0, 0), yum*OLC); g = cv2.resize(cv2.GaussianBlur(cv2.resize(L, (PW//8, PH//8), interpolation=cv2.INTER_AREA), (0, 0), 7*OLC), (PW, PH)); X, Y = izgara(); d = 1+.10*_bul(t); L = L*buyut(d.astype(f32))[..., None]
    O = _zeminT(tohum)*(L*guc+g*.30+ort*np.array([1.3, 1., .8], f32)); O = (O*(2.51*O+.03))/(O*(2.43*O+.59)+.14); im = (np.clip(O, 0, 1)**(1/2.2)*255+.5).astype(np.uint8); return im
import vitray as _vt; _LUT_ = _vt._LUT; _bul = _vt._bulut
T4 = Z['C04'][0]-.55
def C4(t):
    """fare biçimli ışıklar kayıp birleşir: yukarıdan görünen kasaba"""
    v = Vit(); u = t-T4; m = yumusak(t, T4+.7, Z['C04'][1]-.9); kay = 10*u; r = R_(4); n = 26
    with v.yer(960, 560, 1., 0):
        for i in range(n):
            a = i*2.399; ro = 60+math.sqrt(i/n)*330; hx, hy = ro*1.5*math.cos(a), ro*.82*math.sin(a); fx, fy = r.uniform(-820, 820), r.uniform(-420, 420); c = (YAKUT, SARI, ZUMRUT, GOK, MOR, KEHRI)[i % 6]
            K_ = np.array([[-60, 34], [-60, -10], [-2, -46], [56, -10], [56, 34]], float); Q = np.repeat(K_, 13, 0)[:64]; Q = tasan(cok(K_), 144); g = min(1, u*2-i*.02); 
            with v.yer(kar(fx, hx, m), kar(fy, hy, m), max(.01, g), r.uniform(-.5, .5)*(1-m)): v.cam(bicim(FARE_B*.8, Q, m), c, 5, i)
        su = yumusak(t, T4+1.6, Z['C04'][1]-.3); q = elips(0, 0, 660, 380)
        if su > 0: p_, _ = parca(q, 0, su); v.C.drawPath(p_, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=26, Color=R(AK, 230))); v.cam(egri([(-960, -330+40), (-800, -200), (-760, 60), (-860, 300), (-820, 560), (-900, 560), (-960, 300), (-880, 60), (-920, -160), (-1100, -300)], True), GOK, 0, 5) if su > .3 else None
    with v.yer(KX, KY-30, .92): kiz(v, kur=5)
    im = yere(v, t); return dict(im=im)
def parca(q, u0, u1): m = skia.PathMeasure(q, False); d = skia.Path(); L = m.getLength(); m.getSegment(L*u0, L*u1, d, True); return d, None
