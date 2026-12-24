"""I ve J'nin eklemli insanlarının parçaları (hepsi 164v'nin boyacısıyla): kolsuz gövde, kol, bacak, ayakkabı, ek başlar, kazma, araba, eşik, söve.
  python s_I_beden_yap.py AD ...   -> ../parca/sI_*.png/.json      python s_I_beden_yap.py liste
Birim 164v'ninki (yetişkin ~355 boyunda). Gövdenin mili kalçanın ortası, kolun mili omuz (+x'e uzanır), bacağınki kalça (+y'ye iner)."""
import sys, math, json, cv2, numpy as np
import kass_kes as KS, kass_cizim as KC, kass_kesikler as KK
from motor import egri, KLASOR
E_ = lambda P, n=90: egri(np.array(P, float), n)
KESIK = {}
def kes(ad, mil, ek, kutu=None, fig=(), **k): KESIK[ad] = dict(fig=list(fig), mil=mil, ek=ek, **({'kutu': kutu} if kutu else {}), **k)
OMUZ_Y, BOYUN_Y = -106., -112.
# ---------------------------------------------------------------- gövdeler: kısa tunik (bacaklar ayrı) ve uzun elbise
def tunik(C, sinif, uc=54, en=38, tohum=3, yaka='altin', kat=7, om=27, bel=18.5, **k):
    C.beden(sinif, (-om, OMUZ_Y, om, OMUZ_Y), (0, -18, bel), (1, uc, en), kat, tohum, boyun=(0, OMUZ_Y+1, 9.2, 25), ayak=False, yaka=yaka, bant=4.8, **k)
for no, s in enumerate(('bordo', 'lacivert', 'kahve', 'zeytin', 'turkuaz')): kes(f'sI_g_{s}', (0, 0), lambda C, s=s, no=no: tunik(C, s, tohum=3+no*5, kat=(7, 8, 6, 7, 7)[no]), (-60, -150, 62, 72), olcek=6, delik=300)
for no, s in enumerate(('bordo', 'lacivert', 'kahve', 'zeytin')): kes(f'sI_u_{s}', (0, 0), lambda C, s=s, no=no: C.beden(s, (-24, OMUZ_Y, 24, OMUZ_Y), (0, -24, 16), (2, 158, 50), 8, 11+no*3, boyun=(0, OMUZ_Y+1, 8.4, 25), ayak=True, yaka='altin', bant=5.), (-72, -150, 74, 180), olcek=5, delik=300)
# ---------------------------------------------------------------- kol: omuz (0,0), dirsek 58, bilek 110, yumruğun ortası 122
def yen(C, sinif, w=(27, 21, 13.5), son=104., **k):
    P = KC.boru([(-6, 0), (26, -.6), (56, 0), (82, .6), (son, 0)], [w[0]*.92, w[0], w[1], (w[1]+w[2])*.53, w[2]], 70, -.6); q = np.linspace(-math.pi/2, -3*math.pi/2, 16)[1:-1]; P = np.vstack([P, np.stack([-6+w[0]*.46*np.cos(q), w[0]*.46*np.sin(q)], 1)]); C.dolu('kol', sinif, P, 1.3, **k); r = np.random.default_rng(len(sinif)*7+3)
    for i in range(5): x = 58+(i-2.4)*2.8; C.firca([(x, w[1]*.47), (x-1.2-i*.4, 0), (x-2.4-i*1.1*(1 if i < 3 else -.5), -w[1]*r.uniform(.05, .34))], [1.0, .9, .3], (.7, .1), n=24)      # dirsek içi kırışık
    C.kivrim([(2, w[0]*.20), (28, w[0]*.27), (54, w[1]*.20)], .85, 1, 5.4, 2.2, r); C.kivrim([(64, w[1]*.16), (84, w[2]*.26), (son-5, w[2]*.16)], .8, 1, 4, 2.0, r)
def kol(C, sinif, el, w=(27, 21, 13.5)):
    yen(C, sinif, w); C.el_('el', 105.6, 0, 0, 22. if el == 'tut' else 27., -1, el == 'tut'); C.dolu('mansit', 'altin', [(100.6, -w[2]*.60), (107.4, -w[2]*.54), (107.8, w[2]*.54), (100.6, w[2]*.60)], 1.05)
for s in ('bordo', 'lacivert', 'kahve', 'zeytin', 'turkuaz'):
    for el in ('tut', 'avuc'): kes(f'sI_k_{s}_{el}', (0, 0), lambda C, s=s, el=el: kol(C, s, el), (-24, -30, 150, 30), olcek=8, delik=200, kontur=1.15, ada=80)
