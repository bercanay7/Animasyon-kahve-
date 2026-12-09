# Kuyruk: M'nin sol bacağı ayağa basmadan kıvrılır, E'nin altına uzanır, iğne ucuyla biter.
from shapely.geometry import box
from shapely.ops import unary_union
from geo import swash, to_path
from kol import hint
from isaret10 import mark
def kuyruklu(depth=0.16,reach=0.0,lift=0.0,wpk=0.075,cut=0.16,font='CormorantG-600'):
    g,d=mark(font); x0,y0,x1,y1=g.bounds
    yb=y1                                   # M taban çizgisi
    yc=yb-cut                               # bacağın kesildiği yer
    a,b=hint(g,yc)[0]                       # sol bacak (bu yükseklikte ilk dolu aralık)
    a2,b2=hint(g,yc-0.1)[0]; w=b-a
    cx=(a+b)/2; dxdy=((a2+b2)/2-cx)/(-0.1)  # bacağın eğimi (y arttıkça x değişimi)
    # ayak tırnağı ve bacağın alt ucu atılır
    g=g.difference(box(a-0.25,yc,b+0.03,yb+0.01))
    ex0=0.0                                 # E'nin sol kenarı
    p0=(cx,yc-0.004); p1=(cx+dxdy*0.12,yc+0.12)
    p3=(ex0+reach,yb-0.02-lift+depth*0.2)
    p2=(cx-0.05,yb+depth)
    t=swash(p0,p1,(p3[0]+0.25,yb+depth),p3,w,0.0,wpeak=wpk,peak=0.35,pw=1.3)
    return unary_union([g,t])
if __name__=='__main__':
    cfg=[dict(depth=0.14,reach=0.05,wpk=0.07),dict(depth=0.20,reach=-0.05,wpk=0.08),dict(depth=0.12,reach=0.20,lift=0.1,wpk=0.07),
         dict(depth=0.24,reach=-0.12,lift=0.15,wpk=0.09),dict(depth=0.18,reach=0.0,lift=0.25,wpk=0.08),dict(depth=0.16,reach=0.10,wpk=0.06,cut=0.24)]
    W=620; cols=3; out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*cols}" height="{W*2}"><rect width="100%" height="100%" fill="#0b0b0c"/>']
    for k,c in enumerate(cfg):
        g=kuyruklu(**c); x0,y0,x1,y1=g.bounds; s=470/max(x1-x0,y1-y0)
        out.append(f'<text x="{(k%cols)*W+12}" y="{(k//cols)*W+24}" fill="#888" font-family="sans-serif" font-size="16">{k+1}. {c}</text>')
        out.append(f'<g transform="translate({(k%cols)*W+W/2-(x0+x1)/2*s:.1f},{(k//cols)*W+W/2+15-(y0+y1)/2*s:.1f}) scale({s:.2f})"><path d="{to_path(g)}" fill="#e6e3dd"/></g>')
    out.append('</svg>'); open('kuyruk.svg','w').write(''.join(out))
