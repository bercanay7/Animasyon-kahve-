"""K ve N sahnelerinin kendi parçaları: python s_K_parca.py [ad ...]  -> ../parca/sK_*.png/.json, ../parca/sN_*.png/.json
  gemi    k_direk'teki dört gemi ayrı ayrı (sK_gemi_1..4, soldan sağa), 156v koordinatında
  yama    166r'deki şerefeli ince kulenin tepesini ağaçla örten yama (küçük boyda minare okunuyordu)
  kapi    166r'nin büyük kapısının ahşap kanadı (sN_kapi) ve arkasındaki karanlık kemer (sN_kemer)"""
import sys, json, numpy as np, cv2
from motor import levha, KLASOR
f32 = np.float32
def yaz(ad, im, k, x0, y0, mil, **ek):
    cv2.imwrite(f'{KLASOR}/{ad}.png', im, [cv2.IMWRITE_PNG_COMPRESSION, 7]); json.dump(dict(olcek=k, x0=float(x0), y0=float(y0), mil=[float(v) for v in mil], **ek), open(f'{KLASOR}/{ad}.json', 'w')); print(ad, im.shape, mil)
def cokgen(h, w, P, k, x0, y0, tuy=0.):
    m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round((np.asarray(P, np.float64)-(x0, y0))*k*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(m, (0, 0), tuy*k) if tuy else m
def kirp(im, k, x0, y0, pay=3):
    ys, xs = np.where(im[..., 3] > 6); a, b, c, d = max(0, xs.min()-pay), max(0, ys.min()-pay), xs.max()+pay, ys.max()+pay; return im[b:d, a:c], x0+a/k, y0+b/k
def gemi():
    im = cv2.imread(f'{KLASOR}/k_direk.png', -1); j = json.load(open(f'{KLASOR}/k_direk.json')); k, x0, y0 = j['olcek'], j['x0'], j['y0']; h, w = im.shape[:2]      # parça pikseli = 4*(x-x0)
    L = {1: [(-5, -5), (118, -5), (118, 205), (-5, 205)],
         2: [(119, -5), (183, -5), (184, 62), (190, 88), (194, 101), (189, 108), (192, 120), (199, 142), (202, 146), (208.5, 145), (208.6, 158), (206.6, 165), (205, 205), (119, 205)],
         3: [(183, -5), (184, 62), (190, 88), (194, 101), (189, 108), (192, 120), (199, 142), (202, 146), (208.5, 145), (208.6, 158), (206.6, 165), (205, 205), (276.5, 205), (276.5, 158.5), (270, 157), (268, 152), (262, 138), (253, 106), (251.5, 93), (252.5, 60), (250, -5)],
         4: [(250, -5), (252.5, 60), (251.5, 93), (253, 106), (262, 138), (268, 152), (270, 157), (276.5, 158.5), (276.5, 205), (355, 205), (355, -5)]}
    g = im.copy(); g[:int(146.5*k)] = 0; g[:, int(118*k):] = 0; g[cokgen(h, w, [(x+x0, y+y0) for x, y in ((9, 100), (82, 100), (79, 158), (9, 158.8))], k, x0, y0) > 128] = 0      # birinci geminin boş teknesi
    for i, P in L.items():
        m = cokgen(h, w, [(x+x0, y+y0) for x, y in P], k, x0, y0); q = im.copy(); q[..., 3] = (q[..., 3].astype(int)*m.astype(int)//255).astype(np.uint8)
        if i > 2:                                      # kesikte yarım kalan tekne yerine bütün tekne
            q[int(159*k):] = 0; q[int(145*k):, :int((219 if i == 3 else 279)*k)] = 0; dx = int(((240 if i == 3 else 300)-48)*k); t = np.roll(g, dx, 1); al = t[..., 3:].astype(f32)/255; q = np.dstack([q[..., :3]*(1-al)+t[..., :3]*al, np.maximum(q[..., 3], t[..., 3])]).astype(np.uint8)
        n, e, st, _ = cv2.connectedComponentsWithStats((q[..., 3] > 40).astype(np.uint8)); ana = 1+int(np.argmax(st[1:, 4])); q[cv2.dilate((e == ana).astype(np.uint8), np.ones((5, 5), np.uint8)) == 0] = 0
        q, a, b = kirp(q, k, x0, y0); yaz(f'sK_gemi_{i}', q, k, a, b, (a+q.shape[1]/k/2, b+q.shape[0]/k-3))
def yama():
    P = [d for d in levha('166r_z').d if d[0] == 4][0]; k, ox, oy, A = P[:4]; x0, y0, x1, y1 = 496, 172, 556, 274; al = lambda dx, dy: np.asarray(A[int((y0+dy-oy)*k):int((y1+dy-oy)*k), int((x0+dx-ox)*k):int((x1+dx-ox)*k)]).copy()
    S = al(42, -6); h, w = S.shape[:2]; m = cokgen(h, w, [(503, 268), (503, 236), (508, 228), (502, 206), (501, 192), (514, 178), (528, 178), (535, 196), (533, 226), (546, 234), (546, 268)], k, x0, y0, .9); yaz('sK_yama', np.dstack([S, m]), k, x0, y0, ((x0+x1)/2, (y0+y1)/2))
    P2 = (146, 352, 190, 412); x0, y0, x1, y1 = P2; S = al(40, 6); h, w = S.shape[:2]; m = cokgen(h, w, [(154, 406), (152, 380), (156, 362), (168, 354), (180, 362), (184, 380), (184, 406)], k, x0, y0, 1.1); yaz('sK_yama2', np.dstack([S, m]), k, x0, y0, ((x0+x1)/2, (y0+y1)/2))
KEMER = [(700, 1419), (700, 1272), (703, 1262), (707, 1252), (713, 1240), (720, 1229.5), (730, 1219.5), (742, 1211.5), (756, 1207), (772, 1205.5), (788, 1206), (799, 1209), (808, 1217), (815, 1229), (820.5, 1242), (823.5, 1256), (824, 1272), (824, 1419)]
def kapi():
    P = [d for d in levha('166r_z').d if d[0] == 4][0]; k, ox, oy, A = P[:4]; x0, y0, x1, y1 = 694, 1200, 830, 1419; S = np.asarray(A[int((y0-oy)*k):int((y1-oy)*k), int((x0-ox)*k):int((x1-ox)*k)]).copy(); h, w = S.shape[:2]; m = cokgen(h, w, KEMER, k, x0, y0, .15); yaz('sN_kapi', np.dstack([S, m]), k, x0, y0, (824, 1419))
    n = cv2.GaussianBlur(np.random.default_rng(4).normal(size=(h, w)).astype(f32), (0, 0), 9)*14; C = np.clip(np.dstack([np.full((h, w), v, f32) for v in (13, 9, 9)])+n[..., None], 2, 40).astype(np.uint8); yaz('sN_kemer', np.dstack([C, m]), k, x0, y0, (762, 1419))
def oku(ad): return cv2.imread(f'{KLASOR}/{ad}.png', -1), json.load(open(f'{KLASOR}/{ad}.json'))
def yen():
    """l_el_surgu'nun yeşil yeni ayrı: sola kaydırılınca bilekteki izi örter, 0'da alttakiyle aynıdır (sağ ucu yumuşak biter)"""
    im, j = oku('l_el_surgu'); k, x0, y0 = j['olcek'], j['x0'], j['y0']; h, w = im.shape[:2]
    P = [(105.6, 1.5), (118, -1), (150, 4), (185, 9), (215, 15), (262, 24), (262, 140), (225, 124), (190, 109), (158, 95), (128, 83), (110, 75), (98, 72), (88, 65), (87.6, 61.6), (95.2, 55), (102, 47.5), (106.8, 38), (109.6, 26), (109, 13)]
    m = np.maximum(cokgen(h, w, P, k, x0, y0), np.maximum(cokgen(h, w, [(90, 9), (93, 1), (99, -3), (108, -3), (108, 13)], k, x0, y0), cokgen(h, w, [(95.5, 55), (88, 66), (80, 60), (78, 49)], k, x0, y0)))
    X = np.arange(w)/k+x0; u = np.clip((258-X)/70, 0, 1); q = im.copy(); q[..., 3] = (q[..., 3].astype(f32)*m/255*(u*u*(3-2*u))[None]).astype(np.uint8); q, a, b = kirp(q, k, x0, y0); yaz('sK_yen', q, k, a, b, (109, 26))
def bekcibas():
    im, j = oku('y_adam_1'); k, x0, y0 = j['olcek'], j['x0'], j['y0']; h, w = im.shape[:2]; m = cokgen(h, w, [(806, 955), (920, 950), (920, 1150), (770, 1150), (785, 1066), (797, 1052), (806, 1042), (806, 1000)], k, x0, y0); Y = np.arange(h)/k+y0; u = np.clip((1148-Y)/18, 0, 1); q = im.copy(); q[..., 3] = (q[..., 3].astype(f32)*m/255*u[:, None]).astype(np.uint8); q, a, b = kirp(q, k, x0, y0); yaz('sK_bekci_bas', q, k, a, b, (846, 1060))
def nobetci():
    """y_adam_1'in ateş sepetli sırığı çıkarılmış hâli: elinden mızrağı kaymış gece nöbetçisi (mızrağı s_K_gece.mizrak canlı çizer)"""
    im, j = oku('y_adam_1'); k, x0, y0 = j['olcek'], j['x0'], j['y0']; h, w = im.shape[:2]
    ust = [(780, 840), (850, 840), (850, 884), (816, 890), (809, 940), (806, 1000), (790, 1050), (776, 1082), (768.2, 1088.4), (766.4, 1094), (765.4, 1112.6), (757.6, 1113.6), (753.5, 1107.5), (752, 1080), (748, 1000)]; alt = [(741.6, 1165.8), (750.2, 1164.8), (753, 1174), (712, 1370), (684, 1370), (733.5, 1174)]
    m = np.maximum(cokgen(h, w, ust, k, x0, y0), cokgen(h, w, alt, k, x0, y0)); m = cv2.GaussianBlur(m, (0, 0), 1.); q = im.copy(); q[..., 3] = (q[..., 3].astype(f32)*(1-m.astype(f32)/255)).astype(np.uint8)
    n, e, st, _ = cv2.connectedComponentsWithStats((q[..., 3] > 40).astype(np.uint8)); ana = 1+int(np.argmax(st[1:, 4])); q[cv2.dilate((e == ana).astype(np.uint8), np.ones((5, 5), np.uint8)) == 0] = 0; q, a, b = kirp(q, k, x0, y0); yaz('sK_nobetci', q, k, a, b, (845, 1394))
def karagemi():
    """s_gemi'nin su şeridi olmayan hâli: gece denizinde kara siluet"""
    im, j = oku('s_gemi'); k, x0, y0 = j['olcek'], j['x0'], j['y0']; h, w = im.shape[:2]; X = np.arange(w)/k+x0; Y = np.arange(h)/k+y0; ks = 338+1.4*np.sin(X*.16)+.8*np.sin(X*.41+1); m = np.clip((ks[None]-Y[:, None])*k*.6+.5, 0, 1); q = im.copy(); q[..., 3] = (q[..., 3]*m).astype(np.uint8); q, a, b = kirp(q, k, x0, y0); yaz('sK_karagemi', q, k, a, b, (176, 338))
def eller():
    """Kassandra'nın elleri: aynı kadraj, aynı el; ip izi yok, giysi turkuaz ve lacivert"""
    im, j = oku('l_sinon_eller_bos'); k, x0, y0 = j['olcek'], j['x0'], j['y0']; h, w = im.shape[:2]; C = im[..., :3].copy(); q = cv2.cvtColor(C, cv2.COLOR_BGR2HSV); H_, S_, V_ = [q[..., i].astype(int) for i in range(3)]
    el = cokgen(h, w, [(1222, 2290), (1209, 2300), (1216, 2307), (1222, 2320), (1232, 2325), (1238, 2334), (1262, 2318), (1270, 2298), (1284, 2312), (1302, 2324), (1312, 2312), (1322, 2304), (1322, 2296), (1330, 2288), (1322, 2278), (1300, 2258), (1284, 2253), (1268, 2258), (1262, 2270), (1246, 2266), (1230, 2276)], k, x0, y0) > 127
    kiz = el & (S_ > 46) & ((H_ < 26) | (H_ > 160)); kiz = cv2.dilate(kiz.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))) > 0; kiz &= el; kck = cv2.resize(C, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA); km = cv2.resize(kiz.astype(np.uint8), (kck.shape[1], kck.shape[0]), interpolation=cv2.INTER_NEAREST); ip = cv2.resize(cv2.inpaint(kck, cv2.dilate(km, np.ones((3, 3), np.uint8)), 7, cv2.INPAINT_TELEA), (w, h), interpolation=cv2.INTER_CUBIC).astype(f32)
    g = cv2.GaussianBlur(kiz.astype(f32), (0, 0), 2.5)[..., None]; n = cv2.GaussianBlur(np.random.default_rng(8).normal(size=(h, w)).astype(f32), (0, 0), 2.2)[..., None]*14; F = C.astype(f32)*(1-g)+(ip+n)*g
    yes = (~el) & (H_ > 34) & (H_ < 90) & (S_ > 40); bor = (~el) & ((H_ > 150) | (H_ < 8)) & (S_ > 40) & (V_ < 140); yum = lambda m_: cv2.GaussianBlur(m_.astype(f32), (0, 0), 1.6)[..., None]; L = F @ np.array([.114, .587, .299], f32)
    a = yum(yes); F = F*(1-a)+(L[..., None]*np.array((2.55, 1.62, .30), f32)+np.array((10, 5, 2), f32))*a; b = yum(bor); F = F*(1-b)+(L[..., None]*np.array((3.0, .95, .55), f32)+np.array((10, 3, 3), f32))*b
    yaz('sN_eller', np.dstack([np.clip(F, 0, 255).astype(np.uint8), im[..., 3]]), k, x0, y0, j['mil'])
