import sys,time
from esya import *
b=Bez(); t0=time.time(); t=1.2; AX,AY=1420,250
gok(b,560,-520,rgb('16224f'),rgb('2b417f'),34,None,17,tohum=4,ton=.10,kal=.7)
yildizlar(b,150,3,620,t=t,sk=(AX,AY,190)); ay(b,AX,AY,118)
tepe(b,[(-60,560),(260,500),(560,560),(900,470),(1300,560),(1650,500),(1980,540)],rgb('2a3a70'),'kadife',5,24,90,rgb('7f96cf'),1)
tepe(b,[(-60,690),(300,640),(700,700),(1150,610),(1560,690),(1980,620)],rgb('27356a'),'kadife',9,28,90,rgb('6d86c4'),2,40)
for i,(x,y,s) in enumerate(((180,668,.62),(1690,672,.7),(1830,650,.55),(620,700,.5))): agac(b,x,y,s,rgb('47605e'),i,t)
tepe(b,[(-60,850),(400,800),(900,850),(1400,790),(1980,840)],rgb('1f2a58'),'kadife',14,34,90,rgb('6478b4'),2,44)
yolcuk(b,[(1990,700),(1700,730),(1500,800),(900,905),(300,930),(-80,980)],(18,150),rgb('8d93b8'),18)
tahtirevan(b,860,950,1.02,1,.7,1.,t,.9,rgb('8a1a2c'),uc=SAFRAN,perde=.6)
yk=dict(sakal=rgb('3a2a26'),sakalt='kisa',goz=.7,ten=rgb('c08a62'),tohum=4)
adam(b,1600,965,.80,1,rgb('33604f'),faz=.9,yur=.9,yuzk=yk,baslik=lambda q:sarik(q,-2,-76,110,74,tepe=KIREM,tohum=5),kusak=KIREM,kol1=((26,60),(86,44)),kol2=((30,70),(10,126)),t=t); fener(b,1625,686,1.25)
tepe(b,[(-60,1010),(500,985),(1100,1030),(1600,995),(1980,1030)],rgb('141c40'),'kadife',26,34,70,rgb('4a5c98'),1)
print('ciz',time.time()-t0)
ar=arka_ciz(lambda c:(c.drawPaint(_p(Shader=skia.GradientShader.MakeRadial((AX,AY),1100,[renk((235,235,255)),renk((110,130,215)),renk((26,34,90))],[0,.30,1])))))*.9
im=isla(b,key=(.50,-.66,.52),kr=(.62,.74,1.12),ort=(.20,.25,.44),yer=(.05,.05,.10),noktalar=[(1625,730,120,330,(2.6,1.45,.55)),(860,760,170,260,(.9,.42,.18))],arka=ar,poz=1.25,parla=.8); yaz(sys.argv[1],im)
