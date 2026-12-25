"""F, G, H'nin üçüncü turu: tahttan kuyuya yükseliş, aşağıya son bakış, ipliğin çizdiği taslar, kafada biten ağaç."""
from s_fg import *; import s_hij as H_
def F2(t):
    """tahtından kalktı: kalkmak bitmez, gövdesi uzar, toprağın katlarını geçip kuyuya çıkar"""
    a0 = Z['F02'][0]-.55; r0 = sz('F02', 'kalktı')-.1; r1 = sz('F02', 'Merak')-.35; v = hat(t, r0, r1+.3); p = v**1.35*(1-.12*v*v)/.88; yh = kar(3110, 1010, p)-26*yum_(t, a0+.3, r0); S_ = kar(1.05, 1.34, yum_(t, r0-.3, r0+1.6)); cy = yh+kar(150, 60, yum_(t, r0, r0+1.2)); g1 = sz('F02', 'Ben')-.15; a, b, f = Cam(), Cam(), Cam(); uy = yum_(t, r0+1.1, r0+1.9); X0 = KX
    def dunya(c, k=1.): return c.yer(960-X0*S_*k-(1-k)*960*0, 540-cy*S_*k, S_*k)
    alt_ = cy+560/S_; ust_y = cy-560/S_
    with dunya(a):
        a.dol(kutu(-900, 2380, 2900, 4200), R('1C1626'))
        if ust_y < 2560: kuyu_dun(a, t, 0., uy)
        if alt_ > 2500: a.koy(c_uzak(), X0-1350*.95, 2560, .95); a.cz(cok([(x, 2562+9*math.sin(x*.02)) for x in range(-300, 2400, 40)], False), 9)
        if ust_y < 2700: a.gecis(egri([(X0-112, YER-60), (X0-124, 1000), (X0-110, 1400), (X0-176, 1600), (X0-266, 1760), (X0-236, 1870), (X0, 1908), (X0+236, 1870), (X0+266, 1760), (X0+176, 1600), (X0+110, 1400), (X0+124, 1000), (X0+112, YER-60)], True, .8), (0, YER), (0, 1900), R('4A6A8C'), R('33294E')); q = egri([(X0-118, 1840), (X0-96, 2060), (X0-110, 2300), (X0-150, 2480), (X0-260, 2592), (X0+260, 2592), (X0+150, 2480), (X0+104, 2300), (X0+100, 2060), (X0+118, 1840)], True, .8); a.dol(q, R('33294E')); [a.cz(egri([(X0+s*118, 1896), (X0+s*98, 2060), (X0+s*107, 2300), (X0+s*150, 2480), (X0+s*262, 2576)], False, .9), 10) for s in (1, -1)]
        if ust_y < 760: a.allik(X0, 600, 420, 'F2A33A', int(190*yum_(t, r1-1.2, r1)))
    with dunya(b):
        if alt_ > 2650:
            taht(b, X0, 3230, 1.02)
            for x, y, s, i, r, k_ in KAL:
                if 0 <= k_ <= 6 and abs(x) > 380: b.koy(dik(i, 'yan', int((t*2.2+r*6) % 6)), X0+x*.95, 3560+y*.7, s*.62, .03*math.sin(t*1.5+r*7)-(.25 if x > 0 else -.25)*yum_(t, r0, r0+.6)*0, 1 if x < 0 else -1, mx=100, my=410)
        gen = lambda y: float(np.interp(y, (1000, 1500, 1760, 1900, 2060, 2450, 2650, 3000, 3700), (34, 40, 84, 60, 26, 40, 110, 90, 0)))
        yb = min(3640., alt_+260); N = max(4, int((yb-yh-190)/150)); Y_ = np.linspace(yb, yh+190, N); P = [(X0+gen(y)*math.sin(y*.0085+t*2.6)*(1 if j < N-2 else .35)*(.25+.75*yum_(t, r0-.2, r0+.8)), y) for j, y in enumerate(Y_)]; P[-1] = (X0+.35*(P[-2][0]-X0), yh+190); L_ = float(np.linalg.norm(np.diff(np.array(P), axis=0), axis=1).sum()); w0 = 90; o = Omurga(P, [(0, w0), (max(.3, 1-260/L_), w0*.94), (1, 56)], max(120, int(L_/7))); govde(b, o, 44, 5, kay=o.L % 44+0.)
        if yb > 3400: [govde(b, Omurga([(X0+(300-j*62)*math.cos(q), 3600-j*84+(56-j*8)*math.sin(q)) for q in np.linspace(math.pi*-.02, math.pi*1.02, 9)], [(0, 58), (.5, 68), (1, 58)]), 42, 5, kay=t*46*(1 if j % 2 else -1)*(.25+1.6*yum_(t, r0-.3, r0+.4))) for j in range(2)]
        yuz(b, X0+(P[-1][0]-X0)*.6, yh, .88, t, gul=1.1*yum_(t, g1-.2, g1+.4), kirp=.12+(.9 if 0 < t-a0-1.2 < .13 or 0 < t-r0-2.6 < .13 else 0), bak=(.5*math.sin(t*.9)*(1-uy*.4), kar(.45, -.75, yum_(t, r0-.2, r0+.3)*(1-yum_(t, g1-.1, g1+.3)))), agiz=.7*soyler(t, 'F02')*(t > g1)*(not sz('F02', 'dedi') <= t < sz('F02', 'dedi', uc=1)), sal=.9*math.sin(t*2.6))
    return dict(L=ust(b.diz(), bulan(a.diz(), 1.1), .5, 10, 18, 20), isik=(.35*math.sin(t*1.3), -.3), parlak=1.25, arka=.05, goz=(960, 470, kar(1500, 760, uy), kar(.8, .42, uy)))
