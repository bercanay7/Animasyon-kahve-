import sys,os; sys.path.insert(0,'.')
import harf
from glyph import text_path
from blok import glyph_boxes
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
C=dict(ink='#111111', bone='#efece6')
SUBF='TenorSans-Regular.ttf'
def svgdoc(w,h,body,bg=None):
    b=f'<rect width="{w:.0f}" height="{h:.0f}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{h:.0f}" viewBox="0 0 {w:.0f} {h:.0f}">{b}{body}</svg>'
def word(text,x,y,sc,ink,track=None,**kw):
    p,w=harf.word(text,0,track,**kw)
    return harf.svgpaths(p,ink,f'transform="translate({x:.2f},{y:.2f}) scale({sc:.4f})"'), w*sc
def sub(text,cx,y,size,ink,tr=0.5,anchor='middle'):
    d,w=text_path(SUBF,text,size,cx,y,tracking=tr,anchor=anchor); return f'<path fill="{ink}" d="{d}"/>',w
WORD='ERDEM MELIH'
def wwidth(track=None):
    _,w=harf.word(WORD,0,track); return w
files={}
def lock(tag,ink,bg):
    # ana logo: tek satır özel harf + alt satır
    sc=1.0; pad=110; w=wwidth()*sc
    s,_=word(WORD,pad,pad+40,sc,ink)
    t,tw=sub('TATTOO STUDIO  ·  İSTANBUL',pad+w/2,pad+40+100*sc+92,19,ink,0.55)
    files[f'logo-{tag}.svg']=svgdoc(w+2*pad,pad+40+100+92+pad*0.8,s+t,bg)
    # dikey: EM büyük, altında isim
    W=900; cx=W/2
    pe,we=harf.word('EM',0,20)
    sce=2.1; m=harf.svgpaths(pe,ink,f'transform="translate({cx-we*sce/2:.2f},90) scale({sce})"')
    scw=0.62; ww=wwidth()*scw
    s,_=word(WORD,cx-ww/2,90+100*sce+150,scw,ink)
    t,_=sub('TATTOO STUDIO',cx,90+100*sce+150+100*scw+58,15,ink,0.7)
    files[f'logo-dikey-{tag}.svg']=svgdoc(W,90+100*sce+150+100*scw+58+90,m+s+t,bg)
    # monogram
    files[f'monogram-{tag}.svg']=svgdoc(500,500,harf.svgpaths(pe,ink,f'transform="translate({250-we*1.9/2:.2f},{250-100*1.9*0.62:.2f}) scale(1.9)"'),bg)
lock('acik',C['ink'],C['bone']); lock('koyu',C['bone'],C['ink'])
lock('siyah-seffaf','#000',None); lock('beyaz-seffaf','#fff',None)
# instagram ve favicon: küçük boy için kalın kesim
def em_tile(n,bold,rx=0):
    old=dict(harf.P)
    if bold: harf.P.update(T=20,t=9.0,needle=1.30)
    pe,we=harf.word('EM',0,16 if bold else 20)
    harf.P.clear(); harf.P.update(old)
    sc=n*(0.0042 if bold else 0.0040); tot=100*sc*1.3
    return svgdoc(n,n,f'<rect width="{n}" height="{n}" rx="{rx}" fill="{C["ink"]}"/>'+harf.svgpaths(pe,C['bone'],f'transform="translate({n/2-we*sc/2:.2f},{n/2-tot/2+n*0.01:.2f}) scale({sc:.4f})"'))
files['instagram-profil.svg']=em_tile(1080,False)
files['favicon.svg']=em_tile(512,True,96)
for k,v in files.items(): open(os.path.join(OUT,k),'w').write(v)
print(len(files))
# küçük boy kesimi (skill kontrol listesi: küçükte kaybolan ayrıntı olmasın)
def small_lock(tag,ink,bg):
    old=dict(harf.P); harf.P.update(t=8.0,T=17.0,needle=1.32)
    pad=70; s,w=word(WORD,pad,pad,1.0,ink)
    t,_=sub('TATTOO STUDIO',pad+w/2,pad+100+70,24,ink,0.5)
    files[f'logo-kucuk-{tag}.svg']=svgdoc(w+2*pad,pad+100+70+pad*0.9,s+t,bg)
    harf.P.clear(); harf.P.update(old)
for tg,ik,bg in [('acik',C['ink'],C['bone']),('koyu',C['bone'],C['ink']),('siyah-seffaf','#000',None),('beyaz-seffaf','#fff',None)]:
    small_lock(tg,ik,bg)
for k,v in files.items(): open(os.path.join(OUT,k),'w').write(v)
print('kucuk',len(files))
