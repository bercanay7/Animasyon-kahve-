"""Çalgılar ve su sesleri: hepsi hesapla üretilir (Karplus-Strong lir, ney benzeri üfleme, ince çan, su damlası, dalga, akıntı). Dış varlık yok, ezgiler özgün.
Kullanım: from calgi import *; kur(sure); ... ; bitir('cikti.wav')"""
import numpy as np, wave
from scipy.signal import lfilter, butter, sosfilt, fftconvolve
from scipy.ndimage import maximum_filter1d
SR = 48000; rg = np.random.default_rng(355); M = {}
def kur(s): M['N'] = int(s*SR); [M.update({k: [np.zeros(M['N']+SR*6, np.float32) for _ in range(4)]}) for k in ('mz', 'ef')]
def koy(x, t, g=1., p=0., y=.3, bus='mz'):
    L, R, YL, YR = M[bus]; i = int(t*SR)
    if i >= M['N'] or i+len(x) <= 0: return
    if i < 0: x = x[-i:]; i = 0
    x = x[:len(L)-i]; a = (p+1)*np.pi/4; s = slice(i, i+len(x)); L[s] += x*g*np.cos(a)*1.2; R[s] += x*g*np.sin(a)*1.2; YL[s] += x*g*y; YR[s] += x*g*y
def ef(x, t, g=1., p=0., y=.3): koy(x, t, g, p, y, 'ef')
def bant(x, a, b, o=2): return sosfilt(butter(o, [a/(SR/2), min(b/(SR/2), .98)], 'band', output='sos'), x)
NT = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
def mid(s):
    a = NT[s[0]]; i = 1
    if s[1] in '#b': a += 1 if s[1] == '#' else -1; i = 2
    return a+12*(int(s[i:])+1)
def hz(s): return 440*2**((mid(s)-69)/12)
_t = {}
def tel(n, sure=2.6, sert=.5):
    """lir teli (Karplus-Strong), bağırsak tel gibi yumuşak başlar"""
    k = (n, round(sure, 1), round(sert, 2))
    if k in _t: return _t[k]
    f = hz(n); P = SR/f-.5; q = int(P); fr = P-q; m = int(sure*SR); e = lfilter([sert], [1, -(1-sert)], rg.uniform(-1, 1, q)); e = e-np.roll(e, int(q*.27)); x = np.zeros(m); x[:q] = e; ro = .5**(1/(f*(.95 if f < 160 else .6 if f < 400 else .36)*1.5)); a = np.zeros(q+3); a[0] = 1; c = [.5*(1-fr), .5, .5*fr]
    for i in range(3): a[q+i] -= ro*c[i]
    y = lfilter([1], a, x); y = y+.45*bant(y, 180, 320)+.2*bant(y, 700, 1100); y *= np.exp(-np.arange(m)/SR*.55); y[:90] *= np.linspace(0, 1, 90); y[-900:] *= np.linspace(1, 0, 900); y /= np.abs(y).max()+1e-9; _t[k] = y; return y
def lir(ns, t0, dt, g=.3, p=0., kay=.004): [koy(tel(n, max(1.4, 2.6*dt)), t0+b*dt+rg.normal(0, kay), g*(v if len(x_) > 2 else 1), p+.25*np.sin(i*1.7), .45) for i, x_ in enumerate(ns) for n, b, v in [(*x_, 1.)[:3]]]
def akor(ns, t0, g=.28, ar=.045, p=0.): [koy(tel(n, 3.6, .42), t0+i*ar, g*(1-.05*i), p+(i-2)*.12, .5) for i, n in enumerate(ns)]
def zarf(n, ac, ka): u = np.linspace(0, 1, n); return np.minimum(1, u/max(ac, 1e-3))**1.3*np.minimum(1, (1-u)/max(ka, 1e-3))**1.3
def ney(n, t0, s, g=.10, p=.1, kay=None):
    """üflemeli: nefes gürültüsü ve titreyen perde"""
    m = int(s*SR); u = np.arange(m)/SR; f = hz(n)*np.ones(m); k = np.interp(u, [0, .16, s], [-.35, 0, 0]) if kay is None else np.interp(u, [0, .22, s], [mid(kay)-mid(n), 0, 0]); f = f*2**((k+.16*np.sin(2*np.pi*4.7*u)*np.minimum(1, u/(.5*s)))/12); ph = 2*np.pi*np.cumsum(f)/SR; e = zarf(m, .14, .30)
    x = (np.sin(ph)+.42*np.sin(2*ph+.4)+.16*np.sin(3*ph+1)+.05*np.sin(4*ph))*e+bant(rg.normal(0, 1, m), f.mean()*.9, f.mean()*3.2)*.22*e; koy(x/1.7, t0, g, p, .85)