kes('sI_yumruk_on', (122, 0), lambda C: C.el_('el', 105.6, 0, 0, 22., -1, True), (96, -26, 140, 26), olcek=12, delik=60, ada=40, kontur=1.05)      # ipin üstüne gelen yumruk: kolun ucundakinin aynısı
# ---------------------------------------------------------------- bacak: kalça (0,0), diz 76, bilek 146
def bacak(C, sinif):
    P = KC.boru([(0, -6), (1.5, 36), (0, 76), (-2.4, 104), (0, 148)], [33, 30, 21, 21.5, 12.5], 70, .1); C.dolu('bacak', sinif, P, 1.35)
    C.kivrim([(-9, 4), (-6.5, 40), (-5, 74)], .9, -1, 7, 2.4); C.kivrim([(-6, 84), (-7.5, 106), (-2.6, 142)], .85, -1, 6, 2.3); C.kivrim([(10, 6), (9.6, 38), (5.4, 70)], .7, 1, 4, 3.)
    C.firca([(-7, 74), (0, 79), (7, 74.5)], [.4, 1., .4], (.2, .2), n=20); C.firca([(-6, 69), (0, 71.5), (6, 69)], [.3, .7, .3], (.2, .2), n=16)
for s in ('lacivert', 'zeytin', 'kahve', 'bordo', 'ten'): kes(f'sI_b_{s}', (0, 0), lambda C, s=s: bacak(C, s), (-30, -26, 30, 166), olcek=6, delik=200, ada=80)
def ayakkabi(C): C.ayak('ayak', -11, 9.6, 42., 1, 'kahve')
kes('sI_ay', (0, 0), ayakkabi, (-26, -18, 50, 24), olcek=8, delik=120, ada=60)
def ciplak(C):
    F = np.array([(-7, -9), (-9, -1), (-7.4, 7.4), (2, 9.4), (15, 9.6), (24, 7.6), (24.4, 3.6), (17, .4), (9, -4.4), (6.4, -10)]); F = egri(np.vstack([F, F[:1]]), 70); C.dolu('ayak', 'ten', F, 1.2)
    for i in range(4): C.firca([(23-i*3.1, 5.2-i*.6), (19.6-i*3.1, 4.6-i*.6)], [.9, .4], (.9, .2), n=8)
kes('sI_ay_ten', (0, 0), ciplak, (-20, -20, 36, 20), olcek=8, delik=120, ada=60)
# ---------------------------------------------------------------- ek erkek başları (164v'den): şapkalı genç, kasketli adam, başı örtülü yaşlı, borazancı oğlanlar
def bas(ad, fig, yuz, tut, mil, **k): kes(ad, mil, None, fig=[fig], cik=KK.haric(fig, tut), yuz=[yuz], olcek=8, **k)
bas('sI_bas_a2', 'c_adam_2', 'a2', ['a2_sac', 'a2_sapka', 'a2_yuz'], (121, 1025), delik=700, ada=120)
bas('sI_bas_s3', 'c_sarayli_3', 's3', ['s3_sac', 's3_yuz', 's3_sapka', 's3_percem', 's3_lule'], (983, 1040), delik=900, ada=120)
bas('sI_bas_s1', 'c_sarayli_1', 's1', ['s1_sac', 's1_yuz'], (822, 1050), delik=900, ada=120)
# ---------------------------------------------------------------- kazma: sap (0,0) alt ucundan +x'e uzanır, başı 118'de
def kazma(C):
    C.dolu('sap', 'altin', KC.boru([(0, 0), (40, .8), (80, -.6), (122, 0)], [7.4, 6.6, 6.6, 8.4], 60, .2), 1.3, ton=[.66, .72, .80])
    for x in np.arange(8, 108, 9.): C.firca([(x, -1.4), (x+6, -.6+.8*math.sin(x))], [.3, .7, .3], (.2, .2), n=10)
    B = E_([(108, 0), (107, -10), (102, -30), (90, -56), (86, -62), (95, -56), (110, -36), (118, -20), (124, -8), (126, 0), (124, 8), (119, 17), (114, 27), (108, 34), (105, 34), (107, 24), (108, 10), (108, 0)], 150); C.dolu('demir', 'beyaz', B, 1.6, ton=[.46, .42, .42]); C.kivrim([(121, -6), (112, -32), (92, -57)], 1., 1, 6, 2.2); C.dolu('halka', 'koyu', E_([(105, -8), (128, -8), (128, 8), (105, 8), (105, -8)], 40), 1.2, altin=.3)
