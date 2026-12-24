"""I ve J sahnelerinin kendi parçaları (hepsi kodla çizilir, 164v'nin boyacısıyla boyanır): en küçük çocuk, başına büyük gelen çelenk, eşik taşı, iç duvar.
  python s_I_parca.py AD ...   -> ../parca/sI_*.png/.json      python s_I_parca.py liste
Çocuk birimi: ayak (0,0), yukarı eksi; boyu ~200. 164v kalabalığının yanına sc=1 konur (genç kızlar ~350)."""
import sys, numpy as np, cv2, math
import kass_yuz as KY, kass_kes as KS, kass_cizim as KC
from motor import egri
E_ = lambda P, n=90: egri(np.array(P, float), n)
import s_I_cocuk      # çocuğun yüzünü KY'ye tanıtır
KESIK = {}
def kes(ad, mil, ek, kutu, **k): KESIK[ad] = dict(fig=[], mil=mil, ek=ek, kutu=kutu, **k)
# ---------------------------------------------------------------- en küçük çocuk
def bacak(C, no, P, w, ayak, yn=1):
    B = KC.boru(P, w, 50, .1); C.dolu(f'bacak{no}', 'ten', B, 1.2); x, y = ayak
    F = np.array([(-6, -7), (-7.5, -2), (-6, .8), (2, 1.6), (12, 1.8), (17.5, .6), (17, -2.4), (11, -4.6), (5.5, -7.4), (4, -10)])*(yn, 1)+(x, y); F = egri(np.vstack([F, F[:1]]), 60); C.dolu(f'ayak{no}', 'ten', F, 1.15)
    for i in range(3): C.firca([(x+yn*(16-i*2.6), y-1.6+i*-.5), (x+yn*(13.4-i*2.6), y-1.9-i*.4)], [.8, .4], (.9, .2), n=8)
    C.firca([(x-yn*5, y-5), (x-yn*3, y-7)], .6, (.4, .4), n=8); k = np.array(P[1]); C.firca([k+(-3.5*yn, -1), k+(0, 1.4), k+(3.6*yn, -.4)], [.3, .8, .3], (.1, .1), n=16); a, b = np.array(P[1]), np.array(P[2])
    for u in (.25, .42, .58, .74): q = a+(b-a)*u+(w[1]*.40*(1-u*.35)*yn, 0); C.firca([q, q+(-3.2*yn, 1.6)], [.75, .3], (.9, .1), n=10)
def govde(C, adim=0., sinif='turkuaz', tohum=21, uc=(1, -53, 29), yaka='altin'):
    bacak(C, 0, [(-9, -66), (-11-adim*4, -36), (-12-adim*9, -7)], [18, 13.5, 8.6], (-12-adim*9, -1.5)); bacak(C, 1, [(10, -66), (12+adim*4, -35), (12+adim*8, -6)], [18, 13.5, 8.6], (12+adim*8, 0.))
    C.beden(sinif, (-19, -128, 19, -127), (0, -94, 16.5), uc, 6, tohum, boyun=(1, -128, 7.6, 14), ayak=False, bant=4.4, yaka=yaka, altin=1.7)
kes('sI_c_govde', (0, 0), govde, (-62, -152, 62, 14), olcek=8, delik=300)
kes('sI_c_govde2', (0, 0), lambda C: govde(C, 1.), (-62, -152, 62, 14), olcek=8, delik=300)      # adım atmış
RENK = dict(bor=dict(sinif='bordo', tohum=4), sar=dict(sinif='kahve', tohum=9, uc=(1, -30, 33)), lac=dict(sinif='lacivert', tohum=15))      # öteki çocuklar: bordo oğlan, uzun etekli hardal kız, lacivert oğlan
for q, r_ in RENK.items():
    for i in (0, 1): kes(f'sI_c_govde{"2" if i else ""}_{q}', (0, 0), lambda C, i=i, r_=r_: govde(C, float(i), **r_), (-62, -152, 62, 14), olcek=8, delik=300)
