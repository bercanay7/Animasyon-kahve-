"""J03: uzun sofra, gece. Musa kime dönse o yerinden silinir; geriye teyelli çizgisi kalır. Sonunda ortada tek başına."""
from ortak import *
from beyler_ import *
from s_h import kf
from s_i import sofra_yan, sahan, minder_ot
from s_j import _j_oda, MUSA_L
from n_beyler import GEC
K3 = lambda s, son=False: ykel('J03', s, son)
def T0(): return y0('J03')-1.0
YER_ = [('bey0', -640, .62, 1), ('bey3', -320, .62, 1), ('bey5', 10, .62, 1), ('bey4', 330, .62, 1), ('bey2', 1590, .62, -1), ('bey4', 1910, .62, -1), ('bey3', 2240, .62, -1), ('bey5', 2560, .62, -1)]
SIRA = (3, 4, 2, 5, 1, 6, 0, 7)
def T_g(k): a, e = K3('güvenmedikçe')-.35, K3('haklı')+.15; return a+(e-a)*(k/7.)**.86
def bosal(b, t):
    a, e = K3('güvenmedikçe'), y1('J03'); cx, cy, z = kf(t, (T0()-.2, (960, 545, 1.16)), (a, (960, 548, 1.04)), (e, (960, 575, .50)), (e+1.3, (960, 570, .54))); b.save(); kamera(b, cx, cy, z); oda(b)
    gz = [(T0(), (0., .1))]
    for k, i in enumerate(SIRA): d = -1 if YER_[i][1] < 960 else 1; gz += [(T_g(k)-.12, (.95*d, .05)), (T_g(k)+.12, (.95*d, .05))]
    gz += [(e+.1, (.95, .05)), (e+.6, (0, .55))]; yarim(b, 'musa', 960, 470, .92, 1, .02*math.sin(t*1.2), uz=480, cat=.9-.6*sm(t, e, e+.8), bak=kf(t, *gz), kas=.0+.3*sm(t, e, e+.8), goz=.95*kirp_goz(t, e+.45)); [kol(b, [(960+z_*170, 670), (960+z_*250, 800), (960+z_*110, 742)], 96, 60, MUS, h=98, ten=KIM['musa']['y']['ten'], els=2.1) for z_ in (-1, 1)]
    for k, i in enumerate(SIRA):
        ad, x, s, yo = YER_[i]; u = sm(t, T_g(k), T_g(k)+.34); bos_yer(b, x, 560, s*1.02, u, kal=1.45/z**.75/1.4)
        if u < 1: b.kat(1-u) if u > 0 else b.save(); b.save(); b.tasi(0, 26*u); bey(b, ad, x, 560, s, yo, t, None, bak=(.85, .1), goz=1.*kirp_goz(t, T_g(k)-.3), kas=.4, cat=-.2); b.restore(); b.restore()
    sofra_yan(b, -900, 2820, 800, None, t)
    for k, i in enumerate(SIRA): x = YER_[i][1]; sahan(b, x+(60 if x < 960 else -60), 772, 72, (1, 0, 2, 3)[i % 4])
    sahan(b, 960, 772, 80, 3); b.restore()
def isik_o(t): return harman(MUSA_L, GEC, .35+.65*sm(t, K3('güvenmedikçe'), y1('J03')))
def sahne(t, S): b = Bez(S); bosal(b, t); return b, isik_o(t), None
kare = kareci(sahne)
