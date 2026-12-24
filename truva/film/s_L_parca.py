"""L sahnesinin kendi parçaları: python s_L_parca.py [asil ortu harf]   -> ../parca/sL_*.png/.json
  asil   altın çizgiyle Akhilleus: profilden, sorguçlu miğfer, uzun mızrak. Kaynak: Francesco Fontebasso, 1744 (Met 335356, kamu malı); mızrak bizim çizimimiz
  harf   levhadaki SVNON'un beş harfi, altın (sL_harf_0..4)
  ortu   164v_z'de surun dibindeki molozu örten çimen (duvar yıkılmadan önce tuğla yerde durmasın)"""
import sys, json, math, numpy as np, cv2
f32 = np.float32
ASIL = [(2740, 962), (2772, 966), (2800, 980), (2820, 1002), (2834, 1030), (2856, 1062), (2864, 1092), (2868, 1122), (2858, 1150), (2840, 1172), (2852, 1192), (2884, 1212), (2914, 1238), (2927, 1290), (2918, 1332), (2902, 1372), (2884, 1420), (2882, 1490), (2858, 1500), (2846, 1512), (2838, 1540), (2848, 1590), (2850, 1640), (2858, 1700), (2862, 1780), (2860, 1870), (2854, 1960), (2834, 1974), (2796, 1984), (2800, 2060), (2806, 2150), (2802, 2230), (2792, 2300), (2806, 2370), (2838, 2420), (2846, 2462), (2790, 2466), (2706, 2446), (2690, 2414), (2722, 2400), (2754, 2380), (2744, 2336), (2722, 2300), (2702, 2262), (2700, 2310), (2668, 2368), (2642, 2400), (2642, 2444), (2662, 2486), (2664, 2514), (2646, 2538), (2602, 2556), (2560, 2542), (2554, 2520), (2574, 2490), (2570, 2430), (2578, 2370), (2588, 2300), (2584, 2260), (2600, 2210), (2598, 2160), (2612, 2110), (2614, 2050), (2606, 1990), (2600, 1962), (2566, 1964), (2530, 1948), (2526, 1880), (2532, 1780), (2536, 1700), (2542, 1620), (2546, 1580), (2560, 1546),
        (2500, 1520), (2450, 1524), (2424, 1536), (2410, 1548), (2380, 1546), (2362, 1530), (2356, 1512), (2330, 1512), (2306, 1508), (2308, 1498), (2340, 1480), (2372, 1470), (2384, 1458), (2364, 1440), (2362, 1428), (2384, 1444), (2430, 1450), (2500, 1460), (2580, 1456), (2620, 1450), (2690, 1436), (2650, 1396), (2618, 1354), (2594, 1312), (2592, 1270), (2610, 1238), (2650, 1204), (2672, 1196), (2646, 1190), (2634, 1168), (2628, 1156), (2616, 1140), (2622, 1118), (2612, 1102), (2584, 1116), (2572, 1108), (2580, 1090), (2604, 1072), (2618, 1050), (2634, 1020), (2664, 1000), (2690, 990), (2714, 972)]
