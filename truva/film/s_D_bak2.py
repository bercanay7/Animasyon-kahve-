"""D: portre ve parça denemeleri"""
import os, sys, time
os.environ.setdefault('BOY', '540')
from motor import *
import portre
def tab(L, o, n=3):
    while len(L) % n: L.append(np.zeros_like(L[0]))
    cv2.imwrite(o, np.vstack([np.hstack(L[i:i+n]) for i in range(0, len(L), n)]), [1, 90]); print(o)
def zemin(r=(.10, .045, .03)): K = kara(); K[0][:] = r; return K
D = '/tmp/claude-0/s/168265060195/scratchpad/truva/sahne_D/'
if sys.argv[1] == 'portre':
    L = []
    for kw in (dict(bakis=(-1, 0), agiz=.4, kol=0), dict(bakis=(-1, 0), agiz=1, kas=1, kol=.25), dict(bakis=(0, 0), agiz=.2, kas=.3, kol=None), dict(bakis=(0, 0), agiz=0, kas=.9, kol=None, bas=1), dict(bakis=(-1, .5), agiz=.7, kas=.9, kol=None, bas=-.6), dict(bakis=(0, 0), agiz=.1, kas=.6, kol=None, x=960, y=600, boy=1500)):
        K = zemin(); q = dict(x=1010, y=600, boy=900); q.update(kw); t = time.time(); portre.laokoon(K, **q); print(time.time()-t); L.append(bitir(K[0], 0))
    tab(L, D+'p1.jpg', 2)
