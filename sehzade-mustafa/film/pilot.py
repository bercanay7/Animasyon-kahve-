"""Pilot: açılış. Ses yok sayılır, saat tahminidir."""
from film import *
from film import kare as _k
SURE = s1('A14')+7.2
def kare(t, S=1.):
    im = _k(t, S); f = min(1, t/.5)*min(1, max(0, (SURE-t)/1.0)); return im if f >= 1 else (im*f).astype(np.uint8)
SON = {'t': SURE}
