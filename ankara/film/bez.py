"""Otağ bezi motoru. Her şey dikilmiş kumaştır: renk, yükseklik, kumaş türü ve iplik yönü ayrı ayrı çizilir, ışık hepsine birden hesaplanır.
Tek fizik: ışık bir kabarıklığa çarpar ya da bezin arkasından geçer. Işık gezince gölge de gezer; örtünün altında kalan şey kabartısından belli olur."""
import os; os.environ.setdefault('NUMBA_NUM_THREADS', '4')
import math, numpy as np, skia, cv2
from numba import njit, prange, set_num_threads
W, H = 1920, 1080
YER = os.path.dirname(os.path.abspath(__file__)); ONB = os.environ.get('BEZ_ONBELLEK', '/tmp/claude-0/s/095840449256/scratchpad/bez_onb'); os.makedirs(ONB, exist_ok=True)
HU = 64.                                                                                   # yükseklik birimi: tuvaldeki 1 = 64 piksel
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def kar(a, b, u): u = max(0., min(1., u)); return tuple(a[i]*(1-u)+b[i]*u for i in range(3))
def sm(t, a=0., b=1.): u = (t-a)/(b-a) if b != a else float(t >= a); u = max(0., min(1., u)); return u*u*(3-2*u)
def ln(t, a, b): return max(0., min(1., (t-a)/(b-a)))
def renk(c, a=1.): return skia.Color(*(int(max(0, min(255, v))) for v in c[:3]), int(255*max(0., min(1., a))))
# ---- kökboya renkleri
KIZIL, NAR, BORDO, KIREM, ALTIN, SAFRAN, HARDAL, FIL = rgb('b3202a'), rgb('d63a34'), rgb('6d1424'), rgb('c8553a'), rgb('d9a441'), rgb('eeb13c'), rgb('b98127'), rgb('f3e7cd')
LACI, CIVIT, GOK, TURKU, ZEYTIN, YESIL, KOYUY, MOR = rgb('1c2a56'), rgb('27407c'), rgb('5c86ad'), rgb('3f8f92'), rgb('7a7d3a'), rgb('3f7a4c'), rgb('1f4536'), rgb('5b3568')
GECE, SIYAH, KAHVE, TOPRAK, KUM, SAMAN, KEMIK, GUL = rgb('10173a'), rgb('1b1620'), rgb('55341f'), rgb('96633a'), rgb('d8b57a'), rgb('e6cf92'), rgb('efe2c2'), rgb('d98a78')
TEN = rgb('dba67c')
# ---- dokular: (parlaklık, yükseklik) karoları, 512
N = 512
def _gur(n, s, r):
    a = np.fft.ifft2(np.fft.fft2(r.standard_normal((n, n)))*np.exp(-2*(np.pi*s)**2*(np.fft.fftfreq(n)[:, None]**2+np.fft.fftfreq(n)[None]**2))).real; return (a/a.std()).astype(np.float32)
