"""Fener motoru. Tek bir gece odası, tek bir delikli fener. Bütün masallar aynı 1001 ışık beneğiyle çizilir.
Her yüzey üç ışıkla aydınlanır: gece (hep var), fener (sıcak), gün (soluk; masalı siler).
Boya iki kata konur: A yüzeyin kendi rengi, L o noktaya düşen (fener, gün, kendi parıltısı)."""
import skia, numpy as np, cv2, math, os, hashlib, inspect
cv2.setNumThreads(2)
from contextlib import contextmanager
W, H = 1920, 1080; f32 = np.float32; OLC = float(os.environ.get('OLC', 1)); PW, PH = round(W*OLC), round(H*OLC)
N_ISIK = 1001
ss = lambda u: (lambda v: v*v*(3-2*v))(min(1., max(0., u)))
kar = lambda a, b, u: a+(b-a)*u
def R(h, a=255): return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
LIN = (np.arange(256)/255.)**2.2; LIN = LIN.astype(f32)
def egri(P, kapali=False, g=.5):
    """noktalardan yumuşak yol (Catmull-Rom)"""
    P = [np.array(p, float) for p in P]; n = len(P); q = skia.Path(); q.moveTo(*map(float, P[0])); K = n if kapali else n-1
    for i in range(K):
        p1, p2 = P[i], P[(i+1) % n]; p0 = P[i-1] if (kapali or i > 0) else p1; p3 = P[(i+2) % n] if (kapali or i+2 < n) else p2; k = .167*(1+.5*(g-.5)); a, b = p1+(p2-p0)*k, p2-(p3-p1)*k; q.cubicTo(*map(float, (*a, *b, *p2)))
    if kapali: q.close()
    return q
def cok(P, kapali=True): q = skia.Path(); q.addPoly([skia.Point(float(x), float(y)) for x, y in P], kapali); return q
def elips(x, y, a, b=None): b = a if b is None else b; q = skia.Path(); q.addOval(skia.Rect(x-a, y-b, x+a, y+b)); return q
def ornek(q, n):
    """yoldan (bütün konturlar) eşit aralıklı n nokta"""
    m = skia.PathMeasure(q, False); U = []; 
    while True:
        U.append(m.getLength())
        if not m.nextContour(): break
    T = sum(U) or 1.; m = skia.PathMeasure(q, False); P = []; i = 0; ge = 0.; S = (np.arange(n)+.5)/n*T
    for s in S:
        while s > ge+U[i] and i < len(U)-1: ge += U[i]; i += 1; m.nextContour()
        r = m.getPosTan(min(U[i], max(0., s-ge)));
        P.append((r[0].x(), r[0].y()) if r else (P[-1] if P else (0, 0)))
    return np.array(P, float)
# ---------------------------------------------------------------- oda (cm)
X0, X1, Y1, Z1, Z0 = -400., 400., 350., 560., -260.                   # sol, sağ duvar, tavan, arka duvar, arkamız
GOZ = np.array([0., 118., 0.]); FOK = 1500.
class Kamera:
    """kralın başı: yaw sağa, pitch yukarı (derece); (dx, dy, dz) başın yeri, f yakınlık"""
    def __init__(s, yaw=0., pitch=0., roll=0., dx=0., dy=0., dz=0., f=1.):
        s.k = (round(yaw, 3), round(pitch, 3), round(roll, 3), round(dx, 2), round(dy, 2), round(dz, 2), round(f, 4)); s.C = GOZ+np.array([dx, dy, dz]); s.f = FOK*f
        a, b, c = map(math.radians, (yaw, pitch, roll)); Ry = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]); Rx = np.array([[1, 0, 0], [0, math.cos(b), math.sin(b)], [0, -math.sin(b), math.cos(b)]]); Rz = np.array([[math.cos(c), -math.sin(c), 0], [math.sin(c), math.cos(c), 0], [0, 0, 1]]); s.M = Ry@Rx@Rz
    def pr(s, P):
        """3B nokta(lar) -> ekran x, y, derinlik"""
        q = (np.asarray(P, float)-s.C)@s.M; z = np.maximum(q[..., 2], 1.); return np.stack([W/2+s.f*q[..., 0]/z, H/2-s.f*q[..., 1]/z, q[..., 2]], -1)
