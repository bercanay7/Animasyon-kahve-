"""Kurgu motoru. ekle(başlangıç, sahne, geçiş süresi, tür, kam=[(t, x, y, z[, açı])], pen=..)
Sahneler birbirine döner: 'don' taşlar yer değiştirir; 'dal' eski sahnedeki bir pencereden (boşluk, sikke, ağız) yenisine girilir; 'cik' yenisinin içindeki pencereden geri çekilir; 'kay' tezgâhta yan komşuya kayılır."""
from esya import *; from saat import *; import saat
SAHNE = []; _d = {}
def ekle(t0, f, gec=1.8, tur='don', kam=None, pen=None, yon=(1, 0), tohum=None, sinir=(-38, -38, 1958, 1118), **k): SAHNE.append(dict(sinir=sinir, t0=t0, f=f, gec=gec, tur=tur, kam=kam, pen=pen, yon=yon, tohum=tohum if tohum is not None else len(SAHNE)+3, k=k))
def hazirla():
    SAHNE.sort(key=lambda q: q['t0'])
    for q in SAHNE:                                               # duraklar zaman sırasında değilse kamera bir karede sıçrar (kelime araması cümledeki ilk benzeri bulmuştur)
        K = q['kam'] if isinstance(q['kam'], (list, tuple)) else []; assert all(a[0] <= c[0]+1e-6 for a, c in zip(K, K[1:])), (q['f'].__name__, [round(k[0], 2) for k in K])
def _sik(q, x, y, z, a=0.):
    """kamera sahnenin dışını göstermez; q['k']['sinir']: sahnenin sınırı ya da False"""
    B_ = q.get('sinir', (-38, -38, 1958, 1118))
    if B_: hx, hy = 960/z, 540/z; x = min(max(x, B_[0]+hx), B_[2]-hx) if B_[2]-B_[0] > 2*hx else (B_[0]+B_[2])/2; y = min(max(y, B_[1]+hy), B_[3]-hy) if B_[3]-B_[1] > 2*hy else (B_[1]+B_[3])/2
    return kamera(x, y, z, a)
def kam_(q, t):
    K = q['kam'] or [(0, 960, 540, 1.)]
    if callable(K): return _sik(q, *K(t))
    K = [tuple(k)+(0.,)*(5-len(k)) for k in K]
    if t <= K[0][0]: return _sik(q, *K[0][1:5])
    if t >= K[-1][0]: return _sik(q, *K[-1][1:5])
    i = max(j for j, k in enumerate(K) if k[0] <= t); a, c = K[i], K[i+1]; u = ss((t-a[0])/(c[0]-a[0])); return _sik(q, a[1]+(c[1]-a[1])*u, a[2]+(c[2]-a[2])*u, a[3]*(c[3]/a[3])**u, a[4]+(c[4]-a[4])*u)
def karis(A_, B_, u):
    """iki kamera arası: ortadaki nokta ve büyüklük ayrı yürür"""
    f = lambda M: (np.linalg.inv(M)@A(960, 540, 1))[:2]; z = lambda M: math.hypot(M[0, 0], M[1, 0]); r = lambda M: math.atan2(M[1, 0], M[0, 0]); p = f(A_)*(1-u)+f(B_)*u; return kamera(p[0], p[1], z(A_)*(z(B_)/z(A_))**u, r(A_)*(1-u)+r(B_)*u)
def _dal(tA, tB, qa, qb, u, pen):
    """a: dışarıdaki, b: pencerenin içindeki; u 0 -> 1 içeri girer"""
    P = pen(tA) if callable(pen) else pen; KA = kam_(qa, tA); S0 = uygula(KA, P); c0 = (S0.min(0)+S0.max(0))/2; g = max(2., min(np.ptp(S0[:, 0])/W, np.ptp(S0[:, 1])/H)); w = u*u*(3-2*u)*.55+u*.45
    zs = 1.; hed = 1/min(np.ptp(S0[:, 0])/W, np.ptp(S0[:, 1])/H)*1.75; z = hed**w; v = (z-1)/(hed-1) if hed > 1.001 else w; c = c0*(1-v)+A(W/2, H/2)*v; M = tasi(*c)@olc(z)@tasi(-c0[0], -c0[1])
    S1 = uygula(M, S0); k = max(np.ptp(S1[:, 0])/W, np.ptp(S1[:, 1])/H); k = min(1., k); o = (S1.min(0)+S1.max(0))/2; N = tasi(*o)@olc(k)@tasi(-W/2, -H/2); return M@KA, S1, N@kam_(qb, tB)
