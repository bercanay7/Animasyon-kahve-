import sys; sys.path.insert(0,'.')
from glyph import text_path, bounds, shape, font
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen
def glyph_boxes(f,text,size,tracking,axes):
    tt,hf,upm=font(f,axes); gl,w=shape(f,text,size,tracking,axes)
    gs=tt.getGlyphSet(); s=size/upm; out=[]
    for g,x,y in gl:
        bp=BoundsPen(gs); gs[g].draw(TransformPen(bp,(s,0,0,-s,x*s,-y*s))); out.append(bp.bounds)
    return out
def line_fit(f,text,size,axes,W):
    # find tracking so that ink width == W
    lo,hi=-0.5,1.5
    for _ in range(40):
        t=(lo+hi)/2; bx=glyph_boxes(f,text,size,t,axes)
        w=bx[-1][2]-bx[0][0]
        if w>W: hi=t
        else: lo=t
    return t,bx
def fit_size(f,axes,W,tb=0.02):
    ws=[]
    for t in ('ERDEM','MELIH'):
        bx=glyph_boxes(f,t,100,tb,axes); ws.append(bx[-1][2]-bx[0][0])
    return 100*W/max(ws)
def block(f,axes,size,W,x0,y0,ink,dot_col,lead=0.16,dot_r=None,tb=0.02):
    if size is None: size=fit_size(f,axes,W,tb)
    """ERDEM / MELIH justified block; left ink edge at x0, top of caps at y0"""
    s=''
    t1,b1=line_fit(f,'ERDEM',size,axes,W); t2,b2=line_fit(f,'MELIH',size,axes,W)
    cap=-b1[0][1]  # cap height (top is negative y)
    y1=y0+cap; y2=y1+cap+size*lead
    d1,_=text_path(f,'ERDEM',size,x0-b1[0][0],y1,t1,axes); d2,_=text_path(f,'MELIH',size,x0-b2[0][0],y2,t2,axes)
    s+=f'<path fill="{ink}" d="{d1} {d2}"/>'
    ib=b2[3]; icx=x0-b2[0][0]+(ib[0]+ib[2])/2; stem=ib[2]-ib[0]
    r=dot_r or stem*0.62
    gap=y2-cap-y1
    s+=f'<circle cx="{icx:.2f}" cy="{y1+gap/2:.2f}" r="{r:.2f}" fill="{dot_col}"/>'
    return s, y2
