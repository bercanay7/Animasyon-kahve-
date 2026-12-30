"""C: Bayezid'e Yıldırım derlerdi; vezirler, nedim ve davul."""
from mekan import *; import s_a
z_ = lambda i: Z[i][0]
# ---- C01: adın altındaki sırma yıldırıma döner
YIL = [(1010, -40), (930, 110), (1030, 150), (900, 300), (1000, 345), (800, 560)]
def T_c1(): return z_('C01')-1.5
def t_cak(): return kel('C01', 'Yıldırım')-.05
def t_yak(): return kel('C01', 'Çabuk')-.45
def _c1_arka(b):
    gok(b, 1100, -480, rgb('27335f'), rgb('4a5c92'), 34, None, 18, tohum=3, ton=.10, kal=.6)
    for i, (x, y, s, c) in enumerate(((300, 250, 1.7, '3a4576'), (1500, 230, 1.9, '465289'), (900, 150, 1.6, '2f3a68'), (1800, 380, 1.2, '55629a'), (60, 420, 1.1, '55629a'))): bulut(b, x, y, s, rgb(c), .94, 'kadife', tohum=i+40, ic=rgb('9aa6d0'), en=1.3, h=10+3*i)
    for P, c1, c2, s in (([(-60, 660), (420, 610), (900, 680), (1400, 600), (1980, 650)], '3d4a6e', '33506a', 3), ([(-60, 780), (500, 740), (1000, 790), (1500, 720), (1980, 770)], '2f3c5e', '2a4a56', 5)): q = tepe(b, P, rgb(c1), h=16+s, kabH=20); tarla(b, q, P, s+20, rgb(c1), rgb(c2), 8, 150, .85, .3)
def _c1_on(b): P = [(-80, 940), (400, 890), (900, 860), (1400, 900), (2000, 960)]; q = tepe(b, P, rgb('24304e'), h=30, kabH=30); tarla(b, q, P, 31, rgb('324466'), rgb('28503f'), 7, 150, .9, .3); ot(b, np.linspace(20, 1900, 20)+30*np.sin(np.arange(20)*1.9), lambda x: float(np.interp(x, [p[0] for p in P], [p[1] for p in P]))+30, 1.4, rgb('4d6a5c'), 6)
def yagmur_ip(b, t, a=1., n=110, tohum=5):
    r = _r(91, tohum); p = skia.Path()
    for i in range(n): x, v, L = r.uniform(-200, W+300), r.uniform(1500, 2100), r.uniform(60, 130); y = (r.uniform(0, H+300)+v*t) % (H+300)-150; x = x-(y*.22); p.moveTo(x, y); p.lineTo(x-L*.22, y+L)
    b.ip(p, rgb('b9c6ea'), 3, .75*a, 2.2, .8)
def simsek(b, u, a, w=13, sil=0.):
    """Sırma çatal: u boyunca iner, a parlaklık."""
    if u <= 0: return
    Q = np.array(ornek([(*p, 's') for p in YIL], 90)); n = max(2, int(90*u))
    if sil >= 1: return
    b.kat((1-sil)**2) if sil > 0 else b.save(); b.kordon(yol(Q[:n]), rgb('ffd766'), w*(1-.3*sil), h=6)      # bütün hâlinde söner: ucundan silinince atın başında çubuk gibi kalıyordu
    if u > .7 and sil < .9: [b.kordon(yol(ornek([(*q, 's') for q in P], 30)[:int(30*ln(u, .7, 1))+2]), rgb('ffd766'), w*.55*(1-.3*sil), h=5) for P in ([(900, 300), (820, 380), (850, 400), (740, 500)], [(1030, 150), (1130, 230), (1100, 250), (1210, 340)])]
    b.restore()
    if a > 0: b.isik(serit(Q[:n], 16), (255, 236, 170), a, 3); b.isik(serit(Q[:n], 90), (190, 200, 255), .45*a, 40)
def cak(t): d = t-t_cak(); return 0 if d < 0 else math.exp(-d*3.2)*(1 if d < .10 or d > .17 else .35)
def YIL_IN(t): return 1-sm(t, T_c1()+1.40, T_c1()+2.05)                                  # 1: kamera gökte, 0: atın karşısında
def c1g_kam(t):
    y2 = t_yak(); v = sm(t, T_c1(), y2); w = dus_(t, y2-.55, y2); e = YIL_IN(t); return lerp(lerp(980, 940, v)-20*w, 960, e), lerp(lerp(560, 540, v)-190*w, -14, e), lerp(lerp(1.0, 1.08, v)*(1+1.2*w), 1.4, e)
