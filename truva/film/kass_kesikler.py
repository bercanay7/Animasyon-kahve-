"""164v kesiklerinin tarifi: hangi figür, dönme noktası, örtülen yerin tamamlanması. Koordinat: 164v dünya birimi."""
import json, numpy as np, cv2
import kass_cizim as KC, kass_boya as K
from motor import egri
KESIK = {}
def kes(ad, fig, mil, ek=None, **k): KESIK[ad] = dict(fig=[fig] if isinstance(fig, str) else fig, mil=mil, ek=ek, **k)
B0 = K.bolgeler(); ADLAR = lambda f: [b['ad'] for b in B0 if b.get('figur') == f]
haric = lambda f, tut: [a for a in ADLAR(f) if not any(a.startswith(t) for t in tut)]
# ---------------------------------------------------------------- at ve araba
kes('c_at', 'c_at', (330, 1262))
def araba(C):
    P = [(55, 1338), (95, 1325), (150, 1303), (215, 1301.5), (345, 1165), (487, 1163), (487, 1178), (340, 1321), (275, 1331)]; C.dolu('plat', 'kahve', P, 1.5); r = C.r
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
    return f
for q in T: kes(q, q, T[q][:2], yan_dolu(q)); kes(q+'_yan', q, T[q][:2], yan_dolu(q), cik=ADLAR(q))
# ---------------------------------------------------------------- çocuklar ve genç kızlar
def ayaklar(C, *P):
    for i, (x, y, yn) in enumerate(P): C.ayak(f'ayak{i}', x, y, 15., yn)
PI = np.pi
def c1(C): C.dolu('kucak', 'bordo', egri(np.array([(494, 930), (520, 950), (556, 940), (582, 930), (584, 960), (580, 1000), (540, 1010), (500, 1010), (486, 990), (494, 930)], float), 90), 1.1); C.dolu('uyluk', 'ten', egri(np.array([(474, 1020), (500, 1036), (504, 1056), (490, 1080), (478, 1078), (474, 1050), (474, 1020)], float), 60), 1.1)
kes('c_cocuk_1', 'c_cocuk_1', (508, 1124), c1, delik=900)
def c2(C): ayaklar(C, (602, 1052, -1), (624, 1050, 1)); C.etek('alt', 'kahve', [(590, 960), (612, 966), (638, 956)], [(580, 1038), (612, 1045), (648, 1035)], 6, 4.6, 2)
kes('c_cocuk_2', 'c_cocuk_2', (612, 1046), c2, delik=900, cik=['c2_bacak'])
def c3(C): C.beden('lacivert', (632, 790, 694, 792), (663, 868, 23), (640, 1042, 36), 7, 3, boyun=None)
kes('c_cocuk_3', 'c_cocuk_3', (644, 1048), c3, delik=900)
def c4(C): C.beden('zeytin', (478, 818, 548, 820), (513, 890, 23), (512, 1034, 47), 8, 4, kollar=[((482, 826), (476, 868), (504, 884), (17, 15, 9), (.10, 15, 1)), ((545, 828), (552, 868), (522, 890), (17, 15, 9), (PI-.10, 15, -1))], boyun=(513, 806, 13, 30))
kes('c_cocuk_4', 'c_cocuk_4', (512, 1040), c4, delik=900)
def c5(C): C.beden('lacivert', (574, 800, 636, 798), (606, 872, 21), (606, 1026, 45), 8, 5, kollar=[((632, 808), (640, 850), (668, 836), (16, 14, 9), (-.55, 15, 1))], boyun=(606, 786, 9, 20))
kes('c_cocuk_5', 'c_cocuk_5', (606, 1032), c5, delik=900)
def c6(C): ayaklar(C, (700, 984, -1), (730, 984, 1)); C.etek('alt', 'kahve', [(688, 776), (716, 786), (752, 772)], [(668, 972), (714, 982), (764, 968)], 8, 4.6, 6)
kes('c_cocuk_6', 'c_cocuk_6', (716, 980), c6, delik=900)
def c7(C): C.beden('bordo', (482, 704, 552, 700), (514, 784, 21), (506, 1012, 46), 8, 7, kollar=[((546, 710), (556, 752), (584, 738), (16, 14, 9), (-.5, 15, 1))], boyun=(530, 690, 13, 34))
kes('c_cocuk_7', 'c_cocuk_7', (506, 1018), c7, delik=900)
def c8(C): ayaklar(C, (584, 924, -1), (612, 924, 1)); C.etek('alt', 'zeytin', [(560, 742), (598, 750), (636, 740)], [(538, 912), (596, 922), (656, 908)], 8, 4.6, 8); C.dolu('sirt', 'zeytin', egri(np.array([(548, 690), (560, 660), (590, 656), (606, 667), (630, 658), (646, 672), (646, 700), (636, 742), (598, 752), (560, 744), (550, 714), (548, 690)], float), 100), 1.2); [C.kivrim([(x, 690), (x+1, 716), (x2, 742)], .95, 1, 5.5, 2.4) for x, x2 in ((570, 574), (588, 588), (612, 608), (630, 624))]; C.dolu('kemer', 'altin', egri(np.array([(559, 740), (598, 748), (637, 738), (637, 742.6), (598, 753), (559, 744.6), (559, 740)], float), 60), 1.0)
kes('c_cocuk_8', 'c_cocuk_8', (598, 920), c8, delik=900)
def c9(C): C.beden('zeytin', (716, 656, 768, 656), (743, 722, 19), (743, 872, 40), 7, 9, kollar=[((720, 664), (712, 700), (734, 712), (15, 13, 8.5), (.1, 14, 1))], boyun=(738, 648, 9, 14))
kes('c_cocuk_9', 'c_cocuk_9', (743, 878), c9, delik=900)
def c10(C): C.beden('zeytin', (514, 604, 572, 604), (543, 680, 20), (546, 850, 44), 7, 10, boyun=(543, 598, 9, 12)); C.kol('kolu', 'zeytin', (520, 610), (498, 596), (486, 606), (16, 14, 9), None)
kes('c_cocuk_10', 'c_cocuk_10', (546, 856), c10, delik=900)
def arka(C):
    P = egri(np.array([(504, 600), (520, 552), (556, 480), (590, 474), (622, 462), (640, 424), (690, 420), (720, 404), (748, 404), (770, 440), (780, 520), (778, 640), (770, 740), (752, 820), (700, 862), (640, 880), (560, 880), (500, 860), (484, 780), (496, 680), (504, 600)], float), 200); C.sil(P); C.bolge('kutle', 'koyu', P)
    for i, (x, y, l) in enumerate([(520, 640, 200), (548, 660, 190), (580, 700, 160), (612, 720, 150), (642, 700, 160), (668, 690, 170), (700, 700, 150), (728, 700, 130), (752, 640, 160), (536, 620, 90), (596, 640, 60), (660, 640, 60), (740, 600, 60)]): C.firca([(x, y), (x+3*np.sin(i), y+l*.5), (x-4*np.cos(i*2), y+l)], [.4, 1.3, .5], (.1, .1), n=80); [C.firca([(x, y+l*v), (x+4, y+l*v+1), (x+8, y+l*v+2.4)], .7, (.8, .1), n=12) for v in np.linspace(.2, .85, 7)]
