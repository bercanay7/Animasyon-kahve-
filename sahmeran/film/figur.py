"""Şahmeran'ın insanları ve eşyası: el, baş, gövde, küçük yılan, kap kacak. Hepsi camaltı dilinde: kalın siyah çizgi, düz boya, folyo süs."""
from sahne import *
OP = skia.PathOp
def daire(x, y, r): q = skia.Path(); q.addCircle(float(x), float(y), float(r)); return q
def oval(x, y, u, v): q = skia.Path(); q.addOval(skia.Rect(x-u, y-v, x+u, y+v)); return q
def kutu(x0, y0, x1, y1, r=0): q = skia.Path(); q.addRoundRect(skia.Rect(x0, y0, x1, y1), r, r); return q
def birles(*Q):
    r = Q[0]
    for q in Q[1:]: r = skia.Op(r, q, OP.kUnion_PathOp) or r
    return r
def kesis(a, b): return skia.Op(a, b, OP.kIntersect_PathOp) or skia.Path()
def eksi(a, b): return skia.Op(a, b, OP.kDifference_PathOp) or a
def boru(P, w, n=26):
    """değişen kalınlıkta yuvarlak uçlu boru (parmak, kol): P noktalar, w kalınlıklar"""
    q = ornekle(egri(P, False, 1.), n); d = np.gradient(q, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]+1e-6; N = np.stack([-d[:, 1], d[:, 0]], 1); u = np.linspace(0, 1, n); r = np.interp(u, np.linspace(0, 1, len(w)), w)/2; a = np.linspace(0, math.pi, 9)[1:-1]; e, T, M = q[-1], d[-1], N[-1]; uc = [e+r[-1]*(M*math.cos(k)+T*math.sin(k)) for k in a]; e, T, M = q[0], -d[0], -N[0]; dip = [e+r[0]*(M*math.cos(k)+T*math.sin(k)) for k in a]; z = cok(np.vstack([q+N*r[:, None], uc, (q-N*r[:, None])[::-1], dip])); z.setFillType(skia.PathFillType.kWinding); return (skia.Simplify(z) or z) if n >= 24 else z
def uzat(x, y, *S):
    """başlangıç noktasından (boy, açı) parçalarıyla ilerler"""
    P = [(x, y)]
    for L, a in S: x += L*math.cos(math.radians(a)); y += L*math.sin(math.radians(a)); P.append((x, y))
    return P
ELLER = dict(                                                         # sağ el, avuç bize dönük; (dip x, y, [(boy, açı)..], kalınlık) ; açı -90 yukarı
 acik=dict(p=[(-34, -48, [(40, -99), (30, -97), (22, -95)], 25), (-9, -56, [(45, -92), (33, -91), (24, -90)], 26), (17, -52, [(41, -85), (31, -84), (22, -83)], 25), (39, -38, [(32, -74), (24, -72), (18, -70)], 21)], b=(-44, 14, [(38, -146), (32, -122), (24, -112)], 28)),
 uzan=dict(p=[(-34, -48, [(40, -104), (30, -108), (22, -112)], 25), (-9, -56, [(45, -94), (33, -96), (24, -99)], 26), (17, -52, [(41, -84), (31, -82), (22, -80)], 25), (39, -38, [(32, -68), (24, -62), (18, -58)], 21)], b=(-44, 14, [(40, -160), (34, -146), (26, -138)], 28)),
 isaret=dict(p=[(-34, -46, [(44, -93), (34, -91), (26, -90)], 25), (-9, -48, [(24, -92), (14, 20)], 28), (17, -46, [(21, -86), (13, 30)], 27), (38, -34, [(18, -76), (11, 40)], 23)], b=(-44, 16, [(34, -112), (30, -52), (18, -20)], 27)),
 tut=dict(p=[(-34, -40, [(30, -100), (24, -20), (16, 40)], 25), (-9, -46, [(32, -94), (25, -16), (16, 44)], 26), (17, -42, [(29, -86), (23, -8), (15, 50)], 25), (38, -30, [(23, -76), (18, 4), (12, 60)], 21)], b=(-44, 14, [(36, -140), (34, -70), (24, -30)], 28)),
 firca=dict(p=[(-34, -44, [(36, -112), (32, -76), (20, -58)], 25), (-9, -50, [(34, -100), (28, -66), (18, -40)], 26), (17, -46, [(26, -84), (18, 0), (12, 60)], 25), (38, -34, [(20, -72), (14, 14), (10, 60)], 21)], b=(-44, 14, [(40, -128), (36, -92), (22, -80)], 28)),
)
def ara(a, b, u):
    """iki el duruşu arasında geçiş (aynı eklem sayısı gerekir; eksik eklem sıfır boyla dolar)"""
    A, B = ELLER[a], ELLER[b]; f = lambda p, q: p+(q-p)*u
    def g(m, n): S, T = list(m[2]), list(n[2]); S += [(0, S[-1][1])]*(3-len(S)); T += [(0, T[-1][1])]*(3-len(T)); return (f(m[0], n[0]), f(m[1], n[1]), [(f(i[0], j[0]), f(i[1], j[1])) for i, j in zip(S, T)], f(m[3], n[3]))
    return dict(p=[g(m, n) for m, n in zip(A['p'], B['p'])], b=g(A['b'], B['b']))
