"""Eldeki önizlemelerden numaralı tabaka: python masal_son_tabaka.py CIKTI.jpg SUTUN EN dosya..."""
import sys, os, cv2, numpy as np
cv2.setNumThreads(1)
o, n, en = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); T = []
for f in sys.argv[4:]:
    im = cv2.imread(f)
    if im is None: continue
    b = int(en*1.32); k = min(en/im.shape[1], b/im.shape[0]); im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); c = np.full((b, en, 3), 40, np.uint8); c[:im.shape[0], :im.shape[1]] = im; s = os.path.basename(f)[:-4]; cv2.rectangle(c, (0, 0), (12*len(s)+8, 22), (0, 0, 0), -1); cv2.putText(c, s, (4, 17), 0, .55, (80, 255, 255), 1, cv2.LINE_AA); T.append(c)
while len(T) % n: T.append(np.full_like(T[0], 40))
cv2.imwrite(o, np.vstack([np.hstack(T[i:i+n]) for i in range(0, len(T), n)]), [1, 85]); print(len(T), o)
