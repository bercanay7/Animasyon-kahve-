# İki yol: (J) M'nin sol bacağından kıvrılan kuyruk, (A) E'nin ayağından M'nin altına uzanan alt kıvrım.
from shapely.geometry import box
from shapely.ops import unary_union
from geo import swash, to_path
from kol import hint
from isaret10 import mark
def J(depth=0.14,reach=0.05,wpk=0.07,cut=0.16):
    g,d=mark(); x0,y0,x1,y1=g.bounds; yb=y1; yc=yb-cut
    a,b=hint(g,yc)[0]; w=b-a; cx=(a+b)/2
    a2,b2=hint(g,yc-0.1)[0]; dxdy=((a2+b2)/2-cx)/(-0.1)
    g=g.difference(box(a-0.25,yc,b+0.13,yb+0.01))
    t=swash((cx,yc-0.004),(cx+dxdy*0.10,yc+0.10),(reach+0.25,yb+depth),(reach,yb-0.02+depth*0.2),w,0.0,wpeak=wpk,peak=0.35,pw=1.3)
    return unary_union([g,t])
def A(drop=0.10,wpk=0.05,end=0.08,rise=0.10,start='ayak'):
    g,d=mark(); x0,y0,x1,y1=g.bounds; yb=y1
    eb=d['bot'][1]-d['off'][1]                 # E taban çizgisi
    if start=='ayak':                          # E'nin sol ayak tırnağının ucundan
        p0=(0.02,eb-0.01); w0=0.02
        t=swash(p0,(0.10,yb+drop*1.2),(x1*0.6,yb+drop),(x1+end,yb-rise),w0,0.0,wpeak=wpk,peak=0.45,pw=1.1)
    else:                                      # E'nin gövdesinin altından, serbest
        p0=(-0.08,eb-0.10); w0=0.0
        t=swash(p0,(0.0,yb+drop*1.3),(x1*0.6,yb+drop),(x1+end,yb-rise),w0,0.0,wpeak=wpk,peak=0.4,pw=1.1)
    return unary_union([g,t])
if __name__=='__main__':
    cfg=[('J',J,dict(depth=0.12,reach=0.08,wpk=0.065)),('A',A,dict()),('A',A,dict(drop=0.14,wpk=0.06,rise=0.2,end=0.12)),
         ('A',A,dict(start='serbest')),('A',A,dict(start='serbest',drop=0.16,wpk=0.065,rise=0.24,end=0.14)),('A',A,dict(drop=0.08,wpk=0.04,rise=0.04,end=0.0))]
    W=620; cols=3; out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*cols}" height="{W*2}"><rect width="100%" height="100%" fill="#0b0b0c"/>']
    for k,(n,f,c) in enumerate(cfg):
        g=f(**c); x0,y0,x1,y1=g.bounds; s=470/max(x1-x0,y1-y0)
        out.append(f'<text x="{(k%cols)*W+12}" y="{(k//cols)*W+24}" fill="#888" font-family="sans-serif" font-size="16">{k+1}. {n} {c}</text>')
        out.append(f'<g transform="translate({(k%cols)*W+W/2-(x0+x1)/2*s:.1f},{(k//cols)*W+W/2+15-(y0+y1)/2*s:.1f}) scale({s:.2f})"><path d="{to_path(g)}" fill="#e6e3dd"/></g>')
    out.append('</svg>'); open('kuyruk2.svg','w').write(''.join(out))
