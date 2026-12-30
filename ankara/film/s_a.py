"""A: kanca. Tepe ve mızraklar; sökülen ülke; boş taht; sur; kardeşler; dikilen satır ve ad."""
from mekan import *
from erguvan import erguvan
z_ = lambda i: Z[i][0]
TP = [(-80, 860), (200, 830), (520, 760), (860, 700), (1180, 716), (1500, 800), (1800, 850), (2000, 880)]
def _a1_arka(b):
    gok(b, 1080, -460, rgb('d4602c'), rgb('f2ad4a'), 34, None, 17, tohum=2, ton=.07); b.parca(daire(1330, 400, 128), rgb('f7cf6c'), 'bez', 3, 60, 8, kal=.6); b.dikis(daire(1330, 400, 112), rgb('fff0c0'), 14, 12, 4)
    for P, c1, c2, s, n in (([(-60, 600), (300, 540), (760, 610), (1200, 560), (1600, 600), (1980, 530)], 'c26a3c', 'a8583c', 3, 9), ([(-60, 720), (360, 690), (800, 730), (1300, 650), (1700, 700), (1980, 660)], 'b9632f', '8f4a34', 5, 8)): q = tepe(b, P, rgb(c1), h=5+s, kabH=16); tarla(b, q, P, s, rgb(c1), rgb(c2), n, 150, .85, .25)
def _a1_tepe(b): q = tepe(b, TP, rgb('a5572c'), h=16, kabH=30); tarla(b, q, TP, 11, rgb('c08a3a'), rgb('8a4a2c'), 8, 170, .9, .30)
# mızraklar: (x, ucun son yeri y, açı, boy, kalınlık, ne zaman 0-1, kat)
def _halka():
    r = _r(61, 4); A = [(x+r.uniform(-14, 14), 470+90*abs((x-930)/900)**1.3+r.uniform(-26, 26), -(x-930)/7000., 620, 6.5, .04+.5*r.random(), 0) for x in np.linspace(60, 1850, 34)]
    B = [(x+r.uniform(-12, 12), 640-40*abs((x-960)/900)+r.uniform(-24, 24), -(x-960)/2300., 900, 15, .34+.60*abs(1-abs((x-960)/960)), 2) for x in np.linspace(-20, 1940, 15)]; return A, B
def _mizraklar(b, t, kat, T0, T1):
    for i, (x, y, a, L, w, v, k) in enumerate(_halka()[0 if kat == 0 else 1]):
        t0 = lerp(T0, T1, v); u = yay(t, t0, t0+.42, 1.4)
        if u <= 0: continue
        d = (1-u)*(L*.75 if kat else 330); s_ = .008*math.sin(t*2.2+i); igne(b, x-math.sin(a)*d, y+d*math.cos(a), L, a+s_, w, flama=(rgb('5a2238'), rgb('23424e'), rgb('6e2a1e'))[i % 3] if i % 2 == 0 else None, t=t+i, h=30 if kat else 8, ip_=None)
