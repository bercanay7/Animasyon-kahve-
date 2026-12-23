"""Levhaya filmin motoruyla bakar: python sb_goster.py AD CIK x y z [parca ...]   (parca: ad ya da ad@x,y,sc,rot)"""
import sys, os
from motor import *
def kare(ad, kam, P=(), t=1., isik=.55):
    K = levha(ad).ciz(kam)
    for p in P:
        n, _, q = p.partition('@'); g = dict(golge=.55) if n.startswith(('s_govde', 's_kilic', 's_teber', 's_serit')) else {}
        if q: v = [float(i) if i else None for i in q.split(',')]; koy(K, n, v[0], v[1], kam, v[2] if len(v) > 2 else 1., v[3] if len(v) > 3 else 0., **g)
        else: koy(K, n, kam=kam, **g)
    isikla(K, t, .1, -.6, isik); parla(K[0], .82, 14, .3); return bitir(K[0])
if __name__ == '__main__':
    ad, o = sys.argv[1:3]; kam = tuple(map(float, sys.argv[3:6])); cv2.imwrite(f'{VERI}/sb/{o}', kare(ad, kam, sys.argv[6:]), [1, 92]); print(o)
