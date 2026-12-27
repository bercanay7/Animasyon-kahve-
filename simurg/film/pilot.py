"""Pilot: A01-A04, C01-C05, D01-D05 (tahmini saat; anlatım altyazıda)."""
from saat import *; import saat
PID = ['A01', 'A02', 'A03', 'A04', 'C01', 'C02', 'C03', 'C04', 'C05']
tahmin(PID, dict(A01=1.1, A02=.8, A03=.9, A04=.8, C01=1.5, C02=1.0, C03=.5, C04=.7, C05=.5, son=2.))
import s_a, s_c
def kare(t, S=1.):
    k = s_a.kare_a(t) if t < Z['C01'][0]-1.7 else s_c.kare_c(t); im = k.pisir()
    if S != 1.: import cv2; im = cv2.resize(im, (int(1920*S), int(1080*S)), interpolation=cv2.INTER_AREA)
    return im
