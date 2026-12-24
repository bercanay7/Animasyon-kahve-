"""Truva'nın çalgı, ses ve mekân motoru: numpy/scipy sentezi, örnek ses yok, telifsiz. Beste muzik.py'de.
Kökü mitolojiler/audio/motor.py; tel, yay, nefes, ses ve yankı bu film için fiziksel modelle yeniden yazıldı.
Düzey dili: her çalgı g=0 dB iken 400 ms'lik K-ağırlıklı gürlüğü REF (-18 LUFS) olacak biçimde ayarlıdır; besteci dB ile konuşur."""
import os
for _k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '2')
import hashlib, inspect, subprocess, functools
import numpy as np
from scipy import fft as sfft
from scipy.signal import butter, sosfilt, lfilter, resample_poly
SR, SRY = 48000, 24000                                   # SRY: yaylı, koro ve kalabalık (üst sınırı 12 kHz yeter)
REF = -18.
KOK = os.path.dirname(os.path.abspath(__file__)); VERI = '/tmp/claude-0/s/168265060195/scratchpad/truva/ses'; ONB = VERI+'/onbellek'; EFK = VERI+'/efekt'
os.makedirs(ONB, exist_ok=True)
f32 = np.float32; IS = 1 if os.environ.get('ISCI') else 2                    # FFT iş parçacığı: işçi süreçte bir
# ───────────────────────────────────────────── temel ─────────────────────────────────────────────
_PC = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
def nota(s):
    """'A4' -> 69, 'F#3', 'Bb2'; sayı olduğu gibi döner"""
    if not isinstance(s, str): return float(s)
    p, i = _PC[s[0]], 1
    while s[i] in 'b#': p += 1 if s[i] == '#' else -1; i += 1
    return 12.*(int(s[i:])+1)+p
def N(s): return [nota(q) for q in s.split()] if isinstance(s, str) else [nota(q) for q in s]
hz = lambda m: 440.*2.**((np.asarray(m, float)-69.)/12.)
db = lambda x: 10.**(np.asarray(x, float)/20.)
@functools.lru_cache(None)
def _sos(tip, f, fs, n): return butter(n, f, tip, fs=fs, output='sos')
def alc(x, f, fs=SR, n=2): return sosfilt(_sos('lowpass', float(f), fs, n), x, axis=0)
def yuk(x, f, fs=SR, n=2): return sosfilt(_sos('highpass', float(f), fs, n), x, axis=0)
def bant(x, a, b, fs=SR, n=2): return sosfilt(_sos('bandpass', (float(a), float(b)), fs, n), x, axis=0)
def konv(x, h, n=None):
    """uzun sinyal * darbe cevabı (tek FFT)"""
    n = n or len(x)+len(h)-1; L = sfft.next_fast_len(len(x)+len(h)-1, real=True); return sfft.irfft(sfft.rfft(x, L, axis=0, workers=IS)*sfft.rfft(h, L, axis=0, workers=IS), L, axis=0, workers=IS)[:n]
def yavas(r, n, hiz, fs):
    """yumuşak rastgele eğri (ss~1): saniyede hiz düğüm, kübik ara değer"""
    k = max(4, int(n/fs*hiz)+4); q = r.standard_normal(k+3); u = np.linspace(1, k-1, n); i = u.astype(int); t = u-i; a, b, c, d = q[i-1], q[i], q[i+1], q[i+2]
    return b+.5*t*(c-a+t*(2*a-5*b+4*c-d+t*(3*(b-c)+d-a)))
def kos(n): return .5-.5*np.cos(np.linspace(0, np.pi, max(int(n), 1)))
def uclar(x, gir, cik, fs=SR):
    """baş ve son yumuşatması (sn)"""
    x = np.array(x, float); a, b = min(len(x), int(gir*fs)), min(len(x), int(cik*fs)); w = np.ones(len(x))
    if a: w[:a] = kos(a)
    if b: w[-b:] *= kos(b)[::-1]
    return x*(w if x.ndim == 1 else w[:, None])
_KB = (np.array([1.53512485958697, -2.69169618940638, 1.19839281085285]), np.array([1., -1.69065929318241, .73248077421585])), (np.array([1., -2., 1.]), np.array([1., -1.99004745483398, .99007225036621]))
def kagir(x):
    """BS.1770 K ağırlığı (48 kHz)"""
    for b, a in _KB: x = lfilter(b, a, x, axis=0)
    return x
def lufs_an(x, sn=.4, adim=.05):
    """anlık gürlük eğrisi (LUFS), pencere sn, adım adim"""
    y = kagir(np.asarray(x, float)); p = (y**2).sum(1) if y.ndim == 2 else y**2; w, h = int(sn*SR), int(adim*SR)
    c = np.concatenate([[0], np.cumsum(np.concatenate([p, np.zeros(max(0, w-len(p)))]))]); i = np.arange(0, len(c)-w, h); return -.691+10*np.log10((c[i+w]-c[i])/w+1e-12)
def gur(x): return float(lufs_an(x).max())
def oku(f, sr=SR, kanal=1):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', str(kanal), '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, f32); return x.astype(float) if kanal == 1 else x.reshape(-1, kanal).astype(float)
def yaz(f, x, sr=SR):
    x = np.asarray(x, f32); k = 1 if x.ndim == 1 else x.shape[1]; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(sr), '-ac', str(k), '-i', '-', '-c:a', 'pcm_f32le', f], input=x.tobytes(), check=True)
def _imza(*q): return hashlib.md5(''.join(inspect.getsource(v) if callable(v) else repr(v) for v in q).encode()).hexdigest()[:8]
def sakla(ad, f, *bagli):
    """pahalı sesi diskte tutar; üreten kod (bagli) değişince yenilenir"""
    p = f'{ONB}/{ad}_{_imza(f, *bagli)}.npy'
    if os.path.exists(p): return np.load(p)
    x = np.asarray(f(), f32); q = f'{p}.{os.getpid()}.npy'; np.save(q, x); os.replace(q, p); return x
# ───────────────────────────────────────────── gövdeler (tahta kutu, deri) ─────────────────────────────────────────────
# n kip, f0..f1 arası; Q aralığı; eğri (Hz, dB); dogru: gövdeye uğramadan gelen ses
GOVDE = dict(
    lavta=dict(tohum=11, n=44, f0=96, f1=7000, Q=(9, 26), egri=((90, -7), (130, 1), (240, 3), (480, 1), (900, 1), (1800, 0), (3000, -3), (7000, -10)), sap=2.6, dogru=.55),
    lir=dict(tohum=23, n=38, f0=170, f1=8000, Q=(7, 20), egri=((160, -8), (260, 2), (420, 4), (760, 2), (1300, 3), (2400, 1), (4200, -4), (8000, -12)), sap=3., dogru=.45),
    altin=dict(tohum=31, n=46, f0=110, f1=9000, Q=(8, 22), egri=((100, -4), (220, 1), (500, 1), (1200, 1), (2600, 1), (5000, -2), (9000, -8)), sap=1.8, dogru=.8),
    bas=dict(tohum=47, n=40, f0=58, f1=4000, Q=(8, 22), egri=((55, -6), (90, 1), (170, 3), (330, 2), (700, 2), (1500, 0), (4000, -9)), sap=2.4, dogru=.6),
    tiz=dict(tohum=5, n=64, f0=235, f1=10500, Q=(11, 30), egri=((200, -16), (280, -6), (440, -1), (560, 3), (900, 1), (1300, 2), (2400, 5), (3600, 4), (5500, 1), (8000, -5), (11000, -12)), sap=4.2, dogru=.3),
    tenor=dict(tohum=6, n=64, f0=140, f1=9500, Q=(11, 30), egri=((120, -14), (170, -5), (290, 1), (480, 2), (800, 2), (1250, 3), (2100, 4), (3200, 2), (5000, -2), (9000, -10)), sap=4., dogru=.3),
    pes=dict(tohum=7, n=60, f0=74, f1=6500, Q=(10, 28), egri=((62, -10), (92, -2), (170, 2), (300, 2), (560, 2), (950, 2), (1700, 2), (2700, -1), (5200, -9)), sap=3.6, dogru=.3),
    at=dict(tohum=1502, n=34, f0=62, f1=1900, Q=(10, 24), egri=((60, 0), (140, 2), (330, 4), (620, 5), (980, 3), (1500, -2), (1900, -6)), sap=2.5, dogru=.25))
