"""F02-F03: masala sokulan, sonra altın ipliği çeken Truvalılar. E sahnesindeki alaycılarla aynı kişiler (külahlı 04, sakallı 18, taklitçi çocuk c1), arkada iki kişi daha (09, 20).
Yüz s_E_yuz, gövde levhadan, kol ve el sF1_kol_* (s_F1_kol.py); ışık s_F_dinle.katman (altın, soldan ve alttan). Bütün yerler masalın Odysseus köşesinin dünya biriminde."""
from motor import *
from zaman import A
import oyun as O, portre as P, s_E_yuz as Y, s_F_dinle as D
g_ = lambda t, a, s: kis((t-a)/s)
tVE_, tOLD_, tGIT_, tONUN_, tISTE_ = A('F01@ve')+.06, A('F02@Öldürün'), A('F02@gitsin'), A('F02@onun'), A('F02@istediği')
tKEZ_, tTRU_, tISR_, tETT_, tANL_, tDED_, tSON3 = [A('F03@'+w) for w in ('Bu', 'Truvalılar', 'ısrar', 'etti', 'anlat', 'dediler', 'dediler$')]
HEV = (tISR_, tETT_, tANL_)
tCIK = tKEZ_-.30                                     # ipliğin ucu dudaktan çıkar; eller TUT anlarında yakalar
TUT = dict(cocuk=tTRU_-.02, kulah=tTRU_+.09, sakal=tTRU_+.19); BIRAK = {}      # BIRAK: gemi elin yanından geçerken (s_F1 doldurur)
SC = 2.35
# yz yüz, gv gövde, by boynun gövdedeki yeri, (x, y) boynun dünya yeri, q birim/levha birimi, sb başın oranı, ga/ba ayna, d gecikme, G ipliği tuttuğu yer, cek çekerken elin ve omzun gittiği yol
TR = dict(ar1=dict(yz='09', gv='l_kisi_09', by='l_kisi_09_bas', x=1545, y=505, q=1.95, sb=1.02, ga=1, ba=1, tz=1.3, d=.22), ar2=dict(yz='20', gv='l_kisi_20', by='l_kisi_20_bas', x=2010, y=440, q=1.9, sb=1.05, ga=0, ba=0, tz=5.1, d=.30),
          sakal=dict(yz='18', gv='l_kisi_18', by='l_kisi_18_bas', x=2172, y=655, q=2.6, sb=1., ga=1, ba=1, tz=.4, d=.16, G=(1828, 714), cek=((128, 6), (54, -4))),
          kulah=dict(yz='04', gv='sF1_kulah', by='l_kisi_07_bas', x=1790, y=606, q=2.9, sb=1., ga=0, ba=1, tz=2.1, d=.08, G=(1468, 718), cek=((122, 4), (48, -4))),
          cocuk=dict(yz='c1', gv='sF1_cocuk', by='x_kisi_01_bas', x=1436, y=1018, q=2.75, sb=1.12, ga=1, ba=1, tz=3.7, d=0., G=(1236, 722), cek=((88, 26), (40, 20))))
def cek(t, d=0.): return sum(O.vur(t, h+d, .15, .16, .10)-(io(g_(t, h+d+.25, .15)) if h != tANL_ else 0) for h in HEV)      # 0..1: asılma, sonra ele yeniden alma
def isik(t):
    """altının yüzlere vuruşu: dökülen masalın parıltısı, sonra ipliğin ışığı"""
    return (.10+.80*float(sg(t, tVE_+.45, tVE_+1.25))-.22*float(sg(t, tVE_+1.9, tVE_+3.2))+.42*float(sg(t, tCIK, tTRU_+.2)))*(1+.05*math.sin(t*6.9)+.04*math.sin(t*11.7+1))
