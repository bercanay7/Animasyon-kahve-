# metin -> SVG yolu (fontTools + harfbuzz)
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.varLib.instancer import instantiateVariableFont
import io
FD=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'fonts')+'/'
SP='/tmp/claude-0/s/249136054852/scratchpad/'
_cache={}
def font(name, axes=None):
    key=(name,tuple(sorted((axes or {}).items())))
    if key in _cache: return _cache[key]
    path = name if name.startswith('/') else FD+name
    tt=TTFont(path)
    if axes and 'fvar' in tt: tt=instantiateVariableFont(tt, axes)
    buf=io.BytesIO(); tt.flavor=None; tt.save(buf); data=buf.getvalue()
    tt=TTFont(io.BytesIO(data))
    face=hb.Face(data); f=hb.Font(face)
    _cache[key]=(tt,f,tt['head'].unitsPerEm); return _cache[key]

def shape(name, text, size, tracking=0.0, axes=None, features=None):
    """returns list of (glyphname, x_units) and total advance in px"""
    tt,f,upm=font(name,axes)
    buf=hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(f,buf,features or {"kern":True,"liga":True})
    order=tt.getGlyphOrder(); out=[]; x=0
    n=len(buf.glyph_infos)
    for i,(info,pos) in enumerate(zip(buf.glyph_infos,buf.glyph_positions)):
        out.append((order[info.codepoint], x+pos.x_offset, pos.y_offset))
        x+=pos.x_advance + (tracking*upm if i<n-1 else 0)
    return out, x*size/upm

def text_path(name, text, size, x0=0, y0=0, tracking=0.0, axes=None, anchor='start', features=None):
    tt,f,upm=font(name,axes)
    gl,w=shape(name,text,size,tracking,axes,features)
    if anchor=='middle': x0-=w/2
    elif anchor=='end': x0-=w
    gs=tt.getGlyphSet(); pen=SVGPathPen(gs); s=size/upm
    for g,x,y in gl:
        tp=TransformPen(pen,(s,0,0,-s,x0+x*s,y0-y*s))
        gs[g].draw(tp)
    return pen.getCommands(), w

def bounds(name, text, size, axes=None, tracking=0):
    tt,f,upm=font(name,axes); gl,w=shape(name,text,size,tracking,axes)
    gs=tt.getGlyphSet(); bp=BoundsPen(gs); s=size/upm
    for g,x,y in gl:
        gs[g].draw(TransformPen(bp,(s,0,0,-s,x*s,-y*s)))
    return bp.bounds, w
