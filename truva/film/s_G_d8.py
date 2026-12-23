from motor import *
import portre as PO
O='/tmp/claude-0/s/168265060195/scratchpad/truva/sahne_G/'; T=[]
for ag in (0.,.5):
    K=kara(); K[0][:]=(.35,.33,.34); PO.sinon(K,kam=(1202,1981,26),bakis=(-1,0),agiz=ag); q=bitir(K[0],0); T.append(cv2.resize(q,(960,540),interpolation=cv2.INTER_AREA))
K=kara(); K[0][:]=(.35,.33,.34); PO.sinon(K,kam=(1205,1969,8.3),bakis=(-1,0),kirp=.22); T.append(cv2.resize(bitir(K[0],0),(960,540),interpolation=cv2.INTER_AREA)); T.append(np.zeros_like(T[0]))
cv2.imwrite(O+'d8.jpg',np.vstack([np.hstack(T[:2]),np.hstack(T[2:])]),[1,92])
