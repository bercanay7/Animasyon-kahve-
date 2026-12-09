# Yeni EM işareti: E'nin orta kolu M'nin sol üst tırnağına akar; M'nin sol bacağı E'nin alt kolunun üstünden geçer.
from shapely.geometry import box, Polygon
from shapely.ops import unary_union
from shapely import affinity
from geo import glyph, to_path
from stag import parts, clean
from kol import vint, hint
def mark(font='CormorantG-600',gap=0.026,keep_tail=False):
    E,_=glyph('fonts/'+font+'.ttf','E'); M,_=glyph('fonts/'+font+'.ttf','M')
    st=hint(E,-0.25)[0]; arms=vint(E,st[1]+0.06); top,mid,bot=arms[0],arms[len(arms)//2],arms[-1]
    mr=hint(E,(mid[0]+mid[1])/2)[-1][1]
    mtop=M.bounds[1]; leg=hint(M,mtop+0.25)[0]
    M=affinity.translate(M,mr-leg[0],mid[0]-mtop)
    leg=hint(M,mid[1]+0.05)[0]
    leg=hint(M,(bot[0]+bot[1])/2)[0]           # M sol bacağı alt kol hizasında
    # orta kol: ucundaki çentik atılır, kol M'nin tırnağına kadar uzar
    # orta kolun ucu (çentik) tümüyle atılır; yerine M'nin tırnağına uzanan düz bir kol konur
    th=mid[1]-mid[0]
    E=E.difference(box(st[1]+0.12,mid[0]-0.2,5,mid[1]+0.12))
    E=unary_union([E,box(st[1]-0.01,mid[0],leg[0]+0.02,mid[1])])
    # alt kol: M bacağının altından geçer
    E=E.difference(M.buffer(gap).intersection(box(-5,bot[0]-0.05,5,bot[1]+0.05)))
    if not keep_tail: E=E.difference(box(leg[1],bot[0]-0.2,5,bot[1]+0.2))
    # M sol bacağının sol kenarı: aşağıdaki düz kenarın uzantısıyla köprünün altına kadar temiz kesilir
    ya,yb=mid[1]+0.30,mid[1]+0.50; xa=hint(M,ya)[0][0]; xb=hint(M,yb)[0][0]
    xt=xa+(xa-xb)*(ya-mid[1])/(yb-ya)
    cut=Polygon([(xt-0.004,mid[1]),(xa-0.004,ya),(xa-0.3,ya),(xt-0.3,mid[1])])
    g=unary_union([E,M]).difference(cut)
    g=g.difference(box(st[1]+0.05,mid[0]-0.08,leg[1]+0.02,mid[0]))   # köprünün üst kenarı düz
    # birleşme bölgesi baştan temiz geometriyle kurulur: köprü + bacak dörtgeni
    xr_a=hint(M,ya)[0][1]; xr_b=hint(M,yb)[0][1]
    def lx(xa_,xb_,y): return xa_+(xb_-xa_)*(y-ya)/(yb-ya)
    y0,y1=mid[0],mid[1]+0.32
    R=Polygon([(st[1]+0.06,y0-0.06),(lx(xr_a,xr_b,y0-0.06),y0-0.06),(lx(xr_a,xr_b,y1),y1),(st[1]+0.06,y1)])
    legq=Polygon([(lx(xa,xb,y0),y0),(lx(xr_a,xr_b,y0),y0),(lx(xr_a,xr_b,y1+0.01),y1+0.01),(lx(xa,xb,y1+0.01),y1+0.01)])
    bar=box(st[1],mid[0],lx(xr_a,xr_b,mid[0]),mid[1])
    g=unary_union([g.difference(R),unary_union([legq,bar]).intersection(R.buffer(0.001))])
    g=clean(g,4e-3)
    x0,y0,x1,y1=g.bounds
    return affinity.translate(g,-x0,-y0),dict(mid=mid,bot=bot,top=top,bar=affinity.translate(bar,-x0,-y0),legq=affinity.translate(legq.intersection(R),-x0,-y0),off=(x0,y0))
if __name__=='__main__':
    W=1100; out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*3}" height="{W}">']
    for k,(font,kt,bg,fg) in enumerate([('CormorantG-600',False,'#0b0b0c','#e6e3dd'),('CormorantG-600',True,'#0b0b0c','#e6e3dd'),('CormorantG-700',False,'#e6e3dd','#0b0b0c')]):
        g,_=mark(font,keep_tail=kt); x0,y0,x1,y1=g.bounds; s=800/max(x1,y1)
        out.append(f'<rect x="{k*W}" width="{W}" height="{W}" fill="{bg}"/><g transform="translate({k*W+W/2-x1*s/2:.1f},{W/2-y1*s/2:.1f}) scale({s:.2f})"><path d="{to_path(g)}" fill="{fg}"/></g>')
    out.append('</svg>'); open('i10.svg','w').write(''.join(out))
