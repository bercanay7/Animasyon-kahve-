"""Deniz altı: ışıklı su yaprakları, yosun, mercan, kabarcık, bahçe, saray. Yakın kat koyu, uzak kat aydınlık (ışık yukarıdan ve arkadan)."""
from kisi import *; from kagit import _K
def gurlu(n, tohum, oct_=4):
    r = np.random.default_rng(tohum); x = np.linspace(0, 1, n); y = np.zeros(n)
    for k in range(oct_): f = 1.6*1.9**k; y += np.sin(x*f*6.283+r.uniform(0, 6.3))*r.uniform(.6, 1)/1.75**k
    return y/1.9
def su_kati(c, y0, gen, tohum, col, h=16, t=0., sag=0., isik=None, alt=True, x0=-80, x1=W+80, sal=1.):
    """Üst kenarı dalgalı, ekran boyu yaprak."""
    n = 46; x = np.linspace(x0, x1, n); y = y0+gen*gurlu(n, tohum)+sal*5*np.sin(x/310.+t*.7+tohum)+sag*(x-960)/960.; P = list(zip(x, y))+[(x1, y0+1500, 's'), (x0, y0+1500, 's')] if alt else list(zip(x, y))+[(x1, -160, 's'), (x0, -160, 's')]
    P[0] = (*P[0], 's'); P[n-1] = (*P[n-1], 's'); kagit(c, egri(P, True, 1.), col, h, isik=isik)
def oyuk(cx, cy, rx, ry, tohum, piril=.16, t=0., n=30):
    """Kayalık ağzı: düzensiz kapalı eğri."""
    a = np.linspace(0, 2*np.pi, n, endpoint=False); r = np.random.default_rng(tohum); f = 1+piril*(.6*np.sin(3*a+r.uniform(0, 6))+.45*np.sin(5*a+r.uniform(0, 6)+t*.12)+.35*np.sin(9*a+r.uniform(0, 6))+.2*np.sin(14*a+r.uniform(0, 6))); s = np.abs(np.cos(a))**.8*np.sign(np.cos(a)); q = np.abs(np.sin(a))**.8*np.sign(np.sin(a)); return egri(list(zip(cx+rx*f*s, cy+ry*f*q)), True, 1.)
def cerceve(c, cx, cy, rx, ry, tohum, col, h=30, t=0., isik=None): p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(-200, -200, W+200, H+200)); ekle(p, oyuk(cx, cy, rx, ry, tohum, t=t)); kagit(c, p, col, h, isik=isik, kenar=1.4)
def yosun(c, x, y, L, t=0., col=PETROL, tohum=0, en=26., n=9, h=8., eg=0., tur=0, sal=.10):
    """tur 0: çift yapraklı dal, 1: düz kurdele, 2: yelpaze dal."""
    r = np.random.default_rng(tohum+100); u = np.linspace(0, 1, 30); f = -math.pi/2+eg*u+sal*u*np.sin(2.6*u-t*1.1+tohum)*1.6+r.uniform(-.05, .05); X = x+np.cumsum(np.cos(f))*L/30; Y = y+np.cumsum(np.sin(f))*L/30
    if tur == 1: w = en*(.35+.65*np.sin(np.pi*np.clip(u*.96+.02, 0, 1))**.6)*(1+.22*np.sin(u*L/16.)); p = serit(np.stack([X, Y], 1), w); ekle(p, serit(np.stack([X, Y], 1)[3:26], w[3:26]*.14)); kagit(c, p, col, h); return
    q = skia.Path()
    for i in range(1, n+1):
        k = int(29*(.10+.88*i/n)); b = f[k]; l = L*(.26 if tur == 0 else .34)*(1-.55*i/n)
        for z in (-1, 1): p = yaprak(X[k], Y[k], b+z*(.80 if tur == 0 else .55)+.05*math.sin(t*1.3+i), l, l*(.20 if tur == 0 else .11), -.16*z); q.addPath(p)
    q.addPath(yaprak(X[27], Y[27], f[28], L*.12, L*.03)); q.addPath(serit(np.stack([X, Y], 1), np.linspace(L*.030, L*.010, 30))); q.setFillType(skia.PathFillType.kWinding); q = skia.Simplify(q) or q; kagit(c, q, col, h)
