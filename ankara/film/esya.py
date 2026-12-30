"""Filmin eşyası: perdeli tahtırevan, fener, çadır, ağaç, ay, yıldız, yol, taht."""
from yer import *
def ay(b, x, y, r, col=(196, 194, 184), a=0., hale=1.):
    """Dolunay: bez yuvarlak; lekeleri bir ton koyu kumaştan, gümüş dikişle tutturulmuş."""
    b.save(); b.tasi(x, y); b.don(a); g = daire(0, 0, r); b.isik(daire(0, 0, r*1.5), (120, 140, 230), .30*hale, r*.55); b.parca(g, col, 'bez', 5, r*.8, 12, kal=1.1, ton=('r', -r*.3, -r*.3, r*1.7, kar(col, (255, 250, 232), .5)), dokuH=.4); b.save(); b.kirp(g)
    for P, k in (([(-.98, .10), (-.80, -.30), (-.46, -.52), (-.20, -.34), (.06, -.44), (.30, -.24), (.20, .02), (-.06, .06), (-.14, .34), (-.40, .46), (-.62, .30)], .26), ([(.40, .06), (.66, -.10), (.80, .16), (.60, .40), (.44, .30)], .20), ([(.02, .66), (.20, .54), (.34, .70), (.16, .84)], .16)): p = egri([(u*r, v*r) for u, v in P]); b.parca(p, kar(col, (110, 118, 150), k*2.), 'bez', 6, 8, 2.5, dokuH=.4); b.dikis(p, (236, 236, 240), 6, 6, 1.9, .55, .8)
    b.isik(g, (255, 246, 222), .42*hale, 3); b.restore(); b.kordon(daire(0, 0, r-3), (226, 226, 230), 5, met=.6, h=2.4); b.restore()
def yildizlar(b, n, tohum=1, y1=600, col=KEMIK, t=0., x0=0, x1=W, sk=None):
    r = _r(15, tohum); p = skia.Path()
    for i in range(n):
        x, y, q = r.uniform(x0, x1), r.uniform(0, y1)**1., r.uniform(1.6, 4.6)
        if sk and math.hypot(x-sk[0], y-sk[1]) < sk[2]: continue
        if q > 3.9: [p.addPath(yaprak(x, y, k*math.pi/4+q, q*(2.9 if k % 2 else 1.9), q*.40)) for k in range(8)]
        else: p.addCircle(x, y, q)
        b.isik(daire(x, y, q*1.6), kar(col, (170, 190, 255), r.random()), (.20+.20*math.sin(t*1.9+i*2.3))*q/4, 2)
    p.setFillType(skia.PathFillType.kWinding); b.parca(p, col, 'atlas', 5, 3, 3)
def yolcuk(b, P, w, col, h=9): Q = ornek(P, 60); u = np.linspace(0, 1, 60); p = serit(Q, w[0]+(w[1]-w[0])*u**1.6); b.parca(p, col, 'keten', h, 14, 4, dokuH=.5); b.dikis(egri(Q[2:-1:2], False), kar(col, SIYAH, .30), 12, 16, 2.6); return p
def agac(b, x, y, s=1., col=ZEYTIN, tohum=1, t=0.):
    """Zeytin: kıvrık gövde, yaprak yaprak öbekler."""
    r = _r(16, tohum); b.save(); b.tasi(x, y); b.olc(s); g = kar(KAHVE, SIYAH, .15); b.parca(serit(ornek([(0, 6), (-12, -50), (10, -100), (-4, -150)], 16), np.linspace(34, 16, 16)), g, 'iplik', 6, 10, 8, aci=1.4); b.parca(serit(ornek([(4, -90), (40, -130), (62, -160)], 12), np.linspace(16, 8, 12)), g, 'iplik', 6, 6, 5, aci=2.2)
    for i, (dx, dy, q) in enumerate(((-52, -170, 60), (56, -190, 56), (0, -228, 70), (4, -166, 46))):
        k = egri([(dx+q*(1+.16*math.sin(j*2.7+i))*math.cos(j*math.pi/6), dy+q*.78*(1+.16*math.cos(j*2.1+i))*math.sin(j*math.pi/6)) for j in range(12)]); c = kar(col, SIYAH, .10*(3-i)); b.parca(k, c, 'kadife', 9+i, 26, 18); p = skia.Path()
        for j in range(26): a = r.uniform(0, 6.3); v = q*math.sqrt(r.random())*.88; p.addPath(yaprak(dx+v*math.cos(a), dy+.78*v*math.sin(a), r.uniform(-.6, .6)+math.pi*(r.random() > .5)+.06*math.sin(t*2+j), 17, 3.6))
        p.setFillType(skia.PathFillType.kWinding); b.parca(p, kar(c, (226, 232, 196), .28), 'atlas', 15+i, 3, 3)
    b.restore()
