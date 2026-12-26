"""Sahnelerin ortak dili: kralın başı (kamera), kadının yeri, eller, beneklerin toplanıp dağılması, göz kapağı, sabah."""
from sehir import *; from esya import *; from saat import *
from scipy.optimize import linear_sum_assignment; from scipy.spatial.distance import cdist
CZ = skia.Typeface.MakeFromFile(os.path.dirname(os.path.abspath(__file__))+'/../../kavalci/font/cinzel.ttf')
def anahtar(t, K):
    """[(zaman, dict)] arası yumuşak geçiş; verilmeyen alan öncekinden sürer"""
    d = {}; K2 = []
    for a, q in K:
        d = {**d, **q}
        if K2: a = max(a, K2[-1][0]+.3)                                    # saat değişince anahtarlar yer değiştirebilir; o zaman kamera zıplardı
        K2.append((a, d))
    if t <= K2[0][0]: return dict(K2[0][1])
    for (a, p), (b, q) in zip(K2, K2[1:]):
        if t < b: u = ss((t-a)/(b-a)); return {k: kar(p.get(k, q[k]), q[k], u) for k in q}
    return dict(K2[-1][1])
def kam(t, K, sal=1.):
    """kamera anahtarları + başın küçük salınımı"""
    d = anahtar(t, K); d['yaw'] = d.get('yaw', 0)+sal*(.55*math.sin(t*.43)+.2*math.sin(t*1.13)); d['pitch'] = d.get('pitch', 0)+sal*(.32*math.sin(t*.57+1)+.14*math.sin(t*1.7)); d['roll'] = d.get('roll', 0)+sal*.22*math.sin(t*.37+2); return Kamera(**d)
def onay(t, t0, n=2, g=6.):
    """baş sallama: pitch'e eklenen açı"""
    u = t-t0; return -g*max(0., math.sin(u*2*math.pi/.62))**1. if 0 < u < .62*n else 0.
def kirpma(t, th=0., ara=3.7):
    u = (t+th) % ara; return max(0., 1-abs(u-.09)/.09) if u < .18 else 0.
def yerles(k, X, Y, Z, cm=.080):
    """odadaki yer -> ekranda boyun çukuru ve ölçek (cm: bir çizim biriminin boyu)"""
    x, y, z = k.pr([X, Y, Z]); return x, y, k.f*cm/z
SX, SY, SZ = -12., 103., 120.                                           # Şehrazat'ın yeri
DX, DY, DZ_ = -98., 88., 152.                                         # kardeşinin yeri
def kadin(T, k, t, X=SX, Y=SY, Z_=SZ, **q):
    x, y, s = yerles(k, X, Y, Z_); q.setdefault('kirp', kirpma(t)); q.setdefault('agiz', konus(t)); q.setdefault('don', .22+.05*math.sin(t*.6)); q.setdefault('eg', .012*math.sin(t*.8)+k.k[2]*-.017); q.setdefault('isik', 1.25)
    if y < 1700: sehrazat(T, x, y+2*math.sin(t*1.5), s, t=t, **q)
    return x, y, s
def kardes(T, k, t, X=DX, Y=DY, Z_=DZ_, **q): q.setdefault('rk', DUN_R); q.setdefault('kucuk', 1); q.setdefault('agiz', konus(t, 'D')); q.setdefault('kirp', kirpma(t, 1.9, 4.3)); q.setdefault('don', .45); x, y, s = yerles(k, X, Y, Z_, .070); sehrazat(T, x, y+2*math.sin(t*1.3+1), s, t=t, **q)
ELSIZ = [False]                                                          # I08-I09: sahneler elsiz çizilir, eller bir kez üstte durur
def eller(T, t, poz='kilic', y=0., x=0., isik=1., cik=0., bas=0., par=0., vur=None, it=0., nesne=True, rot=0.):
    """kralın elleri; her planda karenin iki alt köşesinde"""
    if ELSIZ[0]: return
    y = y+3.2*math.sin(t*1.35)+1.6*math.sin(t*.7); x_ = 1.5*math.sin(t*.9)
    if poz in ('kilic', 'tepsi'):
        if nesne: kilic(T, y=y, x=x_, cik=cik, isik=isik, par=par) if poz == 'kilic' else tepsi(T, y=y, isik=isik, t=t)
        ck_ = .8*cik; [parmaklar(T, a, x=-x+(ck_ if a > 0 else 0), y=y, isik=isik, t=t, ust=-17 if poz == 'kilic' else -10) for a in (-1, 1)]
        for a in (-1, 1): avuc_bas(T, a, x=-x+(ck_ if a > 0 else 0), y=y, isik=isik, bas=bas, t=t, it=it if a < 0 else 0.)
    else:
        if poz == 'minder': minder(T, y=y*.5, isik=isik)
        v0 = vur or (0, 0, 0, 0)
        for a in (-1, 1): el_diz(T, a, x=-x, y=y-(24 if poz == 'minder' else 0), isik=isik, t=t, vur=v0 if a > 0 else [.7*q for q in v0], rot=rot)
_E = {}
def eslesme(ad, p):
    """boştaki 1001 benek -> resmin çizgileri (en kısa yol); bir kez hesaplanır"""
    Q = noktalar(p)
    if ad not in _E:
        d = SEH+'/veri/es_'+hashlib.md5((ad+str(np.round(Q[::50]).tolist())).encode()).hexdigest()[:10]+'.npy'
        if os.path.exists(d): _E[ad] = np.load(d)
        else: _E[ad] = linear_sum_assignment(cdist(BOS_D, Q)**1.4)[1]; np.save(d+f'.{os.getpid()}.npy', _E[ad]); os.replace(d+f'.{os.getpid()}.npy', d)
    return Q[_E[ad]]
