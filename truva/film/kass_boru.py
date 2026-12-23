"""164v: iki borazancının boruları ve elleri, saraylının asası, gökteki kalıntılar. Temiz çizgi + bölge. Birim: baskı pikseli."""
import numpy as np
from kass_cizim import E_, kapali
from kass_at import serit_, daire
kap = lambda P: np.vstack([P, P[:1]])
def elips(x, y, a, b, rot, n=36): t = np.linspace(0, 2*np.pi, n, endpoint=False); c, s = np.cos(rot), np.sin(rot); u, v = a*np.cos(t), b*np.sin(t); return np.stack([x+u*c-v*s, y+u*s+v*c], 1)
def boru_(P, W, n=140):      # W: [(oran, genişlik)]
    e = E_(P, n); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(e, axis=0), axis=1))]; l /= l[-1]; return e, serit_(e, np.interp(l, *zip(*W)))
B1, B1P = boru_([(411.8, 103.6), (410.2, 112), (407.6, 124), (404.6, 138), (401.8, 150), (398.4, 157.6), (394.2, 160), (390.7, 156.4), (390.8, 148), (393.2, 137), (396, 127), (395.2, 121.2), (391.6, 120.8), (388.8, 127), (386.2, 137), (382.4, 150), (377.6, 163), (372.6, 176.4), (369.6, 185.4)], [(0, 2.6), (.05, 3.5), (.70, 4.1), (.80, 5.), (.88, 7.6), (.95, 11.4), (1, 18.6)])
B1M = elips(369.3, 186.2, 9.5, 3.5, np.arctan2(7.4, 23.4)); B1I = elips(369.2, 186.5, 7.2, 2.2, np.arctan2(7.4, 23.4)); B1A = elips(411.9, 103.2, 2.5, 1.6, .15)
KOL1 = kapali([(402, 110.4), (393, 111), (387, 117.6), (384, 129), (378.6, 142), (372, 153), (372.4, 160), (379.6, 163.4), (386, 157.6), (391.6, 146), (397, 134), (402.4, 122)])
EL1 = elips(414.4, 112., 5.3, 5.8, -.35); EL2 = elips(381.4, 162.2, 5.6, 4.8, .5)
B2, B2P = boru_([(512.4, 87.4), (515.6, 95), (519.8, 104), (526, 113.6), (536.4, 124.8), (548.4, 136.2), (564, 149.8), (581.4, 164.6)], [(0, 2.6), (.08, 3.8), (.35, 5.2), (.62, 7.2), (.84, 10.6), (1, 17.6)])
B2M = elips(582., 165.2, 8.9, 3.3, np.arctan2(14, -12.2)); B2I = elips(582.4, 165.5, 6.7, 2.0, np.arctan2(14, -12.2)); B2A = elips(512.2, 87.2, 2.4, 1.6, .9)
EL3 = elips(521.8, 102., 5.4, 7.2, -.28); EL4 = elips(544.6, 139.4, 7.4, 3.6, .62)
ASA = serit_(np.linspace((779.8, 989), (820.4, 1114), 30), 5.3); ASA_T = daire(776.7, 977.6, 4.7); ASA_H = elips(779.2, 986., 4., 1.9, -.31); ASA_K = elips(781.4, 992.6, 3.7, 1.5, -.31)
CUBUK = [(256, 131), (268.4, 131), (269, 160), (270, 185), (262, 186), (257, 160)]; SERIT_SAG = [(1046, 0), (1056, 0), (1056, 148), (1046, 148)]
def parmak(M, firca, x, y, a, b, rot, n=3, yon=1, w=.85):
    """yumruğun parmak çizgileri: yon yanından içeri kıvrılır"""
    c, s = np.cos(rot), np.sin(rot); T = lambda u, v: (x+a*u*c-b*v*s, y+a*u*s+b*v*c)
    for v in np.linspace(-.5, .5, n): firca(M, [T(yon*.98*np.sqrt(max(0, 1-v*v)), v), T(yon*.35, v+.06), T(-yon*.10, v+.02)], [w, w*.8, w*.3], (.9, .2), n=20)
