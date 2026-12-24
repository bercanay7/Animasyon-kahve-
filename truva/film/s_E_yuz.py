"""Kalabalığın oynayan yüzleri (E sahnesi). Gerçek levhadaki başların göz, kaş ve ağız çizgileri bir kez silinir (sE_y_*.png), sonra her karede ifadeye göre aynı kalın siyah çizgiyle yeniden çizilir; çene ağızla birlikte iner.
  python s_E_yuz.py temizle            temiz başları üretir (../parca/sE_y_NO.png)
  python s_E_yuz.py sayfa CIKTI.jpg    ifade sayfası (duz, gul, kahkaha, sus, irkil, merak)
  yuz('04', ifade) -> parça gibi davranan baş; koy(K, yuz(...), X, Y, kam, ...)   mil: boyun
İfade: dict(ac=göz açıklığı 0..1.4, mut=kahkaha gözü 0..1, bx,by=bakış -1..1, kas=kaş kalkışı -1..1, ic=kaşın iç ucu (+ üzgün, - kızgın), ag=ağız açıklığı 0..1, gul=gülüş -1..1)"""
import sys, os, json, math, functools, numpy as np, cv2
from motor import parca, Parca, koy, f32, KLASOR
import portre
# yon: baktığı taraf (+1 sağ). goz: (x, y, en, eğim) yakın olan önce. kas: kaş noktaları. agiz: (x, y, en, eğim) ya da profil: ((ön ucu), (köşesi)). cene: en alt nokta. sil: silinecek çokgenler
T = {
'04': dict(p='l_kisi_04_bas', yon=1, goz=[(2121.5,1857,18,.08),(2157,1864.5,15.5,.26)], kas=[[(2107,1843),(2118,1836.5),(2130,1838),(2140,1843)],[(2149,1846),(2156,1843),(2163,1847),(2167,1853)]], agiz=(2135.5,1897,22,.22), cene=(2130,1926), sil=[[(2104,1846),(2112,1837),(2126,1835),(2146,1839),(2144,1849),(2137,1853),(2135,1862),(2122,1866),(2107,1861)],[(2149,1847),(2153,1843),(2164,1846),(2169,1856),(2168,1868),(2160,1874),(2149,1870)],[(2122,1890),(2134,1891),(2148,1893),(2149,1902),(2141,1910),(2126,1909),(2121,1899)]]),
'06': dict(p='l_kisi_06', yon=1, goz=[(2360,1796.5,21,.04),(2391.5,1801.5,18,.18)], kas=[[(2349,1786),(2358,1781),(2367,1782.5),(2375,1784)],[(2383,1786),(2388,1785),(2395,1787),(2401,1794)]], agiz=(2374,1834.5,30,.10), cene=(2374,1856), sakal=1, sil=[[(2346,1786),(2351,1779),(2375,1777),(2376,1789),(2371,1799),(2364,1807),(2352,1801),(2346,1796)],[(2379,1781),(2388,1779.5),(2397,1784),(2402,1792),(2403,1803),(2396,1809),(2387,1808),(2382.5,1804),(2379.5,1795)],[(2354,1834),(2364,1826.5),(2380,1826.5),(2392,1833),(2393,1842),(2384,1845),(2372,1843),(2357,1842)]]),
'09': dict(p='l_kisi_09_bas', yon=1, goz=[(926.5,2794.5,22,-.46),(958.5,2785.5,15,-.30)], kas=[[(908,2789),(914,2780),(922,2775.5),(931,2775)],[(948,2773),(954,2769),(961,2770),(967,2776)]], agiz=(968,2827,33,-.02), cene=(972,2866), sakal=1, sil=[[(907,2791),(912,2782),(922,2778),(927,2768),(934,2771),(940,2783),(941,2788),(939,2797),(930,2804),(913,2803)],[(947,2777),(955,2771),(966,2773),(969,2782),(967,2791),(958,2793),(951,2789)],[(949,2827),(958,2818),(970,2815.5),(984,2820),(989,2829),(978,2837),(962,2839),(950,2837)]]),
'11': dict(p='l_kisi_11_bas', yon=1, goz=[(1205.5,2760,21,-.46),(1237,2747,16,-.32)], kas=[[(1187,2753),(1194,2743),(1202,2738),(1211,2738)],[(1226,2736),(1232,2732),(1239,2733),(1245,2739)]], agiz=(1241.5,2791.5,23,-.33), cene=(1247,2826), sil=[[(1190,2765),(1193,2756),(1200,2750),(1199,2738),(1206,2733),(1212,2742),(1214,2749),(1221,2749),(1219,2760),(1213,2768),(1200,2772)],[(1225,2738),(1232,2740),(1243,2737),(1248,2744),(1247,2751),(1238,2755),(1230,2754),(1224,2746)],[(1228,2794),(1236,2786),(1247,2783),(1254,2787),(1255,2797),(1248,2806),(1235,2804)]]),
'18': dict(p='l_kisi_18_bas', yon=1, goz=[(2762,3066,21,.42),(2784,3092.5,15,.80)], kas=[[(2747,3052),(2757,3045),(2768,3048),(2777,3057)],[(2784,3072),(2790,3074),(2795,3080),(2798,3088)]], agiz=(2744.5,3117,34,.50), cene=(2742,3165), sakal=1, sil=[[(2743,3057),(2749,3046),(2766,3044),(2778,3053),(2783,3067),(2773,3076),(2760,3076),(2749,3072)],[(2780,3073),(2787,3071),(2795,3080),(2797,3088),(2789,3101),(2778,3095),(2775,3083)],[(2721,3114),(2738,3104),(2752,3109),(2765,3128),(2759,3134),(2745,3134),(2725,3126)]]),
'19': dict(p='l_kisi_19', yon=1, goz=[(2903,3094.5,21,.22),(2931.5,3109.5,17,.34)], kas=[[(2888,3083),(2897,3076.5),(2909,3077.5),(2919,3084)],[(2926,3094),(2932,3091),(2939,3094.5),(2943,3101)]], agiz=(2898,3141,20,.30), cene=(2893,3168), sil=[[(2886,3091),(2892,3081),(2905,3077),(2920,3083),(2920,3091),(2917,3100),(2907,3108),(2894,3105)],[(2925,3102),(2928,3092),(2936,3091),(2942,3099),(2944,3114),(2934,3118),(2926,3114)],[(2885,3133),(2895,3132),(2908,3135),(2911,3142),(2904,3150),(2889,3151)]]),
'c1': dict(p='x_kisi_01_bas', yon=1, goz=[(1364.5,3016,18.5,-.16),(1391,3012,9.5,-.10)], kas=[[(1351,3009),(1359,3003.5),(1369,3002),(1378,3004)],[(1385,3003.5),(1390,3001),(1395,3003)]], agiz=(1387,3041.5,17,-.28), cene=(1386,3062), sil=[[(1351,3021),(1354,3011),(1362,3006),(1375,3008),(1377,3017),(1369,3025),(1357,3025)],[(1386.5,3008),(1390,3006.5),(1395,3011),(1396,3019),(1390,3017)],[(1378,3043),(1385,3034),(1394,3034),(1398,3042),(1394,3049),(1383,3052)]]),
'c2': dict(p='l_kisi_16', yon=1, goz=[(2424,3111.5,17,.0),(2450,3111.5,14.5,.04)], kas=[[(2413,3102),(2421,3097),(2431,3100)],[(2443,3101),(2450,3097),(2458,3103)]], agiz=(2441,3136.5,14,.08), cene=(2441,3152), sil=[[(2412,3111),(2415,3101),(2427,3098),(2435,3105),(2435,3119),(2422,3122),(2413,3119)],[(2440,3110),(2443,3103),(2450,3099),(2460,3104),(2457,3118),(2446,3119),(2441,3115)],[(2433,3131.5),(2447,3131),(2450,3139),(2444,3147),(2434,3144)]]),
'k3': dict(p='x_kisi_03_bas', yon=-1, goz=[(2213.5,2874.5,14.5,.32),(2190.5,2861,11.5,.30)], kas=[[(2224,2867),(2217,2859),(2209,2858),(2202,2862)],[(2198,2851),(2192,2847),(2186,2849)]], agiz=(2184.5,2895,18,.26), cene=(2182,2919), sil=[[(2204,2870),(2209,2861),(2217,2863),(2224,2873),(2220,2882),(2209,2882)],[(2186,2856),(2192,2849),(2199,2855),(2197,2866),(2189,2867)],[(2175.5,2889),(2188,2889),(2194,2896),(2188,2904),(2177,2904)]]),
'x9': dict(p='x_kisi_09', yon=1, goz=[(3013,2961,24,.10),(3046.5,2971.5,15.5,.28)], kas=[[(2999,2951),(3009,2945),(3021,2947),(3031,2954)],[(3040,2958),(3047,2956),(3055,2962)]], agiz=(3022,3001,25,.02), cene=(3018,3036), sil=[[(2997,2958),(3002,2950),(3018,2950),(3027,2955),(3024,2967),(3012,2971),(3000,2967)],[(3039.5,2963),(3047,2960),(3055,2966),(3054,2977),(3045,2980),(3039.5,2976)],[(3007,3000),(3018,2994),(3034,2995),(3036,3003),(3028,3010),(3011,3009)]]),
'03': dict(p='l_kisi_03_bas', yon=-1, goz=[(1926.5,1845.5,21,.10),(1895.5,1848,14,.02)], kas=[[(1940,1838),(1932,1831),(1922,1830.5),(1912,1835)],[(1902,1838),(1894,1835.5),(1887,1839)]], agiz=(1912.5,1882,24,.05), cene=(1913,1908), sil=[[(1911,1841),(1918,1831),(1934,1832),(1942,1842),(1937,1852),(1924,1856),(1913,1852)],[(1885,1843),(1892,1837),(1902,1840),(1903,1853),(1894,1858),(1886,1853)],[(1899,1876),(1912,1874.5),(1927,1877),(1928,1888),(1920,1898),(1905,1898),(1899,1888)]]),
'22': dict(p='l_kisi_22_bas', yon=-1, goz=[(3358.5,3064,21,.50)], kas=[[(3377,3058),(3369,3047),(3359,3042),(3349,3045)]], agiz=((3336,3107),(3351,3112)), cene=(3340,3136), sil=[[(3347,3053),(3351,3045),(3364,3044),(3376,3056),(3379,3070),(3370,3079),(3355,3074),(3347.5,3064)],[(3338,3103),(3350,3105),(3354,3113),(3347,3119),(3339,3113)]]),
'20': dict(p='l_kisi_20_bas', yon=-1, goz=[(2989,3087.5,22,.02)], kas=[[(3007,3077),(2997,3070.5),(2984,3070),(2973,3075)]], agiz=((2980,3143.5),(3000,3147)), cene=(2999,3180), sil=[[(2972,3084),(2979,3075),(3004,3076),(3009,3089),(2997,3100),(2981,3100),(2973,3095)],[(2982,3139),(2994,3140),(3002,3143),(3001,3151),(2993,3152),(2984,3147)]]),
'17': dict(p='l_kisi_17_bas', yon=-1, goz=[(2467.5,3013,17,.16)], kas=[[(2481,3008),(2474,3000),(2466,2997.5),(2459,3000)]], agiz=((2452,3053),(2467,3053)), cene=(2464,3080), sil=[[(2459,3003),(2464,2997),(2474,3000),(2482,3008),(2479,3018),(2468,3022),(2460,3019)],[(2455,3049),(2466,3049),(2469,3055),(2460,3058),(2455,3057)]]),
'bk': dict(p='sE_bekci_bas', yon=-1, goz=[(1450.5,1932,19,.10)], kas=[[(1463,1923),(1456,1916.5),(1447,1916.5),(1440.5,1921)]], agiz=((1429.5,1974),(1444,1977.5)), cene=(1433,2001), sil=[[(1439,1922),(1444,1913),(1455,1913),(1465,1922),(1462,1936),(1450,1941),(1440,1938)],[(1431,1969.5),(1444,1971),(1447,1979),(1438,1981),(1431,1979)]]),
'21': dict(p='l_kisi_21_bas', yon=-1, goz=[(3180,3068.5,25,.10)], kas=[[(3201,3056),(3191,3047.5),(3178,3044.5),(3166,3048)]], agiz=((3151,3136),(3178,3139)), cene=(3150,3192), sakal=1, esik=.34, sil=[[(3161,3062),(3170,3050),(3182,3048),(3192,3053),(3203,3063),(3202,3080),(3190,3089),(3176,3088),(3168,3078)],[(3149,3130),(3158,3122),(3172,3121),(3182,3130),(3188,3144),(3187,3158),(3176,3157),(3160,3153),(3150,3153)]]),
'23': dict(p='l_kisi_23_bas', yon=-1, goz=[(3468,3046,18,.46)], kas=[[(3484,3044),(3479,3033),(3471,3028),(3462,3030)]], agiz=((3431,3076),(3445,3086)), cene=(3432,3104), sakal=1, sil=[[(3458,3036),(3465,3029),(3476,3029),(3485,3039),(3485,3056),(3474,3058),(3463,3054),(3457,3045)]]),
}
DUZ = dict(ac=.85, mut=0., bx=0., by=0., kas=0., ic=0., ag=0., gul=0.)
IF = dict(duz=DUZ, gul={**DUZ, 'ac': .55, 'mut': .35, 'kas': .35, 'ag': .45, 'gul': 1.}, kahkaha={**DUZ, 'ac': .2, 'mut': 1., 'kas': .6, 'ag': 1., 'gul': 1.}, sus={**DUZ, 'ac': 1.05, 'kas': .45, 'ic': .2, 'gul': -.15}, irkil={**DUZ, 'ac': 1.38, 'kas': 1., 'ic': .3, 'ag': .38, 'gul': -.35}, merak={**DUZ, 'ac': 1.0, 'kas': .55, 'ic': .45, 'ag': .14, 'gul': .05}, alay={**DUZ, 'ac': .62, 'kas': .1, 'ic': -.35, 'ag': .12, 'gul': .8})
def kar(a, b, u): return {k: a[k]+(b[k]-a[k])*u for k in a}
# ---------- temiz baş (bir kez)
def doldur(im, m, esik=.30):
    """m: 0..1 silinecek yer. Çevredeki AÇIK deri pikselinden yumuşak doldurur (koyu çizgi içeri sızmaz)"""
    b = im[..., :3].astype(f32); L = b @ np.array([.114, .587, .299], f32)/255; ic = cv2.dilate((m > .02).astype(np.uint8), np.ones((3, 3), np.uint8)); w = np.clip((L-esik)/.25, 0, 1)**2*(im[..., 3] > 240)*(1-ic); ta = np.zeros_like(b); tw = np.zeros(L.shape, f32)
    for s in (2.5, 5, 10, 20, 40):
        g = cv2.GaussianBlur(w, (0, 0), s); q = cv2.GaussianBlur(b*w[..., None], (0, 0), s); k = np.clip(g/.10, 0, 1)*(1-tw); ta += q/np.maximum(g, 1e-4)[..., None]*k[..., None]; tw += k
    d = ta/np.maximum(tw, 1e-3)[..., None]; d = cv2.GaussianBlur(d, (0, 0), 2.); r = np.random.default_rng(4); d += cv2.GaussianBlur(r.normal(size=L.shape).astype(f32), (0, 0), .9)[..., None]*3.; a = cv2.GaussianBlur(m, (0, 0), 1.6)[..., None]; im = im.copy(); im[..., :3] = np.clip(b*(1-a)+d*a, 0, 255).astype(np.uint8); return im
