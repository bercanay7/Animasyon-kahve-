"""Müzik ölçümleri (kanal kuralı: her üretimden sonra). stanford/tools/muzik_denetim.py ve aristoteles/audio/olcum.py
mantığı, bu filmin yollarıyla.
1) muzik.wav düzey eğrisi: saniye saniye RMS (tam bant ve 300 Hz üstü): medyan, "-60 dB üstü saniye".
2) Telefon bandı (300 Hz-8 kHz): tonlu müzik (muzik_ton.wav) miksteki kazancıyla.
   vo/vo.wav ve audio/mix.wav varsa kazanç en küçük karelerle ölçülür (miks = a·anlatım + b·müzik + c·efekt) ve duyulur
   saniye: tonlu müzik > -55 dBFS ve (konuşma yok ya da anlatımın en çok 24 dB altında).
   Yoksa (anlatım henüz gelmedi) müzik kazancı Aristoteles miksinden TAHMİN edilir (0,26 = -11,7 dB) ve yalnız
   -55 dBFS eşiği uygulanır; anlatımla karşılaştırma yapılamaz.
3) 4 sn'yi aşan tonsuz aralıklar (telefonda müziksiz); bilerek olanlar işaretli.
    python3 audio/olcum.py > audio/olcum.txt     (önce score.py, STEM=ton, STEM=efekt; varsa mix_ffmpeg.py)"""
import json, re, wave, subprocess, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); FILM = os.path.dirname(HERE)
A = lambda p: os.path.join(FILM, p)
SR = 48000
MUZIK_KAZANC_TAHMIN = 0.26     # Aristoteles mix.wav'ında ölçülen müzik kazancı (anlatım yokken tahmin)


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


VAR_VO = os.path.exists(A('vo/vo.wav')) and os.path.exists(A('audio/mix.wav'))
mu, mt, ef = rd('audio/muzik.wav'), rd('audio/muzik_ton.wav'), rd('audio/efekt.wav')
if VAR_VO:
    vo, mix = rd('vo/vo.wav'), rd('audio/mix.wav')
    n = min(map(len, [vo, mu, mt, ef, mix])); vo, mix = vo[:n], mix[:n]
else:
    n = min(map(len, [mu, mt, ef]))
mu, mt, ef = mu[:n], mt[:n], ef[:n]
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
BOL = ['A01', 'B01', 'B02', 'C01', 'C05', 'D01', 'D04', 'E01', 'E03', 'F01', 'F05', 'G01', 'G03', 'H02', 'I01', 'J02', 'J04']
print('bölüm başı (tam bant):', ' '.join(f"{i}:{d_full[min(int(S(i)) + 1, sec - 1)]:.0f}" for i in BOL))
print('saniye saniye tam bant (10 sn satır):')
for s0 in range(0, sec, 10):
    print('  %s  %s' % (fmt(s0), ' '.join('%4.0f' % v for v in d_full[s0:s0 + 10])))
d_ef = db(ef)
print('efekt.wav: -60 dB üstü saniye %d/%d (seyrek olmalı)' % ((d_ef > -60).sum(), sec))

print('\n== 2. telefon bandı (300 Hz-8 kHz), tonlu müzik miksteki kazancıyla')
konus = np.zeros(n, bool)
for c in CUES.values(): konus[int(c['s'] * SR):int(c['e'] * SR)] = True
kz = konus[:sec * SR].reshape(sec, SR).mean(1) > .5
ESIK, FARK = -55, -24
if VAR_VO:
    X = np.stack([vo, mu, ef], 1); coef, *_ = np.linalg.lstsq(X[::7], mix[::7], rcond=None)
    res = mix - X @ coef
    print('kazançlar anlatım/müzik/efekt:', np.round(coef, 4), '| artık/miks dB: %.1f' % (10 * np.log10(np.mean(res ** 2) / np.mean(mix ** 2))))
    gm = coef[1]
