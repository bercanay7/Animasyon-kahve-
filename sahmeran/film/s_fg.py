"""F: tahttan kalkış. G: düğün (ses bir gelini anlatır, resim eşyayla konuşur)."""
from s_de import *
from s_ab import a_zemin, GOZ_X, GOZ_Y, YSC, GOZ_YOL
@bellek
def dik_dis(i, faz=0):
    r, r2 = RK[i % 6]; c = Cam(240, 460, 1.); s = math.sin(faz/6*2*math.pi)*12; yilancik(c, [(160, 456), (66, 430), (60, 350), (140, 296), (134, 200), (80+s*.6, 140), (100+s, 70)], 46, r, r2, bak=-.62, dil=1. if faz % 2 else 0., agiz=1.); return c.levha()
def taht(c, x, y, s=1.):
    with c.yer(x, y, s):
        q = egri([(-330, 420), (-340, -40), (-250, -330), (0, -470), (250, -330), (340, -40), (330, 420)], True, .8); c.yaldizli(q, w=10); q = egri([(-270, 420), (-280, -20), (-205, -270), (0, -390), (205, -270), (280, -20), (270, 420)], True, .8); c.konturlu(q, R('3E0A16'), 8); [cicek(c, x_, y_, 17, R('6A1424'), R('8E2438'), 5, x_) for x_ in (-190, 190) for y_ in (-120, 20, 160, 300)]
        for a in np.linspace(math.pi*1.02, math.pi*1.98, 11): X, Y_ = 318*math.cos(a), -30+415*math.sin(a); c.konturlu(daire(X, Y_, 21), (KIRMIZI, YESIL, MAVI)[int(a*10) % 3], 5); c.dol(daire(X-6, Y_-7, 5), AK)
def adim(t, a0, n=5, d=.62): return max((math.exp(-(t-a0-i*d)*7) for i in range(n) if t >= a0+i*d), default=0.)
def F1(t):
    """yukarıdan ayak sesi: toz dökülür, bütün başlar dişle kalkar"""
    a0 = B['F']; ad = adim(t, a0+.15, 6); kz = yum_(t, a0+1.0, a0+1.7); a, b, f = Cam(), Cam(), Cam(); z = 1.0+.05*hat(t, a0, Z['F02'][0]); 
    with kam(a, 960, 540, z, .4): a.koy(c_uzak(), -390, -100+9*ad)
    with kam(b, 960, 560, z, .75): b.koy(c_orta(), -390, -100+5*ad)
    def kal(c, y0, sec, k_):
        for x, y, s, i, r, k in KAL:
            if not sec(k): continue
            v = min(1., max(0., kz*1.8-r*.8)); ay = 1 if x < 0 else -1; fz = int((t*7+r*6) % 6) if v > .5 else int((t*2.2+r*6) % 6)
            if v < .5: c.koy(dik(i, 'yan', fz), 960+x, y0+y, s*.62, .03*math.sin(t*1.5+r*7), ay, mx=100, my=410)
            else: c.koy(dik_dis(i, fz), 960+x, y0+y+8*math.sin(t*20+r*9), s*.62*(1+.22*esnek((v-.5)*2)), .05*math.sin(t*6+r*7), ay, mx=100, my=450)
    with kam(b, 960, 540, z): kal(b, 880, lambda k: k >= 0, 1.)
    with kam(f, 960, 540, z, 1.35): kal(f, 960, lambda k: k < 0, 1.)
    g = np.random.default_rng(3); tz = Cam()
    for i in range(130):
        s0 = a0+.15+g.integers(0, 6)*.62+g.uniform(0, .15); v = t-s0; x = g.uniform(0, W); r = g.uniform(3, 9)
        if 0 < v < 2.2: tz.dol(daire(x+12*math.sin(v*4+i), -10+520*v*v*.6+60*v, r), R('B98A56', int(190*max(0, 1-v/2.2))))
    L = ust(tz.diz(), ust(f.diz(), ust(b.diz(), bulan(a.diz(), 2.2), .4), .5, 10, 18, 22)); return dict(L=L, isik=(.3*math.sin(t*3), -.25), parlak=1.0+.3*kz, arka=.02, titre=5*ad)