def c1g(b, t):
    """Şahlanan at, arkasında yıldırım."""
    T = t_cak(); b.save(); kamera(b, *c1g_kam(t)); bas(b, 'c1arka', _c1_arka, pay=430); simsek(b, ln(t, T-.10, T+.08), cak(t)*(1-sm(t, T+.22, T+.5)), sil=ln(t, T+.22, T+.50)); bas(b, 'c1on', _c1_on, pay=430)
    sh = yay(t, T+.02, T+.62, .9)*.46-.30*sm(t, T+1.2, T+1.9)+.02*math.sin(t*7); atli(b, 'bayezid', 1010, 905, 1.02, -1, 1.1+2.2*sm(t, T, T+.7), .9*sm(t, T, T+.5), sah=sh, at_=dict(col=YAGIZ, bas=-.15-.2*sh, boyun=-.08, kulak=.9, goz=1.12, agiz=.9*sm(t, T+.05, T+.3), kuyruk=.8*sh, ortu=rgb('7a1f2a')), ifade=dict(cat=.8, kas=-.1, bak=(.5, .1), goz=1.1), bin=dict(pelerin=rgb('8c1c28'), ruz=1.2, egil=.14*sh), t=t)
    yagmur_ip(b, t); b.restore(); f = cak(t)
    if f > .02: b.isik(tum(), (150, 170, 240), .42*f)
def firtina_isik(t): L = dict(FIRTINA); f = cak(t); L['kr'] = tuple(v*(1+1.6*f) for v in L['kr']); L['ruz'] = 1.0; return L
# ---- C01 yakın: öfke ve yumuşama. C02-C03: otağ, vezirler, nedim
def t_yum(): return kel('C01', 'yumuşardı')-.55
def T_c2(): return z_('C02')-.75
def ofke(t):
    """0 sakin, 1 köpürmüş."""
    a = sm(t, t_yak(), t_yak()+.45)*(1-sm(t, t_yum(), t_yum()+.7)); c = sm(t, kel('C02', 'bir sürü'), kel('C02', 'bir sürü')+.5)*(1-.45*sm(t, kel('C03', 'Bunlar'), kel('C03', 'Bunlar')+.7)-.55*sm(t, t_guler()-.2, t_guler()+.3)); return max(a, c)
def t_guler(): return kel('C03', 'Bayezid')-.10
def gul_(t): return max(sm(t, t_yum()+.2, t_yum()+.9)*(1-sm(t, kel('C02', 'bir sürü')-.2, kel('C02', 'bir sürü')+.3)), sm(t, t_guler(), t_guler()+.35))
def konus(t, a, b_, hiz=17.): return 0 if t < a or t > b_ else .16+.40*abs(math.sin(t*hiz)*math.sin(t*hiz*.37+1))
VZ = ((930, 470, .66, dict(sakal=rgb('d8d2c6'), sakalt='uzun', sboy=.55, yas=1., ten=rgb('d9a782'), en=.92, burun=1.3, tohum=11), rgb('6d6a4c')), (1160, 500, .62, dict(sakal=rgb('4a3a30'), sakalt='kisa', sboy=1.2, ten=rgb('c08a62'), en=1.18, burun=1.0, tohum=12), rgb('4d5a72')), (1385, 460, .68, dict(sakal=rgb('8b8580'), sakalt='catal', sboy=.8, yas=.7, ten=rgb('e2b490'), en=.98, burun=1.5, tohum=13), rgb('74505a')), (1612, 505, .61, dict(sakal=rgb('6a4a2e'), sakalt='sivri', sboy=.6, ten=rgb('b97f58'), en=1.06, burun=.8, tohum=14), rgb('5c6f5e')), (1822, 470, .66, dict(sakal=rgb('bdb6aa'), sakalt='top', sboy=.9, yas=.9, ten=rgb('d8a27a'), en=1.1, burun=1.2, tohum=15), rgb('6a5a7a')))
def vezir(b, i, t, kay, dy=0., bak=(-.9, .1)):
    """kay: kavuk gözlerin üstüne ne kadar indi (0-1)."""
    x, y, s, yk, kaf = VZ[i]; tt = 2.2*math.sin(t*31+i*2)*kay; b.save(); b.tasi(x+tt, y+dy); b.olc(-1, 1); bust(b, 0, 0, s, 1, kaf, None, None, cap=kar(kaf, FIL, .5), uz=1000, tohum=i, mat='kadife'); yuz(b, 0, 0, s, a=.03*math.sin(t*2+i), goz=1.15, bak=bak, kas=.6, agiz=0, **yk); sarik(b, -5*s, (-78+86*kay)*s, 156*s, 158*s, col=rgb('efe4cc'), tepe=kar(kaf, KIZIL, .4), tepeh=30, n=6, tohum=20+i, a=.05*math.sin(i*2.)+.10*kay*math.sin(i*3+1)); b.restore()
