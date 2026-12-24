"""156v bölgelerini çizgi üstünde gösterir: python k_goster.py X0 Y0 X1 Y1 CIKTI [genislik] [ad 0/1]  (yalnız o pencerede havza ayrımı: hızlı)"""
import sys, json, numpy as np, cv2, os
cv2.setNumThreads(1)
from motor import VERI
from boya import etiketle, bolge, cizgi4
def renk(i): r = np.random.default_rng(i*7+3).integers(70, 255, 3); return r
def goster(x0, y0, x1, y1, o, w=1500, ad=True, izgara=True):
    p = 30; L = cizgi4('156v'); H, W = L.shape[0]//4, L.shape[1]//4; X0, Y0, X1, Y1 = int(max(0, x0-p)), int(max(0, y0-p)), int(min(W, x1+p)), int(min(H, y1+p)); B = bolge('156v'); Bk = [dict(b, cokgen=[[x-X0, y-Y0] for x, y in b['cokgen']]) for b in B]
    E = etiketle('156v', Bk, L[Y0*4:Y1*4, X0*4:X1*4]); z = w/(x1-x0); h = int(w*(y1-y0)/(x1-x0)); E = E[int((y0-Y0)*2):int((y1-Y0)*2), int((x0-X0)*2):int((x1-X0)*2)]; a = cv2.cvtColor(cv2.resize(L[int(y0*4):int(y1*4), int(x0*4):int(x1*4)], (w, h), interpolation=cv2.INTER_AREA if z < 4 else cv2.INTER_CUBIC), cv2.COLOR_GRAY2BGR)
    e = cv2.resize(E.astype(np.int16), (w, h), interpolation=cv2.INTER_NEAREST); T = np.array([(255, 255, 255)]+[renk(i) for i in range(len(B))], np.float32)[e]; a = (a*(.35+.65*T/255)).astype(np.uint8); kn = cv2.morphologyEx(e, cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)) > 0; a[kn] = (0, 0, 255)
    if ad:
        for i, b in enumerate(B):
            m = e == i+1
            if m.sum() > 250: ys, xs = np.where(m); j = np.argmin((xs-xs.mean())**2+(ys-ys.mean())**2); q = (int(xs[j])-20, int(ys[j])); cv2.putText(a, b['ad'], q, 0, .45, (0, 0, 0), 3); cv2.putText(a, b['ad'], q, 0, .45, (0, 255, 255), 1)
    if izgara:
        s = next(v for v in (5, 10, 20, 50, 100, 200) if v*z >= 80)
        for v in range(int(x0//s+1)*s, int(x1)+1, s): X = int((v-x0)*z); cv2.line(a, (X, 0), (X, h), (255, 140, 0), 1); cv2.putText(a, str(v), (X+2, 12), 0, .45, (255, 255, 255), 3); cv2.putText(a, str(v), (X+2, 12), 0, .45, (0, 0, 220), 1)
        for v in range(int(y0//s+1)*s, int(y1)+1, s): Y = int((v-y0)*z); cv2.line(a, (0, Y), (w, Y), (255, 140, 0), 1); cv2.putText(a, str(v), (2, Y-3), 0, .45, (255, 255, 255), 3); cv2.putText(a, str(v), (2, Y-3), 0, .45, (0, 0, 220), 1)
    cv2.imwrite(o, a, [1, 88]); print(o, a.shape)
if __name__ == '__main__': goster(*map(float, sys.argv[1:5]), sys.argv[5], int(sys.argv[6]) if len(sys.argv) > 6 else 1500, sys.argv[7] != '0' if len(sys.argv) > 7 else True)
