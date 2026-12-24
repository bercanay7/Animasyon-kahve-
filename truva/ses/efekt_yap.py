"""Filmin kodla yapılan efektleri (48 kHz, tek kanal wav). Eski kayıtlar: sisifos/audio/sfx (kanalın kendi üretimleri).
python efekt_yap.py -> VERI/ses/efekt/*.wav"""
import os, subprocess, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, lfilter
SR = 48000; r = np.random.default_rng(1502); K = os.path.dirname(os.path.abspath(__file__)); O = '/tmp/claude-0/s/168265060195/scratchpad/truva/ses/efekt'; E = f'{K}/../../sisifos/audio/sfx'
def oku(ad): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{E}/{ad}.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float)
def egim(x, us, a=110., b=2400., doy=0.):
    """telefon hoparlörü 200 Hz altını çalmaz: enerjiyi orta banda eğer; doy: üst tını için doyma"""
    x = np.asarray(x, float); x = x/(np.abs(x).max()+1e-9)
    if doy: x = np.tanh(x*doy)
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR); return np.fft.irfft(X*(np.clip(f, a, b)/a)**us, len(x))
EG = dict(gicirti=(1.15, 1.6), tekerlek=(.85, 1.8), mizrak=(.75, 2.2), inilti=(1.05, 3.2), kabarma=(.75, 1.6), surgu=(.7, 1.3), surgu_kapan=(.55, 1.4), yikim_1=(.6, 0), ates=(.7, 0), firtina=(.45, 0), ruzgar=(.8, 0))
def yaz(ad, x, tepe=.8):
    if ad in EG: x = egim(x, EG[ad][0], doy=EG[ad][1])
    x = np.asarray(x, float); x = x/(np.abs(x).max()+1e-9)*tepe; n = min(len(x), int(.03*SR)); x[-n:] *= np.linspace(1, 0, n); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f64le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s16le', f'{O}/{ad}.wav'], input=x.tobytes(), check=True)
def suz(x, a, b, n=2): return sosfilt(butter(n, [a, b], 'bandpass', fs=SR, output='sos'), x)
def alc(x, f, n=2): return sosfilt(butter(n, f, 'lowpass', fs=SR, output='sos'), x)
def yuk(x, f, n=2): return sosfilt(butter(n, f, 'highpass', fs=SR, output='sos'), x)
def zarf(n, P): t = np.arange(n)/SR; return np.interp(t, [p[0] for p in P], [p[1] for p in P])
def yavas(n, hz, tohum=0): q = np.random.default_rng(tohum); k = max(4, int(n/SR*hz)+3); return np.interp(np.linspace(0, k-1, n), np.arange(k), q.uniform(-1, 1, k))
def govde(kip, n=int(.5*SR)):                          # tahta gövde: sönümlü kipler
    t = np.arange(n)/SR; h = np.zeros(n); h[0] = .25
    for f, d, g in kip: h += g*np.sin(2*np.pi*f*t)*np.exp(-t/d)
    return h
TAHTA = [(112, .09, .05), (187, .07, .06), (263, .06, .05), (402, .045, .045), (612, .03, .035), (930, .02, .025), (1410, .014, .015)]
BUYUK = [(48, .55, .05), (71, .48, .06), (103, .40, .05), (158, .30, .045), (231, .22, .03), (347, .15, .02)]
def gicir(sn, f0, f1, tohum, sert=1.):
    """ip ya da tahta gıcırtısı: tutunup kayan sürtünme darbeleri, gövdeden geçer"""
    q = np.random.default_rng(tohum); n = int(sn*SR); x = np.zeros(n); t = 0.; T = np.linspace(0, 1, 200); F = np.interp(T, [0, .35, .7, 1], [f0, f1, f1*.86, f0*.7])*(1+.12*np.interp(T, np.linspace(0, 1, 9), q.uniform(-1, 1, 9)))
    while t < sn-.02: f = np.interp(t/sn, T, F); a = np.sin(np.pi*min(1, t/sn))**.6*q.uniform(.55, 1); i = int(t*SR); x[i:i+3] += a*q.choice((1, .8)); t += (1/f)*q.uniform(.86, 1.16)
    y = fftconvolve(x, govde([(f*sert, d, g) for f, d, g in TAHTA]))[:n]; return yuk(y, 90)*zarf(n, [(0, 0), (.05, 1), (sn-.12, 1), (sn, 0)])
