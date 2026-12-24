"""166r'nin çizgisini temizler: 4x'teki tırtık ve kum tanelerini siler, kenarı fırça çizgisi gibi yumuşatır. -> VERI/g166/L4.png"""
import numpy as np, cv2, time
V = '/tmp/claude-0/s/168265060195/scratchpad/truva'; f32 = np.float32
def temizle_cizgi(L, ak=16, kara=16, yum=1.15):
    d = 1-L.astype(f32)/255; d = cv2.GaussianBlur(d, (0, 0), yum); d = np.clip((d-.30)/.34, 0, 1); d = d*d*(3-2*d); b = (d > .5).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(b, connectivity=8); kucuk = st[:, 4] < ak; kucuk[0] = False; sil = kucuk[lab]
    n2, lab2, st2, _ = cv2.connectedComponentsWithStats(1-b, connectivity=4); k2 = st2[:, 4] < kara; k2[0] = False; dol = k2[lab2]
    sil = cv2.dilate(sil.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool) & ~cv2.dilate((b & ~sil).astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool); d[sil] = 0; d[dol] = 1; d = cv2.GaussianBlur(d, (0, 0), .7); return np.clip(255-d*255+.5, 0, 255).astype(np.uint8)
if __name__ == '__main__':
    t = time.time(); L = cv2.imread(f'{V}/tahta/166r_4x.png', 0); h = L.shape[0]; o = np.zeros_like(L); n = 6
    for i in range(n): a, b = i*h//n, (i+1)*h//n; A, C = max(0, a-60), min(h, b+60); o[a:b] = temizle_cizgi(L[A:C])[a-A:a-A+b-a]
    cv2.imwrite(f'{V}/g166/L4.png', o, [cv2.IMWRITE_PNG_COMPRESSION, 2]); print(o.shape, f'{time.time()-t:.1f}')
