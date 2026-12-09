# Erdem Melih, altıncı yön: süssüz çağdaş harfler, tek kalınlık (monoline) iskelet.
# Aynı iskelet iki ağırlıkta: kıl çizgi (fine line dövme) ve kalın geniş.
# M'nin çaprazları her ağırlıkta uca doğru sivrilir ve taban çizgisinin altında iğne ucu olur.
import math
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
H=100.0
P=dict(s=4.0, k=1.0, needle=1.30, sp=14.0, dot='square')
def ell(cx,cy,rx,ry,a0,a1,n=120):
    return [(cx+rx*math.cos(a0+(a1-a0)*i/n), cy+ry*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
def bowl(x0,y0,y1,xs,rx,s):
    hy=(y1-y0)/2; cy=y0+hy
    o=Polygon([(x0,y0),(xs,y0)]+ell(xs,cy,rx,hy,-math.pi/2,math.pi/2)+[(x0,y1)])
    i=Polygon([(x0,y0+s),(xs,y0+s)]+ell(xs,cy,rx-s,hy-s,-math.pi/2,math.pi/2)+[(x0,y1-s)])
    return o.difference(i)
def taper(ax0,ax1,tip,w_tip=0.35,p=1.25,n=80):
    tx,ty=tip; L=[];R=[]
    for i in range(n+1):
        u=i/n; f=(1-u)**p; cx=(ax0+ax1)/2+(tx-(ax0+ax1)/2)*u; y=ty*u
        hw=((ax1-ax0)/2)*f+w_tip/2*(1-f); L.append((cx-hw,y)); R.append((cx+hw,y))
    return Polygon(L+R[::-1])
def W(n): return n*P['k']
def E(x):
    s=P['s']; w=W(54)
    return unary_union([box(x,0,x+s,H),box(x,0,x+w,s),box(x,H/2-s/2,x+w*0.86,H/2+s/2),box(x,H-s,x+w,H)]),w,1.0,0.35
def L(x):
    s=P['s']; w=W(50); return unary_union([box(x,0,x+s,H),box(x,H-s,x+w,H)]),w,1.0,0.3
def I(x,dot=True):
    s=P['s']; g=[box(x,0,x+s,H)]
    if dot:
        d=max(s*1.25,5.0); cx=x+s/2; cy=-d*1.9
        g.append(box(cx-d/2,cy-d/2,cx+d/2,cy+d/2))
    return unary_union(g),s,1.0,1.0
def Hh(x):
    s=P['s']; w=W(66)
    return unary_union([box(x,0,x+s,H),box(x+w-s,0,x+w,H),box(x,H/2-s/2,x+w,H/2+s/2)]),w,1.0,1.0
def D(x):
    s=P['s']; w=W(70); rx=min(w*0.62,H/2+8); xs=x+w-rx
    return unary_union([box(x,0,x+s,H),bowl(x+s/2,0,H,xs,rx,s)]),w,1.0,0.6
def R(x):
    s=P['s']; w=W(60); hb=H*0.54; rx=min(w*0.5,hb/2+10); xs=x+w-rx-2
    b=bowl(x+s/2,0,hb,xs,rx,s)
    x1=xs-2; leg=Polygon([(x1,hb-s),(x1+s*1.15,hb-s),(x+w+1,H),(x+w+1-s*1.15,H)])
    return unary_union([box(x,0,x+s,H),b,leg]),w+1,1.0,0.35
def M(x,needle=True):
    s=P['s']; w=W(86); tip=(x+w/2, H*P['needle'] if needle else H)
    a=s*1.15
    g=unary_union([box(x,0,x+s,H),box(x+w-s,0,x+w,H),taper(x,x+a,tip),taper(x+w-a,x+w,tip)])
    return g,w,1.0,1.0
GL={'E':E,'L':L,'I':I,'H':Hh,'D':D,'R':R,'M':M}
def word(text,x0=0,sp=None,needle=True,dot=True,space=4.0):
    sp=P['sp'] if sp is None else sp; x=x0; out=[]; prev=None
    for ch in text:
        if ch==' ': x+=sp*((prev or 1.0)+space); prev=1.0; continue
        lb=1.0
        if prev is not None: x+=sp*(prev+lb)
        g,w,lb,rb=(M(x,needle) if ch=='M' else I(x,dot) if ch=='I' else GL[ch](x))
        out.append(g); x+=w; prev=rb
    return out,x-x0
def to_path(g):
    polys=[g] if g.geom_type=='Polygon' else list(g.geoms); o=[]
    for p in polys:
        for r in [p.exterior]+list(p.interiors):
            c=list(r.coords); o.append('M'+' L'.join(f'{a:.2f},{b:.2f}' for a,b in c[:-1])+'Z')
    return ''.join(o)
def svgpaths(gs,ink,tf=''):
    return f'<g fill="{ink}" {tf}><path fill-rule="evenodd" d="{"".join(to_path(g) for g in gs)}"/></g>'
