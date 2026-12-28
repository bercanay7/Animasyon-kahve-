"""Deniz Kızı'nın sesleri: Atlantis'in hesapla üretilen çalgıları + kızın sesi (biçimlendirilmiş uyum sesleri), kâğıt, makas, balina, fişek. Dış varlık yok, ezgi özgün."""
import os, importlib.util, numpy as np
_y = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'atlantis', 'ses', 'calgi.py'); _s = importlib.util.spec_from_file_location('calgi_su', _y); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m); globals().update({k: v for k, v in vars(_m).items() if not k.startswith('__')})
# Kızın ezgisi: üç vuruşlu ninni, 16 ölçü (Mi minör / Sol majör, beş sesli)
EZ = [('B4', 2), ('D5', 1), ('E5', 2), ('D5', 1), ('B4', 2), ('A4', 1), ('G4', 3), ('A4', 2), ('B4', 1), ('D5', 2), ('B4', 1), ('A4', 2), ('G4', 1), ('E4', 3),
      ('B4', 2), ('D5', 1), ('E5', 2), ('G5', 1), ('F#5', 2), ('D5', 1), ('E5', 3), ('D5', 2), ('B4', 1), ('A4', 2), ('B4', 1), ('G4', 2), ('A4', 1), ('G4', 3)]
AK_ = [('E3', 'B3', 'G4'), ('C3', 'G3', 'E4'), ('G2', 'D3', 'B3'), ('E3', 'B3', 'G4'), ('D3', 'A3', 'F#4'), ('G2', 'D3', 'B3'), ('C3', 'G3', 'E4'), ('E3', 'B3', 'G4'),
       ('E3', 'B3', 'G4'), ('C3', 'G3', 'E4'), ('D3', 'A3', 'F#4'), ('E3', 'B3', 'G4'), ('G2', 'D3', 'B3'), ('D3', 'A3', 'F#4'), ('C3', 'G3', 'E4'), ('G2', 'D3', 'B3')]
def olcu(a, b): """Ezginin a..b ölçüleri."""; O = []; v = 0; [(O.append((n, d)) if 3*a <= v < 3*b else None, None) and None or (v := v+d) for n, d in EZ]; return O
def tel_(n, t, g=.3, p=0., s=3.0, sert=.42): koy(tel(n, s, sert), t, g, p, .5)
def ezgi_tel(t0, q, a=0, b=16, g=.26, p=.1, okt=0):
    t = t0
    for n, d in olcu(a, b): tel_(n[:-1]+str(int(n[-1])+okt), t, g, p, 2.8); t += d*q
    return t
def ezgi_cin(t0, q, a=0, b=16, g=.05, okt=1):
    t = t0
    for n, d in olcu(a, b): cin(n[:-1]+str(int(n[-1])+okt), t, g, 2.6, .2); t += d*q
    return t
def eslik(t0, q, a=0, b=16, g=.16, dolu=1.):
    """Kırık akor; ezgi susunca da sürer."""
    for i in range(a, b):
        A = AK_[i % 16]; t = t0+(i-a)*3*q; [tel_(n, t+j*q, g*(1.15 if j == 0 else .8), -.35+.25*j, 3.0) for j, n in enumerate(A)]
        if dolu > .5: [tel_(n, t+(j+.5)*q, g*.42*dolu, .15+.15*j, 2.0, .5) for j, n in enumerate((A[1], A[2]))]
