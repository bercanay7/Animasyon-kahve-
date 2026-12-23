"""Izgaralı yakın bakış: python masal_son_bak.py KAYNAK X0 Y0 X1 Y1 CIKTI.jpg EN [adim]"""
import sys, cv2, numpy as np
cv2.setNumThreads(1)
f, x0, y0, x1, y1, o, en = sys.argv[1], *map(int, sys.argv[2:6]), sys.argv[6], int(sys.argv[7]); ad = int(sys.argv[8]) if len(sys.argv) > 8 else 100
im = cv2.imread(f); H, W = im.shape[:2]; x1 = W if x1 <= 0 else min(x1, W); y1 = H if y1 <= 0 else min(y1, H); c = im[y0:y1, x0:x1]; k = en/c.shape[1]; c = cv2.resize(c, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
for v in range((x0//ad+1)*ad, x1, ad): X = int((v-x0)*k); cv2.line(c, (X, 0), (X, c.shape[0]), (60, 60, 230) if v % (ad*5) == 0 else (220, 160, 90), 1); cv2.putText(c, str(v), (X+2, 12), 0, .42, (0, 0, 220), 1, cv2.LINE_AA); cv2.putText(c, str(v), (X+2, c.shape[0]//2), 0, .42, (0, 0, 220), 1, cv2.LINE_AA)
for v in range((y0//ad+1)*ad, y1, ad): Y = int((v-y0)*k); cv2.line(c, (0, Y), (c.shape[1], Y), (60, 60, 230) if v % (ad*5) == 0 else (220, 160, 90), 1); cv2.putText(c, str(v), (2, Y-3), 0, .42, (0, 0, 220), 1, cv2.LINE_AA); cv2.putText(c, str(v), (c.shape[1]//2, Y-3), 0, .42, (0, 0, 220), 1, cv2.LINE_AA)
cv2.imwrite(o, c, [1, 88]); print(W, H, c.shape)
