import sys, cv2, time
import s_G as G
for v in sys.argv[2:]: t0 = time.time(); k = G.kare(float(v)); print(v, round(time.time()-t0, 2), flush=True); t0 = time.time(); G.kare(float(v)+1/30); print('  ikinci', round(time.time()-t0, 2), flush=True); cv2.imwrite(f'{sys.argv[1]}_{v}.jpg', k, [1, 92])
