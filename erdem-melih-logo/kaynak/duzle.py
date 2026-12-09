# Konturu düzler: köşeleri sabit tutar, aradaki kenarlara geniş pencereli Savitzky-Golay uydurması uygular.
import numpy as np, potrace, sys, math
from PIL import Image, ImageFilter
from shapely.geometry import Polygon
from shapely.ops import unary_union
WIN=int(sys.argv[1]) if len(sys.argv)>1 else 61     # nokta (aralık 2 px)
CORNER=float(sys.argv[2]) if len(sys.argv)>2 else 38  # derece
a=np.load('alpha.npy'); H,W=a.shape
orn_end=900; o=a[:orn_end]; cols=np.where(o.max(0)>0.5)[0]; c=int(round((cols.min()+cols.max())/2))
o2=np.zeros_like(o); o2[:,:c]=o[:,:c]; mir=o[:,:c][:,::-1]; o2[:,c:c+mir.shape[1]]=mir[:,:W-c]; a2=a.copy(); a2[:orn_end]=o2
s=np.array(Image.fromarray((a2*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))).astype(float)/255
path=potrace.Bitmap(~(s>0.5)).trace(turdsize=40,alphamax=0.9,opticurve=False)
def sample(curve,step=2.0):
    pts=[]; p=curve.start_point; p=(p.x,p.y)
    for seg in curve.segments:
        e=(seg.end_point.x,seg.end_point.y)
        if seg.is_corner:
            for q0,q1 in ((p,(seg.c.x,seg.c.y)),((seg.c.x,seg.c.y),e)):
                n=max(1,int(math.dist(q0,q1)/step))
                pts+= [(q0[0]+(q1[0]-q0[0])*i/n,q0[1]+(q1[1]-q0[1])*i/n) for i in range(n)]
        else:
            c1=(seg.c1.x,seg.c1.y); c2=(seg.c2.x,seg.c2.y); L=math.dist(p,c1)+math.dist(c1,c2)+math.dist(c2,e); n=max(2,int(L/step))
            for i in range(n):
                t=i/n; u=1-t; pts.append(tuple(u**3*a0+3*u*u*t*b+3*u*t*t*cc+t**3*d for a0,b,cc,d in zip(p,c1,c2,e)))
        p=e
    P=np.array(pts)
    # eşit aralıklı yeniden örnekleme
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(np.vstack([P,P[:1]]),axis=0).T))]; L=d[-1]; n=int(L/step)
    t=np.linspace(0,L,n,endpoint=False); Pc=np.vstack([P,P[:1]])
    return np.c_[np.interp(t,d,Pc[:,0]),np.interp(t,d,Pc[:,1])]
def sg_coef(w,order=3):
    h=w//2; x=np.arange(-h,h+1); A=np.vander(x,order+1,increasing=True); return np.linalg.pinv(A)[0]
def smooth_ring(P):
    n=len(P); k=4
    v1=P-np.roll(P,k,0); v2=np.roll(P,-k,0)-P
    ang=np.degrees(np.abs(np.arctan2(v1[:,0]*v2[:,1]-v1[:,1]*v2[:,0],(v1*v2).sum(1))))
    corners=[i for i in range(n) if ang[i]>CORNER and ang[i]==ang[max(0,i-k):i+k+1].max()]
    out=P.copy()
    if not corners: corners=[0]; closed=True
    else: closed=False
    for ci in range(len(corners)):
        i0=corners[ci]; i1=corners[(ci+1)%len(corners)]
        idx=(np.arange(i0,i1 if i1>i0 else i1+n)%n) if not closed else np.arange(n)
        seg=P[idx]; m=len(seg)
        w=min(WIN, (m//2)*2-1)
        if w<7: continue
        cf=sg_coef(w); h=w//2
        if closed:
            ext=np.vstack([seg[-h:],seg,seg[:h]])
        else:
            # uçları sabit: yansıtmalı uzatma (nokta simetrisi) köşeyi korur
            ext=np.vstack([2*seg[0]-seg[h:0:-1],seg,2*seg[-1]-seg[-2:-h-2:-1]])
        sm=np.c_[np.convolve(ext[:,0],cf[::-1],'valid'),np.convolve(ext[:,1],cf[::-1],'valid')]
        out[idx]=sm
    return out
rings=[smooth_ring(sample(cv)) for cv in path]
def area(P): x,y=P[:,0],P[:,1]; return 0.5*np.sum(x*np.roll(y,-1)-np.roll(x,-1)*y)
polys=[(area(P),Polygon(P).buffer(0).simplify(0.25)) for P in rings]
big=max(polys,key=lambda t:abs(t[0]))[0]; sg=1 if big>0 else -1
# iç içe konturlar: her kontur kendisini kapsayan kontur sayısına göre dolu ya da boş
pl=[p for _,p in polys]
g=Polygon()
for i,p in enumerate(pl):
    depth=sum(1 for j,q in enumerate(pl) if j!=i and q.contains(p.representative_point()) and q.area>p.area)
    g = g.union(p) if depth%2==0 else g.difference(p)
def to_path(g):
    ps=[g] if g.geom_type=='Polygon' else list(g.geoms); o=[]
    for p in ps:
        for r in [p.exterior]+list(p.interiors):
            cc=list(r.coords); o.append('M'+'L'.join(f'{x:.1f},{y:.1f}' for x,y in cc[:-1])+'Z')
    return ''.join(o)
open('duz.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><path fill="currentColor" fill-rule="evenodd" d="{to_path(g)}"/></svg>')
import pickle; pickle.dump(g,open('duz.pkl','wb'))
print('ok',len(pl))
