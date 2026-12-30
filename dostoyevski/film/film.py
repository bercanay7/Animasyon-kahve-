"""Bütün film: bölümlerdeki PLAN listeleri tek saatte. python cek.py film cikti.mp4"""
from dunya import *
import importlib; from lake import YAK
BOLUM = [n for n in ('a', 'a2', *'bcdefghijkl') if os.path.exists(os.path.join(YER, f's_{n}.py'))]; _P = None
def plan():
    global _P
    if _P is None: _P = sorted([p for n in BOLUM for p in importlib.import_module('s_'+n).PLAN], key=lambda p: p[1])
    return _P
YAKLAS = dict(golgede=(1., 1.05, 1100, 640), cebe=(1.0, 1.06, 960, 560), kucak2=(1.0, 1.10, 900, 480), soru=(1.0, 1.08, 960, 470), soru2=(1.02, 1.12, 960, 470), dusunce2=(1.0, 1.07, 960, 500), cay=(1.0, 1.05, 960, 520), yuzler=(1.0, 1.05, 960, 480), soz=(1.0, 1.08, 960, 520), dikte=(1.0, 1.05, 960, 520), mombelli=(1.0, 1.06, 960, 500), kayip=(1.0, 1.06, 960, 500))
def ciz_(i, t, S):
    """Planı çizer; duran planda bütün resim çok yavaş yaklaşır, çerçeve yerinde kalır."""
    P = plan(); ad, b0, f, g = P[i]; e = P[i+1][1] if i+1 < len(P) else SONU; k = YAKLAS.get(ad); YAK['z'] = (k[0]+(k[1]-k[0])*sm(t, b0, e+1.2), k[2], k[3]) if k else None
    try: return f(t, S)
    finally: YAK['z'] = None
def kare(t, S=1.):
    P = plan(); i = max(0, sum(1 for p in P if p[1] <= t)-1); ad, b0, f, g = P[i]
    if g and i and t < b0+g['sure']:
        o = ciz_(i-1, t, S); A, LA = (o[2], o[3]) if len(o) == 5 and o[4] > .5 else o[:2]; o = ciz_(i, t, S); return cila_gecis(A, LA, o[0], o[1], S, ln(t, b0, b0+g['sure']), **{k: v for k, v in g.items() if k != 'sure'})
    o = ciz_(i, t, S)
    if len(o) == 5: return cila_gecis(*o[:4], S, o[4]) if 0 < o[4] < 1 else isla(o[0], **o[1]) if o[4] <= 0 else isla(o[2], **o[3])
    return isla(o[0], **o[1])
SON = {'t': SONU}