else:
    gm = MUZIK_KAZANC_TAHMIN
    print('ANLATIM YOK (vo/vo.wav, audio/mix.wav): müzik kazancı tahmini %.2f (%.1f dB, Aristoteles miksi); '
          'anlatımla karşılaştırma yapılmadı' % (gm, 20 * np.log10(gm)))
M_, MT = mu * gm, mt * gm
dM, dMt = db(band(M_, 300, 8000)), db(band(MT, 300, 8000))
print('tüm müzik (doku dahil): medyan %.1f dBFS' % np.median(dM))
print('TONLU müzik: medyan %.1f | konuşmada %.1f | konuşma dışı %.1f' % (np.median(dMt), np.median(dMt[kz]), np.median(dMt[~kz])))
if VAR_VO:
    dV = db(band(vo * coef[0], 300, 8000))
    print('konuşmada tonlu müzik − anlatım: medyan %.1f dB, en kötü %%10: %.1f' % (np.median((dMt - dV)[kz]), np.percentile((dMt - dV)[kz], 10)))
    duy = (dMt > ESIK) & (~kz | (dMt - dV > FARK))
else:
    duy = dMt > ESIK
print('tonlu müziğin telefonda duyulduğu saniye: %d/%d (%%%d)' % (duy.sum(), sec, round(100 * duy.mean())))

print('\n== 3. telefonda tonlu müziğin duyulmadığı, 4 sn\'yi aşan aralıklar')
BILEREK = [(Wd('C04', 'altmış') - 1.0, S('C05') + 2.0, 'C04 "altmış bir milyar": müzik çekilir (bilerek)'),
           (Wd('F02', 'patlama') - 1.0, Wd('F02', 'olması') + 2.0, 'F02 patlama: müzik susar, efektte uğultu + çınlama (bilerek)'),
           (Wd('G02', 'öldü') - 1.0, S('G03') + 4.0, 'G02 "öldü": sessizlik (bilerek)'),
           (n / SR - 9, n / SR + 1, 'son 9 sn yavaş sönüş (bilerek)')]
ara = []; i = 0
while i < sec:
    if not duy[i]:
        j = i
        while j < sec and not duy[j]: j += 1
        if j - i > 4: ara.append((i, j))
        i = j
    else: i += 1
print('%d aralık, toplam %d sn' % (len(ara), sum(b - a for a, b in ara)))
for a, b in ara:
    nt = [t for x0, x1, t in BILEREK if a < x1 and b > x0]
    cue = max((k for k in CUES if S(k) <= a + .5), key=S, default='A01')
    print('  %s–%s (%d sn) [%s] %s' % (fmt(a), fmt(b), b - a, cue, nt[0] if nt else 'BİLEREK DEĞİL'))
print('bilerek sessizlikler (tam bant muzik.wav, saniye saniye):')
for a, b, t in BILEREK[:3]:
    s0, s1 = int(a), int(b) + 1
    print('  %s %s: %s' % (fmt(s0), t, ' '.join('%.0f' % v for v in d_full[s0:s1])))

print('\n== 4. mix.wav')
if VAR_VO:
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', A('audio/mix.wav'), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    print('entegre %s LUFS, gerçek tepe %s dBTP, LRA %s LU' % (re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1], re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1], re.findall(r'LRA:\s+(-?[\d.]+) LU', r)[-1]))
else:
    print('YAPILMADI: vo/vo.wav yok (seslendirme henüz yapılmadı). Anlatım gelince: build_vo → timeline.js → score.py (3 iz) → mix_ffmpeg.py → olcum.py')
for p in ['audio/muzik.wav', 'audio/efekt.wav']:
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', A(p), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    print('%s: %s LUFS, gerçek tepe %s dBTP' % (p, re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1], re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1]))
if os.environ.get('OLCUM_NPZ'):   # isteğe bağlı: eğriler bir npz'ye (depo dışı bir yol verin)
    np.savez(os.environ['OLCUM_NPZ'], d_full=d_full, d_ust=d_ust, dMt=dMt, kz=kz, duy=duy)
