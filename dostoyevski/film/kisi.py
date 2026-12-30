"""Kişiler. Yüz karanlıktan aydınlığa boyanır: koyu toprak zemin, üstünde eriyen okra ışıklar. Işık almayan yan siyah lakeye karışır. Yüz sağa bakar (yon=-1 aynalar)."""
from lake import *
def demet(K, U, n, r, dag=.02, boy=(.75, 1.05), dal=3., w=(1.6, 2.6), uc=.4, yay=0.):
    """K kök eğrisinden U uç eğrisine akan n fırça teli; her tel ucu incelen dolu yol. Komşu teller birlikte kıvrılır."""
    A, B = ornek(K, 64), ornek(U, 64); L = []; f = r.uniform(0, 6.28, 3)
    for i in range(n):
        u = min(.999, max(0, (i+r.uniform(0, 1))/n)); j = u*63; a = A[int(j)]*(1-j % 1)+A[min(63, int(j)+1)]*(j % 1); v = min(.999, max(0, u+r.normal(0, dag))); k = v*63; e = B[int(k)]*(1-k % 1)+B[min(63, int(k)+1)]*(k % 1)
        e = a+(e-a)*r.uniform(*boy); d = e-a; q = max(1e-6, math.hypot(*d)); g = dal*(.8*math.sin(u*17+f[0])+.5*math.sin(u*41+f[1])+.35*r.normal()); n_ = np.array([-d[1], d[0]])/q; v_ = np.linspace(0, 1, 13)[:, None]; Q = a+d*v_+n_*(yay*q*4*v_*(1-v_)+g*(1.9*np.sin(math.pi*v_)*(1-.45*v_))); L.append(serit(Q, np.linspace(r.uniform(*w), uc, 13)))
    return topla(L)
def fir(b, p, col, a=1.): b.C.drawPath(p, skia.Paint(AntiAlias=True, Color=renk(col, a)))
def tara(b, K, U, n, col=None, w=1.5, a=.8, tohum=1, boy=(.6, 1.), dag=.01, dal=1.5, h=.35):
    """Paralel ince tarama: col None ise altın."""
    p = demet(K, U, n, rg(tohum, n), dag, boy, dal, (w*.8, w*1.3))
    if col is None: b.altin(p, a=a, dolu=True, h=h)
    else: fir(b, p, col, a)
