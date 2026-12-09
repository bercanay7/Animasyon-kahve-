# İmza logosu: el yazısı isim + altında ucu iğne gibi sivrilen imza çizgisi + klasik alt satır.
import sys,os,math; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from glyph import text_path, bounds
F=lambda n: os.path.join(HERE,'fonts',n+'.ttf')
def bez(p0,p1,p2,p3,t):
    u=1-t; return tuple(u**3*a+3*u*u*t*b+3*u*t*t*c+t**3*d for a,b,c,d in zip(p0,p1,p2,p3))
def swash(p0,p1,p2,p3,wmax,n=160,peak=0.28):
    # kalınlık: başta ince giriş, peak'te en kalın, sonda sıfıra inen iğne ucu
    pts=[bez(p0,p1,p2,p3,i/n) for i in range(n+1)]; L=[];R=[]
    for i,(x,y) in enumerate(pts):
        a=pts[max(i-1,0)]; b=pts[min(i+1,n)]; dx,dy=b[0]-a[0],b[1]-a[1]; l=math.hypot(dx,dy) or 1
        nx,ny=-dy/l,dx/l; t=i/n
        w = wmax*(t/peak)**0.7 if t<peak else wmax*((1-t)/(1-peak))**1.6
        w=max(w,0.15) if 0<t<1 else 0.0
        L.append((x+nx*w/2,y+ny*w/2)); R.append((x-nx*w/2,y-ny*w/2))
    return 'M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in L+R[::-1])+'Z'
def lockup(font,ink,size=200,sub='TATTOO STUDIO',subsize=22,tr=0.42,swash_on=True,pad=90):
    (x0,y0,x1,y1),w=bounds(F(font),'Erdem Melih',size)
    d,_=text_path(F(font),'Erdem Melih',size,0,0)
    W=x1-x0; body=f'<path fill="{ink}" d="{d}"/>'
    bot=y1
    if swash_on:
        sy=y1*0.55+size*0.10
        p0=(x0+W*0.10,sy+size*0.06); p3=(x1+W*0.05,sy-size*0.10)
        p1=(x0+W*0.40,sy+size*0.13); p2=(x0+W*0.80,sy-size*0.02)
        body+=f'<path fill="{ink}" d="{swash(p0,p1,p2,p3,size*0.030)}"/>'
        bot=max(bot,sy+size*0.12)
    if sub:
        sd,sw=text_path(F('CormorantSC'),sub,subsize,(x0+x1)/2,bot+subsize*2.3,tracking=tr,anchor='middle')
        body+=f'<path fill="{ink}" d="{sd}"/>'
    else: sw=0; subsize=0
    bx0=min(x0,(x0+x1)/2-sw/2); bx1=max(x1+W*0.05,(x0+x1)/2+sw/2); by1=bot+subsize*2.3
    vb=(bx0-pad,y0-pad,bx1-bx0+2*pad,by1-y0+2*pad*0.9)
    return body,vb
def svg(body,vb,bg=None,scale=1.0):
    x,y,w,h=vb; b=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w*scale:.0f}" height="{h*scale:.0f}" viewBox="{x:.1f} {y:.1f} {w:.1f} {h:.1f}">{b}{body}</svg>'
