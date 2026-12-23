"""164v kesiklerinin tarifi: hangi figür, dönme noktası, örtülen yerin tamamlanması. Koordinat: 164v dünya birimi.
Baş ayrı olanlar: AD = başsız gövde, AD_bas = boyundan dönen baş (oyun.kisi ve kass_oyna.kisi ikisini birleştirir)."""
import json, numpy as np, cv2
import kass_cizim as KC, kass_boya as K, kass_at as KA
from motor import egri
KESIK = {}
def kes(ad, fig, mil, ek=None, **k): KESIK[ad] = dict(fig=([fig] if isinstance(fig, str) else fig) if fig else [], mil=mil, ek=ek, **k)
B0 = K.bolgeler(); ADLAR = lambda f: [b['ad'] for b in B0 if b.get('figur') == f]
haric = lambda f, tut: [a for a in ADLAR(f) if not any(a.startswith(t) for t in tut)]
E_ = lambda P, n=90: egri(np.array(P, float), n)
# ---------------------------------------------------------------- at, kapak, çelenk
kes('c_at', 'c_at', (330, 1262), yuz=['at'], yuz_pay=40, olcek=4)
KAP = [a for a in ADLAR('c_at') if a in ('at_kanat', 'at_aralik', 'at_surgu', 'at_surgu_kol') or a.startswith(('at_mentese', 'at_halka', 'at_kopru'))]
def boyun(C):      # başın altında boyun sürer
    P = E_([(416, 650), (436, 645), (456, 650), (470, 664), (477, 690), (479, 730), (478, 790), (470, 760), (440, 730), (418, 722), (403, 706), (405, 686), (409, 668), (416, 650)], 120); C.sil(P); C.bolge('boyunek', 'beyaz', P); C.firca([(417, 650), (437, 645.6), (456, 651), (470, 664), (477, 690), (479, 730), (478.5, 790)], 1.5, (.8, .8), n=140)
    for a, b in (((426, 668), (446, 736)), ((436, 662), (456, 740)), ((447, 660), (464, 742)), ((458, 664), (471, 744))): C.firca([a, ((a[0]+b[0])/2+4, (a[1]+b[1])/2), b], [.4, .95, .4], (.2, .1), n=60)
def delik(C):      # kapağın yeri: simsiyah açıklık, kenarında tahta kalınlığı
    C.dolu('kasa', 'altin', KA.KASA, 1.5, ton=[.80, .82, .88]); f = lambda u, v, n=20: KA.ara(np.linspace(*u, n), np.linspace(*v, n)); Q = np.vstack([f((.075, .985), (.035, .035)), f((.985, .985), (.035, .94)), f((.985, .075), (.94, .94)), f((.075, .075), (.94, .035))]); C.sil(Q); C.bolge('kara', 'kara', Q); C.cevre(Q, 1.1)
    for u, v, a, b in ((0, 0, .075, .035), (1, 0, .985, .035), (1, 1, .985, .94), (0, 1, .075, .94)): C.firca([KA.ara(np.array(float(u)), np.array(float(v))), KA.ara(np.array(a), np.array(b))], 1.1, (.9, .9), n=10)
kes('c_at_govde', 'c_at', (330, 1262), boyun, cik=['at_bas', 'at_celenk']+KAP, son=delik)
kes('c_at_bas', 'c_at', (438, 716), None, cik=haric('c_at', ['at_bas']), yuz=['at'], yuz_pay=40, olcek=8, delik=900)
kes('c_at_celenk', 'c_at', (476, 636), None, cik=haric('c_at', ['at_celenk']), olcek=8, delik=60)
MEN_ = tuple(float(v) for v in KA.ara(np.array(0.), np.array(.5)))
kes('c_at_delik', None, MEN_, delik, kutu=(385, 885, 475, 1005), olcek=8, delik=20)
kes('c_at_kapak', 'c_at', MEN_, None, cik=[a for a in ADLAR('c_at') if a not in KAP or a in ('at_aralik', 'at_kopru2')], olcek=8, delik=60, kontur=.9, yum=.9, ada=20)
def kapak_ic(C):      # kanadın içi: ham tahta, iki kuşak
    C.dolu('ic', 'kahve', KA.KANAT, 1.5); r = C.r
    for u in (.24, .47, .70): C.firca(KA.ara(np.full(20, u), np.linspace(.01, .99, 20)), 1.0, (.9, .9), n=60)
    for _ in range(26): u, v = r.uniform(.03, .88), r.uniform(.03, .8); C.firca(KA.ara(np.full(8, u)+.004*np.sin(np.arange(8)), np.linspace(v, min(.97, v+r.uniform(.08, .24)), 8)), .5, (.3, .1), n=20)
    for v in (.17, .80): P = KA.serit_(KA.ara(np.linspace(.015, .89, 16), np.full(16, v)), 9.); C.dolu(f'kusak{v}', 'kahve', P, 1.1, altin=1.3); [C.dolu(f'civi{v}{u}', 'altin', KA.daire(*KA.ara(np.array(u), np.array(v)), 1.2), .6) for u in (.12, .35, .58, .80)]
