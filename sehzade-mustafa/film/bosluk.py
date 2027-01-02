"""Boyanmamış yer taraması: tuvalin zemini eflatuna çevrilir, her planda ekranda kalan eflatun aranır. bosluk.py [adım] [t0 t1]"""
import sys, os; F=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,F); os.chdir(F)
import numpy as np, skia, murekkep, film
from multiprocessing import Pool
T=murekkep.Tuval; eski=T.__init__
def yeni(s, *a, **k):
    eski(s, *a, **k)
    if not s.saydam: s.C.clear(skia.Color(255,0,255))
T.__init__=yeni
import yuz
S=.25; ad=float(sys.argv[1]) if len(sys.argv)>1 else .5; T0=float(sys.argv[2]) if len(sys.argv)>2 else 0.; T1=float(sys.argv[3]) if len(sys.argv)>3 else film.SONU
P=film.plan(); IS=[]
for i,p in enumerate(P):
    b0=p[1]; b1=P[i+1][1]+(P[i+1][3]['sure'] if P[i+1][3] else 0) if i+1<len(P) else film.SONU-.05
    for t in np.append(np.arange(b0+.02,b1-.02,ad),b1-.03):
        if T0<=t<=T1: IS.append((i,float(t)))
def bak(q):
    i,t=q
    try:
        film.KIYAFET[0]=P[i][0]; r=P[i][2](t,S); b=r[0] if isinstance(r,tuple) else r
        if not hasattr(b,'yu'): return None
        a=b.yu[0].makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(int); R,G,B=a[...,0],a[...,1],a[...,2]; m=(G<.45*np.minimum(R,B))&(np.minimum(R,B)>34)
        if m.sum()<30: return None
        ys,xs=np.nonzero(m); k=dict(ust=m[:3].mean(),alt=m[-3:].mean(),sol=m[:,:3].mean(),sag=m[:,-3:].mean())
        return P[i][0],round(t,2),int(m.sum()),{x:round(float(v),2) for x,v in k.items() if v>.02},(int(xs.min()*4),int(ys.min()*4),int(xs.max()*4),int(ys.max()*4))
    except Exception as e: return P[i][0],round(t,2),'HATA',repr(e)[:120]
if __name__=='__main__':
    with Pool(4) as h: L=[x for x in h.imap(bak,IS,chunksize=24) if x]
    print(len(IS),'kare;',len(L),'bulgu'); son=None
    for x in L:
        if son is None or x[0]!=son: print(*x); son=x[0]
    g={}
    for x in L: g.setdefault(x[0],[]).append(x[1])
    print({k:(min(v),max(v),len(v)) for k,v in g.items()})
