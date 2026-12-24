"""Tek karelik kusurları sayıyla bulur: bulanık tek kare, bir karede kaybolan kişi, kesme gibi geçiş, tek karelik ışık.
Saniyede bir kareli pafta bunları göstermez, izleyici ise "bir şey oldu" der.

  python3 araclar/denetim/sicrama.py VIDEO [CIKTI.jpg] [--a sn --b sn] [--n 24] [--is 4]

KIRP: kare öncekinden ve sonrakinden çok farklı, ama ikisi birbirine benziyor.  ATLA: önü ve arkası durgunken tek karede büyük değişim.
Kare 32x18 bölmede ölçülür, sonra bölmenin çevresi durgun mu diye bakılır (hareketli yer ve kamera sarsıntısı elenir).
Çıktı: aday listesi (zaman, tür, etkilenen bölme sayısı, kat) ve k-1, k, k+1 karelerini yan yana gösteren pafta. Aday hüküm değildir: bilerek yapılan
patlama, ışığın yanması, hızlı kamera da listeye girer; paftaya bakıp karar verilir."""
import argparse, os, sys
from multiprocessing import Pool
import cv2, numpy as np
NX, NY, B = 32, 18, 10
def parca(q):
    yol, k0, k1, fps = q; cv2.setNumThreads(1); c = cv2.VideoCapture(yol); bas = max(0, k0-6); c.set(1, bas); F = []
    for _ in range(k1+6-bas):
        ok, f = c.read()
        if not ok: break
        F.append(cv2.resize(f, (NX*B, NY*B), interpolation=cv2.INTER_AREA).astype(np.int16))
    if len(F) < 8: return []
    F = np.stack(F); bl = lambda x: x.reshape(len(x), NY, B, NX, B).mean((2, 4)); d1 = bl(np.abs(F[1:]-F[:-1]).mean(-1)); d2 = bl(np.abs(F[2:]-F[:-2]).mean(-1)); O = []
    for i in range(3, len(F)-4):                       # i: şüpheli kare (parça içi)
        k = bas+i
        if not k0 <= k < k1: continue
        x, y, z = d1[i-1], d1[i], d2[i-1]; onu, ardi = np.maximum(d1[i-2], d1[i-3]), np.maximum(d1[i+1], d1[i+2])
        m = (np.minimum(x, y) > 9) & (z < .45*np.minimum(x, y))
        if m.sum() >= 2:
            g = np.where(m, np.minimum(x, y)-z, 0); yy, xx = np.unravel_index(g.argmax(), g.shape); kat = float(min(x[yy, xx], y[yy, xx])/max(1., onu[yy, xx], ardi[yy, xx])); O.append((k, 'KIRP', int(m.sum()), kat, float(g.max()), xx, yy))
        on, ar = np.maximum(onu, d1[i-3]), np.maximum(y, ardi); m = (x > 14) & (on < .22*x) & (ar < .22*x)
        if m.sum() >= 3:
            g = np.where(m, x, 0); yy, xx = np.unravel_index(g.argmax(), g.shape); O.append((k, 'ATLA', int(m.sum()), float(x[yy, xx]/max(1., on[yy, xx], ar[yy, xx])), float(x[yy, xx]), xx, yy))
    return [q for q in O if q[3] > 1.8]
def pafta(yol, L, cikti, fps):
    c = cv2.VideoCapture(yol); R = []
    for k, tip, n, kat, guc, x, y in L:
        c.set(1, k-1); T = []
        for j in range(3):
            ok, f = c.read()
            if not ok: f = np.zeros((270, 480, 3), np.uint8)
            f = cv2.resize(f, (480, 270), interpolation=cv2.INTER_AREA); v = (k-1+j)/fps
            for kal, renk in ((3, (0, 0, 0)), (1, (60, 220, 255))): cv2.putText(f, f'{int(v//60)}:{v%60:05.2f}', (6, 20), 0, .55, renk, kal, 16)
            T.append(f)
        cv2.circle(T[1], (x*15+7, y*15+7), 20, (80, 80, 255), 1, 16); cv2.putText(T[1], f'{tip} {n} x{kat:.1f}', (330, 20), 0, .5, (80, 80, 255), 1, 16); R.append(np.hstack(T))
    if len(R) % 2: R.append(np.zeros_like(R[0]))
    cv2.imwrite(cikti, np.vstack([np.hstack([R[i], np.full((270, 12, 3), 90, np.uint8), R[i+1]]) for i in range(0, len(R), 2)]), [1, 85])
if __name__ == '__main__':
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument('video'); a.add_argument('cikti', nargs='?'); a.add_argument('--a', type=float, default=0.); a.add_argument('--b', type=float, default=1e9); a.add_argument('--n', type=int, default=24); a.add_argument('--is', dest='isc', type=int, default=min(4, os.cpu_count() or 2)); a = a.parse_args()
    c = cv2.VideoCapture(a.video); fps = c.get(5); k1 = min(int(c.get(7)), round(a.b*fps)); k0 = round(a.a*fps); adim = 600
    if k1 <= k0: sys.exit('video okunamadı')
    with Pool(a.isc) as p: O = [q for L in p.imap(parca, [(a.video, i, min(k1, i+adim), fps) for i in range(k0, k1, adim)]) for q in L]
    O.sort(key=lambda q: -q[3]*min(q[2], 40)**.5*min(q[4], 40)**.5); L = []                       # en belirginden başlar; .12 sn içindekiler tek sayılır
    for q in O:
        if all(abs(q[0]-r[0]) > .12*fps for r in L): L.append(q)
    print(f'{len(L)} aday, {k1-k0} kare')
    for k, tip, n, kat, guc, x, y in L[:a.n]: v = k/fps; print(f'{int(v//60)}:{v%60:05.2f} {tip} bölme={n:3d} kat={kat:5.1f} yer=({x*60+30},{y*60+30})')
    if a.cikti and L: pafta(a.video, L[:a.n], a.cikti, fps); print(a.cikti)
