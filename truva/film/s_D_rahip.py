"""Rahip sahnede: pişmiş gövde çizimi (sD_c_*) + oynayan baş (sD_bas: yapraklı çiçekli şapka) + elindeki mızrak + ayak dibinde temas karanlığı.
  rahip3(K, kam, x, y, sc, ad, i, ...)   x,y: leğenin yerdeki izi (dünya), ad/i: çizim. Döner: dict(uc, bas, tut) dünya yerleri"""
from motor import *
import oyun as O, portre as PO
from s_D_kisi import UC, KOK, BOYM, yer_golge
@functools.lru_cache(None)
def bilgi(ad): return json.load(open(f'{KLASOR}/sD_c_{ad}.json'))
@functools.lru_cache(14)
def cizim(ad, i): return Parca(f'sD_c_{ad}_{i:02d}')
def kac(ad, t):
    """hareketin t (0..son) anındaki çizimin sırası"""
    j = bilgi(ad); return int(np.clip(np.searchsorted(np.array(j['T'])-1e-6, t, 'right')-1, 0, j['n']-1))
SP = np.array([(2950, 2050), (3070, 2050), (2950, 2150), (3090, 2150), (2985, 2212), (3075, 2205), (2996, 2256), (3068, 2256), (3008, 2300), (3062, 2300), (3032, 2345)], np.float64)
def sakal_(dx, dy):
    w = np.clip((SP[:, 1]-2212)/133, 0, 1)**1.35; w[:4] = 0; Q = SP.copy(); Q[:, 0] += dx*w; Q[:, 1] += dy*w; return SP, Q
def mizrak_(K, kam, hx, hy, sc, yon, tut, **kw):
    """yon: ucun baktığı yön (ekran radyan). tut: ucundan tutulan yere uzaklık"""
    r = yon-math.atan2(*(UC-KOK)[::-1]); p = parca('l_mizrak'); h0 = UC+(KOK-UC)*tut/BOYM; c, s = math.cos(r)*sc, math.sin(r)*sc; d = np.array(p.mil)-h0; e = UC-h0
    if K is not None: koy(K, p, hx+d[0]*c-d[1]*s, hy+d[0]*s+d[1]*c, kam, sc=sc, rot=r, **kw)
    return hx+e[0]*c-e[1]*s, hy+e[0]*s+e[1]*c
def bas3(K, kam, x, y, sc, rot=0., bakis=(-1., 0.), kirp=0., agiz=.3, kas=.6, sakal=(0., 0.), **kw):
    if abs(sakal[0])+abs(sakal[1]) > .5: kw['kukla'] = sakal_(*sakal)
    PO._koy(K, 'sD_bas', PO.yuz_laokoon(bakis, kirp, agiz, kas, 1.), x, y, kam, sc, rot, kw)
def rahip3(K, kam, x, y, sc, ad, i, bas_rot=0., bakis=(-1., 0.), kirp=0., agiz=.3, kas=.6, sakal=(0., 0.), miz=None, tut=700, miz_yon=None, on_miz=False, yerg=.55, ton=None, basd=(0., 0.), ust=None, **kw):
    b = bilgi(ad)['c'][i]; q = lambda n: (x+b[n][0]*sc, y+b[n][1]*sc); R = {}; ek = {} if ton is None else dict(ton=ton)
    if yerg:
        yer_golge(K[0], kam, x+16*sc, y+4*sc, 170*sc, 30*sc, yerg*.42)
        for n in ('yerS', 'yerG'):
            u = max(0., b[n][2]-30); yer_golge(K[0], kam, x+b[n][0]*sc, y+(b[n][1]+3)*sc, (74+.25*u)*sc, (15+.05*u)*sc, yerg*1.25*math.exp(-u/48))
    if miz is not None or miz_yon is not None:
        h = q('tutG'); yon = b['sapG'] if miz_yon is None else miz_yon
        if not on_miz: R['uc'] = mizrak_(K, kam, h[0], h[1], sc, yon, tut, **ek)
    koy(K, cizim(ad, i), x, y, kam, sc=sc, **ek)
    if ust: u_ad, u_i = ust; koy(K, cizim(u_ad, u_i), x, y, kam, sc=sc, **ek); b = bilgi(u_ad)['c'][u_i]
    n = q('boyun'); R['bas'] = n; bas3(K, kam, n[0]+basd[0]*sc, n[1]+basd[1]*sc, sc, b['bas']*.55+bas_rot, bakis, kirp, agiz, kas, sakal, **ek); return R
