"""Pilot: A01, C01-C06, D02, D03 (tahmini saat; anlatım altyazıda)."""
from saat import *; import saat
PID = ['A01', 'C01', 'C02', 'C03', 'C04', 'C05', 'C06', 'D02', 'D03']
tahmin(PID, dict(A01=1.3, C01=2.6, C02=1.4, C03=1.6, C04=1.4, C05=1.5, C06=1.9, D02=1.5, D03=7.4, son=6.2), soluk=dict(C04=[('kuğular', .55), ('buz', 1.35)]))
from dunya import *; import s_a, s_c, s_d; s_c.KALK[0] = s_d.T_d2()
def kare(t, S=1.):
    T1, T6, Tu, Tg = s_a.T_a(), s_c.T_c6(), s_d.T_d2(), s_d.T_gece()
    if t < T1+1.3: im = sayfa(t, T1, s_a.kare_a, s_c.dip, S)
    elif t < T6-1: im = ciz(s_c.kare_c, t, S)
    elif t < T6+1.3: im = sayfa(t, T6, s_c.kare_c5, s_c.kare_c6, S)
    elif t < Tu: im = ciz(s_c.kare_c6, t, S)
    elif t < s_d.t_su()+.2: im = ciz(s_d.yukselis, t, S)
    else: im = sayfa(t, Tg, lambda c, q: s_d.yuzey(c, q, 0), lambda c, q: s_d.yuzey(c, q, 1), S)
    return isikla(im)
if __name__ == '__main__': print({k: v for k, v in Z.items()}, SON, s_a.T_a(), s_c.T_c6(), s_d.T_d2(), s_d.t_su(), s_d.T_gece())
