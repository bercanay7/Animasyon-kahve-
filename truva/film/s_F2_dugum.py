"""F2'nin sonu (F13 "Ağlayan bir adamın ellerini kim çözmez?"): genç adamın ellerinden düşen ip atın boynuna düğümlenir.
  yer     kralın tacı otlara düşer, yanında yatan ip başını kaldırır, sürünüp gider
  boyun   düz kesme: atın başı ve boynu. İpin ucu çenenin ardından çıkar, ilmekten geçer, "çözmez"de sıkılır; at bize bakar. Son kare düğümdür"""
from motor import *
from zaman import A, Z
import sys, oyun as O, s_F2_ip as IP
from at import SAG, SOL, BIZ, AYAK
from at_goz import at_yuz, MIL
from at_kapak import kapak
tAY, tAD, tE2, tKM, tCM = A('F13'), A('F13@adamın'), A('F13@ellerini'), A('F13@kim'), A('F13@çözmez'); tSN = Z['SAHNE']['G']; f32 = np.float32
tTAC = tAY-.12                                        # taç otlara değer
tKA = tAY+.34                                         # ip kaçar
tBO = tE2-.03                                         # boyna kesme
tSI_ = tCM+.42                                        # düğüm sıkılır
s_ = lambda t, a, b: float(sg(t, a, b))
# ---------- 1. yer
C0 = np.array((1262., 2752.)); BOY_ = 640.
YOL = [(-150, -46), (-112, 8), (-40, 34), (34, 22), (62, -22), (18, -54), (-58, -44), (-84, 6), (-36, 56), (52, 62), (124, 30), (176, -8), (240, 6), (302, 40), (372, 12), (440, -22), (520, 6), (604, 34), (700, 8), (800, -20), (920, 10), (1040, 0)]
@functools.lru_cache(1)
def iz(): Q = egri([C0+p for p in np.array(YOL, float)], 900); return Q, np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]
def kam_yer(t):
    x, y, z = yol(t, [(tTAC-.3, (1184, 2706, 3.16)), (tKA+.10, (1190, 2708, 3.28), serbest(lambda u: u)), (tBO+.1, (1214, 2710, 3.30), serbest(lambda u: u*u))]); a, b = el(t, 2., 5); q = O.sars(t, [(tTAC, 7.)]); return x+(a+q[0])/z, y+(b+q[1])/z, z
def dil(K, kam, p, d, t, w):                          # ipin ucundaki iki lif: çatal dil
    F, E = K; X, Y_, z = kam; n = np.array((-d[1], d[0])); ac = .5+.5*math.sin(t*23); u = np.linspace(0, 1, 8)[:, None]
    for q in (-1, 1): R = p+d*u*w*(1.5+.7*ac)+n*q*u**1.6*w*(.55+.35*ac); cizgi(F, np.stack([(R[:, 0]-X)*z*S+W/2, (R[:, 1]-Y_)*z*S+H/2], 1), max(1., w*.17*z*S), (.24, .46, .62), 1, uc=(1, .3))
def tac(K, kam, t):
    """düşer, bir kez seker, yana yatar"""
    u = t-tTAC; g = 2600.; y = -.5*g*max(0, -u)**2 if u < 0 else -(lambda v: max(0, 205*v-.5*2700*v*v))(u) if u < .152 else -(lambda v: max(0, 62*v-.5*2700*v*v))(u-.152) if u < .20 else 0.; r = -.13+(.9*u*2.2 if u < 0 else .20*math.exp(-7*u)*math.sin(26*u)); x, y = 1098+(34*u if u < 0 else 0), 2660+y; h = kis(-(y-2660)/60)
    for ad in ('sF2_tac_ark', 'sF2_tac_on'): koy(K, ad, x, y, kam, sc=1.12, rot=r, golge=.62-.3*h, gx=4+10*h, gy=9+46*h, gb=5+12*h)
