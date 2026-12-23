"""Gerçek levhadan tam boy kesikler (4x): l_sinon, l_sinon_govde, l_sinon_bas, l_bekci, l_priamos(+govde,bas), l_laokoon(+govde,bas), l_laokoon_kol, l_laokoon_kol_bos.
Parlaklık levhanın 4x düzeyinden, renk kayması düzeltilmiş ham pikselden; kenar elle izlendi, dışına koyu mine çizgisi eklenir.
python portre_kes.py sinon|bekci|priamos|laokoon"""
import sys, time
from portre_boya import *
from portre_kur import seri
from motor import levha
O = f'{VERI}/portre_is/'
class Kesim:
    def __init__(s, x0, y0, x1, y1, k=4):
        s.T = T = Tuval(x0, y0, x1, y1, k); s.k = k; A = [q for q in levha().d if q[0] == 4][0]; q = np.ascontiguousarray(A[3][(y0-A[2])*4:(y1-A[2])*4, (x0-A[1])*4:(x1-A[1])*4]).astype(f32)/255
        if k != 4: q = cv2.resize(q, (T.w, T.h), interpolation=cv2.INTER_CUBIC)
        h = ham(x0, y0, x1, y1, k, .5, 1.0); w = R(.114, .587, .299); YA, YH = q @ w, h @ w; Y = YA*.80+YH*.20; C = h-YH[..., None]; s.U = np.clip(Y[..., None]+bula(C, .6*k)*1.04, 0, 1); s.H = h; yy, xx = np.mgrid[0:T.h, 0:T.w].astype(f32); s.X, s.Y = xx/k+x0, yy/k+y0; s.kn = gurultu(T.h, T.w, 9*k, 77)
    def m(s, *P): return np.maximum.reduce([s.T.maske(q) for q in P])
    def genis(s, m, r): d = cv2.distanceTransform((m < .5).astype(np.uint8), cv2.DIST_L2, 5)/s.k; return yum(r*(1+.22*s.kn)-d, -.18, .18)
    def parca(s, ad, m, mil, renk=None, cizgi=1.9, ek=None, tohum=5):
        """m: figür maskesi; renk: hazır renk alanı (yoksa levha); cizgi: dış çizgi kalınlığı (birim)"""
        U = s.U if renk is None else renk; C = bolge_rengi(U, m, s.k, .9, 2.); D = np.zeros_like(C)+R(.095, .070, .080); D *= (1+.10*gurultu(s.T.h, s.T.w, 5*s.k, tohum))[..., None]; q = m[..., None]; C = D*(1-q)+C*q; C = mine_dokusu(C, s.k, tohum, .42, .35, .25); A = s.genis(m, cizgi); yaz_parca(ad, s.T, mil, ek, C=C, A=A); return C, A
    def doldur(s, m, ust=None, hedef=None, tohum=3, ton=1.):
        """m maskesindeki yeri çevresinin rengiyle ve dokusuyla kapatır (el, ip silme)"""
        W_ = 1-np.clip(bula((m > .02).astype(f32), 1.2*s.k)*2, 0, 1) if hedef is None else hedef; o = 0; a = 0
        for q, p in ((3, 1.), (9, .03), (26, .0008)): w_ = bula(W_, q*s.k); o = o+bula(s.U*W_[..., None], q*s.k)*p; a = a+w_*p
        n = gurultu(s.T.h, s.T.w, 1.5*s.k/4, tohum)*.10+gurultu(s.T.h, s.T.w, 5*s.k/4, tohum+1)*.08; F = np.clip(o/np.maximum(a, 1e-6)[..., None]*ton*(1+n)[..., None], 0, 1); q = m[..., None]; s.U = s.U*(1-q)+F*q; return F
from portre_sekil import *
def goster(adlar, o, zemin=(200, 40, 120), w=1500):
    """kesikleri mor zeminde ve gerçek levhanın üstünde yan yana"""
    T = []
    for a in adlar: i = cv2.imread(f'{KLASOR}/{a}.png', -1).astype(f32); al = i[..., 3:]/255; q = i[..., :3]*al+R(*zemin)*(1-al); T.append(q)
    h = max(q.shape[0] for q in T); T = [np.vstack([q, np.zeros((h-q.shape[0], q.shape[1], 3), f32)+R(*zemin)]) for q in T]; q = np.hstack(T); f = min(1, w/q.shape[1], 1700/q.shape[0]); cv2.imwrite(o, cv2.resize(q, None, fx=f, fy=f, interpolation=cv2.INTER_AREA), [1, 92]); print(o, f'{f:.2f}')
