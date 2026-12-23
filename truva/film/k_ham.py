"""özgün baskıya (büyütülmemiş tarama) yakından bakar: python k_ham.py CIKTI sutun genislik [-g] x0,y0,x1,y1 ..."""
import sys, numpy as np, cv2
from motor import VERI
a = cv2.imread(f'{VERI}/tahta/156v.png'); A = [s for s in sys.argv[1:] if s != '-g']; g = '-g' in sys.argv; o, n, w = A[0], int(A[1]), int(A[2]); K = []
for s in A[3:]:
    x0, y0, x1, y1 = map(float, s.split(',')); z = w/(x1-x0); h = int(w*(y1-y0)/(x1-x0)); q = cv2.warpAffine(a, np.float32([[z, 0, (.5-x0)*z-.5], [0, z, (.5-y0)*z-.5]]), (w, h), flags=cv2.INTER_CUBIC, borderValue=(128, 128, 128))
    if g:
        st = next(v for v in (1, 2, 5, 10, 20, 50) if v*z >= 45)
        for v in range(int(np.ceil(x0/st))*st, int(x1)+1, st): X = int((v-x0)*z); cv2.line(q, (X, 0), (X, h), (255, 150, 0), 1); cv2.putText(q, str(v), (X+2, 11), 0, .4, (255, 255, 255), 3); cv2.putText(q, str(v), (X+2, 11), 0, .4, (0, 0, 220), 1)
        for v in range(int(np.ceil(y0/st))*st, int(y1)+1, st): Y = int((v-y0)*z); cv2.line(q, (0, Y), (w, Y), (255, 150, 0), 1); cv2.putText(q, str(v), (2, Y-3), 0, .4, (255, 255, 255), 3); cv2.putText(q, str(v), (2, Y-3), 0, .4, (0, 0, 220), 1)
    K.append(cv2.copyMakeBorder(q, 0, 6, 0, 6, cv2.BORDER_CONSTANT, value=(90, 0, 160)))
h = max(q.shape[0] for q in K); K = [cv2.copyMakeBorder(q, 0, h-q.shape[0], 0, 0, cv2.BORDER_CONSTANT, value=(90, 0, 160)) for q in K]
while len(K) % n: K.append(np.zeros_like(K[0]))
cv2.imwrite(o, np.vstack([np.hstack(K[i:i+n]) for i in range(0, len(K), n)]), [1, 90])
