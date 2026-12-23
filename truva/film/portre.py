"""Oynayan portreler: genç esir (sinon), kral (priamos), rahip (laokoon). Parçalar: parca/p_*.png (portre_kur.py kurar).
K=(kare, ek) motor.py'deki gibi. Ortak: x,y = portrenin merkezi (1080p ekran pikseli; yüzün ortası), boy = portrenin ekrandaki boyu (saç tepesinden omuz altına, px).
kam verilirse portre levhadaki KENDİ yerine oturur (x,y,boy yok sayılır; büyüklük ve yer levhayla aynı).
bakis=(bx,by): -1..1. kirp: 0 açık, 1 kapalı. Ek anahtarlar koy()'a gider: a, ton, golge, maske, bul, dolu.
  sinon(K, x, y, boy, bakis, kirp, yas, gulus, bas, rot)      bakis: krala (-1,0) · bize (0,0) · yere (-.35,1)
  priamos(K, x, y, boy, bakis, kirp, yas, bas, rot)
  laokoon(K, x, y, boy, bakis, kirp, agiz, kas, rot)"""
import math, functools, numpy as np, cv2
import motor
from motor import parca, koy, f32
B3 = lambda *q: np.array(q, f32)
# ---------- küçük çizim yüzeyi: dünya birimi -> düzeyin pikseli, us kat örnekleme
class Yuzey:
    def __init__(s, p, k, kutu, us=3):
        X0, Y0, X1, Y1 = kutu; s.a, s.b = max(0, int((X0-p.x0)*k)), max(0, int((Y0-p.y0)*k)); s.c, s.d = min(int(p.w/p.k*k), int((X1-p.x0)*k)+1), min(int(p.h/p.k*k), int((Y1-p.y0)*k)+1); s.p, s.k, s.us = p, k, us; s.w, s.h = s.c-s.a, s.d-s.b
    def px(s, P): return ((np.asarray(P, np.float64)-(s.p.x0, s.p.y0))*s.k-(s.a, s.b))*s.us-.5
    def bos(s): return np.zeros((s.h*s.us, s.w*s.us), np.uint8)
    def kucult(s, m): return cv2.resize(m, (s.w, s.h), interpolation=cv2.INTER_AREA).astype(f32)*f32(1/255)
    def alan(s, P, m=None): m = s.bos() if m is None else m; cv2.fillPoly(m, [np.round(s.px(P)*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m
    def daire(s, x, y, r, m=None, deg=255): m = s.bos() if m is None else m; q = s.px([(x, y)])[0]; cv2.circle(m, (int(q[0]*16), int(q[1]*16)), max(1, int(r*s.k*s.us*16)), int(deg), -1, cv2.LINE_AA, 4); return m
    def cizgi(s, P, W, m=None):
        """W: nokta başına kalınlık (dünya birimi)"""
        m = s.bos() if m is None else m; X = s.px(P); W = np.broadcast_to(np.asarray(W, np.float64), (len(X),))*s.k*s.us; d = np.gradient(X, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); N = np.stack([-d[:, 1], d[:, 0]], 1)*(np.maximum(W, .6)/2)[:, None]; cv2.fillPoly(m, [np.round(np.vstack([X+N, (X-N)[::-1]])*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m
def egri(P, n=48):
    P = np.asarray(P, np.float64); Q = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []
    for i in range(1, len(Q)-2):
        u = np.linspace(0, 1, 13)[:, None]; a, b, c, d = Q[i-1:i+3]; o.append((.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))[(1 if i > 1 else 0):])
    Q = np.vstack(o); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; t = np.linspace(0, L[-1], n); return np.column_stack([np.interp(t, L, Q[:, c]) for c in range(Q.shape[1])])
@functools.lru_cache(64)
def tane(h, w, k, tohum=0):
    """yüzeyin taneleri (kare kare aynı kalır)"""
    r = np.random.default_rng(tohum); g = 0
    for s, a in ((1.25, .55), (2.7, .55), (7, .35)):
        s = max(.45, s*k/8); n = r.normal(size=(int(h/max(1, s))+4, int(w/max(1, s))+4)).astype(f32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), .8), (w, h), interpolation=cv2.INTER_CUBIC); g = g+a*n/max(1e-6, n.std())
    return g.astype(f32)
def yum(x, a, b): u = np.clip((x-a)/(b-a), 0, 1); return u*u*(3-2*u)
class Gecici:
    """parça gibi davranan, tek düzeyi değiştirilmiş kopya (koy() bunu kabul eder)"""
    def __init__(s, p, d): s.__dict__.update({q: getattr(p, q) for q in ('ad', 'k', 'x0', 'y0', 'h', 'w', 'mil', 'en', 'boy')}); s.d = [d]
def duzey(p, q):
    """koy() ile aynı seçim: gereken ölçeği karşılayan en küçük düzey"""
    d = p.d[0]
    for c in p.d:
        if c[0] >= q*.98: d = c
    return d
def bas_(R, E, S, m, renk, a=1., altin=0., nx=None, ny=None):
    """S yüzeyinin yerine m maskesiyle renk sürer (R önçarpımlı BGRA uint8 float'a çevrilmiş dilim)"""
    m = (S.kucult(m) if m.dtype == np.uint8 else m)*a; q = m[..., None]; f = R[S.b:S.d, S.a:S.c]; al = f[..., 3:4]/255; f[..., :3] = f[..., :3]*(1-q)+np.asarray(renk, f32)*255*q*al; e = E[S.b:S.d, S.a:S.c]; e *= 1-q; e[..., 0] += q[..., 0]*altin*255; e[..., 1] += q[..., 0]*(127.5 if nx is None else np.clip(127.5+nx, 0, 255)); e[..., 2] += q[..., 0]*(127.5 if ny is None else np.clip(127.5+ny, 0, 255))
# ---------- göz
def goz_boya(R, E, p, k, G, bakis=(0, 0), kirp=0., dolu=0., alt_=0., parilti=1., tohum=3):
    """G: göz tarifi (dünya birimi). Üst kapak kenarı, akı, bebek, kapak derisi, kirpik çizgisi. dolu: gözyaşıyla dolma 0..1, alt_: alt kapağın kalkması (birim)"""
    bx, by = bakis; ust, alt, kap, kiv = [egri(G[q]) for q in ('ust', 'alt', 'kapali', 'kivrim')]; n = len(ust); t = np.linspace(0, 1, n); b = np.sin(math.pi*t); alt = alt-np.column_stack([np.zeros(n), alt_*b]); kap = kap-np.column_stack([np.zeros(n), alt_*b*.8]); ke = 1-(1-kirp)*(1-.40*max(0., by))*(1+.10*max(0., -by)); ke = float(np.clip(ke, -.12, 1)); u = ust*(1-ke)+kap*ke; x0, y0 = np.min([kiv.min(0), u.min(0)], 0)-3; x1, y1 = np.max([alt.max(0), kap.max(0), kiv.max(0)], 0)+3
    us = max(2, min(5, int(round(26/k)))); S = Yuzey(p, k, (x0, y0, x1, y1), us); kc = S.kucult; h, w = S.h, S.w; g = tane(h, w, round(k, 3), tohum); yy, xx = np.mgrid[0:h, 0:w].astype(f32); X, Y = xx/k+S.a/k+p.x0, yy/k+S.b/k+p.y0; T = G.get('renk', {}); sb = lambda q, s: cv2.GaussianBlur(q, (0, 0), max(.4, s*k))
    # kapak derisi: kıvrımdan üst kenara
    ym = kc(S.alan(np.vstack([kiv, u[::-1]]))); uy = np.interp(X.ravel(), u[:, 0], u[:, 1]).reshape(h, w).astype(f32); ky = np.interp(X.ravel(), kiv[:, 0], kiv[:, 1]).reshape(h, w).astype(f32); v = np.clip((Y-ky)/np.maximum(uy-ky, .6), 0, 1); tx = np.clip((X-ust[0, 0])/(ust[-1, 0]-ust[0, 0]), 0, 1); a_, b_, c_, d_ = T.get('kapak', (B3(.58, .53, .56), B3(.885, .865, .875), B3(.76, .725, .745), B3(.50, .45, .49))); C = np.where((v < .42)[..., None], a_+(b_-a_)*yum(v, .0, .42)[..., None], np.where((v < .80)[..., None], b_+(c_-b_)*yum(v, .42, .80)[..., None], c_+(d_-c_)*yum(v, .80, 1.)[..., None])); kn = T.get('kenar', (.16, .30)); C = C*(1-kn[0]*yum(.18-tx, 0, .18)-kn[1]*yum(tx, .62, 1.))[..., None]; L = C @ B3(.114, .587, .299); C = C*(1+(g*.026/np.maximum(L, .15)*np.exp(-((L-.5)/.3)**2)+g*.010)[..., None]); bas_(R, E, S, np.clip(sb(ym, .10)*1.0, 0, 1)*T.get('kapak_a', .95), C)
    # göz akı: üst kapağın gölgesi, köşelerde koyulma
    if ke < .985:
        O = S.alan(np.vstack([u, alt[::-1]])); o = kc(O); ay = np.interp(X.ravel(), alt[:, 0], alt[:, 1]).reshape(h, w).astype(f32); gl = np.exp(-np.clip(Y-uy, 0, None)/(1.55*G['r']/4.3)); ks = np.exp(-np.clip(X-u[0, 0], 0, None)/2.2)+np.exp(-np.clip(u[-1, 0]-X, 0, None)/2.6); ak = T.get('ak', B3(.835, .815, .830))*(1-.52*gl-.50*np.clip(ks, 0, 1.15)-.10*yum(Y, ay-2.6, ay))[..., None]; ak = ak*(1+g*.030)[..., None]; ak = ak*(1-dolu*.10*yum(Y, ay-3.2, ay-.4))[..., None]+B3(.02, .015, .05)*np.clip(ks, 0, 1)[..., None]; bas_(R, E, S, o, ak)
        cx, cy, r = G['merkez'][0]+bx*G['rx'], G['merkez'][1]+by*G['ry'], G['r']; ys = G.get('yassi', 0.)*abs(bx); ir = S.bos(); q = S.px([(cx, cy)])[0]; cv2.ellipse(ir, (int(q[0]*16), int(q[1]*16)), (int(r*(1-ys)*k*us*16), int(r*k*us*16)), 0, 0, 360, 255, -1, cv2.LINE_AA, 4); ir = cv2.bitwise_and(ir, O); d = np.sqrt(((X-cx)/(1-ys))**2+(Y-cy)**2)/r; ac = np.arctan2(Y-cy, X-cx); lif = .5+.5*np.sin(ac*23+np.sin(ac*7)*2.); I0, I1 = T.get('iris', (B3(.066, .050, .064), B3(.125, .125, .195))); IC = I0+(I1-I0)*(yum(d, .42, .66)*yum(1.0-d, .02, .26)*(.55+.45*lif)*(.45+.55*yum((Y-cy)/r, -.5, .8)))[..., None]; IC = IC*(1-.55*gl)[..., None]; IC = IC*(1+.05*g)[..., None]; bas_(R, E, S, sb(kc(ir), .16), IC, .98)
        if parilti > 0: pr = S.bos(); q = S.px([(cx-.32*r+bx*.3, cy-.40*r)])[0]; cv2.ellipse(pr, (int(q[0]*16), int(q[1]*16)), (int(.235*r*k*us*16), int(.145*r*k*us*16)), -32, 0, 360, 255, -1, cv2.LINE_AA, 4); S.daire(cx+.40*r, cy+.42*r, .09*r, pr, 90); pr = cv2.bitwise_and(pr, O); bas_(R, E, S, sb(kc(pr), .09), B3(.93, .93, .94), .90*parilti*(1-.7*yum(gl.max(), 2, 3)))
        # ıslak kenar ve dolan yaş: alt kapağın içinde parlayan ince mercek
        kl = .30+1.9*dolu; yk = kc(cv2.bitwise_and(S.cizgi(alt-np.column_stack([np.zeros(n), kl*.42*b]), kl*np.clip(b*1.5, .05, 1)), O)); bas_(R, E, S, yk, B3(.985, .955, .935), .30+.45*dolu)
        if dolu > .05: pk = S.bos(); [S.daire(*(alt[int(n*f)]-(0, kl*.55)), .30+.42*dolu*z, pk) for f, z in ((.34, 1.), (.58, .6), (.72, .8))]; bas_(R, E, S, kc(cv2.bitwise_and(pk, O)), B3(1, 1, 1), .85*dolu)
    # çizgiler
    cz = T.get('cizgi', B3(.095, .070, .085)); W = np.interp(t, *G.get('kirpik', ((0, .12, .45, .75, 1), (.7, 1.25, 1.75, 1.35, .3)))); W = W*(1+.13*np.sin(t*31+tohum)*np.sin(t*13+1.3)); fz = np.clip(1.+.13*g, 0, 1.); bas_(R, E, S, sb(kc(S.cizgi(u-np.column_stack([np.zeros(n), W*.18]), W)), .10)*fz, cz, .93); W2 = np.interp(t, (0, .2, .55, .85, 1), G.get('altcizgi', (.5, .75, .62, .5, .15))); bas_(R, E, S, sb(kc(S.cizgi(alt+np.column_stack([np.zeros(n), W2*.25]), W2)), .17)*np.clip(.92+.22*g, 0, 1), T.get('altrenk', B3(.20, .15, .19)), .66)
# ---------- yaş damlası
def damla(R, E, p, k, yol, u, boy=1.7, altin=True, iz=1., tohum=9):
    """yol boyunca süzülen damla (u 0..1) ve ardında ince iz. altin: sahte yaş (altın), değilse saydam beyaz"""
    if u <= 0: return
    P = egri(yol, 90); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; L /= L[-1]; q = np.array([np.interp(u, L, P[:, c]) for c in (0, 1)]); i = L <= u; Q = np.vstack([P[i], q]); d = Q[-1]-Q[max(0, len(Q)-4)]; aci = math.atan2(d[1], d[0]) if np.hypot(*d) > 1e-6 else math.pi/2; us = max(2, min(5, int(round(24/k)))); S = Yuzey(p, k, (Q[:, 0].min()-4, Q[:, 1].min()-4, Q[:, 0].max()+4, Q[:, 1].max()+5), us); kc = S.kucult; b = min(1., .35+u*4)*boy
    c, s = math.cos(aci), math.sin(aci); a = np.linspace(0, 2*math.pi, 60); r = .5*b*(1-.0*a); X = r*np.cos(a); Y = r*np.sin(a); X = np.where(X < 0, X*2.3, X); Y = np.where(X < 0, Y*(1-np.clip(-X/(1.15*b), 0, 1)**1.3), Y); D = np.column_stack([q[0]+X*c-Y*s, q[1]+X*s+Y*c]); m = kc(S.alan(D)); gb = cv2.GaussianBlur(m, (0, 0), max(.5, .22*b*k)); nx, ny = cv2.Sobel(gb, cv2.CV_32F, 1, 0)*max(1., .34*b*k)*150, cv2.Sobel(gb, cv2.CV_32F, 0, 1)*max(1., .34*b*k)*150; il = -(nx*.6+ny*.8)/90; nx, ny = nx*.5, ny*.5; h, w = m.shape; g = tane(h, w, round(k, 3), tohum)
    if len(Q) > 3 and iz > 0:
        n = len(Q); W = np.linspace(.22, .62, n)*boy/1.7*(1+.16*np.sin(np.arange(n)*1.7)); t = kc(S.cizgi(Q, W)); go = cv2.GaussianBlur(np.roll(t, (max(1, int(.10*k)), max(0, int(.05*k))), (0, 1)), (0, 0), max(.5, .10*k))
        if altin: bas_(R, E, S, go, B3(.10, .13, .20), .45*iz); bas_(R, E, S, t, B3(.30, .60, .80)*(1+.10*g)[..., None], .95*iz, .6)
        else: bas_(R, E, S, t, B3(.99, .97, .96), .50*iz)
    go = cv2.GaussianBlur(cv2.warpAffine(m, np.float32([[1, 0, .16*b*k], [0, 1, .28*b*k]]), (w, h)), (0, 0), max(.6, .20*b*k))
    if altin: bas_(R, E, S, go, B3(.08, .10, .17), .55); C = np.clip(B3(.27, .58, .80)[None, None]*(1+.95*np.clip(il, -.55, .9)+.05*g)[..., None], 0, 1); bas_(R, E, S, m, C, 1., .55, nx, ny); pr = S.daire(q[0]-.13*b, q[1]-.16*b, .11*b); bas_(R, E, S, cv2.GaussianBlur(kc(pr), (0, 0), max(.4, .03*k)), B3(.86, .97, 1.), .95, .4)
    else: bas_(R, E, S, go, B3(.36, .31, .35), .50); C = np.clip(B3(.90, .885, .89)[None, None]*(1-.42*np.clip(il, -.2, 1.))[..., None], 0, 1); bas_(R, E, S, m, C, .92); kn = np.clip(m-cv2.erode(m, np.ones((3, 3), np.uint8), iterations=max(1, int(.10*k))), 0, 1); bas_(R, E, S, kn, B3(.42, .37, .42), .55); pr = S.daire(q[0]-.15*b, q[1]-.18*b, .15*b); S.daire(q[0]+.16*b, q[1]+.16*b, .09*b, pr, 190); bas_(R, E, S, kc(pr), B3(1, 1, 1), 1.)
# ---------- yerel bükme
def buk(R, E, p, k, kutu, alan):
    """kutu içinde (dünya birimi) alan(X,Y)->(dx,dy) kadar iter; kenarda sönmeli"""
    a, b, c, d = max(0, int((kutu[0]-p.x0)*k)), max(0, int((kutu[1]-p.y0)*k)), min(R.shape[1], int((kutu[2]-p.x0)*k)), min(R.shape[0], int((kutu[3]-p.y0)*k)); yy, xx = np.mgrid[b:d, a:c].astype(f32); dx, dy = alan(xx/k+p.x0, yy/k+p.y0); mx, my = xx-dx*f32(k)-a, yy-dy*f32(k)-b
    for Q in (R, E): Q[b:d, a:c] = cv2.remap(Q[b:d, a:c].copy(), mx.astype(f32), my.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def yer(kam, x, y, boy, P):
    """ekran isteğini koy() terimine çevirir: (kam, sc, dx, dy) ; P: portre tarifi"""
    if kam is not None: return kam, 1., None
    return (960., 540., 1.), boy/(P['kutu'][3]-P['kutu'][1]), (x, y)
def kur(K, P, katlar, x, y, boy, kam, rot, ayna, kw):
    """katlar: [(parça adı, boyama işlevi(R,E,p,k)|None, (yerel dönme, dx, dy))] alttan üste"""
    kam_, sc, xy = yer(kam, x, y, boy, P); mx, my = P['orta']; o = []
    for ad, f, (dr, dx, dy) in katlar:
        p = parca(ad); k, R, E = duzey(p, kam_[2]*motor.S*sc)
        if f is not None: R, E = R.astype(f32), E.astype(f32); f(R, E, p, k); q = Gecici(p, (k, np.clip(R+.5, 0, 255).astype(np.uint8), np.clip(E+.5, 0, 255).astype(np.uint8)))
        else: q = p
        X, Y = p.mil[0]+dx, p.mil[1]+dy; fx = -1 if ayna else 1
        if xy is None: gx, gy = X, Y; r = dr
        else: c, s = math.cos(rot), math.sin(rot); u, v = (X-mx)*sc*fx, (Y-my)*sc; gx, gy = xy[0]+u*c-v*s, xy[1]+u*s+v*c; r = rot+dr*fx
        koy(K, q, gx, gy, kam_, sc=sc, rot=r, ayna=ayna, **kw)
    return K
# ---------- GENÇ ESİR
SINON = dict(kutu=(1140, 1868, 1400, 2130), orta=(1225, 1955),
    goz=dict(ust=[(1204.4, 1935.4), (1206.6, 1933.6), (1210, 1932.3), (1214, 1932.6), (1218, 1934.6), (1221.6, 1937.8), (1226.4, 1941.8)], alt=[(1204.4, 1935.4), (1206.2, 1938.4), (1208.8, 1941.4), (1212.6, 1943.2), (1217, 1943.7), (1221, 1943.1), (1226.4, 1941.8)], kapali=[(1204.4, 1935.6), (1206.2, 1938), (1208.8, 1940.6), (1212.6, 1942.3), (1217, 1942.8), (1221, 1942.5), (1226.4, 1941.8)], kivrim=[(1204.2, 1932.4), (1205.4, 1927.6), (1208, 1924.4), (1212, 1922.6), (1216, 1923.6), (1220.4, 1928.4), (1226.2, 1938.4)],
             merkez=(1214.9, 1937.7), rx=4.5, ry=3.2, r=4.75, yassi=.10, kirpik=((0, .12, .42, .75, 1), (.8, 1.25, 1.75, 1.35, .35))),
    yas=[(1212.6, 1943.6), (1212.4, 1950), (1213.4, 1958), (1214.8, 1967), (1214.6, 1977), (1212.4, 1987), (1209.6, 1996), (1207.6, 2004.6)])
def sinon(K, x=960, y=540, boy=720, bakis=(-1., 0.), kirp=0., yas=0., gulus=0., bas=0., rot=0., kam=None, ayna=False, parilti=1., **kw):
    """bas: başın eğikliği (0 dik, 1 önüne bakıyor). yas: 0..1 altın damla. gulus: 0..1"""
    P = SINON
    def yuz(R, E, p, k):
        if gulus > 0:
            def alan(X, Y):
                a = np.exp(-((X-1206)/6.2)**2-((Y-1986)/5.4)**2); b = np.exp(-((X-1217)/11)**2-((Y-1970)/10)**2); return gulus*(2.1*a+.5*b), gulus*(-2.5*a-1.15*b)
            buk(R, E, p, k, (1180, 1948, 1245, 2006), alan); S = Yuzey(p, k, (1200, 1972, 1222, 1994), 3); C = egri([(1208.4, 1984.4), (1210.6, 1981.6), (1211.8, 1978.2), (1211.6, 1974.8)], 24); bas_(R, E, S, cv2.GaussianBlur(S.kucult(S.cizgi(C, np.interp(np.linspace(0, 1, 24), (0, .4, 1), (.9, .7, .1)))), (0, 0), max(.5, .32*k)), B3(.20, .17, .27), .62*gulus)
        dl = yum(yas, 0, .12)*.55*(1-yum(yas, .25, .5)*.5); goz_boya(R, E, p, k, P['goz'], bakis, 1-(1-kirp)*(1-.10*gulus), 0., .95*gulus, parilti)
        if yas > 0:
            damla(R, E, p, k, P['yas'], max(0., (yas-.06)/.94), 2.5)
    kur(K, P, [('p_sinon_govde', None, (0, 0, 0)), ('p_sinon_bas', yuz, (-.24*bas, -1.5*bas, 4.5*bas))], x, y, boy, kam, rot, ayna, kw); return K
# ---------- KRAL
PRIAMOS = dict(kutu=(770, 1762, 1050, 2110), orta=(912, 1905),
    yakin=dict(ust=[(914.6, 1896), (917.4, 1894.2), (921, 1893.1), (926, 1892.7), (931, 1893.1), (936, 1894.5), (941, 1896.8)], alt=[(914.6, 1896), (917, 1899), (920.6, 1901.6), (925.4, 1903.6), (930.6, 1904.1), (936, 1902.3), (941, 1896.8)], kapali=[(914.6, 1896.2), (917, 1898.6), (920.6, 1900.9), (925.4, 1902.7), (930.6, 1903.2), (936, 1901.6), (941, 1896.9)], kivrim=[(915.6, 1892.8), (918.8, 1889.4), (923, 1887), (928, 1886), (933, 1886.8), (937.6, 1889.2), (941.6, 1894.2)],
               merkez=(927.8, 1897.7), rx=5.1, ry=2.9, r=4.5, yassi=.08, kirpik=((0, .12, .45, .75, 1), (.7, 1.4, 1.9, 1.7, .6)), renk=dict(kapak=(B3(.50, .445, .48), B3(.80, .775, .79), B3(.70, .66, .685), B3(.46, .41, .45)), iris=(B3(.085, .065, .075), B3(.20, .165, .185)))),
    uzak=dict(ust=[(950.6, 1900), (953, 1898.2), (956, 1897.4), (959.4, 1897.6), (962.2, 1898.8), (964.6, 1900.6)], alt=[(950.6, 1900), (952.8, 1902.2), (955.8, 1903.6), (959.2, 1904), (962.2, 1903), (964.6, 1900.6)], kapali=[(950.6, 1900.1), (952.8, 1901.9), (955.8, 1903.1), (959.2, 1903.4), (962.2, 1902.6), (964.6, 1900.7)], kivrim=[(950.8, 1897), (953, 1894.9), (956.2, 1893.9), (959.6, 1894.1), (962.6, 1895.6), (965, 1898.6)],
              merkez=(956.6, 1900.2), rx=3., ry=1.7, r=3.05, yassi=.22, kirpik=((0, .12, .45, .75, 1), (.5, 1., 1.3, 1.1, .4)), altcizgi=(.3, .5, .5, .4, .1), renk=dict(kapak=(B3(.34, .30, .33), B3(.53, .50, .525), B3(.46, .425, .45), B3(.30, .26, .29)), ak=B3(.56, .53, .555), iris=(B3(.065, .05, .06), B3(.13, .11, .13)), altrenk=B3(.12, .09, .11))),
    yas=[(926.6, 1904.6), (924.4, 1911), (921, 1919), (917, 1928), (913.4, 1937), (910.8, 1944), (909.4, 1950)])
def priamos(K, x=960, y=540, boy=760, bakis=(1., 0.), kirp=0., yas=0., bas=0., rot=0., kam=None, ayna=False, parilti=1., **kw):
    """kral. bakis: esire (1,0) · bize (0,0) · yere (.35,1). yas: 0..0.3 gözler dolar, 0.3..1 saydam damla sakala süzülür. bas: başın eğilmesi 0..1"""
    P = PRIAMOS
    def yuz(R, E, p, k):
        dl = yum(yas, 0, .28)*(1-.45*yum(yas, .4, .8)); ki = 1-(1-kirp)*(1-.10*dl); goz_boya(R, E, p, k, P['uzak'], bakis, ki, dl*.7, .25*dl, parilti*.45, 6); goz_boya(R, E, p, k, P['yakin'], bakis, ki, dl, .35*dl, parilti, 5)
        if yas > .28: damla(R, E, p, k, P['yas'], (yas-.28)/.72, 2.7, False)
    kur(K, P, [('p_priamos_govde', None, (0, 0, 0)), ('p_priamos_bas', yuz, (.20*bas, 1.5*bas, 5.*bas))], x, y, boy, kam, rot, ayna, kw); return K