def yer(t):
    k = kam_yer(t); K = levha('levha_zg').ciz(k); F, E = K; F *= .92; Q, L = iz(); g = BOY_+(-14*s_(t, tKA-.14, tKA)*(1-s_(t, tKA, tKA+.10))+1150*kis((t-tKA)/.80)**1.7 if t > tKA-.14 else 0.); kuy = max(0., g-BOY_-40*s_(g, BOY_, BOY_+300)); w = 10.4
    def parca_(a, b, n=130): s = np.linspace(a, b, n); return s, np.stack([np.interp(s, L, Q[:, 0]), np.interp(s, L, Q[:, 1])], 1)
    kl = s_(t, tTAC+.10, tTAC+.42)*(1-s_(t, tKA+.02, tKA+.22)); irk = O.zarf(t, tTAC, .04, .02, .16)
    for i, (a, b) in enumerate(((0, .36), (.33, .70), (.67, 1.))):
        s, C = parca_(kuy+(g-kuy)*a, kuy+(g-kuy)*b); up = kl*np.clip((s-(g-104))/104, 0, 1); kr = 3.2*np.sin(s/34.-t*9)*s_(t, tKA-.05, tKA+.2); C = C+np.stack([up**1.4*(-30+30*math.sin((t-tTAC)*7.)), -up**1.5*92+kr-3*irk], 1)      # başını kaldırır, taca bakar
        IP.ip(K, k, C, w, hazir=True, golge=.58, gx=4+(6 if i == 2 else 0)*kl, gy=8+(26 if i == 2 else 0)*kl, gb=5+(6 if i == 2 else 0)*kl, kay=-g/1.5)
        if i == 0: v = C[0]-C[7]; lif(K, k, C[0], v/max(1e-6, np.hypot(*v)), w)
        if i == 2: d = C[-1]-C[-6]; dil(K, k, C[-1], d/max(1e-6, np.hypot(*d)), t, w)
    tac(K, k, t); F = isikla(K, t, -.25, -.55, guc=.80, altin=.95, cam=.45)[0]; return parla(F, .84, 16, .34)
# ---------- 2. boyun
KD = np.array((1606., 2656.)); IW = 14.2                # düğümün yeri, ipin kalınlığı
def kam_b(t):
    x, y, z = yol(t, [(tBO-.05, (1684, 2456, 1.48)), (tSI_, (1672, 2462, 1.56), serbest(io)), (tSN+.1, (1660, 2468, 1.64), serbest(lambda u: u))]); a, b = el(t, 1.8, 13); q = O.sars(t, [(tSI_+.02, 13.)]); return x+(a+q[0])/z, y+(b+q[1])/z, z
def ilmek(f, yon):                                    # camadan düğümünün yarısı (yerel birim): iç ayak, dışa geçiş, dönüş, iç ayak
    a, b, r = 6.9*f**.9, 17.8*f, 25*f; e = r+15; L = [(-e, -a), (-.62*e, -a*1.05), (0, -.62*(a+b)), (12*f, -b*.98), (r*.86, -b*.72), (r, 0), (r*.86, b*.72), (12*f, b*.98), (0, .62*(a+b)), (-.62*e, a*1.05), (-e, a)]; return [(x*yon, y) for x, y in L]
def yollar(t):
    """(sol ip, sağ ip): kırmızı soldan gelir, kısa kuyruk bırakır; öteki çenenin ardından gelir, ucu kareden çıkar"""
    u = s_(t, tBO+.20, tSI_-.10)*.72+.28*cik(kis((t-tSI_+.05)/.09)); f = 2.5+(1.20-2.5)*u; o = 1.8*math.exp(-9*max(0, t-tSI_))*math.sin(40*max(0, t-tSI_)) if t > tSI_ else 0.; K_ = KD+(0, 20*(1-u)+o); dl = (1-u)*5*math.sin(t*8.)
    sol = [(1481, 2566), (1478, 2588), (1487, 2612), (1520-26*(1-u), 2637-4*(1-u))]+[tuple(K_+p) for p in ilmek(f, 1)]+[tuple(K_+(-60*f**.6, 13+8*(1-u)+dl*.4)), tuple(K_+(-78*f**.5, 34+dl)), tuple(K_+(-84*f**.4, 62+dl*1.6))]
    ger = cik(kis((t-tSI_+.03)/.10)); gv = lambda a, b: (a[0]+(b[0]-a[0])*ger, a[1]+(b[1]-a[1])*ger)
    sag = [(1806, 2560), (1786, 2590), (1748+16*(1-u), 2616-10*(1-u)), (1702+34*(1-u), 2638-10*(1-u))]+[tuple(K_+p) for p in ilmek(f, -1)]+[gv(tuple(K_+(70*f**.6, 26)), (KD[0]+80, KD[1]+22)), gv((1742, 2740), (1770, 2752)), gv((1800, 2850), (1900, 2834)), gv((1930, 2930), (2060, 2928)), gv((2100, 2990), (2240, 3030))]; return egri(sol, 420), egri(sag, 520), u