def ciz(M, firca, sil):
    sil(M, CUBUK); sil(M, SERIT_SAG); sil(M, [(0, 0), (1055, 0), (1055, 1.6), (0, 1.6)])
    # birinci borazancı
    sil(M, [(388, 111), (404, 110), (408, 118), (406, 134), (402, 158), (396, 164), (388, 160), (380, 172), (380, 192), (360, 194), (358, 180), (370, 160), (380, 140)]); sil(M, [(409.6, 99.6), (417, 99.6), (420, 106), (420, 118), (412, 119), (408, 112), (408, 104)])
    sil(M, KOL1); firca(M, kap(KOL1), 1.3, (1, 1), n=200)
    for P in ([(392, 118), (388.6, 130), (382, 143)], [(396.6, 116), (395.6, 124)], [(379.4, 146.4), (376, 153), (376.6, 158)]): firca(M, P, [.4, .95, .4], (.2, .2), n=40)
    for P, Q in ((B1P, B1M), (B2P, B2M)): sil(M, P); firca(M, kap(P), 1.05, (1, 1), n=420); sil(M, Q); firca(M, kap(Q), 1.05, (1, 1), n=120)
    for e, w in ((B1, 1.), (B2, 1.)):      # borunun ışık çizgisi, bilezikler
        d = np.gradient(e, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); n_ = np.stack([-d[:, 1], d[:, 0]], 1)
        for q in ((.42, .47) if w else ()): i = int(q*139); g = 2.9; firca(M, [e[i]-n_[i]*g, e[i]+n_[i]*g], .8, (.9, .9), n=10)
    sil(M, B1I, 0); sil(M, B2I, 0)
    sil(M, B1A); firca(M, kap(B1A), .8, (1, 1), n=60); sil(M, B2A); firca(M, kap(B2A), .8, (1, 1), n=60)
    sil(M, EL1); firca(M, kap(EL1), 1.05, (1, 1), n=90); parmak(M, firca, 414.4, 112., 5.3, 5.8, -.35, 3, -1); sil(M, EL2); firca(M, kap(EL2), 1.05, (1, 1), n=90); parmak(M, firca, 381.4, 162.2, 5.6, 4.8, .5, 3, 1)
    sil(M, EL3); firca(M, kap(EL3), 1.1, (1, 1), n=90); parmak(M, firca, 521.8, 102., 5.4, 7.2, -.28, 4, 1); sil(M, EL4); firca(M, kap(EL4), 1.05, (1, 1), n=90); parmak(M, firca, 544.6, 139.4, 7.4, 3.6, .62+np.pi/2*0, 3, -1)
    # asa: top uçlu, düz
    sil(M, [(770, 971), (786, 971), (788, 988), (792, 1000), (797, 1012), (800.5, 1026), (802.5, 1035), (797.4, 1040), (791, 1034), (789, 1024), (788.2, 1010), (785, 1000), (780, 994), (773, 985)]); firca(M, [(788.4, 1000), (790.4, 1014), (793.6, 1028)], 1.1, (.4, .4), n=30)
    sil(M, ASA); firca(M, kap(ASA), 1.1, (1, 1), n=200)
    for u in np.arange(.07, .97, .062): p = np.array((779.8, 989.))+np.array((40.6, 125.))*u; firca(M, [p+(-2.5, 1.9), p+(.2, .2), p+(2.6, -2.2)], .55, (.7, .7), n=14)
    for P in (ASA_K, ASA_H, ASA_T): sil(M, P); firca(M, kap(P), 1.1, (1, 1), n=80)
    firca(M, [(774.6, 975.6), (775.8, 974.4), (777.4, 974.2)], .45, (.4, .4), n=14)
def bolgeler():
    y = lambda P: [[round(float(a), 2), round(float(b), 2)] for a, b in P]; F1, F2, F3 = 'c_borazan_1', 'c_borazan_2', 'c_sarayli_1'; k = dict(ton=[.30, .30, .34])
    return dict(gok=[('gok_ek1', 'gok', y(CUBUK), None, {}), ('gok_ek2', 'gok', y(SERIT_SAG), None, {})],
                borazan=[('bz1_kol2', 'bordo', y(KOL1), F1, {}), ('bz1_boru2', 'altin', y(B1P), F1, {}), ('bz1_agiz', 'altin', y(B1M), F1, {}), ('bz1_agizic', 'altin', y(B1I), F1, k), ('bz1_agizlik', 'altin', y(B1A), F1, {}), ('bz1_yumruk', 'ten', y(EL1), F1, {}), ('bz1_yumruk2', 'ten', y(EL2), F1, {}),
                         ('bz2_boru2', 'altin', y(B2P), F2, {}), ('bz2_agiz', 'altin', y(B2M), F2, {}), ('bz2_agizic', 'altin', y(B2I), F2, k), ('bz2_agizlik', 'altin', y(B2A), F2, {}), ('bz2_yumruk', 'ten', y(EL3), F2, {}), ('bz2_yumruk2', 'ten', y(EL4), F2, {})],
                asa=[('s1_asa', 'altin', y(ASA), F3, {}), ('s1_asa_k', 'altin', y(ASA_K), F3, {}), ('s1_asa_h', 'altin', y(ASA_H), F3, {}), ('s1_asa_t', 'altin', y(ASA_T), F3, {})])
