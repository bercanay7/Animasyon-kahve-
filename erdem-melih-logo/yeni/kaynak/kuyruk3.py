# Alt kıvrım: E'nin sol ayağından çıkar, iki harfin altından geçer, sağda iğne ucuyla yükselir.
# Harflerle kesiştiği yerde arkadan geçer (harfin çevresinde boşluk açılır).
from shapely.geometry import box
from shapely.ops import unary_union
from geo import swash, to_path
from stag import parts, clean
from isaret10 import mark
def alt_kivrim(drop=0.22,wpk=0.05,end=0.02,rise=0.06,gap=0.028,c1=0.30,c2=0.6,front=False):   # varsayılan: seçilen kıvrım
    g,d=mark(); x0,y0,x1,y1=g.bounds; yb=y1
    eb=d['bot'][1]-d['off'][1]
    t=swash((0.04,eb-0.014),(-0.05,yb+drop*c1*3),(x1*c2,yb+drop),(x1+end,yb-rise),0.022,0.0,wpeak=wpk,peak=0.42,pw=1.15)
    # kıvrımın E'nin ayağına bağlandığı yer dışında, harflerle kesişimde arkadan geçer
    keep=box(-0.2,eb-0.08,0.25,eb+0.06)
    if front: g=g.difference(t.difference(keep).buffer(gap)).union(t)
    else: t=t.difference(g.difference(keep).buffer(gap)).union(t.intersection(keep))
    u=unary_union([g,t])
    # bağlantı köşesi yuvarlatılır (yalnız E'nin ayağı çevresinde kapama)
    z=box(-0.3,eb-0.06,0.2,eb+0.12)
    u=unary_union([u.difference(z),u.buffer(0.03).buffer(-0.03).buffer(-0.006).buffer(0.006).intersection(z)])
    return clean(u,5e-4)
if __name__=='__main__':
    cfg=[dict(),dict(drop=0.30,rise=0.30,end=0.18),dict(drop=0.18,wpk=0.05,rise=0.20,end=0.10),
         dict(front=True),dict(drop=0.26,wpk=0.065,rise=0.34,end=0.12,c2=0.45),dict(drop=0.24,rise=0.10,end=0.06)]
    W=620; cols=3; out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*cols}" height="{W*2}"><rect width="100%" height="100%" fill="#0b0b0c"/>']
    for k,c in enumerate(cfg):
        g=alt_kivrim(**c); x0,y0,x1,y1=g.bounds; s=470/max(x1-x0,y1-y0)
        out.append(f'<text x="{(k%cols)*W+12}" y="{(k//cols)*W+24}" fill="#888" font-family="sans-serif" font-size="16">{k+1}. {c}</text>')
        out.append(f'<g transform="translate({(k%cols)*W+W/2-(x0+x1)/2*s:.1f},{(k//cols)*W+W/2+15-(y0+y1)/2*s:.1f}) scale({s:.2f})"><path d="{to_path(g)}" fill="#e6e3dd"/></g>')
    out.append('</svg>'); open('kuyruk3.svg','w').write(''.join(out))
