"""J02: Musa inanır. Evrenos gözü kapalı, ağır ağır evinin yolunu tutar; tepeyi aşınca bir gözünü açar. Yeninden bir güvercin çıkar, ayağında yeşil bir ip."""
from ortak import *
from yardim import *
from s_h import kf
from s_e1 import gen
K2 = lambda s, son=False: ykel('J02', s, son)
def T0(): return y0('J02')-1.0
def T_goz1(): return K2('yolladı', True)+.10
def T_sal(): return K2('haber')-.25
def _g(b): gok(b, 1400, -300, rgb('7fb0c4'), rgb('f1dfa8'), 32, None, 14, tohum=84, ton=.05); [bulut(b, x, y, s, rgb('f6efd8'), .8, tohum=i+840, ic=rgb('ffffff'), en=1.7, h=7) for i, (x, y, s) in enumerate(((300, 200, 1.), (1080, 130, 1.2), (1700, 280, .9)))]
def _u(b):
    for P, c1, c2, sd in (([(-60, 520), (500, 430), (1100, 500), (1800, 410), (2600, 500), (3060, 450)], '8fa06a', '7a8f5c', 131), ([(-60, 640), (700, 570), (1500, 640), (2300, 580), (3060, 640)], 'a4ac5e', '8d9a50', 132)): q = tepe(b, P, rgb(c1), h=5+3*(sd-131), kabH=20); tarla(b, q, P, sd, rgb(c1), rgb(c2), 13, 140, .85, .22)
    [agac(b, x, y, s, ZEYTIN, i+3) for i, (x, y, s) in enumerate(((420, 600, .7), (1240, 620, .8), (2050, 610, .7), (2600, 640, .9)))]
def _on(b):
    P = [(-60, 720), (600, 700), (1300, 716), (2100, 690), (3060, 716)]; q = tepe(b, P, rgb('b3a65a'), h=18, kabH=30); tarla(b, q, P, 133, rgb('b3a65a'), rgb('98964c'), 12, 170, .9, .2); b.parca(serit(ornek([(-80, 920), (700, 900), (1500, 916), (2300, 880), (3080, 890)], 40), 120), rgb('e2cf9e'), 'keten', 34, 14, 7); r = _r(845); [ot(b, r.uniform(0, 3000, 14), lambda x, i=i: 990+34*i+10*math.sin(x), .8+.16*i, rgb('7d8a3c'), i, cicek=(None, rgb('e8c25a'), rgb('d8604a'))[i % 3]) for i in range(4)]
    # ev: taş duvar, kiremit çatı, açık pencere
    b.save(); b.tasi(2230, 850); b.parca(dik(-250, -330, 250, 10, 6), rgb('efe3c6'), 'keten', 30, 26, 12, dokuH=.45); [b.dikis(yol([(-250, y), (250, y)]), rgb('b9a47c'), 26, 9, 3) for y in (-270, -210, -150, -90, -30)]; b.parca(egri([(-300, -318, 's'), (-190, -460, 's'), (190, -460, 's'), (300, -318, 's')]), rgb('b0492e'), 'kadife', 44, 26, 18); [b.kivrim([(-190+42*i, -452), (-250+56*i, -324)], 14, 8) for i in range(10)]; K_ = egri([(-60, 10, 's'), (-60, -170), (0, -214, 's'), (60, -170), (60, 10, 's')]); b.parca(K_, rgb('6a4426'), 'iplik', 40, 14, 10, aci=1.57); b.kordon(K_, rgb('8a5a30'), 9)
    for x in (-160, 160): P = dik(x-42, -236, x+42, -138, 5); b.parca(P, rgb('4a5a6a'), 'atlas', 20, 10, -8); b.kordon(P, rgb('6a4426'), 11, h=7, met=0)
    b.restore(); agac(b, 2580, 880, 1.5, ZEYTIN, 8)
def kus(b, x, y, s, yon, a, cirp, ip=True):
    """Kumaş güvercin; ayağında yeşil iplik."""
    b.save(); b.tasi(x, y); b.olc(s*yon, s); b.don(a); W_ = rgb('f4efe4'); G_ = rgb('b8bcc8'); c = math.sin(cirp)
    b.parca(egri([(-58, 0), (-120, -14, 's'), (-134, 8, 's'), (-120, 26, 's'), (-56, 18)]), G_, 'atlas', 60, 10, 8); p2 = egri([(-10, -10), (-46, -40-70*c), (-96, -70-90*c, 's'), (-40, -20-30*c), (30, -4)]); b.parca(p2, G_, 'atlas', 56, 14, 10); b.parca(egri([(-66, 4), (-30, -26), (20, -30), (56, -46), (80, -42), (90, -28), (78, -14), (60, 6), (20, 30), (-30, 28)]), W_, 'atlas', 70, 22, 18)
    b.parca(egri([(88, -34), (108, -28, 's'), (88, -22)]), rgb('d98a3a'), 'atlas', 80, 4, 4); b.parca(daire(74, -32, 4.5), SIYAH, 'atlas', 86, 3, 3); b.parca(egri([(24, -14), (-6, -60-86*c), (-62, -92-110*c, 's'), (-58, -56-60*c), (-40, -20-20*c), (-14, 6)]), kar(W_, G_, .15), 'atlas', 90, 20, 14)
    if ip: b.parca(serit(ornek([(10, 26), (4, 44), (-20, 56), (-60, 50+8*c), (-96, 66-8*c)], 18), 10), MEH, 'atlas', 84, 5, 5); b.parca(egri([(0, 34), (22, 30), (26, 44), (4, 48)]), rgb('f3e6c4'), 'keten', 92, 6, 5)
    b.restore()
