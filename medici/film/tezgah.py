"""Tezgâh: taş parçalarını siyah mermere oturtur. Tek fizik: parça levhada kayar, döner, kalkar, yerine oturur; dokusu kendisiyle birlikte gider.
Birim: 1920x1080. Parça = çokgen + taş + doku yeri. Sahne = parça listesi. Işık tek: sol üstten, cila parıltısı levhanın üstünden geçer."""
import numpy as np, cv2, skia, math, os, functools
import tas
f32 = np.float32; W, H = 1920, 1080; OLC = float(os.environ.get('OLC', '1')); PW, PH = int(W*OLC), int(H*OLC)
def ss(u): u = min(1., max(0., float(u))); return u*u*(3-2*u)
def ara(u, a, b): return ss((u-a)/(b-a)) if b != a else float(u >= b)
def otur(u, k=.09): u = min(1., max(0., u)); return 1-(1-u)**3*(1-3*k*math.sin(u*math.pi*1.0)) if u < 1 else 1.   # taş yerine otururken yumuşak durur
@functools.lru_cache(None)
def resim(ad): a = tas.al(ad); return skia.Image.fromarray(np.ascontiguousarray(np.dstack([a, np.full(a.shape[:2], 255, np.uint8)])), colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()
def A(*s): return np.array(s, float)
def tasi(x, y): return np.array([[1, 0, x], [0, 1, y], [0, 0, 1.]])
def don(a, cx=0, cy=0): c, s = math.cos(a), math.sin(a); return np.array([[c, -s, cx-c*cx+s*cy], [s, c, cy-s*cx-c*cy], [0, 0, 1.]])
def olc(sx, sy=None, cx=0, cy=0): sy = sx if sy is None else sy; return np.array([[sx, 0, cx-sx*cx], [0, sy, cy-sy*cy], [0, 0, 1.]])
def uygula(M, P): P = np.asarray(P, float); return P@M[:2, :2].T+M[:2, 2]
# --- biçimler
def egri(P, kapali=True, n=10, sert=()):
    """noktalardan geçen yumuşak eğri -> çokgen; sert: köşe kalacak noktaların sırası"""
    P = np.asarray(P, float); m = len(P); O = []; t = np.linspace(0, 1, n, endpoint=False)[:, None]; sert = {i % m for i in sert}
    for i in range(m if kapali else m-1):
        a, b, c, d = (P[(i+k) % m] if kapali else P[min(m-1, max(0, i+k))] for k in (-1, 0, 1, 2)); T1 = (c-a)*.5 if i not in sert else (c-b)*.6; T2 = (d-b)*.5 if (i+1) % m not in sert else (c-b)*.6
        O.append((2*t**3-3*t**2+1)*b+(t**3-2*t**2+t)*T1+(-2*t**3+3*t**2)*c+(t**3-t**2)*T2)
    return np.vstack(O+([] if kapali else [P[-1:]]))
def kutu(x, y, w, h): return A((x, y), (x+w, y), (x+w, y+h), (x, y+h))
def daire(x, y, r, ry=None, n=48, a0=0, a1=2*math.pi): a = np.linspace(a0, a1, n, endpoint=abs(a1-a0) < 6.28); return np.stack([x+r*np.cos(a), y+(ry or r)*np.sin(a)], -1)
def halka(x, y, r0, r1, a0, a1, n=18): return np.vstack([daire(x, y, r1, n=n, a0=a0, a1=a1), daire(x, y, r0, n=n, a0=a1, a1=a0)])
def serit(P, g, n=10, uc=None):
    """yol boyunca şerit; g: genişlik ya da (baş, son) ya da nokta sayısı kadar"""
    C = egri(P, False, n) if n else np.asarray(P, float); d = np.gradient(C, axis=0); d /= np.hypot(*d.T)[:, None]+1e-9; g = np.atleast_1d(g).astype(float); w = np.interp(np.linspace(0, 1, len(C)), np.linspace(0, 1, len(g)), g) if len(g) > 1 else np.full(len(C), g[0]); q = np.stack([-d[:, 1], d[:, 0]], -1)*w[:, None]/2; return np.vstack([C+q, (C-q)[::-1]])
def kemer(x, y, w, h, sivri=0., n=20):
    """altı düz, üstü kemerli açıklık; x: orta, y: alt; sivri 0 yuvarlak, 1 sivri"""
    r = w/2; k = r*(1+sivri*.35); a = np.linspace(math.pi, 0, n); T = np.stack([x+r*np.cos(a), y-(h-k)-k*np.sin(a)**(1-.35*sivri)], -1); return np.vstack([[x-r, y], T, [x+r, y]])
# --- parça
_say = [0]
class Parca:
    __slots__ = 'P tas D ton yon kalk a e parla ad dikis kes delik'.split()
    def __init__(s, P, tas, yer=None, aci=None, buyuk=1., ton=0., yon=None, kalk=0., a=1., parla=1., ad=None, dikis=1., kes=None, delik=None):
        P = np.asarray(P, float); _say[0] += 1; r = np.random.default_rng(abs(hash((tas, round(float(P[0, 0]), 1), round(float(P[0, 1]), 1), len(P)))) % 2**32) if yer is None else np.random.default_rng(int(yer*7919) % 2**32); c = P.mean(0); q = r.random(6)
        s.P = P; s.tas = tas; s.D = tasi(*c)@don(q[2]*6.28 if aci is None else aci)@olc(buyuk)@tasi(-300-q[0]*800, -300-q[1]*800); s.ton = ton; s.yon = yon; s.kalk = kalk; s.a = a; s.e = (q[3]-.5, q[4]-.5); s.parla = parla; s.ad = ad; s.dikis = dikis; s.kes = kes; s.delik = delik
    def kop(s, **k):
        o = object.__new__(Parca)
        for n in s.__slots__: setattr(o, n, getattr(s, n))
        for n, v in k.items(): setattr(o, n, v)
        return o
    def t(s, M): return s.kop(P=uygula(M, s.P), D=M@s.D, kes=None if s.kes is None else uygula(M, s.kes), delik=None if s.delik is None else [uygula(M, q) for q in s.delik])
def ad_(L, ad, tas=None): return [p.kop(ad=ad) if tas is None or p.tas in tas else p for p in L]
def T(L, M):
    """yerine koyar; taşın damarı büyümez, yalnız kesim büyür"""
    k = math.sqrt(abs(np.linalg.det(M[:2, :2])))+1e-9; O = [p.t(M) for p in L]
    if abs(k-1) > .01:
        for p in O: c = p.P.mean(0); p.D = olc(k**-.75, cx=c[0], cy=c[1])@p.D; p.dikis *= k**.45
    return O
def yol_(P, delik=None):
    q = skia.Path(); q.addPoly([skia.Point(x, y) for x, y in P.tolist()], True)
    if delik: q.setFillType(skia.PathFillType.kEvenOdd); [q.addPoly([skia.Point(x, y) for x, y in d.tolist()], True) for d in delik]
    return q
def _kesis(a, b):
    from shapely.geometry import Polygon as Pg
    q = Pg(a).buffer(0).intersection(Pg(b).buffer(0)); q = max(getattr(q, 'geoms', [q]), key=lambda g: g.area) if not q.is_empty else q
    return np.array(q.exterior.coords)[:-1] if q.geom_type == 'Polygon' and not q.is_empty and q.area > 1 else None
def kirp(L, P):
    """L'yi P ile keser; parçanın kendi kesimi varsa ikisinin ortağı kalır"""
    O = []; bel = {}
    for p in L:
        if p.kes is None: O.append(p.kop(kes=P)); continue
        k = p.kes.tobytes()
        if k not in bel: bel[k] = _kesis(p.kes, P)
        if bel[k] is not None: O.append(p.kop(kes=bel[k]))
    return O
_nem = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
def ciz(c, L, isik=(.2, .0), cila=1., gor=None):
    """isik: cila parıltısının levha üstündeki yeri (0..1 arası tarar) ve eğimi"""
    for p in L:
        if p.a <= .003: continue
        if gor is not None and (p.P[:, 0].max() < gor[0] or p.P[:, 0].min() > gor[2] or p.P[:, 1].max() < gor[1] or p.P[:, 1].min() > gor[3]): continue
        q = yol_(p.P, p.delik); x0, y0 = p.P.min(0); x1, y1 = p.P.max(0); a = int(255*min(1, p.a)); m = skia.Matrix(); m.setAll(*[float(v) for v in p.D.ravel()])
        if p.kes is not None: c.save(); c.clipPath(yol_(p.kes), True)
        if p.kalk > .01:
            c.save(); c.translate(p.kalk*13, p.kalk*20); c.drawPath(q, skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0, int(a*.62)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 2+p.kalk*9))); c.restore()
        c.drawPath(q, skia.Paint(AntiAlias=True, Alpha=a, Shader=resim(p.tas).makeShader(skia.TileMode.kMirror, skia.TileMode.kMirror, _nem, m)))
        if p.ton: c.drawPath(q, skia.Paint(AntiAlias=True, Color=skia.Color(*((255,)*3 if p.ton > 0 else (6, 3, 10)), int(a*min(.92, abs(p.ton))))))
        if p.yon:   # taşın kendi gölgesi: (açı, güç) ya da (açı, koyu, açık)
            an, k = p.yon[:2]; ac = p.yon[2] if len(p.yon) > 2 else k*.45; cx, cy = (x0+x1)/2, (y0+y1)/2; r = max(8, abs(math.cos(an))*(x1-x0)/2+abs(math.sin(an))*(y1-y0)/2); d = (math.cos(an)*r, math.sin(an)*r)
            c.drawPath(q, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(cx-d[0], cy-d[1]), skia.Point(cx+d[0], cy+d[1])], [skia.Color(255, 246, 226, int(a*ac)), skia.Color(120, 90, 90, 0), skia.Color(8, 3, 14, int(a*k))], [0., .45, 1.])))
        if cila and p.parla:
            cx, cy = (x0+x1)/2/W, (y0+y1)/2/H; g = math.exp(-(((cx*.8+cy*.45-isik[0]*1.5+p.e[0]*.34)/.16)**2))*.30+max(0, p.e[1]-.2)*.16
            if g*p.parla > .012: r = max(20, (x1-x0+y1-y0)*.45); o = (x0+(x1-x0)*(.5+p.e[0]), y0+(y1-y0)*(.35+p.e[1]*.6)); c.drawPath(q, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kScreen, Shader=skia.GradientShader.MakeRadial(skia.Point(*map(float, o)), float(r), [skia.Color(255, 250, 238, int(a*min(1, g*p.parla*cila))), skia.Color(255, 250, 238, 0)])))
        if p.dikis:
            c.save(); c.clipPath(q, True); w = 1.5*p.dikis+.4
            c.save(); c.translate(w*.7, w*.8); c.drawPath(q, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color=skia.Color(255, 250, 236, int(a*.42)))); c.restore()
            c.save(); c.translate(-w*.7, -w*.8); c.drawPath(q, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color=skia.Color(5, 2, 10, int(a*.5)))); c.restore(); c.restore()
            c.drawPath(q, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.7*p.dikis, StrokeJoin=skia.Paint.kRound_Join, Color=skia.Color(9, 7, 12, int(a*.92))))
        if p.kes is not None: c.restore()
