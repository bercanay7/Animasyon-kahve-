"""Saray kapısı. Filmde aynı kadraj dört kez: yüzüne kapanır, karda kapalı durur, atlara aralanır, 'Gel'de açılır."""
from ortak import *
from yuz import KISI
from kisi import GIY
from yuz import isikver, isikkes
KX0, KX1, KY0, KY1 = 640, 1280, 96, 930                                                   # kapı açıklığı
GOK1, GOK2 = rgb('b9d3d6'), rgb('f3e6c4')
KISI['ulak'] = dict(KISI['kapici'], sakal='yok', biyik=1., sac=rgb('3a2618'), tel=MUREKKEP, renk=CAGLA, burun=2, en=4); GIY['ulak'] = (rgb('8a6a4a'), None, KUM, None, LACIVERT)
KISI['seyis'] = dict(KISI['kapici'], sakal='yok', biyik=1., renk=GOK, en=-2, burun=6); GIY['seyis'] = (rgb('7a8a5c'), lambda: nokta(KUM), KUM, None, NAR)
def _tas(b, r, x0, x1, y0, y1, h=62, w=(100, 200), c=SEPYA, a=.34):
    """Kesme taş örgüsü."""
    y = y0
    while y < y1-8:
        b.hat(firca([(x0, y), ((x0+x1)/2, y+float(r.uniform(-3, 3))), (x1, y)], 3, n=60, uc=(.6, .6), us=.1), c, a); x = x0+float(r.uniform(20, 140))
        while x < x1-10: b.hat(firca([(x, y+2), (x+float(r.uniform(-3, 3)), min(y1, y+h)-2)], 3, uc=(.7, .7), us=.1), c, a); (b.yika(dik(x, y+3, min(x1, x+float(r.uniform(60, 150))), min(y1, y+h)-3, 4), c, .10, 5) if r.random() < .3 else None); x += float(r.uniform(*w))
        y += h
def _yarim(x0, x1, y0, y1, t, n):
    """Kaş kemerin sol yayı, tepeden üzengiye n nokta."""
    w = x1-x0; h = w*t; return ornek([(x0, y0+h), (x0+w*.10, y0+h*.45), (x0+w*.34, y0+h*.16), ((x0+x1)/2, y0)], n)
def _almasik(b, D, I, y1):
    """Kemerin taşları: bir kırmızı, bir ak. D: dış, I: iç (x0,x1,y0,t)."""
    n = 9; xm = (D[0]+D[1])/2
    for yn in (0, 1):
        A = _yarim(D[0], D[1], D[2], y1, D[3], n*6+1); B = _yarim(I[0], I[1], I[2], y1, I[3], n*6+1)
        if yn: A = A.copy(); B = B.copy(); A[:, 0] = 2*xm-A[:, 0]; B[:, 0] = 2*xm-B[:, 0]
        for i in range(n): q = egri([(*A[6*i+j],)+(('s',) if j in (0, 6) else ()) for j in range(0, 7, 2)]+[(*B[6*i+j],)+(('s',) if j in (0, 6) else ()) for j in range(6, -1, -2)]); b.boya(q, rgb('c4553c') if i % 2 else rgb('f5ecd8')); b.tel(q, MUREKKEP, 2.6, .85)
        ya, yb = A[0][1], y1; m = 7
        for i in range(m): u0, u1 = lerp(ya, yb, i/m), lerp(ya, yb, (i+1)/m); q = egri([(A[0][0], u0, 's'), (B[0][0], u0, 's'), (B[0][0], u1, 's'), (A[0][0], u1, 's')]); b.boya(q, rgb('f5ecd8') if i % 2 else rgb('c4553c')); b.tel(q, MUREKKEP, 2.6, .85)
def _kar_ust(b, P, k=20, tohum=1):
    """Bir kenarın üstüne yığılmış kar."""
    r = rg(720, tohum); Q = ornek(P, max(8, int(abs(P[-1][0]-P[0][0])/34))); ust = [(float(q[0]), float(q[1])-k*float(r.uniform(.6, 1.15))) for q in Q]; p = egri([(float(Q[0][0])-6, float(Q[0][1])+3)]+ust+[(float(Q[-1][0])+6, float(Q[-1][1])+3)]+[(float(q[0]), float(q[1])+5+k*.35*float(r.random())) for q in Q[::-1]]); b.boya(p, AK); b.yika(p, rgb('8fa3c0'), .16, 4); b.kontur(p, 3., rgb('6d7f9c'), en=60)
