"""Altın masalın resimlerini kurar: python masal_yap.py odysseus firtina ...   (kaynaklar VERI/kaynak altında; hepsi kamu malı / CC0)
Her resmin masal dünyasındaki yeri YER'de; tuval birimi 1080p pikseli."""
import sys, time
from masal_arac import *
YER = dict(odysseus=(0, 0), firtina=(2900, 0), tapinak=(5900, -200), kiz=(8800, 0), kahin=(11700, 0), nefes=(14600, 0), ip=(17500, 0), saz=(20400, 0), ev=(23300, 0))      # 1920x1080 kadrajın sol üstü
def odysseus():
    X, Y = YER['odysseus']; im = oku('masal/met_360813.jpg'); m = 2.; ink = cizgial(im, m); h, w = ink.shape; T = lambda P: np.asarray(P, float)*m
    maske = np.ones((h, w), f32); xx, yy = np.meshgrid(np.arange(w)/m, np.arange(h)/m)
    baslik = [(120, 590), (142, 575), (230, 625), (330, 600), (372, 560), (440, 480), (520, 370), (600, 320), (700, 320), (700, 235), (780, 222), (850, 225), (880, 180), (850, 60), (880, 30), (1100, 30), (1100, 260), (1100, 1060), (1040, 1060), (985, 640), (940, 660), (905, 780), (960, 880), (930, 960), (820, 950), (900, 1060), (1020, 1215), (720, 1245), (470, 1330), (380, 1392), (300, 1380), (315, 1290), (360, 1200), (400, 1180), (500, 1105), (400, 1115), (380, 1050), (385, 990), (365, 930), (318, 900), (335, 780), (280, 740), (200, 690)]
    M = cokgen(h, w, T(baslik)); kagit = sg(xx, 62, 260)*(1-sg(yy, 1080, 1330))*sg(yy, 395, 560); kagit = np.maximum(kagit*(1-sg(np.hypot((xx-250)/110, (yy-1205)/60), .9, 1.25)*0), 0); imza = cokgen(h, w, T([(150, 1140), (355, 1140), (355, 1275), (190, 1275), (150, 1215)]), 6)
    maske = np.maximum(M, kagit*.92*(1-imza)); maske[:, :int(40*m)] = 0; ink = ink*maske
    sc = 1010/1400/m; tv = Tuval(860, 1080, 2.4); oy = 8; tv.koy(ink, 30, oy, sc); q = lambda P: np.asarray(P, float)*m*sc+(30, oy)
    kz = cizgial(im, m, acik=.80, koyu=.45, yum=.8); K = lambda P, w, **k: tv.cizgi(q(izle(kz, T(P))/m), w, **k)
    K([(345, 772), (338, 830), (326, 872), (331, 897), (378, 905)], [2.2, 3.6, 3.4, 2.2]); K([(368, 926), (392, 940), (384, 962), (402, 990)], 3.0); K([(402, 990), (388, 1015), (391, 1052), (402, 1080), (412, 1104)], [2.4, 3.4, 2.6]); K([(142, 592), (215, 632), (300, 627), (372, 598)], [2.4, 3.8, 2.8]); K([(142, 592), (170, 648), (222, 662), (285, 706), (335, 766), (382, 762)], [3., 3.8, 3.0])
    K([(708, 285), (712, 256), (760, 236), (830, 228), (880, 246)], [2.4, 3.8, 2.8]); K([(945, 330), (944, 400), (946, 500), (930, 560), (945, 640), (930, 700), (892, 765)], [2.6, 4.2, 3.]); K([(790, 940), (830, 1000), (900, 1075), (950, 1140), (975, 1200)], [2.6, 4.2, 3.]); K([(512, 1290), (620, 1250), (760, 1222), (965, 1204), (1008, 1212)], [3., 2.6, 3.4]); K([(505, 1105), (440, 1150), (380, 1200), (330, 1270), (326, 1330), (355, 1378), (420, 1360), (470, 1315), (512, 1290)], 3.0)
    kaydet('m_odysseus', tv, q([(146, 590)])[0], q([(1078, 150)])[0], X+930, Y, mil=(430, 540)); return tv
def firtina():
    import masal_dalga as D, masal_gemi as G
    X, Y = YER['firtina']
    tv = D.dev(1.35); kaydet('m_firtina_dev', tv, (60, 1000), (1300, 380), X-60, Y-20, mil=(1500, 1100), al=None, t=son(tv))
    tv = D.orta(1.35); kaydet('m_firtina_orta', tv, (0, 160), (2500, 200), X-290, Y+560, mil=(1250, 400), t=son(tv))
    tv = D.on(1.5); kaydet('m_firtina_on', tv, (0, 400), (2400, 380), X-240, Y+590, mil=(1200, 500), t=son(tv))
