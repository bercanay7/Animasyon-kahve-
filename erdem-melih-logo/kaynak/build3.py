import sys,os; sys.path.insert(0,'.')
from glyph import text_path, bounds
from eye import eye_svg
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
BOD='BodoniModa.ttf'; BAX={'wght':520,'opsz':28}; BAXs={'wght':560,'opsz':11}
C=dict(murekkep='#121212', kagit='#efebe4', gece='#0e0e0e', kemik='#ece8e1')
_id=[0]
def nid(): _id[0]+=1; return f'e{_id[0]}'
def svgdoc(w,h,body,bg=None):
    b=f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{b}{body}</svg>'
def eye(cx,cy,sc,ink,mode,simple=False,crease=True):
    return f'<g transform="translate({cx},{cy}) scale({sc})">{eye_svg(ink,nid(),with_crease=crease,mode=mode,simple=simple)}</g>'
def name(cx,y,size,ink,anchor='middle',tr=0.16):
    d,w=text_path(BOD,'ERDEM MELİH',size,cx,y,tracking=tr,axes=BAX,anchor=anchor); return f'<path fill="{ink}" d="{d}"/>',w
def sub(cx,y,size,ink,text='TATTOO STUDIO',anchor='middle',tr=0.62):
    d,w=text_path(BOD,text,size,cx,y,tracking=tr,axes=BAXs,anchor=anchor); return f'<path fill="{ink}" d="{d}"/>',w
files={}
def lock(tag,ink,mode,bg):
    # dikey
    W=900; cx=W/2
    s=eye(cx,225,0.82,ink,mode)
    n,w=name(cx,440,62,ink)
    t,tw=sub(cx,492,16,ink)
    ry=486.5; L=(w-tw)/2-22
    rules=f'<g stroke="{ink}" stroke-width="1.3"><line x1="{cx-w/2:.1f}" y1="{ry}" x2="{cx-w/2+L:.1f}" y2="{ry}"/><line x1="{cx+w/2-L:.1f}" y1="{ry}" x2="{cx+w/2:.1f}" y2="{ry}"/></g>'
    files[f'logo-dikey-{tag}.svg']=svgdoc(W,580,s+n+t+rules,bg)
    # yatay
    s=eye(175,150,0.5,ink,mode)
    n,w=name(370,152,60,ink,'start',0.14)
    t,tw=sub(372,200,15.5,ink,'TATTOO STUDIO  ·  İSTANBUL','start',0.55)
    files[f'logo-yatay-{tag}.svg']=svgdoc(int(370+max(w,tw)+60),280,s+n+t,bg)
    # yalnız göz
    files[f'goz-{tag}.svg']=svgdoc(600,420,eye(300,215,1.15,ink,mode),bg)
    # yalnız yazı
    n,w=name(450,95,66,ink); t,tw=sub(450,150,17,ink)
    ry=144; L=(w-tw)/2-22
    rules=f'<g stroke="{ink}" stroke-width="1.3"><line x1="{450-w/2:.1f}" y1="{ry}" x2="{450-w/2+L:.1f}" y2="{ry}"/><line x1="{450+w/2-L:.1f}" y1="{ry}" x2="{450+w/2:.1f}" y2="{ry}"/></g>'
    files[f'yazi-{tag}.svg']=svgdoc(900,190,n+t+rules,bg)
lock('acik',C['murekkep'],'light',C['kagit'])
lock('koyu',C['kemik'],'dark',C['gece'])
lock('siyah-seffaf','#000000','light',None)
lock('beyaz-seffaf','#ffffff','dark',None)
files['instagram-profil.svg']=svgdoc(1080,1080,eye(540,555,2.02,C['kemik'],'dark'),C['gece'])
def fav(n):
    k=n/512
    return svgdoc(n,n,f'<circle cx="{n/2}" cy="{n/2}" r="{n/2}" fill="{C["gece"]}"/>'+eye(n/2,n/2+8*k,0.95*k,C['kemik'],'dark',simple=True,crease=False))
files['favicon.svg']=fav(512)
for k,v in files.items(): open(os.path.join(OUT,k),'w').write(v)
print(len(files))
