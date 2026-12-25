"""D: yukarısı (şehir, padişah, kitap, hamam). E: söyletme."""
from s_c import *; from s_ab import kesit, sarmal, UYKU, KX, YER, KAT, gelincikler, b_gok, b_tepe, kuyu_dun
def palmiye(c, x, y, h, sal=0.):
    c.konturlu(boru([(x, y), (x+h*.05, y-h*.5), (x+sal, y-h)], [h*.11, h*.08, h*.06]), R('8E5A2A'), 5); [c.cz(egri([(x+h*.03-h*.05, y-h*k), (x+h*.03, y-h*k+6), (x+h*.03+h*.05, y-h*k)], False, 1.), 3.5) for k in (.2, .35, .5, .65, .8)]
    for a in np.linspace(-3.5, .36, 8): P = [(x+sal, y-h), (x+sal+h*.28*math.cos(a), y-h+h*.28*math.sin(a)-h*.05), (x+sal+h*.44*math.cos(a), y-h+h*.40*math.sin(a)+h*.12)]; c.konturlu(boru(P, [h*.03, h*.12, h*.02]), YESIL, 4.5)
    [c.yaldizli(daire(x+sal+k*h*.05, y-h+h*.07, h*.03), w=3) for k in (-1, 0, 1)]
def hamam_dis(c, x, y, s=1.):
    with c.yer(x, y, s):
        c.konturlu(kutu(-330, -260, 330, 0), R('D9C7A2'), 8); [c.cz(cok([(-330, -260+k*52), (330, -260+k*52)], False), 3, R('A8936A'), uc=1, ucb=1) for k in range(1, 5)]
        for a, b, r in ((-210, -260, 110), (210, -260, 110), (0, -300, 190)): c.konturlu(egri([(a-r, b), (a-r*.9, b-r*.55), (a, b-r), (a+r*.9, b-r*.55), (a+r, b)], True, .9), R('8FB8B4') if r > 150 else R('6E9C9C'), 7); [c.yaldizli(daire(a+r*.62*math.cos(q)*1., b-r*.5+r*.26*math.sin(q), r*.055), w=3) for q in np.arange(6)*math.pi/3]; c.yaldizli(daire(a, b-r*.5, r*.07), w=3); c.yaldizli(daire(a, b-r-10, 10), w=4)
        k = birles(kutu(-62, -130, 62, 0), daire(0, -130, 62)); c.dol(k, R('120D12')); c.cz(k, 12, SARI, uc=1, ucb=1); c.cz(k, 5, uc=1, ucb=1)
@bellek
def sehir():
    """gündüz Tarsus: basamak basamak evler, hurmalar, hamam"""
    c = Cam(3000, 1200); g = np.random.default_rng(19); RN = [(SARI, NARC, MAVI), (AK, R('C2461E'), YESIL), (R('E9A08C'), R('8E3A2A'), LAC), (R('BFD8C8'), R('A8442A'), NARC), (R('F0D9A0'), R('9A3A22'), MOR)]
    for j, (y, s) in enumerate(((600, .72), (700, .84), (810, 1.0))):
        for x in np.arange(-60+j*70, 3060, 205*s):
            if 1750 < x < 2560 and j == 2: continue
            r = RN[int(g.integers(0, 5))]; w, h = g.uniform(150, 200)*s, g.uniform(150, 250)*s; ev(c, x, y, w, h, *r, kubbe=g.random() < .28, isik=g.random() < .5); g.random() < .30 and palmiye(c, x+w*.6, y+4, g.uniform(210, 290)*s); g.random() < .25 and selvi(c, x-w*.6, y+4, 230*s)
    hamam_dis(c, 2150, 830, 1.06); c.konturlu(cok([(-40, 822), (3040, 822), (3040, 1240), (-40, 1240)]), R('C99A5A'), 7); [c.cz(egri([(x, y), (x+30, y-8), (x+66, y+3)], False, 1.), 4, R('9A6E38'), uc=.2, ucb=.2) for x, y in zip(g.uniform(0, 3000, 120), g.uniform(850, 1190, 120))]
    return c.levha()
def gunduz(c, t, sol=.0):
    c.gecis(kutu(-800, -400, 3400, 1500), (0, -100), (0, 800), R('2E8AA8'), R('F3D08A')); X, Y_ = 1560, 210
    for i in range(20): a = i*math.pi/10+t*.05; r = 250+(i % 2)*70; c.dol(cok([(X+150*math.cos(a-.06), Y_+150*math.sin(a-.06)), (X+r*math.cos(a), Y_+r*math.sin(a)), (X+150*math.cos(a+.06), Y_+150*math.sin(a+.06))]), R('F2A33A'))
    c.yaldizli(daire(X, Y_, 118), w=8)
    for i, (x, y, s) in enumerate(((240, 170, 1.), (820, 110, .8), (2100, 180, 1.1), (1240, 330, .6))): x += 26*t % 60; q = birles(*[oval(x+a*s, y+b*s, u*s, v*s) for a, b, u, v in ((0, 0, 90, 34), (-60, 14, 66, 26), (66, 16, 72, 26), (10, -24, 50, 30))]); c.konturlu(q, AK, 6)
def duman(c, x, y, t, n=5, r=AK, boy=230):
    for i in range(n): v = ((t*.35+i/n) % 1); X, Y_ = x+34*math.sin(v*6+i)+60*v, y-boy*v; s = 16+44*v; c.dol(egri([(X-s, Y_), (X-s*.4, Y_-s*.7), (X+s*.5, Y_-s*.6), (X+s, Y_+s*.1), (X+s*.2, Y_+s*.6), (X-s*.7, Y_+s*.5)], True, 1.), skia.Color(240, 236, 226, int(170*(1-v))))