def gemiler():
    import masal_gemi as G
    X, Y = YER['firtina']
    for ad, g, sc, x, y, mil, gi, ci in (('m_gemi_1', G.B, .345, 330, 40, (.44, .86), (.02, .39), (.55, .97)), ('m_gemi_2', G.C, .30, 1180, 250, (.45, .88), (.02, .62), (.98, .75)), ('m_gemi_3', G.D, .36, -30, 330, (.5, .86), (.03, .77), (.95, .72))):
        m = 1.25; ink, ort = G.gemi(g, sc, m); h, w = ink.shape; k = 2.2; tv = Tuval(w/m*sc+8, h/m*sc+8, k); tv.koy(ink, 4, 4, sc/m); o = Tuval(tv.en, tv.boy, k); o.koy(ort, 4, 4, sc/m); r = lambda p: (p[0]*tv.en, p[1]*tv.boy); kaydet(ad, tv, r(gi), r(ci), X+x, Y+y, mil=r(mil), ort=o.al())
ELCI = [(628, 440), (639, 352), (686, 326), (750, 319), (769, 307), (774, 333), (811, 361), (817, 398), (792, 435), (792, 463), (843, 500), (880, 528), (852, 542), (894, 569), (917, 569), (954, 560), (973, 583), (991, 620), (1012, 667), (1000, 722), (973, 755), (926, 778), (899, 796), (871, 787), (852, 731), (848, 704), (815, 722), (787, 769), (750, 833), (755, 889), (760, 935), (750, 991), (727, 1046), (699, 1093), (672, 1111), (658, 1176), (667, 1250), (690, 1333), (695, 1389), (723, 1444), (743, 1519), (746, 1593), (750, 1667), (760, 1704), (783, 1750), (769, 1769), (723, 1769), (658, 1787), (621, 1799), (570, 1782), (574, 1759), (639, 1741), (681, 1722), (602, 1708), (528, 1694), (482, 1676), (486, 1653), (537, 1657), (593, 1639), (588, 1583), (556, 1491), (510, 1398), (482, 1306), (463, 1250), (473, 1204), (496, 1120), (477, 1074), (496, 898), (505, 824), (454, 806), (426, 778), (408, 713), (395, 702), (366, 680), (338, 640), (322, 610), (345, 590), (332, 560), (350, 550), (385, 583), (402, 580), (396, 545), (412, 533), (428, 580), (434, 620), (452, 650), (473, 674), (519, 685), (565, 602), (579, 546), (649, 509), (676, 505), (653, 449)]
def figur(f, kutu, cok, m=1.5, ek=(), acik=.70, koyu=.36, pen=300, oturma=10, kont=0., sc=1., yum_=2.):
    """kaynaktan figür: cok kaba çokgen, kenar çizgiye oturur. (ink, ort) m katı kaynak pikselinde; kont: dış çizgi kalınlığı (birim)"""
    x0, y0 = kutu[:2]; im = oku(f, kutu); ink = cizgial(im, m, acik=acik, koyu=koyu, pen=pen); h, w = ink.shape; T = lambda P: (np.asarray(P, float)-(x0, y0))*m; kz = cizgial(im, m, acik=acik+.12, koyu=koyu+.10, pen=pen, yum=.8); K = izle(kz, np.vstack([T(cok), T(cok[:1])]), yum=yum_, oturma=oturma*m); ort = cokgen(h, w, K)
    for q in ek: ort = np.maximum(ort, cokgen(h, w, T(q)))
    ink = ink*(ort > .4)
    if kont: tv = Tuval(w, h, 1.); tv.cizgi(K, kont*m/sc, uc=(1, 1), titre=.6); ink = np.maximum(ink, tv.al())
    return ink, ort
