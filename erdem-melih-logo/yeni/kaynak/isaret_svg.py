# Yeni işareti (EM + süs) tek SVG yoluna yazar: harf yüksekliği 1000 birim.
from shapely import affinity
from shapely.ops import unary_union
from isaret10 import mark
from kuyruk3 import alt_kivrim
from sus import ornament
from geo import to_path
import json
S=1000
g=alt_kivrim()   # E + M + alt kıvrım
x0,y0,x1,y1=g.bounds; w=x1-x0
o=ornament('a',L=0.47*w)
ob=o.bounds; o=affinity.translate(o,(x0+x1)/2,-0.13-ob[3])
full=unary_union([g,o])
fx0,fy0,fx1,fy1=full.bounds
def T(geom): return affinity.scale(affinity.translate(geom,-fx0,-fy0),S,S,origin=(0,0))
G=T(g); F=T(full)
info=dict(box=F.bounds,letters_top=G.bounds[1],letters_box=G.bounds)
open('isaret10.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {F.bounds[2]:.1f} {F.bounds[3]:.1f}"><path fill="#000" d="{to_path(F)}"/></svg>')
open('isaret10.json','w').write(json.dumps(info))
print(info, w)
