from s_F2_bak import *
import s_F2_gercek as G
L = []
for t in (199.2, 199.62, 199.8, 200.2):
    k = (1290, 2262, 4.6); K = levha('levha_zg').ciz(k); G.iki(K, k, t); G.eller(K, k, t); F = isikla(K, t, .2, -.5, guc=.80, altin=.95, cam=.45)[0]; L.append((t, bitir(parla(F, .84, 16, .34), 5)))
yaz(L, O_+'eller1.jpg', 2, 960)
