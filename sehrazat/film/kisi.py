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
    for x in L[1:]: q = skia.Op(q, x, skia.PathOp.kUnion_PathOp) or q
    return q
def sehrazat(v, x, y, sc=1., bak=(0, 0), kirp=0., agiz=0., gul=0., kas=0., don=0., eg=0., isik=1., gun=.7, t=0., kol=None):
    """x, y: boyun çukuru (ekran). bak: göz yönü -1..1, don: baş dönüşü -1..1 (sağa artı), isik: fener payı"""
    F = lambda f: f*isik
    with v.yer(x, y, sc):
        ne = 2.2*math.sin(t*1.7)                                         # nefes
        # arkada: ince tül (geriden sarkar), sonra saçın kütlesi
        tul = egri([(-60, -352), (0, -368), (62, -352), (128, -262), (156, -130), (206, 10), (272, 160), (330, 520), (-330, 520), (-268, 160), (-200, 10), (-152, -130), (-124, -262)], True)
        v.dol(tul, R('6d1a26'), ((-240, 0), (250, 0), F(.08), F(.70)), .5)
        with v.icinde(tul):
            for s_ in (-1, 1):
                for j in range(4): v.isik(uzuv([(s_*(110+8*j), -260), (s_*(160+14*j), -60), (s_*(214+22*j), 120), (s_*(270+26*j), 420)], [3, 6, 9, 12]), F(.9 if s_ > 0 else .2), .7, .45, 4)
        tk = egri([(-60, -352), (-124, -262), (-152, -130), (-200, 10), (-268, 160), (-330, 520)]); v.cz(tk, 5, ALT, .3, .9, F(.22), .6); tk = egri([(62, -352), (128, -262), (156, -130), (206, 10), (272, 160), (330, 520)]); v.cz(tk, 5, ALT, .3, .9, F(.95), .7)
        sac = egri([(-106, -190), (-108, -288), (-56, -346), (0, -356), (58, -346), (110, -288), (110, -190), (132, -90), (156, 20), (120, 90), (-120, 90), (-152, 20), (-128, -90)], True); v.dol(sac, SAC, ((-140, 0), (150, 0), F(.12), F(.75)), .4)
        # boyun
        boyun = egri([(-40, -110), (42, -110), (46, -40), (74, 0), (120, 26), (0, 90), (-120, 26), (-72, 0), (-44, -40)], True); v.dol(boyun, TEN, ((-60, 0), (62, 0), F(.16), F(.80)), .5)
        v.isik(egri([(-60, -100), (46, -100), (40, -62), (-6, -30), (-60, -10)], True), F(.07), .22, .8, 9)          # çene gölgesi
        v.cz([(-10, 22), (-34, 14), (-66, 10)], 4, TENG, .1, .1, F(.3), .4, al=.6); v.cz([(12, 22), (36, 14), (68, 9)], 4, TENG, .1, .1, F(.5), .4, al=.6)
        # gövde: kaftan
        gov = egri([(-70, 2), (-132, 22), (-196, 62), (-226, 160), (-236, 330), (-250, 540), (250, 540), (238, 330), (228, 160), (198, 60), (134, 20), (72, 0), (34, 60), (2, 118+ne), (-30, 60)], True, .4)
        v.dol(gov, NAR, ((-230, 60), (230, 140), F(.12), F(.92)), .55)
        with v.icinde(gov):
            for P, w, f in (([(-150, 40), (-120, 180), (-150, 380), (-140, 540)], 46, .06), ([(-40, 130), (-60, 280), (-30, 540)], 34, .14), ([(70, 110), (54, 280), (90, 540)], 30, .22), ([(180, 70), (150, 220), (176, 400), (160, 540)], 40, .26)): v.isik(uzuv(P, [w*.4, w, w*1.3, w*1.4][:len(P)]), F(f), .25, .75, 10)
            for P, f in (([(210, 80), (206, 220), (222, 420)], 1.), ([(110, 60), (96, 240), (124, 520)], .95), ([(14, 150), (6, 320), (30, 540)], .7)): v.isik(uzuv(P, [4, 13, 18]), F(f), .8, .8, 8)
            # nar dalı işlemesi
            for i in range(30):
                a, b = (i*97) % 440-220, (i*61) % 420+90; u = (a+220)/440
                with v.yer(a, b, 1, i*1.7): v.dol(egri([(0, -11), (5, 0), (0, 9), (-5, 0)], True), ALT, F(.15+.8*u), .6, al=.75)
        yaka = egri([(-74, 0), (-34, 62), (2, 122+ne), (36, 62), (76, -2)]); v.cz(yaka, 17, NARK, .8, .8, F(.4), .4); v.cz(yaka, 11, ALT, .8, .8, F(.75), .7)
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
                    v.isik(egri([(-120, -330), (120, -330), (104, -286), (0, -276), (-104, -270)], True), F(.12), .3, .6, 12)          # saç gölgesi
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
                            ix, iy = ex+bak[0]*11, ey-1.5+bak[1]*6; v.dol(elips(ix, iy, 13.2), R('4a2614'), F(f*.95), .55); v.dol(elips(ix, iy, 13.2), R('1a0d08'), F(.3), .3, al=.35); v.dol(elips(ix+3, iy+4, 8, 6.4), R('9a5626'), F(f), .6, al=.8); v.dol(elips(ix, iy, 6.2), R('0b0709'), .1, .1); v.isik(egri([ic, (ex, ey-a_-3), dis, (ex, ey-a_+8)], True), F(.06), .2, .7, 3)
                            v.dol(elips(ix+4.6, iy-3.6, 3.1), R('fff4dd'), F(1.), 1., F(.75))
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
                # öndeki saç: ortadan ayrık, şakaktan dalgalanıp iner
                for s_ in (-1, 1):
                    q = egri([(d*.4, -320), (s_*34+d*.4, -304), (s_*72+d*.3, -268), (s_*92+d*.2, -214), (s_*94, -168), (s_*106, -120), (s_*132, -128), (s_*126, -214), (s_*112, -296), (s_*54, -350), (0, -360)], True, .5); v.dol(q, SAC, F(.10) if s_ < 0 else ((10, -300), (124, -180), F(.22), F(.85)), .4)
                    with v.icinde(q):
                        for i in range(9): u = i/8; v.cz([(d*.4+s_*2, -321-30*u), (s_*(40+12*u), -308-34*u), (s_*(80+22*u), -262-24*u), (s_*(94+26*u), -200-10*u), (s_*(102+26*u), -120)], 2.8, SACI, .1, .1, F((.14 if s_ < 0 else .45)+.35*u*(s_ > 0)), .5, al=.8)
                # saçın önünde ince inci sırası
                z = egri([(-104+d*.2, -262), (-66+d*.4, -306), (d*.6, -328), (66+d*.4, -306), (106+d*.2, -262)]); v.cz(z, 2.6, ALT, .9, .9, F(.6), .6)
                for i, p in enumerate(ornek(z, 17)): v.dol(elips(p[0], p[1], 3.6), INCI, F(.22+.045*i), .85)
                v.dol(egri([(99+d*.2, -164), (104+d*.2, -148), (99+d*.2, -136), (94+d*.2, -148)], True), ALT, F(1.), .8, F(.25))
        # omuzdan öne inen dalgalı tutamlar
        for s_ in (-1, 1):
            for j, (x0, ge, bo, fz) in enumerate(((112, 26, 330, 0.), (128, 30, 280, 1.1), (100, 24, 250, 2.3), (138, 22, 200, 3.4))):
                P = [(s_*(x0+(u*24)+(8+14*u)*math.sin(u*7.5+fz)+1.5*math.sin(t*1.3+u*3+j)*u), -160+u*bo) for u in np.linspace(0, 1, 9)]; q = uzuv(P, [ge*.7, ge, ge*1.1, ge*1.05, ge, ge*.9, ge*.75, ge*.5, 5], 26); f0 = (.10 if s_ < 0 else .55)+.05*j*(s_ > 0); v.dol(q, SAC, F(f0), .4)
                with v.icinde(q):
                    for w in (-.30, .02, .32): v.cz([(x+w*ge*.9, y) for x, y in P], 2.8, SACI, .1, .1, F((.20 if s_ < 0 else .85)-.2*abs(w)), .5, al=.85)
