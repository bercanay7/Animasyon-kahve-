"""A: kanca. Tepe ve mızraklar; sökülen ülke; boş taht; sur; kardeşler; dikilen satır ve ad."""
from mekan import *
z_ = lambda i: Z[i][0]
TP = [(-80, 860), (200, 830), (520, 760), (860, 700), (1180, 716), (1500, 800), (1800, 850), (2000, 880)]
def _a1_arka(b):
    gok(b, 1080, -460, rgb('d4602c'), rgb('f2ad4a'), 34, None, 17, tohum=2, ton=.07); b.parca(daire(1330, 400, 128), rgb('f7cf6c'), 'bez', 3, 60, 8, kal=.6); b.dikis(daire(1330, 400, 112), rgb('fff0c0'), 14, 12, 4)
    for P, c1, c2, s, n in (([(-60, 600), (300, 540), (760, 610), (1200, 560), (1600, 600), (1980, 530)], 'c26a3c', 'a8583c', 3, 9), ([(-60, 720), (360, 690), (800, 730), (1300, 650), (1700, 700), (1980, 660)], 'b9632f', '8f4a34', 5, 8)): q = tepe(b, P, rgb(c1), h=5+s, kabH=16); tarla(b, q, P, s, rgb(c1), rgb(c2), n, 150, .85, .25)
def _a1_tepe(b): q = tepe(b, TP, rgb('a5572c'), h=16, kabH=30); tarla(b, q, TP, 11, rgb('c08a3a'), rgb('8a4a2c'), 8, 170, .9, .30)
# mızraklar: (x, ucun son yeri y, açı, boy, kalınlık, ne zaman 0-1, kat)
def _halka():
    r = _r(61, 4); A = [(x+r.uniform(-14, 14), 470+90*abs((x-930)/900)**1.3+r.uniform(-26, 26), (x-930)/2600., 620, 6.5, .04+.5*r.random(), 0) for x in np.linspace(60, 1850, 34)]
    B = [(x+r.uniform(-12, 12), 640-40*abs((x-960)/900)+r.uniform(-24, 24), (x-960)/3600., 900, 15, .34+.60*abs(1-abs((x-960)/960)), 2) for x in np.linspace(-20, 1940, 15)]; return A, B
def _mizraklar(b, t, kat, T0, T1):
    for i, (x, y, a, L, w, v, k) in enumerate(_halka()[0 if kat == 0 else 1]):
        t0 = lerp(T0, T1, v); u = yay(t, t0, t0+.42, 1.4)
        if u <= 0: continue
        d = (1-u)*(L*.75 if kat else 330); s_ = .008*math.sin(t*2.2+i); igne(b, x-math.sin(a)*d, y+d*math.cos(a), L, a+s_, w, flama=(KIZIL, SAFRAN, rgb('3a6f74'))[i % 3] if (i % 2 == 0 or kat) else None, t=t+i, h=30 if kat else 8, ip_=None)
def a1(b, t):
    T1 = kel('A01', 'esir'); b.save(); v = sm(t, -1, z_('A02')+.6); kamera(b, lerp(980, 930, v), lerp(545, 520, v), lerp(1.02, 1.20, v)); bas(b, 'a1arka', _a1_arka); _mizraklar(b, t, 0, .1, T1+.3); bas(b, 'a1tepe', _a1_tepe)
    hu = math.sin(t*1.9); ur = sm(t, T1-.6, T1+.5); atli(b, 'bayezid', 905, 762, .92, 1, 0, 0, at_=dict(bas=.06+.10*ur+.05*hu, boyun=.05+.10*math.sin(t*1.3), kulak=.2+.6*ur, goz=1.1, kuyruk=.3*hu, yele=SIYAH), ifade=dict(bak=(-.7+1.4*sm(math.sin(t*1.7), -.3, .3), .1), kas=.3+.5*ur, cat=.35, goz=1.+.12*ur), bin=dict(pelerin=KOYUY, ruz=.6), t=t)
    _mizraklar(b, t, 1, .6, T1+.75); b.restore(); L = dict(AKSAM); L['arka'] = (1330, 400, 1500, ((255, 215, 120), (250, 120, 46), (120, 28, 26)), (0, .42, 1), 1.15); L['nok'] = []; return L
