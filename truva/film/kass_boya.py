"""164v'nin kendi boyacısı. boya.py'nin sınıf ve renk düzenini kullanır; üstüne gerçek levhada görülenleri ekler:
taramanın ortasından geçen ince yaldız, kıvrımın ışık alan yanında fırça tarama, yüzlerde yumuşak gri gölge ve al, figürün çevresinde koyu çizgi, yön alan saç telleri, kumaş deseni.
  python kass_boya.py cizgi            -> çizgi resmi düzeltilir (at başı, taç, lekeler): b164/cizgi4.png
  python kass_boya.py alan             -> uzaklık, yön, saç ve fırça alanları (b164/*.npy)
  python kass_boya.py bak X0 Y0 X1 Y1 CIKTI [KAT]      -> pencere boyar (KAT px/birim)
  python kass_boya.py dilim I N        -> 4x levhanın I. diliminin (N dilim) boyanması
  python kass_boya.py piramit          -> tahta/164v_mine.png, 164v_etiket.npy, düzey piramidi
Koordinat 1x baskı pikseli (dünya birimi)."""
import sys, os, json, numpy as np, cv2
cv2.setNumThreads(1)
from motor import VERI, KLASOR, egri
import boya as BY
f32 = np.float32; TAHTA = BY.TAHTA; CALIS = f'{VERI}/b164'; W1, H1 = 1055, 1416
R = lambda *q: np.array(q, f32)
lerp = lambda a, b, u: a+(b-a)*u
def ss(x, a, b): u = np.clip((x-a)/(b-a), 0, 1); return u*u*(3-2*u)
# ------------------------------------------------------------------ çizgi araçları (4x gri resim üstünde; nokta birimi 1x)
def firca(M, pts, kalin, uc=(.25, .25), renk=0, n=80, k=4):
    """yumuşak eğri üstünde kalınlığı değişen fırça izi. kalin: birim (sayı ya da liste)"""
    P_ = egri(np.asarray(pts, np.float64), n) if len(pts) > 2 else np.linspace(pts[0], pts[1], 24); m = len(P_); s = np.linspace(0, 1, m); w = np.interp(s, np.linspace(0, 1, len(kalin)), kalin) if np.ndim(kalin) else np.full(m, float(kalin)); w = w*np.minimum(1, uc[0]+(1-uc[0])*np.clip(s*5, 0, 1))*np.minimum(1, uc[1]+(1-uc[1])*np.clip((1-s)*5, 0, 1))
    d = np.gradient(P_, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); nn = np.stack([-d[:, 1], d[:, 0]], 1)*(w/2)[:, None]; q = np.vstack([P_+nn, (P_-nn)[::-1]])*k; cv2.fillPoly(M, [np.round(q*16).astype(np.int32)], renk, cv2.LINE_AA, 4)
    for j in (0, m-1): cv2.circle(M, tuple(int(round(v*k*16)) for v in P_[j]), max(1, int(w[j]/2*k*16)), renk, -1, cv2.LINE_AA, 4)
def tara(M, a, b, n, kalin=.7, egim=0., uc=(.5, .1), r=None, k=4, renk=0):
    """a eğrisinden b eğrisine n tane tarama çizgisi"""
    A, C = egri(np.asarray(a, np.float64), 60) if len(a) > 2 else np.linspace(a[0], a[1], 40), egri(np.asarray(b, np.float64), 60) if len(b) > 2 else np.linspace(b[0], b[1], 40); r = r or np.random.default_rng(1)
    for i in range(n):
        u = (i+.5+r.uniform(-.12, .12))/n; p, q = A[int(u*(len(A)-1))], C[int(u*(len(C)-1))]; q = p+(q-p)*r.uniform(.82, 1.06); o = (p+q)/2+np.array([-(q-p)[1], (q-p)[0]])*egim; firca(M, [p, o, q], kalin*r.uniform(.85, 1.15), uc, renk, k=k)
def sil(M, pts, renk=255, k=4): cv2.fillPoly(M, [np.round(np.asarray(pts, np.float64)*k*16).astype(np.int32)], renk, cv2.LINE_AA, 4)
BAS166 = [(396, 609), (393.5, 618), (393.5, 632), (396, 646), (398.5, 654), (398, 672), (396, 690), (393.5, 706), (392.5, 722), (399, 727), (409, 734), (419, 738), (426, 751), (432, 764), (430.5, 778), (433, 790), (438, 798.5), (444, 804), (450, 809), (457, 812.5), (466, 811.5), (475, 807), (481.5, 800), (483.5, 790), (484, 780), (487.5, 770), (485.5, 761), (482.5, 752), (484, 742), (488, 731.5), (491, 720), (492.5, 708), (493.5, 696), (492.5, 687), (489.5, 678), (488.5, 664), (486.5, 650), (488.5, 645), (495, 640), (497.5, 630), (495.5, 618), (490, 607.5), (486, 611), (482, 619), (477, 625), (470, 626), (465, 622.5), (461, 615), (456, 609.5), (450, 609), (444.5, 611), (441, 612.5), (436, 616), (435, 621), (427, 627), (420, 632.5), (417, 634), (413, 624), (408, 615), (402, 610)]
AT_YER = dict(o=(455., 625.), h=(452., 643.), sc=.62, aci=-11.)      # 166r'deki alın noktası, 164v'deki yeri, ölçek, dönme
def at_matris(k0=4, k1=4):
    o, h, sc, a = AT_YER['o'], AT_YER['h'], AT_YER['sc'], np.radians(AT_YER['aci']); c, s = np.cos(a)*sc, np.sin(a)*sc; A = np.array([[c, -s], [s, c]]); return A, np.array(h)-A @ np.array(o)
