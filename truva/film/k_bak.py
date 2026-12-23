"""156v için bakış aracı (kumsal işi). python k_bak.py cizgi|mine|etiket|hz X0 Y0 X1 Y1 CIKTI [genislik] [izgara 0/1]"""
import sys, numpy as np, cv2, os, json
cv2.setNumThreads(1)
from motor import VERI
T = f'{VERI}/tahta'
def pencere(a, k, x0, y0, x1, y1, w, izgara=True, renk=(255, 140, 0)):
    H, W = a.shape[0]/k, a.shape[1]/k; X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1); z = w/(X1-X0)
    q = a[int(Y0*k):int(Y1*k), int(X0*k):int(X1*k)]; q = cv2.resize(q, (w, int(w*(Y1-Y0)/(X1-X0))), interpolation=cv2.INTER_AREA if z < k else cv2.INTER_CUBIC); q = cv2.cvtColor(q, cv2.COLOR_GRAY2BGR) if q.ndim == 2 else q.copy()
    if izgara:
        s = next(v for v in (5, 10, 20, 50, 100, 200) if v*z >= 80)
        for v in range(int(X0//s+1)*s, int(X1)+1, s): X = int((v-X0)*z); cv2.line(q, (X, 0), (X, q.shape[0]), renk, 1); cv2.putText(q, str(v), (X+2, 12), 0, .45, (255, 255, 255), 3); cv2.putText(q, str(v), (X+2, 12), 0, .45, (0, 0, 220), 1)
        for v in range(int(Y0//s+1)*s, int(Y1)+1, s): Y = int((v-Y0)*z); cv2.line(q, (0, Y), (w, Y), renk, 1); cv2.putText(q, str(v), (2, Y-3), 0, .45, (255, 255, 255), 3); cv2.putText(q, str(v), (2, Y-3), 0, .45, (0, 0, 220), 1)
    return q
if __name__ == '__main__':
    t = sys.argv[1]; x0, y0, x1, y1 = map(float, sys.argv[2:6]); o = sys.argv[6]; w = int(sys.argv[7]) if len(sys.argv) > 7 else 1500; g = sys.argv[8] != '0' if len(sys.argv) > 8 else True
    a, k = dict(cizgi=lambda: (cv2.imread(f'{T}/156v_4x.png', 0), 4), mine=lambda: (cv2.imread(f'{T}/156v_mine.png'), 4), z=lambda: (cv2.imread(f'{T}/156v_z_mine.png'), 4), hz=lambda: (cv2.imread(f'{VERI}/hz_156v.jpg'), 2), hzz=lambda: (cv2.imread(f'{VERI}/hz_156v_z.jpg'), 2))[t]()
    q = pencere(a, k, x0, y0, x1, y1, w, g); cv2.imwrite(o, q, [1, 90]); print(o, q.shape)
