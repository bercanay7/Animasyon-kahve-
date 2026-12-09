import sys,os; sys.path.insert(0,'.')
from blok import line_fit, glyph_boxes, fit_size
from glyph import text_path
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
F='Archivo.ttf'; AX={'wght':900,'wdth':100}; AXs={'wght':560,'wdth':125}
C=dict(ink='#111111', bone='#eeeae3', red='#e2361f')
def svgdoc(w,h,body,bg=None):
    b=f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{h:.0f}" viewBox="0 0 {w:.0f} {h:.0f}">{b}{body}</svg>'
def stack(top,bot,W,x0,y0,ink,dot,dot_idx=None,dot_x=None,margin=0.3):
    size=fit_size(F,AX,W,-0.025) if top=='ERDEM' else None
    if size is None:
        ws=[]
        for t in (top,bot):
            bx=glyph_boxes(F,t,100,0.015,AX); ws.append(bx[-1][2]-bx[0][0])
        size=100*W/max(ws)
    t1,b1=line_fit(F,top,size,AX,W); t2,b2=line_fit(F,bot,size,AX,W)
    cap=-b1[0][1]
    stem=None
    ib=b2[dot_idx] if dot_idx is not None else b2[0]
    stem=ib[2]-ib[0] if dot_idx is not None else (b2[0][2]-b2[0][0])
    r=stem*0.6; gap=2*r+2*r*margin
    y1=y0+cap; y2=y1+gap+cap
    d1,_=text_path(F,top,size,x0-b1[0][0],y1,t1,AX); d2,_=text_path(F,bot,size,x0-b2[0][0],y2,t2,AX)
    cx = x0-b2[0][0]+(ib[0]+ib[2])/2 if dot_idx is not None else dot_x
    s=f'<path fill="{ink}" d="{d1} {d2}"/><circle cx="{cx:.2f}" cy="{y1+gap/2:.2f}" r="{r:.2f}" fill="{dot}"/>'
    return s, y2, size, r
def desc(text,x0,W,y,size,ink,justify=True):
    t,b=line_fit('Archivo.ttf',text,size,AXs,W) if justify else (0.4,None)
    bx=glyph_boxes('Archivo.ttf',text,size,t,AXs)
    d,_=text_path('Archivo.ttf',text,size,x0-bx[0][0],y,t,AXs)
    return f'<path fill="{ink}" d="{d}"/>'
def desc2(text,x0,y,size,ink,tr):
    bx=glyph_boxes('Archivo.ttf',text,size,tr,AXs)
    d,_=text_path('Archivo.ttf',text,size,x0-bx[0][0],y,tr,AXs)
    return f'<path fill="{ink}" d="{d}"/>'
files={}
def lock(tag,ink,dot,bg):
    # ana logo: blok + tanım
    W=600; P=90
    s,y2,size,r=stack('ERDEM','MELIH',W,P,P,ink,dot,dot_idx=3)
    s+=desc('TATTOO STUDIO  ·  İSTANBUL',P,W,y2+size*0.36,size*0.13,ink)
    files[f'logo-{tag}.svg']=svgdoc(W+2*P,y2+size*0.36+P,s,bg)
    # tek satır
    size=140
    bx=glyph_boxes(F,'ERDEM MELIH',size,0.015,AX); w=bx[-1][2]-bx[0][0]
    d,_=text_path(F,'ERDEM MELIH',size,P-bx[0][0],P+(-bx[0][1]),0.015,AX)
    cap=-bx[0][1]; ib=bx[9]; icx=P-bx[0][0]+(ib[0]+ib[2])/2; st=ib[2]-ib[0]
    # tek satırda nokta İ'nin üstünde
    rr=st*0.6
    s=f'<path fill="{ink}" d="{d}"/><circle cx="{icx:.2f}" cy="{P-rr*1.5:.2f}" r="{rr:.2f}" fill="{dot}"/>'
    s+=desc2('TATTOO STUDIO  ·  İSTANBUL',P,P+cap+size*0.38,size*0.15,ink,0.42)
    files[f'logo-tek-satir-{tag}.svg']=svgdoc(w+2*P,P+cap+size*0.3+P,s.replace(f'cy="{P-rr*1.5:.2f}"',f'cy="{P-rr*1.5+rr*3:.2f}"'),bg) if False else svgdoc(w+2*P,P+cap+size*0.34+P+rr*3,f'<g transform="translate(0,{rr*3:.2f})">{s}</g>',bg)
    # simge: EM.
    S=600; size=S*0.42; tr=-0.02
    bx=glyph_boxes(F,'EM',size,tr,AX); w=bx[-1][2]-bx[0][0]; cap=-bx[0][1]; r=size*0.085
    tw=w+r*2.6; x0=(S-tw)/2; y=(S+cap)/2
    d,_=text_path(F,'EM',size,x0-bx[0][0],y,tr,AX)
    em=f'<path fill="{ink}" d="{d}"/><circle cx="{x0+w+r*1.6:.1f}" cy="{y-r:.1f}" r="{r:.1f}" fill="{dot}"/>'
    files[f'simge-{tag}.svg']=svgdoc(S,S*0.6,f'<g transform="translate(0,{-S*0.2})">{em}</g>',bg)
    return

lock('acik',C['ink'],C['red'],C['bone'])
lock('koyu',C['bone'],C['red'],C['ink'])
lock('siyah-seffaf','#000000',C['red'],None)
lock('beyaz-seffaf','#ffffff',C['red'],None)
lock('tek-renk-siyah','#000000','#000000',None)
lock('tek-renk-beyaz','#ffffff','#ffffff',None)
# Instagram: blok, koyu zemin, daireye göre
inner,y2,size,r=stack('ERDEM','MELIH',640,220,0,C['bone'],C['red'],dot_idx=3)
h=y2
files['instagram-profil.svg']=svgdoc(1080,1080,f'<g transform="translate(0,{(1080-h)/2:.1f})">{inner}</g>',C['ink'])
# favicon / uygulama simgesi: EM.
def em_tile(n,rad):
    size=n*0.42; tr=-0.02
    bx=glyph_boxes(F,'EM',size,tr,AX); w=bx[-1][2]-bx[0][0]; cap=-bx[0][1]; r=size*0.085
    tw=w+r*2.6; x0=(n-tw)/2; y=(n+cap)/2
    d,_=text_path(F,'EM',size,x0-bx[0][0],y,tr,AX)
    return svgdoc(n,n,f'<rect width="{n}" height="{n}" rx="{rad}" fill="{C['ink']}"/><path fill="{C['bone']}" d="{d}"/><circle cx="{x0+w+r*1.6:.1f}" cy="{y-r:.1f}" r="{r:.1f}" fill="{C['red']}"/>')
files['favicon.svg']=em_tile(512,96)
files['instagram-profil-em.svg']=em_tile(1080,0)
for k,v in files.items():
    if v: open(os.path.join(OUT,k),'w').write(v)
print(len(files))
