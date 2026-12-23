"""F2 sahnesinin kendi parçaları: python s_F2_parca.py el | ip | kral | kesik
  sF2_el        altın çizgiyle uzanan el (Jean-Baptiste Greuze, Study of a Hand, yaklaşık 1760-80, Met 785410, CC0): konturu izlendi, tebeşir gölgesi gravür taramasına çevrildi
  sF2_ip_doku   bükümlü altın ipin düz dokusu (portre_el.halat fırçasıyla, l_ip_bag ile aynı boya); çalışırken eğriye sarılır (s_F2_ip.py)
  sF2_kral      kralın portre gövdesi, asasız (p_priamos_govde'den; asanın yeri yaka ve kumaşla kapatıldı)"""
import sys, os, json, math, cv2, numpy as np
f32 = np.float32
VERI = os.environ.get('TRUVA_VERI', '/tmp/claude-0/s/168265060195/scratchpad/truva'); BAK = VERI+'/sahne_F2/'; PARCA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'parca')+'/'
# ---------- altın el
EL = [(-260, 1900), (0, 1690), (150, 1580), (330, 1450), (500, 1310), (600, 1200), (700, 1085), (780, 988), (850, 925), (900, 850), (940, 790), (985, 722), (1030, 652), (1082, 594), (1098, 540), (1108, 470), (1128, 410), (1152, 362), (1192, 316), (1238, 278), (1290, 254), (1332, 240), (1364, 240), (1384, 264), (1380, 298), (1350, 328), (1312, 348), (1282, 382), (1262, 434), (1242, 490), (1236, 546)]
EL2 = [(1236, 546), (1280, 500), (1320, 440), (1356, 382), (1402, 336), (1452, 306), (1530, 292), (1620, 286), (1680, 286), (1704, 314), (1700, 346), (1668, 366), (1610, 376), (1552, 392), (1508, 422), (1476, 470), (1440, 546)]
EL3 = [(1440, 546), (1490, 508), (1540, 466), (1600, 440), (1680, 415), (1760, 396), (1840, 383), (1900, 377), (1945, 364), (1974, 374), (1985, 405), (1966, 446), (1920, 476), (1850, 506), (1772, 540), (1700, 566)]
EL4 = [(1700, 566), (1752, 582), (1792, 618), (1838, 650), (1842, 670), (1800, 690), (1742, 696), (1700, 712), (1642, 762), (1600, 790), (1560, 830), (1522, 872), (1504, 910), (1500, 952)]
EL5 = [(1500, 952), (1532, 928), (1582, 902), (1650, 890), (1730, 888), (1778, 900), (1790, 926), (1780, 966), (1740, 1006), (1680, 1036), (1610, 1066), (1550, 1096), (1490, 1130), (1420, 1158), (1300, 1180), (1200, 1196), (1140, 1218), (1096, 1262), (1040, 1332), (980, 1396), (930, 1462), (890, 1530), (840, 1640), (760, 1800), (640, 2000)]
def el():
    from masal_arac import Tuval, kaydet, egri, cokgen, gurultu, sg
    im = cv2.imread(VERI+'/kaynak/insan/el_uzanan_met785410.jpg')[400:2050, 280:2350]; im = cv2.flip(cv2.rotate(im, cv2.ROTATE_180), 1); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(f32); g = g/cv2.GaussianBlur(cv2.dilate(g, np.ones((61, 61))), (0, 0), 60)
    pay = (300, 0, 0, 400); g = cv2.copyMakeBorder(g, 0, pay[3], pay[0], 0, cv2.BORDER_CONSTANT, value=1.); h, w = g.shape; ot = np.array((pay[0], 0.)); T = lambda P: np.asarray(P, float)+ot
    dis = [egri(T(q), 220) for q in (EL, EL2, EL3, EL4, EL5)]; kon = np.vstack(dis); M = cokgen(h, w, kon)
    # tebeşir gölgesi: yumuşak karanlık; kenara yakın yerler güçlenir
    D = np.clip((.90-g)/.42, 0, 1)*M; ic = cv2.erode(M, np.ones((9, 9))); D = cv2.GaussianBlur(D*ic, (0, 0), 7)/np.maximum(cv2.GaussianBlur(ic, (0, 0), 7), .05); dt = cv2.distanceTransform((M > .5).astype(np.uint8), cv2.DIST_L2, 5); yy, xx = np.mgrid[0:h, 0:w].astype(f32)
    D = np.clip(D+.34*np.exp(-dt/26)*sg((yy-xx*.55), 260, 700), 0, 1); D = D*(1-.9*sg(yy, 1500, 1720)); D = np.maximum(D, .50*np.exp(-dt/34)*sg(yy, 1180, 1500)*(xx < 800+300))      # alt kenarda ve bilekten geride kendi gölgesi
    # tarama yönü: en yakın kontur noktasının yay uzunluğu -> çizgiler kenardan içeri, hafif yatık
    lab = np.ones((h, w), np.uint8); q = np.round(kon).astype(int); s = np.r_[0, np.cumsum(np.hypot(*np.diff(kon, axis=0).T))]; [cv2.line(lab, tuple(map(int, q[i])), tuple(map(int, q[i+1])), 0, 1) for i in range(len(q)-1)]
    _, L = cv2.distanceTransformWithLabels(lab, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); z = lab == 0; n = L[z]; ys, xs = np.nonzero(z); yk = np.zeros(L.max()+1, f32); from_ = np.array([s[np.argmin((kon[:, 0]-x)**2+(kon[:, 1]-y)**2)] for x, y in zip(xs, ys)], f32); yk[n] = from_; fi = yk[L]; cs, sn = cv2.GaussianBlur(np.cos(fi/60), (0, 0), 5), cv2.GaussianBlur(np.sin(fi/60), (0, 0), 5)
    adim = 11.5; faz = (fi+dt*.75+6*gurultu(h, w, 260, 3))/adim; tri = np.abs((faz % 1)-.5)*2; kal = np.clip(D*1.35-.10, 0, .86); ink = np.clip((tri-(1-kal))*adim/2.6, 0, 1)*(kal > .02)*M
    faz2 = (fi-dt*1.1+300)/(adim*1.1); tri2 = np.abs((faz2 % 1)-.5)*2; k2 = np.clip((D-.52)*1.5, 0, .55); ink = np.maximum(ink, np.clip((tri2-(1-k2))*adim/2.6, 0, 1)*(k2 > .02)*M); ink *= sg(dt, 2, 7)
    sc = .56; tv = Tuval(w*sc, h*sc, 2.0); tv.koy(ink, 0, 0, sc, ort=None); q = lambda P: np.asarray(P, float)*sc
    for d_, kl in zip(dis, ([3.4, 4.2, 3.6, 4.4, 3.4], [3.2, 4.4, 3.2], [3.4, 4.8, 3.4], [3.2, 4.4, 3.4], [3.4, 4.6, 5., 4.4, 4.])): tv.cizgi(q(d_), kl, uc=(.8, .8), titre=.35, tohum=3)
    c = lambda P, kl, **k: tv.cizgi(q(egri(T(P), 60)), kl, uc=(.12, .12), pay=.35, **k)
    c([(1500, 672), (1545, 636), (1595, 600), (1645, 577), (1700, 566)], [2.4, 4., 3.6])                       # işaret parmağı önde
    c([(1898, 384), (1896, 414), (1914, 432), (1944, 428), (1972, 398)], [1.6, 2.4, 1.8]); c([(1700, 942), (1708, 978), (1738, 992), (1772, 964), (1782, 934)], [1.6, 2.6, 1.8]); c([(1702, 940), (1730, 920), (1766, 912)], 1.6); c([(1652, 296), (1650, 322), (1672, 338), (1700, 330)], 1.7); c([(1340, 250), (1340, 276), (1358, 286), (1380, 276)], 1.7); c([(1800, 630), (1796, 654), (1812, 668), (1838, 660)], 1.7)      # tırnaklar
    for a, b in (((1300, 330), (1322, 300)), ((1520, 320), (1530, 296)), ((1560, 330), (1566, 300)), ((1690, 440), (1700, 416)), ((1726, 440), (1734, 408)), ((1640, 610), (1668, 584)), ((1664, 630), (1694, 588)), ((1590, 960), (1604, 916)), ((1616, 968), (1632, 908))): m = ((a[0]+b[0])/2+7, (a[1]+b[1])/2+3); c([a, m, b], [.8, 2., .8])
    c([(1130, 610), (1090, 700), (1030, 800), (985, 870)], [.6, 2., .6]); c([(1330, 590), (1240, 690), (1130, 800), (1050, 890)], [.6, 2.4, .6]); c([(1420, 640), (1330, 740), (1220, 850)], [.6, 2.2, .6]); c([(1490, 700), (1440, 800), (1330, 930)], [.6, 1.8, .6])      # sırttaki kirişler
    tv.dolu(q(kon)); mil = tuple(float(v) for v in q(T([(1000, 1090)]))[0]); uc_ = {k: [round(float(v), 1) for v in q(T([p]))[0]] for k, p in dict(orta=(1985, 392), isaret=(1845, 662), bilek_ust=(880, 885), bilek_alt=(1128, 1226), avuc=(1330, 860)).items()}
    kaydet('sF2_el', tv, tuple(q(T([(500, 1500)]))[0]), tuple(q(T([(1985, 392)]))[0]), 0, 0, mil=mil, bilgi=dict(uc=uc_, kaynak='Greuze, Study of a Hand, Met 785410, CC0'))
