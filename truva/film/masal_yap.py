"""Altın masalın resimlerini kurar: python masal_yap.py odysseus firtina ...   (kaynaklar VERI/kaynak altında; hepsi kamu malı / CC0)
Her resmin masal dünyasındaki yeri YER'de; tuval birimi 1080p pikseli."""
import sys, time
from masal_arac import *
YER = dict(odysseus=(0, 0), firtina=(2900, 0), tapinak=(5900, -200), kiz=(8800, 0), kahin=(11700, 0), nefes=(14600, 0), ip=(17500, 0), saz=(20400, 0), ev=(23300, 0))      # 1920x1080 kadrajın sol üstü
def odysseus():
    X, Y = YER['odysseus']; im = oku('masal/met_360813.jpg'); m = 2.; ink = cizgial(im, m); h, w = ink.shape; T = lambda P: np.asarray(P, float)*m
    maske = np.ones((h, w), f32); xx, yy = np.meshgrid(np.arange(w)/m, np.arange(h)/m)
    baslik = [(120, 590), (142, 575), (230, 625), (330, 600), (372, 560), (440, 480), (520, 370), (600, 320), (700, 320), (700, 235), (780, 222), (850, 225), (880, 180), (850, 60), (880, 30), (1100, 30), (1100, 260), (1100, 1060), (1040, 1060), (985, 640), (940, 660), (905, 780), (960, 880), (930, 960), (820, 950), (900, 1060), (1020, 1215), (720, 1245), (470, 1330), (380, 1392), (300, 1380), (315, 1290), (360, 1200), (400, 1180), (500, 1105), (400, 1115), (380, 1050), (385, 990), (365, 930), (318, 900), (335, 780), (280, 740), (200, 690)]
    M = cokgen(h, w, T(baslik)); kagit = sg(xx, 62, 260)*(1-sg(yy, 860, 1120))*sg(yy, 395, 560); kagit = np.maximum(kagit*(1-sg(np.hypot((xx-250)/110, (yy-1205)/60), .9, 1.25)*0), 0); imza = cokgen(h, w, T([(150, 1140), (355, 1140), (355, 1275), (190, 1275), (150, 1215)]), 6)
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
def gemiler(sec=None):
    """sıra: önce tekne ve direkler (0-.5), sonra yelkenler tepeden aşağı açılır (.5-1): u=.5 yelkensiz gemi"""
    import masal_gemi as G
    X, Y = YER['firtina']; k3 = lambda g, *i: sum((list(g['kon'][j][0]) for j in i), [])
    YEL = {'1': [[(505, 990), (700, 926), (1000, 898), (1300, 923), (1500, 1008), (1700, 1178), (1892, 1420), (1933, 1560), (1882, 1692), (1822, 1822), (1692, 1927), (1560, 1998), (1530, 1900), (1512, 1772), (1300, 1800), (1000, 1900), (857, 1945), (966, 1779), (1053, 1594), (1100, 1440), (1092, 1290), (960, 1056), (700, 1032), (505, 1018)]], '2': [k3(G.C, 0, 1, 2), k3(G.C, 3, 4, 5), k3(G.C, 6, 7), k3(G.C, 8, 9, 10), k3(G.C, 11, 12, 13)], '3': [[(700, 2540), (600, 2558), (440, 2668), (350, 2738), (290, 2818), (241, 3000), (253, 3080), (340, 3182), (450, 3216), (560, 3230), (692, 3232), (620, 3200), (540, 3130), (470, 3050), (417, 2890), (422, 2866), (560, 2742), (716, 2606)]]}
    for ad, g, sc, x, y, mil, gi, ci in (('m_gemi_1', G.B, .345, 330, 40, (.44, .86), (.02, .39), (.55, .97)), ('m_gemi_2', G.C, .30, 1180, 250, (.45, .88), (.02, .62), (.98, .75)), ('m_gemi_3', G.D, .36, -30, 330, (.5, .86), (.03, .77), (.95, .72))):
        if sec and ad[-1] not in sec: continue
        m = 1.25; ink, ort = G.gemi(g, sc, m); h, w = ink.shape; k = 2.2; tv = Tuval(w/m*sc+8, h/m*sc+8, k); tv.koy(ink, 4, 4, sc/m); o = Tuval(tv.en, tv.boy, k); o.koy(ort, 4, 4, sc/m); r = lambda p: (p[0]*tv.en, p[1]*tv.boy); al = tv.al(); t = varis(al, r((.45, .97)), None, k)
        Q = [np.array([((px-g['kutu'][0])*sc+4, (py-g['kutu'][1])*sc+4) for px, py in P])*k for P in YEL[ad[-1]]]; M = np.zeros(al.shape, f32); D = np.zeros(al.shape, f32); yy = np.arange(al.shape[0], dtype=f32)[:, None]
        for P in Q: c = cokgen(al.shape[0], al.shape[1], P) > .5; M[c] = 1; D[c] = np.broadcast_to((yy-P[:, 1].min())/np.ptp(P[:, 1]), al.shape)[c]
        t = np.where(M > 0, .5+.5*esitle(D+.03*gurultu(*al.shape, 40, 3), al*M), .5*esitle(t, al*(1-M))); kaydet(ad, tv, r((.45, .97)), r(ci), X+x, Y+y, mil=r(mil), ort=o.al(), t=t.astype(f32))
