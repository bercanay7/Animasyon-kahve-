"""B: Hücre. Kale gecesi → hücre → on yedi ağaç → mum → yaz hikâyesi → kapı → bahar paltosu."""
from dunya import *
HX, HY, HS = 600, 440, 1.42                                                                # hücrede adamın başı
HIRKA = rgb('55606c'); BAHAR = rgb('3f9a72')
ALEV_ = (1270, 740)
# ---- kale, dışarıdan
def _gok(b):
    b.boya(tum(), rgb('0d1730'), doku='tem', aci=.02, ol=2.2, ton=(0, 0, 0, 820, rgb('2f5078'))); r = rg(3, 1); b.sis(daire(1240, 760, 900, 260), rgb('6a7f9c'), .35, 120)
    for i in range(130): x, y = r.uniform(0, W), r.uniform(0, 640)**1.0; b.altin(daire(x, y, r.uniform(.9, 2.4)), dolu=True, a=r.uniform(.4, 1), h=0)
def _kale(b):
    X = 1290                                                                              # çan kulesi ve altın iğne; tepesi kadraj dışı
    for x0, w, h, y in ((X-190, 380, 190, 640), (X-150, 300, 60, 580)): b.boya(dik(x0, y, x0+w, y+h), rgb('7f7a86'), h=2, kab=12, doku='duz', ton=(x0, 0, x0+w, 0, rgb('3a3d52')))
    for k, (hw, y0, y1) in enumerate(((112, 470, 590), (84, 372, 470), (56, 296, 372))):
        b.boya(yol([(X-hw, y1), (X-hw*.9, y0), (X+hw*.9, y0), (X+hw, y1)], True), rgb('a79f9c'), h=3, kab=16, doku='duz', ton=(X-hw, 0, X+hw, 0, rgb('474a60'))); b.boya(dik(X-hw-14, y1-8, X+hw+14, y1+4, 3), rgb('cfc6bc'), h=2, kab=5, doku='duz', ton=(X-hw, 0, X+hw, 0, rgb('5c5e74')))
        for i in range(-1, 2): b.boya(egri([(X+i*hw*.55-hw*.14, y1-14, 's'), (X+i*hw*.55-hw*.14, y0+34), (X+i*hw*.55, y0+20), (X+i*hw*.55+hw*.14, y0+34), (X+i*hw*.55+hw*.14, y1-14, 's')]), rgb('1a1c2e'), doku=None)
        fir(b, egri([(X-hw-14, y1-8), (X, y1-15), (X+hw+14, y1-8)]), (240, 244, 250), .95)
    ig = yol([(X-46, 296), (X-20, 210), (X-9, 60), (X-4, -80), (X+4, -80), (X+9, 60), (X+20, 210), (X+46, 296)], True); b.altin(ig, dolu=True, h=5); b.sis(yol([(X+6, 296), (X+3, -80), (X+12, 60), (X+46, 296)], True), (30, 14, 6), .0, 3); [b.cizgi(yol([(X-44+88*u*.0+22*i-44+44, 296), (X-3+1.5*i, -80)]), rgb('7a4d14'), 1.4, .7, 0) for i in (-1, 1) for u in (0,)]
    # surlar
    s = yol([(-60, 742), (330, 742), (400, 700), (900, 700), (980, 742), (1980, 742), (1980, 900), (-60, 900)], True); b.boya(s, rgb('5b5364'), h=3, kab=14, doku='tem', aci=.0, ton=(0, 700, 0, 900, rgb('2a2a3e'))); r = rg(5, 2)
    for j in range(5):
        x = -60+r.uniform(0, 80)
        while x < W+60: w = r.uniform(70, 130); b.cizgi(yol([(x, 748+30*j), (x+w-8, 748+30*j), (x+w-8, 774+30*j)]), rgb('1f1e2e'), 1.6, .55, 0); x += w
    fir(b, egri([(-60, 744, 's'), (100, 732), (330, 734), (396, 694), (640, 688), (900, 692), (984, 734), (1400, 731), (1980, 735), (1980, 748, 's'), (980, 748, 's'), (902, 706, 's'), (398, 706, 's'), (330, 748, 's'), (-60, 750, 's')]), (240, 244, 252), .98); b.altin(yol([(-60, 750), (330, 750), (400, 708), (900, 708), (980, 750), (1980, 750)]), 1.6, .8)
    for x in (470, 560, 740, 830): b.boya(dik(x-10, 778, x+10, 806, 9), rgb('12121e'), doku=None)
    karyer(b, [(-80, 890), (400, 868), (900, 884), (1400, 866), (2000, 884)], tohum=4, col=rgb('cfd9ea'), golge=rgb('5c7ba8')); buz = egri([(-80, 960), (500, 930), (1200, 944), (2000, 926), (2000, 1160), (-80, 1160)]); b.boya(buz, rgb('294468'), h=2, kab=16, doku='tem', ton=(0, 940, 0, 1100, rgb('0f1c38')))
    for i in range(16): x = r.uniform(0, W); y = r.uniform(965, 1070); fir(b, ince([(x-120, y), (x, y-5), (x+160, y+3)], r.uniform(2, 5)), (170, 196, 224), .5)
    for i in range(9): y = 958+13*i; w = 34-2.4*i+8*math.sin(i*2.3); b.altin(ince([(1290-w+6*math.sin(i*1.7), y), (1290+w+6*math.sin(i*1.7), y+1)], 5), a=.55-.045*i, dolu=True, h=0)
