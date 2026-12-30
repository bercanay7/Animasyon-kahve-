"""O08: L01'in son karesi. Kemer Bayezid'e uzanır; kenardaki turuncu yen bu kez bir insandır: Yakub, atını suluyor. Haberci gelir."""
from ortak import *
import s_l, kurgu, n_kosova
from s_h import kf
K = lambda s, son=False: ykel('O08', s, son)
def T0(): return y0('O08')-1.6
_H = None
def eski_an(t):
    global _H
    if _H is None: _H = kurgu.harita([(T0(), s_l.T_bay()+2.0), (K('Yakub')-.40, s_l.T_yak()+.02), (K('Yakub')+.75, s_l.T_yak()+1.05), (K('haberi'), kel('L02', 'haberi')), (K('Adam')-.15, s_l.T_l3()+.02), (K('"Gel'), kel('L03', '"Gel')), (y1('O08'), s_('L03')), (y0('O09')-.45, kurgu.EB('L04')-1.9)])
    return _H(t)
def sahne(t, S):
    q = eski_an(t); a = K('Yakub')-.40; v = sm(t, T0(), a); A = n_kosova.SON_KAM; A = (A[0]+34*v, A[1], A[2]+.03*v); u = sm(t, a, a+1.15); s_l.KAM[0] = tuple(lerp(x, y, u) for x, y in zip(A, s_l.serit_cam(q))) if u < 1 else None
    try: return s_l.sahne(q, S)
    finally: s_l.KAM[0] = None
def kare(t, S=1.):
    b, L, d = sahne(t, S); q = eski_an(t); return isikla(b, L, q, S, d if d is None else topla(ruzgar(q, S, L['ruz']), d))      # rüzgârın saati sonraki sahneyle aynı: ek yerinde ışık sıçramaz