def el(c, x, y, sc=1., rot=0., ayna=1, poz='acik', ten=TEN, avuc=True, bilek=70, w=6., cizgi=1., pul=0., t=0., kol=None):
    """rot=0: parmaklar yukarı. avuc: avuç içi mi görünüyor; pul 0..1: avuçta çıkan pullar; cizgi: avuç çizgileri (folyo)"""
    E_ = ELLER[poz] if isinstance(poz, str) else poz
    with c.yer(x, y, sc, rot, ayna):
        av = egri([(-48, -44), (-20, -62), (22, -58), (50, -36), (52, 20), (36, 56), (24, 62+bilek), (-30, 62+bilek), (-40, 50), (-54, 14)], True, .9); Q = [boru(uzat(a, b, *S), [k*1.02, k*1.04, k*.95, k*.84]) for a, b, S, k in E_['p']]; bq = boru(uzat(E_['b'][0]+14, E_['b'][1]+16, *E_['b'][2]), [E_['b'][3]*1.3, E_['b'][3]*1.1, E_['b'][3], E_['b'][3]*.8]); kiv = [len([s for s in S if s[0] > 1]) < 3 or abs(S[-1][1]-S[0][1]) > 60 for _, _, S, _ in E_['p']]
        duz = [q for q, k in zip(Q, kiv) if not k]; G = birles(av, *duz, bq); c.dol(G, ten); c.cz(G, w, uc=1, ucb=1)
        for q, k in zip(Q, kiv):
            if k: c.dol(q, ten); c.cz(q, w*.85)
        if poz in ('isaret', 'tut', 'firca'): c.dol(bq, ten); c.cz(boru(uzat(E_['b'][0]+14, E_['b'][1]+16, *E_['b'][2]), [E_['b'][3]*1.3, E_['b'][3]*1.1, E_['b'][3], E_['b'][3]*.8]), w*.85); c.dol(oval(-28, 22, 24, 26), ten)
        for (a, b, S, k), kk in zip(E_['p'], kiv):
            if kk: continue
            P = uzat(a, b, *S)
            if avuc:
                for j in (1, 2): d = math.radians(S[j][1]); X, Y_ = P[j]; n = (-math.sin(d), math.cos(d)); c.cz(egri([(X+n[0]*k*.30, Y_+n[1]*k*.30), (X+math.cos(d)*-2, Y_+math.sin(d)*-2), (X-n[0]*k*.30, Y_-n[1]*k*.30)], False, 1.), w*.42, uc=.2, ucb=.2)
            else: d = math.radians(S[2][1]); X, Y_ = P[3]; t_ = boru([(X-math.cos(d)*13, Y_-math.sin(d)*13), (X+math.cos(d)*1, Y_+math.sin(d)*1)], [k*.52, k*.46]); c.dol(t_, R('F9E3D2')); c.cz(t_, w*.42)
        for (a, b, S, k), (a2, b2, S2, k2) in list(zip(E_['p'], E_['p'][1:])): c.cz(egri([((a+a2)/2, min(b, b2)-14), ((a+a2)/2, max(b, b2)+2)], False, 1.), w*.6, uc=.9, ucb=.1)
        if avuc and cizgi > 0:
            L = [[(-46, -4), (-22, -22), (10, -26), (44, -14)], [(-46, 2), (-18, -4), (12, 10), (34, 34)], [(-44, 4), (-24, 14), (-14, 38), (-16, 60)]]
            for i, P in enumerate(L): q = ornekle(egri(P, False, 1.), 24); m = max(2, int(24*min(1, max(0, cizgi*1.4-i*.2)))); c.cz(cok(q[:m], False), w*.62, uc=.7, ucb=.2)
        if pul > 0:
            g = np.random.default_rng(3); N = [(i*19+(9.5 if j % 2 else 0), -50+j*15.5) for j in range(9) for i in range(-3, 4)]
            for i, (a, b) in enumerate(N):
                if abs(a) > 44-(8 if b > 40 else 0): continue
                u = ss(pul*2.0-.011*(b+50)*.8-g.uniform(0, .3))
                if u > 0: q = egri([(a-10*u, b-8*u), (a, b-10*u), (a+10*u, b-8*u), (a+8*u, b+6*u), (a, b+13*u), (a-8*u, b+6*u)], True, .9); (c.yal(q, ALTIN) if (i*5) % 7 < 2 else c.dol(q, (YESIL, ZUMRUT, MAVI)[i % 3])); c.cz(q, 2.6)
