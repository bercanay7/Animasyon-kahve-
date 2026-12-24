"""156v'yi (kumsal) mineye boyar. boya.py'nin yöntemi ve renkleri; farkları: figürün dış çizgisi tümüyle figürün olur (altın hare kalmaz), çizgiler minedeki gibi incelir,
gök ve deniz gerçek levhadan (Cleveland 1974.40, CC0) alınır, toprağa levhanın çiçekleri serpilir, dolu siyah yerler altın lekeye dönmez, siyah düzeyi levhanın fotoğrafına yakındır.
  boyali = Boya(L4, B)            L4: 4x gri çizgi (uint8), B: bölge listesi (156v.json biçimi)
  boyali.pencere(x0,y0,x1,y1)     -> 4x BGR float 0..1 (baskı birimi); boyali.etiket2: 2x etiket (dış çizgi katılmış)"""
import os, json, functools, numpy as np, cv2
cv2.setNumThreads(1)
from motor import VERI
f32 = np.float32; R = lambda *q: np.array(q, f32); IS = f'{VERI}/k156'; os.makedirs(IS, exist_ok=True)
GB, GH = 1067, 1404                                       # baskının boyu (birim)
ALTIN = (R(.165, .305, .430), R(.385, .615, .760), R(.550, .800, .910)); SIYAH = R(.060, .046, .055)
KUMAS = dict(lacivert=(R(.18, .050, .038), R(.475, .138, .085)), kahve=(R(.040, .070, .18), R(.075, .270, .56)), bordo=(R(.070, .038, .105), R(.165, .110, .330)), turkuaz=(R(.24, .13, .040), R(.64, .46, .13)), koyu=(R(.052, .042, .045), R(.16, .13, .15)), zeytin=(R(.025, .070, .075), R(.10, .265, .285)))
CIZGILI = ('yesil', 'tugla', 'cati', 'tas')                  # altın çizgili zemin sınıfları
lerp = lambda a, b, u: a+(b-a)*u
def yum(x, a, b): u = np.clip((x-a)/(b-a), 0, 1); return u*u*(3-2*u)
def bula(q, s): return cv2.GaussianBlur(q, (0, 0), s) if s > 0 else q
ell = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1,)*2)
# ---------- sabit gürültü alanları: pencere nereden kesilirse kesilsin aynı kalır
@functools.lru_cache(None)
def alan(s, tohum):
    """1x çözünürlükte (birim) yumuşak gürültü, leke boyu s birim"""
    r = np.random.default_rng(tohum); g = bula(r.normal(size=(int(GH/s)+6, int(GB/s)+6)).astype(f32), .9); g = cv2.resize(g, (GB+8, GH+8), interpolation=cv2.INTER_CUBIC); return (g-g.mean())/g.std()
@functools.lru_cache(None)
def karo(s, tohum, sx=None):
    """4x çözünürlükte kendini yineleyen ince gürültü (1024x1024)"""
    r = np.random.default_rng(tohum); g = r.normal(size=(1024, 1024)).astype(f32); g = np.tile(g, (2, 2)); g = cv2.GaussianBlur(g, (0, 0), sigmaX=sx or s, sigmaY=s)[512:1536, 512:1536]; return (g-g.mean())/g.std()
def al(A, x0, y0, w, h, k=4, ip=cv2.INTER_LINEAR): return cv2.warpAffine(A, f32([[k, 0, -x0*k], [0, k, -y0*k]]), (w, h), flags=ip, borderMode=cv2.BORDER_REFLECT)
def al_karo(s, tohum, x0, y0, w, h, sx=None): K = karo(s, tohum, sx); return K[(np.arange(h)+int(y0*4)) % 1024][:, (np.arange(w)+int(x0*4)) % 1024]
# ---------- etiket: boya.etiketle ile aynı havza ayrımı + figürün dış çizgisi
def etiketle(B, L4):
    from skimage.segmentation import watershed
    h, w = L4.shape[0]//2, L4.shape[1]//2; L = cv2.resize(L4, (w, h), interpolation=cv2.INTER_AREA).astype(f32)/255; ham = np.zeros((h, w), np.int32)
    for i, b in enumerate(B): cv2.fillPoly(ham, [np.round(np.array(b['cokgen'], f32)*2).astype(np.int32)], i+1)
    isaret = np.zeros_like(ham)
    for i, b in enumerate(B):
        m = (ham == i+1).astype(np.uint8); a = m.sum()
        if not a: continue
        if b.get('kati'): isaret[m > 0] = i+1; continue
        r = int(np.clip(b.get('oyna', 5)*2, 1, max(1, .22*np.sqrt(a)))); e = cv2.erode(m, ell(r), borderValue=1); isaret[(e if e.any() else m) > 0] = i+1
    bos = cv2.erode((ham == 0).astype(np.uint8), np.ones((13, 13), np.uint8), borderValue=1); isaret[(bos > 0) & (isaret == 0)] = len(B)+1; E = watershed(bula(1-L, .8), isaret); E[E == len(B)+1] = 0; return E.astype(np.int32), L
