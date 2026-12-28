import cv2, sys
from kalem import *; from cizim import *
L = Levha(1); L.kam()
D, A = at(L, 420, 330, 1.05, faz=.6, yele=.6); binici(L, D, 1.05)
D, A = at(L, 420, 800, .8, faz=.6, sahlan=1, yele=.8, agiz=1, bas_a=-.1, renk='kir')
fil_yan(L, 1000, 780, .85, faz=.5)
deve(L, 1560, 340, 1., faz=.8, alev=1, t=.3)
fil_on(L, 1640, 800, .5)
cv2.imwrite(sys.argv[1], L.bitir()[..., ::-1])
