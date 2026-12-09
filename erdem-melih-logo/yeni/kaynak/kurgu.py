# Rehber için kurgu çizimi: köprü (E'nin orta kolu = M'nin tırnağı) pirinçle, alt kolun M'nin altından geçtiği yer işaretli.
from shapely import affinity
from isaret10 import mark
from sus import ornament
from geo import to_path
g,d=mark("CormorantG-600")
from kuyruk3 import alt_kivrim
g=alt_kivrim()
x0,y0,x1,y1=g.bounds; s=520/(y1-y0); W=1000; H=700
bar=d['bar'].intersection(g)
t=f'translate({W/2-(x1-x0)*s/2:.1f},{(H-(y1-y0)*s)/2:.1f}) scale({s:.2f})'
o=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#131314"/><g transform="{t}"><path fill="#e6e3dd" d="{to_path(g)}"/><path fill="#d2b48a" d="{to_path(bar)}"/></g></svg>'
open('out/_kurgu.svg','w').write(o)