def D1(t):
    a0 = B['D']; h = sz('D01', 'hamama'); a, b, f = Cam(), Cam(), Cam(); cx = kar(930, 1540, yum_(t, a0+.4, h+.5)); z = 1.08
    with kam(a, cx, 540, z, .3): gunduz(a, t)
    with kam(b, cx, 540, z): b.koy(sehir(), 0, 0); duman(b, 2150, 300, t)
    x = kar(520, 1740, hat(t, a0+.2, h+.1)); don = yum_(t, h+.25, h+.55); x -= 620*gir(hat(t, h+.6, h+2.4)); yur = math.sin(t*9)*(not h+.1 < t < h+.6); yk = 1 if don < .5 else -1
    with kam(f, cx, 540, z), f.yer(x, 1010, 1., .028*math.sin(t*9+1.)*(not h+.1 < t < h+.6)), f.yer(-x, -1010): insan(f, x, 1010-abs(math.sin(t*9))*9*(not h+.1 < t < h+.6), .98, yk*max(.15, abs(math.cos(don*math.pi))), 'camsab', 'camsab', don=.7, yurur=yur, kollar=[dict(P=[(-92, -420), (-150, -330), (-40, -400)], el_poz='tut'), dict(P=[(92, -420), (150, -320), (60, -390)], el_poz='tut')] if t > h-.3 else [dict(P=[(-92, -420), (-160, -300), (-130-26*yur, -200)], el_poz='tut'), dict(P=[(92, -420), (160, -300), (130+26*yur, -200)], el_poz='tut')], kafa_=dict(sakal=.42, kas=.8*yum_(t, h-.3, h), bak=(kar(.2, .9, yum_(t, h-.4, h-.1)) if don < .5 else -.9, .05), kirp=1. if 0 < t-a0-1.6 < .13 else 0.))
    return dict(L=ust(f.diz(), ust(b.diz(), bulan(a.diz(), 1.), .3), .45, 12, 14, 16), isik=(.2*math.sin(t*.9), -.3), arka=.10, parlak=1.05)
def perde(c, t, ac=0., en=560, x=960, y0=150, y1=860):
    """tül: yarı saydam, kıvrımlı; ac 0..1 iki yana açılır"""
    for s in (1, -1):
        w = en*(1-.80*ac); X0 = x+s*(en+12); n = 9
        q = egri([(X0, y0), (X0-s*w*1.02, y0), (X0-s*(w*1.03+8*math.sin(t*1.4)), (y0+y1)/2), (X0-s*(w*(1-.1*ac)+10*math.sin(t*1.1+1)), y1), (X0, y1)], True, .25); c.dol(q, skia.Color(246, 226, 214, 70 if ac < .5 else 205)); c.cz(q, 5, R('A8707A'))
        for i in range(n): u = i/(n-1); xx = X0-s*w*u; c.cz(egri([(xx, y0+6), (xx+5*math.sin(t*1.3+i), (y0+y1)/2), (xx+(9 if i % 2 else -9), y1-8)], False, 1.), 7 if i % 2 else 4, R('FFF6EC', 170) if i % 2 else R('C98A92', 150), uc=.5, ucb=.5)
@bellek
def oda():
    c = Cam(2100, 1240); c.gecis(kutu(0, 0, 2100, 1240), (0, 0), (0, 1240), R('5A1226'), R('2A0E2A'))
    with c.icinde(kutu(0, 0, 2100, 900)):
        for j in range(8):
            for i in range(16): x, y = 40+i*140+(70 if j % 2 else 0), 40+j*120; cicek(c, x, y, 25, R('8E2438'), SARI, 6, i); c.cz(egri([(x-60, y+50), (x, y+34), (x+60, y+50)], False, 1.), 3.6, R('8E2438'))
    c.konturlu(kutu(-20, 880, 2120, 1260), R('1E5A5E'), 8); [c.konturlu(cok([(i*110+(55 if j % 2 else 0), 910+j*62), (i*110+50+(55 if j % 2 else 0), 940+j*62), (i*110+(55 if j % 2 else 0), 970+j*62), (i*110-50+(55 if j % 2 else 0), 940+j*62)]), (MAVI, AK, SARI)[(i+j) % 3], 4) for j in range(6) for i in range(21)]
    return c.levha()
def karyola(c):
    c.konturlu(kutu(330, 820, 1590, 960, 16), R('7A4A22'), 9); [c.yaldizli(cok([(400+i*112, 860), (440+i*112, 890), (400+i*112, 920), (360+i*112, 890)]), w=5) for i in range(11)]
    for x in (352, 1568): c.konturlu(kutu(x-22, 90, x+22, 980, 8), R('8E5A2A'), 7); c.yaldizli(daire(x, 78, 32), w=6)
    c.yaldizli(egri([(340, 100), (640, 40), (960, 16), (1280, 40), (1580, 100), (1580, 160), (960, 90), (340, 160)], True, .7), w=8)
def D2(t):
    """tülün ardında inleyen gölge; başını sallayan hekimler; dışarı düşen el"""
    a0 = Z['D02'][0]-.4; m = Z['D03'][0]-.1; u = hat(t, a0, Z['D04'][0]); a, b, f = Cam(), Cam(), Cam(); z = 1.+.10*ss(u); inl = max(0, math.sin(t*2.6))**2
    with kam(a, 960, 520, z, .8): a.koy(oda(), -90, -60)
    with kam(b, 960, 520, z):
        b.dol(kutu(352, 130, 1568, 830), R('2A0A18')); b.allik(960, 480, 430, 'E9AE2B', 95); 
        with b.icinde(kutu(352, 130, 1568, 830)):
            g = R('120610')
            with b.yer(1090, 505, 1.0, 0), b.yer(0, 330, 1., -.05-.13*inl), b.yer(0, -330): b.dol(birles(oval(0, 0, 64, 78), egri([(-50, -24), (-92, 12), (-88, 20), (-54, 26)], True, .5), egri([(-60, 22), (-84, 96), (-40, 112), (14, 60), (0, 20)], True, .8), oval(8, -64, 96, 34), oval(12, -98, 82, 30), egri([(-26, -116), (10, -172), (48, -116)], True, .7), egri([(6, 48), (96, 96), (172, 230), (190, 420), (-120, 420), (-96, 260), (-46, 130)], True, 1.)), g); b.dol(boru([(-60, 250), (-170, 200), (-118, 96+10*inl)], [70, 54, 40]), g); b.dol(oval(-104, 80+10*inl, 30, 26), g)
            b.dol(egri([(380, 860), (400, 720), (450, 690), (520, 730), (760, 760), (960, 730), (1240, 750), (1440, 780), (1460, 860)], True, 1.), R('2E1020')); b.cz(egri([(420, 706), (520, 732), (760, 762), (960, 732), (1240, 752), (1440, 782)], False, 1.), 6)
        d = gir(hat(t, m+.2, m+.75)); w_ = .34*math.exp(-max(0, t-m-.5)*1.6)*math.cos((t-m-.5)*6.5); perde(b, t); karyola(b)
        if d > 0:
            hx, hy = 960, kar(640, 812, d)
            with b.icinde(kutu(700, 806, 1220, 1110)), b.yer(hx, hy-40, 1., w_): el(b, 0, 118, .86, math.pi, 1, 'uzan', R('D9C7B0'), False, 90, 6.5); b.konturlu(boru([(0, -20), (0, 40)], [84, 74]), KIRMIZI, 6); b.yaldizli(kutu(-42, 30, 42, 56, 5), w=5)
    with kam(f, 960, 540, z, 1.3):
        for i, (x, tp, s) in enumerate(((150, 'halk3', 1.15), (410, 'halk1', .95), (1540, 'halk3', .98), (1780, 'halk2', 1.18))): r = (R('35608F'), YESIL, NARC, MOR)[i]; kaftan(f, x, 940, 420, en=(130, 220), r=r, desen=None, ic=AK, kusak=None); kafa(f, x, 800+6*math.sin(t*2+i), s*.95, .75*math.sin(t*3.4+i*1.3), .05*math.sin(t*2+i), 1, tp, kas=.9, bak=(.5 if x < 960 else -.5, 0), gul=-.8)
        n = int(1+8*u); [(lambda x, r: (f.konturlu(egri([(x-10, 880), (x+10, 880), (x+12, 910), (x+34, 940), (x+30, 980), (x-30, 980), (x-34, 940), (x-12, 910)], True, .8), r, 5), f.yaldizli(kutu(x-13, 866, x+13, 884, 4), w=4)))(620+i*88, (YESIL, MAVI, NARC, MOR, SARI)[i % 5]) for i in range(n)]
    return dict(L=ust(f.diz(), ust(b.diz(), bulan(a.diz(), 1.2), .5), .5, 12, 18, 20), isik=(-.25+.3*u, -.25), parlak=1.0, goz=(960, 480, 1050, .5))
