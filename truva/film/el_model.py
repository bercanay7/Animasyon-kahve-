"""Eklemli el: gerçek ölçülü el iskeleti (santimetre), uzaklık alanından kabartma; mine boyası için derinlik, yüzey yönü, kontur ve yüzeyde yürüyen çizgi verir.
Yerel eksenler (sağ el): x serçe parmak yanı, y parmak ucuna doğru, z elin sırtı. Bakış: (u sağ, v aşağı, w bize doğru).
Pozlar eski usta çizimlerine bakılarak verildi (Met 654261 kırmızı tebeşir el çalışmaları; Agostino Veneziano, Orestes ve Pylades, CMA 1922.464; Met 338103), çizimlerin kendisi kullanılmadı.
  E = El(poz, tip='erkek', sag=True); G = E.bak(T, yer=(x, y), olcek=5., al=0, eg=0, don=0)  -> Gorunus (derinlik, normal, kimlik, ışık)"""
import math, numpy as np, cv2
f32 = np.float32
V = lambda *q: np.array(q, np.float64)
def birim(v): return v/max(1e-9, float(np.linalg.norm(v)))
def smin(a, b, k): h = np.maximum(k-np.abs(a-b), 0)/k; return np.minimum(a, b)-h*h*k*.25
def _boy(q): return np.sqrt(np.einsum('ij,ij->i', q, q))
def _kon(p, a, b, ra, rb, bel=0.):
    a, ba = a.astype(f32), (b-a).astype(f32); q = p-a; h = np.clip((q @ ba)/(ba @ ba), 0, 1); r = ra+(rb-ra)*h-(bel*np.sin(np.pi*h) if bel else 0.); return _boy(q-h[:, None]*ba)-r
def _kure(p, c, r): return _boy(p-c.astype(f32))-r
def _elips(p, c, r, M=None):
    q = p-c.astype(f32); q = q @ M.astype(f32) if M is not None else q; r = r.astype(f32); k0 = _boy(q/r); k1 = _boy(q/(r*r)); return k0*(k0-1)/np.maximum(k1, 1e-6)
# ---------- ölçüler (cm). uz: üç boğumun boyu, r: kök, orta eklem, uç eklem, uç yarıçapı
TIP = {
 'erkek': dict(mcp=[(-2.75, 9.1, -.05), (-.72, 9.55, .22), (1.25, 9.05, .12), (2.98, 8.1, -.28)], uz=[(4.7, 2.75, 2.15), (5.15, 3.15, 2.25), (4.85, 3.0, 2.2), (3.8, 2.2, 1.95)], r=[(1.08, .95, .79, .60), (1.10, .97, .81, .62), (1.03, .91, .76, .58), (.92, .79, .67, .51)], bel=.09, bas_uz=(4.5, 3.5, 2.85), bas_r=(1.45, 1.18, 1.04, .74), bilek=(3.0, 2.05), tarak=1.0, kiris=.15, bog=1.),
 'kadin': dict(mcp=[(-2.25, 8.5, -.05), (-.60, 8.95, .20), (1.00, 8.5, .10), (2.40, 7.7, -.25)], uz=[(4.9, 2.95, 2.3), (5.35, 3.35, 2.45), (5.05, 3.2, 2.4), (3.95, 2.35, 2.1)], r=[(.90, .765, .63, .42), (.92, .785, .64, .43), (.87, .74, .61, .41), (.77, .645, .53, .35)], bel=.05, bas_uz=(4.2, 3.4, 2.9), bas_r=(1.18, .96, .82, .50), bilek=(2.35, 1.7), tarak=.80, kiris=.07, bog=.5)}