kes('c_at_kapak_ic', None, MEN_, kapak_ic, kutu=(385, 885, 475, 1005), olcek=8, delik=60)
# ---------------------------------------------------------------- araba ve tekerlekler
def araba(C):
    P = [(55, 1338), (95, 1325), (150, 1303), (215, 1301.5), (345, 1165), (487, 1163), (487, 1178), (340, 1321), (275, 1331)]; C.dolu('plat', 'kahve', P, 1.5); r = C.r
    C.dolu('kenar', 'kahve', [(55, 1338), (275, 1331), (277, 1346), (60, 1353)], 1.4, ton=[.62, .66, .70])
    for u in (.18, .36, .53, .70, .86): p, q = np.array((215+125*u, 1302+18*u)), np.array((345+142*u, 1165-2*u)); C.firca([p, (p+q)/2+(.6, .4), q], [1.2, 1.3, 1.1], (.9, .9), n=60)
    for _ in range(46): u, v = r.uniform(.02, .98), r.uniform(.04, .8); a = np.array((215+125*u, 1302+18*u)); b = np.array((345+142*u, 1165-2*u)); p = a+(b-a)*v; q = a+(b-a)*min(.98, v+r.uniform(.07, .2)); C.firca([p, (p+q)/2+(r.uniform(-.5, .5), .3), q], .7, (.3, .1), n=20)
    for u in (.3, .62): p = np.array((60+155*u, 1337-35*u)); C.firca([p, p+(60*(1-u)+20, -3)], .8, (.4, .1), n=20)
kes('c_araba', 'c_araba', (270, 1322), araba)
T = K.TEKER
def yan_dolu(ad):
    cx, cy, rx, ry, _ = T[ad]; dx = {'c_teker_1': -13., 'c_teker_2': -13.5, 'c_teker_3': -11.}[ad]
    def f(C):
        t = np.linspace(0, 2*np.pi, 60); A = np.stack([cx+dx+rx*.98*np.cos(t), cy+ry*.985*np.sin(t)], 1); H = cv2.convexHull(np.vstack([A, A-(dx, 0)]).astype(np.float32))[:, 0]; C.dolu('yan', 'kahve', H, 1.5, ton=[.78, .82, .84], altin=.8); s = np.linspace(np.pi*.55, np.pi*1.45, 40)
        for k_ in (.30, .62): C.firca(np.stack([cx+dx*(1-k_)+rx*.98*np.cos(s), cy+ry*.985*np.sin(s)], 1)[::4], [.6, 1.1, .6], (.2, .2), n=80)
        C.bolge('yuzu', 'kahve', np.stack([cx+rx*np.cos(t), cy+ry*np.sin(t)], 1), ton=[.5, .55, .6])
    return f
def yuz_daire(ad):      # tekerleğin yüzü gerçek daire (dönerken bozulmasın): kass_oyna.teker() basıklaştırır
    cx, cy, rx, ry, _ = T[ad]
    def f(C):
        t = np.linspace(0, 2*np.pi, 90, endpoint=False); C.bolge('yuz', 'altin', np.stack([cx+ry*np.cos(t), cy+ry*np.sin(t)], 1)); A, G = K.teker_cizgi(None); Z = lambda q: np.asarray(q)*ry+(cx, cy)
        for q, w in A: K.firca_ham(C.L, C.T(Z(q)), w*ry*.86)
        C.sil(Z(np.stack([.25*np.cos(t), .25*np.sin(t)], 1)))
        for q, w in G: K.firca_ham(C.L, C.T(Z(q)), w*ry*.86)
    return f
