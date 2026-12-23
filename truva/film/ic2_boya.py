"""Atın içi, boyacı: şekilleri "ışık almaya hazır" katmanlara boyar. Resim değil, yüzey üretir: ic2.py her karede ışığı bu yüzeyin üstünde yeniden hesaplar,
altın vuruş ışığın gücüne göre büyüyüp küçülür (eşik haritası saklanır, dolan yeri ışık belirler). Renk düz değildir: her yüzeyde pigment tanesi ve bulut vardır (portre.py'deki tane mantığı).
Katmanlar (0..1): C renk (BGR) · A örtü · N eğim (nx,ny) · T tarama eşiği (0 vuruşun ortası, 1 aranın ortası; çizgi ya da sıra sıra tuğla) · M mürekkep (0 siyah çizgi) · Q malzeme (0 ten, .5 mine, 1 altın) · P cila · O köşe gölgesi · D kabarıklık
  s = Tuval((x0, y0, x1, y1), k)             kutu yerel birim, k: birim başına piksel
  s.sek(P, renk, kab=, yon=, ara=, alt=..)   kapalı şekil; P noktası (x, y, 1) ise köşe
  s.oluk(P, w, h)  sırt (h>0) ya da yarık (h<0)     s.cizgi(P, w)  mürekkep     s.boya(P, w, renk)  renkli fırça     s.rozet / s.percin / s.serit
  s.yaz('AD', mil, kaynak, ..)               ../parca/i2_AD.png (renk+örtü), _n.png (nx, ny, T, M), _m.png (Q, P, O, D; yarım boy) + json"""
import json, math, os, cv2, numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from scipy.spatial import cKDTree
from motor import KLASOR
from at_firca import iz
cv2.setNumThreads(1)
f32 = np.float32; R = lambda *q: np.array(q, f32)
SIYAH = R(.035, .026, .034); ALTIN = R(.075, .195, .350)      # altının altındaki koyu amber cam; ışıklı altın rengi ic2.py'de
MAVI, CAM, YESIL, BORDO, MOR = R(.50, .115, .055), R(.52, .36, .075), R(.075, .19, .075), R(.075, .035, .24), R(.23, .085, .15)
def ss(x, a, b): u = np.clip((x-a)/(b-a), 0, 1); return u*u*(3-2*u)
def G(a, s): return cv2.GaussianBlur(a, (0, 0), float(s)) if s > .3 else a
def yol(P, kapali=True, n=14):
    """noktalardan geçen yumuşak yol; (x, y, 1) olan nokta köşedir"""
    X = np.array([p[:2] for p in P], np.float64); K = [len(p) > 2 and p[2] for p in P]; m = len(X); o = []
    for i in range(m if kapali else m-1):
        b, c = X[i], X[(i+1) % m]; a = 2*b-c if K[i] or (not kapali and i == 0) else X[i-1]; d = 2*c-b if K[(i+1) % m] or (not kapali and i == m-2) else X[(i+2) % m]
        u = np.linspace(0, 1, n, endpoint=False)[:, None]; o.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    if not kapali: o.append(X[-1:])
    return np.vstack(o)
def sik(Q, adim):
    """yolu eşit ve sık aralıkla yeniden örnekler (uzaklık hesabında tırtık kalmasın)"""
    L = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; n = max(3, int(L[-1]/adim)+1); u = np.linspace(0, L[-1], n); return np.column_stack([np.interp(u, L, Q[:, c]) for c in (0, 1)])
