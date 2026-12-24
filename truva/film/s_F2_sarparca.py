"""F2 sarılma parçaları (portre ekibinin fırçasıyla, kopyalamadan çağırılır): python s_F2_sarparca.py sirt | ust | tac | bas | bak
  sF2_ksirt    kralın omuzdan aşağısı, arkadan yandan (sağa dönük, öne eğik): lacivert kaftan, turkuaz yaka. Mil boyun (893,1992)
  sF2_kust     kralın yakın kolunun üstü: geniş yen, ağzı turkuaz astarlı. Mil omuz (0,0); dirsek (78,60). Önkol ve el sF2_elk
  sF2_tac_on, sF2_tac_ark   tacın öndeki ve arkadaki yayı; portredeki tacın aynısı, düşerken halka olur. Mil halkanın ortası (922,1806)
  sF2_kbas     p_priamos_bas'ın taçsız eşi (aynı kod, taç satırları çıkarılmış). Mil boyun"""
import sys, inspect, re, time, json
import portre_kur as KU, portre_el as E
from portre_boya import *
from portre_kur import filiz, seri
BAK = VERI+'/sahne_F2/'; O_ = lambda dx, dy: (893+dx, 1992+dy)
LC, YK0, YK1 = R(.315, .070, .062), R(.56, .30, .085), R(.72, .55, .20)
def cicek(x, y, b, a0): return [([(x+math.cos(a)*b*.28, y+math.sin(a)*b*.28), (x+math.cos(a)*b*.62, y+math.sin(a)*b*.62), (x+math.cos(a)*b, y+math.sin(a)*b)], [b*.18, b*.52, b*.30], (.6, .8)) for a in np.arange(4)*math.pi/2+a0]
def puskul(P0, yon_, n, t, boy=(9, 15)):               # yaka kenarının altın dikişi
    r = np.random.default_rng(t+40); E_ = egri_ac(P0, 40); d = np.gradient(E_, axis=0); s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(E_, axis=0), axis=1))]; L = []
    for u in np.linspace(.03, .97, n)+r.normal(0, .004, n): i = int(np.interp(u*s_[-1], s_, np.arange(len(E_)))); v = d[i]/np.linalg.norm(d[i]); nn = np.array([-v[1], v[0]])*yon_; b_ = r.uniform(*boy); a = E_[i]-nn*r.uniform(-1., 1.); L.append(([a, a+nn*b_*.5+v*r.uniform(.5, 2.), a+nn*b_+v*r.uniform(2, 4.5)], [1.7*r.uniform(.8, 1.2), 1.5, .3], (.5, .1)))
    return L
def turkuaz(P, m, t):
    d = cv2.distanceTransform((m > .5).astype(np.uint8), cv2.DIST_L2, 5)/P.k; C_ = YK0+(YK1-YK0)*(np.clip(.42+.30*gurultu(P.h, P.w, 34*P.k/6, t)+.22*gurultu(P.h, P.w, 9*P.k/6, t+1)+.30*yum(d, 2, 10), 0, 1))[..., None]; P.T.sur(puruz(m, t), C_*(1+.16*P.cn-.35*yum(3.2-d, 0, 3.2))[..., None])
def kat_(P, L, taban=0.):                             # kumaşın katları: [(eğri, genişlik, güç)] yumuşak gölge
    g = np.zeros((P.h, P.w), f32)+taban
    for q, w, a in L: g = np.maximum(g, bula(P.T.firca([(q, w, (.3, .3))], titre=0).astype(f32)/255, w*.55*P.k)*a)
    return np.clip(g, 0, 1)
