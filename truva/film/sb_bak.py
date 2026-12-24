"""Baskıya ızgarayla bakar (küçük görüntü): python sb_bak.py AD x0 y0 x1 y1 CIK.jpg [gen] [ortu 0/1]"""
import sys, cv2, numpy as np
from boya import cizgi4, bolge, etiketle, RENK
from motor import VERI
ad = sys.argv[1]; x0, y0, x1, y1 = map(float, sys.argv[2:6]); cik = f'{VERI}/sb/'+sys.argv[6]; w = int(sys.argv[7]) if len(sys.argv) > 7 else 1400; adim = int(sys.argv[8]) if len(sys.argv) > 8 else 0
L = cizgi4(ad); z = w/(x1-x0); a = cv2.resize(L[int(y0*4):int(y1*4), int(x0*4):int(x1*4)], (w, int(w*(y1-y0)/(x1-x0))), interpolation=cv2.INTER_AREA if z < 4 else cv2.INTER_CUBIC); a = cv2.cvtColor(a, cv2.COLOR_GRAY2BGR)
s = adim or next(q for q in (5, 10, 20, 50, 100, 200) if q*z >= 90)
for v in range(int(x0//s+1)*s, int(x1), s): X = int((v-x0)*z); cv2.line(a, (X, 0), (X, a.shape[0]), (255, 140, 0), 1); cv2.putText(a, str(v), (X+2, 14), 0, .5, (0, 0, 255), 1, cv2.LINE_AA)
for v in range(int(y0//s+1)*s, int(y1), s): Y = int((v-y0)*z); cv2.line(a, (0, Y), (w, Y), (255, 140, 0), 1); cv2.putText(a, str(v), (2, Y-3), 0, .5, (0, 0, 255), 1, cv2.LINE_AA)
cv2.imwrite(cik, a, [1, 88]); print(cik, a.shape, f'{z:.2f} px/birim')
