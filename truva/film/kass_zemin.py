"""164v_z: figürsüz zemin. Silinen figürlerin yerine kule dibi, ev, sokak, basamak basamak kırılmış sur, moloz ve toprak taraması çizilir.
  python kass_zemin.py ciz      -> b164/cizgi4_z.png, etiket_z.npy, bolge_z.json (sonra kass_mine.py zcok/zdilim)
Görünen yerlerin çizgisi ve etiketi 164v ile aynıdır: iki levha arasında geçişte sıçrama olmaz."""
import sys, os, json, numpy as np, cv2
import kass_boya as K
from kass_boya import firca, tara, sil, CALIS, f32
SIL = lambda f: bool(f) and (f.startswith('c_') and f not in ('c_heykel',) or f == 'govdeler')
MOLOZ_TABAN = lambda x: 612+(x-530)*.42      # surun yere bastığı çizgi
def maske(P, h, w, k):
    m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round(np.asarray(P, np.float64)*k*16).astype(np.int32)], 1, cv2.LINE_8, 4); return m
class Cizim:
    """L (4x) ve etiket (2x) üstünde birlikte çizer"""
    def __init__(s, L, E, B): s.L, s.E, s.B = L, E, list(B); s.r = np.random.default_rng(21)
    def bolge(s, ad, sinif, P, izin=None, **k):
        """etiket koyar (izin: 2x maske); çizgiye dokunmaz"""
        s.B.append(dict(ad=ad, sinif=sinif, cokgen=[[round(float(x), 1), round(float(y), 1)] for x, y in P], figur=k.pop('figur', None), kati=True, **k)); m = maske(P, *s.E.shape, 2) > 0
        if izin is not None: m &= izin
        s.E[m] = len(s.B); return m
    def sil(s, P, izin4=None):
        m = maske(P, *s.L.shape, 4) > 0
        if izin4 is not None: m &= izin4
        s.L[m] = 255
    def tugla(s, P, bo=10., en=20., w=1.05, izin4=None, oy=None, titre=.8, kir=.0):
        """çokgenin içine tuğla sırası"""
        P = np.asarray(P, float); x0, y0 = P.min(0); x1, y1 = P.max(0); T = np.full(s.L.shape, 255, np.uint8); y = (oy if oy is not None else y0)
        while y > y0: y -= bo
        i = 0; r = s.r
        while y < y1+bo:
            a = np.array([(x, y+r.uniform(-titre, titre)*.5+np.sin(x*.05+i)*.5) for x in np.arange(x0-4, x1+10, 14)]); firca(T, a, w*r.uniform(.85, 1.15), (.8, .8)); x = x0-en+(i % 2)*en/2+r.uniform(-2, 2)
            while x < x1+en: firca(T, [(x+r.uniform(-.6, .6), y+.4), (x+r.uniform(-.8, .8), y+bo/2), (x+r.uniform(-.6, .6), y+bo-.4)], w*r.uniform(.8, 1.1), (.8, .8), n=12); x += en*r.uniform(.82, 1.18)
            y += bo; i += 1
        m = maske(P, *s.L.shape, 4) > 0
        if izin4 is not None: m &= izin4
        s.L[m] = np.minimum(s.L[m], T[m])
    def cevre(s, P, w=2.0, kapa=True, titre=.5):
        P = [(x+s.r.uniform(-titre, titre), y+s.r.uniform(-titre, titre)) for x, y in P]; Q = P+[P[0]] if kapa else P
        for a, b in zip(Q, Q[1:]): firca(s.L, [a, ((a[0]+b[0])/2+s.r.uniform(-.4, .4), (a[1]+b[1])/2+s.r.uniform(-.4, .4)), b], w*s.r.uniform(.85, 1.15), (.9, .9), n=24)
    def tas(s, x, y, L=17., h=8., d=6., a=0., kirik=False, ad='moloz', izin=None):
        """gevşek tuğla: ön yüz sur moru, üst yüz altın"""
        c, n = np.cos(a), np.sin(a); T = lambda q: np.stack([x+q[:, 0]*c-q[:, 1]*n, y+q[:, 0]*n+q[:, 1]*c], 1); r = s.r; l, k = L/2, h/2
        on = np.array([(-l, -k), (l, -k), (l, k), (-l, k)], float)+r.uniform(-.5, .5, (4, 2))
        if kirik: on = np.array([(-l, -k), (l*.3, -k), (l*.55, -k*.1), (l*.2, k*.35), (l*.42, k), (-l, k)], float)+r.uniform(-.5, .5, (6, 2))
        v = np.array([d*.55, -d*.62]) if np.cos(a) > 0 else np.array([-d*.55, d*.62]); ust = np.array([on[0], on[1], on[1]+v, on[0]+v]); yan = np.array([on[1], on[1]+v, on[2]+v, on[2]]) if not kirik else np.array([on[1], on[1]+v, on[2]+v, on[2]])
        for q in (ust, yan, on): s.sil(T(q))
        s.bolge(ad+'_u', 'altin', T(ust), izin, ton=[.92, .92, .92]); s.bolge(ad+'_y', 'tugla', T(yan), izin); s.bolge(ad+'_o', 'tugla', T(on), izin)
        s.cevre(T(ust).tolist(), 1.25); s.cevre(T(yan).tolist(), 1.25); s.cevre(T(on).tolist(), 1.5)
        for i in range(3): u = (i+.7)/4; p, q = on[0]+(on[1]-on[0])*u*.9, on[-1]+(on[2 if not kirik else -2]-on[-1])*u*.9; firca(s.L, T(np.array([p*.45+q*.55, p*.12+q*.88])), .62, (.4, .2))
