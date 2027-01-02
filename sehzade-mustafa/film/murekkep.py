"""Mürekkep ve boya, âharlı kâğıt üstünde. Tek fizik: tuval bir saydamlık haritasıdır; boyanmayan yer kâğıdın kendi akıdır.
Son geçişte boya kâğıdın lifine çöker, kenarında koyulaşır, mürekkep hafifçe yürür, altın ışıkla döner."""
import os; os.environ.setdefault('NUMBA_NUM_THREADS', '4')
import math, numpy as np, skia, cv2
from numba import njit, prange
W, H = 1920, 1080
YER = os.path.dirname(os.path.abspath(__file__)); ONB = os.environ.get('ZK_ONBELLEK', '/tmp/claude-0/s/095840449256/scratchpad/mustafa/onb'); os.makedirs(ONB, exist_ok=True)
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def kar(a, b, u): u = max(0., min(1., u)); return tuple(a[i]*(1-u)+b[i]*u for i in range(3))
def sm(t, a=0., b=1.): u = (t-a)/(b-a) if b != a else float(t >= a); u = max(0., min(1., u)); return u*u*(3-2*u)
def ln(t, a, b): return max(0., min(1., (t-a)/(b-a)))
def renk(c, a=1.): return skia.Color(*(int(max(0, min(255, v))) for v in c[:3]), int(255*max(0., min(1., a))))
def rg(*a): return np.random.default_rng([int(q) & 0xffffffff for q in a])
# ---- boyalar (kâğıdın üstünde görünen tonlar)
AK = (255, 255, 255); MUREKKEP = rgb('1d1715'); SEPYA = rgb('4a3524'); DUMAN = rgb('8f877c'); KULRENGI = rgb('c9c1b2'); KIRLI = rgb('e6dac3')
LAL, NAR, GUL, SOMON = rgb('b02a22'), rgb('7c1a1c'), rgb('e2a79a'), rgb('dc8a6a')
LACIVERT, GOK, BUZ = rgb('22386a'), rgb('7fa3c4'), rgb('c9dae2')
ZUMRUT, CIMEN, CAGLA = rgb('2f6650'), rgb('86a866'), rgb('c5d4a4')
SAFRAN, HARDAL, KUM = rgb('e3a63c'), rgb('b9813a'), rgb('e7cf9f')
LILA, MOR = rgb('b9a4c4'), rgb('5d4470'); TEN = rgb('f3d3b3')
# ---- dokular
def _gur(n, s, r, s2=None):
    fy, fx = np.fft.fftfreq(n)[:, None], np.fft.fftfreq(n)[None]; a = np.fft.ifft2(np.fft.fft2(r.standard_normal((n, n)))*np.exp(-2*np.pi**2*((s*fx)**2+((s2 or s)*fy)**2))).real; return (a/a.std()).astype(np.float32)
def _dokular():
    f = os.path.join(ONB, 'kagit2.npz')
    if os.path.exists(f): z = np.load(f); return {k: z[k] for k in z.files}
    r = np.random.default_rng(1553); n = 2048; lif = np.zeros((n, n), np.float32)
    for _ in range(5200):                                                                # kâğıdın lifleri
        x, y = r.integers(0, n, 2); a = r.uniform(0, 6.28); L = r.uniform(8, 42); k = r.normal(0, .5); P = np.array([[x+L*u*math.cos(a+k*u), y+L*u*math.sin(a+k*u)] for u in np.linspace(0, 1, 7)], np.int32); cv2.polylines(lif, [P], False, float(r.uniform(.3, 1.)*r.choice((-1, 1))), 1, cv2.LINE_AA)
    lif = cv2.GaussianBlur(lif, (0, 0), .7); tane = .6*_gur(n, .9, r)+.5*_gur(n, 2.1, r)+1.6*lif; tane /= tane.std()
    leke = .6*_gur(n, 60, r)+.5*_gur(n, 22, r)+.25*_gur(n, 9, r); leke /= leke.std()
    dx, dy = 1.1*_gur(n, 16, r)+.35*_gur(n, 2.4, r), 1.1*_gur(n, 16, r)+.35*_gur(n, 2.4, r)
    al = .7*_gur(n, 2.2, r)+.9*_gur(n, 6, r, 3.); al /= al.std()                          # altın ezmesinin fırça izi
    o = dict(k=np.stack([tane, leke, dx, dy, al], -1).astype(np.float32)); np.savez(f, **o); return o