def dem(ns, t0, s, g=.09, ac=.25, ka=.3):
    """alttan duran ses"""
    m = int(s*SR); u = np.arange(m)/SR; e = zarf(m, ac, ka)
    for i, n in enumerate(ns): f = hz(n); x = sum(np.sin(2*np.pi*f*h*u*(1+.0011*d)+h*2.1+d+.2*np.sin(2*np.pi*.23*u+h))/h**1.6 for h in range(1, 7) for d in (-1, 1)); koy(x*e*(.86+.14*np.sin(2*np.pi*.17*u+i)), t0, g/len(ns), (i % 3-1)*.4, .7)
def cin(n, t0, g=.08, s=3.2, p=0.):
    m = int(s*SR); u = np.arange(m)/SR; f = hz(n); x = sum(a*np.sin(2*np.pi*f*r*u)*np.exp(-u*(1.1+i*1.2)*2.2/s) for i, (r, a) in enumerate(((1, 1), (2.76, .5), (5.4, .22), (8.93, .09)))); x *= np.minimum(1, u/.0015); koy(x/1.8, t0, g, p, .8)
def def_(t0, g=.3, k=0, p=0.):
    """el davulu: 0 kalın, 1 ince"""
    m = int(.42*SR); u = np.arange(m)/SR; x = np.sin(2*np.pi*(78+46*np.exp(-u*34))*u)*np.exp(-u*11) if not k else .35*np.sin(2*np.pi*265*u)*np.exp(-u*30); x = x+bant(rg.normal(0, 1, m), 500 if k else 160, 4200 if k else 900)*np.exp(-u*(46 if k else 30))*(.5 if k else .3); koy(x, t0, g, p, .3)
# ---- su
def damla(t0, g=.35, p=0., f=780, s=.24, y=.55):
    """su damlası: kabarcık perdesi yukarı kayar"""
    m = int(s*SR); u = np.arange(m)/SR; ph = 2*np.pi*np.cumsum(f*(1+1.35*(u/s)**1.5))/SR; x = np.sin(ph)*np.exp(-u*17)*np.minimum(1, u/.002); x[:int(.012*SR)] += bant(rg.normal(0, 1, int(.012*SR)), 2200, 9000)*.18*np.linspace(1, 0, int(.012*SR)); ef(x, t0, g, p, y)
def yagmur(t0, s, n, g=.16, a=600, b=1700): [damla(t0+s*rg.random()**.9, g*rg.uniform(.35, 1), rg.uniform(-.7, .7), rg.uniform(a, b), rg.uniform(.10, .2)) for _ in range(n)]
def dalga(t0, s, g=.4, tiz=1.):
    m = int(s*SR); u = np.linspace(0, 1, m); e = np.where(u < .4, (u/.4)**1.7, ((1-u)/.6)**1.5)
    for p in (-.65, .65): ef(bant(rg.normal(0, 1, m), 150, 950)*e/3+tiz*.45*bant(rg.normal(0, 1, m), 1500, 7000)*np.roll(e, int(.07*m))**2/3, t0, g, p, .15)
def akinti(t0, s, g=.2, a=300, b=1500, ac=.2, ka=.3):
    """dere: gürültüyle ince kabarcıklar"""
    m = int(s*SR); e = zarf(m, ac, ka); u = np.arange(m)/SR
    for p in (-.5, .5): ef(bant(rg.normal(0, 1, m), a, b)*e*(.7+.3*np.sin(2*np.pi*.7*u+p*3)*np.sin(2*np.pi*.31*u))/3, t0, g, p, .2)
    yagmur(t0+s*ac*.5, s*(1-ac*.5-ka*.5), int(s*9), g*.55, 500, 2100)