def yuzey(): s = skia.Surface.MakeRaster(skia.ImageInfo.Make(PW, PH, skia.ColorType.kRGBA_8888_ColorType, skia.AlphaType.kPremul_AlphaType)); return s, s.getCanvas()
def kamera(x=W/2, y=H/2, z=1., a=0.): return tasi(W/2, H/2)@don(a)@olc(z)@tasi(-x, -y)
def mat(M): m = skia.Matrix(); m.setAll(*[float(v) for v in M.ravel()]); return m
_vin = [None]
def bitir(im):
    if _vin[0] is None: yy, xx = np.mgrid[0:PH, 0:PW].astype(f32); _vin[0] = (1.03-.30*np.clip(np.hypot((xx/PW-.5)/.72, (yy/PH-.5)/.72), 0, 1.3)**2.6)[..., None].astype(f32)
    q = cv2.resize(im, (PW//6, PH//6), interpolation=cv2.INTER_AREA).astype(f32); q = cv2.GaussianBlur(np.maximum(q-150, 0), (0, 0), 7*OLC+.6)
    return np.clip(im*_vin[0]+cv2.resize(q, (PW, PH), interpolation=cv2.INTER_LINEAR)*.34, 0, 255).astype(np.uint8)
def kareler(is_, isik=.2, cila=1.):
    """is_: [(kamera, ekrandaki pencere ya da None, parçalar)] -> BGR kare; her pencerenin altında siyah mermer"""
    s, c = yuzey(); c.scale(OLC, OLC); c.clear(skia.Color(10, 9, 12))
    for K, pen, L in is_:
        c.save()
        if pen is not None: c.clipPath(yol_(pen), True)
        c.concat(mat(K)); I = np.linalg.inv(K); q = uygula(I, kutu(0, 0, W, H) if pen is None else np.clip(pen, (-40, -40), (W+40, H+40))); x0, y0 = q.min(0)-4; x1, y1 = q.max(0)+4; m = skia.Matrix(); m.setScale(1.6, 1.6)
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), skia.Paint(Shader=resim('kara').makeShader(skia.TileMode.kMirror, skia.TileMode.kMirror, _nem, m))); ciz(c, L, (isik, 0), cila, (x0-60, y0-60, x1+60, y1+60)); c.restore()
    return bitir(s.toarray(colorType=skia.ColorType.kBGRA_8888_ColorType)[..., :3])