K = _dokular()['k']; _N = K.shape[0]
SO = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear); KNO, KIC = skia.kNormal_BlurStyle, skia.kInner_BlurStyle; CARP = skia.BlendMode.kMultiply
def bul(s, st=KNO): return skia.MaskFilter.MakeBlur(st, max(.3, s))
def _p(**k): return skia.Paint(AntiAlias=True, **k)
def kalemle(p, w, uc=skia.Paint.kRound_Cap): p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeCap(uc); p.setStrokeJoin(skia.Paint.kRound_Join); return p
class Tuval:
    """C: boya (saydamlık haritası, ak = boyasız). A: altın (R)."""
    def __init__(s, S=1., w=W, h=H, saydam=False):
        s.S, s.w, s.h, s.saydam = S, w, h, saydam; s.q = (max(1, int(round(w*S))), max(1, int(round(h*S)))); I = lambda: skia.Surface.MakeRaster(skia.ImageInfo.Make(*s.q, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType)); s.yu = [I(), I()]; s.k = [y.getCanvas() for y in s.yu]; s.C, s.A = s.k; s.alt = saydam
        for c in s.k: c.clear(0); c.scale(S, S)
        if not saydam: s.C.clear(skia.ColorWHITE); s.A.clear(skia.ColorBLACK)
    def save(s): [c.save() for c in s.k]
    def restore(s): [c.restore() for c in s.k]
    def tasi(s, x, y): [c.translate(x, y) for c in s.k]
    def don(s, a): [c.rotate(math.degrees(a)) for c in s.k]
    def olc(s, x, y=None): [c.scale(x, x if y is None else y) for c in s.k]
    def ekle(s, m): [c.concat(m) for c in s.k]
    def kirp(s, p): [c.clipPath(p, True) for c in s.k]
    def kat(s, a): [c.saveLayerAlpha(None, int(255*max(0., min(1., a)))) for c in s.k]
    def olcek(s): m = s.C.getTotalMatrix(); return math.sqrt(abs(m.getScaleX()*m.getScaleY()-m.getSkewX()*m.getSkewY()))/s.S
    def boya(s, p, c, a=1., blur=0., ton=None):
        """Örten boya. ton: (x0,y0,x1,y1,renk2) doğrusal ya da ('r',x,y,r,renk2) merkezden."""
        q = _p(Color=renk(c, a))
        if ton is not None: q.setShader(skia.GradientShader.MakeRadial((ton[1], ton[2]), ton[3], [renk(ton[4]), renk(c)]) if ton[0] == 'r' else skia.GradientShader.MakeLinear([(ton[0], ton[1]), (ton[2], ton[3])], [renk(c), renk(ton[4])])); q.setAlphaf(a)
        if blur: q.setMaskFilter(bul(blur))
        s.C.drawPath(p, q)
        if s.alt and not blur: s.A.drawPath(p, _p(Color=skia.Color(0, 0, 0, int(255*a))))
    def yika(s, p, c, a=1., blur=0., ton=None):
        """Saydam boya: altındakini koyultur (gölge, allık, sis)."""
        q = _p(Color=renk(kar(AK, c, a)), BlendMode=CARP)
        if ton is not None: q.setShader(skia.GradientShader.MakeRadial((ton[1], ton[2]), ton[3], [renk(kar(AK, ton[4], a)), renk(kar(AK, c, a))]) if ton[0] == 'r' else skia.GradientShader.MakeLinear([(ton[0], ton[1]), (ton[2], ton[3])], [renk(kar(AK, c, a)), renk(kar(AK, ton[4], a))]))
        if blur: q = _p(Color=renk(c, a), BlendMode=CARP, MaskFilter=bul(blur))
        s.C.drawPath(p, q)
    def hat(s, p, c=MUREKKEP, a=1.): s.C.drawPath(p, _p(Color=renk(c, a)))               # fırça izi (hazır yol)
    def kontur(s, p, w=4., c=MUREKKEP, a=1., **k): s.C.drawPath(kontur(p, w, **k), _p(Color=renk(c, a)))
    def desen(s, p, D, x=0., y=0., ol=1., aci=0., a=1.):
        """Kumaş deseni: D = (boya karosu, altın karosu, boy)."""
        m = skia.Matrix(); m.preTranslate(x, y); m.preRotate(math.degrees(aci)); m.preScale(ol/D[3], ol/D[3]); T_ = skia.TileMode.kRepeat
        for c, i in ((s.C, D[0]), (s.A, D[1])):
            if i is not None: c.drawPath(p, _p(Shader=i.makeShader(T_, T_, SO, m), Alphaf=a))
        if D[1] is not None: s.alt = True
    def tel(s, p, c=MUREKKEP, w=1.6, a=1.): s.C.drawPath(p, kalemle(_p(Color=renk(c, a)), w))
    def altin(s, p, a=1., w=0.):
        s.alt = True; q = _p(Color=skia.Color(255, 0, 0, int(255*a))); (kalemle(q, w) if w else None); s.A.drawPath(p, q)
    def koy(s, im, x=0., y=0., S=1., a=1.):
        for c, i in zip(s.k, im):
            if i is None: continue
            c.save(); c.translate(x, y); c.scale(1/S, 1/S); c.drawImage(i, 0, 0, SO, skia.Paint(Alphaf=a)); c.restore()
        if im[1] is not None: s.alt = True
    def resim(s): return [s.yu[0].makeImageSnapshot(), s.yu[1].makeImageSnapshot() if s.alt else None]
    def dizi(s):
        w, h = s.q; o = []
        for y in s.yu: a = np.zeros((h, w, 4), np.uint8); y.readPixels(skia.ImageInfo.Make(w, h, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType), a, w*4, 0, 0); o.append(a)
        return o
