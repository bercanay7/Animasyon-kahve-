from g166_levha import *
from g166_ciz import *
L4 = cv2.imread(f'{V}/g166/L4.png', 0); B = bolgeler(); E = np.load(f'{V}/g166/E2.npy').astype(np.int32); ad = {b['ad']: i+1 for i, b in enumerate(B)}
def bas(x0, y0, x1, y1, k, Y, yuzad, silpay=0., ek=None):
    """bir başı k ölçeğinde boyar, yüzü yeniden çizer"""
    L = cv2.resize(L4[y0*4:y1*4, x0*4:x1*4], ((x1-x0)*k, (y1-y0)*k), interpolation=cv2.INTER_CUBIC); d = cv2.GaussianBlur(1-L.astype(f32)/255, (0, 0), k/7.); L = 255-(ss(d, .34, .66)*255).astype(np.uint8); e = buyut_etiket(E[y0*2:y1*2, x0*2:x1*2], *L.shape); t = Tuval(L, k, (x0, y0)); m = (e == ad[yuzad]).astype(np.uint8); r = int(k*Y.get('ic', .55)); m = cv2.erode(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1,)*2)); m = G((m*255).astype(f32), .12*k)/255; L[:] = (L*(1-m)+255*m).astype(np.uint8); yuz_ciz(t, Y); B2 = [dict(b, yuz=Y) if b['ad'] == yuzad else b for b in B]
    if ek: ek(t)
    return tozla(ressam(L, e, B2, k, (x0, y0)), k, (x0, y0))
if __name__ == '__main__':
    t = time.time(); O = bas(638, 925, 702, 990, 16, dict(x=670.4, y=953.6, en=9.6, boy=13.4, yon=1, egik=0, bakis=(-.2, .1)), 'genc_yuz'); print(O.shape, time.time()-t); cv2.imwrite(f'{V}/g166/y1.jpg', np.clip(O*255, 0, 255).astype(np.uint8), [1, 92])