def davul(b, x, y, r, a=0., vur=0., col=rgb('9a2f2a')):
    """Önden davul; vur: deri titreşimi."""
    b.save(); b.tasi(x, y); b.don(a); g = egri([(-r*.98, -r*.2), (-r*.8, -r*.9), (0, -r*1.12), (r*.8, -r*.9), (r*.98, -r*.2), (r*1.02, r*.3), (r*.8, r*.98), (0, r*1.2), (-r*.8, r*.98), (-r*1.02, r*.3)]); b.parca(g, col, 'kadife', 40, r*.4, r*.18); b.kordon(g, ALTIN, r*.07)
    Zg = skia.Path(); n = 18; [(Zg.moveTo(r*1.02*math.cos(q), r*1.10*math.sin(q)), Zg.lineTo(r*.84*math.cos(q+math.pi/n), r*.84*math.sin(q+math.pi/n)), Zg.lineTo(r*1.02*math.cos(q+2*math.pi/n), r*1.10*math.sin(q+2*math.pi/n))) for q in np.arange(n)*2*math.pi/n]; b.ip(Zg, KEMIK, r*.05, 1., 3.); d = daire(0, 0, r*.86); b.parca(d, rgb('efe6cc'), 'keten', 50, r*.5, r*.10, ton=('r', 0, 0, r, rgb('f8ecd0'))); b.kordon(d, KIREM, r*.08, met=0)
    for i in (2,): k = r*(.27+.2*i); b.dikis(daire(0, 0, k*(1+.05*vur*math.sin(i*2))), rgb('c89a62'), 9, 9, 2.6, .8)
    if vur > .02: b.kabart(daire(0, 0, r*.72), -9*vur, r*.34, d)
    b.restore()
def tokmak(b, x0, y0, x1, y1, w=11): Q = ornek([(x0, y0), ((x0+x1)/2, (y0+y1)/2-6), (x1, y1)], 12); b.parca(serit(Q, np.linspace(w, w*1.3, 12)), rgb('8a5a30'), 'iplik', 70, 6, 5, aci=math.atan2(y1-y0, x1-x0)); b.parca(daire(x1, y1, w*1.9), rgb('d9c49a'), 'kece', 74, 12, 12)
KUL = rgb('d39a34')
def vurus(t): return [T_hs()+.42, kel('C02', 'Nedimini')+.75, z_('C03')-.18, kel('C03', 'Timur')-.12, kel('C03', 'ben')-.02, kel('C03', 'davulu')+.05]
def nedim(b, x, y, s, t, agiz=0., yon=1, **k):
    """Belden yukarı, boynunda davul, elinde tokmak."""
    V = [v for v in vurus(t)]; e = min([abs(t-v) for v in V]); on = max([math.exp(-(t-v)*7) if t >= v else 0 for v in V]); kol_ = min([ln(v-t, 0, .22) if v >= t else (1-math.exp(-(t-v)*5)) for v in V]); K = KIM['nedim']; b.save(); b.tasi(x, y-9*on); b.olc(yon, 1); bust(b, 0, 0, s, 1, K['kaf'], None, None, cap=SAFRAN, kusak=KIREM, uz=700, tohum=6, omuz=.86); [b.ip(egri([(z*52*s, 60*s), (z*96*s, 150*s), (z*62*s, 250*s), (30*s, 320*s)], False), rgb('6a3d20'), 17*s, 1., 5.) for z in (-1, 1)]; yuz(b, 0, 0, s, a=.05*math.sin(t*3.1), agiz=agiz, gul=1., bak=k.get('bak', (-.6, -.3)), kas=k.get('kas', 1.2), cat=k.get('cat', -.9), **{q: v for q, v in K['y'].items()}); kulah(b, -4*s, -64*s, KUL, kurk=rgb('4a3222'), uc=.92*s, en=92*s, a=-.06+.10*math.sin(t*3.1+1)+.12*on)
    davul(b, 10*s, 400*s, 158*s, 0, on)
    h = lerp(0, 1, kol_); X, Y = lerp(60, 215, h)*s, lerp(370, 190, h)*s; kol(b, [(168*s, 190*s), (252*s, 300*s), (X+95*s, Y+70*s)], 84*s, 54*s, K['kaf'], h=64, ten=K['y']['ten'], manset=SAFRAN, els=2.0*s, a=-2.4); tokmak(b, X+110*s, Y+84*s, X-10*s, Y-6*s, 13*s); kol(b, [(-168*s, 190*s), (-240*s, 330*s), (-138*s, 440*s)], 84*s, 54*s, K['kaf'], h=64, ten=K['y']['ten'], manset=SAFRAN, els=2.0*s, a=.3); b.restore()
