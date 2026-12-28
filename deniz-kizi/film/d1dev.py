from saat import *; import saat
tahmin(['C06', 'D01', 'D02', 'D03'], dict(C06=1.5, D01=2.2, D02=2.0, D03=7.4, son=3.))
from dunya import *; import kisi, s_c, s_d, s_d1; s_d.AD[0] = 0; s_c.KALK[0] = s_d.T_d2(); s_d.ONCE[0] = s_d1.kare_d1
def kare(t, S=1.):
    kisi.SUS[0] = 8 if t > s_d.T_d2() else 0; T1 = s_d1.T_d1()
    if t < s_d.T_d2()+.05: im = sayfa(t, T1, s_c.kare_c6 if t < T1+2 else None, s_d1.kare_d1, S)
    else: im = ciz(s_d.yukselis if t < s_d.t_su()+.2 else (lambda c, q: s_d.yuzey(c, q, 0)), t, S)
    return isikla(im)
if __name__ == '__main__': print(Z, SON, s_d1.T_d1(), s_d.T_d2())