def yelken():
    """F08 sonu, M06: durgun deniz ve ay yolu (gemiler m_gemi_*)"""
    X, Y = (26400, 0); tv = Tuval(2300, 560, 1.5); r = np.random.default_rng(14); q = np.linspace(0, 1, 18); tv.dolu([(0, 60), (2300, 60), (2300, 560), (0, 560)]); tv.cizgi([(0, 60), (2300, 60)], 1.6, (0, .3))
    for i in range(620): s = r.random()**1.25; y = 64+490*s; L = (22+170*s)*r.uniform(.5, 1.6); x = r.uniform(-60, 2360); yol = math.exp(-((x-1150-10)/(60+150*s))**2); w = (.8+1.3*s)*(1+.9*yol); tv.cizgi(np.stack([x+L*(q-.5), y+(1+4*s)*np.sin(q*math.pi*2+r.uniform(0, 6))], 1), w, (.1+.7*s, .25+.7*s), uc=(.08, .08), pay=.45)
    for i in range(230): s = r.random(); y = 66+470*s; b = 26+120*s; x = 1150+r.normal(0, b*.5); L = (16+70*s)*r.uniform(.6, 1.4); tv.cizgi([(x-L/2, y), (x+L/2, y)], 1.6+2.*s, (.3+.6*s, .4+.6*s), uc=(.1, .1), pay=.4)
    kaydet('m_yelken_deniz', tv, (0, 60), (1150, 540), X-190, Y+520, mil=(1150, 60), t=son(tv))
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
    tv.sil(F([(575, 1788), (770, 1772), (640, 2060), (330, 2130)]), 3., .8)
    kaydet('m_tapinak', tv, tuple(F([(955, 225)])[0]), tuple(q([(655, 60)])[0]), X-ox, Y-oy, mil=(ox+960, oy+800), ort=np.maximum(o.al(), 0 if o.o is None else o.o.astype(f32)/255)*.96, bilgi=dict(kapi=[round(float(v), 1) for v in q([(655, 1590)])[0]+(X-ox, Y-oy)]))