def at_cevir(P_): A, t = at_matris(); return (np.asarray(P_, np.float64) @ A.T+t)
def at_basi(M):
    """baskıda atın yüzü çelengi takan kızın koluyla örtülü. Yerine aynı ustanın 166r baskısındaki at başı (aynı kitap, aynı kalem) geri bakar biçimde takılır; çelenk üstte kalır."""
    r = np.random.default_rng(8); eski = [(396, 640), (402, 633), (411, 628), (424, 628.5), (440, 633), (447, 641), (446, 650), (430, 660), (424, 690), (404, 696), (396, 680)]; sil(M, eski)      # eski kulak ve arasındaki şeritler
    for i in range(12): y = 633+i*4.4; firca(M, [(394+r.uniform(-1, 1), y+3.0), (404, y+.2), (417, y-3.6), (436-.6*i+r.uniform(-3, 2), y-7.5)], .85*r.uniform(.9, 1.15), (.7, .2), n=50)      # toprağın taraması sürer
    sil(M, [(418, 646), (411, 656), (405, 669), (400, 684), (396, 699), (393, 710), (410, 716), (426, 708), (425, 675), (422, 658)])      # yelenin tepesi yeni başa bağlanır
    for q, w in (([(419, 645), (410.5, 656), (404.5, 669), (399.5, 684), (395, 700), (389, 714)], 1.7), ([(420, 650), (413, 662), (408, 676), (402, 692), (398, 706)], 1.0), ([(421, 655), (416, 667), (411, 681), (405, 697), (402, 712)], 1.1), ([(422, 662), (419, 673), (415, 686), (409, 701), (407, 714)], .9), ([(423, 672), (420, 684), (415, 697), (412, 712)], 1.1), ([(424, 684), (421, 695), (417, 706), (416, 716)], 1.0), ([(417, 652), (409, 665), (404, 680), (398, 697)], .7), ([(424, 694), (422, 703), (421, 714)], .9)): firca(M, q, w, (.8, .2), n=70)
    q = cv2.imread(f'{TAHTA}/166r_4x.png', 0); A, t = at_matris(); T = np.array([[A[0, 0], A[0, 1], t[0]*4], [A[1, 0], A[1, 1], t[1]*4]], np.float64); w = cv2.warpAffine(cv2.GaussianBlur(q, (0, 0), .62), T, (M.shape[1], 900*4), flags=cv2.INTER_LINEAR, borderValue=255).astype(f32); w = temizle(w.astype(np.uint8), .75, 132, 18, 30).astype(f32)
    P_ = at_cevir(BAS166); m = np.zeros((900*4, M.shape[1]), np.uint8); sil(m, P_, 255); ce = np.zeros_like(m); sil(ce, CELENK_AT, 255); m = np.minimum(m, 255-ce); a = m.astype(f32)/255; M[:900*4] = np.clip(M[:900*4]*(1-a)+w*a, 0, 255).astype(np.uint8)
    for q, w in (([(398.5, 654), (398, 672), (396, 690), (393.5, 706), (393, 722), (400, 727), (409, 733.5), (419, 737.5), (426, 751), (432, 764), (431, 778), (434, 791), (444, 803)], [1.0, 1.2, 1.5, 1.7, 1.8, 1.8, 1.7, 1.5, 1.4, 1.3, 1.3, 1.5, 1.6]), ([(396, 609), (393.5, 618), (393.5, 632), (396, 646), (398.5, 654)], 1.3), ([(402, 610), (408, 615), (413, 624), (417, 634), (420, 640)], 1.4), ([(485, 650), (487, 664), (488.5, 678), (491.5, 687), (492.5, 698), (491.5, 710), (489.5, 721), (486, 733), (482, 745), (482.5, 753), (485.5, 762), (486.5, 771), (483, 782), (482, 792), (477, 803), (466, 810), (456, 811), (447, 806)], [1.3, 1.5, 1.4, 1.2, 1.3, 1.4, 1.4, 1.3, 1.3, 1.6, 1.8, 1.8, 1.6, 1.7, 2.1, 2.3, 2.1, 1.6])): firca(M, at_cevir(q), w, (.5, .5), n=160)      # başın dış çizgisi
    sil(M, [(486, 650), (494, 647), (501, 650), (500, 672), (497, 690), (493, 708), (490, 722), (486, 714), (485, 694), (482, 672)]); sil(M, [(490, 722), (494, 716), (498, 722), (500, 732), (494, 744), (489, 752), (487, 742), (489, 732)])      # eski kolun izleri: arkadaki giysi
    for q, w in (([(503, 647), (503, 662), (500, 680), (498, 696), (494, 712), (497, 724), (500, 736)], 1.5), ([(494, 650), (495, 668), (491, 686), (489, 706)], 1.0), ([(488, 652), (489, 668), (487, 682)], .8), ([(499, 652), (498, 672), (494, 694), (491, 716)], .8), ([(493, 722), (493, 734), (490, 746)], .9)): firca(M, q, w, (.6, .2), n=70)