def a1(b, t):
    T1 = kel('A01', 'esir'); b.save(); v = sm(t, .40, 3.9); g = sm(t, 3.2, z_('A02')+.6); kamera(b, lerp(lerp(945, 975, v), 930, g), lerp(lerp(402, 548, v), 520, g), math.exp(lerp(math.log(2.8), math.log(1.03), v))*(1+.15*g)); bas(b, 'a1arka', _a1_arka, 1.4); _mizraklar(b, t, 0, .1, T1+.3); bas(b, 'a1tepe', _a1_tepe)
    gz = .15+.75*sm(t, .56, .68)-1.75*sm(t, .98, 1.12)+1.7*sm(t, 1.75, 1.9)-1.5*sm(t, 2.9, 3.05)+1.5*sm(t, 4.4, 4.55)-1.0*sm(t, 5.4, 5.6)
    hu = math.sin(t*1.9); ur = sm(t, T1-.6, T1+.5); atli(b, 'bayezid', 905, 762, .92, 1, 0, 0, at_=dict(bas=.06+.10*ur+.05*hu, boyun=.05+.10*math.sin(t*1.3), kulak=.2+.6*ur+.5*sm(t, .5, .62)*(1-sm(t, .8, 1.3)), goz=1., kuyruk=.3*hu, yele=SIYAH), ifade=dict(bak=(gz, .1), kas=.3+.5*ur+.3*sm(t, .5, .65)*(1-sm(t, 2, 3)), cat=.35, goz=1.+.12*ur), bin=dict(pelerin=KOYUY, ruz=.6), t=t)
    for i, (x, y, a, t0, xk, yk_) in enumerate(((1146, 322, -.10, .50, 1082, 262), (764, 338, .11, .92, 764, 262), (1222, 356, -.14, 1.22, 1160, 280), (694, 372, .15, 1.42, 690, 282), (1004, 900, 0, T1-.12, 1004, 250), (616, 900, 0, T1-.02, 616, 300))):     # 'esir': mızraklar çevresinde parmaklık gibi dikilir
        u = yay(t, t0, t0+.34, 1.2); kf = yay(t, T1-.20+.05*i, T1+.20+.05*i, 1.1); x, y, a = lerp(x, xk, kf), lerp(y, yk_, kf), a*(1-kf); (igne(b, x-math.sin(a)*(1-u)*620, y+(1-u)*620, 900, a+.006*math.sin(t*2.6+i), 12, flama=None, t=t+i, h=26) if u > 0 else None)     # ilk mızraklar yüzün önünden geçer
    _mizraklar(b, t, 1, 1.5, T1+.75); b.restore(); L = dict(AKSAM); L['arka'] = (1330, 400, 1500, ((255, 215, 120), (250, 120, 46), (120, 28, 26)), (0, .42, 1), 1.15); L['nok'] = []; return L
# ---- A02: ülke dikişlerinden söküler, altında karanlık otağ
CEK = ((960, 490), (330, 190), (180, 640), (560, 1100), (1120, 1150), (1600, 300), (1560, 800), (1950, 480), (1840, 1080), (940, -200))       # kişi ve atı tek parçada kalır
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
    b = Bez(S); T = T_a2(); a2oda(b, t); d_ = kel('A02', 'Osmanlı')-.1; b.pusla((16, 6, 14), .90*(1-sm(t, d_+.25, d_+1.15))) if t < d_+1.2 else None; u = ln(t, T, T+1.); f = Bez(S, saydam=True)
    if t < kel('A02', 'Osmanlı')+1.6: L0 = a1(f, t); yirt(b, f.resim(), S, u, 4, CEK, rgb('f0d8a0'), _dus(t))
    else: L0 = AKSAM
    return b, harman(L0, oda_isik(t), sm(t, kel('A02', 'Osmanlı')-.1, kel('A02', 'Osmanlı')+.9)), None
def ilk(t, S): b = Bez(S); return b, a1(b, t), None
# ---- A03: otağ düşer, taht surun kapısında kalır
def T_a3(): return z_('A03')-.35
def _sur_arka(b):
    gok(b, 980, -520, rgb('d9805a'), rgb('f3c076'), 34, None, 15, tohum=8, ton=.06)
    for i, (x, y, s) in enumerate(((240, 330, 1.2), (1560, 300, 1.4), (980, 250, 1.))): bulut(b, x, y, s, rgb('f7cfa4'), .6, tohum=i+20, ic=rgb('fff4dc'), en=1.5, h=6)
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
ERG_YER = ((92, 1012, .92, 3, 1), (330, 1000, .74, 7, -1), (590, 996, .62, 5, 1), (1338, 996, .64, 9, 1), (1600, 1000, .78, 4, -1), (1834, 1012, .94, 6, 1))
def _erg_dip(b): [erguvan(b, x, y, s, 1., to, 0., yo) for x, y, s, to, yo in ERG_YER]                     # sur dibi; N03 ve O05 aynı yerlere bakar
def _yol_on(b): P = [(-80, 1000), (500, 985), (960, 978), (1400, 985), (2000, 1000)]; q = tepe(b, P, rgb('8f7a42'), h=52, kabH=22); tarla(b, q, P, 12, rgb('a08a4a'), rgb('7a7038'), 9, 120, .85, .25); b.parca(yol([(800, 972), (1120, 972), (1400, 1140), (520, 1140)], True), rgb('d9bd8c'), 'keten', 64, 20, 8, dokuH=.5); ot(b, np.linspace(20, 1900, 17)+24*np.sin(np.arange(17)*2.3), 1056, 1.3, rgb('6f7434'), 5)
TX, TY, TZ = 962, 1024, .667                                                              # tahtın sur dünyasındaki yeri: otağdakiyle ekranda üst üste
def T_a4(): return z_('A04')-1.15
def altin(b, a):
    """Kapıdan taşan ışık: bütün kareyi altın satene boğar."""
    if a <= 0: return
    b.kat(min(1, a)); b.parca(tum(), rgb('f3c766'), 'atlas', 60, 1, 0, aci=.5, ton=('r', 960, 560, 1100, rgb('fff0c0'))); b.restore(); b.isik(tum(), (255, 214, 130), .55*a)
