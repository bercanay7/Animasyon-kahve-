"""Şehrazat, kız kardeşi ve kralın elleri. Yerel birim: baş yaklaşık 300 birim boy."""
from isik import *
TEN, TENG, SAC, SACI, NAR, NARK, ALT, INCI = R('c98d66'), R('8a4f3d'), R('1a1116'), R('5b3322'), R('a3202c'), R('5c1019'), R('d9a441'), R('f0e0c4')
def uzuv(P, G, n=14, yuv=True):
    """noktalar ve kalınlıklar -> yumuşak dolu yol (parmak, kol)"""
    P = np.array(P, float); q = egri(P); m = skia.PathMeasure(q, False); L = m.getLength(); a, no, g = [], [], []; dd = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; dd /= dd[-1]
    for i in range(n+1):
        p, t = m.getPosTan(L*i/n); a.append((p.x(), p.y())); no.append((-t.y(), t.x())); g.append(np.interp(i/n, dd, G)/2)
    a, no, g = np.array(a), np.array(no), np.array(g)[:, None]; s, e = a+no*g, a-no*g; K = []
    if yuv:
        t = np.arctan2(no[-1][1], no[-1][0]); K = [a[-1]+g[-1]*np.array([math.cos(t-w), math.sin(t-w)]) for w in np.linspace(.3, math.pi-.3, 6)]
    B = []
    if yuv: t = np.arctan2(-no[0][1], -no[0][0]); B = [a[0]+g[0]*np.array([math.cos(t-w), math.sin(t-w)]) for w in np.linspace(.3, math.pi-.3, 6)]
    return egri([*s, *K, *e[::-1], *B], True, .5)
def birlik(L):
    q = L[0]
    for x in L[1:]:
        try: q = skia.Op(q, x, skia.PathOp.kUnion_PathOp) or q
        except RuntimeError: y = skia.Path(q); y.addPath(x); q = y
    return q
