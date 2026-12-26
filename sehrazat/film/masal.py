"""Masal figürleri: karanlık levhaya ışıkla oyulmuş resimler (Perde). Koyu çizgi = ışığın geçmediği köprü.
Birim cm, v yukarı. Her figür sınır çizgilerini p.B'ye bırakır; benekler oradan dağılır, oraya toplanır."""
from isik import *
from kisi import uzuv, birlik
AK, SARI, AMB, TUR, MERC, NARC, KOY, YES, YESK, TURK, LACI, PEM = map(R, ('ffe6ba', 'f5b350', 'dc8232', 'cf5a24', 'bf3420', '7c1a18', '080304', 'a3b656', '4c6a2c', '3f9f9a', '1f4f7c', 'c7607a'))
TENI = R('f0b77c')
kr = lambda A, B, u: [(a[0]+(b[0]-a[0])*u, a[1]+(b[1]-a[1])*u) for a, b in zip(A, B)]
def iz(p, P, x=0, y=0, s=1., ay=1, pay=1.): p.B.append(([(x+a*s*ay, y+b*s) for a, b in P], pay))
_DAL = ((-76, -6, 40), (-58, 30, 26), (-38, -40, 34), (-16, 58, 10), (34, -42, 34), (72, 30, 26), (90, -8, 42), (46, 54, 12), (14, 66, 6))
def dal(p, u, v, s=1., t=0., j=6, r=(YES, YESK)):
    """ağaçtan kopan tek dal (cinin kılıcı ondan olur)"""
    a, b, c = _DAL[j]; sw = 3*math.sin(t*1.3+j*.9); A, B, C_ = np.array((13., 118.)), np.array((13+a*.52, 118+b*.45+c+sw)), np.array((13+a, 118+b+sw*1.6)); n = 16; X = [(1-w)**2*A+2*w*(1-w)*B+w*w*C_ for w in np.linspace(0, 1, n)]
    with p.yer(u, v, s):
        for i in range(1, n):
            d = X[i]-X[i-1]; d = d/(np.hypot(*d)+1e-6); no = np.array((-d[1], d[0])); h = 15*math.sin(math.pi*(i/n)**.7)+2
            for y in (-1, 1): p.dol(cok([X[i-1], X[i-1]+no*y*h*.55+d*5, X[i]+no*y*h+d*7, X[i]]), ((13, 118), (13+a, 118+b), *r))
        p.cz([tuple(x) for x in X], 1.7, KOY)
def agac(p, u, v, s=1., t=0., al=1., mev=0., eksik=None):
    """hurma ağacı. mev: 0 yaz | 1 sarı | 2 çıplak, kar | 3 taze (ara değer geçer)"""
    m = mev % 4; W_ = [(YES, YESK), (R('e8a83c'), R('a0561e')), (R('b9c4c8'), R('6a7a86')), (R('c6d977'), R('6f9a3c'))]; i = int(m); f = m-i; kar_ = lambda a, b: skia.Color(*(int(kar((a >> k) & 255, (b >> k) & 255, f)) for k in (16, 8, 0))); Y0, Y1_ = (kar_(int(W_[i][j]), int(W_[(i+1) % 4][j])) for j in (0, 1))
    with p.yer(u, v, s), p.kat(al):
        al = 1.; g = egri([(-9, 0), (-7, 40), (1, 86), (9, 120), (17, 118), (11, 82), (5, 40), (9, 0)], True, .4); p.dol(g, ((-8, 0), (18, 0), R('5e3820'), R('b07a44')), al)                 # turuncu gövde siyah halkayla kaplan bacağına benziyordu
        with p.icinde(g):
            for i in range(11): y = 9+i*10; x = 13*(y/118)**1.5; p.cz([(x-10, y+3), (x-3, y-1.5), (x+2, y+3)], 1.5, R('3c2214')); p.cz([(x, y+7), (x+5, y+3), (x+11, y+7.5)], 1.5, R('3c2214'))
        for j, (a, b, c) in enumerate(_DAL):
            if j == eksik: continue
            sw = 3*math.sin(t*1.3+j*.9); A, B, C_ = np.array((13., 118.)), np.array((13+a*.52, 118+b*.45+c+sw)), np.array((13+a, 118+b+sw*1.6)); n = 16; X = [(1-w)**2*A+2*w*(1-w)*B+w*w*C_ for w in np.linspace(0, 1, n)]; L = []
            for i in range(1, n):
                d = X[i]-X[i-1]; d = d/(np.hypot(*d)+1e-6); no = np.array((-d[1], d[0])); h = 15*math.sin(math.pi*(i/n)**.7)+2
                for y in (-1, 1): L.append(cok([X[i-1], X[i-1]+no*y*h*.55+d*5, X[i]+no*y*h+d*7, X[i]]))
            for q in L: p.dol(q, ((13, 118), (13+a, 118+b), Y0, Y1_), al)
            p.cz([tuple(x) for x in X], 1.7, KOY)
        for x, y in ((6, 108), (13, 104), (20, 108), (10, 101), (17, 100), (13, 96)): p.dol(elips(x, y, 3.4, 4.4), TUR, al)
    iz(p, ((-9, 0), (-6, 42), (2, 88), (11, 118)), u, v, s); iz(p, ((-63, 112), (-30, 140), (13, 118), (50, 148), (103, 110)), u, v, s, 1, .6)
