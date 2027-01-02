"""Bütün filmin sesi, bölüm bölüm aynı anda. python film_ses.py cikti_dizini [bölümler]; her bölüm iki yol (müzik, efekt) yazar."""
import sys, os, numpy as np
from concurrent.futures import ProcessPoolExecutor
def yap(a):
    d, n = a; import bolum_bk as M; M.basla(M.SONU+2); M.kok(0); M.mekan(1.); {'a': M.a, 'b': M.b, 'c': M.c, 'd': M.d, 'e': M.e, 'f': M.f, 'g': M.g, 'h': M.h, 'i': M.i, 'j': M.j, 'k': M.k_son, 'l': M.l, 'm': M.m2, 'n': M.l2, 'o': M.h2, 'p': M.taban}[n]()
    import calgi; mz, e = M.karistir(M.SONU); x = np.stack([mz, e]).astype(np.float32); w = np.flatnonzero(np.abs(x[:, ::480]).max((0, 2)) > 1e-5)*480; o, u = (max(0, int(w[0])-4800), int(w[-1])+4800) if len(w) else (0, 10); np.savez(f'{d}/{n}.npz', o=o, n=x.shape[1], x=x[:, o:u]); return n, float(np.abs(mz).max()), float(np.abs(e).max())
if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True); N = sys.argv[2] if len(sys.argv) > 2 else 'abcdefghijklmnop'
    with ProcessPoolExecutor(3) as p:
        for r in p.map(yap, [(d, n) for n in N]): print(r, flush=True)
