"""Lake minyatürü motoru. Siyah zemin, altın varak, üstünde kat kat boya, en üstte altın çizgi ve cila.
Tek fizik: her boyanın altında varak durur. Dikkat boyayı inceltir, varak içinden parlar; ışık gezince çizgi ve varak onunla gezer."""
import os; os.environ.setdefault('NUMBA_NUM_THREADS', '4')
import math, numpy as np, skia, cv2
from numba import njit, prange
W, H = 1920, 1080
YER = os.path.dirname(os.path.abspath(__file__)); ONB = os.environ.get('LAKE_ONBELLEK', '/tmp/claude-0/s/095840449256/scratchpad/dos/onb'); os.makedirs(ONB, exist_ok=True)
HU = 64.
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def kar(a, b, u): u = max(0., min(1., u)); return tuple(a[i]*(1-u)+b[i]*u for i in range(3))
def sm(t, a=0., b=1.): u = (t-a)/(b-a) if b != a else float(t >= a); u = max(0., min(1., u)); return u*u*(3-2*u)
def ln(t, a, b): return max(0., min(1., (t-a)/(b-a)))
def renk(c, a=1.): return skia.Color(*(int(max(0, min(255, v))) for v in c[:3]), int(255*max(0., min(1., a))))
def rg(*a): return np.random.default_rng([int(q) & 0xffffffff for q in a])
# ---- boyalar: siyah lake üstünde yumurta tempera
LAKE, KOMUR, UMBER, SANKIR = rgb('0a0708'), rgb('1a1314'), rgb('3a2216'), rgb('5c3b22')
OKRA, KREM, SUT, PEMBE = rgb('c68b52'), rgb('eec796'), rgb('fbeed4'), rgb('d47a5c')
ZINCEFRE, NAR, SARAP = rgb('d5412a'), rgb('a3231f'), rgb('571421')
LAZUR, BUZ, GECE, FEROZ = rgb('2f5d9e'), rgb('a9c6dc'), rgb('16233f'), rgb('3a8f93')
CIMEN, YOSUN, KOYUY = rgb('7da33f'), rgb('45682f'), rgb('1b3524')
SAFRAN, ALTIN, KUL, KURSUN = rgb('e9a83a'), rgb('d9a441'), rgb('8d8a90'), rgb('4b5160')
# ---- dokular
N = 512
def _gur(n, s, r, s2=None):
    fy, fx = np.fft.fftfreq(n)[:, None], np.fft.fftfreq(n)[None]; a = np.fft.ifft2(np.fft.fft2(r.standard_normal((n, n)))*np.exp(-2*np.pi**2*((s*fx)**2+((s2 or s)*fy)**2))).real; return (a/a.std()).astype(np.float32)
def _dokular():
    f = os.path.join(ONB, 'doku5.npz')
    if os.path.exists(f): z = np.load(f); return {k: z[k] for k in z.files}
    r = np.random.default_rng(5); D = {}
    tel = .6*_gur(N, 14, r, .8)+.4*_gur(N, 30, r, 1.7); bul = _gur(N, 22, r); D['tem'] = np.stack([1+.040*tel+.035*bul, .5+.13*tel])           # tempera: ince, uzun fırça izleri
    k = _gur(N, 24, r, 1.1)+.6*_gur(N, 9, r, 2.6); k = np.tanh(k*1.2); D['kuru'] = np.stack([1+.17*k+.05*bul, .5+.30*k])                      # kuru fırça
    k = _gur(N, 1.6, r)+.8*_gur(N, 5, r, 3); D['kar'] = np.stack([1+.012*k+.035*bul, .5+.035*k])                                               # kar: kabarık beyaz
    k = .6*_gur(N, 9, r, .9)+.4*_gur(N, 18, r, 2.); D['kumas'] = np.stack([1+.022*k+.04*bul, .5+.045*k])                                        # giysi: sık, yumuşak fırça
    k = _gur(N, 1.0, r); D['duz'] = np.stack([1+.012*k+.03*bul, .5+.03*k])
    D = {k: v.astype(np.float32) for k, v in D.items()}
    # varak: 80 px yapraklar, kırışık; normal (x,y) ve ton
    m = 1024; hh = 2.4*_gur(m, 7, r)+1.0*_gur(m, 2.2, r)+5*_gur(m, 34, r); y, x = np.mgrid[0:m, 0:m]; g = 128; kx, ky = x//g, y//g; tn = r.uniform(-1, 1, (8, 8))[ky, kx]; ux, uy = r.uniform(-1, 1, (8, 8))[ky, kx], r.uniform(-1, 1, (8, 8))[ky, kx]
    ex = np.minimum(x % g, g-x % g); ey = np.minimum(y % g, g-y % g); ek = np.exp(-(np.minimum(ex, ey)/1.6)**2)
    gx = cv2.GaussianBlur(np.roll(hh, -1, 1)-np.roll(hh, 1, 1), (0, 0), .8)*.16+ux*.10; gy = cv2.GaussianBlur(np.roll(hh, -1, 0)-np.roll(hh, 1, 0), (0, 0), .8)*.16+uy*.10
    D['varak'] = np.stack([gx, gy, tn, ek]).astype(np.float32); np.savez(f, **D); return D