def a3b(b, t):
    """Sur sabahı; kapının açıklığında boş taht."""
    T, T4 = T_a3(), T_a4(); v, w = sm(t, T, T+2.8), dus_(t, T4, T4+1.15); b.save(); kamera(b, 960, lerp(lerp(760, 590, v), 812, sm(t, T4, T4+1.0)), lerp(1.5, 1.0, v)*(1+4.8*w)); bas(b, 'surarka', _sur_arka, pay=130); bas(b, 'sur', _sur, pay=130)
    b.save(); b.kirp(KAPI(2)); b.parca(KAPI(4), rgb('f0c878'), 'bez', 20, 40, 0, kal=.5, ton=('r', 960, 760, 420, rgb('fff0c8'))); u = sm(t, kel('A03', "İstanbul'u")-.2, kel('A03', "İstanbul'u")+.9); b.isik(KAPI(4), (255, 206, 120), .30+.35*u); [b.isik(yaprak(960, 700, a+.12*math.sin(t*.6), 620, 40), (255, 200, 110), .16*u, 12) for a in np.linspace(.2, 6., 9)]; b.restore()
    bas(b, 'kapion', _kapi_on, pay=130); bas(b, 'ergdip', _erg_dip, pay=130); bas(b, 'yolon', _yol_on, pay=130); taht(b, TX, TY, TZ, h=70); b.restore(); altin(b, sm(t, T4+.55, T4+1.12))
def sur_isik(t): L = dict(SABAH); L['nok'] = [(960, 760, 200, 420, (.7, .46, .2))]; return L
def a3(t, S):
    T = T_a3(); b = Bez(S); a3b(b, t); u = ln(t, T, T+1.05); L = harman(harman(oda_isik(t), sur_isik(t), sm(t, T+.05, T+.95)), a4_isik(t), sm(t, T_a4()+.7, T_a4()+1.12))
    if u >= 1: return b, L, None
    f = Bez(S, saydam=True); a2oda(f, t, tahtli=False); mx, my, dh = dus_perde(S, u, tohum=1.); A = birles(b, f, mx, my, 34, dh); g = Bez(S, saydam=True); taht(g, 962, 936, lerp(1., 1., u), h=80); X, Y = izgara(S); k = 1-sm(u, .75, 1.)*0; v = sm(t, T, T+2.8); z = lerp(1.5, 1., v)/1.5; cy = lerp(760, 590, v); return birles(A, g, ((X-960)/z*S+960*S).astype(np.float32), ((Y-540-(TY-cy)*z*1.5+396*z)/z*S+540*S).astype(np.float32)), L, None