def F2(t):
    """tahttan kalkar; kalabalığa gülümser"""
    a0 = Z['F02'][0]-.55; k = yum_(t, a0+.3, sz('F02', 'kalktı', uc=1)+.2); a, b, f = Cam(), Cam(), Cam(); z = 1.+.04*k+.20*yum_(t, a0+1.6, sz('F02', 'Merak')); g1 = sz('F02', 'Ben')-.2
    with kam(a, 960, 540, z, .4): a.koy(c_uzak(), -390, -100)
    with kam(b, 960, 540, z):
        taht(b, 960, 600, 1.28); y = kar(700, 470, k); [govde(b, Omurga([(960+(330-j*62)*math.cos(q), 1010-j*92*(1-.35*k)+(62-j*8)*math.sin(q)) for q in np.linspace(math.pi*-.02, math.pi*1.02, 9)], [(0, 62), (.5, 74), (1, 62)]), 42, 5, kay=t*46*(1 if j % 2 else -1)*(.25+(k > 0)*(k < 1))) for j in range(2)]; govde(b, Omurga([(960+40*math.sin(t*1.1), 960), (960+22*math.sin(t*1.1), (960+y+230)/2), (960, y+230)], [(0, 104), (.6, 92), (1, 68)]), 44, 6, kay=t*30); yuz(b, 960, y, 1.12, t, gul=1.1*yum_(t, g1-.2, g1+.4), kirp=.12+(.9 if 0 < t-a0-1.9 < .13 else 0), bak=(.7*math.sin(t*.9), .45), agiz=.6*soyler(t, 'F02')*(t > g1), sal=.25*math.sin(t*1.5))
    sak = yum_(t, a0+.2, a0+1.5)
    with kam(f, 960, 540, z, 1.3):
        for x, y, s, i, r, k_ in KAL:
            if k_ >= 0 and (abs(x) < 430 or k_ > 6): continue
            v = sak > r*.9; ay = 1 if x < 0 else -1; f.koy(dik(i, 'yan', int((t*2.2+r*6) % 6)) if v else dik_dis(i, int((t*7+r*6) % 6)), 960+x*1.05, 950+y+(40 if k_ >= 0 else 60), s*.66, .03*math.sin(t*1.5+r*7), ay, mx=100, my=410 if v else 450)
    return dict(L=ust(f.diz(), ust(b.diz(), bulan(a.diz(), 2.4), .5), .5, 10, 18, 22), isik=(.2*math.sin(t*.7), -.3), parlak=1.25, arka=.06)
def F2b(t):
    """kalabalığa arkasını döner; gülümseme yüzünden iner. Yalnız biz görürüz"""
    a0 = sz('F02', 'Merak')-.35; u = hat(t, a0, Z['F03'][0]-.1); a, b = Cam(), Cam(); gl = 1.1*(1-yum_(t, a0+.9, a0+2.0))-.7*yum_(t, a0+1.4, a0+2.6)
    with kam(a, 960, 560, 1.12+.05*u):
        a.koy(c_uzak(), -390, -100)
        for x, y, s, i, r, k_ in KAL: k_ >= 0 and a.koy(dik(i, 'yan', int((t*2.2+r*6) % 6)), 960+x, 760+y, s*.62, .03*math.sin(t*1.5+r*7), 1 if x < 0 else -1, mx=100, my=410)
    with kam(b, 960, 540, 1.+.09*u): yuz(b, 960, 630, 1.72, t, gul=gl, kas=.55*u, kirp=.10+.22*yum_(t, a0+1.6, a0+2.6), bak=(0, .1*u), agiz=.6*soyler(t, 'F02')*(1-u*.4), yas=yum_(t, a0+2.0, a0+3.4), sal=.15*math.sin(t))
    return dict(L=ust(b.diz(), kis(bulan(a.diz(), 5.), .75), .6, 14, 18, 24), isik=(-.3+.4*u, -.3), parlak=1.1, arka=0., goz=(960, 520, 1000, .5))
YZ3 = dizgi('İLK YALANI', 960, 470, 150, tohum=8)+dizgi('O SÖYLEDİ.', 960, 720, 150, tohum=9)
def F3(t):
    """yılanlar kıvrılıp uyur; üstlerine yazı kazınır"""
    a0 = Z['F03'][0]-.3; e = Z['EL3']; k = yum_(t, e[0]-.5, e[0]+.2); L = yuva(t, 1, lambda x, y, r: 1-yum_(t, a0+.35+r*1.0, a0+.6+r*1.0), kar(.62, .22, k), .35*(1-yum_(t, a0+.3, a0+1.4)), z=1.05+.03*hat(t, a0, Z['F04'][0]))
    c = Cam(); el_yaz(c, YZ3, hat(t, e[0], e[1]-1.0), 17); return dict(L=ust(c.diz(), L, .5, 6, 8, 10), isik=(-.4+.9*hat(t, e[0], e[1]), -.15), parlak=1.25, goz=(960, 540, 1150, .5))