def F2b(t):
    """yarı yolda durur, aşağı bakar: dipte göz göz bir avuç ışık; gülümseme iner"""
    a0 = sz('F02', 'Merak')-.35; e = Z['F03'][0]-.1; u = hat(t, a0, e); a, b = Cam(), Cam(); gl = 1.1*(1-yum_(t, a0+.9, a0+2.0))-.7*yum_(t, a0+1.4, a0+2.6); X, Y_ = 1420, 610; zemin(a, '17141F', '17141F'); fz = (t-a0)*.16*(1-.5*u)
    for k in range(9, -1, -1): r = 128*1.42**(k+1-fz % 1); j = k+int(fz); q = oval(X+(960-X)*.02*k, Y_-k*4, r*1.12, r); a.dol(q, R(('231F30', '1A1724')[j % 2])); a.cz(q, 7); [a.cz(cok([(X+r/1.42*1.12*math.cos(w), Y_+r/1.42*math.sin(w)), (X+r*1.12*math.cos(w), Y_+r*math.sin(w))], False), 5, uc=1, ucb=1) for w in np.arange(15)*2*math.pi/15+j*.21]
    q = oval(X, Y_, 143, 128); a.dol(q, R('0B3A38')); g = np.random.default_rng(3)
    with a.icinde(q):
        a.allik(X, Y_, 150, '1E8A7C', 170)
        for i in range(64):
            w, r = g.uniform(0, 6.28), 128*math.sqrt(g.uniform(0, 1)); x, y = X+r*1.1*math.cos(w), Y_+r*math.sin(w)
            with a.yer(x, y, .55, w+math.pi/2): yilancik(a, [(0, 60), (12, 40), (-8, 20), (2, 0)], 24, *RK[i % 6], goz=0., desen=False, bak=-math.pi/2+.1)
            kp = 0. if (t*.7+i*.37) % 1 < .06 else 1.; kp and [a.yal(daire(x+k*4.6, y-3, 3.1), (1., .86, .42)) for k in (1, -1)]
    a.cz(q, 10)
    o = Omurga([(X-6, Y_-10), (X+70, Y_+150), (X+90, Y_+330), (X-190, Y_+470), (X-520, Y_+520)], [(0, 9), (.25, 26), (.6, 66), (1, 118)]); govde(a, o, 40, 5, kay=t*24*(1-u))
    with kam(b, 960, 540, 1.+.07*u): yuz(b, 700, 630, 1.62, t, gul=gl, kas=.55*u, kirp=.10+.22*yum_(t, a0+1.6, a0+2.6), bak=(kar(0., 1., yum_(t, a0+.7, a0+1.2)), kar(0, .35, u)), agiz=.6*soyler(t, 'F02')*(1-u*.4), yas=yum_(t, a0+1.9, a0+3.2), sal=.15*math.sin(t))
    return dict(L=ust(b.diz(), bulan(a.diz(), 1.6), .6, 14, 18, 24), isik=(-.3+.4*u, -.3), parlak=1.1, arka=0., goz=(960, 580, 1000, .45))
