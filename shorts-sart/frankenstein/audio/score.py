#!/usr/bin/env python3
"""İHLAL SHORTS'U · FRANKENSTEIN: bu Shorts için yazılan müzik (filmin müziği kesilip yapıştırılmadı).
Çalgılar ve motifler frankenstein/audio/score.py'nin kopyası (cam armonika, yaylı dron + telefon bandı katmanı, piyano, kontrbas; Re minör;
el motifi A4 D5 C5 A4; Fa majör arpej sıcak anlarda). Beste bu Shorts'un zamanına göre. Efektler (taş, sopa yok, sıçrama, kurşun) sentez.
Döngü: ilk saniyede müzik var (el motifi t=0'da), son 0,8 sn'de söner ve çözülmeden kalır; Shorts başa döndüğünde motif yeniden başlar.
    python3 shorts-sart/frankenstein/audio/score.py → audio/music.wav (timeline.js tools/ses.py'den)
"""
import json, re, wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent; FILM = HERE.parent
SR = 48000
rng = np.random.default_rng(61)
TL = (FILM / 'timeline.js').read_text(encoding='utf-8')
CUES = json.loads(re.search(r'window\.CUES = (\{.*?\});', TL, re.S).group(1))
WORDS = json.loads(re.search(r'window\.WORDS = (\[.*?\]);', TL, re.S).group(1))
DUR = float(re.search(r'window\.DUR\s*=\s*([\d.]+)', TL).group(1))
N = int(DUR * SR) + SR
L = np.zeros(N); Rr = np.zeros(N)
S = lambda i: CUES[i]['s']; Ee = lambda i: CUES[i]['e']
def W(i, w, n=0):
    k = 0
    for x in WORDS:
        if x['id'] == i and x['w'].startswith(w):
            if k == n: return x['s']
            k += 1
    return S(i)
NOTE = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def hz(n):
    m = re.match(r'([A-G])(b|#)?(-?\d)', n); p = NOTE[m[1]] + (-1 if m[2] == 'b' else 1 if m[2] == '#' else 0)
    return 440 * 2 ** ((p + 12 * (int(m[3]) + 1) - 69) / 12)
def put(t, sig, pan=0.0, g=1.0):
    i = int(t * SR)
    if i >= N or i + len(sig) <= 0: return
    if i < 0: sig = sig[-i:]; i = 0
    n = min(len(sig), N - i)
    L[i:i + n] += sig[:n] * g * np.sqrt(.5 * (1 - pan)); Rr[i:i + n] += sig[:n] * g * np.sqrt(.5 * (1 + pan))

def armonika(n, dur=3.0, v=.4):
    """Cam armonika: temel + zayıf 2. ve 3. kısmi, 0,12 sn yavaş giriş, hafif genlik titreşimi ve iki kolun vuruşması."""
    f = hz(n); t = np.arange(int(dur * SR)) / SR
    env = np.minimum(1, t / .14) * np.exp(-t * .55 / max(1, dur / 3)) * np.minimum(1, (dur - t) / .25)
    trem = 1 + .06 * np.sin(2 * np.pi * 5.2 * t + rng.random() * 6)
    s = np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 1.003 * t) + .18 * np.sin(2 * np.pi * 2 * f * t) + .06 * np.sin(2 * np.pi * 3.01 * f * t)
    return v * env * trem * s / 1.6
def dron(n, dur, v=.2, acik=.5):
    """Yaylı dron: testere harmonikleri, yavaş vibrato, uzun giriş ve çıkış."""
    f = hz(n); t = np.arange(int(dur * SR)) / SR; s = np.zeros_like(t)
    vib = 1 + .003 * np.sin(2 * np.pi * 4.6 * t)
    for k in range(1, 10):
        if f * k > 6000: break
        s += (1 / k) * (acik ** (k - 1)) * np.sin(2 * np.pi * f * k * vib * t + rng.random() * 6)
    env = np.minimum(1, t / 1.6) * np.minimum(1, (dur - t) / 1.8)
    return v * env * s
