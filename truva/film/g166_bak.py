"""166r için bakış aracı: python g166_bak.py x0 y0 x1 y1 cikti.jpg [genislik] [kaynak: cizgi|mine|hz|z|a] [izgara 0/1] [bolge 0/1]"""
import sys, json, os, numpy as np, cv2
cv2.setNumThreads(1)
V = '/tmp/claude-0/s/168265060195/scratchpad/truva'; f32 = np.float32
KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
KAY = dict(cizgi=(f'{V}/tahta/166r_4x.png', 4), ham=(f'{V}/tahta/166r.png', 1), mine=(f'{V}/tahta/166r_mine.png', 4), hz=(f'{V}/hz_166r.jpg', 2), z=(f'{V}/tahta/166r_z_mine.png', 4), a=(f'{V}/tahta/166r_a_mine.png', 4), hzz=(f'{V}/hz_166r_z.jpg', 2), hza=(f'{V}/hz_166r_a.jpg', 2))
def bak(x0, y0, x1, y1, o, w=1500, kay='cizgi', izgara=1, bolge=0, ad='166r'):
    p, k = KAY[kay] if kay in KAY else (kay, 4); I = cv2.imread(p); H, W = I.shape[0]/k, I.shape[1]/k; x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1); z = w/(x1-x0)
    a = I[int(y0*k):int(y1*k), int(x0*k):int(x1*k)]; a = cv2.resize(a, (w, int(w*(y1-y0)/(x1-x0))), interpolation=cv2.INTER_AREA if z < k else cv2.INTER_CUBIC)
    if bolge:
        for b in json.load(open(f'{KOK}/boya/{ad}.json')):
            P = ((np.array(b['cokgen'], f32)-(x0, y0))*z).astype(np.int32)
            if P[:, 0].max() < 0 or P[:, 1].max() < 0 or P[:, 0].min() > a.shape[1] or P[:, 1].min() > a.shape[0]: continue
            c = tuple(int(v) for v in np.random.default_rng(sum(map(ord, b['ad']))).integers(0, 200, 3)); cv2.polylines(a, [P], True, c, 2, cv2.LINE_AA); q = P.mean(0).astype(int); cv2.putText(a, b['ad'], (int(q[0])-20, int(q[1])), 0, .45, (255, 255, 255), 3); cv2.putText(a, b['ad'], (int(q[0])-20, int(q[1])), 0, .45, (0, 0, 255), 1)
    if izgara:
        s = next(q for q in (2, 5, 10, 20, 50, 100, 200) if q*z >= 55)
        for v in range(int(x0//s+1)*s, int(np.ceil(x1)), s): X = int((v-x0)*z); cv2.line(a, (X, 0), (X, a.shape[0]), (255, 150, 0) if v % (5*s) else (0, 0, 255), 1); cv2.putText(a, str(v), (X+2, 13), 0, .48, (255, 255, 255), 3); cv2.putText(a, str(v), (X+2, 13), 0, .48, (0, 0, 220), 1)
        for v in range(int(y0//s+1)*s, int(np.ceil(y1)), s): Y = int((v-y0)*z); cv2.line(a, (0, Y), (w, Y), (255, 150, 0) if v % (5*s) else (0, 0, 255), 1); cv2.putText(a, str(v), (2, Y-2), 0, .48, (255, 255, 255), 3); cv2.putText(a, str(v), (2, Y-2), 0, .48, (0, 0, 220), 1)
    cv2.imwrite(o, a, [1, 88]); print(o, a.shape, f'{z:.2f} px/birim')
if __name__ == '__main__':
    A = sys.argv[1:]; bak(*map(float, A[:4]), A[4], int(A[5]) if len(A) > 5 else 1500, A[6] if len(A) > 6 else 'cizgi', int(A[7]) if len(A) > 7 else 1, int(A[8]) if len(A) > 8 else 0)