def cadir(b, x, y, s=1., col=KIZIL, isik=0., tohum=1, tepe=ALTIN):
    """Yuvarlak otağ: dilimli etek, dilimli çatı, ön perdesi aralık."""
    b.save(); b.tasi(x, y); b.olc(s); g = egri([(-150, 0, 's'), (-138, -120, 's'), (138, -120, 's'), (150, 0, 's'), (0, 14)]); b.parca(g, col, 'kadife', 7, 50, 26, kal=.7 if isik else 1); [b.kivrim([(-120+48*i, -118), (-126+50*i, 4)], 14, 8, g) for i in range(6)]
    q = egri([(-172, -112, 's'), (-90, -168), (-20, -236), (0, -262, 's'), (20, -236), (90, -168), (172, -112, 's'), (0, -92)]); b.parca(q, kar(col, SIYAH, .12), 'kadife', 11, 40, 24, kal=.7 if isik else 1); [b.kordon(egri([(0, -258), (k*70, -170), (k*160, -112+18*(1-abs(k)))], False), ALTIN, 4, h=2.) for k in (-.72, -.26, .26, .72)]
    D = dilim([(-172, -112), (0, -92), (172, -112)], 9, 20); p = egri([(-172, -118, 's'), (0, -98), (172, -118, 's')]+[(a, c) if i % 8 else (a, c, 's') for i, (a, c) in enumerate(D[::-1])]); b.parca(p, tepe, 'atlas', 15, 8, 6); b.kordon(p, FIL, 3.4, met=0)
    k = egri([(-26, 6, 's'), (-14, -98, 's'), (14, -98, 's'), (26, 6, 's')]); b.parca(k, SIYAH if isik <= 0 else kar(SIYAH, SAFRAN, .5), 'bez', 9, 4, 0, kal=.4)
    if isik: b.isik(k, (255, 176, 80), .75*isik, 3); b.isik(egri([(-110, -4), (-100, -110), (100, -110), (110, -4)]), (255, 130, 60), .16*isik, 26)
    b.parca(daire(0, -266, 9), ALTIN, 'sirma', 14, 6, 6, ol=.6); b.restore()