def sinon():
    S = Kesim(1068, 1852, 1428, 2716); T = S.T; ip = S.m(EL_BEKCI, IP_BEKCI); ip = bula((cv2.dilate(ip, np.ones((9, 9), np.uint8)) > .3).astype(f32), 1.2); S.doldur(ip); kol = S.m(SN_KOLBOS); bas = S.m(SN_YUZ, SN_SAC); gov = S.m(SN_PELERIN, SN_KOLLAR, SN_ETEK, SN_BACAK1, SN_BACAK2, SN_BOYUN); tum = np.maximum(gov, bas)
    S.parca('l_sinon', tum, (1262, 2690)); S.parca('l_sinon_bas', bas, (1256, 2008), cizgi=1.9-1.6*yum(S.Y, 1992, 2012)*yum(S.X, 1206, 1222))
    # başsız gövde: başın kapattığı yer pelerin rengiyle, boyun mine beyazıyla tamamlanır
    U0 = S.U.copy(); acik = np.clip(bas*S.m(SN_PELERIN, SN_BOYUN)*1.0+0, 0, 1); hed = S.m(SN_PELERIN)*(1-np.clip(bula(np.maximum(bas, S.m(SN_BOYUN)), 6)*2.2, 0, 1)); S.doldur(bula(np.clip(np.maximum(bas, S.m(SN_BOYUN)), 0, 1), 1.), hedef=hed); mb = S.m(SN_BOYUN); CB = R(.56, .515, .55)*(1-.42*yum(S.Y-(2009-(S.X-1212)*.42), 9, -5))[..., None]*(1+.03*gurultu(T.h, T.w, 3, 9))[..., None]; S.U = S.U*(1-mb[..., None])+CB*mb[..., None]; S.parca('l_sinon_govde', gov, (1262, 2690))
def bekci():
    S = Kesim(1340, 1840, 1600, 2724); T = S.T; at = S.m(AT_KULAK); U0 = S.U.copy(); bc = S.m(BK_BACAK)
    q = bula((cv2.dilate(at, np.ones((17, 17), np.uint8)) > .3).astype(f32), 2.); ks = lambda x0, e, w_: np.exp(-((S.X-(x0+(S.Y-2300)*e))/w_)**2); F = R(.185, .125, .120)*(1-.45*ks(1552, -.10, 7)-.35*ks(1532, -.06, 6)+.22*ks(1542, -.08, 6)+.18*ks(1566, -.06, 6)+.10*gurultu(T.h, T.w, 40, 3)+.16*gurultu(T.h, T.w, 1.6, 4)+.10*gurultu(T.h, T.w, 4, 5))[..., None]; F = F*(1-.35*yum(S.Y, 2400, 2440))[..., None]; S.U = S.U*(1-q[..., None])+np.clip(F, 0, 1)*q[..., None]
    # atın arkasında kalan ikinci bacak: ilkinin kaydırılmış, gölgede kopyası
    dx, dy = int(56*S.k), int(-12*S.k); M_ = np.float32([[1, 0, dx], [0, 1, dy]]); w, h = T.w, T.h; b2 = cv2.warpAffine(bc, M_, (w, h)); U2 = cv2.warpAffine(bolge_rengi(U0, bc, S.k, .9, 2.), M_, (w, h), borderMode=cv2.BORDER_REPLICATE)*.72; q = np.clip(b2-bc, 0, 1)[..., None]; S.U = S.U*(1-q)+U2*q; ic = S.genis(bc, 1.6)[..., None]*(1-bc[..., None])*b2[..., None]; S.U = S.U*(1-ic)+R(.09, .07, .08)*ic
    et = P_ETEK(S); gov = S.m(BK_SAPKA, BK_YUZ, BK_SAC, BK_BOYUN, BK_GOVDE); tum = np.maximum.reduce([gov, bc, b2*(S.Y > 2400)]); S.parca('l_bekci', tum, (1440, 2700))
def P_ETEK(S):
    """atın örttüğü sağ yanda kaftanın kıvrımı ve altın kenarı"""
    T = S.T; L = [([(1523, 2262), (1521, 2300), (1518, 2340), (1514, 2380), (1510, 2436)], [2.6, 3, 3, 3, 2.4], (.4, .4)), ([(1548, 2070), (1558, 2140), (1556, 2220), (1546, 2300), (1536, 2380), (1530, 2438)], [.6, 2., 2.6, 2.6, 2.4, 1.2], (.2, .2))]; T.C = S.U; T.sur(bula(T.firca([L[1]], tohum=2).astype(f32)/255, 3), R(.06, .05, .06), .8); at = S.m(AT_KULAK); m = puruz(T.firca([([(x, y), (x+6.4, y+1.)], [4.6, 4.], (.8, .8)) for x, y in egri_ac([(1517, 2330), (1514, 2370), (1511, 2404), (1508, 2432)], 4)[2:]], tohum=3), 4, .1, 2., .6)*at; T.sur(m, altin_boya(T.h, T.w, m, 5)*.92); S.U = T.C.copy()
