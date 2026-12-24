"""A kanca, B çekiç, C Freyja"""
from sahne import *
BOY = lambda: np.zeros((540, 960), f32)
def A1(t, a, b):
    I = [1.0, 1.75, 2.45, 3.15]; al = ss(sg(t, .0, .5)); n = sum(t >= q for q in I); kab = sum(-9*yay(t, q, 4, 7) for q in I); at = ss(sg(t, I[3]+.18, I[3]+.55)); L = [(-430, -40, 170), (-190, -20, 230), (60, 0, 260), (280, 0, 210)][:n]; oy = 850-225*al; X = GX-10
    def yem(T):
        if at < .02: okuz(T, X+34, oy+6*math.sin(t*7), .80, L, .02*math.sin(t*9)*al)
        else: iskelet(T, X-560*at, 640-260*math.sin(math.pi*at)+210*at, .56)
        if al > .3 and at < .02: [el(T, X+q*(235 if n < 2 else 160), oy+84, .95, -q) for q in (1, -1)]
    A_, o, tc = salon(t, tk=kab, yem=yem, elm=0 if at < .02 else 1, kas=.35, eg=(.05+.04*math.sin(t*2.1), .05*math.sin(t*1.6)+.10*sg(t, 1.2, 2.), -.16*sg(t, 1.6, 2.4)), yuz='sakin' if t < 2.5 else 'korku', kork=t > 2.5, kirp=float(abs(t-2.05) < .06), tacy=kab*.6, on=(lambda T: iskelet(T, X-560, 850, .56)) if at >= 1 else None)
    return kumasa(A_, 1, o, met_=[tac(tc)], zoom=(1.16+.06*sg(t, a, b), 1330, 470))
def A2(t, a, b):
    T0 = [a+.25+i*.36 for i in range(8)]; T0 = [q+.0 for q in T0]; kab = sum(-10*yay(t, q+.34, 5, 9) for q in T0); ag = max([math.sin(math.pi*sg(t, q+.08, q+.44)) for q in T0])
    def on(T):
        T.dolu([(-20, 880), (1940, 872), (1940, 1100), (-20, 1100)], KREM, KAH, 9); T.disli((0, 1062), (1920, 1062), CIV, 30, 40, 1); T.cizgi([(0, 1040), (1920, 1036)], KIR, 9)
        for i, q in enumerate(T0):
            sx, sy = (-160, 700) if i % 2 == 0 else (2080, 700); u = sg(t, q, q+.36); v = sg(t, q+.44, q+.86); d = 1 if i % 2 == 0 else -1
            if 0 < u < 1: somon(T, sx+(960-sx)*u, sy+(590-sy)*u-330*math.sin(math.pi*u*.9), 1.35-.35*u, (-.5+1.2*u)*d+(0 if d > 0 else math.pi))
            elif v > 0: xx = 230+i*208; somon(T, 960+(xx-960)*v, 600+(945-600+22*(i % 2))*v-250*math.sin(math.pi*v), .70, 6.28*v*d+.16*math.sin(i*2.), 2 if v > .97 else 1)
    A_, o, tc = yakin(.3+.2*math.sin(t*3), 0., 0., Y=520+kab, sc=.80, agiz=ag, kirp=float(abs(t-a-1.9) < .06), on=on); o[1][300:345, 400:560] *= (1-ag); return kumasa(A_, 2, o, met_=[tac(tc, kab*.5)], zoom=(1.03, 960, 540))
def A3(t, a, b):
    """damat duvağın ucunu tutup kaldırır; gövdesi kadrajın altında, tek kolu görünür"""
    u = ss(sg(t, a+.0, a+1.0)); k = S('A03', 'duvağı'); ac = .66*ss(sg(t, k+.15, S('A03', 'araladı', 1))); op = t > S('A03', 'onu'); M = don(300+150*u+(70*ss(sg(t, S('A03', 'onu'), b)) if op else 0), 930-20*u, 1.72, .03+.12*u, 960, 430); hx, hy = 742, 640+(30-ac*300)*.9+30; y = ss(sg(t, k-.35, k+.1)); H = (hx-160*(1-y), hy+700*(1-y))
    def on(T): kral(T.a, M, 'opucuk' if op else 'sirit'); G.uzuv(T, [(560, 1240), (690+20*y, 930), H], 128, KAH, 11, KREM); T.yer(H[0], H[1], 1.35, .5); G.pence(T, 0, 0, 1.); T.yer()
    A_, o, tc = yakin(.25, 0., ac, on=on, kirp=float(abs(t-a-.7) < .06), sal=8*math.sin(t*3)); return kumasa(A_, 2, o, met_=[tac(tc)], zoom=(1.03+.06*sg(t, a, b), 900, 620))