def yol(p, x0, x1, y, al=1.): p.cz([(x0, y), ((x0*2+x1)/3, y+1.5), ((x0+x1*2)/3, y-1.2), (x1, y)], 3.2, AMB, .05, .05, al=al*.8)
def bas(p, x, y, s=1., ay=1, sakal='kisa', baslik='sarik', agiz=0., kork=0., goz=1., eg=0., rk=None, ten=(TENI, AK), al=1.):
    """dörtte üç dönük baş. sakal: yok|kisa|uzun; baslik: sarik|kulah|kavuk|bere|sac"""
    k = kork; SK = {'kisa': R('5a1c10'), 'uzun': AK}.get(sakal, R('5a1c10')); SK = rk.get('sakal', SK) if rk else SK
    with p.yer(x, y, s, eg, ay):
        p.dol(egri([(-15, 4), (-14, -9), (-6, -17), (5, -17), (13, -9), (16, 0), (14, 8), (0, 13), (-12, 11)], True), ((-14, 0), (16, 0), *ten), al)
        if sakal == 'kisa':
            p.dol(egri([(-14, -3), (-14, -13), (-8, -24-2*k), (2, -29-4*agiz), (12, -20), (15, -6), (9, -9), (2, -8), (-6, -8)], True), SK, al)
            if (rk or {}).get('yakin'): [p.cz([(-11.5+i*2.5, -11.5+(i % 2)*.8), (-10.6+i*2.35, -17-(i % 3)), (-7.6+i*1.85, -22.5-2.6*math.sin(i*.33))], .55, R('a8562a') if i % 2 else R('2c0d08'), .3, .1, al=.9) for i in range(11)]
            else:
                for i in range(4): p.cz([(-9+i*6, -11), (-7+i*5, -23)], 1.3, AMB, al=.8)
        if sakal == 'uzun':
            p.dol(egri([(-14, -3), (-17, -20), (-10, -46), (4, -62), (15, -40), (16, -8), (9, -9), (2, -8), (-6, -8)], True), SK, al)
            for i in range(5): p.cz([(-10+i*5.4, -12), (-9+i*4.4, -32), (-3+i*2.4, -50)], 1.5, (rk or {}).get('tel', AMB), al=.9)
        p.dol(elips(4, -9.5, 3.8, .9+2.3*max(agiz, k*.8)), R('6a1f18'))
        gl = float((rk or {}).get('gul', 0.))                             # gülümseme: bıyığın uçları kalkar, dudak açılır
        if gl > .02: p.dol(egri([(-4.5, -8.2+2.4*gl), (4, -10.2), (12.2, -8+2.4*gl), (9, -12.6-1.5*gl), (3.6, -14-2.2*gl), (-1.5, -12.6-1.5*gl)], True, .7), AK, gl)
        if sakal != 'yok': p.cz([(-6-1.5*gl, -5+3.8*gl), (3, -3.6-1.6*gl), (12+1.5*gl, -5+3.8*gl)], 3., SK)
        if (rk or {}).get('yakin'):                                       # duvarı kaplayan yüz: göz akı, iris, kapak, kaş ayrı ayrı
            for x_, w_ in ((-3.6, 4.4), (8.8, 3.7)):
                g_ = egri([(x_-w_, 2.2), (x_-w_*.3, 4.6), (x_+w_*.5, 4.4), (x_+w_, 2.4), (x_+w_*.3, .6), (x_-w_*.4, .5)], True); p.dol(g_, R('f4e2bc'))
                with p.icinde(g_): p.dol(elips(x_+.9, 2.6, 2.15, 2.3), R('6a3416')); p.dol(elips(x_+.9, 2.6, 1.05), R('1c0a08')); p.dol(elips(x_+1.6, 3.5, .5), AK)
                p.cz([(x_-w_-.5, 2.), (x_-w_*.3, 4.9), (x_+w_*.5, 4.7), (x_+w_+.4, 2.4)], .9, R('3a1410')); p.cz([(x_-w_-.2, 7.2), (x_, 9.4), (x_+w_+.4, 7.6)], 1.7, SK)
        else:
          for x_ in (-3, 9): p.dol(elips(x_, 2.4, 2.9, (1.6+1.7*k)*max(.12, goz)), KOY); p.dol(elips(x_+.9, 3.2, .9*goz), AK); p.cz([(x_-4.5, 6.5+2*k), (x_, 8.6+3*k), (x_+4.5, 6.8+2.6*k)], 1.8, SK if sakal != 'uzun' else R('a0683a'))
        p.cz([(4.2, 3), (8.2, -2), (4, -2.8)], 1.5, R('8d3a1c'))
        c0, c1 = (rk or {}).get('baslik', (LACI, TURK) if baslik == 'kulah' else (MERC, SARI))
        if baslik == 'kulah': p.dol(egri([(-17, 8), (-15, 20), (-3, 30), (11, 27), (18, 15), (17, 8), (0, 12)], True), ((-14, 14), (16, 22), c0, c1), al); p.cz([(-17, 9), (0, 13), (18, 9)], 5.4, MERC, .7, .7); [p.cz([(x_, 15), (x_+2, 25)], 1.4) for x_ in (-10, -2, 6)]
        elif baslik == 'kavuk':
            p.dol(egri([(-9, 18), (-9, 44), (0, 49), (10, 44), (11, 18)], True, .4), c0, al); [p.cz([(x_, 22), (x_, 44)], 1.6) for x_ in (-4, 1, 6)]
            q = egri([(-20, 12), (-21, 24), (-10, 31), (4, 32), (18, 27), (23, 15), (15, 7), (0, 10), (-14, 6)], True); p.dol(q, ((-16, 14), (20, 22), c1, AK), al)
            with p.icinde(q): [p.cz([(-19+a, 13), (-6+a, 22), (6+a, 30)], 1.6) for a in (0, 8, 16)]
        elif baslik == 'sarik':
            q = egri([(-19, 9), (-21, 20), (-9, 30), (6, 30), (19, 23), (21, 13), (13, 10), (0, 13), (-12, 10)], True); p.dol(q, ((-16, 14), (20, 22), c0, c1), al)
            with p.icinde(q): [p.cz([(-18+a, 11), (-6+a, 19), (3+a, 27)], 1.6) for a in (0, 8, 17)]
        elif baslik == 'bere': p.dol(egri([(-16, 8), (-14, 18), (-2, 23), (12, 20), (18, 10), (0, 13)], True), ((-14, 14), (16, 18), c0, c1), al); p.cz([(-16, 9), (0, 13), (17, 10)], 3., AMB, .6, .6)