for q in T: x_, y_, rx_, ry_, _ = T[q]; kes(q, None, T[q][:2], yuz_daire(q), kutu=(int(x_-ry_-12), int(y_-ry_-12), int(x_+ry_+12), int(y_+ry_+12)), olcek=6, delik=40); kes(q+'_yan', None, T[q][:2], yan_dolu(q), kutu=(int(x_-rx_-30), int(y_-ry_-12), int(x_+rx_+14), int(y_+ry_+12)), delik=900)
kes('c_halat', 'c_halat', (479, 1046), None, olcek=6, kontur=.9, delik=40, ada=60)
# ---------------------------------------------------------------- çocuklar ve genç kızlar
def ayaklar(C, *P):
    for i, (x, y, yn) in enumerate(P): C.ayak(f'ayak{i}', x, y, 15., yn)
PI = np.pi
def cocuk(no, bas, mil, bas_mil, ek, yuz=None, olcek=10):
    """bas: baş bölgelerinin adları; gövde başsız, baş ayrı"""
    f = f'c_cocuk_{no}'; kes(f, f, mil, ek, delik=900, cik=[a for a in ADLAR(f) if a in bas]); kes(f+'_bas', f, bas_mil, None, delik=900, cik=[a for a in ADLAR(f) if a not in bas], olcek=olcek, yuz=yuz)
def boyun_(C, P, omuz=None, sinif='kahve'):
    if omuz: C.dolu('omuz', sinif, E_(omuz, 100), 1.2)
    C.dolu('boyun', 'ten', E_(P, 60), 1.1)
