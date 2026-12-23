"""Pilot: ilk 70 saniye. python pilot.py KARE klasor t1,t2,… | VIDEO cikti.mp4 t0 t1 [fps]"""
import sys; from motor import *; import random, subprocess, functools
once = functools.lru_cache(None)
YD = KOK+'/'
SUT = [R(YD+'parmak.png', (c, 0, c+138, 720), (206, 1080)) for c in (511, 681, 847, 1011)]
DIL = [R(YD+'parmak.png', (c, y, c+138, y+9), (206, 14)) for c, y in ((511, 100), (681, 300), (847, 500))]
SIK = R(YD+'pilot/sikke.png', None, (220, 220), np.array((.70, .72, .86), f32)); MUH = R(YD+'pilot/muhur.png', carp=.86); AKCE = R(YD+'pilot/sikke.png', carp=np.array((.78, .80, .92), f32))
def dolu(F, renk): F[:] = renk; return F
def zemin(t, dx=0, dy=0, ton=1.): return kagit(dx, dy, ton).copy()
# ── altın ──
def sutun(F, i, X, h, sal=0.):
    if h < 2: return F
    s = SUT[i % 4]; h = min(H, int(h)); y0 = H-h; r = R.__new__(R); r.a, r.c, r.w, r.h = s.a[:h], s.c[:h], s.w, h; return koy(F, r, X+103+sal, y0+h/2, golge=.62, off=(20, 10))
def dusen(F, i, X, t, a, b):
    """a–b arasında yükselen sütunun tepesine inen paralar"""
    for j in range(7):
        T = a+(b-a)*(j+.5)/7; u = (t-(T-.34))/.34
        if 0 < u < 1: h = H*io(sg(T, a, b)); koy(F, DIL[j % 3], X+103+random.Random(i*9+j).uniform(-9, 9), lerp(-60, H-h, u*u), rot=.5*(1-u)*(-1)**j, golge=.3)
@once
def yigin(n, x, y, gx, gh, seed=1):
    r = random.Random(seed); L = []
    for k in range(n): u = max(-2.1, min(2.1, r.gauss(0, 1))); L.append((r.uniform(y-gh*math.exp(-(u*.95)**2), y+30), x+u*gx, r.uniform(.24, .6), r.gauss(0, .25), r.uniform(.72, 1.25), k/n))
    return sorted(L)
def dok(F, t, t0, t1, L, s=.36, ust=-80):
    for y, x, e, q, p, k in L:
        T = lerp(t0, t1, (k*7.31) % 1*.25+(1-0)*k*.75); u = (t-T)/.36
        if u < 0: continue
        Y = lerp(ust, y, u*u) if u < 1 else y; koy(F, SIK, x, Y, s, rot=q+(0 if u >= 1 else (1-u)*5), sy=e if u >= 1 else .2+.8*abs(math.sin(u*9+k*40)), par=p, golge=.35, off=(4, 6))
    return F
# ── parçalar ──
@once
def cem_yuz():
    p = blok(72, 840, 930, 1720, 1640, 3.0)
    for q in ([(1251, 1304), (1260, 1303), (1269, 1310), (1270, 1326), (1263, 1331), (1255, 1322), (1250, 1312)], [(1301, 1323), (1312, 1319), (1319, 1322), (1320, 1331), (1312, 1339), (1302, 1337)]): cv2.fillPoly(p.ink, [np.array([p.yer(*z) for z in q]).astype(np.int32)], 0, cv2.LINE_AA)
    return p
def cem_goz(bx, by, kap=0.):
    p = cem_yuz(); q = P(p.ink.copy(), None, p.o, p.k); k = p.k
    for (x, y), pol in (((1261, 1316), [(1251, 1304), (1260, 1303), (1269, 1310), (1270, 1326), (1263, 1331), (1255, 1322), (1250, 1312)]), ((1311, 1329), [(1301, 1323), (1312, 1319), (1319, 1322), (1320, 1331), (1312, 1339), (1302, 1337)])):
        m = np.zeros_like(q.ink); X, Y = p.yer(x+bx*4.2, y+by*3); cv2.ellipse(m, (int(X), int(Y)), (int(5.2*k), int(6*k)), 8, 0, 360, 1., -1, cv2.LINE_AA); cv2.circle(m, (int(X-1.6*k), int(Y-2*k)), int(1.5*k), 0., -1, cv2.LINE_AA); pm = np.zeros_like(m); pts = [np.array([p.yer(*z) for z in pol]).astype(np.int32)]; cv2.fillPoly(pm, pts, 1., cv2.LINE_AA)
        if kap > .02: Yk = min(v[1] for v in pol)+(max(v[1] for v in pol)-min(v[1] for v in pol))*kap*.78; m[:int(p.yer(0, Yk)[1])] = 0; x0_, x1_ = min(v[0] for v in pol)-1, max(v[0] for v in pol)+1; cv2.polylines(m, [np.array([p.yer(lerp(x0_, x1_, u), Yk+2.6*math.sin(u*math.pi)-1) for u in np.linspace(0, 1, 12)]).astype(np.int32)], False, 1., int(2.6*k), cv2.LINE_AA)
        np.maximum(q.ink, m*pm, out=q.ink)
    return q
B112 = once(lambda: blok(112, 1040, 1000, 1960, 2420, 2.6)); 
BGOZ = [[(1423, 1556), (1431, 1545), (1443, 1546), (1449, 1553), (1447, 1562), (1438, 1568), (1427, 1570)], [(1484, 1556), (1492, 1549), (1516, 1547), (1515, 1557), (1505, 1564), (1492, 1563)]]
@once
def bay_kapali():
    p = B112(); q = P(p.ink.copy(), None, p.o, p.k)
    for g, c in zip(BGOZ, ([(1421, 1557), (1430, 1565), (1440, 1565), (1450, 1557)], [(1483, 1556), (1494, 1563), (1506, 1562), (1518, 1552)])): cv2.fillPoly(q.ink, [np.array([p.yer(*z) for z in g]).astype(np.int32)], 0, cv2.LINE_AA); cv2.polylines(q.ink, [np.array([p.yer(*z) for z in c]).astype(np.int32)], False, 1., int(4.6*p.k), cv2.LINE_AA)
    return q