def F4(t):
    """kuyunun ağzı: gölgeler, en önde uzanan bir el"""
    a0 = Z['F04'][0]-.45; u = hat(t, a0, B['G']); c, h = Cam(), Cam(); X, Y_ = 960, 470; R0 = kar(300, 470, ss(u)); zemin(c, '08070C', '08070C')
    for k in range(6, 0, -1): r = R0+k*k*14+k*46; c.dol(daire(X, Y_, r), R(('1C1A26', '15131C')[k % 2])); c.cz(daire(X, Y_, r), 6); [c.cz(cok([(X+(r-(k*28+32))*math.cos(q), Y_+(r-(k*28+32))*math.sin(q)), (X+r*math.cos(q), Y_+r*math.sin(q))], False), 5, uc=1, ucb=1) for q in np.arange(14)*2*math.pi/14+k*.22]
    q = daire(X, Y_, R0)
    with c.icinde(q):
        c.gecis(q, (0, Y_-R0), (0, Y_+R0), R('141C46'), R('4A2A55')); [_mesale(c, X+R0*.80*math.cos(w), Y_+R0*.80*math.sin(w), R0/330, w+math.pi/2+math.pi, t+w*3) for w in (-2.62, -.58, 1.05, 2.1)]
        for i, w in enumerate((-2.9, -2.35, -1.6, -.85, -.3, .30)): r = R0*.93-26*gir(hat(t, a0+i*.08, a0+.6+i*.08)); _bas_golge(c, X+r*math.cos(w), Y_+r*math.sin(w), R0/330, w, i)
        kafa(c, X-R0*.34, Y_+R0*.40, R0/300*.92, .25, .16+.03*math.sin(t), 1, 'camsab', sakal=.30, kas=1., gul=-1., bak=(.5, -.1), kirp=.1)
    c.cz(q, 14); v = gir(hat(t, a0+1.0, a0+2.1)); s = kar(.75, 1.55, v)+.35*yum_(t, Z['F04'][1]-.1, B['G']); v > 0 and kol2(h, (X+R0*1.35, Y_+R0*1.55), (kar(X+R0*.95, X+R0*.36, v), kar(Y_+R0*.9, Y_-R0*.42, v)), s, -.30+.12*v+.04*math.sin(t*2), 'uzan', 1, (150*s, 124*s, 82*s), R('2E7F8C'), (R('F4EBD6'), 60*s, 'dal'), avuc=True, yon=1)
    return dict(L=ust(h.diz(), c.diz(), .6, 0, 26, 22), isik=(.15*math.sin(t*9), .1), parlak=1.2, goz=(960, 480, 900, .3), vin=.7, son_kar=1-yum_(t, B['G']-.55, B['G']-.05))
def _mesale(c, x, y, s, ro, t):
    with c.yer(x, y, s, ro): c.allik(0, -40, 150, 'F2A33A', 120); c.konturlu(kutu(-9, -10, 9, 150, 4), R('4A2A16'), 5); [c.konturlu(egri([(-24*k, 0), (-30*k, -40*k), (-6+9*math.sin(t*9+k), (-104-10*math.sin(t*13))*k), (28*k, -44*k), (22*k, 0)], True, 1.), r, 4) for k, r in ((1., NARC), (.62, SARI))]
def _bas_golge(c, x, y, s, w, i):
    with c.yer(x, y, s, w+math.pi/2+math.pi): g = R('0E070C'); c.dol(oval(0, -10, 66, 84), g); c.dol(egri([(-110, 170), (-90, 90), (0, 64), (90, 90), (110, 170)], True, .9), g); (c.dol(birles(oval(0, -78, 92, 36), oval(0, -108, 78, 34), boru([(0, -130), (14, -190), (56, -222)], [14, 26, 8])), g) if i == 0 else c.dol(egri([(-60, -56), (-46, -120), (0, -140), (46, -120), (60, -56)], True, .9), g))