def _iplik():
    """dudaktan kulağa tek çizgi; ortası üç ayrı resim olur"""
    e = lambda P, n=120: yeniden_(ornekle(egri(P, False, 1.), 400), n); A_, K_ = (735, 724), (1186, 596); tas = [(860, 800), (884, 846), (892, 900), (930, 944), (985, 952), (1040, 938), (1072, 896), (1082, 846), (1020, 858), (950, 860), (884, 846)]; ros = [(975+(46+17*math.cos(7*w))*math.cos(w+1.7), 742+(46+17*math.cos(7*w))*math.sin(w+1.7)) for w in np.linspace(0, 2*math.pi, 60)]
    return [e([A_, (830, 700), (900, 760), (850, 800), (820, 740), (930, 660), (1060, 700), (1130, 620), K_]), e([A_, (800, 730)]+tas+[(930, 852), (980, 842), (1040, 806), (1000, 778), (930, 762), (928, 728), (1000, 712), (1036, 684), (1000, 656), (950, 640), (962, 606), (1004, 598), (1090, 604), K_], 300), np.array([A_, (800, 730)]+[tuple(p) for p in ornekle(egri(tas, False, 1.), 60)]+[(930, 846), (972, 820)]+ros+[(1010, 690), (1110, 640), K_], float)]
def yeniden_(P, n): d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); u = np.linspace(0, d[-1], n); return np.stack([np.interp(u, d, P[:, i]) for i in (0, 1)], 1)
IPLIK = [yeniden_(q, 240) for q in _iplik()]
def G5(t):
    """fısıltı: dudaktan kulağa altın iplik; iplik önce yılanlı tası, sonra ışıklı tası çizer"""
    a0 = Z['G05'][0]-.4; f = sz('G05', 'fısıldadı')-.5; e4, e5 = Z['EL4'], Z['EL5']; k = yum_(t, e4[0]-.7, e4[0]); u = hat(t, a0, e5[1]); c, a = Cam(), Cam(); zemin(a, '12242E', '0A1218'); a.koy(hamam_ic(), -190, -130, 1.12); y = gir(hat(t, a0, a0+1.2)); zk = yum_(t, f-.2, f+.9); zc = kar(kar(1.02, 1.34, zk), 1.04, k); w_ = (kar(kar(960, 1010, zk), 966, k), kar(kar(560, 640, zk), 500, k)); ac = 150*k
    with kam(c, *w_, zc):
        X = kar(1750, 1360, y)+ac; kaftan(c, X+40, 900, 700, en=(290, 430), r=R('2E7F8C'), desen=(R('F4EBD6'), 96, 'dal'), ic=SARI, kusak=None, w=9); kafa(c, X, 560, 1.78, -.15, -.20*y, 1, 'camsab', sakal=.42, bak=(-.8, .3), kas=1., gul=-.8, kirp=.15+.85*yum_(t, f+.6, f+1.4)*(1-yum_(t, e5[0]+.6, e5[0]+1.)))
        with c.yer(-ac, 0): sal_(c, 690, 600, 1.22); yuz(c, 700, 600, 1.22, t, tac=False, kolye=False, rot=.16*y, bak=(.8, .1), kirp=.35, agiz=.35*max(0, math.sin(t*9))*(f < t < e5[1]-.8), gul=.2); duvak(c, 690, 600, 1.22, 1., t, a=78)
    L = ust(c.diz(), kis(bulan(a.diz(), 3.+3*k), 1-.6*k), .5, 14, 18, 20); L = kis(L, 1-.45*k); s = Cam(); v = hat(t, f, f+1.5); m1, m2 = yum_(t, e4[0]-.1, e4[0]+1.3), yum_(t, e5[0]-.3, e5[0]+1.1); P = IPLIK[0]*(1-m1)+(IPLIK[1]*(1-m2)+IPLIK[2]*m2)*m1; n = np.arange(240)
    ay = np.interp(n, (0, 20, 220, 239), (-ac, 0, 0, ac)); P = (P-np.array([975, 790]))*np.interp(n, (0, 26, 206, 239), (1, 1.34, 1.34, 1))[:, None]**np.array(m1)+np.array([975, 790]); P = P-np.stack([n*0, 120*m1*np.interp(n, (0, 26, 206, 239), (0, 1, 1, 0))], 1); P = P+np.stack([ay+3*np.sin(n*.13-t*5), 3*np.cos(n*.11-t*4)], 1); P = P+np.stack([26*np.sin(n*.2+t*6), 26*np.cos(n*.17-t*5)], 1)*(math.sin(m1*math.pi)+math.sin(m2*math.pi))*np.interp(n, (0, 40, 200, 239), (0, 1, 1, 0))[:, None]
    with kam(s, *w_, zc):
        if v > 0:
            m = max(6, int(240*ss(v))); kn = skia.Path(); q = cok(P[:m], False); skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=9.5, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join).getFillPath(q, kn); s.yal(kn, (1., .86, .42)); [yildiz(s, *P[int(((t*.35+i/6) % 1)*(m-1))], 9, t*3+i) for i in range(6)]
            bs = hat(m1, .7, 1.)*(1-hat(m2, 0, .3))
            if bs > .05:
                with s.yer(975+(958-975)*1.34+3*math.sin(t*4), 790+(612-790)*1.34-120*m1, .70*bs, -.25, -1): q = egri([(-60, -30), (0, -46), (64, -34), (102, -4), (92, 20), (40, 34), (-20, 36), (-64, 28)], True, 1.); s.yal(q, (1., .86, .42)); s.cz(q, 9); s.dol(daire(36, -10, 12), SIYAH); (t*1.1) % 1 < .5 and [s.cz(egri([(98, 8), (128, 12), (154, 12+k)], False, 1.), 11, KIRMIZI) for k in (-14, 16)]
            if m2 > .7: s.allik(975, 606, 250, 'FFE9A0', int(110*m2*(.8+.2*math.sin(t*5))))
    q4, q5 = Cam(), Cam(); el_yaz(q4, YZ4, hat(t, e4[0], e4[1]-.7), 15); g4 = 1-yum_(t, e5[0]-.35, e5[0]-.05); el_yaz(q5, YZ5, hat(t, e5[0], e5[1]-.9), 16); L = ust(tuple(q*g4 for q in q4.diz()), L); L = ust(q5.diz(), L, .5, 6, 8, 10); return dict(L=ust(s.diz(), L, .5, 6, 8, 10), isik=(-.3+.6*hat(t, e4[0], e5[1]), -.2), parlak=1.25, goz=(960, 620, 1150, .5), arka=-.05)
