import sys,os,json; sys.path.insert(0,'.')
from stipple import stipple
from glyph import text_path, bounds, font, SP
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
OUT=sys.argv[1] if len(sys.argv)>1 else 'out'; os.makedirs(OUT,exist_ok=True)
C=dict(zemin='#0b0b0c', fildisi='#e6e3dd', piring='#b8956a', murekkep='#121212', kagit='#f3f0ea')
CG='CormorantGaramond_700Bold.ttf'; CGS='CormorantGaramond_600SemiBold.ttf'
ARC=[SP+'archivo.ttf', SP+'archivo-ext.ttf']; AX={'wght':520,'wdth':118}

def sans_path(text,size,x0,y0,tracking=0.3,anchor='middle'):
    fs=[font(p,AX) for p in ARC]
    items=[];x=0
    for i,ch in enumerate(text):
        for tt,f,upm in fs:
            cm=tt.getBestCmap()
            if ord(ch) in cm:
                g=cm[ord(ch)]; adv=tt['hmtx'][g][0]
                items.append((tt,g,x,upm)); x+=adv*size/upm+(tracking*size if i<len(text)-1 else 0); break
    w=x
    if anchor=='middle': x0-=w/2
    elif anchor=='end': x0-=w
    cmds=[]
    for tt,g,x,upm in items:
        gs=tt.getGlyphSet(); pen=SVGPathPen(gs); s=size/upm
        gs[g].draw(TransformPen(pen,(s,0,0,-s,x0+x,y0))); cmds.append(pen.getCommands())
    return ' '.join(cmds), w

def dots(pts,cx,cy,fill,scale=1):
    return f'<g fill="{fill}">'+''.join(f'<circle cx="{cx+x*scale:.1f}" cy="{cy+y*scale:.1f}" r="{r*scale:.2f}"/>' for x,y,r in pts)+'</g>'

MONO_F='CormorantGaramond_600SemiBold.ttf'
_mid=[0]
def mono_paths(cx,cy,size,gap=-0.03):
    dE,_=text_path(MONO_F,'E',size); dM,_=text_path(MONO_F,'M',size)
    (a0,b0,a1,b1),_=bounds(MONO_F,'E',size); (m0,n0,m1,n1),_=bounds(MONO_F,'M',size)
    tot=(a1-a0)+(m1-m0)+gap*size
    ex=cx-tot/2-a0; mx=ex+a1+gap*size-m0; y=cy-(b0+b1)/2
    return f'<path transform="translate({ex:.2f},{y:.2f})" d="{dE}"/><path transform="translate({mx:.2f},{y:.2f})" d="{dM}"/>'

R=200
PTS={'light_ink':stipple(R,'light_ink',rmin=2.6,dot=1.25),'dark_ink':stipple(R,'dark_ink',rmin=2.6,dot=1.25)}

def _filtered(mode):
    import subprocess, numpy as np
    from PIL import Image
    K=4; HW=11
    g=mono_paths(230,232,185)
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="460" height="460" viewBox="0 0 460 460"><rect width="460" height="460" fill="#fff"/><g fill="#000" stroke="#000" stroke-width="{HW}" stroke-linejoin="round">{g}</g></svg>'
    open('_mask.svg','w').write(svg)
    subprocess.run(['node',os.path.join(os.path.dirname(os.path.abspath(__file__)),'snap.js'),'_mask.svg','_mask.png',str(K)],check=True)
    m=np.array(Image.open('_mask.png').convert('L'))<128
    keep=[]
    for x,y,r in PTS[mode]:
        X=(x+230)*K; Y=(y+230)*K; rr=r*K+1
        x0,x1=int(X-rr),int(X+rr)+1; y0,y1=int(Y-rr),int(Y+rr)+1
        sub=m[y0:y1,x0:x1]
        yy,xx=np.mgrid[y0:y1,x0:x1]
        if (sub & (((xx-X)**2+(yy-Y)**2)<=rr*rr)).any(): continue
        keep.append((x,y,r))
    return keep