# ---- G
def mermer(c, x=960, y=800, s=1.):
    with c.yer(x, y, s):
        ust_ = cok([(-560, 0), (-400, -120), (400, -120), (560, 0), (400, 120), (-400, 120)]); alt = cok([(-560, 0), (-400, 120), (400, 120), (560, 0), (560, 110), (400, 236), (-400, 236), (-560, 110)]); c.konturlu(alt, R('8FB9B4'), 9); c.konturlu(ust_, R('E6F0EA'), 9); [c.cz(egri([(a, b), (a+70, b-14), (a+130, b+8), (a+210, b-6)], False, 1.), 4, R('9CBDB8'), uc=.2, ucb=.2) for a, b in ((-380, -40), (-120, 40), (120, -70), (260, 30), (-300, 70))]; [c.yaldizli(cok([(k*130, 150), (k*130+24, 178), (k*130, 206), (k*130-24, 178)]), GUMUS, 5) for k in range(-3, 4)]
def sal_(c, x, y, s, r=AK):
    """boynuna sarılmış peştamal: omuz yok, bez dar iner"""
    with c.yer(x, y, s): q = egri([(-54, 150), (-84, 182), (-112, 250), (-124, 360), (-132, 540), (132, 540), (124, 360), (112, 250), (84, 182), (54, 150), (0, 236)], True, .8); desenli(c, q, R('F0E2C6'), R('B3303A'), 40, 'cizgi', w=7); [c.cz(egri([(k*22, 250+abs(k)*-14), (k*28, 380), (k*27, 536)], False, 1.), 4.5, R('8E5A4A'), uc=.3, ucb=.3) for k in (-3, -1.4, 1.4, 3)]; c.cz(egri([(-84, 182), (-46, 222), (0, 246), (46, 222), (84, 182)], False, 1.), 10, R('B3303A'), uc=.6, ucb=.6)
def G1(t):
    a0 = B['G']; u = yum_(t, a0, Z['G01'][1]+.4); a, b = Cam(), Cam(); cy = kar(430, 560, u); z = kar(1.02, 1.12, u); k = gir(hat(t, a0+.3, sz('G01', 'oturttular', uc=1)+.1))
    with kam(a, 960, cy, z, .85): a.koy(hamam_ic(), -190, -60)
    with kam(b, 960, cy, z):
        mermer(b, 960, 850, 1.0); y = kar(300, 408, k); o = Omurga([(420, 850), (560, 920), (900, 925), (1250, 910), (1400, 840), (1250, 770), (1000, 790), (960, y+230)], [(0, 14), (.3, 58), (.7, 72), (1, 52)]); govde(b, o, 40, 5); yuz(b, 960, y, .86, t, kirp=.34, bak=(0, .5), gul=-.5, kas=.4, kolye=False); sal_(b, 960, y, .86)
    return dict(L=ust(buhar(t, .34, 63, 300), ust(b.diz(), ust(isinlar(t, 7, 70), bulan(a.diz(), 1.2)), .45, 10, 16, 18)), isik=(.1*math.sin(t), -.35), parlak=1.05, arka=.02, son_kar=yum_(t, a0, a0+.6))
def G2(t):
    """su: başından aşağı"""
    a0 = Z['G02'][0]-.4; u = hat(t, a0, Z['G03'][0]-.4); a, c = Cam(), Cam(); a.koy(hamam_ic(), -190, -130, 1.12); w = yum_(t, a0+.4, a0+1.0)
    with kam(c, 960, 560, 1.+.05*u): yuz(c, 960, 640, 1.5, t, kirp=.3+.7*w, kas=.6*w, gul=-.4, kolye=False); sal_(c, 960, 640, 1.5)
    g = np.random.default_rng(5); v = hat(t, a0+.35, a0+.9)
    if v > 0:
        for i in range(17):
            x = 960+(i-8)*30+g.uniform(-9, 9); d = abs(i-8)/8; P = [(960+(x-960)*.34, 40), (960+(x-960)*.42, 130), (960+(x-960)*(1.05+.35*d), 300+30*d), (960+(x-960)*(1.02+.42*d)+6*math.sin(t*9+i), 640), (960+(x-960)*(1.25+.5*d), 1120)]; q = ornekle(egri(P, False, 1.), 40); m = max(3, int(40*min(1., v*1.2-.1*d))); c.dol(boru(q[:m], [24, 20, 16, 13], m), skia.Color(170, 216, 230, 165)); i % 3 == 0 and c.yal(boru(q[:m]+np.array([4, 0]), [4, 3, 3], m), GUMUS)
    dokulen_ = kolu(c, [(1700, -330), (1420, -170), (1130, -20)], (180, 150, 100), MOR, (R('9A5A92'), 90, 'baklava'), ALTIN, 'tut', 1.0, False); tas_(c, 975, 20, 1.5, GUMUS, 0., -1.0*yum_(t, a0+.1, a0+.45))
    return dict(L=ust(buhar(t, .30, 63, 300), ust(c.diz(), bulan(a.diz(), 3.), .5, 14, 18, 20)), isik=(.3*math.sin(t*1.6), -.3), parlak=1.15)
