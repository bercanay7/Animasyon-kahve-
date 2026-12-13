#!/usr/bin/env python3
"""THEODORA: efektler ve ortam, yalnız numpy sentezi (örnek ses yok, CC0 dosya yok, kredili üretim yok).
İki iz: YATAK (ortam: alev, kalabalık, rüzgâr, dalga, oda) ve OLAY (tek sesler, bağırışlar).
Kalabalık bağırışları (Nika!, affet, Hypatios!) formant sentezli tek tek sesler: her ses ayrı perde, ayrı gecikme, pürüz ve soluk;
uyumlu perde yok, uzatılmış ezgi yok: stadyum bağırışı, koro ya da ilahi değil.
    python3 ses/efekt.py  ->  $SES_CIKTI/efekt.wav  (+ efekt_yatak.wav, efekt_olay.wav)
"""
import numpy as np
from ortak import SR, N, FILM_SURE, Iz, P, Pson, S, E, W, T, bant, rezon, yanki, yaz, saniye_db, SESSIZ, CIKTI, mmss, zarf

rng = np.random.default_rng(1453)
yatak = Iz(); olay = Iz(); bag = Iz()    # bag: bağırışlar (geniş açık hava yankısı)

def pembe(n):
    X = np.fft.rfft(rng.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR); X[1:] /= np.sqrt(f[1:]); X[0] = 0
    x = np.fft.irfft(X, n); return x / (np.std(x) + 1e-9)
def kahve(n):   # kahverengi gürültü
    X = np.fft.rfft(rng.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR); X[1:] /= np.maximum(f[1:], 15); X[0] = 0
    x = np.fft.irfft(X, n); return x / (np.std(x) + 1e-9)
def yavas(n, hz=.2, derin=.5):   # yavaş rastgele genlik
    k = max(4, int(n / SR * hz * 4)); c = rng.random(k); x = np.interp(np.linspace(0, k - 1, n), np.arange(k), c)
    return 1 - derin + derin * x

# ───────────────────────── ortam üreticileri (uzun) ─────────────────────────
def oyuk(x, lo, hi, db):
    """lo–hi bandını db kadar çukurlaştır (yumuşak kenarlı)"""
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); c = np.sqrt(lo * hi); w = np.log2(hi / lo) / 2
    m = 1 - (1 - 10 ** (db / 20)) * np.exp(-(np.log2(np.maximum(f, 1) / c) / w) ** 4)
    return np.fft.irfft(X * m, len(x))
def alev(d, g=1.0):
    """v2: hava çekişi (150–500 Hz) önde, 200–350 Hz anlatım bölgesi −6 dB oyuk; çıtırtı seyrek, alçak, plak pıtırtısı değil"""
    n = int(d * SR); s = bant(kahve(n), 30, 160) * .35 * yavas(n, .6, .5)          # gürleme
    s += oyuk(bant(pembe(n), 150, 520), 200, 350, -6) * .45 * yavas(n, 1.2, .6)    # hava çekişi
    s += bant(pembe(n), 600, 2500) * .025 * yavas(n, 2, .7)                        # yalım hışırtısı
    for _ in range(int(d * 4)):                                                    # çıtırtı (seyrek)
        i = rng.integers(0, max(1, n - 3000)); L = rng.integers(400, 1500)
        s[i:i + L] += bant(rng.standard_normal(L), 500, 3000) * np.exp(-np.arange(L) / (L / 4)) * rng.uniform(.04, .15)
    return s * g
