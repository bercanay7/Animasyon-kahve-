"""Yakın plan elleri (8x) üretir. python el_ciz.py kapak | kapak_kare | kass | zirh | sinon | hepsi
  l_el_kapak            kapağın aralığından çıkıp kenarı kavrayan el (levha birimi; mil: kenara değen orta nokta). l_el_kapak_1..8: parmakların sırayla çıkıp kavradığı kareler
  l_kass_*              Kassandra'nın bağlı elleri · l_kass_zirh_sol/sag: ipi çeken iki zırhlı el
  l_sinon_eller*, l_ip_bag   Sinon'un bağlı elleri (portre_el.py eller çağırır)
Eklemli model el_model.py, mine boyası el_mine.py. Sahnede oynatma: el_oyna.py"""
import sys, time, math, json
from portre_boya import *
from el_model import *
from el_mine import *
from portre_el import Bos, halat, civi, IPLER, IPK
def poz_ara(A, B, u): L = lambda a, b, v: a+(b-a)*v; us = u if np.ndim(u) else [u]*5; return dict(par=[tuple(L(x, y, us[i]) for x, y in zip(p, q)) for i, (p, q) in enumerate(zip(A['par'], B['par']))], bas=[tuple(L(x, y, us[4]) for x, y in zip(p, q)) for p, q in zip(A['bas'], B['bas'])], tirnak=B.get('tirnak', (-.62, -.1, .78)), bilek=tuple(L(x, y, float(np.mean(us))) for x, y in zip(A.get('bilek', (0, 0)), B.get('bilek', (0, 0)))))
def ara_deger(x, X, Y): return np.interp(x, X, Y).astype(f32)
# ---------- kapaktan çıkan el
KAPAK_KENAR = [(1908, 2966), (1912.8, 2995), (1916.7, 3011), (1922.4, 3031.6), (1925.6, 3048), (1927.4, 3063.8), (1928.6, 3078), (1928.3, 3095), (1927.1, 3117.5), (1924.6, 3135), (1920.1, 3147.5), (1911, 3160)]      # kapağın serbest kenarı (ac .145 iken, levha birimi)
KAPAK_KAVRA = dict(par=[(17, 16, 50, 26), (20, 18, 52, 26), (25, 18, 53, 26), (31, 16, 50, 26)], bas=((-.45, .62, -.64), (-.05, .72, -.69), (.10, .85, -.52)), tirnak=(-.6, -.3, .7), bilek=(-6, -8))
KAPAK_ACIK = dict(par=[(6, 4, 14, 8), (8, 4, 16, 8), (11, 5, 18, 8), (17, 6, 20, 8)], bas=((-.55, .62, -.50), (-.25, .80, -.54), (-.05, .90, -.45)), tirnak=(-.6, -.3, .7), bilek=(-6, -8))
BILEZIK = [([(1.20, 1.10), (1.40, 1.18), (1.60, 1.115), (2.45, 1.115), (2.65, 1.18), (2.85, 1.10)], .05)]
def bilezik_deseni(P, g, cember, mk, C_):
    """tunç bileklik: iki yanda boncuk sırası, ortada yılankavi oyma"""
    L, N, T_ = [], [], []; f = np.linspace(-160, 160, 60)
    for a in (1.66, 2.39):
        for X, _ in g.parcala(cember(a), .2, 5): L.append((X, [.3, .75, .3], (.3, .3)))
    p = cember(2.02, -170, 170, 120)                       # dalga: iki çember arasında gidip gelir
    q0, q1 = cember(1.80, -170, 170, 120), cember(2.24, -170, 170, 120); w = (.5+.5*np.sin(np.linspace(0, 2*math.pi*13, 120)))[:, None]; z = q0*(1-w)+q1*w
    for X, _ in g.parcala(z, .22, 5): L.append((X, [.4, .8, .4], (.3, .3)))
    P.ic(L, .90, R(.045, .060, .105), 61, .10, .03)