def temizle(nolar=None):
    for no, t in T.items():
        if nolar and no not in nolar: continue
        im = cv2.imread(f"{KLASOR}/{t['p']}.png", -1); j = json.load(open(f"{KLASOR}/{t['p']}.json")); k = j['olcek']
        for P in t['sil']: m = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(m, [np.round((np.array(P, np.float64)-(j['x0'], j['y0']))*k*16).astype(np.int32)], 255, cv2.LINE_AA, 4); im = doldur(im, m.astype(f32)/255, t.get('esik', .30))
        cv2.imwrite(f'{KLASOR}/sE_y_{no}.png', im); json.dump({q: j[q] for q in ('olcek', 'x0', 'y0', 'mil')}, open(f'{KLASOR}/sE_y_{no}.json', 'w')); print(no, im.shape)
# ---------- ifade
B3 = lambda *q: np.array(q, f32)
CIZ, GRI = B3(.105, .078, .095), B3(.47, .415, .445)                          # levhanın çizgi kahvesi, gölge grisi
def serit_(P, W):
    P = np.asarray(P, np.float64); d = np.gradient(P, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); n = np.stack([-d[:, 1], d[:, 0]], 1)*(np.broadcast_to(np.asarray(W, np.float64), (len(P),))/2)[:, None]; return np.vstack([P+n, (P-n)[::-1]])
