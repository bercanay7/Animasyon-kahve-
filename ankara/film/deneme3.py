
import cv2, sys, time
from kalem import *; from cizim import *
def A(q): D, _ = at(q, 700, 420, 1.5, faz=.6, yele=.6); binici(q, D, 1.5)
def B(q): fil_yan(q, 1150, 560, 1.35, faz=.5)
R = []
for u in (0, .15, .3, .5, .7, .9):
    L = Levha(.5); L.kam(); t = time.time(); morf(L, A, B, u); print(u, round(time.time()-t, 2)); R.append(L.bitir())
cv2.imwrite(sys.argv[1], np.vstack([np.hstack(R[:3]), np.hstack(R[3:])])[..., ::-1])
