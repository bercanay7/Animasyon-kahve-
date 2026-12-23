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
 (1848,2606),(1833,2590),(1822,2578),(1814,2570),(1812,2563),(1820,2552),(1828,2530),(1829,2510),(1824,2499),(1817,2490),(1817,2450),(1821,2420),(1825,2403),(1831,2391),(1836,2382),(1840,2374),(1840,2367),(1836,2359),(1834,2350),(1834,2330),(1836,2306),(1839,2292),(1853,2283),(1862,2264),(1875,2236),(1887,2206),(1891,2187),(1884,2179),(1868,2183),(1849,2195),(1829,2208),(1812,2220),(1803,2228),(1797,2218),(1776,2203),(1750,2197),(1720,2198),(1694,2203),(1679,2211),(1670,2218),(1662,2208),(1650,2191),(1632,2175),(1614,2160),(1600,2144),(1589,2133)]
# zeminin göründüğü iç boşluklar (tohum noktaları)
BOSLUK = [(1617,3760),(2050,3560),(2046,3640),(1830,3400)]
TAM = [[(2292,2950),(2262,2985),(2236,3008),(2218,3032),(2216,3062),(2232,3096),(2236,3112),(2246,3104),(2254,3078),(2260,3040),(2270,3002),(2286,2966),(2308,2931)],      # şapkanın kapattığı sağrı
       [(2084,3164),(2120,3160),(2172,3160),(2184,3170),(2160,3204),(2146,3236),(2110,3228),(2084,3205)],
       [(1816,2346),(1832,2350),(1834,2358),(1838,2363),(1840,2369),(1838.6,2376),(1834.6,2382),(1830,2391),(1826.6,2398),(1816,2404),(1806,2380)]]      # uzak gözün koyu dış kenarı      # elin kapattığı bacak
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
MUR = (.25, .212, .225)      # taramanın mürekkebi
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
        u = u*r.uniform(.8, 1.15); e = .24 if x < 2222 else .12 if x < 2240 else .05; c([(x-e*u*.62, y-u), (x-e*u*.36, y-u*.5), (x+.3, y+1), (x+e*12, y+9)], [.6, .95, 1.1, .9], .50 if x < 2222 else .38, (.65, .4))
    for x, y, u in ((2196,2822,24),(2207,2815,30),(2190,2834,20),(2214,2806,26),(2222,2794,26),(2229,2782,24)): c([(x-2.5, y-u*.5), (x, y), (x+3, y+u*.6)], [.6, .95, .6], .40, (.5, .5))
    # sapın altı: çizgi başları kırılsın, eğik iz kalmasın
    for x, y in ((2277.5,2726),(2285.5,2717),(2292.5,2709),(2300,2701),(2306.5,2694),(2314,2687),(2320.5,2681),(2327,2671),(2332.5,2665)): u = r.uniform(10, 30); c([(x-.14*u, y-u), (x-.07*u, y-u*.5), (x+.3, y+2), (x+1.2, y+8)], [.6, .9, 1.0, .8], .36, (.7, .45))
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
GOZ_SIL = dict(a=[[(1646,2354),(1652,2342),(1656,2333),(1668,2329),(1676,2329),(1692,2338),(1708,2346),(1722,2348),(1730,2342),(1737,2334),(1744,2335),(1752,2336),(1753,2344),(1746,2360),(1734,2362),(1727,2368),(1724,2380),(1720,2392),(1714,2401),(1706,2397),(1694,2400),(1686,2398),(1686,2388),(1690,2384),(1680,2378),(1671,2368),(1658,2366)]],
  b=[[(1786,2356),(1790,2346),(1798,2341),(1808,2341),(1815,2345),(1826,2354),(1838,2360),(1843,2370),(1840,2382),(1832,2392),(1826,2406),(1812,2404),(1800,2399),(1792,2390),(1787,2374)]])