def _bukle(cx, cy, rx, ry, a0, a1, n, gen=.075, tohum=1, adim=9):
    """kıvırcık saçın dış çizgisi: birbirine yaslanan yuvarlak lüleler"""
    r = np.random.default_rng(tohum); o = []; A_ = np.linspace(a0, a1, n+1)+np.r_[0, r.uniform(-.25, .25, n-1)*(a1-a0)/n, 0]
    for i in range(n):
        b = gen*r.uniform(.75, 1.3)
        for v in np.linspace(0, 1, adim, endpoint=False): a = A_[i]+(A_[i+1]-A_[i])*v; k = 1+b*math.sin(math.pi*v)**.75; o.append((cx+rx*k*math.cos(a), cy+ry*k*math.sin(a)))
    return np.array(o)
YUZ = [(-18.6, -166), (-19, -158), (-19.0, -151), (-16.6, -143.6), (-10.6, -137), (-2.0, -132.6), (5.4, -131.8), (13, -134.6), (19.2, -141), (22.2, -148), (22.4, -154), (22.6, -160), (23, -167), (18, -180), (2, -185), (-12, -180), (-18.6, -166)]
KULAK = [(-18.4, -160.4), (-21.6, -162.6), (-25.4, -160.4), (-26.2, -155), (-24.2, -150), (-20.8, -147.4), (-18, -149), (-18.4, -160.4)]
def lule(C, x, y, r, yon=1, a0=0., w=1.):      # tek lüle: içe kıvrılan çizgi
    a = np.linspace(a0, a0+yon*4.6, 26); k = r*(1-.72*np.linspace(0, 1, 26)); C.firca(np.stack([x+k*np.cos(a), y+k*np.sin(a)], 1)[::3], [w*.5, w, w*.8, w*.35], (.3, .1), n=50)
def bas(C, SARI=(.92, 1.20, 1.34)):
    SARI = list(SARI); alt = np.array([(24, -138), (14, -133.5), (-4, -132), (-17, -134.5)]); H_ = _bukle(2, -166, 28.6, 29, math.pi*.82, math.pi*2.18, 13, .085, 4); C.dolu('sc_arka', 'sac', np.vstack([H_, alt]), 1.35, ton=SARI)
    for x, y, r, d, a in ((-26, -146, 4.6, 1, 2.6), (-27.6, -159, 5, 1, 3.), (27.4, -146, 4.4, -1, .4), (29, -159, 4.8, -1, .2), (28.6, -172, 5, -1, 0), (-26.4, -173, 5, 1, 3.2)): lule(C, x, y, r, d, a, 1.05)
    C.dolu('sc_yuz', 'ten', E_(YUZ, 170), 1.15)
    C.dolu('sc_kulak', 'ten', E_(KULAK, 60), 1.1); C.firca(E_([(-19.8, -158.4), (-23, -159.4), (-24, -154.6), (-21.4, -150.6)], 30), .7, (.3, .2), n=30); C.firca(E_([(-20, -155), (-21.8, -154.8), (-21.2, -152.4)], 20), .55, (.3, .2), n=16)
    ust = _bukle(2, -167, 28.4, 28.4, math.pi*1.02, math.pi*1.98, 9, .085, 7); on = np.array([(25.4, -160), (22.4, -165.4), (18.6, -164.8), (16.6, -169.6), (12, -167.4), (8.6, -171.4), (3.4, -168.6), (-.6, -172), (-5.4, -168), (-9.6, -170.4), (-13, -165.4), (-17.6, -165.6), (-19.6, -159.4), (-22.6, -160.6)]); C.dolu('sc_kakul', 'sac', np.vstack([ust, E_(on, 90)]), 1.3, ton=SARI)
    for x, y, r, d, a in ((-19, -166, 5.6, 1, 2.8), (-11, -174, 6.4, 1, 3.4), (-14, -185, 6.2, 1, 3.4), (-1, -178, 6.4, -1, 5.4), (0, -190, 6, 1, 3.6), (10, -176, 6.4, -1, 5.8), (13, -188, 6.2, -1, 5.6), (20, -171, 5.8, -1, 6.0), (23, -181, 5.4, -1, 5.8)): lule(C, x, y, r, d, a, 1.1)