def sirt():
    t0 = time.time(); P = E.Bos(*O_(-262, -84), *O_(96, 336), 6); T = P.T; X, Y = P.X, P.Y; q = lambda L: [O_(*p) for p in L]
    GV = q([(34, -2), (8, -26), (-24, -44), (-60, -54), (-96, -50), (-130, -36), (-162, -10), (-188, 24), (-206, 64), (-218, 112), (-227, 168), (-234, 236), (-240, 340), (80, 340), (74, 230), (70, 160), (66, 100), (58, 50), (48, 16)])
    YK = q([(40, 8), (22, -18), (-4, -38), (-30, -54), (-62, -64), (-98, -60), (-128, -46), (-152, -26), (-150, -8), (-138, 14), (-122, 30), (-96, 22), (-64, 22), (-30, 28), (2, 38), (30, 50), (46, 40)])
    P.taban(); mg, my = T.maske(GV), T.maske(YK); P.A = P.genis(np.maximum(mg, my), 1.8); S0 = (-58, 48)
    KT = [([(-40, 60), (-90, 96), (-150, 126), (-206, 140)], 15, .72), ([(-34, 78), (-76, 140), (-124, 210), (-170, 300)], 17, .85), ([(-14, 96), (-30, 170), (-56, 250), (-80, 336)], 16, .80), ([(20, 110), (16, 190), (4, 270), (-6, 336)], 15, .72), ([(58, 90), (58, 180), (52, 260), (50, 336)], 16, .85), ([(-150, 0), (-184, 60), (-200, 120)], 10, .35), ([(-60, 26), (-10, 40), (30, 56)], 11, .70)]
    kat = kat_(P, [(q(a), b, c) for a, b, c in KT]); G = P.isik([], [(q([(-140, -10), (-170, 26), (-192, 76), (-203, 118)]), [8, 20, 24, 12], .98, 5), (q([(-196, 164), (-206, 230), (-210, 320)]), [8, 20, 16], .92, 5), (q([(-96, 60), (-130, 84), (-160, 98)]), [4, 13, 5], .62, 4), (q([(-92, 156), (-130, 224), (-156, 290)]), [5, 14, 9], .56, 4), (q([(-46, 170), (-72, 250), (-90, 330)]), [4, 10, 8], .46, 4), (q([(34, 150), (28, 230), (22, 320)]), [3, 8, 6], .34, 4)])
    lc = LC*(1+.55*np.clip(kat_(P, [(q([(-70, 86), (-120, 150), (-170, 210)]), 22, .8), (q([(-30, 130), (-60, 220), (-90, 320)]), 20, .7), (q([(6, 140), (-10, 240), (-24, 330)]), 18, .55), (q([(-90, 44), (-140, 60), (-184, 92)]), 18, .7)]), 0, 1))[..., None]
    P.kumas(mg, lc, G, kat*.92, -.95*np.ones_like(X), (4.4, 2.2), 21, .12, .94)
    L = filiz(*O_(-118, 128), 27, -2.2, -1)+filiz(*O_(-150, 188), 25, -1.0, 1)+filiz(*O_(-62, 128), 24, -.8, 1)+filiz(*O_(-108, 262), 26, -2.0, -1)+filiz(*O_(-26, 214), 22, -1.2, 1)+filiz(*O_(-178, 262), 22, -2.2, -1)+filiz(*O_(24, 250), 20, -2., -1)+cicek(*O_(-88, 196), 8.4, .3)+cicek(*O_(-128, 72), 7.6, .6)+cicek(*O_(-46, 292), 7.6, .1)+cicek(*O_(-150, 314), 7.6, .4)+cicek(*O_(18, 178), 6.4, .2); P.altin_cizgi(L, 41, .96)
    P.ic([(q(a), [.6, 2.2, 2.6, 1.8, .6], (.1, .1)) for a in ([(-44, 58), (-94, 92), (-152, 122), (-200, 136)], [(-36, 76), (-78, 138), (-126, 208), (-172, 298), (-186, 330)], [(-14, 92), (-32, 170), (-58, 250), (-80, 330)], [(18, 106), (14, 190), (2, 270), (-8, 330)], [(52, 84), (52, 170), (48, 250), (46, 330)], [(-150, 16), (-178, 60), (-192, 104)], [(-120, 40), (-160, 66), (-190, 74)])], .88, R(.070, .050, .060), 51, .12, .12)
    turkuaz(P, my, 71); T.sur(kat_(P, [(q([(30, 30), (-10, 16), (-44, 8)]), 13, .9), (q([(-120, -34), (-134, -10), (-130, 12)]), 7, .5)])*my, R(.20, .10, .045), .62)
    UST = q([(36, 4), (20, -18), (-4, -37), (-30, -53), (-62, -63), (-98, -59), (-128, -45), (-151, -26)]); ALT = q([(-150, -8), (-138, 13), (-122, 29), (-96, 21), (-64, 21), (-30, 27), (2, 37), (30, 49)])
    P.altin_cizgi(puskul(ALT, -1, 26, 4, (8, 14)), 83, .96); P.altin_cizgi(puskul(UST[4:], 1, 9, 5, (7, 11)), 85, .85); P.ic([(UST, 2.2, (.5, .6)), (ALT, 1.6, (.5, .5)), ([UST[-1], q([(-154, -16)])[0], ALT[0]], 1.8, (.8, .8))], .92, t=86); P.ic([(q([(-20, -40), (-14, -14), (-22, 12)]), [.3, 1.6, .3], (.1, .1)), (q([(-86, -56), (-92, -28), (-86, 0)]), [.3, 1.4, .3], (.1, .1))], .55, R(.16, .09, .06), 87, .1, .2)
    C, A = P.dokusu(17); yaz_parca('sF2_ksirt', T, (893, 1992), dict(omuz=[893+S0[0], 1992+S0[1]]), C=C, A=A); print('sirt', C.shape, round(time.time()-t0, 1))
