"""Şahmeran'ın dünyası: figür, çiçek, çerçeve"""
from cam import *
def cicek(c, x, y, r, renk=KIRMIZI, ic=SARI, n=6, rot=0.):
    with c.yer(x, y, r/50., rot):
        for i in range(n):
            a = i*2*math.pi/n; u, v = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)]); P = [u*8+v*5, u*30+v*17, u*50+v*9, u*53, u*50-v*9, u*30-v*17, u*8-v*5]; q = egri(P, True, 1.); c.konturlu(q, renk, 4.5); c.cz(cok([u*16, u*38], False), 4, ic)
        q = skia.Path(); q.addCircle(0, 0, 13); c.yaldizli(q, w=4)
def yaprak(c, x, y, L, rot, r=YESIL, damar=SARI): 
    with c.yer(x, y, L/100., rot): q = egri([(0, 0), (30, -20), (70, -20), (104, 0), (70, 20), (30, 20)], True, 1.); c.konturlu(q, r, 5); c.cz(cok([(8, 0), (90, 0)], False), 3.5, damar); [c.cz(cok([(k, 0), (k+16, s*11)], False), 2.8, damar) for k in (26, 46, 66) for s in (1, -1)]
class Omurga:
    """gövdenin orta çizgisi: konum, yön, kalınlık"""
    def __init__(s, P, en, n=260): q = egri(P, False, 1.); s.P = ornekle(q, n); d = np.gradient(s.P, axis=0); s.T = d/np.linalg.norm(d, axis=1)[:, None]; s.N = np.stack([-s.T[:, 1], s.T[:, 0]], 1); s.s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(s.P, axis=0), axis=1))]); s.L = s.s[-1]; u = s.s/s.L; s.w = np.interp(u, *zip(*en))
    def nok(s, a, v): i = np.interp(a, s.s, np.arange(len(s.s))); j = int(min(i, len(s.s)-2)); k = i-j; P, N, w = [m[j]*(1-k)+m[j+1]*k for m in (s.P, s.N, s.w)]; return P+N*w*v
    def kenar(s): return cok(np.vstack([s.P+s.N*s.w[:, None], (s.P-s.N*s.w[:, None])[::-1]]))
def govde(c, o, boy=46., K=6, kay=0., paleti=(ZUMRUT, YESIL), karin=True):
    """pullu gövde: kuyruktan başa üst üste binen pullar; orta sıra folyo"""
    k = o.kenar(); c.dol(k, SIYAH)
    with c.icinde(k):
        n = int(o.L/boy)+2
        for i in range(n, -2, -1):
            a = i*boy+kay % boy
            for j in range(-K, K+1):
                v = (j+(.5 if (i % 2) else 0.))/(K-.5)
                if abs(v) > 1.25: continue
                h = 1/(K-.5)*.62; f = lambda da, dv: o.nok(min(o.L, max(0, a+da)), v+dv); P = [f(0, -h), f(boy*.55, -h*1.02), f(boy*1.12, -h*.55), f(boy*1.42, 0), f(boy*1.12, h*.55), f(boy*.55, h*1.02), f(0, h)]; q = egri(P[::-1] if False else P, True, .9); e = abs(v)
                if karin and v > .58: c.dol(q, SARI if i % 2 else AK)
                elif e < .16 and i % 2 == 0 or (e < .45 and i % 4 == 1 and abs(abs(v)-.36) < .1): c.yal(q, ALTIN)
                elif v < -.62: c.dol(q, LAC if i % 2 else MAVI)
                else: c.dol(q, paleti[(i+j) % 2])
                c.cz(egri(P[1:-1], False, .9), 4.2, uc=.6, ucb=.6)
    c.cz(k, 8.5)
def yilanbasi(c, x, y, sc, rot=0., ayna=1, r=ZUMRUT, tac=False, dil=0., goz=1.):
    with c.yer(x, y, sc, rot, ayna):
        if dil > 0: c.cz(egri([(96, 6), (96+34*dil, 10), (96+62*dil, 2)], False, 1.), 6, KIRMIZI); c.cz(egri([(96+34*dil, 10), (96+60*dil, 22)], False, 1.), 5, KIRMIZI)
        if tac: q = cok([(-34, -36), (-44, -84), (-16, -62), (2, -98), (20, -62), (48, -84), (38, -36)]); c.yaldizli(q, w=6); [(lambda q: c.konturlu(q, KIRMIZI, 3.5))((lambda p: (p.addCircle(a, b, 6.5), p)[1])(skia.Path())) for a, b in ((-44, -86), (2, -100), (48, -86))]
        q = egri([(-60, -30), (0, -46), (64, -34), (102, -4), (92, 20), (40, 34), (-20, 36), (-64, 28)], True, 1.); c.konturlu(q, r, 7); c.cz(egri([(100, 4), (62, 12), (26, 8)], False, 1.), 5); q = skia.Path(); q.addOval(skia.Rect(18, -26, 46, -2)); c.konturlu(q, AK, 4.5)
        if goz > .2: q = skia.Path(); q.addCircle(34, -13, 6.5); c.dol(q, SIYAH)
        else: c.cz(cok([(18, -13), (46, -13)], False), 5)
        [c.cz(egri([(-46+i*20, -26), (-36+i*20, -14), (-46+i*20, -2)], False, 1.), 3.5, SARI) for i in range(3)]
