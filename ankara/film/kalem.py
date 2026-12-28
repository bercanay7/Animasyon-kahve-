"""Siyah Kalem motoru. Tek fizik: ipek üstünde mürekkep. Her biçim kenarında koyu, içinde açık bir yıkama; üstüne uçları incelen fırça çizgisi.
Ekran 1920x1080 birim, S ölçek. Levha.T kâğıdın geçirgenliği (1 = çıplak kâğıt); biçimler sırayla öncekini örter."""
import numpy as np, cv2, skia
from functools import lru_cache
W, H = 1920, 1080
MUREKKEP = np.array([.86, .93, 1.0], np.float32)       # mürekkebin renk soğurması (hafif sıcak siyah)
def boya(r, g, b): return -np.log(np.clip(np.array([r, g, b], np.float32)/255, .02, 1))
RENK = {'kizil': boya(204, 78, 62), 'mavi': boya(74, 112, 160), 'sari': boya(222, 164, 48), 'yesil': boya(84, 134, 96), 'mor': boya(128, 88, 142), 'turuncu': boya(224, 128, 66),
        'ten': boya(236, 208, 176), 'kir': boya(206, 192, 170), 'boz': boya(168, 152, 132), 'koyu': boya(98, 88, 80), 'ak': boya(247, 238, 222), 'fil': boya(140, 130, 120), 'odun': boya(170, 132, 96)}

def egri(P, kapali=False, n=10):
    """Noktalardan geçen Catmull-Rom eğrisi."""
    P = np.asarray(P, float)
    if len(P) < 3 and not kapali: return P[0]+(P[-1]-P[0])*np.linspace(0, 1, n+1)[:, None]
    Q = np.vstack([P[-1], P, P[0], P[1]]) if kapali else np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]])
    t = np.arange(n)/n; a, b, c, d = Q[:-3, None], Q[1:-2, None], Q[2:-1, None], Q[3:, None]; t = t[None, :, None]
    R = .5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t**2+(3*b-a-3*c+d)*t**3); R = R.reshape(-1, 2)
    return R if kapali else np.vstack([R, P[-1]])
def don(P, o=(0, 0), a=0., s=1., x=0., y=0., ayna=False):
    """Yerelden ekrana: aynala, ölçekle, döndür, taşı."""
    P = np.asarray(P, float).copy()-np.asarray(o, float)
    if ayna: P[:, 0] *= -1
    c, k = np.cos(a), np.sin(a); return P@np.array([[c, k], [-k, c]])*s+[x, y]
def elips(x, y, a, b, r=0., n=36):
    t = np.linspace(0, 2*np.pi, n, endpoint=False); c, k = np.cos(r), np.sin(r); return np.c_[x+a*np.cos(t)*c-b*np.sin(t)*k, y+a*np.cos(t)*k+b*np.sin(t)*c]

@lru_cache(4)
def gurultu(h, w, tohum=3):
    r = np.random.default_rng(tohum); g = np.zeros((h, w), np.float32)
    for k, a in ((1, .30), (3, .34), (11, .36), (60, .5), (220, .6)):
        k = max(1, k*w/1920); q = r.random((int(h/k)+3, int(w/k)+3), dtype=np.float32); g += a*cv2.resize(q, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)[:h, :w]
    g -= g.mean(); return g/g.std()