def D4(t):
    """iyi yürekli vezir; açtığı kitap: üçe bölünmüş resim"""
    a0 = Z['D04'][0]-.35; g = sz('D04', 'Dinlensin')-.55; u = yum_(t, g, g+1.0); a, b = Cam(), Cam(); cy = kar(420, 1010, u); z = kar(1.0, 1.22, u); ac = gir(hat(t, a0+.7, a0+1.5)); 
    with kam(a, 960, 500+(cy-420)*.5, z, .7): a.koy(oda(), -90, -60)
    with kam(b, 960, cy, z):
        kaftan(b, 960, 560, 1100, en=(330, 560), r=MOR, desen=(R('9A5A92'), 120, 'baklava'), ic=R('26102A'), kusak=None, w=9); kafa(b, 960, 330, 1.75, kar(-.25, .1, ac), 0, 1, 'vezir', gul=1.4*hat(t, sz('D04', 'iyi')-.2, sz('D04', 'iyi')+.4), kas=-.9, bak=(.1, kar(.1, 1., ac)), kirp=.25)
        X, Y_ = 960, 1080; w = 640*ac
        if ac > .02:
            for s in (1, -1): q = egri([(X, Y_-250), (X+s*w*.5, Y_-280), (X+s*w, Y_-250), (X+s*w, Y_+260), (X+s*w*.5, Y_+232), (X, Y_+262)], True, .5); b.konturlu(egri([(X, Y_-262), (X+s*w*1.04, Y_-268), (X+s*w*1.04, Y_+282), (X, Y_+284)], True, .2), R('7A1420'), 8); b.konturlu(q, R('F0DFB8'), 6)
            if ac > .7:
                with b.icinde(kutu(X-w, Y_-290, X+w, Y_+290)):
                    with b.yer(X-560, Y_-268, .56): k_ = Z['D04'][0]; tablo_govde(b, 3.); yuz(b, 610, 420, .98, 3., kirp=.0)
                kes = hat(t, sz('D04', 'Dinlensin')-.1, Z['D04'][1]+.2)
                for i, (x0, x1) in enumerate(((X-104, X-116), (X+176, X+160))):
                    v = min(1., max(0., kes*2-i)); [b.cz(cok([(kar(x0, x1, j/11), Y_-225+j*40), (kar(x0, x1, (j+.55)/11), Y_-225+(j+.55)*40)], False), 11, KIRMIZI, uc=1, ucb=1) for j in range(int(11.99*v))]
                if kes > 0: i = min(1, int(kes*2)); v = min(1., kes*2-i); x0, x1 = ((X-104, X-116), (X+176, X+160))[i]; ex, ey = kar(x0, x1, v), Y_-225+440*v; kol2(b, (X+640, Y_+620), (ex+3, ey+6), .82, -.62, 'isaret', 1, (190, 150, 88), MOR, (R('9A5A92'), 90, 'baklava'), yon=1)
    return dict(L=ust(b.diz(), bulan(a.diz(), 2.), .5, 12, 18, 20), isik=(-.3+.5*u, -.2), parlak=1.05, goz=(960, 520, 1050, .5))