def elcik(p, A, r=6., al=1., yon=1, ten=TENI):
    """kolun ucunda küçük el: avuç, bitişik dört parmak, ayrı başparmak. A: kolun son noktaları, yon: başparmağın yanı"""
    (x0, y0), (x1, y1) = A[-2], A[-1]; n = math.hypot(x1-x0, y1-y0)+1e-6; d = ((x1-x0)/n, (y1-y0)/n); k = r/6.; o = lambda a, b: (x1+k*(d[0]*a-d[1]*b*yon), y1+k*(d[1]*a+d[0]*b*yon))
    p.dol(uzuv([o(1, 3), o(5.5, 7.6), o(10, 8.6)], [4.6*k, 4.2*k, 2.8*k], 8), ten, al); p.dol(egri([o(-4, -4), o(2, -5.4), o(9, -5), o(15.5, -3.4), o(17.4, -.6), o(16, 2.4), o(9, 4.6), o(2, 5), o(-4, 4.2)], True), ten, al)
    for b in (-2.6, -.1, 2.2): p.cz([o(8.5, b), o(12.5, b*.9), o(16., b*.75)], 1.*k, R('8d3a1c'), .5, .3, al=.7*al)
def tuccar(p, u, v, s=1., kork=0., agiz=0., t=0., ay=1, hurma=True, kol=None, kefen=False, al=1.):
    """bağdaş kurmuş tüccar; kork 0..1 geri çekilip elini siper eder"""
    k = ss(kork); X = lambda A, B: kr(A, B, k)
    with p.yer(u, v, s, 0, ay), p.kat(al):
        al = 1.; tir = .8*math.sin(t*31)*k
        ko = uzuv(X([(-20, 58), (-34, 40), (-22, 26)], [(-30, 52), (-50, 34), (-58, 5)]), [17, 15, 10]); p.dol(ko, AMB, al); elcik(p, X([(-34, 40), (-22, 26)], [(-50, 34), (-58, 5)]), 5.4, al, -1)
        alt = egri(X([(-46, 0), (-52, 12), (-34, 26), (-24, 40), (26, 40), (40, 26), (58, 13), (52, 0)], [(-40, 0), (-48, 12), (-38, 26), (-32, 40), (18, 40), (50, 34), (76, 14), (70, 0)]), True); p.dol(alt, ((-50, 10), (60, 20), LACI, TURK), al)
        go = egri(X([(-26, 24), (-29, 50), (-20, 70), (0, 76), (19, 70), (27, 50), (25, 24)], [(-32, 24), (-41, 48), (-37, 67), (-18, 75), (3, 70), (16, 50), (20, 24)]), True); p.dol(go, ((-28, 40), (28, 56), AMB, SARI), al)
        for a, b, c in (((-40, 6), (-10, 17), (20, 8)), ((44, 5), (18, 18), (-6, 12)), ((-30, 20), (-12, 26), (0, 22))): p.cz([a, b, c], 2.2)
        p.cz(X([(-26, 38), (0, 33), (26, 38)], [(-34, 37), (-8, 32), (18, 37)]), 7, NARC); p.cz(X([(-26, 38), (0, 33), (26, 38)], [(-34, 37), (-8, 32), (18, 37)]), 2., SARI)
        for q in (((-8, 74), (0, 56), (1, 38)), ((9, 73), (2, 56), (1, 38))): p.cz(X(q, [(x-17+y*.05, y) for x, y in q]), 2.)
        hx, hy = X([(0, 91)], [(-24, 90)])[0]; bas(p, hx+tir, hy, 1., 1, 'kisa', 'kulah', agiz, k, 1., .22*k, al=al)
        A = kol or [(20, 62), (36, 46), (18, 73)]; q = X(A, [(2, 62), (24, 80), (12, 112)]); kl = uzuv(q, [18, 15, 9]); p.dol(kl, ((0, 60), (36, 70), AMB, SARI), al); p.cz([q[0], q[1], q[2]], 1.4, KOY, al=.5)
        ex, ey = q[2]; k <= .3 and elcik(p, q, 5.6, al, 1); k > .3 and p.dol(elips(ex, ey+3, 5.6, 6.), TENI, al)
        if k > .3: [p.dol(uzuv([(ex, ey+5), (ex+math.sin(a)*13, ey+5+math.cos(a)*13*k)], [4.6, 3.2]), TENI, al) for a in (-.5, -.15, .2, .55)]
        elif hurma: p.dol(elips(ex-4, ey+8, 2.6, 4.), NARC, al)
        if kefen: bez(p, 14, 27, 1.05)
    iz(p, ((-46, 0), (-52, 12), (-34, 26), (-26, 50), (-18, 70), (-10, 90), (0, 118), (14, 108)), u, v, s, ay); iz(p, ((14, 90), (20, 70), (27, 50), (40, 26), (58, 13), (52, 0)), u, v, s, ay)