kes('c_kalabalik_arka', 'c_kalabalik_arka', (640, 860), arka, delik=5000)
def on(C): C.beden('lacivert', (664, 560, 722, 560), (693, 636, 20), (692, 800, 42), 7, 11, boyun=None); C.beden('kahve', (708, 580, 776, 580), (742, 660, 22), (744, 828, 46), 8, 12, boyun=None)
kes('c_kalabalik_on', 'c_kalabalik_on', (718, 834), on, delik=900)
# ---------------------------------------------------------------- borazancılar, heykel, şeritler
kes('c_borazan_1', 'c_borazan_1', (418, 236), delik=600); kes('c_borazan_2', 'c_borazan_2', (504, 196), delik=600)
kes('c_heykel', 'c_heykel', (975, 906), delik=300)
kes('c_serit_troya', 'c_serit_troya', (445, 18), kontur=.8); kes('c_serit_priamos', 'c_serit_priamos', (832, 946), kontur=.8)
def serit_k(C): P = [(716, 1180), (736, 1177), (764.6, 1171.6), (766, 1186), (757, 1194), (716, 1196)]; C.sil(P); C.bolge('ek', 'serit', P); C.firca([(712, 1183.2), (736, 1178.4), (764.6, 1172.8)], 1.7, (1, 1)); C.firca([(712, 1189.4), (736, 1185), (766, 1179.6)], 1.3, (1, 1))
SK = [(724, 1170), (757, 1168), (757.6, 1190.6), (747, 1192.6), (735.4, 1191.4), (723, 1188.4)]
kes('c_serit_kassandra', 'c_serit_kassandra', (738, 1181), serit_k, kontur=.8, alt=[SK])
# ---------------------------------------------------------------- Kassandra
def ks(C):
    P = egri(np.array([(712, 1150), (740, 1146), (806, 1146), (818, 1184), (823, 1224), (800, 1240), (740, 1262), (700, 1270), (703, 1236), (708, 1200), (712, 1150)], float), 140); C.sil(P); C.bolge('kat', 'turkuaz', P); C.firca([(713, 1158), (709, 1196), (704, 1234), (701, 1264)], [1.5, 1.7, 1.6], (.9, .9))
    for a, b, w in (((734, 1160), (716, 1240), 1.2), ((744, 1162), (729, 1240), 1.3), ((752, 1164), (739, 1238), .9), ((760, 1166), (750, 1236), 1.4), ((726, 1166), (709, 1240), .8)): a, b = np.array(a, float), np.array(b, float); C.firca([a, (a+b)/2+(1.6, 0), b], [w*.5, w, w*.8], (.3, .7), n=80)
    C.sil(KC.BOYUN); C.bolge('boyun', 'ten', KC.BOYUN); C.firca([(744, 1037), (742.6, 1046), (740.8, 1051), (739.4, 1057)], 1.4, (1, 1)); C.firca([(778, 1040), (772, 1052), (766.6, 1058), (766.8, 1063.6)], 1.3, (1, 1))
