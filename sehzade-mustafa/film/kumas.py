"""Kumaş desenleri: çintemani, lale, karanfil, bulut, rumî. Karo bir kez çizilir, gölgeleyici olarak yayılır."""
from murekkep import *
_KR = {}
def karo(ad, w, h, ciz, S=2.):
    """ciz(b) karoyu çizer; yarım kaydırmalı düzen: motif (0,0) ve (w/2,h/2) çevresine konur, kenarlardan sarar."""
    if ad not in _KR:
        b = Tuval(S, w, h, saydam=True); b.alt = False
        for ox, oy in [(i*w, j*h) for i in (-1, 0, 1) for j in (-1, 0, 1)]+[(i*w+w/2, j*h+h/2) for i in (-1, 0) for j in (-1, 0)]: b.save(); b.tasi(ox, oy); ciz(b); b.restore()
        o = b.resim(); _KR[ad] = (o[0].withDefaultMipmaps(), o[1].withDefaultMipmaps() if o[1] is not None else None, None, S)
    return _KR[ad]
def _top(b, x, y, r, c, ic):
    p = skia.Op(daire(x, y, r), daire(x+r*.30, y+r*.20, r*.60), skia.kDifference_PathOp); b.altin(p) if c is None else b.boya(p, c)
def _dudak(b, x, y, w, c):
    P = [(x-w, y+w*.10), (x-w*.45, y-w*.20), (x+w*.1, y+w*.06), (x+w*.55, y-w*.18), (x+w, y+w*.02)]; p = firca(P, w*.26, bas=(.05, .9, .7, 1., .05)); b.altin(p) if c is None else b.boya(p, c)
def cintemani(zemin, c=None, ad=''):
    """Üç benek ve çift dalga, satranç düzeninde ayrı ayrı durur; dalga beneğin dibine gelince göz ile bıyık gibi okunuyordu."""
    def f(b): [_top(b, x, y-33, 11.5, c, zemin) for x, y in ((0, -11), (-14, 12), (14, 12))]; _dudak(b, 0, 27, 27, c); _dudak(b, 0, 40, 27, c)
    return karo('cin2'+str(zemin)+str(c), 128, 134, f)
def lale(c, yp, zemin):
    def f(b):
        b.boya(egri([(0, -34, 's'), (11, -16), (9, 2), (0, 9), (-9, 2), (-11, -16)]), c); b.boya(egri([(0, -24, 's'), (4, -8), (0, 4), (-4, -8)]), zemin, .8); b.tel(egri([(0, 9), (2, 26), (0, 40)], False), yp, 2.4)
        for i in (-1, 1): b.boya(egri([(0, 30, 's'), (i*15, 16), (i*24, -6, 's'), (i*10, 8)]), yp)
    return karo('lale'+str(c)+str(yp)+str(zemin), 90, 112, f)
def karanfil(c, yp):
    def f(b):
        [b.boya(egri([(0, 2, 's'), (26*math.sin(t-.16), 2-26*math.cos(t-.16)), (29*math.sin(t), 2-25*math.cos(t)), (26*math.sin(t+.16), 2-26*math.cos(t+.16))]), c) for t in np.linspace(-1.15, 1.15, 7)]; b.boya(egri([(-6, 2), (6, 2), (4, 14), (-4, 14)]), yp); b.tel(egri([(0, 12), (-3, 26), (2, 40)], False), yp, 2.2); [b.boya(egri([(0, 30, 's'), (i*13, 22), (i*22, 26, 's'), (i*10, 32)]), yp) for i in (-1, 1)]
    return karo('kar'+str(c)+str(yp), 96, 116, f)
def bulut(c=None):
    def f(b):
        P0 = ([(0, -4), (10, -21), (25, -18), (25, -4), (14, -4), (15, -12)], [(4, 9), (22, 4), (40, 11), (47, 2)])      # ortası sivri, iki yana açılan bulut; sağı solunun aynısı, hiçbir yöne dönmez
        for P in [[(q[0]*i, q[1]) for q in p_] for p_ in P0 for i in (-1, 1)]: p = firca(P, 6.4, uc=(.55, .25)); b.altin(p) if c is None else b.boya(p, c)
        p = daire(0, 17, 4.2); b.altin(p) if c is None else b.boya(p, c)
    return karo('bulut2'+str(c), 104, 84, f)
def nokta(c=None, w=34):
    def f(b): p = topla([daire(0, -4, 2.6), daire(-4, 3, 2.6), daire(4, 3, 2.6)]); b.altin(p) if c is None else b.boya(p, c)
    return karo('nok'+str(c)+str(w), w, w, f)
def saz(c, c2):
    """Saz üslubu: kıvrık dal, üstünde bir iri çiçek ve iki dişli yaprak."""
    def f(b):
        b.tel(egri([(-66, 52), (-40, 20), (-4, 30), (30, 52), (66, 30)], False), c2, 3.); b.tel(egri([(-40, 20), (-30, -18), (0, -30)], False), c2, 2.6)
        for (x, y, a, r) in ((-44, 8, -2.5, 34), (38, 40, -.6, 38)):
            d = np.array([math.cos(a), math.sin(a)]); n = np.array([-d[1], d[0]]); u = np.linspace(0, 1, 15); w = np.sin(u*math.pi)**.8*r*.42*(1+.22*np.cos(np.arange(15)*math.pi)); P = np.array([x, y])+d*(u*r*1.5)[:, None]+n*(np.sin(u*math.pi)*r*.25)[:, None]; b.boya(serit(P, w), c2)
        for k in range(9): t = k*2*math.pi/9; b.boya(egri([(4, -32, 's'), (4+17*math.cos(t-.34), -32+17*math.sin(t-.34)), (4+26*math.cos(t), -32+26*math.sin(t)), (4+17*math.cos(t+.34), -32+17*math.sin(t+.34))]), c)
        b.boya(daire(4, -32, 11), c2); [b.altin(daire(4+5*math.cos(t), -32+5*math.sin(t), 2.2)) for t in (0, 2.1, 4.2)]
    return karo('saz'+str(c)+str(c2), 150, 170, f)
def altigen(c, c2, c3):
    """Duvar çinisi: altıgen, içinde çiçek."""
    def f(b):
        R = 46; p = yol([(R*math.cos(math.pi/6+k*math.pi/3), R*math.sin(math.pi/6+k*math.pi/3)) for k in range(6)], True); b.boya(p, c); b.tel(p, kar(c, MUREKKEP, .55), 2.4); [b.boya(egri([(0, 0, 's'), (20*math.cos(t-.3), 20*math.sin(t-.3)), (30*math.cos(t), 30*math.sin(t), 's'), (20*math.cos(t+.3), 20*math.sin(t+.3))]), c2) for t in np.arange(6)*math.pi/3]; b.boya(daire(0, 0, 8), c3)
    return karo('alt'+str(c)+str(c2), 46*math.sqrt(3), 138, f)
__all__ = [n for n in globals() if not n.startswith('_')]
