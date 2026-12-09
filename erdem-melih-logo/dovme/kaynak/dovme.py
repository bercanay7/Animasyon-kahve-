# Dövme bağı: siyah-gri dövmenin kırbaç gölgelemesi (seyrelen nokta), mürekkep damlası.
import math, random
from shapely.geometry import Point, box, Polygon, LineString
from shapely.ops import unary_union
from shapely import affinity
from geo import swash, to_path
from kuyruk3 import alt_kivrim
from stag import parts, clean
def poisson(region,rmin,seed=7):
    # Bridson Poisson disk örneklemesi (tohumlu, belirlenimci)
    rnd=random.Random(seed); x0,y0,x1,y1=region.bounds; cs=rmin/math.sqrt(2)
    grid={}; pts=[]; act=[]
    def ok(p):
        gx,gy=int((p[0]-x0)/cs),int((p[1]-y0)/cs)
        for i in range(gx-2,gx+3):
            for j in range(gy-2,gy+3):
                q=grid.get((i,j))
                if q and (q[0]-p[0])**2+(q[1]-p[1])**2<rmin*rmin: return False
        return True
    def add(p): pts.append(p); act.append(p); grid[(int((p[0]-x0)/cs),int((p[1]-y0)/cs))]=p
    for _ in range(200):
        p=(rnd.uniform(x0,x1),rnd.uniform(y0,y1))
        if region.contains(Point(p)): add(p); break
    while act:
        i=rnd.randrange(len(act)); c=act[i]; found=False
        for _ in range(24):
            a=rnd.uniform(0,2*math.pi); r=rnd.uniform(rmin,2*rmin); p=(c[0]+r*math.cos(a),c[1]+r*math.sin(a))
            if x0<=p[0]<=x1 and y0<=p[1]<=y1 and ok(p) and region.contains(Point(p)): add(p); found=True; break
        if not found: act.pop(i)
    return pts
def whip(shape,axis,t0,t1,rmin=0.016,r0=0.0085,seed=7,spread=0.0,keep_solid=True,power=1.6):
    """shape: gölgelenecek alan; axis: (p,q) gölgenin yönü; t0..t1 arası katıdan seyrek noktaya."""
    (ax,ay),(bx,by)=axis; L=math.hypot(bx-ax,by-ay); ux,uy=(bx-ax)/L,(by-ay)/L
    def tt(p): return ((p[0]-ax)*ux+(p[1]-ay)*uy)/L
    # katı bölüm: t<t0
    far=10; nx,ny=-uy,ux
    def half(t):  # t'nin gerisindeki yarı düzlem
        cx,cy=ax+ux*L*t,ay+uy*L*t
        return Polygon([(cx+nx*far,cy+ny*far),(cx-nx*far,cy-ny*far),(cx-nx*far-ux*far,cy-ny*far-uy*far),(cx+nx*far-ux*far,cy+ny*far-uy*far)])
    solid=shape.intersection(half(t0)) if keep_solid else Polygon()
    reg=shape.buffer(spread).difference(half(t0-0.02)) if spread else shape.difference(half(t0-0.02))
    rnd=random.Random(seed+1); dots=[]
    for p in poisson(reg,rmin,seed):
        s=(tt(p)-t0)/(t1-t0)
        if s<0: s=0
        if s>1: continue
        if rnd.random()<(1-s)**power:
            dots.append(Point(p).buffer(r0*(1-0.55*s),12))
    return unary_union([solid]+dots)
def damla(cx,top,h,w):
    # mürekkep damlası: sivri üst, yuvarlak alt (y aşağı)
    r=w/2; cy=top+h-r
    left=[(cx-r*(1-k/30)**1.6, cy-(h-r)*k/30) for k in range(31)]          # sol kenar: aşağıdan uca
    right=[(cx+r*(k/30)**1.6, cy-(h-r)*(1-k/30)) for k in range(1,31)]     # sağ kenar: uçtan aşağı
    import math
    arc=[(cx+r*math.cos(math.radians(a)), cy+r*math.sin(math.radians(a))) for a in range(1,180)]  # sağdan alttan sola
    return Polygon(left+right+arc).buffer(0)
