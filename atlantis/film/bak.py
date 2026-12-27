"""Kare sayfası: python bak.py MODUL cikti.jpg [--s .34] [--n 4] zaman... ("a:b:n" aralık). Dört işlemde çizer."""
import os; os.environ['NUMBA_NUM_THREADS'] = '1'
import sys, importlib, numpy as np, cv2, os
from concurrent.futures import ProcessPoolExecutor
def _is(a):
    m = importlib.import_module(a[0]); im = m.kare(a[1], a[2]).copy(); cv2.putText(im, f'{a[1]:.2f}', (8, 22), 0, .6, (255, 0, 0), 2); return im
if __name__ == '__main__':
    A = sys.argv[1:]; S, n = .34, 4
    if '--s' in A: i = A.index('--s'); S = float(A[i+1]); del A[i:i+2]
    if '--n' in A: i = A.index('--n'); n = int(A[i+1]); del A[i:i+2]
    T = []
    for x in A[2:]: T += list(np.linspace(*[float(v) for v in x.split(':')[:2]], int(x.split(':')[2]))) if ':' in x else [float(x)]
    with ProcessPoolExecutor(4) as p: O = list(p.map(_is, [(A[0], float(t), S) for t in T], chunksize=max(1, len(T)//8)))
    O += [O[0]*0]*(-len(O) % n); cv2.imwrite(A[1], np.vstack([np.hstack(O[i:i+n]) for i in range(0, len(O), n)])[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 90])
