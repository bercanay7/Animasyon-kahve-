"""H: üç tas. I: davulun sustuğu an. J: davulcu, camın öbür yanı."""
from s_fg import *
class Kalan(Cam):
    """boyası akmış figür: çizgi kalır, boyanın yerinde çıplak folyo"""
    def dol(s, q, r): Cam.dol(s, q, r) if r in (SIYAH, R('0A070A', 235)) else Cam.yal(s, q, (.80, .82, .84))
    def gecis(s, q, *a): Cam.yal(s, q, (.80, .82, .84))
    def yal(s, q, ton=ALTIN): Cam.yal(s, q, (.80, .82, .84))
    def allik(s, *a): pass
def kazan(c, x, y, s, t, k=0, dolu=1.):
    with c.yer(x, y, s):
        for i in range(7): a = -96+i*32; h = 74+22*math.sin(t*9+i*1.9+k); q = egri([(a-20, 96), (a-13, 96-h*.5), (a+4*math.sin(t*7+i), 96-h), (a+13, 96-h*.45), (a+20, 96)], True, .9); c.konturlu(q, NARC if i % 2 else SARI, 5)
        for i in range(3): c.konturlu(boru([(-130+i*20, 100+i*7), (130-i*14, 92+i*13)], [26, 26]), R('6E4222'), 5)
        q = egri([(-150, -170), (-176, -60), (-120, 40), (0, 66), (120, 40), (176, -60), (150, -170)], True, .8); c.konturlu(q, R('2A2430'), 8); c.cz(egri([(-160, -96), (0, -70), (160, -96)], False, 1.), 7, R('6A5E78'), uc=.6, ucb=.6)
        for s_ in (1, -1): c.cz(oval(s_*170, -110, 22, 28), 10, SARI, uc=1, ucb=1); c.cz(oval(s_*170, -110, 22, 28), 4, uc=1, ucb=1)
        c.yaldizli(oval(0, -170, 166, 36), w=7); c.konturlu(oval(0, -168, 142, 26), R('C01A1E'), 5); [c.konturlu(oval(-90+i*36+6*math.sin(t*3+i), -168+8*math.sin(i*2.1), 11*abs(math.sin(t*2.6+i*1.3)), 7*abs(math.sin(t*2.6+i*1.3))), R('E8574F'), 3) for i in range(6)]
class Buhar(Cam):
    """yalnız çizgisi kalan, ak dumandan yüz"""
    def dol(s, q, r): r == TEN and Cam.dol(s, q, R('F4EBD6', 70))
    def gecis(s, *a): pass
    def yal(s, q, ton=ALTIN): Cam.dol(s, q, R('F4EBD6', 46))
    def allik(s, *a): pass
    def cz(s, q, w=6., r=SIYAH, *a, **k): o = dict(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=max(2.4, w*.8), StrokeCap=skia.Paint.kRound_Cap); s.B.drawPath(q, skia.Paint(Color=R('F4EBD6', 225), **o))
@bellek
def avlu():
    c = Cam(2300, 1240); c.gecis(kutu(0, 0, 2300, 1240), (0, 0), (0, 1240), R('3A1028'), R('A3341E')); g = np.random.default_rng(7)
    for i in range(60): yildiz(c, g.uniform(0, 2300), g.uniform(0, 420), float(g.choice([4, 6, 9])), i)
    for i in range(7): x = 160+i*330; k = birles(kutu(x-105, 470, x+105, 880), daire(x, 470, 105)); c.konturlu(kutu(x-165, 330, x+165, 880), R('C98A4A') if i % 2 else R('B8743A'), 8); c.konturlu(k, R('2A0E1E'), 8); c.cz(birles(kutu(x-122, 470, x+122, 880), daire(x, 470, 122)), 7, SARI, uc=1, ucb=1)
    for i in range(24): x = i*100; c.konturlu(cok([(x, 0), (x+100, 0), (x+50, 92)]), (KIRMIZI, SARI, YESIL, MAVI)[i % 4], 5)
    c.cz(cok([(-20, 2), (2320, 2)], False), 10); c.konturlu(kutu(-20, 880, 2320, 1260), R('6E3A1E'), 8); return c.levha()
def H1(t):
    """kırmızı çekilir, kazanlara dolar"""
    a0 = B['H']; u = hat(t, a0, Z['H02'][0]-.4); a, b = Cam(), Cam(); z = 1.10-.08*ss(u)
    with kam(a, 960, 560, z, .8): a.koy(avlu(), -190, -40)
    with kam(b, 960, 560, z):
        for k, x in enumerate((400, 960, 1520)): kazan(b, x, 890, 1.12 if k == 1 else .98, t, k); duman(b, x, 690, t+k*.7, 6, boy=420)
        for i, (x, tp, ky) in enumerate(((180, 'oduncu1', 'oduncu1'), (1750, 'oduncu3', 'tellal'))): insan(b, x, 1130, .92, 1 if i == 0 else -1, tp, ky, don=.5, kafa_=dict(gul=1.3, agiz=.3*abs(math.sin(t*5+i)), kas=.5), kollar=[dict(P=[(92, -420), (180, -340), (215+30*math.sin(t*3+i), -270)], el_poz='tut')])
        kz = lambda g: esnek(hat(t, g, g+.45), 1.5); g_k = sz('H01', 'düğün')-.35
        for k, (x, y) in enumerate(((400, 720), (960, 695), (1520, 720))):   # düğün çorbası: kazandan ne çıktığını resim söyler
            v = kz(g_k+k*.42); sal = math.sin(t*2.4+k*2); ys = y+6*sal
            if v <= .02: continue
            with b.icinde(kutu(x-330, y-330, x+330, y+(12 if k == 1 else 250))), b.yer(0, 150*(1-v)):
                if k == 0: orgu(b, [(x-60, ys+60), (x-52, ys-46), (x+18, ys-92), (x+96, ys-40), (x+128, ys+40), (x+126, ys+96)], 30, 11, 0., True, [(0, 30), (1, 25)])
                elif k == 1: tac_(b, x, ys-44, .62, .16*sal)
                else: [para(b, x-110+q*24, ys-30+58*math.sin(q/10*math.pi)*(1 if q > 0 else 0)+(20 if 0 < q < 10 else 0), 15) for q in range(11)]; [para(b, x-96+q*27, ys-34+30*math.sin(q/8*math.pi), 12) for q in range(9)]
            if k != 1:                                                 # önde kalan çorba dudağı
                with b.yer(x, 890, .98): b.konturlu(egri([(-126, -166), (-60, -151), (0, -147), (60, -151), (126, -166), (60, -140), (0, -136), (-60, -140)], True, 1.), R('C01A1E'), 4) if k == 2 else None
    L = ust(b.diz(), bulan(a.diz(), 1.5), .5, 12, 16, 18); v = gir(hat(t, a0+.05, a0+1.9)); by = yum_(t, g_k+.7, g_k+1.5)*(1-yum_(t, Z['H02'][0]-.5, Z['H02'][0]-.15))
    if by > .02:                                                       # üç buhar birleşir, bir an onun yüzü
        d_ = Buhar(); yuz(d_, 960, 340, .80, t, tac=False, kolye=False, kirp=1., sal=1.5*math.sin(t*2)); q = bulan(d_.diz(), 1.6)[0]; X, Y_ = izgara(); q = cv2.remap(q, ((X+9*np.sin(Y_/46+t*3)+5*np.sin(Y_/19-t*4))*OLC).astype(f32), (Y_*OLC).astype(f32), cv2.INTER_LINEAR); L = ust((q*f32(.62*by), q*0), L)
    if v < 1:
        X, Y_ = izgara(); d = np.minimum(np.minimum(np.hypot(X-400, (Y_-700)*1.5), np.hypot(X-960, (Y_-690)*1.5)), np.hypot(X-1520, (Y_-700)*1.5)); r = kar(1150, -20, v); m = np.clip((r-d+gurultu(31, 40)*22)/12+.5, 0, 1); k = Cam(); zemin(k, 'C01A1E', 'B3161C'); L = karis(k.diz(), L, m)
    return dict(L=L, isik=(.25*math.sin(t*2), -.2), parlak=1.15, arka=.04)