def ucus(t, t0, t1, a0=1.):
    """kral salonun öbür ucuna uçar; kumaş boyunca kayan uzun salon. dönüş: kareler için resim, örtü, taç yeri"""
    u = sg(t, t0, t1); q = 1-(1-u)**1.7; ox = 1920*(1-ss(sg(t, t0+.10, t1+.05))); X = 2880+(330-2880)*q; Y = 430-360*math.sin(math.pi*min(1, u*1.02)); w = t-t1; ot = 60*max(0, yay(t, t1, 2.2, 5)); vx = int(ox/2); A_ = UZUN[:, vx:vx+960].copy(); T = Tuval(); T.a = A_; sx = GX+1920-ox; o = None
    if sx < 2400: G.thor(T, sx, GY, GS, kas=1., kor=1.); [T.dolu([(sx+s*300, 610), (sx+s*395, 640), (sx+s*400, 770), (sx+s*255, 792), (sx+s*225, 726)], MAV, KAH, 9) for s in (1, -1)]
    m = UMASA[:, vx:vx+960]; s_ = np.hstack([SALON[:, ::-1], SALON])[:, vx:vx+960]; T.a[m] = s_[m]
    if sx < 2400: [el(T, sx+s*250, 756, .85, -s) for s in (1, -1)]; r, al = G.duvak(sx, GY, GS, .8); o = (r, al)
    tt = 5*math.sin(t*38)*(w > .15); M = don(X-ox+tt, Y-(-20)-ot, .66 if u >= 1 else 1-.34*u, -(math.pi*2)*q, 960, 430, -1 if u >= 1 else 1); mk = kral(T.a, M, 'korku')
    if o: o[1][mk] = 0
    return T.a, o, (sx+4, GY-154, 420), ox
def A4(t, a, b):
    t0 = S('A04', 'salonun')-.05; t1 = t0+1.15
    if t < t0:
        g = ss(sg(t, a+.12, a+.5)); A_, o, tc = yakin(.25+.75*g, g, .80); F = kumasa(A_, 2, o, met_=[tac(tc)], zoom=(1.55+.45*sg(t, a, t0)**2, 966, 545)); return F*(1+.06*g*math.sin(t*31))
    A_, o, tc, ox = ucus(t, t0, t1); F = kumasa(A_, 1, o, met_=[tac(tc) if tc[0] < 2300 else None], zoom=(1+.75*ss(sg(t, t1+.35, b-.1)), 300, 470) if t > t1+.35 else None); return np.roll(F, int(12*yay(t, t1, 7, 6)), 0) if t > t1 else F
def simsek(T, x, faz, r=ALT, en=22):
    p = [(x, -20)]; rn = np.random.default_rng(int(faz*7)+3); y = -20; s = 1
    while y < 1100: y += rn.uniform(110, 210); x += s*rn.uniform(60, 170); s = -s if rn.random() < .75 else s; p.append((x, y))
    T.cizgi(p, KREM, en); T.cizgi(p, r, en*.45); k = len(p)//2; T.cizgi([p[k], (p[k][0]+190, p[k][1]+110), (p[k][0]+240, p[k][1]+260)], KREM, en*.6)
def A5(t, a, b):
    k = S('A05', 'neden'); u = ss(sg(t, k-.1, S('A05', 'giydi', 1)-.15)); sc = .96*(.385/.96)**u; Y = 640+(1050-2060*.385-640)*u; fl = [S('A05', 'gök'), S('A05', 'gürültüsünün')+.35, S('A05', 'tanrısı')+.1]; gl = max([math.exp(-(t-q)*5) if t > q else 0. for q in fl])
    T = Tuval(CIV); baklava(T, R('2D4568'), 130, 22)
    for i, q in enumerate(fl):
        if 0 <= t-q < .5+.2*i: simsek(T, (420, 1500, 300)[i], i*3+1)
    dal = .5+.5*math.sin(t*2)
    if u > .02: X_, Y_, s_ = G.tam(T, 960, Y+2060*sc, sc, 'gelin', kas=1., kor=1., kirp=float(abs(t-b+.45) < .07), kol=(((-600, 640), (-400, 930)), ((600, 640), (400, 930))))
    else: G.thor(T, 960, Y, sc, kas=1., kor=1.)
    r, al = G.duvak(960, Y, sc, .8); return kumasa(T.a, 2 if u < .3 else 1, (r, al), met_=[tac(G.tacyer(960, Y, sc))], isik=1+.5*gl, zoom=(1.+.05*sg(t, a, k), 960, 560))
def A6(t, a, b):
    n = S('A06', 'katliamla')+.12; A_, o, tc = salon(t, kas=1., kor=1., ac=.8, yuz='sakin' if t < n else 'korku', kork=t > n, eg=(.05*math.sin(t*2) if t < n else -.12, .05*math.sin(t*1.4), 0), tk=0 if t < n else 8*yay(t, n, 4, 6)); u = sg(t, n+.35, n+2.0); coz = None
    T = Tuval(YOK); G.thor(T, GX, GY, GS, kas=1., kor=1.); m = ~bosmu(T.a); m |= o[1] > .3; [cv2.fillPoly(mm := m.astype(np.uint8), [np.array([(int((GX+s*300)/2), 305), (int((GX+s*395)/2), 320), (int((GX+s*430)/2), 420), (int((GX+s*190)/2), 420), (int((GX+s*190)/2), 300)])], 1) is None or m.__ior__(mm > 0) for s in (1, -1)]
    if u > 0: Yy, Xx = np.mgrid[0:540, 0:960].astype(f32); m = pusul(m, 30); d = np.sqrt((Xx-GX/2)**2+((Yy-400)*1.25)**2); g = cv2.GaussianBlur(np.random.default_rng(3).random((540, 960), f32), (0, 0), 14); g = (g-g.min())/(g.max()-g.min()); coz = np.clip((u*1500-d-g*260)/170, 0, 1).astype(f32); coz[m] = 0; coz[430:] = np.maximum(coz[430:], np.clip(u*3-1.2, 0, 1)); o[1][coz > .8] = 0
    c = sg(t, n-.16, n); F = kumasa(A_, 1, o, coz=coz, met_=[tac(tc)]); F = dalga(F, GX, 760, t, n)
    if c > 0: F = metal.koy(F, CEK, GX+7*yay(t, n, 9, 9), 1046-1000*(1-c*c), 390, golge=(10, 26, 22, .7*c), isik=1.)
    if t > n: F = F*(1+.7*math.exp(-(t-n)*9))
    z = 1.04+.16*ss(sg(t, a, b)); F = cv2.warpAffine(F.astype(f32), np.float32([[z, 0, 1300*(1-z)], [0, z, 480*(1-z)]]), (1920, 1080), borderMode=cv2.BORDER_REFLECT); return F

