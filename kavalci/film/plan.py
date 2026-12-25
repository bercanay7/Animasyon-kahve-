"""Plan listesi: (başlangıç, 'dosya.fonksiyon', (geçiş, süre))"""
from ortak import *; import s_a, s_b, s_c, s_d, s_ef, s_gh, s_i
PLAN = [(0., 's_a.A1'), (s_a.T2, 's_a.A2', ('sutun', .7)), (B['B'], 's_b.B_', ('sutun', .7)),
 (B['C'], 's_c.C1', ('par', .7)), (s_c.T2, 's_c.C2', ('sutun', .6)), (s_c.T3, 's_c.C3', ('sutun', .6)), (s_c.T4, 's_c.C4', ('par', .7)),
 (B['D'], 's_d.D1', ('sutun', .7)), (s_d.T2, 's_d.D2', ('sutun', .6)), (s_d.T3, 's_d.D3', ('eri', .35)), (s_d.T4, 's_d.D4', ('sutun', .6)), (s_d.TM, 's_d.D5', ('sutun', .7)), (s_d.TR, 's_d.D6'), (s_d.T7, 's_d.D7', ('eri', .45)),
 (B['E'], 's_ef.E1', ('par', .7)), (s_ef.T2, 's_ef.E2', ('sutun', .6)), (s_ef.T3, 's_ef.E3', ('sutun', .7)), (B['F'], 's_ef.F1', ('sutun', .6)), (s_ef.F2T, 's_ef.F2', ('eri', .35)), (s_ef.F3T, 's_ef.F3', ('sutun', .6)), (s_ef.F4T, 's_ef.F4', ('sutun', .6)),
 (B['G'], 's_gh.G1', ('sutun', .6)), (s_gh.G2T, 's_gh.G2', ('sutun', .6)), (s_gh.G3T, 's_gh.G3', ('sutun', .6)), (B['H'], 's_gh.H1', ('sutun', .7)), (s_gh.H2T, 's_gh.H2', ('sutun', .8)), (s_gh.H3T, 's_gh.H3', ('eri', .4)),
 (B['I'], 's_i.I1', ('sutun', .7)), (s_i.T2, 's_i.I2', ('eri', .4)), (s_i.T3, 's_i.I3', ('sutun', .6)), (s_i.T4, 's_i.I4', ('sutun', .6)), (s_i.T5, 's_i.I5', ('eri', .7)), (s_i.T7, 's_i.I7', ('eri', .5)), (s_i.TG, 's_i.I7g'), (s_i.T8, 's_i.I8')]