def cinar(b, x, y, s=1., kis=False):
    """Kapının yanındaki çınar: yazın yapraklı, kışın çıplak."""
    b.save(); b.tasi(x, y); b.olc(s); r = rg(715); G = rgb('8a6a4c'); b.yika(daire(30, 6, 190, 24), SEPYA, .5, 14)
    dal = [([(0, 0), (-14, -220), (10, -420), (-20, -640)], 96), ([(4, -330), (110, -470), (240, -560), (330, -700)], 52), ([(0, -300), (-120, -430), (-250, -500), (-330, -640)], 50), ([(6, -470), (70, -640), (60, -780), (110, -900)], 40), ([(-10, -520), (-110, -660), (-130, -800), (-210, -900)], 38), ([(200, -540), (300, -560), (400, -560)], 22), ([(-210, -480), (-320, -480), (-420, -520)], 22)]
    for P, w in dal: b.hat(firca(P, w+10, uc=(1, .25), us=.5), MUREKKEP); b.hat(firca(P, w, uc=(1, .25), us=.5), G)
    [b.yika(daire(float(a), float(c), float(e), float(e)*.7), rgb('e9dcc0') if 0 else SEPYA, .35, 3) for a, c, e in zip(r.uniform(-34, 34, 22), r.uniform(-420, -20, 22), r.uniform(6, 15, 22))]
    if kis:
        for P, w in dal[1:]: Q = ornek(P, 14); _kar_ust(b, [(float(q[0]), float(q[1])-w*.34*(1-.6*i/13)) for i, q in enumerate(Q[3:])], 11, int(w))
        for P, w in dal[1:]:
            Q = ornek(P, 9); [(lambda X, Y, dx, h: (b.hat(firca([(X, Y), (X+dx*.4, Y-h*.5), (X+dx, Y-h)], 8, uc=(1, .1)), MUREKKEP), b.hat(firca([(X+dx*.5, Y-h*.55), (X+dx*.5+h*.3, Y-h*.9)], 5, uc=(1, .1)), MUREKKEP)))(float(Q[i][0]), float(Q[i][1]), float(r.uniform(-90, 90)), float(r.uniform(70, 170))) for i in range(3, 9)]
    else:
        K = [(-330, -660, 150), (-430, -540, 110), (330, -710, 150), (420, -570, 110), (110, -900, 150), (-210, -910, 150), (-60, -780, 170), (200, -600, 130), (-190, -560, 120), (60, -640, 130)]
        for i, (a, c, e) in enumerate(K): th = np.linspace(0, 6.283, 22)[:-1]; q = egri([(a+e*(1+.10*math.sin(5*h+i))*math.cos(h), c+e*.78*(1+.12*math.sin(6*h+2*i))*math.sin(h)) for h in th]); b.boya(q, kar(ZUMRUT, CAGLA, (.15, .4, .3)[i % 3])); b.save(); b.kirp(q); b.yika(daire(a+10, c+e*.5, e, e*.5), MUREKKEP, .35, 20); [(lambda X, Y: [b.hat(firca([(X, Y), (X+13*math.cos(g), Y+13*math.sin(g))], 7, uc=(.6, .2)), rgb('dfe8a8') if j % 3 else rgb('2f5a44'), .8) for g in (-2.4, -1.57, -.7)])(a+float(r.uniform(-e, e)), c+float(r.uniform(-e*.7, e*.7))) for j in range(20)]; b.restore(); b.kontur(q, 4.6, en=70)
    b.restore()
