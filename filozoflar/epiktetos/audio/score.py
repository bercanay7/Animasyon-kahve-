#!/usr/bin/env python3
"""
EPİKTETOS (Filozofların bedeli): özgün müzik ve efektler, tamamen numpy sentezi
(örnek ses yok, indirme yok, ücretli üretim yok, telifli müzik yok).
Motor (çalgılar, efektler, miks) sokrates/audio/score.py'den (o da narkissos ve milton'dan); beste bölümleri (a_..h_) ve efektler bu filme özgü.
    python3 audio/score.py              -> audio/music.wav (48 kHz stereo, timeline.js DUR), audio/motifler.txt
    STEM=ton python3 audio/score.py     -> audio/music_ton.wav (yalnız tonlu müzik, music.wav ile aynı ölçek: telefon denetimi)
    STEM=efekt python3 audio/score.py   -> audio/efekt.wav (yalnız efektler; miks kazancı audio/mix_ffmpeg.py'de)
    KIRIK=sessiz STEM=efekt ...         -> audio/efekt_sessiz.wav (A03 'kırılıyor'da darbe yok, yalnız susma; müzik iki hâlde aynı)
Her vuruş bir cümleye ya da kelimeye bağlı (timeline.js); çizelge değişince yeniden çalıştırmak yeter.
"""
import os
from contextlib import contextmanager
import json
import re
import time
import wave
from functools import lru_cache
from pathlib import Path

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    from scipy.ndimage import binary_closing, binary_dilation, maximum_filter1d, minimum_filter1d
    from scipy import fft as sfft
    from scipy.signal import butter, lfilter, sosfilt
except ImportError:   # bu kapta scipy yok: numpy uyum katmanı (audio/dsp_shim.py)
    from dsp_shim import binary_closing, binary_dilation, maximum_filter1d, minimum_filter1d, butter, lfilter, sosfilt
    from dsp_shim import fft as sfft

T_START = time.time()
HERE = Path(__file__).resolve().parent
FILM = HERE.parent
OUT = HERE / 'music.wav'
VO_PATH = FILM / 'vo' / 'vo.wav'
SR, SRL = 48000, 16000          # tam hız: tel/vurmalı/efekt; düşük hız: ped, koro, org, dron
rng = np.random.default_rng(135)
STEM = os.environ.get('STEM')        # None: müzik (tonlu + doku) | 'ton': yalnız tonlu müzik | 'efekt': yalnız efektler
_CTX = ['muzik']


@contextmanager
def ctx(k):
    """'tex': tonsuz doku (rüzgâr vb.): music.wav'da var, music_ton.wav'da yok. rng her modda aynı ilerler."""
    _CTX.append(k)
    try:
        yield
    finally:
        _CTX.pop()

# =============================================================================== cues (timeline.js)
_TL = (FILM / 'timeline.js').read_text(encoding='utf-8')
TCUE = json.loads(re.search(r'window\.CUES = (\{.*?\});', _TL, re.S).group(1))
TWORDS = json.loads(re.search(r'window\.WORDS = (\[.*?\]);', _TL, re.S).group(1))
DUR = float(re.search(r'window\.DUR\s*=\s*([\d.]+)', _TL).group(1))
CUE = {k: (v['s'], v['e']) for k, v in TCUE.items()}
ORDER = sorted(TCUE, key=lambda k: TCUE[k]['s'])
N = int(round(DUR * SR))
if VO_PATH.exists():
    with wave.open(str(VO_PATH)) as _w:
        if _w.getframerate() == SR and abs(_w.getnframes() - N) < SR // 20:
            N = _w.getnframes()          # anlatım izine örnek düzeyinde eşit
SENT = np.array(sorted(CUE.values()))


def speaking(t, pre=0.15, post=0.1):
    return bool(np.any((SENT[:, 0] - pre <= t) & (t <= SENT[:, 1] + post)))



# =============================================================================== basics (engine)
# =============================================================================== basics
_PC = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)


def note(s):
    if not isinstance(s, str):
        return s
    pc, i = _PC[s[0]], 1
    while s[i] in 'b#':
        pc += 1 if s[i] == '#' else -1
        i += 1
    return 12 * (int(s[i:]) + 1) + pc


def M(s): return [note(x) for x in s.split()]


def nn(x):
    if x is None or isinstance(x, (int, float, np.integer)):
        return x
    if isinstance(x, tuple):
        return tuple(nn(v) for v in x)
    return note(x)


def mtof(m): return 440.0 * 2.0 ** ((np.asarray(m, float) - 69.0) / 12.0)


@lru_cache(maxsize=None)
def _sos(kind, f, fs, order):
    return butter(order, f, kind, fs=fs, output='sos')


def lp(x, f, fs=SR, order=2): return sosfilt(_sos('lowpass', float(f), fs, order), x, axis=0)
def hp(x, f, fs=SR, order=2): return sosfilt(_sos('highpass', float(f), fs, order), x, axis=0)
def bp(x, lo, hi, fs=SR, order=2): return sosfilt(_sos('bandpass', (float(lo), float(hi)), fs, order), x, axis=0)


def smooth(x, tau, fs):
    a = np.exp(-1.0 / (max(tau, 1e-5) * fs))
    y, _ = lfilter([1 - a], [1, -a], x, zi=[a * x[0]])
    return y


def decays(impulses, tau, fs):
    return lfilter([1.0], [1.0, -np.exp(-1.0 / (tau * fs))], impulses)


def rc(n):
    return 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, max(int(n), 1)))


def env_ar(n, fs, att, rel):
    e = np.ones(n)
    a = min(int(att * fs), n)
    r = min(int(rel * fs), n - a)
    if a:
        e[:a] = rc(a)
    if r:
        e[n - r:] *= rc(r)[::-1]
    return e


def noise(n, lo=None, hi=None, fs=SR, order=2):
    x = rng.standard_normal(n)
    if lo and hi:
        x = bp(x, lo, hi, fs, order)
    elif hi:
        x = lp(x, hi, fs, order)
    elif lo:
        x = hp(x, lo, fs, order)
    return x / (np.sqrt(np.mean(x ** 2)) + 1e-12)