def kafa(c, x, y, sc=1., don=0., egik=0., ayna=1, tip='camsab', kirp=0., bak=(0., 0.), agiz=0., kas=0., gul=0., sakal=None, ten=TEN, ter=0., goz_r=None):
    """baş: don -1..1 yana dönüş, kas -1 (çatık) .. 1 (kalkık), gul ağız kıvrımı, sakal 0..1 uzunluk"""
    bs = dict(camsab=dict(sac='kivir', biyik=.25, sakal=0.), vezir=dict(sarik='mor', biyik=1., sakal=.62), padisah=dict(sarik='kirmizi', biyik=.8, sakal=.12), oduncu1=dict(fes=NARC, biyik=.8, sakal=0.), oduncu2=dict(fes=MAVI, biyik=0., sakal=.5), oduncu3=dict(fes=SARI, biyik=1., sakal=.0), camsabv=dict(sarik='mor', biyik=.25, sakal=.42, sac='kivir'), halk1=dict(biyik=1., kel=1), halk2=dict(biyik=.4, sac='duz'), halk3=dict(sakal=1., biyik=.6, kel=1, ak=1), davulcu=dict(sakal=.3, biyik=1., ak=1, kasket=R('4A5262')))[tip]
    kil = R('B9B3A6') if bs.get('ak') else SIYAH; sk = bs.get('sakal', 0) if sakal is None else sakal
    with c.yer(x, y, sc, egik, ayna):
        D = don*26
        if bs.get('sac') == 'kivir': q = birles(*[daire(a+D*.2, b, r) for a, b, r in ((-86, -96, 40), (-52, -132, 42), (0, -146, 46), (52, -132, 42), (86, -96, 40), (-100, -46, 34), (100, -46, 34), (-98, 0, 26), (98, 0, 26))]); c.konturlu(q, kil, 5); [c.cz(egri([(a-14, b+8), (a-4, b-12), (a+14, b-6), (a+8, b+8)], False, 1.), 4, LAC, uc=.3, ucb=.3) for a, b in ((-60, -128), (0, -146), (60, -128), (-94, -60), (94, -60), (-96, -8), (96, -8))]
        if bs.get('sac') == 'duz': c.konturlu(egri([(-98, 10), (-108, -90), (0, -160), (108, -90), (98, 10), (0, -60)], True, 1.), kil, 5)
        for s in (1, -1): k = 1-s*don*.5; q = oval(s*98-D*.55, 6, 15*max(.35, k), 24); c.konturlu(q, ten, 5); c.cz(egri([(s*98-D*.55-3, -4), (s*98-D*.55+5, 4), (s*98-D*.55-2, 14)], False, 1.), 3)
        f = egri([(0, -124), (72, -106), (98, -36), (92, 40), (60, 96), (0, 122), (-60, 96), (-92, 40), (-98, -36), (-72, -106)], True, 1.); c.dol(f, ten)
        with c.icinde(f):
            for s in (1, -1): c.allik(s*56+D*.8, 44, 36, 'E0644E', 150)
            if sk > .02: q = egri([(-104, -4), (-78, 20), (-50, 46), (-26, 52), (D*.7, 44), (26, 52), (50, 46), (78, 20), (104, -4), (110, 140), (0, 180), (-110, 140)], True, .9); c.dol(q, kil)
        c.cz(f, 7)
        if sk > .02:
            U = 40+110*sk; DK = [(-95, 22), (-86, 84), (-46, 118+U*.35), (D*.5, 116+U), (46, 118+U*.35), (86, 84), (95, 22)]; q = egri(DK+[(62, 48), (D*.7, 54), (-62, 48)], True, 1.); c.dol(q, kil); c.cz(egri(DK, False, 1.), 6, uc=.7, ucb=.7); [c.cz(egri([(a, 92+abs(a)*-.2), (a*.8+D*.3, 106+U*.45), (a*.4+D*.5, 112+U*.8)], False, 1.), 3.4, R('8E877A') if bs.get('ak') else LAC, uc=.4, ucb=.1) for a in (-50, -25, 0, 25, 50)]
        for s in (1, -1):
            g = 1-max(0., s*don)*.34; X = s*44+D; ky = -58-kas*8; c.cz(egri([(X-s*30*g, ky+(-kas*0+ (10 if kas < 0 else 2))+(-kas*7)), (X-s*2, ky-13), (X+s*32*g, ky-7), (X+s*48*g, ky+12)], False, 1.), 13, kil, uc=.85, ucb=.12)
            q = egri([(X-s*30*g, -10), (X-s*10*g, -31), (X+s*14*g, -31), (X+s*34*g, -12), (X+s*12*g, 3), (X-s*12*g, 3)], True, 1.); c.dol(q, AK); kap = -36+42*min(1., kirp)
            with c.icinde(q): gx, gy = X+bak[0]*13+D*.2, -14+bak[1]*7; (c.yaldizli(daire(gx, gy, 15), ALTIN, 4) if goz_r == 'altin' else c.dol(daire(gx, gy, 14), goz_r or SIYAH)); c.dol(daire(gx, gy, 6.5), SIYAH); c.dol(daire(gx-5, gy-6, 3.6), AK); c.dol(cok([(X-60, -70), (X+60, -70), (X+60, kap+2), (X, kap-3), (X-60, kap+2)]), ten); c.cz(egri([(X-50, kap+2), (X, kap-3), (X+50, kap+2)], False, 1.), 5)
            if kirp > .86: c.dol(egri([(X-36*g, -12), (X, -36), (X+36*g, -12), (X, 9)], True, 1.), ten); c.cz(egri([(X-s*33*g, -15), (X-s*12*g, 0), (X+s*14*g, 0), (X+s*38*g, -16)], False, 1.), 9.5, uc=.5, ucb=.3); [c.cz(cok([(X+s*k*g, -2-abs(k-4)*.12), (X+s*(k*1.28+3)*g, 10-abs(k-4)*.10)], False), 4.5, uc=1, ucb=.2) for k in (-14, 4, 21)]; c.cz(egri([(X-s*24*g, -28), (X, -34), (X+s*28*g, -28)], False, 1.), 3, R('B98058'), uc=.2, ucb=.2); continue
            c.cz(q, 5.5); c.cz(egri([(X-s*32*g, -8), (X-s*8*g, -34), (X+s*18*g, -34), (X+s*42*g, -14)], False, 1.), 8, uc=.4, ucb=.1)
        s = 1 if don >= 0 else -1; c.cz(egri([(D*1.2-s*7, -26), (D*1.35-s*2, 12), (D*1.7+s*10, 30), (D*1.55+s*4, 40), (D*1.2-s*8, 40)], False, 1.), 5.5)
        a = 15*agiz; my = 66; q = egri([(D-24, my-gul*7), (D-10, my-4), (D, my-2), (D+10, my-4), (D+24, my-gul*7), (D+11, my+7+a), (D, my+9+a), (D-11, my+7+a)], True, 1.); c.konturlu(q, R('B4523E'), 4.)
        if agiz > .15: c.dol(egri([(D-15, my+1), (D, my+1), (D+15, my+1), (D, my+4+a*.9)], True, 1.), SIYAH)
        else: c.cz(egri([(D-23, my-gul*6), (D, my+3), (D+23, my-gul*6)], False, 1.), 4)
        if bs.get('biyik', 0) > 0:
            b_ = bs['biyik']
            for s in (1, -1): q = egri([(D, 48), (D+s*20, 45), (D+s*(26+30*b_), 55-5*b_), (D+s*(34+44*b_), 50-24*b_), (D+s*(26+28*b_), 60+6*b_), (D+s*14, 54+6*b_)], True, 1.); c.dol(q, kil); c.cz(q, 3.5, SIYAH)
        if ter > 0: [c.konturlu(egri([(a, b-14), (a+8, b+2), (a, b+9), (a-8, b+2)], True, .8), MAVI, 3) for a, b in ((-70+D, -70), (76+D, -40), (-84+D, 10+20*ter))]
        if bs.get('fes'): q = egri([(-100, -72), (-84, -150), (-30, -176), (30, -176), (84, -150), (100, -72), (0, -96)], True, .8); c.konturlu(q, bs['fes'], 6); c.cz(egri([(-94, -100), (0, -124), (94, -100)], False, 1.), 9, SARI, uc=1, ucb=1); [c.yaldizli(daire(a, -112-9*math.cos(a/60), 7), w=3) for a in (-72, -36, 0, 36, 72)]
        if bs.get('kasket'): q = egri([(-104, -66), (-112, -128), (-60, -174), (20, -180), (96, -150), (116, -96), (104, -66), (0, -92)], True, .9); c.konturlu(q, bs['kasket'], 6); [c.cz(egri([(k*30, -172+abs(k)*6), (k*40, -130), (k*36, -92)], False, 1.), 4, R('343B48'), uc=.4, ucb=.3) for k in (-2, -1, 1, 2)]; c.konturlu(egri([(-86, -80), (0, -106), (86, -80), (74, -54), (0, -72), (-74, -54)], True, 1.), R('3A414E'), 6)
        if bs.get('sarik'):
            r1, r2 = (MOR, R('7E3E78')) if bs['sarik'] == 'mor' else (AK, R('DDD2BC')); c.konturlu(egri([(-56, -150), (-36, -236), (0, -256), (36, -236), (56, -150)], True, .8), KIRMIZI if bs['sarik'] == 'kirmizi' else SIYAH, 6)
            for i, (a, b, u, v, ro) in enumerate(((0, -178, 108, 34, .0), (-14, -142, 122, 38, -.10), (12, -104, 118, 34, .08))):
                with c.yer(a, b, 1., ro): q = oval(0, 0, u, v); c.konturlu(q, r1 if i % 2 else r2, 6); [c.cz(egri([(-u*.8+k*u*.4, v*.5), (-u*.6+k*u*.4, -v*.1), (-u*.3+k*u*.4, -v*.75)], False, 1.), 3.6, uc=.3, ucb=.3) for k in range(4)]
            c.yaldizli(egri([(-20, -150), (0, -196), (20, -150), (0, -126)], True, .8), w=5); c.konturlu(daire(0, -152, 10), KIRMIZI if bs['sarik'] == 'mor' else YESIL, 4)
            if bs['sarik'] == 'mor': c.cz(egri([(0, -190), (10, -250), (44, -300), (86, -312)], False, 1.), 26, SIYAH, uc=.3, ucb=.12); c.cz(egri([(2, -200), (14, -250), (44, -292), (74, -304)], False, 1.), 5, MAVI, uc=.4, ucb=.1)
            else: [c.cz(egri([(0, -194), (s*8, -250), (s*20, -290)], False, 1.), 9, GUMUSR, uc=.5, ucb=.2) for s in (-1, 0, 1)]
