# Bir yazı karakterinin M'sini iğne ucuna çevirir: M'nin taban çizgisindeki orta tepe noktası aşağı uzatılır ve sivriltilir.
import sys; sys.path.insert(0,'.')
from glyph import font, shape
from fontTools.pens.recordingPen import DecomposingRecordingPen as _DRP
class RecordingPen(_DRP):
    def __init__(self,gs=None): super().__init__(gs)
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
def cap_height(tt):
    os2=tt['OS/2']; ch=getattr(os2,'sCapHeight',0)
    if not ch:
        gs=tt.getGlyphSet(); bp=BoundsPen(gs); gs['H'].draw(bp); ch=bp.bounds[3]
    return ch
def needle_M(gs,gname,ch,depth=0.36,solid=0.11,tip=0.004):
    # M'nin ortadaki V'si: en alttaki nokta(lar) iğnenin ucuna, V'nin iç tepe noktası ucun biraz üstüne taşınır.
    rp=RecordingPen(gs); gs[gname].draw(rp)
    bp=BoundsPen(gs); gs[gname].draw(bp); x0,y0,x1,y1=bp.bounds; w=x1-x0; cx=(x0+x1)/2
    mids=[]
    for i,(op,args) in enumerate(rp.value):
        for j,pt in enumerate(args):
            if pt is None: continue
            x,y=pt
            if x0+w*0.3<x<x0+w*0.7 and y<ch*0.8: mids.append((y,x,i,j))
    if not mids: return rp,False
    mids.sort(); eps=ch*0.012
    bot=[m for m in mids if m[0]<=mids[0][0]+eps]
    rest=[m for m in mids if m[0]>mids[0][0]+eps]
    notch=[m for m in rest if m[0]<=rest[0][0]+eps] if rest else []
    ty=-ch*depth; mv={}
    for grp,yy,hw in ((bot,ty,ch*tip/2),(notch,ty+ch*solid,ch*0.002)):
        for y,x,i,j in grp:
            side=0 if len(grp)==1 else (-1 if x<cx else 1)
            mv[(i,j)]=(cx+side*hw,yy)
    new=[]
    for i,(op,args) in enumerate(rp.value):
        new.append((op,tuple(mv.get((i,j),pt) for j,pt in enumerate(args))))
    rp.value=new; return rp,True
def text_path(path,text,size,x0=0,y0=0,tracking=0.0,depth=0.34,needle=True):
    tt,f,upm=font(path); gl,w=shape(path,text,size,tracking)
    gs=tt.getGlyphSet(); pen=SVGPathPen(gs); s=size/upm; ch=cap_height(tt)
    cm=tt.getBestCmap(); mname=cm[ord('M')]; ok=True
    for g,x,y in gl:
        tp=TransformPen(pen,(s,0,0,-s,x0+x*s,y0-y*s))
        if needle and g==mname:
            rp,ok=needle_M(gs,g,ch,depth); rp.replay(tp)
        else: gs[g].draw(tp)
    return pen.getCommands(), w, ch*s, ok
