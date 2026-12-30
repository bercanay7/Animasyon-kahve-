"""J17: Mehmed iki kere gelir, iki kere döner. Üçüncüde Musa'nın yanındaki boş yerler (teyelli atlılar) karşı sırada, kendi renkleriyle durur."""
from ortak import *
from yardim import *
from beyler_ import *
from s_h import kf
from s_e1 import gen
K7 = lambda s, son=False: ykel('J17', s, son)
def T0(): return y0('J17')-1.4
def V1(): return K7('kere')+.02
def V2(): return K7('iki kere yenilip')+.42
def T3(): return K7('1413')+.35
def _g(b): gok(b, 1500, -340, rgb('86b4c0'), rgb('f3dfa6'), 34, None, 14, tohum=171, ton=.05); [bulut(b, x, y, s, rgb('f7efda'), .85, tohum=i+1710, ic=rgb('ffffff'), en=1.8, h=7) for i, (x, y, s) in enumerate(((260, 170, 1.1), (1020, 250, .8), (1700, 150, 1.2)))]
def _u(b):
    for P, c1, c2, sd in (([(-60, 420), (700, 330), (1500, 410), (2500, 320), (3400, 400), (4260, 340)], '8c9db0', '7f91a6', 151), ([(-60, 560), (900, 470), (1900, 560), (2900, 480), (4260, 550)], '93a26c', '7c8f5e', 152), ([(-60, 680), (1000, 620), (2100, 690), (3200, 620), (4260, 680)], 'a8b062', '919e54', 153)): q = tepe(b, P, rgb(c1), h=4+3*(sd-151), kabH=20); tarla(b, q, P, sd, rgb(c1), rgb(c2), 13, 150, .85, .22)
    [agac(b, x, y, s, ZEYTIN, i+3) for i, (x, y, s) in enumerate(((520, 520, .6), (1660, 560, .7), (2700, 500, .6), (3600, 540, .8)))]
def _on(b):
    P = [(-60, 700), (1000, 676), (2100, 700), (3200, 670), (4260, 700)]; q = tepe(b, P, rgb('b6a95c'), h=17, kabH=30); tarla(b, q, P, 154, rgb('b6a95c'), rgb('9d9a4e'), 11, 180, .9, .18); r = _r(1722); [ot(b, r.uniform(0, 4200, 18), lambda x, i=i: 1006+26*i+8*math.sin(x), .8+.16*i, rgb('7d8a3c'), i, cicek=(None, rgb('e8c25a'), rgb('f2eee0'))[i % 3]) for i in range(4)]
KAC = [('bey0', 0, 0), ('bey2', 250, 26), ('bey3', 500, -4), ('evrenos', 770, 22), ('bey4', 1040, 0), ('bey5', 1290, 26)]
def mx_(t):
    a, b_, e = V1(), V2(), T3(); L = lambda T, d, u: (1360+(1-u)*0)
    return kf(t, (T0()-.2, (3300,)), (a, (1330,)), (a+.30, (1400,)), (a+.95, (2500,)), (b_-.62, (2500,)), (b_, (1230,)), (b_+.34, (1330,)), (b_+1.35, (2900,)), (e, (2900,)), (K7('geldi', True) if False else K7('üçüncü')+1.0, (1840,)), (y1('J17')+2., (1800,)))[0]
