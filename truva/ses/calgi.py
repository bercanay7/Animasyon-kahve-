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
f32 = np.float32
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
    n = n or len(x)+len(h)-1; L = sfft.next_fast_len(len(x)+len(h)-1, real=True); return sfft.irfft(sfft.rfft(x, L, axis=0, workers=2)*sfft.rfft(h, L, axis=0, workers=2), L, axis=0, workers=2)[:n]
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
    tiz=dict(tohum=5, n=52, f0=235, f1=7500, Q=(11, 30), egri=((200, -14), (270, -2), (420, 2), (560, 3), (900, 0), (1300, 1), (2300, 2), (3400, -3), (7500, -15)), sap=3.6, dogru=.22),
    tenor=dict(tohum=6, n=52, f0=140, f1=6500, Q=(11, 30), egri=((120, -12), (165, -1), (290, 3), (480, 2), (800, 0), (1250, 1), (2100, 1), (3200, -4), (6500, -16)), sap=3.4, dogru=.22),
    pes=dict(tohum=7, n=52, f0=74, f1=5200, Q=(10, 28), egri=((65, -10), (92, 0), (170, 3), (300, 2), (560, 1), (950, 1), (1700, 0), (2700, -5), (5200, -17)), sap=3.2, dogru=.22),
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
    lavta=dict(B=2.5e-5, yer=.145, us=.72, p0=8., p1=22., b0=1.55, bu=.55, Q=1000, b2=.45, iki=.34, kay=.0035, tik=.05, sn=4.5),     # bağırsak telli lavta: gerçeğin sesi
    lir=dict(B=3e-5, yer=.105, us=.62, p0=11., p1=30., b0=1.9, bu=.5, Q=820, b2=.5, iki=.30, kay=.005, tik=.085, sn=4.),             # mızrapla lir: anlatıcının teli
    altin=dict(B=8e-5, yer=.23, us=.50, p0=12., p1=26., b0=.62, bu=.45, Q=4200, b2=.16, iki=.45, kay=.0015, tik=.03, sn=7.),          # altın tel çeng: yalanın sesi
    bas=dict(B=6e-5, yer=.15, us=.68, p0=12., p1=26., b0=1.05, bu=.5, Q=800, b2=.6, iki=.35, kay=.004, tik=.05, sn=5.))
def _tel(m, tur, v, r):
    p = TEL[tur]; f0 = float(hz(m)); K = int(max(3, min(46, 10500/f0))); k = np.arange(1, K+1.); B = p['B']*(f0/220)**.7; f = k*f0*np.sqrt(1+B*k*k); be = p['yer']*r.uniform(.86, 1.16); kc = (p['p0']+p['p1']*v)*(220/f0)**.55+1.2
    a = np.sin(np.pi*k*be)/k**p['us']*np.exp(-(k/kc)**1.35)*db(r.normal(0, 1., K)); d = p['b0']*(f0/220)**p['bu']+np.pi*f/p['Q']+p['b2']*(f/1000.)**2; n = int(min(p['sn'], 8./(d[0]*.45))*SR); t = np.arange(n)/SR; tg = .05; t2 = 2*np.pi*(t+p['kay']*v*v*tg*(1-np.exp(-t/tg))); y = np.zeros(n)
    for i in range(K):
        if f[i] > 15000: break
        s = d[i]*r.uniform(.38, .5); c = 1+r.choice((-1, 1))*r.uniform(.00012, .0006); m1, m2 = min(n, int(8.5/d[i]*SR)), min(n, int(7.5/s*SR))
        y[:m1] += a[i]*(1-p['iki'])*np.exp(-d[i]*t[:m1])*np.cos(f[i]*t2[:m1]); y[:m2] += a[i]*p['iki']*np.exp(-s*t[:m2])*np.cos(f[i]*c*t2[:m2]+r.uniform(-.5, .5))
    q = int(.012*SR); tk = bant(r.standard_normal(q), 700, 5200)*np.exp(-np.arange(q)/SR/.0022); y /= np.abs(y).max(); y *= np.minimum(1, (np.arange(n)+1)/SR/(.0022-.0016*v)); y[:q] += p['tik']*(.5+v)*tk/np.abs(tk).max()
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
def _egri(L, T, r, birak, atak, port, vib, hiz, kabar, dip, kay=18.):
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
    v = vib*vd*np.sin(2*np.pi*np.cumsum(hiz*(1+.05*yavas(r, n, 1.1, KH)))/KH+r.uniform(0, 6.3)); c = v+sc+2.6*yavas(r, n, 1.3, KH)+1.7*yavas(r, n, 9, KH)+1.2*yavas(r, n, 30, KH); return t, p+c/100, a, vd
def yay(soz, ses='tenor', r=None, vib=10., hiz=5.4, atak=.11, birak=.35, parlak=.55, port=.028, kabar=.32, dip=.45, hisir=.02, uc=5200):
    """viol: testere dalgası, yay baskısıyla açılan tını, yay hışırtısı, dar tınlaşımlı gövde (titreşim gövdede parlar söner) -> 48 kHz tek kanal, tepe gürlüğü REF"""
    r = r or np.random.default_rng(0); L, T = ac(soz); t, p, a, vd = _egri(L, T, r, birak, atak, port, vib, hiz, kabar, dip); n = int(len(t)/KH*SRY); x = np.arange(n)/SRY; f = hz(np.interp(x, t, p)); A = np.interp(x, t, a*(1+.05*yavas(r, len(t), 7, KH))); y, ev = testere(f, SRY, r)
    ko = lfilter([1-np.exp(-2*np.pi*620/SRY)], [1, -np.exp(-2*np.pi*620/SRY)], y)*1.5; pa = alc(y, uc, SRY, 2); am = np.clip(A/max(1e-6, np.abs(a).max()), 0, 1.3); b = np.clip(parlak*am**.7, 0, 1); y = ko*(1-b)+pa*b
    y = y*A+hisir*bant(r.standard_normal(n), 1100, 6500, SRY)*A*(.55+.45*(ev > .72)); y = konv(y, govde(ses, SRY))[:n]; y = resample_poly(yuk(y, 45, SRY), 2, 1); return y*db(REF-gur(y))
def kaval(soz, r=None, vib=9., hiz=4.9, atak=.085, birak=.16, port=.03, soluk=.5, parlak=.5):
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