# ---- A02: ülke dikişlerinden söküler, altında karanlık otağ
CEK = ((880, 440), (330, 190), (180, 640), (560, 1010), (1090, 1030), (1420, 330), (1500, 760), (1880, 480), (1840, 1040), (940, -160))       # kişinin parçası bütün kalır
def T_a2(): return z_('A02')-.10
def _dus(t):
    T = T_a2(); r = _r(62, 3); K = [(r.uniform(-.5, .5), r.random()) for _ in range(12)]; t1 = kel('A02', 'toprakları')-.1; t2 = kel('A02', 'Osmanlı')-.1
    def f(i, c, u):
        a = sm(t, T, T+1.3); x, y = c[0]-960, c[1]-540; s = a*(26+20*K[i][1]); dx, dy = x*s/420., y*s/420.; g = sm(t, t1, t1+1.4); dx += x*.10*g; dy += y*.10*g; an = K[i][0]*(.05*a+.10*g); q = max(0, t-t2-.16*K[i][1]*4-.10*(1-c[1]/H)); return dx+K[i][0]*60*q*q, dy+1350*q*q, an+K[i][0]*1.2*q*q, 8+46*a+30*g+120*min(1, q)
    return f
def _oda(b): otag_ici(b, rgb('5e1a34'), rgb('1f3566'), 5, 770)
YR = (('suleyman', 330, 1), ('isa', 640, 1), ('musa', 1284, -1), ('mehmed', 1600, -1))
def a2oda(b, t, tahtli=True, kard=True):
    b.save(); t0 = kel('A02', 'Geride'); v = sm(t, t0-.8, z_('A03')+.4); kamera(b, 960, lerp(560, 540, v), lerp(1.12, 1.0, v)); bas(b, 'oda', _oda)
    if kard:
        for i, (k, x, y) in enumerate(YR): boydan(b, k, x, 985+(10 if i in (0, 3) else -18), 1.16 if i in (0, 3) else 1.06, y, ifade=dict(bak=(.75*sm(t, kel('A02', 'tek')-.1+.12*i, kel('A02', 'tek')+.2+.12*i), .15), kas=.15), kol1=((-24, 78), (22, 138)), kol2=((24, 78), (-16, 136)), t=t+i)
    if tahtli: taht(b, 962, 936, 1.0)
    b.restore()
def oda_isik(t):
    a, c = kel('A02', 'kardeşler'), kel('A02', 'tek'); u, v = sm(t, a-.2, a+.5), sm(t, c-.1, c+.6); L = dict(KARA); L['nok'] = [(330, 360, 230, 430, tuple(1.5*u*q for q in (1.3, .82, .46))), (1600, 360, 230, 430, tuple(1.5*u*q for q in (1.3, .82, .46))), (650, 380, 230, 340, tuple(1.2*u*q for q in (1.2, .82, .5))), (1290, 380, 230, 340, tuple(1.2*u*q for q in (1.2, .82, .5))), (962, 300, 300, 420, tuple(2.6*v*q for q in (1.4, 1.02, .56)))]; L['ruz'] = .3; return L
def a2(t, S):
    b = Bez(S); T = T_a2(); a2oda(b, t); u = ln(t, T, T+1.); f = Bez(S, saydam=True)
    if t < kel('A02', 'Osmanlı')+1.6: L0 = a1(f, t); yirt(b, f.resim(), S, u, 4, CEK, rgb('f0d8a0'), _dus(t))
    else: L0 = AKSAM
    return b, harman(L0, oda_isik(t), sm(t, kel('A02', 'Osmanlı')-.1, kel('A02', 'Osmanlı')+.9)), None
