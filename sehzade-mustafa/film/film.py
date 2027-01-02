"""Bütün film: bölümlerdeki PLAN listeleri tek saatte. python cek.py film cikti.mp4"""
from ortak import *
import importlib
BOLUM = [n for n in 'abcdefghijkl' if os.path.exists(os.path.join(YER, f's_{n}.py'))]; _P = None
def plan():
    global _P
    if _P is None: _P = sorted([p for n in BOLUM for p in importlib.import_module('s_'+n).PLAN], key=lambda p: p[1])
    return _P
def tek(i, t, S): SAAT[0] = t; isikkes(); KIYAFET[0] = plan()[i][0]; o = plan()[i][2](t, S); return bas_(o[0], **o[1]) if isinstance(o, tuple) else o
def kare(t, S=1.):
    P = plan(); i = max(0, sum(1 for p in P if p[1] <= t)-1); ad, b0, f, g = P[i]
    if g and i and t < b0+g['sure']: u = ln(t, b0, b0+g['sure']); A, B = tek(i-1, t, S), tek(i, t, S); return erit(A, B, u) if g.get('erit') else yayil(A, B, u, S, g.get('x', 960), g.get('y', 540), g.get('c', MUREKKEP), guc=g.get('guc', .85))
    return tek(i, t, S)
SON = {'t': SONU}