def orgu(c, P, w, n=11, kayma=0., puskul=True, en=None):
    """saç örgüsü: üst üste binen boğumlar, arada altın halka"""
    o = Omurga(P, en or [(0, w), (.7, w*.86), (1, w*.34)], 90)
    for i in range(n, -1, -1):
        a = o.L*(i+.5)/(n+1); p = o.nok(a, 0); t = np.interp(a, o.s, np.arange(90)); T = o.T[int(t)]; r_ = math.atan2(T[1], T[0]); k = float(np.interp(a, o.s, o.w))
        with c.yer(p[0], p[1], 1., r_):
            for v in (1, -1): q = egri([(-k*.9, v*k*.10), (-k*.2, v*k*1.02), (k*1.0, v*k*.62), (k*1.15, -v*k*.10), (k*.2, -v*k*.05)], True, 1.); c.dol(q, SIYAH); c.cz(egri([(-k*.4, v*k*.62), (k*.3, v*k*.60), (k*.9, v*k*.22)], False, 1.), 3.4, MAVI, uc=.2, ucb=.2)
            if i % 4 == 3: q = skia.Path(); q.addRoundRect(skia.Rect(-7, -k*.95, 9, k*.95), 5, 5); c.yaldizli(q, w=4)
    if not puskul: return
    e = o.P[-1]; q = egri([e+np.array([-9, -4]), e+np.array([9, -4]), e+np.array([15, 34]), e+np.array([0, 44]), e+np.array([-15, 34])], True, 1.); c.konturlu(q, KIRMIZI, 5)