def H2(t):
    """vezir içer; boyası akar, geriye çizgisi kalır"""
    a0 = Z['H02'][0]-.4; i0 = sz('H02', 'Vezir')-.1; i1 = sz('H02', 'içti', uc=1); s0 = i1+.25; e = Z['H03'][0]-.35; ak = yum_(t, s0, s0+2.0); a = Cam(); z = 1.+.04*hat(t, a0, e); a.koy(avlu(), -190, -40)
    if t < i0:                                                          # Camsab tası uzatır; eli bir an durur
        c = Cam(); u = hat(t, a0, i0); g = gir(hat(t, a0+.25, a0+.85))*.55+.45*yum_(t, a0+1.25, i0-.12); tx = kar(760, 1130, g)
        with kam(c, 960, 560, 1.03+.03*u):
            insan(c, 1500, 1190, 1.28, -1, 'vezir', 'vezir', don=.55, kafa_=dict(gul=1.2, kas=-.6, bak=(.7, .35)), kollar=[dict(P=[(-92, -420), (-150, -300), (-60, -240)], el_poz='tut')]); insan(c, 430, 1190, 1.24, 1, 'camsab', 'camsab', don=.45, kafa_=dict(sakal=.42, kas=.5, gul=-.5, bak=(kar(.8, -.35, yum_(t, a0+.8, a0+1.0)*(1-yum_(t, a0+1.3, a0+1.5))), .2)), kollar=[dict(P=[(-92, -420), (-150, -300), (-90, -210)], el_poz='tut')])
            tas_(c, tx, 640, .95, ALTIN, 1., 0., R('C01A1E')); kolu(c, [(535, 690), (640+.35*(tx-760), 800), (tx-120, 700)], (96, 80, 60), R('2E7F8C'), (R('F4EBD6'), 68, 'dal'), ALTIN, 'tut', .62, False, rot=1.1); kolu(c, [(1390, 690), (1330, 800), (kar(1420, 1262, yum_(t, a0+1.0, i0)), kar(760, 690, yum_(t, a0+1.0, i0)))], (98, 82, 62), MOR, (R('9A5A92'), 80, 'baklava'), ALTIN, 'uzan', .62, False, rot=-1.2, ayna=-1)
        return dict(L=ust(c.diz(), bulan(a.diz(), 2.2), .5, 12, 16, 18), isik=(.3*math.sin(t*1.2), -.2), parlak=1.1, arka=.03)
    def ciz(c):
        with kam(c, 960, 560, z):
            ic = yum_(t, i0, i0+.4)*(1-yum_(t, i1, i1+.35)); don_ = 9*math.sin(t*30)*(s0 < t < s0+.8); insan(c, 960+don_, 1210, 1.42, 1, 'vezir', 'vezir', don=.05, egik=0., kafa_=dict(gul=1.3*(1-yum_(t, s0-.1, s0+.3)), kas=kar(-.7, 1., yum_(t, s0-.1, s0+.3)), kirp=.95*ic, bak=(0, .0)), kollar=[]); y = kar(600, 452, ic)
            [kolu(c, [(960+k*140, 640), (960+k*(250+40*ic), 810-70*ic), (960+k*(150-6*ic), y+(104-46*ic))], (100, 84, 62), MOR, (R('9A5A92'), 80, 'baklava'), ALTIN, 'tut', .66, False, rot=-k*(.55-.25*ic), ayna=k) for k in (1, -1)] if ic < .5 else None
            tas_(c, 960+don_, y+30, 1.25, ALTIN, 1. if t < i1 else 0., 0., R('C01A1E')) if ic < .5 else tas_alt(c, 960, 508, 1.28, ic)
            [kolu(c, [(960+k*140, 640), (960+k*(250+40*ic), 810-70*ic), (960+k*(150-6*ic), y+(104-46*ic))], (100, 84, 62), MOR, (R('9A5A92'), 80, 'baklava'), ALTIN, 'tut', .66, False, rot=-k*(.55-.25*ic), ayna=k) for k in (1, -1)] if ic >= .5 else None
    b = Cam(); ciz(b); L = b.diz()
    if ak > 0:
        k = Kalan(); ciz(k); K = k.diz(); X, Y_ = izgara(); w = gurultu(71, 9, 400)*70+gurultu(72, 40)*26; m = np.clip((kar(-160, 1300, ak)-Y_+w)/16+.5, 0, 1); L = karis(K, L, m)
        c = Cam(); g = np.random.default_rng(4)                       # akan boya
        for i in range(26): x = 960+g.normal(0, 190); y0 = g.uniform(150, 900); s = max(0, t-s0-g.uniform(0, 1.2)); y1 = y0+30*s+240*s*s; s > 0 and y1 < 1300 and c.dol(boru([(x, max(y0, y1-190)), (x+3, (max(y0, y1-190)+y1)/2), (x, y1)], [8, 13, 20]), (MOR, R('9A5A92'), MOR, SIYAH, TEN)[i % 5])
        L = ust(c.diz(), L)
        yo = yum_(t, s0+2.4, e); L = tuple(q*(1-.75*yo) for q in L)
    return dict(L=ust(L, bulan(a.diz(), 2.2), .5*(1-.6*ak), 12, 16, 18), isik=(.3*math.sin(t*1.2), -.2), parlak=1.1+.5*ak, arka=.03)