def bez(p, x, y, s=1.):
    """kol altında katlanmış keten bez: üst üste katlar, bir ucu sarkar"""
    with p.yer(x, y, s):
        KT = R('f3e2c4'); KG = R('b99a72'); p.dol(egri([(-40, 2), (-43, -17), (-39, -33), (-31, -29), (-24, -36), (-16, -31), (-14, 2)], True, .3), KT); [p.cz([(a, 0), (a-2, -14), (b, -28)], 1.5, KG) for a, b in ((-34, -35), (-26, -25), (-19, -20))]
        for i in range(3): p.dol(egri([(-49+i*1.5, i*6.6), (-50+i*1.5, 6.6+i*6.6), (4, 7.6+i*6.6), (8, i*6.6)], True, .12), KT); p.cz([(-49+i*1.5, .4+i*6.6), (-20, .8+i*6.6), (7, .6+i*6.6)], 1.5, KG)
        p.cz([(-45, 21), (-20, 22), (4, 22)], 1.3, AK)
def adam(p, u, v, s=1., ay=1, t=0., yuru=0., eg=0., rk=None, sakal='kisa', baslik='sarik', kol1=None, kol2=None, kefen=False, agiz=0., kork=0., goz=1., degnek=False, bas_eg=0., al=1.):
    """ayakta, uzun kaftanlı adam (165 boy). yuru: adım hızı; kol1 ön, kol2 arka kol noktaları"""
    rk = rk or {}; K0, K1 = rk.get('kaf', (TUR, SARI)); I0 = rk.get('ic', LACI); f = math.sin(t*yuru*4.2) if yuru else 0.; y0 = abs(f)*2.5
    with p.yer(u, v+y0, s, eg, ay), p.kat(al):
        al = 1.
        if degnek: p.cz([(50, 98), (53, 50), (56+f*5, -y0)], 5, TUR, .8, .8)
        for a, fz in ((1, 1.), (-1, -1.)): x = a*7+fz*f*15; p.dol(egri([(x-8, 0), (x-7, 8), (x+5, 9), (x+17, 4), (x+17, 0)], True), NARC, al)
        a2 = kol2 or [(-16, 118), (-31, 92), (-22+f*9, 70)]; p.dol(uzuv(a2, [22, 20, 13]), K0, al); elcik(p, a2, 6., al, 1)
        go = egri([(-20, 128), (-26, 96), (-28, 50), (-35-f*5, 5), (0, 3), (35+f*7, 5), (27, 50), (24, 96), (20, 128), (0, 134)], True, .45); p.dol(go, ((-28, 40), (30, 70), K0, K1), al)
        with p.icinde(go):
            p.dol(egri([(9, 78), (8, 50), (4+f*5, 0), (30, 0), (21, 46), (13, 78)], True, .25), I0, al)
            for x in (-22, -12, 24): p.cz([(x*.7, 70), (x*.9, 40), (x*1.1-f*3, 6)], 2.4)
            p.cz([(8, 130), (9, 80), (13+f*5, 4)], 2.2); p.cz([(-30, 80), (0, 76), (30, 80)], 9, rk.get('kus', NARC)); p.cz([(-30, 80), (0, 76), (30, 80)], 2, SARI)
        kd = 0. if kefen in (True, False) else float(kefen)-1
        if kefen: bez(p, 0, 88-kd)
        bas(p, 0, 147, 1.02, 1, sakal, baslik, agiz, kork, goz, bas_eg, rk, al=al)
        a1 = kol1 or ([(16, 120), (36, 100), (51, 92)] if degnek else [(16, 120), (31, 94), (30-f*9, 72)]); q = uzuv(a1, [23, 21, 14]); p.dol(q, ((0, 80), (36, 100), K0, K1), al); p.cz([(a1[0][0]-8, a1[0][1]), (a1[1][0]-9, a1[1][1]), (a1[2][0]-6, a1[2][1])], 1.8, KOY, al=.8); elcik(p, a1, 6.3, al, 1)
    iz(p, ((-35, 5), (-28, 50), (-26, 96), (-20, 128), (-14, 150), (0, 178)), u, v, s, ay); iz(p, ((0, 178), (16, 150), (20, 128), (24, 96), (27, 50), (35, 5)), u, v, s, ay)