def wobble(n, fs, cents, rates=(0.08, 0.4)):
    """Slow random pitch/amplitude drift (three slow sines), computed coarsely and interpolated."""
    step = 64
    t = np.arange(n // step + 2) * (step / fs)
    r = rng.uniform(rates[0], rates[1], 3)
    p = rng.uniform(0, 2 * np.pi, 3)
    w = cents * (0.5 * np.sin(2 * np.pi * r[0] * t + p[0]) + 0.3 * np.sin(2 * np.pi * r[1] * t + p[1])
                 + 0.2 * np.sin(2 * np.pi * r[2] * t + p[2]))
    return np.interp(np.arange(n, dtype=float), np.arange(len(t)) * float(step), w)


def blep_saw(freq, fs):
    """Band-limited sawtooth (polyBLEP) for a per-sample frequency array."""
    dt = np.asarray(freq, float) / fs
    ph = np.cumsum(dt) + rng.random()
    ph -= np.floor(ph)
    y = 2.0 * ph - 1.0
    m = ph < dt
    t = ph[m] / dt[m]
    y[m] -= 2 * t - t * t - 1
    m = ph > 1 - dt
    t = (ph[m] - 1) / dt[m]
    y[m] -= t * t + 2 * t + 1
    return y


# =============================================================================== buses
_ARR = {}


def arr(fs, key):
    """Shared mix arrays: (rate, 'full' | 'hits' | 'lead' | 'send')."""
    if (fs, key) not in _ARR:
        _ARR[(fs, key)] = np.zeros((N * fs // SR + fs, 2), np.float32)
    return _ARR[(fs, key)]


class Bus:
    """Routing for one instrument family: level, reverb send, ducking class, sample rate.
    own=True keeps a private array for post-processing (the lyre's wooden body)."""
    def __init__(self, name, fs=SR, gain=1.0, send=0.25, duck='full', own=False):
        self.name, self.fs, self.gain, self.send, self.duck = name, fs, gain, send, duck
        self.x = np.zeros((N * fs // SR + fs, 2), np.float32) if own else None


def place(bus, sig, t, gain=1.0, pan=0.0):
    if STEM == 'ton' and _CTX[-1] != 'muzik':
        return
    sig = np.asarray(sig, float)
    a = (np.clip(pan, -1, 1) + 1) * np.pi / 4
    pl, pr = np.cos(a) * np.sqrt(2), np.sin(a) * np.sqrt(2)
    if sig.ndim == 1:
        sig = np.stack([sig * pl, sig * pr], 1)
    elif pan:
        sig = sig * np.array([pl, pr])
    i = int(round(t * bus.fs))
    if i < 0:
        sig, i = sig[-i:], 0
    n = min(len(sig), N * bus.fs // SR + bus.fs - i)
    if n <= 0:
        return
    sig = (sig[:n] * (gain * bus.gain)).astype(np.float32)
    if bus.x is not None:
        bus.x[i:i + n] += sig
    else:
        arr(bus.fs, bus.duck)[i:i + n] += sig
        arr(bus.fs, 'send')[i:i + n] += sig * np.float32(bus.send)


LYRE = Bus('lute', SR, gain=0.8, send=0.30, own=True)      # lavta + klavsen (tahta gövde)
LEAD = Bus('lead', SR, gain=0.5, send=0.36, duck='lead')       # solo viol: konuşmada daha derin kısma
PERC = Bus('perc', SR, gain=0.52, send=0.22)
HITS = Bus('hits', SR, gain=0.62, send=0.18, duck='hits')
FX = Bus('fx', SR, gain=0.34, send=0.30)
STR = Bus('strings', SRL, gain=0.62, send=0.30)
DRONE = Bus('drone', SRL, gain=0.55, send=0.12)
CHOIR = Bus('choir', SRL, gain=0.40, send=0.55)
ORGAN = Bus('organ', SRL, gain=0.55, send=0.60)                # uzak org: bol salon
RUMB = Bus('rumble', SRL, gain=0.60, send=0.10, duck='hits')


# =============================================================================== instruments
def ks_string(f, dur, t60=3.0, bright=0.5, damp=0.5, pos=0.17):
    """Karplus-Strong string: one-period noise pluck, damped 3-tap loop filter, fractional tuning."""
    fs = SR
    L = max(int(dur * fs), 1)
    D = fs / f - 1.0                      # the symmetric loop filter adds one sample of delay
    Nd = int(D)
    fr = D - Nd
    g = 10.0 ** (-3.0 / (t60 * f))        # loop gain per period for the requested T60
    s = 0.25 * float(np.clip(damp, 0, 1))
    taps = g * np.convolve([s, 1 - 2 * s, s], [1 - fr, fr])
    ex = rng.standard_normal(Nd)
    a = np.exp(-2 * np.pi * (250 + 8000 * bright ** 2) / fs)
    ex = lfilter([1 - a], [1, -a], lfilter([1 - a], [1, -a], ex))
    k = max(1, int(pos * Nd))
    ex = ex - np.concatenate([np.zeros(k), ex[:-k]])   # pluck position
    ex -= ex.mean()
    P = Nd + 3
    y = np.zeros(P + L)
    m = min(Nd, L)
    y[P:P + m] = ex[:m]
    for st in range(P + Nd, P + L, Nd):
        en = min(st + Nd, P + L)
        y[st:en] = (taps[0] * y[st - Nd:en - Nd] + taps[1] * y[st - Nd - 1:en - Nd - 1]
                    + taps[2] * y[st - Nd - 2:en - Nd - 2] + taps[3] * y[st - Nd - 3:en - Nd - 3])
    y = y[P:]
    return y / (np.abs(y[:3 * Nd]).max() + 1e-9)


def lyre(t, m, vel=0.5, dur=None, t60=None, bright=0.45, damp=0.55, pan=0.0, detune=1.8, bus=None):
    m = note(m)
    f = float(mtof(m))
    if t60 is None:
        t60 = float(np.clip(3.4 * (110 / f) ** 0.45, 0.7, 4.5))
    if dur is None:
        dur = min(t60 * 1.15, 5.0)
    c = 2 ** (detune / 1200)
    a = ks_string(f * c, dur, t60, bright, damp, rng.uniform(0.11, 0.2))
    b = ks_string(f / c, dur, t60 * 0.9, bright * 0.9, damp, rng.uniform(0.11, 0.2))
    n = min(len(a), len(b))
    x = np.stack([0.65 * a[:n] + 0.35 * b[:n], 0.35 * a[:n] + 0.65 * b[:n]], 1) * 0.5
    fo = min(int(0.04 * SR), n)
    x[-fo:] *= rc(fo)[::-1, None]
    place(bus or LYRE, x, t + rng.normal(0, 0.003), gain=vel, pan=pan)


def pizz(t, m, vel=0.45, pan=-0.1, bright=0.3, t60=0.6, dur=0.55):
    lyre(t, m, vel=vel, dur=dur, t60=t60, bright=bright, damp=0.85, pan=pan)


def strum(t, notes, vel=0.5, spread=0.022, up=True, **kw):
    notes = [note(x) for x in notes]
    order = notes if up else notes[::-1]
    k = max(len(order) - 1, 1)
    for i, m in enumerate(order):
        lyre(t + i * spread * (1 + 0.15 * rng.standard_normal()), m, vel=vel * rng.uniform(0.85, 1.0),
             pan=-0.4 + 0.8 * i / k, **kw)


def lyre_line(t, items, vel=0.4, **kw):
    for it in items:
        v = it[2] if len(it) > 2 else 1.0
        lyre(t, it[0], vel=vel * v, **kw)
        t += it[1]
    return t


def body_ir():
    """Wooden sound-box of the lyre: a handful of damped modes added to the direct sound."""
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    ir = np.zeros(n)
    ir[0] = 1.0
    for f, g, tau in [(98, 0.9, 0.05), (196, 1.1, 0.045), (300, 0.8, 0.035), (450, 0.6, 0.03),
                      (680, 0.45, 0.022), (950, 0.35, 0.018), (1350, 0.25, 0.012), (2200, 0.15, 0.008)]:
        ir += (2 * g / (tau * SR)) * np.cos(2 * np.pi * f * t) * np.exp(-t / tau)
    return ir


def pad(notes, t0, t1, gain=0.2, att=1.5, rel=2.0, cutoff=900, voices=2, detune=7.0, sine=0.0,
        bus=None, width=0.8, breathe=0.0, vib=0.0):
    """Sustained ensemble chord (strings or drone): drifting, detuned band-limited saws, low-passed."""
    bus = bus or STR
    fs = bus.fs
    n = int((t1 - t0) * fs)
    if n <= 0:
        return
    tt = np.arange(n) / fs
    L = np.zeros(n)
    R = np.zeros(n)
    nv = 0
    for m in notes:
        f = float(mtof(note(m)))
        wd = 0.0 if note(m) < 50 else width      # D3 altı mono (ses kurulu tur 2)
        for v in range(voices * 2):
            c = rng.uniform(-detune, detune) + wobble(n, fs, 4.0)
            if vib:
                c = c + vib * np.sin(2 * np.pi * rng.uniform(4.6, 5.6) * tt + rng.uniform(0, 6.3))
            fr = f * 2 ** (c / 1200)
            y = blep_saw(fr, fs)
            if sine:
                y = (1 - sine) * y + sine * 1.4 * np.sin(2 * np.pi * np.cumsum(fr) / fs + rng.uniform(0, 6.3))
            if v % 2 == 0:
                L += y * (1 + wd) / 2
                R += y * (1 - wd) / 2
            else:
                L += y * (1 - wd) / 2
                R += y * (1 + wd) / 2
            nv += 1
    x = np.stack([L, R], 1) / np.sqrt(nv)
    x = hp(lp(x, cutoff, fs, 4), 38, fs, 2)
    e = env_ar(n, fs, att, rel)
    if breathe:
        e *= 1 - breathe * (0.5 - 0.5 * np.cos(2 * np.pi * tt / 4.4))
    place(bus, x * e[:, None], t0, gain=gain)


def drone(notes, t0, t1, gain=0.3, att=2.0, rel=1.5, cutoff=280):
    """Low drone, one pad per note; the sub octave (below A1) is kept as a quiet shadow."""
    for m in M(notes):
        w = 0.3 if m < 33 else (0.75 if m > 40 else 1.0)
        pad([m], t0, t1, gain=gain * w, att=att, rel=rel, cutoff=cutoff, sine=0.5, voices=1, bus=DRONE, width=0.0, detune=2.0)


def bowed(t0, phrase, gain=0.3, stack=(0,), voices=2, detune=6.0, cutoff=900, vib=8.0, glide=0.045,
          att=0.07, rel=0.6, accent=0.4, trem=0.0, bus=None, pan=0.0, width=0.7, legato=True):
    """A bowed string section line. phrase items: (note | (from, to) glide | None rest, seconds, vel)."""
    bus = bus or STR
    fs = bus.fs
    items = [(nn(it[0]), it[1], it[2] if len(it) > 2 else 1.0) for it in phrase]
    total = sum(d for _, d, _ in items)
    n = int((total + rel + 0.05) * fs)
    tt = np.arange(n) / fs
    pitch = np.full(n, np.nan)
    amp = np.zeros(n)
    vibz = np.zeros(n)
    acc = np.zeros(n)
    t = 0.0
    for m, d, v in items:
        i0, i1 = int(t * fs), int((t + d) * fs)
        if m is not None:
            if isinstance(m, tuple):
                pitch[i0:i1] = np.linspace(m[0], m[1], i1 - i0)
            else:
                pitch[i0:i1] = m
                vibz[min(i0 + int(0.22 * fs), i1):i1] = 1.0
                acc[i0] = 1.0
            amp[i0:i1] = v
            if not legato:
                amp[max(i0, i1 - int(0.035 * fs)):i1] = 0
        t += d
    valid = ~np.isnan(pitch)
    idx = np.where(valid, np.arange(n), 0)
    np.maximum.accumulate(idx, out=idx)
    pitch = pitch[idx]
    pitch[np.isnan(pitch)] = pitch[valid][0]
    i_end = min(int(total * fs), n - 1)
    amp[i_end:] = amp[max(i_end - 1, 0)]
    p = smooth(pitch, glide, fs)
    a = smooth(amp, att, fs) * (1 + accent * decays(acc, 0.13, fs))
    a[i_end:] *= rc(n - i_end)[::-1]
    vz = smooth(vibz, 0.25, fs)
    L = np.zeros(n)
    R = np.zeros(n)
    nv = 0
    for s in stack:
        for v in range(voices * 2):
            c = (rng.uniform(-detune, detune) + wobble(n, fs, 3.0)
                 + vib * vz * np.sin(2 * np.pi * rng.uniform(4.6, 5.6) * tt + rng.uniform(0, 6.3)))
            y = blep_saw(mtof(p + s) * 2 ** (c / 1200), fs)
            if trem:
                y *= 1 - trem * (0.5 + 0.5 * np.sin(2 * np.pi * rng.uniform(11, 15) * tt + rng.uniform(0, 6.3)))
            w1, w2 = (1 + width) / 2, (1 - width) / 2
            if v % 2:
                w1, w2 = w2, w1
            L += y * w1
            R += y * w2
            nv += 1
    x = np.stack([L, R], 1) / np.sqrt(nv)
    x = hp(lp(x, cutoff, fs, 4), 35, fs, 2) * a[:, None]
    place(bus, x, t0, gain=gain, pan=pan)


FORMANTS = {
    ('a', 'bass'): [(600, 60, 0), (1040, 70, -7), (2250, 110, -9), (2450, 120, -9), (2750, 130, -20)],
    ('a', 'tenor'): [(650, 80, 0), (1080, 90, -6), (2650, 120, -7), (2900, 130, -8), (3250, 140, -22)],
    ('a', 'alto'): [(800, 80, 0), (1150, 90, -4), (2800, 120, -20), (3500, 130, -36)],
    ('a', 'sop'): [(800, 80, 0), (1150, 90, -6), (2900, 120, -32), (3900, 130, -20)],
    ('o', 'bass'): [(400, 40, 0), (750, 80, -11), (2400, 100, -21), (2600, 120, -20)],
    ('o', 'tenor'): [(400, 40, 0), (800, 80, -10), (2600, 100, -12), (2800, 120, -12)],
    ('o', 'alto'): [(450, 70, 0), (800, 80, -9), (2830, 100, -16), (3500, 130, -28)],
    ('o', 'sop'): [(450, 70, 0), (800, 80, -9), (2830, 100, -16), (3500, 130, -28)],
    ('u', 'bass'): [(350, 40, 0), (600, 80, -20), (2400, 100, -32)],
    ('u', 'tenor'): [(350, 40, 0), (600, 60, -20), (2700, 100, -17)],
    ('u', 'alto'): [(325, 50, 0), (700, 60, -12), (2530, 170, -30)],
    ('u', 'sop'): [(325, 50, 0), (700, 60, -16), (2700, 170, -35)],
}


def register(m): return 'bass' if m < 52 else 'tenor' if m < 60 else 'alto' if m < 67 else 'sop'


def choir(notes, t0, t1, gain=0.3, att=1.2, rel=1.5, vowel='a', voices=4, vib=22.0, width=0.9):
    """Wordless choir: per singer a vibrato saw 'glottis' + breath, through a vowel formant bank."""
    fs = CHOIR.fs
    n = int((t1 - t0) * fs)
    tt = np.arange(n) / fs
    groups = {}
    for m in notes:
        m = note(m)
        reg = register(m)
        f = float(mtof(m))
        acc = groups.setdefault(reg, [np.zeros(n), np.zeros(n)])
        for v in range(voices):
            ve = np.clip((tt - rng.uniform(0.15, 0.6)) / 0.8, 0, 1)
            c = (rng.uniform(-9, 9) + wobble(n, fs, 5.0, (0.2, 1.1))
                 + vib * ve * np.sin(2 * np.pi * rng.uniform(4.6, 5.8) * tt + rng.uniform(0, 6.3)))
            y = blep_saw(f * 2 ** (c / 1200), fs) * (1 + 0.15 * wobble(n, fs, 1.0, (0.1, 0.6)))
            acc[v % 2] += y
    out = np.zeros((n, 2))
    for reg, (L, R) in groups.items():
        for ch, sig in enumerate((L, R)):
            sig = sig + 0.12 * np.std(sig) * rng.standard_normal(n)
            y = np.zeros(n)
            for fc, bw, db in FORMANTS[(vowel, reg)]:
                bw *= 1.6
                y += 10 ** (db / 20) * bp(sig, fc - bw / 2, min(fc + bw / 2, fs * 0.45), fs, 1)
            out[:, ch] += y
    out = lp(out, 4500, fs, 2)
    out = out * ((1 + width) / 2) + out[:, ::-1] * ((1 - width) / 2)
    out *= 0.25 / (np.sqrt(np.mean(out ** 2)) + 1e-12)
    out *= env_ar(n, fs, att, rel)[:, None]
    place(CHOIR, out, t0, gain=gain)

FD_R = np.array([1.0, 1.594, 2.136, 2.296, 2.653, 2.918, 3.156, 3.501])


def fdrum(t, kind='dum', vel=0.6, f0=None, pan=0.0, dur=1.4):
    """Frame drum (tympanon): membrane modes with a pitch drop + skin slap. 'dum' centre / 'tek' rim."""
    fs = SR
    n = int(dur * fs)
    tt = np.arange(n) / fs
    if kind == 'dum':
        f0 = f0 or 78
        amps = [1, 0.5, 0.3, 0.22, 0.15, 0.1, 0.07, 0.05]
        taus = [0.42, 0.22, 0.16, 0.14, 0.11, 0.09, 0.07, 0.06]
        slap = noise(n, None, 1800, fs) * np.exp(-tt / 0.008) * 0.3
    else:
        f0 = f0 or 190
        amps = [0.2, 0.5, 0.6, 0.5, 0.45, 0.4, 0.35, 0.3]
        taus = [0.09, 0.07, 0.06, 0.05, 0.05, 0.04, 0.04, 0.035]
        slap = noise(n, 1800, 7000, fs) * np.exp(-tt / 0.004) * 0.45
    ph = 2 * np.pi * np.cumsum(f0 * (1 + 0.1 * vel * np.exp(-tt / 0.03))) / fs
    y = sum(a * np.sin(r * ph) * np.exp(-tt / tau) for r, a, tau in zip(FD_R, amps, taus))
    y = (y + slap) * np.minimum(1, tt / 0.001)
    place(PERC, y / (np.abs(y).max() + 1e-9), t, gain=vel, pan=pan)


def boom(t, vel=1.0, f0=80, f1=55, decay=0.8, knock=0.5, pan=0.0, sat=2.4):
    """Deep cinematic boom settling on G1: falling sine + low noise knock, saturated."""
    fs = SR
    f0, f1 = max(f0, 70), f1           # İkaros: f1 parametre (re tonik: D1≈36,7 / D2≈73,4)
    decay = min(decay, 0.9)
    n = int(decay * 4 * fs)
    tt = np.arange(n) / fs
    f = f1 + (f0 - f1) * np.exp(-tt / 0.09)
    y = np.sin(2 * np.pi * np.cumsum(f) / fs) * np.exp(-tt / decay)
    y += knock * noise(n, None, 300, fs) * np.exp(-tt / 0.05)
    y += 0.3 * knock * noise(n, None, 120, fs) * np.exp(-tt / 0.3)
    y = np.tanh(sat * y) / np.tanh(sat) * np.minimum(1, tt / 0.0015)
    place(HITS, y, t, gain=vel, pan=pan)


def metal(t, f0=587.0, vel=0.8, decay=0.9, ratios=(1, 2.756, 5.404, 8.933, 13.34), click=0.5,
          pan=0.0, bus=None):
    """Struck metal (chain, latch, iron): inharmonic beating partials + click transient."""
    fs = SR
    n = int(decay * 3 * fs) + int(0.05 * fs)
    tt = np.arange(n) / fs
    y = np.zeros(n)
    for k, r in enumerate(ratios):
        fk = f0 * r * (1 + rng.uniform(-0.004, 0.004))
        if fk > 10500:
            continue
        a = 1 / (1 + k) ** 0.7
        tau = decay / (1 + 0.8 * k)
        y += a * np.exp(-tt / tau) * (np.sin(2 * np.pi * fk * tt + rng.uniform(0, 6.3))
                                      + 0.6 * np.sin(2 * np.pi * fk * 1.0035 * tt + rng.uniform(0, 6.3)))
    y /= np.abs(y).max() + 1e-9
    y += click * noise(n, 1500, 9000, fs) * np.exp(-tt / 0.004)
    y *= np.minimum(1, tt / 0.0005)
    place(bus or HITS, y, t, gain=vel, pan=pan)


def clinks(t, count=6, spread=0.6, vel=0.15, pan=0.2):
    times = np.sort(rng.uniform(0, spread, count))
    for i, dt in enumerate(times):
        metal(t + dt, f0=rng.uniform(1700, 3200), vel=vel * (1 - 0.5 * i / count) * rng.uniform(0.6, 1),
              decay=rng.uniform(0.05, 0.12), ratios=(1, 2.41, 3.73, 5.1), click=0.3,
              pan=pan + rng.uniform(-0.3, 0.3), bus=PERC)


def tick(t, vel=0.15, pitch=1.0, pan=0.0):
    n = int(0.03 * SR)
    tt = np.arange(n) / SR
    y = noise(n, 4200 * pitch, 9000, SR, 4) * np.exp(-tt / 0.0025)
    y += 0.5 * np.sin(2 * np.pi * 5300 * pitch * tt) * np.exp(-tt / 0.005)
    place(PERC, y * np.minimum(1, tt / 0.0003), t, gain=vel, pan=pan)


def bell(t, m, vel=0.2, decay=2.4, pan=0.0):
    f = float(mtof(note(m)))
    n = int(decay * 2.5 * SR)
    tt = np.arange(n) / SR
    y = np.zeros(n)
    for r, a, dk in [(1, 1.0, 1.0), (2.0, 0.3, 0.6), (3.0, 0.12, 0.4), (4.17, 0.08, 0.25), (5.43, 0.05, 0.18)]:
        if f * r < 10500:
            y += a * np.sin(2 * np.pi * f * r * tt + rng.uniform(0, 6.3)) * np.exp(-tt / (decay * dk))
    place(FX, y * np.minimum(1, tt / 0.002), t, gain=vel, pan=pan)


def riser(t_end, dur, vel=0.4, kind='swell'):
    """Reverse-swell into a hit. 'cym' stays above the speech band (reverse cymbal)."""
    n = int(dur * SR)
    x = np.linspace(0, 1, n)
    if kind == 'cym':
        y = np.stack([noise(n, 4000, 9500, SR, 4), noise(n, 4000, 9500, SR, 4)], 1) * (x ** 3.5)[:, None]
    else:
        lo = np.stack([noise(n, 250, 900), noise(n, 250, 900)], 1)
        hi = np.stack([noise(n, 1500, 7000, SR, 4), noise(n, 1500, 7000, SR, 4)], 1)
        c = (x ** 1.6)[:, None]
        y = (lo * (1 - c) + hi * c) * (x ** 2.5)[:, None]
    fo = int(0.012 * SR)
    y[-fo:] *= rc(fo)[::-1, None]
    place(FX, y, t_end - dur, gain=vel)


def thunder(t, vel=1.0):
    n = int(1.4 * SR)
    tt = np.arange(n) / SR
    env = np.exp(-tt / 0.07) + 0.5 * np.exp(-((tt - 0.09) / 0.03) ** 2) + 0.3 * np.exp(-((tt - 0.24) / 0.05) ** 2)
    crack = np.stack([noise(n, 60, 2400), noise(n, 60, 2400)], 1) * (env * np.minimum(1, tt / 0.003))[:, None]
    place(HITS, crack, t, gain=0.2 * vel)
    fs = SRL
    n2 = int(7.5 * fs)
    t2 = np.arange(n2) / fs
    bumps = sum(a * np.exp(-((t2 - c) / w) ** 2)
                for c, w, a in [(0.08, 0.06, 1.0), (0.45, 0.2, 0.75), (1.0, 0.3, 0.8), (1.7, 0.35, 0.6),
                                (2.5, 0.45, 0.5), (3.4, 0.6, 0.35), (4.6, 0.8, 0.22)])
    env2 = bumps * np.exp(-t2 / 3.0) * np.minimum(1, t2 / 0.01)
    r = np.stack([noise(n2, 22, 200, fs), noise(n2, 22, 200, fs)], 1) * env2[:, None]
    place(RUMB, r, t, gain=0.9 * vel)
    boom(t, vel=0.85 * vel, f0=50, f1=28, decay=2.0)


def thud(t, vel=0.5, f0=55):
    fs = SRL
    n = int(0.5 * fs)
    tt = np.arange(n) / fs
    y = np.sin(2 * np.pi * np.cumsum(f0 * (1 + 0.4 * np.exp(-tt / 0.02))) / fs) * np.exp(-tt / 0.1)
    y += 0.5 * noise(n, None, 250, fs) * np.exp(-tt / 0.03)
    place(RUMB, y * np.minimum(1, tt / 0.001), t, gain=vel, pan=rng.uniform(-0.4, 0.4))



def debris(t, vel=0.5, dur=1.0):
    for _ in range(9):
        dt = rng.uniform(0.02, dur) ** 1.5
        n = int(0.08 * SR)
        tt = np.arange(n) / SR
        y = noise(n, 200, 2500) * np.exp(-tt / rng.uniform(0.008, 0.025))
        place(HITS, y, t + dt, gain=vel * rng.uniform(0.2, 0.6) * (1 - dt / (dur + 0.2)),
              pan=rng.uniform(-0.6, 0.6))


# =============================================================================== patterns
def heartbeat(t0, t1, period=0.92, vel=0.3, accel=1.0):
    t = t0
    while t < t1:
        fdrum(t, 'dum', vel=vel, f0=64)
        fdrum(t + 0.27 * period, 'dum', vel=vel * 0.6, f0=60)
        t += period
        period *= accel


def war_drums(t0, t1, beat=0.5, vel=0.7):
    e = beat / 2
    t = t0
    while t < t1 - 1e-6:
        for i, v in [(0, 0.75), (3, 0.55), (4, 0.68), (6, 0.5)]:
            if t + i * e < t1:
                fdrum(t + i * e, 'dum', vel=vel * v * rng.uniform(0.9, 1.05), f0=70)
        for i in (2, 5, 7):
            if t + i * e < t1:
                fdrum(t + i * e, 'tek', vel=vel * (0.12 if speaking(t + i * e) else 0.25), f0=210)
        t += 8 * e


def arp(t0, t1, chord, pattern, step, inst='lyre', vel=0.25, thin=True, **kw):
    """Arpeggiate chord tones; under narration every second note is dropped and the rest softened."""
    chord = [note(x) for x in (chord.split() if isinstance(chord, str) else chord)]
    t, i = t0, 0
    while t < t1 - 1e-6:
        sp = thin and speaking(t)
        if not (sp and i % 2):
            m = chord[pattern[i % len(pattern)] % len(chord)]
            v = vel * (0.7 if sp else 1.0) * rng.uniform(0.85, 1.0)
            if inst == 'hpsi':
                hpsi(t, m, vel=v, **kw)
            else:
                lute(t, m, vel=v, **kw)
        t += step
        i += 1



# =============================================================================== new instruments (this film)
def organ(notes, t0, t1, gain=0.15, att=0.35, rel=0.9, stops=(1.0, 0.42, 0.22, 0.12, 0.05), chiff=0.08,
          width=0.5, trem=0.0, bus=None):
    """Soft, distant flue organ (8'+4'+mixture hint): additive pipes, slow speech, a breath of chiff.
    Kept low and labial: no reeds, no hymn voicing (sustained modal chords and pedal points only)."""
    bus = bus or ORGAN
    fs = bus.fs
    n = int((t1 - t0) * fs)
    if n <= 0:
        return
    tt = np.arange(n) / fs
    L = np.zeros(n)
    R = np.zeros(n)
    for j, m in enumerate(M(notes) if isinstance(notes, str) else [note(x) for x in notes]):
        f = float(mtof(m))
        dr = 2 ** (wobble(n, fs, 1.2, (0.05, 0.2)) / 1200)
        ph = 2 * np.pi * np.cumsum(f * dr) / fs + rng.uniform(0, 6.3)
        y = np.zeros(n)
        for k, a in enumerate(stops, 1):
            if f * k < fs * 0.42:
                y += a * np.sin(k * ph + rng.uniform(0, 6.3)) * (1.0 if f * k < 2500 else 0.4)
        if chiff:
            c = noise(n, min(3 * f, fs * 0.4) * 0.8, min(3 * f, fs * 0.4) * 1.2 + 10, fs) * np.exp(-tt / 0.05)
            y += chiff * c
        if trem:
            y *= 1 - trem * (0.5 + 0.5 * np.sin(2 * np.pi * 5.2 * tt))
        p = (width if m >= 50 else 0.0) * (1 if j % 2 else -1)
        L += y * np.cos((p + 1) * np.pi / 4)
        R += y * np.sin((p + 1) * np.pi / 4)
    x = np.stack([L, R], 1) * np.sqrt(2) / np.sqrt(max(1, len(notes) if not isinstance(notes, str) else len(M(notes))))
    x = lp(x, 3200, fs, 2) * env_ar(n, fs, att, rel)[:, None]
    place(bus, x, t0, gain=gain)


def hpsi(t, m, vel=0.3, pan=0.15):
    """Harpsichord: bright quill pluck (KS string, little damping) + the jack's click."""
    lyre(t, m, vel=vel, t60=1.7, bright=0.92, damp=0.12, pan=pan, detune=0.8)
    tick(t, vel=0.05 * vel / 0.3, pitch=0.8, pan=pan)


def lute(t, m, vel=0.35, pan=-0.15, **kw):
    """Lute / theorbo: warm gut pluck (KS, soft, damped), through the wooden body of the LUTE bus."""
    kw.setdefault('bright', 0.32)
    kw.setdefault('damp', 0.62)
    lyre(t, m, vel=vel, pan=pan, **kw)


def timp(t, m='G2', vel=0.5, pan=0.0, dur=3.0):
    """Timpani: near-harmonic kettle modes, slight pitch drop, felt mallet."""
    fs = SR
    f = float(mtof(note(m)))
    n = int(dur * fs)
    tt = np.arange(n) / fs
    fdrop = f * (1 + 0.025 * vel * np.exp(-tt / 0.05))
    ph = 2 * np.pi * np.cumsum(fdrop) / fs
    y = np.zeros(n)
    for r, a, tau in [(1.0, 1.0, 1.1), (1.5, 0.55, 0.75), (1.98, 0.35, 0.55), (2.44, 0.22, 0.4), (2.9, 0.12, 0.3)]:
        y += a * np.sin(r * ph + rng.uniform(0, 6.3)) * np.exp(-tt / tau)
    y += 0.5 * noise(n, None, 700, fs) * np.exp(-tt / 0.012)
    y += 0.25 * noise(n, 40, 160, fs) * np.exp(-tt / 0.18)
    y *= np.minimum(1, tt / 0.002)
    place(PERC, y / (np.abs(y).max() + 1e-9), t, gain=vel, pan=pan)


def timp_roll(t0, t1, m='G2', vel=0.3, cresc=1.0):
    t = t0
    while t < t1:
        k = (t - t0) / max(t1 - t0, 1e-3)
        timp(t, m, vel=vel * (0.35 + 0.65 * k ** cresc) * rng.uniform(0.8, 1.0), dur=1.2, pan=rng.uniform(-0.2, 0.2))
        t += rng.uniform(0.065, 0.085)


def toll(t, m='G3', vel=0.35, decay=7.0, pan=0.0):
    """One stroke of a large bronze bell (hum, prime, minor tierce, quint, nominal...). A single toll, never a peal."""
    fs = SR
    f = float(mtof(note(m)))
    n = int(decay * 1.6 * fs)
    tt = np.arange(n) / fs
    y = np.zeros(n)
    for r, a, dk in [(0.5, 0.7, 1.0), (1.0, 0.8, 0.55), (1.19, 0.55, 0.42), (1.5, 0.3, 0.32), (2.0, 0.6, 0.28),
                     (2.51, 0.25, 0.16), (2.66, 0.22, 0.14), (3.01, 0.15, 0.1), (4.16, 0.08, 0.07)]:
        fk = f * r
        if fk < 9000:
            beat = 1 + 0.004 * rng.standard_normal()
            y += a * np.exp(-tt / (decay * dk)) * (np.sin(2 * np.pi * fk * tt + rng.uniform(0, 6.3))
                                                   + 0.5 * np.sin(2 * np.pi * fk * beat * tt + rng.uniform(0, 6.3)))
    y /= np.abs(y).max() + 1e-9
    y += 0.25 * noise(n, 300, 4000, fs) * np.exp(-tt / 0.01)
    y *= np.minimum(1, tt / 0.001)
    place(HITS, y, t, gain=vel, pan=pan)


def choir_line(t, items, gain=0.25, vowel='u', voices=3):
    for m, d, v in items:
        if m is not None:
            choir([m], max(0.0, t - 0.06), t + d + 0.45, gain=gain * v, att=0.16, rel=0.4, vowel=vowel, voices=voices, vib=14)
        t += d


def organ_line(t, items, gain=0.2, **kw):
    for m, d, v in items:
        if m is not None:
            organ([m], t, t + d + 0.25, gain=gain * v, att=0.06, rel=0.3, chiff=0.12, **kw)
        t += d


def viol(t0, phrase, gain=0.3, solo=True, **kw):
    """Viol (bass/treble viol): bowed, little vibrato, slightly nasal; solo lines go on the LEAD bus (ducked deeper)."""
    kw.setdefault('vib', 6.0)
    kw.setdefault('cutoff', 2200 if solo else 1500)
    kw.setdefault('voices', 1 if solo else 2)
    kw.setdefault('detune', 3.0 if solo else 6.0)
    kw.setdefault('accent', 0.25)
    bowed(t0, phrase, gain=gain, bus=LEAD if solo else STR, **kw)


def consort(notes, t0, t1, gain=0.12, cutoff=1300, att=1.4, rel=1.6, **kw):
    """Viol consort / string pad chord."""
    pad(M(notes) if isinstance(notes, str) else notes, t0, t1, gain=gain, att=att, rel=rel, cutoff=cutoff,
        voices=2, detune=5.0, vib=kw.pop('vib', 3.0), **kw)


# =============================================================================== timing helpers
def S(i): return TCUE[i]['s']
def Se(i): return TCUE[i]['e']
def nxt(i): return S(ORDER[ORDER.index(i) + 1]) if ORDER.index(i) + 1 < len(ORDER) else DUR


MISSING = []


def _nw(w):
    w = w.replace('İ', 'i').replace('I', 'ı').lower().replace('â', 'a').replace('î', 'i').replace('û', 'u')
    return re.sub(r'[^\wçğıöşü]', '', w)


def W(i, w, n=0, end=False):
    """n-th word of sentence i starting with w (tts spelling); falls back to the sentence start (and is reported)."""
    k = 0
    for x in TWORDS:
        if x['id'] == i and x['w'].startswith(_nw(w)):
            if k == n:
                return x['e'] if end else x['s']
            k += 1
    MISSING.append(f'{i}@{w}#{n}')
    return S(i)


def We(i, w, n=0): return W(i, w, n, end=True)


# =============================================================================== sound effects (synthesized)
def whoosh(t, vel=0.3, dur=0.45, lo=180, hi=900, pan=0.0):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    env = np.sin(np.pi * np.clip(tt / dur, 0, 1)) ** 2
    place(FX, noise(n, lo, hi, SR, 2) * env, t, gain=vel, pan=pan)


def wings(t0, t1, period=0.7, vel=0.2, pan=0.0, lo=150, hi=800):
    t = t0
    while t < t1:
        whoosh(t, vel=vel * rng.uniform(0.8, 1.05), dur=0.5, lo=lo, hi=hi, pan=pan + rng.uniform(-0.1, 0.1))
        t += period * rng.uniform(0.92, 1.08)


def whoosh_down(t, dur=1.6, vel=0.25):
    """A long fall through air: high noise sliding down into low rush."""
    n = int(dur * SR)
    x = np.linspace(0, 1, n)
    hi = np.stack([noise(n, 1500, 6000, SR, 2), noise(n, 1500, 6000, SR, 2)], 1)
    lo = np.stack([noise(n, 120, 700), noise(n, 120, 700)], 1)
    c = (x ** 0.8)[:, None]
    env = (np.sin(np.pi * np.clip(x * 1.15, 0, 1)) ** 1.5)[:, None]
    place(FX, (hi * (1 - c) + lo * c) * env, t, gain=vel)


def wind(t0, t1, vel=0.12, lo=150, hi=1100, gust=0.5, att=1.5, rel=1.5):
    fs = SRL
    n = int((t1 - t0) * fs)
    if n <= 0:
        return
    tt = np.arange(n) / fs
    g = 0.6 + gust * (0.5 + 0.5 * np.sin(2 * np.pi * 0.11 * tt + rng.uniform(0, 6))) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.29 * tt + rng.uniform(0, 6)))
    y = np.stack([noise(n, lo, hi, fs, 2), noise(n, lo, hi, fs, 2)], 1) * (g * env_ar(n, fs, att, rel))[:, None]
    place(DRONE, y, t0, gain=vel)


def crackle(t0, t1, vel=0.1, density=9.0, hiss=0.12):
    """Fire: sparse sharp crackles over a soft hiss."""
    n = int((t1 - t0) * SR)
    if n <= 0:
        return
    if hiss:
        place(FX, noise(n, 900, 4000, SR, 2) * hiss * env_ar(n, SR, 0.4, 0.4), t0, gain=vel)
    k = int((t1 - t0) * density)
    m = int(0.012 * SR)
    tm = np.arange(m) / SR
    for dt in rng.uniform(0, t1 - t0, k):
        place(FX, noise(m, 1500, 8000) * np.exp(-tm / 0.002), t0 + dt, gain=vel * rng.uniform(0.3, 1.0), pan=rng.uniform(-0.5, 0.5))


def fire_bed(t0, t1, vel=0.12, crack=0.5, att=1.2, rel=1.5, density=6.0):
    """The burning lake: low roar with slow flicker (dron bus) + crackles."""
    fs = SRL
    n = int((t1 - t0) * fs)
    if n <= 0:
        return
    fl = noise(n, None, 3.0, fs)
    fl = 0.65 + 0.35 * np.tanh(fl)
    roar = np.stack([noise(n, 60, 380, fs, 2) + 0.35 * noise(n, 380, 1300, fs, 2),
                     noise(n, 60, 380, fs, 2) + 0.35 * noise(n, 380, 1300, fs, 2)], 1)
    place(DRONE, roar * (fl * env_ar(n, fs, att, rel))[:, None], t0, gain=vel)
    if crack:
        crackle(t0, t1, vel=vel * crack, density=density, hiss=0.08)


def chain_rattle(t, vel=0.3, dur=0.8, pan=0.2):
    clinks(t, count=int(5 + 8 * dur), spread=dur, vel=0.14 * vel / 0.3, pan=pan)


def chain_lock(t, vel=0.4, pan=0.1):
    """One heavy link closing: iron clank + short rattle."""
    metal(t, f0=640, vel=0.5 * vel, decay=0.45, ratios=(1, 2.41, 3.9, 5.6), click=0.9, pan=pan)
    metal(t, f0=230, vel=0.3 * vel, decay=0.3, pan=pan)
    clinks(t + 0.03, count=4, spread=0.25, vel=0.12 * vel, pan=pan)


def sword_draw(t, vel=0.3, pan=0.0):
    """Blade leaving the scabbard: rising metallic scrape, then a ring."""
    n = int(0.62 * SR)
    tt = np.arange(n) / SR
    env = np.minimum(1, tt / 0.45) ** 1.5 * np.where(tt < 0.5, 1.0, np.exp(-(tt - 0.5) / 0.03))
    grain = 0.6 + 0.4 * np.sin(2 * np.pi * (60 + 120 * tt / 0.62) * tt)
    y = noise(n, 2600, 8500, SR, 2) * env * grain
    place(FX, y, t, gain=0.5 * vel, pan=pan)
    metal(t + 0.5, f0=rng.uniform(1150, 1400), vel=0.35 * vel, decay=1.1, ratios=(1, 2.62, 4.13, 5.9), click=0.1, pan=pan)


def sword_clash(t, vel=0.6, pan=0.0):
    metal(t, f0=rng.uniform(980, 1100), vel=0.6 * vel, decay=0.8, ratios=(1, 2.31, 3.53, 4.9, 6.7), click=1.0, pan=pan)
    metal(t, f0=rng.uniform(1550, 1700), vel=0.35 * vel, decay=0.5, ratios=(1, 2.2, 3.1), click=0.5, pan=-pan)
    thud(t, vel=0.35 * vel, f0=70)


def footsteps(t0, t1, count=10, vel=0.2):
    for k, t in enumerate(np.linspace(t0, t1, count)):
        thud(t, vel=vel * (0.6 + 0.4 * k / max(count - 1, 1)), f0=rng.uniform(60, 80))
        clinks(t + 0.01, count=2, spread=0.06, vel=0.04 * vel / 0.2, pan=0.1)


def cannon(t, vel=0.7, pan=0.0):
    boom(t, vel=0.8 * vel, f0=95, decay=0.9, knock=1.0, pan=pan)
    n = int(0.6 * SR)
    tt = np.arange(n) / SR
    place(HITS, noise(n, None, 1600, SR, 2) * np.exp(-tt / 0.12) * np.minimum(1, tt / 0.002), t, gain=0.4 * vel, pan=pan)
    fs = SRL
    n2 = int(2.5 * fs)
    t2 = np.arange(n2) / fs
    place(RUMB, np.stack([noise(n2, 25, 160, fs), noise(n2, 25, 160, fs)], 1) * (np.exp(-t2 / 0.8) * np.minimum(1, t2 / 0.05))[:, None], t, gain=0.5 * vel)


def quake(t, vel=0.8, dur=3.0):
    fs = SRL
    n = int(dur * fs)
    tt = np.arange(n) / fs
    env = np.minimum(1, tt / 0.2) * np.exp(-tt / (dur * 0.5))
    place(RUMB, np.stack([noise(n, 18, 90, fs), noise(n, 18, 90, fs)], 1) * env[:, None], t, gain=vel)
    debris(t + 0.1, vel=0.35 * vel, dur=dur * 0.6)


def rumble(t0, t1, vel=0.4, lo=25, hi=140):
    """Long rolling rumble (the chariot, the world's wound)."""
    fs = SRL
    n = int((t1 - t0) * fs)
    if n <= 0:
        return
    tt = np.arange(n) / fs
    mod = 0.6 + 0.4 * np.tanh(noise(n, None, 2.0, fs))
    place(RUMB, np.stack([noise(n, lo, hi, fs), noise(n, lo, hi, fs)], 1) * (mod * env_ar(n, fs, 0.8, 1.2))[:, None], t0, gain=vel)


def quill(t0, t1, vel=0.08, pan=0.25):
    """Quill pen on paper: short scratchy strokes with tiny gaps."""
    t = t0
    while t < t1:
        d = rng.uniform(0.08, 0.32)
        n = int(d * SR)
        tt = np.arange(n) / SR
        grain = 0.55 + 0.45 * np.sin(2 * np.pi * rng.uniform(25, 45) * tt + rng.uniform(0, 6))
        env = np.minimum(1, tt / 0.01) * np.exp(-tt / (0.6 * d))
        y = noise(n, 2600, 7500, SR, 2) * grain * env
        place(FX, y, t, gain=vel * rng.uniform(0.6, 1.0), pan=pan + rng.uniform(-0.05, 0.05))
        t += d + rng.uniform(0.04, 0.22)


def page(t, vel=0.15, pan=-0.2):
    """A heavy page turning: air swish + paper crinkle."""
    n = int(0.75 * SR)
    tt = np.arange(n) / SR
    env = np.exp(-((tt - 0.22) / 0.08) ** 2) + 0.7 * np.exp(-((tt - 0.46) / 0.06) ** 2)
    y = noise(n, 500, 5000, SR, 2) * env
    for dt in rng.uniform(0.05, 0.55, 22):
        i = int(dt * SR)
        m = min(int(0.01 * SR), n - i)
        y[i:i + m] += 0.6 * noise(m, 2000, 7000) * np.exp(-np.arange(m) / (0.0015 * SR))
    place(FX, y * 0.6, t, gain=vel, pan=pan)


def drop(t, vel=0.12, pan=0.1):
    """A single tear-drop: tiny rising pitch blip (water)."""
    n = int(0.12 * SR)
    tt = np.arange(n) / SR
    f = 1300 + 1100 * (1 - np.exp(-tt / 0.012))
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 0.025) * np.minimum(1, tt / 0.001)
    place(FX, y, t, gain=vel, pan=pan)


def puff(t, vel=0.12):
    """Candle blown out."""
    n = int(0.35 * SR)
    tt = np.arange(n) / SR
    place(FX, noise(n, 150, 1500) * np.sin(np.pi * np.clip(tt / 0.35, 0, 1)) ** 2, t, gain=vel)


def door(t, vel=0.5, dur=2.2):
    """The nine-fold gate: long iron/wood creak (stick-slip through body resonances), then the boom of the leaves."""
    fs = SR
    n = int(dur * fs)
    tt = np.arange(n) / fs
    rate = 22 + 30 * (0.5 + 0.5 * np.sin(2 * np.pi * 0.45 * tt + 1.0)) + 6 * noise(n, None, 4, fs)
    ph = np.cumsum(rate) / fs
    imp = np.zeros(n)
    imp[np.nonzero(np.diff(np.floor(ph)) > 0)[0]] = 1.0
    imp *= rng.uniform(0.5, 1.0, n)
    y = np.zeros(n)
    for f0, r in [(420, 0.995), (780, 0.993), (1350, 0.99), (2300, 0.985)]:
        w = 2 * np.pi * f0 / fs
        y += lfilter([1.0], [1, -2 * r * np.cos(w), r * r], imp) * (1 - r)
    y *= env_ar(n, fs, 0.15, 0.3)
    y /= np.abs(y).max() + 1e-9
    place(FX, y, t, gain=0.5 * vel, pan=-0.1)
    boom(t + dur - 0.1, vel=0.7 * vel, f0=60, decay=1.4, knock=0.8)
    metal(t + dur - 0.08, f0=190, vel=0.25 * vel, decay=0.6, click=0.6)
    rumble(t + dur - 0.1, t + dur + 2.5, vel=0.35 * vel)


def hiss(t0, t1, vel=0.12, voices=1, swell=None, att=0.25, rel=0.5, lo=2600, hi=9000, pan=0.0):
    """Serpent hiss. voices>1: a hall of many hissing mouths (decorrelated, stereo-spread).
    swell: exponent for a slow rise across [t0, t1] (J05)."""
    fs = SR
    n = int((t1 - t0) * fs)
    if n <= 0:
        return
    tt = np.arange(n) / fs
    out = np.zeros((n, 2))
    for v in range(voices):
        sh = 0.55 + 0.45 * np.tanh(1.5 * noise(n, None, rng.uniform(0.6, 2.0), fs))
        a = rng.uniform(0, 0.25) * (t1 - t0) if voices > 1 else 0.0
        e = np.clip((tt - a) / 0.4, 0, 1) if voices > 1 else 1.0
        y = noise(n, lo * rng.uniform(0.85, 1.15), hi, fs, 2) * sh * e
        p = pan if voices == 1 else rng.uniform(-0.9, 0.9)
        out[:, 0] += y * np.cos((p + 1) * np.pi / 4)
        out[:, 1] += y * np.sin((p + 1) * np.pi / 4)
    out *= np.sqrt(2) / np.sqrt(voices)
    g = env_ar(n, fs, att, rel)
    if swell:
        g = g * (0.08 + 0.92 * np.clip(tt / (t1 - t0), 0, 1) ** swell)
    place(FX, out * g[:, None], t0, gain=vel)


def snap(t, vel=0.3):
    """Fruit torn from the branch: twig crack + leaf rustle."""
    n = int(0.35 * SR)
    tt = np.arange(n) / SR
    y = noise(n, 1500, 9000) * np.exp(-tt / 0.0015)
    y += 0.6 * np.roll(noise(n, 1200, 7000) * np.exp(-tt / 0.002), int(0.018 * SR))
    y += 0.4 * np.sin(2 * np.pi * 950 * tt) * np.exp(-tt / 0.012)
    y += 0.15 * noise(n, 1500, 6000) * np.exp(-tt / 0.12)
    place(FX, y, t, gain=vel, pan=0.15)


def crunch(t, vel=0.25):
    """A bite into fruit."""
    for dt in np.sort(rng.uniform(0, 0.16, 6)):
        n = int(0.04 * SR)
        tt = np.arange(n) / SR
        place(FX, noise(n, 700, 4500) * np.exp(-tt / 0.007), t + dt, gain=vel * rng.uniform(0.5, 1.0), pan=0.1)
    thud(t, vel=0.08, f0=150)


def croak(t, vel=0.12):
    """A toad by Eve's ear: two low pulsed croaks."""
    for k in range(2):
        n = int(0.32 * SR)
        tt = np.arange(n) / SR
        pul = (np.sin(2 * np.pi * 27 * tt) > 0.2).astype(float)
        y = np.sin(2 * np.pi * (330 - 40 * tt) * tt) * pul
        y = bp(y, 200, 1400) * np.sin(np.pi * np.clip(tt / 0.32, 0, 1))
        place(FX, y, t + k * 0.45, gain=vel, pan=-0.3)


def birds(t0, t1, vel=0.04, rate=1.2):
    """Eden: sparse little chirps, only where nobody speaks."""
    t = t0
    while t < t1:
        if not speaking(t, pre=0.3, post=0.3):
            for c in range(rng.integers(1, 4)):
                n = int(0.07 * SR)
                tt = np.arange(n) / SR
                f0 = rng.uniform(2800, 4200)
                f = f0 + rng.uniform(600, 1500) * np.sin(np.pi * tt / 0.07)
                y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / 0.07) ** 2
                place(FX, y, t + c * 0.11, gain=vel * rng.uniform(0.5, 1.0), pan=rng.uniform(-0.8, 0.8))
        t += rate * rng.uniform(0.6, 1.6)


def crowd(t0, t1, vel=0.12, att=0.6, rel=1.2):
    """Hell's cheering host, far away: formant-shaped noise voices with random swells."""
    fs = SR
    n = int((t1 - t0) * fs)
    if n <= 0:
        return
    out = np.zeros((n, 2))
    for v in range(8):
        src = noise(n, 150, 3500, fs)
        y = 0.0
        for fc, bw, g in [(700, 200, 1.0), (1150, 220, 0.6), (2600, 400, 0.25)]:
            fc *= rng.uniform(0.85, 1.15)
            y = y + g * bp(src, fc - bw / 2, fc + bw / 2, fs, 1)
        sw = np.clip(0.5 + 0.8 * noise(n, None, rng.uniform(1.0, 3.0), fs), 0, 1.6)
        p = rng.uniform(-0.8, 0.8)
        out[:, 0] += y * sw * np.cos((p + 1) * np.pi / 4)
        out[:, 1] += y * sw * np.sin((p + 1) * np.pi / 4)
    out = lp(out, 2800, fs, 2) * env_ar(n, fs, att, rel)[:, None]
    place(FX, out / np.sqrt(8), t0, gain=vel)


def ash(t0, t1, vel=0.12):
    """Fruit crumbling to ash: falling grains, thinning out."""
    for dt in (rng.uniform(0, 1, int(60 * (t1 - t0))) ** 1.8) * (t1 - t0):
        n = int(0.02 * SR)
        tt = np.arange(n) / SR
        place(FX, noise(n, 400, 3000) * np.exp(-tt / 0.004), t0 + dt, gain=vel * rng.uniform(0.2, 0.8), pan=rng.uniform(-0.4, 0.4))
    n = int((t1 - t0) * SR)
    place(FX, noise(n, 200, 1500) * 0.15 * env_ar(n, SR, 0.1, (t1 - t0) * 0.7), t0, gain=vel)


def shimmer(t, dur=1.5, vel=0.06, notes=('D6', 'G6', 'A6', 'B6', 'D7')):
    """Glitter (the morning star, the false radiance): fast high bell plinks."""
    k = int(dur * 9)
    for dt in np.sort(rng.uniform(0, dur, k)):
        bell(t + dt, rng.choice(list(notes)), vel=vel * rng.uniform(0.4, 1.0) * (1 - 0.5 * dt / dur), decay=0.8,
             pan=rng.uniform(-0.7, 0.7))


def stab(t, notes, vel=0.3, cutoff=1600, rel=1.2):
    """String-section sting (short, accented chord)."""
    for m in M(notes):
        bowed(t, [(m, 0.4)], gain=vel / np.sqrt(len(M(notes))), voices=2, cutoff=cutoff, vib=0, accent=1.0, att=0.01, rel=rel)


# =============================================================================== motifs
NOTELOG = []
_NM = ['Do', 'Do#', 'Re', 'Mib', 'Mi', 'Fa', 'Fa#', 'Sol', 'Lab', 'La', 'Sib', 'Si']


def nname(m): return f'{_NM[int(m) % 12]}{int(m) // 12 - 1}'


def nearest_cue(t):
    best = ORDER[0]
    for k in ORDER:
        if S(k) <= t + 0.5:
            best = k
    return best


LIGHT = {
    'full': [(4, 1.0), (7, 0.5), (14, 1.5), (12, 2.5)],          # B4 D5 A5 G5
    'min': [(3, 1.0), (7, 0.5), (14, 1.5), (12, 2.5)],           # Bb4 D5 A5 G5
    'broken': [(3, 1.0), (7, 0.5), (13, 1.5), (12, 2.5)],        # Bb4 D5 Ab5 G5 (Phrygian)
    'half': [(3, 1.0), (7, 2.5)],                                # Bb4 D5 ... the leap never comes
    'hope': [(4, 1.0), (7, 0.5), (14, 3.0)],                     # B4 D5 A5, left hanging
    'home': [(4, 1.0), (7, 0.5), (14, 1.5), (12, 1.0), (11, 0.5), (12, 3.0)],   # ... G5 F#5 G5: resolved
}
FALL = [(0, 1.5), (-1, 0.5), (-2, 1.5), (-3, 0.5), (-4, 2.0), (-5, 3.0)]       # G F# F E Eb D, limping
FALL9 = [(-k, 1.0) for k in range(10)]                                        # G2 .. Bb1: nine semitone steps
ABDIEL = [(0, 1.0), (7, 1.0), (9, 1.0), (7, 2.0)]                               # G4 D5 E5 D5
EDEN = [(7, 0.5), (4, 0.5), (5, 0.5), (2, 0.5), (4, 0.5), (0, 1.5)]             # D5 B4 C5 A4 B4 G4


def mot(root, items, beat, vel=1.0):
    root = note(root)
    return [(root + o, d * beat, vel) for o, d in items]


def _log(t, name, ph):
    NOTELOG.append((t, name, ' '.join(nname(m) for m, _, _ in ph)))


def light(t, kind='full', root='G4', beat=0.45, inst='viol', gain=None, **kw):
    ph = mot(root, LIGHT[kind], beat)
    _log(t, f'IŞIK/{kind} ({inst})', ph)
    if inst == 'viol':
        viol(t, ph, gain=gain or 0.32, **kw)
    elif inst == 'choir':
        choir_line(t, ph, gain=gain or 0.3, vowel=kw.pop('vowel', 'a'))
    elif inst == 'organ':
        organ_line(t, ph, gain=gain or 0.22)
    elif inst == 'hpsi':
        for m, d, v in ph:
            hpsi(t, m, vel=gain or 0.3)
            t += d
    elif inst == 'lute':
        for m, d, v in ph:
            lute(t, m, vel=gain or 0.35, pan=0.1)
            t += d
    return sum(d for _, d, _ in ph)


def fall(t, root='G2', beat=0.45, kind=FALL, gain=0.34, inst='bowed', **kw):
    ph = mot(root, kind, beat)
    _log(t, 'DÜŞÜŞ' + ('/9' if kind is FALL9 else '') + f' ({inst})', ph)
    if inst == 'bowed':
        bowed(t, ph, gain=gain, stack=kw.pop('stack', (0, 12)), cutoff=kw.pop('cutoff', 900), vib=kw.pop('vib', 3),
              voices=2, **kw)
    elif inst == 'organ':
        organ_line(t, ph, gain=gain, stops=(1.0, 0.5, 0.2))
    elif inst == 'pizz':
        for m, d, v in ph:
            lute(t, m, vel=gain, t60=0.9, damp=0.85)
            t += d
    return sum(d for _, d, _ in ph)


def abdiel(t, beat=0.6, gain=0.3):
    ph = mot('G4', ABDIEL, beat)
    _log(t, 'ABDİEL (viol)', ph)
    viol(t, ph, gain=gain, vib=4.0)


def eden(t, beat=0.36, vel=0.28, inst='hpsi'):
    ph = mot('G4', EDEN, beat)
    _log(t, f'ADEN ({inst})', ph)
    for m, d, v in ph:
        (hpsi if inst == 'hpsi' else lute)(t, m, vel=vel)
        t += d


def bed(t0, t1, chords, gain=0.12, cutoff=1200, att=1.6, rel=1.6, ov=0.8, kind='consort', **kw):
    """Chord progression laid evenly over [t0, t1], overlapping crossfades. kind: consort | organ | choir."""
    if t1 <= t0:
        return
    k = len(chords)
    d = (t1 - t0) / k
    for i, ch in enumerate(chords):
        a = max(0.0, t0 + i * d - (ov if i else 0))
        b = t0 + (i + 1) * d + (ov if i < k - 1 else 0)
        if kind == 'consort':
            consort(ch, a, b, gain=gain, cutoff=cutoff, att=att, rel=rel, **kw)
        elif kind == 'organ':
            organ(ch, a, b, gain=gain, att=att, rel=rel, **kw)
        else:
            choir(M(ch), a, b, gain=gain, att=att, rel=rel, **kw)


def lute_arp(t0, t1, chords, step=0.42, vel=0.22, pattern=(0, 1, 2, 3, 2, 1), inst='lute'):
    k = len(chords)
    if t1 <= t0:
        return
    d = (t1 - t0) / k
    for i, ch in enumerate(chords):
        arp(t0 + i * d, t0 + (i + 1) * d, M(ch), list(pattern), step, inst=inst, vel=vel)


def card(t, notes='G1 D2 G2', vel=0.5):
    """Chapter card: a low soft stroke (timpani + boom), the same colour every time."""
    timp(t, M(notes)[-1], vel=0.45 * vel)
    boom(t, vel=0.35 * vel, f0=75, decay=1.0, knock=0.3)





# =============================================================================== EPİKTETOS: beste
# İki dünya, görüntüyle aynı.
#  YUNAN (kanca, köle, sürgün, Nikopolis okulu, ev, kaynaklar, kandil): Sokrates'in çalgı ailesi: kithara/lir teli,
#    alçak Mi dronu (bir ve iki oktav üst katmanıyla), çok seyrek tef. Mi merkezli "Dor" (bugünkü Frig rengi);
#    okul La merkezli (Sokrates'te Akademi gibi "yeni yer") ve AKSAK ölçüde (7/8: 2+2+3): topal adamın okulu.
#  ROMA (B01@sarayı'ndan: saray, komplo, Nero'nun son gecesi, Domitianus): parlak ama soğuk. Çift aulos (ezgi + bir oktav
#    altında ikinci boru, bordun Fa), çerçeve davul (tören yürüyüşü), yüksek ve boş bir beşli ped (Do5-Sol5) ile Fa2-Do3.
#    Fa merkezli Lidya: Fa ile Si arasındaki üç tam ses (tritone) sarayın soğukluğu. Metal zil, org, koro, çan, yaylı takımı,
#    timpani YOK (dinî/Batı çağrışımı). Motordaki organ/choir/bell/timp/toll fonksiyonları duruyor, çağrılmıyor.
# Motifler (motifler.txt her çalışı saniyesiyle listeler):
#  BACAK: gergin tek tel, A01@tutmuş'tan A03@kırılıyor'a tremolo; perde Mi3'ten çeyrek seslerle yükselir, Si3'e varmadan
#    (La#3 ile Si3 arası) kopar. Hedefi Mi3 Si3 Mi4 (Sokrates'in YERİNDE beşlisi): G11 "isteyerek kalıyordu" ve G15'te gerilimsiz gelir.
#    "Söylemiştim"de aynı tel sakin tek Mi4; G12 "Köle!"de aynı tel gevşek Mi3.
#  EPAPHRODİTOS (İkaros: çık, düş): Fa4 La4 Si4 · Do5 (Lidya dörtlüsü, tritone'a tırmanır). Takılır: Fa La Si (Do gelmez);
#    düşer: Do5 Si4 La4 Fa4 (Fa yarıda kesilir, E07@öldürtüyor). E08'de lirin çıkan çizgisiyle kesişir.
#  AYIRMAK: Mi4 tınlar (elimizde) · Fa4 boğulur (elimizde değil). C10, F05, F06, F09, G13.
#  KANDİL: La3 Do4 Mi4 Re4 (sıcak, tek tel, açık biter); kapanışta Mi4'e çıkar, yine açık.
#  SENECA: iki borulu aulos, Re4 bordun üstünde La4 → Sol4 (C03 ekim, H08 bitiş köprüsü).
#  MÜZİK YAP (seri bağı, Sokrates'ten alıntı): Mi4 La4 · Sol4 Fa4 Mi4 (F12 "Sokrates"); G11'de iki ses.
MUZIK = [(0, .5), (5, 1.0), (3, .5), (1, .5), (0, 1.5)]
KIRIK = os.environ.get('KIRIK', 'darbe')        # 'darbe' | 'sessiz': yalnız efekt izini değiştirir (müzik ikisinde aynı)

AUL = Bus('aulos', SRL, gain=0.5, send=0.38)


def mel_lyre(t, ph, vel, **kw):
    for m, d, v in ph:
        lyre(t, m, vel=vel * v, **kw)
        t += d


def muzik(t, root='E4', beat=.42, vel=.24, parca=None, pan=-.1, ad='MÜZİK YAP', **kw):
    items = MUZIK if parca is None else MUZIK[:parca]
    ph = [(m + (1 if m % 12 in (1, 3, 6, 8, 10) else 0), d, v) for m, d, v in mot(root, items, beat)]
    _log(t, ad + (f'/{parca}' if parca else '') + ' (lir)', ph)
    mel_lyre(t, ph, vel, pan=pan, **kw)
    return sum(d for _, d, _ in ph)


def tel(t, m='E4', vel=.2, t60=None, bright=.5, pan=-.05, damp=.45):
    """Tek tel: Yunan dünyasının sesi."""
    lyre(t, m, vel=vel, t60=t60, bright=bright, damp=damp, pan=pan)


def seyrek(t0, t1, notes, period=3.0, vel=.1, **kw):
    notes = M(notes) if isinstance(notes, str) else notes
    t, i = t0, 0
    while t < t1:
        lyre(t, notes[i % len(notes)], vel=vel * rng.uniform(.8, 1.0) * (.8 if speaking(t) else 1.0), pan=rng.uniform(-.3, .3), **kw)
        t += period * rng.uniform(.8, 1.25)
        i += 1


def yerinde(t, vel=.14, ad='YERİNDE (Sokrates)'):
    _log(t, ad, [(note('E3'), 0, 1), (note('B3'), 0, 1), (note('E4'), 0, 1)])
    strum(t, ['E3', 'B3', 'E4'], vel=vel, spread=.035, t60=4.5, bright=.45)


def tok(t, vel=.3, f0=70):
    fdrum(t, 'dum', vel=vel, f0=f0, dur=1.6)


def dron(notes, t0, t1, gain=.12, att=2.0, rel=2.0, ust=1.3, cutoff_ust=1600, alt=.6):
    """Alçak dron + bir ve iki oktav üstünde katman (telefon hoparlörü 300 Hz altını vermez)."""
    if t1 <= t0:
        return
    drone(notes, t0, t1, gain=gain * alt, att=att, rel=rel)
    pad([m + 12 for m in M(notes)], t0, t1, gain=gain * ust, att=att, rel=rel, cutoff=cutoff_ust, voices=1,
        detune=3.0, sine=.55, bus=DRONE, width=.5)
    hi = [m + 24 for m in M(notes) if m + 24 <= 72]
    if hi:
        pad(hi, t0, t1, gain=gain * ust * .4, att=att, rel=rel, cutoff=2000, voices=1, detune=4.0, sine=.85, bus=DRONE, width=.7)


def isik(notes, t0, t1, gain=.06, att=1.5, rel=2.0, cutoff=2200):
    pad(M(notes), t0, t1, gain=gain, att=att, rel=rel, cutoff=cutoff, voices=1, detune=4.0, sine=.8, bus=DRONE, width=.8)


def aulos(t0, phrase, gain=.18, pan=.1, vib=9.0, glide=.06, att=.045, rel=.4, breath=.10, bord=None, bord_g=.35,
          accent=.35, cutoff=4200, ad='AULOS'):
    """Aulos: çift kamışlı nefesli (Sokrates'ten). ad=None: motif adı dışarıda yazılır."""
    fs = AUL.fs
    items = [(nn(it[0]), it[1], it[2] if len(it) > 2 else 1.0) for it in phrase]
    total = sum(d for _, d, _ in items)
    n = int((total + rel + .05) * fs)
    tt = np.arange(n) / fs
    pitch = np.full(n, np.nan)
    amp = np.zeros(n)
    acc = np.zeros(n)
    vibz = np.zeros(n)
    t = 0.0
    for m, d, v in items:
        i0, i1 = int(t * fs), int((t + d) * fs)
        if m is not None:
            if isinstance(m, tuple):
                pitch[i0:i1] = np.linspace(m[0], m[1], i1 - i0)
            else:
                pitch[i0:i1] = m
                acc[i0] = 1.0
                vibz[min(i0 + int(.3 * fs), i1):i1] = 1.0
            amp[i0:i1] = v
            amp[max(i0, i1 - int(.025 * fs)):i1] *= .55
        t += d
    valid = ~np.isnan(pitch)
    idx = np.where(valid, np.arange(n), 0)
    np.maximum.accumulate(idx, out=idx)
    pitch = pitch[idx]
    pitch[np.isnan(pitch)] = pitch[valid][0]
    i_end = min(int(total * fs), n - 1)
    amp[i_end:] = amp[max(i_end - 1, 0)]
    p = smooth(pitch, glide, fs) - .35 * np.clip(decays(acc, .06, fs), 0, 1)
    a = smooth(amp, att, fs) * (1 + accent * decays(acc, .12, fs))
    a[i_end:] *= rc(n - i_end)[::-1]
    c = wobble(n, fs, 6.0, (.1, .6)) + vib * smooth(vibz, .35, fs) * np.sin(2 * np.pi * rng.uniform(4.8, 5.6) * tt)

    def boru(pp, cc, g):
        f = mtof(pp) * 2 ** (cc / 1200)
        ph = 2 * np.pi * np.cumsum(f) / fs + rng.uniform(0, 6.3)
        y = np.zeros(n)
        for k in range(1, 16):
            fk = f * k
            w = (1.0 / k ** .55) * (1 + 1.6 * np.exp(-((fk - 1350) / 450) ** 2)) * (fk < fs * .45)
            if k % 2 == 0:
                w = w * .8
            y += w * np.sin(k * ph + rng.uniform(0, 6.3))
        return g * y

    y = boru(p, c, 1.0)
    if bord is not None:
        y += boru(np.full(n, float(note(bord))), wobble(n, fs, 5.0, (.1, .5)), bord_g)
    y = y / 4.0 + breath * noise(n, 1200, 6000, fs, 2) * (.5 + .5 * np.abs(np.sin(2 * np.pi * 3.1 * tt)))
    y = lp(y, cutoff, fs, 2) * a
    place(AUL, y, t0, gain=gain, pan=pan)
    if ad:
        _log(t0, ad, [(m if not isinstance(m, tuple) else m[0], d, v) for m, d, v in items if m is not None])


# ------------------------------------------------------------------------------- yeni çalgılar ve motifler (bu film)
def _tr(phrase, k):
    out = []
    for it in phrase:
        m = nn(it[0])
        if m is not None:
            m = (m[0] + k, m[1] + k) if isinstance(m, tuple) else m + k
        out.append((m,) + tuple(it[1:]))
    return out


def cift_aulos(t0, phrase, gain=.08, pan=0.0, bord='F3', ad=None, rel=.4):
    """Roma: iki aulos birlikte (ezgi + bir oktav altında ikinci çalgıcı, 22 ms geriden; bordun Fa). Az vibrato: soğuk, tören."""
    aulos(t0, phrase, gain=gain, pan=pan - .25, vib=2.5, bord=bord, bord_g=.28, cutoff=5200, rel=rel, ad=None)
    aulos(t0 + .022, _tr(phrase, -12), gain=gain * .5, pan=pan + .3, vib=2.0, cutoff=3800, breath=.06, rel=rel, ad=None)
    if ad:
        _log(t0, ad + ' (çift aulos)', [(nn(it[0]) if not isinstance(nn(it[0]), tuple) else nn(it[0])[0], it[1], 1)
                                        for it in phrase if it[0] is not None])


def saray(t0, t1, gain=.07, ped=.03, att=1.5, rel=2.0):
    """Saray zemini: Fa2-Do3 dron (üst katmanlarıyla) + yüksek boş beşli Do5-Sol5 (cam gibi, soğuk)."""
    dron('F2 C3', t0, t1, gain=gain, att=att, rel=rel)
    if ped:
        isik('C5 G5', t0, t1, gain=ped, att=att, rel=rel, cutoff=2800)


def toren(t0, t1, bar=1.5, vel=.1, f0=82):
    """Çerçeve davulda tören yürüyüşü: dum . tek tek (konuşmada yarı yarıya)."""
    t = t0
    while t < t1 - .05:
        for dt, kind, v in [(0, 'dum', 1.0), (.5, 'tek', .45), (.75, 'tek', .35)]:
            tx = t + dt * bar
            if tx < t1:
                s = .6 if speaking(tx) else 1.0
                fdrum(tx, kind, vel=vel * v * s * rng.uniform(.9, 1.05), f0=f0 if kind == 'dum' else 205, pan=.15, dur=.9)
        t += bar * rng.uniform(.98, 1.02)


def nabiz(t0, t1, period=1.4, vel=.1, f0=62):
    t = t0
    while t < t1 - .05:
        fdrum(t, 'dum', vel=vel * (.7 if speaking(t) else 1.0) * rng.uniform(.9, 1.05), f0=f0, dur=1.2)
        t += period * rng.uniform(.98, 1.02)


EPAF = {'çık': [('F4', .32), ('A4', .32), ('B4', .45), ('C5', 1.3)],
        'takılır': [('F4', .32), ('A4', .32), ('B4', 1.7)],
        'düş': [('C5', .5), ('B4', .5), ('A4', .6), ('F4', .28)],
        'iki': [('F3', .5), ('A3', 1.5)]}


def epaf(t, kind='çık', gain=.08, pan=.1, cift=True):
    ph = EPAF[kind]
    if cift:
        cift_aulos(t, ph, gain=gain, pan=pan, ad=f'EPAPHRODİTOS/{kind}', rel=.12 if kind == 'düş' else .4)
    else:
        aulos(t, ph, gain=gain, pan=pan, vib=2.5, bord='F3', bord_g=.25, ad=f'EPAPHRODİTOS/{kind}')


def seneca(t, gain=.06, pan=.3):
    aulos(t, [('A4', 1.0), (('A4', 'G4'), .3), ('G4', 1.6)], gain=gain, pan=pan, vib=3, bord='D4', bord_g=.5, ad='SENECA')


def gergin_tel(t0, t1, m0=52.0, m1=58.5, p0=.26, p1=.09, v0=.06, v1=.15, ad='BACAK/gergin'):
    """Gergin tek tel: tremolo; perde m0'dan m1'e (çeyrek seslerle) yükselir, sıklık ve parlaklık artar."""
    t, k = t0, 0
    while t < t1 - .02:
        x = (t - t0) / max(t1 - t0, 1e-3)
        m = m0 + (m1 - m0) * x ** 1.25
        v = (v0 + (v1 - v0) * x) * (.8 if speaking(t) else 1.0) * rng.uniform(.85, 1.0)
        lyre(t, m, vel=v, t60=.5 + .3 * x, bright=.38 + .35 * x, damp=.55, pan=-.1 + .06 * np.sin(k), detune=1.0 + 4 * x)
        t += (p0 + (p1 - p0) * x) * rng.uniform(.93, 1.07)
        k += 1
    if ad:
        _log(t0, ad, [(m0, 0, 1), (m1, 0, 1)])


def gerilim(t0, t1, m0, m1, gain=.04):
    """Telin bir oktav üstünde ince, sürekli gerilim tonu (telefon bandı için): iki ses, yavaş vuru; sonda kesilir."""
    fs = STR.fs
    n = int((t1 - t0) * fs)
    if n <= 0:
        return
    tt = np.arange(n) / fs
    x = tt / (t1 - t0)
    f = mtof(m0 + (m1 - m0) * x ** 1.25)
    y = 0
    for c in (-5, 5):
        ph = 2 * np.pi * np.cumsum(f * 2 ** (c / 1200)) / fs + rng.uniform(0, 6.3)
        y = y + np.sin(ph) + .3 * np.sin(2 * ph) + .12 * np.sin(3 * ph)
    e = env_ar(n, fs, 1.5, .03) * (.4 + .6 * x)
    place(STR, y * e * .5, t0, gain=gain, pan=.1)


def kopma(t, m=58.5):
    """Tel kopar: çok kısa, parlak bir koparma ve aşağı kıvrılan bir 'tıng' (kemik sesi değil, tel sesi)."""
    lyre(t, m + 12, vel=.1, t60=.18, bright=.9, damp=.15, dur=.2, pan=-.05)
    n = int(.09 * SR)
    tt = np.arange(n) / SR
    f = mtof(m + 24) * (.35 + .65 * np.exp(-tt / .02))
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / .022) * np.minimum(1, tt / .0005)
    place(FX, y, t, gain=.05, pan=-.05)
    _log(t, 'BACAK/kopar', [(m, 0, 1)])


def bacak_coz(t1, t2, t3, vel=.15, ad='BACAK/çözülüş'):
    """Gerilimsiz: telin hiç ulaşamadığı Si3'e varılır; Mi3 Si3 Mi4 (Sokrates'in YERİNDE beşlisi)."""
    for t, m in [(t1, 'E3'), (t2, 'B3'), (t3, 'E4')]:
        lyre(t, m, vel=vel, t60=4.5, bright=.42, damp=.5, pan=-.05)
    _log(t1, ad, [(note('E3'), 0, 1), (note('B3'), 0, 1), (note('E4'), 0, 1)])


def ayir(t_ic, t_dis, vel=.14):
    """AYIRMAK: Mi4 tınlar (elimizde) · Fa4 boğulur (elimizde değil)."""
    lyre(t_ic, 'E4', vel=vel, t60=4.0, damp=.45, bright=.5, pan=-.2)
    lyre(t_dis, 'F4', vel=vel * .9, t60=.25, dur=.3, damp=.95, bright=.4, pan=.25)
    _log(min(t_ic, t_dis), 'AYIRMAK', [(note('E4'), 0, 1), (note('F4'), 0, 1)])


def kandil(t, beat=.5, vel=.14, son=False):
    ph = [('A3', 1.0), ('C4', 1.0), ('E4', 1.6), ('D4', 2.4)] + ([('E4', 3.0)] if son else [])
    _log(t, 'KANDİL' + ('/son' if son else '') + ' (lir)', [(note(m), d, 1) for m, d in ph])
    for i, (m, d) in enumerate(ph):
        lyre(t, m, vel=vel * (1.0 if i < 2 else .9) * (.75 if speaking(t) else 1.0), t60=3.5, bright=.36, damp=.5, pan=-.1)
        t += d * beat


def aksak(t0, t1, root='A3', e=.17, vel=.075, tef=False, ad=None):
    """AKSAK (7/8 = 2+2+3): topal adamın okulu. Kök, beşli, üçlü/dörtlü sırayla; son vuruş uzun."""
    r = note(root)
    t, b = t0, 0
    if ad:
        _log(t0, ad, [(r, 0, 1), (r + 7, 0, 1), (r + 3, 0, 1)])
    while t < t1 - .05:
        for k, (dt, off, v) in enumerate([(0, 0, 1.0), (2, 7, .7), (4, 3 if b % 2 == 0 else 5, .8)]):
            tx = t + dt * e
            if tx >= t1:
                break
            s = .7 if speaking(tx) else 1.0
            lyre(tx, r + off + (12 if k else 0), vel=vel * v * s * rng.uniform(.85, 1.0), t60=1.1, damp=.62, bright=.42,
                 pan=-.25 + .25 * k)
            if tef and not speaking(tx):
                fdrum(tx, 'dum' if k == 0 else 'tek', vel=.05 if k == 0 else .03, f0=96 if k == 0 else 220, pan=.25, dur=.6)
        t += 7 * e * rng.uniform(.99, 1.01)
        b += 1


# ------------------------------------------------------------------------------- A: kanca (0-41 sn)
def a_kanca():
    """A: ilk kare tek tel; A01 'tutmuş'tan gergin tel (perde yükselir), A03 'kırılıyor'da kopar ve susar;
    'söylemiştim'de aynı tel sakin. A04 herkes anlatıyor; A06 'efendisine'de sarayın rengi ilk kez, uzakta."""
    kr = W('A03', 'kırılıyor')
    dron('E2 B2', 0.0, kr + .3, gain=.1, att=2.0, rel=.2)
    tel(0.1, 'E4', vel=.2, t60=3.5)
    gergin_tel(W('A01', 'tutmuş'), kr, 52.0, 58.5)
    gerilim(W('A01', 'büküyor'), kr + .02, 64.0, 70.5, gain=.035)
    kopma(kr, 58.5)
    # sessizlik (master_gain) ~11,3-12,9; dron ve tel döner
    dron('E2 B2', 12.85, S('A06') + .5, gain=.09, att=1.0, rel=2.0)
    tel(W('A03', 'söylemiştim'), 'E4', vel=.19, t60=4.5)
    _log(W('A03', 'söylemiştim'), 'BACAK/sakin', [(note('E4'), 0, 1)])
    for k, p in enumerate([-.6, .6, 0.0]):                               # herkes anlatıyor: aynı sahne üç vazoda
        lyre(W('A04', 'herkes') + k * .28, 'E4', vel=.08, t60=2.5, pan=p)
    lyre(W('A04', 'ama'), 'F3', vel=.12, t60=2.5, damp=.7)              # vazo ostrakon gibi çatlar
    tel(W('A04', 'anlatmıyor'), 'B3', vel=.11)
    arp(S('A05') + .2, W('A05', 'romada') - .2, ['E3', 'B3', 'E4', 'G4'], (0, 1, 2, 1, 3, 1), .5, vel=.08, bright=.42)
    lyre(W('A05', 'köle'), 'F3', vel=.11, t60=2.5, damp=.65)
    tel(W('A05', 'filozof'), 'E4', vel=.14)
    dron('E2 B2', S('A06') - 1.0, W('B01', 'sarayı') + .6, gain=.085, att=1.5, rel=1.2)
    gergin_tel(W('A06', 'bacağı'), W('A06', 'büken') + .45, 52.0, 53.5, p0=.22, p1=.16, v0=.05, v1=.07, ad='BACAK/anı')
    aulos(W('A06', 'efendisine') + .1, [('B4', 1.8)], gain=.035, pan=.45, vib=2, bord='F4', bord_g=.4, ad='SARAY/ilk renk')
    tel(W('A06', 'kırdı'), 'B3', vel=.13, t60=4.0)
    seyrek(Se('A06') + .6, W('B01', 'sarayı') - .3, ['E3', 'B3'], period=1.2, vel=.07)


# ------------------------------------------------------------------------------- B: efendi (41-108 sn)
def b_efendi():
    """B: 'sarayı'nda renk değişir: çift aulos, tören davulu, soğuk beşli. Ders odası anlarında Yunan teli araya girer."""
    ts = W('B01', 'sarayı')
    saray(ts - .2, W('B11', 'bacağından') + .5, gain=.065, ped=.028, att=.8)
    cift_aulos(ts, [('C5', .22), ('F4', .22), ('A4', .3), ('C5', 1.0)], gain=.06, ad='SARAY/tören')
    toren(W('B01', 'koridorlarda'), Se('B02') + .3, bar=1.5, vel=.09)
    epaf(W('B01', 'epaphroditos') + .05, 'çık', gain=.075)
    tel(W('B02', 'köleydi'), 'E4', vel=.13)                              # profil bir an kil renginde: köle
    aulos(W('B02', 'azatlı'), [('C5', .7)], gain=.04, vib=2, ad=None)
    # B03-B04: ders odasındaki pano
    tel(W('B03', 'efendisi'), 'E4', vel=.12)
    tel(W('B03', 'nasıl'), 'B3', vel=.12, t60=3.5)
    for k in range(2):
        lyre(W('B04', 'iki') + k * .2, 'E4', vel=.08, t60=1.5)
    # B05-B08: saray sahneleri (hafif alay)
    toren(S('B05'), Se('B08'), bar=1.6, vel=.07)
    aulos(W('B05', 'satıyor'), [('A4', .3), (('A4', 'G4'), .2), ('G4', .6)], gain=.04, vib=2, ad=None)
    cift_aulos(W('B06', 'ayakkabıcısı') + .1, [('F4', .2), ('A4', .2), ('C5', .8)], gain=.05, ad='SARAY/tören (alay)')
    aulos(W('B07', 'danışıyor'), [('C5', .4), (('C5', 'B4'), .25), ('B4', .8)], gain=.045, vib=2, ad=None)
    aulos(W('B08', 'ağlıyor'), [('A4', .4), ('G4', .4), ('F4', .9)], gain=.04, vib=6, ad='SARAY/sahte ağıt')
    fdrum(W('B08', 'milyon'), 'dum', vel=.09, f0=82)
    fdrum(W('B08', 'milyon') + .18, 'tek', vel=.05, f0=210)
    # B09 ders: öğrenciler gülüyor (Yunan teli)
    pizz(W('B09', 'gülüyor'), 'B4', vel=.09, t60=.6)
    pizz(W('B09', 'gülüyor') + .14, 'E5', vel=.08, t60=.6)
    tel(W('B09', 'hayır'), 'E3', vel=.12, t60=3.0)
    aulos(W('B10', 'zavallı'), [('A4', .5), (('A4', 'G4'), .3), ('G4', .9)], gain=.04, vib=5, ad=None)
    pizz(W('B11', 'alayla'), 'G4', vel=.07, t60=.5)
    gergin_tel(W('B11', 'bacağından') - .05, W('B11', 'bacağından') + .9, 52.0, 53.0, p0=.2, p1=.15, v0=.06, v1=.08, ad='BACAK/anı')
    dron('E2 B2', W('B11', 'bacağından') + .2, S('C01') + .8, gain=.075, att=1.2, rel=1.5)
    tel(Se('B11') + .4, 'E4', vel=.1)


# ------------------------------------------------------------------------------- C: komplo (110-185 sn)
def c_komplo():
    """C: saray gece: Fa-Si tritone, yavaş davul nabzı; üç kapı; Seneca ekimi; idamda müzik çekilir, 'uzatıyor'da tek tel.
    C08-C10 ders odası: zorbanın tehdidi davulda, Epiktetos'un cevabı telde; 'ayırmak'ta AYIRMAK."""
    saray(S('C01') - .5, S('C05') + .5, gain=.07, ped=0, att=1.0, rel=1.5)
    isik('F4 B4', S('C01'), S('C05') + .8, gain=.025, att=2.0, rel=1.5, cutoff=2400)        # Lidya'nın tritone'u
    nabiz(S('C01') + .3, S('C05') - .3, period=1.4, vel=.1)
    epaf(W('C02', 'epaphroditos') + .1, 'çık', gain=.06)
    for k in range(3):                                                  # komplocular birer birer: üç kapı
        tok(W('C03', 'öldürülüyor') + .05 + k * .6, vel=.12 - .02 * k, f0=66)
    seneca(We('C03', 'senecaya') + .05, gain=.055)
    # C05: idam (Epiktetos'un anlatısı): neredeyse yalnız ince ped; darbe yumuşak, kılıç yok; 'uzatıyor'da tel
    isik('F4 B4', S('C05') + .3, Se('C05') + .5, gain=.016, att=1.0, rel=1.0, cutoff=2000)
    dron('F2', S('C05'), Se('C05') + .3, gain=.05, att=1.0, rel=.8, ust=.8)
    tok(W('C05', 'vuruyor'), vel=.1, f0=58)
    tel(W('C05', 'uzatıyor'), 'E4', vel=.15, t60=4.5)
    # C06-C07: 'efendine söylerim'
    saray(Se('C05') + .3, S('C08') + .3, gain=.065, ped=.02, att=1.5, rel=1.5)
    nabiz(S('C06') + .5, W('C06', 'söylerim'), period=1.5, vel=.07)
    tel(W('C06', 'söylerim'), 'E4', vel=.14)
    epaf(Se('C06') - .4, 'takılır', gain=.05, cift=False)
    aulos(W('C07', 'efendin') + .1, [('B4', 2.2)], gain=.04, pan=-.3, vib=1.5, ad='SARAY/halka söner')
    # C08-C10: ders odası, hayalî sorgu
    dron('E2 B2', S('C08') - .4, S('D01') + .5, gain=.08, att=1.2, rel=1.5)
    tok(W('C08', 'zorba'), vel=.15)
    tok(W('C09', 'zincire'), vel=.13)
    tel(W('C09', 'bacağımı'), 'E3', vel=.13, t60=3.5)
    tel(W('C09', 'irademe'), 'E4', vel=.13)
    tel(W('C09', 'zeus'), 'B4', vel=.09)
    tok(W('C10', 'hapse'), vel=.12)
    tel(W('C10', 'bedenimi'), 'E3', vel=.11, t60=3.0)
    ayir(W('C10', 'elinde'), W('C10', 'olmayanı'))
    seyrek(Se('C10') + .5, S('D01') - .3, ['B3', 'E3'], period=1.2, vel=.07)


# ------------------------------------------------------------------------------- D: Nero'nun son gecesi (187-224 sn)
def d_gece():
    """D: efendinin son görevi: EPAPHRODİTOS tam çıkar (doruk). Kaçış: davul nabzı hızlanır; 'kıyıyor'da kapı, ışık söner,
    müzik kısa susar; 'Epaphroditos'ta motif alçakta iki ses. D05 Yunan dünyasına dönüş: özgürlük, ders."""
    saray(S('D01') - .6, W('D03', 'kıyıyor') + .3, gain=.07, ped=.022, att=1.2, rel=.3)
    epaf(Se('D01') + .05, 'çık', gain=.08)
    aulos(W('D02', 'çöküyor') + .1, [('C5', .45), ('A4', .45), ('F4', 1.2)], gain=.045, vib=2, ad='SARAY/ışıklar söner')
    nabiz(W('D02', 'kaçıyor'), W('D03', 'kıyıyor') - .05, period=.62, vel=.07, f0=70)
    aulos(W('D02', 'epaphroditos') + .1, [('F4', 1.2)], gain=.035, pan=.4, vib=2, ad=None)
    # sessizlik (master_gain) 'kıyıyor' sonrası ~1 sn
    ky = W('D03', 'kıyıyor')
    saray(ky + 1.3, Se('D04') + .6, gain=.06, ped=0, att=1.0, rel=1.2)
    epaf(W('D03', 'epaphroditos'), 'iki', gain=.06, cift=False)
    tok(W('D04', 'bedelini'), vel=.12, f0=58)
    aulos(W('D04', 'bedelini') + .2, [('B3', 2.4)], gain=.035, vib=1.5, ad=None)
    # D05-D06: Yunan dünyası
    dron('E2 B2', S('D05') - .6, S('E01') + .6, gain=.08, att=1.5, rel=1.5)
    tel(W('D05', 'özgürlüğüne'), 'E4', vel=.15, t60=4.0)
    lyre(W('D05', 'söylemiyor'), 'D4', vel=.08, t60=1.2)
    lyre(W('D05', 'söylemiyor') + .25, 'E4', vel=.08, t60=1.8)
    arp(W('D06', 'felsefe') - .2, S('E01') - .3, ['E3', 'B3', 'E4', 'G4'], (0, 1, 2, 1, 3, 1), .45, vel=.08, bright=.45)


# ------------------------------------------------------------------------------- E: sürgün (225-277 sn)
def e_surgun():
    """E: Domitianus (saray, sert); 'filozof'ta tek tel; deniz (sallanan lir), topal adam; 'gülerek'te hafif çıkış (tepki).
    E06-E07 eski efendi: EPAPHRODİTOS düşer, 'öldürtüyor'da kesilir. E08 kesişme: aulos iner, lir çıkar."""
    saray(S('E01') - .4, S('E04') + .5, gain=.07, ped=.022, att=1.0, rel=1.5)
    tok(W('E01', 'mal'), vel=.16, f0=62)
    cift_aulos(W('E02', 'domitianus') + .05, [('F3', .3), ('C4', .3), ('B3', 1.1)], gain=.06, ad='SARAY/Domitianus')
    tok(W('E02', 'domitianus'), vel=.14, f0=60)
    aulos(W('E02', 'kovuyor') + .1, [('B3', .4), ('A3', .4), ('F3', 1.0)], gain=.04, vib=2, ad=None)
    tel(W('E03', 'filozof'), 'E4', vel=.16, t60=4.0)
    # E04: deniz ve topal adam
    dron('E2 B2', S('E04') - .8, S('E06') + .5, gain=.08, att=1.5, rel=1.5)
    for k in range(2):                                                   # topal: uzun-kısa
        lyre(W('E04', 'topal') + k * .34, 'E3' if k == 0 else 'B3', vel=.07, t60=1.0, damp=.6)
    t = W('E04', 'denizi')
    while t < W('E04', 'nikopolise') - .2:                                # sallanan lir (6/8)
        for dt, m, v in [(0, 'E3', 1.0), (.3, 'B3', .6), (.6, 'E4', .7), (.9, 'B3', .5)]:
            lyre(t + dt, m, vel=.065 * v * (.8 if speaking(t + dt) else 1), t60=1.6, bright=.4, pan=-.2 + .4 * (dt / .9))
        t += 1.2
    strum(W('E04', 'nikopolise'), ['E3', 'B3', 'E4'], vel=.08, t60=3.5, spread=.05)
    tel(W('E05', 'sürgüne'), 'E4', vel=.12)
    mel_lyre(W('E05', 'gülerek'), [(note(m), .13, 1) for m in ['E4', 'G4', 'A4', 'B4']], .07, pan=.15, bright=.55)
    _log(W('E05', 'gülerek'), 'TEPKİ/gülerek (lir)', [(note(m), 0, 1) for m in ['E4', 'G4', 'A4', 'B4']])
    seyrek(Se('E05') + .3, S('E06') + .3, ['B3'], period=2, vel=.07)
    # E06-E07: sıra eski efendide
    saray(W('E06', 'efendisine') - .3, W('E07', 'öldürtüyor') + .6, gain=.07, ped=.024, att=1.0, rel=.6)
    nabiz(W('E06', 'efendisine'), W('E07', 'sürgüne'), period=1.4, vel=.08)
    epaf(W('E07', 'sürgüne') - .05, 'düş', gain=.07)
    t_od = W('E07', 'öldürtüyor')
    isik('F4', t_od + .6, S('E08') + .4, gain=.012, att=.8, rel=1.0, cutoff=1800)
    tok(W('E07', 'yirmi'), vel=.08, f0=58)
    tok(W('E07', 'yedi'), vel=.07, f0=58)
    # E08: iki eski köle: biri saraydan iner, öteki sürgünden çıkar
    saray(S('E08') - .3, W('E08', 'öteki') + .4, gain=.06, ped=.02, att=1.0, rel=.8)
    aulos(W('E08', 'saraydan'), [('C5', .5), ('B4', .45), ('A4', .45), ('F4', .5), ('C4', .5), ('B3', .6)], gain=.045, vib=2,
          bord='F3', bord_g=.2, rel=.3, ad='KESİŞME/iner (aulos)')
    dron('E2 B2', W('E08', 'öteki') - .2, S('F01') + .8, gain=.085, att=1.2, rel=1.5)
    mel_lyre(W('E08', 'sürgünden'), [(note(m), d, 1) for m, d in [('E3', .3), ('B3', .3), ('E4', .3), ('G4', .3), ('B4', 1.5)]],
             .1, pan=-.1, bright=.48)
    _log(W('E08', 'sürgünden'), 'KESİŞME/çıkar (lir)', [(note(m), 0, 1) for m in ['E3', 'B3', 'E4', 'G4', 'B4']])


# ------------------------------------------------------------------------------- F: okul (278-360 sn)
def f_okul():
    """F: Nikopolis: La merkezli, AKSAK okul ritmi (topal). AYIRMAK F05-F06; kandil gecesi (F07) KANDİL ilk kez;
    bebek (F10) KANDİL ninni gibi; F12 'Sokrates'te MÜZİK YAP alıntısı."""
    dron('A2 E3', S('F01') - 1.0, S('F07') + .5, gain=.075, att=1.5, rel=1.5)
    tel(W('F01', 'ulaştı'), 'A4', vel=.11)
    aksak(W('F02', 'ders'), Se('F02') + .4, 'A3', vel=.08, tef=True, ad='AKSAK (lir, 7/8)')
    aksak(Se('F02') + .4, W('F03', 'arrianos') - .2, 'A3', vel=.06)
    tel(W('F03', 'arrianos'), 'A4', vel=.12)
    aksak(W('F03', 'tarihçi'), W('F04', 'kelimeleriyle') - .3, 'A3', vel=.055)
    tel(W('F04', 'kelimeleriyle'), 'E4', vel=.13, t60=3.5)
    ayir(W('F05', 'elimizde'), W('F05', 'değil'))
    for w, m in [('düşündüğümüz', 'A3'), ('istediğimiz', 'C4'), ('kaçındığımız', 'E4')]:
        lyre(W('F06', w), m, vel=.08, t60=3.0, damp=.5)
    for w, m in [('bedenimiz', 'F4'), ('malımız', 'D4'), ('ünümüz', 'B3')]:
        lyre(W('F06', w), m, vel=.075, t60=.25, dur=.3, damp=.95)
    ayir(W('F06', 'elimizde'), W('F06', 'değil'), vel=.1)
    # F07-F08: gece, ev, demir kandil
    dron('A2 E3', S('F07') - .3, S('F09') + 1.0, gain=.06, att=1.5, rel=1.5, ust=1.1)
    tel(S('F07') + .2, 'E4', vel=.09)
    lyre(W('F07', 'çalınıyor'), 'F3', vel=.11, t60=2.5, damp=.7)
    kandil(Se('F07') - .05, beat=.42, vel=.12)
    pizz(W('F08', 'iyiydi'), 'B4', vel=.06, t60=.5)
    pizz(W('F08', 'iyiydi') + .14, 'E5', vel=.05, t60=.5)
    lyre(W('F08', 'hırsız', 1), 'F3', vel=.09, t60=2.5, damp=.7)
    # F09: Stoacılık buradan başlar
    dron('A2 E3', S('F09') - .3, S('F10') + .6, gain=.07, att=1.2, rel=1.5)
    aksak(S('F09') + .1, W('F09', 'gücümüzün') - .2, 'A3', vel=.055)
    ayir(W('F09', 'ayırmak'), W('F09', 'ayırmak') + .38, vel=.12)
    # F10-F11: yalnız; bebek
    dron('A2 E3', S('F10') - .3, S('F12') + .6, gain=.065, att=1.5, rel=1.5)
    tel(W('F10', 'yalnız'), 'A3', vel=.11, t60=3.0)
    kandil(W('F10', 'bebeği', 1) - .1, beat=.38, vel=.1)
    seyrek(S('F11') + .3, S('F12'), ['E3', 'A3'], period=1.6, vel=.07)
    # F12: Sokrates (seri bağı)
    dron('E2 B2', S('F12') - .5, S('G02') + .5, gain=.075, att=1.5, rel=1.5)
    seyrek(S('F12') + .5, W('F12', 'sokrates') - .3, ['E3', 'B3', 'A3'], period=2.0, vel=.07)
    muzik(We('F12', 'sokrates') + .1, 'E4', beat=.42, vel=.17)


# ------------------------------------------------------------------------------- G: peki bacak? (362-471 sn)
def g_bacak():
    """G: kaynaklar: seyrek, alçak; gergin tel yalnız anı olarak (G01, G07, G12 yakınan). G11'de Sokrates: iki ses + YERİNDE.
    G12 'Köle!': aynı tel gevşek; G13 AYIRMAK; G15 BACAK çözülüşü (Mi3 Si3 Mi4)."""
    gergin_tel(W('G01', 'bacak') - .1, W('G01', 'bacak') + 1.0, 52.0, 54.0, p0=.2, p1=.12, v0=.07, v1=.1, ad='BACAK/anı')
    seyrek(S('G02') + .3, W('G03', 'kayboldu') - .3, ['E3', 'B3', 'A3', 'B3'], period=2.2, vel=.08)
    tel(W('G02', 'kelsos'), 'B3', vel=.12)
    dron('E2 B2', S('G02') - .3, S('G05') + .5, gain=.075, att=1.5, rel=1.5)
    lyre(W('G03', 'kayboldu'), 'F3', vel=.09, t60=2.5, damp=.7)
    tel(W('G03', 'kaldı'), 'E4', vel=.11)
    aulos(W('G04', 'efendisi'), [('B4', 1.8)], gain=.03, pan=-.4, vib=1.5, bord='F4', bord_g=.4, ad='SARAY/adsız efendi')
    dron('E2 B2', S('G05') - .3, S('G09') + .5, gain=.075, att=1.2, rel=1.5)
    seyrek(S('G05') + .2, W('G05', 'topal') - .3, ['E3', 'B3', 'A3'], period=2.0, vel=.07)
    aksak(W('G05', 'topal'), W('G05', 'topal') + 2.2, 'E3', e=.18, vel=.06, ad='AKSAK/topal (lir)')
    lyre(W('G06', 'hastalık'), 'F3', vel=.1, t60=2.5)
    gergin_tel(W('G07', 'işkence'), W('G07', 'işkence') + .8, 52.0, 53.0, p0=.18, p1=.14, v0=.05, v1=.06, ad='BACAK/anı')
    strum(W('G07', 'yatağı'), ['A3', 'C4', 'E4'], vel=.08, t60=3.5, spread=.06, bright=.36)
    lyre(W('G08', 'kelsosa'), 'E4', vel=.1, pan=-.6)
    lyre(W('G08', 'hastalığa'), 'A3', vel=.1, pan=.6, bright=.36)
    dron('E2 B2', S('G09') - .4, S('G11') + .5, gain=.075, att=1.2, rel=1.5)
    tel(W('G09', 'tek'), 'E4', vel=.12)
    aulos(W('G09', 'epaphroditos') + .1, [('F4', 1.6)], gain=.03, pan=.4, vib=1.5, ad='EPAPHRODİTOS/soluk')
    seyrek(S('G10') + .4, W('G10', 'söylemeden') - .3, ['B3', 'E3', 'A3'], period=2.0, vel=.07)
    tel(W('G10', 'söylemeden'), 'E4', vel=.1)
    # G11: Sokrates hapiste değildi: isteyerek kalıyordu
    dron('E2 B2', S('G11') - .4, Se('G15') + 1.5, gain=.08, att=1.5, rel=2.0)
    muzik(W('G11', 'sokratesi'), 'E4', beat=.4, vel=.12, parca=2)
    yerinde(W('G11', 'kalıyordu'), vel=.12)
    # G12: 'Bacağım sakat kaldı!' (gergin) → 'Köle!' (aynı tel, gevşek)
    gergin_tel(W('G12', 'bacağım') - .1, W('G12', 'köle') - .02, 52.0, 55.0, p0=.18, p1=.1, v0=.06, v1=.11, ad='BACAK/yakınan')
    tel(W('G12', 'köle'), 'E3', vel=.17, t60=4.5, damp=.5)
    _log(W('G12', 'köle'), 'BACAK/gevşek', [(note('E3'), 0, 1)])
    tel(W('G12', 'kızacaksın'), 'E4', vel=.12)
    ayir(W('G13', 'iradenin'), W('G13', 'engelidir'), vel=.12)
    for k in range(2):
        lyre(W('G14', 'topaldı') + k * .34, 'E3' if k == 0 else 'B3', vel=.07, t60=1.0, damp=.6)
    tel(W('G14', 'bacağıyla'), 'E3', vel=.1, t60=3.0)
    # G15: ben şunu düşünüyorum
    aulos(W('G15', 'efendi'), [('B3', 1.0)], gain=.025, pan=-.5, vib=1.5, ad=None)
    lyre(W('G15', 'hastalık'), 'A3', vel=.08, pan=.5)
    bacak_coz(W('G15', 'bacak'), W('G15', 'elinde'), W('G15', 'şeydi'), vel=.15)
    tel(W('G15', 'değildi'), 'E4', vel=.13, t60=4.5)


# ------------------------------------------------------------------------------- H: kandil (473-547 sn)
def h_kandil():
    """H: sıcak, tek çalgı (lir) ve alçak La dronu; az nota. Zalim/saray yalnız soluk bir aulos anısı.
    H07 sonrası KANDİL (açık); H08'de Seneca uzakta; bitiş ekranında KANDİL/son ve gerilimsiz bacak."""
    dron('A2 E3', Se('G15') + .4, DUR, gain=.06, att=2.5, rel=3.0, ust=1.1)
    kandil(We('H01', 'kandil') + .1, beat=.45, vel=.14)
    lyre(W('H02', 'drahmi'), 'A3', vel=.07, t60=2.5)
    pizz(W('H03', 'gülüyor'), 'B4', vel=.055, t60=.5)
    pizz(W('H03', 'gülüyor') + .15, 'E5', vel=.045, t60=.5)
    aulos(W('H04', 'zalim'), [('B4', 1.6)], gain=.025, pan=-.45, vib=1.5, bord='F4', bord_g=.45, ad='SARAY/zalim')
    lyre(W('H05', 'hastalığın'), 'A3', vel=.08, pan=.4)
    lyre(W('H05', 'hastalığın') + .25, 'E4', vel=.07, pan=.4)
    tel(W('H05', 'hayatıdır'), 'E4', vel=.12, t60=4.5)
    tel(W('H06', 'köleydi'), 'E4', vel=.09)
    aulos(W('H06', 'neronun'), [('F4', 1.2)], gain=.022, pan=.45, vib=1.5, ad=None)
    tel(W('H06', 'söylemiyor'), 'A3', vel=.09, t60=3.0)
    # H07: son soru; müzik yalnız dron. Ardından KANDİL açık.
    kandil(We('H07', 'koyarsın') + .55, beat=.36, vel=.13)
    seneca(W('H08', 'senecanın'), gain=.028, pan=.5)
    # bitiş ekranı kuyruğu
    t = Se('H08') + .4
    isik('A3 E4', t - .5, DUR, gain=.03, att=2.5, rel=4.0, cutoff=1600)
    kandil(t, beat=.62, vel=.15, son=True)
    bacak_coz(t + 7.0, t + 7.9, t + 8.8, vel=.1, ad='BACAK/çözülüş (kuyruk)')
    tel(DUR - 5.0, 'E4', vel=.1, t60=4.5)


SECTIONS = [a_kanca, b_efendi, c_komplo, d_gece, e_surgun, f_okul, g_bacak, h_kandil]


# =============================================================================== efektler (STEM=efekt → audio/efekt.wav; KIRIK=sessiz → efekt_sessiz.wav)
def kapi(t, kind='ac', vel=.3, pan=-.2):
    """Ahşap kapı (Sokrates'ten). 'ac': kısa gıcırtı (yapış-kay) + menteşe; 'kapa': kısa gıcırtı + tahta tok + sürgü."""
    fs = SR
    dur = 1.1 if kind == 'ac' else .55
    n = int(dur * fs)
    tt = np.arange(n) / fs
    rate = 30 + 26 * (.5 + .5 * np.sin(2 * np.pi * .7 * tt + 1.0)) + 5 * noise(n, None, 5, fs)
    ph = np.cumsum(rate) / fs
    imp = np.zeros(n)
    imp[np.nonzero(np.diff(np.floor(ph)) > 0)[0]] = 1.0
    imp *= rng.uniform(.5, 1.0, n)
    y = np.zeros(n)
    for f0, r in [(520, .994), (900, .992), (1500, .99), (2500, .985)]:
        w = 2 * np.pi * f0 / fs
        y += lfilter([1.0], [1, -2 * r * np.cos(w), r * r], imp) * (1 - r)
    y *= env_ar(n, fs, .1, .2)
    y /= np.abs(y).max() + 1e-9
    place(FX, y, t, gain=.35 * vel, pan=pan)
    if kind == 'kapa':
        m = int(.5 * fs)
        tm = np.arange(m) / fs
        thd = np.sin(2 * np.pi * np.cumsum(95 * (1 + .5 * np.exp(-tm / .015))) / fs) * np.exp(-tm / .08)
        thd += .6 * noise(m, 150, 1800, fs) * np.exp(-tm / .02)
        place(FX, thd * np.minimum(1, tm / .001), t + dur - .05, gain=.7 * vel, pan=pan)
        metal(t + dur + .12, f0=rng.uniform(900, 1100), vel=.06 * vel / .3, decay=.12, ratios=(1, 2.4, 3.9), click=.6, pan=pan,
              bus=FX)


def _stickslip(n, fs, rate, formants):
    ph = np.cumsum(rate) / fs
    imp = np.zeros(n)
    imp[np.nonzero(np.diff(np.floor(ph)) > 0)[0]] = 1.0
    imp *= rng.uniform(.4, 1.0, n)
    y = np.zeros(n)
    for f0, r in formants:
        w = 2 * np.pi * f0 / fs
        y += lfilter([1.0], [1, -2 * r * np.cos(w), r * r], imp) * (1 - r)
    return y / (np.abs(y).max() + 1e-9)


def gicirti(t0, t1, vel=.08, pan=.1):
    """Bükülen bacak: kumaş sürtünmesi + tahta/eklem gıcırtısı (yapış-kay), yavaş yavaş sıklaşır; t1'de kesilir. Abartısız."""
    fs = SR
    n = int((t1 - t0) * fs)
    if n <= 0:
        return
    tt = np.arange(n) / fs
    x = tt / (t1 - t0)
    rate = 4 + 22 * x ** 1.6 + 3 * noise(n, None, 3, fs)
    y = _stickslip(n, fs, np.maximum(rate, 1), [(310, .993), (640, .99), (1150, .985)])
    y = y * (.25 + .75 * x ** 1.3)
    rustle = noise(n, 900, 4200, fs, 2) * (.5 + .5 * np.tanh(2 * noise(n, None, 6, fs))) * .25 * (.3 + .7 * x)
    e = env_ar(n, fs, .6, .006)
    place(FX, (y + rustle) * e, t0, gain=vel, pan=pan)


def bogu_darbe(t, vel=.3, f0=150, f1=72, lpf=900, pan=0.0):
    """Boğuk tahta darbe: kalın tahtaya keçeyle vurulmuş gibi; tiz çatırtı yok (kemik sesi değil)."""
    n = int(.7 * SR)
    tt = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-tt / .03)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / .09)
    y += .55 * noise(n, None, 700, SR, 2) * np.exp(-tt / .018)
    y += .35 * np.sin(2 * np.pi * 46 * tt) * np.exp(-tt / .22)                 # sarsıntı
    y = lp(y * np.minimum(1, tt / .0015), lpf, SR, 2)
    place(FX, y / (np.abs(y).max() + 1e-9), t, gain=vel, pan=pan)


