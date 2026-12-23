"""alev ve ay hareketinde zıplama ölçer (540p): python g166_hareket.py alev|ay [kare]  -> kareler arası fark, alevde ayrıca VERI/g166/hareket.jpg"""
import os, sys; os.environ['BOY'] = '540'
import cv2, time, numpy as np, ates, ay
from motor import levha, VERI
ne = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 45; kam = ay.sigdir((225, 400, 6.) if ne == 'alev' else (1040, 60, 2.2)); L = levha('166r_z').ciz(kam)
def f(t):
    K = (L[0].copy(), L[1].copy())
    if ne == 'alev': ates.alev(K, kam, 'g_alev_1', t)
    else: ay.yildiz(K, kam, t); ay.ay(K, kam, t=t); ay.yol(K, kam, t)
    return K[0]
T = time.time(); o = None; D = []
for i in range(n):
    F = f(i/30.)
    if o is not None: D.append(float(np.abs(F-o).mean()))
    o = F
D = np.array(D); print(ne, f'ortanca {np.median(D):.5f} en çok {D.max():.5f} oran {D.max()/np.median(D):.1f} kare {int(D.argmax())}', f'{(time.time()-T)/n:.2f} sn/kare')
if ne == 'alev': S = [cv2.resize(np.clip(f(1.+i*.12)*255, 0, 255).astype(np.uint8)[40:520, 200:800], (480, 384), interpolation=cv2.INTER_AREA) for i in range(8)]; cv2.imwrite(f'{VERI}/g166/hareket.jpg', np.vstack([np.hstack(S[:4]), np.hstack(S[4:])]), [1, 91])
