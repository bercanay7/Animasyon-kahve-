"""Gerçek levhadaki at: kesikler. python at_yap.py maske|temiz|kes  (sırayla; ara dosyalar VERI/at_is)
temiz at tuvali: dünya (X0,Y0)-(X1,Y1), 4x. Mızrak, kapıdaki el ve şapkanın kapattığı yer beyaz mine ve taramayla tamamlanır."""
import sys, os, json, cv2, numpy as np, math
from motor import levha, KLASOR, VERI
from at_firca import firca, gurultu, egri
f32 = np.float32; IS = f'{VERI}/at_is'; X0, Y0, X1, Y1 = 1330, 2100, 2420, 3960; K4 = 4
DIS = [(1577,2131),(1569,2145),(1565,2165),(1565,2185),(1566,2210),(1571,2235),(1581,2255),(1592,2267),(1597,2284),(1585,2300),(1570,2320),(1553,2340),(1538,2362),(1527,2385),(1517,2410),(1507,2440),(1498,2480),(1494,2500),(1488,2560),(1476,2625),(1470,2645),(1448,2670),(1422,2700),(1398,2735),(1378,2775),(1364,2820),(1356,2870),(1357,2930),(1363,2980),(1373,3030),(1389,3075),(1409,3115),(1434,3155),(1459,3195),(1486,3228),(1494,3245),
 (1496,3290),(1500,3330),(1511,3380),(1520,3420),(1524,3460),(1522,3500),(1525,3540),(1540,3570),(1544,3620),(1542,3680),(1540,3730),(1532,3770),(1518,3800),(1494,3830),(1478,3870),(1470,3892),(1486,3908),(1540,3908),(1592,3896),(1616,3876),(1626,3846),(1628,3820),(1634,3836),(1636,3872),(1650,3895),(1690,3921),(1742,3934),(1774,3922),(1772,3880),(1756,3850),(1736,3820),(1718,3790),(1717,3740),(1714,3680),(1718,3620),(1718,3560),(1722,3500),(1728,3440),(1736,3380),(1746,3320),(1755,3275),(1764,3256),
 (1782,3256),(1832,3246),(1880,3236),(1902,3232),(1904,3245),(1905,3272),(1914,3312),(1929,3342),(1949,3382),(1960,3412),(1964,3460),(1964,3510),(1960,3560),(1954,3600),(1938,3640),(1923,3680),(1893,3718),(1878,3768),(1873,3802),(1890,3825),(1922,3815),(1962,3797),(1996,3776),(2004,3748),(2003,3724),(2016,3716),(2030,3700),(2046,3714),(2048,3744),(2060,3776),(2098,3807),(2142,3829),(2157,3804),(2152,3760),(2136,3730),(2124,3700),(2118,3650),(2114,3600),(2115,3550),(2117,3500),(2115,3455),(2124,3426),
 (2128,3412),(2124,3398),(2115,3384),(2116,3350),(2127,3300),(2137,3260),(2145,3232),(2156,3205),(2178,3166),(2204,3140),(2230,3121),(2242,3106),(2251,3078),(2258,3040),(2268,3002),(2284,2966),(2306,2931),(2334,2890),(2355,2845),(2368,2800),(2376,2760),(2373,2732),(2363,2704),(2353,2677),(2343,2656),(2332,2636),(2320,2619),(2308,2602),(2295,2586),(2262,2564),(2222,2544),(2170,2524),(2120,2513),(2070,2513),(2018,2523),(1972,2549),(1936,2580),(1908,2600),(1872,2614),(1858,2616),
 (1848,2606),(1833,2590),(1822,2578),(1814,2570),(1812,2563),(1820,2552),(1828,2530),(1829,2510),(1824,2499),(1817,2490),(1817,2450),(1821,2420),(1825,2402),(1836,2388),(1842,2370),(1836,2354),(1834,2330),(1836,2306),(1839,2292),(1853,2283),(1862,2264),(1875,2236),(1887,2206),(1891,2187),(1884,2179),(1868,2183),(1849,2195),(1829,2208),(1812,2220),(1803,2228),(1797,2218),(1776,2203),(1750,2197),(1720,2198),(1694,2203),(1679,2211),(1670,2218),(1662,2208),(1650,2191),(1632,2175),(1614,2160),(1600,2144),(1589,2133)]