def el(v, x, y, sc=1., rot=0., ayna=1, poz='acik', isik=1., yen=NAR, t=0.):
    """zarif el: bilek (0,0), parmaklar yukarı. poz: acik | isaret | yassi | kapali"""
    F = lambda f: f*isik
    PZ = dict(acik=[(-31, -92, -.32, 62), (-11, -104, -.10, 74), (11, -103, .08, 70), (31, -92, .28, 56)], isaret=[(-28, -92, -.12, 84), (-10, -98, .5, 26), (10, -96, .5, 24), (27, -88, .5, 20)], yassi=[(-24, -96, -.02, 70), (-8, -102, 0, 82), (8, -101, .0, 78), (23, -92, .02, 64)], kapali=[(-26, -86, .3, 26), (-9, -92, .3, 28), (9, -90, .3, 26), (25, -82, .3, 22)])[poz]
    BP = dict(acik=[(-30, -40), (-62, -66), (-84, -100)], isaret=[(-30, -40), (-46, -70), (-26, -92)], yassi=[(-28, -40), (-44, -70), (-46, -104)], kapali=[(-30, -40), (-44, -66), (-18, -80)])[poz]
    with v.yer(x, y, sc, rot, ayna):
        kol = uzuv([(0, 230), (0, 90), (0, -6)], [150, 104, 60]); 
        bil = uzuv([(0, 70), (0, 20), (0, -14)], [50, 46, 50]); avuc = egri([(-24, 0), (-38, -30), (-40, -70), (-34, -98), (0, -110), (34, -98), (38, -62), (26, -10), (0, 6)], True); L = [avuc, bil, uzuv(BP, [30, 24, 15])]
        for bx, by, a, b in PZ: a += .02*math.sin(t*2+bx); L.append(uzuv([(bx*.9, by+18), (bx+math.sin(a)*b*.5, by-math.cos(a)*b*.5), (bx+math.sin(a*1.35)*b, by-math.cos(a*1.35)*b)], [20.5, 18, 12]))
        q = birlik(L); v.dol(q, TEN, ((-50, -60), (46, -60), F(.32), F(1.)), .6)
        with v.icinde(q):
            v.isik(egri([(-60, 60), (-60, -110), (-22, -96), (-16, -40), (-24, 60)], True), F(.16), .35, .6, 10)
            for bx, by, a, b in PZ: v.cz([(bx*.9-9, by+20), (bx-9.5, by+2), (bx-9.5+math.sin(a)*b*.5, by-math.cos(a)*b*.5)], 3.2, TENG, .1, .1, F(.3), .4, al=.75)
        v.dol(kol, yen, ((-70, 60), (70, 60), F(.2), F(.9)), .55)
        with v.icinde(kol): v.isik(uzuv([(-16, 20), (-24, 120), (-30, 240)], [10, 26, 40]), F(.12), .3, .7, 9)
        v.cz([(-31, 4), (0, 12), (31, 4)], 10, ALT, .9, .9, F(.75), .7)