def atx(t): T = T0(); return kf(t, (T-.6, (520,)), (T_goz1()-.2, (980,)), (T_goz1()+1.1, (1230,)), (K2('varınca'), (1800,)), (K2('varınca')+.6, (1850,)))[0]
def yol_e(b, t):
    T, g, s_, v = T0(), T_goz1(), T_sal(), K2('varınca'); x = atx(t); vx = max(0., min(1., (atx(t+.05)-atx(t-.05))/.1/260.)); cx, cy, z = kf(t, (T-.3, (960, 620, 1.05)), (g-.7, (930, 600, 1.10)), (g, (x+70, 520, 2.15)), (g+.9, (x+80, 516, 2.25)), (v, (1900, 600, 1.12)), (s_, (1890, 560, 1.50)), (s_+1.3, (2060, 400, 1.30)), (y1('J02')+1.3, (2300, 240, 1.42)))
    b.save(); b.tasi((560-cx)*.04, (600-cy)*.12); bas(b, 'evgok', _g, pay=200); b.restore(); b.save(); kamera(b, cx*.45+300, lerp(600, cy, .4), 1+(z-1)*.4); gen(b, 'evuz', _u, 3100, 1200, .7, -200, 0); b.restore(); b.save(); kamera(b, cx, cy, z); gen(b, 'evon', _on, 3100, 1200, .8, -200, 0) if False else gen(b, 'evon', _on, 3100, 1200, .8, 0, 0)
    a1, a2 = sm(t, g, g+.16), sm(t, g+.62, g+.8); kap = kirp_goz(t, s_+.9); gu = sm(t, g+.4, g+.9); el = sm(t, s_-.8, s_-.2); f = t*6.6; hop = 4*abs(math.sin(f))*vx
    atli(b, 'evrenos', x, 910, .98, 1, f, vx, 0., at_=dict(col=KIR, yele=rgb('6a625e'), ortu=rgb('4b5a50'), boyun=.05), ifade=dict(goz=.05+.92*a2*kap, bak=(.75, -.1-.5*sm(t, s_, s_+.5)), kas=.1+.6*a1, gul=2.6*gu, agiz=.05*gu, cat=-.2*a1), bin=dict(kol_=((34, lerp(40, -20, el)), (lerp(80, 104, el), lerp(34, -104, el)))), t=t)
    if 0 < a1 and a2 < 1: goz_tek(b, x, 910-hop, a1)
    # güvercin
    if t > s_-.80:                                                                       # avucunda açılır, elle birlikte yükselir
        u = ln(t, s_, s_+2.3); hx, hy = x+112, 910-560; X, Y = hx+900*u**1.35, hy-30-620*u**1.1-24*math.sin(u*9); e_ = 1-el; X -= 6*e_; Y += 200*e_; kus(b, X, Y, (.62+.5*u)*max(.05, sm(el, .02, .45)), 1, -.42*sm(u, 0, .1), t*(9 if u <= 0 else 21), True)
    b.restore()
def goz_tek(b, x, y, a):
    """Yalnız öndeki göz açılır: muzip."""
    O = GOZ_YER; X, Y_ = x+O[0], y+O[1]; b.save(); b.tasi(X, Y_); b.olc(.82); X = Y_ = 0; q = daire(X, Y_, 8.6, 6.6*a); b.parca(q, rgb('f8f4ea'), 'atlas', 128, 4, 3); b.save(); b.kirp(q); b.parca(daire(X+3.2, Y_-.4, 4.4), rgb('3a2a1c'), 'atlas', 134, 3, 3); b.parca(daire(X+4.6, Y_-2, 1.4), FIL, 'atlas', 140, 1, 1); b.restore(); b.ip(egri([(X-9.6, Y_+.6), (X-4, Y_-6.4*a), (X+4, Y_-6.8*a), (X+10, Y_+.4)], False), SIYAH, 2.4, 1., 3); b.restore()
GOZ_YER = (15.6, -453.5)
E_L = isik_((.44, -.68, .58), (1.28, 1.10, .82), (.36, .37, .40), (.14, .12, .06), [], (1500, 200, 1600, ((255, 244, 200), (236, 222, 166), (140, 176, 190)), (0, .42, 1), .7), 1.02, ruz=.4)
def sahne(t, S): b = Bez(S); yol_e(b, t); return b, E_L, None
kare = kareci(sahne)