# zeminin göründüğü iç boşluklar (tohum noktaları)
BOSLUK = [(1617,3760),(2050,3560),(2046,3640),(1830,3400)]
TAM = [[(2292,2950),(2262,2985),(2236,3008),(2218,3032),(2216,3062),(2232,3096),(2236,3112),(2246,3104),(2254,3078),(2260,3040),(2270,3002),(2286,2966),(2308,2931)],      # şapkanın kapattığı sağrı
       [(2084,3164),(2120,3160),(2172,3160),(2184,3170),(2160,3204),(2146,3236),(2110,3228),(2084,3205)]]      # elin kapattığı bacak
def tuval(ad='levha', k=4): L = levha(ad); q = [c for c in L.d if c[0] == k][0]; _, ox, oy, A, _e = q; return np.ascontiguousarray(A[(Y0-oy)*k:(Y1-oy)*k, (X0-ox)*k:(X1-ox)*k])
def pol(P, k, s): m = np.zeros(s, np.uint8); cv2.fillPoly(m, [np.round((np.array(P, f32)-(X0, Y0))*k*8).astype(np.int32)], 255, cv2.LINE_8, 3); return m
def maske():
    im = tuval(k=2); s = im.shape[:2]; L = cv2.GaussianBlur(im.astype(f32) @ np.array([.114, .587, .299], f32), (0, 0), .8); P = pol(DIS, 2, s); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); koyu = ((L < 92) | ((hsv[..., 1] > 95) & (L < 185))).astype(np.uint8)
    for q in TAM: koyu[pol(q, 2, s) > 0] = 0
    spear = pol([(2130,2880),(2160,2790),(2235,2735),(2350,2610),(2362,2640),(2270,2740),(2245,2800),(2200,2850)], 2, s); koyu[spear > 0] = 0
    dis = cv2.morphologyEx(koyu, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))      # ince çizgiler zemine bağlanmasın
    dis = np.maximum(dis, (P == 0).astype(np.uint8)); _, lab = cv2.connectedComponents(dis); T = {int(lab[0, 0])}
    for x, y in BOSLUK:
        v = lab[(y-Y0)*2-6:(y-Y0)*2+7, (x-X0)*2-6:(x-X0)*2+7]; T |= {int(a) for a in np.unique(v[v > 0])}
    z = np.isin(lab, list(T)).astype(np.uint8); z = cv2.dilate(z, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))*np.maximum(koyu, (P == 0)); m = ((P > 0) & (z == 0)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))); N, lab, st, _ = cv2.connectedComponentsWithStats(m); m = (lab == 1+int(np.argmax(st[1:, 4]))).astype(np.uint8)
    f = 1-m; N, lab, st, _ = cv2.connectedComponentsWithStats(f)      # küçük delikleri kapat
    for i in range(1, N):
        if st[i, 4] < 900: m[lab == i] = 1
    m = (cv2.GaussianBlur(m.astype(f32), (0, 0), 2.2) > .52).astype(np.uint8); cv2.imwrite(f'{IS}/at_maske.png', m*255); g = im.copy(); c, _ = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); cv2.drawContours(g, c, -1, (0, 0, 255), 2); cv2.imwrite(f'{IS}/maske_bak.jpg', cv2.resize(g, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), [1, 90]); print('maske', m.shape, m.mean())