BAY = lambda t: bay_kapali() if any(z <= t < z+.13 for z in (7.75, 9.55, 11.9, 15.35, 46.9, 49.3, 67.35)) else B112()
K45 = once(lambda: kes(45, [(985, 1068), (1040, 1008), (1150, 962), (1250, 930), (1312, 950), (1284, 1000), (1180, 1016), (1080, 1055), (1003, 1088), (990, 1126), (968, 1124), (958, 1100), (946, 1122), (930, 1165), (905, 1165), (900, 1135), (862, 1148), (838, 1122), (858, 1092), (892, 1088), (900, 1048), (922, 1028), (952, 1033), (975, 1068)], 3.2, 4))
def at_cizgi(): return [(1866, 2195), (1905, 2139), (1960, 2194), (2107, 2209), (2193, 2271), (2193, 2334), (2154, 2365), (2076, 2349), (2045, 2300), (1905, 2388), (1827, 2489), (1773, 2544), (1749, 2684), (1711, 2726), (1866, 2886), (1858, 2933), (1734, 2995), (1734, 3042), (1679, 3104), (1648, 3096), (1656, 3042), (1703, 2987), (1796, 2910), (1804, 2863), (1695, 2785), (1640, 2830), (1531, 2863), (1523, 3197), (1586, 3322), (1562, 3341), (1508, 3322), (1500, 3229), (1469, 3221), (1461, 2995), (1438, 2894), (1391, 2850), (1200, 2824), (1197, 2902), (1142, 2948), (1181, 3104), (1282, 3221), (1212, 3213), (1165, 3151), (1057, 2964), (1057, 2886), (1041, 2824), (917, 2840), (753, 2933), (730, 3213), (777, 3260), (700, 3264), (706, 2964), (753, 2840), (753, 2746), (816, 2622), (862, 2513), (963, 2458), (1158, 2458), (1250, 2440), (1594, 2420), (1656, 2340), (1811, 2217)]
BIN = [(1150, 2380), (1600, 2380), (1600, 2560), (1575, 2700), (1440, 2900), (1330, 2930), (1290, 2830), (1195, 2790), (1150, 2650)]
@once
def katir():
    p = kes(43, at_cizgi(), 1.25, 5); X = lambda x, y: tuple(int(v) for v in p.yer(x, y)); ink, m = p.ink, p.mask; r = random.Random(2)
    pad = 150; ink = cv2.copyMakeBorder(ink, 420, 0, 30, 30, cv2.BORDER_CONSTANT, value=0); m = cv2.copyMakeBorder(m, 420, 0, 30, 30, cv2.BORDER_CONSTANT, value=0); q = P(ink, m, (p.o[0]-30/p.k, p.o[1]-420/p.k), p.k); Y = lambda x, y: tuple(int(round(v)) for v in q.yer(x, y))
    def cz(pts, w=5, kap=False): cv2.polylines(q.ink, [np.array([Y(*z) for z in pts])], kap, 1., w, cv2.LINE_AA)
    def alan(pts): v = [np.array([Y(*z) for z in pts])]; cv2.fillPoly(q.ink, v, 0., cv2.LINE_AA); cv2.fillPoly(q.mask, v, 1., cv2.LINE_AA)
    # uzun kulaklar
    for ex, ey, yon in ((1888, 2205, -1), (1935, 2195, 1)):
        k = [(ex-14, ey), (ex-34+yon*8, ey-90), (ex-14+yon*22, ey-190), (ex+14+yon*10, ey-110), (ex+22, ey)]; alan(k); cz(k, 6)
        for i in range(6): cz([(ex-8+yon*3, ey-25-i*22), (ex+9+yon*5, ey-38-i*22)], 3)
    # örtü
    o = [(1130, 2440), (1590, 2400), (1650, 2560), (1610, 2790), (1100, 2830), (1090, 2600)]; alan(o); cz(o, 7, True)
    for i in range(34): u = i/33; x = lerp(1105, 1600, u); cz([(x, 2822-28*u-r.uniform(0, 8)), (x+5, 2740-28*u-r.uniform(0, 60))], 3)
    cz([(1096, 2790), (1612, 2752)], 4)
    # sandık
    s = [(1065, 2330), (1600, 2300), (1625, 2610), (1090, 2650)]; alan(s); cz(s, 9, True)
    for v in (.25, .5, .75): cz([(lerp(1065, 1090, v), lerp(2330, 2650, v)), (lerp(1600, 1625, v), lerp(2300, 2610, v))], 4)
    for v in range(4):
        for i in range(17): x = lerp(1085, 1600, r.random()); y0 = lerp(2345, 2632, (v+.25+.4*r.random())/4)-(x-1065)*.058; cz([(x, y0), (x+r.uniform(25, 80), y0-3)], 3)
    for u in (.16, .84):
        b = [(lerp(1065, 1600, u)-26, lerp(2330, 2300, u)), (lerp(1065, 1600, u)+26, lerp(2330, 2300, u)), (lerp(1090, 1625, u)+26, lerp(2650, 2610, u)), (lerp(1090, 1625, u)-26, lerp(2650, 2610, u))]; alan(b); cz(b, 6, True)
        for i in range(6): cv2.circle(q.ink, Y(lerp(b[0][0]+26, b[3][0]+26, (i+.5)/6), lerp(b[0][1], b[3][1], (i+.5)/6)), 6, 1., -1, cv2.LINE_AA)
    for i in range(44): x = lerp(1100, 1620, i/43); cz([(x, 2640-(x-1090)*.074), (x+3, 2600-(x-1090)*.074)], 3)
    cz([(1590, 2470), (1700, 2560), (1745, 2640)], 8); cz([(1080, 2520), (900, 2560), (800, 2660)], 8)
    return q
BC = [(735, 45, 0.), (1160, 135, 2.2), (1530, 60, 3.6), (1770, 120, .9)]       # bacak: sayfa x, yarı genişlik, evre
@once
def _kx(): p = katir(); h, w = p.ink.shape; y, x = np.mgrid[0:h, 0:w].astype(f32); return x, y
@once
def _kw():
    p = katir(); x, y = _kx(); px = x/p.k+p.o[0]; py = y/p.k+p.o[1]; d = np.clip((py-2790)/480, 0, 1); d = d*d*(3-2*d)*.4+d*.6; w = [(d*np.exp(-((px-(bx+(60 if bx == 1160 else 0)*d-(20 if bx == 735 else 0)*d))/(g*1.25+40*d))**4)).astype(f32)*f32(p.k) for bx, g, e in BC]; return w, (np.clip((px-1700)/300, 0, 1)*np.clip((2700-py)/300, 0, 1)*p.k).astype(f32)