KIZ = [(590, 700), (560, 820), (530, 900), (530, 960), (545, 1040), (550, 1120), (540, 1250), (500, 1400), (470, 1560), (440, 1700), (405, 1860), (390, 1920), (395, 1960), (330, 1970), (250, 2020), (180, 2060), (130, 2060), (95, 2110), (95, 2170), (80, 2260), (90, 2400), (75, 2560), (66, 2700), (60, 2890), (230, 2757), (400, 2656), (560, 2558), (700, 2470), (850, 2405), (1000, 2360), (1150, 2285), (1300, 2225), (1450, 2195), (1600, 2180), (1655, 2160), (1600, 2105), (1480, 2030), (1385, 1985), (1395, 1860), (1415, 1700), (1440, 1605),
       (1540, 1590), (1600, 1540), (1640, 1470), (1760, 1420), (1790, 1330), (1800, 1290), (1830, 1270), (1850, 1200), (1860, 1060), (1910, 1000), (1925, 960), (1900, 900), (1870, 860), (1900, 800), (1890, 740), (1840, 720), (1840, 680), (1800, 620), (1860, 610), (1880, 560), (1850, 480), (1820, 440), (1760, 440), (1700, 470), (1650, 490), (1600, 480), (1610, 440), (1660, 420), (1640, 380), (1600, 375), (1580, 420), (1530, 400), (1520, 340), (1490, 320), (1460, 330), (1470, 370), (1430, 390), (1400, 330), (1390, 260), (1300, 240), (1270, 210), (1210, 240), (1190, 290), (1200, 360), (1210, 400), (1150, 370), (1060, 385), (1000, 340), (920, 345), (880, 390), (800, 400), (740, 440), (670, 490), (620, 540), (590, 600)]
SUNAK = [(2220, 1520), (2380, 1515), (2345, 1450), (2338, 1395), (2345, 1360), (2310, 1290), (2298, 1240), (2310, 1190), (2345, 1165), (2400, 1168), (2450, 1195), (2470, 1240), (2540, 1215), (2545, 1200), (2620, 1192), (2780, 1190), (2860, 1200), (2862, 1222), (2920, 1245), (2935, 1195), (2990, 1160), (3050, 1168), (3095, 1220), (3098, 1290), (3060, 1345), (3040, 1375), (3042, 1440), (3010, 1510), (2960, 1550), (3138, 1605), (3135, 1635), (3100, 1660), (3095, 1720), (3080, 1720), (3080, 2100), (3125, 2130), (3125, 2250), (2355, 2250), (2245, 2120), (2245, 2000), (2275, 1960), (2270, 1620), (2235, 1560)]
def bez(tv, U, D, n, kat=3.2, sikis=.85, w=(.9, 2.3), t=(0, .8), tohum=0, kay=1.4, etek=0, isik=.55, a=1., kenar=3.):
    """uçuşan kumaş: U ve D üst ve alt kenar (baştan uca). Çizgiler kıvrım sırtında sıklaşır, ışıkta kesilir"""
    r = np.random.default_rng(tohum); O = lambda P: ornekle(egri(P, 300), 1e9 if False else np.hypot(*np.diff(egri(P, 300), axis=0).T).sum()/399.)[:400]; U, D = O(U), O(D); m = min(len(U), len(D)); U, D = U[:m], D[:m]; u = np.linspace(0, 1, m); f = r.uniform(0, 6.28); psi = f+kay*2.2*u+.9*np.sin(u*5+f)
    for i in range(n):
        s = (i+.5)/n; q = 2*np.pi*kat*s+psi; sb = np.clip(s+sikis*np.sin(q)/(2*np.pi*kat)*np.minimum(1, u*4+.25), 0, 1); P = U*(1-sb)[:, None]+D*sb[:, None]; k = np.clip(.5-.62*np.cos(q+.6)+.18*np.sin(u*11+s*7), 0, 1); W = w[0]+(w[1]-w[0])*k**1.4; var = (k > isik*.42) | (r.random() < .10); j0 = 0
        while j0 < m:                                 # ışık alan yerde çizgi kesilir
            if not var[j0]: j0 += 1; continue
            j1 = j0
            while j1 < m and var[j1]: j1 += 1
            if j1-j0 > 9: tv.cizgi(P[j0:j1], W[j0:j1], (t[0]+(t[1]-t[0])*u[j0], t[0]+(t[1]-t[0])*u[j1-1]), uc=(.12, .12), pay=.18, titre=.35, tohum=int(r.integers(1e9)), a=a)
            j0 = j1
    if kenar:
        for Q in (U, D): tv.cizgi(Q, np.linspace(kenar, kenar*.75, 30), t, uc=(.4, .5), a=a)
        sb = np.linspace(0, 1, 160); q = 2*np.pi*kat*sb+psi[-1]; sb = np.clip(sb+sikis*np.sin(q)/(2*np.pi*kat), 0, 1); d = (U[-1]-U[-9]+D[-1]-D[-9]); d /= np.hypot(*d); e = U[-1]*(1-sb)[:, None]+D[-1]*sb[:, None]+d*(9*np.cos(q))[:, None]
        for z, kl in ((0, kenar), (-13, 1.3), (-17, 1.3))[:1+2*bool(etek)]: tv.cizgi(e+d*z, kl, (t[1]-.02, t[1]), uc=(.6, .6), a=a)
        if etek:                                      # dokunmuş kenar: nokta dizisi, kumaş diye okutur
            for z, Q in ((-6.5, ornekle(e, 11.)), (0, ornekle(D[int(m*.10):]+(D[0]-U[0])/np.hypot(*(D[0]-U[0]))*-7, 13.))):
                for p in Q[1:-1]: tv.cizgi([p+d*z-(1.6, 0), p+d*z+(1.6, 0)], 3.6, (t[1]-.03, t[1]), uc=(1, 1))
    return U, D