def tomar(b, u, t):
    """Uzayıp giden ad listesi: kumaş şerit yuvarlanarak açılır."""
    if u <= 0: return
    P = [(668, 668), (676, 760), (780, 812), (1000, 772), (1330, 806), (1700, 768), (2060, 806)]; Q = ornek(P, 120); n = max(4, int(120*u)); Q = Q[:n]+[0, 1]*np.sin(np.arange(n)*.25-t*4)[:, None]*4; p = serit(Q, 116); b.parca(p, rgb('f0e2bd'), 'keten', 90, 18, 9, dokuH=.6); b.kordon(yol(serit_kenar(Q, 58)), KIZIL, 5, met=0); b.kordon(yol(serit_kenar(Q, -58)), KIZIL, 5, met=0); r = _r(93)
    T = skia.Path(); d = np.gradient(Q, axis=0); d /= np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-6)[:, None]; N_ = np.stack([-d[:, 1], d[:, 0]], 1)
    for i in range(3, n-3, 3):
        for k in (-34, -12, 11, 33): q = Q[i]+N_[i]*k; L = r.uniform(12, 32); T.moveTo(*q); T.quadTo(*(q+d[i]*L*.5+N_[i]*r.uniform(-7, 7)), *(q+d[i]*L))
    b.ip(T, LACI, 4.2, 1., 2.6, .4)
    if u < 1: e = Q[-1]; b.parca(daire(e[0]+20, e[1]-14, 44), rgb('e6d4a8'), 'keten', 104, 30, 22); a = 9*u; b.ip(yol([(e[0]+20+k*math.cos(a+k*.22), e[1]-14+k*math.sin(a+k*.22)) for k in range(4, 40, 2)]), rgb('a88c58'), 4, 1., 3.)
def serit_kenar(Q, w): d = np.gradient(Q, axis=0); d /= np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-6)[:, None]; return Q+np.stack([-d[:, 1], d[:, 0]], 1)*w
def _c2_oda(b): otag_ici(b, rgb('97283a'), rgb('24407e'), 5, 900, bos=(0, 1))     # başın iki yanında kulak gibi duran şemseler yok
def c2_kam(t):
    T, T2 = t_yak(), T_c2(); v = sm(t, T2, T2+1.4); k1, k2 = sm(t, kel('C02', 'korkudan')-.7, kel('C02', 'korkudan')+.5), sm(t, kel('C02', 'Nedimini')-.5, kel('C02', 'Nedimini')+.6); k3 = sm(t, z_('C03')+.2, T_b()+.4); k4 = 1.*(t > T_b()); K = [lerp(760, 960, v), lerp(470, 540, v), lerp(1.55, 1.0, v)*(1+.05*sm(t, T, T2)*(1-v))]
    for a_, p in ((k1, (1290, 500, 1.42)), (k2, (800, 545, 1.30)), (k3, (880, 560, 1.44)), (k4, (760, 545, 1.24))): K = [lerp(q, r, a_) for q, r in zip(K, p)]
    return K
def c2(b, t, kam=None):
    """Yakın Bayezid; otağ yukarıdan iner, vezirler aşağıdan kalkar."""
    T, T2 = t_yak(), T_c2(); o = ofke(t); g = gul_(t); ti = (2.4*math.sin(t*43)+1.8*math.sin(t*29))*o; v = sm(t, T2, T2+1.4); kah = sm(t, t_guler(), t_guler()+.2)
    b.save(); kamera(b, *(kam or c2_kam(t)))
    if v < 1: bas(b, 'c1arka', _c1_arka, pay=430); yagmur_ip(b, t, 1-sm(t, t_yum(), t_yum()+.6))
    i_ = yay(t, T2, T2+1.0, .7)
    if i_ > 0: bas(b, 'c2oda', _c2_oda, y=-1240*(1-i_), pay=60)
    for i in (1, 3, 0, 2, 4):
        kk = kel('C02', 'korkudan')-.1+.16*i; ky = yay(t, kk, kk+.30, 2.)*lerp(.96, .40, sm(t, kel('C02', 'Nedimini')-.1+.07*i, kel('C02', 'Nedimini')+.35+.07*i))*(1-sm(t, t_guler()+.35+.09*i, t_guler()+.65+.09*i)); y0 = yay(t, T2+.45+.07*i, T2+1.1+.07*i, 1.); ek = 60*sm(t, kel('C03', 'Bunlar'), kel('C03', 'Bunlar')+.4)*(1-sm(t, t_guler()+.2, t_guler()+.6)); vezir(b, i, t, ky, 760*(1-y0)+ek, bak=(-.9, .1) if t < T2+3 else (-.7, .5))
    X, Y_ = lerp(840, 390, v)+ti, lerp(500, 500, v); s = lerp(1.18, 1.22, v); agz = max(.50*kah*(1-sm(t, t_guler()+1.3, t_guler()+1.7))*(.7+.3*abs(math.sin(t*11))), 0); kiz = kar(KIM['bayezid']['y']['ten'], rgb('c8483a'), .42*o)
    if v < .5: X, Y_ = X, Y_
    sy = 7*abs(math.sin(t*11))*kah*(1-sm(t, t_guler()+1.5, t_guler()+2.)); yarim(b, 'bayezid', X, Y_-sy, s, 1, -.05*g+.05*o+.02*math.sin(t*1.1), uz=560, ten=kiz, goz=lerp(1., 1.18, o)-.42*g, cat=1.15*o, kas=-.25*o+.35*g, gul=.95*g-.5*o, agiz=agz, bak=(lerp(.75, .8, v), .1+.1*o))
    tu = sm(t, kel('C02', 'bir sürü')-.35, kel('C02', 'öldürtecekti')+.5); ta_ = sm(t, kel('C02', 'bir sürü')-.75, kel('C02', 'bir sürü')-.30); td = ln(t, kel('C02', 'korkudan')-.75, kel('C02', 'korkudan')+.05)
    if ta_ > 0 and td < 1:                                                                # fermanı kendi eli tutar; sonra bırakır, düşer
        b.save(); b.tasi(0, 520*td*td); tomar(b, tu, t); b.restore(); ia = ta_*(1-sm(t, kel('C02', 'korkudan')-.55, kel('C02', 'korkudan')-.05)); yk_ = 470*(1-ia); kol(b, [(566+ti, 1060+yk_), (636+ti, 900+yk_), (672+ti*.6, 746+yk_)], 132, 84, KIM['bayezid']['kaf'], h=96, ten=kiz, els=2.5, a=-1.45)
    if t > kel('C02', 'Nedimini')-.4:
        T3 = kel('C02', 'Nedimini')-.1; u = yay(t, T3, T3+.55, 1.5); a_, b_ = z_('C03'), kel('C03', 'dedi'); ag = max(konus(t, a_, b_-.1), konus(t, kel('C03', 'Bunlar'), t_guler()-.35)); nedim(b, lerp(1560, 1010, u), lerp(760, 560, u), .80, t, ag, -1, bak=(.8, -.35))
    b.restore()