def kontur(b, P, w=2.6, col=UMBER, a=.95): fir(b, ince(P, w, 26, .55), col, a)
DOSTEN = (rgb('4a2c20'), rgb('a8745a'), rgb('e6bd9a'), rgb('fff0dc'))
KISI = {
 'dos': dict(ten=DOSTEN, sac=(rgb('3a2a1b'), rgb('766044'), rgb('ad9468'), rgb('e6d8b4')), goz=rgb('9db4c0'), sakal='kirli', dudak=rgb('a55a4c'), stil='seyrek', zayif=1.),
 'spes': dict(ten=(rgb('452a20'), rgb('9c6a52'), rgb('d9ad8a'), rgb('f8e6d0')), sac=(rgb('1b1210'), rgb('3a2419'), rgb('6a452c'), rgb('a87a50')), goz=rgb('6f8fa6'), sakal='top', dudak=rgb('9c5244'), stil='uzun', zayif=.6),
 'gard': dict(ten=(rgb('4c2c20'), rgb('ac7558'), rgb('e2b48e'), rgb('fbe8d0')), sac=(rgb('2a1a12'), rgb('5c3a22'), rgb('8c6038'), rgb('c89c64')), goz=rgb('7a6a4a'), sakal='yok', biyik=1., dudak=rgb('a85c4c'), stil='kisa', zayif=0.),
 'er': dict(ten=(rgb('553428'), rgb('b98266'), rgb('ebc2a2'), rgb('fff0e0')), sac=(rgb('4a3018'), rgb('8a6032'), rgb('c09250'), rgb('ecc888')), goz=rgb('86a88c'), sakal='yok', dudak=rgb('b4685a'), stil='kisa', zayif=0.),
 'cocuk': dict(ten=(rgb('5a382a'), rgb('c08a6c'), rgb('f2cbaa'), rgb('fff4e6')), sac=(rgb('3a2414'), rgb('6e4626'), rgb('a87440'), rgb('dcae74')), goz=rgb('6a8a5a'), sakal='yok', dudak=rgb('c0685c'), stil='dagin', zayif=0.),
}
def bas(b, x, y, s=1., yon=1, a=0., k='dos', goz=1., bak=(0., 0.), kas=0., cat=0., agiz=0., gul=0., don=0., isik=1, golge=.85, tohum=3, allik=.22, kc=(9, 6, 7)):
    """isik: ışığın geldiği yan (1 yüzün baktığı yan, -1 arka); golge: karşı yanın karanlığa karışması 0-1."""
    K = dict(KISI[k]) if isinstance(k, str) else k; T0, T1, T2, T3 = K['ten']; S0, S1, S2, S3 = K['sac']; d = 9*don; ag = agiz; zy = K.get('zayif', 0.)
    b.save(); b.tasi(x, y); b.don(a); b.olc(s*yon, s); si = b.sis; E = lambda *P: egri(P)
    KAFA = E((-78, 26), (-94, -4), (-103, -56), (-96, -114), (-62, -160), (-4, -180), (50, -166), (82, -128), (80, -80), (0, -70), (-70, -20)); b.boya(KAFA, S0, h=16, kab=70, doku=None, yum=True)
    p = E((-90, -16), (-79, -28), (-68, -14), (-69, 14), (-78, 32), (-88, 24), (-95, 2)); b.boya(p, kar(T1, T0, .30), h=3, kab=10, doku='duz', yum=True); si(E((-87, -12), (-78, -18), (-75, 4), (-81, 14)), T0, .75, 3); kontur(b, [(-82, 28), (-92, 6), (-87, -18), (-76, -24), (-69, -12)], 2.)
    Y = E((-80, -96), (-50, -138), (6, -154), (58, -138), (82+d*.4, -92), (82+d*.5, -44), (75+d*.5, -16), (80+d*.5, 6), (74+d*.5, 42), (62+d*.4, 82+6*ag), (46, 112+16*ag), (22, 124+18*ag), (-8, 117+14*ag), (-46, 86+6*ag), (-72, 38), (-84, -24))
    b.boya(Y, T0, h=16, kab=60, doku='duz', yum=True); b.save(); b.kirp(Y); fx = 12 if isik > 0 else -16
    si(E((-58+fx, -108), (-6, -140), (52, -124), (74+d, -72), (72+d, 20), (60+d, 72), (32, 110+10*ag), (-16, 98+8*ag), (-50+fx, 50), (-66+fx, -20)), T1, .95, 17)
    si(E((-40+fx, -98), (4, -128), (46, -118), (67+d, -78), (62+d, -56), (24+d, -52), (-14, -60), (-44+fx, -56)), T2, .92, 12); si(E((-10+fx, -100), (20+fx, -112), (44+fx*.4, -92), (30+fx*.5, -74), (0+fx, -76)), T3, .42, 13)     # alın
    si(E((-44+fx, 12), (-14+fx, 6), (14+fx, 20), (10, 38), (-20, 46), (-46+fx, 34)), T2, .88, 9); si(E((-26+fx, 12), (0+fx, 12), (2+fx, 26), (-22+fx, 28)), T3, .40, 8); si(E((66+d, 6), (80+d, 0), (80+d, 26), (66+d, 32)), T2, .8, 5)     # elmacık
    si(E((-40+fx, 52), (-14, 46), (2, 60), (0, 84), (-22, 84)), T0, .45*zy, 10); si(E((64+d, 40), (76+d, 36), (70+d, 66), (60+d, 64)), T0, .5*zy, 6)     # çökük yanak
    si(E((0, 84), (30, 82), (56, 86+6*ag), (48, 110+14*ag), (20, 118+16*ag), (0, 104+10*ag)), T2, .72, 9); si(E((22, 96+10*ag), (42, 94+10*ag), (40, 108+13*ag), (24, 110+13*ag)), T3, .35, 6)     # çene
    si(E((-14+fx, 24), (10+fx, 22), (6+fx, 44), (-22+fx, 46)), PEMBE, allik, 11); si(E((66+d, 16), (80+d, 12), (77+d, 34)), PEMBE, allik*.8, 6)
    si(E((-38, -36), (-8, -42), (26+d, -32), (24+d, -4), (-8, 6), (-34, -4)), T0, .80, 7); si(E((47+d, -36), (70+d, -40), (80+d, -24), (74+d, -4), (52+d, -4)), T0, .80, 6)     # göz çukuru
    si(E((20+d, -34), (36+d, -38), (52+d*1.4, 30), (34+d*1.2, 42), (20+d, 34)), T0, .60 if isik > 0 else .25, 6); si(E((38+d, -52), (51+d, -50), (56+d*1.4, 0), (72+d*1.8, 27), (62+d*1.7, 39), (48+d*1.4, 27), (42+d*1.2, -6)), T2, .95, 4.5); si(E((45+d, -34), (50+d, -34), (60+d*1.5, 12), (67+d*1.7, 27), (58+d*1.6, 27), (49+d*1.3, 0)), T3, .75, 2.6)     # burun
    si(E((26+d*1.1, 27), (40+d*1.2, 25), (42+d*1.2, 38), (28+d*1.1, 40)), T1, .85, 4); si(E((30+d*1.1, 42), (60+d*1.5, 44), (58+d*1.3, 59), (34+d*1.1, 57)), T0, .55, 5)
    b.restore(); kb = lambda P, g, bl: b.kabart(egri(P), g, bl, Y)
    kb([(38+d, -40), (50+d, -40), (60+d*1.5, 6), (70+d*1.8, 28), (52+d*1.5, 38), (34+d*1.2, 30)], 10, 6); kb([(-40, 16), (0, 8), (10, 32), (-30, 44)], 7, 11); kb([(-34, -30), (24+d, -28), (20+d, 0), (-30, 0)], -5, 9); kb([(-50, -56), (0, -66), (70+d, -60), (74+d, -42), (10, -44)], 6, 9); kb([(-36, 54), (0, 52), (4, 82), (-26, 82)], -5*zy, 11)
    for i, (gx, gy, gw) in enumerate(((-6+d, -13, 22.5), (62+d*1.2, -15, 14.5-.7*don))):
        o = goz; P = [(gx-gw, gy+4, 's'), (gx-gw*.45, gy-7.5*o-1), (gx+gw*.25, gy-8.5*o-1), (gx+gw, gy+1.5, 's'), (gx+gw*.35, gy+6.6*min(o, 1.2)), (gx-gw*.45, gy+7.2*min(o, 1.2))]
        if o > .12:
            p = egri(P); b.boya(p, (214, 206, 192), doku=None, h=3, kab=8); b.save(); b.kirp(p); ix, iy = gx+bak[0]*gw*.42+1, gy-1.2+bak[1]*5; R = 8.8 if i == 0 else 7.9; e = daire(ix, iy, R*(1 if i == 0 else .82), R); b.boya(e, kar(K['goz'], (20, 26, 34), .35), doku=None); si(daire(ix+1.5, iy+3.2, R*.62, R*.5), K['goz'], .95, 2.); b.C.drawPath(e, kalemle(skia.Paint(AntiAlias=True, Color=renk((24, 20, 24), .85)), 1.6)); b.boya(daire(ix, iy, 3.8), (10, 8, 10), doku=None)
            si(E((gx-gw, gy-14*o), (gx+gw, gy-14*o), (gx+gw, gy-3.6*o), (gx-gw, gy-2.6*o)), (50, 26, 20), .66, 3.); fir(b, daire(ix+(-3 if isik < 0 else 3), iy-3, 2.1), (255, 252, 240)); b.restore()
            kontur(b, [(gx-gw-3, gy+5), (gx-gw*.45, gy-8.4*o-1), (gx+gw*.25, gy-9.4*o-1), (gx+gw+2, gy+1.5)], 4.4, (22, 12, 12), 1.); kontur(b, [(gx-gw*.8, gy+5.5), (gx-gw*.3, gy+8*min(o, 1.2)), (gx+gw*.4, gy+7.5*min(o, 1.2)), (gx+gw*.95, gy+3)], 1.8, T0, .85); kontur(b, [(gx-gw*.95, gy-5*o-5), (gx-gw*.2, gy-13*o-5), (gx+gw*.5, gy-12.5*o-5), (gx+gw*1.0, gy-5*o-3)], 2., T0, .85)
            kontur(b, [(gx-gw*.8, gy+13), (gx-gw*.1, gy+18), (gx+gw*.7, gy+13)], 1.8, T0, .5+.2*zy); si(E((gx-gw*.6, gy+10), (gx, gy+13), (gx+gw*.6, gy+10), (gx, gy+11)), T3, .40, 1.6)
        else: si(E((gx-gw*.9, gy-8), (gx, gy-13), (gx+gw*.9, gy-8), (gx, gy+3)), T2, .75, 4); kontur(b, [(gx-gw, gy+1), (gx-gw*.3, gy+7), (gx+gw*.4, gy+7), (gx+gw, gy)], 4., (30, 16, 14), 1.)
    ky, ct = -18*kas, 14*cat
    for j, (A, B) in enumerate((([(-42, -30+ky*.6), (-24, -38+ky), (0, -40+ky+ct*.4), (24+d*.8, -31+ky*.7+ct)], [(-38, -35+ky*.6), (-14, -47+ky), (12, -46+ky+ct*.5), (29+d*.8, -36+ky*.7+ct)]), ([(46+d*1.1, -33+ky*.7+ct), (58+d*1.2, -41+ky+ct*.3), (74+d*1.1, -36+ky*.8)], [(49+d*1.1, -38+ky*.7+ct), (64+d*1.2, -48+ky+ct*.3), (80+d*1.1, -40+ky*.8)]))):
        si(egri(A+B[::-1]), S0, .8, 2.2); fir(b, demet(A, [(q[0]+7, q[1]) for q in B], 26 if j == 0 else 15, rg(tohum, 40+j), .01, (.8, 1.2), .6, (1.4, 2.2)), S0, .9); fir(b, demet(A, [(q[0]+7, q[1]) for q in B], 12 if j == 0 else 7, rg(tohum, 50+j), .01, (.7, 1.1), .6, (.9, 1.4)), S1, .9)
    if cat > .2: kontur(b, [(33+d, -42), (36+d, -52), (35+d, -64)], 2.2, T0, .7*cat)
    if kas > .2: [kontur(b, [(-26, -84-10*i+ky*.5), (8, -91-10*i+ky*.5), (48, -86-10*i+ky*.5)], 1.8, T0, .42*kas) for i in range(2)]
    kontur(b, [(53+d, -44), (50+d*1.2, -22), (58+d*1.6, 4), (71+d*1.9, 26), (68+d*1.8, 37), (56+d*1.6, 42), (46+d*1.4, 39)], 2.6, T0, 1.); kontur(b, [(31+d*1.1, 22), (24+d*1.1, 33), (30+d*1.2, 42), (40+d*1.3, 39)], 2.4, T0, .9); si(E((40+d*1.3, 37), (50+d*1.4, 37), (48+d*1.4, 42), (40+d*1.3, 42)), (30, 14, 12), .9, 1.4)
    ax, ay = 35+d*1.2, 72+3*ag; g = 1.35*gul; D = K['dudak']
    if ag > .06:
        q = E((ax-24, ay-4-3*g), (ax-4, ay-7), (ax+21, ay-4-2*g), (ax+17, ay+8+18*ag), (ax-3, ay+12+26*ag), (ax-19, ay+7+16*ag)); b.boya(q, (40, 14, 14), doku=None); b.save(); b.kirp(q); b.boya(E((ax-20, ay-10), (ax+18, ay-10), (ax+15, ay-3+2*ag), (ax-16, ay-3+2*ag)), (206, 194, 172), doku=None); si(E((ax-14, ay+12+18*ag), (ax, ay+6+18*ag), (ax+14, ay+12+16*ag), (ax, ay+20+28*ag)), (150, 62, 56), .9, 3); b.restore(); b.C.drawPath(q, kalemle(skia.Paint(AntiAlias=True, Color=renk(D)), 3.2)); kontur(b, [(ax-27, ay-4-4*g), (ax-4, ay-8), (ax+24, ay-4-3*g)], 2.6, T0, .9)
    else:
        si(E((ax-22, ay-1-3*g), (ax-6, ay-5), (ax+3, ay-3), (ax+10, ay-5), (ax+22, ay-1-2*g), (ax+10, ay+7.5), (ax-8, ay+8.5)), D, .9, 2.); kontur(b, [(ax-27, ay-1-4*g), (ax-8, ay+1), (ax+3, ay+2.2), (ax+12, ay+1), (ax+25, ay-1-3*g)], 3., (54, 24, 20), 1.); si(E((ax-10, ay+5), (ax+10, ay+5), (ax+2, ay+7.5)), T3, .45, 1.5); kontur(b, [(ax-14, ay+15), (ax, ay+17.5), (ax+13, ay+15)], 2., T0, .5)
    kontur(b, [(19+d, 41), (7, 55), (2, 70)], 2., T0, .5)
    sakal(b, K, tohum, d, ag, ax, ay)
    kontur(b, [(82+d*.4, -80), (80+d*.5, -40), (75+d*.5, -17), (80+d*.5, 6), (74+d*.5, 40), (64+d*.4, 76+6*ag)], 2.4, T0, .85)
    sac(b, K, tohum)
    # karanlığa karışma
    if golge:
        b.save(); b.kirp(topla([KAFA, Y, E((-110, -40), (-60, -30), (-60, 60), (-100, 60))]))
        if isik > 0: si(E((-130, -220), (-52, -220), (-60, -100), (-40, -10), (-34, 60), (0, 150), (-130, 200)), kc, golge*.80, 26); si(E((-130, -220), (-74, -220), (-84, -100), (-64, 0), (-52, 70), (-30, 150), (-130, 200)), kc, golge*.75, 15)
        else: si(E((110, -220), (58, -200), (66, -100), (60, 0), (52, 60), (50, 160), (130, 200)), kc, golge*.8, 16)
        b.restore()
    b.restore()