def _dokular():
    f = os.path.join(ONB, 'doku8.npz')
    if os.path.exists(f): z = np.load(f); return {k: z[k] for k in z.files}
    r = np.random.default_rng(3); y, x = np.mgrid[0:N, 0:N].astype(np.float32); D = {}; T2 = 2*np.pi
    bul = _gur(N, 40, r); ince = _gur(N, .7, r); orta = _gur(N, 5, r)
    # düz dokuma: 4 px atkı, 4 px çözgü
    p = 4.; a = np.abs(np.sin(np.pi*x/p)); b = np.abs(np.sin(np.pi*y/p)); us = ((np.floor(x/p)+np.floor(y/p)) % 2) > .5; h = np.where(us, a*(.6+.4*np.sin(np.pi*((y/p) % 1))), b*(.6+.4*np.sin(np.pi*((x/p) % 1)))); tx = 1+.05*np.repeat(r.standard_normal((1, N//4)), 4, 1).repeat(N, 0)+.05*np.repeat(r.standard_normal((N//4, 1)), 4, 0).repeat(N, 1)
    D['dok'] = np.stack([.955+.045*h, h]); D['dok'][0] *= (1+(tx-1)*.38)*(1+.022*bul+.014*orta)
    # atlas: uzun yatay atlamalar, çok ince
    s = np.zeros((N, N), np.float32)
    for i in range(0, N, 2): k = r.integers(0, N); L = np.roll((np.arange(N) % 64) < 60, k); s[i:i+2] = np.where(L, 1., .72)*(1+.06*r.standard_normal())
    s = cv2.GaussianBlur(np.pad(s, 8, 'wrap'), (0, 0), .6)[8:-8, 8:-8]; D['atl'] = np.stack([.90+.10*s+.012*bul, .22*s])
    # kadife: tüy, yer yer yatmış
    t = .75*ince+.25*_gur(N, 1.3, r); tar = _gur(N, 2.2, r); tar = cv2.blur(np.pad(tar, 32, 'wrap'), (3, 25))[32:-32, 32:-32]; tar /= tar.std(); y_ = 1+.050*t+.035*bul+.030*orta+.028*tar; D['kad'] = np.stack([y_*.93, .5+.20*t+.03*orta+.05*tar])
    # keçe: lif
    L = np.zeros((N, N), np.float32)
    for i in range(5200):
        u, v, q, l, b_ = r.uniform(0, N), r.uniform(0, N), r.uniform(0, 6.3), r.uniform(5, 20), r.uniform(-1.3, 1.3); P = np.array([[u+math.cos(q+b_*k)*l*k, v+math.sin(q+b_*k)*l*k] for k in np.linspace(0, 1, 7)]); g = np.zeros_like(L) if False else L; c_ = float(r.uniform(-1, 1))
        for dx in (-N, 0, N):
            for dy in (-N, 0, N):
                Q = P+[dx, dy]
                if Q[:, 0].max() > 0 and Q[:, 0].min() < N and Q[:, 1].max() > 0 and Q[:, 1].min() < N: cv2.polylines(L, [np.int32(Q*16)], False, c_, 1, cv2.LINE_AA, 4)
    L = cv2.GaussianBlur(np.pad(L, 8, 'wrap'), (0, 0), .55)[8:-8, 8:-8]; D['kec'] = np.stack([.93+.075*L+.022*orta+.030*bul+.02*ince, .5+.42*L+.10*orta+.05*ince])
    # iplik: yan yana iplikler (nakış dolgusu), 5 px; uçları kaydırmalı
    p = 5.12; n = int(N/p); ton = r.standard_normal(n); kay = r.integers(0, N, n); i = np.minimum((x*0+y)/p, n-1e-3); j = i.astype(int); f_ = i-j; boy = 112; u = ((x+kay[j]) % N); uc = np.abs(((u % boy)/boy)-.5)*2; bas = .55+.45*np.clip((1-uc)*boy/2/4., 0, 1); par = ((u//boy).astype(int)*7+j*13) % 11/11.-.5
    h = np.sqrt(np.clip(1-(2*f_-1)**2, 0, 1))*(.35+.65*bas); lif = np.sin((x*.9+y*2.2)*.9+j*2.)*.5; D['ipl'] = np.stack([(.62+.38*h)*(1+.055*ton[j]+.07*par)+.03*lif*h, h])
    # sırma: kalın yaldız tel, tuğla düzeninde tutturulmuş
    p = 6.4; n = int(N/p); i = y/p; j = np.minimum(i.astype(int), n-1); f_ = i-i.astype(int); u = (x+(j//2 % 2)*16) % 32; tut = np.exp(-((u-16)/2.0)**2); h = np.sqrt(np.clip(1-(2*f_-1)**2, 0, 1))*(1-.55*tut); sar = .5+.5*np.sin((x+y*.6)*2.1); D['sir'] = np.stack([(.50+.50*h)*(1+.06*r.standard_normal(n)[j])*(1-.18*tut)+.06*sar*h, h*(.85+.15*sar)])
    # tül: seyrek göz
    p = 4.; a = np.exp(-((((x/p) % 1)-.5)/.24)**2); b = np.exp(-((((y/p) % 1)-.5)/.24)**2); g = np.maximum(a, b)*(1+.10*orta); D['tul'] = np.stack([.95+.05*g, g])
    D = {k: np.clip(v, 0, 1.15).astype(np.float32) for k, v in D.items()}; np.savez(f, **D); return D
_D = _dokular(); SO = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
def _im(a): return skia.Image.fromarray(np.clip(a*255, 0, 255).astype(np.uint8), skia.kRGBA_8888_ColorType).withDefaultMipmaps()
_T = {k: (_im(np.dstack([v[0]/1.0]*3+[np.ones((N, N))])), _im(np.dstack([v[1], v[1]*0, v[1]*0, np.ones((N, N))]))) for k, v in _D.items()}
_g = np.clip(.88+.12*_D['tul'][1], 0, 1); _T['tul'] = (_im(np.dstack([_D['tul'][0]*_g]*3+[_g])), _T['tul'][1])
# kumaş: doku, kadife, atlas, sırma payı, doku yüksekliği(px), bez kalınlığı (arkadan ışığı keser)
MAT = {'bez': ('dok', .0, .06, 0., .30, .50), 'keten': ('dok', .0, .0, 0., 1.0, .55), 'atlas': ('atl', .0, .75, 0., .35, .55), 'kadife': ('kad', 1., .0, 0., .34, 1.25), 'kece': ('kec', .45, .0, 0., .60, 1.35), 'iplik': ('ipl', .0, .50, 0., 1.5, 1.05), 'sirma': ('sir', .0, .15, 1., 1.6, 1.5), 'tul': ('tul', .0, .05, 0., .22, .10), 'ten': ('atl', .04, .12, 0., .18, .85)}
_S = {}
def _sha(d, k, aci, ol, kx=0., ky=0.):
    a = (d, k, round(aci, 2), round(ol, 3), kx, ky)
    if a not in _S:
        if len(_S) > 4000: _S.clear()
        m = skia.Matrix(); m.preTranslate(kx, ky); m.preRotate(math.degrees(aci)); m.preScale(ol, ol); _S[a] = _T[d][k].makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, SO, m)
    return _S[a]
def _c4(r, g, b, a=1.): return skia.Color4f(float(r), float(g), float(b), float(a))
KIC = skia.kInner_BlurStyle; KNO = skia.kNormal_BlurStyle
def bul(s, st=KNO): return skia.MaskFilter.MakeBlur(st, max(.3, s))
def _p(**k): return skia.Paint(AntiAlias=True, **k)
ART = skia.BlendMode.kPlus
def kalemle(p, w, uc=skia.Paint.kRound_Cap): p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeCap(uc); p.setStrokeJoin(skia.Paint.kRound_Join); return p
class Bez:
    """Beş tuval: C renk, H yükseklik (R yukarı, G aşağı, B kalınlık), M kumaş (kadife, atlas, sırma), Y iplik yönü, E kendi ışığı."""
    def __init__(s, S=1., w=W, h=H, saydam=False):
        s.S, s.w, s.h = S, w, h; q = (max(1, int(round(w*S))), max(1, int(round(h*S)))); s.q = q
        I = lambda ct: skia.Surface.MakeRaster(skia.ImageInfo.Make(*q, ct, skia.kPremul_AlphaType)); s.yu = [I(skia.kRGBA_8888_ColorType), I(skia.kRGBA_F16_ColorType), I(skia.kRGBA_8888_ColorType), I(skia.kRGBA_8888_ColorType), I(skia.kRGBA_8888_ColorType)]; s.k = [y.getCanvas() for y in s.yu]; s.C, s.H, s.M, s.Y, s.E = s.k
        for c in s.k: c.clear(0); c.scale(S, S)
        if not saydam: s.E.clear(skia.ColorBLACK)
    def save(s): [c.save() for c in s.k]
    def restore(s): [c.restore() for c in s.k]
    def tasi(s, x, y): [c.translate(x, y) for c in s.k]
    def don(s, a): [c.rotate(math.degrees(a)) for c in s.k]
    def olc(s, x, y=None): [c.scale(x, x if y is None else y) for c in s.k]
    def kirp(s, p): [c.clipPath(p, True) for c in s.k]
    def ekle(s, m): [c.concat(m) for c in s.k]
    def kat(s, a): r = None; [c.saveLayerAlpha(r, int(255*a)) for c in s.k]                 # yarı saydam katman
    def olcek(s): m = s.C.getTotalMatrix(); return math.sqrt(abs(m.getScaleX()*m.getScaleY()-m.getSkewX()*m.getSkewY()))/s.S
    def _yon(s, a):
        m = s.C.getTotalMatrix(); ca, sa = math.cos(a), math.sin(a); x = m.getScaleX()*ca+m.getSkewX()*sa; y = m.getSkewY()*ca+m.getScaleY()*sa; q = math.atan2(y, x); return .5+.5*math.cos(2*q), .5+.5*math.sin(2*q)
    # ---- parça
    def parca(s, p, col, mat='bez', h=5., kab=10., kabH=4., aci=0., ol=1., a=1., ton=None, kal=1., pay=0., iz=0., kay=(0, 0), dokuH=1.):
        """p yolu; h yerden yükseklik; kab/kabH kenardan içeri kabarma; ton=(x0,y0,x1,y1,renk2) ya da ('r',x,y,r,renk2); iz: alttakinin kabartısı ne kadar geçer."""
        d, ve, at, si, dh, kl = MAT[mat]; ol = ol*s.dol; sh = _sha(d, 0, aci, ol, *kay)
        if ton is None: s.C.drawPath(p, _p(Shader=sh, ColorFilter=skia.ColorFilters.Blend(renk(col), skia.BlendMode.kModulate), Alphaf=a))
        else:
            g = skia.GradientShader.MakeRadial((ton[1], ton[2]), ton[3], [renk(ton[4]), renk(col)]) if ton[0] == 'r' else skia.GradientShader.MakeLinear([(ton[0], ton[1]), (ton[2], ton[3])], [renk(col), renk(ton[4])])
            s.C.drawPath(p, _p(Shader=g, Alphaf=a)); s.C.drawPath(p, _p(Shader=sh, Alphaf=a, BlendMode=skia.BlendMode.kMultiply)) if mat != 'tul' else None
        z = s.olcek()                                                                      # yükseklik de ölçekle büyür
        s.H.drawPath(p, skia.Paint(_c4(h*z/HU, 0, kl*kal*.25, a*(1-iz)), None)) if False else None
        q = _p(); q.setColor4f(_c4(h*z/HU, 0, kl*kal*.25, a*(1-iz))); s.H.drawPath(p, q)
        if kabH: q = _p(BlendMode=ART, MaskFilter=bul(kab*.5, KIC)); q.setColor4f(_c4(kabH*z/HU*a, 0, 0, 1)); s.H.drawPath(p, q)
        if dh*dokuH: q = _p(BlendMode=ART, Shader=_sha(d, 1, aci, ol, *kay)); q.setColorFilter(skia.ColorFilters.Blend(renk((255*min(1, dh*dokuH*a/HU*4), 0, 0)), skia.BlendMode.kModulate)); s.HD(p, q)
        if pay: q = kalemle(_p(BlendMode=ART), pay*2); q.setColor4f(_c4(0, 0, .16, 1)); s.H.save(); s.H.clipPath(p, True); s.H.drawPath(p, q); s.H.restore()
        q = _p(); q.setColor4f(_c4(ve, at, si, a)); s.M.drawPath(p, q); q = _p(); q.setColor4f(_c4(*s._yon(aci), 0, a)); s.Y.drawPath(p, q)
        if s.isiksiz: q = _p(Color=skia.Color(0, 0, 0, int(255*a))); s.E.drawPath(p, q)
    isiksiz = True; dol = 1.; bas_olc = 1.                                                               # dol: büyütülen kişide dokuyu ince tutar
    def HD(s, p, q): s.H.drawPath(p, q)
    def kabart(s, p, g, blur=8., kirp=None):
        """Yalnız yüksekliğe ekler (g>0) ya da çukurlaştırır (g<0): burun, elmacık, kat."""
        z = s.olcek(); q = _p(BlendMode=ART, MaskFilter=bul(blur)); v = abs(g)*z/HU; q.setColor4f(_c4(v if g > 0 else 0, v if g < 0 else 0, 0, 1))
        if kirp is not None: s.H.save(); s.H.clipPath(kirp, True)
        s.H.drawPath(p, q)
        if kirp is not None: s.H.restore()
    def kivrim(s, P, w, g, kirp=None, sol=.6):
        """Kumaş katı: P boyunca incelen sırt, yanında çukuru."""
        q = ince(P, w); s.kabart(q, g, w*.34, kirp); r = skia.Path(q); d = np.array(P[-1][:2], float)-np.array(P[0][:2], float); L = max(1e-6, np.hypot(*d)); r.offset(-d[1]/L*w*.8, d[0]/L*w*.8); s.kabart(r, -g*sol, w*.36, kirp)
    def boya(s, p, col, a=1., blur=0., mod=None): 
        """Yalnız renge: allık, gölge, kir."""
        q = _p(Color=renk(col, a)); (q.setMaskFilter(bul(blur)) if blur else None); (q.setBlendMode(mod) if mod else None); s.C.drawPath(p, q)
    # ---- iplik işleri
    def ip(s, p, col, w=2.4, a=1., hh=1.6, sat=.5, met=0., yon=None):
        """Tek iplik ya da iplik demeti (yol çok parçalı olabilir)."""
        z = s.olcek(); s.C.drawPath(p, kalemle(_p(Color=renk(col, a)), w)); q = _p(BlendMode=ART); (q.setMaskFilter(bul(max(.45, w*.22), KIC)) if w*z > 2.2 else None); kalemle(q, w); q.setColor4f(_c4(hh*z/HU*a, 0, .06*a, 1)); s.H.drawPath(p, q); q = kalemle(_p(), w); q.setColor4f(_c4(0, sat, met, a)); s.M.drawPath(p, q)
        if yon is not None: q = kalemle(_p(), w); q.setColor4f(_c4(*s._yon(yon), 0, a)); s.Y.drawPath(p, q)
    def dikis(s, p, col, L=11., ara=9., w=2.6, a=1., cuk=1.6, faz=0., met=0.):
        """Görünen dikiş; altındaki kumaşı hafif çeker."""
        z = s.olcek(); e = skia.DashPathEffect.Make([L, ara], faz); q = kalemle(_p(BlendMode=ART, MaskFilter=bul(w*1.5)), w*3.2); q.setColor4f(_c4(0, cuk*z/HU*a, 0, 1)); s.H.drawPath(p, q)
        for c, q in ((s.C, _p(Color=renk(col, a))), (s.H, None), (s.M, None)):
            if q is None: q = _p(BlendMode=ART if c is s.H else skia.BlendMode.kSrcOver); q.setColor4f(_c4(w*.9*z/HU*a, 0, .05, 1) if c is s.H else _c4(0, .5*(1-met), met, a))
            kalemle(q, w); q.setPathEffect(e); c.drawPath(p, q)
    def kordon(s, p, col, w=6., a=1., met=1., h=2.4, koyu=.45):
        """Bükümlü kordon: yol boyunca eğik lifler."""
        z = s.olcek(); q = kalemle(_p(Color=renk(kar(col, (20, 10, 8), koyu), a)), w); s.C.drawPath(p, q); q = kalemle(_p(BlendMode=ART, MaskFilter=bul(w*.28, KIC)), w); q.setColor4f(_c4(h*z/HU*a, 0, .12, 1)); s.H.drawPath(p, q); q = kalemle(_p(), w); q.setColor4f(_c4(0, .5*(1-met), met, a)); s.M.drawPath(p, q)
        if w*z*s.S > 2.0:
            ad = w*.62; b = skia.Path(); b.moveTo(-ad*.75, w*.46); b.cubicTo(-ad*.35, w*.50, ad*.10, -w*.50, ad*.95, -w*.46); b.cubicTo(ad*.55, -w*.30, ad*.25, w*.44, -ad*.75, w*.46); b.close(); e = skia.Path1DPathEffect.Make(b, ad, 0, skia.Path1DPathEffect.kRotate_Style); s.C.drawPath(p, _p(Color=renk(col, a), PathEffect=e, Style=skia.Paint.kStroke_Style)); q = _p(BlendMode=ART, PathEffect=e, Style=skia.Paint.kStroke_Style); q.setColor4f(_c4(w*.16*z/HU*a, 0, 0, 1)); s.H.drawPath(p, q)
    def isik(s, p, col, a=1., blur=0.):
        q = _p(Color=renk(col, a), BlendMode=ART); (q.setMaskFilter(bul(blur)) if blur else None); s.E.drawPath(p, q)
    def koy(s, im, x=0., y=0., S=1., a=1.):
        """Önceden çizilmiş katman (Bez.resim) basar."""
        for c, i in zip(s.k, im): c.save(); c.translate(x, y); c.scale(1/S, 1/S); c.drawImage(i, 0, 0, SO, skia.Paint(Alphaf=a)); c.restore()
    def pusla(s, col, a):
        """Saydam katmandaki her şeyi uzak hava rengine çeker."""
        s.C.save(); s.C.resetMatrix(); s.C.drawPaint(skia.Paint(Color=renk(col, a), BlendMode=skia.BlendMode.kSrcATop)); s.C.restore()
    def resim(s): return [y.makeImageSnapshot() for y in s.yu]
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
def ornek(P, n=40, kapali=False):
    """Noktalardan geçen eğriyi eşit aralıkla örnekler."""
    m = skia.PathMeasure(egri(P, kapali), False); L = m.getLength(); o = []
    for i in range(n):
        q = m.getPosTan(L*i/(n-1)); o.append((q[0].x(), q[0].y()))
    return np.array(o)
def serit(P, w):
    P = np.asarray([q[:2] for q in P], float); n = len(P); d = np.gradient(P, axis=0); d /= np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-6)[:, None]; Nn = np.stack([-d[:, 1], d[:, 0]], 1); w = np.broadcast_to(np.asarray(w, float), (n,))[:, None]*.5; return yol(np.concatenate([P+Nn*w, (P-Nn*w)[::-1]]), True)
def ince(P, w, n=22):
    """İki ucu incelen şerit."""
    Q = ornek(P, n); u = np.linspace(0, 1, n); return serit(Q, w*np.sin(np.pi*np.clip(u, .02, .98))**.7)
def daire(x, y, r, ry=None): return skia.Path().addOval(skia.Rect.MakeLTRB(x-r, y-(ry or r), x+r, y+(ry or r)))
def dik(x0, y0, x1, y1, r=0): return skia.Path().addRoundRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)
def yaprak(x, y, a, L, en, kiv=0.):
    ca, sa = math.cos(a), math.sin(a); f = lambda u, v: (x+(u*ca-v*sa), y+(u*sa+v*ca)); p = skia.Path(); p.moveTo(x, y); u = f(L, kiv*L); p.cubicTo(*f(L*.28, -en), *f(L*.72, -en*.8+kiv*L*.6), *u); p.cubicTo(*f(L*.72, en*.8+kiv*L*.6), *f(L*.28, en), x, y); p.close(); return p
def tum(): return skia.Path().addRect(skia.Rect.MakeLTRB(-400, -400, W+400, H+400))
# ---- ışık
@njit(cache=True, fastmath=True, parallel=True)
def _isla(C, HG, h, hb, hk, M, Y, E, AR, key, KR, noktalar, NR, ort, yer, S, golgeg, pus):
    hh, ww = h.shape; o = np.empty((hh, ww, 3), np.float32); adim = np.array([2., 4., 7., 11., 17., 26., 40., 60.], np.float32)
    for y in prange(hh):
        y0 = max(y-1, 0); y1 = min(y+1, hh-1)
        for x in range(ww):
            x0 = max(x-1, 0); x1 = min(x+1, ww-1); gx = (h[y, x1]-h[y, x0])*.5; gy = (h[y1, x]-h[y0, x])*.5; hp = h[y, x]
            ve = M[y, x, 0]/255.; at = M[y, x, 1]/255.; si = M[y, x, 2]/255.
            il = 1/math.sqrt(gx*gx+gy*gy+1); nx = -gx*il; ny = -gy*il; nz = il
            r = C[y, x, 0]/255.; g = C[y, x, 1]/255.; b = C[y, x, 2]/255.; r = r*r; g = g*g; b = b*b
            ck = 2*(Y[y, x, 0]/255.)-1; sk = 2*(Y[y, x, 1]/255.)-1; q = .5*math.atan2(sk, ck); tx = math.cos(q); ty = math.sin(q); tz = gx*tx+gy*ty; il = 1/math.sqrt(1+tz*tz); tx *= il; ty *= il; tz *= il
            ao = 1/(1+.055*max(0., hb[y, x]-hp)/S+.020*max(0., hk[y, x]-hp)/S)
            R = ort[0]*ao*(.72-.28*ny)+yer[0]*ao*(.5+.5*ny); G = ort[1]*ao*(.72-.28*ny)+yer[1]*ao*(.5+.5*ny); B = ort[2]*ao*(.72-.28*ny)+yer[2]*ao*(.5+.5*ny); R *= r; G *= g; B *= b
            rim = (1-nz); rim = min(1., 2.6*rim); rim = rim*math.sqrt(rim+1e-6)
            R += ve*rim*ort[0]*(.55*r+.05)*ao; G += ve*rim*ort[1]*(.55*g+.05)*ao; B += ve*rim*ort[2]*(.55*b+.05)*ao
            for i in range(1+noktalar.shape[0]):
                if i == 0:
                    if key[3] > .5: lx = key[0]*S-x; ly = key[1]*S-y; lz = key[2]*S-hp
                    else: lx = key[0]; ly = key[1]; lz = key[2]
                    kr, kg, kb = KR[0], KR[1], KR[2]; dz = math.sqrt(lx*lx+ly*ly+lz*lz)+1e-6; il = 1/dz; lx *= il; ly *= il; lz *= il
                    if key[3] > .5: z_ = dz/(key[4]*S); f = 1/(1+z_*z_*2.2); kr *= f; kg *= f; kb *= f
                    yt = math.sqrt(lx*lx+ly*ly)+1e-6; ux = lx/yt; uy = ly/yt; eg = lz/yt; go = 0.
                    if golgeg > 0:
                        for a in range(8):
                            d = adim[a]*S; px = x+ux*d; py = y+uy*d
                            if px < 0 or py < 0 or px >= ww-1 or py >= hh-1: break
                            ix = int(px); iy = int(py); fx = px-ix; fy = py-iy; v = (h[iy, ix]*(1-fx)+h[iy, ix+1]*fx)*(1-fy)+(h[iy+1, ix]*(1-fx)+h[iy+1, ix+1]*fx)*fy; k = (v-hp-d*eg)/(.9*S+.16*d)
                            if k > go: go = k
                    s_ = 1-golgeg*min(1., go)
                else:
                    n = noktalar[i-1]; lx = n[0]*S-x; ly = n[1]*S-y; lz = n[2]*S-hp; dz = math.sqrt(lx*lx+ly*ly+lz*lz)+1e-6; z_ = dz/(n[3]*S); f = 1/(1+z_*z_*2.2)-.02
                    if f <= 0: continue
                    kr = NR[i-1, 0]*f; kg = NR[i-1, 1]*f; kb = NR[i-1, 2]*f; il = 1/dz; lx *= il; ly *= il; lz *= il; s_ = 1.
                kr *= s_; kg *= s_; kb *= s_
                di = max(0., (nx*lx+ny*ly+nz*lz+.12)/1.12); df = di*(1-.45*ve)*(1-.35*si)
                R += r*df*kr; G += g*df*kg; B += b*df*kb
                if ve > .01: v = ve*rim*(.35+.65*max(0., nx*lx+ny*ly+.35))*1.25; R += v*kr*(.85*r+.035); G += v*kg*(.85*g+.035); B += v*kb*(.85*b+.035)
                if at > .01 or si > .01:
                    hx = lx; hy = ly; hz = lz+1; il = 1/math.sqrt(hx*hx+hy*hy+hz*hz); hx *= il; hy *= il; hz *= il; t_ = tx*hx+ty*hy+tz*hz; u = max(0., 1-t_*t_); nh = max(0., nx*hx+ny*hy+nz*hz); yn = min(1., di*2.5)
                    if at > .01: v = at*(.60*u**16*nh**5+.16*u**5*nh)*yn; R += v*kr*(.55*r+.30*math.sqrt(r)+.06); G += v*kg*(.55*g+.30*math.sqrt(g)+.06); B += v*kb*(.55*b+.30*math.sqrt(b)+.06)
                    if si > .01: v = si*(2.1*u**40*nh**14+.75*u**7*nh**3)*yn; R += v*kr*(.95*r+.10); G += v*kg*(.95*g+.075); B += v*kb*(.95*b+.03)
            kl = HG[y, x, 2]*4.; ge = math.exp(-1.05*kl); ay = ge*(1-.25*rim)
            R += AR[y, x, 0]*ay*(.95*r+.05*math.sqrt(r)); G += AR[y, x, 1]*ay*(.95*g+.05*math.sqrt(g)); B += AR[y, x, 2]*ay*(.95*b+.05*math.sqrt(b))
            e0 = E[y, x, 0]/255.; e1 = E[y, x, 1]/255.; e2 = E[y, x, 2]/255.; R += e0*e0*1.5; G += e1*e1*1.5; B += e2*e2*1.5
            o[y, x, 0] = R; o[y, x, 1] = G; o[y, x, 2] = B
    return o
@njit(cache=True, fastmath=True, parallel=True)
def _bitir(o, pr, poz, kos, S):
    hh, ww = o.shape[:2]; z = np.empty((hh, ww, 3), np.uint8)
    for y in prange(hh):
        for x in range(ww):
            u = (x/ww-.5)*1.06; v = (y/hh-.5)*.96; q = u*u+v*v; vg = 1-kos*max(0., q-.06)*1.9
            for k in range(3): c = (o[y, x, k]+pr[y, x, k])*poz*vg; c = c*(1+c*.10)/(1+c*.42+c*c*.05); z[y, x, k] = int(max(0., min(255., 255*math.sqrt(max(0., c)))+.5)) if c > 0 else 0
    return z
def isla(b, key=(-.55, -.70, .62), kr=(1.25, 1.12, .92), ort=(.34, .38, .48), yer=(.10, .07, .05), noktalar=(), arka=None, golge=.85, poz=1., kos=.55, parla=.55, dalga=None, esik=.75):
    """Işıklandırır. key: yön (x,y,z) ya da ('n',x,y,z,erim); noktalar: [(x,y,z,erim,(r,g,b)),...]; arka: bezin arkasındaki ışık (float HxWx3, herhangi boy)."""
    C, HG, M, Y, E = b.dizi() if isinstance(b, Bez) else b; S = C.shape[1]/W; HG = HG.astype(np.float32)
    if dalga is not None:
        mx, my, dh = dalga; C, M, Y, E = [cv2.remap(a, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) for a in (C, M, Y, E)]; HG = cv2.remap(HG, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    h = (HG[..., 0]-HG[..., 1])*HU*S; hb = cv2.GaussianBlur(h, (0, 0), 7*S); k = cv2.resize(h, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA); hk = cv2.resize(cv2.GaussianBlur(k, (0, 0), 9*S), (h.shape[1], h.shape[0]), interpolation=cv2.INTER_LINEAR)
    if dalga is not None and dh is not None: h = h+dh.astype(np.float32); hb = hb+dh; hk = hk+dh
    f = lambda v: np.array(v, np.float32)
    if key[0] == 'n': ke = f([key[1], key[2], key[3], 1, key[4]])
    else: v = f(key[:3]); v /= np.linalg.norm(v); ke = f([*v, 0, 1])
    no = f([n[:4] for n in noktalar]).reshape(-1, 4); nr = f([n[4] for n in noktalar]).reshape(-1, 3)
    ar = np.zeros((h.shape[0], h.shape[1], 3), np.float32) if arka is None else cv2.resize(np.asarray(arka, np.float32), (h.shape[1], h.shape[0]), interpolation=cv2.INTER_LINEAR)
    o = _isla(C, HG, h.astype(np.float32), hb.astype(np.float32), hk.astype(np.float32), M, Y, E, ar, ke, f(kr), no, nr, f(ort), f(yer), S, golge, 0.)
    k = cv2.resize(o, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA); k = np.maximum(k-esik, 0)+cv2.resize((E[..., :3].astype(np.float32)/255.)**2, (k.shape[1], k.shape[0]), interpolation=cv2.INTER_AREA)*.8; pr = cv2.GaussianBlur(k, (0, 0), 7*S)*.55+cv2.GaussianBlur(k, (0, 0), 26*S)*.65; pr = cv2.resize(pr*parla, (h.shape[1], h.shape[0]), interpolation=cv2.INTER_LINEAR)
    return _bitir(o, pr, poz, kos, S)
def arka_ciz(f, S=.25, bul_=0.):
    """Bezin arkasındaki ışığı çizer: f(c) 1920x1080 ölçüsünde; karanlıkta gölge, aydınlıkta ışık. Dönüş doğrusal float."""
    y = skia.Surface.MakeRaster(skia.ImageInfo.Make(int(round(W*S)), int(round(H*S)), skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType)); c = y.getCanvas(); c.clear(skia.ColorBLACK); c.scale(S, S); f(c); a = y.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype(np.float32)/255.; a = a*a
    return cv2.GaussianBlur(a, (0, 0), bul_*S) if bul_ else a
def ruzgar(t, S=1., A=1., L=620., hiz=300., aci=.35, tohum=0., kay=2.2):
    """Bütün bezi dolaşan esinti: (mx,my,yükseklik)."""
    w, h = int(round(W*S)), int(round(H*S)); q = .25; x, y = np.meshgrid(np.arange(int(w*q)+1, dtype=np.float32)/q/S, np.arange(int(h*q)+1, dtype=np.float32)/q/S); ca, sa = math.cos(aci), math.sin(aci); u = x*ca+y*sa; v = -x*sa+y*ca; k = 2*np.pi/L
    f = np.sin(k*(u-hiz*t)+1.3*np.sin(v*.0031+tohum+t*.35))+.55*np.sin(k*1.73*(u-hiz*1.15*t)+.9*np.sin(v*.0052+1.7+tohum)); g = .5+.5*np.sin(u*.0011-t*.45+tohum+.6*np.sin(v*.0017)); f = f*g*A; dh = 15*f; gx = cv2.Sobel(dh, cv2.CV_32F, 1, 0)/8*q; gy = cv2.Sobel(dh, cv2.CV_32F, 0, 1)/8*q; r = lambda a: cv2.resize(a, (w, h), interpolation=cv2.INTER_CUBIC)
    X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); return X+r(gx)*kay*4*S, Y+r(gy)*kay*4*S, r(dh)*S
def yaz(f, im): cv2.imwrite(f, im[..., ::-1])
__all__ = [n for n in globals() if not n.startswith('__')]                                    # alt çizgili adlar da geçsin
