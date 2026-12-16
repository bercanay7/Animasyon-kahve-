#!/usr/bin/env python3
"""THEODORA (Zaman Kuryesi): bu film için yazılmış özgün müzik, yalnız numpy ile sentez (örnek ses yok, kredili ya da çevrimiçi üretim yok).
Bizans tonu: alçak yaylı tel ve dron, modal dizi (re Dor; kapanışlarda Frig rengi: mi bemol → re), seyrek def vuruşu.
Çalgılar bu dosyada sentezlenir: TEL (alçak yaylı tel, dron), LİRA (yaylı, ezgi), PSALTER (mızraplı tel), DEF (çerçeve davul), DERİN (doruk vuruşu).
Koro yok (Nika! kalabalığı efekt izinde, stadyum bağırışı). Theodora'ya ayrı motif yok: TEMA kurye ve kum içindir.
Her olay bir plana (zaman/film.json) ya da sözcüğe (timeline.js) bağlı; ses değişirse yeniden çalıştırılır.
    python3 ses/muzik.py  ->  $SES_CIKTI/muzik.wav (+ muzik_ton.wav: hışırtısız tonlu kısım, telefon denetimi için)
"""
import re
import numpy as np
from ortak import SR, N, FILM_SURE, Iz, P, Pson, S, E, W, T, bant, yanki, yaz, saniye_db, SESSIZ, CIKTI, mmss

rng = np.random.default_rng(532)

# ── kesikler: müzik burada keskin biter ve bir sonraki olaya kadar susar (yankı kuyruğu dahil) ──
KESIK = [
    (W('A09', 'gemiye') + .02, P('P009')),       # P008 `gemiye`: drone kesilir (0,6 sn sayfa sessizliği dahil)
    (E('D10') + .05, P('P045')),                 # P044 sonu sessizlik → P045 müzik kesik
    (P('P104'), P('P105')),                      # P104 uğultu kesilir, sonra sessizlik
    (E('I01') + .02, P('P112')),                 # P111 sonu sessizlik
    (E('J09') + .02, P('P134')),                 # P133 sonu sessizlik
    (E('K01') + .02, P('P141')),                 # P140 sonu sessizlik
] + [(a + .3, b) for _, a, b in SESSIZ]          # P086, P142: `kefendir` → 0,3 sn doğal sönüş → kesme (v2)
KESIK.sort()

class KesIz(Iz):
    """kesikten önce başlayan ses kesikte biter (0,1 sn sönüş); kesiğin içinde başlayan ses atılır"""
    def put(self, sig, t, pan=0.0, g=1.0):
        for a, b in KESIK:
            if a - 1e-3 <= t < b - 1e-3: return
            if t < a:
                n = int((a - t) * SR)
                if n < len(sig):
                    sig = np.array(sig[:n], np.float32); f = min(n, int(.1 * SR)); sig[n - f:] *= np.linspace(1, 0, f)
                break
        super().put(sig, t, pan, g)
iz = KesIz()

NOTA = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def midi(n):
    m = re.match(r'([A-G])([#b]?)(-?\d)', n); return 12 * (int(m.group(3)) + 1) + NOTA[m.group(1)] + {'#': 1, 'b': -1, '': 0}[m.group(2)]
def hz(m): return 440 * 2 ** ((m - 69) / 12)

def govde(f):   # tahta gövde rezonansı (yaylı teller)
    return 1 + .9 * np.exp(-((f - 280) / 120) ** 2) + .6 * np.exp(-((f - 1100) / 400) ** 2) + .35 * np.exp(-((f - 2600) / 700) ** 2)

def tel(m, d, v=.5, atak=.8, birak=1.2, parlak=1.0):
    """alçak yaylı tel / dron: testere kısmileri, gövde rezonansı, yay hışırtısı, yavaş genlik dalgası"""
    f0 = hz(m); n = int((d + birak) * SR); t = np.arange(n) / SR; s = np.zeros(n)
    vib = 1 + .0025 * np.sin(2 * np.pi * 4.6 * t + rng.random() * 6) * np.minimum(1, t / 1.5)
    ph = 2 * np.pi * np.cumsum(f0 * vib) / SR
    for k in range(1, 60):
        fk = f0 * k
        if fk > 5000: break
        a = govde(fk) / k ** (1.25 / parlak) * (1 + .06 * np.sin(2 * np.pi * (.13 + .02 * k) * t + k))
        s += a * np.sin(k * ph + rng.random() * 6)
    yay = bant(rng.standard_normal(n), f0 * 2, 3500) * .015
    e = np.minimum(1, t / atak) * np.where(t > d, np.exp(-np.maximum(0, t - d) / (birak / 3)), 1)
    return ((s / 3 + yay) * e * v).astype(np.float32)