def catla(t, vel=.12, pan=.1):
    """Çömlek (ostrakon) çatlar: 3-5 kısa çıtırtı + kil tınısı."""
    for k, dt in enumerate(np.sort(rng.uniform(0, .09, rng.integers(3, 6)))):
        n = int(.06 * SR)
        tt = np.arange(n) / SR
        y = noise(n, 1500, 6500, SR, 2) * np.exp(-tt / .0018)
        y += .4 * np.sin(2 * np.pi * rng.uniform(1300, 2600) * tt) * np.exp(-tt / .015)
        place(FX, y * np.minimum(1, tt / .0003), t + dt, gain=vel * rng.uniform(.5, 1.0), pan=pan + rng.uniform(-.1, .1))


def kil(t, vel=.1, pan=0.0):
    """Kil parça yere/masaya değer: tık + kısa kil tınısı + küçük sekme."""
    for k, (dt, v) in enumerate([(0, 1.0), (.11, .35)]):
        n = int(.2 * SR)
        tt = np.arange(n) / SR
        y = noise(n, 1200, 6000, SR, 2) * np.exp(-tt / .0025)
        y += .45 * (np.sin(2 * np.pi * rng.uniform(900, 1300) * tt) * np.exp(-tt / .03) + .5 * np.sin(2 * np.pi * rng.uniform(2000, 2600) * tt) * np.exp(-tt / .02))
        y += .3 * np.sin(2 * np.pi * rng.uniform(180, 240) * tt) * np.exp(-tt / .025)
        place(FX, y * np.minimum(1, tt / .0004), t + dt, gain=vel * v, pan=pan)