def _yuzey_alani(g, T, A, m=None, s=.25): m = g.m if m is None else m; return g.tuvale(T, _dolgu_(A, m, s*g.k))
def _dolgu_(A, m, s): m = m.astype(f32); return cv2.GaussianBlur((A*m).astype(f32), (0, 0), s)/np.maximum(cv2.GaussianBlur(m, (0, 0), s), 1e-3)
def kapak(ad='l_el_kapak', u=1., s=1., yer=(1894., 3110.), al=-143., eg=46., don=4., t0=None):
    """u: sayı ya da 5 parmak için liste (0 düz ve açık, 1 kavramış); s: 0 içeride .. 1 dışarıda"""
    t0 = time.time(); yer = (yer[0]-46*(1-s), yer[1]+20*(1-s)); P = Bos(1838, 2986, 1998, 3176); T = P.T; P.taban((.045, .035, .045)); poz = poz_ara(KAPAK_ACIK, KAPAK_KAVRA, u); E = El(poz, 'erkek', True, ekler=BILEZIK); g = E.bak(T, yer, olcek=5.6, al=al, eg=eg, don=don, isik=(-.30, -.60, .95))
    # aralığın içi karanlık: kapağın düzleminden geriye gittikçe el söner
    ke = egri_ac(KAPAK_KENAR, 8); xk = np.interp(P.Y, ke[:, 1], ke[:, 0]).astype(f32); d = _yuzey_alani(g, T, g.w_)-6.5*(1-s); kol = _yuzey_alani(g, T, g.p @ E.ky.astype(f32)); ic = np.clip((xk-P.X)/30, 0, 1); kar = np.clip(.46*yum(5.6-d, 0, 6.)+.20*yum(ic, .15, 1.)+1.25*yum(kol, 3.1, 6.4)+1.2*yum(-d, -1.5, 3.5)*(s < 1), 0, 1)
    # başparmak tahtanın arkasında kalır
    bm = (g.kim == 5); ark = (bm & (g.x0+np.arange(g.w)[None]/g.k > np.interp(g.y0+np.arange(g.h)/g.k, ke[:, 1], ke[:, 0])[:, None]-.6)); g.kim[ark] = -1; g.m = g.kim >= 0; bk = g.tuvale(T, cv2.GaussianBlur((g.kim == 5).astype(f32), (0, 0), .5*g.k)); kar = np.clip(kar+.34*bk, 0, 1)
    boya_el(P, g, golge=kar*.62, gol_tar=.16, kontur=2., ic_kontur=1.05, atma=.46, amb=.34, dif=.84, tarama=.52, sik=1.3, tar_esik=.36, kiris=.95, t=3); bz = boya_halka(P, g, 0, TUNC_R, bilezik_deseni, golge=kar*.10, t=5, kontur=1.8, tarama=.42, parlak=.60, amb=.34, esik=.5); T.C *= (1-.80*kar**1.3*(1-.72*bz*s))[..., None]
    m = g.tuvale(T, g.m.astype(f32)); m = yum(m, .35, .65); A = P.genis(m, 1.45); son = 1-yum(kol, 4.6, 7.4); sona = g.tuvale(T, _dolgu_(np.where(g.m, 1, 0).astype(f32), g.m, 2)); A = A*np.where(sona > .02, son, 1)
    # tahtaya değen parmakların temas karanlığı (yalnız kapağın üstünde)
    par = g.tuvale(T, ((g.kim >= 1) & (g.kim <= 4)).astype(f32)); M = np.float32([[1, 0, 1.5*8], [0, 1, 2.3*8]]); gl = bula(cv2.warpAffine(par, M, (T.w, T.h)), 1.6*8)*yum(P.X-xk, -.6, 1.2); gl2 = bula(cv2.warpAffine(par, np.float32([[1, 0, .5*8], [0, 1, .9*8]]), (T.w, T.h)), .7*8)*yum(P.X-xk, -.6, .6); G = np.clip(.42*gl+.36*gl2, 0, .75); C, _ = P.dokusu(7, .66); B = A+G*(1-A); C = (C*A[..., None]+R(.05, .04, .055)*(G*(1-A))[..., None])/np.maximum(B, 1e-3)[..., None]
    X = {k_: [round(float(v), 1) for v in g.dunya(np.array(E.hepsi[i]['P'][3])[None])[0][0]] for i, k_ in enumerate(('isaret', 'orta', 'yuzuk', 'serce'))}; bl = g.dunya((E.ky*2.0)[None])[0][0]
    yaz_parca(ad, T, (1927., 3064.), dict(uc=X, bilek=[float(yer[0]), float(yer[1])], bilezik=[round(float(v), 1) for v in bl], kenar=[list(map(float, q)) for q in KAPAK_KENAR], kaynak='çizim (el_ciz.kapak)'), C=C, A=np.clip(B, 0, 1)); print(ad, round(time.time()-t0), 'sn', flush=True)
KAPAK_KARE = [(.18, 0.), (.45, 0.), (.72, (.12, 0, 0, 0, 0)), (.90, (.50, .28, .08, 0, .2)), (1., (.88, .66, .40, .20, .5)), (1., (1.06, .98, .80, .58, .8)), (1., (1.10, 1.10, 1.06, .95, 1.)), (1., (1.04, 1.05, 1.06, 1.06, 1.))]      # (dışarıda oluş, parmakların kavrayışı)
def kapak_kare():
    for i, (s, u) in enumerate(KAPAK_KARE): kapak(f'l_el_kapak_{i+1}', list(u) if np.ndim(u) else u, s)
