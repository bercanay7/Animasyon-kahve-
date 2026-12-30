"""Yeni saatte film sayfası: python bak6.py cikti.jpg sütun ölçek a b adım [MODUL]; her karenin altında o anda söylenen söz."""
import os; os.environ['NUMBA_NUM_THREADS'] = '1'
import sys, numpy as np, cv2
from concurrent.futures import ProcessPoolExecutor
def soz(t):
    from saat import YZ, YKEL, YSOZ
    for k, (a, b) in YZ.items():
        if a-.05 <= t <= b+.3:
            w = [(p, u, v) for p, u, v in YKEL[k]]; m = YSOZ[k]; i = max(range(len(w)), key=lambda j: w[j][1] if w[j][1] <= t+.02 else -1); return k, m[max(0, w[i][0]-26):w[i][0]], m[w[i][0]:].split()[0]
    return '', '', ''
def _is(a):
    import importlib; cv2.setNumThreads(1); m, t, S = a
    try: im = np.ascontiguousarray(importlib.import_module(m).kare(t, S)[..., :3]).copy()
    except Exception as e: import traceback; q = traceback.extract_tb(e.__traceback__)[-1]; print('HATA', round(t, 2), repr(e)[:200], q.filename.split('/')[-1], q.lineno, flush=True); im = np.zeros((int(round(1080*S)), int(round(1920*S)), 3), np.uint8)
    im = cv2.resize(im, (int(1920*S), int(1080*S))) if im.shape[:2] != (int(1080*S), int(1920*S)) else im
    im = cv2.copyMakeBorder(im, 0, 18, 0, 2, cv2.BORDER_CONSTANT); k, o, w = soz(t); tr = str.maketrans('çğıöşüÇĞİÖŞÜ', 'cgiosuCGIOSU'); y = im.shape[0]-5; s = f'{t:.1f} {k} {o}'.translate(tr); cv2.putText(im, s, (3, y), 0, .36, (190, 190, 190), 1, cv2.LINE_AA); x = cv2.getTextSize(s, 0, .36, 1)[0][0]; cv2.putText(im, w.translate(tr), (6+x, y), 0, .38, (255, 230, 60), 1, cv2.LINE_AA); return im
if __name__ == '__main__':
    A = sys.argv[1:]; n, S, a, b, d = int(A[1]), float(A[2]), *map(float, A[3:6]); m = A[6] if len(A) > 6 else 'film'; T = [float(x) for x in np.arange(a, b, d)]
    with ProcessPoolExecutor(4) as p: O = list(p.map(_is, [(m, t, S) for t in T], chunksize=max(1, len(T)//12)))
    O += [O[0]*0]*(-len(O) % n); cv2.imwrite(A[0], np.vstack([np.hstack(O[i:i+n]) for i in range(0, len(O), n)])[..., ::-1], [1, 88])