def nal(t0, t1, vel=.1, pan0=.6, pan1=.25):
    """Uzakta atlılar: dörtnal (üç toynak + ara), toprakta boğuk; yaklaştıkça yükselir ve parlaklaşır."""
    t = t0
    while t < t1:
        x = (t - t0) / max(t1 - t0, 1e-3)
        g = vel * (.15 + .85 * x ** 1.5)
        for dt in (0, .085, .17):
            n = int(.15 * SR)
            tt = np.arange(n) / SR
            y = np.sin(2 * np.pi * np.cumsum(70 + 40 * np.exp(-tt / .01)) / SR) * np.exp(-tt / .04)
            y += .6 * noise(n, None, 400 + 1400 * x, SR, 2) * np.exp(-tt / .015)
            place(FX, y * np.minimum(1, tt / .001), t + dt + rng.normal(0, .006), gain=g * rng.uniform(.7, 1.0),
                  pan=pan0 + (pan1 - pan0) * x)
        t += .42 * rng.uniform(.96, 1.04)


def deniz(t0, t1, vel=.07):
    """Deniz ve küçük gemi: dalga kabarması (yavaş), köpük, gövdede ara ara tahta gıcırtısı."""
    fs = SRL
    n = int((t1 - t0) * fs)
    tt = np.arange(n) / fs
    sw = (.35 + .65 * (.5 + .5 * np.sin(2 * np.pi * tt / 4.3 + 1.0)) ** 2)
    sw2 = (.35 + .65 * (.5 + .5 * np.sin(2 * np.pi * tt / 3.7 + 2.5)) ** 2)
    e = env_ar(n, fs, 1.2, 1.5)
    L = noise(n, 60, 900, fs, 2) * sw + .3 * noise(n, 1500, 5500, fs, 2) * sw ** 3
    R = noise(n, 60, 900, fs, 2) * sw2 + .3 * noise(n, 1500, 5500, fs, 2) * sw2 ** 3
    place(DRONE, np.stack([L, R], 1) * e[:, None], t0, gain=vel)
    for tc in np.sort(rng.uniform(t0 + .6, t1 - 1.2, 3)):                    # gövde gıcırtısı
        m = int(.7 * SR)
        tm = np.arange(m) / SR
        rate = 9 + 10 * np.sin(np.pi * tm / .7) + 2 * noise(m, None, 4, SR)
        y = _stickslip(m, SR, np.maximum(rate, 1), [(260, .994), (540, .992), (980, .988)]) * env_ar(m, SR, .2, .3)
        place(FX, y, tc, gain=vel * .5, pan=rng.uniform(-.3, .3))


