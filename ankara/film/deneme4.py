import cv2, sys
from esya import *
S=.5
def lev(): L = Levha(S); L.kam(); return L
A = lev(); taht(A, 300, 600, 1.2); insan(A, 700, 900, 1., renk='kizil', kulah='kizil', sakal=.35, yas=0); insan(A, 1000, 900, 1., renk='mavi', kulah='mavi', sakal=.3, yas=0); insan(A, 1300, 900, .9, renk='sari', kulah='sari', sakal=0, yas=0); insan(A, 1620, 900, 1., renk='yesil', kulah='yesil', sakal=.3, yas=0, ayna=True)
B = lev(); sur(B); kapi(B, .5)
C = lev(); yazi(C, 'ANKARA SAVAŞI', 960, 330, 230, sys.argv[2] if len(sys.argv) > 2 else 'BebasNeue-Regular.ttf'); satir(C, 200, 1000, 480, 1, 1); satir(C, 200, 1000, 540, 1, 2); hokka(C, 1300, 640, 1.2); el(C, 700, 640, 1.)
D = lev(); insan(D, 420, 900, 1.1, tip='kulah', renk='kir', basr='kir', kusak='kizil', sakal=.2, davul=1, on=((104, 90), (96, 128)), kisa=.8); tas(D, 1200, 500, 1.3, (.3, .6, .9)); minik_fil(D, 900, 850, 1.6); mizrak(D, (1700, 900), .2, 420)
cv2.imwrite(sys.argv[1], np.vstack([np.hstack([A.bitir(), B.bitir()]), np.hstack([C.bitir(), D.bitir()])])[..., ::-1])
