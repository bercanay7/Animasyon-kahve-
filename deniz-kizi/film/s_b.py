"""Masa: lamba, pencere, renkli yaprak destesi, katlı beyaz kâğıt. A02-A03 kancası, ad, B ve masaya dönüşler."""
from kara import *; from kara import _d, _pen; from saat import Z, kel; from s_c import ABLA; from s_f import konus
from s_i import gok_j; import s_a, s_h, s_j, s_d
a_ = lambda i: Z[i][0]; b_ = lambda i: Z[i][1]
# ---- homografi: destenin üst yaprağı <-> bütün kare
QM = [(655, 742), (1285, 742), (1425, 1000), (515, 1000)]; QT = [(0, 0), (W, 0), (W, H), (0, H)]
def _H(A, B):
    M = []; v = []
    for (x, y), (u, w) in zip(A, B): M += [[x, y, 1, 0, 0, 0, -u*x, -u*y], [0, 0, 0, x, y, 1, -w*x, -w*y]]; v += [u, w]
    h = np.linalg.solve(np.array(M, float), np.array(v, float)); return np.append(h, 1.).reshape(3, 3)
def _mat(M): M = M/abs(M).max()*(1 if (M@np.array([970, 880, 1.]))[2] > 0 else -1); return skia.Matrix.MakeAll(*[float(q) for q in M.ravel()])
def zum(u):
    """u=0: masa görünür; u=1: üst yaprak bütün kareyi kaplar."""
    q = u*u*(3-2*u); return [((a+(c-a)*q), (b+(d-b)*q)) for (a, b), (c, d) in zip(QM, QT)]
DUV, AHS = rgb('43304a'), rgb('7d4f38')
def pencere(c, x, y, w, h, t, es=0., gece_=1.):
    kagit(c, _d(x-w/2-26, y-26, x+w/2+26, y+h+22, 10), rgb('6d4a3c'), 12); p = _d(x-w/2, y, x+w/2, y+h, 4); kagit(c, p, rgb('1a2450'), 0, isik=(0, y, 0, y+h, rgb('3a4a86'))); c.save(); c.clipPath(p, True); yildizlar(c, t, 30, 4, y+h, .9); parla(c, x+w*.24, y+h*.24, 90, rgb('f4ecc8'), .5); c.drawCircle(x+w*.24, y+h*.24, 24, duz(rgb('f8f0d2'))); c.restore(); golge(c, p, 0); kagit(c, _d(x-w/2-40, y+h+14, x+w/2+40, y+h+40, 6), rgb('8d6246'), 8); kagit(c, _d(x-w/2-90, y-58, x+w/2+90, y-44, 6), rgb('a4693a'), 7)
    for z in (-1, 1):                                                                      # perde: es ile kıpırdar
        n = 5; X0 = x+z*(w/2+70); s = np.linspace(0, 1, 14); K = []
        for i in range(n+1): xk = X0-z*i*31; K.append([(xk-z*es*(150 if z > 0 else 34)*q**1.7*(.25+.75*i/n)+es*9*math.sin(q*6+t*4+i), y-50+(h+118-60*es*q*(z > 0))*q) for q in s])
        for i in range(n): kagit(c, yol(K[i]+K[i+1][::-1], True), kar(rgb('e9d3b8'), rgb('b98f86'), .55*(i % 2)), 7 if i else 9)
def lamba(c, x, y, t, k=1.):
    f = 1+.025*math.sin(t*8)+.015*math.sin(t*13); parla(c, x, y-150, 900, rgb('ffc46a'), .40*k*f); parla(c, x, y-150, 330, rgb('ffe3a0'), .55*k*f); kagit(c, egri([(x-70, y, 's'), (x-54, y-26), (x-14, y-40), (x-12, y-134, 's'), (x+12, y-134, 's'), (x+14, y-40), (x+54, y-26), (x+70, y, 's')], True), rgb('a87a34'), 9); kagit(c, damla(x, y-150, 20+1.5*math.sin(t*9)), rgb('ffd071'), 1); kagit(c, yol([(x-104, y-128), (x-58, y-262), (x+58, y-262), (x+104, y-128)], True), rgb('f2c777'), 9, isik=('r', x, y-150, 150, rgb('fff2c4'))); kagit(c, _d(x-108, y-136, x+108, y-124, 5), rgb('b0413a') if False else rgb('a87a34'), 4)