def tutam(tv, C, gen, n=9, w=2.2, t=(0, .8), tohum=0, ort=True, uclu=.02, a=1.):
    """saç tutamı: C boyunca akan, uçta toplanan teller; gen: genişlik (sayı ya da u'nun işlevi)"""
    r = np.random.default_rng(tohum); P = ornekle(egri(C, 260), 4.); m = len(P); u = np.linspace(0, 1, m); d = np.gradient(P, axis=0); d /= np.maximum(np.hypot(*d.T)[:, None], 1e-6); nr = np.stack([-d[:, 1], d[:, 0]], 1); g = (gen*np.minimum(1, .45+u*3)*(1-u**2.2)**.75+uclu*gen) if np.isscalar(gen) else np.array([gen(q) for q in u])
    if ort: j = int(m*.93); tv.sil(np.vstack([(P+nr*g[:, None])[:j], (P-nr*g[:, None])[:j][::-1]]))
    f = r.uniform(0, 6.28)
    for i in range(n): s = -1+2*(i+.5)/n+r.normal(0, .05); s = s+.22*np.sin(u*6+f+s*2); Q = P+nr*(g*np.clip(s, -1.08, 1.08))[:, None]; e = int(m*r.uniform(.82, 1.)); b = int(m*r.uniform(0, .10)); tv.cizgi(Q[b:e], w*r.uniform(.5, .95)*np.clip(.45+.75*np.abs(np.sin(u[b:e]*3.1+f+i*.5)), .3, 1.1), t and (t[0]+(t[1]-t[0])*b/m, t[0]+(t[1]-t[0])*e/m), uc=(.2, .06), pay=.3, a=a)
    for s in (-1, 1): tv.cizgi(P+nr*(g*s)[:, None], w*np.linspace(1., .6, 20), t, uc=(.3, .1), pay=.25, a=a)
    return P
