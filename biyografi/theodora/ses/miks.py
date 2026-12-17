#!/usr/bin/env python3
"""THEODORA ilk miks: vo/vo.wav (637,15 sn, sona 6,85 sn sessizlik) + muzik.wav + efekt.wav → miks.wav (644,0 sn, 48 kHz stereo).
Konuşmanın altında kısma (anlatım zarfıyla; müzik −KISMA_M dB, efekt −KISMA_E dB), düzeyler anlatıma göre (FARK_M, FARK_E LU altı),
sonra doğrusal kazançla −14 LUFS, ileriye bakan tepe sınırlayıcı ile ≤ −1 dBTP. Ölçüm ffmpeg ebur128 (true peak).
    python3 ses/miks.py
Parametreler ses/miks_ayar.json'da."""
import json, subprocess, re
import numpy as np
from ortak import SR, N, FILM_SURE, FILM, HERE, CIKTI, oku, yaz, SESSIZ, mmss

A = json.load(open(HERE / 'miks_ayar.json'))

def olc(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(path), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]); TP = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1])
    LRA = float(re.findall(r'LRA:\s+(-?[\d.]+) LU', r)[-1]); return I, TP, LRA
def lufs_dizi(L, R, ad):
    p = CIKTI / ('_olc_%s.wav' % ad); yaz(p, L, R); I, TP, _ = olc(p); p.unlink(); return I, TP

vo = oku(FILM / 'vo' / 'vo.wav').mean(1)
v = np.zeros(N, np.float32); v[:len(vo)] = vo[:N]
from ortak import CUES as _C
for _sid, _db in A.get('VO_KAZANC', {}).items():   # cümle düzeyi düzeltmesi (16 Aralık: G05 [firmly] komşularından +3,5 dB önde; −2 dB)
    _a, _b = int((_C[_sid]['s'] - .05) * SR), int((_C[_sid]['e'] + .05) * SR); _r = int(.04 * SR); _g = np.ones(_b - _a, np.float32) * 10 ** (_db / 20)
    _g[:_r] = np.linspace(1, _g[_r], _r); _g[-_r:] = np.linspace(_g[-_r - 1], 1, _r); v[_a:_b] *= _g
    print('anlatım düzeltmesi', _sid, '%+.1f dB' % _db)
def sikistir(x, esik_db, oran, atak=.01, birak=.15, blok=480):
    """anlatıma yumuşak sıkıştırıcı (RMS, 10 ms blok): tepe/ortalama oranını düşürür ki −14 LUFS'ta sınırlayıcı az çalışsın"""
    nb = len(x) // blok; r = np.sqrt((x[:nb * blok].reshape(nb, blok) ** 2).mean(1)); d = 20 * np.log10(r + 1e-9)
    hedef = np.where(d > esik_db, (esik_db - d) * (1 - 1 / oran), 0.)
    aa, ar = np.exp(-blok / (atak * SR)), np.exp(-blok / (birak * SR)); out = np.empty(nb); y = 0.
    for i in range(nb):
        c = aa if hedef[i] < y else ar; y = c * y + (1 - c) * hedef[i]; out[i] = y
    gs = 10 ** (np.interp(np.arange(len(x)), np.arange(nb) * blok + blok / 2, out) / 20)
    return (x * gs).astype(np.float32), out.min()
v, sk_en = sikistir(v, A['SIKISTIR_ESIK'], A['SIKISTIR_ORAN'])
print('anlatım sıkıştırıcı: eşik %.0f dBFS, oran %.1f, en derin %.1f dB' % (A['SIKISTIR_ESIK'], A['SIKISTIR_ORAN'], sk_en))
mu = oku(CIKTI / 'muzik.wav'); ef = oku(CIKTI / 'efekt.wav')
mL, mR = mu[:N, 0], mu[:N, 1]; eL, eR = ef[:N, 0], ef[:N, 1]

