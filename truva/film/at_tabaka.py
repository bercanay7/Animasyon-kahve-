"""Kesikleri düz zeminde yan yana gösterir (kes.tabaka, OpenCV 5'te yazı satırında düşüyor). python at_tabaka.py CIKTI.jpg genislik sutun b,g,r AD.."""
import sys, cv2, numpy as np
from motor import KLASOR
def tabaka(adlar, o, w=420, sut=5, zemin=(120, 40, 200)):
    T = []
    for a in adlar:
        i = cv2.imread(f'{KLASOR}/{a}.png', -1).astype(np.float32); al = i[..., 3:]/255; i = np.dstack([i[..., :3]*al, al]); f = w/max(i.shape[:2]); i = cv2.resize(i, None, fx=f, fy=f, interpolation=cv2.INTER_AREA if f < 1 else cv2.INTER_CUBIC); i = i[:w, :w]; q = np.zeros((w, w, 3), np.float32)+np.array(zemin, np.float32); q[:i.shape[0], :i.shape[1]] = i[..., :3]+q[:i.shape[0], :i.shape[1]]*(1-i[..., 3:]); q = np.clip(q, 0, 255).astype(np.uint8); cv2.putText(q, a, (4, w-8), 0, .5, (255, 255, 255), 1); T.append(q)
    while len(T) % sut: T.append(np.zeros((w, w, 3), np.uint8))
    cv2.imwrite(o, np.vstack([np.hstack(T[i:i+sut]) for i in range(0, len(T), sut)]), [1, 90])
if __name__ == '__main__': tabaka(sys.argv[5:], sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), tuple(map(int, sys.argv[4].split(','))))
