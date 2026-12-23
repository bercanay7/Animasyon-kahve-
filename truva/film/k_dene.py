"""k_mine ile yalnız bir pencereyi boyar, bakmak için: python k_dene.py CIKTI genislik x0,y0,x1,y1 [x0,y0,x1,y1 ...] [-z temiz]  (izgara için sonuna -g)"""
import sys, json, numpy as np, cv2, os
cv2.setNumThreads(1)
from k_mine import Boya
from boya import cizgi4, bolge
from k_coklu import kare
KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
if __name__ == '__main__':
    A = [a for a in sys.argv[1:] if not a.startswith('-')]; o, w = A[0], int(A[1]); g = '-g' in sys.argv
    if '-z' in sys.argv: from k_temiz import temiz_boya; b = temiz_boya()
    else: from k_rotus import cizgi; b = Boya(cizgi(), bolge('156v'))
    K = []
    for s in A[2:]:
        x0, y0, x1, y1 = map(float, s.split(',')); q = (b.pencere(x0, y0, x1, y1)*255).astype(np.uint8); z = w/(x1-x0); q = cv2.resize(q, (w, int(w*(y1-y0)/(x1-x0))), interpolation=cv2.INTER_AREA if z < 4 else cv2.INTER_CUBIC)
        if g:
            st = next(v for v in (5, 10, 20, 50, 100, 200) if v*z >= 60)
            for v in range(int(np.ceil(x0/st))*st, int(x1)+1, st): X = int((v-x0)*z); cv2.line(q, (X, 0), (X, q.shape[0]), (0, 200, 255), 1); cv2.putText(q, str(v), (X+2, 11), 0, .4, (0, 0, 0), 3); cv2.putText(q, str(v), (X+2, 11), 0, .4, (0, 255, 255), 1)
            for v in range(int(np.ceil(y0/st))*st, int(y1)+1, st): Y = int((v-y0)*z); cv2.line(q, (0, Y), (w, Y), (0, 200, 255), 1); cv2.putText(q, str(v), (2, Y-3), 0, .4, (0, 0, 0), 3); cv2.putText(q, str(v), (2, Y-3), 0, .4, (0, 255, 255), 1)
        K.append(q)
    h = max(q.shape[0] for q in K); K = [cv2.copyMakeBorder(q, 0, h-q.shape[0], 0, 6, cv2.BORDER_CONSTANT, value=(90, 0, 160)) for q in K]; n = 1 if len(K) == 1 else 2
    while len(K) % n: K.append(np.zeros_like(K[0]))
    q = np.vstack([np.hstack(K[i:i+n]) for i in range(0, len(K), n)]); cv2.imwrite(o, q, [1, 90]); print(o, q.shape)
