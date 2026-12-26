"""Masal figürleri: karanlık levhaya ışıkla oyulmuş resimler (Perde). Koyu çizgi = ışığın geçmediği köprü.
Her figür, sınır çizgilerini p.B'ye bırakır; 1001 benek oraya dizilir."""
from isik import *
from kisi import uzuv, birlik
AK, SARI, AMB, TUR, MERC, NARC, KOY, YES, YESK, TURK, LACI = map(R, ('ffedc8', 'f9bd58', 'e08a35', 'd8622a', 'c93a20', '8d1d18', '080304', 'a9bd58', '4f6f2c', '3aa3a0', '1d4f78'))
kr = lambda A, B, u: [(a[0]+(b[0]-a[0])*u, a[1]+(b[1]-a[1])*u) for a, b in zip(A, B)]
def agac(p, u, v, s=1., t=0., al=1.):
    """hurma ağacı"""
    with p.yer(u, v, s):
        g = egri([(-9, 0), (-7, 40), (1, 86), (9, 120), (17, 118), (11, 82), (5, 40), (9, 0)], True, .4); p.dol(g, ((-8, 0), (18, 0), TUR, SARI), al)
        for i in range(12): y = 6+i*9.4; x = 13*(y/118)**1.5; p.cz([(x-9, y), (x, y-4.5), (x+9, y+1)], 1.9)
        for j, (a, b, c) in enumerate(((-76, -6, 40), (-58, 30, 26), (-38, -40, 34), (-16, 58, 10), (34, -42, 34), (72, 30, 26), (90, -8, 42), (46, 54, 12), (14, 66, 6))):
            sw = 3*math.sin(t*1.3+j*.9); A, B, C_ = np.array((13., 118.)), np.array((13+a*.52, 118+b*.45+c+sw)), np.array((13+a, 118+b+sw*1.6)); n = 16; X = [(1-w)**2*A+2*w*(1-w)*B+w*w*C_ for w in np.linspace(0, 1, n)]; L = []
            for i in range(1, n):
                d = X[i]-X[i-1]; d = d/(np.hypot(*d)+1e-6); no = np.array((-d[1], d[0])); h = 15*math.sin(math.pi*(i/n)**.7)+2
                for y in (-1, 1): L.append(cok([X[i-1], X[i-1]+no*y*h*.55+d*5, X[i]+no*y*h+d*7, X[i]]))
            for q in L: p.dol(q, ((13, 118), (13+a, 118+b), YES, YESK), al)
            p.cz([tuple(x) for x in X], 1.7, KOY)
        for x, y in ((6, 108), (13, 104), (20, 108), (10, 101), (17, 100), (13, 96)): p.dol(elips(x, y, 3.4, 4.4), TUR, al)
    p.B.append(([(u+x*s, v+y*s) for x, y in ((-9, 0), (-6, 42), (2, 88), (11, 118))], 1.))