VEZ = dict(kaf=(R('4b3184'), R('8a5cb8')), ic=R('2f8a78'), baslik=(R('2f8a78'), R('e9d9a8')), sakal=R('8d8791'), tel=R('4a4350'), kus=AMB)   # kırmızı kaftan + ak sakal küçük boyda Noel Baba okunuyordu
IHT = [dict(kaf=(LACI, TURK), ic=AMB, baslik=(AMB, AK), kus=NARC), dict(kaf=(R('2f6a44'), R('8fbf6a')), ic=AMB, baslik=(TURK, AK), kus=NARC), dict(kaf=(R('5d2a4a'), PEM), ic=AMB, baslik=(LACI, TURK), kus=SARI)]
BLK = dict(kaf=(R('27566a'), TURK), ic=AMB, baslik=(TUR, SARI), kus=TUR)
def kiz(p, u, v, s=1., ay=1, t=0., yuru=0., rk=(LACI, TURK, SARI), kol1=None, kol2=None, goz=1., eg=0., orta=True, al=1.):
    """ayakta genç kız (150 boy), dörtte üç dönük"""
    f = math.sin(t*yuru*4.2) if yuru else 0.; K0, K1, O = rk
    with p.yer(u, v+abs(f)*2, s, eg, ay), p.kat(al):
        al = 1.
        if orta: p.dol(egri([(-15, 146), (-24, 118), (-33, 70), (-44-f*4, 8), (-12, 4), (-8, 100), (8, 150)], True), O, al*.95)
        p.dol(egri([(-14, 140), (-20, 112), (-21, 78), (-8, 74), (4, 100), (8, 144)], True), R('6a2a16'), al)
        a2 = kol2 or ([(-11, 104), (-22, 84), (-15, 66)] if yuru else [(-11, 104), (-20, 87), (1, 77)]); p.dol(uzuv(a2, [15, 13, 9]), K0, al); elcik(p, a2, 4.5, al, 1)
        go = egri([(-12, 113), (-15, 92), (-11, 74), (-22, 38), (-34-f*5, 3), (0, 1), (33+f*6, 3), (20, 40), (12, 74), (14, 92), (12, 113), (0, 117)], True, .45); p.dol(go, ((-22, 40), (26, 60), K0, K1), al)
        with p.icinde(go):
            p.cz([(-16, 75), (0, 72), (16, 75)], 5.6, O); [p.cz([(x*.5, 68), (x*.8, 36), (x*1.3+f*3, 3)], 2.1) for x in (-18, -4, 14)]; p.cz([(-8, 116), (0, 102), (8, 116)], 2.4, O)
        p.dol(uzuv([(0, 110), (1, 122)], [10, 9]), TENI, al)
        p.dol(egri([(-11, 134), (-9, 124), (0, 118), (8, 121), (12, 130), (12, 139), (0, 146), (-10, 143)], True), ((-10, 130), (12, 132), TENI, AK), al)
        p.dol(egri([(-13, 124), (-15, 140), (-8, 151), (4, 152), (13, 145), (13, 139), (5, 145), (-4, 142), (-8, 133)], True), R('6a2a16'), al); p.dol(uzuv([(-12.5, 142), (-8.5, 149), (0, 152.4), (8.5, 150.4), (14, 144)], [2, 3.2, 3.8, 3.2, 2], 14), O)
        for x in (1, 8.6): p.dol(elips(x, 132.5, 1.9, 1.5*max(.15, goz)), KOY); p.cz([(x-3, 136), (x, 137), (x+3, 136)], 1.2, R('5a1c10'))
        p.cz([(5.5, 132), (7.4, 128.6), (5.4, 128.2)], 1., R('8d3a1c')); p.cz([(2.4, 124.6), (5, 124), (7.6, 124.8)], 1.7, MERC, .4, .4)
        a1 = kol1 or ([(11, 105), (21, 86), (17, 68)] if yuru else [(11, 105), (20, 88), (5, 74.5)]); q = uzuv(a1, [15, 13, 9]); p.dol(q, ((0, 80), (24, 90), K0, K1), al); p.cz([(a1[0][0]-5, a1[0][1]), (a1[1][0]-6, a1[1][1]), (a1[2][0]-4, a1[2][1])], 1.4, KOY, al=.8); elcik(p, a1, 4.6, al, 1)
    iz(p, ((-34, 3), (-22, 38), (-11, 74), (-15, 92), (-12, 113), (-13, 140), (0, 152)), u, v, s, ay); iz(p, ((0, 152), (12, 138), (8, 120), (14, 92), (12, 74), (20, 40), (33, 3)), u, v, s, ay)
