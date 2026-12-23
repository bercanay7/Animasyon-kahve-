"""tek kırpımı 4x/8x boyar: python g166_kirp.py x0 y0 x1 y1 k cikti.jpg [genislik]"""
import sys
from g166_levha import *
def kirp(x0, y0, x1, y1, k=4, E=None, L4=None, B=None, pay=12):
    L4 = cizgi4() if L4 is None else L4; B = B or bolgeler(); E = np.load(f'{V}/g166/E2.npy').astype(np.int32) if E is None else E; H, W = L4.shape[0]//4, L4.shape[1]//4; X0, Y0, X1, Y1 = max(0, x0-pay), max(0, y0-pay), min(W, x1+pay), min(H, y1+pay)
    L = L4[Y0*4:Y1*4, X0*4:X1*4]; e = E[Y0*2:Y1*2, X0*2:X1*2]; h, w = (Y1-Y0)*k, (X1-X0)*k; L = L if k == 4 else cv2.resize(L, (w, h), interpolation=cv2.INTER_CUBIC); O = ressam(L, buyut_etiket(e, h, w), B, k, (X0, Y0)); O = tozla(O, k, (X0, Y0)); return O[(y0-Y0)*k:(y1-Y0)*k, (x0-X0)*k:(x1-X0)*k]
if __name__ == '__main__':
    x0, y0, x1, y1, k = map(int, sys.argv[1:6]); t = time.time(); O = kirp(x0, y0, x1, y1, k); g = int(sys.argv[7]) if len(sys.argv) > 7 else O.shape[1]; O = np.clip(O*255+.5, 0, 255).astype(np.uint8); O = cv2.resize(O, (g, int(O.shape[0]*g/O.shape[1])), interpolation=cv2.INTER_AREA) if g != O.shape[1] else O; cv2.imwrite(sys.argv[6], O, [1, 92]); print(O.shape, f'{time.time()-t:.1f}')
