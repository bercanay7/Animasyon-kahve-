"""Pilot: A01-A05, C01-C03, D03, E03-E05 (tahmini saat; anlatım altyazıda)."""
from saat import *; import saat
PID = ['A01', 'A02', 'A03', 'A04', 'A05', 'C01', 'C02', 'C03', 'D03', 'E03', 'E04', 'E05']
tahmin(PID, dict(A01=.2, A02=.9, A03=.5, A04=1.1, A05=.9, C01=3.6, C02=1.0, C03=.9, D03=1.6, E03=1.6, E04=2.0, E05=2.4, son=4.4), bas=1.2)
from dunya import *; import s_a, s_c, s_d
def sahne(t, S):
    if t < s_a.T_a2(): return s_a.ilk(t, S)
    if t < s_a.T_a3(): return s_a.a2(t, S)
    if t < s_a.T_a4()+1.12: return s_a.a3(t, S)
    if t < s_a.T_a5(): return s_a.a4s(t, S)
    if t < s_c.T_c1()-.1: return s_a.a5s(t, S)
    if t < s_d.T_k(): return s_c.sahne(t, S)
    return s_d.sahne(t, S)
def kare(t, S=1.): b, L, d = sahne(t, S); return isikla(b, L, t, S, d if d is None else topla(ruzgar(t, S, L['ruz']), d))
if __name__ == '__main__': print({k: v for k, v in Z.items()}, SON)