def kare(katlar, kam=None, isik=.2, cila=1.):
    """katlar: parça listesi (ya da listeler) -> BGR kare"""
    return kareler([(kamera() if kam is None else kam, None, [p for L in katlar for p in L] if katlar and isinstance(katlar[0], list) else katlar)], isik, cila)
# --- dönüşüm: bir resmin taşları kayıp öteki resmi kurar
def esnek(P, n=72):
    P = np.vstack([P, P[:1]]); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; s = np.arange(n)/n*d[-1]; Q = np.stack([np.interp(s, d, P[:, i]) for i in (0, 1)], -1); x, y = Q.T; return Q if (x*np.roll(y, -1)-y*np.roll(x, -1)).sum() > 0 else Q[::-1]
def alan(P): x, y = P.T; return abs((x*np.roll(y, -1)-y*np.roll(x, -1)).sum())/2
def esle(LA, LB):
    """aynı taş aynı taşa, büyük büyüğe, yakın yakına -> [(a, b)] (b'nin sırasıyla)"""
    from scipy.optimize import linear_sum_assignment as lsa
    a = np.array([[*p.P.mean(0), math.sqrt(alan(p.P)+1)] for p in LA]); b = np.array([[*p.P.mean(0), math.sqrt(alan(p.P)+1)] for p in LB]); C = np.hypot(a[:, None, 0]-b[None, :, 0], a[:, None, 1]-b[None, :, 1])*.55+np.abs(a[:, None, 2]-b[None, :, 2])*1.6+np.array([[(0 if p.tas == q.tas else 420)-(1600 if p.ad and p.ad == q.ad else 0) for q in LB] for p in LA]); u = lambda L: np.array([np.ptp(p.P[:, 0]) > 1300 for p in L]); C += 4000*(u(LA)[:, None] != u(LB)[None, :]); i, j = lsa(C); return {int(y): int(x) for x, y in zip(i, j) if C[x, y] < 3000}