CELENK_AT = [(443, 641), (448, 630), (458, 626), (464, 619), (474, 619), (484, 624), (494, 618), (504, 622), (509, 634), (503, 644), (490, 645), (474, 646), (460, 647), (450, 648)]
TAC = [(849, 984.5, 850, 964, 5), (862, 981, 862.5, 961, 5.5), (876, 983, 876.5, 960.5, 5.5), (890, 986.5, 890.5, 962, 5.5), (902, 988, 903.5, 966.5, 4.6)]
def tac(M):
    """Priamos'un tacı: büyütmede çamurlaşmış ve haç gibi okunan yer yeniden çizilir (yapraklı beş uç)"""
    sil(M, [(843, 985), (845, 958.5), (860, 957), (884, 957), (902, 960), (909, 972), (908, 987), (896, 989), (880, 985.5), (866, 980.5), (853, 981.5)]); 
    for i, (bx, by, tx, ty, w) in enumerate(TAC):
        firca(M, [(bx-w, by), (bx-w*.55, by-6), (tx-w*.75, ty+9), (tx, ty+2.2)], [1.6, 1.3, 1.3, 1.2], (.8, .8), n=50); firca(M, [(bx+w, by), (bx+w*.55, by-6), (tx+w*.75, ty+9), (tx, ty+2.2)], [1.6, 1.3, 1.3, 1.2], (.8, .8), n=50); cv2.circle(M, (int(tx*4), int(ty*4)), 9, 0, -1, cv2.LINE_AA); cv2.circle(M, (int(tx*4), int(ty*4)), 5, 255, -1, cv2.LINE_AA); firca(M, [(tx, ty+7), (tx+.3, ty+13)], .8, (.3, .1), n=20)
    firca(M, [(843, 986), (855, 981.5), (868, 980), (880, 983), (894, 987.5), (907, 989)], 1.9, (.7, .7), n=90); firca(M, [(844, 982), (855, 977.5), (868, 976.4), (881, 979), (895, 983.5), (907, 985)], .9, (.5, .5), n=90)
TEKER = dict(c_teker_1=(321.5, 1356.5, 33., 51., .35), c_teker_2=(521.5, 1169., 25., 42.5, 1.45), c_teker_3=(62., 1353., 31., 49.5, 2.5))      # merkez, yarıçaplar, duruş açısı
def teker_cizgi(P):
    """birim çemberde (r=1) tekerlek yüzünün çizgileri: üç tahta, iki kuşak, çiviler, yuvarlak göbek. (nokta listesi, kalınlık) ; haç biçimi bilerek yok"""
    t = np.linspace(0, 2*np.pi, 73); C = lambda r, x=0., y=0.: np.stack([x+r*np.cos(t), y+r*np.sin(t)], 1); o = [(C(1.), .052), (C(.90), .022)]
    for x in (-.36, .33): h = np.sqrt(.90**2-x*x); o += [(np.array([(x, -h), (x+.012, -h*.4), (x-.008, h*.3), (x, h)]), .030)]
    for y, e in ((-.56, .075), (.56, .075)):
        for q in (y-e, y+e): h = np.sqrt(.90**2-q*q)-.10; o += [(np.array([(-h, q), (0, q+.01), (h, q)]), .024)]
        h = np.sqrt(.90**2-(abs(y)+e)**2)-.10; o += [(np.array([(s_*h, y-e), (s_*(h+.03), y), (s_*h, y+e)]), .024) for s_ in (-1, 1)]; o += [(C(.026, x, y), .030) for x in (-.52, -.20, .17, .50)]
    r = np.random.default_rng(3)
    for x0, x1 in ((-.80, -.40), (-.31, .28), (.38, .80)):      # damar
        for _ in range(7): x = r.uniform(x0, x1); h = np.sqrt(max(.01, .84**2-x*x)); a = r.uniform(-h, h*.4); b = min(h, a+r.uniform(.18, .55)); o += [(np.array([(x, a), (x+r.uniform(-.02, .02), (a+b)/2), (x, b)]), .012)]
    return o, [(C(.255), .040), (C(.17), .026), (np.array([(-.075, -.07), (.075, -.07), (.075, .07), (-.075, .07), (-.075, -.07)]), .034)]
def teker_yap(M, ad):
    cx, cy, rx, ry, ac = TEKER[ad]; c, n = np.cos(ac), np.sin(ac); T = lambda q: np.stack([cx+rx*(q[:, 0]*c-q[:, 1]*n), cy+ry*(q[:, 0]*n+q[:, 1]*c)], 1); a = np.linspace(0, 2*np.pi, 73); D_ = lambda r: T(r*np.stack([np.cos(a), np.sin(a)], 1)); sil(M, D_(1.02)); A, G = teker_cizgi(None); o = np.sqrt(rx*ry)
    for q, w in A: firca_ham(M, T(q), w*o)
    sil(M, D_(.25))
    for q, w in G: firca_ham(M, T(q), w*o)
def firca_ham(M, P_, w, k=4):
    """noktaları olduğu gibi birleştirir (eğri geçirmez), kalınlık sabit"""
    cv2.polylines(M, [np.round(np.asarray(P_)*k*16).astype(np.int32)], False, 0, max(1, int(round(w*k))), cv2.LINE_AA, 4)
