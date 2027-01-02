"""Filmin koduyla bir aralığı kare kare, küçük boy çizer; tek karelik yerel sıçrama arar. Çekimden önce bakılır: python sicrama_ara.py [S=.25] t0:t1 t0:t1 …
Bitmiş videoda aynı işi araclar/denetim/yerel_sicrama.py yapar."""
import sys, os; F=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,F); os.chdir(F); os.environ['NUMBA_NUM_THREADS']='1'
from concurrent.futures import ProcessPoolExecutor; import multiprocessing
def c(a):
    import film, numpy as np, cv2; k,S=a; f=np.ascontiguousarray(film.kare(k/60,S)[...,:3]); return cv2.resize(cv2.cvtColor(f,7),(480,270),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    import numpy as np, time; A=sys.argv[1:]; S=.25
    if A[0].startswith('S='): S=float(A[0][2:]); A=A[1:]
    R=[tuple(int(round(float(u)*60)) for u in q.split(':')) for q in A]; I=[(k,S) for a,b in R for k in range(a-6,b+7)]; t_=time.time()
    with ProcessPoolExecutor(int(os.environ.get('N','4')),mp_context=multiprocessing.get_context('spawn')) as p: K=list(p.map(c,I,chunksize=max(1,min(20,len(I)//8))))
    j=0
    for a,b in R:
        n=b-a+13; L=np.stack(K[j:j+n]).astype('i2'); j+=n; d=np.abs(np.diff(L,axis=0)).astype('f4').reshape(n-1,18,15,32,15).mean((2,4)); ou=[]
        for i in range(5,n-6):
            k_=np.max(np.concatenate([d[i-5:i],d[i+1:i+6]]),0); m=(d[i]>7)&(d[i]>4*(k_+.35)); q=int(m.sum())
            if q: yy,xx=np.nonzero(m); ou.append(f'{(a-6+i+1)/60:.3f} blok={q} güç={d[i][m].mean():.0f} ({int(xx.mean()*60+30)},{int(yy.mean()*60+30)})')
        print(f'{a/60:.2f}-{b/60:.2f}:', ' | '.join(ou) if ou else 'temiz')
    print(f'{len(I)} kare {time.time()-t_:.0f} sn')