SORGUC = ([(2674, 996), (2708, 970), (2756, 960), (2804, 980), (2836, 1022), (2856, 1072), (2868, 1124), (2888, 1184), (2952, 1290)], [(2640, 962), (2660, 890), (2718, 836), (2800, 820), (2880, 850), (2938, 926), (2966, 1024), (2978, 1130), (2952, 1290)])      # iç (kaska oturan) ve dış kenar
def asil():
    """altın Akhilleus: profilden, sorguçlu miğfer, zırh, uzanan kolda uzun mızrak; sola atılır. Kaynak: Francesco Fontebasso, Polyksena'nın kurban edilmesi, 1744 (Met 335356, kamu malı); mızrağı biz çizdik"""
    from masal_arac import Tuval, kaydet; from masal_yap import figur
    m = 1.; X0, Y0, X1, Y1 = 2220, 800, 3000, 2600; ink, ort = figur('insan/rahip_kurban_polyxena_met335356.jpg', (X0, Y0, X1, Y1), ASIL, m=m, acik=.66, koyu=.36, pen=300, oturma=7, kont=3.4, yum_=1.6); 
    boy = 760.; sc = boy/ink.shape[0]; uz = 600.; en = ink.shape[1]*sc+uz*sc+20; sol = uz*sc+10; q = lambda x, y: ((x-X0)*sc+sol, (y-Y0)*sc+10)
    tv = Tuval(en, boy+20, 2.4); tv.koy(ink, sol, 10, sc, ort=ort); G = cv2.warpAffine(ort.astype(f32), tv.M, (tv.w, tv.h)); M_ = Tuval(en, boy+20, 2.4)                                        # mızrak ayrı katman: bedenin ve elin arkasından geçer
    a, b = np.array(q(1700, 1648)), np.array(q(3006, 1306)); d = (a-b)/np.linalg.norm(a-b); n = np.array((-d[1], d[0])); r = lambda t, u: tuple(a-d*t+n*u)
    sap = [r(64, 0), r(300, .4), tuple(b)]; M_.cizgi(sap, 7.2, uc=(1, 1)); M_.cizgi([r(60, .6), r(560, .8)], 1.5, uc=(.3, .3)); uc = [r(0, 0), r(16, 5.4), r(38, 9.2), r(56, 5.2), r(66, 3.4), r(66, -3.4), r(56, -5.2), r(38, -9.2), r(16, -5.4), r(0, 0)]; M_.dolu(uc); T = M_.o.copy(); M_.o[:] = 0
    cv2.fillPoly(M_.q, [np.round(np.array(uc)*M_.k*M_.SS*16).astype(np.int32)], 210, cv2.LINE_AA, 4)
    for i in range(len(uc)-1): M_.cizgi([uc[i], uc[i+1]], 2.6, uc=(1, 1))
    from motor import egri
    A_, B_ = [egri(np.array([q(*v) for v in L]), 200) for L in SORGUC]; i = np.linspace(0, len(A_)-1, 47).astype(int)[:-1]; S_ = Tuval(en, boy+20, 2.4)                              # at kılı sorguç: yay yay teller
    for j, e in enumerate(i): f = min(len(B_)-1, e+4); m_ = (A_[e]+B_[f])/2+np.array((3.4+(j % 3), -1.6)); S_.cizgi(egri(np.array([A_[e], m_, B_[f]]), 24), [2.1, 1.9, .8], uc=(1, .3))
    S_.cizgi(B_, 1.5, uc=(.6, .6)); S_.cizgi(A_[:150], 3.4, uc=(1, .4)); S_.dolu(np.vstack([A_, B_[::-1]]))
    M_.cizgi([r(6, 0), r(62, 0)], 2., uc=(.4, 1)); M_.cizgi([r(62, -4.4), r(62, 4.4)], 3., uc=(1, 1)); M_.cizgi([r(70, -4.2), r(70, 4.2)], 2.4, uc=(1, 1)); M_.dolu([r(40, 3.8), r(40, -3.8), tuple(b-n*3.8), tuple(b+n*3.8)]); O2 = np.maximum(M_.o, T)
    el = cv2.dilate(G, np.ones((5, 5))); k2 = cv2.resize(el, (tv.q.shape[1], tv.q.shape[0]), interpolation=cv2.INTER_LINEAR); k3 = cv2.resize(S_.o.astype(f32)/255, (tv.q.shape[1], tv.q.shape[0]), interpolation=cv2.INTER_LINEAR); tv.q = np.maximum(tv.q, (np.maximum(M_.q*(1-np.clip(k3, 0, 1)), S_.q)*(1-np.clip(k2, 0, 1))).astype(np.uint8)); tv.o = np.maximum(np.maximum((G*255).clip(0, 255).astype(np.uint8), O2), S_.o)
    kaydet('sL_asil', tv, q(2600, 2540), tuple(a), 0, 0, mil=q(2620, 2500), koyuluk=.30); return tv