kes('sI_c_bas', (1, -130), bas, (-48, -216, 48, -112), olcek=12, kontur=1.1, delik=500, ada=80, yuz=['sc'], yuz_pay=24)
def tel(C, P, w=1.): C.firca(E_(P, 40), [w*.4, w, w*.8, w*.3], (.2, .1), n=60)
def bas_kiz(C, T_=(.62, .60, .66)):
    """ortadan ayrılmış uzun koyu saçlı kız: saç omuzda biter, iki yanda örgü bağı"""
    T_ = list(T_); D_ = E_([(-23, -160), (-28, -148), (-31, -132), (-30, -117), (-22, -113), (-12, -118), (14, -118), (26, -113), (33, -118), (33, -134), (29, -150), (28, -166), (24, -184), (12, -195), (0, -197), (-13, -194), (-23, -182), (-26, -170), (-23, -160)], 170); C.dolu('sc_arka', 'sac', D_, 1.35, ton=T_); [tel(C, L) for L in ([(-24, -156), (-27, -140), (-25, -120)], [(-20, -146), (-22, -132), (-18, -118)], [(27, -156), (29, -140), (28, -120)], [(23, -146), (24, -132), (20, -118)])]
    C.dolu('sc_yuz', 'ten', E_(YUZ, 170), 1.15); C.dolu('sc_kakul', 'sac', np.vstack([E_([(-24, -152), (-26.6, -166), (-23, -183), (-12, -194), (2, -197.4), (15, -194), (25, -183), (28.6, -168), (27, -153)], 90), E_([(23.4, -156), (21, -166), (13, -174), (4.4, -179.6), (2.4, -180), (-5, -176), (-13, -168.6), (-18.6, -158), (-20, -150)], 70)]), 1.3, ton=T_)
    for L in ([(3.4, -196.4), (3.2, -188), (3.0, -180.4)], [(0, -195), (-9, -186), (-17, -172), (-21.6, -156)], [(-6, -194), (-16, -184), (-22, -170), (-24, -158)], [(7, -195), (15, -186), (22, -173), (25, -158)], [(1, -186), (-7, -179.4), (-14, -170), (-19.4, -157)], [(5, -186), (12, -180), (19, -170), (23.4, -160)]): tel(C, L, 1.1)
kes('sI_c_bas_k', (1, -130), bas_kiz, (-48, -216, 48, -104), olcek=12, kontur=1.1, delik=500, ada=80, yuz=['sc'], yuz_pay=24)
def bas_oglan(C, T_=(.80, .84, .92)):
    """kısa düz kâküllü, kırmızı takkeli oğlan"""
    T_ = list(T_); C.dolu('sc_arka', 'sac', E_([(-22, -140), (-26.6, -150), (-27, -166), (-22, -184), (2, -192), (24, -184), (29, -166), (28, -150), (23, -140), (12, -135), (-12, -136), (-22, -140)], 130), 1.35, ton=T_); C.dolu('sc_yuz', 'ten', E_(YUZ, 170), 1.15); C.dolu('sc_kulak', 'ten', E_(KULAK, 60), 1.1); C.firca(E_([(-20, -155), (-21.8, -154.8), (-21.2, -152.4)], 20), .55, (.3, .2), n=16)
    C.dolu('sc_kakul', 'sac', np.vstack([E_([(-23, -158), (-26, -168), (-20, -184), (2, -190), (22, -184), (28, -168), (25, -156)], 80), E_([(22.6, -160), (20, -166.6), (12, -167.8), (4, -168.6), (-6, -167.6), (-14, -166), (-19, -158)], 60)]), 1.25, ton=T_)
    for x in np.arange(-21, 25, 3.6): tel(C, [(x*.86+1, -184), (x*.98, -175), (x+.4*math.sin(x), -167.4+abs(x-2)*.12)], 1.)
    C.dolu('takke', 'bordo', E_([(-25, -176), (-22, -190), (-10, -200), (4, -202.6), (17, -199), (25, -189), (28, -176), (16, -181.6), (2, -183.4), (-12, -181.6), (-25, -176)], 120), 1.35); C.kivrim([(4, -201), (6, -192), (6, -184.6)], .9, 1, 5, 2.2); C.kivrim([(-9, -198), (-12, -190), (-12, -183)], .9, -1, 4, 2.2); C.dolu('takke_b', 'altin', E_([(-26, -174.6), (-12, -180), (2, -181.8), (16, -180), (29, -174.6), (28.4, -178.4), (16, -184), (2, -186), (-12, -184), (-25.6, -178.6), (-26, -174.6)], 90), 1.)