SEHK = (LACI, TURK, SARI); DUNK = (R('5d2a4a'), PEM, YES)
def duman(K, G):
    m = skia.PathMeasure(egri(K), False); L = m.getLength(); n = 70; q = skia.Path(); g = np.interp(np.linspace(0, 1, n+1), np.linspace(0, 1, len(G)), G)
    for i in range(n+1): o = m.getPosTan(L*i/n)[0]; q.addOval(skia.Rect(o.x()-g[i]/2, o.y()-g[i]/2, o.x()+g[i]/2, o.y()+g[i]/2))
    try: return skia.Simplify(q) or q
    except RuntimeError: return q                                          # bazı karelerde skia birleştiremiyor; aynı yönlü daireler dolguda zaten tek biçim
def _palaK(kk):
    hx, hy = kar(214, 246, kk)+112*math.sin(math.pi*kk), kar(150, 512, kk); c = kar(2.80, 2.93, kk)
    def K_(l, w): e = 78*(l/440)**2; return (hx+l*math.cos(c)-(w+e)*math.sin(c), hy+l*math.sin(c)+(w+e)*math.cos(c))
    return hx, hy, K_
def _pala(p, K_, al=1.):
    q = egri([K_(8, -7), K_(120, -10), K_(240, -12), K_(340, -12), K_(400, -2), K_(446, 14), K_(396, 13), K_(330, 10), K_(230, 8), K_(120, 7), K_(8, 7)], True, .4); p.dol(q, AK, .22*al, 7); p.dol(q, (K_(0, 0), K_(400, 0), R('f2dcb0'), AK), al); p.cz([K_(24, 1), K_(150, 0), K_(280, 0), K_(400, 7)], 2., TUR, al=al); p.cz([K_(4, -28), K_(12, -12), K_(12, 12), K_(20, 28)], 9, SARI, .4, .4, al=al); p.cz([K_(-44, -6), K_(6, 0)], 11, NARC, .8, .8, al=al); p.dol(elips(*K_(-48, -7), 7), SARI, al)
def pala(p, u, kol=0., v=54.):
    with p.yer(u, v, 1.): p.C.translate(0, -54); _pala(p, _palaK(ss(kol))[2])
def pala_nokta(u, kol=1., v=54.):
    """palanın dış çizgisi, masal düzleminde"""
    K_ = _palaK(ss(kol))[2]; q = egri([K_(8, -7), K_(120, -10), K_(240, -12), K_(340, -12), K_(400, -2), K_(446, 14), K_(396, 13), K_(330, 10), K_(230, 8), K_(120, 7), K_(8, 7)], True, .4); return ornek(q, 120)+(u, v-54)
