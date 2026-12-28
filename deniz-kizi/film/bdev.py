from saat import *; import saat; saat.yukle(YER+'/zaman.json')
from dunya import *; import kisi, s_a, s_b, s_c, s_j
def kare(t, S=1.):
    T3, Ta, Tb, Tc = s_b.T_a3(), s_b.T_ad(), s_b.T_b(), s_b.T_c()
    if t < Z['A02'][0]-.7: return isikla(ciz(s_a.kare_a, t, S))
    if t < T3-1: return isikla(ciz(s_b.kare_a2, t, S))
    if t < T3+1.3: return isikla(sayfa(t, T3, s_b.kare_a2, s_b.kare_a3, S))
    if t < Ta+1.3: return isikla(sayfa(t, Ta, s_b.kare_a3, s_b.kare_ad, S))
    if t < Tb+1.3: return isikla(sayfa(t, Tb, s_b.kare_ad, s_b.kare_ab, S))
    if t < 480: return isikla(sayfa(t, Tc, s_b.kare_ab, s_c.dip, S))
    return isikla(ciz(s_j.kare_j, t, S))
if __name__ == '__main__': print({k: Z[k] for k in Z if k[0] in 'AB'}, [round(f(), 2) for f in (s_b.t_bic, s_b.t_ya, s_b.T_a3, s_b.T_ad, s_b.T_b, s_b.t_kose1, s_b.T_c)])