def G3(t):
    """taç mermere konur; tarak saçtan geçer"""
    a0 = Z['G03'][0]-.4; g = sz('G03', 'saçını')-.3; 
    if t < g:
        u = gir(hat(t, a0, sz('G03', 'çıkardılar')+.12)); c = Cam(); c.dol(kutu(-10, -10, W+10, H+10), R('2E7A7A')); c.konturlu(cok([(-40, 560), (1960, 560), (1960, 1120), (-40, 1120)]), R('DCE9E3'), 9); [c.cz(egri([(a, b), (a+110, b-16), (a+220, b+10), (a+330, b-6)], False, 1.), 5, R('9CBDB8'), uc=.2, ucb=.2) for a, b in ((80, 700), (620, 640), (1300, 720), (300, 960), (1100, 1000), (1560, 880), (760, 860))]; y = kar(180, 640, u); s = 1-u; c.dol(oval(960, 838, 250+90*s, 40), R('5E8A86', 150)); tac_(c, 960, y, 1.55, .10*s)
        ay = yum_(t, sz('G03', 'çıkardılar')+.25, sz('G03', 'çıkardılar')+.8); [kolu(c, [(960+k*1050, 40-300*ay), (960+k*680, y-110-300*ay), (960+k*(330+140*ay), y+36-90*ay)], (170, 140, 96), MOR, (R('9A5A92'), 90, 'baklava'), ALTIN, 'tut', .98, False, rot=-k*1.45, ayna=k) for k in (1, -1)]
        return dict(L=c.diz(), isik=(-.4+.8*u, -.25), parlak=1.35, titre=4*math.exp(-abs(t-sz('G03', 'çıkardılar')-.12)*12))
    u = yum_(t, g+.1, Z['G04'][0]-.45); c = Cam(); zemin(c, '16404E', '2E7A7A'); 
    ay = lambda y: 26*math.exp(-((y-kar(300, 900, u))/150)**2); tel = lambda i, n, w: [(960+(i-n/2)/(n/2)*(b_)+7*math.sin(i*1.3+k+t*.7)*(k > 1), y_) for k, (y_, b_) in enumerate(((70, 60*w), (190, 236*w), (420, 300*w), (700, 330*w), (980, 350*w), (1150, 356*w)))]
    [c.konturlu(oval(960+s_*262, 330, 40, 60), TEN, 8) for s_ in (1, -1)]; c.konturlu(egri([(870, 40), (720, 130), (690, 330), (640, 700), (610, 1140), (1310, 1140), (1280, 700), (1230, 330), (1200, 130), (1050, 40)], True, 1.), SIYAH, 10)
    for i in range(40): c.cz(egri(tel(i, 39, .94), False, 1.), 7 if i % 3 else 4.5, (LAC, R('1A2440'), MAVI, R('141A30'))[i % 4], uc=.5, ucb=.5)
    [c.yaldizli(oval(960+s_*266, 430, 20, 28), w=5) for s_ in (1, -1)]
    y = kar(300, 860, u); [c.cz(egri([(960+(q-5)*41+4*math.sin(q), y+190), (960+(q-5)*41, y+60), (960+(q-5)*40, max(80, y-200))], False, 1.), 5, R('3A62A8'), uc=.2, ucb=.6) for q in range(11)]; tarak(c, 960, y, 3.1, .04*math.sin(t*3)); kolu(c, [(2050, y+60), (1720, y+20), (1370, y-40)], (210, 170, 116), MOR, (R('9A5A92'), 90, 'baklava'), ALTIN, 'tut', 1.3, False, rot=-1.5)
    return dict(L=c.diz(), isik=(.3-.6*u, -.2), parlak=1.25)