def kubbe(m, us=.5, n=170):
    """maskeden kabarık yüzey (0..1): içi şişirilmiş zar. us: .5 yuvarlak, 1 yassı çadır"""
    h, w = m.shape; s = min(1., n/max(h, w)); a, b = max(4, int(h*s)), max(4, int(w*s)); q = cv2.copyMakeBorder(cv2.resize(m, (b, a), interpolation=cv2.INTER_AREA), 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=0); I = q > .4; k = int(I.sum())
    if k < 4: return np.zeros_like(m)
    id_ = -np.ones(q.shape, np.int64); id_[I] = np.arange(k); ys, xs = np.nonzero(I); r, c, v = [np.arange(k)], [np.arange(k)], [np.full(k, 4.)]
    for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)): j = id_[ys+dy, xs+dx]; t = j >= 0; r.append(np.arange(k)[t]); c.append(j[t]); v.append(np.full(int(t.sum()), -1.))
    z = np.zeros(q.shape, f32); z[I] = spsolve(coo_matrix((np.concatenate(v), (np.concatenate(r), np.concatenate(c))), (k, k)).tocsc(), np.ones(k)); z = (z/z.max())**us; z = G(z.astype(f32), .8)
    return np.clip(G(cv2.resize(z[1:-1, 1:-1], (w, h), interpolation=cv2.INTER_LINEAR), .75/s if s < 1 else .4), 0, 1)
def egim(h, k):
    """yükseklik (birim) -> birim normalin (nx, ny) bileşeni"""
    gx, gy = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3)*k/8, cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3)*k/8; q = 1/np.sqrt(1+gx*gx+gy*gy); return -gx*q, -gy*q
def _lifli():
    r = np.random.default_rng(8); a = np.tile(r.normal(size=(512, 512)).astype(f32), (3, 3)); a = cv2.GaussianBlur(a, (0, 0), sigmaX=11, sigmaY=.8)[512:1025, 512:1025]; a[-1], a[:, -1] = a[0], a[:, 0]; return (a-a.mean())/a.std()
LIF = _lifli()
def _gurkare(tohum):
    a = np.tile(np.random.default_rng(tohum).normal(size=(256, 256)).astype(f32), (3, 3)); a = cv2.GaussianBlur(a, (0, 0), 1.)[254:516, 254:516]; return a/a.std()
GUR = {}
def yergur(X, Y, olcek, tohum):
    """yere bağlı yumuşak gürültü: aynı nokta her ölçekte ve her kırpımda aynı değeri alır"""
    if tohum not in GUR: GUR[tohum] = _gurkare(tohum)
    return cv2.remap(GUR[tohum], np.mod(X/f32(olcek)+f32(9.3), 256).astype(f32)+f32(2), np.mod(Y/f32(olcek)+f32(4.7), 256).astype(f32)+f32(2), cv2.INTER_CUBIC)
