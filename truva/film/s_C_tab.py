"""parça tabakası: python s_C_tab.py CIKTI BOY(px) AD AD ...   parçaları aynı boya getirip mor zeminde dizer, altına ad ve gerçek boyunu (dünya birimi) yazar"""
import sys, cv2, numpy as np, json, os
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'parca'); o, b = sys.argv[1], int(sys.argv[2]); T = []
for ad in sys.argv[3:]:
    im = cv2.imread(f'{K}/{ad}.png', cv2.IMREAD_UNCHANGED); j = json.load(open(f'{K}/{ad}.json')); k = b/im.shape[0]; k = min(k, 1.6*b/im.shape[1]); im = im.astype(np.float32); im[..., :3] *= im[..., 3:]/255; im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); z = np.zeros((b+30, max(im.shape[1], 90)+10, 3), np.float32)+(70, 40, 70); a = im[..., 3:]/255; h, w = im.shape[:2]; z[:h, 5:5+w] = z[:h, 5:5+w]*(1-a)+im[..., :3]; z = z.astype(np.uint8).copy(); cv2.putText(z, ad[:18], (2, b+12), 0, .38, (255, 255, 255), 1, cv2.LINE_AA); cv2.putText(z, f"{im.shape[0]/k/j.get('olcek',1):.0f}b", (2, b+26), 0, .38, (120, 255, 255), 1, cv2.LINE_AA); T.append(z)
R, r, w = [], [], 0
for z in T:
    if w+z.shape[1] > 1900 and r: R.append(r); r, w = [], 0
    r.append(z); w += z.shape[1]
R.append(r); M = max(sum(z.shape[1] for z in r) for r in R); S = [np.hstack(r+[np.zeros((b+30, M-sum(z.shape[1] for z in r), 3), np.uint8)]) for r in R]; cv2.imwrite(o, np.vstack(S), [1, 88]); print(o, M)
