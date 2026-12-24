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
# levhanın gri gölgeli yüzleri: ölçek, dönme, kayma; ağız (x, y, yarı en, dönme), gözler [(x, y, en, dönme)] mile göre, parçanın kendi birimi
LEVHA_BAS = {'l_kisi_09_bas': dict(sc=.385, rot=.02, d=(-9, -8), agiz=(80, -19, 13.5, -.22), goz=[(39, -60, 25, -.28), (69, -72, 20, -.18)]), 'l_kisi_18_bas': dict(isik=1.14, sc=.375, rot=-.24, d=(0, -17), agiz=(7, -4, 14, .36), goz=[(22, -61, 28, .36), (47, -40, 22, .75)]), 'l_kisi_11_bas': dict(isik=1.14, sc=.50, rot=.06, d=(-6, -2), agiz=(56, -43, 9.5, -.30), goz=[(23, -78, 30, -.42), (51, -92, 22, -.38)])}
def _canli(F, A, k, yuz, isik=1.):
    """levha yüzünü bizim yüzlerin ışığına getirir: ten 140'tan 215 dolayına, gölgesi koyu kalır; hafif keskinlik, ince siyah kontur"""
    L = F @ np.array([.114, .587, .299], f32); (cx, cy), r_ = yuz; gy_, gx_ = np.mgrid[0:F.shape[0], 0:F.shape[1]]; m = np.percentile(L[(A[..., 0] > .9) & (np.hypot(gx_-cx, gy_-cy) < r_)], 46); u_ = L/m; F = .86*isik*(F/m)**1.18*(.60+.40*sg(u_, .30, .80))[..., None]; F = F*(1-.42*sg((F.max(2)-F.min(2))/np.maximum(F.max(2), .05), .14, .36)*sg(u_, .45, .7))[..., None]; F = np.where(F > .84, .84+.13*(1-np.exp(-np.maximum(F-.84, 0)/.13)), F).astype(f32); F = F+.75*(F-cv2.GaussianBlur(F, (0, 0), max(.6, .55*k))); r = max(1, int(round(.62*k))); ic = cv2.erode(A[..., 0], cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1,)*2), borderType=cv2.BORDER_CONSTANT, borderValue=0); ic = cv2.GaussianBlur(ic, (0, 0), max(.4, .22*k))[..., None]; return np.ascontiguousarray(np.clip(F*ic+np.array((.085, .07, .08), f32)*(1-ic), 0, 1).astype(f32))
@functools.lru_cache(240)
def _levha_bas(ad, i, ag, kp):
    """baskıdaki yüzü bozmadan ağzını açar, gözünü yumar"""
    import kass_yuz as KY
    p = parca(ad); k, R, E = p.d[i]; q = LEVHA_BAS[ad]; A8 = R[..., 3:].astype(f32)/255; N_ = np.array([g_[:2] for g_ in q['goz']]+[q['agiz'][:2]], float); F = _canli(R[..., :3].astype(f32)/255, A8, k, ((N_.mean(0)+p.mil-(p.x0, p.y0))*k, .62*k*np.hypot(*(N_[-1]-N_[0]))), q.get('isik', 1.)); f = KY.Firca(F, p.x0, p.y0, k); X, Y = p.mil
    def yerel(x, y, r, P): c, n = math.cos(r), math.sin(r); return np.array([(X+x+u*c-v*n, Y+y+u*n+v*c) for u, v in P])
    if kp > .04:
        for x, y, en, r in q['goz']: u = np.linspace(-.56, .56, 15); f.elips(X+x, Y+y, en*.60, en*(.10+.30*kp), KY.R(.70, .68, .70), min(1., kp*1.4), en*.07, r); f.cizgi(yerel(x, y, r, [(v*en, (.02+.16*math.cos(v*2.7))*en*kp) for v in u]), [en*.05, en*.12, en*.05], KY.SIYAH, min(1., kp*1.3), .01*en, (.3, .3)); f.cizgi(yerel(x, y, r, [(v*en*.8, -.20*en-.06*en*math.cos(v*2.7)) for v in u]), en*.05, KY.SIYAH, .5*kp, .02*en, (.2, .2))
    if ag > .05:
        x, y, w, r = q['agiz']; h = w*(.18+1.02*ag); g = w*(1.02-.16*ag); th = np.linspace(0, 2*math.pi, 30, endpoint=False); o = lambda a, b, d=0.: yerel(x, y, r, [(a*math.cos(v), b*math.sin(v)*(1.12 if math.sin(v) > 0 else .80)+h*.42+d) for v in th]); f.dolu(o(g*1.22, h*.5+w*.17), KY.R(.40, .40, .62), .92, w*.05); f.dolu(o(g, h*.5), KY.R(.095, .06, .13), 1., w*.03)
        if ag > .3: f.dolu(yerel(x, y, r, [(-g*.60, h*.10), (0, h*.03), (g*.60, h*.10), (g*.50, h*.24), (0, h*.22), (-g*.50, h*.24)]), KY.R(.84, .83, .85), .85, w*.03)
        f.cizgi(yerel(x, y, r, [(-g*1.2, h*.16), (-g*.5, -h*.06), (0, 0), (g*.5, -h*.06), (g*1.2, h*.14)]), [w*.07, w*.13, w*.07], KY.SIYAH, .9, w*.02, (.3, .3))
    R2 = R.copy(); R2[..., :3] = np.clip(F, 0, 1)*255*A8+.5*(A8 > .5); return KO.Gec(p, (k, np.where(A8 > .02, R2, R).astype(np.uint8), E))
def levha_bas(ad, olcek, agiz=0., kirp=0.):
    p = parca(ad); i = max([j for j, d in enumerate(p.d) if d[0] >= olcek*.98], default=0); return _levha_bas(ad, i, round(kis(agiz, 0, 1.2)*14)/14, round(kis(kirp)*6)/6)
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
    y0 = YON0.get(ad, 1); s = (1 if yon >= 0 else -1)*y0; sx = max(.40, abs(yon)**.6)
    if ad in LEVHA_BAS: q = LEVHA_BAS[ad]; koy(K, levha_bas(ad, kam[2]*motor.S*sc*q['sc'], agiz, kirp), x+q['d'][0]*sc*s, y+q['d'][1]*sc, kam, sc=sc*q['sc'], rot=rot+q['rot']*s, sx=sx, ayna=s < 0, golge=golge, gx=3, gy=6, gb=5, ton=ton, bul=bul, a=a); return
    bk = None if bakis is None else (bakis[0]*s, bakis[1]); koy(K, KO.yuzlu(ad, kam[2]*motor.S*sc, bk, kirp, agiz, kas), x, y, kam, sc=sc, rot=rot, sx=sx, ayna=s < 0, golge=golge, gx=3, gy=6, gb=5, ton=ton, bul=bul, a=a)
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
