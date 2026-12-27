import os, sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import cini, cv2, math, time, numpy as np; from cizgi import *; from kus import *
A=os.environ.get('CIKTI','/tmp/')
s=cini.tuval(); c=s.getCanvas(); c.clear(0); d=cini.Duvar(T=270,cx=960,cy=540); t0=time.time()
c.drawRect((0,0,1920,1080),dolgu(KOB))
# saz kompozisyonu
P1=bez((-60,1000),(420,1080),(300,520),(760,560),40); P2=bez((1980,900),(1500,1120),(1680,480),(1240,420),40); P3=bez((300,-40),(560,240),(860,60),(1010,330),40)
for P,sg in ((P1,1),(P2,-1),(P3,1)):
    sap(c,P,13,TUR)
    for j,i in enumerate(range(5,36,6)):
        dd=P[i+1]-P[i-1]; a=math.atan2(dd[1],dd[0]); z=1 if j%2 else -1; yaprak(c,*P[i],a+z*.7,210-j*12,54,[TUR,AK,ZUM][j%3],[KOB,SOL,None][j%3],.45*z*-1,2.6,1,6)
lale(c,*P1[-1],-.4,150,MER); karanfil(c,*P3[-1],1.2,130,MER); gul(c,*P2[-1],105,MER); gul(c,180,300,90,AK); lale(c,1700,250,-2.0,120,AK,ic=MER); karanfil(c,1820,640,-.6,110,AK); bulut(c,1330,130,95,TUR); bulut(c,620,880,90,AK)
kus(c,'huthut',760,430,2.2,egim=-.30,bak=(.5,.5)); kus(c,'kuyruksallayan',1210,800,1.7,yon=-1,egim=-.35,bak=(.5,-.6),kuy=.2)
t1=time.time(); o=d.pisir(cini.oku(s)); print('çizim',round(t1-t0,3),'sır',round(time.time()-t1,3)); cv2.imwrite(A+'uslup.png',o[...,::-1])
