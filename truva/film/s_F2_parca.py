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
EL4 = [(1700, 566), (1756, 574), (1806, 598), (1842, 634), (1842, 672), (1802, 696), (1746, 702), (1700, 716), (1642, 762), (1600, 790), (1560, 830), (1522, 872), (1504, 910), (1500, 952)]
EL5 = [(1500, 952), (1532, 928), (1582, 902), (1650, 890), (1730, 888), (1778, 900), (1790, 926), (1780, 966), (1740, 1006), (1680, 1036), (1610, 1066), (1550, 1096), (1490, 1130), (1420, 1158), (1300, 1180), (1200, 1196), (1140, 1218), (1096, 1262), (1040, 1332), (980, 1396), (930, 1462), (890, 1530), (840, 1640), (760, 1800), (640, 2000)]
def el():
    from masal_arac import Tuval, kaydet, egri, cokgen, gurultu, sg
    im = cv2.imread(VERI+'/kaynak/insan/el_uzanan_met785410.jpg')[400:2050, 280:2350]; im = cv2.flip(cv2.rotate(im, cv2.ROTATE_180), 1); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(f32); g = g/cv2.GaussianBlur(cv2.dilate(g, np.ones((61, 61))), (0, 0), 60)
    pay = (300, 0, 0, 400); g = cv2.copyMakeBorder(g, 0, pay[3], pay[0], 0, cv2.BORDER_CONSTANT, value=1.); h, w = g.shape; ot = np.array((pay[0], 0.)); T = lambda P: np.asarray(P, float)+ot
    dis = [egri(T(q), 220) for q in (EL, EL2, EL3, EL4, EL5)]; kon = np.vstack(dis); M = cokgen(h, w, kon)
    # tebeşir gölgesi: yumuşak karanlık; kenara yakın yerler güçlenir
    D = np.clip((.90-g)/.42, 0, 1)*M; ic = cv2.erode(M, np.ones((9, 9))); D = cv2.GaussianBlur(D*ic, (0, 0), 7)/np.maximum(cv2.GaussianBlur(ic, (0, 0), 7), .05); dt = cv2.distanceTransform((M > .5).astype(np.uint8), cv2.DIST_L2, 5); yy, xx = np.mgrid[0:h, 0:w].astype(f32)
    D = np.clip(D+.34*np.exp(-dt/26)*sg((yy-xx*.55), 260, 700), 0, 1); D = D*(1-.9*sg(yy, 1500, 1720)); D = np.maximum(D, .50*np.exp(-dt/34)*sg(yy, 1180, 1500)*(xx < 800+300))      # alt kenarda ve bilekten geride kendi gölgesi
    # burin taraması: konturdan içeri, hafif yatık, gölge bitince incelerek biten tek tek çizgiler
    Ds = cv2.GaussianBlur(D, (0, 0), 5); al = lambda P: Ds[np.clip(P[:, 1].astype(int), 0, h-1), np.clip(P[:, 0].astype(int), 0, w-1)]; ici = lambda x, y: 0 <= int(x) < w and 0 <= int(y) < h and M[int(y), int(x)] > .5; r = np.random.default_rng(5); CZ = []
    for j, dk in enumerate(dis):
        dk = np.asarray(dk); s = np.r_[0, np.cumsum(np.hypot(*np.diff(dk, axis=0).T))]; adim = 10.5
        for tur, (yat, esik, uzun) in enumerate(((.55, .16, 150), (-.75, .50, 90))):
            for u in np.arange(6, s[-1]-4, adim*(1 if tur == 0 else 1.25)):
                x, y = np.interp(u, s, dk[:, 0]), np.interp(u, s, dk[:, 1]); x2, y2 = np.interp(u+3, s, dk[:, 0]), np.interp(u+3, s, dk[:, 1]); tx, ty = x2-x, y2-y; n_ = math.hypot(tx, ty)+1e-6; tx, ty = tx/n_, ty/n_; nx, ny = -ty, tx
                if not ici(x+nx*8, y+ny*8): nx, ny = ty, -tx
                if not ici(x+nx*8, y+ny*8): continue
                dx, dy = nx+tx*yat, ny+ty*yat; q = math.hypot(dx, dy); dx, dy = dx/q, dy/q; v = np.arange(4, uzun, 3.); P = np.stack([x+dx*v+tx*(-.0032 if j in (0, 4) else .0010)*v*v, y+dy*v+ty*(-.0032 if j in (0, 4) else .0010)*v*v], 1); g_ = al(P); ic_ = np.array([ici(*q) for q in P]); d0 = float(g_[:5].mean()); kol = (j == 4 and x < 1420 and y > 1230) or (j == 0 and y > 900)                         # önkol: yuvarlaklık için iki kenardan kısa çizgi
                if kol and tur == 0: L_ = (92 if j == 4 else 64)*(.62+.30*math.sin(u*.011+j)+.10*math.sin(u*.047)+.22*r.random()); n = int(L_/3); d0 = .34 if j == 4 else .22
                else:
                    k_ = np.nonzero((g_ < esik) | ~ic_)[0]; n = int(k_[0]) if len(k_) else len(P)
                    if d0 < esik or n < 4: continue
                    n = max(4, int(n*(.86+.2*r.random())))
                n = min(n, int(np.argmax(~ic_)) if (~ic_).any() else n)
                if n >= 4: CZ.append((P[:n], (1.0+1.7*min(1., d0*1.25))*(1. if tur == 0 else .8)))
    for x0, y0, x1, y1, n, bo, eg in ((1100, 660, 1400, 640, 17, 105, -.9), (1230, 720, 1470, 700, 13, 80, -1.05), (1010, 760, 1140, 660, 9, 90, -.55)):      # sırttaki tebeşir taraması
        for i in range(n):
            u = i/(n-1); x, y = x0+(x1-x0)*u, y0+(y1-y0)*u; v = np.linspace(0, 1, 20); b_ = bo*(.6+.6*r.random())*(1-.5*abs(u-.5)); P = np.stack([x+pay[0]+math.cos(eg+2.2)*b_*v+6*np.sin(v*3), y+math.sin(eg+2.2)*b_*v+5*v*v], 1); CZ.append((P, 1.7))
    sc = .56; tv = Tuval(w*sc, h*sc, 2.0); q = lambda P: np.asarray(P, float)*sc; [tv.cizgi(q(P), [w_*.55, w_, w_*.85, w_*.35, .2], uc=(1, .1), pay=.2) for P, w_ in CZ]
    for d_, kl in zip(dis, ([3.4, 4.2, 3.6, 4.4, 3.4], [3.2, 4.4, 3.2], [3.4, 4.8, 3.4], [3.2, 4.4, 3.4], [3.4, 4.6, 5., 4.4, 4.])): tv.cizgi(q(d_), kl, uc=(.8, .8), titre=.35, tohum=3)
    c = lambda P, kl, **k: tv.cizgi(q(egri(T(P), 60)), kl, uc=(.12, .12), pay=.35, **k)
    c([(1500, 672), (1545, 636), (1595, 600), (1645, 577), (1700, 566)], [2.4, 4., 3.6])                       # işaret parmağı önde
    c([(1898, 384), (1896, 414), (1914, 432), (1944, 428), (1972, 398)], [1.6, 2.4, 1.8]); c([(1700, 942), (1708, 978), (1738, 992), (1772, 964), (1782, 934)], [1.6, 2.6, 1.8]); c([(1702, 940), (1730, 920), (1766, 912)], 1.6); c([(1652, 296), (1650, 322), (1672, 338), (1700, 330)], 1.7); c([(1340, 250), (1340, 276), (1358, 286), (1380, 276)], 1.7); c([(1800, 604), (1786, 634), (1802, 662), (1836, 668)], 1.8)      # tırnaklar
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
# ---------- sunak: kızın yanındaki sunak tek başına (m_kiz'den kesildi)
def sunak():
    M_ = VERI+'/masal/'; im = cv2.imread(PARCA+'m_kiz.png', -1); j = json.load(open(PARCA+'m_kiz.json')); t = np.load(M_+'m_kiz_t.npy').astype(f32)/65535; k = j['olcek']; ort = cv2.imread(PARCA+'m_kiz_ort.png', 0); x1 = int((9284-j['x0'])*k); a = im[:, :x1].copy(); T = t[:, :x1].copy(); m = a[..., 3] > 20; T = np.clip((T-T[m].min())/np.ptp(T[m]), 0, 1)
    cv2.imwrite(PARCA+'sF2_sunak.png', a, [cv2.IMWRITE_PNG_COMPRESSION, 9]); np.save(M_+'sF2_sunak_t.npy', (T*65535).astype(np.uint16)); jj = dict(olcek=k, x0=j['x0'], y0=j['y0'], mil=[9084., 1106.], giris=[9084., 1100.], cikis=[9084., 666.]); json.dump(jj, open(PARCA+'sF2_sunak.json', 'w'))
    o = cv2.resize(ort, (im.shape[1], im.shape[0]))[:, :x1]; cv2.imwrite(PARCA+'sF2_sunak_ort.png', cv2.resize(o, (x1//3, im.shape[0]//3), interpolation=cv2.INTER_AREA)); print(a.shape, m.sum())
# ---------- kral: asasız gövde ve asa
def kral():
    im = cv2.imread(PARCA+'p_priamos_govde.png', -1); j = json.load(open(PARCA+'p_priamos_govde.json')); k = j['olcek']; T = lambda P: (np.asarray(P, float)-(j['x0'], j['y0']))*k; h, w = im.shape[:2]; mk = lambda P: cv2.fillPoly(np.zeros((h, w), np.uint8), [np.round(T(P)*8).astype(np.int32)], 255, cv2.LINE_AA, 3)
    BAS = [(757, 1818), (786, 1816), (788, 1840), (800, 1842), (812, 1850), (812, 1876), (806, 1888), (822, 1922), (822, 1932), (806, 1932), (798, 1922), (784, 1890), (778, 1886), (758, 1882), (756, 1860), (766, 1848), (757, 1842)]; SAP = [(795, 1872), (806, 1884), (828, 1934), (846, 1958), (846, 1970), (842, 1974), (872, 2044), (912, 2150), (913, 2160), (905, 2162), (898, 2150), (854, 2050), (822, 1976), (820, 1966), (826, 1958), (806, 1912)]
    A_ = np.maximum(mk(BAS), mk(SAP)); al = im[..., 3].astype(f32)/255; m = A_.astype(f32)/255
    q_ = im[..., :3].astype(f32); mavi = np.clip(((q_[..., 0]-q_[..., 2])-26)/30, 0, 1)*np.clip((q_[..., 0]-60)/30, 0, 1); yesil = np.clip(((q_[..., 1]-q_[..., 2])-8)/14, 0, 1)*np.clip((q_[..., 1]-q_[..., 0]-14)/14, 0, 1); m = cv2.GaussianBlur(cv2.morphologyEx((m*(1-np.maximum(mavi, yesil)) > .5).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5)))*255, (0, 0), 1.)/255.
    n_, lb, st, _ = cv2.connectedComponentsWithStats((m > .3).astype(np.uint8)); m = m*(cv2.dilate((lb == 1+np.argmax(st[1:, 4])).astype(np.uint8), np.ones((5, 5))) > 0); m[int((2128-j['y0'])*k):] = 0; asa = im.copy(); asa[..., 3] = (np.minimum(al, m)*255).astype(np.uint8); ys, xs = np.nonzero(asa[..., 3] > 4); a = asa[ys.min():ys.max()+1, xs.min():xs.max()+1]; cv2.imwrite(PARCA+'sF2_asa.png', a, [cv2.IMWRITE_PNG_COMPRESSION, 9]); json.dump(dict(olcek=k, x0=j['x0']+xs.min()/k, y0=j['y0']+ys.min()/k, mil=[905., 2150.]), open(PARCA+'sF2_asa.json', 'w'), default=float)
    # asanın altı: yaka çokgeni temiz yaka yamasıyla dolar, yakanın dışı koyu aralık, üstü saydam
    COL = [(738, 1953), (752, 1942), (768, 1929), (782, 1916), (792, 1908), (806, 1902.6), (818, 1899.4), (828, 1896), (846, 1894.4), (868, 1896), (880, 1902), (886, 1918), (887, 1980), (888, 2050), (889, 2100), (889, 2150), (886, 2153), (880, 2138), (870, 2110), (862, 2082), (850, 2054), (836, 2026), (822, 2006), (798, 1978), (778, 1964), (756, 1958)]
    g = cv2.GaussianBlur((cv2.dilate(A_, np.ones((15, 15))) > 0).astype(f32), (0, 0), 1.5); c = mk(COL).astype(f32)/255; x0, y0, x1, y1 = [int(v) for v in (*T([(834, 1903)])[0], *T([(880, 1950)])[0])]; yama = q_[y0:y1, x0:x1]; yama = np.vstack([np.hstack([yama, yama[:, ::-1]]), np.hstack([yama[::-1], yama[::-1, ::-1]])]); ny, nx = h//yama.shape[0]+2, w//yama.shape[1]+2; yama = np.tile(yama, (ny, nx, 1))[37:37+h, 91:91+w]
    alcak = cv2.GaussianBlur(np.where((g > .02)[..., None], 0, q_)*c[..., None], (0, 0), 40)/np.maximum(cv2.GaussianBlur((g <= .02)*c, (0, 0), 40), 1e-3)[..., None]; yama = yama-cv2.GaussianBlur(yama, (0, 0), 40)+alcak; D = q_*(1-g[..., None])+g[..., None]*(yama*c[..., None]+np.array((.085, .07, .080), f32)*255*(1-c[..., None])); d = cv2.distanceTransform((c > .5).astype(np.uint8), cv2.DIST_L2, 5); kn = np.clip(1.6*k-np.abs(d-.8*k), 0, 1)*(c > .3)*g; kn = cv2.GaussianBlur(kn.astype(f32), (0, 0), 1.2)[..., None]; D = D*(1-kn)+np.array((.085, .07, .095), f32)*255*kn
    yy = np.arange(h)[:, None]; ut = T(COL[:10]); yt = np.interp(np.arange(w), ut[:, 0], ut[:, 1], left=-1e9, right=-1e9)[None]; dis = (c < .5) & (yy < yt+2); al2 = np.where(dis, np.minimum(al, c), al); al2 = np.where((g > .4) & (c > .5), 1., al2); al2 = np.where(dis & (g > .02), c, al2)
    o = np.dstack([np.clip(D, 0, 255), np.clip(al2, 0, 1)*255]).astype(np.uint8); cv2.imwrite(PARCA+'sF2_kral.png', o, [cv2.IMWRITE_PNG_COMPRESSION, 9]); json.dump({q: j[q] for q in ('olcek', 'x0', 'y0', 'mil')}, open(PARCA+'sF2_kral.json', 'w')); f = lambda i: (i[..., :3]*(i[..., 3:]/255.)+np.array((90, 30, 90))*(1-i[..., 3:]/255.)).astype(np.uint8); cv2.imwrite(BAK+'kral_parca.jpg', np.hstack([cv2.resize(f(q), None, fx=.42, fy=.42, interpolation=cv2.INTER_AREA) for q in (o, asa)]), [1, 90])
if __name__ == '__main__': [globals()[a]() for a in sys.argv[1:]]
