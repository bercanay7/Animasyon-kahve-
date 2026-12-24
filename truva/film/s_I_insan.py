"""I ve J'nin eklemli insanı: her el bir kola, her kol bir omuza, her ayak yere bağlı. Parçalar s_I_beden_yap.py'den.
  insan(K, kam, t, x, y, giysi, bas, ...)   x,y: iki ayağın arasındaki yer noktası (dünya birimi). Döner: sözlük (omuzlar, eller, baş mili)
    yat: gövdenin yana yatması (radyan, + sağa)   cok: kalçanın çökmesi (birim)   ayak: ((dx, kalkış), (dx, kalkış)) sol ve sağ ayağın yeri   diz: +1 dizler sağa, -1 sola kırılır
    sol, sag: elin gideceği dünya noktası ya da (açı, büküm); el: 'tut' | 'avuc'   yon: başın baktığı yan (+1 sağ, -1 sol), aradaki değerler dönüştür
  yumruklar(K, kam, L)                      ipin üstüne gelen parmaklar (kolun ucundaki yumruğun aynısı, ip arada kalır)"""
import math, functools, numpy as np
from motor import *
import motor, oyun as O, kass_oyna as KO
U, A_ = 58., 64.                      # üst kol, ön kol (yumruğun ortasına)
UY, BA = 76., 71.                     # uyluk, baldır (bileğe)
KALCA, BILEK = 157., 11.              # kalçanın yerden, bileğin tabandan yüksekliği
YON0 = {'c_cocuk_6_bas': -1, 'c_cocuk_9_bas': -1, 'c_priamos_bas': -1, 'sI_bas_s1': -1}      # çizimde sola bakan başlar; ötekiler sağa
def ters(o, h, a, b, yon):
    """iki eklemli uzuv: (kök açısı, ara büküm). yon: ara eklemin kırıldığı yan"""
    dx, dy = h[0]-o[0], h[1]-o[1]; d = kis(math.hypot(dx, dy), abs(a-b)+.5, a+b-.15); q = math.acos(kis((d*d-a*a-b*b)/(2*a*b), -1, 1))*yon; return math.atan2(dy, dx)-math.atan2(b*math.sin(q), a+b*math.cos(q)), q
def _buk(P, L, q):      # düz çizilmiş uzvun iğneleri: L'den sonrası q kadar döner
    o = []
    for v in P: o.append((v, 0.) if v <= L else (L+(v-L)*math.cos(q), (v-L)*math.sin(q)))
    return np.array(o)
KP = np.array([-6, 12, 30, 48, 68, 88, 108, 122, 132.]); BP = np.array([-4, 20, 44, 66, 86, 106, 128, 147.])
def uc_(o, a, q, L1, L2): return o[0]+L1*math.cos(a)+L2*math.cos(a+q), o[1]+L1*math.sin(a)+L2*math.sin(a+q)
def kol_koy(K, kam, ad, o, hedef, sc=1., yon=1, golge=.35, ton=None, bul=0., a=1.):
    """hedef: dünya noktası ya da (açı, büküm). Döner: (yumruk, ön kolun açısı)"""
    g, q = ters(o, hedef, U*sc, A_*sc, yon) if len(hedef) == 2 or hedef[2] != 'aci' else hedef[:2]
    koy(K, ad, o[0], o[1], kam, sc=sc, rot=g, kukla=(np.stack([KP, 0*KP], 1), _buk(KP, U, q)), golge=golge, gx=3, gy=6, gb=5, ton=ton, bul=bul, a=a); return uc_(o, g, q, U*sc, A_*sc), g+q
def bacak_koy(K, kam, ad, ayad, o, ayak, sc=1., yon=1, ay_yon=1, ay_rot=0., ton=None, bul=0.):
    b = (ayak[0], ayak[1]-BILEK*sc); g, q = ters(o, b, UY*sc, BA*sc, -yon); q_ = _buk(BP, UY, q); koy(K, ayad, ayak[0], ayak[1]-9*sc, kam, sc=sc, rot=ay_rot*ay_yon, ayna=ay_yon < 0, ton=ton, bul=bul); koy(K, ad, o[0], o[1], kam, sc=sc, rot=g-math.pi/2, kukla=(np.stack([0*BP, BP], 1), np.stack([-q_[:, 1], q_[:, 0]], 1)), ton=ton, bul=bul)
def omurga(yat, sal=0., bel=.35):
    """gövde iğneleri ve nokta çevirici: aşağısı az, omuz çok yatar; etek sarkaç gibi düşeye döner"""
    def yer(u, v):      # u: yana, v: yukarı (kalçadan)
        if v <= 0: th = yat*.30+sal; return u*math.cos(th*.5)-v*math.sin(-th)*1., -v*math.cos(th)+u*math.sin(th*.5), th
        n = 6; X = Y = 0.
        for i in range(n): th = yat*(bel+(1-bel)*((i+.5)/n*v/112.)**.8*1.25); X += math.sin(th)*v/n; Y -= math.cos(th)*v/n
        th = yat*(bel+(1-bel)*(v/112.)**.8*1.25); return X+u*math.cos(th), Y+u*math.sin(th), th
    P, Q = [], []
    for u, v in ((-18, 0), (18, 0), (-20, 45), (20, 45), (-25, 80), (25, 80), (-26, 105), (26, 105), (0, 128), (-34, -50), (0, -54), (36, -50)): X, Y, _ = yer(u, v); P.append((u, -v)); Q.append((X, Y))
    return P, Q, yer
