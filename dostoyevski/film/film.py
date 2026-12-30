"""Bütün film: bölümlerdeki PLAN listeleri tek saatte. python cek.py film cikti.mp4"""
from dunya import *
import importlib
BOLUM = [n for n in ('a', 'a2', *'bcdefghijkl') if os.path.exists(os.path.join(YER, f's_{n}.py'))]; _P = None
def plan():
    global _P
    if _P is None: _P = sorted([p for n in BOLUM for p in importlib.import_module('s_'+n).PLAN], key=lambda p: p[1])
    return _P
def kare(t, S=1.):
    P = plan(); i = max(0, sum(1 for p in P if p[1] <= t)-1); ad, b0, f, g = P[i]
    if g and i and t < b0+g['sure']:
        o = P[i-1][2](t, S); A, LA = (o[2], o[3]) if len(o) == 5 and o[4] > .5 else o[:2]; o = f(t, S); return cila_gecis(A, LA, o[0], o[1], S, ln(t, b0, b0+g['sure']), **{k: v for k, v in g.items() if k != 'sure'})
    o = f(t, S)
    if len(o) == 5: return cila_gecis(*o[:4], S, o[4]) if 0 < o[4] < 1 else isla(o[0], **o[1]) if o[4] <= 0 else isla(o[2], **o[3])
    return isla(o[0], **o[1])
SON = {'t': SONU}
