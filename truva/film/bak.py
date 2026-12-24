"""Levhanın bir yerine dünya birimi ızgarasıyla bakar: python bak.py AD x0 y0 x1 y1 [cikti.jpg] [genislik] [izgara 0/1]"""
import sys, numpy as np, cv2
from motor import levha, VERI
ad, x0, y0, x1, y1 = sys.argv[1], *map(float, sys.argv[2:6]); o = sys.argv[6] if len(sys.argv) > 6 else f'{VERI}/bak.jpg'; w = int(sys.argv[7]) if len(sys.argv) > 7 else 1200; g = sys.argv[8] != '0' if len(sys.argv) > 8 else True
z = w/(x1-x0); L = levha(ad); k, ox, oy, A, _ = L.sec(z, x0, y0, x1, y1); a = np.ascontiguousarray(A[max(0, int((y0-oy)*k)):int((y1-oy)*k), max(0, int((x0-ox)*k)):int((x1-ox)*k)]); a = cv2.resize(a, (w, int(w*(y1-y0)/(x1-x0))), interpolation=cv2.INTER_AREA if z < k else cv2.INTER_CUBIC)
if g:
    ad_ = next(s for s in (1, 2, 5, 10, 20, 50, 100, 200, 500) if s*z >= 70)
    for v in range(int(x0//ad_+1)*ad_, int(x1), ad_): X = int((v-x0)*z); cv2.line(a, (X, 0), (X, a.shape[0]), (0, 230, 255), 1); cv2.putText(a, str(v), (X+2, 12), 0, .42, (0, 0, 0), 3); cv2.putText(a, str(v), (X+2, 12), 0, .42, (0, 255, 255), 1)
    for v in range(int(y0//ad_+1)*ad_, int(y1), ad_): Y = int((v-y0)*z); cv2.line(a, (0, Y), (w, Y), (0, 230, 255), 1); cv2.putText(a, str(v), (2, Y-3), 0, .42, (0, 0, 0), 3); cv2.putText(a, str(v), (2, Y-3), 0, .42, (0, 255, 255), 1)
cv2.imwrite(o, a, [1, 88]); print(o, a.shape, f'düzey {k}x, {z:.2f} px/birim')