def bas_koy(K, kam, t, ad, x, y, sc=1., yon=1, rot=0., bakis=None, kirp=0., agiz=0., kas=None, ton=None, bul=0., golge=.35, a=1.):
    """yon -1..1: ortada daralarak döner"""
    y0 = YON0.get(ad, 1); s = (1 if yon >= 0 else -1)*y0; sx = max(.40, abs(yon)**.6); bk = None if bakis is None else (bakis[0]*s, bakis[1]); koy(K, KO.yuzlu(ad, kam[2]*motor.S*sc, bk, kirp, agiz, kas), x, y, kam, sc=sc, rot=rot, sx=sx, ayna=s < 0, golge=golge, gx=3, gy=6, gb=5, ton=ton, bul=bul, a=a)
def insan(K, kam, t, x, y, giysi='bordo', bas='c_cocuk_1_bas', bacak='lacivert', sc=1., yat=0., cok=0., kal=0., ayak=((-22, 0), (22, 0)), diz=-1, sol=(2.2, .5, 'aci'), sag=(.9, -.5, 'aci'), el='tut', dirsek=(-1, -1), yon=1, bas_rot=0., bsc=1., bakis=None, kirp=None, agiz=0., kas=None, sal=0., nefes=1., tohum=0., elbise=False, ayakkabi='sI_ay', kol_giysi=None, sira='on', ton=None, bul=0., golge=.35, boy=(0., 0.)):
    """sira: 'on' iki kol da gövdenin önünde; 'sol_ard' / 'sag_ard' o kol, 'ard' ikisi de arkada. kal: kalçanın yana kayması. boy: başın gövdeye göre ek kayması"""
    kirp = O.kirpma(t, tohum) if kirp is None else kirp; ns = nefes*.6*math.sin(2*math.pi*t/(3.0+.4*math.sin(tohum))+tohum*1.9); hx, hy = x+kal*sc, y-(KALCA-cok)*sc; P, Q, yer = omurga(yat+nefes*.006*gur(t, tohum+.3, .8), sal); T = lambda u, v: (lambda q: (hx+q[0]*sc, hy+(q[1]-ns*(v > 40))*sc, q[2]))(yer(u, v)); Q = [(a, b-ns*(-p[1] > 40)) for (a, b), p in zip(Q, P)]; kg = kol_giysi or giysi; B = {}
    if not elbise:
        for i, s_ in ((1, 1), (0, -1)): ox, oy, _ = T(s_*11, 4); ax, ak = ayak[i]; bacak_koy(K, kam, f'sI_b_{bacak}', ayakkabi, (ox, oy), (x+ax*sc, y-ak*sc), sc, diz, diz, .35*min(1., ak/14.), ton if i == 0 else tuple(.72*q for q in (ton or (1, 1, 1))), bul)
    def kolu(ad): s_ = -1 if ad == 'sol' else 1; ox, oy, _ = T(s_*17.5, 97); h = sol if ad == 'sol' else sag; e = el if isinstance(el, str) else el[0 if ad == 'sol' else 1]; B[ad] = kol_koy(K, kam, f'sI_k_{kg}_{e}', (ox, oy), h, sc, dirsek[0 if ad == 'sol' else 1], golge, ton, bul); B['omuz_'+ad] = (ox, oy)
    for ad in ('sol', 'sag'): sira in (ad+'_ard', 'ard') and kolu(ad)
    koy(K, f'sI_{"u" if elbise else "g"}_{giysi}', hx, hy, kam, sc=sc, kukla=(P, Q), golge=golge, gx=3, gy=6, gb=6, ton=ton, bul=bul); bx, by, bt = T(0, 119); bx += boy[0]*sc; by += boy[1]*sc; r = bt*.45+bas_rot+nefes*.012*gur(t, tohum+5, .7); bas_koy(K, kam, t, bas, bx, by, sc*bsc, yon, r, bakis, kirp, agiz, kas, ton, bul, golge); B['bas'] = (bx, by, r)
    for ad in ('sag', 'sol'): sira not in (ad+'_ard', 'ard') and kolu(ad)
    return B
def yumruklar(K, kam, L, sc=1., ton=None):
    for (x, y), r in L: koy(K, 'sI_yumruk_on', x, y, kam, sc=sc, rot=r, ton=ton)
def adimlar(X, boy=36., kalk=10., faz=0.):
    """gövdenin X yolundan iki ayağın yeri: ayak basılıyken kaymaz. Döner ((dx, kalkış), (dx, kalkış)) gövdeye göre"""
    o = []
    for f in (0., .5):
        u = X/(2*boy)+f+faz; k = math.floor(u); w = u-k; v = kis((w-.52)/.48); p = (k+v*v*(3-2*v)-f-faz+.26)*2*boy; o.append((p-X, kalk*math.sin(math.pi*v)))
    return tuple(o)
