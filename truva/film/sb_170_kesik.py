"""170r kesikleri: s_at_uzak, s_duman_1..4 (baskıdaki duman kıvrımları), s_alev_1..5 (baskıdaki alevler), s_alev_6..9 (aynı dille çizilmiş büyük alevler).
  python sb_170_kesik.py [at duman alev buyuk]"""
import sys, numpy as np, cv2
from sb_tuval import Tuval, f32
from sb_parca import parca_yap, mor, KLASOR
from motor import egri, VERI
from sb_170_bolge import B
S = f'{VERI}/sb/'
def bolum(ad): return next(b for b in B if b['ad'] == ad)
def at():
    T = Tuval('170r'); r = T.r; dis = [(797, 812), (806, 823), (811, 832), (815, 823), (821, 819), (828, 827), (831, 822), (836, 814), (840, 827), (838, 842), (844, 843), (850, 838), (860, 840), (869, 845), (875, 855), (877, 870), (877, 884), (870, 892), (869, 904), (873, 916), (873, 931), (866, 939), (859, 946), (857, 958), (853, 970), (852, 986), (848, 1008), (847, 1022), (850, 1045), (855, 1062), (836, 1064), (836, 1040), (834, 1018), (832, 992), (829, 986), (828, 1010), (829, 1032), (832, 1066), (816, 1068), (817, 1040), (814, 1016), (808, 996), (804, 978), (799, 968), (790, 963), (768, 966), (740, 956), (735, 940), (732, 925), (734, 910), (740, 897), (748, 888), (758, 884), (771, 883), (783, 888), (791, 893), (793, 880), (792, 862), (792, 846), (794, 832)]
    m = T.maske(dis); m = np.clip(cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5), np.uint8)), (0, 0), 1.5), 0, 1); T.L = T.L*m+255*(1-m)
    # fıçı gövde: baskının çizikli yeri silinir, tarama yuvarlaklığa uyarak yeniden çekilir
    T.sil([(733, 916), (741, 899), (754, 889), (772, 885), (786, 890), (797, 899), (812, 903), (812, 960), (800, 968), (738, 966), (731, 930)], .6); srt = egri([(733, 924), (735, 909), (743, 897), (757, 888), (772, 886), (785, 891), (796, 901)], 60); T.cizgi(srt, [2.6, 3., 2.2], (.8, .4), pur=.16)
    T.cizgi([(733, 924), (734, 938), (740, 954)], 2.8, (.8, .8), pur=.16); T.cizgi([(740, 954), (752, 961), (766, 962), (782, 959), (796, 964), (806, 972)], 2.6, (.7, .6), pur=.16)
    orta, dip = lambda x: 892+.0085*(x-772)**2, lambda x: 957-.006*(x-770)**2
    for i, x in enumerate(np.linspace(739, 806, 27)):      # kaburga taraması: ince, ortada açık bırakır, dipte sıklaşır
        q = (x-771)/33; ay, by = orta(x), dip(x); f = lambda v: (x+7.5*q*np.sin(np.pi*min(1, v*.9))+1.2*np.sin(i*2.1), ay+(by-ay)*v)
        if r.random() < .62: a, c = r.uniform(.03, .10), r.uniform(.20, .36); T.cizgi([f(a), f((a+c)/2), f(c)], r.uniform(.42, .66), (.5, .1))
        a, c = r.uniform(.46, .76), r.uniform(.90, .99); T.cizgi([f(a), f((a+c)/2), f(c)], r.uniform(.48, .80), (.1, .5))
    T.cizgi([(757, 896), (752, 912), (753, 930), (760, 944)], .8, (.2, .2)); T.cizgi([(800, 902), (803, 918), (801, 936)], .8, (.3, .2))
    ark = [[(738, 946), (741, 968), (746, 988), (742, 1004), (744, 1028), (741, 1042), (739, 1048), (756, 1049), (754, 1030), (756, 1006), (762, 986), (772, 960)], [(772, 958), (776, 984), (777, 1004), (778, 1026), (775, 1040), (790, 1042), (788, 1024), (789, 1002), (794, 982), (800, 966)]]; kuy = [(737, 905), (729, 913), (723, 932), (722, 956), (726, 980), (721, 1004), (729, 1000), (735, 978), (732, 954), (733, 934), (739, 920)]
    for i in (1, 0): P = ark[i]; T.sil(P, .2); n = 6 if i == 0 else 4; T.cizgi(P[:n+1], 2.3, (.6, .9), pur=.14); T.cizgi(P[-(len(P)-n-1):][::-1], 2.5, (.6, .9), pur=.14); T.cizgi([P[n], P[n+1]], 2.2, (.9, .9))
    T.tarama([(745, 960), (749, 986), (746, 1006), (747, 1030)], [(753, 960), (754, 984), (751, 1006), (751, 1030)], 3, (.5, .8), .3, (0, .1, .6, 1)); T.tarama([(779, 962), (782, 984), (782, 1004), (783, 1026)], [(788, 962), (788, 982), (786, 1004), (786, 1026)], 4, (.5, .9), .3, (0, .1, .7, 1))
    T.sil(kuy, .2); T.cizgi(kuy[:6], 2.3, (.6, .6)); T.cizgi(kuy[5:], 2.3, (.6, .6)); T.cizgi([(734, 912), (728, 932), (727, 956), (730, 978), (726, 996)], 1.3, (.4, .2))
    # yüzün solundaki lekeler: yele tarağı
    T.sil([(794, 838), (806, 840), (812, 852), (812, 876), (816, 892), (804, 896), (795, 880)], .5); T.cizgi([(794, 832), (793, 850), (793, 868), (795, 884), (802, 898)], 2.4, (.7, .6), pur=.16)
    for a, c in (((796, 842), (808, 852)), ((795, 850), (808, 862)), ((795, 859), (810, 872)), ((796, 868), (812, 881)), ((797, 877), (814, 890)), ((800, 886), (816, 898))): T.cizgi([a, ((a[0]+c[0])/2+1.5, (a[1]+c[1])/2-2), c], 1.5, (.7, .2))
    for P in ([(806, 846), (812, 842), (819, 846), (821, 852)], [(809, 853), (814, 850), (819, 854), (814, 857), (809, 853)]): T.cizgi(P, 1.5, (.6, .6))
    T.cizgi([(814, 853.6), (814.6, 854)], 2.6, (1, 1), duz=True); T.cizgi([(822, 850), (822, 866), (819, 880), (815, 886)], 1.6, (.4, .5))
    Bz = [dict(ad='kuyruk', sinif='beyaz', cokgen=kuy, figur='s_at_uzak', ton=[.88, .87, .88]), dict(ad='bacak2', sinif='beyaz', cokgen=ark[1], figur='s_at_uzak', ton=[.72, .70, .72]), dict(ad='bacak1', sinif='beyaz', cokgen=ark[0], figur='s_at_uzak'), dict(ad='at', sinif='beyaz', cokgen=dis, figur='s_at_uzak')]
    k = [704, 796, 896, 1086]; parca_yap('s_at_uzak', np.clip(T.L[k[1]*4:k[3]*4, k[0]*4:k[2]*4], 0, 255).astype(np.uint8), Bz, k[0], k[1], (806, 1060), dis=3.2, tohum=5); mor('s_at_uzak', 'p_at.jpg', 1300)
