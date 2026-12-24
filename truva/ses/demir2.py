"""Filmin imza sesi, ikinci yapım (24 Aralık; filmde demir3.py kullanılıyor, burada onun araçları ve elenen tarifler var). İlki (demir.py) birkaç düz kip çizgisiyle çınlıyordu; kör dinlemede "ince mutfak bıçağı, kopyalanmış efekt" okundu.
Şimdi: ağır silah tahta karnın içinde döşemeye çarpar, bir iki kez seker. Sık ve çabuk sönen kipler (çubuk + levha), her sekmede kipler başka ağırlıkla uyarılır; gövde ElevenLabs kaydından (demir4 / demir1).
python demir2.py CIKTI_KLASORU [ad ...]  -> demir_<ad>_<n>.wav (48 kHz, tek kanal; n: aynı sesin ufak farklı vuruşları)"""
import sys, subprocess, os, numpy as np
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve
SR = 48000; EF = '/tmp/claude-0/s/168265060195/scratchpad/truva/ses/efekt'
def oku(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float)
def suz(x, a, b, n=2): return sosfilt(butter(n, [a, b], 'bandpass', fs=SR, output='sos'), x)
def alc(x, f, n=1): return sosfilt(butter(n, f, 'lowpass', fs=SR, output='sos'), x)
def yuk(x, f, n=1): return sosfilt(butter(n, f, 'highpass', fs=SR, output='sos'), x)
def kipler(r, tur):
    """(frekans, sönüm sn, genlik): çubuk (kılıç), levha (kalkan), zırh parçası"""
    if tur == 'kilic': n = np.arange(1, 17); f = 58*((2*n+1)/3.0112)**2*(1+r.normal(0, .012, len(n))); f = np.r_[f, f*(1.31+r.normal(0, .02, len(f)))]; f = f[(f > 150) & (f < 8500)]; d = .30*(400/np.maximum(f, 150))**.62; g = (f/600)**-.25*r.uniform(.35, 1, len(f))
    elif tur == 'kalkan': f = np.sort(np.exp(r.uniform(np.log(128), np.log(4200), 46))); d = .42*(300/f)**.75; g = (f/300)**-.55*r.uniform(.2, 1, len(f))
    else: f = np.sort(np.exp(r.uniform(np.log(420), np.log(7800), 60))); d = .11*(1200/f)**.45; g = r.uniform(.1, 1, len(f))*(f/1500)**-.2
    return f, d, g
def vurus(r, K, sert=1., n=int(.9*SR)):
    f, d, g = K; t = np.arange(n)/SR; g = g*r.uniform(.25, 1., len(f))*np.exp(-(f/(5200*sert))**2); return (g[:, None]*np.sin(2*np.pi*f[:, None]*t+r.uniform(0, 6.28, len(f))[:, None])*np.exp(-t/d[:, None])).sum(0)*np.minimum(1, t/.0004)/np.sqrt((g**2).sum())
def karin(r, sure=.55, kg=1.):                                # tahta karın: çizgisel yankı değil, banda göre sönen gürültü + birkaç tahta kipi
    n = int(sure*SR); t = np.arange(n)/SR; w = r.normal(size=n); h = suz(w, 90, 320)*np.exp(-t/.105)*1.5+suz(w, 320, 1300)*np.exp(-t/.060)+suz(w, 1300, 5000)*np.exp(-t/.026)*.6; h *= .05*kg; h[0] += 1.
    for f, d, g in ((97, .16, .010), (141, .13, .012), (208, .10, .010), (296, .075, .008), (418, .05, .006)): h += kg*g*np.sin(2*np.pi*f*(1+r.normal(0, .01))*t+.4)*np.exp(-t/d)
    return h
_K = {}
def govde(ad, a, b):
    if ad not in _K: _K[ad] = oku(f'{EF}/{ad}.mp3')
    x = _K[ad][int(a*SR):int(b*SR)].copy(); x *= np.minimum(1, np.arange(len(x))[::-1]/(.12*SR)); return x/np.abs(x).max()