# ---------- B: çekiç ----------
GECE = R('1D2B40'); YATAK = lambda: levha('OK-17385', (.075, .052, .955, .108), 960, 200, 2, 1.0)
def B1(t, a, b):
    """yatakta uyanan Thor; yanında çekiç biçiminde boşluk"""
    uy = S('B01', 'uyandı'); ck = S('B01', 'çekiç'); yk = S('B01', 'yoktu'); T = Tuval(R('5A3324')); [T.cizgi([(0, y), (1920, y)], R('43251B'), 9) for y in range(60, 1080, 118)]
    ac = ss(sg(t, uy-.05, uy+.12)); ne = 6*math.sin(t*1.9); T.dolu([(330, 190), (1760, 176), (1786, 700), (310, 712)], KETEN, KAH, 10); [T.cizgi([(360, y), (1740, y-10)], R('C9BC9E'), 6) for y in (300, 430, 560)]
    G.thor(T, 760, 420+ne*.5-18*ac, .60, giysi='er', govde=False, kas=.9*ac, kirp=1.-ac if ac < .5 else kirpma(t), bak=1.*ss(sg(t, ck-.1, ck+.25)), baky=.2*ac, daginik=.45*ac)
    e = ss(sg(t, ck-.25, ck+.15)); vur = sum(abs(yay(t, ck+.2+i*.26, 2, 12)) for i in range(5)); hx = 1180+260*e+46*math.sin((t-ck)*7)*sg(t, ck, ck+.3)*(1-sg(t, yk, yk+.2)); hy = 560-34*vur
    if t > uy: G_ = T.yer(0, 0, 1.); G.uzuv(T, [(1080, 800), (1130+90*e, 700-20*e), (hx-10, hy+30)], 120, KIR2, 9, R('7A3A2C')); T.yer(hx, hy, .82, .2); G.pence(T, 0, 0, 1.2); T.yer()
    Y = levha('OK-17385', (.075, .052, .955, .108), 960, 220, 2, 1.0); T.a[330:] = 0; T.a[330:540] = Y[:210]; T.cizgi([(0, 664), (1920, 658)], KAH, 12); T.dolu([(0, 640), (1920, 632), (1920, 690), (0, 698)], KREM, KAH, 9); T.disli((0, 696), (1920, 688), KIR, 30, 44, 1)
    coz = cekicbos(BOY(), 1500, 420, .95, math.pi); return kumasa(T.a, 1, coz=coz, zoom=(1.02+.05*sg(t, a, b), 1000, 430), isik=.55+.45*ss(sg(t, a, uy+.3)))
def B2(t, a, b):
    """arama: saç sakal diken diken"""
    yk = S('B02', 'yoktu'); d = ss(sg(t, a, a+.9)); don_ = t > yk; T = Tuval(GECE); baklava(T, R('2A3D5A'), 130, 20); q = (t-a)*5.2; rn = lambda i: np.random.default_rng(i)
    esya = lambda T: None
    for i in range(9):                                                              # savrulan yastık, çizme, tas
        t0 = a+.5+i*.42; u = sg(t, t0, t0+1.0)
        if 0 < u < 1 and t0 < yk: g = rn(i+4); sx = g.uniform(300, 1600); xx, yy = sx+(g.uniform(-700, 700))*u, 1150-1500*u*(1-u)*g.uniform(.8, 1.25)*1.0; T.yer(xx, yy, 1.1, u*g.uniform(-6, 6)); [lambda: (T.dolu([(-110, -60), (110, -70), (120, 60), (-100, 70)], KETEN, KAH, 9), T.disli((-110, -60), (110, -70), KIR, 20, 40)), lambda: T.dolu([(-40, -110), (40, -110), (46, 20), (120, 40), (120, 80), (-46, 80)], R('6B3A22'), KAH, 9), lambda: (T.dolu([(-90, -40), (90, -40), (60, 60), (-60, 60)], ALT, KAH, 9), T.dolu([(-90, -56), (90, -56), (90, -34), (-90, -34)], KREM, KAH, 7))][i % 3](); T.yer()
    bk = 0. if don_ else (1. if int(q) % 2 else -1.)*ss(min(1, (q % 1)*3)); sx = 26*bk
    G.thor(T, 960+sx, 560, .86, giysi='er', kas=.9, bak=bk, baky=.8*math.sin(q*.5) if not don_ else 0., daginik=d+.10*math.sin(t*17)*(not don_), agiz=.0 if don_ else .25, kirp=float(don_ and .55 < t-yk < .68), goz=1.12 if don_ else 1.)
    for s in (1, -1):
        if not don_: X = s*(300+90*math.cos(q*1.3+s*2)); Yh = 90+230*math.sin(q*1.7+s); T.yer(960, 540, 1.); G.uzuv(T, [(s*560, 620), (s*690, 330+Yh*.25), (X, Yh)], 170, KIR2, 10, R('7A3A2C')); G.pence(T, X, Yh, 1.5); T.yer()
    return kumasa(T.a, 2, zoom=(1.0+.10*ss(sg(t, yk, b)) if don_ else 1.02, 960, 500))