def para(c, x, y, r): q = skia.Path(); q.addCircle(x, y, r); c.yaldizli(q, w=max(3, r*.24)); q = skia.Path(); q.addCircle(x, y, r*.56); c.cz(q, max(1.8, r*.13))
def yuz(c, x, y, sc, t=0., kirp=0., bak=(0., 0.), agiz=0., kas=0., sac=True, tac=True, sal=0., gul=0., yas=0., rot=0., kolye=True, org=None):
    """Şahmeran'ın yüzü: ağır göz kapağı, altın göz, yanaklara tırmanan pul, sıra sıra para, altın taç"""
    ov = lambda a, b, u, v: (lambda p: (p.addOval(skia.Rect(a-u, b-v, a+u, b+v)), p)[1])(skia.Path()); da = lambda a, b, r_: ov(a, b, r_, r_)
    with c.yer(x, y, sc, rot):
        if sac:
            for s in (1, -1): q = egri([(0, -206), (s*108, -186), (s*158, -80), (s*160, 60), (s*150, 170), (s*96, 210), (s*60, 160), (0, 40)], True, 1.); c.dol(q, SIYAH); [c.cz(egri([(s*(40+i*20), -178+i*18), (s*(96+i*13), -60), (s*(104+i*12), 60), (s*(96+i*12), 160-i*8)], False, 1.), 3.6, MAVI if i % 2 else LAC) for i in range(5)]
        q = egri([(-50, 120), (50, 120), (58, 250), (-58, 250)], True, .4); c.konturlu(q, TEN, 6)
        with c.icinde(q): c.dol(egri([(-60, 130), (0, 214), (60, 130), (60, 190), (0, 246), (-60, 190)], True, 1.), R('C98A66', 170)); [[c.konturlu(egri([(s*(62-k*15-(i % 2)*7), 150+i*17), (s*(48-k*15-(i % 2)*7), 158+i*17), (s*(62-k*15-(i % 2)*7), 172+i*17), (s*(74-k*15-(i % 2)*7), 158+i*17)], True, .8), YESIL if (i+k) % 2 else ZUMRUT, 3) for k in range(2)] for i in range(6) for s in (1, -1)]
        f = egri([(0, -170), (76, -146), (112, -56), (108, 28), (76, 110), (30, 164), (0, 172), (-30, 164), (-76, 110), (-108, 28), (-112, -56), (-76, -146)], True, 1.); c.dol(f, TEN)
        with c.icinde(f):
            for s in (1, -1):
                c.allik(s*66, 50, 46, 'E9705F', 190)
                for i in range(12):                                                    # şakaktan çeneye inen pullar
                    for k in range(3):
                        v = -78+i*21; e = 118-max(0, v-20)*.50-max(0, -v-40)*.3; a = e-k*17-(i % 2)*8
                        if k == 2 and (i % 2 or abs(i-6) > 3): continue
                        q = egri([(s*a, v-13), (s*(a-11), v), (s*a, v+15), (s*(a+11), v)], True, .9); (c.yal(q, ALTIN) if (i+k) % 3 == 0 else c.dol(q, (ZUMRUT, YESIL, MAVI)[(i+k) % 3])); c.cz(q, 3.2)
        c.cz(f, 7.5)
        for s in (1, -1):
            c.cz(egri([(s*20, -70+kas*16), (s*48, -90+kas*3), (s*82, -84), (s*104, -58)], False, 1.), 11, uc=.9, ucb=.1)
            q = egri([(s*18, -8), (s*38, -34), (s*68, -37), (s*96, -14), (s*68, 4), (s*38, 6)], True, 1.); kap = -40+46*min(1., kirp)+9
            c.dol(q, AK)
            with c.icinde(q):
                X, Y_ = s*56+bak[0]*15, -15+bak[1]*9; c.yaldizli(da(X, Y_, 21), ALTIN, 4.5); c.dol(ov(X, Y_, 4.6, 18), SIYAH); c.dol(da(X-7, Y_-8, 3.6), AK)
                c.dol(cok([(s*0, -60), (s*120, -60), (s*120, kap+4), (s*56, kap-4), (s*0, kap+6)]), R('2E7C78')); c.cz(egri([(s*8, kap+4), (s*56, kap-5), (s*110, kap+4)], False, 1.), 6)
            if kirp > .86: c.dol(egri([(s*16, -8), (s*38, -36), (s*68, -39), (s*98, -14), (s*68, 6), (s*38, 8)], True, 1.), R('2E7C78')); c.cz(egri([(s*14, -10), (s*38, 5), (s*66, 4), (s*98, -14), (s*124, -24)], False, 1.), 11, uc=.5, ucb=.1); [c.cz(cok([(s*k, 3-abs(k-54)*.08), (s*(k*1.08-1), 17-abs(k-54)*.10)], False), 4.5, uc=1, ucb=.2) for k in (32, 50, 68, 84)]
            else: c.cz(q, 6); c.cz(egri([(s*12, -4), (s*36, -37), (s*70, -40), (s*100, -14), (s*128, -30)], False, 1.), 10, uc=.4, ucb=.08)
            [c.dol(da(s*(34+i*17), 20+(2-abs(i-1))*3, 3.4), R('1C6E68')) for i in range(3)]
        c.cz(egri([(-9, -30), (-11, 26), (-20, 46), (-4, 54), (12, 48)], False, 1.), 5); c.cz(egri([(6, 60), (4, 72)], False, 1.), 3.5)
        a = 13*agiz; q = egri([(-34-3*gul, 92-9*gul), (-14, 82), (0, 88), (14, 82), (34+3*gul, 92-9*gul), (16, 108+a), (0, 112+a), (-16, 108+a)], True, 1.); c.konturlu(q, KIRMIZI, 5)
        if agiz > .15: c.dol(egri([(-22, 95), (0, 95), (22, 95), (0, 99+a*.8)], True, 1.), SIYAH)
        else: c.cz(egri([(-32-3*gul, 92-9*gul), (0, 97), (32+3*gul, 92-9*gul)], False, 1.), 4.5)
        c.dol(da(0, 132, 4), R('1C6E68')); c.dol(da(-9, 140, 3), R('1C6E68')); c.dol(da(9, 140, 3), R('1C6E68'))
        for s in (1, -1):
            if sac and not (org and s == 1): orgu(c, [(s*118, -96), (s*146, 20), (s*(152+sal*8), 150), (s*(136+sal*26), 290), (s*(150+sal*44), 400)], 27)
            elif sac: orgu(c, org, 27, max(11, len(org)*4), 0., True, [(0, 27), (1, 25)])
            c.yaldizli(ov(s*122, 74, 15, 20), w=5); [para(c, s*(122+(k-1)*17), 104+abs(k-1)*-6+8, 8.5) for k in range(3)]
        if yas > 0: Y1 = 8+100*yas; q = egri([(56, Y1-26), (66, Y1), (56, Y1+11), (46, Y1)], True, .9); c.yaldizli(q, GUMUS, 4.5); c.cz(egri([(56, 8), (57, Y1-26)], False, 1.), 3.5, R('CFE6EE'), uc=.6, ucb=.6)
        if kolye:
         for k, (r0, n, pr) in enumerate(((58, 9, 10), (84, 11, 12), (114, 13, 14))): [para(c, r0*1.02*math.sin(u), 168+r0*.95*math.cos(u)*.82+k*4, pr) for u in np.linspace(-1.12, 1.12, n)]
        if tac:
            T_ = [(-126, -128), (-158, -254), (-116, -216), (-98, -314), (-54, -240), (0, -372), (54, -240), (98, -314), (116, -216), (158, -254), (126, -128), (70, -164), (0, -176), (-70, -164)]; q = cok(T_); c.yaldizli(q, w=8); c.cz(egri([(-136, -166), (-70, -202), (0, -214), (70, -202), (136, -166)], False, 1.), 5)
            [c.cz(egri([(s*30, -224), (s*52, -262), (s*82, -262), (s*88, -236), (s*68, -232)], False, 1.), 4.5) for s in (1, -1)]
            for a, b, r_, k in ((0, -262, 20, KIRMIZI), (0, -314, 8, YESIL), (-112, -196, 10, YESIL), (112, -196, 10, YESIL), (-46, -191, 9, MAVI), (46, -191, 9, MAVI), (0, -195, 11, KIRMIZI), (-86, -178, 8, KIRMIZI), (86, -178, 8, KIRMIZI), (0, -380, 13, KIRMIZI), (-98, -322, 10, AK), (98, -322, 10, AK), (-160, -262, 10, KIRMIZI), (160, -262, 10, KIRMIZI)): c.konturlu(da(a, b, r_), k, 4.5); c.dol(da(a-r_*.3, b-r_*.35, r_*.24), AK)
            [para(c, i*19.5, -138-10*math.cos(i*.42)+4*abs(i)*.4, 9.5) for i in range(-5, 6)]
