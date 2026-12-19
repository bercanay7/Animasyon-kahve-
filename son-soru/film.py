from optics import *
from math import sin,cos,pi
import random,sys,bisect
from functools import lru_cache
D='#030813';B='#112b43';T='#78e7ff';O='#ffb556';P='#fff4d9';M='#317d97'
rows=[r.strip().split(' ',2) for r in open('score.txt')]
ts=[float(a) for a,b,s in rows]
def stamp(x):
 n=round(x*1000);return '00:%02d:%02d,%03d'%(n//60000,n//1000%60,n%1000)
def wrap(s):
 if len(s)<40:return [s]
 w=s.split();return min([[' '.join(w[:j]),' '.join(w[j:])] for j in range(1,len(w))],key=lambda x:max(map(len,x))-(3 if x[0][-1] in '.,?' else 0))
def line(d,p,c=T,w=3):d.line(p,c,w,joint='curve')
def circle(d,x,y,r,c,edge=None,w=2):d.ellipse((x-r,y-r,x+r,y+r),c,edge,w)
def txt(d,x,y,s,n=40,c=P):d.text((x,y),s,c,font(n),anchor='mm')
@lru_cache(150)
def flare(size):
 return sun.resize((size*4,round(size*2.25)),2)
def light(im,x,y,r):
 n=max(1,int(r*1.9));m=flare(n);x=int(x-m.width/2);y=int(y-m.height/2)
 im.paste(C.add(im.crop((x,y,x+m.width,y+m.height)),m),(x,y))
def body(d,x,y,h,c=D,face=1,reach=0):
 def pt(a,b):return x+a*h*face,y+b*h
 line(d,[pt(-.1,0),pt(-.04,-.37),pt(.07,-.37),pt(.14,0)],c,int(h*.085))
 d.polygon([pt(-.17,-.31),pt(-.13,-.72),pt(-.04,-.8),pt(.09,-.77),pt(.14,-.31)],c)
 circle(d,*pt(0,-.865),.133*h,c)
 d.polygon([pt(.09,-.88),pt(.159,-.83),pt(.07,-.82)],c)
 line(d,[pt(-.11,-.71),pt(-.22,-.44),pt(-.16,-.37)],c,int(h*.065))
 line(d,[pt(.07,-.7),pt(.24,-.49-.34*reach),pt(.21+.19*reach,-.39-.63*reach)],c,int(h*.075))
 if reach>.65:line(d,[pt(.38,-1),pt(.49,-1.12)],c,int(h*.026))
 line(d,[pt(.135,-.46),pt(.099,-.72)],M,2)
def coast(t,mode='one',v=1):
 im=sky.copy();d=ImageDraw.Draw(im)
 for y in range(88,520):
  p=(y-88)/432;line(d,[(0,y),(1280,y)],(int(4+92*p),int(8+163*p),int(18+174*p)),1)
 d.rectangle((0,480,1280,720),B)
 R=random.Random(7)
 for i in range(280):
  x=R.randrange(1280);y=R.randrange(480,648);x+=sin(t*1.6+i)*15
  line(d,[(x,y),(x+R.randrange(4,80),y)],M if i%6 else T,1)
 d.polygon([(0,477),(218,431),(387,474),(500,500),(835,523),(900,510),(1280,454),(1280,720),(0,720)],D)
 x=891-18*sin(t/4);y=115+6*sin(t)
 if mode!='empty':
  for i in range(16):
   l=21+R.random()*47
   line(d,[(x,y),(x+l*cos(i*pi/8),y+l*sin(i*pi/8))],['#37627c',M,P][i%3],1)
  light(im,x,y,19+3*sin(t*2))
 if mode not in ['empty','blank','seat']:
  body(d,472,518,235,D,(-1 if mode=="turning" and v>.5 else 1),v)
 if mode in ['parent','return','child']:body(d,327,496,342,D,-1 if mode=='child' else 1)
 return im
def card(im,x,y,z,ang,t,side=False,mode='one',v=1,flip=1):
 a=Image.new('RGB',(960,600),P);d=ImageDraw.Draw(a)
 if side:
  for j in range(8):line(d,[(63,115+58*j),(883,115+58*j)],'#c9bea3',1)
  d.rectangle((770,48,898,173),outline=M,width=4)
  for j in range(8):circle(d,834,110,6*j,None,M)
  txt(d,475,298,'Sana göstereceğim.'[:int(19*v)],76,B)
 else:
  a.paste(coast(t,mode,v).resize((904,508)),(28,28))
  txt(d,480,568,'•   •   •',22,M)
 a=a.resize((max(2,int(960*z*flip)),int(600*z)),2).rotate(ang,2,expand=True,fillcolor=D)
 im.paste(a,(int(x-a.width/2),int(y-a.height/2)))
def mug(d,x,y,k,col,steam,t):
 d.ellipse((x+84,y-46,x+171,y+52),None,col,17)
 d.rounded_rectangle((x-118,y-87,x+118,y+91),39,B,col,6)
 d.ellipse((x-118,y-109,x+118,y-58),col,P,4)
 for i in range(5):line(d,[(x-81+i*17,y-39),(x-81+i*17,y+51)],M,2)
 if steam:
  for j in range(3):
   line(d,[(x-42+j*39+9*sin(t*3+i/11+j),y-115-i) for i in range(0,max(2,int(106*k)),2)],col,3)
def cog(d,x,y,r,theta):
 for j in range(16):
  a=j*pi/8+theta
  line(d,[(x+cos(a)*r*.75,y+sin(a)*r*.75),(x+cos(a)*r,y+sin(a)*r)],T,12)
 circle(d,x,y,r*.87,D,T,6)
 for j in range(6):
  a=j*pi/3+theta;line(d,[(x,y),(x+cos(a)*r*.8,y+sin(a)*r*.8)],M,9)
 circle(d,x,y,r*.21,O)
def chair(d,x,y,z):
 for i in [-1,1]:
  line(d,[(x+84*i*z,y),(x+68*i*z,y-148*z),(x+81*i*z,y-337*z)],T,int(9*z))
 for j in range(4):line(d,[(x-76*z,y-(315-18*j)*z),(x+76*z,y-(315-18*j)*z)],M,int(10*z))
 line(d,[(x-95*z,y-144*z),(x+95*z,y-144*z)],O,int(17*z))
def spiral(im,t,x,y,z,n=1200):
 d=ImageDraw.Draw(im);R=random.Random(121)
 for j in range(n):
  r=R.random()**.68;u=r*6+t*.22+j%3*2*pi/3+R.gauss(0,.24)
  a=z*r*cos(u);b=z*r*sin(u)*.42
  circle(d,x+a,y+b-a*.28,R.random()*1.65,[T,M,P,O][j%4])
 light(im,x,y,z*.067)
def scene(b,u,t):
 v=float(curve(u));im=sky.copy();d=ImageDraw.Draw(im);q=t%10
 if b in ('paper','back','flip','photo','letter','reveal'):
  a=float(curve((t-25)/3.1))
  if b in ('paper','back','flip'):
   card(im,640,295-675*(1-curve((t-17)/2.3)),.81,-3+6*a,t,a<.5,flip=abs(cos(pi*a)))
  else:card(im,640,295,.80,2,t,b!='photo')
 elif b in ('point','trail','crop','edge','one','empty','other','ask','parent','child','return','shore','seat'):
  im=coast(t,b,v if b in ['point','other'] else 1)
  if b in ['trail','crop','edge','ask','child']:
   l,h={'trail':(608,0),'crop':(197,98),'edge':(0,196),'ask':(159,121),'child':(0,139)}[b]
   im=im.crop((l,h,l+658,h+415)).resize((1280,720),2)
  if b=='seat':chair(ImageDraw.Draw(im),470,529,.81)
 elif b in ['book','page','margin','print']:
  for k in range(7):d.rectangle((226-k*2,78+k*3,1045-k,500+k*3),P,M,2)
  d.rectangle((244,90,1002,489),B)
  for j in range(7):d.arc((298+32*j,114,937-32*j,459),35+t*20,275+t*20,M,3)
  txt(d,625,143,'SCIENCE FICTION QUARTERLY',28,T)
  txt(d,625,267,'THE LAST QUESTION',57)
  txt(d,625,343,'Isaac Asimov',36,O);txt(d,625,432,'KASIM 1956',25)
  w=int(780*(1-v)) if b=='book' else 0
  if w:d.rectangle((254,80,254+w,507),P)
  if b=='margin':line(d,[(313,304),(313+635*v,304)],O,5)
 elif b=='last':
  im=coast(t,'seat')
  chair(ImageDraw.Draw(im),470,529,.81)
  im=Image.blend(im,Image.new('RGB',im.size,D),float(curve((u-.72)/.28)))
 elif b in ['lens','sky','final']:
  if b in ['lens','final']:im=picture(640,294,.91,1,.12+.13*v)
  else:
   spiral(im,t,640,270,450)
   if b=='last':im=Image.blend(im,Image.new('RGB',im.size,D),v*.98);light(im,640,269,13*(1-v)+2)
 elif b=='entropy':
  d.rounded_rectangle((199,85,1081,507),45,fill=B,outline=T,width=4)
  R=random.Random(34)
  for i in range(340):
   x=R.uniform(226,627);y=R.uniform(119,467)
   if i%2:x=1280-x
   x+=sin(i*75.78+t*1.7)*v*355
   if x<224:x=448-x
   if x>1056:x=2112-x
   circle(d,x,y+13*cos(t*2+i),4,O if i%2 else T)
  d.rounded_rectangle((453,229,827,361),12,D)
  txt(d,640,292,'ΔS ≥ 0',81)
 elif b in ['cup','steam','heat','pair','motor','turn','still','equal','reverse','outside','plug','flow']:
  d.rectangle((0,445,1280,720),D);line(d,[(0,444),(1280,444)],M)
  k={'still':1-v,'equal':0,'reverse':v}.get(b,1)
  x=608 if b in ['cup','steam'] else 608-314*v if b=='heat' else 294
  if b in ['heat','flow','entropy','outside','plug']:
   for j in range(22):
    r=135+((t*46+j*12)%267);d.arc((x-r,340-r,x+r,340+r),189,351,M,2)
  mug(d,x,347,k,tuple(int(a+(c-a)*k) for a,c in zip((142,181,183),(255,149,43))),True,t)
  if b in ('pair','motor','turn','still','equal','reverse'):
   mug(d,952+(1-v)*600 if b=='pair' else 952,347,k,T if k>.2 else '#8eb5b7',False,t)
   if b!='pair':
    line(d,[(294,232),(294,132),(952,132),(952,232)],T,4)
    for j in range(14):circle(d,294+((t*90+j*47)%658),132,6*k,O)
    cog(d,625,181,95,0 if b=='equal' else (1-v)**2*-3 if b=='still' else -t if b=='reverse' else t)
  if b in ('steam','turn','equal','plug','flow'):
   coords={'steam':(16,55),'turn':(165,4),'equal':(157,0),'plug':(294,90),'flow':(300,10)}
   l,h=coords[b];im=im.crop((l,h,l+960,h+540)).resize((1280,720),2);d=ImageDraw.Draw(im)
  if b=='entropy':txt(d,835,275,'ΔS ≥ 0',82)
  if b in ('outside','plug','flow'):
   for j in range(6):
    y=376+15*sin(j+t*3);d.polygon([(770+j*39,432),(793+j*39,y),(809+j*39,432)],O if j%2 else T)
   if b in ('entropy','flow'):txt(d,913,221,'ΔS ≥ 0',78)
 elif b in ('space','galaxy','fade','cold','dark','spread','closed','bridge','gap'):
  if b in ('spread','bridge','gap'):
   for j in range(7):
    a=j*pi/3;r=(190+222*v) if j<6 else 0;spiral(im,t,640+r*cos(a),293+r*.61*sin(a),110,240)
  else:spiral(im,t,640,290,220+265*v if b=='space' else 481,2300)
  if b in ('fade','cold','dark','closed','gap'):
   im=Image.blend(im,Image.new('RGB',im.size,B if b=='cold' else D),v if b in ('fade','gap') else .89)
   if b=='cold':txt(ImageDraw.Draw(im),640,285,'ISIL ÖLÜM',66,T)
   if b=='dark':light(im,640,279,42*(1-v))
 elif b in ['chair','chair2','void']:
  for j in range(13):line(d,[(640,250),(-1024+288*j,700)],B,3)
  chair(d,640,539,1.2 if b!='void' else 1.2-v*1.17)
  if b=='void':
   for i in range(19):
    a=i*pi*2/19;z=245*(1-v)+32
    circle(d,640+z*cos(a+t*.3),269+.68*z*sin(a+t*.3),4+v*3,T)
   light(im,640,269,4+v*27)
   txt(d,640,160,'AC',43,P)
  if b=='chair2':circle(d,395,338,187,M);body(d,263+196*v,535,259,D,1,v)
 elif b in ('double','match','overlap','select'):
  for j in [-1,1]:
   x=640+j*(303 if b!='overlap' else 303-131*sin(pi*v))
   card(im,x,302,.58,0,t,mode='turning' if b=='overlap' else 'one',v=1-v if b=='overlap' else 1)
  if b in ('match','select'):line(d,[(340+600*v,92),(340+600*v,507)],O,5)
 elif b in ('burst','spark','two','divide'):
  if b in ('spark','burst'):
   rad=2+v*43 if b=='spark' else 45+v*370
   rr=np.hypot(X,Y+76)/rad
   lum=1.7*cap((1.05-rr)*7)+.82*np.exp(-abs(rr-1)*2)*(.94+.25*spokes)+.18*np.exp(-rr)
   im=C.add(im,col(lum))
  else:
   light(im,640-269*v,278,48);light(im,640+269*v,278,48)
   if b=='divide':txt(d,640,270,'BİZ',81)
 elif b in ('notes','credits'):
  im=Image.new('RGB',im.size,D);d=ImageDraw.Draw(im)
  for j,s in enumerate(['ÖYKÜ','Isaac Asimov  •  The Last Question','Science Fiction Quarterly  /  Kasım 1956','Fotoğraf ve dergi görselleri canlandırmadır.'] if b=='notes' else ['FİZİK VE KOZMOLOJİ','TÜBİTAK Bilim Genç','Termodinamik Nedir?  •  Büyük Patlama','Z A M A N    K U R Y E S İ']):txt(d,640,166+116*j,s,[33,50,39,32][j],O if j==0 else P)
 else:
  for i in range(0,1280,50):line(d,[(i,95),(i,486)],B,1)
  for i in range(95,490,39):line(d,[(0,i),(1280,i)],B,1)
  for j in range(3):
   line(d,[(x,284+sin(x*.053-t*5+j*.27)*125*math.exp(-((x-1250*v)/116)**2)) for x in range(0,1280,3)],(M,T,O)[j],3)
  if b=='line': light(im,640,233,58*(1-v)+5)
  if b=='pulse':
   for i in range(17):
    circle(d,160+i*60,133,10,O if i%6==int(t*6)%6 else M)
  if b=='signal':txt(d,640,140,'ΔS < 0 ?',65)
  if b in ('wait','clock'):txt(d,640,140,('%02d : %02d'%(int(t*10)%24,int(t*600)%60)),54)
  if b=='trace':txt(d,640,414,'ALICI   /   —',43);txt(d,640,160,'AC',43,P)
 return im
def render(t):
 j=bisect.bisect_right(ts,t)-1;a,b,s=rows[j]
 if t<17:return frame(t,s)
 im=scene(b,(t-ts[j])/(ts[j+1]-ts[j]),t)
 d=ImageDraw.Draw(im)
 if s!='-':
  ls=wrap(s)
  for i,l in enumerate(ls):
   y=644-56*(len(ls)-1-i);size=min(49,int(2150/len(l)))
   w=d.textlength(l,font(size))/2
   d.rectangle((627-w,y-30,653+w,y+29),D)
   txt(d,640,y,l,size)
 return im
