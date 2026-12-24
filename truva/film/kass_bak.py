"""164v icin izgarali bakis: python kass_bak.py KAYNAK x0 y0 x1 y1 CIKTI [genislik] [izgara 0/1]
KAYNAK: cizgi (4x cizgi resmi) | mine (4x boyanmis) | hz (2x hizli) | gorsel yolu"""
import sys, numpy as np, cv2
cv2.setNumThreads(1)
V = '/tmp/claude-0/s/168265060195/scratchpad/truva'
def oku(k):
    if k == 'cizgi': return cv2.cvtColor(cv2.imread(f'{V}/tahta/164v_4x.png', 0), cv2.COLOR_GRAY2BGR), 4
    if k == 'mine': return cv2.imread(f'{V}/tahta/164v_mine.png'), 4
    if k == 'zmine': return cv2.imread(f'{V}/tahta/164v_z_mine.png'), 4
    if k == 'hz': return cv2.imread(f'{V}/hz_164v.jpg'), 2
    if k == 'hzz': return cv2.imread(f'{V}/hz_164v_z.jpg'), 2
    if k == 'ham': return cv2.imread(f'{V}/tahta/164v.png'), 1
    a = cv2.imread(k); return a, a.shape[1]/1055
def bak(k, x0, y0, x1, y1, o, w=1500, g=True, a=None):
    A, s = oku(k) if a is None else a; z = w/(x1-x0); q = A[int(max(0,y0)*s):int(y1*s), int(max(0,x0)*s):int(x1*s)]; h = int(round(w*(y1-y0)/(x1-x0))); q = cv2.resize(q, (w, h), interpolation=cv2.INTER_AREA if z < s else cv2.INTER_CUBIC)
    if g:
        d = next(t for t in (5, 10, 20, 50, 100, 200, 500) if t*z >= 55)
        for v in range(int(np.ceil(x0/d))*d, int(x1)+1, d): X = int((v-x0)*z); cv2.line(q, (X, 0), (X, h), (255, 150, 0), 1); cv2.putText(q, str(v), (X+2, 12), 0, .42, (255, 255, 255), 3); cv2.putText(q, str(v), (X+2, 12), 0, .42, (0, 0, 220), 1)
        for v in range(int(np.ceil(y0/d))*d, int(y1)+1, d): Y = int((v-y0)*z); cv2.line(q, (0, Y), (w, Y), (255, 150, 0), 1); cv2.putText(q, str(v), (2, Y-2), 0, .42, (255, 255, 255), 3); cv2.putText(q, str(v), (2, Y-2), 0, .42, (0, 0, 220), 1)
    cv2.imwrite(o, q, [1, 90]); print(o, q.shape, round(z, 2))
if __name__ == '__main__':
    a = sys.argv; bak(a[1], *map(float, a[2:6]), a[6], int(a[7]) if len(a) > 7 else 1500, a[8] != '0' if len(a) > 8 else True)
