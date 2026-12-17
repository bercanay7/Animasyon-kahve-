"""Yeniden kurgu (16 Aralık): kilitli filmin müzik ve efekt izleri (ses/muzik.py, ses/efekt.py; eski zamanla) yeni sıraya
görüntüyle aynı zaman eşlemesiyle (zaman/yeni.js, tools/yeniden_diz.py) taşınır. Ses görüntüye kilitli kalır; kredi yok.
- Her parça eski izden hız 1 ile alınır (perde değişmez). Eski zamanda sıçrayan eklemde geçiş: büyük sıçramada (> 0,5 sn) müzikte
  0,45 sn eşit güçlü çapraz geçiş, efektte 0,04 sn; küçük sıçramada (boşluk gerilmesi) 0,04 sn.
- Müzik araya sokulan kısa planlarda (tools/yeniden.json 'ekle') sıçramaz: o aralık çevresiyle doğrusal sürer.
- Müzik yeni cümle Y2'de beş pencereye bölünmez: P029'dan (Jüstinyen'le tanışma) tek parça sürer.
Girdi: SES_ESKI klasöründe muzik.wav, efekt.wav (kilitli sha: muzik 3a624b0d…, efekt 52a17caa…). Çıktı: SES_CIKTI klasörüne aynı adlarla.
Kullanım: SES_ESKI=<eski izler> SES_CIKTI=<yeni> python3 ses/yeniden_ses.py"""
import json, re, os, sys, wave
from pathlib import Path
import numpy as np
SR = 48000
FILM = Path(__file__).resolve().parent.parent
ESKI = Path(os.environ['SES_ESKI']); CIKTI = Path(os.environ['SES_CIKTI']); CIKTI.mkdir(parents=True, exist_ok=True)
Y = (FILM / 'zaman' / 'yeni.js').read_text(encoding='utf-8')
WARP = json.loads(re.search(r'window\.WARP = (\[.*?\]);', Y, re.S).group(1)); DUR = float(re.search(r'window\.WARP_DUR = ([\d.]+)', Y).group(1))
FILMJ = {p['id']: p for p in json.load(open(FILM / 'zaman' / 'eski' / 'film.json'))['planlar']}

def oku(p):
    with wave.open(str(p)) as w:
        n, ch = w.getnframes(), w.getnchannels(); assert w.getframerate() == SR
        x = np.frombuffer(w.readframes(n), np.int16 if w.getsampwidth() == 2 else np.int32).astype(np.float32)
        x /= 32768 if w.getsampwidth() == 2 else 2 ** 31
    return x.reshape(-1, ch)
def yaz(p, x):
    with wave.open(str(p), 'wb') as w:
        w.setnchannels(x.shape[1]); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())

def muzik_haritasi(P):
    Q = [list(p) for p in P]
    for k, p in enumerate(Q):   # araya sokulan: komşularının arasında doğrusal
        if p[4].startswith('ekle') and 0 < k < len(Q) - 1: p[2], p[3] = Q[k - 1][3], Q[k + 1][2]
    out = []; k = 0
    while k < len(Q):
        p = Q[k]
        if p[4].startswith('Y2:'):
            j = k
            while j + 1 < len(Q) and Q[j + 1][4].startswith('Y2:'): j += 1
            o0 = FILMJ['P029']['bas']; out.append([p[0], Q[j][1], o0, o0 + Q[j][1] - p[0], 'Y2 müzik']); k = j + 1; continue
        out.append(p); k += 1
    return out

def tasi(x, P, buyuk_xf, kucuk_xf=.04):
    n = int(round(DUR * SR)); out = np.zeros((n, x.shape[1]), np.float32)
    def al(o, L):   # eski izden [o, o+L) (sınır dışı sıfır)
        a = int(round(o * SR)); seg = np.zeros((L, x.shape[1]), np.float32)
        lo, hi = max(0, a), min(len(x), a + L)
        if hi > lo: seg[lo - a:hi - a] = x[lo:hi]
        return seg
    sicrama = 0
    for k, p in enumerate(P):
        n0, n1, o0 = p[0], p[1], p[2]
        onceki = P[k - 1] if k else None
        d = abs(o0 - (onceki[2] + (onceki[1] - onceki[0]))) if onceki else 0   # hız 1 ile alınan önceki parçanın bittiği eski an
        xf = 0 if d < .002 else (buyuk_xf if abs(o0 - onceki[3]) > .5 else kucuk_xf)
        a = int(round(n0 * SR)); b = min(n, int(round(n1 * SR))); X = int(xf * SR)
        if xf:   # eşit güçlü: önceki parçanın kuyruğu (eski izde devamı) söner, bu parça başı (öncesinden) yükselir
            sicrama += 1; c = np.linspace(0, np.pi / 2, X)[:, None]
            kuy = al(onceki[2] + (onceki[1] - onceki[0]) - xf / 2, X) * np.cos(c).astype(np.float32)
            bas = al(o0 - xf / 2, X) * np.sin(c).astype(np.float32)
            seg = kuy + bas; s0 = a - X // 2
            if s0 < 0: seg = seg[-s0:]; s0 = 0
            seg = seg[:n - s0]; out[s0:s0 + len(seg)] = seg
            a2 = a + X - X // 2
            if b > a2: out[a2:b] = al(o0 + (a2 - a) / SR, b - a2)
        else:
            if b > a: out[a:b] = al(o0, b - a)
    return out, sicrama

mu, ef = oku(ESKI / 'muzik.wav'), oku(ESKI / 'efekt.wav')
mY, s1 = tasi(mu, muzik_haritasi(WARP), .45); eY, s2 = tasi(ef, WARP, .04)
yaz(CIKTI / 'muzik.wav', mY); yaz(CIKTI / 'efekt.wav', eY)
print(f'yeni süre {DUR:.2f} sn; müzik {s1} geçiş, efekt {s2} geçiş → {CIKTI}')
