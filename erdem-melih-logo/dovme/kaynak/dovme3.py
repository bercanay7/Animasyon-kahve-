# Dövme yazısı gibi: kalın çapraz için ince dış çizgi (lining) + içte bir kenardan öbürüne nokta gölgesi.
# Gölge iki evreli: koyu yarıda katı zemin + büyüyen boşluklar, açık yarıda küçülen ve seyrelen noktalar.
import math, random
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union
from dovme import poisson
from geo import to_path
def golge_enine(u,dg,n=(0.92,-0.40),line=0.0065,rmin=0.0085,seed=5,flip=False,gamma=1.0,gap=0.0):
    nl=math.hypot(*n); nx,ny=n[0]/nl,n[1]/nl
    if flip: nx,ny=-nx,-ny
    cs=[c for p in ([dg] if dg.geom_type=='Polygon' else dg.geoms) for c in p.exterior.coords]
    pr=[nx*x+ny*y for x,y in cs]; lo,hi=min(pr),max(pr)
    S=lambda p: min(1,max(0,((nx*p[0]+ny*p[1])-lo)/(hi-lo)))**gamma
    rest=u.difference(dg)
    ring=dg.difference(dg.buffer(-line))
    inner=unary_union([dg.buffer(-line-gap),dg.intersection(rest.buffer(0.03))])
    # S=0.5 sınırının yarı düzlemi
    pm=lo+(hi-lo)*0.5**(1/gamma); far=5; dx,dy=-ny,nx
    cx,cy=nx*pm,ny*pm
    half=Polygon([(cx+dx*far,cy+dy*far),(cx-dx*far,cy-dy*far),(cx-dx*far-nx*far,cy-dy*far-ny*far),(cx+dx*far-nx*far,cy+dy*far-ny*far)])
    rnd=random.Random(seed); dots=[]
    # yalnız nokta: koyu yanda noktalar üst üste biner (rastgele örtüşme: c=1-exp(-N*pi*r^2)), açık yanda küçülür.
    # böylece boşluktan noktaya geçişte dikiş olmaz; mürekkep kaplaması c(s)=1-s
    for p in poisson(dg.buffer(0.01),rmin,seed):
        s=S(p); q=rnd.random()
        c=min(0.985,1-s)
        if s>0.8 and q<(s-0.8)/0.2*0.6: continue
        if c<=0.01: continue
        r=rmin*math.sqrt(-math.log(1-c)/(0.7*math.pi))
        dots.append(Point(p).buffer(max(0.0012,r),5))
    shade=unary_union(dots).intersection(inner)
    return unary_union([rest,ring,shade])
if __name__=='__main__':
    from dovme2 import capraz
    u,dg=capraz()
    cfg=[('A',golge_enine(u,dg)),('B gamma1.5',golge_enine(u,dg,gamma=1.5)),('C ince boşluk',golge_enine(u,dg,gamma=1.3,gap=0.004))]
    W=700; H=1100; out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*3}" height="{H}"><rect width="100%" height="100%" fill="#e6e3dd"/>']
    x0,y0,x1,y1=0.55,0.40,1.25,1.50; s=H/(y1-y0)
    for k,(nm,g) in enumerate(cfg):
        out.append(f'<svg x="{k*W}" width="{W}" height="{H}"><g transform="translate({-x0*s:.1f},{-y0*s:.1f}) scale({s:.1f})"><path d="{to_path(g)}" fill="#0b0b0c" fill-rule="evenodd"/></g></svg><text x="{k*W+12}" y="26" fill="#888" font-family="sans-serif" font-size="20">{nm}</text>')
    out.append('</svg>'); open('dv3.svg','w').write(''.join(out))