def katir_yuru(F, X, Y, s, faz, a=1., altin=True, t=0.):
    p = katir(); x, y = _kx(); w, b = _kw(); mx = x.copy(); my = y-b*f32(14*math.sin(faz*2))
    for q, (bx, g, e) in zip(w, BC): mx -= q*f32(math.sin(faz+e)*125); my += q*f32(max(0, math.cos(faz+e))*62)
    q = P(cv2.remap(p.ink, mx, my, cv2.INTER_LINEAR), cv2.remap(p.mask, mx, my, cv2.INTER_LINEAR), p.o, p.k); kucuk = cv2.resize((q.mask > .5).astype(np.uint8), None, fx=.25, fy=.25, interpolation=cv2.INTER_NEAREST); n_, et, st, _ = cv2.connectedComponentsWithStats(kucuk); tut = cv2.resize(cv2.dilate((et == 1+int(np.argmax(st[1:, 4]))).astype(np.uint8), np.ones((3, 3))), (q.mask.shape[1], q.mask.shape[0]), interpolation=cv2.INTER_NEAREST).astype(f32); q.mask *= tut; q.ink = q.ink*tut; hop = 9*math.sin(faz*2)*s; M = MT(q, 1400, 3300, X, Y+hop, s, r=.012*math.sin(faz*2+1))
    if altin:
        for yy_, xx_, e, qq, pr, k in yigin(60, 1335, 2318, 120, 95, 4): v = M@np.array((*q.yer(xx_, yy_-10), 1), f32); koy(F, SIK, v[0], v[1], s*.42, rot=qq, sy=e, par=pr, golge=.3, off=(3, 4))
    bas(F, q, M, golge=.4)
    if altin:
        for yy_, xx_, e, qq, pr, k in yigin(26, 1335, 2312, 105, 60, 8): v = M@np.array((*q.yer(xx_, yy_-34), 1), f32); koy(F, SIK, v[0], v[1], s*.42, rot=qq, sy=e, par=pr, golge=.3, off=(3, 4))
    return F
TEPE = once(lambda: kes(48, [(490, 3160), (700, 3112), (860, 3084), (955, 3070), (1040, 3020), (1130, 2950), (1220, 2870), (1300, 2835), (1400, 2812), (1500, 2826), (1620, 2886), (1760, 2980), (1890, 3118), (1890, 3286), (490, 3286)], 1.6, 3, [[(1300, 3020), (1430, 3020), (1430, 3145), (1300, 3145)]])); TEPE2 = once(lambda: kes(43, [(1500, 3345), (1640, 3225), (1760, 3150), (1950, 3060), (2070, 2985), (2190, 2905), (2340, 2830), (2368, 2830), (2368, 3345)], 1.6, 3))

@once
def BULUT():
    p = blok(35, 740, 600, 2040, 1010, 1.6); h, w = p.ink.shape; y, x = np.mgrid[0:h, 0:w].astype(f32); p.ink *= np.clip(x/260, 0, 1)*np.clip((w-x)/260, 0, 1)*np.clip(y/90, 0, 1)*np.clip((h-y)/150, 0, 1); return p
AGAC = once(lambda: kes(43, [(1040, 720), (1100, 685), (1170, 695), (1225, 730), (1240, 790), (1238, 880), (1200, 925), (1150, 940), (1150, 1075), (1112, 1040), (1108, 935), (1050, 930), (1030, 830)], 2.0, 4))
def kir(F, k, ufuk=760, ton=1., v=0):   # k: yürünen yol (px); v: 0 tepeli, 1 ağaçlı sırt, 2 düz ova
    if v:
        b = BULUT(); bas(F, b, MT(b, 1250, 780, (560 if v == 1 else 1420)-k*.05, 175 if v == 1 else 140, 1.15, sx=-1), a=.42 if v == 1 else .3)
        if v == 1:
            for i in range(-1, 4): p = TEPE2(); X = i*1180-(k*.20) % 2360; bas(F, p, MT(p, 1930, 3345, X, ufuk+290, 1.35, sx=(-1)**i), golge=.15, ton=1.)
            for i in range(-2, 4): p = TEPE(); X = i*1180-(k*.20) % 2360+590; bas(F, p, MT(p, 1190, 3286, X, ufuk+300, .86 if i % 2 else 1.12, sx=-1 if i % 3 == 1 else 1), golge=.15, ton=1.)
        F[ufuk+(288 if v == 1 else 150):] = kagit(k % 480, 0)[ufuk+(288 if v == 1 else 150):]; r = random.Random(11+v); tb = ufuk+(300 if v == 1 else 165); n_ = np.zeros((H, W), f32); v == 2 and cv2.line(n_, (0, ufuk+150), (W, ufuk+150), 1., 6, cv2.LINE_AA)
        cizgi_ = n_
        for i in range(150): z = r.random(); y = tb+(H-tb)*z**1.2; X = (r.random()*2600-k*(.75+.55*z)) % 2600-300; L = r.uniform(40, 190)*(.5+z); cv2.line(cizgi_, (int(X), int(y)), (int(X+L), int(y+r.uniform(-5, 5))), r.uniform(.6, 1), int(2+3*z), cv2.LINE_AA)
        F *= (1-cizgi_)[..., None]; F += MUR*cizgi_[..., None]; q = AGAC()
        for i in range(5 if v == 1 else 4): s = r.uniform(.45, .8) if v == 1 else r.uniform(.35, .62); X = (i*610+r.uniform(-90, 90)-k*(.42 if v == 1 else .30)) % 2700-300; bas(F, q, MT(q, 1132, 1070, X, tb-8, s, sx=(-1)**i), golge=.2)
        return F
    b = BULUT(); bas(F, b, MT(b, 1250, 780, 960-k*.05, 230, 1.5), a=.55)
    for i in range(-1, 4): p = TEPE(); X = i*1250-(k*.16) % 1250; bas(F, p, MT(p, 1190, 3286, X, ufuk+110, .95, sx=(-1)**i), a=1, golge=.12, ton=.97)
    for i in range(-1, 4): p = TEPE(); X = i*1750-(k*.42) % 3500; bas(F, p, MT(p, 1190, 3286, X, ufuk+290, 1.45, sx=(-1)**(i+1)), golge=.18, ton=1.0)
    F[ufuk+288:] = kagit(k % 480, 0)[ufuk+288:]; r = random.Random(3)
    m = np.zeros((H, W), f32)
    for i in range(150): z = r.random(); y = ufuk+300+(H-ufuk-300)*z**1.2; X = (r.random()*2600-k*(.75+.55*z)) % 2600-300; L = r.uniform(40, 190)*(.5+z); cv2.line(m, (int(X), int(y)), (int(X+L), int(y+r.uniform(-5, 5))), r.uniform(.6, 1), int(2+3*z), cv2.LINE_AA)
    F *= (1-m)[..., None]; F += MUR*m[..., None]; return F