SEH_R = dict(orta=R('c8862a'), ortk=R('7a4a14'), kaf=R('1f6f78'), kafk=R('0f3a44'), sac=SAC, ten=TEN, sus=R('e6b45a'))
DUN_R = dict(orta=R('7f9a62'), ortk=R('45592f'), kaf=R('8a4a6e'), kafk=R('4a2540'), sac=R('24140f'), ten=R('d29a74'), sus=R('d8b070'))
def sehrazat(v, x, y, sc=1., bak=(0, 0), kirp=0., agiz=0., gul=0., kas=0., don=0., eg=0., isik=1., gun=.7, t=0., kol=None, rk=SEH_R, kucuk=0.):
    """x, y: boyun çukuru (ekran). bak: göz yönü -1..1, don: baş dönüşü -1..1 (sağa artı), isik: fener payı"""
    F = lambda f: f*isik
    with v.yer(x, y, sc):
        ne = 2.2*math.sin(t*1.7)                                         # nefes
        # arkada: saçın kütlesi, üstünde geriye düşen ince örtü
        SAC, TEN = rk['sac'], rk['ten']
        tul = egri([(-64, -338), (0, -356), (66, -338), (122, -262), (146, -140), (190, 0), (262, 150), (322, 520), (-322, 520), (-258, 150), (-184, 0), (-142, -140), (-118, -262)], True)
        v.dol(tul, rk['orta'], ((-240, 0), (250, 0), F(.10), F(.74)), .55)
        with v.icinde(tul):
            for s_ in (-1, 1):
                for j in range(5): v.isik(uzuv([(s_*(104+6*j), -250), (s_*(140+12*j), -70), (s_*(186+22*j), 100), (s_*(240+28*j), 420)], [3, 7, 11, 15]), F(.06 if j % 2 else (.95 if s_ > 0 else .26)), .4, .5, 4)
        sac = egri([(-96, -180), (-104, -270), (-70, -322), (0, -338), (72, -322), (106, -270), (100, -180), (122, -80), (142, 30), (110, 110), (-110, 110), (-140, 30), (-118, -80)], True); v.dol(sac, SAC, ((-140, 0), (150, 0), F(.12), F(.62)), .4)
        # boyun
        boyun = egri([(-40, -110), (42, -110), (46, -40), (74, 0), (120, 26), (0, 90), (-120, 26), (-72, 0), (-44, -40)], True); v.dol(boyun, TEN, ((-60, 0), (62, 0), F(.16), F(.80)), .5)
        v.isik(egri([(-60, -100), (46, -100), (40, -62), (-6, -30), (-60, -10)], True), F(.07), .22, .8, 9)          # çene gölgesi
        v.cz([(-10, 22), (-34, 14), (-66, 10)], 4, TENG, .1, .1, F(.3), .4, al=.6); v.cz([(12, 22), (36, 14), (68, 9)], 4, TENG, .1, .1, F(.5), .4, al=.6)
        # diz çökmüş eteğin yere yayılan ucu
        v.dol(elips(0, 560, 400, 58), R('0c0812'), .02, .08, al=.55)
        et = egri([(-236, 300), (-268, 440), (-352, 540), (-300, 584), (-170, 574), (-70, 598), (60, 582), (176, 600), (290, 580), (350, 540), (272, 440), (238, 300)], True, .45); v.dol(et, rk['kaf'], ((-300, 400), (320, 500), F(.10), F(.80)), .5)
        with v.icinde(et):
            for a_, b_, f_ in ((-250, -300, .05), (-120, -150, .08), (30, 40, .14), (160, 190, .2)): v.isik(uzuv([(a_*.7, 420), (a_, 520), (b_, 610)], [8, 22, 34]), F(f_), .25, .7, 9)
        v.cz([(-352, 540), (-300, 580), (-170, 570), (-70, 594), (60, 578), (176, 596), (290, 576), (350, 540)], 9, rk['sus'], .4, .4, F(.6), .6)
        # gövde: kaftan
        gov = egri([(-70, 2), (-132, 22), (-196, 62), (-226, 160), (-236, 330), (-250, 540), (250, 540), (238, 330), (228, 160), (198, 60), (134, 20), (72, 0), (34, 60), (2, 118+ne), (-30, 60)], True, .4)
        v.dol(gov, rk['kaf'], ((-230, 60), (230, 140), F(.14), F(.95)), .6)
        with v.icinde(gov):
            for P, w, f in (([(-150, 40), (-120, 180), (-150, 380), (-140, 540)], 46, .06), ([(-40, 130), (-60, 280), (-30, 540)], 34, .14), ([(70, 110), (54, 280), (90, 540)], 30, .22), ([(180, 70), (150, 220), (176, 400), (160, 540)], 40, .26)): v.isik(uzuv(P, [w*.4, w, w*1.3, w*1.4][:len(P)]), F(f), .25, .75, 10)
            for P, f in (([(210, 80), (206, 220), (222, 420)], 1.), ([(110, 60), (96, 240), (124, 520)], .95), ([(14, 150), (6, 320), (30, 540)], .7)): v.isik(uzuv(P, [4, 13, 18]), F(f), .8, .8, 8)
            # nar dalı işlemesi
            for i in range(30):
                a, b = (i*97) % 440-220, (i*61) % 420+90; u = (a+220)/440
                with v.yer(a, b, 1, i*1.7): v.dol(egri([(0, -11), (5, 0), (0, 9), (-5, 0)], True), rk['sus'], F(.15+.8*u), .6, al=.55)
        yaka = egri([(-74, 0), (-34, 62), (2, 122+ne), (36, 62), (76, -2)]); v.cz(yaka, 19, rk['kafk'], .8, .8, F(.4), .4); v.cz(yaka, 12, rk['sus'], .8, .8, F(.75), .7)
        for i, p in enumerate(ornek(yaka, 15)): v.dol(elips(p[0], p[1], 2.7), INCI, F(.35+.045*i), .9)
        # baş
        d = don*17
        with v.yer(0, -70, 1., eg):
            with v.yer(0, 70):
                kul = elips(97+d*.2, -186, 13, 23); v.dol(kul, TEN, F(.8), .5); v.isik(elips(97+d*.2, -184, 6, 13), F(.4), .3, .8, 2)
                yuz = egri([(-88+d*.25, -196), (-84+d*.25, -262), (-50, -302), (2, -312), (54, -302), (88+d*.25, -260), (91+d*.25, -196), (82+d*.45, -138), (56+d*.8, -92), (22+d, -65), (d, -60), (-22+d, -65), (-54+d*.8, -93), (-80+d*.45, -140)], True, .5)
                v.dol(yuz, TEN, ((-86, -150), (84, -168), F(.20), F(.97)), ((.42), (.66)))
                with v.icinde(yuz):
                    v.isik(egri([(-100, -330), (-34+d, -330), (-40+d, -262), (-20+d, -214), (-34+d, -178), (-44+d, -140), (-22+d, -104), (-18+d, -50), (-110, -40)], True), F(.10), .32, .62, 13)
                    v.isik(egri([(-120, -330), (120, -330), (100, -262), (56, -272), (0, -284), (-56, -270), (-100, -250)], True), F(.10), .3, .7, 9)          # saç gölgesi
                    v.isik(elips(52+d, -150, 27, 21), F(1.), .75, .5, 13); v.ton(elips(56+d, -146, 30, 20), R('d0604a'), .42, 12); v.ton(elips(-54+d, -146, 26, 18), R('a8433a'), .38, 12)
                    v.isik(elips(d+4, -74, 14, 8), F(.95), .7, .55, 5)
                # burun
                bx = d*1.35
                v.isik(egri([(bx-3, -218), (bx-17, -168), (bx-24, -146), (bx-10, -138), (bx-2, -160)], True), F(.09), .3, .72, 4); v.isik(uzuv([(bx+5, -212), (bx+7, -176), (bx+8, -154)], [6, 8, 13]), F(1.), .85, .8, 3)
                v.cz([(bx-19, -147), (bx-14, -138), (bx-3, -141), (bx+3, -136), (bx+11, -141), (bx+18, -148)], 4.6, TENG, .2, .2, F(.35), .45); v.dol(elips(bx-9, -140.5, 4.2, 2.3), SAC, F(.2), .2, al=.75); v.dol(elips(bx+10, -141, 4.2, 2.3), SAC, F(.3), .2, al=.75)
                # gözler
                for s_ in (-1, 1):
                    ex, ey = s_*44+d*1.1, -193; w = 29*(1-.10*don*s_); a_ = 14.5*(1-kirp)+.6-3.5*gul*(1-kirp); al_ = 8.5*(1-kirp)+.4-2.*gul
                    ic, dis = (ex-s_*w*.98, ey+4), (ex+s_*w*1.12, ey-3); ust = [ic, (ex-s_*w*.5, ey-a_*.78), (ex+s_*w*.1, ey-a_), (ex+s_*w*.7, ey-a_*.72), dis]; alt = [dis, (ex+s_*w*.55, ey+al_*.75), (ex, ey+al_), (ex-s_*w*.55, ey+al_*.8), ic]
                    v.isik(egri([(ex-s_*w*1.1, ey-4), (ex, ey-29), (ex+s_*w*1.3, ey-19), (ex+s_*w*1.2, ey+2)], True), F(.16 if s_ < 0 else .40), .35, .62, 6)
                    goz = egri(ust+alt[1:-1], True, .5); f = .30 if s_ < 0 else .85
                    if kirp < .85:
                        v.dol(goz, R('e9dcc6'), F(f), .72)
                        with v.icinde(goz):
                            ix, iy = ex+bak[0]*11, ey-1.5+bak[1]*6; v.dol(elips(ix, iy, 13.2), R('4a2614'), F(f*.95), .55); v.dol(elips(ix, iy, 13.2), R('1a0d08'), F(.3), .3, al=.35); v.dol(elips(ix+3, iy+4, 8, 6.4), R('9a5626'), F(f), .6, al=.8); v.dol(elips(ix, iy, 6.6), R('0b0709'), .05, .05); v.isik(egri([ic, (ex, ey-a_-3), dis, (ex, ey-a_+8)], True), F(.06), .2, .7, 3)
                            v.dol(elips(ix+4.6, iy-3.6, 3.1), R('fff4dd'), F(1.), .9, F(.10))
                    v.cz([ic]+ust[1:-1]+[dis, (dis[0]+s_*9, dis[1]-6)], 7.6, SAC, .25, .15, F(.10), .25)
                    v.cz(alt[::-1], 2.8, TENG, .2, .3, F(.3), .4, al=.85)
                    v.cz([(ex-s_*w*.8, ey-a_*.7-8), (ex+s_*4, ey-a_-9), (ex+s_*w*1.05, ey-a_*.5-7)], 3., TENG, .1, .1, F(.3), .4, al=.65)
                    ky = -229-9*kas-(3*gul); v.cz([(ex-s_*w*.95, ky+5), (ex-s_*w*.3, ky-2), (ex+s_*w*.6, ky-6), (ex+s_*w*1.42, ky+7)], 7.4, SAC, .5, .05, F(.22 if s_ < 0 else .5), .35)
                # ağız
                mx, my = d*1.15, -107; w = 28+7*gul; o = agiz*15; g = gul*6
                ust = [(mx-w, my-g), (mx-w*.5, my-7), (mx-6, my-11.5), (mx, my-8.5), (mx+6, my-11.5), (mx+w*.5, my-7), (mx+w, my-g)]; orta_u = [(mx+w*.5, my+1-g*.1), (mx, my+2), (mx-w*.5, my+1-g*.1)]; orta_a = [(mx-w*.5, my+1+o*.75), (mx, my+3+o), (mx+w*.5, my+1+o*.75)]
                if agiz > .04: v.dol(egri([(mx-w*.9, my-g*.8)]+[(mx-w*.5, my-1), (mx, my), (mx+w*.5, my-1)]+[(mx+w*.9, my-g*.8)]+orta_a[::-1], True), R('2a0a0e'), F(.25), .2); v.dol(egri([(mx-w*.55, my+1), (mx, my+2.6), (mx+w*.55, my+1), (mx, my-1)], True), R('e9dcc6'), F(.6), .6, al=min(1, agiz*2.4))
                v.dol(egri(ust+orta_u, True, .4), R('8e2b2e'), ((mx-w, my), (mx+w, my), F(.22), F(.72)), .5)
                v.dol(egri([(mx-w*.92, my-g*.8+o*.3)]+orta_a+[(mx+w*.92, my-g*.8+o*.3), (mx+w*.5, my+11+o), (mx, my+15+o), (mx-w*.5, my+11+o)], True, .4), R('a83a38'), ((mx-w, my), (mx+w, my), F(.28), F(.92)), .55)
                v.isik(elips(mx+7, my+8+o, 9, 3), F(1.), .9, .55, 2.5); 
                if agiz <= .04: v.cz([(mx-w-2, my-g-1), (mx-w*.5, my+.6), (mx, my+2), (mx+w*.5, my+.6), (mx+w+2, my-g-1)], 3.6, R('3c1014'), .3, .3, F(.2), .3)
                v.isik(elips(mx, my+27+o, 17, 5), F(.16), .3, .45, 5)
                # öndeki saç: ortadan ayrık, şakağı örtüp kulağın önünden iner
                for s_ in (-1, 1):
                    q = egri([(d*.4+s_*1, -300), (s_*26+d*.4, -292), (s_*58+d*.35, -264), (s_*80+d*.3, -224), (s_*88+d*.2, -176), (s_*86+d*.2, -128), (s_*96, -84), (s_*126, -84), (s_*122, -190), (s_*112, -276), (s_*62, -334), (0, -346)], True, .5); v.dol(q, SAC, F(.10) if s_ < 0 else ((10, -300), (124, -180), F(.16), F(.46)), .4)
                    with v.icinde(q):
                        for i in range(8): u = i/7; v.cz([(d*.4+s_*2, -302-36*u), (s_*(30+16*u), -296-34*u), (s_*(64+26*u), -262-30*u), (s_*(86+22*u), -200-14*u), (s_*(88+28*u), -90)], 3.2, SACI, .1, .1, F((.12 if s_ < 0 else .30)+.22*u*(s_ > 0)), .5, al=.6)
                # örtünün alna oturan ince kenarı
                z = egri([(-112+d*.1, -250), (-84+d*.2, -312), (d*.3, -346), (86+d*.2, -312), (114+d*.1, -250)]); v.cz(z, 15, rk['ortk'], .5, .5, F(.42), .5); v.cz(z, 9, rk['orta'], .5, .5, F(.72), .6)
                for i, p in enumerate(ornek(z, 15)): v.dol(elips(p[0], p[1], 2.7), INCI, F(.18+.05*i), .8)
                if not kucuk: v.dol(egri([(97+d*.2, -140), (102+d*.2, -124), (97+d*.2, -110), (92+d*.2, -124)], True), ALT, F(1.), .8, F(.2))
        # omuzdan öne inen iki geniş dalga
        for s_ in (-1, 1):
            for j, (x0, ge, bo, fz) in enumerate(((106, 56, 330, .3), (92, 46, 230, 1.5)) if not kucuk else ((104, 40, 250, .3),)):
                P = [(s_*(x0+u*16+(5+13*u)*math.sin(u*6.2+fz)+1.5*math.sin(t*1.3+u*3+j)*u-(10 if j else 4)*(1-min(1, u*3.2))**2), -290+u*(bo+172)) for u in np.linspace(0, 1, 12)]; G_ = [4, ge*.30, ge*.56, ge*.80, ge*.96, ge*1.06, ge*1.08, ge*1.04, ge*.94, ge*.76, ge*.46, 6]; q = uzuv(P, G_, 26); f0 = (.10 if s_ < 0 else .46)+.06*j*(s_ > 0); v.dol(q, SAC, F(f0), .4)
                with v.icinde(q):
                    for w in np.linspace(-.42, .42, 7): v.cz([(x+w*g, y) for (x, y), g in zip(P, G_)], 2.6, SACI, .1, .1, F((.16 if s_ < 0 else .62)-.35*abs(w-.12*s_)), .5, al=.7)
