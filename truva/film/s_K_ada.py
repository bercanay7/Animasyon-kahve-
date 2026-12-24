"""K02'nin iki tepeli adası: y_deniz levhasındaki adanın aynısı, on kat büyük ve saydam zeminli (arkasından gemi geçebilsin). python s_K_ada.py -> ../parca/sK_ada.png/.json (y_deniz birimi)"""
import json, time, numpy as np, cv2
import y_deniz as Y
from motor import KLASOR
f32 = np.float32; KAT = 10; X0, Y0, X1, Y1 = 420, 84, 702, 156
def yap():
    t = time.time(); T = Y.tuval(); O = np.zeros(((Y1-Y0)*KAT, (X1-X0)*KAT, 3), f32); p = 6
    for x in range(X0, X1, 94): b = min(X1, x+94); im = Y.pencere(T, x-p, Y0-p, b+p, Y1+p, KAT)[p*KAT:-p*KAT, p*KAT:-p*KAT]; O[:, (x-X0)*KAT:(b-X0)*KAT] = im
    ids = [i+1 for i, b in enumerate(T.B) if b['ad'] == 'ada' or (b['ad'].startswith('agac') and b['cokgen'][0][0] > 400)]; h, w = O.shape[:2]
    m = T.al((np.isin(T.E, ids)*255).astype(np.uint8), X0, Y0, h, w, KAT, 2).astype(f32)/255; m = cv2.GaussianBlur(m, (0, 0), .45*KAT); s = np.clip((m-.42)*KAT*.55+.5, 0, 1)      # dış çizgi kesiğin içinde kalsın
    q = np.dstack([O*255+.5, s*255+.5]).clip(0, 255).astype(np.uint8); cv2.imwrite(f'{KLASOR}/sK_ada.png', q, [cv2.IMWRITE_PNG_COMPRESSION, 7]); json.dump(dict(olcek=KAT, x0=X0, y0=Y0, mil=[561., 152.]), open(f'{KLASOR}/sK_ada.json', 'w')); print('sK_ada', q.shape, f'{time.time()-t:.0f} sn')
if __name__ == '__main__': yap()