def piyano(n, dur=3.0, v=.35):
    f = hz(n) if isinstance(n, str) else n; t = np.arange(int(dur * SR)) / SR; s = np.zeros_like(t)
    for k in range(1, 9):
        fk = f * k * (1 + .0004 * k * k)
        if fk > 10000: break
        dec = max(.3, 1.2 + .7 * k - f / 400)    # Dorian dersi: düşük notalarda sönüm eksiye düşmesin
        s += (1 / k ** 1.4) * np.exp(-t * dec) * np.sin(2 * np.pi * fk * t)
    s *= np.minimum(1, t / .004)
    return v * s
def bas(n, v=.5, dur=2.5):
    f = hz(n); t = np.arange(int(dur * SR)) / SR
    return v * np.exp(-t * 2.2) * (np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * 2 * f * t))
def kume(t0, notes, dur=4, v=.12):   # uyumsuz armonika kümesi (dehşet)
    for i, n in enumerate(notes): put(t0 + i * .05, armonika(n, dur, v), pan=(i - len(notes) / 2) * .2)
ELM = ['A4', 'D5', 'C5', 'A4']      # el motifi
def el(t0, ara=.62, v=.32, oct=0, son=None):
    notes = ELM if not son else ELM[:-1] + [son]
    for i, n in enumerate(notes):
        nn = n[:-1] + str(int(n[-1]) + oct)
        put(t0 + i * ara, armonika(nn, 2.6 if i < 3 else 4.5, v), pan=-.15 + i * .1)
