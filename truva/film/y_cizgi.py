"""162v'nin çizgisini daha büyük taramadan kurar (Bayerische Staatsbibliothek bsb00001879, yaprak CLXIIv, Public Domain Mark 1.0; Heidelberg'in iki katı).
Koordinat düzeni değişmez: 1x = Heidelberg'den düzlenmiş 1069x1405. Çıktı: VERI/tahta/162v_4x.png (eski hali 162v_4x_hd.png olarak saklanır).
  python y_cizgi.py uydur   -> dönüşüm haritası (y162/harita.npz)
  python y_cizgi.py yaz     -> 4x çizgi"""
import sys, os, numpy as np, cv2
cv2.setNumThreads(1)
VERI = '/tmp/claude-0/s/168265060195/scratchpad/truva'; IS = '/tmp/claude-0/s/168265060195/scratchpad/y162'; f32 = np.float32
def duz(im):
    """kâğıdı 1'e böler: mürekkep 0, kâğıt 1"""
    g = im.astype(f32) if im.ndim == 2 else cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(f32); k = cv2.resize(g, None, fx=.125, fy=.125, interpolation=cv2.INTER_AREA); k = cv2.dilate(k, np.ones((9, 9))); k = cv2.GaussianBlur(k, (0, 0), 6); return np.clip(g/np.maximum(cv2.resize(k, (g.shape[1], g.shape[0]), interpolation=cv2.INTER_CUBIC), 40), 0, 1.2)
def taban(x, y, n=5):
    return np.stack([x**i*y**j for i in range(n+1) for j in range(n+1-i)], -1)
def uydur():
    a = cv2.imread(f'{VERI}/tahta/162v.png', 0); b = cv2.imread(f'{IS}/bsb_kes.png'); nb = duz(b); A = cv2.GaussianBlur(cv2.resize(a, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC), (0, 0), 1.6); B = cv2.GaussianBlur((np.clip(nb, 0, 1)*255).astype(np.uint8), (0, 0), 1.6)
    s = cv2.SIFT_create(9000, contrastThreshold=.02); ka, da = s.detectAndCompute(A, None); kb, db = s.detectAndCompute(B, None); m = cv2.BFMatcher().knnMatch(da, db, k=2); g = [p for p, q in m if p.distance < .72*q.distance]; P = f32([ka[p.queryIdx].pt for p in g]); Q = f32([kb[p.trainIdx].pt for p in g]); H, i = cv2.findHomography(P, Q, cv2.RANSAC, 14.); i = i.ravel() > 0; print('eşleşme', len(g), 'tutan', i.sum()); P, Q = P[i], Q[i]
    H, W = a.shape; u = P/(2*W, 2*H)*2-1; T = taban(u[:, 0], u[:, 1])
    ok = np.ones(len(P), bool)
    for _ in range(6): C, *_r = np.linalg.lstsq(T[ok], Q[ok], rcond=None); r = np.linalg.norm(T @ C-Q, axis=1); ok = r < max(2., 2.6*np.median(r[ok])); print('artık px', np.median(r[ok]).round(2), r[ok].max().round(2), ok.sum())
    np.savez(f'{IS}/harita.npz', C=C, W=W, H=H)
