"""Açılışın kaba sesi: Piper okuması + kodla yapılan efektler. python acilis_ses.py OKUMA_KLASORU CIKTI.wav"""
import numpy as np, sys, wave
from scipy.signal import butter, sosfilt, resample_poly
SR = 48000; SURE = 28.0; N = int(SR*SURE); rs = np.random.RandomState(2); Y = np.zeros((N, 2)); t_ = lambda s: np.arange(int(SR*s))/SR
bp = lambda x, a, b, o=2: sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x); lp = lambda x, a, o=2: sosfilt(butter(o, a, 'low', fs=SR, output='sos'), x); hp = lambda x, a, o=2: sosfilt(butter(o, a, 'high', fs=SR, output='sos'), x)
def koy(x, t, g=1., pan=0., oda=0.):
    i = int(t*SR); x = np.asarray(x)*g
    if oda:                                 # küçük taş oda
        n = int(SR*1.6); ir = rs.normal(0, 1, (n, 2))*np.exp(-np.arange(n)/SR/.32)[:, None]; ir = np.stack([lp(ir[:, k], 3800) for k in (0, 1)], 1); ir /= np.sqrt((ir**2).sum(0)); L = len(x)+n; F = np.fft.rfft(x, L); w = np.stack([np.fft.irfft(F*np.fft.rfft(ir[:, k], L), L) for k in (0, 1)], 1); y = w*oda; y[:len(x)] += np.stack([x, x], 1)*(1-oda*.4)
    else: y = np.stack([x, x], 1)
    y = y*[1-max(pan, 0), 1+min(pan, 0)]; n = min(len(y), N-i); Y[i:i+n] += y[:n]
def oku(f):
    w = wave.open(f); x = np.frombuffer(w.readframes(w.getnframes()), np.int16)/32768.; return resample_poly(x, SR, w.getframerate())
SES = [('0_001', .45), ('0_003', 4.95), ('0_005', 6.95), ('0_008', 12.0), ('0_010', 13.55), ('0_013', 24.3)]
import os
if os.environ.get('SESSIZ'): SES = []
for a, t in SES: x = oku(f'{sys.argv[1]}/{a}.wav'); koy(x*.95, t, 1.15, 0, .07)
# oda tonu
koy(lp(rs.normal(0, 1, N), 180)*.02, 0)
# ninni: müzik kutusu, ısırıkta kesilir
def kutu(f, s=1.6): t = t_(s); return sum(g*np.sin(2*np.pi*f*k*t)*np.exp(-t*d) for k, g, d in ((1, 1, 2.6), (2.01, .35, 4.5), (3.98, .28, 7), (6.2, .10, 12)))*np.minimum(1, t*400)
NOTA = {'a': 440., 'c': 523.25, 'd': 587.33, 'e': 659.26, 'f': 698.46, 'g#': 415.3, 'b': 493.88}
for n, t in zip(['e', 'c', 'a', 'c', 'd', 'b', 'g#'], [.05, .52, .99, 1.46, 1.93, 2.40, 2.95]): koy(kutu(NOTA[n]*2, 1.5)[:int(SR*max(.2, min(1.5, 4.12-t)))], t, .062, .25*np.sin(t*3), .35)
# hırıltı: çene açılırken yükselir
t = t_(2.75); h = np.cumsum(26+5*np.sin(t*2.1)+rs.normal(0, 3, len(t)))/SR; tit = np.maximum(0, np.sin(2*np.pi*h))**1.5; x = bp(rs.normal(0, 1, len(t)), 70, 420)*tit+.5*bp(rs.normal(0, 1, len(t)), 500, 1400)*tit**2*.4; koy(x*np.interp(t, [0, .5, 1.7, 2.45, 2.75], [0, .25, .8, 1., 0]), 1.35, .62, .25, .12)
# perde: ağır kumaş açılır, halkalar tıkırdar
t = t_(1.5); z = bp(rs.normal(0, 1, len(t)), 180, 2600)*np.sin(np.pi*t/1.5)**1.6*(1+.5*bp(rs.normal(0, 1, len(t)), 2, 9)*6); koy(z, 1.1, .17, -.3, .1); koy(z[::-1], 1.18, .15, .35, .1)
for i in range(9): t = t_(.12); koy((np.sin(2*np.pi*(2300+90*i)*t)+.6*np.sin(2*np.pi*(3710+70*i)*t))*np.exp(-t*60), 1.2+i*.085+rs.uniform(0, .02), .035, -.4+.1*i, .2)
# atılış ve kapanış
t = t_(.42); koy(bp(rs.normal(0, 1, len(t)), 200, 1600)*np.sin(np.pi*t/.42)**3, 3.76, .55, -.1); t = t_(.5)
koy(np.sin(2*np.pi*(62*t+20*(1-np.exp(-t*30))/30*3))*np.exp(-t*13), 4.15, .7); koy(bp(rs.normal(0, 1, len(t)), 180, 1300)*np.exp(-t*34)+.8*np.sin(2*np.pi*(196*t+10*(1-np.exp(-t*40))/40))*np.exp(-t*30)+.4*np.sin(2*np.pi*318*t)*np.exp(-t*44), 4.15, .55, 0, .22); koy(bp(rs.normal(0, 1, len(t)), 300, 2200)*np.sin(np.pi*np.minimum(1, t/.42))**2*np.exp(-t*7), 4.19, .22, .2, .15)  # tahta ve kumaş, metal değil
# saat, kapı
for i, tt in enumerate(np.arange(7.0, 12.9, .94)): t = t_(.06); koy(bp(rs.normal(0, 1, len(t)), 1800 if i % 2 else 1300, 4200)*np.exp(-t*140), tt, .20, -.35, .30)
t = t_(1.35); f = np.cumsum(210+90*np.sin(t*2.2)+55*np.sin(t*7.3)+30*rs.normal(0, 1, len(t)).cumsum()/np.sqrt(np.arange(1, len(t)+1)))/SR; dis = (np.mod(np.cumsum(38+22*np.sin(t*3.1))/SR, 1) < .25)*1.; koy(bp(np.sign(np.sin(2*np.pi*f))*lp(dis, 900), 350, 2600)*np.sin(np.pi*t/1.35)**.7, 10.35, .085, -.3, .5)
t = t_(1.6); koy(lp(rs.normal(0, 1, len(t)), 500)*np.sin(np.pi*t/1.6)**2, 10.7, .12, -.3)                                       # açılan kapıdan hava
t = t_(.35); koy(np.sin(2*np.pi*120*t)*np.exp(-t*20)+.4*bp(rs.normal(0, 1, len(t)), 400, 1900)*np.exp(-t*46), 16.62, .22, .1, .2)  # kapı kapanır
# sayfa
for tt, g in ((14.2, .2), (17.3, .16)): t = t_(.38); koy(hp(rs.normal(0, 1, len(t)), 2200)*np.sin(np.pi*t/.38)**2*(1+.6*np.sin(t*90)), tt, g*.6, .2, .1)
t = t_(.55); koy(bp(rs.normal(0, 1, len(t)), 900, 4200)*np.sin(np.pi*t/.55)**2, 19.05, .06, .2)                                 # (kalem yok)
# alttan gelen ses: karanlık
t = t_(7.2); koy((np.sin(2*np.pi*55*t)+.6*np.sin(2*np.pi*82.6*t+.6*np.sin(t*.9))+.35*np.sin(2*np.pi*110.4*t))*np.minimum(1, t/2.2)*np.minimum(1, (7.2-t)/.05)*.5, 19.75, .16)
for tt in np.arange(20.9, 26.6, 1.12):
    for d, g in ((0, 1.), (.24, .7)): t = t_(.3); koy(np.sin(2*np.pi*(46*t+14*(1-np.exp(-t*28))/28))*np.exp(-t*15), tt+d, .55*g)
