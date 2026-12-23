"""Altın masal atölyesi: eski gravürlerin çizgisini altına çevirir, eksik çizgiyi aynı dille çizer, her çizgiye çizilme sırası verir.
Resimleri masal_yap.py kurar, sahnede masal.py oynatır. Birim: 1 birim = 1080p'de z=1 iken 1 piksel."""
import os, json, math, cv2, numpy as np
cv2.setNumThreads(1); f32 = np.float32
VERI = os.environ.get('TRUVA_VERI', '/tmp/claude-0/s/168265060195/scratchpad/truva'); KAYNAK = VERI+'/kaynak/'; MASAL = VERI+'/masal/'
PARCA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'parca')+'/'; ALTIN = np.array((.33, .72, .96), f32)
def sg(x, a, b): u = np.clip((np.asarray(x, f32)-a)/(b-a), 0, 1); return u*u*(3-2*u)
def gurultu(h, w, olcek, tohum=0, n=3):
    """-1..1 yumuşak gürültü; olcek: en iri lekenin pikseli"""
    r = np.random.default_rng(tohum); o = np.zeros((h, w), f32); g = 1.; tp = 0.
    for k in range(n): s = max(1.5, olcek/2**k); q = r.normal(size=(int(h/s)+4, int(w/s)+4)).astype(f32); o += cv2.resize(cv2.GaussianBlur(q, (0, 0), .8), (w, h), interpolation=cv2.INTER_CUBIC)*g; tp += g; g *= .5
    return np.clip(o/tp*1.6, -1, 1)
# ---------- kaynak
def oku(f, kutu=None):
    im = cv2.imread(f if f.startswith('/') else KAYNAK+f); x0, y0, x1, y1 = kutu or (0, 0, im.shape[1], im.shape[0]); return im[y0:y1, x0:x1]
def cizgial(im, m=2., acik=.70, koyu=.36, pen=260, yum=.55, kagit=None):
    """gravürün mürekkebi 0..1; m: büyütme. acik/koyu: kâğıda göre parlaklık eşikleri (acik üstü boş, koyu altı dolu)"""
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(f32) if im.ndim == 3 else im.astype(f32)
    if kagit is None: s = cv2.resize(g, None, fx=.125, fy=.125, interpolation=cv2.INTER_AREA); p = max(3, int(pen/8) | 1); z = cv2.dilate(cv2.GaussianBlur(s, (0, 0), 1), np.ones((p, p))); z = cv2.GaussianBlur(z, (0, 0), p*.45, borderType=cv2.BORDER_REPLICATE); z = cv2.resize(z, (g.shape[1], g.shape[0]), interpolation=cv2.INTER_CUBIC); g = g/np.maximum(z, 60)
    else: g = g/kagit
    if m != 1: g = cv2.resize(g, None, fx=m, fy=m, interpolation=cv2.INTER_LANCZOS4 if m > 1 else cv2.INTER_AREA)
    if yum > 0: g = cv2.GaussianBlur(g, (0, 0), yum*max(1, m/1.5))
    a = np.clip((acik-g)/(acik-koyu), 0, 1); return a*a*(3-2*a)
