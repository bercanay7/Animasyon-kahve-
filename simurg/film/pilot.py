"""Pilot: A01-A04 (ilk cümle), C01-C05, D01-D05 (tahmini saat; anlatım altyazıda)."""
from saat import *; import saat, sys
PID = ['A01', 'A02', 'A03', 'A04', 'C01', 'C02', 'C03', 'C04', 'C05', 'D01', 'D02', 'D03', 'D04', 'D05']; SOZ['A04'] = SOZ['A04'].split('. ')[0]+'.'
tahmin(PID, dict(A01=1.1, A02=.8, A03=.9, A04=.8, C01=1.5, C02=1.0, C03=.5, C04=.7, C05=.5, D01=1.0, D02=1.6, D03=2.3, D04=2.1, D05=2.3, son=7.))
import s_a, s_c, s_d
def kare(t, S=1.):
    k = s_a.kare_a(t) if t < Z['C01'][0]-1.7 else s_c.kare_c(t) if t < s_d.T4() else s_d.kare_d4(t) if t < s_d.T5() else s_d.kare_d5(t, True); im = k.pisir()
    if S != 1.: import cv2; im = cv2.resize(im, (int(1920*S), int(1080*S)), interpolation=cv2.INTER_AREA)
    return im
if __name__ == '__main__': print({k: v for k, v in Z.items()}, SON, s_d.tl(), s_d.tp(), s_d.T4(), s_d.T5())