def etiket(L, g): return [p.kop(ad=f'{g}:{i}') for i, p in enumerate(L)]
class Donus:
    """LA -> LB. Eşi olmayan taş kalkıp küçülerek gider, yeni gelen kenardan kayıp oturur. 'grup:no' etiketli taşlar birlikte yürür (yüz dağılmaz). Pencere içi (kes) kendi penceresinde değişir."""
    def __init__(s, LA, LB, dag=.45, yay=60., tohum=3, yeni=(.12, .6)):
        s.yeni = yeni
        s.A, s.B = LA, LB; s.mer = [{a: np.vstack([p.P for p in L if p.ad == a]).mean(0) for a in {p.ad for p in L if p.ad and p.ad[0] == '#'}} for L in (LA, LB)]; g_ = lambda p: (p.kes is None and p.ad != 'yeni' and not (p.ad and p.ad[0] == '#')) or (p.ad and ':' in p.ad); ia = [i for i, p in enumerate(LA) if g_(p)]; ib = [j for j, p in enumerate(LB) if g_(p)]; e = esle([LA[i] for i in ia], [LB[j] for j in ib]) if ia and ib else {}; s.e = {ib[j]: ia[i] for j, i in e.items()}
        r = np.random.default_rng(tohum); cb = np.array([p.P.mean(0) for p in LB]); x = (cb-cb.min(0))/(np.ptp(cb, axis=0)+1e-6); s.g = (x[:, 0]*.6+x[:, 1]*.1+r.random(len(LB))*.3)*dag; s.dag = dag; s.r = r.random((max(len(LA), len(LB)), 3)); s.yay = yay; s.k = [i for i in range(len(LA)) if i not in set(s.e.values())]; s.o = {}; s.grup = set()
        G = {}; [G.setdefault(p.ad.split(':')[0], []).append(j) for j, p in enumerate(LB) if p.ad and ':' in p.ad and j in s.e and LA[s.e[j]].ad == p.ad]
        for J in G.values(): s.g[J] = s.g[J].mean(); s.grup |= set(J)
        for j, i in s.e.items():
            P, Q = esnek(LA[i].P), esnek(LB[j].P); f = lambda X: (X-X.mean(0))/(np.ptp(X, axis=0)+1e-6); a, b = f(P), f(Q); k = 0 if j in s.grup else min(range(0, 72, 2), key=lambda k: ((a-np.roll(b, -k, 0))**2).sum()); s.o[j] = (P, np.roll(Q, -k, 0))
    def __call__(s, u):
        if u <= 0: return s.A
        if u >= 1: return s.B
        O = []; nA, nB = len(s.A), len(s.B); kay = lambda P, v: (1-v)*(H+90-P[:, 1].min() if P[:, 1].mean() > H*.5 else -(P[:, 1].max()+90)); yas = lambda p: p.kes is not None or (p.ad and p.ad[0] == '#')
        for i in s.k:
            p = s.A[i]; g = .04 if yas(p) else s.r[i, 0]*s.dag*.6; v = ara(u, g, g+.45); c = p.P.mean(0)
            if v >= .99: continue
            if yas(p): c = p.kes.mean(0) if p.kes is not None else s.mer[0][p.ad]; q = p.t(olc(1-v, cx=c[0], cy=c[1]))                       # pencere içiyle birlikte kapanır
            elif np.ptp(p.P[:, 0]) > 1300: q = p.t(tasi(0, kay(p.P, 1-v))); q.kalk = v*.6
            else: q = p.t(tasi(0, -40*v)@don(v*(s.r[i, 1]-.5)*1.4*min(1, 190/(max(np.ptp(p.P, axis=0))+1)), *c)@olc(1-v, cx=c[0], cy=c[1])); q.kalk = v
            O.append((i/nA, q))
        for j, q in enumerate(s.B):
            v = ara(u, s.g[j], s.g[j]+1-s.dag); h = math.sin(math.pi*v); gr = j in s.grup; zb = j/nB+.0005
            if j in s.o:
                p = s.A[s.e[j]]; P, Q = s.o[j]; z = s.e[j]/nA*(1-v)+zb*v
                if v >= .999: O.append((zb, q)); continue
                if v <= .001: O.append((s.e[j]/nA, p)); continue
                d = Q.mean(0)-P.mean(0); n = A(-d[1], d[0])/(np.hypot(*d)+1e-6); R = P*(1-v)+Q*v+(0 if gr else n*s.yay*h*(s.r[j, 1]-.5)*min(1, np.hypot(*d)/200))
                DP = tasi(*(R.mean(0)-P.mean(0)))@p.D; DQ = tasi(*(R.mean(0)-Q.mean(0)))@q.D; ton = p.ton*(1-v)+q.ton*v; al = p.a*(1-v)+q.a*v; dk = p.dikis*(1-v)+q.dikis*v; y = p.yon if v < .5 else q.yon; y = tuple([y[0]]+[z_*abs(2*v-1) for z_ in (y[1:] if len(y) > 2 else (y[1], y[1]*.45))]) if y else None; N_ = dict(delik=None, kes=None, ton=ton, kalk=h*(.12 if gr else .7), yon=y, dikis=dk)
                if q.kes is not None: ck = q.kes.mean(0); N_['kes'] = ck+(q.kes-ck)*(1+5*(1-v)**1.6)
                if p.tas == q.tas: O.append((z, (p if v < .5 else q).kop(P=R, D=DP if v < .5 else DQ, a=al, **N_)))
                else: O.append((z, p.kop(P=R, D=DP, a=al, **N_))); w = ara(v, .25, .75); O += [(z+1e-7, q.kop(P=R, D=DQ, a=w*al, **N_))] if w > 0 else []
            elif yas(q) or q.ad == 'yeni':
                v = ara(u, .3, .85) if yas(q) else ara(u, *s.yeni)
                if v <= .01: continue
                if yas(q): c = q.kes.mean(0) if q.kes is not None else s.mer[1][q.ad]; m = q.t(olc(v, cx=c[0], cy=c[1]))                        # pencere içiyle birlikte açılır
                else: m = q.kop(a=v*q.a, kalk=1-v)
                O.append((zb-(1 if q.ad == 'yeni' else 0), m))
            elif v > .01:
                c = q.P.mean(0)
                if np.ptp(q.P[:, 0]) > 1300: m = q.t(tasi(0, kay(q.P, v))); m.kalk = (1-v)*.6; O.append((zb-1, m))                      # gök üstten, yer alttan bütün levha olarak, her şeyin altında kayar
                else: k = min(1, 190/(max(np.ptp(q.P, axis=0))+1)); m = q.t(tasi((1-v)*(s.r[j, 1]-.5)*260, (1-v)*90)@don((1-v)*(s.r[j, 2]-.5)*1.6*k, *c)@olc(.25+.75*v, cx=c[0], cy=c[1])); m.kalk = 1-v; m.a = min(1, v*3)*q.a; O.append((zb, m))
        O.sort(key=lambda t: t[0]); return [p for _, p in O]
