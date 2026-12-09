# E'nin orta kolu M'nin sol üst tırnağına bağlanır (birleşik); alt kol M'nin altından geçer (örgü).
from shapely.geometry import box, LineString
from shapely.ops import unary_union
from shapely import affinity
from geo import glyph, to_path
from stag import parts, clean
def vint(g,x):  # x dikeyinde dolu aralıklar
    L=LineString([(x,-3),(x,3)]).intersection(g)
    segs=[L] if L.geom_type=='LineString' else list(getattr(L,'geoms',[]))
    return sorted([(min(s.coords[0][1],s.coords[-1][1]),max(s.coords[0][1],s.coords[-1][1])) for s in segs if s.length>0])
def hint(g,y):
    L=LineString([(-3,y),(5,y)]).intersection(g)
    segs=[L] if L.geom_type=='LineString' else list(getattr(L,'geoms',[]))
    return sorted([(min(s.coords[0][0],s.coords[-1][0]),max(s.coords[0][0],s.coords[-1][0])) for s in segs if s.length>0])
def build(font,mfont,ms,join,lowtop,gap=0.024,armx=0.0):
    E,_=glyph('fonts/'+font+'.ttf','E'); M,_=glyph('fonts/'+mfont+'.ttf','M')
    M=affinity.scale(M,ms,ms,origin=(0,0))
    st=hint(E,-0.25)[0]; arms=vint(E,st[1]+0.06); mid=arms[len(arms)//2]
    # orta kolun sağ ucu
    mr=hint(E,(mid[0]+mid[1])/2)[-1][1]
    mtop=M.bounds[1]; ms_=hint(M,mtop+0.25)[0]   # M sol bacağı (üstten 0.25 aşağıda)
    # M'nin üst kenarı orta kolun üst kenarına
    dy=mid[0]-mtop
    dx=mr-join-ms_[0]
    M=affinity.translate(M,dx,dy)
    # örgü: orta kol bölgesinde birleşik; aşağıda kesişim
    band=box(-5,mid[0]-0.02,10,mid[1]+0.02)
    I=E.intersection(M); out=[]
    for c in parts(I):
        if c.intersects(band) and c.centroid.y<mid[1]+0.03: continue  # birleşik kalır
        z=c.buffer(gap*4); top='M' if not lowtop or c.centroid.x<hint(M,c.centroid.y)[0][1]+0.01 else 'E'
        if top=='M': E=E.difference(M.intersection(z).buffer(gap))
        else: M=M.difference(E.intersection(z).buffer(gap))
    return clean(unary_union([E,M]),2e-3)
if __name__=='__main__':
    cfgs=[(f,mf,1.0,j,lt) for f,mf in [('CormorantG-700','CormorantG-700'),('CormorantG-600','CormorantG-600'),('Cinzel-700','Cinzel-700')] for j in (0.0,0.12) for lt in (False,True)]
    W,H=500,560; cols=4; rows=(len(cfgs)+cols-1)//cols
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*cols}" height="{H*rows}"><rect width="100%" height="100%" fill="#0b0b0c"/>']
    for k,(f,mf,ms,j,lt) in enumerate(cfgs):
        g=build(f,mf,ms,j,lt); x0,y0,x1,y1=g.bounds; s=420/max(x1-x0,y1-y0)
        cx=(k%cols)*W+W/2-(x0+x1)/2*s; cy=(k//cols)*H+H/2+14-(y0+y1)/2*s
        out.append(f'<text x="{(k%cols)*W+12}" y="{(k//cols)*H+24}" fill="#888" font-family="sans-serif" font-size="16">{k+1}. {f} join{j} {"E-ust" if lt else "M-ust"}</text>')
        out.append(f'<g transform="translate({cx:.1f},{cy:.1f}) scale({s:.2f})"><path d="{to_path(g)}" fill="#e6e3dd"/></g>')
    out.append('</svg>'); open('kol.svg','w').write(''.join(out))