def ust():
    t0 = time.time(); P = E.Bos(-70, -66, 134, 150, 8); T = P.T
    KL = [(-50, -20), (-36, -40), (-8, -50), (22, -46), (52, -30), (80, -6), (102, 22), (112, 48), (110, 78), (98, 106), (78, 128), (60, 126), (36, 110), (8, 88), (-20, 62), (-42, 30), (-52, 4)]; AG = [(102, 20), (113, 48), (111, 80), (98, 108), (78, 130)]
    P.taban(); m = T.maske(KL); P.A = P.genis(m, 1.9); KT = [([(-40, 26), (0, 34), (40, 44), (84, 64)], 12, .75), ([(-20, 58), (20, 74), (58, 96), (80, 118)], 12, .80), ([(-10, -20), (30, 0), (70, 30), (100, 50)], 9, .45), ([(60, 126), (30, 106), (0, 82)], 12, .85)]; kat = kat_(P, KT); G = P.isik([], [([(-34, -26), (-6, -36), (24, -32), (54, -14), (82, 12), (98, 34)], [6, 15, 17, 14, 12, 6], .98, 5), ([(-30, 6), (6, 14), (44, 24), (80, 44)], [3, 9, 9, 4], .55, 4), ([(8, 54), (44, 70), (78, 92)], [3, 8, 4], .42, 4)])
    P.kumas(m, LC*(1+.4*kat_(P, [([(-30, -6), (10, 6), (56, 20), (90, 46)], 18, .9), ([(0, 48), (40, 62), (80, 84)], 14, .7)]))[..., None], G, kat*.9, .55*np.ones_like(P.X), (4.4, 2.2), 23, .12, .94); P.altin_cizgi(filiz(12, 28, 24, -.6, 1)+filiz(60, 60, 20, -2.2, -1)+cicek(-20, 22, 7., .3)+cicek(88, 62, 6., .5), 43, .96)
    P.ic([(a, [.5, 2.0, 2.4, 1.6, .5], (.1, .1)) for a in ([(-42, 24), (0, 33), (42, 44), (86, 64)], [(-22, 56), (20, 73), (58, 95), (82, 116)], [(-6, -18), (32, 2), (70, 30), (98, 50)], [(30, 88), (56, 104), (72, 122)])], .88, R(.070, .050, .060), 53, .12, .12)
    bt = T.firca([(AG, 11., (.7, .7))], titre=0).astype(f32)/255; turkuaz(P, bt, 73); P.A = np.maximum(P.A, P.genis(bt, 1.6)); P.altin_cizgi(puskul([(97, 22), (107, 48), (105, 78), (93, 104), (74, 124)], 1, 13, 7, (5, 9)), 87, .95); P.ic([([(97, 20), (107, 48), (105, 79), (92, 105), (73, 126)], 1.3, (.5, .5)), ([(108, 18), (119, 48), (117, 82), (103, 111), (82, 134)], 1.8, (.5, .5))], .9, t=88)
    C, A = P.dokusu(19); yaz_parca('sF2_kust', T, (0, 0), dict(dirsek=[78, 60]), C=C, A=A); print('ust', C.shape, round(time.time()-t0, 1))