def temizle(L4):
    """gravür çizgisi: tırtık ve lekeyi alır, büyütücünün gri çamurunu dolu siyaha çevirir. -> (çizgi 0..1, dolu kütle 0..1)"""
    d = 1-cv2.medianBlur(L4, 5).astype(f32)/255; c = yum(bula(d, 1.1), .32, .62); lo = bula(d, 5.); c = np.maximum(c, yum(lo, .60, .76)); b = (c > .45).astype(np.uint8)
    def ufak(m, en):                                      # en'den küçük bağlı parçalar
        n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=4); k = st[:, 4] < en; k[0] = False; return bula(cv2.dilate(k[lab].astype(np.uint8), ell(2)).astype(f32), .8)
    c = c*(1-ufak(b, 70)); yakin = yum(bula(c, 6.), .52, .72); c = np.maximum(c, ufak(1-b, 170)*yakin)      # koyunun içindeki boncuklar kapanır
    return c, yum(bula(c, 8.), .74, .93)
@functools.lru_cache(None)
def cizik(aci, tohum=60):
    """tek yönlü kısa çizik alanı (1024 karo, 4x): sıralaması 0..1 düzgün dağılır. Gerçek levhadaki altın kıl fırçası izinin eşiği"""
    r = np.random.default_rng(tohum+aci); g = np.tile(r.normal(size=(1024, 1024)).astype(f32), (2, 2)); n = 25; y, x = np.mgrid[-n:n+1, -n:n+1].astype(f32); a = aci*np.pi/NYON; u, v = x*np.cos(a)+y*np.sin(a), -x*np.sin(a)+y*np.cos(a)
    f = lambda sb, sd: (lambda q: q/q.sum())(np.exp(-(u/sb)**2/2-(v/sd)**2/2)); g = cv2.filter2D(g, -1, (f(2.9, .92)-f(5.4, 2.5)).astype(f32))[512:1536, 512:1536]; g = (g-g.mean())/g.std(); return g
NYON = 8
def esik(x0, y0, w, h, gx, gy):
    """kıl çizgili taramanın eşik alanı (pencere başına bir kez). gx, gy: gölgenin eğimi (çizik kıvrımı dik keser)"""
    a = np.mod(np.arctan2(gy, gx)/np.pi, 1)*NYON; i0 = np.floor(a).astype(np.int32) % NYON; t = (a-np.floor(a)).astype(f32); T = np.zeros((h, w), f32); iy, ix = (np.arange(h)+int(y0*4)) % 1024, (np.arange(w)+int(x0*4)) % 1024
    for k in range(NYON):
        m = np.where(i0 == k, 1-t, np.where((i0+1) % NYON == k, t, 0)).astype(f32)
        if m.any(): T += m*cizik(k)[iy][:, ix]
    T /= np.sqrt((1-t)**2+t*t); e = .5*(1+cv2.erf(T/np.sqrt(2.)) if hasattr(cv2, 'erf') else 1+_erf(T/np.float32(1.41421)))      # normal -> 0..1
    return e.astype(f32)
