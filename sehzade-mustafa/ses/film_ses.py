"""Bütün filmin sesi, bölüm bölüm aynı anda. python film_ses.py cikti_dizini [bölümler]; her bölüm iki yol (müzik, efekt) yazar."""
import sys, os, numpy as np
from concurrent.futures import ProcessPoolExecutor
def yap(a):
    d, n = a; import bolum_bk as M; M.rg = M.rg; M.basla(M.SONU+2); {'a': M.a, 'b': M.b, 'c': M.c, 'd': M.d, 'e': M.e, 'f': M.f, 'g': M.g, 'h': M.h, 'i': M.i, 'j': M.j, 'k': M.k_son}[n]()
    import calgi; mz, e = M.karistir(M.SONU); np.save(f'{d}/{n}.npy', np.stack([mz, e]).astype(np.float32)); return n, float(np.abs(mz).max()), float(np.abs(e).max())
if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True); N = sys.argv[2] if len(sys.argv) > 2 else 'abcdefghijk'
    with ProcessPoolExecutor(3) as p:
        for r in p.map(yap, [(d, n) for n in N]): print(r, flush=True)
