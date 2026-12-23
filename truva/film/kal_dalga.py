"""Deniz deliğini gerçek gibi kapatır: kıyıda yarım kalan çizgileri yakalar, soldakini sağdakine uzun ve incelen tek hamleyle bağlar.
deniz_ciz(im4, delik, deniz) -> im4 ; deniz: 1 = deniz (kara sayılmaz)"""
from kal_deniz import *
def _olc(La, k, p, t):      # çizginin kalınlığı (birim)
    n = np.array([-t[1], t[0]]); s = np.arange(-4, 4.01, .25)*k; X = (p[0]*k+n[0]*s).astype(f32)[None]; Y = (p[1]*k+n[1]*s).astype(f32)[None]; v = cv2.remap(La, X, Y, cv2.INTER_LINEAR)[0]; i = len(s)//2; a = i
    while a > 0 and v[a-1] > .4: a -= 1
    b = i
    while b < len(s)-1 and v[b+1] > .4: b += 1
    return float(np.clip((b-a+1)*.25, 1.2, 3.6))
def kiyi_uclari(La, delik, deniz, k):
    """delik çevresinde kesilen çizgiler: [(y, x, yön, kalınlık)] sol ve sağ"""
    q = cv2.GaussianBlur(La, (0, 0), .5*k); gx = cv2.Sobel(q, cv2.CV_32F, 1, 0); gy = cv2.Sobel(q, cv2.CV_32F, 0, 1); a, b, c = [cv2.GaussianBlur(v, (0, 0), 3.*k) for v in (gx*gx, gy*gy, gx*gy)]; th = .5*np.arctan2(2*c, a-b)+np.pi/2
    d = cv2.dilate(delik, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(6*k)+1,)*2)); cs, _ = cv2.findContours(d, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); L, R = [], []; H, W = La.shape
    for C in cs:
        P = C[:, 0].astype(f32); n = len(P)
        if n < 40*k: continue
        s = np.exp(-.5*(np.arange(-8, 9)/3)**2); s /= s.sum(); v = La[P[:, 1].astype(int), P[:, 0].astype(int)]; v = np.convolve(np.r_[v[-8:], v, v[:8]], s, 'valid'); m = int(2.4*k); T = np.roll(P, -10, 0)-np.roll(P, 10, 0); T /= np.maximum(np.linalg.norm(T, axis=1, keepdims=True), 1e-6); N = np.stack([T[:, 1], -T[:, 0]], 1)      # dış yön (saat yönü kontur)
        ar = cv2.contourArea(C, True); N = N if ar < 0 else -N
        # yön denetimi: N dışarı baksın
        test = P+N*3*k; ii = (test[:, 1].astype(int).clip(0, H-1), test[:, 0].astype(int).clip(0, W-1)); N = N if d[ii].mean() < .5 else -N
        for i in range(n):
            j = np.arange(i-m, i+m+1) % n
            if v[i] < .42 or v[i] < v[j].max()-1e-6: continue
            x, y = int(P[i, 0]), int(P[i, 1])
            if not (6 < x < W-7 and 6 < y < H-7) or not deniz[y, x]: continue
            u = np.array([np.cos(th[y, x]), np.sin(th[y, x])]); u = u if u[0] > 0 else -u; f = float(u @ N[i])
            if abs(f) < .16: continue
            (L if f < 0 else R).append((y/k, x/k, u, _olc(La, k, (x/k, y/k), u)))
    f = lambda Q: [q for i, q in enumerate(sorted(Q, key=lambda q: q[0])) if i == 0 or q[0]-sorted(Q, key=lambda q: q[0])[i-1][0] > 3.]
    return f(L), f(R)
def esle(L, R, bos=9.):
    n, m = len(L), len(R); D = np.full((n+1, m+1), 1e9); D[0] = np.arange(m+1)*bos**2; D[:, 0] = np.arange(n+1)*bos**2; Y = np.zeros((n+1, m+1), int)
    for i in range(1, n+1):
        for j in range(1, m+1):
            a, b = L[i-1], R[j-1]; g = max(20., b[1]-a[1]); c = (b[0]-a[0]-.25*g*(a[2][1]/max(a[2][0], .3)+b[2][1]/max(b[2][0], .3)))**2 if b[1] > a[1] else 1e6; o = (D[i-1, j-1]+c, D[i-1, j]+bos**2, D[i, j-1]+bos**2); Y[i, j] = int(np.argmin(o)); D[i, j] = min(o)
    i, j, E = n, m, []
    while i > 0 or j > 0:
        if i > 0 and j > 0 and Y[i, j] == 0: E.append((i-1, j-1)); i -= 1; j -= 1
        elif i > 0 and (j == 0 or Y[i, j] == 1): E.append((i-1, None)); i -= 1
        else: E.append((None, j-1)); j -= 1
    return E[::-1]