def quad(c, Q, col, h, k=1): kagit(c, yol(Q, True), col, h)
DES = [rgb('7a6a9a'), DENIZ, rgb('d9a441'), PETROL, TURK, rgb('b98399'), rgb('27305a'), SIG]
def _uy(M, x, y): q = M@np.array([x, y, 1.]); return float(q[0]/q[2]), float(q[1]/q[2])
def _resim(c, f, ad=None):
    """f(c)'yi kare ölçüsünde resme çizer; ad verilirse bir kez."""
    S = max(.1, c.getTotalMatrix().getScaleX()) if not isinstance(c, float) else c; k = (ad, round(S, 3))
    if ad and k in _R: return _R[k], S
    y = skia.Surface.MakeRasterN32Premul(int(W*S), int(H*S)); q = y.getCanvas(); q.clear(0); q.scale(S, S); f(q); im = y.makeImageSnapshot()
    if ad: _R[k] = im
    return im, S
_R = {}
def _bas(c, im, S, M, orta=(970, 880)): c.save(); c.concat(_mat(M) if orta[0] == 970 else skia.Matrix.MakeAll(*[float(q) for q in (M*(1 if (M@np.array([*orta, 1.]))[2] > 0 else -1)/abs(M).max()).ravel()])); c.scale(1/S, 1/S); c.drawImage(im, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); c.restore()
def deste(c, t, us=None, kose=0., us_col=PETROL, M=None, S=1., us_ad=None):
    """Renkli yapraklar; kose: üst yaprağın kalkan köşesi (0..1). us(c): üst yaprağın resmi (kare ölçüsünde)."""
    M = np.eye(3) if M is None else M; Q = lambda P: [_uy(M, *q) for q in P]
    for i, col in enumerate(DES): dx, dy = 5*math.sin(i*2.7), 20-3.0*i; quad(c, Q([(x+dx+(6 if j in (1, 2) else -6)*math.cos(i), y+dy) for j, (x, y) in enumerate(QM)]), col, 5)
    quad(c, Q(QM), us_col, 6)
    if us: im, S_ = _resim(float(S), us, us_ad); _bas(c, im, S_, M@_H(QT, QM), (960, 540))
    if kose > .01:                                                                          # sağ alt köşe kendiliğinden kalkar
        (x1, y1), (x2, y2), (x3, y3) = QM[1], QM[2], QM[3]; k = kose; A = (x2-(x2-x1)*.62*k, y2-(y2-y1)*.62*k); B = (x2-(x2-x3)*.42*k, y2); T = (x2-250*k, y2-150*k-70*math.sin(math.pi*min(1, k))); quad(c, Q([A, (x2, y2), B]), DES[-1], 0); p = skia.Path(); p.moveTo(*_uy(M, *A)); p.quadTo(*_uy(M, (A[0]+T[0])/2+46*k, (A[1]+T[1])/2-6), *_uy(M, *T)); p.quadTo(*_uy(M, (B[0]+T[0])/2+20*k, (B[1]+T[1])/2+16*k), *_uy(M, *B)); p.close(); kagit(c, p, rgb('f0e7d4'), 16)
def kose_uc(k): x2, y2 = QM[2]; return x2-250*k, y2-150*k-70*math.sin(math.pi*min(1, k))
def katli(c, x, y, s=1., a=-.1, h=9):
    c.save(); c.translate(x, y); c.rotate(D2(a)); c.scale(s, s*.62); [kagit(c, _d(-84+4*i, -110+5*i, 84+4*i, 110+5*i, 3), kar(AK, (190, 176, 160), .12*(3-i)), 5) for i in range(4)]; c.drawPath(yol([(-68, -90), (-68, 122)]), kalem(rgb('cdbfa6'), 3)); c.restore()