def sac(b, K, tohum):
    S0, S1, S2, S3 = K['sac']; st = K.get('stil', 'seyrek'); E = lambda *P: egri(P)
    if st == 'yok': return
    if st == 'seyrek':                                                                     # ince, açık, yandan ayrık; alın geniş kalır
        g = K.get('geri', 0.); HAT = [(-36, -138-8*g), (0, -147-14*g), (38, -140-14*g), (64, -122-12*g), (81, -92-8*g)]; TEPE = [(-34, -178), (6, -187), (50, -175), (82, -140), (88, -94)]
        YAN = [(-36, -138-8*g), (-60, -118), (-75, -86), (-81, -54), (-78, -22)]; ARKA = [(-34, -178), (-74, -158), (-101, -114), (-108, -58), (-101, -16), (-90, 6)]
        OZ = egri(HAT+TEPE[::-1]); YZ = egri(YAN+ARKA[::-1]); b.boya(OZ, kar(S0, S1, .45), .92, doku=None, blur=1.5); b.boya(YZ, kar(S0, S1, .35), .95, doku=None, blur=2.); b.sis(egri(HAT+[(q[0]*.97, q[1]+9) for q in HAT[::-1]]), S0, .50, 5); b.sis(egri(YAN+[(q[0]+9, q[1]+2) for q in YAN[::-1]]), S0, .50, 5)
        for i, (c, w, n, al) in enumerate(((S0, 2.6, 46, .75), (S1, 2.6, 70, .75), (S2, 1.8, 58, .70), (S3, 1.1, 22, .60))):
            fir(b, demet([(-36, -141-8*g), (-37, -160), (-34, -177)], [(79, -94-8*g), (87, -110), (86, -126)], n, rg(tohum, 30+i), .05, (.55, 1.04), 4.5, (w*.7, w*1.2), yay=-.25), c, al)      # ayrıktan öne yatan
            fir(b, demet([(-38, -141), (-40, -160), (-36, -177)], [(-79, -26), (-90, -6), (-104, -18)], n, rg(tohum, 20+i), .04, (.55, 1.06), 4., (w*.7, w*1.2), yay=.20), c, al)      # yana inen
        for i, (c, w, n, al) in enumerate(((S0, 2.2, 16, .8), (S1, 1.8, 12, .7))): fir(b, demet([(-82, -34), (-76, -30), (-72, -24)], [(-84, 18), (-77, 22), (-70, 18)], n, rg(tohum, 24+i), .03, (.6, 1.05), 2., (w*.7, w*1.2)), c, al)     # favori
        b.altin(demet([(-37, -150), (-36, -174)], [(80, -100), (88, -126)], 6, rg(tohum, 33), .03, (.5, .9), 2., (.9, 1.5), yay=-.25), a=.7, dolu=True, h=.2); b.altin(demet([(-40, -148), (-38, -174)], [(-82, -20), (-104, -4)], 6, rg(tohum, 34), .03, (.5, .95), 2., (.9, 1.5), yay=.20), a=.6, dolu=True, h=.2)
    if st in ('uzun', 'kisa', 'dagin'):
        uz = st == 'uzun'; HAT = [(-52, -124), (-20, -136), (20, -138), (56, -124), (80, -98)] if not uz else [(-50, -122), (-14, -138), (26, -138), (60, -122), (82, -92)]
        DIS = [(-100, -120), (-60, -172), (6, -190), (60, -172), (92, -118)]; YAN = [(-52, -124), (-70, -96), (-80, -60), (-80, -26)]; ARKA = [(-66, -172), (-108, -110), (-116, -40), (-104, 0)] if not uz else [(-62, -174), (-116, -110), (-132, 0), (-126, 110), (-96, 150)]
        if uz: YAN = [(-46, -124), (-74, -92), (-84, -40), (-88, 30), (-80, 120)]
        for Pp in (HAT+DIS[::-1], YAN+ARKA[::-1]): b.boya(egri(Pp), kar(S0, S1, .3), .96, doku=None, blur=1.8)
        b.sis(egri(HAT+[(q[0]*.97, q[1]+10) for q in HAT[::-1]]), S0, .5, 5)
        for i, (c, w, n, al) in enumerate(((S0, 3., 60, .8), (S1, 3., 90, .8), (S2, 2., 60, .7), (S3, 1.2, 20, .6))):
            fir(b, demet(HAT, DIS, n, rg(tohum, 130+i), .05 if st != 'dagin' else .12, (.7, 1.04), 5. if st != 'dagin' else 11., (w*.7, w*1.2), yay=.12), c, al)
            fir(b, demet([(-50, -126), (-62, -150), (-66, -168)], YAN[-1:]+[((YAN[-1][0]+ARKA[-1][0])/2, max(YAN[-1][1], ARKA[-1][1]))]+ARKA[-1:], n, rg(tohum, 140+i), .05, (.7, 1.04), 6., (w*.7, w*1.2), yay=.14), c, al)
        if uz:
            G_ = [(70, -118), (84, -100), (90, -70)]; U_ = [(84, 60), (96, 96), (108, 90)]
            b.boya(egri([(74, -124), (92, -96), (100, -20), (110, 70), (98, 110), (84, 70), (86, 0), (82, -60)]), kar(S0, S1, .2), .95, doku=None, blur=1.8)
            for i, (c, w, n, al) in enumerate(((S1, 2.6, 20, .8), (S2, 1.8, 14, .7), (S3, 1.1, 5, .6))): fir(b, demet(G_, U_, n, rg(tohum, 150+i), .05, (.7, 1.02), 5., (w*.7, w*1.2), yay=.06), c, al)
        b.altin(demet(HAT, DIS, 8, rg(tohum, 133), .05, (.6, .95), 6., (.9, 1.6), yay=.12), a=.55, dolu=True, h=.2)