def sarik_(c, x, y, sc):
    """vezirin sarığı, tek başına"""
    with c.yer(x, y, sc):
        c.konturlu(egri([(-56, -150), (-36, -236), (0, -256), (36, -236), (56, -150)], True, .8), SIYAH, 6); c.dol(oval(0, -96, 100, 22), R('2A0E2C'))
        for i, (a, b, u, v, ro) in enumerate(((0, -178, 108, 34, .0), (-14, -142, 122, 38, -.10), (12, -104, 118, 34, .08))):
            with c.yer(a, b, 1., ro): c.konturlu(oval(0, 0, u, v), MOR if i % 2 else R('7E3E78'), 6); [c.cz(egri([(-u*.8+k*u*.4, v*.5), (-u*.6+k*u*.4, -v*.1), (-u*.3+k*u*.4, -v*.75)], False, 1.), 3.6, uc=.3, ucb=.3) for k in range(4)]
        c.yaldizli(egri([(-20, -150), (0, -196), (20, -150), (0, -126)], True, .8), w=5); c.konturlu(daire(0, -152, 10), KIRMIZI, 4); c.cz(egri([(0, -190), (10, -250), (44, -300), (86, -312)], False, 1.), 26, SIYAH, uc=.3, ucb=.12); c.cz(egri([(2, -200), (14, -250), (44, -292), (74, -304)], False, 1.), 5, MAVI, uc=.4, ucb=.1)
