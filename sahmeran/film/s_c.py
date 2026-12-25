"""C: aşağıdaki bahçe. Kalabalık, ona açılan yol, halka, yıllar, söz, bakış, merdiven."""
from ortak import *
def nar(c, x, y, r, ac=0.):
    q = egri([(x, y-r), (x+r*.95, y-r*.35), (x+r*.8, y+r*.7), (x, y+r), (x-r*.8, y+r*.7), (x-r*.95, y-r*.35)], True, 1.); c.konturlu(q, KIRMIZI, max(3, r*.14)); c.konturlu(cok([(x-r*.3, y-r*.85), (x-r*.42, y-r*1.4), (x-r*.1, y-r*1.12), (x, y-r*1.5), (x+r*.1, y-r*1.12), (x+r*.42, y-r*1.4), (x+r*.3, y-r*.85)]), R('E0702A'), max(2.5, r*.1))
    q = oval(x+r*.1, y+r*.1, r*.42, r*.5); c.yaldizli(q, w=max(2.5, r*.1)); [c.dol(daire(x+r*(.1+.2*math.cos(a)), y+r*(.1+.26*math.sin(a)), r*.1), KIRMIZI) for a in np.arange(6)]
def agac(c, x, y, h, ayna=1, u=1., faz=0., tohum=1):
    """hayat ağacı: kıvrılan dallar, folyo yapraklar, narlar"""
    g = np.random.default_rng(tohum)
    with c.yer(x, y, h/900., 0, ayna):
        G = [(-20, 40), (10, -160), (-30, -360), (40, -560), (150, -700)]; q = boru(G, [120, 74, 58, 44, 20], 60); c.konturlu(q, R('4A2A5E'), 8)
        with c.icinde(q): [c.cz(egri([(-80+k*26, 60), (-40+k*22, -200), (-70+k*24, -400), (20+k*18, -620)], False, 1.), 4, R('7A4E92')) for k in range(6)]
        D = [([(0, -180), (-120, -260), (-250, -230), (-320, -330), (-240, -400)], .0), ([(-20, -330), (120, -390), (260, -330), (360, -430), (290, -520)], .1), ([(0, -450), (-130, -520), (-270, -500), (-350, -610), (-260, -690)], .2), ([(70, -590), (200, -640), (330, -590), (430, -700), (360, -790)], .3), ([(100, -650), (40, -780), (-100, -800), (-150, -900), (-40, -950)], .4), ([(140, -690), (250, -790), (230, -900), (330, -960)], .5)]
        for i, (P, g0) in enumerate(D): v = min(1., max(0., u*1.5-g0)); dal(c, P, v, w=22, yap=9, yL=100, cic=(AK, PEMBE, NARC)[i % 3], cr=44, faz=faz+i, yr=(R('1E9A66'), YESIL)); v > .95 and nar(c, P[2][0]+10, P[2][1]+74, 34)
@bellek
def c_uzak():
    """en arka cam: mağara tavanı, asılı ışıklar, uzakta sarılmış dev gövdeler"""
    c = Cam(2700, 1320); c.gecis(kutu(0, 0, 2700, 1320), (0, 0), (0, 1200), R('0A1030'), R('0E5A54')); g = np.random.default_rng(31)
    for i in range(150): x, y = g.uniform(0, 2700), g.uniform(60, 900); r = float(g.choice([3.5, 5, 8, 12], p=[.4, .35, .2, .05])); c.yaldizli(daire(x, y, r), (.5, 1., .72) if i % 4 == 0 else ALTIN, max(2, r*.2))
    for k, (x, y, r) in enumerate(((560, 1060, 420), (1350, 1100, 560), (2160, 1060, 430))): o = Omurga([(x+r*math.cos(a), y+r*.92*math.sin(a)) for a in np.linspace(math.pi*1.02, math.pi*1.98, 9)], [(0, 60), (.5, 84), (1, 60)]); govde(c, o, 46, 4, paleti=(R('0C4A50'), R('125A5A')), karin=False)
    for i in range(40): x = i*70+g.uniform(-20, 20); h = g.uniform(60, 250)*(1.3 if abs(x-1350) > 500 else .7); w = g.uniform(34, 62); q = egri([(x-w, -20), (x-w*.5, h*.5), (x, h), (x+w*.5, h*.5), (x+w, -20)], True, .8); c.konturlu(q, (R('1A1F4A'), R('2A1F52'), R('16305A'))[i % 3], 6); c.yaldizli(daire(x, h+7, 7), w=3)
    for x, y in ((330, 330), (760, 240), (1130, 330), (1570, 330), (1940, 240), (2370, 330)): c.cz(cok([(x, -10), (x, y-40)], False), 5, SIYAH, uc=1, ucb=1); q = egri([(x-14, y-40), (x+14, y-40), (x+40, y), (x+22, y+44), (x-22, y+44), (x-40, y)], True, .9); c.yaldizli(q, (1., .82, .4), 6); c.cz(egri([(x-38, y), (x, y+10), (x+38, y)], False, 1.), 4); [c.cz(cok([(x+k, y-36), (x+k*2.2, y+40)], False), 3) for k in (-10, 0, 10)]; c.konturlu(daire(x, y+56, 8), KIRMIZI, 3.5)
    return c.levha()
@bellek
def c_orta():
    c = Cam(2700, 1320); agac(c, 420, 1200, 1050, 1, tohum=2); agac(c, 2280, 1200, 1050, -1, tohum=3); P = [(x, 1010+16*math.sin(x*.006)) for x in range(-40, 2760, 50)]; c.dol(cok(P+[(2760, 1340), (-40, 1340)]), R('0C4A3A')); c.cz(cok(P, False), 7, uc=1, ucb=1); g = np.random.default_rng(6)
    for i in range(90): x, y = g.uniform(0, 2700), g.uniform(1040, 1310); (cicek(c, x, y, g.uniform(12, 24), (AK, PEMBE, NARC, KIRMIZI)[i % 4], n=5) if i % 3 else yaprak(c, x, y, 46, g.uniform(-2.6, -.6), YESIL))
    return c.levha()
