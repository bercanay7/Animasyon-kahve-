"""deneme 2: sarılmanın son duruşu, sırt parçasıyla"""
from s_F2_sar1 import *
def arka(K, kam, t, x=560., y=470., oq=.34):
    """levhanın düz mine göğü + solda bulanık beyaz at"""
    X, Y_, z = kam; q = oq*z; at(K, (1705-(x-960)/q, 2392-(y-540)/q, q), bakis=SOL, bas=-.04, t=t)
    F, E = K; F[:] = cv2.resize(cv2.GaussianBlur(cv2.resize(F, (W//2, H//2), interpolation=cv2.INTER_AREA), (0, 0), 3.2*S), (W, H), interpolation=cv2.INTER_LINEAR)*.82; E[..., 0] *= .3; return K
def poz2(K, kam, kb=.70, KN=(30, 58), kr=0., ho=(64, 118), hr=-.30, sr=-.22, sb=.10, srot=-.05, ks=.60):
    koy(K, 'sF2_ssirt', *N, kam, rot=srot, golge=.4, gx=8, gy=10, gb=14); r, dx, dy = P._donus('sinon', sb); P._koy(K, 'p_sinon_bas', P.yuz_sinon((-.9, .05), .12, .03, .62), N[0]+dx, N[1]+dy, kam, 1., r+srot, dict(golge=.35))
    k0 = N+KN; koy(K, 'sF2_ksirt', *k0, kam, rot=kr, golge=.45, gx=8, gy=10, gb=14)
    el_koy(K, 'sF2_elm', kam, N[0]-150, N[1]+66, .60, .05, ayna=True)
    s = k0+don2((-58, 48), kr); e = s+don2((78, 60), sr)
    el_koy(K, 'sF2_elk', kam, e[0]+ho[0], e[1]+ho[1]-100, ks, hr); koy(K, 'sF2_kust', *s, kam, rot=sr, golge=.5, gx=6, gy=10, gb=10)
    P._koy(K, 'p_priamos_bas', P.yuz_priamos((.6, .8), .97, .10, .75), *k0, kam, 1., kb, dict(golge=.45, gx=6, gy=10, gb=12)); return K
if __name__ == '__main__':
    print(parca('sF2_elk').j, parca('sF2_kust').j, parca('sF2_ssirt').j); L = []
    for ad, kam, kw in (('a', (1290, 2040, 2.7), {}), ('b', (1290, 2040, 2.7), dict(hr=-.05, ho=(96, 96), sr=-.10)), ('c', (1290, 2040, 2.7), dict(hr=.10, ho=(100, 110), sr=.05)), ('d', (1300, 2046, 2.55), dict(hr=-.45, ho=(92, 78), sr=-.30))):
        t0 = time.time(); K = levha('levha_bos' if False else 'levha_zg').ciz((1240, 1700, 1.0)); arka(K, kam, 3.); poz2(K, kam, **kw); F, E = K; isikla(K, 1., -.4, -.5, guc=.8, altin=.95, cam=.45); L.append((ad, bitir(parla(F, .84, 16, .34), 3))); print(ad, round(time.time()-t0, 2))
    yaz(L, O_+'sar2.jpg', 2, 960)
