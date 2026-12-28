"""Filmin oyuncuları: fil, insan, at. Hepsi yerel birimde çizilir, D(P) ile dünyaya taşınır."""
import numpy as np
from kalem import egri, don, elips, RENK
def boru(M, w):
    """Omurga M ve yarım en w -> kapalı çokgen."""
    M = np.asarray(M, float); D = np.gradient(M, axis=0); N = np.c_[-D[:, 1], D[:, 0]]/(np.hypot(*D.T)[:, None]+1e-9); w = np.broadcast_to(w, len(M))[:, None]; a, b = M+N*w, M-N*w
    uc = M[-1]; th = np.linspace(0, np.pi, 8)[1:-1]; n, d = N[-1], D[-1]/(np.hypot(*D[-1])+1e-9); k = uc+w[-1]*(np.cos(th)[:, None]*n+np.sin(th)[:, None]*d); return np.vstack([a, k, b[::-1]])
def G(D, S): return lambda P: D(np.asarray(P, float))

# ---------- fil, önden ----------
def fil_on(L, x, y, s=1., t=0., hortum=None, kulak=0., bak=(0, 0), ac=0., tohum=0, ayna=False, govde=True):
    """(x, y) alın ortası; kafa yarı eni ~100 birim. hortum: omurga noktaları (yerel). kulak -1..1 açıklık. bak: göz bebeği. ac: ağız/borazan."""
    D = lambda P: don(P, s=s, x=x, y=y, ayna=ayna); K = lambda P, e, **k: L.cizgi(D(P), e*s, tohum=tohum, **k)
    if govde:
        gv = egri([(-176, 0), (-120, -104), (0, -142), (120, -104), (176, 0), (200, 170), (168, 300), (90, 352), (0, 366), (-90, 352), (-168, 300), (-200, 170)], True, 7)
        for sx in (-1, 1):                                                # arka ve ön bacak
            b = egri([(sx*62, 250), (sx*58, 420), (sx*66, 560), (sx*62, 640)], n=8); L.bicim(D(boru(b, np.linspace(66, 60, len(b)))), 'fil', kenar=.75, gen=34*s, kont=3.4*s, kat=[(D(egri([(sx*62-50, 380+i*52), (sx*62, 392+i*52), (sx*62+50, 378+i*52)])), .7) for i in range(4)], katg=12*s)
            for i in range(-1, 2): L.bicim(D(elips(sx*62+i*34, 648, 17, 13)), 'ak', kenar=.4, gen=8*s, kont=2.2*s)
        L.bicim(D(gv), 'fil', kenar=1.0, gen=60*s, kont=4*s, kat=[(D(egri([(-150+i*8, 80+i*70), (-90, 120+i*70), (-60, 190+i*60)])), .7) for i in range(3)]+[(D(egri([(150-i*8, 80+i*70), (90, 120+i*70), (60, 190+i*60)])), .7) for i in range(3)], katg=16*s)
    for sx in (-1, 1):                                                    # kulaklar
        a = kulak*.22; ku = np.array([(70, -72), (128, -112), (196, -84), (214, 6), (186, 92), (138, 142), (112, 96), (84, 40)], float); ku[:, 0] = 70+(ku[:, 0]-70)*(1+a); ku[:, 1] += (ku[:, 0]-70)*(-a*.5); E = egri(ku*[sx, 1], True, 8)
        L.bicim(D(E), 'fil', yog=.9, kenar=.95, gen=30*s, kont=3.6*s, kat=[(D(egri([(sx*(92+i*5), -50+i*30), (sx*(140+i*6), -62+i*42), (sx*(184-i*8), -30+i*46)])), .8) for i in range(4)], katg=13*s)
        for i in range(4): K(egri([(sx*(96+i*6), -46+i*34), (sx*(142+i*6), -56+i*44), (sx*(178-i*10), -22+i*46)]), 2.2, guc=.55)
    bas = egri([(0, -96), (44, -122), (88, -100), (112, -40), (104, 26), (78, 84), (56, 122), (0, 134), (-56, 122), (-78, 84), (-104, 26), (-112, -40), (-88, -100), (-44, -122)], True, 7)
    L.bicim(D(bas), 'fil', yog=.75, kenar=.85, gen=44*s, kont=3.8*s, kat=[(D(egri([(sx*84, -58), (sx*52, -40), (sx*40, 6), (sx*52, 60)])), .8) for sx in (-1, 1)]+[(D(egri([(0, -92), (3, -50), (0, -14)])), .5)], katg=20*s)
    for i in range(5): w = 40-i*3.; yy = -58+i*15; K(egri([(-w, yy+4), (-w*.4, yy-3), (0, yy+2), (w*.4, yy-3), (w, yy+4)]), 2., guc=.5, uc=(.1, .1))
    for sx in (-1, 1):                                                    # göz: badem ak, bebek, kat kat kapak
        gx, gy = sx*62, 6
        L.bicim(D(egri([(gx-21, gy+2), (gx, gy-12), (gx+21, gy+2), (gx, gy+11)], True, 8)), 'ak', kenar=.25, gen=7*s, kont=3*s); L.bicim(D(elips(gx+bak[0]*7, gy+bak[1]*4, 8.4, 9)), 'koyu', yog=2.2, kenar=.6, gen=5*s, kont=0); L.bicim(D(elips(gx+bak[0]*7-2.6, gy+bak[1]*4-3, 2.2, 2.2)), 'ak', kenar=0, kont=0)
        for i in range(3): K(egri([(gx-27-i*4, gy+2-i*5), (gx, gy-16-i*8), (gx+27+i*4, gy+2-i*5)]), 3.4-i*.7, guc=.9-i*.2, uc=(.1, .1))
        for i in range(3): K(egri([(gx-20+i*3, gy+13+i*7), (gx, gy+17+i*7), (gx+20-i*3, gy+12+i*7)]), 2, guc=.6, uc=(.1, .1))
    for sx in (-1, 1):                                                    # diş ve altın bilezik
        d = egri([(sx*50, 92), (sx*66, 150), (sx*98, 200), (sx*146, 214), (sx*176, 190)], n=8); w = np.interp(np.linspace(0, 1, len(d)), [0, .6, 1], [16, 13, 2]); L.bicim(D(boru(d, w)), 'ak', kenar=.4, gen=11*s, kont=3.2*s)
        for u in (10, 16): p, q = d[u], d[u+1]-d[u]; n = np.array([-q[1], q[0]])/np.hypot(*q); L.yaldiz(D(boru(np.array([p-n*15, p, p+n*15]), 5)))
    h = np.asarray(hortum if hortum is not None else [(0, 40), (0, 130), (-8, 230), (6, 330), (34, 400), (78, 404)], float); m = egri(h, n=10); u = np.linspace(0, 1, len(m)); w = np.interp(u, [0, .12, .4, .85, 1], [44, 45, 34, 23, 25+6*ac])
    dn = np.gradient(m, axis=0); nn = np.c_[-dn[:, 1], dn[:, 0]]/(np.hypot(*dn.T)[:, None]+1e-9); kat = []
    l = np.r_[0, np.cumsum(np.hypot(*np.diff(m, axis=0).T))]
    for q in np.arange(60, l[-1]-8, 21): j = int(np.searchsorted(l, q)); j = min(j, len(m)-1); d_ = dn[j]/np.hypot(*dn[j]); kat.append((np.array([m[j]+nn[j]*w[j]*.98, m[j]+nn[j]*w[j]*.5+d_*7, m[j]+d_*9, m[j]-nn[j]*w[j]*.5+d_*7, m[j]-nn[j]*w[j]*.98]), .8))
    P = boru(m, w); L.bicim(D(P), 'fil', eri=D([m[2], m[16]]), yog=.8, kenar=1.0, gen=24*s, kont=0, kat=[(D(egri(a, n=4)), g) for a, g in kat], katg=9*s, katk=.6); n_ = len(m); K(P[9:n_+6+n_-9], 3.8, uc=(.02, .02))
    for i, (a, g) in enumerate(kat): K(egri(a, n=5), 2.3, guc=min(.6, .12*i), uc=(.3, .1))
    e, dd = m[-1], dn[-1]/np.hypot(*dn[-1]); a = np.arctan2(dd[1], dd[0]); L.bicim(D(elips(*(e+dd*w[-1]*.55), 9+4*ac, 19+5*ac, a)), 'koyu', yog=1.6, kenar=.6, gen=6*s, kont=2.6*s)