def c1(C): C.dolu('kucak', 'bordo', egri(np.array([(494, 930), (520, 950), (556, 940), (582, 930), (584, 960), (580, 1000), (540, 1010), (500, 1010), (486, 990), (494, 930)], float), 90), 1.1); C.dolu('uyluk', 'ten', egri(np.array([(474, 1020), (500, 1036), (504, 1056), (490, 1080), (478, 1078), (474, 1050), (474, 1020)], float), 60), 1.1); boyun_(C, [(528, 856), (550, 858), (552, 878), (560, 892), (545, 906), (524, 894), (518, 886), (527, 876), (528, 856)], [(497, 922), (503, 904), (516, 890), (530, 884), (548, 884), (562, 888), (576, 896), (582, 914), (570, 940), (530, 950), (504, 940), (497, 922)], 'bordo')
cocuk(1, ['c1_sac', 'c1_yuz', 'c1_celenk'], (508, 1124), (538, 880), c1, ['c1'], 10)
def c2(C): ayaklar(C, (602, 1052, -1), (624, 1050, 1)); C.etek('alt', 'kahve', [(590, 960), (612, 966), (638, 956)], [(580, 1038), (612, 1045), (648, 1035)], 6, 4.6, 2); boyun_(C, [(610, 862), (634, 862), (635, 884), (644, 896), (622, 910), (600, 900), (608, 884), (610, 862)], [(588, 916), (594, 898), (606, 888), (636, 888), (650, 898), (654, 920), (644, 946), (612, 956), (590, 944), (588, 916)])
cocuk(2, ['c2_yuz', 'c2_sac', 'c2_celenk'], (612, 1046), (621, 886), c2, ['c2'], 10)
def c3(C): C.beden('lacivert', (632, 790, 694, 792), (663, 868, 23), (640, 1042, 36), 7, 3, boyun=(663, 782, 10, 26))
cocuk(3, ['c3_sac', 'c3_celenk'], (644, 1048), (664, 772), c3, None, 6)
def c4(C): C.beden('zeytin', (478, 818, 548, 820), (513, 890, 23), (512, 1034, 47), 8, 4, kollar=[((482, 826), (476, 868), (504, 884), (17, 15, 9), (.10, 15, 1)), ((545, 828), (552, 868), (522, 890), (17, 15, 9), (PI-.10, 15, -1))], boyun=(513, 806, 13, 36))
cocuk(4, ['c4_yuz', 'c4_sac', 'c4_celenk'], (512, 1040), (514, 780), c4, ['c4'], 10)
def c5(C): C.beden('lacivert', (574, 800, 636, 798), (606, 872, 21), (606, 1026, 45), 8, 5, kollar=[((632, 808), (640, 850), (668, 836), (16, 14, 9), (-.55, 15, 1))], boyun=(606, 786, 9, 26))
cocuk(5, ['c5_yuz', 'c5_sac', 'c5_celenk'], (606, 1032), (605, 768), c5, ['c5'], 10)
def c6(C): ayaklar(C, (700, 984, -1), (730, 984, 1)); C.etek('alt', 'kahve', [(688, 776), (716, 786), (752, 772)], [(668, 972), (714, 982), (764, 968)], 8, 4.6, 6); boyun_(C, [(690, 676), (712, 676), (713, 700), (718, 714), (702, 720), (688, 712), (691, 700), (690, 676)], [(684, 724), (690, 710), (704, 704), (722, 704), (736, 710), (744, 734), (738, 768), (700, 772), (688, 750), (684, 724)])
cocuk(6, ['c6_ortu', 'c6_yuz', 'c6_bosluk'], (716, 980), (701, 700), c6, ['c6'], 10)
def c7(C): C.beden('bordo', (482, 704, 552, 700), (514, 784, 21), (506, 1012, 46), 8, 7, kollar=[((546, 710), (556, 752), (584, 738), (16, 14, 9), (-.5, 15, 1))], boyun=(532, 692, 11, 36))
cocuk(7, ['c7_yuz', 'c7_sac', 'c7_celenk'], (506, 1018), (532, 676), c7, ['c7'], 10)
def c8(C): ayaklar(C, (584, 924, -1), (612, 924, 1)); C.etek('alt', 'zeytin', [(560, 742), (598, 750), (636, 740)], [(538, 912), (596, 922), (656, 908)], 8, 4.6, 8); C.dolu('sirt', 'zeytin', egri(np.array([(548, 690), (560, 660), (590, 656), (606, 667), (630, 658), (646, 672), (646, 700), (636, 742), (598, 752), (560, 744), (550, 714), (548, 690)], float), 100), 1.2); [C.kivrim([(x, 690), (x+1, 716), (x2, 742)], .95, 1, 5.5, 2.4) for x, x2 in ((570, 574), (588, 588), (612, 608), (630, 624))]; C.dolu('kemer', 'altin', egri(np.array([(559, 740), (598, 748), (637, 738), (637, 742.6), (598, 753), (559, 744.6), (559, 740)], float), 60), 1.0); C.dolu('boyun', 'ten', E_([(604, 632), (628, 632), (629, 650), (634, 660), (616, 668), (600, 662), (604, 650), (604, 632)], 60), 1.1)
cocuk(8, ['c8_sac', 'c8_celenk'], (598, 920), (616, 650), c8, None, 6)
def c9(C): C.beden('zeytin', (716, 656, 768, 656), (743, 722, 19), (743, 872, 40), 7, 9, kollar=[((720, 664), (712, 700), (734, 712), (15, 13, 8.5), (.1, 14, 1))], boyun=(738, 648, 9, 22))
cocuk(9, ['c9_yuz', 'c9_sac'], (743, 878), (739, 646), c9, ['c9'], 10)
def c10(C): C.beden('zeytin', (514, 604, 572, 604), (543, 680, 20), (546, 850, 44), 7, 10, boyun=(543, 598, 9, 20)); C.kol('kolu', 'zeytin', (520, 610), (498, 596), (486, 606), (16, 14, 9), None)
cocuk(10, ['kd_sac', 'kd_celenk'], (546, 856), (543, 594), c10, None, 6)
def arka(C):
    P = egri(np.array([(504, 600), (520, 552), (556, 480), (590, 474), (622, 462), (640, 424), (690, 420), (720, 404), (748, 404), (770, 440), (780, 520), (778, 640), (770, 740), (752, 820), (700, 862), (640, 880), (560, 880), (500, 860), (484, 780), (496, 680), (504, 600)], float), 200); C.sil(P); C.bolge('kutle', 'koyu', P, altin=.02, ton=[.52, .50, .55])
    for i, (x, y, l) in enumerate([(520, 640, 200), (548, 660, 190), (580, 700, 160), (612, 720, 150), (642, 700, 160), (668, 690, 170), (700, 700, 150), (728, 700, 130), (752, 640, 160), (536, 620, 90), (596, 640, 60), (660, 640, 60), (740, 600, 60)]): C.firca([(x, y), (x+3*np.sin(i), y+l*.5), (x-4*np.cos(i*2), y+l)], [.4, 1.3, .5], (.1, .1), n=80); [C.firca([(x, y+l*v), (x+4, y+l*v+1), (x+8, y+l*v+2.4)], .7, (.8, .1), n=12) for v in np.linspace(.2, .85, 7)]