class Tuval:
    def __init__(s, kutu, k, tohum=1):
        s.x0, s.y0, x1, y1 = kutu; s.k = float(k); s.w, s.h = int((x1-s.x0)*k), int((y1-s.y0)*k); z = lambda v, *n: np.full((s.h, s.w, *n), v, f32)
        s.C, s.A, s.N, s.T, s.M, s.Q, s.P, s.O, s.D = z(0, 3), z(0), z(0, 2), z(1), z(1), z(.5), z(0), z(1), z(0); s.X, s.Y = np.meshgrid(np.arange(s.w, dtype=f32)/s.k+f32(s.x0), np.arange(s.h, dtype=f32)/s.k+f32(s.y0)); s.b1, s.b2 = yergur(s.X, s.Y, 46, tohum), yergur(s.X, s.Y, 7, tohum+1); s.tohum = tohum
    def px(s, P): return (np.asarray(P, np.float64)[:, :2]-(s.x0, s.y0))*s.k
    def dilim(s, P, pay=0.):
        q = s.px(P); a, b = np.floor(q.min(0)-pay*s.k-2).astype(int), np.ceil(q.max(0)+pay*s.k+3).astype(int); x0, y0, x1, y1 = max(0, a[0]), max(0, a[1]), min(s.w, b[0]), min(s.h, b[1]); return (slice(y0, max(y0, y1)), slice(x0, max(x0, x1)))
    def maske(s, Q, sl): m = np.zeros((sl[0].stop-sl[0].start, sl[1].stop-sl[1].start), np.uint8); cv2.fillPoly(m, [np.round((s.px(Q)-(sl[1].start, sl[0].start))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m.astype(f32)/255
    def tara(s, sl, h, yon, ara, buk, titre=.10, sert=.15, faz=None, lif=None, tugla=0.):
        """taramanın eşik haritası; çizgiler yon (derece) boyunca akar, kabarıklıkla bükülür. tugla>0: çizgi yerine levhadaki gibi sıra sıra kısa altın vuruş (değer: vuruşun boyu / satır aralığı); her vuruşun kendi eşiği var, ışık azaldıkça seyrelir"""
        X, Y = s.X[sl], s.Y[sl]; a = math.radians(yon); c, n = math.cos(a), math.sin(a); u = (-X*n+Y*c if faz is None else faz(X, Y))+buk*h; v = X*c+Y*n if lif is None else lif(X, Y)
        if tugla:
            f = u/(ara*.88)+.8*titre*s.b2[sl]+.35*titre*s.b1[sl]; r = np.floor(f); H = lambda p, q: np.mod(np.sin(p*127.1+q*311.7+s.tohum)*43758.5453, 1.); w = v/(ara*.88*tugla)+.5*(r % 2)+.16*H(r, 3.)+.08*s.b2[sl]; k = np.floor(w); L = cv2.remap(LIF, np.mod(v*2.3, 512).astype(f32), np.mod(u*3.1, 512).astype(f32), cv2.INTER_LINEAR)
            return np.clip(.03+.80*np.maximum(np.abs(f-r-.5)*2, np.abs(w-k-.5)*2.06)**1.15+.20*(H(r, k)-.35)+.05*L, 0, 1).astype(f32)
        f = u/ara+titre*s.b2[sl]+.35*titre*s.b1[sl]; T = np.abs((f % 1)-.5)*2; L = cv2.remap(LIF, np.mod(v*1.7+11*np.floor(f), 512).astype(f32), np.mod(u*9/ara, 512).astype(f32), cv2.INTER_LINEAR); return np.clip(T+sert*L*(.35+.65*np.sin(np.clip(T, 0, 1)*math.pi)), 0, 1)
    def sek(s, P, renk, kab=20., yar=None, us=.5, yon=0., ara=6., buk=.25, q=.5, par=.3, kont=2.2, agir=(.35, .6), koyu=.35, genis=16., golge=.45, gr=9., gy=4., titre=.10, sert=.15, faz=None, lif=None, egik=(0., 0.), d0=0., bulut=.10, yumusak=0., ic=None, dz=1., rol=None, solma=None, kesik=(), tugla=None, tane=None, yaprak=1.):
        """kapalı şekil. kab: yükseklik (birim); yar: verilirse kenar pahı bu kadar, içi düz; q: malzeme; kont: kontur kalınlığı; agir: konturun kalınlaştığı yön; golge: altındakine düşen gölge; egik: bütün yüzeyin ek eğimi (nx, ny); ic: yalnız bu maskenin içinde (tam boy); rol: yüksekliğe eklenen kabartma (tam boy, birim); solma(X, Y): 0..1 örtü çarpanı (parmak kökü avuçla kaynaşsın); kesik: [(x, y, r)] konturun silindiği yerler; tugla, yaprak: tara'ya bak, yaprak < 1: altın varak gibi kolay dolar; tane: pigment tanesinin gücü"""
        if q < .2 and faz is None and ara == 6.: yon, ara = yon-38, 3.6      # ten: ince, yatık gölge taraması
        kab = float(kab); Q = yol(P) if len(P) < 60 else np.asarray(P, np.float64); pay = max(3*gr if golge else 0, 3*yumusak, 3); sl = s.dilim(Q, pay)
        if sl[0].stop-sl[0].start < 3 or sl[1].stop-sl[1].start < 3: return None
        m = s.maske(Q, sl); m = G(m, yumusak*s.k) if yumusak else m; m = m if ic is None else m*ic[sl]; k = s.k
        so = None if solma is None else solma(s.X[sl], s.Y[sl]).astype(f32)
        if golge: g = G(np.roll(m if so is None else m*so, int(gy*k), 0), gr*k)*golge; s.O[sl] *= 1-g
        di = cv2.distanceTransform((m > .5).astype(np.uint8), cv2.DIST_L2, 5)/k; di = G(di, .8)
        if yar: u = np.clip(di/yar, 0, 1); h = kab*np.sqrt(np.clip(1-(1-u)**2, 0, 1)); h = G(h, yar*k*.12)
        else: d = kubbe(m, us); h = kab*d
        h = h if rol is None else h+rol[sl]; nx, ny = egim(h, k); nx, ny = nx+egik[0], ny+egik[1]; tugla = (1.9 if q >= .4 and faz is None else 0.) if tugla is None else tugla; T = s.tara(sl, h, yon, ara, buk, titre, sert, faz, lif, tugla)*f32(yaprak); tn = (.27 if q >= .3 else .06) if tane is None else tane; bulut = bulut*(1.9 if q >= .3 else 1); X_, Y_ = s.X[sl], s.Y[sl]; C = np.asarray(renk, f32)*np.exp(bulut*np.clip(s.b1[sl], -2, 2)+tn*(.55*np.clip(yergur(X_, Y_, 4.2, 21), -2, 2)+.60*np.clip(yergur(X_, Y_, 1.5, 22), -2.2, 2.2)+.5*np.clip(s.b2[sl], -2, 2)))[..., None]
        kn = np.zeros_like(m)
        if kont:
            gx, gy_ = cv2.Sobel(G(m, 1.5*k), cv2.CV_32F, 1, 0)*k, cv2.Sobel(G(m, 1.5*k), cv2.CV_32F, 0, 1)*k; r = 1/np.maximum(np.hypot(gx, gy_), 1e-4); W = kont*np.clip(1-(gx*agir[0]+gy_*agir[1])*r, .35, 2.)*(1+.16*np.clip(s.b2[sl], -2, 2)); kn = np.clip((W-di)*k*.9+.5, 0, 1)
        O = 1-koyu*np.exp(-np.clip(di-kont, 0, None)/genis*2.2)
        for x, y, r_ in kesik: w_ = 1-np.exp(-(((s.X[sl]-x)**2+(s.Y[sl]-y)**2)/(r_*r_))**2); kn = kn*w_; O = 1-(1-O)*w_
        if so is not None: m = m*so; kn = kn*so; O = 1-(1-O)*so
        a = m[..., None]; s.C[sl] = s.C[sl]*(1-a)+C*a; s.N[sl] = s.N[sl]*(1-a)+np.dstack([nx, ny])*a
        for X, v in ((s.T, T), (s.M, 1-kn), (s.Q, q), (s.P, par), (s.O, O), (s.D, d0+h/60*dz)): X[sl] = X[sl]*(1-m)+v*m
        s.A[sl] = np.maximum(s.A[sl], m); return sl, m, h
    def yakin(s, P, r, sl=None):
        """yola uzaklık: dilim, d (birim), işaretli yan, yol boyunca 0..1, dışa birim vektör"""
        Q = sik(yol(P, False), .5/s.k); sl = sl or s.dilim(Q, r); X, Y = s.X[sl], s.Y[sl]; T = cKDTree(Q); D, i = T.query(np.c_[X.ravel(), Y.ravel()], distance_upper_bound=r, workers=1); ok = i < len(Q); i = np.where(ok, i, 0); D = np.where(ok, D, r).reshape(X.shape).astype(f32); V = np.c_[X.ravel(), Y.ravel()]-Q[i]; t = np.gradient(Q, axis=0); t /= np.maximum(np.hypot(t[:, 0], t[:, 1]), 1e-9)[:, None]; sg = (V[:, 0]*-t[i, 1]+V[:, 1]*t[i, 0]).reshape(X.shape).astype(f32); L = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; u = (L[i]/max(L[-1], 1e-9)).reshape(X.shape).astype(f32); V = (V/np.maximum(np.hypot(V[:, 0], V[:, 1]), 1e-6)[:, None]).reshape(*X.shape, 2).astype(f32); return sl, D, sg, u, V, ok.reshape(X.shape)
    def oluk(s, P, w, h, uc=(.2, .2), ic=None, ao=0., yan=None):
        """yol boyunca sırt (h>0) ya da yarık (h<0): yarı eni w, yüksekliği h (birim). yan: 1/-1 yalnız o yanı eğer (basamak)"""
        sl, d, sg, u, V, ok = s.yakin(P, 3*w); e = np.exp(-(d/w)**2); z = h*np.minimum(1, np.clip(u/max(uc[0], 1e-3), 0, 1))*np.minimum(1, np.clip((1-u)/max(uc[1], 1e-3), 0, 1)); g = z*e*(-2*d/(w*w))*ok; g = g if ic is None else g*ic[sl]; g = g if yan is None else g*(sg*yan > 0); n = s.N[sl]; n -= g[..., None]*V*.8; r = np.maximum(1, np.hypot(n[..., 0], n[..., 1])/.97); n /= r[..., None]; s.D[sl] = np.clip(s.D[sl]+z*e*ok/60, 0, 2)
        if ao: s.O[sl] *= 1-ao*np.exp(-(d/w*1.2)**2)*np.clip(np.abs(z)/abs(h), 0, 1)*ok*(1 if ic is None else ic[sl])
        return s
    def _iz(s, P, w, a, kuru, uc, tohum, yum, titre, ic, soluk):
        Q = yol(P, False, 9); q = iz((s.h, s.w), s.px(Q)[::2] if len(Q) > 60 else s.px(Q), np.asarray(w)*s.k, kuru, uc, s.tohum+tohum, max(.9, yum*s.k), titre, soluk)
        if q is None: return None
        return q[0]*a*(1 if ic is None else ic[q[1]]), q[1]
    def cizgi(s, P, w=2., a=1., kuru=.06, uc=(.25, .25), tohum=0, yum=.28, titre=.10, ic=None, soluk=False, renk=None):
        q = s._iz(P, w, a, kuru, uc, tohum, yum, titre, ic, soluk)
        if q: s.M[q[1]] *= 1-q[0]
        return s
    def boya(s, P, w, renk, a=1., kuru=.2, uc=(.2, .2), tohum=0, yum=.4, titre=.12, ic=None, soluk=False, q=None, t=None):
        """renkli fırça çizgisi (mürekkebin altına). q: malzemeyi de değiştirir; t: taramayı bu değere çeker (0: ışık görünce hep altın)"""
        z = s._iz(P, w, a, kuru, uc, tohum, yum, titre, ic, soluk)
        if z is None: return s
        m, sl = z; s.C[sl] = s.C[sl]*(1-m[..., None])+np.asarray(renk, f32)*m[..., None]
        if q is not None: s.Q[sl] = s.Q[sl]*(1-m)+q*m
        if t is not None: s.T[sl] = s.T[sl]*(1-m)+t*m
        return s
    def leke(s, x, y, rx, ry, renk, a, rot=0., carp=False):
        """yumuşak renk lekesi (allık, gölge)"""
        c, n = math.cos(rot), math.sin(rot); r = 2.6*max(rx, ry); sl = s.dilim([(x-r, y-r), (x+r, y+r)]); X, Y = s.X[sl]-x, s.Y[sl]-y; m = (np.exp(-((X*c+Y*n)/rx)**2-((-X*n+Y*c)/ry)**2)*a)[..., None]; s.C[sl] = s.C[sl]*(1-m*(1-np.asarray(renk, f32))) if carp else s.C[sl]*(1-m)+np.asarray(renk, f32)*m; return s
    def percin(s, x, y, r=4., renk=ALTIN, kab=None): t = np.linspace(0, 2*math.pi, 14, endpoint=False); s.sek(np.c_[x+r*np.cos(t), y+r*np.sin(t)], renk, kab or r*.8, ara=r*2.2, q=1., kont=max(.8, r*.26), golge=.5, gr=r*.6, gy=r*.3, koyu=.2, genis=r, par=.8, tugla=0., yaprak=.55); return s
    def rozet(s, x, y, r, renk=ALTIN, ey=1., rot=0., dilim=0, halka=(.78, .46, .20), kab=.30, yon=20., q=1., ara=6.):
        """omuz rozeti: iç içe halkalar, ortada topuz; ey: yassılık, dilim: güneş ışını gibi dilim sayısı"""
        c, n = math.cos(rot), math.sin(rot); t = np.linspace(0, 2*math.pi, 40, endpoint=False); D = lambda q_, dx=0., dy=0.: np.c_[x+dx+q_*r*np.cos(t)*c-q_*r*ey*np.sin(t)*n, y+dy+q_*r*np.cos(t)*n+q_*r*ey*np.sin(t)*c]; rad = lambda X, Y: np.hypot(X-x+r*.55, (Y-y+r*.35)/max(.4, ey))
        s.sek(D(1.), renk, r*kab, r*.22, yon=yon, ara=ara, q=q, par=.7, kont=r*.055+.8, golge=.7, gr=r*.18, gy=r*.10, faz=rad)
        s.sek(D(halka[0]), renk*.92, r*.05, r*.05, ara=ara, q=q, par=.6, kont=r*.045+.5, golge=.35, gr=r*.05, gy=0, faz=lambda X, Y: rad(X, Y)*.97+3, agir=(-.3, -.5))
        if dilim:
            for i in range(dilim): a = 2*math.pi*(i+.5)/dilim; u = lambda q_, da=0.: (x+q_*r*math.cos(a+da)*c-q_*r*ey*math.sin(a+da)*n, y+q_*r*math.cos(a+da)*n+q_*r*ey*math.sin(a+da)*c); e = .42*2*math.pi/dilim; s.sek([(*u(halka[1]*.98, -e*.7), 1), u((halka[0]+halka[1])/2, -e), (*u(halka[0]*.90, -e*.55), 0), u(halka[0]*.96), (*u(halka[0]*.90, e*.55), 0), u((halka[0]+halka[1])/2, e), (*u(halka[1]*.98, e*.7), 1)], renk*1.05, r*.09, ara=ara*.9, yon=math.degrees(a+rot)+90, q=q, par=.6, kont=r*.028+.4, golge=.35, gr=r*.03, gy=0)
        s.sek(D(halka[1]), renk, r*.16, r*.13, ara=ara*.9, q=q, par=.8, kont=r*.04+.5, golge=.5, gr=r*.06, gy=r*.03, faz=rad)
        s.sek(D(halka[2]), renk*1.05, r*.18, ara=ara, q=q, par=1., kont=r*.035+.5, golge=.5, gr=r*.05, gy=r*.03, yon=yon, tugla=0., yaprak=.7); return s
    def serit(s, P, w, renk=ALTIN, kab=None, kont=1.6, q=1., ara=5., yon=None, par=.6, golge=.5, gr=5., boyuna=False, **kw):
        """yol boyunca kabarık şerit (kenar, kuşak, kayış). w: en (sayı ya da dizi). boyuna: tarama enine kesmek yerine boyunca akar (kumaş)"""
        Q = sik(yol(P, False, 24), max(1., .8/s.k)); n = len(Q); W = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(w)), w) if np.ndim(w) else np.full(n, float(w)); t = np.gradient(Q, axis=0); t /= np.maximum(np.hypot(t[:, 0], t[:, 1]), 1e-9)[:, None]; N = np.stack([-t[:, 1], t[:, 0]], 1)*(W/2)[:, None]; L = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; T = cKDTree(Q)
        def boyunca(X, Y): V = np.c_[X.ravel(), Y.ravel()]; _, i = T.query(V, workers=1); return (L[i]+((V-Q[i])*t[i]).sum(1)).reshape(X.shape).astype(f32)      # tarama şeridi enine keser
        def yanal(X, Y): V = np.c_[X.ravel(), Y.ravel()]; _, i = T.query(V, workers=1); return ((V-Q[i])*np.stack([-t[i, 1], t[i, 0]], 1)).sum(1).reshape(X.shape).astype(f32)
        a_ = max(1, n//60); S_ = np.vstack([(Q+N)[::a_], (Q+N)[-1:], (Q-N)[-1:], (Q-N)[::-1][::a_], (Q-N)[:1]]); return s.sek(S_, renk, kab or float(np.mean(W))*.35, float(np.mean(W))*.42, ara=ara, faz=(yanal if boyuna else boyunca) if yon is None else None, lif=boyunca if boyuna else None, yon=yon or 0., q=q, par=par, kont=kont, golge=golge, gr=gr, gy=2., koyu=.25, genis=float(np.mean(W))*.4, **kw)
    def tutam(s, P, w, renk, q=.5, kont=0., tel=3.2, kab=None, uc=.5, golge=.5, gr=4., par=.3, koyu=.2, ak=0., dip=None, dalga=1., sayi=None, dolu=1., **_):
        """saç ya da sakal tutamı: levhalardaki gibi birbirine dolanan ince teller, aralarında mercek biçimli koyu boşluk. ak: altın yerine ak/gri tel oranı (0 hep altın telli saç)"""
        Q = yol(P, False, 10); n = len(Q); u = np.linspace(0, 1, n); W = w*np.clip(u/.22, .06, 1)**.62*np.clip((1-u)/max(1e-3, 1-uc), .04, 1)**.75; t = np.gradient(Q, axis=0); t /= np.maximum(np.hypot(t[:, 0], t[:, 1]), 1e-9)[:, None]; N = np.stack([-t[:, 1], t[:, 0]], 1); T = cKDTree(Q); L = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; renk = np.asarray(renk, f32)
        r = s.sek(np.vstack([Q+N*(W/2)[:, None], (Q-N*(W/2)[:, None])[::-1]]), renk*.13+SIYAH*.6 if dip is None else dip, kab or w*.26, ara=9, q=.4 if ak < .5 else 0., par=0., kont=0, golge=golge, gr=gr, gy=1.5, koyu=koyu, genis=w*.4, tugla=0., tane=.05)
        if r is None: return r
        sl, m, _h = r; ys, xs = np.nonzero(m > .02)
        if len(ys) < 4: return r
        V = np.c_[s.X[sl][ys, xs], s.Y[sl][ys, xs]]; _, i = T.query(V, workers=1); e = ((V-Q[i])*N[i]).sum(1); v = L[i]+((V-Q[i])*t[i]).sum(1); Wi = np.maximum(W[i], .22*w); m_ = m[ys, xs]; rs = np.random.default_rng(int(abs(P[0][0]*7+P[0][1]*13)*10) % 99991); ns = sayi or max(2, int(round(w/(tel*1.55)))); f0, lam = rs.uniform(0, 6.3), w*rs.uniform(1.5, 2.1); C, TT, QQ, PP = s.C[sl], s.T[sl], s.Q[sl], s.P[sl]
        for j in rs.permutation(ns):
            c = (j+.5)/ns-.5+dalga*.34/ns*np.sin(2*math.pi*v/lam+math.pi*j+f0); d = np.abs(e/Wi-c)*Wi; th = np.maximum(.39*dolu*Wi/ns*(1+.22*np.sin(v/lam*4.1+j*2.4)), .40); a = np.clip((th-d)*s.k*.9+.5, 0, 1)*m_; g = np.clip(1-(d/th)**2, 0, 1); beyaz = rs.random() < ak; rk = renk*rs.uniform(.72, 1.18)*(1 if beyaz or ak == 0 else R(.36, .66, .86)); q_ = 0. if beyaz else q; a_ = a[:, None]
            C[ys, xs] = C[ys, xs]*(1-a_)+rk*(.62+.50*g)[:, None]*a_; TT[ys, xs] = TT[ys, xs]*(1-a)+(0. if beyaz else .06+.60*(1-g))*a; QQ[ys, xs] = QQ[ys, xs]*(1-a)+q_*a; PP[ys, xs] = PP[ys, xs]*(1-a)+(0. if beyaz else par)*a
        return r
    def cevir(s):
        """tuvali yatay aynalar (yaz'dan hemen önce)"""
        for a in ('C', 'A', 'N', 'T', 'M', 'Q', 'P', 'O', 'D'): setattr(s, a, np.ascontiguousarray(getattr(s, a)[:, ::-1]))
        s.N[..., 0] *= -1; s.ayna = True; return s
    def yaz(s, ad, mil, kaynak, **ek):
        """yalnız dolu yeri yazar"""
        ys, xs = np.where(s.A > .004); x0, y0, x1, y1 = max(0, xs.min()-2), max(0, ys.min()-2), min(s.w, xs.max()+3), min(s.h, ys.max()+3); x1, y1 = x1-(x1-x0) % 2, y1-(y1-y0) % 2; sl = (slice(y0, y1), slice(x0, x1)); u8 = lambda v: np.clip(v*255+.5, 0, 255).astype(np.uint8); p = f'{KLASOR}/i2_{ad}'; os.makedirs(KLASOR, exist_ok=True)
        a = s.A[sl]; C = s.C[sl].copy(); d = cv2.GaussianBlur(a, (0, 0), 2.); B = cv2.GaussianBlur(C*a[..., None], (0, 0), 2.)/np.maximum(d, 1e-3)[..., None]; C = np.where((a > .02)[..., None], C, B); W = [cv2.IMWRITE_PNG_COMPRESSION, 9]; yazdir = lambda e, v: (cv2.imwrite(p+e+'~.png', v, W), os.replace(p+e+'~.png', p+e))      # okuyan yarım dosya görmesin
        yazdir('.png', np.dstack([u8(C), u8(a)])); yazdir('_n.png', np.dstack([u8(s.N[sl][..., 0]*.5+.5), u8(s.N[sl][..., 1]*.5+.5), u8(s.T[sl]), u8(s.M[sl])])); m = np.dstack([s.Q[sl], s.P[sl], s.O[sl], np.clip(s.D[sl]/2, 0, 1)]); yazdir('_m.png', u8(cv2.resize(m, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)))
        ay = getattr(s, 'ayna', False); T = lambda x, y: [round(float((s.w-1-(x-s.x0)*s.k if ay else (x-s.x0)*s.k)-x0), 1), round(float((y-s.y0)*s.k-y0), 1)]
        if 'goz' in ek: ek['goz'] = [[*T(x, y), en*s.k, -r if ay else r] for x, y, en, r in ek['goz']]
        if 'nokta' in ek: ek['nokta'] = {a: T(*b) for a, b in ek['nokta'].items()}
        j = dict(k=s.k, mil=T(*mil), kaynak=kaynak, **ek); json.dump(j, open(p+'.json', 'w'), ensure_ascii=False); print(ad, (x1-x0, y1-y0), {q: round(os.path.getsize(p+q)/1e6, 2) for q in ('.png', '_n.png', '_m.png')}, flush=True)
