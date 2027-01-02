"""Dostoyevski'nin sesleri: hepsi hesapla üretilir. Müzik kutusu, keçeli piyano, yaylı, bas koro, çan, çıngırak, kar, rüzgâr, buz, mum.
Ezgi özgün: re minör vals (KIS), fa majör ikinci yarı (YAZ). Kutu, filmin beş dakikasını taşıyan çalgıdır."""
import numpy as np, wave
from scipy.signal import butter, sosfilt, fftconvolve, sosfiltfilt
SR = 48000; rg = np.random.default_rng(1849)
IZ = {}
def basla(sure):
    for k in ('mz', 'ef', 'mzy', 'efy'): IZ[k] = np.zeros((int((sure+8)*SR), 2), np.float32)
AD = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def mid(n):
    if not isinstance(n, str): return n
    v = AD[n[0]]; q = 1
    while q < len(n) and n[q] in '#b': v += 1 if n[q] == '#' else -1; q += 1
    return 12*(int(n[q:])+1)+v
def hz(n): return 440*2**((mid(n)-69)/12)
YK = {'mz': 1., 'ef': 1.}
def mekan(mz=1., e=None):
    """Sesin durduğu yer: 1'den küçük yakın ve kuru (sofra, kulak dibi), büyük geniş ve boş (ova, boş oda)."""
    YK['mz'] = mz; YK['ef'] = mz if e is None else e
def koy(x, t, g=1., p=0., y=.25, yol='mz'):
    """x tek kanal; p -1..1; y yankı payı."""
    i = int(round(t*SR)); x = np.asarray(x, np.float32)
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), len(IZ[yol])-i)
    if n <= 0: return
    a = (p+1)*np.pi/4; L, R = np.cos(a)*g*1.2, np.sin(a)*g*1.2; IZ[yol][i:i+n, 0] += x[:n]*L; IZ[yol][i:i+n, 1] += x[:n]*R
    y *= YK[yol]
    if y: IZ[yol+'y'][i:i+n, 0] += x[:n]*L*y; IZ[yol+'y'][i:i+n, 1] += x[:n]*R*y
