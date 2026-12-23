"""156v'nin figürsüz hâli (156v_z): at, kapak, inen adam, merdiven, askerler ve Truvalılar silinir; arkalarındaki kapı, çalılık, tepeler ve düzlük yeniden çizilir.
Çalılık ve silahların kapattığı tarama baskının kendi parçalarından dokunur (orgu); tepe konturu, tarama, taş ve ot baskının diliyle elle çizilir (Cizer).
temiz_boya() -> Boya · python k_temiz.py CIKTI : yalnız çizgi resmine bakmak için"""
import sys, json, os, math, numpy as np, cv2
cv2.setNumThreads(1)
from k_mine import Boya, bula, yum, ell, f32, GB, GH, IS, alan
from k_rotus import cizgi
from boya import bolge
from motor import egri
SIL = ('k_at', 'k_kapak', 'k_kapak_ic', 'k_inen', 'k_merdiven')+tuple(f'k_asker_{i}' for i in range(1, 9))+tuple(f'k_truvali_{i}' for i in range(1, 10))
P_ = lambda s: [tuple(map(float, q.split(','))) for q in s.split()]
def poli(P, k=4): m = np.zeros((GH*k, GB*k), np.uint8); cv2.fillPoly(m, [np.round(np.array(P, f32)*k*8).astype(np.int32)], 1, cv2.LINE_8, 3); return m
def maske(b, pay=2.4):
    """silinecek figürlerin 4x maskesi"""
    B = b.B; m = np.isin(b.etiket2, [i+1 for i, q in enumerate(B) if q.get('figur') in SIL]).astype(np.uint8); m = cv2.dilate(m, ell(int(pay*2))); return cv2.resize(m, (GB*4, GH*4), interpolation=cv2.INTER_NEAREST)
