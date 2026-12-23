"""L sahnesinin kendi parçaları: python s_L_parca.py [asil ortu harf]   -> ../parca/sL_*.png/.json
  asil   altın çizgiyle Akhilleus: uçan pelerin, kaldırılmış kalkan, sorguç; sağa atılır. Kaynak: Giuseppe Maria Mitelli, 1663 (Rijksmuseum RP-P-OB-36.518, Public Domain Mark 1.0)
  harf   levhadaki SVNON'un beş harfi, altın (sL_harf_0..4)
  ortu   164v_z'de surun dibindeki molozu örten çimen (duvar yıkılmadan önce tuğla yerde durmasın)"""
import sys, json, numpy as np, cv2
f32 = np.float32
ASIL = [(1290, 293), (1395, 325), (1475, 430), (1502, 500), (1500, 425), (1540, 372), (1620, 372), (1690, 418), (1745, 470), (1742, 540), (1702, 592), (1664, 640), (1702, 722), (1738, 800), (1742, 872), (1702, 892), (1684, 935), (1652, 965), (1640, 1005), (1655, 1045), (1705, 1125), (1712, 1205), (1660, 1262), (1618, 1325), (1590, 1375), (1600, 1405), (1665, 1445), (1722, 1532), (1752, 1640), (1722, 1722), (1650, 1772), (1552, 1792), (1540, 1840), (1560, 1900), (1585, 2010), (1606, 2200), (1622, 2400), (1650, 2470), (1692, 2540), (1682, 2582), (1642, 2602), (1650, 2700), (1662, 2800), (1702, 2880), (1800, 2930), (1902, 2972), (1900, 3002), (1780, 3032), (1602, 3012), (1580, 2962), (1592, 2900), (1560, 2780), (1522, 2662), (1470, 2642), (1412, 2592), (1402, 2522), (1430, 2440), (1420, 2300), (1392, 2180), (1350, 2085),
        (1240, 2082), (1100, 2060), (1040, 2130), (960, 2205), (875, 2300), (802, 2370), (792, 2432), (780, 2502), (700, 2522), (622, 2502), (592, 2600), (530, 2722), (470, 2792), (440, 2832), (380, 2872), (322, 2862), (312, 2800), (362, 2762), (402, 2740), (432, 2700), (482, 2620), (542, 2502), (540, 2432), (545, 2332), (562, 2282), (642, 2200), (762, 2100), (812, 2050), (722, 2022), (642, 1952), (592, 1872), (592, 1832), (650, 1782), (682, 1722), (640, 1692), (560, 1702), (502, 1682), (457, 1652), (560, 1650), (562, 1622), (662, 1622), (752, 1600), (602, 1562), (532, 1482), (442, 1352), (402, 1262), (392, 1182), (422, 1042), (482, 942), (562, 862), (682, 802), (782, 772), (882, 782), (962, 822), (1030, 842), (1032, 760), (1042, 640), (1082, 502), (1142, 392), (1212, 322)]
def asil():
    from masal_arac import Tuval, kaydet; from masal_yap import figur
    m = .5; kutu = (230, 200, 1980, 3120); ink, ort = figur('insan/kassandra_surukleniyor_r200234467.jpg', kutu, ASIL, m=m, acik=.80, koyu=.42, pen=300, oturma=14, kont=0., yum_=2.); boy = 760; sc = boy/ink.shape[0]; en = ink.shape[1]*sc; tv = Tuval(en+20, boy+20, 2.2); tv.koy(ink, 10, 10, sc, ort=ort); tv.o = (cv2.warpAffine(ort.astype(f32), tv.M, (tv.w, tv.h))*255).clip(0, 255).astype(np.uint8)
    q = lambda x, y: ((x-kutu[0])*m*sc+10, (y-kutu[1])*m*sc+10); kaydet('sL_asil', tv, q(330, 2830), q(1720, 480), 0, 0, mil=q(1500, 2980), koyuluk=.30); return tv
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
if __name__ == '__main__': [globals()[a]() for a in (sys.argv[1:] or ('asil', 'ortu', 'harf'))]