# ---- A04: dört kardeş, altın ışıktan çıkar
K4 = (('suleyman', 268, 1), ('isa', 730, 1), ('musa', 1190, -1), ('mehmed', 1652, -1))
def _a4_arka(b): otag_ici(b, rgb('8a2434'), rgb('27407c'), 5, 960)
def a4ic(b, t):
    b.save(); T = T_a4()+1.1; v = sm(t, T, T+6); k = kel('A04', 'Kaça'); q = sum(sm(t, T+.62+1.0*i, T+1.42+1.0*i) for i in range(3)); d_ = sm(t, k-.12, k+.72); zz = math.exp(lerp(math.log(1.92), 0, d_)); kamera(b, lerp(np.interp(q, range(4), [x+60*y for _, x, y in K4]), 960, d_), lerp(430, 540, d_), zz); b.save(); b.tasi(960, 540); b.olc(1.25); b.tasi(-960, -470); bas(b, 'a4arka', _a4_arka, 1.3); b.restore()
    k = kel('A04', 'Kaça'); n1 = kel('A04', 'Yıkılan')
    for i, (ad, x, y) in enumerate(K4):
        g = sm(t, T+.05+.12*i, T+.75+.12*i); a = sm(t, k-.15+.07*i, k+.25+.07*i); gz = lerp(0, .95, a)*(1 if i in (0, 1) else 1); ka = .12+.3*a; kp = 1-.95*max(0, 1-abs(t-(T+1.5+.9*i))/.09)-.95*max(0, 1-abs(t-(k-.25+.05*i))/.08); go = dict(KIM[ad]['y']).get('goz', 1.); yarim(b, ad, x, lerp(700, 470, 1-(1-g)**2)+4*math.sin(t*1.3+i), .98, y, .02*math.sin(t*.9+i*2)+(.05 if i in (0, 3) else -.03)*a, uz=760, bak=(gz, .1*a), goz=max(.05, go*kp+.08*a), kas=ka, cat=(.55 if ad == 'musa' else -.35 if ad == 'isa' else 0)+.35*a, gul=(.7*(1-a) if ad == 'suleyman' else 0), don=.5*a)
    b.restore()
def a4_isik(t): T = T_a4()+1.1; u = sm(t, T, T+1.4); return harman(isik_((-.1, -.6, .4), (.7, .5, .3), (.30, .22, .18), (.1, .06, .03), [], (960, 420, 1300, ((255, 230, 160), (255, 160, 70), (120, 30, 20)), (0, .4, 1), 2.2), 1.05, parla=.7), isik_((-.42, -.74, .56), (1.12, .90, .66), (.27, .22, .25), (.12, .07, .04), [], (960, 260, 1400, ((255, 170, 90), (190, 60, 40), (60, 12, 20)), (0, .45, 1), .8), 1.05), u)
# ---- A05: resim bir sayfanın parçasıymış; iğne satırı bitirir, yanına ad işlenir
PN = (132, 132, 892, 559.5); PZ = 1920/760.
def T_a5(): return z_('A05')-.75
def T_ad(): return Z['A05'][1]+.25
def satir(x0, x1, y, tohum, s=1.):
    """Okunmaz el yazısı: sağdan sola akan iplik; kelime kelime."""
    r = _r(81, tohum); O = []; x = x1
    while x > x0+60:
        w = r.uniform(58, 150)*s; w = min(w, x-x0); n = max(4, int(w/13)); P = [(x-w*i/(n-1), y+s*(9*math.sin(i*2.1+r.random()*2)-(26 if r.random() > .80 else 0)+(12 if r.random() > .86 else 0))) for i in range(n)]; O.append(P); x -= w+r.uniform(24, 40)*s
    return O
_SY = [satir(150, 875, 618+48*i, i) for i in range(5)]                                      # altyazının üstünde biter
YAMA = 3                                                                                  # son satırda örtülen kelime
def _sayfa(b):
    b.parca(tum(), rgb('eadcb8'), 'keten', 0, 1, 0, kal=.8, dokuH=.55); r = _r(82)
    for k, c, m in ((26, KIZIL, 'kadife'), (62, HARDAL, 'kadife')): p = skia.Path(); p.addPath(dik(k, k, W-k, H-k, 16)); p.addPath(dik(k+22, k+22, W-k-22, H-k-22, 10)); p.setFillType(skia.PathFillType.kEvenOdd); b.parca(p, c, m, 6, 10, 7)
    b.kordon(dik(25, 25, W-25, H-25, 16), ALTIN, 6); b.kordon(dik(90, 90, W-90, H-90, 8), ALTIN, 6)
    for x, y, a in ((58, 58, 0), (W-58, 58, 1), (W-58, H-58, 2), (58, H-58, 3)): b.parca(daire(x, y, 40), KIZIL, 'kadife', 14, 20, 10); gunes_(b, x, y, 32, ALTIN, LACI, 12, 22)
    for i, S_ in enumerate(_SY[:-1]):
        for P in S_: b.ip(egri(P, False), LACI, 6, 1., 3., .45); [b.ip(daire(P[j][0], P[j][1]-20, 1.6), LACI, 4, 1., 2.6, .4) for j in range(2, len(P)-1, 5)]