FPTS={}
def emblem(cx,cy,scale,theme,ring=True,letters=True,ink=None,acc=None):
    dark = theme=='koyu'
    ink = ink or (C['fildisi'] if dark else C['murekkep'])
    acc = acc or (C['piring'] if dark else C['murekkep'])
    mode='light_ink' if dark else 'dark_ink'
    if letters:
        if mode not in FPTS: FPTS[mode]=_filtered(mode)
        s=dots(FPTS[mode],cx,cy,ink,scale)
        # mono_paths at size 185*scale centred on (cx, cy+2*scale)
        s+=f'<g fill="{ink}">{mono_paths(cx,cy+2*scale,185*scale)}</g>'
    else:
        s=dots(PTS[mode],cx,cy,ink,scale)
    if ring: s+=f'<circle cx="{cx}" cy="{cy}" r="{222*scale:.1f}" fill="none" stroke="{acc}" stroke-width="{2*scale:.2f}"/>'
    return s

def svgdoc(w,h,body,bg=None):
    b=f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{b}{body}</svg>'

def wordmark(cx,y,size,ink,acc,sub='TATTOO STUDIO',subsize=None,rules=True):
    d,w=text_path(CGS,'ERDEM MELİH',size,cx,y,tracking=0.2,anchor='middle')
    # tracking adds trailing space? (no: only between glyphs) -> optical center ok
    s=f'<path fill="{ink}" d="{d}"/>'
    ss=subsize or size*0.26
    sd,sw=sans_path(sub,ss,cx,y+size*0.62,tracking=0.42)
    s+=f'<path fill="{ink}" d="{sd}"/>'
    if rules:
        ry=y+size*0.62-ss*0.36; gap=ss*1.1; L=(w-sw)/2-gap
        if L>10:
            s+=f'<g stroke="{acc}" stroke-width="{max(1,size*0.018):.2f}"><line x1="{cx-w/2:.1f}" y1="{ry:.1f}" x2="{cx-w/2+L:.1f}" y2="{ry:.1f}"/><line x1="{cx+w/2-L:.1f}" y1="{ry:.1f}" x2="{cx+w/2:.1f}" y2="{ry:.1f}"/></g>'
    return s,w

files={}
def lockups(th, ink, acc, bg, tag):
    wm,w=wordmark(500,672,96,ink,acc)
    files[f'logo-dikey-{tag}.svg']=svgdoc(1000,800,emblem(500,290,1,th,ink=ink,acc=acc)+wm,bg)
    body=emblem(150,150,0.5,th,ink=ink,acc=acc)
    d,ww=text_path(CGS,'ERDEM MELİH',84,290,160,tracking=0.2)
    sd,sw=sans_path('TATTOO STUDIO  ·  İSTANBUL',21,290,205,tracking=0.42,anchor='start')
    body+=f'<path fill="{ink}" d="{d}"/><path fill="{ink}" d="{sd}"/>'
    files[f'logo-yatay-{tag}.svg']=svgdoc(int(290+max(ww,sw)+50),300,body,bg)
    files[f'amblem-{tag}.svg']=svgdoc(520,520,emblem(260,260,1,th,ink=ink,acc=acc),bg)
    wm3,_=wordmark(500,110,96,ink,acc)
    files[f'yazi-{tag}.svg']=svgdoc(1000,190,wm3,bg)

lockups('koyu',C['fildisi'],C['piring'],C['zemin'],'koyu')
lockups('acik',C['murekkep'],C['murekkep'],C['kagit'],'acik')
lockups('acik','#000000','#000000',None,'siyah-seffaf')
lockups('koyu','#ffffff','#ffffff',None,'beyaz-seffaf')
# Instagram profil (daire kırpma)
files['instagram-profil.svg']=svgdoc(1080,1080,emblem(540,540,2.02,'koyu'),C['zemin'])
# favicon: noktalar küçükte griye döner; yalnız halka + monogram
def fav(n):
    return svgdoc(n,n,f'<circle cx="{n/2}" cy="{n/2}" r="{n/2}" fill="{C['zemin']}"/><circle cx="{n/2}" cy="{n/2}" r="{n*0.44:.2f}" fill="none" stroke="{C['piring']}" stroke-width="{max(1,n*0.03):.2f}"/><g fill="{C['fildisi']}">{mono_paths(n/2,n/2+n*0.01,n*0.47,gap=-0.03)}</g>')
files['favicon.svg']=fav(512)
for n,s in files.items(): open(os.path.join(OUT,n),'w').write(s)
print(len(files))