def egri(P, n=60, kapali=False):
    P = np.asarray(P, np.float64)
    if len(P) < 3: u = np.linspace(0, 1, n)[:, None]; return P[0]*(1-u)+P[-1]*u
    Q = np.vstack([P[-1], P, P[:2]]) if kapali else np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []; m = len(Q)-3; s = max(3, n//m)
    for i in range(1, len(Q)-2): u = np.linspace(0, 1, s, endpoint=(i == len(Q)-3 and not kapali))[:, None]; a, b, c, d = Q[i-1:i+3]; o.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    return np.vstack(o)
def ornekle(P, adim):
    """eşit aralıklı noktalar"""
    P = np.asarray(P, np.float64); L = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; n = max(2, int(L[-1]/adim)+1); s = np.linspace(0, L[-1], n); return np.stack([np.interp(s, L, P[:, 0]), np.interp(s, L, P[:, 1])], 1)
def oturt(b, p, r=14):
    """noktayı yakındaki en koyu çizgiye oturtur"""
    x0, y0 = max(0, int(p[0]-r)), max(0, int(p[1]-r)); q = b[y0:int(p[1]+r)+1, x0:int(p[0]+r)+1]
    if q.size == 0: return tuple(p)
    yy, xx = np.mgrid[0:q.shape[0], 0:q.shape[1]]; d = np.hypot(xx+x0-p[0], yy+y0-p[1])/r; j = np.argmax(q-d*.45); y, x = divmod(int(j), q.shape[1]); return (x+x0, y+y0) if q[y, x] > .2 else tuple(p)
def izle(ink, N, ceza=9., yum=2.5, oturma=14):
    """akıllı makas: N noktalarının arasında mürekkebin üstünden giden yol (ink pikseli)"""
    from skimage.graph import route_through_array
    c = 1+ceza*(1-ink)**2; o = []; b_ = cv2.GaussianBlur(ink, (0, 0), 1.6); N = [oturt(b_, p, oturma) for p in N] if oturma else N
    for a, b in zip(N, N[1:]):
        x0, y0 = int(max(0, min(a[0], b[0])-40)), int(max(0, min(a[1], b[1])-40)); x1, y1 = int(min(ink.shape[1], max(a[0], b[0])+41)), int(min(ink.shape[0], max(a[1], b[1])+41)); k = lambda p: (int(np.clip(p[1]-y0, 0, y1-y0-1)), int(np.clip(p[0]-x0, 0, x1-x0-1)))
        y, _ = route_through_array(c[y0:y1, x0:x1], k(a), k(b), fully_connected=True, geometric=True); o += [(q[1]+x0, q[0]+y0) for q in (y if not o else y[1:])]
    o = np.array(o, np.float64)
    if yum > 0 and len(o) > 8:
        from scipy.ndimage import gaussian_filter1d
        u = gaussian_filter1d(o, yum, axis=0, mode='nearest'); u[0], u[-1] = o[0], o[-1]; o = u
    return o
def cokgen(h, w, P, yum=0.):
    m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round(np.asarray(P)*8).astype(np.int32)], 255, cv2.LINE_AA, 3); m = m.astype(f32)/255; return cv2.GaussianBlur(m, (0, 0), yum) if yum > 0 else m
