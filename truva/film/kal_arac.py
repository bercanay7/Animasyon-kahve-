"""Kalabalık ve temiz zemin araçları (l_kisi_*, levha_z). Dünya birimi = Cleveland tam boyu.
al(x0,y0,x1,y1,k): levhadan k ölçeğinde BGR. tel(noktalar): noktalar arasını koyu dış çizgiye oturtur (canlı tel).
criminisi(...): örnekten doldurma; adımları kaydeder, 4x'te yeniden oynatılır."""
import os, sys, json, heapq, numpy as np, cv2
from motor import levha, VERI, KLASOR, egri
cv2.setNumThreads(1)
f32 = np.float32; CIK = f'{VERI}/kal'; os.makedirs(CIK, exist_ok=True)
def al(x0, y0, x1, y1, k, ad='levha'):
    """tam k ölçeğinde parça (gerekirse büyük düzeyden küçültür)"""
    L = levha(ad); u = [q for q in L.d if q[0] >= k-1e-6 and q[1] <= x0 and q[2] <= y0 and x1 <= q[1]+q[3].shape[1]/q[0]+1 and y1 <= q[2]+q[3].shape[0]/q[0]+1]
    q = min(u, key=lambda c: c[0]) if u else L.d[-1] if k < 1 else [c for c in L.d if c[0] == 1][0]; K, ox, oy, A, _ = q
    a = np.ascontiguousarray(A[int(round((y0-oy)*K)):int(round((y1-oy)*K)), int(round((x0-ox)*K)):int(round((x1-ox)*K))]); h, w = int(round((y1-y0)*k)), int(round((x1-x0)*k))
    return a if a.shape[:2] == (h, w) else cv2.resize(a, (w, h), interpolation=cv2.INTER_AREA if K > k else cv2.INTER_CUBIC)
def al2(x0, y0, x1, y1, k, ad='levha'):
    """al() gibi ama resmin dışına taşarsa sıfırla doldurur"""
    a, b, c, d = max(x0, 700), max(y0, 700), min(x1, 3869), min(y1, 4074); i = al(a, b, c, d, k, ad); return i if (a, b, c, d) == (x0, y0, x1, y1) else cv2.copyMakeBorder(i, int(round((b-y0)*k)), int(round((y1-d)*k)), int(round((a-x0)*k)), int(round((x1-c)*k)), cv2.BORDER_CONSTANT)
