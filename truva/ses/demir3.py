"""Filmin imza sesi, üçüncü yapım. Yapay kipler yerel dinleyicide hep "gitar teli" ya da "davul" okundu; metal artık gerçek kayıt.
Kayıtlar: "100 CC0 metal and wood SFX" (rubberduck, OpenGameArt, CC0). Yavaşlatılıp ağırlaştırılır, her sekmede başka vuruş kullanılır (ağır silah tahtaya düşer, seker, kayıp durur), tahta karnın yankısından geçer, altında tahta gövde.
python demir3.py CIKTI_KLASORU  -> silah_1..5.wav (48 kHz, tek kanal; asıl vuruş dosyanın .020 saniyesinde)"""
import sys, os, functools, numpy as np
from scipy.signal import fftconvolve
import demir2 as D
SR = D.SR; K = '/tmp/claude-0/s/168265060195/scratchpad/truva/ses/dis/oga/tahta_metal'
VURUS = ['metal_hit_03', 'metal_hit_02', 'metal_hit_04', 'metal_hit_05', 'metal_hit_01', 'metal_slam_01']; TAHTA = ['wood_slam_01', 'wood_slam_02', 'wood_hit_01', 'wood_hit_03', 'wood_falling_01', 'wood_hammer_01']
@functools.lru_cache(None)
def ornek(ad): x = D.oku(f'{K}/{ad}.ogg'); e = np.abs(x); i = int(np.argmax(e > .18*e.max())); x = x[max(0, i-int(.002*SR)):]; return x/np.abs(x).max()
def hiz(x, p): n = int(len(x)/p); return np.interp(np.arange(n)*p, np.arange(len(x)), x)      # p<1: yavaş, kalın, ağır
SEK = {1: ((.0, 1.), (.150, .52), (.236, .30), (.292, .17)), 2: ((.0, 1.), (.176, .46), (.262, .33), (.318, .15)), 3: ((.0, 1.), (.132, .62), (.270, .30), (.338, .20), (.384, .10)), 4: ((.0, 1.), (.162, .40), (.246, .42), (.330, .18)), 5: ((.0, 1.), (.190, .55), (.284, .26), (.340, .16))}
VAR = dict(p=.62, pd=.06, sec=0, gf=.35, pf=.62, tf=.10, kg=1.6, w=.9, pw=.70, tsec=0, ust=6500., alt=70., kuru=.35, tiz=0.)
def silah(no, q=VAR):
    r = np.random.default_rng(700+no*13); N = int(1.9*SR); y = np.zeros(N); b = np.zeros(N); o = int(.020*SR)
    for i, (t0, g) in enumerate(SEK[no]):
        x = hiz(ornek(VURUS[(int(q['sec'])+(no-1 if i else (no-1) % 3)+i) % (3 if i == 0 else 5)]), q['p']*(1+q['pd']*r.normal())*(1.+.10*(i > 0))); i0 = o+int(t0*SR); y[i0:i0+len(x)] += x[:N-i0]*g
        w = hiz(ornek(TAHTA[(int(q['tsec'])+i) % 6]), q['pw']*(1+.05*r.normal())); b[i0:i0+len(w)] += w[:N-i0]*g**1.4
    f = hiz(ornek('metal_falling_01'), q['pf']*(1+.04*r.normal())); i0 = o+int((SEK[no][1][0]+q['tf'])*SR); f = f[:N-i0]*np.exp(-np.arange(len(f[:N-i0]))/(.30*SR)); y[i0:i0+len(f)] += f*q['gf']
    k = D.karin(r, .8, q['kg']); m = fftconvolve(y, k)[:N]; m = m/np.abs(m).max()+q['kuru']*y/np.abs(y).max(); b = fftconvolve(b, D.karin(r, .6, q['kg']*.7))[:N]; b /= np.abs(b).max(); t = np.arange(int(1.3*SR))/SR; kuy = D.suz(r.normal(size=len(t)), 85, 260)*np.exp(-t/.24)*.020
    y = m+b*q['w']; y = y+fftconvolve(y, kuy)[:N]*.5; y = D.yuk(D.alc(y, q['ust']), q['alt'], 2); y *= np.minimum(1, (N-np.arange(N))/(.6*SR)); return np.tanh(y/np.abs(y).max()*1.3)*.86
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for no in SEK: D.yaz(silah(no), f'{sys.argv[1]}/silah_{no}.wav')