kes('sI_kazma', (0, 0), kazma, (-14, -74, 142, 46), olcek=8, delik=100, ada=60)
def tokmak(C):      # marangozun tahta tokmağı: sap (0,0)'dan +x'e, başı 46'da
    C.dolu('sap', 'altin', KC.boru([(-8, 0), (18, .5), (46, 0)], [5.4, 5.0, 5.8], 40, .2), 1.2, ton=[.62, .68, .76]); C.dolu('bas', 'altin', np.array([(38, -19), (60, -17), (61, 17), (39, 19)]), 1.5, ton=[.74, .80, .88]); [C.firca([(41, y), (50, y+1), (58, y)], [.4, .9, .4], (.3, .3), n=12) for y in (-12, -4, 5, 12)]; C.firca([(40, -14), (60, -12.6)], 1., (.8, .8), n=12); C.firca([(40, 14), (60, 12.6)], 1., (.8, .8), n=12)
kes('sI_tokmak', (0, 0), tokmak, (-16, -28, 72, 28), olcek=10, delik=60, ada=60)
# ---------------------------------------------------------------- eşik kümesi (birim: E dünyası, yer çizgisi y=0; uzaklık sağa ve yukarı kayar: 58 yukarı = 26 sağa)
D26 = 26/58.
def tarama(C, a, b, n, w=.8, sap=1.2, r=None):
    r = r or C.r; a, b = np.array(a, float), np.array(b, float)
    for _ in range(n): u = np.sort(r.uniform(0, 1, 2)); p, q = a+(b-a)*u[0], a+(b-a)*min(u[1], u[0]+.24); C.firca([p, (p+q)/2+(0, r.uniform(-sap, sap)), q], [w*.3, w, w*.3], (.2, .2), n=16)
def araba(C):
    """altında dört kütük tekerlek dönen, iki dingilli kalın tahta kızak; mil arabanın ortası, yerde"""
    T_ = [.70, .76, .84]; x0, x1, y0, h, d = -232., 232., -52., 24., -58.; ust = [(x0, y0), (x1, y0), (x1+26, y0+d), (x0+26, y0+d)]; C.dolu('ust', 'altin', np.array(ust), 1.5, ton=[.62, .68, .76]); r = np.random.default_rng(5)
    for i in range(1, 11): x = x0+(x1-x0)*i/11+r.uniform(-4, 4); C.firca([(x, y0), (x+13+r.uniform(-1, 1), y0+d/2), (x+26, y0+d)], [1.2, 1.5, 1.0], (.9, .9), n=30)
    for i in range(46): u, v = r.uniform(.01, .97), r.uniform(.08, .9); x, y = x0+(x1-x0)*u-d*v*D26*1., y0+d*v; C.firca([(x, y), (x+5, y-11), (x+9, y-20)], [.3, .7, .3], (.2, .2), n=12) if v < .62 else None
    C.dolu('uc', 'kahve', np.array([(x1, y0), (x1+26, y0+d), (x1+26, y0+d+h), (x1, y0+h)]), 1.4, ton=[.8, .8, .8]); C.dolu('kiris', 'altin', np.array([(x0, y0), (x1, y0), (x1, y0+h), (x0, y0+h)]), 1.7, ton=T_)
    for v in (.24, .5, .74): tarama(C, (x0+4, y0+h*v), (x1-4, y0+h*v), 26, .8, 1.0, r)
    for x in (-150, -52, 52, 150): C.dolu(f'bag{x}', 'koyu', np.array([(x-7, y0-3), (x+7, y0-3), (x+7, y0+h+3), (x-7, y0+h+3)]), 1.1, altin=.5); [C.dolu(f'civi{x}{y}', 'altin', E_([(x-2.6, y), (x, y-2.6), (x+2.6, y), (x, y+2.6), (x-2.6, y)], 20), .7) for y in (y0+4.6, y0+h-4.6)]
    for x in (-185, 185): C.dolu(f'yatak{x}', 'altin', np.array([(x-19, y0-20), (x+19, y0-20), (x+23, y0+h+9), (x-23, y0+h+9)]), 1.5, ton=[.56, .62, .70]); tarama(C, (x-14, y0-8), (x+14, y0-8), 5, .8, 1., r); tarama(C, (x-16, y0+h), (x+16, y0+h), 5, .8, 1., r)      # dingil yatağı
