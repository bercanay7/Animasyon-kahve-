import sys; sys.path.insert(0,'.')
import mono, harf5
from glyph import text_path
SUBF='InstrumentSans.ttf'
INK='#0d0d0d'; WH='#f4f4f2'
def sub(t,cx,y,size,ink,tr): d,_=text_path(SUBF,t,size,cx,y,tracking=tr,anchor='middle',axes={'wght':500,'wdth':100}); return f'<path fill="{ink}" d="{d}"/>'
def lab(t,x,y): d,_=text_path(SUBF,t,22,x,y,tracking=0.08,axes={'wght':500,'wdth':100}); return f'<path fill="#888" d="{d}"/>'
rows=[]
def A():
    mono.P.update(s=3.0,k=1.12,sp=15,needle=1.30); return mono
def B():
    harf5.P.update(spur=0,waist=1.0,bracket=0.0,T=15,t=3.6,sp=13,dot='square'); return harf5
def C():
    mono.P.update(s=19,k=1.32,sp=9,needle=1.36); return mono
opts=[('A  İNCE ÇİZGİ',A,1.0,0.0),('B  KESKİN KONTRAST',B,1.0,0),('C  KALIN GENİŞ',C,0.95,0)]
body=''; y0=0; RH=430
for i,(name,fn,sc,_) in enumerate(opts):
    m=fn(); y=y0+i*(RH+20)
    g,w=m.word('ERDEM MELIH',0); 
    sc=min(sc, 820/w)
    body+=f'<rect x="0" y="{y}" width="1060" height="{RH}" fill="{INK}"/>'
    body+=m.svgpaths(g,WH,f'transform="translate({530-w*sc/2:.1f},{y+120}) scale({sc:.3f})"')
    body+=sub('TATTOO STUDIO',530,y+120+100*sc+95,17,WH,0.42)
    ge,we=m.word('EM',0); s2=2.0
    body+=f'<rect x="1080" y="{y}" width="520" height="{RH}" fill="{WH}"/>'
    body+=m.svgpaths(ge,INK,f'transform="translate({1340-we*s2/2:.1f},{y+80}) scale({s2})"')
    body+=lab(name,30,y+RH-24) if False else ''
    d,_=text_path(SUBF,name,20,24,y+36,tracking=0.2,axes={'wght':600,'wdth':100}); body+=f'<path fill="#777" d="{d}"/>'
H=3*RH+40
open('sheet6.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="{H}"><rect width="100%" height="100%" fill="#2a2a2a"/>{body}</svg>')
