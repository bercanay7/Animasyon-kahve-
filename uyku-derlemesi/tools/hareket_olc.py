#!/usr/bin/env python3
"""Donuk plan ve keskin kesme denetimi: python3 uyku-derlemesi/tools/hareket_olc.py cikti/gecis/G*.mp4
Kareler 10 fps, 384×216 gri. Ardışık kareler arası ortalama mutlak fark (0–255):
- donuk: fark < 0,02 olan en uzun kesintisiz süre (5 sn'yi aşarsa listelenir; tam karanlık bölüm ayrıca sayılır)
- sıçrama: tek kare farkı > 6 (keskin kesme ya da flaş) olan anlar."""
import subprocess, sys
import numpy as np

W, H, F = 384, 216, 10
for f in sys.argv[1:]:
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', f'fps={F},scale={W}:{H},format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
    X = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
    d = np.abs(np.diff(X, axis=0)).mean(axis=(1, 2)); parlak = X.mean(axis=(1, 2))
    still = d < .02; karanlik = parlak[1:] < 1.0
    en, cur, en_bas = 0, 0, 0
    for i, s in enumerate(still & ~karanlik):
        cur = cur + 1 if s else 0
        if cur > en: en, en_bas = cur, i - cur + 1
    sic = [f'{(i + 1) / F:.1f}' for i in np.where(d > 6)[0]]
    print(f'{f.split("/")[-1]}: {len(X) / F:.1f} sn | en uzun donuk (karanlık hariç) {en / F:.1f} sn @ {en_bas / F:.1f} | tam karanlık {karanlik.sum() / F:.1f} sn | '
          f'medyan fark {np.median(d):.3f} | sıçrama (>6): {", ".join(sic) if sic else "yok"} | en büyük fark {d.max():.2f}')
