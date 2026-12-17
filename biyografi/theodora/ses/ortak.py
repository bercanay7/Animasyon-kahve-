"""Theodora ses hattının ortak parçaları: zaman (timeline.js, zaman/film.json), yerleştirme, filtre, yankı.
Yalnız numpy (scipy yok); her şey kodla sentez, örnek ses yok, kredili üretim yok."""
import json, re, wave, os
from pathlib import Path
import numpy as np

SR = 48000
HERE = Path(__file__).resolve().parent; FILM = HERE.parent
CIKTI = Path(os.environ.get('SES_CIKTI', '/tmp/claude-0/s/844321680690/scratchpad/ses'))
CIKTI.mkdir(parents=True, exist_ok=True)
FILM_SURE = float(os.environ.get('SES_SURE', 644.0))   # kilitli film: seslendirme 637,15 + 6,85 sn bitiş. Yeniden kurgu (16 Aralık): SES_SURE, SES_TL, SES_FILMJSON
N = int(round(FILM_SURE * SR))

TL = Path(os.environ.get('SES_TL', FILM / 'timeline.js')).read_text(encoding='utf-8')
CUES = json.loads(re.search(r'window\.CUES = (\{.*?\});', TL, re.S).group(1))
WORDS = json.loads(re.search(r'window\.WORDS = (\[.*?\]);', TL, re.S).group(1))
PLAN = {p['id']: p for p in json.load(open(os.environ.get('SES_FILMJSON', FILM / 'zaman' / 'film.json')))['planlar']}


def P(pid):
    """plan başlangıcı (film.json). Birleşmiş planlar (ör. P061 → P060'ın 2. geçişi) için 'P060:1'."""
    if ':' in pid:
        a, k = pid.split(':'); p = PLAN[a]; return p['bas'] + p['gecisler'][int(k) - 1]
    return PLAN[pid]['bas']
def Pson(pid): p = PLAN[pid]; return p['bas'] + p['sure']
def S(c): return CUES[c]['s']
def E(c): return CUES[c]['e']
def W(c, w, n=0, son=False):
    k = 0
    for x in WORDS:
        if x['id'] == c and x['w'].startswith(w):
            if k == n: return x['e'] if son else x['s']
            k += 1
    raise KeyError((c, w, n))


class Iz:
    """stereo iz"""
    def __init__(self): self.L = np.zeros(N, np.float32); self.R = np.zeros(N, np.float32)
    def put(self, sig, t, pan=0.0, g=1.0):
        a = int(round(t * SR))
        if a < 0: sig = sig[-a:]; a = 0
        b = min(N, a + len(sig))
        if b <= a: return
        s = (np.asarray(sig[:b - a]) * g).astype(np.float32)
        self.L[a:b] += s * np.float32(np.sqrt(.5 * (1 - pan))); self.R[a:b] += s * np.float32(np.sqrt(.5 * (1 + pan)))
    def put2(self, l, r, t, g=1.0):
        a = int(round(t * SR)); b = min(N, a + len(l))
        if b <= a: return
        self.L[a:b] += (l[:b - a] * g).astype(np.float32); self.R[a:b] += (r[:b - a] * g).astype(np.float32)


def T(d): return np.arange(int(d * SR)) / SR
def bant(x, lo=0, hi=SR / 2, egim=0.0):
    """FFT bant geçiren; egim: dB/oktav (1 kHz çevresinde) eğim"""
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    m = ((f >= lo) & (f <= hi)).astype(float)
    # yumuşak kenar
    if lo > 0: m = np.where(f < lo, np.exp(-((lo - f) / (lo * .25)) ** 2), m)
    if hi < SR / 2: m = np.where(f > hi, np.exp(-((f - hi) / (hi * .25)) ** 2), m)
    if egim: m = m * (np.maximum(f, 20) / 1000) ** (egim / 6.02)
    return np.fft.irfft(X * m, len(x))
