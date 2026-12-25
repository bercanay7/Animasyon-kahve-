"""Bütün sahnelerin ortak parçaları: kamera, önbellek, çatlak, kenardaki pul, akan boya, çok gözlü karanlık."""
from yazi import *; from saat import *; import functools
hat = lambda t, a, b: min(1., max(0., (t-a)/(b-a))); yum_ = lambda t, a, b: ss(hat(t, a, b)); gir = lambda u: 1-(1-min(1., max(0., u)))**3; kar = lambda a, b, u: a+(b-a)*u
def esnek(u, k=1.7): u = min(1., max(0., u))-1; return u*u*((k+1)*u+k)+1
def bellek(f):
    d = {}
    @functools.wraps(f)
    def g(*a):
        if a not in d: d[a] = f(*a)
        return d[a]
    return g
def kam(c, cx=W/2, cy=H/2, z=1., p=1.): s = 1+(z-1)*p; return c.yer(W/2-((cx-W/2)*p+W/2)*s, H/2-((cy-H/2)*p+H/2)*s, s)
def zemin(c, a, b, w=W, h=H): c.gecis(kutu(-w, -h, w*2, h*2), (0, 0), (0, h), R(a) if isinstance(a, str) else a, R(b) if isinstance(b, str) else b)
def yildiz(c, x, y, r, rot=0., ton=ALTIN, n=8): c.yaldizli(cok([(x+(r if i % 2 == 0 else r*.42)*math.cos(rot+i*math.pi/n), y+(r if i % 2 == 0 else r*.42)*math.sin(rot+i*math.pi/n)) for i in range(2*n)]), ton, max(2.5, r*.16))
class Cizgi(Cam):
    """aynı çizimin kazıma hâli: boya kara, çizgi folyo"""
    def dol(s, q, r): Cam.dol(s, q, R('0B0809'))
    def gecis(s, q, *a): Cam.dol(s, q, R('0B0809'))
    def yal(s, q, ton=ALTIN): Cam.dol(s, q, R('0B0809'))
    def allik(s, *a): pass
    def cz(s, q, w=6., r=SIYAH, uc=.25, ucb=.25, n=None):
        o = skia.Path(); p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=max(1.6, w*.42), StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join); p.getFillPath(q, o); s.B.drawPath(o, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kClear)); s.Y.drawPath(o, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*ALTIN, 1.)))
def parca(q, u0, u1): m = skia.PathMeasure(q, False); d = skia.Path(); L = m.getLength(); m.getSegment(L*u0, L*u1, d, True); return d, (lambda e: (e.x(), e.y()))(m.getPosTan(L*u1)[0])
# ---- çatlak: taçtan sağ üst köşeye; G07'de aşağı da yürür
def _catla(P, tohum, sap=10, n=5):
    g = np.random.default_rng(tohum); P = [np.array(p, float) for p in P]
    for k in range(n):
        Q = [P[0]]
        for a, b in zip(P, P[1:]): d = b-a; N = np.array([-d[1], d[0]])/(np.linalg.norm(d)+1e-6); Q += [(a+b)/2+N*g.normal(0, sap/(2.6**k))+d*g.uniform(-.12, .12), b]
        P = Q
    return np.array(P)
