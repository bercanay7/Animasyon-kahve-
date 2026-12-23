"""F2: altın masalın ikinci yarısı ve merhamet (F08-F13). s_F.py t >= T0 olunca kare()'yi çağırır; DON_YUZ da buradan okunur."""
from motor import *
from zaman import A, Z, DURMA
import s_F2_masal as MS
T0 = MS.T0
def masal_kare(t):
    G = [(MS.sunak, None), (MS.ip_, (MS.kIP-.13, MS.kIP)), (MS.kosu, (MS.kKOS-.01, MS.kKOS+.13)), (MS.saklan, (MS.kDUS-.05, MS.kDUS+.03)), (MS.gemiler, (MS.kGEM-.08, MS.kGEM+.24)), (MS.ev_, (MS.kEV+.02, MS.kEV+.14))]
    i = max([0]+[j for j in range(1, len(G)) if t >= G[j][1][0]]); K, kam, yl = G[i][0](t)
    if i and t < G[i][1][1]: g = float(sg(t, *G[i][1])); K0, k0, y0 = G[i-1][0](t); K = MS.karis(K0, K, g); yl = y0 if g < .5 else yl
    F = isikla(K, t, -.2, -.6, guc=.6, altin=.8, cam=.8)[0]; F = parla(F, .72, 16, .42); return yolbul(F, yl, t, 30, .5)
def kare(t, don=None): return bitir(masal_kare(t), int(t*30))