def el(v, x, y, sc=1., rot=0., ayna=1, poz='acik', isik=1., yen=NAR, t=0.):
    """zarif el: bilek (0,0), parmaklar yukarı. poz: acik | isaret | yassi | kapali"""
    F = lambda f: f*isik
    PZ = dict(acik=[(-31, -92, -.32, 62), (-11, -104, -.10, 74), (11, -103, .08, 70), (31, -92, .28, 56)], isaret=[(-28, -92, -.12, 84), (-10, -98, .5, 26), (10, -96, .5, 24), (27, -88, .5, 20)], yassi=[(-24, -96, -.02, 70), (-8, -102, 0, 82), (8, -101, .0, 78), (23, -92, .02, 64)], kapali=[(-26, -86, .3, 26), (-9, -92, .3, 28), (9, -90, .3, 26), (25, -82, .3, 22)])[poz]
    BP = dict(acik=[(-30, -40), (-62, -66), (-84, -100)], isaret=[(-30, -40), (-46, -70), (-26, -92)], yassi=[(-28, -40), (-44, -70), (-46, -104)], kapali=[(-30, -40), (-44, -66), (-18, -80)])[poz]
    with v.yer(x, y, sc, rot, ayna):
        kol = egri([(-78, 236), (-66, 150), (-46, 70), (-34, 3), (0, 12), (34, 3), (46, 70), (66, 150), (78, 236)], True, .45); agz = egri([(-34, 3), (0, 12), (34, 3), (0, -5)], True)
        bil = uzuv([(0, 70), (0, 20), (0, -14)], [50, 46, 50]); avuc = egri([(-24, 0), (-38, -30), (-40, -70), (-34, -98), (0, -110), (34, -98), (38, -62), (26, -10), (0, 6)], True); L = [avuc, bil, uzuv(BP, [30, 24, 15])]
        for bx, by, a, b in PZ: a += .02*math.sin(t*2+bx); L.append(uzuv([(bx*.9, by+18), (bx+math.sin(a)*b*.5, by-math.cos(a)*b*.5), (bx+math.sin(a*1.35)*b, by-math.cos(a*1.35)*b)], [20.5, 18, 12]))
        v.dol(agz, KOY if 'KOY' in globals() else R('1a0d08'), F(.1), .1); q = birlik(L); v.dol(q, TEN, ((-50, -60), (46, -60), F(.32), F(1.)), .6)
        with v.icinde(q):
            v.isik(egri([(-60, 60), (-60, -110), (-22, -96), (-16, -40), (-24, 60)], True), F(.16), .35, .6, 10)
            for bx, by, a, b in PZ: v.cz([(bx*.9-9, by+20), (bx-9.5, by+2), (bx-9.5+math.sin(a)*b*.5, by-math.cos(a)*b*.5)], 3.2, TENG, .1, .1, F(.3), .4, al=.75)
        v.dol(kol, yen, ((-70, 60), (70, 60), F(.2), F(.9)), .55)
        with v.icinde(kol): v.isik(uzuv([(-16, 20), (-24, 120), (-30, 240)], [10, 26, 40]), F(.12), .3, .7, 9)
        v.cz([(-31, 4), (0, 12), (31, 4)], 10, ALT, .9, .9, F(.75), .7)