RAHAT = dict(par=[(-5, 22, 32, 14), (-1, 30, 40, 18), (3, 36, 46, 20), (9, 40, 48, 22)], bas=[(-.62, .74, -.28), (-.40, .88, -.26), (-.16, .95, -.27)], tirnak=(-.62, -.10, .78))
class El:
    """poz: par = 4 parmak (açılma, kök, orta, uç bükülmesi; derece; +açılma serçeye doğru), bas = başparmağın üç parçasının yönü, tirnak: başparmağın sırt yönü, bilek = (bükülme, yana yatma)"""
    def __init__(s, poz, tip='erkek', sag=True, kol=9., ekler=()):
        """ekler: bileğe geçen halkalar [(profil [(bilekten uzaklık cm, yarıçap çarpanı)], yuvarlama)]; kimlikleri 6, 7, .. (bileklik, manşet, kolluk)"""
        s.ekler = ekler; s.o = o = dict(TIP[tip]) if isinstance(tip, str) else tip; s.sag = sag; s.poz = poz; s.par = []; s.kol = kol
        for (ac, f1, f2, f3), m, uz, r in zip(poz['par'], o['mcp'], o['uz'], o['r']):
            a = math.radians(ac); y0 = V(math.sin(a), math.cos(a), 0); z = V(0, 0, 1); P = [V(*m)]; D, S = [], []; t = 0.
            for f, L in zip((f1, f2, f3), uz): t += math.radians(f); d = y0*math.cos(t)-z*math.sin(t); D.append(d); S.append(y0*math.sin(t)+z*math.cos(t)); P.append(P[-1]+d*(L if len(D) < 3 else L-r[3]))
            s.par.append(dict(P=P, D=D, S=S, r=r))
        c = V(-1.55*o['tarak'], 1.3, -.95*o['tarak'])+V(*poz.get('kok', (0, 0, 0))); P = [c]; D = [birim(V(*q)) for q in poz['bas']]; S = []
        for i, (d, L) in enumerate(zip(D, o['bas_uz'])): P.append(P[-1]+d*(L if i < 2 else L-o['bas_r'][3])); n = V(*poz.get('tirnak', (-.62, -.1, .78))); S.append(birim(n-d*(n @ d)))
        s.bas = dict(P=P, D=D, S=S, r=o['bas_r']); s.hepsi = s.par+[s.bas]
        for q in s.hepsi: A = np.array(q['P']); q['c'] = (A.min(0)+A.max(0))/2; q['R'] = float(np.linalg.norm(A-q['c'], axis=1).max())+q['r'][0]+.35
        fl, dv = [math.radians(v) for v in poz.get('bilek', (0, 0))]; s.ky = birim(V(-math.sin(dv)*math.cos(fl), -math.cos(dv)*math.cos(fl), -math.sin(fl)))      # önkolun yönü
        kx = birim(np.cross(s.ky, V(0, 0, 1))); s.KM = np.stack([kx, s.ky, birim(np.cross(kx, s.ky))], 1)
    # ---- uzaklık alanı
    def avuc(s, p):
        o = s.o; g = o['tarak']; bx, bz = o['bilek']; KR = [(-1.30, .2, .02), (-.45, .1, .12), (.5, .1, .10), (1.30, .2, -.06)]; d = None; M = np.array([V(*m) for m in o['mcp']])
        for (x, y, z), m, r in zip(KR, M, o['r']): q = _kon(p, V(x*g, y, z*g), m-V(0, .35, .10), 1.42*g, r[0]*1.10, .05); d = q if d is None else smin(d, q, 1.2*g)
        y, rr, kat, _ = s.kolda(p); y = y+1.6; L = np.clip(y, 0, s.kol+1.6); gen = s.gen(L-1.6); dk = (rr-gen)*kat; y_ = y-L; dk = np.where(np.abs(y_) > 1e-4, np.sqrt(np.maximum(dk, 0)**2+y_*y_), dk); d = smin(d, dk, 2.2*g)
        d = smin(d, _elips(p, V(-2.0*g, 3.6, -1.15*g), V(1.45, 2.9, 1.15)*g, _don2(.42)), .9*g); d = smin(d, _elips(p, V(2.05*g, 3.6, -.95*g), V(1.25, 3.2, 1.15)*g), .9*g); d = smin(d, _elips(p, V(0, 7.7, -.85*g), V(3.1*g, 1.5, .8*g)), .8*g)
        d = smin(d, _kure(p, V(1.72*g, -.9, 1.02*g)-V(0, .9, 0)-s.ky*.9, .62*g*o['bog']+.2), .95*g)      # dirsek kemiğinin başı
        for i in range(3):                              # parmak aralarındaki perde deri
            A, B = s.par[i], s.par[i+1]; LA, LB = o['uz'][i][0], o['uz'][i+1][0]
            for u_, ks in ((.10, .98), (.30, .72)): a_, b_ = A['P'][0]+A['D'][0]*LA*u_-A['S'][0]*.12, B['P'][0]+B['D'][0]*LB*u_-B['S'][0]*.12; d = smin(d, _kon(p, a_, b_, A['r'][0]*ks, B['r'][0]*ks, .10), .55)
        t1 = s.bas['P'][1]; d = smin(d, _kon(p, t1*.80+s.bas['P'][0]*.20, V(-1.9*g, 6.6*(.5+.5*g), -.35), .78*g, .72*g, .12), .9*g)      # başparmakla işaret arasındaki perde
        for m, r in zip(M, o['r']):                     # kök boğumları ve sırttaki kirişler
            d = smin(d, _kure(p, m+V(0, -.05, .26*r[0]), r[0]*.80), .70); d = smin(d, _kon(p, V(m[0]*.24, 1.6, 1.10*g), m+V(0, -.35, r[0]*.90), .08, o['kiris']), .62)
        return d
    @staticmethod
    def gen(y): L = y+1.6; u_ = np.clip(L/3.0, 0, 1); return .70+.30*u_*u_*(3-2*u_)+.0024*np.maximum(L-3., 0)**2      # önkolun bilekten geriye kalınlaşması
    def kolda(s, p):
        """önkol koordinatı: (bilekten geriye uzaklık, normal yarıçap, cm/yarıçap, sırttan ölçülen açı)"""
        bx, bz = s.o['bilek']; k = p.astype(f32) @ s.KM.astype(f32); ex, ez = k[:, 0]/bx, k[:, 2]/bz; rr = np.sqrt(ex*ex+ez*ez); return k[:, 1], rr, np.where(rr > 1e-3, np.sqrt((ex*bx)**2+(ez*bz)**2)/np.maximum(rr, 1e-3), bz), np.arctan2(ex, ez)
    def ek(s, p, i, K=None):
        pr, yv = s.ekler[i][:2]; kf = s.ekler[i][2] if len(s.ekler[i]) > 2 else .80; y, rr, kat, _ = K if K is not None else s.kolda(p); Y = np.array([q[0] for q in pr], np.float64); F_ = np.interp(y, Y, [q[1] for q in pr]); a = (rr-F_)*kat*kf; b = np.maximum(Y[0]-y, y-Y[-1]); return np.where((a > -yv) & (b > -yv), np.sqrt(np.maximum(a+yv, 0)**2+np.maximum(b+yv, 0)**2)-yv, np.maximum(a, b))
    def parmak(s, p, i):
        q = s.hepsi[i]; uz = _kure(p, q['c'], q['R']); yk = uz < (1.35 if i < 4 else 1.6); o = uz.copy()
        if not yk.any(): return o
        p = p[yk]; P, S, r = q['P'], q['S'], q['r']; b = s.o['bel']; bg = 1. if i < 4 else .8; d = None
        for j in range(3): e = _kon(p, P[j], P[j+1], r[j], r[j+1], b*(1.15 if j < 2 else .30)); d = e if d is None else smin(d, e, .16)
        for j in (1, 2): n = birim(S[j-1]+S[j]); d = smin(d, _kure(p, P[j]+n*r[j]*.42*bg, r[j]*(.66 if j == 1 else .60)), .24)      # boğum başı: bükülünce köşeli durur
        for j in (0, 1, 2): c = P[j]*(.50 if j else .35)+P[j+1]*(.50 if j else .65)-S[j]*r[j+1]*.26; d = smin(d, _kure(p, c, r[j+1]*.90), .30)      # içteki et yastıkları
        o[yk] = d; return o
    def alan(s, p, sert=False):
        """(uzaklık, kimlik): kimlik 0 avuç ve bilek, 1..4 işaretten serçeye, 5 başparmak"""
        p = p.astype(f32); a = s.avuc(p); D = [s.parmak(p, i) for i in range(5)]; U = np.stack([np.minimum(a, D[i]) if sert else smin(a, D[i], 1.25 if i < 4 else 1.5) for i in range(5)], 1); d, kk = U.min(1), np.stack([a]+D, 1).argmin(1)
        if s.ekler:
            K = s.kolda(p)
            for i in range(len(s.ekler)): e = s.ek(p, i, K); v = e < d; d = np.where(v, e, d); kk = np.where(v, 6+i, kk)
        return d, kk
    def yuzeye(s, c, y, bas=1.6):
        """c noktasından y yönünde dışarı çıkıp yüzeye geri iner (yüzeydeki çizgiler için)"""
        p = c+y*bas; t = np.zeros(len(p))
        for _ in range(16): t = np.minimum(t+s.alan(p-y*t[:, None])[0]*.87, bas)
        return p-y*t[:, None]
    # ---- bakış
    def bak(s, T, yer, olcek=5., al=0., eg=0., don=0., pay=5, kutu=None, isik=(-.52, -.62, .80), k=None, adim=60):
        """T: Tuval; yer: bileğin dünya yeri; olcek: birim/cm; al: ekranda dönüş (+ saat yönü), eg: parmaklar bize (+) ya da öteye (-), don: elin uzun eksende dönüşü. derece. k: hesap sıklığı (px/birim)"""
        a, e, d = [math.radians(v) for v in (al, eg, don)]; B = np.diag([-1. if s.sag else 1., 1., 1.]); Ry = np.array([[math.cos(d), 0, math.sin(d)], [0, 1, 0], [-math.sin(d), 0, math.cos(d)]]); Rx = np.array([[1, 0, 0], [0, math.cos(e), -math.sin(e)], [0, math.sin(e), math.cos(e)]]); Rz = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]]); R = Rz @ Rx @ Ry @ B
        g = Gorunus(); k = k or min(4., T.k); g.E, g.R, g.o, g.yer, g.k = s, R, olcek, V(yer[0], yer[1], 0), k; N = np.vstack([np.vstack(q['P']) for q in s.hepsi]+[s.ky[None]*s.kol, V(0, 0, 0)[None]]); Q = (N @ R.T)*olcek+g.yer
        if kutu is None: r = 1.7*olcek; kutu = (Q[:4*5, 0].min()-r, Q[:20, 1].min()-r, Q[:20, 0].max()+r, Q[:20, 1].max()+r); K_ = Q[20:]; r2 = s.o['bilek'][0]*1.35*olcek; kutu = (min(kutu[0], K_[:, 0].min()-r2), min(kutu[1], K_[:, 1].min()-r2), max(kutu[2], K_[:, 0].max()+r2), max(kutu[3], K_[:, 1].max()+r2))
        x0, y0 = max(T.x0, kutu[0]-pay), max(T.y0, kutu[1]-pay); x1, y1 = min(T.x1, kutu[2]+pay), min(T.y1, kutu[3]+pay); w, h = int((x1-x0)*k)//4*4, int((y1-y0)*k)//4*4; g.x0, g.y0 = x0+.5/k, y0+.5/k; g.h, g.w = h, w
        W0 = Q[:, 2].max()/olcek+3.; son = W0-Q[:, 2].min()/olcek+4.; yn = V(0, 0, -1) @ R
        def yur(X, Y, t, sn, n_, eps): O = np.stack([(X-yer[0])/olcek, (Y-yer[1])/olcek, np.full(len(X), W0)], 1) @ R; D = np.full(len(X), np.nan); K = np.full(len(X), -1, np.int8); return O, _yuru(s, O, yn, t, sn, D, K, n_, eps)
        q = 4; yy, xx = np.mgrid[0:h//q, 0:w//q]; _, (D, K) = yur(xx.ravel()*q/k+g.x0+(q-1)/2/k, yy.ravel()*q/k+g.y0+(q-1)/2/k, np.zeros(xx.size), son, adim, .02)      # kaba tarama
        D = np.where(np.isnan(D), son, D).reshape(h//q, w//q).astype(f32); en = cv2.erode(D, np.ones((3, 3))); vr = en < son-.01; bas = np.repeat(np.repeat(np.where(vr, en-.75, son+1), q, 0), q, 1).ravel(); yy, xx = np.mgrid[0:h, 0:w]; i0 = np.nonzero(bas < son)[0]
        O, (D, K) = yur(xx.ravel()[i0]/k+g.x0, yy.ravel()[i0]/k+g.y0, np.maximum(bas[i0], 0), son, 34, .006); v = K >= 0; i = i0[v]; p = O[v]+yn*D[v, None]; Kv = K[v]; Dv = D[v]
        e_ = .025; J = np.array([(1, -1, -1), (-1, -1, 1), (-1, 1, -1), (1, 1, 1)], np.float64); n = sum(q_[None]*s.alan(p+q_*e_)[0][:, None] for q_ in J); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
        F = lambda v_, z=0.: _yaz(np.full((h*w,)+v_.shape[1:], z, f32), i, v_).reshape((h, w)+v_.shape[1:]); L = birim(V(*isik)) @ R; sy = ((i % w) % 2 == 0) & ((i//w) % 2 == 0); ps, ns = p[sy], n[sy]; ao = np.zeros(len(ps))
        for u, g_ in ((.22, 1.), (.55, .72), (1.1, .46), (2.0, .26)): ao += g_*np.clip((u-s.alan(ps+ns*u, True)[0])/u, 0, 1)
        tg = np.full(len(ps), .10); gl = np.ones(len(ps))
        for _ in range(12): q_ = s.alan(ps+ns*.06+L*tg[:, None])[0]; gl = np.minimum(gl, np.clip(.5+q_/(.26*tg+.06)*.5, 0, 1)); tg += np.clip(q_, .14, .9)
        def yari(v_): A = np.zeros((h//2, w//2), f32); B_ = np.zeros((h//2, w//2), f32); a_, b_ = i[sy]//w//2, i[sy] % w//2; A[a_, b_] = v_; B_[a_, b_] = 1; A, B_ = cv2.GaussianBlur(A, (0, 0), .8), cv2.GaussianBlur(B_, (0, 0), .8); return cv2.resize(A/np.maximum(B_, 1e-3), (w, h), interpolation=cv2.INTER_LINEAR)
        g.kim = F(Kv.astype(f32), -1.).astype(np.int8); g.p = F(p.astype(f32)); g.m = g.kim >= 0; g.w_ = F(W0-Dv, -99.); g.n = F(n @ R.T); g.isik = F(np.clip(n @ L, 0, 1)); g.ao = yari(np.clip(1-ao*.42, 0, 1)); g.gl = yari(gl); g.L = V(*isik); return g
def _yuru(s, O, yn, t, son, D, K, adim, eps):
    akt = np.arange(len(O)); t = t.astype(np.float64).copy()
    for _ in range(adim):
        q, kk = s.alan(O[akt]+yn*t[akt, None]); v = q < eps; D[akt[v]] = t[akt[v]]; K[akt[v]] = kk[v]; t[akt] += np.maximum(q*.88, .004); akt = akt[~v & (t[akt] < son)]
        if not len(akt): break
    if len(akt): q, kk = s.alan(O[akt]+yn*t[akt, None]); v = q < .05; D[akt[v]] = t[akt[v]]; K[akt[v]] = kk[v]
    return D, K
def _yaz(a, i, v): a[i] = v; return a
def _don2(a): c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.]])
class Gorunus:
    """el modelinin bir bakışı. dil: tuval dilimi; m, kim, w_ (cm, bize doğru), n (u, v, w), ao, isik, gl; (x0, y0): ilk pikselin dünya yeri, k: px/birim"""
    def dunya(g, p): q = (np.asarray(p, np.float64) @ g.R.T)*g.o; return q[:, :2]+g.yer[:2], q[:, 2]/g.o
    def ornek(g, A, P): X = ((P-(g.x0, g.y0))*g.k).astype(f32); return cv2.remap(A, X[None, :, 0], X[None, :, 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)[0]
    def gorunur(g, p, pay=.16): P, w = g.dunya(p); return P, (g.ornek(g.w_, P) < w+pay) & (g.ornek(g.m.astype(f32), P) > .5)
    def tuvale(g, T, A, kim=False):
        """görünüş alanını T tuvalinin boyuna ve yerine taşır"""
        M = np.float32([[T.k/g.k, 0, (g.x0-T.x0)*T.k-.5], [0, T.k/g.k, (g.y0-T.y0)*T.k-.5]]); return cv2.warpAffine(A.astype(f32), M, (T.w, T.h), flags=cv2.INTER_NEAREST if kim else cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=-1 if kim else 0)
    def konturlar(g, kimler=None, adim=.8, yum=.9):
        """görünen her parçanın kenarı: [(noktalar (dünya), ağırlık 0..1, kimlik, dış yön)]. Arkası boşsa ya da derinse çizgi tam, parça ele karışıyorsa sıfır"""
        o = []; k = g.k; W = g.w_
        for c in (kimler if kimler is not None else [q for q in range(6+len(g.E.ekler)) if (g.kim == q).any()]):
            M = ((g.kim == c)*255).astype(np.uint8); M = (cv2.GaussianBlur(M, (0, 0), .20*k) > 127).astype(np.uint8); C, _ = cv2.findContours(M, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
            for q in C:
                q = q[:, 0].astype(np.float64); n = len(q)
                if n < 7*k: continue
                r = max(3, int(yum*k)) | 1; pd = np.vstack([q[-2*r:], q, q[:2*r]]); q2 = np.column_stack([cv2.GaussianBlur(pd[:, j:j+1], (1, 4*r+1), r*.55)[2*r:-2*r] for j in (0, 1)]); q2 = q2[::max(1, int(adim*k))]; d = np.gradient(np.vstack([q2[-1:], q2, q2[:1]]), axis=0)[1:-1]; d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); nn = np.stack([-d[:, 1], d[:, 0]], 1)
                al = lambda A, P, z=-99: cv2.remap(A, P[None, :, 0].astype(f32), P[None, :, 1].astype(f32), cv2.INTER_NEAREST, borderMode=cv2.BORDER_CONSTANT, borderValue=z)[0]; s_ = np.sign(np.median(al(M.astype(f32), q2+nn*2)-al(M.astype(f32), q2-nn*2)) or 1); nn = nn*s_; e = .55*k; ic, dis = al(W, q2+nn*e*.6), al(W, q2-nn*e); kd = al(g.kim.astype(f32), q2-nn*e, -1); Ni, Nd = [np.stack([al(g.n[..., j].copy(), P, 0) for j in range(3)], 1) for P in (q2+nn*e, q2-nn*e)]
                bos = dis < -50; D = np.where(bos, 9., ic-dis); el_ = ((kd == 0) & (c < 6)) | ((c == 0) & (kd < 6)); a = np.where(el_ & ~bos, np.clip((D-.42)/.7, 0, 1), np.clip((D-.06)/.30, 0, 1)); kr = np.clip((.80-(Ni*Nd).sum(1))/.5, 0, 1)*(D > -.05); a = np.where(el_ | bos, a, np.maximum(a, .85*kr)); a = np.convolve(np.r_[a[-4:], a, a[:4]], np.ones(5)/5, 'same')[4:-4]; o.append((q2/k+(g.x0, g.y0), a, c, -nn))
        return o
    def yuzey(g, c, y, bas=1.7): return g.E.yuzeye(np.asarray(c), np.asarray(y), bas)
    def halka(g, i, j, t, f0, f1, n=22, egri=0., bas=1.5):
        """i. parmağın j. boğumunda t (0..1) yerinde, sırttan ölçülen f0..f1 açıları (derece) arasında yüzey eğrisi. egri: ortada uca doğru kayma (cm)"""
        q = g.E.hepsi[i]; f = np.radians(np.linspace(f0, f1, n)); d, S = q['D'][j], q['S'][j]; yan = np.cross(d, S); c = q['P'][j]+(q['P'][j+1]-q['P'][j])*t; u = np.linspace(-1, 1, n); C = c+np.outer(egri*(1-u*u), d); Y = np.outer(np.cos(f), S)+np.outer(np.sin(f), yan); return g.yuzey(C, Y, bas)
    def parcala(g, p, pay=.16, en=3):
        """yüzey eğrisinin görünen parçaları (dünya noktaları)"""
        P, v = g.gorunur(p, pay); o, b = [], None; ad = np.linalg.norm(np.diff(P, axis=0), axis=1); sic = np.r_[ad > max(2.6*float(np.median(ad)), .35), True]      # komşu parmağa sıçrayan yerde kesilir
        for i, q in enumerate(np.r_[v, False]):
            if q and b is None: b = i
            if b is not None and (not q or sic[i]):
                e = i if not q else i+1
                if e-b >= en: o.append((P[b:e], (b, e)))
                b = None
        return o