def izgara(a, x0, y0, z, adim=None, renk=(0, 230, 255), ince=True):
    x1, y1 = x0+a.shape[1]/z, y0+a.shape[0]/z; adim = adim or next(s for s in (5, 10, 20, 50, 100, 200, 500) if s*z >= 60)
    b = a.copy()
    for v in range(int(np.ceil(x0/adim))*adim, int(x1)+1, adim): X = int((v-x0)*z); cv2.line(b, (X, 0), (X, a.shape[0]), renk, 1)
    for v in range(int(np.ceil(y0/adim))*adim, int(y1)+1, adim): Y = int((v-y0)*z); cv2.line(b, (0, Y), (a.shape[1], Y), renk, 1)
    a = cv2.addWeighted(a, .62, b, .38, 0) if ince else b
    for v in range(int(np.ceil(x0/adim))*adim, int(x1)+1, adim):
        X = int((v-x0)*z)
        for Y in (12, a.shape[0]//2): cv2.putText(a, str(v), (X+2, Y), 0, .42, (0, 0, 0), 3); cv2.putText(a, str(v), (X+2, Y), 0, .42, (0, 255, 255), 1)
    for v in range(int(np.ceil(y0/adim))*adim, int(y1)+1, adim):
        Y = int((v-y0)*z)
        for X in (2, a.shape[1]//2): cv2.putText(a, str(v), (X, Y-3), 0, .42, (0, 0, 0), 3); cv2.putText(a, str(v), (X, Y-3), 0, .42, (0, 255, 255), 1)
    return a
def goster(o, x0, y0, x1, y1, w=1500, ad='levha', iz=True, yollar=(), aydin=1., im=None):
    """bak: o dosyasına yazar. yollar: [(noktalar, renk)] dünya biriminde. aydin: koyu yerleri açar (gama)"""
    z = w/(x1-x0); a = al(x0, y0, x1, y1, z, ad) if im is None else im.copy()
    if aydin != 1.: a = (np.power(a/255., 1/aydin)*255).astype(np.uint8)
    if iz: a = izgara(a, x0, y0, z)
    for P, r in yollar: cv2.polylines(a, [np.round((np.asarray(P, f32)-(x0, y0))*z*8).astype(np.int32)], True, r, 1, cv2.LINE_AA, 3)
    cv2.imwrite(o if '/' in o else f'{CIK}/{o}', a, [1, 88]); return a
# ---------- canlı tel: iki nokta arasını koyu çizgiden geçirir
def tel(N, k=2, guc=1., sapma=9., kapali=True, im=None, ad='levha', duz=(), tur=2, yum=2.4):
    """N: kaba noktalar. Aradaki yol, koyu vadiyi izler; düz çizgiden 'sapma' birimden çok uzaklaşması pahalı. duz: aynen bırakılan parça sıra numaraları.
    tur=2: ikinci geçiş ilk yolun orta noktalarından yürür; elle konan noktaların çıkıntısı kaybolur"""
    S, sb = _yol(N, k, guc, sapma, kapali, im, ad, duz)
    if tur > 1 and not duz:
        M = [q[len(q)//2] for q in S if len(q)]; N2 = M if kapali else [tuple(N[0])]+M+[tuple(N[-1])]; S, sb = _yol(N2, k, guc, sapma, kapali, im, ad, ())
    o = [p for q in S for p in q]
    if not kapali: o.append(tuple(sb))
    return puruzsuz(np.array(o, f32), yum, kapali)
def _yol(N, k, guc, sapma, kapali, im, ad, duz):
    from skimage.graph import route_through_array
    N = [tuple(p) for p in N]; S = []; m = len(N)
    for i in range(m if kapali else m-1):
        a, b = np.array(N[i], f32), np.array(N[(i+1) % m], f32); d = float(np.linalg.norm(b-a))
        if i in duz or d < 3: S.append([tuple(a)]); continue
        p = min(26., max(8., d*.45)); x0, y0 = np.floor(np.minimum(a, b)-p); x1, y1 = np.ceil(np.maximum(a, b)+p); x0, y0 = max(x0, 700), max(y0, 700); x1, y1 = min(x1, 3869), min(y1, 4074); g = al(x0, y0, x1, y1, k, ad) if im is None else im(x0, y0, x1, y1, k)
        L = cv2.GaussianBlur(g, (0, 0), .7*k).max(2).astype(f32); H, W = L.shape; Y, X = np.mgrid[0:H, 0:W].astype(f32); X = X/k+x0; Y = Y/k+y0; u = (b-a)/d; dik = np.abs((X-a[0])*-u[1]+(Y-a[1])*u[0]); boy = (X-a[0])*u[0]+(Y-a[1])*u[1]
        C = .25+guc*np.clip((L-18)/70, 0, 3)**1.3+(dik/sapma)**2*.35+np.clip(-boy, 0, None)*.2+np.clip(boy-d, 0, None)*.2
        s = (int(np.clip((a[1]-y0)*k, 0, H-1)), int(np.clip((a[0]-x0)*k, 0, W-1))); e = (int(np.clip((b[1]-y0)*k, 0, H-1)), int(np.clip((b[0]-x0)*k, 0, W-1)))
        r, _ = route_through_array(C, s, e, fully_connected=True, geometric=True); r = np.array(r, f32)[:, ::-1]/k+(x0, y0); S.append([tuple(q) for q in r[:-1:2]])
    return S, N[-1]
def puruzsuz(P, s=2.2, kapali=True):
    """yolu 1 birim aralıkla örnekler, s birimlik Gauss ile yumuşatır (tırtık alınır, biçim kalır)"""
    if len(P) < 6 or s <= 0: return P
    Q = np.vstack([P, P[:1]]) if kapali else P; d = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; n = max(8, int(d[-1])); t = np.linspace(0, d[-1], n, endpoint=not kapali); q = np.stack([np.interp(t, d, Q[:, 0]), np.interp(t, d, Q[:, 1])], 1); r = int(s*4)+1; k = np.exp(-.5*(np.arange(-r, r+1)/s)**2); k /= k.sum()
    e = np.vstack([q[-r:], q, q[:r]]) if kapali else np.vstack([2*q[:1]-q[r:0:-1], q, 2*q[-1:]-q[-2:-r-2:-1]]); return np.stack([np.convolve(e[:, i], k, 'valid') for i in (0, 1)], 1).astype(f32)
def maske(P, x0, y0, w, h, k):
    m = np.zeros((h, w), np.uint8)
    for q in ([P] if not isinstance(P, list) or not hasattr(P[0][0], '__len__') else P): cv2.fillPoly(m, [np.round((np.asarray(q, f32)-(x0, y0))*k*16).astype(np.int32)], 1, cv2.LINE_8, 4)
    return m
def alfa(m, k, ice=.45, tuy=1.1, yum=1.):
    """1/0 maskeden yumuşak kenarlı alfa. ice: içeri çekme (birim)"""
    sd = cv2.distanceTransform(m, cv2.DIST_L2, 5)-cv2.distanceTransform(1-m, cv2.DIST_L2, 5); sd = cv2.GaussianBlur(np.clip(sd, -6*k, 6*k), (0, 0), yum*k); return np.clip((sd-ice*k)/(tuy*k)+.5, 0, 1).astype(f32)
# ---------- örnekten doldurma (Criminisi): düşük ölçekte ararız, büyük ölçekte yumuşak kenarla yeniden oynatırız
def doldur(im, delik, kaynak=None, kes_=2, k=4, r=9, ara=None, ton=.6, tuy=.6, D=1., sinir=None, gunluk=False, tohum=0, uzak=0., kirp=45):
    """im: k ölçeğinde BGR pencere. delik: aynı boyda 1/0. kaynak: örnek alınabilecek yer (1/0; verilmezse deliğin dışı).
    kes_: arama ölçeği. r: yama yarıçapı (arama pikseli). ara: hedefin çevresinde kaç arama pikseli bakılır (None: her yer). ton: yama rengini çevreye uydurma payı. D: çizgi sürdürme ağırlığı. uzak: uzaktaki kaynağa ceza"""
    f = kes_/k; H, W = int(round(im.shape[0]*f)), int(round(im.shape[1]*f)); A = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA).astype(f32); dl = cv2.resize(delik.astype(np.uint8), (W, H), interpolation=cv2.INTER_NEAREST) > 0; dl = cv2.dilate(dl.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    kn = np.ones((H, W), bool) if kaynak is None else cv2.resize(kaynak.astype(np.uint8), (W, H), interpolation=cv2.INTER_NEAREST) > 0; kn &= ~dl; n = 2*r+1; e = np.ones((n, n), np.uint8); gec = cv2.erode(np.pad(kn.astype(np.uint8), r), e)[r:-r, r:-r] > 0; gec[:r] = gec[-r:] = False; gec[:, :r] = gec[:, -r:] = False
    if not gec.any(): raise ValueError('kaynak yok')
    bil = ~dl if sinir is None else (~dl & (cv2.resize(sinir.astype(np.uint8), (W, H), interpolation=cv2.INTER_NEAREST) > 0)); C = bil.astype(f32); hed = dl.copy() if sinir is None else dl & (cv2.resize(sinir.astype(np.uint8), (W, H), interpolation=cv2.INTER_NEAREST) > 0); A[~bil] = 0; adim = []; hed0, bil0 = hed.copy(), bil.copy(); rs = np.random.default_rng(tohum)
    Lb = cv2.cvtColor(np.clip(A, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(f32)
    ys0, xs0 = np.nonzero(hed); 
    while hed.any():
        ys, xs = np.nonzero(hed); y0, y1, x0, x1 = max(0, ys.min()-r-2), min(H, ys.max()+r+3), max(0, xs.min()-r-2), min(W, xs.max()+r+3); b = bil[y0:y1, x0:x1].astype(np.uint8); h = hed[y0:y1, x0:x1]
        on = (cv2.dilate(b, np.ones((3, 3), np.uint8)) > 0) & h
        if not on.any(): break
        c = cv2.boxFilter(C[y0:y1, x0:x1]*b, -1, (n, n), normalize=True, borderType=cv2.BORDER_CONSTANT); py, px = np.nonzero(on); P = c[py, px].copy()
        if D > 0:
            L = Lb[y0:y1, x0:x1]; bb = cv2.GaussianBlur(b.astype(f32), (0, 0), 1.2); Lf = cv2.GaussianBlur(L*b, (0, 0), 1.2)/np.maximum(bb, 1e-3); ic = cv2.erode(b, np.ones((3, 3), np.uint8)); gx = cv2.Sobel(Lf, cv2.CV_32F, 1, 0)*ic; gy = cv2.Sobel(Lf, cv2.CV_32F, 0, 1)*ic; g = gx*gx+gy*gy; gm = cv2.dilate(g, np.ones((r | 1, r | 1), np.uint8)); 
            # öndeki en güçlü kenarın yönü: gradyan bilgisini yakın bilinen yerden al
            bx = cv2.boxFilter(gx*np.sign(gx+gy*1e-3), -1, (r | 1, r | 1)); nb = cv2.GaussianBlur(b.astype(f32), (0, 0), 2.); nx = cv2.Sobel(nb, cv2.CV_32F, 1, 0); ny = cv2.Sobel(nb, cv2.CV_32F, 0, 1); q = np.sqrt(nx*nx+ny*ny)+1e-4; nx, ny = nx/q, ny/q
            J11, J22, J12 = [cv2.boxFilter(v, -1, (r | 1, r | 1)) for v in (gx*gx, gy*gy, gx*gy)]; iso = np.sqrt(np.maximum(J22*nx*nx+J11*ny*ny-2*J12*nx*ny, 0)); P = P*(.08+D*iso[py, px]/(iso[py, px].max()+1e-3))
        i = int(np.argmax(P)); cy, cx = py[i]+y0, px[i]+x0; cy, cx = int(np.clip(cy, r, H-r-1)), int(np.clip(cx, r, W-r-1)); s = np.s_[cy-r:cy+r+1, cx-r:cx+r+1]; m = bil[s]; T = A[s]
        if m.sum() < 4: bil[s] |= hed[s]; hed[s] = False; continue
        if ara: a0, a1, u0, u1 = max(0, cy-r-ara), min(H, cy+r+1+ara), max(0, cx-r-ara), min(W, cx+r+1+ara)
        else: a0, a1, u0, u1 = 0, H, 0, W
        g = gec[a0+r:a1-r, u0+r:u1-r]
        if not g.any(): a0, a1, u0, u1 = 0, H, 0, W; g = gec[r:H-r, r:W-r]
        M = np.repeat(m[..., None].astype(f32), 3, 2); R = cv2.matchTemplate(np.where(kn[a0:a1, u0:u1, None], A[a0:a1, u0:u1], 0).astype(f32), T, cv2.TM_SQDIFF, mask=M); R = np.where(g, R, 1e18)
        if uzak > 0: Y, X = np.mgrid[a0+r:a1-r, u0+r:u1-r]; R = R*(1+uzak*np.hypot(Y-cy, X-cx)/100)
        j = int(np.argmin(R)); sy, sx = divmod(j, R.shape[1]); sy, sx = sy+a0+r, sx+u0+r; S = A[sy-r:sy+r+1, sx-r:sx+r+1]; fark = np.clip((T[m]-S[m]).mean(0), -22, 22)*ton; y_ = hed[s]
        A[s] = np.where(y_[..., None], np.clip(S+fark, 0, 255), A[s]); Lb[s] = np.where(y_, A[s] @ np.array([.114, .587, .299], f32), Lb[s]); C[s] = np.where(y_, float((C[s]*m).sum()/n/n), C[s]); adim.append((cy, cx, sy, sx, y_.copy())); bil[s] |= y_; hed[s] &= ~y_
    return oynat(im, adim, r, f, tuy, ton, hed0, bil0, kirp=kirp), adim
def doldur_yakin(im, delik, kaynak=None, pay=90, k=4, **a):
    """deliğin çevresine kırparak doldurur (hızlı)"""
    ys, xs = np.nonzero(delik); p = int(pay*k)
    if a.get('kes_') is None: buyuk = len(ys)/k/k > 9000; a['kes_'] = 1 if buyuk else 2; a['ara'] = (a.get('ara') or 130)//(2 if buyuk else 1)+(30 if buyuk else 0)
    y0, y1, x0, x1 = max(0, ys.min()-p), min(im.shape[0], ys.max()+p), max(0, xs.min()-p), min(im.shape[1], xs.max()+p); y0 -= y0 % k; x0 -= x0 % k; s = np.s_[y0:y1, x0:x1]; g = a.pop('sinir', None); o = im.copy(); q, ad = doldur(im[s], delik[s], None if kaynak is None else kaynak[s], k=k, sinir=None if g is None else g[s], **a); o[s] = q; return o, ad
def oynat(im, adim, r, f, tuy, ton, hed0, bil0, ince=True, kirp=45):
    """adımları k ölçeğinde yeniden oynatır: önce ton düzeltmesini (Poisson) arama ölçeğinde çözer, sonra yamaları yarım piksel hizayla ve yumuşak kenarla koyar"""
    from scipy.sparse import coo_matrix; from scipy.sparse.linalg import splu
    F = 1/f; H, W = hed0.shape; A = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA).astype(f32); lab = np.full((H, W), -1, np.int32); dy = np.zeros((H, W), np.int32); dx = dy.copy()
    for i, (cy, cx, sy, sx, y_) in enumerate(adim): s = np.s_[cy-r:cy+r+1, cx-r:cx+r+1]; lab[s][y_] = i; dy[s][y_] = sy-cy; dx[s][y_] = sx-cx
    ys, xs = np.nonzero(lab >= 0); no = np.full((H, W), -1, np.int64); no[ys, xs] = np.arange(len(ys)); n = len(ys); kay = lambda y, x, ddy, ddx: A[np.clip(y+ddy, 0, H-1), np.clip(x+ddx, 0, W-1)]; Pp = kay(ys, xs, dy[ys, xs], dx[ys, xs]); I, J, V = [], [], []; dia = np.zeros(n); b = np.zeros((n, 3))
    for ay, ax in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        y2, x2 = ys+ay, xs+ax; ok = (y2 >= 0) & (y2 < H) & (x2 >= 0) & (x2 < W); y2c, x2c = np.clip(y2, 0, H-1), np.clip(x2, 0, W-1); q = no[y2c, x2c]; Sa = kay(y2, x2, dy[ys, xs], dx[ys, xs]); va = Sa-Pp; ic = ok & (q >= 0); Sb = kay(y2, x2, dy[y2c, x2c], dx[y2c, x2c]); vb = Sb-kay(ys, xs, dy[y2c, x2c], dx[y2c, x2c]); v = np.where(ic[:, None], (va+vb)/2, va)
        dis = ok & (q < 0) & bil0[y2c, x2c]; fk = np.abs(np.where(ic[:, None], Sb, A[y2c, x2c])-Sa).max(1); g = 1/(1+(fk/24)**4); g = np.where(ic & (lab[ys, xs] == lab[y2c, x2c]), 1., g)      # çizgi tutmayan dikişte ton bağı kopar
        dia += (ic | dis)*g; I.append(np.nonzero(ic)[0]); J.append(q[ic]); V.append(-g[ic]); b -= v*((ic | dis)*g)[:, None]; b += A[y2c, x2c]*(dis*g)[:, None]
    dia = dia+2e-4; b += 2e-4*Pp; M = coo_matrix((np.r_[np.concatenate(V), dia], (np.r_[np.concatenate(I), np.arange(n)], np.r_[np.concatenate(J), np.arange(n)])), shape=(n, n)).tocsc(); u = splu(M).solve(b); c = np.zeros((H, W, 3), f32); c[ys, xs] = np.clip((u-Pp)*ton, -kirp, kirp)
    o = im.astype(f32).copy(); O = im.shape; T0 = im.astype(f32); bl = cv2.resize(bil0.astype(np.uint8), (O[1], O[0]), interpolation=cv2.INTER_NEAREST); p = r+2; w = int(round((2*p+1)*F))
    for cy, cx, sy, sx, y_ in adim:
        q = np.pad(y_.astype(np.uint8), 2); cc = np.zeros((2*p+1, 2*p+1, 3), f32); a0, b0 = max(0, p-cy), max(0, p-cx); a1, b1 = min(2*p+1, H+p-cy), min(2*p+1, W+p-cx); cc[a0:a1, b0:b1] = c[cy-p+a0:cy-p+a1, cx-p+b0:cx-p+b1]; g = q[..., None].astype(f32); kw = cv2.GaussianBlur(q.astype(f32), (0, 0), 1.6)[..., None]; cc = np.where(g > 0, cc, cv2.GaussianBlur(cc*g, (0, 0), 1.6)/np.maximum(kw, 1e-3)); cc = cv2.resize(cc, (w, w), interpolation=cv2.INTER_LINEAR)
        a = cv2.resize(q.astype(f32), (w, w), interpolation=cv2.INTER_LINEAR); a = cv2.GaussianBlur(a, (0, 0), tuy*F); a = np.clip((a-.15)/.5, 0, 1); Y0, X0, SY, SX = [int(round((v-p)*F)) for v in (cy, cx, sy, sx)]
        if ince and F > 1 and Y0 >= 0 and X0 >= 0 and Y0+w <= O[0] and X0+w <= O[1]:
            e = int(np.ceil(F*.75)); a0, b0 = max(0, SY-e), max(0, SX-e); R = T0[a0:SY+w+e, b0:SX+w+e]; m = bl[Y0:Y0+w, X0:X0+w]
            if m.sum() > 60 and R.shape[0] > w and R.shape[1] > w: q2 = cv2.matchTemplate(R, o[Y0:Y0+w, X0:X0+w]-cc, cv2.TM_SQDIFF, mask=np.repeat(m[..., None].astype(f32), 3, 2)); gy, gx = np.mgrid[0:q2.shape[0], 0:q2.shape[1]]; q2 = q2*(1+.01*np.hypot(gy+a0-SY, gx+b0-SX)); j = int(np.argmin(q2)); SY, SX = a0+j//q2.shape[1], b0+j % q2.shape[1]
        a0, b0 = max(0, -Y0, -SY), max(0, -X0, -SX); a1, b1 = min(w, O[0]-Y0, O[0]-SY), min(w, O[1]-X0, O[1]-SX)
        if a1 <= a0 or b1 <= b0: continue
        al_ = a[a0:a1, b0:b1, None]; t = o[Y0+a0:Y0+a1, X0+b0:X0+b1]; t += (np.clip(T0[SY+a0:SY+a1, SX+b0:SX+b1]+cc[a0:a1, b0:b1], 0, 255)-t)*al_; bl[Y0+a0:Y0+a1, X0+b0:X0+b1] |= (a[a0:a1, b0:b1] > .5).astype(np.uint8)
    return np.clip(o+.5, 0, 255).astype(np.uint8)