def sakal(b, K, tohum, d, ag, ax, ay):
    S0, S1, S2, S3 = K['sac']; sk = K['sakal']; si = b.sis
    if K.get('biyik') and sk == 'yok':
        for A_, B_ in (([(ax+2, ay-17), (ax, ay-9)], [(ax-40, ay+3), (ax-34, ay+13)]), ([(ax+4, ay-17), (ax+6, ay-9)], [(ax+36, ay), (ax+30, ay+10)])):
            for i, (c, w, n, al) in enumerate(((S0, 3., 26, .95), (S1, 2.4, 22, .9), (S2, 1.6, 10, .8))): fir(b, demet(A_, B_, n, rg(tohum, 80+i, abs(int(B_[0][0]))), .06, (.6, 1.05), 2.5, (w*.7, w*1.2)), c, al)
    if sk == 'yok': return
    g_, ka, sy = {'kirli': (.16, .50, .55), 'seyrek': (.55, .72, .8), 'top': (1., .95, 1.1), 'uzun': (1.7, .97, 1.3)}[sk]; dy = 20*ag
    A = [(-80, -4), (-72, 40), (-46, 84), (-10, 112+dy*.7), (22, 121+dy), (46, 108+dy*.8), (64+d*.4, 72+dy*.3), (75+d*.4, 38)]
    U = [(-86, 20), (-82, 54+24*g_), (-58, 94+34*g_+dy*.6), (-16, 116+44*g_+dy), (24, 124+50*g_+dy), (56, 110+36*g_+dy), (74, 78+18*g_+dy*.4), (79+d*.4, 46)]
    I = [(-72, 0), (-54, 44), (-26, 70), (0, 90+dy*.4), (30, 104+dy), (54, 90+dy*.6), (64+d*.4, 62+dy*.2), (73+d*.4, 32)]
    si(egri(U+I[::-1]), S0, ka, 7 if g_ < .3 else 5); si(egri(A+I[::-1]), kar(S0, S1, .5), ka*.6, 6)
    if g_ < .3: I = [(q[0]*.98, q[1]-4) for q in I]
    for i, (c, w, n, al) in enumerate(((S0, 2.4, 110, .85), (S1, 2., 120, .75), (S2, 1.5, 60, .65), (S3, 1., 14, .7))): fir(b, demet(I, U, int(n*sy), rg(tohum, 60+i), .015, (.25, 1.05) if g_ > .3 else (.15, .62), 2., (w*.7, w*1.2)), c, al)
    mx, my = ax, ay-15; mk = {'kirli': .80}.get(sk, 1.); kr = sk == 'kirli'
    si(egri([(mx-30*mk, my+15), (mx-12, my+3), (mx+3, my+2), (mx+14, my+3), (mx+28*mk, my+13), (mx+12, my+10), (mx-10, my+11)]), S0, .55 if kr else .95, 3.2)
    for A_, B_ in (([(mx-2, my), (mx-14, my+3), (mx-24*mk, my+9)], [(mx-8, my+10), (mx-22*mk, my+14), (mx-34*mk, my+20)]), ([(mx+5, my), (mx+14, my+3), (mx+22*mk, my+8)], [(mx+9, my+10), (mx+20*mk, my+13), (mx+30*mk, my+18)])):
        if not kr: A_ = [(mx+2, my-1), (mx, my+7)] if B_[0][0] < mx else [(mx+4, my-1), (mx+6, my+7)]; B_ = [(mx-34, my+18), (mx-29, my+27)] if B_[0][0] < mx else [(mx+32, my+16), (mx+26, my+24)]
        for i, (c, w, n, al) in enumerate(((S0, 1.9, 18, .9), (S1, 1.6, 18, .8), (S2, 1.2, 9, .7))): fir(b, demet(A_, B_, n, rg(tohum, 80+i, abs(int(B_[0][0]))), .04, (.6, 1.05), 1., (w*.7, w*1.2)), c, al)
