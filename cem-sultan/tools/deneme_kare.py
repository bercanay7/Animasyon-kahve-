from PIL import Image, ImageFilter, ImageChops, ImageEnhance, ImageDraw
import numpy as np
def baski(n, kutu, W=1920, H=1080, kagit=(233,216,178)):
    im=Image.open(f'ham/cao/{n}.jpg').convert('L').crop(kutu).resize((W,H),Image.LANCZOS); a=np.asarray(im).astype(float); a=np.clip((a-70)/(205-70),0,1)[...,None]
    g=np.random.default_rng(3).normal(0,1,(H//4,W//4)); g=np.asarray(Image.fromarray((g*30+128).clip(0,255).astype('uint8')).resize((W,H),Image.BICUBIC)).astype(float)/255-.5
    k=np.array(kagit)*(1+g[...,None]*.10); m=np.array((30,20,15)); return a*k+(1-a)*m
def golge(x, cx, cy, r, d):
    H,W=x.shape[:2]; yy,xx=np.mgrid[0:H,0:W]; q=np.sqrt(((xx-cx)/W)**2+((yy-cy)/H*.8)**2); return x*(1-d*np.clip((q-r)/.55,0,1))[...,None]
def bas(x, im, sh=22, off=(14,18), sa=.6):
    b=Image.fromarray(x.clip(0,255).astype('uint8')).convert('RGBA'); al=im.split()[3]; s=Image.new('RGBA',b.size,(12,6,2,0)); s.putalpha(ImageChops.offset(al,*off).filter(ImageFilter.GaussianBlur(sh)).point(lambda v:int(v*sa))); b.alpha_composite(s); b.alpha_composite(im); return b.convert('RGB')
P=Image.open('parmak.png').convert('RGBA').resize((1920,1080),Image.LANCZOS)
# 1: Cem parmaklığın arkasında (sofra baskısındaki yüzü)
x=baski(72,(860,1010,1660,1460)); x=golge(x,900,430,.22,.78)
t=Image.new('RGBA',(1920,1080)); b=[P.crop((c,0,c+206,1080)) for c in (766,1022,1270,1516)]
for q,X in enumerate((-30,250,530,1170,1450,1730)): t.alpha_composite(b[q%4] if q%2 else b[q%4].transpose(Image.FLIP_TOP_BOTTOM),(max(0,X),0)) if X>=0 else t.alpha_composite(b[0].crop((-X,0,206,1080)),(0,0))
bas(x,t).save('gonder/deneme_parmaklik.jpg',quality=92)
# 2: sofra, geniş
x=baski(72,(420,960,1900,1792)); x=golge(x,1150,470,.3,.6)
import random; random.seed(7); S0=Image.open('goz.png').convert('RGBA').crop((30,30,470,470)); t=Image.new('RGBA',(1920,1080)); L=[]
for _ in range(620):
    u=random.gauss(0,1); X=1290+u*150; tepe=1075-250*np.exp(-(u*.92)**2); Y=random.uniform(tepe,1100); L.append((Y,X))
for Y,X in sorted(L):
    r=random.uniform(.22,.55); c=S0.rotate(random.uniform(0,360),Image.BICUBIC).resize((76,int(76*r)),Image.LANCZOS).rotate(random.gauss(0,14),Image.BICUBIC,expand=True); a=c.split()[3]
    k=ImageEnhance.Brightness(c.convert('RGB')).enhance(.45); k.putalpha(a); t.alpha_composite(k,(int(X)-38,int(Y)-13)); f=ImageEnhance.Brightness(c.convert('RGB')).enhance(random.uniform(.8,1.25)); f.putalpha(a); t.alpha_composite(f,(int(X)-38,int(Y)-20))
bas(x,t).save('gonder/deneme_sofra.jpg',quality=92)
