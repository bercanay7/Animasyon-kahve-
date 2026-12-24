"""F: altın masal ve merhamet. F08'in başına kadar s_F1, sonrası s_F2 (sınır: A('F08')-.35, iki dosya aynı kareyi çizer).
s_F2 henüz yoksa F1'in son karesi durur. DON_YUZ (donma 2) s_F2'den okunur, ilk istendiğinde yüklenir."""
from zaman import A
SINIR = A('F07@aldı')+.40                         # s_F2_ad.tB0: "Benim adımdı" planından başlayarak s_F2
def _f2():
    try: import s_F2; return s_F2
    except ModuleNotFoundError as e:
        if e.name != 's_F2': raise
def __getattr__(ad):
    if ad == 'DON_YUZ': return getattr(_f2(), 'DON_YUZ', None)
    raise AttributeError(ad)
def kare(t, don=None):
    m = None if t < SINIR else _f2()
    if m is not None: return m.kare(t, don)
    import s_F1; return s_F1.kare(min(t, SINIR-1e-3), don)