def B3(t, a, b):
    """Loki'nin kulağına"""
    k = S('B03', 'yerde'); c = S('B03', 'çekicim')
    if t > A('B03', 1)-.12: T = Tuval(GECE); nis(T, R('3A4F6E'), KREM, pen=False); oyuncu(T.a, 'loki', 960, 3050, 2800, bas=-.05, kirp=float(abs(t-A('B03', 1)-.12) < .06 or abs(t-A('B03', 1)-.34) < .06)); return kumasa(T.a, 2, zoom=(1.02+.10*sg(t, c, b), 960, 400))
    T = Tuval(GECE); nis(T, R('3A4F6E'), KREM, pen=False); T.dolu([(1290, 60), (1700, 60), (1700, 420), (1290, 420)], KAH, KAH, 10); T.icine([(1310, 80), (1680, 80), (1680, 400), (1310, 400)], lambda T: (T.dolu([(1310, 80), (1680, 80), (1680, 400), (1310, 400)], R('3F5C86'), None), [T.cizgi([(x, 80), (x+320, 400)], KREM, 6) or T.cizgi([(x+320, 80), (x, 400)], KREM, 6) for x in range(1000, 1700, 64)])); T.dolu([(0, 900), (1920, 890), (1920, 1080), (0, 1080)], R('4A2B20'), KAH, 10)
    e = ss(sg(t, k-.5, k+.1)); ko = (k < t < b-.3)*(.5+.5*math.sin(t*15))*.28; gel = gir(t, a, .7); G.thor(T, 640+90*e, 560, .80, giysi='er', kas=.55+.3*sg(t, c, c+.3), bak=.9 if t < c or t > c+1. else 0., daginik=.75, agiz=ko, kirp=kirpma(t)); A_ = T.a
    oyuncu(A_, 'loki', 1440-60*e+700*(1-gel), 2010, 1720, bas=-.12*e+.05*math.sin(t*1.7), kirp=kirpma(t+.8, c+.55)); Yy, Xx = np.mgrid[0:540, 0:960].astype(f32); v = np.clip(1.25-np.sqrt(((Xx-500)/560)**2+((Yy-250)/360)**2), 0, 1)
    F = kumasa(A_, 2, zoom=(1.02+.05*sg(t, a, c)+.34*ss(sg(t, c-.35, c+.15)), 860, 420)); V_ = cv2.resize(v, (1920, 1080))[..., None]; return F*(1-e*.55*(1-V_))
def KAPI(T, x=0):
    """tanrıların kapısı: mazgallı sur, düz tahta kapı"""
    T.dolu([(x-60, 250), (x+520, 250), (x+520, 1000), (x-60, 1000)], KREM, KAH, 11); [T.dolu([(x-60+i*118, 180), (x-60+i*118+66, 180), (x-60+i*118+66, 254), (x-60+i*118, 254)], KREM, KAH, 9) for i in range(5)]
    for j in range(6): [T.dolu([(x-40+i*120+60*(j % 2), 300+j*118), (x+40+i*120+60*(j % 2), 300+j*118), (x+40+i*120+60*(j % 2), 348+j*118), (x-40+i*120+60*(j % 2), 348+j*118)], SOM, None) for i in range(5) if x-40+i*120+60*(j % 2)+80 < x+515]
    T.dolu([(x+70, 1000), (x+70, 440), (x+420, 440), (x+420, 1000)], R('6B3A22'), KAH, 12); T.dolu([(x+106, 1000), (x+106, 500), (x+384, 500), (x+384, 1000)], R('3A2018'), KAH, 9); T.disli((x+70, 440), (x+420, 440), KIR, 34, 50, -1)
def B4(t, a, b):
    """kapı, çekiç, bekleyen devler"""
    k = S('B04', 'devleri'); c = S('B04', 'tutuyordu', 1)-.25; u = ss(sg(t, c+.1, c+1.0)); T = Tuval(R('33455C')); dag(T, 860, 380, 560, [R('3C5A5E'), R('4E7A76'), KREM], faz=300); T.dolu([(0, 850), (1920, 850), (1920, 1080), (0, 1080)], YES, KAH, 10); [T.disli((i*160, 990), (i*160+90, 990), R('5C5F3C'), 40, 30, -1) for i in range(13)]
    for i, (x, s) in enumerate(((1790, .60), (1300, .56), (1545, .66))): v = gir(t, k-.3+i*.18, .8); T_ = T; dev(T_, x+500*(1-v)-(150+60*i)*u, 1010+26*(i == 2), s*(1+.12*u), renk=(R('4F6158'), R('66604A'), R('5C6B52'))[i], goz=float(u > .3), kol=(.25+.25*math.sin(t*2+i))*u, bak=-1., sal=.03*math.sin(t*1.5+i*2))
    KAPI(T); A_ = T.a; oyuncu(A_, 'heimdall', 330, 1000, 430, kirp=kirpma(t), bas=.05*math.sin(t*2)); coz = None; m = []
    if t < c: m = [met(CEK, 800, 1010, 430, golge=(16, 26, 20, .7), isik=1.05+.35*math.exp(-((t-S('B04', 'uzak'))*2.2)**2))]
    else: coz = cekicbos(BOY(), 800, 690, 1.12, 0.)
    F = kumasa(A_, 1, coz=coz, met_=m, zoom=(1.02+.05*sg(t, a, b), 900, 700)); return F*(1-.22*u)