def D5_ham(t):
    """sakin günler: tellal, altın, kapılar"""
    a0 = Z['D05'][0]-.35; s1 = a0+1.35; s2 = s1+1.15; c = Cam()
    if t < s1:
        a = Cam(); 
        with kam(a, 700, 600, 1.5, .3): gunduz(a, t)
        with kam(a, 760, 560, 1.35): a.koy(sehir(), 0, 0)
        k = .06*math.sin(t*15); insan(c, 960, 1330, 1.7, 1, 'oduncu3', 'tellal', don=.35, egik=k, kafa_=dict(agiz=1.2*abs(math.sin(t*11)), kas=.6, bak=(.3, -.3)), kollar=[dict(P=[(-92, -420), (-210, -400), (-128, -500)], el_poz='uzan'), dict(P=[(92, -420), (210, -400), (128, -500)], el_poz='uzan', ayna=-1)])
        for i in range(3): v = (t*2.2+i/3) % 1; [c.cz(egri([(960+s*(330+220*v), 330-60*v), (960+s*(380+240*v), 440), (960+s*(330+220*v), 550+60*v)], False, 1.), 11*(1-v)+2, AK, uc=.3, ucb=.3) for s in (1, -1)]
        return dict(L=ust(c.diz(), bulan(a.diz(), 3.), .5, 14, 16, 18), isik=(.1, -.3), arka=.08)
    if t < s2:
        u = hat(t, s1, s2); zemin(c, '5A1226', '2A0E2A'); [cicek(c, x, y, 40, R('8E2438'), SARI, rot=x) for x in range(100, 1920, 250) for y in range(90, 1080, 230)]; g = np.random.default_rng(23)
        n = int(90*u); [para(c, 960+g.normal(0, 1)*(330-i*1.4), 1010-i*4.4+g.normal(0, 26), 40) if i < n else (g.normal(), g.normal()) for i in range(90)]
        with c.yer(1290, 260+10*math.sin(t*20), 1.25, -2.0): c.konturlu(egri([(-40, -120), (40, -120), (60, -70), (130, 20), (100, 120), (0, 150), (-100, 120), (-130, 20), (-60, -70)], True, .9), NARC, 8); c.cz(cok([(-56, -76), (56, -76)], False), 16, SARI, uc=1, ucb=1)
        for i in range(12): v = (t*2.4+i/12) % 1; para(c, 1120-150*v+20*math.sin(i*2), 330+620*v*v, 34)
        kolu(c, [(2100, 60), (1800, 40), (1500, 120)], (190, 160, 110), MOR, (R('9A5A92'), 90, 'baklava'), ALTIN, 'tut', 1.05, False)
        return dict(L=c.diz(), isik=(.5*math.sin(t*5), -.2), parlak=1.5)
    k = [g_(s2+.1)+i*V/2 for i in range(4)]; i = sum(t >= q-.28 for q in k)-1; i = max(0, i); vur = max((math.exp(-(t-q)*9) for q in k if t >= q), default=0.); c.dol(kutu(-10, -10, W+10, H+10), (SARI, R('E9A08C'), R('BFD8C8'), R('F0D9A0'))[i]); [c.cz(egri([(x, y), (x+50, y-8), (x+110, y+4)], False, 1.), 4, R('9A6E38', 150), uc=.2, ucb=.2) for x, y in zip(np.random.default_rng(i).uniform(0, 1900, 40), np.random.default_rng(i+9).uniform(0, 1080, 40))]
    kp = birles(kutu(560, 330, 1160, 1200), daire(860, 330, 300)); c.dol(kp, SIYAH); c.konturlu(birles(kutu(590, 340, 1130, 1200), daire(860, 340, 270)), (MAVI, YESIL, NARC, LAC)[i], 10); [c.cz(cok([(590+j*108, 130), (590+j*108, 1200)], False), 6) for j in range(1, 5)]; [c.yaldizli(daire(650+a*140, 420+b*190, 17), w=5) for a in range(4) for b in range(4)]
    w = kar(1090, 960, max(0., 1-abs(t-k[i]+.02)*9)) if t < k[i]+.2 else 1090; kolu(c, [(2100, 1000), (1640, 880), (w+150, 640)], (210, 170, 116), (MOR, MOR, MOR, MOR)[i], (R('9A5A92'), 90, 'baklava'), ALTIN, 'tut', 1.3, False, rot=-1.5); [c.cz(egri([(w-90+math.cos(q)*(60+90*(1-vur)), 590+math.sin(q)*(60+90*(1-vur))), (w-90+math.cos(q)*(130+130*(1-vur)), 590+math.sin(q)*(130+130*(1-vur)))], False, 1.), 12*vur, AK, uc=.6, ucb=.2) for q in np.arange(7)*.7+1.9 if vur > .1]
    return dict(L=c.diz(), isik=(.2-.12*i, -.25), titre=6*vur)
@bellek
def hamam_ic():
    """hamamın içi: kubbe gözleri, kemerler, kurnalar, göbek taşı"""
    c = Cam(2300, 1320); c.gecis(kutu(0, 0, 2300, 1320), (0, 0), (0, 1300), R('16404E'), R('2E7A7A')); X = 1150
    q = egri([(X-820, 620), (X-760, 250), (X-420, 0), (X, -70), (X+420, 0), (X+760, 250), (X+820, 620)], True, .9); c.konturlu(q, R('1C5560'), 10); [c.cz(egri([(X+k*820, 620), (X+k*700, 260), (X, -60)], False, 1.), 4, R('123C46')) for k in (-.8, -.5, -.2, .2, .5, .8)]
    for r, n, s in ((150, 6, 30), (290, 11, 25), (430, 16, 21), (570, 20, 17)):
        for i in range(n): a = math.pi+(i+.5)*math.pi/n; yildiz(c, X+r*1.3*math.cos(a), 610+r*1.04*math.sin(a), s, a, (1., .93, .66), 8)
    c.konturlu(kutu(-20, 610, 2320, 1000), R('3C8C8A'), 8)
    for i in range(6): x = 190+i*384; k = birles(kutu(x-120, 760, x+120, 1000), daire(x, 760, 120)); c.konturlu(k, R('16505A'), 8); c.cz(birles(kutu(x-136, 760, x+136, 1000), daire(x, 760, 136)), 7, R('BFE0D8'), uc=1, ucb=1); c.yaldizli(egri([(x-54, 920), (x+54, 920), (x+40, 980), (x-40, 980)], True, .7), GUMUS, 5); c.yaldizli(kutu(x-7, 850, x+7, 900, 3), w=4)
    c.konturlu(kutu(-20, 1000, 2320, 1340), R('A9CFC8'), 8); [c.cz(cok([(i*170-300+(1150-i*170)*.0, 1340), (X+(i*170-X)*.72, 1000)], False), 4, R('6FA8A2'), uc=1, ucb=1) for i in range(15)]; [c.cz(cok([(-20, y), (2320, y)], False), 4, R('6FA8A2'), uc=1, ucb=1) for y in (1060, 1140, 1240)]
    return c.levha()
def isinlar(t, n=7, guc=62, x0=960):
    h = Cam(); [h.dol(cok([(x0+(i-(n-1)/2)*150-26, -20), (x0+(i-(n-1)/2)*150+26, -20), (x0+(i-(n-1)/2)*230+150+40*math.sin(t*.5+i), 1120), (x0+(i-(n-1)/2)*230-40+40*math.sin(t*.5+i), 1120)]), R('FFF1C4', int(guc*(.6+.4*math.sin(t*.8+i*1.7))))) for i in range(n)]; return bulan(h.diz(), 14)
def buhar(t, k=.5, tohum=61, y0=0.):
    """buhar katı"""
    X, Y_ = izgara(); n1, n2 = gurultu(tohum, 150, 80), gurultu(tohum+1, 80, 50); s = lambda n, a, b: cv2.remap(n, np.abs((X+a) % (2*W-4)-W+2)*f32(OLC), np.abs((Y_+b) % (2*H-4)-H+2)*f32(OLC), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); m = np.clip(.42+.26*s(n1, t*26, t*34)+.16*s(n2, -t*40, t*52), 0, 1)*k*np.clip(.55+(Y_-y0)/900, .35, 1.15); m = np.clip(m, 0, .96)[..., None]; r = np.array([.88, .90, .86, 1.], f32); return m*r, np.zeros((PH, PW, 4), f32)
