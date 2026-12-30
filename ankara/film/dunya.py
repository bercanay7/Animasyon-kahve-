"""Filmin dünyası: katman önbelleği, kamera, ışık halleri, esinti ve bezin kendi hareketleriyle geçişler."""
from esya import *
from saat import *
import shapely, shapely.ops
from shapely.geometry import Polygon, MultiPoint, box
def lerp(a, b, u): return a+(b-a)*u
def yay(t, a, b, z=1.1): u = ln(t, a, b); return 1+(z+1)*(u-1)**3+z*(u-1)**2 if u > 0 else 0.                     # hafif aşıp oturur
def dus_(t, a, b): u = ln(t, a, b); return u*u
# ---- önbellek
_ON = {}; EN_COK = 14
def onb(ad, S, f, k=1., pay=0):
    a = (ad, S, k, pay, getattr(f, '__module__', ''), getattr(f, '__qualname__', ''))
    if a not in _ON:
        if len(_ON) >= EN_COK: _ON.pop(next(iter(_ON)))
        b = Bez(S*k, W+2*pay, H+2*pay, saydam=True); b.tasi(pay, pay); f(b); _ON[a] = b.resim()
    else: _ON[a] = _ON.pop(a)
    return _ON[a]
def bas(b, ad, f, k=1., a=1., x=0., y=0., pay=0): b.koy(onb(ad, b.S, f, k, pay), x-pay, y-pay, b.S*k, a)            # pay: kare dışına taşan kenar
def kamera(b, x, y, z=1., a=0.): b.tasi(W/2, H/2); b.olc(z); b.don(a); b.tasi(-x, -y)
def kaldir(b, p, h, blur=0.):
    """Parçayı yerden kaldırır: altına gölge düşer."""
    q = _p(BlendMode=ART); (q.setMaskFilter(bul(blur)) if blur else None); q.setColor4f(_c4(h*b.olcek()/HU, 0, 0, 1)); b.H.drawPath(p, q)
# ---- ışık
def isik_(key=(.45, -.72, .60), kr=(1.25, .98, .66), ort=(.36, .30, .34), yer=(.20, .11, .05), nok=(), arka=None, poz=1.05, kos=.55, parla=.55, golge=.85, esik=.75, ruz=.45): return dict(key=key, kr=kr, ort=ort, yer=yer, nok=list(nok), arka=arka, poz=poz, kos=kos, parla=parla, golge=golge, esik=esik, ruz=ruz)
def harman(a, b, u):
    if u <= 0: return a
    if u >= 1: return b
    o = {k: tuple(lerp(x, y, u) for x, y in zip(a[k], b[k])) for k in ('key', 'kr', 'ort', 'yer')}; o.update({k: lerp(a[k], b[k], u) for k in ('poz', 'kos', 'parla', 'golge', 'esik', 'ruz')})
    o['nok'] = [(*n[:4], tuple(v*(1-u) for v in n[4])) for n in a['nok']]+[(*n[:4], tuple(v*u for v in n[4])) for n in b['nok']]; o['arka'] = ('h', a['arka'], b['arka'], u); return o
_AR = {}
def _arka(s):
    if s is None: return np.zeros((270, 480, 3), np.float32)
    if s[0] == 'h': return _arka(s[1])*(1-s[3])+_arka(s[2])*s[3]
    k = repr(s)
    if k not in _AR:
        if len(_AR) > 40: _AR.clear()
        x, y, R, C, D, g = s; _AR[k] = arka_ciz(lambda c: c.drawPaint(_p(Shader=skia.GradientShader.MakeRadial((x, y), R, [renk(q) for q in C], D))))*g
    return _AR[k]