yaz('gicirti', gicir(2.6, 62, 118, 3)*1+.4*gicir(2.6, 91, 160, 4, 1.4))
n = int(10*SR); g = np.zeros(n)
for k, (t0, sn, f, h) in enumerate([(0, 2.3, 34, .8), (1.4, 1.9, 47, 1), (2.9, 2.4, 38, .9), (4.4, 2.0, 55, .9), (5.6, 2.6, 36, 1), (7.3, 2.4, 44, .9)]): q = gicir(sn, f, f*1.5, 20+k, .7)*h; i = int(t0*SR); g[i:i+len(q)] += q[:n-i]
rr = oku('rock_roll'); rr = np.tile(rr, 2)[:n]; tk = alc(rr, 300)*.55+suz(rr, 700, 1800)*.10; yaz('tekerlek', g/np.abs(g).max()*.8+tk/np.abs(tk).max()*.7*(1+.35*np.sin(2*np.pi*np.arange(n)/SR*.9)))
# mızrak: ıslık, tahtaya saplanış, titreyen sap
n = int(2.6*SR); t = np.arange(n)/SR; w = suz(r.normal(size=n), 500, 2600)*zarf(n, [(0, 0), (.30, .16), (.47, .55), (.49, 0), (3, 0)]); v = np.zeros(n); i = int(.49*SR); d = np.zeros(n); d[i] = 1.; v += fftconvolve(d+zarf(n, [(0, 0), (.489, 0), (.49, .10), (.51, 0), (3, 0)])*r.normal(size=n), govde(BUYUK+TAHTA))[:n]*3.2; tt = np.maximum(0, t-.49); v += .30*np.sin(2*np.pi*29*tt+1.8*np.sin(2*np.pi*29*tt))*np.exp(-tt/.42)*(t > .49); v += .10*suz(r.normal(size=n), 900, 2600)*np.exp(-tt/.03)*(t > .49); yaz('mizrak', w*.6+v)
# at inledi: içi boş dev tahta
n = int(4.2*SR); t = np.arange(n)/SR; f = np.interp(t, [0, .6, 1.8, 4.2], [58, 82, 66, 49])*(1+.012*yavas(n, 9, 5)); ph = 2*np.pi*np.cumsum(f)/SR; x = sum(np.sin(k*ph+k)*a for k, a in ((1, 1), (2, .7), (3, .5), (4, .32), (5, .22), (7, .12)))*zarf(n, [(0, 0), (.25, .8), (.9, 1), (2.2, .5), (4.2, 0)]); x += .6*gicir(4.2, 21, 44, 9, .45)*8+.18*alc(r.normal(size=n), 220)*zarf(n, [(0, 0), (.5, 1), (4.2, 0)]); yaz('inilti', fftconvolve(x, govde(BUYUK))[:n])
# yılan
n = int(3*SR); yaz('tislama', (suz(r.normal(size=n), 2800, 8500)*(.75+.25*yavas(n, 26, 2))+.5*suz(r.normal(size=n), 900, 2200))*zarf(n, [(0, 0), (.35, .7), (1.2, 1), (2.2, .6), (3, 0)]))
n = int(5*SR); su = oku('water'); su = np.pad(su, (0, max(0, n-len(su))))[:n]; al = alc(r.normal(size=n), 90, 4); yaz('kabarma', su/np.abs(su).max()*.55*zarf(n, [(0, .2), (2.2, 1), (5, .3)])+al/np.abs(al).max()*.8*zarf(n, [(0, 0), (2.4, 1), (5, 0)]))
# sürgü: tahta kayar, dayanır, kapak açılır
n = int(2.8*SR); t = np.arange(n)/SR; s = suz(r.normal(size=n), 260, 1500)*(.55+.45*np.sign(np.sin(2*np.pi*np.cumsum(17+6*yavas(n, 4, 8))/SR)))*zarf(n, [(0, 0), (.1, .5), (.75, .8), (.8, 0), (3, 0)]); d = np.zeros(n); d[int(.80*SR)] = 1; d[int(.86*SR)] = .5; v = fftconvolve(d, govde(TAHTA+[(2100, .02, .02)]))[:n]*2.6; g = np.zeros(n); q = gicir(1.5, 55, 150, 31); g[int(1.15*SR):int(1.15*SR)+len(q)] = q; yaz('surgu', fftconvolve(s, govde(TAHTA))[:n]*.8+v+g*4)
n = int(1.3*SR); d = np.zeros(n); d[int(.32*SR)] = 1; d[int(.335*SR)] = .4; s = suz(r.normal(size=n), 260, 1300)*zarf(n, [(0, .1), (.28, .9), (.32, 0), (2, 0)]); yaz('surgu_kapan', fftconvolve(s, govde(TAHTA))[:n]*.5+fftconvolve(d, govde(BUYUK+TAHTA+[(1900, .02, .03)]))[:n]*3)
# meşale
n = int(3*SR); at = oku('torches'); at = at[:n]; yaz('mesale', suz(r.normal(size=n), 120, 1400)*zarf(n, [(0, 0), (.07, 1), (.35, .35), (1, .08), (3, 0)])+at/np.abs(at).max()*.5*zarf(n, [(0, 0), (.3, 1), (3, 1)]))
# dökülen mine
n = int(4*SR); x = np.zeros(n)
for k in range(26):
    i = int(min(3.4, abs(r.gamma(2., .55)))*SR); m = int(.35*SR); tt = np.arange(m)/SR; f = r.uniform(2300, 6400); p = sum(a*np.sin(2*np.pi*f*q*tt)*np.exp(-tt/(d*r.uniform(.6, 1.2))) for q, a, d in ((1, 1, .06), (1.71, .6, .04), (2.63, .4, .025)))*r.uniform(.2, 1); x[i:i+m] += p[:n-i]
