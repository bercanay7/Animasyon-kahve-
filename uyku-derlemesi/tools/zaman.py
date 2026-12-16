#!/usr/bin/env python3
"""Geçiş seslerinden sözcük zamanları (kelime zamanı yok; Whisper yok, Scribe kredili).
Yöntem: ffmpeg silencedetect ile konuşma parçaları bulunur; sözcükler parçalara dinamik programlamayla dağıtılır
(her parçanın harf/saniye hızı ortalamaya yakın olsun, bölme noktası tercihen noktalamada olsun); parça içinde
sözcük süresi harf sayısıyla orantılı. Sonuç yaklaşık bir sözcük zamanıdır (±0,2 sn); parça sınırları ölçümdür.
    python3 uyku-derlemesi/tools/zaman.py  → uyku-derlemesi/zaman.json (+ zaman.js: window.ZAMAN, sayfa için)
Ölçülen parçaların metne eşlenişi ekrana basılır; kulakla bir kez dinleyip doğrulayın."""
import json, re, subprocess
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
LEAD, TAIL, G6_TAIL = 1.5, 2.0, 150.0          # baş ve son pay (sn); G6: ses bitince ~150 sn ateş


def sure(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)],
                                capture_output=True, text=True).stdout)


def parcalar(f, esik='-40dB', d=0.15):
    err = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(f), '-af', f'silencedetect=noise={esik}:d={d}', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    bas = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', err)]
    son = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', err)]
    D = sure(f)
    ses = []; t = 0.0
    for a, b in zip(bas, son + [D] * (len(bas) - len(son))):
        if a - t > 0.08: ses.append([round(t, 3), round(a, 3)])
        t = b
    if D - t > 0.08: ses.append([round(t, 3), round(D, 3)])
    return ses, D


def dagit(kelimeler, ses):
    """kelimeleri len(ses) parçaya böl: DP, maliyet = hız sapması + noktalama dışı bölme cezası"""
    n, m = len(kelimeler), len(ses)
    harf = [len(re.sub(r'\W', '', k)) + 1 for k in kelimeler]
    top_h = sum(harf); top_s = sum(b - a for a, b in ses); hiz = top_h / top_s
    on = [0]
    for h in harf: on.append(on[-1] + h)
    noktali = [bool(re.search(r'[.,;:!?…]$', k)) for k in kelimeler]
    INF = 1e18
    C = [[INF] * (n + 1) for _ in range(m + 1)]; P = [[0] * (n + 1) for _ in range(m + 1)]
    C[0][0] = 0
    for j in range(1, m + 1):
        d = ses[j - 1][1] - ses[j - 1][0]
        for i in range(j, n + 1):
            for k in range(j - 1, i):
                if C[j - 1][k] >= INF: continue
                h = on[i] - on[k]
                c = C[j - 1][k] + ((h / d - hiz) / hiz) ** 2 * d + (0 if (i == n or noktali[i - 1]) else 0.6)
                if c < C[j][i]: C[j][i] = c; P[j][i] = k
    sinir = [n]
    for j in range(m, 0, -1): sinir.append(P[j][sinir[-1]])
    sinir = sinir[::-1]
    out = []
    for j in range(m):
        a, b = ses[j]; ks = list(range(sinir[j], sinir[j + 1])); hh = sum(harf[k] for k in ks); t = a
        for k in ks:
            dt = (b - a) * harf[k] / hh
            out.append({'w': kelimeler[k], 's': round(t, 3), 'e': round(t + dt, 3), 'p': j}); t += dt
    return out


def main():
    gec = json.loads((KOK / 'gecisler.json').read_text(encoding='utf-8'))
    Z = {'LEAD': LEAD, 'TAIL': TAIL, 'G6_TAIL': G6_TAIL, 'gecisler': {}}
    for g in gec:
        f = KOK / 'vo' / f"{g['id']}.mp3"
        metin = re.sub(r'\[[^\]]*\]\s*', '', g['tts']).strip()
        ses, D = parcalar(f)
        kel = metin.split()
        w = dagit(kel, ses)
        ifade = []
        for j, (a, b) in enumerate(ses):
            ifade.append({'metin': ' '.join(x['w'] for x in w if x['p'] == j), 's': a, 'e': b})
        tail = G6_TAIL if g['id'] == 'G6' else TAIL
        Z['gecisler'][g['id']] = {'ses_suresi': round(D, 3), 'klip_suresi': round(LEAD + D + tail, 3), 'metin': metin,
                                  'ifadeler': ifade, 'sozcukler': [{k: x[k] for k in ('w', 's', 'e')} for x in w]}
        print(f"{g['id']}  ses {D:.2f} sn  klip {LEAD + D + tail:.2f} sn")
        for x in ifade: print(f"   {x['s']:6.2f}–{x['e']:6.2f}  {x['metin']}")
    (KOK / 'zaman.json').write_text(json.dumps(Z, ensure_ascii=False, indent=1), encoding='utf-8')
    (KOK / 'lib' / 'zaman.js').write_text('// tools/zaman.py üretir; elle düzenlenmez\nwindow.ZAMAN = ' + json.dumps(Z, ensure_ascii=False) + ';\n', encoding='utf-8')


if __name__ == '__main__':
    main()
