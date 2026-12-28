import sys, cv2, numpy as np
from kalem import *; from cizim import *
def sahne(S=1.):
    L = Levha(S); L.kam()
    # toz
    for x, y, r, g in ((1500, 860, 420, .20), (1050, 900, 300, .15), (1800, 700, 380, .18)): pass
    fil_on(L, 1690, 330, 1.02, hortum=[(0, 40), (0, 130), (-20, 230), (-70, 310), (-120, 300)], bak=(-1, .5), kulak=.3)
    fil_on(L, 960, 330, .86, hortum=[(0, 40), (0, 130), (12, 230), (4, 330), (-40, 390), (-80, 380)], bak=(-1, .6), kulak=-.2, tohum=2)
    fil_on(L, 1330, 390, 1.25, hortum=[(0, 40), (-6, 120), (-50, 190), (-120, 190), (-165, 120), (-168, 30), (-130, -20)], bak=(-1, .7), kulak=.9, ac=1, tohum=1)
    s = 1.62; D = lambda P: don(P, s=s, x=420, y=540, a=-.10)
    ayak(L, D, s, -46, 252); ayak(L, D, s, 44, 256); kol(L, D, s, (-40, 40), (-116, 96), (-78, 168), 'kir', .85, en=(32, 34, 26), parmak=0, arka=True)
    kaftan(L, D, s, 'kir', .85, salla=-30); kol(L, D, s, (30, 42), (106, 108), (168, 40), 'kir', .85, en=(32, 36, 27), parmak=1)
    B = lambda P: D(don(P, s=1., x=6, y=-52, a=-.10)); bas(L, B, s*1., agiz=1., kas=1., goz=(.8, -.2), sakal=.9, kulah='altin')
    return L.bitir(.35)
if __name__ == '__main__':
    import time; t = time.time(); im = sahne(float(sys.argv[1])); print(time.time()-t); cv2.imwrite(sys.argv[2], im[..., ::-1])