def _bic(f): return sum(a*np.exp(-((f-c)/w)**2) for c, w, a in ((470, 190, 1.), (980, 260, .42), (2750, 420, .12), (3650, 500, .06)))+.02
def kiz_sesi(ns, t0, q, g=.10, p=0., y=.9, nefes=.05, kes=None, kay=.09):
    """ns: [(nota, vuruş)]; bağlı söyler. kes: saniye, orada birden kesilir."""
    D = np.array([d*q for _, d in ns]); T = np.concatenate([[0], np.cumsum(D)]); m = int((T[-1]+.35)*SR); u = np.arange(m)/SR; hd = np.array([hz(n) for n, _ in ns]); i = np.clip(np.searchsorted(T, u, 'right')-1, 0, len(ns)-1); lf = np.log2(hd)[i]; k = max(1, int(kay*SR)); w = np.hanning(k); lf = np.convolve(np.pad(lf, (k//2, k-1-k//2), 'edge'), w/w.sum(), 'valid')[:m]
    r = u-T[i]; vb = .20*np.clip((r-.22)/.35, 0, 1)*np.sin(2*np.pi*5.3*u+.4*np.sin(u)); f = 2**(lf+vb/12); ph = 2*np.pi*np.cumsum(f)/SR; x = np.zeros(m); fa = f[::256]; ua = u[::256]
    for h in range(1, 15): am = _bic(h*fa)/h**.55; x += np.interp(u, ua, am)*np.sin(h*ph+h*.7)
    e = np.ones(m)
    for j in range(len(ns)): a = int(T[j]*SR); n_ = int(.09*SR); e[a:a+n_] *= .72+.28*np.linspace(0, 1, len(e[a:a+n_]))
    e *= np.minimum(1, u/.16)*np.clip((T[-1]+.30-u)/.42, 0, 1)*(.86+.14*np.sin(np.pi*np.clip(r/D[i], 0, 1))); x = x*e*.55+bant(rg.normal(0, 1, m), 1400, 6500)*nefes*e
    if kes is not None: c = int(kes*SR); x = x[:c]; x[-96:] *= np.linspace(1, 0, 96)
    koy(x, t0, g, p, y); return t0+T[-1]
# ---- kâğıt
def hisirti(t0, s=.7, g=.16, p=0., a=1400, b=9000, yog=60):
    """Kâğıt hışırtısı: seyrek çıtırtılar ve hava."""
    m = int(s*SR); u = np.linspace(0, 1, m); im = (rg.random(m) < yog/SR)*rg.normal(0, 1, m)*6; q = np.exp(-np.arange(int(.012*SR))/SR*420)*rg.normal(0, 1, int(.012*SR)); x = fftconvolve(im, q)[:m]+rg.normal(0, .35, m); ef(bant(x, a, b)*np.sin(np.pi*u)**.8*(.6+.4*np.sin(u*23+rg.random()*6))/2.4, t0, g, p, .12)
def sayfa_sesi(t0, sure=1.25, g=.34):
    """Köşe kıpırdar, yaprak döner, yatar: sağdan sola."""
    hisirti(t0-.95, .55, g*.38, .75, 2200, 10000, 40)
    for i in range(9): hisirti(t0+sure*(i/10.), .34, g*(.45+.55*np.sin(np.pi*(i+.5)/9)), .8-1.6*i/9, 1000-50*i, 8000-400*i, 110)
    supur(t0, sure, g*.95, 260, 3400, -1); m = int(.22*SR); u = np.arange(m)/SR; ef((bant(rg.normal(0, 1, m), 130, 900)*np.exp(-u*30)+.4*np.sin(2*np.pi*95*u)*np.exp(-u*26)), t0+sure*.93, g*.8, -.6, .3)
def pat(t0, g=.2, p=0., f=420): m = int(.10*SR); u = np.arange(m)/SR; ef(bant(rg.normal(0, 1, m), f, f*5)*np.exp(-u*70)+.5*np.sin(2*np.pi*f*.6*u)*np.exp(-u*55), t0, g, p, .2)   # kâğıt yerine oturur
def makas(t0, g=.3, p=0.):
    for d, a, k in ((0, .5, 60), (.09, 1., 38)): m = int(.16*SR); u = np.arange(m)/SR; x = sum(np.sin(2*np.pi*f*u+i)*w for i, (f, w) in enumerate(((3150, 1), (4710, .7), (6890, .5), (8420, .3))))*np.exp(-u*k)*.3+bant(rg.normal(0, 1, m), 2500, 11000)*np.exp(-u*k*1.2); ef(x, t0+d, g*a, p, .35)
def balina_sesi(t0, g=.2, p=.3, s=3.2): m = int(s*SR); u = np.linspace(0, 1, m); f = 118*2**(.55*np.sin(np.pi*u*1.15)-.12*u); ph = 2*np.pi*np.cumsum(f)/SR; ef((np.sin(ph)+.45*np.sin(2*ph)+.22*np.sin(3*ph)+.1*np.sin(5*ph))*np.sin(np.pi*u)**.9*(.8+.2*np.sin(2*np.pi*6*u*s)), t0, g, p, 1.)
def fisek_sesi(t0, g=.2, p=0.):
    m = int(.5*SR); u = np.arange(m)/SR; ef(np.sin(2*np.pi*(62+50*np.exp(-u*30))*u)*np.exp(-u*9)+bant(rg.normal(0, 1, m), 200, 2200)*np.exp(-u*18)*.5, t0, g, p, .8); m = int(1.1*SR); im = (rg.random(m) < 90/SR)*rg.normal(0, 1, m)*4; u = np.linspace(0, 1, m); ef(bant(fftconvolve(im, np.exp(-np.arange(300)/60.))[:m], 1800, 9000)*(1-u)**1.5, t0+.12, g*.30, p, .5)
def koro(kok, t0, s, g=.04): [kiz_sesi([(n, 1)], t0+.05*i, s, g, -.7+1.4*i/max(1, len(kok)-1), 1., .03) for i, n in enumerate(kok)]
