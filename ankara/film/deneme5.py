
import cv2, sys
from esya import *
L = Levha(.6); L.kam()
for i, f in enumerate(('Bebas', 'Abril', 'Cormorant')): yazi(L, 'ANKARA SAVAŞI', 960, 300+i*280, 240, f)
B = Levha(.6); B.kam(); sur(B); kapi(B, .3)
cv2.imwrite(sys.argv[1], np.hstack([L.bitir(), B.bitir()])[..., ::-1])