def H3(t):
    """tül açılır, padişahın yüzüne renk gelir"""
    a0 = Z['H03'][0]-.35; i1 = sz('H03', 'içti', uc=1); rk = yum_(t, i1, i1+1.1); ac = yum_(t, a0, a0+.9); a, b = Cam(), Cam(); z = 1.12+.08*hat(t, a0, Z['H04'][0]); f = lambda p, q: tuple(int(kar(x, y, rk)) for x, y in zip(p, q)); ten = skia.Color(*f((176, 190, 150), (239, 196, 156)))
    with kam(a, 960, 480, z, .8): a.koy(oda(), -90, -60)
    with kam(b, 960, 480, z):
        b.dol(kutu(352, 130, 1568, 830), R('2A0A18')); b.allik(960, 480, 520, 'E9AE2B', 90+int(110*rk))
        with b.icinde(kutu(352, 60, 1568, 830)):
            kaftan(b, 960, 520, 520, en=(210, 330), r=KIRMIZI, desen=(SARI, 84, 'cicek'), ic=AK, kusak=None, w=8); b.konturlu(egri([(915, 470), (1005, 470), (1015, 520), (960, 545), (905, 520)], True, .7), ten, 6); ic = yum_(t, a0+.9, a0+1.25)*(1-yum_(t, i1, i1+.35)); kafa(b, 960, 350, 1.32, 0, .03*math.sin(t*2)*(1-rk), 1, 'padisah', ten=ten, gul=kar(-1.2, 1.4, rk), kas=kar(.9, .2, rk), kirp=kar(.55, 0., rk) if ic < .5 else .9, bak=(0, .2*(1-rk)))
            y = kar(640, 452, ic); tas_(b, 960, y, .85, ALTIN, 1. if t < i1 else 0., 0., R('C01A1E')) if ic < .5 else tas_alt(b, 960, 474, .92, ic); [kolu(b, [(960+k*170, 610), (960+k*290, 690), (960+k*105, y+44)], (84, 70, 52), KIRMIZI, (SARI, 60, 'cicek'), ALTIN, 'tut', .5, False, rot=-k*.55, ayna=k, ten=ten) for k in (1, -1)]
            b.konturlu(egri([(330, 850), (380, 730), (700, 690), (960, 720), (1220, 690), (1540, 730), (1590, 850)], True, .8), R('1E5A5E'), 8); [cicek(b, 420+i*120, 785+14*(i % 2), 26, SARI, KIRMIZI, 5, i) for i in range(10)]
        perde(b, t, ac); karyola(b)
    return dict(L=ust(b.diz(), bulan(a.diz(), 1.2), .5, 12, 18, 20), isik=(-.2+.4*rk, -.25), parlak=1.+.35*rk, goz=(960, 460, 1050, .5+.2*rk))
def H4(t):
    """üçüncü tas: gözleri altına döner, otlar ona eğilir; vezirin kaftanı omzuna iner"""
    a0 = Z['H04'][0]-.35; i1 = sz('H04', 'içti', uc=1); bil = yum_(t, i1, i1+1.0); kf = sz('H04', 'kendine')-.35; kv = gir(hat(t, kf, kf+.7)); a, b = Cam(), Cam(); z = 1.02+.03*hat(t, a0, Z['H05'][0]); zemin(a, '0C2A3A', '0B4A3E'); g = np.random.default_rng(6); [yildiz(a, g.uniform(0, W), g.uniform(0, H), 6, i) for i in range(50)]
    u = yum_(t, i1+.15, i1+2.6)
    with kam(a, 960, 540, z): [dal(a, [(960+s*(x+260), 1130), (960+s*(x+330), 900), (960+s*(x+200), 700), (960+s*(x+230), 520), (960+s*(x+90), 420)], min(1., u*1.2-.08*i), w=13, yL=104, cic=r, cr=52, faz=t+i) for s in (1, -1) for i, (x, r) in enumerate(((60, AK), (300, PEMBE), (520, NARC)))]
    def adam(b, yeni):
        with kam(b, 960, 540, z):
            ic = 1-yum_(t, i1, i1+.4); y = kar(590, 462, ic); iner = yum_(t, kf-.55, kf-.05); insan(b, 960, 1220, 1.42, 1, 'camsabv' if yeni else 'camsab', 'yeni' if yeni else 'camsab', don=0., kafa_=dict(sakal=.42, gul=0., kas=.6*bil, kirp=.92*ic if bil < .1 else (1. if 0 < t-kf-1.6 < .13 else 0.), goz_r='altin' if bil > .3 else None, bak=(0, .0)), kollar=[] if iner < .98 else [dict(P=[(-92, -420), (-170, -300), (-120, -200)], el_poz='tut'), dict(P=[(92, -420), (170, -300), (120, -200)], el_poz='tut')])
            if iner < .98: tas_(b, 960, y+40+420*iner, 1.2, ALTIN, 0., 0., R('C01A1E')) if ic < .5 else tas_alt(b, 960, 522, 1.26, ic); [kolu(b, [(960+k*140, 650), (960+k*262, 800-100*ic), (960+k*150, y+112+420*iner)], (100, 84, 62), R('2E7F8C'), (R('F4EBD6'), 76, 'dal'), ALTIN, 'tut', .66, False, rot=-k*.55, ayna=k) for k in (1, -1)]
    if t < i1-.35:                                                      # tasın içi: yüzü kırmızının üstünde
        c = Cam(); c.dol(kutu(-10, -10, W+10, H+10), R('123A44')); [cicek(c, x, y, 34, R('1F5A60'), R('2E7F7F'), 6, x) for x in range(60, 1920, 190) for y in range(60, 1080, 180)]; u0 = hat(t, a0, i1-.35); r = 392+26*u0; X, Y_ = 960, 540; c.dol(daire(X+16, Y_+26, r+34), R('06141A', 130)); c.yaldizli(daire(X, Y_, r+34), w=11); q = daire(X, Y_, r-14); c.dol(q, R('B3161C'))
        with c.icinde(q):
            c.allik(X-90, Y_-120, 360, 'F0685E', 120); kafa(c, X+6*math.sin(t*3), Y_+60+5*math.sin(t*2.3), 1.95+.1*u0, 0., .03*math.sin(t*2), 1, 'camsab', sakal=.42, kas=.8, bak=(0, .1), ten=R('E0705A')); c.dol(q, R('A81218', 118)); [c.cz(oval(X, Y_, (60+k*110+90*((t*.9) % 1)), (60+k*110+90*((t*.9) % 1))), 5, R('F08A7E', int(150*(1-((t*.9) % 1)*(k == 3)))), uc=1, ucb=1) for k in range(4)]
        c.cz(q, 9); [kolu(c, [(X+k*1040, 1120), (X+k*820, 860), (X+k*(r+120), Y_+150)], (200, 170, 118), R('2E7F8C'), (R('F4EBD6'), 90, 'dal'), ALTIN, 'tut', 1.35, False, rot=-k*1.15, ayna=k) for k in (1, -1)]
        return dict(L=c.diz(), isik=(-.3+.5*u0, -.2), parlak=1.2, arka=.0)
    adam(b, False); Lb = b.diz()
    if kv > 0: b2 = Cam(); adam(b2, True); Lb = karis(b2.diz(), Lb, yayil(yum_(t, kf, kf+1.15), 960, 690, 900, 80, 26, 13))
    return dict(L=ust(Lb, bulan(a.diz(), 1.), .5, 12, 16, 18), isik=(.3*math.sin(t), -.25), parlak=1.15+.7*bil*math.exp(-max(0, t-i1-.6)*1.5), arka=.04, titre=6*math.exp(-abs(t-kf-.7)*9))
