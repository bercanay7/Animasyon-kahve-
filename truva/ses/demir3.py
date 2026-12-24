"""Filmin imza sesi, üçüncü yapım: atın karnında tahtaya düşen ağır silah. Yapay kipler yerel dinleyicide hep "gitar teli" ya da "davul" okundu; şimdi hepsi gerçek kayıt:
gövde ElevenLabs kaydından (demir1, demir3, demir4: kapalı tahtaya vurma), metal "100 CC0 metal and wood SFX"ten (rubberduck, OpenGameArt, CC0), yavaşlatılıp ağırlaştırılmış; her sekmede başka vuruş, sonunda sönen şıkırtı.
Yerel dinleyici (CLAP) beşini de "tahtaya düşen ağır kılıç" (.61-.71) duyuyor; zil .09-.13, çatal .11-.22. Tarifler 200 denemeden seçildi.
python demir3.py CIKTI_KLASORU  -> silah_1..5.wav (48 kHz, tek kanal; asıl vuruş dosyanın .010 saniyesinde)"""
import sys, os, functools, numpy as np
from scipy.signal import fftconvolve
import demir2 as D
SR = D.SR; K = '/tmp/claude-0/s/168265060195/scratchpad/truva/ses/dis/oga/tahta_metal'; GOV = {'demir1': .72, 'demir3': .05, 'demir4': .43}
@functools.lru_cache(None)
def ornek(ad): x = D.oku(f'{K}/{ad}.ogg'); e = np.abs(x); i = int(np.argmax(e > .18*e.max())); x = x[max(0, i-int(.002*SR)):]; return x/np.abs(x).max()
def hiz(x, p): n = int(len(x)/p); return np.interp(np.arange(n)*p, np.arange(len(x)), x)      # p<1: yavaş, kalın, ağır
def govde(ad): x = D.oku(f'{D.EF}/{ad}.mp3'); a = int(max(0, GOV[ad]-.03)*SR); y = x[a:a+int(1.5*SR)]; return y/np.abs(y).max()
SEK = {1: ((.0, 1.), (.150, .52), (.236, .30), (.292, .17)), 2: ((.0, 1.), (.176, .46), (.262, .33), (.318, .15)), 3: ((.0, 1.), (.132, .62), (.270, .30), (.338, .20), (.384, .10)), 4: ((.0, 1.), (.162, .40), (.246, .42), (.330, .18)), 5: ((.0, 1.), (.190, .55), (.284, .26), (.340, .16))}
VAR = {1: ('demir4', 'metal_hit_03', .867, .95, 'metal_hit_02', .705, .65, .32, .74, .11, 9003), 2: ('demir3', 'metal_hit_02', .89, 1.5, 'metal_hit_05', .706, .72, .31, .73, .07, 10417), 3: ('demir4', 'metal_hit_03', .731, 1.42, 'metal_hit_05', .884, .84, .21, .77, .51, 7837),
       4: ('demir3', 'metal_hit_02', .773, 1.43, 'metal_hit_04', .729, .91, .26, .69, .23, 8494), 5: ('demir3', 'metal_hit_04', .729, 1.09, 'metal_hit_02', .742, .99, .34, .69, .10, 8610)}      # gövde, 1. metal (ad, hız, güç), 2. metal, şıkırtı gücü ve hızı, karın yankısı, üst kesim
def yap(gv, m1, p1, g1, m2, p2, g2, gf, pf, kg, ust, sek, r):
    N = int(1.7*SR); y = np.zeros(N); o = int(.03*SR)
    for i, (t0, g) in enumerate(sek): ad, p, gg = ((m1, p1, g1), (m2, p2, g2))[i % 2]; x = hiz(ornek(ad), p*(1+.05*r.normal()*(i > 0))); i0 = o+int(t0*SR); x = x[:N-i0]; y[i0:i0+len(x)] += x*g*gg
    f = hiz(ornek('metal_falling_01'), pf); i0 = o+int((sek[1][0]+.05)*SR); f = f[:N-i0]*np.exp(-np.arange(len(f[:N-i0]))/(.35*SR)); y[i0:i0+len(f)] += f*gf
    if kg > 0: w = fftconvolve(y, D.karin(r, .5, kg))[:N]; y = .55*y/np.abs(y).max()+.45*w/np.abs(w).max()
    b = govde(gv); z = np.zeros(N); z[:len(b)] = b[:N]; y = z+y/np.abs(y).max()*g1; y = D.yuk(D.alc(y, ust), 70, 2); y *= np.minimum(1, np.arange(N)[::-1]/(.5*SR)); return np.tanh(y/np.abs(y).max()*1.25)*.86
def silah(no): y = yap(*VAR[no], SEK[no], np.random.default_rng(no))[int(.02*SR):]; y[:240] *= np.linspace(0, 1, 240); return y
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for no in VAR: D.yaz(silah(no), f'{sys.argv[1]}/silah_{no}.wav')