def alev(t0, t1, vel=.025, pan=-.2, citirti=False):
    """Kandil alevi: neredeyse sessiz; alçak, kıpırdayan bir hışırtı ve çok seyrek küçük çıtırtı."""
    fs = SRL
    n = int((t1 - t0) * fs)
    if n <= 0:
        return
    fl = .55 + .45 * np.tanh(1.5 * noise(n, None, 4.0, fs))
    y = noise(n, 90, 650, fs, 2) * fl * env_ar(n, fs, .8, 1.0)
    place(DRONE, y, t0, gain=vel * .25, pan=pan)      # 16 Aralık: -12 dB
    for dt in rng.uniform(0, t1 - t0, int((t1 - t0) * .5) if citirti else 0):
        m = int(.01 * SR)
        tm = np.arange(m) / SR
        place(FX, noise(m, 1500, 6000) * np.exp(-tm / .0015), t0 + dt, gain=vel * rng.uniform(.4, 1.0), pan=pan)


def kalem(t0, t1, vel=.05, pan=.25):
    """Balmumu tablete kalem (stylus): kalem'den daha alçak ve kumlu çizikler."""
    t = t0
    while t < t1:
        d = rng.uniform(.1, .35)
        n = int(d * SR)
        tt = np.arange(n) / SR
        grain = .5 + .5 * np.sin(2 * np.pi * rng.uniform(18, 35) * tt + rng.uniform(0, 6))
        y = noise(n, 1300, 5200, SR, 2) * grain * np.minimum(1, tt / .015) * np.exp(-tt / (.7 * d))
        place(FX, y, t, gain=vel * rng.uniform(.6, 1.0), pan=pan + rng.uniform(-.05, .05))
        t += d + rng.uniform(.05, .25)


