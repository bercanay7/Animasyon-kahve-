"""Her karede yeniden atılan (kaynayan) resmi bulur: düşen yaprakların, çiçeklerin, noktaların her karede yer değiştirmesi.
sicrama.py bunu kaçırır, çünkü komşu kareler eşit derecede farklıdır. Hareket (DIS akışı) çıkarılır, kalan fark altı kare boyunca sürüyorsa yazılır.

  python3 araclar/denetim/titreme.py VIDEO [--adim 60] [--esik 4]      (cv2 ister; 16 dakikalık film 60 adımla yaklaşık 8 dakika)

Çıktı: zaman, etkilenen bölme, kalan fark, yer; en büyükten küçüğe. Aday hüküm değildir: hızlı kaydırma, eriyerek geçiş ve dörtnala bacaklar da listeye girer.
Sık neden: ortak rastgele sayı sırası. Bir öğe `if` içinde fazladan sayı çekince sıradaki bütün öğeler o karede yer değiştirir; sayılar koşuldan önce çekilir."""
import argparse
from multiprocessing import Pool
import cv2, numpy as np
NX, NY, B = 32, 18, 30
def an(q):
    yol, k, esik = q; cv2.setNumThreads(1); c = cv2.VideoCapture(yol); fps = c.get(cv2.CAP_PROP_FPS); c.set(1, k); F = []
    for _ in range(6):
        ok, x = c.read()
        if not ok: return None
        F.append(cv2.resize(x, (NX*B, NY*B), interpolation=cv2.INTER_AREA))
    D = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); X, Y = np.meshgrid(np.arange(NX*B, dtype=np.float32), np.arange(NY*B, dtype=np.float32)); R = []; yum = lambda x: cv2.GaussianBlur(x, (0, 0), 1.2).astype(float)
    for a, b in zip(F, F[1:]):
        w = D.calc(cv2.cvtColor(b, cv2.COLOR_BGR2GRAY), cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), None); p = cv2.remap(a, X+w[..., 0], Y+w[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); R.append(np.abs(yum(b)-yum(p)).mean(-1).reshape(NY, B, NX, B).mean((1, 3)))
    m = np.min(R, 0); n = int((m > esik).sum())
    if not n: return None
    y, x = np.unravel_index(m.argmax(), m.shape); return k/fps, n, float(m.max()), x*60+30, y*60+30
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('video'); p.add_argument('--adim', type=int, default=60); p.add_argument('--esik', type=float, default=4.); p.add_argument('--n', type=int, default=30); p.add_argument('--is', dest='isci', type=int, default=4); A = p.parse_args(); son = int(cv2.VideoCapture(A.video).get(cv2.CAP_PROP_FRAME_COUNT))
    with Pool(A.isci) as h: R = [q for q in h.imap(an, [(A.video, k, A.esik) for k in range(0, son-8, A.adim)], chunksize=4) if q]
    print(len(R), 'aday,', len(range(0, son-8, A.adim)), 'an')
    for t, n, k, x, y in sorted(R, key=lambda q: -q[2])[:A.n]: print(f'{int(t//60)}:{t%60:05.2f} bölme={n:3d} kalan={k:4.1f} yer=({x},{y})')
