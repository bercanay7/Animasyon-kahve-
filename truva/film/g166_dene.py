import sys, json, numpy as np, cv2, time
sys.path.insert(0, '.')
from g166_boya import *
from boya import etiketle
L4 = cv2.imread(f'{VERI}/tahta/166r_4x.png', 0)
def kirp(B, x0, y0, x1, y1, k=4, hd=None):
    """küçük bir alanı boyar"""
    B2 = [dict(b, cokgen=[[p[0]-x0, p[1]-y0] for p in b['cokgen']]) for b in B]; L = L4[y0*4:y1*4, x0*4:x1*4]; E = etiketle('', B2, L); d2 = cizgi_ayir(cv2.resize(L, (L.shape[1]//2, L.shape[0]//2), interpolation=cv2.INTER_AREA)); E = sahiplik(E, B2, d2); s = k/4
    Lk = L if k == 4 else hd if hd is not None else cv2.resize(L, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC); h, w = Lk.shape; Ek = buyut_etiket(E, h, w); O = ressam(Lk, Ek, B, k, (x0, y0)); return tozla(O, k, (x0, y0))
def buyut_etiket(E, h, w):
    """etiketi yumuşak kenarla büyütür"""
    en = np.zeros((h, w), f32)-1; o = np.zeros((h, w), np.int32)
    for i in np.unique(E): q = cv2.resize(G((E == i).astype(f32), 1.1), (w, h), interpolation=cv2.INTER_LINEAR); y = q > en; o[y] = i; en[y] = q[y]
    return o