FENER = np.array([118., 34., 372.])                                    # fenerin yanan yeri
def _gur(h, w, s, tohum): n = np.random.default_rng(tohum).standard_normal((h, w)).astype(f32); n = cv2.GaussianBlur(n, (0, 0), s); return n/n.std()
DK = 3.                                                               # doku çözünürlüğü: piksel / cm
_D = {}
def _cini(A, x, y, n, renk):
    """duvarın alt kuşağı: altıgen lacivert çini, ince yaldız derz"""
    b = y < 58; s = 13.; q = x/s; r = y/s*2/math.sqrt(3); 
    # altıgen uzaklığı (iki kaydırılmış ızgaranın yakını)
    px, py = 1., math.sqrt(3); X, Y = x/s, y/s; ax, ay = np.mod(X, px)-px/2, np.mod(Y, py)-py/2; bx, by = np.mod(X-px/2, px)-px/2, np.mod(Y-py/2, py)-py/2; k = (ax**2+ay**2) < (bx**2+by**2); gx, gy = np.where(k, ax, bx), np.where(k, ay, by); d = .5-np.maximum(np.abs(gx), np.abs(gx)*.5+np.abs(gy)*math.sqrt(3)/2); id_ = np.floor(X-gx+.5)*7.13+np.floor((Y-gy)*2+.5)*3.71; ton = np.sin(id_*12.9)*.5+.5
    C = renk('1c3a57')*(1-ton[..., None])+renk('2b5a72')*ton[..., None]; C = C*np.exp(n*1.1)[..., None]; e = np.clip((d-.035)/.02, 0, 1)[..., None]; C = C*e+renk('8a6a34')*(1-e); m = np.clip(1-(np.hypot(gx, gy)-.085)/.03, 0, 1)[..., None]; C = C*(1-m)+renk('b98a3f')*m
    A[b] = C[b]; bb = np.clip(1-(np.abs(y-58)-1.7)/.5, 0, 1)[..., None]; A = A*(1-bb)+renk('a87c38')*np.exp(n)[..., None]*bb; return A.astype(f32)
def doku():
    if _D: return _D
    y = os.environ.get('SEH', '/tmp/claude-0/s/591165240433/scratchpad/seh')+'/veri/doku_'+hashlib.md5(inspect.getsource(_doku).encode()+inspect.getsource(_cini).encode()).hexdigest()[:8]+'.npz'
    if os.path.exists(y):
        z = np.load(y); [_D.setdefault(k[:-2], [None]*3).__setitem__(int(k[-1]), z[k].astype(f32)) for k in z.files]
    else: _doku(); np.savez(y+f'.{os.getpid()}.npz', **{f'{k}_{i}': v.astype(np.float16) for k, q in _D.items() for i, v in enumerate(q)}); os.replace(y+f'.{os.getpid()}.npz', y)
    return _D