def mercan_dal(x, y, L, a, k, r, w):
    """Dallanan mercan: yol listesi."""
    if k == 0 or L < 9: return [skia.Path().addCircle(x, y, w*.62)]
    e = a+r.uniform(-.10, .10); x1, y1 = x+math.cos(e)*L, y+math.sin(e)*L; O = [serit([(x, y), ((x+x1)/2+r.uniform(-3, 3), (y+y1)/2), (x1, y1)], [w, w*.86, w*.78])]
    for z in ((-1, 1) if r.random() > .22 else (-1, 0, 1)): O += mercan_dal(x1, y1, L*r.uniform(.66, .84), e+z*r.uniform(.34, .62), k-1, r, w*.78)
    return O
def mercan(c, x, y, L, col=MERCAN, tohum=0, h=7., k=5, w=15., a=-math.pi/2, S=1.):
    ad = ('mercan', tohum, round(L), k, round(w), round(a, 2))
    if ad not in _K: 
        q = skia.OpBuilder(); [q.add(p, skia.PathOp.kUnion_PathOp) for p in mercan_dal(0, 0, L, a, k, np.random.default_rng(tohum), w)]; _K[ad] = q.resolve()
    c.save(); c.translate(x, y); kagit(c, _K[ad], col, h); c.restore()
def kabarcik(c, x, y, r, a=.9): p = skia.Path().addCircle(x, y, r); p.addCircle(x, y, r*.72); p.setFillType(skia.PathFillType.kEvenOdd); golge(c, p, 4, .6*a); c.drawPath(p, boya(KOPUK, a)); c.drawPath(yaprak(x-r*.42, y-r*.10, -1.0, r*.5, r*.12), duz(AK, a))
def kabarciklar(c, t, n=14, tohum=3, x0=0, x1=W, hiz=60., col=None, ac=1.):
    r = np.random.default_rng(tohum)
    for i in range(n): x, y0, q, f = r.uniform(x0, x1), r.uniform(0, H+100), r.uniform(4, 15), r.uniform(0, 6.3); v = hiz*(.6+q/18); y = (y0-t*v) % (H+120)-60; kabarcik(c, x+11*math.sin(t*1.3+f), y, q, .85*ac)
def cicek(c, x, y, r, a=0., col=MERCAN, ic=MERK, n=7, h=5., ac=1.):
    """Kesme çiçek: çift kat yaprak."""
    for k, (rr, cc) in enumerate(((1., col), (.62, kar(col, ic, .45)))):
        p = skia.Path()
        for i in range(n): b = a+k*.4+i*2*math.pi/n; p.addPath(yaprak(x+math.cos(b)*r*.1, y+math.sin(b)*r*.1*ac, math.atan2(math.sin(b)*ac, math.cos(b)), r*rr*math.hypot(math.cos(b), math.sin(b)*ac), r*rr*.30))
        p.setFillType(skia.PathFillType.kWinding); kagit(c, p, cc, h*(1-.3*k))
    kagit(c, skia.Path().addCircle(x, y, r*.16), ALTIN, 3)
def gunes_su(c, x, y, r, t=0., col=(ALTIN, SEFT, KREM), a=1.):
    """Suyun üstünden görünen güneş: iç içe dalgalı kâğıt halkalar."""
    for k, (rr, cc) in enumerate(((1.75, col[0]), (1.32, col[1]), (.92, col[2]))):
        n = 28; b = np.linspace(0, 2*np.pi, n, endpoint=False); q = r*rr*(1+.045*np.sin(5*b+t*.7+k)+.03*np.sin(9*b-t*.9+2*k)); kagit(c, egri(list(zip(x+q*np.cos(b), y+q*np.sin(b))), True, 1.), cc, 8, a)
def isinlar(c, x, y, t=0., n=7, col=KOPUK, a=.16, L=1500., yay_=1.5, a0=math.pi/2):
    for i in range(n): b = a0+((i+.5)/n-.5)*yay_+.03*math.sin(t*.5+i*1.7); e = .030+.018*math.sin(i*2.1+t*.4); p = yol([(x+math.cos(b-e)*60, y+math.sin(b-e)*60), (x+math.cos(b+e)*60, y+math.sin(b+e)*60), (x+math.cos(b+e)*L, y+math.sin(b+e)*L), (x+math.cos(b-e)*L, y+math.sin(b-e)*L)], True); c.drawPath(p, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x, y), L*.8, [renk(col, a*(1+.4*math.sin(t*.8+i*2.3))), renk(col, 0)])))
