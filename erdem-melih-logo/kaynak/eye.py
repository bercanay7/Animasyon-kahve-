# Gravür göz: kapaklar, iris lifleri, küre halkaları, ışık noktası
import math, random
def bez(p0,p1,p2,p3,t):
    u=1-t
    return (u**3*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t**3*p3[0],
            u**3*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t**3*p3[1])
UP=((-232,12),(-150,-148),(92,-140),(234,-10))
LO=((-232,12),(-100,80),(140,92),(234,-10))
CR=((-150,-92),(-70,-190),(95,-188),(178,-86))
IC=(4,-6); IR=100; PR=37
def curve_pts(c,n=200): return [bez(*c,i/n) for i in range(n+1)]
def taper(c, wmax, side=-1, n=160, pw=0.75, skew=0.0):
    """tapered ribbon on one side of curve (side=-1 above for normal pointing up)"""
    pts=curve_pts(c,n); A=[];B=[]
    for i,(x,y) in enumerate(pts):
        j=min(i+1,n); k=max(i-1,0)
        dx=pts[j][0]-pts[k][0]; dy=pts[j][1]-pts[k][1]; L=math.hypot(dx,dy) or 1
        nx,ny=-dy/L,dx/L
        if ny>0: nx,ny=-nx,-ny  # point up
        s=i/n; w=wmax*(math.sin(math.pi*min(1,max(0,(s+skew*(s-0.5)))))**pw)
        A.append((x,y)); B.append((x+side*-1*nx*w if False else x+nx*w*(-side), y+ny*w*(-side)))
    poly=A+B[::-1]
    return 'M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in poly)+'Z'
def opening_path():
    a=curve_pts(UP); b=curve_pts(LO)
    poly=a+b[::-1]
    return 'M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in poly)+'Z'
def upper_y(x):
    # y of upper lid at x (sample)
    best=None
    for i in range(201):
        p=bez(*UP,i/200)
        if best is None or abs(p[0]-x)<abs(best[0]-x): best=p
    return best[1]
def strip(pts,ws):
    A=[];B=[];n=len(pts)
    for i,(x,y) in enumerate(pts):
        j=min(i+1,n-1); k=max(i-1,0)
        dx=pts[j][0]-pts[k][0]; dy=pts[j][1]-pts[k][1]; L=math.hypot(dx,dy) or 1
        nx,ny=-dy/L,dx/L; w=ws[i]/2
        A.append((x+nx*w,y+ny*w)); B.append((x-nx*w,y-ny*w))
    poly=A+B[::-1]
    return 'M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in poly)+'Z'
LIGHT=(-0.5,-0.62,0.6)
def sphere_dark(x,y,Rs=250):
    X=(x-IC[0])/Rs; Y=(y-IC[1])/Rs; r2=X*X+Y*Y
    if r2>=1: return 1
    Z=math.sqrt(1-r2); L=math.sqrt(sum(c*c for c in LIGHT))
    lam=(X*LIGHT[0]+Y*LIGHT[1]+Z*LIGHT[2])/L
    return 1-max(0,lam)
UPS=None
def lid_shadow(x,y):
    global UPS
    if UPS is None: UPS={int(xx):upper_y(xx) for xx in range(-240,241,4)}
    xx=max(-240,min(240,int(round(x/4))*4)); d=y-UPS[xx]
    return math.exp(-max(0,d)/30)
def sclera_rings(spacing=6.2, wmax=2.5, seed=3):
    out=[]
    r=IR+10
    while r<250:
        n=int(2*math.pi*r/2.0)
        a0=math.pi*0.5  # start at bottom (usually light) to avoid seam
        vals=[]
        for i in range(n+1):
            a=a0+2*math.pi*i/n
            x=IC[0]+r*math.cos(a); y=IC[1]+r*math.sin(a)
            d=0.62*sphere_dark(x,y,300)**2.0+0.95*lid_shadow(x,y)
            vals.append((x,y,wmax*min(1.0,d)**1.3))
        segs=[];cur=[]
        for x,y,w in vals:
            if w>0.22: cur.append((x,y,w))
            else:
                if len(cur)>2: segs.append(cur)
                cur=[]
        if len(cur)>2: segs.append(cur)
        for sg in segs:
            p=[(x,y) for x,y,w in sg]; w=[w for x,y,w in sg]; w[0]=w[-1]=0.15
            out.append(strip(p,w))
        r+=spacing
    return out