# ---------- Kassandra'nın bağlı elleri: Sinon'unkiyle aynı tuval, kök (1266,2262) ve bilek yeri; başka insan
ISIK_B = (-.46, -.22, .95); BOYA_B = dict(atma=.25, amb=.36, dif=.80, kenar=.42)
ELL = (1246., 2285.); ELR = (1284., 2268.)              # sol ve sağ elin bileği (dünya): ip turlarının ortası
KASS_L = dict(par=[(-7, 8, 22, 10), (-1, 16, 30, 12), (4, 24, 38, 15), (12, 24, 34, 16)], bas=((-.66, .70, -.28), (-.42, .86, -.28), (-.14, .95, -.26)), tirnak=(-.62, -.10, .78), bilek=(8, 38))
KASS_R = dict(par=[(-6, 14, 34, 14), (0, 14, 26, 12), (5, 22, 34, 14), (13, 32, 44, 18)], bas=((-.62, .72, -.30), (-.34, .90, -.28), (-.05, .96, -.27)), tirnak=(-.62, -.10, .78), bilek=(8, 38))
KASS_GER = dict(par=[(-15, -8, 34, 20), (-4, -2, 24, 14), (7, 2, 30, 16), (21, -4, 26, 14)], bas=((-.78, .58, -.22), (-.66, .72, -.20), (-.40, .90, -.18)), tirnak=(-.55, -.10, .83), bilek=(6, 38))      # ip sıkılınca: parmaklar açılır, gerilir
TURK = np.array([(.060, .038, .026), (.150, .096, .048), (.300, .200, .080), (.470, .330, .118), (.640, .480, .190)], np.float64)      # c_kassandra'nın elbisesi (ölçüldü)
def turkuaz(P, m, y, t=0):
    """derin turkuaz cam: y 0 (siyah kat) .. 1 (ışık)"""
    y = np.clip(y+.045*gurultu(P.h, P.w, 60, t)+.02*gurultu(P.h, P.w, 12, t+1), 0, 1); P.T.sur(puruz(m, t), np.dstack([np.interp(y, np.linspace(0, 1, 5), TURK[:, c]).astype(f32) for c in range(3)])*(1+.10*P.cn)[..., None])
def damla(P, m, g, aci, t=0, boy=2.9, en=1.3):
    """altın damla: ışıklı katlarda sık, gölgeye doğru seyrelen ince uzun noktalar (Kassandra'nın filmdeki elbisesi gibi)"""
    T = P.T; r = np.random.default_rng(t); L = [[], []]; h, w = g.shape
    for j, y in enumerate(np.arange(T.y0, T.y1, en*1.45)):
        for x in np.arange(T.x0+(j % 2)*boy*.6, T.x1, boy*1.18):
            a, b = x+r.normal(0, .38), y+r.normal(0, .26); i, k_ = int((b-T.y0)*T.k), int((a-T.x0)*T.k)
            if not (0 <= i < h and 0 <= k_ < w) or m[i, k_] < .6 or g[i, k_] < .08+.62*r.random(): continue
            th = (aci[i, k_] if np.ndim(aci) else aci)+r.normal(0, .12); q = boy*(.30+.16*r.random())*(.7+.5*g[i, k_]); d = np.array((math.cos(th), math.sin(th)))*q; L[r.random() < .3].append(([(a-d[0], b-d[1]), (a+d[0], b+d[1])], [en*.55, en*(.55+.35*r.random())], (.6, .5)))
    for q, tn in zip(L, (.92, 1.12)):
        if q: a_ = puruz(T.firca(q, tohum=t), t, .12, 2., .6); P.altin(a_*m, t+3, tn)
MANSET = ([(1.75, 1.19), (1.92, 1.27), (2.12, 1.20), (4.55, 1.21), (4.75, 1.29), (4.95, 1.20)], .05); PUF = ([(4.85, 1.18), (5.3, 1.62), (6.2, 2.02), (8.0, 2.34), (10.5, 2.46), (13.5, 2.34), (16.5, 2.0), (18.5, 1.6)], .35, .34)
def manset_deseni(P, g, cember, mk, C_):
    """altın örgülü manşet: iki yanda çift çizgi, ortada baklava zinciri"""
    L = []
    for a, w in ((2.22, .62), (2.52, .42), (4.16, .42), (4.44, .62)):
        for X, _ in g.parcala(cember(a), .2, 5): L.append((X, w, (.4, .4)))
    q0, q1 = cember(2.74, -175, 175, 141), cember(3.94, -175, 175, 141); f = np.linspace(0, 11, 141); z = np.abs((f % 1)*2-1)[:, None]
    for u in (z, 1-z):
        for X, _ in g.parcala(q0*(1-u)+q1*u, .22, 5): L.append((X, .62, (.4, .4)))
    P.ic(L, .93, R(.050, .055, .085), 63, .10, .02)