def c2_isik(t): o = ofke(t); T2 = T_c2(); F = dict(FIRTINA); F['kr'] = tuple(v*(1+.8*cak(t)) for v in F['kr']); S_ = isik_((.40, -.70, .55), (1.2, 1.0, .74), (.30, .28, .34), (.14, .09, .05), [], (1100, 260, 1500, ((255, 220, 150), (240, 150, 90), (90, 70, 110)), (0, .4, 1), .7), 1.05); O = dict(OTAG); K = dict(OTAG, kr=(1.05, .42, .30), ort=(.26, .12, .14)); a = harman(F, S_, sm(t, t_yum(), t_yum()+.8)); O = harman(isik_((-.38, -.74, .56), (1.12, .88, .62), (.27, .21, .23), (.12, .06, .04), [], (960, 160, 1500, ((255, 170, 95), (190, 56, 40), (60, 10, 20)), (0, .45, 1), .8), 1.05), K, .75*o); return harman(a, O, sm(t, T2+.1, T2+1.))
# ---- nedimin hayali: iki kişi, ufuk boyu ordu
def T_h(): return kel('C03', 'Sen')-.45
def T_hs(): return t_guler()-.55
def _h_arka(b):
    gok(b, 760, -500, rgb('6fb0b4'), rgb('cfe0c0'), 34, None, 16, tohum=6, ton=.07)
    for i, (x, y, s) in enumerate(((820, 190, .9), (1500, 250, 1.1), (1180, 110, .6))): bulut(b, x, y, s, rgb('f4f2e2'), .85, tohum=i+60, ic=rgb('a8ccc8'), en=1.3, h=6)
    r = _r(94); mizrak(b, np.linspace(-20, 1940, 150)+r.uniform(-5, 5, 150), 640, 452, rgb('4a3440'), 4.6, rgb('f0ead8'), 3, .05, (rgb('3b4a78'), rgb('7a3a5a'), rgb('4f7a6a'))); mizrak(b, np.linspace(-20, 1940, 110)+r.uniform(-7, 7, 110), 670, 516, rgb('38283a'), 5.6, rgb('f6f0de'), 5, .05, (rgb('2f3c68'), rgb('6a3050'), rgb('3f6a5a')))
    p = skia.Path(); [p.addCircle(x, 628+r.uniform(-6, 8), r.uniform(15, 20)) for x in np.linspace(-10, 1930, 78)]; p.setFillType(skia.PathFillType.kWinding); b.parca(p, rgb('5a4a60'), 'kece', 14, 14, 9); p = skia.Path(); [p.addCircle(x, 652+r.uniform(-6, 8), r.uniform(18, 24)) for x in np.linspace(-20, 1940, 62)]; p.setFillType(skia.PathFillType.kWinding); b.parca(p, rgb('43364c'), 'kece', 18, 16, 10)
    P = [(-80, 690), (480, 668), (960, 676), (1440, 662), (2000, 690)]; q = tepe(b, P, rgb('b9a552'), h=26, kabH=26); tarla(b, q, P, 41, rgb('c9b45c'), rgb('8aa050'), 9, 170, .9, .22); yolcuk(b, [(1960, 700), (1500, 760), (900, 860), (300, 1000), (100, 1120)], (30, 260), rgb('e2cf98'), 34)