def yama_ciz(b, x, y, w, h, u, col=rgb('f3e7cd'), a=-.04, tohum=1, h0=16, ip_=rgb('8c2230')):
    """Küçük yama: konar, sonra çevresi eğik dikişle tutturulur (u 0→1)."""
    if u <= 0: return
    k = sm(u, 0, .22); b.save(); b.tasi(x, y-34*(1-k)); b.don(a+.25*(1-k)); r = _r(83, tohum); P = [(-w/2+r.uniform(-4, 4), -h/2+r.uniform(-3, 3), 's'), (0, -h/2+r.uniform(-4, 3)), (w/2+r.uniform(-4, 4), -h/2+r.uniform(-3, 3), 's'), (w/2+2, 0), (w/2+r.uniform(-4, 4), h/2+r.uniform(-3, 3), 's'), (0, h/2+r.uniform(-3, 4)), (-w/2+r.uniform(-4, 4), h/2+r.uniform(-3, 3), 's'), (-w/2-2, 0)]
    p = egri(P); b.kat(min(1, k*3)); b.parca(p, col, 'keten', h0+26*(1-k), 12, 7, dokuH=.7); m = skia.PathMeasure(p, False); L = m.getLength(); n = int(L/17); T = skia.Path(); v = sm(u, .2, 1.)*n
    for i in range(int(v)): q = m.getPosTan(L*i/n); X, Y, tx, ty = q[0].x(), q[0].y(), q[1].x(), q[1].y(); T.moveTo(X-ty*-8+tx*4, Y+tx*-8+ty*4); T.lineTo(X-ty*8-tx*4, Y+tx*8-ty*4)
    b.ip(T, ip_, 4.2, 1., 3.4, .5); b.restore(); b.restore()