def priamos():
    S = Kesim(702, 1752, 1044, 2684); T = S.T; bas = S.m(PR_TAC, PR_YUZ, PR_SAC); gov = S.m(PR_GOVDE, PR_ASA); S.parca('l_priamos', np.maximum(bas, gov), (860, 2650)); S.parca('l_priamos_bas', bas, (893, 1992), cizgi=1.9-1.6*yum(S.Y, 1912, 1934))
    # başsız gövde: sakalın kapattığı yaka, gömlek
    or_ = S.m(PR_SAC, PR_YUZ)*S.m(PR_GOVDE); T.C = S.U.copy(); r1, r2 = T.maske([(826, 1896), (850, 1900), (884, 1930), (890, 2010), (884, 2030), (858, 1990), (838, 1950)]), T.maske([(964, 1936), (950, 1950), (938, 2010), (934, 2040), (960, 2000)]); n = (1+.12*gurultu(T.h, T.w, 2, 3)+.10*gurultu(T.h, T.w, 6, 4))[..., None]; q = bula(or_, 1.5)
    T.sur(q, R(.10, .085, .085)*n); T.sur(q*r1, R(.52, .29, .085)*n); T.sur(q*r2, R(.50, .30, .10)*n); T.sur(q*T.maske(PR_V, .3), R(.085, .080, .080)*n); T.sur(q*T.maske(PR_YESIL, .4), R(.20, .36, .30)*n); S.U = T.C.copy(); S.parca('l_priamos_govde', gov, (860, 2650))
def mizrak(T, tohum=3, a0=0., a1=1.):
    """mızrak: kök (sap sonu) -> uç; altın sap, iki boğum, yaprak uç. T.C'ye boyar, maskesini döner"""
    A, B = np.array(MZ_KOK, float), np.array(MZ_UC, float); L = np.linalg.norm(B-A); d = (B-A)/L; n = np.array([-d[1], d[0]]); P = lambda s, w=0.: tuple(A+d*s+n*w); r = np.random.default_rng(tohum); sap = [P(s, 1.2*math.sin(s/150+1)) for s in np.linspace(0, L-176, 26)]; W = np.interp(np.linspace(0, 1, 26), (0, .12, .4, .7, 1), (4.6, 7.2, 9.4, 9.2, 10.4)); m1 = T.firca([(sap, W, (.8, 1))], tohum=tohum, titre=.05); bog = [([P(L-168, -9), P(L-170, 0), P(L-168, 9)], [7, 9.4, 7], (.8, .8)), ([P(L-154, -11), P(L-156, 0), P(L-153, 11)], [8, 10.4, 8], (.8, .8))]; m2 = T.firca(bog, tohum=tohum+1)
    uc = [P(L-143, -5), P(L-128, -12), P(L-96, -27), P(L-78, -29), P(L-52, -20), P(L-24, -8), P(L), P(L-24, 8), P(L-54, 19), P(L-82, 27), P(L-100, 24), P(L-128, 10), P(L-143, 5)]; m3 = T.maske(uc); m = np.maximum.reduce([m1.astype(f32)/255, m2.astype(f32)/255, m3]); D = R(.095, .07, .08); T.sur(yum(bula(np.maximum(m, T.firca([(sap, W+3.6, (.9, 1))], tohum=tohum).astype(f32)/255), .6), .3, .7), D); g = altin_boya(T.h, T.w, m, 71); yy, xx = np.mgrid[0:T.h, 0:T.w].astype(f32); u = ((xx/T.k+T.x0-A[0])*n[0]+(yy/T.k+T.y0-A[1])*n[1]); T.sur(puruz(m, tohum), g*(1.02-.030*np.clip(u, -9, 9)-.012*np.clip(u-9, 0, 20))[..., None])
    I = [([P(s, -W0*.30), P(s+w_, -W0*.26)], [.35, .55], (.2, .2)) for s, w_, W0 in zip(np.sort(r.uniform(10, L-200, 90)), r.uniform(8, 34, 90), np.full(90, 9))]+[([P(s, W0*.24), P(s+w_, W0*.30)], [.6, .45], (.2, .2)) for s, w_, W0 in zip(np.sort(r.uniform(10, L-200, 70)), r.uniform(10, 40, 70), np.full(70, 9))]; T.sur(puruz(T.firca(I, tohum=5), 6), R(.10, .16, .24), .62)
    T.sur(puruz(T.firca([([P(L-145), P(L-100, 1), P(L-50, .5), P(L-9)], [1.2, 2.2, 1.7, .4], (.4, .1))], tohum=8), 9), R(.80, .76, .77), .95); T.sur(puruz(T.firca([([P(L-140, 5), P(L-104, 19), P(L-80, 23), P(L-50, 14), P(L-18, 4)], [.5, 1.6, 2., 1.2, .3], (.1, .1))]+[([P(L-150+j*2.6, 3+j), P(L-138+j*5, 8+j*1.7)], [.5, .2], (.3, .1)) for j in range(9)], tohum=9), 10), R(.12, .19, .27), .7); T.sur(puruz(T.firca([([P(L-162, -9), P(L-163, 9)], [1.5, 1.5], (.5, .5)), ([P(L-148, -9), P(L-147, 9)], [1.4, 1.4], (.5, .5)), ([P(L-176, -5), P(L-176, 5)], [1.2, 1.2], (.5, .5))], tohum=11), 12), D, .9); return m
