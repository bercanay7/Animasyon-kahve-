"""Altın masalın çalışan örnek kurgusu: her çağrı sözüne bağlı. Film sahnesi değildir; F1, F2, G ve M ekipleri çağrıları ve süreleri buradan alır.
python masal_ornek.py CIKTI.jpg t [t...]   (hikâye zamanı; BOY=540 hızlı)"""
import sys; from masal import *; from zaman import A
g = lambda t, a, sure: kis((t-a)/sure)
B = [('odysseus', A('F01')-.15), ('firtina', A('F04')-.25), ('tapinak', A('F05')-.15), ('kiz', A('F05@Gelirken')-.05), ('nefes', A('F05@dönüş')-.1), ('kahin', A('F06@Odisseus')-.1), ('nefes', A('F07')-.1), ('ip', A('F08')-.1), ('saz', A('F08@Bütün')-.15), ('yelken', A('F08@bensiz')-.15), ('ev', A('F08$')+.05), ('', A('F10')-.1), ('adak', A('G06')-.1), ('sehir', A('G06@Ona')-.1), ('olcu', A('G06@Bilerek')-.1), ('sehir2', A('G06@Çünkü')-.1), ('', A('G06$')+.5)]
def sahne(K, ad, kam, t, t0):
    if ad == 'odysseus': odysseus(K, kam, t, .10+.90*g(t, t0, 2.6), g(t, A('F01@Sonunda'), .8), g(t, A('F01@de'), .45), cik(g(t, A('F01@çekti'), .5)), g(t, A('F01@ve')+.1, 1.3))
    if ad == 'firtina': a, b = A('F04@yelken'), A('F04@deniz'); firtina(K, kam, t, g(t, t0, 1.3), yelken_=g(t, a, .5), kalk=kf(t, [(a, 0.), (b+.35, 1.), (b+.70, .35), (b+1.0, 1.)]), guc=.45+.75*g(t, b, .5))
    if ad == 'tapinak': tapinak(K, kam, t, g(t, t0, .8), g(t, A('F05@sorduk')-.15, .6))
    if ad == 'kiz': kiz(K, kam, t, g(t, t0, 1.7), .5+.8*g(t, A('F05@rüzgâr'), .6))
    if ad == 'nefes' and t < A('F06$'): dizi(K, kam, t, g(t, t0, .9), kf(t, [(A('F05@içimizden'), 205.), (A('F05@bir#2'), 505.), (A('F05@can'), 775.), (A('F05$'), 1440.), (A('F06@canı$'), 1712.)], git), bas={'A': (.10, 1.), 'B': (.05, -1. if t > A('F06@canı') else 1.)})
    if ad == 'kahin': c = A('F06@Sonra'); kahin(K, kam, t, g(t, t0, .9), 10*g(t, A('F06@on'), A('F06@açmadı$')-A('F06@on')), g(t, A('F06@Kâhin'), .5)*(1-g(t, c, .3)), g(t, A('F06@isim')-.05, .5))
    if ad == 'nefes' and t > A('F06$'): n = A('F07@nefes'); dizi(K, kam, t, 1., 1115., 1-cik(g(t, n, .5)), io(g(t, n+.35, .6)), io(g(t, A('F07@Benim'), .5)))
    if ad == 'ip': ip(K, kam, t, g(t, t0, .7), g(t, A('F08@iplerimi')-.3, .75), g(t, A('F08@koparıp')+.12, .55))
    if ad == 'saz': sazlik(K, kam, t, g(t, t0, 1.2))
    if ad == 'yelken': yelken(K, kam, t, .25+.75*g(t, t0, .9), g(t, A('F08@yelken'), 1.), .5*g(t, A('F08@açmalarını'), 1.6))
    if ad == 'ev': ev(K, kam, t, g(t, t0, 1.25), g(t, A('F09@evim')+.1, 2.4), g(t, A('F09@Çocuklarımı'), 2.), g(t, A('F09@yaşlı'), 3.))
    if ad == 'adak': adak(K, kam, t, g(t, t0, .9), g(t, A('G06@tanrıça'), .7), g(t, A('G06@adak'), .5))
    if ad == 'sehir': y = A('G06@yıkılır'); sehir(K, kam, t, g(t, t0, .9), kf(t, [(y-.05, 0.), (y+.75, .62)]))
    if ad == 'olcu': olcu(K, kam, t, g(t, t0, .8), g(t, A('G06@büyük'), .6), g(t, A('G06@kapınızdan'), .6))
    if ad == 'sehir2': sehir(K, kam, t, g(t, t0, .9), 0., g(t, A('G06@siz'), .8))
KD = dict(adak='olcu', sehir='olcu', sehir2='olcu')
def kare(t):
    i = max(j for j, (_, a) in enumerate(B) if a <= t); ad, t0 = B[i]; s = B[i+1][1]-t0; X, Y, z = KAM[KD.get(ad, ad)]; kam = (X, Y, z*(1+.035*g(t, t0, s))); K = zemin(kam, t); sahne(K, ad, kam, t, t0); F = parla(isikla(K, t, -.2, -.6, guc=.6, altin=.8, cam=.8)[0], .72, 16, .42); return bitir(F, int(t*30))
if __name__ == '__main__':
    import cv2; T = []
    for v in map(float, sys.argv[2:]): k = cv2.resize(kare(v), (640, 360), interpolation=cv2.INTER_AREA); cv2.putText(k, f'{v:.2f}', (8, 22), 0, .6, (0, 0, 0), 3, cv2.LINE_AA); cv2.putText(k, f'{v:.2f}', (8, 22), 0, .6, (0, 255, 255), 1, cv2.LINE_AA); T.append(k)
    while len(T) % 4: T.append(np.zeros_like(T[0]))
    cv2.imwrite(sys.argv[1], np.vstack([np.hstack(T[i:i+4]) for i in range(0, len(T), 4)]), [1, 88])