def ssirt():
    """genç adamın sırtı (sarılma): bordo pelerin, omuzda altın kazıma, altında yeşil yenin başı. Mil boyun (1256,2008)"""
    t0 = time.time(); q = lambda L: [(1256+x, 2008+y) for x, y in L]; P = E.Bos(1256-120, 2008-30, 1256+230, 2008+350, 6); T = P.T
    GV = q([(-34, 8), (0, 4), (26, 10), (58, 14), (92, 18), (122, 32), (146, 60), (163, 100), (174, 150), (182, 210), (190, 280), (196, 356), (-110, 356), (-104, 250), (-96, 160), (-84, 90), (-62, 40)])
    P.taban(); m = T.maske(GV); P.A = P.genis(m, 1.8); KT = [([(20, 24), (34, 90), (30, 180), (20, 350)], 15, .75), ([(70, 24), (92, 90), (96, 190), (92, 350)], 16, .85), ([(112, 40), (138, 110), (148, 210), (152, 350)], 14, .75), ([(-20, 30), (-24, 110), (-34, 220), (-40, 350)], 16, .80), ([(44, 60), (60, 140), (62, 250)], 10, .40)]; kat = kat_(P, [(q(a), b, c) for a, b, c in KT])
    G = P.isik([], [(q([(96, 26), (122, 46), (142, 84), (155, 134), (163, 190)]), [8, 20, 22, 18, 8], .98, 5), (q([(168, 210), (174, 270), (178, 340)]), [5, 14, 12], .85, 5), (q([(44, 22), (58, 60), (66, 110), (68, 160)]), [6, 15, 14, 5], .80, 4), (q([(-2, 30), (4, 90), (0, 150)]), [4, 11, 5], .60, 4), (q([(118, 130), (122, 200), (122, 280)]), [4, 12, 8], .55, 4), (q([(76, 200), (76, 270), (72, 340)]), [4, 12, 9], .50, 4), (q([(-6, 200), (-14, 280), (-18, 345)]), [3, 9, 7], .42, 4)])
    P.kumas(m, R(.105, .085, .205)*(1+.45*kat_(P, [(q([(50, 40), (74, 130), (78, 260)]), 20, .8), (q([(120, 70), (128, 180), (130, 300)]), 18, .7), (q([(4, 60), (2, 200), (-10, 330)]), 20, .7)]))[..., None], G, kat*.92, 1.25*np.ones_like(P.X), (4.4, 2.15), 21, .45, 1., .13)
    P.ic([(q(a), [.6, 2.2, 2.6, 1.8, .6], (.1, .1)) for a in ([(22, 26), (36, 90), (32, 180), (22, 330)], [(72, 26), (94, 92), (98, 190), (94, 330)], [(114, 44), (140, 112), (150, 210), (154, 330)], [(-18, 34), (-22, 110), (-32, 220), (-38, 330)], [(46, 64), (62, 140), (64, 230)])], .85, R(.070, .050, .060), 51, .12, .12)
    C, A = P.dokusu(17); yaz_parca('sF2_ssirt', T, (1256, 2008), C=C, A=A); print('ssirt', C.shape, round(time.time()-t0, 1))
