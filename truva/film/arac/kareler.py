"""python kareler.py CIKTI.jpg SUTUN v [v..]   (BOY ortamdan, varsayılan 540)"""
import os, sys; os.environ.setdefault('BOY', '540'); F = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, F); os.chdir(F) if os.path.isabs(sys.argv[1]) else None
import cv2, numpy as np, film
T = []
for v in sys.argv[3:]: f = film.kare(float(v)); f = cv2.resize(f, (960, 540), interpolation=cv2.INTER_AREA) if f.shape[0] != 540 else f.copy(); cv2.putText(f, v, (8, 24), 0, .7, (60, 220, 255), 2, 16); T.append(f)
n = int(sys.argv[2]); T += [np.zeros_like(T[0])]*(-len(T) % n); cv2.imwrite(sys.argv[1], np.vstack([np.hstack(T[i:i+n]) for i in range(0, len(T), n)]), [1, 92]); print(sys.argv[1])