def duvak(c, x, y, s, u, t, r=(190, 22, 30), a=120, dolu=False):
    """kırmızı tül: tepeden iner; ucunda altın pullar"""
    with c.yer(x, y, s):
        d = kar(-260, 560, u); q = egri([(-40, -262), (-170, -190), (-236, 0), (-262+8*math.sin(t*1.7), min(d, 200)), (-280+12*math.sin(t*1.5), d), (0, d+40), (280+12*math.sin(t*1.3), d), (262, min(d, 200)), (236, 0), (170, -190), (40, -262)], True, .8); c.dol(q, skia.Color(*r, a)); c.cz(q, 6, R('7A0E16')); [c.cz(egri([(k*22, -250), (k*48, -60), (k*56+5*math.sin(t*1.6+k), d+20)], False, 1.), 5, skia.Color(120, 8, 16, 120), uc=.4, ucb=.4) for k in range(-4, 5)]; [para(c, -262+i*47.6+6*math.sin(t*2+i), d+8+40*math.sin(i/11*math.pi), 12) for i in range(12)]
def G4(t):
    a0 = Z['G04'][0]-.45; u = yum_(t, a0+.1, a0+1.1); a, c = Cam(), Cam(); a.koy(hamam_ic(), -190, -130, 1.12); z = 1.+.06*hat(t, a0, Z['G05'][0])
    with kam(c, 960, 540, z): yuz(c, 960, 640, 1.5, t, kirp=.95*(1-yum_(t, a0+.9, a0+1.4))+.12, tac=False, gul=-.2, kolye=False, bak=(0, 0)); duvak(c, 960, 640, 1.5, u, t)
    return dict(L=ust(c.diz(), kis(bulan(a.diz(), 3.), 1-.35*u, (.05, .04, .2)), .5, 14, 18, 20), isik=(.2, -.3), parlak=1.1, goz=(960, 540, 1000, .5))
YZ4, YZ5 = dizgi('İLK SUYU VEZİRE VER.', 960, 252, 108, tohum=11), dizgi('SONUNCUYU SEN İÇ.', 960, 252, 124, tohum=12)
def G5(t):
    """fısıltı: dudaktan kulağa altın bir iplik; iplik yazıya döner"""
    a0 = Z['G05'][0]-.4; f = sz('G05', 'fısıldadı')-.5; e4, e5 = Z['EL4'], Z['EL5']; k = yum_(t, e4[0]-.7, e4[0]); u = hat(t, a0, e5[1]); c, a = Cam(), Cam(); zemin(a, '12242E', '0A1218'); a.koy(hamam_ic(), -190, -130, 1.12); y = gir(hat(t, a0, a0+1.2))
    zk = yum_(t, f-.2, f+.9); zc = kar(kar(1.02, 1.34, zk), .98, k); with_ = (kar(kar(960, 1010, zk), 960, k), kar(kar(560, 640, zk), 440, k))
    with kam(c, *with_, zc):
        X = kar(1750, 1360, y); kaftan(c, X+40, 900, 700, en=(290, 430), r=R('2E7F8C'), desen=(R('F4EBD6'), 96, 'dal'), ic=SARI, kusak=None, w=9); kafa(c, X, 560, 1.78, -.15, -.20*y, 1, 'camsab', sakal=.42, bak=(-.8, .3), kas=1., gul=-.8, kirp=.15+.85*yum_(t, f+.6, f+1.4)*(1-yum_(t, e5[0]+.6, e5[0]+1.))); sal_(c, 690, 600, 1.22); yuz(c, 700, 600, 1.22, t, tac=False, kolye=False, rot=.16*y, bak=(.8, .1), kirp=.35, agiz=.35*max(0, math.sin(t*9))*(f < t < e5[1]-.8), gul=.2); duvak(c, 690, 600, 1.22, 1., t, a=78)
    L = ust(c.diz(), bulan(a.diz(), 3.), .5, 14, 18, 20); L = kis(L, 1-.52*k); s = Cam(); v = hat(t, f, f+1.5); P = egri([(735, 724), (830, 700), (900, 760), (850, 800), (820, 740), (930, 660), (1060, 700), (1130, 620), (1186, 596)], False, 1.)
    with kam(s, *with_, zc):
     if v > 0: p, uc = parca(P, 0, max(.02, ss(v))); s.yal(boru(ornekle(p, 50), [4, 9, 10, 8, 5], 50), (1., .86, .42)); [yildiz(s, *[(lambda q: (q.x(), q.y()))(skia.PathMeasure(P, False).getPosTan(((t*.35+i/6) % 1)*skia.PathMeasure(P, False).getLength()*v)[0])][0], 9, t*3+i) for i in range(6)]
    q4, q5 = Cam(), Cam(); el_yaz(q4, YZ4, hat(t, e4[0], e4[1]-.7), 15); g4 = 1-yum_(t, e5[0]-.35, e5[0]-.05); el_yaz(q5, YZ5, hat(t, e5[0], e5[1]-.9), 16); L = ust(tuple(q*g4 for q in q4.diz()), L); L = ust(q5.diz(), L, .5, 6, 8, 10); return dict(L=ust(s.diz(), L, .5, 6, 8, 10), isik=(-.3+.6*hat(t, e4[0], e5[1]), -.2), parlak=1.25, goz=(960, 560, 1100, .5), arka=-.05)
