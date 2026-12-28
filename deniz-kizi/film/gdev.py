"""Geliştirme saati: gerçek zaman çizelgesi, F-G."""
from saat import *; import saat; saat.yukle(YER+'/zaman.json')
from dunya import *; import kisi, s_f, s_g
def kare(t, S=1.):
    kisi.SUS[0] = 8; T = s_f.T_f3()+.6; T1, T3 = s_g.T_g1(), s_g.T_g3()
    if t < T1-1: return isikla(ciz(lambda c, t: ((s_f.kare_f1 if t < T else s_f.kare_f3)(c, t), s_f.yosun_perde(c, t, T)), t, S))
    return isikla(sayfa(t, T1, s_f.kare_f3, s_g.kare_g2w, S) if t < T1+1.4 else sayfa(t, T3, s_g.kare_g2w, s_g.kare_g3, S))
if __name__ == '__main__': print({k: Z[k] for k in Z if k[0] in 'FG'}, SON, s_g.T_g1(), s_g.T_g2(), s_g.T_g3())
