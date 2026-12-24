"""yeni_G.mp4'ten şerit: python s_G_vser.py video cikti sutun genislik t0 t1 n (hikâye sn; video t=208.85'te başlar) [; t0 t1 n ...]"""
import sys, cv2, numpy as np
v = cv2.VideoCapture(sys.argv[1]); o, c, w = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); T = []; a = sys.argv[5:]; ts = [t for i in range(0, len(a), 3) for t in np.linspace(float(a[i]), float(a[i+1]), int(a[i+2]))]
for t in ts:
    v.set(cv2.CAP_PROP_POS_FRAMES, max(0, int(round((t-208.85)*30)))); ok, q = v.read()
    if not ok: continue
    q = cv2.resize(q, (w, w*9//16), interpolation=cv2.INTER_AREA if w < q.shape[1] else cv2.INTER_CUBIC); cv2.putText(q, f'{t:.2f}', (6, 14), 0, .42, (0, 0, 0), 3, cv2.LINE_AA); cv2.putText(q, f'{t:.2f}', (6, 14), 0, .42, (0, 255, 255), 1, cv2.LINE_AA); T.append(q)
while len(T) % c: T.append(np.zeros_like(T[0]))
cv2.imwrite(o, np.vstack([np.hstack(T[i:i+c]) for i in range(0, len(T), c)]), [1, 88])