def harita(kat):
    z = np.load(f'{IS}/harita.npz'); W, H, C = int(z['W']), int(z['H']), z['C']; n = 8; yy, xx = np.mgrid[0:H*4//n+2, 0:W*4//n+2]; x = (xx*n+.5)/(4*W)*2-1; y = (yy*n+.5)/(4*H)*2-1; m = (taban(x.ravel(), y.ravel()) @ C).reshape(*x.shape, 2).astype(f32)
    m = cv2.resize(m, None, fx=n, fy=n, interpolation=cv2.INTER_CUBIC); d = int(n/2); return m[d:d+H*4, d:d+W*4]
if __name__ == '__main__':
    if sys.argv[1] == 'uydur': uydur()
def akis(g, s1=1.2, s2=5.):
    """çizgi boyu yönü (birim vektör) ve tutarlılık 0..1"""
    q = cv2.GaussianBlur(g, (0, 0), s1); gx = cv2.Sobel(q, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(q, cv2.CV_32F, 0, 1, ksize=3); a, b, c = [cv2.GaussianBlur(v, (0, 0), s2) for v in (gx*gx, gx*gy, gy*gy)]
    d = np.sqrt((a-c)**2+4*b*b); th = .5*np.arctan2(2*b, a-c)+np.pi/2; return np.cos(th), np.sin(th), d/np.maximum(a+c, 1e-4)
def boyunca(g, tx, ty, L=6, adim=1.5):
    """çizgi boyunca ortalama: kâğıt tanesi ve tırtık gider, çizgi keskin kalır"""
    h, w = g.shape; yy, xx = np.mgrid[0:h, 0:w].astype(f32); o = g.copy(); n = 1.
    for s in (1, -1):
        x, y = xx.copy(), yy.copy(); vx, vy = tx*s, ty*s
        for k in range(L):
            x += vx*adim; y += vy*adim; o += cv2.remap(g, x, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)*(1-k/(L+2)); n += 1-k/(L+2) if s == 1 else 0
            if k % 2: ux = cv2.remap(tx, x, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); uy = cv2.remap(ty, x, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); q = np.sign(ux*vx+uy*vy); vx, vy = ux*q, uy*q
    return o/(2*n-1)
def cizgi(y0, y1, x0, x1, pay=40, a=.40, b=.74):
    """4x pencere: 0..255 gri"""
    M = harita(4); H, W = M.shape[:2]; Y0, Y1, X0, X1 = max(0, y0-pay), min(H, y1+pay), max(0, x0-pay), min(W, x1+pay); m = M[Y0:Y1, X0:X1]; n = np.load(f'{IS}/bsb_n.npy', mmap_mode='r'); q = cv2.remap(np.ascontiguousarray(n), m[..., 0], m[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    tx, ty, k = akis(q); s = boyunca(q, tx, ty); u = np.clip((k-.35)/.35, 0, 1); s = s*u+cv2.GaussianBlur(q, (0, 0), 1.1)*(1-u); s = s+(s-cv2.GaussianBlur(s, (0, 0), 4.))*.55; o = np.clip((s-a)/(b-a), 0, 1); o = o*o*(3-2*o); return (o*255+.5).astype(np.uint8)[y0-Y0:y0-Y0+y1-y0, x0-X0:x0-X0+x1-x0]
if __name__ == '__main__':
    if sys.argv[1] == 'dene':
        if not os.path.exists(f'{IS}/bsb_n.npy'): np.save(f'{IS}/bsb_n.npy', duz(cv2.imread(f'{IS}/bsb_kes.png')))
        x0, y0, x1, y1 = [int(float(v)*4) for v in sys.argv[2:6]]; o = cizgi(y0, y1, x0, x1); e = cv2.imread(f'{VERI}/tahta/162v_4x.png', 0)[y0:y1, x0:x1]; cv2.imwrite(f'{IS}/dene.png', np.hstack([e, o])); print(o.shape)
def birlestir():
    """iki nüshanın (Münih 2x, Heidelberg 1x) ortalaması: mürekkep tanesi elenir. 2x ham gri -> y162/ort.npy"""
    M = harita(4); H, W = M.shape[0]//2, M.shape[1]//2; M2 = cv2.resize(M, (W, H), interpolation=cv2.INTER_AREA); n = np.load(f'{IS}/bsb_n.npy'); b = cv2.remap(n, M2[..., 0], M2[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    a = cv2.resize(cv2.imread(f'{VERI}/tahta/162v.png', 0), (W, H), interpolation=cv2.INTER_CUBIC).astype(f32)/255; q = lambda v: (np.clip(cv2.GaussianBlur(v, (0, 0), 1.8), 0, 1)*255).astype(np.uint8)
    d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); yy, xx = np.mgrid[0:H, 0:W].astype(f32); D = np.zeros((H, W, 2), f32)
    for s in (28, 16, 10):
        bb = cv2.remap(b, xx+D[..., 0], yy+D[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); f = d.calc(q(a), q(bb), None); D += cv2.GaussianBlur(f, (0, 0), s); print('kayma', np.abs(f).mean().round(3))
    np.savez_compressed(f'{IS}/ince.npz', D=D.astype(np.float16)); bb = cv2.remap(b, xx+D[..., 0], yy+D[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); np.save(f'{IS}/b2.npy', bb.astype(np.float16)); np.save(f'{IS}/a2.npy', a.astype(np.float16)); print(np.corrcoef(q(a).ravel()[::37], q(bb).ravel()[::37])[0, 1])
if __name__ == '__main__':
    if sys.argv[1] == 'birlestir': birlestir()
def cizgi2(y0, y1, x0, x1, kat=4, pay=24, a=.34, b=.62, wa=.42, L=7):
    """birleşik nüshadan kat x çizgi penceresi (koordinat: kat x piksel). 0..1, 1 = kâğıt"""
    A, Bb = np.load(f'{IS}/a2.npy', mmap_mode='r'), np.load(f'{IS}/b2.npy', mmap_mode='r'); H, W = A.shape; r = kat/2; Y0, Y1, X0, X1 = max(0, int(y0/r)-pay), min(H, int(np.ceil(y1/r))+pay), max(0, int(x0/r)-pay), min(W, int(np.ceil(x1/r))+pay)
    q = A[Y0:Y1, X0:X1].astype(f32)*wa+np.clip((Bb[Y0:Y1, X0:X1].astype(f32)-.30)/.62, 0, 1)*(1-wa); q = cv2.resize(q, (int((X1-X0)*r), int((Y1-Y0)*r)), interpolation=cv2.INTER_CUBIC); s0 = kat/4
    tx, ty, k = akis(q, 1.5*s0, 5.5*s0); s = boyunca(q, tx, ty, L, 1.6*s0); u = np.clip((k-.25)/.35, 0, 1); s = s*u+cv2.GaussianBlur(q, (0, 0), 1.3*s0)*(1-u); s = s+(s-cv2.GaussianBlur(s, (0, 0), 5.*s0))*.35; o = np.clip((s-a)/(b-a), 0, 1); o = o*o*(3-2*o); c, d = int(y0-Y0*r), int(x0-X0*r); return o[c:c+y1-y0, d:d+x1-x0]
if __name__ == '__main__':
    if sys.argv[1] == 'dene2':
        x0, y0, x1, y1 = [int(float(v)*4) for v in sys.argv[2:6]]; o = (cizgi2(y0, y1, x0, x1)*255).astype(np.uint8); e = cv2.imread(f'{VERI}/tahta/162v_4x.png', 0)[y0:y1, x0:x1]; cv2.imwrite(sys.argv[6] if len(sys.argv) > 6 else f'{IS}/dene.png', np.hstack([e, o])); print(o.shape)
def yaz():
    """bütün levhanın 4x çizgisi (parça parça) -> tahta/162v_4x.png; eskisi 162v_4x_hd.png"""
    import shutil; p = f'{VERI}/tahta/162v_4x.png'; e = f'{VERI}/tahta/162v_4x_hd.png'; O = cv2.imread(p, 0); H, W = O.shape; O = np.zeros((H, W), np.uint8)
    if not os.path.exists(e): shutil.copy(p, e)
    for y in range(0, H, 1200):
        for x in range(0, W, 1200): y1, x1 = min(H, y+1200), min(W, x+1200); O[y:y1, x:x1] = (cizgi2(y, y1, x, x1)*255+.5).astype(np.uint8)
    cv2.imwrite(p, O, [cv2.IMWRITE_PNG_COMPRESSION, 3]); print(p, O.shape)
if __name__ == '__main__':
    if sys.argv[1] == 'yaz': yaz()
