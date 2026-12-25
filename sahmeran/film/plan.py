"""Plan listesi: (başlangıç, 'dosya.fonksiyon', (geçiş, süre))"""
from ortak import *
PLAN = [(0., 's_ab.A'), (B['B'], 's_ab.B1'), (Z['B01'][1]+.35, 's_ab.B2', ('kay', .8)), (Z['B03'][0]-.35, 's_ab.B3', ('eri', .5)), (Z['B04'][0]-.2, 's_ab.B4', ('eri', .35)), (Z['B04'][1]+.75, 's_ab.B5'),
 (B['C'], 's_c.C1', ('eri', .5)), (Z['C02'][0]-.55, 's_c2.C2', ('don', .7, (960, 490, 85), (960, 656, 81), .9, 30.)), (sz('C03', 'Yüzü')-.3, 's_c.C3b', ('eri', .45)), (Z['C04'][0]-.5, 's_c2.C4', ('don', .75, (610, 420, 98), (622, 344, 142), .7, 24.)), (Z['C05'][0]-.45, 's_c2.C5', ('don', .6, (620, 390, 109), (960, 590, 116), .8)),
 (Z['C06'][0]-1.1, 's_c2.C6', ('don', .8, (990, 860, 120), (1122, 757, 100), 1.4)), (Z['C07'][0]-.35, 's_c2.C7', ('don', .6, (1089, 525, 73), (500, 480, 170), 1.2)), (Z['C08'][0]-.45, 's_c2.C8', ('don', .7, (1600, 200, 110), (800, 600, 135), 2.2, 26.)), (Z['C09'][0]-.35, 's_c2.C9', ('cev', .45)), (Z['C10'][0]-.4, 's_c2.C10', ('don', .5, (1140, 336, 80), (960, 560, 120), .6)),
 (sz('C10', 'Sonra')-.25, 's_c2.C10b', ('don', .8, (960, 575, 49), (960, 784, 100), .5)), (Z['C11'][0]+1.55, 's_c.C11', ('eri', .35)),
 (B['D'], 's_de.D1', ('yay', .8, 960, 640, 1300)), (Z['D02'][0]-.4, 's_de.D2', ('eri', .4)), (Z['D04'][0]-.35, 's_de.D4', ('eri', .35)), (Z['D05'][0]-.35, 's_de.D5', ('kay', .35)), (Z['D06'][0]-.4, 's_de.D6', ('eri', .4)), (Z['D07'][0]-.3, 's_de.D7', ('eri', .5)), (Z['D08'][0]-.3, 's_de.D8', ('kay', .35)), (Z['D09'][0]-.3, 's_de.D9', ('eri', .4)),
 (B['E'], 's_de.E1'), (Z['E02'][0]-.5, 's_de.E2', ('eri', .3)), (Z['E02'][1]+.62, 's_de.E3', ('eri', .3)),
 (B['F'], 's_fg.F1', ('eri', .5)), (Z['F02'][0]-.55, 's_fg.F2', ('eri', .4)), (sz('F02', 'Merak')-.35, 's_fg.F2b', ('eri', .45)), (Z['F03'][0]-.3, 's_fg.F3', ('eri', .5)), (Z['F04'][0]-.45, 's_fg.F4', ('eri', .4)),
 (B['G'], 's_fg.G1'), (Z['G02'][0]-.4, 's_fg.G2', ('eri', .35)), (Z['G03'][0]-.4, 's_fg.G3', ('eri', .35)), (Z['G04'][0]-.45, 's_fg.G4', ('eri', .35)), (Z['G05'][0]-.4, 's_fg.G5', ('eri', .5)), (Z['G06'][0]-.3, 's_fg.G6', ('eri', .5)), (Z['G07'][0]-.3, 's_fg.G7', ('eri', .5)),
 (B['H'], 's_hij.H1'), (Z['H02'][0]-.4, 's_hij.H2', ('kay', .4)), (Z['H03'][0]-.35, 's_hij.H3', ('eri', .4)), (Z['H04'][0]-.35, 's_hij.H4', ('eri', .4)), (Z['H05'][0]-.35, 's_hij.H5', ('eri', .5)),
 (B['I'], 's_hij.I1', ('eri', .5)), (Z['I01b'][0]-.55, 's_hij.I2', ('eri', .4)), (SUS-.4, 's_hij.I3', ('eri', .4)),
 (B['J'], 's_hij.J1'), (Z['EL8'][0]+2.15, 's_hij.J2'), (Z['J03'][1]+.6, 's_hij.J3')]
def catlak2(t): return 0. if t < B['H']-.01 else 1.
def gecis(g, u, a, b, t):
    """a eski, b yeni plan; tek camda iki boya"""
    ad = g[0]; s = ss(u); r = dict(b); L0, L1 = a['L'], b['L']
    if ad == 'eri': m = np.clip((s*1.5-.25+gurultu(51, 70)*.12-.5)*3+.5, 0, 1); r['L'] = karis(L1, L0, m)
    elif ad == 'kay': m = sil(s, *(g[2:] or ((1., .2),))); r['L'] = karis(L1, L0, m)
    elif ad == 'yay': m = yayil(s, *g[2:]); r['L'] = karis(L1, L0, m)
    elif ad == 'don': r['L'] = donus(L0, L1, u, *g[2:])
    elif ad == 'cev':                                                  # kamera yana döner: iki resim tek uzun camda
        k = round(PW*s)*(g[2] if len(g) > 2 else 1); f = lambda q, d: cv2.warpAffine(q, np.array([[1, 0, d], [0, 1, 0]], f32), (PW, PH)); yn = 1 if k >= 0 else -1; r['L'] = tuple(f(p, -k)+f(q, yn*PW-k) for p, q in zip(L0, L1))
    elif ad == 'kes': pass
    for k, o in (('parlak', 1.), ('arka', 0.), ('vin', 1.), ('cam', 1.)): r[k] = kar(a.get(k, o), b.get(k, o), s)
    i0, i1 = a.get('isik', (0, -.1)), b.get('isik', (0, -.1)); r['isik'] = (kar(i0[0], i1[0], s), kar(i0[1], i1[1], s))
    if a.get('goz') or b.get('goz'): p, q = a.get('goz') or (960, 540, 2600, 1.), b.get('goz') or (960, 540, 2600, 1.); r['goz'] = tuple(kar(x, y, s) for x, y in zip(p, q))
    return r
