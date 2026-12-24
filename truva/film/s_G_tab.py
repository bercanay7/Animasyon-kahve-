"""parçaları mor zeminde yan yana gösterir: python s_G_tab.py cikti.jpg kolon hucre ad1 ad2 .."""
import sys, numpy as np, cv2, os
K='../parca/'
o, n, h = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); T=[]
for ad in sys.argv[4:]:
    im = cv2.imread(K+ad+'.png', -1)
    if im is None: print('yok', ad); continue
    a = im[...,3:].astype(np.float32)/255; bg = np.zeros_like(im[...,:3], np.float32)+np.array((90,50,80) if not ad.startswith('m_') else (40,16,10), np.float32); q = im[...,:3]*a+bg*(1-a); s = min(h/q.shape[0], h/q.shape[1]); q = cv2.resize(q, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); c = np.zeros((h, h, 3), np.float32)+np.array((70,40,60),np.float32); y, x = (h-q.shape[0])//2, (h-q.shape[1])//2; c[y:y+q.shape[0], x:x+q.shape[1]] = q; c = c.astype(np.uint8); cv2.putText(c, ad, (6, 18), 0, .5, (0,0,0), 3, cv2.LINE_AA); cv2.putText(c, ad, (6, 18), 0, .5, (0,255,255), 1, cv2.LINE_AA); T.append(c)
while len(T)%n: T.append(np.zeros_like(T[0]))
cv2.imwrite(o, np.vstack([np.hstack(T[i:i+n]) for i in range(0, len(T), n)]), [1, 88])
