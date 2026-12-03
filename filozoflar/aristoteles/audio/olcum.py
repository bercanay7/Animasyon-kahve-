"""Müzik ölçümleri (kanal kuralı: her üretimden sonra). stanford/tools/muzik_denetim.py mantığı, bu filmin yollarıyla.
1) muzik.wav düzey eğrisi: saniye saniye RMS (tam bant ve 300 Hz üstü): medyan, "-60 dB üstü saniye".
2) Telefon bandı (300 Hz-8 kHz): miks = a·anlatım + b·müzik + c·efekt (en küçük kareler) → tonlu müzik (muzik_ton.wav)
   miksteki kazancıyla; duyulur sayılan saniye: tonlu müzik > -55 dBFS ve (konuşma yok ya da anlatımın en çok 24 dB altında).
3) 5 sn'yi aşan tonsuz aralıklar; bilerek olanlar işaretli.
    python3 audio/olcum.py        (önce score.py, STEM=ton, STEM=efekt ve mix_ffmpeg.py)"""
import json, re, wave, subprocess, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); FILM = os.path.dirname(HERE)
A = lambda p: os.path.join(FILM, p)
SR = 48000


def rd(p):
    w = wave.open(A(p)); n = w.getnframes(); ch = w.getnchannels()
    x = np.frombuffer(w.readframes(n), np.int16).astype(np.float32) / 32768
    return x.reshape(-1, ch).mean(1)


TL = open(A('timeline.js'), encoding='utf-8').read()
CUES = json.loads(re.search(r'window\.CUES = (\{.*?\});', TL, re.S).group(1))
WORDS = json.loads(re.search(r'window\.WORDS = (\[.*?\]);', TL, re.S).group(1))
S = lambda i: CUES[i]['s']; E = lambda i: CUES[i]['e']


def Wd(i, w, k='s'):
    for x in WORDS:
        if x['id'] == i and x['w'].startswith(w): return x[k]
    return S(i)


def We(i, w): return Wd(i, w, 'e')


vo, mu, mt, ef, mix = rd('vo/vo.wav'), rd('audio/muzik.wav'), rd('audio/muzik_ton.wav'), rd('audio/efekt.wav'), rd('audio/mix.wav')
n = min(map(len, [vo, mu, mt, ef, mix])); vo, mu, mt, ef, mix = vo[:n], mu[:n], mt[:n], ef[:n], mix[:n]
sec = n // SR


def db(x): return 20 * np.log10(np.sqrt(np.mean(x[:sec * SR].reshape(sec, SR) ** 2, 1)) + 1e-9)


def band(x, lo, hi=None):
    out = np.zeros_like(x); B = SR * 8
    for i in range(0, len(x), B):
        s = x[i:i + B]; F = np.fft.rfft(s); f = np.fft.rfftfreq(len(s), 1 / SR)
        F[(f < lo) | ((f > hi) if hi else False)] = 0; out[i:i + B] = np.fft.irfft(F, len(s))
    return out


