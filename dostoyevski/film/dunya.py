"""Ortak dünya: önbellek, kamera, ışık halleri, kar, altın çizim, yazı, geçişler."""
from at import *
from saat import *
from uyum import yaprak
def lerp(a, b, u): return a+(b-a)*u
def yay(t, a, b, z=1.1): u = ln(t, a, b); return 1+(z+1)*(u-1)**3+z*(u-1)**2 if u > 0 else 0.
_ON = {}; EN_COK = 16
def onb(ad, S, f, k=1., pay=0):
    a = (ad, S, k, pay, getattr(f, '__module__', ''), getattr(f, '__qualname__', ''))
    if a not in _ON:
        if len(_ON) >= EN_COK: _ON.pop(next(iter(_ON)))
        b = Lake(S*k, W+2*pay, H+2*pay, saydam=True); b.tasi(pay, pay); f(b); _ON[a] = b.resim()
    else: _ON[a] = _ON.pop(a)
    return _ON[a]
def kat(b, ad, f, k=1., a=1., x=0., y=0., pay=0): b.koy(onb(ad, b.S, f, k, pay), x-pay, y-pay, b.S*k, a)
def kamera(b, x, y, z=1., a=0.): b.tasi(W/2, H/2); b.olc(z); b.don(a); b.tasi(-x, -y)
def sahne_isla(b, L): return isla(b, **L)
# ---- ışık halleri
GECE_L = dict(key=(-.3, -.5, .8), kr=(.34, .40, .58), ort=(.20, .23, .34), cila=.25, cx=1500, esik=.9, kos=.5)
GUN_L = dict(key=(.55, -.55, .62), kr=(1.02, .92, .78), ort=(.36, .40, .52), cila=.22, cx=500, esik=.95, kos=.38, parla=.5)
def mum_l(x, y, t, g=1., erim=900, **k):
    q = 1+.035*math.sin(t*11)+.03*math.sin(t*17.3+1)+.02*math.sin(t*5.1); d = dict(key=(-.3, -.5, .8), kr=(.20, .24, .34), ort=(.16, .17, .24), noktalar=[(x+3*math.sin(t*2.3), y, 300, erim, (2.5*g*q, 1.62*g*q, .86*g*q))], cila=.25, cx=1500, esik=.9); d['noktalar'] += k.pop('ek', []); d.update(k); return d
_ISIK0 = dict(key=(-.5, -.65, .65), kr=(1.05, .98, .86), ort=(.30, .33, .42), dikkat=0., varak=(0., 0.), vol=.9, cila=.6, cx=400., poz=1., kos=.45, parla=.6, esik=.8)     # isla() varsayılanları
def harman(a, b, u):
    """İki ışık halinin arası. Yalnız birinde yazan ayar ötekinde varsayılandan başlar; yoksa geçişin ucunda ışık bir karede sıçrıyordu."""
    o = {}
    for k in {**a, **b}:
        p, q = a.get(k, _ISIK0.get(k)), b.get(k, _ISIK0.get(k))
        if k == 'noktalar': p, q = p or [], q or []; o[k] = [(*n[:4], tuple(c*(1-u) for c in n[4])) for n in p if u < 1]+[(*n[:4], tuple(c*u for c in n[4])) for n in q if u > 0]
        elif isinstance(p, tuple): o[k] = tuple(lerp(x, y, u) for x, y in zip(p, q))
        else: o[k] = lerp(p, q, u)
    return o
def cevir(t, t0, y0=1, d=.42):
    """Baş y0 yönünden öteki yöne döner: göz yumulur, baş daralır, ortada yön değişir, açılır. (yön, göz çarpanı, 0-1 ilerleme)"""
    u = ln(t, t0-d/2, t0+d/2); c = math.cos(math.pi*u); return (y0*math.copysign(lerp(.68, 1., abs(c)**.8), c if c else -1), max(.05, 1-1.25*math.sin(math.pi*u)), u) if 0 < u < 1 else (y0 if u <= 0 else -y0, 1., u)
