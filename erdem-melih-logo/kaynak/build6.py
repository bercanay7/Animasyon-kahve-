# Erdem Melih, beşinci kesim: bütün dosyalar. Kullanım: python3 build6.py ÇIKTI_KLASÖRÜ
import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import harf5 as hf
from glyph import text_path, shape
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
C=dict(ink='#111111', bone='#efece6')
SUBF='TenorSans-Regular.ttf'
WORD='ERDEM MELIH'
files={}
def svgdoc(w,h,body,bg=None):
    b=f'<rect width="{w:.0f}" height="{h:.0f}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{h:.0f}" viewBox="0 0 {w:.0f} {h:.0f}">{b}{body}</svg>'
def word(text,x,y,sc,ink,**kw):
    g,w=hf.word(text,0,**kw)
    return hf.svgpaths(g,ink,f'transform="translate({x:.2f},{y:.2f}) scale({sc:.4f})"'), w*sc
def wwidth(text=WORD,**kw): return hf.word(text,0,**kw)[1]
def sub(text,cx,y,size,ink,tr=0.5,anchor='middle'):
    d,w=text_path(SUBF,text,size,cx,y,tracking=tr,anchor=anchor); return f'<path fill="{ink}" d="{d}"/>',w
def diamond(cx,cy,r,ink): return f'<path fill="{ink}" d="M{cx:.2f},{cy-r*1.25:.2f}L{cx+r:.2f},{cy:.2f}L{cx:.2f},{cy+r*1.25:.2f}L{cx-r:.2f},{cy:.2f}Z"/>'
def ring(cx,cy,r,w,ink):
    return (f'<path fill="{ink}" fill-rule="evenodd" d="M{cx-r-w/2:.2f},{cy:.2f}a{r+w/2:.2f},{r+w/2:.2f} 0 1,0 {2*r+w:.2f},0a{r+w/2:.2f},{r+w/2:.2f} 0 1,0 {-2*r-w:.2f},0Z'
            f'M{cx-r+w/2:.2f},{cy:.2f}a{r-w/2:.2f},{r-w/2:.2f} 0 1,0 {2*r-w:.2f},0a{r-w/2:.2f},{r-w/2:.2f} 0 1,0 {-2*r+w:.2f},0Z"/>')

def lock(tag,ink,bg):
    # yatay ana logo: isim + alt satır; alt satırın genişliği ismin %62'si
    pad=120; w=wwidth()
    s,_=word(WORD,pad,pad+40,1.0,ink)
    t,_=sub('TATTOO STUDIO  ·  İSTANBUL',pad+w/2,pad+40+100+30+64,18,ink,0.62)
    files[f'logo-{tag}.svg']=svgdoc(w+2*pad,pad+40+100+30+64+pad*0.85,s+t,bg)
    # dikey: EM büyük, altında isim
    W=900; cx=W/2; ge,we=hf.word('EM',0,sp=10.5); sce=2.1
    m=hf.svgpaths(ge,ink,f'transform="translate({cx-we*sce/2:.2f},100) scale({sce})"')
    scw=0.6; ww=wwidth()*scw; y2=100+100*sce*1.36+70
    s,_=word(WORD,cx-ww/2,y2,scw,ink)
    t,_=sub('TATTOO STUDIO',cx,y2+100*scw+48,14,ink,0.75)
    files[f'logo-dikey-{tag}.svg']=svgdoc(W,y2+100*scw+48+100,m+s+t,bg)
    # monogram
    sc=1.9; files[f'monogram-{tag}.svg']=svgdoc(500,500,hf.svgpaths(ge,ink,f'transform="translate({250-we*sc/2:.2f},{250-100*sc*0.66:.2f}) scale({sc})"'),bg)
    # mühür
    files[f'muhur-{tag}.svg']=seal(ink,bg)
    # küçük kesim: kıl çizgiler kalın
    old=dict(hf.P); hf.P.update(t=7.5,T=16.5,needle=1.33,sw=4.5,sh=10)
    pad=70; s,w=word(WORD,pad,pad,1.0,ink)
    t,_=sub('TATTOO STUDIO',pad+w/2,pad+100+66,24,ink,0.5)
    files[f'logo-kucuk-{tag}.svg']=svgdoc(w+2*pad,pad+100+66+pad*0.9,s+t,bg)
    hf.P.clear(); hf.P.update(old)

def arc_text(text,cx,cy,R,size,ink,top=True,tr=0.32):
    gl,w=shape(SUBF,text,size,tr); out=[]
    # karakter karakter: her harfin merkezini yay üstüne koy
    chars=list(text); xs=[]; x=0
    for ch in chars:
        _,cw=shape(SUBF,ch,size,0); xs.append((x,cw)); x+=cw+tr*size
    tot=x-tr*size
    for ch,(x0,cw) in zip(chars,xs):
        if ch==' ': continue
        mid=x0+cw/2-tot/2
        if top:
            a=math.degrees(mid/R); d,_=text_path(SUBF,ch,size,cx,cy-R,anchor='middle')
        else:
            a=-math.degrees(mid/R); d,_=text_path(SUBF,ch,size,cx,cy+R,anchor='middle')
        out.append(f'<path transform="rotate({a:.3f} {cx} {cy})" d="{d}"/>')
    return f'<g fill="{ink}">'+''.join(out)+'</g>', math.degrees(tot/R)
def seal(ink,bg,N=1000):
    cx=cy=N/2; body=''
    body+=ring(cx,cy,468,3.2,ink)+ring(cx,cy,452,1.2,ink)
    size=30; cap=size*0.70; Rt=394
    t1,a1=arc_text('ERDEM MELİH',cx,cy,Rt,size*1.12,ink,True,0.78)
    t2,a2=arc_text('TATTOO STUDIO  ·  İSTANBUL',cx,cy,Rt+cap,size,ink,False,0.30)
    body+=t1+t2
    # yan baklavalar (İ'nin noktası)
    for s in (-1,1):
        body+=diamond(cx+s*(Rt+cap/2),cy,6,ink)
    body+=ring(cx,cy,352,1.2,ink)
    ge,we=hf.word('EM',0,sp=10.5); sc=3.05; top=cy-100*sc*0.62
    body+=hf.svgpaths(ge,ink,f'transform="translate({cx-we*sc/2:.2f},{top:.2f}) scale({sc})"')
    return svgdoc(N,N,body,bg)

lock('acik',C['ink'],C['bone']); lock('koyu',C['bone'],C['ink'])
lock('siyah-seffaf','#000',None); lock('beyaz-seffaf','#fff',None)
def em_tile(n,bold,rx=0):
    old=dict(hf.P)
    if bold: hf.P.update(T=20,t=8.5,needle=1.30,sw=5,sh=11,waist=0.95,bracket=1.5)
    pe,we=hf.word('EM',0,sp=8 if bold else 10.5)
    hf.P.clear(); hf.P.update(old)
    sc=n*(0.0042 if bold else 0.0040); tot=100*sc*1.33
    return svgdoc(n,n,f'<rect width="{n}" height="{n}" rx="{rx}" fill="{C["ink"]}"/>'+hf.svgpaths(pe,C['bone'],f'transform="translate({n/2-we*sc/2:.2f},{n/2-tot/2+n*0.01:.2f}) scale({sc:.4f})"'))
files['instagram-profil.svg']=em_tile(1080,False)
files['favicon.svg']=em_tile(512,True,96)
for k,v in files.items(): open(os.path.join(OUT,k),'w').write(v)
print(len(files))