@functools.lru_cache(None)
def govde(ad, fs=SR):
    p = GOVDE[ad]; r = np.random.default_rng(p['tohum']); n = int(.32*fs); t = np.arange(n)/fs; f = np.geomspace(p['f0'], p['f1'], p['n'])*r.uniform(.95, 1.05, p['n']); e = np.array(p['egri'], float); g = db(np.interp(np.log2(f), np.log2(e[:, 0]), e[:, 1])+r.normal(0, p['sap'], p['n'])); Q = r.uniform(*p['Q'], p['n']); h = np.zeros(n)
    for q, a, k in zip(f, g, Q):
        if q < fs*.45: al = np.pi*q/k; h += a*2*al/fs*np.exp(-al*t)*np.sin(2*np.pi*q*t+r.uniform(-.6, .6))
    h[0] += p['dogru']; H = np.abs(np.fft.rfft(h, 1 << 16)); F = np.fft.rfftfreq(1 << 16, 1/fs); m = (F > 200) & (F < 3000); return h/np.sqrt((H[m]**2).mean())
# ───────────────────────────────────────────── çekilen tel (kipli model) ─────────────────────────────────────────────
# B: uyumsuzluk · yer: çekme noktası · us: üst seslerin eğimi · p0,p1: tırnağın yumuşaklığı (kaçıncı üst sese kadar) · b0: hava ve köprü kaybı · Q: telin iç kaybı · iki: ikinci titreşim yönü · tik: parmak sesi
TEL = dict(
    lavta=dict(B=2.5e-5, yer=.145, us=.68, p0=8., p1=24., b0=1.55, bu=.55, Q=1000, b2=.5, iki=.34, kay=.0035, tik=.16, sn=4.),     # bağırsak telli lavta: gerçeğin sesi
    lir=dict(B=3e-5, yer=.105, us=.60, p0=11., p1=30., b0=1.9, bu=.5, Q=820, b2=.55, iki=.30, kay=.005, tik=.24, sn=3.5),           # mızrapla lir: anlatıcının teli
    altin=dict(B=8e-5, yer=.155, us=.44, p0=11., p1=26., b0=.80, bu=.45, Q=2700, b2=.60, iki=.38, kay=.0015, tik=.20, sn=6.),        # altın tel çeng: yalanın sesi
    bas=dict(B=6e-5, yer=.15, us=.66, p0=12., p1=28., b0=1.05, bu=.5, Q=800, b2=.6, iki=.35, kay=.004, tik=.12, sn=4.5))
def _tel(m, tur, v, r):
    p = TEL[tur]; f0 = float(hz(m)); K = int(max(3, min(84, 11000/f0))); k = np.arange(1, K+1.); B = p['B']*(f0/220)**.7; f = k*f0*np.sqrt(1+B*k*k); be = p['yer']*r.uniform(.86, 1.16); kc = (p['p0']+p['p1']*v)*(220/f0)**.55+1.2
    a = np.sin(np.pi*k*be)/k**p['us']*np.exp(-(k/kc)**1.35)*db(r.normal(0, 1., K)); d = p['b0']*(f0/220)**p['bu']+np.pi*f/p['Q']+p['b2']*(f/1000.)**2; n = int(min(p['sn'], 8./(d[0]*.45))*SR); y = np.zeros(n)
    def kip(A, al, w, fi, mm):                          # sönümlü kosinüs: iki kutuplu süzgecin darbe cevabı
        q = np.zeros(mm); q[0] = 1; e = np.exp(-al/SR); w = 2*np.pi*w/SR; y[:mm] += lfilter([A*np.cos(fi), -A*e*np.cos(w-fi)], [1, -2*e*np.cos(w), e*e], q)
    for i in range(K):
        if f[i] > 15000 or abs(a[i]) < 2e-4: continue
        s = d[i]*r.uniform(.38, .5); c = 1+r.choice((-1, 1))*r.uniform(.00012, .0006); kip(a[i]*(1-p['iki']), d[i], f[i], 0., min(n, int(8./d[i]*SR))); kip(a[i]*p['iki'], s, f[i]*c, r.uniform(-.5, .5), min(n, int(7./s*SR)))
    t = np.arange(n)/SR; tg = .05; y = np.interp((t+p['kay']*v*v*tg*(1-np.exp(-t/tg)))*SR, np.arange(n), y); q = int(.03*SR); u = np.arange(q)/SR; tk = bant(r.standard_normal(q), 900, 6500)*np.exp(-u/.0035); tk = tk/np.abs(tk).max()+.8*np.sin(2*np.pi*r.uniform(170, 260)*u)*np.exp(-u/.008)+.5*np.sin(2*np.pi*r.uniform(420, 640)*u)*np.exp(-u/.005); y /= np.abs(y).max(); y *= np.minimum(1, (np.arange(n)+1)/SR/(.0016-.0011*v)); y[:q] += p['tik']*(.5+v)*tk
    y = konv(y, govde(tur))[:n]; y[-int(.05*SR):] *= kos(.05*SR)[::-1]; return y*db(REF-gur(y))
KAT = (.18, .38, .6, .85)                               # dokunuş katmanları (hafiften serte)
_BNK = {}
def tel_ses(m, tur, v, tur_no):
    j = int(np.argmin([abs(q-v) for q in KAT])); a = (int(round(float(m)*2)), tur, j, tur_no % 3)
    if a not in _BNK:
        tohum = int(hashlib.md5(repr(a).encode()).hexdigest()[:8], 16); _BNK[a] = sakla(f'tel_{tur}_{a[0]}_{j}_{a[3]}', lambda: _tel(a[0]/2, tur, KAT[j], np.random.default_rng(tohum)), _tel, govde, TEL[tur], GOVDE[tur], repr(a), REF)
    return _BNK[a]
# ───────────────────────────────────────────── söz: nota dizisinden eğriler ─────────────────────────────────────────────
KH = 250                                                 # denetim hızı (Hz)
def ac(soz):
    """soz: [(nota|None, sn[, dB[, im]])]; im: 'b' bağlı (yeni yay/dil yok), 'k' keskin, 'v' titreşimsiz -> [(m, bas, sn, dB, im)]"""
    t = 0.; o = []
    for q in soz: m = None if q[0] is None else nota(q[0]); o.append((m, t, float(q[1]), float(q[2]) if len(q) > 2 else 0., q[3] if len(q) > 3 else '')); t += q[1]
    return o, t
def testere(f, fs, r):
    """bant sınırlı testere (polyBLEP), örnek başına frekans; (dalga, evre) döner"""
    d = f/fs; p = np.cumsum(d)+r.random(); p -= np.floor(p); y = 2*p-1; m = p < d; q = p[m]/d[m]; y[m] -= 2*q-q*q-1; m = p > 1-d; q = (p[m]-1)/d[m]; y[m] -= q*q+2*q+1; return y, p