GUMUSR = R('E9E4D2')
def desenli(c, q, r, r2=SARI, boy=64, tur='cicek', kay=(0, 0), w=6.):
    """kumaş: düz boya üstünde tekrar eden bezek, folyo benek"""
    c.dol(q, r); b = q.getBounds()
    with c.icinde(q):
        for i in range(int(b.width()//boy)+2):
            for j in range(int(b.height()//boy)+2):
                x, y = b.left()+i*boy+(boy/2 if j % 2 else 0)+kay[0], b.top()+j*boy+kay[1]
                if tur == 'cicek': [c.dol(daire(x+boy*.17*math.cos(a), y+boy*.17*math.sin(a), boy*.10), r2) for a in np.arange(5)*2*math.pi/5]; c.yal(daire(x, y, boy*.09))
                elif tur == 'baklava': p = cok([(x, y-boy*.30), (x+boy*.2, y), (x, y+boy*.30), (x-boy*.2, y)]); c.dol(p, r2); c.yal(cok([(x, y-boy*.13), (x+boy*.09, y), (x, y+boy*.13), (x-boy*.09, y)]))
                elif tur == 'cizgi': c.dol(kutu(b.left()+i*boy, b.top()-5, b.left()+i*boy+boy*.36, b.bottom()+5), r2)
                elif tur == 'dal': c.cz(egri([(x-boy*.3, y+boy*.2), (x, y-boy*.1), (x+boy*.3, y+boy*.1)], False, 1.), 4, r2); c.yal(daire(x+boy*.3, y+boy*.06, boy*.08)); [c.dol(oval(x+k*boy*.16, y-boy*.02-k*4, boy*.09, boy*.05), r2) for k in (-1, 1)]
    c.cz(q, w)
kar_ = lambda a, b, u: a+(b-a)*u
UC_ = dict(isaret=(-37, -150), firca=(-20, -118), uzan=(-9, -150), acik=(-9, -150), tut=(0, -60))
def kol2(c, omuz, uc, sc=1., rot=0., poz='uzan', ayna=1, w=(150, 120, 80), r=KIRMIZI, desen=None, manset=ALTIN, ten=TEN, avuc=False, uctan=True, dirsek=None, yon=1, el_=True, **k):
    """kol: elin ucu (ya da uctan=False ise avuç ortası) tam verilen yerde; yen bileğe oturur, dirsek kendiliğinden"""
    co, si = math.cos(rot), math.sin(rot); R_ = lambda x, y: (sc*(x*ayna*co-y*si), sc*(x*ayna*si+y*co)); ux, uy = R_(*UC_[poz]) if uctan else (0, 0); hx, hy = uc[0]-ux, uc[1]-uy; bx, by = [a+b for a, b in zip((hx, hy), R_(0, 92))]; gx, gy = [a+b for a, b in zip((hx, hy), R_(0, 92+170/max(.5, sc)*.8))]
    if dirsek is None: dx, dy = gx-omuz[0], gy-omuz[1]; L = math.hypot(dx, dy)+1e-6; b_ = max(0., 1-L/900)*170*yon; dirsek = (omuz[0]+dx*.52-dy/L*b_, omuz[1]+dy*.52+dx/L*b_)
    el_ and el(c, hx, hy, sc, rot, ayna, poz, ten, avuc, 66, 6.5/max(.5, sc**.5)*.95 if sc < 1.6 else 6.5, **k); q = boru([omuz, dirsek, (gx, gy), (bx, by)], [w[0], w[1], w[2]*1.12, w[2]], 40); (desenli(c, q, r, desen[0], desen[1], desen[2]) if desen else c.konturlu(q, r, 6))
    if manset is not None: T = np.array(R_(0, -1))/sc; N = np.array([-T[1], T[0]]); e = np.array([bx, by]); k_ = w[2]*.56; c.yaldizli(cok([e-T*14+N*k_, e+T*10+N*k_*1.08, e+T*10-N*k_*1.08, e-T*14-N*k_]), manset, 5)
    return hx, hy
def tas_alt(c, x, y, sc=1., u=1., ton=ALTIN):
    """ağza dikilmiş tas: dışı ve ayağı görünür"""
    with c.yer(x, y, sc): c.yaldizli(egri([(-96, -30), (-70, -52), (0, -60), (70, -52), (96, -30), (84, 26+16*u), (40, 58+20*u), (-40, 58+20*u), (-84, 26+16*u)], True, 1.), ton, 7); c.cz(egri([(-94, -30), (0, -44), (94, -30)], False, 1.), 5); [c.cz(egri([(0, 18+8*u), (34*math.cos(a-.25), 18+8*u+(14+9*u)*math.sin(a-.25)), (44*math.cos(a), 18+8*u+(18+11*u)*math.sin(a)), (34*math.cos(a+.25), 18+8*u+(14+9*u)*math.sin(a+.25)), (0, 18+8*u)], False, 1.), 3.4, uc=.6, ucb=.6) for a in np.arange(6)*math.pi/3]; c.konturlu(oval(0, 18+8*u, 9, 5+3*u), KIRMIZI, 3); [c.cz(egri([(a, -34), (a*.9, 0), (a*.62, 26)], False, 1.), 3.5) for a in (-72, 72)]
def kolu(c, P, w=(64, 50, 40), r=KIRMIZI, desen=None, manset=ALTIN, el_poz='acik', el_sc=.42, avuc=False, ten=TEN, rot=None, ayna=1, elsiz=False, pul=0., cizgi=1.):
    """kol: omuz, dirsek, bilek noktaları; ucunda el"""
    a = math.atan2(P[-1][1]-P[-2][1], P[-1][0]-P[-2][0]); f_ = lambda p, q, u: (p[0]+(q[0]-p[0])*u, p[1]+(q[1]-p[1])*u); w = list(w); q = boru(P, w) if len(P) != 3 else boru([P[0], f_(P[0], P[1], .72), f_(P[1], P[2], .28), P[2]], [w[0], kar_(w[0], w[1], .75), kar_(w[1], w[2], .3), w[2]], 34)
    if not elsiz: el(c, P[-1][0]+math.cos(a)*34*el_sc/.42, P[-1][1]+math.sin(a)*34*el_sc/.42, el_sc, (a+math.pi/2) if rot is None else rot, ayna, el_poz, ten, avuc, 40, 6.5/max(.5, el_sc**.5)*.9, pul=pul, cizgi=cizgi)
    (desenli(c, q, r, desen[0], desen[1], desen[2]) if desen else c.konturlu(q, r, 6))
    if manset is not None:
        e = np.array(P[-1], float); T = np.array([math.cos(a), math.sin(a)]); N = np.array([-T[1], T[0]]); k = w[-1]*.56; c.yaldizli(cok([e-T*14+N*k, e+T*8+N*k*1.1, e+T*8-N*k*1.1, e-T*14-N*k]), manset, 5)
def kaftan(c, x, y, boy=430, en=(120, 250), r=KIRMIZI, desen=(SARI, 62, 'cicek'), ic=AK, kusak=YESIL, sal=0., w=7., yaka=True):
    """boyundan (x, y) aşağı inen kaftan: önü açık, içi görünür, folyo şeritli"""
    a, b = en; q = egri([(x-46, y-6), (x-a, y+34), (x-a*.98, y+boy*.45), (x-b*.5+sal*.5, y+boy*.8), (x-b*.62+sal, y+boy), (x+b*.62+sal, y+boy), (x+b*.5+sal*.5, y+boy*.8), (x+a*.98, y+boy*.45), (x+a, y+34), (x+46, y-6)], True, .7); desenli(c, q, r, *desen, w=w) if desen else c.konturlu(q, r, w)
    p = egri([(x-30, y-4), (x-34, y+boy*.42), (x-44+sal*.8, y+boy), (x+44+sal*.8, y+boy), (x+34, y+boy*.42), (x+30, y-4)], True, .6); c.konturlu(p, ic, 5)
    for s in (1, -1): c.yaldizli(egri([(x+s*30, y-6), (x+s*34, y+boy*.42), (x+s*44+sal*.8, y+boy), (x+s*62+sal*.8, y+boy), (x+s*52, y+boy*.42), (x+s*50, y-2)], True, .5), w=4.5)
    if kusak is not None: k = egri([(x-a*1.0, y+boy*.40), (x, y+boy*.44), (x+a*1.0, y+boy*.40), (x+a*1.0, y+boy*.51), (x, y+boy*.55), (x-a*1.0, y+boy*.51)], True, .6); desenli(c, k, kusak, SARI, 34, 'baklava', w=5.5)
def insan(c, x, y, sc=1., ayna=1, tip='camsab', kiy='camsab', don=0., egik=0., kollar=(), kafa_=None, sal=0., boy=430, ayak=True, yurur=0., bas=1.):
    """ayakta figür: (x, y) ayakların ortası"""
    K = dict(camsab=dict(r=R('2E7F8C'), desen=(R('F4EBD6'), 54, 'dal'), ic=SARI, kusak=KIRMIZI), vezir=dict(r=MOR, desen=(R('9A5A92'), 66, 'baklava'), ic=R('26102A'), kusak=SARI), padisah=dict(r=KIRMIZI, desen=(SARI, 62, 'cicek'), ic=AK, kusak=YESIL), oduncu1=dict(r=NARC, desen=None, ic=R('8E3A1A'), kusak=LAC), oduncu2=dict(r=R('35608F'), desen=(R('7FA9D0'), 40, 'cizgi'), ic=R('22405F'), kusak=KIRMIZI), oduncu3=dict(r=YESIL, desen=None, ic=SARI, kusak=MOR), tellal=dict(r=SARI, desen=(NARC, 48, 'baklava'), ic=R('C98A2A'), kusak=MAVI), yeni=dict(r=MOR, desen=(R('9A5A92'), 66, 'baklava'), ic=R('26102A'), kusak=SARI))[kiy]
    with c.yer(x, y, sc, 0., ayna):
        yk = -boy-40
        if ayak:
            for s in (1, -1): o = s*46+yurur*s*34; c.konturlu(egri([(o-22, -50), (o+20, -50), (o+30, -16), (o+74, -4), (o+70, 14), (o-26, 14)], True, .7), KIRMIZI if kiy != 'camsab' else R('7A4A22'), 6)
        g = [k for k in kollar if k.get('arka')]; [kolu(c, **{'r': K['r'], 'desen': K['desen'], **{a: b for a, b in k.items() if a != 'arka'}}) for k in g]
        kaftan(c, 0, yk, boy, r=K['r'], desen=K['desen'], ic=K['ic'], kusak=K['kusak'], sal=sal); c.konturlu(egri([(-30, yk-34), (30, yk-34), (36, yk+4), (0, yk+20), (-36, yk+4)], True, .7), TEN, 5)
        kafa(c, don*10, yk-122*bas, .92*bas, don, egik, 1, tip, **(kafa_ or {}))
        [kolu(c, **{'r': K['r'], 'desen': K['desen'], **k}) for k in kollar if not k.get('arka')]
def yilancik(c, P, w=20., r=ZUMRUT, r2=SARI, goz=1., bas=1., ton=ALTIN, dil=0., bak=None, agiz=0., desen=True, kont=5.):
    """küçük yılan: P kuyruktan başa noktalar; ucuz çizim"""
    q = ornekle(egri(P, False, 1.), 44); d = np.gradient(q, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]+1e-6; N = np.stack([-d[:, 1], d[:, 0]], 1); u = np.linspace(0, 1, 44); e = np.interp(u, (0, .12, .55, .9, 1), (.10, .5, 1., .74, .62))*w/2
    f = lambda k: cok(np.vstack([q+N*(e*k[0]+k[1])[:, None], (q-N*(e*k[0]+k[1])[:, None])[::-1]])); c.dol(f((1., kont)), SIYAH); c.dol(f((1., 0)), r)
    if desen: [c.dol(cok([q[i]-d[i]*w*.42, q[i]+N[i]*e[i]*.7, q[i]+d[i]*w*.42, q[i]-N[i]*e[i]*.7]), r2) if (i//4) % 2 else c.yal(cok([q[i]-d[i]*w*.40, q[i]+N[i]*e[i]*.66, q[i]+d[i]*w*.40, q[i]-N[i]*e[i]*.66]), ton) for i in range(6, 40, 4)]
    a = math.atan2(*(d[-1][::-1])) if bak is None else bak; h = w*.92*bas
    with c.yer(q[-1][0], q[-1][1], h/20., a):
        if dil > 0: c.cz(egri([(24, 0), (34, 1), (44*dil+6, -4)], False, 1.), 3, KIRMIZI); c.cz(egri([(34, 1), (44*dil+4, 7)], False, 1.), 3, KIRMIZI)
        if agiz > .1:
            A = agiz*.42
            with c.yer(-4, 3, 1., A): c.konturlu(egri([(-8, -4), (14, -2), (27, 2), (14, 9), (-8, 9)], True, 1.), r, 3.6); c.dol(egri([(-2, -3), (14, -2), (24, 2), (8, 4)], True, 1.), KIRMIZI)
            with c.yer(-4, -2, 1., -A): [c.dol(cok([(k, 4), (k+5, 4), (k+2, 15)]), AK) for k in (10, 18)]; c.konturlu(egri([(-10, -11), (8, -13), (25, -4), (27, 4), (8, 6), (-10, 8)], True, 1.), r, 3.6)
        else: c.konturlu(egri([(-14, -12), (6, -14), (25, -6), (26, 4), (6, 13), (-14, 12)], True, 1.), r, 3.6)
        if goz > .1: k = oval(8, -4, 5.4, 5.4*goz); c.yal(k, ALTIN); c.cz(k, 2.2); c.dol(oval(8.6, -4, 1.6, 4.4*goz), SIYAH)
        else: c.cz(egri([(2, -5), (8, -2), (14, -5)], False, 1.), 2.6)
def kup(c, x, y, sc=1., r=NARC, bal=0., rot=0.):
    """testi; bal 0..1 ağızdan taşan altın"""
    with c.yer(x, y, sc, rot):
        for s in (1, -1): c.cz(egri([(s*34, -96), (s*74, -92), (s*70, -40), (s*52, -30)], False, 1.), 13, uc=1, ucb=1); c.cz(egri([(s*34, -96), (s*74, -92), (s*70, -40), (s*52, -30)], False, 1.), 5, r, uc=1, ucb=1)
        q = egri([(-30, -118), (30, -118), (34, -92), (62, -40), (44, 26), (22, 44), (-22, 44), (-44, 26), (-62, -40), (-34, -92)], True, .9); desenli(c, q, r, SARI, 40, 'baklava', w=6.5); c.konturlu(oval(0, -118, 36, 11), SIYAH, 5)
        if bal > 0: c.yaldizli(oval(0, -120, 31, 9), w=3.5); c.yaldizli(egri([(-20, -116), (-8, -112), (-8, -112+60*bal), (-15, -104+64*bal), (-22, -112+60*bal)], True, .8), w=4)
def tas_(c, x, y, sc=1., ton=GUMUS, su=1., rot=0., sr=None):
    """hamam tası / çorba tası"""
    with c.yer(x, y, sc, rot):
        q = egri([(-92, -18), (-80, 26), (-44, 56), (44, 56), (80, 26), (92, -18)], True, .7); c.yaldizli(q, ton, 7); c.yaldizli(oval(0, -18, 93, 22), ton, 6); [c.cz(egri([(a, 6), (a*.8, 26), (a*.55, 44)], False, 1.), 3.5) for a in (-64, -32, 0, 32, 64)]; c.yaldizli(oval(0, -16, 16, 5), ton, 3)
        if su > 0: c.konturlu(oval(0, -17, 80, 16), sr or MAVI, 4); c.cz(egri([(-50, -20), (-20, -25), (10, -20)], False, 1.), 4, AK, uc=.2, ucb=.2)
def tac_(c, x, y, sc=1., rot=0.):
    with c.yer(x, y, sc, rot):
        T_ = [(-126, 116), (-158, -10), (-116, 28), (-98, -70), (-54, 4), (0, -128), (54, 4), (98, -70), (116, 28), (158, -10), (126, 116), (70, 100), (0, 94), (-70, 100)]; c.yaldizli(oval(0, 100, 126, 24), (.6, .42, .12), 6); c.yaldizli(cok(T_), w=8); c.cz(egri([(-136, 78), (-70, 52), (0, 44), (70, 52), (136, 78)], False, 1.), 5)
        for a, b, r_, k in ((0, -18, 20, KIRMIZI), (0, -70, 8, YESIL), (-112, 48, 10, YESIL), (112, 48, 10, YESIL), (-46, 60, 9, MAVI), (46, 60, 9, MAVI), (0, 56, 11, KIRMIZI), (0, -136, 13, KIRMIZI), (-98, -78, 10, AK), (98, -78, 10, AK), (-160, -18, 10, KIRMIZI), (160, -18, 10, KIRMIZI)): c.konturlu(daire(a, b, r_), k, 4.5); c.dol(daire(a-r_*.3, b-r_*.35, r_*.24), AK)
def tarak(c, x, y, sc=1., rot=0.):
    with c.yer(x, y, sc, rot): [c.konturlu(kutu(-70+i*13, 0, -63+i*13, 62, 3), SARI, 3) for i in range(11)]; q = egri([(-80, 8), (-84, -24), (-40, -44), (0, -56), (40, -44), (84, -24), (80, 8)], True, .7); c.yaldizli(q, w=6); [c.konturlu(daire(a, b, 7), k, 3) for a, b, k in ((0, -30, KIRMIZI), (-34, -20, YESIL), (34, -20, YESIL))]
def selvi(c, x, y, h=300, r=ZUMRUT, r2=YESIL, sal=0.):
    """servi: alev gibi, içinde dal bezek"""
    q = egri([(x, y), (x-h*.13, y-h*.12), (x-h*.15, y-h*.4), (x-h*.07+sal*.5, y-h*.75), (x+sal, y-h), (x+h*.07+sal*.5, y-h*.75), (x+h*.15, y-h*.4), (x+h*.13, y-h*.12)], True, .9); c.dol(kutu(x-h*.025, y-h*.05, x+h*.025, y+h*.09), R('5B3418')); c.cz(kutu(x-h*.025, y-h*.05, x+h*.025, y+h*.09), 5); c.konturlu(q, r, 6)
    for i in range(7): b = y-h*(.12+.115*i); k = h*(.105-.012*i)*(.75 if i == 0 else 1); X = x+sal*(i/7.)**1.5; c.cz(egri([(X-k, b-h*.03), (X, b+h*.02), (X+k, b-h*.03)], False, 1.), 4.5, r2)
def ev(c, x, y, w=150, h=170, r=SARI, dam=NARC, kapi=MAVI, kubbe=False, isik=True):
    c.konturlu(kutu(x-w/2, y-h, x+w/2, y), r, 6)
    if kubbe: c.konturlu(egri([(x-w*.5, y-h), (x-w*.40, y-h-w*.34), (x, y-h-w*.52), (x+w*.40, y-h-w*.34), (x+w*.5, y-h)], True, .9), dam, 6); c.yaldizli(daire(x, y-h-w*.56, 8), w=4)
    else: c.konturlu(cok([(x-w*.6, y-h), (x-w*.42, y-h-w*.3), (x+w*.42, y-h-w*.3), (x+w*.6, y-h)]), dam, 6); [c.cz(egri([(x-w*.5+i*w*.2, y-h-2), (x-w*.4+i*w*.17, y-h-w*.27)], False, 1.), 3.4) for i in range(6)]
    k = birles(kutu(x-w*.14, y-h*.36, x+w*.14, y), daire(x, y-h*.36, w*.14)); c.konturlu(k, kapi, 5)
    for s in (1, -1): p = birles(kutu(x+s*w*.31-w*.08, y-h*.72, x+s*w*.31+w*.08, y-h*.5), daire(x+s*w*.31, y-h*.72, w*.08)); (c.yaldizli(p, w=4.5) if isik else c.konturlu(p, SIYAH, 4.5)); c.cz(cok([(x+s*w*.31, y-h*.8), (x+s*w*.31, y-h*.5)], False), 3)