# ---- kar
def kar_yag(b, t, n=120, tohum=1, hiz=60., boy=(1.5, 4.), ruz=-18., a=.9, y1=H+40, x0=-60, x1=W+60):
    r = rg(tohum, 400); X, Y, V, R, F = r.uniform(x0, x1, n), r.uniform(-40, y1, n), r.uniform(.6, 1.3, n), r.uniform(*boy, n), r.uniform(0, 6.3, n); L = []
    for x, y, v, q, f in zip(X, Y, V, R, F): yy = (y+40+hiz*v*t) % (y1+40)-40; xx = x0+(x-x0+ruz*v*t+14*math.sin(t*.9*v+f)) % (x1-x0); q *= min([sm(math.hypot(xx-X_, yy-Y_)/R_, .88, 1.16) for X_, Y_, R_ in b.yuz if R_ > 70] or [1.]); q > .25 and L.append(daire(xx, yy, q))
    if L: p = topla(L); fir(b, p, (250, 250, 255), a); b.kabart(p, 1.6, 1.)
def karyer(b, P, y1=H+60, col=SUT, golge=BUZ, tohum=1, n=9, isilti=60, sar=0):
    """Kar: P sırt noktaları; altı düz. Mavi gölgeli yumuşak tümsekler, tek tük parıltı."""
    Q = ornek(P, 60); p = yol(list(map(tuple, Q))+[(Q[-1][0], y1), (Q[0][0], y1)], True); y0 = Q[:, 1].min(); b.boya(p, col, h=3, kab=30, doku='kar', ton=(0, y0, 0, y1, kar(col, golge, .55))); b.save(); b.kirp(p); r = rg(tohum, 41)
    for i in range(n): x = r.uniform(Q[0][0], Q[-1][0]); y = y0+(y1-y0)*((i+.6)/n)**1.2; L = r.uniform(240, 620); q = ince([(x-L, y+r.uniform(-8, 14)), (x-L*.3, y-r.uniform(6, 26)), (x+L*.4, y-r.uniform(-4, 16)), (x+L, y+r.uniform(0, 20))], r.uniform(16, 44)); q2 = skia.Path(q); q2.offset(0, -r.uniform(16, 30)); [(b.save(), b.tasi(dx, 0), b.sis(q, kar(golge, LAZUR, .22), .42, 13), b.sis(q2, (255, 255, 252), .55, 11), b.restore()) for dx in ((0,) if not sar else (-sar, 0, sar))]
    for i in range(isilti): x, y = r.uniform(Q[0][0], Q[-1][0]), r.uniform(y0+20, y1); (b.altin(daire(x, y, r.uniform(.8, 1.8)), dolu=True, a=.8) if i % 3 == 0 else fir(b, daire(x, y, r.uniform(1., 2.4)), (255, 255, 255), .95))
    b.restore(); b.sis(serit(Q, np.full(len(Q), 8.)), kar(col, (255, 255, 255), .4), .9, 3); return p
# ---- altın çizim: varak telle çizilen düşünce, u ile sırayla belirir
def ciz(b, yollar, u=1., w=2.6, a=1., ust=.45, uc=True):
    """yollar: [yol] ya da [(yol, kalınlık)]; ust: çizgilerin üst üste binme payı."""
    if u <= 0 or a <= 0: return
    n = len(yollar); d = 1/(n*(1-ust)+ust); T = skia.Path()
    for i, p in enumerate(yollar):
        p, k = p if isinstance(p, tuple) else (p, 1.); v = sm(u, i*d*(1-ust), i*d*(1-ust)+d)
        if v <= 0: continue
        q = p
        if v < 1:
            q = skia.Path(); m = skia.PathMeasure(p, False)
            while True:
                L = m.getLength(); m.getSegment(0, L*v, q, True)
                if uc and L > 40: z = m.getPosTan(L*v)[0]; b.isik(daire(z.x(), z.y(), 9*k), (255, 200, 110), .5*a, 5)
                if not m.nextContour(): break
        if k == 1.: T.addPath(q)
        else: b.altin(q, w*k, a)
    b.altin(T, w, a)
