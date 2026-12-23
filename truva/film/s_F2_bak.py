"""F2 bakış aracı: levha/parça/masal kareleri (yalnız deneme)."""
import sys, time
from motor import *
O_ = '/tmp/claude-0/s/168265060195/scratchpad/truva/sahne_F2/'
def yaz(L, o, n=3, w=960):
    T = []
    for ad, F in L:
        k = F if F.dtype == np.uint8 else np.clip(F*255, 0, 255).astype(np.uint8); q = cv2.resize(k, (w, w*k.shape[0]//k.shape[1]), interpolation=cv2.INTER_AREA); cv2.putText(q, str(ad), (8, 22), 0, .6, (0, 0, 0), 3, cv2.LINE_AA); cv2.putText(q, str(ad), (8, 22), 0, .6, (0, 255, 255), 1, cv2.LINE_AA); T.append(q)
    while len(T) % n: T.append(np.zeros_like(T[0]))
    cv2.imwrite(o, np.vstack([np.hstack(T[i:i+n]) for i in range(0, len(T), n)]), [1, 88]); print(o)
