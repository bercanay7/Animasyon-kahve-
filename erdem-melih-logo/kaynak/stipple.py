# Noktalama (dotwork) küre: ışık sol üstten. Tohumlu, belirlenimci.
import math, random
def sphere_tone(x,y, light=(-0.55,-0.62,0.56), rim=0.22):
    r2=x*x+y*y
    if r2>1: return None
    z=math.sqrt(1-r2); L=math.sqrt(sum(c*c for c in light)); lx,ly,lz=[c/L for c in light]
    lam=x*lx+y*ly+z*lz
    b=max(0.0,lam)
    # yansıyan ışık: gölge tarafında kenara yakın hafif aydınlanma (realizmin imzası)
    back=max(0.0,-lam)
    refl=rim*(1-z)**1.6*min(1.0,back*2.2)
    # yumuşak terminatör
    b=0.02+0.98*(b**0.9)+refl
    return min(1.0,b)

def stipple(R, mode='dark_ink', seed=7, rmin=None, dot=None, gamma=1.25, maxpts=60000, floor=0.03):
    """mode='dark_ink': nokta yoğunluğu = gölge (açık zemin). 'light_ink': yoğunluk = ışık (koyu zemin)."""
    rnd=random.Random(seed)
    rmin = rmin or R*0.018
    dot = dot or rmin*0.42
    cell=rmin/1.4142
    grid={}
    pts=[]
    def dens(x,y):
        t=sphere_tone(x/R,y/R)
        if t is None: return 0
        d=(1-t) if mode=='dark_ink' else t
        return d**gamma
    tries=int((2*R/cell)**2*6)
    for _ in range(tries):
        x=rnd.uniform(-R,R); y=rnd.uniform(-R,R)
        if x*x+y*y>(R-dot)**2: continue
        d=dens(x,y)
        d=max(d,floor)
        r=rmin/math.sqrt(d)
        if r>R*0.25: continue
        gx,gy=int((x+R)/cell),int((y+R)/cell); k=int(r/cell)+1
        ok=True
        for i in range(gx-k,gx+k+1):
            for j in range(gy-k,gy+k+1):
                for (px,py,pr) in grid.get((i,j),()):
                    if (px-x)**2+(py-y)**2 < (max(r,pr)*0.9)**2: ok=False;break
                if not ok:break
            if not ok:break
        if not ok: continue
        grid.setdefault((gx,gy),[]).append((x,y,r)); pts.append((x,y,d))
        if len(pts)>=maxpts:break
    return [(x,y,dot*(0.62+0.85*d)) for x,y,d in pts]