def supur(t0, s=1.2, g=.4, a=250, b=3200, yon=1):
    """tarak ya da girdap: geçerken perdesi kayan su süpürmesi"""
    m = int(s*SR); u = np.linspace(0, 1, m); w = rg.normal(0, 1, m); n_ = 8; x = np.zeros(m)
    for i in range(n_): c = a*(b/a)**(i/(n_-1)); x += bant(w, c*.75, min(c*1.35, 20000))*np.exp(-((u if yon > 0 else 1-u)*1.15-.08-i/(n_-1))**2/.028)
    pan = np.linspace(-.7, .7, m)*yon; e = np.sin(np.pi*u)**1.2; L, R = x*e*np.cos((pan+1)*np.pi/4), x*e*np.sin((pan+1)*np.pi/4); ef(L/2.2, t0, g, -1, .2); ef(R/2.2, t0, g, 1, .2)
def ruzgar(t0, s, g=.2, a=180, b=800): m = int(s*SR); u = np.arange(m)/SR; [ef(bant(rg.normal(0, 1, m), a, b)*zarf(m, .3, .35)*(.65+.35*np.sin(2*np.pi*.27*u+p*2))/3, t0, g, p, .15) for p in (-.6, .6)]
def cizik(t0, s=.16, g=.12, p=.2): m = int(s*SR); ef(bant(rg.normal(0, 1, m), 1800, 7500)*np.sin(np.pi*np.linspace(0, 1, m))**.8*(.6+.4*rg.random())/3, t0, g, p, .1)
# ---- miks
def yanki(L, R, s=2.6, isl=.9):
    m = int(s*SR); u = np.arange(m)/SR; q = np.random.default_rng(9); O = []
    for x in (L, R): h = q.normal(0, 1, m)*np.exp(-u*6.9/s); h = bant(h, 180, 5200); h[:int(.012*SR)] *= .2; h /= np.sqrt((h**2).sum()); O.append(fftconvolve(x, h)[:len(x)]*isl)
    return O
def bitir(yol, hedef=-16., soz=None, efk=1., mzk=1., kis=.42):
    """soz: (L=R mono dizi) verilirse müzik sözün altında kısılır"""
    A, B = M.pop('mz'), M.pop('ef'); n = len(A[0]); [x.__imul__(np.float32(mzk)) for x in A]; [x.__imul__(np.float32(efk)) for x in B]      # yerinde ve 32 bit: uzun filmde bellek yetmiyordu
    if soz is not None: v = np.zeros(n, np.float32); v[:min(n, len(soz))] = soz[:n]; e = maximum_filter1d(np.abs(v), int(.32*SR)); e = lfilter([1/(.18*SR)], [1, -(1-1/(.18*SR))], np.clip(e/.06, 0, 1)).astype(np.float32); [x.__imul__(1-(1-kis)*e) for x in A]; [x.__imul__(1-.4*e) for x in B]; del e
    [x.__iadd__(y) for x, y in zip(A, B)]; del B; yl, yr = yanki(A[2], A[3]); L, R = A[0]+yl, A[1]+yr; del A, yl, yr
    if soz is not None: L, R = L+v, R+v
    L, R = [sosfilt(butter(2, 32/(SR/2), 'high', output='sos'), x)[:M['N']] for x in (L, R)]; X = np.stack([L, R]).astype(np.float32); del L, R; k = int(.4*SR); p = sum(np.add.reduceat(sosfilt(butter(2, 90/(SR/2), 'high', output='sos'), x)**2, np.arange(0, len(x), k))/k for x in X); p = p[p > 10**(-7)]; p = p[p > .1*p.mean()]; g = 10**((hedef+.7-10*np.log10(p.mean()))/20); X *= g
    t = .84; a = np.abs(X).max(0); e = maximum_filter1d(np.maximum(1, a/t), 480); e = np.convolve(e, np.ones(480)/480, 'same'); X = np.clip(X/np.maximum(e, 1), -.87, .87); f = int(.02*SR); X[:, :f] *= np.linspace(0, 1, f); X[:, -int(1.2*SR):] *= np.linspace(1, 0, int(1.2*SR))
    with wave.open(yol, 'wb') as o: o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((X.T*32767).astype('<i2').tobytes())
    return X