def _doku():
    """duvar, tavan, zemin: (A renk, F fener ışığı, G gün ışığı); her biri doğrusal ışıkta"""
    def renk(h): return np.array([LIN[int(h[i:i+2], 16)] for i in (0, 2, 4)], f32)
    def fen(P, n):
        d = FENER-P; r2 = (d**2).sum(-1); c = np.maximum(0., (d*n).sum(-1))/np.sqrt(r2); return (c/r2*9e4).astype(f32)
    # arka duvar: sıva + alt kuşak + nişler
    w, h = int((X1-X0)*DK), int(Y1*DK); n = _gur(h, w, 60, 1)*.10+_gur(h, w, 9, 2)*.055+_gur(h, w, 1.4, 3)*.045; m = _gur(h, w, 22, 4); cat = np.abs(m) < .025
    A = renk('a3978a')*np.exp(n)[..., None]; A[cat] *= .86; Y, X = np.mgrid[0:h, 0:w]; y = Y1-Y/DK; x = X0+X/DK
    A = _cini(A, x, y, n, renk)
    P = np.stack([x, y, np.full_like(x, Z1)], -1); F = fen(P, np.array([0, 0, -1.])); _D['arka'] = None
    def leke(x, y, cx=60., cy=196., w=104., h=128.):
        xx = x-cx+(y-cy)*.34; yy = y-cy; en = w*np.where(yy > 40, np.sqrt(np.clip(1-((yy-40)/(h-40))**2, 0, 1))**.8, 1.); d = np.minimum(en-np.abs(xx), np.minimum(yy+h, h-yy)); ic = np.clip(d/7, 0, 1); a, b = xx/27., yy/27.; px, py = 1., math.sqrt(3); ax, ay = np.mod(a, px)-px/2, np.mod(b, py)-py/2; bx, by = np.mod(a-px/2, px)-px/2, np.mod(b-py/2, py)-py/2; k = (ax**2+ay**2) < (bx**2+by**2); gx, gy = np.where(k, ax, bx), np.where(k, ay, by); e = .5-np.maximum(np.abs(gx), np.abs(gx)*.5+np.abs(gy)*math.sqrt(3)/2); return ic*np.clip((e-.055)/.05, 0, 1)
    G = (cv2.GaussianBlur((leke(x, y)*1.35).astype(f32), (0, 0), 3.5*DK/3)+.18*np.exp(-((x-60)/300)**2-((y-190)/220)**2)).astype(f32); _D['arka'] = (A.astype(f32), F, G)
    # yan duvarlar (sol: kapı; sağ: pencere). eksen: z
    w = int((Z1-Z0)*DK)
    for ad, xx, nn, th in (('sol', X0, np.array([1., 0, 0]), 11), ('sag', X1, np.array([-1., 0, 0]), 21)):
        n = _gur(h, w, 60, th)*.10+_gur(h, w, 9, th+1)*.055+_gur(h, w, 1.4, th+2)*.045; A = renk('a3978a')*np.exp(n)[..., None]; Y, Zp = np.mgrid[0:h, 0:w]; y = Y1-Y/DK; z = Z0+Zp/DK
        A = _cini(A, z, y, n, renk)
        P = np.stack([np.full_like(z, xx), y, z], -1); F = fen(P, nn); G = (np.exp(-((z-300)/260)**2-((y-150)/240)**2)*(1. if ad == 'sol' else .12)).astype(f32); _D[ad] = (A.astype(f32), F, G)
    # tavan: ahşap kirişler; zemin: halı
    wx = int((X1-X0)*DK); hz = int((Z1-Z0)*DK); n = _gur(hz, wx, 3, 31); n = cv2.blur(n, (1, 61))*2.2; Zp, X = np.mgrid[0:hz, 0:wx]; z = Z0+Zp/DK; x = X0+X/DK
    n = _gur(hz, wx, 60, 31)*.10+_gur(hz, wx, 9, 33)*.05+_gur(hz, wx, 1.6, 34)*.035; A = renk('867b6d')*np.exp(n)[..., None]; kr = np.clip(1-(np.abs(np.mod(z+30, 130)-65)-5)/1.2, 0, 1)[..., None]; A = A*(1-kr*.45); P = np.stack([x, np.full_like(x, Y1), z], -1); F = fen(P, np.array([0, -1., 0])); _D['tavan'] = (A.astype(f32), F.astype(f32), (np.exp(-((x-300)/300)**2)*.35).astype(f32))
    n = _gur(hz, wx, 1.3, 41)*.15+_gur(hz, wx, 25, 42)*.12; yum = lambda d, w=.8: np.clip(.5-d/w, 0, 1)[..., None]; A = renk('3a3743')*np.ones((hz, wx, 1), f32)
    def koy(A, d, h): m = yum(d); return A*(1-m)+renk(h)*m
    kut = lambda a, b0, b1: np.maximum(np.abs(x)-a, np.maximum(b0-z, z-b1)); A = koy(A, kut(300, 40, 520), '15203a'); A = koy(A, np.maximum(kut(292, 48, 512), -kut(286, 54, 506)), '9a7238'); A = koy(A, kut(262, 78, 482), '2a1f38'); A = koy(A, np.maximum(kut(262, 78, 482), -kut(258, 82, 478)), '9a7238')
    u = np.abs(np.mod(x+45, 90)-45)/45+np.abs(np.mod(z-10, 120)-60)/60; ic = -kut(250, 90, 470); g = lambda t, w=.03: np.maximum((u-t)*40, -ic); A = koy(A, g(.86), '1a2f4a'); A = koy(A, np.maximum((np.abs(u-.74)-.035)*40, -ic), '8a6636'); A = koy(A, g(.42), '4a2432'); A = koy(A, g(.16), '9a7238')
    kn = kut(292, 48, 512); w_ = np.mod(np.where(np.abs(x) > 262, z, x), 24)-12; A = koy(A, np.maximum(np.abs(w_)-4+np.abs(np.where(np.abs(x) > 262, np.abs(x)-274, np.minimum(np.abs(z-66), np.abs(z-494))))*.6, np.maximum(kn, -kut(262, 78, 482))), '8a6636'); A = A*np.exp(n)[..., None]
    P = np.stack([x, np.zeros_like(x), z], -1); F = np.minimum(fen(P, np.array([0, 1., 0])), 9.); _D['zemin'] = (A.astype(f32), F.astype(f32), (np.exp(-((x-200)/280)**2-((z-300)/300)**2)*.9).astype(f32))
    return _D