def ek_cizgi(M):
    """küçük onarımlar"""
    for q in ([(439, 683), (446, 679), (456, 683), (460, 692), (460, 700), (452, 702), (444, 699), (438, 692)], [(471, 681), (478, 678), (481, 680), (481, 690), (475, 692.4), (470.6, 690)], [(466, 735), (472, 733), (477, 737), (476, 748), (468, 749), (464.4, 742)], [(480, 731), (485, 731), (486, 744), (481, 745)], [(465.8, 746.5), (484, 745), (483.4, 750.2), (476, 752.4), (467, 750.6)]): sil(M, q)      # atın gözü, burnu, ağzı
    firca(M, [(461.6, 746), (464.4, 751), (469.4, 756), (475.6, 757.6), (481.6, 755), (485.8, 749.6), (486.8, 742)], [1.2, 1.5, 1.7, 1.7, 1.5, 1.3, 1.1], (.6, .6), n=90)      # çene altı, dudak
    sil(M, [(601, 668), (611, 664), (625, 660), (633, 664), (634, 672), (629, 684), (621, 694), (612, 700), (606, 700), (604, 690), (603, 678)])      # arkası dönük kız: açık sırt yerine yakalı giysi
    firca(M, [(599, 662), (608, 667), (619, 666.5), (633, 659)], [1.3, 1.6, 1.6, 1.3], (.6, .6), n=70); firca(M, [(600, 665.5), (609, 670.5), (620, 670), (633, 663)], .7, (.6, .6), n=70)
    for q, w in (([(618, 670), (616, 682), (612, 696), (610, 704)], 1.1), ([(611, 672), (608, 684), (606, 696)], .8), ([(625, 670), (624, 680), (619, 692)], .9), ([(630, 668), (629, 676), (625, 685)], .7), ([(605, 671), (604, 681)], .7)): firca(M, q, w, (.7, .1), n=60)
    for q in ([(503, 706), (508, 711), (513, 716)], [(511, 703), (513, 710), (517, 717)], [(523, 704), (522, 711), (521, 718)], [(530, 708), (527, 714), (525, 720)], [(738, 612), (741, 607), (745, 603)], [(747, 611), (749, 606), (753, 603)], [(730, 611), (731, 605), (735, 601)]): firca(M, q, .7, (.6, .2), n=30)      # yaprak damarları
def temizle(M, s=1.35, e=146, ak=110, ka=70):
    """büyütmenin koyu lekelerde bıraktığı gri kırışığı dolu siyaha çevirir, küçük beyaz adacığı ve kırıntıyı atar, sınırı yumuşatır"""
    b = (cv2.GaussianBlur(M, (0, 0), s) < e).astype(np.uint8); n, l, st, _ = cv2.connectedComponentsWithStats(1-b, connectivity=4); k = np.zeros(n, bool); k[1:] = st[1:, 4] < ak; b[k[l]] = 1; n, l, st, _ = cv2.connectedComponentsWithStats(b, connectivity=8); k = np.zeros(n, bool); k[1:] = st[1:, 4] < ka; b[k[l]] = 0
    b = (cv2.GaussianBlur(b.astype(f32), (0, 0), 1.4) > .5).astype(f32); q = cv2.GaussianBlur(b, (0, 0), .7); return (255-255*np.clip((q-.5)*1.6+.5, 0, 1)).astype(np.uint8)
INCE = [[(412, 636), (506, 636), (512, 700), (500, 760), (440, 760), (410, 720)], [(706, 1120), (812, 1112), (814, 1156), (770, 1196), (718, 1196), (706, 1160)], [(826, 1160), (880, 1160), (880, 1224), (826, 1224)], [(374, 0), (516, 0), (516, 40), (374, 40)], [(912, 530), (1024, 530), (1024, 568), (912, 568)], [(570, 1168), (780, 1168), (780, 1264), (570, 1264)], [(756, 918), (904, 918), (904, 972), (756, 972)], [(500, 890), (600, 940), (600, 1004), (500, 1004)], [(940, 580), (996, 580), (996, 660), (940, 660)]]
TEMIZ_YER = [[(262, 905), (355, 890), (375, 960), (376, 1000), (350, 1030), (300, 1010), (270, 960)], [(385, 900), (445, 915), (447, 1000), (400, 1045), (385, 1020)], [(400, 512), (470, 515), (495, 556), (470, 580), (440, 570), (400, 562)], [(400, 205), (505, 210), (500, 500), (420, 500)], [(455, 750), (470, 760), (474, 850), (458, 850)], [(560, 1300), (660, 1310), (650, 1345), (560, 1350)], [(285, 1245), (420, 1262), (380, 1300), (320, 1290)]]
def cizgi_yap():
    M = cv2.imread(f'{TAHTA}/164v_4x.png', 0); k = (M < 150).astype(np.uint8); n, lab, st, ce = cv2.connectedComponentsWithStats(k, connectivity=8); g = cv2.resize(np.load(f'{CALIS}/gok2.npy'), (M.shape[1], 640*2), interpolation=cv2.INTER_NEAREST); at = np.zeros(M.shape, np.uint8)
    for q in TEMIZ_YER: sil(at, q, 1)
    s = []                                             # gökte ve düz yerlerdeki tarama tozları silinir
    for i in range(1, n):
        x, y = int(ce[i][0]), int(ce[i][1])
        if st[i, 4] < 2600 and y < 1280 and g[min(y, 1279), x]: s.append(i)
        elif st[i, 4] < 500 and at[y, x]: s.append(i)
    m = cv2.dilate(np.isin(lab, s).astype(np.uint8), np.ones((9, 9), np.uint8)); M[m > 0] = 255; k = np.zeros(M.shape, np.uint8); [sil(k, q, 255) for q in INCE]; k = cv2.GaussianBlur(k, (0, 0), 3)[..., None].astype(f32)[..., 0]/255; M = np.clip(temizle(M)*(1-k)+temizle(M, .8, 128, 22, 40)*k, 0, 255).astype(np.uint8)
    at_basi(M); tac(M); ek_cizgi(M); __import__('kass_at').ciz(M, firca, sil); __import__('kass_boru').ciz(M, firca, sil); __import__('kass_cizim').ciz(M, firca, sil); [teker_yap(M, q) for q in TEKER]; cv2.imwrite(f'{CALIS}/cizgi4.png', M, [cv2.IMWRITE_PNG_COMPRESSION, 2]); print('çizgi', M.shape, len(s), 'leke'); return M
