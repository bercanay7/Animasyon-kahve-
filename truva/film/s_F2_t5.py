from s_F2_bak import *
import s_F_dinle as D
L = []
for h, dm in ((0, 0), (1, 0), (2, 0), (2, .6)):
    t0 = time.time(); F = D.dinle_plan(191.3, float(h), 1., damla=dm); L.append((f'hal {h} damla {dm}', bitir(F, 5))); print(h, round(time.time()-t0, 2))
yaz(L, O_+'dinle.jpg', 2, 960)