def puf_deseni(P, g, cember, mk, C_):
    """beyaz kabarık kol: manşete toplanan ince siyah kıvrımlar"""
    r = np.random.default_rng(5); L = []; E = g.E; bx, bz = E.o['bilek']; KM = E.KM; F_ = lambda y: np.interp(y, [q[0] for q in PUF[0]], [q[1] for q in PUF[0]])
    for k_, f in enumerate(np.linspace(-150, 150, 23)):
        uz_ = r.uniform(2.2, 7.5) if k_ % 3 else r.uniform(7, 10.5); y = np.linspace(4.95, 4.95+uz_, 26); fi = np.radians(f+r.normal(0, 3)+9*np.sin(y*.55+k_*1.7)*np.clip((y-5)/4, 0, 1)); Yn = (np.sin(fi)*bx)[:, None]*KM[:, 0]+(np.cos(fi)*bz)[:, None]*KM[:, 2]; u = Yn/np.linalg.norm(Yn, axis=1, keepdims=True); p = g.yuzey(y[:, None]*E.ky, u, 8.)
        for X, _ in g.parcala(p, .25, 5): L.append((X, [.75, .62, .45, .10], (.6, .1)))
    P.ic(L, .86, R(.115, .090, .110), 65, .12, .03)
PUF_R = (np.array([0, .30, .62, 1.]), ((.925, .815, .640, .420), (.905, .785, .600, .375), (.915, .800, .625, .400)))
def kass_beden(P, ad=None):
    """turkuaz elbise: iki yandan inen kollar, sırtta V'ye inen altın şerit, etek katları, altın damla"""
    T, X, Y = P.T, P.X, P.Y; fo = lambda x, e, w_: np.exp(-((X-(x+(Y-2300)*e))/w_)**2); tam = np.ones((P.h, P.w), f32)
    y = .40+.34*fo(1150, -.22, 11)+.30*fo(1194, -.05, 9)+.40*fo(1228, .02, 8)+.26*fo(1262, .02, 7)+.40*fo(1296, .05, 9)+.30*fo(1330, .10, 9)+.34*fo(1364, .17, 11)-.42*fo(1172, -.12, 8)-.44*fo(1211, -.02, 6)-.42*fo(1245, .02, 6)-.42*fo(1280, .04, 7)-.42*fo(1313, .07, 7)-.40*fo(1347, .13, 8)-.42*np.exp(-((X-1264)/62)**2-((Y-2318)/34)**2)
    ETEK = [(1100, 2146), (1406, 2146), (1406, 2380), (1100, 2380)]; turkuaz(P, tam, y, 21); g = np.clip((y-.46)*2.1, 0, 1)*(1-.75*np.exp(-((X-1264)/50)**2-((Y-2320)/30)**2)); damla(P, tam*(Y > 2236), g, math.pi/2+.10*np.sign(X-1264)*np.clip(np.abs(X-1264)/110, 0, 1), 31)
    P.ic([([(x+(yy_-2300)*e+1.5*math.sin(yy_*.05+x), yy_) for yy_ in (2262, 2290, 2320, 2350, 2384)], w, (.1, .3)) for x, e, w in ((1172, -.12, [.4, 1.6, 2.2, 1.8]), (1211, -.02, [.4, 1.3, 1.9, 1.5]), (1245, .02, [.4, 1.1, 1.7, 1.4]), (1280, .04, [.4, 1.2, 1.8, 1.4]), (1313, .07, [.4, 1.3, 1.9, 1.5]), (1347, .13, [.4, 1.6, 2.2, 1.7]))], .92, R(.050, .036, .036), 33, .12, .16)
    UST = [(1100, 2140), (1410, 2140), (1410, 2176), (1372, 2206), (1330, 2232), (1296, 2250), (1268, 2258), (1240, 2252), (1200, 2234), (1156, 2208), (1100, 2178)]; mu = T.maske(UST); yu = .44+.30*np.exp(-((X-1190)/20-(Y-2180)/40)**2)+.32*np.exp(-((X-1330)/20+(Y-2180)/40)**2)-.38*np.exp(-((X-1262)/16)**2)-.25*yum(Y, 2215, 2250); P.ic([(UST+UST[:1], 2.4, (1, 1))], .92, t=35); turkuaz(P, mu, yu, 37); damla(P, mu, np.clip((yu-.52)*2.4, 0, 1)*yum(Y, 2240, 2215), .55*np.sign(X-1264)*-1, 41)
    P.ic([([(1236, 2150), (1240, 2180), (1250, 2212)], [.5, 1.7, .5], (.1, .1)), ([(1292, 2150), (1288, 2180), (1278, 2212)], [.5, 1.7, .5], (.1, .1)), ([(1206, 2176), (1220, 2200), (1240, 2222)], [.4, 1.4, .4], (.1, .1)), ([(1322, 2176), (1308, 2200), (1290, 2222)], [.4, 1.4, .4], (.1, .1))], .88, R(.050, .036, .036), 39, .12, .10)
    VB = [[(1168, 2136), (1186, 2162), (1208, 2188), (1232, 2212), (1254, 2230), (1267, 2237)], [(1362, 2136), (1344, 2162), (1322, 2188), (1300, 2210), (1280, 2228), (1267, 2237)]]
    P.ic([(q, 10.4, (.9, .9)) for q in VB], .95, t=43); P.altin_cizgi([(q, 7.6, (.9, .9)) for q in VB], 45, .98, .06); P.ic([(np.asarray(q)+(o_, 0), .55, (.4, .4)) for q in VB for o_ in (-2.4, 2.4)], .80, R(.06, .10, .17), 47, .08, .03)
