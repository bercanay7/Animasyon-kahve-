# tekkare.py KLASOR ILK SON : iki komşusuna da benzemeyen tek kareyi (yanıp sönme, yanlış yama) ve ani sıçramayı arar
import sys,os,cv2,numpy as np
from multiprocessing import Pool
k=sys.argv[1]; F=sorted(f for f in os.listdir(k) if f.startswith('p') and 'tmp' not in f)[int(sys.argv[2]):int(sys.argv[3])]
def b(f):
    cv2.setNumThreads(1); v=cv2.VideoCapture(f'{k}/{f}'); X=[]
    while 1:
        o,x=v.read()
        if not o: break
        X.append(cv2.resize(x,(160,90),interpolation=cv2.INTER_NEAREST).astype(np.float32))
    X=np.array(X); d=np.abs(np.diff(X,axis=0)).mean((1,2,3)); e=np.abs(X[2:]-X[:-2]).mean((1,2,3)); a=int(f[1:7]); O=[]
    for i in range(1,len(X)-1):
        m=min(d[i-1],d[i])
        if m>4 and e[i-1]<.55*m: O.append(('tek',round((a+i)/30,2),round(float(m),1),round(float(e[i-1]),1)))
    for i in range(1,len(d)-1):
        if d[i]>14 and d[i]>2.2*max(d[i-1],d[i+1]): O.append(('ani',round((a+i+1)/30,2),round(float(d[i]),1),round(float(max(d[i-1],d[i+1])),1)))
    return O
if __name__=='__main__':
    with Pool(3) as p:
        for f,r in zip(F,p.imap(b,F)):
            if r: print(f,r,flush=True)
    print('TAMAM',len(F))