def doldur_yon(L, gor):
    """görünen toprağın tarama yönünü silinen yerlere yayar (1x cos2, sin2)"""
    Y = K.yon_alani(L, 1.2, 4.); ink = 1-cv2.resize(L, (K.W1, K.H1), interpolation=cv2.INTER_AREA).astype(f32)/255; w = gor*Y[..., 2]*np.clip(ink*2.2, 0, 1); a = np.zeros((K.H1, K.W1), f32); b = a.copy(); d = a.copy()+1e-6
    for sg, ag in ((14, 1.), (40, .15), (110, .02)): a += cv2.GaussianBlur(Y[..., 0]*w, (0, 0), sg)*ag; b += cv2.GaussianBlur(Y[..., 1]*w, (0, 0), sg)*ag; d += cv2.GaussianBlur(w, (0, 0), sg)*ag
    return a/d, b/d
def obek(C, x, y, t, n, bo, ar=4.6, w=.85, egri_=.0, izin=None):
    """yan yana n tarama çizgisi"""
    r = C.r; c, s = np.cos(t), np.sin(t)
    for i in range(n):
        v = (i-(n-1)/2)*ar+r.uniform(-.5, .5); l = bo*r.uniform(.7, 1.1)/2; k = r.uniform(-4, 4); X, Yy = x-v*s+k*c, y+v*c+k*s; q = np.array([(X-l*c, Yy-l*s), (X-egri_*l*s*.5, Yy+egri_*l*c*.5), (X+l*c, Yy+l*s)])
        if izin is not None and not all(0 <= int(b) < K.H1 and 0 <= int(a) < K.W1 and izin[int(b), int(a)] for a, b in np.linspace(q[0], q[2], 7)): continue
        firca(C.L, q, w*r.uniform(.85, 1.2), (.7, .12), n=40)