def kiz():
    """sunağın önünde genç kız: baş Hollar 1645 (Met 360821), sunak Hollar 1652 (Met 360727); örtü, saç, duman çizildi"""
    X, Y = YER['kiz']; en, boy, ox, oy, k = 2300, 1240, 190, 80, 1.7; sc = .39; gx, gy = ox+520-60*sc, oy+36-210*sc; q = lambda P: np.asarray(P, float)*sc+(gx, gy); r = np.random.default_rng(2)
    kutu = (40, 180, 2150, 2890); ink, ort = figur('masal/met_360821.jpg', kutu, KIZ, 1.25, acik=.70, koyu=.38, pen=420, kont=2.6, sc=sc, oturma=9); tv = Tuval(en, boy, k); g = lambda P: q(P)
    # sunak
    sa = .40; sx, sy = ox+92-2220*sa, oy+1092-2250*sa; si, so = figur('masal/met_360727.jpg', (2200, 1140, 3160, 2270), SUNAK, 1.25, acik=.72, koyu=.40, pen=420, kont=2.2, sc=sa, oturma=9); S = lambda P: np.asarray(P, float)*sa+(sx, sy); tv.koy(si, *S([(2200, 1140)])[0], sa/1.25, None, so); tv.koy(ink, *q([(40, 180)])[0], sc/1.25, None, ort)
    im = oku('masal/met_360821.jpg', kutu); kz = cizgial(im, 1.25, acik=.82, koyu=.50, pen=420, yum=.9); K = lambda P, w, o=8: tv.cizgi(q(izle(kz, (np.asarray(P, float)-kutu[:2])*1.25, oturma=o, yum=6)/1.25+np.array(kutu[:2])), w, uc=(.25, .25), pay=.25)
    K([(690, 1480), (720, 1640), (780, 1760), (850, 1840), (940, 1870), (1060, 1840), (1200, 1790), (1330, 1700), (1450, 1580)], [2., 3.4, 3.4, 2.4]); K([(960, 1290), (1000, 1330), (1050, 1350), (1090, 1345)], 3.4); K([(970, 1190), (1000, 1140), (1080, 1130), (1160, 1180), (1200, 1260)], [2., 3., 1.6]); K([(1290, 1480), (1340, 1520), (1400, 1535)], 3.4); K([(1290, 1430), (1360, 1385), (1430, 1390), (1480, 1440)], [2., 2.8, 1.8]); K([(905, 1620), (960, 1680), (1030, 1720), (1110, 1735)], [2., 3.4, 2.]); K([(1080, 1570), (1085, 1610), (1120, 1650), (1170, 1650)], [2., 3., 1.8]); K([(940, 1740), (990, 1765), (1040, 1755)], 1.8)
    # elbise: omuzdaki iğneden yelpaze gibi açılan kıvrımlar (kod)
    ig = np.array([1672, 2150.]); N = egri([(1672, 2150), (1600, 2182), (1450, 2197), (1300, 2227), (1150, 2287), (1000, 2362), (850, 2407), (700, 2472), (560, 2562), (400, 2660), (230, 2760), (60, 2900)], 200); KL = egri([(1690, 2110), (1770, 2060), (1880, 2090), (1990, 2190), (2080, 2370), (2130, 2620), (2150, 2920)], 120); tv.sil(q(np.vstack([N[14:150], (N[14:150]-(10, 86))[::-1]])), 3.); tv.sil(q(np.vstack([N, [(60, 3100), (2160, 3100)], KL[::-1]])))
    BI = egri([(60, 2900), (260, 3010), (640, 3030), (1060, 3010), (1440, 3000), (1760, 2990), (1980, 2970), (2150, 2920)], 200); n = 96; kat = 9
    for i in range(n):
        s_ = (i+.5)/n; z = 2*np.pi*kat*s_; sb = np.clip(s_+.86*math.sin(z+.4)/(2*np.pi*kat), .002, .998); e = BI[int(sb*(len(BI)-1))]; ac = math.atan2(e[1]-ig[1], e[0]-ig[0]); b0 = ig+np.array([math.cos(ac), math.sin(ac)])*(34+26*r.random()); u_ = np.linspace(0, 1, 60)[:, None]; sark = 300*(1-abs(2*sb-.72))*np.sin(u_*np.pi*.92)*(.75+.25*math.sin(sb*9)); P = b0*(1-u_)+e*u_+np.hstack([-sark*.10, sark]); k_ = .5-.55*math.cos(z+1.1); tv.cizgi(q(P), .85+1.75*k_, uc=(.35, .5), pay=.25, titre=.4, tohum=i)
    tv.cizgi(q(N[8:]), np.linspace(3., 2.2, 40), uc=(.6, .3)); tv.cizgi(q(N[8:]+(3, 26)), 1.4, uc=(.6, .3)); tv.cizgi(q(KL), 3., uc=(.4, .6)); tv.cizgi(q(egri([(1385, 1985), (1480, 2030), (1600, 2105), (1650, 2140)], 60)), 2.8, uc=(.3, .8)); tv.sil(q(ig+np.stack([np.cos(np.linspace(0, 6.28, 40)), np.sin(np.linspace(0, 6.28, 40))], 1)*56))
    for R_, w_ in ((54, 3.), (43, 1.4), (17, 2.4)): th = np.linspace(0, 2*np.pi, 70); tv.cizgi(q(ig+np.stack([np.cos(th), np.sin(th)], 1)*R_), w_, uc=(1, 1))
    for i in range(12): a_ = i*np.pi/6; tv.cizgi(q([ig+np.array([math.cos(a_), math.sin(a_)])*20, ig+np.array([math.cos(a_), math.sin(a_)])*40]), 2.6, uc=(.4, 1))
    dres = cokgen(tv.h, tv.w, q(np.vstack([N, [(60, 3100), (2160, 3100)], KL[::-1]]))*k)
    kaydet('m_kiz', tv, tuple(S([(2700, 1195)])[0]), tuple(q([(1840, 460)])[0]), X-ox, Y-oy, mil=tuple(q([(1200, 2870)])[0]), ort=np.maximum(dres, tvort(en, boy, k, [(ort, *q([(40, 180)])[0], sc/1.25), (so, *S([(2200, 1140)])[0], sa/1.25)])))
    # duman: Hollar'ın kendi dumanı büyütüldü, üstünden rüzgârla sağa kayan birkaç tel
    tv = Tuval(en, boy, 1.5); b = S([(2700, 1185)])[0]; du = cizgial(oku('masal/met_360727.jpg', (2470, 580, 3010, 1190)), 1.6, acik=.80, koyu=.50, pen=420, yum=.8); ds = .86; h_, w_ = du.shape; ym, xm = np.mgrid[0:h_, 0:w_].astype(f32)/1.6; mk = np.clip(1-np.maximum(np.abs(xm-262)/262, 0)**8, 0, 1)*sg(ym, 6, 30)*(1-cokgen(h_, w_, np.array([(400, 610), (400, 545), (540, 480), (540, 610)], float)*1.6))
    tv.koy(du, *(b-np.array([(2700-2470)*ds, (1185-580)*ds])), ds/1.6, mk, np.clip(mk-.02, 0, 1)*cokgen(h_, w_, np.array([(180, 610), (180, 480), (60, 420), (40, 330), (70, 260), (30, 190), (40, 110), (120, 40), (260, 20), (430, 60), (520, 150), (520, 240), (470, 330), (470, 430), (380, 500), (290, 520), (260, 610)], float)*1.6)); t = son(tv) if False else varis(tv.al(), tuple(b), (b[0]+60, b[1]-520), 1.5)
    kaydet('m_kiz_duman', tv, tuple(b), (b[0]+60, b[1]-520), X-ox, Y-oy, mil=tuple(b), t=t)
    # örtü: başlığın arkasından sağa
    tv = Tuval(en, boy, 1.5); bez(tv, q([(1640, 480), (1900, 330)]).tolist()+[(ox+1400, oy+78), (ox+1560, oy+34), (ox+1716, oy+84), (ox+1846, oy+44)], q([(1880, 1010), (2040, 1090)]).tolist()+[(ox+1400, oy+424), (ox+1560, oy+352), (ox+1716, oy+424), (ox+1866, oy+352)], 84, 3.6, .90, (.75, 2.3), (0, .92), 3, 1.5, 1, isik=.16)
    kaydet('m_kiz_ortu', tv, tuple(q([(1780, 620)])[0]), (ox+1846, oy+200), X-ox, Y-oy, mil=tuple(q([(1780, 740)])[0]), t=son(tv))
    # saç: enseden savrulan tutamlar
    tv = Tuval(en, boy, 1.5); e = q([(1600, 1480)])[0]
    for j, (p0, uz, dus, dal, gen) in enumerate((((1560, 1560), 760, 210, 44, 17), ((1600, 1500), 900, 120, 60, 20), ((1720, 1420), 700, 20, 46, 16), ((1640, 1460), 820, 66, -52, 19), ((1790, 1290), 640, -40, 38, 13), ((1520, 1600), 560, 250, -34, 13), ((1760, 1350), 860, -10, 40, 14))): a = q([p0])[0]; tutam(tv, [a, a+(uz*.16, 26+dal*.3), a+(uz*.36, 14+dus*.3+dal*.8), a+(uz*.60, dus*.55-dal*.7), a+(uz*.82, dus*.8+dal*.6), a+(uz, dus-dal*.4)], gen, 9, 2.4, (.02*j, .84+.02*j), 40+j)
    kaydet('m_kiz_sac', tv, tuple(e), (e[0]+860, e[1]+100), X-ox, Y-oy, mil=tuple(e), t=son(tv))