def _kapi(b, kis=False):
    r = rg(701); d = dik(-900, -1300, 2900, 500); b.boya(d, rgb('9fb0c4') if kis else GOK1, ton=(0, -1100, 0, 0, rgb('e6e6e2') if kis else rgb('f6e6bd')))
    [bulut_(b, *q, c=rgb('dfe3e6') if kis else AK, cc=rgb('7f90aa') if kis else GOK) for q in ((260, -760, 1.5), (1900, -640, 1.2), (1180, -900, 1.1))]
    saray(b, 2050, -150, 1.35, pencere=rgb('ffe7b0')); saray(b, -160, -140, 1.15, pencere=rgb('ffe7b0')); [servi(b, x, -140, h, c=kar(ZUMRUT, rgb('5a6a78'), .5) if kis else ZUMRUT) for x, h in ((320, 330), (236, 240), (1640, 300), (1716, 210), (2480, 320))]
    s = dik(-900, -170, 2900, 940); b.boya(s, rgb('efcfae'), ton=(0, -170, 0, 940, rgb('dcb68a'))); _tas(b, r, -900, 2900, -150, 934)                                  # sur
    for x in range(-892, 2900, 92): q = egri([(x, -166, 's'), (x, -222, 's'), (x+33, -270, 's'), (x+66, -222, 's'), (x+66, -166, 's')]); b.boya(q, rgb('efcfae')); b.yika(dik(x, -226, x+16, -166), SEPYA, .35, 5); b.kontur(q, 4.4, en=40)
    b.kontur(dik(-900, -168, 2900, 1100), 5, en=200); q = dik(-900, -120, 2900, -84); b.boya(q, LACIVERT); b.desen(q, bulut(), 0, -120, .55); b.kontur(q, 3.6, en=140)
    b.yika(dik(300, -170, 424, 940), SEPYA, .5, 34); b.yika(dik(1496, -170, 1640, 940), SEPYA, .6, 40)
    t = dik(420, -600, 1500, 940); b.boya(t, rgb('f4ead2'), ton=(0, -600, 0, 940, rgb('e4d4b0'))); _tas(b, r, 420, 1500, -560, 934, 70, (120, 220), a=.26); b.kontur(t, 6, en=120)                          # taç kapı
    for q in (dik(446, -470, 536, 936), dik(1384, -470, 1474, 936), dik(446, -566, 1474, -470)): b.boya(q, rgb('2f5f86')); b.desen(q, bulut(), 446, -566, .95); b.altin(q, .9, 5); b.kontur(q, 4.4, en=100)
    k = dik(578, -438, 1342, -262, 16); b.boya(k, rgb('1f5a4c')); b.altin(k, 1., 9); b.kontur(k, 4.6, en=80); b.altin(dik(594, -422, 1326, -278, 10), .8, 3)                                                                       # kitabe
    z = dik(560, -236, 1360, 936); b.boya(z, rgb('efe2c4')); b.desen(z, altigen(rgb('8fb3bd'), rgb('f2ecdd'), LAL), 560, -236, 1.05, a=.85); b.kontur(z, 4.6, en=90); _almasik(b, (566, 1354, -34, .52), (KX0, KX1, KY0, .5), 936)
    g = egri([(KX0, 936, 's'), (KX0, KY0+320, 's')]+[(float(x), float(y)) for x, y in _yarim(KX0, KX1, KY0, KY1, .5, 12)[1:-1]]+[(960, KY0, 's')]+[(1920-float(x), float(y)) for x, y in _yarim(KX0, KX1, KY0, KY1, .5, 12)[1:-1][::-1]]+[(KX1, KY0+320, 's'), (KX1, 936, 's')]); b.kontur(g, 7, en=120); b.altin(daire(960, -98, 30)); b.kontur(daire(960, -98, 30), 4.4)
    cinar(b, 60, 990, 1.06, kis)
    sa = egri([(372, -590, 's'), (430, -690, 's'), (1490, -690, 's'), (1548, -590, 's')]); b.boya(sa, rgb('6f8fa8')); [kivrim(b, [(440+44*i, -688), (404+47.4*i, -592)], 2.6, a=.5) for i in range(1, 24)]; b.kontur(sa, 5.4, en=100); b.hat(firca([(364, -588), (960, -582), (1556, -588)], 15, uc=(.9, .9), us=.1, n=60), SEPYA)     # kurşun saçak
    e = dik(1600, -96, 1900, 164); b.yika(dik(1610, -60, 1950, 230), SEPYA, .55, 22); b.boya(e, rgb('7c5234')); b.kontur(e, 5, en=60); c = egri([(1572, -96, 's'), (1620, -166, 's'), (1880, -166, 's'), (1928, -96, 's')]); b.boya(c, rgb('6f8fa8')); b.kontur(c, 5, en=60); [(b.boya(q, rgb('6a452b')), b.kontur(q, 4, en=40)) for q in (egri([(x, 164, 's'), (x+34, 164, 's'), (x+30, 196), (x+4, 236, 's')]) for x in (1616, 1732, 1850))]    # cumba
    y = dik(-900, 934, 2900, 1500); b.boya(y, rgb('eef0ee') if kis else rgb('dccaa0'), ton=(0, 934, 0, 1240, rgb('cfd8e2') if kis else rgb('c6af80'))); b.kontur(dik(-900, 932, 2900, 1700), 5, en=160)
    if not kis: [b.tel(daire(float(x), float(v), 30+.20*(float(v)-934), 8+.07*(float(v)-934)), SEPYA, 2.4, .32) for x, v in zip(r.uniform(-800, 2800, 190), r.uniform(950, 1400, 190))]
    else:
        [_kar_ust(b, [(x, -222), (x+33, -272), (x+66, -222)], 12, x) for x in range(-892, 2900, 92)]; _kar_ust(b, [(430, -690), (960, -694), (1490, -690)], 34, 2); _kar_ust(b, [(372, -588), (700, -586)], 10, 3); _kar_ust(b, [(1620, -166), (1880, -166)], 26, 4); _kar_ust(b, [(560, -236), (960, -236), (1360, -236)], 13, 5); _kar_ust(b, [(-900, -120), (420, -120)], 9, 6); _kar_ust(b, [(1500, -120), (2900, -120)], 9, 7)
        for i in range(9): x = float(r.uniform(-700, 2700)); b.yika(egri([(x-260, 960), (x, 950+20*i), (x+300, 970+18*i), (x, 990+24*i)]), rgb('8fa3c0'), .28, 14)
        p = egri([(600, 940), (700, 916), (960, 908), (1220, 916), (1330, 942), (960, 962)]); b.boya(p, AK); b.yika(egri([(600, 940), (960, 930), (1330, 942), (960, 964)]), rgb('8fa3c0'), .4, 8)                             # kapıya yığılmış kar