PEN = (650, 792)
def kale(t, S):
    a = s0('B01'); u = sm(t, a+1.6, s1('B01')+1.5); z = 1.02*math.exp(u*u*math.log(11.)); x = lerp(960, PEN[0], sm(u, 0, .75)); y = lerp(540, PEN[1], sm(u, 0, .75)); b = Lake(S)
    kat(b, 'gok', _gok); b.save(); kamera(b, x, y, z); kat(b, 'kale', _kale, 1.6 if z < 2 else 2.)
    p = egri([(PEN[0]-13, PEN[1]+20, 's'), (PEN[0]-13, PEN[1]-10), (PEN[0], PEN[1]-22), (PEN[0]+13, PEN[1]-10), (PEN[0]+13, PEN[1]+20, 's')]); b.boya(p, rgb('f0a040'), doku=None); b.isik(p, (255, 170, 70), .75+.08*math.sin(t*9)); b.isik(daire(*PEN, 60, 60), (255, 150, 60), .22, 22); [b.boya(dik(PEN[0]+i*6.4-.9, PEN[1]-22, PEN[0]+i*6.4+.9, PEN[1]+20), (18, 11, 12), doku=None) for i in (-1, 0, 1)]; b.restore()
    kar_yag(b, t, 150, 2, 55, (1.6, 4.2), -22, .9)
    q = sm(t, kel('B01', '22 Aralık'), kel('B01', '22 Aralık')+1.3)*(1-sm(t, s1('B01')+.1, s1('B01')+.8)); yazi(b, '22 Aralık 1849', 610, 330, 108, q, q)
    cerceve(b); return b, harman(GECE_L, dict(GECE_L, noktalar=[(PEN[0], PEN[1], 200, 500, (1.6, .9, .4))]), 1.)
# ---- hücre
def _duvar(b):
    b.boya(tum(), rgb('140f12'), doku='tem', aci=.1, ol=1.6); b.sis(daire(1010, 560, 760, 560), rgb('5a3420'), .75, 190); b.sis(daire(1040, 600, 380, 330), rgb('8a5428'), .55, 120); r = rg(9, 1)
    for i in range(7):
        y = 70+128*i; X = -40+r.uniform(0, 90)
        while X < W+60: w = r.uniform(150, 270); q = egri([(X+6, y+6), (X+w*.5, y+3+r.uniform(-3, 3)), (X+w-6, y+6), (X+w-4, y+62), (X+w-7, y+121), (X+w*.5, y+124), (X+7, y+121), (X+4, y+60)]); u = math.exp(-((X+w/2-1000)**2+(y+60-560)**2)/(2*520**2)); b.sis(q, kar(rgb('1c1416'), rgb('8b5a34'), u*.75+r.uniform(-.05, .05)), .6, 5); b.kabart(q, 3, 5); X += w
    for k in (0, 1, 2): b.altin(egri([(-60, 560-30*k), (120, 210-40*k), (520, 60-14*k), (960, 40-10*k), (1400, 46-10*k), (1800, 150-34*k), (1980, 520-30*k)], False), 2.4-.6*k, .6-.15*k)
def _masa(b):
    m = yol([(480, 850), (1990, 850), (2100, 1130), (300, 1130)], True); b.sis(yol([(480, 836), (1990, 836), (1990, 870), (480, 870)], True), (0, 0, 0), .5, 12); b.boya(m, rgb('4a2a18'), h=2, kab=20, doku='tem', aci=.02, ol=1.5, ton=('r', 1190, 860, 760, rgb('c08444')))
    for i in range(9): u = (i+.5)/9; b.cizgi(ince([(460-160*u, 850+280*u), (1200, 852+278*u+6*math.sin(i)), (2060, 850+280*u)], 2.4), rgb('2a160d'), 1, .5, 0)
    b.altin(yol([(460, 850), (1990, 850)]), 2.6, .8)
def _hokka(b): b.sis(daire(1476, 996, 66, 16), (0, 0, 0), .5, 8); b.boya(egri([(1420, 930), (1470, 922), (1520, 930), (1528, 985), (1470, 1002), (1412, 985)]), rgb('2a2632'), h=6, kab=30, doku='duz'); b.altin(egri([(1420, 930), (1470, 940), (1520, 930), (1470, 921)]), 2.4)
def _govde(b): bust(b, 0, 0, 1., col=HIRKA, yaka='halat', tohum=2)
def tuy(b, x, y, a=0.):
    b.save(); b.tasi(x, y); b.don(a); b.sis(kalem([(-24, 44), (58, -100), (100, -240)], 9, 6), (20, 12, 10), .35, 5); b.boya(kalem([(-30, 34), (50, -110), (96, -250)], 9, 5), rgb('c79a5a'), h=5, kab=5, doku=None); b.boya(kalem([(-31, 36), (-22, 20), (-12, 2)], 3, 10), rgb('2a1a16'), h=3, kab=3, doku=None); q = egri([(22, -60), (20, -150), (70, -260), (118, -300), (112, -220), (74, -120)]); b.boya(q, SUT, h=2, kab=12, doku='tem', aci=-1.1, ton=(0, 0, 100, -300, rgb('9db6c8'))); b.cizgi(q, rgb('6a5a58'), 2, .55); tara(b, [(30, -80), (66, -180), (104, -280)], [(22, -120), (30, -190), (76, -280)], 26, rgb('8d8a90'), 1.4, .6, 3, (.7, 1), 0, .5); b.altin(egri([(24, -62), (68, -170), (116, -298)], False), 2.2); b.restore()
def yaziyor(t, a, b_): return sm(t, a, a+.4)*(1-sm(t, b_-.4, b_))
def masada(b, t, el_u=0., satir=.72, **f):
    """Masa başında adam; el_u: yazma (0-1), f: baş ifadesi ve açısı (a)."""
    x, y, s = HX, HY+2.5*math.sin(t*1.5), HS; aa = f.pop('a', .13); kat(b, 'govde', _govde_k); w = el_u; dx, dy = w*(22*math.sin(t*2.1)+3*math.sin(t*19)), w*(3*math.sin(t*23)+2*math.sin(t*31))
    bas_(b, x+8+(aa-.13)*60, y+4, s, 1, aa+.008*math.sin(t*1.5+1), 'dos', kc=(22, 12, 10), golge=.75, **{'goz': .55*goz_kirp(t, 4), 'cat': .15, 'gul': .1, **f})
    kagit(b, [(800, 905), (1100, 893), (1160, 1050), (770, 1066)], 3, yazili=satir); bkol(b, HX, HY, s, 1, 1, (190, 430), (226, 372), HIRKA, None); tuy(b, 1092+dx, 984+dy, .02*math.sin(t*2.1)*w); bkol(b, HX, HY, s, 1, -1, (-60, 470), (262+dx/s, 388+dy/s), HIRKA, 'kalem', ela=-.10, tohum=6)