def _egri(L, T, r, birak, atak, port, vib, hiz, kabar, dip, kay=18., oynak=1.):
    n = int((T+birak+.03)*KH); t = np.arange(n)/KH; p = np.full(n, np.nan); a = np.zeros(n); vd = np.zeros(n); sc = np.zeros(n); on = None; g = np.ones(n)
    for m, s, d, q, im in L:
        i, j = int(round(s*KH)), max(int(round(s*KH))+1, int(round((s+d)*KH)))
        if m is None: on = None; continue
        u = np.clip((t[i:j]-s)/d, 0, 1); p[i:j] = m; k = kabar*min(1, d/.9); a[i:j] = db(q)*(1-k+k*np.sin(np.pi*u**.75)+(.16*np.exp(-(t[i:j]-s)/.1) if 'b' not in im else 0))
        if d > .3 and 'v' not in im: vd[i:j] = np.clip((t[i:j]-s-.16-.1*r.random())/.38, 0, 1)*r.uniform(.75, 1.2)
        if on is None: sc += -kay*np.exp(-np.clip(t-s, 0, None)/.035)*(t >= s)*r.uniform(.4, 1.2)
        elif 'b' not in im: g *= 1-dip*np.exp(-((t-s)/.024)**2)
        on = m
    ok = ~np.isnan(p); ix = np.where(ok, np.arange(n), 0); np.maximum.accumulate(ix, out=ix); p = p[ix]; p[np.isnan(p)] = p[ok][0]; son = [q for q in L if q[0] is not None][-1]; e = int((son[1]+son[2])*KH)
    k1 = 1-np.exp(-1/(port*KH)); p = lfilter([k1], [1, k1-1], p, zi=[p[0]*(1-k1)])[0]; k2 = 1-np.exp(-2.6/(atak*KH)); a = lfilter([k2], [1, k2-1], a)*g; k3 = 1-np.exp(-1/(.05*KH)); vd = lfilter([k3], [1, k3-1], vd)
    if e < n: a[e:] = a[max(0, e-1)]*np.exp(-4.6*(t[e:]-t[e])/birak); a[-3:] = 0
    v = vib*vd*np.sin(2*np.pi*np.cumsum(hiz*(1+.05*yavas(r, n, 1.1, KH)))/KH+r.uniform(0, 6.3)); c = v+sc+oynak*(3.4*yavas(r, n, 1.3, KH)+2.6*yavas(r, n, 6, KH)+2.*yavas(r, n, 26, KH)+1.4*yavas(r, n, 70, KH)); return t, p+c/100, a, vd
def yay(soz, ses='tenor', r=None, vib=13., hiz=5.4, atak=.09, birak=.35, parlak=.8, port=.010, kabar=.32, dip=.5, hisir=.07, uc=9000, oynak=2.2):
    """viol: testere dalgası, yay baskısıyla açılan tını, yay hışırtısı, dar tınlaşımlı gövde (titreşim gövdede parlar söner) -> 48 kHz tek kanal, tepe gürlüğü REF"""
    r = r or np.random.default_rng(0); L, T = ac(soz); t, p, a, vd = _egri(L, T, r, birak, atak, port, vib, hiz, kabar, dip, 18., oynak); n = int(len(t)/KH*SRY); x = np.arange(n)/SRY; f = hz(np.interp(x, t, p)); A = np.interp(x, t, a*(1+.05*yavas(r, len(t), 7, KH))); y, ev = testere(f, SRY, r)
    ko = lfilter([1-np.exp(-2*np.pi*620/SRY)], [1, -np.exp(-2*np.pi*620/SRY)], y)*1.5; pa = alc(y, uc, SRY, 2); am = np.clip(A/max(1e-6, np.abs(a).max()), 0, 1.3); b = np.clip(parlak*am**.7, 0, 1); y = ko*(1-b)+pa*b
    y = y*A+hisir*bant(r.standard_normal(n), 1100, 6500, SRY)*A*(.55+.45*(ev > .72)); y = konv(y, govde(ses, SRY))[:n]; y = resample_poly(yuk(y, 45, SRY), 2, 1); return y*db(REF-gur(y))
def kaval(soz, r=None, vib=9., hiz=4.9, atak=.055, birak=.14, port=.009, soluk=.6, parlak=.5):
    """ağaç üflemeli (geniş delikli kaval / flüt): az üst ses, soluğun kendisi, dil vuruşunda hışırtı"""
    r = r or np.random.default_rng(0); L, T = ac(soz); t, p, a, vd = _egri(L, T, r, birak, atak, port, vib, hiz, .22, .5, 34.); n = int(len(t)/KH*SR); x = np.arange(n)/SR; f = hz(np.interp(x, t, p)); tr = 1+.10*vd*np.sin(2*np.pi*np.cumsum(hiz*np.ones(len(t)))/KH+1.); A = np.interp(x, t, a*tr*(1+.03*yavas(r, len(t), 6, KH))); ph = 2*np.pi*np.cumsum(f)/SR; am = np.clip(A/max(1e-6, np.abs(a).max()), 0, 1.3)
    H = ((1, 1., 0.), (2, .42*parlak*2, .5), (3, .22*parlak*2, .9), (4, .07, 1.2), (5, .035, 1.5), (6, .014, 1.8)); y = sum(g*am**e*np.sin(k*ph+r.uniform(0, 6.3)) for k, g, e in H)*A
    w = r.standard_normal(n); d1 = alc(w, 70, SR, 1); d1 /= d1.std(); y += soluk*.05*A*d1*(np.sin(ph+.7)+.8*np.sin(2*ph)+.5*np.sin(3*ph+1)); y += soluk*.028*A**.7*bant(r.standard_normal(n), 1500, 7500)*(1+.4*np.interp(x, t, yavas(r, len(t), 11, KH)))
    for m, s, d, q, im in L:
        if m is not None and 'b' not in im: i = int(max(0, s-.012)*SR); k = min(n-i, int(.07*SR)); y[i:i+k] += soluk*.10*db(q)*bant(r.standard_normal(k), hz(m)*1.6, min(9000, hz(m)*5), SR, 1)*np.exp(-np.arange(k)/SR/.016)*np.minimum(1, np.arange(k)/SR/.006)
    y = yuk(y, 180); return y*db(REF-gur(y))
# ───────────────────────────────────────────── insan sesi: üst sesler + konuşma yolu ─────────────────────────────────────────────
# Biçimlenmeler (Hz): a, i ünlüleri, l ünsüzü; bw genişlikler; ust: oynamayan üst kutuplar. Hece notanın im alanında: 'a' = "la", 'y' = "lay" (ünlü i'ye kayar), 'h' = "hey", 'u' = "u"
SESLER = dict(cocuk=dict(a=(1010, 1620, 3300, 4600, 6000), i=(430, 2750, 3700, 4900, 6200), l=(420, 1580, 3150, 4500, 5900), e=(680, 2350, 3400, 4700, 6000), u=(440, 1000, 3100, 4400, 5800), bw=(120, 140, 240, 330, 430), ust=(7500, 8900, 10300, 11800, 13400)),
    kadin=dict(a=(850, 1300, 2850, 3900, 4950), i=(370, 2350, 3050, 4000, 5000), l=(380, 1350, 2800, 3800, 4900), e=(570, 1950, 2850, 3900, 4950), u=(390, 800, 2750, 3800, 4900), bw=(95, 120, 200, 260, 330), ust=(6100, 7300, 8500, 9700, 11000)),
    erkek=dict(a=(710, 1150, 2550, 3450, 4400), i=(320, 1980, 2650, 3500, 4400), l=(350, 1180, 2500, 3400, 4300), e=(490, 1700, 2500, 3450, 4400), u=(340, 720, 2350, 3300, 4300), bw=(85, 105, 170, 220, 280), ust=(5400, 6400, 7500, 8600, 9700)))
