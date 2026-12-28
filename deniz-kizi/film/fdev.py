from saat import *; import saat
tahmin(['F01', 'F02', 'F03', 'F04', 'F05', 'F06', 'F07', 'F08'], dict(F01=2.0, F02=8.6, F03=3.4, F04=1.4, F05=1.6, F06=1.8, F07=1.4, F08=2.2, son=5.))
from dunya import *; import kisi, s_f; kisi.SUS[0] = 8
def kare(t, S=1.):
    T = s_f.T_f3()+.6
    def f(c, t): (s_f.kare_f1 if t < T else s_f.kare_f3)(c, t); s_f.yosun_perde(c, t, T)
    return isikla(ciz(f, t, S))
if __name__ == '__main__': print(Z, SON, s_f.T_f3(), s_f.t_alk())