GN = 1.
def ef(x, t, g=1., p=0., y=.15): koy(x, t, g*GN, p, y, 'ef')
def bant(x, a, b, n=2): return sosfilt(butter(n, [a/(SR/2), min(b/(SR/2), .98)], 'band', output='sos'), x)
def alcak(x, f, n=2): return sosfilt(butter(n, min(f/(SR/2), .98), output='sos'), x)
def yuksek(x, f, n=2): return sosfilt(butter(n, f/(SR/2), 'high', output='sos'), x)
def gur(m): return rg.normal(0, 1, m)
def zarf(m, a, b):
    e = np.ones(m); i, j = min(m//2, int(a*SR)), min(m//2, int(b*SR)); e[:i] *= .5-.5*np.cos(np.pi*np.arange(i)/max(1, i)); e[m-j:] *= .5+.5*np.cos(np.pi*np.arange(j)/max(1, j)); return e
_B = {}
def _son(ad, *k, f):
    if (ad, k) not in _B: _B[(ad, k)] = f()
    return _B[(ad, k)]
# ---- müzik kutusu
def kutu(n, t, g=.2, p=0., y=.5, s=2.6):
    def f():
        q = hz(n); m = int(s*SR); u = np.arange(m)/SR; k = (q/523)**.45; x = sum(w*np.sin(2*np.pi*q*r*u+i)*np.exp(-u*d*k) for i, (r, w, d) in enumerate(((1, 1, 2.1), (1.0018, .45, 1.7), (2.003, .16, 4.2), (5.41, .20, 9), (6.27, .10, 13), (11.2, .05, 24)))); c = bant(gur(int(.012*SR)), 2500, 9000)*np.exp(-np.arange(int(.012*SR))/90); x[:len(c)] += .22*c; x[:60] *= np.linspace(0, 1, 60); return x*zarf(m, 0, .3)*.55
    koy(_son('kutu', n, s, f=f), t+rg.normal(0, .004), g*rg.uniform(.9, 1.08), p, y)
# ---- keçeli piyano
def piyano(n, t, g=.2, p=0., s=3.4, y=.35, sert=.5):
    def f():
        q = hz(n); m = int(s*SR); u = np.arange(m)/SR; B = .00028*(q/220)**1.2; x = np.zeros(m)
        for i in range(1, 15):
            r = q*i*np.sqrt(1+B*i*i)
            if r > 9000: break
            w = np.exp(-(i-1)*(.62-.30*sert))/(1+.06*i); d = (.55+.26*i)*(q/220)**.35; x += w*(np.sin(2*np.pi*r*u+i*1.3)*(.7*np.exp(-u*d*1.9)+.3*np.exp(-u*d*.45))+.35*np.sin(2*np.pi*r*1.0009*u+i)*np.exp(-u*d))
        h = alcak(gur(int(.05*SR)), 900)*np.exp(-np.arange(int(.05*SR))/500); x[:len(h)] += h*.35; a = int(.006*SR); x[:a] *= np.linspace(0, 1, a); return x*zarf(m, 0, .5)*.42
    koy(_son('pn', n, s, sert, f=f), t+rg.normal(0, .006), g*rg.uniform(.92, 1.06), p, y)
# ---- yaylılar
def yayli(n, t, s, g=.1, p=0., atak=.7, birak=1., parlak=1., y=.4):
    m = int((s+birak)*SR); u = np.arange(m)/SR; q = hz(n); x = np.zeros(m)
    for i in range(6):
        c = 2**(rg.normal(0, 5.5)/1200); v = 1+.0032*np.sin(2*np.pi*(5.1+.25*i)*u+i*1.7)*np.minimum(1, u/1.2); ph = np.cumsum(q*c*v)/SR+rg.random(); x += 2*(ph % 1)-1
    x = alcak(alcak(x, min(9000, (q*3.4+420)*parlak), 2), min(12000, 2600*parlak+q), 1); koy(x*zarf(m, atak, birak)*.10, t, g*3.2, p, y)
def akor(N, t, s, g=.08, **k): [yayli(n, t+rg.uniform(0, .05), s, g*(1.1 if i == 0 else .85), -.45+.9*i/max(1, len(N)-1), **k) for i, n in enumerate(N)]
# ---- bas koro, 'o'
def koro(n, t, s, g=.1, p=0., y=.6, atak=1.2, birak=1.6, _ust=False):
    if hz(n) < 105 and not _ust: koro(mid(n)+12, t, s, g*.55, p, y, atak*1.2, birak, True); g *= .42                                  # pes koro telefonda duyulmaz, evde gürler: üstüne sekizlisi
    m = int((s+birak)*SR); u = np.arange(m)/SR; q = hz(n); x = np.zeros(m)
    for i in range(7):
        v = 1+.004*np.sin(2*np.pi*(4.6+.2*i)*u+i)+.002*np.sin(2*np.pi*.7*u+2*i); ph = 2*np.pi*np.cumsum(q*2**(rg.normal(0, 7)/1200)*v)/SR; k = np.arange(1, int(min(26, 3600/q))); F = sum(a*np.exp(-((k*q-f)/b)**2) for f, a, b in ((400, 1., 95), (780, .55, 130), (2500, .10, 260)))+.02
        for kk, ff in zip(k, F): x += ff*np.sin(ph*kk+i*kk)
    koy(x*zarf(m, atak, birak)*.05, t, g, p, y)
# ---- çan ve çıngırak
def can(t, g=.3, n='D3', p=0., s=9., y=.6):
    def f():
        q = hz(n); m = int(s*SR); u = np.arange(m)/SR; x = sum(w*np.sin(2*np.pi*q*r*u+i*2)*np.exp(-u*d) for i, (r, w, d) in enumerate(((.5, .7, .34), (1, .8, .5), (1.19, .55, .7), (1.5, .3, .9), (2, .6, 1.1), (2.52, .25, 1.7), (3.01, .2, 2.3), (4.1, .16, 3.4), (5.4, .1, 5)))); x[:200] *= np.linspace(0, 1, 200); return x*zarf(m, 0, 2.)*.3
    koy(_son('can', n, s, f=f), t, g, p, y, 'ef')
def cingirak(t, s, d=.36, g=.05, p=0., cam=False):
    """Kızak çıngırağı: her adımda bir tutam. cam: kapalı pencerenin ardından duyulur (boğuk, uzak)."""
    for i in range(int(s/d)):
        a = t+i*d+rg.normal(0, .008); e = np.sin(np.pi*(i+.5)/(s/d))**.4
        for j in range(7): q = rg.uniform(1500, 2900) if cam else rg.uniform(3200, 6400); m = int(.28*SR); u = np.arange(m)/SR; ef(np.sin(2*np.pi*q*u)*np.exp(-u*rg.uniform(16, 30))*(1-np.exp(-u*(260 if cam else 700)))*(.55 if cam else 1.), a+rg.uniform(0, .05), g*e*rg.uniform(.3, 1)*(1 if i % 2 == 0 else .55), p+rg.uniform(-.2, .2), .25)
# ---- hava
def ruzgar(t, s, g=.1, a=180, b=900, tohum=1, yuk=.6):
    """Rüzgâr: gelir geçer; dip uğultusu yok, arada susar."""
    m = int(s*SR); r = np.random.default_rng(tohum); N = int(s*.7)+4; k = np.interp(np.arange(m), np.linspace(0, m, N), r.uniform(.0, 1, N)**1.7); w_ = max(3, int(.9*SR)); c_ = np.cumsum(np.pad(k, (w_//2, w_-w_//2), 'edge')); k = (c_[w_:]-c_[:-w_])[:m]/w_; g = g*(.46 if b < 3000 else .62); a = max(a, 260)
    for p in (-.7, .7): x = bant(r.normal(0, 1, m), a, b, 2)*(.25+.75*k)+yuk*.6*bant(r.normal(0, 1, m), 700, 1600, 2)*k*k; ef(x*zarf(m, min(2, s/3), min(2.5, s/3))*.5, t, g, p, .1)
def oda(t, s, g=.02): [ef(bant(gur(int(s*SR)), 130, 520, 1)*zarf(int(s*SR), .8, .8), t, g*.42, p, 0) for p in (-.6, .6)]
def mum_c(t, s, g=.03):
    """Mum çıtırtısı."""
    q = t
    while q < t+s: m = int(rg.uniform(.004, .014)*SR); ef(bant(gur(m), 1500, 7000)*np.exp(-np.arange(m)/(m/4)), q, g*rg.uniform(.3, 1), rg.uniform(0, .5), .2); q += rg.exponential(.33)
def yan(t, g=.2, p=0.): m = int(1.1*SR); u = np.linspace(0, 1, m); ef(bant(gur(m), 300, 2600)*np.sin(np.pi*u**.35)**2*(1-u), t, g, p, .3)          # mum yanar
def adim_kar(t, g=.2, p=0., y=.12):
    """Karda bir adım: gıcır."""
    m = int(.34*SR); u = np.arange(m)/SR; T_ = gur(m)*(rg.random(m) < .008)*4                 # ezilen tanecikler: seyrek çıtırtı; önce topuk, sonra burun
    e = np.exp(-((u-.055)/.034)**2)+.75*np.exp(-((u-.185)/.050)**2); ef(alcak(bant(T_, 600, 1900)*.8+bant(gur(m), 320, 1000)*.36+bant(gur(m), 130, 420)*.55, 1900)*e, t, g*rg.uniform(.85, 1.1), p, y)
def adim_tas(t, g=.2, p=0., y=.8): m = int(.22*SR); u = np.arange(m)/SR; ef(bant(gur(m), 120, 900)*np.exp(-u*42)+.5*bant(gur(m), 1500, 4200)*np.exp(-u*90)+.6*np.sin(2*np.pi*78*u)*np.exp(-u*30), t, g, p, y)
def kapi_s(t, g=.4, p=0., y=.7): m = int(.9*SR); u = np.arange(m)/SR; ef(sum(np.sin(2*np.pi*f*u)*np.exp(-u*d)*w for f, d, w in ((58, 9, 1), (93, 13, .7), (141, 19, .4)))+bant(gur(m), 90, 900)*np.exp(-u*26)*.9+bant(gur(m), 1800, 5200)*np.exp(-u*60)*.25, t, g, p, y)
def surgu(t, g=.2, p=0., y=.5):
    for dt, f in ((0, 1900), (.11, 2500), (.16, 1500)): m = int(.3*SR); u = np.arange(m)/SR; ef(alcak(sum(np.sin(2*np.pi*f*.62*r*u+i)*np.exp(-u*(26+11*i)) for i, r in enumerate((1, 1.63, 2.41)))*.24+bant(gur(m), 420, 2200)*np.exp(-u*70)*1.1, 2600), t+dt, g*.72*(.7 if dt else 1), p, y)
def gicir(t, s=.8, g=.1, p=0., f=230, y=.4):
    """Tahta gıcırtısı: kısa takılmalar, tahtanın kendi rezonansıyla; keskin değil, kuru."""
    m = int(s*SR); r = np.random.default_rng(int(t*10) % 9973); x = np.zeros(m); q = .02
    while q < s-.03:
        u = q/s; h = (f*.14)*(.55+.9*np.sin(np.pi*u)**1.2); x[int(q*SR)] += r.uniform(.4, 1)*np.sin(np.pi*u)**.7; q += r.uniform(.75, 1.3)/h
    v = np.arange(int(.05*SR))/SR; k = sum(w*np.sin(2*np.pi*f*c*v)*np.exp(-v*d) for c, d, w in ((2.3, 90, 1.), (3.7, 120, .55), (5.4, 170, .25))); ef(alcak(np.convolve(x, k)[:m], 1900)*.9, t, g*.8, p, y)
def kalem_s(t, s, g=.04, p=.2):
    """Tüy kalem: kelime kelime, arada mürekkebe uzanır; kâğıdın yumuşak hışırtısı."""
    q = t
    while q < t+s-.1:
        for _ in range(int(rg.integers(2, 5))):
            if q > t+s-.1: break
            d = rg.uniform(.05, .12); m = int(d*SR); u = np.linspace(0, 1, m); ef(alcak(bant(gur(m), 800, 2200, 1), 1800)*np.sin(np.pi*u)**1.6, q, g*.22*rg.uniform(.35, 1), p, .2); q += d+rg.uniform(.01, .05)
        q += rg.uniform(.45, 1.15)
def buz_kazi(t, s=.3, g=.14, p=-.1): m = int(s*SR); u = np.linspace(0, 1, m); k = np.interp(np.arange(m), np.linspace(0, m, 14), rg.uniform(.3, 1, 14)); ef(alcak(bant(gur(m), 700, 2500, 1), 2400)*k*np.sin(np.pi*u)**1.2, t, g*.52, p, .2)
def nal_kar(t, g=.2, p=0., y=.15): m = int(.2*SR); u = np.arange(m)/SR; a_ = 1-np.exp(-u/.005); ef((.30*np.sin(2*np.pi*(104+26*np.exp(-u*40))*u)*np.exp(-u*46)+.62*alcak(bant(gur(m), 180, 900, 1), 1100)*np.exp(-u*34)+.16*bant(gur(m), 900, 2200, 1)*np.exp(-u*60))*a_, t, g*rg.uniform(.6, 1.05), p, y)
def at_yur(t, s, d=.30, g=.13, p0=0., p1=0., e=None):
    for i in range(int(s/d)): v = i*d/s; nal_kar(t+i*d+(.03 if i % 2 else 0)+rg.uniform(-.012, .012), g*(e(v) if e else min(1, .35+v/.18)*min(1, (1-v)/.28+.12)), p0+(p1-p0)*v)
def tekerlek(t, s, g=.08, p0=0., p1=0., e=None):
    m = int(s*SR); u = np.linspace(0, 1, m); k = np.interp(np.arange(m), np.linspace(0, m, int(s*7)+3), rg.uniform(.4, 1, int(s*7)+3))*(np.array([e(v) for v in np.linspace(0, 1, 60)])[(u*59).astype(int)] if e else 1); x = (bant(gur(m), 120, 520, 1)*.8+bant(gur(m), 900, 3000)*.16)*k*zarf(m, .3, .5); [ef(x*w, t, g*.66, q, .1) for q, w in ((min(1, p0+.3), 1-.5*u), (min(1, p1), .5+.5*u))]
def at_nefes(t, g=.12, p=0.): m = int(.8*SR); u = np.linspace(0, 1, m); ef(alcak(bant(gur(m), 260, 1300, 1), 1800)*np.sin(np.pi*u)**1.5*(1+.6*np.sin(2*np.pi*26*u*.8)), t, g*.7, p, .48)
def pirilti(t, g=.03, p=0., n=6, ust='A6'): [kutu(mid(ust)+q, t+i*.055, g*(1-.08*i), p+.1*i, .8, 1.6) for i, q in enumerate((0, 5, 8, 12, 17, 20)[:n])]
def nefes_s(t, g=.05, p=0., s=1.1): m = int(s*SR); u = np.linspace(0, 1, m); ef(alcak(bant(gur(m), 380, 1300, 1), 1900)*np.sin(np.pi*u**.7)**2, t, g*.8, p, .15)
def gum(t, g=.4, f=58, s=2.0, y=.4): m = int(s*SR); u = np.arange(m)/SR; ef(np.sin(2*np.pi*(f+22*np.exp(-u*16))*u)*np.exp(-u*2.6)+.3*alcak(gur(m), 130)*np.exp(-u*7), t, g, 0, y)
def fis(t, s=.9, g=.06, p=0., a=500, b=4500, us=1.6):
    """Geçiş soluğu: yumuşak girer, tepesi kısık; hışırtı değil hava."""
    s *= 1.15; m = int(s*SR); u = np.linspace(0, 1, m); ef(alcak(bant(gur(m), a*.7, min(b, 2300)*.8, 1), 2100)*np.sin(np.pi*u**(.6*us+.4))**2.4, t-.08*s, g*.95, p, .4)
# ---- ezgi (nota, vuruş); 3/4
KIS = [('D5', 2), ('E5', 1), ('F5', 2), ('A4', 1), ('G4', 1.5), ('A4', .5), ('Bb4', 1), ('A4', 3), ('F5', 2), ('E5', 1), ('D5', 1.5), ('C#5', .5), ('D5', 1), ('E5', 1), ('Bb4', 1), ('C#5', 1), ('D5', 3)]
KIS_A = [('D3', 'A3', 'F4'), ('F3', 'A3', 'D4'), ('G2', 'D3', 'Bb3'), ('A2', 'E3', 'C#4'), ('Bb2', 'F3', 'D4'), ('G2', 'D3', 'Bb3'), ('A2', 'G3', 'C#4'), ('D3', 'A3', 'F4')]
YAZ = [('A5', 2), ('G5', 1), ('F5', 2), ('C5', 1), ('D5', 1), ('F5', 1), ('Bb5', 1), ('A5', 3), ('G5', 2), ('F5', 1), ('E5', 1.5), ('D5', .5), ('C5', 1), ('Bb4', 1), ('D5', 1), ('G5', 1), ('F5', 3)]
YAZ_A = [('F3', 'C4', 'A4'), ('A2', 'F3', 'C4'), ('Bb2', 'F3', 'D4'), ('C3', 'A3', 'F4'), ('G2', 'D3', 'Bb3'), ('C3', 'G3', 'E4'), ('Bb2', 'G3', 'E4'), ('F3', 'C4', 'A4')]
assert sum(d for _, d in KIS) == 24 and sum(d for _, d in YAZ) == 24 and len(KIS) == 17
def ezgi(E, t, q, a=0, b=99, cal=kutu, g=.2, p=0., okt=0, **k):
    """E'nin a-b notaları; döndürür: bitiş anı."""
    for n, d in E[a:b]: cal(mid(n)+12*okt, t, g, p, **k); t += d*q
    return t
def vals(A, t, q, a=0, b=8, g=.09, cal=piyano, **k):
    """Üç vuruş eşlik: bas, iki kere el."""
    for i, (x, y_, z) in enumerate(A[a:b]): T = t+3*q*i; cal(x, T, g*1.15, -.25, **k); [cal(n, T+j*q, g*.62, .1+.15*m, **k) for j in (1, 2) for m, n in enumerate((y_, z))]
# ---- bitiriş
def _ir(s, a, b, tohum):
    m = int(s*SR); r = np.random.default_rng(tohum); u = np.arange(m)/SR; o = []
    for k in range(2): x = r.normal(0, 1, m); lo, hi = alcak(x, 1800, 1), yuksek(x, 1800, 1); y = lo*np.exp(-u*a)+hi*np.exp(-u*b)*.7; y *= np.minimum(1, u/.018); o.append(y/np.sqrt((y**2).sum()))
    return o
def _oda_ir(rt, erken, tohum):
    """Gerçek bir yerin yankısı: önce duvarlardan dönen birkaç tek ses, ardından her bandı kendi hızında sönen kuyruk. rt: 250 altı, 250–1000, 1000–3500, üstü (saniye)."""
    m = int((max(rt)*1.25+.1)*SR); r = np.random.default_rng(tohum); u = np.arange(m)/SR; o = []
    for k in range(2):
        x = r.normal(0, 1, m); B = (alcak(x, 250, 1), bant(x, 250, 1000, 1), bant(x, 1000, 3500, 1), yuksek(x, 3500, 1)); y = sum(b*w*10**(-3*u/q) for b, w, q in zip(B, (.44, .56, .74, .40), rt)); y *= .5-.5*np.cos(np.pi*np.clip((u-.012)/.045, 0, 1)); y /= np.sqrt((y**2).sum()); z = np.zeros(m)
        for i in range(10): d = .0065*1.235**(i+r.uniform(-.35, .35))*(1+.05*k); j = int(d*SR); w = np.hanning(int(18+i*7)); z[j:j+len(w)] += w/np.sqrt((w*w).sum())*r.choice((-1, 1))*(.0065/d)**.62
        z = yuksek(alcak(z, 4200, 1), 170, 1); o.append((y*np.sqrt(1-erken)+z/np.sqrt((z*z).sum())*np.sqrt(erken))*.82)
    return o
def karistir(sure, sus=(), soz=None):
    """İki veri yolunu yankısıyla toplar. sus: [(a,b)] tam sessizlik. soz: konuşma varken müziği kısan zarf (dizi, 0-1)."""
    o = {}
    for k, ir, kt in (('mz', _oda_ir((1.7, 1.75, 1.2, .6), .34, 5), .95), ('ef', _oda_ir((.9, 1.0, .75, .42), .40, 6), .90)): x = IZ[k].copy(); [x.__setitem__((slice(None), c), x[:, c]+fftconvolve(IZ[k+'y'][:, c], ir[c])[:len(x)]*kt) for c in range(2)]; o[k] = x
    n = int(sure*SR); mz, e = o['mz'][:n], o['ef'][:n]
    for a, b in sus:
        w = np.ones(n); i, j = int(a*SR), int(b*SR); f = int(.35*SR); w[i:j] = 0; w[max(0, i-f):i] = np.linspace(1, 0, f)[-min(f, i):]; w[j:j+f] = np.linspace(0, 1, f)[:max(0, n-j)]; mz = mz*w[:, None]
    if soz is not None: mz = mz*(1-.5*soz[:n, None])
    return mz, e
def yaz_wav(p, x):
    x = np.clip(x, -1, 1); w = wave.open(p, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