def kurye_golge(F, t, X0, Y0, c=1.12, a=.72, hiz=4.3, eg=.40, bs=.82):   # kurye yalnız gölgesiyle görünür: sarık, kaftan, omuz çantası
    m = np.zeros((840, 680), np.uint8); f = t*hiz+.8; E = lambda cx, cy, a_, b_: cv2.ellipse(m, (cx, cy), (a_, b_), 0, 0, 360, 255, -1, cv2.LINE_AA); y_ = hiz > 0
    E(300, 136, 44, 56); E(300, 80, 78, 50); E(284, 58, 58, 44); E(322, 60, 54, 42); E(300, 18, 22, 28); cv2.fillPoly(m, [np.array([(262, 176), (338, 176), (392, 214), (400, 330), (424, 520), (470, 700), (136, 700), (180, 520), (200, 330), (212, 214)])], 255, cv2.LINE_AA)
    cv2.fillPoly(m, [np.array([(150, 372), (236, 352), (246, 476), (160, 492)])], 255, cv2.LINE_AA); cv2.line(m, (360, 200), (200, 366), 255, 12, cv2.LINE_AA)
    for q in (0, math.pi): x2 = 300+104*math.sin(f+q)*y_+(0 if y_ else (44 if q else -44)); k = (int((300+x2)/2+18*y_), 660); cv2.line(m, (300, 520), k, 255, 56, cv2.LINE_AA); cv2.line(m, k, (int(x2), 800-int(32*max(0, math.cos(f+q))*y_)), 255, 42, cv2.LINE_AA); cv2.ellipse(m, (int(x2)+16, 808-int(32*max(0, math.cos(f+q))*y_)), (40, 16), 0, 0, 360, 255, -1, cv2.LINE_AA)
    w = 30*math.sin(f)*y_; cv2.line(m, (384, 236), (int(424+w), 430), 255, 38, cv2.LINE_AA); cv2.line(m, (216, 236), (int(182-w), 420), 255, 38, cv2.LINE_AA); c /= 2
    M = np.array(((c, -eg*c, X0-300*c+eg*c*812), (0, bs*c, Y0-bs*c*812)), f32); g = cv2.GaussianBlur(cv2.warpAffine(m, M, (W, H), flags=cv2.INTER_LINEAR if c > .5 else cv2.INTER_AREA).astype(f32)/255, (0, 0), 1.5*max(1, c)); F *= (1-a*g)[..., None]; return F
ATLI = once(lambda: kes(48, [(770, 2132), (830, 2112), (880, 2140), (888, 2230), (912, 2260), (932, 2300), (938, 2345), (985, 2355), (1022, 2328), (1058, 2270), (1056, 2195), (1085, 2182), (1110, 2198), (1180, 2188), (1250, 2186), (1282, 2222), (1277, 2257), (1218, 2268), (1228, 2310), (1192, 2372), (1132, 2412), (1127, 2482), (1180, 2478), (1250, 2486), (1342, 2512), (1360, 2552), (1300, 2556), (1200, 2528), (1130, 2550), (1130, 2570), (1180, 2588), (1300, 2588), (1352, 2616), (1390, 2652), (1330, 2664), (1290, 2630), (1180, 2614), (1092, 2684), (1030, 2664), (1002, 2702), (952, 2716), (947, 2745), (932, 2772), (820, 2778), (790, 2756), (650, 2750), (560, 2800), (470, 2856), (430, 2895), (386, 3000), (412, 3095), (414, 3124), (360, 3116), (328, 3090), (322, 3050), (348, 2985), (343, 2905), (358, 2868), (312, 2862), (298, 2960), (322, 3048), (285, 3042), (256, 3016), (256, 2985), (243, 2978), (243, 2945), (272, 2900), (293, 2830), (308, 2800), (393, 2778), (408, 2692), (350, 2700), (338, 2740), (290, 2762), (276, 2788), (262, 2722), (212, 2740), (193, 2622), (238, 2598), (300, 2618), (370, 2662), (428, 2590), (468, 2530), (530, 2503), (565, 2496), (585, 2506), (700, 2508), (728, 2482), (722, 2460), (756, 2440), (700, 2402), (652, 2320), (658, 2268), (700, 2262), (732, 2232), (766, 2240)], 2.0, 5))
KULE = once(lambda: kes(57, [(690, 560), (1130, 560), (1130, 720), (1085, 720), (1085, 1640), (690, 1640)], 1.6, 4)); CADIR = once(lambda: blok(23, 700, 800, 1500, 1500, 2.2))
CEM65 = once(lambda: blok(65, 1560, 1380, 2420, 2000, 2.6)); CEM57 = once(lambda: blok(57, 1560, 1500, 2420, 2700, 2.2)); B83 = once(lambda: blok(83, 1480, 900, 2330, 1900, 2.4)); DUVAR = once(lambda: blok(80, 760, 430, 1470, 840, 3.0))
HATUN = once(lambda: kes(109, [(1062, 2312), (1100, 2330), (1130, 2350), (1140, 2400), (1160, 2460), (1178, 2520), (1200, 2590), (1190, 2600), (960, 2600), (962, 2520), (975, 2440), (990, 2380), (1000, 2342)], 5.0, 3))
DENIZ = once(lambda: blok(9, 1500, 1560, 2050, 2050, 2.0))
# ══ planlar ══
PL = []
def plan(a, b):
    def d(f): PL.append((a, b, f)); return f
    return d
