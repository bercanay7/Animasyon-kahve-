"""kesik denetimi: python kass_tabaka.py CIKTI KUTU ad1 ad2 ... (mor zemin, her biri KUTU piksele sığar)"""
import sys, cv2, numpy as np
from motor import KLASOR
def tabaka(o, w, adlar, h=None, n=None, zemin=(120, 40, 200)):
    h = h or w; T = []
    for a in adlar:
        i = cv2.imread(f'{KLASOR}/{a}.png', -1).astype(np.float32); f = min(w/i.shape[1], h/i.shape[0]); al = i[..., 3:]/255; i = np.dstack([i[..., :3]*al, al*255]); i = cv2.resize(i, None, fx=f, fy=f, interpolation=cv2.INTER_AREA if f < 1 else cv2.INTER_CUBIC); q = np.zeros((h, w, 3), np.float32)+np.array(zemin, np.float32); s = q[:i.shape[0], :i.shape[1]]; s[:] = i[..., :3]+s*(1-i[..., 3:]/255); q = np.clip(q, 0, 255).astype(np.uint8).copy(); cv2.putText(q, a, (4, h-8), 0, .5, (255, 255, 255), 1, cv2.LINE_AA); T.append(q)
    n = n or max(1, 1800//w)
    while len(T) % n: T.append(np.zeros((h, w, 3), np.uint8))
    cv2.imwrite(o, np.clip(np.vstack([np.hstack(T[i:i+n]) for i in range(0, len(T), n)]), 0, 255).astype(np.uint8), [1, 90]); print(o)
if __name__ == '__main__': v = sys.argv[2].split('x'); tabaka(sys.argv[1], int(v[0]), sys.argv[3:], int(v[1]) if len(v) > 1 else None)
