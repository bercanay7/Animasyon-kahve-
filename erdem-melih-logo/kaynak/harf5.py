# Erdem Melih, beşinci kesim: aynı fikir (kalın dikey, kıl yatay, iğne ucu M), daha özenli çizim.
# - Dikeyler hafif bel verir (Optima gibi): uçlarda T, ortada T*waist.
# - Kıl çizgiler gövdeye küçük bir kavisle (bracket) bağlanır: harf başına morfolojik kapama.
# - M'nin çaprazları düz üçgen değil, içbükey sivrilen iğne.
# - Optik aralık: düz kenar, yuvarlak kenar, açık kenar için ayrı yan boşluk.
# - İ'nin noktası iğne ucunu tekrar eden baklava.
# Birim: büyük harf yüksekliği H=100. Geometri shapely (BSD-3) ile kurulur, SVG yoluna çevrilir.
import math
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
H=100.0
P=dict(spur=1, sh=9.0, sw=3.2, T=15.0, t=3.6, waist=0.92, needle=1.36, bracket=2.6, sp=12.5, dot='diamond')

def stem(x,w=None):
    w=P['T'] if w is None else w; k=P['waist']; n=40; L=[];R=[]
    for i in range(n+1):
        y=H*i/n; s=1-(1-k)*math.sin(math.pi*i/n)   # ortada daralır
        d=w*(1-s)/2; L.append((x+d,y)); R.append((x+w-d,y))
    return Polygon(L+R[::-1])