t2, t3, t4, t5, t6, t7, t8, t9, t10, SON = CE('A01')+.42, C('A05')-.42, C('A08')-.25, C('B01')-.45, C('B03')-.3, C('B05')-.18, C('B06')-.3, C('B08')-.25, C('B09')-.3, C('B11')-.28
PAR = [(-60, -9, -8), (240, .3, 1.5), (550, 2.5, 3.75), (1220, 3.7, 5.0), (1420, 1.2, 2.5), (1720, -9, -8)]
@plan(0, t2)
def p1(t):
    F = zemin(t, 40+t*3); s = kf(t, [(0, 2.36), (t2, 2.82, lambda u: u)]); bx, by = kf(t, [(0, (-1., .2)), (.9, (-1., .2)), (1.15, (.9, .1)), (2.4, (.9, .1)), (2.65, (-.9, 0.)), (3.6, (-.9, 0.)), (3.85, (1., .1)), (4.9, (1., .1)), (5.15, (.15, -.1))]); kap = max(0, 1-abs(t-2.5)/.09, 1-abs(t-5.05)/.09)
    p = cem_goz(bx, by, kap*.8); bas(F, p, MT(p, 1262, 1262, 965, 520, s, r=.004*math.sin(t*1.1))); F = kaynat(F, t); isik(F, 965, 560, .62, .82)
    for i, (X, a, b) in enumerate(PAR): h = H*io(sg(t, a, b)); sutun(F, i, X, h if a > 0 else H, sal=2.5*math.sin((t-b)*40)*math.exp(-(t-b)*9) if t > b > 0 else 0); a > 0 and dusen(F, i, X, t, a, b)
    kunye(F, t, .35, 2.75, 'Cem Sultan'); return F
@plan(t2, t3)
def p2(t):
    F = zemin(t, 90); a3, a4 = C('A03'), A('A04@para')
    s = kf(t, [(t2, 4.5), (C('A03')-.3, 3.1), (t3, 2.75, lambda u: u)]); X, Y = kf(t, [(t2, (1475., 1560.)), (C('A03')-.3, (1500., 1610.)), (t3, (1500., 1640.))]); p = BAY(t); bas(F, p, MT(p, X, Y, 960, 540, s), acil=sg(t, t2-.22, t2+.25)); F = kaynat(F, t); isik(F, 940, 430, .66, .8)
    u = ou(sg(t, A('A03@öldürme')-.25, A('A03@öldürme')+.3)); v = io3(sg(t, a4+.15, a4+.75))
    if u > 0 and v < 1: q = K45(); sal = .012*math.sin(t*2.1); bas(F, q, MT(q, 930, 1090, lerp(2300, 1660, u)+v*700, lerp(1500, 1010, u)+v*500, 2.35, r=lerp(1.5, .86, u)+sal+v*.7, sx=-1), golge=.6, off=(18, 26), ton=1.1)
    dok(F, t, a4-.15, a4+1.25, yigin(230, 960, 1130, 330, 300, 3), .44)
    kunye(F, t, A('A02@ikinci'), a3+.1, 'Sultan II. Bayezid · tahta baskı, 1496'); return F
@plan(t3, t4)
def p3(t):
    if C('A07')-.12 <= t < A('A07@iki')-.1:
        F = zemin(t, 0); k = (t-t3)*165; kir(F, k*1.6, 760); u = t-C('A07'); katir_yuru(F, 905+u*22, 1690, 1.34, t*4.3); F = kaynat(F, t); return isik(F, 900, 470, .66, .72)
    F = zemin(t, 0); k = (t-t3)*165; kir(F, k, 660); katir_yuru(F, 1500+(t-t3)*8, 925, .50, t*4.3+1.3); F = kaynat(F, t); F2 = F
    kurye_golge(F, t, 110+(t-t3)*14, 1075, 1.75, eg=.14)
    katir_yuru(F, 900+(t-t3)*14, 985, .66, t*4.3); isik(F, 1000, 560, .8, .5); return F
@once
def zarf():
    w, h = 1080, 720; m = np.zeros((h, w), f32); i = np.zeros_like(m); r = random.Random(6); q = np.array([(44, 150), (1030, 132), (1040, 582), (52, 604)]); cv2.fillPoly(m, [q], 1., cv2.LINE_AA); cv2.polylines(i, [q], True, 1., 9, cv2.LINE_AA)
    L = lambda a, b, k=4: cv2.line(i, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), 1., k, cv2.LINE_AA)
    for v, k in ((.31, 6), (.35, 3), (.70, 6), (.735, 3)): L((46+6*v, lerp(150, 604, v)), (1031+8*v, lerp(132, 582, v)), k)        # yatay kat izleri
    for v, up in ((.31, 1), (.70, 1), (1., 1)):
        for n in range(88): u = (n+.4*r.random())/88; x = lerp(50, 1034, u); y = lerp(lerp(150, 604, v), lerp(132, 582, v), u); L((x, y-4), (x+4, y-4-r.uniform(16, 44)*(1 if v < 1 else .8)), 3)
    L((880, 136), (888, 585), 6); [L((880+8*u, lerp(136, 585, u)), (880+8*u-r.uniform(14, 40), lerp(136, 585, u)+3), 3) for u in (np.arange(34)+.5)/34]    # yan kapak
    for x in (512, 546): L((x, 138), (x+6, 594), 5)                                                                             # ip
    for n in range(40): y = 142+n*11.2; L((513+n*.12, y+7), (546+n*.12, y), 3)
    return P(i*cv2.dilate(m, np.ones((5, 5))), m, (0, 0), 1.)
@once
def deri():
    m = np.zeros((900, 2100), f32); q = np.array([(0, 0), (2100, 0), (2100, 560), (1900, 720), (1500, 830), (1050, 870), (600, 830), (200, 720), (0, 560)]); cv2.fillPoly(m, [q], 1., cv2.LINE_AA); i = np.zeros_like(m); r = random.Random(9); ic = q.astype(f32).copy(); ic[:, 1] -= 46; cv2.polylines(i, [q], True, 1., 12, cv2.LINE_AA)
    for a, b in zip(ic[2:], ic[3:]):
        n = int(np.hypot(*(b-a))/46)
        for j in range(n): u, v = a+(b-a)*(j+.15)/n, a+(b-a)*(j+.7)/n; cv2.line(i, tuple(u.astype(int)), tuple(v.astype(int)), 1., 6, cv2.LINE_AA)
    for n in range(520): x, y = r.uniform(0, 2100), r.uniform(0, 800); L = r.uniform(30, 130); cv2.line(i, (int(x), int(y)), (int(x+L), int(y+L*.12*math.sin(x/300))), 1., 3, cv2.LINE_AA)
    return P(i*m, m, (0, 0), 1.)
