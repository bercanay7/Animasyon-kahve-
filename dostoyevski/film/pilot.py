"""Deneme parçası (sürprizsiz): kutu → hücre → araba. python cek.py pilot cikti.mp4"""
from film import *; import s_a
G = 1.3; K1 = s1('A01')+3.3; B0 = s0('B01')-1.1; O1 = -1.5; O2 = B0-(K1-O1-G); SURE = s1('C04')+1.3-O2        # çıktı anı p: önce t=p+O1, sonra t=p+O2
def kare(p, S=1.):
    t2 = p+O2
    if t2 >= B0+G: from film import kare as k; o = k(t2, S)
    elif t2 < B0: b, L = s_a.kutu(p+O1, S); o = isla(b, **L)
    else: A, LA = s_a.kutu(p+O1, S); from s_b import kale; Bb, LB = kale(t2, S)[:2]; o = cila_gecis(A, LA, Bb, LB, S, (t2-B0)/G, aci=.12)
    k = sm(p, .1, 1.3)*(1-sm(p, SURE-1.2, SURE-.1)); return o if k >= 1 else (o*k).astype(o.dtype)
SON = {'t': SURE}
