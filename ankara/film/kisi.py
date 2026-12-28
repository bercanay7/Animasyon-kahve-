"""Kişiler: dolgulu nakış yüz, iplik iplik sakal, sarılmış sarık, kaftan. Yüz sağa bakar (yon=-1 aynalar)."""
from bez import *
def _r(*a): return np.random.default_rng(abs(hash(tuple(a))) % (2**32) if any(isinstance(q, str) for q in a) else list(int(q) for q in a))
def demet(K, U, n, r, dag=.0, boy=(.75, 1.05), dal=3., kiv=0.):
    """K: kök eğrisi noktaları, U: uç eğrisi noktaları; aralarında akan n kıl. Tek yol döner."""
    A, B = ornek(K, 64), ornek(U, 64); p = skia.Path()
    for i in range(n):
        u = min(.999, max(0, (i+r.uniform(0, 1))/n)); j = u*63; a = A[int(j)]*(1-j % 1)+A[min(63, int(j)+1)]*(j % 1); v = min(.999, max(0, u+r.normal(0, dag))); k = v*63; b = B[int(k)]*(1-k % 1)+B[min(63, int(k)+1)]*(k % 1); q = r.uniform(*boy); b = a+(b-a)*q; d = b-a; L = max(1e-6, math.hypot(*d)); n_ = np.array([-d[1], d[0]])/L; s = r.normal(0, 1)*dal+kiv*L*(.5-u)*2
        p.moveTo(*map(float, a)); p.cubicTo(*map(float, a+d*.33+n_*s), *map(float, a+d*.70-n_*s*.7), *map(float, b))
    return p