def kalabalik(d, g=1.0, uzak=0.0, yogun=1.0):
    """uğultu: çok sayıda hece akışı (3-6 Hz genlik) bant gürültüsünde; uzak → alçak geçiren"""
    n = int(d * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for k in range(int(10 * yogun) + 4):
        f = rng.uniform(250, 1800); h = rng.uniform(2.5, 6)
        am = np.clip(np.sin(2 * np.pi * h * t + rng.random() * 6) + rng.uniform(-.2, .6), 0, None) * yavas(n, .3, .6)
        s += rezon(pembe(n), f, 3) * am
    s = bant(s, 150, 4500 * (1 - .8 * uzak) + 300) + bant(kahve(n), 60, 300) * .4
    return s / (np.std(s) + 1e-9) * .12 * g
def ruzgar(d, g=1.0, soguk=False):
    n = int(d * SR); s = np.zeros(n)
    for f, q in ((350, 2), (700, 4), (1400, 6)) if not soguk else ((500, 3), (1100, 6), (2300, 9)):
        s += rezon(pembe(n), f * rng.uniform(.8, 1.2), q) * yavas(n, .15, .8)
    return s / (np.std(s) + 1e-9) * .05 * g
def dalga(d, g=1.0, per=7.0, kopuk=1.0):
    n = int(d * SR); t = np.arange(n) / SR; s = np.zeros(n); t0 = rng.uniform(0, per)
    env = np.zeros(n)
    while t0 < d:
        L = per * rng.uniform(.8, 1.2); m = (t >= t0) & (t < t0 + L)
        u = (t[m] - t0) / L; env[m] += np.sin(np.pi * u) ** 2 * (u < .55) + (u >= .55) * np.exp(-(u - .55) * 6) * .9
        t0 += L * rng.uniform(.75, 1.0)
    s = bant(pembe(n), 80, 900) * (.3 + env) * .07 + bant(rng.standard_normal(n), 1500, 9000) * env ** 2 * .03 * kopuk
    return s * g
def oda(d, g=1.0):
    n = int(d * SR); return (bant(kahve(n), 40, 400) * .03 + bant(pembe(n), 200, 2000) * .006) * g
def kent(d, g=1.0):   # bugünün kenti: uzak trafik uğultusu
    n = int(d * SR); return (bant(kahve(n), 40, 500) * .06 * yavas(n, .1, .4) + bant(pembe(n), 300, 2500) * .01) * g

def yatak_koy(gen, t0, t1, g=1.0, fi=.6, fo=.8, pan=0., **k):
    d = t1 - t0
    if d <= .05: return
    s = gen(d, **k) * g; yatak.put(s * zarf(len(s), fi, fo), t0, pan)

# ───────────────────────── tek sesler ─────────────────────────
def tik(v=.5, f=2400, d=.03):
    t = T(d); return v * np.exp(-t * 180) * (np.sin(2 * np.pi * f * t) + .5 * rng.standard_normal(len(t)))
def sayfa(v=.5):
    t = T(.45); e = np.sin(np.pi * np.clip(t / .38, 0, 1)) ** 1.5
    s = bant(rng.standard_normal(len(t)), 900, 9000, -1) * e * .5
    s[int(.3 * SR):int(.33 * SR)] += bant(rng.standard_normal(int(.03 * SR)), 300, 3000) * .6   # sayfa oturur
    return s * v
def kagit_kaldir(v=.5):
    """yumuşak sürtünme + nefes (yalnız ölümde)"""
    t = T(1.2); e = np.sin(np.pi * t / 1.2) ** 2
    s = bant(rng.standard_normal(len(t)), 700, 5000, -2) * e * .35 + bant(pembe(len(t)), 200, 1200) * e * .25
    return s * v
def kagit_kay(v=.5):
    t = T(.7); e = np.sin(np.pi * t / .7); return bant(rng.standard_normal(len(t)), 1500, 8000, -1) * e * .25 * v
def kagit_yirt(v=.5):
    t = T(.6); s = np.zeros(len(t))
    for i in range(0, len(t) - 400, 230):
        s[i:i + 300] += bant(rng.standard_normal(300), 2000, 9000) * rng.uniform(.2, .8) * np.exp(-np.arange(300) / 60)
    return s * np.minimum(1, (.6 - t) / .1) * v
def kalem(d=1.0, v=.4):
    t = T(d); am = (rng.random(int(d * 30) + 2) > .3).astype(float); am = np.interp(t * 30, np.arange(len(am)), am)
    return bant(rng.standard_normal(len(t)), 3000, 9000) * am * zarf(len(t), .05, .1) * .12 * v
def vurus(f=70, v=.6, d=.6, tok=.4):
    t = T(d); s = np.sin(2 * np.pi * np.cumsum(f * (1 + .6 * np.exp(-t * 40))) / SR) * np.exp(-t * 9)
    s += bant(rng.standard_normal(len(t)), 200, 3000) * np.exp(-t * 60) * tok; return s * v
def kapi(v=.6):
    t = T(1.0); s = v * np.exp(-t * 7) * (np.sin(2 * np.pi * 70 * t) + .6 * np.sin(2 * np.pi * 160 * t) + .3 * np.sin(2 * np.pi * 410 * t))
    return s + .4 * v * np.exp(-t * 50) * bant(rng.standard_normal(len(t)), 200, 4000)
def surgu(v=.5):
    t = T(.55); e = np.minimum(1, t / .05) * np.exp(-np.maximum(0, t - .4) * 30)
    s = rezon(rng.standard_normal(len(t)), 2800, 8) * e * .2 + rezon(rng.standard_normal(len(t)), 900, 5) * e * .2
    s[int(.42 * SR):int(.42 * SR) + 1440] += tik(.8, 1800, .03); return s * v
def metal(v=.5, f=520, d=1.2):
    t = T(d); s = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * (4 + 3 * r)) for a, r in ((1, 1), (.6, 2.76), (.45, 5.4), (.3, 8.93)))
    return (s + bant(rng.standard_normal(len(t)), 2000, 9000) * np.exp(-t * 80) * .6) * v * .4
def tunc_kapi(v=.6, sure=1.9):
    """v2: çınlayan kısmi yok. 80–300 Hz boğuk gövde darbesi + kapı açılırken ağır taş-metal sürtünmesi (sure sn)"""
    t = T(sure + .6); n = len(t)
    darbe = bant(rng.standard_normal(n), 60, 300) * np.exp(-t * 9) * 1.2 + np.sin(2 * np.pi * np.cumsum(70 * (1 + .4 * np.exp(-t * 20))) / SR) * np.exp(-t * 10) * .6
    am = np.interp(t, np.linspace(0, sure + .6, 40), np.clip(rng.normal(.7, .3, 40), .15, 1.2))
    e = np.clip(t / .25, 0, 1) * np.clip((sure - t) / .3 + 1, 0, 1) * (t < sure + .3)
    surt = (bant(rng.standard_normal(n), 120, 900) * .7 + bant(rng.standard_normal(n), 900, 2500) * .15) * am * e * .45
    gurle = bant(kahve(n), 30, 140) * e * .3
    return (darbe + surt + gurle) * v
def sikke(v=.4, n=3):
    out = np.zeros(int(.8 * SR))
    for i in range(n):
        s = metal(1, rng.uniform(2800, 4200), .35); a = int(rng.uniform(0, .45) * SR); out[a:a + len(s)] += s[:len(out) - a] * rng.uniform(.5, 1)
    return out * v