_D = _dokular(); VAR = np.moveaxis(_D['varak'], 0, -1).copy(); SO = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
def _im(a): return skia.Image.fromarray(np.ascontiguousarray(np.clip(a*255, 0, 255).astype(np.uint8)), skia.kRGBA_8888_ColorType).withDefaultMipmaps()
_T = {k: (_im(np.dstack([_D[k][0]*.80]*3+[np.ones((N, N))])), _im(np.dstack([_D[k][1], _D[k][1]*0, _D[k][1]*0, np.ones((N, N))]))) for k in ('tem', 'kuru', 'kar', 'duz', 'kumas')}
_S = {}
def _sha(d, k, aci, ol, kx=0., ky=0.):
    a = (d, k, round(aci, 2), round(ol, 3), kx, ky)
    if a not in _S:
        if len(_S) > 4000: _S.clear()
        m = skia.Matrix(); m.preTranslate(kx, ky); m.preRotate(math.degrees(aci)); m.preScale(ol, ol); _S[a] = _T[d][k].makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, SO, m)
    return _S[a]
def _c4(r, g, b, a=1.): return skia.Color4f(float(r), float(g), float(b), float(a))
KNO, KIC = skia.kNormal_BlurStyle, skia.kInner_BlurStyle; ART = skia.BlendMode.kPlus
def bul(s, st=KNO): return skia.MaskFilter.MakeBlur(st, max(.3, s))
def _p(**k): return skia.Paint(AntiAlias=True, **k)
def kalemle(p, w, uc=skia.Paint.kRound_Cap): p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeCap(uc); p.setStrokeJoin(skia.Paint.kRound_Join); return p
YAK = {'z': None}                                                                           # film.py: duran planlarda bütün resmin yavaş yaklaşması (çerçeve yerinde kalır)
class Lake:
    """Beş tuval: C boya (alfa: örtme), H yükseklik (R yukarı, G aşağı), A altın çizgi (R), E kendi ışığı, D dikkat (R: boyanın inceldiği yer)."""
    def __init__(s, S=1., w=W, h=H, saydam=False):
        s.yuz = []                                                                              # ekrandaki başlar: kar önlerinden değil arkalarından geçer
        s.S, s.w, s.h = S, w, h; s.q = q = (max(1, int(round(w*S))), max(1, int(round(h*S)))); I = lambda ct: skia.Surface.MakeRaster(skia.ImageInfo.Make(*q, ct, skia.kPremul_AlphaType))
        s.yu = [I(skia.kRGBA_8888_ColorType), I(skia.kRGBA_F16_ColorType), I(skia.kRGBA_8888_ColorType), I(skia.kRGBA_8888_ColorType), I(skia.kRGBA_8888_ColorType)]; s.k = [y.getCanvas() for y in s.yu]; s.C, s.H, s.A, s.E, s.D = s.k
        for c in s.k: c.clear(0); c.scale(S, S)
        s.dolu = [True]*5 if saydam else [True, True, False, False, False]                      # A, E, D tuvali hâlâ simsiyahsa üstüne siyah basılmaz (kare aynı, süre kısa)
        s.yak = YAK['z'] if YAK['z'] and not saydam and (w, h) == (W, H) else None
        if s.yak: z, x, y = s.yak; [(c.translate(x, y), c.scale(z, z), c.translate(-x, -y)) for c in s.k]
        if not saydam: s.C.clear(renk(LAKE)); [c.clear(skia.ColorBLACK) for c in (s.A, s.E, s.D)]
    def save(s): [c.save() for c in s.k]
    def restore(s): [c.restore() for c in s.k]
    def tasi(s, x, y): [c.translate(x, y) for c in s.k]
    def don(s, a): [c.rotate(math.degrees(a)) for c in s.k]
    def olc(s, x, y=None): [c.scale(x, x if y is None else y) for c in s.k]
    def kirp(s, p): [c.clipPath(p, True) for c in s.k]
    def ekle(s, m): [c.concat(m) for c in s.k]
    def kat(s, a): r = None; [c.saveLayerAlpha(r, int(255*a)) for c in s.k]
    def sabit(s): [c.setMatrix(skia.Matrix.Scale(s.S, s.S)) for c in s.k]
    def olcek(s): m = s.C.getTotalMatrix(); return math.sqrt(abs(m.getScaleX()*m.getScaleY()-m.getSkewX()*m.getSkewY()))/s.S
    def _duz(s, p, a):                                                                      # boya altındaki altın çizgiyi ve ışığı örter
        if s.ort: q = _p(Color=skia.Color(0, 0, 0, int(255*a))); [s.k[n].drawPath(p, q) for n in (2, 3, 4) if s.dolu[n]]
    ort = True
    # ---- boya
    def boya(s, p, col, a=1., doku='tem', aci=0., ol=1., ton=None, blur=0., h=0., kab=0., kay=(0., 0.), dok=1., yum=False):
        """Örten boya. ton=(x0,y0,x1,y1,renk2) ya da ('r',x,y,r,renk2). kab: kenardan içeri kabarma (px), h: miktarı."""
        z = s.olcek(); k = dict(MaskFilter=bul(blur)) if blur else {}
        c0 = tuple(min(255, v*1.25) for v in col)
        if ton is None and doku: s.C.drawPath(p, _p(Shader=_sha(doku, 0, aci, ol/max(.35, z), *kay), ColorFilter=skia.ColorFilters.Blend(renk(c0), skia.BlendMode.kModulate), Alphaf=a, **k))
        elif ton is None: s.C.drawPath(p, _p(Color=renk(col, a), **k))
        else:
            c2 = tuple(min(255, v*1.25) for v in ton[4]) if doku else ton[4]; c1 = c0 if doku else col
            g = skia.GradientShader.MakeRadial((ton[1], ton[2]), ton[3], [renk(c2), renk(c1)]) if ton[0] == 'r' else skia.GradientShader.MakeLinear([(ton[0], ton[1]), (ton[2], ton[3])], [renk(c1), renk(c2)])
            if doku and a > .999 and not blur: s.C.drawPath(p, _p(Shader=g)); s.C.drawPath(p, _p(Shader=_sha(doku, 0, aci, ol/max(.35, z), *kay), BlendMode=skia.BlendMode.kModulate))     # iki geçiş: Shaders.Blend kurmak 80 ms
            else:
                if doku: g = skia.Shaders.Blend(skia.BlendMode.kModulate, g, _sha(doku, 0, aci, ol/max(.35, z), *kay))
                s.C.drawPath(p, _p(Shader=g, Alphaf=a, **k))
        if not blur: s._duz(p, a)
        if not blur: s.H.drawPath(p, _p(Color=skia.Color(0, 0, 0, int(255*a))))                # alttaki boyanın kabartısı üste geçmez
        if h: q = _p(BlendMode=ART, MaskFilter=bul(max(1, kab)*.5, KNO if yum else KIC)); q.setColor4f(_c4(h*z/HU*a, 0, 0, 1)); s.H.drawPath(p, q)
        if dok and doku and not blur: q = _p(BlendMode=ART, Shader=_sha(doku, 1, aci, ol/max(.35, z), *kay), ColorFilter=skia.ColorFilters.Blend(renk((min(255, 26*dok*a), 0, 0)), skia.BlendMode.kModulate)); s.H.drawPath(p, q)
    def sis(s, p, col, a, blur, mod=None):
        """Yumuşak kenarlı saydam kat: gölge, allık, ışık."""
        q = _p(Color=renk(col, a), MaskFilter=bul(blur)); (q.setBlendMode(mod) if mod else None); s.C.drawPath(p, q)
    def sis_g(s, p, x0, y0, x1, y1, duraklar, blur=0.):
        """Boyunca solan yumuşak kat. duraklar: [(0-1, renk, saydamlık)]."""
        g = skia.GradientShader.MakeLinear([(x0, y0), (x1, y1)], [renk(c, a) for _, c, a in duraklar], [u for u, _, _ in duraklar]); q = _p(Shader=g); (q.setMaskFilter(bul(blur)) if blur else None); s.C.drawPath(p, q)
    def kabart(s, p, g, blur=8., kirp=None):
        z = s.olcek(); q = _p(BlendMode=ART, MaskFilter=bul(blur)); v = abs(g)*z/HU; q.setColor4f(_c4(v if g > 0 else 0, v if g < 0 else 0, 0, 1))
        if kirp is not None: s.H.save(); s.H.clipPath(kirp, True)
        s.H.drawPath(p, q)
        if kirp is not None: s.H.restore()
    def cizgi(s, p, col, w=2., a=1., h=.35):
        """Fırça çizgisi (boya)."""
        z = s.olcek(); s.C.drawPath(p, kalemle(_p(Color=renk(col, a)), w)); q = kalemle(_p(Color=skia.Color(0, 0, 0, int(255*a))), w); (s.A.drawPath(p, q) if s.ort and s.dolu[2] else None)
        if h: q = kalemle(_p(BlendMode=ART, MaskFilter=bul(max(.4, w*.3))), w); q.setColor4f(_c4(h*z/HU*a*2, 0, 0, 1)); s.H.drawPath(p, q)
    def altin(s, p, w=1.6, a=1., dolu=False, h=.6):
        """Varak çizgi (ya da dolu yüzey): boyanın üstünde metal."""
        s.dolu[2] = True; z = s.olcek(); q = _p(Color=skia.Color(255, 0, 0, int(255*a))); (None if dolu else kalemle(q, w)); s.A.drawPath(p, q)
        if h: q = _p(BlendMode=ART); (q.setMaskFilter(bul(1.2, KIC)) if dolu else kalemle(q, w)); q.setColor4f(_c4(h*z/HU*a, 0, 0, 1)); s.H.drawPath(p, q)
    def isik(s, p, col, a=1., blur=0.):
        s.dolu[3] = True; q = _p(Color=renk(col, a), BlendMode=ART); (q.setMaskFilter(bul(blur)) if blur else None); s.E.drawPath(p, q)
    def incelt(s, p, a=1., blur=20.):
        """Bu yerde boya incelir, altından varak görünür."""
        s.dolu[4] = True; s.D.drawPath(p, _p(Color=skia.Color(int(255*a), 0, 0, 255), BlendMode=ART, MaskFilter=bul(blur)))
    def koy(s, im, x=0., y=0., S=1., a=1.):
        for n, (c, i) in enumerate(zip(s.k, im)):
            if i is None: continue
            i, ox, oy, duz, siyah = i if isinstance(i, tuple) else (i, 0, 0, None, False)
            if siyah and not s.dolu[n]: continue
            if not siyah: s.dolu[n] = True
            c.save(); c.translate(x, y); c.scale(1/S, 1/S)
            if duz is not None: c.drawRect(skia.Rect.MakeXYWH(ox, oy, *i), _p(Color=skia.Color(*duz), Alphaf=a*duz[3]/255))
            else: c.drawImage(i, ox, oy, SO, skia.Paint(Alphaf=a))
            c.restore()
    def resim(s):
        """Katmanın resmi; boş tuval atılır, düz renkli tuval dikdörtgen olur, kalanı dolu yerine kırpılır (basma süresi yarıya iner)."""
        o = []
        for n, (y, d) in enumerate(zip(s.yu, s.dizi())):
            g = d[..., 3] > 0; X = np.flatnonzero(g.any(0)); Y = np.flatnonzero(g.any(1))
            if not len(X): o.append(None); continue
            x0, x1, y0, y1 = max(0, X[0]-1), min(g.shape[1], X[-1]+2), max(0, Y[0]-1), min(g.shape[0], Y[-1]+2); k = d[y0:y1, x0:x1]; q = k[0, 0]
            if n != 1 and q[3] == 255 and x0 == 0 and y0 == 0 and (k == q).all(): o.append(((int(x1), int(y1)), 0, 0, tuple(int(v) for v in q), n > 1 and not q[:3].any())); continue
            im = y.makeImageSnapshot(); o.append((im if k.shape == d.shape else im.makeSubset(skia.IRect.MakeLTRB(int(x0), int(y0), int(x1), int(y1))), int(x0), int(y0), None, n > 1 and not k[..., :3].any()))
        return o
    def dizi(s):
        w, h = s.q; o = []
        for i, y in enumerate(s.yu):
            f = i == 1; a = np.zeros((h, w, 4), np.float16 if f else np.uint8); y.readPixels(skia.ImageInfo.Make(w, h, skia.kRGBA_F16_ColorType if f else skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType), a, w*(8 if f else 4), 0, 0); o.append(a)
        return o
