import sys,time,cv2,numpy as np
import importlib; from cam import *; import film
m,out,T=sys.argv[1],sys.argv[2],[float(x) for x in sys.argv[3:]]; mo,fn=m.split('.'); f=getattr(importlib.import_module(mo),fn); S=[]
for t in T:
    a=time.time(); r=f(t); im=isle(r['L'],r.get('isik',(0,-.1)),t,r.get('kx',0),0,r.get('parlak',1),r.get('arka',0),r.get('goz'),r.get('vin',1),r.get('cam',1)); S.append(cv2.putText(cv2.resize(film.u8(im),(640,360),interpolation=cv2.INTER_AREA).copy(),f'{t:.2f} {time.time()-a:.1f}s',(8,24),0,.7,(255,255,255),2))
S+=[S[0]*0]*(-len(S)%3); cv2.imwrite(f'/tmp/claude-0/s/168265060195/scratchpad/sahmeran/bak/{out}.jpg',np.vstack([np.hstack(S[i:i+3]) for i in range(0,len(S),3)]),[1,88])