kes('c_kalabalik_arka', 'c_kalabalik_arka', (640, 860), arka, delik=5000, cik=['kal_dip'], ada=2000, yuz=['k1', 'k2', 'k3', 'k4', 'k7', 'k8', 'k11'], yuz_pay=20, olcek=6)
def on(C): C.beden('lacivert', (664, 560, 722, 560), (693, 636, 20), (692, 800, 42), 7, 11, boyun=None); C.beden('kahve', (708, 580, 776, 580), (742, 660, 22), (744, 828, 46), 8, 12, boyun=None)
kes('c_kalabalik_on', 'c_kalabalik_on', (718, 834), on, delik=900, yuz=['k9', 'k10'], yuz_pay=26, olcek=6)
# ---------------------------------------------------------------- borazancılar, heykel, şeritler
kes('c_borazan_1', 'c_borazan_1', (418, 236), delik=600, yuz=['bz1'], yuz_pay=20, olcek=8); kes('c_borazan_2', 'c_borazan_2', (504, 196), delik=600, yuz=['bz2'], yuz_pay=22, olcek=8)
kes('c_heykel', 'c_heykel', (975, 906), lambda C: C.dolu('boyun', 'koyu', E_([(944, 636), (984, 636), (988, 672), (964, 680), (938, 670), (944, 636)], 50), 1.2), delik=900)
kes('c_serit_troya', 'c_serit_troya', (445, 18), kontur=.8); kes('c_serit_priamos', 'c_serit_priamos', (832, 946), kontur=.8)
def serit_k(C): P = [(716, 1180), (736, 1177), (764.6, 1171.6), (766, 1186), (757, 1194), (716, 1196)]; C.sil(P); C.bolge('ek', 'serit', P); C.firca([(712, 1183.2), (736, 1178.4), (764.6, 1172.8)], 1.7, (1, 1)); C.firca([(712, 1189.4), (736, 1185), (766, 1179.6)], 1.3, (1, 1))
SK = [(724, 1170), (757, 1168), (757.6, 1190.6), (747, 1192.6), (735.4, 1191.4), (723, 1188.4)]
kes('c_serit_kassandra', 'c_serit_kassandra', (738, 1181), serit_k, kontur=.8, alt=[SK])
# ---------------------------------------------------------------- Kassandra
def ks(C):
    P = E_([(706, 1150), (740, 1146), (806, 1146), (818, 1184), (823, 1224), (800, 1244), (740, 1262), (694, 1276), (698, 1236), (703, 1200), (706, 1150)], 140); C.sil(P); C.bolge('ks_etek', 'turkuaz', P); C.firca([(712, 1156), (707, 1194), (701, 1232), (697, 1262)], [1.6, 1.9, 1.7], (.9, .9))
    for a, m, b, w, yn in (((733, 1192), (722, 1212), (711, 1240), 1.5, 1), ((743, 1192), (733, 1214), (724, 1242), 1.2, 1), ((752, 1192), (744, 1212), (737, 1236), 1.6, 1), ((764, 1168), (760, 1194), (751, 1232), 1.5, 1), ((774, 1166), (772, 1194), (765, 1230), 1.1, 1), ((724, 1192), (714, 1214), (704, 1242), 1.2, 1)): C.kivrim([a, m, b], w, yn, 5.5, 2.4)
    C.sil(KC.BOYUN); C.bolge('boyun', 'ten', KC.BOYUN); C.firca([(744, 1037), (742.6, 1046), (740.8, 1051), (739.4, 1057)], 1.4, (1, 1)); C.firca([(778, 1040), (772, 1052), (766.6, 1058), (766.8, 1063.6)], 1.3, (1, 1))