TK, TKG, TKT = R('ad7551'), R('5e3426'), R('dcae90'); KF, KFK = R('3a2f5c'), R('1b1530')
def _yen(v, F, P, ke):
    """kaftanın kolu ve işlemeli ağzı. P: dolu biçim, ke: ağız eğrisi"""
    yen = egri(P, True, .4); v.dol(yen, KF, ((90, 100), (330, 60), F(.66), F(.12)), .5)
    with v.icinde(yen):
        for P_, w, f in (([(210, 60), (246, 150), (220, 270)], 26, .07), ([(300, 0), (330, 120), (310, 260)], 34, .04)): v.isik(uzuv(P_, [w*.4, w, w]), F(f), .2, .8, 9)
    v.cz(ke, 27, R('6b4a1e'), .85, .85, F(.45), .5); v.cz(ke, 19, ALT, .85, .85, F(.62), .65)
    for p in ornek(egri(ke), 9): v.dol(elips(p[0], p[1], 3.6), KFK, F(.4), .4)
SC = 1.22; EX = 236                                                    # el büyüklüğü, karenin kenarından içeri
def _yer(v, ta, x, y, rot): return v.yer(W/2+ta*(W/2-EX)+ta*x, 1000+y, SC, rot*ta, ta)
def parmaklar(v, ta=1, x=0., y=0., rot=0., isik=1., gun=.6, t=0., ust=-17.):
    """nesnenin arkasından gelip üst kenarına dolanan dört parmak (tırnak bize bakar). ust: nesnenin üst kenarı (yerel)"""
    F = lambda f: f*isik
    with _yer(v, ta, x, y, rot):
        for i, (px, bo, g) in enumerate(((122, 13, 44), (79, 21, 50), (31, 24, 52), (-17, 18, 49))):       # bitişik, eğik, uçları bize kıvrılmış: kavrayan yumruk
            q = uzuv([(px-9, ust+27), (px-5, ust+10), (px+4, ust-bo*.62), (px+17, ust-bo*.80), (px+27, ust+6)], [g*.74, g*.92, g*1.02, g*1.0, g*.9], 20); v.dol(q, TK, ((px-g*.5, 0), (px+g*.7, 0), F(.80), F(.20)), .55)
            with v.icinde(q):
                v.isik(uzuv([(px-14, ust+6), (px-6, ust-bo*.75), (px+12, ust-bo-6)], [9, 13, 9], 12), F(1.), .85, .5, 6); v.isik(egri([(px+16, ust+30), (px+22, ust-6), (px+34, ust-bo-20), (px+52, ust-bo), (px+46, ust+30)], True), F(.16), .3, .55, 6)
                v.dol(egri([(px-g*.40, ust+30), (px-g*.44, ust+13), (px-g*.16, ust+3), (px+g*.14, ust+9), (px+g*.13, ust+30)], True), TKT, F(.62), .65, al=.72)
                for d in (0, 7): v.cz([(px-g*.40, ust-bo*.45-d), (px-2, ust-bo*.62-3-d), (px+g*.32, ust-bo*.62-d)], 2.4, TKG, .1, .1, F(.35), .4, al=.5)
            v.cz([(px-g*.60, ust+20), (px-g*.56, ust+2), (px-g*.40, ust-bo*.9), (px-g*.04, ust-bo-g*.36)], 3.6, TKG, .1, .1, F(.16), .3, al=.85)