def firca(T, P, w, k, uc=(1, 1)):
    """T: örtü (float). P: birim noktalar, w: kalınlık dizisi. uc: 1 → o uç incelir"""
    n = len(P); s = np.linspace(0, 1, n); b = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; w = np.asarray(w)*np.ones(n)
    if uc[0]: w = w*np.clip(b/22, .12, 1)**.6
    if uc[1]: w = w*np.clip((b[-1]-b)/26, .10, 1)**.6
    d = np.gradient(P, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); nn = np.stack([-d[:, 1], d[:, 0]], 1)*(w/2)[:, None]; q = np.vstack([P+nn, (P-nn)[::-1]])*k; m = np.zeros(T.shape, np.uint8); cv2.fillPoly(m, [np.round(q*16).astype(np.int32)], 255, cv2.LINE_AA, 4); np.maximum(T, m.astype(f32)/255, out=T)
def deniz_ciz(im, delik, deniz, k=4, tohum=0, bolme=.4, yasak=None):
    rs = np.random.default_rng(tohum); H, W = delik.shape; dg = cv2.dilate(delik, np.ones((int(4*k)+1,)*2, np.uint8)); _, La = cizgi_ayir(im, k); La = np.clip((La-.12)*1.3, 0, 1)*(dg == 0); L, R = kiyi_uclari(La*1., delik, deniz, k); T = np.zeros((H, W), f32); E = esle(L, R); yol = []
    def egr(a, ta, b, tb, n=60):
        d = np.linalg.norm(b-a); s = np.linspace(0, 1, n)[:, None]; return (2*s**3-3*s**2+1)*a+(s**3-2*s**2+s)*ta*d*.9+(-2*s**3+3*s**2)*b+(s**3-s**2)*tb*d*.9
    tit = lambda P, g: P+np.stack([np.zeros(len(P)), np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, 7), np.r_[0, rs.normal(0, g, 5), 0])], 1)
    es = [(L[i], R[j]) for i, j in E if i is not None and j is not None]
    for a, b in es:
        A, Bq = np.array([a[1], a[0]]), np.array([b[1], b[0]]); P = tit(egr(A, a[2], Bq, b[2]), .7); w = np.linspace(a[3], b[3], 60)*(1+.10*np.interp(np.linspace(0, 1, 60), np.linspace(0, 1, 8), rs.normal(size=8))); D = np.linalg.norm(Bq-A)
        if D > 120 and rs.random() < bolme:
            c = int(60*rs.uniform(.3, .7)); o = int(60*14/D)+2; q = rs.uniform(1.5, 3.2)*rs.choice((-1, 1)); P1 = P[:min(60, c+o)].copy(); P1[-o*2:, 1] += np.linspace(0, q, min(o*2, len(P1))); P2 = P[max(0, c-o):].copy(); P2[:o*2, 1] -= np.linspace(q, 0, min(o*2, len(P2))); firca(T, P1, w[:len(P1)], k, (0, 1)); firca(T, P2, w[-len(P2):], k, (1, 0))
        else: firca(T, P, w, k, (0, 0))
        yol.append(P)
    def akis(p, u, yonu):      # komşu çizgilerden akış yönü
        g = np.zeros(2); t = 0.
        for P in yol:
            i = int(np.argmin(np.abs(P[:, 0]-p[0])))
            if 0 < i < len(P)-1: d = P[i+1]-P[i-1]; d /= np.linalg.norm(d); e = np.exp(-abs(P[i, 1]-p[1])/22); g += e*d; t += e
        return (g+.25*u)/(t+.25)
    for i, j in E:
        if (i is None) == (j is None): continue
        a = L[i] if j is None else R[j]; sg_ = 1 if j is None else -1; p = np.array([a[1], a[0]]); Q = [p]; boy = rs.uniform(60, 130)
        kara = False
        for _ in range(int(400/4)):
            v = akis(p, a[2], sg_); p = p+v/np.linalg.norm(v)*4*sg_; x, y = int(p[0]*k), int(p[1]*k)
            if not (0 <= x < W and 0 <= y < H) or not deniz[y, x]: kara = True; Q.append(p); break
            if not dg[y, x]: break
            Q.append(p)
        Q = np.array(Q)
        if not kara: Q = Q[:max(4, int(boy/4))]      # karşı kıyıda eşi yok: incelerek biter
        if len(Q) > 3: Q = Q if sg_ > 0 else Q[::-1]; firca(T, Q, a[3], k, ((sg_ < 0) and not kara, (sg_ > 0) and not kara)); yol.append(Q)
    # boş kalan yere kısa çizgi
    ys, xs = np.nonzero(cv2.erode(delik, np.ones((int(8*k)+1,)*2, np.uint8)) & deniz)
    for _ in range(900):
        if not len(ys): break
        i = rs.integers(len(ys)); y, x = ys[i], xs[i]; r = int(8.2*k); q = T[max(0, y-r):y+r+1, max(0, x-int(4*k)):x+int(4*k)+1]; q0 = La[max(0, y-r):y+r+1, max(0, x-int(4*k)):x+int(4*k)+1]
        if max(q.max(), q0.max()) > .2: continue
        p = np.array([x/k, y/k]); Q = [p]
        for sg_ in (1, -1):
            c = p.copy(); u = np.array([1., 0.]); n = int(rs.uniform(25, 70)/3)
            for _ in range(n):
                v = akis(c, u, sg_); c = c+v/np.linalg.norm(v)*3*sg_; X, Y = int(c[0]*k), int(c[1]*k); r2 = int(4.*k)
                if not (r2 <= X < W-r2 and r2 <= Y < H-r2) or not deniz[Y, X] or T[Y-r2:Y+r2+1, X].max() > .3 or La[Y-r2:Y+r2+1, X].max() > .3: break
                Q = Q+[c] if sg_ > 0 else [c]+Q
        if len(Q) > 6: Q = np.array(Q); firca(T, Q, rs.uniform(1.7, 2.3), k, (1, 1)); yol.append(Q)
    # zemin: yalnız denizden, çizgisiz; bulutlanma gerçek komşudan
    kn = (deniz > 0) & (delik == 0) & (np.ones((H, W), bool) if yasak is None else yasak == 0) & (cv2.erode(deniz, np.ones((int(9*k)+1,)*2, np.uint8)) > 0); wt = ((La < .06) & kn & (dg == 0)).astype(f32); sc = .5/k; h, w = int(H*sc), int(W*sc); a = cv2.resize(im.astype(f32)*wt[..., None], (w, h), interpolation=cv2.INTER_AREA); b = cv2.resize(wt, (w, h), interpolation=cv2.INTER_AREA); lv = [(a, b)]
    while min(lv[-1][1].shape) > 3: p, q = lv[-1]; lv.append((cv2.pyrDown(p), cv2.pyrDown(q)))
    c = lv[-1][0]/np.maximum(lv[-1][1], 1e-4)[..., None]
    for p, q in lv[-2::-1]: c = cv2.pyrUp(c, dstsize=(q.shape[1], q.shape[0])); r = np.clip(q*4, 0, 1)[..., None]; c = c*(1-r)+p/np.maximum(q, 1e-4)[..., None]*r
    Z = cv2.resize(c, (W, H), interpolation=cv2.INTER_CUBIC)
    e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(4.4*k) | 1, int(6.4*k) | 1)); ys, xs = np.nonzero(delik); kap = cv2.morphologyEx(im, cv2.MORPH_CLOSE, e).astype(f32); kap = cv2.GaussianBlur(kap, (0, 0), 1.5*k); m = (kn & (dg == 0)).astype(f32); s1 = 26*k; f_ = .125; km = cv2.resize(kap*m[..., None], None, fx=f_, fy=f_, interpolation=cv2.INTER_AREA); mm = cv2.resize(m, None, fx=f_, fy=f_, interpolation=cv2.INTER_AREA); al1 = cv2.GaussianBlur(km, (0, 0), s1*f_)/np.maximum(cv2.GaussianBlur(mm, (0, 0), s1*f_), 1e-3)[..., None]; dt = (kap-cv2.resize(al1, (W, H), interpolation=cv2.INTER_LINEAR))*m[..., None]
    bes = None
    for dx in range(-W+1, W, int(12*k)):      # en çok bilinen yeri örten kaydırma(lar)
        for dy in range(-H//2, H//2, int(12*k)):
            y2, x2 = ys[::997]+dy, xs[::997]+dx; ok = (y2 >= 0) & (y2 < H) & (x2 >= 0) & (x2 < W); sk = (m[y2[ok], x2[ok]] > 0).sum()/len(y2); sk -= .0002*(abs(dx)+abs(dy))/k
            if bes is None or sk > bes[0]: bes = (sk, dx, dy)
    M = np.array([[1, 0, -bes[1]], [0, 1, -bes[2]]], f32); dt = np.clip(cv2.warpAffine(dt, M, (W, H), borderMode=cv2.BORDER_REFLECT), -26, 26)
    F = Z+dt; F += cv2.resize(cv2.GaussianBlur(rs.normal(size=(H//2+1, W//2+1)).astype(f32), (0, 0), .8), (W, H))[..., None]*2.6; lo = np.array([36., 31., 34.], f32); T = np.clip(cv2.GaussianBlur(T, (0, 0), .22*k)*1.12, 0, 1)*.96; F = F*(1-T[..., None])+lo*T[..., None]
    g = np.clip(cv2.GaussianBlur((cv2.dilate(delik, np.ones((int(2*k)+1,)*2, np.uint8))).astype(f32), (0, 0), .8*k)*1.6-.2, 0, 1)[..., None]*(deniz > 0)[..., None]; g = np.maximum(g, (T*(deniz > 0)*(cv2.dilate(delik, np.ones((int(7*k)+1,)*2, np.uint8)) > 0))[..., None]); return np.clip(im*(1-g)+F*g, 0, 255).astype(np.uint8), len(L), len(R), len(es)
