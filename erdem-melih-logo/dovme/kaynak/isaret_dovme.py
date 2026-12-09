# Dövme sürümü: M'nin kalın çaprazı siyah-gri nokta gölgesiyle; süsün alt iğnesinden mürekkep damlası.
import json, sys
from shapely import affinity
from shapely.ops import unary_union
from dovme2 import capraz
from dovme3 import golge_enine
from dovme import damla
from sus import ornament
from geo import to_path
from geo import swash
def to_path1(g):
    ps=[g] if g.geom_type=='Polygon' else [p for p in g.geoms if p.geom_type=='Polygon']; o=[]
    for p in ps:
        for r in [p.exterior]+list(p.interiors):
            c=list(r.coords); o.append('M'+' '.join(f'{a:.1f},{b:.1f}' for a,b in c[:-1])+'Z')
    return ''.join(o)
S=1000
u,dg=capraz()
g=golge_enine(u,dg,gamma=1.3)
x0,y0,x1,y1=u.bounds; w=x1-x0
o=ornament('a',L=0.47*w)
# alt iğnenin ucundan düşen damla
o=unary_union([o,damla(0,0.325,0.13,0.07)])
ob=o.bounds; o=affinity.translate(o,(x0+x1)/2,-0.13-ob[3])
full=unary_union([g,o]); fx0,fy0,fx1,fy1=full.bounds
T=lambda q: affinity.scale(affinity.translate(q,-fx0,-fy0),S,S,origin=(0,0))
F=T(full); G=T(g)
open('isaret_dovme.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {F.bounds[2]:.1f} {F.bounds[3]:.1f}"><path fill="#000" fill-rule="evenodd" d="{to_path1(F)}"/></svg>')
json.dump(dict(box=F.bounds,letters_top=G.bounds[1],letters_box=G.bounds),open('isaret_dovme.json','w'))
print(F.bounds,G.bounds[1],len(to_path1(F))//1000,'kB')
