"""python ardisik.py VIDEO KAYDIR CIKTI SUTUN v0 n [x0 y0 x1 y1 (1920 ölçeği)]: ardışık kareler, altında öncekiyle farkı. sicrama.py bir an gösterince burada bakılır."""
import sys,cv2,numpy as np
V,kay,o,sut,v0,n=sys.argv[1],float(sys.argv[2]),sys.argv[3],int(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]); kut=[float(q)/2 for q in sys.argv[7:11]] or [0,0,960,540]
c=cv2.VideoCapture(V); c.set(1,round((v0-kay)*30)-1); ok,on=c.read(); T=[]
for i in range(n):
    ok,f=c.read()
    if not ok: break
    x0,y0,x1,y1=map(int,kut); a=f[y0:y1,x0:x1]; d=np.clip(cv2.absdiff(f,on)[y0:y1,x0:x1].astype(int)*3,0,255).astype(np.uint8); s=420/a.shape[1]; a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); d=cv2.resize(d,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); u=np.vstack([a,d]); cv2.putText(u,f'{v0+i/30:.2f}',(6,20),0,.6,(60,220,255),2,16); T.append(u); on=f
T+=[np.zeros_like(T[0])]*(-len(T)%sut); cv2.imwrite(o,np.vstack([np.hstack(T[i:i+sut]) for i in range(0,len(T),sut)]),[1,90])