def pestamal(c, x, y, sc, tip, ten, r, t, i=0, ayna=1, arka=False, kaf=None, kl=None):
    with c.yer(x, y, sc, 0, ayna):
        for s in (1, -1): c.konturlu(boru([(s*48, -200), (s*56, -100), (s*50, 0)], [64, 50, 40]), ten, 6); c.konturlu(egri([(s*50-24, -18), (s*50+34, -14), (s*50+38, 12), (s*50-24, 12)], True, .8), ten, 5)
        q = egri([(-40, -470), (-116, -430), (-104, -300), (-86, -210), (86, -210), (104, -300), (116, -430), (40, -470)], True, .8); c.konturlu(q, ten, 7)
        if not arka: c.cz(egri([(-60, -372), (-20, -356), (0, -372), (20, -356), (60, -372)], False, 1.), 4, R('A86E4A')); c.dol(daire(0, -262, 4), SIYAH)
        else: c.cz(egri([(0, -430), (-3, -340), (0, -250)], False, 1.), 4.5, R('A86E4A'))
        desenli(c, egri([(-94, -240), (94, -240), (112, -60), (-112, -60)], True, .4), r, AK, 44, 'cizgi', w=6); KO = kl or [(98, -420), (150+8*math.sin(t*2+i), -320), (104+10*math.sin(t*2.4+i), -226)]; [(c.konturlu(boru([(s*p[0], p[1]) for p in KO], [54, 42, 32]), ten, 6), c.konturlu(oval(s*KO[-1][0], KO[-1][1]-8, 22, 24), ten, 5)) for s in (1, -1)]
        c.konturlu(kutu(-28, -508, 28, -456, 8), ten, 5); kafa(c, 0, -590, .9, (kaf or {}).pop('don', 0.) if kaf else 0., 0, 1, tip, ten=ten, **(kaf or {}))
def D6(t):
    """hamam: ışık, buhar; vezirin buyuran kolu"""
    a0 = Z['D06'][0]-.4; e = Z['D06'][1]; u = hat(t, a0, e+.3); a, b = Cam(), Cam(); 
    with kam(a, 960, kar(430, 540, ss(u)), 1.12-.1*ss(u)): a.koy(hamam_ic(), -190, -60)
    k = gir(hat(t, sz('D06', 'bütün')-.4, sz('D06', 'bütün')+.2)); x = kar(-300, 420, gir(hat(t, a0+.4, a0+1.3)))
    insan(b, x, 1330, 1.55, 1, 'vezir', 'vezir', don=.65, kollar=[dict(P=[(-92, -420), (-170, -300), (-70, -240)], el_poz='tut'), dict(P=[(92, -420), (kar(150, 262, k), kar(-300, -330, k)), (kar(110, 338, k), kar(-210, -470, k))], el_poz='isaret' if k > .4 else 'tut')], kafa_=dict(gul=.8, kas=-.8, agiz=.8*soyler(t, 'D06')*(t > sz('D06', 'bütün')-.1), bak=(.6, -.1)))
    L = ust(b.diz(), ust(buhar(t, .15+.35*u), ust(isinlar(t), a.diz())), .4, 12, 16, 18); return dict(L=ust(buhar(t*1.2, .12+.30*u, 63, 300), L), isik=(.2*math.sin(t), -.35), parlak=1.25, arka=.06)
SIRTLAR = [(TEN, SIYAH, 'halk1'), (R('C98A5E'), R('8E877A'), 'halk3'), (R('DDAA7C'), R('4A2A16'), 'halk2')]
def sirt(c, ten, sac, kivir=False):
    s = egri([(790, 250), (710, 330), (500, 390), (420, 540), (490, 820), (520, 1180), (1400, 1180), (1430, 820), (1500, 540), (1420, 390), (1210, 330), (1130, 250)], True, .7); c.konturlu(s, ten, 10); omurlar(c, '8E5A38')
    if kivir: q = birles(*[daire(960+a, 110+b, r) for a, b, r in ((0, 0, 190), (-160, 20, 90), (160, 20, 90), (-110, 130, 80), (0, 160, 84), (110, 130, 80))]); c.konturlu(q, SIYAH, 9); [c.cz(egri([(960+a-30, 100+b+16), (960+a-4, 100+b-24), (960+a+36, 100+b-10), (960+a+20, 100+b+20)], False, 1.), 8, LAC, uc=.3, ucb=.3) for a, b in ((-120, 0), (0, -20), (110, 10), (-60, 110), (60, 120), (0, 60))]
    else: [c.konturlu(oval(960+s_*196, 150, 34, 52), ten, 8) for s_ in (1, -1)]; c.konturlu(egri([(770, 60), (800, -120), (1120, -120), (1150, 60), (1130, 220), (1040, 290), (880, 290), (790, 220)], True, .9), sac, 9); [c.cz(egri([(850+i*44, -20), (846+i*46, 120), (880+i*32, 260)], False, 1.), 5, R('000000', 90)) for i in range(6)]
def dokulen(c, t, x, y, u, tas_x=None, kolr=MOR, kold=(R('9A5A92'), 90, 'baklava'), yan=1):
    """tastan dökülen su: u 0..1 akış"""
    ro = -yan*1.05*yum_(u, 0, .22)*(1-yum_(u, .85, 1.)*.6); X = x+yan*150; 
    if .12 < u < .95: q = egri([(x-6, y+40), (x-52, y+230), (x-74, y+560), (x-150, y+900), (x+150, y+900), (x+74, y+560), (x+44, y+230), (x+34, y+40)], True, .9); v = min(1., (u-.12)/.25); q = kesis(q, kutu(x-400, y, x+400, y+40+900*v)); c.dol(q, skia.Color(150, 205, 225, 190)); c.cz(q, 5, R('2A6E92')); [c.cz(egri([(x-30+i*18, y+70), (x-44+i*24+6*math.sin(t*20+i), y+330), (x-80+i*40, y+min(860, 900*v))], False, 1.), 5, AK, uc=.2, ucb=.2) for i in range(4)]
    kolu(c, [(X+yan*640, y-330), (X+yan*380, y-190), (X+yan*140, y-60)], (180, 150, 100), kolr, kold, ALTIN, 'tut', 1.0, False); tas_(c, X-yan*40, y-6, 1.45, GUMUS, 0. if u > .5 else 1., ro)