SER = [[(757.6, 1166), (770, 1164), (782, 1170), (784, 1222), (757.6, 1222)], [(694, 1190.5), (726, 1189), (735, 1192.6), (757.6, 1192.6), (784, 1190), (784, 1222), (742, 1226), (694, 1238)], [(694, 1178), (724, 1174), (725.6, 1192), (694, 1196)]]      # şeridin ve gölge çizgisinin yeri: altta kumaş sürer
kes('c_kassandra', 'c_kassandra', (752, 1398), ks, olcek=6, delik=500, alt=SER)
EL = ['ks_sag_']
kes('c_kassandra_el', 'c_kassandra', (748, 1150), None, olcek=12, cik=haric('c_kassandra', EL), kontur=1.0, ada=60, yum=.9)
kes('c_kassandra_bas', 'c_kassandra_bas', (752.5, 1056), None, olcek=12, kontur=1.0, delik=900, yuz=['ks'])
# ---------------------------------------------------------------- saraylılar
PB = ['pr_yuz', 'pr_sakal', 'pr_sac', 'pr_kavuk', 'pr_tac']
def pr(C):
    P = egri(np.array([(834, 1094), (842, 1074), (858, 1060), (896, 1056), (914, 1060), (926, 1090), (916, 1140), (880, 1160), (848, 1160), (830, 1150), (838, 1122), (834, 1094)], float), 120); C.sil(P); C.bolge('gogus', 'lacivert', P); C.cevre(P, 1.3); Q = [(852, 1062), (862, 1060), (876, 1104), (890, 1062), (902, 1060), (900, 1090), (884, 1138), (872, 1142), (858, 1110)]; C.dolu('yaka', 'turkuaz', Q, 1.3); C.dolu('boyun', 'ten', [(858, 1034), (894, 1034), (890, 1064), (876, 1100), (862, 1064)], 1.1)
    for x in (846, 840, 908, 914): C.firca([(x, 1080), (x-1, 1110), (x+1, 1146)], [.4, 1.1, .5], (.2, .2), n=50)