fmt = lambda s: '%d:%02d' % (s // 60, s % 60)
print('== 1. muzik.wav düzey eğrisi (saniye saniye RMS)')
d_full, d_ust = db(mu), db(band(mu, 300))
print('tam bant: medyan %.1f dBFS | -60 dB üstü saniye %d/%d | -40 dB üstü %d' % (np.median(d_full), (d_full > -60).sum(), sec, (d_full > -40).sum()))
print('300 Hz üstü: medyan %.1f dBFS | -60 dB üstü saniye %d/%d' % (np.median(d_ust), (d_ust > -60).sum(), sec))
print('bölüm başı (tam bant):', ' '.join(f"{i}:{d_full[int(S(i)) + 1]:.0f}" for i in ['A01', 'B02', 'B06', 'C02', 'C07', 'D01', 'D05', 'E01', 'E06', 'E12', 'E14', 'G01', 'G05']))
d_ef = db(ef)
print('efekt.wav: -60 dB üstü saniye %d/%d (seyrek olmalı)' % ((d_ef > -60).sum(), sec))

print('\n== 2. telefon bandı (300 Hz-8 kHz), tonlu müzik miksteki kazancıyla')
X = np.stack([vo, mu, ef], 1); coef, *_ = np.linalg.lstsq(X[::7], mix[::7], rcond=None)
res = mix - X @ coef
print('kazançlar anlatım/müzik/efekt:', np.round(coef, 4), '| artık/miks dB: %.1f' % (10 * np.log10(np.mean(res ** 2) / np.mean(mix ** 2))))
M, MT, V = mu * coef[1], mt * coef[1], vo * coef[0]
dM, dMt, dV = db(band(M, 300, 8000)), db(band(MT, 300, 8000)), db(band(V, 300, 8000))
konus = np.zeros(n, bool)
for c in CUES.values(): konus[int(c['s'] * SR):int(c['e'] * SR)] = True
kz = konus[:sec * SR].reshape(sec, SR).mean(1) > .5
ESIK, FARK = -55, -24
duy = (dMt > ESIK) & (~kz | (dMt - dV > FARK))
print('tüm müzik (doku dahil): medyan %.1f dBFS' % np.median(dM))
print('TONLU müzik: medyan %.1f | konuşmada %.1f | konuşma dışı %.1f' % (np.median(dMt), np.median(dMt[kz]), np.median(dMt[~kz])))
print('konuşmada tonlu müzik − anlatım: medyan %.1f dB, en kötü %%10: %.1f' % (np.median((dMt - dV)[kz]), np.percentile((dMt - dV)[kz], 10)))
print('tonlu müziğin telefonda duyulduğu saniye: %d/%d (%%%d)' % (duy.sum(), sec, round(100 * duy.mean())))

print('\n== 3. telefonda tonlu müziğin duyulmadığı ≥5 sn aralıklar')
BILEREK = [(We('D04', 'beklemedi') - .5, S('D05') + 3.0, 'D04 beklemedi: nabız kesilir, kısa boşluk (bilerek)'),
           (S('E01') - 1.0, S('E05') + 1.0, 'E01-E04 Khalkis vadisi: ince ışık + seyrek tel (bilerek)'),
           (S('E08') - .5, E('E09') + 1.5, 'E08-E09 Politika alıntısı: soğuk, tel yok (bilerek)'),
           (We('E12', 'anlatacağız'), S('E14') + 3.0, 'E13 yarım bitiyor: sessizlik (bilerek)'),
           (len(mu) / SR - 6, len(mu) / SR + 1, 'son kapanış')]
ara = []; i = 0
while i < sec:
    if not duy[i]:
        j = i
        while j < sec and not duy[j]: j += 1
        if j - i >= 5: ara.append((i, j))
        i = j
    else: i += 1
print('%d aralık, toplam %d sn' % (len(ara), sum(b - a for a, b in ara)))
for a, b in ara:
    nt = [t for x0, x1, t in BILEREK if a < x1 and b > x0]
    cue = max((k for k in CUES if S(k) <= a + .5), key=S, default='A01')
    print('  %s–%s (%d sn) [%s] %s' % (fmt(a), fmt(b), b - a, cue, nt[0] if nt else 'BİLEREK DEĞİL'))

print('\n== 4. mix.wav')
r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', A('audio/mix.wav'), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
print('entegre %s LUFS, gerçek tepe %s dBTP, LRA %s LU' % (re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1], re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1], re.findall(r'LRA:\s+(-?[\d.]+) LU', r)[-1]))
d_mix = db(mix)
for a, b, t in BILEREK[1:4]:
    s0, s1 = int(a + 2), int(b - 2)
    print('  %s: miks düzeyi %s' % (t, ' '.join('%.0f' % v for v in d_mix[s0:s1])))
if os.environ.get('OLCUM_NPZ'):   # isteğe bağlı: eğriler bir npz'ye (depo dışı bir yol verin)
    np.savez(os.environ['OLCUM_NPZ'], d_full=d_full, d_ust=d_ust, dMt=dMt, dV=dV, kz=kz, duy=duy)
