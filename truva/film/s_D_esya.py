"""Kalabalığın baltası: ../parca/sD_balta (mil: iki elin arasında tutulan yer; sap +x yönünde ağza gider). python s_D_esya.py [deneme.jpg]"""
import sys, json, cv2, numpy as np
from s_D_3b import *
import os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'parca'); DEMIR = R(.40, .33, .30)
def balta():
    s = Boya((-90, -110, 300, 110), 3., 6); s.serit([(-78, 4), (0, 1), (120, -2), (262, -1)], [15, 16, 14.5, 15], KAHVE*1.35, kab=7, ara=4.4, kont=2.2, gr=5, q=.5, boyuna=True); [s.serit([(x, -9), (x+1.5, 0), (x, 9)], 5, ALTIN*1.1, ara=3., kont=1.3, gr=2) for x in (-66, 176, 196)]
    s.sek([(206, -13, 1), (250, -13, 1), (262, -34), (282, -62, 1), (268, -78), (232, -88), (196, -80), (178, -62, 1), (196, -40), (206, -24)], DEMIR, 15, us=.75, yon=8, ara=4.2, q=.5, par=1., kont=2.4, golge=.6, gr=6, tugla=2.4, yaprak=1.35); s.serit([(176, -61), (196, -79), (232, -87.5), (268, -77), (283, -61)], [3, 6.4, 7.2, 6.4, 3], R(.80, .76, .74), kab=2.2, ara=9, kont=1.4, q=.3, golge=.2, gr=2, tugla=0., yaprak=9.)
    s.sek([(208, 9, 1), (246, 9, 1), (240, 30, 1), (214, 30, 1)], DEMIR*.9, 9, us=.8, q=.5, ara=4., par=.8, kont=2.2, tugla=2.4, yaprak=1.2); s.serit([(204, -1), (228, 0), (252, -1)], 27, DEMIR*.95, kab=9, ara=4.2, kont=2.1, q=.5, gr=4); [s.percin(x, 0, 4., ALTIN*1.2) for x in (214, 242)]; return pisir(s)
if __name__ == '__main__':
    im = balta(); ys, xs = np.where(im[..., 3] > 1); x0, x1, y0, y1 = xs.min(), xs.max()+1, ys.min(), ys.max()+1; cv2.imwrite(f'{P}/sD_balta.png', im[y0:y1, x0:x1]); json.dump(dict(olcek=3., x0=-90+x0/3, y0=-110+y0/3, mil=[0., 0.]), open(f'{P}/sD_balta.json', 'w'))
    if len(sys.argv) > 1: cv2.imwrite(sys.argv[1], goster(im), [1, 92])
