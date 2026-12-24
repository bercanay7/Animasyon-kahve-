"""etiket örtüsü: python kass_ortu.py X0 Y0 X1 Y1 CIKTI [genislik] [fig]  (fig: renk figure göre)"""
import sys, numpy as np, cv2
import kass_boya as K
x0, y0, x1, y1 = map(int, sys.argv[1:5]); w = int(sys.argv[6]) if len(sys.argv) > 6 else 1400; fg = len(sys.argv) > 7
L, E, B = K.cizgi(), K.etiket(), K.bolgeler(); z = w/(x1-x0); h = int((y1-y0)*z)
a = cv2.cvtColor(cv2.resize(L[y0*4:y1*4, x0*4:x1*4], (w, h), interpolation=cv2.INTER_AREA if z < 4 else cv2.INTER_CUBIC), cv2.COLOR_GRAY2BGR).astype(np.float32)
e = cv2.resize(E[y0*2:y1*2, x0*2:x1*2], (w, h), interpolation=cv2.INTER_NEAREST); r = np.random.default_rng(5); RN = r.integers(90, 255, (len(B)+1, 3)).astype(np.float32); RN[0] = 255
if fg: F = sorted({b['figur'] or '' for b in B}); ix = {f: r.integers(80, 255, 3) for f in F}; ix[''] = np.array([255, 255, 255]); RN = np.array([(255, 255, 255)]+[ix[b['figur'] or ''] for b in B], np.float32); e2 = np.array([0]+[F.index(b['figur'] or '')+1 for b in B])[e]
else: e2 = e
a = a*(.30+.70*RN[e]/255); k = cv2.morphologyEx(e2.astype(np.int16), cv2.MORPH_GRADIENT, np.ones((2, 2), np.uint8)) > 0; a[k] = (0, 0, 255); a = np.ascontiguousarray(np.clip(a, 0, 255).astype(np.uint8))
for i, b in enumerate(B):
    m = e == i+1
    if m.sum() > 500: ys, xs = np.where(m); cv2.putText(a, b['ad'], (int(np.median(xs))-24, int(np.median(ys))), 0, .42, (255, 255, 255), 3); cv2.putText(a, b['ad'], (int(np.median(xs))-24, int(np.median(ys))), 0, .42, (160, 0, 0), 1)
d = next(t for t in (5, 10, 20, 50, 100) if t*z >= 60)
for v in range((x0//d+1)*d, x1, d): X = int((v-x0)*z); cv2.line(a, (X, 0), (X, 8), (0, 0, 0), 1); cv2.putText(a, str(v), (X+2, 12), 0, .42, (0, 0, 220), 1); cv2.line(a, (X, 14), (X, h), (190, 190, 190), 1)
for v in range((y0//d+1)*d, y1, d): Y = int((v-y0)*z); cv2.putText(a, str(v), (2, Y-2), 0, .42, (0, 0, 220), 1); cv2.line(a, (0, Y), (w, Y), (190, 190, 190), 1)
cv2.imwrite(sys.argv[5], np.clip(a, 0, 255).astype(np.uint8), [1, 88]); print(sys.argv[5], a.shape)
