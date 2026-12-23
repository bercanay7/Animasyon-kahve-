"""I ve J sahnelerinin kendi parçaları (hepsi kodla çizilir, 164v'nin boyacısıyla boyanır): en küçük çocuk, başına büyük gelen çelenk, eşik taşı, iç duvar.
  python s_I_parca.py AD ...   -> ../parca/sI_*.png/.json      python s_I_parca.py liste
Çocuk birimi: ayak (0,0), yukarı eksi; boyu ~200. 164v kalabalığının yanına sc=1 konur (genç kızlar ~350)."""
import sys, numpy as np, cv2, math
import kass_yuz as KY, kass_kes as KS, kass_cizim as KC
from motor import egri
E_ = lambda P, n=90: egri(np.array(P, float), n)
KY.Y['sc'] = dict(b=['sc_yuz'], u=((-4.4, -157.6), (12.8, -156.0), (7.6, -148.6), (4.6, -142.8)), bak=(.1, .1), en=1.30)
KESIK = {}
def kes(ad, mil, ek, kutu, **k): KESIK[ad] = dict(fig=[], mil=mil, ek=ek, kutu=kutu, **k)
# ---------------------------------------------------------------- en küçük çocuk
def bacak(C, no, P, w, ayak, yn=1):
    B = KC.boru(P, w, 50, .1); C.dolu(f'bacak{no}', 'ten', B, 1.2); x, y = ayak
    F = np.array([(-6, -7), (-7.5, -2), (-6, .8), (2, 1.6), (12, 1.8), (17.5, .6), (17, -2.4), (11, -4.6), (5.5, -7.4), (4, -10)])*(yn, 1)+(x, y); F = egri(np.vstack([F, F[:1]]), 60); C.dolu(f'ayak{no}', 'ten', F, 1.15)
    for i in range(3): C.firca([(x+yn*(16-i*2.6), y-1.6+i*-.5), (x+yn*(13.4-i*2.6), y-1.9-i*.4)], [.8, .4], (.9, .2), n=8)
    C.firca([(x-yn*5, y-5), (x-yn*3, y-7)], .6, (.4, .4), n=8); k = np.array(P[1]); C.firca([k+(-3.5*yn, -1), k+(0, 1.4), k+(3.6*yn, -.4)], [.3, .8, .3], (.1, .1), n=16); a, b = np.array(P[1]), np.array(P[2])
    for u in (.25, .42, .58, .74): q = a+(b-a)*u+(w[1]*.40*(1-u*.35)*yn, 0); C.firca([q, q+(-3.2*yn, 1.6)], [.75, .3], (.9, .1), n=10)
def govde(C, adim=0.):
    bacak(C, 0, [(-9, -66), (-11-adim*4, -36), (-12-adim*9, -7)], [18, 13.5, 8.6], (-12-adim*9, -1.5)); bacak(C, 1, [(10, -66), (12+adim*4, -35), (12+adim*8, -6)], [18, 13.5, 8.6], (12+adim*8, 0.))
    C.beden('turkuaz', (-19, -128, 19, -127), (0, -94, 16.5), (1, -53, 29), 6, 21, boyun=(1, -128, 7.6, 14), ayak=False, bant=4.4, yaka='altin')
kes('sI_c_govde', (0, 0), govde, (-62, -152, 62, 14), olcek=8, delik=300)
kes('sI_c_govde2', (0, 0), lambda C: govde(C, 1.), (-62, -152, 62, 14), olcek=8, delik=300)      # adım atmış
SAC_ARKA = [(-27, -170), (-22, -188), (-6, -197), (12, -196), (26, -186), (30, -170), (29, -152), (24, -139), (14, -132), (-6, -131), (-20, -134), (-28, -146), (-29, -158), (-27, -170)]
YUZ = [(-17.5, -166), (-17.8, -156), (-16.5, -147), (-11, -139.4), (-2, -134.6), (6, -133.6), (13, -136.4), (19.4, -142), (22.6, -149), (22.2, -156), (21.4, -162), (22, -168), (18, -180), (2, -185), (-12, -180), (-17.5, -166)]
KAKUL = [(-20, -160), (-22.5, -172), (-16, -186), (-2, -193), (13, -191.6), (24, -182), (27, -168), (25.4, -158), (22.8, -161), (21, -168), (16, -171.6), (12.6, -168.6), (8, -172.4), (3, -169), (-1.6, -172.6), (-7, -168.4), (-11.4, -170), (-15, -163), (-17.4, -155), (-20, -160)]
KULAK = [(-17.6, -161.6), (-21, -163.6), (-24.4, -161), (-24.6, -156), (-22.6, -151.6), (-19.6, -149.4), (-17, -151), (-17.6, -161.6)]
def tel(C, L, w=1.0): [C.firca(E_(P, 40)[::4], [w*.3, w, w*.8, w*.3], (.2, .1), n=60) for P in L]
def bas(C):
    C.dolu('sc_arka', 'sac', E_(SAC_ARKA, 140), 1.35, ton=[.94, 1.12, 1.22])
    tel(C, [[(-23, -168), (-26, -156), (-24, -143)], [(-20, -158), (-22, -147), (-17, -137)], [(25, -170), (27.5, -158), (24, -144)], [(23, -160), (24, -150), (19, -139)], [(-14, -140), (-8, -135), (0, -133)]], 1.1)
    C.dolu('sc_yuz', 'ten', E_(YUZ, 160), 1.15)
    C.dolu('sc_kulak', 'ten', E_(KULAK, 60), 1.1); C.firca(E_([(-19, -159.8), (-22, -160.4), (-22.6, -156), (-20.4, -152.8)], 30), .7, (.3, .2), n=30); C.firca(E_([(-19.2, -156.6), (-20.8, -156.2), (-20.2, -154.2)], 20), .55, (.3, .2), n=16)
    C.dolu('sc_kakul', 'sac', E_(KAKUL, 180), 1.3, ton=[.94, 1.12, 1.22])
    tel(C, [[(0, -192), (-9, -184), (-14, -168)], [(2, -192), (-4, -182), (-6.4, -170.6)], [(4, -192), (4, -182), (2.6, -171)], [(7, -191.6), (12, -181), (12.4, -170.4)], [(10, -191), (18.6, -182), (20, -171)], [(12, -190.6), (22.6, -180), (24.4, -163)], [(-3, -192), (-15, -183), (-19.6, -168)], [(-6, -191), (-1, -186), (0, -176)], [(9, -190), (8, -182), (8.4, -174)]], 1.05)
