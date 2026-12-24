from s_F2_bak import *
from at import at, SOL, SAG, BIZ
kam = (1650, 2500, 1.7); K = levha('levha_zg').ciz(kam); at(K, kam, bakis=BIZ, t=3., bas=.001); F, E = K; isikla(K, 1., -.4, -.5, guc=.8, altin=.95, cam=.45); q = bitir(F, 3); q = cv2.resize(q, (1920, 1080))
for x in range(1100, 2250, 50):
    px = int((x-kam[0])*kam[2]+960); cv2.line(q, (px, 0), (px, 1080), (0, 200, 255) if x % 100 == 0 else (0, 90, 120), 1); x % 100 == 0 and cv2.putText(q, str(x), (px+3, 14), 0, .5, (0, 255, 255), 1)
for y in range(2200, 2850, 50):
    py = int((y-kam[1])*kam[2]+540); cv2.line(q, (0, py), (1920, py), (0, 200, 255) if y % 100 == 0 else (0, 90, 120), 1); y % 100 == 0 and cv2.putText(q, str(y), (3, py-3), 0, .5, (0, 255, 255), 1)
cv2.imwrite(O_+'at_izgara.jpg', q, [1, 88])