_K = {}
def oda(k):
    """ışın izleme: her ekran pikselinin değdiği yüzey -> A (h,w,3), F, G"""
    if k.k in _K: return _K[k.k]
    D = doku(); yy, xx = np.mgrid[0:PH, 0:PW].astype(f32); d = np.stack([((xx+.5)/OLC-W/2)/k.f, -((yy+.5)/OLC-H/2)/k.f, np.ones_like(xx)], -1)@k.M.T.astype(f32); d = np.where(np.abs(d) < 1e-7, 1e-7, d).astype(f32); C = k.C   # tam sıfır yön NaN üretip bulanıklıkta kara kare bırakıyordu
    with np.errstate(divide='ignore', invalid='ignore'):
        tx = np.where(d[..., 0] > 0, (X1-C[0])/d[..., 0], (X0-C[0])/d[..., 0]); ty = np.where(d[..., 1] > 0, (Y1-C[1])/d[..., 1], (0-C[1])/d[..., 1]); tz = np.where(d[..., 2] > 0, (Z1-C[2])/d[..., 2], (Z0-C[2])/d[..., 2])
    t = np.minimum(np.minimum(tx, ty), tz); P = C.astype(f32)+d*t[..., None].astype(f32); A = np.zeros((PH, PW, 3), f32); F = np.zeros((PH, PW), f32); G = np.zeros((PH, PW), f32)
    Y = {'arka': (tz <= t) & (d[..., 2] > 0), 'sag': (tx <= t) & (d[..., 0] > 0), 'sol': (tx <= t) & (d[..., 0] <= 0), 'tavan': (ty <= t) & (d[..., 1] > 0), 'zemin': (ty <= t) & (d[..., 1] <= 0)}
    for ad, m in Y.items():
        if not m.any(): continue
        ys, xs = np.nonzero(m); a, b, c, e = ys.min(), ys.max()+1, xs.min(), xs.max()+1; p = P[a:b, c:e]; u = {'arka': (p[..., 0]-X0, Y1-p[..., 1]), 'sag': (p[..., 2]-Z0, Y1-p[..., 1]), 'sol': (p[..., 2]-Z0, Y1-p[..., 1]), 'tavan': (p[..., 0]-X0, p[..., 2]-Z0), 'zemin': (p[..., 0]-X0, p[..., 2]-Z0)}[ad]; mm = m[a:b, c:e]; mx, my = (u[0]*DK).astype(f32), (u[1]*DK).astype(f32)
        for hedef, kaynak in ((A, D[ad][0]), (F, D[ad][1]), (G, D[ad][2])): q = cv2.remap(kaynak, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); hedef[a:b, c:e][mm] = q[mm]
    if len(_K) > 5: _K.pop(next(iter(_K)))
    _K[k.k] = (A, F, G, P); return _K[k.k]
# ---------------------------------------------------------------- figür katı
def sis_yol(q, w=3.):
    """yolu w/2 kadar şişirir"""
    p = skia.Paint(Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=w, StrokeJoin=skia.Paint.kRound_Join); d = skia.Path()
    try: skia.PathUtils.FillPathWithPaint(q, p, d)
    except AttributeError: p.getFillPath(q, d)
    return d