@plan(t4, t5)
def p4(t):
    F = zemin(t, 0, 60, .62); F *= np.array((.62, .74, .92), f32); d = deri(); ya = C('A10')-.14; z = kf(t, [(t4, 1.), (ya, 1.16, lambda u: u)]) if t < ya else (kf(t, [(ya, 2.15), (t5-.7, 2.45, lambda u: u), (t5, 2.45)]) if t < t5-.72 else 1.3); bas(F, d, np.array(((1.25*z, 0, 960-1312*z), (0, 1.25*z, 540-480*z)), f32), golge=0, a=.0); m = cv2.warpAffine(d.ink, np.array(((1.25*z, 0, 960-1312*z), (0, 1.45*z, 540-600*z)), f32), (W, H)); F *= (1-.8*m)[..., None]
    for y, x, e, q, p, k in yigin(150, 1780, 1010, 200, 330, 12): koy(F, SIK, 960+(x-960)*z, 540+(y-540)*z, .46*z, rot=q, sy=e, par=p, golge=.4, off=(4, 6))
    u = ou(sg(t, C('A08')+.05, C('A08')+.75)); r = lerp(-.5, -.045, u)+.004*math.sin(t*.9); e = zarf(); s = .98*z; X, Y = (900 if t < ya or t >= t5-.72 else 945), lerp(-600, 545, u); c, n = math.cos(r)*s, math.sin(r)*s; M = np.array(((c, -n, X-c*540+n*360), (n, c, Y-n*540-c*360)), f32); bas(F, e, M, golge=.6, off=(22, 30), ton=1.16); F = kaynat(F, t, 5)
    v = sg(t, A('A08@mühürlü')-.12, A('A08@mühürlü')+.1)
    if v > 0: koy(F, MUH, X+5*s, Y+12*s, lerp(1.25, .56, in2(v))*z, rot=r+.25, a=min(1, v*3), golge=.65, off=(12, 16))
    isik(F, 900, 540, .56, .85); w = sg(t, t5-.62, t5-.12)   # kapak iner
    if w > 0: y = lerp(-1150, -40, io3(w)); G = np.array(((1, 0, -90), (0, 1.32, y)), f32); mm = warp(d.mask, G); ii = warp(d.ink, G); g = cv2.GaussianBlur(np.roll(mm, 34, 0), (0, 0), 16); F *= (1-.6*g)[..., None]; F *= (1-mm)[..., None]; F += KG[:H, :W]*np.array((.20, .30, .44), f32)*mm[..., None]*(1-.75*ii[..., None])
    return F
@plan(t5, t6)
def p5(t):
    F = zemin(t, 200); p = CEM65(); s = kf(t, [(t5, 2.62), (t6, 2.95, lambda u: u)]); bas(F, p, MT(p, 2030, 1690, 960, 500, s), acil=sg(t, t5-.15, t5+.35)); F = kaynat(F, t); isik(F, 960, 460, .7, .7); a = C('B02')-.05; r = random.Random(4)
    for i in range(18):
        T = a+1.25*i/17; u = (t-T)/.22; x = 121+i*98.8; y0 = 965+r.uniform(-7, 7); q = r.uniform(0, 6)
        if u > 0: v = sg(t, t6-.42+i*.012, t6-.12+i*.012); y = lerp(-90, y0, u*u) if u < 1 else y0-16*abs(math.sin((t-T-.22)*16))*math.exp(-(t-T-.22)*9); koy(F, AKCE, x, y+v*v*260, .20, rot=q+(1-min(1, u))*4, sx=1 if u >= 1 else .25+.75*abs(math.cos(u*6)), golge=.65, off=(9, 12))
    return yazi(F, 'CEM', 230, 150, 130, 'bebas', sg(t, t5+.25, t5+.45), serit=True)
KAFA = once(lambda: kes(119, [(1100+x/1.5217, 1800+y/1.5217) for x, y in [(115, 300), (105, 200), (130, 130), (190, 83), (270, 76), (340, 108), (450, 182), (522, 172), (532, 245), (547, 290), (542, 340), (572, 390), (577, 415), (547, 440), (592, 500), (597, 532), (540, 542), (470, 502), (430, 442), (390, 482), (280, 492), (160, 520), (130, 440)]], 3.0, 4))
def cem_kafa(F, M, s, yon=1, r=0.): k = KAFA(); p = ATLI(); v = M@np.array((*p.yer(828, 2236), 1), f32); return bas(F, k, MT(k, 1265, 2118, v[0], v[1]+14*s, s*.57, r=r, sx=yon), golge=.4, off=(6, 8), ton=1.16)
def dortnal(F, X, Y, s, t, yon=1, dur=0., cem=False):
    f = t*13*(1-dur); q = ATLI(); r = (.07*math.sin(f+.6)*(1-dur)-.10*dur)*1; M = MT(q, 900, 2700, X, Y-abs(math.sin(f))*46*s*(1-dur), s, r=r, sx=yon); bas(F, q, M, golge=.6, off=(14, 20), ton=1.16); return cem_kafa(F, M, s, yon, r) if cem else F