# ---------- insan, dörtte üç, sağa bakar ----------
def bas(L, D, s, tip='kavuk', ten='ten', agiz=0., goz=(0.5, 0), kas=0., sakal=1, renk='ak', egim=0., yanak=0., sakal_renk=None):
    """Baş yerel: yarıçap ~50, ortası (0,0). agiz 0..1 açık; kas -1 çatık .. 1 kalkık."""
    K = lambda P, e, **k: L.cizgi(D(P), e*s, **k)
    yuz = egri([(-34, -34), (6, -44), (36, -30), (41, -10), (43, 6), (38, 24+agiz*8), (30, 42+agiz*16), (4, 54+agiz*18), (-28, 40+agiz*6), (-42, 6)], True, 8); L.bicim(D(yuz), ten, kenar=.42, gen=20*s, kont=3*s, kat=[(D(egri([(-18, 24), (-4, 34), (2, 46)])), .4)], katg=9*s)
    L.bicim(D(egri([(-34, -6), (-46, -12), (-50, 4), (-40, 16), (-32, 10)], True, 6)), ten, kenar=.5, gen=8*s, kont=2.6*s); K(egri([(-44, -4), (-40, 2), (-42, 8)]), 1.8, guc=.7)
    if sakal:                                                             # sakal: kütle, üstüne ince teller
        sr = sakal_renk or RENK['koyu']*1.5; u = 44*sakal; sk = egri([(-38, 6), (-36, 38), (-20, 62+u*.5), (10, 62+u+agiz*16), (30, 56+u*.5+agiz*16), (40, 34+agiz*14), (37, 25+agiz*10), (24, 32+agiz*16), (6, 30+agiz*14), (-8, 26), (-24, 14)], True, 7); L.bicim(D(sk), sr, yog=.9, kenar=.5, gen=12*s, kont=2.2*s)
        for i in range(9): q = i/8; K(egri([(-32+q*60, 24+q*8+agiz*10*q), (-28+q*54, 46+u*.3+agiz*12*q), (-14+q*36, 58+u*(.55+.4*np.sin(q*3.1))+agiz*14*q)]), 1.7, guc=.8, uc=(.4, .05))
    if agiz > .06: L.bicim(D(elips(22, 25+agiz*9, 9+agiz*7, 2.5+agiz*13, .1)), 'koyu', yog=2.6, kenar=.6, gen=5*s, kont=2.2*s); L.bicim(D(elips(21, 30+agiz*17, 6+agiz*3, 1+agiz*4.5, .1)), 'kizil', yog=.7, kenar=.2, gen=4*s, kont=0) if agiz > .3 else None
    else: K(egri([(10, 24), (22, 26), (33, 22)]), 3, uc=(.2, .2))
    if sakal: K(egri([(38, 14), (28, 12.5), (16, 17), (2, 26), (-6, 34)]), 7.5, uc=(.6, .05)); K(egri([(37, 14), (41, 20), (42, 28)]), 5, uc=(.8, .05))
    kd = -kas*7
    for gx, gw in ((9, 13.5), (34, 9)):
        ac = 1+.45*max(kas, 0); L.bicim(D(egri([(gx-gw, -8), (gx, -8-9*ac), (gx+gw, -8), (gx, -8+6.5*ac)], True, 8)), 'ak', kenar=.18, gen=5*s, kont=2.6*s); r = 5.2-1.0*max(kas, 0); L.bicim(D(elips(gx+goz[0]*gw*.42, -8.8+goz[1]*4, r*(.8 if gw < 10 else 1), r+.6)), 'koyu', yog=3, kenar=.4, gen=3*s, kont=0)
        K(egri([(gx-gw-2, -8), (gx, -18-9*(ac-1)), (gx+gw+2, -8)]), 3.6, uc=(.3, .2)); K(egri([(gx-gw*.8, 1), (gx, 4+4*(ac-1)), (gx+gw*.8, 0)]), 1.6, guc=.55)
    K(egri([(-8, -21+kd*.7), (6, -28+kd*1.3), (22, -21+kd*.4-min(kas, 0)*6)]), 6.5, uc=(.25, .4)); K(egri([(27, -21+kd*.4-min(kas, 0)*6), (36, -27+kd*1.2), (44, -20+kd)]), 5.5, uc=(.5, .2))
    L.bicim(D(egri([(24, -14), (30, -4), (42, 8), (40, 15), (30, 16), (21, 12), (22, 2)], True, 7)), ten, kenar=.3, gen=7*s, kont=0); K(egri([(27, -16), (31, -4), (43, 7), (41, 15), (32, 16)]), 2.9, uc=(.3, .3)); K(egri([(24, 9), (21, 14), (27, 17)]), 2.2, uc=(.2, .2))
    if tip == 'kavuk':                                                    # büyük beyaz sarık, içinden çıkan külah
        L.bicim(D(egri([(-20, -64), (-14, -108), (4, -122), (20, -106), (22, -64)], True, 7)), 'kizil' if renk == 'ak' else renk, yog=.75, kenar=.6, gen=12*s, kont=2.8*s)
        sr = egri([(-56, -34), (-62, -62), (-40, -88), (0, -94), (38, -84), (56, -58), (48, -32), (20, -28), (-10, -26), (-40, -22)], True, 7); k_ = [egri(q) for q in ([(-55, -36), (-30, -52), (8, -54), (50, -36)], [(-60, -52), (-34, -70), (6, -71), (55, -52)], [(-50, -76), (-24, -84), (10, -84), (44, -76)], [(-26, -28), (-6, -48), (4, -72), (-4, -93)], [(-4, -28), (16, -48), (26, -70), (20, -90)])]
        L.bicim(D(sr), 'ak', kenar=.34, gen=16*s, kont=3.2*s, kat=[(D(q), .5) for q in k_], katg=6*s, katk=.35)
        for i, q in enumerate(k_): K(q, 2.3, guc=.8, uc=(.2, .1))
    if tip == 'kulah':
        L.bicim(D(egri([(-42, -30), (-36, -66), (-14, -104), (-26, -128), (6, -116), (34, -70), (42, -30), (0, -38)], True, 7)), renk, kenar=.6, gen=16*s, kont=3*s, kat=[(D(egri([(-28, -60), (0, -70), (30, -58)])), .5), (D(egri([(-16, -92), (4, -92), (16, -86)])), .6)], katg=8*s); L.bicim(D(egri([(-48, -28), (-44, -46), (0, -54), (42, -44), (47, -26), (0, -36)], True, 7)), 'boz', kenar=.6, gen=9*s, kont=2.8*s)
