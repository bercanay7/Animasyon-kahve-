"""E: ilk gece, elin gölgesi. F: kapıdaki baba."""
from sahne import *; import s_ab
E1, E2, E3, E4, E5, E6, E7, E8, ES = [Z[f'E0{i}'][0] for i in range(1, 9)]+[AN['Eson']]; EV = AN['evet']; GO = sz('E01', 'Gece'); KA5 = sz('E05', 'kaldırdı'); SA5 = sz('E05', 'sabah'); GERI = sz('E08', 'sonra'); FARK = Z['A01'][0]-E4
def _kapak(t):
    """uykusuz göz: ağır ağır iner, sonuna varmadan açılır"""
    u = 0.
    for a, d, m in ((GO+.5, 2.1, .80), (GO+2.5, 2.0, .90), (E2-.9, 1.2, .55)):
        if a < t < a+d: u = max(u, m*math.sin(math.pi*(t-a)/d)**1.4)
    return u
def E(t):
    g = sabah(t, SA5-.1, 1.4); k = kam(t, [(E1-1, dict(pitch=-3.5, f=.98, dz=-20, yaw=-3)), (GO-.3, dict(f=1.02)), (GO+1.0, dict(pitch=31, f=.96, yaw=2)), (E2-.4, dict(pitch=29.5, yaw=-1)), (E2+.7, dict(pitch=-6, yaw=-15, f=1.12, dz=0)), (E3-.1, dict(f=1.18, yaw=-16)), (E3+.8, dict(pitch=-6, yaw=-1, f=1.22, dz=6)), (EV+1.4, dict(f=1.38)), (E4+.6, dict(pitch=4.5, yaw=-4, f=.94, dz=-70)), (E5-.1, dict(f=.98)), (E5+.9, dict(pitch=14.2, yaw=1, f=.83, dz=-124)), (KA5+.4, dict(pitch=14.6)), (SA5-.5, dict(pitch=7.5, yaw=2, f=.92, dz=-100)), (SA5+.6, dict(pitch=6.5)), (E6-.5, dict(pitch=-5, yaw=-13, f=1.1, dz=0)), (E7-.1, dict(yaw=-14, f=1.16)), (E7+.7, dict(pitch=-6, yaw=-1, f=1.24, dz=6)), (E8-.3, dict(f=1.44, dz=12)), (E8+.8, dict(pitch=-13, f=1.12, dz=0)), (ES+.4, dict(pitch=-12, f=1.2))])
    k0 = onay(t, EV, 2, 7.)
    if k0: d = kam(t, [(EV, dict(pitch=-6+k0, yaw=-1, f=kar(1.22, 1.38, ss((t-E3-.8)/(EV+.6-E3))), dz=6))]); k = d
    T = Tuval(); res = ben = None; mas = E4-.6 < t < SA5+1.5
    kr_ = ss((t-E2+.5)/.9); one = ss((t-E6+.3)/.6)*(1-ss((t-E7-.4)/.8)); kardes(T, k, t, Y=DY-95*(1-kr_)+4*one, Z_=DZ_-26*one, gul=.55*one+.12*kr_, kas=.7*ss((t-E2)/.4)*(1-ss((t-E3)/.6))+.5*one, bak=(.5*kr_*(1-one), 0), isik=1.05, kirp=max(1-kr_, kirpma(t, 1.9, 4.3)))
    if not mas: ben = bosta(k, t, 1-g)
    else:
        if t < E5+.35:
            p = s_ab.ilk_masal(min(t+FARK, s_ab.CIN-.45)); u = (t-E4+.9)/1.9; a = 1-ss((t-E5+.1)/.4); res = dusur(k, p)*ss((u-.62)/.5)*a; ben = topla(k, 'A', p, u, t); ben = None if ben is None else ben*a
        if t > E5-.1:
            p = Perde(); c = 1-.86*ss((t-KA5-.55)/.9); cin(p, 40, t, ss((t-E5+.1)/.8), ss((t-KA5+.25)/.7), 1., (0, -.9), al=c)
            h = ss((t-KA5-.55)/.9)
            if h > 0: el(Isikla(p, h), 40, 150, 2.5, rot=.05*math.sin(t*2.2), poz='acik', isik=1., yen=SEH_R['kaf'], t=t) if False else _golge(p, t, h)
            res = un(dusur(k, p), g)
    ku = ss((t-E4+.5)/.8); in_ = ss((t-SA5-.7)/1.3); gu = .15*ss((t-E3)/1.)+.55*ss((t-sz('E07', 'asıl'))/1.)*(1-.4*ss((t-E8)/1.)); x, y, s = kadin(T, k, t, kirp=0. if E3 < t < EV+1.5 else kirpma(t), gul=gu, kas=.35*ss((t-E3-.4)/.5)*(1-ss((t-E4)/.8)))
    if ku*(1-in_) > .01:
        if t < E5+.3: el(T, x-330*s, y+kar(640, -10, ku)*s, 1.2*s, rot=-.34+.07*math.sin(t*2.1), ayna=-1, poz='acik', yen=SEH_R['kaf'], isik=1.35)
        else: el(T, x+335*s, y+(kar(600, -30, ss((t-E5-.1)/.6))+640*in_)*s, 1.25*s, rot=.10+_sal(t), poz='acik', yen=SEH_R['kaf'], isik=1.4)
    c_ = ss((t-E8-.2)/1.6)*(1-ss((t-GERI+.1)/.6)); eller(T, t, y=26-190*ss((t-E8)/.9)*(1-ss((t-ES+.8)/.8)), cik=96*c_, bas=.4*ss((t-GERI+.3)/.3)*(1-ss((t-GERI-1.)/.5)), it=34*c_)
    return goz_kapagi(kare_(k, T, t, res, ben, .9 if not mas else .75, g*.95), _kapak(t))