# ---- yollar
def yol(P, kapali=False):
    p = skia.Path(); p.addPoly([skia.Point(float(q[0]), float(q[1])) for q in P], kapali); return p
def egri(P, kapali=True, g=1.):
    """Noktalardan geçen yumuşak eğri; (x,y,'s') sivri köşe."""
    Q = [(float(q[0]), float(q[1])) for q in P]; S_ = [len(q) > 2 for q in P]; n = len(Q); p = skia.Path(); p.moveTo(*Q[0]); k = g/6.
    def teg(i):
        if S_[i % n]: return (0., 0.)
        a, b = (Q[(i-1) % n], Q[(i+1) % n]) if kapali else (Q[max(0, i-1)], Q[min(n-1, i+1)]); return ((b[0]-a[0])*k, (b[1]-a[1])*k)
    for i in range(n if kapali else n-1): a, b = Q[i], Q[(i+1) % n]; ta, tb = teg(i), teg(i+1); p.cubicTo(a[0]+ta[0], a[1]+ta[1], b[0]-tb[0], b[1]-tb[1], *b)
    if kapali: p.close()
    return p
_LS = {}
def _ls(n):
    if n not in _LS: _LS[n] = np.linspace(0, 1, n)
    return _LS[n]
def turev(P): d = np.empty_like(P); d[1:-1] = (P[2:]-P[:-2])*.5; d[0] = P[1]-P[0]; d[-1] = P[-1]-P[-2]; return d
def ornek(P, n=40, kapali=False):
    m = skia.PathMeasure(P if isinstance(P, skia.Path) else egri(P, kapali), False); L = m.getLength()/(n-1); g = m.getPosTan; o = [g(L*i) for i in range(n)]; o = [q[0] for q in o if q is not None]
    if not o: q = P[0] if not isinstance(P, skia.Path) else (P.getPoint(0).x(), P.getPoint(0).y()); return np.array([(float(q[0]), float(q[1])+1e-3*i) for i in range(n)])
    return np.array([(q.x(), q.y()) for q in o+[o[-1]]*(n-len(o))])
def serit(P, w):
    P = np.asarray([q[:2] for q in P], float) if not isinstance(P, np.ndarray) else P[:, :2].astype(float); d = turev(P); l = np.hypot(d[:, 0], d[:, 1]); l[l < 1e-6] = 1e-6; k = np.asarray(w, float)*.5/l; N_ = np.stack([-d[:, 1]*k, d[:, 0]*k], 1); p = skia.Path(); p.addPoly([skia.Point(*q) for q in np.concatenate([P+N_, (P-N_)[::-1]]).tolist()], True); return p
