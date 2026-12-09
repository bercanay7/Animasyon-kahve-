# M'nin kalın çaprazı siyah-gri dövme gölgelemesiyle (kırbaç gölgeleme) erir.
import math, random
from shapely.geometry import Point
from shapely.ops import unary_union
from kuyruk3 import alt_kivrim
from dovme import poisson
from stag import parts
from geo import to_path
def capraz():
    u,t,d=alt_kivrim(ret=True)
    th=u.buffer(-0.034).buffer(0.034)
    dg=[p for p in parts(th) if 0.75<p.centroid.x<1.0 and 0.8<p.centroid.y<1.1][0]
    dg=dg.buffer(0.004).intersection(u)
    return u,dg
def golge(u,dg,a,b,t0,t1=1.0,rmin=0.012,rA=0.0095,rB=0.0035,power=1.25,seed=11):
    (ax,ay),(bx,by)=a,b; L=math.hypot(bx-ax,by-ay); ux,uy=(bx-ax)/L,(by-ay)/L
    tt=lambda p:((p[0]-ax)*ux+(p[1]-ay)*uy)/L
    rest=u.difference(dg)
    rnd=random.Random(seed); keep=[]
    # katı kısım: t<t0
    import shapely
    from shapely.geometry import Polygon
    far=5; nx,ny=-uy,ux; cx,cy=ax+ux*L*t0,ay+uy*L*t0
    back=Polygon([(cx+nx*far,cy+ny*far),(cx-nx*far,cy-ny*far),(cx-nx*far-ux*far,cy-ny*far-uy*far),(cx+nx*far-ux*far,cy+ny*far-uy*far)])
    solid=dg.intersection(back)
    for p in poisson(dg.difference(back.buffer(-0.004)),rmin,seed):
        s=max(0.0,(tt(p)-t0)/(t1-t0))
        if s>1: continue
        if rnd.random()<(1-s)**power:
            keep.append(Point(p).buffer(rA+(rB-rA)*s**0.8,10))
    dots=unary_union(keep).intersection(dg)
    return unary_union([rest,solid,dots])
if __name__=='__main__':
    u,dg=capraz(); x0,y0,x1,y1=dg.bounds
    top=(0.70,0.46); bot=(1.12,1.43)
    cfg=[('A yukarıdan aşağı erir (yarıdan)',golge(u,dg,top,bot,0.45)),
         ('B yukarıdan aşağı erir (üçte birden)',golge(u,dg,top,bot,0.30,power=1.0)),
         ('C aşağıdan yukarı erir',golge(u,dg,bot,top,0.40))]
    W=900; out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*3}" height="{W}"><rect width="100%" height="100%" fill="#0b0b0c"/>']
    for k,(n,g) in enumerate(cfg):
        a,b,c,e=g.bounds; s=720/max(c-a,e-b)
        out.append(f'<text x="{k*W+12}" y="26" fill="#888" font-family="sans-serif" font-size="20">{n}</text><g transform="translate({k*W+W/2-(a+c)/2*s:.1f},{W/2+10-(b+e)/2*s:.1f}) scale({s:.2f})"><path d="{to_path(g)}" fill="#e6e3dd" fill-rule="evenodd"/></g>')
    out.append('</svg>'); open('dv2.svg','w').write(''.join(out))