_u = np.linspace(-.5, .5, 25); _b = np.cos(_u*math.pi)**.8; _inc = np.interp(_u, (-.5, -.3, .05, .34, .5), (.30, .85, 1., .9, .22)); ara = lambda n, *q: np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(q)), q)
def ciz_yuz(R, E, p, k, t, f):
    """R,E: başın o düzeydeki kopyası (önçarpımlı). Sıra: çene bükülür, yumuşak gölgeler, göz, kaş, ağız. Her leke gölgeli, her çizgi fırça gibi düzensiz."""
    yon = t['yon']; ag = float(np.clip(f['ag'], 0, 1)); gul = f['gul']; g_ = max(0., gul); prof = isinstance(t['agiz'][0], tuple); th = float(sum(ord(c) for c in t['p']))
    if prof: (fx, fy), (kx, ky) = t['agiz']; mw = math.hypot(kx-fx, ky-fy)*1.55; mc = (fx+kx)/2, (fy+ky)/2; ma = math.atan2(ky-fy, kx-fx) if kx > fx else math.atan2(fy-ky, fx-kx)
    else: mx, my, mw, ma = t['agiz']; mc = (mx, my)
    cx, cy = t['cene']; D = ag*mw*(.50 if not prof else .46)
    if D > .15:                                          # çene iner
        ya = np.array((math.cos(ma), math.sin(ma))); dik = np.array((-ya[1], ya[0])); den = max(6., abs((cx-mc[0])*dik[0]+(cy-mc[1])*dik[1]))
        def alan(X, Y):
            u = (X-mc[0])*ya[0]+(Y-mc[1])*ya[1]; v = (X-mc[0])*dik[0]+(Y-mc[1])*dik[1]; q = portre.yum(v, -.02*mw, .30*mw+D*.9)*(1-portre.yum(v, den*1.02, den*1.75+D))*np.exp(-(u/(mw*1.25))**2); return D*q*dik[0], D*q*dik[1]
        r = mw*2.6+den*2; portre.buk(R, E, p, k, (mc[0]-r, mc[1]-mw*.6, mc[0]+r, max(cy, mc[1])+den+D+6), alan)
    G = t['goz']; X_ = [g[0] for g in G]+[mc[0]]; Y_ = [g[1] for g in G]+[mc[1]]; pay = max(g[2] for g in G)*1.15+mw*.55; x0, y0, x1, y1 = min(X_)-pay, min(Y_)-pay, max(X_)+pay, max(max(Y_)+pay, mc[1]+mw*1.5)
    a, b, c, d = max(0, int((x0-p.x0)*k)), max(0, int((y0-p.y0)*k)), min(R.shape[1], int((x1-p.x0)*k)+1), min(R.shape[0], int((y1-p.y0)*k)+1); w, h = c-a, d-b
    if w < 4 or h < 4: return
    us = 4 if k < 1.2 else 3 if k < 3 else 2; f_ = R[b:d, a:c]; o = f_[..., 3:]/255; e = E[b:d, a:c]; g = portre.tane(h, w, round(k, 3), int(th) % 50); px = lambda P: np.round((((np.asarray(P, np.float64)-(p.x0, p.y0))*k-(a, b))*us-.5)*16).astype(np.int32); yy_, xx_ = np.mgrid[0:h, 0:w].astype(f32); WX, WY = (xx_+.5)/k+a/k+p.x0, (yy_+.5)/k+b/k+p.y0
    def M(P, yum_=0., kes=None):                         # çokgen -> 0..1 maske; yum_: yumuşaklık (birim)
        m = np.zeros((h*us, w*us), np.uint8); cv2.fillPoly(m, [px(P)], 255, cv2.LINE_8, 4); m = cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA).astype(f32)*f32(1/255)
        if yum_*k > .3: m = cv2.GaussianBlur(m, (0, 0), yum_*k)
        return m if kes is None else m*kes
    def sur(m, renk, al=1.): m = (m*al)[..., None]; f_[..., :3] *= 1-m; f_[..., :3] += np.asarray(renk, f32)*255*m*o; e[...] = e*(1-m); e[..., 1:] += m*127.5
    def firca(P, W, al=.95, renk=CIZ, yum_=.16):         # mürekkep: kalınlığı titrer, yoğunluğu tane tane değişir
        n = len(P); W = np.maximum(np.broadcast_to(np.asarray(W, np.float64), (n,))*(1+.16*np.sin(np.arange(n)*.9+th)+.10*np.sin(np.arange(n)*2.3+th*2)), en_az*(1. if renk is CIZ else .62)); sur(M(serit_(P, W), yum_)*np.clip(1.02+.10*g, 0, 1), renk, al)
    en_az = 1.15/k; kucuk = float(np.clip((2.2-k)/1.4, 0, 1))      # küçük boyda çizgi kaybolmasın
    # ---- gözler
    for i, (ex, ey, ew, ea) in enumerate(G):
        e1, e2 = np.array((math.cos(ea), math.sin(ea))), np.array((-math.sin(ea), math.cos(ea))); L = lambda u, v: np.array((ex, ey))+ew*(np.multiply.outer(np.atleast_1d(u), e1)+np.multiply.outer(np.atleast_1d(v), e2)); ac, mut = f['ac'], float(np.clip(f['mut'], 0, 1)); hu, hl = .34*ac, .185*ac; s = 1 if i == 0 else -1; dis = -yon*s       # dis: gözün dış köşesinin yönü
        kay = .035*_u*dis*2; kp = .10*_b; gz = .09-.27*_b+.05*(_u*dis*2); ust = (-hu*_b+kay)*(1-mut)+gz*mut; alt = (hl*_b+kay)*(1-mut)+gz*mut
        if ac < .12 and mut < .5: ust = alt = kp
        U, A_ = L(_u, ust), L(_u, alt); acik = float((alt-ust).max()); kv = ust-.15-.05*min(1.2, ac)-.03*mut; vL = ((WY-ey)*e1[0]-(WX-ex)*e1[1])/ew; uL = ((WX-ex)*e1[0]+(WY-ey)*e1[1])/ew
        KV = L(_u*1.04, kv); sur(M(np.vstack([L(_u*1.15, kv-.13*_b), U[::-1]]), .09*ew), GRI, .42*(1-.3*mut)); sur(M(np.vstack([KV[3:-3], U[::-1][3:-3]]), .05*ew), B3(.86, .84, .85), .55)      # göz çukuru gölgesi, kapağın ışığı
        sur(M(serit_(L(_u, alt+.13+.05*mut), ew*.13*_inc), .07*ew), GRI, .34+.18*mut)                # göz altı
        if acik > .06:
            O = M(np.vstack([U, A_[::-1]])); gl = np.clip(1-(vL-np.interp(uL, _u, ust))/(.17+.02*ac), 0, 1)**1.3; ks = np.clip((np.abs(uL)-.26)/.26, 0, 1)**1.6; sur(O, (B3(.875, .855, .865)*(1-.46*gl-.34*ks)[..., None])*(1+.03*g)[..., None])
            r = ew*(.205-.012*max(0., ac-1)); q = L(f['bx']*.235, f['by']*.12*min(1, ac)-.035*ac)[0]; tt = np.linspace(0, 2*math.pi, 34); C_ = np.stack([np.cos(tt), np.sin(tt)], 1); rr = np.sqrt((WX-q[0])**2+(WY-q[1])**2)/r; sur(M(q+r*C_, .10)*O, (B3(.085, .060, .078)+(B3(.23, .165, .20)-B3(.085, .060, .078))*(np.clip((rr-.42)/.3, 0, 1)*np.clip((1.05-rr)/.3, 0, 1)*np.clip(.5+(WY-q[1])/r, 0, 1))[..., None])*(1-.35*gl)[..., None], .96)
            sur(M(q+(-.30*r, -.36*r)+.23*r*C_, .06)*O, B3(.93, .92, .93), .92); firca(A_, ew*.050*_inc, .72, B3(.26, .20, .235))
        firca(U, ew*(.100+.015*mut+.03*kucuk)*_inc)
        if mut < .75: firca(KV[3:-3], ew*.042*_inc[3:-3], .74*(1-mut), B3(.24, .19, .22))
        if mut > .4 and i == 0:
            for v0, v1 in ((-.10, -.24), (.05, .02), (.19, .30)): firca(L(np.linspace(.57, .80, 6)*dis, np.linspace(v0, v1, 6)), ew*.040*ara(6, .6, 1, .4), .62*(mut-.4)/.6, B3(.30, .24, .28))      # göz kuyruğu
    # ---- kaşlar
    for i, P in enumerate(t['kas']):
        ew, ea = G[min(i, len(G)-1)][2:4]; up = np.array((math.sin(ea), -math.cos(ea))); Q = np.asarray(P, np.float64); n = len(Q); ic_ = np.linspace(0, 1, n) if i == 0 else np.linspace(1, 0, n); Q = portre.egri(Q+np.outer(ew*(.20*f['kas']+.24*f['ic']*(ic_-.35)), up), 24); firca(Q, ew*(.085+.02*kucuk)*ara(24, .25, .9, 1., .8, .25), .93)
        if f['kas'] > .4 and i == 0 and k > 1.4: firca(Q[5:-4]+up*ew*.24, ew*.032*ara(15, .3, 1, .3), .40*(f['kas']-.4)/.6, B3(.38, .32, .36))      # alın kırışığı
    # ---- ağız
    e1, e2 = np.array((math.cos(ma), math.sin(ma))), np.array((-math.sin(ma), math.cos(ma))); L = lambda u, v: np.array(mc)+mw*(np.multiply.outer(np.atleast_1d(u), e1)+np.multiply.outer(np.atleast_1d(v), e2)); IC0, IC1, DIL, DIS_, DUD = B3(.060, .042, .066), B3(.135, .095, .215), B3(.255, .215, .43), B3(.645, .640, .665), B3(.60, .555, .68)
    if not prof:
        u = _u*(1+.30*g_*(.55+.45*ag)-.30*max(0., ag-.1)*(gul < 0))*(1-.16*yon*_u); ko = 4*_u*_u; U = -.24*gul*(ko**1.4-.22)-.045*np.cos(_u*3*math.pi)*(1-ag)-.06*ag*_b; A_ = U+(.70 if gul >= 0 else .95)*ag*np.cos(_u*math.pi)**(.62 if gul >= 0 else .8); up_, dn_ = L(u, U), L(u, A_)
        sur(M(serit_(L(u, A_+.24+.04*ag)[4:-4], mw*.16*_inc[4:-4]), .07*mw), GRI, .46); vL = ((WY-mc[1])*e1[0]-(WX-mc[0])*e1[1])/mw; uL = ((WX-mc[0])*e1[0]+(WY-mc[1])*e1[1])/mw
        if ag > .06:
            sur(M(np.vstack([L(u, A_-.02)[2:-2], L(u, A_+.13*_b)[2:-2][::-1]]), .03*mw), DUD, .85); O = M(np.vstack([up_, dn_[::-1]])); v = np.clip((vL-np.interp(uL, u, U))/max(.1, .70*ag), 0, 1); sur(O, (IC0+(IC1-IC0)*portre.yum(v, .35, 1.)[..., None])*(1+.10*g)[..., None]); sur(M(np.vstack([L(u*.80, A_-.27*ag*_b), dn_[::-1]]), .035*mw)*O, DIL*(1+.08*g)[..., None], .80)
            if gul > .2 and ag > .2: di = M(np.vstack([up_[2:-2], L(u, U+(.07+.09*ag)*_b)[2:-2][::-1]]), .015*mw)*O; sur(di, DIS_*(1-.35*np.clip(np.abs(uL)*1.7, 0, 1))[..., None], .92); [firca(L([x_, x_*1.01], [float(np.interp(x_, u, U)), float(np.interp(x_, u, U))+(.06+.08*ag)]), mw*.016, .42, B3(.30, .26, .32), .05) for x_ in ((-.24, -.12, 0., .12, .24) if k > 1.4 else ())]
            firca(dn_, mw*.040*_inc, .80, B3(.17, .125, .16))
        firca(up_, mw*(.078+.02*kucuk)*_inc)
        if g_ > .25:
            for s in (-1, 1):
                Q = portre.egri(L(np.array([.50, .69, .72])*s*(1+.08*ag), np.array([-.60, -.33, .02+.10*ag])), 14); sur(M(serit_(Q, mw*.15*ara(14, .3, 1, .4)), .06*mw), GRI, .42*g_)
                if not t.get('sakal'): firca(Q, mw*.040*ara(14, .3, 1, .4), .62*g_, B3(.27, .21, .25))
    else:                                                # yandan: köşeden öne açılan kama
        s = 1 if kx > fx else -1; n = 16; v = np.linspace(0, 1, n); X0 = np.array((fx, fy)); X1 = np.array((kx, ky))+np.array((s*2.2*g_, -2.6*g_)); up_ = X0+np.outer(v, X1-X0)-np.outer(np.sin(v*math.pi)*.5, e2); dn_ = up_+np.outer((1-v)**.8*D*1.05, e2)
        if ag > .06:
            O = M(np.vstack([up_, dn_[::-1]])); sur(O, IC0*(1+.10*g)[..., None]); sur(M(np.vstack([dn_-np.outer((1-v)**.9*D*.38, e2), dn_[::-1]]), .25)*O, DIL, .8)
            if gul > .2: sur(M(np.vstack([up_, (up_+np.outer((1-v)**.6*D*.20, e2))[::-1]]), .12)*O, DIS_, .9)
            firca(dn_, mw*.042, .80, B3(.17, .125, .16))
        firca(up_, mw*.075*ara(n, .8, 1, .9, .5))
        if g_ > .25: q = X1+np.array((s*1.2, 0)); Q = portre.egri(np.stack([q+(s*1.0, -4.), q+(s*2.6, 0), q+(s*1.6, 4.+D*.5)]), 12); sur(M(serit_(Q, mw*.14), .06*mw), GRI, .4*g_); firca(Q, mw*.040*ara(12, .4, 1, .4), .62*g_, B3(.27, .21, .25))
