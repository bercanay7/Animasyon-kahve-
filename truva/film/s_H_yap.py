"""H sahnesinin kendi parçaları (sH_*): gravürden kesilip mineye boyanan yılan (önden baş, yandan baş, ibik, gövde şeridi), ikinci oğul, şapka, kâse.
Kaynaklar: Goltzius 1588 (AIC 102164, CC0): önden baş ve ibik · Baudous y.1589 (Met 398703, CC0): yandan baş · Wellcome V0022454 (PDM): gövdenin pulları · gerçek levha (Cleveland 1974.40, CC0): şapka, deniz · x_kisi_01 (Met, CC0): ikinci oğul.
  python s_H_yap.py on | yan | ibik | govde | ogul | sapka | kap | deniz      (önce s_H_buyut.py)"""
import sys, os, json, numpy as np, cv2
from motor import KLASOR, VERI, f32, egri
HAM = f'{VERI}/sahne_H/ham/'; D = f'{VERI}/sahne_H/'
R = lambda *q: np.array(q, f32)
SIYAH = R(.085, .070, .070); ALT0, ALT1, ALT2 = R(.10, .26, .42), R(.26, .54, .74), R(.52, .78, .92)
RAMPA = dict(yesil=(R(.060, .050, .022), R(.230, .235, .055), R(.50, .56, .17), R(.80, .88, .52)),           # derin, orta, ışık, en açık (BGR)
             kizil=(R(.030, .018, .10), R(.045, .030, .40), R(.085, .075, .74), R(.30, .42, .96)),
             karin=(R(.16, .13, .13), R(.42, .37, .38), R(.72, .69, .70), R(.93, .92, .93)))
def sg(x, a, b): u = np.clip((x-a)/(b-a), 0, 1); return u*u*(3-2*u)
def lerp(a, b, u): return a+(b-a)*u
def ramp(u, C): u = np.clip(u, 0, 1)[..., None]*3; return np.where(u < 1, lerp(C[0], C[1], np.clip(u, 0, 1)), np.where(u < 2, lerp(C[1], C[2], np.clip(u-1, 0, 1)), lerp(C[2], C[3], np.clip(u-2, 0, 1))))
def maske(h, w, P, yum=1.6, sis=0):
    m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round(np.asarray(P, np.float64)*16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    if sis: m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*sis+1,)*2)) if sis > 0 else cv2.erode(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (-2*sis+1,)*2))
    return cv2.GaussianBlur(m.astype(f32)/255, (0, 0), yum) if yum else m.astype(f32)/255
def gur(h, w, olcek, tohum):
    r = np.random.default_rng(tohum); g = cv2.GaussianBlur(r.normal(size=(int(h/olcek)+4, int(w/olcek)+4)).astype(f32), (0, 0), .9); g = cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC); return (g-g.mean())/g.std()
def boya(g, C, sig=15., koyuluk=.0, altin=.55, tohum=1, esik=(.18, .84), isik=None):
    """gravür grisi (0..1, kâğıt açık) -> mine: ton = çizgilerin ortalaması, çizgi siyah kalır, ışıklı yerde kâğıt aralıkları altın fırça olur. isik: ek ışık alanı 0..1"""
    n = np.clip((g-esik[0])/(esik[1]-esik[0]), 0, 1); t = cv2.GaussianBlur(n, (0, 0), sig); t2 = cv2.GaussianBlur(n, (0, 0), sig*3.2); T = np.clip(.62*t+.38*t2-koyuluk, 0, 1); T = T if isik is None else np.clip(T*(.55+.75*isik), 0, 1)
    h, w = g.shape; q = gur(h, w, 46, tohum); k = ramp(.10+.92*T+.05*q, C); ac = ramp(np.clip(.34+.86*T+.05*q, 0, 1), C); d = sg(n, .30, .80)[..., None]; F = k*(.30+.40*T[..., None])*(1-d)+ac*d; F = lerp(F, np.broadcast_to(SIYAH, F.shape), (sg(1-n, .52, .92)*(.92-.22*T))[..., None])
    a = sg(T, .40, .66)*sg(n, .60, .95)*sg(q+.6*gur(h, w, 13, tohum+5), -.35, .75)*altin; F = lerp(F, lerp(ALT1, ALT2, sg(T, .5, .95)[..., None]), a[..., None]); return F.astype(f32)
