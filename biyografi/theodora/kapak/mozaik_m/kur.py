import numpy as np
from PIL import Image, ImageFilter
t=Image.open('theo_kesik.png'); a=np.asarray(t).astype(float)
rgb=a[...,:3]/255; al=a[...,3]
mx=rgb.max(-1); mn=rgb.min(-1); s=(mx-mn)/(mx+1e-6); d=mx-mn+1e-6
r,g,b=rgb[...,0],rgb[...,1],rgb[...,2]
h=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60
altin=(h>25)&(h<62)&(s>0.3)&(mx>0.3)
ic=np.asarray(Image.fromarray(al.astype(np.uint8)).filter(ImageFilter.MinFilter(61))).astype(float)  # kenardan ~30 px içeri
bant=(al>0)&(ic<128)
al2=np.where(bant&altin,0,al)
al2=np.asarray(Image.fromarray(al2.astype(np.uint8)).filter(ImageFilter.GaussianBlur(2)))
out=Image.fromarray(np.dstack([a[...,:3].astype(np.uint8),al2]),'RGBA'); out.save('theo_kesik2.png')
z=Image.open('../theo_yaris/carbon_zemin.jpg').convert('RGB').resize((1920,1080))
H=1080; W=int(out.width*H/out.height); f=out.resize((W,H),Image.LANCZOS)
x=1920-W-120
# K2 zeminindeki siluet bölgesini (x≈1000-1500) önce koyu yangın tonuyla ört: alev sol yarıdan aynalanır
sol=z.crop((300,0,900,1080)).transpose(Image.FLIP_LEFT_RIGHT); z.paste(sol.resize((700,1080)),(1000,0))
z.paste(f,(x,0),f); z.save('M_zemin.png'); print(W,x)
