import numpy as np,subprocess,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1280,720
rng=np.random.default_rng(402)
def noise(w,h):
 return np.asarray(Image.fromarray(rng.normal(0,1,(h,w)).astype('f')).resize((W,H),3))
def font(n):return ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',n)
def cap(x):return np.clip(x,0,1)
def curve(x):
 x=cap(x);return x*x*(3-2*x)
Y,X=np.mgrid[-360:360,-640:640].astype('f')
r=np.hypot(X,Y);a=np.arctan2(Y,X)
g=noise(1280,720);dust=noise(80,45)*.18+noise(26,15)*.33+noise(240,135)*.08
f=a+.011*dust+.03*np.sin(r*.022+8*a)
spokes=sum(np.cos(f*i+np.sin(a*13)*j+3*j) for j,i in enumerate((103,214,423,653,912,150,113)))/7
iris=(.6+spokes+dust*.24)*curve((218-r)/45)*curve((r-81)/20)+.18*np.exp(-abs(r-92+spokes*14)/12)
eye=iris[:,:,None]*[35,179,215]+(curve((r-206)/24)*(.45+.1*dust))[:,:,None]*[79,143,162]
eye+=np.exp(-((X+103)**2+(Y+94)**2)/340)[:,:,None]*[160,211,243]
eye=Image.fromarray(np.clip(eye,0,255).astype('uint8'))
sky=Image.new('RGB',(W,H),(3,6,15));d=ImageDraw.Draw(sky)
for i in range(3100):
 x,y=rng.uniform(0,W),rng.uniform(0,H);c=int(rng.uniform(35,230));z=rng.random()**7*1.55
 d.ellipse((x-z,y-z,x+z,y+z),(int(c*.74),int(c*.87),c))
def col(l):
 l=np.maximum(l,0)
 return Image.fromarray(np.uint8(np.stack([cap(l*2.4),cap(l**1.7*1.55),cap(l**3*.58)],2)*255))
turb=abs(dust+.23*noise(490,270))
sun=col((1.24-.41*turb-.3*r/168)*cap((169-r+g*2)/5)+np.exp(-abs(r-167)/25)*(.68+spokes+abs(dust))+.39*np.exp(-r/241)+np.exp(-abs(Y)/2-r/350)*.53)
from PIL import ImageChops as C
def add(im,obj,x,y,z):
 if z<.005:return im
 tile=obj.resize((round(W*z),round(H*z)),2)
 m=Image.new('RGB',im.size);m.paste(tile,(round(x-tile.width/2),round(y-tile.height/2)));return C.add(im,m)
def picture(x,y,z,op,light):
 im=sky.copy()
 if op>0:
  layer=Image.new('RGB',(W,H));d=ImageDraw.Draw(layer)
  h=190*op
  points=[(i,360+k*h*(1-(abs(i-640)/502)**1.72)+14*math.sin((i-640)*.006)) for k in [-1,1] for i in (range(138,1143,4) if k==-1 else range(1142,137,-4))]
  mask=Image.new('L',(W,H));ImageDraw.Draw(mask).polygon(points,255)
  layer.paste(eye,mask=mask)
  for k in [-1,1]:
   for j in range(5):
    d.line([(i,360+k*(h+6*j+j*j*2)*(1-(abs(i-640)/502)**1.72)+14*math.sin((i-640)*.006)) for i in range(138,1143,3)],fill=(86//(j+1),215//(j+1),250//(j+1)),width=4 if j==0 else 2)
  im=add(im,layer,x,y,z)
 return add(im,sun,x,y,light)
def label(im,s,x,y,size,fill='white',anchor='mm'):
 d=ImageDraw.Draw(im);d.text((x,y),s,fill,font(size),anchor=anchor,stroke_width=2,stroke_fill='#030714')
def finish(im):
 return Image.fromarray(np.uint8(np.clip(np.asarray(im)+g[:,:,None]*4,0,255)))
def frame(t,s):
 if t<9.6:
  k=curve((t-1.15)/2.6);z=1.05+1.5*(1-k)
  l=1.36*(1-curve(t/2.25))+.30*curve((t-4.3)/2.65)
  im=picture(640,328,z,k*(1-curve((t-7.2)/1.45)),l)
  if t>2 and t<4.3: im=add(im,sun,640,328,.08*(1-curve((t-2)/.56)))
  if t>7: im=Image.blend(im,sky,float(curve((t-7.15)/1.5)))
  if t>8.55:im=Image.blend(im,Image.new('RGB',im.size,'#03060f'),float(curve(t-8.55)))
  label(im,s,640,622,52)
 else:
  im=Image.new('RGB',(W,H),'#060d19');d=ImageDraw.Draw(im)
  for j in range(0,H,4):d.line((0,j,W,j),'#0b1926')
  for j in range(2):
   q=('SORU  /  01','YANIT  /  ?')[j]
   label(im,q[:max(0,int((t-9.6-j*.83)*12))],640,202+86*j,64,'#7fe1e7')
  x=min(1260,int((t-9.6)*325))
  d.line([(i,410-58*math.exp(-((i-434)/70)**2)*math.sin(i*.14)) for i in range(0,x,2)],'#ffae50',4)
  if t>=13.5:
   im=Image.blend(im,Image.new('RGB',im.size,'#03060f'),float(curve((t-13.5)*3)))
   label(im,'ISAAC ASIMOV',640,242,32,'#88d9eb');label(im,'SON SORU',640,343,101)
  label(im,s,640,622,49)
 return finish(im)
