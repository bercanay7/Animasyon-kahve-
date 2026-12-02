"""Marcus: müzik ölçümleri (kanal kuralı: her üretimden sonra). filozoflar/seneca/audio/olcum.py'den; vo/vo.wav yoksa tahmin kipi.
1) music.wav düzey eğrisi: saniye saniye RMS (tam bant ve 300 Hz üstü): medyan, "-60 dB üstü saniye".
2) Telefon bandı (300 Hz-8 kHz): miks = a·anlatım + b·müzik + c·efekt (en küçük kareler) → tonlu müzik (music_ton.wav)
   miksteki kazancıyla; duyulur sayılan saniye: tonlu müzik > -55 dBFS ve (konuşma yok ya da anlatımın en çok 24 dB altında).
3) 5 sn'yi aşan tonsuz aralıklar; bilerek olanlar işaretli.
   vo/vo.wav yoksa: anlatımın telefon bandındaki saniye düzeyi, müziğin entegre ses yüksekliğinin GAP=13 LU üstünde sabit
   varsayılır (mix_ffmpeg.py müziği anlatımın 13 LU altına koyar); miks kazancı yerine music.wav ölçeği; mix yerine mix_onizleme.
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


VO = os.path.exists(A('vo/vo.wav'))
MIXF = 'audio/mix.wav' if VO else 'audio/mix_onizleme.wav'
mu, mt, ef, mix = rd('audio/music.wav'), rd('audio/music_ton.wav'), rd('audio/efekt.wav'), rd(MIXF)
vo = rd('vo/vo.wav') if VO else np.zeros_like(mu)
n = min(map(len, [vo, mu, mt, ef, mix])); vo, mu, mt, ef, mix = vo[:n], mu[:n], mt[:n], ef[:n], mix[:n]
if not VO:
    print('!! vo/vo.wav yok: telefon bandı bölümü TAHMİN (anlatım saniye düzeyi = müzik LUFS + 13 - 2, sabit); timeline.js GEÇİCİ\n')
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
BOLUM = [('A', 'Kanca', 0.0), ('B', 'Çocuk', S('B01')), ('C', 'Ordugâh', S('C01')), ('D', 'İhanet', S('D01')),
         ('E', 'Bedel', S('E01')), ('F', 'Güneş', S('F01')), ('G', 'Defter', S('G01')), ('-', 'kuyruk', E('G12'))]
print('bölüm bölüm (music.wav, saniye RMS; tam bant medyan | 300 Hz üstü medyan | -60 dB üstü saniye):')
for k, (b, ad, t0) in enumerate(BOLUM):
    t1 = BOLUM[k + 1][2] if k + 1 < len(BOLUM) else sec
    a0, a1 = int(t0), int(t1)
    print('  %s %-9s %s–%s  %6.1f | %6.1f | %3d/%d' % (b, ad, fmt(a0), fmt(a1), np.median(d_full[a0:a1]), np.median(d_ust[a0:a1]),
                                                    (d_full[a0:a1] > -60).sum(), a1 - a0))
f0, f1 = int(S('E02')), int(E('E03')) + 1
print('  Cassius ve baş E02–E03 %s–%s: medyan %.1f dBFS, -60 üstü %d/%d (sessizliğe yakın: yalnız ince dron)' % (fmt(f0), fmt(f1), np.median(d_full[f0:f1]), (d_full[f0:f1] > -60).sum(), f1 - f0))
h0, h1 = int(S('G11')), int(E('G11')) + 1
print('  son soru G11 %s–%s: medyan %.1f dBFS (temiz: müzik -12 dB kısılı)' % (fmt(h0), fmt(h1), np.median(d_full[h0:h1])))
# F08 'batıyorum' sonrası yarım saniye sessizlik: 50 ms çözünürlükte
bz = [x for x in WORDS if x['id'] == 'F08' and x['w'].startswith('batıyorum')]
tb = bz[0]['e'] if bz else E('F08')
seg = mu[int((tb - .2) * SR):int((tb + 1.2) * SR)]
k = len(seg) // (SR // 20)
d50 = 20 * np.log10(np.sqrt(np.mean(seg[:k * (SR // 20)].reshape(k, -1) ** 2, 1)) + 1e-9)
print('  F08 sonrası sessizlik (%s, 50 ms dilimler, -60 dB altı): %d dilim = %.2f sn' % (fmt(tb), (d50 < -60).sum(), (d50 < -60).sum() / 20))
# en sessiz 10 sn'lik aralıklar (müzik)
w10 = np.convolve(10 ** (d_full / 10), np.ones(10) / 10, 'valid')
order = np.argsort(w10); shown = []
for i in order:
    if all(abs(i - j) >= 10 for j in shown): shown.append(i)
    if len(shown) == 5: break
print('  en sessiz 10 sn aralıklar: ' + ', '.join('%s–%s %.1f dB' % (fmt(i), fmt(i + 10), 10 * np.log10(w10[i])) for i in sorted(shown)))
d_ef = db(ef)
print('efekt.wav: -60 dB üstü saniye %d/%d (seyrek olmalı)' % ((d_ef > -60).sum(), sec))

print('\n== 2. telefon bandı (300 Hz-8 kHz), tonlu müzik miksteki kazancıyla')
if VO:
    X = np.stack([vo, mu, ef], 1); coef, *_ = np.linalg.lstsq(X[::7], mix[::7], rcond=None)
    res = mix - X @ coef
    print('kazançlar anlatım/müzik/efekt:', np.round(coef, 4), '| artık/miks dB: %.1f' % (10 * np.log10(np.mean(res ** 2) / np.mean(mix ** 2))))
    M, MT, V = mu * coef[1], mt * coef[1], vo * coef[0]
    dM, dMt, dV = db(band(M, 300, 8000)), db(band(MT, 300, 8000)), db(band(V, 300, 8000))
else:
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', A('audio/music.wav'), '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    mi = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
    M, MT = mu, mt
    dM, dMt = db(band(M, 300, 8000)), db(band(MT, 300, 8000))
    dV = np.full(sec, mi + 11.0)   # konuşmalı saniyenin RMS'i entegre LUFS'un ~2 dB altında (aralar)
    V = None
    print('music.wav ölçeği; music.wav %.1f LUFS → varsayılan anlatım saniye düzeyi %.1f dBFS (telefon bandı; LUFS+13-2)' % (mi, mi + 11))
    ESIK0 = -55 + (mi + 13 - (-14))   # miks ölçeğindeki -55 eşiği music.wav ölçeğine
konus = np.zeros(n, bool)
for c in CUES.values(): konus[int(c['s'] * SR):int(c['e'] * SR)] = True
kz = konus[:sec * SR].reshape(sec, SR).mean(1) > .5
ESIK, FARK = (-55, -24) if VO else (ESIK0, -24)
duy = (dMt > ESIK) & (~kz | (dMt - dV > FARK))
print('tüm müzik (doku dahil): medyan %.1f dBFS' % np.median(dM))
print('TONLU müzik: medyan %.1f | konuşmada %.1f | konuşma dışı %.1f' % (np.median(dMt), np.median(dMt[kz]), np.median(dMt[~kz])))
print('konuşmada tonlu müzik − anlatım: medyan %.1f dB, en kötü %%10: %.1f' % (np.median((dMt - dV)[kz]), np.percentile((dMt - dV)[kz], 10)))
print('kısma denetimi (music.wav tam bant, saniye RMS): konuşmada medyan %.1f dBFS | aralarda (konuşmasız saniyeler) %.1f dBFS | fark %.1f dB'
      % (np.median(d_full[kz]), np.median(d_full[~kz]), np.median(d_full[~kz]) - np.median(d_full[kz])))
print('kısma denetimi (music.wav 300 Hz üstü): konuşmada medyan %.1f dBFS | aralarda %.1f dBFS | fark %.1f dB  (konuşmasız saniye: %d)'
      % (np.median(d_ust[kz]), np.median(d_ust[~kz]), np.median(d_ust[~kz]) - np.median(d_ust[kz]), (~kz).sum()))
if VO: print('konuşmada müzik (miksteki kazancıyla, tam bant) − anlatım: medyan %.1f dB' % np.median((db(M) - db(V))[kz]))
print('tonlu müziğin telefonda duyulduğu saniye: %d/%d (%%%d)' % (duy.sum(), sec, round(100 * duy.mean())))

print('\n== 3. telefonda tonlu müziğin duyulmadığı ≥5 sn aralıklar')
BILEREK = [(S('E02') - 1.0, S('E04') + .5, 'E02-E03 Cassius ve baş: sessizliğe yakın, yalnız ince dron (bilerek)'),
           (E('F08') - 1.0, S('F09') + 1.0, 'F08 sonrası yarım saniye sessizlik (bilerek)'),
           (S('G03') - .5, E('G03') + 1.5, 'G03 "yine sessizlik": yalnız alçak dron (bilerek)'),
           (S('G11') - 1.5, E('G11') + 1.5, 'G11 son soru temiz (bilerek)'),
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

print('\n== 4. %s' % MIXF)
r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', A(MIXF), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
print('entegre %s LUFS, gerçek tepe %s dBTP, LRA %s LU' % (re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1], re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1], re.findall(r'LRA:\s+(-?[\d.]+) LU', r)[-1]))
d_mix = db(mix)
for a, b, t in [BILEREK[0], BILEREK[3]]:
    s0, s1 = int(a + 2), int(b - 2)
    print('  %s: miks düzeyi %s' % (t, ' '.join('%.0f' % v for v in d_mix[s0:s1])))
if os.environ.get('OLCUM_NPZ'):   # isteğe bağlı: eğriler bir npz'ye (depo dışı bir yol verin)
    np.savez(os.environ['OLCUM_NPZ'], d_full=d_full, d_ust=d_ust, dMt=dMt, dV=dV, kz=kz, duy=duy)
