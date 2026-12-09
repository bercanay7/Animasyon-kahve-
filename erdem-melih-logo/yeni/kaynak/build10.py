# Erdem Melih: sıfırdan çizilen yeni EM işareti (isaret10.svg) + isim yazısı + kullanım düzenleri.
# Kullanım: python3 build10.py ÇIKTI   (işaret: isaret10.py + sus.py → isaret_svg.py)
import sys,os,re; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from glyph import text_path
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
F=lambda n: os.path.join(HERE,'fonts',n+'.ttf')
import json
ISR=os.environ.get('ISARET','isaret10')   # isaret10 (yeni) ya da isaret_dovme (dövme sürümü)
src=open(os.path.join(HERE,ISR+'.svg')).read(); INFO=json.load(open(os.path.join(HERE,ISR+'.json')))
D=re.search(r' d="([^"]+)"',src).group(1)
BX0,BY0,BX1,BY1=INFO['box']                 # işaretin sınırları (süs dahil)
LY0=INFO['letters_top']                      # harflerin üst sınırı (süs hariç)
NAME='ERDEM MELİH'; SUB='TATTOO STUDIO'
def mark(x,y,h,ink,orn=True):
    y0=BY0 if orn else LY0; s=h/(BY1-y0); w=(BX1-BX0)*s
    clip=''
    if not orn:
        cid=f'c{abs(hash((x,y,h,ink)))%99999}'
        clip=f'<clipPath id="{cid}"><rect x="0" y="{LY0-5}" width="3000" height="3000"/></clipPath>'
        return f'<g transform="translate({x-BX0*s:.2f},{y-y0*s:.2f}) scale({s:.5f})">{clip}<path fill="{ink}" fill-rule="evenodd" clip-path="url(#{cid})" d="{D}"/></g>',w
    return f'<g transform="translate({x-BX0*s:.2f},{y-y0*s:.2f}) scale({s:.5f})"><path fill="{ink}" fill-rule="evenodd" d="{D}"/></g>',w
def txt(t,font,size,x,base,ink,tr,anchor='middle'):
    d,w=text_path(F(font),t,size,x,base,tracking=tr,anchor=anchor); return f'<path fill="{ink}" d="{d}"/>',w
def doc(w,h,body,bg):
    b=f'<rect width="{w:.0f}" height="{h:.0f}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{h:.0f}" viewBox="0 0 {w:.0f} {h:.0f}">{b}{body}</svg>'
ZEMIN='#0b0b0c'; METIN='#e6e3dd'; PIRINC='#b8956a'
V=[('acik',ZEMIN,METIN),('koyu',METIN,ZEMIN),('pirinc',PIRINC,ZEMIN),('siyah-seffaf','#000',None),('beyaz-seffaf','#fff',None)]
files={}
for tag,ink,bg in V:
    # dikey ana düzen: işaret, altında isim ve alt satır
    W=1200; mh=640; m,mw=mark(W/2-0,0,mh,ink)
    m,mw=mark((W-mw/2*2)/2,110,mh,ink)
    nb=110+mh+150; n,_=txt(NAME,'Cinzel-500',66,W/2,nb,ink,0.24)
    s,_=txt(SUB,'CormorantSC-500',25,W/2,nb+64,ink,0.62)
    files[f'logo-dikey-{tag}.svg']=doc(W,nb+64+120,m+n+s,bg)
    # yatay: işaret solda, ince çizgi, isim sağda
    mh=420; pad=110; m,mw=mark(pad,pad,mh,ink)
    tx=pad+mw+120; nm,nw=txt(NAME,'Cinzel-500',72,tx,pad+mh*0.56,ink,0.22,'start')
    sb,sw=txt(SUB,'CormorantSC-500',26,tx+2,pad+mh*0.56+66,ink,0.62,'start')
    rule=f'<rect x="{pad+mw+60:.1f}" y="{pad+mh*0.18:.1f}" width="1.6" height="{mh*0.70:.1f}" fill="{ink}" opacity=".5"/>'
    files[f'logo-yatay-{tag}.svg']=doc(tx+max(nw,sw)+pad,mh+2*pad,m+rule+nm+sb,bg)
    # yalnız isim
    W=1500; n,nw=txt(NAME,'Cinzel-500',96,W/2,200,ink,0.24); s,_=txt(SUB,'CormorantSC-500',32,W/2,290,ink,0.62)
    files[f'isim-{tag}.svg']=doc(W,400,n+s,bg)
    # işaret (süslü) ve yalın EM
    m,mw=mark(0,0,820,ink); m,mw=mark(500-mw/2,90,820,ink); files[f'monogram-{tag}.svg']=doc(1000,1000,m,bg)
    m,mw=mark(0,0,700,ink,False); m,mw=mark(500-mw/2,150,700,ink,False); files[f'monogram-yalin-{tag}.svg']=doc(1000,1000,m,bg)
def tile(n,h,rx,orn,ink=METIN):
    m,mw=mark(0,0,h,ink,orn); m,mw=mark(n/2-mw/2,(n-h)/2,h,ink,orn)
    return doc(n,n,f'<rect width="{n}" height="{n}" rx="{rx}" fill="{ZEMIN}"/>'+m,None)
files['instagram-profil.svg']=tile(1080,700,0,True)
files['instagram-profil-pirinc.svg']=tile(1080,700,0,True,PIRINC)
files['favicon.svg']=tile(512,380,100,False)
for k,v in files.items(): open(os.path.join(OUT,k),'w').write(v)
print(len(files))