def cin(p, u=60., t=0., boy=1., kol=1., kiz_=1., bak=(0., -1.), al=1., keyif=0., kilic=1., v=54., agiz=None, bilek=False, dalli=1., kuy=70., elde=True):
    """dumandan yükselen cin; başı tavanda. boy 0..1 yükselir, kol 0..1 kılıcı kaldırır, keyif 0..1 dinler, yumuşar. kilic: kılıcın görünürlüğü"""
    b = ss(boy); nf = math.sin(t*1.5)
    with p.yer(u, v, 1.), p.kat(al*min(1., boy*3)):
        p.C.scale(.30+.70*b, .06+.94*b); p.C.translate(0, -54)
        sal = lambda y: 7*math.sin(t*1.7+y*.035)
        # ---- duman: tek kıvrılan kuyruk, yerden göğse genişler
        K = [(kuy+sal(44)*kuy/70, 48-(70-kuy)*.3), (6+sal(60), 58), (-34+sal(84), 82), (-6+sal(112), 112), (26+sal(142), 142), (4, 180), (0, 230)]; G_ = [3, 20, 42, 62, 104, 178, 270]
        q = duman(K, G_); p.dol(q, ('o', (0, 230), 210, MERC, NARC)); p.dol(q, ((0, 50), (0, 170), SARI, R('00000000'[:6], 0)), .8)
        with p.icinde(q):
            for w, r_, g_ in ((-.34, SARI, 2.6), (-.12, AMB, 3.), (.12, SARI, 2.4), (.34, AMB, 3.)): p.cz([(x+w*g*(1+.12*math.sin(t*1.2+y*.05+w*9)), y) for (x, y), g in zip(K, G_)], g_, r_, .1, .1, al=.8)
        # ---- gövde
        go = egri([(-60, 172), (-120, 204), (-184, 256), (-216, 308), (-196, 346), (-112, 364), (0, 370), (112, 364), (196, 346), (216, 306), (182, 252), (118, 204), (60, 172), (0, 160)], True, .5); p.dol(go, ('o', (20, 270), 240, TUR, NARC))
        with p.icinde(go):
            p.dol(egri([(120, 170), (230, 250), (240, 350), (120, 372), (182, 320), (150, 236)], True), SARI, .5, 10); p.dol(egri([(-120, 170), (-240, 250), (-240, 350), (-136, 370), (-196, 316), (-150, 232)], True), AMB, .4, 10)
            for a in (-1, 1): p.cz([(a*6, 312), (a*60, 292), (a*128, 296), (a*170, 326)], 5.); p.cz([(a*12, 258), (a*52, 248), (a*92, 262)], 3.6); p.cz([(a*12, 222), (a*42, 212), (a*70, 224)], 3.2)
            # göğüste yaldız kıvrımlar (minyatür bulutu)
            for a in (-1, 1): p.cz([(a*150, 340), (a*110, 318), (a*92, 336), (a*108, 350), (a*122, 340)], 3.2, SARI, .2, .2, al=.9)
        # ---- sol kol: pençe (elinde kılıç yoksa iki kol da)
        bos_el = kilic <= .01 and not dalli
        def pence(a):
            E_ = kr([(-190*a, 318), (-262*a, 250), (-244*a, 172)], [(-190*a, 318), (-288*a, 332), (-262*a, 288)], ss(float(bilek)))
            kl = uzuv(E_, [74, 56, 36], 20); p.dol(kl, ((-280*a, 240), (-190*a, 260), NARC, TUR) if a > 0 else ((190, 300), (300, 380), TUR, SARI)); p.cz([(-214*a, 314), (E_[1][0]+10*a, E_[1][1]+12), (E_[2][0]+3*a, E_[2][1]+30)], 4)
            bx, by = E_[2]; B_ = [(bx-20*a, by+30), (bx+2*a, by+23), (bx+24*a, by+27)]; p.cz(B_, 15, SARI, .9, .9); p.cz(B_, 3.4, NARC, .9, .9)
            for i in range(4): x = bx-19*a+i*12*a; p.dol(uzuv([(x+3*a, by+2), (x+(-3+i*2)*a, by-22), (x+(6+i*2)*a, by-42)], [14, 12, 8]), TUR); p.dol(cok([(x+(2+i*2)*a, by-40), (x+(10+i*2)*a, by-42), (x+(9+i*2)*a, by-60)]), AK)
        pence(1)
        if bos_el: pence(-1)
        # ---- sağ kol: kılıç başın üstünden geçer
        kk = ss(kol); dx, dy = kar(286, 296, kk), kar(226, 402, kk); hx, hy, K_ = _palaK(kk); kilic = kilic if elde else 0.
        def kilicla():
            _pala(p, K_, kilic)
            iz(p, (K_(10, -7), K_(210, -8), K_(400, -2), K_(446, 14), K_(206, 8), K_(10, 7)), u, v-54, 1, 1, 1.6)
        if not bos_el: kl = uzuv([(188, 312), (dx, dy), (hx, hy)], [76, 60, 40], 22); p.dol(kl, ((190, 300), (300, 380), TUR, R('e07a34'))); p.cz([(206, 310), (dx-14, dy-6), (hx-4, hy-20)], 4)
        # ---- baş
        gx, gy = bak; yu = 4*nf
        with p.yer(0, 386+yu, .98):
            for i in range(15):                                           # alev saç
                a = -1.45+2.9*i/14; h = 74+30*math.sin(i*2.7)+15*math.sin(t*4.2+i*1.7); bx, by = 76*math.sin(a), 90+42*math.cos(a); s_ = 13*math.sin(t*3.3+i); q = uzuv([(bx*.8, by-22), (bx+math.sin(a)*h*.4+s_*.4, by+math.cos(a)*h*.45), (bx+math.sin(a)*h*.72+s_, by+math.cos(a)*h)], [32, 22, 3], 14); p.dol(q, ((bx*.8, by-20), (bx+math.sin(a)*h*.8, by+math.cos(a)*h), MERC, SARI)); p.cz([(bx*.85, by-10), (bx+math.sin(a)*h*.35+s_*.3, by+math.cos(a)*h*.4), (bx+math.sin(a)*h*.55+s_*.7, by+math.cos(a)*h*.72)], 2.6, KOY, al=.7)
            for a in (-1, 1): p.dol(egri([(a*74, 72), (a*104, 104), (a*128, 112), (a*108, 66), (a*84, 34)], True), TUR); p.cz([(a*84, 64), (a*104, 90), (a*112, 98)], 3)       # sivri kulak
            yz = egri([(-84, 60), (-80, 104), (-46, 134), (0, 142), (46, 134), (80, 104), (84, 60), (74, 14), (44, -22), (0, -34), (-44, -22), (-74, 14)], True); p.dol(yz, ('o', (16, 60), 130, TUR, NARC))
            with p.icinde(yz): p.dol(egri([(40, 130), (90, 100), (92, 20), (46, -30), (66, 30), (62, 90)], True), SARI, .55, 8); p.dol(elips(0, 118, 40, 14), AMB, .5, 8)
            for a in (-1, 1):
                p.dol(egri([(a*12, 58), (a*34, 80), (a*66, 72), (a*62, 50), (a*36, 44)], True), KOY); g = egri([(a*17, 58), (a*35, 73-9*keyif), (a*60, 67-6*keyif), (a*57, 53), (a*36, 49)], True); p.dol(g, AK, .4, 8); p.dol(g, R('ffe9b4'))
                p.dol(elips(a*38+gx*8, 60+gy*4-2*keyif, 7.5, 9), KOY); p.dol(elips(a*38+gx*8+2, 63+gy*4, 2.4), AK)
                p.cz([(a*6, 70-10*kiz_), (a*26, 88-4*kiz_), (a*56, 98+8*kiz_), (a*92, 84+14*kiz_)], 20, KOY, .7, .1); p.cz([(a*8, 73-10*kiz_), (a*28, 91-4*kiz_), (a*56, 100+8*kiz_), (a*86, 88+14*kiz_)], 10, SARI, .5, .05)
                p.cz([(a*50, 40), (a*62, 26), (a*58, 8)], 3.4); p.cz([(a*30, 38), (a*46, 34), (a*64, 40)], 2.6, KOY, al=.8); p.cz([(a*10, 108), (a*26, 114), (a*42, 108)], 2.6, KOY, al=.8); p.cz([(a*8, 120), (a*22, 125), (a*34, 121)], 2.2, KOY, al=.7)
            p.dol(egri([(-8, 66), (-10, 40), (-20, 25), (-17, 13), (-7, 14), (0, 9), (7, 14), (17, 13), (20, 25), (10, 40), (8, 66)], True), ((-22, 20), (22, 24), TUR, SARI)); p.cz([(-20, 26), (-18, 14), (-7, 15), (0, 10), (7, 15), (18, 14), (20, 26)], 3.2)
            mo = kar(1., .25, keyif) if agiz is None else agiz; p.dol(egri([(-40, -4+4*keyif), (0, 3-6*keyif), (40, -4+4*keyif), (26, -24*mo-4), (0, -30*mo-4), (-26, -24*mo-4)], True), KOY)
            if mo > .5: [p.dol(cok([(-27+i*10.6, -1.5), (-18.4+i*10.6, -1.5), (-20+i*10.6, -9), (-25.4+i*10.6, -9)]), AK) for i in range(6)]
            for a in (-1, 1): q = uzuv([(a*3, 5), (a*34, 6), (a*66, -14+16*keyif), (a*104, 6+12*keyif)], [9, 20, 17, 2], 16); p.dol(q, KOY); q = uzuv([(a*5, 7), (a*34, 8), (a*66, -11+16*keyif), (a*100, 7+12*keyif)], [6, 13, 10, 1], 16); p.dol(q, ((0, 0), (a*100, 0), MERC, SARI))
            for i in range(9):                                            # sakal: duvara akan alev
                a = -1+2*i/8; s_ = 9*math.sin(t*2.4+i*1.2); h = 110-46*abs(a)+14*math.sin(i*2.2); q = uzuv([(a*52, -18-14*(1-a*a)), (a*50+s_*.4, -30-h*.5), (a*30+s_, -26-h)], [21, 18, 3], 14); p.dol(q, ((a*50, -20), (a*30, -30-h), MERC, SARI)); p.cz([(a*54, -22), (a*50+s_*.4, -30-h*.45), (a*34+s_, -26-h*.8)], 2.6, KOY, al=.8)
        DL = 470*(1-kilic) if dalli and elde else 0.                               # dalın ilerlediği yer (kabzadan uca)
        if kilic > .01:
            if DL > 0:
                with p.icinde(cok([K_(DL, -160), K_(560, -160), K_(560, 200), K_(DL, 200)])): kl_ = kilic; kilic = 1.; kilicla(); kilic = kl_
            else: kilicla()
        for i in range(0 if bos_el else 4): p.dol(uzuv([K_(-34+i*8.6, -14), K_(-34+i*8.6, 12)], [10, 9]), TUR); p.cz([K_(-38+i*8.6, -12), K_(-38+i*8.6, 12)], 1.8)
        if DL > 1:                                                        # kılıç hurma dalına döner
            nn = max(2, int(25*min(1., DL/420))); X = [K_(l, 0) for l in np.linspace(0, min(420, DL), nn+1)]; p.cz(X, 5, YESK, .8, .1)
            for i in range(1, nn+1):
                l_ = i/25*420; g_ = ss((DL-l_)/70.)
                if l_ < 50 or g_ <= 0: continue
                d = np.array(X[i])-np.array(X[i-1]); d = d/(np.hypot(*d)+1e-6); no = np.array((-d[1], d[0])); h = 62*math.sin(math.pi*min(1, (i/26))**.8)*g_
                for y in (-1, 1): p.dol(uzuv([X[i], np.array(X[i])+no*y*h*.6+d*16*g_, np.array(X[i])+no*y*h+d*44*g_], [9, 7, 1.5], 8), (K_(0, 0), K_(420, 0), YES, YESK))
    iz(p, ((60, 50), (-34, 82), (26, 142), (-120, 204), (-216, 308), (-196, 346), (-112, 364)), u, v-54, 1, 1, 1.); iz(p, ((112, 364), (196, 346), (216, 306), (182, 252), (118, 204), (60, 172)), u, v-54); iz(p, ((-84, 446), (-46, 520), (0, 528), (46, 520), (84, 446), (0, 352), (-84, 446)), u, v-54, 1, 1, 1.4)
_N = {}
def noktalar(p, n=N_ISIK):
    """resmin sınır çizgilerine dizilen n benek (masal düzleminde)"""
    Q = [egri(P) for P, _ in p.B]; a = np.array([skia.PathMeasure(q, False).getLength()*c for q, (_, c) in zip(Q, p.B)]); k = np.maximum(1, np.floor(a/a.sum()*n)).astype(int)
    while k.sum() != n: j = int(np.argmax(a/k)) if k.sum() < n else int(np.argmax(np.where(k > 1, k/a, 0))); k[j] += 1 if k.sum() < n else -1
    return np.concatenate([ornek(q, int(m)) for q, m in zip(Q, k)])
