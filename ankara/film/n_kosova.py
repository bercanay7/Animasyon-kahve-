"""L01: Kosova. Otağın önü, duvardaki gölge, kuşağın Bayezid'e geçişi. Sonra kamera sağa, atını sulayan birine kayar ama yüzünden önce durur: turuncu bir kol, bir kova. O08'de aynı hareket yüzüne kadar gider."""
from ortak import *
import s_l, kurgu
from s_h import kf
def T0(): return y0('L01')-1.2
_H = None
def y0_kar(): return ykel('L01', 'O gün orada')-.25                                             # kamera Bayezid'den ayrılır
def eski_an(t):
    global _H
    if _H is None:
        K = ykel; _H = kurgu.harita([(T0(), 659.25), (K('L01', "Kosova'da"), kel('L01', 'Kosova')-.05), (K('L01', 'babası'), kel('L01', 'ama')-.15), (K('L01', 'öldürdüler'), s_l.T_goz()+.35), (K('L01', 'taht'), s_l.T_bay()+.25), (K('L01', 'ona'), s_l.T_bay()+1.15), (y0_kar(), s_l.T_bay()+2.0), (y0_kar()+9., s_l.T_yak()+.02)])
    return _H(t)
SON_KAM = (2392, 560, 1.06)                                                                # kuşak: O08 de buradan başlar
KOL_KAM = (3440, 640, 1.36)                                                                # turuncu kol, kova, at; yüz karenin dışında
def sahne(t, S):
    q = eski_an(t); a = ykel('L01', 'ona')
    if q > s_l.T_goz()+.3: u = sm(t, a-.2, y0_kar()+.2); c = s_l.serit_cam(q); k = tuple(lerp(x, y, u) for x, y in zip(c, SON_KAM)); v = sm(t, y0_kar(), ykel('L01', 'vardı', True)+.35); s_l.KAM[0] = tuple(lerp(x, y, v) for x, y in zip(k, KOL_KAM)) if t > a-.2 else None
    try: return s_l.sahne(q, S)
    finally: s_l.KAM[0] = None
kare = kareci(sahne)
