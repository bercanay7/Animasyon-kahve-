"""Taş harita: Natural Earth kıyıları (kamu malı; world-atlas paketi), bölge bölge kesilmiş taş. Sınırlar 15. yüzyıl için yaklaşık.
B(boylam, enlem) -> karedeki yer. harita_(pencere) parça listesi verir."""
import json, sys
from yer import *
from shapely.geometry import Polygon as Pg, box
from shapely.ops import unary_union
_V = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'gunluk-shorts', 'medici-uzun-dosya', 'data', 'land-50m.json')
def _kara():
    d = json.load(open(_V)); sx, sy = d['transform']['scale']; tx, ty = d['transform']['translate']; Y = []
    for a in d['arcs']: q = np.cumsum(np.array(a, float), 0); Y.append(q*A(sx, sy)+A(tx, ty))
    def halka_(R_): return np.vstack([(Y[i] if i >= 0 else Y[~i][::-1])[(1 if k else 0):] for k, i in enumerate(R_)])
    O = []
    for g in d['objects']['land']['geometries']:
        for P in (g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]):
            q = Pg(halka_(P[0]), [halka_(r) for r in P[1:] if len(r)]); q = q if q.is_valid else q.buffer(0); O.append(q)
    return O
MER = lambda e: math.degrees(math.log(math.tan(math.pi/4+math.radians(e)/2)))
# bölge kutuları (yaklaşık): ad -> (taş, ton, çokgen)
BOLGE = [('italya', 'siena', .06, [(6.8, 45.2), (7, 44), (9.5, 43.9), (9, 41), (8, 38.5), (12, 36), (16.5, 36.5), (19.2, 40), (16.5, 42), (13.9, 44.6), (13.8, 46.6), (10.5, 46.8), (7.8, 46)]),
    ('osmanli', 'kizil', -.12, [(26, 45), (22.5, 44.8), (19.8, 44.4), (17.9, 43.4), (18.8, 42), (19.3, 40), (20, 37), (23, 35.6), (27, 35.8), (31, 36), (36, 36.6), (41, 40), (41.5, 42.5), (30, 43.5), (29, 45)]),
    ('fransa', 'gok', -.22, [(-5.5, 48.8), (-2, 43.3), (3.2, 42.4), (6, 42.8), (7.4, 43.8), (6.9, 45.4), (6, 46.6), (7.6, 48), (6, 49.6), (2.5, 51.1), (-1.5, 50)]),
    ('ingiltere', 'gri', .16, [(-11, 49.6), (1.3, 50.8), (3, 53), (0, 61), (-11, 60)]),
    ('misir', 'mercan', .04, [(20, 34), (20, 20), (36, 20), (34.3, 31.4), (36.2, 36.4), (43, 37), (45, 20)]),
    ('macar', 'yesil', .10, [(13.8, 46.6), (16, 48), (22, 49.4), (26.5, 48), (26, 45), (22.5, 44.8), (19.8, 44.4), (17.9, 43.4), (14, 45)])]
@functools.lru_cache(None)
def _bolge():
    K = _kara(); g = box(-13, 27, 46, 62); K = [q.intersection(g) for q in K if q.intersects(g)]; T = unary_union([q for q in K if not q.is_empty]); O = []; kalan = T
    for ad, tas, ton, P in BOLGE: b = Pg(P).buffer(0); q = kalan.intersection(b); kalan = kalan.difference(b); O.append((ad, tas, ton, q))
    return O+[('oteki', 'boz', -.22, kalan)]
class Har:
    """harita penceresi: orta boylam/enlem, derece başına piksel"""
    def __init__(s, bo, en, k, tol=.9): s.bo, s.en, s.k, s.tol = bo, MER(en), k, tol; s._L = None
    def B(s, b, e): return A(960+(b-s.bo)*s.k, 540-(MER(e)-s.en)*s.k)
    def parca(s, sonuk=(), renk=()):
        renk = dict(renk); k = (tuple(sonuk), tuple(sorted(renk.items()))); s._L = s._L or {}
        if k not in s._L:
            O = [Parca(kutu(-80, -80, 2080, 1240), 'deniz', 1, .05, 1.4, -.30, dikis=0)]; r = np.random.default_rng(3)
            for i in range(26): y = -60+i*46; x = r.random()*300-300; O += [Parca(serit([(x+j*360+r.random()*90, y), (x+j*360+120, y+7), (x+j*360+220+r.random()*60, y)], (.3, 2.2, .3), 5), 'deniz', 2+i*8+j, ton=.12, dikis=0, a=.55) for j in range(7)]
            y0 = 400
            for ad, tas, ton, q in _bolge():
                tas, ton = renk.get(ad, (tas, ton)); ton = ton-.45 if ad in sonuk else ton
                for g in getattr(q, 'geoms', [q]):
                    if g.is_empty or g.geom_type != 'Polygon': continue
                    P = np.array([s.B(*p) for p in g.exterior.coords]); 
                    if P[:, 0].max() < -60 or P[:, 0].min() > 1980 or P[:, 1].max() < -60 or P[:, 1].min() > 1140: continue
                    h = Pg(P).buffer(s.tol*2).buffer(-s.tol*2).simplify(s.tol).intersection(box(-120, -120, 2040, 1200))
                    for m in getattr(h, 'geoms', [h]):
                        if m.geom_type == 'Polygon' and m.area > 60: O.append(Parca(np.array(m.exterior.coords)[:-1], tas, y0, .2, 1.1, ton, dikis=.8 if m.area > 900 else .4, kalk=0)); y0 += 1
            s._L[k] = O
        return s._L[k]
def yol_tas(P, renk='kizil', u=1., g=13, n=None, s=0, ton=0., u0=0.):
    """taş döşeli yol: P noktalarından geçen eğri; u: ne kadarı döşendi"""
    C = egri(P, False, 14); d = np.r_[0, np.cumsum(np.hypot(*np.diff(C, axis=0).T))]; n = n or max(3, int(d[-1]/30)); O = []
    for i in range(n):
        v = ara(u*(n+3), i, i+3)
        if v <= 0 or i/n < u0: continue
        a, b = d[-1]*(i+.12)/n, d[-1]*(i+.88)/n; q = np.stack([np.interp(np.linspace(a, b, 5), d, C[:, j]) for j in (0, 1)], -1); O.append(Parca(serit(q, g, 0), renk, s+i, ton=ton+.08*(i % 2), dikis=.6, kalk=1-v, a=min(1, v*3)))
    return O
def yolda(P, u):
    """eğri üstünde yer ve açı"""
    C = egri(P, False, 14); d = np.r_[0, np.cumsum(np.hypot(*np.diff(C, axis=0).T))]; x = lambda w: A(*(np.interp(min(1, max(0, w))*d[-1], d, C[:, j]) for j in (0, 1))); a, b = x(u-.01), x(u+.01); return x(u), math.atan2(*(b-a)[::-1])
if __name__ == '__main__':
    H_ = Har(17, 43.2, 46); cv2.imwrite(sys.argv[1], kare([H_.parca()+yol_tas([H_.B(28.9, 41), H_.B(24, 38), H_.B(19, 39.5), H_.B(13, 43)], 'kara')+yol_tas([H_.B(11.2, 43.8), H_.B(12, 42.4), H_.B(14.2, 40.8)], 'kizil')]))
