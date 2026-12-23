"""Karakter seslerini (kız, İzanami) ham çekimden anlatıcının tonuna getirir. python tools/karakter.py VO_KLASORU
VO_KLASORU içinde kar_kadin.mp3 ve kar_kiz.mp3 olmalı; kar_G10/G18/H06/H07.wav yazar. Sonra: tools/zaman.py VO_KLASORU CIKTI
Anlatıcının ölçüleri (H bant eğrisi, g0/gb gürlük) filmin sesinden bir kez ölçülüp buraya yazıldı; döngü olmasın diye yeniden ölçülmez."""
import sys, os, wave; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ton import *
K = sys.argv[1]; g0, gb = -24.476, -23.418
H = np.array([15.58, 16.95, 15.19, 13.61, 12.86, 13.46, 11.84, 8.2, 5.81, 2.31, 0, -.27, -5.09, -6.95, -6.13, -10.87, -15.8, -9.26, -10.81, -12.84, -14.93, -22.87])
def bol(x):                                           # iki söz: en uzun sessizlikten böl
    n = 480; e = np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0, len(x)-n, n)]); en = (0, 0); k = 0; P = []
    for i, q in enumerate(e < .004):
        if q: k += 1
        else:
            if k > en[0] and i-k > 15: en = (k, i-k//2)
            k = 0
    m = en[1]*n
    for y in (x[:m], x[m:]): a = np.where(np.abs(y) > .007)[0]; y = y[max(0, a[0]-1400):a[-1]+3500].copy(); y[:480] *= np.linspace(0, 1, 480); y[-3000:] *= np.linspace(1, 0, 3000); P.append(y)
    return P
def raf(x, ks, db, cek=None):
    X = np.fft.rfft(x); f = np.maximum(np.fft.rfftfreq(len(x), 1/SR), 1); g = db/(1+(ks/f)**4); g = g+cek[1]*np.exp(-(np.log(f/cek[0])/.35)**2) if cek else g; return np.fft.irfft(X*10**(g/20), len(x))
def isle(f, kadin):
    p, q = bol(oku(f)); y, _ = esle(np.concatenate([p, q]), H); p, q = y[:len(p)], y[len(p):]; hp = gb if kadin else g0; r = []
    p = raf(p, 4500, -5) if kadin else raf(p, 7000, -2, (320, 1)); q = raf(q, 4500, -5, (3100, -2.5)) if kadin else raf(q, 7000, -2, (320, 1))
    for x, fark in ((p, .5 if kadin else .8), (q, 1.2 if kadin else .8)): x = x*10**((hp+fark-gur(x))/20); x = np.where(np.abs(x) > .7, np.sign(x)*(.7+.28*np.tanh((np.abs(x)-.7)/.28)), x); y = oda(x, .9 if kadin else .5, .26 if kadin else .12, 2200 if kadin else 2800); r.append(y*10**((hp+fark-gur(y))/20))
    return r
for f, ad in (('kar_kadin', ('G10', 'G18')), ('kar_kiz', ('H06', 'H07'))):
    for x, k in zip(isle(f'{K}/{f}.mp3', f == 'kar_kadin'), ad):
        with wave.open(f'{K}/kar_{k}.wav', 'wb') as W: W.setnchannels(1); W.setsampwidth(2); W.setframerate(SR); W.writeframes((x.clip(-1, 1)*32767).astype(np.int16).tobytes())
        print(k, round(len(x)/SR, 2), 'sn', round(gur(x), 1), 'dB')
