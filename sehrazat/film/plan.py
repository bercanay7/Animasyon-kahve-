"""Plan listesi: (başlangıç, 'dosya.fonksiyon', (geçiş, süre))"""
from sahne import *; import s_ab as _ab, s_cd as _cd
PLAN = [(0., 's_ab.A'), (_ab.TI, 's_ab.B_'), (_cd.W0, 's_cd.C'), (B['D']+.02, 's_cd.D', ('eri', .40))]
import s_ef as _ef
PLAN += [(B['E'], 's_ef.E'), (_ef.CIZ1, 's_ef.F')]
import s_h as _h
PLAN += [(_ef.KZ1+.02, 's_g.G'), (_h.H0, 's_h.H'), (_h.HC0, 's_h.H_sehir')]
import s_i as _i
PLAN += [(B['I'], 's_i.I_a', ('eri', .35)), (_i.IO, 's_i.I_oda'), (_i.DK0, 's_i.I_kare'), (_i.TL0, 's_i.I_tel')]
import s_j as _j
PLAN += [(Z['J01'][0]-1.1, 's_j.J_gun'), (_j.JS0, 's_j.J_sehir'), (Z['J05'][0]-.3, 's_j.J_fener'), (_j.PRT1, 's_j.K_')]