# ---- yollar
def yol(P, kapali=False):
    p = skia.Path(); p.moveTo(float(P[0][0]), float(P[0][1])); [p.lineTo(float(q[0]), float(q[1])) for q in P[1:]]; (p.close() if kapali else None); return p
def egri(P, kapali=True, g=1.):
    """Noktalardan geçen yumuşak eğri; (x,y,'s') sivri köşe."""
    Q = [(float(q[0]), float(q[1])) for q in P]; S = [len(q) > 2 for q in P]; n = len(Q); p = skia.Path(); p.moveTo(*Q[0]); k = g/6.
    def teg(i):
        if S[i % n]: return (0., 0.)
        a, b = (Q[(i-1) % n], Q[(i+1) % n]) if kapali else (Q[max(0, i-1)], Q[min(n-1, i+1)]); return ((b[0]-a[0])*k, (b[1]-a[1])*k)
    for i in range(n if kapali else n-1): a, b = Q[i], Q[(i+1) % n]; ta, tb = teg(i), teg(i+1); p.cubicTo(a[0]+ta[0], a[1]+ta[1], b[0]-tb[0], b[1]-tb[1], *b)
    if kapali: p.close()
    return p
_LS = {}
def _ls(n):
    if n not in _LS: _LS[n] = np.linspace(0, 1, n)
    return _LS[n]
