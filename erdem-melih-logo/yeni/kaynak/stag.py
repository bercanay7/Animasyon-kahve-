# Çapraz basamaklı EM: E solda yukarıda, M sağda aşağıda; kesişimlerde örgü boşluğu.
import sys, itertools
from shapely.geometry import box, Polygon, MultiPolygon
from shapely.ops import unary_union
from shapely import affinity
from geo import glyph, to_path
def parts(g):
    return [g] if g.geom_type=='Polygon' else [p for p in g.geoms if p.geom_type=='Polygon']
def clean(g,minA):
    return unary_union([p for p in parts(g) if p.area>minA])
def weave(E,M,order,gap):
    I=E.intersection(M); comps=sorted(parts(I),key=lambda c:(c.centroid.y,c.centroid.x))
    comps=[c for c in comps if c.area>1e-4]
    for i,c in enumerate(comps):
        top=order[i%len(order)]  # 'M' ya da 'E' üstte
        zone=c.buffer(gap*4)
        if top=='M': E=E.difference(M.intersection(zone).buffer(gap))
        else: M=M.difference(E.intersection(zone).buffer(gap))
    return clean(E,2e-3),clean(M,2e-3),len(comps)
def build(font,dx,dy,ms,order,gap=0.022,mfont=None):
    E,ae=glyph('fonts/'+font+'.ttf','E'); M,am=glyph('fonts/'+(mfont or font)+'.ttf','M')
    M=affinity.scale(M,ms,ms,origin=(0,0))
    ex0=E.bounds[0]; M=affinity.translate(M,ex0-M.bounds[0]+dx,dy)
    return weave(E,M,order,gap)
if __name__=='__main__':
    cfgs=[]
    for font in ['CormorantG-700','Cinzel-700']:
        for dx,dy in [(0.24,0.28),(0.34,0.36)]:
            for order in ['M','EM']:
                cfgs.append((font,dx,dy,1.0,order))
    W,H=520,520; cols=4; rows=(len(cfgs)+cols-1)//cols
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*cols}" height="{H*rows}"><rect width="100%" height="100%" fill="#0b0b0c"/>']
    for k,(font,dx,dy,ms,order) in enumerate(cfgs):
        E,M,n=build(font,dx,dy,ms,order)
        g=unary_union([E,M]); x0,y0,x1,y1=g.bounds; s=380/max(x1-x0,y1-y0)
        cx=(k%cols)*W+W/2-(x0+x1)/2*s; cy=(k//cols)*H+H/2+10-(y0+y1)/2*s
        out.append(f'<text x="{(k%cols)*W+12}" y="{(k//cols)*H+24}" fill="#888" font-family="sans-serif" font-size="16">{k+1}. {font} {dx},{dy} {order} ({n})</text>')
        out.append(f'<g transform="translate({cx:.1f},{cy:.1f}) scale({s:.2f})"><path d="{to_path(E)}" fill="#e6e3dd"/><path d="{to_path(M)}" fill="#d2b48a"/></g>')
    out.append('</svg>'); open('stag.svg','w').write(''.join(out))
