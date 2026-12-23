from motor import *
import sys, time
from s_G_altin import *
O_='/tmp/claude-0/s/168265060195/scratchpad/truva/sahne_G/'
def cek(ts, cikti, n=4, w=640):
    T=[]
    for t in ts:
        t0=time.time(); K=altin(kam3(t),t); isikla(K,t,-.1,-.5,guc=.8,cam=.2); F=parla(K[0],.72,18,.5); q=cv2.resize(bitir(F,int(t*30)),(w,w*9//16),interpolation=cv2.INTER_AREA); cv2.putText(q,f'{t:.2f} {time.time()-t0:.2f}s',(8,20),0,.5,(0,255,255),1,cv2.LINE_AA); T.append(q)
    while len(T)%n: T.append(np.zeros_like(T[0]))
    cv2.imwrite(O_+cikti, np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)]),[1,88])
if __name__=='__main__': a,b,n=map(float,sys.argv[1:4]); cek(np.linspace(a,b,int(n)), sys.argv[4])
