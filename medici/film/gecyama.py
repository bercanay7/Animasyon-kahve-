# gecyama.py KLASOR ISCI [t0-t1,..ek [yalniz]] : yalnız geçişleri (ve ek aralıkları) tam boyda çizer: g<ilk kare>_<son kare>.mp4
import sys, os; F='/home/user/Animasyon-kahve-/medici/film'; sys.path.insert(0,F); os.chdir(F); k,n=sys.argv[1],int(sys.argv[2]); ek=[tuple(float(x) for x in q.split('-')) for q in (sys.argv[3].split(',') if len(sys.argv)>3 else [])]; Y=sys.argv[4:]; sys.argv=['film.py']
import film, saat, plan, math
from multiprocessing import Pool
os.makedirs(k, exist_ok=True); SON=int(saat.SON*30); A=[] if 'yalniz' in Y else [(q['t0'],q['t0']+q['gec']) for q in plan.SAHNE[1:]]; A=sorted(A+[e for e in ek if e[0]>=0]); L=[]
for a,b in A:
    a,b=max(0,math.floor(a*30)-1),min(SON,math.ceil(b*30)+2)
    if L and a<=L[-1][1] and 'yalniz' not in Y: L[-1][1]=max(L[-1][1],b)
    else: L.append([a,b])
J=[(a,b,f'{k}/g{a:06d}_{b:06d}.mp4') for a,b in L]; J=[j for j in J if not os.path.exists(j[2])]; print(len(J),'aralık',sum(b-a for a,b,_ in J),'kare',flush=True)
with Pool(n, maxtasksperchild=6) as p: p.starmap(film.parca, J, chunksize=1)
print('BITTI')