CATLAK = [(_catla([(1010, 262), (1330, 205), (1600, 150), (1930, 28)], 3, 26), 0., 1.), (_catla([(1010, 262), (930, 300), (868, 378)], 5, 9, 4), 0., .35), (_catla([(1326, 206), (1450, 300), (1530, 420)], 8, 14, 4), .3, .75), (_catla([(1600, 150), (1560, 60), (1580, -10)], 9, 10, 4), .5, .9)]
CATLAK2 = [(_catla([(868, 378), (760, 560), (610, 760), (420, 1090)], 12, 26), 0., 1.), (_catla([(760, 560), (560, 600), (330, 690), (-10, 720)], 15, 22), .3, 1.)]
def catlak(im, u, u2=0., isik=(0, 0), guc=1.):
    """görüntünün en üstünde: iki yanı hafif kayan, ışıkta parlayan kırık"""
    if u <= 0: return im
    A = np.zeros((PH, PW), f32); E_ = np.zeros((PH, PW), f32)
    for K, uu in ((CATLAK, u), (CATLAK2, u2)):
        for P, a, b in K:
            v = min(1., max(0., (uu-a)/(b-a)))
            if v <= 0: continue
            Q = P[:max(2, int(len(P)*v))]*OLC; L = np.linspace(0, 1, len(Q)); k = 16; kg = 1+.9*max(0., guc-.4)/.6
            for i in range(len(Q)-1): kal = (1.5-1.0*L[i] if K is CATLAK and P is CATLAK[0][0] else 1.1); cv2.line(A, tuple(int(q*k) for q in Q[i]), tuple(int(q*k) for q in Q[i+1]), 1., max(1, round(2.0*kal*kg*OLC)), cv2.LINE_AA, 4); cv2.line(E_, tuple(int((q+3*OLC)*k) for q in Q[i]), tuple(int((q+3*OLC)*k) for q in Q[i+1]), 1., max(1, round(2.6*kal*kg*OLC)), cv2.LINE_AA, 4)
    n = gurultu(77, 40)*.5+.5; par = (.42+.35*np.clip(n+isik[0]*.6, 0, 1.4))*guc; h = cv2.GaussianBlur(A, (0, 0), 5*OLC); X, Y = izgara()
    if h.max() > 0: k = np.clip(cv2.GaussianBlur(A, (0, 0), 9*OLC)*9, 0, 1); im = cv2.remap(im, (X+k*3.0)*OLC, (Y-k*2.2)*OLC, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return im*(1-.55*E_*guc)[..., None]+(A*par*1.25+h*.55*par)[..., None]*np.array([.96, 1., 1.], f32)
# ---- kenarda büyüyen pul
def _pullar():
    g = np.random.default_rng(21); L = []; s = 32.
    for sira in range(3):
        d = 6+sira*21; cev = [((x, H-d), -math.pi/2) for x in np.arange(-20+(sira % 2)*s/2, W+20, s)]+[((W-d, y), math.pi) for y in np.arange(H-30-(sira % 2)*s/2, 0, -s)]+[((x, d), math.pi/2) for x in np.arange(W+20-(sira % 2)*s/2, -20, -s)]+[((d, y), 0.) for y in np.arange(20+(sira % 2)*s/2, H, s)]
        for (x, y), a in cev: u = math.hypot(x-0, (y-H)*1.1)/2300*.70+sira*.30+g.uniform(-.10, .10)+(.10*math.sin(x*.004+1)+.08*math.sin(y*.006)); L.append((max(.0, u), x, y, a, sira, int(g.integers(0, 9)), g.uniform(.9, 1.12)))
    m = max(q[0] for q in L); return sorted([(q[0]/m,)+q[1:] for q in L], key=lambda q: -q[4])
PULLAR = _pullar()
def pul_boyu(t):
    """0..1: B'de başlar, D09'da çevreyi tutar"""
    return float(np.interp(t, [B['B']+3, B['C'], B['C']+20, B['D'], Z['D09'][0], Z['EL2'][0]-.3, Z['EL2'][0]+1.5, Z['EL2'][1], B['I'], SON], [0, .015, .04, .075, .19, .25, .66, .72, .85, 1.]))
def kenar(c, u, parla=0., t=0.):
    """parla 0..1: pulların üstünden geçen ışık"""
    for e, x, y, a, sira, r, k in PULLAR:
        v = min(1., max(0., (u*1.04-e)*16))
        if v <= 0: continue
        with c.yer(x, y, k*esnek(v)*.80, a):
            q = egri([(-14, -19), (8, -20), (27, 0), (8, 20), (-14, 19)], True, 1.)
            if r in (0, 5): c.yal(q, ALTIN)
            else: c.dol(q, (ZUMRUT, R('0E4A52'), YESIL, R('12355F'), ZUMRUT, YESIL, R('0F5A4E'), R('174A74'), ZUMRUT)[r])
            c.cz(q, 5.); c.cz(egri([(-6, 0), (14, 0)], False, 1.), 2.6, R('57B98C') if r not in (0, 5) else SIYAH)
            if parla > 0: f = parla*max(0., math.cos((math.atan2(y-H/2, x-W/2)-parla*0-t*5.))); f > .1 and (c.yal(q, (1., .86, .45)), c.cz(q, 4.))
# ---- akan kırmızı
AKINTI = [(1138, 240, .3, 15, .8), (1240, 222, .1, 28, 1.15), (1352, 202, .7, 17, .7), (1430, 188, .35, 22, .95), (1560, 158, .15, 30, 1.2), (1668, 126, .9, 16, .75), (1762, 92, .5, 24, 1.05), (1850, 58, 1.1, 18, .85)]
def akan(c, t, duzey=None, hiz=1., faz=0.):
    """t: sızmanın başından beri; duzey: dipteki boyanın üst kenarı (y)"""
    kr, par = R('C01A1E'), R('F0685E')
    for i, (x, y, g, w, h) in enumerate(AKINTI):
        s = (t-g)*hiz*h
        if s <= 0: continue
        uz = 34*s+155*max(0., s-.5)**1.25+16*math.sin(s*3.1+i)*min(1, s); a = min(1., s*2.2); q = egri([(x-3, y-4), (x-w*.34*a, y+10), (x-w*.26*a, y+uz*.5), (x-w*.5*a, y+uz-w*.5), (x, y+uz+w*.35), (x+w*.5*a, y+uz-w*.5), (x+w*.26*a, y+uz*.5), (x+w*.34*a, y+10), (x+3, y-4)], True, .8); c.dol(q, kr); c.cz(q, 4.5, R('5E0A10')); c.cz(egri([(x-w*.16*a, y+20), (x-w*.12*a, y+uz*.6), (x-w*.24*a, y+uz-w*.6)], False, .8), 3.4, par, uc=.2, ucb=.6)
    if duzey is not None and duzey < H+20: P = [(x, duzey+9*math.sin(x*.009+t*1.7+faz)+6*math.sin(x*.023-t*2.3)+-10*math.exp(-((x-1240)/60)**2)-10*math.exp(-((x-1560)/60)**2)) for x in range(-40, W+60, 40)]; c.dol(cok(P+[(W+60, H+60), (-60, H+60)]), kr); c.cz(cok(P, False), 7, R('5E0A10'), uc=1, ucb=1); c.cz(cok([(a, b+14) for a, b in P], False), 4, par, uc=1, ucb=1)
# ---- resmin resme dönüşmesi (yaş boya)
def donus(a, b, s, A=(960, 540, 300), B_=(960, 540, 300), burgu=1.6, tarak=26., tohum=51, yay=700., yum=7.):
    """a resmi b'ye akar: A (x, y, yarıçap) a'daki parçadır, B_ onun b'de olacağı yer. burgu: boyanın dönüşü (radyan), tarak: ebru tarağı gibi dalga"""
    e = ss(s); X, Y = izgara(); cx, cy = kar(A[0], B_[0], e), kar(A[1], B_[1], e); r = math.exp(kar(math.log(A[2]), math.log(B_[2]), e)); dx, dy = X-cx, Y-cy; d = np.hypot(dx, dy)
    def al(L, Q, th, am):
        g = th*np.exp(-(d/yay)**1.4); co, si = np.cos(g), np.sin(g); k = Q[2]/r; x, y = Q[0]+(dx*co-dy*si)*k, Q[1]+(dx*si+dy*co)*k
        if am > .2: x, y = x+am*np.sin(y/83.+1.3)+am*.5*np.sin(y/37.), y+am*.8*np.sin(x/97.)+am*.4*np.sin(x/41.+2)
        ic = np.clip(np.minimum(np.minimum(x, W-x), np.minimum(y, H-y))/26+.5+kn, 0, 1); x, y = (x*OLC).astype(f32), (y*OLC).astype(f32); return tuple(cv2.remap(q, x, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) for q in L), ic
    kn = gurultu(tohum+3, 40)*1.1; bir = np.ones((PH, PW), f32); th0, th1 = burgu*e**1.4, -burgu*(1-e)**1.4; La, ia = al(a, A, th0, tarak*e) if s < .98 else (a, bir); Lb, ib = al(b, B_, th1, tarak*(1-e)) if s < 1 else (b, bir)
    g = 2.2*burgu*np.exp(-(d/yay)**1.4); n = gurultu(tohum, 80); co, si = np.cos(g*(e-.5)), np.sin(g*(e-.5)); n = cv2.remap(n, ((cx+dx*co-dy*si)*OLC).astype(f32), ((cy+dx*si+dy*co)*OLC).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)
    m = np.clip((e*2.1-.55-d/2300*min(1., yum/7)+n*.13-.5)*yum+.5, 0, 1) if yum < 7 else np.clip((e*2.1-.55-d/2300+n*.13)*7, 0, 1); m = np.where(ib >= ia, 1-(1-m*ib)*(1-(1-ia)*ib), m*ib+0*ia).astype(f32); return karis(Lb, La, m)      # resmin bittiği yerde öbürü görünür
class Kayit(Cam):
    """çizimin çizgilerini toplar (cama düşen yerleriyle)"""
    def __init__(s): super().__init__(); s.L = []
    def dol(s, *a): pass
    gecis = yal = allik = dol
    def cz(s, q, w=6., *a, **k):
        M = s.B.getTotalMatrix(); p = skia.Path(q); p.transform(M); m = skia.PathMeasure(p, False)
        while True:
            L = m.getLength()
            if L > 30*OLC: n = max(4, int(L/OLC/16)); s.L.append((np.array([[(lambda e: (e.x()/OLC, e.y()/OLC))(m.getPosTan(L*i/(n-1))[0]) for i in range(n)]])[0], w*M.getScaleX()/OLC, L/OLC))
            if not m.nextContour(): break