def tuccar(p, u, v, s=1., kork=0., agiz=0., t=0., ay=1, hurma=True, kol=None, kefen=False, al=1.):
    """bağdaş kurmuş tüccar; kork 0..1 geri çekilip elini siper eder"""
    k = ss(kork); X = lambda A, B: kr(A, B, k)
    with p.yer(u, v, s, 0, ay):
        tir = .8*math.sin(t*31)*k
        # arka kol: yere dayanır
        ko = uzuv(X([(-20, 58), (-34, 40), (-22, 26)], [(-30, 52), (-50, 34), (-58, 5)]), [17, 15, 10]); p.dol(ko, AMB, al); p.dol(elips(*X([(-20, 25)], [(-59, 4)])[0], 6, 4.6), AK, al)
        # kaftan ve bağdaş bacak
        alt = egri(X([(-46, 0), (-52, 12), (-34, 26), (-24, 40), (26, 40), (40, 26), (58, 13), (52, 0)], [(-40, 0), (-48, 12), (-38, 26), (-32, 40), (18, 40), (50, 34), (76, 14), (70, 0)]), True); p.dol(alt, ((-50, 10), (60, 20), TUR, SARI), al)
        go = egri(X([(-26, 24), (-29, 50), (-20, 70), (0, 76), (19, 70), (27, 50), (25, 24)], [(-32, 24), (-41, 48), (-37, 67), (-18, 75), (3, 70), (16, 50), (20, 24)]), True); p.dol(go, ((-28, 40), (28, 56), AMB, AK), al)
        for a, b, c in (((-40, 6), (-10, 17), (20, 8)), ((44, 5), (18, 18), (-6, 12)), ((-30, 20), (-12, 26), (0, 22))): p.cz([a, b, c], 2.2)
        p.cz(X([(-26, 38), (0, 33), (26, 38)], [(-34, 37), (-8, 32), (18, 37)]), 7, NARC); p.cz(X([(-26, 38), (0, 33), (26, 38)], [(-34, 37), (-8, 32), (18, 37)]), 2., SARI)
        for q in (((-8, 74), (0, 56), (1, 38)), ((9, 73), (2, 56), (1, 38))): p.cz(X(q, [(x-17+y*.05, y) for x, y in q]), 2.)
        # baş
        hx, hy = X([(0, 91)], [(-24, 90)])[0]; hx += tir
        with p.yer(hx, hy, 1, .22*k):
            p.dol(egri([(-15, 4), (-14, -9), (-6, -17), (5, -17), (13, -9), (16, 0), (14, 8), (0, 13), (-12, 11)], True), ((-14, 0), (16, 0), SARI, AK), al)
            p.dol(egri([(-14, -3), (-14, -13), (-8, -24-2*k), (2, -29-4*agiz), (12, -20), (15, -6), (9, -9), (2, -8), (-6, -8)], True), R('5a1c10'), al)          # sakal
            for i in range(4): p.cz([(-9+i*6, -11), (-7+i*5, -23)], 1.3, AMB, al=.8)
            p.dol(elips(4, -9.5, 4.4, 1.2+4.2*max(agiz, k*.9)), KOY); p.cz([(-6, -5), (3, -3.6), (12, -5)], 3., R('5a1c10'))
            for x in (-3, 9): p.dol(elips(x, 2.4, 2.9, 1.6+1.7*k), KOY); p.dol(elips(x+.9, 3.2, .9), AK); p.cz([(x-4.5, 6.5+2*k), (x, 8.6+3*k), (x+4.5, 6.8+2.6*k)], 1.8, R('5a1c10'))
            p.cz([(4.2, 3), (8.2, -2), (4, -2.8)], 1.5, R('8d3a1c'))
            p.dol(egri([(-17, 8), (-15, 20), (-3, 30), (11, 27), (18, 15), (17, 8), (0, 12)], True), ((-14, 14), (16, 22), MERC, SARI), al); p.cz([(-17, 9), (0, 13), (18, 9)], 5.4, AK, .7, .7)                                                # başlık
            for x in (-10, -2, 6): p.cz([(x, 15), (x+2, 25)], 1.4)
        # ön kol: hurmayı ağza götürür ya da siper olur
        A = kol or [(20, 62), (36, 46), (18, 73)]; q = X(A, [(2, 62), (26, 70), (30, 101)]); kl = uzuv(q, [18, 15, 9]); p.dol(kl, ((0, 60), (36, 70), AMB, AK), al); p.cz([q[0], q[1], q[2]], 1.4, KOY, al=.5)
        ex, ey = q[2]; p.dol(elips(ex, ey+3, 5.6, 6.), AK, al)
        if k > .3:
            for a in (-.5, -.15, .2, .55): p.dol(uzuv([(ex, ey+5), (ex+math.sin(a)*13, ey+5+math.cos(a)*13*k)], [4.6, 3.2]), AK, al)
        elif hurma: p.dol(elips(ex-4, ey+8, 2.6, 4.), NARC, al)
        if kefen: p.dol(egri([(-44, 44), (-40, 56), (-6, 60), (-4, 47)], True), AK, al); p.cz([(-42, 50), (-6, 54)], 1.4)
    T = lambda P: [(u+x*s*ay, v+y*s) for x, y in P]; p.B.append((T([(-46, 0), (-52, 12), (-34, 26), (-26, 50), (-18, 70)]), 1.)); p.B.append((T([(20, 70), (27, 50), (40, 26), (58, 13), (52, 0)]), 1.))