MARY = [['D3', 'F3', 'A3', 'D4'], ['Bb2', 'D3', 'F3', 'Bb3'], ['F2', 'A2', 'C3', 'F3'], ['C3', 'E3', 'G3', 'C4']]
def mary(t0, t1, ara=.34, v=.16, ak=MARY):
    t, i = t0, 0
    while t < t1:
        ch = ak[(i // 8) % len(ak)]; n = ch[[0, 1, 2, 3, 2, 1, 2, 3][i % 8]]
        put(t, piyano(n, 2.4, v * (1.15 if i % 8 == 0 else 1)), pan=.25); t += ara; i += 1
def ust(n):   # aynı nota, telefon hoparlörünün çalabildiği bölgeye (≥ 280 Hz) oktavla taşınır
    k = int(n[-1])
    while hz(n[:-1] + str(k)) < 280: k += 1
    return n[:-1] + str(k)
UST = .30    # 24 Kasım müzik denetimi: dron 70–150 Hz'deydi; telefonda (izleyicinin %48'i) uzun aralıklar müziksiz duyuluyordu
def pad(t0, t1, notes, v=.08):
    for k, n in enumerate(notes):
        put(t0, dron(n, t1 - t0, v, .45), pan=(k - 1) * .3)
        put(t0, dron(ust(n), t1 - t0, v * UST, .5), pan=-(k - 1) * .3)

# ---------------------------------------------------------------- efektler (sentez; telif yok)
def gurultu(dur, renk=0.0):
    n = int(dur * SR); x = rng.normal(0, 1, n)
    if renk:   # basit tek kutuplu alçak geçiren (renk 0..1: koyulaşır)
        y = np.zeros(n); a = renk
        for i in range(1, n): y[i] = a * y[i - 1] + (1 - a) * x[i]
        x = y / (np.abs(y).max() + 1e-9)
    return x
def tas(t, v=.35):     # taşın yere düşüşü: kısa, koyu darbe
    d = .16; tt = np.arange(int(d * SR)) / SR
    put(t, v * np.exp(-tt * 38) * (gurultu(d, .93) + .6 * np.sin(2 * np.pi * 95 * tt)), pan=-.3)
def sicrama(t, v=.4):  # suya atlayış: parlak gürültü, uzun kuyruk
    d = 1.1; tt = np.arange(int(d * SR)) / SR
    put(t, v * np.minimum(1, tt / .01) * np.exp(-tt * 4.5) * gurultu(d, .55), pan=.1)
def kursun(t, v=.9):   # tüfek: sert çatlama + gövde + uzak yankı
    d = 1.6; tt = np.arange(int(d * SR)) / SR
    c = np.exp(-tt * 60) * gurultu(d, .2) + .8 * np.exp(-tt * 9) * np.sin(2 * np.pi * 70 * tt) + .25 * np.exp(-tt * 3) * gurultu(d, .97)
    put(t, v * c / np.abs(c).max(), pan=.35)

# ---------------------------------------------------------------- P1–P2: ihlal (kaçış) · t=0'da müzik başlar
pad(0, S('D05'), ['D2', 'A2'], .10)
put(0, armonika('D5', 1.2, .18)); el(.02, ara=.42, v=.30)                 # ilk karede ses: el motifi hemen
kume(W('C04', 'kaçtı') - .05, ['C#5', 'D5', 'G#4'], 2.2, .11); put(W('C04', 'kaçtı') - .05, bas('D2', .55))
put(W('C04', 'ad'), armonika('F4', 3, .15)); put(W('C04', 'söz'), armonika('E4', 3.5, .15), pan=.3)
# ---------------------------------------------------------------- P3: köy (taş)
pad(S('D05') - .3, S('E05'), ['D2', 'Ab2'], .09)
kume(W('D05', 'çığlık'), ['F4', 'Gb4', 'C5'], 2.5, .08)
put(W('D05', 'bayıldı'), piyano('Bb3', 2.5, .2), pan=.2)
tT = W('D05', 'taşlarla')
for i in range(7): tas(tT + .2 + i * .22 + .95, .3 - i * .02)
put(tT, bas('D2', .5)); put(tT + .3, armonika('C#5', 2, .1))
# ---------------------------------------------------------------- P4: kulübe (en sıcak an kırılır)
FA = [['F3', 'A3', 'C4', 'F4'], ['Bb2', 'D3', 'F3', 'Bb3'], ['C3', 'E3', 'G3', 'C4'], ['F3', 'A3', 'C4', 'F4']]
pad(S('E05') - .4, W('E05', 'kopardı'), ['F2', 'C3'], .07)
mary(S('E05') - .3, W('E05', 'kopardı') - .1, ara=.3, v=.13, ak=FA)
put(W('E05', 'kopardı'), bas('D1', .8, 3)); kume(W('E05', 'kopardı') + .03, ['C#5', 'D5', 'G#4', 'A4'], 2.6, .1)
pad(W('E05', 'kopardı'), S('E06') + .3, ['D2', 'Eb2'], .09)
put(W('E05', 'sopayla'), armonika('Eb5', 1.2, .12))
put(W('E05', 'vurdu') + .25, bas('D1', .95, 3)); kume(W('E05', 'vurdu') + .27, ['D5', 'Eb5', 'A4'], 2.5, .12)
# ---------------------------------------------------------------- P5: elimi kaldırmadım (kıvrım)
pad(S('E06') - .3, S('E09') - .2, ['D2', 'A2'], .08)
put(W('E06', 'paramparça'), bas('A1', .45, 2)); put(W('E06', 'paramparça') + .1, armonika('G#4', 1.6, .1))
put(W('E06', 'kaldırmadım'), armonika('D4', 4, .2)); put(W('E06', 'kaldırmadım') + .25, armonika('A4', 3.5, .12), pan=.3)
# ---------------------------------------------------------------- P6: nehir (kurtarma)
pad(S('E09') - .4, S('E10'), ['F2', 'C3'], .07)
mary(S('E09') - .2, S('E10') - .1, ara=.34, v=.12, ak=FA)
put(W('E09', 'düştü') + .3, armonika('C5', 2, .12))
sicrama(W('E09', 'atladım') + .32, .36)
el(W('E09', 'uğraştım') - .5, ara=.5, v=.22, son='F4')
# ---------------------------------------------------------------- P7: kurşun
kursun(S('E10') - .17, .85)
pad(S('E10'), S('C07') - .1, ['D2', 'Eb2'], .1)
put(W('E10', 'omzuma'), armonika('C#5', 2.5, .12)); put(W('E10', 'kurşundu'), bas('D1', .5, 2.5))
# ---------------------------------------------------------------- P8: buzul (iddia)
pad(S('C07') - .4, W('C07', 'beni', 1), ['A1', 'E2', 'A2'], .09); put(S('C07'), armonika('E6', 5, .06))
el(W('C07', 'iyiydim') - .1, ara=.55, v=.22, oct=-1)
put(W('C07', 'canavara'), bas('D2', .5)); put(W('C07', 'canavara') + .05, armonika('Bb4', 2.5, .12))
# ---------------------------------------------------------------- P9: beni mutlu et · el motifi yeniden, çözülmeden (döngü)
pad(W('C07', 'beni', 1) - .3, DUR, ['D2', 'A2'], .09)
for i, n in enumerate(['A4', 'D5', 'C5', 'E5']): put(W('C07', 'beni', 1) + .1 + i * .55, armonika(n, 3 if i < 3 else 2.6, .26), pan=-.15 + i * .1)

# ---------------------------------------------------------------- yankı + anlatım altında kısma + döngü sonu
def yanki(x, sure=2.6, kuru=.62):
    n = int(sure * SR); t = np.arange(n) / SR; ir = rng.normal(0, 1, n) * np.exp(-t * 2.8) * .02; ir[0] = 0
    m = 1 << int(np.ceil(np.log2(len(x) + n)))
    return kuru * x + np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(ir, m), m)[:len(x)]
L = yanki(L); Rr = yanki(Rr)
g = np.ones(N); hop = SR // 100
for c in CUES.values():
    a, b = int((c['s'] - .15) * SR), int((c['e'] + .1) * SR); g[max(0, a):min(N, b)] = 10 ** (-5 / 20)
k = np.ones(25) / 25; gs = np.repeat(np.convolve(g[::hop], k, 'same'), hop)[:N]; gs = np.pad(gs, (0, N - len(gs)), 'edge')
L *= gs; Rr *= gs
pk = max(np.abs(L).max(), np.abs(Rr).max()); L /= pk / .8; Rr /= pk / .8
ND = int(DUR * SR); L = L[:ND]; Rr = Rr[:ND]
fade = np.minimum(1, (ND - np.arange(ND)) / (.8 * SR)); L *= fade; Rr *= fade
out = (np.clip(np.stack([L, Rr], 1), -1, 1) * 32767).astype(np.int16)
with wave.open(str(HERE / 'music.wav'), 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
sec = len(L) // SR; x = (L[:sec * SR] + Rr[:sec * SR]) / 2
rms = np.sqrt(np.mean(x.reshape(-1, SR) ** 2, 1)) + 1e-9; db = 20 * np.log10(rms)
# telefon bandı (> 300 Hz): telefon hoparlöründe müzik duyuluyor mu (24 Kasım dersi)
X = np.fft.rfft(x.reshape(-1, SR), axis=1); X[:, :300] = 0; xh = np.fft.irfft(X, SR, axis=1); dbh = 20 * np.log10(np.sqrt(np.mean(xh ** 2, 1)) + 1e-9)
print(f'music.wav {DUR:.2f} sn | medyan {np.median(db):.1f} dBFS | -60 dB üstü saniye: {(db > -60).sum()}/{len(db)}')
print('saniye saniye     :', ' '.join(f'{d:.0f}' for d in db))
print('telefon bandı >300:', ' '.join(f'{d:.0f}' for d in dbh))
print('ilk 0,5 sn düzeyi:', f"{20 * np.log10(np.sqrt(np.mean(x[:SR // 2] ** 2)) + 1e-9):.1f} dBFS")