# ---- kumaş
def kivrim(b, P, w, col, kirp=None, n=3, sol=1, a=.8, ara=5.5, h=5):
    """Kat: koyu oluk, yanında oluğa koşut incelen altın teller."""
    if kirp is not None: b.save(); b.kirp(kirp)
    b.sis(ince(P, w), kar(col, (6, 4, 6), .72), .85, w*.16); Q = ornek(P, 30); d = np.gradient(Q, axis=0); d /= np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-6)[:, None]; N_ = np.stack([-d[:, 1], d[:, 0]], 1)*sol; b.sis(ince(Q[::3]+N_[::3]*w*.62, w*.55), kar(col, (255, 240, 215), .34), .55, w*.18); b.kabart(ince(P, w), -h, w*.35); b.kabart(ince(Q[::3]+N_[::3]*w*.7, w*.6), h, w*.3)
    for i in range(n): k = .07*i; q = Q[int(30*k):int(30*(1-k*1.6))]; b.altin(kalem(q+N_[int(30*k):int(30*(1-k*1.6))]*(w*.5+ara*(i+.3)), 1.9, .5, 18), a=a*(1-.18*i), dolu=True, h=.25)
    if kirp is not None: b.restore()
def kumas(b, p, col, h=10, kab=50, isikli=None, a=1.):
    """Giysi yüzeyi: koyu zemin üstünde ışıklı boya, altın kenar çizgisi yok."""
    b.boya(p, col, a, h=h, kab=kab, ton=isikli, doku='tem', aci=1.2, ol=.8)
