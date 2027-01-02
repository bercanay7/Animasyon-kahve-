"""Plan sınırları: kadraj aynı kalıp bir şey tek karede değişiyor mu? Her sınırın son ve ilk karesi karşılaştırılır; %1-%62 değişenler yan yana konur.
python kesme_bak.py CIKTI.jpg"""
import sys, os, math, multiprocessing
os.environ['NUMBA_NUM_THREADS'] = '1'
from concurrent.futures import ProcessPoolExecutor
def c(k):
    import film, numpy as np, cv2; cv2.setNumThreads(1); return np.ascontiguousarray(film.kare(k/60, .25)[..., :3])
if __name__ == '__main__':
    import numpy as np, cv2, film; P = film.plan(); A = [(P[i-1][0], P[i][0], math.ceil(P[i][1]*60-1e-6)) for i in range(1, len(P))]; S = []
    with ProcessPoolExecutor(3, mp_context=multiprocessing.get_context('spawn')) as p: K = list(p.map(c, [q for a in A for q in (a[2]-1, a[2])], chunksize=4))
    for i, (x, y, k) in enumerate(A):
        f, g = K[2*i], K[2*i+1]; d = cv2.resize(np.abs(f.astype('f4')-g.astype('f4')).mean(2), (32, 18), interpolation=cv2.INTER_AREA); o = float((d > 6).mean()); print(f'{k/60:8.3f} {x} -> {y}: %{100*o:.0f}')
        if .01 < o < .62: h = cv2.cvtColor(np.hstack([f, g]), cv2.COLOR_RGB2BGR); cv2.putText(h, f'{k/60:.3f} {x}>{y} %{100*o:.0f}', (6, 16), 0, .5, (0, 0, 255), 1, cv2.LINE_AA); S.append(h)
    while S and len(S) % 3: S.append(np.zeros_like(S[0]))
    (cv2.imwrite(sys.argv[1], np.vstack([np.hstack(S[j:j+3]) for j in range(0, len(S), 3)]), [1, 88]) if S else None)
