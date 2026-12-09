# Erdem Melih, imza logosu. Kullanım: python3 build8.py ÇIKTI
import sys,os,re; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from imza import lockup, svg
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
INK='#0e0e0e'; BONE='#efebe3'; FONT='MrsSaintDelafield'
mk=open(os.path.join(HERE,'mevcut_monogram.svg')).read()
MK_IN=re.sub(r'^.*?<svg[^>]*>|</svg>\s*$','',mk,flags=re.S); MK_VB=[float(v) for v in re.search(r'viewBox="([^"]+)"',mk).group(1).split()]
def mono(x,y,h,ink):
    w=h*MK_VB[2]/MK_VB[3]
    return f'<svg x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" viewBox="{" ".join(map(str,MK_VB))}" style="color:{ink}" color="{ink}">{MK_IN}</svg>',w
files={}
V=[('acik',INK,BONE),('koyu',BONE,INK),('siyah-seffaf','#000',None),('beyaz-seffaf','#fff',None)]
for tag,ink,bg in V:
    b,vb=lockup(FONT,ink); files[f'imza-{tag}.svg']=svg(b,vb,bg,2.0)
    b,vb=lockup(FONT,ink,swash_on=True,sub=''); files[f'imza-yalin-{tag}.svg']=svg(b,vb,bg,2.0)
    # küçük kesim: kıl çizgiler aynı renkte konturla kalınlaşır
    b,vb=lockup(FONT,ink,subsize=30,tr=0.32); b=b.replace(f'fill="{ink}"',f'fill="{ink}" stroke="{ink}" stroke-width="2.2" stroke-linejoin="round"')
    files[f'imza-kucuk-{tag}.svg']=svg(b,vb,bg,1.0)
    # monogram + imza yan yana
    b,(vx,vy,vw,vh)=lockup(FONT,ink); H=vh; m,mw=mono(0,0,H*0.84,ink)
    gap=H*0.22; tot=mw+gap*2+vw; pad=H*0.25
    body=f'<g transform="translate({pad:.1f},{pad+H*0.08:.1f})">{m}</g>'
    body+=f'<rect x="{pad+mw+gap:.1f}" y="{pad+H*0.12:.1f}" width="{max(1.2,H*0.004):.1f}" height="{H*0.76:.1f}" fill="{ink}" opacity=".45"/>'
    body+=f'<g transform="translate({pad+mw+2*gap-vx:.1f},{pad-vy:.1f})">{b}</g>'
    files[f'monogram-imza-{tag}.svg']=svg(body,(0,0,tot+2*pad,H+2*pad),bg,1.6)
    m,mw=mono(0,0,520,ink); files[f'monogram-{tag}.svg']=svg(f'<g transform="translate({300-mw/2:.1f},40)">{m}</g>',(0,0,600,600),bg,1.0)
def tile(n,rx):
    m,mw=mono(0,0,n*0.56,BONE)
    return svg(f'<rect width="{n}" height="{n}" rx="{rx}" fill="{INK}"/><g transform="translate({n/2-mw/2:.1f},{n*0.21:.1f})">{m}</g>',(0,0,n,n))
files['instagram-profil.svg']=tile(1080,0); files['favicon.svg']=tile(512,96)
for k,v in files.items(): open(os.path.join(OUT,k),'w').write(v)
print(len(files))