def kass_kol(P, yan, poz, yer, al, eg, don, t, olcek=4.45, golge=None):
    """turkuaz üst kol, beyaz kabarık kol, manşet, el"""
    T, X, Y = P.T, P.X, P.Y; sol = yan < 0; E = El(poz, 'kadin', not sol, kol=16., ekler=[MANSET, PUF]); g = E.bak(T, yer, olcek=olcek, al=al, eg=eg, don=don, isik=ISIK_B)
    sag = lambda P_: P_ if sol else [(2530-x, y) for x, y in P_]; dy = 0 if sol else -17
    boya_halka(P, g, 1, PUF_R, puf_deseni, tarama=.34, sik=1.5, t=t+3, amb=.38, dif=.80, kenar=.50, parlak=.0, esik=.42, ao=0., renk_tar=R(.16, .13, .16), a_tar=.6, kontur=2.2)
    UK = sag([(1092, 2144+dy), (1132, 2152+dy), (1172, 2166+dy), (1203, 2184+dy), (1215, 2203+dy), (1210, 2224+dy), (1194, 2245+dy), (1170, 2262+dy), (1138, 2267+dy), (1108, 2250+dy), (1092, 2234+dy)]); m = T.maske(UK); d = np.array((.80, .60)) if sol else np.array((-.80, .60)); o = np.array(sag([(1140, 2210+dy)])[0]); s_ = (X-o[0])*d[0]+(Y-o[1])*d[1]; n_ = -(X-o[0])*d[1]*(1 if sol else -1)+(Y-o[1])*abs(d[0]); y = .46+.40*np.exp(-((n_+16)/9)**2)+.18*np.exp(-((n_-6)/7)**2)-.34*yum(n_, 12, 36)-.24*yum(s_, 50, 74)+.14*np.sin(s_*.30+n_*.10); P.ic([(UK+UK[:1], 3., (1, 1))], .95, t=t+5); turkuaz(P, m, y, t+7); damla(P, m, np.clip((y-.56)*2.3, 0, 1), math.atan2(d[1], d[0]), t+9)
    KV = [([(1208, 2200), (1192, 2208), (1172, 2209)], [.9, 1.5, .1]), ([(1209, 2217), (1190, 2224), (1166, 2222)], [.9, 1.7, .1]), ([(1196, 2238), (1180, 2236), (1158, 2234)], [.9, 1.4, .1]), ([(1196, 2184), (1182, 2192), (1160, 2192)], [.8, 1.2, .1])]; P.ic([(sag([(x, y_+dy) for x, y_ in q]), w, (.2, .1)) for q, w in KV], .90, R(.050, .036, .036), t+11, .12, .06); AG = sag([(1202, 2181+dy), (1215, 2202+dy), (1210.5, 2224+dy), (1194, 2246+dy)]); P.ic([(AG, 5.2, (.6, .6))], .95, t=t+13); P.altin_cizgi([(AG, 3.2, (.6, .6))], t+15, 1.)
    boya_el(P, g, AK_, tarama=.34, sik=1.2, tar_esik=.40, kiris=.62, kontur=2., ic_kontur=.85, t=t+17, golge=golge, gol_tar=.3, **BOYA_B); boya_halka(P, g, 0, ALTIN_R, manset_deseni, tarama=.42, sik=1.5, t=t+19, amb=.26, dif=.86, parlak=.45, kontur=2., esik=.46); return g
def kass(gergin=False):
    """l_kass_eller_bos (ipsiz), l_kass_eller_gergin (ip sıkılınca açılan parmaklar)"""
    t0 = time.time(); P = Bos(1100, 2146, 1406, 2380); T = P.T; P.taban((.10, .070, .060)); kass_beden(P); L_, R_ = (KASS_GER, KASS_GER) if gergin else (KASS_L, KASS_R)
    Y = P.Y; ip_g = .34*np.exp(-((Y-(2293+.0045*(P.X-1246)**2*-1))/3.2)**2)*(np.abs(P.X-1246) < 17)+.34*np.exp(-((Y-(2276-.0045*(P.X-1284)**2))/3.2)**2)*(np.abs(P.X-1284) < 17)
    kass_kol(P, -1, L_, ELL, 3., -20. if not gergin else -25., -8., 101, golge=ip_g); kass_kol(P, 1, R_, ELR, -5., -10. if not gergin else -12., 10., 151, golge=ip_g)
    A = yum(Y, 2146.4, 2156)*yum(Y, 2379.6, 2368)*yum(P.X, 1100.4, 1112)*yum(P.X, 1405.6, 1394); C, _ = P.dokusu(7, .66); ad = 'l_kass_eller_gergin' if gergin else 'l_kass_eller_bos'; tuval_yaz(ad, T, C, A); print(ad, round(time.time()-t0), 'sn', flush=True)
