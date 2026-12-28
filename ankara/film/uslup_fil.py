import sys,time
from yer import *
b=Bez(); t0=time.time(); t=1.2; GX,GY=770,330
gok(b,1000,-420,rgb('d9742c'),rgb('f0ab44'),34,None,17,tohum=2,ton=.07)
b.parca(daire(GX,GY,150),rgb('f7cf6c'),'bez',3,60,8,kal=.6); b.dikis(daire(GX,GY,132),rgb('fff0c0'),14,12,4)
tepe(b,[(-60,640),(300,600),(700,640),(1100,590),(1500,600),(1980,560)],rgb('c4713a'),h=4,kabH=14,dikis_=rgb('e9b56a'),sira=1)
mizrak(b,np.linspace(-20,1160,52),650,490,rgb('6e3226'),4,rgb('e8c58a'),3,.04,(rgb('a03030'),rgb('d58a34')))
f=Bez(saydam=True); fil_on(f,96,560,.40,t=t,tohum=4); fil_on(f,430,590,.30,tohum=5); f.pusla(rgb('e8a052'),.55); b.koy(f.resim())
for i,(x,y,s) in enumerate(((120,800,1.0),(620,790,1.0))): bulut(b,x,y,s,rgb('e9ab60'),.88,tohum=i,ic=rgb('f8dca0'))
f=Bez(saydam=True); fil_on(f,800,560,.74,t=t,tohum=6,goz=.95,hort=[(0,40),(-10,170),(20,300),(70,400),(40,480)]); f.pusla(rgb('e39a4c'),.26); b.koy(f.resim())
for i,(x,y,s) in enumerate(((760,1000,1.5),(1180,980,1.3))): bulut(b,x,y,s,rgb('eeb66a'),.90,tohum=i+4,ic=rgb('fbe2ac'),h=26)
fil_yan(b,1650,1380,1.52,faz=.4,hort=[(-440,-560),(-552,-520),(-660,-560),(-722,-680),(-696,-800),(-600,-836),(-560,-776)],agiz=1.,kulak=.5,tohum=1,t=t)
for i,(x,y,s) in enumerate(((1500,1130,1.5),(1890,1090,1.5))): bulut(b,x,y,s,rgb('f3c47c'),.92,tohum=i+9,ic=rgb('fff0c8'),h=60)
b.save(); b.tasi(330,690)
bust(b,0,0,1.42,1,rgb('8f1622'),'cinte',rgb('5a3320'),uz=420,tohum=3)
yuz(b,0,0,1.42,sakal=rgb('a4501f'),sakalt='top',goz=1.32,kas=.9,agiz=.85,bak=(.6,-.6),a=-.10,ten=rgb('e3b088'))
sarik(b,-14,-106,174,118,tas=NAR,seritr=ALTIN,a=-.10,col=rgb('f4ead2')); b.restore()
at_bas(b,610,900,1.75,-.30,DORU,SIYAH,1.3,kulak=.9,agiz=.5,dizgin=LACI,akitma=FIL,soluk=1.)
print('ciz',time.time()-t0)
ar=arka_ciz(lambda c:(c.drawPaint(_p(Shader=skia.GradientShader.MakeRadial((GX,GY),1350,[renk((255,220,130)),renk((255,140,50)),renk((130,34,24))],[0,.42,1])))))*1.2
im=isla(b,key=(.45,-.72,.60),kr=(1.25,.98,.66),ort=(.36,.30,.34),yer=(.20,.11,.05),noktalar=[(620,560,420,620,(.70,.46,.24))],arka=ar,poz=1.05); yaz(sys.argv[1],im)
