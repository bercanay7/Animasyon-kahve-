from s_F2_bak import *
from at import at, SOL, SAG, BIZ
L = []
for ad, kam, b in (('genis .55', (1700, 2900, .42), SOL), ('bas 1.3', (1690, 2520, 1.3), SOL), ('boyun 1.9', (1690, 2560, 1.9), BIZ), ('bas sag', (1690, 2480, 1.6), SAG)):
    K = levha('levha_zg').ciz(kam); at(K, kam, bakis=b, t=3.); F, E = K; isikla(K, 1., -.4, -.5, guc=.8, altin=.95, cam=.45); L.append((ad+str(kam), bitir(parla(F, .84, 16, .34), 3)))
yaz(L, O_+'at_bak.jpg', 2, 960)