PARCA = [3]                                                                              # tahtırevanın çizilen parçaları: 1 atlar ve sırıklar, 2 kutu, 3 ikisi (s_f geçişleri ayırır)
def tahtirevan(b, x, y, s=1., yon=1, faz=0., yur=1., t=0., isik=.6, col=BORDO, uc=None, perde=0., at1=DORU, at2=KIR, sus=ALTIN, bas=(.05, .10), kalkik=0., aortu=None, ici=None):
    """İki at arasında, iki uzun sırık üstünde perdeli kutu. uc: perdeden sarkan kumaşın rengi; perde: esinti (0-1); kalkik: öndeki perdenin açılması."""
    sal = 2.6*math.sin(2*faz)*yur; b.save(); b.tasi(x, y); b.olc(s*yon, s)
    def sirik(uzak): P = [(-770, -196+sal*.5), (0, -186+sal), (600, -196+sal*.5)]; p = serit(ornek(P, 30), 13); b.parca(p, kar(KAHVE, SIYAH, .35 if uzak else 0), 'iplik', 4 if uzak else 20, 6, 6); [b.kordon(yol([(X-2, -206), (X+6, -180)]), sus, 6) for X in (-756, -172, 172, 586)] if not uzak else None
    if PARCA[0] & 1: b.save(); b.tasi(0, -22); b.olc(.985); sirik(1); b.restore()
    if PARCA[0] & 1: at(b, 385, 0, 1.12, 1, faz, at1, yur=yur*.62, bas=bas[0], boyun=.30, ortu=aortu, dizgin=KIZIL, t=t, tohum=3); at(b, -560, 0, 1.12, 1, faz+2.2, at2, kar(at2, (70, 60, 60), .5) if at2 == KIR else SIYAH, yur=yur*.62, bas=bas[1], boyun=.42, ortu=aortu, dizgin=KIZIL, t=t, tohum=5)
    if PARCA[0] & 1: sirik(0)
    if not PARCA[0] & 2: b.restore(); return
    b.tasi(0, sal); b.don(.010*math.sin(2*faz+.6)*yur)
    g = egri([(-160, -118, 's'), (-154, -394, 's'), (154, -394, 's'), (160, -118, 's'), (0, -108)]); b.parca(g, kar(col, SIYAH, .30), 'kadife', 18, 20, 8, kal=.55)
    # pencere: kafes işi, içinden ışık
    k = dik(-128, -372, 128, -300, 8); b.parca(k, kar(SIYAH, SAFRAN, .25+.5*isik), 'bez', 19, 8, 0, kal=.3); 
    if isik: b.isik(k, (255, 170, 80), .62*isik, 3)
    L = skia.Path(); [(L.moveTo(-128+i*21.4, -372), L.lineTo(-128+i*21.4-34, -300), L.moveTo(-128+i*21.4, -372), L.lineTo(-128+i*21.4+34, -300)) for i in range(13)]; b.save(); b.kirp(k); b.ip(L, KAHVE, 5.5, 1., 3., .3); b.restore(); b.kordon(k, sus, 6, h=3)
    if ici: ici(b)                                                                        # açılan perdenin ardında görünen
    # perde: iki kanat, dolgun kıvrımlı
    for z in (-1, 1):
        d = 46*kalkik; e_ = perde*(16+9*math.sin(t*2.2+z)); I = (z*(4+d*1.9), -120+e_*.2-40*kalkik); p = egri([(z*150, -298, 's'), (z*2, -298, 's'), (z*(3+d), -210), (*I, 's'), (z*80+e_*.6, -106), (z*(158)+e_*.3, -112, 's'), (z*154, -210)]); b.parca(p, col, 'kadife', 22, 30, 14, kal=.62); [b.kivrim([(z*(22+27*i), -298), (z*(24+27*i+d*.6*(1-i/5))+e_*.2, -200), (z*(20+29*i+d*.9*(1-i/5))+e_*.6, -108)], 15, 12, p) for i in range(5)]; b.kordon(egri([(z*2, -298), (z*(3+d), -210), I], False), sus, 5.5, h=2.8); sacak(b, [I, (z*80+e_*.6, -106), (z*158+e_*.3, -112)], sus, 20, 22, 4)
        if isik: b.isik(egri([(z*130, -280), (z*6, -280), (z*8, -130), (z*130, -130)]), (255, 110, 50), .20*isik, 22)
    if isik and kalkik > .02: b.isik(egri([(-3-44*kalkik, -296), (3+44*kalkik, -296), (3+80*kalkik, -130), (-3-80*kalkik, -130)]), (255, 180, 90), .5*isik, 6)
    if uc:                                                                                # dışarı sarkan kumaş ucu
        w = 8*math.sin(t*2.4)*(.4+perde); p = egri([(-10, -190, 's'), (16, -186, 's'), (30+w*.4, -140), (44+w, -84), (30+w*1.2, -52, 's'), (6+w, -78), (-14+w*.6, -60, 's'), (-16+w*.3, -120)]); b.parca(p, uc, 'atlas', 30, 12, 9); [b.kivrim([(0+7*i, -186), (6+10*i+w*.5, -120), (8+11*i+w, -66)], 6, 5, p) for i in range(3)]; b.kordon(p, SAFRAN, 3.2)
    # dam: gergin bez, saçaklı alınlık
    q = egri([(-186, -388, 's'), (-120, -424), (-40, -452), (0, -456), (40, -452), (120, -424), (186, -388, 's'), (0, -380)]); b.parca(q, kar(col, KIZIL, .35), 'kadife', 26, 26, 18); [b.kordon(egri([(v*.18*150, -454+3*abs(v)), (v*.62*150, -424), (v*165, -386)], False), sus, 4.4, h=2.4) for v in (-1, -.42, .42, 1)]
    D = dilim([(-186, -388), (0, -378), (186, -388)], 10, 22); p = egri([(-186, -396, 's'), (0, -386), (186, -396, 's')]+[(a, c) if i % 8 else (a, c, 's') for i, (a, c) in enumerate(D[::-1])]); b.parca(p, sus, 'atlas', 31, 8, 7); b.kordon(p, SAFRAN, 4)
    for i in range(1, 10): a, c = D[i*8]; b.parca(daire(a, c+5, 5.5), sus, 'sirma', 33, 5, 5, ol=.5)
    b.restore()