TUVAL = (1103.75, 2147.625, 2418, 1847)                 # l_sinon_eller'in kırpılmış tuvali: Kassandra'nınki piksel piksel aynı
def tuval_yaz(ad, T, C, A, **ek):
    x0, y0, w, h = TUVAL; a, b = int(round((y0-T.y0)*T.k)), int(round((x0-T.x0)*T.k)); im = (np.clip(np.dstack([C, A]), 0, 1)*255+.5).astype(np.uint8)[a:a+h, b:b+w]; im[im[..., 3] == 0] = 0; cv2.imwrite(f'{KLASOR}/{ad}.png', im, [cv2.IMWRITE_PNG_COMPRESSION, 7]); json.dump(dict(olcek=8.0, x0=x0, y0=y0, mil=[1266.0, 2262.0], bilek_sol=list(ELL), bilek_sag=list(ELR), dugum=[1265.4, 2267.], kaynak='çizim (el_ciz)', **ek), open(f'{KLASOR}/{ad}.json', 'w')); print(ad, im.shape, flush=True)
# ---------- ipi çeken iki zırhlı el: askerlerin altın levhası, çıplak kaba yumruk
YUMRUK = dict(par=[(-3, 74, 108, 70), (-1, 78, 108, 70), (1, 80, 108, 70), (3, 82, 106, 70)], bas=((-.36, .76, -.50), (.10, .86, -.50), (.74, .62, -.25)), tirnak=(-.80, .1, -.45), bilek=(-8, 20))
KOLLUK = [([(1.35, 1.66), (1.75, 1.64), (2.05, 1.50), (2.5, 1.24), (4.5, 1.22), (4.75, 1.34), (5.1, 1.25), (8.0, 1.34), (8.25, 1.47), (8.6, 1.37), (12.4, 1.50), (12.7, 1.62), (13., 1.53), (20., 1.80)], .06, .5)]
ZIRH = dict(sol=dict(yer=(1137., 2327.), tut=(1173., 2303.)), sag=dict(yer=(1395., 2319.), tut=(1359., 2295.)))      # bilek ve ipin girdiği yer (dünya)
def kolluk_deseni(P, g, cember, mk, C_):
    L, B_ = [], []
    for a, w in ((2.32, 1.1), (4.62, 1.3), (4.98, .7), (8.12, 1.3), (8.5, .7), (12.55, 1.3), (12.95, .7)):
        for X, _ in g.parcala(cember(a), .22, 5): L.append((X, w, (.5, .5)))
    for y0, y1, f in ((5.2, 7.9, 28), (8.7, 12.3, 24), (13.1, 19., 20)):      # levhanın ortasındaki sırt çizgisi
        y = np.linspace(y0, y1, 18); E = g.E; bx, bz = E.o['bilek']; fi = math.radians(f); Yn = E.KM[:, 0]*math.sin(fi)*bx+E.KM[:, 2]*math.cos(fi)*bz; p = g.yuzey(y[:, None]*E.ky, np.tile(Yn/np.linalg.norm(Yn), (18, 1)), 7.)
        for X, _ in g.parcala(p, .25, 4): L.append((X, [.2, .9, .3], (.1, .1)))
    P.ic(L, .95, R(.035, .045, .075), 63, .12, .02)
    for f in (-62, -20, 22, 64, 106, -104):                # kenardaki perçinler
        X, v = g.gorunur(cember(1.95, f, f+1, 2)[:1], .3)
        if v[0]: civi(P, float(X[0, 0]), float(X[0, 1]), 1.25, 70)
