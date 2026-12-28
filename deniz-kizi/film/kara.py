"""Kara: elbiseli kız, merdiven, sarnıç; adımın altında açılan kesikler."""
from dunya import *; from dunya import _d, _pen
from kisi import kol, bas_yan, sac, insan, PRENS, boyun, kiz_on, don
MAVI = PRENS['ust']; MER = rgb('f2ead9'); MER2 = rgb('d9cdb8'); GELR = rgb('c9dfe8'); KIZ2 = dict(sacr=((92, 56, 40), (66, 38, 30)))
def ayak(c, x, y, s, yon=1, h=4., a=0.): c.save(); c.translate(x, y); c.rotate(D2(a)); c.scale(yon*s, s); kagit(c, egri([(-10, -34, 's'), (8, -34, 's'), (11, -13), (30, -6), (36, 0, 's'), (-10, 0, 's'), (-13, -12)], True, 1.), AK, h); c.restore()
def kiz(c, x, y, s=1., yon=1, t=0., ay=((-13, 0), (13, 0)), sal=0., etr=AK, ust=MERCAN, L=235, sac_=None, en=196, boy=200, h=5., aya=(0, 0), **k):
    """Elbiseli kız, yandan; ay: ayak yerleri (x,y), yalın ayak."""
    for i, (ax, ay_) in enumerate(ay): ayak(c, x+yon*ax*s, y+ay_*s, s*.92, yon, h*.6, aya[i])
    return insan(c, x, y, s, yon, t, **{**dict(ust=ust, etek=(etr, en, boy, sal), sactur='uzun', sac_={**dict(L=L, n=12, a0=1.95+.5*abs(sal)), **(sac_ or {})}, sacr=(ALTIN, BAL), kolr=ust, h=h, gul=.3, yanak=.55), **k})
def gelin(c, x, y, s=1., yon=-1, t=0., sal=0., tac=True, h=5., **k): return insan(c, x, y, s, yon, t, **{**dict(ust=GELR, etek=(GELR, 205, 205, sal), kusak=rgb('5f86b5'), yaka=AK, sactur='uzun', sac_=dict(L=190, n=10), kolr=GELR, tac=tac, h=h, gul=.5, **KIZ2), **k})
def merdiven(c, y0=905, n=9, ad=60, w0=820, dw=40, isik=1., golg=(30, 34, 70)):
    """Önden merdiven: aşağıdaki basamak en geniş."""
    for k in range(n-1, -1, -1):
        y = y0-ad*k; w = w0-dw*k; f = lambda q: kar(kar(q, golg, .72*(1-isik)), golg, .05*k); kagit(c, yol([(960-w, y-ad*.42), (960+w, y-ad*.42), (960+w, y+ad*.62), (960-w, y+ad*.62)], True), f(MER2), 9); kagit(c, yol([(960-w-14, y-ad*.55), (960+w+14, y-ad*.55), (960+w+14, y-ad*.05), (960-w-14, y-ad*.05)], True), f(MER), 5)
def konak(c, y, isik=1., golg=(30, 34, 70), s=1., pencere=0.):
    """Merdivenin tepesindeki beyaz sarayın cephesi."""
    f = lambda q: kar(q, golg, .72*(1-isik)); kagit(c, _d(960-520*s, y-330*s, 960+520*s, y+10), f(rgb('fbf3e2')), 12); kagit(c, yol([(960-560*s, y-326*s), (960-470*s, y-420*s), (960+470*s, y-420*s), (960+560*s, y-326*s)], True), f(rgb('d9755a')), 9)
    for i in range(7): x = 960+(i-3)*142*s; w, h_ = 84*s*(1.25 if i == 3 else 1), 230*s*(1.08 if i == 3 else 1); p = _pen(x, y+4, w, h_); kagit(c, p, f(rgb('e6d5b6')), 0); p2 = _pen(x, y+4, w*.80, h_*.90); c.drawPath(p2, boya(kar(f(rgb('6f86a8') if i != 3 else rgb('8a5a3c')), rgb('ffcf7a'), pencere*(1 if i in (1, 4, 5) else .2)))); golge(c, p2, 0)
def sise(c, x, y, a, s, col=rgb('bfe9a0'), dolu=1.):
    c.save(); c.translate(x, y); c.rotate(D2(a)); c.scale(s, s); parla(c, 0, 0, 90, col, .55*dolu); kagit(c, egri([(-9, -46, 's'), (9, -46, 's'), (8, -20), (24, 4), (22, 30), (0, 38), (-22, 30), (-24, 4), (-8, -20)], True), rgb('dff2ee'), 6); (c.drawPath(egri([(-17, 6), (17, 6), (17, 26), (0, 32), (-17, 26)], True), duz(col)) if dolu > .05 else None); kagit(c, _d(-8, -58, 8, -44, 3), rgb('9a6a45'), 3); c.restore()
def bosluk(c, P, a=1., w=30.):
    """Şeridin çıkması gereken yer: yalnız kesik kesik kenar çizgisi."""
    if a <= .01 or len(P) < 5: return
    P = np.asarray(P, float); d = np.gradient(P, axis=0); d /= np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-6)[:, None]; N = np.stack([-d[:, 1], d[:, 0]], 1); c.drawPath(serit(P, w), duz((255, 255, 250), .42*a)); k = kalem(rgb('35506e'), 3.4, .95*a); k.setPathEffect(skia.DashPathEffect.Make([14, 10], 0)); [c.drawPath(yol(P+N*z*w*.5), k) for z in (-1, 1)]