class Tuval:
    def __init__(s): s.sa, s.sl = skia.Surface(PW, PH), skia.Surface(PW, PH); s.A, s.L = s.sa.getCanvas(), s.sl.getCanvas(); s.T = (s.A, s.L); [(c.clear(0), c.scale(OLC, OLC)) for c in s.T]
    @contextmanager
    def yer(s, x=0, y=0, sc=1., rot=0., ayna=1):
        for c in s.T: c.save(); c.translate(x, y); c.rotate(math.degrees(rot)); c.scale(sc*ayna, sc)
        yield
        for c in s.T: c.restore()
    @contextmanager
    def icinde(s, q):
        q = sis_yol(q)
        for c in s.T: c.save(); c.clipPath(q, doAntiAlias=True)
        yield
        for c in s.T: c.restore()
    @staticmethod
    def _is(f, g=0., e=0., a=255): return skia.Color(int(255*min(1, max(0, f))), int(255*min(1, max(0, g))), int(255*min(1, max(0, e))), a)
    def dol(s, q, r, fen=.5, gun=.5, e=0., al=1.):
        """r: renk ya da (p0, p1, r0, r1); fen/gun: sayı. fen (p0, p1, f0, f1) da olabilir"""
        p = skia.Paint(AntiAlias=True)
        if isinstance(r, tuple): p.setShader(skia.GradientShader.MakeLinear([skia.Point(*r[0]), skia.Point(*r[1])], [r[2], r[3]]))
        else: p.setColor(r)
        p.setAlphaf(al*(p.getAlphaf())); s.A.drawPath(q, p); p = skia.Paint(AntiAlias=True)
        if isinstance(fen, tuple): g0, g1 = gun if isinstance(gun, tuple) else (gun, gun); p.setShader(skia.GradientShader.MakeLinear([skia.Point(*fen[0]), skia.Point(*fen[1])], [s._is(fen[2], g0, e), s._is(fen[3], g1, e)]))
        else: p.setColor(s._is(fen, gun if not isinstance(gun, tuple) else gun[0], e))
        p.setAlphaf(al); s.L.drawPath(q, p)
    def isik(s, q, fen, gun=0., al=1., b=0., e=0.):
        """var olan figürün üstüne ışık ya da gölge lekesi (renge dokunmaz)"""
        p = skia.Paint(AntiAlias=True, Color=s._is(fen, gun, e), BlendMode=skia.BlendMode.kSrcATop); p.setAlphaf(al)
        if b: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, b))
        s.L.drawPath(q, p)
    def ton(s, q, r, al=1., b=0.):
        """var olan figürün üstüne renk (ışığa dokunmaz)"""
        p = skia.Paint(AntiAlias=True, Color=r, BlendMode=skia.BlendMode.kSrcATop); p.setAlphaf(al)
        if b: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, b))
        s.A.drawPath(q, p)
    def cz(s, P, w=6., r=R('140f16'), uc=.2, ucb=.2, fen=.3, gun=.4, kap=False, al=1.):
        """fırça çizgisi: uçları incelen"""
        q = P if isinstance(P, skia.Path) else egri(P, kap); m = skia.PathMeasure(q, False)
        while True:
            L = m.getLength()
            if L > .5:
                k = max(10, min(90, int(L/4))); a, n, g = [], [], []
                for i in range(k+1):
                    u = i/k; p, t = m.getPosTan(L*u); a.append((p.x(), p.y())); n.append((-t.y(), t.x())); e = 1. if kap else min(1., uc+(1-uc)*ss(u/.3))*min(1., ucb+(1-ucb)*ss((1-u)/.3)); g.append(w*.5*e)
                a, n, g = np.array(a), np.array(n), np.array(g)[:, None]; s.dol(cok(np.vstack([a+n*g, (a-n*g)[::-1]])), r, fen, gun, al=al)
            if not m.nextContour(): break
    def al(s):
        a, l = (q.toarray(colorType=skia.ColorType.kRGBA_8888_ColorType, alphaType=skia.AlphaType.kPremul_AlphaType) for q in (s.sa, s.sl)); return a, l   # ön çarpılmış
# ---------------------------------------------------------------- ışık benekleri
def duvar(P):
    """masal düzlemi (u: ortadan cm, v: yerden cm; duvar bitince tavana kıvrılır) -> 3B, yüzey normali"""
    P = np.asarray(P, float); u, v = P[..., 0], P[..., 1]; t = v > Y1; Q = np.stack([u, np.where(t, Y1, v), np.where(t, Z1-(v-Y1)*TV, Z1)], -1); return Q, t
def _bos():
    """masal yokken: 1001 deliğin odaya düşen kendi yerleri"""
    n = N_ISIK; i = np.arange(n)+.5; fi = i*2.399963; y = -.25+1.24*i/n; r = np.sqrt(np.maximum(0., 1-y*y)); d = np.stack([np.cos(fi)*r, y, np.sin(fi)*r], -1)
    with np.errstate(divide='ignore'): t = np.minimum(np.minimum(np.where(d[:, 0] > 0, (X1-FENER[0])/d[:, 0], (X0-FENER[0])/d[:, 0]), np.where(d[:, 1] > 0, (Y1-FENER[1])/d[:, 1], (0-FENER[1])/d[:, 1])), np.where(d[:, 2] > 0, (Z1-FENER[2])/d[:, 2], (Z0-FENER[2])/d[:, 2]))
    return FENER+d*t[:, None]