_C = {}
def cizgi():
    if 'L' not in _C: _C['L'] = cv2.imread(f'{CALIS}/cizgi4.png', 0) if os.path.exists(f'{CALIS}/cizgi4.png') else cizgi_yap()
    return _C['L']
# ------------------------------------------------------------------ etiket ve alanlar
def bolgeler(): return json.load(open(f'{BY.KOK}/boya/164v.json'))
def etiket(yenile=False, B=None, L=None, ad='etiket2'):
    p = f'{CALIS}/{ad}.npy'
    if not yenile and os.path.exists(p): return np.load(p)
    B = B or bolgeler(); E = duzle(BY.etiketle('164v', B, cizgi() if L is None else L), B); np.save(p, E); return E
def duzle(E, B, s=2.2):
    """bölge sınırlarını yumuşatır: bulanık maskelerden en güçlüsü"""
    import scipy.ndimage as nd
    en, kim = np.full(E.shape, -1., f32), np.zeros(E.shape, np.int16); h, w = E.shape
    for i, k in enumerate(nd.find_objects(E+1)):
        if k is None: continue
        g = .8 if i and B[i-1].get('kati') else s; p = 9; sl = (slice(max(0, k[0].start-p), min(h, k[0].stop+p)), slice(max(0, k[1].start-p), min(w, k[1].stop+p))); q = cv2.GaussianBlur((E[sl] == i).astype(f32), (0, 0), g, borderType=cv2.BORDER_REPLICATE); u = q > en[sl]; en[sl][u] = q[u]; kim[sl][u] = i
    return kim
def yon_alani(L4, s1=1.6, s2=7.):
    """1x yön alanı (cos2t, sin2t, güven): çizgilerin gittiği yön"""
    a = cv2.resize(L4, (L4.shape[1]//2, L4.shape[0]//2), interpolation=cv2.INTER_AREA).astype(f32)/255; a = cv2.GaussianBlur(a, (0, 0), 1.); gx, gy = cv2.Sobel(a, cv2.CV_32F, 1, 0), cv2.Sobel(a, cv2.CV_32F, 0, 1); J = [cv2.resize(q, (L4.shape[1]//4, L4.shape[0]//4), interpolation=cv2.INTER_AREA) for q in (gx*gx-gy*gy, 2*gx*gy, gx*gx+gy*gy)]
    ince = [cv2.GaussianBlur(q, (0, 0), s1) for q in J]; kaba = [cv2.GaussianBlur(q, (0, 0), s2) for q in J]; genis = [cv2.GaussianBlur(q, (0, 0), s2*3) for q in J]; o = []
    for i in (0, 1): o.append(-(ince[i]+kaba[i]*.35+genis[i]*.05))      # gradyana dik = çizgi yönü
    n = np.sqrt(o[0]**2+o[1]**2)+1e-6; return np.dstack([o[0]/n, o[1]/n, np.clip(n/(ince[2]+kaba[2]*.35+genis[2]*.05+1e-6), 0, 1)]).astype(f32)
def lic(TH, tohum, boy=6., dik=False, k=4, ince=1.1, win=None):
    """yön boyunca sürüklenmiş gürültü: saç teli, fırça izi. k px/birim; win: birim penceresi"""
    x0, y0, x1, y1 = win; h, w = int((y1-y0)*k), int((x1-x0)*k); r = np.random.default_rng(tohum); N = cv2.GaussianBlur(r.normal(size=(h, w)).astype(f32), (0, 0), ince); N /= N.std(); yy, xx = np.mgrid[0:h, 0:w].astype(f32); T = cv2.resize(TH[int(y0):int(np.ceil(y1)), int(x0):int(np.ceil(x1))], (w, h), interpolation=cv2.INTER_LINEAR); t = .5*np.arctan2(T[..., 1], T[..., 0])+(np.pi/2 if dik else 0); VX, VY = np.cos(t).astype(f32), np.sin(t).astype(f32); O = N.copy(); top = 1.; adim = 1.6; m = int(boy*k/adim/2)
    for yn in (1, -1):
        px, py, dx, dy = xx.copy(), yy.copy(), VX*yn, VY*yn
        for i in range(m):
            px += dx*adim; py += dy*adim; vx, vy = cv2.remap(VX, px, py, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE), cv2.remap(VY, px, py, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); s = np.sign(vx*dx+vy*dy); s[s == 0] = 1; dx, dy = vx*s, vy*s; g = 1-(i+1)/(m+1); O += cv2.remap(N, px, py, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)*g; top += g
    return O/O.std()
def alan_yap():
    L = cizgi(); D = 1-L.astype(f32)/255; k = (D > .5).astype(np.uint8); dt = cv2.distanceTransform(1-k, cv2.DIST_L2, 5)/4; np.save(f'{CALIS}/dt.npy', np.minimum(dt, 60).astype(np.float16)); ic = cv2.distanceTransform(k, cv2.DIST_L2, 5)/4; np.save(f'{CALIS}/ic.npy', np.minimum(ic, 20).astype(np.float16)); tp = cv2.dilate(np.minimum(dt, 12), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))); np.save(f'{CALIS}/tepe.npy', tp.astype(np.float16))
    y2 = cv2.GaussianBlur(cv2.resize(D, (W1, H1), interpolation=cv2.INTER_AREA), (0, 0), 3.4); np.save(f'{CALIS}/yog.npy', y2.astype(f32)); np.save(f'{CALIS}/yon.npy', yon_alani(L)); print('alan tamam')