MIZRAK = [(2131,2884),(2127,2870),(2133,2850),(2142,2824),(2152,2798),(2165,2777),(2178,2766),(2200,2754),(2224,2742),(2236,2733),(2236,2720),(2245,2714),(2247,2711),(2254,2708),(2261,2710),(2266,2702),(2278,2688),(2294,2672),(2308,2656),(2320,2644),(2330,2632),(2342,2622),(2352,2630),(2342,2648),(2330,2662),(2318,2678),(2304,2692),(2290,2707),(2278,2721),(2274,2724),(2275,2735),(2266,2738),(2266,2744),(2258,2750),(2251,2751),(2246,2768),(2240,2788),(2231,2808),(2218,2826),(2206,2836),(2190,2842),(2170,2852),(2154,2864),(2142,2878)]
LEKE = [(1668,2318,5),(1769,2445,6),(1639,2497,4),(1660,2401,5),(1654,2333,4),(2292,2780.5,6)]      # yüzdeki renkli tozlar (x,y,yarıçap)
def renk_temizle(im, m, tut=None):
    """atın mine beyazı: büyütmenin mor/yeşil saçakları gider; açık-koyu aynı kalır. im uint8 -> float"""
    f = im.astype(f32)/255; L = f @ np.array([.114, .587, .299], f32); T = np.stack([np.interp(L, [0, .15, .45, .75, .9, 1], c) for c in ([.012, .014, .014, .012, .010, .010], [-.010, -.012, -.010, -.008, -.006, -.004], [.006, .010, .008, .006, .004, .002])], -1).astype(f32); ch = f-L[..., None]; k = cv2.GaussianBlur((m > 0).astype(f32), (0, 0), 24)+1e-4; w = (m > 0)[..., None].astype(f32)*np.clip((L-.45)*4, 0, 1)[..., None]; den = cv2.GaussianBlur(w, (0, 0), 24); den = den[..., None] if den.ndim == 2 else den; lf = cv2.GaussianBlur(ch*w, (0, 0), 24)/np.maximum(den, 1e-3); lf = np.clip(lf, -.03, .03); N = L[..., None]+T+.45*lf*np.clip((L-.3)*2, 0, 1)[..., None]
    if tut is not None: N = N*(1-tut[..., None])+f*tut[..., None]
    a = (m > 0).astype(f32)[..., None]; return np.clip(N*a+f*(1-a), 0, 1)
def altlik(C, S, W, olcek=(60, 30, 14, 7)):
    """S bölgesini çevredeki açık mineden yumuşakça doldurur. W: kaynak ağırlığı"""
    T = None
    for q in olcek: d = cv2.GaussianBlur(W, (0, 0), q); r = cv2.GaussianBlur(C*W[..., None], (0, 0), q)/np.maximum(d, 1e-5)[..., None]; g = np.clip(d/.10, 0, 1)[..., None]; T = r if T is None else T*(1-g)+r*g
    return T
