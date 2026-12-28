"""Bütün film: sahneler, sayfa dönüşleri, geri akan sayfalar."""
from saat import *; import saat; saat.yukle(YER+'/zaman.json')
from dunya import *; import kisi, s_a, s_b, s_c, s_d, s_d1, s_d2, s_d3, s_e, s_f, s_g, s_h, s_i, s_j, s_k, s_l
s_c.KALK[0] = s_d.T_d2(); s_d.ONCE[0] = s_d1.kare_d1; s_d.AD[0] = 0; a_ = lambda i: Z[i][0]
def _f(c, t): T = s_f.T_f3()+.6; (s_f.kare_f1 if t < T else s_f.kare_f3)(c, t); s_f.yosun_perde(c, t, T)
def _h6(c, t): (s_h.kare_h7 if t > s_h.T_h7() else s_h.kare_h6)(c, t)
# (başlangıç, sahne, sayfa dönüşüyle mi)
P = [(0., s_a.kare_a, 0), (a_('A02')-.7, s_b.kare_a2, 0), (s_b.T_a3(), s_b.kare_a3, 1), (s_b.T_ad(), s_b.kare_ad, 1), (s_b.T_b(), s_b.kare_ab, 1), (s_b.T_c(), s_c.dip, 1), (s_b.T_c()+1.4, s_c.kare_c, 0), (s_c.T_c6(), s_c.kare_c6, 1), (s_d1.T_d1(), s_d1.kare_d1, 1), (s_d.T_d2()+.02, s_d.yukselis, 0), (s_d.t_su()+.2, lambda c, q: s_d.yuzey(c, q, 0), 0), (s_d.T_gece(), lambda c, q: s_d.yuzey(c, q, 1), 1),
     (s_d2.T_pen()-.6, s_d2.kare_d45, 0), (s_d3.T_dal(), s_d3.kare_d6, 0), (s_d3.T_kiyi(), s_d3.kare_d78, 0), (s_e.T_e(), s_e.kare_e, 1), (s_e.T_e3(), s_e.kare_e3, 0), (s_f.T_f1(), _f, 1), (s_g.T_g1(), s_g.kare_g2w, 1), (s_g.T_g3(), s_g.kare_g3, 1), (s_h.T_h1(), s_h.kare_h1, 1), (s_h.T_h1()+1.4, s_h.kare_h, 0), (s_h.T_h6(), _h6, 1),
     (s_i.T_i1()-.3, s_i.kare_i, 0), (s_i.T_i3(), s_i.kare_i3, 1), (s_i.T_i4(), s_i.kare_i4, 1), (s_i.T_i5(), s_i.kare_i5, 0), (s_j.T_j2()-.5, s_j.kare_j, 0), (a_('K01'), s_k.kare_k1, 0), (s_k.T_k3(), s_k.kare_k3, 1), (s_k.T_k4(), s_k.kare_k4, 1), (s_k.T_k5(), s_k.kare_k5, 1), (s_k.T_k6(), s_k.kare_k6w, 0), (s_k.T_k6b(), s_k.kare_k6b, 1), (s_k.T_k7(), s_k.kare_k7w, 0), (a_('L01')-1.2, s_l.kare_l1, 0)]
DON = [q[0] for q in P if q[2]]
def _sus(t): kisi.SUS[0] = 8 if t > s_d.T_d2() else 0
def _no(t): return max(i for i, q in enumerate(P) if t >= q[0])
def ham(t, S):
    """Işıksız kare; sayfa dönüşleri içinde."""
    _sus(t); i = _no(t)
    for j in (i, i+1):
        if 0 < j < len(P) and P[j][2] and P[j][0]-1 < t < P[j][0]+1.3: return sayfa(t, P[j][0], P[j-1][1], P[j][1], S)
    return ciz(P[i][1], t, S)
# ---- geri akış: (hangi dönüşün önceki yüzü, oradaki an)
def _geri(): return [(s_k.kare_k1, s_k.T_k3()), (s_i.kare_i3, s_i.T_i4()), (s_i.kare_i2, s_i.T_i3()), (s_h.kare_h5, s_h.T_h6()), (s_g.kare_g3, s_h.T_h1()), (_f, s_g.T_g1()), (lambda c, q: s_d.yuzey(c, q, 0), s_d.T_gece()), (s_c.kare_c5, s_c.T_c6()), (s_b.kare_a2, s_b.T_a3()), (None, 0)]
def geri(t, S):
    G = _geri(); B = s_l.ger_bas(); k = max([i for i in range(len(G)) if t >= B[i]], default=-1)
    def yuz(j, t):
        if j < 0: _sus(999); return ciz(s_l.kare_l1, t, S)
        f, T = G[j]
        if f is None: _sus(999); return ciz(s_l.kare_son, t, S)
        q = T-.35-.6*(t-B[j]); _sus(q); return ciz(f, q, S)
    if k < 0: return yuz(-1, t)
    v = ln(t, B[k], B[k]+s_l.SURE[k]); u = 1-(v*v*(3-2*v)*.7+.3*v); im = kivir(yuz(k, t), yuz(k-1, t), u) if u > 0 else yuz(k, t)
    def el(c, q):                                                                           # önceki sayfadaki kız yeni sayfa kalkarken silinir, birden kaybolmaz
        if k > 0 and t < B[k]+.24: w = ln(t, B[k-1], B[k-1]+s_l.SURE[k-1]); s_l.ceviren(c, q, k-1, 1-(w*w*(3-2*w)*.7+.3*w), len(G), 1-sm(t, B[k], B[k]+.24))
        s_l.ceviren(c, q, k, u, len(G), 1-sm(t, B[k]+1.15, B[k]+1.62) if k == len(G)-1 else 1.)
    _sus(999); return s_l.ustune(im, el, t, S)
def kare(t, S=1.):
    B = s_l.ger_bas(); son = B[-2]+s_l.SURE[-1]
    if t < B[0]: im = ham(t, S)
    elif t < son: im = geri(t, S)
    else: _sus(999); im = ciz(s_l.kare_son, t, S)
    return isikla(im)
if __name__ == '__main__': print([(round(q[0], 2), getattr(q[1], '__name__', '?'), q[2]) for q in P]); print('geri', [round(q, 2) for q in s_l.ger_bas()], 'perde', s_l.t_perde(), 'son', SON)