def ara_(Q, t): L = max(0., min(1., t))*(len(Q)-1); k = min(len(Q)-2, int(L)); return Q[k]+(Q[k+1]-Q[k])*(L-k)     # nokta dizisinde t oranındaki yer; adım adım değil, sürekli
def kes_(Q, w, t): L = max(.02, min(1., t)*(len(Q)-1)); k = min(len(Q)-2, int(L)); f = max(.02, L-k); return np.vstack([Q[:k+1], Q[k]+(Q[k+1]-Q[k])*f]), np.append(w[:k+1], w[k]+(w[k+1]-w[k])*f)     # çizginin baştan t kadarı
def firca(P, w, uc=(.15, .05), n=26, us=.75, bas=None, t=1.):
    """Fırça vuruşu: iner, basar, kalkar. uc: iki uçtaki kalınlık payı. t<1: çizgi çizilirken."""
    Q = ornek(P, n); u = _ls(n); z = np.sin(np.pi*np.clip(u, .0, 1))**us if bas is None else np.interp(u, np.linspace(0, 1, len(bas)), bas); z = np.maximum(z, uc[0]*(1-u)+uc[1]*u)
    if t < 1: return serit(*kes_(Q, w*z, t))
    return serit(Q, w*z)
def kontur(p, w, adim=7., uc=.5, aci=.8, tohum=3, en=26):
    """Hazır bir yolun çevresini kamış kalemle çizer: kalınlık çizginin yönüyle değişir."""
    o = skia.Path(); m = skia.PathMeasure(p, False); r = rg(tohum, 9)
    while True:
        L = m.getLength()
        if L > 2:
            n = int(max(en if L > 60 else 10, min(260, L/adim))); Q = np.array([(q[0].x(), q[0].y()) for q in (m.getPosTan(L*i/(n-1)) for i in range(n)) if q is not None]); d = turev(Q); k = m.isClosed()
            if k: d[0] = d[-1] = Q[1]-Q[-2]
            t = np.arctan2(d[:, 1], d[:, 0]); z = uc+(1-uc)*np.abs(np.sin(t-aci)); u = np.linspace(0, 2*np.pi, len(Q)); f = r.uniform(0, 6.28, 2); z *= 1+.13*np.sin(3*u+f[0])+.09*np.sin(7*u+f[1])
            if not k: z *= np.clip(np.minimum(u, 2*np.pi-u)/.35, .12, 1)
            l = np.hypot(d[:, 0], d[:, 1]); l[l < 1e-6] = 1e-6; N_ = np.stack([-d[:, 1]/l, d[:, 0]/l], 1)*(w*.5*z)[:, None]
            if k: a = skia.Path(); a.addPoly([skia.Point(*q) for q in (Q+N_).tolist()], True); a.addPoly([skia.Point(*q) for q in (Q-N_)[::-1].tolist()], True); o.addPath(a)
            else: o.addPoly([skia.Point(*q) for q in np.concatenate([Q+N_, (Q-N_)[::-1]]).tolist()], True)
        if not m.nextContour(): break
    return o
def daire(x, y, r, ry=None): return skia.Path().addOval(skia.Rect.MakeLTRB(x-r, y-(ry or r), x+r, y+(ry or r)))
def dik(x0, y0, x1, y1, r=0): return skia.Path().addRoundRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)
def tum(): return skia.Path().addRect(skia.Rect.MakeLTRB(-600, -600, W+600, H+600))
def topla(L):
    p = skia.Path(); [p.addPath(q) for q in L]; return p
def kes(a, b, op=skia.kIntersect_PathOp): return skia.Op(a, b, op) or skia.Path()
# ---- son geçiş
@njit(cache=True, fastmath=True, parallel=True)
def _son(T, B, G, KK, kag, DM, tane, leke, kenar, ox, oy, S, lx, koyu, cer):
    h, w = T.shape[:2]; n = KK.shape[0]; o = np.empty((h, w, 3), np.uint8); dh, dw = DM.shape
    for y in prange(h):
        for x in range(w):
            doy = DM[y % dh, x % dw]; ky = int(y/S+oy) % n; kx = int(x/S+ox) % n; ta, le, _, _, al = KK[ky, kx]
            yy = (y/S+oy)*.5; xx = (x/S+ox)*.5; l2 = KK[int(yy) % n, int(xx) % n, 1]
            d0 = T[y, x, 0]; d1 = T[y, x, 1]; d2 = T[y, x, 2]; dm = (d0+d1+d2)/3.
            e = dm-B[y, x]; e = e if e > 0 else e*.35; k = 1+kenar*e/(.35+dm); k *= 1+tane*ta/(1+2.2*dm)+leke*(.6*le+.4*l2)/(1+1.6*dm)
            k = max(.25, k); d0 = (dm+(d0-dm)*doy)*k; d1 = (dm+(d1-dm)*doy)*k; d2 = (dm+(d2-dm)*doy)*k
            p = 1+.011*ta+.012*l2; r = kag[0]*p*math.exp(-d0); g = kag[1]*p*math.exp(-d1); b = kag[2]*p*math.exp(-d2)
            a = G[y, x]
            if a > .004:
                u = (x/S-lx)/520.; v = math.exp(-u*u); s = .68+.045*al+.03*ta+v*(.26+.08*max(0., al)+.03*ta); s = max(.22, s); pr = max(0., s-.92)
                ma = min(1., doy/.30); r = r*(1-a)+a*((.93*ma+.50*(1-ma))*s+pr*.9*ma); g = g*(1-a)+a*((.69*ma+.475*(1-ma))*s+pr*.85*ma); b = b*(1-a)+a*((.27*ma+.43*(1-ma))*s+pr*.55*ma)
            if cer > 0: q = ((x/w-.5)**2*1.0+(y/h-.5)**2*.9); q = 1-cer*max(0., q-.10)*1.7; r *= q; g *= q*.995; b *= q*.985
            o[y, x, 0] = int(max(0., min(1., r*koyu))*255+.5); o[y, x, 1] = int(max(0., min(1., g*koyu))*255+.5); o[y, x, 2] = int(max(0., min(1., b*koyu))*255+.5)
    return o
