"""K'nin kara gemisi: sb_gemi'deki 178r gemisinin aynı elden çıkmış eşi, iki kat ince (8x); yelkensiz ve serensiz (onları s_K_gemi canlı çizer), kamarasız (kıçta başkomutan durur), su şeridi yok.
python s_K_gemi_yap.py -> ../parca/sK_gemi.png/.json (birim: s_gemi'nin birimi; gemi sağa bakar, su çizgisi y=345, mil 176,345) ve sK_tayfa_*.png (166r gemisindeki adamların başları)"""
import sys, time, json, numpy as np, cv2
from sb_tuval import Tuval, f32
from sb_parca import parca_yap
from motor import egri, KLASOR
KT = 2                                                 # tuval birimi = baskı birimi / KT
lp = lambda a, b, u: np.asarray(a, f32)*(1-u)+np.asarray(b, f32)*u
UST = egri([(26, 262), (66, 277), (130, 289), (200, 290), (262, 278), (308, 250)], 120); ALT = egri([(26, 262), (31, 300), (50, 338), (92, 366), (150, 376), (216, 371), (264, 348), (294, 306), (308, 250)], 160)
def gemi():
    t0 = time.time(); T = Tuval(boy=(372*KT, 420*KT)); T.r = np.random.default_rng(21); B = []; r = T.r; q2 = lambda P: np.asarray(P, f32)*KT
    def b(n, s, P, **k): B.append(dict(ad=n, sinif=s, cokgen=[[float(x)*KT, float(y)*KT] for x, y in P], figur='sK_gemi', **k))
    C = lambda P, k, uc=(.25, .25), pur=.10, duz=False: Tuval.cizgi(T, q2(P), np.asarray(k)*KT if np.ndim(k) else k*KT, uc, pur, duz); sil = lambda P, y: Tuval.sil(T, q2(P), y)
    def ip(n, P, w=1.5, **k): Q = egri(P, 24) if len(P) > 2 else np.asarray(P, f32); d = np.gradient(Q, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); q = np.stack([-d[:, 1], d[:, 0]], 1)*w/2; b(n, 'altin', np.vstack([Q+q, (Q-q)[::-1]]), kati=True, **k)
    a_ = ALT[np.linspace(0, len(ALT)-1, 120).astype(int)]
    def merdiven(p0, p1, q0, q1, n, ad_):
        for i in range(n): u = (i+.7)/n; ip(f'{ad_}b{i}', [lp(p0, p1, u), lp(q0, q1, u)+(0, float(r.uniform(-.5, .5)))], 1.05, ton=[.74, .76, .78])
        ip(f'{ad_}a', [p0, lp(p0, p1, .5)+(1.2, 0), p1], 1.7); ip(f'{ad_}c', [q0, lp(q0, q1, .5)-(1.2, 0), q1], 1.7)
    merdiven((142, 88), (100, 286), (146, 88), (124, 289), 17, 'm1'); merdiven((160, 88), (204, 291), (156, 88), (180, 291), 17, 'm2'); merdiven((226, 124), (208, 290), (229, 124), (222, 289), 13, 'm3'); merdiven((240, 124), (266, 278), (237, 124), (252, 281), 13, 'm4'); ip('ist1', [(150, 58), (196, 84), (232, 106)], 1.4); ip('ist2', [(238, 100), (290, 170), (346, 206)], 1.4); ip('ist3', [(148, 64), (84, 140), (24, 226)], 1.4)
    def direk(x, y0, y1, w0, w1, n): P = [(x-w0/2, y0), (x+w0/2, y0), (x+w1/2, y1), (x-w1/2, y1)]; b(n, 'altin', P, ton=[.80, .82, .86]); sil(P, .1); C([P[3], P[0]], 1.9, (1, .8)); C([P[2], P[1]], 2.5, (1, .8)); [C([(x-w1*.2, y), (x+w1*.45, y+1.4)], 1.1, (.4, .3)) for y in np.arange(y0+6, y1, 7.)]
    direk(151, 12, 292, 4., 8.4, 'direk1'); direk(233, 68, 286, 3.6, 7., 'direk2')
    def canak(x, y, w, h, n):
        for a in (-.62, -.36, -.12, .14, .40, .64): p0 = (x+a*w*.55, y+1); p1 = (x+a*w*1.15, y-h*(.95+.25*np.cos(a*7))); ip(f'{n}m{a}', [p0, p1], 1.9)
        P = [(x-w/2, y), (x+w/2, y), (x+w*.33, y+h), (x-w*.33, y+h)]; sil(P, .1); b(n, 'altin', P); C([P[0], (x, y+2.6), P[1]], 2.4, (1, 1)); C([P[0], P[3]], 2., (1, 1)); C([P[1], P[2]], 2.4, (1, 1)); C([P[3], (x, y+h+2), P[2]], 2.2, (1, 1)); C([(x-w*.45, y+h*.42), (x, y+h*.52), (x+w*.45, y+h*.42)], 1.3, (.8, .8)); [C([(x+v*w*.48, y+2), (x+v*w*.34, y+h)], 1.2, (.8, .8)) for v in (-.55, -.2, .18, .52)]
    canak(151, 66, 38, 23, 'canak1'); canak(233, 106, 28, 18, 'canak2')
    b('tekne', 'cati', np.vstack([UST, ALT[::-1]])); sil(np.vstack([UST, ALT[::-1]]), .1); C(ALT, 3.2, (1, 1), .14, True); C(UST, 3., (1, 1), .14, True)
    for v, k_ in ((.10, 1.5), (.22, 2.6), (.30, 1.4), (.44, 2.6), (.54, 1.4), (.68, 2.4), (.80, 1.4), (.90, 1.3)): q = UST*(1-v)+a_*v; C(q[2:-2], k_, (.7, .7), .12, True)
    for i in range(11): v = float(r.choice([.16, .26, .37, .49, .61, .74, .85])); j = int(r.integers(8, 112)); p, q = UST[j]*(1-v+.05)+a_[j]*(v-.05), UST[j]*(1-v-.05)+a_[j]*(v+.05); C([p, q], 1., (.8, .8))
    ta = lambda u, a, n, k, kp, py: Tuval.tarama(T, q2(u), q2(a), n, (k[0]*KT, k[1]*KT), kp, py); ta([(30, 276), (44, 318), (80, 352), (140, 369)], [(38, 274), (54, 312), (92, 342), (146, 356)], 5, (1., 1.6), .4, (0, .15, .7, 1)); ta([(300, 270), (284, 308), (250, 346), (206, 364)], [(292, 272), (274, 306), (240, 338), (200, 352)], 5, (1., 1.6), .4, (0, .15, .7, 1))
    K = [(20, 262), (18, 224), (96, 240), (98, 284), (66, 278)]; sil(K, .1); b('kic', 'altin', K, ton=[.86, .88, .92]); C([K[0], K[1]], 2.6, (1, 1)); C([K[1], K[2]], 2.8, (1, 1)); C([K[2], K[3]], 2.4, (1, 1)); C([(20, 236), (96, 251)], 1.6, (1, 1)); [C([(x, 238+(x-20)*.197), (x+.6, 262+(x-20)*.27)], 1.7, (.9, .9)) for x in np.arange(27, 95, 8.4)]
    O = [(258, 282), (257, 240), (330, 214), (328, 236), (308, 252)]; sil(O, .1); b('bas', 'altin', O, ton=[.86, .88, .92]); C([O[0], O[1]], 2.4, (1, 1)); C([O[1], O[2]], 2.8, (1, 1)); C([O[2], O[3], O[4]], 2.6, (1, 1), duz=True); C([(258, 252), (329, 226)], 1.6, (1, 1)); [C([(x, 251-(x-258)*.36), (x, 279-(x-258)*.52)], 1.7, (.9, .9)) for x in np.arange(265, 318, 8.2)]
    b('civadra', 'altin', [(318, 224), (322, 218), (354, 200), (355, 204)], ton=[.8, .82, .86]); C([(320, 219), (354, 200)], 1.8, (.8, .6)); C([(320, 225), (355, 204)], 2.2, (.8, .6))
    ip('capa_ip', [(286, 268), (287, 284)], 1.6); t = np.linspace(.35, 2.79, 24); Q = np.stack([288+15*np.cos(t), 300+14*np.sin(t)], 1); ip('capa_kol', Q, 3.); ip('capa_govde', [(287, 284), (288, 314)], 3.); [b(f'capa_u{i}', 'altin', P, kati=True) for i, P in enumerate(([(269, 309), (272, 299), (279, 306)], [(307, 309), (304, 299), (297, 306)]))]; ip('capa_h', np.stack([287+4*np.cos(np.linspace(0, 6.3, 16)), 281+4*np.sin(np.linspace(0, 6.3, 16))], 1), 1.6)
    def er(o, al, s_): h, w = al.shape; Y = np.arange(h, dtype=f32)[:, None]/(4*KT); X = np.arange(w, dtype=f32)[None]/(4*KT); return o, al*np.clip((346+1.1*np.sin(X*.16)+.6*np.sin(X*.41+1)-Y)*4+.5, 0, 1)      # su çizgisinin altı yok
    parca_yap('sK_gemi', np.clip(T.L, 0, 255).astype(np.uint8), B, 0, 0, (176, 345), dis=5., tohum=4, ek=er, yum=2.6, olcek=4*KT, kat=4*KT); print(f'{time.time()-t0:.0f} sn')