def _oda(c, t, es=0., makas_=1., katli_=1., on=None, arka=None, kay=0., titre=0.):
    kagit(c, _d(-900, -700, W+900, 700), DUV, 0, isik=('r', 1530, 430, 1100, rgb('8d5a5a'))); [c.drawPath(yaprak(x, y, math.pi/2, 46, 11), duz(rgb('5a4160'), .55)) for i, x in enumerate(range(-60, 2000, 110)) for y in range(30+55*(i % 2), 640, 120)]; pencere(c, 560, 90, 380, 460, t, es); (arka() if arka else None)
    kagit(c, yol([(-900, 664), (W+900, 664), (W+900, H+500), (-900, H+500)], True), AHS, 16, isik=('r', 1530, 760, 1000, rgb('b9784c'))); [c.drawPath(egri([(-60, 720+58*i+8*math.sin(i)), (500, 712+60*i), (1300, 724+60*i), (W+60, 716+60*i)], False), kalem(rgb('5f3a2a'), 2.4, .55)) for i in range(7)]; lamba(c, 1590, 800, t, 1-.35*titre*abs(math.sin(t*23)))
    if katli_: katli(c, 330, 880)
    if makas_: makas(c, 1660+500*kay, 960, -2.5, .62, .34, 8)
def oda_b(c, t, u=0., us=None, kose=0., es=0., makas_=1., katli_=1., on=None, deste_=True, arka=None, kay=0., titre=0., us_ad=None):
    """Masanın bütünü; u ile üst yaprağa inilir."""
    S = max(.1, abs(c.getTotalMatrix().getScaleX())); S = min(S, 2.)
    if u >= .999: return us(c) if us else zemin(c, PETROL)
    M = _H(QM, zum(u)) if u > 0 else None; f = lambda q: _oda(q, t, es, makas_, katli_, None, arka, kay, titre)
    if u > 0: zemin(c, kar(AHS, rgb('b9784c'), .4)); im, S_ = _resim(float(S), f); _bas(c, im, S_, M)
    else: f(c)
    if deste_: c.save(); c.translate(0, 460*kay); deste(c, t, us, kose, PETROL, M, S, us_ad); c.restore()
    if on: on()
# ---- büyük eller (yüz yok), kollukları koyu
CEK = rgb('2b2536')
def el_b(c, x, y, a, s=1., yon=1, tut=0., kolL=520, h=14, cek=CEK):
    """Büyük el: bilekten (x,y), parmaklar a yönünde. tut: parmakların kapanması."""
    c.save(); c.translate(x, y); c.rotate(D2(a)); c.scale(s, s*yon); kagit(c, yol([(-kolL, -78), (-60, -58), (-60, 58), (-kolL, 78)], True), cek, h); kagit(c, _d(-92, -62, -40, 62, 8), AK, 6)
    for j in (3, 2, 1, 0): L = (112, 132, 128, 104)[j]*(1-.45*tut); yy = -42+27*j; c.save(); c.translate(66, yy); c.rotate((-7+5*j)*(1-tut)+34*tut); kagit(c, _d(-16, -13, L, 14, 13), kar(AK, (180, 150, 130), .05*j), 6); c.restore()
    kagit(c, egri([(-52, -44, 's'), (20, -58), (84, -50), (92, 0), (82, 50), (20, 56), (-52, 44, 's')], True), AK, 7); c.save(); c.translate(6, 46); c.rotate(26+20*tut); kagit(c, _d(-12, -15, 104, 16, 15), AK, 8); c.restore(); c.restore()