def ilk(t, S): b = Bez(S); return b, a1(b, t), None
# ---- A03: otağ düşer, taht surun kapısında kalır
def T_a3(): return z_('A03')-.35
def _sur_arka(b):
    gok(b, 980, -520, rgb('e7a06a'), rgb('f6d79a'), 34, None, 15, tohum=8, ton=.06)
    for i, (x, y, s) in enumerate(((240, 330, 1.2), (1560, 300, 1.4), (980, 250, 1.))): bulut(b, x, y, s, rgb('fbe3c0'), .55, tohum=i+20, ic=rgb('fff4dc'), en=1.5, h=6)
    P = [(-80, 560), (420, 500), (980, 470), (1500, 505), (2000, 560)]; q = tepe(b, P, rgb('b08a5c'), h=6, kabH=16); tarla(b, q, P, 9, rgb('c29a5e'), rgb('8c8a4a'), 10, 130, .8, .2)
    r = _r(71)
    for i in range(34):                                                                   # surun arkasında damlar
        x = -40+i*60+r.uniform(-12, 12); h = r.uniform(50, 120); w = r.uniform(56, 86); y = 560; c = (rgb('d9c09a'), rgb('c8a27c'), rgb('e6d3ac'), rgb('b98a6a'))[int(r.integers(4))]; b.parca(dik(x, y-h, x+w, y+60, 3), c, 'keten', 9, 14, 6, dokuH=.4); b.parca(yol([(x-7, y-h+3), (x+w/2, y-h-26), (x+w+7, y-h+3)], True), rgb('a4482f'), 'kadife', 11, 10, 6)
        if r.random() > .5: b.parca(dik(x+w*.35, y-h+18, x+w*.58, y-h+44, 3), rgb('4a3040'), 'bez', 11, 4, -2)
    b.parca(egri([(1190, 470, 's'), (1196, 410), (1250, 360), (1306, 410), (1312, 470, 's')]), rgb('8d8fa0'), 'kadife', 12, 40, 24); b.parca(dik(1176, 464, 1326, 560, 4), rgb('d9c09a'), 'keten', 12, 14, 8, dokuH=.4); [b.kivrim([(1250+k*52, 468), (1250+k*34, 390), (1250, 362)], 8, 5) for k in (-.8, -.3, .3, .8)]; [b.parca(dik(1190+i*34, 486, 1206+i*34, 520, 7), rgb('4a3040'), 'bez', 13, 4, -2) for i in range(4)]
def _dis(b, x0, x1, y, w=46, h=40):
    n = int(round((x1-x0)/w/1.6)); g = (x1-x0)/(n*1.6-.6); return [dik(x0+i*1.6*g, y-h, x0+i*1.6*g+g, y+8, 3) for i in range(n)]
def _duvar(b, x0, x1, y, y1, tas=rgb('d2bd96'), h=18):
    """Taş ve tuğla kuşaklı sur parçası."""
    [b.parca(p, tas, 'keten', h, 8, 7, dokuH=.45) for p in _dis(b, x0, x1, y)]; p = dik(x0, y, x1, y1, 3); b.parca(p, tas, 'keten', h, 24, 12, dokuH=.45); b.save(); b.kirp(p); k = y+54
    while k < y1: b.parca(dik(x0-9, k, x1+9, k+26, 2), rgb('b4543a'), 'kece', h+4, 7, 5); [b.dikis(yol([(x0, k+7+j*11), (x1, k+7+j*11)]), rgb('f0d2a8'), 12, 6, 2.2, .8, .8, faz=j*9) for j in range(2)]; [b.dikis(yol([(x0+(17 if j % 2 else 0), k+44+j*22), (x1, k+44+j*22)]), rgb('a08a64'), 26, 8, 2.4, .8, 2.) for j in range(3)]; k += 118
    b.restore()
def _kule(b, x, w, y, y1, h=34):
    _duvar(b, x-w/2, x+w/2, y, y1, rgb('dcc8a0'), h); b.parca(dik(x-w/2-10, y+4, x+w/2+10, y+20, 4), rgb('c0a878'), 'keten', h+8, 6, 5); [b.parca(dik(x-9+k, y+86, x+9+k, y+134, 9), rgb('43303e'), 'bez', h+6, 5, -3) for k in ((-w*.2, w*.2) if w > 150 else (0,))]