def H5(t):
    """herkes muradına erdi: koca salonda tek başına, ellerine bakar"""
    a0 = Z['H05'][0]-.35; u = yum_(t, a0, B['I']); a, b = Cam(), Cam(); z = kar(1.55, 1.0, u)
    with kam(a, 960, kar(640, 540, u), z): a.koy(oda(), -90, -60)
    with kam(b, 960, kar(640, 540, u), z):
        b.dol(oval(960, 985, 150, 22), R('0A060A', 150)); insan(b, 960, 985, .62, 1, 'camsabv', 'yeni', don=0., egik=0., kafa_=dict(goz_r='altin', sakal=.42, bak=(0, 1.), kirp=.25, kas=.8, gul=-.9), kollar=[dict(P=[(-92, -420), (-180, -300), (-64, -270)], el_poz='uzan', avuc=True, rot=-.25), dict(P=[(92, -420), (180, -300), (64, -270)], el_poz='uzan', avuc=True, rot=.25, ayna=-1)])
    return dict(L=ust(b.diz(), kis(a.diz(), 1.-.45*u), .5, 10, 12, 14), isik=(.0, -.2), parlak=.95, goz=(960, 700, kar(900, 430, u), .22), cam=.7)
# ---- I
DIP0 = Z['I01'][1]+.15
def I1(t):
    """avuçta pul; damlayan boya"""
    a0 = B['I']; v = gir(hat(t, a0+.05, a0+.8)); pu = hat(t, a0+1.0, sz('I01', 'Yanılmış')+.1); c = Cam(); zemin(c, '180C20', '100A16'); d = 4*math.sin(t*1.1)
    for s in (1, -1): Y_ = kar(1500, 560, v)+d*s; kol2(c, (960-s*560, Y_+1000), (960-s*330, Y_), 2.7, s*.10, 'uzan', s, (330, 290, 236), MOR, (R('9A5A92'), 120, 'baklava'), avuc=True, uctan=False, dirsek=(960-s*440, Y_+720), pul=pu)
    dm = sz('I01', 'Yanılmış', uc=1)-.25
    if t > dm: k = t-dm; y = 668+90*k+620*k*k; c.dol(boru([(636, 640), (640, (650+y)/2), (648, max(662, y))], [16, 12, 22]), R('C01A1E')); c.dol(oval(636, 640, 17, 11), R('C01A1E')); c.cz(cok([(638, 652), (646, max(664, y-10))], False), 3, R('F0685E'))
    return dict(L=c.diz(), isik=(-.3+.4*hat(t, a0, a0+4), -.1), parlak=1.2, goz=(960, 600, 980, .35), arka=0.)
def I2(t):
    """boya toprağın katlarından iner; dipte, davulla titreyen gergin bir çizgi"""
    a0 = Z['I01b'][0]-.55; a1 = Z['I02'][0]; u = yum_(t, a0, a1+.2); cy = kar(760, 2050, u); c = Cam(); n = nabiz(t, 4.)
    with kam(c, 960, cy, 1.1):
        c.koy(kesit(), -240, 0); c.dol(kutu(-300, 2180, 2300, 3400), R('08060A')); [sarmal(c, x, y, s, i, 0.) for x, y, s, i in UYKU]; y1 = kar(700, 2180, yum_(t, a0+.05, a1+.1)); q = egri([(648, 300), (650, 640), (790, 860), (850, 1080), (1020, 1330), (915, 1580), (1000, 1830), (945, 2010), (958, 2180)], False, 1.); p, uc = parca(q, 0, max(.05, (y1-300)/1880)); son_ = ornekle(p, 90); c.dol(boru(son_, [15, 10, 13, 9, 14, 10, 13], 90), R('C01A1E')); c.cz(cok(son_, False), 3, R('F0685E'), uc=1, ucb=1); [c.dol(boru([(uc[0], uc[1]-14), (uc[0]+dx*.45+4*math.sin(t*5+dx), uc[1]+dy*.5), (uc[0]+dx, uc[1]+dy)], [9, 6, 2.4]), R('C01A1E')) for dx, dy in ((0, 46), (-34, 30), (30, 34), (-58, 8), (52, 12)) if uc[1]+dy < 2180]; go = yum_(t, a1, a1+1.5); dl = lambda x: 64*n*math.sin((x-960)*.017+t*46)*math.exp(-((x-960)/620)**2); go > 0 and c.dol(cok([(958+x*go, 2174+dl(958+x*go)) for x in range(-170, 176, 14)]+[(958+x*go, 2174-13*math.cos(x/170*math.pi/2)+dl(958+x*go)) for x in range(170, -176, -14)]), R('C01A1E'))
        P = [(x, 2180+64*n*math.sin((x-960)*.017+t*46)*math.exp(-((x-960)/620)**2)) for x in range(-300, 2300, 16)]; c.yal(boru(P, [6, 7, 6], 160), (1., .84, .44))
    return dict(L=kis(c.diz(), kar(.9, .62, u)), isik=(.0, -.05), parlak=1.15+.5*n, arka=-.05, goz=(960, 620, 1050, .4))
@bellek
def halkakat(v):
    """kuyunun derininde bir kat: içe bakan yılanlar. Gövde ve göz ayrı levha"""
    g = np.random.default_rng(60+v); c, e = Cam(2000, 2000, .8), Cam(2000, 2000, .8); q = skia.Path(); q.addRect(skia.Rect(-50, -50, 2050, 2050)); q.addCircle(1000, 1000, 520+20*v); q.setFillType(skia.PathFillType.kEvenOdd); c.dol(q, (R('241530'), R('2C1622'), R('16202E'))[v]); c.cz(egri([(1000+(520+20*v+g.normal(0, 14))*math.cos(a), 1000+(520+20*v+g.normal(0, 14))*math.sin(a)) for a in np.arange(26)*2*math.pi/26], True, 1.), 16)
    G = []
    for sr, (R1, n) in enumerate(((905, 22), (720, 17), (560, 13))):
        for i in range(n): G.append((R1+g.normal(0, 22), (i+.5*(sr % 2)+g.normal(0, .12))*2*math.pi/n, g.uniform(1.5, 1.9), int(g.integers(0, 6)), g.random() < .5))
    for R1, a, s, i, f in G:
        x, y = 1000+R1*math.cos(a), 1000+R1*math.sin(a); r, r2 = RK[i]
        with c.yer(x, y, s, a+math.pi, 1), e.yer(x, y, s, a+math.pi, 1):
            k = 1 if f else -1; P = [(-150, k*70), (-96, k*52), (-70, k*8), (-104, -k*34), (-60, -k*52), (-18, -k*22), (10, k*6), (46, 0)]; yilancik(c, P, 30, r, r2, goz=0., bak=0.)
            with e.yer(46, 0, 30*.92/20, 0.): o = oval(8, -4, 8.2, 8.2); e.yal(o, (1., .90, .48)); e.cz(o, 2.2); e.dol(oval(8.6, -4, 1.9, 6.6), SIYAH)
    dk = skia.Path(); dk.addRect(skia.Rect(0, 0, 2000, 2000)); c.B.drawPath(dk, skia.Paint(Color=R('060408', 92), BlendMode=skia.BlendMode.kSrcATop)); c.Y.drawPath(dk, skia.Paint(Color=R('000000', 92), BlendMode=skia.BlendMode.kSrcATop)); return c.levha(), e.levha()
