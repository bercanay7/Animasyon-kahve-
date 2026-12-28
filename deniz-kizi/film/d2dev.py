"""Geliştirme saati: D02-D08."""
from saat import *; import saat
tahmin(['D02', 'D03', 'D04', 'D05', 'D06', 'D07', 'D08'], dict(D02=1.5, D03=7.4, D04=1.9, D05=1.6, D06=2.2, D07=2.4, D08=1.4, son=3.))
from dunya import *; import s_d, s_d2, s_d3; s_d.AD[0] = 0
def kare(t, S=1.): return isikla(ciz(s_d2.kare_d45 if t < s_d3.T_dal() else s_d3.kare_d6 if t < s_d3.T_kiyi() else s_d3.kare_d78, t, S))
if __name__ == '__main__': print(Z, SON); print(s_d3.T_dal(), s_d3.t_yuz(), s_d3.T_kiyi(), s_d3.t_bir()); print(s_d2.T_pen(), s_d2.T_ort(), s_d2.T_acik())
