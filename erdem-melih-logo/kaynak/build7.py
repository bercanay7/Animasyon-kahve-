# Erdem Melih, yedinci yön: Outfit (SIL OFL) harfleri, M'si iğne ucu. Kullanım: python3 build7.py ÇIKTI
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from igne import text_path
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
F=lambda w: os.path.join(HERE,'fonts',f'Outfit-{w}.ttf')
INK='#0e0e0e'; WH='#f4f3f0'
NAME='ERDEM MELİH'
files={}
def svgdoc(w,h,body,bg=None):
    b=f'<rect width="{w:.0f}" height="{h:.0f}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{h:.0f}" viewBox="0 0 {w:.0f} {h:.0f}">{b}{body}</svg>'
def txt(text,wt,size,cx,base,ink,tr,needle=True,depth=0.30):
    d,w,ch,_=text_path(F(wt),text,size,0,0,tr,depth=depth,needle=needle)
    return f'<path fill="{ink}" transform="translate({cx-w/2:.2f},{base:.2f})" d="{d}"/>',w,ch
def lock(tag,ink,bg):
    # yatay: isim (300) + TATTOO STUDIO (400, geniş aralık)
    S=120; _,w,ch=txt(NAME,300,S,0,0,ink,0.20); pad=130; Wd=w+2*pad; cx=Wd/2
    base=pad+ch
    a,_,_=txt(NAME,300,S,cx,base,ink,0.20)
    b,_,_=txt('TATTOO STUDIO',400,19,cx,base+ch*0.30+64,ink,0.62,needle=False)
    files[f'logo-{tag}.svg']=svgdoc(Wd,base+ch*0.30+64+pad*0.9,a+b,bg)
    # dikey: EM büyük + isim + alt satır
    Wd=900; cx=Wd/2; Se=300
    e,_,che=txt('EM',300,Se,cx,110+0.73*Se,ink,0.06)
    yb=110+0.73*Se+che*0.30+120
    n,_,chn=txt(NAME,300,58,cx,yb,ink,0.20)
    s,_,_=txt('TATTOO STUDIO',400,14,cx,yb+chn*0.30+44,ink,0.62,needle=False)
    files[f'logo-dikey-{tag}.svg']=svgdoc(Wd,yb+chn*0.30+44+110,e+n+s,bg)
    # monogram
    m,_,chm=txt('EM',300,330,250,250+0.73*330*0.42,ink,0.06)
    files[f'monogram-{tag}.svg']=svgdoc(500,500,m,bg)
    # küçük kesim: daha kalın ağırlık, daha geniş aralık
    _,w,ch=txt(NAME,500,120,0,0,ink,0.22); pad=80; Wd=w+2*pad; cx=Wd/2; base=pad+ch
    a,_,_=txt(NAME,500,120,cx,base,ink,0.22,depth=0.26)
    b,_,_=txt('TATTOO STUDIO',500,26,cx,base+ch*0.26+62,ink,0.5,needle=False)
    files[f'logo-kucuk-{tag}.svg']=svgdoc(Wd,base+ch*0.26+62+pad*0.9,a+b,bg)
for t,i,b in [('acik',INK,WH),('koyu',WH,INK),('siyah-seffaf','#000',None),('beyaz-seffaf','#fff',None)]: lock(t,i,b)
def tile(n,wt,size,rx,depth):
    m,_,ch=txt('EM',wt,size,n/2,0,WH,0.04,depth=depth)
    tot=ch*(1+depth); top=(n-tot)/2
    m,_,_=txt('EM',wt,size,n/2,top+ch,WH,0.04,depth=depth)
    return svgdoc(n,n,f'<rect width="{n}" height="{n}" rx="{rx}" fill="{INK}"/>'+m)
files['instagram-profil.svg']=tile(1080,300,440,0,0.30)
files['favicon.svg']=tile(512,600,270,110,0.22)
for k,v in files.items(): open(os.path.join(OUT,k),'w').write(v)
print(len(files))