def kar(a, b, u): return {k: a[k]+(b[k]-a[k])*u for k in a}
D_ = Y.DUZ; DINLE = {**D_, 'ac': .95, 'kas': .28, 'ic': .10, 'ag': .05}; MERAK = {**Y.IF['merak'], 'ag': .10}; IRKIL = {**Y.IF['irkil'], 'ag': .22}; ASIL = {**D_, 'ac': .62, 'mut': .10, 'kas': -.10, 'ic': -.30, 'ag': .30, 'gul': -.15}; HAYRAN = {**D_, 'ac': 1.22, 'kas': .85, 'ic': .25, 'ag': .26, 'gul': .12}
def ifade(t, ad):
    d = TR[ad]['d']; f = kar(DINLE, IRKIL, .85*O.zarf(t, tOLD_+.05+d*.6, .10, .42, .40)); f = kar(f, MERAK, float(sg(t, tISTE_-.05+d, tISTE_+.35+d))); c = kis(cek(t, d*.25)); f = kar(f, ASIL, .9*c*(t < tANL_+.1)); s = float(sg(t, tANL_+.42+d, tANL_+.75+d)); f = kar(f, HAYRAN, s)
    if tANL_-.03 < t < tSON3: f['ag'] = max(f['ag'], .95*P.soz_agzi(t-.03*d*4, 'F03')*(1-.6*s))
    return f
def kisi(K, kam, t, ad, hedef, g, a=1.):
    """tek kişi: gövde + baş, altın ışıkla. hedef: baktığı dünya noktası"""
    u = TR[ad]; X, Y_, z = kam; c = cek(t, u['d']*.25)*(t > tISR_-.3); d = u['d']; ileri = -26*float(sg(t, tISTE_-.1+d, tISTE_+.5+d)); sc = u.get('cek', ((0, 0), (34, 0)))[1]; tz = u['tz']; n = math.sin(t*1.9+tz)
    wx, wy = u['x']+ileri+sc[0]*c*1.15, u['y']+sc[1]*c+3*n+8*O.zarf(t, tCIK-.05+d, .16, .3, .3); x, y, qz = (wx-X)*z+960, (wy-Y_)*z+540, u['q']*z; f = ifade(t, ad); by_ = 60*u['q']; bx, by = kis((hedef[0]-wx)/520, -1.05, 1.05), kis((hedef[1]-(wy-by_))/420, -.8, 1.); bx += .06*gur(t, tz, .6); by += .05*gur(t, tz+3, .6)
    f['bx'], f['by'] = (-bx if u['ba'] else bx), by; kr = O.kirpma(t, tz, 2.7); f['ac'] *= 1-kr; r = -.03+.012*math.sin(t*.8+tz)+.055*c-.030*float(sg(t, tISTE_+d, tISTE_+.6+d)); b = Y.yuz(u['yz'], f, qz*S*u['sb']); gp = parca(u['gv']); m = parca(u['by']).mil; fx = -1 if u['ga'] else 1; k0 = (960., 540., 1.); gx, gy = x+(gp.mil[0]-m[0])*qz*fx, y+(gp.mil[1]-m[1])*qz+3*n; kk = O.omurga(gp, t, .012*c*fx, 0., 1.2, tz)
    return D.katman(K, lambda Q, ek: (koy(Q, gp, gx, gy, k0, sc=qz, ayna=bool(u['ga']), kukla=kk, **ek), koy(Q, b, x, y, k0, sc=qz*u['sb'], rot=r, ayna=bool(u['ba']), **ek)), g, x/1920, .45, a)
# ---------- kollar: iki kemikli; omuz gövdeyle gider, el ipliğe uzanır
def _kemik(ad): p = parca('sF1_kol_'+ad); j = p.j; f = lambda n: np.array(j[n])*SC; return p, f('bilek'), f('dirsek'), f('omuz')
def tut(t, ad):
    """elin yeri: (x, y, kalkış 0..1). Bırakınca geri iner"""
    u = TR[ad]; _, W_, D0, O0 = _kemik(ad); G = np.array(u['G'], float); S0 = G+O0; l1, l2 = np.hypot(*D0), np.hypot(*(O0-D0)); k = O.vur(t, TUT[ad], .27, 0, .07)*(1-io(g_(t, BIRAK.get(ad, 1e9), .34))); c = cek(t, u['d']*.25)*(t > tISR_-.3); ce, co = u['cek']; S1 = S0+np.array(co)*c; p0, p1, p2 = S1+(-30, l1+l2-10), S1+(-.95*l1, .72*l1), G+np.array(ce)*c; h = p0*(1-k)**2+2*p1*k*(1-k)+p2*k*k if k <= 1 else p2+(p2-p1)*(k-1)*2; return h[0]+3*math.sin(t*2.3+u['tz']), h[1]+3*math.sin(t*1.9+u['tz']), k, S1