def avuc_bas(v, ta=1, x=0., y=0., rot=0., isik=1., gun=.6, bas=0., t=0., yuzuk=True, it=0.):
    """nesnenin önünde kalan: avuç yastığı, başparmak, bilek ve kol. bas: bastırır, it: içeri uzanır (kılıcı iter / telefona dokunur)"""
    F = lambda f: f*isik
    with _yer(v, ta, x, y, rot):
        b = bas*6; o = it
        kol = egri([(96, 40), (150, 30), (230, 92), (330, 180), (300, 330), (120, 300), (60, 170)], True); v.dol(kol, TK, ((40, 60), (250, 100), F(.60), F(.14)), .5)
        avuc = egri([(30, 40), (72, 6), (126, 0), (168, 20), (206, 90), (190, 190), (90, 210), (26, 150), (8, 76)], True); v.dol(avuc, TK, ((0, 60), (200, 90), F(.70), F(.20)), .52)
        bp = uzuv([(146, 104), (96, 62), (30-o*.5, 36+b), (-30-o, 33+b*1.4), (-60-o, 35+b*1.6)], [112, 92, 62, 54, 44], 24); v.dol(bp, TK, ((-90, 20), (150, 60), F(.96), F(.30)), .64)
        with v.icinde(bp):
            v.isik(uzuv([(150, 160), (84, 116), (20, 70+b), (-80-o, 64+b)], [80, 52, 26, 18]), F(.13), .3, .75, 10); v.isik(uzuv([(80, 24), (20-o*.5, 12+b), (-56-o, 14+b)], [9, 12, 12]), F(1.), .9, .7, 6)
            v.dol(egri([(-82-o, 27+b*1.6), (-70-o, 15+b*1.6), (-44-o, 15+b*1.5), (-34-o, 27+b*1.5), (-43-o, 41+b*1.5), (-70-o, 42+b*1.6)], True), TKT, F(.92), .8, al=.85); v.cz([(-40-o, 13+b*1.4), (-31-o, 27+b*1.4), (-39-o, 43+b*1.4)], 3, TKG, .3, .3, F(.4), .4, al=.75)
            for dx in (0, 10): v.cz([(20+dx-o*.5, 6+b), (25+dx-o*.5, 24+b), (20+dx-o*.5, 42+b)], 2.8, TKG, .1, .1, F(.4), .4, al=.5)
            v.cz([(108, 118), (92, 92), (62, 78)], 3, TKG, .1, .1, F(.3), .4, al=.5)
        v.cz([(146, 128), (170, 118), (196, 122)], 3.4, TKG, .1, .1, F(.2), .3, al=.6)
        if yuzuk and ta > 0: v.cz([(52-o*.3, 8+b), (60-o*.3, 40+b), (50-o*.3, 74+b)], 15, ALT, .8, .8, F(.8), .7); v.dol(egri([(42-o*.3, 28+b), (56-o*.3, 18+b), (70-o*.3, 30+b), (66-o*.3, 50+b), (46-o*.3, 52+b)], True), R('1d5a60'), F(.95), .7); v.dol(elips(53-o*.3, 30+b, 3.6), INCI, F(1.), .8, F(.3), .8)
        _yen(v, F, [(186, 176), (218, 96), (270, 40), (470, -20), (520, 330), (120, 330), (150, 240)], [(142, 262), (178, 182), (216, 96), (272, 36)])
