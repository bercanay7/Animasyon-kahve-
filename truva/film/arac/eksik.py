"""Bütün filmin çizilmemiş dilimleri: harf, başı, sonu (video sn). BOY ortamdan (1080)"""
import os, sys; os.environ.setdefault('BOY', '1080'); sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import render as R, zaman as Z, film
from motor import VERI
fps, d = 30, 120; n1 = round(Z.VDUR*fps); i = 0; O = {}; S = film.sinirlar(); K = f"{VERI}/rnd_{os.environ['BOY']}_{fps}"
def harf(v): t, _ = Z.hikaye(v); return next(h for h, a, c in S if a-1e-9 <= t < c)
while i < n1:
    h = harf(i/fps); j = min(i-i % d+d, n1)
    while harf((j-1)/fps) != h: j -= 1
    O.setdefault(h, R.ozet(h))
    if not os.path.exists(f'{K}/{h}_{i:06d}_{j:06d}_{O[h]}.mp4'): print(h, f'{i/fps:.4f} {j/fps:.4f}')
    i = j