# ---- el
ELLER = {
 'acik': ([(0, -24), (34, -33), (76, -31), (86, -8), (80, 22), (44, 33), (0, 23)], [[(70, 18), (100, 26), (122, 33)], [(78, 6), (114, 9), (143, 13)], [(80, -9), (119, -11), (151, -9)], [(73, -24), (108, -32), (139, -33)], [(22, -26), (50, -54), (80, -66)]]),
 'gevsek': ([(0, -23), (34, -31), (72, -29), (82, -8), (76, 20), (42, 31), (0, 22)], [[(66, 18), (90, 30), (100, 48)], [(75, 8), (106, 16), (122, 36)], [(78, -7), (113, -4), (132, 14)], [(72, -22), (106, -23), (130, -9)], [(24, -25), (54, -44), (84, -46)]]),
 'tut': ([(0, -23), (32, -31), (62, -30), (74, -10), (70, 20), (40, 30), (0, 22)], [[(58, 22), (80, 24), (72, 34)], [(64, 10), (92, 11), (84, 24)], [(66, -5), (97, -4), (90, 10)], [(62, -20), (92, -20), (88, -4)], [(22, -24), (50, -40), (78, -30)]]),
 'kalem': ([(0, -23), (32, -30), (64, -28), (74, -8), (68, 20), (38, 30), (0, 22)], [[(56, 22), (76, 34), (66, 42)], [(62, 14), (88, 28), (76, 38)], [(66, 0), (98, 14), (104, 34)], [(62, -20), (98, -14), (116, 16)], [(20, -22), (56, -30), (92, 2)]]),
}
def el(b, x, y, a=0., s=1., yon=1, poz='gevsek', ten=DOSTEN, once=None, isik=-1):
    """Bilek (0,0), parmaklar +x. once(b): parmakların altında kalan nesne (tutulan şey)."""
    T0, T1, T2, T3 = ten; A, F = ELLER[poz]; b.save(); b.tasi(x, y); b.don(a); b.olc(s, s*yon); si = b.sis
    p = egri(A)
    def parmak(P, w, k):
        Q = ornek(P, 24); W_ = np.array([w*(1.02-.10*u+.07*math.sin(u*9.)) for u in np.linspace(0, 1, 24)]); W_[-5:] *= (.98, .93, .83, .66, .36); q = serit(Q, W_); b.boya(q, T0, h=5, kab=w*.7, doku=None, yum=True); b.save(); b.kirp(q); si(serit(Q+[0, isik*w*.10], W_*.72), T1, .95, w*.12); si(serit(Q[1:-1]+[0, isik*w*.18], W_[1:-1]*.40), T2, .9, w*.11); si(daire(Q[-2][0], Q[-2][1]+isik*w*.1, w*.26), PEMBE, .35, 2); b.restore(); kontur(b, [Q[2]+[0, w*.5], Q[12]+[0, w*.52], Q[21]+[0, w*.4]], 1.6, T0, .8)
        for j in (9, 16): si(egri([Q[j]+[-1.5, -w*.3], Q[j]+[1.5, -w*.3], Q[j]+[1.5, w*.2], Q[j]+[-1.5, w*.2]]), T0, .30, 1.2)
    if poz in ('tut', 'kalem') and once: once(b)
    parmak(F[0], 14.5, 0); parmak(F[1], 16.5, 1)
    b.boya(p, T0, h=5, kab=40, doku=None, yum=True); b.save(); b.kirp(p); si(egri([(q[0]*.92+3, q[1]*.78+isik*3) for q in A]), T1, .95, 6); si(egri([(8, isik*16), (40, isik*22), (70, isik*16), (62, 2), (20, 4)]), T2, .85, 6)
    for i in range(3): si(ince([(30, 12-11*i), (52, 11-12*i), (72, 10-13*i)], 5), T0, .22, 2.2)
    b.restore()
    parmak(F[2], 17, 2); parmak(F[3], 16.5, 3)
    for i in range(4): q = F[i][0]; si(daire(q[0]+4, q[1], 6, 5), T2, .45, 3)
    parmak(F[4], 18, 4); b.restore()
def kol(b, P, w0, w1, col, elp='gevsek', els=.95, ela=None, yon=1, ten=DOSTEN, manset=None, once=None, katn=4, tohum=1, kirp=None, altin=True):
    """Omuz, dirsek, bilek; ucunda el. Dirsekte katlar toplanır."""
    Q = ornek(P, 40); u = np.linspace(0, 1, 40); w = w0+(w1-w0)*u; w = w*(1+.06*np.exp(-((u-.5)/.12)**2)); p = skia.Op(serit(Q, w), daire(Q[0][0], Q[0][1], w0*.5), skia.PathOp.kUnion_PathOp); d = Q[-1]-Q[-4]; a = math.atan2(d[1], d[0]) if ela is None else ela
    e = Q[-1]+[math.cos(a)*-6, math.sin(a)*-6]
    if elp: el(b, e[0], e[1], a, els, yon, elp, ten, once)
    d_ = np.gradient(Q, axis=0); d_ /= np.maximum(np.hypot(d_[:, 0], d_[:, 1]), 1e-6)[:, None]; N_ = np.stack([-d_[:, 1], d_[:, 0]], 1); r = rg(tohum, 7)
    if manset: q = serit(Q[36:]+d_[36:]*10, w[36:]*.86); b.boya(q, manset, h=6, kab=8, doku='duz')
    b.boya(p, col, h=9, kab=w0*.8, doku='tem', aci=1.2, ol=.8); b.save(); b.kirp(p); b.sis(serit(Q+N_*w[:, None]*.36, w*.42), (6, 4, 6), .55, w0*.10); b.sis(serit(Q-N_*w[:, None]*.24, w*.26), kar(col, (255, 240, 215), .40), .6, w0*.09); b.restore()
    for i in range(katn): j = int(40*(.36+.075*i+r.uniform(-.02, .02))); j = min(37, j); k = -1 if i % 2 else 1; A_ = Q[j]+N_[j]*w[j]*.52*k; B_ = Q[min(39, j+int(5+3*r.random()))]-N_[j]*w[j]*.18*k; M_ = (A_+B_)/2+d_[j]*w[j]*-.10; kivrim(b, [A_, M_, B_], w[j]*.20, col, p, 3 if altin else 0, sol=1 if k > 0 else -1, a=.7, ara=4.5, h=3)
    for i in range(2): j0 = 2+8*i; kivrim(b, [Q[j0]+N_[j0]*w[j0]*(.1+.18*i), Q[j0+7]+N_[j0+7]*w[j0]*(.15+.12*i), Q[j0+13]+N_[j0+13]*w[j0]*.05], w0*.13, col, p, 3 if altin else 0, a=.6, ara=4.5, h=3)
    if altin: b.altin(ince((Q-N_*w[:, None]*.485)[6:], 1.8, 30), a=.55, dolu=True, h=.2); b.altin(kalem(Q[34:]*0+np.linspace(Q[38]-N_[38]*w[38]*.5, Q[38]+N_[38]*w[38]*.5, 6), 2.4, 2.4, 8), a=.8, dolu=True)
    return e, a