def _sal(t): return .10*math.sin(t*2.2)
def _golge(p, t, al):
    """cinin yerinde aynı küçük elin duvara düşen büyük ışığı: parmaklar cinin saçıdır"""
    with p.yer(40, 330, 2.35, -_sal(t)), p.kat(.92*al):
        p.dol(egri([(-30, -128), (-22, -60), (22, -60), (30, -128)], True, .2), ((0, -128), (0, -60), TUR, AMB)); p.dol(egri([(-23, -66), (-30, -20), (-26, 14), (24, 16), (30, -16), (22, -66)], True), ((0, -60), (0, 20), AMB, SARI))
        for i, (a, h) in enumerate(((-.30, 62), (-.10, 72), (.08, 68), (.27, 52))): x = -20+i*13.4; q = uzuv([(x, 4), (x+math.sin(a)*h*.5, 10+h*.5), (x+math.sin(a)*h, 12+h)], [15, 13, 9]); p.dol(q, ((0, 0), (0, 80), SARI, AK)); p.cz([(x-4, 14+h*.42), (x+5+math.sin(a)*h*.4, 13+h*.42)], 1., KOY, al=.5)
        p.dol(uzuv([(22, -30), (42, -8), (54, 14)], [20, 15, 10]), ((20, -30), (54, 14), SARI, AK)); p.cz([(-26, -40), (0, -46), (25, -40)], 1.4, KOY, al=.6); p.cz([(-24, -8), (-4, -14), (18, 2)], 1.2, KOY, al=.5); p.cz([(-20, -2), (0, -2), (22, 8)], 1., KOY, al=.4)