def muhur(t, vel=.12):
    """Balmumuna mühür: boğuk bası + kısa ezilme."""
    bogu_darbe(t, vel=vel, f0=120, f1=80, lpf=700, pan=.1)
    n = int(.25 * SR)
    tt = np.arange(n) / SR
    place(FX, noise(n, 400, 2500, SR, 2) * np.exp(-tt / .06) * np.minimum(1, tt / .01), t + .02, gain=vel * .3, pan=.1)


def toz(t, vel=.05):
    """Rulo toza döner: yumuşak tiz hışırtı, sönerek + birkaç kum tanesi."""
    n = int(1.4 * SR)
    tt = np.arange(n) / SR
    y = noise(n, 2500, 9000, SR, 2) * np.minimum(1, tt / .15) * np.exp(-tt / .45)
    place(FX, y, t, gain=vel, pan=-.15)
    for dt in rng.uniform(.05, 1.0, 9):
        m = int(.008 * SR)
        place(FX, noise(m, 3000, 9000) * np.exp(-np.arange(m) / (.0012 * SR)), t + dt, gain=vel * .6, pan=rng.uniform(-.4, .3))


def kese(t, vel=.06):
    """Kese el değiştirir: deri hışırtısı + boğuk birkaç sikke."""
    n = int(.35 * SR)
    tt = np.arange(n) / SR
    place(FX, noise(n, 500, 3000, SR, 2) * np.sin(np.pi * np.clip(tt / .35, 0, 1)) ** 2, t, gain=vel * .6, pan=.2)
    clinks(t + .12, count=4, spread=.2, vel=vel * .5, pan=.2)