# ── anlatım zarfı (10 ms) → kısma eğrisi: atak ~60 ms, bırakma ~450 ms ──
hop = SR // 100; m = N // hop
e = np.sqrt((v[:m * hop].reshape(m, hop) ** 2).mean(1)); e = 20 * np.log10(e + 1e-9)
konus = (e > np.percentile(e[e > -80], 30) - 6).astype(float)      # konuşma var
k = np.convolve(konus, np.ones(25), 'same') > 0                       # ±125 ms boşlukları kapat
g = np.zeros(m); a_at, a_rel = np.exp(-1 / 6), np.exp(-1 / 45); y = 0.
for i in range(m):
    x = 1.0 if k[i] else 0.0; y = (a_at if x > y else a_rel) * y + (1 - (a_at if x > y else a_rel)) * x; g[i] = y
konus_s = np.interp(np.arange(N) / SR, np.arange(m) / 100, g).astype(np.float32)

vI, _ = lufs_dizi(v, v, 'vo'); mI, _ = lufs_dizi(mL, mR, 'mu'); eI, _ = lufs_dizi(eL, eR, 'ef')
gm = 10 ** (((vI - A['FARK_M']) - mI) / 20); ge = 10 ** (((vI - A['FARK_E']) - eI) / 20)
dm = 10 ** (-A['KISMA_M'] * konus_s / 20); de = 10 ** (-A['KISMA_E'] * konus_s / 20)
# öne çıkan kalabalık bağırışları: efekt kısması kalkar, kazanç eklenir (yumuşak kenarlı pencere)
from ortak import W as Ws
ONE = [('Nika!', Ws('E09', 'nika') - .25, Ws('E09', 'yani') - .2, A['ONE_NIKA_DB']),   # v2: `yani`den önce biter (efekt.py ayrıca çeker)
       ('affet', Ws('E07', 'affet') - .25, Ws('E07', 'affet') + 1.2, A['ONE_KORO_DB']),
       ('Hypatios!', Ws('F04', 'hipatyos') - .25, Ws('F04', 'hipatyos') + 1.5, A['ONE_KORO_DB'])]
for ad, a, b, db in ONE:
    w = np.zeros(N, np.float32); ia, ib = int(a * SR), int(b * SR); w[ia:ib] = 1; k = int(.15 * SR)
    w[ia - k:ia] = np.linspace(0, 1, k); w[ib:ib + k] = np.linspace(1, 0, k)
    de = de * (1 - w) + w * 10 ** (db / 20)
print('anlatım %.1f LUFS · müzik %.1f → kazanç %+.1f dB · efekt %.1f → kazanç %+.1f dB' % (vI, mI, 20 * np.log10(gm), eI, 20 * np.log10(ge)))
L = v + mL * gm * dm + eL * ge * de; R = v + mR * gm * dm + eR * ge * de

# ── −14 LUFS doğrusal kazanç, sonra tepe sınırlayıcı ──
L0, R0 = L, R; kz = 1.0
def gercek_tepe(x, ust=4, B=1 << 17, ort=2048):
    """örnek başına 4x üst örneklenmiş tepe (FFT, örtüşmeli bloklar): sınırlayıcı gerçek tepeye bakar"""
    out = np.empty(len(x), np.float32)
    for s in range(0, len(x), B):
        a0 = max(0, s - ort); seg = x[a0:s + B + ort]; y = np.fft.irfft(np.fft.rfft(seg), ust * len(seg)) * ust
        y = np.abs(y).reshape(-1, ust).max(1); out[s:s + B] = y[s - a0:s - a0 + min(B, len(x) - s)]
    return out