def askerler():
    from motor import egri
    """N02 kapısındaki ordu: aynı yüzlü beş adam ayrı adam olur (sakal, bıyık, ten). basılı gözler silinir; canlı gözü s_N.asker_goz boyar"""
    im = cv2.imread(f'{KLASOR}/g_askerler.png', -1); j = json.load(open(f'{KLASOR}/g_askerler.json')); k, x0, y0 = j['olcek'], j['x0'], j['y0']; F = im[..., :3].astype(f32); h, w = F.shape[:2]; r = np.random.default_rng(5); T = lambda P: (np.asarray(P, np.float64)-(x0, y0))*k
    YUZ = [(799, 1285, (.84, .92, 1.0)), (893, 1282, (1., 1., 1.)), (992, 1240, (.76, .85, .95)), (984, 1279, (.90, .91, .93)), (1144, 1258, (.88, .95, 1.0))]; ak = ((F.min(2) > 92) & (im[..., 3] > 200)).astype(np.uint8); ak = cv2.morphologyEx(ak, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); _, et = cv2.connectedComponents(ak); M = []
    for x, y, ten in YUZ: q = T((x, y)).astype(int); m = (et == et[q[1], q[0]]).astype(np.uint8) if et[q[1], q[0]] else np.zeros((h, w), np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41))); M.append(m); a = cv2.GaussianBlur(m.astype(f32), (0, 0), 1.5)[..., None]; F *= 1-a+a*np.array(ten, f32); print((x, y), int(m.sum()))
    for i, (x, y, en) in enumerate(j['goz']):      # gözler silinir (kaş kalır)
        c = T((x, y+.1)); e = np.zeros((h, w), np.uint8); cv2.ellipse(e, (int(c[0]), int(c[1])), (int(en*.66*k), int(en*.43*k)), 0, 0, 360, 255, -1); a = cv2.GaussianBlur(e.astype(f32)/255, (0, 0), 2.2)[..., None]*M[i//2][..., None]; hal = cv2.dilate(e, np.ones((25, 25), np.uint8)) & ~e; ten = np.median(F[(hal > 0) & (M[i//2] > 0) & (F.min(2) > 110)], 0); F = F*(1-a)+ten*a
    def sakal(i, P, zemin, tel, n=34, boy=4.2, kal=2, haric=None, yon=(.12, 1.)):
        nonlocal F
        m = cv2.GaussianBlur(cokgen(h, w, egri(np.array(list(P)+[P[0]], np.float64), 90), k, x0, y0), (0, 0), 1.2).astype(f32)/255
        if haric: q = np.zeros((h, w), np.uint8); c = T(haric[:2]); cv2.ellipse(q, (int(c[0]), int(c[1])), (int(haric[2]*k), int(haric[3]*k)), 0, 0, 360, 255, -1); m *= 1-cv2.GaussianBlur(q, (0, 0), 1.5).astype(f32)/255
        m *= cv2.GaussianBlur(cv2.dilate(M[i], np.ones((7, 7), np.uint8)).astype(f32), (0, 0), 1.); L = np.zeros((h, w), np.uint8); L2 = np.zeros((h, w), np.uint8); Q = np.array(P); a0, b0 = Q.min(0); a1, b1 = Q.max(0); cx = (a0+a1)/2
        for q in range(n):
            x, y = a0+(a1-a0)*(q+.5)/n+r.normal()*.25, b0-1+(b1-b0)*r.random(); d = np.array((yon[0]+(cx-x)/(a1-a0)*.7, yon[1])); d /= np.linalg.norm(d); nrm = np.array((-d[1], d[0])); u = np.linspace(0, 1, 9); C = T(np.array((x, y))+d*boy*u[:, None]+nrm*(.35*np.sin(u*5+q))[:, None]); cv2.polylines(L if q % 3 else L2, [np.round(C*16).astype(np.int32)], False, 255, kal, cv2.LINE_AA, 4)
        m = m[..., None]; F = F*(1-m)+np.array(zemin, f32)*m
        for q, c in ((L, tel[0]), (L2, tel[1])): a = q.astype(f32)[..., None]/255*m*.9; F = F*(1-a)+np.array(c, f32)*a
    KOYU, KAHVE, ALT = (24, 26, 36), (34, 46, 78), (88, 150, 205)
    sakal(0, [(808.5, 1282), (804.3, 1283.5), (801.5, 1290.3), (796.5, 1294.4), (790.5, 1294.2), (787.5, 1295.5), (794, 1300), (800.5, 1301.5), (806.5, 1294)], KAHVE, (KOYU, ALT), 40)
    sakal(2, [(993, 1242.7), (1000, 1243.6), (1004.5, 1247.6), (999, 1246.9), (993.4, 1245.2), (988.5, 1246.6), (984.8, 1248.2), (987, 1244.2)], KOYU, (KOYU, ALT), 22, 2.6, yon=(.9, .5)); sakal(2, [(988.5, 1250.2), (996.5, 1249.7), (999, 1253), (994, 1257.5), (989.5, 1255)], KOYU, (KOYU, ALT), 14, 3.)
    sakal(3, [(993.5, 1280), (989.3, 1281), (986.8, 1285.6), (983, 1288), (977, 1287.7), (972.8, 1285.5), (974, 1290.5), (980, 1295), (987.5, 1294.5), (992.8, 1289)], (128, 126, 128), ((44, 42, 48), (196, 200, 206)), 34, 3.6)
    sakal(4, [(1162, 1254.5), (1157.6, 1256), (1154.6, 1263), (1149, 1265.2), (1140, 1264.6), (1132.5, 1266), (1128, 1262.5), (1128, 1271), (1136, 1278.5), (1146, 1280), (1155, 1275), (1161.5, 1266)], (22, 28, 48), ((12, 14, 22), ALT), 60, 4.6, haric=(1140.2, 1268.8, 5.4, 1.9))
    yaz('sN_askerler', np.dstack([np.clip(F, 0, 255).astype(np.uint8), im[..., 3]]), k, x0, y0, j['mil'], goz=j['goz'])
if __name__ == '__main__': [globals()[a]() for a in (sys.argv[1:] or ('gemi', 'yama', 'kapi', 'yen', 'bekcibas', 'karagemi', 'eller', 'askerler'))]