def _sur(b):
    _duvar(b, -80, 700, 560, 1120); _duvar(b, 1220, W+80, 560, 1120); [_kule(b, x, 170, 470, 1120) for x in (170, 1750)]; [_kule(b, x, 150, 500, 1120, 30) for x in (470, 1450)]
def _kapi_on(b):
    """Kapı kulesi: ortasında açıklık."""
    p = skia.Op(dik(660, 372, 1260, 1130, 3), KAPI(), skia.PathOp.kDifference_PathOp); [b.parca(q, rgb('dcc8a0'), 'keten', 40, 8, 7, dokuH=.45) for q in _dis(b, 648, 1272, 372, 52, 46)]; b.parca(p, rgb('dcc8a0'), 'keten', 40, 26, 14, dokuH=.45); b.save(); b.kirp(p)
    for k in (430, 560, 690, 820, 950): b.parca(dik(650, k, 1270, k+28, 2), rgb('b4543a'), 'kece', 44, 7, 5); [b.dikis(yol([(650, k+7+j*12), (1270, k+7+j*12)]), rgb('f0d2a8'), 12, 6, 2.2, .8, .8, faz=j*9) for j in range(2)]; [b.dikis(yol([(650, k+52+j*24), (1270, k+52+j*24)]), rgb('a08a64'), 28, 8, 2.4, .8, 2.) for j in range(3)]
    b.restore(); K = KAPI(); Q = ornek([(772, 1000), (772, 700), (790, 610), (860, 540), (960, 516), (1060, 540), (1130, 610), (1148, 700), (1148, 1000)], 60)
    for i in range(0, 58, 3): b.parca(serit(Q[i:i+3], 50), (rgb('ead9b4'), rgb('b4543a'))[(i//3) % 2], 'keten', 50, 8, 7, dokuH=.4)
    b.kordon(K, ALTIN, 8, h=4)
def KAPI(d=0): return egri([(792-d, 1140, 's'), (792-d, 700), (808-d, 622-d*.4), (872-d*.6, 560-d*.8), (960, 538-d), (1048+d*.6, 560-d*.8), (1112+d, 622-d*.4), (1128+d, 700), (1128+d, 1140, 's')])
def _yol_on(b): P = [(-80, 1000), (500, 985), (960, 978), (1400, 985), (2000, 1000)]; q = tepe(b, P, rgb('8f7a42'), h=52, kabH=22); tarla(b, q, P, 12, rgb('a08a4a'), rgb('7a7038'), 9, 120, .85, .25); b.parca(yol([(800, 972), (1120, 972), (1400, 1140), (520, 1140)], True), rgb('d9bd8c'), 'keten', 64, 20, 8, dokuH=.5); ot(b, np.linspace(20, 1900, 17)+24*np.sin(np.arange(17)*2.3), 1056, 1.3, rgb('6f7434'), 5)
def kapi_u(t): a = kel('A03', "İstanbul'u"); return sm(t, a-.15, a+1.15)
def a3b(b, t):
    """Sur sabahı. Kapının açıklığında taht; kanatlar üstüne kapanır, sonra ışıkla açılır."""
    T = T_a3(); v = sm(t, T, T+2.6); u = kapi_u(t); b.save(); kz = zk(t); kamera(b, 960, lerp(760, 610, v) if t < T_a4() else lerp(610, 800, sm(t, T_a4(), T_a4()+1.3)), lerp(1.5, 1.0, v)*kz); bas(b, 'surarka', _sur_arka); bas(b, 'sur', _sur)
    b.save(); b.kirp(KAPI(2))
    if t < T_a4()+3: b.save(); b.tasi(960, 800); b.olc(1/KZ); b.tasi(-960, -540); a4ic(b, t); b.restore()
    b.restore(); bas(b, 'kapion', _kapi_on)
    b.restore(); return b
