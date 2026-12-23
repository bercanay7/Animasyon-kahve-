"""s_G için bakış aracı: python s_G_bak.py levha X Y Z cikti.jpg [levhaadi] (ızgaralı)  ·  python s_G_bak.py serit t0 t1 n cikti.jpg [w] (hikâye zamanı)  ·  python s_G_bak.py an t1 t2 .. -o cikti.jpg"""
import sys, os
from motor import *
def izgara(F, kam, adim=200):
    X, Y, z = kam; q = (np.clip(F, 0, 1)*255).astype(np.uint8).copy(); zs = z*S
    for a in range(int((X-W/2/zs)//adim)*adim, int(X+W/2/zs)+adim, adim): u = int((a-X)*zs+W/2); cv2.line(q, (u, 0), (u, H), (0, 220, 255), 1); cv2.putText(q, str(a), (u+3, 14), 0, .45, (0, 255, 255), 1, cv2.LINE_AA)
    for a in range(int((Y-H/2/zs)//adim)*adim, int(Y+H/2/zs)+adim, adim): v = int((a-Y)*zs+H/2); cv2.line(q, (0, v), (W, v), (0, 220, 255), 1); cv2.putText(q, str(a), (3, v-3), 0, .45, (0, 255, 255), 1, cv2.LINE_AA)
    return q
if __name__ == '__main__':
    k = sys.argv[1]
    if k == 'levha': x, y, z = map(float, sys.argv[2:5]); ad = sys.argv[6] if len(sys.argv) > 6 else 'levha'; cv2.imwrite(sys.argv[5], izgara(levha(ad).ciz((x, y, z), kenar=cv2.BORDER_CONSTANT)[0], (x, y, z), 200 if z < 1 else 100 if z < 2.5 else 50), [1, 88])
    import s_G as G, time
    w = 640
    def cek(ts, o, n=4):
        T = []
        for t in ts: t0 = time.time(); q = cv2.resize(G.kare(t), (w, w*9//16), interpolation=cv2.INTER_AREA); cv2.putText(q, f'{t:.2f} {time.time()-t0:.1f}s', (8, 20), 0, .5, (0, 0, 0), 3, cv2.LINE_AA); cv2.putText(q, f'{t:.2f} {time.time()-t0:.1f}s', (8, 20), 0, .5, (0, 255, 255), 1, cv2.LINE_AA); T.append(q)
        while len(T) % n: T.append(np.zeros_like(T[0]))
        cv2.imwrite(o, np.vstack([np.hstack(T[i:i+n]) for i in range(0, len(T), n)]), [1, 88])
    if k == 'serit': cek(np.linspace(float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])), sys.argv[5], int(sys.argv[6]) if len(sys.argv) > 6 else 4)
    if k == 'an': cek([float(v) for v in sys.argv[2:-2]], sys.argv[-1])
