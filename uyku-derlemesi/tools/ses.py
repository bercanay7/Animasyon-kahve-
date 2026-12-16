#!/usr/bin/env python3
"""Geçiş kliplerinin sesi: Emrullah (vo/G*.mp3) + çok hafif pad; G6'da ses bitince ~150 sn uyku müziği ve sönen ateş çıtırtısı.
Kendi sentezimiz (numpy; örnek ses yok, indirme yok, ücretli üretim yok). Telifli müzik yok.
    python3 uyku-derlemesi/tools/ses.py  → uyku-derlemesi/cikti/ses/G0..G6.wav (48 kHz stereo; depoya girmez)
Düzey: ses (konuşma) her klipte −18 LUFS'a çekilir (montajın hedefi); pad konuşmanın ~22 dB altında, cümle aralarında biraz kabarır.
Her müzik üretiminden sonra saniye saniye düzey eğrisi basılır (Dorian dersi: miks LUFS'u müziğin yokluğunu göstermez)."""
import json, re, subprocess, wave
from pathlib import Path
import numpy as np

KOK = Path(__file__).resolve().parent.parent
OUT = KOK / 'cikti' / 'ses'
SR = 48000
Z = json.loads((KOK / 'zaman.json').read_text(encoding='utf-8'))
LEAD = Z['LEAD']
HEDEF = -18.0


def oku(f):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(f), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def lufs_dosya(f):
    err = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(f), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', err)[-1])


def hz(m):                                   # MIDI → Hz
    return 440 * 2 ** ((m - 69) / 12)


def yanki(x, sure=4.5, kuru=.55, tohum=3):
    r = np.random.default_rng(tohum); n = int(sure * SR); t = np.arange(n) / SR
    ir = r.normal(0, 1, n) * np.exp(-t * 1.6) * .012; ir[0] = 0
    m = 1 << int(np.ceil(np.log2(len(x) + n)))
    return kuru * x + np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(ir, m), m)[:len(x)]


def alcak(x, fc):                            # FFT ile yumuşak alçak geçiren (sıfır fazlı)
    n = len(x); m = 1 << int(np.ceil(np.log2(n + 1))); X = np.fft.rfft(x, m); f = np.fft.rfftfreq(m, 1 / SR)
    return np.fft.irfft(X / np.sqrt(1 + (f / fc) ** 4), m)[:n]


def pad(N, tohum, akor=(38, 45, 50, 52, 57)):
    """yumuşak dron: D2 A2 D3 E3 A3 (açık beşliler, sus2; yatıştırıcı, çözülmemiş ama gergin değil)"""
    r = np.random.default_rng(tohum); t = np.arange(N) / SR; s = np.zeros(N)
    for i, m in enumerate(akor):
        f = hz(m); lfo = .55 + .45 * np.sin(2 * np.pi * (.031 + .013 * i) * t + r.random() * 6)
        for k, a in ((1, 1), (2, .28), (3, .08)):
            s += a * lfo * np.sin(2 * np.pi * f * k * t * (1 + .0008 * np.sin(.2 * t + i)) + r.random() * 6) / (1 + .25 * i)
    nf = alcak(r.normal(0, 1, N), 500) * (.5 + .5 * np.sin(2 * np.pi * .05 * t)) * .6   # nefes gibi hışırtı
    return s + nf


def lir(m, dur, v, parlak=.8, tohum=0):
    r = np.random.default_rng(tohum); f = hz(m); t = np.arange(int(dur * SR)) / SR; s = np.zeros_like(t)
    for k in range(1, 7):
        fk = f * k * (1 + .0005 * k * k)
        s += (1 / k ** (1.6 / parlak)) * np.exp(-t * (.9 + .7 * k) / max(.6, dur / 4)) * np.sin(2 * np.pi * fk * t + r.random() * 6)
    return s * np.minimum(1, t / .012) * v                     # yumuşak tırnak (sert atak yok)


def citirti(N, guc, tohum=11):
    """ateş çıtırtısı: seyrek, kısık tıklar + alçak hışırtı; guc(t) dizisiyle söner"""
    r = np.random.default_rng(tohum); s = alcak(r.normal(0, 1, N), 900) * .25
    n_tik = int(N / SR * 3.2)
    for _ in range(n_tik):
        i = int(r.random() * N); L = int(SR * (.004 + .01 * r.random()))
        if i + L >= N: continue
        s[i:i + L] += r.normal(0, 1, L) * np.exp(-np.arange(L) / (L / 4)) * (.4 + 1.2 * r.random())
    return s * guc


def rms_db(x):
    n = len(x) // SR; b = x[:n * SR].reshape(n, SR)
    return 20 * np.log10(np.sqrt(np.mean(b ** 2, 1)) + 1e-9)


