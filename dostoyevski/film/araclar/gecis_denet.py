"""Her sahnede geçişin bittiği an ile hemen sonrası arasındaki ortalama fark; büyükse ışık sıçraması var. Geçişsiz (None) sahneler de listelenir."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from concurrent.futures import ProcessPoolExecutor
def is_(i):
    import film, numpy as np
    P=film.plan(); p=P[i]; g=p[3]
    if not g: return (p[1], p[0], None, None)
    te=p[1]+g['sure']; a=film.kare(te-.004,.2).astype(float); b=film.kare(te+.004,.2).astype(float); c=film.kare(p[1]-.004,.2).astype(float); d=film.kare(p[1]+.004,.2).astype(float)
    return (p[1], p[0], abs(a-b).mean(), abs(c-d).mean())
if __name__=='__main__':
    import film
    with ProcessPoolExecutor(4) as e: R=list(e.map(is_, range(len(film.plan())), chunksize=6))
    for t,ad,x,y in R:
        if x is None: print(f'{int(t//60)}:{t%60:05.2f} {ad:14s} GEÇİŞSİZ')
        elif x>1.2 or y>1.2: print(f'{int(t//60)}:{t%60:05.2f} {ad:14s} son={x:.2f} baş={y:.2f}')