def _bahce(b):
    """Kapının ardı: servili yol, sonunda köşk."""
    b.boya(tum(), rgb('f7dc98'), ton=('r', 960, 470, 620, rgb('fff3cf'))); b.altin(dik(400, -100, 1520, 500), .85); dag(b, 71, 470, 30, rgb('dfcf9a'), rgb('f3e6bd'), 900, .4); y = dik(500, 560, 1420, 1000); b.boya(y, rgb('b9c98a'), ton=(0, 560, 0, 940, rgb('93b06a')))
    q = egri([(934, 566, 's'), (986, 566, 's'), (1180, 1000, 's'), (740, 1000, 's')]); b.boya(q, rgb('fff0c9')); b.kontur(q, 3.6, en=60)
    k = dik(876, 486, 1044, 568); b.boya(k, rgb('f5ecd8')); [b.boya(kemer(x, x+36, 502, 566, .6), c_) for x, c_ in ((886, rgb('8a5a52')), (942, LAL), (998, rgb('8a5a52')))]; b.kontur(k, 3.2, en=40); c = egri([(858, 488, 's'), (900, 452), (960, 424, 's'), (1020, 452), (1062, 488, 's')]); b.boya(c, rgb('6f8fa8')); b.kontur(c, 3.4, en=40); b.altin(daire(960, 418, 6))
    for i in range(5): u = (i/4)**1.5; s = lerp(.34, 1.45, u); [servi(b, 960+yn*lerp(78, 330, u), lerp(580, 930, u), 230*s) for yn in (-1, 1)]
    r = rg(71); [ot_(b, 960+yn*float(r.uniform(140, 420)), float(r.uniform(700, 930)), .9, r) for _ in range(26) for yn in (-1, 1)]
def kanat(b, x0, x1, y0, y1, ac, yon):
    """Ahşap kapı kanadı; ac 1: içeri açılmış."""
    w = (x1-x0)*(1-.86*ac); xa = x0 if yon > 0 else x1; X = lambda u: xa+w*u*yon; k = 46*ac; Y = lambda u, y: y+(k if y < (y0+y1)/2 else -k*.35)*u; p = egri([(X(0), y0, 's'), (X(1), Y(1, y0), 's'), (X(1), Y(1, y1), 's'), (X(0), y1, 's')]); b.boya(p, rgb('8a5a36')); b.save(); b.kirp(p); b.yika(p, SEPYA, .25+.35*ac)
    n = max(4, round((y1-y0)/185))
    for j in range(n):
        h = (y1-y0)/n; ya = y0+h*j+18; yb = y0+h*(j+1)-18; q = egri([(X(.12), Y(.12, ya), 's'), (X(.88), Y(.88, ya), 's'), (X(.88), Y(.88, yb), 's'), (X(.12), Y(.12, yb), 's')]); b.boya(q, rgb('a8743c')); b.kontur(q, 4); m = egri([(X(.5), ya+10, 's'), (X(.8), (ya+yb)/2, 's'), (X(.5), yb-10, 's'), (X(.2), (ya+yb)/2, 's')]); b.boya(m, rgb('c48a4e')); b.kontur(m, 3.4); b.altin(daire(X(.5), (ya+yb)/2, 9*(1-.6*ac), 9))
    b.restore(); b.kontur(p, 7, en=90); hx, hy = X(.86), y0+(y1-y0)*.40; b.altin(daire(hx, hy, 15*(1-.6*ac), 15)); b.tel(daire(hx, hy+26, 20*(1-.6*ac), 26), HARDAL, 7); b.tel(daire(hx, hy, 15*(1-.6*ac), 15), MUREKKEP, 3)
