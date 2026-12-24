"""hazır etiketten kırpım boyar: python g166_k.py 166r|z|a x0 y0 x1 y1 k cikti.jpg [genislik]"""
from g166_levha import *
t = sys.argv[1]; x0, y0, x1, y1, k = map(int, sys.argv[2:7]); T0 = time.time(); O = u8(boya_kirp(t, x0, y0, x1, y1, k)); g = int(sys.argv[8]) if len(sys.argv) > 8 else O.shape[1]
if g != O.shape[1]: O = cv2.resize(O, (g, int(O.shape[0]*g/O.shape[1])), interpolation=cv2.INTER_AREA)
cv2.imwrite(sys.argv[7], O, [1, 91]); print(O.shape, f'{time.time()-T0:.1f}')
