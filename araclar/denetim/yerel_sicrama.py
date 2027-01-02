#!/usr/bin/env python3
"""Tek karelik YEREL sıçrama: karenin küçük bir yerinde bir şey bir anda beliriyor, kayboluyor ya da yer değiştiriyor mu?

Bütün kareye bakan sicrama.py bunu göremez: el biçimi, kaşık, gölge, gözkapağı karenin yüzde biri bile değildir. Burada kare 15 piksellik
bloklara ayrılır (480 en üstünden); bir blok, önceki ve sonraki beş karenin en büyüğünden dört kat fazla değiştiyse sıçramış sayılır.

    python3 araclar/denetim/yerel_sicrama.py VIDEO [--is 4] [--enaz 2] [--encok 330] [--t0 sn] [--t1 sn]

Çıkan her satır bir aday: kesme, göz kırpma ve ağız açılması da çıkar. Kareler ardışık olarak yan yana konup bakılır.
encok'un üstündeki adaylar (karenin yarısından çoğu) kesmedir, yazılmaz.
"""
import argparse, subprocess
from multiprocessing import Pool
import numpy as np
W, H, B, PAY = 480, 270, 15, 8


def bilgi(v):
    o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate:format=duration', '-of', 'default=nw=1:nk=1', v], capture_output=True, text=True, check=True).stdout.split()
    a, b = o[0].split('/'); return float(a)/float(b), float(o[1])


def parca(g):
    v, fps, a, b = g; bas = max(0, a-PAY); n = b+PAY-bas
    r = subprocess.run(['ffmpeg', '-v', 'error', '-threads', '1', '-ss', f'{bas/fps:.6f}', '-i', v, '-frames:v', str(n), '-vf', f'scale={W}:{H}:flags=area,format=gray', '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout
    f = np.frombuffer(r, 'u1').reshape(-1, H, W).astype('i2')
    if len(f) < 13: return []
    d = np.abs(np.diff(f, axis=0)).astype('f4').reshape(len(f)-1, H//B, B, W//B, B).mean((2, 4)); R = []      # d[i]: bas+i ile bas+i+1 arası
    for i in range(5, len(d)-5):
        k = bas+i+1
        if not a <= k < b: continue
        cev = np.maximum(d[i-5:i].max(0), d[i+1:i+6].max(0)); j = (d[i] > 7) & (d[i] > 4*(cev+.35)); q = int(j.sum())
        if q: yy, xx = np.nonzero(j); R.append((k/fps, q, float(d[i][j].mean()), int(xx.mean()*B*1920/W+30), int(yy.mean()*B*1080/H+30)))
    return R


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('video'); p.add_argument('--is', dest='n', type=int, default=4)
    p.add_argument('--enaz', type=int, default=2); p.add_argument('--encok', type=int, default=330); p.add_argument('--t0', type=float, default=0.); p.add_argument('--t1', type=float); a = p.parse_args()
    fps, sure = bilgi(a.video); k0, k1 = int(a.t0*fps), int(min(sure, a.t1 or sure)*fps); adim = max(200, int(6*fps)); G = [(a.video, fps, k, min(k1, k+adim)) for k in range(k0, k1, adim)]
    with Pool(a.n) as P: R = [r for L in P.imap(parca, G) for r in L if a.enaz <= r[1] <= a.encok]
    for t, q, g, x, y in R: print(f'{t:8.3f} sn  blok={q:3d}  güç={g:5.1f}  yer=({x},{y})')
    print(f'{len(R)} aday, {k1-k0} kare')
