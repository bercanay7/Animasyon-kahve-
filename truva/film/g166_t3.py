from g166_levha import *
L4 = cizgi4(); B = bolgeler(); E = np.load(f'{V}/g166/E2.npy').astype(np.int32)
SIL = [i+1 for i, b in enumerate(B) if b.get('figur') and b['figur'] not in ('ficci', 'kazan')]
m = np.isin(E, SIL).astype(np.uint8); m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))); M = cv2.resize(m, (L4.shape[1], L4.shape[0]), interpolation=cv2.INTER_NEAREST)
Z = L4.copy(); Z[M > 0] = 255; cv2.imwrite(f'{V}/g166/Lz0.png', Z, [cv2.IMWRITE_PNG_COMPRESSION, 2]); np.save(f'{V}/g166/Mz.npy', m)
o = cv2.resize(Z, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA); o = cv2.cvtColor(o, cv2.COLOR_GRAY2BGR); q = cv2.resize(m, (o.shape[1], o.shape[0]), interpolation=cv2.INTER_AREA)
o[q > 0] = (o[q > 0]*np.array((.75, .9, 1.))).astype(np.uint8)
for v in range(0, 1200, 100): cv2.line(o, (v, 0), (v, o.shape[0]), (255, 120, 0), 1); cv2.putText(o, str(v), (v+2, 10), 0, .4, (0, 0, 255), 1)
for v in range(0, 1420, 100): cv2.line(o, (0, v), (o.shape[1], v), (255, 120, 0), 1); cv2.putText(o, str(v), (2, v-2), 0, .4, (0, 0, 255), 1)
cv2.imwrite(f'{V}/g166/lz0.jpg', o, [1, 90])
