"""Filmin imza sesi, ikinci yapım (24 Aralık). İlki (demir.py) birkaç düz kip çizgisiyle çınlıyordu; kör dinlemede "ince mutfak bıçağı, kopyalanmış efekt" okundu.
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
# ---------- filmde kullanılan: beş ayrı vuruş, aynı karın. Her biri başka silah ve başka ritim ("silahlar dört kez çınladı"); metal önde, gövde altta
VUR = {1: ((('agir', 1.), ('kilic', .45)), ((.010, 1.), (.104, .46), (.176, .27), (.222, .15))),
       2: ((('agir2', 1.), ('zirh', .35)), ((.010, .50), (.082, 1.), (.196, .36), (.262, .18))),
       3: ((('kilic', .9), ('agir', .55)), ((.010, 1.), (.142, .58), (.214, .30), (.258, .19), (.292, .11))),
       4: ((('agir2', .8), ('kilic2', .6)), ((.010, .92), (.058, .62), (.212, .40), (.276, .20))),
       5: ((('agir', .8), ('zirh', .5)), ((.010, 1.), (.121, .34), (.187, .44), (.268, .16)))}
def agir_kip(r):
    """kalın demir ya da tunç levha: alttan sık, uyumsuz kipler; 400-1800 Hz en uzun çınlar (küçük çatal değil, kalkan)"""
    f = np.sort(np.exp(r.uniform(np.log(210), np.log(5200), 74))); d = .34*np.exp(-((np.log(f)-np.log(720))/1.15)**2)+.03; g = np.exp(-((np.log(f)-np.log(900))/.95)**2)*r.uniform(.35, 1, len(f)); return f, d, g
def celik_kip(r):
    """kılıç ağzı, zırh kenarı: 900-7500 Hz, düzensiz aralıklı, çabuk ama duyulur çınlama (vuruşun "demir" olduğunu söyleyen bant)"""
    f = np.sort(np.exp(r.uniform(np.log(900), np.log(7600), 52))); d = .26*(1500/f)**.55*r.uniform(.6, 1.25, len(f)); g = r.uniform(.15, 1, len(f))**1.6*np.exp(-((np.log(f)-np.log(2300))/.85)**2); return f, d, g
def surtme(r, sn, n):                                   # silah tahtada kayıp durur: tırtıklı, sönen sürtünme
    t = np.arange(n)/SR; hz = 34*(1-.55*t/sn); h = np.abs(np.sin(np.pi*np.cumsum(hz)/SR))**3; return suz(r.normal(size=n), 1500, 6500)*h*np.interp(t/sn, [0, .12, .6, 1], [0, 1, .5, 0])
SEK = {1: ((.010, 1.), (.142, .58), (.214, .30), (.258, .19), (.292, .11)),      # ağır silah geç seker: ilk sekme .13-.17 sn. (.09 sn'de aynı tarif "çatal" okundu)
       2: ((.010, 1.), (.158, .50), (.236, .34), (.283, .17)),
       3: ((.010, .60), (.150, 1.), (.288, .46), (.356, .24), (.398, .13)),
       4: ((.010, 1.), (.134, .66), (.262, .30), (.318, .18), (.356, .10)),
       5: ((.010, 1.), (.170, .44), (.248, .40), (.303, .20), (.341, .11))}
def silah(no, metal=1.25, govde_=1.0, kg=1.8, ust=7000, celik=.22, surt=.16):
    """filmin demiri: kör dinlemede "kalın tahtaya düşen ağır demir, büyük kapalı gövde" (9/10). demir4 kaydı + sık kılıç kipleri + karın yankısı. Beş vuruş: aynı silah, başka sekme"""
    S = SEK[no]; r = np.random.default_rng(503+(no-1)*11); N = int(1.9*SR); y = np.zeros(N); KP = [(celik_kip(np.random.default_rng(74)), celik)]
    for t, w, ks, k_ in (('kilic', 1., .5, 1.), ('kilic', .7, .5, 1.137), ('zirh', .45, .8, 1.), ('kalkan', .30, .55, 1.)): K = kipler(np.random.default_rng(ord('o')+len(t)), t); KP.append(((K[0]*k_*(1+.006*(no-1)*(-1)**no), K[1]*ks, K[2]), w))
    for i, (t0, g) in enumerate(S):
        i0 = int(t0*SR)
        for K, w in KP: v = vurus(r, K, 1. if g > .6 else .8)*g*w; y[i0:i0+len(v)] += v[:N-i0]
    k = int(.20*SR); i0 = int((S[-1][0]+.02)*SR); y[i0:i0+k] += surtme(r, .20, k)*surt
    m = fftconvolve(y, karin(r, .8, kg))[:N]; m /= np.abs(m).max(); b = np.zeros(N); t1 = max(S, key=lambda q: q[1])[0]; g_ = govde('demir4', .415, 1.35); i0 = int(max(0, t1-.010)*SR); b[i0:i0+len(g_)] += g_[:N-i0]
    t = np.arange(int(1.3*SR))/SR; kuy = suz(r.normal(size=len(t)), 85, 260)*np.exp(-t/.26)*.020; y = m*metal+b*govde_; y = y+fftconvolve(y, kuy)[:N]*.55      # koca boş gövdenin alçak kuyruğu
    y = yuk(alc(y, ust), 80, 2); y *= np.minimum(1, (N-np.arange(N))/(.6*SR)); return np.tanh(y/np.abs(y).max()*1.35)*.86
def yaz(y, f): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f64le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s24le', f], input=y.tobytes())
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for no in SEK: yaz(silah(no), f'{sys.argv[1]}/silah_{no}.wav')
    for ad in sys.argv[2:]:
        for no in range(1, 6): y = uret(ad, no); yaz(y, f'{sys.argv[1]}/demir_{ad}_{no}.wav')
        print(ad, 'tamam', round(np.abs(y).max(), 2))