def zirh():
    t0 = time.time()
    for ad, q in ZIRH.items():
        sol = ad == 'sol'; s = 1 if sol else -1; x, y = q['yer']; tx, ty = q['tut']; P = Bos(1000, 2240, 1230, 2440) if sol else Bos(1300, 2232, 1530, 2432); T = P.T; P.taban((.045, .035, .045)); E = El(YUMRUK, 'erkek', not sol, kol=22., ekler=KOLLUK); g = E.bak(T, (x, y), olcek=5.6, al=s*210, eg=5, don=s*42, isik=(-.46, -.42, .90))
        KU = [(tx+s*2, ty), (tx-s*14, ty-3), (tx-s*28, ty+4), (tx-s*34, ty+27), (tx-s*30, ty+51), (tx-s*35, ty+69)]; halat(P, KU, 4.6, 91); ka = T.firca([(KU, 6.2, (.9, .9))], titre=0).astype(f32)/255      # ipin sarkan kuyruğu elin arkasında
        ton = 1. if sol else .97; boya_el(P, g, RAMPA, (ton, ton, ton), tarama=.52, sik=1.35, tar_esik=.36, kontur=2.5, ic_kontur=1.25, t=203+7*sol, atma=.35, amb=.34, dif=.82, kenar=.42); boya_halka(P, g, 0, ALTIN_R, kolluk_deseni, tarama=.72, sik=1.5, t=211+7*sol, amb=.40, dif=.80, kenar=.62, parlak=.40, kontur=2.7, esik=.44, renk_tar=R(.03, .055, .11), ao=.4)
        qx, qy = x+s*44.5, y-27; T.C *= (1-.93*np.exp(-(((P.X-qx)/6.2)**2+((P.Y-qy)/3.4)**2)**1.6))[..., None]      # avucun içi: ipin girdiği karanlık kıvrım
        m = yum(g.tuvale(T, g.m.astype(f32)), .35, .65); A = np.maximum.reduce([P.genis(m, 1.6), np.clip(bula(ka, .5)*1.5-.25, 0, 1), yum(11-np.hypot(P.X-tx, P.Y-ty), 0, 1)]); C, _ = P.dokusu(7, .66); yaz_parca('l_kass_zirh_'+ad, T, (tx, ty), dict(bilek=[x, y], tut=[tx, ty], kaynak='çizim (el_ciz.zirh)'), C=C, A=A); print(ad, round(time.time()-t0), 'sn', flush=True)
def _koy(T, C, A, ad):
    """8x parçayı 8x tuvale kendi yerine koyar (önçarpımsız C, A yerinde değişir)"""
    im = cv2.imread(f'{KLASOR}/{ad}.png', -1).astype(f32)/255; j = json.load(open(f'{KLASOR}/{ad}.json')); a, b = int(round((j['y0']-T.y0)*8)), int(round((j['x0']-T.x0)*8)); h, w = im.shape[:2]; y0, x0, y1, x1 = max(0, a), max(0, b), min(T.h, a+h), min(T.w, b+w); q = im[y0-a:y1-a, x0-b:x1-b]; al = q[..., 3:]; s = (slice(y0, y1), slice(x0, x1)); C[s] = C[s]*(1-al)+q[..., :3]*al; A[s] = A[s]*(1-al[..., 0])+al[..., 0]
KIP = dict(sol=[[(1227, 2292.5), (1236, 2293.5), (1246, 2291.5), (1256, 2287.5), (1265, 2282)], [(1226, 2285.5), (1235, 2286.5), (1245, 2284.5), (1255, 2280.5), (1264, 2275)]], sag=[[(1265, 2263), (1274, 2269.5), (1284, 2273.5), (1294, 2276), (1304, 2276.5)], [(1266, 2256.5), (1275, 2262.5), (1285, 2266.5), (1295, 2269), (1305, 2269.5)]], bog=[[(1260.5, 2255), (1261, 2264), (1262.6, 2276), (1265.4, 2290)], [(1267.4, 2254), (1268, 2262), (1269.4, 2273), (1272, 2287)]])      # Kassandra'nın bileklerine oturan turlar
def kass_ip():
    """l_kass_ip: bileklere gömülmüş turlar, düğüm ve iki yana gerilmiş uçlar; uçlar yumruğun içinde kaybolur (yumruklardan ÖNCE konur)"""
    t0 = time.time(); P = Bos(1100, 2146, 1406, 2380); T = P.T; P.taban(); mk = np.zeros((T.h, T.w), f32)
    for poz, yer, al, eg, don, sol in ((KASS_GER, ELL, 3., -25., -8., True), (KASS_GER, ELR, -5., -12., 10., False)): E = El(poz, 'kadin', not sol, kol=16., ekler=[MANSET]); g = E.bak(T, yer, olcek=4.45, al=al, eg=eg, don=don); mk = np.maximum(mk, g.tuvale(T, g.m.astype(f32)))
    kes = bula(cv2.dilate((mk > .5).astype(f32), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17))), 1.2); ic_ = cv2.distanceTransform((kes > .5).astype(np.uint8), cv2.DIST_L2, 5)/8; D = T.C.copy(); M = np.zeros((T.h, T.w), f32); f = lambda q, w: T.firca([(q, w+1.7, (.9, .9))], titre=0).astype(f32)/255
    for a in ('sol', 'sag'):
        for j_, q in enumerate(KIP[a]): halat(P, q, 5.6, 71+j_*5+(20 if a == 'sag' else 0)); M = np.maximum(M, f(q, 5.6)*kes)
    T.C *= (.34+.66*yum(ic_, 0, 3.2))[..., None]; T.C[:] = D*(1-kes[..., None])+T.C*kes[..., None]      # turun arkaya döndüğü kenar kararır
    for yon, (kx, ky), ara in (('sol', (1260, 2269), (1200, 2296.5)), ('sag', (1271, 2268), (1332, 2289.5))):
        tx, ty = ZIRH[yon]['tut']; q = [(kx, ky), (kx+(ara[0]-kx)*.5, ky+(ara[1]-ky)*.5+.4), ara, ((ara[0]+tx)/2, (ara[1]+ty)/2+1.4), (tx, ty)]; halat(P, q, 4.9, 131+(yon == 'sag')*9); M = np.maximum(M, f(q, 4.9))
    for j_, q in enumerate(KIP['bog']): halat(P, q, 5.2, 45+j_*5); M = np.maximum(M, f(q, 5.2)); [T.C.__imul__((1-.75*np.exp(-(np.hypot(P.X-x, P.Y-y)/3.4)**2))[..., None]) for x, y in (q[0], q[-1])]
    halat(P, IPLER['dugum'][0], 5.4, 76); M = np.maximum(M, f(IPLER['dugum'][0], 5.4)); C, _ = P.dokusu(7, .66); tuval_yaz('l_kass_ip', T, C, np.clip(bula(M, .6)*1.6-.3, 0, 1), uc_sol=list(ZIRH['sol']['tut']), uc_sag=list(ZIRH['sag']['tut'])); print('ip', round(time.time()-t0), 'sn', flush=True)