kes('sI_c_bas_o', (1, -130), bas_oglan, (-48, -216, 48, -112), olcek=12, kontur=1.1, delik=500, ada=80, yuz=['sc'], yuz_pay=24)
# kollar: omuz (0,0), +x yönünde uzanır; dirsek 30, bilek 53, parmak ucu ~70
def kol(C, el, sinif='turkuaz'):
    f = KC.boru([(4, 0), (30, .6), (54, 0)], [12.5, 11, 7.6], 50, .1); C.dolu('onkol', 'ten', f, 1.15)
    for u in (.35, .5, .66, .8): x = 6+48*u; C.firca([(x, 4.6-u*1.4), (x-2.6, 2.2-u*.8)], [.7, .3], (.9, .1), n=10)
    if el == 'tut': C.el_('el', 53, 0, 0, 17., -1, True)
    elif el == 'avuc': C.el_('el', 53, 0, 0, 17., -1)
    else:      # işaret parmağı uzanmış
        C.dolu('bp', 'ten', KC.boru([(55, -2), (60, -6.4), (64.6, -6.6)], [4.6, 4.2, 3.2]), 1.0); C.dolu('isaret', 'ten', KC.boru([(59, -2.2), (67, -2.8), (75.6, -3.0)], [4.7, 4.3, 3.4]), 1.05)
        P = egri(np.array([(52.4, -3.4), (57, -4.6), (62, -4.6), (65.6, -1.6), (66.4, 1.6), (65, 5), (60, 6), (55, 4.4), (52.4, 3.2), (52.4, -3.4)], float), 60); C.dolu('el', 'ten', P, 1.05); [C.firca([(61, v), (65, v-.4), (66.6, v+.4)], [.3, .8, .8], (.2, .7), n=14) for v in (-.6, 2.2)]
        C.firca([(75.2, -4), (76.2, -3), (75.4, -2)], .45, (.4, .4), n=10)
    S = E_([(-9, -4), (-6, -9.6), (4, -11.4), (16, -11.6), (25, -13), (27, -4), (26.4, 6), (23, 12.6), (12, 10.6), (2, 9.8), (-7, 8), (-9.4, 2), (-9, -4)], 100); C.dolu('yen', sinif, S, 1.25, altin=1.7)
    C.kivrim([(-2, -4), (10, -5), (23, -7)], .9, 1, 5, 2.2); C.kivrim([(-3, 4), (10, 4.4), (23, 5.6)], .9, 1, 4.6, 2.2); K_ = E_([(22.4, -13), (25.4, -13.4), (28, -4), (27.4, 6.6), (24, 13.2), (21, 12.4), (24, 5.6), (24.6, -4), (22.4, -13)], 60); C.dolu('yen_k', 'altin', K_, .95)
for a in ('dokun', 'tut', 'avuc'):
    kes(f'sI_c_kol_{a}', (0, 0), lambda C, a=a: kol(C, a), (-22, -26, 88, 26), olcek=12, kontur=1.05, delik=200, ada=60)
    for q, r_ in RENK.items(): kes(f'sI_c_kol_{a}_{q}', (0, 0), lambda C, a=a, r_=r_: kol(C, a, r_['sinif']), (-22, -26, 88, 26), olcek=12, kontur=1.05, delik=200, ada=60)