def dal(c, P, u=1., w=9., yap=8, yL=78, r=R('0A3F33'), cic=KIRMIZI, cr=44, faz=0., yr=(YESIL, ZUMRUT)):
    """büyüyen dal: u 0..1; yapraklar sırayla açar, ucunda çiçek"""
    if u <= .01: return
    q = ornekle(egri(P, False, 1.), 80); k = max(2, int(80*min(1., u*1.15))); c.cz(cok(q[:k], False), w, SIYAH, uc=.9, ucb=.3); c.cz(cok(q[:k], False), w*.45, YESIL, uc=.9, ucb=.3)
    for i in range(yap):
        a = (i+.7)/(yap+.4); b = min(1., max(0., (u*1.25-a)*4.5))
        if b <= 0: continue
        j = min(78, int(a*79)); T = q[j+1]-q[j]; ro = math.atan2(T[1], T[0]); s = 1 if i % 2 else -1; yaprak(c, q[j][0], q[j][1], yL*(1-.35*a)*ss(b), ro+s*(.95-.15*a)+.05*math.sin(faz+i), yr[i % 2])
    b = min(1., max(0., (u-.72)/.28)); b > 0 and cicek(c, q[-1][0], q[-1][1], cr*ss(b)*(1+.10*math.sin(b*math.pi)), cic, rot=.3+.06*math.sin(faz))
def cerceve(c, k=54, r=LAC):
    """camın kenarındaki boyalı çerçeve"""
    q = skia.Path(); q.addRect(skia.Rect(0, 0, W, H)); q.addRect(skia.Rect(k, k, W-k, H-k)); q.setFillType(skia.PathFillType.kEvenOdd); c.dol(q, r)
    for (x0, y0, x1, y1) in ((0, k/2, W, k/2), (0, H-k/2, W, H-k/2), (k/2, 0, k/2, H), (W-k/2, 0, W-k/2, H)):
        L = math.hypot(x1-x0, y1-y0); n = int(L/64)
        for i in range(n+1): X, Y_ = x0+(x1-x0)*i/n, y0+(y1-y0)*i/n; p = cok([(X, Y_-15), (X+15, Y_), (X, Y_+15), (X-15, Y_)]); (c.yaldizli(p, w=4) if i % 2 else c.konturlu(p, KIRMIZI, 4))
    q = skia.Path(); q.addRect(skia.Rect(k, k, W-k, H-k)); c.cz(q, 9)
