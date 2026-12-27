"""Bütün film. Ses gelince saat.yukle('zaman.json'); o zamana kadar tahmini saat."""
from saat import *; import saat, os
PID = list(SOZ); _j = os.path.join(YER, 'zaman.json')
ARA = dict(A01=1.1, A02=.8, A03=.9, A04=.8, A05=1.4, B01=1.6, B02=1.4, B03=1.0, C01=2.2, C02=1.0, C03=.5, C04=.7, C05=.5, D01=1.0, D02=1.6, D03=2.3, D04=2.1, D05=2.3, D06=2.0, D07=1.3, D08=.9, E01=1.6, E02=.8, E03=9.5, son=6.)
saat.yukle(_j) if os.path.exists(_j) else tahmin(PID, ARA)
import s_a, s_b, s_c, s_d
def kare(t, S=1.):
    k = s_a.kare_a(t) if t < Z['A05'][0]-1.5 else s_b.kare_b(t) if t < Z['C01'][0]-1.7 else s_c.kare_c(t) if t < s_d.T4() else s_d.kare_d4(t) if t < s_d.T5() else s_d.kare_d5(t, False); im = k.pisir()
    if S != 1.: import cv2; im = cv2.resize(im, (int(1920*S), int(1080*S)), interpolation=cv2.INTER_AREA)
    return im
if __name__ == '__main__': print({k: v for k, v in Z.items()}, SON)