# ------------------------------------------------------------------ F
F1, F2, FS = Z['F01'][0], Z['F02'][0], AN['Fson']; KEF = sz('F01', 'Kolunun'); DEM = sz('F02', 'demedi')
def F(t):
    """sabah ışığında kapı aralığı; vezir, kolunun altında katlı bez"""
    b = anahtar(t, [(F1-1.2, dict(z=.98, x=960, y=560)), (KEF-.3, dict(z=1.04)), (KEF+1.3, dict(z=1.62, x=930, y=560)), (F2-.6, dict(z=1.68)), (F2+.5, dict(z=1.40, x=950, y=500)), (FS+.4, dict(z=1.52))]); z = b['z']; X, Y = 960+(960-b['x'])*z+5*math.sin(t*.5), 540+(560-b['y'])*z+4*math.sin(t*.7)
    s, c = _yuzey(); p = skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 900)], [skia.Color(150, 160, 206), skia.Color(255, 206, 170)])); c.drawPaint(p); im = _dizi(s)*1.0
    T = Tuval()
    with T.yer(X, Y, z):                                                  # avlu duvarı, uzakta kemerler
        T.dol(egri([(-900, 60), (900, 40), (900, 460), (-900, 460)], True, .05), R('b99a8c'), .0, .62); T.cz([(-900, 62), (0, 52), (900, 42)], 12, R('8f6f66'), .9, .9, 0., .5); T.dol(egri([(-900, 330), (900, 330), (900, 700), (-900, 700)], True, .05), R('c7a892'), .0, .66)
    with Boya(T, X+155*z, Y+330*z, 1.9*z, 0., .42).ac() as q: agac(q, 0, 0, 1., t*.5)
    with Boya(T, X-190*z, Y+330*z, 1.45*z, 0., .40).ac() as q: agac(q, 0, 0, 1., t*.5+2)
    # vezir: ışığa karşı, koyu ama gözü ve bezi seçilir
    kay = ss((t-DEM-.25)/.35); kal = ss((t-DEM-.95)/.5); kd = 1+34*kay*(1-.72*kal)+1.5*math.sin(t*1.4); eg = kar(-.24, .02, ss((t-DEM-1.1)/1.2))
    with Boya(T, X, Y+420*z, 3.15*z, .16, .40).ac() as q: adam(q, 0, 0, 1., 1, t, 0, 0, rk={**VEZ, 'kaf': (R('6a1c20'), R('8a2a24'))}, baslik='kavuk', sakal='uzun', kefen=kd, bas_eg=eg, goz=kar(.35, 1., ss((t-DEM-1.1)/.8)), kol1=[(16, 118), (31, 92), (kar(20, 4, kay*(1-.3*kal)), kar(70, 60, kay))], kol2=[(-16, 118), (-38, 96), (kar(-30, -24, kay), 82)])
    with T.yer(X, Y, z):
        ic = egri([(-250, 430), (-250, -170), (-232, -290), (-150, -390), (0, -450), (150, -390), (232, -290), (250, -170), (250, 430)], False, .5); ic.close(); d = skia.Path(); d.addRect(skia.Rect(-2200, -1500, 2200, 430)); q = skia.Op(d, ic, skia.PathOp.kDifference_PathOp); T.dol(q, R('6a6058'), .1, ((-250, 0), (250, 0), .20, .24) if False else .22, .1); T.dol(egri([(-2200, 428), (2200, 428), (2200, 1300), (-2200, 1300)], True, .02), R('4a2c40'), .08, .26); T.dol(egri([(-250, 430), (250, 430), (470, 900), (-470, 900)], True, .03), R('8a6a70'), .1, .75, al=.75)
        K = [(-250, 430), (-250, -170), (-232, -290), (-150, -390), (0, -450), (150, -390), (232, -290), (250, -170), (250, 430)]; T.cz(K, 34, R('1f4a66'), .95, .95, .1, .5); T.cz([(x*1.07, y*1.045+(20 if y > 0 else 0)) for x, y in K], 7, ALT, .9, .9, .1, .6); T.cz([(x*.94, y*.965) for x, y in K], 5, ALT, .9, .9, .1, .8)
        for a in (-1, 1):                                                 # açık kapı kanatları
            q = egri([(a*262, 440), (a*262, 120), (a*262, -170), (a*286, -286), (a*366, -384), (a*522, -436), (a*522, 60), (a*520, 520)], True, .16); T.dol(q, R('5a3424'), .1, .34); T.cz([(a*280, 420), (a*280, -166), (a*302, -276), (a*376, -366), (a*504, -418), (a*506, -200), (a*505, 490)], 5, ALT, .9, .9, .1, .4); [T.dol(egri([(a*392, y0-46), (a*432, y0+2), (a*392, y0+50), (a*352, y0+2)], True, .02), R('7a4a2c'), .1, .42) for y0 in (-180, -20, 140, 300)]
    eller(T, t, y=20, isik=.9); im = uzerine(im, T, .3, .95, .6, t); im = im+yay_buyuk(np.maximum(0, im-.35), 40)*.30; return bitir(im, t)
