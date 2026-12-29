"""Filmdeki ses olaylarının tümü yeni saatte: [(an, ad, kazanç, süre, parça)]. Eski sahnelerin olay() listesi eski saattedir; kurgu.py'deki haritanın tersiyle taşınır."""
import sys, os, importlib; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film'))
import numpy as np, kurgu, film
from saat import YSON
def topla():
    P = kurgu.P; O = []; E = [o+(0.,)*(4-len(o)) for n in film.ESKILER for m in [importlib.import_module(n)] if hasattr(m, 'olay') for o in [tuple(x) for x in m.olay()]]
    for i, (ad, bas, k, g, sure) in enumerate(P):
        son = P[i+1][1]+(P[i+1][4]*.5 if P[i+1][3] else 0) if i+1 < len(P) else YSON
        if k[0] == 'yeni':
            m = importlib.import_module(k[1]); O += [(tuple(o)+(.6, .5))[:4]+(ad,) if len(o) < 4 else tuple(o)[:4]+(ad,) for o in (m.olay() if hasattr(m, 'olay') else [])]; continue
        x = np.arange(bas, son, .02); y = np.array([k[1](t) for t in x])
        for t, n, gg, s in E:
            if y[0]-.02 <= t <= y[-1]:
                j = int(np.searchsorted(y, t)); j = min(j, len(x)-1); j2 = min(len(x)-1, int(np.searchsorted(y, t+(s or 0)))); O.append((float(x[j]), n, gg, float(max(.05, x[j2]-x[j] if y[-1] >= t+(s or 0) else s or 0)), ad))
    return sorted(O)
if __name__ == '__main__':
    son = None
    for o in topla():
        if o[4] != son: print('\n##', o[4], end=': '); son = o[4]
        print(f'{o[0]:.1f} {o[1]} ({o[2]:.1f},{o[3]:.1f})', end=' · ')