def efektler():
    """Ayrı ve hafif; hepsi sözcüğe bağlı. Kırılma: KIRIK=darbe (boğuk tahta darbe) | sessiz (yalnız susma)."""
    kr = W('A03', 'kırılıyor')
    gicirti(W('A01', 'tutmuş') + .1, kr, vel=.075)                               # bükülen bacak (P001-P003)
    if KIRIK == 'darbe':
        bogu_darbe(kr, vel=.3)                                                  # A03 kırılıyor: kesme + sarsıntı
    catla(W('A04', 'ama'), vel=.1)                                              # P004 vazo ostrakon gibi çatlar
    kil(W('A04', 'anlatmıyor') + .25, vel=.08)                                  # kırık parça düşer
    kapi(W('B06', 'alıyor'), 'ac', vel=.1, pan=.3)                              # P012 kapı açılır
    kapi(W('C02', 'komplo'), 'ac', vel=.1, pan=-.3)                             # P019
    for k in range(3):                                                          # P020 üç kapı sırayla kapanır
        kapi(W('C03', 'öldürülüyor') + k * .6 - .45, 'kapa', vel=.1 - .02 * k, pan=-.4 + .4 * k)
    bogu_darbe(W('C05', 'vuruyor'), vel=.09, f0=110, f1=60, lpf=500)           # P022 gölgede kısa hareket: yumuşak, kılıç yok
    puff(Se('C05') + .15, vel=.06)                                              # ışık söner
    nal(W('D03', 'atlıların') - 1.6, W('D03', 'kıyıyor') - .1, vel=.07)        # P030 atlılar uzakta, yaklaşır
    kapi(W('D03', 'kıyıyor'), 'kapa', vel=.16, pan=-.1)                         # kapı kapanır
    puff(W('D03', 'kıyıyor') + .7, vel=.06)                                     # ışık söner
    kapi(W('D05', 'özgürlüğüne') - .3, 'kapa', vel=.1, pan=.2)                  # P032 kapı arkasında kapanır
    muhur(W('E01', 'mal'))                                                      # P034 mühür basılır
    kapi(W('E02', 'kovuyor') - .2, 'ac', vel=.12, pan=-.2)                      # P035 kapı açılır
    deniz(W('E04', 'denizi') - 1.2, W('E04', 'nikopolise') + 1.2, vel=.06)     # P037 deniz ve gemi
    kapi(W('E07', 'öldürtüyor'), 'kapa', vel=.14, pan=.1)                       # P040 kapı kapanır
    puff(W('E07', 'öldürtüyor') + .7, vel=.05)                                  # ışık söner
    kalem(W('F01', 'ulaştı'), W('F01', 'ulaştı') + .7, vel=.05)                # P042 kalem tablete değer
    kalem(W('F03', 'yazıyor'), W('F03', 'yazıyor') + 1.3, vel=.045)            # P044 Arrianos yazar
    kalem(W('F03', 'tarihçi'), Se('F03') + .4, vel=.04)
    kalem(S('F04') + .2, W('F04', 'kelimeleriyle') + .3, vel=.035)             # P045 kalem durur
    alev(S('F07') - .3, W('F07', 'çalınıyor') + .1, vel=.03)                   # P048 demir kandil
    alev(W('F07', 'toprak'), Se('F08'), vel=.022)                              # toprak kandil
    alev(W('F10', 'yalnız') - .3, Se('F10') + .3, vel=.022)                    # P051
    page(W('F11', 'yorumcudan'), vel=.08)                                       # P052 sayfa çevrilir
    toz(W('G03', 'kayboldu'))                                                   # P056 rulo toza döner
    page(W('G06', 'sözlüğü'), vel=.07)                                          # P059 sözlük
    kil(W('G06', 'hastalık'), vel=.06, pan=.2)                                  # ostrakon ΥΠΟ ΡΕΥΜΑΤΟΣ belirir
    alev(S('G12') - .3, Se('G13') + .5, vel=.025)                               # P065-P066 kandil
    whoosh(W('G12', 'köle'), vel=.03, dur=.3, lo=200, hi=900, pan=-.2)          # alev kıpırdar
    # H: kandil boyunca süren alev yatağı KALDIRILDI (16 Aralık, yayından sonra kullanıcı: 'son 1 dakika cızırtı ve uğultu').
    # 72 sn kesintisiz 90-650 Hz gürültü + çıtırtı; anlatım bitince çıplak kalıyordu. Kandili müzikteki KANDİL motifi taşıyor.
    kese(W('H02', 'drahmi'))                                                    # P070 kese el değiştirir


