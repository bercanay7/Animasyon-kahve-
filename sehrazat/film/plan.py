"""Plan listesi: (başlangıç, 'dosya.fonksiyon', (geçiş, süre))"""
from sahne import *
PLAN = [(0., 's_ab.A'), (AN['ad']+.2, 's_ab.AD'), (B['B'], 's_ab.B_', ('ac', .7)), (B['C'], 's_cd.C', ('sag', .9)), (B['D'], 's_cd.D', ('eri', .7))]
PLAN += [(B['E'], 's_ef.E', ('eri', .6)), (B['F'], 's_ef.F', ('sol', .8))]
PLAN += [(B['G'], 's_g.G', ('goz', 1.0)), (Z['G09'][1]+1.4, 's_h.H', ('goz', .6)), (B['H'] if False else Z['H04'][0]-.3, 's_h.H_sehir', ('sag', .8))]
import s_i as _i
PLAN += [(B['I'], 's_i.I_a', ('eri', .7)), (Z['I04'][0]-.55, 's_i.I_oda', ('eri', .6)), (_i.DIZ[0][0], 's_i.I_kare'), (_i.SENI-.1, 's_i.I_oda', ('goz', .5)), (Z['I10'][0]-1.35, 's_i.I_tel')]
PLAN += [(Z['J01'][0]-1.1, 's_j.J_gun'), (Z['J02'][0]-.4, 's_j.J_sehir', ('sag', .8)), (Z['J05'][0]-.3, 's_j.J_fener'), (B['K'], 's_j.K_', ('eri', .5))]