def D7(t):
    a0 = Z['D07'][0]-.3; g = sz('D07', 'Gülen')-.25
    if t < g:
        u = hat(t, a0, g); a, b, f = Cam(), Cam(), Cam()
        with kam(a, 960, 560, 1.0+.05*u): a.koy(hamam_ic(), -190, -60)
        g = np.random.default_rng(44); TN = (TEN, R('DDAA7C'), R('C98A5E')); RN_ = (KIRMIZI, YESIL, MAVI, NARC, MOR)
        def biri(c, x, y, s, i): kr_ = i % 3; kl = {0: None, 1: [(98, -420), (128, -318), (10, -330)], 2: [(98, -420), (150, -330), (60, -520)]}[kr_]; pestamal(c, x, y+4*math.sin(t*2.4+i), s, ('halk2', 'halk3', 'halk1')[i % 3], TN[(i*7) % 3], RN_[i % 5], t, i, 1 if i % 2 else -1, kaf=dict(don=.7*math.sin(t*1.1+i*2), kas=1., gul=-1., bak=(.8*math.sin(t*2+i), .2), agiz=.45*max(0, math.sin(t*5+i*1.7))*(i % 2)), kl=kl)
        with kam(b, 960, 560, 1.0+.05*u):
            for i in range(11): biri(b, 90+i*178+g.normal(0, 22), 905+(i % 2)*34+g.normal(0, 8), .66+.05*(i % 2), i)
        with kam(f, 960, 560, 1.0+.05*u, 1.25):
            for i, (x, y, s) in enumerate(((560, 1120, .92), (1180, 1105, .88), (1660, 1130, .95), (240, 1250, 1.18), (900, 1270, 1.2), (1430, 1265, 1.16))): biri(f, x, y, s, i+20)
        L = ust(b.diz(), ust(buhar(t, .45), ust(isinlar(t), a.diz())), .3, 8, 12, 14); return dict(L=ust(buhar(t*1.3, .42, 63, 200), ust(f.diz(), L, .4, 12, 16, 18)), isik=(.2*math.sin(t), -.35), parlak=1.15, arka=.06)
    n = 3; d = (Z['D08'][0]-.3-g)/n; i = min(n-1, int((t-g)/d)); u = (t-g-i*d)/d; a, c = Cam(), Cam(); a.koy(hamam_ic(), -190+(i-1)*140, -130, 1.12); sirt(c, *SIRTLAR[i][:2]); dokulen(c, t, 960+(i-1)*30, 270, .08+u*.95, yan=1 if i % 2 == 0 else -1)
    return dict(L=ust(buhar(t*1.3, .40, 63, 200), ust(c.diz(), bulan(a.diz(), 3.), .5, 14, 18, 20)), isik=(.3*(i-1), -.3), parlak=1.1, arka=.05)
def D5(t):
    """üç küçük resim birbirine akar: bağıran ağız testinin ağzı olur, altın kapının çivisi olur"""
    a0 = Z['D05'][0]-.35; s1 = a0+1.35; s2 = s1+1.15; r = D5_ham(t)
    for s, A, B_ in ((s1, (960, 427, 60), (1130, 330, 70)), (s2, (960, 900, 40), (930, 610, 22))):
        if s <= t < s+.36: r['L'] = donus(D5_ham(s-.002)['L'], r['L'], (t-s)/.36, A, B_, .7, 14.)
    return r
def D8(t):
    """gelmeyen; sonra 'gelen': iki kol tutmuş, ayakları yerde değil"""
    a0 = Z['D08'][0]-.3; g = sz('D08', 'Sonra')-.3
    if t < g:
        u = hat(t, a0, g); c = Cam(); c.dol(kutu(-10, -10, W+10, H+10), R('BFD8C8')); [c.cz(egri([(x, y), (x+50, y-8), (x+110, y+4)], False, 1.), 4, R('5E8A7C', 170), uc=.2, ucb=.2) for x, y in zip(np.random.default_rng(3).uniform(0, 1900, 46), np.random.default_rng(9).uniform(0, 1080, 46))]
        with kam(c, 960, 540, 1.+.10*u):
            p = kutu(520, 170, 1400, 910, 14); c.gecis(p, (0, 170), (0, 910), R('6A3E5E'), R('3A2244'))
            with c.icinde(p): kafa(c, 960, 690, 1.9, .2*math.sin(t*2), 0, 1, 'camsab', sakal=.42, bak=(math.sin(t*2.7), .1), kas=.9)
            k = kar(1., .30, yum_(t, g-.75, g-.25)); 
            for s in (1, -1): x0 = 960+s*440; w = kar(440, 395, 1)*1.; X = x0-s*w*(1-.36*k); q = cok([(x0, 170), (X, 170), (X, 910), (x0, 910)]); c.konturlu(q, NARC, 9); [c.konturlu(cok([(kar(x0, X, .16), 200+j*178), (kar(x0, X, .84), 200+j*178), (kar(x0, X, .84), 340+j*178), (kar(x0, X, .16), 340+j*178)]), R('9A3A1A'), 6) for j in range(4)]
            c.cz(kutu(520, 170, 1400, 910, 14), 22, SARI, uc=1, ucb=1); c.cz(kutu(508, 158, 1412, 922, 14), 7, uc=1, ucb=1)
        return dict(L=c.diz(), isik=(.1, -.25), arka=.03)
    u = hat(t, g, Z['D09'][0]-.3); a, b = Cam(), Cam(); cx = kar(880, 1980, u)
    with kam(a, cx, 540, 1.15, .3): gunduz(a, t)
    with kam(a, cx, 600, 1.15): a.koy(sehir(), 0, 0); duman(a, 2150, 300, t)
    cek = math.sin(t*5.2); y = 1000+7*math.sin(t*10); X = 760+26*cek; eg = -.20+.035*cek
    with b.yer(X, y, 1., eg): insan(b, 0, 0, 1.22, 1, 'camsab', 'camsab', don=-.35+.1*math.sin(t*6), yurur=-.8+.12*math.sin(t*14), kollar=[dict(P=[(-92, -420), (60, -372), (232, -400)], el_poz='tut'), dict(P=[(92, -420), (200, -470), (300, -500)], el_poz='tut')], kafa_=dict(sakal=.42, kas=1., gul=-1.2, agiz=.5*abs(math.sin(t*7)), bak=(-.8, -.2), ter=.7))
    co, si = math.cos(eg), math.sin(eg)
    for px, py, ox, oy in ((300, -500, 2060, 120), (232, -400, 2060, 640)): gx, gy = X+1.22*(px*co-py*si), y+1.22*(px*si+py*co); kolu(b, [(ox, oy), (kar(ox, gx, .52), kar(oy, gy, .52)+(-60 if py < -450 else 70)), (gx+128, gy+(-10 if py < -450 else 16))], (190, 160, 108), MOR, (R('9A5A92'), 90, 'baklava'), ALTIN, 'tut', 1.0, False)
    [b.cz(egri([(X-250-q*70, 1036+q*6), (X-180-q*70, 1030+q*6), (X-110-q*66, 1040+q*6)], False, 1.), 6, R('8E6430'), uc=.2, ucb=.2) for q in range(4)]
    b.dol(oval(X, 1046, 190, 22), R('120D12', 110)); return dict(L=ust(b.diz(), bulan(a.diz(), 1.6), .45, 14, 26, 18), isik=(.3-.5*u, -.3), arka=.04)