def H4(t):
    """üçüncü tas; saçlarının arasından bir bilgi ağacı biter; padişahın elleri sarığı ağacın üstüne bastırır"""
    i1 = sz('H04', 'içti', uc=1)
    if t < i1-.35: return H_.H4(t)
    bil = yum_(t, i1, i1+1.0); ag = hat(t, i1+.55, sz('H04', 'Padişah')-.15); kf = sz('H04', 'kendine')-.1; bs_ = hat(t, sz('H04', 'Padişah')-.25, kf); ez = ss(hat(bs_, .52, 1.)); dy = 330*yum_(t, i1+.35, i1+1.7)-90*yum_(t, kf+.2, kf+1.2); a, b, o = Cam(), Cam(), Cam(); g = np.random.default_rng(6); zemin(a, '0C2A3A', '0B4A3E'); [yildiz(a, g.uniform(0, W), g.uniform(0, H), 6, i, (.5, 1., .72) if i % 3 == 0 else ALTIN) for i in range(70)]; tit = 7*math.exp(-max(0, t-kf)*8)*(t > kf); SB = 461+dy-330
    def adam(b, yeni):
        with b.yer(0, dy):
            ic = 1-yum_(t, i1, i1+.4); y = kar(590, 462, ic); iner = yum_(t, i1+.5, i1+1.1); insan(b, 960, 1220, 1.42, 1, 'camsabv' if yeni else 'camsab', 'yeni' if yeni else 'camsab', don=0., kafa_=dict(sakal=.42, gul=0., kas=.8*bil*(1-ez), kirp=.92*ic if bil < .1 else (1. if 0 < t-kf+.02 < .2 or 0 < t-i1-2.0 < .13 else 0.), goz_r='altin' if bil > .3 else None, bak=(0, -.9*ag*(1-ez)+.35*ez)), kollar=[] if iner < .98 else [dict(P=[(-92, -420), (-170, -300), (-120, -200)], el_poz='tut'), dict(P=[(92, -420), (170, -300), (120, -200)], el_poz='tut')])
            if iner < .98: tas_(b, 960, y+40+420*iner, 1.2, ALTIN, 0., 0., R('C01A1E')) if ic < .5 else tas_alt(b, 960, 522, 1.26, ic); [kolu(b, [(960+k*140, 650), (960+k*262, 800-100*ic), (960+k*150, y+112+420*iner)], (100, 84, 62), R('2E7F8C'), (R('F4EBD6'), 76, 'dal'), ALTIN, 'tut', .66, False, rot=-k*.55, ayna=k) for k in (1, -1)]
    if ag > 0 and t < kf+.03:                                           # ağaç ve ona dolanan yılan: başın arkasından
        for c in o.T: c.save(); c.translate(960, SB+34); c.scale(1.2*(1+.22*ez), 1.2*max(.06, 1-.94*ez))
        o.allik(0, -330, 520, 'E9AE2B', int(95*ag)); agac(o, 0, 0, 585, 1, ss(ag), t*1.6, 5); m = 0.
        if m > .02: q = ornekle(egri([(-80, 24), (-56, -30), (36, -72), (48, -116), (-34, -158), (-50, -200), (34, -238), (70, -276), (128, -296)], False, 1.), 80); yilancik(o, [tuple(p) for p in q[:max(8, int(80*m))][::6]], 27, ZUMRUT, SARI, dil=1. if (t*1.3) % 1 < .3 else 0.)
        for c in o.T: c.restore()
    adam(b, False); Lb = b.diz()
    if t > kf: b2 = Cam(); adam(b2, True); Lb = karis(b2.diz(), Lb, yayil(yum_(t, kf-.02, kf+.95), 960, SB+170, 1150, 80, 26, 13) if t < kf+1.05 else np.ones((PH, PW), f32))
    f = Cam()
    if bs_ > 0 and t < kf+1.:                                          # sarık ve eller
        yk_ = kar(-420, SB+248, ss(bs_)) if t < kf else SB+248; ck = yum_(t, kf+.12, kf+.7); sarik_(f, 960, yk_, 1.306); [kol2(f, (960+k*(1250), yk_-900), (960+k*(150+260*ck), yk_-180-620*ck), 1.0, k*-1.9, 'tut', -k, (190, 160, 104), KIRMIZI, (SARI, 80, 'cicek'), uctan=False, dirsek=(960+k*700, yk_-560-620*ck)) for k in (1, -1)]
    if t > kf-.45:                                                     # ezilen ağaçtan kaçan yapraklar
        for i in range(22): v = t-kf+.45-g.uniform(0, .4); w = g.uniform(-2.9, -.25); h = g.uniform(420, 900); v > 0 and v < 2 and yaprak(f, 960+math.cos(w)*h*v+20*math.sin(v*6+i), SB+math.sin(w)*h*v*.8+760*v*v, 74, w+v*3+i, (YESIL, ZUMRUT, SARI)[i % 3])
    return dict(L=ust(f.diz(), ust(Lb, ust(o.diz(), bulan(a.diz(), 1.), .5, 12, 16, 18), .4, 8, 12, 14), .5, 10, 14, 16), isik=(.3*math.sin(t), -.25), parlak=1.15+.7*bil*math.exp(-max(0, t-i1-.6)*1.5)+.25*ag*(1-ez), arka=.04, titre=tit)