MUR = (.235, .205, .215)      # taramanın mürekkebi
def cz(C, P, w, a=.6, uc=(.25, .5), koyu=1., t=0, kuru=.1, ofs=(X0, Y0), k=K4): firca(C, (np.array(P, f32)-ofs)*k, np.array(w)*k if np.ndim(w) else w*k, tuple(v*(2-koyu) if koyu < 1 else v/koyu for v in MUR), a, kuru, uc, t, 1.7*k/4, .10, soluk=True)
def temiz():
    k = K4; im = tuval(k=k); s = im.shape[:2]; m2 = cv2.imread(f'{IS}/at_maske.png', 0); m = (cv2.resize(m2.astype(f32), (s[1], s[0]), interpolation=cv2.INTER_CUBIC) > 127).astype(np.uint8); md = cv2.dilate(m, np.ones((13, 13), np.uint8))
    # kapağın aşı boyası kenarları kalsın
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); asi = ((hsv[..., 0] > 6) & (hsv[..., 0] < 28) & (hsv[..., 1] > 34)).astype(f32)*(pol([(1836,3186),(1900,2940),(2070,2890),(2112,2900),(2112,3110)], k, s) > 0); asi = cv2.GaussianBlur(asi, (0, 0), 3)
    C = np.zeros((*s, 3), f32)
    for y in range(0, s[0], 1240):      # belleğe sığsın diye şerit şerit
        a, b = max(0, y-110), min(s[0], y+1350); q = renk_temizle(im[a:b], md[a:b], asi[a:b]*.8); C[y:min(s[0], y+1240)] = q[y-a:y-a+min(1240, s[0]-y)]
    del im, hsv
    r = np.random.default_rng(8); L = C @ np.array([.114, .587, .299], f32); SM = cv2.dilate(pol(MIZRAK, k, s), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))); SS = pol(TAM[0], k, s); SS = cv2.dilate(SS, np.ones((9, 9), np.uint8)); SE = cv2.dilate(pol(TAM[1], k, s), np.ones((5, 5), np.uint8))*(m > 0); S = np.maximum(np.maximum(SM, SS), SE)*(m > 0)
    # yalnız işin olduğu pencere
    wx0, wy0, wx1, wy1 = 2040, 2560, 2400, 3280; sl = (slice((wy0-Y0)*k, (wy1-Y0)*k), slice((wx0-X0)*k, (wx1-X0)*k)); c = C[sl].copy(); u = S[sl] > 0; W = ((m[sl] > 0) & ~cv2.dilate(S[sl], np.ones((13, 13), np.uint8)).astype(bool)).astype(f32); l = L[sl]; yer = cv2.GaussianBlur(l*W, (0, 0), 26)/np.maximum(cv2.GaussianBlur(W, (0, 0), 26), 1e-3); W *= np.clip((l-yer+.03)*20, 0, 1); T = altlik(c, u, W); g = cv2.GaussianBlur(u.astype(f32), (0, 0), 3.)[..., None]; doku = gurultu(*u.shape, 5, 3)*.004+gurultu(*u.shape, 40, 4)*.006; c = c*(1-g)+(T+doku[..., None])*g; C[sl] = c
    np.save(f'{IS}/at_ara.npy', (np.clip(C, 0, 1)*255+.5).astype(np.uint8)); np.save(f'{IS}/at_m4.npy', m); np.save(f'{IS}/at_s4.npy', S); print('ara tamam')