def cekirdek(p, u, v, r=2.6): p.dol(elips(u, v, r, r*1.3), AK); p.dol(elips(u, v, r*3), AK, .25, 2.)
def bulut(p, P, w, renk, al=1., n=26):
    """minyatür bulutu: kıvrılan şerit, kenarında koyu köprü"""
    q = uzuv(P, w, n); p.dol(q, renk, al); return q
def cin(p, u=60., t=0., boy=1., kol=1., kiz=1., bak=(0., -1.), al=1., keyif=0., kilic=True):
    """dumandan yükselen cin; başı ve kılıcı tavanda. boy 0..1 yükselir, kol 0..1 kılıcı kaldırır, keyif 0..1 dinler, yumuşar"""
    b = ss(boy); nf = math.sin(t*1.5)
    with p.yer(u, 54, 1.), p.kat(al*min(1., boy*3)):
        p.C.scale(.30+.70*b, .06+.94*b); p.C.translate(0, -54)
        # ---- duman etek: kıvrılan bulut şeritleri
        for i, (P, w) in enumerate((([(10, 50), (-52, 84), (-14, 126), (-96, 168)], [6, 34, 40, 74]), ([(6, 50), (62, 92), (10, 132), (92, 176)], [6, 34, 42, 76]), ([(0, 58), (26, 100), (-30, 146), (0, 200)], [8, 44, 70, 120]))):
            P = [(x+5*math.sin(t*1.8+y*.05+i), y) for x, y in P]; q = uzuv(P, w, 24); p.dol(q, ((0, 50), (0, 210), NARC, TUR if i < 2 else MERC)); p.cz([(x*1.05+w[j]*.18, y) for j, (x, y) in enumerate(P)], 3.2, KOY, al=.8); p.cz([(x-w[j]*.2, y+4) for j, (x, y) in enumerate(P)], 2.4, SARI, al=.75)
        # ---- gövde
        go = egri([(-92, 168), (-150, 206), (-204, 262), (-226, 312), (-196, 350), (-110, 366), (0, 372), (110, 366), (196, 350), (226, 310), (202, 258), (148, 206), (92, 168), (40, 152), (-40, 152)], True, .5); p.dol(go, ('o', (20, 250), 260, MERC, NARC))
        with p.icinde(go):
            p.dol(egri([(150, 160), (240, 250), (250, 350), (120, 372), (190, 320), (170, 240)], True), SARI, .55, 9); p.dol(egri([(-150, 160), (-250, 250), (-250, 350), (-140, 370), (-206, 316), (-176, 236)], True), AMB, .45, 9)
            for a in (-1, 1):                                             # göğüs: tek kıvrımlı koyu köprüler
                p.cz([(a*6, 318), (a*60, 296), (a*132, 300), (a*176, 330)], 5.5); p.cz([(a*12, 262), (a*58, 250), (a*96, 262)], 4); p.cz([(a*12, 228), (a*48, 218), (a*78, 228)], 3.6); p.cz([(a*10, 196), (a*34, 188), (a*56, 196)], 3.2)
                for j in range(5): p.cz([(a*(206-j*16), 300-j*22), (a*(188-j*16), 284-j*22), (a*(196-j*15), 262-j*20)], 2.6, KOY, al=.8)
            p.cz([(0, 330), (3, 250), (0, 160)], 3.)
        # ---- sol kol yere uzanır (pençe)
        kl = uzuv([(-196, 322), (-272, 250), (-254, 168)], [78, 60, 40], 20); p.dol(kl, ((-290, 240), (-200, 260), NARC, TUR)); p.cz([(-222, 318), (-262, 262), (-250, 200)], 4); p.cz([(-286, 262), (-292, 236), (-276, 214)], 3)
        ha = uzuv([(-270, 196), (-240, 192)], [34, 34]); p.cz([(-279, 200), (-256, 193), (-231, 197)], 17, SARI, .9, .9); p.cz([(-279, 200), (-256, 193), (-231, 197)], 4, NARC, .9, .9)
        for i in range(4): x = -274+i*13; p.dol(uzuv([(x+3, 172), (x-4+i*2, 148), (x+6+i*2, 128)], [15, 13, 9]), TUR); p.dol(cok([(x+2+i*2, 130), (x+11+i*2, 128), (x+9+i*2, 108)]), AK)
        # ---- sağ kol ve kılıç
        kk = ss(kol); dx, dy = kar(286, 282, kk), kar(258, 356, kk); hx, hy = kar(262, 196, kk), kar(182, 430, kk)
        c = kar(1.15, 2.80, kk); K = lambda l, w: (hx+l*math.cos(c)-w*math.sin(c), hy+l*math.sin(c)+w*math.cos(c))
        def kilicla():
            q = egri([K(10, -11), K(100, -15), K(210, -8), K(320, 20), K(408, 72), K(300, 66), K(206, 38), K(100, 15), K(10, 11)], True, .4); p.dol(q, AK, .28, 8); p.dol(q, (K(0, 0), K(400, 40), AK, R('fff8e6'))); p.cz([K(16, 0), K(110, -1), K(210, 12), K(310, 38), K(380, 62)], 2.4, TUR); p.cz([K(4, -34), K(12, 0), K(4, 34)], 11, SARI, .5, .5); p.cz([K(-44, 0), K(6, 0)], 13, NARC, .8, .8); p.dol(elips(*K(-48, 0), 8), SARI)
            p.B.append(([(u+x, y) for x, y in (K(10, -11), K(210, -8), K(320, 20), K(408, 72), K(206, 38), K(10, 11))], 2.))
        kl = uzuv([(196, 318), (dx, dy), (hx, hy)], [80, 62, 42], 22); p.dol(kl, ((200, 300), (300, 360), TUR, SARI)); p.cz([(214, 316), (kar(dx, 214, .2), dy-6), (hx+6, hy-22)], 4)
        # ---- baş
        gx, gy = bak; yu = 4*nf
        with p.yer(0, 392+yu, 1.06):
            for i in range(13):                                           # alev saç
                a = -1.35+2.7*i/12; h = 96+34*math.sin(i*2.7)+16*math.sin(t*4.2+i*1.7); bx, by = 78*math.sin(a), 92+42*math.cos(a); s_ = 14*math.sin(t*3.3+i); q = uzuv([(bx*.8, by-22), (bx+math.sin(a)*h*.4+s_*.4, by+math.cos(a)*h*.45), (bx+math.sin(a)*h*.72+s_, by+math.cos(a)*h)], [34, 24, 3], 14); p.dol(q, ((bx*.8, by-20), (bx+math.sin(a)*h*.8, by+math.cos(a)*h), MERC, SARI)); p.cz([(bx*.85, by-10), (bx+math.sin(a)*h*.35+s_*.3, by+math.cos(a)*h*.4), (bx+math.sin(a)*h*.55+s_*.7, by+math.cos(a)*h*.72)], 3, KOY, al=.75)
            for a in (-1, 1):                                             # kulak ve küpe
                p.dol(egri([(a*78, 66), (a*112, 92), (a*118, 70), (a*100, 40), (a*80, 32)], True), TUR); p.cz([(a*84, 62), (a*104, 76), (a*98, 50)], 3); p.cz(elips(a*102, 24, 10, 12), 4.5, SARI, kap=True)
            yz = egri([(-84, 60), (-80, 104), (-46, 134), (0, 142), (46, 134), (80, 104), (84, 60), (74, 14), (44, -22), (0, -34), (-44, -22), (-74, 14)], True); p.dol(yz, ('o', (16, 60), 130, TUR, NARC))
            with p.icinde(yz): p.dol(egri([(40, 130), (90, 100), (92, 20), (46, -30), (66, 30), (62, 90)], True), SARI, .6, 7); p.dol(elips(0, 118, 40, 14), AMB, .5, 8)
            for a in (-1, 1):
                p.dol(egri([(a*12, 58), (a*34, 80), (a*66, 72), (a*62, 50), (a*36, 44)], True), KOY); g = egri([(a*17, 58), (a*35, 73-9*keyif), (a*60, 67-6*keyif), (a*57, 53), (a*36, 49)], True); p.dol(g, AK, .5, 9); p.dol(g, R('fff6dc'))
                p.dol(elips(a*38+gx*8, 60+gy*4-2*keyif, 7.5, 9), KOY); p.dol(elips(a*38+gx*8+2, 63+gy*4, 2.4), AK)
                p.cz([(a*6, 70-10*kiz), (a*26, 88-4*kiz), (a*56, 98+8*kiz), (a*92, 84+14*kiz)], 21, KOY, .7, .1); p.cz([(a*8, 73-10*kiz), (a*28, 91-4*kiz), (a*56, 100+8*kiz), (a*86, 88+14*kiz)], 11, SARI, .5, .05)
                p.cz([(a*50, 40), (a*62, 26), (a*58, 8)], 3.4); p.cz([(a*30, 38), (a*46, 34), (a*64, 40)], 2.6, KOY, al=.8)
                p.cz([(a*10, 108), (a*26, 114), (a*42, 108)], 2.6, KOY, al=.8); p.cz([(a*8, 120), (a*22, 125), (a*34, 121)], 2.2, KOY, al=.7)
            p.dol(egri([(-9, 66), (-12, 40), (-27, 24), (-22, 11), (-8, 14), (0, 8), (8, 14), (22, 11), (27, 24), (12, 40), (9, 66)], True), ((-26, 20), (26, 24), TUR, SARI)); p.cz([(-25, 26), (-24, 13), (-8, 15), (0, 9), (8, 15), (24, 13), (25, 26)], 3.4); p.dol(elips(-11, 16, 4.4, 3), KOY); p.dol(elips(11, 16, 4.4, 3), KOY)
            mo = kar(1., .25, keyif); p.dol(egri([(-40, -4+4*keyif), (0, 3-6*keyif), (40, -4+4*keyif), (26, -24*mo-4), (0, -30*mo-4), (-26, -24*mo-4)], True), KOY)
            if mo > .5:
                for i in range(6): x = -27+i*10.6; p.dol(cok([(x, -1.5), (x+8.6, -1.5), (x+7, -9), (x+1.6, -9)]), AK)
                for a in (-1, 1): p.dol(cok([(a*20, -25), (a*28, -22), (a*25, -8)]), AK)
            for a in (-1, 1): q = uzuv([(a*3, 5), (a*34, 6), (a*66, -14+16*keyif), (a*104, 6+12*keyif)], [9, 20, 17, 2], 16); p.dol(q, KOY); q = uzuv([(a*5, 7), (a*34, 8), (a*66, -11+16*keyif), (a*100, 7+12*keyif)], [6, 13, 10, 1], 16); p.dol(q, ((0, 0), (a*100, 0), MERC, SARI))
            for i in range(9):                                            # sakal: duvara akan duman
                a = -1+2*i/8; s_ = 9*math.sin(t*2.4+i*1.2); h = 118-46*abs(a)+14*math.sin(i*2.2); q = uzuv([(a*52, -18-14*(1-a*a)), (a*50+s_*.4, -30-h*.5), (a*30+s_, -26-h)], [21, 18, 3], 14); p.dol(q, ((a*50, -20), (a*30, -30-h), MERC, SARI)); p.cz([(a*54, -22), (a*50+s_*.4, -30-h*.45), (a*34+s_, -26-h*.8)], 2.6, KOY, al=.8)
        if kilic: kilicla()
        for i in range(4): w = -13+i*8.6; p.dol(uzuv([K(w*.0-14+i*8, -15), K(-14+i*8, 13)], [10, 9]), TUR); p.cz([K(-18+i*8, -13), K(-18+i*8, 13)], 1.8)
    p.B.append(([(u+x, y) for x, y in ((0, 60), (-52, 84), (-14, 126), (-96, 168), (-204, 262), (-226, 312), (-196, 350), (-110, 366))], 1.)); p.B.append(([(u+x, y) for x, y in ((10, 60), (62, 92), (10, 132), (92, 170), (202, 258), (226, 310), (196, 350), (110, 366))], 1.))
def noktalar(p, n=N_ISIK):
    """resmin sınır çizgilerine dizilen n benek (masal düzleminde)"""
    Q = [egri(P) for P, _ in p.B]; a = np.array([skia.PathMeasure(q, False).getLength()*c for q, (_, c) in zip(Q, p.B)]); k = np.maximum(1, np.floor(a/a.sum()*n)).astype(int)
    while k.sum() != n: j = int(np.argmax(a/k)) if k.sum() < n else int(np.argmax(np.where(k > 1, k/a, 0))); k[j] += 1 if k.sum() < n else -1
    return np.concatenate([ornek(q, int(m)) for q, m in zip(Q, k)])