def killar(b, K, U, tonlar, n, tohum, w=2.2, dag=.02, boy=(.7, 1.05), dal=3., kiv=0., hh=1.7, sat=.75):
    r = _r(77, tohum)
    for i, t in enumerate(tonlar): b.ip(demet(K, U, max(3, n//len(tonlar)), r, dag, boy, dal, kiv), t, w*(1.15-.10*i), 1., hh, sat)
def ton4(c): return [kar(c, (12, 6, 8), .55), kar(c, (12, 6, 8), .25), c, kar(c, (255, 236, 200), .30)]
# ---- sarık
def sarik(b, x=0, y=0, en=128, boy=88, col=KEMIK, tepe=KIZIL, a=0., n=5, tepeh=50, mat='bez', tas=None, tohum=1, seritr=None):
    """Sarılmış kumaş: alnı saran alt sargı, üstünde çapraz dolanan dolgun katlar; ortasından dilimli külah çıkar. (x,y) alnın ortası."""
    b.save(); b.tasi(x, y); b.don(a); G = kar(col, (112, 78, 60), .55); r = _r(5, tohum)
    if tepeh:
        ty = -boy*1.28; p = egri([(-en*.50, ty+30), (-en*.44, ty-tepeh*.35), (-en*.12, ty-tepeh*.95), (en*.20, ty-tepeh*.95), (en*.50, ty-tepeh*.3), (en*.56, ty+30), (0, ty+50)]); b.parca(p, tepe, 'kadife', 4, 40, 26)
        for i in range(-3, 4): b.kivrim([(i*en*.15, ty+20), (i*en*.135+en*.03, ty-tepeh*.45), (en*.05, ty-tepeh*.93)], 6, -7, p, .0)
        b.kordon(p, ALTIN, 3.2)
    dis = egri([(-en*.78, 12), (-en*1.02, -boy*.35), (-en*.98, -boy*.92), (-en*.62, -boy*1.36), (0, -boy*1.52), (en*.64, -boy*1.38), (en*1.0, -boy*.95), (en*1.05, -boy*.38), (en*.80, 10), (0, 26)]); b.parca(dis, G, mat, 8, 60, 30, pay=5); b.save(); b.kirp(dis)
    def kat(P, w, h, c, fold=3):
        Q = ornek(P, 30); u = np.linspace(0, 1, 30); s = serit(Q, w*(.62+.38*np.sin(np.pi*u))); b.boya(serit(Q+[0, w*.10], w*(.70+.38*np.sin(np.pi*u))), kar(G, (30, 14, 16), .5), .55, 7); b.parca(s, c, mat, h, w*.62, w*.30, aci=.2, pay=3, ton=(0, Q[15][1]-w*.5, 0, Q[15][1]+w*.55, kar(c, (166, 120, 92), .38)))
        for k in np.linspace(-.27, .27, fold)+r.uniform(-.04, .04, fold): b.kivrim(Q[int(2+3*r.random()):int(27-3*r.random())]+[0, w*k], w*.10, w*.055, s, .8)
    for i in range(n):                                                                    # arka dolamalar: sağdan sola yükselir, tepeye doğru daralır
        v = i/(n-1); yo = -boy*(.42+.90*v); e = en*(1.10-.10*v*v); kat([(-e, yo+boy*(.20-.30*v)), (-e*.45, yo-boy*.16), (e*.10, yo-boy*.17), (e*.62, yo-boy*.02), (e, yo+boy*.26)], boy*(.50-.06*v), 15-i*.8, kar(col, (190, 158, 128), .10+.22*r.random()))
    kat([(en*1.08, -boy*1.02), (en*.50, -boy*.80), (-en*.10, -boy*.40), (-en*.70, -boy*.06), (-en*1.0, boy*.10)], boy*.52, 21, col, 4)
    kat([(-en*1.0, boy*.02), (-en*.45, -boy*.13), (en*.20, -boy*.15), (en*.70, -boy*.08), (en*1.02, boy*.02)], boy*.40, 24, kar(col, (255, 250, 236), .35), 3)
    if seritr: Q = ornek([(en*1.02, -boy*.98), (en*.50, -boy*.80), (-en*.10, -boy*.40), (-en*.70, -boy*.06)], 24); b.ip(yol(Q+[0, boy*.12]), seritr, 3.4, met=.6); b.ip(yol(Q+[0, boy*.17]), seritr, 2.2, met=.6)
    b.restore(); b.kabart(egri([(-en*.6, -boy*.3), (-en*.5, -boy*1.05), (en*.3, -boy*1.15), (en*.6, -boy*.5), (0, -boy*.1)]), 9, 34, dis)
    if tas:
        q = daire(en*.36, -boy*.46, 15); T = [SIYAH, LACI, kar(LACI, FIL, .45), FIL]; killar(b, [(en*.31, -boy*.55), (en*.42, -boy*.55)], [(en*.10, -boy*2.10), (en*.42, -boy*2.35), (en*.80, -boy*2.05)], T, 60, 3, 2., .05, (.65, 1.), 7); b.parca(q, ALTIN, 'sirma', 26, 8, 7, ol=.6); b.kordon(q, SAFRAN, 3.6); b.parca(daire(en*.36, -boy*.46, 8.5), tas, 'atlas', 30, 9, 8)
    b.restore()
# ---- yüz (dörtte üç, sağa bakar)
def yuz(b, x, y, s=1., yon=1, a=0., ten=TEN, sakal=KAHVE, sakalt='top', sboy=1., biyik=1., goz=1., bak=(0, 0), kas=0., cat=0., agiz=0., gul=0., en=1., burun=1., gozr=rgb('4a3420'), yas=0., don=0., kask=None, sac=None, kasr=None, tohum=1, kulak=True):
    """goz 0-1.4 açıklık; kas kalkma, cat çatma; agiz 0-1; don: başın dönüşü (-1..1, özellikler kayar); yas 0-1 kırışık."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s*yon, s); b.olc(en, 1); eskid = b.dol; b.dol = eskid/max(.4, s*b.bas_olc)**.75; K_ = kar(ten, (92, 34, 22), .62); KY = kar(ten, (70, 24, 20), .80); kasr = kasr or kar(sakal, (16, 8, 8), .35); d = 9*don; ag = agiz
    if kulak: p = egri([(-84, -30), (-70, -38), (-62, -14), (-68, 18), (-80, 22), (-92, -4)]); b.parca(p, kar(ten, (150, 60, 40), .20), 'ten', 3, 12, 7); b.ip(egri([(-84, -20), (-74, -26), (-70, -6), (-78, 10)], False), K_, 2., .8)
    Y = egri([(-74, -84), (0, -100), (70, -88), (80+d*.4, -48), (72+d*.5, -20), (84+d*.5, 10), (78+d*.4, 46), (62, 82+10*ag), (32, 116+22*ag), (-8, 114+20*ag), (-46, 84+8*ag), (-72, 34), (-80, -24)])
    b.parca(Y, ten, 'ten', 8, 74, 34, aci=.3, ton=('r', 6+d, 0, 150, kar(ten, (255, 226, 190), .16)))
    B = lambda P, g, bl: b.kabart(egri(P), g, bl, Y)
    B([(-58, -52), (-12, -64), (24, -50), (60+d, -56), (74+d, -44), (28+d, -36), (-20, -44)], 6+2*kas, 9)              # kaş kemeri
    B([(-34, -20), (-10, -28), (16, -16), (8, 2), (-24, 2)], -5, 9); B([(44+d, -20), (62+d, -26), (74+d, -14), (62+d, 0), (46+d, 0)], -4, 8)      # göz çukuru
    B([(-52, 20), (-22, 14), (-6, 34), (-28, 52), (-54, 44)], 8, 13); B([(60+d, 20), (80+d, 14), (80+d, 40), (64+d, 44)], 5, 9)                # elmacık
    NB = [(24+d, -34), (36+d, -38), (45+d*1.3, -8), (60*(.9+.1*burun)+d*1.8, 20), (62*(.88+.12*burun)+d*1.8, 32), (50+d*1.5, 41), (28+d*1.2, 38), (22+d, 24), (28+d, 0)]; B(NB, 13*burun, 6.5); B([(48+d*1.6, 16), (62+d*1.8, 22), (58+d*1.7, 36), (44+d*1.5, 34)], 6, 5)
    b.boya(egri([(-56, 24), (-24, 18), (-14, 38), (-36, 54), (-58, 44)]), (200, 70, 50), .20, 9); b.boya(egri([(46+d*1.6, 18), (62+d*1.8, 24), (54+d*1.6, 38), (36+d*1.4, 36)]), (196, 74, 52), .22, 6)
    b.boya(egri([(20+d, -30), (30+d, -20), (24+d, 20), (8+d*.8, 0)]), (96, 40, 30), .16, 7)
    # burun çizgisi
    b.ip(egri([(38+d, -40), (45+d*1.3, -12+3*burun), (56+d*1.6, 10), (64*(.88+.12*burun)+d*1.8, 28), (56+d*1.7, 40), (44+d*1.5, 39)], False), K_, 2.8, 1., 1.2, .4); b.ip(egri([(22+d*1.1, 26), (18+d*1.1, 36), (28+d*1.2, 42), (36+d*1.3, 38)], False), K_, 2.4, .9, 1., .4)
    # gözler
    for i, (gx, gy, gw) in enumerate(((-10+d, -13, 25), (60+d*1.25, -14, 16.5-.8*don))):
        o = goz; P = [(gx-gw, gy+3, 's'), (gx-gw*.45, gy-8.5*o-1), (gx+gw*.25, gy-9.5*o-1), (gx+gw, gy+1, 's'), (gx+gw*.35, gy+7*min(o, 1.2)), (gx-gw*.45, gy+7.5*min(o, 1.2))]
        if o > .12:
            p = egri(P); b.parca(p, (244, 234, 214), 'atlas', 7, 9, 5, dokuH=0); b.save(); b.kirp(p); ix, iy = gx+bak[0]*gw*.42+1, gy-1.5+bak[1]*6; b.boya(egri([(gx-gw, gy-14*o), (gx+gw, gy-14*o), (gx+gw, gy-5*o), (gx-gw, gy-4*o)]), (90, 40, 30), .45, 3); r_ = 9.2 if i == 0 else 8.2; b.parca(daire(ix, iy, r_*(1 if i == 0 else .84), r_), gozr, 'atlas', 9, 6, 3, dokuH=0); b.C.drawCircle(ix, iy, r_*.50, _p(Color=renk((14, 8, 10)))); b.C.drawCircle(ix-2.8, iy-3.4, 2.3, _p(Color=renk((255, 250, 235)))); b.restore()
            u = egri([(gx-gw-3, gy+4), (gx-gw*.45, gy-9.5*o-1), (gx+gw*.25, gy-10.5*o-1), (gx+gw+2, gy+0)], False); b.ip(u, (26, 14, 16), 4.6, 1., 1.8, .4); b.ip(egri([(gx-gw*.8, gy+5), (gx-gw*.3, gy+8.2*min(o, 1.2)), (gx+gw*.4, gy+7.6*min(o, 1.2)), (gx+gw*.9, gy+3)], False), K_, 2., .85, .8, .3); b.ip(egri([(gx-gw*.8, gy-6*o-4), (gx-gw*.2, gy-15*o-3), (gx+gw*.5, gy-14*o-3)], False), K_, 1.8, .7, .8, .3)
        else: b.ip(egri([(gx-gw, gy), (gx-gw*.3, gy+6), (gx+gw*.4, gy+6), (gx+gw, gy)], False), (26, 14, 16), 4., 1., 1.6, .4)
    if yas > 0:
        for q in ([(-44, -10), (-54, -16)], [(-44, -5), (-57, -4)], [(-43, 0), (-54, 8)]): b.ip(egri(q, False), K_, 1.7, .6*yas, .6, .2)
        b.ip(egri([(-30, 14), (-14, 19), (4, 15)], False), K_, 1.9, .7*yas, .7, .2); [b.ip(egri([(-50+8*i, -72-9*i), (-8, -78-9*i), (44, -73-9*i)], False), K_, 1.8, .5*yas, .7, .2) for i in range(2)]; b.ip(egri([(16+d, 38), (2, 52), (-4, 66)], False), K_, 2., .6*yas, .8, .2)
    # kaşlar: kısa iplikler
    ky = -13*kas; ct = 9*cat
    for (K, U) in (([(-48, -30+ky*.6), (-26, -42+ky), (0, -44+ky+ct*.4), (20+d*.8, -34+ky*.7+ct)], [(-40, -42+ky*.6), (-14, -56+ky), (12, -54+ky+ct*.5), (27+d*.8, -42+ky*.7+ct)]), ([(42+d*1.1, -36+ky*.7+ct), (56+d*1.2, -44+ky+ct*.3), (74+d*1.1, -38+ky*.8)], [(46+d*1.1, -46+ky*.7+ct), (64+d*1.2, -56+ky+ct*.3), (81+d*1.1, -44+ky*.8)])): killar(b, K, U, [kasr, kar(kasr, (0, 0, 0), .35), kar(kasr, (255, 220, 170), .18)], 42, tohum+3, 3., .05, (.8, 1.1), 1.4, hh=1.6)
    # ağız
    ax, ay = 34+d*1.2, 70+3*ag
    if ag > .06: q = egri([(ax-24, ay-4-3*gul), (ax-4, ay-8), (ax+20, ay-4-2*gul), (ax+17, ay+8+20*ag), (ax-4, ay+13+30*ag), (ax-20, ay+7+18*ag)]); b.parca(q, (62, 12, 16), 'atlas', 5, 6, -4, dokuH=0); b.save(); b.kirp(q); b.parca(egri([(ax-22, ay-10), (ax+20, ay-10), (ax+17, ay-1), (ax-18, ay-1)]), (238, 226, 200), 'ten', 7, 5, 3); b.parca(egri([(ax-14, ay+14+26*ag), (ax, ay+6+18*ag), (ax+14, ay+16+22*ag), (ax, ay+30+30*ag)]), (176, 62, 58), 'ten', 6, 8, 5); b.restore(); b.ip(q, (150, 52, 44), 4., 1., 2., .5)
    else: b.parca(egri([(ax-22, ay-3-3*gul, 's'), (ax-4, ay-1), (ax+20, ay-3-2*gul, 's'), (ax+8, ay+9), (ax-8, ay+10)]), (172, 74, 60), 'ten', 9, 9, 6); b.ip(egri([(ax-25, ay-4-4*gul), (ax-4, ay+1), (ax+22, ay-4-3*gul)], False), (92, 30, 28), 2.6, 1., .6, .3)
    # sakal
    if sakalt != 'yok':
        L = {'top': 86, 'sivri': 112, 'uzun': 190, 'kisa': 40, 'catal': 120}[sakalt]*sboy; dy = 24*ag; T = ton4(sakal); cx = 14
        AL = [(-80, 6), (-74, 44), (-52, 84), (-20, 106+dy*.7), (18, 116+dy), (48, 100+dy*.8), (70+d*.4, 66+dy*.3), (81+d*.4, 34)]
        if sakalt == 'sivri': UC = [(-98, 20), (-92, 74), (-66, 124+dy*.5), (-24, 108+L*.75+dy), (cx+8, 112+L+dy), (42, 106+L*.7+dy), (78, 106+dy*.5), (90, 46)]
        elif sakalt == 'catal': UC = [(-98, 20), (-96, 78), (-78, 150+dy*.5), (-40, 112+L+dy), (cx-2, 116+L*.45+dy), (62, 110+L*.95+dy), (88, 124+dy*.5), (92, 46)]
        else: UC = [(-96, 18), (-94, 66+L*.12), (-74, 98+L*.45+dy*.5), (-36, 106+L*.92+dy), (cx, 112+L+dy), (58, 104+L*.86+dy), (86, 74+L*.42+dy*.5), (90, 44)]
        IC = [(-66, 2), (-52, 44), (-30, 60), (-6, 84+dy*.3), (ax-2, 100+dy), (56, 82+dy*.7), (68+d*.4, 58+dy*.2), (76+d*.4, 34)]
        gv = egri([(q[0], q[1]) for q in UC]+[(q[0], q[1]) for q in IC[::-1]]); b.parca(gv, T[0], 'iplik', 12, 22, 12, aci=1.3); b.boya(gv, T[0], .6)
        O = [(np.array(p[:2])*.5+np.array(q[:2])*.5) for p, q in zip(AL, UC)]; O2 = [(np.array(p[:2])*.75+np.array(q[:2])*.25) for p, q in zip(AL, UC)]
        killar(b, O, UC, T, int(130*max(.7, sboy)), tohum+11, 2.7, .02, (.8, 1.08), 5); killar(b, O2, [np.array(p)*.25+np.array(q)*.75 for p, q in zip(O, UC)], T, 130, tohum+12, 2.6, .02, (.8, 1.1), 4); killar(b, IC, O, T[1:]+[kar(sakal, (255, 230, 190), .42)], 170, tohum+13, 2.4, .02, (.6, 1.1), 3.5)
    if biyik > 0:
        T = ton4(kar(sakal, (0, 0, 0), .10)); my = 50; k = biyik
        for K, U in (([(ax+2, my-1), (ax-2, my+9), (ax-6, my+15)], [(ax-40*k, my+22+8*k-4*gul), (ax-46*k, my+32+12*k-5*gul), (ax-42*k, my+42+12*k-4*gul)]), ([(ax+4, my-1), (ax+6, my+8), (ax+6, my+14)], [(ax+30*k, my+18+6*k-3*gul), (ax+36*k, my+28+9*k-4*gul), (ax+32*k, my+36+9*k-3*gul)])):
            g = egri([K[0], ((K[0][0]+U[0][0])/2, (K[0][1]+U[0][1])/2-6), U[0], U[1], U[2], ((K[2][0]+U[2][0])/2, (K[2][1]+U[2][1])/2+1), K[2]]); b.parca(g, T[0], 'iplik', 15, 9, 6); killar(b, K, U, T, 60, tohum+21, 2.5, .03, (.7, 1.06), 3.4)
    b.dol = eskid; b.restore()
# ---- desenler
def cintemani(b, kirp, x0, y0, x1, y1, ad=120, col=ALTIN, zem=KIZIL, s=1., aci=0., kay=0.):
    """Üç benek ve kaplan çizgisi; sırma."""
    b.save(); b.kirp(kirp); p, q, k = skia.Path(), skia.Path(), 0; y = y0
    while y < y1:
        x = x0+(ad*.5 if k % 2 else 0)+kay
        while x < x1:
            for dx, dy in ((-15, 9), (15, 9), (0, -16)): p.addCircle(x+dx*s, y+dy*s, 12.5*s); q.addCircle(x+dx*s+1.5*s, y+dy*s+2.5*s, 5.2*s)
            for j in (0, 1): Y_ = y+(36+15*j)*s; p.addPath(ince([(x-44*s, Y_+3*s), (x-20*s, Y_-6*s), (x, Y_+3*s), (x+20*s, Y_-6*s), (x+44*s, Y_+2*s)], 9*s, 16))
            x += ad*s
        y += ad*.82*s; k += 1
    p.setFillType(skia.PathFillType.kWinding); b.parca(p, col, 'sirma', 9, 5*s, 2.5, aci=aci+.4, ol=.62*s); b.parca(q, zem, 'kadife', 8, 4, 1); b.restore()

def bust(b, x, y, s=1., yon=1, col=KIZIL, desen=None, kurk=None, ic=FIL, kusak=ALTIN, cap=ALTIN, a=0., tohum=1, uz=520, mat='kadife', omuz=1.):
    """Başın altındaki gövde; (x,y) başın ortası. kurk: yaka kürkü rengi; desen: 'cinte' ya da None."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s*yon, s); e = b.dol; b.dol = e/max(.4, s*b.bas_olc)**.75; o = omuz
    p = egri([(-58, 78), (-150*o, 122), (-222*o, 196), (-262*o, 330), (-276*o, uz, 's'), (262*o, uz, 's'), (246*o, 330), (206*o, 204), (128*o, 130), (62, 84)]); b.parca(p, col, mat, 6, 90, 44, pay=4)
    if desen == 'cinte': cintemani(b, p, -300, 90, 320, uz+40, 128, cap, col, .92)
    for q in ([(-205*o, 215), (-170*o, 340), (-190*o, uz)], [(-120, 190), (-96, 330), (-112, uz)], [(196*o, 230), (168*o, 350), (176*o, uz)], [(118, 210), (104, 340), (110, uz)]): b.kivrim(q, 34, 11, p)
    g = egri([(-34, 100), (4, 190), (12, uz, 's'), (44, uz, 's'), (40, 190), (52, 100)]); b.parca(g, ic, 'atlas', 9, 14, 6); [b.kivrim([(16, 200+i*46), (28, 206+i*46), (40, 200+i*46)], 8, -3, g) for i in range(8)]
    for i in range(max(0, min(6, int((uz-238)/50)))):                                      # çaprast: göğsü kesen sırma şeritler
        yy = 238+i*50; w = 118-i*3; q = egri([(-w, yy-10), (-w*.4, yy+4), (22, yy+8), (w*.55+22, yy+3), (w+30, yy-10)], False); b.kordon(q, cap, 9.5, h=3.4); b.parca(daire(24, yy+8, 10), cap, 'sirma', 16, 7, 7, ol=.6)
        for z, X in ((-1, -w), (1, w+30)): b.kordon(egri([(X, yy-10), (X+z*18, yy-20), (X+z*20, yy-2), (X, yy-10)], False), cap, 6.5, h=3.)
    if kurk:
        T = ton4(kurk); r = _r(9, tohum)
        for z, P in ((-1, [(-66, 70), (-92, 120), (-66, 210), (-34, 330), (-16, uz)]), (1, [(72, 78), (100, 126), (92, 210), (70, 330), (62, uz)])):
            Q = ornek(P, 40); b.parca(serit(Q, 62), T[0], 'iplik', 12, 24, 14, aci=1.4); d = np.gradient(Q, axis=0); d /= np.hypot(d[:, 0], d[:, 1])[:, None]; Nn = np.stack([-d[:, 1], d[:, 0]], 1)
            for j, off in enumerate((-20, -6, 8, 20)): b.ip(demet(Q+Nn*off, Q+Nn*(off+15*(1 if off > 0 else -1))+d*22, 120, r, .02, (.6, 1.2), 4), T[(j+1) % 4], 2.6, 1., 2., .5)
    b.dol = e; b.restore()
__all__ = [n for n in globals() if not n.startswith('__')]                                    # alt çizgili adlar da geçsin