def bust(b, x, y, s=1., yon=1, col=FEROZ, ic=SUT, boyun=None, ten=DOSTEN, tohum=1, uz=560, omuz=1., yaka='devrik', a=0., egil=0., altin=True, etek=20.):
    """Başın altındaki gövde; (x,y) başın ortası. Yaka: 'devrik' palto, 'halat' hırka/sabahlık, 'dik' üniforma, 'gomlek' keten."""
    T0, T1, T2, T3 = ten; b.save(); b.tasi(x, y); b.olc(s*yon, s); b.don(a); E = lambda *P: egri(P); o = omuz; al = 3 if altin else 0
    p = E((-52, 60), (-60, 120), (-76, 176), (0, 210), (74, 170), (50, 120), (44, 90)); b.boya(p, T0, h=9, kab=50, doku='duz', yum=True); b.sis(E((-14, 118), (30, 124), (40, 160), (0, 176)), T1, .8, 10); b.sis(E((8, 128), (28, 130), (30, 156), (12, 160)), T2, .6, 7)
    uzun = uz > 800; et = etek
    sola = [(-236*o, 300), (-252*o, 430), (-262*o, uz)] if not uzun else [(-222*o, 300), (-204*o, 460), (-188*o, 640), (-236*o-et*.4, 900), (-262*o-et, uz-10, 's'), (-120, uz+16), (0, uz+20), (120, uz+14)]
    saga = [(244*o, uz), (232*o, 430), (214*o, 300)] if not uzun else [(252*o+et, uz-10, 's'), (226*o+et*.4, 900), (176*o, 640), (190*o, 460), (206*o, 300)]
    G = [(-66, 146, 's'), (-120, 186), (-196*o, 226)]+sola+saga+[(178*o, 226), (112, 184), (62, 142, 's'), (20, 214), (-30, 214)]; p = egri(G)
    ick = E((-62, 142), (-30, 176), (0, 190), (34, 176), (60, 140), (70, 300), (20, 420), (-30, 300)); b.boya(ick, kar(ic, (60, 50, 60), .15), h=4, kab=16, doku='duz')
    if boyun: q = E((-66, 118), (-30, 150), (10, 158), (46, 146), (62, 116), (66, 158), (30, 190), (-24, 196), (-70, 166)); b.boya(q, boyun, h=8, kab=20); kivrim(b, [(-60, 140), (0, 176), (58, 144)], 9, boyun, q, al, a=.6)
    if yaka == 'gomlek':
        b.boya(p, col, h=10, kab=90, doku='duz', ton=(-200, 0, 240, 300, kar(col, GECE, .30)))
        q = E((-66, 128), (-30, 166), (8, 178), (44, 162), (62, 126), (74, 160), (30, 206), (-26, 210), (-80, 170)); b.boya(q, kar(col, (255, 255, 255), .15), h=5, kab=18, doku='duz')
        if uzun:
            for X_, w in ((-170, 34), (-96, 26), (-20, 30), (62, 26), (140, 34)): kivrim(b, [(X_*.75, 560), (X_*.95, 900), (X_*(1.1+et/300), uz)], w, col, p, al, a=.5, sol=1 if X_ < 0 else -1)
        for P_, w in (([(-140, 220), (-110, 380), (-128, min(uz, 560))], 26), ([(-40, 230), (-30, 380), (-52, min(uz, 560))], 22), ([(60, 226), (52, 390), (70, min(uz, 560))], 22), ([(140, 226), (120, 380), (140, min(uz, 560))], 24)): kivrim(b, P_, w, col, p, al, a=.55)
    else:
        q0 = skia.Path(p); on = E((-66, 146, 's'), (-20, 250), (4, 420), (2, uz+20), (24, uz+20), (28, 420), (46, 250), (62, 142, 's'), (30, 176), (-24, 180)) if yaka != 'dik' else None
        b.boya(p, col, h=10, kab=110, doku='tem', aci=1.35, ol=.8)
        if yaka != 'dik': b.boya(on, kar(ic, (50, 40, 50), .12), h=-0., doku='duz'); [b.cizgi(egri([(-6+i*2, 214+44*i), (12, 217+44*i), (28-i, 214+44*i)], False), kar(ic, (60, 40, 40), .5), 2., .7) for i in range(5)]; b.sis(egri([(-60, 150), (-24, 250), (0, 420), (0, uz), (12, uz), (12, 420), (-4, 250), (-40, 160)]), (10, 6, 10), .55, 7)
        b.save(); b.kirp(p); b.sis(E((-270*o, 280), (-190*o, 260), (-170*o, 420), (-190*o, uz+40), (-300*o, uz+40)), (6, 4, 6), .60, 26); b.sis(E((70, 220), (170*o, 236), (176*o, 330), (90, 300)), kar(col, (255, 240, 215), .30), .5, 24); b.restore()
        if uzun:
            for X_, w in ((-180, 34), (-112, 28), (-52, 20), (84, 24), (160, 34)): kivrim(b, [(X_*.72, 620), (X_*.95, 900), (X_*(1.12+et/300), uz)], w, col, p, al, a=.55, sol=1 if X_ < 0 else -1)
        ub = min(uz, 600)
        for P_, w, sl in (([(-150*o, 226), (-128*o, 330), (-150*o, ub)], 24, 1), ([(-96, 240), (-70, 380), (-60, ub)], 18, 1), ([(150*o, 232), (128*o, 330), (146*o, ub)], 22, -1), ([(100, 250), (84, 380), (80, ub)], 16, -1)): kivrim(b, P_, w, col, p, al, sol=sl, a=.65)
        if yaka in ('devrik', 'halat'):
            for k, L_ in enumerate(([(-66, 128), (-82, 150), (-118, 196), (-104, 250), (-122, 266), (-64, 352), (-6, 440), (-22, 330), (-44, 240), (-54, 176)], [(62, 122), (78, 146), (108, 190), (96, 246), (112, 262), (74, 346), (26, 440), (38, 330), (52, 240), (56, 172)])):
                if yaka == 'halat': L_ = [(q[0]+(8 if k == 0 else -8)*(i in (2, 3, 4)), q[1]) for i, q in enumerate(L_) if i != 3]
                q = egri(L_); b.boya(q, kar(col, (255, 236, 210), .13) if yaka == 'devrik' else kar(col, (10, 8, 14), .28), h=4, kab=16, doku='tem', aci=1.3, ol=.8); (b.altin(egri(L_[:7], False), 2.2, .85) if altin else None)
                if altin: tara(b, [L_[1], L_[2], L_[3]], [L_[8], L_[8], L_[7]], 11, None, 1.3, .5, tohum+k, (.35, .7), .01, .5)
        if yaka == 'dik':
            q = E((-70, 116), (-30, 150), (10, 158), (46, 146), (64, 112), (70, 156), (30, 192), (-24, 198), (-78, 166)); b.boya(q, ic, h=8, kab=16); b.altin(egri([(-76, 164), (-24, 196), (30, 190), (69, 156)], False), 3., .9); b.altin(egri([(-68, 120), (-30, 152), (10, 160), (46, 148), (62, 116)], False), 2.4, .9)
            for i in range(6): b.altin(daire(6, 238+58*i, 8), dolu=True, h=5); b.sis(daire(9, 243+58*i, 9), (0, 0, 0), .4, 3)
            b.sis(egri([(10, 200), (16, uz), (22, uz), (20, 200)]), (0, 0, 0), .5, 3)
            for k in (-1, 1): q = E((k*110, 192), (k*204*o, 222), (k*222*o, 262), (k*190*o, 262), (k*116, 222)); b.boya(q, kar(ALTIN, UMBER, .35), h=8, kab=10); tara(b, [(k*112, 196), (k*200*o, 226)], [(k*118, 222), (k*216*o, 262)], 22, None, 2., .9, 5+k, (.9, 1.1), 0., .3)
    if altin: b.altin(egri([(-66, 148), (-120, 187), (-196*o, 227)]+sola[:2], False), 1.6, .55); b.altin(egri([(62, 144), (112, 185), (178*o, 227)]+saga[::-1][:2], False), 1.6, .65)
    b.restore()