def bas_cizgi(x, y, s=1., yon=1, sac=0, sakal=0, egik=0., goz=1., agiz=0.):
    """Altın telle baş (dörtte üç): yalnız çizgi yolları döner."""
    m = skia.Matrix(); m.preTranslate(x, y); m.preRotate(math.degrees(egik)); m.preScale(s*yon, s); E = lambda P, k=False: (lambda p: (p.transform(m), p)[1])(egri(P, k))
    L = [E([(60, -112), (80, -70), (77, -20), (82, 6), (74, 44), (60, 84), (24, 122), (-10, 116), (-48, 84), (-72, 36)]), E([(-74, 30), (-88, 10), (-82, -22), (-70, -14)]), E([(-40, -36), (-10, -44), (24, -34)]), E([(48, -36), (64, -44), (76, -38)]), E([(-28, -10), (-6, -10-10*goz), (16, -8), (-6, -7+4*goz), (-28, -10)]), E([(50, -12), (62, -12-8*goz), (74, -12)]), E([(50, -40), (52, -18), (70, 26), (54, 40), (32, 36)]), E([(10, 70), (34, 74-3*agiz), (58, 68)])]+([E([(12, 71), (34, 76+26*agiz), (57, 69)])] if agiz > .08 else [])
    S_ = [[(-84, -10), (-98, -70), (-70, -140), (0, -170), (60, -146), (76, -100)], [(-84, 0), (-112, -60), (-90, -140), (-20, -178), (50, -164), (84, -110), (40, -124), (-20, -110), (-60, -60)], [(-80, 40), (-120, 0), (-116, -90), (-70, -160), (10, -176), (70, -140), (78, -96)]][sac % 3]; L.append(E(S_)); L.append(E([(-40, -150), (-72, -100), (-82, -40)])); L.append(E([(-20, -160), (30, -140), (66, -108)]))
    if sakal: L.append(E([(-74, 30), (-66, 90), (-20, 150), (20, 160), (56, 128), (76, 50)])); L.append(E([(-30, 90), (-10, 140), (10, 150)])); L.append(E([(30, 92), (34, 130), (24, 154)]))
    return L
# ---- yazı
_YF = {}
def yazi(b, m, x, y, boy, u=1., a=1., orta=True, font='EBGaramond_500Medium.ttf', ara=0., renk_=None):
    """Altın varak yazı; u ile soldan sağa çizilir."""
    f = _YF.setdefault((font, boy), skia.Font(skia.Typeface.MakeFromFile(os.path.join(YER, 'font', font)), boy)); G = f.textToGlyphs(m); E_ = [w+ara for w in f.getWidths(G)]; X = x-(sum(E_)-ara)/2 if orta else x; n = len(G)
    for i, (g, w) in enumerate(zip(G, E_)):
        p = f.getPath(g); v = sm(u*(n*.30+1)-i*.30)
        if p is not None and v > 0 and m[i] != ' ': p.offset(X, y); (b.altin(p, a=a*v, dolu=True, h=2.) if renk_ is None else b.boya(p, renk_, a*v, doku=None, h=1.2, kab=3))
        X += w
# ---- geçiş: ışık bandı geçer; önündeki boya siyah lakeye gömülür, arkasında yeni resmin önce altını, sonra boyası çıkar
def _bant(S, u, aci, en, pay=.12):
    w, h = int(round(W*S)), int(round(H*S)); x, y = np.meshgrid(np.arange(w, dtype=np.float32)/S, np.arange(h, dtype=np.float32)/S); ca, sa = math.cos(aci), math.sin(aci); d = (x-W/2)*ca+(y-H/2)*sa; R = abs(W/2*ca)+abs(H/2*sa); return d-(-R-en+(2*R+2*en)*u), R
def cila_gecis(A, LA, B, LB, S, u, aci=.35, en=520., merkez=None, ters=False):
    """A ve B: Lake (ya da beş dizi). u 0-1. merkez=(x,y): bant oradan halka halka açılır."""
    A = A.dizi() if isinstance(A, Lake) else A; B = B.dizi() if isinstance(B, Lake) else B
    if merkez is None: d, _ = _bant(S, u, aci, en)
    else:
        h, w = A[0].shape[:2]; x, y = np.meshgrid(np.arange(w, dtype=np.float32)/S-merkez[0], np.arange(h, dtype=np.float32)/S-merkez[1]); r = np.sqrt(x*x+y*y); R = math.hypot(max(merkez[0], W-merkez[0]), max(merkez[1], H-merkez[1])); d = r-(-en+(R+2*en)*u) if not ters else (-r+R)-(-en+(R+2*en)*u)
    q = np.clip(-d/en+.5, 0, 1)                                                             # 0: A'nın bölgesi, 1: B
    s = lambda a, b: (lambda v: v*v*(3-2*v))(np.clip((q-a)/(b-a), 0, 1))[..., None]
    ka, kb, ga, gb = 1-s(.0, .40), s(.55, 1.), 1-s(.35, .62), s(.38, .62); f = lambda a: a.astype(np.float32)
    C = np.empty_like(A[0]); L = np.array([*LAKE, 255], np.float32); C[:] = np.where(q[..., None] < .5, f(A[0])*ka+L*(1-ka), f(B[0])*kb+L*(1-kb)); Hh = np.where(q[..., None] < .5, f(A[1])*ka, f(B[1])*kb).astype(np.float16)
    G = [np.clip(f(A[i])*(ga if i == 2 else ka)+f(B[i])*(gb if i == 2 else kb), 0, 255).astype(np.uint8) for i in (2, 3, 4)]; G[0][..., 0] = np.clip(G[0][..., 0]*(1+1.2*np.exp(-((q-.5)/.16)**2)), 0, 255).astype(np.uint8)
    return isla([C, Hh, *G], **harman(LA, LB, sm(u, .15, .85)))