kes('sI_c_bas', (1, -131), bas, (-48, -216, 48, -112), olcek=12, kontur=1.1, delik=500, ada=80, yuz=['sc'], yuz_pay=24)
# kollar: omuz (0,0), +x yönünde uzanır; dirsek 30, bilek 53, parmak ucu ~70
def kol(C, el):
    f = KC.boru([(4, 0), (30, .6), (54, 0)], [12.5, 11, 7.6], 50, .1); C.dolu('onkol', 'ten', f, 1.15)
    for u in (.35, .5, .66, .8): x = 6+48*u; C.firca([(x, 4.6-u*1.4), (x-2.6, 2.2-u*.8)], [.7, .3], (.9, .1), n=10)
    if el == 'tut': C.el_('el', 53, 0, 0, 17., -1, True)
    elif el == 'avuc': C.el_('el', 53, 0, 0, 17., -1)
    else:      # işaret parmağı uzanmış
        C.dolu('bp', 'ten', KC.boru([(55, -2), (60, -6.4), (64.6, -6.6)], [4.6, 4.2, 3.2]), 1.0); C.dolu('isaret', 'ten', KC.boru([(59, -2.2), (67, -2.8), (75.6, -3.0)], [4.7, 4.3, 3.4]), 1.05)
        P = egri(np.array([(52.4, -3.4), (57, -4.6), (62, -4.6), (65.6, -1.6), (66.4, 1.6), (65, 5), (60, 6), (55, 4.4), (52.4, 3.2), (52.4, -3.4)], float), 60); C.dolu('el', 'ten', P, 1.05); [C.firca([(61, v), (65, v-.4), (66.6, v+.4)], [.3, .8, .8], (.2, .7), n=14) for v in (-.6, 2.2)]
        C.firca([(75.2, -4), (76.2, -3), (75.4, -2)], .45, (.4, .4), n=10)
    S = E_([(-9, -4), (-6, -9.6), (4, -11.4), (16, -11.6), (25, -13), (27, -4), (26.4, 6), (23, 12.6), (12, 10.6), (2, 9.8), (-7, 8), (-9.4, 2), (-9, -4)], 100); C.dolu('yen', 'turkuaz', S, 1.25)
    C.kivrim([(-2, -4), (10, -5), (23, -7)], .9, 1, 5, 2.2); C.kivrim([(-3, 4), (10, 4.4), (23, 5.6)], .9, 1, 4.6, 2.2); K_ = E_([(22.4, -13), (25.4, -13.4), (28, -4), (27.4, 6.6), (24, 13.2), (21, 12.4), (24, 5.6), (24.6, -4), (22.4, -13)], 60); C.dolu('yen_k', 'altin', K_, .95)
for a in ('dokun', 'tut', 'avuc'): kes(f'sI_c_kol_{a}', (0, 0), lambda C, a=a: kol(C, a), (-22, -26, 88, 26), olcek=12, kontur=1.05, delik=200, ada=60)
# başına büyük gelen çelenk: ön yay alından, arka yay enseden geçer; mil halkanın ortası
import kass_kesikler as KK
def tac(C, on): KK._yapraklar(C, [(35*math.cos(a), 10.5*math.sin(a)) for a in np.linspace(math.pi*1.02, -math.pi*.02, 9)] if on else [(34*math.cos(a), -10.5*math.sin(a)) for a in np.linspace(math.pi*.97, math.pi*.03, 9)], 4.8, 11.5, 5.6, 11 if on else 12)
kes('sI_tac_on', (0, 0), lambda C: tac(C, True), (-56, -34, 56, 40), olcek=10, delik=40)
kes('sI_tac_ard', (0, 0), lambda C: tac(C, False), (-56, -40, 56, 34), olcek=10, delik=40)
# ---------------------------------------------------------------- ipi tutan yumruk (büyük çocuklar için) ve yen ucu
def yumruk(C): C.el_('el', -8, 0, 0, 22., -1, True)
kes('sI_yumruk', (4, 0), yumruk, (-24, -22, 24, 22), olcek=12, kontur=1.05, delik=60, ada=40)
if __name__ == '__main__':
    if sys.argv[1] == 'liste': print(*KESIK)
    else:
        KS.KESIK.update(KESIK)
        for a in sys.argv[1:]: KS.yap(a)