yaz('dokulme', x, .6)
# fırtına, saz
wd = np.tile(oku('wind'), 2); n = int(12*SR); sw = oku('sea'); sw = np.tile(sw, 2)[:n]; g = sum(np.pad(gicir(2.2, 30+6*k, 52+5*k, 60+k, .6), (int(t0*SR), 0)) if False else np.concatenate([np.zeros(int(t0*SR)), gicir(2.2, 30+6*k, 52+5*k, 60+k, .6), np.zeros(n)])[:n] for k, t0 in enumerate((.6, 3.1, 5.4, 8.)))
yaz('firtina', wd[:n]/np.abs(wd).max()*.6+suz(r.normal(size=n), 300, 1500)*.10*(1+.9*yavas(n, .8, 12))+sw/np.abs(sw).max()*.5+g/np.abs(g).max()*.28)
n = int(10*SR); yaz('saz', suz(r.normal(size=n), 1300, 6200)*(.35+.65*np.clip(yavas(n, .7, 14)*.6+.5, 0, 1)**1.6)*.5+suz(r.normal(size=n), 220, 700)*.25*(.6+.4*yavas(n, .5, 15)), .5)
# borazan: iki düz boru, ham çağrı
def boru(f, sn, tohum): n = int(sn*SR); t = np.arange(n)/SR; q = np.random.default_rng(tohum); ph = 2*np.pi*np.cumsum(f*(1+.004*np.sin(2*np.pi*5.3*t)*np.clip(t/.4, 0, 1)-.03*np.exp(-t/.04)))/SR; z = zarf(n, [(0, 0), (.05, 1), (.16, .78), (sn-.12, .8), (sn, 0)]); return sum(np.sin(k*ph+q.uniform(0, 6))*np.exp(-.17*(k-1))*(z**(1+.22*k)) for k in range(1, 15))
n = int(4.2*SR); x = np.zeros(n)
for t0, f, sn in ((0, 293.7, .22), (.26, 293.7, .22), (.52, 440, .75), (1.36, 440, .2), (1.6, 587.3, 1.5)):
    for k, (o, c) in enumerate(((1., .0), (.996, .021))): q = boru(f*o, sn, int(t0*100)+k); i = int((t0+c)*SR); x[i:i+len(q)] += q[:n-i]
yan = np.zeros(int(1.1*SR)); yan[0] = 1; u = np.arange(len(yan))/SR; yan += r.normal(size=len(yan))*np.exp(-u/.28)*.035; yaz('borazan', alc(fftconvolve(x, yan)[:n], 3400), .6)
# altın toz
n = int(5*SR); x = np.zeros(n)
for k in range(70): i = int(r.uniform(0, 4.2)*SR); m = int(.8*SR); tt = np.arange(m)/SR; f = r.choice([2093, 2349, 2794, 3136, 3520, 4186, 4699])*r.uniform(.995, 1.005); q = np.sin(2*np.pi*f*tt)*np.exp(-tt/r.uniform(.08, .3))*r.uniform(.05, .5)*np.minimum(1, tt/.004); x[i:i+m] += q[:n-i]
yaz('altin', x*zarf(n, [(0, .2), (1.6, 1), (5, 0)]), .4)
for a, b in (('sea', 'deniz'), ('torches', 'ates_yakin'), ('rock_crash', 'yikim_1'), ('chains', 'parmaklik'), ('footsteps', 'adim'), ('wind', 'ruzgar'), ('stone_scrape', 'tas')): yaz(b, oku(a))
at = oku('torches'); n = len(at); yaz('ates', at/np.abs(at).max()*.5+alc(r.normal(size=n), 160, 3)*2.2*(1+.4*yavas(n, 1.5, 3)))
print('tamam', len(os.listdir(O)))