SOYLE_ON = .16
def _sarkici(L, T, r, zor, gecik, akort, kesik, vib, kapan, oynak):
    """bir kişinin denetim eğrileri. Vuruş ünlünün açılışıdır, 'l' ondan önce kapanır; ses aşağıdan kayarak yerini bulur, notanın içinde gezinir, nefes sonunda düşer. Döner: t, nota, şiddet, {a, i, l, e, u} ağırlıkları"""
    n = int((T+SOYLE_ON+.4)*KH); t = np.arange(n)/KH-SOYLE_ON; f = np.full(n, np.nan); a = np.zeros(n); W = {k: np.zeros(n) for k in 'ileu'}; sc = np.zeros(n); onc = None
    for j, (m, s, d, q, im) in enumerate(L):
        if m is None: onc = None; continue
        bg = j+1 < len(L) and L[j+1][0] is not None; o = s+gecik+r.normal(0, .013); e = s+d+gecik; c = r.uniform(.055, .08)*(1 if d > .3 else .8); w = (t >= o-c-(.035 if onc is None else 0)) & (t < e+(.03 if bg else .02)); u = np.clip(t-o, 0, None); hey = 'h' in im; uu = 'u' in im
        f[w] = m+(akort+r.normal(0, 15))/100; ac_ = db(q+r.normal(0, 1.1))*(1-np.exp(-(u+.006)/.016))*(np.exp(-u/(1.3+.8*zor))+.20*np.exp(-u/.09)); kp = (kapan if not (hey or uu) else .03 if hey else .6)*db(q)*np.clip((t-(o-c-.03))/.035, 0, 1); a = np.where(w, np.where(t < o, kp, np.maximum(ac_, kp*np.exp(-u/.03))), a)
        l_ = np.where(t < o-c, np.clip((t-(o-c-.045))/.045, 0, 1), np.where(t < o, 1., np.exp(-u/.024))); W['l'] = np.where(t < o-c, np.maximum(W['l'], l_), np.where(w, l_, W['l'])) if not (hey or uu) else W['l']
        if 'y' in im or hey: x0 = o+max(.10, d*.42)*r.uniform(.85, 1.15); x1 = min(e-.03, x0+max(.12, d*.38)); y_ = np.clip((t-x0)/(x1-x0), 0, 1); W['i'] = np.where(w, .92*y_*y_*(3-2*y_), W['i'])
        else: W['i'] = np.where(w, 0, W['i'])
        W['e'] = np.where(w, 1.*hey, W['e']); W['u'] = np.where(w, 1.*uu, W['u'])
        if not bg: g = np.clip((t-(e-.13))/.15, 0, 1); a = np.where(w, a*(1-g)**1.2, a); sc -= r.uniform(40, 190)*g**2*(t >= e-.13)*(t < e+.05)
        sc -= (r.uniform(70, 260) if onc is None else r.uniform(0, 100)*(1 if m >= onc else -.45))*np.exp(-np.clip(t-(o-.03), 0, None)/r.uniform(.03, .06))*w; sc += r.normal(0, 9)*np.clip(u/max(.2, d), 0, 1)*w; onc = m
    ok = ~np.isnan(f); ix = np.where(ok, np.arange(n), 0); np.maximum.accumulate(ix, out=ix); f = f[ix]; f[np.isnan(f)] = f[ok][0]; k1 = 1-np.exp(-1/(.022*KH)); f = lfilter([k1], [1, k1-1], f, zi=[f[0]*(1-k1)])[0]; k2 = 1-np.exp(-1/(.007*KH)); a = lfilter([k2], [1, k2-1], a)
    uz = np.zeros(n)
    for m, s, d, q, im in L:
        if m is not None and d > .7: uz = np.maximum(uz, np.clip((t-s-.3)/.35, 0, 1)*(t < s+d))
    c = sc+vib*uz*np.sin(2*np.pi*r.uniform(4.8, 6.1)*t+r.uniform(0, 6))+oynak*(10*yavas(r, n, 1.6, KH)+10*yavas(r, n, 6, KH)+6*yavas(r, n, 22, KH)+4*yavas(r, n, 60, KH)); f = f+c/100
    if kesik is not None: x = kesik+max(-.03, r.gamma(2., .03)); a = a*np.clip((x+.05-t)/.05, 0, 1); f = f-1.2*np.clip((t-x+.03)/.08, 0, 1)      # susma: herkes aynı anda değil, sesi düşerek
    return t+SOYLE_ON, f, a*(1+.09*yavas(r, n, 9, KH)+.05*yavas(r, n, 40, KH)), W
def soyle(soz, tur='cocuk', n=9, r=None, zor=.4, dagil=.030, kesik=None, vib=8., acik=.75, akort=15., soluk=.03, kapan=1., egim=1.15, oynak=1., ayri=False):
    """'la lay la': n kişi, her birinin boyu, gecikmesi, akordu ayrı -> iki kanal 48 kHz, REF. İlk notanın vuruşu SOYLE_ON (0,16) saniyededir. ayri: kişi kişi liste"""
    r = r or np.random.default_rng(0); L, T = ac(soz); S = SESLER[tur]; o = None; H = []
    for i in range(n):
        q = np.random.default_rng(r.integers(1 << 31)); t, f, a, w = _sarkici(L, T, q, zor, q.normal(0, dagil), q.normal(0, akort), kesik, vib, kapan, oynak); b = q.uniform(.92, 1.10); us = egim-.45*zor+q.normal(0, .06); hf = hz(f); K = int(min(11500/hf.min(), 70)); m = int(len(t)/KH*SR); x = np.arange(m)/SR; ev = 2*np.pi*np.cumsum(np.interp(x, t, hf))/SR; z1 = np.exp(1j*ev); z = np.ones(m, complex); y = np.zeros(m)
        F = []; ks = [q.normal(1, .025) for _ in range(5)]
        for j in range(5): v = S['a'][j]*(1-w['e']-w['u'])+S['e'][j]*w['e']+S['u'][j]*w['u']; v = v+(S['i'][j]-v)*w['i']; v = v+(S['l'][j]-v)*w['l']; F.append(v*b*ks[j])
        B = [v*(1.25-.3*zor)*(1+.5*w['l']) for v in S['bw']]; G = [v*b for v in S['ust']]; la = 1-.55*w['l']
        for k in range(1, K+1):
            z = z*z1; fk = k*hf; g = np.full(len(t), k**-us)
            for Fj, Bj in zip(F, B): g = g*Fj**2/np.sqrt((Fj**2-fk**2)**2+(Bj*fk)**2)
            for Fj in G: g = g*Fj**2/np.sqrt((Fj**2-fk**2)**2+(.07*Fj*fk)**2)
            y += np.interp(x, t, g*a*np.where(fk > 1.2*F[0], la, 1)*(fk < 12000)*(1+.10*yavas(q, len(t), 7, KH))).astype(f32)*(z*np.exp(1j*q.uniform(0, 6.3))).imag
        h = q.standard_normal(m); A = np.interp(x, t, a*la); h = sum(bant(h, Fj*b*.84, min(Fj*b*1.18, 14000), SR, 1)*g_ for Fj, g_ in zip(S['a']+(8000,), (.6, .8, .8, .7, .6, .35))); y = y/(y.std()+1e-9)+soluk*h/(h.std()+1e-9)*A/(A.std()+1e-9)
        y *= db(q.normal(0, 2.4)); pn = q.uniform(-1, 1)*acik; ac_ = (pn+1)*np.pi/4; gc = int(q.uniform(0, .004)*SR); y = np.concatenate([np.zeros(gc), y])[:m]; e = np.stack([y*np.cos(ac_), y*np.sin(ac_)], 1)
        if ayri: H.append(e); continue
        o = e if o is None else o+e
    return H if ayri else o*db(REF-gur(o))