def asa():
    """kralın asası: nar biçimli tek topuz (eskisi kollu yaprak, küçükte haç gibi okunuyordu). Mil eski asanınki (905,2150)"""
    t0 = time.time(); P = E.Bos(738, 1788, 940, 2172, 8); T = P.T; u = np.array((-113., -274.)); u /= np.hypot(*u); n = np.array((-u[1], u[0])); q = lambda L: [(905+u[0]*a+n[0]*b, 2150+u[1]*a+n[1]*b) for a, b in L]
    da = lambda a0, ra, rb, k=40, us=1.: [(a0+ra*math.sin(f), rb*np.sign(math.cos(f))*abs(math.cos(f))**us) for f in np.linspace(0, 2*math.pi, k, endpoint=False)]; C0 = 321.
    CUB = T.maske(q([(-14, -4.4), (300, -4.0), (300, 4.0), (-14, 4.4)])); NAR = T.maske(q(da(C0, 21, 22.5))); BOG = [T.maske(q(da(a, ra, rb, 40, .6))) for a, ra, rb in ((297, 5.2, 9.5), (287, 3.2, 7.0), (196, 4.6, 7.6), (187, 2.6, 6.2))]
    TAC = np.maximum.reduce([T.maske(q([(C0+15, -8+w), (C0+15, 8+w), (C0+27+h, 7.4*s+w*1.0), (C0+36+h, 10.0*s+w), (C0+27, 1.4*s+w)])) for w, s, h in ((-3, -.62, 0), (3, .62, 0))]+[T.maske(q([(C0+15, -6), (C0+15, 6), (C0+30, 5.4), (C0+42, 0), (C0+30, -5.4)]))])
    P.taban(); hep = np.maximum.reduce([CUB, NAR, TAC]+BOG); P.A = P.genis(hep, 1.9); X, Y = P.X, P.Y; w_ = (X-905)*n[0]+(Y-2150)*n[1]; s_ = (X-905)*u[0]+(Y-2150)*u[1]
    P.altin(CUB, 3, 1-.34*yum(w_, -1., 3.6)); P.altin(TAC, 7, .92)
    for i, b in enumerate(BOG): P.altin(b, 9+i, 1.04-.26*yum(w_, -2., 6.))
    r = np.hypot(w_/22.5, (s_-C0)/21.); P.altin(NAR, 5, (1.10-.44*np.clip(r, 0, 1)**2.2-.20*yum(w_, 2, 18)))
    P.ic([(q([(C0-19.5*math.cos(b*.0), f*3.), (C0-9, f*12.5), (C0+1, f*15.6), (C0+11, f*12.2), (C0+18.6, f*4.6)]), [.5, 1.5, 1.9, 1.4, .5], (.1, .1)) for f in (-1., -.42, .28, .92) for b in (0,)], .82, R(.20, .13, .06), 61, .10, .10)
    P.ic([(q([(-10, 1.6), (120, 1.4), (292, 1.2)]), .9, (.4, .4)), (q(da(297, 5.2, 9.5, 24, .6)+da(297, 5.2, 9.5, 24, .6)[:1]), 1.0, (.5, .5)), (q(da(196, 4.6, 7.6, 24, .6)+da(196, 4.6, 7.6, 24, .6)[:1]), 1.0, (.5, .5)), (q([(C0+17, -7), (C0+18.6, 0), (C0+17, 7)]), 1.4, (.4, .4))], .80, R(.16, .10, .06), 62, .10, .10)
    P.altin_cizgi([(q([(C0-11, -8), (C0+1, -10.6), (C0+11, -7)]), [.5, 2.2, .5], (.1, .1))], 66, 1.35)
    C, A = P.dokusu(23); yaz_parca('sF2_asa2', T, (905, 2150), C=C, A=A); print('asa', C.shape, round(time.time()-t0, 1))
def elb():
    """bekçinin yumruğu: l_el_surgu'dan türer (yen pas rengi, bilekteki ip izi gri). l_el_surgu değişirse bir kez daha çalıştırılır"""
    im = cv2.imread(KOK_+'l_el_surgu_izsiz.png', -1).astype(f32); j = json.load(open(KOK_+'l_el_surgu_izsiz.json')); B, G, R_ = im[..., 0], im[..., 1], im[..., 2]; L = .114*B+.587*G+.299*R_
    y = bula(np.clip((G-np.maximum(R_, B)+1)/9, 0, 1), 1.2)[..., None]; im[..., :3] = im[..., :3]*(1-y)+np.dstack([L*.50, L*.74, L*1.75])*y; k = (np.clip((R_-G-8)/20, 0, 1)*np.clip(1-(G-B-6)/22, 0, 1))[..., None]; im[..., :3] = im[..., :3]*(1-k)+np.dstack([L*.98, L*.95, L*.97])*k
    cv2.imwrite(KOK_+'sF2_elb.png', np.clip(im, 0, 255).astype(np.uint8)); json.dump(j, open(KOK_+'sF2_elb.json', 'w')); print('elb', im.shape)
