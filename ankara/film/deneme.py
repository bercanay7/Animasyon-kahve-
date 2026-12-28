import sys, cv2, numpy as np
from kalem import *; from cizim import *
def sahne(S=1.):
    L = Levha(S); L.kam()
    # toz
    for x, y, r, g in ((1500, 860, 420, .20), (1050, 900, 300, .15), (1800, 700, 380, .18)): pass
    fil_on(L, 1690, 330, 1.02, hortum=[(0, 40), (0, 130), (-20, 230), (-70, 310), (-120, 300)], bak=(-1, .5), kulak=.3)
    fil_on(L, 960, 330, .86, hortum=[(0, 40), (0, 130), (12, 230), (4, 330), (-40, 390), (-80, 380)], bak=(-1, .6), kulak=-.2, tohum=2)
    fil_on(L, 1330, 390, 1.25, hortum=[(0, 40), (-6, 120), (-50, 190), (-120, 190), (-165, 120), (-168, 30), (-130, -20)], bak=(-1, .7), kulak=.9, ac=1, tohum=1)
    s = 1.55; D = lambda P: don(P, s=s, x=420, y=560, a=-.10)
    ayak(L, D, s, -40, 236); ayak(L, D, s, 40, 240); kol(L, D, s, (-44, 26), (-92, 80), (-70, 140), 'kir', .8, parmak=0)
    kaftan(L, D, s, 'kir', .8, salla=-26); kol(L, D, s, (44, 28), (100, 74), (150, 20), 'kir', .8, parmak=1)
    B = lambda P: D(don(P, s=.98, x=4, y=-58, a=-.08)); bas(L, B, s*.98, agiz=1., kas=1., goz=(.9, -.4), sakal=.7)
    return L.bitir(.35)
if __name__ == '__main__':
    import time; t = time.time(); im = sahne(float(sys.argv[1])); print(time.time()-t); cv2.imwrite(sys.argv[2], im[..., ::-1])