def cagir(q, t): return list(q['f'](t))
def is_(t, tz=None):
    """o anda çizilecek katmanlar"""
    i = max([j for j, q in enumerate(SAHNE) if q['t0'] <= t+1e-6] or [0]); q = SAHNE[i]; a = q['t0']; c = a+q['gec']
    if i == 0 or t >= c: return [(kam_(q, t), None, cagir(q, t))]
    o = SAHNE[i-1]; u = (t-a)/(c-a)
    if q['tur'] == 'don':
        if i not in _d: _d.clear(); _d[i] = Donus(cagir(o, a), cagir(q, c), tohum=q['tohum'], **q['k'])
        return [(karis(kam_(o, t), kam_(q, t), ss(u)), None, _d[i](u, None if tz is None else (tz-a)/(c-a)))]
    if q['tur'] == 'kay': e = ss(u); y = A(*q['yon']); K = kam_(o, t); L = kam_(q, t); return [(tasi(-e*W*y[0], -e*H*y[1])@K, None, cagir(o, t)), (tasi((1-e)*W*y[0], (1-e)*H*y[1])@L, uygula(tasi((1-e)*W*y[0], (1-e)*H*y[1]), kutu(0, 0, W, H)), cagir(q, t))]
    if q['tur'] == 'dal': KA, P, KB = _dal(t, t, o, q, u, q['pen']); R_ = [(KA, None, cagir(o, t))] if not _dolu(P) else []; return R_+[(KB, P, cagir(q, t))]
    if q['tur'] == 'cik': KA, P, KB = _dal(t, t, q, o, 1-u, q['pen']); R_ = [(KA, None, cagir(q, t))] if not _dolu(P) else []; return R_+[(KB, P, cagir(o, t))]
def _dolu(P): return bool(skia.Path and all(yol_(P).contains(float(x), float(y)) for x, y in [(0, 0), (W, 0), (W, H), (0, H), (W/2, 0), (W/2, H), (0, H/2), (W, H/2)]))
def simdi(t):
    i = max([j for j, q in enumerate(SAHNE) if q['t0'] <= t+1e-6] or [0]); return kam_(SAHNE[i], t)
UST = []     # (t0, t1, f(im, t)) kare üstü yazılar
YUMUSAK = [k/30 for k in (8727, 16948, 18242, 24992, 25611)]          # geçişte büyük bir levhanın öne geçtiği kareler (tekkare.py bulur): iki sıra sekiz karede birbirine karışır
def kare_t(t):
    if not SAHNE or 't0' not in SAHNE[0]: raise SystemExit('sahne yok')
    f_ = (t*.085) % 1.25-.1; p = next((p for p in YUMUSAK if abs(t-p+1/60) < .13), None)
    if p is None: im = kareler(is_(t), isik=f_)
    else: im = cv2.addWeighted(kareler(is_(t, min(t, p-1/30)), isik=f_), 1-ss((t-p+1/60+.13)/.26), kareler(is_(t, max(t, p)), isik=f_), ss((t-p+1/60+.13)/.26), 0)
    for a, c, f in UST:
        if a <= t <= c: im = f(im, t)
    k = ara(t, 0, .8)*(1-ara(t, saat.SON-1.6, saat.SON-.2)); return im if k > .995 else (im*k).astype(np.uint8)
def belir(t, a, c, g=.5): return min(ara(t, a, a+g), 1-ara(t, c-g, c))
def kunye(t0, t1, s, y=170, boy=104): UST.append((t0, t1, lambda im, t: yazi(im, s, y, boy, belir(t, t0, t1), 'Cinzel_900Black.ttf', (250, 240, 214))))