def lira(m, d, v=.5, atak=.09):
    """yaylı ezgi çalgısı (lira): gecikmeli vibrato, burunsu üst formant"""
    f0 = hz(m); n = int((d + .5) * SR); t = np.arange(n) / SR; s = np.zeros(n)
    vib = 1 + .005 * np.sin(2 * np.pi * 5.4 * t) * np.clip((t - .25) / .4, 0, 1)
    ph = 2 * np.pi * np.cumsum(f0 * vib) / SR
    for k in range(1, 40):
        fk = f0 * k
        if fk > 7000: break
        a = govde(fk) * (1 + .8 * np.exp(-((fk - 1800) / 500) ** 2)) / k ** 1.15
        s += a * np.sin(k * ph + k)
    yay = bant(rng.standard_normal(n), 1500, 6000) * .02 * np.exp(-t / .15)
    e = np.minimum(1, t / atak) ** 1.5 * np.where(t > d, np.exp(-(t - d) / .12), 1) * (1 - .12 * np.minimum(1, t / max(d, .1)))
    return ((s / 3.5 + yay) * e * v).astype(np.float32)

_PC = {}
def psalter(m, v=.5, d=1.5):
    """mızraplı tel: parlak başlangıç, hafif perde kayması, uzun sönüm"""
    key = (m, round(v * 8) / 8, round(min(d, 4) * 4) / 4)
    if key in _PC: return _PC[key]
    f0 = hz(m); n = int((key[2] + 1.2) * SR); t = np.arange(n) / SR; s = np.zeros(n)
    ph = 2 * np.pi * np.cumsum(f0 * (1 + .003 * np.exp(-t * 25))) / SR
    for k in range(1, 16):
        if f0 * k > 9000: break
        a = abs(np.sin(np.pi * k / 5.3)) / k ** 1.05
        dec = max(.45, .8 + .03 * (m - 57)) * (1 + k * .4)
        s += a * np.sin(k * ph * (1 + .0002 * k) + k) * np.exp(-t * dec)
    tik = rng.standard_normal(int(.004 * SR)) * np.exp(-np.arange(int(.004 * SR)) / 30) * .2; s[:len(tik)] += tik
    rel = np.ones(n); r0 = int(key[2] * SR); rel[r0:] = np.exp(-np.arange(n - r0) / (.15 * SR))
    s *= rel * key[1]; s[:32] *= np.linspace(0, 1, 32)
    _PC[key] = (s / 2.6).astype(np.float32); return _PC[key]

def defv(v=.5, f=78, parlak=.5):
    """çerçeve davul (def): perde düşen gövde + deri hışırtısı"""
    t = T(1.2); fr = f * (1 + .5 * np.exp(-t * 30))
    s = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 6) + .35 * np.sin(2 * np.pi * np.cumsum(fr * 2.3) / SR) * np.exp(-t * 14)
    s += bant(rng.standard_normal(len(t)), 600, 5000) * np.exp(-t * 35) * parlak * .5
    return (s * v).astype(np.float32)

def derin(v=.8, f=46, sure=4.0):
    """doruk vuruşu: alçak gövde + uzun kuyruk (P087 kesmesi; P143'te yumuşak hali)"""
    t = T(sure); fr = f * (1 + .35 * np.exp(-t * 9))
    s = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 1.3) + .5 * np.sin(2 * np.pi * np.cumsum(fr * 1.5) / SR) * np.exp(-t * 2.2)
    s += .25 * np.sin(2 * np.pi * np.cumsum(fr * 3.01) / SR) * np.exp(-t * 3.5)   # telefonda duyulsun diye üst kısmi
    s += bant(rng.standard_normal(len(t)), 80, 1200) * np.exp(-t * 18) * .4
    s[:96] *= np.linspace(0, 1, 96)
    return (s * v).astype(np.float32)

