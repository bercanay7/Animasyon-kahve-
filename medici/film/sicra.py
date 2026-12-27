# sicra.py MOTOR CIKTI : her geçişin ilk/son karelerinde ani değişim (yerinde duran görüntünün bir karede kaç %'si değişiyor)
import sys, os
M,C=sys.argv[1],sys.argv[2]; F='/home/user/Animasyon-kahve-/medici/film'; os.chdir(F); sys.path.insert(0,F)
if M!='-': sys.path.insert(0,M)
sys.argv=['film.py']; import tezgah
import film, plan, cv2, numpy as np
from multiprocessing import Pool
def f(t): cv2.setNumThreads(1); return cv2.resize(film.kare_t(t),(480,270),interpolation=cv2.INTER_AREA)
Q=plan.SAHNE[1:]; T=[]
for q in Q:
    a,b=q['t0'],q['t0']+q['gec']; T+=[a-.02,a+.02,a+.06,b-.06,b-.02,b+.02]
with Pool(4) as p: K=np.array(p.map(f,T,chunksize=6)).reshape(-1,6,270,480,3)
np.save(C,K); K=K.astype(int); d=lambda i,j:(np.abs(K[:,i]-K[:,j]).max(-1)>30).mean((1,2))*100
X=np.stack([d(0,1),d(1,2),d(3,4),d(4,5)],1)
for q,x in zip(Q,X):
    if x.max()>1.2: print(f"{q['t0']:.2f} gec {q['gec']:.2f} | "+' '.join(f'{v:5.2f}' for v in x))
