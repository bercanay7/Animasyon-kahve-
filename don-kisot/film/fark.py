"""Tek karelik sıçramaları bulur: /root/.venv-cam/bin/python fark.py video.mp4 [toplu_sayfa.jpg]"""
import sys, cv2, numpy as np
c = cv2.VideoCapture(sys.argv[1]); N = int(c.get(7)); fps = c.get(5) or 30; p = None; F = []; T = []; adim = max(1, N // 20)
while True:
    ok, f = c.read()
    if not ok: break
    g = cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (240, 135), interpolation=cv2.INTER_AREA).astype(float)
    if len(F) % adim == adim // 2: T.append(cv2.resize(f, (480, 270), interpolation=cv2.INTER_AREA))
    F.append(0 if p is None else np.abs(g - p).mean()); p = g
F = np.array(F); m = np.array([np.median(F[max(0, i - 6):i + 7]) for i in range(len(F))])
for i in np.argsort(m - F)[:14]: print(f'{i:6d} {i / fps:7.2f} sn  fark {F[i]:5.2f}  çevresi {m[i]:5.2f}')
if len(sys.argv) > 2: T = T[:20]; cv2.imwrite(sys.argv[2], np.vstack([np.hstack(T[i:i + 5]) for i in range(0, len(T) - len(T) % 5, 5)]))