def eğri_bas(ad, x):
    db = rms_db(x)
    print(f'  {ad}: medyan {np.median(db):.1f} dBFS | −60 dB üstü saniye {(db > -60).sum()}/{len(db)} | −40 üstü {(db > -40).sum()}')
    print('    saniye saniye (dBFS): ' + ' '.join(f'{v:.0f}' for v in db))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for i, (gid, g) in enumerate(Z['gecisler'].items()):
        D = g['klip_suresi']; N = int(round(D * SR)); t = np.arange(N) / SR
        f = KOK / 'vo' / f'{gid}.mp3'
        vo = oku(f); I = lufs_dosya(f); vo *= 10 ** ((HEDEF - I) / 20)
        ses = np.zeros(N); a = int(LEAD * SR); ses[a:a + len(vo)] += vo[:N - a]
        # pad: konuşma sürerken alçak (konuşmanın ~22 dB altı), aralarda ve uçlarda biraz kabarır
        konus = np.zeros(N)
        for p in g['ifadeler']: konus[int((LEAD + p['s'] - .2) * SR):int((LEAD + p['e'] + .3) * SR)] = 1
        k = int(.4 * SR); cs = np.concatenate([[0], np.cumsum(konus)]); i0 = np.clip(np.arange(N) - k // 2, 0, N); i1 = np.clip(np.arange(N) + k // 2, 0, N); duk = (cs[i1] - cs[i0]) / k   # kayan ortalama
        P = pad(N, 100 + i)
        P = P / (np.sqrt(np.mean(P ** 2)) + 1e-9) * 10 ** (-40 / 20)          # pad RMS ≈ −40 dBFS
        P *= 10 ** ((-3 * duk) / 20)
        if gid == 'G6':
            sesSon = LEAD + g['ses_suresi']; KARA = D - 10
            # uyku müziği: D majör pentatonik, seyrekleşen yavaş lir notaları + pad; ses bittikten sonra kabarır, karanlıkla söner
            r = np.random.default_rng(66); M = np.zeros(N)
            motif = [62, 66, 69, 71, 69, 66, 64, 62, 57, 62, 64, 66, 64, 62]
            tt, j = LEAD + 2.0, 0
            while tt < KARA - 6:
                aralik = 1.9 + 1.6 * (tt / KARA) + .5 * r.random()        # zamanla seyrekleşir
                m = motif[j % len(motif)] - (12 if (j // len(motif)) % 2 else 0)
                L = lir(m, 6.0, .32 + .1 * r.random(), .7, tohum=j)
                b = int(tt * SR); M[b:b + len(L)] += L[:N - b]
                if j % 4 == 0: L2 = lir(m - 12, 7, .18, .6, tohum=500 + j); M[b:b + len(L2)] += L2[:N - b]
                tt += aralik; j += 1
            M = yanki(M, 5.0, .5)
            M = M / (np.sqrt(np.mean(M[int(sesSon * SR):int((KARA - 20) * SR)] ** 2)) + 1e-9) * 10 ** (-30 / 20)
            gir = np.clip((t - (LEAD + 1.0)) / 6.0, 0, 1)                     # ses varken alçak, sonra kabarır
            gir = .35 + .65 * np.clip((t - (sesSon - .5)) / 5, 0, 1) * gir
            son = np.clip((KARA - 2 - t) / 55, 0, 1) ** 1.5                    # karanlıkla söner, son 10 sn sessiz
            M *= gir * son
            P *= (1 + 1.2 * np.clip((t - sesSon) / 8, 0, 1)) * son
            atesG = np.clip(1 - (t - (sesSon + 4)) / 120, 0, 1)
            C = citirti(N, atesG ** 1.3); C = C / (np.sqrt(np.mean(C[:int(60 * SR)] ** 2)) + 1e-9) * 10 ** (-44 / 20)
            muzik = M + P + C
        else:
            muzik = P
        # uçlarda yumuşak açılış ve kapanış (klip görüntüsüyle aynı)
        ac = np.clip(t / 1.2, 0, 1); kap = np.clip((D - t) / 1.6, 0, 1) if gid != 'G6' else 1
        muzik *= ac * kap
        L = ses + muzik * .97; Rr = ses + muzik * 1.03
        # stereo genişlik: pad'e hafif gecikme
        d = int(.011 * SR); Rr[d:] = ses[d:] + (muzik * 1.03)[:-d]
        pk = max(np.abs(L).max(), np.abs(Rr).max())
        if pk > .84: L *= .84 / pk; Rr *= .84 / pk                            # −1,5 dBTP payı
        out = (np.clip(np.stack([L, Rr], 1), -1, 1) * 32767).astype(np.int16)
        yol = OUT / f'{gid}.wav'
        with wave.open(str(yol), 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
        print(f'{gid}: {D:.2f} sn, ses {I:.1f} → {HEDEF:.0f} LUFS, miks {lufs_dosya(yol):.1f} LUFS → {yol.relative_to(KOK.parent)}')
        eğri_bas('müzik/pad', muzik)


if __name__ == '__main__':
    main()