def el_diz(v, ta=1, x=0., y=0., rot=0., isik=1., gun=.6, t=0., vur=(0, 0, 0, 0), ac=1.):
    """dizde ya da pencere eşiğinde duran el: sırtı bize dönük, parmaklar ileri (yukarı) uzanır. vur: her parmağın kalkışı 0..1"""
    F = lambda f: f*isik
    with _yer(v, ta, x, y, rot):
        kol = egri([(40, 84), (110, 40), (190, 80), (300, 180), (320, 330), (120, 330), (60, 200)], True); v.dol(kol, TK, ((30, 60), (240, 120), F(.62), F(.16)), .5)
        for i, (bx, by, a, L_, g) in enumerate(((94, 30, .10, 118, 43), (52, 22, -.12, 140, 47), (8, 34, -.34, 134, 46), (-28, 62, -.58, 104, 42))):
            h = vur[i]; a = a*ac-.18; c = L_*(1-.24*h); P = [(bx+16, by+44), (bx, by), (bx+math.sin(a)*c*.55, by-math.cos(a)*c*.55-18*h), (bx+math.sin(a*1.1)*c, by-math.cos(a*1.1)*c-20*h)]
            q = uzuv(P, [g*1.12, g*1.04, g*.92, g*.66], 18); v.dol(q, TK, ((bx-g*.6, 0), (bx+g*.7, 0), F(.88), F(.26)), .58); ux, uy = P[-1]
            with v.icinde(q):
                v.isik(uzuv([(bx-g*.25, by+10), (P[2][0]-g*.24, P[2][1]), (ux-8, uy)], [9, 11, 9]), F(1.), .85, .6, 6)
                with v.yer(ux, uy, 1, a): v.dol(egri([(-g*.22, 13), (-g*.25, -4), (0, -13), (g*.25, -4), (g*.22, 13), (0, 18)], True), TKT, F(.8), .7, al=.85)
                mx, my = P[2]
                with v.yer(mx, my, 1, a): [v.cz([(-g*.28, d), (0, d-4), (g*.28, d)], 2.6, TKG, .1, .1, F(.35), .4, al=.55) for d in (-6, 3)]
            v.cz([(bx-g*.5, by+4), (P[2][0]-g*.47, P[2][1]), (ux-g*.33, uy)], 3., TKG, .1, .1, F(.2), .35, al=.7)
        sirt = egri([(-36, 74), (0, 26), (52, 8), (104, 18), (150, 58), (190, 150), (170, 240), (70, 220), (4, 150)], True); v.dol(sirt, TK, ((-30, 60), (190, 100), F(.90), F(.22)), .58)
        with v.icinde(sirt):
            for bx, by in ((94, 40), (52, 32), (8, 46)): v.isik(elips(bx-6, by, 14, 11), F(1.), .9, .5, 7); v.isik(uzuv([(bx+20, by+4), (bx+36, by+90)], [9, 16]), F(.22), .35, .5, 8)
        bp = uzuv([(70, 176), (-4, 138), (-62, 104), (-98, 66)], [74, 58, 48, 36], 18); v.dol(bp, TK, ((-100, 60), (80, 150), F(.98), F(.40)), .62)
        with v.icinde(bp): v.isik(uzuv([(80, 214), (0, 170), (-80, 116)], [40, 26, 14]), F(.14), .3, .7, 9); v.dol(egri([(-112, 66), (-106, 50), (-90, 50), (-82, 64), (-90, 78), (-104, 80)], True), TKT, F(.9), .8, al=.85)
        if ta > 0: v.cz([(-26, 92), (-22, 118), (-34, 146)], 14, ALT, .8, .8, F(.8), .7); v.dol(egri([(-36, 102), (-22, 96), (-14, 110), (-20, 126), (-36, 126)], True), R('1d5a60'), F(.95), .7)
        _yen(v, F, [(176, 196), (214, 120), (270, 66), (470, 0), (520, 360), (110, 360), (138, 260)], [(128, 288), (168, 204), (212, 120), (272, 62)])