UYAN = [(4, .15), (3, .5), (2, .85), (1, 1.15), (0, 1.4)]
def yilan_yuz(c, x, y, s, r, r2, goz=1., t=0.):
    """karanlıktan bize gelen yılan: önden baş, arkada incelen gövde"""
    with c.yer(x, y, s):
        P = [(30*math.sin(i*1.2+t*1.4)*(i/6), 40+i*46) for i in range(7)]; govde(c, Omurga(P[::-1], [(0, 20), (.6, 44), (1, 52)], 120), 26, 4, paleti=(ZUMRUT, R('0E6A50')), karin=False)
        q = egri([(0, -104), (40, -94), (76, -64), (92, -22), (96, 20), (84, 60), (52, 90), (0, 102), (-52, 90), (-84, 60), (-96, 20), (-92, -22), (-76, -64), (-40, -94)], True, 1.); c.konturlu(q, R('0A4236'), 7)
        with c.icinde(q):
            for j in range(12):
                for i in range(-5, 6): a, b = i*20+(10 if j % 2 else 0), -106+j*15; p = egri([(a, b-9), (a+10.5, b), (a, b+13), (a-10.5, b)], True, .9); (c.yal(p) if (abs(i) <= 1 and j % 3 == 0) or (i*3+j) % 11 == 0 else c.dol(p, (r, R('0E6A50'), YESIL)[(i+j) % 3])); c.cz(p, 2.8)
        for k in (1, -1):
            o_ = egri([(k*32, -14), (k*42, -14-24*goz), (k*60, -14-28*goz), (k*78, -14-14*goz), (k*76, -14+13*goz), (k*56, -14+20*goz), (k*39, -14+13*goz)], True, 1.); c.dol(egri([(k*24, -12), (k*40, -48), (k*64, -52), (k*88, -30), (k*82, 8), (k*56, 16), (k*34, 8)], True, 1.), SIYAH)
            if goz > .06: c.yal(o_, (1., .88, .45)); c.cz(o_, 3.5); c.dol(kesis(oval(k*57, -17, 4.6, 24), o_), SIYAH); c.dol(daire(k*49, -26, 4.5), AK)
            else: c.cz(egri([(k*32, -10), (k*56, 0), (k*80, -14)], False, 1.), 4.5, SARI)
            c.cz(egri([(k*20, -40), (k*46, -60), (k*78, -52), (k*98, -26)], False, 1.), 9, R('07281F'), uc=.5, ucb=.2)
        c.cz(egri([(-88, 40), (-60, 64), (-24, 72), (0, 66), (24, 72), (60, 64), (88, 40)], False, 1.), 6.5, uc=.3, ucb=.3); [c.dol(oval(k*17, 40, 6, 4.5), SIYAH) for k in (1, -1)]; tt = (t*1.1) % 1; goz > .5 and tt < .3 and (c.cz(egri([(0, 64), (2, 100), (-16, 132)], False, 1.), 5, KIRMIZI), c.cz(egri([(2, 100), (18, 132)], False, 1.), 4, KIRMIZI))
def I3(t):
    """davul susar. Karanlıkta bir göz. Sonra binlercesi. Kuyunun dibine dalış. Davul yeniden vurur"""
    s0, s1, dn = SUS, AN['uyan'], DON; c = Cam(); zemin(c, '060408', '060408'); d = 6.2*yum_(t, s1+.3, s1+5.6)+.55*yum_(t, s1+5.2, dn)*1.; n = nabiz(t, 4.); fr = max(0, min(1, (t-s1)/.4))
    if t < s1+.35:                                                     # çizgi, sonra tek tek gözler
        P = [(x, 662+64*n*math.sin((x-960)*.017+t*46)*math.exp(-((x-960)/620)**2)) for x in range(-300, 2300, 16)]; k = 1-yum_(t, s0+.1, s0+.75); k > .02 and c.yal(boru(P, [6*k, 7*k, 6*k], 160), (1., .84, .44))
        for i, (x, y, r, g) in enumerate(((960, 560, 118, s0+.80), (560, 640, 64, s0+1.55), (1380, 470, 74, s0+1.80), (1150, 800, 50, s0+2.0), (330, 330, 46, s0+2.12), (1640, 760, 58, s0+2.2), (760, 300, 40, s0+2.26), (1500, 220, 40, s0+2.3), (240, 860, 52, s0+2.34), (900, 920, 44, s0+2.36))):
            v = gir(hat(t, g, g+.34))
            if v > 0: q = kesis(daire(x, y, r), egri([(x-r*1.5, y), (x, y-r*1.25*v), (x+r*1.5, y), (x, y+r*1.25*v)], True, 1.)); c.yal(q, (1., .84, .40)); c.cz(q, max(3, r*.07)); c.dol(kesis(oval(x, y, r*kar(.34, .16, v), r*.93), q), SIYAH)
        L = c.diz()
        if t < s1: return dict(L=L, isik=(.05, -.05), parlak=1.05, vin=.6, cam=.35*(t < s0), altta=1., don=t >= s0)
    k = Cam(); zemin(k, '060408', '060408'); kap = lambda i: gir(hat(t, dn+.55+i*.16, dn+1.0+i*.16)); yuks = yum_(t, s1+5.4, dn-.05)*(1-yum_(t, dn, dn+1.4)); r_ = max(0., 1-abs(t-dn)*3)
    for i in range(11, -1, -1):
        z = i-d
        if z < -.62 or z > 7.5: continue
        s = 1.12/(z+.95)*(1+.10*yuks); al = min(1., max(0., (z+.60)/.14)); ro = i*1.7+.05*math.sin(t*.5+i)+.16*yuks*math.sin(t*2+i); Lk, Le = halkakat(i % 3); X, Y_ = 960+14*math.sin(i*2.1)*z*s, 540+10*math.cos(i*1.7)*z*s-40*yuks*s
        z < 1.4 and k.koy(Lk, X, Y_, s*1.72, ro+.5, 1, al, 1000, 1000); k.koy(Lk, X, Y_, s, ro, 1, al, 1000, 1000); kr = min(.93, .10+.125*max(0, z)); dk = skia.Path(); dk.addRect(skia.Rect(-10, -10, W+10, H+10)); k.B.drawPath(dk, skia.Paint(Color=R('060408', int(255*kr*al)))); k.Y.drawPath(dk, skia.Paint(BlendMode=skia.BlendMode.kDstOut, Alpha=int(255*kr*al)))
        ac = hat(t, s1-.1+.20*max(0, i-2)*0+.12*i, s1+.25+.12*i)*(1-kap(max(0, z))); ac > 0 and k.koy(Le, X, Y_, s, ro, 1, al*ac, 1000, 1000)
    gel = yum_(t, s1+4.6, dn-.02)*(1-yum_(t, dn+1.0, dn+2.6))
    if gel > .02:
        kp_ = 1-yum_(t, dn+.25, dn+.7); q_ = Cam(); s_ = kar(.25, 3.3, gel**1.6); yy = 560+30*math.sin(t*1.3)*(t < dn); yilan_yuz(q_, 960+34*math.sin(t*.9)*(t < dn), yy, s_, ZUMRUT, SARI, kp_, t); L2 = ust(q_.diz(), k.diz(), .75, 0, 20, 30)
    else: L2 = k.diz()
    L = L2 if t >= s1+.35 else karis(L2, L, np.full((PH, PW), f32(fr), f32)); e6, e7 = Z['EL6'], Z['EL7']; kk = yum_(t, e6[0]-.6, e6[0])
    if kk > 0:
        L = karis(dugun_alti(t), L, yayil(kk, 960, 1080, 1500, 90, 30, 6)); y = Cam(); g1 = 1-yum_(t, e7[0]-.45, e7[0]-.1)
        if g1 > 0: el_yaz(y, YZ6, hat(t, e6[0], e6[1]-.9), 14)
        ya = y.diz(); ya = tuple(q*g1 for q in ya); y2 = Cam(); el_yaz(y2, YZ7, hat(t, e7[0], e7[1]-1.1), 17); L = ust(ust(y2.diz(), ya), L, .5, 6, 8, 10)
    rm = .5*yuks+1.0*math.exp(-abs(t-dn)*4)*(t >= dn); return dict(L=L, isik=(.3*math.sin(t*.8), -.1+.2*yuks), parlak=1.15+.5*r_, vin=.7, cam=.5, titre=7*rm, don=False, pul_isik=.9*yuks)