def _sancak(b, p, t, s=1.):
    x, y = p; b.save(); b.tasi(x, y); b.don(.05*math.sin(t*2)); b.parca(serit(ornek([(0, 60), (0, -120), (0, -330)], 12), 11), rgb('7a4a26'), 'iplik', 50, 5, 5, aci=1.57); b.parca(daire(0, -340, 13), ALTIN, 'sirma', 54, 9, 9); w = [10*math.sin(t*4+i*1.2) for i in range(5)]; f = egri([(4, -320, 's'), (-90, -314+w[0]), (-190, -324+w[1]), (-270, -306+w[2], 's'), (-214, -250+w[3]), (-266, -196+w[2], 's'), (-180, -206+w[1]), (-90, -194+w[0]), (4, -204, 's')]); b.parca(f, KIZIL, 'atlas', 56, 18, 11); [b.kivrim([(-60-66*i, -316), (-66-66*i, -260+w[i]), (-60-66*i, -200)], 20, 9, f) for i in range(3)]; b.kordon(f, ALTIN, 6); [(b.parca(daire(-102+dx, -257+dy+w[0], 17), ALTIN, 'sirma', 70, 9, 8), b.parca(daire(-102+dx, -257+dy+w[0], 7), KIZIL, 'atlas', 78, 5, 4)) for dx, dy in ((0, -22), (-24, 18), (24, 18))]; b.restore()
def c3h_kam(t): v = sm(t, T_h(), T_hs()+.5); return lerp(800, 850, v), lerp(640, 655, v), lerp(1.42, 1.30, v)
def hx(t): return lerp(520, 660, ln(t, T_h(), T_hs()+.8))
def c3h(b, t, kam=None, gun=True):
    b.save(); kamera(b, *(kam or c3h_kam(t))); bas(b, 'harka', _h_arka, 1.4, pay=40); (b.parca(daire(560, 330, 92), rgb('ffe9a8'), 'atlas', 4, 50, 10), b.dikis(daire(560, 330, 66), rgb('fffbe8'), 12, 10, 3.4)) if gun else None; x = hx(t); f = t*5.2
    atli(b, 'bayezid', x+170, 980, .78, 1, f, .8, bin=dict(elde=lambda c, p: _sancak(c, p, t), kol_=((20, 40), (70, 20))), ifade=dict(bak=(.8, 0), cat=.5), t=t)
    K = KIM['nedim']; vr = max([math.exp(-(t-q)*7) if t >= q else 0 for q in vurus(t)]+[.8*max(0, math.sin(t*7.4))**6]); adam(b, x-150, 1000, .80, 1, K['kaf'], faz=t*5.6, yur=1., kusak=KIREM, yuzk=dict(K['y'], gul=.9, bak=(.7, 0), agiz=.25), baslik=lambda q: kulah(q, -4, -64, KUL, kurk=rgb('4a3222'), uc=.9, a=-.05), kol1=((-22, 70), (36, 110)), kol2=((60, 60), (120, 90-50*vr)), on=lambda c: davul(c, 34, -262, 62, 0, vr), t=t); b.restore()
HAYAL = isik_((-.50, -.72, .55), (1.24, 1.12, .92), (.32, .36, .42), (.12, .10, .06), [], (590, 110, 1600, ((255, 246, 200), (200, 220, 190), (90, 140, 160)), (0, .4, 1), .6), 1.0, ruz=.8)
def T0(): return T_c1()-.1
# ---- ters açı: nedimin omzundan Bayezid; sonra davulun derisi
def T_b(): return kel('C03', 'Bunlar')-.12
def T_d(): return kel('C03', 'Timur')-.44
def _ters_oda(b):
    otag_ici(b, rgb('97283a'), rgb('24407e'), 4, 860, bos=(1,)); taht(b, 660, 1010, 1.72, col=rgb('b5472f'), minder=rgb('24407e'))