def _ekran(b, p, c, a, y0, y1, blur=10.): b.C.drawPath(p, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, y0), (0, y1)], [renk(c, a), renk(c, 0)]), BlendMode=skia.BlendMode.kScreen, MaskFilter=bul(blur)))
def kapi(b, t, ac, kis=0, ic=None, renk_i=rgb('ffe2a0'), golge=.50, ton=rgb('4650a4'), pen=0., hur=0., kit=0., on=None, kisi_=None, cik=None):
    """Kapının bütünü. ac: kanatlar · ic(b): bahçede duran · on(b): eşikten içeri giren (sağ kanadın ardına girer) · cik(b): dışarı çıkan (sol kanadın ardından) · kisi_(b): önde duran · pen: cumbanın ışığı · hur: kafesin ardındaki gölge · kit: kitabenin parıltısı."""
    levha(b, 'kapik' if kis else 'kapi', (lambda q: _kapi(q, True)) if kis else _kapi, 3360, 2260, -720, -1000, 1.); a = kemer(KX0, KX1, KY0, KY1, .5); b.save(); b.kirp(a)
    if ac > .005: levha(b, 'bahce', _bahce, 800, 920, 560, 60, 1.); (ic(b) if ic else None)
    else: b.boya(a, rgb('3a2618'))
    kanat(b, KX0, 960, KY0-4, KY1, ac, 1); kanat(b, 960, KX1, KY0-4, KY1, ac, -1); b.restore(); b.kontur(a, 6, en=110)
    if on: b.save(); b.kirp(dik(-900, -1300, KX1-320*(1-.86*ac)+4, 1500)); on(b); b.restore()
    if cik: b.save(); b.kirp(dik(KX0+320*(1-.86*ac)-4, -1300, 2700, 1500)); cik(b); b.restore()
    if kis: q = egri([(606, 944), (680, 902), (800, 914), (960, 898), (1110, 912), (1240, 900), (1326, 944), (960, 966)]); b.boya(q, AK); b.yika(egri([(606, 944), (760, 930), (960, 922), (1180, 932), (1326, 944), (960, 968)]), rgb('8fa3c0'), .35, 8); b.hat(firca([(606, 944), (680, 902), (800, 914), (960, 898), (1110, 912), (1240, 900), (1326, 944)], 3.4, uc=(.4, .4)), rgb('6d7f9c'))                 # eşiğe yığılmış kar
    [yaziz(b, 606, 1314, -398+52*i, 21, 730+i, 1., SAFRAN, .95, 6.5) for i in range(3)]                                                                         # kitabe
    w_ = dik(1628, -66, 1872, 134); b.boya(w_, rgb('40364e')); (b.boya(w_, rgb('ffd98e'), pen) if pen else None); b.save(); b.kirp(w_)
    if hur > 0:                                                                            # kafesin ardında bir kadının gölgesi
        b.save(); b.tasi(1752+3*math.sin(t*.9), 66); b.olc(.62); p = egri([(-26, -128), (-34, -160), (-6, -196), (18, -192), (36, -158), (40, -134), (50, -116, 's'), (38, -102), (34, -84), (18, -66), (40, -40), (96, -10), (120, 120), (-130, 120), (-104, -10), (-52, -44), (-44, -90)]); b.hat(p, rgb('1c1218'), .96*hur); b.restore()
    kf = kar(rgb('b07c48'), rgb('5a3a24'), min(1., 1.4*pen)); [b.hat(firca(q, 6, uc=(1, 1), us=.1), kf) for i in range(-8, 11) for q in ([(1620+28*i, -74), (1620+28*i+216, 142)], [(1880-28*i, -74), (1880-28*i-216, 142)])]; [(b.boya(q, kar(rgb('8d5f38'), rgb('6a452b'), pen)), b.kontur(q, 3.4, en=40)) for q in (dik(1704, -66, 1716, 134), dik(1784, -66, 1796, 134))]; b.restore(); b.kontur(w_, 5, en=50)          # üç gözlü kafes
    karart(b, golge, ton, [(960, 620, 300+900*ac, .96*min(1, ac*1.5)), (1750, 30, 420, .8*pen), (960, -350, 760, .9*kit)])
    if ac > .005: w = 300*ac; isik_(b, 960, 560, 380+560*ac, renk_i, .22*min(1, ac*1.6)); _ekran(b, egri([(960-w, 926, 's'), (960+w, 926, 's'), (960+w*2.1+60*ac, 1300, 's'), (960-w*2.1-60*ac, 1300, 's')]), renk_i, .62, 920, 1290)
    if pen: isik_(b, 1750, 210, 330, renk_i, .22*pen)
    if kit: isik_(b, 960, -350, 620, renk_i, .30*kit)
    if kisi_: isikver(b, 960, 690, 560+760*ac, g=.52+.16*ac, c=rgb('2c3474')); kisi_(b); isikkes()
    if kis: kar_yag(b, t, 210, 7, 105, 5.2, ruz=30)
