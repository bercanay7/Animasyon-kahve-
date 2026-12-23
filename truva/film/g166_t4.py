import sys
from g166_levha import *
from g166_ciz import *
from g166_yuz import YUZ
L4 = cv2.imread(f'{V}/g166/L4.png', 0); B = bolgeler(); E = np.load(f'{V}/g166/E2.npy').astype(np.int32); ad = {b['ad']: i+1 for i, b in enumerate(B)}
def yuz_hazirla(L, e, k, kok, adlar, incelt=.5):
    t = Tuval(L, k, kok)
    for n in adlar:
        if n not in ad: continue
        m = (e == ad[n]).astype(np.uint8)
        if m.sum() < 50: continue
        r = max(1, int(k*incelt)); m = cv2.erode(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1,)*2)); q = G((m*255).astype(f32), .14*k)/255; L[:] = (L*(1-q)+255*q).astype(np.uint8); yuz_ciz(t, YUZ[n])
def kirp2(x0, y0, x1, y1, k):
    L = cv2.resize(L4[y0*4:y1*4, x0*4:x1*4], ((x1-x0)*k, (y1-y0)*k), interpolation=cv2.INTER_CUBIC); d = cv2.GaussianBlur(1-L.astype(f32)/255, (0, 0), k/8.); L = 255-(ss(d, .36, .64)*255).astype(np.uint8); e = buyut_etiket(E[y0*2:y1*2, x0*2:x1*2], *L.shape); yuz_hazirla(L, e, k, (x0, y0), YUZ); return tozla(ressam(L, e, [dict(b, yuz=YUZ[b['ad']]) if b['ad'] in YUZ else b for b in B], k, (x0, y0)), k, (x0, y0))
if __name__ == '__main__':
    x0, y0, x1, y1, k = map(int, sys.argv[1:6]); t = time.time(); O = kirp2(x0, y0, x1, y1, k); print(O.shape, time.time()-t); cv2.imwrite(sys.argv[6], np.clip(O*255, 0, 255).astype(np.uint8), [1, 92])