def kol(L, D, s, omuz, dirsek, el, renk, yog=.85, en=(27, 25, 21), ten='ten', avuc=None, parmak=0., kat=1):
    """Bol yenli kol; el yumruk ya da açık (parmak 0..1)."""
    K = lambda P, e, **k: L.cizgi(D(P), e*s, **k); m = egri([omuz, dirsek, el], n=12); u = np.linspace(0, 1, len(m)); w = np.interp(u, [0, .5, 1], en); d = m[-1]-m[-4]; d = d/np.hypot(*d); n = np.array([-d[1], d[0]]); e = m[-1]
    H = e+d*20
    if parmak > .15:
        for i, a in enumerate(np.linspace(-.62, .55, 4)): a *= parmak; v = d*np.cos(a)+n*np.sin(a); p = boru(np.array([H+v*3, H+v*(17+3*(i in (1, 2))), H+v*(29+4*(i in (1, 2)))]), [5.4, 4.8, 3.6]); L.bicim(D(p), ten, kenar=.35, gen=5*s, kont=2.1*s)
        v = d*.35-n*.94; L.bicim(D(boru(np.array([H+v*3, H+v*14, H+v*21+d*4]), [5.8, 5, 4])), ten, kenar=.35, gen=5*s, kont=2.1*s)
    L.bicim(D(elips(*H, 16, 13.5, np.arctan2(d[1], d[0]))), ten, kenar=.4, gen=8*s, kont=2.4*s)
    if parmak <= .15:
        for i in range(3): q = H+d*(7)+n*(-7+i*7); K(np.array([q-d*5, q+d*5]), 2, guc=.8)
    P = boru(m, w); P = P[:]; k = []
    for q in (.22, .40, .52, .64, .82): j = int(q*(len(m)-1)); g = np.gradient(m, axis=0)[j]; g /= np.hypot(*g); nn = np.array([-g[1], g[0]]); k.append((egri([m[j]+nn*w[j]*.95-g*5, m[j]+g*8, m[j]-nn*w[j]*.95-g*3]), .8*kat))
    L.bicim(D(P), renk, yog=yog, kenar=.6, gen=15*s, kont=3.4*s, kat=[(D(a), g) for a, g in k], katg=11*s, eri=D([m[0]-(m[3]-m[0])*1.2, m[4]]))
    for a, g in k[1:4]: K(a[2:-4], 2.2, guc=.75)
    j = e; L.bicim(D(egri([e-n*(w[-1]+3)-d*5, e-n*(w[-1]+2)+d*7, e+d*10, e+n*(w[-1]+2)+d*7, e+n*(w[-1]+3)-d*5, e-d*2], True, 5)), 'ak', kenar=.4, gen=7*s, kont=2.6*s)