def B5(t, a, b):
    """Freyja pelerini seve seve verir"""
    v = S('B05', 'verirdim'); u = ss(sg(t, v-.1, v+.9)); T = Tuval(KIR); frizz(T, 40, 110, SOM, KREM); baklava(T, SOM, 128, 18, y1=760); T.dolu([(0, 880), (1920, 876), (1920, 1080), (0, 1080)], R('6E2A22'), KAH, 10); T.disli((0, 878), (1920, 874), KREM, 24, 48, 1); G1 = gir(t, a, .7)
    G.tam(T, 330-400*(1-G1), 1040, .36, 'er', kas=.2, bak=1., kirp=kirpma(t), kol=(((-600, 640), (-420, 930)), ((600, 560), (700, 330-60*math.sin(t*3)))) if t < S('B05', 'istediler', 1)+.2 else None); A_ = T.a
    ustune(A_, lambda T: tuy(T, 1210-490*u, 560-130*u-110*math.sin(math.pi*u), .60+.12*u, .10*math.sin(t*2.2), .72+.10*math.sin(t*2.6))); oyuncu(A_, 'loki', 720-300*(1-G1), 1040, 800, kirp=kirpma(t+.5), bas=.06*math.sin(t*2)); oyuncu(A_, 'freyja', 1480, 1040, 880, kirp=kirpma(t+1.3), bas=.09*math.sin(max(0, t-v)*6)*(v < t < v+1.4)-.04)
    return kumasa(A_, 1, zoom=(1.02+.05*sg(t, a, b), 1000, 560))
def B6(t, a, b):
    """uçuş: ülkeler altından akar, renk ılıktan soğuğa döner"""
    u = sg(t, a, b); g = lambda p, q: tuple(np.array(p)*(1-u)+np.array(q)*u); T = Tuval(g(R('E3C08A'), R('5F7F86'))); k = (t-a)*620; [bulut(T, (300+i*560-k*.35) % 2300-200, 190+90*(i % 2), 1.+.2*(i % 3), g(KREM, R('B9C4BC'))) for i in range(4)]
    dag(T, 900, 420, 620, [g(R('B4693E'), R('3C5A5E')), g(ALT, R('4E7A76')), KREM], k*.45); dag(T, 1090, 330, 460, [g(KIR, R('26394A')), g(SOM, R('3F5C66')), g(ALT, R('7E9A92'))], k*.95, 90); X, Y = 700+420*ss(u)+40*math.sin(t*1.7), 430+60*math.sin(t*2.3); f = .75+.5*(.5+.5*math.sin(t*9)); A_ = T.a
    ustune(A_, lambda T: tuy(T, X+235, Y-108, 1.15, math.pi/2+.08, f)); oyuncu(A_, 'loki', X-260, Y-130+0, 720, rot=1.42, kirp=kirpma(t), ayna=False); return kumasa(A_, 1, zoom=(1.03, 960, 540))
def tepe(T, y=690):
    T.a[:] = R('D9B27A'); dag(T, 780, 300, 520, [R('8C6B3C'), ALT, KREM], faz=120); T.dolu([(0, 1080), (0, 960), (330, 900), (600, y+70), (820, y), (1120, y), (1340, y+70), (1610, 900), (1920, 950), (1920, 1080)], YES, KAH, 12)
    for j in range(5):
        for i in range(-9, 10): X = 970+i*(96)+48*(j % 2); Yy = y+60+j*72; (abs(X-970) < 190+(Yy-y)*2.2) and T.dolu([(X, Yy-16), (X+12, Yy), (X, Yy+16), (X-12, Yy)], R('A9A56B') if (i+j) % 3 else KIR, None)
def B7(t, a, b):
    """Thrym tümseğe oturmuş, köpeklerine tasma büküyor; Loki iner"""
    k = S('B06', 'köpeklerine'); g = S('B06', 'büküyordu'); l = A('B07')-.35; T = Tuval(); tepe(T, 720); h = gir(t, l, .5); don2 = ss(sg(t, l+.35, l+.7)); buk = math.sin(t*5)*(t < l); cx, cy = 960, 318
    ustune(T.a, lambda T: [kopek(T, x, y, s, m, tasma=float(t > t0), kuyruk=math.sin(t*(9 if t < l else 3)+i), bas=.4*math.sin(t*2+i)*(t < l)) for i, (x, y, s, m, t0) in enumerate(((500, 900, 1.1, 1, g-.15), (1440, 900, 1.1, -1, g-1.1), (230, 1010, 1.2, 1, 0), (1700, 1000, 1.2, -1, 0))) if not (h > 0 and i in (0, 2))])
    kol = (((-250, 190), (-92-10*buk, 120+16*buk)), ((250, 190), (92+10*buk, 120+16*buk)))
    def halka(t_): q = [(math.cos(z)*(76+10*buk), 120+math.sin(z)*(52-8*buk)) for z in np.linspace(0, 2*math.pi, 25)[:-1]]; t_.cizgi(q, KAH, 34, True); t_.cizgi(q, ALT, 20, True)
    thrym(T, cx, cy, 1.02, 'sirit' if t < l else 'sakin', kol=kol, otur=True, rot=.03*math.sin(t*2.4)*(t < l), ayna=1 if don2 < .5 else -1, arka=halka)
    if h > 0: ustune(T.a, lambda T: tuy(T, 330, 700-760*(1-h)+24*max(0, yay(t, l+.5, 2, 6)), .46, 0., .45+.8*(1-h))); oyuncu(T.a, 'loki', 330, 1040-760*(1-h)+24*max(0, yay(t, l+.5, 2, 6)), 470, kirp=kirpma(t), bas=-.10+.08*math.sin(t*9)*(A('B07') < t < b-.2))
    return kumasa(T.a, 1, zoom=(1.02+.06*sg(t, a, b), 860, 600))