BOS = _bos()
def benek(k, P, r=1.25, renk=None, guc=None, T=None, tuval=None):
    """P: (n,3) 3B yer; T: (n,3) yarı boy (çizgi yönünde; yoksa yuvarlak); r: cm; ışık katını (h,w,3) döndürür"""
    s = tuval or skia.Surface(PW, PH); c = s.getCanvas(); c.clear(0xFF000000); q = k.pr(P); n = len(P); r = np.broadcast_to(np.asarray(r, float), n); g = np.broadcast_to(np.asarray(1. if guc is None else guc, float), n); renk = np.broadcast_to(np.asarray((1., .62, .25) if renk is None else renk, float), (n, 3))
    if T is not None: a_, b_ = k.pr(P-T), k.pr(P+T)
    for i in range(n):
        if q[i, 2] < 20 or g[i] < .01: continue
        x, y = q[i, 0]*OLC, q[i, 1]*OLC
        if not (-60 < x < PW+60 and -60 < y < PH+60): continue
        rr = max(.55, r[i]*k.f/q[i, 2]*OLC); p = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kPlus, Color4f=skia.Color4f(*(float(v*min(1., g[i])) for v in renk[i]), 1.))
        if T is not None and a_[i, 2] > 20 and b_[i, 2] > 20: p.setStrokeWidth(float(2*rr)); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStyle(skia.Paint.kStroke_Style); c.drawLine(float(a_[i, 0]*OLC), float(a_[i, 1]*OLC), float(b_[i, 0]*OLC+.01), float(b_[i, 1]*OLC), p)
        else: c.drawCircle(float(x), float(y), float(rr), p)
    return s.toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)[..., :3].astype(f32)/255
def yay(a, b): return cv2.GaussianBlur(a, (0, 0), b*OLC)
def yay_buyuk(a, b):
    k = max(1, int(b*OLC/4)); q = cv2.resize(a, (max(1, PW//k), max(1, PH//k)), interpolation=cv2.INTER_AREA); q = cv2.GaussianBlur(q, (0, 0), b*OLC/k); return cv2.resize(q, (PW, PH), interpolation=cv2.INTER_LINEAR)
TV = 1.75                                                             # tavanda boy uzaması (kral aşağıdan bakar)
class Perde:
    """karanlık levhaya ışıkla resim. Birim cm: u ortadan sağa -400..400, v yerden yukarı 0..640 (v>350 tavana kıvrılır)"""
    Q = 2.6
    def __init__(s): s.q = s.Q*max(.5, min(1., OLC*1.0)); s.w, s.h = round(800*s.q), round(640*s.q); s.sf = skia.Surface(s.w, s.h); s.C = s.sf.getCanvas(); s.C.clear(0xFF000000); s.C.scale(s.q, -s.q); s.C.translate(400, -640); s.B = []
    @contextmanager
    def yer(s, x=0, y=0, sc=1., rot=0., ayna=1): s.C.save(); s.C.translate(x, y); s.C.rotate(math.degrees(rot)); s.C.scale(sc*ayna, sc); yield; s.C.restore()
    @contextmanager
    def icinde(s, q): s.C.save(); s.C.clipPath(q, doAntiAlias=True); yield; s.C.restore()
    @contextmanager
    def kat(s, al=1.):
        """yarı saydam kat (bütün resim birlikte söner)"""
        s.C.saveLayerAlpha(None, int(255*min(1., max(0., al)))); yield; s.C.restore()
    def dol(s, q, r, al=1., b=0.):
        """r: renk | (p0, p1, r0, r1) | ('o', merkez, yarıçap, r0, r1)"""
        q = q if isinstance(q, skia.Path) else egri(q, True); p = skia.Paint(AntiAlias=True)
        if isinstance(r, tuple) and r[0] == 'o': p.setShader(skia.GradientShader.MakeRadial(skia.Point(*r[1]), r[2], [r[3], r[4]]))
        elif isinstance(r, tuple): p.setShader(skia.GradientShader.MakeLinear([skia.Point(*r[0]), skia.Point(*r[1])], [r[2], r[3]]))
        else: p.setColor(r)
        p.setAlphaf(al*p.getAlphaf())
        if b: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, b*s.q))
        s.C.drawPath(q, p); return s
    def cz(s, P, w=3., r=R('080304'), uc=.15, ucb=.15, kap=False, al=1.):
        q = P if isinstance(P, skia.Path) else egri(P, kap); m = skia.PathMeasure(q, False)
        while True:
            L = m.getLength()
            if L > .3:
                k = max(10, min(80, int(L/3))); a, n, g = [], [], []
                for i in range(k+1):
                    u = i/k; p, t = m.getPosTan(L*u); a.append((p.x(), p.y())); n.append((-t.y(), t.x())); e = 1. if kap else min(1., uc+(1-uc)*ss(u/.35))*min(1., ucb+(1-ucb)*ss((1-u)/.35)); g.append(w*.5*e)
                a, n, g = np.array(a), np.array(n), np.array(g)[:, None]; s.dol(cok(np.vstack([a+n*g, (a-n*g)[::-1]])), r, al)
            if not m.nextContour(): break
        return s
    def al(s): return s.sf.toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)[..., :3]