def sinirla(L, R, esik_db, blok=64, bak=3, birak=.08):
    thr = 10 ** (esik_db / 20); nb = len(L) // blok + 1
    pk = np.zeros(nb); a = np.maximum(gercek_tepe(L), gercek_tepe(R)); pk[:len(a) // blok] = a[:len(a) // blok * blok].reshape(-1, blok).max(1)
    pk[-1] = a[len(a) // blok * blok:].max() if len(a) % blok else 0
    gg = np.minimum(1, thr / np.maximum(pk, 1e-9))
    gg = np.min(np.stack([np.roll(gg, s) for s in range(-bak, bak + 1)]), 0)          # ileriye bakış
    r = np.exp(-blok / (birak * SR)); out = np.empty(nb); yy = 1.
    for i in range(nb):
        yy = gg[i] if gg[i] < yy else r * yy + (1 - r) * gg[i]; out[i] = yy
    gs = np.interp(np.arange(len(L)), np.arange(nb) * blok + blok / 2, out).astype(np.float32)
    global SON_GS; SON_GS = gs
    return L * gs, R * gs, (out < .999).sum() * blok / SR, 20 * np.log10(out.min())
for tur in range(3):   # kazanç → sınırlayıcı → yeniden ölç (sınırlayıcının kaybettirdiğini geri al)
    I0, _ = lufs_dizi(L0 * kz, R0 * kz, 'on') if tur == 0 else (I1, 0)
    kz *= 10 ** ((A['HEDEF_LUFS'] - I0) / 20)
    L, R, sure_lim, en_derin = sinirla(L0 * kz, R0 * kz, A['SINIR_DB'])
    I1, _ = lufs_dizi(L, R, 'son')
    if abs(I1 - A['HEDEF_LUFS']) < .05: break
# v2: kefen sessizliklerinde dijital sıfır yok: −55 dBFS oda tonu (sözcük sonundan kesmeye; müziğin 0,3 sn sönüşüyle açılır)
oda = np.zeros((2, N), np.float32); rngo = np.random.default_rng(55)
for ad, a, b in SESSIZ:
    n = int((b - a) * SR); ia = int(a * SR)
    for c in range(2):
        X = np.fft.rfft(rngo.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR)
        X *= 1 / np.sqrt(np.maximum(f, 30)) * np.exp(-(f / 900) ** 2) * (f > 35); x = np.fft.irfft(X, n)
        x *= 10 ** (A['ODA_TONU_DB'] / 20) / np.sqrt(np.mean(x ** 2))
        e = np.minimum(1, np.arange(n) / (.25 * SR)) * np.minimum(1, (n - np.arange(n)) / (.03 * SR))
        oda[c, ia:ia + n] = x * e
L = L + oda[0]; R = R + oda[1]
yaz(CIKTI / 'miks.wav', L, R)
# denetim için miksteki izler (aynı kazanç, kısma ve sınırlayıcıyla; 24 bit): anlatım, müzik, efekt
for ad, a, b in (('iz_anlatim', v, v), ('iz_muzik', mL * gm * dm, mR * gm * dm), ('iz_efekt', eL * ge * de, eR * ge * de)):
    yaz(CIKTI / (ad + '.wav'), a * kz * SON_GS, b * kz * SON_GS, bit=24)
I, TP, LRA = olc(CIKTI / 'miks.wav')
print('miks.wav: %.2f LUFS, %.2f dBTP, LRA %.1f LU; sınırlayıcı %.1f sn çalıştı, en derin %.1f dB' % (I, TP, LRA, sure_lim, en_derin))
json.dump({'anlatim_lufs': vI, 'muzik_kazanc_db': 20 * np.log10(gm * kz), 'efekt_kazanc_db': 20 * np.log10(ge * kz), 'toplam_kazanc_db': 20 * np.log10(kz),
           'lufs': I, 'dbtp': TP, 'lra': LRA, 'sinirlayici_sn': sure_lim, 'sinirlayici_en_derin_db': en_derin},
          open(CIKTI / 'miks_olcum.json', 'w'), indent=1)
np.save(CIKTI / 'konusma_zarfi.npy', g.astype(np.float32))
