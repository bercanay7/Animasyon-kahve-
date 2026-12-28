"""D04-D06: kamaranın penceresi, fırtına, batış, gece. Pencere büyür; içindeki heykel renklenip güler. Dalga bütün kareyi örter, inince fırtınadır."""
from dunya import *; from dunya import _d, FEN; from saat import Z, kel; import s_d, s_c
a_ = lambda i: Z[i][0]
def T_pen(): return a_('D04')-1.15
def T_ort(): return a_('D05')-.55                                                          # dalganın örtmeye başladığı an
SX, SY = 1230, 500
def pencere_ici(c, t, x, y, R, ac):
    """Yuvarlak pencerenin ardı: sıcak oda, süsler, konuklar ve prens."""
    ta = kel('D04', 'Gözünü')-.35; can = sm(t, ta, ta+.9); g = sm(t, ta+.6, ta+1.3); c.save(); p = skia.Path().addCircle(x, y, R); c.clipPath(p, True); zemin(c, rgb('f2b65a'), ('r', x, y-60, R*1.25, rgb('c9713f')))
    for j in range(3): P = [(x-R*1.1+2.2*R*i/8., y-R*.62-46*j+math.sin(math.pi*i/8.)*70) for i in range(9)]; c.drawPath(egri(P, False), kalem(KAHVE, 2.2)); [fener(c, a, b+16, 15, FEN[(i+j) % 5], 1.) for i, (a, b) in enumerate(P[1:-1])]
    kagit(c, _d(x-R*1.2, y+R*.62, x+R*1.2, y+R*2), rgb('8a4a30'), 10)                          # masa
    for i, (dx, col, sg) in enumerate(((-300, rgb('7c6aa5'), 1), (300, rgb('4f8f86'), -1))): insan(c, x+dx, y+600+8*math.sin(t*3+i*2), 1.32, sg, t+i, ust=kar(col, rgb('c9713f'), .35), alt=KREM, sacr=((96, 58, 40), (70, 40, 30)), gul=.8, agiz=.3+.3*math.sin(t*6+i*2), basa=-.08*math.sin(t*3+i), kb=(70, 40-20*math.sin(t*3+i)), kirpik=0, sactur=('kisa', 'uzun')[i], **({} if i == 0 else dict(sac_=dict(L=150, n=8))))
    bx, by = x+6, y+660; gx = 6*math.sin(t*2.6)*g; dik = dict(ka=(-20, 150), kb=(24, 150), ay=((-20, 0), (20, 0)), basa=-.05); S = 1.62; (can < 1 and insan(c, bx, by, S, 1, 0, ton=rgb('e6ece8'), **dik))
    if can > 0:                                                                             # renk ayaktan başa yürür
        c.save(); e = y+R-(2*R+60)*can; q = skia.Path(); q.addRect(skia.Rect.MakeLTRB(x-R, e, x+R, y+2*R)); c.clipPath(q, True); insan(c, bx+gx, by, S, 1, t*g, **PRENS, ka=(-20-26*g, 150-10*g), kb=(24+56*g, 150-150*g+10*math.sin(t*2.6)*g), ay=((-20, 0), (20, 0)), basa=-.05-.16*g*(.6+.4*math.sin(t*5.2)), gul=g, agiz=.55*g*(.6+.4*math.sin(t*10.4))); c.restore()
        if can < 1: c.drawLine(x-R, e, x+R, e, kalem(KREM, 5, .7*math.sin(math.pi*can)))
        if g > .02: X, Y = bx+gx+S*(4+24+56*g+8), by+S*(-383+150-150*g+10*math.sin(t*2.6)*g)-26; kagit(c, egri([(X-18, Y-34, 's'), (X+18, Y-34, 's'), (X+13, Y-2), (X+3, Y+8, 's'), (X+4, Y+34, 's'), (X-4, Y+34, 's'), (X-3, Y+8, 's'), (X-13, Y-2)], True, 1.), ALTIN, 5, g)
    c.restore(); h = skia.Path().addCircle(x, y, R*1.02); golge_ic(c, x, y, R)