def ulak_s(b, t, x, y, s, u, kar_=0., d=0.):
    """Ulak arkadan; u 1: mektubu kapıya uzatır. d: başı düşer."""
    k = (lerp(150, 262, u), lerp(470, 268, u), 'tut', lerp(.5, -.62, u), (lerp(232, 250, u), lerp(430, 420, u))); b.yika(egri([(x-150*s, y+1120*s, 's'), (x+150*s, y+1120*s, 's'), (x+300*s, y+1900*s, 's'), (x-300*s, y+1900*s, 's')]), rgb('3a3050'), .5, 16); sirt(b, x, y+nef(t)*.6, s, c=rgb('a0764e'), sarik_=rgb('d8c49a'), tepe=NAR, alt='ayak', kol=k, egil=.25*d); b.save(); b.tasi(x+s*(k[0]+96*math.cos(k[3])), y+s*(k[1]+96*math.sin(k[3]))); zarf(b, 0, 0, k[3]+.5, 1.55*s); b.restore()
    if kar_ > 0:                                                                           # omuzlarında, başında kar
        b.save(); b.tasi(x, y); b.olc(s); [(b.boya(p, AK, kar_), b.yika(p, rgb('8fa3c0'), .25*kar_, 5)) for p in (egri([(-190, 226), (-150, 186), (-96, 160), (-60, 156), (-66, 178), (-120, 204), (-176, 246)]), egri([(190, 226), (150, 186), (96, 160), (60, 156), (66, 178), (120, 204), (176, 246)]), egri([(-88, -196), (-40, -226), (30, -230), (84, -200), (60, -186), (0, -198), (-60, -182)]))]; b.restore()
def zarf(b, x, y, a, s=1., c=rgb('f6ead0')):
    """Rulo yapılmış, al iple bağlı mektup."""
    b.save(); b.tasi(x, y); b.don(a-.10); b.olc(s); p = dik(-76, -19, 72, 19, 9); b.save(); b.tasi(5, 9); b.yika(p, SEPYA, .5, 8); b.restore(); b.boya(p, c); b.yika(dik(-76, 4, 72, 19, 8), SEPYA, .35, 5); b.kontur(p, 4.6, en=40); k = egri([(-58, -18, 's'), (-52, -33), (50, -35, 's'), (58, -18, 's')]); b.boya(k, c); b.kontur(k, 4, en=30)
    for u in (-76, 72): q = daire(u, 0, 8, 18); b.boya(q, kar(c, SEPYA, .25)); b.kontur(q, 3.8, en=24); kivrim(b, [(u, -8), (u+4, 1), (u-1, 8)], 2.6)
    b.hat(firca([(-4, -36), (-1, 0), (-5, 21)], 11, uc=(1, 1), us=.1), LAL); b.boya(daire(-3, 0, 9), NAR); b.hat(firca([(-3, 6), (-16, 26), (-12, 44)], 6, uc=(1, .3)), LAL); b.hat(firca([(-3, 6), (10, 28), (14, 42)], 6, uc=(1, .3)), LAL); b.restore()
__all__ = [n for n in globals() if not n.startswith('_')]
