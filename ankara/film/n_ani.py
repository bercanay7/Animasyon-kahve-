"""Hatırlama planları: anlatıcı bir yüzü geri çağırınca o yüzün ilk göründüğü an, kenarları solmuş hâlde bir nefes görünür."""
from ortak import *
import s_cd, n_fener, n_kosova
from kurgu import harita
def solgun(A, S, u=1.):
    """Kenarlar krem beze solar: şimdi değil, hatırlanan."""
    h, w = A.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]; r = np.hypot((xx-w/2)/(w*.56), (yy-h*.48)/(h*.62)); m = np.clip((r-.62)/.46, 0, 1); m = (m*m*(3-2*m)*.92*u)[..., None]
    g = A.astype(np.float32); y = g.mean(2, keepdims=True); g = g*.86+y*np.array([1.06, 1.0, .88], np.float32)*.14; return np.clip(g*(1-m)+np.array([244, 232, 204], np.float32)*m, 0, 255).astype(np.uint8)
_oda = kareci(s_cd.sahne)
def _odada(t, S, kz, ad):
    s_cd.KZ, s_cd.KZ_AD = kz, ad
    try: return _oda(float(t), S)
    finally: s_cd.KZ = s_cd.KZ_AD = None
def kusak(t, S=1.):
    """E06: kapıda kuşağı bağlayan ağabey, Süleyman."""
    a, e = ykel('E06', 'hani')-.30, ykel('E06', 'en iyi')+.2; u = ln(t, a, e); return solgun(_odada(kel('C05', 'vardı')+.35+1.05*u, S, (1640, 640-6*u, 1.72+.10*u), ('Süleyman', 1800, 784, SUL, sm(t, a+.25, a+.75))), S)
def kapi(t, S=1.):
    """H05: kapıda duran öteki ağabey, İsa."""
    a, e = y0('H05')-1.45, ykel('H05', 'nasıl')-.05; u = ln(t, a, e); return solgun(_odada(kel('C05', 'İsa')-.30+1.25*u, S, (1846, 575, 2.12+.12*u), ('İsa', 1992, 682, ISA, sm(t, y0('H05')-.15, y0('H05')+.35))), S)
def bey(t, S=1.):
    """K01: onu bir zamanlar sofrasına alan bey."""
    a = ykel('K01', 'onu bir')-.30; return solgun(n_fener.kare(ykel('I13', 'sofrasına')+.9+(t-a), S), S)
def at_(t, S=1.):
    """O04: baştaki at, kova, turuncu yen; yüz hâlâ karenin dışında."""
    a = y0('O04')-1.0; return solgun(n_kosova.kare(ykel('L01', 'vardı', True)+.05+.75*(t-a), S), S)