def hbar(x,y,w,t=None): t=P['t'] if t is None else t; return box(x,y,x+w,y+t)
def ell(cx,cy,rx,ry,a0,a1,n=90):
    return [(cx+rx*math.cos(a0+(a1-a0)*i/n), cy+ry*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
def bowl(x0,y0,y1,xs,rx,thick,t):
    # x0: gövdenin iç kenarı; xs: kavisin başladığı x; dış elips ve iç elips
    hy=(y1-y0)/2; cy=y0+hy
    outer=[(x0,y0),(xs,y0)]+ell(xs,cy,rx,hy,-math.pi/2,math.pi/2)+[(x0,y1)]
    inner=[(x0,y0+t),(xs,y0+t)]+ell(xs,cy,rx-thick,hy-t,-math.pi/2,math.pi/2)+[(x0,y1-t)]
    return Polygon(outer).difference(Polygon(inner))
def needle_hair(ax0,ax1,tip,w_tip=0.5,p=1.35,n=60):
    # üstte ax0..ax1 genişliğinde başlar, içbükey profille uca sivrilir
    tx,ty=tip; L=[];R=[]
    for i in range(n+1):
        s=i/n; f=(1-s)**p
        cx=(ax0+ax1)/2+(tx-(ax0+ax1)/2)*s; y=ty*s
        hw=((ax1-ax0)/2)*f+w_tip/2*(1-f)
        L.append((cx-hw,y)); R.append((cx+hw,y))
    return Polygon(L+R[::-1])
def spur(xe,y,down=True,h=None,w=None):
    h=P['sh'] if h is None else h; w=P['sw'] if w is None else w; n=24
    pts=[(xe,y)]
    for i in range(n+1):
        u=i/n; yy=h*(1-u); pts.append((xe-w*(u**1.7), y+yy if down else y-yy))
    return Polygon(pts).buffer(0)
def finish(parts):
    g=unary_union(parts); b=P['bracket']
    if b>0: g=g.buffer(b,join_style='round',resolution=16).buffer(-b,join_style='round',resolution=16)
    return g

# her harf: (geometri, genişlik, sol yan boşluk çarpanı, sağ yan boşluk çarpanı)
# çarpanlar: düz kenar 1.0, yuvarlak 0.62, açık 0.30
def E(x):
    T,t=P['T'],P['t']; W=50
    h=x+T/2; g=[stem(x),hbar(h,0,W*0.95-T/2),hbar(h,H*0.485-t/2,W*0.80-T/2),hbar(h,H-t,W-T/2)]
    if P['spur']: g+=[spur(x+W*0.95,0,True),spur(x+W*0.80,H*0.485-t/2,False,P['sh']*0.55),spur(x+W*0.80,H*0.485+t/2,True,P['sh']*0.55),spur(x+W,H,False)]
    return finish(g),W,1.0,0.30
def L(x):
    T,t=P['T'],P['t']; W=46
    g=[stem(x),hbar(x+T/2,H-t,W-T/2)]
    if P['spur']: g.append(spur(x+W,H,False))
    return finish(g),W,1.0,0.25
def I(x,dot=True):
    T=P['T']; g=[stem(x)]; extra=None
    if dot:
        r=T*0.58; cx=x+T/2; cy=-r*2.05
        if P['dot']=='diamond': extra=Polygon([(cx,cy-r*1.25),(cx+r,cy),(cx,cy+r*1.25),(cx-r,cy)])
        else: extra=Polygon(ell(cx,cy,r,r,0,2*math.pi,64))
    g=finish(g)
    if extra is not None: g=unary_union([g,extra])
    return g,T,1.0,1.0
def Hh(x):
    T,t=P['T'],P['t']; W=64
    return finish([stem(x),stem(x+W-T),hbar(x+T/2,H*0.48-t/2,W-T)]),W,1.0,1.0
def D(x):
    T,t=P['T'],P['t']; W=66; rx=W*0.60; xs=x+W-rx
    return finish([stem(x),bowl(x+T*0.5,0,H,xs,rx,T*1.02,t)]),W,1.0,0.62
def R(x):
    T,t=P['T'],P['t']; W=58; hb=H*0.53; rx=W*0.43; xs=x+W-rx-5
    b=bowl(x+T*0.5,0,hb,xs,rx,T*0.92,t)
    x1=x+T+(xs-x-T)*0.35; lw=T*0.90
    leg=Polygon([(x1,hb-t),(x1+lw,hb-t),(x+W+1.5,H),(x+W+1.5-lw*1.08,H)])
    return finish([stem(x),b,leg]),W+1.5,1.0,0.32
def M(x,needle=True):
    T,t=P['T'],P['t']; W=82
    tip=(x+W/2, H*P['needle'] if needle else H)
    w0=t*2.6
    left=needle_hair(x+T-w0,x+T,tip); right=needle_hair(x+W-T,x+W-T+w0,tip)
    body=finish([stem(x),stem(x+W-T)])
    g=unary_union([body,left,right])
    return g,W,1.0,1.0
GL={'E':E,'L':L,'I':I,'H':Hh,'D':D,'R':R,'M':M}

def word(text,x0=0,sp=None,needle=True,dot=True,space=4.6):
    sp=P['sp'] if sp is None else sp
    x=x0; geoms=[]; prev=None
    for ch in text:
        if ch==' ': x+=sp*((prev or 1.0)+space); prev=1.0; continue
        fn=GL[ch]
        # önce sol yan boşluğu bilmek için bir kez sıfırda çiz
        _,w,lb,rb=fn(0) if ch not in 'MI' else (None,0,1.0,1.0)
        if prev is not None: x+=sp*(prev+lb)
        if ch=='M': g,w,lb,rb=M(x,needle)
        elif ch=='I': g,w,lb,rb=I(x,dot)
        else: g,w,lb,rb=fn(x)
        geoms.append(g); x+=w; prev=rb
    return geoms, x-x0

def to_path(g):
    out=[]
    polys=[g] if g.geom_type=='Polygon' else list(g.geoms)
    for p in polys:
        for ring in [p.exterior]+list(p.interiors):
            c=list(ring.coords)
            out.append('M'+' L'.join(f'{a:.2f},{b:.2f}' for a,b in c[:-1])+'Z')
    return ''.join(out)
def svgpaths(geoms,ink,tf=''):
    d=''.join(to_path(g) for g in geoms)
    return f'<g fill="{ink}" {tf}><path fill-rule="evenodd" d="{d}"/></g>'