def kass_tam():
    """l_kass_eller: bağlanmış hâl, tek kare (gergin eller + ip + iki zırhlı el). sN_eller: eski ad, ipsiz ve elsiz yeni hâli"""
    x0, y0, w, h = TUVAL; T = Tuval(x0, y0, x0+w/8, y0+h/8, 8); C, A = T.C, T.A; kn = None
    for ad in ('l_kass_eller_gergin', 'l_kass_ip', 'l_kass_zirh_sol', 'l_kass_zirh_sag'):
        if ad.startswith('l_kass_zirh') or ad == 'l_kass_ip': im = cv2.imread(f'{KLASOR}/{ad}.png', -1)[..., 3].astype(f32)/255; j = json.load(open(f'{KLASOR}/{ad}.json')); G = cv2.warpAffine(im, np.float32([[1, 0, (j['x0']-x0+2.2)*8], [0, 1, (j['y0']-y0+3.2)*8]]), (T.w, T.h)); C *= (1-.42*bula(G, 14))[..., None]
        _koy(T, C, A, ad)
    X = np.arange(T.w)/8+x0; Y = np.arange(T.h)/8+y0; A *= (yum(X, 1104., 1112)*yum(X, 1405.6, 1396))[None]*(yum(Y, 2147.6, 2156)*yum(Y, 2378, 2368))[:, None]; tuval_yaz('l_kass_eller', T, C, np.clip(A, 0, 1))
    import shutil
    shutil.copy(f'{KLASOR}/l_kass_eller_bos.png', f'{KLASOR}/sN_eller.png'); shutil.copy(f'{KLASOR}/l_kass_eller_bos.json', f'{KLASOR}/sN_eller.json')
def kass_ger(): kass(True)
def kass_hepsi(): kass(); kass_ger(); zirh(); kass_ip(); kass_tam()
# ---------- Sinon'un bağlı elleri: gevşek, yarı kapalı; sol daha kapalı, sağın işaret parmağı uzun. gövde ve ip: portre_el.sinon_eller
SIN_L = dict(par=[(-5, 24, 40, 18), (0, 33, 50, 22), (4, 40, 56, 24), (10, 42, 56, 26)], bas=((-.66, .68, -.32), (-.36, .88, -.30), (-.02, .96, -.28)), tirnak=(-.62, -.10, .78), bilek=(10, 38))
SIN_R = dict(par=[(-7, 13, 34, 16), (0, 27, 46, 20), (4, 37, 54, 24), (11, 42, 56, 26)], bas=((-.70, .66, -.26), (-.48, .84, -.26), (-.16, .95, -.26)), tirnak=(-.62, -.10, .78), bilek=(8, 38))
def sinon_eli(P, sol):
    E = El(SIN_L if sol else SIN_R, 'erkek', not sol, kol=8.2); g = E.bak(P.T, ELL if sol else ELR, olcek=4.8, al=5. if sol else -7., eg=-16. if sol else -12., don=-8. if sol else 12., isik=ISIK_B)
    kol = _yuzey_alani(g, P.T, g.p @ E.ky.astype(f32)); go = .75*yum(kol, 2.6, 5.6); mk = boya_el(P, g, RAMPA, golge=go, gol_tar=.3, tarama=.50, sik=1.25, tar_esik=.35, kiris=.95, kontur=2.2, ic_kontur=1.05, t=301 if sol else 351, **BOYA_B); P.T.C *= (1-.55*go*mk)[..., None]; return mk, g
if __name__ == '__main__':
    for a in sys.argv[1:]: globals()[a]()