def tayfa():
    """166r'deki geminin üç adamı (Agamemnon'un gemisi): baş ve omuz, ayrı ayrı"""
    im = cv2.imread(f'{KLASOR}/g_gemi.png', -1); j = json.load(open(f'{KLASOR}/g_gemi.json')); k, x0, y0 = j['olcek'], j['x0'], j['y0']; h, w = im.shape[:2]
    L = {1: ([(1029, 944), (1040, 940), (1052, 941), (1062, 949), (1069, 962), (1070, 972), (1062, 978), (1064, 990), (1060, 1008), (1028, 1010), (1000, 1002), (998, 984), (1006, 977), (1022, 980), (1031, 978), (1029, 962)], (1040, 1000)),
         2: ([(1169, 950), (1172, 942), (1184, 938), (1198, 939), (1206, 947), (1206, 957), (1203, 960), (1206, 975), (1206, 984), (1216, 988), (1212, 998), (1172, 1004), (1168, 990)], (1188, 998))}
    for i, (P, mil) in L.items():
        m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round((np.asarray(P, np.float64)-(x0, y0))*k*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = cv2.GaussianBlur(m, (0, 0), .8); q = im.copy(); q[..., 3] = (q[..., 3].astype(f32)*m/255).astype(np.uint8); ys, xs = np.where(q[..., 3] > 6); a, b_, c, d = xs.min(), ys.min(), xs.max()+1, ys.max()+1; cv2.imwrite(f'{KLASOR}/sK_tayfa_{i}.png', q[b_:d, a:c]); json.dump(dict(olcek=k, x0=float(x0+a/k), y0=float(y0+b_/k), mil=list(map(float, mil))), open(f'{KLASOR}/sK_tayfa_{i}.json', 'w')); print('tayfa', i, q[b_:d, a:c].shape)
if __name__ == '__main__': [globals()[a]() for a in (sys.argv[1:] or ('gemi', 'tayfa'))]
