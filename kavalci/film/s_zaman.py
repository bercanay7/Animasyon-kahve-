"""Sesin de bildiği görüntü anları (çizim motorunu yüklemeden)."""
import math; from saat import Z, sz, AN
ss = lambda u: (lambda v: v*v*(3-2*v))(min(1., max(0., u)))
TK = sz('B07', 'Ama')-.15; DURB = [Z['B0%d' % i][0]-.42 for i in (2, 3, 4, 5)]; SF, SP, SI = sz('C01', 'fare')+.05, sz('C01', 'Para')+.05, sz('C01', 'intikam')+.05
def gecisler():
    """yirmi sekiz pencerenin ekran ortasından geçtiği anlar"""
    T2 = Z['C02'][0]-.35; a, b = T2+.25, Z['C02'][1]-.05; f = lambda t: (lambda u: ss(ss(u)*.5+u*.5)*28)(min(1, max(0, (t-a)/(b-a)))); O = []; t = a; k = 1
    while t < b+.01 and k <= 28:
        if f(t) >= k-.002: O.append(t); k += 1
        else: t += .002
    return O
_ar = [1.05, 1.0, .92, .84, .74, .64, .54, .46, .40]; CAMT = [AN['geri']+.15+sum(_ar[:i]) for i in range(10)]   # üst üste binen on camın geliş anları