# ---------- baskının kendi parçalarından dokuma
def orgu(L, M, K, blok=40, ust=14, tohum=1):
    """L: 4x çizgi, M: 4x doldurulacak yer (1), K: kaynak pencereleri (x0,y0,x1,y1) 1x. Çevresini tanıyarak doldurur; L'yi yerinde değiştirir"""
    r = np.random.default_rng(tohum); bil = (M == 0).astype(np.uint8); ys, xs = np.where(M[::4, ::4] > 0)
    if not len(ys): return L
    kucuk = lambda q: bula(cv2.resize(q, (q.shape[1]//4, q.shape[0]//4), interpolation=cv2.INTER_AREA).astype(f32), .7); S = []
    for x0, y0, x1, y1 in K: q = L[y0*4:y1*4, x0*4:x1*4].copy(); S += [q, q[:, ::-1].copy()]
    s1 = [kucuk(q) for q in S]; KUL = [np.zeros(q.shape, f32) for q in s1]; ad = blok-ust; X0, Y0, X1, Y1 = max(0, xs.min()-ust//2), max(0, ys.min()-ust//2), xs.max()+1, ys.max()+1
    for y in range(Y0, Y1, ad):
        for x in range(X0, X1, ad):
            y_, x_ = min(y, GH-blok), min(x, GB-blok); sl = (slice(y_*4, (y_+blok)*4), slice(x_*4, (x_+blok)*4))
            if not (bil[sl] == 0).any(): continue
            T, B = L[sl].astype(f32), bil[sl]; t = kucuk(np.where(B > 0, T, 255)); m = (cv2.resize(B, (blok, blok), interpolation=cv2.INTER_AREA) > 0).astype(f32); m = cv2.erode(m, np.ones((2, 2), np.uint8)); en = None
            for i, s in enumerate(s1):
                if s.shape[0] < blok or s.shape[1] < blok: continue
                e = np.maximum(cv2.matchTemplate(s, t, cv2.TM_SQDIFF, mask=m), 0)/max(1., m.sum()) if m.sum() > 8 else r.random((s.shape[0]-blok+1, s.shape[1]-blok+1)).astype(f32)*50
                e = e+KUL[i][:e.shape[0], :e.shape[1]]*1500+r.random(e.shape)*120; v = np.unravel_index(int(e.argmin()), e.shape)
                if en is None or e[v] < en[0]: en = (float(e[v]), i, v)
            _, i, (vy, vx) = en; yy, xx = np.mgrid[0:KUL[i].shape[0], 0:KUL[i].shape[1]]
            for j in (i, i ^ 1): px = vx if j == i else KUL[i].shape[1]-vx-blok; KUL[j] += np.exp(-((yy-vy)/14.)**2-((xx-px)/14.)**2).astype(f32)
            P = S[i][vy*4:(vy+blok)*4, vx*4:(vx+blok)*4].astype(f32); uz = cv2.distanceTransform(1-B, cv2.DIST_L2, 3) if B.any() else np.full(B.shape, 99., f32); fark = bula((P-T)**2, 3.); A = np.clip(uz/2, 0, 1) if B.any() else 1.      # bilinen yerin üstüne binmez, kenarda iki pikselde geçer
            L[sl] = np.clip(T*(1-A)+P*A, 0, 255).astype(np.uint8); bil[sl] = 1
    return L
# ---------- baskının diliyle elle çizim
class Cizer:
    def __init__(s, tohum=3): s.D = np.zeros((GH*4, GB*4), np.uint8); s.r = np.random.default_rng(tohum); s.gx, s.gy = alan(17, 51), alan(17, 52)
    def firca(s, k, P, uc=(.25, .15), tit=.55):
        q = egri(P, max(12, 8*len(P))) if len(P) > 2 else np.asarray(P[0])+(np.asarray(P[1], float)-P[0])*np.linspace(0, 1, 14)[:, None]; q = np.asarray(q, np.float64).copy(); xi, yi = np.clip(q[:, 0].astype(int), 0, GB-1), np.clip(q[:, 1].astype(int), 0, GH-1); q[:, 1] += s.gy[yi, xi]*tit; q[:, 0] += s.gx[yi, xi]*tit*.5; n = len(q); d = np.gradient(q, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); u = np.linspace(0, 1, n)
        e = np.minimum(np.clip(uc[0]+(1-uc[0])*u*5, 0, 1), np.clip(uc[1]+(1-uc[1])*(1-u)*4, 0, 1))*k/2*(1+.16*np.sin(u*9+s.r.uniform(0, 6))); nn = np.stack([-d[:, 1], d[:, 0]], 1)*e[:, None]; cv2.fillPoly(s.D, [np.round(np.vstack([q+nn, (q-nn)[::-1]])*32).astype(np.int32)], 255, cv2.LINE_AA, 3)
    def kontur(s, P, k=1.9): s.firca(k, P, (.7, .7), 1.5)
    def paralel(s, P, n, ara=5.2, boy=(45, 150), bosluk=(8, 46), k=1.15, duz=.012, bas=0, seyrel=.05):
        """konturun altına ona paralel, kesik kesik tarama; derine indikçe seyrelir ve düzleşir"""
        q = egri(P, 120); ort = q[:, 1].mean()
        for i in range(1+bas, n+1+bas):
            y = q[:, 1]*(1-min(1, i*duz))+ort*min(1, i*duz)+i*ara+s.r.uniform(-.7, .7); x = q[:, 0].min()+s.r.uniform(-20, 40)
            while x < q[:, 0].max():
                L_ = s.r.uniform(*boy)*(1-.4*i/(n+bas)); xs = np.linspace(x, min(x+L_, q[:, 0].max()), 9)
                if xs[-1]-xs[0] > 12 and s.r.random() > seyrel*i: s.firca(k*s.r.uniform(.8, 1.12), np.stack([xs, np.interp(xs, q[:, 0], y)], 1))
                x += L_+s.r.uniform(*bosluk)*(1+.10*i)
    def egik(s, P, aci, boy, ara=6., k=1.15, egim=.18, bosluk=.12):
        """konturdan aşağı inen, birbirine koşut eğri tarama. aci: derece (aşağı 90), boy: (en az, en çok)"""
        q = egri(P, 200); L_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]
        for l in np.arange(s.r.uniform(0, ara), L_[-1], ara):
            if s.r.random() < bosluk: continue
            x, y = np.interp(l, L_, q[:, 0]), np.interp(l, L_, q[:, 1]); a = math.radians(aci+s.r.uniform(-4, 4)); b = s.r.uniform(*boy); c, n = math.cos(a), math.sin(a); u = np.linspace(.04, 1, 7); s.firca(k*s.r.uniform(.8, 1.15), np.stack([x+c*b*u-n*b*egim*np.sin(u*math.pi)*.5, y+n*b*u+c*b*egim*np.sin(u*math.pi)*.5], 1), (.8, .1))
    def kisa(s, P, aci, boy, ara=4.2, egim=.2, bosluk=.10):
        """gravürcünün kısa taraması: öbek öbek, her öbekte uzunluk dalgalanır, uçlar incelir"""
        q = egri(P, 260); L_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; l = s.r.uniform(0, ara); f = s.r.uniform(0, 6)
        while l < L_[-1]:
            f += s.r.uniform(.25, .55); b = boy[0]+(boy[1]-boy[0])*(.5+.5*math.sin(f))*s.r.uniform(.75, 1.1); x, y = np.interp(l, L_, q[:, 0]), np.interp(l, L_, q[:, 1]); a = math.radians(aci+s.r.uniform(-5, 5)+4*math.sin(f*.6)); c, n = math.cos(a), math.sin(a); u = np.linspace(.03, 1, 6)
            s.firca(s.r.uniform(1.0, 1.5), np.stack([x+c*b*u-n*b*egim*np.sin(u*math.pi)*.5, y+n*b*u+c*b*egim*np.sin(u*math.pi)*.5], 1), (.9, .08), .3); l += ara*s.r.uniform(.8, 1.25)+(ara*s.r.uniform(2, 5) if s.r.random() < bosluk else 0)
    def tas(s, x, y, r=9.):
        t = np.linspace(0, 2*math.pi, 11); w = r*(1+.12*s.r.normal(size=11)); w[-1] = w[0]; s.firca(1.5, np.stack([x+w*np.cos(t), y+w*.52*np.sin(t)], 1), (1, 1), .2); s.firca(1., [(x-r*.2, y-r*.42), (x-r*.05, y+r*.02), (x+r*.55, y+r*.16)], tit=.1)
        for i in range(3): s.firca(1.1, [(x-r*(1.2+i*.35), y+r*(.42+i*.16)), (x-r*2.0, y+r*(.46+i*.17)), (x-r*(3.4-i*.6), y+r*(.44+i*.16))])
    def ot(s, x, y, h=22, n=9):
        for i in range(n): u = (i-(n-1)/2)/((n-1)/2+.01); b = h*(1-.35*abs(u))*s.r.uniform(.8, 1.12); s.firca(1.35, [(x+u*h*.16, y), (x+u*h*.42, y-b*.62), (x+u*h*(.95+.2*s.r.random()), y-b*(.95-.25*abs(u)))], (1, .1), .2)
    def yatay(s, x0, x1, y, n=4, ara=4.4, k=1.1):
        for i in range(n): a, b = sorted(s.r.uniform(x0, x1, 2)); b = max(b, a+26); s.firca(k*s.r.uniform(.8, 1.1), [(a, y+i*ara), ((a+b)/2, y+i*ara-.8), (b, y+i*ara+.5)])
CALI = P_('262,590 300,560 440,560 500,520 540,474 566,463 600,474 630,494 636,520 612,560 594,590 600,612 580,640 586,664 570,690 574,716 556,742 558,770 536,784 512,776 492,792 462,786 440,804 408,794 380,810 350,796 322,808 296,796 280,804 262,790')
CALI2 = P_('776,444 800,436 838,436 838,508 800,510 780,500')
DUZLUK = P_('632,482 780,482 800,508 846,512 852,640 846,700 826,776 800,806 770,836 660,832 600,800 556,780 574,700 588,620 612,560 636,520')      # kapıdan inen yol: gölge artıkları da silinir
def temiz_cizgi(b=None):
    b = b or Boya(cizgi(), bolge('156v')); L = b.L4.copy(); M = maske(b); n = cv2.resize(alan(11, 61)[:GH, :GB], (GB*4, GH*4), interpolation=cv2.INTER_LINEAR); uz = cv2.distanceTransform(1-M, cv2.DIST_L2, 5)/4; yer = poli(P_('0,800 640,800 840,830 1067,880 1067,1404 0,1404')); M = np.maximum(M, ((uz < 3+np.clip(n, -1, 1.6)*7) & (yer > 0)).astype(np.uint8))      # sınır düzensizleşir: eski gövdenin izi kalmaz
    M = np.maximum(M, poli(DUZLUK)); M = np.maximum(M, poli(P_('520,690 604,690 604,782 520,782'))); M = np.maximum(M, np.maximum(poli(P_('672,832 704,836 706,880 700,930 688,960 672,960')), poli(P_('430,1196 560,1172 700,1160 1067,1120 1067,1404 300,1404 300,1280 344,1250 344,1196')))); L[M > 0] = 255; F = M.copy()
    # çalılık
    c1 = (poli(CALI) & M); L = orgu(L, c1, [(334, 505, 494, 596), (448, 592, 494, 766), (206, 652, 284, 786), (262, 536, 334, 594), (504, 484, 566, 546)], 40, 13, 5); c2 = (poli(CALI2) & M); L = orgu(L, c2, [(836, 444, 948, 502)], 30, 10, 6)
    # silahların kapattığı tarama: komşusundan
    sil = poli(P_('684,872 1067,850 1067,986 1000,1012 960,1004 880,984 700,1040 684,1000')) & M & (1-poli(P_('760,1000 880,980 880,1060 760,1060'))); L = orgu(L, sil, [(696, 846, 786, 898), (828, 850, 900, 940), (900, 846, 1006, 896), (690, 930, 800, 1010), (900, 940, 1000, 990), (1036, 870, 1067, 950)], 28, 11, 7); M[(c1 | c2 | sil) > 0] = 0
    z = Cizer(3)
    # ---- kapı: iç duvar, eşik, ayaklar
    for i, y in enumerate(np.arange(398, 480, 5.4)): z.firca(1.0, [(662, y+2), (672, y-1.2), (684-(i % 3)*3, y-3.4)], tit=.2)
    z.kontur(P_('622,477 640,479 661,478'), 1.7); z.kontur(P_('757,440 757,478'), 1.7); z.kontur(P_('773,430 774,478'), 1.7); z.kontur(P_('757,478 766,479.6 776,478'), 1.7); z.kontur(P_('660,470 660.6,478'), 1.5); z.firca(1.1, [(757, 446), (766, 447), (773, 446)]); z.firca(1.1, [(757, 463), (766, 464), (773, 463)]); z.firca(1.2, [(661, 483), (710, 486), (758, 482)]); z.firca(1., [(668, 489), (712, 491), (748, 488)])
    # ---- kapıdan inen yol ve düzlük
    [z.kontur(P_(q), k) for q, k in (('640,484 637,500 627,520 630,538', 1.5), ('624,556 612,580 616,604 602,626', 1.3), ('604,650 590,676 596,706', 1.2), ('586,730 572,756 548,776 540,796', 1.4), ('779,484 790,498 786,516 798,534', 1.4), ('806,560 798,584 812,610', 1.2), ('820,640 812,664 822,690 810,716', 1.2), ('804,744 808,764 792,786 784,806', 1.3))]
    for y, a, c, m in ((506, 650, 776, 3), (532, 628, 700, 3), (549, 716, 830, 3), (576, 612, 690, 4), (592, 730, 846, 4), (628, 630, 740, 4), (648, 756, 846, 4), (684, 590, 690, 4), (702, 712, 836, 4), (738, 580, 700, 5), (752, 720, 824, 4), (788, 600, 760, 4)): z.yatay(a, c, y, m, 4.6, 1.05)
    for x, y, r in ((676, 556, 5), (742, 618, 6), (652, 660, 6), (768, 690, 7), (694, 724, 7), (640, 776, 8), (756, 780, 8)): z.tas(x, y, r)
    z.kontur(P_('560,790 610,804 670,812 740,822 800,826'), 1.3); z.kontur(P_('800,520 850,522 910,520'), 1.4)
    # ---- 1. tepe: çalılığın önünden geçen sırt
    for y, a, c in ((816, 290, 420), (826, 330, 560), (838, 480, 640)): z.yatay(a, c, y, 3, 4.8, 1.)
    z.yatay(236, 330, 832, 3, 4.8, 1.); t1 = P_('250,882 300,871 360,858 430,851 505,853 575,846 632,838 700,837'); z.kontur(t1, 2.3); z.paralel(t1, 16, 4.3, (38, 120), (6, 26), 1.25, .016, seyrel=.028); z.kisa(P_('256,888 330,872 420,860'), 100, (10, 26), 3.6); z.kisa(P_('560,856 640,846 696,845'), 96, (10, 24), 3.6)
    # ---- 2. tepecik
    t2 = P_('246,996 286,978 326,972 372,982 420,1006 466,1040 508,1074 534,1092'); z.kontur(t2, 2.2); z.kisa(P_('250,998 300,980 340,975 384,988 430,1014 480,1052 520,1084'), 112, (16, 44), 4.1, .24); z.kisa(P_('262,1022 310,1006 352,1004 396,1020 440,1048 486,1078'), 114, (22, 54), 5.4, .26, .22); z.kisa(P_('270,1058 320,1046 372,1052 420,1078'), 116, (18, 44), 6.4, .24, .35); z.yatay(290, 470, 1112, 6, 5., 1.1); z.kontur(P_('306,1170 370,1168 420,1160 458,1149'), 1.7); z.yatay(320, 440, 1174, 4, 4.4)
    # ---- 3. tepe: askerlerin durduğu yamaç
    t3 = P_('456,1150 476,1134 502,1108 548,1088 610,1075 680,1068 750,1070 820,1063 890,1050 955,1044 1010,1050 1067,1046'); z.kontur(t3, 2.2); z.kisa(P_('470,1142 520,1106 570,1088 640,1078 720,1073'), 140, (18, 50), 4.3, -.16); z.kisa(P_('500,1146 570,1116 650,1104 730,1098'), 142, (24, 60), 5.8, -.16, .25); z.kisa(P_('560,1168 640,1146 720,1138'), 143, (18, 46), 7., -.14, .35); z.paralel(P_('690,1070 750,1071 820,1064 890,1051 955,1045 1010,1051 1067,1047'), 18, 4.6, (32, 110), (8, 34), 1.2, .02, seyrel=.03); z.kisa(P_('860,1060 930,1050 1000,1054 1067,1050'), 98, (10, 26), 3.8)
    z.kisa(P_('690,1000 740,1006 800,1012'), 140, (20, 44), 5., -.1); z.paralel(P_('800,1004 880,996 960,1000 1067,992'), 9, 5., (30, 90), (10, 44), 1.15, .02, seyrel=.05)
    # ---- ön düzlük: birbirini kesen alçak kabartılar
    for q, n in (('330,1254 400,1250 470,1257 560,1266 650,1256 740,1249', 6), ('700,1262 800,1256 900,1247 1000,1251 1067,1244', 6), ('440,1206 520,1198 600,1204 690,1196', 5), ('740,1186 830,1178 930,1184 1067,1174', 6), ('300,1330 380,1322 470,1330 560,1326', 6), ('560,1312 660,1302 760,1308 860,1300', 6), ('820,1346 920,1338 1010,1344 1067,1338', 6), ('520,1370 620,1362 730,1370', 5)): t4 = P_(q); z.kontur(t4, 1.6); z.paralel(t4, n, 4.3, (24, 86), (10, 50), 1.15, .02, seyrel=.06)
    for y, a, c, m in ((1290, 300, 460, 4), (1284, 520, 700, 4), (1228, 780, 960, 4), (1356, 300, 470, 4), (1346, 640, 800, 4), (1386, 340, 520, 4), (1390, 740, 900, 3), (1392, 940, 1067, 3), (1150, 760, 900, 4), (1142, 930, 1067, 4)): z.yatay(a, c, y, m, 4.4, 1.1)
    for x, y, r in ((372, 1218, 9), (520, 1224, 8), (612, 1236, 10), (742, 1222, 8), (842, 1204, 9), (944, 1214, 8), (1022, 1200, 9), (392, 1300, 11), (600, 1340, 10), (742, 1332, 11), (858, 1280, 9), (952, 1372, 12), (1030, 1300, 9), (688, 1390, 12), (882, 1392, 11), (470, 1366, 9)): z.tas(x, y, r)
    D = np.where(M > 0, z.D, 0).astype(np.uint8); L = np.minimum(L, 255-D); return L, F
def temiz_boya():
    import hashlib; k = hashlib.md5(b''.join(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), d), 'rb').read() for d in ('k_temiz.py', 'k_rotus.py', '../boya/156v.json'))).hexdigest()[:12]; p = f'{IS}/temizL_{k}.png'
    if not os.path.exists(p): L, _ = temiz_cizgi(); cv2.imwrite(p, L, [cv2.IMWRITE_PNG_COMPRESSION, 2])
    L = cv2.imread(p, 0); B = [dict(q) for q in bolge('156v') if q.get('figur') not in SIL]; O = []
    for q in B:
        if q['ad'] == 'kapi_ici': q.update(sinif='kara', cokgen=P_('684,482 684,440 690,404 702,398 706,382 712,372 726,372 742,382 752,398 757,420 757,482'), kati=False)
        if q['ad'] == 'kapi_duvar': q['cokgen'] = P_('661,480 661,420 663,402 672,390 684,379 700,372 712,370 706,384 702,400 690,404 685,440 685,480')
        if q['ad'] == 'kapi_kemer': q['cokgen'] = P_('622,420 624,405 634,385 645,365 660,352 680,343 700,341 735,341 752,350 765,362 774,372 777,385 775,430 775,480 757,480 756,402 748,385 735,372 715,366 700,366 682,376 670,387 662,400 661,420 661,480 622,480 622,440')
        if q['ad'] == 'agaclar': q['cokgen'] = P_('262,572 272,548 300,538 322,545 330,515 350,497 372,497 392,480 416,481 427,500 440,492 458,487 472,492 490,505 502,485 515,470 540,460 566,462 600,473 630,493 637,520 613,560 589,620 575,700 553,778 500,785 430,806 290,804 240,797 215,762 150,725 128,700 145,680 190,660 215,650 250,655 265,640 262,600')
        if q['ad'] == 'sehir': q['cokgen'] = [p for p in q['cokgen'] if tuple(p) not in ((665, 520), (610, 540))]
        O.append(q)
    return Boya(L, O)
if __name__ == '__main__': b = temiz_boya(); cv2.imwrite(sys.argv[1], cv2.resize(b.L4, (GB, GH), interpolation=cv2.INTER_AREA), [1, 90])