@plan(t6, t7)
def p6(t):
    tk = C('B04')-.25
    if t < tk:
        F = zemin(t, 60); p = CADIR(); s = kf(t, [(t6, 2.75), (A('B03@iki')-.1, 2.45), (tk, 2.3)]); bas(F, p, MT(p, 1080, 1140, 960, 470, s), acil=sg(t, t6-.2, t6+.25), a=1-.62*sg(t, A('B03@iki')-.35, A('B03@iki')+.1)); k = sg(t, A('B03@öldüğünde'), A('B03@öldüğünde')+.7); F = kaynat(F, t); isik(F, 960, 420, .7, .55+.35*k)
        v = sg(t, A('B03@iki')-.05, tk+.35); g = io(min(1, v*1.0))
        if v > 0: dortnal(F, 960+g*1080, 990, lerp(.8, 1.12, min(1, v*1.6)), t, 1); dortnal(F, 960-g*1080, 990, lerp(.8, 1.12, min(1, v*1.6)), t+.11, -1)
        yazi(F, 'AMASYA', 250, 150, 112, 'bebas', sg(t, A('B03@birer')-.1, A('B03@birer')+.1), serit=True); yazi(F, 'KONYA', 1690, 150, 112, 'bebas', sg(t, A('B03@birer')+.15, A('B03@birer')+.35), serit=True); return F
    F = zemin(t, 0); ty = A('B04@yakaladılar'); d = sg(t, ty, ty+.16); k = 900*(min(t, ty)-tk)+900*.10*d; kir(F, 400+k, 700); K = KULE(); X = lerp(2500, 1560, io3(sg(t, ty-.42, ty+.02))); bas(F, K, MT(K, 900, 1640, X, 1120+10*math.sin((t-ty)*50)*math.exp(-(t-ty)*8)*(t > ty), 1.02), golge=.5, off=(-16, 20)); dortnal(F, 780+40*math.sin(t*3)-60*ob(d)*(t > ty), 1010, 1.05, t, 1, d); F = kaynat(F, t)
    w = in2(sg(t, ty-.10, ty+.05))
    if w > 0:
        from de import balta
        b = balta(); [bas(F, b, MT(b, 80, 760, 1190, 640, .95, r=yn*lerp(1.5, .62, w)), golge=.55, off=(14, 18), ton=1.12) for yn in (-1, 1)]
    u = sg(t, ty+.05, t7+.1)   # elinden uçan mektup
    if u > 0: e = zarf(); s = .26; r = u*5; X, Y = 800+u*760, 560-470*math.sin(u*2.7)+u*330; c, n = math.cos(r)*s, math.sin(r)*s; bas(F, e, np.array(((c, -n, X-c*540+n*360), (n, c, Y-n*540-c*360)), f32), golge=.4, ton=1.15)
    return isik(F, 900, 560, .75, .6)
@once
def _yk(): g = np.random.default_rng(8); y = np.arange(H); q = sum(np.interp(y, np.cumsum(np.concatenate([[0], g.uniform(.4, 1.7, 700)*ad])), g.normal(0, am, 701)) for ad, am in ((70, 13), (19, 4.5), (5, 2.2))); return q.astype(f32)[:, None]
def yirtik(t, x, e=0.):   # sol yarının maskesi; kenar yırtık kâğıt
    return np.clip((x+_yk()+(np.arange(H, dtype=f32)[:, None]-540)*.06-xx)/1.6+.5, 0, 1)
def ikili(F, S1, S2, x, bos=0):   # iki sahne, arada beyaz yırtık kenar
    m = yirtik(0, x-bos/2); k = cv2.GaussianBlur(yirtik(0, x-bos/2+13), (0, 0), 1); F[:] = S2; g = cv2.GaussianBlur(yirtik(0, x-bos/2+34), (0, 0), 14); F *= (1-.55*g)[..., None]; F *= (1-k)[..., None]; F += KG[:H, :W]*1.13*k[..., None]; F *= (1-m)[..., None]; F += S1*m[..., None]; return F
@plan(t7, t8)
def p7(t):
    tc = A('B05@cem')-.12; p, q = BAY(t), CEM57(); S1 = zemin(t, 90); bas(S1, p, MT(p, 1495, kf(t, [(t7, 1475.), (tc-.1, 1490.), (tc+.55, 1590., io3)]), kf(t, [(t7, 960.), (tc-.1, 960.), (tc+.55, 500., io3)]), 500, kf(t, [(t7, 2.12), (tc-.1, 2.2, lambda u: u), (tc+.55, 3.0, io3), (t8, 3.2, lambda u: u)])), acil=sg(t, t7-.2, t7+.22)); S1 = kaynat(S1, t); isik(S1, kf(t, [(tc-.1, 960.), (tc+.55, 500., io3)]), 430, .55, .8); x = kf(t, [(tc, 2100.), (tc+.5, 985., io3)]) if t > tc else 2100.
    if t <= tc: return S1
    S2 = zemin(t, 330); bas(S2, q, MT(q, 1960, 1960, 1440, 560, kf(t, [(tc, 1.75), (t8, 1.95, lambda u: u)]))); S2 = kaynat(S2, t+.2); isik(S2, 1440, 500, .5, .7); F = zemin(t); ikili(F, S1, S2, x); th = A('B05@bastırdı')+.05; u = (t-(th-.42))/.42
    if u > 0:
        y = lerp(-260, 770, u*u) if u < 1 else 770-90*abs(math.sin((t-th)*8.5))*math.exp(-(t-th)*4.5); don = math.cos((t-th)*13*math.exp(-max(0, t-th)*1.4)) if u > 1 else math.cos(u*11); koy(F, AKCE, 985, y, .58, sx=max(.06, abs(don)), par=.85+.35*abs(don), golge=.6, off=(16, 22))
    yazi(F, 'BAYEZİD', 260, 820, 92, 'bebas', sg(t, tc+.45, tc+.65), serit=True); yazi(F, 'CEM', 1740, 820, 92, 'bebas', sg(t, tc+.6, tc+.8), serit=True); return F
@plan(t8, t9)
def p8(t):
    F = zemin(t, 150); d = DUVAR(); bas(F, d, MT(d, 1110, 635, 985-(t-t8)*9, 540, 2.95), a=.5); u = ou(sg(t, t8-.05, t8+1.0)); h = HATUN(); s = kf(t, [(t8, 4.0), (A('B07@yaşlı')-.2, 4.3), (t9, 5.0, lambda u: u)]); isik(F, 960, 480, .62, .75); bas(F, h, MT(h, 1062, 2600, lerp(-300, 1190, u), 1120+10*abs(math.sin(t*3.2))*(1-u), s, r=.02*(1-u)), golge=.55, off=(20, 18)); F = kaynat(F, t); kunye(F, t, A('B07@halası')-.1, t9-.05, 'Selçuk Hatun · Fatih’in halası'); return isik(F, 960, 500, .9, .5)