def G6(t):
    a0 = Z['G06'][0]-.3; u = hat(t, a0, Z['G07'][0]); c, a = Cam(), Cam(); a.koy(hamam_ic(), -190, -130, 1.12)
    with kam(c, 960, 540, 1.+.08*u): kaftan(c, 960, 920, 800, en=(330, 500), r=R('2E7F8C'), desen=(R('F4EBD6'), 110, 'dal'), ic=SARI, kusak=None, w=9); kafa(c, 960, 540, 2.5, .0, 0, 1, 'camsab', sakal=.42, bak=(0, kar(-.1, .5, u)), kas=1., gul=-1.2, kirp=.1, ter=0.); v = hat(t, a0+.7, a0+2.3); q0 = 960+46*2.5; yy = 566+v*v*92; sn = 1-yum_(t, a0+2.2, a0+2.5); sn > .05 and v > 0 and (c.cz(egri([(q0, 552), (q0+9, (552+yy)/2), (q0+12, yy-24)], False, 1.), 6, R('CFE6EE'), uc=.6, ucb=.6), c.yaldizli(egri([(q0+12, yy-40*sn), (q0+12+15*sn, yy), (q0+12, yy+17*sn), (q0+12-15*sn, yy)], True, .9), GUMUS, 5))
    return dict(L=ust(c.diz(), kis(bulan(a.diz(), 4.), .6), .5, 14, 18, 24), isik=(.2, -.25), parlak=1.05, goz=(960, 520, 950, .4))
KIRIK = V*4*math.ceil((Z['G07'][1]+.5)/(V*4)-.5)+V*2 if (V*4*math.ceil((Z['G07'][1]+.5)/(V*4)-.5)+V*2) > Z['G07'][1]+.6 else V*4*math.ceil((Z['G07'][1]+.6)/(V*4))
AN['kirik'] = KIRIK
def G7(t):
    """A01'in karesi: aynı yüz, bu kez taçsız ve duvaklı; cam yeniden çatlar"""
    a0 = Z['G07'][0]-.3; c = Cam(); z = 1.03+.02*hat(t, a0, KIRIK); 
    with kam(c, W/2, H/2, z): a_zemin(c, 1., t); yuz(c, GOZ_X, GOZ_Y, YSC, t, tac=False, sal=.2*math.sin(t*1.3), bak=(0, .05), kirp=.12+.88*yum_(t, KIRIK-.75, KIRIK-.35), gul=.35*yum_(t, a0+.6, a0+1.3), kolye=False); duvak(c, GOZ_X, GOZ_Y, YSC, 1., t, a=64)
    if t > KIRIK: akan(c, (t-KIRIK)*1.5, duzey=kar(H+40, -60, yum_(t, KIRIK+1.0, B['H']-.05)), hiz=1.6)
    return dict(L=c.diz(), isik=(.10+.4*math.sin((t-KIRIK)*.5), -.25), parlak=1.+1.*math.exp(-abs(t-KIRIK)*5), titre=11*math.exp(-abs(t-KIRIK)*6) if t >= KIRIK-.01 else 0., catlak=(1., 0. if t < KIRIK else gir(hat(t, KIRIK, KIRIK+.35))), catlak_guc=.40+.6*yum_(t, KIRIK-.02, KIRIK+.05))
