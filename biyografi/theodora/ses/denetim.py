#!/usr/bin/env python3
"""THEODORA ses denetimi (miks.py'den sonra):
1) müzik düzey eğrisi: saniye saniye, medyan, "−60 dB üstü saniye"; bölüm bölüm (cekim.md bölümleri, film.json zamanları)
2) taşıyıcı noktalar: müzik / efekt / miks düzeyi pencere pencere (sessizlikler −60 dB altında mı?)
3) telefon bandı (300 Hz–8 kHz; stanford/tools/muzik_denetim.py ölçütü): tonlu müzik duyuluyor mu, ≥5 sn duyulmayan aralıklar
    python3 ses/denetim.py  → ekrana ve $SES_CIKTI/denetim.json"""
import json, re
import numpy as np
from ortak import SR, N, FILM, CIKTI, PLAN, P, Pson, W, E, S, oku, saniye_db, SESSIZ, mmss

mu_ham = oku(CIKTI / 'muzik.wav').mean(1)
v = oku(CIKTI / 'iz_anlatim.wav')[:, 0]; mu = oku(CIKTI / 'iz_muzik.wav').mean(1); ef = oku(CIKTI / 'iz_efekt.wav').mean(1)
mx = oku(CIKTI / 'miks.wav').mean(1)
sec = N // SR
R = {}

# ── 1) düzey eğrisi ──
dh = saniye_db(mu_ham); dm = saniye_db(mu)
print('MÜZİK (muzik.wav, ham): medyan %.1f dBFS, −60 dB üstü %d / %d sn' % (np.median(dh), (dh > -60).sum(), sec))
print('MÜZİK (miksteki hali): medyan %.1f dBFS, −60 dB üstü %d / %d sn' % (np.median(dm), (dm > -60).sum(), sec))
R['muzik_ham'] = {'medyan': float(np.median(dh)), 'ust60': int((dh > -60).sum()), 'sn': sec}
R['muzik_miks'] = {'medyan': float(np.median(dm)), 'ust60': int((dm > -60).sum())}
bolum = {}; cur = None
for l in open(FILM / 'cekim.md', encoding='utf-8'):
    m = re.match(r'### ([A-L])\. (.+?) \(', l)
    if m: cur = m.group(1) + ' ' + m.group(2)
    m = re.match(r'\| (P\d+[ab]?) \|', l)
    if m and cur: bolum.setdefault(cur, []).append(m.group(1))
print('\nbölüm bölüm (ham müzik):')
R['bolumler'] = []
for ad, pl in bolum.items():
    ids = [p for p in pl if p in PLAN]; a = min(P(p) for p in ids); b = max(Pson(p) for p in ids)
    if ad.startswith('L'): b = N / SR
    s = dh[int(a):int(np.ceil(b))]
    print('  %-28s %s–%s  medyan %6.1f dBFS  −60 üstü %3d / %3d sn' % (ad, mmss(a), mmss(b), np.median(s), (s > -60).sum(), len(s)))
    R['bolumler'].append({'bolum': ad, 'bas': a, 'son': b, 'medyan': float(np.median(s)), 'ust60': int((s > -60).sum()), 'sn': len(s)})

# ── 2) taşıyıcı noktalar ──
def d(x, a, b):
    seg = x[int(a * SR):int(b * SR)]; return 20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-12), 20 * np.log10(np.abs(seg).max() + 1e-12)
NOK = [
    ('P001 alev, müzik yok', 0, P('P002')),
    ('P003 `kadın` öncesi (müzik yok)', P('P003'), W('A04', 'kadın')),
    ('P003 `kadın` sonrası 2 sn (alçak tel)', W('A04', 'kadın') + .3, W('A04', 'kadın') + 2.3),
    ('P008 `gemiye` → P009 (müzik kesik)', W('A09', 'gemiye') + .15, P('P009')),
    ('P009 ana tema, ilk 4 sn', P('P009') + .3, P('P009') + 4.3),
    ('P045 müzik kesik', P('P045') + .05, P('P046')),
    ('P055 → Nika! öncesi', W('E09', 'nika') - 1.5, W('E09', 'nika') - .1),
    ('P056 Nika! korosu (efekt)', W('E09', 'nika') - .1, W('E09', 'nika') + 1.1),
    ('P056 sonrası müzik girer, 2 sn', W('E09', 'yen', son=True) + .3, W('E09', 'yen', son=True) + 2.3),
]
NOK += [('NİKA! kuyruğu 229,4–230,8 (efekt / anlatım)', 229.4, 230.8),
        ('`yani yen` üstü (efekt / anlatım)', W('E09', 'yani'), W('E09', 'yen', son=True)),
        ('`yani`den 0,3 sn sonra → +1 sn (kuyruk)', W('E09', 'yani') + .3, W('E09', 'yani') + 1.3)]
