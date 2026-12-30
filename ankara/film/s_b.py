"""B: Niğbolu. Satırın mavisi Tuna olur; miğferler, kavuklar, ip, üç arkadaş, boyasız kol, koşan oğlan."""
from ortak import *
import s_a
from s_a import _duvar, _kule
from s_c import konus
NEH = rgb('2f5590')
def T0(): return z_('B01')-.95
def T_nehir(): return T0()+1.35
def T_yuz(): return kel('B01', 'Sonra')-.55
def T_kavuk(): return kel('B01', 'ölülerini')-.05
def T_ip(): return z_('B02')-1.0
def T_gun(): return kel('B02', 'Sabahtan')-.15
def T_uc(): return z_('B03')-1.35
XB = 3000.                                                                                # ipin ucundaki üç gencin dünyadaki yeri
KIM.update(yoldas1=dict(y=dict(sakal=rgb('5a3a24'), sakalt='kisa', sboy=.28, biyik=.5, ten=rgb('e2b490'), en=1.02, burun=1.1, tohum=41, kasr=rgb('4a2e1c'), gozr=rgb('4a6a5a')), bas=lambda c: sac(c, rgb('6a4326'), .8), arkasac=arka_sac(rgb('6a4326'), .6), kaf=rgb('6a4a5a'), kusak=rgb('3a2a30'), mat='kece', cap=KEMIK),
           yoldas2=dict(y=dict(sakal=rgb('a04a24'), sakalt='yok', biyik=0, ten=rgb('efc6a4'), en=1.08, burun=1.0, goz=1.05, tohum=42, kasr=rgb('8a3e1c'), gozr=rgb('5a5a3a')), bas=lambda c: sac(c, rgb('b0562a'), .42), arkasac=arka_sac(rgb('b0562a'), .3), kaf=rgb('4a6272'), kusak=rgb('3a2a30'), mat='kece', cap=KEMIK))
# ---- eşya
def migfer(b, x, y, s=1., a=0., tohum=1, tuy=None, h=20):
    """Yuvarlak çelik başlık, tek yatay göz yarığı."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); c = kar(rgb('a9b0b8'), rgb('7d8794'), (tohum*37 % 10)/10.)
    if tuy: [b.parca(yaprak(-10, -92, -1.9-.24*i, 92-12*i, 13), kar(tuy, (255, 255, 255), .12*i), 'atlas', h-4+i, 8, 6) for i in range(3)]
    p = egri([(-62, 40, 's'), (-68, -20), (-40, -78), (6, -100), (50, -76), (70, -14), (66, 44, 's'), (0, 60)]); b.parca(p, c, 'atlas', h, 46, 34, aci=1.4, ton=('r', -16, -50, 130, kar(c, (255, 255, 255), .45)))
    b.parca(egri([(-6, -20), (30, -30), (72, -18), (74, -2), (32, -8), (-2, 0)]), rgb('1c1820'), 'bez', h+3, 5, -4); b.kordon(egri([(-10, -24), (30, -36), (76, -22)], False), rgb('d8dde2'), 5, met=.5); [b.boya(daire(20+13*i, 20+3*(i % 2), 3.2), (24, 20, 28), .9) for i in range(4)]
    b.kordon(egri([(-62, 40), (0, 58), (66, 44)], False), rgb('c9a24a'), 7, h=4); b.kordon(egri([(4, -98), (-8, -40), (-10, 50)], False), rgb('c9ced4'), 4, met=.6); b.restore()
def migfer_on(b, x, y, s=1., a=0., h=60):
    """Önden bakan miğfer: iki göz yarığı, burun sırtı, kırmızı tüy."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); c = rgb('9aa4ae'); [b.parca(yaprak(4*i, -92, -1.57+.30*i, 74-10*abs(i), 13), kar(KIZIL, (255, 255, 255), .10*abs(i)), 'atlas', h-4+i, 8, 6) for i in (-2, 2, -1, 1, 0)]
    p = egri([(-62, 46, 's'), (-66, -24), (-38, -80), (0, -102), (38, -80), (66, -24), (62, 46, 's'), (0, 66)]); b.parca(p, c, 'atlas', h, 46, 34, aci=1.4, ton=('r', -16, -50, 130, kar(c, (255, 255, 255), .45)))
    [b.parca(egri([(z*10, -10), (z*32, -20), (z*58, -14), (z*56, -2), (z*30, -4), (z*12, 2)]), rgb('1c1820'), 'bez', h+3, 5, -4) for z in (-1, 1)]; b.kordon(egri([(0, -100), (0, -20), (0, 62)], False), rgb('d8dde2'), 9, h=5, met=.5); b.kordon(egri([(-64, -28), (0, -38), (64, -28)], False), rgb('d8dde2'), 6, met=.5); b.kordon(egri([(-62, 46), (0, 64), (62, 46)], False), ALTIN, 8, h=4); b.restore()
def flama(b, x, y, L, a, col, col2, t=0., tohum=1, h=26):
    """Sırıklı, iki uçlu bayrak; a: yana yatış (rad)."""
    b.save(); b.tasi(x, y); b.don(a); b.parca(serit(ornek([(0, 10), (0, -L*.5), (0, -L)], 10), 9), rgb('6e4a2c'), 'iplik', h, 5, 5, aci=1.57); b.parca(yaprak(0, -L, -1.57, 26, 6), rgb('d8dde2'), 'atlas', h+2, 4, 3); w = [9*math.sin(t*3.4+i*1.2+tohum) for i in range(4)]
    f = egri([(3, -L+6, 's'), (70, -L+10+w[0]), (150, -L+26+w[1], 's'), (112, -L+52+w[2]), (146, -L+86+w[1], 's'), (66, -L+82+w[0]), (3, -L+88, 's')]); b.parca(f, col, 'atlas', h+4, 14, 9); b.save(); b.kirp(f); [b.parca(egri([(34+52*i, -L+20, 's'), (52+52*i, -L+46, 's'), (34+52*i, -L+72, 's'), (16+52*i, -L+46, 's')]), col2, 'atlas', h+8, 6, 4) for i in range(2)]; b.restore(); b.kordon(f, KEMIK, 3.4, met=0); b.restore()
def dugum(b, x, y, s=1., coz=0., col=rgb('cdb486'), tohum=1):
    """İp düğümü; coz 0→1: gevşer, açılır, ucu sarkar."""
    if coz >= 1: return
    k = 1-coz; b.save(); b.tasi(x, y+90*coz*coz); b.olc(s); [b.kordon(egri([(z*2, 0), (z*(16+14*coz), -14*k-2), (z*(24+20*coz), 4), (z*(10+10*coz), 12*k+2)]), col, 9, a=min(1, k*3), h=5, met=0) for z in (-1, 1)]; b.parca(daire(0, 0, 12*k+1), kar(col, KAHVE, .12), 'iplik', 60, 8, 7, a=min(1, k*3)); [b.kordon(egri([(z*4, 6), (z*10, 26), (z*(6+8*coz), 46+10*coz)], False), col, 6, a=min(1, k*3), h=4, met=0) for z in (-1, 1)]; b.restore()
# ---- Tuna kıyısı
KY_ = [(-420, 668), (0, 652), (420, 672), (900, 650), (1400, 676), (1900, 654), (2340, 668)]
def _b1_gok(b):
    gok(b, 640, -560, rgb('46567c'), rgb('7f8fae'), 34, None, 17, tohum=21, ton=.09, kal=.55)
    for i, (x, y, s, c) in enumerate(((180, 210, 1.7, '4c5a7e'), (820, 150, 1.5, '5e6d92'), (1500, 230, 1.8, '53628a'), (1980, 130, 1.5, '6a789a'), (-240, 330, 1.4, '6a789a'))): bulut(b, x, y, s, rgb(c), .94, 'kadife', tohum=i+140, ic=rgb('a9b5d4'), en=1.3, h=8+2*i)
    P = [(-440, 470), (0, 440), (420, 476), (900, 430), (1380, 392), (1700, 372), (2100, 400), (2360, 440)]; q = tepe(b, P, rgb('5d7466'), h=10, kabH=18); tarla(b, q, P, 141, rgb('6f8462'), rgb('4d6a68'), 11, 130, .85, .25)
    b.save(); b.tasi(1660, 372); b.olc(.40); [_kule(b, x, 130, -190-30*(i % 2), 40, 20) for i, x in enumerate((-330, -110, 130, 340))]; _duvar(b, -400, 420, -110, 40, h=14); b.restore(); [agac(b, x, y, .34, rgb('46684a'), i) for i, (x, y) in enumerate(((1180, 424), (1250, 416), (2060, 404), (330, 480), (400, 484), (90, 456)))]
