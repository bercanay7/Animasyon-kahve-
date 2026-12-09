# Yazı karakteri harflerini shapely geometrisine çevirir; çizgi süsleri (uca doğru incelen eğriler) kurar.
import math
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from shapely.geometry import Polygon
from shapely.ops import unary_union
from shapely import affinity
class PolyPen(BasePen):
    def __init__(self,gs,steps=24):
        super().__init__(gs); self.c=[]; self.cur=[]; self.steps=steps
    def _moveTo(self,p): self.cur=[p]
    def _lineTo(self,p): self.cur.append(p)
    def _curveToOne(self,p1,p2,p3):
        p0=self.cur[-1]
        for i in range(1,self.steps+1):
            t=i/self.steps; u=1-t
            self.cur.append(tuple(u**3*a+3*u*u*t*b+3*u*t*t*c+t**3*d for a,b,c,d in zip(p0,p1,p2,p3)))
    def _closePath(self):
        if len(self.cur)>2: self.c.append(self.cur)
        self.cur=[]
    _endPath=_closePath
_F={}
def glyph(path,ch):
    if path not in _F: _F[path]=TTFont(path)
    t=_F[path]; gs=t.getGlyphSet(); n=t.getBestCmap()[ord(ch)]
    pen=PolyPen(gs); gs[n].draw(pen)
    def area(c): return sum(c[i][0]*c[(i+1)%len(c)][1]-c[(i+1)%len(c)][0]*c[i][1] for i in range(len(c)))/2
    cs=[(area(c),c) for c in pen.c]
    big=max(cs,key=lambda a:abs(a[0]))[0]; sign=1 if big>0 else -1   # en büyük kontur dış konturdur
    outer=unary_union([Polygon(c).buffer(0) for a,c in cs if a*sign>0])
    holes=unary_union([Polygon(c).buffer(0) for a,c in cs if a*sign<0])
    g=outer.difference(holes)
    capH=t['OS/2'].sCapHeight or 700; adv=gs[n].width
    g=affinity.scale(g,1/capH,-1/capH,origin=(0,0))   # y aşağı, büyük harf yüksekliği 1
    return g, adv/capH
def bez(p0,p1,p2,p3,t):
    u=1-t; return tuple(u**3*a+3*u*u*t*b+3*u*t*t*c+t**3*d for a,b,c,d in zip(p0,p1,p2,p3))
def swash(p0,p1,p2,p3,w0,w1,wpeak=None,peak=0.0,n=200,pw=1.0):
    # p0'da w0 kalınlık, p3'te w1; uca doğru üstel incelme
    pts=[bez(p0,p1,p2,p3,i/n) for i in range(n+1)]; L=[];R=[]
    for i,(x,y) in enumerate(pts):
        a=pts[max(i-1,0)]; b=pts[min(i+1,n)]; dx,dy=b[0]-a[0],b[1]-a[1]; l=math.hypot(dx,dy) or 1
        nx,ny=-dy/l,dx/l; t=i/n
        if wpeak is not None and t<peak: w=w0+(wpeak-w0)*(t/peak)**0.6
        else:
            s=(t-peak)/(1-peak) if wpeak is not None else t; a0=wpeak if wpeak is not None else w0
            w=a0+(w1-a0)*(s**pw)
        L.append((x+nx*w/2,y+ny*w/2)); R.append((x-nx*w/2,y-ny*w/2))
    return Polygon(L+R[::-1]).buffer(0)
def to_path(g):
    polys=[g] if g.geom_type=='Polygon' else [p for p in g.geoms if p.geom_type=='Polygon']; o=[]
    for p in polys:
        for r in [p.exterior]+list(p.interiors):
            c=list(r.coords); o.append('M'+' L'.join(f'{a:.4f},{b:.4f}' for a,b in c[:-1])+'Z')
    return ''.join(o)