def rezon(x, fc, q):
    """tek rezonans (FFT ile, çan biçimli)"""
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / (1 + 1j * q * (f / fc - fc / np.maximum(f, 1))), len(x))
def gurultu(d, rng): return rng.standard_normal(int(d * SR))
def zarf(n, a, r, sure=None):
    """atak a sn, bırakma r sn (sona doğru)"""
    t = np.arange(n) / SR; d = n / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.minimum(1, np.maximum(0, (d - t)) / max(r, 1e-4))


def yanki(x, sure=2.4, tau=.55, kuru=.85, islak=.3, seed=7, on=.025):
    """gürültü dürtüsüyle FFT evrişimi (blok blok)"""
    rng = np.random.default_rng(seed); n = int(sure * SR); t = np.arange(n) / SR
    ir = rng.standard_normal(n) * np.exp(-t / tau); ir[:int(on * SR)] = 0
    ir = bant(ir, 120, 7000, -1.5); ir /= np.sqrt((ir ** 2).sum())
    B = 1 << 20; F = 1 << int(np.ceil(np.log2(B + n))); H = np.fft.rfft(ir, F); y = np.zeros(len(x) + n, np.float32)
    for s in range(0, len(x), B):
        seg = x[s:s + B]; c = np.fft.irfft(np.fft.rfft(seg, F) * H, F)[:len(seg) + n]; y[s:s + len(c)] += c.astype(np.float32)
    return (x * kuru + y[:len(x)] * islak).astype(np.float32)


def oku(p):
    with wave.open(str(p)) as w:
        sr = w.getframerate(); ch = w.getnchannels(); sw = w.getsampwidth(); d = w.readframes(w.getnframes())
    if sw == 3:
        b = np.frombuffer(d, np.uint8).reshape(-1, 3).astype(np.int32)
        v = b[:, 0] | (b[:, 1] << 8) | (b[:, 2] << 16); v = np.where(v >= 1 << 23, v - (1 << 24), v)
        x = v.astype(np.float32) / (1 << 23)
    else:
        x = np.frombuffer(d, dtype={2: np.int16, 4: np.int32}[sw]).astype(np.float32) / (32768. if sw == 2 else 2 ** 31)
    x = x.reshape(-1, ch)
    assert sr == SR, sr
    return x
def yaz(p, L, R=None, bit=16):
    R = L if R is None else R
    x = np.stack([L, R], 1)
    with wave.open(str(p), 'wb') as w:
        w.setnchannels(2); w.setframerate(SR)
        if bit == 24:
            w.setsampwidth(3); v = (np.clip(x, -1, 1 - 1e-7) * (2 ** 23)).astype(np.int32).reshape(-1)
            b = np.zeros((len(v), 3), np.uint8); b[:, 0] = v & 255; b[:, 1] = (v >> 8) & 255; b[:, 2] = (v >> 16) & 255
            w.writeframes(b.tobytes())
        else:
            w.setsampwidth(2); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def saniye_db(x):
    """saniye saniye RMS dBFS (mono)"""
    s = len(x) // SR; return 20 * np.log10(np.sqrt(np.mean(x[:s * SR].reshape(s, SR) ** 2, 1)) + 1e-9)
def pencere_db(x, a, b):
    seg = x[int(a * SR):int(b * SR)]; return 20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-9), 20 * np.log10(np.abs(seg).max() + 1e-9)
def mmss(t): return '%d:%04.1f' % (t // 60, t % 60)


# ── sessizlik pencereleri: müzik ve efekt burada sıfır (yankı kuyruğu dahil) ──
# kefendir (G10, K03) sonu → kesme; içinde en az 1,25 sn tam sessizlik
SESSIZ = [
    ('P086 kefendir', W('G10', 'kefendir', son=True), S('G11') - .2),   # = P('P087') kilitli filmde (360,667); yeniden kurguda da geçerli
    ('P142 kefendir', W('K03', 'kefendir', son=True), S('K04') - .2),   # = P('P143') (594,487)
]