def nehir(b, t, y0=470., y1=700., x0=-430, x1=2350, dal=1.):
    p = egri([(x0, y0+6, 's'), (400, y0+12), (1100, y0-4), (1700, y0+8), (x1, y0, 's'), (x1, y1, 's'), (x0, y1, 's')]); b.parca(p, NEH, 'atlas', 8, 30, 10, aci=.05, ton=(0, y0, 0, y1, rgb('3f6fa6'))); b.save(); b.kirp(p); r = _r(142)
    for k, (c, w) in enumerate(((rgb('1f3568'), 5.), (rgb('86aeda'), 4.), (rgb('c8dcf0'), 3.2))):
        T = skia.Path()
        for i in range(44):
            u = r.random(); y = lerp(y0+14, y1-10, u); L = lerp(60, 150, u)*r.uniform(.7, 1.3); x = x0+(r.uniform(0, x1-x0)+t*lerp(26, 70, u)) % (x1-x0); A = 5+5*u
            T.moveTo(x-L, y); [T.quadTo(x-L+L*(j+.5)*.5, y+(A if j % 2 else -A), x-L+L*(j+1)*.5, y+2*math.sin(t*2+i+j)) for j in range(4)]
        b.ip(T, c, w, .9, 2.6, .8)
    b.restore(); return p
BAN = ((210, 890, 330, rgb('5a7aa8'), rgb('e8dcc0'), 1.32, 0.), (470, 930, 300, rgb('b98a3a'), rgb('6a3a3a'), 1.36, .24), (760, 872, 340, rgb('8a4a5a'), rgb('e6cf92'), 1.30, .50), (930, 940, 290, rgb('5f7f6a'), rgb('f0e2c2'), 1.38, .72))
MIG = ((120, 800, .50, 1.3), (330, 830, .56, -1.5), (560, 790, .48, .5), (650, 880, .66, 1.9), (860, 800, .50, -.8), (1010, 860, .60, 1.2), (290, 960, .78, 1.6), (1120, 960, .74, -1.4), (60, 930, .7, -.6), (820, 990, .84, .9), (1240, 800, .44, 1.5), (1640, 820, .5, -1.2), (1800, 900, .66, .7))
def _b1_yer(b):
    q = tepe(b, KY_, rgb('5c6a48'), h=16, kabH=26); tarla(b, q, KY_, 143, rgb('74784e'), rgb('4f6450'), 12, 170, .9, .28); r = _r(144)
    b.dikis(egri([(x, y+7) for x, y in KY_], False), rgb('e6d8b0'), 26, 14, 6, 1., 3.); ot(b, np.linspace(-300, 2260, 34)+30*np.sin(np.arange(34)*2.1), lambda x: float(np.interp(x, [p[0] for p in KY_], [p[1] for p in KY_]))+30, 1.1, rgb('6f8458'), 41)
    [migfer(b, x, y, s, a, i, (rgb('b0483a'), None, rgb('d8b45a'), None, rgb('e6dcc8'))[i % 5]) for i, (x, y, s, a) in enumerate(MIG)]; ot(b, r.uniform(-300, 2200, 30), lambda x: 800+200*abs(math.sin(x*.37)), 1.3, rgb('5f7850'), 42)
KV = []
def _b1_kavuk(b):
    """Yamaç boyu sahipsiz kavuk."""
    P = [(-420, 640), (100, 600), (700, 630), (1300, 590), (1800, 620), (2340, 600)]; q = tepe(b, P, rgb('57643f'), h=40, kabH=30); tarla(b, q, P, 145, rgb('6d7348'), rgb('48604a'), 12, 210, .9, .28); b.dikis(egri([(x, y+8) for x, y in P], False), rgb('e6d8b0'), 26, 14, 6, 1., 3.); r = _r(146); TP_ = (KIZIL, LACI, rgb('4d6a3a'), HARDAL, rgb('6a3a5a'), TURKU)
    for k in range(6):
        y = 650+[0, 48, 108, 186, 286, 410][k]; s = [.26, .34, .45, .60, .80, 1.05][k]; n = [17, 14, 11, 9, 7, 5][k]
        for i in range(n):
            x = -330+(i+.5*(k % 2)+r.uniform(-.2, .2))*2600/n; a = r.uniform(-.35, .35)+(1.35 if r.random() > .55 else -1.2 if r.random() > .5 else 0); b.save(); b.tasi(x, y+r.uniform(-8, 8)); b.C.drawPath(daire(4, 20*s, 90*s, 24*s), _p(Color=renk((14, 16, 20), .45), MaskFilter=bul(12*s))); b.don(a); sarik(b, 0, 0, 122*s, 84*s, kar(KEMIK, rgb('b9b49a'), r.random()*.6), TP_[int(r.integers(6))], tepeh=46*s, n=4, tohum=int(r.integers(1, 9))); b.restore()
        ot(b, np.linspace(-320, 2250, 14+4*k)+r.uniform(-40, 40, 14+4*k), lambda x, y=y, s=s: y+58*s, .8+s, rgb('6a8052'), 43+k)
def bay_x(t): return lerp(2260, 1370, 1-(1-ln(t, kel('B01', 'kıyısında'), kel('B01', 'Haçlı')+.1))**1.7)
def b1(b, t, kav=True):
    """Kıyı: Bayezid gelir, sancaklar devrilir, yüzü, sonra kendi ölüleri."""
    A, B, C_, D = T_nehir(), T_yuz(), T_kavuk(), T_ip(); u = sm(t, A-.1, A+2.7); v = sm(t, B, B+.95); w = sm(t, C_, C_+1.35); g = ln(t, A+2.4, B); X = bay_x(t); dur = sm(t, kel('B01', 'Haçlı')-.2, kel('B01', 'Haçlı')+.2)
    z = math.exp(lerp(lerp(lerp(math.log(4.2), math.log(1.04), u), math.log(2.55), v), math.log(1.12), w))*(1+.06*g*(1-v)); cx = lerp(lerp(lerp(600, 900, u)+60*g, 1330, v), 960, w); cy = lerp(lerp(lerp(590, 560, u), 452, v), 640, w); b.save(); kamera(b, cx, cy, z); p = .92
    b.save(); b.tasi((cx-960)*.12, 0); bas(b, 'b1gok', _b1_gok, pay=430); b.restore(); nehir(b, t); bas(b, 'b1yer', _b1_yer, pay=430)
    for i, (x, y, L, c1, c2, a, d) in enumerate(BAN): t0 = kel('B01', 'Haçlı')+.15+d*1.25; e = ln(t, t0, t0+.62); q = e*e*(1+.10*math.sin(min(1, e)*3.14)); sn = .10*math.exp(-max(0, t-t0-.62)*6)*math.sin((t-t0)*20)*(e >= 1); flama(b, x, y, L, .06*math.sin(t*1.7+i)*(1-e)+(a-(sn*(1 if a > 0 else -1)))*q, c1, c2, t, i)
    gz = kirp_goz(t, 41.6, 43.45); ac = sm(t, C_-.25, C_+.35); atli(b, 'bayezid', X, 905+620*sm(t, D-.60, D-.02)**1.4, 1.0, -1, 1.1+(2260-X)*.0125, 1-dur, at_=dict(col=YAGIZ, bas=.10+.42*sm(t, B-.2, C_+.2), boyun=.10+.10*sm(t, B, C_), ortu=rgb('7a1f2a'), kulak=.2, kuyruk=.2*math.sin(t*1.7)), ifade=dict(bak=(.55, lerp(.05, .95, sm(t, B+.35, B+.7))), goz=(1.+.16*ac)*gz, kas=.5*ac, cat=.35+.35*ac, agiz=.16*ac), bin=dict(pelerin=rgb('8c1c28'), ruz=.5, egil=.05*sm(t, B, C_)), t=t)
    if kav and w > 0: q = sm(t, D+.10, D+1.15); bas(b, 'b1kavuk', _b1_kavuk, y=lerp(760, 0, w)+900*q*q, pay=430)
    b.restore(); return cx, cy, z
