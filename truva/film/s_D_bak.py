"""D için bakma aracı: python s_D_bak.py CIKTI.jpg levha x y z [levha2 x y z ...]  (yan yana, ızgarasız) | --izgara N"""
import os, sys
os.environ.setdefault('BOY', '720')
from motor import *
def izgara(F, kam, n):
    X, Y, z = kam; q = z*S
    for gx in range(int((X-W/2/q)//n)*n, int(X+W/2/q)+n, n):
        x = int((gx-X)*q+W/2); cv2.line(F, (x, 0), (x, H), (0, 255, 255), 1); cv2.putText(F, str(gx), (x+2, 12), 0, .42, (0, 255, 0), 1, cv2.LINE_AA)
    for gy in range(int((Y-H/2/q)//n)*n, int(Y+H/2/q)+n, n):
        y = int((gy-Y)*q+H/2); cv2.line(F, (0, y), (W, y), (0, 255, 255), 1); cv2.putText(F, str(gy), (2, y-2), 0, .42, (0, 255, 0), 1, cv2.LINE_AA)
    return F
if __name__ == '__main__':
    A = sys.argv[1:]; n = 0
    if '--izgara' in A: i = A.index('--izgara'); n = int(A[i+1]); A = A[:i]+A[i+2:]
    T = []
    for i in range(1, len(A), 4):
        kam = tuple(float(v) for v in A[i+1:i+4]); F = np.clip(levha(A[i]).ciz(kam)[0]*255, 0, 255).astype(np.uint8); T.append(izgara(F, kam, n) if n else F)
    cv2.imwrite(A[0], np.vstack(T), [1, 90])
