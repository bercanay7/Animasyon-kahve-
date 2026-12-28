from saat import *; import saat; saat.yukle(YER+'/zaman.json')
from dunya import *; import kisi, s_g, s_h
def kare(t, S=1.):
    T1, T6 = s_h.T_h1(), s_h.T_h6()
    if t < T1+1.3: return isikla(sayfa(t, T1, s_g.kare_g3, s_h.kare_h1, S))
    if t < T6-1: return isikla(ciz(s_h.kare_h, t, S))
    return isikla(sayfa(t, T6, s_h.kare_h5, lambda c, q: s_h.kare_h7(c, q) if q > s_h.T_h7() else s_h.kare_h6(c, q), S))
if __name__ == '__main__': print({k: Z[k] for k in Z if k[0] == 'H'}, [f() for f in (s_h.T_h1, s_h.t_dans, s_h.t_egim, s_h.T_h4, s_h.T_h5, s_h.T_h6, s_h.T_h7)])
