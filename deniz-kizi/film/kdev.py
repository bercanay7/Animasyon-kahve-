from saat import *; import saat; saat.yukle(YER+'/zaman.json')
from dunya import *; import kisi, s_j, s_k, s_b; kisi.SUS[0] = 8
def ham(t): return s_j.kare_j if t < Z['K01'][0] else s_k.kare_k1
def kare(t, S=1.):
    P = [(s_k.T_k3(), s_k.kare_k1, s_k.kare_k3), (s_k.T_k4(), s_k.kare_k3, s_k.kare_k4), (s_k.T_k5(), s_k.kare_k4, s_k.kare_k5), (s_k.T_k6b(), s_k.kare_k6w, s_k.kare_k6b)]
    for T, u, a in P:
        if T-1 < t < T+1.3: return isikla(sayfa(t, T, u, a, S))
    f = s_j.kare_j if t < Z['K01'][0] else s_k.kare_k1 if t < P[0][0] else s_k.kare_k3 if t < P[1][0] else s_k.kare_k4 if t < P[2][0] else s_k.kare_k5 if t < s_k.T_k6() else s_k.kare_k6w if t < P[3][0] else s_k.kare_k6b if t < s_k.T_k7() else s_k.kare_k7w
    return isikla(ciz(f, t, S))
if __name__ == '__main__': print({k: Z[k] for k in Z if k[0] in 'KL'}, [(f.__name__, round(f(), 2)) for f in (s_k.T_k3, s_k.T_k4, s_k.T_k5, s_k.T_k6, s_k.T_k6b, s_k.T_k7, s_k.t_yap)])