def fener(b, x, y, s=1., yan=1.):
    b.save(); b.tasi(x, y); b.olc(s); b.kordon(egri([(-15, 4), (0, -26), (15, 4)], False), ALTIN, 4); p = egri([(-17, 4), (17, 4), (21, 30), (14, 58), (-14, 58), (-21, 30)]); b.parca(p, SAFRAN, 'bez', 24, 14, 10, kal=.3); [b.ip(egri([(k*15, 5), (k*20, 30), (k*13, 57)], False), KAHVE, 2.6, 1., 1.5, .3) for k in (-.9, -.3, .3, .9)]; b.parca(dik(-18, 0, 18, 8, 3), ALTIN, 'sirma', 27, 4, 4, ol=.6); b.parca(dik(-15, 54, 15, 62, 3), ALTIN, 'sirma', 27, 4, 4, ol=.6)
    if yan: b.isik(p, (255, 190, 96), .95*yan, 3); b.isik(daire(0, 30, 70), (255, 140, 60), .22*yan, 26)
    b.restore()
def tarla(b, kirp, P, tohum=1, col=KUM, col2=ZEYTIN, n=9, der=230, a=.8, koyu=.30, egim=.0, dik_=True):
    """Tepenin üstüne yama yama tarla: her yamanın sürüm yönü ve tonu ayrı. P: tepenin sırt noktaları."""
    r = _r(33, tohum); Q = ornek(P, n*6+1); b.save(); b.kirp(kirp); S_ = [0]
    while S_[-1] < n*6: S_.append(min(n*6, S_[-1]+int(r.integers(4, 9))))
    for k in range(2):
        for i0, i1 in zip(S_[:-1], S_[1:]):
            u = Q[i0:i1+1]; ka = der*(k+egim); kb = der*(k+1)*r.uniform(.86, 1.1); c = kar(kar(col, col2, r.random()), SIYAH, koyu*r.random()); o = r.uniform(20, 70); p = egri([tuple(u[0]+[0, ka])+('s',)]+[tuple(q+[0, ka]) for q in u[1:-1:2]]+[tuple(u[-1]+[0, ka])+('s',), tuple(u[-1]+[o, kb])+('s',)]+[tuple(q+[o, kb]) for q in u[-2:0:-2]]+[tuple(u[0]+[o, kb])+('s',)])
            b.parca(p, c, ('kece', 'kadife', 'bez')[int(r.integers(3))], 9+k, 18, 7, a=a); b.save(); b.kirp(p); an = r.uniform(-.5, .5)+(1.2 if r.random() > .6 else 0); cx, cy = u.mean(0)+[0, (ka+kb)/2]; ca, sa = math.cos(an), math.sin(an)
            for j in range(-14, 15):
                e = j*19; b.dikis(yol([(cx-sa*e-ca*420, cy+ca*e-sa*420), (cx-sa*e+ca*420, cy+ca*e+sa*420)]), kar(c, KEMIK, .34), 9, 8, 2.2, .7*a, 1.6, faz=j*7)
            b.restore()
    b.restore()
def ot(b, X, y, s=1., col=ZEYTIN, tohum=1, t=0., cicek=None):
    """Tepe kenarında iplik iplik ot; y sayı ya da x'ten yüksekliğe giden fonksiyon."""
    r = _r(34, tohum); p, q = skia.Path(), skia.Path()
    for x in X:
        Y = y(x) if callable(y) else y
        for k in range(5): a = -1.57+(k-2)*.24+r.normal(0, .08)+.07*math.sin(t*2+x*.01); L = s*r.uniform(24, 44); p.moveTo(x+2*k-4, Y+4); p.quadTo(x+L*.5*math.cos(a), Y+L*.6*math.sin(a), x+L*math.cos(a)*1.25, Y+L*math.sin(a))
        if cicek and r.random() > .5: q.addCircle(x+r.uniform(-8, 8)*s, Y-s*r.uniform(30, 46), 4.2*s)
    b.ip(p, col, 2.6*s, 1., 2.2, .4); 
    if cicek: b.parca(q, cicek, 'atlas', 8, 4, 4)
__all__ = [n for n in globals() if not n.startswith('__')]