def bas8():
    """başın 8x tuvali: renk temizliği, toz, gözlerin altlığı. -> VERI/at_is/bas8.npy, parca/l_goz_a|b.png"""
    j = json.load(open(f'{VERI}/yakin/yer.json'))['at_yuz']; k = 8; im = cv2.imread(f'{VERI}/yakin/at_yuz.png'); ox, oy = j['x0'], j['y0']; h, w = im.shape[:2]; m2 = cv2.imread(f'{IS}/at_maske.png', 0); a = m2[(oy-Y0)*2:(oy-Y0)*2+h//4, (ox-X0)*2:(ox-X0)*2+w//4]; m = (cv2.resize(a.astype(f32), (w, h), interpolation=cv2.INTER_CUBIC) > 127).astype(np.uint8); np.save(f'{IS}/bas8_m.npy', m)
    C = renk_temizle(im, cv2.dilate(m, np.ones((17, 17), np.uint8))); L = C @ np.array([.114, .587, .299], f32)
    for x, y, q in LEKE:
        a, b = int((x-ox)*k), int((y-oy)*k); R = 16*k
        if not (R < a < w-R and R < b < h-R): continue
        W_ = C[b-R:b+R, a-R:a+R]; yy, xx = np.mgrid[-R:R, -R:R]; d = np.hypot(xx, yy); T = altlik(W_, None, (d > (q+1.2)*k).astype(f32), (48, 22)); g = np.clip(((q+.8)*k-d)/9+.5, 0, 1)[..., None]; C[b-R:b+R, a-R:a+R] = W_*(1-g)+T*g
    from at_goz import YER
    for g, P in GOZ_SIL.items():
        x0, y0, x1, y1 = YER[g]; q = 26; sl = (slice((y0-q-oy)*k, (y1+q-oy)*k), slice((x0-q-ox)*k, min(w, (x1+q-ox)*k))); c = C[sl]; S = np.zeros(c.shape[:2], np.uint8)
        for p_ in P: cv2.fillPoly(S, [np.round((np.array(p_, f32)-(x0-q, y0-q))*k).astype(np.int32)], 1)
        ic = m[sl] > 0; l = c @ np.array([.114, .587, .299], f32); W = ((S == 0) & cv2.erode(ic.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)).astype(f32); yer = cv2.GaussianBlur(l*W, (0, 0), 40)/np.maximum(cv2.GaussianBlur(W, (0, 0), 40), 1e-3); W *= np.clip((l-yer+.05)*16, 0, 1); T = altlik(c, None, W, (150, 80, 40, 20)); T = T+(gurultu(*S.shape, 9, 5)*.004+gurultu(*S.shape, 60, 6)*.006)[..., None]; u = cv2.GaussianBlur(S.astype(f32), (0, 0), 7)[..., None]; c = c*(1-u)+T*u; b_ = q*k; cv2.imwrite(f'{KLASOR}/l_goz_{g}.png', (np.clip(c[b_:b_+(y1-y0)*k, b_:b_+(x1-x0)*k], 0, 1)*255+.5).astype(np.uint8)); C[sl] = c
    np.save(f'{IS}/bas8.npy', (np.clip(C, 0, 1)*255+.5).astype(np.uint8)); print('bas8', C.shape)
BAS_IC = [(1592,2272),(1596,2282),(1594.5,2292),(1595.5,2313),(1594.5,2346),(1595,2380),(1598,2395),(1608,2411),(1621,2426),(1635,2441),(1649,2452),(1660,2463),(1674.5,2476),(1680.5,2492),(1684.5,2505),(1686.5,2518),(1687.5,2534),(1695,2549.5),(1708,2560),(1711,2563),(1728,2580),(1742,2590),(1757,2594),(1778,2591),(1794,2586),(1806,2578),(1814,2569)]      # çene çizgisinin hemen dışı
BAS = BAS_IC+[(1880,2566),(1899,2400),(1899,2131),(1531,2131),(1531,2264),(1588,2266)]
BOYUN = [(1592,2292),(1600,2280),(1614,2270),(1640,2264),(1664,2274),(1688,2306),(1712,2368),(1738,2438),(1764,2498),(1788,2546),(1804,2574),(1800,2600),(1700,2640),(1560,2500)]      # baş alınınca görünen boyun
ENSE, AYAK = (1612., 2290.), (1800., 3870.)
def alfa(m, k, ic=.9, yum=1.3, duz=None):
    """ikili maskeden kenarı yumuşak alfa; ic: dünya biriminde içeri çekme"""
    duz = (1.0 if yum > 1 else .35) if duz is None else duz; sd = cv2.distanceTransform(m, cv2.DIST_L2, 5)-cv2.distanceTransform(1-m, cv2.DIST_L2, 5); sd = cv2.GaussianBlur(np.clip(sd, -24, 24), (0, 0), duz*k); return np.clip((sd-ic*k)/(yum*k)+.5, 0, 1)
def yaz(ad, C, a, k, x0, y0, mil, **ek):
    """C uint8, a 0..1; boş kenarı kırpar"""
    ys, xs = np.where(a > .004); q = 4; r0, r1, c0, c1 = max(0, ys.min()-q), min(a.shape[0], ys.max()+q+1), max(0, xs.min()-q), min(a.shape[1], xs.max()+q+1); os.makedirs(KLASOR, exist_ok=True); A = (a[r0:r1, c0:c1]*255+.5).astype(np.uint8); I = np.ascontiguousarray(C[r0:r1, c0:c1]).copy(); I[A == 0] = 0; cv2.imwrite(f'{KLASOR}/{ad}.png', np.dstack([I, A]), [cv2.IMWRITE_PNG_COMPRESSION, 9]); json.dump(dict(olcek=float(k), x0=float(x0+c0/k), y0=float(y0+r0/k), mil=[float(v) for v in mil], kaynak='levha', **ek), open(f'{KLASOR}/{ad}.json', 'w')); print(ad, I.shape, os.path.getsize(f'{KLASOR}/{ad}.png')//1024, 'KB', flush=True)
def polk(P, k, s, ox, oy): m = np.zeros(s, np.uint8); cv2.fillPoly(m, [np.round((np.array(P, f32)-(ox, oy))*k*8).astype(np.int32)], 1, cv2.LINE_8, 3); return m
def bas():
    """l_at_bas: 8x baş; gözler at_goz ile (özgün bakış) içine işlenir"""
    import at_goz as G; j = json.load(open(f'{VERI}/yakin/yer.json'))['at_yuz']; ox, oy, k = j['x0'], j['y0'], 8; C = np.load(f'{IS}/bas8.npy'); m = np.load(f'{IS}/bas8_m.npy')
    for g in 'ab':
        x0, y0, x1, y1 = G.YER[g]; q = G.yama(g, *G.SAG, 0., 0., 8.); a = G._pay(g, q.shape[1], q.shape[0], 8.)[..., None]; sl = (slice((y0-oy)*k, (y1-oy)*k), slice((x0-ox)*k, (x1-ox)*k)); C[sl] = np.clip(C[sl]*(1-a)+q*a*255, 0, 255).astype(np.uint8)
    np.save(f'{IS}/bas8_goz.npy', C); b = polk(BAS, k, m.shape, ox, oy); dis = alfa(m, k); sd = cv2.distanceTransform(b, cv2.DIST_L2, 5)-cv2.distanceTransform(1-b, cv2.DIST_L2, 5); ic = np.clip(cv2.GaussianBlur(np.clip(sd, -40, 40), (0, 0), 6)/(2.2*k)+.5, 0, 1); yaz('l_at_bas', C, dis*ic, k, ox, oy, ENSE, goz=[[1702, 2365], [1820, 2380]])
def govde():
    """l_at (bütün), l_at_govde (başsız), l_at_boyun (boyun 4x)"""
    k = 4; A = np.load(f'{IS}/at_temiz.npy'); m = np.load(f'{IS}/at_m4.npy'); s = m.shape; B = np.load(f'{IS}/bas8_goz.npy'); j = json.load(open(f'{VERI}/yakin/yer.json'))['at_yuz']; ox, oy = j['x0'], j['y0']; B4 = cv2.resize(B, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); sl = (slice((oy-Y0)*k, (oy-Y0)*k+B4.shape[0]), slice((ox-X0)*k, (ox-X0)*k+B4.shape[1])); b = polk(BAS, k, s, X0, Y0); sd = cv2.distanceTransform(b, cv2.DIST_L2, 5)-cv2.distanceTransform(1-b, cv2.DIST_L2, 5); ic = np.clip(cv2.GaussianBlur(np.clip(sd, -30, 30), (0, 0), 3)/(2.2*k)+.5, 0, 1).astype(f32)
    F = A.copy(); w = ic[sl][..., None]; F[sl] = (A[sl]*(1-w)+B4*w+.5).astype(np.uint8); al = alfa(m, k); q = lambda I: cv2.resize(I, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); yaz('l_at', q(F), q(al), 2, X0, Y0, AYAK, goz=[[1702, 2365], [1820, 2380]]); del F
    # başsız gövde: baş bölgesi boyunla tamamlanır
    n = polk(BOYUN, k, s, X0, Y0); bh = cv2.dilate(b, np.ones((9, 9), np.uint8)); mg = ((m > 0) & (b == 0)).astype(np.uint8) | ((n > 0) & ((b > 0) | (m > 0))).astype(np.uint8); mg = (cv2.GaussianBlur(mg.astype(f32), (0, 0), 5) > .5).astype(np.uint8); wx0, wy0, wx1, wy1 = 1480, 2240, 1900, 2720; sl = (slice((wy0-Y0)*k, (wy1-Y0)*k), slice((wx0-X0)*k, (wx1-X0)*k)); c = A[sl].astype(f32)/255; S = bh[sl] > 0; W = ((m[sl] > 0) & ~cv2.dilate(bh[sl], np.ones((9, 9), np.uint8)).astype(bool)).astype(f32); L = c @ np.array([.114, .587, .299], f32); yer = cv2.GaussianBlur(L*W, (0, 0), 24)/np.maximum(cv2.GaussianBlur(W, (0, 0), 24), 1e-3); W *= np.clip((L-yer+.02)*20, 0, 1); T = altlik(c, None, W, (110, 60, 30, 14)); u = cv2.GaussianBlur(S.astype(f32), (0, 0), 5)[..., None]; c = c*(1-u)+T*u; of = (wx0, wy0); G = np.ones(c.shape, f32); p = lambda P: (np.array(P, f32)-of)*k
    firca(G, p([(1668,2262),(1692,2306),(1716,2370),(1742,2440),(1768,2500),(1794,2556),(1812,2590)]), np.array([30, 34, 36, 36, 34, 26])*k, (.80, .78, .79), 1, 0, (.1, .1), 1, 8*k); firca(G, p([(1600,2300),(1604,2350),(1612,2404),(1640,2440),(1668,2470)]), np.array([18, 26, 26, 22, 14])*k, (.88, .87, .875), 1, 0, (.2, .2), 1, 8*k); G = cv2.GaussianBlur(G, (0, 0), 8*k); c = c*(1-u)+c*G*u
    r = np.random.default_rng(5)
    for t, (x, y, L_) in enumerate(((1690,2532,34),(1688,2520,36),(1686,2508,36),(1684,2496,34),(1680,2484,34),(1674,2474,32),(1666,2464,30),(1656,2455,28),(1700,2552,30),(1714,2566,30),(1730,2582,26))): cz(c, [(x-8, y+3), (x+L_*.4, y-2.5-L_*.05), (x+L_, y-1-L_*.22+r.uniform(-2, 2))], [1.0, 1.25, .7], .5, (.1, .5), 1., t, .08, of)
    cz(c, [(1666,2272),(1690,2308),(1713.5,2370),(1739.5,2440),(1765.5,2499),(1789,2546),(1803,2572)], [1.2, 1.8, 2.2, 2.4, 2.4, 2.2, 1.6], .85, (.15, .1), 1.5, 40, .1, of); G_ = A.copy(); G_[sl] = (np.clip(c, 0, 1)*255+.5).astype(np.uint8); ag = alfa(mg, k); yaz('l_at_govde', q(G_), q(ag), 2, X0, Y0, AYAK)
    x0, y0, x1, y1 = 1480, 2250, 1900, 2700; sl = (slice((y0-Y0)*k, (y1-Y0)*k), slice((x0-X0)*k, (x1-X0)*k)); a = ag[sl].copy(); yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(f32)/k; a *= np.clip((y1-y0-yy)/14, 0, 1)*np.clip((x1-x0-xx)/10, 0, 1); yaz('l_at_boyun', G_[sl], a, k, x0, y0, ENSE)
KAPI = [(1911,2961),(1938,2958.6),(1960,2951.6),(1980,2944.6),(2000,2938.6),(2020,2932.6),(2040,2927),(2058,2921.6),(2070,2918.4),(2080,2911),(2094,2912),(2100,2922),(2104,2932),(2107,2946),(2108.4,2962),(2107.6,2980),(2104.4,3002),(2102,3026),(2100,3050),(2099,3074),(2096.4,3087.6),(2076,3094),(2054,3102.6),(2030,3112.6),(2006,3122),(1982,3131.6),(1964,3137.6),(1940,3144.6),(1914,3151.6),(1886,3159.6),(1860,3167.6),(1843.6,3171.6),(1854,3159),(1866,3146.4),(1874.6,3134),(1881.4,3116),(1886.4,3102),(1891.4,3086),(1894.4,3076),(1897.4,3062),(1900.4,3042),(1902,3030),(1902.6,3010),(1903.6,2994),(1904.6,2978),(1907,2968)]      # kapağın dış çizgisi
HALKA_SOL = [(1920.4,2914.4),(1925,2911.4),(1930,2908.8),(1937,2907.4),(1943,2908.8),(1948.4,2912.2),(1951.6,2917),(1952.4,2924),(1951.2,2931.4),(1948,2937.6),(1943.4,2941.8),(1938,2945),(1937,2948),(1938.8,2953),(1938.8,2962),(1938.2,2970),(1936.2,2976.4),(1931.4,2981.8),(1925,2984.2),(1918.4,2985),(1915.8,2982.4),(1914.6,2974),(1911.6,2965),(1906.6,2960.8),(1901.8,2954.2),(1902.2,2951),(1905.2,2950),(1903.8,2945.4),(1905.8,2942.8),(1908.8,2944),(1909.8,2940),(1909.2,2933.6),(1913.6,2930.8),(1913.2,2926),(1917,2919)]
HALKA_SAG = [(2045.8,2884),(2047,2876),(2049.4,2869.6),(2052.6,2866.8),(2060,2864.4),(2068,2864.6),(2075.4,2866),(2079,2870.6),(2082,2877),(2082.4,2884),(2082.2,2889.2),(2084.8,2891.4),(2089.4,2893),(2093,2896.6),(2095.2,2905),(2097,2910.6),(2101.6,2917.6),(2103.6,2924),(2104.6,2931.6),(2107.4,2934.4),(2106.4,2936.6),(2102.8,2936.2),(2099,2941.6),(2093,2945.8),(2091.4,2944.2),(2087,2943),(2082.4,2943),(2077.2,2950.2),(2075.6,2948.8),(2079.4,2940),(2082.2,2932),(2079.4,2924.6),(2073.8,2918.4),(2069,2919.2),(2064,2920),(2057.6,2918.8),(2055.8,2920),(2053.2,2916.2),(2055.4,2908.8),(2058.6,2901),(2052.4,2898),(2048.4,2891.4)]
def yakin8(ad):
    j = json.load(open(f'{VERI}/yakin/yer.json'))[ad]; return cv2.imread(f'{VERI}/yakin/{ad}.png'), j['x0'], j['y0'], 8
def kapak():
    """l_kapak (kapı + iki halka, 8x), l_halka (yalnız halkalar), l_at_delik (halkasız karın + simsiyah açıklık, 4x), l_kapak_ic (kapağın tahta iç yüzü)"""
    im, ox, oy, k = yakin8('kapak'); s = im.shape[:2]; K_, HL, HR = [polk(P, k, s, ox, oy) for P in (KAPI, HALKA_SOL, HALKA_SAG)]; hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); asi = ((hsv[..., 0] > 6) & (hsv[..., 0] < 28) & (hsv[..., 1] > 34)).astype(f32); asi = cv2.GaussianBlur(asi, (0, 0), 5)*.85; C = renk_temizle(im, np.ones(s, np.uint8), asi)
    h = np.maximum(HL, HR); al = np.maximum(alfa(K_, k, -.7, 1.1), alfa(h, k, .1, .8)); C8 = (np.clip(C, 0, 1)*255+.5).astype(np.uint8); yaz('l_kapak', C8, al, k, ox, oy, (2004, 2937), mentese=[[1911, 2961], [2100, 2912]], kose=[[1908, 2964], [2102, 2916], [2097, 3088], [1844, 3171]]); yaz('l_halka', C8, alfa(h, k, .1, .8), k, ox, oy, (2004, 2937))
    # açıklık: önce halkasız karın, sonra siyah
    k = 4; A = np.load(f'{IS}/at_temiz.npy'); wx0, wy0, wx1, wy1 = 1800, 2820, 2180, 3220; sl = (slice((wy0-Y0)*k, (wy1-Y0)*k), slice((wx0-X0)*k, (wx1-X0)*k)); c = A[sl].astype(f32)/255; s = c.shape[:2]; pk = lambda P: polk(P, k, s, wx0, wy0); of = (wx0, wy0); Kp = pk(KAPI); H_ = np.maximum(pk(HALKA_SOL), pk(HALKA_SAG)); S = cv2.dilate(H_, np.ones((13, 13), np.uint8)); L = c @ np.array([.114, .587, .299], f32); W = ((S == 0) & (cv2.dilate(Kp, np.ones((17, 17), np.uint8)) == 0)).astype(f32); yer = cv2.GaussianBlur(L*W, (0, 0), 22)/np.maximum(cv2.GaussianBlur(W, (0, 0), 22), 1e-3); W *= np.clip((L-yer+.02)*20, 0, 1); T = altlik(c, None, W, (90, 45, 24, 12)); u = cv2.GaussianBlur(S.astype(f32), (0, 0), 5)[..., None]; c = c*(1-u)+T*u; r = np.random.default_rng(3)
    cz(c, [(1925.6,2886),(1921,2908),(1915,2930),(1909.4,2948),(1904.6,2968)], [2.3, 2.5, 2.7, 2.7, 2.5], .97, (.03, .03), 2.4, 1, .05, of)      # göğsün dış çizgisi
    for t, x in enumerate(np.arange(1924, 1956, 7.4)): y = 2904+r.uniform(-8, 8); cz(c, [(x-1, y-30), (x, y), (x+1.5, y+24+r.uniform(-6, 6))], [.6, 1., .6], .42, (.4, .4), 1., t, .08, of)
    for t, x in enumerate(np.arange(2048, 2100, 6.8)): y = 2872+r.uniform(-8, 8); cz(c, [(x-3, y-26), (x, y), (x+3, y+26), (x+5, y+44)], [.6, 1., 1.05, .6], .44, (.4, .4), 1., t+20, .08, of)
    for t, x in enumerate(np.r_[np.arange(1940, 1954, 6.4), np.arange(2052, 2094, 6.)]): y = np.interp(x, [1938, 2070, 2100], [2957, 2917, 2911]); cz(c, [(x-4, y-13), (x-.5, y-3)], [.9, 1.3], .62, (.4, .1), 1.2, t+50, .08, of); cz(c, [(x+1.5, y-14), (x-1, y-3)], [.8, 1.1], .5, (.4, .1), 1.2, t+70, .08, of)
    # delik: kenarında tahtanın kalınlığı, içi simsiyah
    ic = alfa(Kp, k, -.4, 1.2)[..., None]; sd = cv2.distanceTransform(Kp, cv2.DIST_L2, 5)/k; siy = np.array((.022, .016, .020), f32); c = c*(1-ic)+siy*ic
    kal = np.array(KAPI, f32); ust = [(x+1.5, y+4.2) for x, y in KAPI[1:12]]; sag = [(x-3.6, y+2) for x, y in KAPI[12:22]]; alt_ = [(x-1, y-2.4) for x, y in KAPI[22:33]]
    firca(c, (np.array(ust, f32)-of)*k, 6*k, (.045, .105, .20), .95, .4, (.02, .02), 4, 1.5); firca(c, (np.array(ust, f32)-of+(0, 2.4))*k, 1.0*k, (.16, .36, .54), .55, .5, (.05, .05), 5, 1.2); firca(c, (np.array(sag, f32)-of)*k, 5*k, (.035, .08, .15), .95, .4, (.02, .02), 6, 1.5); firca(c, (np.array(sag, f32)-of+(-2.2, 0))*k, .9*k, (.14, .32, .48), .45, .5, (.05, .05), 7, 1.2)
    for P, w in ((KAPI[:12], 1.5), (KAPI[11:22], 2.2), (KAPI[21:34], 1.9), (KAPI[33:]+KAPI[:1], 2.0)): cz(c, P, w, .95, (.02, .02), 2.6, 9, .1, of)
    m = np.maximum(cv2.dilate(Kp, np.ones((int(9*k), int(9*k)), np.uint8)), cv2.dilate(H_, np.ones((int(8*k),)*2, np.uint8))); a = np.clip(cv2.GaussianBlur(m.astype(f32), (0, 0), 1.6*k)*1.6-.3, 0, 1); yaz('l_at_delik', (np.clip(c, 0, 1)*255+.5).astype(np.uint8), a, k, wx0, wy0, (2004, 2937), kose=[[1908, 2964], [2102, 2916], [2097, 3088], [1844, 3171]])
    # l_kapi: halkasız kapı (açılırken bu döner); l_kapak_ic: aynı biçim, içerideki tahtalarla aynı boya
    k = 8; s = im.shape[:2]; f = .5; c = cv2.resize(C, None, fx=f, fy=f, interpolation=cv2.INTER_AREA); Kf, Hf = [cv2.resize(v, (c.shape[1], c.shape[0]), interpolation=cv2.INTER_NEAREST) for v in (K_, h)]; S = cv2.dilate(Hf, np.ones((13, 13), np.uint8)); L = c @ np.array([.114, .587, .299], f32); W = ((S == 0) & (cv2.erode(Kf, np.ones((23, 23), np.uint8)) > 0)).astype(f32); yer = cv2.GaussianBlur(L*W, (0, 0), 22)/np.maximum(cv2.GaussianBlur(W, (0, 0), 22), 1e-3); W *= np.clip((L-yer+.02)*20, 0, 1); T = altlik(c, None, W, (110, 50, 24, 12)); u = cv2.GaussianBlur(S.astype(f32), (0, 0), 5)[..., None]; c = c*(1-u)+T*u; of = (ox, oy); k4 = 4
    for P, w in ((KAPI[-3:]+KAPI[:6], [2.0, 2.0, 1.8, 1.8, 1.7, 1.6, 1.6, 1.6, 1.6]), (KAPI[6:17], 1.8)): cz(c, P, w, .95, (.04, .04), 2.5, 9, .1, of, k4)
    al4 = alfa(Kf, k4, -.6, 1.1); yaz('l_kapi', (np.clip(c, 0, 1)*255+.5).astype(np.uint8), al4, k4, ox, oy, (2004, 2937), kose=[[1908, 2964], [2102, 2916], [2097, 3088], [1844, 3171]])
    from ic_zemin import KAPAK as Q; Z = cv2.imread(f'{KLASOR}/i_zemin.png'); q = np.array([[1908, 2964], [2102, 2916], [2097, 3088], [1844, 3171]], f32); M_ = cv2.getPerspectiveTransform(np.array(Q, f32)*1.5, (q[[1, 0, 3, 2]]-of).astype(f32)*k4); q = cv2.warpPerspective(Z, M_, (c.shape[1], c.shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(f32)/255; q = np.clip(q*1.55+.012, 0, 1); sd = cv2.distanceTransform(Kf, cv2.DIST_L2, 5)/k4; q *= (1-.75*np.exp(-(sd/2.2)**2))[..., None]
    for P in (KAPI,): cz(q, P+P[:1], 2.2, .95, (0, 0), 3., 9, .1, of, k4)
    yaz('l_kapak_ic', (np.clip(q, 0, 1)*255+.5).astype(np.uint8), al4, k4, ox, oy, (2004, 2937))
SAP = [(2247,2737),(2256,2726),(2268,2711),(2284,2693),(2303,2672),(2320,2653),(2338,2632),(2360,2607),(2392,2575),(2433,2536.5),(2488,2474),(2520,2434),(2551,2398),(2582,2366),(2613,2335.5),(2644,2304),(2675.5,2273),(2708,2241),(2742,2206),(2766,2174),(2787,2146),(2808,2121),(2830,2095),(2850,2073),(2868,2052),(2890,2027),(2912,2002),(2936,1980),(2960,1957),(2980,1936),(3000,1915),(3022,1889),(3045,1863),(3064,1844),(3082,1826),(3095,1812),(3104,1802)]
UC = [(2132,2884),(2130,2876),(2135,2858),(2143,2832),(2150,2814),(2158,2797),(2167,2781),(2180,2771),(2200,2759),(2222,2747),(2238,2736.6),(2240,2739),(2242,2740),(2239,2731),(2240,2725),(2243.6,2722),(2249,2724),(2251,2722),(2249,2717),(2252,2713.6),(2257,2713.6),(2262,2717),(2264.6,2714),(2270,2718),(2269,2724),(2270,2729),(2266,2731.6),(2261,2729.6),(2259,2733),(2261,2738),(2258,2742),(2253,2743),(2248,2742.6),(2246.6,2748),(2240,2764),(2233,2780),(2226,2796),(2218,2810),(2208,2820),(2200,2826),(2188,2831),(2174,2840),(2160,2850),(2148,2861),(2140,2872)]
def mizrak():
    """YEDEK: ucu levhanın kendi pikselinden mızrak (l_mizrak_levha). Filmde kullanılan l_mizrak'ı portre_kes.py çizer (l_laokoon_kol ile aynı mızrak); üstüne yazma."""
    k = 3; x0, y0, x1, y1 = 2110, 1785, 3125, 2900; h, w = int((y1-y0)*k), int((x1-x0)*k); C = np.zeros((h, w, 3), f32)+np.array((.08, .10, .13), f32); a = np.zeros((h, w), f32); p = lambda P: (np.array(P, f32)-(x0, y0))*k; from at_firca import iz
    en = np.interp(np.linspace(0, 1, 24), [0, .1, .3, .75, .9, 1], [9.4, 10.6, 12.4, 12.8, 10, 6.4])
    A, sl = iz((h, w), p(SAP), (en+2.2)*k, 0, (0, .02), 5, 1.6, .03); a[sl] = np.maximum(a[sl], A); firca(C, p(SAP), en*k, (.30, .55, .70), 1, .10, (0, .02), 6, 1.6, .05); S2 = egri(SAP, 6); t = np.gradient(S2, axis=0); t /= np.hypot(t[:, 0], t[:, 1])[:, None]; nn = np.stack([-t[:, 1], t[:, 0]], 1); u = np.linspace(0, 1, len(S2)); e = np.interp(u, np.linspace(0, 1, 24), en)
    for q, w_, r_, al_, ku in ((-.24, .42, (.40, .69, .83), .75, .55), (.26, .34, (.18, .38, .53), .70, .55), (.02, .16, (.44, .74, .88), .5, .7), (.42, .12, (.10, .22, .33), .75, .4)): firca(C, p(S2+nn*(e*q)[:, None]), np.interp(np.linspace(0, 1, 20), u, e)*w_*k, r_, al_, ku, (.01, .03), int(q*100)+7, 1.5)
    r = np.random.default_rng(9)
    for i in range(70): j = r.integers(4, len(S2)-14); q = r.uniform(-.34, .34); firca(C, p(S2[j:j+int(r.integers(5, 12))]+nn[j]*e[j]*q), r.uniform(.5, 1.3)*k, (.14, .30, .43) if r.random() < .6 else (.45, .75, .88), .55, .3, (.4, .4), i, 1.4)
    # ucu levhadan: altın yaprak, gri orta çizgi
    L = levha('levha'); _, ox, oy, Z, _e = [c for c in L.d if c[0] == 4][0]; bx0, by0, bx1, by1 = 2115, 2700, 2285, 2895; q = np.ascontiguousarray(Z[(by0-oy)*4:(by1-oy)*4, (bx0-ox)*4:(bx1-ox)*4]); q = cv2.resize(q, None, fx=k/4, fy=k/4, interpolation=cv2.INTER_AREA).astype(f32)/255; m = polk(UC, k, q.shape[:2], bx0, by0); al = alfa(m, k, .1, 1.2); ds = (slice(int((by0-y0)*k), int((by0-y0)*k)+q.shape[0]), slice(int((bx0-x0)*k), int((bx0-x0)*k)+q.shape[1])); g = np.array((.32, .60, .76), f32); lum = q @ np.array([.114, .587, .299], f32); hs = cv2.cvtColor((q*255).astype(np.uint8), cv2.COLOR_BGR2HSV); alt = cv2.GaussianBlur(((hs[..., 1] > 60)).astype(f32), (0, 0), 1.5)[..., None]; q2 = q*alt+(g*(lum[..., None]/.62))*(1-alt)*.92
    kn = np.exp(-(cv2.distanceTransform(m, cv2.DIST_L2, 5)/k/1.5)**2)[..., None]; q2 = q2*(1-.62*kn)+np.array((.07, .08, .10), f32)*.62*kn; c = C[ds]; c[:] = c*(1-al[..., None])+q2*al[..., None]; a[ds] = np.maximum(a[ds], al)
    pt = lambda P: p(P); firca(C, pt([(2137,2874),(2160,2838),(2188,2806),(2216,2777),(2240,2744)]), np.array([.8, 1.6, 1.8, 1.8, 1.4])*k, (.62, .66, .68), .85, .2, (.2, .1), 3, 1.4); firca(C, pt([(2138,2876),(2162,2840),(2190,2808),(2218,2779),(2241,2746)]), np.array([.5, .8, .9, .9, .7])*k, (.10, .11, .13), .7, .1, (.2, .1), 4, 1.3)
    yaz('l_mizrak_levha', (np.clip(C, 0, 1)*255+.5).astype(np.uint8), a, k, x0, y0, (2133, 2882), el=[2766, 2176], son=[3104, 1802])
EL = [(2088.4,3189),(2093,3187.6),(2098,3185.4),(2103,3184),(2110,3183),(2115,3182),(2120,3180.4),(2126,3179.2),(2130.6,3178.6),(2130.4,3176.6),(2128.4,3173.4),(2126.8,3170.8),(2129,3168.4),(2133,3166.8),(2138,3165.4),(2144,3164.4),(2150,3163),(2155,3162.4),(2160,3164.4),(2164,3166.2),(2168.4,3168.6),(2170.4,3171.4),(2169.4,3175.4),(2168.6,3180),(2169.8,3183),(2167,3189),(2163.8,3194),(2161,3195.6),(2158.4,3202.6),(2155.4,3209),(2153.4,3213),(2152.2,3216),(2150.2,3220),(2149.8,3226),(2148.8,3231),(2144,3231.6),(2139,3230.2),(2135.6,3227.4),(2135,3225.2),(2132.6,3223.4),(2130.6,3225),(2128,3224.4),(2124.8,3221),(2123.2,3217),(2124.2,3213.6),(2124.8,3211.4),(2121,3212.4),(2116.4,3213),(2114.6,3211.6),(2112.4,3210.4),(2111,3207),(2112.6,3202),(2115.4,3198.2),(2112,3197.2),(2105,3198),(2095,3199.2),(2089,3200),(2084.6,3197.8),(2084.8,3192.6)]
def el():
    im, ox, oy, k = yakin8('kapak'); C = renk_temizle(im, np.ones(im.shape[:2], np.uint8)); yaz('l_el', (np.clip(C, 0, 1)*255+.5).astype(np.uint8), alfa(polk(EL, k, im.shape[:2], ox, oy), k, .15, .7), k, ox, oy, (2164, 3184))
def ard():
    """l_at_ard: özgün levhada başın arkası (2x). Baş dönünce alttaki eski baş görünmesin diye çevredeki giysi, el ve toprak sınırdan içeri aynalanır."""
    k = 2; wx0, wy0, wx1, wy1 = 1500, 2090, 1960, 2660; L = levha('levha'); _, ox, oy, A, _e = [c for c in L.d if c[0] == k][0]; im = np.ascontiguousarray(A[(wy0-oy)*k:(wy1-oy)*k, (wx0-ox)*k:(wx1-ox)*k]).astype(f32); h, w = im.shape[:2]; m = np.zeros((h, w), np.uint8); q = cv2.imread(f'{IS}/at_maske.png', 0); dy = (wy0-Y0)*k; dx = (wx0-X0)*k; a0 = max(0, dy); m[a0-dy:, :] = (q[a0:a0+h-(a0-dy), dx:dx+w] > 0).astype(np.uint8)
    M_ = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))); d, lab = cv2.distanceTransformWithLabels(M_, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); ys, xs = np.nonzero(M_ == 0); yer = np.zeros((lab.max()+1, 2), np.int32); yer[lab[ys, xs]] = np.stack([ys, xs], 1); b = yer[lab]; yy, xx = np.mgrid[0:h, 0:w]
    n1, n2 = gurultu(h, w, 14, 3)*2.2, gurultu(h, w, 14, 4)*2.2; ry = 2*b[..., 0]-yy+n1*np.clip(d/12, 0, 1); rx = 2*b[..., 1]-xx+n2*np.clip(d/12, 0, 1); ry, rx = np.abs(ry), np.abs(rx); ry = np.where(ry > h-1, 2*(h-1)-ry, ry); rx = np.where(rx > w-1, 2*(w-1)-rx, rx); F = cv2.remap(im, rx.astype(f32), ry.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); kotu = cv2.remap(M_.astype(f32), rx.astype(f32), ry.astype(f32), cv2.INTER_LINEAR)
    W = (M_ == 0).astype(f32); T = altlik(im, None, W, (60, 30, 14, 7)); u = np.clip(cv2.GaussianBlur((kotu > .02).astype(f32), (0, 0), 3)*1.6, 0, 1)[..., None]; F = F*(1-u)+T*u; f = np.clip((d-3)/40, 0, 1)[..., None]; F = cv2.GaussianBlur(F, (0, 0), .8)*(1-.30*f); O = np.where(M_[..., None] > 0, F, im); al = cv2.GaussianBlur(cv2.dilate(M_, np.ones((5, 5), np.uint8)).astype(f32), (0, 0), 2.); al = np.clip(al*1.6-.3, 0, 1); al[:3] = 0; al[-3:] = 0; al[:, :3] = 0; al[:, -3:] = 0
    yaz('l_at_ard', np.clip(O, 0, 255).astype(np.uint8), al, k, wx0, wy0, ENSE)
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