B1L = isik_((-.45, -.72, .52), (.98, .98, 1.04), (.27, .30, .38), (.08, .08, .08), [], (640, 60, 1500, ((206, 214, 236), (120, 140, 186), (40, 50, 84)), (0, .4, 1), .72), 1.10, parla=.6, ruz=.6)
# ---- satır boya gibi akar, Tuna olur
def murekkep(b, t):
    u = sm(t, T0(), T_nehir()+.1); z = math.exp(math.log(5.2)*u); b.save(); kamera(b, lerp(960, 512, sm(u, 0, .75)), lerp(540, 714, sm(u, 0, .75)), z); s_a.a5(b, t); e = ln(t, T0()+.15, T_nehir()+.05)
    if e > 0:
        b.save(); kamera(b, 960, 540, 1.03)
        for i in range(5):
            x = np.linspace(140, 890, 60); w = lerp(10, 44, e**1.1)*(1+.20*np.sin(x*.021+i*2+t*2)+.12*np.sin(x*.047+i-t*3)); y = 616+48*i+5*np.sin(x*.03+t*3+i)*e; U_, V_ = np.stack([x, y-w], 1), np.stack([x, y+w], 1); b.parca(egri([tuple(q) for q in U_[::4]]+[tuple(q) for q in V_[::-4]]), kar(LACI, NEH, sm(e, .1, .7)), 'atlas' if e > .5 else 'keten', 3, 6, 2.5*e, a=min(1, e*7), aci=.05)
        for i in range(5): x = np.linspace(130, 900, 100); b.ip(egri([(q, 616+48*i+(9*math.sin(q*.11+i*2-t*4))) for q in x[::2]], False), kar(LACI, rgb('9cc0e4'), sm(e, .5, 1)*(i % 2)), 4.2, min(1, e*3), 1.6, .7)
        b.restore()
    b.restore()
# ---- B02: sabah, ip, bezin arkasındaki gölgeler
def _b2_gok(b):
    gok(b, 960, -620, rgb('d9b9a0'), rgb('f3dfbf'), 34, None, 16, tohum=22, ton=.05, kal=.38, R=2900)
    for i, (x, y, s) in enumerate(((40, 170, 1.2), (900, 120, 1.0), (1720, 210, 1.3))): bulut(b, x, y, s, rgb('f6e6cc'), .5, tohum=i+150, ic=rgb('fff6e2'), en=1.5, h=5)
def ip_y(x, t):
    """İpin dünyadaki yüksekliği."""
    e = sm(t, T_gun(), z_('B03')-.9); y = 590+20*math.sin(x*.0042+.4)+46*e*math.sin(x*.0082+1)*(.6+.4*math.sin(t*1.3)); k = sm(x, 1880, 2230)*sm(t, T_uc()-.3, T_uc()+1.); return lerp(y, 808+8*math.sin(x*.005+t), k)
def gunes_x(t): return lerp(-330, 1830, sm(t, T_gun()-.5, kel('B02', 'öldürdüler', True)+.1)**.92)
GR = [130+318*i for i in range(6)]
def golge_adam(b, x, y, s, tohum, a, yur=0., t=0.):
    if a <= .01: return
    r = _r(151, tohum); q = r.uniform(.90, 1.1); h = 5*abs(math.sin(t*5+tohum))*yur; U = []; U.append(daire(x, y-250*s*q-h, 40*s, 50*s)); U.append(egri([(x-26*s, y-212*s*q-h), (x-86*s, y-176*s-h), (x-96*s, y-20*s), (x-88*s, y+330*s), (x+88*s, y+330*s), (x+96*s, y-20*s), (x+86*s, y-176*s-h), (x+26*s, y-212*s*q-h)])); 
    if tohum % 3 == 0: U.append(egri([(x-44*s, y-258*s*q-h), (x-30*s, y-318*s*q-h), (x+30*s, y-318*s*q-h), (x+46*s, y-256*s*q-h)]))
    if tohum % 3 == 1: U.append(egri([(x-50*s, y-262*s*q-h), (x-56*s, y-200*s*q-h), (x+56*s, y-200*s*q-h), (x+50*s, y-262*s*q-h)]))
    p = U[0]
    for q in U[1:]: p = skia.Op(p, q, skia.PathOp.kUnion_PathOp) or p
    b.boya(p, (52, 28, 44), .66*a, 5*s)
def gurup(b, i, t):
    """i. üçlü: ipin üstünde üç düğüm, arkasında üç gölge."""
    g = 1-(1-ln(t, T_ip()+.55, T_ip()+3.3))**2; x0 = GR[i]-(1150+60*i)*(1-g); gx = gunes_x(t); k = sm(gx-GR[i], -110, 95); y = [ip_y(x0+d, t) for d in (-86, 0, 86)]; yu = sm(1-g, 0, .15)
    [golge_adam(b, x0+d, y[j]+34*k, .86, i*3+j, (1-k)*sm(t, T_ip()+.4, T_ip()+1.1), yu, t) for j, d in enumerate((-86, 0, 86))]; return [(x0+d, y[j], sm(k, .25+.12*j, .85+.05*j)) for j, d in enumerate((-86, 0, 86))]
def ip_ciz(b, t, x0=-700, x1=3300, kop=0.):
    X = np.linspace(x0, x1, 120); d = 0; P = [(x, ip_y(x, t)) for x in X]; b.kordon(egri(P, False), rgb('cdb486'), 17, h=8, met=0)
def b2(b, t, on=None):
    T, U = T_ip(), T_uc(); v = sm(t, U, U+1.75); cx = lerp(960, XB, v); z = lerp(lerp(1.12, 1.0, sm(t, T, T+1.2)), 1.0, v); cy = lerp(640, 540, sm(t, T, T+1.3)); b.save(); kamera(b, cx, cy, z)
    b.save(); b.tasi((cx-960)*.86, 0); a = sm(t, T+.05, T+1.0)
    if a < 1: bas(b, 'b1gok', _b1_gok, pay=430)
    if a > 0: bas(b, 'b2gok', _b2_gok, a=a, pay=430)
    gx = gunes_x(t); b.parca(daire(gx, 330-90*math.sin(math.pi*sm(gx, -300, 1950)), 88), rgb('fff0c4'), 'atlas', 3, 40, 8, a=sm(t, T+.7, T+1.2)); b.save(); b.tasi(0, 290*sm(t, T, T+1.3)); nehir(b, t); b.restore(); b.restore()
    if v < 1: D = [q for i in range(6) for q in gurup(b, i, t)]
    b.save(); b.tasi(0, 290*sm(t, T, T+1.3)); b.save(); b.tasi((cx-960)*.80, 0); bas(b, 'b1yer', _b1_yer, pay=430, a=1); b.restore(); b.restore()
    if on: on(b)
    ip_ciz(b, t)
    if v < 1: [dugum(b, x, y, 1.25, c, tohum=i) for i, (x, y, c) in enumerate(D)]
    w = sm(t, T-1., T+.2); 
    if t < T+1.15: b.save(); q = sm(t, T+.10, T+1.15); bas(b, 'b1kavuk', _b1_kavuk, y=900*q*q, pay=430); b.restore()
    b.restore(); return cx, cy, z
def b2_isik(t):
    T = T_ip(); gx = gunes_x(t); d = sm(gx, 300, 1830); v = sm(t, T_uc(), T_uc()+1.75); g = lerp(gx, 1560, v); y = 330-90*math.sin(math.pi*sm(gx, -300, 1950)); g = int(g/8)*8
    S_ = isik_((lerp(-.6, .5, d), -.62, .56), tuple(lerp(p, q, d) for p, q in zip((.98, .92, .88), (1.16, .88, .60))), (.30, .29, .34), (.10, .07, .06), [], (g, int(y), 1250, ((255, 246, 214), tuple(int(lerp(p, q, d)) for p, q in zip((246, 198, 170), (250, 170, 96))), tuple(int(lerp(p, q, d)) for p, q in zip((150, 130, 160), (150, 70, 60)))), (0, .42, 1), 1.15), 1.0, ruz=.5); return harman(B1L, S_, sm(t, T, T+1.1))