def bebekler(c, x, y, s, n, ac, t, uf=0., tip=0, h=8, col=AK, orta=0.):
    """El ele kâğıt bebekler; ac: katın açılması, uf: üflenince eğilme. (x,y) ortadaki bebeğin ayağı. tip 1: havanın kızları."""
    for i in range(n):
        k = i-(n-1)/2.; X = x+k*118*s*ac; e = uf; c.save(); c.translate(X, y-abs(k)*3*s); c.scale(s*max(.03, ac*(.94+.06*math.cos(i*math.pi)) if ac < 1 else 1), s); c.skew(-1.9*(.13+.05*math.sin(t*5.5-i*.35))*e, 0); kv = -1 if i % 2 else 1
        p = egri([(-9, -196), (9, -196), (13, -178), (59, -158), (59, -146, 's'), (15, -150), (12, -112), (44, -30, 's'), (30, -20), (22, -30), (12, -18), (0, -29), (-12, -18), (-22, -30), (-30, -20), (-44, -30, 's'), (-12, -112), (-15, -150), (-59, -146, 's'), (-59, -158), (-13, -178)], True, .9)
        if tip == 1: p = egri([(-9, -196), (9, -196), (13, -178), (59, -160), (59, -148, 's'), (15, -150), (11, -112), (34, -60), (18, -34), (40, 2, 's'), (8, -20), (-6, 6, 's'), (-14, -26), (-38, -4, 's'), (-30, -60), (-11, -112), (-15, -150), (-59, -148, 's'), (-59, -160), (-13, -178)], True, .9)
        for z in (-1, 1): p.addPath(yaprak(z*14, -96, math.pi/2+.18*z*-1, 46, 9))
        p.setFillType(skia.PathFillType.kEvenOdd); kagit(c, p, col, h); 
        if tip == 0: [kagit(c, _d(z*9-4, -28, z*9+4, 0, 3), col, h*.6) for z in (-1, 1)]
        kagit(c, skia.Path().addCircle(0, -216, 23), col, h); (kagit(c, egri([(0, -240, 's'), (-22, -236), (-34, -206), (-66, -190+8*math.sin(t*2+i), 's'), (-36, -184), (-22, -196), (-16, -214)], True), col, h*.6) if tip == 1 else kagit(c, skia.Path().addCircle(0, -243, 9), col, h*.6)); [c.drawCircle(z*7, -217, 2.2, duz(rgb('5a4a52'))) for z in (-1, 1)]; g_ = skia.Path(); g_.moveTo(-6, -207); g_.quadTo(0, -201, 6, -207); c.drawPath(g_, kalem(rgb('8a5a58'), 1.9)); ([kagit(c, yaprak(11*math.cos(b_), -193+9*math.sin(b_), b_, 21*orta, 7*orta), MERCAN, 3) for b_ in [math.pi/2+(j-3)*.40 for j in range(7)]] if orta > .03 and i == n//2 else None); c.restore()
# ---- A02: kanca, bıçak
def t_bic(): return kel('A02', 'Düğün')-.2
def t_ya(): return kel('A02', 'Güneş')-.15
def T_a3(): return a_('A03')-1.0
def T_ad(): return b_('A03')+.75
def T_b(): return a_('B01')-1.5
def kare_a2(c, t):
    """Aynı gece: güneş düğün gemisinin arkasında batar; sudan bir bıçak uzanır."""
    a, b = Z['A02']; tb = t_bic(); ty = t_ya(); v = sm(t, a-.7, a+3.6); zemin(c, GECE, ('r', 1240, 560, 1150, kar(rgb('43305f'), rgb('3a3568'), v))); yildizlar(c, t, 46, 4, 520, .9); gunes(c, 1240, 640+150*v, 400*(1-.12*v), t); bulut(c, 270+t*7, 300, 1.05, rgb('2a2f5c'), 9, 1); bulut(c, 1720+t*5, 190, .8, rgb('2a2f5c'), 9, 2)
    gs = sm(t, a-.2, a+1.7); ek = sm(t, tb-.3, tb+1.1); z = 1+.10*sm(t, ty-.3, ty+1.); c.save(); kam(c, 960+80*sm(t, a-.5, a+1.7), 540, z); gemi(c, 1240, 742+560*(1-gs)+5*math.sin(t*1.2), .92, t, 1.2*math.sin(t), 1., 18, sm(t, a+1.0, a+2.4), .15); dalga_kati(c, 722, 17, 330, t*1.1, s_a.G1, 20)
    tu_ = s_a.t_ucar(); tc_ = s_a.t_cift(); ug = sm(t, tu_+.3, tu_+1.3)
    if t < tu_+1.6: v_ = max(0., t-tu_); g_ = v_*v_; c.save(); c.translate(1240-760*g_-120*v_, 742-560*g_-60*v_); c.rotate(-46*g_+5*math.sin(v_*16)*min(1, v_*3)); s_a.cift(c, 0, 0, 1.12*(1-.25*min(1, g_)), t, ln(t, tc_, tc_+.75)); c.restore(); kirpinti(c, t, tc_+.25, 26, 1240, 420, 40, 130, 5, (GUL, AK, LIM, SIG), 2.4, (210, 110), .75)
    y = 580+9*math.sin(t*1.5); bl = 0. if (t % 3.1) > 2.98 else 1.; px = 600-90*ek; kiz_on(c, px, y, 1.72, t, kolA=(-100, 128+6*math.sin(t*1.4)), kolB=(100-10*ek, 128-6*math.sin(t*1.4)-70*ek), sacL=215, basa=.04*ek+.04*(1-ug), bak=(max(1-ug, .6*gs+.4*ek), -.1+.4*ek-.15*(1-ug)), goz=bl*(1+.1*ek), gul=.07-.4*ek, kas=.2+.7*ek)
    dalga_kati(c, 836, 24, 390, -t*.95, s_a.G2, 24, 10); (kirpinti(c, t, tu_, 34, 1500, 800, -640, -260, 3) if t < tu_+2.4 else None)
    if ek > 0:                                                                             # saçı kesik iki el, ortada bıçak
        for i, (X, z_) in ((1, (1640, -1)), (3, (1440, -1))): c.save(); c.translate(X, 890+300*(1-ek)+6*math.sin(t*1.4+i)); c.scale(-1.24, 1.24); s_j.kisa(c, 0, 0, 1., t, i, ka=(52, 90), kb=(90 if i == 3 else 60, 30 if i == 3 else 90), basa=-.08, gul=-.35, kas=.9); c.restore()
        o = sm(t, ty+.1, ty+.7); yn = lambda c: _yuzler(c, t, o); (s_j.bicak(c, 1215, 812+330*(1-ek)+6*math.sin(t*1.6), math.pi+.30, 1.5, 0, 20, None) if t <= ty else None); parla(c, 900, 700+200*(1-ek), 200, rgb('ffffff'), .16*ek)
    dalga_kati(c, 958, 27, 450, t*.8+1, s_a.G3, 28, 10); c.restore()
    if t > ty:                                                                              # ağızda: ya o, ya sen
        u = yay(ln(t, ty, ty+.8)); c.drawRect(skia.Rect.MakeWH(W, H), duz(rgb('0d1230'), .55*min(1, u))); u = sm(t, ty, ty+.75); s_j.bicak(c, 1255+(560-1255)*u, 846+(668-846)*u-120*math.sin(math.pi*u), math.pi+.30+(math.pi-.36)*u+.012*math.sin(t*2)*u, 1.65+(4.0-1.65)*u, 0, 30, lambda c: _yuzler(c, t))
def _yuzler(c, t, o=1.):
    tp = kel('A02', 'ya prens')-.05; tk = kel('A02', 'ya kendisi')-.05
    for (x, t0, kim, yon) in ((70, tp, 0, 1), (218, tk, 1, -1)):
        q = sm(t, t0, t0+.35)
        if q <= 0: continue
        c.save(); c.saveLayerAlpha(None, int(240*q)); c.drawRect(skia.Rect.MakeLTRB(*((-5, -40, 146, 40) if kim == 0 else (146, -40, 330, 40))), duz(rgb('31537a') if kim == 0 else MERCAN, .45)); c.save(); c.translate(x, -11); c.scale(yon*.31, .31)
        if kim == 0: boyun(c, -6, 16, -14, 46, 2, w=24, omz=36); kagit(c, egri([(-92, 72, 's'), (-14, 48), (52, 68, 's'), (80, 160, 's'), (-120, 160, 's')], True), rgb('27508a'), 2); bas_yan(c, 0, 0, 0, 1., 1, h=2, onsac=False, sacr=((38, 34, 44), (22, 20, 28)), kirpik=0, yanak=.3, gul=0); s_h.erkek_sac(c, ((38, 34, 44), (22, 20, 28)), 'kisa')
        else: sac(c, -24, -8, 2.6, 190, 9, t, 34, 24, col=(ALTIN, BAL), h=2); boyun(c, -6, 14, -14, 46, 2, w=22, omz=34); kagit(c, egri([(-84, 72, 's'), (-14, 50), (44, 68, 's'), (70, 160, 's'), (-110, 160, 's')], True), MERK, 2); bas_yan(c, 0, 0, 0, 1., 1, h=2, gul=-.2, kas=.5)
        c.restore(); c.restore(); c.restore()
def kare_a3(c, t):
    """Aynı iki yüz, aynı yerde: gece dalgada, sonra gündüz sarayda."""
    T3 = T_a3(); a, b = Z['A03']; tg = kel('A03', 'sonra')-.55; ts = kel('A03', 'ama')-.1; ta = kel('A03', 'Anlar')-.2; g = sm(t, tg, tg+1.0); z = 1.04-.04*sm(t, T3, b)
    c.save(); kam(c, 960, 540, z); zemin(c, kar(rgb('1a2147'), rgb('9fd6d4'), g), (0, 0, 0, 800, kar(rgb('3a4a86'), rgb('fdf0cf'), g))); (yildizlar(c, t, 80, 8, 640, 1-g) if g < 1 else None); (bulut(c, 420+5*(t-T3), 170, 1.1, rgb('fdf3df'), 9, 2, g), bulut(c, 1330+5*(t-T3), 130, .9, rgb('fdf3df'), 9, 5, g)) if g > 0 else None
    A = 2.2-1.2*g; K = [kar(p, q, g) for p, q in ((rgb('2b4a86'), rgb('6db9b8')), (rgb('1f3a70'), rgb('4aa0a4')), (rgb('152a56'), rgb('2f8089')))]; dalga_kati(c, 640, 11*A, 380, t*.9, K[0], 14, 9); dalga_kati(c, 740, 14*A, 450, -t*.9, K[1], 18, 9)
    ag = sm(t, ts, ts+.4)*(1-sm(t, ta-.5, ta-.15)); c.save(); c.translate(0, (18*math.sin(t*1.3)-10)*(1-g)); s_h.ikiyuz(c, t, g, agiz=.65*ag, gul=.05-.4*sm(t, ta-.2, ta+.4), kas=.55+.3*ag, pg=.1+.35*g, pb=.05*g); c.restore()
    if g < 1: q = 1-g; kagit(c, serit(np.array([(700, 1010), (980, 900-30*0), (1210, 770)]), np.array([88, 78, 60])), AK, 12, q); kagit(c, egri([(1190, 780), (1230, 728), (1290, 712), (1330, 730), (1300, 752), (1340, 770), (1310, 790), (1330, 812), (1260, 828), (1200, 820)], True), AK, 12, q)
    dalga_kati(c, 985, 15*A, 520, t+1, K[2], 28, 10); c.restore()
def kare_ad(c, t):
    """Ad: açılan yaprakların ortasında; altta kırmızı bahçe."""
    T0 = T_ad(); zemin(c, rgb('1f6a72'), ('r', 960, 430, 900, rgb('6fbcb0'))); isinlar(c, 960, -80, t, 11, AK, .13, 1300, 1.9); balik_surusu(c, 1500-46*(t-T0), 330, 8, t, .75, -1, 3, SEFT, 150); balik_surusu(c, 300+40*(t-T0), 760, 7, t, .7, 1, 5, LIM, 140)
    for i, (rx, ry, col) in enumerate(((900, 500, rgb('2f8790')), (1010, 565, DENIZ), (1130, 640, PETROL))): cerceve(c, 960, 480, rx+12*math.sin(t*.8+i), ry, 5+i, col, 22, t)
    for i in range(20): u = yay(ln(t, T0+.7+.03*abs(i-9.5), T0+1.6+.03*abs(i-9.5))); (cicek(c, 40+97*i, 1040+16*math.sin(i*2.9), (72+10*math.sin(i*4))*u, i*2+.05*math.sin(t+i), h=12, ac=.8) if u > .02 else None)
    [yosun(c, x, 1120, 420, t, rgb('0f3a45'), i, en=54, tur=i % 2, h=14) for i, x in enumerate((60, 190, 1740, 1870))]; kabarciklar(c, t, 16, 6, 300, W-300, 110); s_d.ad(c, t, T0+.75)
# ---- B
def kare_b1(c, t):
    """Lamba ışığında iki el: 1837 kesilmiş kâğıt, sonra katlı kâğıtta makas."""
    T1 = T_b(); a, b = Z['B01']; tm = kel('B01', 'Masal')-.35; tk = kel('B01', 'kocaman')-.3; a2 = a_('B02'); q = sm(t, tm-.85, tm-.05); q2 = sm(t, tm-.25, tm+.6); tg_ = a2-1.05; cik = sm(t, tg_, tg_+.45); kes = t > tk-.2 and t < tg_
    def on():
        pass
    c.save(); kam(c, 1000, 640-20*sm(t, tm, b), 1.16+.10*sm(t, tm, b)); oda_b(c, t, 0, makas_=0, katli_=0, deste_=False)
    gel = sm(t, T1+.3, a+.3)
    if q < 1:                                                                              # rakamlar kâğıtta kesik
        c.save(); c.translate(900, 610+30*(1-gel)+760*q**1.5); c.rotate(-2+1.2*math.sin(t*1.1)+10*q); p = _d(-330, -190, 330, 190, 4); G = [s_d.harf(h, 205) for h in '1837']; w = sum(g[1] for g in G)+18*3; x = -w/2; n_ = kel('B01', '1837')-.2
        for i, (g, gw) in enumerate(G):
            if t > n_+.18*i: h_ = skia.Path(g); h_.offset(x, 74); p.addPath(h_)
            x += gw+18
        p.setFillType(skia.PathFillType.kEvenOdd); parla(c, 0, 0, 420, rgb('ffc46a'), .30); kagit(c, p, AK, 22); c.restore()
        x = -w/2
        for i, (g, gw) in enumerate(G):                                                     # düşen rakam parçası
            v = t-(n_+.18*i)
            if 0 < v < 1.4 and q <= 0: c.save(); c.translate(900+x+gw/2, 702+900*v*v); c.rotate(60*v*(-1)**i); c.translate(-gw/2, 0); kagit(c, g, AK, 14); c.restore()
            x += gw+18
        el_b(c, 1290+300*(1-gel)+500*q, 690+120*(1-gel)+300*q, 2.95, 1.15, -1, .25); el_b(c, 510-300*(1-gel)-500*q, 720+120*(1-gel)+300*q, .15, 1.15, 1, .25)
    if q2 > 0:
        X, Y = 860, 640+680*(1-q2); ks = ln(t, tk, tg_); dar = max(.03, math.cos(math.pi/2*ln(t, a2-.80, a2-.55))); mv = .16+.5*abs(math.sin((t-tk)*4.6)) if kes else .3; px, py = X+140-150*ks, Y-150+250*ks
        c.save(); c.translate(X, Y); c.scale(dar, 1); c.rotate(-3); [kagit(c, _d(-150+5*i, -190+5*i, 130+5*i, 190+5*i, 3), kar(AK, (190, 176, 160), .10*(3-i)), 6) for i in range(4)]; s = np.linspace(0, ks, 30); (c.drawPath(yol([(135-30*math.sin(v*9)-150*v, -150+250*v) for v in s]), kalem(rgb('8d7f8f'), 4)) if ks > 0 else None); c.restore()
        if t > tk-.2:
            for i in range(26):                                                            # kırpıntı yağar
                v = t-tk-.13*i
                if 0 < v < 1.5 and t-v < tg_: r = np.random.default_rng(i); x0 = X+140-150*ln(t-v, tk, tg_); parca2(c, x0+r.uniform(-50, 40)*v*2, Y-150+250*ln(t-v, tk, tg_)+620*v*v, r.uniform(9, 20), v*6+i, .4+.6*abs(math.sin(v*9+i)))
        el_b(c, X-330, Y+70, .06, 1.2, 1, .4); asg = 620*(1-q2); makas(c, px+190+1400*cik, py-70-520*cik+asg, 2.80+.05*math.sin(t*3), 1.5, mv, 22); el_b(c, px+470+1400*cik, py-150-520*cik+asg, 2.72, 1.2, -1, .8)
    c.restore()
def parca2(c, x, y, w, a, q): s_j.parca(c, x, y, w, a, q, 9)
def cocuk(c, x, y, s, t, uf=0., yon=-1, gul=None, kas=.4, basa=.10, bak=.4, goz=None, ruz=0., dil=0.):
    """Üfleyen küçük kız; sağdan eğilir."""
    c.save(); c.translate(x, y); c.scale(yon*s, s); boyun(c, -10, 16, -30, 60, 6, w=22, omz=34); kagit(c, egri([(-90, 92, 's'), (-30, 60), (26, 82, 's'), (44, 230), (64, 460, 's'), (-150, 460, 's'), (-128, 230)], True), rgb('6f8a68'), 9); [kagit(c, serit(np.array([(-34, 4), (-52, 40), (-46, 84), (-58-70*ruz, 118+4*math.sin(t*2)-60*ruz)]), np.array([26, 24, 20, 12])), rgb('8a4f2e'), 6)]; bas_yan(c, 0, 0, basa, 1., 1, sacr=((150, 92, 52), (120, 70, 40)), h=8, gul=.3-.3*uf if gul is None else gul, agiz=.34*uf+.3*dil, goz=1-.45*uf if goz is None else goz, kas=kas, yanak=.9, bak=bak); (kagit(c, _d(34, 22, 34+16*dil, 31, 4), rgb('d9737c'), 2) if dil > .1 else None); kagit(c, egri([(-52, 2), (-66, -16), (-58, 22), (-44, 30)], True), rgb('5b7f94'), 4); c.restore()
def kare_b2(c, t):
    a, b = Z['B02']; T2 = a-.55; ac = yay(ln(t, T2, T2+1.3)); tu = kel('B02', 'hafifçe')-.25; uf = sm(t, tu, tu+.35)*(1-sm(t, tu+1.0, a_('B03')-1.05)); gl = sm(t, a+.6, a+1.6); CX, CY, CZ = 1000, 640, 1.26
    c.save(); kam(c, 1000, 620+20*sm(t, T2, T2+1.6), 1.26-.02*sm(t, a, b)); oda_b(c, t, 0, makas_=0, katli_=0, deste_=False); bebekler(c, 880, 880, 1.25, 7, ac, t, .12+uf if t > T2+1.2 else .1, 0, 12)
    if gl > 0: cocuk(c, 1640+420*(1-gl)-20*uf, 760, 2.35, t, uf)
    if uf > .05: [c.drawPath(egri([(1490-240*v_-60, 800+26*k+10*math.sin(t*5+k)), (1490-240*v_-150, 806+30*k), (1490-240*v_-240, 798+36*k)], False), kalem(AK, 6*(1-v_)+.5, .7*uf*(1-v_))) for k in range(-1, 2) for v_ in [((t*1.5+k*.33) % 1.)]]
    e = 1-sm(t, T2, T2+.7); (el_b(c, 530-420*(1-e), 710+300*(1-e), .06+.14*(1-e), 1.2, 1, .4) if e > 0 else None); c.restore()
def t_kose1(): return b_('B03')-1.05
def T_c(): return b_('B04')+.25                                                            # ilk yaprak döner
def kare_b3(c, t):
    """Kimse yok. Köşe bir kez kalkıp iner; sonra yaprağa ineriz."""
    a, b = Z['B03']; T3 = a-1.0; git = sm(t, T3, T3+1.15); t1 = t_kose1(); k = .75*math.sin(math.pi*ln(t, t1, t1+1.3))**1.4 if t1 < t < t1+1.3 else 0.; u = ln(t, b+.75, a_('B04')+.35); kt = sm(t, T3, T3+.8)
    c.save(); (kam(c, 1000*(1-git)+960*git, 640*(1-git)+540*git, 1.24*(1-git)+git) if git < 1 else None); dk = sm(t, T3+.35, T3+1.35)
    oda_b(c, t, u, None, k, 0, 1, kt >= 1, None, dk > 0, kay=1-dk)
    if kt < 1: bebekler(c, 880-550*kt, 880+50*kt, 1.25-.62*kt, 7, 1-.985*kt, t, .12, 0, 12)
    if git < 1: cocuk(c, 1640+620*git, 760, 2.35, t, 0)
    c.restore()
def kare_b4(c, t): zemin(c, PETROL); 
def kare_ab(c, t):
    if t < a_('B02')-.55: kare_b1(c, t)
    elif t < a_('B03')-1.0: kare_b2(c, t)
    else: kare_b3(c, t)
