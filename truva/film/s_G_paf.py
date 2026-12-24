"""tam boy karelerden pafta: BOY=1080 python s_G_paf.py cikti sutun genislik t.. (hikâye sn); kareler t2/k_T.jpg olarak da kalır"""
import sys, cv2, time, numpy as np
import s_G as G
o, c, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); T = []
for v in sys.argv[4:]:
    t0 = time.time(); k = G.kare(float(v)); print(v, round(time.time()-t0, 2), flush=True); cv2.imwrite(f'/tmp/claude-0/s/168265060195/scratchpad/truva/sahne_G/t2/k_{v}.jpg', k, [1, 93]); q = cv2.resize(k, (w, w*9//16), interpolation=cv2.INTER_AREA); T.append(q)
while len(T) % c: T.append(np.zeros_like(T[0]))
cv2.imwrite(o, np.vstack([np.hstack(T[i:i+c]) for i in range(0, len(T), c)]), [1, 90])