@once
def harita():
    F = KG[60:60+H, 40:40+W].copy(); r = np.random.default_rng(12); Y = np.arange(-40, H+41, 24); ort = 930+80*np.sin(Y/170.)+cv2.GaussianBlur(r.normal(0, 26, (len(Y), 1)).astype(f32), (1, 5), 1.2)[:, 0]*1.6; gen = 300+60*np.sin(Y/130.+1); a = np.stack([ort-gen/2+r.normal(0, 7, len(Y)), Y], 1); b = np.stack([ort+gen/2+r.normal(0, 7, len(Y)), Y], 1); m = np.zeros((H, W), f32); cv2.fillPoly(m, [np.concatenate([a, b[::-1]]).astype(np.int32)], 1., cv2.LINE_AA); i = np.zeros((H, W), f32)
    for y in range(-10, H+20, 17):   # su: oymanın dalga çizgileri
        x = 680
        while x < 1200:
            l = r.uniform(60, 210); X = np.arange(x, x+l, 6); cv2.polylines(i, [np.stack([X, y+5*np.sin(X/23.+y*.7)+3*np.sin(X/61.+y)], 1).astype(np.int32)], False, 1., int(r.integers(3, 5)), cv2.LINE_AA); x += l+r.uniform(10, 34)
    i *= m
    for z, yon in ((a, -1), (b, 1)):
        cv2.polylines(i, [z.astype(np.int32)], False, 1., 9, cv2.LINE_AA)
        for y in np.arange(0, H, 11.): x = np.interp(y, Y, z[:, 0]); cv2.line(i, (int(x), int(y)), (int(x+yon*r.uniform(26, 74)), int(y+r.uniform(-5, 5))), 1., 3, cv2.LINE_AA)
    F *= (1-i)[..., None]; F += MUR*i[..., None]
    for X, Y_, s, yn in ((330, 250, .40, 1), (420, 1010, .42, -1), (130, 900, .38, 1), (1500, 260, .44, -1), (1720, 1000, .50, 1), (1380, 1020, .38, -1)): p = TEPE(); F *= (1-warp(p.ink, MT(p, 1190, 3286, X, Y_, s, sx=yn)))[..., None]; F += MUR*warp(p.ink, MT(p, 1190, 3286, X, Y_, s, sx=yn))[..., None]
    return F
@plan(t9, t10)
def p9(t):
    H0 = harita().copy(); yazi(H0, 'RUMELİ', 420, 580, 210, 'bebas', sg(t, A('B08@rumeli')-.12, A('B08@rumeli')+.12)); yazi(H0, 'ANADOLU', 1440, 620, 210, 'bebas', sg(t, A('B08@anadolu')-.12, A('B08@anadolu')+.12)); H0 = kaynat(H0, t)
    ty = A('B08@senin')-.05; u = io3(sg(t, ty, ty+.7)); g = 92*u+(t-ty)*7*(t > ty); F = zemin(t, 0, 0, .10); m = yirtik(0, 900); k = cv2.GaussianBlur(yirtik(0, 914), (0, 0), 1); z = kf(t, [(t9, 1.0), (t10, 1.05, lambda v: v)])
    if g < 1: F[:] = H0
    else:
        for sol in (1, 0):
            M = np.array(((z, 0, (-g if sol else g)+960*(1-z)), (0, z, 540*(1-z)+(6 if sol else -8)*u)), f32); mm = m if sol else 1-m; kk = (k if sol else 1-yirtik(0, 886)); L = (H0*mm[..., None]+KG[:H, :W]*1.13*np.clip(kk-mm, 0, 1)[..., None]); a = cv2.warpAffine(kk, M, (W, H)); L = cv2.warpAffine(L, M, (W, H)); gg = cv2.GaussianBlur(np.roll(a, (16, 12 if sol else -4), (0, 1)), (0, 0), 14); F *= (1-.5*gg)[..., None]; F *= (1-a)[..., None]; F += L
    return isik(F, 960, 520, .85, .55)
@plan(t10, SON)
def p10(t):
    tb = C('B10')-.3; tk = A('B10@akrabalık')-.12; ty = A('B10@olmaz')+.02
    if tb <= t < tk: p = BAY(t); F = zemin(t, 90); bas(F, p, MT(p, 1478, 1575, 960, 560, kf(t, [(tb, 5.0), (tk, 5.7, lambda u: u)]))); F = kaynat(F, t); return isik(F, 960, 520, .55, .9)
    F = zemin(t, 90); p = B83(); z = kf(t, [(t10, 1.0), (SON, 1.10, lambda u: u)]); bas(F, p, MT(p, 1930, 1290, 960+(1380-960)*z, 540-30*z, 2.35*z), acil=sg(t, t10-.2, t10+.22)); h = HATUN(); u = ou(sg(t, t10-.1, t10+.7)); g = io(sg(t, ty+.15, ty+1.5)); bas(F, h, MT(h, 1062, 2600, 960-(960-285)*z-lerp(500, 0, u)-g*30, 1110, 3.0*z), golge=.5, off=(18, 16)); F = kaynat(F, t); isik(F, 1000, 470, .8, .7); u = sg(t, ty-.02, ty+.22)
    if u > 0: v = max(0, t-ty-.22); s = SUT[1]; Y = lerp(-H, 0, in2(u))-26*abs(math.sin(v*15))*math.exp(-v*8); koy(F, s, 900, H/2+Y, 1.03, golge=.7, off=(26, 12))
    return F
def kare(t):
    for a, b, f in PL:
        if a <= t < b: break
    return cv2.convertScaleAbs(np.clip(f(t), 0, 1), alpha=255)
if __name__ == '__main__':
    if sys.argv[1] == 'KARE':
        os.makedirs(sys.argv[2], exist_ok=True)
        for t in map(float, sys.argv[3].split(',')): cv2.imwrite(f'{sys.argv[2]}/{int(round(t*100)):05d}.jpg', kare(t), [1, 90])
    elif sys.argv[1] == 'VIDEO':
        t0, t1 = float(sys.argv[3]), float(sys.argv[4]); f = int(sys.argv[5]) if len(sys.argv) > 5 else 30; o = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(f), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', sys.argv[2]], stdin=subprocess.PIPE)
        for i in range(round(t0*f), round(t1*f)): o.stdin.write(kare(i/f).tobytes())
        o.stdin.close(); o.wait()
    elif sys.argv[1] == 'PLAN': print([(round(a, 2), round(b, 2), f.__name__) for a, b, f in PL])