BANT = [(845, 1794), (872, 1787.4), (902, 1785), (932, 1786.6), (960, 1791.4), (984, 1802), (998, 1815)]; SUSY = ((861, 1785, 13, -.35), (902, 1782, 15, 0.), (951, 1786, 13.5, .22), (990, 1806, 13, .62))
ARKA = [(845, 1794), (848, 1806), (866, 1819), (894, 1827), (926, 1829), (956, 1827), (980, 1822), (998, 1815)]; SUSA = ((866, 1812, 10.5, -.24), (905, 1821, 12, -.04), (944, 1821, 12, .10), (978, 1816, 10, .34))
def tac():
    def yaprak(x, y, b, aci, w_): c, s_ = math.cos(aci), math.sin(aci); return ([(x, y), (x+c*b*.5, y+s_*b*.5), (x+c*b, y+s_*b)], [w_*.35, w_, w_*.55], (.7, .8))
    for ad, B_, SY, on in (('sF2_tac_ark', ARKA, SUSA, 0), ('sF2_tac_on', BANT, SUSY, 1)):
        P = E.Bos(828, 1752, 1018, 1846, 8); T = P.T; P.taban(); SUS = []
        for x, y, b, a0 in SY: SUS += [yaprak(x, y, b, -math.pi/2+a0, b*.52), yaprak(x-1, y, b*.74, -math.pi*.93+a0, b*.40), yaprak(x+1, y, b*.74, -math.pi*.07+a0, b*.40), ([(x-b*.42, y+1.2), (x, y+2.4), (x+b*.42, y+1.2)], [b*.12, b*.22, b*.12], (.5, .5))]
        ss = T.firca(SUS, tohum=91).astype(f32)/255; ton_ = 1. if on else .60; bm = T.firca([(B_, 6.6 if on else 7.6, (.8, .8))], titre=0).astype(f32)/255; P.ic([(B_, 8.6 if on else 9.4, (.8, .8))], .95, t=112); P.altin_cizgi([(B_, 5.6 if on else 6.4, (.85, .85))], 113, .95*ton_); P.ic([(np.array(B_)+(0, 1.9), .7, (.3, .3)), (np.array(B_)-(0, 1.9), .7, (.3, .3))], .75, R(.10, .16, .24), 114); P.ic([([(x-.4, y), (x+.4, y+.1)], 2.0, (1, 1)) for x, y in egri_ac(B_, 5)[2:-2:3]], .85, R(.10, .14, .22), 115)
        m = puruz(ss, 116, .10, 2., .6); P.altin(m, 117, 1.02*ton_); P.ic([([(x, y-2), (x+math.cos(-math.pi/2+a0)*b*.72, y+math.sin(-math.pi/2+a0)*b*.72)], [.7, .2], (.3, .1)) for x, y, b, a0 in SY], .6, R(.10, .16, .24), 118); P.A = np.maximum(P.genis(ss, 1.5), P.genis(bm, 1.6)); C, A = P.dokusu(7); yaz_parca(ad, T, (922, 1806), C=C, A=A)
def bas():
    """p_priamos_bas'ın kodunu alır, tacı çizen üç parçayı çıkarır; rastgele sıra bozulmaz, yüz birebir aynı kalır"""
    s = inspect.getsource(KU.priamos_bas); n = 0
    for a, b in ((r"SUS \+= \[yaprak.*", "pass"), (r"ss = T\.firca\(SUS, tohum=91\)\.astype\(f32\)/255;", "ss = np.zeros((P.h, P.w), f32);"), (r"P\.ic\(\[\(BANT, 5\.4.*", "pass"), (r"m = puruz\(ss, 116.*", "pass")): s, k = re.subn(a, b, s); n += k
    assert n == 4, n; g = dict(vars(KU)); exec(s, g); T, C, A, mil = g['priamos_bas'](); yaz_parca('sF2_kbas', T, mil, C=C, A=A); print('bas', C.shape)
def bak():
    import json; T_ = []
    for ad in ('sF2_ksirt', 'sF2_kust', 'sF2_tac_ark', 'sF2_tac_on', 'sF2_kbas'):
        i = cv2.imread(f'{KOK_}{ad}.png', -1); q = (i[..., :3]*(i[..., 3:]/255.)+np.array((90, 30, 90))*(1-i[..., 3:]/255.)).astype(np.uint8); s = 900/max(q.shape[:2]); q = cv2.resize(q, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); c = np.zeros((900, 900, 3), np.uint8); c[:q.shape[0], :q.shape[1]] = q; T_.append(c)
    T_.append(np.zeros_like(T_[0])); cv2.imwrite(BAK+'sar_parca2.jpg', np.vstack([np.hstack(T_[:3]), np.hstack(T_[3:])]), [1, 88])
KOK_ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'parca')+'/'
if __name__ == '__main__': [globals()[a]() for a in sys.argv[1:]]