def kes(n, ad, mil, dip=0, kor=None, taban=None):
    q = bolum(ad); P = np.array(q['cokgen']); x0, y0 = (np.floor(P.min(0))-14).astype(int); x1, y1 = (np.ceil(P.max(0))+14).astype(int); x0, y0 = max(0, x0), max(0, y0); T = Tuval('170r')
    if n == 's_duman_1': T.sil([(255, 319), (275, 319), (276, 337), (255, 338)], .5); T.cizgi([(257, 322), (264, 330), (274, 335)], 1.6, (.3, .3)); T.cizgi([(262, 319), (269, 325), (277, 328)], 1.3, (.3, .3))
    if n == 's_duman_3': import sb_alev; sb_alev.duman_duzelt(T)
    y1 = min(y1, T.h//4); x1 = min(x1, 1159); L = np.clip(T.L[y0*4:y1*4, x0*4:x1*4], 0, 255).astype(np.uint8)
    def er(o, al, s): Y = np.arange(al.shape[0], dtype=f32)[:, None]/4+y0; return o, al*np.clip(((taban or P[:, 1].max())+1.5-Y)/max(dip, .01), 0, 1) if dip else al
    parca_yap(n, L, [q], x0, y0, mil, dis=3., kor=kor, ek=er)
def duman():
    kes('s_duman_1', 'duman_sol', (326, 372), 10, [[300, 392, 60, .75]], 384); kes('s_duman_2', 'duman_orta', (534, 498), 12, [[534, 508, 46, .8]], 503); kes('s_duman_3', 'duman_sag', (738, 484), 12, [[738, 498, 60, .8]], 488); kes('s_duman_4', 'duman_kucuk', (186, 308), 8, None, 314)
def alev():
    """hepsi 170r'nin alevleriyle aynı dilde; diplerinden söner, bir çatının arkasına konur"""
    import sb_alev
    KUM = {1: ((250, 230), [(52, 212, 44, 118, -18, -1), (200, 212, 46, 128, 26, 1), (90, 214, 52, 168, -10, 1), (164, 214, 50, 186, 18, -1), (126, 216, 60, 200, 4, 1), (66, 216, 38, 74, -16, 1), (190, 216, 38, 72, 14, -1), (146, 217, 34, 92, 12, 1)]), 2: ((160, 260), [(56, 242, 42, 150, -16, 1), (106, 242, 42, 172, 20, -1), (80, 244, 54, 232, 6, 1), (50, 246, 30, 82, -12, -1), (110, 246, 30, 92, 14, 1)]),
           3: ((160, 130), [(42, 114, 34, 66, -14, 1), (120, 114, 36, 78, 18, -1), (80, 115, 44, 106, 6, 1), (60, 116, 26, 46, -8, -1), (102, 116, 26, 52, 10, 1)]), 4: ((230, 190), [(46, 174, 40, 104, 44, 1), (82, 176, 48, 150, 74, 1), (122, 176, 42, 116, 62, -1), (64, 178, 32, 68, 32, 1), (106, 178, 34, 80, 42, 1)]),
           5: ((110, 170), [(68, 156, 30, 78, 14, 1, 0), (44, 156, 40, 138, 12, 1, 0), (28, 157, 24, 48, -6, -1, 0)]), 6: ((90, 120), [(46, 108, 36, 92, -6, -1, 0), (62, 109, 22, 44, 8, 1, 0)])}
    for n, ((w, h), D) in KUM.items():
        T = Tuval(boy=(w, h)); T.r = np.random.default_rng(100+n); Bz = []
        for d in D: sb_alev.ciz(T, d); Bz += [dict(ad=f'd{len(Bz)}_{k}', sinif='ates', cokgen=P, figur='alev', kati=True) for k, P in enumerate(sb_alev.cokgenler(d))]
        tb = max(d[1] for d in D); orta = float(np.mean([d[0] for d in D]))
        def er(o, al, s): Y = np.arange(al.shape[0], dtype=f32)[:, None]/4; return o, al*np.clip((tb-1.5-Y)/11, 0, 1)
        parca_yap(f's_alev_{n}', np.clip(T.L, 0, 255).astype(np.uint8), Bz, 0, 0, (orta, tb-3), dis=2.8, tohum=n, ek=er)
def tabaka_(adlar, o, w=430, sut=4):
    I = []
    for a in adlar: i = cv2.imread(f'{KLASOR}/{a}.png', -1).astype(f32); f = w/max(i.shape[:2]); al = i[..., 3:]/255; q = cv2.resize(i[..., :3]*al, None, fx=f, fy=f, interpolation=cv2.INTER_AREA); al = cv2.resize(al, None, fx=f, fy=f, interpolation=cv2.INTER_AREA)[..., None]; z = np.zeros((w, w, 3), f32)+np.array((120, 40, 200), f32); z[:q.shape[0], :q.shape[1]] = q+z[:q.shape[0], :q.shape[1]]*(1-al); z = np.ascontiguousarray(np.clip(z, 0, 255).astype(np.uint8)); cv2.putText(z, a, (6, w-8), 0, .6, (255, 255, 255), 1, cv2.LINE_AA); I.append(z)
    while len(I) % sut: I.append(np.zeros((w, w, 3), np.uint8))
    cv2.imwrite(S+o, np.vstack([np.hstack(I[k:k+sut]) for k in range(0, len(I), sut)]), [1, 90]); print(o)
if __name__ == '__main__':
    for f in sys.argv[1:] or ['at', 'duman', 'alev']: globals()[f]() if f != 'bak' else tabaka_([f's_duman_{i}' for i in range(1, 5)]+[f's_alev_{i}' for i in range(1, 7)], 'p_da.jpg')
    tabaka_([f's_duman_{i}' for i in range(1, 5)]+[f's_alev_{i}' for i in range(1, 7)], 'p_da.jpg') if len(sys.argv) < 2 else None
