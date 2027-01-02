"""Kare yalnız zamana mı bağlı? Her planın ortasındaki kare üç kez çizilir: saklananlar boşken, önce planın başı, önce sonu çizilmişken. Fark varsa plan, parça sınırında zıplar.
python durum_bak.py [S=.25]   (121 plan ≈ yarım dakika; film parça parça çizilmeden önce bir kez koşulur)"""
import sys, os, time, multiprocessing; F=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,F); os.chdir(F)
from concurrent.futures import ProcessPoolExecutor
def bosalt():
    import ortak, oda, kumas, murekkep
    ortak.SAK.clear(); ortak.LV.clear(); oda._PD.clear(); kumas._KR.clear() if hasattr(kumas,'_KR') else None; murekkep._MP.clear()
def c(a):
    import film, numpy as np; i, t0, t1, t2, S = a; k=lambda t: np.ascontiguousarray(film.kare(t,S)[...,:3]).astype(int); R=[]
    bosalt(); A=k(t1)
    for q in (t0, t2):
        bosalt(); k(q); B=k(t1); d=np.abs(A-B).mean(-1); h,w=d.shape; n=max(4,h//27); g=d[:h//n*n,:w//n*n].reshape(h//n,n,w//n,n).mean((1,3)); R.append((round(float(d.max())),int((g>2).sum())))
    return film.plan()[i][0], t1, R
if __name__=='__main__':
    import film; S=float(sys.argv[1]) if len(sys.argv)>1 else .25; P=film.plan(); E=[p[1] for p in P]+[film.SON['t']]; I=[]
    for i in range(len(P)):
        a,b=E[i],E[i+1]; d=b-a; I.append((i,a+.12*d,a+.5*d,a+.9*d,S))
    z=time.time()
    with ProcessPoolExecutor(int(os.environ.get('N','4')),mp_context=multiprocessing.get_context('spawn')) as p:
        for ad,t,R in p.map(c,I,chunksize=3):
            if max(r[0] for r in R)>0: print(f'{t:8.2f} {ad:12s} {R}',flush=True)
    print(len(I),'plan',round(time.time()-z),'sn')