def golge_ic(c, x, y, R): c.drawCircle(x, y, R, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x-R*.10, y-R*.14), R*1.16, [renk((30, 12, 10), 0), renk((30, 12, 10), 0), renk((30, 12, 10), .55)], [0, .72, 1])))
def pencere(c, t):
    T0 = T_pen(); q = sm(t, T0, T0+1.9); z = 23.**q; wx, wy = 1270-4.7, 800-21.5+7*math.sin(t*1.2); q2 = q; X = wx+(SX-wx)*q2; Y = wy+(SY-wy)*q2; R = 13.5*1.18*z
    if q < 1: c.save(); kam(c, wx-(X-W/2)/z, wy-(Y-H/2)/z, z); s_d.yuzey(c, t, 1); c.restore()
    ka = sm(q, .45, .80)
    if q >= 1 or ka > 0:
        kd = sm(q, .80, .985)                                                              # yakından bakınca kaplama tahtaları seçilir
        if kd > 0:
            (kd < 1 and c.saveLayerAlpha(None, int(255*kd))); G = rgb('5a3122'); zemin(c, G, ('r', X, Y, 1300, rgb('3a1f1c')))
            for i in range(-1, 4): yy = Y-520+290*i; c.drawPath(yol([(-20, yy), (W+20, yy+16)]), kalem(rgb('2f1814'), 5)); [c.drawCircle(90+230*k+70*(i % 2), yy+30, 5, duz(rgb('2f1814'))) for k in range(9)]
            kagit(c, ekle(skia.Path().addCircle(X, Y, R*1.40), skia.Path().addCircle(X, Y, R)), ALTIN, 14); [c.drawCircle(X+R*1.2*math.cos(b), Y+R*1.2*math.sin(b), 13, duz(rgb('b9822e'))) for b in np.linspace(0, 2*np.pi, 12, endpoint=False)]; (kd < 1 and c.restore())
        c.save(); (ka < 1 and c.saveLayerAlpha(None, int(255*ka))); pencere_ici(c, t, X, Y, R, ka); (ka < 1 and c.restore()); c.restore()
    u = yay(ln(t, T0+1.0, T0+2.3))                                                         # kız, dışarıdan bakar
    if u > 0: parla(c, 760, 560, 620, ALTIN, .16*u); y = 700+620*(1-u)+8*math.sin(t*1.4); goz = 1.12 if (t % 3.7) < 3.58 else 0; denizkizi(c, 420-160*(1-u), y, 2.15, 1, t, a0=1.5, kiv=(0, .05, .1), basa=-.12, ka=(120, -10), kb=(112, 40), sac_=dict(L=225, n=12, a0=2.5), gul=.35+.5*sm(t, kel('D04', 'Gözünü'), kel('D04', 'Gözünü')+1), bak=.4, kas=.6, goz=goz); dalga_kati(c, 985+300*(1-u), 14, 420, t*1.1, rgb('142850'), 26, 10)
