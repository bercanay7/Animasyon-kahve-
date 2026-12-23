"""166r'yi boyar: python g166_levha.py hizli|tam [166r|z|a]
hizli: 2x, VERI/hz_166r[_z|_a].jpg · tam: 4x, piramit 166r / 166r_z / 166r_a"""
import sys, json, time, numpy as np, cv2
from g166_boya import *
import boya as BY
V = VERI
def cizgi4(): return cv2.imread(f'{V}/g166/L4.png', 0)
def bolgeler(): return json.load(open(f'{KOK}/boya/166r.json'))
def etiket(B, L4): L2 = cv2.resize(L4, (L4.shape[1]//2, L4.shape[0]//2), interpolation=cv2.INTER_AREA); E = BY.etiketle('', B, L4); return sahiplik(E, B, cizgi_ayir(L2))
def buyut_etiket(E, h, w):
    """etiketi yumuşak kenarla büyütür (bölge bölge, kırpımla)"""
    s = h/E.shape[0]; en = np.full((h, w), -1, f32); o = np.zeros((h, w), np.int32)
    for i in np.unique(E):
        m = (E == i); ys, xs = np.where(m); p = 4; y0, y1, x0, x1 = max(0, ys.min()-p), min(E.shape[0], ys.max()+p+1), max(0, xs.min()-p), min(E.shape[1], xs.max()+p+1); q = cv2.resize(G(m[y0:y1, x0:x1].astype(f32), 1.0), (int(round((x1-x0)*s)), int(round((y1-y0)*s))), interpolation=cv2.INTER_LINEAR); Y, X = int(y0*s), int(x0*s); q = q[:h-Y, :w-X]; sl = (slice(Y, Y+q.shape[0]), slice(X, X+q.shape[1])); u = q > en[sl]; o[sl][u] = i; en[sl][u] = q[u]
    return o
if __name__ == '__main__':
    kip, ne = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else '166r'); t = time.time(); L4 = cizgi4(); B = bolgeler(); E = etiket(B, L4); print('etiket', f'{time.time()-t:.1f}'); np.save(f'{V}/g166/E2.npy', E.astype(np.int16))
    if kip == 'hizli': L = cv2.resize(L4, (L4.shape[1]//2, L4.shape[0]//2), interpolation=cv2.INTER_AREA); O = ressam(L, E, B, 2); tozla(O, 2, (0, 0)); cv2.imwrite(f'{V}/hz_166r.jpg', np.clip(O*255+.5, 0, 255).astype(np.uint8), [1, 90]); print('bitti', f'{time.time()-t:.1f}')