def c2t(b, t):
    """Bayezid karşıda, nedim omzu ve külahıyla önde."""
    u = ln(t, T_b(), T_d()); o = ofke(t); b.save(); kamera(b, lerp(900, 850, u), lerp(530, 505, u), lerp(1.06, 1.24, sm(u))); bas(b, 'c2ters', _ters_oda, 1.2, pay=60); fener(b, 1130, 150, 1.5, .9); fener(b, 210, 120, 1.3, .8)
    k = sm(t, T_b()+.45, T_b()+.85); yarim(b, 'bayezid', 640, 452+3*math.sin(t*1.5), 1.16, 1, .03*o-.05*k, uz=640, goz=(1.06+.10*k)*kirp_(t, T_b()+.35), cat=.95*o*(1-.5*k), kas=.1+.8*k, gul=.25*k-.3*o, bak=(.80, .05-.15*k), agiz=.10*k)
    # önde: arkadan nedim; konuşurken başı oynar
    K = KIM['nedim']; q = konus(t, kel('C03', 'Bunlar'), t_guler()-.35); X, Y_ = 1545+6*math.sin(t*3.1), 640-14*q+5*math.sin(t*2.3); s = 1.62; b.save(); b.tasi(X, Y_); b.don(-.05+.06*math.sin(t*2.7)); KF = kar(K['kaf'], SIYAH, .30); bust(b, 0, 0, s, -1, KF, None, None, cap=kar(KF, SIYAH, .2), kusak=KF, uz=700, tohum=6, omuz=.92); g = egri([(-230*s, 128*s, 's'), (-90*s, 80*s), (0, 72*s), (90*s, 80*s), (230*s, 128*s, 's'), (262*s, 420*s), (270*s, 700*s, 's'), (-270*s, 700*s, 's'), (-262*s, 420*s)]); b.parca(g, KF, 'kadife', 60, 90, 44); [b.kivrim([(z*150*s, 170*s), (z*120*s, 330*s), (z*150*s, 560*s)], 34, 16, g) for z in (-1, 1)]; b.kivrim([(0, 90*s), (4*s, 300*s), (0, 560*s)], 26, 12, g)
    [b.ip(egri([(z*52*s, 76*s), (z*40*s, 210*s), (-z*70*s, 420*s)], False), rgb('4a2a18'), 19*s, 1., 5.) for z in (-1, 1)]; h = egri([(-62*s, -40*s), (-66*s, 26*s), (-40*s, 84*s), (0, 98*s), (40*s, 84*s), (66*s, 26*s), (62*s, -40*s), (0, -70*s)]); b.parca(h, kar(K['y']['ten'], SIYAH, .30), 'ten', 72, 40, 24); sc = egri([(-70*s, -46*s), (-72*s, 10*s), (-50*s, 46*s), (0, 58*s), (50*s, 46*s), (72*s, 10*s), (70*s, -46*s), (0, -70*s)]); b.parca(sc, rgb('33241c'), 'kece', 78, 26, 16); [b.parca(egri([(z*62*s, -8*s), (z*84*s, -16*s), (z*88*s, 14*s), (z*66*s, 26*s)]), kar(K['y']['ten'], SIYAH, .22), 'ten', 84, 9, 7) for z in (-1, 1)]; b.save(); b.olc(-1, 1); kulah(b, 0, -52*s, kar(KUL, SIYAH, .18), kurk=rgb('4a3222'), uc=1.02*s, en=94*s); b.restore(); b.restore()
    a = -.5*math.sin(t*2.6)*(.4+.6*(q > 0)); P = [(X-196*s, Y_+190*s), (X-262*s, Y_+300*s), (X-250*s, Y_+(150-24*a)*s)]; kol(b, P, 86*s, 56*s, kar(K['kaf'], SIYAH, .22), h=96, ten=kar(K['y']['ten'], SIYAH, .12), manset=kar(SAFRAN, SIYAH, .2), els=2.0*s, a=-1.5+.2*a); tokmak(b, P[2][0]+8, P[2][1]-34, P[2][0]-44+40*a, P[2][1]-250, 17); b.restore()
def kirp_(t, *A): return min([1.]+[abs(t-a)/.09 for a in A if abs(t-a) < .09]) if A else 1.
TERS = isik_((-.34, -.72, .58), (1.16, .90, .62), (.29, .22, .25), (.13, .07, .04), [], (640, 200, 1300, ((255, 184, 104), (190, 60, 42), (60, 12, 24)), (0, .45, 1), .8), 1.05)
DM = (1002., 880.); DR = 158*.8*.86                                                        # otağdaki davulun derisi (dünya)
def d_kam(t): u = sm(t, T_d(), T_h()); return (1004, lerp(846, 868, u), lerp(2.35, 2.75, u))
def deri(b, x, y, r, u):
    """Davuldan kalkan deri; u 1'de hayalin güneşi."""
    b.parca(daire(x, y, r), kar(rgb('efe6cc'), rgb('ffe9a8'), u), 'keten' if u < .5 else 'atlas', lerp(70, 5, u), r*.5, r*.10, ton=('r', x, y, r, kar(rgb('f8ecd0'), rgb('ffe9a8'), u))); b.dikis(daire(x, y, r*.717), kar(rgb('c89a62'), rgb('fffbe8'), u), 12, 10, 3.4)
