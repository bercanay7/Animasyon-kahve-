"""C sahnesi bakış aracı: python s_C_bak.py CIKTI AD x y z [AD x y z ...]   levhaya kamera koyup kareleri yan yana yazar (ızgara: G=1)"""
import sys, os, cv2, numpy as np
from motor import *
from k_levha import ciz
def izgara(k, kam, adim=None):
    x, y, z = kam; g = z*S; adim = adim or next(a for a in (5, 10, 20, 25, 50, 100, 200, 250, 500) if a*g > 70*S*1.0); x0, y0 = x-W/2/g, y-H/2/g
    for i in range(int(x0//adim), int((x+W/2/g)//adim)+1):
        px = int((i*adim-x)*g+W/2); cv2.line(k, (px, 0), (px, H), (0, 255, 255), 1); cv2.putText(k, str(i*adim), (px+2, 11), 0, .38, (0, 0, 0), 3); cv2.putText(k, str(i*adim), (px+2, 11), 0, .38, (0, 255, 255), 1)
    for i in range(int(y0//adim), int((y+H/2/g)//adim)+1):
        py = int((i*adim-y)*g+H/2); cv2.line(k, (0, py), (W, py), (255, 255, 0), 1); cv2.putText(k, str(i*adim), (2, py-2), 0, .38, (0, 0, 0), 3); cv2.putText(k, str(i*adim), (2, py-2), 0, .38, (255, 255, 0), 1)
    return k
if __name__ == '__main__':
    o = sys.argv[1]; T = []; a = sys.argv[2:]
    for i in range(0, len(a), 4):
        ad, kam = a[i], tuple(map(float, a[i+1:i+4])); F, E = ciz(ad, kam); k = np.clip(F*255, 0, 255).astype(np.uint8)
        if os.environ.get('G'): izgara(k, kam)
        T.append(k)
    n = int(os.environ.get('N', 2))
    while len(T) % n: T.append(np.zeros_like(T[0]))
    cv2.imwrite(o, np.vstack([np.hstack(T[i:i+n]) for i in range(0, len(T), n)]), [1, 88]); print(o)
