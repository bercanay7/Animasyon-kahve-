from saat import *; import saat; saat.yukle(YER+'/zaman.json')
from dunya import *; import kisi, s_i, s_j
def kare(t, S=1.): return isikla(ciz(s_i.kare_i if t < s_j.T_j2()-.5 else s_j.kare_j, t, S))
if __name__ == '__main__': print([(f.__name__, round(f(), 2)) for f in (s_j.T_j2, s_j.t_dal2, s_j.t_yuk2, s_j.T_j3, s_j.T_j4, s_j.T_j5, s_j.T_j6, s_j.t_at, s_j.t_bir, s_j.t_gun)])