def tara():
    """tamamlanan yerlerin taraması: ustanın çizgileri uzatılır"""
    k = K4; m = np.load(f'{IS}/at_m4.npy'); A = np.load(f'{IS}/at_ara.npy'); wx0, wy0, wx1, wy1 = 2040, 2560, 2400, 3280; sl = (slice((wy0-Y0)*k, (wy1-Y0)*k), slice((wx0-X0)*k, (wx1-X0)*k)); C = A[sl].astype(f32)/255; asil = C.copy(); r = np.random.default_rng(21); of = (wx0, wy0); n = [0]
    def c(P, w, a=.6, uc=(.25, .5), koyu=1., kuru=.08): n[0] += 1; cz(C, P, w, a, uc, koyu, n[0]*7, kuru, of)
    # karın ile uyluğun arasındaki gölge kuşağı (mızrağın altında kalan)
    G = np.ones(C.shape, f32); firca(G, (np.array([(2168,2726),(2175,2764),(2178,2800),(2172,2838),(2160,2868),(2152,2892)], f32)-of)*k, np.array([10, 15, 17, 17, 15, 10])*k, (.84, .825, .83), 1, 0, (.2, .2), 1, 4*k); G = cv2.GaussianBlur(G, (0, 0), 4.5*k); C *= G
    c([(2176,2764),(2179.5,2798),(2175,2834),(2164,2862),(2158,2884)], [.9, 1.3, 1.5, 1.8, 2.2], .62, (.35, .1))
    # soldaki karın taraması: aşağı uzar
    for x, y, u in ((2135,2838,18),(2141.5,2816,34),(2148,2803,46),(2155.5,2793,50),(2161,2780,52),(2166.5,2774,50),(2171.5,2786,40)): c([(x-.6, y-9), (x+.6, y+u*.35), (x-.2, y+u*.7), (x-3, y+u+r.uniform(-4, 5))], [1.1, 1.15, 1., .6], .52, (.15, .6))
    # sağdaki uyluk taraması: yukarı uzar
    for x, y, u in ((2160,2864,16),(2168,2857,26),(2175.5,2855,36),(2182,2850,34),(2188.5,2845,46),(2196.5,2843,40),(2203,2841,54),(2210,2836,46),(2218.5,2829,58),(2225,2823,52),(2230,2819,60),(2235,2806,44),(2239.5,2798,40),(2245,2780,30),(2249.5,2765,24),(2253.5,2755,20),(2262,2752,20),(2270,2742,18)):
        u = u*r.uniform(.8, 1.15); e = .24 if x < 2222 else .12 if x < 2240 else .05; c([(x-e*u*.62, y-u), (x-e*u*.36, y-u*.5), (x+.3, y+1), (x+e*12, y+11)], [.6, 1., 1.15, 1.1], .50, (.65, .2))
    for x, y, u in ((2196,2822,24),(2207,2815,30),(2190,2834,20),(2214,2806,26),(2222,2794,26),(2229,2782,24)): c([(x-2.5, y-u*.5), (x, y), (x+3, y+u*.6)], [.6, .95, .6], .40, (.5, .5))
    # sapın altı: çizgi başları kırılsın, eğik iz kalmasın
    for x, y in ((2277.5,2726),(2285.5,2717),(2292.5,2709),(2300,2701),(2306.5,2694),(2314,2687),(2320.5,2681),(2327,2671),(2332.5,2665)): u = r.uniform(10, 30); c([(x-.14*u, y-u), (x-.07*u, y-u*.5), (x+.3, y+2), (x+1.4, y+11)], [.6, .95, 1.1, 1.05], .50, (.6, .2))
    # şapkanın kapattığı sağrı: çapraz tarama
    for x, y, u in ((2270,2966,16),(2264,2972,24),(2257.5,2980,32),(2251,2986,38),(2244.5,2993,46),(2238,2999,52),(2231,3008,58),(2225,3017,62),(2220,3028,60),(2216,3040,56),(2214,3056,46),(2212,3074,34)): c([(x-4, y-10), (x+u*.10, y+u*.33), (x+u*.24, y+u*.68), (x+u*.36, y+u+r.uniform(-4, 6))], [1.15, 1.25, 1.1, .6], .56, (.12, .5))
    for x, y, u in ((2281,2950,34),(2273,2960,48),(2266,2974,60),(2261,2992,70),(2256,3012,70),(2251,3030,64),(2247,3052,48),(2243,3072,34),(2226,3036,58),(2234,3022,70),(2242,3004,80)): c([(x, y), (x-u*.12, y+u*.34), (x-u*.23, y+u*.68), (x-u*.32, y+u+r.uniform(-5, 5))], [.8, 1.15, 1.1, .6], .50, (.3, .5))
    for x, y in ((2214,3104),(2222,3098),(2229,3092),(2236,3086),(2206,3112)): c([(x, y), (x-4, y+12), (x-11, y+25)], [1., 1.5, .8], .30, (.3, .5), 1., .1)
    # elin kapattığı bacak: aşağıdaki eğik çizgiler karın çizgisine kadar çıkar
    for i, x in enumerate((2091,2097.5,2104.5,2111,2118,2125,2132,2139,2146,2152)): y = 3230-abs(i-5)*.8; u = r.uniform(44, 58); c([(x-u*.30, y-u), (x-u*.13, y-u*.48), (x, y), (x+4.5, y+13)], [.8, 1.2, 1.3, 1.1], .48, (.3, .25))
    for x, y in ((2128,3166),(2137,3164),(2146,3162),(2155,3160),(2164,3158)): c([(x, y), (x+4, y+12), (x+7, y+24)], [1.2, 1.3, .7], .40, (.1, .6))
    c([(2090,3161),(2086.5,3174),(2085,3190),(2083,3206),(2080,3222)], [1.8, 2.6, 2.4, 3.4, 3.6], .88, (.15, .2), 1.8, .15)
    # mızrak sapının kestiği dış kenar: hafif gölge
    G = np.ones(C.shape, f32); firca(G, (np.array([(2314,2610),(2326,2628),(2336,2646),(2344,2664),(2350,2682)], f32)-of)*k, np.array([5, 8, 9, 8, 6])*k, (.80, .785, .79), 1, 0, (.2, .2), 1, 3*k); C *= cv2.GaussianBlur(G, (0, 0), 1.6*k)
    M_ = (m[sl] > 0)[..., None]; C = np.where(M_, C, asil); A[sl] = (np.clip(C, 0, 1)*255+.5).astype(np.uint8)
    # yüzdeki renkli tozlar ve göğüsteki kazıntı
    for x, y, q in LEKE:
        if not q: continue
        a, b = int((x-X0)*k), int((y-Y0)*k); R = 16*k; w = A[b-R:b+R, a-R:a+R].astype(f32); yy, xx = np.mgrid[-R:R, -R:R]; d = np.hypot(xx, yy); W = (d > (q+1.5)*k).astype(f32); T = altlik(w, None, W, (24, 12)); g = np.clip(((q+1.)*k-d)/5+.5, 0, 1)[..., None]; A[b-R:b+R, a-R:a+R] = np.clip(w*(1-g)+T*g, 0, 255).astype(np.uint8)
    w = A[(2740-Y0)*k:(2820-Y0)*k, (2260-X0)*k:(2330-X0)*k].astype(f32)/255; cz(w, [(2283,2764),(2290,2777),(2297,2791)], [1., 1.2, 1.1], .55, (.4, .3), 1., 3, .08, (2260, 2740)); A[(2740-Y0)*k:(2820-Y0)*k, (2260-X0)*k:(2330-X0)*k] = (np.clip(w, 0, 1)*255+.5).astype(np.uint8)
    np.save(f'{IS}/at_temiz.npy', A); print('tarama tamam')