def kopuk(c, t, vur):
    """sabun köpüğü: omuzlardan ve pulların kıyısından ağır ağır kayar"""
    g = np.random.default_rng(17)
    for i in range(44):
        a = g.uniform(0, 2*math.pi); k = g.uniform(1.0, 1.28); x, y = 960+345*k*math.cos(a), 730+(330*k)*math.sin(a) if i < 30 else 0; x, y = (x, y) if i < 30 else (960+(i-36.5)*88+g.normal(0, 14), 372+abs(i-36.5)*17+g.normal(0, 12)); s = g.uniform(17, 44); v = esnek(hat(t, vur-.1+g.uniform(0, .7), vur+.35+g.uniform(.1, .8))); s *= v*(1+.05*math.sin(t*3+i))
        if s > 2: y += 16*max(0, t-vur-1)*g.uniform(.4, 1.4); c.dol(daire(x, y, s), R('F2F7F4', 238)); c.cz(daire(x, y, s), 3.6, R('8FB9BE')); c.dol(daire(x-s*.32, y-s*.34, s*.2), AK)
YZ1, YZ2 = dizgi('ONU GÖRENDE ÇIKAR.', 960, 500, 118, tohum=4), dizgi('SENDE DE ÇIKTI.', 960, 760, 128, tohum=6)
def bugu(im, t, k, yz, w=26):
    """camın buğusu: yazı parmakla silinen yer; altından görüntü seçilir, damla süzülür"""
    c = Cam(); 
    for S_, u in yz: u > 0 and el_yaz(c, S_, u, w, 'bugu', renk=AK)
    g = np.random.default_rng(2)
    for S_, u in yz:
        for i, (P, _) in enumerate(S_):
            if u*len(S_) > i+2 and i % 3 == 0: x, y = max(P, key=lambda q: q[1]); L = min(150, (u*len(S_)-i-2)*22)*g.uniform(.3, 1.2); c.dol(boru([(x, y), (x+3, y+L*.5), (x, y+L+4)], [9, 5, 11]), AK)
    m = cv2.GaussianBlur(np.asarray(c.sb.toarray(colorType=skia.kBGRA_8888_ColorType), f32)[..., 3]/255, (0, 0), max(.6, 1.6*OLC)); X, Y_ = izgara(); kn = np.minimum(np.minimum(X, W-X), np.minimum(Y_, H-Y_)); kk = np.clip((kn+30)/50, 0, 1); d = np.clip(k*(.90+.10*np.clip(gurultu(66, 120), -1, 1)+.05*gurultu(67, 6)), 0, .97)*(.12+.88*kk); d2 = d*(1-.97*m)
    kb = k; alt = cv2.GaussianBlur(im, (0, 0), 16*OLC)*kb+im*(1-kb); alt = alt*(1-m[..., None])+im*.42*m[..., None]; kn2 = np.clip(cv2.GaussianBlur(m, (0, 0), 3*OLC)-m, 0, 1); return alt*(1-d2[..., None])+d2[..., None]*np.array([.80, .84, .80], f32)-(kn2*.35*k)[..., None]
def D9(t):
    """su dökülür, pullar tek tek parlar; ışık camın kenarına sıçrar; buğuya yazı"""
    a0 = Z['D09'][0]-.3; vur = sz('D09', 'döktüler')-.15; u = hat(t, a0+.1, a0+2.6); p = yum_(t, vur, vur+1.6); a, c = Cam(), Cam(); a.koy(hamam_ic(), -190, -130, 1.12); e1, e2 = Z['EL1'], Z['EL2']; z = 1.+.05*hat(t, a0, e1[0])
    v = yum_(t, sz('D09', 'Köpükten')-.1, sz('D09', 'Köpükten')+.7); v > 0 and kaftan(a, kar(90, 270, v), 580, 700, en=(200, 330), r=MOR, desen=(R('9A5A92'), 96, 'baklava'), ic=R('26102A'), kusak=None, w=8); v > 0 and kafa(a, kar(120, 300, v), 400, 1.5, .6, .06, 1, 'vezir', bak=(.9, .3), kas=-1, gul=1.6*v, agiz=0.)
    with kam(c, 960, 560, z): sirt(c, TEN, SIYAH, True); sirt_pul(c, 960, 740, 1.35, p); u < 1 and dokulen(c, t, 960, 270, u, yan=-1); kopuk(c, t, vur)
    k = yum_(t, e1[0]-.75, e1[0]-.05)*(1-0*t); y1 = hat(t, e1[0], e1[1]-.35); y2 = hat(t, e2[0], e2[1]-.8); pr = yum_(t, e2[0]-.35, e2[0]+.15)*(1-yum_(t, e2[1]-.2, e2[1]+.3)); pr = max(pr, .8*yum_(t, vur+1.0, vur+1.5)*(1-yum_(t, vur+1.9, vur+2.4)))
    kr = 1-yum_(t, e2[1]-.05, e2[1]+.5)
    return dict(L=ust(buhar(t*1.3, .34, 63, 200), ust(c.diz(), bulan(a.diz(), 2.5), .5, 14, 18, 20)), isik=(.4*math.sin(t*1.4), -.25), parlak=1.15+.8*p*math.exp(-max(0, t-vur-1.2)), arka=.04, pul_isik=pr, sis=(lambda im: bugu(im, t, k*.92, [(YZ1, y1), (YZ2, y2)])) if k > 0 else None, son_kar=kr)
# ---- E
def golge_vezir(c, x, y, s, r=R('0A060A')):
    with c.yer(x, y, s): q = birles(oval(0, -600, 96, 124), oval(0, -690, 128, 44), oval(-6, -730, 124, 42), oval(4, -766, 108, 38), egri([(-50, -780), (-30, -870), (30, -870), (50, -780)], True, .8), boru([(0, -800), (20, -880), (70, -930), (130, -920)], [16, 34, 30, 8]), egri([(-70, -540), (0, -360), (70, -540)], True, .9), egri([(-46, -480), (-150, -440), (-190, -200), (-260, 60), (260, 60), (190, -200), (150, -440), (46, -480)], True, .8)); c.dol(q, r)