def goz_kirp(t, tohum=1, ara=3.6):
    """Doğal göz kırpma: 1 açık."""
    k = math.floor(t/ara); r = rg(tohum, int(k)+50); q = k*ara+r.uniform(.6, ara-.6); d = abs(t-q); return 1-.96*max(0., 1-(d/.10)**2) if d < .10 else 1.
def nefes(b, x, y, t, s=1., yon=1, a=.5, sure=3.4, tohum=1):
    """Ağızdan çıkan buhar."""
    v = (t % sure)/sure; r = rg(tohum, int(t//sure))
    if v < .75:
        u = v/.75
        for i in range(6): q = max(0, u-.06*i); b.sis(daire(x+yon*s*(10+q*130+r.uniform(-8, 8)*u), y+s*(-q*46+14*math.sin(i*2+t)), s*(7+38*q)*(1-.06*i), s*(5+26*q)), (232, 240, 250), a*.30*math.sin(math.pi*min(1, u*1.02))*(1-.1*i), s*(5+16*q))
def dizi_sar(b, ad, f, cx, z=1.):
    """Yan yana dizilen sonsuz katman: f 2048 px'te bir kendini yineler (kenarlar -64 ve 1984)."""
    for i in range(int(math.floor((cx-960/z-64)/2048)), int(math.floor((cx+960/z+64)/2048))+1): kat(b, ad, f, 1., x=2048*i, pay=67)                  # 3 px bindirme: ek yeri ince çizgi gibi görünmesin
def cicekli_dal(b, x, y, a, L, tohum, u=1., t=0., s=1.):
    """Çiçek açan ince dal: u ile uzar, sonra çiçeklenir."""
    if u <= 0: return
    r = rg(tohum, 131); b.save(); b.tasi(x, y); b.don(a+.012*math.sin(t*1.1+tohum)); b.olc(s); v = sm(u, 0, .6); kv = r.uniform(-.16, .16); Q = ornek([(0, 0), (L*.33, L*kv), (L*.66, L*kv*1.4), (L, L*kv*.6)], 40)[:max(3, int(40*v))]; D = [kalem(Q, 9, 2.5)]; C = []
    for i in range(9):
        j = 5+int(i*3.7)
        if j >= len(Q)-1: break
        k = 1 if i % 2 else -1; l = L*r.uniform(.10, .20)*sm(v, j/40, j/40+.25); aa = k*r.uniform(.5, .95); e = Q[j]+[math.cos(aa)*l, math.sin(aa)*l]; D.append(kalem([Q[j], (Q[j]+e)/2+[0, k*4], e], 4.5, 1.6)); C += [(e, i), ((Q[j]+e)/2, i+9)]+([(Q[j], i+18)] if i % 2 else [])
    b.boya(topla(D), rgb('5a3a2a'), h=2, kab=5, doku=None); b.altin(topla([kalem(Q-[0, 2.4], 2, .8)]), a=.8, dolu=True, h=.2)
    for (cx, cy), i in C:
        w = sm(u, .35+.012*i, .62+.012*i)
        if w <= 0: continue
        q = r.uniform(size=4); R = (15+9*q[0])*(1+1.9*(w-1)**3+.9*(w-1)**2); b.boya(yaprak(cx, cy, q[1]*6.3, R*2.3, R*.42), rgb('8fc05a'), h=1.5, kab=5, doku=None); P = topla([yaprak(cx, cy, q[2]*6.3+k*2*math.pi/5, R*1.15, R*.50) for k in range(5)]); b.boya(P, rgb('fdf3ee'), h=2.6, kab=7, doku=None, ton=('r', cx, cy, R*1.1, rgb('f2a8b4'))); b.altin(daire(cx, cy, R*.2), dolu=True, h=3); [b.altin(ince([(cx, cy), (cx+R*.55*math.cos(q[2]*6.3+.6+k*2.1), cy+R*.55*math.sin(q[2]*6.3+.6+k*2.1))], 1.4), a=.8, dolu=True) for k in range(3)]
    b.restore()
__all__ = [n for n in globals() if not n.startswith('__')]