def turev(P):
    """np.gradient(P, axis=0) ile aynı, çok daha çabuk."""
    d = np.empty_like(P); d[1:-1] = (P[2:]-P[:-2])*.5; d[0] = P[1]-P[0]; d[-1] = P[-1]-P[-2]; return d
def ornek(P, n=40, kapali=False):
    m = skia.PathMeasure(P if isinstance(P, skia.Path) else egri(P, kapali), False); L = m.getLength()/(n-1); g = m.getPosTan; o = [g(L*i) for i in range(n)]; o = [q[0] for q in o if q is not None]
    if not o: q = P[0] if not isinstance(P, skia.Path) else (P.getPoint(0).x(), P.getPoint(0).y()); return np.array([(float(q[0]), float(q[1])+1e-3*i) for i in range(n)])     # boyu sıfır yol (iki nokta üst üste)
    return np.array([(q.x(), q.y()) for q in o+[o[-1]]*(n-len(o))])
def serit(P, w):
    P = np.array([q[:2] for q in P], float) if not isinstance(P, np.ndarray) else P[:, :2].astype(float); n = len(P); d = turev(P); l = np.sqrt(d[:, 0]**2+d[:, 1]**2); l[l < 1e-6] = 1e-6; k = np.asarray(w, float)*.5/l; N_ = np.empty_like(P); N_[:, 0] = -d[:, 1]*k; N_[:, 1] = d[:, 0]*k; p = skia.Path(); p.addPoly([skia.Point(*q) for q in np.concatenate([P+N_, (P-N_)[::-1]]).tolist()], True); return p
