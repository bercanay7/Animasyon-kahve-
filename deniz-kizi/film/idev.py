from saat import *; import saat; saat.yukle(YER+'/zaman.json')
from dunya import *; import kisi, s_i
def kare(t, S=1.):
    T3, T4 = s_i.T_i3(), s_i.T_i4()
    if t < T3-1: return isikla(ciz(s_i.kare_i, t, S))
    if t < T3+1.4: return isikla(sayfa(t, T3, s_i.kare_i2, s_i.kare_i3, S))
    if t < T4+1.4: return isikla(sayfa(t, T4, s_i.kare_i3, s_i.kare_i4, S))
    return isikla(ciz(s_i.kare_i, t, S))
if __name__ == '__main__': print({k: Z[k] for k in Z if k[0] in 'IJ'}, [round(f(), 2) for f in (s_i.T_i1, s_i.T_i2, s_i.T_i3, s_i.T_i4, s_i.t_kop, s_i.T_i5, s_i.t_guv, s_i.t_son)])
