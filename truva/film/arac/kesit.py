"""python kesit.py CIKTI.jpg KAT v:x0,y0,x1,y1 [..]"""
import os, sys; os.environ['BOY'] = '1080'; F = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, F)
import cv2, numpy as np, film
k = float(sys.argv[2]); T = []
for q in sys.argv[3:]: v, _, c = q.partition(':'); x0, y0, x1, y1 = map(int, c.split(',')); f = cv2.resize(film.kare(float(v))[y0:y1, x0:x1], None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); cv2.putText(f, v, (8, 24), 0, .7, (60, 220, 255), 2, 16); T.append(f)
h = max(t.shape[0] for t in T); cv2.imwrite(sys.argv[1], np.hstack([np.vstack([t, np.zeros((h-t.shape[0], t.shape[1], 3), np.uint8)]) for t in T]), [1, 92]); print(sys.argv[1])