def _govde_k(b): b.save(); b.tasi(HX, HY); b.olc(HS); _govde(b); b.restore()
def hucre_alt(b, t, g=0.): kat(b, 'duvar', _duvar); (kat(b, 'pencere', _pencere) if g <= 0 else kat(b, 'pencere3', _pencere, 3.)); kat(b, 'masa', _masa)
def _pencere(b): pencere(b, 1560, 330, 112, 150)
# altın çizim: toplantı; ayakta okuyan, masanın çevresinde dinleyenler
def _toplanti():
    L = [egri([(700, 640), (1000, 612), (1330, 640), (1000, 672), (700, 640)], False)]
    for i, (x, y, s, yon, sc, sk, e) in enumerate(((770, 470, .50, 1, 1, 0, .05), (890, 430, .46, 1, 2, 1, -.05), (1180, 432, .46, -1, 1, 1, .05), (1290, 472, .50, -1, 0, 0, -.05))): L += bas_cizgi(x, y, s, yon, sc, sk, e)+[egri([(x-34, y+60), (x-88, y+104), (x-104, y+176)], False), egri([(x+30, y+62), (x+84, y+104), (x+98, y+172)], False)]
    x, y = 1030, 300; L = bas_cizgi(x, y, .62, 1, 0, 0, -.04)+[egri([(x-40, y+78), (x-104, y+120), (x-122, y+250), (x-110, y+330)], False), egri([(x+38, y+78), (x+100, y+118), (x+112, y+190), (x+70, y+226)], False), egri([(x-104, y+140), (x-60, y+230), (x+10, y+226)], False), yol([(x-6, y+176), (x+86, y+162), (x+100, y+262), (x+6, y+276), (x-6, y+176)])]+[egri([(x+14+2*i, y+194+17*i), (x+44+2*i, y+186+17*i), (x+76+2*i, y+185+17*i)], False) for i in range(5)]+L
    return L
TOP_ = _toplanti()
def hucre(t, S):
    b = Lake(S); a = s0('B02'); u = sm(t, kel('B02', 'bir toplantıda')-.5, s1('B02')-.4); so = 1-sm(t, s1('B02')+.1, s1('B02')+1.); bk = sm(t, a+.5, a+1.3); z = 1.06-.05*sm(t, a-1.5, s1('B02')+1.5)
    g = sm(t, s0('B03')-1.1, s0('B03')+4.2); z = z*math.exp(g*math.log(4.4)); b.save(); kamera(b, lerp(960, 1560, sm(g, 0, .62)), lerp(545, 356, sm(g, 0, .7)), z); hucre_alt(b, t, g); ciz(b, TOP_, u, 2.8, so); masada(b, t, 0., a=.13-.20*bk*so, bak=(.45+.25*bk, .9-1.5*bk*so), goz=(.55+.35*bk)*goz_kirp(t, 4), kas=.3*bk*so); mum(b, 1270, 905, 1.15, t); kat(b, 'hokka', _hokka); b.incelt(daire(1270, 690, 330, 300), .55-.25*u*so, 120); b.restore(); cerceve(b)
    X = lambda x, y: (960+(x-lerp(960, 1560, sm(g, 0, .62)))*z, 540+(y-lerp(545, 356, sm(g, 0, .7)))*z); mx, my = X(1270, 640); px, py = X(1560, 300)
    return b, mum_l(mx, my, t, 1.05, 900*(1+.5*g), ek=[(px, py, 160+90*g, 300+700*g, tuple(c*(1+.7*g) for c in (.25, .42, .75)))])
