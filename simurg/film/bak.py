"""Kare sayfası: python bak.py MODUL cikti.jpg [--s .34] [--n 4] zaman... ("a:b:n" aralık). Dört işlemde çizer."""
import os; os.environ['NUMBA_NUM_THREADS'] = '1'
import sys, importlib, numpy as np, cv2, os
from concurrent.futures import ProcessPoolExecutor
def _is(a):
    m = importlib.import_module(a[0])
    try: im = m.kare(a[1], a[2]).copy()
    except Exception as e: import traceback; q = traceback.extract_tb(e.__traceback__)[-1]; print('HATA', a[1], repr(e), q.filename.split('/')[-1], q.lineno, flush=True); im = np.zeros((int(1080*a[2]), int(1920*a[2]), 3), np.uint8)
    cv2.putText(im, f'{a[1]:.2f}', (8, 22), 0, .6, (255, 0, 0), 2); return im
if __name__ == '__main__':
    A = sys.argv[1:]; S, n = .34, 4
    if '--s' in A: i = A.index('--s'); S = float(A[i+1]); del A[i:i+2]
    if '--n' in A: i = A.index('--n'); n = int(A[i+1]); del A[i:i+2]
    T = []
    for x in A[2:]: T += list(np.linspace(*[float(v) for v in x.split(':')[:2]], int(x.split(':')[2]))) if ':' in x else [float(x)]
    with ProcessPoolExecutor(int(os.environ.get("ISLEM", 4))) as p: O = list(p.map(_is, [(A[0], float(t), S) for t in T], chunksize=max(1, len(T)//8)))
    O += [O[0]*0]*(-len(O) % n); cv2.imwrite(A[1], np.vstack([np.hstack(O[i:i+n]) for i in range(0, len(O), n)])[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 90])