kes('sI_araba', (0, 0), araba, (-252, -128, 280, 0), olcek=5, delik=60)
def dingil(C):      # tekerin göbeğine çakılan mil başı ve kaması
    C.dolu('goz', 'koyu', E_([(9*math.cos(a), 9*math.sin(a)) for a in np.linspace(0, 2*math.pi, 13)], 60), 1.2, altin=.4); C.dolu('kare', 'altin', np.array([(-5, -5), (5, -5), (5, 5), (-5, 5)]), 1.2); C.firca([(-3, -2), (2, -3)], .8, (.4, .4), n=8)
kes('sI_dingil', (0, 0), dingil, (-14, -14, 14, 14), olcek=12, delik=20, ada=20)
def esik2(C):
    """kapının eşiği: üstü aşınmış, tekerleğin yüksekliğinin üçte biri kadar iri taş basamak"""
    r = np.random.default_rng(8); y0, h, d = 18., 40., -96.; K_ = [-67, 6, 92, 176]; k = lambda x, v, up=0: (x-d*v*D26, y0-h+d*v+up); C.dolu('dip', 'koyu', E2([(-66, y0-1), (-66, y0-h+1), k(-66, .99), k(175, .99), k(175, 0), (175, y0-1)]), .8, ton=[.6, .6, .6], altin=.01)
    for i, (a, b) in enumerate(zip(K_, K_[1:])):
        e = r.uniform(-1.6, 1.6, 6); C.dolu(f'ust{i}', 'altin', E2([k(a+1, 0, e[0]), k(b-1, 0, e[1]), k(b-1, .5, e[2]*.6), k(b-1, 1, e[3]), k(a+1, 1, e[4]), k(a+1, .5, e[5]*.6)]), 1.6, ton=[.86, .88, .92]); C.dolu(f'on{i}', 'altin', E2([(a+1, y0-h+e[0]), ((a+b)/2, y0-h+1.4), (b-1, y0-h+e[1]), (b-1.6, y0), (a+1.6, y0)]), 1.7, ton=[.50, .54, .62])
        for _ in range(11): u, v = r.uniform(.06, .8), r.uniform(.1, .9); p = np.array(k(a+(b-a)*u, v)); C.firca([p, p+(6, -.6), p+(12+6*r.random(), .4)], [.3, .8, .3], (.2, .2), n=12)
        for _ in range(9): x, y = r.uniform(a+7, b-9), r.uniform(y0-h+9, y0-5); C.firca([(x, y), (x+2.4, y+5)], .9, (.5, .2), n=8)
    C.firca([(-62, -20), (-40, -17.6), (-8, -21), (4, -19)], [1.6, 2.2, 2.2, 1.4], (.7, .7), n=40); C.firca([k(-30, .1), k(-22, .3), k(-26, .5)], [1.3, .9, .3], (.7, .1), n=16)      # aşınmış ağız, çatlak
