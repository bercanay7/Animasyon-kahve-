"""Sazların telleri. Mızraplılar: her perdede iki ya da üç tel, her tel iki yönde titreşir, mızrap teli bir yerinden çeker, gövde çınlar; aynı nota iki kez aynı çalınmaz.
Yaylı: testere dişi bir tel titreşimi, üstünde yayın hışırtısı; ikisi birden gövdeden geçer, titretme gövdenin çınlamalarına değdikçe ses ışıldar.
Kör dinlemede eskileri 'örneklem gibi', 'korno gibi' bulundu; bunlar onların yerine."""
import numpy as np
from numba import njit
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000
@njit(cache=True, fastmath=True)
def _tel(x, L, g, lo):
    m = len(x); N = int(L.max())+8; buf = np.zeros(N); o = np.zeros(m); z = 0.
    for i in range(m):
        d = L[i]; k = int(d); f = d-k; a0 = buf[(i-k+1) % N]; a1 = buf[(i-k) % N]; a2 = buf[(i-k-1) % N]; a3 = buf[(i-k-2) % N]
        v = -f*(f-1)*(f-2)/6*a0+(f+1)*(f-1)*(f-2)/2*a1-(f+1)*f*(f-2)/2*a2+(f+1)*f*(f-1)/6*a3; z = (1-lo)*v+lo*z; y = x[i]+g*z; buf[i % N] = y; o[i] = y
    return o
def _b(x, a, b, n=1): return sosfilt(butter(n, [a/(SR/2), min(b/(SR/2), .98)], 'band', output='sos'), x)
def _a(x, f, n=1): return sosfilt(butter(n, min(f/(SR/2), .98), output='sos'), x)
def _lo(q, g, fh, Th):
    """Tiz titreşimin sönme süresi Th olsun diye döngü süzgecinin katsayısı."""
    h = 10**(-3/(q*Th))/g; w = 2*np.pi*fh/SR; a, b = 0., .97
    if h >= 1: return 0.
    for _ in range(40):
        c = (a+b)/2
        if (1-c)/np.sqrt(1-2*c*np.cos(w)+c*c) > h: a = c
        else: b = c
    return a
def _govde(M, tohum, sik, kuru, sur=.28):
    """Gövdenin çınlaması: birkaç belirgin ses, üstünde sık ve çabuk sönen bir kalabalık."""
    r = np.random.default_rng(tohum); u = np.arange(int(sur*SR))/SR; h = np.zeros(len(u))
    for f, G, tau in M: h += 2*G/(tau*SR)*np.sin(2*np.pi*f*u+r.uniform(-.4, .4))*np.exp(-u/tau)
    for f in np.geomspace(900, 5200, sik)*r.uniform(.96, 1.04, sik): tau = .0075*(1200/f)**.6; h += 2*r.uniform(.15, .6)/(tau*SR)*np.sin(2*np.pi*f*u+r.uniform(0, 6.28))*np.exp(-u/tau)
    h[0] += kuru; return h
# tel: (sent, tel başına gecikme ms), T: pesin sönmesi (sn, 200 Hz'te), Th: 2,4 kHz'in sönmesi, be: mızrabın teldeki yeri, gen: mızrabın yumuşaklığı (ms), tik: mızrap sesi, kl: vuruşta perdenin gerilmesi (sent)
SAZ = dict(
    ud=dict(tel=((-1.9, 0), (1.6, 5.5)), T=1.9, us=.55, Th=.52, be=.18, gen=.36, tik=.085, tb=(800, 3200), kl=9, vib=5., g=_govde(((98, 2.2, .050), (187, 2.4, .034), (236, 1.5, .030), (318, 1.7, .024), (432, 1.5, .018), (560, 1.1, .014), (742, 1.2, .010), (1010, 1.1, .008), (1480, 1.0, .006), (2150, .9, .0045)), 31, 30, .75), ust=6200),
    tanbur=dict(tel=((-1.2, 0), (1.3, 2.6)), T=2.1, us=.50, Th=.90, be=.12, gen=.22, tik=.085, tb=(1200, 4200), kl=7, vib=6., g=_govde(((172, 1.2, .030), (268, 1.9, .032), (395, 1.9, .026), (538, 1.5, .020), (760, 1.3, .014), (1080, 1.3, .010), (1650, 1.2, .007), (2400, 1.1, .005)), 7, 36, .80), ust=7500),
    kanun=dict(tel=((-1.7, 0), (.2, 1.3), (1.9, 2.9)), T=2.3, us=.60, Th=.60, tz=.26, be=.14, gen=.26, tik=.075, tb=(1600, 5600), kl=4, vib=0., g=_govde(((214, 1.1, .022), (342, 1.7, .020), (486, 1.8, .017), (690, 1.5, .012), (980, 1.1, .009)), 19, 40, .70), ust=8000))