def adimlar(n=4, ara=.5, v=.35, tas=False):
    out = np.zeros(int((n * ara + .4) * SR))
    for i in range(n):
        t = T(.14); s = np.exp(-t * 45) * (bant(rng.standard_normal(len(t)), 150, 2500 if tas else 1200) * .7 + np.sin(2 * np.pi * 95 * t))
        a = int((i * ara + rng.uniform(-.03, .03)) * SR); a = max(0, a); out[a:a + len(s)] += s * rng.uniform(.7, 1)
    return out * v
def nal(d, bpm=200, v=.3):   # iki araba: dörtnal (üçlü gruplar) + tekerlek gürlemesi
    out = np.zeros(int(d * SR)); b = 60 / bpm; t = 0
    while t < d - .2:
        for o in (0, .09, .2):
            s = vurus(rng.uniform(140, 220), .5, .12, 1.0); a = int((t + o) * SR); out[a:a + len(s)] += s[:len(out) - a]
        t += b * 2 * rng.uniform(.95, 1.05)
    out += bant(kahve(len(out)), 40, 400) * .15
    return out * v
def damla(v=.3):
    t = T(.25); f = 900 + 1400 * t / .25; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 30) * v
def kus(v=.2):
    out = np.zeros(int(1.2 * SR))
    for i in range(rng.integers(2, 5)):
        t = T(rng.uniform(.06, .14)); f = rng.uniform(2800, 4200) + 900 * np.sin(2 * np.pi * 14 * t)
        s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / t[-1]) ; a = int(i * .2 * SR + rng.uniform(0, .05) * SR); out[a:a + len(s)] += s
    return out * v
def kandil(d, v=.15):
    n = int(d * SR); s = bant(pembe(n), 200, 2000) * .1 * yavas(n, 3, .6)
    for _ in range(int(d * 3)):
        i = rng.integers(0, max(1, n - 400)); s[i:i + 300] += bant(rng.standard_normal(300), 2000, 7000) * np.exp(-np.arange(300) / 50) * .3
    return s * v
def fener_yak(v=.5):   # fitil tutuşur: kıvılcım + "puf" + alev başlar
    t = T(1.5); s = np.zeros(len(t))
    for i in range(3): s[int(i * .07 * SR):int(i * .07 * SR) + 240] += bant(rng.standard_normal(240), 3000, 9000) * .5
    s += bant(pembe(len(t)), 150, 1500) * np.exp(-((t - .25) / .12) ** 2) * .6
    return s * v
def kazima(d=1.5, v=.4):
    t = T(d); am = .5 + .5 * np.sin(2 * np.pi * 7 * t) ** 2
    return rezon(rng.standard_normal(len(t)), 3500, 4) * am * zarf(len(t), .05, .1) * .2 * v
def yelken(v=.5):
    t = T(1.3); am = np.abs(np.sin(2 * np.pi * 6 * t)) * np.sin(np.pi * t / 1.3)
    return bant(rng.standard_normal(len(t)), 250, 3500, -2) * am * .35 * v
def halat(v=.3):
    t = T(.9); f = 380 + 120 * np.sin(2 * np.pi * 1.3 * t); am = (np.sin(2 * np.pi * 22 * t) > .2) * np.sin(np.pi * t / .9)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * .4 + bant(rng.standard_normal(len(t)), 600, 3000) * .3) * am * v
def kumas(v=.3):
    t = T(.8); return bant(rng.standard_normal(len(t)), 400, 5000, -2) * np.sin(np.pi * t / .8) ** 2 * .3 * v
def cekic(t0, n=5, ara=.42, v=.4):
    for i in range(n): olay.put(metal(1, 1900, .25) * .5 + vurus(180, .6, .25, 1), t0 + i * ara, .15, v)