AKSAM = isik_(nok=[(620, 560, 420, 620, (.60, .40, .22))], arka=(770, 330, 1350, ((255, 220, 130), (255, 140, 50), (130, 34, 24)), (0, .42, 1), 1.2))
GECE_ = isik_((.42, -.72, .50), (.50, .60, .92), (.13, .165, .31), (.05, .05, .10), [], (1450, 235, 1150, ((150, 160, 215), (104, 124, 205), (26, 34, 90)), (0, .3, 1), .62), 1.25, parla=.8)
SABAH = isik_((-.50, -.70, .58), (1.10, .96, .78), (.27, .29, .38), (.12, .09, .06), [], (960, 380, 1400, ((255, 226, 170), (246, 160, 110), (90, 100, 160)), (0, .4, 1), .70), .92)
OTAG = isik_((-.40, -.78, .55), (.95, .70, .44), (.24, .18, .20), (.10, .05, .03), [], (960, 120, 1500, ((255, 150, 80), (190, 50, 36), (60, 10, 20)), (0, .45, 1), .9), 1.1, parla=.7)
KARA = isik_((-.2, -.80, .52), (.34, .30, .32), (.10, .09, .13), (.03, .02, .03), [], None, 1.1, parla=.9)
OGLE = isik_((.30, -.80, .62), (1.38, 1.18, .86), (.36, .34, .36), (.16, .11, .06), [], (1300, 160, 1500, ((255, 240, 180), (246, 200, 110), (190, 120, 60)), (0, .4, 1), .75), .98)
FIRTINA = isik_((-.45, -.70, .50), (.62, .70, .92), (.17, .20, .30), (.05, .05, .07), [], (700, 100, 1400, ((150, 170, 220), (70, 90, 150), (16, 20, 50)), (0, .4, 1), .7), 1.15, parla=.9)
def isikla(b, L, t=0., S=None, dalga=None):
    S = S or (b.S if isinstance(b, Bez) else b[0].shape[1]/W)
    if dalga is None and L['ruz'] > 0: dalga = ruzgar(t, S, L['ruz'])
    return isla(b, L['key'], L['kr'], L['ort'], L['yer'], [n for n in L['nok'] if max(n[4]) > .004], _arka(L['arka']), L['golge'], L['poz'], L['kos'], L['parla'], dalga, L['esik'])
def topla(*D):
    """Dalgaları üst üste bindirir."""
    D = [d for d in D if d is not None]; mx, my, dh = D[0]; h, w = mx.shape; X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    for a, b_, c in D[1:]: mx = mx+a-X; my = my+b_-Y; dh = dh+c
    return mx, my, dh
def halka(S, x, y, r, g, L=130., kay=1.3, en=170.):
    """(x,y)'den yayılan halka dalga: r yarıçapta, g şiddet (davul, fil adımı, boru)."""
    x, y, r, g = float(x), float(y), float(r), float(g); w, h = int(round(W*S)), int(round(H*S)); q = .25; X, Y = np.meshgrid(np.arange(int(w*q)+1, dtype=np.float32)/q/S, np.arange(int(h*q)+1, dtype=np.float32)/q/S); d = np.hypot(X-x, Y-y)+1e-3; e = np.exp(-((d-r)/en)**2); f = g*np.cos((d-r)*2*np.pi/L)*e; gx = cv2.Sobel(f, cv2.CV_32F, 1, 0)/8*q; gy = cv2.Sobel(f, cv2.CV_32F, 0, 1)/8*q; R = lambda a: cv2.resize(a, (w, h), interpolation=cv2.INTER_CUBIC); X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); return X+R(gx)*kay*4*S, Y+R(gy)*kay*4*S, R(f)*S
# ---- geçişler
_PAR = {}
def parcalar(tohum=1, n=8, kutu=(-60, -60, W+60, H+60), puruz=16.):                              # n: sayı ya da çekirdek noktaları
    """Kareyi yırtık kenarlı n parçaya böler; komşular birbirine oturur."""
    k = (tohum, n, kutu)
    if k not in _PAR:
        r = _r(51, tohum); x0, y0, x1, y1 = kutu; sabit = not isinstance(n, int); P = np.array(n, float) if sabit else np.stack([r.uniform(x0, x1, n), r.uniform(y0, y1, n)], 1); K = box(*kutu)
        for _ in range(1 if sabit else 3): V = [g.intersection(K) for g in shapely.ops.voronoi_diagram(MultiPoint(P), envelope=K).geoms]; V = [g for g in V if not g.is_empty]; P = np.array([[g.centroid.x, g.centroid.y] for g in V])
        def boz(x, y): f = lambda q: math.sin(x*.021+y*.013+q)+.6*math.sin(x*.047-y*.053+q*2.1)+.35*math.sin(x*.13+y*.11+q*3); return x+puruz*f(1.), y+puruz*f(4.)
        _PAR[k] = [([boz(*p) for p in np.array(g.exterior.segmentize(14.).coords)[:-1]], (g.centroid.x, g.centroid.y)) for g in V]
    return _PAR[k]
