"""Bütün film. Ses gelince saat.yukle('zaman.json'); o zamana kadar tahmini saat."""
from saat import *; import saat, os, numpy as np
PID = list(SOZ); _j = os.path.join(YER, 'zaman.json')
ARA = dict(A01=1.1, A02=.8, A03=.9, A04=.8, A05=1.4, B01=1.6, B02=1.4, B03=1.0, C01=2.2, C02=1.0, C03=.5, C04=.7, C05=.5, D01=1.0, D02=1.6, D03=2.3, D04=2.1, D05=2.3, D06=2.0, D07=1.3, D08=.9, E01=1.6, E02=.8, E03=9.5, son=6.)
saat.yukle(_j) if os.path.exists(_j) else tahmin(PID, ARA)
import s_a, s_b, s_c, s_d, s_e, s_f0, s_f1, s_f2, s_f3, s_g, s_h
def kat(a, b, g): g = g*g*(3-2*g); return (a*(1-g)+b*g).astype(np.uint8)
def sec(t):
    if t < Z['A05'][0]-1.5: return s_a.kare_a(t)
    if t < Z['C01'][0]-1.7: return s_b.kare_b(t)
    if t < s_d.T4(): return s_c.kare_c(t)
    if t < s_d.T5(): return s_d.kare_d4(t)
    if t < s_e.T6(): return s_d.kare_d5(t)
    if t < s_e.T7(): return s_e.kare_e(t)
    if t < Z['F01'][0]-1.5: return s_f0.kare_f0(t)
    if t < s_f1.T10(): return s_f1.kare_f1(t)
    if t < Z['F03'][0]-.8: return s_f1.kare_f2(t)
    if t < Z['F04'][0]-1.8: return s_f1.kare_f3(t)
    if t < Z['F05'][0]-1.9: return s_f2.kare_f4(t)
    if t < Z['F07'][0]+.1: return s_f2.kare_f5(t)
    if t < Z['F08'][0]+.3: return s_f3.kare_f7(t)
    if t < Z['F09'][0]-.2: return s_f3.kare_f8(t)
    if t < Z['G01'][0]-1.3: return s_f3.kare_f9(t)
    if t < s_g.T11(): return s_g.kare_g(t)
    if t < Z['H10'][0]-.6: return s_h.kare_h(t)
    return s_h.kare_son(t)
def kare(t, S=1.):
    im = sec(t).pisir(); q = s_e.T7()-.35
    if q < t < q+.35: im = kat(im, s_f0.kare_f0(t).pisir(), (t-q)/.35)
    q = Z['A05'][0]-1.5
    if q <= t < q+.35: im = kat(s_a.kare_a(t).pisir(), im, (t-q)/.35)                    # beyaz duvar B'nin duvarına oturur
    q = Z['C01'][0]-1.7
    if q <= t < q+.25: im = kat(s_b.kare_b(t).pisir(), im, (t-q)/.25)                    # duvarın parıltısı yumuşak söner
    q = Z['F04'][0]-1.8
    if q <= t < q+.45: im = kat(s_f1.kare_f3(t).pisir(), im, (t-q)/.45)                  # solda kalan ateş ve duman söner
    q = s_f1.T10()
    if q-.30 < t < q: im = kat(im, s_f1.kare_f2(t).pisir(), (t-q+.30)/.30)
    q = s_g.T11()
    if q <= t < q+.35: im = kat(s_g.kare_g(t).pisir(), im, (t-q)/.35)                    # perde üst üste oturur; yalnız derzler değişir
    im = s_h.cam_isigi(im, t)
    if S != 1.: import cv2; im = cv2.resize(im, (int(1920*S), int(1080*S)), interpolation=cv2.INTER_AREA)
    return im
if __name__ == '__main__': print({k: v for k, v in Z.items()}, SON)