# =============================================================================== mixing
def reverb_ir(fs=SR, length=4.0, pre=0.02, seed=7):
    """Stereo hall: decorrelated noise, frequency-dependent decay, soft build-up, return EQ baked in."""
    r = np.random.default_rng(seed)
    n = int(length * fs)
    t = np.arange(n) / fs
    out = np.zeros((n + int(pre * fs), 2))
    for c in range(2):
        w = r.standard_normal(n)
        acc = np.zeros(n)
        for lo, hi, t60 in [(None, 350, 3.1), (350, 1400, 2.8), (1400, 4200, 2.1), (4200, 7600, 1.3)]:
            b = lp(w, hi, fs, 4) if lo is None else bp(w, lo, hi, fs, 3)
            acc += b * np.exp(-6.9078 * t / t60)
        out[int(pre * fs):, c] = acc * (1 - np.exp(-t / 0.018))
    out = hp(out, 90, fs, 2)
    out /= np.sqrt((out ** 2).sum(0).mean() * fs / SR)     # same in-band gain at any rate
    return out


PRIORITY = {'A02': 1.15, 'A03': 1.3, 'G12': 1.25, 'G15': 1.3, 'H07': 1.35, 'H08': 1.2}   # kesin duyulması gereken cümleler


def speech_mask():
    """Smoothed 'narration present' curve on a 10 ms grid (timeline.js, refined with vo.wav).
    1.0 = normal duck; key lines (PRIORITY) duck deeper."""
    hop = 0.01
    tg = np.arange(0, DUR + 1.0, hop)
    act = np.zeros(len(tg), bool)
    weight = np.ones(len(tg))
    for c, (a, b) in CUE.items():
        on = (tg >= a - 0.06) & (tg <= b + 0.04)
        act |= on
        weight[on] = np.maximum(weight[on], PRIORITY.get(c, 1.0))
    used_vo = False
    if VO_PATH.exists():
        with wave.open(str(VO_PATH)) as w:
            vo = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768.0
            if w.getnchannels() > 1:
                vo = vo.reshape(-1, w.getnchannels()).mean(1)
        h = int(hop * SR)
        k = len(vo) // h
        rms = np.sqrt(np.mean(vo[:k * h].reshape(k, h) ** 2, 1) + 1e-12)
        db = 20 * np.log10(rms)
        on = binary_dilation(db > -48.0, np.ones(13, bool))
        act[:min(k, len(act))] |= on[:len(act)]
        used_vo = True
    act = binary_closing(act, np.ones(int(1.0 / hop), bool))   # ≤ 1 sn'lik aralarda müzik kabarmaz
    x = act * weight
    ra, rr = np.exp(-hop / 0.10), np.exp(-hop / 0.9)
    fwd = np.empty_like(x)
    bwd = np.empty_like(x)
    y = 0.0
    for i in range(len(x)):
        y = max(x[i], y * rr)
        fwd[i] = y
    y = 0.0
    for i in range(len(x) - 1, -1, -1):
        y = max(x[i], y * ra)
        bwd[i] = y
    return tg, np.maximum(fwd, bwd), used_vo


def duck_depth(freqs, scale=1.0):
    """How many dB each frequency is pulled down while narration is present."""
    pts_f = np.log2([20, 110, 220, 3800, 6500, 24000])
    pts_d = np.array([2.5, 2.5, 4.5, 4.5, 3.0, 3.0]) * scale       # Sokrates'ten: telefon bandında müzik duyulsun (9 → 4,5 dB)
    return np.interp(np.log2(np.maximum(freqs, 20)), pts_f, pts_d)


def master_eq(freqs):
    """Static master EQ applied inside the STFT: 35 Hz high-pass (removes DC) and 13.5 kHz low-pass."""
    f = np.maximum(freqs, 1e-3)
    return 1 / np.sqrt(1 + (35 / f) ** 8) / np.sqrt(1 + (f / 13500) ** 8)


def fftconv(x, h):
    """Linear convolution of a long signal with an impulse response in one multi-threaded FFT."""
    L = sfft.next_fast_len(len(x) + len(h) - 1, real=True)
    X = sfft.rfft(np.asarray(x, np.float32), L, workers=-1)
    X *= sfft.rfft(np.asarray(h, np.float32), L, workers=-1)
    return sfft.irfft(X, L, workers=-1)[:len(x)]


def spectral_duck(layers, mt, mv):
    """STFT dynamic EQ: while the narrator talks, cut the speech band (and a little of everything).
    layers: [(signal, depth_scale)]; each layer gets its own depth, the results are summed."""
    nfft = 2048
    hop = nfft // 4
    win = np.sqrt(0.5 - 0.5 * np.cos(2 * np.pi * np.arange(nfft) / nfft)).astype(np.float32)
    freqs = np.fft.rfftfreq(nfft, 1 / SR)
    n = len(layers[0][0])
    pads = [np.concatenate([np.zeros(nfft, np.float32), np.asarray(x, np.float32), np.zeros(2 * nfft, np.float32)])
            for x, _ in layers]
    views = [sliding_window_view(xp, nfft)[::hop] for xp in pads]
    depths = [duck_depth(freqs, d).astype(np.float32) for _, d in layers]
    eq = master_eq(freqs).astype(np.float32)
    nfr = len(views[0])
    out = np.zeros((nfr + 3, hop), np.float32)
    sv = np.interp((np.arange(nfr) * hop + nfft / 2 - nfft) / SR, mt, mv).astype(np.float32)
    for c0 in range(0, nfr, 8192):
        c1 = min(nfr, c0 + 8192)
        acc = 0
        for v, D in zip(views, depths):
            F = sfft.rfft(v[c0:c1] * win, axis=1, workers=-1)
            F *= np.power(np.float32(10.0), -(sv[c0:c1, None] * D[None, :]) / np.float32(20.0))
            acc = acc + F
        y = (sfft.irfft(acc * eq, nfft, axis=1, workers=-1) * win).reshape(c1 - c0, 4, hop)
        for q in range(4):
            out[c0 + q:c1 + q] += y[:, q, :]
    return out.reshape(-1)[nfft:nfft + n] * 0.5


def upsample(x, k):
    """Band-limited integer upsampling of a whole stereo track in one multi-threaded FFT."""
    n = len(x)
    L = sfft.next_fast_len(n, real=True)
    X = sfft.rfft(x, L, axis=0, workers=-1)
    Y = np.zeros((L * k // 2 + 1, x.shape[1]), X.dtype)
    Y[:len(X)] = X * k
    Y[len(X) - 1] *= 0.5
    return sfft.irfft(Y, L * k, axis=0, workers=-1)[:n * k].astype(np.float32)


def sessizlikler():
    """Bilerek sessizlikler: (düşüş başı, tam sessizlik, dönüş başı, tam dönüş).
    A03 'kırılıyor': gergin tel kopar, müzik hemen susar (~1,5 sn), A03 'köle yine konuşuyor' içinde döner.
      Efekt izinde KIRIK=darbe ise susma darbeden sonra başlar (darbe duyulsun); sessiz ise müzikle birlikte.
    D03 'kıyıyor': kapı kapanır, ışık söner: müzik ~1 sn çekilir (efekt izi kapının çınlamasını korur)."""
    kr = W('A03', 'kırılıyor')
    ky = W('D03', 'kıyıyor')
    if STEM == 'efekt':
        a = [(kr + .75, kr + 1.0, 12.85, 13.6)] if KIRIK == 'darbe' else [(kr + .02, kr + .08, 12.85, 13.6)]
        return a
    return [(kr + .02, kr + .08, 12.85, 13.6), (ky + .45, ky + .9, ky + 1.3, ky + 2.4)]


def master_gain(n):
    """Bilerek sessizlikler + bitişte son 4 sn kapanış. 5 ms ızgarada."""
    tg = np.arange(0, n / SR + 0.01, 0.005)
    g = np.ones(len(tg))
    for a, b, c, d in sessizlikler():
        g = np.minimum(g, np.interp(tg, [a, b, c, d], [1.0, 0.0, 0.0, 1.0], left=1.0, right=1.0))
    g *= np.interp(tg, [DUR - 4.0, DUR - 0.05], [1.0, 0.0], left=1.0, right=0.0) ** 2
    return tg, g


def room_tone():
    """Sessizliklerin altında zar zor duyulan boş oda (sessizlik kopukluk sanılmasın), yalnız music.wav'da."""
    out = []
    for a, b, c, d in sessizlikler():
        n = int((d - a) * SR)
        x = np.stack([noise(n, 40, 700, SR, 2), noise(n, 40, 700, SR, 2)], 1) * env_ar(n, SR, 0.6, 0.6)[:, None]
        out.append((a, (x * 10 ** (-58 / 20)).astype(np.float32)))
    return out


def limiter_gain(mix, blk=240):
    """Gentle look-ahead limiter on a 5 ms block envelope: only the biggest hits get touched."""
    nb = len(mix) // blk
    pk = np.abs(mix[:nb * blk]).max(1).reshape(nb, blk).max(1)
    env = maximum_filter1d(pk, size=5)
    thr = np.percentile(env, 99.9) * 1.15
    g = minimum_filter1d(np.minimum(1.0, thr / (env + 1e-12)), size=7)
    k = np.hanning(9)
    g = np.convolve(g, k / k.sum(), mode='same')
    tb = (np.arange(nb) + 0.5) * blk
    return np.interp(np.arange(len(mix), dtype=float), tb, g)


def mixdown():
    t = time.time()
    lap = []

    def mark(what):
        nonlocal t
        lap.append(f'{what} {time.time() - t:.1f}s')
        t = time.time()

    # lyre: wooden body + gentle top cut, one FFT convolution per channel
    body = body_ir()
    body = lp(body, 9000, SR, 2)
    for c in range(2):
        y = fftconv(LYRE.x[:, c], body).astype(np.float32)
        arr(SR, 'full')[:, c] += y
        arr(SR, 'send')[:, c] += y * np.float32(LYRE.send)
    LYRE.x = None
    mark('lyre')
    # reverb, once per rate (low-rate buses get a 16 kHz version of the same hall)
    for fs in (SR, SRL):
        ir = reverb_ir(fs)
        snd = arr(fs, 'send')
        dst = arr(fs, 'full')
        for c in range(2):
            dst[:, c] += fftconv(snd[:, c], ir[:, c]).astype(np.float32)
        del _ARR[(fs, 'send')]
    mark('reverb')
    full = arr(SR, 'full')[:N]
    hits = arr(SR, 'hits')[:N]
    lead = arr(SR, 'lead')[:N]
    full += upsample(arr(SRL, 'full'), SR // SRL)[:N]
    hits += upsample(arr(SRL, 'hits'), SR // SRL)[:N]
    del _ARR[(SRL, 'full')], _ARR[(SRL, 'hits')]
    mark('upsample')
    mt, mv, used_vo = speech_mask()
    mix = np.stack([spectral_duck([(full[:, c], 1.0), (hits[:, c], 0.8), (lead[:, c], 1.5)], mt, mv) for c in range(2)], 1)
    _ARR.clear()
    mark('duck+eq')
    tg, gg = master_gain(N)
    mix *= np.interp(np.arange(N, dtype=float) / SR, tg, gg).astype(np.float32)[:, None]
    pkf = HERE / 'music_pk.json'
    if STEM == 'ton':                       # tonlu iz music.wav ile aynı ölçekte (sınırlayıcısız; yalnız büyük vuruşlarda fark)
        sc = json.load(open(pkf))['scale']
    else:
        mix *= limiter_gain(mix).astype(np.float32)[:, None]
        sc = 10 ** (-1 / 20) / np.abs(mix).max()
        if STEM is None:
            json.dump({'scale': float(sc)}, open(pkf, 'w'))
    mix *= np.float32(sc)
    if STEM is None:
        for ra, rt in room_tone():
            i = int(ra * SR)
            m = min(len(rt), N - i)
            mix[i:i + m] += rt[:m]
    mark('master')
    print('  mix: ' + ', '.join(lap), flush=True)
    return mix, used_vo


def write_wav(path, mix):
    d = (rng.random(mix.shape, np.float32) - rng.random(mix.shape, np.float32)) / np.float32(32768.0)  # TPDF dither
    pcm = np.clip(np.round((mix + d) * 32767), -32768, 32767).astype('<i2')
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def write_notelog(path):
    with open(path, 'w', encoding='utf-8') as f:
        f.write('# Motiflerin çaldığı anlar (audio/score.py üretir; zaman = film saniyesi)\n')
        for t, name, notes in sorted(NOTELOG):
            f.write(f'{int(t // 60):02d}:{t % 60:05.2f}  {nearest_cue(t):5s} {name:34s} {notes}\n')


def main():
    out = HERE / {None: 'music.wav', 'ton': 'music_ton.wav', 'efekt': 'efekt.wav' if KIRIK == 'darbe' else 'efekt_sessiz.wav'}[STEM]
    print(f'film {DUR:.2f} s, {N} samples, {len(CUE)} sentences, STEM={STEM}', flush=True)
    for f in ([efektler] if STEM == 'efekt' else SECTIONS):
        t = time.time()
        f()
        print(f'  {f.__name__:22s} {time.time() - t:5.1f} s', flush=True)
    if MISSING:
        print('  KELİME BULUNAMADI:', ', '.join(sorted(set(MISSING))), flush=True)
    if STEM is None:
        write_notelog(HERE / 'motifler.txt')
    mix, used_vo = mixdown()
    write_wav(out, mix)
    print(f'wrote {out.relative_to(FILM)}  ({len(mix) / SR:.3f} s, speech mask from '
          f'{"timeline.js + vo.wav" if used_vo else "timeline.js"})  in {time.time() - T_START:.1f} s')


if __name__ == '__main__':
    main()
