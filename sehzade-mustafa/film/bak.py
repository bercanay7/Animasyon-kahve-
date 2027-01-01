"""Kare dökümü: python bak.py cikti.jpg [olcek] [sutun] t1 t2 ... ya da 'ad' (planın ortası) ya da ad+1.5"""
import sys; from concurrent.futures import ProcessPoolExecutor
def _bir(a):
    import os; os.environ['NUMBA_NUM_THREADS'] = '1'; import film, cv2, numpy as np; t, S, e = a; im = film.kare(t, S).copy(); i = max(0, sum(1 for p in film.plan() if p[1] <= t)-1); cv2.putText(im, f'{film.plan()[i][0]} {t:.1f}', (8, 20), 0, .55, (255, 255, 255), 3, cv2.LINE_AA); cv2.putText(im, f'{film.plan()[i][0]} {t:.1f}', (8, 20), 0, .55, (160, 0, 0), 1, cv2.LINE_AA); return im
if __name__ == '__main__':
    import re, film, cv2, numpy as np; cik, S, n = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); P = film.plan(); T = []
    for a in sys.argv[4:]:
        m = re.match(r'^([a-z]\w*)([+-][\d.]+)?$', a)
        if a.startswith('bolum_'): T += [(p[1]+(min(p[1]+16, (P+[('', film.SONU)])[i+1][1])-p[1])*f, S, a) for i, p in enumerate(P) for f in (.35, .8) if p in __import__('importlib').import_module('s_'+a[6:]).PLAN]
        elif m: i = [p[0] for p in P].index(m[1]); b = P[i+1][1] if i+1 < len(P) else film.SONU; T.append((P[i][1]+float(m[2]) if m[2] else (P[i][1]+b)/2, S, a))
        else: T.append((float(a), S, a))
    with ProcessPoolExecutor(4) as p: I = list(p.map(_bir, T))
    while len(I) % n: I.append(np.full_like(I[0], 255))
    cv2.imwrite(cik, np.vstack([np.hstack(I[i:i+n]) for i in range(0, len(I), n)])[..., ::-1], [1, 90]); print(len(T), 'kare')