def lic_yap(i, n=6):
    """saç ve fırça alanları n yatay dilimde"""
    TH = np.load(f'{CALIS}/yon.npy'); a = int(H1*i/n); c = int(H1*(i+1)/n); y0, y1 = max(0, a-8), min(H1, c+8)
    for ad, kw in (('sac', dict(tohum=11, boy=9., ince=1.15)), ('fir', dict(tohum=23, boy=3.4, ince=1.25, dik=True))):
        p = f'{CALIS}/lic_{ad}.npy'
        if not os.path.exists(p): np.lib.format.open_memmap(p, 'w+', np.float16, (H1*4, W1*4)).flush()
        M = np.load(p, mmap_mode='r+'); kw = dict(kw); kw['tohum'] += i; O = lic(TH, win=(0, y0, W1, y1), **kw); M[a*4:c*4] = O[(a-y0)*4:(c-y0)*4]; M.flush()
    print('lic', i)
def al(ad):
    if ad not in _C: _C[ad] = np.load(f'{CALIS}/{ad}.npy', mmap_mode='r')
    return _C[ad]
_G = {}
def gur(ad, olcek, tohum):
    """bütün levhada aynı duran gürültü: 1x'te saklanır (olcek birim)"""
    if ad not in _G: r = np.random.default_rng(tohum); g = cv2.resize(cv2.GaussianBlur(r.normal(size=(int(H1/olcek)+5, int(W1/olcek)+5)).astype(f32), (0, 0), 1.), (W1, H1), interpolation=cv2.INTER_CUBIC); _G[ad] = g/g.std()
    return _G[ad]