def F_(k, x, y): return (x-k[0])*k[2]+960, (y-k[1])*k[2]+540
def sahne(t, S):
    T = T_c1()
    if t < T+2.1:                                                                          # atın yelesinden bir sırma kopar, göğe çıkar, bulutta yıldırım olur
        import s_b
        b = Bez(S); u = ln(t, T+1.08, T+1.44)
        if u < 1: s_b.b6(b, t)
        if u >= 1: c1g(b, t)
        elif u > 0: g = Bez(S, saydam=True); c1g(g, t); b.koy(g.resim(), 0, 0, S, u)
        if t < t_cak()-.02:
            k = s_b.b6_kam(t); A = [F_(k, *p) for p in s_b.yele_dunya(t)]; B = [(860, 330), (1020, 250+16*math.sin(t*3)), (1190, 330), (1360, 250-16*math.sin(t*3)), (1530, 320)]; q = c1g_kam(t); C_ = [(*F_(q, *p), 's') for p in YIL[3::-1]]; w1, w2 = ln(t, T+.05, T+.95), ln(t, T+1.0, t_cak()); Q = ip_gez(A, B, w1, 60) if w1 < 1 else ip_gez(B, C_, w2, 26)
            b.kordon(yol(Q), kar(rgb('3a2c34'), rgb('f5c04a'), sm(t, T-.05, T+.35)), lerp(6, 12, sm(t, T-.1, T+.9)), a=sm(t, T-.1, T+.05), h=26)
        return b, harman(s_b.b6_isik(t), firtina_isik(t), sm(t, T+.75, T+1.45)), None
    b = Bez(S); y2 = t_yak()
    if t < y2: c1g(b, t); f = sm(t, y2-.16, y2-.02); b.isik(tum(), (210, 220, 255), f*.95); return b, firtina_isik(t), None
    Th, Ts = T_h(), T_hs(); L = c2_isik(t); d = None; V = [q for q in vurus(t) if 0 <= t-q < .9]
    if V and not T_b() <= t < T_d(): q = t-max(V); y_ = not (T_d() <= t < Th+.1 or Ts+.3 < t < Ts+.7); d = halka(S, 1000 if y_ else 960, 880 if y_ else 560, 230+1500*q, 15*math.exp(-q*3.2))
    for T_s, y_ in ((T_b(), -1), (T_d(), 1)):                                              # karşı açıya kesmeyle değil, başını çevirir gibi geçilir
        if abs(t-T_s) < .18:
            from ortak import savur
            q = Bez(S); c2t(q, t); I = isikla(q, TERS, t, S); q = Bez(S); c2(q, t, None if y_ < 0 else d_kam(max(t, T_d()))); J = isikla(q, L, t, S); return (savur(J, I, (t-T_s+.18)/.36, -1) if y_ < 0 else savur(I, J, (t-T_s+.18)/.36, 1)), None, None
    if T_b() <= t < T_d(): c2t(b, t); return b, TERS, None
    if T_d() <= t < Th: c2(b, t, d_kam(t)); return b, L, d
    if Th <= t < Th+.95:                                                                   # deri davuldan kalkar, küçülüp güneş olur; kasnağın içinde hayal açılır
        k = d_kam(Th); c2(b, t, k); x0, y0 = F_(k, *DM); r0 = DR*k[2]; u = ln(t, Th, Th+.95); R_ = r0*(1+4.2*sm(u, .05, .92)**1.5); b.save(); b.kirp(daire(x0, y0, R_)); c3h(b, t, gun=False); b.restore(); b.kordon(daire(x0, y0, R_+4), KIREM, 14*R_/r0, h=30, met=0)
        x1, y1 = F_(c3h_kam(t), 560, 330); r1 = 92*c3h_kam(t)[2]; v = sm(u, .10, 1); deri(b, lerp(x0, x1, v), lerp(y0, y1, v)-90*math.sin(math.pi*v), lerp(r0, r1, v**.8)*(1+.07*math.sin(math.pi*min(1, u*4))), v); return b, harman(L, HAYAL, sm(u, .1, .85)), None
    if Th <= t < Ts+.42:                                                                   # hayaldeki davula dalınır
        k = c3h_kam(t); u = ln(t, Ts, Ts+.42); u = u*u*(3-2*u)
        if u > 0: x, y = hx(t)-150+34*.80, 1000-262*.80; z = math.exp(lerp(math.log(k[2]), math.log(DR*2.75/(62*.86*.80)), u)); px, py = F_(k, x, y); px, py = lerp(px, 960, u), lerp(py, 560, u); k = (x-(px-960)/z, y-(py-540)/z, z)
        c3h(b, t, k); return b, harman(HAYAL, L, sm(u, .4, 1)), d
    if Ts+.42 <= t < Ts+1.05: u = sm(t, Ts+.42, Ts+1.05); k = c2_kam(t); z = math.exp(lerp(math.log(2.75), math.log(k[2]), u)); px, py = F_(k, *DM); px, py = lerp(960, px, u), lerp(560, py, u); c2(b, t, (DM[0]-(px-960)/z, DM[1]-(py-540)/z, z)); return b, L, d
    c2(b, t); f = 1-sm(t, y2, y2+.30)
    if f > 0: b.isik(tum(), (210, 220, 255), f*.95)
    return b, L, d
kare = None if False else __import__("ortak").kareci(sahne)
def olay():
    T = T_c1(); return [(T-.05, 'yele', .4, .6), (T+.1, 'sirma_ugultu', .4, 2.0), (T+1.1, 'yagmur', .6, 6.), (t_cak()-.08, 'yildirim', 1., 2.6), (t_cak()+.05, 'at_kisner', .7, 1.2), (T_c2()+.1, 'cadir_iner', .6, 1.), (kel('C02', 'bir sürü')-.3, 'kumas_acilir', .5, 1.6), (kel('C02', 'korkudan')-.1, 'kumas_kalkar', .5, .8), (kel('C02', 'korkudan')+.1, 'kumas_duser', .5, .5)]+[(q, 'davul', .8, .8) for q in sorted(vurus(0))]+[(T_h()+.1, 'deri_kalkar', .5, .8), (T_h()+.5, 'nal_yavas', .35, 2.4)]
__all__ = [n for n in globals() if not n.startswith('__')]