# --- yazı: harf harf kesilmiş taş, ya da düz yazı
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'font')
@functools.lru_cache(None)
def yuz_tipi(ad): return skia.Typeface.MakeFromFile(f'{FONT}/{ad}')
def _kontur(q):
    O = []; it = skia.PathMeasure(q, False)
    while True:
        L = it.getLength()
        if L > 0: n = max(8, int(L/3.2)); O.append(np.array([[p.x(), p.y()] for p in (it.getPosTan(L*i/n)[0] for i in range(n))]))
        if not it.nextContour(): return O
def harfler(s, x, y, boy, tas='fildis', font='Cinzel_700Bold.ttf', ara_=.06, orta=True, y0=5000, **k):
    """taş harfler; x orta, y taban çizgisi"""
    f = skia.Font(yuz_tipi(font), boy); g = f.textToGlyphs(s); w = [a+boy*ara_ for a in f.getWidths(g)]; X = x-(sum(w)-boy*ara_)/2 if orta else x; O = []
    for i, (h, a) in enumerate(zip(g, w)):
        q = f.getPath(h)
        if q is not None and not q.isEmpty():
            K = sorted((c+A(X, y) for c in _kontur(q)), key=alan, reverse=True); ust = []
            for c in K:
                ic = next((u for u in ust if u.P[:, 0].min() < c[:, 0].min() and u.P[:, 0].max() > c[:, 0].max() and u.P[:, 1].min() < c[:, 1].min() and u.P[:, 1].max() > c[:, 1].max()), None)
                if ic is None: ust.append(Parca(c, tas, y0+i, .1, .6, dikis=.7, delik=[], **{'ad': f'harf{i}', **k}))
                else: ic.delik.append(c)
            O += ust
        X += a
    return O
def yazi(im, s, y=965, boy=46, a=1., font='EBGaramond_500Medium.ttf', renk=(246, 236, 214)):
    """altta okunur düz yazı"""
    if a <= .01 or not s: return im
    S, c = yuzey(); c.scale(OLC, OLC); f = skia.Font(yuz_tipi(font), boy); w = f.measureText(s); x = (W-w)/2
    c.drawString(s, x, y, f, skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0, 230), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9), Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=9)); c.drawString(s, x, y, f, skia.Paint(AntiAlias=True, Color=skia.Color(*renk)))
    q = S.toarray(colorType=skia.ColorType.kBGRA_8888_ColorType).astype(f32); m = q[..., 3:]/255*a; return np.clip(im*(1-m)+q[..., :3]*a, 0, 255).astype(np.uint8)