# ------------------------------------------------------------------ renkler (BGR)
ALT = R(.34, .69, .90); ALTK = R(.13, .36, .60); SIYAH = R(.062, .046, .055)
KUM = dict(lacivert=(R(.145, .042, .032), R(.44, .125, .072), R(.64, .25, .14)), kahve=(R(.020, .055, .150), R(.045, .225, .50), R(.09, .40, .74)), bordo=(R(.060, .030, .085), R(.135, .085, .30), R(.22, .16, .45)), turkuaz=(R(.20, .10, .03), R(.62, .40, .10), R(.80, .64, .24)), koyu=(R(.045, .035, .035), R(.17, .12, .13), R(.28, .22, .22)), zeytin=(R(.025, .060, .055), R(.10, .235, .215), R(.17, .38, .36)))
YALDIZ = dict(lacivert=.95, kahve=1., bordo=.95, turkuaz=.8, koyu=.8, zeytin=.95)
AY = {}      # bölgeye özel ek ayar: kass_ek.py doldurur (desen, saç rengi, al, yumuşatma)
def boyayici(win, kat=4, L=None, E=None, B=None, al_=None, zemin='yesil', figur_kenar=True, ek=None):
    """win: (x0,y0,x1,y1) birim. L: 4x çizgi (tam levha), E: 2x etiket, al_: alan okuyucu. Çıktı BGR 0..1"""
    al_ = al_ or al; L = cizgi() if L is None else L; E = etiket() if E is None else E; B = B or bolgeler(); ek = ek or {}
    pay = 14; X0, Y0, X1, Y1 = win; x0, y0, x1, y1 = max(0, int(X0)-pay), max(0, int(Y0)-pay), min(W1, int(np.ceil(X1))+pay), min(H1, int(np.ceil(Y1))+pay); w, h = int((x1-x0)*kat), int((y1-y0)*kat); hz = kat/4
    def al4(q, ip=None): return cv2.resize(np.asarray(q[y0*4:y1*4, x0*4:x1*4]).astype(f32), (w, h), interpolation=ip or (cv2.INTER_AREA if kat < 4 else cv2.INTER_LINEAR if kat == 4 else cv2.INTER_CUBIC))
    def al1(q): return cv2.resize(np.asarray(q[y0:y1, x0:x1]).astype(f32), (w, h), interpolation=cv2.INTER_CUBIC if kat > 1 else cv2.INTER_AREA)
    D = 1-al4(L)/255
    if kat > 4: s = min(3.2, kat/4*.9); D = np.clip((cv2.GaussianBlur(D, (0, 0), kat*.10)-.5)*s+.5, 0, 1)
    D = np.clip(D, 0, 1); dt, ic, tp, Y = al4(al_('dt')), al4(al_('ic')), al4(al_('tepe')), np.clip(al1(al_('yog'))*1.55, 0, 1); sac, fir = al4(al_('lic_sac')), al4(al_('lic_fir')); n1, n2, n3 = al1(gur('a', 22.5, 1)), al1(gur('b', 3.6, 2)), al1(gur('c', 1.5, 3)); e = cv2.resize(E[y0*2:y1*2, x0*2:x1*2].astype(np.int16), (w, h), interpolation=cv2.INTER_NEAREST)
    q = cv2.GaussianBlur(dt, (0, 0), 1.1*kat); gx, gy = cv2.Sobel(q, cv2.CV_32F, 1, 0)*kat/8, cv2.Sobel(q, cv2.CV_32F, 0, 1)*kat/8; isik = np.clip(.5+.5*(gx*.80+gy*.60)*1.15, 0, 1)      # kıvrımın ışık alan yanı (ışık sol üstten)
    sirt = ss(dt/np.maximum(tp, 1e-3), .52, .80)*ss(tp, .28, .55)*(1-ss(tp, 1.5, 2.3))      # iki tarama çizgisinin tam ortası
    acik = ss(dt, 1.2, 2.6); firiz = ss(fir, .55, 1.15); boyu = 1-ss(D, .15, .6)
    cam = 1+.055*np.clip(n1, -2, 2)+.045*np.clip(n2, -2, 2)+.030*np.clip(n3, -2, 2); ser = np.clip(.86+.24*n1, .42, 1); O = np.zeros((h, w, 3), f32); K3 = lambda q: q[..., None]
    S = {}
    for i, b in enumerate(B): S.setdefault('yaprak' if b.get('yaprak') else b['sinif'], []).append(i+1)
    S.setdefault(zemin, []).append(0); var = set(np.unique(e).tolist()); fig = np.zeros(len(B)+1, bool)
    for i, b in enumerate(B): fig[i+1] = b.get('figur') not in (None, 'govdeler') or b['sinif'] in ('ten', 'sac')
    F = fig[np.clip(e, 0, len(B))].astype(f32); Fk = cv2.GaussianBlur(F, (0, 0), .55*kat); Fd = ss(cv2.GaussianBlur(cv2.dilate(F, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(1.8*kat)*2+1,)*2)), (0, 0), .5*kat), .1, .9) if figur_kenar else F*0      # figüre bitişik çizgi
    for s, I in S.items():
        I = [i for i in I if i in var]
        if not I: continue
        m = np.isin(e, I).astype(f32); m = ss(cv2.GaussianBlur(m, (0, 0), max(.8, .55*kat)), .22, .78); ys, xs = np.where(m > 0)
        if not len(ys): continue
        sl = (slice(ys.min(), ys.max()+1), slice(xs.min(), xs.max()+1)); c = lambda q: q[sl][..., None]; d, y, N, M = c(D), c(Y), c(cam), c(m); KD = np.clip(d*1.18, 0, 1)
        if s in ('beyaz', 'ten'):
            ince = (1-ss(c(ic_kal(D, kat)), .15, .75)); koy = (.70 if s == 'beyaz' else .58); cz = KD*(1-ince*(1-koy)); golge = np.clip(y*1.02-.04, 0, 1)*.62+np.exp(-c(dt)/1.5)*.16+(1-c(isik))*.10*c(ss(dt, .4, 2.)); golge = cv2.GaussianBlur(golge, (0, 0), 1.0*kat)[..., None] if golge.shape[0] > 3 else golge
            T = lerp(R(.925, .915, .925), R(.56, .50, .53), np.clip(golge*1.15, 0, 1)); T = T*(1+.012*c(n1)+.006*c(n2)+.003*c(n3))
            if s == 'ten': T = lerp(T, T*R(.90, .93, 1.02), np.clip(.45+.35*c(n2), 0, 1)*.7)
            X = lerp(T, lerp(R(.20, .17, .20), SIYAH, 1-ince*.75), cz)
        elif s in KUM:
            a, o, u = KUM[s]; g = np.clip(y*1.25, 0, 1)*.80+np.exp(-c(dt)/1.1)*.30; T = lerp(o, a, np.clip(g, 0, 1)); T = lerp(T, u, np.clip(c(isik)*1.25-.55, 0, 1)*c(acik)*.62*(1-np.clip(y*1.4, 0, 1))); T = T*N*(1+.05*c(np.clip(fir, -2, 2)))
            v = YALDIZ[s]; T = lerp(T, lerp(ALTK, ALT, np.clip(c(isik)*.9+.25, 0, 1))*N, c(sirt)*np.clip(c(ser), 0, 1)*.88*v)      # tarama arasındaki yaldız
            kn = c(ss(dt, .55, 1.0)*(1-ss(dt, 1.8, 4.6)))*np.clip(c(isik)*1.9-.85, 0, 1)*c(ss(tp, 1.7, 2.6)); T = lerp(T, ALT*N, kn*c(firiz)*.85*v)      # ışıklı kenarda fırça tarama
            X = lerp(T, SIYAH, KD)
        elif s in ('yesil', 'tugla', 'cati', 'tas'):
            a, o = dict(yesil=(R(.040, .062, .042), R(.095, .175, .110)), tugla=(R(.085, .042, .080), R(.175, .105, .225)), cati=(R(.045, .045, .115), R(.085, .135, .33)), tas=(R(.028, .055, .090), R(.090, .21, .33)))[s]; T = lerp(a, o, np.clip(.52+.30*c(n1)-y*.42+.10*c(n2), 0, 1))*N; T = T*(1+.035*c(np.clip(fir, -2, 2))*c(acik))
            dol = 1-ss(c(ic), 1.35, 2.6)*.72; g = np.clip(d*1.35-.12, 0, 1)*c(ser)*dol*np.clip(.93+.10*c(n2), .6, 1.1); X = lerp(T, ALT*N*(.95 if s != 'yesil' else .80), np.clip(g*(.93 if s != 'yesil' else .80), 0, 1)); X = lerp(X, SIYAH*1.15, np.clip(c(Fd)*KD*1.1, 0, 1)); X = X*(1-.34*c(ss(cv2.GaussianBlur(F, (0, 0), 2.6*kat), .02, .7))*(1-c(F)))
        elif s in ('gok', 'bulut'):
            u = c(np.clip((np.linspace(y0, y1, h, dtype=f32)[:, None]*np.ones((1, w), f32))/262., 0, 1)); T = lerp(R(.50, .10, .045), R(.76, .46, .11), np.clip(u*1.08-.05+.10*c(n1), 0, 1)**1.35)*N; X = lerp(T, SIYAH*1.2, KD*c(np.maximum(Fd, .0))); X = X+0
        elif s in ('altin', 'sac'):
            if s == 'altin': T = lerp(R(.50, .80, .95), R(.11, .32, .54), np.clip(y*1.02+.02+(1-c(isik))*.20, 0, 1))*N*(1+.055*c(np.clip(fir, -2, 2)))
            else: tel = c(np.clip(sac*.42+.46, 0, 1)); T = lerp(R(.045, .125, .255), R(.21, .53, .78), np.clip(tel*(1.18-y*.78)+c(acik)*.10, 0, 1)); T = lerp(T, R(.42, .76, .93), c(ss(sac, .95, 1.8))*np.clip(1.05-y*.9, 0, 1)*.85)*N
            X = lerp(T, R(.028, .040, .080), KD*(.95 if s == 'altin' else .88))
        elif s == 'serit': X = lerp(lerp(R(.90, .91, .925), R(.66, .67, .70), np.clip(y*.30+np.exp(-c(dt)/1.4)*.22, 0, 1))*(1+.02*c(n2)), SIYAH, KD)
        elif s == 'yaprak': T = lerp(R(.045, .105, .055), R(.13, .42, .20), np.clip(.55+.28*c(n2)+c(acik)*.3+(c(isik)-.5)*.6-y*.25, 0, 1))*N; T = lerp(T, ALT*N, np.clip(c(isik)*1.8-.80, 0, 1)*c(ss(dt, .35, .7)*(1-ss(dt, .9, 1.8)))*c(ser)*.75); T = lerp(T, ALT*N, c(ss(dt, 1.6, 2.6))*c(ss(fir, .7, 1.4))*.5); X = lerp(T, SIYAH, KD)
        else: X = np.zeros_like(d)+SIYAH*N
        O[sl] = O[sl]*(1-M)+X*M
    for i, b in enumerate(B):
        if b.get('ton') and i+1 in var: m = K3(cv2.GaussianBlur((e == i+1).astype(f32), (0, 0), .4*kat)); O = O*(1-m)+np.clip(O*R(*b['ton']), 0, 1)*m
    for f in ek.get('son', []): O = f(O, dict(e=e, B=B, x0=x0, y0=y0, kat=kat, dt=dt, D=D, isik=isik, acik=acik, Y=Y, n2=n2, n3=n3, fir=fir, sac=sac, xx=np.arange(w, dtype=f32)/kat+x0, yy=np.arange(h, dtype=f32)[:, None]/kat+y0))
    a, b_ = int(round((X0-x0)*kat)), int(round((Y0-y0)*kat)); return np.clip(O[b_:b_+int(round((Y1-Y0)*kat)), a:a+int(round((X1-X0)*kat))], 0, 1)