def ciz():
    L0, E0, B0 = K.cizgi(), K.etiket(), K.bolgeler(); fig = [i+1 for i, b in enumerate(B0) if SIL(b.get('figur'))]; m2 = np.isin(E0, fig); m2 = cv2.dilate(m2.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19))); n_, l_, st_, ce_ = cv2.connectedComponentsWithStats(1-m2, connectivity=4); m2 = (m2 > 0) | np.isin(l_, [i for i in range(1, n_) if st_[i, 4] < 6000 and ce_[i][1] > 1250]); koru = np.isin(E0, [i+1 for i, b in enumerate(B0) if b['ad'] in ('hey_zirh', 'hey_kalkan', 'serit_pallas')]); m2 &= ~koru; m4 = cv2.resize(m2.astype(np.uint8), (L0.shape[1], L0.shape[0]), interpolation=cv2.INTER_NEAREST) > 0
    L, E = L0.copy(), E0.astype(np.int32).copy(); L[m4] = 255
    # gedik: figürlerin arkasında kalan ve çevresindeki koyu leke de temizlenir
    GED = [(531, 416), (560, 418), (560, 462), (640, 470), (640, 430), (700, 410), (770, 404), (772, 590), (768, 700), (770, 812), (700, 830), (560, 700), (470, 640), (470, 596), (505, 556), (531, 560)]; g4 = maske(GED, *L.shape, 4) > 0; g2 = maske(GED, *E.shape, 2) > 0; L[g4] = 255; m2 |= g2; m4 |= g4; E[m2] = 0; C = Cizim(L, E, [b for b in B0]); r = C.r
    # ---- kule dibi
    KULE = [(470, 470), (531, 470), (531, 606), (500, 604), (470, 560)]; C.bolge('z_kule', 'tugla', KULE, m2)
    for y in np.arange(418, 604, 6.2): firca(C.L, [(506, y-1.5), (518, y+.4), (528.5, y+3.6)], [.7, 1.7, 2.1], (.4, .8), n=24) if y > 552 else None
    firca(C.L, [(531, 412), (531.5, 480), (530.5, 540), (531, 607)], 3.2, (.9, .9)); firca(C.L, [(531, 607), (515, 606), (498, 601), (489, 588)], 2.2, (.9, .5))
    # ---- arkadaki ev, sokak
    EV = [(533, 416), (660, 416), (660, 552), (533, 546)]; C.bolge('z_ev', 'tugla', EV, m2); C.tugla([(538, 424), (653, 424), (653, 551), (538, 546)], 9.4, 21, 1.0, g4, oy=424)
    KAPI = [(596, 549)]+[(612+15*np.cos(t), 512+17*np.sin(t)) for t in np.linspace(np.pi, 2*np.pi, 12)]+[(628, 550)]; CER = [(590, 549)]+[(612+21.5*np.cos(t), 512+24*np.sin(t)) for t in np.linspace(np.pi, 2*np.pi, 14)]+[(634, 550)]; C.sil(CER); C.bolge('z_kapi_cer', 'altin', CER, None, ton=[.86, .88, .9]); C.bolge('z_kapi', 'koyu', KAPI, None); C.cevre(CER, 1.5, False); C.cevre(KAPI, 1.6, False)
    for t in np.linspace(np.pi*1.07, np.pi*1.93, 8): firca(C.L, [(612+15*np.cos(t), 512+17*np.sin(t)), (612+21.5*np.cos(t), 512+24*np.sin(t))], 1.0, (.8, .8), n=10)
    for y in (520, 530, 540): [firca(C.L, [(a, y), (b, y+.4)], 1.0, (.8, .8), n=10) for a, b in ((590, 596), (628, 634))]
    firca(C.L, [(657, 412), (657.5, 480), (657, 553)], 1.8, (.9, .9)); [firca(C.L, [(650, y), (657, y+.3)], 1.6, (.9, .9), n=8) for y in np.arange(424, 552, 14)]
    C.bolge('z_yan', 'tugla', [(657, 412), (684, 404), (684, 559), (657, 553)], m2); [firca(C.L, [(660, y), (670, y+.8), (681, y+.4)], [1.5, 1.7, 1.2], (.8, .4), n=20) for y in np.arange(440, 556, 5.4)]
    for x, w in ((684, 2.6), (691, 1.5), (698, 2.4), (707, 1.6)): firca(C.L, [(x, 404), (x+.6, 480), (x, 560)], w, (.9, .9))
    C.bolge('z_direk', 'tugla', [(684, 404), (708, 404), (708, 562), (684, 559)], m2); C.bolge('z_sag', 'tugla', [(707, 404), (772, 404), (772, 572), (707, 562)], m2); [firca(C.L, [(711+r.uniform(-2, 3), y), (732, y+1.0), (754+r.uniform(-5, 4), y+1.4)], [.9, 1.3, .8], (.4, .2), n=30) for y in np.arange(410, 562, 6.6)]; firca(C.L, [(762, 404), (764, 470), (763, 520), (766, 570)], [3.2, 3.8, 3.2, 2.6], (.9, .9))
    firca(C.L, [(533, 547), (600, 550), (660, 554), (710, 562), (768, 573)], 1.8, (.8, .8))
    izin1 = cv2.resize(m2.astype(np.uint8), (K.W1, K.H1), interpolation=cv2.INTER_NEAREST) > 0
    for a, b_ in (((655, 556), (604, 640)), ((667, 558), (640, 690)), ((680, 560), (682, 700)), ((694, 562), (724, 704)), ((640, 555), (574, 616))): firca(C.L, [a, ((a[0]+b_[0])/2+2, (a[1]+b_[1])/2), b_], [.5, .8, .5], (.3, .1), n=50)      # sokağın kaçan çizgileri
    for y in (566, 577, 590, 605, 622, 641, 662): q = (y-556)/110; a = 640-60*q; b_ = 700+52*q; [firca(C.L, [(x, y+r.uniform(-1, 1)), (x+6, y+1.4), (x+13*r.uniform(.7, 1.2), y+.4)], .7, (.3, .1), n=16) for x in np.arange(a, b_, 21+q*12)+r.uniform(-4, 4, len(np.arange(a, b_, 21+q*12)))]
    C.bolge('z_sokak', 'yesil', [(636, 552), (684, 558), (708, 561), (768, 572), (768, 640), (752, 700), (640, 660), (560, 640), (600, 600)], m2, ton=[1.22, 1.28, 1.34])
    # ---- basamak basamak kırık sur: sol ve sağ
    SOL = [(531, 452), (546, 452), (546, 471), (560, 471), (560, 490), (571, 490), (571, 510), (587, 510), (587, 530), (598, 530), (598, 551), (613, 551), (613, 572), (622, 572), (622, 592), (634, 592), (634, 628), (600, 634), (560, 628), (531, 616)]
    SAG = [(772, 520), (760, 520), (760, 541), (748, 541), (748, 562), (738, 562), (738, 584), (724, 584), (724, 606), (712, 606), (712, 628), (700, 628), (700, 650), (690, 650), (690, 684), (730, 700), (772, 716)]
    for ad, P in (('z_kirik_sol', SOL), ('z_kirik_sag', SAG)):
        C.sil(P); C.bolge(ad, 'tugla', P, None); C.tugla(P, 10., 20., 1.1, maske(P, *C.L.shape, 4) > 0, oy=P[0][1]); ust = P[:len(P)-3] if ad.endswith('sol') else P[:len(P)-3]; C.cevre(ust, 2.3, False)
        for (ax, ay), (bx, by) in zip(ust[1::2], ust[2::2]):      # yatay basamak üstleri: kalınlık (altın yüz)
            pass
        for (ax, ay), (bx, by) in zip(ust, ust[1:]):
            if abs(ay-by) < 1 and abs(ax-bx) > 6: d = 4.4; Q = [(ax, ay), (bx, by), (bx+(-3 if ad.endswith('sag') else 3), by-d), (ax+(-3 if ad.endswith('sag') else 3), ay-d)]; C.sil(Q); C.bolge(ad+'_ust', 'altin', Q, None, ton=[.95, .95, .95]); C.cevre(Q, 1.3)
    # sağdaki kalan duvarın sol kenarı (baskıda çocukların arkasında)
    C.bolge('z_sag_duvar', 'tugla', [(764, 588), (782, 588), (782, 806), (764, 800)], m2); firca(C.L, [(767, 716), (768, 760), (767, 804)], 2.6, (.9, .9)); [firca(C.L, [(769, y), (776, y-1.6), (783, y-3.)], 1.5, (.8, .5), n=14) for y in np.arange(722, 804, 6.4)]
    # ---- toprak
    top = m2.copy()
    for i in range(len(B0), len(C.B)): top &= (C.E != i+1) | (C.B[i]['ad'] == 'z_sokak')
    C.E[top & (C.E != [i+1 for i, b in enumerate(C.B) if b['ad'] == 'z_sokak'][0])] = 0; zt = [i+1 for i, b in enumerate(B0) if b['sinif'] == 'yesil']; gor = cv2.resize(((np.isin(E0, zt+[0])) & ~m2).astype(np.uint8), (K.W1, K.H1), interpolation=cv2.INTER_NEAREST).astype(f32); a, b_ = doldur_yon(L0, gor); th = .5*np.arctan2(b_, a); iz = cv2.erode(cv2.resize(top.astype(np.uint8), (K.W1, K.H1), interpolation=cv2.INTER_NEAREST), np.ones((3, 3), np.uint8)); iz[:640, 500:] = 0; n1 = K.gur('z', 42., 77)
    SIRT = [[(0, 668), (60, 650), (130, 646), (220, 662), (300, 690), (372, 716)], [(0, 770), (80, 748), (170, 742), (260, 756), (350, 790)], [(0, 856), (70, 838), (160, 834), (250, 846), (330, 872)], [(130, 930), (230, 902), (340, 900), (430, 926), (520, 960)], [(150, 1020), (250, 992), (350, 990), (440, 1014), (520, 1052)], [(0, 1050), (60, 1030), (130, 1030), (210, 1052)], [(0, 1130), (70, 1108), (150, 1106), (230, 1128)], [(200, 1130), (300, 1096), (400, 1094), (500, 1122), (560, 1150)], [(180, 1240), (290, 1206), (400, 1204), (500, 1226)], [(0, 1230), (70, 1208), (150, 1208), (230, 1226)], [(0, 1330), (90, 1312), (190, 1312), (320, 1330)],
            [(470, 700), (540, 688), (620, 700), (700, 730), (770, 770)], [(450, 800), (530, 780), (620, 784), (700, 812), (760, 850)], [(470, 890), (550, 870), (630, 880), (700, 912)], [(560, 960), (620, 950), (690, 972)], [(440, 1040), (520, 1026), (600, 1040), (660, 1070)], [(690, 1080), (760, 1056), (840, 1050), (930, 1064), (1055, 1100)], [(690, 1160), (780, 1132), (870, 1130), (960, 1150), (1055, 1180)], [(690, 1250), (770, 1226), (860, 1230), (960, 1252), (1055, 1246)], [(540, 1330), (640, 1306), (760, 1302), (880, 1322), (1055, 1312)], [(540, 1396), (660, 1380), (800, 1384), (960, 1400), (1055, 1392)], [(880, 990), (950, 984), (1055, 1010)]]
    ic1 = lambda q: 0 <= int(q[1]) < K.H1 and 0 <= int(q[0]) < K.W1 and iz[int(q[1]), int(q[0])] > 0; n2 = K.gur('zc', 17., 78); n3_ = K.gur('zd', 60., 79)
    def parcali(e, w, esik, uc=(.12, .12)):      # eğriyi maskede ve gürültüyle kesik kesik çizer
        u = np.array([ic1(q) and .55*n2[int(q[1]), int(q[0])]+.8*n3_[int(q[1]), int(q[0])] > esik for q in e]); s0 = None
        for i in range(len(e)+1):
            if i < len(e) and u[i]: s0 = i if s0 is None else s0; continue
            if s0 is not None and i-s0 > 12: q = e[s0:i]; firca(C.L, np.vstack([q[::max(1, len(q)//9)], q[-1:]]), [w*.6, w, w*.6], uc, n=max(40, len(q)))
            s0 = None
    for j_, S in enumerate(SIRT):      # sırt çizgisi, altında ona koşut ince çizgiler
        e = K.egri(np.array(S, float), 260); parcali(e, 1.35, -1.6, (.1, .1)); d = 0.
        for k_ in range(int(r.integers(5, 9))): d += r.uniform(4.2, 6.4)+k_*.5; h_ = np.linspace(-1, 1, len(e)); f = e+np.stack([0*h_, d*(1-.16*h_*h_)+.7*np.sin(np.linspace(0, 9, len(e))+k_+j_)], 1); parcali(f, 1.16*(1-.03*k_), -1.05+.21*k_)
        for i in range(6, len(e)-6, 5):      # sırtın hemen altında seyrek, yatık tarama
            if n2[int(np.clip(e[i][1], 0, K.H1-1)), int(np.clip(e[i][0], 0, K.W1-1))] < .35 or not ic1(e[i]): continue
            t = e[i+5]-e[i-5]; t /= max(1e-6, np.hypot(*t)); z = e[i]+t*r.uniform(5, 9)+np.array([0, r.uniform(5, 10)]); ic1(z) and firca(C.L, [e[i]+(0, .8), (e[i]+z)/2+(-.6, .8), z], 1.05, (.7, .12), n=20)
    say = 0
    def ot(x, y, s_, n=7):      # çimen öbeği
        for i in range(n): a_ = (i-(n-1)/2)/(n/2)*1.05+r.normal(0, .08); l = s_*(1.15-.35*abs(a_))*r.uniform(.8, 1.15); firca(C.L, [(x+(i-(n-1)/2)*.7, y), (x+(i-(n-1)/2)*.7+np.sin(a_*.5)*l*.55, y-l*.6), (x+(i-(n-1)/2)*.7+np.sin(a_*1.25)*l, y-np.cos(a_*1.1)*l)], [1.25, 1.2, .7], (.9, .1), n=24)
    def cicek(x, y, s_, yn=1):      # levhadaki gibi altın dal, mavi çiçek
        dal = [(x, y), (x+1.5*yn*s_, y-8*s_), (x-1.*yn*s_, y-17*s_), (x+3*yn*s_, y-25*s_)]; firca(C.L, dal, [1.25*s_**.4, 1.15*s_**.4, 1.05*s_**.4], (.9, .6), n=60)
        for h_, d_ in ((6, 1), (12, -1), (17, 1)): bx, by = x+(.8 if h_ < 10 else 0)*yn*s_, y-h_*s_; firca(C.L, [(bx, by), (bx+5*d_*yn*s_, by-3.4*s_), (bx+9*d_*yn*s_, by-1.4*s_), (bx+8*d_*yn*s_, by+1.8*s_), (bx+5.6*d_*yn*s_, by+.4*s_)], [1.05*s_**.4, 1.05*s_**.4, .95*s_**.4], (.8, .5), n=50)
        cx, cy, R_ = x+3.4*yn*s_, y-29.5*s_, 4.*s_; Pt = [(cx+R_*(1+.34*np.cos(4*t_))*np.cos(t_), cy+R_*(1+.34*np.cos(4*t_))*np.sin(t_)) for t_ in np.linspace(0, 2*np.pi, 33)[:-1]+.35]; C.sil(Pt); C.bolge('z_cicek', 'lacivert', Pt, None, altin=.2); C.cevre(Pt, .95, titre=.05); Pg = [(cx+1.2*s_*np.cos(t_), cy+1.2*s_*np.sin(t_)) for t_ in np.linspace(0, 2*np.pi, 13)[:-1]]; C.bolge('z_cicek_g', 'altin', Pg, None)
        [firca(C.L, [(x, y), (x+d_*4*s_, y-5*s_), (x+d_*9*s_, y-5.6*s_), (x+d_*11.5*s_, y-2.4*s_)], [1.0*s_**.5, .9*s_**.5, .6*s_**.5], (.8, .4), n=36) for d_ in (-1, 1)]; ot(x, y+.5, 6.4*s_, 6)
    for x, y, q_ in ((40, 1090, 11), (150, 1180, 12), (262, 1150, 11), (350, 1060, 12), (420, 1180, 11), (470, 960, 10), (590, 900, 10), (640, 1010, 10), (110, 980, 10), (200, 720, 9), (90, 820, 9), (300, 800, 9), (780, 1110, 11), (900, 1090, 11), (1010, 1150, 12), (860, 1290, 12), (980, 1270, 11), (760, 1360, 12), (610, 1380, 11), (330, 1290, 12), (60, 1290, 12), (520, 830, 9), (690, 860, 9)): ic1((x, y)) and ic1((x-6, y-8)) and ic1((x+6, y-8)) and ot(x, y, q_, int(r.integers(6, 9)))
    for x, y, q_, yn in ((226, 1300, 1.9, 1), (112, 1262, 1.7, -1), (392, 1262, 1.8, 1), (872, 1372, 2.0, -1), (936, 1240, 1.7, 1), (318, 1040, 1.45, -1), (556, 1030, 1.35, 1), (1008, 1330, 1.9, 1), (764, 1200, 1.5, 1), (470, 1390, 1.7, -1), (170, 1060, 1.4, 1)): ic1((x, y)) and ic1((x, y-24*q_)) and cicek(x, y, q_, yn)
    for x, y, s in ((300, 1080, 1.), (420, 1130, .8), (236, 1210, .9), (120, 1180, .9), (560, 1000, .8), (610, 860, .9), (520, 820, .7), (880, 1180, 1.), (780, 1310, .9), (950, 1330, .8), (120, 760, .9), (260, 720, .7), (90, 1000, .8), (400, 1010, .8), (980, 1120, .8), (330, 1250, .9), (690, 1010, .7)):      # taşlar
        if not (0 <= int(y) < K.H1 and iz[int(y), int(x)]): continue
        t = np.linspace(0, 2*np.pi, 26); firca(C.L, np.stack([x+6.5*s*np.cos(t)*(1+.12*np.sin(3*t)), y+4.4*s*np.sin(t)], 1)[::2], 1.5*s, (1, 1), n=60); [firca(C.L, [(x-7*s, y+k_), (x-14*s, y+k_+.4), (x-r.uniform(18, 26)*s, y+k_)], .8*s, (.8, .1), n=16) for k_ in (1.2, 4.)]; firca(C.L, [(x-3*s, y-1.4*s), (x+.6*s, y-2.2*s), (x+3.4*s, y-.8*s)], .7*s, (.3, .2), n=12)
    # ---- moloz: iki yanda yığılı, ortası yol
    Q = []
    for _ in range(400):
        x = r.uniform(520, 790); u = np.exp(-((x-660)/36.)**2)
        if r.random() < u*.93: continue
        y = MOLOZ_TABAN(x)+r.uniform(2, 50)*(1.15-u*.5)+4; q = r.uniform(.72, 1.05)
        if all(np.hypot(x-a, (y-b2)*1.5) > 11.5 for a, b2, _ in Q): Q.append((x, y, q))
        if len(Q) >= 52: break
    for x, y, q in sorted(Q, key=lambda v: v[1]): C.tas(x, y, 17*q, 8.4*q, 6.5*q, r.normal(0, .5), r.random() < .3)
    for _ in range(46): x = r.uniform(530, 780); y = MOLOZ_TABAN(x)+r.uniform(4, 78); C.sil([(x-1.6, y-1.2), (x+1.6, y-1.2), (x+1.6, y+1.4), (x-1.6, y+1.4)]); C.bolge('z_kirinti', 'altin', [(x-1.6, y-1.), (x+1.2, y-1.4), (x+1.8, y+1.), (x-1., y+1.4)], None); C.cevre([(x-1.6, y-1.), (x+1.2, y-1.4), (x+1.8, y+1.), (x-1., y+1.4)], .8, titre=.2)
    # ---- borazancıların ve TROYA şeridinin arkası: gök, çatı, kule
    GOK = [(340, 0), (524.5, 0), (524.5, 161), (447, 161), (421, 214), (409, 230), (398, 217), (391, 200), (354, 202), (350, 178), (340, 150)]; gy = maske(GOK, *C.E.shape, 2) > 0; ust = m2.copy(); ust[262*2:] = False; ig = [i+1 for i, b in enumerate(C.B) if b['ad'] == 'gok0'][0]; ish = [i+1 for i, b in enumerate(C.B) if b['ad'] == 'sehir'][0]; C.E[ust] = ish; C.E[ust & gy] = ig; u4 = cv2.resize(ust.astype(np.uint8), (C.L.shape[1], C.L.shape[0]), interpolation=cv2.INTER_NEAREST) > 0; T = np.full(C.L.shape, 255, np.uint8)
    for P, w in (([(447, 161), (490, 161.4), (525, 161)], 3.2), ([(447, 161), (434, 188), (421, 214), (406, 238)], 2.6), ([(525, 66), (525.4, 120), (525, 160), (525.6, 200)], 3.6), ([(525, 67.5), (543, 67.5)], 2.6), ([(543, 68), (543, 79), (549, 79)], 2.), ([(404, 238), (430, 237.4), (456, 238)], 2.)): firca(T, P, w, (1, 1), n=80)
    for i, x in enumerate(np.arange(452, 526, 6.4)): firca(T, [(x, 164), (x-13, 180), (x-25, 197)], [1.2, 1.5, .8], (.6, .2), n=40)
    for i, x in enumerate(np.arange(424, 456, 6.4)): firca(T, [(x+16, 180), (x+4, 206), (x-6, 232)], [.9, 1.4, .7], (.3, .2), n=40)
    for y in np.arange(84, 200, 5.4): firca(T, [(530, y), (556, y+.5), (592, y+.2)], [1.1, 1.3, 1.], (.7, .4), n=40)
    C.L[u4] = T[u4]; AC = [(396, 0), (523, 0), (523, 158.6), (449, 158.6), (424, 208), (400, 212), (396, 170)]; q4 = maske(AC, *C.L.shape, 4) > 0; C.L[q4] = T[q4]; C.E[maske(AC, *C.E.shape, 2) > 0] = ig      # borazancıdan kalan kırıntı
    E = K.duzle(C.E.astype(np.int32), C.B, 1.2); E = np.where(m2 | (np.abs(C.E-E0) > 0), E, E0); cv2.imwrite(f'{CALIS}/cizgi4_z.png', C.L, [cv2.IMWRITE_PNG_COMPRESSION, 2]); np.save(f'{CALIS}/etiket_z.npy', E.astype(np.int16)); json.dump(C.B, open(f'{CALIS}/bolge_z.json', 'w')); print('zemin', len(C.B), 'bölge', say, 'öbek', len(Q), 'tuğla')
if __name__ == '__main__': ciz()