def lif(K, kam, p, d, w, n=6, t=3):                    # kopuk uç: yelpaze gibi açılan lifler
    F, E = K; X, Y_, z = kam; r = np.random.default_rng(t); a0 = math.atan2(d[1], d[0]); u = np.linspace(0, 1, 9)[:, None]
    for i in range(n):
        q = (i/(n-1)-.5)*1.25; b = w*r.uniform(.8, 1.35); D = np.array((math.cos(a0+q*.8), math.sin(a0+q*.8))); M_ = np.array((-D[1], D[0])); R = p-d*w*.25+np.array((-d[1], d[0]))*q*w*.62+D*u*b+M_*u**2*b*r.uniform(-.25, .25); G = np.stack([(R[:, 0]-X)*z*S+W/2, (R[:, 1]-Y_)*z*S+H/2], 1); cizgi(F, G, max(1., w*.30*z*S), (.03, .04, .05), .9, uc=(1, .5)); cizgi(F, G, max(.8, w*.17*z*S), tuple(np.array((.26, .50, .66))*r.uniform(.75, 1.15)), 1, uc=(1, .4))
def dogan(K, kam, t):                                 # boynun arkasından geçen yay (attan önce çizilir)
    IP.ip(K, kam, [(1481, 2566), (1483, 2546), (1504, 2522), (1600, 2500), (1740, 2515), (1806, 2560)], IW, golge=.3)
def sar(K, kam, t):
    so, sa, u = yollar(t); s1 = kis((t-tBO+.10)/.66)**.9; L = np.r_[0, np.cumsum(np.hypot(*np.diff(sa, axis=0).T))]; n = len(so); kw = dict(hazir=True, golge=.62, gx=3, gy=8, gb=5); ks = -120*s_(t, tBO, tSI_)
    def kes(Q, a, b): d = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; return a, b, d
    IP.ip(K, kam, so, IW, kay=ks*.3, **kw); IP.ip(K, kam, sa, IW, s1=max(.03, s1), kay=ks, **kw)
    r = np.nonzero(so[:, 0] > KD[0]+2)[0]                # sol ilmeğin dönüşü sağ ipin ayaklarının üstünde
    if len(r) > 6 and s1 > .30: Ls = np.r_[0, np.cumsum(np.hypot(*np.diff(so, axis=0).T))]; IP.ip(K, kam, so, IW, s0=Ls[r[0]]/Ls[-1], s1=Ls[r[-1]]/Ls[-1], kay=ks*.3, hazir=True, golge=.5, gx=2, gy=5, gb=4)
    v = so[-1]-so[-8]; lif(K, kam, so[-1], v/max(1e-6, np.hypot(*v)), IW)
    if s1 < 1: i = int(np.searchsorted(L, s1*L[-1])); i = min(max(i, 6), len(sa)-1); d = sa[i]-sa[i-5]; dil(K, kam, sa[i], d/max(1e-6, np.hypot(*d)), t, IW)
def boyun(t):
    k = kam_b(t); K = levha('levha_zg').ciz(k); F, E = K; F *= .80; dogan(K, k, t); v = O.vur(t, tSI_, .16, 0., .10) if t > tSI_-.01 else 0.; bas = .035*math.sin(t*1.1+.6)*(1-v)-.055*v+.03*O.zarf(t, tSI_, .05, .02, .3); bas = bas if abs(bas) > 1e-3 else 1e-3
    bk = tuple(p+(q-p)*O.vur(t, tSI_+.10, .18, 0, .05) if t > tSI_+.09 else p for p, q in zip((-1., .9), BIZ)); kp = max(O.zarf(t, tSI_+.02, .06, .03, .10), .10)
    koy(K, 'l_at_govde', *AYAK, k, golge=0.); koy(K, 'l_at_boyun', *MIL, k); sar(K, k, t); at_yuz(K, k, bk, kp, *MIL, 1., bas); kapak(K, k, 0., *AYAK, t=t); F = isikla(K, t, -.35, -.5, guc=.80, altin=.95, cam=.45)[0]; return parla(F, .86, 16, .30)
def kare_d(t): return yer(t) if t < tBO else boyun(t)
if __name__ == '__main__':
    from s_F2_bak import yaz, O_
    a = sys.argv[1:]; yaz([(v, bitir(kare_d(float(v)), int(float(v)*30))) for v in a[3:]], O_+a[0], int(a[1]), int(a[2])); print('tTAC tKA tBO tSI tSN', tTAC, tKA, tBO, tSI_, tSN)