def bkol(b, x, y, s, yon, yan, dirsek, bilek, col, elp='gevsek', w0=116, w1=82, els=.92, **k):
    """Bust'a bağlı kol; noktalar bust ölçüsünde. yan: -1 yakın (arka) omuz, 1 baktığı yandaki."""
    b.save(); b.tasi(x, y); b.olc(s*yon, s); r = kol(b, [(-176, 304) if yan < 0 else (156, 300), dirsek, bilek], w0, w1, col, elp, els, **k); b.restore(); return r
# ---- başın önbelleği: ifade yuvarlanır, resim bir kez çizilir
_BON = {}
def bas_(b, x, y, s=1., yon=1, a=0., k='dos', **kw):
    """bas() ile aynı; ama başı önbellekten basar."""
    q = {n: (tuple(round(v*24)/24 for v in w) if n in ('bak',) else round(w*20)/20 if isinstance(w, float) else w) for n, w in kw.items()}; z = b.olcek()*b.S*s; z = max(.08, round(z*24)/24*1.04) if z < 1.2 else round(z*8)/8+.125; an = (k, z, tuple(sorted(q.items(), key=str)))
    if an not in _BON:
        if len(_BON) > 90: _BON.pop(next(iter(_BON)))
        l = Lake(z, 300, 420, saydam=True); l.tasi(140, 220); bas(l, 0, 0, 1., 1, 0., k, **q); _BON[an] = l.resim()
    b.save(); b.tasi(x, y); b.don(a); b.olc(s*yon, s); b.tasi(-140, -220); b.koy(_BON[an], 0, 0, z); b.restore()
OLC = .42                                                                                  # ayakta kişide baş ölçüsü
def bot(b, x, y, a=0., col=KOMUR, s=1.):
    """Çizme; (x,y) topuk, yere basar. Baş ölçüsünde."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); p = egri([(-44, -330), (40, -330), (46, -120), (66, -62), (128, -34), (142, -4), (120, 6, 's'), (-46, 6, 's'), (-52, -60), (-40, -160)]); b.boya(p, col, h=8, kab=50, doku='duz', ton=(-50, 0, 60, -40, kar(col, (200, 180, 170), .30))); b.altin(egri([(-44, -326), (0, -318), (40, -326)], False), 3, .5); b.altin(ince([(52, -100), (74, -54), (126, -26)], 5), a=.5, dolu=True); b.restore()
def adam(b, x, y, s=1., yon=1, k='dos', col=FEROZ, yaka='devrik', ic=SUT, boyun=None, uz=1230, etek=30., pant=KURSUN, cizme=KOMUR, yur=None, kol1=((-236, 520), (-150, 740)), kol2=((214, 520), (170, 740)), el1='gevsek', el2='gevsek', ifade=None, basa=0., egil=0., baslik=None, once=None, omuz=1., ust=None, kolr=None, w0=118):
    """Ayakta kişi; (x,y) yerde. Baş ölçüsünde çizilir. yur: yürüyüş evresi (rad) ya da None. kol1 yakın, kol2 uzak: (dirsek, bilek). ust(b): giysinin üstüne."""
    b.save(); b.tasi(x, y); b.olc(s*OLC*yon, s*OLC); b.tasi(0, -1857)
    f = yur if yur is not None else 0.; g = 0. if yur is None else 1.; zp = -10*abs(math.sin(f))*g; b.tasi(0, zp)
    for i in ((1, 0) if math.cos(f) > 0 else (0, 1)):
        q = f+math.pi*i; dx = 190*math.sin(q)*g+(-64 if i == 0 else 58)*(1-g*.7); ka = max(0, math.cos(q))*g*70; an = (.25*math.sin(q))*g; X0 = -60 if i == 0 else 56; p = serit(ornek([(X0, uz-160), (X0+(dx-X0)*.5+ka*.5, (uz+1560)/2), (dx, 1560-ka)], 12), np.linspace(150, 100, 12)); b.boya(p, kar(pant, (0, 0, 0), .25*i), h=6, kab=50); bot(b, dx-8, 1857-ka-zp, -an*.8+(.35 if ka > 20 else 0), kar(cizme, (0, 0, 0), .2*i))
    b.save(); b.tasi(0, 640); b.don(egil); b.tasi(0, -640); c2 = kolr or col
    if kol2: kol(b, [(170, 296), kol2[0], kol2[1]], w0, 82, kar(c2, (6, 4, 8), .28), el2, .95, tohum=5)
    if once: once(b)
    bust(b, 0, 0, 1., 1, col, ic, boyun, KISI[k]['ten'] if isinstance(k, str) else k['ten'], uz=uz, etek=etek, yaka=yaka, omuz=omuz)
    if ust: ust(b)
    bas_(b, 6, 4, 1., 1, basa, k, **(ifade or {}))
    if baslik: b.save(); b.tasi(6, 4); b.don(basa); baslik(b); b.restore()
    if kol1: kol(b, [(-184, 298), kol1[0], kol1[1]], w0, 84, c2, el1, .95, tohum=4)
    b.restore(); b.restore()
__all__ = [n for n in globals() if not n.startswith('__')]