@functools.lru_cache(420)
def _yuz(no, i, anahtar):
    t = T[no]; p = parca('sE_y_'+no); k, R, E = p.d[i]; R, E = R.astype(f32), E.astype(f32); ciz_yuz(R, E, p, k, t, dict(zip(DUZ, [v/20 for v in anahtar]))); return portre.Gecici(p, (k, np.clip(R+.5, 0, 255).astype(np.uint8), np.clip(E+.5, 0, 255).astype(np.uint8)))
def yuz(no, f, q):
    """q: ekrandaki px/birim (gerçek kare: kam[2]*S*sc). İfade 1/20 adıma yuvarlanır ve saklanır."""
    p = parca('sE_y_'+no); i = 0
    for n, c in enumerate(p.d):
        if c[0] >= q*.98: i = n
    return _yuz(no, i, tuple(int(round(f[a]*20)) for a in DUZ))
if __name__ == '__main__':
    if sys.argv[1] == 'temizle': temizle(sys.argv[2:])
    elif sys.argv[1] == 'sayfa':
        b = int(sys.argv[3]) if len(sys.argv) > 3 else 230; nolar = sys.argv[4:] or list(T); S_ = []
        for no in nolar:
            p = parca('sE_y_'+no); sa = []
            for ad in ('ham', 'duz', 'gul', 'kahkaha', 'alay', 'sus', 'irkil', 'merak'):
                z = (b-10)/max(p.en, p.boy); c = parca(T[no]['p']) if ad == 'ham' else yuz(no, {**IF[ad], 'bx': .6*T[no]['yon'] if ad in ('sus', 'merak') else 0.}, z); d_ = c.d[0]
                for q_ in c.d:
                    if q_[0] >= z*.98: d_ = q_
                k, R, _ = d_; m = z/k; r = cv2.warpAffine(R, np.float32([[m, 0, (b-p.en*z)/2], [0, m, (b-p.boy*z)/2]]), (b, b), flags=cv2.INTER_AREA).astype(f32); Z = np.full((b, b, 3), 58, f32); Z = Z*(1-r[..., 3:]/255)+r[..., :3]; Z = np.clip(Z, 0, 255).astype(np.uint8).copy(); cv2.putText(Z, f'{no} {ad}', (4, 14), 0, .42, (0, 255, 255), 1, cv2.LINE_AA); sa.append(Z)
            S_.append(np.hstack(sa))
        cv2.imwrite(sys.argv[2], np.vstack(S_), [1, 90])
