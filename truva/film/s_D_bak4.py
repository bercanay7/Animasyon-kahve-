"""D: levha_z + at + kisi deneme; python s_D_bak4.py CIKTI x y z"""
import os, sys, time
os.environ.setdefault('BOY', '1080')
from motor import *
from at import at, mizrak
from s_D_bak import izgara
kam = tuple(float(v) for v in sys.argv[2:5]); t = time.time(); K = levha('levha_z').ciz(kam); print('levha', time.time()-t); t = time.time(); at(K, kam, ac=float(sys.argv[5]) if len(sys.argv) > 5 else 0); print('at', time.time()-t); t = time.time(); at(K, kam); print('at2', time.time()-t); F = np.clip(K[0]*255, 0, 255).astype(np.uint8)
if len(sys.argv) > 6: izgara(F, kam, int(sys.argv[6]))
cv2.imwrite(sys.argv[1], F, [1, 90])