def kaftan(L, D, s, renk='kir', yog=.85, omuz=52, etek=92, boy=230, kusak='altin', salla=0., sakal=1, on=True, egim=0.):
    """Gövde: boyun (0,0), etek ucu boy aşağıda. salla etek ucunu yana atar."""
    K = lambda P, e, **k: L.cizgi(D(P), e*s, **k); q = salla; b = boy; bel = b*.46
    P = egri([(-16, -10), (-omuz, 14), (-omuz-10, 60), (-omuz-4+q*.2, bel), (-etek*.86+q*.6, b*.76), (-etek+q, b), (-etek*.45+q, b+10), (0+q, b+4), (etek*.5+q, b+11), (etek+q, b-1), (etek*.84+q*.6, b*.74), (omuz+6+q*.2, bel), (omuz+8, 58), (omuz-2, 12), (18, -10)], True, 7)
    kt = [(D(egri([(x0, bel+12), (x0*1.25+q*.4, b*.7), (x0*1.55+q, b*1.0)])), g) for x0, g in ((-44, .7), (-22, .9), (0, .6), (21, .9), (43, .7))]+[(D(egri([(-omuz+4, 24), (-14, 56), (6, bel-8)])), .8), (D(egri([(-omuz+2, 58), (-22, 80), (0, bel-4)])), .8), (D(egri([(omuz-4, 26), (28, 60), (14, bel-8)])), .7)]
    r = L.bicim(D(P), renk, yog=yog, kenar=.6, gen=30*s, kont=3.8*s, kat=kt, katg=15*s, katk=.55)
    for i, (a, g) in enumerate(kt):
        L.cizgi(a[2:], (3.2 if i % 2 else 2.4)*s, guc=.85, uc=(.05, .5))
    for i, (x0, w0) in enumerate(((-72, 26), (-34, 30), (14, 30), (56, 24))):   # etek ucunda S kıvrımları
        u = (x0+q, b+4-i % 2*2); K(egri([(u[0]-w0*.5, u[1]), (u[0]-w0*.62, u[1]-26), (u[0]-w0*.1, u[1]-44), (u[0]+w0*.28, u[1]-22), (u[0]+w0*.05, u[1]-6)]), 2.8, guc=.85, uc=(.4, .05))
    if on: K(egri([(12, -4), (4, 40), (8, bel), (14+q*.4, b*.75), (10+q, b+4)]), 3, guc=.85); K(egri([(-14, -6), (2, 22), (12, 0)]), 3)
    if kusak:
        ks = egri([(-omuz-6+q*.15, bel-10), (0, bel+2), (omuz+7+q*.15, bel-12), (omuz+6+q*.2, bel+12), (0, bel+26), (-omuz-6+q*.2, bel+13)], True, 7)
        if kusak == 'altin': L.bicim(D(ks), 'sari', kont=0); L.yaldiz(D(ks)); K(ks, 2.8); [K(egri([(-omuz+4, bel-2+i*8), (0, bel+9+i*8), (omuz-2, bel-4+i*8)]), 1.7, guc=.7) for i in range(2)]
        else: L.bicim(D(ks), kusak, kenar=.6, gen=9*s, kont=2.8*s)
    return r
def ayak(L, D, s, x, y, yon=1): L.bicim(D(egri([(x-20*yon, y-16), (x-22*yon, y+6), (x+10*yon, y+10), (x+40*yon, y+7), (x+48*yon, y-10), (x+26*yon, y-10), (x+8*yon, y-22)], True, 6)), 'odun', yog=1.2, kenar=.7, gen=9*s, kont=2.8*s)
