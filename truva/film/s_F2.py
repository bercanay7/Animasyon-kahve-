"""F2: "Benim adımdı"dan sona kadar (F07 sonu - F13). s_F.py t >= SINIR olunca kare()'yi çağırır; DON_YUZ da buradan okunur."""
from motor import *
from zaman import A, Z, DURMA
import s_F2_masal as MS, s_F2_gercek as G, s_F2_ad as AD, s_F2_bataklik as BT, s_F2_agla as AGL
T0 = AD.tB0; DON_YUZ = tuple(float(v) for v in G.don_yuz())
PLAN = [(MS.sunak, AD.tD1), (MS.ip_, MS.kIP), (MS.kosu, MS.kKOS), (BT.bataklik, MS.kDUS), (MS.ev_, MS.kEV)]      # altın planlar arası düz kesme
def masal_kare(t):
    f = [p for p, t0 in PLAN if t >= t0 or p is MS.sunak][-1]; K, kam, yl = f(t); F = isikla(K, t, -.2, -.6, guc=.6, altin=.8, cam=.8)[0]; return yolbul(parla(F, .72, 16, .42), yl, t, 30, .4)
def kare_(t, don=None):
    if t < AD.tD0: return AD.ad(t)
    if t < AD.tD1 or AD.tG0 <= t < AD.tG1: return AD.dinle(t)
    return masal_kare(t) if t < AGL.tA0 else AGL.agla(t) if t < G.tDM else G.kare_f(t, don)
def kare(t, don=None): return bitir(kare_(t, don), int(t*30))
