"""Erguvan: koyu kıvrık gövde, çıplak dala yapışmış mor çiçek öbekleri. A03, N03, J07, O05 aynı ağacı çizer."""
from esya import *
ERG = (rgb('8a4aa0'), rgb('a65ab0'), rgb('c987c6'), rgb('70418a'))
def erguvan(b, x, y, s=1., ac=1., tohum=1, t=0., yon=1, golge_=True):
    """(x,y) kökü, yerde. ac 0→1: tomurcuktan tam açmış; çiçekler gövdeye yakından uca doğru açar."""
    r = _r(401, tohum); b.save(); b.tasi(x, y); b.olc(s*yon, s); K = kar(KAHVE, SIYAH, .42); sal = 5*math.sin(t*1.3+tohum)
    G = [(0, 8), (-16, -70), (12, -140), (-6, -210)]; b.parca(serit(ornek(G, 18), np.linspace(36, 18, 18)), K, 'iplik', 7, 11, 9, aci=1.4)
    D = [[(-2, -120), (-60, -190), (-128+sal, -236)], [(4, -150), (64, -210), (140+sal, -262)], [(-6, -200), (-44, -270), (-84+sal, -344)], [(-4, -204), (26, -290), (44+sal, -376)], [(-60, -188), (-96, -200), (-168+sal, -186)], [(66, -212), (110, -206), (176+sal, -200)]]
    for i, P in enumerate(D): b.parca(serit(ornek(P, 12), np.linspace(15, 5, 12)), K, 'iplik', 8, 6, 5, aci=.8)
    yer = [(P, float(u)) for P in D for u in np.linspace(.25, 1., 7)]+[(G, u) for u in (.62, .78, .92)]
    for i, (P, u) in enumerate(yer):
        q = ornek(P, 30)[int(29*u)]; a = sm(ac*1.6-u*.6+.15*r.uniform(-1, 1)); R = r.uniform(26, 40)
        if a <= .02: r.integers(0, 3); r.uniform(-9, 9); r.uniform(-12, 8); continue      # açmış çiçekle aynı sayıda çekilir, yoksa öbürleri açılırken yer değiştirir
        c = ERG[int(r.integers(0, 3))]; X, Y = q[0]+r.uniform(-9, 9), q[1]+r.uniform(-12, 8); m = 11; k = egri([(X+R*a*(1+.20*math.sin(j*2.4+i))*math.cos(j*2*math.pi/m), Y+R*.84*a*(1+.20*math.cos(j*1.9+i))*math.sin(j*2*math.pi/m)) for j in range(m)]); b.parca(k, c, 'kadife', 14+i % 7, 12*a+2, 11*a); p = skia.Path(); rr = _r(402, tohum, i)
        for j in range(9): v = R*a*math.sqrt(rr.random())*.92; w = rr.uniform(0, 6.283); p.addPath(yaprak(X+v*math.cos(w), Y+.84*v*math.sin(w), rr.uniform(0, 6.283), 13*a+2, 4.6*a+.6))
        p.setFillType(skia.PathFillType.kWinding); b.parca(p, kar(c, (255, 226, 250), .42), 'atlas', 19+i % 7, 3, 3)
    b.restore()
__all__ = ['erguvan', 'ERG']