# ---- B03-B04: üç genç, sıra, el
OX = XB+390
def cek1(): return kel('B03', 'iki')+.12
def cek2(): return kel('B03', 'öldürdüler')+.02
def bilek_ip(b, x, y, s=1.): [b.kordon(egri([(x-26*s, y-13*s+13*j*s), (x, y-6*s+13*j*s), (x+26*s, y-13*s+13*j*s)], False), rgb('cdb486'), 9*s, h=6, met=0) for j in range(3)]
def genc(b, kim, x, y, s, t, dx=0., elx=None, ely=None, **k):
    a = .03*math.sin(t*1.4+x); yarim(b, kim, x+dx, y+3*math.sin(t*1.7+x), s, 1, a, uz=760, **k); K = KIM[kim]
    if elx is not None: P = [(x+dx-128*s, y+186*s), (x+dx-150*s, y+300*s), (elx, ely)]; kol(b, P, 78*s, 50*s, kar(K['kaf'], SIYAH, .10), 'kece', 72, ten=K['y']['ten'], manset=kar(K['kaf'], SIYAH, .4), els=2.0*s, a=-.2); bilek_ip(b, elx-4, ely, 1.1*s)
def genc3(b, t):
    """Üçü de ipte; ikisi sırayla soldan çekilir."""
    c1, c2 = cek1(), cek2(); T4 = z_('B04')
    for kim, x, y, c, i in (('yoldas1', XB-640, 452, c1, 0), ('yoldas2', XB-130, 470, c2, 1)):
        e = ln(t, c, c+.95); q = e*e*(3-2*e)
        if e >= 1: continue
        kor = sm(t, c-.55, c-.1); dx = -34*sm(t, c-.12, c)-(1250+520*i)*q; genc(b, kim, x, y+30*math.sin(q*9)*(1-q)*(e > 0), 1.12, t, dx, x+dx-60, ip_y(x+dx-60, t)-2, bak=(lerp((.6, -.5)[i]*math.sin(t*.9+i), (.95 if e > 0 else -.95), kor), .15), goz=(1.+.32*kor)*kirp_goz(t, 53.1+i, 56.2+i), kas=.4+.7*kor, agiz=.35*kor, cat=-.6, gul=-2.2)
    s = sm(t, kel('B03', 'Sıra')-.1, kel('B03', 'Sıra')+.25); tk = max(0, math.exp(-abs(t-kel('B03', 'Sıra')-.05)*7)); dus = max(0, t-t_dus4()); k1, k2 = sm(t, c1-.2, c1+.1), sm(t, c2-.2, c2+.1); x = OX-26*tk-14*s
    gor = sm(t, kel('B04', 'Padişahın')+.25, kel('B04', 'Padişahın')+.55); ra = sm(t, t_dus4()+.3, t_dus4()+1.1); us = sm(t, kel('B03', 'şövalyenin')-.35, kel('B03', 'şövalyenin'))*(1-sm(t, kel('B03', 'Yanındaki')-.2, kel('B03', 'Yanındaki')))
    bx = .55*math.sin(t*.7)*(1-k1); bx = lerp(lerp(bx, -.95, max(k1, k2)), -.55, sm(t, c2+1.0, c2+1.3)); by = .85*us; bx = lerp(bx, 0., us); bx = lerp(bx, -.92, gor); g_ = kirp_goz(t, 52.9, 54.4, 57.95, 61.95, 64.6, 66.0, 69.95, 70.8)
    ey = lerp(ip_y(x-60, t)-2, 846, sm(dus, 0, .5)); genc(b, 'oglan', x, 452, 1.16, t, 0, lerp(x-66, x-10, sm(dus, .5, 1.2)), ey, bak=(bx, lerp(by, -.1, gor)), goz=(1.02+.26*max(s, .6*k2)-.10*ra)*g_, kas=.5+.55*max(s, k2)*(1-ra)+.35*gor*(1-ra), cat=-.7*max(k1, s)*(1-.7*ra), agiz=.22*s*(1-gor)+.14*gor*(1-sm(t, kel('B04', 'gördü'), kel('B04', 'gördü')+.4)), gul=lerp(-2.2, .2, ra))
    # efendisinin miğferi kolunun altında
    yy = 742+2*math.sin(t*1.7+OX); b.save(); b.tasi(x+122, yy); b.olc(1.62); migfer_on(b, 4, 6, .92, .10); b.restore(); K = KIM['oglan']; kol(b, [(x+150, 660), (x+252, 770), (x+128, 852)], 90, 58, kar(K['kaf'], SIYAH, .10), 'kece', 96, ten=K['y']['ten'], manset=kar(K['kaf'], SIYAH, .4), els=2.4, a=3.0)
def t_dus4(): return kel('B04', 'bırakın')+.50
EL0, EL1 = kel('B04', 'Padişahın')-.25, kel('B04', 'Sağ')-.35
def kol_yer(t):
    """Boyasız kol: soldan girer, avucunu kaldırır; B05'te yatar."""
    g = 1-(1-ln(t, EL0, EL0+1.0))**2; k = yay(t, EL1, EL1+.50, .9); s = 5*math.sin(t*1.2); y = sm(t, z_('B05')-.25, z_('B05')+.75); A = np.array([(XB-1230, 830), (XB-820, 868), (XB-560, 772)], float); B = np.array([(XB-1180, 800), (XB-690, 850), (XB-470, 540)], float); C_ = np.array([(XB-1230, 548), (XB-760, 566), (XB-262, 640)], float); P = A*(1-k)+B*k; P = P*(1-y)+C_*y; P[:, 0] -= 760*(1-g); P[2, 1] += s; a = lerp(lerp(-.25, -1.25, k), .16, y); return P, a
def golgeler4(b, t):
    """Arkadaki bezde gölgeler ikiye ayrılır: uzunlar sola, kısalar sağa."""
    u = sm(t, kel('B04', 'küçükleri')-.25, kel('B04', 'ayırıyorlardı', True)+.35); a = sm(t, z_('B04')-1.0, z_('B04')-.2)*(1-sm(t, z_('B05')-.4, z_('B05')+.3)); H_ = (1.0, .74, 1.05, .70, .97, .76, 1.02)
    for i, h in enumerate(H_): x = XB-560+185*i; x2 = (XB-820+128*[0, 2, 4, 6].index(i)) if h > .9 and i % 2 == 0 else (XB+560+118*[1, 3, 5].index(i)); golge_adam(b, lerp(x, x2, u), 700, .80*h, 60+i, .8*a, (u > 0)*(u < 1), t)
def b3_kam(t):
    J, Y, S_, F = kel('B03', 'oğlan'), kel('B03', 'Yanındaki')-.35, kel('B03', 'Sıra')-.15, z_('B04')-.55; K = [(J-.7, (XB, 540, 1.0)), (J+.5, (OX-40, 520, 1.62)), (Y, (OX-60, 545, 1.52)), (Y+.75, (XB, 540, 1.0)), (S_, (XB+30, 540, 1.02)), (S_+.7, (OX-20, 470, 2.05)), (F, (OX-20, 474, 2.15)), (F+.9, (XB-40, 540, 1.0)), (EL1, (XB-50, 536, 1.03)), (EL1+2.8, (XB-60, 540, 1.16)), (z_('B05')-.45, (XB-70, 545, 1.19)), (z_('B05')+.75, (XB-560, 640, 1.55)), (kel('B05', 'Aklında')-.3, (XB-560, 650, 1.62)), (kel('B05', 'Aklında')+.7, (XB-470, 740, 1.22)), (z_('B06')-1.0, (XB-460, 740, 1.24)), (z_('B06')-.1, (XB-190, 560, 2.7))]
    if t <= K[0][0]: return K[0][1]
    for (a, p), (c, q) in zip(K, K[1:]):
        if t < c: u = sm(t, a, c); return lerp(p[0], q[0], u), lerp(p[1], q[1], u), math.exp(lerp(math.log(p[2]), math.log(q[2]), u))
    return K[-1][1]