KLC = 1430.                                                            # kının ağzı: sağ el kabzada, sol el kında
def kav(x): return 30*((x-880)/960)**2-12                              # kının eğrisi
def balcak(v, F, s=1., al=1.):
    """siper: iki ucu ters yöne kıvrılan kısa kollar, ortada badem (haç, hilal ve yuvarlak tabla okunmasın). Merkez (0,0)"""
    with v.yer(0, 0, s):
        for a in (-1, 1): v.dol(uzuv([(0, 0), (-a*1, a*26), (-a*7, a*46), (-a*21, a*58), (-a*32, a*53)], [30, 22, 17, 15, 12], 14), ALT, ((-20, -56), (24, 56), F(1.), F(.45)), .72, al=al); v.dol(elips(-a*33, a*51, 9.5), ALT, F(.85), .7, al=al)
        q = egri([(-44, 0), (0, -25), (44, 0), (0, 25)], True, .35); v.dol(q, ALT, ((0, -26), (0, 26), F(1.), F(.5)), .75, al=al); v.cz(egri([(-28, 0), (0, -14), (28, 0), (0, 14)], True, .35), 3, R('6b4a1e'), 1, 1, F(.5), .4, True, al=al); v.dol(elips(0, 0, 6.5), R('2f8f86'), F(.9), .8, al=al)