def tapinak():
    """Apollon'un tapınağı: yuvarlak tapınak (Master IRs, 1540'lar, Cleveland 1944.19) ortadan aynalanır; ışık kapıdan ve sütun aralarından taşar; önünde soruyu soran elçi (Salvator Rosa, Met 397926)"""
    X, Y = YER['tapinak']; en, boy, ox, oy, k = 2200, 1240, 140, 80, 1.6; r = np.random.default_rng(4); f = 'insan/rahip_mitra_cma123615.jpg'; m = 1.25; eks = 655; im = oku(f, (0, 0, 1000, 2060)); ink = cizgial(im, m, acik=.72, koyu=.34, pen=500); h = ink.shape[0]; e = int(eks*m); sol = ink[:, :e].copy(); yy, xx = np.mgrid[0:h, 0:e].astype(f32)/m
    dis = [(655, 52), (632, 62), (620, 95), (600, 108), (612, 128), (610, 188), (592, 212), (596, 226), (545, 245), (500, 280), (440, 330), (385, 400), (340, 480), (312, 560), (306, 584), (240, 622), (246, 646), (276, 662), (284, 690), (274, 706), (290, 722), (292, 806), (200, 832), (120, 880), (104, 912), (112, 942), (128, 952), (124, 990), (86, 1024), (76, 1060), (92, 1112), (118, 1136), (106, 1190), (122, 1230), (104, 1276), (110, 1330), (122, 1340), (118, 1700), (104, 1720), (108, 1744), (95, 1762), (95, 1830), (655, 1830)]
    M = cokgen(h, e, np.array(dis, float)*m); M *= 1-sg(yy-(1762+61*np.sqrt(np.clip(1-((xx-655)/560)**2, 0, 1))), -2, 2); sol *= M; tam = np.hstack([sol, sol[:, ::-1]]); Mt = np.hstack([M, M[:, ::-1]]); g = ink[:, e:]                        # kapının iki kanadı ayna; ortası ışık
    sc = .435; bx, by = ox+960-eks*sc, oy+16; tv = Tuval(en, boy, k); q = lambda P: np.asarray(P, float)*sc+(bx, by)
    # ışın demeti ayrı katman
    I = Tuval(en, boy, 1.2); P0 = q([(655, 1500)])[0]
    for i in range(330):
        a = -math.pi/2+(i/330-.5)*2*math.pi*.80+r.normal(0, .010); r0, r1 = r.uniform(150, 420), r.uniform(560, 1500); s = np.linspace(r0, r1, 30); w = r.uniform(.7, 1.6)*(1+1.2*(i % 11 == 0)); u = np.array([math.cos(a), math.sin(a)]); par = [(0, 1)] if r.random() < .45 else [(0, r.uniform(.25, .5)), (r.uniform(.55, .62), r.uniform(.8, 1.))]
        for p0, p1 in par: z = s[(s-r0 >= p0*(r1-r0)) & (s-r0 <= p1*(r1-r0))]; len(z) > 2 and I.cizgi(P0+u*z[:, None], np.linspace(w*.55, w*1.5, len(z)), ((z[0]-150)/1400, (z[-1]-150)/1400), uc=(.2, .05), pay=.35)
    kaydet('m_tapinak_isik', I, tuple(P0), (en-300, 60), X-ox, Y-oy, mil=tuple(P0), t=son(I))
    # basamaklar
    BAS = lambda i: (1762+i*62+i*i*1.6, 562+i*88+i*i*3, 61+i*10)
    for i in range(11):
        c, A, B = BAS(i); th = np.linspace(math.pi*.012, math.pi*.988, 160); ust = np.stack([eks+A*np.cos(th), c+B*np.sin(th)], 1); al = ust+(0, 33+i)
        if True:
            tv.cizgi(q(ust), 2.6, (0, 1), titre=.4); tv.cizgi(q(al), 1.5, titre=.4)
            for j in range(0, 260):
                t = math.pi*(.03+.94*j/259); x_ = math.cos(t); gol = abs(x_)
                if abs(A*x_) < 80+i*54: continue
                if r.random() < .28+.66*gol: p = np.array([eks+A*x_, c+B*math.sin(t)]); tv.cizgi(q([p+(0, 2), p+(x_*2, 34*r.uniform(.6, 1))]), .9+.8*gol)
    tv.koy(tam, bx, by, sc/m, None, Mt); tv.t[:] = -1; o = Tuval(en, boy, k); o.koy(Mt, bx, by, sc/m); o.q[:] = np.maximum(o.q, 0)
    for i in range(11): c, A, B = BAS(i); th = np.linspace(0, math.pi, 100); o.dolu(q(np.vstack([np.stack([eks+A*np.cos(th), c+B*np.sin(th)+36], 1), [(eks-A, c), (eks+A, c)]])))
    # kapı: içi ışık; eşikten aşağı serilen ışık yolu
    kap = q([(612, 1408), (698, 1408), (700, 1764), (610, 1764)]); tv.sil(kap); n = 21
    for i in range(n): x = 613+(84)*i/(n-1); tv.cizgi(q([(x, 1410), (x, 1762)]), 2.3 if abs(i-n/2) < 7 else 1.6, (.80, .86), uc=(1, 1))
    for i in range(74):
        s = (i+.5)/74*2-1; s = math.copysign(abs(s)**.85, s); a = np.array([655+s*44, 1768]); b = np.array([655+s*560, 2420]); u0, u1 = r.uniform(0, .10), r.uniform(.72, 1.); c = r.uniform(.3, .6); w = r.uniform(1.2, 2.6)*(1.25-.7*abs(s))
        for p, z in ((u0, c-.02), (c+.02, u1)): L = np.linspace(p, z, 12)[:, None]; tv.cizgi(q(a*(1-L)+b*L), w*(.6+.9*L[:, 0]), (.84+.12*p, .84+.12*z), uc=(.4, .1), pay=.3)
    tv.cizgi(q([(607, 1766), (607, 1404), (703, 1404), (703, 1766)]), 3.2)
    # bulutlar: aynı baskının göğü, iki yana
    cl = (930, 60, 2590, 720); ci = cizgial(oku(f, cl), m, acik=.74, koyu=.40, pen=400); hh, ww = ci.shape; ym, xm = np.mgrid[0:hh, 0:ww].astype(f32)/m; mk = sg(xm+930, 1010, 1200)*(1-sg(xm+930, 2420, 2570))*sg(ym+60, 66, 110)*(1-cokgen(hh, ww, (np.array([(700, 100), (1010, 380), (1110, 640), (1110, 760), (700, 760)], float)-(930, 60))*m)); mk *= 1-cokgen(hh, ww, (np.array([(1985, 90), (2030, 90), (2025, 270), (1985, 270)], float)-(930, 60))*m)
    BL = np.array([(1180, 130), (1250, 118), (1330, 112), (1400, 130), (1420, 170), (1480, 130), (1540, 125), (1580, 150), (1650, 130), (1690, 170), (1740, 190), (1760, 240), (1770, 280), (1740, 310), (1720, 330), (1700, 380), (1640, 400), (1580, 390), (1560, 350), (1500, 350), (1490, 390), (1440, 425), (1380, 420), (1330, 390), (1290, 410), (1230, 395), (1200, 370), (1190, 340), (1130, 330), (1115, 290), (1130, 250), (1180, 240), (1175, 180)], float)-(930, 60)
    for ay, x, y, s_ in ((False, 1395, 70, .50), (True, -40, 130, .50)):
        S = Tuval(en, boy, k); S.koy(ci, x, y, s_/m, mk, ayna=ay); v = S.q; oo = cv2.resize(o.q, (v.shape[1], v.shape[0])) > 60; v[oo] = 0; tv.q = np.maximum(tv.q, v); BU = BL*s_; BU[:, 0] = ww/m*s_-BU[:, 0] if ay else BU[:, 0]; o.dolu(BU+(x, y), .9)
    # elçi
    fs = .168; fi, fo = figur('masal/met_397926.jpg', (290, 190, 1080, 1840), ELCI, 1.5, ek=[[(946, 222), (962, 222), (928, 562), (908, 562)], [(893, 790), (914, 796), (842, 1722), (808, 1716)]], kont=2.0, sc=fs); ex, ey = ox+836, oy+752; tv.koy(fi*.72, ex, ey, fs/1.5, None, fo); o.koy(fo, ex, ey, fs/1.5)
    gol = np.array([(560, 1790), (770, 1770), (700, 2060), (360, 2140)], float); F = lambda P: (np.asarray(P, float)-(290, 190))*fs+(ex, ey)
    for i in range(9): u = i/8; a = F([(585+170*u, 1782)])[0]; tv.cizgi([a, a+(-34-20*u, 34), a+(-74-34*u, 70)], 1.3, uc=(1, .1))
    kaydet('m_tapinak', tv, tuple(F([(955, 225)])[0]), tuple(q([(655, 60)])[0]), X-ox, Y-oy, mil=(ox+960, oy+800), ort=np.maximum(o.al(), 0 if o.o is None else o.o.astype(f32)/255)*.96, bilgi=dict(kapi=[round(float(v), 1) for v in q([(655, 1590)])[0]+(X-ox, Y-oy)]))
def son(tv):
    """yalnız çizilmiş çizgi varsa: elle verilen sırayı boşluğa yayar"""
    m = (tv.t < 0).astype(np.uint8); d, L = cv2.distanceTransformWithLabels(m, cv2.DIST_L2, 3, labelType=cv2.DIST_LABEL_PIXEL); v = np.zeros(L.max()+1, f32); v[L[m == 0]] = tv.t[m == 0]; t = v[L]; return esitle(t+.012*gurultu(*t.shape, 60*tv.k, 5), tv.al())
if __name__ == '__main__':
    for a in sys.argv[1:]: t = time.time(); globals()[a](); print(a, f'{time.time()-t:.1f} sn')
