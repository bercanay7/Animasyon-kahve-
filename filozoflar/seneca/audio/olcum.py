"""Müzik ölçümleri (kanal kuralı: her üretimden sonra). filozoflar/sokrates/audio/olcum.py'den; bölüm özeti ve kısma denetimi eklendi.
1) music.wav düzey eğrisi: saniye saniye RMS (tam bant ve 300 Hz üstü): medyan, "-60 dB üstü saniye".
2) Telefon bandı (300 Hz-8 kHz): miks = a·anlatım + b·müzik + c·efekt (en küçük kareler) → tonlu müzik (music_ton.wav)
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


def Wd(i, w):
    for x in WORDS:
        if x['id'] == i and x['w'].startswith(w): return x['s']
    return S(i)


vo, mu, mt, ef, mix = rd('vo/vo.wav'), rd('audio/music.wav'), rd('audio/music_ton.wav'), rd('audio/efekt.wav'), rd('audio/mix.wav')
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
print('== 1. music.wav düzey eğrisi (saniye saniye RMS)')
d_full, d_ust = db(mu), db(band(mu, 300))
print('tam bant: medyan %.1f dBFS | -60 dB üstü saniye %d/%d | -40 dB üstü %d' % (np.median(d_full), (d_full > -60).sum(), sec, (d_full > -40).sum()))
print('300 Hz üstü: medyan %.1f dBFS | -60 dB üstü saniye %d/%d' % (np.median(d_ust), (d_ust > -60).sum(), sec))
BOLUM = [('A', 'Kanca', 0.0), ('B', 'Hoca', S('B01')), ('C', 'Ayna', S('C01')), ('D', 'Servet', S('D01')),
         ('E', 'Gitmek', S('E01')), ('F', 'Son gece', S('F01')), ('G', 'Paulina', S('G01')), ('H', 'Görüntü', S('H01'))]
print('bölüm bölüm (music.wav, saniye RMS; tam bant medyan | 300 Hz üstü medyan | -60 dB üstü saniye):')
for k, (b, ad, t0) in enumerate(BOLUM):
    t1 = BOLUM[k + 1][2] if k + 1 < len(BOLUM) else sec
    a0, a1 = int(t0), int(t1)
    print('  %s %-9s %s–%s  %6.1f | %6.1f | %3d/%d' % (b, ad, fmt(a0), fmt(a1), np.median(d_full[a0:a1]), np.median(d_ust[a0:a1]),
                                                    (d_full[a0:a1] > -60).sum(), a1 - a0))
f0, f1 = int(S('F10')), int(E('F18')) + 1
print('  ölüm gecesi F10–F18 %s–%s: medyan %.1f dBFS, -60 üstü %d/%d (neredeyse sessiz, bilerek)' % (fmt(f0), fmt(f1), np.median(d_full[f0:f1]), (d_full[f0:f1] > -60).sum(), f1 - f0))
h0, h1 = int(S('H07')), int(E('H07')) + 1
print('  son soru H07 %s–%s: medyan %.1f dBFS (temiz: müzik -12 dB kısılı)' % (fmt(h0), fmt(h1), np.median(d_full[h0:h1])))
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
print('kısma denetimi (music.wav tam bant, saniye RMS): konuşmada medyan %.1f dBFS | aralarda (konuşmasız saniyeler) %.1f dBFS | fark %.1f dB'
      % (np.median(d_full[kz]), np.median(d_full[~kz]), np.median(d_full[~kz]) - np.median(d_full[kz])))
print('kısma denetimi (music.wav 300 Hz üstü): konuşmada medyan %.1f dBFS | aralarda %.1f dBFS | fark %.1f dB  (konuşmasız saniye: %d)'
      % (np.median(d_ust[kz]), np.median(d_ust[~kz]), np.median(d_ust[~kz]) - np.median(d_ust[kz]), (~kz).sum()))
print('konuşmada müzik (miksteki kazancıyla, tam bant) − anlatım: medyan %.1f dB' % np.median((db(M) - db(V))[kz]))
print('tonlu müziğin telefonda duyulduğu saniye: %d/%d (%%%d)' % (duy.sum(), sec, round(100 * duy.mean())))

print('\n== 3. telefonda tonlu müziğin duyulmadığı ≥5 sn aralıklar')
BILEREK = [(S('C05') - 1.0, S('C06') + 1.0, 'C05 annenin ölümü: yalnız alçak dron (bilerek)'),
           (S('F10') - 1.5, S('F19') + 2.0, 'F10-F18 ölüm gecesi neredeyse sessiz: iplik + buhar (bilerek)'),
           (S('H07') - 1.5, E('H07') + 1.5, 'H07 son soru temiz (bilerek)'),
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
for a, b, t in BILEREK[1:3]:
    s0, s1 = int(a + 2), int(b - 2)
    print('  %s: miks düzeyi %s' % (t, ' '.join('%.0f' % v for v in d_mix[s0:s1])))
if os.environ.get('OLCUM_NPZ'):   # isteğe bağlı: eğriler bir npz'ye (depo dışı bir yol verin)
    np.savez(os.environ['OLCUM_NPZ'], d_full=d_full, d_ust=d_ust, dMt=dMt, dV=dV, kz=kz, duy=duy)