def dusur(k, perde, yum=1.0, dx=0., dy=0.):
    """levhadaki resmi odanın duvarına ve tavanına düşürür -> (h,w,3) doğrusal ışık"""
    P = oda(k)[3]; a = perde.al() if isinstance(perde, Perde) else perde; q = a.shape[1]/800.; tav = P[..., 1] > Y1-.05; ark = P[..., 2] > Z1-.05; v = np.where(tav, Y1+(Z1-P[..., 2])/TV, P[..., 1]); u = P[..., 0]; ok = (tav | ark)
    mx = np.where(ok, (u+400-dx)*q, -99).astype(f32); my = np.where(ok, (640-v+dy)*q, -99).astype(f32); im = cv2.remap(a, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0); im = LIN[im]
    return cv2.GaussianBlur(im, (0, 0), max(.4, yum*OLC)) if yum else im
# ---------------------------------------------------------------- birleştir
def _el_payi():
    """vektör kusursuzluğunu kıran sabit doku: kenar titremesi ve fırça izi"""
    g = lambda s, th: (lambda n: n/n.std())(cv2.GaussianBlur(np.random.default_rng(th).standard_normal((PH, PW)).astype(f32), (0, 0), max(.5, s*OLC))); yy, xx = np.mgrid[0:PH, 0:PW].astype(f32); dx = (g(16, 61)*1.0+g(4., 62)*.42)*OLC; dy = (g(16, 63)*1.0+g(4., 64)*.42)*OLC
    n = np.random.default_rng(65).standard_normal((PH, PW)).astype(f32); n = cv2.GaussianBlur(n, (0, 0), sigmaX=max(.6, 11*OLC), sigmaY=max(.5, 1.5*OLC)); M = cv2.getRotationMatrix2D((PW/2, PH/2), 24, 1.5); n = cv2.warpAffine(n, M, (PW, PH), borderMode=cv2.BORDER_REFLECT); n /= n.std(); return xx+dx, yy+dy, np.clip(1+.055*n+.05*g(40, 66), .6, 1.4)
KAYX, KAYY, FIRCA = _el_payi()
GECE = np.array([.012, .023, .066], f32); FEN = np.array([1., .53, .19], f32); FENF = np.array([1., .62, .33], f32); GUN = np.array([.62, .74, 1.0], f32); GUNP = np.array([1., .66, .52], f32)
_g = np.random.default_rng(5); _GR = [cv2.GaussianBlur(_g.standard_normal((PH, PW)).astype(f32), (0, 0), .7)*1.6 for _ in range(4)]
_yy, _xx = np.mgrid[0:PH, 0:PW].astype(f32); VIN = 1-.42*np.clip((((_xx/PW-.5)/.62)**2+((_yy/PH-.5)/.62)**2), 0, 1.6)**1.3
def titre(t, fener=1.): return fener*(1+.05*math.sin(t*9.1)+.035*math.sin(t*23.7+1)+.03*math.sin(t*4.3))
def zemin(k, benekler=None, dolgu=None, fener=1., gun=0., gece=1., t=0., gunrenk=None, resim_g=3.0, leke=1.):
    """oda yüzeyleri -> doğrusal kare, figürlere vuran yansıma"""
    A, F, G, _ = oda(k); gr = GUN if gunrenk is None else np.array(gunrenk, f32); fl = titre(t, fener); I = GECE*gece+(np.minimum(F, 6.)*fl*.20)[..., None]*FEN+(G*gun*leke)[..., None]*GUNP*1.15+gun*.20*gr; sis = 0.; ya = 0.
    if benekler is not None: ince = yay(benekler, 1.1); hale = yay_buyuk(benekler, 26); I = I+ince*3.6+yay(benekler, 6.)*1.0+hale*1.3; sis = hale*.04; ya = hale*.35
    if dolgu is not None: hd = yay_buyuk(dolgu, 34); I = I+dolgu*resim_g+hd*.62; sis = sis+hd*.03; ya = ya+hd*.30
    return A*I+sis, ya