# ---------- ip dokusu
def ip():
    """8 px/birim; genişlik 5.6 birim ip + koyu kenar. 640 birim uzunluk, uçları birbirine uyar (büküm adımı tam bölünür)."""
    import portre_boya as B
    w = 5.6; bur = w*.62; n = 180; L = bur*n; P = B.Ressam(1000, 2000, 1000+60, 2010); k = 8
    class Duz(B.Ressam):
        def __init__(s, x0, y0, x1, y1): s.T = B.Tuval(x0, y0, x1, y1, k); s.k = k; s.h, s.w = s.T.h, s.T.w; s.T.C = np.zeros((s.h, s.w, 3), f32); s.kn = B.gurultu(s.h, s.w, 72, 77); s.cn = B.gurultu(s.h, s.w, 1.6, 5)*.55+B.gurultu(s.h, s.w, 4, 6)*.45; s.A = np.zeros((s.h, s.w), f32); s.SM = s.A.copy()
    P = Duz(-20, -6, L+20, 6); P.taban((.10, .075, .085)); import portre_el as E; E.halat(P, [(-18, 0), (L*.25, 0), (L*.5, 0), (L*.75, 0), (L+18, 0)], w, 71); C, _ = P.dokusu(7, .66); C = np.clip(C, 0, 1); al = np.clip((w/2+.95-np.abs((np.mgrid[0:P.h, 0:P.w][0]+.5)/k-6))*k*.8+.5, 0, 1).astype(f32); im = (np.dstack([C, al])*255+.5).astype(np.uint8); im = im[:, 20*k:20*k+int(round(L*k))]
    cv2.imwrite(PARCA+'sF2_ip_doku.png', im, [cv2.IMWRITE_PNG_COMPRESSION, 9]); json.dump(dict(olcek=k, w=w, boy=L, yari=6.), open(PARCA+'sF2_ip_doku.json', 'w')); print(im.shape); q = im[..., :3]*(im[..., 3:]/255.)+np.array((90, 30, 90))*(1-im[..., 3:]/255.); cv2.imwrite(BAK+'ip_doku.jpg', np.vstack([q[:, :1600], q[:, 1600:3200], q[:, -1600:]]).astype(np.uint8), [1, 92])
if __name__ == '__main__': [globals()[a]() for a in sys.argv[1:]]
