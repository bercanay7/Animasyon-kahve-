"""Çizgi düzeltme araçları: baskının çizgisi üstünde silme, fırça çizgisi, tarama, yama ve yüz. Bütün koordinatlar dünya birimi (1x baskı pikseli)."""
import math, numpy as np, cv2
f32 = np.float32
def egri(P, n=24):
    """noktalardan geçen yumuşak eğri (Catmull-Rom)"""
    P = np.asarray(P, np.float64)
    if len(P) < 3: u = np.linspace(0, 1, n)[:, None]; return P[0]*(1-u)+P[-1]*u
    Q = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []
    for i in range(1, len(Q)-2):
        u = np.linspace(0, 1, n, endpoint=i == len(Q)-3)[:, None]; a, b, c, d = Q[i-1:i+3]; o.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    return np.vstack(o)
class Tuval:
    """L: gri çizgi (255 kâğıt); k: birim başına piksel; kok: sol üst köşe (dünya)"""
    def __init__(s, L, k, kok=(0, 0), tohum=1): s.L, s.k, s.kok, s.r = L, k, np.array(kok, np.float64), np.random.default_rng(tohum)
    def p(s, P): return (np.asarray(P, np.float64)-s.kok)*s.k
    def maske(s, P, yum=0.):
        m = np.zeros(s.L.shape, np.uint8); cv2.fillPoly(m, [np.round(s.p(P)*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(m, (0, 0), yum*s.k) if yum else m
    def sil(s, P, yum=0.): m = s.maske(P, yum).astype(f32)/255; s.L[:] = np.clip(s.L*(1-m)+255*m+.5, 0, 255).astype(np.uint8); return s
    def dolu(s, P, koyu=1.): m = s.maske(P).astype(f32)/255*koyu; s.L[:] = np.clip(s.L*(1-m)+.5, 0, 255).astype(np.uint8); return s
    def cizgi(s, P, w=.9, uc=(.25, .25), koyu=1., duz=False, kes=None, titre=.05):
        """w: kalınlık (sayı ya da nokta başına liste); uc: iki ucun incelmesi; kes: çizginin içinde kalacağı maske (0..255)"""
        Q = np.asarray(P, np.float64) if duz else egri(P); n = len(Q); u = np.linspace(0, 1, n); W = np.interp(u, np.linspace(0, 1, len(w)), w) if np.ndim(w) else np.full(n, float(w)); W = W*(1+titre*np.convolve(s.r.normal(size=n+8), np.ones(9)/3, 'valid'))
        W = W*np.minimum(1, uc[0]+(1-uc[0])*np.clip(u/.18, 0, 1))*np.minimum(1, uc[1]+(1-uc[1])*np.clip((1-u)/.18, 0, 1)); d = np.gradient(Q, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); N = np.stack([-d[:, 1], d[:, 0]], 1)*(W/2)[:, None]
        q = s.p(np.vstack([Q+N, (Q-N)[::-1]])); x0, y0 = np.floor(q.min(0)).astype(int)-3; x1, y1 = np.ceil(q.max(0)).astype(int)+4; x0, y0, x1, y1 = max(0, x0), max(0, y0), min(s.L.shape[1], x1), min(s.L.shape[0], y1)
        if x1 <= x0 or y1 <= y0: return s
        m = np.zeros((y1-y0, x1-x0), np.uint8); cv2.fillPoly(m, [np.round((q-(x0, y0))*16).astype(np.int32)], 255, cv2.LINE_AA, 4)
        for j in (0, n-1): cv2.circle(m, tuple(int(v*16) for v in s.p(Q[j])-(x0, y0)), max(1, int(W[j]/2*s.k*16)), 255, -1, cv2.LINE_AA, 4)
        if kes is not None: m = (m.astype(np.uint16)*kes[y0:y1, x0:x1]//255).astype(np.uint8)
        f = s.L[y0:y1, x0:x1]; f[:] = np.minimum(f, 255-(m*koyu).astype(np.uint8)); return s
    def tara(s, P, aci=0., ara=3., w=.6, kavis=0., bas=0., uz=1., koyu=1.):
        """çokgenin içini baskıdaki gibi uçları incelen yay çizgilerle tarar. aci: derece; kavis: yayın bombesi (birim); uz: çizgilerin ortalama boyu (0..1); bas: çizgilerin başladığı yan (-1 sol, 1 sağ, 0 gelişigüzel)"""
        P = np.asarray(P, np.float64); m = s.maske(P); c, n = math.cos(math.radians(aci)), math.sin(math.radians(aci)); U = P@np.array([c, n]); V = P@np.array([-n, c]); v = V.min()+ara*.5; u0, u1 = U.min(), U.max()
        while v < V.max():
            L = (u1-u0)*min(1, max(.12, uz*s.r.uniform(.72, 1.25))); a = u0 if bas < 0 else u1-L if bas > 0 else s.r.uniform(u0, max(u0, u1-L)); t = np.linspace(0, 1, 7); uu = a+L*t; vv = v+kavis*(1-(2*(uu-u0)/max(1e-6, u1-u0)-1)**2)*-1+s.r.normal(0, ara*.05, 7); s.cizgi(np.stack([uu*c-vv*n, uu*n+vv*c], 1), w*s.r.uniform(.75, 1.2), (.3, .15) if bas <= 0 else (.15, .3), koyu, kes=m); v += ara*s.r.uniform(.85, 1.15)
        return s
    def yama(s, kay, kk, dikd, hedef, maske=None, ayna=False, olc=(1., 1.), rot=0., yum=.5, ust=False):
        """kay: kaynak gri görüntü (kk ölçeğinde, kökü 0,0); dikd: (x0,y0,x1,y1) kaynak; hedef: sol üst köşenin gideceği yer; maske: hedefte çokgen. ust: var olan çizgiyi silmeden ekler"""
        x0, y0, x1, y1 = dikd; q = kay[int(y0*kk):int(y1*kk), int(x0*kk):int(x1*kk)]; q = q[:, ::-1] if ayna else q; q = np.ascontiguousarray(q); sx, sy = s.k/kk*olc[0], s.k/kk*olc[1]; hx, hy = s.p(hedef); c, n = math.cos(math.radians(rot)), math.sin(math.radians(rot)); M = np.array([[sx*c, -sy*n, hx], [sx*n, sy*c, hy]], np.float64)
        r = cv2.warpAffine(q, M, (s.L.shape[1], s.L.shape[0]), flags=cv2.INTER_AREA if sx < .7 else cv2.INTER_CUBIC, borderValue=255); a = cv2.warpAffine(np.full(q.shape, 255, np.uint8), M, (s.L.shape[1], s.L.shape[0]), flags=cv2.INTER_LINEAR)
        if maske is not None: a = np.minimum(a, s.maske(maske))
        a = cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3), np.uint8)), (0, 0), max(.5, yum*s.k)).astype(f32)/255 if yum else a.astype(f32)/255
        s.L[:] = np.minimum(s.L, np.clip(255-(255-r.astype(f32))*a, 0, 255).astype(np.uint8)) if ust else np.clip(s.L*(1-a)+r*a+.5, 0, 255).astype(np.uint8); return s