@bellek
def c_on():
    c = Cam(2900, 1320); g = np.random.default_rng(9)
    for s, x0 in ((1, 60), (-1, 2840)): [dal(c, [(x0+s*a, 1340), (x0+s*(a+130), 1130), (x0+s*(a+20), 930), (x0+s*(a+150), 760), (x0+s*(a+50), 620)], 1., w=15, yL=130, cic=r, cr=70, faz=a) for a, r in ((0, PEMBE), (230, KIRMIZI))]
    for x in range(100, 2900, 190): yaprak(c, x, 1330, 190, -1.57+.5*math.sin(x), (ZUMRUT, YESIL)[(x//190) % 2]); yaprak(c, x+50, 1335, 160, -1.2+.4*math.sin(x*3), YESIL)
    return c.levha()
def bahce(c3, cx=W/2, cy=H/2, z=1.): 
    a, b, f = c3
    with kam(a, cx, cy, z, .4): a.koy(c_uzak(), -390, -100)
    with kam(b, cx, cy, z, .75): b.koy(c_orta(), -390, -100)
    if f is not None:
        with kam(f, cx, cy, z, 1.5): f.koy(c_on(), -490, -60)
RK = [(ZUMRUT, SARI), (MAVI, AK), (NARC, SARI), (R('7A2F6E'), PEMBE), (YESIL, AK), (R('B8202A'), SARI)]
@bellek
def dik(i, yon, faz=0):
    """ayağa kalkmış yılan: yon 'yan' | 'on'; faz 0..5 salınım"""
    r, r2 = RK[i % 6]; c = Cam(200, 420, 1.); s = math.sin(faz/6*2*math.pi)*10; P = [(150, 416), (60, 396), (54, 330), (128, 280), (120, 200), (76+s*.6, 150), (100+s, 86)]
    if yon == 'yan': yilancik(c, P, 44, r, r2, bak=-.06, dil=1. if faz in (1, 4) else 0.)
    else:
        yilancik(c, P[:-1]+[(100+s, 96)], 44, r, r2, bas=.01)
        with c.yer(100+s, 78, 1.12):
            q = egri([(0, -40), (30, -32), (42, -4), (26, 26), (0, 42), (-26, 26), (-42, -4), (-30, -32)], True, 1.); c.konturlu(q, r, 5.5); c.yaldizli(cok([(0, -30), (9, -17), (0, -4), (-9, -17)]), w=3)
            for k in (1, -1): c.yaldizli(oval(k*21, -6, 11, 12), w=3.6); c.dol(oval(k*21, -6, 3, 10), SIYAH)
            c.cz(egri([(-15, 24), (0, 30), (15, 24)], False, 1.), 3.5); c.dol(daire(-5, 13, 2), SIYAH); c.dol(daire(5, 13, 2), SIYAH)
    return c.levha()
def _kalabalik():
    g = np.random.default_rng(14); L = []
    for k in range(9):
        n = 10+k*4; rx, ry = 330+k*150, 70+k*46
        for j in range(n): a = math.pi*(1.0+(j+.5+(k % 2)*.35)/n)+g.normal(0, .03); x, y = rx*math.cos(a), ry*math.sin(a); L.append((x+g.normal(0, 14), y+g.normal(0, 9), 1.06-.062*k+g.uniform(-.06, .06), int(g.integers(0, 6)), float(g.uniform(0, 1)), k))
    for j in range(15): L.append(((j-7)*150+g.normal(0, 26), 330+g.normal(0, 20)-abs(j-7)*13, 1.5+g.uniform(-.1, .12), int(g.integers(0, 6)), float(g.uniform(0, 1)), -1))
    return sorted(L, key=lambda q: q[1])
KAL = _kalabalik()
def kalabalik(c, x0, y0, t, don_t=1e9, ayir=0., hangi=None, gorun=None):
    """x0, y0: ortadaki insanın yeri; don_t: başların bize döndüğü an; ayir: ortadan ikiye açılma"""
    for x, y, s, i, r, k in KAL:
        if hangi and not hangi(k): continue
        if gorun is not None and gorun < k+r: continue
        X = x0+x+(1 if x >= 0 else -1)*ayir*(620-abs(x)*.34+(60 if k < 0 else 0))*(1 if abs(x) < 1500 else .3); g = don_t+r*.45+abs(x)/5200; v = hat(t, g, g+.22); yon = 'yan' if v < .5 else 'on'; e = abs(math.cos(v*math.pi)); ay = 1 if x < 0 else -1
        if k < 0 and v < .5: ay = 1 if x < 0 else -1
        c.koy(dik(i, yon, int((t*2.2+r*6) % 6)), X, y0+y+24*math.sin(ayir*math.pi)*r, s*.62, .03*math.sin(t*1.5+r*7), ay, mx=100, my=410) if e > .97 else koy_dar(c, dik(i, yon, 0), X, y0+y, s*.62, ay*max(.12, e))
def koy_dar(c, L, x, y, sc, ex):
    for q in c.T: q.save(); q.translate(x, y); q.scale(ex, 1)
    c.koy(L, 0, 0, sc, mx=100, my=410)
    for q in c.T: q.restore()
def oturan(c, x, y, sc=1., ayna=1, sakal=0., kafa_=None, don=.3, kollar=(), egik=0.):
    """bağdaş kurmuş Camsab"""
    with c.yer(x, y, sc, 0, ayna):
        for s in (-1, 1): desenli(c, boru([(s*30, -70), (s*170, -40), (s*120, 10), (-s*20, 6)], [96, 88, 70, 52]), R('2E7F8C'), R('F4EBD6'), 54, 'dal')
        kaftan(c, 0, -330, 300, en=(108, 170), r=R('2E7F8C'), desen=(R('F4EBD6'), 54, 'dal'), ic=SARI, kusak=KIRMIZI); c.konturlu(egri([(-30, -364), (30, -364), (36, -326), (0, -310), (-36, -326)], True, .7), TEN, 5); kafa(c, don*10, -450, .92, don, egik, 1, 'camsab', sakal=sakal, **(kafa_ or {})); [kolu(c, **{'r': R('2E7F8C'), 'desen': (R('F4EBD6'), 54, 'dal'), **k}) for k in kollar]
def C1(t):
    """göz açılır; binlerce yılan; sonra hepsi bize bakar"""
    T0 = B['C']; ac = max(yum_(t, T0+.15, T0+.8)*.35*(1-yum_(t, T0+.8, T0+1.05)), yum_(t, T0+1.15, T0+2.3)); z = kar(1.75, .86, yum_(t, Z['C01'][0]+.6, sz('C01', 'Binlerce', uc=1)+.4)); z -= .02*(t-T0); cy = kar(740, 560, yum_(t, Z['C01'][0]+.6, sz('C01', 'Binlerce', uc=1)+.4)); d = sz('C01', 'Siz')-.15; q_ = yum_(t, d-.1, d+1.6); z = kar(z, 1.42, q_); cy = kar(cy, 800, q_)
    a, b, f = Cam(), Cam(), Cam(); bahce((a, b, None), 960, cy, z); 
    with kam(b, 960, cy, z):
        kalabalik(b, 960, 860, t, d, hangi=lambda k: k >= 0)
        oturan(b, 960, 915, .60, don=.5*math.sin(t*1.1), kafa_=dict(kas=.9, bak=(math.sin(t*1.7), -.2), agiz=.25*(t < d), kirp=1. if 0 < (t-T0-3.) % 2.7 < .12 else 0.), kollar=[dict(P=[(-92, -310), (-190, -200), (-150, -60)], el_poz='uzan'), dict(P=[(92, -310), (190, -200), (150, -60)], el_poz='uzan', ayna=-1)])
    with kam(f, 960, cy, z, 1.35): kalabalik(f, 960, 900, t, d+.15, hangi=lambda k: k < 0)
    L = ust(f.diz(), ust(b.diz(), bulan(a.diz(), 2.2), .4), .5, 10, 18, 22)
    if ac < .999:                                                      # yılan gözünün yarığı: içeriye oradan bakarız
        k = Cam(); wn = 1500*ac**1.7+(6 if ac > .01 else 0); G_ = [(960+wn*max(0., 1-((y-540)/(760+500*ac))**2)**.9, y) for y in range(-60, H+80, 30)]; kn = [(x+34, y) for x, y in G_]
        for s_ in (1, -1): k.yal(cok([(960+s_*(x-960), y) for x, y in G_]+[(960+s_*2100, H+80), (960+s_*2100, -60)]), (1., .80, .34)); k.cz(cok([(960+s_*(x-960), y) for x, y in G_], False), 26, SIYAH, uc=1, ucb=1); [k.cz(egri([(960+s_*(wn+70+q*95), -60), (960+s_*(wn+30+q*80), 540), (960+s_*(wn+70+q*95), 1140)], False, 1.), 5, R('7A4A10'), uc=.6, ucb=.6) for q in range(1, 9)]
        L = ust(k.diz(), L, .5, 0, 0, 24)
    return dict(L=L, isik=(.3*math.sin(t*.5), -.25), parlak=1.15+.8*(1-hat(t, T0, T0+2.6)), arka=.12)
def C2(t):
    """el, çiçeklerin arasında; yılan parmakların çevresinden dolaşır, değmez"""
    a0 = Z['C02'][0]-.55; u = hat(t, a0, Z['C03'][0]+.4); a, b = Cam(), Cam(); zemin(a, '0B3A38', '0A5144'); g = np.random.default_rng(4)
    for i in range(70): x, y = g.uniform(-40, W+40), g.uniform(-20, H+20); (cicek(a, x, y, g.uniform(20, 46), (AK, PEMBE, NARC, KIRMIZI, SARI)[i % 5], n=5+(i % 2), rot=i+.04*math.sin(t+i)) if i % 2 else yaprak(a, x, y, g.uniform(70, 130), g.uniform(-3, 3), (YESIL, ZUMRUT)[i % 4 == 1]))
    with kam(b, 960, 540, 1.0+.05*u):
        kolu(b, [(-260, 1180), (140, 900), (520, 690)], (300, 230, 170), R('2E7F8C'), (R('F4EBD6'), 96, 'dal'), ALTIN, 'uzan', 1.95, True, rot=1.02, cizgi=1.)
        Y0 = np.array([(2300, 250), (1960, 420), (1700, 250), (1420, 120), (1150, 130), (920, 190), (760, 120), (620, 250), (420, 330), (240, 180), (60, 250), (-240, 120), (-560, 200)], float); q = ornekle(egri(Y0, False, 1.), 400); bas = kar(120, 396, ss(u)*.35+u*.65); n = 150; i1 = int(bas); i0 = max(0, i1-n); P = q[i0:i1:9]; w = np.array([math.sin(k*.5+t*4)*6 for k in range(len(P))])[:, None]; yilancik(b, [tuple(p) for p in P+w*np.array([.2, 1.])], 74, ZUMRUT, SARI, dil=1. if (t*1.7) % 1 < .3 else 0., kont=8)
        q2 = ornekle(egri([(2300, 900), (1900, 960), (1600, 860), (1380, 760), (1250, 880), (1100, 1000), (860, 960), (640, 1120)], False, 1.), 300); i1 = int(kar(70, 290, u)); yilancik(b, [tuple(p) for p in q2[max(0, i1-90):i1:8]], 46, MAVI, AK, kont=7)
    return dict(L=ust(b.diz(), bulan(a.diz(), 2.4), .5, 14, 20, 20), isik=(-.3+.5*u, -.2), arka=.05, kx=.3*u)
def sahmeran_on(c, x, y, s, t, u=1., **k):
    """karşıdan gelişi: gövde arkasında kıvrıla kıvrıla uzağa iner"""
    P = [(960+(1-i/11)**1.1*0+(190*math.sin(i*1.25-t*2.2)*(i/11)**1.1*s*(1 if i < 10 else .25)), kar(560, y+250*s, (i/11)**1.7)) for i in range(12)]; P[-1] = (x, y+215*s); P[-2] = (x+30*s*math.sin(t*2.2), y+330*s); P = [(a+(x-960)*(i/11), b) for i, (a, b) in enumerate(P)]; e = 118*s; o = Omurga(P, [(0, 5), (.35, e*.34), (.7, e*.8), (.88, e*1.05), (1, e*.6)]); govde(c, o, max(9, 46*s), 6, kay=t*70*s); yuz(c, x, y, s, t, **k)
def C3(t):
    """kalabalık açılır; arkadaki dev gövde kaymaya başlar, ucunda o yükselir"""
    a0 = Z['C03'][0]-.35; ay = yum_(t, a0+.35, a0+1.7); g = a0+.75; e_ = sz('C03', 'Yüzü')-.1; u = hat(t, g, e_); v = gir(u)*.35+.65*ss(u); z = kar(.92, 1.04, v); a, b, f, m = Cam(), Cam(), Cam(), Cam(); s = kar(.80, 1.50, v); y = kar(1330, 560, v); x = 960+46*math.sin(u*math.pi*1.5)*(1-u)
    with kam(a, 960, 560, z, .4):
        a.koy(c_uzak(), -390, -100); o = Omurga([(960+560*math.cos(q), 1000+515*math.sin(q)) for q in np.linspace(math.pi*1.02, math.pi*1.98, 9)], [(0, 60), (.5, 88), (1, 60)]); govde(a, o, 46, 4, kay=260*ss(hat(t, a0, e_))*2.2, paleti=(R('0C4A50'), R('125A5A')), karin=False)
    with kam(m, 960, 560, z):
        if u > 0: q = [(x+120*math.sin(i*1.1-t*2.2)*(1-i/6)*.8, 1500-i*(1500-y-240*s)/6) for i in range(7)]; govde(m, Omurga(q, [(0, 150*s), (.6, 122*s), (1, 78*s)]), 44*s, 6, kay=t*90); yuz(m, x, y, s, t, bak=(0, .15), sal=.4*math.sin(t*2.), kirp=.9*(1-yum_(t, g+.6, g+1.1)))
    with kam(b, 960, 560, z, .75): b.koy(c_orta(), -390, -100)
    with kam(b, 960, 560, z): kalabalik(b, 960, 880, t, ayir=ay, hangi=lambda k: k >= 0)
    with kam(f, 960, 560, z, 1.35): kalabalik(f, 960, 960, t, ayir=ay*1.15, hangi=lambda k: k < 0)
    return dict(L=ust(f.diz(), ust(b.diz(), ust(m.diz(), bulan(a.diz(), 2.0), .5, 12, 18, 22), .4), .5, 10, 18, 22), isik=(.35*math.sin(t*.7), -.3+.1*v), parlak=1.05+.55*v, arka=.10)
@bellek
def tablo_zemin():
    c = Cam(2700, 1320); c.gecis(kutu(0, 0, 2700, 1320), (0, 0), (0, 1320), R('0C2A48'), R('0B5B4C')); g = np.random.default_rng(3); [yildiz(c, g.uniform(0, 2700), g.uniform(0, 1300), float(g.choice([4, 6, 9])), i) for i in range(120)]; return c.levha()
def tablo_govde(c, t, kay=0.):
    o = Omurga([(610, 590), (560, 730), (690, 860), (960, 880+8*math.sin(t*1.3)), (1240, 800-8*math.sin(t*1.3)), (1500, 830), (1660, 700), (1600+10*math.sin(t*1.7), 500), (1430+14*math.sin(t*1.7), 450+6*math.sin(t*2))], [(0, 56), (.12, 104), (.45, 118), (.75, 74), (1, 30)])
    for i, a in enumerate((.24, .36, .50, .62)): P = o.nok(o.L*a, .8); s = 6*math.sin(t*2+i*1.4); b = Omurga([P, P+np.array([-10, 50]), P+np.array([26+s, 84]), P+np.array([70+s, 88])], [(0, 38), (1, 18)], 60); govde(c, b, 24, 3); yilanbasi(c, *(P+np.array([84+s, 86])), .56, .05, dil=1. if (t*1.3+i*.4) % 1 < .35 else 0.)
    govde(c, o, kay=kay); E = o.P[-1]; yilanbasi(c, E[0]-20, E[1]-4, 1.15, .12+.05*math.sin(t*1.7), -1, tac=True, dil=1. if (t*.9) % 1 < .4 else 0.)
def C3b(t):
    """yüzü insandı, gerisi yılan: kamera gövdeyi kuyruktan yüze kadar okur, sonra bütünü gösterir"""
    a0 = sz('C03', 'Yüzü')-.3; g = sz('C03', 'gerisi')-.1; u = yum_(t, g, g+1.3); v = yum_(t, g+1.5, g+3.4); X = np.interp(u, (0, .5, 1), (610, 1100, 1500)); Y_ = np.interp(u, (0, .5, 1), (432, 790, 560)); z = kar(kar(1.6, 1.7, u), 1.0, v); X, Y_ = kar(X, 960, v), kar(Y_, 540, v); a, b = Cam(), Cam(); dl = yum_(t, a0, a0+3.6)
    with kam(a, X, Y_, z, .7):
        a.koy(tablo_zemin(), -390, -120)
        for i, (P, r) in enumerate([([(70, 1050), (170, 860), (120, 700), (230, 600), (200, 470)], KIRMIZI), ([(60, 60), (240, 150), (300, 270), (190, 340), (150, 260)], AK), ([(860, 20), (980, 170), (1120, 150), (1190, 260), (1090, 330)], PEMBE), ([(1880, 40), (1690, 130), (1560, 100), (1500, 210), (1600, 270)], NARC), ([(1860, 1080), (1800, 860), (1850, 720), (1780, 600), (1840, 480)], PEMBE), ([(900, 560), (1010, 470), (1150, 480), (1210, 590), (1120, 640)], NARC), ([(330, 1100), (420, 930), (380, 840)], AK)]): dal(a, P, min(1., dl*1.4-.05*i), cic=r, faz=t+i)
    with kam(b, X, Y_, z): tablo_govde(b, t, kay=t*20); yuz(b, 610, 420, .98, t, kirp=1. if 0 < t-g-3.6 < .13 else 0., bak=(.5*v, .1), sal=.3*math.sin(t*1.4), agiz=0.)
    return dict(L=ust(b.diz(), bulan(a.diz(), .9), .45, 12, 16, 16), isik=(-.35+.7*yum_(t, g, g+3.), -.22), parlak=1.15+.5*v, arka=.06, kx=.6*(X-960)/600)
def omurlar(c, r='B98058'):
    """sırtın çizgileri: kesik kesik omurlar, kürek kemikleri"""
    [c.cz(egri([(948, 440+k*62), (960, 450+k*62), (972, 440+k*62)], False, 1.), 6, R(r), uc=.3, ucb=.3) for k in range(4)]; [c.cz(egri([(960+k*170, 520), (960+k*262, 560), (960+k*300, 660)], False, 1.), 7, R(r), uc=.2, ucb=.1) for k in (1, -1)]
def halka(c, x, y, r, t, kay, yL=.96, kalin=74, acik=(1.18*math.pi, 2.72*math.pi)):
    """Şahmeran'ın gövdesi çember olur; pullar akar"""
    L_ = r*(acik[1]-acik[0]); bo = 520/(520+L_); o = Omurga([(x-260, y+70), (x-292, y+176), (x-372, y+140), (x-404, y+10), (x-388, y-110)]+[(x+r*math.cos(a), y+r*yL*math.sin(a)) for a in np.linspace(acik[0], acik[1], 17)], [(0, 40), (bo*.4, 52), (bo, kalin*.9), (kar(bo, 1, .5), kalin), (kar(bo, 1, .84), kalin*.6), (1, 22)], 340)      # gövde boynundan çıkar; govde(c, o, 40, 5, kay=kay); return o
def ikili(t, sakal, kay, u_cicek, **k):
    """halkanın içinde ikisi: C04 ve C06 aynı düzen"""
    a, b = Cam(), Cam(); z = k.get('z', 1.); 
    with kam(a, k.get('cx', 960), k.get('cy', 560), z, .5): a.koy(c_uzak(), -390, -100)
    with kam(b, k.get('cx', 960), k.get('cy', 540), z):
        x, y, r = 960, 560, 400; b.dol(daire(x, y, r), R('0A2E3C')); 
        with b.icinde(daire(x, y, r)): [b.cz(daire(x, y, q), 4, R('1F5A66', 150)) for q in (120, 200, 280, 350)]; b.dol(cok([(500, 850), (1420, 850), (1420, 1000), (500, 1000)]), R('0C4A3A')); b.cz(cok([(500, 850), (1420, 850)], False), 6, uc=1, ucb=1); [cicek(b, 600+i*76, 872+(i % 3)*18, 17, (AK, PEMBE, NARC)[i % 3], n=5) for i in range(11)]
        for i in range(12):
            an = -math.pi/2+i*math.pi/6; v = min(1., max(0., u_cicek*12-i)) if u_cicek <= 1 else 1.; s_ = k.get('solar', 0.); v2 = min(1., max(0., s_*12-i)); X, Y_ = x+(r+118)*math.cos(an), y+(r+118)*math.sin(an)*.96
            if v > 0: rr = (AK, PEMBE, NARC, KIRMIZI)[i % 4]; cicek(b, X, Y_+v2*30, 50*esnek(v)*(1-.45*v2), rr if v2 < .5 else R('7A5A3A'), n=6, rot=an+.1*math.sin(t+i))
        o = halka(b, x, y, r, t, kay); E = o.P[-1]; T_ = o.T[-1]; yilanbasi(b, E[0], E[1], .92, math.atan2(T_[1], T_[0]), 1, tac=True, dil=1. if (t*.9) % 1 < .4 else 0.)
        oturan(b, 1100, 880, .78, -1, sakal, k.get('kafa'), k.get('don', .5), k.get('kollar', ()), egik=k.get('egik', 0.))
        yuz(b, 700, 450, .80, t, bak=k.get('bak', (.9, .45)), kirp=k.get('kirp', 0.), agiz=k.get('agiz', 0.), sal=.2*math.sin(t*1.3))
    return ust(b.diz(), bulan(a.diz(), 2.2), .5, 10, 16, 20)
soyler = lambda t, i: max(0., math.sin(t*17)*.5+.35+.3*math.sin(t*29)) if any(a <= t <= b for _, a, b in W_[i]) else 0.
def C4(t):
    a0 = Z['C04'][0]-.5; u = yum_(t, a0, a0+4); L = ikili(t, 0., t*26, yum_(t, a0+.3, Z['C04'][1]+.4), z=kar(1.86, 1.62, u), cx=kar(900, 925, u), cy=kar(590, 575, u), kafa=dict(kas=.9*(1-u), bak=(.8, -.5), kirp=1. if 0 < t-a0-2.2 < .13 else 0.), agiz=.8*soyler(t, 'C04')*(not sz('C04', 'dedi') <= t < sz('C04', 'dedi', uc=1)), kollar=[dict(P=[(-92, -310), (-160, -200), (-60, -110)], el_poz='tut'), dict(P=[(92, -310), (160, -200), (60, -100)], el_poz='tut')], kirp=.12)
    return dict(L=L, isik=(.2*math.sin(t*.8), -.25), parlak=1.15, arka=.08)
def C5(t):
    """yüzü; sonra Camsab'ın kendi elleri"""
    k0 = sz('C05', 'dedi')-.05; c = Cam()
    if t < k0:
        a0 = Z['C05'][0]-.45; u = hat(t, a0, k0); a = Cam()
        with kam(a, 1100, 560, 1.7, .5): a.koy(c_uzak(), -390, -100)
        with kam(c, 960, 540, 1.+.07*u): yuz(c, 960, 640, 1.72, t, bak=(.15, kar(0, .75, yum_(t, k0-1.0, k0-.3))), kirp=.18+.10*u, agiz=.75*soyler(t, 'C05'), kas=.35, sal=.2*math.sin(t))
        return dict(L=ust(c.diz(), bulan(a.diz(), 4.), .5, 14, 18, 24), isik=(.25-.5*u, -.3), parlak=1.1)
    v = gir(hat(t, k0-.05, k0+.7)); ci = yum_(t, k0+.3, k0+1.7); d = 5*math.sin(t*1.1); zemin(c, '0C2438', '0B4A44'); [cicek(c, x, y, r, k, n=5, rot=.03*math.sin(t+x)) for x, y, r, k in ((190, 210, 40, AK), (1730, 190, 46, PEMBE), (960, 130, 34, NARC), (420, 90, 28, PEMBE), (1480, 80, 30, AK), (90, 620, 36, NARC), (1840, 640, 36, AK))]
    for s in (1, -1): Y_ = kar(1500, 640, v)+d*s; kol2(c, (960-s*560, Y_+1000), (960-s*330, Y_), 2.7, s*.10+.01*math.sin(t*1.7), 'uzan', s, (330, 290, 236), R('2E7F8C'), (R('F4EBD6'), 110, 'dal'), avuc=True, uctan=False, dirsek=(960-s*440, Y_+720), cizgi=ci)
    return dict(L=c.diz(), isik=(-.3+.6*hat(t, k0, k0+3), -.1), parlak=1.2, goz=(960, 640, 1000, .5), arka=.05)
def C6(t):
    """yıllar: çember döner, çiçekler açar solar, sakal uzar"""
    a0 = Z['C06'][0]-1.1; a1 = Z['C07'][0]-.35; u = hat(t, a0+.7, a1); h = u*u*(3-2*u); p = min(3, int(hat(t, a0+1.7, a1-.3)*4*.999)) if t > a0+1.7 else 0; ko = lambda P0, P1, e0='tut', e1='tut', **q: [dict(P=P0, el_poz=e0), dict(P=P1, el_poz=e1, **q)]; Lk, Rk = [(-92, -310), (-160, -200), (-60, -110)], [(92, -310), (170, -240), (180, -330-26*math.sin(t*5))]
    POZ = [dict(kafa=dict(bak=(.7, -.3), kas=.6, gul=.2), kollar=ko(Lk, [(92, -310), (190, -230), (96, -372)]), egik=.06), dict(kafa=dict(bak=(.8, -.2), gul=1.6, agiz=.7*abs(math.sin(t*9)), kas=.5), kollar=ko(Lk, Rk, 'tut', 'uzan'), egik=-.05), dict(kafa=dict(kirp=1., gul=.1), kollar=ko(Lk, [(92, -310), (160, -190), (50, -120)]), egik=.24+.02*math.sin(t*1.6)), dict(kafa=dict(bak=(-.2, -1.), gul=-.8, kas=.9), kollar=ko(Lk, [(92, -310), (160, -190), (50, -120)]), egik=-.10, don=-.2)][p]
    if t < a0+1.3: POZ = dict(kafa=dict(bak=(.8, -.5)), kollar=ko([(-92, -310), (-160, -200), (-60, -110)], [(92, -310), (160, -200), (60, -100)]))
    L = ikili(t, (0., .16, .34, .5)[p], t*26+2600*h, (u*3) % 1.0 if u < 1 else 1., solar=((u*3) % 1.0)*1.6-.9 if u < .98 else 0., z=kar(1.62, 1.0, yum_(t, a0+.1, a0+2.6))+.04*u, cx=kar(925, 960, yum_(t, a0+.1, a0+2.6)), cy=kar(575, 540, yum_(t, a0+.1, a0+2.6)), agiz=.4*max(0, math.sin(t*8+2))*(p != 2), kirp=.12 if p != 2 else .55, bak=(.9, .45) if p != 3 else (.5, -.2), **POZ)
    return dict(L=L, isik=(.5*math.sin(t*2.6), -.25+.1*math.cos(t*2.6)), parlak=1.2, arka=.08*math.sin(t*2.6))
def C7(t):
    """ev özlemi: duvara parmakla ev çizer"""
    a0 = Z['C07'][0]-.35; g0 = Z['C07'][0]+.2; c = Cam(); zemin(c, '10162E', '12323E'); g = np.random.default_rng(2); [c.cz(egri([(x, y), (x+40, y-12), (x+90, y+4)], False, 1.), 4, R('1E4A5A'), uc=.2, ucb=.2) for x, y in zip(g.uniform(0, W, 60), g.uniform(0, H, 60))]
    EV = [([(1060, 760), (1060, 470), (1480, 470), (1480, 760), (1060, 760)], True), ([(1010, 480), (1270, 270), (1530, 480)], True), ([(1200, 760), (1200, 620), (1235, 580), (1270, 576), (1305, 582), (1338, 620), (1338, 760)], False), ([(1100, 560), (1165, 560), (1165, 630), (1100, 630), (1100, 560)], True), ([(1385, 560), (1450, 560), (1450, 630), (1385, 630), (1385, 560)], True), ([(1400, 370), (1400, 290), (1440, 290), (1440, 400)], True), ([(1420, 270), (1440, 230), (1400, 200), (1440, 160), (1420, 120)], False), ([(960, 764), (1150, 758), (1400, 768), (1640, 760)], False), ([(1620, 760), (1600, 600), (1650, 470), (1700, 600), (1680, 760)], False)]
    son = el_yaz(c, EV, yum_(t, g0, Z['C07'][1]+.1), 13); ay = yum_(t, a0, Z['C08'][0])
    kaftan(c, 500, 830, 700, en=(270, 420), r=R('2E7F8C'), desen=(R('F4EBD6'), 96, 'dal'), ic=SARI, kusak=None, w=9); c.konturlu(egri([(440, 740), (560, 740), (580, 830), (500, 870), (420, 830)], True, .7), TEN, 8); kafa(c, 500, 480, 1.95, .5, .04, 1, 'camsab', sakal=.42, bak=(.7, -.2-.2*ay), kas=.8, agiz=.9*soyler(t, 'C07')*(sz('C07', 'bırak') <= t <= sz('C07', 'gideyim', uc=1)), ter=0., kirp=1. if 0 < t-g0-1.5 < .13 else 0.)
    if son and t < Z['C07'][1]+.1: kol2(c, (640, 1010), (son[0]-4, son[1]+8), .92, 1.02+.0002*(son[1]-500), 'isaret', 1, (180, 140, 88), R('2E7F8C'), (R('F4EBD6'), 78, 'dal'), yon=-1)
    return dict(L=c.diz(), isik=(.1+.3*ay, -.1), parlak=1.25, goz=(1000, 520, 900, .42))
def yakin_yuz(t, a0, a1, sc=1.72, zz=.08, **k):
    c, a = Cam(), Cam(); u = hat(t, a0, a1)
    with kam(a, 760, 500, 1.7, .5): a.koy(c_uzak(), -390, -100)
    with kam(c, 960, 540, 1.+zz*u): yuz(c, 960, 640, sc, t, **k)
    return ust(c.diz(), bulan(a.diz(), 4.), .5, 14, 18, 24)
def C8(t): a0, a1 = Z['C08'][0]-.45, Z['C09'][0]; return dict(L=yakin_yuz(t, a0, a1, bak=(.7, .05), kirp=.30, kas=-.4, agiz=.75*soyler(t, 'C08')), isik=(-.3, -.25), parlak=1.05)
def C9(t):
    c, a = Cam(), Cam(); a0 = Z['C09'][0]-.35; u = hat(t, a0, Z['C10'][0]); zemin(a, '0C2438', '0B4A44')
    with kam(a, 1200, 560, 1.7, .5): a.koy(c_uzak(), -390, -100)
    with kam(c, 960, 540, 1.+.06*u): kaftan(c, 960, 900, 800, en=(330, 500), r=R('2E7F8C'), desen=(R('F4EBD6'), 110, 'dal'), ic=SARI, kusak=None, w=9); c.konturlu(egri([(890, 800), (1030, 800), (1050, 900), (960, 940), (870, 900)], True, .7), TEN, 8); kafa(c, 960, 520, 2.5, -.3, 0, 1, 'camsab', sakal=.5, bak=(-.6, -.1), kas=.3, agiz=.6*soyler(t, 'C09')); v = gir(hat(t, a0, a0+.5)); kolu(c, [(1700, 1320), (1560, 1180), (kar(1400, 1190, v), kar(1300, 985, v))], (210, 180, 120), R('2E7F8C'), (R('F4EBD6'), 90, 'dal'), ALTIN, 'uzan', 1.25, False, rot=-1.25)
    return dict(L=ust(c.diz(), bulan(a.diz(), 4.), .5, 14, 18, 24), isik=(.3, -.2), parlak=1.05)
def C10(t):
    """uzun uzun baktı: altın göz, yarığın içinde Camsab; sonra kapak iner"""
    a0 = Z['C10'][0]-.4; a1 = sz('C10', 'Sonra')-.25; u = hat(t, a0, a1); c = Cam(); zemin(c, '0C2438', '0B3A44'); z = kar(4.6, 6.4, ss(u)); 
    with c.yer(960-(56*1.)*z, 560+15*z, z): yuz(c, 0, 0, 1., t, kirp=.05+.10*u+.9*yum_(t, a1-.35, a1), bak=(0, 0), sac=True, tac=True)
    X = 960; Y_ = 560; 
    if t < a1-.33:
        r = kar(16, 11, u)*z/4.6*4.6/4.6; ku = kar(1., .55, yum_(t, a0+.6, a1-.4)); q = oval(X, Y_-0*z, 4.6*z*1.9*ku, 18*z); c.dol(q, R('07060A'))
        with c.icinde(q): c.allik(X, Y_+30, 120, 'E9AE2B', 60); insan(c, X, Y_+118, .27, 1, 'camsab', 'camsab', kafa_=dict(sakal=.5), kollar=[dict(P=[(-92, -420), (-150, -300), (-80, -210)], el_poz='tut'), dict(P=[(92, -420), (150, -300), (80, -210)], el_poz='tut')])
        c.cz(q, 9); c.dol(daire(X-44, Y_-52, 15), AK)
    return dict(L=c.diz(), isik=(-.45+.9*u, -.15), parlak=1.35, vin=.8)
def basamak(c, i, x, y, w, t):
    r, r2 = RK[i % 6]; P = [(x-w*.5*(1 if i % 2 else -1), y+10), (x-w*.25*(1 if i % 2 else -1), y-6), (x, y+4), (x+w*.25*(1 if i % 2 else -1), y-6), (x+w*.5*(1 if i % 2 else -1), y-4)]; yilancik(c, P, 40*w/420, r, r2, dil=1. if (t*1.2+i*.37) % 1 < .2 else 0.)
def C10b(t):
    """yolu gösterdi: yılanlar basamak olur, yukarıda bir ışık"""
    a0 = sz('C10', 'Sonra')-.25; a1 = Z['C11'][0]+1.55; u = hat(t, a0, a1); a, b = Cam(), Cam(); 
    with kam(a, 960, 500-60*u, 1.05, .5): a.koy(c_uzak(), -390, -100)
    N = 15; g = lambda i: gir(hat(t, a0+.05+i*.07, a0+.55+i*.07)); Q = [(960+150*math.sin(i*.42)*(1-i/18), kar(1000, 215, (i/(N-1))**.8), kar(560, 150, i/(N-1))) for i in range(N)]
    b.yal(egri([(880, 150), (900, 70), (960, 40), (1020, 70), (1040, 150), (1020, 215), (900, 215)], True, 1.), (1., .95, .75)); b.cz(egri([(880, 150), (900, 70), (960, 40), (1020, 70), (1040, 150), (1020, 215), (900, 215)], True, 1.), 9)
    for i, (x, y, w) in list(enumerate(Q))[::-1]: v = g(i); basamak(b, i, x+(1-v)*(900 if i % 2 else -900), y, w, t)
    p = kar(0., 12.6, hat(t, a0+.9, a1+.35)); i = int(min(p, N-2)); f = p-i; x = kar(Q[i][0], Q[i+1][0], f); y = kar(Q[i][1], Q[i+1][1], f)-10*abs(math.sin(p*math.pi)); s = kar(Q[i][2], Q[i+1][2], f)/560*.72; arkadan(b, x, y, s, t, p)
    h = Cam(); h.dol(cok([(900, 190), (1020, 190), (1420, 1140), (500, 1140)]), R('F6D98A', 120)); h.dol(cok([(930, 190), (990, 190), (1160, 1140), (760, 1140)]), R('FFF0C0', 90)); hu = bulan(h.diz(), 22); return dict(L=ust(b.diz(), ust(hu, bulan(a.diz(), 2.2)), .4, 10, 16, 18), isik=(.0, -.35), parlak=1.3, goz=(960, 420, 1000, .5))
def arkadan(c, x, y, s, t, p=0., bas=True):
    """sırtı dönük Camsab"""
    with c.yer(x, y, s):
        for k in (1, -1): o = k*44; h = max(0, math.sin(p*math.pi+(k > 0)*math.pi))*26; c.konturlu(egri([(o-26, -60-h), (o+26, -60-h), (o+28, 4-h), (o, 14-h), (o-28, 4-h)], True, .7), R('7A4A22'), 6)
        q = egri([(-46, -476), (-120, -436), (-118, -250), (-150, -70), (-160, -30), (160, -30), (150, -70), (118, -250), (120, -436), (46, -476)], True, .7); desenli(c, q, R('2E7F8C'), R('F4EBD6'), 54, 'dal', w=7); desenli(c, egri([(-120, -270), (0, -256), (120, -270), (122, -222), (0, -208), (-122, -222)], True, .6), KIRMIZI, SARI, 34, 'baklava', w=5.5)
        for k in (1, -1): desenli(c, boru([(k*100, -420), (k*165, -320), (k*150, -200+14*math.sin(p*math.pi*k))], [66, 54, 42]), R('2E7F8C'), R('F4EBD6'), 54, 'dal'); c.konturlu(daire(k*150, -180+14*math.sin(p*math.pi*k), 20), TEN, 5)
        c.konturlu(kutu(-34, -520, 34, -462, 12), TEN, 6); q = birles(*[daire(a, b-590, r) for a, b, r in ((0, 0, 96), (-80, -50, 44), (-40, -90, 46), (20, -98, 48), (76, -56, 44), (-94, 14, 36), (94, 14, 36), (-60, 66, 36), (0, 80, 38), (60, 66, 36))]); c.konturlu(q, SIYAH, 5); [c.cz(egri([(a-16, b-582), (a-2, b-602), (a+18, b-594), (a+10, b-578)], False, 1.), 4.5, LAC, uc=.3, ucb=.3) for a, b in ((-50, -50), (20, -70), (60, -10), (-60, 20), (0, 10), (30, 56), (-20, 60))]
def sirt_pul(c, x, y, sc, u, t=0., yay=1.):
    """sırtta beliren pullar: u 0..1"""
    g = np.random.default_rng(5)
    with c.yer(x, y, sc):
        for j in range(13):
            for i in range(-7, 8):
                a, b = i*40+(20 if j % 2 else 0), -236+j*39; d = math.hypot(a/(232+26*math.sin(j*1.3)), b/250); e = d*.72+g.uniform(0, .25)
                if d > 1.0: continue
                v = min(1., max(0., (u*1.25-e)*5))
                if v <= 0: continue
                k = esnek(v)*(1.06-.42*d**3); q = egri([(a-23*k, b-18*k), (a, b-24*k), (a+23*k, b-18*k), (a+19*k, b+13*k), (a, b+31*k), (a-19*k, b+13*k)], True, .9); (c.yal(q, ALTIN) if (i+j*2) % 3 == 0 else c.dol(q, (YESIL, ZUMRUT, MAVI)[(i+j) % 3])); c.cz(q, 4.6)
def C11(t):
    """sırta düşen damla: pul çıkar, su değince belli olur"""
    a0 = Z['C11'][0]+1.55; dm = sz('C11', 'Su')-.35; vur = dm+.42; c = Cam(); zemin(c, '0C1C34', '0B3E44'); [yildiz(c, x, y, 7, i, (.5, 1., .72)) for i, (x, y) in enumerate(zip(np.random.default_rng(1).uniform(0, W, 40), np.random.default_rng(2).uniform(0, H, 40)))]
    pu = yum_(t, a0+.25, a0+.6)*(1-yum_(t, a0+1.0, a0+1.5)); sonra = yum_(t, vur, vur+.45)*(1-yum_(t, vur+.9, vur+1.5))
    with kam(c, 960, 560, 1.+.05*hat(t, a0, B['D'])):
        s = egri([(790, 250), (710, 330), (500, 390), (420, 540), (490, 820), (520, 1180), (1400, 1180), (1430, 820), (1500, 540), (1420, 390), (1210, 330), (1130, 250)], True, .7); c.konturlu(s, TEN, 10); c.cz(egri([(960, 420), (952, 700), (962, 1100)], False, 1.), 7, R('B98058'), uc=.2, ucb=.2); [c.cz(egri([(960+k*140, 560), (960+k*250, 600), (960+k*300, 740)], False, 1.), 7, R('B98058'), uc=.2, ucb=.1) for k in (1, -1)]
        [(lambda q, k: (c.yal(q, ALTIN) if i % 2 == 0 else c.dol(q, (YESIL, MAVI)[i % 4 == 1]), c.cz(q, 7)))((lambda k: egri([(x_-32*k, y_-25*k), (x_, y_-33*k), (x_+32*k, y_-25*k), (x_+26*k, y_+18*k), (x_, y_+43*k), (x_-26*k, y_+18*k)], True, .9))(esnek(v_)), 0) for i, (x_, y_, v_) in enumerate(((1040, 640, pu), (960, 660, sonra), (905, 700, sonra*.96), (1012, 712, sonra*.92), (958, 748, sonra*.88), (860, 648, sonra*.84), (1064, 652, sonra*.8))) if v_ > .02]; q = birles(*[daire(960+a, 110+b, r) for a, b, r in ((0, 0, 190), (-160, 20, 90), (160, 20, 90), (-110, 130, 80), (0, 160, 84), (110, 130, 80))]); c.konturlu(q, SIYAH, 9); [c.cz(egri([(960+a-30, 100+b+16), (960+a-4, 100+b-24), (960+a+36, 100+b-10), (960+a+20, 100+b+20)], False, 1.), 8, LAC, uc=.3, ucb=.3) for a, b in ((-120, 0), (0, -20), (110, 10), (-60, 110), (60, 120), (0, 60))]
        if dm < t < vur: v = hat(t, dm, vur); y = kar(-60, 640, v*v); c.konturlu(egri([(960, y-52), (984, y), (960, y+24), (936, y)], True, .9), MAVI, 6); c.dol(oval(952, y+2, 5, 9), AK)
        if t >= vur: v = hat(t, vur, vur+.8); [c.cz(oval(960, 660, (60+a*70)+520*v, (24+a*26)+210*v), 9*(1-v)+1, MAVI, uc=1, ucb=1) for a in range(2)] if v < 1 else None
    son = B['D']; r = dict(L=c.diz(), isik=(.4*math.sin(t*1.4), -.2), parlak=1.1+.9*math.exp(-abs(t-vur-.25)*3), arka=.0); return r