# ───────────────────────────────────────────── mekânlar: olasılıksal yansıma modeli ─────────────────────────────────────────────
# V: hacim (m3), rt: bant sönümleri (250, 1k, 2.5k, 6k Hz; sn), on: ilk yansıma (ms), duvar: seçilen tek yansımalar (ms, dB, yön)
MEKAN = dict(
    acik=dict(V=26000, rt=(1.0, .95, .75, .45), on=17, sn=1.7, duvar=((23, -5, -.7), (31, -7, .6), (47, -8, .1), (68, -10, -.4), (96, -13, .8)), tohum=1),   # surların önü, kumsal
    oda=dict(V=420, rt=(1.25, 1.2, 1.0, .65), on=7, sn=2., duvar=((9, -6, -.6), (13, -6, .7), (19, -9, -.2)), tohum=2),                                       # tahta tavanlı oda
    salon=dict(V=7800, rt=(3.1, 2.9, 2.3, 1.35), on=21, sn=4.6, duvar=((24, -9, -.8), (29, -9, .8), (41, -11, 0)), tohum=3),                                 # masalın geniş, ılık boşluğu
    karin=dict(V=34, rt=(.42, .34, .26, .16), on=2.5, sn=.7, duvar=((3.1, -3, -.5), (4.6, -4, .6), (7.3, -6, 0), (11, -8, .3)), tohum=4))                     # atın karnı