YZ6 = dizgi('DAVUL ÇALDIKÇA', 960, 370, 122, tohum=21)+dizgi('DÜĞÜN SÜRÜYOR', 960, 570, 122, tohum=22)+dizgi('SANIYORLAR.', 960, 770, 122, tohum=23)
YZ7 = dizgi('SUSTUĞU GÜN', 960, 500, 140, tohum=24)+dizgi('ŞEHRE ÇIKACAKLAR.', 960, 730, 130, tohum=25)
@bellek
def gece_sehri(yanik):
    """uyuyan şehir; yanik 0..24: ışığı yanan evler"""
    c = Cam(2000, 260); g = np.random.default_rng(12); c.gecis(kutu(0, 0, 2000, 260), (0, 0), (0, 240), R('0A1230'), R('1C2A58')); [yildiz(c, g.uniform(0, 2000), g.uniform(0, 110), 4.5, i) for i in range(26)]; c.yaldizli(daire(1660, 66, 26), GUMUS, 5); sira = g.permutation(24)
    for i in range(24):
        w, h = g.uniform(58, 78), g.uniform(52, 92); x = 40+i*84; r = (R('4A5E9A'), R('5A4E8E'), R('3E6A96'))[i % 3]; k_ = g.random() < .4; ev(c, x, 226, w, h, r, R('2A3468'), R('1A2046'), kubbe=k_, isik=bool(sira[i] < yanik))
    return c.levha()
def dugun_alti(t):
    """üstte uyuyan şehir, altta toprağın içinde davula uyup sallanan yılanlar; 'sustuğu gün' durur, bize dönerler"""
    e7 = Z['EL7']; c, b = Cam(), Cam(); du = yum_(t, e7[0]-.2, e7[0]+.3); cik = yum_(t, e7[0]+1.2, e7[1]-.3); ya = int(24*hat(t, e7[0]+1.6, e7[1]-.4)); n = nabiz(t, 5.)*(1-du); zemin(c, '241430', '100A18'); c.koy(gece_sehri(ya), -40, -18); g = np.random.default_rng(5)
    P = [(x, 208+7*math.sin(x*.009)) for x in range(-40, 2000, 40)]; c.dol(cok(P+[(2000, 262), (-40, 262)]), R('3E2440')); c.cz(cok(P, False), 7, uc=1, ucb=1)
    for i in range(46): x, y = g.uniform(0, W), g.uniform(280, 840); c.cz(egri([(x-26, y), (x, y-7), (x+30, y+4)], False, 1.), 4.5, R('4A2A4E'), uc=.2, ucb=.2)
    for sr, (y0, s0, m, k_) in enumerate(((1035, .50, 23, .55), (1130, .66, 17, 1.))):
        for i in range(m):
            x = (i+.5)*W/m+(18 if sr else 0); r = ((i*7+sr*3) % m)/m; fz = math.sin(math.pi*t/V+(math.pi if i % 2 else 0))*(1-du); dn = hat(du, r*.7, r*.7+.3); L_ = dik((i*5+sr*2) % 6, 'on' if dn > .5 else 'yan', int((t/V*3+i) % 6) if du < .3 else 0); y = y0-26*n*(1 if i % 2 else .4)*k_-cik*(70+60*r)*k_; ex = abs(math.cos(dn*math.pi))
            for q in b.T: q.save(); q.translate(x+13*fz, y); q.rotate(math.degrees(.17*fz)); q.scale(max(.12, ex)*(1 if i % 2 else -1), 1)
            b.koy(L_, 0, 0, s0, mx=100, my=410)
            for q in b.T: q.restore()
    return ust(b.diz(), c.diz(), .4, 0, 10, 14)
# ---- J
def davul_(c, x, y, s, rot, t, r=R('7A1420')):
    """davul, arkadan yandan: iki kasnak, ip ağı"""
    with c.yer(x, y, s, rot):
        q = egri([(-118, -170), (118, -170), (126, 0), (118, 170), (-118, 170), (-126, 0)], True, .4); c.konturlu(q, r, 8); 
        for i in range(8): b = -168+i*42; c.cz(cok([(-112, b), (112, b+21), (-112, b+42)], False), 9, uc=1, ucb=1); c.cz(cok([(-112, b), (112, b+21), (-112, b+42)], False), 4.5, R('E9D9B0'), uc=1, ucb=1)
        n = nabiz(t); c.konturlu(oval(126, 0, 44+5*n, 182), R('EBD9B4'), 8); c.cz(oval(126, 0, 34, 158), 4, R('B99A6A'), uc=1, ucb=1); [c.yaldizli(oval(k*122, 0, 49 if k > 0 else 40, 188), w=6) if False else c.cz(oval(k*122, 0, 48, 188), 13, SARI, uc=1, ucb=1) or c.cz(oval(k*122, 0, 48, 188), 4, uc=1, ucb=1) for k in (1,)]