# mum: kapıdan gelen hava söndürür
t = t_(.7); koy(bp(rs.normal(0, 1, len(t)), 250, 1500)*np.sin(np.pi*np.minimum(1, t/.7))**2, 10.72, .40, -.2, .15); t = t_(.5); koy(hp(rs.normal(0, 1, len(t)), 3500)*np.exp(-t*9)*np.minimum(1, t*30), 11.2, .05, 0, .2)
# ip kâğıda düşer
for tt, g in ((19.5, .5), (19.62, .3), (19.75, .2)): t = t_(.1); koy(bp(rs.normal(0, 1, len(t)), 300, 1800)*np.exp(-t*60), tt, .14*g, .1, .1)
# sayfanın arkasından ışık: cam gibi kabaran akor
t = t_(4.0); z = sum(np.sin(2*np.pi*f*t+.8*np.sin(t*(1.1+i*.3)))*g for i, (f, g) in enumerate([(220, 1), (329.6, .7), (440, .5), (523.3, .45), (659.3, .25)])); koy(z*np.sin(np.pi*np.minimum(1, t/4))**1.4, 20.7, .035, 0, .5)
# makas
for tt, g in ((24.05, .35), (26.86, 1.)): t = t_(.5); y = hp(rs.normal(0, 1, len(t)), 3000)*np.interp(t, [0, .10, .115, .14, .5], [.05, .5, 1.4, .1, 0]); y += .5*np.sin(2*np.pi*4300*t)*np.exp(-np.maximum(0, t-.11)*28)*(t > .11)+.3*np.sin(2*np.pi*6120*t)*np.exp(-np.maximum(0, t-.11)*36)*(t > .11); koy(y, tt, .30*g, .1, .22)
i = int(27.02*SR); Y[i:] *= np.exp(-np.arange(N-i)/SR*3.2)[:, None]; Y = np.tanh(Y*1.25)*.86; w = wave.open(sys.argv[2], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((Y.clip(-1, 1)*32767).astype(np.int16).tobytes()); print('tamam', np.abs(Y).max())