def yuzkral(t, yuz, renk=R('6B7A4E'), sc=2.1, x=900, y=760, rot=0., on=None): T = Tuval(renk); baklava(T, R('8D9660'), 128, 24); kral(T.a, don(x, y, sc, rot), yuz); on and ustune(T.a, on); return T.a
def B8(t, a, b):
    """sekiz fersah derine iniş"""
    y0 = S('B08', 'yerin'); y1 = S('B08', 'geri')-.12
    if t < y0-.05: return kumasa(yuzkral(t, 'sirit', rot=.05*math.sin(t*3)), 2, zoom=(1.+.05*sg(t, a, y0), 960, 560))
    if t < y1:
        u = ss(sg(t, y0-.05, y1-.75)); H = 300; kay = u*(8*H+140); T = Tuval(R('6B7A4E')); C = [('8C6B3C', 'C39F5C'), ('6B3A22', 'A65A30'), ('4E5A44', '7E7F58'), ('8E2A24', 'CF7C62'), ('3A4A5C', '3F6C88'), ('5A3324', '8A4526'), ('26303E', '4E7A76'), ('201A22', '5A3A44')]
        T.dolu([(0, 0-kay), (1920, 0-kay), (1920, 420-kay), (0, 420-kay)], R('D9B27A'), None)
        for i, (p, q) in enumerate(C):
            y = 420+i*H-kay
            if -H < y < 1100:
                T.dolu([(0, y), (1920, y), (1920, y+H), (0, y+H)], R(p), None); T.disli((0, y+2), (1920, y+2), R(q), 70, 64, 1); T.cizgi([(0, y), (1920, y)], KAH, 9)
                for j in range(12): X = 80+j*160+60*(i % 2); T.dolu([(X, y+170-22), (X+30, y+170), (X, y+170+22), (X-30, y+170)], R(q), None)
                for j in range(i+1): T.dolu([(110+j*46, y+92), (134+j*46, y+92), (134+j*46, y+146), (110+j*46, y+146)], KREM, KAH, 6)
        y = 420+8*H-kay; T.dolu([(0, y), (1920, y), (1920, 3000), (0, 3000)], R('120F14'), KAH, 9); F = kumasa(T.a, 1); return metal.koy(F, CEK, 960, y+430, 470, golge=(0, 30, 34, .8), isik=.35+.75*ss(sg(t, y1-1.0, y1-.4))) if y < 1080 else F
    k = S('B08', "freyja'yı")
    def on(T):
        z = gir(t, k-.05, .4)
        if z > .02: T.yer(1470, 470, z); T.dolu([(-300, -370), (300, -370), (300, 370), (-300, 370)], ALT, KAH, 14); T.disli((-290, -360), (290, -360), KIR, 40, 58, 1); T.disli((-290, 360), (290, 360), KIR, 40, 58, -1); T.dolu([(-236, -300), (236, -300), (236, 300), (-236, 300)], SOM, KAH, 10); T.yer()
    A_ = yuzkral(t, 'sirit' if t < k else 'opucuk', x=640, rot=-.03+.05*math.sin(t*2.6), on=on); z = gir(t, k-.05, .4)
    if z > .9: m = np.zeros((540, 960), np.uint8); cv2.rectangle(m, (622, 90), (848, 380), 1, -1); oyuncu(A_, 'freyja', 1470, 2200, 2050, kirp=kirpma(t), maske=m > 0)
    return kumasa(A_, 2, zoom=(1.+.06*sg(t, y1, b), 1000, 520))
# ---------- C: Freyja ----------
def freyjaev(T, kapi=True):
    T.a[:] = KIR; frizz(T, 30, 104, SOM, KREM); baklava(T, SOM, 128, 18, y1=780)
    for x in (930, 1860): T.dolu([(x-46, 134), (x+46, 134), (x+40, 890), (x-40, 890)], KREM, KAH, 10); T.cizgili([(x-40, 300), (x+40, 300), (x+38, 700), (x-38, 700)], (KREM, MAV, KREM, KIR), 40, .9); T.dolu([(x-78, 130), (x+78, 130), (x+50, 200), (x-50, 200)], ALT, KAH, 9); T.dolu([(x-50, 850), (x+50, 850), (x+76, 896), (x-76, 896)], ALT, KAH, 9)
    T.dolu([(0, 886), (1920, 882), (1920, 1080), (0, 1080)], R('6E2A22'), KAH, 10); T.disli((0, 884), (1920, 880), KREM, 24, 48, 1)