def davulcu(c, x, y, s, t, kol=0., faz=0., renk=R('5A3A2A'), bas='kasket'):
    """sırtı dönük davulcu; kol: tokmağın vuruşu"""
    with c.yer(x, y, s):
        q = egri([(-52, -470), (-150, -424), (-176, -240), (-190, 60), (190, 60), (176, -240), (150, -424), (52, -470)], True, .7); c.konturlu(q, renk, 8); [c.cz(egri([(k*44, -430), (k*58, -200), (k*64, 50)], False, 1.), 4.5, R('2E1C14'), uc=.3, ucb=.3) for k in (-2, -1, 0, 1, 2)]; c.konturlu(boru([(-120, -440), (0, -250), (150, -60)], [34, 34, 34]), R('8E5A2A'), 6)
        davul_(c, 262, -170, .92, .10, t); a = -.9+1.15*kol; P = [(140, -400), (265, -430+70*(1-kol)), (360+60*(1-kol), -330+40*kol-150*(1-kol))]; hx, hy = P[-1]; c.konturlu(boru([(hx, hy), (hx+40*math.cos(a), hy+30), (398-10*kol+50*(1-kol), -150-190*(1-kol))], [20, 18, 22]), R('A8743A'), 6); c.konturlu(oval(398+50*(1-kol), -142-190*(1-kol), 26, 34), R('8E5A2A'), 6); c.konturlu(boru(P, [84, 70, 54]), renk, 7); el(c, hx+10, hy+6, .56, .62, -1, 'tut', TEN, False, 18, 8.)
        c.konturlu(kutu(-36, -512, 36, -456, 12), TEN, 6); c.konturlu(oval(0, -590, 92, 104), R('8E887C'), 7); [c.cz(egri([(k*17, -600), (k*18, -545), (k*12, -492-abs(k)*-4)], False, 1.), 4.5, R('B9B3A6') if k % 2 else R('5E594F'), uc=.4, ucb=.2) for k in range(-4, 5)]; c.konturlu(egri([(-40, -500), (40, -500), (38, -452), (-38, -452)], True, .5), TEN, 6); [c.konturlu(oval(k*92, -576, 14, 22), TEN, 5) for k in (1, -1)]; 
        if bas == 'kasket': c.konturlu(egri([(-98, -604), (-108, -676), (-50, -724), (40, -726), (108, -680), (98, -604), (0, -586)], True, .9), R('4A5262'), 7); [c.cz(egri([(k*26, -716), (k*40, -660), (k*38, -600)], False, 1.), 4.5, R('343B48'), uc=.4, ucb=.3) for k in (-2, -1, 1, 2)]
        elif bas == 'fes': c.konturlu(egri([(-84, -610), (-68, -724), (68, -724), (84, -610), (0, -594)], True, .5), R('A81E22'), 7); c.cz(egri([(0, -724), (18, -690), (14, -630)], False, 1.), 7, SIYAH, uc=1, ucb=1)
        elif bas == 'sarik': [(lambda q: c.konturlu(q, AK if i % 2 else R('DDD2BC'), 6))(oval((-8, 10, 0)[i], (-694, -654, -616)[i], (84, 104, 106)[i], 30)) for i in range(3)]
        else: c.konturlu(egri([(-92, -604), (-60, -720), (0, -790), (60, -720), (92, -604), (0, -588)], True, .8), R('B9A07A'), 7)
def vurkol(t, faz=0.):
    """tokmak: vuruşa inen, sonra kalkan kol 0..1 (1 = deride)"""
    s = 0.
    for a, b, v in DAVUL:
        if b != 'dum' or a < t-1.2 or a > t+.5: continue
        s = max(s, math.exp(-(t-a)*4.5) if t >= a else max(0., 1-(a-t)/.16)**2)
    return s
YZ8a, YZ8b = dizgi('ARTIK SEN DE', 960, 360, 144, tohum=31)+dizgi('BİLİYORSUN.', 960, 585, 144, tohum=32), dizgi('SÖYLEME.', 960, 812, 150, tohum=33)
CX, CY, CS = 900, 420, .52
def cam_resmi(t, yz=None):
    """filmin camı: A'nın resmi, kırmızı, pul; J'de arkadan ters görünür"""
    c = Cam(); a_zemin(c, 1., t); yuz(c, GOZ_X, GOZ_Y, YSC, t, tac=False, kirp=.95, kolye=False); duvak(c, GOZ_X, GOZ_Y, YSC, 1., t, a=64); akan(c, 6.5, duzey=820); [c.cz(cok([tuple(p) for p in P], False), 5, AK, uc=.8, ucb=.3) for K in (CATLAK, CATLAK2) for P, _, _ in K]; kenar(c, 1., 0., t)
    if yz: c.dol(kutu(-10, -10, W+10, H+10), R('07050A', int(190*yz[1]))); el_yaz(c, YZ8a, yz[0], 20)
    return c.levha()
J_DON = Z['EL8'][0]+2.15
def J1(t):
    """camın arkası: davulcu, bir eli davulda, öbür eli camda. Arkasında karanlığa uzanan başka davulcular"""
    a0 = B['J']; e = Z['EL8']; u = yum_(t, a0, a0+3.6); a, b = Cam(), Cam(); zemin(a, '1A0E12', '0A0608'); z = kar(1.9, 1.0, u)+.05*hat(t, a0+3.6, J_DON); cy = kar(420, 540, u); cx = kar(900, 960, u); yk = yum_(t, J_DON-.75, J_DON); z = kar(z, 2.0, yk); cx, cy = kar(cx, CX, yk), kar(cy, CY, yk); kl = vurkol(t); yz = (hat(t, e[0]+.05, J_DON-.25), yum_(t, e[0]-.6, e[0])) if t > e[0]-.6 else None
    with kam(a, cx, cy, z):
        for j in range(4, 0, -1):
            for s in (1, -1): dx, dy, ds = ((0, 0, 0), (690, 950, .66), (900, 890, .53), (600, 868, .42), (780, 815, .34))[j]; a.koy(davulcu_l(int(kl*5.99), j), 960+s*dx+(30 if s > 0 else -40), dy, ds, 0, s, 1., 420, 800)
        a.dol(kutu(-900, -500, 2900, 1700), R('120A0E', 105))
        w, h = W*CS, H*CS; a.konturlu(kutu(CX-w/2-34, CY-h/2-34, CX+w/2+34, CY+h/2+34, 10), R('6E4222'), 10); [a.yaldizli(daire(CX+i*(w/2+17), CY+j*(h/2+17), 11), w=4) for i in (1, -1) for j in (1, -1)]
        a.koy(cam_resmi(t, yz), CX, CY, CS, 0, -1, 1., W/2, H/2)
    with kam(b, cx, cy, z, 1.12):
        lx, ly = 1560, 300; b.cz(cok([(lx, -400), (lx, ly-60)], False), 6, uc=1, ucb=1); b.allik(lx, ly, 230, 'F2B04A', 110); b.konturlu(egri([(lx-34, ly-58), (lx, ly-84), (lx+34, ly-58)], True, .5), R('6E4222'), 6); b.yaldizli(egri([(lx-30, ly-56), (lx+30, ly-56), (lx+42, ly), (lx+30, ly+56), (lx-30, ly+56), (lx-42, ly)], True, .7), (1., .74, .30), 6); b.konturlu(egri([(lx-13, ly+34), (lx-15, ly+6), (lx+3*math.sin(t*9), ly-32-4*math.sin(t*13)), (lx+15, ly+6), (lx+13, ly+34)], True, 1.), AK, 4, NARC); [b.cz(cok([(lx+q*15, ly-54), (lx+q*20, ly), (lx+q*15, ly+54)], False), 4) for q in (-1, 1)]; b.konturlu(kutu(lx-38, ly+54, lx+38, ly+72, 4), R('6E4222'), 6)
        
        with b.yer(664, 1128+10*kl, 1.16, -.012*kl, -1): davulcu(b, 0, 0, 1., t, kl)
        ey = None
        if t > e[0]-.7:
            uc = _yazi_uc(YZ8a, yz[0] if yz else 0.); hx, hy = CX-(uc[0]-960)*CS, CY+(uc[1]-540)*CS
        else: hx, hy = kar(1190, 1240, .5+.5*math.sin(t*.8)), 560+16*math.sin(t*1.3)
        hx, hy = kar(1215, hx, yum_(t, e[0]-.9, e[0]-.1)), kar(580, hy, yum_(t, e[0]-.9, e[0]-.1))
        rf = kar(-.30, -.05, min(1., max(0., (hx-500)/800))); dx_, dy_ = ((806+hx)/2+60+.10*(hx-806), max(800, (640+hy)/2+250)); kol2(b, (806, 640+10*kl), (hx+10, hy+26), .84, rf, 'firca', 1, (112, 104, 70), R('5A3A2A'), None, None, dirsek=(dx_, dy_)); [b.cz(egri([(dx_-40+q*15, dy_-34+q*3), (dx_-22+q*16, dy_-4), (dx_-30+q*18, dy_+24)], False, 1.), 5, R('2E1C14'), uc=.3, ucb=.3) for q in range(3)]; b.konturlu(boru([(hx+44, hy+128), (hx+14, hy+50), (hx, hy)], [12, 11, 7]), R('A8743A'), 5)
    kr = yum_(t, a0+.1, a0+1.4); return dict(L=ust(b.diz(), a.diz(), .55, -10, 16, 22), isik=(.35, -.25), parlak=1.05, goz=(1050, 430, kar(620, 1000, u), .30), pul=0, catlak=(0., 0.), son_kar=kr, vin=.9, cam=.6)
