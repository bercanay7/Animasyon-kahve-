"""Plan listesi: (başlangıç, 'dosya.fonksiyon', (geçiş, süre))"""
from ortak import *
PLAN = [(0., 's_ab.A'), (B['B'], 's_ab.B1'), (Z['B01'][1]+.35, 's_ab.B2', ('kay', .8)), (Z['B03'][0]-.35, 's_ab.B3', ('eri', .5)), (Z['B04'][0]-.2, 's_ab.B4', ('eri', .35)), (Z['B04'][1]+.75, 's_ab.B5'),
 (B['C'], 's_c.C1', ('eri', .5)), (Z['C02'][0]-.55, 's_c.C2', ('kay', .5)), (Z['C03'][0]-.35, 's_c.C3', ('eri', .4)), (sz('C03', 'Yüzü')-.3, 's_c.C3b', ('yay', .7, 960, 450, 1300)), (Z['C04'][0]-.5, 's_c.C4', ('eri', .5)), (Z['C05'][0]-.45, 's_c.C5', ('eri', .4)), (Z['C06'][0]-1.1, 's_c.C6', ('kay', .6, (0., -1.))), (Z['C07'][0]-.35, 's_c.C7', ('eri', .4)), (Z['C08'][0]-.45, 's_c.C8', ('eri', .25)), (Z['C09'][0]-.35, 's_c.C9', ('eri', .2)), (Z['C10'][0]-.4, 's_c.C10', ('eri', .3)), (sz('C10', 'Sonra')-.25, 's_c.C10b', ('eri', .3)), (Z['C11'][0]+1.55, 's_c.C11', ('eri', .35))]
def catlak2(t): return 0. if t < B['G'] else gir(hat(t, AN.get('kirik', Z['G07'][1]+.3), Z['G07'][1]+.7))
def gecis(g, u, a, b, t):
    """a eski, b yeni plan; tek camda iki boya"""
    ad = g[0]; s = ss(u); r = dict(b); L0, L1 = a['L'], b['L']
    if ad == 'eri': m = np.clip((s*1.5-.25+gurultu(51, 70)*.12-.5)*3+.5, 0, 1); r['L'] = karis(L1, L0, m)
    elif ad == 'kay': m = sil(s, *(g[2:] or ((1., .2),))); r['L'] = karis(L1, L0, m)
    elif ad == 'yay': m = yayil(s, *g[2:]); r['L'] = karis(L1, L0, m)
    elif ad == 'kes': pass
    for k, o in (('parlak', 1.), ('arka', 0.), ('vin', 1.), ('cam', 1.)): r[k] = kar(a.get(k, o), b.get(k, o), s)
    i0, i1 = a.get('isik', (0, -.1)), b.get('isik', (0, -.1)); r['isik'] = (kar(i0[0], i1[0], s), kar(i0[1], i1[1], s))
    if a.get('goz') or b.get('goz'): p, q = a.get('goz') or (960, 540, 2600, 1.), b.get('goz') or (960, 540, 2600, 1.); r['goz'] = tuple(kar(x, y, s) for x, y in zip(p, q))
    return r
