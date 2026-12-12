"""Ölçüm: python3 tools/olc.py <video.mp4> <planlar.json> [--rapor=çıktı.md]
1) SENKRON: her eylemin ölçüm bölgesinde (roi) iki kare arayla piksel değişim enerjisi; taban [t-1.0, t-0.25] medyanı + 4×MAD (en az 1.0).
   Görünür başlangıç = t-0.5'ten sonra enerjinin tabanı ilk aştığı an. Fark = başlangıç - kelime zamanı (ölçüt ±0,2 sn). Ekranın kendi akışı (kamera, gren) tabana girer.
2) DONMA: 96×54 bulanık gride 1 sn arayla fark < eşik (0,6) süren aralıklar (gren ve titreme küçültmeyle bastırılır).
3) EYLEMSİZ: kesme ya da sözcüğe bağlı eylem olmadan geçen en uzun süre (plan listesinden; ölçüt ≤ 5 sn).
4) ÖLÇEK: ardışık aynı ölçek.
5) VURGU: plan karelerinde (480 genişlik) vurgu renginin piksel alanı (küçük boyda okunur mu; < 25 piksel = kaybolur)."""
import json, subprocess, sys, os
import numpy as np
args = [a for a in sys.argv[1:] if not a.startswith('--')]
opt = dict(a[2:].split('=', 1) for a in sys.argv[1:] if a.startswith('--'))
vid, pj = args
L = json.load(open(pj)); shots = L['shots']; DUR = L['DUR']
w, h = 480, 270
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', vid, '-vf', f'scale={w}:{h},format=gray', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
F = []
while True:
    b = p.stdout.read(w * h)
    if len(b) < w * h: break
    F.append(np.frombuffer(b, np.uint8).reshape(h, w).astype(np.float32))
F = np.array(F); n = len(F); fps = 30.0
out = []
pr = lambda s='': (print(s), out.append(s))
pr(f'## Ölçüm: {os.path.basename(vid)} ({n} kare, {n / fps:.2f} sn)')
# 1) senkron
pr('\n### Senkron (görünür eylem başlangıcı − kelime zamanı)')
pr('| plan | eylem | kelime (sn) | görünür başlangıç (sn) | fark (sn) | sonuç |')
pr('|---|---|---|---|---|---|')
sk = []
for s in shots:
    for e in s['eylem']:
        if not e.get('roi'): continue
        x, y, rw, rh = [int(v / 4) for v in e['roi']]; x = max(0, x); y = max(0, y)
        t = e['t']; i0 = int((t - 1.2) * fps); i1 = min(n - 1, int((t + 1.2) * fps))
        if i0 < 2: i0 = 2
        en = np.array([np.abs(F[i, y:y + rh, x:x + rw] - F[i - 2, y:y + rh, x:x + rw]).mean() for i in range(i0, i1)])
        ts = np.arange(i0, i1) / fps - 1 / fps
        base = en[(ts >= t - 1.0) & (ts <= t - .25)]
        if len(base) < 4: base = en[:8]
        med = np.median(base); mad = np.median(np.abs(base - med)) * 1.4826
        th = med + max(4 * mad, 1.0)
        idx = np.where((ts >= t - .5) & (en > th))[0]
        if len(idx): t1 = ts[idx[0]]; d = t1 - t; ok = 'tamam' if abs(d) <= .2 else ('ERKEN' if d < 0 else 'GEÇ'); sk.append(d)
        else: t1 = None; d = None; ok = 'görünmedi'
        pr(f"| {s['id']} | {e['ad']} | {t:.2f} | {'—' if t1 is None else f'{t1:.2f}'} | {'—' if d is None else f'{d:+.2f}'} | {ok} |")
if sk: pr(f'\nOrtalama mutlak fark {np.mean(np.abs(sk)):.2f} sn; ±0,2 içinde {sum(abs(d) <= .2 for d in sk)}/{len(sk)}')
# 2) donma
G = 30; small = F.reshape(n, 54, 5, 96, 5).mean(axis=(2, 4))
d = np.array([np.abs(small[i] - small[i - G]).mean() for i in range(G, n)]); td = np.arange(G, n) / fps
thr = float(opt.get('esik', .6)); low = d < thr; runs = []; i = 0
while i < len(low):
    if low[i]:
        j = i
        while j < len(low) and low[j]: j += 1
        if (j - i) / fps >= .8: runs.append((td[i] - 1, td[j - 1]))
        i = j
    else: i += 1
pr(f'\n### Donma (1 sn arayla fark < {thr}): medyan fark {np.median(d):.2f}')
pr('durgun aralık yok' if not runs else '; '.join(f'{a:.1f}–{b:.1f} sn ({b - a:.1f})' for a, b in runs))
# 3) eylemsiz
ev = sorted([s['at'] for s in shots] + [e['t'] for s in shots for e in s['eylem']] + [DUR])
gaps = [(ev[k + 1] - ev[k], ev[k], ev[k + 1]) for k in range(len(ev) - 1)]
g = max(gaps); pr(f'\n### Eylemsiz en uzun süre: {g[0]:.2f} sn ({g[1]:.2f}–{g[2]:.2f}); > 5 sn: ' + (', '.join(f'{a:.1f}–{b:.1f}' for x, a, b in gaps if x > 5) or 'yok'))
pr(f'Ortalama plan süresi {np.mean([s["end"] - s["at"] for s in shots]):.2f} sn; eylem sıklığı {sum(len(s["eylem"]) for s in shots) / DUR * 10:.1f} / 10 sn')
# 4) ölçek
seq = [s['olcek'] for s in shots]; pr('\n### Ölçek sırası: ' + ' → '.join(seq) + ('  (ardışık aynı ölçek: ' + ', '.join(shots[k]['id'] for k in range(1, len(seq)) if seq[k] == seq[k - 1]) + ')' if any(seq[k] == seq[k - 1] for k in range(1, len(seq))) else '  (ardışık aynı ölçek yok)'))
# 5) vurgu alanı (480)
try:
    from PIL import Image
    d0 = os.path.dirname(pj); pr('\n### Vurgu rengi alanı (480 genişlikte, piksel) ve gri kontrast')
    for s in shots:
        f = os.path.join(d0, s['id'] + '_480.jpg')
        if not os.path.exists(f): continue
        a = np.asarray(Image.open(f).convert('RGB')).astype(np.float32); r, gg, b = a[..., 0], a[..., 1], a[..., 2]
        mx = a.max(-1); mn = a.min(-1); sat = (mx - mn) / np.maximum(mx, 1)
        vr = [float(x) for x in opt.get('vurgu', '200,128,40').split(',')]
        amber = (sat > .35) & (np.sqrt((r - vr[0]) ** 2 + (gg - vr[1]) ** 2 + (b - vr[2]) ** 2) < 70)   # vurgu rengine yakın pikseller (--vurgu=r,g,b)
        gray = .299 * r + .587 * gg + .114 * b
        pr(f"- {s['id']}: vurgu {int(amber.sum())} px · kontrast (gri std) {gray.std():.1f}")
except ImportError: pass
if 'rapor' in opt: open(opt['rapor'], 'w').write('\n'.join(out) + '\n')