def yaz(ad, F, al, olcek, x0, y0, mil, kaynak, **ek):
    ys, xs = np.where(al > .004); a, b, c, d = max(0, ys.min()-3), ys.max()+4, max(0, xs.min()-3), xs.max()+4; F, al = F[a:b, c:d], al[a:b, c:d]
    cv2.imwrite(f'{KLASOR}/{ad}.png', np.dstack([np.clip(F*255+.5, 0, 255), np.clip(al*255+.5, 0, 255)]).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 6]); json.dump(dict(olcek=olcek, x0=x0+c/olcek, y0=y0+a/olcek, mil=list(mil), kaynak=kaynak, **ek), open(f'{KLASOR}/{ad}.json', 'w')); print(ad, F.shape, olcek)
def mor(ad, o, s=1.):
    im = cv2.imread(f'{KLASOR}/{ad}.png', -1); a = im[..., 3:]/255.; c = im[..., :3]*a+np.array((110, 80, 120))*(1-a); cv2.imwrite(o, cv2.resize(c, None, fx=s, fy=s, interpolation=cv2.INTER_AREA).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
# ---------- önden baş (Goltzius). Noktalar büyütülmüş kesitin 1988 genişliğindeki görünüşünden; Q ile 4x piksele gider
Q = lambda P: np.asarray(P, np.float64)*2120/1988
KAFA = [(1160, 300), (1175, 274), (1205, 276), (1228, 310), (1285, 326), (1340, 345), (1380, 378), (1420, 435), (1455, 490), (1480, 540), (1495, 590), (1502, 650), (1498, 710), (1496, 770), (1512, 830), (1535, 868), (1550, 912), (1554, 965), (1548, 1005), (1522, 1032), (1497, 1058), (1488, 1100), (1482, 1150), (1472, 1200), (1458, 1240), (1456, 1285), (1440, 1332), (1410, 1376), (1370, 1410), (1330, 1430), (1296, 1448), (1290, 1482), (1268, 1522), (1236, 1562), (1216, 1592), (1206, 1632), (1180, 1668), (1150, 1692), (1128, 1716), (1112, 1760), (1098, 1806), (1040, 1812), (960, 1802), (880, 1794), (792, 1778), (742, 1738), (690, 1690), (650, 1640), (622, 1590), (618, 1540), (624, 1482), (630, 1448), (604, 1402), (588, 1350), (566, 1306), (542, 1290), (540, 1262), (562, 1243), (604, 1238), (622, 1204), (586, 1150), (562, 1100), (550, 1040), (548, 980), (555, 920), (566, 868), (582, 820), (610, 776), (650, 742), (700, 700), (760, 676), (792, 650), (794, 616), (780, 586), (758, 556), (734, 520), (728, 500), (752, 468), (802, 440), (862, 413), (932, 392), (1000, 358), (1062, 332), (1122, 316)]
YUZG_SOL = [(95, 796), (104, 850), (112, 905), (132, 965), (166, 1020), (205, 1080), (180, 1140), (230, 1185), (300, 1228), (380, 1252), (460, 1246), (530, 1216), (580, 1176), (600, 1120), (585, 1040), (560, 990), (500, 966), (470, 930), (440, 890), (400, 868), (372, 838), (357, 822), (346, 860), (350, 905), (330, 890), (290, 840), (262, 772), (236, 748), (222, 742), (212, 780), (208, 830), (212, 880), (190, 900), (150, 890), (120, 850)]
YUZG_SAG = [(1900, 1040), (1908, 1080), (1897, 1150), (1874, 1230), (1866, 1300), (1862, 1352), (1846, 1386), (1812, 1430), (1760, 1478), (1704, 1508), (1650, 1536), (1616, 1566), (1560, 1586), (1480, 1580), (1405, 1552), (1362, 1512), (1332, 1462), (1352, 1420), (1400, 1376), (1440, 1326), (1452, 1290), (1500, 1262), (1556, 1222), (1600, 1190), (1610, 1214), (1650, 1192), (1684, 1192), (1684, 1228), (1668, 1282), (1722, 1262), (1790, 1204), (1846, 1134), (1880, 1070)]
def on():
    g = cv2.imread(HAM+'on.png', 0).astype(f32)/255; h, w = g.shape; al = maske(h, w, egri(Q(KAFA+KAFA[:1]), 900)); F = boya(g, RAMPA['yesil'], 15, .02, .55, 3)
    y = Q([(0, 1700)])[0, 1]; yy, xx = np.mgrid[0:h, 0:w].astype(f32); n = np.clip((g-.2)/.6, 0, 1)
    dis = maske(h, w, Q([(690, 1640), (760, 1668), (870, 1668), (950, 1694), (1040, 1712), (1120, 1716), (1150, 1700), (1140, 1760), (1105, 1830), (960, 1830), (780, 1800), (700, 1730)]), 2.); F = lerp(F, lerp(R(.035, .022, .11), R(.90, .92, .93), sg(cv2.GaussianBlur(n, (0, 0), 1.2), .45, .72)[..., None]), dis[..., None])      # dişler beyaz, arası koyu kızıl
    for (ex, ey, a, b, rt, s) in ((694, 1012, 46, 43, 0., -1), (1440, 1146, 50, 52, .15, 1)):      # göz: kan ve ateş (Vergilius: "ardentisque oculos suffecti sanguine et igni")
        c = Q([(ex, ey)])[0]; k = 2120/1988; dx, dy = (xx-c[0])/k, (yy-c[1])/k; dx, dy = dx*np.cos(rt)+dy*np.sin(rt), -dx*np.sin(rt)+dy*np.cos(rt); r = np.sqrt((dx/a)**2+(dy/b)**2); ir = 1-sg(r, .86, 1.0); renk = lerp(R(.12, .60, 1.0), R(.03, .10, .62), sg(r, .15, .95)[..., None])*(1.05-.35*sg(-dy/b, .1, .9))[..., None]; isin = .86+.14*np.sin(np.arctan2(dy, dx)*22); F = lerp(F, renk*isin[..., None], ir[..., None]); ya = 1-sg(np.abs(dx)/(a*.17*np.sqrt(np.clip(1-(dy/(b*.86))**2, 0, 1))+.01), .8, 1.15); F = lerp(F, SIYAH*.6, (ya*ir)[..., None]); hal = np.exp(-((r-.98)/.07)**2); F = lerp(F, SIYAH, (hal*.95)[..., None]); pr = np.exp(-(((dx+a*.36)/(a*.16))**2+((dy+b*.36)/(b*.16))**2)); F = lerp(F, R(.97, .98, 1.), pr[..., None])
    ken = 1-sg(cv2.distanceTransform((al > .5).astype(np.uint8), cv2.DIST_L2, 5), 4, 11); F = lerp(F, SIYAH, (ken*.92)[..., None])
    m = Q([(1050, 1050)])[0]/4; yaz('sH_bas_on', F, al, 4, 0, 0, m, 'Goltzius 1588, AIC 102164, CC0', goz=[[float(v) for v in Q([(694, 1012)])[0]/4]+[24], [float(v) for v in Q([(1440, 1146)])[0]/4]+[26]]); mor('sH_bas_on', D+'p_on.jpg', .5)
    for ad, P in (('sH_yuzgec_sol', YUZG_SOL), ('sH_yuzgec_sag', YUZG_SAG)):
        a2 = maske(h, w, egri(Q(P+P[:1]), 600)); G = boya(g, RAMPA['kizil'], 13, -.10, .60, 7); G = lerp(G, R(.03, .02, .16), (sg(1-n, .5, .95)*.55)[..., None]); ken = 1-sg(cv2.distanceTransform((a2 > .5).astype(np.uint8), cv2.DIST_L2, 5), 3, 9); G = lerp(G, SIYAH, (ken*.9)[..., None]); mil = Q([(560, 1120)] if 'sol' in ad else [(1400, 1400)])[0]/4; yaz(ad, G, a2, 4, 0, 0, mil, 'Goltzius 1588, AIC 102164, CC0'); mor(ad, D+f'p_{ad}.jpg', .5)
if __name__ == '__main__':
    for a in sys.argv[1:]: globals()[a]()