def _duz(P):
    """3B yer -> masal düzleminde yaklaşık (u, v)"""
    return np.stack([np.clip(P[:, 0], -400, 400), np.where(P[:, 1] > Y1-1, Y1+(Z1-P[:, 2])/TV, P[:, 1])], -1)
BOS_D = _duz(BOS); _h = np.random.default_rng(77).uniform(0, 1, (N_ISIK, 4))
def topla(k, ad, p, u, t, r=1.5):
    """u 0: benekler odada dağınık, 1: resmin çizgilerinde -> ışık katı. Her benek kendi vaktinde yola çıkar, hafif savrulur"""
    if u >= 1.35: return None
    rr = 15*np.sqrt(_h[:, 3]); Q, _ = duvar(eslesme(ad, p)+np.stack([np.cos(_h[:, 2]*6.283)*rr, np.sin(_h[:, 2]*6.283)*rr], -1)); w = np.clip((u*1.45-_h[:, 0]*.45), 0, 1); w = w*w*(3-2*w); P = BOS*(1-w[:, None])+Q*w[:, None]; s = np.sin(np.pi*w)*34; P = P+np.stack([np.cos(_h[:, 1]*6.28+t*1.2)*s, np.sin(_h[:, 2]*6.28+t*1.4)*s, -np.abs(np.sin(_h[:, 3]*6.28))*s*.5], -1)
    return benek(k, P, r, guc=(.85+.15*np.sin(t*3+_h[:, 1]*20))*(1-ss((u-1)/.35)*.999))
def bosta(k, t, g=1., r=1.6, P=None): return benek(k, BOS if P is None else P, r, guc=g*(.8+.2*np.sin(t*1.7+_h[:, 1]*20))) if g > .01 else None
_GUR = None
def un(im, u, t=0.):
    """ışık resmi un gibi dağılır: u 0 bütün, 1 yok; dağılan yer aşağı süzülür"""
    global _GUR
    if u <= 0: return im
    if u >= 1: return im*0
    if _GUR is None: g = np.random.default_rng(3).standard_normal((PH, PW)).astype(f32); g = cv2.GaussianBlur(g, (0, 0), 26*OLC)/.012/OLC**-1*0+cv2.GaussianBlur(g, (0, 0), 20*OLC)*70*OLC*.55+cv2.GaussianBlur(g, (0, 0), max(.6, 2.2*OLC))*7*OLC*.45+g*.10; _GUR = np.clip(.5+g*.30, 0, 1)
    m = np.clip((_GUR-(u*1.35-.2))/.16, 0, 1)[..., None]; M = np.float32([[1, 0, 10*u*OLC], [0, 1, 46*u*u*OLC]]); return cv2.warpAffine(im*m, M, (PW, PH), borderMode=cv2.BORDER_REPLICATE)*(1-u*.35)
def sabah(t, t0, s=1.5): return ss((t-t0)/s)
def kare_(k, T, t, resim=None, ben=None, fener=.9, gun=0., resim_g=3.0, ust=None, ton=1., gece=1., gunrenk=None, leke=1.): return birles(k, T, ben, resim, fener*(1-.85*gun), gun, gece, t, gunrenk, resim_g, ust, leke, ton)
def kare_c(k, L, t, resim=None, ben=None, fener=.9, gun=0., resim_g=3.0, ust=None, ton=1., gece=1., gunrenk=None, leke=1.):
    """kare_ gibi, ama figürler kat kat (Tuval ya da (renk, ışık) dizisi)"""
    f = fener*(1-.85*gun); im, ya = zemin(k, ben, resim, f, gun, gece, t, gunrenk, resim_g, leke)
    for q in L: im = uzerine(im, q, f, gun, gece, t, gunrenk, ya)
    return bitir(im, t, ust, ton)
def yazi_yol(s, boy, x, y, al=0.):
    f = skia.Font(CZ, boy); q = skia.Path(); g = f.textToGlyphs(s); w = f.getWidths(g); X = x-(sum(w)+al*(len(s)-1))/2
    for a, b in zip(g, w):
        p = f.getPath(a)
        if p: q.addPath(p, X, y)
        X += b+al
    return q
def doldur(q, n, th=1):
    """yolun içine eşit aralıklı n nokta (Poisson benzeri)"""
    b = q.getBounds(); r = np.random.default_rng(th); s = skia.Surface(W, H); c = s.getCanvas(); c.clear(0xFF000000); c.drawPath(q, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)); m = s.toarray()[..., 0] > 128; yy, xx = np.nonzero(m); P = np.stack([xx, yy], -1).astype(float); P = P[r.permutation(len(P))[:n*14]]; C = [0]; d = np.full(len(P), 1e9)
    for _ in range(n-1): d = np.minimum(d, ((P-P[C[-1]])**2).sum(1)); C.append(int(np.argmax(d)))
    return P[C]
def ekran_benek(P, r, g=1., renk=(1., .66, .30)):
    """ekran düzleminde benekler (h,w,3)"""
    s, c = _yuzey(); g = np.broadcast_to(np.asarray(g, float), len(P)); r = np.broadcast_to(np.asarray(r, float), len(P))
    for (x, y), a, b in zip(P, g, r):
        if a > .01: c.drawCircle(float(x), float(y), float(b), skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*(float(v) for v in renk), float(min(1., a)))))
    return s.toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)[..., :3].astype(f32)/255

def soldur(im, a): return im if a <= 0 else (im*(1-min(1., a))).astype(np.uint8)
def goz_kirp(t, L, d=.17):
    """kralın göz kırpışları: L anlarında kapak iner kalkar -> 0..1"""
    return max([0.]+[1-abs(t-a)/d for a in L if abs(t-a) < d])

__all__ = [n for n in dir() if not n.startswith('__')]