_UC = {}
def _yazi_uc(S_, u):
    T = [max(18., skia.PathMeasure(yolu(*s), False).getLength()) for s in S_]; k = u*(sum(T)+26*len(T))
    for s, l in zip(S_, T):
        if k <= l+26: m = skia.PathMeasure(yolu(*s), False); p = m.getPosTan(m.getLength()*min(1., max(0., k/l)))[0]; return p.x(), p.y()
        k -= l+26
    return S_[-1][0][-1]
@bellek
def davulcu_l(k, j=1):
    c = Cam(1000, 960, .8)
    with c.yer(420, 800, 1.): davulcu(c, 0, 0, 1., 0., k/5., renk=(0, R('4A4034'), R('3E4A5E'), R('6A3A2A'), R('4E5A3A'))[j], bas=('', 'kasket', 'fes', 'sarik', 'kulah')[j])
    return c.levha()
def J2(t):
    """cam döner: yazı düzelir. Arkada yaşlı yüz; parmağı dudağında"""
    e = Z['EL8']; a1 = Z['J03'][1]+.1; u = gir(hat(t, J_DON-.02, J_DON+.7)); c, s = Cam(), Cam(); y2 = hat(t, J_DON+.45, e[1]-.25); zemin(c, '0A0608', '140A0C'); son = yum_(t, a1-.7, a1+.5)
    with kam(c, 960, 560, 1.08+.03*hat(t, J_DON, a1)):
        c.allik(960, 520, 640, 'E9AE2B', 70); kaftan(c, 960, 1010, 700, en=(360, 520), r=R('5A3A2A'), desen=None, ic=AK, kusak=None, w=9); kafa(c, 960, 560, 2.35, 0, .02*math.sin(t), 1, 'davulcu', bak=(0, .1), kirp=.12 if not 0 < t-Z['J03'][0]-.7 < .13 else 1., kas=.3, gul=.7*yum_(t, Z['J03'][0], Z['J03'][1])); p = yum_(t, J_DON+1.0, J_DON+1.6)*(1-yum_(t, Z['J03'][0]+.45, Z['J03'][0]+.95)); p > .01 and kol2(c, (1560, 1420), (kar(1240, 963, p), kar(1180, 648, p)), 1.18, -.10+.35*(1-p), 'isaret', 1, (190, 160, 104), R('5A3A2A'), None, None, dirsek=(1330, 1230))
    L = kis(c.diz(), kar(.24, .85, yum_(t, Z['J03'][0]-.6, Z['J03'][0]+.1))*(1-son)); k = 1-yum_(t, Z['J03'][0]-.5, Z['J03'][0]); ex = math.sin(u*math.pi/2)
    if k > 0:
        for q in s.T: q.save(); q.translate(960, 0); q.scale(max(.05, ex), 1); q.translate(-960, 0)
        el_yaz(s, YZ8a, 1., 20); el_yaz(s, YZ8b, y2, 20)
        for q in s.T: q.restore()
        L = ust(tuple(q*k for q in s.diz()), L, .5, 6, 8, 10)
    return dict(L=L, isik=(-.5+u, -.2), parlak=1.25, pul_isik=.9*(1-yum_(t, e[1]-.2, e[1]+.3)), son_kar=min(1., .35+u)*(1-son*.999), vin=.8)
YZK = dizgi("TARSUS'TA BU DAVULU", 960, 470, 100, tohum=51)+dizgi('ANLATIRLAR.', 960, 700, 124, tohum=52)
YZ9a, YZ9b = dizgi('VİDEO BİTİNCE', 960, 470, 150, tohum=41), dizgi('DAVUL SUSACAK.', 960, 730, 150, tohum=42)
def J3(t):
    """kapanış: açılıştaki göz yeniden çizilmeye başlar; kart; son yazı. Son vuruş yarım kalır"""
    a0 = Z['J03'][1]+.6; k = AN['kart']; e = Z['EL9']; c = Cizgi(); zemin(c, '0B0809', '0B0809'); s = Cam(); uc = None
    v = gir(hat(t, a0-.1, a0+1.35)); so = 1-yum_(t, k-.35, k+.05)
    if so > 0:
        with kam(c, GOZ_X+56*YSC, GOZ_Y-15*YSC, 3.4):
            with c.yer(GOZ_X, GOZ_Y, YSC): d, son = parca(GOZ_YOL, 0, max(.012, v*.999)); Cizgi.cz(c, d, 11)
        t < a0+1.35 and (uc := (W/2+(son[0]-56)*YSC*3.4, H/2+(son[1]+15)*YSC*3.4))
    L = tuple(q*np.array([so, so, so, 1], f32) if i == 0 else q*so for i, q in enumerate(c.diz())); L = (np.maximum(L[0], np.array([.03, .03, .04, 1], f32)*0+L[0]), L[1]); ka = yum_(t, k, k+.1)*(1-yum_(t, e[0]-.5, e[0]-.1)); 
    if ka > 0: q = Cam(); el_yaz(q, YZK, hat(t, k+.1, k+2.3), 15); L = ust(tuple(r*ka for r in q.diz()), L)
    if t > e[0]: el_yaz(s, YZ9a, hat(t, e[0], e[0]+1.5), 19); el_yaz(s, YZ9b, hat(t, e[0]+1.55, e[1]-.3), 19); L = ust(s.diz(), L)
    return dict(L=L, isik=(.1+.4*math.sin((t-a0)*.55-1.2), -.2), parlak=1.25, uc=uc, catlak=(1., 1.), catlak_guc=.3)