def kilic(v, y=0., x=0., cik=0., isik=1., par=0.):
    """dizde yatan kınlı eğri kılıç. cik: kından çıkan çelik (ekran birimi), par: kızıl parıltı 0..1"""
    F = lambda f: f*isik; Y = 1006+y; K_ = KLC; e = lambda q, d: (q+x, Y+kav(q)+d); X_ = np.linspace(-60, K_, 9)
    kin = egri([e(q, -25-3*math.sin((q+60)/480.)) for q in X_]+[e(q, 29+3*math.sin((q+60)/480.)) for q in X_[::-1]], True, .3); v.dol(kin, R('4a1c1f'), ((0, Y), (K_, Y), F(.34), F(.78)), .45)
    v.isik(uzuv([e(q, -17) for q in (0, 360, 760, 1100, K_-10)], [5, 8, 9, 9, 7]), F(1.), .85, .7, 4); v.isik(uzuv([e(q, 22) for q in (0, 500, 1000, K_-10)], [12, 14, 14, 12]), F(.08), .2, .7, 5)
    for i, a in enumerate((560, 900, 1240, K_-34)):                     # yaldız halkalar; sonuncusu kının ağzı
        n = 34 if i < 3 else 36; f = .45+.12*i; v.dol(cok([e(a, -33), e(a+n, -33), e(a+n, 36), e(a, 36)]), ALT, F(f), .65); v.isik(cok([e(a+4, -28), e(a+n-4, -28), e(a+n-4, -16), e(a+4, -16)]), F(1.), .9, .7, 2); i < 3 and v.dol(egri([e(a+n/2, -13), e(a+n/2+9, 2), e(a+n/2, 17), e(a+n/2-9, 2)], True, .3), R('6b4a1e'), F(.5), .4)
    c0 = kav(K_)
    if cik > 1: Yc = Y+c0; v.dol(cok([(K_+x-2, Yc-18), (K_+x+cik+6, Yc-19), (K_+x+cik+6, Yc+18), (K_+x-2, Yc+19)]), R('93a3b4'), ((0, Yc-19), (0, Yc+18), F(1.), F(.5)), .62); v.cz([(K_+x, Yc-12), (K_+x+cik, Yc-13)], 4, R('dfe6ee'), .9, .9, F(1.), .9); v.isik(cok([(K_+x-2, Yc+4), (K_+x+cik+6, Yc+4), (K_+x+cik+6, Yc+19), (K_+x-2, Yc+19)]), F(.35), .5, .8, 2); v.cz([(K_+x, Yc-2), (K_+x+cik, Yc-3)], 2.5, R('6a7680'), .9, .9, F(.7), .7)
    b = K_+cik+x; Yb = Y+c0
    sap = uzuv([(b+18, Yb), (b+120, Yb-3), (b+260, Yb+1), (b+380, Yb+16), (b+470, Yb+52), (b+500, Yb+96)], [38, 40, 45, 52, 62, 58], 26); v.dol(sap, R('8a6a44'), ((b, Yb-20), (b+420, Yb+30), F(.95), F(.35)), .55)          # boynuz kabza, ucu aşağı kıvrılır
    v.isik(uzuv([(b+40, Yb-12), (b+150, Yb-15), (b+280, Yb-13), (b+390, Yb-1)], [6, 8, 9, 9]), F(1.), .9, .6, 5); v.dol(cok([(b+46, Yb-22), (b+66, Yb-22), (b+66, Yb+20), (b+46, Yb+20)]), ALT, F(.75), .6); [v.dol(elips(b+q, Yb+d, 6.5), ALT, F(.9), .8) for q, d in ((120, -2), (190, -2))]
    with v.yer(b+16, Yb, 1.): balcak(v, F)
    if par > 0: v.isik(egri([(-60+x, Y-32), (1900, Y-32), (1900, Y+44), (-60+x, Y+44)], True, .1), F(.9), 0, par*.7, 6, e=par*.10)
def tepsi(v, y=0., isik=1., t=0.):
    """iki elle tutulan bakır tepsi: hurma, nar"""
    F = lambda f: f*isik; Y = 1000+y; q = elips(960, Y, 800, 118); v.dol(elips(960, Y+16, 806, 122), R('5a2c14'), F(.4), .4); v.dol(q, R('a65a2a'), ((200, Y), (1700, Y), F(.35), F(.95)), .6); v.dol(elips(960, Y+8, 730, 94), R('7a3c1a'), ((200, Y), (1700, Y), F(.30), F(.80)), .5)
    r = np.random.default_rng(4)
    for i, (a, d) in enumerate(sorted(((r.uniform(0, 6.283), math.sqrt(r.uniform(0, 1))) for _ in range(64)), key=lambda q: q[1]*44*math.sin(q[0])-46*(1-q[1]))):
        x_, y_ = 960+560*d*math.cos(a), Y-34+44*d*math.sin(a)-46*(1-d)
        if i % 9 == 4: v.dol(elips(x_, y_-14, 40, 37), R('a8323a'), F(.8), .6); v.isik(elips(x_+12, y_-26, 13, 9), F(1.), .9, .7, 5); v.dol(egri([(x_-9, y_-46), (x_-12, y_-60), (x_-2, y_-53), (x_+4, y_-62), (x_+9, y_-46)], True), R('8a3a26'), F(.7), .6)
        else:
            with v.yer(x_, y_, 1, r.uniform(-.7, .7)): v.dol(elips(0, 0, 33, 17), R('b0662a'), ((-30, -14), (30, 14), F(1.), F(.42)), .55); v.cz([(-24, 3), (0, 6), (24, 2)], 2.2, R('5a2c12'), .4, .4, F(.4), .4); v.isik(elips(6, -7, 18, 5), F(1.), .85, .8, 3)
def minder(v, y=0., isik=1.):
    """kralın dizindeki yastık"""
    F = lambda f: f*isik; q = egri([(170, 1100+y), (190, 966+y), (330, 930+y), (960, 912+y), (1590, 930+y), (1730, 966+y), (1750, 1100+y)], True, .4); v.dol(q, R('6e3a5c'), ((200, 0), (1700, 0), F(.30), F(.85)), .55)
    with v.icinde(q):
        for i in range(11): x_ = 280+i*136; v.dol(egri([(x_, 968+y), (x_+24, 1000+y), (x_, 1034+y), (x_-24, 1000+y)], True, .3), ALT, F(.25+.05*i), .55, al=.6)
        v.cz([(180, 950+y), (960, 928+y), (1740, 950+y)], 9, ALT, .9, .9, F(.7), .6)
