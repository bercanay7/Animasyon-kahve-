"""Gerçek metal parçalar (taç, çekiç): müze fotoğrafından kesilir, yünün üstüne gölgesiyle konur. python metal.py -> VERI/metal/*.png"""
import cv2, numpy as np, os
V = '/tmp/claude-0/s/168265060195/scratchpad/thor'; M = V+'/metal'; f32 = np.float32
def kes(yol, ad, w, dik=None, alt=None, esik=20):
    a = cv2.imread(yol); h = int(a.shape[0]*w/a.shape[1]); a = cv2.resize(a, (w, h), interpolation=cv2.INTER_AREA); 
    if dik: x0, y0, x1, y1 = [int(q*(w if i % 2 == 0 else h)) for i, q in enumerate(dik)]; a = a[y0:y1, x0:x1]
    h, w = a.shape[:2]; z = np.concatenate([a[:8].reshape(-1, 3), a[:, :8].reshape(-1, 3), a[:, -8:].reshape(-1, 3)]); L = cv2.cvtColor(a, cv2.COLOR_BGR2LAB).astype(f32)
    b = cv2.GaussianBlur(a, (0, 0), 60); fon = cv2.inpaint(cv2.resize(a, (w//8, h//8)), cv2.dilate((np.abs(cv2.resize(L, (w//8, h//8))-cv2.cvtColor(z.mean(0)[None, None].astype(np.uint8), cv2.COLOR_BGR2LAB).astype(f32)).sum(-1) > esik).astype(np.uint8), np.ones((5, 5))), 5, cv2.INPAINT_TELEA); fon = cv2.resize(fon, (w, h))
    d = np.abs(L-cv2.cvtColor(fon, cv2.COLOR_BGR2LAB).astype(f32)); d = d[..., 0]+1.6*d[..., 1]+1.6*d[..., 2]; m = np.full((h, w), cv2.GC_PR_BGD, np.uint8); m[d > 12] = cv2.GC_PR_FGD; m[d > 42] = cv2.GC_FGD; m[cv2.erode((d < 5).astype(np.uint8), np.ones((9, 9))) > 0] = cv2.GC_BGD
    if alt: alt(m)
    cv2.grabCut(a, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK); k = ((m == 1) | (m == 3)).astype(np.uint8); g_ = L[..., 0]; sd = np.sqrt(np.clip(cv2.blur(g_*g_, (9, 9))-cv2.blur(g_, (9, 9))**2, 0, None)); duz = ((sd < 5) & (g_ > 168) & (np.abs(L[..., 1:]-128).sum(-1) < 9)).astype(np.uint8); duz = cv2.dilate(cv2.morphologyEx(duz, cv2.MORPH_OPEN, np.ones((5, 5))), np.ones((5, 5))); k[duz > 0] = 0; n, lb, st, _ = cv2.connectedComponentsWithStats(k); k = np.isin(lb, [i for i in range(1, n) if st[i, 4] > 60]).astype(f32); al = cv2.GaussianBlur(k, (0, 0), .8)
    # kenardaki beyaz sızıntı: içerideki renge çek
    ic = cv2.erode(k, np.ones((3, 3))); aa = a.astype(f32); num = cv2.GaussianBlur(aa*ic[..., None], (0, 0), 2.); den = cv2.GaussianBlur(ic, (0, 0), 2.)[..., None]+1e-4; aa = np.where(ic[..., None] > 0, aa, num/den)
    ys, xs = np.where(al > .1); s = np.s_[ys.min():ys.max()+1, xs.min():xs.max()+1]; os.makedirs(M, exist_ok=True); cv2.imwrite(f'{M}/{ad}.png', np.dstack([np.clip(aa, 0, 255), al*255])[s].astype(np.uint8)); print(ad, al[s].shape)
def koy(F, p, x, y, w, rot=0., golge=(10, 16, 14, .55), isik=1., a=1.):
    """p: BGRA uint8; (x, y) orta alt nokta; w: ekrandaki genişlik"""
    h0, w0 = p.shape[:2]; sc = w/w0; q = cv2.resize(p, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA if sc < 1 else cv2.INTER_CUBIC).astype(f32)/255; hh, ww = q.shape[:2]; A = cv2.getRotationMatrix2D((ww/2, hh), rot, 1); A[:, 2] += (x-ww/2, y-hh); H, W = F.shape[:2]
    q[..., :3] *= q[..., 3:]; o = cv2.warpAffine(q, A, (W, H), flags=cv2.INTER_LINEAR); al = o[..., 3:]*a; dx, dy, s, g = golge
    sh = cv2.GaussianBlur(cv2.warpAffine(o[..., 3], np.float32([[1, 0, dx], [0, 1, dy]]), (W, H)), (0, 0), s)[..., None]*g*a; F = F*(1-sh); return F*(1-al)+np.clip(o[..., :3]*isik*a, 0, 1)
if __name__ == '__main__':
    def alt(m): h, w = m.shape; m[int(.885*h):] = cv2.GC_BGD
    kes(V+'/tam/OK-02787.jpg', 'tac', 2000, (.02, .12, .98, .93), alt); kes(V+'/gorsel/cekic_skane_shm.jpg', 'cekic', 1200, (.08, .02, .92, .93))
