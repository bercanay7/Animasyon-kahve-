from film import *
from PIL import ImageOps
import optics
from PIL import ImageChops
optics.sun.paste((0,0,0),mask=Image.fromarray(np.uint8(curve((r-192)/157)*255)))
def title(d,x,y,s,n,c):
 d.text((x,y),s,c,font(n),anchor='lm',stroke_width=4,stroke_fill=D)
im=coast(2,'seat')
im=im.crop((220,70,1150,593)).resize((1280,720),3)
d=ImageDraw.Draw(im)
chair(d,898,631,1.33)
im=Image.composite(Image.new('RGB',im.size,D),im,Image.fromarray((curve((-X+76)/338)*248).astype('uint8')))
d=ImageDraw.Draw(im)
title(d,53,256,'BİR KİŞİ',136,P)
title(d,47,425,'EKSİK',184,O)
finish(im).save('Son-Soru-B.jpg',quality=96)
im=sky.copy();d=ImageDraw.Draw(im)
R=random.Random(9)
for sign in [-1,1]:
 for side in [-1,1]:
  for j,c in [(0,T),(10,M),(22,B)]:
   line(d,[(930+side*(17+j+216*(1-cos(pi*i/261))*.5),360+sign*i) for i in range(262)],c,6 if not j else 3)
 y=360+sign*277
 d.rounded_rectangle((648,y-17,1210,y+17),17,B,T,6)
 line(d,[(675,y),(1184,y)],P,5)
for i in range(3800):
 y=R.uniform(25,245)
 x=R.uniform(-1,1)*(14+204*(1-cos(pi*y/261))*.5)
 if y>248-109*(1-abs(x)/220)+R.gauss(0,6):
  circle(d,930+x,360+y,R.uniform(.8,3),R.choice([O,P,'#ea713b']))
for i in range(240):
 y=R.uniform(-119,174);x=930+R.gauss(0,4+abs(y)*.07)
 line(d,[(x,y+360),(x,y+360+R.random()*11)],R.choice([P,T,O]),2)
light(im,930,212,90)
for x in [76,240]:
 d.polygon([(x,191),(x+152,98),(x+152,285)],O)
title(d,54,383,'BAŞA',167,P)
title(d,55,550,'SAR',174,T)
finish(im).save('Son-Soru-C.jpg',quality=96)
sheet=Image.new('RGB',(400,745),D)
for i,n in enumerate(['Kapak','B','C']):
 a=Image.open('Son-Soru-'+n+'.jpg')
 assert a.size==(1280,720)
 sheet.paste(a.resize((400,225),1),(0,24+i*248))
 ImageDraw.Draw(sheet).text((9,2+i*248),'ABC'[i],P,font(18))
sheet.save('Son-Soru-Karsilastirma.jpg',quality=95)