def nota(n, t, d=1.2, v=.5, pan=0., cal='ps'):
    for x in n.split('+'):
        if x in ('-', ''): continue
        m = midi(x); pn = pan + (m - 62) * .006
        if cal == 'ps': iz.put(psalter(m, v, d), t, pn)
        elif cal == 'li': iz.put(lira(m, d, v), t, pn)
        else: iz.put(tel(m, d, v, atak=.3, birak=.8), t, pn)
def dizi(seq, t0, bpm=60, v=.45, pan=0., cal='li', leg=1.05, st=0, t1=None):
    t = t0; b = 60 / bpm
    for n, d in seq:
        if t >= FILM_SURE or (t1 is not None and t >= t1): break
        if n != '-':
            if st: n = '+'.join(_ad(midi(x) + st) for x in n.split('+'))
            dd = d * b * leg if t1 is None else min(d * b * leg, t1 - t + .3)
            nota(n, t, dd, v, pan, cal)
        t += d * b
    return t
_AD = ['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'G#', 'A', 'Bb', 'B']
def _ad(m): return _AD[m % 12] + str(m // 12 - 1)
def ust(m, d, v=.3, atak=1.5, birak=1.5):
    """dronun iki oktav üstündeki sinüs ağırlıklı katman: telefon hoparlörü 300 Hz altını vermez (Frankenstein, Sokrates dersi)"""
    f0 = hz(m); n = int((d + birak) * SR); t = np.arange(n) / SR
    ph = 2 * np.pi * np.cumsum(f0 * (1 + .003 * np.sin(2 * np.pi * 4.3 * t + rng.random() * 6))) / SR
    s = np.sin(ph) + .3 * np.sin(2 * ph + 1) + .12 * np.sin(3 * ph + 2)
    e = np.minimum(1, t / atak) * np.where(t > d, np.exp(-np.maximum(0, t - d) / (birak / 3)), 1) * (1 + .2 * np.sin(2 * np.pi * .11 * t + rng.random() * 6))
    return (s * e * v * .25).astype(np.float32)
def dron(notalar, t0, t1, v=.4, atak=1.0, birak=1.5, pan=0., parlak=1.0, katman=True):
    d = max(.1, t1 - t0)
    for k, n in enumerate(notalar.split()):
        m = midi(n); p = pan + (k - .5) * .25
        iz.put(tel(m, d, v, atak, birak, parlak), t0, p)
        if katman and k == 0: katmanla(n, t0, t1, v, atak, birak, p, parlak)
def katmanla(n, t0, t1, v, atak=1.0, birak=1.5, p=0., parlak=1.0):
    """kök notaya bir oktav (yaylı) + iki oktav (sinüs) üst katman: telefon bandı için"""
    m = midi(n); d = max(.1, t1 - t0)
    iz.put(tel(m + 12, d, v * .55, atak * 1.3, birak, parlak * 1.2), t0, -p)
    iz.put(ust(m + 24, d, v * 1.3, atak * 1.5, birak), t0, p * .5)
def nabiz(t0, t1, bpm=60, v=.4, desen=(1, 0, 0, 0), f=78):
    """seyrek def: desendeki 1'ler vuruş"""
    t = t0; b = 60 / bpm; k = 0
    while t < t1:
        a = desen[k % len(desen)]
        if a: iz.put(defv(v * a, f), t, .1 * (-1) ** k)
        t += b; k += 1
def ostinato(notalar, t0, t1, bpm=60, v=.3, pan=-.2, adim=1.0):
    ns = notalar.split(); t = t0; b = 60 / bpm; k = 0
    while t < t1:
        nota(ns[k % len(ns)], t, b * adim * 1.4, v * (1.1 if k % len(ns) == 0 else .85), pan, 'ps'); t += b * adim; k += 1

# ── TEMA: kurye ve kum (re Dor; kapanışta mi bemol → re, Frig rengi) ──
TEMA_A = [('A3', 1), ('D4', 1), ('E4', .5), ('F4', .5), ('G4', 1), ('A4', 2), ('G4', .5), ('F4', .5), ('E4', 1), ('F4', .5), ('E4', .5), ('D4', 2)]
TEMA_B = [('A4', 1), ('C5', 1), ('B4', .5), ('A4', .5), ('G4', 1), ('A4', 2), ('F4', .5), ('G4', .5), ('E4', 1), ('Eb4', 1), ('D4', 3)]
TEMA = TEMA_A + TEMA_B
TEMA_FRIG = [(n.replace('E4', 'Eb4').replace('B4', 'Bb4'), d) for n, d in TEMA]   # kararan tema

# ════════════════ beste ════════════════
# A · KANCA. P001 alev: müzik yok. P003 `kadın`: alçak tek tel girer; P006 `Theodora`: tel yükselir; P008 `gemiye`: kesilir.
t_kadin = W('A04', 'kadın')
t_gemi = W('A09', 'gemiye')
dron('D2', t_kadin, t_gemi, .55, atak=1.4, birak=.25)
iz.put(tel(midi('A2'), t_gemi - W('A06', 'teodora'), .32, atak=.9, birak=.25), W('A06', 'teodora'), .2)       # tel yükselir
iz.put(tel(midi('D3'), t_gemi - W('A07', 'ölecek'), .22, atak=1.5, birak=.25, parlak=1.3), W('A07', 'ölecek'), -.2)
nota('D3', W('A06', 'yıl'), 2.0, .35)                                  # Yıl damgasıyla tek mızrap

# B · KUMDA ÜÇ KIZ. P009 ana tema girer (hafif, çalgılı), P010 sürer; sonra tek notalar ve alçak dron
t9 = P('P009')
dron('D2 A2', t9 + .2, P('P011'), .22, atak=2.0)
ostinato('D3 A3 D4 A3', t9 + .3, P('P011') - .2, bpm=56, v=.22)
dizi(TEMA_A, t9 + .9, bpm=56, v=.36, pan=.15, cal='li', t1=P('P012') - .2)
nota('A3', P('P011') + 1.5, 2.5, .34); nota('D4', P('P011:1') + .1, 2.5, .3)           # P011a, P011b tek nota
dron('D2', P('P012'), P('P019a'), .16, atak=3)
nota('F3+A3', W('B04', 'rüşvetle'), 2.5, .22)
nota('E4', P('P019a') + .1, 2.5, .34); nota('D4', P('P019b') + .1, 2.5, .3)
dron('D2 A2', P('P019a'), P('P022'), .17, atak=2)

# C · SAHNE. P022 hafif çalgılı tema; P024 müzik iner; P029 renk değiştirir (Jüstinyen: sol'e geçer)
t22 = P('P022')
ostinato('D3 A3 F4 A3', t22, P('P024'), bpm=72, v=.22)
dizi(TEMA_A, t22 + .6, bpm=72, v=.24, pan=.1, cal='ps', t1=P('P024'))
dron('D2', P('P024'), P('P029'), .2, atak=2)
nota('A3', P('P025') + .3, 2, .24); nota('F3', P('P027') + .2, 2, .24)
nota('D4', P('P026') + .4, 2.5, .2); nota('E4', P('P028') + .3, 2.5, .2)
dron('G2 D3', P('P029'), P('P030'), .22, atak=1.5); nota('G3+B3+D4', W('C07', 'jüstinyen'), 3, .26, cal='li')

# D · JÜSTİNYEN. sade dron, P034 `varisi` ve P035 tek nota, P036 ısınır, P042 tema girer, P043 tam; P044 sonu 0,6 sn sessizlik
dron('G2', P('P030'), P('P036'), .15, atak=2, katman=False)
katmanla('G2', P('P030'), 125.0, .15, 2, 1.5); katmanla('G2', 132.0, P('P036'), .15, 2, 1.5)   # v2: 2:05–2:12 yalnız çıplak dron
nota('D4', W('D03', 'varisi'), 2.5, .3); nota('B3', P('P035') + .3, 2.5, .28)
dron('G2 D3', P('P036'), P('P039'), .22, atak=2.5); dizi([('B3', 2), ('D4', 2), ('C4', 1), ('B3', 1), ('A3', 3)], P('P036') + .5, bpm=50, v=.26, cal='li', t1=P('P038'))
dron('D2 A2', P('P039'), P('P042'), .18, atak=2)
t42 = P('P042'); t44e = E('D10') + .05
dron('D2 A2 D3', t42, t44e, .32, atak=1.0, birak=.3)                 # v2: dron baskın
ostinato('D3 A3 D4 A3', t42, t44e, bpm=66, v=.2)                     # v2: −2 dB, daha az tatlı
dizi(TEMA, t42 + .4, bpm=66, v=.32, pan=.15, cal='li', t1=t44e)
nabiz(P('P043'), t44e, bpm=66, v=.32, desen=(1, 0, 0, 0, .6, 0, 0, 0))

# E · İSYAN. P045 müzik kesik (yalnız soğuk rüzgâr, efekt); P046 def tek tek; P050-P055 gerilim; P056 Nika!'dan sonra müzik girer
t46 = P('P046')
for k, w in enumerate(['mahkûm', 'Dördünün', 'üçü']):
    pass
for t in (t46 + .3, W('E02', 'dördünün'), W('E02', 'üçü'), W('E02', 'asılıyor')):
    iz.put(defv(.55, 70, .3), t, 0)
dron('D2', P('P047'), P('P050'), .22, atak=2.5); nota('Eb3', W('E03', 'çöküyor'), 2.5, .25, cal='te')
dron('D2 A2', P('P050'), P('P055'), .24, atak=2)
nabiz(P('P050'), P('P052'), bpm=60, v=.3, desen=(1, 0, 0, 0))
nabiz(P('P053'), W('E08', 'cevap'), bpm=96, v=.3, desen=(1, 0, .5, 0))           # nal ritmi
nabiz(W('E08', 'cevap'), P('P055'), bpm=112, v=.34, desen=(1, .4, .6, .4))
iz.put(defv(.6, 66), P('P053:1'), 0)                                            # P054: tek vuruş, ritim durur
dron('D2 Eb2', P('P055'), W('E09', 'nika') - .1, .2, atak=1.2, birak=.2)        # gerilim, sonra sessizleşme
t_nika = W('E09', 'yen', son=True)
t56m = t_nika + .25                                                              # Nika! korosunun ardından müzik girer
iz.put(derin(.55, 52, 3.0), t56m, 0)
dron('D2 A2 D3', t56m, P('P066'), .3, atak=.4, birak=1.5)
nabiz(t56m, P('P066') - .5, bpm=84, v=.32, desen=(1, 0, .45, 0, .8, 0, .45, .3))
dizi(TEMA_FRIG, t56m + 1.0, bpm=84, v=.32, pan=.2, cal='li', t1=P('P062'))
dizi(TEMA_FRIG, P('P062') + .2, bpm=92, v=.34, pan=.2, cal='li', st=7, t1=P('P066') - .5)
iz.put(defv(.75, 62), P('P060:1'), 0)                                          # P061: P046'nın vuruşu, tek
# F · İNCİL VE GERDANLIK. P066 müzik ince; P069 Hypatios! (efekt); P074 zafer, P075 kesilir
dron('A3', P('P066'), P('P076'), .14, atak=2, parlak=1.4)
dron('D2', P('P068'), P('P076'), .12, atak=3)
nota('A4', W('F04', 'hipatyos'), 2.5, .26, cal='li')
nota('E4+A4', W('F07', 'gerdanlık'), 2.5, .24)

# G · KONSEY. P077 rüzgâr; P078 (`kadın`, G03) P003'ün teli döner; P080-P086 tek tel; P086 `kefendir` → 1,25 sn tam sessizlik; P087 kesmesinde derin vuruş
t78 = W('G03', 'kadın')
t_kef = SESSIZ[0][1]
dron('D2', t78, t_kef, .5, atak=1.4, birak=.3)
iz.put(tel(midi('A2'), t_kef - P('P081'), .26, atak=2.5, birak=.3), P('P081'), .2)
iz.put(tel(midi('D3'), t_kef - P('P083'), .2, atak=2.5, birak=.3, parlak=1.3), P('P083'), -.2)
iz.put(tel(midi('Eb3'), t_kef - P('P085'), .14, atak=3, birak=.3, parlak=1.3), P('P085'), .3)
nota('D4', W('G06', 'ölür'), 2.5, .22, cal='li')
t87 = P('P087')
iz.put(derin(.95, 44, 5.0), t87, 0)                                             # tek derin vuruş P087'nin kesmesinde
dron('D2 A2', t87 + 1.2, P('P091'), .17, atak=3)
nota('A3+D4', W('G12', 'altın'), 2, .22)

# H · HİPODROM. gerilim; P094 kapı sonrası sessizlik; P095 tek nota; P101 tek vuruş; P103 sıkışır; P104 uğultu kesilir, sonra sessizlik
dron('D2 A2', P('P091'), W('H04', 'açın') + .3, .2, atak=2, birak=.4)
nabiz(P('P091'), P('P094'), bpm=60, v=.28, desen=(1, 0, 0, .5))
nota('Eb4', P('P095') + .2, 3, .3, cal='li'); nota('D3', W('H05', 'kaybedildi'), 3, .3, cal='te')
dron('D2', W('H05', 'kaybedildi') + .5, P('P097') + 3, .08, atak=1.5, birak=2)   # v2: −8 dB'lik re köprüsü (6:41–6:48)
dron('D2 Eb3', P('P097'), P('P104'), .2, atak=3, birak=.25)
nabiz(P('P098'), P('P100'), bpm=72, v=.3, desen=(1, 0, .5, 0))
iz.put(defv(.8, 60), P('P100:1'), 0)                                            # P101 tek vuruş
nabiz(P('P102'), P('P104') - .05, bpm=100, v=.34, desen=(1, .5, .7, .5))
dizi([('D4', 1), ('Eb4', 1), ('D4', 1), ('C4', 1), ('D4', 2), ('Eb4', 2)] * 3, P('P100') + .4, bpm=80, v=.24, cal='li', t1=P('P104') - .05)
dron('D2', P('P105') + .5, P('P109'), .18, atak=3)
nota('A3', W('H11', 'ben'), 3, .24, cal='li')
nota('D4', W('H11', 'onda'), 3, .3)                                             # P107 tek nota
dron('A2', P('P108'), P('P109'), .12, atak=2)

# I · OTUZ BEŞ GÜN SONRA. rüzgâr ve çekiç (efekt); müzik alçak; P111 sonu 0,6 sn sessizlik
dron('D2 A2', P('P109'), E('I01') + .02, .2, atak=2, birak=.08)

# J · GİZLİ KİTAP. P112 tema yeniden; P116 alçak; P120 tam; P123 dron alçalır; P131 açık; P132 kararır; P133 sonu sessizlik; P136 iki nota; P139 alçak; P140 tek nota
t112 = P('P112')
dron('D2 A2', t112 + .1, P('P116'), .22, atak=1.2)
ostinato('D3 A3 D4 A3', t112 + .1, P('P116'), bpm=60, v=.18)        # v2: Ayasofya kabarması %25 ölçülü
dizi(TEMA, t112 + .5, bpm=60, v=.27, pan=.15, cal='li', t1=P('P116'))
nota('D4', P('P114:1') + .1, 2.5, .26)                                          # P115 tek nota
dron('D2', P('P116'), P('P120'), .17, atak=2)
dizi(TEMA_A, P('P116') + .4, bpm=54, v=.24, pan=.1, cal='ps', t1=P('P120'))
dron('D2 A2 D3', P('P120'), P('P121'), .24, atak=1)
dizi(TEMA_B, P('P120'), bpm=66, v=.36, pan=.15, cal='li', t1=P('P121') + .4)
nabiz(P('P120'), P('P121'), bpm=66, v=.26, desen=(1, 0, 0, 0))
dron('D2 A2', P('P121'), P('P123'), .16, atak=2)
dron('C2 G2', P('P123'), P('P128'), .18, atak=2)                                # dron alçalır
nota('Eb4', W('J04', 'iblisti'), 2.5, .24, cal='li')
dron('D2', P('P128'), P('P131'), .18, atak=2, katman=False); katmanla('D2', 537.0, P('P131'), .18, 2, 1.5)   # v2: 8:49–8:57 yalnız çıplak dron
nota('D4', P('P130') + 1.0, 2.5, .2); nota('F4', P('P130') + 4.0, 2.5, .18)
dron('D2 A2', P('P131'), E('J09') + .02, .2, atak=1.5, birak=.08)
dizi(TEMA_A, P('P131') + .2, bpm=66, v=.34, pan=.1, cal='li', t1=P('P131:1'))
dizi(TEMA_FRIG[12:], P('P131:1') + .1, bpm=56, v=.3, pan=.1, cal='li', t1=E('J09'))
iz.put(derin(.4, 58, 2.0), P('P135') + .3, 0)                                    # pres vuruşu müzikte de
nota('D4', P('P136') + .2, 2.5, .3); nota('A4', P('P136') + 2.4, 2.5, .3)        # P136 iki nota (kahraman / iblis)
dron('D2', P('P134') + .2, P('P138:1'), .18, atak=2, katman=False); katmanla('D2', 559.5, P('P138:1'), .18, 2, 1.5)   # v2: 9:13–9:19 çıplak
dron('D2 A2', P('P138:1'), E('K01') + .02, .17, atak=2, birak=.08)
dizi(TEMA_A, P('P138:1') + .3, bpm=52, v=.24, pan=.1, cal='ps', t1=P('P140'))
nota('A3', P('P140') + .2, 3, .28, cal='li')                                     # P140 tek nota

# K · KEFEN. P142 tek tel; `kefendir` → 1,25 sn sessizlik; kesmede (P143) yumuşak tek vuruş
t_kef2 = SESSIZ[1][1]
dron('D2', P('P141') + .3, P('P142'), .12, atak=2, birak=.3)
dron('D2', P('P142'), t_kef2, .45, atak=1.2, birak=.3)
iz.put(tel(midi('A2'), t_kef2 - W('K03', 'tiranlık'), .2, atak=1.5, birak=.3), W('K03', 'tiranlık'), .2)
t143 = P('P143')
iz.put(derin(.5, 50, 3.5), t143, 0)                                             # P086'dakinden hafif
dron('D2 A2', t143 + .8, P('P146'), .2, atak=2)
nota('A3', P('P144') + .5, 2.5, .2)
nota('Eb4', W('K04', 'hükümdarlık'), 2.5, .22, cal='li')
dron('D2', P('P146'), P('P147'), .1, atak=1, birak=.6)

# L · KAPANIŞ. P147 tema son kez; P148 tek nota; P150 söner; bitiş beklemesinde alçak dron, son 1 sn kararmayla söner
t147 = P('P147')
dron('D2 A2 D3', t147, P('P148') + 1, .24, atak=.8)
ostinato('D3 A3 D4 A3', t147, P('P148') + .5, bpm=60, v=.24)
dizi(TEMA_A, t147 + .3, bpm=60, v=.38, pan=.15, cal='li', t1=P('P148') + .8)
nota('D4', P('P148') + .3, 3, .3, cal='li')                                       # P148 tek nota
dron('D2 A2', P('P148') + .5, FILM_SURE, .2, atak=2, birak=.05)
dizi(TEMA_B[-4:], P('P150a') + .3, bpm=48, v=.22, pan=.1, cal='ps')               # son kadans: mi bemol → re
nota('D3+A3', W('L04', 'miydin', son=True) + .4, 6, .18)

# ── yankı bölge bölge (kesikten önceki sesin kuyruğu kesikten sonra geri gelmesin), sonda kararma ──
L = np.zeros(N, np.float32); R = np.zeros(N, np.float32); bas = 0.0
for a, b in KESIK + [(FILM_SURE, FILM_SURE)]:
    i0, i1 = int(bas * SR), int(a * SR)
    if i1 > i0:
        for src, dst, sd in ((iz.L, L, 11), (iz.R, R, 12)):
            y = yanki(src[i0:i1], 3.2, .8, .8, .32, seed=sd)
            f = min(len(y), int(.08 * SR)); y[len(y) - f:] *= np.linspace(1, 0, f)          # kesikte 80 ms sönüş
            dst[i0:i1] = y
    bas = b
son = np.ones(N, np.float32); g0 = int((FILM_SURE - 1.0) * SR); son[g0:] = 10 ** (-60 * np.linspace(0, 1, N - g0) / 20)   # v2: üstel kararma
L *= son; R *= son
pk = max(np.abs(L).max(), np.abs(R).max()); L /= pk / .7; R /= pk / .7
yaz(CIKTI / 'muzik.wav', L, R)

x = (L + R) / 2; db = saniye_db(x); sec = len(db)
print('muzik.wav %.2f sn, 48 kHz stereo' % (N / SR))
print('düzey: medyan %.1f dBFS; −60 dB üstü saniye %d / %d' % (np.median(db), (db > -60).sum(), sec))
for ad, a, b in SESSIZ:
    seg = x[int((a + .3) * SR):int((b - .01) * SR)]
    print('  %s: %s–%s; 0,3 sn sönüşten sonra müzik tepe %.1f dBFS' % (ad, mmss(a), mmss(b), 20 * np.log10(np.abs(seg).max() + 1e-12)))
open(CIKTI / 'muzik_duzey.txt', 'w').write('\n'.join('%d %.1f' % (i, v) for i, v in enumerate(db)))