TARIF = dict(                                          # gövde kayıtları (ad, a, b, güç), metal (tür, ağırlık, sönüm çarpanı), sekmeler (sn, güç), şıkırtı sn, üst kesim, karın gücü
    k=((('demir4', .415, 1.35, .95),), (('kilic', .85, 1.), ('kalkan', .55, 1.)), ((0, 1.), (.098, .55), (.172, .30), (.226, .16)), .10, 5200, 1.),
    l=((('demir4', .415, 1.35, 1.15),), (('kalkan', 1., 1.), ('zirh', .28, 1.)), ((0, 1.), (.128, .42), (.205, .20)), .16, 3800, 1.),
    m=((('demir1', .54, 1.30, 1.),), (('kilic', .75, 1.), ('zirh', .55, 1.)), ((.15, 1.), (.222, .48), (.305, .34), (.352, .20), (.402, .12)), .22, 5600, 1.),
    n=((('demir1', .66, 1.30, .9), ('demir4', .415, 1.35, .55)), (('kilic', .75, .55), ('zirh', .60, .9), ('kalkan', .35, .5)), ((.012, 1.), (.105, .50), (.180, .36), (.228, .22), (.281, .12)), .20, 4300, 1.7),
    o=((('demir4', .415, 1.35, 1.1),), (('kilic', 1., .5), ('kilic2', .7, .5), ('zirh', .45, .8)), ((.012, 1.), (.092, .52), (.165, .30), (.214, .17)), .16, 4800, 1.5),
    p=((('demir1', .66, 1.30, 1.1),), (('kilic', .8, .6), ('kilic2', .6, .6), ('zirh', .55, 1.)), ((.012, 1.), (.110, .46), (.196, .33), (.246, .20), (.300, .12)), .22, 3700, 2.2))
def uret(ad, no):
    G, M, S, sik, ust, kg = TARIF[ad]; r = np.random.default_rng(100+no*7+ord(ad)); r0 = np.random.default_rng(ord(ad)); N = int(1.5*SR); y = np.zeros(N); KP = []
    for t, w, ks in M: f, d_, g = kipler(r0, t.rstrip('2')); KP.append(((f*(1.137 if t.endswith('2') else 1.), d_*ks, g), w))      # kipler aynı nesne (r0), vuruşlar farklı (r)
    for i, (t0, g) in enumerate(S):
        i0 = int((t0+(r.normal(0, .006) if i else 0.))*SR); g = g*(1+r.normal(0, .12)*(i > 0))
        for K, w in KP: v = vurus(r, K, 1. if i == 0 else .8)*g*w; y[i0:i0+len(v)] += v[:N-i0]
    k = int(sik*SR); t0 = int((S[-1][0]+.01)*SR); z = suz(r.normal(size=k), 1400, 5200)*np.hanning(k)*(r.random(k) > .985)*3; z = np.convolve(z, np.exp(-np.arange(240)/60.), 'same'); y[t0:t0+k] += z*.10      # yerleşirken küçük şıkırtı
    y = fftconvolve(y, karin(r, kg=kg))[:N]; y /= np.abs(y).max()
    for gk, a, b, gg in G: g_ = govde(gk, a, b); y[:len(g_)] += g_*gg
    y = yuk(alc(y, ust), 70, 2); y *= np.minimum(1, (N-np.arange(N))/(.35*SR)); y = np.tanh(y/np.abs(y).max()*1.35)*.86; return y
def yaz(y, f): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f64le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s24le', f], input=y.tobytes())
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for ad in sys.argv[2:]:
        for no in range(1, 6): y = uret(ad, no); yaz(y, f'{sys.argv[1]}/demir_{ad}_{no}.wav')
        print(ad, 'tamam', round(np.abs(y).max(), 2))