kes('c_priamos', 'c_priamos', (880, 1392), pr, olcek=6, cik=[a for a in ADLAR('c_priamos') if any(a.startswith(t) for t in PB)], delik=600)
kes('c_priamos_bas', 'c_priamos', (880, 1064), None, olcek=10, cik=haric('c_priamos', PB), delik=700, kontur=1.1, ada=60, yum=1.1, yuz=['pr'])
def s1(C): C.beden('zeytin', (772, 1076, 856, 1076), (814, 1168, 29), (816, 1386, 56), 9, 13, kollar=[((778, 1086), (772, 1130), (800, 1142), (20, 17, 11), None)], boyun=None)
kes('c_sarayli_1', 'c_sarayli_1', (814, 1388), s1, delik=700, yuz=['s1'], olcek=6)
def s2(C): C.beden('turkuaz', (896, 1036, 962, 1036), (928, 1130, 25), (926, 1372, 52), 9, 14, kollar=[((902, 1046), (896, 1092), (922, 1112), (18, 15, 10), (.2, 16, 1))], boyun=(936, 1026, 10, 18))
kes('c_sarayli_2', 'c_sarayli_2', (924, 1378), s2, delik=700, yuz=['s2'], olcek=6)
def s3(C): P = egri(np.array([(924, 1050), (932, 1026), (952, 1030), (964, 1070), (964, 1160), (958, 1206), (944, 1190), (930, 1130), (924, 1050)], float), 80); C.dolu('omuz', 'lacivert', P, 1.3); C.firca([(938, 1050), (944, 1110), (950, 1170)], [.4, 1.2, .4], (.2, .2)); C.firca([(930, 1060), (936, 1120), (942, 1164)], [.4, .9, .4], (.2, .2)); C.dolu('bacak', 'bordo', [(956, 1226), (978, 1232), (980, 1326), (966, 1334), (956, 1300)], 1.2); C.dolu('ayak', 'koyu', egri(np.array([(956, 1336), (962, 1326), (980, 1326), (986, 1340), (980, 1352), (964, 1352), (956, 1336)], float), 50), 1.2)
kes('c_sarayli_3', 'c_sarayli_3', (996, 1376), s3, delik=700, yuz=['s3'], olcek=6)
kes('c_sarayli_4', 'c_sarayli_4', (1040, 1350), None, delik=700, yuz=['s4'], olcek=6)
# ---------------------------------------------------------------- soldaki adamlar
kes('c_adam_1', 'c_adam_1', (28, 1316), None, delik=700, yuz=['a1'], olcek=6)
def a2(C): C.dolu('bacakek', 'zeytin', [(62, 1156), (84, 1150), (120, 1200), (108, 1238), (92, 1240), (66, 1226)], 1.3)
kes('c_adam_2', 'c_adam_2', (122, 1306), a2, delik=700, yuz=['a2'], olcek=6)
def a3(C): P = egri(np.array([(134, 1046), (150, 1032), (172, 1040), (184, 1080), (200, 1120), (208, 1180), (194, 1196), (160, 1196), (140, 1170), (132, 1110), (134, 1046)], float), 90); C.dolu('govde', 'bordo', P, 1.3); C.dolu('bacakek', 'zeytin', [(146, 1180), (178, 1190), (184, 1230), (172, 1262), (162, 1300), (148, 1300), (150, 1250)], 1.3); [C.firca([(x, 1070), (x+3, 1110), (x+1, 1160)], [.4, 1.1, .4], (.2, .2)) for x in (144, 152)]
kes('c_adam_3', 'c_adam_3', (184, 1296), a3, delik=700)
# ---------------------------------------------------------------- gevşek çelenkler (kendi dünyası: mil 0,0)
def _yapraklar(C, P, aralik=5.2, boy=11.5, en=5.2, tohum=1):
    r = np.random.default_rng(tohum); e = egri(np.array(P, float), 260); l = np.r_[0, np.cumsum(np.hypot(*np.diff(e, axis=0).T))]; C.firca(e[::8], 1.6, (.8, .8), n=200); z = 2.; i = 0
    while z < l[-1]-2:
        j = int(np.searchsorted(l, z)); d = e[min(j+3, 259)]-e[max(0, j-3)]; a = np.arctan2(d[1], d[0])
        for y in (-1, 1):
            b = a+y*r.uniform(.45, .95); L = boy*r.uniform(.8, 1.15); w = en*r.uniform(.85, 1.15); t = np.linspace(0, 1, 11); k = w/2*np.sin(np.pi*t**.75)**.9; u = np.r_[t, t[::-1]]*L; v = np.r_[k, -k[::-1]]; c, s = np.cos(b), np.sin(b); Q = np.stack([e[j][0]+u*c-v*s, e[j][1]+u*s+v*c], 1); C.dolu(f'y{i}{y}', 'yesil', Q, .95, alt='yaprak'); C.firca([e[j]+np.array((c, s))*L*.12, e[j]+np.array((c, s))*L*.80], .5, (.8, .2), n=10)
        if i % 4 == 2: q = e[j]+np.array((-np.sin(a), np.cos(a)))*r.uniform(-1.5, 1.5); C.dolu(f'm{i}', 'altin', KA.daire(q[0], q[1], 1.9), .9)
        z += aralik*r.uniform(.85, 1.15); i += 1
kes('c_celenk_on', None, (0, 0), lambda C: _yapraklar(C, [(-31, -6), (-29, 8), (-18, 24), (0, 31), (18, 24), (29, 8), (31, -6)], tohum=3), kutu=(-58, -34, 58, 58), olcek=8, delik=40)
kes('c_celenk_halka', None, (0, 0), lambda C: _yapraklar(C, [(32*np.cos(t), 27*np.sin(t)) for t in np.linspace(-np.pi/2, 1.5*np.pi, 17)], tohum=4), kutu=(-58, -52, 58, 52), olcek=8, delik=40)
kes('c_celenk_dal', None, (0, 0), lambda C: _yapraklar(C, [(-92, 0), (-60, 24), (0, 36), (60, 24), (92, 0)], tohum=5), kutu=(-118, -24, 118, 64), olcek=6, delik=40)