def yirt(b, im, S, u, tohum=1, n=8, renk_=KEMIK, dus=None, k=1.):
    """im katmanını parça parça söker. u: 0 (bütün) -> 1; dus(i, (cx,cy), u) -> (dx, dy, açı, yükseklik)."""
    for i, (P, c) in enumerate(parcalar(tohum, n)):
        dx, dy, a, h = dus(i, c, u); p = yol(P, True)
        if abs(dy) > 1500 or abs(dx) > 2300: continue
        b.save(); b.tasi(c[0]+dx, c[1]+dy); b.don(a); b.tasi(-c[0], -c[1])
        q = _p(Color=renk((0, 0, 0), .34*min(1, h/30)), MaskFilter=bul(10+h*.5)); b.C.save(); b.C.translate(-h*.30, h*.45); b.C.drawPath(p, q); b.C.restore()
        b.save(); b.kirp(p); b.koy(im, 0, 0, S*k); b.restore(); kaldir(b, p, h)
        r = _r(52, tohum, i); T = skia.Path(); m = len(P); ac = min(1., u*6)
        for j in range(0, m, 1):
            q0, q1 = P[j], P[(j+1) % m]; ux, uy = q1[0]-q0[0], q1[1]-q0[1]; l = math.hypot(ux, uy)+1e-6; nx, ny = uy/l, -ux/l; z = 1 if (q0[0]-c[0])*nx+(q0[1]-c[1])*ny > 0 else -1; s = r.uniform(5, 24)*ac; v = r.normal(0, .5); T.moveTo(*q0); T.quadTo(q0[0]+(nx*z-ny*v)*s*.5, q0[1]+(ny*z+nx*v)*s*.5+3, q0[0]+(nx*z-ny*v*.4)*s, q0[1]+(ny*z+nx*v*.4)*s+5*ac)
        b.ip(T, renk_, 2.4, ac, 1.8, .5); b.restore()
def birles(alt, ust, mx, my, kalk=0., dh=None):
    """ust Bez'i (saydam) mx,my ile büküp alt'ın üstüne serer. Dönüş: isla'nın beklediği beş dizi."""
    A = alt.dizi() if isinstance(alt, Bez) else list(alt); U = ust.dizi() if isinstance(ust, Bez) else list(ust); o = []; r = lambda a: cv2.remap(a, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0)); S = A[0].shape[1]/W
    c = r(U[0]); al = c[..., 3:4].astype(np.float32)/255.
    for i in range(5):
        if i == 1: a = A[1].astype(np.float32); u = r(U[1].astype(np.float32)); k = np.zeros_like(u); k[..., 0] = al[..., 0]*(kalk+(0 if dh is None else dh/S))/HU; o.append(a*(1-al)+u+k)
        else: u = c if i == 0 else r(U[i]); o.append(np.clip(A[i].astype(np.float32)*(1-al)+u, 0, 255).astype(np.uint8))
    return o
def izgara(S): return np.meshgrid(np.arange(int(round(W*S)), dtype=np.float32)/S, np.arange(int(round(H*S)), dtype=np.float32)/S)
def cephe(S, u, aci=.18, en=230., tohum=0.):
    """Geçen dalganın önü: (maske 0-1, kabarıklık, kayma) alanları; u 0→1 soldan sağa. Arkasında yeni resim kalır."""
    X, Y = izgara(S); ca, sa = math.cos(aci), math.sin(aci); q = X*ca+Y*sa; bas_, son = -en*1.6, W*ca+H*sa+en*1.6; q0 = lerp(bas_, son, u)+34*np.sin(Y*.0062+tohum)+15*np.sin(Y*.015+2+tohum); d = q-q0; m = (d < 0).astype(np.float32); k = np.exp(-((d+en*.12)/(en*.46))**2); return m, k, d
def dalga_gecis(eski, yeni, S, u, aci=.18, boy=54., en=230., tohum=0., yon=1):
    """Dalga geçer, arkasındaki resim değişmiştir. eski, yeni: Bez ya da beş dizi. Dönüş (diziler, dalga)."""
    A = eski.dizi() if isinstance(eski, Bez) else eski; B = yeni.dizi() if isinstance(yeni, Bez) else yeni; m, k, d = cephe(S, u, aci, en, tohum)
    if yon < 0: m, k, d = m[:, ::-1].copy(), k[:, ::-1].copy(), d[:, ::-1].copy()
    m3 = cv2.GaussianBlur(m, (0, 0), 1.1*S)[..., None]; o = [np.where(m3 > .5, b_, a_) if i == 1 else (a_*(1-m3)+b_*m3+.5).astype(np.uint8) for i, (a_, b_) in enumerate(zip(A, B))]
    X, Y = np.meshgrid(np.arange(m.shape[1], dtype=np.float32), np.arange(m.shape[0], dtype=np.float32)); kay = -d/en*k*36*S*yon; return o, (X+kay*math.cos(aci), Y+kay*math.sin(aci), (k*boy*S).astype(np.float32))