def uc(b, t):
    a, c, e = V1(), V2(), T3(); f = t*9.; kc = K7("Musa'dan")-.45; cx, cy, z = kf(t, (T0()-.2, (900, 600, .96)), (a-.3, (1060, 640, 1.12)), (a+.9, (1040, 620, 1.04)), (c-.2, (1040, 640, 1.16)), (c+1.0, (900, 610, 1.0)), (e+.15, (430, 590, 1.0)), (K7('üçüncü')+.1, (520, 590, .98)), (K7('üçüncü')+1.0, (1230, 590, .92)), (kc, (1420, 590, .98)), (kc+.65, (2330, 610, 1.50)), (y1('J17')-.5, (2840, 610, 1.56)), (y1('J17')+.25, (2990, 560, 1.62)), (y1('J17')+1.5, (3010, 556, 1.68)))
    b.save(); b.tasi((960-cx)*.05, (600-cy)*.1); bas(b, 'ucgok', _g, pay=220); b.restore(); b.save(); kamera(b, 960+(cx-960)*.42, lerp(600, cy, .4), 1+(z-1)*.4); gen(b, 'ucuz', _u, 4200, 1200, .6, -400, 0); b.restore(); b.save(); kamera(b, cx, cy, z); gen(b, 'ucon', _on, 4200, 1200, .7, -300, 0)
    mx = mx_(t); dv = (mx_(t+.04)-mx_(t-.04))/.08; vv = min(1., abs(dv)/900.); don_ = (a+.12 < t < a+1.05) or (c+.14 < t < c+1.6); mv = 1 if don_ else -1; car = max(math.sin(math.pi*ln(t, a-.10, a+.42)), math.sin(math.pi*ln(t, c-.10, c+.46)))
    # Musa tarafı: iki sarı atlı, gerisi teyelli boşluk
    m = kf(t, (T0(), (760,)), (a-.55, (760,)), (a, (960,)), (a+.9, (800,)), (c-.5, (780,)), (c, (900,)), (c+1., (740,)), (e+1., (700,)))[0]; mv2 = min(1., abs(kf(t+.04, (T0(), (760,)), (a-.55, (760,)), (a, (960,)), (a+.9, (800,)), (c-.5, (780,)), (c, (900,)), (c+1., (740,)), (e+1., (700,)))[0]-m)/20.)
    for i in range(5): u = sm(t, e-.2+.12*i, e+.35+.12*i); bos_atli(b, m-620-235*i, 872+26*(i % 2), .72, 1, u)
    [er(b, m-210-150*i, 884+22*i, .64, 1, f+i*1.9, mv2, MUS, i+70, t, max(.08, mv2), mizrakli=True) for i in range(2)]
    atli(b, 'musa', m, 944, .84, 1, f, max(.08, mv2), mv2, sah=.38*car, at_=dict(col=DORU, ortu=rgb('7a4a1c')), ifade=dict(cat=.8, bak=(.85, 0), goz=1.*kirp_goz(t, e+1.4)), bin=dict(pelerin=rgb('c98f1e'), ruz=.2+.8*mv2, dizgin=False, uzak=((24, 49), (87, 56)), elde=lambda q, p: dikis5(q, (-34+30*.45, -130+54*.45), (-34+30*1.05, -130+54*1.05), 24), kol_=((30, 54), (96.5, 56.4))), t=t)
    # Mehmed tarafı
    uc_ = t > e-.1; [er(b, mx+(230+150*i), 880+20*(i % 3), .62+.03*(i % 3), mv, f+i*1.7, vv, MEH, i+60, t, max(.08, vv), mizrakli=True) for i in ((1, 0) if not uc_ else (1, 0))]
    if uc_:
        for ad, dx, dy in KAC[::-1]: s = .80; X = mx+640+dx; g = ad == 'evrenos'; bk = t > K7('kaçanlar')+.2; atli(b, ad, X, 916+dy, s, -1, f+dx*.01, max(.08, vv), vv, at_=dict(col=(KIR, DORU, YAGIZ, rgb('9a6a44'))[dx//250 % 4], ortu=kar(KIM[ad]['kaf'], SIYAH, .25)), ifade=dict(bak=(.8, 0) if not g else (.75, .1), goz=1.*kirp_goz(t, K7('vardı')+.15), kas=.2, gul=2.4*g), bin=dict(pelerin=kar(KIM[ad]['kaf'], SIYAH, .15), ruz=.2+.5*vv, kol_=((30, 44), (96, 24))), t=t)
    atli(b, 'mehmed', mx, 950, .84, mv, f+1, max(.08, vv), vv, sah=.42*car, at_=dict(col=KIR, yele=rgb('5a5058'), ortu=rgb('24583a')), ifade=dict(bak=(.8, 0), cat=.35), bin=dict(pelerin=rgb('2b6238'), ruz=.2+.7*vv, kol_=((30, 40), (96, 20))), t=t)
    for q in (a, c):
        u = ln(t, q-.16, q+.95)
        if 0 < u < 1: g = math.sin(math.pi*u)**.6; [bulut(b, (m+mx)/2-40+(i-3)*92+70*(u-.5)*(i-3), 960-(i % 3)*84-60*u, (.50+.2*((i*.618) % 1))*(.5+.5*g), kar(rgb('b89a62'), rgb('dcc79a'), (i*.37) % 1), min(1, g*1.1), 'kece', tohum=i+360, ic=rgb('eedcb4'), h=120, n=6) for i in range(7)]
    b.restore()
L1 = isik_((.36, -.76, .56), (1.30, 1.06, .74), (.35, .34, .38), (.15, .11, .05), [], (1400, 200, 1600, ((255, 240, 190), (240, 206, 140), (150, 170, 176)), (0, .42, 1), .7), 1.02, ruz=.5)
L2 = isik_((.30, -.74, .58), (1.02, 1.02, 1.04), (.36, .39, .46), (.10, .10, .10), [], (1200, 200, 1600, ((236, 238, 236), (200, 208, 210), (120, 138, 156)), (0, .42, 1), .5), 1.02, ruz=.7)
L3 = isik_((.20, -.84, .54), (1.42, 1.22, .86), (.36, .36, .38), (.17, .13, .06), [], (1100, 120, 1600, ((255, 248, 210), (250, 224, 150), (150, 190, 200)), (0, .4, 1), .8), 1.0, ruz=.3)
def isik_u(t): return harman(harman(L1, L2, sm(t, V1()+.4, V2()-.3)), L3, sm(t, V2()+.7, T3()+.2))
def sahne(t, S): b = Bez(S); uc(b, t); return b, isik_u(t), None
kare = kareci(sahne)