def E2(P): P = np.array(P, float); return np.vstack([P, P[:1]])[:-1]
kes('sI_esik2', (0, 0), esik2, (-80, -130, 236, 30), olcek=6, delik=60)
def sove(C):
    """yıkılan kapının bizden yana kalan sövesi: iri kesme taş; üstü kırık. Çentikler dördüncü sıradaki büyük taşa düşer"""
    r = np.random.default_rng(12); Y_ = [14, -40, -92, -146, -234, -288, -338, -388]; C.dolu('dip', 'koyu', np.array([(9, 13), (107, 13), (107, -387), (9, -387)]), .8, ton=[.6, .6, .6], altin=.01); C.dolu('yan', 'tugla', np.array([(108, 14), (128, -30), (128, -416), (108, -372)]), 1.5, ton=[.8, .8, .8])
    for y in np.arange(-366, 10, 13.5): C.firca([(108, y), (128, y-44)], .9, (.9, .9), n=10)
    for i, (y0, y1) in enumerate(zip(Y_, Y_[1:])):
        L = [(8, 108)] if i in (0, 3, 5) else [(8, 60+8*(i % 3)), (60+8*(i % 3), 108)]
        for j, (a, b) in enumerate(L): e = r.uniform(-1.5, 1.5, 8); t = r.uniform(.92, 1.06); C.dolu(f'b{i}{j}', 'altin', np.array([(a+1+e[0], y1+1.2+e[1]), ((a+b)/2, y1+1.4+e[2]*.6), (b-1+e[3]*.6, y1+1.2+e[4]), (b-1+e[5]*.6, y0-1.2), ((a+b)/2, y0-1.2+e[6]*.5), (a+1+e[7], y0-1.2)]), 1.6, ton=[.80*t, .84*t, .92*t])
        for _ in range(7 if i != 3 else 0): x, y = r.uniform(14, 92), r.uniform(y1+8, y0-8); q = r.uniform(5, 13); C.firca([(x, y), (x+q*.5, y+r.uniform(-1, 1)), (x+q, y+r.uniform(-1.4, 1.4))], [.3, .8, .3], (.2, .2), n=12)
        for x in np.arange(13, 104, 6.4): C.firca([(x+r.uniform(-1, 1), y0-2.5), (x+r.uniform(-1, 1)-1, y0-7-r.uniform(0, 5))], .75, (.8, .1), n=8)
    P = np.array([(8, -388), (13, -404), (26, -399), (33, -416), (47, -411), (56, -431), (70, -424), (77, -446), (90, -440), (97, -462), (110, -452), (116, -470), (128, -462), (128, -412), (108, -388)]); C.dolu('kirik', 'tugla', P, 1.6, ton=[1.05, 1.0, 1.0])
    for y in (-399, -412, -425, -438, -451): x = np.interp(-y, [388, 404, 431, 446, 470], [8, 15, 56, 78, 112]); C.firca([(x+3, y), (128, y-6)], 1., (.7, .8), n=30); [C.firca([(q, y), (q+.6, y-13)], .9, (.8, .8), n=8) for q in np.arange(x+12+(y % 3)*6, 126, 23)]
    C.firca([(98, -146), (92, -128), (97, -112), (90, -94)], [1.4, 1., .7, .3], (.8, .1), n=30); C.firca([(14, -288), (22, -274), (19, -258)], [1.2, .8, .3], (.8, .1), n=20)
kes('sI_sove', (58, 0), sove, (-4, -482, 140, 26), olcek=6, delik=60)
def sokak(C):
    """kapının içi: baskıdaki gibi yeşil zemine altın çizgiyle döşenmiş taş yol"""
    P = np.array([(28, -108), (930, -108), (930, 220), (-20, 220), (36, 90), (30, 20)]); C.dolu('yer', 'zeytin', P, .4, ton=[.52, .55, .48], altin=.12); Y_ = [-108, -88, -61, -25, 24, 90, 178]; V = np.array((420., -430.)); r = np.random.default_rng(3); al = lambda a, b, w: C.dolu(f'c{len(C.B)}', 'altin', KC.boru([a, ((a[0]+b[0])/2, (a[1]+b[1])/2+r.uniform(-.7, .7)), b], [w*.8, w, w*.8], 24, .1), .15, ton=[.46, .52, .60])
    for y in Y_[1:]: [al((x, y+r.uniform(-.4, .4)), (min(925, x+r.uniform(150, 210)), y+r.uniform(-.4, .4)), 1.0+(y+108)/190.) for x in np.arange(34, 920, 214.)]
    for i, (a, b) in enumerate(zip(Y_, Y_[1:]+[220])):
        for q in np.arange(-1500, 2600, 118.):
            X = lambda y: V[0]+(q+(59 if i % 2 else 0)-V[0])*(y-V[1])/(220-V[1]); xa, xb = X(a), X(b)
            if 34 < xa < 922 and 34 < xb < 922: al((xa, a+1), (xb, b-1), .9+(a+108)/210.)
kes('sI_sokak', (0, 0), sokak, (-30, -118, 940, 230), olcek=3, delik=30, ada=30, kontur=.3)
def omuz_erit(ad, x0=-15., x1=0.):
    """kolun omuz ucu gövdeye erir: dikiş ve bebek eklemi görünmez"""
    p = f'{KLASOR}/{ad}'; im = cv2.imread(p+'.png', -1); j = json.load(open(p+'.json')); x = np.arange(im.shape[1])/j['olcek']+j['x0']; u = np.clip((x-x0)/(x1-x0), 0, 1); im[..., 3] = (im[..., 3]*(u*u*(3-2*u))[None]).astype(np.uint8); cv2.imwrite(p+'.png', im, [cv2.IMWRITE_PNG_COMPRESSION, 7])
def yap(a): KS.KESIK.update(KESIK); KS.yap(a); (omuz_erit(a) if a.startswith(('sI_k_', 'sJ_k_')) else None)
if __name__ == '__main__':
    if sys.argv[1] == 'liste': print(*KESIK)
    else: [yap(a) for a in sys.argv[1:]]
