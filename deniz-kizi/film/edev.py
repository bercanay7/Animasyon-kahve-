from saat import *; import saat
tahmin(['E01', 'E02', 'E03'], dict(E01=2.6, E02=1.6, E03=1.8, son=3.5))
from dunya import *; import kisi, s_e; kisi.SUS[0] = 8
def T_e3(): return Z['E03'][0]-1.1
def kare(t, S=1.): return isikla(ciz(s_e.kare_e if t < T_e3() else s_e.kare_e3, t, S))
if __name__ == '__main__': print(Z, SON)
