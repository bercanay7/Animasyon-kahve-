"""Parçaya kendi dünya birimi ızgarasıyla yakından bakar (yüz tarifi çıkarmak için): python s_E_bak.py CIKTI.jpg boy sutun AD[:x0,y0,x1,y1] ..."""
import sys, json, cv2, numpy as np
from motor import KLASOR
def bak(ad, b, izgara=True, zemin=(70, 60, 60)):
    ad, _, k = ad.partition(':'); im = cv2.imread(f'{KLASOR}/{ad}.png', -1).astype(np.float32); j = json.load(open(f'{KLASOR}/{ad}.json')); o = j['olcek']; a = im[..., 3:]/255; im = im[..., :3]*a+np.array(zemin, np.float32)*(1-a)
    X0, Y0, X1, Y1 = map(float, k.split(',')) if k else (j['x0'], j['y0'], j['x0']+im.shape[1]/o, j['y0']+im.shape[0]/o); z = min(b/(X1-X0), b/(Y1-Y0)); M = np.float32([[z/o, 0, (j['x0']-X0)*z], [0, z/o, (j['y0']-Y0)*z]]); q = cv2.warpAffine(im, M, (int((X1-X0)*z), int((Y1-Y0)*z)), flags=cv2.INTER_AREA if z < o else cv2.INTER_CUBIC, borderValue=zemin); q = np.clip(q, 0, 255).astype(np.uint8)
    if izgara:
        s = next(v for v in (1, 2, 5, 10, 20, 50, 100, 200) if v*z >= 46)
        for v in range(int(X0//s+1)*s, int(X1)+1, s): x = int((v-X0)*z); cv2.line(q, (x, 0), (x, q.shape[0]), (0, 220, 255) if v % (5*s) == 0 else (0, 130, 170), 1); cv2.putText(q, str(v), (x+2, 11), 0, .36, (0, 0, 0), 2); cv2.putText(q, str(v), (x+2, 11), 0, .36, (0, 255, 255), 1)
        for v in range(int(Y0//s+1)*s, int(Y1)+1, s): y = int((v-Y0)*z); cv2.line(q, (0, y), (q.shape[1], y), (0, 220, 255) if v % (5*s) == 0 else (0, 130, 170), 1); cv2.putText(q, str(v), (2, y-2), 0, .36, (0, 0, 0), 2); cv2.putText(q, str(v), (2, y-2), 0, .36, (0, 255, 255), 1)
    r = np.zeros((b, b, 3), np.uint8); r[:q.shape[0], :q.shape[1]] = q[:b, :b]; cv2.putText(r, ad, (8, b-10), 0, .6, (0, 0, 0), 4); cv2.putText(r, ad, (8, b-10), 0, .6, (255, 255, 255), 1); return r
if __name__ == '__main__':
    o, b, s = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); L = [bak(a.lstrip('!'), b, not a.startswith('!')) for a in sys.argv[4:]]
    while len(L) % s: L.append(np.zeros_like(L[0]))
    cv2.imwrite(o, np.vstack([np.hstack(L[i:i+s]) for i in range(0, len(L), s)]), [1, 90])