def kral_eli(v, ta=1, x=0., y=0., rot=0., isik=1., gun=.6, bas=0., t=0.):
    """kralın eli, kendi gözünden: ta=-1 sol, 1 sağ. Tuttuğu nesnenin üstünde başparmak; parmaklar arkadan sarar.
    (x, y) ekran kayması. bas: başparmağın bastırması 0..1"""
    F = lambda f: f*isik; TK, TKG = R('a8714e'), R('5e3426')
    with v.yer(W/2+ta*(W/2-250)+x, 1010+y, 1., rot*ta, ta):                 # yerel: içeri -x, dışarı +x
        # arkadan görünen parmak uçları (nesnenin üst kenarında)
        for i, (px, bo) in enumerate(((-52, 40), (-2, 48), (48, 45), (94, 34))):
            q = uzuv([(px+10, 44), (px+2, 4), (px-4, -bo)], [48, 46, 36]); v.dol(q, TK, ((px-20, 0), (px+22, 0), F(.62), F(.22)), .5)
            v.isik(elips(px-9, -bo+6, 9, 13), F(.85), .7, .6, 5); v.cz([(px-23, 30), (px-24, 0), (px-20, -bo+4)], 4, TKG, .1, .1, F(.2), .35, al=.7)
def kral_basparmak(v, ta=1, x=0., y=0., rot=0., isik=1., gun=.6, bas=0., t=0., yuzuk=True):
    """nesnenin önünde kalan kısım: avuç içi yastığı, başparmak, kol yeni"""
    F = lambda f: f*isik; TK, TKG = R('a8714e'), R('5e3426'); KF, KFK = R('2c2440'), R('171226')
    with v.yer(W/2+ta*(W/2-250)+x, 1010+y, 1., rot*ta, ta):
        b = bas*7
        avuc = egri([(26, 36), (70, 8), (128, 6), (176, 30), (250, 110), (260, 220), (20, 220), (-10, 120), (4, 62)], True); v.dol(avuc, TK, ((0, 60), (210, 90), F(.66), F(.16)), .5)
        bp = uzuv([(150, 96), (78, 52), (6, 30+b), (-62, 34+b*1.6)], [104, 78, 58, 47], 20); v.dol(bp, TK, ((-90, 20), (150, 60), F(.95), F(.28)), .62)
        with v.icinde(bp):
            v.isik(uzuv([(140, 142), (60, 96), (-10, 60+b), (-90, 62+b)], [70, 44, 24, 18]), F(.14), .3, .72, 10); v.isik(uzuv([(60, 22), (0, 10+b), (-66, 14+b)], [8, 11, 12]), F(1.), .85, .7, 6)
            v.dol(egri([(-86, 24+b*1.6), (-72, 14+b*1.6), (-44, 16+b*1.4), (-36, 27+b*1.4), (-46, 38+b*1.4), (-74, 40+b*1.6)], True), R('d9a98a'), F(.9), .75, al=.8); v.cz([(-40, 15+b*1.4), (-33, 27+b*1.4), (-42, 40+b*1.4)], 3, TKG, .3, .3, F(.4), .4, al=.8)
            for dx in (0, 9): v.cz([(18+dx, 6+b), (22+dx, 20+b), (19+dx, 34+b)], 2.6, TKG, .1, .1, F(.4), .4, al=.55)
        v.cz([(96, 14), (52, 6), (4, 2+b), (-52, 11+b*1.5), (-84, 22+b*1.6)], 3.4, TKG, .1, .2, F(.35), .4, al=.5)
        if yuzuk and ta > 0:                                              # mühür yüzüğü başparmakta (okçu halkası)
            v.cz([(40, 6+b), (45, 34+b), (38, 64+b)], 17, ALT, .85, .85, F(.8), .7); v.dol(egri([(28, 18+b), (46, 10+b), (60, 26+b), (52, 48+b), (30, 48+b)], True), R('5a1a22'), F(.9), .6); v.dol(elips(40, 22+b, 4), INCI, F(1.), .8, F(.4), .8)
        yen = egri([(118, 112), (160, 40), (232, -10), (420, -60), (460, 260), (70, 260), (84, 178)], True, .4); v.dol(yen, KF, ((90, 100), (330, 60), F(.60), F(.10)), .45)
        with v.icinde(yen):
            for P, w, f in (([(180, 60), (210, 130), (190, 240)], 26, .07), ([(270, 0), (300, 110), (280, 250)], 34, .04)): v.isik(uzuv(P, [w*.4, w, w]), F(f), .2, .8, 9)
        ke = [(112, 118), (156, 42), (230, -8)]; v.cz([(100, 176)]+ke, 24, R('6b4a1e'), .8, .8, F(.45), .5); v.cz([(100, 176)]+ke, 17, ALT, .8, .8, F(.62), .65)
        for p in ornek(egri([(100, 176)]+ke), 9): v.dol(elips(p[0], p[1], 3.4), KFK, F(.4), .4)