def ince(P, w, n=22, us=.7):
    """İki ucu incelen fırça izi."""
    a = ('i', n, us)
    if a not in _LS: _LS[a] = np.sin(np.pi*np.clip(_ls(n), .02, .98))**us
    return serit(ornek(P, n), w*_LS[a])
def kalem(P, w0, w1, n=22): return serit(ornek(P, n), w0+(w1-w0)*_ls(n))
def daire(x, y, r, ry=None): return skia.Path().addOval(skia.Rect.MakeLTRB(x-r, y-(ry or r), x+r, y+(ry or r)))
def dik(x0, y0, x1, y1, r=0): return skia.Path().addRoundRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)
def tum(): return skia.Path().addRect(skia.Rect.MakeLTRB(-600, -600, W+600, H+600))
def topla(L):
    p = skia.Path(); [p.addPath(q) for q in L]; return p
# ---- ışık
@njit(cache=True, fastmath=True, parallel=True)
def _isla(C, HG, h, hb, A, E, D, V, key, KR, no, NR, ort, dik_, S, vx, vy, vol, cila, cx):
    hh, ww = h.shape; o = np.empty((hh, ww, 3), np.float32); vn = V.shape[0]; G0 = 1.0; G1 = .60; G2 = .20
    for y in prange(hh):
        y0 = max(y-1, 0); y1 = min(y+1, hh-1)
        for x in range(ww):
            x0 = max(x-1, 0); x1 = min(x+1, ww-1); gx = (h[y, x1]-h[y, x0])*.5; gy = (h[y1, x]-h[y0, x])*.5; il = 1/math.sqrt(gx*gx+gy*gy+1); nx = -gx*il; ny = -gy*il; nz = il
            a = C[y, x, 3]/255.; r = C[y, x, 0]/255.; g = C[y, x, 1]/255.; b = C[y, x, 2]/255.; r *= r; g *= g; b *= b
            au = A[y, x, 0]/255.; d = min(1., dik_+D[y, x, 0]/255.); k = a*(1-.86*d); u = 1-k; fl = u > 1e-4; fa = au > .003          # altı görünmeyen boyada varak, varaksız yerde altın hesaplanmaz
            if fl or fa:
                ix = int((x/S+vx)*vol) % vn; iy = int((y/S+vy)*vol) % vn; lgx = V[iy, ix, 0]; lgy = V[iy, ix, 1]; lt = V[iy, ix, 2]; le = V[iy, ix, 3]
                ln_ = 1/math.sqrt(lgx*lgx+lgy*lgy+1); vnx = -lgx*ln_; vny = -lgy*ln_; vnz = ln_
                anx = nx*.8+vnx*.55; any_ = ny*.8+vny*.55; anz = max(.2, nz); il = 1/math.sqrt(anx*anx+any_*any_+anz*anz); anx *= il; any_ *= il; anz *= il
            ao = 1/(1+.05*max(0., hb[y, x]-h[y, x])/S)
            R = ort[0]*ao*(1-.25*ny); G = ort[1]*ao*(1-.25*ny); B = ort[2]*ao*(1-.25*ny)
            LR = ort[0]*.55; LG = ort[1]*.55; LB = ort[2]*.55; AR = ort[0]*.8; AG = ort[1]*.8; AB = ort[2]*.8
            for i in range(1+no.shape[0]):
                if i == 0: lx, ly, lz = key[0], key[1], key[2]; kr, kg, kb = KR[0], KR[1], KR[2]
                else:
                    n = no[i-1]; lx = n[0]*S-x; ly = n[1]*S-y; lz = n[2]*S; dz = math.sqrt(lx*lx+ly*ly+lz*lz)+1e-6; z_ = dz/(n[3]*S); f = 1/(1+z_*z_*2.2)-.02
                    if f <= 0: continue
                    il = 1/dz; lx *= il; ly *= il; lz *= il; kr = NR[i-1, 0]*f; kg = NR[i-1, 1]*f; kb = NR[i-1, 2]*f
                di = max(0., (nx*lx+ny*ly+nz*lz+.15)/1.15); R += di*kr; G += di*kg; B += di*kb
                if not (fl or fa): continue
                hx = lx; hy = ly; hz = lz+1; il = 1/math.sqrt(hx*hx+hy*hy+hz*hz); hx *= il; hy *= il; hz *= il
                if fl: q = max(0., vnx*hx+vny*hy+vnz*hz); sp = .30*q**6+1.6*q**40+2.4*q**220; LR += sp*kr; LG += sp*kg; LB += sp*kb
                if fa: q = max(0., anx*hx+any_*hy+anz*hz); sp = .45*q**5+1.5*q**28+2.2*q**160; AR += sp*kr; AG += sp*kg; AB += sp*kb
            q0 = r*R*(k/max(a, 1e-3)); q1 = g*G*(k/max(a, 1e-3)); q2 = b*B*(k/max(a, 1e-3))
            if fl:
                tb = (1+.16*lt)*(1-.45*le); LR *= tb*1.02; LG *= tb*.60; LB *= tb*.185
                mx = max(r, max(g, b))+.02; ss = a*(.30+.90*math.sqrt(mx)); tr = (1-a)+(.12+.88*r/mx)*ss; tg = (1-a)+(.12+.88*g/mx)*ss; t_b = (1-a)+(.12+.88*b/mx)*ss
                q0 += LR*tr*u*1.25; q1 += LG*tg*u*1.25; q2 += LB*t_b*u*1.25
            if fa: q0 = q0*(1-au)+au*AR*1.04; q1 = q1*(1-au)+au*AG*.63; q2 = q2*(1-au)+au*AB*.215
            if cila > 0:                                                                   # cila: yüzeyde kayan geniş pencere yansıması
                w = (x+.42*y)/S-cx; v = math.exp(-(w/150.)**2)+.55*math.exp(-((w-330.)/70.)**2); v *= cila*(.75+.25*nz); q0 += v*.050; q1 += v*.055; q2 += v*.066
            e0 = E[y, x, 0]/255.; e1 = E[y, x, 1]/255.; e2 = E[y, x, 2]/255.
            o[y, x, 0] = q0+e0*e0*1.6; o[y, x, 1] = q1+e1*e1*1.6; o[y, x, 2] = q2+e2*e2*1.6
    return o