kes('c_kassandra', 'c_kassandra', (752, 1398), ks, olcek=6, delik=500)
EL = ['ks_sag_']
kes('c_kassandra_el', 'c_kassandra', (748, 1150), None, olcek=12, cik=haric('c_kassandra', EL), kontur=1.0, ada=60, yum=.9)
kes('c_kassandra_bas', 'c_kassandra_bas', (752.5, 1056), None, olcek=12, kontur=1.0, delik=900)
# ---------------------------------------------------------------- saraylılar
PB = ['pr_yuz', 'pr_sakal', 'pr_sac', 'pr_kavuk', 'pr_tac']
def pr(C):
    P = egri(np.array([(834, 1094), (842, 1074), (858, 1060), (896, 1056), (914, 1060), (926, 1090), (916, 1140), (880, 1160), (848, 1160), (830, 1150), (838, 1122), (834, 1094)], float), 120); C.sil(P); C.bolge('gogus', 'lacivert', P); C.cevre(P, 1.3); Q = [(852, 1062), (862, 1060), (876, 1104), (890, 1062), (902, 1060), (900, 1090), (884, 1138), (872, 1142), (858, 1110)]; C.dolu('yaka', 'turkuaz', Q, 1.3); C.dolu('boyun', 'ten', [(858, 1040), (894, 1040), (890, 1064), (876, 1100), (862, 1064)], 1.1)
    for x in (846, 840, 908, 914): C.firca([(x, 1080), (x-1, 1110), (x+1, 1146)], [.4, 1.1, .5], (.2, .2), n=50)
kes('c_priamos', 'c_priamos', (880, 1392), pr, delik=600)
kes('c_priamos_govde', 'c_priamos', (880, 1392), pr, cik=[a for a in ADLAR('c_priamos') if any(a.startswith(t) for t in PB)], delik=600)
kes('c_priamos_bas', 'c_priamos', (880, 1064), None, olcek=8, cik=haric('c_priamos', PB), delik=700, kontur=1.1, ada=60, yum=1.1)
def s1(C): C.beden('zeytin', (772, 1076, 856, 1076), (814, 1168, 29), (816, 1386, 56), 9, 13, kollar=[((778, 1086), (772, 1130), (800, 1142), (20, 17, 11), None)], boyun=None)
kes('c_sarayli_1', 'c_sarayli_1', (814, 1388), s1, delik=700)
def s2(C): C.beden('turkuaz', (896, 1036, 962, 1036), (928, 1130, 25), (926, 1372, 52), 9, 14, kollar=[((902, 1046), (896, 1092), (922, 1112), (18, 15, 10), (.2, 16, 1))], boyun=(936, 1026, 10, 18))
kes('c_sarayli_2', 'c_sarayli_2', (924, 1378), s2, delik=700)
def s3(C): P = egri(np.array([(924, 1050), (932, 1026), (952, 1030), (964, 1070), (964, 1160), (958, 1206), (944, 1190), (930, 1130), (924, 1050)], float), 80); C.dolu('omuz', 'lacivert', P, 1.3); C.firca([(938, 1050), (944, 1110), (950, 1170)], [.4, 1.2, .4], (.2, .2)); C.firca([(930, 1060), (936, 1120), (942, 1164)], [.4, .9, .4], (.2, .2)); C.dolu('bacak', 'bordo', [(956, 1226), (978, 1232), (980, 1326), (966, 1334), (956, 1300)], 1.2); C.dolu('ayak', 'koyu', egri(np.array([(956, 1336), (962, 1326), (980, 1326), (986, 1340), (980, 1352), (964, 1352), (956, 1336)], float), 50), 1.2)
kes('c_sarayli_3', 'c_sarayli_3', (996, 1376), s3, delik=700)
kes('c_sarayli_4', 'c_sarayli_4', (1040, 1350), None, delik=700)
# ---------------------------------------------------------------- soldaki adamlar
kes('c_adam_1', 'c_adam_1', (28, 1316), None, delik=700)
def a2(C): C.dolu('bacakek', 'zeytin', [(62, 1156), (84, 1150), (120, 1200), (108, 1238), (92, 1240), (66, 1226)], 1.3)
kes('c_adam_2', 'c_adam_2', (122, 1306), a2, delik=700)
def a3(C): P = egri(np.array([(134, 1046), (150, 1032), (172, 1040), (184, 1080), (200, 1120), (208, 1180), (194, 1196), (160, 1196), (140, 1170), (132, 1110), (134, 1046)], float), 90); C.dolu('govde', 'bordo', P, 1.3); C.dolu('bacakek', 'zeytin', [(146, 1180), (178, 1190), (184, 1230), (172, 1262), (162, 1300), (148, 1300), (150, 1250)], 1.3); [C.firca([(x, 1070), (x+3, 1110), (x+1, 1160)], [.4, 1.1, .4], (.2, .2)) for x in (144, 152)]
kes('c_adam_3', 'c_adam_3', (184, 1296), a3, delik=700)