def ic_kal(D, kat):
    """kalın çizgi maskesi: ince taramayı ayırır (0 ince, 1 kalın)"""
    r = max(1, int(round(.52*kat))); k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1,)*2); q = cv2.morphologyEx((D > .5).astype(np.uint8), cv2.MORPH_OPEN, k); q = cv2.dilate(q, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*int(1.1*kat)+1,)*2)); return cv2.GaussianBlur(q.astype(f32), (0, 0), .45*kat)
def u8(O): return (np.clip(O, 0, 1)*255+.5).astype(np.uint8)
def toz(O, tohum=4, k=4):      # minenin içindeki ince tozlar
    r = np.random.default_rng(tohum); h, w = O.shape[:2]; n = int(h*w/(3000*k*k)); px, py = r.integers(0, w, n), r.integers(0, h, n)
    for a, b_, c in zip(px, py, r.random(n)): cv2.circle(O, (int(a), int(b_)), 1 if c < .85 else 2, (.50, .64, .76) if c < .6 else (.78, .78, .79), -1, cv2.LINE_AA)
    return O
if __name__ == '__main__':
    k = sys.argv[1]
    try: from kass_ek import EK
    except ImportError: EK = {}
    if k == 'cizgi': cizgi_yap()
    elif k == 'etiket': print(etiket(True).shape)
    elif k == 'alan': alan_yap()
    elif k == 'lic': [lic_yap(int(i)) for i in sys.argv[2:]]
    elif k == 'bak': w = tuple(map(float, sys.argv[2:6])); o = u8(boyayici(w, float(sys.argv[7]) if len(sys.argv) > 7 else 4, ek=EK)); cv2.imwrite(sys.argv[6], o, [1, 92]); print(sys.argv[6], o.shape)
    elif k == 'dilim':
        i, n = map(int, sys.argv[2:4]); a, c = int(H1*i/n), int(H1*(i+1)/n); np.save(f'{CALIS}/dilim_{i}.npy', u8(boyayici((0, a, W1, c), 4, ek=EK))); print('dilim', i)
    elif k == 'piramit':
        n = int(sys.argv[2]); O = np.vstack([np.load(f'{CALIS}/dilim_{i}.npy') for i in range(n)]); O = u8(toz(O.astype(f32)/255)); cv2.imwrite(f'{TAHTA}/164v_mine.png', O, [cv2.IMWRITE_PNG_COMPRESSION, 1]); np.save(f'{TAHTA}/164v_etiket.npy', etiket()); BY.piramit('164v', O)
