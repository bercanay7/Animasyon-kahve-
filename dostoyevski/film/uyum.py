"""Otağ motoru için yazılmış çizimleri (at) lake boyasıyla çizen köprü."""
from esya import *
def _r(*a): return np.random.default_rng(list(int(q) for q in a))
def ton4(c): return [kar(c, (12, 6, 8), .55), kar(c, (12, 6, 8), .25), c, kar(c, (255, 236, 200), .30)]
SIYAH, KIZIL, KEMIK = rgb("1b1620"), rgb("b3202a"), rgb("efe2c2")
def yaprak(x, y, a, L, en, kiv=0.):
    ca, sa = math.cos(a), math.sin(a); f = lambda u, v: (x+(u*ca-v*sa), y+(u*sa+v*ca)); p = skia.Path(); p.moveTo(x, y); u = f(L, kiv*L); p.cubicTo(*f(L*.28, -en), *f(L*.72, -en*.8+kiv*L*.6), *u); p.cubicTo(*f(L*.72, en*.8+kiv*L*.6), *f(L*.28, en), x, y); p.close(); return p
def parca(s, p, col, mat='bez', h=5., kab=10., kabH=4., aci=.6, ol=1., a=1., ton=None, kal=1., pay=0., iz=0., kay=(0, 0), dokuH=1.):
    if mat == 'sirma': s.altin(p, dolu=True, a=a, h=2); return
    s.boya(p, col, a, 'tem' if mat == 'kadife' else 'duz', aci, .7, ton, 0., max(0., kabH*.42), kab*1.3); (None if mat == 'kadife' and kabH in (8, 36) else s.C.drawPath(p, kalemle(skia.Paint(AntiAlias=True, Color=renk(kar(col, (12, 6, 8), .7), .55*a)), 1.6)))
def ip(s, p, col, w=2.4, a=1., hh=1.6, sat=.5, met=0., yon=None): s.altin(p, w, a) if met > .5 else s.cizgi(p, col, w, a, .2)
def kordon(s, p, col, w=6., a=1., met=1., h=2.4, koyu=.45): s.altin(p, w*.5, a) if met > .5 else (s.cizgi(p, kar(col, (12, 6, 8), .5), w, a, .5), s.cizgi(p, kar(col, (255, 230, 200), .2), w*.4, a, 0))
def kivr(s, P, w, g, kirp=None, sol=.6): s.save(); (s.kirp(kirp) if kirp is not None else None); s.sis(ince(P, w), (10, 6, 8), .35, w*.3); s.restore()
Lake.parca, Lake.ip, Lake.kordon, Lake.kivrim = parca, ip, kordon, kivr
_boya = Lake.boya
def killar(b, K, U, tonlar, n, tohum, w=2.2, dag=.02, boy=(.7, 1.05), dal=3., kiv=0., hh=1.7, sat=.75):
    for i, t in enumerate(tonlar): fir(b, demet(K, U, max(3, n//len(tonlar)), rg(77, tohum, i), dag, boy, dal*.6, (w*.9, w*1.5)), t, .95)
__all__ = [n for n in globals() if not n.startswith('__')]
