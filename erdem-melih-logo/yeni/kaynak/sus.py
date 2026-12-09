# Süs: ortada baklava + iğne damlası, iki yanda iğne ucuna incelen çizgiler, küçük C kıvrımları.
import math
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union
from shapely import affinity
from geo import swash, to_path
def mirror(g): return affinity.scale(g,-1,1,origin=(0,0))
def ornament(kind='a',L=0.9,w=0.032):
    parts=[]
    # yan çizgiler: içte kalın, dışta iğne ucu
    r=swash((0.17,0),(0.4,0),(0.6,0),(L,0),w,0.0,pw=0.8)
    parts+= [r,mirror(r)]
    if kind in ('a','c'):
        d=Polygon([(0,-0.11),(0.065,0),(0,0.11),(-0.065,0)])   # baklava
        parts.append(d)
    if kind=='a':
        # baklavanın altında iğne damlası
        parts.append(swash((0,0.13),(0,0.17),(0,0.21),(0,0.30),0.035,0.0,pw=0.9))
        parts.append(swash((0,-0.13),(0,-0.17),(0,-0.20),(0,-0.26),0.03,0.0,pw=0.9))
    if kind in ('b','c'):
        # C kıvrımları: çizginin iç ucundan yukarı kıvrılır
        c=swash((0.15,0.0),(0.09,-0.02),(0.07,-0.13),(0.14,-0.15),0.03,0.008,pw=1.2)
        parts+=[c,mirror(c),Point(0.145,-0.145).buffer(0.022),mirror(Point(0.145,-0.145).buffer(0.022))]
    if kind=='b':
        parts.append(swash((0,-0.16),(0,-0.06),(0,0.05),(0,0.20),0.06,0.0,pw=0.7))
    return unary_union(parts)
if __name__=='__main__':
    W=900;H=260; out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H*3}"><rect width="100%" height="100%" fill="#0b0b0c"/>']
    for k,kind in enumerate('abc'):
        g=ornament(kind); s=380
        out.append(f'<g transform="translate({W/2},{k*H+H/2}) scale({s})"><path d="{to_path(g)}" fill="#e6e3dd"/></g>')
    out.append('</svg>'); open('sus.svg','w').write(''.join(out))