# ---------------------------------------------------------------- yüz
def yuz_donusum(Y):
    """yüzün kendi ekseni (u sağa -1..1, v aşağı -1..1) -> dünya. Y: dict(x,y,en,boy,egik(derece, saat yönü),yon(1 sağa, -1 sola bakar))"""
    a = math.radians(Y.get('egik', 0)); c, n = math.cos(a), math.sin(a); yon = Y.get('yon', 1)
    def T(P): P = np.atleast_2d(np.asarray(P, np.float64)); u, v = P[:, 0]*yon*Y['en'], P[:, 1]*Y['boy']; return np.stack([Y['x']+u*c-v*n, Y['y']+u*n+v*c], 1)
    return T
def yuz_ters(Y, X, Z):
    a = math.radians(Y.get('egik', 0)); c, n = math.cos(a), math.sin(a); dx, dy = X-Y['x'], Z-Y['y']; return (dx*c+dy*n)/Y['en']*Y.get('yon', 1), (-dx*n+dy*c)/Y['boy']
GOZ1, GOZ2 = (-.13, -.09), (.555, -.11)      # yakın ve uzak gözün yeri (yüz ekseninde)
def yuz_ciz(t, Y):
    """levhadaki yüzler gibi ince koyu çizgiyle göz, kaş, burun, ağız. t: Tuval. Y ek: bakis (-1..1, -1..1), kapak (0 açık 1 kapalı), kas (çatıklık), agiz (0 düz, >0 aralık), yas (0..1), w (çizgi çarpanı)"""
    T = yuz_donusum(Y); b = Y['en']*.080*Y.get('w', 1.); bx, by = Y.get('bakis', (.35, .05)); kp = Y.get('kapak', .0); kc = Y.get('kas', 0.); yas = Y.get('yas', 0.); C = lambda P, w, uc=(.2, .2), **k: t.cizgi(T(P), np.asarray(w)*b if np.ndim(w) else w*b, uc, **k)
    for (gx, gy), g, yakin in ((GOZ1, .235, 1), (GOZ2, .165, 0)):      # g: gözün yarı eni
        h = .100*(1-kp*.95); ust = [(gx-g, gy+.035), (gx-g*.5, gy-h*.62), (gx+g*.10, gy-h*.95), (gx+g*.62, gy-h*.60), (gx+g*1.02, gy+.045)]; alt = [(gx-g*.92, gy+.045), (gx-g*.35, gy+.092), (gx+g*.35, gy+.098), (gx+g*.95, gy+.05)]
        if kp < .75:
            ix, iy = gx+bx*g*.42, gy+by*.045-.016; r = .076; m = t.maske(egri(np.vstack([T(ust), T(alt[::-1])]), 8)); a = np.linspace(0, 2*math.pi, 22); I = [(ix+r*(Y['boy']/Y['en'])*.90*math.cos(q), iy+r*math.sin(q)) for q in a]; P = T(I); n = np.zeros(t.L.shape, np.uint8); cv2.fillPoly(n, [np.round(t.p(P)*16).astype(np.int32)], 232, cv2.LINE_AA, 4); pr = T([(ix+.022, iy-.030)])[0]; cv2.circle(n, tuple(int(v*16) for v in t.p(pr)), max(6, int(.019*Y['boy']*t.k*16)), 25, -1, cv2.LINE_AA, 4); t.L[:] = np.minimum(t.L, 255-np.minimum(n, m))
        C(ust, [.7, 1.5, 1.8, 1.4, .7], (.3, .25)); C(alt, [.4, .55, .5, .4], (.15, .2), koyu=.85)
        C([(gx-g*1.0, gy-.11), (gx-g*.2, gy-h-.10), (gx+g*.75, gy-h*.6-.095)], .42, (.1, .1), koyu=.7)       # göz kapağının kıvrımı
        ky = gy-.30; C([(gx-g*1.25, ky+.10), (gx-g*.5, ky-.025), (gx+g*.3, ky-.02+kc*.03), (gx+g*1.05, ky+.055+kc*.12)] if yakin else [(gx-g*.95, ky+.05+kc*.13), (gx-g*.1, ky-.025+kc*.02), (gx+g*.95, ky+.075)], [.4, 1.0, 1.1, .7], (.15, .2))
        if yas > .3: C([(gx-g*.7, gy+.19), (gx+g*.1, gy+.225), (gx+g*.8, gy+.165)], .38, (.1, .1), koyu=.7)
    C([(.300, -.24), (.318, -.10), (.395, .10), (.468, .225)], [.35, .5, .5, .6], (.1, .3), koyu=.85); C([(.470, .225), (.455, .315), (.375, .330)], [.7, 1.0, .8], (.4, .3)); C([(.225, .235), (.195, .300), (.245, .338), (.315, .318)], [.45, .75, .75, .5], (.2, .2)); C([(.268, .327), (.305, .318)], .95, (.5, .5)); C([(.405, .328), (.44, .335)], .8, (.5, .5))      # burun
    ac = Y.get('agiz', 0.); C([(.045, .562), (.17, .540), (.285, .556), (.39, .538), (.515, .562)], [.5, 1.0, 1.1, 1.0, .45], (.25, .2)); C([(.17, .652+ac*.10), (.30, .678+ac*.12), (.41, .647+ac*.10)], .5, (.15, .15), koyu=.75)
    if ac: t.dolu(T([(.08, .562), (.28, .556), (.48, .562), (.42, .565+ac*.12), (.28, .575+ac*.16), (.15, .565+ac*.12)]), .9)
    if yas > .3: C([(.0, .27), (-.10, .42), (-.10, .56)], .5, (.1, .1), koyu=.75); C([(-.05, -.60), (.2, -.64), (.45, -.60)], .4, (.1, .1), koyu=.65); C([(-.02, -.70), (.22, -.74), (.42, -.71)], .35, (.1, .1), koyu=.55)
    return t