def kilic(v, y=0., x=0., cik=0., isik=1.):
    """dizde yatan kınlı kılıç. cik: kından çıkan pay (cm değil, ekran birimi)"""
    F = lambda f: f*isik; Y = 1022+y
    if cik > 0: v.dol(cok([(W*.5+60, Y-17), (W*.5+60+cik, Y-18), (W*.5+60+cik, Y+17), (W*.5+60, Y+18)]), R('c9d2dc'), F(.95), .95)
    kin = egri([(-60+x, Y-22), (400+x, Y-27), (960+60+x, Y-25), (960+60+x, Y+27), (400+x, Y+31), (-60+x, Y+28)], True, .1); v.dol(kin, R('3a1518'), ((0, Y), (1000, Y), F(.28), F(.75)), .4)
    v.isik(uzuv([(0+x, Y-14), (500+x, Y-17), (1000+x, Y-15)], [5, 8, 7]), F(.95), .8, .7, 4); v.isik(uzuv([(0+x, Y+22), (500+x, Y+25), (1000+x, Y+22)], [12, 14, 12]), F(.08), .2, .7, 5)
    for i in range(4): a = 470+i*165+x; v.dol(cok([(a, Y-28), (a+26, Y-28), (a+26, Y+31), (a, Y+31)]), ALT, F(.45+.12*i), .65); v.isik(cok([(a+3, Y-24), (a+23, Y-24), (a+23, Y-14), (a+3, Y-14)]), F(1.), .9, .7, 2)
    b = 960+62+cik+x
    v.dol(uzuv([(b+20, Y+2), (b+400, Y), (b+800, Y-2)], [40, 44, 50]), R('241a20'), ((b, Y), (b+500, Y), F(.8), F(.3)), .4)
    for i in range(25): v.cz([(b+36+i*30, Y-24), (b+50+i*30, Y+2), (b+38+i*30, Y+26)], 6, R('6b4a1e'), .4, .4, F(max(.1, .75-.025*i)), .5)
    v.dol(egri([(b, Y-62), (b+14, Y-66), (b+30, Y-40), (b+30, Y+42), (b+14, Y+70), (b, Y+66), (b-8, Y)], True), ALT, ((b, Y-60), (b+30, Y+60), F(1.), F(.4)), .7)