def bak(ad, x0, y0, x1, y1, o, w=1300, g=1):
    C = np.load(f'{IS}/{ad}.npy', mmap_mode='r'); k = K4; a = np.ascontiguousarray(C[int((y0-Y0)*k):int((y1-Y0)*k), int((x0-X0)*k):int((x1-X0)*k)]); z = w/(x1-x0); a = cv2.resize(a, (w, int(w*(y1-y0)/(x1-x0))), interpolation=cv2.INTER_AREA if z < k else cv2.INTER_CUBIC)
    if g:
        q = next(v for v in (5, 10, 20, 50, 100, 200) if v*z >= 60)
        for v in range(int(x0//q+1)*q, int(x1), q): X = int((v-x0)*z); cv2.line(a, (X, 0), (X, a.shape[0]), (0, 200, 255), 1); cv2.putText(a, str(v), (X+2, 12), 0, .42, (0, 0, 255), 1)
        for v in range(int(y0//q+1)*q, int(y1), q): Y = int((v-y0)*z); cv2.line(a, (0, Y), (w, Y), (0, 200, 255), 1); cv2.putText(a, str(v), (2, Y-3), 0, .42, (0, 0, 255), 1)
    cv2.imwrite(o, a, [1, 90])
if __name__ == '__main__':
    if sys.argv[1] == 'bak': bak(sys.argv[2], *map(float, sys.argv[3:7]), sys.argv[7], int(sys.argv[8]), int(sys.argv[9]))
    else: globals()[sys.argv[1]]()