def uzerine(im, tuval, fener=1., gun=0., gece=1., t=0., gunrenk=None, ya=0., ton_f=None):
    """boyanmış figürleri doğrusal karenin üstüne koyar"""
    a, l = tuval.al() if isinstance(tuval, Tuval) else tuval; m = a[..., 3]; ys, xs = np.nonzero(m.any(1))[0], np.nonzero(m.any(0))[0]
    if not len(ys): return im
    y0, y1, x0, x1 = max(0, ys[0]-8), min(PH, ys[-1]+9), max(0, xs[0]-8), min(PW, xs[-1]+9); S = np.s_[y0:y1, x0:x1]                    # yalnız figürün kapladığı dikdörtgen hesaplanır
    a, l = (cv2.remap(q, KAYX[S], KAYY[S], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) for q in (a, l)); al = a[..., 3:4].astype(f32)/255
    gr = GUN if gunrenk is None else np.array(gunrenk, f32); fl = titre(t, fener); FF = FENF if ton_f is None else np.array(ton_f, f32)
    L = np.minimum(1., l[..., :3].astype(f32)/np.maximum(l[..., 3:4].astype(f32), 1.)); C = LIN[np.clip(a[..., :3].astype(f32)/np.maximum(al, .004), 0, 255).astype(np.uint8)]; L = L*FIRCA[S][..., None]; us = lambda x, p: cv2.pow(np.ascontiguousarray(x), p)[..., None]
    J = GECE*gece*1.3+us(L[..., 0], 1.6)*fl*1.15*FF+(us(L[..., 1], 1.4)*gun*(GUNP*.62+gr*.5) if gun else 0.)+gun*.13*gr+(ya[S] if isinstance(ya, np.ndarray) else ya)*(.25+L[..., 0:1]); im = im.copy()
    im[S] = im[S]*(1-al)+al*C*J+al*L[..., 2:3]**2*FEN*6.; return im
def bitir(im, t=0., ust=None, ton=1., vin=1.):
    """son ışık: havadaki parıltı, ışıma, kenar kararması, ton eğrisi, gren -> bgr u8"""
    if ust is not None: im = im+ust+yay_buyuk(ust, 16)*.6
    im = im+yay_buyuk(np.maximum(0., im-.6), 22)*.40; im = im*(1-(1-VIN[..., None])*vin)*1.55*ton; m = im.max(-1, keepdims=True); im = im*(1/(1+m*.50))*.62+im/(1+im*.42)*.38; im = cv2.pow(np.clip(im, 0, 1).astype(f32), 1/2.2)+_GR[int(t*30) % 4][..., None]*.011
    return (np.clip(im, 0, 1)[..., ::-1]*255).astype(np.uint8)
def birles(k, tuval, benekler=None, dolgu=None, fener=1., gun=0., gece=1., t=0., gunrenk=None, resim_g=3.0, ust=None, leke=1., ton=1.):
    """odayı, figürleri ve benekleri tek ışıkta birleştirir -> bgr u8. ust: havadaki ışık (figürlerin de önünde)"""
    im, ya = zemin(k, benekler, dolgu, fener, gun, gece, t, gunrenk, resim_g, leke); return bitir(uzerine(im, tuval, fener, gun, gece, t, gunrenk, ya), t, ust, ton)
def ac(im): return LIN[im[..., ::-1]]                                  # bitmiş kareyi yeniden doğrusal ışığa çevirir (yaklaşık)
def goz_kapagi(im, u):
    """kralın göz kapakları: u 0 açık, 1 kapalı; kenarı yumuşak ve kavisli"""
    if u <= .002: return im
    u = min(1., u); x = (_xx/PW-.5)*2; ust = -.16+u*(.74+.16-.10*x*x); alt = 1.16-u*(.62-.05*x*x); y = _yy/PH; m = np.clip((y-ust)/.10, 0, 1)*np.clip((alt-y)/.08, 0, 1); m = m*m*(3-2*m); return (im*m[..., None]+np.array([8., 5., 9.], f32)*(1-m[..., None])).astype(np.uint8)