def C1(t, a, b):
    """kapı: Loki önden haberi getirir, sonra ikisi kapıya yürür"""
    k = S('C01', 'ikisi')-.15
    if t < k: T = Tuval(R('33455C')); nis(T, R('3A4F6E'), KREM); G.thor(T, 620, 600, .72, giysi='er', kas=.45, bak=.9, kirp=kirpma(t)); h = gir(t, a+.05, .5); oyuncu(T.a, 'loki', 1360+700*(1-h), 2060, 1760, kirp=kirpma(t+.4), bas=-.06+.07*math.sin(t*9)*(t < k-.3)); return kumasa(T.a, 2, zoom=(1.02+.04*sg(t, a, k), 980, 480))
    u = sg(t, k+.1, S('C01', 'gitti', 1)); w = ss(u); T = Tuval(); freyjaev(T); T.dolu([(1240, 884), (1240, 200), (1720, 200), (1720, 884)], R('5A2A1C'), KAH, 14); [T.cizgi([(x, 210), (x, 880)], KAH, 7) for x in (1330, 1420, 1540, 1630)]; [T.dolu([(1240, y), (1720, y), (1720, y+34), (1240, y+34)], ALT, KAH, 6) for y in (290, 720)]
    ac = ss(sg(t, S('C01', 'gitti', 1)-.1, S('C01', 'gitti', 1)+.35)); 
    if ac > 0: T.dolu([(1254, 884), (1254, 214), (1706, 214), (1706, 884)], R('D9B27A'), KAH, 8); A_ = T.a; oyuncu(A_, 'freyja', 1480, 960, 730, kirp=kirpma(t+.4), bas=.04*math.sin(t*1.3)); T.a = A_; T.dolu([(1706, 214), (1706+150*ac, 170), (1706+150*ac, 950), (1706, 884)], R('6B3A22'), KAH, 11); ac < 1 and T.dolu([(1254+452*ac, 214), (1706, 214), (1706, 884), (1254+452*ac, 884)], R('5A2A1C'), KAH, 10)
    ad = math.sin((t-k)*8.5)*(0 < u < 1); X = -160+860*w; oyuncu(T.a, 'loki', X-330, 1030-14*abs(ad), 760, kirp=kirpma(t), egik=.05*ad, bas=.05*ad); G.tam(T, X, 1040-16*abs(math.sin((t-k)*8.5+1.))*(0 < u < 1), .37, 'er', kas=.8, bak=1., adim=ad, kirp=kirpma(t+1.)); return kumasa(T.a, 1, zoom=(1.02+.05*sg(t, k, b), 1000, 620))
def C2(t, a, b):
    """gelinliği burnuna uzatır"""
    d = gir(t, a+.05, .45); T = Tuval(KIR); nis(T, CIV, KREM); G.thor(T, 560, 540, .80, giysi='er', kas=.75, bak=.9, agiz=.30*(.5+.5*math.sin(t*15))*(t < b-.35), kirp=kirpma(t)); oyuncu(T.a, 'freyja', 1610, 2260, 1960, kirp=kirpma(t+.6), bas=-.05-.05*d)
    def on(T):
        for i in range(11): v = (i-5)/5; T.dolu([(1622+v*148, 2260-1960*.67-94*v*v-30), (1622+v*148+22, 2260-1960*.67-94*v*v), (1622+v*148, 2260-1960*.67-94*v*v+30), (1622+v*148-22, 2260-1960*.67-94*v*v)], ALT if i % 2 else KREM, KAH, 7)
        y = 380+700*(1-d)+6*math.sin(t*3); G.uzuv(T, [(430, 1130), (800, 760), (980, y+30)], 150, KIR2, 10, R('7A3A2C')); G.uzuv(T, [(700, 1180), (1000, 900), (1170, y+40)], 130, KIR2, 10, R('7A3A2C')); gelinlik(T, 1085, y, .92, .03*math.sin(t*2.2), math.sin(t*2.2)); [(T.yer(1085+s*112, y+10, 1.05), G.pence(T, 0, 0, 1.), T.yer()) for s in (1, -1)]
    ustune(T.a, on); return kumasa(T.a, 2, zoom=(1.+.05*sg(t, a, b), 1000, 560))