for ad, a, b in SESSIZ:
    NOK.append((ad + ' sözcük sonu → +0,3 sn (müziğin sönüşü)', a + .005, a + .3))
    NOK.append((ad + ' sönüşten kesmeye (%s–%s): oda tonu' % (mmss(a + .35), mmss(b)), a + .35, b - .01))
    NOK.append((ad + ' sözcük sonu + 1,25 sn (%s–%s)' % (mmss(a), mmss(a + 1.25)), a + .005, a + 1.25))
NOK += [('P096 tunç kapı 6:42,3–6:44,2', P('P095:1'), P('P095:1') + 1.9),
        ('6:43–6:48 köprü (müzik)', 403.0, 408.0),
        ('5:08–5:19 duvar arkası uğultu', 308.0, 319.0)]
NOK += [
    ('P087 kesmesi derin vuruş, ilk 1 sn', P('P087'), P('P087') + 1),
    ('P104 uğultu kesildikten sonra (müzik)', P('P104') + .1, P('P105')),
    ('P112 tema yeniden, ilk 4 sn', P('P112') + .2, P('P112') + 4.2),
    ('P143 kesmesi yumuşak vuruş, ilk 1 sn', P('P143'), P('P143') + 1),
    ('P147 tema son kez, ilk 4 sn', P('P147') + .2, P('P147') + 4.2),
    ('bitiş beklemesi 631,63–643,0', 631.63, 643.0),
    ('son saniye 643,0–644,0 (kararma)', 643.0, 644.0),
    ('son 0,1 sn', 643.9, 644.0),
]
print('\ntaşıyıcı noktalar (RMS / tepe, dBFS; miksteki izler):')
print('  %-58s %15s %15s %15s %15s' % ('', 'müzik', 'efekt', 'anlatım', 'MİKS'))
R['noktalar'] = []
for ad, a, b in NOK:
    r = [d(x, a, b) for x in (mu, ef, v, mx)]
    print('  %-58s' % ad + ''.join('%7.1f /%6.1f ' % x for x in r))
    R['noktalar'].append({'ad': ad, 'bas': a, 'son': b, 'muzik': r[0], 'efekt': r[1], 'anlatim': r[2], 'miks': r[3]})

# ── 3) telefon bandı ──
def tel(x, lo=300, hi=8000):
    out = np.zeros_like(x); B = SR * 8
    for i in range(0, len(x), B):
        s = x[i:i + B]; F = np.fft.rfft(s); f = np.fft.rfftfreq(len(s), 1 / SR); F[(f < lo) | (f > hi)] = 0; out[i:i + B] = np.fft.irfft(F, len(s))
    return out
tM, tV = saniye_db(tel(mu)), saniye_db(tel(v))
g = np.load(CIKTI / 'konusma_zarfi.npy'); kz = np.array([g[i * 100:(i + 1) * 100].mean() > .5 for i in range(sec)])
ESIK, FARK = -55, -24
duy = (tM > ESIK) & (~kz | (tM - tV > FARK))
print('\ntelefon bandı: müzik medyan %.1f dBFS | konuşmada %.1f | konuşma dışı %.1f' % (np.median(tM), np.median(tM[kz]), np.median(tM[~kz])))
print('konuşmada müzik − anlatım: medyan %.1f dB, en kötü %%10: %.1f dB' % (np.median((tM - tV)[kz]), np.percentile((tM - tV)[kz], 10)))
print('müziğin telefonda duyulduğu saniye: %d / %d (%%%d)' % (duy.sum(), sec, 100 * duy.mean()))
ara = []; i = 0
while i < sec:
    if not duy[i]:
        j = i
        while j < sec and not duy[j]: j += 1
        if j - i >= 5: ara.append((i, j))
        i = j
    else: i += 1
print('telefonda müziğin duyulmadığı ≥5 sn aralıklar (%d, toplam %d sn):' % (len(ara), sum(b - a for a, b in ara)))
for a, b in ara: print('  %s–%s (%d sn)' % (mmss(a), mmss(b), b - a))
R['telefon'] = {'medyan': float(np.median(tM)), 'konusmada_fark_medyan': float(np.median((tM - tV)[kz])), 'duyulan': int(duy.sum()), 'sn': sec,
                'araliklar': ara}
json.dump(R, open(CIKTI / 'denetim.json', 'w'), indent=1, ensure_ascii=False, default=float)
open(CIKTI / 'muzik_duzey_miks.txt', 'w').write('\n'.join('%d %.1f %.1f %.1f' % (i, dh[i], dm[i], tM[i]) for i in range(sec)))