@njit(cache=True, fastmath=True, parallel=True)
def _bitir(o, pr, poz, kos):
    hh, ww = o.shape[:2]; z = np.empty((hh, ww, 3), np.uint8)
    for y in prange(hh):
        for x in range(ww):
            u = (x/ww-.5)*1.06; v = (y/hh-.5)*.96; q = u*u+v*v; vg = 1-kos*max(0., q-.06)*1.9
            for k in range(3): c = (o[y, x, k]+pr[y, x, k])*poz*vg; c = c*(1+c*.10)/(1+c*.40+c*c*.06); z[y, x, k] = int(max(0., min(255., 255*math.sqrt(max(0., c)))+.5)) if c > 0 else 0
    return z
def isla(b, key=(-.5, -.65, .65), kr=(1.05, .98, .86), ort=(.30, .33, .42), noktalar=(), dikkat=0., varak=(0., 0.), vol=.9, cila=.6, cx=400., poz=1., kos=.45, parla=.6, esik=.8):
    """dikkat 0-1: bütün boyanın incelmesi. noktalar: [(x,y,z,erim,(r,g,b)),...]"""
    C, HG, A, E, D = b.dizi() if isinstance(b, Lake) else b; S = C.shape[1]/W; HG = HG.astype(np.float32); f = lambda v: np.array(v, np.float32)
    h = (HG[..., 0]-HG[..., 1])*HU*S; hb = cv2.GaussianBlur(h, (0, 0), 7*S); v = f(key[:3]); v /= np.linalg.norm(v); no = f([n[:4] for n in noktalar]).reshape(-1, 4); nr = f([n[4] for n in noktalar]).reshape(-1, 3)
    o = _isla(C, HG, h.astype(np.float32), hb.astype(np.float32), A, E, D, VAR, v, f(kr), no, nr, f(ort), float(dikkat), S, 40000.+varak[0], 40000.+varak[1], float(vol), float(cila), float(cx))
    k = cv2.resize(o, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA); k = np.maximum(k-esik, 0)+cv2.resize((E[..., :3].astype(np.float32)/255.)**2, (k.shape[1], k.shape[0]), interpolation=cv2.INTER_AREA)*.8; pr = cv2.GaussianBlur(k, (0, 0), 6*S)*.5+cv2.GaussianBlur(k, (0, 0), 26*S)*.6; pr = cv2.resize(pr*parla, (h.shape[1], h.shape[0]), interpolation=cv2.INTER_LINEAR)
    return _bitir(o, pr, poz, kos)
def yaz(f, im): cv2.imwrite(f, im[..., ::-1])
__all__ = [n for n in globals() if not n.startswith('__')]