def dus_perde(S, u, kat=5, tohum=0.):
    """Tavanından kopan bezin düşüşü: ters harita (hedef -> kaynak) ve kıvrım yüksekliği. u 0→1."""
    X, Y = izgara(S); y0 = u*u*(H+260)+u*(1-u)*90*np.sin(X*.0041+tohum)+u*(1-u)*46*np.sin(X*.011+1+tohum); sik = 1+2.4*u*u; V = (Y-y0)*sik; f = u*(1-u)*4; kv = np.sin(V*.016+1.4*np.sin(X*.004+tohum)); dh = 34*f*(.5+.5*kv)+16*f*np.sin(X*.013+V*.004); U = X+18*f*np.sin(V*.012+X*.002); return (U*S).astype(np.float32), (V*S).astype(np.float32), dh.astype(np.float32)*S
def ip_gez(P, Q, u, sal=0., n=160):
    """P çizgisinin Q çizgisine akışı: nokta nokta yürür, arada ip gibi salınır."""
    A, B = ornek(P, n), ornek(Q, n); v = np.linspace(0, 1, n); g = np.clip(u*1.5-v*.5, 0, 1); g = (g*g*(3-2*g))[:, None]; R = A*(1-g)+B*g; k = 4*g[:, 0]*(1-g[:, 0]); R[:, 1] += sal*k*np.sin(v*9+u*5); R[:, 0] += sal*.5*k*np.cos(v*7+u*4); return R
def yazi(b, m, x, y, boy, col=ALTIN, u=1., mat='sirma', h=14, ara=0., orta=True, font='EBGaramond_500Medium.ttf', kont=None, tohum=1):
    """Nakış yazı: harfler dolgu dikişle dolar (u 0→1)."""
    f = skia.Font(skia.Typeface.MakeFromFile(os.path.join(YER, 'font', font)), boy); G = f.textToGlyphs(m); E_ = [w+ara for w in f.getWidths(G)]; X = x-(sum(E_)-ara)/2 if orta else x; n = len(G); yer_ = []
    for i, (g, w) in enumerate(zip(G, E_)):
        p = f.getPath(g); v = sm(u*(n*.35+1)-i*.35); yer_.append((X, w))
        if p is not None and v > 0 and m[i] != ' ':
            p.offset(X, y); s = p.getBounds(); b.save()
            if v < 1: b.kirp(yol([(s.left()-9, s.top()-9), (lerp(s.left()-9, s.right()+30, v), s.top()-9), (lerp(s.left()-30, s.right()+9, v), s.bottom()+9), (s.left()-9, s.bottom()+9)], True))
            b.parca(p, col, mat, h, boy*.06, boy*.045, aci=1.25, ol=max(.55, boy/210)); b.kordon(p, kont or kar(col, FIL, .4), max(1.8, boy*.018), met=.8, h=1.6); b.restore()
        X += w
    return yer_
def adlik(b, m, x, y, col, u=1., boy=44, h=120):
    """Kişinin adı: kendi renginde kenarlı küçük bez künye. (x, y) künyenin ortası; u açılış."""
    if u <= 0: return
    f = skia.Font(skia.Typeface.MakeFromFile(os.path.join(YER, 'font', 'EBGaramond_500Medium.ttf')), boy); w = f.measureText(m)/2+boy*.55; k = boy*.66; b.save(); b.tasi(x, y); b.olc(max(.02, min(1, u*1.6)), 1); p = egri([(-w-14, -k, 's'), (w+14, -k, 's'), (w, 0, 's'), (w+14, k, 's'), (-w-14, k, 's'), (-w, 0, 's')]); b.parca(p, FIL, 'atlas', h, boy*.18, boy*.11); b.kordon(p, col, boy*.09, h=3); b.restore(); yazi(b, m, x, y+boy*.30, boy, kar(col, SIYAH, .35), max(0, min(1, u*1.5-.5)), mat='atlas', h=h+8, kont=kar(col, SIYAH, .55), tohum=len(m))
__all__ = [n for n in globals() if not n.startswith('__')]
def ustune(A, ust):
    """Beş dizinin üstüne saydam bir Bez serer (bükmeden)."""
    U = ust.dizi() if isinstance(ust, Bez) else ust; o = []; al = U[0][..., 3:4].astype(np.float32)/255.
    for i in range(5):
        if i == 1: o.append(A[1].astype(np.float32)*(1-al)+U[1].astype(np.float32))
        else: o.append(np.clip(A[i].astype(np.float32)*(1-al)+U[i], 0, 255).astype(np.uint8))
    return o
def gecis(eski, yeni, S, u, L0, L1, ust=None, dlg=None, **k):
    """dalga_gecis + ışık harmanı; ust: geçişin üstünde kalan nesne."""
    A, d = dalga_gecis(eski, yeni, S, u, **k); A = A if ust is None else ustune(A, ust); return A, harman(L0, L1, sm(u, .15, .85)), d
__all__ = [n for n in globals() if not n.startswith('__')]
