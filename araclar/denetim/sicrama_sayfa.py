#!/usr/bin/env python3
"""yerel_sicrama.py'nin bulduğu adayları tek bakışta elemek için sayfa yapar: aynı yerdeki adaylar öbeklenir, her öbeğin en güçlüsü iki ardışık kare olarak yan yana konur.

    python3 araclar/denetim/yerel_sicrama.py VIDEO --enaz 1 > adaylar.txt
    python3 araclar/denetim/sicrama_sayfa.py adaylar.txt VIDEO CIKTI_KOKU [sayfa_basina=54]

Yazı: saniye, sıçrayan blok sayısı, güç, öbekteki aday sayısı. Ağız ve göz doğaldır; biçimi, boyu, yeri ya da gölgesi bir karede değişen nesne kusurdur.
"""
import re, subprocess, sys
from multiprocessing import Pool
import cv2, numpy as np


def oku(yol):
    A = []
    for s in open(yol):
        m = re.match(r'\s*([\d.]+) sn\s+blok=\s*(\d+)\s+güç=\s*([\d.]+)\s+yer=\((\d+),(\d+)\)', s)
        if m: A.append((float(m[1]), int(m[2]), float(m[3]), int(m[4]), int(m[5])))
    G = []
    for a in A:
        for g in G[::-1][:12]:
            if a[0]-g[-1][0] < 2.5 and abs(a[3]-g[-1][3]) < 130 and abs(a[4]-g[-1][4]) < 130 and a[1] < 40 and g[-1][1] < 40: g.append(a); break
        else: G.append([a])
    return A, G


def al(q):
    V, fps, W, H, g = q; t, n, gu, x, y = max(g, key=lambda a: a[1]*a[2]); k = round(t*fps); x = x*W//1920; y = y*H//1080
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{max(0, (k-1)/fps-.002):.4f}', '-i', V, '-frames:v', '2', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout; F = np.frombuffer(r, 'u1').reshape(-1, H, W, 3)
    e = int((300 if n < 6 else 520 if n < 40 else 1500)*W/1920); h = min(H, int(e*.75)); x0 = int(np.clip(x-e/2, 0, W-e)); y0 = int(np.clip(y-h/2, 0, H-h)); P = [cv2.resize(f[y0:y0+h, x0:x0+e], (208, 156), interpolation=cv2.INTER_AREA) for f in F[:2]]
    while len(P) < 2: P.append(np.zeros((156, 208, 3), 'u1'))
    o = np.hstack(P); cv2.putText(o, f'{t:.3f} {n} {gu:.0f} x{len(g)}', (3, 13), 0, .42, (0, 0, 255), 1, cv2.LINE_AA); o[:, 207:209] = 255; return cv2.copyMakeBorder(o, 2, 2, 3, 3, cv2.BORDER_CONSTANT, value=(0, 0, 0))


if __name__ == '__main__':
    if len(sys.argv) < 4: sys.exit(__doc__)
    L, V, C = sys.argv[1:4]; SB = int(sys.argv[4]) if len(sys.argv) > 4 else 54; A, G = oku(L); w, h, f = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,r_frame_rate', '-of', 'csv=p=0', V], capture_output=True, text=True, check=True).stdout.strip().split(','); a, b = f.split('/')
    with Pool(3) as p: K = p.map(al, [(V, float(a)/float(b), int(w), int(h), g) for g in G], chunksize=4)
    for i in range(0, len(K), SB):
        S = K[i:i+SB]
        while len(S) % 6: S.append(np.zeros_like(K[0]))
        cv2.imwrite(f'{C}{i//SB+1}.jpg', np.vstack([np.hstack(S[j:j+6]) for j in range(0, len(S), 6)]), [1, 88])
    print(len(A), 'aday,', len(G), 'öbek,', (len(K)+SB-1)//SB, 'sayfa')