MOLOZ = [(508, 600), (531, 606), (580, 622), (626, 642), (668, 664), (706, 686), (744, 702), (764, 706), (766, 742), (778, 768), (772, 800), (738, 790), (700, 762), (662, 742), (636, 726), (596, 716), (548, 704), (520, 690), (506, 640)]
def ortu():
    from motor import levha, KLASOR
    P = [d for d in levha('164v_z').d if d[0] == 4][0]; k, ox, oy, A = P[:4]; x0, y0, x1, y1 = 496, 590, 812, 806; al = lambda dx, dy: np.asarray(A[int((y0+dy-oy)*k):int((y1+dy-oy)*k), int((x0+dx-ox)*k):int((x1+dx-ox)*k)]).astype(f32)
    def cok(Q, yum): m = np.zeros((int((y1-y0)*k), int((x1-x0)*k)), np.uint8); cv2.fillPoly(m, [np.round((np.array(Q, np.float64)-(x0, y0))*k*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(m, (0, 0), yum*k).astype(f32)/255
    C = al(-96, 118); m = cok(MOLOZ, 2.2)
    K2 = [(764, 700), (806, 700), (806, 744), (800, 792), (774, 792), (770, 770), (764, 742)]; m2 = cok(K2, 1.1)[..., None]; D = al(40, -14); C = C*(1-m2)+D*m2; m = np.maximum(m, m2[..., 0])           # kulenin dibi: kendi taramasından
    cv2.imwrite(f'{KLASOR}/sL_ortu.png', np.dstack([C, m*255]).clip(0, 255).astype(np.uint8)); json.dump(dict(olcek=k, x0=x0, y0=y0, mil=[650, 700]), open(f'{KLASOR}/sL_ortu.json', 'w')); print('sL_ortu', C.shape)
HARF = [(1160, 1758, 1200, 1794), (1188, 1732, 1222, 1770), (1226, 1705, 1278, 1756), (1271, 1690, 1308, 1730), (1308, 1666, 1360, 1714)]      # S V N O N: harflerin kutusu (levha birimi)
def harf():
    """adın beş harfi tek tek, altın: "Si-non"da sırayla tutuşur (altındaki siyah harfe birebir oturur)"""
    from motor import KLASOR
    im = cv2.imread(f'{KLASOR}/l_serit_svnon.png', -1); j = json.load(open(f'{KLASOR}/l_serit_svnon.json')); k, X, Y = j['olcek'], j['x0'], j['y0']; L = im[..., :3].astype(f32).mean(2); al = np.clip((118-L)/50, 0, 1)*(im[..., 3] > 200); al = cv2.erode(al, np.ones((3, 3))); al = cv2.GaussianBlur(cv2.dilate(al, np.ones((5, 5))), (0, 0), 1.2)
    kn = cv2.distanceTransform((im[..., 3] > 128).astype(np.uint8), cv2.DIST_L2, 5) > 16; al = al*kn                    # şeridin siyah dış çizgisi girmesin
    n, e, st, _ = cv2.connectedComponentsWithStats((al > .5).astype(np.uint8)); al = al*(np.isin(e, [i for i in range(1, n) if st[i, 4] > 900]) | (cv2.dilate(np.isin(e, [i for i in range(1, n) if st[i, 4] > 900]).astype(np.uint8), np.ones((7, 7))) > 0))
    for i, (x0, y0, x1, y1) in enumerate(HARF):
        P = {1: [(1188, 1736), (1222, 1728), (1222, 1772), (1204, 1770), (1186, 1752)], 0: [(1160, 1752), (1190, 1752), (1200, 1768), (1204, 1796), (1160, 1800)]}.get(i, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]); m = np.zeros(al.shape, np.uint8); cv2.fillPoly(m, [np.round((np.array(P, np.float64)-(X, Y))*k).astype(np.int32)], 255); a = al*(m > 0); ys, xs = np.where(a > .02); a0, b0, a1, b1 = xs.min(), ys.min(), xs.max()+1, ys.max()+1; q = a[b0:b1, a0:a1]; C = np.zeros(q.shape+(3,), f32)+np.array((70, 168, 238), f32); cv2.imwrite(f'{KLASOR}/sL_harf_{i}.png', np.dstack([C, q*255]).astype(np.uint8)); json.dump(dict(olcek=k, x0=X+a0/k, y0=Y+b0/k, mil=[X+(a0+a1)/2/k, Y+(b0+b1)/2/k]), open(f'{KLASOR}/sL_harf_{i}.json', 'w'))
    print('sL_harf 0-4')
def ot():
    """surun dibindeki ot, çiçek ve toprak bandı: duvarın çaprazlama düz kesilmiş alt kenarını örter"""
    from motor import KLASOR, cizgi
    import motor as M
    k = 4; x0, y0, x1, y1 = 505, 575, 800, 745; h, w = int((y1-y0)*k), int((x1-x0)*k); C = np.zeros((h, w, 3), f32)+np.array((.055, .085, .060), f32); al = np.zeros((h, w), f32); r = np.random.default_rng(12); KEN = np.array([(500, 604), (531, 610), (580, 626), (626, 646), (668, 668), (706, 690), (744, 706), (776, 712), (806, 716)], float); yk = lambda x: float(np.interp(x, KEN[:, 0], KEN[:, 1])); X = np.arange(w)/k+x0; ye = np.interp(X, KEN[:, 0], KEN[:, 1]); yy = np.arange(h)[:, None]/k+y0; n = cv2.resize(cv2.GaussianBlur(r.normal(size=(12, 60)).astype(f32), (0, 0), 1.), (w, h), interpolation=cv2.INTER_CUBIC)
    al = np.clip(1-np.abs(yy-ye[None]-2-2.4*n)/(6.5+2.*n), 0, 1)**.6*.96; al = al.astype(f32); C *= (1+.30*n)[..., None]
    def yaprak(P, kl, renk, a=1.): q = (np.asarray(P, float)-(x0, y0))*k; m = np.zeros((h, w), np.uint8); T = np.gradient(q, axis=0); T /= np.maximum(np.linalg.norm(T, axis=1, keepdims=True), 1e-6); N = np.stack([-T[:, 1], T[:, 0]], 1)*(np.linspace(1, .12, len(q))*kl*k/2)[:, None]; cv2.fillPoly(m, [np.round(np.vstack([q+N, (q-N)[::-1]])*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(f32)[..., None]/255*a; C[:] = C*(1-m)+np.asarray(renk, f32)*m; al[:] = np.maximum(al, m[..., 0])
    for i in range(86):                                    # öbek öbek ot: önce koyu, üstüne altın teller
        x = r.uniform(512, 796); y = yk(x)+r.uniform(1, 9); b = r.uniform(9, 21)
        for j in range(int(r.integers(4, 8))): a = r.uniform(-.75, .75); u = np.linspace(0, 1, 9); P = np.stack([x+(j-3)*1.1+b*(a*u+.35*a*u*u), y-b*r.uniform(.7, 1.1)*(u-.22*abs(a)*u*u)], 1); yaprak(P, 2.1, (.045, .075, .050)); yaprak(P, .95, np.array((.20, .46, .60))*r.uniform(.45, 1.1), .95)
    for i, x in enumerate((519, 541, 547, 588, 596, 604, 641, 672, 679, 716, 752, 761, 788)):      # çiçekler: levhanın çayırındaki mavi ve ak çiçekler, öbek öbek
        y = yk(x)-r.uniform(1, 17); c = ((.62, .22, .10), (.86, .84, .86))[int(r.random() < .38)]; R_ = r.uniform(2.1, 4.1)
        yaprak(np.array([(x, y+15), (x+.8, y+7), (x, y)]), 1.2, (.05, .09, .06))
        for a in np.arange(5)*2*math.pi/5+r.uniform(0, 1): m = np.zeros((h, w), np.uint8); q = ((x+R_*math.cos(a)-x0)*k, (y+R_*math.sin(a)-y0)*k); cv2.circle(m, (int(q[0]*16), int(q[1]*16)), int(R_*.74*k*16), 255, -1, cv2.LINE_AA, 4); d = cv2.dilate(m, np.ones((3, 3))).astype(f32)[..., None]/255; C[:] = C*(1-d)+np.array((.05, .04, .05), f32)*d; m = m.astype(f32)[..., None]/255; C[:] = C*(1-m)+np.array(c, f32)*m; al[:] = np.maximum(al, d[..., 0])
        m = np.zeros((h, w), np.uint8); cv2.circle(m, (int((x-x0)*k*16), int((y-y0)*k*16)), int(R_*.52*k*16), 255, -1, cv2.LINE_AA, 4); m = m.astype(f32)[..., None]/255; C[:] = C*(1-m)+np.array((.22, .58, .78), f32)*m
    cv2.imwrite(f'{KLASOR}/sL_ot.png', (np.dstack([C, al])*255).clip(0, 255).astype(np.uint8)); json.dump(dict(olcek=k, x0=x0, y0=y0, mil=[650, 700]), open(f'{KLASOR}/sL_ot.json', 'w')); print('sL_ot', C.shape)
def rahip():
    """rahibin başı: şapkadaki kırmızı top (saplı yuvarlaklarıyla mikroba benziyordu) yerine taç yapraklı altın çiçek, ortası mavi taş"""
    import portre_serit as PS
    from portre_serit import R, bula, gurultu, puruz
    from motor import KLASOR
    im = cv2.imread(f'{KLASOR}/p_laokoon_bas.png', -1); j = json.load(open(f'{KLASOR}/p_laokoon_bas.json')); cx, cy = 2972.6, 2102.6; P = PS.Bos(cx-24, cy-24, cx+24, cy+24, 8); T = P.T; P.taban(); a = np.arctan2(P.Y-cy, P.X-cx); d = np.hypot(P.X-cx, P.Y-cy); M = np.zeros((P.h, P.w), f32); n = 9; kon = np.zeros_like(M)
    for i in range(n):                                     # dokuz taç yaprağı: birbirine değen, dışa doğru genişleyen
        th = i*2*math.pi/n+.2; ux, uy = math.cos(th), math.sin(th); u, v = (P.X-cx)*ux+(P.Y-cy)*uy, -(P.X-cx)*uy+(P.Y-cy)*ux; e = 1-np.sqrt(((u-12.6)/8.4)**2+(v/6.1)**2); y = np.clip(e*5.5*8*.6+.5, 0, 1); C = R(.36, .60, .74)*(.62+.50*np.clip(e*1.9, 0, 1)+.10*gurultu(P.h, P.w, 9, i))[..., None]; T.sur(np.clip((e*5.5+1.3)*8*.6+.5, 0, 1), R(.09, .075, .10)); T.sur(y, np.clip(C, 0, 1)); orta = np.clip(1-np.abs(v)/.55, 0, 1)*np.clip((u-6)/3, 0, 1)*np.clip((16.5-u)/3, 0, 1); T.sur(orta*y, R(.10, .17, .26), .75); M = np.maximum(M, np.clip((e*5.5+1.3)*8*.6+.5, 0, 1))
    T.sur(np.clip((9.4-d)*8*.6+.5, 0, 1), R(.09, .06, .08)); T.sur(np.clip((8.2-d)*8*.6+.5, 0, 1), np.clip(R(.62, .27, .07)*(1.05-.55*(d/8.2)**2+.55*np.exp(-((P.X-cx+2.4)**2+(P.Y-cy+2.8)**2)/5.)+.10*gurultu(P.h, P.w, 12, 3))[..., None], 0, 1)); T.sur(np.exp(-(((P.X-cx+2.7)/1.7)**2+((P.Y-cy+3.4)/1.)**2)), R(.96, .90, .82), .8); M = np.maximum(M, np.clip((9.4-d)*8*.6+.5, 0, 1)); C, _ = P.dokusu(5, .5)
    k = j['olcek']; ox, oy = int(round((cx-24-j['x0'])*k)), int(round((cy-24-j['y0'])*k)); h, w = M.shape; pay = max(0, -ox, -oy)+4; g = cv2.copyMakeBorder(im, pay, pay, pay, pay, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)); ox += pay; oy += pay; s = g[oy:oy+h, ox:ox+w].astype(f32); esk = np.hypot(P.X-cx, P.Y-cy) < 23.5; b, gr, r_ = s[..., 0], s[..., 1], s[..., 2]
    kir = (esk & (s[..., 3] > 10) & ((r_ > 1.35*gr+18) | (np.hypot(P.X-cx, P.Y-cy) < 19))).astype(np.uint8); kir = cv2.dilate(kir, np.ones((9, 9), np.uint8))*(s[..., 3] > 10).astype(np.uint8)        # eski süsün yeri: yeşil şapkanın dokusuyla dolar, dışına taşan kısmı silinir
    yes = np.array((42., 60., 34.)); sap = cv2.resize(cv2.GaussianBlur(np.random.default_rng(4).normal(size=(h//5+2, w//5+2)).astype(f32), (0, 0), 1), (w, h)); D = yes*(1+.10*sap)[..., None]; q = (cv2.GaussianBlur(kir.astype(f32), (0, 0), 3)*kir)[..., None]; s[..., :3] = s[..., :3]*(1-q)+D*q
    sapka = np.zeros((h, w), np.uint8); cv2.fillPoly(sapka, [np.round((np.array([(2974, 2060), (3010, 2060), (3010, 2135), (2946, 2135), (2952, 2118), (2966, 2108), (2972, 2092)])-(cx-24, cy-24))*k).astype(np.int32)], 1); dis = (esk & (sapka == 0)).astype(f32); s[..., 3] *= 1-cv2.GaussianBlur(dis, (0, 0), 2)*(dis > 0)
    m = M[..., None]; s[..., :3] = s[..., :3]*(1-m)+C*255*m; s[..., 3] = np.maximum(s[..., 3], M*255); g[oy:oy+h, ox:ox+w] = s.clip(0, 255).astype(np.uint8); cv2.imwrite(f'{KLASOR}/sL_rahip_bas.png', g, [cv2.IMWRITE_PNG_COMPRESSION, 7]); json.dump(dict(j, x0=j['x0']-pay/k, y0=j['y0']-pay/k), open(f'{KLASOR}/sL_rahip_bas.json', 'w')); print('sL_rahip_bas', g.shape)
if __name__ == '__main__': [globals()[a]() for a in (sys.argv[1:] or ('asil', 'ortu', 'ot', 'harf', 'rahip'))]
