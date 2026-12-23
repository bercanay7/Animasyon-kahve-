"""birkaç pencereyi yan yana: python k_coklu.py CIKTI sutun genislik tur  x0,y0,x1,y1  x0,y0,x1,y1 ..."""
import sys, numpy as np, cv2
cv2.setNumThreads(1)
from motor import VERI
T = f'{VERI}/tahta'
def kare(a, k, x0, y0, x1, y1, w, izgara=True):
    z = w/(x1-x0); h = int(w*(y1-y0)/(x1-x0)); M = np.array([[z/k, 0, -x0*z], [0, z/k, -y0*z]], np.float32); q = cv2.warpAffine(a, M, (w, h), flags=cv2.INTER_AREA if z < k else cv2.INTER_CUBIC, borderValue=(128, 128, 128)); q = cv2.cvtColor(q, cv2.COLOR_GRAY2BGR) if q.ndim == 2 else q
    if izgara:
        s = next(v for v in (1, 2, 5, 10, 20, 50, 100, 200) if v*z >= 55)
        for v in range(int(np.ceil(x0/s))*s, int(x1)+1, s): X = int((v-x0)*z); cv2.line(q, (X, 0), (X, h), (255, 140, 0), 1); cv2.putText(q, str(v), (X+2, 11), 0, .4, (255, 255, 255), 3); cv2.putText(q, str(v), (X+2, 11), 0, .4, (0, 0, 220), 1)
        for v in range(int(np.ceil(y0/s))*s, int(y1)+1, s): Y = int((v-y0)*z); cv2.line(q, (0, Y), (w, Y), (255, 140, 0), 1); cv2.putText(q, str(v), (2, Y-3), 0, .4, (255, 255, 255), 3); cv2.putText(q, str(v), (2, Y-3), 0, .4, (0, 0, 220), 1)
    return q
if __name__ == '__main__':
    o, n, w, t = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; iz = not t.endswith('-'); t = t.rstrip('-')
    a, k = dict(cizgi=lambda: (cv2.imread(f'{T}/156v_4x.png', 0), 4), mine=lambda: (cv2.imread(f'{T}/156v_mine.png'), 4), z=lambda: (cv2.imread(f'{T}/156v_z_mine.png'), 4), hz=lambda: (cv2.imread(f'{VERI}/hz_156v.jpg'), 2))[t]()
    K = [kare(a, k, *map(float, s.split(',')), w, iz) for s in sys.argv[5:]]; h = max(q.shape[0] for q in K); K = [cv2.copyMakeBorder(q, 0, h-q.shape[0]+6, 0, 6, cv2.BORDER_CONSTANT, value=(90, 0, 160)) for q in K]
    while len(K) % n: K.append(np.zeros_like(K[0]))
    q = np.vstack([np.hstack(K[i:i+n]) for i in range(0, len(K), n)]); cv2.imwrite(o, q, [1, 88]); print(o, q.shape)