def C3(t, a, b):
    """bedel el değiştirir: çekiç boşluğu Thor'da, gelinlik Freyja'da"""
    k = S('C03', 'bedelini'); u = ss(sg(t, k, k+1.0)); T = Tuval(CIV); T.dolu([(960, 0), (1920, 0), (1920, 1080), (960, 1080)], KIR, None); T.cizgi([(960, 0), (960, 1080)], KAH, 12); [T.dolu([(x, y-15), (x+12, y), (x, y+15), (x-12, y)], MAV if x < 960 else SOM, None) for y in range(60, 1080, 130) for x in range(60+(y//130 % 2)*70, 1920, 140)]
    G.tam(T, 330, 1060, .43, 'er', kas=.5, bak=.6*u, kirp=kirpma(t)); oyuncu(T.a, 'freyja', 1610, 1060, 1000, kirp=kirpma(t+.7), bas=-.06*u); ustune(T.a, lambda T: gelinlik(T, 760+500*u, 520-200*math.sin(math.pi*u)-80*u, .74, .25*math.sin(math.pi*u), 2*math.sin(t*3))); g = gir(t, S('C03', 'kaptıran')-.1, .3); coz = cekicbos(BOY(), 760, 260, .92*max(.02, g), math.pi); return kumasa(T.a, 1, coz=coz, zoom=(1.02+.04*sg(t, a, b), 960, 560))
def C4(t, a, b):
    """soluk: salon sarsılır, kolye dağılır"""
    s1 = S('C04', 'soludu')-.05; s2 = S('C04', 'sarsıldı')-.1; kp = S('C04', 'koptu')-.05; T = Tuval(); freyjaev(T); A_ = T.a; ic = ss(sg(t, a, s1)); sis = 1+.05*ic*(t < s1)+.08*yay(t, s1, 2, 3); q = sg(t, s1, s1+.3)*(1-sg(t, b-.6, b)); tt = 14*q*math.sin(t*47)
    if q > 0: X = np.arange(960)[None].repeat(540, 0).astype(f32); Y = np.arange(540)[:, None].repeat(960, 1).astype(f32); A_ = cv2.remap(A_, X+np.sin(Y/38+t*31)*9*q, Y+np.sin(X/52+t*27)*7*q, cv2.INTER_NEAREST, borderMode=cv2.BORDER_REFLECT)
    sX = lambda x: 960+tt+(x-960)*sis; sY = lambda y: 3045+(y-3110)*sis; K_ = Tuval(); K_.a = A_; K_.dolu([(sX(720), sY(640)), (sX(610), sY(690)), (sX(540), sY(800)), (sX(500), 1110), (sX(800), 1110)], R('41666F'), KAH, 12); A_ = K_.a; Xx = np.arange(960)[None].repeat(540, 0)*2; Yy = np.arange(540)[:, None].repeat(960, 1)*2      # kaldırdığı el burada selam gibi okunuyordu: kol kesilir, omuz çizilir
    oyuncu(A_, 'freyja', 960+tt, 3045, 3150*sis, kirp=kirpma(t), bas=.04*math.sin(t*33)*q+.05*ic*(t < s1), maske=~((Xx < sX(648)) & (Yy > sY(560)) | (Xx < sX(560)) & (Yy > sY(300)))); N = 13; cx, cy = 995+tt, 935
    def on(T):
        for s in (1, -1): T.dolu([(sX(936+s*22), sY(436)), (sX(936+s*30), sY(404)), (sX(936+s*128), sY(362)), (sX(936+s*132), sY(388))], R('9A6426'), KAH, 7)
        for i in range(N):
            v = (i-(N-1)/2)/((N-1)/2); x0, y0 = cx+v*235, cy-150*v*v-20
            if t > kp: g = np.random.default_rng(i); w = t-kp; x0 += w*(v*760+g.uniform(-160, 160)); y0 += -w*g.uniform(500, 1150)+1500*w*w; r_ = 1+w*.9
            else: r_ = 1.
            T.dolu([(x0, y0-46*r_), (x0+34*r_, y0), (x0, y0+46*r_), (x0-34*r_, y0)], ALT if i % 2 else KREM, KAH, 9)
        for j in range(4):                                                            # soluk: burundan iki yana top top bulut
            w = sg(t, s1+j*.13, s1+j*.13+1.0)
            if 0 < w < 1: [bulut(T, 950+s*(190+560*w), 735-70*w-(150 if s < 0 else 0)+26*math.sin(j*2.+w*5), .30+1.0*w-.9*max(0, w-.7)*2) for s in (1, -1)]
    ustune(A_, on); F = kumasa(A_, 2, zoom=(1.03, 960, 540)); F = dalga(F, 960, 600, t, s1, 34, 1300); return dalga(F, 960, 600, t, s2, 26, 1500)
def C5(t, a, b):
    """gitmedi: kapı kapalı, gelinlik yerde, iki tanrı, son boncuk"""
    k = A('C05'); T = Tuval(); freyjaev(T); T.dolu([(1240, 884), (1240, 200), (1720, 200), (1720, 884)], R('5A2A1C'), KAH, 14); [T.cizgi([(x, 210), (x, 880)], KAH, 7) for x in (1330, 1420, 1540, 1630)]; [T.dolu([(1240, y), (1720, y), (1720, y+34), (1240, y+34)], ALT, KAH, 6) for y in (290, 720)]; T.dolu([(1290, 540), (1330, 580), (1290, 620), (1250, 580)], ALT, KAH, 8); A_ = T.a
    oyuncu(A_, 'loki', 230, 1030, 760, kirp=kirpma(t, k+.9), bas=.10*ss(sg(t, k+1.0, k+1.5))); T.a = A_; G.tam(T, 640, 1040, .37, 'er', kas=.15, bak=1.-1.9*ss(sg(t, k+1.3, k+1.6)), kirp=float(abs(t-k-.75) < .07), kol=(((-560, 700), (-500, 1080)), ((560, 700), (500, 1080)))); d = gir(t, a, .5); gelinlik(T, 1130, 950-330*(1-d), .52, 1.30*d+.02*math.sin(t*2), 0.); x = 1210+300*sg(t, a, a+2.6)**.6; [T.dolu([(q, y-15), (q+11, y), (q, y+15), (q-11, y)], r, KAH, 5) for q, y, r in ((x, 1010, ALT), (900, 1056, KREM), (1390, 960, KREM), (1610, 1046, ALT))]
    return kumasa(T.a, 1, zoom=(1.06-.04*sg(t, a, b), 900, 640))
PLAN = [(A('B01')-.72, B1, 'kara', .55), (A('B02')-.30, B2, 'kes'), (A('B03')-.45, B3, 'oru', .5), (A('B04')-.45, B4, 'oru', .55), (A('B05')-.55, B5, 'oru', .55), (S('B05', 'loki')-.15, B6, 'kes'), (A('B06')-.75, B7, 'oru', .55), (A('B08')-.20, B8, 'kes'), (A('C01')-.55, C1, 'oru', .55), (A('C02')-.18, C2, 'kes'), (A('C03')-.25, C3, 'kes'), (A('C04')-.25, C4, 'kes'), (A('C05')-.40, C5, 'kes')]