def nokta(cov, e): return yum(cov*1.02-e, -.055, .085)      # altın yaldız: kapsam cov -> levhadaki gibi kısa, düzensiz çizikler; dolu yerde koyu delikler
def ince_tarama(x0, y0, w, h, p=12.6):
    """levhanın koyu yeşilindeki kıl gibi yatay altın çizgiler: öbek öbek, kesik"""
    yy = (np.arange(h, dtype=f32)+y0*4)[:, None]+al(alan(46, 81), x0, y0, w, h)*9+al(alan(13, 82), x0, y0, w, h)*1.6; f = yy/p; i = np.floor(f); u = np.abs(f-i-.5)*p; K = karo(1., 83, 34.); xi = ((np.arange(w)+int(x0*4)) % 1024)[None]; b = K[(i.astype(np.int64)*37+11) % 1024, xi]; k = .75+.35*np.clip(b, -1, 1.5); return yum(k+.55-u, 0, .9)*yum(b, -.15, .75)*yum(al(alan(30, 84), x0, y0, w, h), -.55, .75)
def kp_dol(k, sl, h, w): O = np.zeros((h, w), f32); O[sl] = k[..., 0]; return O
def _erf(x): t = 1/(1+.3275911*np.abs(x)); return np.sign(x)*(1-(((((1.061405429*t-1.453152027)*t)+1.421413741)*t-.284496736)*t+.254829592)*t*np.exp(-x*x))
def disari(E, L, B, R_=1.5, ac=1.):
    """figür bölgeleri, altın çizgili zemine bakan yandaki siyah dış çizgiyi içine alır"""
    fig = np.array([0]+[0 if b['sinif'] in CIZGILI+('gok', 'bulut', 'deniz') else 1 for b in B], np.uint8)[E]; koyu = (bula(1-L, .5) > .42).astype(np.uint8); uz, lab = cv2.distanceTransformWithLabels(1-fig, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); bant = ((uz <= R_*2) & (koyu > 0)).astype(np.uint8)
    u = cv2.morphologyEx(np.maximum(fig, bant), cv2.MORPH_OPEN, ell(int(round(ac*2)))); yeni = (u > 0) & (fig == 0); ys, xs = np.where(fig > 0); T = np.zeros(lab.max()+1, np.int32); T[lab[ys, xs]] = E[ys, xs]; O = E.copy(); O[yeni] = T[lab[yeni]]
    hava = np.array([0]+[b['sinif'] in ('gok', 'bulut', 'deniz') for b in B], bool); yer_ = (~hava[O]).astype(np.uint8); uz, lab = cv2.distanceTransformWithLabels(1-yer_, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); g = (uz <= 5) & (koyu > 0) & (yer_ == 0); ys, xs = np.where(yer_ > 0); T = np.zeros(lab.max()+1, np.int32); T[lab[ys, xs]] = O[ys, xs]; O[g] = T[lab[g]]; return O
# ---------- gerçek levhadan alınan dokular (Cleveland 1974.40, CC0)
def _al(x0, y0, x1, y1, k):
    from motor import levha
    L = levha('levha'); q = [c for c in L.d if c[0] == k][0]; K, ox, oy, A, _ = q; return np.ascontiguousarray(A[int((y0-oy)*K):int((y1-oy)*K), int((x0-ox)*K):int((x1-ox)*K)])
@functools.lru_cache(None)
def gok_doku(): return np.load(f'{IS}/gok.npy', mmap_mode='r')      # k_gok.py yazar; baskı 4x, sol üst (0,0)
@functools.lru_cache(None)
def deniz_doku(): return np.load(f'{IS}/deniz.npy', mmap_mode='r')      # k_doku.py yazar; baskı 4x, sol üst (0,330)
@functools.lru_cache(None)
def cicek_doku():
    p = f'{IS}/cicek.npy'; return np.load(p, mmap_mode='r') if os.path.exists(p) else None      # BGRA, 4x; k_doku.py yazar
def altin_renk(n1, n2, n3, u=.52):
    u = np.clip(u+.10*n1+.10*n2+.06*n3, 0, 1)[..., None]; return np.where(u < .5, ALTIN[0]+(ALTIN[1]-ALTIN[0])*u*2, ALTIN[1]+(ALTIN[2]-ALTIN[1])*(u-.5)*2)