def kiz_gemi():
    """rüzgârı bekleyen filo: ufukta üç küçük gemi ve birkaç dalga (kızın sağında)"""
    import masal_gemi as G, masal_dalga as D
    X, Y = YER['kiz']; k = 2.4; tv = Tuval(760, 300, k)
    for g, sc, x, y in ((G.D, .115, 30, 92), (G.C, .115, 470, 40), (G.B, .108, 250, -10)): ink, ort = G.gemi(g, sc, .8, 1.); o = cv2.GaussianBlur(ort, (0, 0), 2); tv.koy(np.clip(ink*1.15, 0, 1), x, y, sc/.8, None, ort)
    A = np.arange(0, 761, 4.); D.tepe(tv, A, D.sirt(A, [(60, 12, 60, 34), (240, 16, 70, 40), (430, 13, 60, 34), (620, 16, 70, 40)], 206, (2, 90), 3), 40, 7, 3, (.9, 1.7), (0, 1), 2.0, 14.); D.tepe(tv, A, D.sirt(A, [(-10, 16, 60, 40), (150, 20, 80, 44), (350, 17, 70, 40), (540, 20, 80, 44), (740, 16, 60, 34)], 236, (2.4, 120), 5), 70, 9, 5, (1., 2.), (0, 1), 2.4, 18.); m = np.minimum(1, sg(np.arange(tv.w)/k, 0, 110)*(1-sg(np.arange(tv.w)/k, 640, 755)))[None].repeat(tv.h, 0)*(1-sg(np.arange(tv.h)/k, 262, 298))[:, None]; tv.silmaske(1-m.astype(f32)); tv.t[:] = -1
    kaydet('m_kiz_gemi', tv, (20, 220), (700, 120), X+1270, Y+790, mil=(380, 210))
def tvort(en, boy, k, L):
    o = Tuval(en, boy, k)
    for m_, x, y, s_ in L: o.koy(m_, x, y, s_)
    return o.al()
def son(tv):
    """yalnız çizilmiş çizgi varsa: elle verilen sırayı boşluğa yayar"""
    m = (tv.t < 0).astype(np.uint8); d, L = cv2.distanceTransformWithLabels(m, cv2.DIST_L2, 3, labelType=cv2.DIST_LABEL_PIXEL); v = np.zeros(L.max()+1, f32); v[L[m == 0]] = tv.t[m == 0]; t = v[L]; return esitle(t+.012*gurultu(*t.shape, 60*tv.k, 5), tv.al())
if __name__ == '__main__':
    for a in sys.argv[1:]: t = time.time(); b = a.split(':'); globals()[b[0]](*b[1:]); print(a, f'{time.time()-t:.1f} sn')