# başına büyük gelen çelenk: ön yay alından, arka yay enseden geçer; mil halkanın ortası
import kass_kesikler as KK
def tac(C, on): KK._yapraklar(C, [(35*math.cos(a), 10.5*math.sin(a)) for a in np.linspace(math.pi*1.02, -math.pi*.02, 9)] if on else [(34*math.cos(a), -10.5*math.sin(a)) for a in np.linspace(math.pi*.97, math.pi*.03, 9)], 4.8, 11.5, 5.6, 11 if on else 12)
kes('sI_tac_on', (0, 0), lambda C: tac(C, True), (-56, -34, 56, 40), olcek=10, delik=40)
kes('sI_tac_ard', (0, 0), lambda C: tac(C, False), (-56, -40, 56, 34), olcek=10, delik=40)
# ---------------------------------------------------------------- ipi tutan yumruk (büyük çocuklar için) ve yen ucu
def yumruk(C): C.el_('el', -8, 0, 0, 22., -1, True)
kes('sI_yumruk', (4, 0), yumruk, (-24, -22, 24, 22), olcek=12, kontur=1.05, delik=60, ada=40)
# ---------------------------------------------------------------- eşik taşı: gediğin ağzında, tekerleğin çarptığı basamak (164v dünya birimi)
def esik(C):
    """üç dört iri, aşınmış taş: üstü açık altın, alnı koyu tuğla"""
    a, b = np.array((688., 734.)), np.array((424., 1008.)); r = C.r; p = lambda u: a+(b-a)*u+np.array((3.0*math.sin(u*9), 1.6*math.sin(u*7+1))); W_ = lambda u: np.array((30+26*u, 9+9*u)); H_ = lambda u: np.array((0., 11.+10*u)); K_ = [0., .19, .40, .66, 1.]
    U = np.linspace(0, 1, 40); on = np.vstack([[p(u)-H_(u) for u in U], [p(u) for u in U[::-1]]]); ust = np.vstack([[p(u)-H_(u) for u in U], [p(u)-H_(u)+W_(u) for u in U[::-1]]]); C.dolu('golge', 'koyu', np.vstack([[p(u)+(0, -2) for u in U], [p(u)+W_(u)*(1.10, 1.0)+(0, 2) for u in U[::-1]]]),   .8, ton=[.5, .6, .5], altin=.01); C.dolu('ust', 'altin', ust, 1.6, ton=[.74, .78, .84]); C.dolu('on', 'tugla', on, 1.6, ton=[.95, .85, .88])
    for q in K_[1:-1]: m = p(q)-H_(q); C.firca([m+H_(q), m, m+W_(q)*.5+(1.5, .6), m+W_(q)], [1.3, 1.7, 1.2, 1.0], (.8, .8), n=30)
    for _ in range(26): u = r.uniform(.02, .95); v = r.uniform(.12, .85); L = r.uniform(.03, .07); m = p(u)-H_(u)+W_(u)*v; n = p(u+L)-H_(u+L)+W_(u+L)*v; C.firca([m, (m+n)/2+(r.uniform(-1, 1), .5), n], [.3, .85, .3], (.1, .1), n=16)
    for _ in range(54): u = r.uniform(.01, .98); m = p(u)-H_(u)*r.uniform(.45, .8); C.firca([m, m+H_(u)*.34+(1.2, 0)], .8, (.5, .2), n=8)
    for u, v in ((.10, .9), (.31, .1), (.55, .92), (.82, .08), (.90, .7)): m = p(u)-H_(u)+W_(u)*v; C.firca([m, m+(3, 2), m+(2, 5)], [1.2, .9, .4], (.7, .1), n=12)
kes('sI_esik', (565, 865), esik, (408, 700, 748, 1040), olcek=6, delik=60)
if __name__ == '__main__':
    if sys.argv[1] == 'liste': print(*KESIK)
    else:
        KS.KESIK.update(KESIK)
        for a in sys.argv[1:]: KS.yap(a)