class Boya:
    def __init__(s, L4, B, zemin='yesil', cicek=True, yuz=True, etiket=None):
        s.L4, s.B, s.zemin, s.cicek, s.yuz = L4, B, zemin, cicek, yuz; import hashlib
        ozet = hashlib.md5((json.dumps([[b['cokgen'], b['sinif'], b.get('oyna'), b.get('kati')] for b in B])+str(L4[::97, ::89].tobytes()[:20000])).encode()).hexdigest()[:12]; p = f'{IS}/etk_{ozet}.npz'
        if etiket is not None: s.ham2 = s.etiket2 = etiket; L = None
        elif os.path.exists(p): z = np.load(p); s.ham2, s.etiket2, L = z['a'].astype(np.int32), z['b'].astype(np.int32), z['c'].astype(f32)/255
        else: E, L = etiketle(B, L4); s.ham2 = E; s.etiket2 = disari(E, L, B); np.savez(p, a=E.astype(np.int16), b=s.etiket2.astype(np.int16), c=(L*255).astype(np.uint8))
        s.L2 = L
        d1 = 1-cv2.resize(L4, (GB, GH), interpolation=cv2.INTER_AREA).astype(f32)/255; s.yog = bula(d1, 3.4); s.yog2 = bula(d1, 1.7); s.ham1 = cv2.imread(f'{VERI}/tahta/156v.png', 0).astype(f32)/255
        yb = bula(d1, 5.); gx, gy = cv2.Sobel(yb, cv2.CV_32F, 1, 0), cv2.Sobel(yb, cv2.CV_32F, 0, 1); s.gx, s.gy = bula(gx, 2.5)+1e-4, bula(gy, 2.5)-.4e-4; n = np.sqrt(gx*gx+gy*gy)+.035; s.isik = .34+.66*yum(-(gx*.86+gy*.50)/n, -.55, .45)      # ışık sol üstten: altın o yana bakan kenarda
    def pencere(s, x0, y0, x1, y1, pay=34):
        X0, Y0, X1, Y1 = max(0, int(x0)-pay), max(0, int(y0)-pay), min(GB, int(np.ceil(x1))+pay), min(GH, int(np.ceil(y1))+pay); O = s._ciz(X0, Y0, X1, Y1); return O[int(round((y0-Y0)*4)):int(round((y1-Y0)*4)), int(round((x0-X0)*4)):int(round((x1-X0)*4))]
    def _ciz(s, x0, y0, x1, y1):
        h, w = (y1-y0)*4, (x1-x0)*4; B = s.B; d = 1-s.L4[y0*4:y1*4, x0*4:x1*4].astype(f32)/255; E = s.etiket2[y0*2:y1*2, x0*2:x1*2]; yog = np.clip(al(s.yog, x0-.5+.125, y0-.5+.125, w, h)*1.55, 0, 1)
        n1, n2 = al(alan(24, 1), x0, y0, w, h), al(alan(5, 2), x0, y0, w, h); n3 = al_karo(1.3, 3, x0, y0, w, h); fir = al_karo(1.1, 4, x0, y0, w, h, 9.)       # fir: yatay fırça izi
        d, dolu = temizle(s.L4[y0*4:y1*4, x0*4:x1*4]); ince = cv2.erode(d, ell(1)); ince2 = cv2.erode(d, ell(2))      # dolu: çizgi değil, kütle
        cam = (1+.055*np.clip(n1, -2, 2)+.04*np.clip(n2, -2, 2)+.018*n3)[..., None]; O = np.zeros((h, w, 3), f32); S = {}; ALT = altin_renk(n1, n2, n3)
        for i, b in enumerate(B): S.setdefault('dag' if b['ad'].startswith('dag') else b['sinif'], []).append(i+1)
        S.setdefault(s.zemin, []).append(0); acik = bula(1-d, 1.5); gy = (np.arange(h, dtype=f32)/4+y0)[:, None]
        # gölge taramasının arası: altın yalnız aralığın ortasında, ince
        tarama = yum(yog, .10, .47)*np.clip((1.04-yog)/.30, .10, 1); ham1 = al(s.ham1, x0-.375, y0-.375, w, h, ip=cv2.INTER_CUBIC); isik = al(s.isik, x0-.375, y0-.375, w, h); bos = np.clip(tarama*isik*np.clip(1.04+.20*n1+.12*n2, .10, 1.2), 0, .945); GXX, GYY = al(s.gx, x0-.375, y0-.375, w, h), al(s.gy, x0-.375, y0-.375, w, h); ESK = esik(x0, y0, w, h, GXX, GYY); bos = nokta(bos, ESK)*yum(acik, .46, .78)*(1-dolu)
        fig = np.isin(E, [i+1 for i, b in enumerate(B) if b['sinif'] not in CIZGILI+('gok', 'bulut', 'deniz')]).astype(np.uint8); uz = cv2.distanceTransform(1-fig, cv2.DIST_L2, 5); pay = yum(bula(cv2.resize(uz, (w, h), interpolation=cv2.INTER_LINEAR), 1.5)/2, .9, 3.6); ici = bula(cv2.resize(cv2.distanceTransform(fig, cv2.DIST_L2, 5), (w, h), interpolation=cv2.INTER_LINEAR), 1.2)/2; kenar = yum(ici, 1.15, .55); CZ = (d, ince, ince2); CF = tuple(np.maximum(q_, kenar) for q_ in CZ)
        for sn, I in S.items():
            m2 = np.isin(E, I); d, ince, ince2 = CZ if sn in CIZGILI+('dag', 'gok', 'bulut', 'deniz') else CF
            if not m2.any(): continue
            m = cv2.resize(m2.astype(f32), (w, h), interpolation=cv2.INTER_LINEAR); m = np.clip((bula(m, 1.5)-.5)*2.6+.5, 0, 1); ys, xs = np.where(m > 0)
            if not len(ys): continue
            sl = (slice(ys.min(), ys.max()+1), slice(xs.min(), xs.max()+1)); q = lambda A: A[sl][..., None]; D, Y, N, N2, N3, M, C = q(d), q(yog), q(n1), q(n2), q(n3), q(m), cam[sl]
            if sn in ('beyaz', 'ten'):
                ten = sn == 'ten'; ic = cv2.distanceTransform((m[sl] > .5).astype(np.uint8), cv2.DIST_L2, 5)[..., None]; kn = np.exp(-ic/((7. if not ten else 3.4)*4)); g = np.clip(Y*(.86 if not ten else .70)+kn*(.40 if not ten else .30)+.035*N+.03*N2, 0, 1)
                T = lerp(R(.945, .935, .945), R(.56, .50, .52), g**1.05)
                if ten: T = T*lerp(R(1, 1, 1), R(.86, .87, 1.01), np.clip(.45+.45*N2, 0, 1)*.75)
                T = T*(1+.012*N3); k = np.clip(q(ince)*(.62 if not ten else .72)+q(ince2)*.55+D*.10, 0, 1); X = lerp(T, SIYAH*1.35, np.clip(k*1.12, 0, 1)); hm = yum(q(ham1), .22, .74); X = lerp(X, lerp(SIYAH*1.45, R(.60, .54, .56), hm), q(dolu)*np.clip(ic/14-.7, 0, 1)*.90)
            elif sn in KUMAS:
                a, c = KUMAS[sn]; T = lerp(c, a, np.clip(Y*1.30+.10+.13*N+.10*N2, 0, 1))*C*(1+.014*q(fir)+.018*N3); 
                if sn in ('lacivert', 'turkuaz'): T = lerp(T, R(.86, .26, .10) if sn == 'lacivert' else R(.92, .74, .28), yum(q(al_karo(2.2, 41, x0, y0, w, h, 3.4))*.8+N2*.9+Y*2.2, 2.3, 3.2)*.62)
                T = lerp(T, ALT[sl]*C, q(bos)*.92); X = lerp(T, SIYAH, np.clip(q(ince)*.75+D*.45, 0, 1))
            elif sn in CIZGILI+('dag',):
                a, c = dict(dag=(R(.085, .080, .035), R(.200, .205, .085)), yesil=(R(.060, .078, .058), R(.092, .146, .098)), tugla=(R(.088, .052, .100), R(.172, .114, .252)), cati=(R(.050, .050, .13), R(.090, .145, .34)), tas=(R(.032, .058, .095), R(.095, .215, .335)))[sn]
                T = lerp(a, c, np.clip(.60+(.16 if sn == 'yesil' else .24)*N-Y*(.30 if sn == 'yesil' else .40), 0, 1))*C*(1+.022*q(fir)+.03*N3); do = q(dolu); T = lerp(T, a*.62, do*.85)
                if sn in ('tugla', 'cati'): T = lerp(T, R(.235, .235, .500) if sn == 'tugla' else R(.12, .27, .60), yum(q(al_karo(1.15, 71, x0, y0, w, h, 2.1))+.35*N2, 1.15, 2.5)*.50*(1-do))      # folyo ışıltısı
                if sn == 'yesil': T = lerp(T, ALT[sl]*.80, q(ince_tarama(x0, y0, w, h))*q(pay)*(1-do)*.46)
                g = np.clip(q(ince)*.95+q(ince2)*.35-.06, 0, 1)*q(nokta(np.clip(1.10-dolu*1.34, 0, 1.1), ESK))*np.clip(.88+.20*N+.10*N2, .46, 1)*q(pay); X = lerp(T, ALT[sl]*(.98 if sn != 'yesil' else .88), np.clip(g, 0, 1)*(.95 if sn != 'yesil' else .84))
            elif sn == 'gok':
                G = gok_doku(); T = np.zeros((h, w, 3), f32); yy = np.clip(np.arange(h)+y0*4, 0, G.shape[0]-1); T = np.asarray(G[yy.min():yy.max()+1, x0*4:x1*4]).astype(f32)[yy-yy.min()]/255; T = T[sl]*(1+.03*N3); X = lerp(T, R(.80, .66, .58), q(ince)*.10)
            elif sn == 'bulut':
                G = gok_doku(); yy = np.clip(np.arange(h)+y0*4, 0, G.shape[0]-1); T = np.asarray(G[yy.min():yy.max()+1, x0*4:x1*4]).astype(f32)[yy-yy.min()][sl]/255; Y3 = np.clip(al(s.yog2, x0-.375, y0-.375, w, h)[sl][..., None]*1.5, 0, 1)
                ak = q(nokta(kp_dol(np.clip((.50-(Y*.80+Y3*.20))/.17+.10*N2, 0, 1.12), sl, h, w), ESK)); beyaz = lerp(R(.90, .84, .83), R(.70, .56, .50), np.clip(Y*1.6+.12*N+.10*N2, 0, 1))*(1+.02*N3); T = lerp(T*.92, beyaz, ak*.93); X = lerp(T, ALT[sl]*1.02, np.clip(q(ince)*1.05, 0, 1)*.92)
            elif sn == 'deniz':
                G = deniz_doku(); oy = 330*4; yy = np.clip(np.arange(h)+y0*4-oy, 0, G.shape[0]-1); xx = np.clip(np.arange(w)+x0*4, 0, G.shape[1]-1); T = np.asarray(G[yy.min():yy.max()+1, xx.min():xx.max()+1]).astype(f32)[yy-yy.min()][:, xx-xx.min()][sl]/255
                ic = cv2.distanceTransform((m[sl] > .5).astype(np.uint8), cv2.DIST_L2, 5)[..., None]; T = T*(1-.30*np.exp(-ic/14)); X = lerp(T, SIYAH*1.4, np.clip(q(ince)*1.05, 0, 1)*.90)
            elif sn == 'ates': T = lerp(R(.80, .93, 1.0), R(.08, .34, .95), np.clip(Y*1.7+.15*N, 0, 1)); X = lerp(T, R(.05, .07, .55), D*.92)
            elif sn in ('altin', 'sac'):                      # mat yaldız; gölgesi koyu kahve mineyi gösteren kıl çizikleri
                kp = np.clip((1.12 if sn == 'altin' else .92)-(Y*.86 if sn == 'altin' else Y*.90)+.09*N+.06*N2, .10, .962 if sn == 'altin' else .90); ki = q(nokta(kp_dol(kp, sl, h, w), ESK)); u = np.clip((.70 if sn == 'altin' else .60)-Y*.30+.055*N2+.05*N+.018*N3, 0, 1)
                T = np.where(u < .5, ALTIN[0]+(ALTIN[1]-ALTIN[0])*u*2, ALTIN[1]+(ALTIN[2]-ALTIN[1])*(u-.5)*2)*(R(1, 1, 1) if sn == 'altin' else R(.78, .92, 1.0)); X = lerp((R(.050, .080, .165) if sn == 'altin' else R(.045, .095, .215))*C, T, ki*.95); X = lerp(X, SIYAH, np.clip(q(ince)*.8+D*.38, 0, 1))
            elif sn == 'serit': X = lerp(lerp(R(.90, .915, .93), R(.66, .67, .70), np.clip(Y*.45+.05*N2, 0, 1)), SIYAH, np.clip(q(ince)*.7+D*.5, 0, 1))
            else: X = np.zeros((*D.shape[:2], 3), f32)+SIYAH*.55*C      # kara
            O[sl] = O[sl]*(1-M)+X*M
        for i, b in enumerate(B):                             # bölgeye özel renk çarpanı
            if b.get('ton') and not b['ad'].startswith('dag') and (E == i+1).any(): m = bula(cv2.resize((E == i+1).astype(f32), (w, h), interpolation=cv2.INTER_LINEAR), 1.6)[..., None]; O = O*(1-m)+np.clip(O*R(*b['ton']), 0, 1)*m
        if s.cicek and cicek_doku() is not None:               # levhanın çiçekleri: yalnız toprakta, çizginin altında
            c = np.asarray(cicek_doku()[y0*4:y1*4, x0*4:x1*4]).astype(f32)/255; yer = np.isin(E, [0]+[i+1 for i, b in enumerate(B) if b['sinif'] == 'yesil' and not b.get('ton')]).astype(f32); yer = np.clip((bula(cv2.resize(yer, (w, h), interpolation=cv2.INTER_LINEAR), 1.5)-.5)*2.6+.5, 0, 1); a = (np.clip(c[..., 3], 0, 1)*yer)[..., None]; O = O*(1-a)+np.clip(c[..., :3], 0, 1)*a
        if s.yuz:
            import k_yuz; ad2i = {b['ad']: i+1 for i, b in enumerate(B)}; k_yuz.boya(O, x0, y0, lambda ad: np.clip((bula(cv2.resize((E == ad2i.get(ad, -1)).astype(f32), (w, h), interpolation=cv2.INTER_LINEAR), 1.2)-.42)*3.2, 0, 1)*np.clip(1-bula(kenar, .8), 0, 1), [b['ad'] for b in B])
        O = bitir(O, x0, y0); kr = [i+1 for i, b in enumerate(B) if b['ad'] in ('bosluk', 'kapak_ic')]
        if kr and np.isin(E, kr).any(): m = np.clip(bula(cv2.resize(np.isin(E, kr).astype(f32), (w, h), interpolation=cv2.INTER_LINEAR), 2.)*2-1, 0, 1)[..., None]; O = O*(1-m)+R(.030, .024, .028)*m
        return O