def laokoon():
    S = Kesim(2920, 2010, 3496, 2926); T = S.T; bas = S.m(LK_BASLIK, LK_YUZ, LK_SAC); hed = S.m([(2960, 2250), (2985, 2290), (2985, 2350), (2962, 2350)]); omz = S.m([(2966, 2224), (2946, 2232), (2944, 2300), (2948, 2368), (2966, 2368), (2966, 2300)]); S.doldur(omz*(1-S.m(LK_CUPPE)), hedef=hed, ton=.8); gov = np.maximum(S.m(LK_CUPPE, LK_KOL2), omz); S.parca('l_laokoon', np.maximum(bas, gov), (3240, 2880)); S.parca('l_laokoon_bas', bas, (3040, 2262), cizgi=1.9-1.6*yum(S.Y, 2196, 2222))
    q = bula((cv2.dilate(np.maximum(bas, 0), np.ones((5, 5), np.uint8)) > .3).astype(f32), 1.5); S.doldur(q, hedef=S.m([(3076, 2290), (3130, 2310), (3170, 2380), (3100, 2380)], [(2962, 2260), (2984, 2300), (2984, 2350), (2962, 2350)], [(3110, 2146), (3180, 2156), (3110, 2180)]), ton=.62); S.parca('l_laokoon_govde', gov, (3240, 2880))
def laokoon_kol():
    S = Kesim(2704, 2110, 2990, 2392); m = S.m(LK_OMUZ, LK_YEN, LK_EL); S.parca('l_laokoon_kol_bos', m, (2946, 2300)); C0, A0 = bolge_rengi(S.U, m, S.k, .9, 2.), S.genis(m, 1.9)
    k = 3; T = Tuval(2116, 1784, 3122, 2896, k); T.C[:] = R(.095, .070, .080); mm = mizrak(T); d = cv2.distanceTransform((mm < .5).astype(np.uint8), cv2.DIST_L2, 5)/k; T.A = yum(1.8-d, -.2, .2); T.C = mine_dokusu(T.C, k, 5, .42, .35, .25); yaz_parca('l_mizrak', T, tuple(np.array(MZ_KOK)*.45+np.array(MZ_UC)*.55), dict(uc=list(MZ_UC), kok=list(MZ_KOK)))
    i = cv2.imread(f'{KLASOR}/l_laokoon_kol_bos.png', -1).astype(f32)/255; j = json.load(open(f'{KLASOR}/l_laokoon_kol_bos.json')); f = k/j['olcek']; M_ = np.float32([[f, 0, (j['x0']-T.x0)*k], [0, f, (j['y0']-T.y0)*k]]); i = cv2.warpAffine(i, M_, (T.w, T.h), flags=cv2.INTER_AREA if f < 1 else cv2.INTER_LINEAR); a = i[..., 3]; T.C = T.C*(1-a[..., None])+i[..., :3]*a[..., None]; T.A = np.maximum(T.A, a); yaz_parca('l_laokoon_kol', T, (2946, 2300), dict(uc=list(MZ_UC), kok=list(MZ_KOK), el=[2770, 2185]))
def es_bas():
    """oyun.kisi() gövde adına '_bas' ekleyip başı arar: başsız gövdeler için aynı başın kopyası"""
    import shutil
    for a in ('sinon', 'priamos', 'laokoon'):
        for u in ('.png', '.json'):
            if os.path.exists(f'{KLASOR}/l_{a}_bas{u}'): shutil.copy(f'{KLASOR}/l_{a}_bas{u}', f'{KLASOR}/l_{a}_govde_bas{u}')
if __name__ == '__main__':
    t = time.time(); dict(sinon=sinon, bekci=bekci, priamos=priamos, laokoon=laokoon, laokoon_kol=laokoon_kol, es_bas=es_bas)[sys.argv[1]](); es_bas(); print(round(time.time()-t), 'sn')
