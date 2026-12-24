"""156v için gerçek levhadan (Cleveland 1974.40, CC0) doku: python k_doku.py deniz | cicek
deniz: levhanın çizgili suyu, temiz üç parçadan yamalanarak büyütülür -> VERI/k156/deniz.npy (baskı 4x, sol üst (0,330)); ufka doğru sıklaşır
cicek: levhanın çiçek ve altın otları, toprağa serpilmiş -> VERI/k156/cicek.npy (baskı 2x, BGRA)"""
import sys, numpy as np, cv2
cv2.setNumThreads(1)
from k_mine import _al, IS, bula, yum, alan, f32, GB, GH
def dikis(E):                                             # en ucuz dikiş. E: (uzunluk, genişlik) -> her satırda sütun
    C = E.copy()
    for j in range(1, len(C)): c = C[j-1]; C[j] += np.minimum(np.minimum(np.r_[c[1:], 1e18], np.r_[1e18, c[:-1]]), c)
    q = [int(C[-1].argmin())]
    for j in range(len(C)-2, -1, -1): a = max(0, q[-1]-1); q.append(a+int(C[j][a:q[-1]+2].argmin()))
    return np.array(q[::-1])
def deniz(olc=1.62, blok=(176, 252), ust=78, tohum=8, boy=600):
    """blok (y,x) ve ust 2x levha pikselinde; boy: dokunun bükülmeden önceki yüksekliği (baskı birimi)"""
    kay = [_al(714, 1206, 1172, 1420, 2), _al(714, 1400, 1140, 1622, 2), _al(1080, 1452, 1484, 1622, 2)]; K = []
    for a in kay: a = a[:a.shape[0]//2*2, :a.shape[1]//2*2].astype(f32); lo = cv2.GaussianBlur(a, (0, 0), 60); K.append(np.clip(a/np.maximum(lo, 1)*np.array([152, 142, 145], f32), 0, 255))
    n = len(K); K += [k[:, ::-1].copy() for k in K]; S = [cv2.resize(k, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA) for k in K]; KUL = [np.zeros(s.shape[:2], f32) for s in S]; by, bx = blok; ay, ax = by-ust, bx-ust
    ny, nx = int(np.ceil((boy*8/olc-ust)/ay)), int(np.ceil((462*8/olc-ust)/ax))+1; H, W = ny*ay+ust, nx*ax+ust; O = np.zeros((H, W, 3), f32); dolu = np.zeros((H, W), np.uint8); r = np.random.default_rng(tohum); KON = {}
    for a in range(ny):
        for b in range(nx):
            y0, x0 = a*ay, b*ax; y1, x1 = y0+by, x0+bx; h, w = by, bx; T, M = O[y0:y1, x0:x1], dolu[y0:y1, x0:x1]; t = cv2.resize(T, (w//2, h//2), interpolation=cv2.INTER_AREA); m = cv2.resize(M, (w//2, h//2), interpolation=cv2.INTER_NEAREST).astype(f32); ad = []
            for i, s in enumerate(S):
                e = np.maximum(cv2.matchTemplate(s, t, cv2.TM_SQDIFF, mask=np.dstack([m]*3)), 0)/max(1, m.sum()) if m.any() else r.random((s.shape[0]-h//2+1, s.shape[1]-w//2+1)).astype(f32)*100; e = e+KUL[i][:e.shape[0], :e.shape[1]]*(220 if m.any() else 0)
                for f in np.argsort(e.ravel())[:40:8]: v = np.unravel_index(int(f), e.shape); cx = v[1]+w//4; ad.append((float(e[v]), i, v, (i % n, v[0], cx if i < n else s.shape[1]-cx, i >= n)))
            ad.sort(key=lambda q: q[0]); kom = [KON[k] for k in ((a, b-1), (a-1, b), (a-1, b-1), (a-1, b+1)) if k in KON]
            iyi = [q for q in ad if not any(q[3][0] == c[0] and abs(q[3][1]-c[1]) < 60 and abs(q[3][2]-c[2]) < 110 and q[3][3] != c[3] for c in kom)] or ad
            _, i, (vy, vx), c = iyi[int(r.integers(0, min(2, len(iyi))))]; KON[a, b] = c; yy, xx = np.mgrid[0:S[i].shape[0], 0:S[i].shape[1]]
            for j in (i, (i+n) % (2*n)): px = vx if j == i else S[i].shape[1]-vx-w//2; KUL[j] += np.exp(-((yy-vy)/22.)**2-((xx-px)/55.)**2).astype(f32)
            P = K[i][vy*2:vy*2+h, vx*2:vx*2+w]; A = np.ones((h, w), f32)
            if M.any():
                er = cv2.GaussianBlur(((P-T)**2).sum(-1), (0, 0), 1.5)
                if b: A *= np.clip((np.arange(w)[None]-dikis(er[:, :ust])[:, None])/5+.5, 0, 1)
                if a: A *= np.clip((np.arange(h)[:, None]-dikis(er[:ust].T)[None])/5+.5, 0, 1)
                A = np.maximum(A, (M == 0).astype(f32))
            O[y0:y1, x0:x1] = T*(1-A[..., None])+P*A[..., None]; dolu[y0:y1, x0:x1] = 1
    k = olc/2; O = cv2.resize(O, (int(W*k), int(H*k)), interpolation=cv2.INTER_AREA); w4 = 462*4; h4 = 460*4; u = np.arange(h4)/4.; sik = 1.62-.62*np.clip((u-12)/235., 0, 1)**.8; ty = np.cumsum(sik)/4.*4; print('doku boyu', O.shape, 'gereken', ty[-1])      # ufukta dalga sık ve ince
    O = cv2.remap(O, np.tile(np.arange(w4, dtype=f32), (h4, 1)), np.tile(ty.astype(f32)[:, None], (1, w4)), cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT); q = lambda s, t: cv2.resize(alan(s, t)[330:330+460, :462], (w4, h4), interpolation=cv2.INTER_CUBIC)
    O = O*(1.03+.055*q(38, 21)+.035*q(11, 22))[..., None]+np.clip(q(38, 21)-1.0, 0, 1)[..., None]*np.array([26, 24, 22], f32); O = np.clip(O, 0, 255).astype(np.uint8); np.save(f'{IS}/deniz.npy', O); cv2.imwrite(f'{IS}/deniz.jpg', O); print(O.shape)
if __name__ == '__main__': deniz() if sys.argv[1] == 'deniz' else __import__('k_cicek').yaz()