def yuz_golge(Y, X, Z):
    """yüzün ışığı (0 gölge..1 ak), allık ve dudak ağırlığı: levhadaki gri-leylak modelaj"""
    u, v = yuz_ters(Y, X, Z); g = lambda a, b, sa, sb: np.exp(-((u-a)/sa)**2-((v-b)/sb)**2); s = Y.get('isik_yan', 1)*Y.get('yon', 1); y = u*s; sm = lambda x, a, b: (lambda q: q*q*(3-2*q))(np.clip((x-a)/(b-a), 0, 1)); q = np.clip((v+.25)/.5, 0, 1); sirt = np.exp(-((u-(.335+.13*q))/.062)**2)*sm(v, -.42, -.2)*(1-sm(v, .20, .30))
    L = .60+.30*g(.08, -.60, .48, .24)+.42*sirt+.26*g(.455, .215, .075, .075)+.24*g(-.24, .10, .26, .15)+.30*g(.29, .80, .15, .085)+.18*g(.30, .455, .06, .05)+.24*g(GOZ1[0], GOZ1[1]-.155, .17, .05)+.18*g(GOZ2[0], GOZ2[1]-.155, .12, .05)+.20*g(.29, .625, .10, .03)+.12*g(.72, .18, .10, .14)
    L = L-.46*sm(-y, .22, 1.02)-.14*sm(y, .82, 1.1)-.22*sm(v, .84, 1.12)-.10*sm(-v, .80, 1.05)-.26*g(.205, .02, .085, .22)-.20*g(.04, -.20, .12, .10)-.12*g(.43, -.20, .07, .09)-.30*g(.30, .385, .15, .045)-.26*g(.29, .725, .16, .045)-.12*g(-.05, .52, .10, .12)-.10*g(-.45, .50, .22, .25)
    return np.clip(L, 0, 1).astype(f32), (.95*g(-.26, .30, .30, .22)+.40*g(.70, .26, .14, .16)+.30*g(.42, .25, .10, .08)+.45*g(GOZ1[0], GOZ1[1]-.17, .22, .07)+.40*g(GOZ2[0], GOZ2[1]-.17, .15, .07)+.35*g(.25, .88, .3, .10)).astype(f32), g(.285, .59, .22, .062).astype(f32)