def kollar(K, kam, t, g):
    Z_ = []
    for ad in ('sakal', 'kulah', 'cocuk'):
        hx, hy, k, S1 = tut(t, ad)
        if k < .03: continue
        p, W0, D0, O0 = _kemik(ad); G = np.array(TR[ad]['G'], float); l1, l2 = np.hypot(*D0), np.hypot(*(O0-D0)); s1, h = S1-G, np.array((hx, hy))-G; v = h-s1; L = kis(np.hypot(*v), abs(l1-l2)+2, l1+l2-1.); v = v/max(1e-6, np.hypot(*v)); h = s1+v*L; q = (l2*l2-l1*l1+L*L)/(2*L); yk = math.sqrt(max(0., l2*l2-q*q)); a0 = -O0; yan = 1 if a0[0]*(D0-O0)[1]-a0[1]*(D0-O0)[0] > 0 else -1; E1 = s1+v*q+np.array((-v[1], v[0]))*yk*yan
        ek = lambda e, w: w+(w-e)/max(1e-6, np.hypot(*(w-e)))*52; P0 = np.array([(0, 0), W0, D0, (D0+O0)/2, O0, ek(D0, np.zeros(2)), D0*.72])/SC; P1 = np.array([h, h+(E1-h)*(np.hypot(*W0)/l1), E1, (E1+s1)/2, s1, ek(E1, h), h+(E1-h)*.72])/SC; Z_.append((p, G, (P0, P1), min(1., k*5)))
    if Z_: D.katman(K, lambda Q, ek: [koy(Q, p, *G, kam, sc=SC, kukla=kk, a=a, **ek) for p, G, kk, a in Z_], g*1.06, .62, .62)
    return K
def uzama(t): x = g_(t, tCIK, .92); return 1-(1-x)**1.55 if x < 1 else 1.      # ipliğin görünen payı: hızlı çıkar (dudakta damla gibi asılı kalmasın), yavaşlayarak uzanır
def ip_noktalari(t, m, gergin, gemide=0., yy_=None):
    """altın iplik (dünya): m dudak; gergin 0..1: sarkık yoldan düz çizgiye; gemide 0..1: eller bırakır, iplik ufka uzanır (yy_: x -> y)"""
    s = lambda i, a=1.: a*(20*math.sin(t*2.5+i*1.1)+9*math.sin(t*4.1+i*2.3)); H_ = []
    for ad in ('cocuk', 'kulah', 'sakal'): hx, hy, k, _ = tut(t, ad); b = float(sg(k, .70, .98)); G = TR[ad]['G']; f = (G[0]+s(len(H_)+7, .5), G[1]-26+s(len(H_)+3)); H_.append((f[0]*(1-b)+hx*b, f[1]*(1-b)+hy*b))
    h0, h2 = H_[0], H_[2]; yol = [(m[0]-118, m[1]-34+s(0, .4)), (m[0]-112, 836+s(1, .5)), (680, 952+s(2)), (930, 872+s(3)), (1105, 768+s(4))]; n = len(yol); du = [(m[0]+(h0[0]-m[0])*(i+1)/(n+1), m[1]+(h0[1]-m[1])*(i+1)/(n+1)) for i in range(n)]; kuy = [(h2[0]+92, h2[1]+58+s(5)), (h2[0]+128+s(6), h2[1]+225)]; Q = [m]+[(a[0]*(1-gergin)+b[0]*gergin, a[1]*(1-gergin)+b[1]*gergin) for a, b in zip(yol, du)]+H_+kuy
    if gemide > 0: X_ = np.linspace(m[0], 2790, len(Q)); Y1 = yy_(X_); Y1 = Y1+(m[1]-Y1[0])*np.exp(-(X_-m[0])/170); Q = [(x*(1-gemide)+a*gemide, y*(1-gemide)+b*gemide) for (x, y), a, b in zip(Q, X_, Y1)]
    return Q