def bitir(O, x0, y0):
    """fotoğraf düzeyi: siyah biraz kalkar, ince toz, hafif mercek yumuşaklığı"""
    h, w = O.shape[:2]; O = bula(O, .75); r = np.random.default_rng(77); n = 13000; px, py, pc, pk = (r.uniform(0, GB, n)-x0)*4, (r.uniform(0, GH, n)-y0)*4, r.random(n), r.random(n); ic = (px > 5) & (px < w-6) & (py > 5) & (py < h-6)
    for X, Y, c, k in zip(px[ic], py[ic], pc[ic], pk[ic]):   # camın içindeki zerreler: çoğu bir piksel, ara sıra iri
        r_ = .50+k**5*1.25; ix, iy = int(X), int(Y); g_ = np.exp(-(((np.arange(-4, 5)[None]-(X-ix))**2+(np.arange(-4, 5)[:, None]-(Y-iy))**2)/(r_*r_)).astype(f32))[..., None]*(.34+.50*k); v = O[iy-4:iy+5, ix-4:ix+5]; v[:] = v*(1-g_)+R(*((.50, .66, .78) if c < .5 else (.78, .78, .79) if c < .85 else (.42, .50, .78)))*g_
    return np.clip(O*.925+R(.062, .055, .060), 0, 1)
