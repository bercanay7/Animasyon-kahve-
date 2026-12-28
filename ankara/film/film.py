"""Bütün film: bölümler sırayla. python bak.py film cikti.jpg zaman... ; python cek.py film cikti.mp4"""
from saat import *
import importlib, os
SIRA = ['s_a', 's_b', 's_c', 's_cd', 's_d', 's_e1', 's_e', 's_f', 's_g', 's_h', 's_i', 's_j', 's_k', 's_l', 's_m', 's_n', 's_o']     # T0b(): bölüm araya giren bir bölümden sonra sürüyorsa ikinci başlangıcı
_M = None
def bolumler():
    global _M
    if _M is None: L = [importlib.import_module(n) for n in SIRA if os.path.exists(os.path.join(YER, n+'.py'))]; _M = sorted([(m.T0(), m) for m in L]+[(m.T0b(), m) for m in L if hasattr(m, 'T0b')], key=lambda q: q[0])
    return _M
def sahne(t, S): return [m for a, m in bolumler() if a <= t][-1].sahne(t, S)
def kare(t, S=1.):
    from ortak import kareci
    return kareci(sahne)(t, S)
def olaylar(): return sorted(o for _, m in bolumler() for o in (m.olay() if hasattr(m, 'olay') else []))
if __name__ == '__main__': [print(f'{a:7.2f}', m.__name__) for a, m in bolumler()]