ALTC = [(1040, 832), (1170, 812), (1370, 824), (1570, 812), (1700, 832)]
def a5(b, t, cizgi=True):
    T = T_a5(); v = sm(t, T, T+1.9); z = PZ**(1-v); cx, cy = (PN[0]+PN[2])/2, (PN[1]+PN[3])/2; ta = T_ad(); q = sm(t, ta-.3, ta+1.6); b.save(); kamera(b, lerp(cx, 960, v), lerp(cy, 540, v), z*(1+.03*q)); bas(b, 'sayfa', _sayfa, 1.35)
    p = dik(*PN, 4); b.save(); b.kirp(p); b.tasi(PN[0], PN[1]); b.olc(1/PZ); a4ic(b, t); b.restore(); w_ = min(1, v*3)
    if w_ > 0: b.kordon(dik(PN[0]-3, PN[1]-3, PN[2]+3, PN[3]+3, 5), ALTIN, 10*w_, h=4); b.dikis(dik(PN[0]-16, PN[1]-16, PN[2]+16, PN[3]+16, 6), KIZIL, 12, 9, 3.2, w_)
    # son satır: iğne diker
    S_ = _SY[-1]; t0, t1 = T+1.2, kel('A05', 'Tuhafına')+.1; N_ = sum(len(P) for P in S_); u = ln(t, t0, t1)*N_; uc = None
    for i, P in enumerate(S_):
        if u <= 1: break
        n = min(len(P), u); u -= len(P); Q = ornek(P, 60)[:max(2, int(60*n/len(P)))]; b.ip(yol(Q), LACI, 6, 1., 3., .45); uc = Q[-1] if n < len(P) or i == len(S_)-1 else uc
    ty = kel('A05', 'Tuhafına')+.15; Y = np.array(S_[YAMA]); ym = Y.mean(0); yu = ln(t, ty+.25, kel('A05', 'sor')+.35); yama_ciz(b, ym[0], ym[1]-2, np.ptp(Y[:, 0])+26, 54, yu, tohum=3)
    # ad
    au = ln(t, ta, ta+2.3); yazi(b, 'ANKARA', 1370, 520, 196, KIZIL, min(1, au*1.9), 'atlas', 14, 4, kont=ALTIN); yazi(b, 'SAVAŞI', 1370, 728, 196, KIZIL, max(0, au*1.9-.85), 'atlas', 14, 6, kont=ALTIN)
    if au > .55 and cizgi: k = sm(au, .55, 1); Q = ornek(ALTC, 80); b.kordon(yol(Q[int(39*(1-k)):int(41+39*k)]), ALTIN, 7); gunes_(b, 1370, 824, 26*k+.1, ALTIN, KIZIL, 12, 20)
    # iğne: harften harfe ışınlanmaz, kayar; sağ üstten gelir, sağ üste gider
    if t0-.45 < t < ta+2.6:
        def yer(t):
            v = max(1.01, ln(t, t0, t1)*N_); p = S_[0][0]
            for i, P in enumerate(S_):
                if v <= 1: break
                n = min(len(P), v); v -= len(P); p = ornek(P, 60)[:max(2, int(60*n/len(P)))][-1]
            if t < t1: return p[0], p[1]
            if t < ta: r_ = ln(t, ty+.35, kel('A05', 'sor')+.35)*6.283; s0 = sm(t, t1, ty+.35); s1 = sm(t, ta-.55, ta); X, Y_ = ym[0]+66*math.cos(r_-1.57), ym[1]+30*math.sin(r_-1.57); X, Y_ = lerp(S_[-1][-1][0], X, s0), lerp(S_[-1][-1][1], Y_, s0); return lerp(X, 1110, s1), lerp(Y_, 430, s1)-120*math.sin(math.pi*s1)
            k = ln(t, ta, ta+2.3)*1.9; k2 = k if k < .98 else k-.98; c_ = sm(t, ta+2.3, ta+2.6); return 1080+590*min(1, k2*1.02)+500*c_, (440 if k < .98 else 668)+44*math.sin(t*19)-300*c_
        X, Y_ = np.mean([yer(t+q) for q in np.linspace(-.09, .09, 13)], 0); g0 = 1-sm(t, t0-.45, t0+.02); X += 1300*g0; Y_ -= 800*g0; a = .9+.10*math.sin(t*16) if t < ta else .75+.12*math.sin(t*19)
        G = np.array([X, Y_]); e = np.array([math.sin(a), -math.cos(a)]); U = G+e*-0; b.save(); q_ = _p(Color=renk((40, 20, 20), .30), MaskFilter=bul(7)); b.C.drawPath(yol([(X-26, Y_+30), (X+math.sin(a)*330-40, Y_-math.cos(a)*330+64)]), kalemle(q_, 12)); igne(b, X, Y_, 330, a+math.pi, 11, (236, 230, 214), h=26, ip_=None); g = np.array([X+math.sin(a)*318, Y_-math.cos(a)*318]); r = 14*math.sin(t*5); b.ip(egri([tuple(g), (g[0]+60, g[1]+60+r), (g[0]+20+r, g[1]+190), (g[0]+130, g[1]+330-r), (g[0]+90, g[1]+900)], False), kar(kar(LACI, rgb('8c2230'), sm(t, t1, t1+.4)), KIZIL, sm(t, ta-.5, ta-.1)), 5, 1., 3., .5); b.restore()
    b.restore()
def a5_isik(t): T = T_a5(); return harman(a4_isik(t), isik_((-.55, -.66, .52), (1.18, 1.06, .88), (.34, .34, .38), (.10, .08, .06), [], (560, 300, 1700, ((255, 236, 196), (244, 214, 160), (190, 150, 110)), (0, .5, 1), .35), 1.0, ruz=.35), sm(t, T+.2, T+1.8))
def a4s(t, S):
    b = Bez(S); T = T_a4()+1.12; a4ic(b, t); altin(b, 1-sm(t, T, T+.75)); return b, a4_isik(t), None
def a5s(t, S): b = Bez(S); a5(b, t); return b, a5_isik(t), None
def ilk(t, S): b = Bez(S); return b, a1(b, t), None
def T0(): return 0.
def sahne(t, S):
    if t < T_a2(): return ilk(t, S)
    if t < T_a3(): return a2(t, S)
    if t < T_a4()+1.12: return a3(t, S)
    if t < T_a5(): return a4s(t, S)
    return a5s(t, S)
__all__ = [n for n in globals() if not n.startswith('__')]