# ---------- tuval
class Tuval:
    """en, boy: dünya birimi; k: birim başına piksel. Çizim 2 kat büyük tuvale yapılır, sonda küçültülür. t: çizilme sırası (elle verilen yerde)"""
    SS = 2
    def __init__(s, en, boy, k=1.5):
        s.en, s.boy, s.k = en, boy, k; s.w, s.h = int(round(en*k)), int(round(boy*k)); s.q = np.zeros((s.h*s.SS, s.w*s.SS), np.uint8); s.t = np.full((s.h, s.w), -1, f32); s.o = None
    def cizgi(s, P, w=2., t=None, a=1., uc=(.25, .25), pay=.12, titre=0., tohum=0):
        """P: dünya noktaları; w: kalınlık (sayı ya da dizi, birim); t: None ya da (t0,t1); uc: uçta kalan kalınlık oranı"""
        P = np.asarray(P, np.float64)
        if len(P) < 2: return s
        P = ornekle(P, max(1.2, 3./s.k)) if len(P) < 4 or np.hypot(*np.diff(P, axis=0).T).max() > 6 else P; n = len(P); W = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(np.atleast_1d(w))), np.atleast_1d(w)) if np.ndim(w) else np.full(n, float(w)); u = np.linspace(0, 1, n)
        W = W*np.minimum(1, uc[0]+(1-uc[0])*np.clip(u/pay, 0, 1)**.7)*np.minimum(1, uc[1]+(1-uc[1])*np.clip((1-u)/pay, 0, 1)**.7)
        if titre: r = np.random.default_rng(tohum); g = np.interp(u, np.linspace(0, 1, max(3, n//14+2)), r.normal(0, 1, max(3, n//14+2))); W = W*(1+.18*g*min(1, titre)); d = np.gradient(P, axis=0); d /= np.maximum(np.hypot(*d.T)[:, None], 1e-6); g2 = np.interp(u, np.linspace(0, 1, max(3, n//22+2)), r.normal(0, 1, max(3, n//22+2))); P = P+np.stack([-d[:, 1], d[:, 0]], 1)*(g2*titre*.55)[:, None]
        z = s.k*s.SS; Q = np.round(P*z*16).astype(np.int32); th = np.maximum(1, np.round(W*z)).astype(int); r_ = int(round(255*a)); inc = np.clip(W*z, .35, 1)
        if a >= .995:
            for i in range(n-1): cv2.line(s.q, tuple(map(int, Q[i])), tuple(map(int, Q[i+1])), int(255*inc[i]) if inc[i] < 1 else 255, int(th[i]), cv2.LINE_AA, 4)
        else:
            x0, y0 = np.maximum(0, (Q.min(0)//16)-th.max()-3); x1, y1 = Q.max(0)//16+th.max()+4; x1, y1 = min(s.q.shape[1], x1), min(s.q.shape[0], y1)
            if x1 <= x0 or y1 <= y0: return s
            m = np.zeros((y1-y0, x1-x0), np.uint8); Q2 = Q-np.array([x0*16, y0*16])
            for i in range(n-1): cv2.line(m, tuple(map(int, Q2[i])), tuple(map(int, Q2[i+1])), int(r_*inc[i]), int(th[i]), cv2.LINE_AA, 4)
            np.maximum(s.q[y0:y1, x0:x1], m, out=s.q[y0:y1, x0:x1])
        if t is not None:
            b = max(1, n//40); R = np.round(P[::b]*s.k*16).astype(np.int32); R = np.vstack([R, np.round(P[-1:]*s.k*16).astype(np.int32)]); tt = np.linspace(t[0], t[1], len(R)); kt = max(2, int(W.max()*s.k)+3)
            for i in range(len(R)-1): cv2.line(s.t, tuple(map(int, R[i])), tuple(map(int, R[i+1])), float(tt[i]), kt, cv2.LINE_8, 4)
        return s
    def sil(s, P, yum=0., oran=1.):
        """alanı boşaltır: öndeki biçim arkadakini örter (dünya noktaları)"""
        z = s.k*s.SS; P = np.asarray(P)*z; x0, y0 = np.maximum(0, P.min(0).astype(int)-int(yum*z*3)-2); x1, y1 = P.max(0).astype(int)+int(yum*z*3)+3; x1, y1 = min(s.q.shape[1], x1), min(s.q.shape[0], y1)
        if x1 <= x0 or y1 <= y0: return s
        m = cokgen(y1-y0, x1-x0, P-(x0, y0), yum*z); s.q[y0:y1, x0:x1] = (s.q[y0:y1, x0:x1]*(1-m*oran)).astype(np.uint8); return s
    def dolu(s, P, oran=1.):
        """biçimin arkasını oynatırken de örten alan (ad_ort.png)"""
        s.o = np.zeros((s.h, s.w), np.uint8) if s.o is None else s.o; cv2.fillPoly(s.o, [np.round(np.asarray(P)*s.k*8).astype(np.int32)], int(255*oran), cv2.LINE_AA, 3); return s
    def silmaske(s, m):                               # m: tuval pikselinde (k ölçeğinde) 0..1
        s.q = (s.q*(1-cv2.resize(m, (s.q.shape[1], s.q.shape[0]), interpolation=cv2.INTER_LINEAR))).astype(np.uint8); return s
    def koy(s, ink, x, y, sc, maske=None, ort=None, rot=0., a=1., ayna=False, t=None):
        """ink: 0..1 kaynak pikselinde; (x,y): ink'in sol üstü (rot=0) dünya biriminde; sc: ink pikseli başına birim. maske: ink pikselinde 0..1; ort: arkadakini örten maske"""
        z = s.k*s.SS*sc; h, w = ink.shape; c, n = math.cos(rot), math.sin(rot); cx, cy = w/2, h/2; ax = -1 if ayna else 1; tx, ty = (x+cx*sc)*s.k*s.SS, (y+cy*sc)*s.k*s.SS; M = np.array([[z*c*ax, -z*n, 0], [z*n*ax, z*c, 0]], np.float64); M[:, 2] = (tx, ty)-M[:, :2] @ (cx, cy); f = lambda q: cv2.warpAffine(q.astype(f32), M, (s.q.shape[1], s.q.shape[0]), flags=cv2.INTER_AREA if z < .7 else cv2.INTER_CUBIC if z > 1.3 else cv2.INTER_LINEAR)
        i = ink if maske is None else ink*maske
        if z < .6: g = max(.1, .5*(1/z-1)*.75); i = cv2.GaussianBlur(i, (0, 0), g)
        if ort is not None: s.q = (s.q*(1-np.clip(f(ort), 0, 1))).astype(np.uint8)
        v = np.clip(f(i)*a*255, 0, 255).astype(np.uint8); np.maximum(s.q, v, out=s.q); s.M = M/s.SS
        if t is not None: m = cv2.resize(v, (s.w, s.h), interpolation=cv2.INTER_AREA) > 20; s.t[m] = t if np.isscalar(t) else cv2.warpAffine(t.astype(f32), s.M, (s.w, s.h))[m]
        return s
    def al(s): return cv2.resize(s.q, (s.w, s.h), interpolation=cv2.INTER_AREA).astype(f32)/255
# ---------- çizilme sırası
def varis(al, giris, cikis=None, k=1.5, bos=14., dalga=.02, tohum=3, elle=None, ince=.05):
    """her piksele 0..1 sıra: mürekkep girişten başlar, çizgiler boyunca yürür, çıkışta biter. giris/cikis: dünya birimi nokta ya da nokta listesi"""
    from skimage.graph import MCP_Geometric
    h, w = al.shape; s = max(1, int(round(max(h, w)/1100))); hs, ws = h//s, w//s; q = al[:hs*s, :ws*s].reshape(hs, s, ws, s).max((1, 3)); c = 1/(1/bos+(1-1/bos)*np.clip(q, 0, 1)**.7)
    def uzak(p): p = [p] if np.ndim(p) == 1 else p; return MCP_Geometric(c).find_costs([(int(np.clip(y*k/s, 0, hs-1)), int(np.clip(x*k/s, 0, ws-1))) for x, y in p])[0]
    d = uzak(giris); d = d/(d+uzak(cikis)+1e-6) if cikis is not None else d/d.max(); d = cv2.resize(d.astype(f32), (ws*s, hs*s), interpolation=cv2.INTER_LINEAR); d = cv2.copyMakeBorder(d, 0, h-hs*s, 0, w-ws*s, cv2.BORDER_REPLICATE)
    d = d+dalga*gurultu(h, w, 60*k, tohum)+dalga*.45*gurultu(h, w, 7*k, tohum+1, 2)
    if ince: b = cv2.GaussianBlur(al, (0, 0), 2.2*k); d = d+ince*(1-sg(b, .25, .7))      # ince çizgi kalından biraz sonra
    d = esitle(d, al)
    if elle is not None: m = elle >= 0; d[m] = elle[m]
    return d
def esitle(d, al, n=4000):
    """sırayı mürekkep miktarına göre eşit hızlı yapar"""
    m = al > .15; v, g = d[m], al[m]
    if len(v) < 10: return np.clip(d, 0, 1).astype(f32)
    i = np.argsort(v); v = v[i]; c = np.cumsum(g[i]); c /= c[-1]; j = np.linspace(0, len(v)-1, n).astype(int); x = v[j]+np.arange(n)*1e-9; return np.interp(d, x, c[j]).astype(f32)
# ---------- kayıt
def renklendir(al, k=1.5, tohum=1, koyuluk=.42, isil=None):
    """altın: tek çizgi parlak, sık tarama koyu amber; varak gibi hafif dalgalı"""
    h, w = al.shape; d = cv2.GaussianBlur(al, (0, 0), 6*k); L = 1.04-koyuluk*sg(d, .42, .95)+.10*gurultu(h, w, 150*k, tohum, 3)
    if isil is not None: L = L*isil
    L = np.round(np.clip(L, .3, 1.12)*24)/24; r = cv2.resize(np.random.default_rng(tohum+5).normal(size=(h//int(220*k)+3, w//int(220*k)+3)).astype(f32), (w, h), interpolation=cv2.INTER_CUBIC)*.02; r = np.round(np.clip(r, -.05, .05)*60)/60; C = ALTIN*L[..., None]; C[..., 1] *= 1+r; return np.clip(C*255, 0, 255).astype(np.uint8)
def kaydet(ad, tv, giris, cikis, x0=0., y0=0., mil=None, t=None, al=None, bilgi=None, kirp=True, kademe=28, ort=None, **kw):
    """parca/ad.png + .json, VERI/masal/ad_t.npy (uint16). x0,y0: tuvalin sol üstünün masal dünyasındaki yeri; giris,cikis: tuval birimi"""
    a = tv.al() if al is None else al; k = tv.k; ort = tv.o.astype(f32)/255 if ort is None and tv.o is not None else ort; t = varis(a, giris, cikis, k, elle=tv.t if (tv.t >= 0).any() else None) if t is None else t; X = Y = 0
    if kirp: ys, xs = np.where(a > .04); p = 6; X, Y = max(0, xs.min()-p), max(0, ys.min()-p); a, t = a[Y:ys.max()+p, X:xs.max()+p], t[Y:ys.max()+p, X:xs.max()+p]; ort = None if ort is None else ort[Y:ys.max()+p, X:xs.max()+p]
    C = renklendir(a, k, **kw); q = np.round(a*kademe)/kademe; q[a < .035] = 0; C[q == 0] = (87, 184, 245); cv2.imwrite(PARCA+ad+'.png', np.dstack([C, (q*255+.5).astype(np.uint8)]), [cv2.IMWRITE_PNG_COMPRESSION, 9]); os.makedirs(MASAL, exist_ok=True); np.save(MASAL+ad+'_t.npy', np.clip(t*65535, 0, 65535).astype(np.uint16))
    g = lambda p: None if p is None else [round(float(p[0]+x0), 1), round(float(p[1]+y0), 1)]; mil = mil or (tv.en/2, tv.boy/2); j = dict(olcek=k, x0=round(x0+X/k, 2), y0=round(y0+Y/k, 2), mil=g(mil), giris=g(giris if np.ndim(giris) == 1 else giris[0]), cikis=g(cikis if cikis is None or np.ndim(cikis) == 1 else cikis[0]), **(bilgi or {})); json.dump(j, open(PARCA+ad+'.json', 'w'), ensure_ascii=False); ort is None or cv2.imwrite(PARCA+ad+'_ort.png', (cv2.resize(ort.astype(f32), (max(2, a.shape[1]//3), max(2, a.shape[0]//3)), interpolation=cv2.INTER_AREA)*255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print(ad, q.shape[::-1], f"{os.path.getsize(PARCA+ad+'.png')/1e6:.1f} MB", j); return a, t
def bak(al, dosya, t=None, u=None, en=1600):
    """hızlı bakış: lacivert üstünde altın"""
    k = 1.; b = al if u is None else al*sg(u*1.02-t, -.004, .012); C = renklendir(b, 1.5).astype(f32)/255; z = np.zeros(b.shape+(3,), f32)+np.array((.17, .066, .040), f32); F = z*(1-b[..., None])+C*b[..., None]; s = en/F.shape[1]; F = cv2.resize(F, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); g = cv2.GaussianBlur(np.clip(F-.5, 0, None), (0, 0), 7); cv2.imwrite(dosya, np.clip((F+g*.6)*255, 0, 255).astype(np.uint8), [1, 90])