# ---- on yedi ağaç
def dallar(x, y, L, a, r, u, d=0, C=None, kal=1.):
    """Büyüyen ağaç: C[0] koyu dallar, C[1] kar, C[2] altın. Dallar yukarı döner."""
    C = [[], [], []] if C is None else C; v = sm(u*4.4-d*.75); kv = r.uniform(-.13, .13); q = r.uniform(size=8)
    if v <= .02: return C
    P = [(x, y)]; aa = a
    for i in range(5): aa += kv/2+.10*(-math.pi/2-aa)*(d > 0); P.append((P[-1][0]+math.cos(aa)*L*v/5, P[-1][1]+math.sin(aa)*L*v/5))
    w0 = L*(.088 if d == 0 else .062)*kal*(.4+.6*v)+.8; C[0].append(kalem(P, w0, w0*(.10 if d == 0 else .42), 12)); n = [(p[0]-w0*.12, p[1]-w0*.40) for p in P]
    if d > 0: C[1].append(kalem(n, w0*.42+.9, w0*.2+.6, 12))
    C[2].append(kalem([(p[0]+w0*.36, p[1]+w0*.1) for p in P], 1.4, .7, 12))
    if d == 0: [dallar(P[2+i//2][0], P[2+i//2][1], L*(.62-.05*i+.10*q[i]), a+(-1 if i % 2 else 1)*(.75-.10*i+.2*q[i+1]), r, u, 1, C, kal) for i in range(6)]
    elif d < 4: [dallar(P[j][0], P[j][1], L*(.60+.14*q[i]), aa+k*(.42+.25*q[i+2]), r, u, d+1, C, kal) for i, (k, j) in enumerate(((-1, 3), (1, 4)) if d > 1 else ((-1, 2), (1, 3), (-.7, 5)))]
    return C
_AG = {}
def _agac_yol(boy, tohum, u):
    an = (boy, tohum, round(u, 3))
    if an not in _AG:
        if len(_AG) > 200: _AG.clear()
        r = rg(tohum, 611); _AG[an] = tuple(map(topla, dallar(0, 0, boy*.52, -math.pi/2+r.uniform(-.06, .06), r, u)))
    return _AG[an]
def _agac_ciz(b, boy, tohum, u, altin):
    D, Kr, Al = _agac_yol(boy, tohum, u); b.sis(daire(20, 6, boy*.22, 12), kar(BUZ, LAZUR, .5), .5, 10); b.boya(D, rgb('3b2a2c'), doku=None, h=1.5, kab=5); fir(b, Kr, (244, 248, 255), .98); b.kabart(Kr, 1.8, 1.5); b.altin(Al, a=.45+.5*altin, dolu=True, h=.3)
    if altin: b.incelt(D, altin, 2.); b.altin(D, a=.75*altin, dolu=True, h=2); b.isik(daire(0, -boy*.55, boy*.5), (255, 190, 90), .13*altin, boy*.18)
def agac(b, x, y, boy, tohum, u=1., altin=0., sal=0.):
    b.save(); b.tasi(x, y); b.don(sal); altin = round(altin*12)/12
    if u >= 1: onbp(b, ('ag', boy, tohum, altin), lambda l: _agac_ciz(l, boy, tohum, 1., altin), -boy*.75, -boy*1.25, boy*.75, 40)
    else: _agac_ciz(b, boy, tohum, u, altin)
    b.restore()
ARAL = 236; AX = [420+ARAL*i for i in range(17)]; AB = [rg(8, i).uniform(560, 690) for i in range(16)]+[150]
def _bahce_arka(b):
    b.boya(tum(), rgb('28456e'), doku='tem', ol=2., ton=(0, 0, 0, 760, rgb('86a4c2'))); r = rg(4, 4)
    for i in range(60): b.altin(daire(r.uniform(0, W), r.uniform(0, 380), r.uniform(.8, 1.8)), dolu=True, a=.6, h=0)
def _sur(b):
    s = dik(-90, 430, 2010, 860); b.boya(s, rgb('566079'), h=2, kab=10, doku='tem', ton=(0, 430, 0, 820, rgb('8796ae'))); r = rg(6, 6)
    for j in range(8):
        for i in range(-1, 13): x = 170.667*i-64+85*(j % 2)+6; b.cizgi(yol([(x, 446+48*j), (x+158, 446+48*j), (x+158, 488+48*j)]), rgb('3a4260'), 1.8, .42, 0)
    fir(b, egri([(-576, 420), (-64, 416), (448, 420), (960, 411), (1472, 420), (1984, 416), (2496, 420), (2496, 440, 's'), (-576, 440, 's')]), (246, 250, 255)); b.altin(yol([(-90, 441), (2010, 441)]), 1.8, .8)
def _bahce_kar(b): karyer(b, [(-576, 790), (-64, 800), (448, 788), (960, 806), (1472, 790), (1984, 800), (2496, 788)], tohum=12, n=10, sar=2048, isilti=70)
def yuruyen(t):
    a, b_ = kel('B03', 'ağaçları sayıyor')-.6, kel('B03', 'On yedincisi')+.3; u = ln(t, a, b_); e = u if u in (0, 1) else u-.045*math.sin(2*math.pi*u); return lerp(AX[0]-250, AX[16]-120, e), 1 if 0 < u < 1 else 0, u
def bahce(t, S):
    b = Lake(S); x, y_, u = yuruyen(t); a3 = s0('B03'); bu = sm(t, a3+2.6, a3+5.4); ka = .35*sm(t, kel('B03', 'On yedincisi')-1.2, kel('B03', 'On yedincisi')+2.); cx = min(max(x+190, 900), AX[16]-30); z = lerp(1., 2.6, ka*ka); cx = lerp(cx, AX[16], sm(ka, 0, .8)); cy = lerp(540, 800, sm(ka, 0, .9))
    b.save(); kamera(b, 960, 540, 1+.2*ka); kat(b, 'bahce_arka', _bahce_arka); b.restore(); b.save(); kamera(b, cx, cy, z)
    dizi_sar(b, 'sur', _sur, cx, z); dizi_sar(b, 'bahcekar', _bahce_kar, cx, z)
    for i, (X, B_) in enumerate(zip(AX, AB)):
        if abs(X-cx) > 1400/z: continue
        g = sm(x, X-60, X+30); yk = 868+26*math.sin(i*2.4); v = bu if i < 16 else sm(t, kel('B03', 'ağaçları'), kel('B03', 'ağaçları')+2.); agac(b, X, yk if i < 16 else 880, B_, 30+i, v, g*(.9 if i < 16 else .5+.5*ka), .006*math.sin(t*1.1+i))
    f = (x/118.)*math.pi/2*1.35; ey = .06+.16*ka; adam(b, x, 930, .60, 1, 'dos', HIRKA, 'halat', uz=1500, etek=50, pant=rgb('3a3d48'), cizme=rgb('2a2226'), yur=f if y_ else None, kol1=((-226, 500), (-40, 660)), kol2=((236, 470), (330+16*math.sin(f), 560)) if not ka else ((230, 480), (330, 640)), el1='gevsek', el2='acik', ifade=dict(bak=(.4, .5*ka), goz=goz_kirp(t, 9), gul=.3*ka, golge=.35), basa=.02+.22*ka, egil=ey); nefes(b, x+44, 930-770*.60, t, .5)
    b.restore(); kar_yag(b, t, 90, 5, 70, (1.6, 4.4), -30, .9)
    n = sum(1 for X in AX if x > X-30)                                                     # sayaç: geçilen her ağaç üstte bir altın benek
    for i in range(17):
        q = sm(t, a3+3.6, a3+4.6)*(1-sm(ka, .1, .6)); X = 960+(i-8)*44; b.altin(daire(X, 84, 9), 1.6, .55*q); (b.altin(daire(X, 84, 8), dolu=True, a=q, h=5) if i < n else None)
    cerceve(b); return b, dict(harman(GUN_L, GECE_L, .35), cx=300+200*math.sin(t*.2))
def _fidan_arka(b):
    b.boya(tum(), rgb('55668a'), doku='tem', ol=2.4, ton=(0, 0, 0, 760, rgb('8d9fbe'))); r = rg(6, 9)
    for j in range(3):
        for i in range(5): x = 460*i+230*(j % 2)-120; b.sis(dik(x, 60+230*j, x+430, 60+230*j+206, 30), kar(rgb('6b7a9c'), rgb('93a4c2'), r.random()), .45, 16)
    karyer(b, [(-60, 770), (420, 748), (900, 772), (1500, 742), (2000, 764)], tohum=31, n=8, isilti=110)
FX, FY = 1290, 968
def fidan(t, S):
    """On yedinci ağaç: bir karış fidan. Eğilir, elini siper eder; fidan altına döner."""
    b = Lake(S); a = kel('B03', 'On yedincisi'); u = sm(t, a+.2, a+1.6); g = sm(t, kel('B03', 'fidandı')-.1, kel('B03', 'fidandı')+1.); b.save(); kamera(b, 960, 545, 1.03+.03*sm(t, a, a+5)); kat(b, 'fidan_arka', _fidan_arka); b.save(); b.tasi(FX, FY); agac(b, 0, 0, 560, 47, 1., g, .014*math.sin(t*1.5)); b.restore()
    x, y = lerp(330, 520, u), lerp(250, 400, u); bust(b, x, y, 1.62, col=HIRKA, yaka='halat', tohum=2, uz=760, a=.10*u); bas_(b, x+10, y+6+2*math.sin(t*1.5), 1.62, 1, .10+.20*u, 'dos', goz=(.80-.12*g)*goz_kirp(t, 9), bak=(.55, .75), gul=.55*g, kas=.25*g, cat=0., golge=.35); bkol(b, x, y, 1.62, 1, -1, (-20, 500), (lerp(120, 338, u), lerp(560, 372, u)), HIRKA, 'acik', ela=-.32, tohum=6)
    nefes(b, x+110, y+118, t, 1.6, a=.55, tohum=3); b.restore(); kar_yag(b, t, 70, 15, 60, (2., 6.), -22, .9); cerceve(b)
    return b, dict(harman(GUN_L, GECE_L, .35), noktalar=[(FX, 600, 260, 620, (1.5*g, .95*g, .42*g))])
# ---- mum: fidanın yerinde yanar
def mum_yakin(t, S):
    """'Akşamları bir mum': karanlıkta tek alev, sonra yüz."""
    b = Lake(S); a = kel('B03', 'Akşamları'); m = kel('B03', 'bir mum'); y = sm(t, m-.15, m+.5); z = lerp(1.55, 1., sm(t, m+.6, m+2.6)); b.save(); kamera(b, lerp(1027, 960, sm(t, m+.6, m+2.6)), lerp(563, 540, sm(t, m+.6, m+2.6)), z); b.boya(tum(), rgb('120c0e'), doku='tem', ol=1.8); b.sis(daire(1240, 640, 700, 520), rgb('5e361e'), .7*y, 170)
    masa_yakin(b, t, y, gul=.55*sm(t, kel('B03', 'Bu da ikinci'), kel('B03', 'Bu da ikinci')+1.), bak=(.75, .35), goz=.95*goz_kirp(t, 4), kas=.15)
    mum(b, 1240, 980, 1.75, t, 170, guc=y, samdan=True)
    b.incelt(daire(1240, 640, 420, 380), .62*y, 130); b.restore(); cerceve(b); L = mum_l(960+(1240-lerp(1027, 960, sm(t, m+.6, m+2.6)))*z, 620, t, max(.03, y)*1.1, 1000); L['kr'] = tuple(c*(.05+.95*y) for c in L['kr']); L['ort'] = tuple(c*(.10+.90*y) for c in L['ort']); return b, L
def _govde_y(b): b.save(); b.tasi(590, 480); b.olc(2.05); _govde(b); b.restore()
def masa_yakin(b, t, y=1., **f): kat(b, 'govde_y', _govde_y); bas_(b, 604, 486+3*math.sin(t*1.5), 2.05, 1, f.pop('a', .06)+.006*math.sin(t*1.5+1), 'dos', kc=(18, 11, 11), golge=.8, **f)
# ---- yaz hikâyesi: kâğıttan açılan bahar
def _yazda(b):
    """Kâğıdın içindeki küçük dünya (1920x1080 değil: 900x560, sol üst 0,0)."""
    p = dik(0, 0, 900, 560, 40); b.save(); b.kirp(p); b.boya(p, rgb('f6c860'), doku='tem', ol=1.4, ton=(0, 0, 0, 380, rgb('fbe9b4'))); b.sis(daire(640, 210, 260, 200), (255, 244, 200), .8, 60); b.boya(egri([(-40, 300), (200, 250), (460, 290), (700, 240), (960, 290), (960, 620), (-40, 620)]), rgb('8fae4a'), doku='tem', aci=.1, h=2, kab=30); b.boya(egri([(-40, 380), (240, 340), (560, 380), (960, 330), (960, 620), (-40, 620)]), CIMEN, doku='tem', aci=-.1, h=2, kab=30)
    r = rg(21, 1)
    for i in range(12): x, y, s_ = 60+72*i+r.uniform(-20, 20), 330+40*math.sin(i*1.9)+20, r.uniform(.7, 1.05); ot_yigini(b, x, y, s_)
    b.restore()
def ot_yigini(b, x, y, s): b.save(); b.tasi(x, y); b.olc(s); p = egri([(-44, 10), (-36, -30), (-6, -66), (8, -66), (36, -30), (44, 10), (0, 16)]); b.sis(daire(16, 12, 56, 10), rgb('3c5a22'), .6, 6); b.boya(p, SAFRAN, h=5, kab=26, doku='tem', aci=1.4, ton=(-40, 0, 44, 0, rgb('a8641e'))); tara(b, [(-8, -62), (8, -62)], [(-40, 8), (0, 14), (40, 8)], 18, None, 1.8, .8, 3, (.7, 1), .02, 2); b.restore()
def cicek(b, x, y, s, tohum, u=1., t=0., col=None):
    if u <= 0: return
    r = rg(tohum, 17); u = 1+1.9*(u-1)**3+.9*(u-1)**2; c = col or (ZINCEFRE, LAZUR, rgb('f4e9d0'), rgb('e58aa0'), SAFRAN, rgb('7a5cb0'))[tohum % 6]; b.save(); b.tasi(x, y); b.don(.05*math.sin(t*1.7+tohum)); b.olc(s*max(.01, u)); h = r.uniform(110, 190); kv = r.uniform(-26, 26); G = [(0, 0), (kv*.6, -h*.5), (kv, -h)]; b.boya(kalem(G, 5, 3), rgb('4c7a34'), doku=None, h=1.5, kab=3); b.altin(kalem([(q[0]+2, q[1]) for q in G], 1.4, .8), a=.7, dolu=True)
    for k in (-1, 1): b.boya(yaprak(kv*.4, -h*(.3+.12*k), -math.pi/2+k*.9, 44, 9, k*.1), rgb('5e8f3a'), h=2, kab=8, doku=None)
    n = 5+tohum % 4
    for i in range(n): a = 2*math.pi*i/n+r.uniform(-.1, .1); q = yaprak(kv, -h, a, 27, 10); b.boya(q, c, h=3, kab=8, doku=None, ton=('r', kv, -h, 30, kar(c, (40, 10, 20), .35))); b.altin(ince([(kv+6*math.cos(a), -h+6*math.sin(a)), (kv+22*math.cos(a), -h+22*math.sin(a))], 2), a=.7, dolu=True)
    b.altin(daire(kv, -h, 6.5), dolu=True, h=4); b.restore()
def yaz(t, S):
    b = Lake(S); a = s0('B04'); u = sm(t, kel('B04', 'Bu karanlıkta')+.2, kel('B04', 'güneş')+.4); kp = sm(t, s1('B04')+.8, s1('B04')+1.8); u2 = u*(1-kp); z = 1.04; b.save(); kamera(b, 975, 545, z); b.boya(tum(), rgb('120c0e'), doku='tem', ol=1.8); b.sis(daire(1240, 640, 700, 520), rgb('5e361e'), .7, 170); b.sis(daire(1240, 760, 620, 420), rgb('b88a30'), .55*u2, 140)
    masa_yakin(b, t, 1, a=.16, bak=(.75, .85), goz=.62*goz_kirp(t, 4), gul=.35*u2, cat=.12*(1-u2))
    # kâğıt ve içinden kalkan dünya
    P = [(880, 830), (1500, 806), (1640, 1010), (830, 1040)]; kagit(b, P, 8, yazili=.25+.6*sm(t, a-1, s1('B04')), satir=7)
    if u2 > .045:
        X0, Y0, w, h = 905, 850, 640, 410*u2; m = skia.Matrix(); m.setPolyToPoly([skia.Point(0, 560), skia.Point(900, 560), skia.Point(900, 0), skia.Point(0, 0)], [skia.Point(X0, Y0+8), skia.Point(X0+w, Y0-14), skia.Point(X0+w+34*u2, Y0-h-24*u2), skia.Point(X0-22*u2, Y0-h)]); b.save(); b.ekle(m)
        q = dik(0, 0, 900, 560, 40); kat(b, 'yazda', _yazda, 1.); gy = lerp(420, 150, sm(t, kel('B04', 'güneş'), kel('B04', 'güneş')+1.4)); b.save(); b.kirp(q); g = daire(660, gy, 62); b.altin(g, dolu=True, h=9); b.isik(daire(660, gy, 130), (255, 190, 80), .35, 40); b.boya(egri([(480, 330), (700, 262), (960, 300), (960, 420), (480, 420)]), rgb('8fae4a'), doku='tem', aci=.1); [ot_yigini(b, 560+88*i, 356+14*(i % 2), .8) for i in range(5)]
        cu = sm(t, kel('B04', 'on bir'), s1('B04')+.6); cx = lerp(-60, 330, cu); adam(b, cx, 508, .46, 1, 'cocuk', rgb('d5412a'), 'gomlek', uz=820, etek=20, pant=rgb('2f5d9e'), yur=cx/24., kb=.70, kol1=((-240, 440), (-330, 330)), kol2=((250, 430), (350, 330)), el1='acik', el2='acik', ifade=dict(golge=0., gul=.8), omuz=.8); b.restore(); b.altin(q, 5); b.restore()
        for i in range(15): X = 900+46*i; cicek(b, X, 868-1.6*i+10*math.sin(i*2.1), .74+.2*math.sin(i*3.3), i+3, sm(t, kel('B04', 'biçilmiş')-.6+.07*i, kel('B04', 'biçilmiş')+.4+.07*i)*(1-kp), t)
    yz = 1-sm(t, kel('B04', 'Bu karanlıkta'), kel('B04', 'Bu karanlıkta')+1.); q = 24*math.sin(t*2.1); tuy(b, 1330+q+260*(1-yz), 960+3*math.sin(t*23)*yz+90*(1-yz)); bkol(b, 590, 480, 2.05, 1, -1, (-20, 470), (330+(q+250*(1-yz))/2.05, 268+44*(1-yz)), HIRKA, 'kalem', ela=-.10, tohum=6)
    mum(b, 1740, 940, 1.5, t, 170); b.incelt(daire(1700, 640, 300, 320), .5, 110); b.restore(); cerceve(b); return b, mum_l(1700, 560, t, 1.1, 1100, ek=[(1230, 640, 220, 520, (.95*u2, .8*u2, .42*u2))])
# ---- kapı
KP = (1330, 560)
def _kapi(b, acik=0.):
    b.boya(tum(), rgb('17110f'), doku='tem', aci=.1, ol=1.6); r = rg(11, 3)
    for i in range(8):
        y = 20+128*i; X = -40+r.uniform(0, 90)
        while X < W+60: w = r.uniform(150, 270); q = dik(X+6, y+5, X+w-6, y+122, 16); b.sis(q, kar(rgb('1c1416'), rgb('5a4030'), r.uniform(.25, .6)), .6, 5); b.kabart(q, 3, 5); X += w
    kk = lambda e: egri([(1330-250-e, 1010, 's'), (1330-250-e, 380), (1330-190-e*.8, 190-e*.6), (1330, 120-e), (1330+190+e*.8, 190-e*.6), (1330+250+e, 380), (1330+250+e, 1010, 's')]); b.boya(kk(46), rgb('3d3236'), h=4, kab=18, doku='tem', aci=1.2); b.altin(kk(46), 2.2, .6); b.boya(kk(0), rgb('050304'), doku=None)
def _kanat(b):
    kk = egri([(1080, 1006, 's'), (1080, 380), (1140, 190), (1330, 120), (1520, 190), (1580, 380), (1580, 1006, 's')]); b.boya(kk, rgb('4b2f1e'), h=5, kab=16, doku='tem', aci=1.57, ton=(1080, 0, 1580, 0, rgb('6d4527'))); b.save(); b.kirp(kk)
    for i in range(1, 6): b.cizgi(yol([(1080+84*i, 100), (1080+84*i, 1010)]), rgb('1d100a'), 3.4, .9, .5)
    for y in (330, 620, 900):
        q = dik(1070, y-22, 1590, y+22); b.boya(q, rgb('2b2a32'), h=5, kab=9, doku='duz'); b.altin(yol([(1070, y-20), (1590, y-20)]), 1.6, .7)
        for i in range(9): b.boya(daire(1108+56*i, y, 9), rgb('5a5a68'), h=6, kab=9, doku=None); b.altin(daire(1106+56*i, y-3, 3), dolu=True, a=.8)
    b.restore(); b.boya(dik(1270, 420, 1390, 500, 8), rgb('201d24'), h=5, kab=10, doku='duz'); b.altin(dik(1270, 420, 1390, 500, 8), 2.4); b.boya(dik(1286, 434, 1374, 486, 4), rgb('0a0809'), doku=None); [b.boya(dik(1300+22*i, 434, 1306+22*i, 486), rgb('3a3a46'), h=3, kab=4, doku=None) for i in range(4)]; b.altin(kk, 2.6, .8); b.altin(daire(1530, 640, 24), 6, 1., h=3)
def kapi(t, S):
    """Koridorda ayak sesleri; kapı altından ışık, geçen gölgeler; sonra kapı açılır, bahar paltosu gelir."""
    b = Lake(S); a = s0('B05'); ac = sm(t, s0('B06')+.15, s0('B06')+1.3); g = .55+.45*sm(t, kel('B05', 'Kapılar'), kel('B05', 'Kapılar')+.25)*(1-sm(t, kel('B05', 'kapanıyordu')+.5, kel('B05', 'kapanıyordu')+.7)); gl = [((t-a+.8*i)*.40) % 1 for i in range(3)]
    m = kel('B06', 'geri verdiler'); yk = sm(t, m-.15, kel('B06', 'Nisandı')+.2); yk = yk*yk; b.save(); kamera(b, lerp(lerp(960, 990, sm(t, a, s0('B06'))), 1257, sm(yk, 0, .5)), lerp(lerp(545, 560, sm(t, a, s0('B06'))), 474, sm(yk, 0, .5)), lerp(1.03, 1.11, sm(t, a, s0('B06')))*math.exp(yk*math.log(6.1))); kat(b, 'kapi', _kapi, 1. if yk <= 0 else 2.)
    ic = egri([(1080, 1006, 's'), (1080, 380), (1140, 190), (1330, 120), (1520, 190), (1580, 380), (1580, 1006, 's')])
    if ac > 0:
        b.boya(ic, rgb('6a4120'), doku='tem', ton=('r', 1380, 420, 520, rgb('f3b95a'))); b.save(); b.kirp(ic); b.isik(daire(1380, 420, 380), (255, 180, 80), .35*ac, 110); gardiyan(b, t, ac); b.restore()
    w = 1-.90*ac; b.save(); b.tasi(1580, 0); b.olc(max(.06, w), 1); b.tasi(-1580, 0); kat(b, 'kanat', _kanat); b.restore()
    if ac < .9:                                                                           # eşik ışığı
        p = dik(1086, 994, 1086+494*w, 1008); b.boya(p, rgb('ffc868'), doku=None); b.isik(p, (255, 190, 90), .8*g); b.isik(yol([(1080, 1006), (1580, 1006), (1700, 1090), (900, 1090)], True), (255, 170, 70), .30*g, 16)
        b.save(); b.kirp(dik(1086, 900, 1574, 1100))
        for v in gl: X = lerp(1000, 1660, v) if int((t-a)*.4) % 2 == 0 else lerp(1660, 1000, v); [(b.boya(dik(X+dx-26, 990, X+dx+26, 1010), (8, 5, 5), doku=None), b.sis(yol([(X+dx-26, 1006), (X+dx+26, 1006), (X+dx+60, 1090), (X+dx-60, 1090)], True), (0, 0, 0), .6, 8)) for dx in (0, 74)]
        b.restore()
    bk = sm(t, a+.4, a+1.3); kat(b, 'govde_y', _govde_y, x=-150, y=40); bas_(b, 604-150, 526+3*math.sin(t*1.5), 2.05, 1, .14-.16*bk, 'dos', kc=(14, 9, 9), golge=.8, bak=(.3+.6*bk, .8-.8*bk), goz=(.6+.45*bk)*goz_kirp(t, 6), kas=.45*bk, agiz=.10*bk*(1-sm(t, a+1.5, a+2.1))+.06*sm(t, s0('B06')+.2, s0('B06')+.5)*(1-sm(t, s0('B06')+1.2, s0('B06')+1.8)))
    b.restore(); cerceve(b); return b, harman(mum_l(300, 200, t, .55, 900, ek=[(1330, 1000, 160, 420, (1.8*g, 1.1*g, .5*g))]), dict(GECE_L, noktalar=[(1380, 420, 340, 900, (2.4, 1.6, .85))]), ac)
def kasket(b, col=rgb('3b4152'), bant=NAR):
    """Asker kasketi: siperliksiz, yassı."""
    p = egri([(-104, -96), (-116, -148), (-70, -196), (20, -206), (96, -176), (104, -130), (88, -92), (0, -104)]); b.boya(p, col, h=8, kab=40, doku='duz'); q = egri([(-104, -94), (-108, -122), (-20, -134), (92, -122), (90, -92), (0, -106)]); b.boya(q, bant, h=4, kab=10, doku='duz'); b.altin(egri([(-107, -122), (-20, -134), (92, -122)], False), 2.4, .8)
def palto_katli(b):
    """Katlanmış bahar paltosu, üstünde kırmızı boyun bağı; ortası 0,0, eni 320."""
    p = egri([(-168, -66, 's'), (0, -74), (168, -66, 's'), (176, 0), (164, 84, 's'), (0, 94), (-164, 84, 's'), (-176, 0)]); q = skia.Path(p); q.offset(6, 16); b.sis(q, (0, 0, 0), .5, 12); b.boya(p, BAHAR, h=9, kab=30, doku='kumas', aci=.1, ton=(0, -70, 0, 90, rgb('256a4e'))); b.save(); b.kirp(p)
    for x in (-118, 118): b.sis(egri([(x-10, -80), (x+4*(1 if x > 0 else -1), 0), (x-6, 100), (x+16, 100), (x+18, -80)]), rgb('123a2b'), .6, 8)
    for i in range(2): kivrim(b, [(-170, 44+24*i), (0, 54+24*i), (170, 44+24*i)], 12, BAHAR, None, 2)
    b.restore(); [b.boya(egri([(0, -62, 's'), (k*52, -84), (k*92, -60, 's'), (k*64, -22), (k*70, -8, 's'), (0, 44, 's')]), kar(BAHAR, SUT, .20), h=5, kab=12, doku='kumas') for k in (-1, 1)]; [b.altin(egri([(k*52, -84), (k*92, -60, 's'), (k*64, -22), (k*70, -8, 's'), (0, 44, 's')], False), 3., .9) for k in (-1, 1)]; [b.altin(daire(0, 58+20*i, 6), dolu=True, h=5) for i in range(2)]; b.altin(p, 2.6, .7)
    q = egri([(-150, -72), (-40, -98), (60, -92), (150, -70), (146, -50), (40, -66), (-50, -70), (-146, -48)]); b.boya(q, NAR, h=7, kab=16, doku='kumas', aci=.1); kivrim(b, [(-140, -62), (0, -84), (140, -62)], 9, NAR, q, 2)
def gardiyan(b, t, u): adam(b, 1330, 1120, 1.16, -1, 'gard', rgb('4a5266'), 'dik', ic=NAR, uz=1350, kol1=((-236, 520), (30, 580)), kol2=((246, 500), (250, 570)), el1='tut', el2=None, ifade=dict(isik=-1, golge=.4, bak=(.3, .4), goz=.85*goz_kirp(t, 12)), baslik=kasket, basa=.05, ust=lambda c: (c.save(), c.tasi(150, 520), palto_katli(c), el(c, 176, 66, 2.5, 1.0, -1, 'tut', KISI['gard']['ten']), c.restore()))
def _bahar(b):
    """Paltonun içi nisan."""
    b.boya(tum(), BAHAR, doku='kumas', aci=1.4, ol=1.5, ton=('r', 1000, 430, 1100, rgb('8ed29c'))); b.sis(daire(1000, 400, 620, 420), rgb('d9f0c0'), .35, 160)
    for i in range(5): kivrim(b, [(60+440*i, -60), (30+440*i+30*math.sin(i), 540), (90+430*i, 1140)], 60, BAHAR, None, 0)
DAL = [(-60, 210, .12, 760, 3, 0.), (1990, 130, math.pi-.10, 840, 5, .12), (-70, 760, -.22, 640, 8, .25), (2000, 640, math.pi+.16, 660, 12, .3), (700, -60, 1.25, 430, 15, .38), (1180, -70, 1.7, 460, 21, .2)]
def bahar(t, S):
    """Nisan: palto kareyi doldurur, çiçek açar; sonra sırtındadır."""
    b = Lake(S); a = kel('B06', 'Nisandı')-.2; g = sm(t, kel('B06', 'verdikleri')-.3, kel('B06', 'verdikleri')+.9); b.save(); kamera(b, 960, 540, 1.02+.05*g); kat(b, 'bahar', _bahar, a=1.)
    for (x, y, aa, L_, k, d) in DAL: cicekli_dal(b, x, y, aa, L_, k, sm(t, a+d*.8, a+1.5+d*.8), t, 1.25)
    for i in range(16): x = 60+122*i; cicek(b, x, 1110+16*math.sin(i*2.), 1.5+.5*math.sin(i*1.7), i+2, sm(t, a+.05*i*.6, a+.8+.05*i*.6), t)
    b.restore()
    if g > 0:                                                                              # palto üstünde: hücre karanlığı geri gelir
        c = Lake(S); c.save(); kamera(c, 960, 545, 1.03); kat(c, 'kapi', _kapi); c.sis(daire(1100, 500, 800, 600), rgb('6a4120'), .5, 160); bust(c, 900, 470, 1.75, col=BAHAR, boyun=NAR, uz=700); bas_(c, 912, 476+3*math.sin(t*1.5), 1.75, 1, .05, 'dos', kc=(14, 9, 9), golge=.7, bak=(.1, .9*(1-sm(t, s1('B06')-.6, s1('B06')))), goz=.8*goz_kirp(t, 8), kas=.2, gul=.15); bkol(c, 900, 470, 1.75, 1, -1, (-240, 470), (-52, 336), BAHAR, 'gevsek', els=1.28, ela=-.5); c.restore(); cerceve(c)
        cerceve(b); return b, dict(GUN_L), c, dict(GECE_L, noktalar=[(1700, 420, 340, 1100, (2.2, 1.45, .8))]), g
    cerceve(b); return b, dict(GUN_L)
PLAN = [('kale', s0('B01')-1., kale, dict(sure=1.2, merkez=(1660, 660), en=460)), ('hucre', s1('B01')+.35, hucre, dict(sure=1.3, merkez=(960, 540), en=420)), ('bahce', s0('B03')+3.3, bahce, dict(sure=1.5, merkez=(960, 540))), ('fidan', kel('B03', 'On yedincisi')-.1, fidan, dict(sure=1.2, merkez=(1350, 800), en=460)),
 ('mum', kel('B03', 'Akşamları')-.55, mum_yakin, dict(sure=1.5, merkez=(FX-50, 640), en=560, ters=True)), ('yaz', s0('B04')-1., yaz, dict(sure=1.2, aci=.2)), ('kapi', s1('B04')+1.1, kapi, dict(sure=1.2, aci=0.)), ('bahar', kel('B06', 'Nisandı')-.3, bahar, dict(sure=1.1, merkez=(960, 540), en=460))]
