"""kesik tabakası: python g166_tab.py cikti.jpg yukseklik zemin(mor|yesil|gri) AD AD ..."""
import sys, os, cv2, numpy as np
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'parca'); o, h, z = sys.argv[1], int(sys.argv[2]), sys.argv[3]; Z = dict(mor=(200, 40, 170), yesil=(60, 200, 90), gri=(120, 120, 120), koyu=(30, 45, 25))[z]; T = []
for a in sys.argv[4:]:
    i = cv2.imread(f'{P}/{a}.png', -1).astype(np.float32); f = h/i.shape[0]; i = np.dstack([i[..., :3]*(i[..., 3:]/255), i[..., 3:]]); i = cv2.resize(i, None, fx=f, fy=f, interpolation=cv2.INTER_AREA if f < 1 else cv2.INTER_CUBIC); al = i[..., 3:]/255; q = i[..., :3]+np.array(Z, np.float32)*(1-al); q = cv2.copyMakeBorder(q, 6, 6, 6, 6, cv2.BORDER_CONSTANT, value=Z); T.append(q)
cv2.imwrite(o, np.clip(np.hstack(T), 0, 255).astype(np.uint8), [1, 91]); print(o, np.hstack(T).shape)