# ---- fırtına
def _yirt(n=17, tohum=5): r = np.random.default_rng(tohum); y = np.linspace(-640, 130, n); return [(-34+22*(i % 2)+r.uniform(-16, 16)+.05*yy, yy) for i, yy in enumerate(y)]
YIR = _yirt()
def firtina(c, t):
    """Fenerler söner, direk kırılır, gemi kâğıt gibi yırtılır."""
    a, b = Z['D05']; td = kel('D05', 'Direk')-.05; tp = kel('D05', 'gemi parçalandı')-.15; f = sm(t, a-.3, a+1.2); zemin(c, rgb('232a4c'), (0, 0, 0, 900, rgb('454d70')))
    si = max(0, 1-abs(t-td-.05)/.13)+.6*max(0, 1-abs(t-td-.42)/.10); [bulut(c, -160+330*i+46*(t-a), 90+76*(i % 3), 1.7-.12*(i % 3), kar(rgb('2a3052'), rgb('1a1f3a'), (i % 3)/2), 16, i+31) for i in range(7)]
    if si > 0: zg = [(1240, 60), (1180, 210), (1238, 222), (1150, 400), (1214, 408), (1120, 600)]; c.drawPath(yol(zg), kalem(KREM, 13, si)); c.drawPath(yol(zg), kalem((255, 255, 255), 6, si)); parla(c, 1180, 300, 900, KOPUK, .28*si)
    sal = 7*math.sin(t*1.9); gy = 700+34*math.sin(t*1.9+1); dalga_kati(c, 720, 62, 560, t*2.1, rgb('2f5c7c'), 18, 9)
    u = sm(t, td, td+1.0); v = ln(t, tp, tp+2.6); w = v*v*(3-2*v); yan = 1-ln(t, a+.1, td+.2)
    def ciz_gemi(): gemi(c, 0, 0, 1.24, t, 0, .9*max(0, yan), 74, max(0, yan), .22, yel=1., pencere=True)
    def parca(yon):
        c.save(); c.translate(960+yon*(30+330*w), gy+640*w**1.6); c.rotate(sal*(1-w)+yon*46*w); K = [(x*1.24, y*1.24) for x, y in YIR]; kn = [(-1500*yon*-1, 900), (-1500*yon*-1, -1100)]; pr = yol(K+[(1500*yon, K[-1][1]+800), (1500*yon, -1400), (K[0][0], -1400)], True); c.save(); c.clipPath(pr, True)
        if u > 0: c.save(); c.clipPath(DIREK, skia.ClipOp.kDifference, True); ciz_gemi(); c.restore()
        else: ciz_gemi()
        c.restore(); (v > 0 and c.drawPath(yol([k for k in K if -300 < k[1] < 96]), kalem(AK, 9, min(1, v*8)))); c.restore()
    if v > 0: parca(-1); parca(1)
    else:
        c.save(); c.translate(960, gy); c.rotate(sal)
        if u > 0: c.save(); c.clipPath(DIREK, skia.ClipOp.kDifference, True); ciz_gemi(); c.restore()
        else: ciz_gemi()
        c.restore()
    if u > 0 and v < 1: q = ln(t, td, td+1.6); c.save(); c.translate(960+8-120*w, gy+900*ln(t, tp-.2, tp+1.9)**1.7); c.rotate(sal*(1-w)); c.translate(0, -330); c.rotate(-86*q**2.0); c.translate(-90*q, 330); c.clipPath(DIREK, True); ciz_gemi(); c.restore()
    if u > 0: kirpinti(c, t, td, 26, 960, 420, 260, 120, 4, (KAHVE, KREM, AK), 1.7, (190, 160), 1.1)
    if v > 0: kirpinti(c, t, tp, 40, 960, 560, 120, 200, 9, (KREM, KAHVE, AK, ALTIN), 2.2, (320, 220), 1.4)
    r = np.random.default_rng(6); [c.drawPath(yol([(x_, y_), (x_-22, y_+64)]), kalem(KOPUK, 3.2, .42*f)) for x_, y_ in ((((r.random()*2300-420*t*r.uniform(.9, 1.1)) % 2200)-100, ((r.random()*1300+1500*t*r.uniform(.9, 1.1)) % 1250)-100) for _ in range(70))]
    dalga_kati(c, 842, 76, 620, -t*2.3+1, rgb('27506f'), 26, 11); dalga_kati(c, 985, 88, 700, t*2.0+2, rgb('193a58'), 32, 13)
DIREK = skia.Path(); DIREK.addRect(skia.Rect.MakeLTRB(-128, -900, 158, -330))
def ortu(c, t, T0, col=(rgb('27506f'), rgb('1f4564'), rgb('193a58')), sure=.62, bekle=.10):
    """Dalga yaprakları kareyi alttan örter, sonra iner. Örtülü mü döner."""
    for i, k in enumerate(col):
        u = sm(t, T0+.09*i, T0+.09*i+sure); v = sm(t, T0+sure+bekle+.18+.11*(2-i), T0+2*sure+bekle+.30+.11*(2-i)); y = H+170-(H+420)*u+(H+420)*v
        if 0 < u and v < 1: dalga_kati(c, y, 70*(1-abs(2*u-1)*.3), 640, t*2.2+i*2, k, 30, 13)
def T_acik(): return T_ort()+.62+.18+.05
def kare_d45(c, t): (pencere if t < T_acik() else firtina)(c, t); ortu(c, t, T_ort())