_LG = -np.log(np.maximum(np.arange(256, dtype=np.float32)/255., .035))                    # saydamlık → yoğunluk
_MP = {}
def _yuru(h, w, S, ox, oy, g):
    a = (h, w, S, round(ox, 1), round(oy, 1), g)
    if a not in _MP:
        if len(_MP) > 2: _MP.clear()
        y = ((np.arange(h)/S+oy).astype(np.int64)) % _N; x = ((np.arange(w)/S+ox).astype(np.int64)) % _N; k = K[y][:, x]; gx, gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); _MP[a] = (gx+k[..., 2]*g*S, gy+k[..., 3]*g*S)
    return _MP[a]
KAGIT = (.985, .952, .880)
def bas_(b, doy=1., tane=.085, leke=.15, kenar=.55, yuru=.95, ofs=(0., 0.), isik=960., koyu=1., cer=.35, kagit=KAGIT, yerel=None):
    """Kâğıda bas. doy: boyanın rengi (0 yalnız mürekkep). ofs: kâğıdın kayması (kamera). isik: altının parladığı yer. yerel: (x, y, rx, ry, doy[, 1]) içinde renk ayrı; altıncı değer 1 ise yalnız kırmızı olan yer, 2 ise yalnız mavi ve açık yerler (koyu duvar değil) renk alır."""
    C, A = b.dizi() if isinstance(b, Tuval) else b; h, w = C.shape[:2]; S = w/W; C = C[..., :3]
    if yuru: mx, my = _yuru(h, w, S, *ofs, yuru); C = cv2.remap(C, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); A = cv2.remap(A[..., 0], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    else: A = A[..., 0]
    T = cv2.LUT(C, _LG); dm = T.mean(-1); kk = cv2.resize(dm, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); B = cv2.resize(cv2.GaussianBlur(kk, (0, 0), 3.2*S), (w, h), interpolation=cv2.INTER_LINEAR)
    DM = np.full((1, 1), doy, np.float32)
    if yerel: x0, y0, rx, ry, d_ = yerel[:5]; X = (np.arange(w, dtype=np.float32)/S-x0)/rx; Y_ = (np.arange(h, dtype=np.float32)/S-y0)/ry; q = np.sqrt(np.maximum(np.abs(X)[None]**6+np.abs(Y_)[:, None]**6, 1e-9))**(1/3.); q = np.clip((1.12-q)/.24, 0, 1); q = q*q*(3-2*q); q = q*(np.clip((1-C[..., 1:].max(-1)/np.maximum(C[..., 0], 1.)-.42)/.22, 0, 1) if yerel[5] == 1 else np.maximum(np.clip((C[..., 2]/np.maximum(C[..., 0], 1.)-1.10)/.14, 0, 1), np.clip((C[..., 1]-92.)/24, 0, 1))) if len(yerel) > 5 else q; DM = (doy+(d_-doy)*q).astype(np.float32)
    return _son(T, B, A.astype(np.float32)/255., K, np.array(kagit, np.float32), DM, float(tane), float(leke), float(kenar), float(ofs[0]+40960), float(ofs[1]+40960), float(S), float(isik), float(koyu), float(cer))
def yaz(f, im): cv2.imwrite(f, im[..., ::-1])
__all__ = [n for n in globals() if not n.startswith('__')]