def cal(ad, q, s, sert=.5, tohum=0, kay=0., sus=0., carp=0.):
    """q: perde (Hz) · sert: vuruşun gücü · kay: notaya kaç sent öteden kayarak girilir · carp: üst komşu perdeye değip iner (sent) · sus: avuç telin üstünde (0-1)."""
    S = SAZ[ad]; r = np.random.default_rng(tohum); m = int(s*SR); u = np.arange(m)/SR; y = np.zeros(m); T = S['T']*(200/q)**S['us']; Th = S['Th']*(.8+.4*sert)
    if sus: T = T*(1-sus)+.30*sus; Th = Th*(1-sus)+.045*sus
    de = S['kl']*(.5+sert)*r.uniform(.8, 1.2)*np.exp(-u/.055)+kay*np.exp(-(u/.050)**1.5)+carp*(.5-.5*np.tanh((u-.072)/.004))
    if S['vib'] and s > 1.5 and not sus: de += S['vib']*r.uniform(.7, 1.2)*np.clip((u-.34)/.5, 0, 1)*np.exp(-u/2.6)*np.sin(2*np.pi*r.uniform(4.6, 5.4)*u+r.uniform(0, 6))
    w = max(3, int(S['gen']*(1.5-sert)*r.uniform(.9, 1.1)*SR/1000)); pu = np.hanning(2*w+1); be = S['be']*r.uniform(.88, 1.12)
    for i, (c, ge) in enumerate(S['tel']):
        c = c+r.normal(0, .5); i0 = int(max(0, ge*r.uniform(.7, 1.4))*SR/1000); a = r.uniform(.85, 1.1)*(1 if i == 0 else .9)
        for c2, k2, a2 in ((0, 1., .72), (.45, 1.9, .34)):                                     # iki yön: biri güçlü ve kısa, öbürü zayıf ve uzun
            f0 = q*2**((c+c2)/1200); g = 10**(-3/(f0*T*k2)); lo = _lo(f0, g, 2400., Th*k2); L = SR/(f0*2**(de/1200))-lo/(1-lo); x = np.zeros(m); n = len(pu); x[i0:i0+n] += pu*(1+.35*r.normal(0, 1, n)); b = int(be*SR/f0); z = np.zeros(m); z[b:] = x[:m-b]; x = x-.80*z
            y += a*a2*_tel(x, L, g, lo)
    y = np.diff(y, prepend=0.)*S.get('tz', .6)+y*.14; y = y/np.abs(y).max(); h = int(.030*SR); t_ = _b(r.normal(0, 1, h), *S['tb'])*np.exp(-np.arange(h)/(.0035*SR)); y[:h] += S['tik']*(.4+1.2*sert)*t_/np.abs(t_).max()*(1-.5*sus)
    y = fftconvolve(y, S['g'])[:m]; y = _a(sosfilt(butter(2, 62/(SR/2), 'high', output='sos'), y), S['ust']*(.7+.6*sert)*(1-.78*sus), 1); e = np.ones(m); n = int(.0008*SR); e[:n] = np.linspace(0, 1, n); n = min(m//3, int(.35*SR)); e[-n:] *= .5+.5*np.cos(np.pi*np.arange(n)/n); y = y*e; return y/np.abs(y).max()

# ---- yaylı
GOV = {'baba': _govde(((96, .6, .030), (176, 1.1, .020), (232, 1.1, .016), (308, 1.3, .014), (415, 1.9, .012), (548, 1.9, .010), (730, 1.7, .008), (980, 1.5, .0065), (1320, 1.1, .005), (1850, 1.0, .004), (2400, .9, .0032)), 43, 46, .35),
       'ince': _govde(((268, 1.3, .016), (402, 1.7, .012), (530, 1.6, .010), (705, 1.3, .009), (960, 1.3, .007), (1280, 1.1, .0055), (1750, 1.0, .0045), (2450, 1.0, .0034), (3100, .7, .0028)), 47, 42, .35)}
def _yav(r, m, hz_, k=1.):
    """Yavaş gezinti: hz_ hızında, -1..1 arası."""
    n = max(4, int(m/SR*hz_)+4); a = np.convolve(r.normal(0, 1, n+2), (.25, .5, .25), 'valid'); return np.interp(np.arange(m), np.linspace(0, m, n), a)*k
def yay(f, a, tohum=0, govde='baba', parlak=1., his=1., bas=()):
    """f: her örnekte perde (Hz), a: her örnekte yayın gücü (0-1), bas: yayın tele yeniden bindiği anlar (sn). Titretme ve kayma f'nin içindedir."""
    r = np.random.default_rng(tohum); m = len(f); u = np.arange(m)/SR; f = f*2**((_yav(r, m, 24, 2.6)+_yav(r, m, 5, 3.0))/1200); a = a*(1+_yav(r, m, 9, .045)); ph = np.cumsum(f)/SR; q = float(np.median(f)); x = np.zeros(m); K = int(min(44, 7000/q)); pr_ = .55+.45*np.clip(a, 0, 1)
    for k in range(1, K+1): x += np.sin(2*np.pi*(ph*k % 1.)+.35*np.sin(k*1.7))*pr_**(k*.30)/k**.92
    w = (ph % 1.); n = r.normal(0, 1, m); hs = _b(n, 900, 6500)*(.35+1.1*np.exp(-((w-.12)/.10)**2)); sc = np.zeros(m)
    for t in bas: i = int(t*SR); L = min(m-i, int(.16*SR)); sc[i:i+L] += np.exp(-np.arange(L)/(.030*SR))*(1-np.exp(-np.arange(L)/(.004*SR))) if L > 0 else 0
    x = x*.42+hs*his*(.055+.45*sc); y = fftconvolve(x*a, GOV[govde])[:m]; y = sosfilt(butter(2, 70/(SR/2), 'high', output='sos'), _a(_a(y, 3600*parlak), 6500)); return y/np.sqrt((y*y).mean()+1e-12)*.16
