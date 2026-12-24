"""Kapağın altın sürgüsü: gerçek kayıtlardan. Sürtünme = pürüzlü gürültü * gerçek metal vuruşunun kendi çınlaması (nesne kendi sesiyle sürtünür), dayanma = metal kapanış + tahta gövde.
Kayıtlar "100 CC0 metal and wood SFX" (rubberduck, OpenGameArt, CC0). Donmaların imza sesine (tahtaya düşen ağır silah) benzemesin diye sekme ve uzun çınlama yok.
python surgu_yap.py CIKTI_KLASORU -> surgu_kay.wav (.79 sn), surgu_kay_kisa.wav (.34 sn), surgu_vur.wav, surgu_kipir.wav (48 kHz, tek kanal; vuruşlar .010 saniyede)"""
import sys, os, numpy as np
from scipy.signal import fftconvolve, butter, sosfilt
import demir3 as D3
D = D3.D; SR = D.SR; o = D3.ornek; hiz = D3.hiz
bant = lambda x, a, b, n=2: sosfilt(butter(n, [a, b], 'bandpass', fs=SR, output='sos'), x)
def yavas(r, n, f): m = max(4, int(n/SR*f)+3); return np.interp(np.arange(n)/SR*f, np.arange(m), r.uniform(-1, 1, m))
def kay(sure, r, son=1.):
    """sürtünme: takıla takıla ilerleyen demir çubuk; sona doğru hızlanır"""
    n = int(sure*SR); u = np.arange(n)/n; v = .55+.45*np.sin(np.pi*np.clip(u*1.15, 0, 1))**.7+.25*u; tak = np.cumsum((19+16*u+7*yavas(r, n, 9))/SR); dis = np.exp(-6*(tak % 1))*(1+.5*yavas(r, n, 40)); g = r.standard_normal(n)
    ex = bant(g, 900, 9000)*(.22+dis)*v; x = np.zeros(n)
    for ad, p, k in (('metal_hit_05', .74, 1.), ('metal_hit_03', .62, .7), ('metal_sheet_05', .85, .5)): h = hiz(o(ad), p)[:int(.16*SR)]; h = h*np.exp(-np.arange(len(h))/(.035*SR)); y = fftconvolve(ex, h)[:n]; x += k*y/np.abs(y).max()
    w = hiz(o('wood_hit_05'), .7)[:int(.12*SR)]; y = fftconvolve(bant(g, 120, 1400)*(.3+dis)*v, w)[:n]; x = x/np.abs(x).max()+.55*y/np.abs(y).max(); x *= np.interp(u, [0, .06, .9, 1], [0, .75, 1, .35*son]); return x/np.abs(x).max()*.7
def vur(r, agir=1.):
    """dayanma: çubuk yuvasına girer, kapak titrer"""
    N = int(1.1*SR); y = np.zeros(N)
    for ad, p, g, t in (('metal_slam_01', .80, 1., 0.), ('metal_close_01', .84, .62, .006), ('door_open_01', .78, .5, .002), ('wood_slam_02', .62, .8*agir, 0.), ('metal_hit_05', .7, .16, .085)): x = hiz(o(ad), p); x = x[:N-int(t*SR)-1]; y[int(t*SR):int(t*SR)+len(x)] += g*x
    y *= np.exp(-np.maximum(0, np.arange(N)/SR-.18)/.16); y = np.tanh(y/np.abs(y).max()*1.5); q = np.zeros(int(.01*SR)); return np.r_[q, y][:N]*.86
def kipir(r):
    N = int(.6*SR); y = np.zeros(N)
    for t, g, ad, p in ((.01, 1., 'metal_close_01', .72), (.012, .7, 'wood_hit_05', .7), (.15, .55, 'door_open_01', .85), (.155, .35, 'metal_hit_03', .6)): x = hiz(o(ad), p)[:int(.2*SR)]; x = x*np.exp(-np.arange(len(x))/(.05*SR)); i = int(t*SR); y[i:i+len(x)] += g*x[:N-i]
    return y/np.abs(y).max()*.6
if __name__ == '__main__':
    k = sys.argv[1]; os.makedirs(k, exist_ok=True); r = np.random.default_rng(41); D.yaz(kay(.79, r), f'{k}/surgu_kay.wav'); D.yaz(kay(.34, np.random.default_rng(43), 1.2), f'{k}/surgu_kay_kisa.wav'); D.yaz(vur(r), f'{k}/surgu_vur.wav'); D.yaz(kipir(r), f'{k}/surgu_kipir.wav')
    x = [D.oku(f'{k}/{a}.wav') for a in ('surgu_kay', 'surgu_vur')]; i = int(.78*SR); y = np.zeros(i+len(x[1])); y[:len(x[0])] += x[0]*.6; y[i:] += x[1]; D.yaz(y/np.abs(y).max()*.86, f'{k}/_surgu_dene.wav')
