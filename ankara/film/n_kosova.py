"""L01: Kosova. Otağın önü, duvardaki gölge, kuşağın Bayezid'e geçişi. Kare Bayezid'de kesilir; sağ kenarda atını sulayan birinin turuncu yeni kalır (O08'de kamera devam eder)."""
from ortak import *
import s_l, kurgu
from s_h import kf
def T0(): return y0('L01')-1.2
_H = None
def eski_an(t):
    global _H
    if _H is None:
        K = ykel; _H = kurgu.harita([(T0(), 659.25), (K('L01', "Kosova'da"), kel('L01', 'Kosova')-.05), (K('L01', 'babası'), kel('L01', 'ama')-.15), (K('L01', 'öldürdüler'), s_l.T_goz()+.35), (K('L01', 'taht'), s_l.T_bay()+.25), (K('L01', 'ona'), s_l.T_bay()+1.15), (y1('L01'), s_l.T_bay()+2.0), (y1('L01')+3., s_l.T_bay()+2.9)])
    return _H(t)
SON_KAM = (2392, 560, 1.06)                                                                # L01'in son karesi, O08'in ilk karesi
def sahne(t, S):
    q = eski_an(t); a = ykel('L01', 'ona')
    if q > s_l.T_goz()+.3: u = sm(t, a-.2, y1('L01')+1.0); c = s_l.serit_cam(q); s_l.KAM[0] = tuple(lerp(x, y, u) for x, y in zip(c, SON_KAM)) if t > a-.2 else None
    try: return s_l.sahne(q, S)
    finally: s_l.KAM[0] = None
kare = kareci(sahne)