@lru_cache(4)
def kagit(h, w):
    """Aharlı ipek: atkı çözgü, solgun lekeler, kenara doğru esmerleşme."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); k = 1920/w; g = gurultu(h, w, 9); g2 = cv2.GaussianBlur(gurultu(h, w, 21), (0, 0), 14/k)
    r = np.random.default_rng(5); at = cv2.GaussianBlur(r.random((h, w), np.float32), (0, 0), sigmaX=22/k, sigmaY=.5/k); coz = cv2.GaussianBlur(r.random((h, w), np.float32), (0, 0), sigmaX=.5/k, sigmaY=22/k)
    d = .009*g+.03*g2+.011*(at-at.mean())/at.std()+.009*(coz-coz.mean())/coz.std()
    u = np.maximum(np.abs(x/w-.5)*2, np.abs(y/h-.5)*2); d -= .10*np.clip(u-.72, 0, 1)**1.5*2
    return np.clip(np.array([.905, .835, .715], np.float32)*(1+d[..., None]*np.array([.8, 1., 1.25], np.float32)), 0, 1).astype(np.float32)

class Levha:
    def __init__(s, S=1.):
        s.S = S; s.h, s.w = int(H*S)//2*2, int(W*S)//2*2; s.T = np.ones((s.h, s.w, 3), np.float32); s.g = gurultu(s.h, s.w); s.altin = np.zeros((s.h, s.w), np.float32); s.M = np.eye(2, 3)
    def kam(s, x=960, y=540, z=1., a=0.):
        """Kamera: (x, y) dünyada ekranın ortası, z yakınlık."""
        c, k = np.cos(a)*z*s.S, np.sin(a)*z*s.S; s.M = np.array([[c, -k, 960*s.S-c*x+k*y], [k, c, 540*s.S-k*x-c*y]]); s.z = z; return s
    def e(s, P): P = np.asarray(P, float); return P@s.M[:, :2].T+s.M[:, 2]
    @property
    def b(s): return float(np.hypot(*s.M[:, 0]))
    def maske(s, cok, pay=2):
        """Ekran noktalarından yumuşak kenarlı maske; (m, y0, x0) ya da None."""
        A = np.vstack(cok); x0, y0 = np.floor(A.min(0)-pay).astype(int); x1, y1 = np.ceil(A.max(0)+pay).astype(int); x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, s.w), min(y1, s.h)
        if x1-x0 < 2 or y1-y0 < 2: return None
        m = np.zeros((y1-y0, x1-x0), np.uint8); sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(x1-x0, y1-y0), m, m.strides[0]); c = sf.getCanvas(); c.translate(-x0, -y0); p = skia.Paint(AntiAlias=True)
        for q in cok:
            yol = skia.Path(); yol.addPoly([skia.Point(*map(float, v)) for v in q], True); c.drawPath(yol, p)
        sf.flushAndSubmit() if hasattr(sf, 'flushAndSubmit') else None; return m.astype(np.float32)/255, y0, x0
    def bicim(s, P, renk='kir', yog=1., kenar=.55, gen=26, kont=3.2, kat=(), katg=16, katk=.5, isik=None, kes=None, alfa=1., don_=None, doku=.10, eri=None):
        """P dünyada kapalı çokgen. renk pigment; kenar mürekkebin kenarda birikmesi, gen onun eni; kat içteki kıvrım eğrileri [(noktalar, güç)].
        isik=(dx,dy): kenar gölgesi o yönün tersinde koyulaşır. kes: yalnız bu maskenin içine (önceki biçim)."""
        E = s.e(P); r = s.maske([E], 3)
        if r is None: return None
        m, y0, x0 = r; h, w = m.shape; b = s.b; sl = (slice(y0, y0+h), slice(x0, x0+w))
        if kes is not None:
            km, ky, kx = kes; K = np.zeros((h, w), np.float32); a0, b0 = max(ky, y0), max(kx, x0); a1, b1 = min(ky+km.shape[0], y0+h), min(kx+km.shape[1], x0+w)
            if a1 <= a0 or b1 <= b0: return None
            K[a0-y0:a1-y0, b0-x0:b1-x0] = km[a0-ky:a1-ky, b0-kx:b1-kx]; m = m*K
        g = s.g[sl]; pig = RENK[renk] if isinstance(renk, str) else renk
        def bul(a, sg):
            k = max(1, int(sg/3)); 
            if k == 1: return cv2.GaussianBlur(a, (0, 0), max(sg, .3), borderType=cv2.BORDER_CONSTANT)
            q = cv2.copyMakeBorder(a, 3*k, 3*k, 3*k, 3*k, cv2.BORDER_CONSTANT); q2 = cv2.resize(q, (max(1, q.shape[1]//k), max(1, q.shape[0]//k)), interpolation=cv2.INTER_AREA); q2 = cv2.GaussianBlur(q2, (0, 0), sg/k); return cv2.resize(q2, (q.shape[1], q.shape[0]), interpolation=cv2.INTER_LINEAR)[3*k:-3*k, 3*k:-3*k]
        sg = gen*b*.6; bm = bul(m, sg); en = np.clip((1-bm)*1.9, 0, 1)
        if isik is not None: dx, dy = np.asarray(isik)*sg*1.3; sh = cv2.warpAffine(bm, np.float32([[1, 0, dx], [0, 1, dy]]), (w, h)); en = np.clip(.45*en+1.5*np.clip(bm-sh, 0, 1)+.35*np.clip(1-sh, 0, 1), 0, 1.2)
        ink = kenar*en*(1+.20*g)
        if len(kat):
            K = np.zeros((h, w), np.float32)
            for q, guc in kat:
                rr = s.serit(q, katg*b/s.b*1., uc=(.15, .1), yalniz=True)
                if rr is None: continue
                km, ky, kx = rr; a0, b0 = max(ky, y0), max(kx, x0); a1, b1 = min(ky+km.shape[0], y0+h), min(kx+km.shape[1], x0+w)
                if a1 > a0 and b1 > b0: K[a0-y0:a1-y0, b0-x0:b1-x0] = np.maximum(K[a0-y0:a1-y0, b0-x0:b1-x0], guc*km[a0-ky:a1-ky, b0-kx:b1-kx])
            K = bul(K, katg*b*.42); ink += katk*np.clip(K*1.6, 0, 1.2)*(1+.15*g)
        d = pig*(yog*(1+doku*g))[..., None] if not np.isscalar(yog) else pig*(yog*(1+doku*g))[..., None]
        t = np.exp(-np.clip(d, 0, 9)-np.clip(ink, 0, 4)[..., None]*1.25*MUREKKEP); a = m*alfa
        if eri is not None:                                               # biçim eri[0]'da yok, eri[1]'de tam: gövdeye kaynayan uçlar
            p, q = s.e(np.array(eri, float)); v = (q-p)/(np.sum((q-p)**2)+1e-9); yy, xx = np.ogrid[y0:y0+h, x0:x0+w]; f = np.clip((xx-p[0])*v[0]+(yy-p[1])*v[1], 0, 1); a = a*(f*f*(3-2*f)).astype(np.float32)
        s.altin[sl] *= 1-a; a = a[..., None]; s.T[sl] = s.T[sl]*(1-a)+t*a
        if kont: s.cevre(P, kont, eri)
        if kes is not None: return m, y0, x0
        return m, y0, x0
    def cevre(s, P, en, eri=None):
        """Çevre çizgisi: ışık sol üstten; ışıkta incelir, gölgede kalınlaşır, yer yer kurur."""
        P = np.asarray(P, float); d = np.hypot(*(P-np.roll(P, 1, 0)).T); P = P[d > 1e-6]; Q = np.vstack([P, P[:2]]); D = np.roll(P, -1, 0)-np.roll(P, 1, 0); L = np.hypot(*D.T)+1e-9; N = np.c_[D[:, 1], -D[:, 0]]/L[:, None]
        al = .5*np.sum(P[:, 0]*np.roll(P[:, 1], -1)-np.roll(P[:, 0], -1)*P[:, 1]); N = N if al > 0 else -N; E = s.e(P); Ne = N@s.M[:, :2].T/s.b; k = Ne@np.array([.5, .87]); l = np.cumsum(L)/2
        w = en*(.42+.85*np.clip(.5+.62*k, 0, 1)**1.6)*(1+.22*np.sin(l*.021+P[0, 0])+.12*np.sin(l*.067)); w = np.convolve(np.r_[w[-3:], w, w[:3]], np.ones(7)/7, 'valid')
        if eri is not None: p, q = np.array(eri, float); v = (q-p)/(np.sum((q-p)**2)+1e-9); w = w*np.clip((P-p)@v*1.6-.5, 0, 1)
        i = np.r_[np.arange(len(P)), 0]; r = s._ser(s.e(P+N*w[:, None]*.62)[i], s.e(P-N*w[:, None]*.38)[i])
        if r is None: return
        m, y0, x0 = r; sl = (slice(y0, y0+m.shape[0]), slice(x0, x0+m.shape[1])); a = (m*np.clip(.93-.22*np.clip(-s.g[sl]-.3, 0, 1.5), 0, 1))[..., None]; s.T[sl] = s.T[sl]*(1-a)+np.array([.075, .062, .055], np.float32)*a
    def serit(s, P, en, uc=(.2, .1), oyna=.25, yalniz=False, tohum=0, uclu=None):
        """Eni değişen fırça izi: uç inceliği, yön ve el titremesi. en dünya biriminde."""
        P = np.asarray(P, float); D = np.diff(P, axis=0); L = np.hypot(*D.T); P = P[np.r_[True, L > 1e-6]]
        if len(P) < 2: return None
        D = np.gradient(P, axis=0); N = np.c_[-D[:, 1], D[:, 0]]/(np.hypot(*D.T)[:, None]+1e-9); l = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; u = l/l[-1]; a = np.arctan2(D[:, 1], D[:, 0])
        w = en*(1-oyna+oyna*np.abs(np.sin(a-.6)))*(1+.16*np.sin(l*.031+tohum*2.1)+.10*np.sin(l*.083+tohum))
        w = w*np.clip(uc[0]+(1-uc[0])*np.sin(np.clip(u/.35, 0, 1)*np.pi/2), 0, 1)*np.clip(uc[1]+(1-uc[1])*np.sin(np.clip((1-u)/.35, 0, 1)*np.pi/2), 0, 1); return s._m(P, N, w, en, yalniz)
    def _m(s, P, N, w, en, yalniz):
        A, B = s.e(P+N*w[:, None]/2), s.e(P-N*w[:, None]/2)
        # dilim dilim: kendi üstüne dönen izde boşluk açılmasın
        return s.maske([np.vstack([A, B[::-1]])], 2) if len(P) < 5 else s._ser(A, B)
    def _ser(s, A, B):
        X = np.vstack([A, B]); x0, y0 = np.floor(X.min(0)-2).astype(int); x1, y1 = np.ceil(X.max(0)+2).astype(int); x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, s.w), min(y1, s.h)
        if x1-x0 < 2 or y1-y0 < 2: return None
        m = np.zeros((y1-y0, x1-x0), np.uint8); sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(x1-x0, y1-y0), m, m.strides[0]); c = sf.getCanvas(); c.translate(-x0, -y0); yol = skia.Path(); yol.setFillType(skia.PathFillType.kWinding)
        yol.addPoly([skia.Point(*map(float, v)) for v in np.vstack([A, B[::-1]])], True); c.drawPath(yol, skia.Paint(AntiAlias=True)); return m.astype(np.float32)/255, y0, x0
    def cizgi(s, P, en=3., guc=.92, uc=(.2, .1), renk=None, kuru=.25, kes=None, tohum=0, oyna=.45):
        """Mürekkep çizgisi; renk verilirse boya çizgisi."""
        r = s.serit(P, en, uc, oyna, tohum=tohum)
        if r is None: return
        m, y0, x0 = r; h, w = m.shape; sl = (slice(y0, y0+h), slice(x0, x0+w))
        if kes is not None:
            km, ky, kx = kes; K = np.zeros((h, w), np.float32); a0, b0 = max(ky, y0), max(kx, x0); a1, b1 = min(ky+km.shape[0], y0+h), min(kx+km.shape[1], x0+w)
            if a1 <= a0 or b1 <= b0: return
            K[a0-y0:a1-y0, b0-x0:b1-x0] = km[a0-ky:a1-ky, b0-kx:b1-kx]; m = m*K
        a = (m*np.clip(guc*(1-kuru*np.clip(-s.g[sl]-.5, 0, 1)), 0, 1))[..., None]; t = np.exp(-(np.array([2.6, 2.75, 2.9], np.float32) if renk is None else (RENK[renk] if isinstance(renk, str) else renk))); s.T[sl] = s.T[sl]*(1-a)+t*a
    def yaldiz(s, P, guc=1., kes=None):
        r = s.maske([s.e(P)])
        if r is None: return
        m, y0, x0 = r; sl = (slice(y0, y0+m.shape[0]), slice(x0, x0+m.shape[1])); s.altin[sl] = np.maximum(s.altin[sl]*(1-m), m*guc)
    def leke(s, P, renk, guc=1., sg=30, kenar=.5):
        """Kâğıda sinmiş ıslak renk: içi solgun, sınırında koyu halka."""
        r = s.maske([s.e(P)], int(3*sg*s.b)+3)
        if r is None: return
        m, y0, x0 = r; sl = (slice(y0, y0+m.shape[0]), slice(x0, x0+m.shape[1])); g = s.g[sl]; q = cv2.GaussianBlur(m, (0, 0), sg*s.b*.5)+.07*g*(m+.2); a = np.clip((q-.42)/.10, 0, 1); hal = np.exp(-((q-.50)/.07)**2)
        d = RENK[renk] if isinstance(renk, str) else renk; s.T[sl] *= np.exp(-d*(guc*a*(.55+.10*g)+kenar*guc*hal*a)[..., None])
    def yikama(s, D):
        """D (h,w): serbest mürekkep yoğunluğu."""
        s.T *= np.exp(-np.clip(D, 0, 4)[..., None]*MUREKKEP)
    def bitir(s, isik=.35, golge=None):
        im = kagit(s.h, s.w)*s.T
        if s.altin.max() > .01:
            x = np.linspace(0, 1, s.w, dtype=np.float32)[None]; y = np.linspace(0, 1, s.h, dtype=np.float32)[:, None]; p = np.exp(-((x+.35*y-isik*1.35)/.16)**2); g = s.g; a = s.altin[..., None]
            al = np.array([.80, .57, .20], np.float32)*(.86+.05*g[..., None])+np.array([.34, .30, .20], np.float32)*(p*(1+.25*g))[..., None]; im = im*(1-a)+np.clip(al, 0, 1)*a*np.clip(s.T[..., :1]*1.25, .12, 1)
        return (np.clip(im, 0, 1)*255+.5).astype(np.uint8)