DN = ((SUL, .28), (ISA, 1.02), (MUS, 1.85), (MEH, 2.60))
def kumas(b, P, col, u, d, i, t):
    """Kolun üstüne tutulan kumaş: u geliş, d düşüş."""
    if u <= 0 or d >= 1: return
    Q = ornek(P, 40)[13:33]; n = len(Q); w = 178*(1+.10*np.sin(np.arange(n)*.9+i)); N_ = serit_kenar_(Q, w*.52); M = serit_kenar_(Q, -w*.86)+np.stack([np.zeros(n), 16*np.sin(np.arange(n)*1.1+t*2+i)], 1); L = [tuple(q) for q in N_[::2]]+[tuple(q) for q in M[::-2]]
    b.save(); b.tasi(40*d*(i-1.5), -720*(1-u)+(620*d*d)); b.tasi(*Q[n//2]); b.don(.5*(1-u)*(1 if i % 2 else -1)+.8*d*(i-1.5)/1.5); b.tasi(*-Q[n//2]); L[0] = (*L[0], 's'); p = egri(L); b.parca(p, col, 'kadife', 92, 34, 20, pay=5); [b.kivrim([tuple(N_[2+4*j]+[4, 10]), tuple(Q[2+4*j]+[10*math.sin(j+i), 0]), tuple(M[2+4*j]+[0, -8])], 24, 13, p) for j in range(5)]; b.dikis(egri(L), kar(col, KEMIK, .5), 9, 11, 2.6, .8); b.restore()
def yigin(b, t):
    """Yere düşen dört kumaş; sonunda sırayla ayaklanır."""
    for i, (c, q) in enumerate(DN):
        t0 = z_('B05')+q+1.02; a = sm(t, t0, t0+.25)
        if a <= 0: continue
        k = yay(t, kel('B05', 'oğullardan')-.55+.26*i, kel('B05', 'oğullardan')-.05+.26*i, 1.4); X, Y_ = XB-800+232*i, 985; g = lerp(1.35, 1., min(1, k))*(.6+.4*a); b.save(); b.tasi(X, Y_); b.don(.025*math.sin(t*2.2+i)*k); b.olc(g, max(.17, k+.02*math.sin(t*3+i)))
        for z in (-1, 1): q = egri([(z*30, -196, 's'), (z*66, -188), (z*98, -120), (z*104, -84, 's'), (z*74, -78, 's'), (z*52, -130)]); b.parca(q, kar(c, SIYAH, .12), 'kadife', 78, 16, 11, a=a)
        p = egri([(-22, -206, 's'), (-60, -192), (-56, -130), (-50, -104), (-72, -40), (-84, 0, 's'), (0, 8), (84, 0, 's'), (72, -40), (50, -104), (56, -130), (60, -192), (22, -206, 's'), (0, -180, 's')]); b.parca(p, c, 'kadife', 84, 34, 24, a=a); [b.kivrim([(-30+30*j, -100), (-38+38*j, -50), (-46+46*j, 0)], 13, 8, p) for j in range(3)]; b.kordon(egri([(-20, -204, 's'), (0, -178, 's'), (20, -204, 's')], False), ALTIN, 5); b.kordon(yol([(0, -178), (0, 4)]), ALTIN, 4); b.save(); b.kirp(p); b.parca(egri([(-70, -126, 's'), (0, -116), (70, -126, 's'), (70, -104, 's'), (0, -94), (-70, -104, 's')]), kar(ALTIN, c, .25), 'atlas', 92, 6, 5, a=a); b.restore(); b.restore()
def el_yele(t): return ln(t, z_('B06')-.95, z_('B06')+.25)
def b3(b, t):
    """İpin ucu, sıra, el ve boyasız kol: tek mekân (dünya koordinatı)."""
    def on(c): golgeler4(c, t); (genc3(c, t) if t < z_('B05')+1.2 else None)
    cx, cy, z = b3_kam(t); b.save(); kamera(b, cx, cy, z); g = (cx-XB)*.80; b.save(); b.tasi((XB-960)*.86+g, 0); bas(b, 'b2gok', _b2_gok, pay=430); b.parca(daire(1830, 330-90*math.sin(math.pi*sm(1830, -300, 1950)), 88), rgb('fff0c4'), 'atlas', 3, 40, 8); b.tasi(0, 290); nehir(b, t); b.restore(); golgeler4(b, t); b.save(); b.tasi((XB-960)*.80+(cx-XB)*.35, 290); bas(b, 'b1yer', _b1_yer, pay=430); b.restore()
    if t < z_('B05')+1.2: genc3(b, t)
    d = max(0, t-t_dus4())
    if d < 1.2: b.save(); b.tasi(0, 760*d*d); ip_ciz(b, t); b.restore()
    if t > EL0:
        P, a = kol_yer(t); yigin(b, t); cig_kol(b, [tuple(p) for p in P], 176, 118, 62, 4.6, a); [kumas(b, P, c, yay(t, z_('B05')+q, z_('B05')+q+.42, .8), ln(t, z_('B05')+q+.80, z_('B05')+q+1.30), i, t) for i, (c, q) in enumerate(DN)]
        # iğne yaklaşır, dikmez, çekilir
        m = z_('B05'); ya = sm(t, m+.1, m+.7)*(1-sm(t, kel('B05', 'geçmiş')-.15, kel('B05', 'geçmiş')+.75)); vv = max([math.exp(-((t-m-q-.62)/.16)**2) for _, q in DN])
        if ya > 0: X, Y_ = lerp(XB-60, XB-505, ya)-28*vv, lerp(80, 545, ya)+42*vv; igne(b, X, Y_, 300, .62+.05*math.sin(t*3), 13, (238, 232, 216), h=120, ip_=CIG)
    b.restore(); return cx, cy, z
IKI = dict(b2_isik(1e4)); IKI['ruz'] = .45
B7_L = isik_((-.55, -.62, .60), (1.22, .98, .70), (.33, .29, .32), (.13, .08, .06), [], (330, 250, 1500, ((255, 226, 176), (226, 160, 128), (130, 92, 112)), (0, .4, 1), .6), 1.06, ruz=.45)
def b3_isik(t): k = sm(t, t_dus4()-.4, t_dus4()+1.); return harman(IKI, isik_((-.30, -.68, .60), (1.30, 1.06, .74), (.33, .29, .30), (.13, .09, .05), [], (1400, 280, 1500, ((255, 246, 206), (252, 190, 116), (186, 100, 76)), (0, .45, 1), 1.0), 1.0, ruz=.45), k)
# ---- B06: yıllarca koştu
def T_kos(): return z_('B06')-.12
HIZ = 830.
MEV = ((rgb('7fa24a'), rgb('5f9150'), rgb('6fa04c')), (rgb('d9b04c'), rgb('c49a3e'), rgb('b8a848')), (rgb('b9703a'), rgb('8f5a34'), rgb('c08a3a')), (rgb('e2e4e4'), rgb('c4cdd6'), rgb('cfd4cc')))
def _b6_gok(b):
    gok(b, 1150, -560, rgb('7fb0b8'), rgb('e6dcb4'), 34, None, 16, tohum=23, ton=.06, kal=.5); [bulut(b, x, y, s, rgb('f6efdc'), .85, tohum=i+160, ic=rgb('b8d0cc'), en=1.4, h=6) for i, (x, y, s) in enumerate(((260, 200, 1.1), (1000, 130, .9), (1680, 220, 1.2), (-260, 120, 1.), (2200, 100, 1.)))]
    P = [(-440, 560), (100, 500), (600, 540), (1100, 480), (1600, 530), (2360, 490)]; q = tepe(b, P, rgb('7c9a8a'), h=8, kabH=16); tarla(b, q, P, 161, rgb('8aa488'), rgb('6a8c90'), 11, 160, .8, .2)
def _b6_yer(k):
    c1, c2, c3 = MEV[k]
    def f(b):
        E_ = [(2016+74*math.sin(y*.011+k)+30*math.sin(y*.031+2*k), y) for y in range(420, 1201, 40)]; b.kirp(yol([(-700, 420)]+E_+[(-700, 1200)], True))
        P = [(-6, 640), (420, 600), (960, 650), (1500, 606), (1926, 640), (2180, 620)]; q = tepe(b, P, c1, h=12, kabH=22); tarla(b, q, P, 162+k, c1, c2, 9, 170, .9, .16)
        [agac(b, x, y, s, (rgb('6f9a48'), rgb('5f8a3c'), rgb('d08a34'), rgb('dfe6ea'))[k], i+k) for i, (x, y, s) in enumerate(((300, 640, .62), (900, 668, .5), (1420, 640, .66)))]
        P = [(-6, 800), (480, 786), (960, 806), (1440, 786), (1926, 800), (2180, 792)]; q = tepe(b, P, c2, h=22, kabH=26); tarla(b, q, P, 172+k, c3, c2, 8, 90, .9, .16)
        p = egri([(-8, 838, 's'), (480, 826), (960, 842), (1440, 826), (1928, 838), (2180, 832, 's'), (2180, 956, 's'), (1928, 962), (1440, 950), (960, 966), (480, 950), (-8, 962, 's')]); b.parca(p, (rgb('ead9b0'), rgb('f0e0b6'), rgb('e6cfa2'), rgb('f3efe4'))[k], 'keten', 28, 20, 8, dokuH=.6); [b.dikis(egri([(-4, y0), (480, y0-12), (960, y0+4), (1440, y0-12), (1924, y0), (2180, y0-6)], False), kar(c2, SIYAH, .25), 18, 14, 4) for y0 in (850, 950)]
        ot(b, np.linspace(30, 1890, 15), 1056, 1.4, kar(c1, (40, 60, 30), .3) if k < 3 else rgb('b8c4c8'), 44+k, 0., (rgb('e0563c'), None, None, None)[k]); b.kordon(yol([(x-7, y) for x, y in E_ if y > 600]), kar(c1, KEMIK, .45), 6, met=0)
    return f
def yol_x(t): return HIZ*(t-T_kos())
def buyu(t): return sm(t, T_kos()+.8, kel('B06', 'yazacak'))
OGX = lambda t: lerp(1250, 1400, sm(t, kel('B06', 'Otuz')-.2, kel('B06', 'Otuz')+1.4))
ATX = lambda t: lerp(700, 620, sm(t, kel('B06', 'Otuz')-.2, kel('B06', 'Otuz')+1.4))
YELE = [(-150, -470), (-196, -452), (-262, -418), (-330, -404)]                              # yeleden kopacak tel, at() ölçüsünde: aşağıda dünyaya çevrilir
def yele_dunya(t): x, y = ATX(t), 900; f = t*8.6; k = -14*.5*abs(math.sin(f)); return [(x+px*1.02, y+(py+k)*1.02) for px, py in ((196, -352), (150, -372), (104, -346), (60, -352), (16, -330))]
def b6_kam(t):
    T, O, Z_ = T_kos(), kel('B06', 'Bizim')-.35, z_('C01')-1.6; x, y = yele_dunya(t)[2]; K = [(T-.3, (x+20, y+10, 3.1)), (T+.25, (x+20, y+10, 3.0)), (T+1.55, (960, 625, 1.0)), (O, (1010, 620, 1.06)), (O+.95, (OGX(t)+40, 452, 2.75)), (Z_-.05, (OGX(t)+40, 450, 2.85)), (Z_+.75, (x+30, y-10, 2.3)), (Z_+1.22, (x+40, -30, 1.55)), (Z_+9, (x+40, -30, 1.55))]
    if t <= K[0][0]: return K[0][1]
    for (a, p), (c, q) in zip(K, K[1:]):
        if t < c: u = sm(t, a, c); return lerp(p[0], q[0], u), lerp(p[1], q[1], u), math.exp(lerp(math.log(p[2]), math.log(q[2]), u))
def kelimeler():
    r = _r(163); O = []; x = 0.
    while x < 2600: w = r.uniform(70, 170); n = max(4, int(w/16)); O.append((x, w, [(w*i/(n-1), 11*math.sin(i*2.1+r.random()*2)-(30 if r.random() > .8 else 0)) for i in range(n)])); x += w+r.uniform(30, 48)
    return O
_KE = kelimeler()
def kosan(b, x, y, s, f, bb, t, ifade):
    """Sağa koşan genç: bacakları görünen kısa gömlek, pompalanan kollar."""
    K = KIM['oglan']; C_ = K['kaf']; e = b.dol; b.dol = e/max(.35, s)**.6; zip_ = 26*abs(math.sin(f+.5)); b.save(); b.tasi(x, y-zip_*s); b.olc(s)
    def bacak_(f, uz):
        a = .80*math.sin(f); d = .25+1.35*max(0., -math.cos(f+.35)); k = (6+104*math.sin(a), -206+104*math.cos(a)); q = a-d; m = (k[0]+104*math.sin(q), min(-6+zip_, k[1]+104*math.cos(q))); c = kar(rgb('b5493a'), SIYAH, .35*uz); b.parca(serit(ornek([(4, -214), k, m], 18), np.linspace(50, 27, 18)), c, 'kece', 6 if uz else 16, 14, 9); b.save(); b.tasi(*m); b.don(-q*.8+.1); b.parca(egri([(-15, -14), (14, -14), (22, 4), (52, 10), (54, 22), (-16, 22)]), kar(rgb('5a3a24'), SIYAH, .3*uz), 'kadife', 8 if uz else 19, 9, 7); b.restore()
    def kol_(f, uz): a = -.95*math.sin(f); o = (14 if uz else -14, -356); d = (o[0]+78*math.sin(a), o[1]+78*math.cos(a)); q = a+1.25; h = (d[0]+70*math.sin(q), d[1]+70*math.cos(q)); kol(b, [o, d, h], 46, 32, kar(C_, SIYAH, .30*uz), 'kece', 5 if uz else 34, ten=K['y']['ten'], manset=kar(C_, SIYAH, .4))
    b.don(.17); kol_(f+math.pi, 1); bacak_(f+math.pi, 1); bacak_(f, 0); w = 12*math.sin(f*2)
    p = egri([(-36, -392), (-66, -366), (-64, -300), (-54, -250), (-78, -176+w*.4), (-104-w, -138+w, 's'), (-30, -146-w*.5), (62+w*.6, -150, 's'), (60, -190), (52, -250), (62, -310), (58, -370), (30, -394)]); b.parca(p, C_, 'kece', 24, 46, 26); [b.kivrim([(-30+26*i, -240), (-46+32*i, -190), (-62+36*i-w*.5, -146)], 14, 8, p) for i in range(4)]; b.kordon(egri([(-104-w, -138+w), (-30, -146-w*.5), (62+w*.6, -150)], False), kar(C_, KEMIK, .35), 6, met=0); q = egri([(-58, -262), (0, -250), (54, -264), (54, -236), (0, -222), (-58, -234)]); b.parca(q, K['kusak'], 'atlas', 30, 8, 6); b.parca(egri([(8, -392, 's'), (26, -330), (30, -270, 's'), (44, -330), (34, -392, 's')]), KEMIK, 'atlas', 27, 7, 4)
    b.save(); b.tasi(10, -440); b.don(-.13+.03*math.sin(f*2)); b.bas_olc = s; o = dict(K['y']); o.update(ifade); arka_sac(SARI, .35)(b, bb, 0); yuz(b, 0, 0, bb, **o); b.olc(bb); K['bas'](b); b.bas_olc = 1.; b.restore(); kol_(f, 0); b.restore(); b.dol = e
def b6(b, t):
    """Atın önünde koşan oğlan; altından mevsimler geçer, bastığı yer yazı olur."""
    cx, cy, z = b6_kam(t); b.save(); kamera(b, cx, cy, z); X = yol_x(t); b.save(); b.tasi((cx-960)*.5-.02*max(0, X), 0); bas(b, 'b6gok', _b6_gok, pay=430); b.restore(); B = buyu(t); f = t*8.6
    if cy > 200:
        for i in range(4, -2, -1):
            x0 = i*1920-X-300
            if x0 < 1920+400 and x0 > -1920-900: bas(b, 'b6yer%d' % (min(3, max(0, i))), _b6_yer(min(3, max(0, i))), x=x0, pay=290)
        ty = kel('B06', 'dönüp'); ox = OGX(t)
        for x, w, P in _KE:                                                              # ayak izi satır olur
            xs = yol_x(ty)+OGX(ty)-120+x-X; n = max(0., min(1., (ox-60-xs)/w))
            if n > 0 and xs > -300 and xs+w*n < 2300 and t > ty: Q = ornek([(xs+p, 912+q) for p, q in P], 40); b.ip(yol(Q[:max(2, int(40*n))]), LACI, 8.5, 1., 3.6, .5)
        r = _r(164)
        for i in range(8):                                                               # toz
            u = (t*1.7+i*.31) % 1; bulut(b, ATX(t)-240-300*u+20*i, 930-10*(i % 3), .16+.24*u, rgb('f0dfb4'), .55*(1-u), tohum=i+165, h=30)
    ey = sm(t, kel('B06', 'Otuz')-.3, kel('B06', 'Otuz')+.6); atli(b, 'bayezid', ATX(t), 900, 1.02, 1, f, 1., .5, at_=dict(col=YAGIZ, ortu=rgb('7a1f2a'), boyun=.02, kuyruk=.5, kulak=.2), ifade=dict(bak=(.8, .2), cat=.3, goz=kirp_goz(t, 82.2, 85.4)), bin=dict(pelerin=rgb('8c1c28'), ruz=1.1), t=t)
    ox = OGX(t); s = lerp(.72, 1.02, B); q = math.sin(f*1.0); bk = sm(t, kel('B06', 'Bizim')-.1, kel('B06', 'Bizim')+.25); ne = .5+.5*math.sin(t*7)
    kosan(b, ox, 912, s, f, lerp(.62, .47, B), t, dict(bak=(lerp(.75, 0, bk), lerp(-.05, 0, bk)), goz=1.06*kirp_goz(t, 81.4, 83.7, 85.2, 86.35), kas=.35+.25*bk, agiz=.16+.14*ne*(1-bk), gul=.30+.25*bk, don=.25*(1-bk))); b.restore(); return cx, cy, z
B6L = (isik_((-.42, -.74, .56), (1.24, 1.12, .88), (.33, .35, .36), (.12, .11, .06), [], (1150, 200, 1600, ((255, 246, 206), (206, 220, 176), (110, 150, 150)), (0, .4, 1), .6), 1.0, ruz=.8), isik_((-.30, -.80, .58), (1.38, 1.16, .78), (.36, .33, .30), (.16, .11, .05), [], (1150, 180, 1600, ((255, 238, 170), (250, 206, 120), (190, 130, 70)), (0, .4, 1), .7), .98, ruz=.7), isik_((-.55, -.62, .54), (1.24, .90, .58), (.32, .27, .28), (.13, .08, .04), [], (1150, 220, 1600, ((255, 214, 140), (236, 140, 80), (120, 70, 76)), (0, .4, 1), .7), 1.0, ruz=1.), isik_((-.40, -.70, .58), (1.0, 1.02, 1.12), (.32, .35, .42), (.12, .12, .14), [], (1150, 200, 1600, ((244, 246, 255), (196, 210, 236), (110, 130, 170)), (0, .4, 1), .55), 1.0, ruz=.9))
def b6_isik(t):
    k = max(0., min(3., (yol_x(t)+960+300)/1920-.5)); i = min(2, int(k)); return harman(B6L[i], B6L[i+1], sm(k-i, .25, .75))
def yele_gecis(b, t):
    """Parmaklar yeleye döner: elin ucundan kıllar uzar."""
    u = el_yele(t)
    if not 0 < u < 1: return
    cx, cy, z = b3_kam(t); P, a = kol_yer(t); hx, hy = P[2]; F = lambda x, y: ((x-cx)*z+960, (y-cy)*z+540); kx, ky, kz = b6_kam(t); r = _r(166); on = sm(u, 0, .28)*(1-sm(u, .82, 1)); G = lambda x, y: ((x-kx)*kz+960, (y-ky)*kz+540); Y = yele_dunya(t)
    for i in range(54):
        v = i/53.; j = min(3, int(v*4)); fy = hy-40+27*j; o = 26*((v*4) % 1)-13; A = [F(hx+40+4*j, fy+o), F(hx+100, fy-6+5*j+o), F(hx+168-10*abs(j-1.5), fy+6*j-6+o*.6)]; q = ornek(Y, 60)[int(4+50*v)]; dl = r.uniform(70, 118); B = [G(q[0]+8, q[1]-6), G(q[0]-26, q[1]+24+8*math.sin(t*9+i)), G(q[0]-52-14*math.sin(t*8+i*.7), q[1]+dl)]; w = sm(u, .12+.18*r.random(), .62+.2*r.random()); b.ip(yol(ip_gez(A, B, w, 30, 24)), kar(kar(rgb('dcae86'), SIYAH, sm(w, .1, .6)), rgb('6a4a50'), .25*(i % 3 == 0)), lerp(24, 9, sm(w, 0, .5)), on, 4, .8)
# ---- B07: oğlanın gözünden
def T7(): return z_('B07')-.18                                                             # göz kapanır, onun gözüyle açılır
def T7s(): return s_('B07')+.42
def kapak_(t): return max(sm(t, q-.24, q-.03)*(1-sm(t, q+.05, q+.36)) for q in (T7(), T7s(), kel('B07', 'Etrafında')-.30))
def goz_kapagi(b, u):
    """İçeriden göz kapağı: iki koyu bez, kenarında kirpik."""
    if u <= .005: return
    for z in (-1, 1): y = 540+z*lerp(760, -26, u); e = lerp(260, 40, u); P = [(x, y-z*e*(1-((x-960)/1250)**2)+z*e) for x in np.linspace(-120, W+120, 15)]; p = egri([(-140, 540+z*1500, 's')]+[(a, c, 's') if i in (0, 14) else (a, c) for i, (a, c) in enumerate(P)]+[(W+140, 540+z*1500, 's')]); b.parca(p, rgb('3a1c1e'), 'kadife', 230, 60, 30); b.kordon(egri(P, False), rgb('1c0c10'), 13, h=6, met=0); [b.kordon(egri([(x, y_), (x+(x-960)*.03, y_-z*22), (x+(x-960)*.07, y_-z*38)], False), rgb('1c0c10'), 6, h=4, met=0) for x, y_ in ornek(P, 34)[1::2]]
_B7 = (('bk0', 300, 470, .84, 1, 41), ('bk1', 1650, 452, .86, -1, 42), ('bk2', 640, 400, .98, 1, 43), ('bk3', 1300, 396, 1.0, -1, 44), ('bk4', 968, 352, 1.22, 1, 45))
for i_, (k_, tn, sk_, st, bo, kf_, ks_, bs_) in enumerate((('bk0', 'c98f68', '3a2418', 'top', .5, '7a2a34', 'd9a441', lambda c: sarik(c, -4, -76, 100, 60, rgb('e4dac4'), rgb('7a2a34'), n=4, tepeh=30, tohum=41)), ('bk1', 'b67a52', '2a1a14', 'kisa', .6, '2f5a5e', 'c98a2e', lambda c: bork(c, False, rgb('efe6d2'), rgb('c9a24a'), 92, .98)), ('bk2', 'd8a67c', '5a3820', 'uzun', .5, '3f4f7a', 'a8322c', lambda c: bork(c, False, rgb('a8322c'), rgb('e8dcc0'), 92, 1.)), ('bk3', 'c08058', 'b8aa98', 'uzun', .6, '6a5a34', '2f6f74', lambda c: sarik(c, -4, -78, 108, 64, rgb('efe8d8'), rgb('2f6f74'), n=5, tepeh=34, tohum=44)), ('bk4', 'cc9068', '2c1c16', 'top', .75, '8a2230', 'd9a441', lambda c: bork(c, False, rgb('f2ead8'), rgb('d9a441'), 92, 1.02)))): KIM[k_] = dict(y=dict(sakal=rgb(sk_), sakalt=st, sboy=bo, biyik=1.1, ten=rgb(tn), en=1.0+.02*(i_ % 3), burun=1.0+.1*(i_ % 2), goz=.92, tohum=41+i_), bas=bs_, kaf=rgb(kf_), kusak=rgb(ks_), mat='kece', cap=ALTIN)
def b7(b, t):
    """Aşağıdan yukarı bakan göz: üstümüze eğilmiş beş yüz, anlaşılmayan sözler; sonra susup hepsi bize bakar."""
    q = T7(); H_ = kel('B07', 'Herkes'); su = sm(t, H_-.30, H_-.02); ge = sm(t, q, s_('B07')+.4); sa = 1-su; kx, ky = 7*math.sin(t*1.3), 6*math.sin(t*2.1); b.save(); kamera(b, 960+kx, 540+ky-26*sm(t, q, q+1.2), 1.02+.085*ge+.02*math.sin(t*2.1)*0)
    bas(b, 'b2gok', _b2_gok, pay=430); b.parca(daire(330, 250, 92), rgb('fff0c4'), 'atlas', 3, 40, 8); [igne(b, x, 760, 900, a, 13, (150, 140, 130), h=18, ip_=None) or b.parca(egri([(x+a*640-4, 180+y, 's'), (x+a*640+110+8*math.sin(t*3+x), 204+y), (x+a*640+4, 262+y, 's')]), c, 'atlas', 22, 12, 9) for x, a, y, c in ((120, .04, 20, rgb('a8402f')), (500, -.03, -40, rgb('c08a3a')), (1130, .03, -60, rgb('a8402f')), (1480, -.02, -20, rgb('c08a3a')), (1830, .03, 30, rgb('a8402f')))]
    for i, (k, x, y, s, yon, to) in enumerate(_B7):
        ko = konus(t, kel('B07', 'Etrafında')-.6+.17*i, H_-.25, 9.+i*1.3)*(.55+.45*math.sin(t*2.3+i*2.1) > .35); yb = (.55, .1, -.6, .7, -.35)[i]*math.sin(t*1.2+i)*sa; dy = 5*math.sin(t*1.5+i*1.3); b.save(); b.tasi(960, 1500); b.olc(1+.05*ge*(i == 4)); b.tasi(-960, -1500)
        yarim(b, k, x+10*math.sin(t*.8+i), y+dy+18*su*(i == 4), s, yon, (.05*math.sin(t*1.7+i)*sa+(.05, -.05, .04, -.04, 0)[i])*yon, uz=900, bak=(lerp(yb, ((960-x)/960)*.42*yon, su), lerp(.18, .62, max(su, .35))), kas=lerp(.35+.3*ko, .15, su), cat=lerp(.15, .55, su), agiz=.75*ko*sa, goz=lerp(1., 1.12, su)*kirp_goz(t, q+.9+.37*i, q+2.6+.21*i)); b.restore()
    # ağızlardan çıkan, okunmayan söz ipleri
    for i, (x0, x1, y, to, c) in enumerate(((90, 520, 196, 61, '7a2a34'), (1390, 1800, 172, 62, '2f5a5e'), (690, 1010, 92, 63, '8a2230'))):
        a = kel('B07', 'Etrafında')+.05+.42*i; u = sm(t, a, a+.95); c_ = sm(t, H_-.30+.06*i, H_+.10+.06*i)
        if u <= 0 or c_ >= 1: continue
        b.save(); b.tasi(-420*c_*(1 if i != 1 else -1), -160*c_); P = s_a.satir(x0, x1, y+6*math.sin(t*2+i), to, 1.25); n = max(1, int(len(P)*u+.99)); [b.ip(egri(q_, False), rgb(c), 10, 1-c_, 8, .6) for q_ in P[:n]]; b.restore()
    # kendi elleri: ipli
    y = 890+8*math.sin(t*1.9)-20*sm(t, q, q+.8); K = KIM['oglan']; tr = 2.4*math.sin(t*23)*(.4+.6*su)
    for z in (-1, 1): kol(b, [(960+z*520, 1330), (960+z*330, 1180), (960+z*70+tr, y)], 210, 128, kar(K['kaf'], SIYAH, .10), 'kece', 170, ten=K['y']['ten'], manset=kar(K['kaf'], SIYAH, .4), els=3.3, a=-1.57-z*.50)
    [b.kordon(egri([(960-170, y+58+22*j), (960, y+80+22*j), (960+170, y+58+22*j)], False), rgb('cdb486'), 19, h=10, met=0) for j in range(3)]; b.kordon(egri([(960, y+96), (1010, y+170), (1180, y+260)], False), rgb('cdb486'), 19, h=9, met=0); b.restore()
def sahne(t, S):
    b = Bez(S); A, K = T_nehir(), T_kos()
    if T7()-.26 < t < T7s()+.40:
        ic = T7() < t < T7s(); b7(b, t) if ic else b3(b, t); goz_kapagi(b, kapak_(t)); return b, (B7_L if ic else b3_isik(t)), None
    if t < A+.22:
        murekkep(b, t) if t < A+.22 else None; L = s_a.a5_isik(t); u = ln(t, A-.12, A+.22)
        if u > 0: g = Bez(S, saydam=True); b1(g, t); f = Bez(S); [f.koy([im], 0, 0, S) for im in ()]; b.koy(g.resim(), 0, 0, S, u)
        return b, harman(L, B1L, sm(t, T0()+.4, A+.2)), None
    if t < T_ip(): b1(b, t); yag = sm(t, A+.4, A+1.6); s_c_yag(b, t, yag); return b, B1L, None
    if t < T_uc()+1.75: b2(b, t, (lambda c: genc3(c, t)) if t > T_uc()+.2 else None); s_c_yag(b, t, 1-sm(t, T_ip(), T_ip()+.7)); return b, b2_isik(t), None
    if t < K-.28: b3(b, t); yele_gecis(b, t); return b, b3_isik(t), None
    if t < K+.12:
        b3(b, t); g = Bez(S, saydam=True); b6(g, t); u = ln(t, K-.28, K+.12); b.koy(g.resim(), 0, 0, S, u); yele_gecis(b, t); return b, harman(b3_isik(t), b6_isik(t), u), None
    b6(b, t); yele_gecis(b, t); return b, b6_isik(t), None
def s_c_yag(b, t, a):
    if a > .02: import s_c; s_c.yagmur_ip(b, t, .85*a, 90, 7)
kare = kareci(sahne)
def olay():
    f = [(T0()+.1, 'murekkep_akar', .5, 1.4), (T_nehir(), 'nehir', .5, 11.), (T_nehir()+.6, 'yagmur', .5, 10.5), (kel('B01', 'kıyısında'), 'nal_yavas', .4, 3.)]+[(kel('B01', 'Haçlı')+.15+d*1.25+.6, 'sirik_duser', .6, .5) for *_, d in BAN]+[(T_ip()+.2, 'ip_gerilir', .5, .8), (T_ip()+.6, 'ayak_kalabalik', .4, 2.6)]
    f += [(T_gun()+.25+.36*i, 'dugum_cozulur', .5, .4) for i in range(6)]+[(cek1(), 'ip_ceker', .7, .5), (cek2(), 'ip_ceker', .8, .5), (kel('B03', 'Sıra')-.05, 'ip_gerilir', .8, .5), (EL1, 'kumas_kalkar', .5, .5), (t_dus4(), 'ip_duser', .6, .7)]
    f += [(z_('B05')+q, 'kumas_konar', .45, .4) for _, q in DN]+[(z_('B05')+q+1.1, 'kumas_duser', .35, .4) for _, q in DN]+[(T_kos()-.6, 'yele', .4, .8), (T_kos(), 'nal_kosu', .6, 8.), (T_kos()+.2, 'ayak_kosu', .4, 7.5), (kel('B06', 'dönüp'), 'igne_iplik', .35, 2.)]; return f