def iris_fibers(n=210, seed=11):
    rnd=random.Random(seed); out=[]
    for i in range(n):
        a=2*math.pi*(i+rnd.uniform(-0.3,0.3))/n
        ca,sa=math.cos(a),math.sin(a)
        # light from upper-left lights the opposite (lower-right) inner iris
        lit=max(0,(ca*0.6+sa*0.75))  # lower-right
        d=0.55-0.38*lit
        d+=0.5*lid_shadow(IC[0]+IR*0.8*ca, IC[1]+IR*0.8*sa)
        d=max(0.12,min(1,d))
        r0=PR+rnd.uniform(1,6); r1=IR-rnd.uniform(0,10)
        m=12; pts=[];ws=[]
        wob=rnd.uniform(-0.06,0.06)
        for k in range(m+1):
            t=k/m; rr=r0+(r1-r0)*t; aa=a+wob*math.sin(t*math.pi)
            pts.append((IC[0]+rr*math.cos(aa),IC[1]+rr*math.sin(aa)))
            ws.append(max(0.15,(0.4+2.6*d)*(0.55+0.6*t)*(1 if 0<k<m else 0.25)))
        out.append(strip(pts,ws))
    return out
def collarette(seed=5):
    rnd=random.Random(seed); n=90; pts=[]
    ph=[rnd.uniform(0,6.28) for _ in range(3)]
    for i in range(n):
        a=2*math.pi*i/n
        r=58+3.2*math.sin(7*a+ph[0])+2.0*math.sin(13*a+ph[1])+1.2*math.sin(23*a+ph[2])
        pts.append((IC[0]+r*math.cos(a),IC[1]+r*math.sin(a)))
    return 'M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in pts)+'Z'
def eye_svg(ink, uid='g', with_crease=True, mode='light', paper=None, simple=False):
    """mode='light': ink lines on any light bg. mode='dark': opening filled with `ink` (light colour),
    lines knocked out (transparent), lids in `ink`. Works on transparent backgrounds."""
    clip=opening_path()
    D=[]
    D.append(f'<clipPath id="{uid}o"><path d="{clip}"/></clipPath>'
             f'<mask id="{uid}m" maskUnits="userSpaceOnUse" x="-300" y="-300" width="600" height="600"><rect x="-300" y="-300" width="600" height="600" fill="#fff"/>'
             f'<circle cx="{IC[0]-33}" cy="{IC[1]-34}" r="15" fill="#000"/><circle cx="{IC[0]+26}" cy="{IC[1]+24}" r="4.2" fill="#000"/></mask>'
             f'<mask id="{uid}s" maskUnits="userSpaceOnUse" x="-300" y="-300" width="600" height="600"><rect x="-300" y="-300" width="600" height="600" fill="#fff"/><circle cx="{IC[0]}" cy="{IC[1]}" r="{IR+6}" fill="#000"/></mask>')
    def inner(col):
        g=[f'<g clip-path="url(#{uid}o)" fill="{col}">']
        if not simple:
            g.append(f'<g mask="url(#{uid}s)">'+''.join(f'<path d="{p}"/>' for p in sclera_rings())+'</g>')
        g.append(f'<g mask="url(#{uid}m)">')
        if simple:
            g.append(f'<circle cx="{IC[0]}" cy="{IC[1]}" r="{IR}"/>')
        else:
            g.append(f'<circle cx="{IC[0]}" cy="{IC[1]}" r="{IR-2.5}" fill="none" stroke="{col}" stroke-width="6"/>')
            g.append(''.join(f'<path d="{p}"/>' for p in iris_fibers()))
            g.append(f'<path d="{collarette()}" fill="none" stroke="{col}" stroke-width="1.3"/>')
            g.append(f'<circle cx="{IC[0]}" cy="{IC[1]}" r="{PR}"/>')
        g.append('</g></g>')
        return ''.join(g)
    out=[]
    if mode=='light':
        out.append('<defs>'+''.join(D)+'</defs>')
        out.append(inner(ink))
    else:
        D.append(f'<mask id="{uid}k" maskUnits="userSpaceOnUse" x="-300" y="-300" width="600" height="600"><rect x="-300" y="-300" width="600" height="600" fill="#fff"/>{inner("#000")}</mask>')
        out.append('<defs>'+''.join(D)+'</defs>')
        out.append(f'<path d="{clip}" fill="{ink}" mask="url(#{uid}k)"/>')
        if simple:  # pupil stays dark: already knocked out
            pass
    lw=1.25 if simple else 1
    out.append(f'<g fill="{ink}"><path d="{taper(UP,15*lw,pw=0.7)}"/><path d="{taper(LO,4.2*lw*1.3 if simple else 4.2,side=1,pw=0.9)}"/>')
    if with_crease: out.append(f'<path d="{taper(CR,3.6*lw,pw=1.2)}"/>')
    out.append('</g>')
    return ''.join(out)