def E1(t):
    a0 = B['E']; u = yum_(t, a0+.5, Z['E01'][1]+.7); c, h, b = Cam(), Cam(), Cam(); c.koy(oda(), -90, -60)
    golge_vezir(h, kar(420, 1210, u), kar(1010, 1250, u), kar(.55, 1.72, u)); hl = bulan(h.diz(), kar(3, 9, u)); hl = tuple(q*.93 for q in hl)
    with b.yer(1330, 985, .72): b.konturlu(kutu(-110, -90, 110, 0, 8), R('7A4A22'), 7); [b.konturlu(kutu(s*80-16, -10, s*80+16, 70, 5), R('7A4A22'), 6) for s in (1, -1)]
    oturan(b, 1330, 945, .74, -1, .42, dict(kas=1., gul=-1., bak=(.7, kar(0, -.7, u)), kirp=1. if 0 < t-a0-1.4 < .12 else 0., ter=.6*u), .45, [dict(P=[(-92, -310), (-150, -200), (-30, -130)], el_poz='tut'), dict(P=[(92, -310), (150, -200), (30, -120)], el_poz='tut')])
    L = ust(b.diz(), ust(hl, c.diz()), .5, 10, 14, 16); return dict(L=L, isik=(-.3, -.1), parlak=.9*(1-.5*u), goz=(kar(1100, 1330, u), 640, kar(1100, 360, u), .30), arka=-.05)
def E2(t):
    """gölgenin içinde yalnız kol: yumruk açılır, kuyuyu gösterir"""
    a0 = Z['E02'][0]-.5; s1 = sz('E02', 'söylemedi', uc=1); u = yum_(t, a0+.3, s1+.05); p = yum_(t, s1-1.05, s1-.45); c = Cam(); zemin(c, '0A070C', '120A14')
    kz = yum_(t, s1-.1, s1+.6)
    if kz > 0:
        with c.yer(420, 690, 1.3): kuyu_uzak(c, kz)
    y = kar(1040, 560, u); kolu(c, [(2060, 1240), (1720, kar(1220, 880, u)), (1360, y+30)], (290, 240, 150), R('2E7F8C'), (R('F4EBD6'), 110, 'dal'), ALTIN, ara('tut', 'isaret', p) if p < 1 else 'isaret', 1.75, False, rot=-1.50+.02*math.sin(t*23)*(1-p))
    return dict(L=c.diz(), isik=(-.4+.3*u, -.1), parlak=1.2, goz=(kar(1250, 1000, kz), y+20, kar(620, 800, kz), .10), vin=.6, cam=.6)
def kuyu_uzak(c, k):
    A_ = int(255*k)
    for i in range(7): x = -186+i*62; c.yal(kutu(x-28, -40, x+28, 0, 9), (1., .82, .4)); c.cz(kutu(x-28, -40, x+28, 0, 9), 6)
    for i in range(6): x = -155+i*62; c.yal(kutu(x-28, 4, x+28, 46, 9), (1., .7, .3)); c.cz(kutu(x-28, 4, x+28, 46, 9), 6)
    for s in (1, -1): c.yal(kutu(s*170-13, -262, s*170+13, -40, 5), (1., .8, .4))
    c.yal(cok([(-236, -262), (0, -392), (236, -262), (204, -246), (0, -352), (-204, -246)]), (1., .8, .4)); c.yal(kutu(-158, -226, 158, -198, 12), (1., .7, .3)); [c.cz(cok([(k*24-9, -226), (k*24+9, -198)], False), 5, uc=1, ucb=1) for k in range(-2, 3)]; c.yal(kutu(-4, -200, 4, -118, 3), (1., .86, .5)); c.yal(cok([(-30, -118), (30, -118), (22, -66), (-22, -66)]), (1., .8, .4)); c.yal(kutu(183, -219, 232, -205, 5), (1., .8, .4)); c.yal(kutu(220, -219, 233, -166, 5), (1., .8, .4))
def _yuva(tohum):
    g = np.random.default_rng(tohum); L = []
    for j in range(5):
        for i in range(8): L.append((-60+i*292+(146 if j % 2 else 0)+g.normal(0, 62), 130+j*232+g.normal(0, 52), g.uniform(1.45, 1.75), int(g.integers(0, 8)), float(g.uniform(0, 1))))
    return sorted(L, key=lambda q: q[1])
YUVA = [_yuva(40+k) for k in range(3)]
def yuva(t, k, goz, koyu=.40, kalk=0., agiz=0., z=1., cx=960, cy=540):
    """kat kat uyuyan yılanlar; goz(x, y, r) 0..1. Gözler ayrı camda, karanlıkta parlar"""
    c, g = Cam(), Cam(); zemin(c, '1C1230', '2A1626'); rn = np.random.default_rng(k)
    [c.cz(egri([(x, y), (x+40, y-10), (x+90, y+4)], False, 1.), 5, R('4A2A3A'), uc=.2, ucb=.2) for x, y in zip(rn.uniform(-50, W, 60), rn.uniform(0, H, 60))]
    with kam(c, cx, cy, z), kam(g, cx, cy, z):
        for x, y, s, i, r in YUVA[k]:
            v = goz(x, y, r); a = 1 if i % 2 else -1; r1, r2 = RK[i % 6]; nf = 1+.012*math.sin(t*1.6+r*7); bk = -.15-.75*kalk*(.6+.4*r)
            with c.yer(x, y, s*nf, 0, a), g.yer(x, y, s*nf, 0, a):
                P = [((78-q*3.15)*math.cos(q*.52+i)*1.25, (78-q*3.15)*math.sin(q*.52+i)*.62) for q in range(0, 20)]; h = 30*kalk*(.5+r); yilancik(c, P[:-1]+[(P[-1][0]+14, P[-1][1]-26-h*.6), (P[-1][0]+44, P[-1][1]-34-h)], 30, r1, r2, goz=0., bak=bk, agiz=agiz*v)
                if v > .02:
                    with g.yer(P[-1][0]+44, P[-1][1]-34-h, 30*.92/20, bk): q = oval(8, -4-(3 if agiz*v > .1 else 0), 6.4, 6.4*v); g.yal(q, (1., .86, .42)); g.cz(q, 2.4); g.dol(oval(8.6, -4-(3 if agiz*v > .1 else 0), 1.7, 5.*v), SIYAH)
    return ust(g.diz(), kis(c.diz(), koyu))
def E3(t):
    """toprağın altı: uyuyan yılanların gözü aralanmış; 'söylemedi, dedim' ile kapanır"""
    a0 = Z['E02'][1]+.62; k = Z['E03'][1]; u = hat(t, a0, B['F']); L = yuva(t, 0, lambda x, y, r: gir(hat(t, a0+.05+r*.45, a0+.25+r*.45))*(1-yum_(t, k-.45+.35*r, k-.1+.35*r)), .42, .5*yum_(t, a0+.2, a0+.9)*(1-yum_(t, k-.3, k+.4)), z=1.25+.06*u)
    return dict(L=L, isik=(.1, .2), parlak=1.1, goz=(960, 540, 1150, .45), son_kar=min(1., 1.2-yum_(t, k+.5, B['F'])*1.2))