def ayi(v=.3):
    """v2: nefesli hırıltı: gürültü ağırlıklı (göğüs ve ağız rezonansı), altında düzensiz, pürüzlü alçak titreşim"""
    t = T(1.4); n = len(t); env = np.sin(np.pi * t / 1.4) ** 1.5
    nefes = rezon(rng.standard_normal(n), 420, 2.5) * .6 + rezon(rng.standard_normal(n), 1100, 3) * .3
    puruz = np.clip(rng.standard_normal(n // 600 + 2), 0, None); puruz = np.interp(np.arange(n) / 600, np.arange(len(puruz)), puruz)
    f0 = 62 * (1 + .12 * np.interp(t, np.linspace(0, 1.4, 12), rng.standard_normal(12))); ph = 2 * np.pi * np.cumsum(f0) / SR
    tit = sum(np.sin(k * ph + rng.random() * 6) / k for k in range(1, 8)) * .35
    s = (nefes * (.5 + .5 * puruz) + tit * puruz) * env
    return bant(s, 70, 2200) * .3 * v

# ───────────── kalabalık bağırışı (formant sentezi; her ses ayrı) ─────────────
FORM = {'a': (780, 1250, 2500), 'i': (330, 2200, 2900), 'e': (530, 1750, 2500), 'o': (520, 920, 2400), 'u': (360, 860, 2300), 'n': (280, 1400, 2500)}
FRIK = {'f': (1500, 7000), 's': (3500, 9000), 'h': (500, 4000), 'k': (1500, 4000), 't': (2500, 7000), 'p': (500, 2500)}
def zarf_form(f, fr, gen=(110, 150, 220)):
    return sum(a / (1 + ((f - fc) / g) ** 2) for fc, g, a in zip(fr, gen, (1, .7, .4)))
def ses_tek(heceler, f0, sure_k=1.0, bogaz=.7):
    """v2: bağıran tek ses. Uyarım çoğunlukla gürültü (soluk), altında pürüzlü ve titrek perdeli ses (−10 dB);
    perde sonda düşer, atak 5 ms; ünlüler kısa. Formantlar FFT ile ses ses uygulanır."""
    toplam = sum(d for _, d in heceler) * sure_k + .12; n = int(toplam * SR); t = np.arange(n) / SR
    # perde: titrek (±6 %), sonda düşer; kısa süreli "kırılma"
    kt = np.arange(0, toplam + .1, .015); fz = f0 * (1 + .06 * np.interp(t, kt, rng.standard_normal(len(kt))))
    fz *= 1 - .28 * np.clip((t / toplam - .5) / .5, 0, 1) ** 1.3
    ph = 2 * np.pi * np.cumsum(fz) / SR
    harm = sum(np.sin(h * ph + rng.random() * 6) / h ** .7 for h in range(1, int(3500 / f0) + 1))
    fr = rng.uniform(35, 70)   # boğaz pürüzü: düzensiz 35–70 Hz kesik genlik
    fry = 1 + .5 * np.sign(np.sin(2 * np.pi * np.cumsum(fr * (1 + .25 * np.interp(t, kt, rng.standard_normal(len(kt))))) / SR)) * rng.uniform(.3, 1)
    gur = rng.standard_normal(n)
    uy = gur * (1 + .4 * (fry - 1)) + harm * .32 * bogaz * fry / np.sqrt(len(range(1, int(3500 / f0) + 1)))
    UY = np.fft.rfft(uy); GU = np.fft.rfft(gur); f = np.fft.rfftfreq(n, 1 / SR)
    out = np.zeros(n); pos = 0.0; son = 'a'; X = int(.012 * SR)
    for tur, d in heceler:
        d *= sure_k; a, b = int(pos * SR), min(n, int((pos + d) * SR)); pos += d
        w = np.zeros(n); w[a:b] = 1; w[max(0, a - X):a] = np.linspace(0, 1, a - max(0, a - X)); w[b:b + X] = np.linspace(1, 0, len(w[b:b + X]))
        if tur in FORM:
            m = zarf_form(f, FORM[tur] if tur != 'n' else FORM['n']) * (.35 if tur == 'n' else 1.0); son = tur
            out += np.fft.irfft(UY * m, n) * w
        else:
            lo, hi = FRIK[tur]; m = ((f > lo) & (f < hi)) * 1.0
            sig = np.fft.irfft(GU * m, n)
            if tur in 'ktp':   # kapanma (sessiz) + patlama
                w2 = np.zeros(n); pa = a + int((b - a) * .55); w2[pa:pa + int(.03 * SR)] = np.exp(-np.arange(len(w2[pa:pa + int(.03 * SR)])) / (.008 * SR)); out += sig * w2 * 1.6
            else:
                out += sig * w * (.55 if tur != 'h' else .4)
    e = np.minimum(1, t / .005) * np.minimum(1, (toplam - t) / .06)
    return (out * e * .12).astype(np.float32)
def bagiris(heceler, t0, kisi=120, v=.5, dagilim=.08, pan=0., genis=.9, kadin=.2, f_ust=1.0):
    """kalabalık bağırır: her ses ±50–120 ms dağınık, perdesi 190–420 Hz arasında rastgele (müziğin re'sine oturmaz)"""
    for i in range(kisi):
        f0 = rng.uniform(260, 420) if rng.random() < kadin else rng.uniform(170, 290)
        f0 *= f_ust
        s = ses_tek(heceler, f0, rng.uniform(.85, 1.2), rng.uniform(.4, 1))
        gec = np.clip(rng.normal(0, dagilim), -.12, .12)
        bag.put(s, t0 + gec, np.clip(pan + rng.uniform(-genis, genis), -1, 1), v * rng.uniform(.4, 1) / np.sqrt(kisi) * 3)

NIKA = [('n', .05), ('i', .13), ('k', .06), ('a', .26)]
AFFET = [('a', .09), ('f', .08), ('e', .11), ('t', .05)]   # kısa, kopuk haykırış
HIPATIOS = [('h', .05), ('i', .09), ('p', .05), ('a', .11), ('t', .05), ('i', .08), ('o', .13), ('s', .09)]
HEY = [('h', .05), ('e', .22), ('i', .12)]

# ════════════════ yerleşim ════════════════
D = FILM_SURE
# A · KANCA
yatak_koy(alev, 0, P('P002') + .4, 1.0, fi=.08, fo=.5)
yatak_koy(kalabalik, 0, P('P003'), .6, uzak=.85)
olay.put(vurus(48, 1.0, 2.5, .2) + np.pad(vurus(110, .3, .5, .3), (0, int(2.0 * SR)))[:int(2.5 * SR)], W('A01', 'şehir'))     # Şehir: tek derin vuruş
yatak_koy(dalga, P('P002'), P('P003') + .4, 1.0, fi=.3); olay.put(halat(.35), P('P002') + .4, -.3)
yatak_koy(kalabalik, P('P003'), P('P007a'), .55, uzak=.9)                            # duvar arkasından
olay.put(kumas(.35), W('A03', 'kaçış'), .2)
yatak_koy(kalabalik, P('P005') + .2, P('P006'), .35, uzak=.95, fi=.4, fo=.4, pan=.4)          # v2: kahkaha yerine odanın dışından boğuk uğultu
olay.put(vurus(65, .6, .6, .7), W('A06', 'yıl'))                                      # damga
yatak_koy(kalabalik, P('P007a'), W('A08', 'ben'), 1.0, uzak=.5, yogun=1.5)
olay.put(kagit_kaldir(.6), W('A07', 'ölecek'))
yatak_koy(kalabalik, W('A08', 'ben'), P('P008') + .3, .35, uzak=.85, fi=.4)          # uğultu kısılır
yatak_koy(dalga, P('P008'), E('A09'), 1.0, fo=.3)
olay.put(yelken(.6), W('A09', 'gemiye'), .3)
SAYFA_SUS = [(E('A09'), P('P009')), (E('D10'), P('P045')), (E('I01'), P('P112')), (E('J09'), P('P134')), (E('K01'), P('P141'))]
for a, b in SAYFA_SUS: olay.put(sayfa(.7), a + .05, .1)

# B · KUMDA ÜÇ KIZ
yatak_koy(ruzgar, P('P009'), P('P011'), .9)
yatak_koy(kalabalik, P('P011'), P('P012'), .3, uzak=.9)
olay.put(kagit_kaldir(.55), W('B03', 'ölmüş'))
olay.put(adimlar(5, .55, .25), P('P013') + .3, .2)
olay.put(sikke(.4), W('B04', 'rüşvetle'), .2)
yatak_koy(kalabalik, P('P014'), P('P016'), .9, uzak=.35, yogun=1.5)
olay.put(nal(P('P016') - P('P014'), v=.35), P('P014'), -.2)
bagiris(HEY, W('B05', 'yeşiller'), kisi=50, v=.3, dagilim=.08, pan=-.6, genis=.35)  # iki ayrı tezahürat
bagiris(HEY, W('B05', 'maviler') + .05, kisi=50, v=.3, dagilim=.08, pan=.6, genis=.35)
yatak_koy(kalabalik, P('P016'), P('P019a'), .45, uzak=.75)                           # uğultu soğur
olay.put(metal(.35, 1500, .4), P('P016:2') + .3, .3)                                   # P018 boş kancanın tıkırtısı
olay.put(ayi(.35), W('B07', 'ayı') - .05, -.3)                                          # v2: kafes planında, `ayı bakıcısı` sözüyle
olay.put(kalem(1.2, .9), W('B09', 'tarihçi'), .15)
olay.put(damla(.35), P('P020') + .4, .2)
yatak_koy(kalabalik, P('P021'), P('P022'), .45, uzak=.95)                             # boğuk
# C · SAHNE
yatak_koy(kalabalik, P('P023') + .3, P('P024') - .55, .45, uzak=.8, fi=.6, fo=.25, pan=-.3)   # v2: kahkaha yerine boğuk salon uğultusu; ≈1:26,6'da biter
yatak_koy(kent, P('P024'), P('P025'), .8); olay.put(adimlar(6, .5, .22), P('P024') + .2, -.2)
olay.put(sayfa(.4), P('P025') + .3); olay.put(vurus(120, .45, .4, .8), W('C04', 'yayımlamayacak'), 0); olay.put(halat(.2), W('C04', 'yayımlamayacak') + .5)
yatak_koy(ruzgar, P('P026'), P('P027'), .8); olay.put(kalem(1.0, .6), P('P026') + 1.0)
yatak_koy(dalga, P('P027'), P('P028'), .9)
olay.put(adimlar(5, .55, .22), P('P028') + .2); olay.put(kalem(.8, .5), W('C06', 'dönüyor'))
# D · JÜSTİNYEN
yatak_koy(ruzgar, P('P030'), P('P031'), .6); olay.put(kus(.18), P('P030') + .6, .4)
olay.put(adimlar(6, .55, .22), P('P031') + .2); olay.put(adimlar(9, .48, .25), P('P032') + .2)
bagiris(HEY, W('D02', 'ilan'), kisi=40, v=.22, dagilim=.1, genis=.8)                 # kalabalık bir kez
olay.put(sayfa(.4), P('P034') + .3)
olay.put(kapi(.6), W('D05', 'kapatıyor')); olay.put(surgu(.5), W('D05', 'kapatıyor') + .45, .2)
olay.put(surgu(.5), P('P038') + .4, -.2)
olay.put(kagit_kaldir(.5), W('D07', 'ölüyor')); olay.put(metal(.4, 700, .5), W('D07', 'yasa')); olay.put(metal(.35, 850, .5), W('D07', 'yasa') + .14, .2)
olay.put(kumas(.3), P('P040') + .1); olay.put(kapi(.35), P('P040') + .9)
olay.put(vurus(90, .5, .5, .6), W('D08', 'isteğiyle'))                                # mühür
olay.put(vurus(65, .55, .6, .7), W('D09', 'taç'))                                       # damga
yatak_koy(kalabalik, P('P044'), E('D10'), .4, uzak=.85, fo=.25)
# E · İSYAN
yatak_koy(ruzgar, P('P045'), P('P050'), 1.1, soguk=True)
olay.put(vurus(150, .42, .4, 1.2), W('E03', 'çöküyor'), -.1); olay.put(vurus(90, .28, .5, .8), W('E03', 'düşüyor'), .1)   # v2: −3 dB
olay.put(adimlar(4, .6, .2), P('P047') + 3.5)
yatak_koy(dalga, P('P048'), P('P049'), .5, per=3); olay.put(kumas(.25), P('P048') + .4)
olay.put(metal(.35, 600, .6), W('E05', 'kuşatıyor'), .3); olay.put(metal(.25, 720, .5), W('E05', 'kuşatıyor') + .3, -.3)
yatak_koy(kalabalik, P('P050'), P('P050:1'), .6, uzak=.6)
olay.put(yelken(.3), P('P050') + .3, .3); olay.put(nal(2.0, v=.25), P('P050') + .4)
yatak_koy(kalabalik, P('P050:1'), P('P055'), 1.1, uzak=.3, yogun=2)                    # kalabalık yükselir
# v2: "affet" kısa, kopuk haykırışlar: iki tribün düzensiz aralıklarla, küçük öbekler; uzun ünlü yok
for k in range(7):
    bagiris(AFFET, P('P052') + .3 + k * .52 + rng.uniform(-.12, .12), kisi=int(rng.uniform(14, 24)), v=.24, dagilim=.09, pan=(-.6, .6)[k % 2], genis=.3)
bagiris(AFFET, W('E07', 'affet') - .05, kisi=70, v=.36, dagilim=.09, genis=.9)
olay.put(nal(P('P053:1') - P('P053'), bpm=210, v=.3), P('P053'))
for k, t in enumerate(np.linspace(P('P053') + .4, P('P053:1') - .3, 5)): olay.put(kazima(.35, .9), t, .3)   # çentik kazıma
olay.put(kazima(.6, 1.1), P('P053:1') + .1, .3)
yatak_koy(kalabalik, P('P055'), W('E09', 'nika') + .2, .5, uzak=.7)                    # gerilim, sessizleşme
bagiris(NIKA, W('E09', 'nika') - .1, kisi=200, v=.75, dagilim=.08, genis=1.0, kadin=.15)   # TEK BÜYÜK "NİKA!"
yatak_koy(kalabalik, W('E09', 'nika') + .3, P('P059'), 1.4, uzak=.2, yogun=2.5, fi=.2)
yatak_koy(alev, P('P057'), P('P060'), 1.0, fi=1.0)
olay.put(vurus(40, 1.0, 2.0, 1.5), P('P057:1') + .7, 0); olay.put(alev(2.5, 1.5), P('P057:1') + .8)   # çatı çöküşü
yatak_koy(alev, P('P059'), P('P060'), .6)
yatak_koy(kalabalik, P('P060'), P('P062'), .7, uzak=.85)                               # kapı arkasından
yatak_koy(kalabalik, P('P062'), P('P065'), 1.1, uzak=.4, yogun=2)
olay.put(metal(.3, 640, .6), P('P063') + .4, -.3); olay.put(adimlar(6, .45, .22), P('P063') + .3)
olay.put(metal(.45, 560, .8), W('E13', 'saldırıyor'), .3); olay.put(metal(.35, 760, .6), W('E13', 'saldırıyor') + .25, -.3)
olay.put(kapi(.7), P('P065') + .3); yatak_koy(alev, W('E14', 'evini') - .3, P('P066'), .8)
# F · İNCİL VE GERDANLIK
yatak_koy(kalabalik, P('P066'), P('P068'), .45, uzak=.6)
yatak_koy(kalabalik, P('P068'), P('P069'), .25, uzak=.8)                               # uğultu düşer
bagiris(HIPATIOS, W('F04', 'hipatyos') - .05, kisi=110, v=.45, dagilim=.09, genis=.9)
yatak_koy(kandil, P('P070'), P('P071'), 1.0); olay.put(adimlar(4, .7, .15), P('P071') + .4, -.4)
yatak_koy(kalabalik, P('P072'), P('P074'), .5, uzak=.6)
olay.put(kagit_yirt(.6), W('F06', 'bırakmamaya'), .1)
olay.put(metal(.3, 2600, .8), W('F07', 'gerdanlık'), .2)
yatak_koy(kalabalik, P('P074'), P('P075'), 1.2, uzak=.3, yogun=2, fo=.05)
bagiris(HEY, P('P074') + .5, kisi=60, v=.3, dagilim=.12, genis=1.0)                  # zafer sesi
# G · KONSEY
yatak_koy(kalabalik, P('P076'), W('G03', 'kadın'), .53, uzak=.92, fo=1.5)            # v2: +2,5 dB, P078'e kadar asılı
yatak_koy(ruzgar, P('P077'), P('P080'), .7)
olay.put(adimlar(4, .6, .2), P('P079') + .3); olay.put(kapi(.45), Pson('P079') - .6)
yatak_koy(kandil, P('P081'), P('P082'), .8)
olay.put(vurus(110, .45, .4, .9), P('P082') + .25); olay.put(sikke(.3, 5), P('P082') + .3); olay.put(kumas(.35), P('P082') + 1.0)
olay.put(sikke(.25, 2), P('P084') + .3); yatak_koy(dalga, W('G08', 'deniz'), P('P086') + 1.2, .6, fo=1.0)
yatak_koy(oda, P('P087'), P('P091'), 1.0, fi=.05)                                       # oda sesi geri gelir
yatak_koy(kalabalik, P('P087') + .5, P('P091'), .2, uzak=.95)
olay.put(kagit_kay(.6), P('P088') + .3); olay.put(adimlar(5, .5, .2), P('P089') + .2)
olay.put(sikke(.35, 4), W('G12', 'altın'), .2); olay.put(kagit_yirt(.5), W('G12', 'çatlıyor'))
# H · HİPODROM
yatak_koy(ruzgar, P('P091'), P('P094'), .7); olay.put(metal(.2, 700, .5), P('P091') + 1.0, .4)
olay.put(metal(.2, 820, .5), P('P092') + .6, -.3); olay.put(yelken(.3), P('P092') + 1.5, .3)
olay.put(adimlar(6, .5, .22), P('P093') + .2); yatak_koy(kalabalik, P('P093'), P('P094'), .3, uzak=.9)
for i in range(3): olay.put(kapi(.45), W('H04', 'açın') - .9 + i * .3)               # kapıya vuruş; sessizlik
olay.put(tunc_kapi(.55), P('P095:1'))                                                   # P096 tunç kapı: darbe + 6:42,3–6:44,2 sürtünme
yatak_koy(ruzgar, P('P097') - .3, P('P098'), 1.1, fi=1.2, fo=.6, soguk=True); yatak_koy(alev, P('P097'), P('P098'), .7, fi=1.5, fo=.6)   # v2
olay.put(adimlar(8, .55, .2, tas=True), P('P097') + .3); olay.put(bant(rng.standard_normal(int(1.2 * SR)), 200, 3000) * np.exp(-T(1.2) * 3) * .08, W('H06', 'kül'))
olay.put(vurus(130, .7, .5, 1.2) + np.pad(metal(.3, 480, .3), (0, int(.2 * SR)))[:int(.5 * SR)], P('P098') + .3)   # kalkan
olay.put(metal(.4, 1400, 1.0), W('H07', 'çekiyor'), .2)
yatak_koy(kalabalik, P('P099'), P('P102'), .9, uzak=.4, yogun=2)
olay.put(kapi(.5), P('P100') + .3); olay.put(adimlar(6, .4, .25), P('P100') + .5)
olay.put(kagit_kay(.5), P('P102') + .3)
yatak_koy(kalabalik, P('P102'), P('P104'), 1.3, uzak=.3, yogun=2.5, fo=.03)              # uğultu sıkışır, P104'te kesilir
for i in range(3): olay.put(kagit_kaldir(.45 - i * .08), P('P104') + .2 + i * 1.0)    # üç dalga
olay.put(kagit_kay(.4), P('P105') + .3)                                                 # kâğıt yapışma
yatak_koy(ruzgar, P('P105:1'), P('P107'), .6)
olay.put(kagit_kaldir(.5), W('H11', 'onda'))
olay.put(kagit_kaldir(.4), W('H12', 'öldürülüyor')); olay.put(metal(.25, 1700, .5), W('H12', 'öldürülüyor') + .8, .2)
olay.put(bant(rng.standard_normal(int(1.0 * SR)), 300, 4000) * np.exp(-T(1.0) * 5) * .12, W('H12', 'atılıyor'), -.2)   # su
# I · OTUZ BEŞ GÜN SONRA
yatak_koy(ruzgar, P('P109'), E('I01'), .7, fo=.1); olay.put(kus(.18), P('P109') + .5, .4)
olay.put(kazima(1.6, .6), P('P109:1') + .1); olay.put(vurus(70, .5, .5, .5), W('I01', 'yanan'))
cekic(P('P111') + .1, n=5, ara=.38, v=.5)
# J · GİZLİ KİTAP
yatak_koy(kent, P('P113'), P('P114'), .5)
yatak_koy(kalabalik, P('P114'), P('P116'), .4, uzak=.7)                                # kalabalık iç sesi (yankılı)
olay.put(adimlar(6, .5, .2, tas=True), P('P116:1') + .1)
olay.put(kalem(1.0, .5), P('P118') + .3); yatak_koy(kalabalik, W('J01', 'jüstinyen') - .2, W('J01', 'jüstinyen') + 1.4, .3, uzak=.9, fi=.3, fo=.4, pan=-.5); yatak_koy(kalabalik, W('J01', 'teodora') - .2, W('J01', 'teodora') + 1.4, .3, uzak=.9, fi=.3, fo=.4, pan=.5)
yatak_koy(kandil, P('P119'), P('P120'), .7); olay.put(sayfa(.3), P('P119') + 1.5)
yatak_koy(kalabalik, P('P120'), P('P121'), .25, uzak=.9)
olay.put(halat(.2), P('P121') + .3); olay.put(kagit_kay(.4), P('P121') + 1.5)
# v2: fısıltı kaldırıldı (P122, P124)
olay.put(kagit_kay(.6), W('J05', 'kalkıp')); yatak_koy(kandil, P('P125'), P('P126'), .7)
olay.put(tik(.3, 1500, .03), P('P126') + .3); olay.put(kalem(1.2, .5), P('P126:1') + .2)
yatak_koy(oda, P('P128'), P('P129'), 1.0); yatak_koy(kent, P('P128'), P('P129'), .3)
yatak_koy(dalga, P('P129'), P('P131'), .7); olay.put(adimlar(5, .55, .18), P('P130') + 2.0)
olay.put(vurus(140, .6, .4, 1.4), W('J09', 'atlamış') + .3, .2)                         # kepenk çarpar
olay.put(bant(rng.standard_normal(int(1 * SR)), 2000, 8000) * np.exp(-T(1) * 4) * .03, P('P134') + .5)   # toz
olay.put(vurus(85, .7, .6, .9), W('J10', 'baskı'))                                     # pres
olay.put(damla(.3), P('P136:1') + .3)
olay.put(metal(.2, 2300, .3), W('J12', 'mozaik')); olay.put(metal(.15, 2700, .3), W('J12', 'mozaik') + .2, .3)
# K · KEFEN
yatak_koy(dalga, P('P141'), P('P142') + 1.5, .6, fo=1.2)
yatak_koy(kalabalik, P('P141') + .5, P('P141:1'), .25, uzak=.95)                       # kuşatma uzak
olay.put(kalem(1.2, .5), P('P143') + .8)
yatak_koy(kandil, P('P144'), P('P145'), .6); olay.put(sayfa(.35), P('P144') + .5); olay.put(kagit_kay(.35), P('P144:1') + .2)
olay.put(kagit_yirt(.5), W('K05', 'ince'))
olay.put(kazima(1.3, .7), P('P146') + .2)                                               # kazıma; sessizlik
# L · KAPANIŞ
yatak_koy(dalga, P('P147'), P('P148'), .8)
yatak_koy(ruzgar, P('P148'), P('P149'), .7)
yatak_koy(kent, P('P149'), P('P150a'), .7)
yatak_koy(dalga, P('P150a'), D, .67, fi=2.5, fo=.02, kopuk=.35)                      # v2: tiz köpük yumuşak, −2,5 dB
olay.put(fener_yak(.5), P('P150b') - .2, -.2)                                            # fener yanması (yalnız P150)
yatak_koy(kandil, P('P150b'), D, .9, fo=.02)

# ── karıştır: yankı, sessizlik maskeleri, sonda kararma ──
Ly = yatak.L.copy(); Ry = yatak.R.copy()
Lo = yanki(olay.L, 1.4, .3, .85, .22, seed=21); Ro = yanki(olay.R, 1.4, .3, .85, .22, seed=22)
# v2: bağırışlara katedral kuyruğu yok: kısa açık hava yankısı + taş tribünden iki geri sekme (110 ve 235 ms, tizi kırpılmış)
def tribun(x, seed):
    y = yanki(x, .6, .12, 1.0, .16, seed=seed, on=.01)
    for gec, g, hi in ((.11, .35, 3500), (.235, .18, 2500)):
        i = int(gec * SR); e = np.zeros_like(y); e[i:] = x[:-i]
        y += (bant(e, 150, hi) * g).astype(np.float32) if len(e) < (1 << 22) else 0
    return y
def tribun_b(x, seed):   # uzun izde bloklarla (bant FFT'si için)
    out = np.zeros_like(x); B = 1 << 21; pad = int(.5 * SR)
    nz = np.flatnonzero(np.abs(x) > 1e-7)
    if len(nz) == 0: return out
    for s0 in range((nz[0] // B) * B, nz[-1] + 1, B):
        a0 = max(0, s0 - pad); seg = x[a0:s0 + B]
        if not np.any(seg): continue
        y = tribun(seg, seed); out[s0:s0 + B] = y[s0 - a0:s0 - a0 + len(out[s0:s0 + B])]
    return out
Lb = tribun_b(bag.L, 31); Rb = tribun_b(bag.R, 32)
# v2: NİKA! kuyruğu "yani yen"i örtmesin: `yani`de 0,3 sn içinde −9 dB, 1–3 kHz'te −6 dB çukur
ty = W('E09', 'yani') - .03; ia, ib = int((ty - .1) * SR), int((ty + 3.0) * SR)
g = np.ones(ib - ia, np.float32); tt = np.arange(ib - ia) / SR - .1
g = np.where(tt < 0, 1, np.where(tt < .3, 10 ** (-9 * (tt / .3) / 20), 10 ** (-9 / 20))).astype(np.float32)
cf = np.clip((tt + .05) / .15, 0, 1)
for X in (Lb, Rb):
    seg = X[ia:ib].copy(); X[ia:ib] = (seg * (1 - cf) + oyuk(seg, 1000, 3000, -6) * cf) * g
def maske(araliklar, fi=.08, fo=.05):
    m = np.ones(N, np.float32)
    for a, b in araliklar:
        ia, ib = int(a * SR), int(b * SR); f1 = int(fi * SR); f2 = int(fo * SR)
        m[ia:ib] = 0; m[max(0, ia - f1):ia] *= np.linspace(1, 0, ia - max(0, ia - f1)); m[ib:ib + f2] *= np.linspace(0, 1, min(f2, N - ib))
    return m
sus = [(a + .3, b - .005) for _, a, b in SESSIZ]   # v2: `kefendir`den sonra 0,3 sn doğal sönüş, sonra sessizlik (oda tonu miks.py'de)
my = maske(sus + SAYFA_SUS + [(P('P104') + .1, P('P105') + .3)], .3)   # ortam: kefen sessizlikleri, sayfa çevirmeleri, P104 sonrası
mo = maske(sus, .3, .005)
son = np.ones(N, np.float32); g0 = int((FILM_SURE - 1.0) * SR); son[g0:] = 10 ** (-60 * np.linspace(0, 1, N - g0) / 20)   # v2: üstel kararma
L = (Ly * my + (Lo + Lb) * mo) * son; R = (Ry * my + (Ro + Rb) * mo) * son
pk = max(np.abs(L).max(), np.abs(R).max()); L /= pk / .8; R /= pk / .8
yaz(CIKTI / 'efekt.wav', L, R)
x = (L + R) / 2; db = saniye_db(x)
print('efekt.wav %.2f sn; düzey medyan %.1f dBFS; −60 dB üstü saniye %d / %d' % (N / SR, np.median(db), (db > -60).sum(), len(db)))
for ad, a, b in SESSIZ:
    seg = x[int((a + .3) * SR):int((b - .01) * SR)]; print('  %s: sönüşten sonra efekt tepe %.1f dBFS' % (ad, 20 * np.log10(np.abs(seg).max() + 1e-12)))
open(CIKTI / 'efekt_duzey.txt', 'w').write('\n'.join('%d %.1f' % (i, v) for i, v in enumerate(db)))
