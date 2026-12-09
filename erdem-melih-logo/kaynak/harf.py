# Erdem Melih için özel çizilmiş harfler: kalın dikey, kıl yatay/çapraz (yüksek kontrast, geometrik)
# Birim: büyük harf yüksekliği H=100. M'nin V'si taban çizgisinin altına iğne ucu gibi iner.
H=100.0
P=dict(T=15.0, t=4.0, needle=1.34, track=24.0)
def rect(x,y,w,h): return f'M{x:.2f},{y:.2f}h{w:.2f}v{h:.2f}h{-w:.2f}Z'
def poly(pts): return 'M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in pts)+'Z'
def E(x):
    T,t=P['T'],P['t']; W=50
    return [rect(x,0,T,H),rect(x,0,W,t),rect(x,H/2-t/2,W*0.84,t),rect(x,H-t,W,t)],W
def L(x):
    T,t=P['T'],P['t']; W=46
    return [rect(x,0,T,H),rect(x,H-t,W,t)],W
def I(x,dot=True):
    T=P['T']; s=[rect(x,0,T,H)]
    if dot:
        r=T*0.62; s.append(f'M{x+T/2-r:.2f},{-r*2.6:.2f}a{r:.2f},{r:.2f} 0 1,0 {2*r:.2f},0a{r:.2f},{r:.2f} 0 1,0 {-2*r:.2f},0Z')
    return s,T
def Hh(x):
    T,t=P['T'],P['t']; W=64
    return [rect(x,0,T,H),rect(x+W-T,0,T,H),rect(x,H/2-t/2,W,t)],W
def D(x):
    T,t=P['T'],P['t']; W=66; R=W*0.62; xb=x+W-R
    outer=f'M{x:.2f},0H{xb:.2f}A{R:.2f},{H/2:.2f} 0 0 1 {xb:.2f},{H:.2f}H{x:.2f}Z'
    inner=f'M{x+T:.2f},{t:.2f}H{xb:.2f}A{R-T:.2f},{H/2-t:.2f} 0 0 1 {xb:.2f},{H-t:.2f}H{x+T:.2f}Z'
    return [outer+inner],W
def R(x):
    T,t=P['T'],P['t']; W=58; hb=H*0.54; Rr=W*0.42; xr=x+W-Rr-6
    outer=f'M{x:.2f},0H{xr:.2f}A{Rr:.2f},{hb/2:.2f} 0 0 1 {xr:.2f},{hb:.2f}H{x:.2f}Z'
    inner=f'M{x+T:.2f},{t:.2f}H{xr:.2f}A{Rr-T*0.85:.2f},{hb/2-t:.2f} 0 0 1 {xr:.2f},{hb-t:.2f}H{x+T:.2f}Z'
    x1=x+T+(xr-x-T)*0.45; lw=T*0.92
    leg=poly([(x1,hb-t),(x1+lw,hb-t),(x+W,H),(x+W-lw,H)])
    return [outer+inner,rect(x,0,T,H),leg],W
def M(x,needle=True):
    T,t=P['T'],P['t']; W=82
    tip=(x+W/2, H*P['needle'] if needle else H)
    # kıl çaprazlar: sol direğin tepesinden uca, sağ direğin tepesinden uca
    def hair(ax,ay,bx,by,w0,w1):
        import math
        dx,dy=bx-ax,by-ay; L=math.hypot(dx,dy); ux,uy=-dy/L,dx/L
        return poly([(ax+ux*w0/2,ay+uy*w0/2),(bx+ux*w1/2,by+uy*w1/2),(bx-ux*w1/2,by-uy*w1/2),(ax-ux*w0/2,ay-uy*w0/2)])
    w0=t*2.4; tx,ty=tip
    left=poly([(x+T-w0,0),(x+T,0),(tx+0.35,ty),(tx-0.35,ty)])
    right=poly([(x+W-T,0),(x+W-T+w0,0),(tx+0.35,ty),(tx-0.35,ty)])
    return [rect(x,0,T,H),rect(x+W-T,0,T,H),left,right],W
GL={'E':E,'L':L,'I':I,'H':Hh,'D':D,'R':R,'M':M}
def word(text,x0=0,track=None,needle=True,dot=True):
    track=P['track'] if track is None else track
    x=x0; paths=[]
    for i,ch in enumerate(text):
        if ch==' ': x+=track*3.2; continue
        if ch=='M': p,w=M(x,needle)
        elif ch=='I': p,w=I(x,dot)
        else: p,w=GL[ch](x)
        paths+=p; x+=w+track
    return paths, x-track-x0
def svgpaths(paths,ink,tf=''):
    out=[]
    for p in paths:
        fr='evenodd' if p.count('Z')>1 and 'A' in p else 'nonzero'
        out.append(f'<path fill-rule="{fr}" d="{p}"/>')
    return f'<g fill="{ink}" {tf}>'+''.join(out)+'</g>'