@functools.lru_cache(None)
def mekan(ad):
    """iki kulaklı darbe cevabı: yansıma yoğunluğu 4 pi c^3 t^2 / V ile artar, her yansıma kendi yönünden gelir; gürlük birim"""
    p = MEKAN[ad]; r = np.random.default_rng(1500+p['tohum']); n = int(p['sn']*SR); c = 343.; h = np.zeros((n+SR//100, 2)); T0 = p['on']/1000; tm = np.linspace(T0, p['sn'], 4000); yo = np.minimum(4*np.pi*c**3*tm**2/p['V'], 9000.); ku = np.concatenate([[0], np.cumsum((yo[1:]+yo[:-1])/2*np.diff(tm))]); M = r.poisson(ku[-1]); t = np.interp(np.sort(r.uniform(0, ku[-1], M)), ku, tm); y = np.interp(t, tm, yo)
    g = 1/np.sqrt(y)*r.choice((-1, 1), M)*r.uniform(.5, 1.4, M); th = r.uniform(-np.pi/2, np.pi/2, M); ge = np.sin(th)*.00032
    for k, s_ in ((0, 1), (1, -1)): i = ((t+s_*ge+.0004)*SR).astype(int); np.add.at(h[:, k], np.minimum(i, len(h)-1), g*np.sqrt(np.clip(.5-.42*s_*np.sin(th), 0, 1)))
    tt = np.arange(len(h))/SR; o = np.zeros_like(h); K_ = ((None, 450), (450, 1500), (1500, 4000), (4000, None))
    for (a, b), rt in zip(K_, p['rt']): x = alc(h, b, n=2) if a is None else yuk(h, a, n=2) if b is None else bant(h, a, b, n=1); o += x*np.exp(-6.91*tt/rt)[:, None]
    ref = np.sqrt((o**2).sum()/2)
    for ms, d, yon in p['duvar']: i = int(ms/1000*SR); a = (yon+1)*np.pi/4; q = np.zeros((200, 2)); q[0] = (np.cos(a), np.sin(a)); q = alc(q, 6500, n=1); o[i:i+200] += q*db(d)*ref*1.1
    o = alc(yuk(o, 110), 11000, n=1); H = np.abs(sfft.rfft(o, 1 << 18, axis=0))**2; F = sfft.rfftfreq(1 << 18, 1/SR); m = (F > 250) & (F < 4000); return o/np.sqrt(H[m].mean()*2)*np.minimum(1, (len(o)-np.arange(len(o)))/(.1*SR))[:, None]
def yankila(x, ad, dal=-10.):
    """x (n,) ya da (n,2): kendisi + dal dB yankı"""
    x = np.asarray(x, float); s = x if x.ndim == 2 else np.stack([x, x], 1)*.7071; h = mekan(ad); k = s.mean(1)*1.4142; y = np.zeros((len(s)+len(h), 2)); y[:len(s)] = s
    for c in (0, 1): y[:, c] += konv(k*.6+s[:, c]*.55, h[:, c], len(y))*db(dal)
    return y
# ───────────────────────────────────────────── kalabalık: anlaşılmayan ama insanca konuşan sesler ─────────────────────────────────────────────
UNLU = dict(a=(730, 1250, 2550), e=(540, 1850, 2550), I=(430, 1450, 2450), i=(330, 2150, 2850), o=(500, 950, 2450), O=(480, 1500, 2350), u=(350, 820, 2350), U=(340, 1700, 2300))
def _konus(sn, r, kisi, hal):
    """bir kişinin hece hece uydurma konuşması (24 kHz tek kanal). kisi: 'e' erkek, 'k' kadın, 'c' çocuk. hal: 'soz','alay','fisilti','panik','oyun','cosku'"""
    fs = SRY; hop = 96; nf = 512; nk = int(sn*fs/hop)+1; t = np.arange(nk)*hop/fs; av = np.zeros(nk); an = np.zeros(nk); nb = np.full(nk, 4000.); ng = np.full(nk, 2500.); PT = []; PF = []
    tb = dict(e=r.uniform(105, 150), k=r.uniform(185, 235), c=r.uniform(270, 350))[kisi]*dict(soz=1.12, alay=1.35, fisilti=1, panik=1.9, oyun=1.35, cosku=1.6)[hal]; bo = dict(e=1., k=1.16, c=1.34)[kisi]*r.uniform(.94, 1.06); T = r.uniform(0, .9)
    hz_ = dict(soz=(.11, .22), alay=(.11, .21), fisilti=(.11, .22), panik=(.16, .45), oyun=(.10, .21), cosku=(.18, .5))[hal]
    while T < sn-.1:
        gul = hal in ('alay', 'oyun') and r.random() < (.42 if hal == 'alay' else .22); nh = int(r.integers(4, 9) if gul else r.integers(2, 12) if hal not in ('panik', 'cosku') else r.integers(1, 4)); vu = r.integers(0, nh); eg = r.uniform(-.8, .15); g0 = db(r.normal(0, 3)); tk = tb*np.exp(r.normal(0, .13)); pu = 'aeIiu'[r.integers(0, 5)] if gul else None; PF.append((T-.02, 420*bo, 1500*bo, 2500*bo))
        for h in range(nh):
            d = r.uniform(.12, .17) if gul else r.uniform(*hz_)*(1.45 if h == nh-1 else 1); a, b = np.searchsorted(t, (T, T+d))
            if b >= nk: break
            v = pu or ('aeIiuoaea'[r.integers(0, 9)] if r.random() < .9 else 'OU'[r.integers(0, 2)]); hd = np.array(UNLU[v])*bo*r.normal(1, .04, 3); u = (t[a:b]-T)/d; ko = r.random(); cs = r.uniform(.035, .06)/d; hg = g0*(1.45 if h == vu else 1)*db(r.normal(0, 2))
            if gul: en = np.exp(-((u-.30)/.20)**2); an[a:b] += .5*np.exp(-((u-.62)/.2)**2)*g0*(1-.08*h); nb[a:b] = 1700*bo; ng[a:b] = 1800; yk = 1.25-.55*h/nh; PF += [(T+.02, *hd), (T+d*.9, *hd)]
            else:
                yk = 1+eg*h/nh*.45+(r.uniform(.15, .5) if h == vu else 0)+r.normal(0, .10); son = np.clip((1-u)/.22, 0 if h == nh-1 else .30, 1)
                if ko < .50: kc = r.uniform(.22, .5); en = np.where(u < cs, kc, kc+(1-kc)*np.clip((u-cs)/.16, 0, 1))*son; PF += [(T+.004, 300*bo, r.uniform(950, 1900)*bo, 2400*bo), (T+cs*d, 330*bo, r.uniform(950, 1900)*bo, 2450*bo)]                     # n m l r y v: ses sürer
                elif ko < .80: en = np.clip((u-cs)/.10, 0, 1)*son; k = a+int(cs*.8*(b-a)); an[k:k+4] += r.uniform(.35, .9)*g0; nb[k:k+4] = r.uniform(1200, 4200); ng[k:k+4] = 1600; PF.append((T+cs*d, 320*bo, r.choice([1000., 1750., 2100.])*bo, 2500*bo))     # patlamalı
                else: m = u < cs*1.7; en = np.clip((u-cs*1.4)/.12, 0, 1)*son; an[a:b][m] += r.uniform(.25, .6)*g0; nb[a:b][m] = r.choice([2600., 3800., 5400.])*r.uniform(.9, 1.1); ng[a:b][m] = r.uniform(900, 2000); PF.append((T+cs*1.7*d, 360*bo, 1700*bo, 2550*bo))   # sızıcı
                PF += [(T+d*.45, *hd), (T+d*.80, *(hd*r.normal(1, .05, 3)))]
            if hal in ('panik', 'cosku'): yk *= 1+.25*r.random()
            PT += [(T+d*.25, tk*yk), (T+d*.85, tk*yk*r.uniform(.86, 1.10)*(.84 if h == nh-1 else 1))]; av[a:b] = np.maximum(av[a:b], en*hg); T += d
        T += r.exponential(.35)+(.12 if hal != 'soz' else .22)+(r.exponential(1.1) if r.random() < .30 else 0)
    ip = lambda P: np.stack([np.interp(t, [q[0] for q in P], [q[j] for q in P]) for j in range(1, len(P[0]))], 1)
    n = nk*hop; x = np.arange(n)/fs; f0s = ip(PT or [(0, tb)])[:, 0]; f0s = lfilter([.22], [1, -.78], f0s, zi=[f0s[0]*.78])[0]*(1+.014*yavas(r, nk, 9, fs/hop)+.010*yavas(r, nk, 45, fs/hop)); av = lfilter([.45], [1, -.55], av)*(1+.12*yavas(r, nk, 14, fs/hop)); F = lfilter([.4], [1, -.6], ip(PF), axis=0, zi=ip(PF)[:1]*.6)[0]
    src, ev = testere(np.interp(x, t, f0s), fs, r); al = np.exp(-2*np.pi*2100/fs); src = lfilter([1-al], [1, -al], src)*(1+.12*yavas(r, n, 40, fs)); src += .10*r.standard_normal(n)*(.4+.6*(ev > .5))
    if hal == 'fisilti': src = r.standard_normal(n)*.35
    w = np.sqrt(.5-.5*np.cos(2*np.pi*np.arange(nf)/nf)); fr = np.fft.rfftfreq(nf, 1/fs)[None]; ii = np.arange(nf)[None]+hop*np.arange(nk)[:, None]; X = np.fft.rfft(np.pad(src, (nf//2, nf))[ii]*w, axis=1); G = np.ones((nk, nf//2+1))
    for j, bw in enumerate((95, 130, 210)): Fj = F[:, j:j+1]; G *= Fj**2/np.sqrt((Fj**2-fr**2)**2+(bw*bo*1.4*fr)**2)
    for Fj in (3500*bo, 4500*bo, 5600*bo, 7000*bo): G *= Fj**2/np.sqrt((Fj**2-fr**2)**2+(.12*Fj*fr)**2)
    Y = X*G*av[:, None]; nz = np.fft.rfft(np.pad(r.standard_normal(n), (nf//2, nf))[ii]*w, axis=1); Y += nz*np.exp(-((fr-nb[:, None])/ng[:, None])**2)*an[:, None]*(.55 if hal != 'fisilti' else .5)*np.abs(X).mean()/np.abs(nz).mean()*2.2; y = np.fft.irfft(Y, nf, axis=1)*w; o = np.zeros(n+2*nf)
    for k in range(nk): o[k*hop:k*hop+nf] += y[k]
    o = o[nf//2:nf//2+n]; return o/(np.sqrt((o[np.abs(o) > np.abs(o).max()*.05]**2).mean())+1e-9)
def kalabalik(sn, hal='soz', n=26, kim='eeekkkc', tohum=1, uzak=.6, yakin=3, mek='acik', yanki=-9.):
    """n kişilik kalabalık -> iki kanal 48 kHz, uçları birbirine bağlanır (döngü), REF. uzak: 0 burnumuzun dibi, 1 meydanın öbür ucu"""
    r = np.random.default_rng(tohum); S = sn+1.5; o = np.zeros((int(S*SRY), 2))
    for i in range(n):
        q = np.random.default_rng(r.integers(1 << 31)); y = _konus(S, q, kim[i % len(kim)], hal)[:len(o)]; u = q.uniform(0, .35) if i < yakin else uzak*q.uniform(.6, 1.4); g = db(-3-13*u+q.normal(0, 1.5)); y = alc(y, 7500-5200*min(1, u), SRY, 1)*g; p = q.uniform(-.9, .9); a = (p+1)*np.pi/4; k = int(q.uniform(0, .02)*SRY); y = np.roll(y, k); o[:len(y), 0] += y*np.cos(a); o[:len(y), 1] += y*np.sin(a)
    o = resample_poly(o, 2, 1, axis=0); o = yankila(o, mek, yanki)[:int(S*SR)]; m, k = int(sn*SR), int(1.5*SR)-1; w = np.sqrt(np.linspace(0, 1, k))[:, None]; o[:k] = o[:k]*w+o[m:m+k]*w[::-1]; o = o[:m]; return o*db(REF-gur(o))
def dongu(x, n, r=None, bas=None):
    """döngüyü n örneğe uzatır, rastgele yerden başlar"""
    b = (r.integers(0, len(x)) if r is not None else 0) if bas is None else bas; return x[(np.arange(n)+b) % len(x)]
# ───────────────────────────────────────────── vurmalılar, çan ─────────────────────────────────────────────
def _kip(n, L, r=None, fs=SR):
    """sönümlü kipler: L = [(Hz, tau, genlik)]"""
    t = np.arange(n)/fs; return sum(a*np.sin(2*np.pi*f*t+(r.uniform(-.3, .3) if r is not None else 0))*np.exp(-t/tau) for f, tau, a in L)
def bendir(tur='dum', v=.7, r=None, f0=None):
    """çerçeve davul: deri kipleri, vuruşta gerilen perde, parmağın sesi"""
    r = r or np.random.default_rng(0); n = int(1.1*SR); t = np.arange(n)/SR; f0 = (f0 or (92 if tur == 'dum' else 205))*r.uniform(.985, 1.015); O = (1, 1.594, 2.136, 2.296, 2.653, 2.918, 3.156, 3.501, 4.06, 4.6)
    if tur == 'dum': A, tau, tk, sf = (1, .55, .42, .34, .26, .2, .16, .13, .1, .08), (.34, .2, .16, .13, .11, .095, .08, .07, .05, .04), (300, 2600, .010, .42), .10
    else: A, tau, tk, sf = (.18, .5, .62, .55, .5, .45, .4, .34, .3, .25), (.09, .075, .06, .055, .05, .045, .04, .035, .03, .025), (1500, 8000, .0045, .7), .04
    ph = 2*np.pi*np.cumsum(f0*(1+sf*v*np.exp(-t/.028)))/SR; y = sum(a*r.uniform(.8, 1.2)*np.sin(o*ph+r.uniform(-.4, .4))*np.exp(-t/(u*(1.1-.2*v))) for o, a, u in zip(O, A, tau)); k = bant(r.standard_normal(n), tk[0], tk[1])*np.exp(-t/tk[2]); y = y/np.abs(y).max()+tk[3]*(.5+.7*v)*k/np.abs(k).max(); y *= np.minimum(1, (t+1/SR)/.0008); return uclar(y, 0, .1)*db(REF-gur(y))
def davul(v=.8, r=None, f0=58, son=.55):
    """iri tokmaklı davul: telefonda duyulsun diye tokmağın tahtası ve derinin üst sesleri belirgin"""
    r = r or np.random.default_rng(0); n = int(2.2*SR); t = np.arange(n)/SR; ph = 2*np.pi*np.cumsum(f0*(1+.35*np.exp(-t/.022)+.04*np.exp(-t/.2)))/SR; y = sum(a*np.sin(o*ph+r.uniform(-.2, .2))*np.exp(-t/(son*u)) for o, a, u in ((1, 1, 1), (1.62, .5, .55), (2.2, .36, .42), (2.92, .24, .3), (3.9, .16, .22), (5.3, .1, .15), (7.6, .07, .1))); k = bant(r.standard_normal(n), 180, 1500)*np.exp(-t/.016); y = np.tanh(1.5*(y/np.abs(y).max()+.45*v*k/np.abs(k).max())); return uclar(y*np.minimum(1, (t+1/SR)/.0012), 0, .3)*db(REF-gur(y))
def alkis(r, n=7):
    """el çırpan çocuklar: bir vuruş"""
    y = np.zeros((int(.35*SR), 2))
    for _ in range(n):
        d = max(0, r.normal(.018, .014)); i = int(d*SR); m = int(.06*SR); u = np.arange(m)/SR; f = r.uniform(900, 1900); q = bant(r.standard_normal(m), f*.7, min(9000, f*3.4), n=1)*(np.exp(-u/r.uniform(.004, .009))+.25*np.exp(-u/.025)); a = (r.uniform(-.8, .8)+1)*np.pi/4; q = q/np.abs(q).max()*r.uniform(.5, 1); y[i:i+m, 0] += q*np.cos(a); y[i:i+m, 1] += q*np.sin(a)
    return y*db(REF-gur(y))
def cam(m, v=.5, r=None, son=1.5):
    """altın tozu: yumuşak vurulmuş küçük maden çubuk"""
    r = r or np.random.default_rng(0); f = float(hz(m)); n = int(son*3.2*SR); t = np.arange(n)/SR; y = sum(a*np.exp(-t/(son*u))*np.sin(2*np.pi*f*o*(1+r.normal(0, .0006))*t+r.uniform(0, 6.3)) for o, a, u in ((1, 1, 1), (1.0021, .45, .9), (2.0, .16*v*2, .5), (2.76, .20*v*2, .34), (5.40, .09*v*2, .14)) if f*o < 12000); return uclar(y*np.minimum(1, (t+1/SR)/.0025), 0, .3)*db(REF-gur(y))
# ───────────────────────────────────────────── nesneler: tahta, ip, tekerlek, taş ─────────────────────────────────────────────
def gicirti(sn, hizlar=((0, 9), (.3, 26), (.65, 14), (1, 8)), r=None, renk=1., duzensiz=.28, ince=1., tok=1.):
    """tutunup bırakan tahta ya da ip: saniyede 8-40 tekil çıtlama, her biri tahtanın bütün kiplerini 20-60 ms çınlatır (kapı kaydından ölçüldü). hizlar: (oran, çıtlama/sn)"""
    r = r or np.random.default_rng(0); n = int(sn*SR); x = np.zeros(n); t = r.uniform(.01, .05); H = np.array(hizlar, float); gz = yavas(r, n//480+2, 3, 100)
    while t < sn-.05:
        u = t/sn; i = int(t*SR); h = np.interp(u, H[:, 0], H[:, 1])*(1+.25*gz[i//480]); k = int(r.uniform(6, 22)); g = r.uniform(.45, 1.15)*(12/max(8., h))**.35; x[i:i+k] += g*np.hanning(k+2)[1:-1]*r.choice((1, -1))
        if r.random() < .35: j = i+int(r.uniform(.004, .016)*SR); x[j:j+8] += .4*g*np.hanning(8)[:len(x[j:j+8])]
        t += 1/h*max(.25, r.normal(1, duzensiz))
    m = int(.32*SR); q = np.arange(m)/SR; f = np.geomspace(190, 3700, 30)*r.uniform(.93, 1.07, 30)*renk; ir = np.zeros(m); ir[0] = .4
    for k, F in enumerate(f): ir += db(r.normal(0, 3.5))*(F/900)**(-.25 if F > 900 else .15)*(ince if F > 1500 else tok)*np.sin(2*np.pi*F*q+r.uniform(-.8, .8))*np.exp(-q/(r.uniform(.016, .042)*(900/F)**.3))
    y = konv(x, ir)[:n]; y += .10*konv(np.abs(x)*r.standard_normal(n)*3, ir)[:n]; return uclar(yuk(y, 90), .01, .08)*db(REF-gur(y))
def hizla(x, k): return np.interp(np.arange(0, len(x)-1, k), np.arange(len(x)), x)
def kapi_gicir(sn, r, perde=(.75, 1.4), ara=(.15, .6), us=.9):
    """kanalın kapı kaydından kesitler: her seferinde başka yer, başka boy"""
    z = kayit('door', us, 80.); n = int(sn*SR); y = np.zeros(n); T = 0.
    while T < sn-.12:
        k = r.uniform(*perde); s0 = r.uniform(.2, 1.7); L_ = min(r.uniform(.35, 1.1), sn-T); q = hizla(z[int(s0*SR):int((s0+L_*k)*SR)], k); q = uclar(q, .012, .1)*r.uniform(.55, 1); i = int(T*SR); m = min(len(q), n-i); y[i:i+m] += q[:m]; T += L_*r.uniform(.5, .9)+r.uniform(*ara)*.5
    return y*db(REF-gur(y))
def tahta(v=.8, r=None, boy=1., us=.75):
    """iri tahtaya tok vuruş: kapı kaydının tek vuruşu, boyu kadar yavaşlatılmış; altına gövdenin derin itmesi"""
    r = r or np.random.default_rng(0); z = kayit('door', us, 60.); s0 = r.choice((.222, .447, .868, 1.092, 1.206, 1.330)); k = r.uniform(.9, 1.1)*.8/boy; q = hizla(z[int((s0-.004)*SR):int((s0+.085*k+.06)*SR)], k); n = int(.7*SR); y = np.zeros(n); m = min(n, len(q)); y[:m] = q[:m]; y = uclar(y[:m], .001, .06); y = np.pad(y, (0, n-m))/np.abs(y).max(); t = np.arange(n)/SR
    f0 = 78/boy**.6*r.uniform(.94, 1.06); g = np.sin(2*np.pi*f0*(t+.012*(1-np.exp(-t/.02))))*np.exp(-t/(.07*boy**.4))+.4*alc(r.standard_normal(n), 260)*np.exp(-t/.03)*2.; y = y+v*.8*g*np.minimum(1, t/.002); return uclar(np.tanh(1.2*y), 0, .15)*db(REF-gur(y))
ESKI = f'{KOK}/../../sisifos/audio/sfx'                   # kanalın kendi eski kayıtları (Sisifos)
def egim(x, us, a=110., b=2600., fs=SR):
    """telefon için enerjiyi yukarı eğer: a..b arasında f^us"""
    X = sfft.rfft(x, axis=0, workers=IS); f = sfft.rfftfreq(len(x), 1/fs); w = (np.clip(f, a, b)/a)**us; return sfft.irfft(X*(w if X.ndim == 1 else w[:, None]), len(x), axis=0, workers=IS)
@functools.lru_cache(None)
def kayit(ad, us=0., alt=0.):
    """hazır efekt ya da eski kayıt, tek kanal, tepe 1"""
    import glob
    p = [q for q in (f'{EFK}/{ad}.wav', f'{EFK}/{ad}.mp3', f'{ESKI}/{ad}.mp3', f'{KOK}/../../cumhuriyet/audio/sfx/{ad}.wav') if os.path.exists(q)]; x = oku(p[0]); x = egim(x, us) if us else x; x = yuk(x, alt) if alt else x; return x/np.abs(x).max()
def araba(sn, r=None, hiz=1., dur=None, takir=-10., gic=-3.):
    """tahta tekerlekli ağır araba: yuvarlanan ağırlık (kanalın kaya kaydı) + kapı kaydından dingil gıcırtısı + seyrek takırtı. dur: durma anı (sn; aniden)"""
    r = r or np.random.default_rng(0); n = int(sn*SR); t = np.arange(n)/SR; z = kayit('rock_roll', .45, 60.); z = z[int(.1*SR):int(5.2*SR)]; k = int(.25*SR); w = kos(k); u = z.copy(); u[:k] = z[:k]*w+z[-k:]*w[::-1]; u = u[:-k]; d = hizla(dongu(u, int(n*hiz)+9, r), hiz)[:n]; d = np.pad(d, (0, n-len(d))); d *= db(REF-gur(d)); d += kapi_gicir(sn, r, (.7, 1.5), (.0, .5))*db(gic); T = r.uniform(.1, .5)
    while T < sn-.1: q = tahta(.6, np.random.default_rng(r.integers(1 << 30)), r.uniform(.5, .95))*db(takir+r.uniform(-6, 2)); i = int(T*SR); m = min(len(q), n-i); d[i:i+m] += q[:m]; T += r.uniform(.3, .9)/hiz
    if dur is not None: d *= np.clip((dur-t)/.03+1, 0, 1)
    return uclar(yuk(d, 45), .004, .03)*db(REF-gur(d))
def tokmak(v=.8, r=None):
    """kazmayla tuğlaya vuruş: maden ucu, çatlayan taş, dökülen kırıntı"""
    r = r or np.random.default_rng(0); n = int(1.1*SR); t = np.arange(n)/SR; y = _kip(n, [(f*r.uniform(.93, 1.07), tau, a) for f, tau, a in ((96, .07, 1.), (163, .05, .8), (340, .022, .7), (810, .011, .6), (1530, .009, .5), (2620, .012, .30), (3950, .010, .22))], r); y = y/np.abs(y).max()+.8*bant(r.standard_normal(n), 500, 5200, n=1)*np.exp(-t/.011)*.5+.3*bant(r.standard_normal(n), 1500, 7000, n=1)*np.exp(-t/.035)*.5
    for _ in range(int(r.integers(9, 18))): i = int((.05+r.exponential(.16))*SR); m = int(.02*SR); u = np.arange(m)/SR; (i+m < n) and y.__setitem__(slice(i, i+m), y[i:i+m]+r.uniform(.03, .16)*bant(r.standard_normal(m), 900, 6000, n=1)*np.exp(-u/.0035))
    y = np.tanh(1.3*y); return uclar(y*np.minimum(1, (t+1/SR)/.0006), 0, .2)*db(REF-gur(y))
def cirpinti(sn, r, siklik=7., a=700, b=5200, sure=.014):
    """seyrek küçük darbeler (kırıntı, çıtırtı, kum)"""
    n = int(sn*SR); y = np.zeros(n); m = int(sure*4*SR); u = np.arange(m)/SR
    for T in r.uniform(0, max(.01, sn-sure*4), r.poisson(siklik*sn)): i = int(T*SR); q = bant(r.standard_normal(m), a, b, n=1)*np.exp(-u/sure); k = min(m, n-i); y[i:i+k] += (q/np.abs(q).max())[:k]*r.exponential(.5)
    return y
def cirpir(sn, r, n=5):
    """cırcır böcekleri: her biri kendi perdesinde, kendi arasıyla -> iki kanal"""
    N_ = int(sn*SR); o = np.zeros((N_, 2))
    for _ in range(n):
        f = r.uniform(4100, 5000); per = r.uniform(.42, .75); p = r.uniform(-.95, .95); g = db(r.uniform(-14, 0)); T = r.uniform(0, per); k = int(r.integers(3, 5)); m = int(.016*SR); u = np.arange(m)/SR; w = np.hanning(m); a = (p+1)*np.pi/4
        while T < sn-.2:
            if r.random() < .93:
                for j in range(k): i = int((T+j*.029)*SR); q = np.sin(2*np.pi*f*(1-.010*u/u[-1])*u)*w*g*(.7+.3*j/k); o[i:i+m, 0] += q*np.cos(a); o[i:i+m, 1] += q*np.sin(a)
            T += per*r.uniform(.96, 1.05)+(r.exponential(1.2) if r.random() < .06 else 0)
    return o*db(REF-gur(o))
def inilti(sn=3.6, r=None):
    """içi boş dev tahtanın inlemesi: çok yavaşlatılmış çatırtı + tutunup bırakan alçak ses, kendi karnında yankılanır"""
    r = r or np.random.default_rng(3); n = int(sn*SR); t = np.arange(n)/SR; z = kayit('door', 1.05, 60.); a = hizla(z[int(.2*SR):int(2.0*SR)], .52); a = np.pad(uclar(a[:n], .02, .5), (0, max(0, n-len(a)))); f = np.interp(t, [0, .35, 1.1, 2.2, sn], [52, 78, 63, 50, 41])*(1+.03*yavas(r, n, 5, SR)+.02*yavas(r, n, 17, SR)); d, p = testere(f, SR, r); d = d*(1+.5*yavas(r, n, 11, SR)); g = np.zeros((n,))
    for F, B, A_ in ((210, 60, 1.), (390, 70, .9), (610, 90, .8), (930, 130, .5), (1450, 200, .28)): g += A_*bant(d, F-B/2, F+B/2, n=1)
    g = g/g.std()*np.interp(t, [0, .18, .7, 1.8, sn], [0, .8, 1, .45, 0]); y = a/a.std()*.85*np.interp(t, [0, .05, 2.4, sn], [0, 1, .8, 0])+g*.75; return uclar(yuk(y, 55), .01, .4)*db(REF-gur(y))
