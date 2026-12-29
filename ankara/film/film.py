"""Bütün film: kurgu.py'deki parçalar sırayla. python bak.py film cikti.jpg zaman... ; python cek.py film cikti.mp4"""
from saat import *
import importlib, os, sys
import kurgu, gecisler
from kurgu import P
SON = {'t': YSON}
ESKILER = ['s_a', 's_b', 's_c', 's_cd', 's_d', 's_e1', 's_e', 's_f', 's_g', 's_h', 's_i', 's_j', 's_k', 's_l', 's_m', 's_n', 's_o']     # T0b(): bölüm araya giren bir bölümden sonra sürüyorsa ikinci başlangıcı
_M = None
def bolumler():
    global _M
    if _M is None: L = [importlib.import_module(n) for n in ESKILER]; _M = sorted([(m.T0(), m) for m in L]+[(m.T0b(), m) for m in L if hasattr(m, 'T0b')], key=lambda q: q[0])
    return _M
def eski_kare(t, S, mod=None):
    from ortak import kareci
    m = importlib.import_module(mod) if mod else [m for a, m in bolumler() if a <= t][-1]; return kareci(m.sahne)(t, S)
_SM = lambda t, a, b: (lambda u: u*u*(3-2*u))(min(1., max(0., (t-a)/(b-a))))
# Resmin tamamen durduğu sakin planlarda çok ağır yaklaşma: (merkez x, y, yakınlık(t)). Plan bir geçişle bitiyorsa geri dönmez.
SUZUL = {'kacis': (960, 552, lambda t: 1+.09*_SM(t, 550.8, 559.)), 'masa': (960, 560, lambda t: 1+.08*_SM(t, 823.5, 827.2)*(1-_SM(t, 827.2, 831.5))), 'kanun': (900, 540, lambda t: 1+.10*_SM(t, 895., 901.5))}
SUZUL['ortu'] = SUZUL['masa']
def parca_kare(i, t, S):
    o = parca_ham(i, t, S); q = SUZUL.get(P[i][0]); z = q[2](t) if q else 1.
    if z <= 1.00001: return o
    import cv2, numpy as np
    h, w = o.shape[:2]; return cv2.warpAffine(np.ascontiguousarray(o), np.float32([[z, 0, (1-z)*q[0]*S], [0, z, (1-z)*q[1]*S]]), (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
def parca_ham(i, t, S):
    ad, bas, k, g, sure = P[i]
    YT[0] = t
    if k[0] == 'eski': return eski_kare(k[1](t), S, k[2])
    try: m = importlib.import_module(k[1])
    except ModuleNotFoundError as e:
        if e.name != k[1]: raise
        import numpy as np, cv2; o = np.full((int(round(1080*S)), int(round(1920*S)), 3), 60, np.uint8); cv2.putText(o, k[1], (int(100*S), int(500*S)), 0, 4*S, (240, 220, 160), max(1, int(6*S))); return o
    return (m.kare if k[2] == 'sahne' else getattr(m, k[2]))(t, S)
def nerede(t): return max(0, sum(1 for q in P if q[1] <= t)-1)
def kare(t, S=1.):
    i = nerede(t); ad, bas, k, g, sure = P[i]
    if g and i and t < bas+sure:
        n, o = g if isinstance(g, tuple) else (g, {}); f = getattr(gecisler, n if n != 'savur' else 'savur_'); return f(parca_kare(i-1, t, S), parca_kare(i, t, S), (t-bas)/sure, t, S, **o)
    return parca_kare(i, t, S)
if __name__ == '__main__': [print(f'{q[1]:7.2f}', q[0], q[2][1] if q[2][0] == 'yeni' else 'eski %.1f' % q[2][1](q[1])) for q in P]
