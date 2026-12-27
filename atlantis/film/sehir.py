"""İki şehir: Matrakçı bakışı (yer yukarıdan, bina yandan). Her şehir merkezi (0,0), yarıçapı 400 olan bir damlanın içindedir."""
from su import *
def _rs(s): return np.random.default_rng(abs(int(s)))
def yer(c, x, y, k=1., a=0., ters=False):
    c.save(); c.translate(x, y); a and c.rotate(a); c.scale(-k if ters else k, k); return c
# ---- küçük parçalar (ayak noktası 0,0)
def ev(c, x, y, k=1., cati='kiremit', duvar='krem', ters=False):
    yer(c, x, y, k, 0, ters); koy(c, dik(-17, -22, 26, 22, 1.5), duz(duvar), [('kum', 2.2)], ('toprak', 1.4)); koy(c, dik(9, -20, 13, 20, 1), duz(kar(duvar, 'bal', .45)), (), ('toprak', 1.2))
    koy(c, yol([(-22, -20, 1), (-13, -36, 1), (10, -36, 1), (14, -20, 1)]), duz(cati), [(kar(cati, 'zirnik', .35), 2.4)], ('toprak', 1.4)); koy(c, yol([(10, -36, 1), (27, -18, 1), (14, -20, 1)]), duz(kar(cati, 'is_', .3)), (), ('toprak', 1.1))
    koy(c, dik(-9, -12, 8, 12, 3), duz('toprak')); c.restore()
def zeytin(c, x, y, k=1., renk='zeytin', s=0):
    r = _rs(s+11); yer(c, x, y, k); ciz(c, cizgi([(0, 0), (1.5, -8), (-1, -16)]), 'toprak', 4.2)
    for i in range(7): a = i/7*6.283+r.random()*.6; koy(c, daire(9*math.cos(a), -23+7*math.sin(a), 8.5+2*r.random()), duz(kar(renk, 'fistik', .55*r.random())), [(kar(renk, 'su', .35), 1.4), (renk, .1)])
    koy(c, daire(0, -24, 9), duz(kar(renk, 'is_', .18)), [(kar(renk, 'su', .30), 1.6), ('fistik', 1.)]); c.restore()
def servi(c, x, y, k=1., renk='yesil'):
    """iğneyle yukarı çekilmiş damla"""
    yer(c, x, y, k); p = yol([(0, 2), (-9, -10), (-8, -30), (0, -60, 1), (8, -30), (9, -10)]); koy(c, p, duz(renk), [(kar(renk, 'fistik', .5), 4.6), (renk, 2.8), (kar(renk, 'su', .4), 1.)]); c.restore()
def kaya(c, x, y, k=1., s=0):
    r = _rs(s+3); yer(c, x, y, k); koy(c, yol([(-16, 0), (-12-3*r.random(), -12), (-2, -19-5*r.random()), (11, -12), (16, 0), (0, 4)]), duz('toprak'), [('kum', 4.5), ('kiremit', 2.6), ('krem', 1)]); c.restore()
def tapinak(c, x, y, k=1., govde_='gumus', tepe='altin', n=6, w=120, h=58):
    yer(c, x, y, k)
    for i in range(3): koy(c, dik(-w/2-10+i*4, -5*(i+1), w+20-i*8, 5, 1), duz(kar(govde_, 'lacivert', .10*i)), (), ('civit', .9))
    koy(c, dik(-w/2, -15-h, w, h), duz(kar(govde_, 'civit', .62)))
    for i in range(n):
        q = -w/2+6+(w-12)*i/(n-1); koy(c, yol([(q-5, -15, 1), (q-4, -15-h*.5), (q-4.6, -15-h, 1), (q+4.6, -15-h, 1), (q+4, -15-h*.5), (q+5, -15, 1)]), duz(govde_), [(kar(govde_, 'beyaz', .8), 2.6), (kar(govde_, 'civit', .25), 1.)], ('civit', .8))
    koy(c, dik(-w/2-6, -23-h, w+12, 9, 1), duz(govde_), [('beyaz', 1.6)], ('civit', 1)); koy(c, yol([(-w/2-12, -23-h, 1), (0, -23-h-30, 1), (w/2+12, -23-h, 1)]), duz(tepe), [('isik', 5), (tepe, 3.2), ('beyaz', 1.1)], ('tunc', 1.2))
    for q in (-w/2-10, 0, w/2+10): yy = -23-h-(30 if q == 0 else 1); koy(c, yol([(q, yy+1), (q-4.5, yy-6), (q, yy-17, 1), (q+4.5, yy-6)]), duz(tepe), [('isik', 1.8)], ('tunc', .8))
    c.restore()
def saray(c, x, y, k=1., kat_=3, renk='krem', cati='gulbahar'):
    yer(c, x, y, k); w = 96.; yy = 0
    for i in range(kat_):
        koy(c, dik(-w/2, yy-26, w, 26, 1), duz(kar(renk, 'gul', .25*(i % 2))), [('kum', 2)], ('toprak', 1.1)); m = max(2, int(w/17))
        for j in range(m): koy(c, dik(-w/2+w*(j+.5)/m-3.4, yy-18, 6.8, 13, 3.4), duz('civit'), [('altin', .9)])
        c.drawPath(dik(-w/2+1, yy-25, w-2, 3.4, .4), duz(cati)); koy(c, dik(-w/2-.6, yy-30, w+1.2, 4.4, .6), duz('krem'), [('altin', 1.2)], ('toprak', .9)); yy -= 30; w *= .89      # çıkıntılı renkli saçak pagoda okunuyordu
    koy(c, yol([(-w*.52, yy, 1), (0, yy-w*.24, 1), (w*.52, yy, 1)]), duz('altin'), [('isik', 2.6)], ('tunc', 1)); c.drawPath(yol([(-w*.3, yy-2.5, 1), (0, yy-w*.15, 1), (w*.3, yy-2.5, 1)]), duz(cati)); c.restore()
def kule(c, x, y, k=1., renk='tunc', cati='gulbahar'):
    yer(c, x, y, k); koy(c, yol([(-9, 0, 1), (-7.5, -30, 1), (7.5, -30, 1), (9, 0, 1)]), duz(renk), [(kar(renk, 'isik', .55), 3.2), (renk, 1.6)], ('is_', 1.1)); koy(c, yol([(-11, -29, 1), (0, -46, 1), (11, -29, 1)]), duz(cati), [('altin', 1.8)], ('is_', 1)); koy(c, dik(-2, -17, 4, 9, 2), duz('is_')); c.restore()
def gemi(c, x, y, k=1., yelken='krem', govde_='toprak', seritr='nar', t=0., s=0, kurek=True, ters=False, a=0.):
    """yandan küçük gemi; su çizgisi y=0"""
    yer(c, x, y+1.6*math.sin(t*1.7+s), k, a+2.2*math.sin(t*1.3+s*1.7), ters); G = yol([(-46, -14, 1), (-40, -2), (-28, 6), (24, 6), (42, -4), (56, -22, 1), (38, -10), (0, -5), (-30, -8)])
    if kurek:
        for i in range(7): q = -26+i*9; f = 5*math.sin(t*3.2+s); ciz(c, cizgi([(q, 0), (q-7+f, 15)]), 'krem', 1.5)
    koy(c, G, duz(govde_), [('kiremit', 4), ('krem', 1.2)], ('is_', 1.2)); ciz(c, cizgi([(0, -6), (0, -64)]), 'is_', 2.4); b = 5+3*math.sin(t*.9+s)
    koy(c, yol([(-24, -60, 1), (22, -60, 1), (26+b, -36), (20, -13, 1), (-22, -13, 1), (-18+b, -36)]), duz(yelken), [(seritr, 5.5), (yelken, 4), (kar(yelken, 'kum', .8), 1.2)], ('is_', 1)); c.restore()
def fil(c, x, y, k=1., t=0., s=0, ters=False):
    yer(c, x, y, k, 0, ters); f = math.sin(t*2+s); g = kar('kalay', 'toprak', .42); g2 = kar(g, 'is_', .32)
    for q, z in ((-14, -1), (13, 1)): koy(c, yol([(q-5, -20, 1), (q-5+3*f*z, 0, 1), (q+5+3*f*z, 0, 1), (q+6, -20, 1)]), duz(g2))
    koy(c, yol([(-25, -22), (-22, -39), (-4, -46), (16, -44), (25, -50), (37, -47), (41, -35), (41+2*f, -18), (46+3*f, -7), (41+3*f, -5), (35+2*f, -17), (32, -27), (25, -21), (22, -12), (0, -14), (-16, -12)]), duz(g), [(kar(g, 'su', .55), 3.6), (g, 2.2), (kar(g, 'su', .4), .9)], (g2, 1))
    for q, z in ((-19, 1), (19, -1)): koy(c, yol([(q-5.5, -20, 1), (q-5+3*f*z, 1, 1), (q+5+3*f*z, 1, 1), (q+6, -20, 1)]), duz(g), [(kar(g, 'su', .45), 1.6)], (g2, .8))
    koy(c, yol([(22, -46), (13, -42), (12, -29), (20, -24), (28, -32)]), duz(kar(g, 'gul', .35)), [(kar(g, 'su', .6), 2.2)], (g2, .9)); koy(c, yol([(35, -26, 1), (47, -23), (52, -30, 1), (45, -26)]), duz('beyaz')); koy(c, daire(33, -38, 1.5), duz('is_')); ciz(c, cizgi([(-24, -33), (-30, -24), (-29, -15)]), g2, 2); c.restore()
@functools.lru_cache(8)
def kutup(ad, renkler, sarim=6, N=2600):
    """desen halka boyunca akar: açı → x, yarıçap → y"""
    p = np.asarray(_desen_im(ad, renkler, 0).toarray(colorType=skia.kRGBA_8888_ColorType)); y, x = np.mgrid[0:N, 0:N].astype(f32); x = x-N/2+.5; y = y-N/2+.5; r = np.hypot(x, y); a = np.arctan2(y, x)/6.2832+.5; n = p.shape[0]
    u = (a*sarim % 1)*n; v = (r*1.35*2*1600/N) % n; return skia.Image.fromarray(np.ascontiguousarray(cv2.remap(p, u.astype(f32), v.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)), colorType=skia.kRGBA_8888_ColorType)
def kboya(ad, renkler, aci=0., k=1., N=2600, sarim=6):
    m = skia.Matrix(); m.setRotate(aci); m.preScale(k*860/N, k*860/N); m.preTranslate(-N/2, -N/2); return skia.Paint(AntiAlias=True, Shader=kutup(ad, tuple(renkler), sarim, N).makeShader(skia.TileMode.kClamp, skia.TileMode.kClamp, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), m))
DENIZ = ('mavi', 'civit', 'lacivert', 'turkuaz', 'acik')
def maden(c, r, w, renk, t, isik='isik', ry=1.):
    """parlayan sur: halka + üstünde gezen ışık"""
    koy(c, halka(0, 0, r+w/2, r-w/2, ry), duz(renk), [(kar(renk, isik, .6), w*.30), (renk, w*.17), (kar(renk, 'is_', .5), 1.2)], ('is_', 1.2)); n = max(24, int(r*.42))
    for i in range(n): a = i/n*6.2832; b = max(0, math.cos(a-t*.55))**7+max(0, math.cos(a+2.4-t*.32))**11; koy(c, daire(r*math.cos(a), r*ry*math.sin(a), w*.17+w*.10*b), duz(kar(kar(renk, isik, .35), 'beyaz', min(1, b))))
def insan(c, x, y, k=1., renk='kiremit', t=0., s=0, yurur=1., ters=False, yuk=None, ten='ten', sac='toprak'):
    """uzaktan insan: giysisi tek damla"""
    f = math.sin(t*5+s)*yurur; yer(c, x, y-abs(f)*.8, k, f*2.2, ters); [ciz(c, cizgi([(q, -7), (q+z*3.4*f, 0)]), ten, 2.6) for q, z in ((-2.2, 1), (2.2, -1))]
    koy(c, yol([(0, -29), (-5.4, -25), (-7.4, -13), (-8.6, -4), (0, -2.6), (8.6, -4), (7.2, -13), (5.4, -25)]), duz(renk), [(kar(renk, 'krem', .4), 1.8), (kar(renk, 'toprak', .3), .7)]); ciz(c, cizgi([(-3.6, -22), (-9-1.6*f, -14)]), kar(renk, 'toprak', .25), 3); koy(c, daire(-.4, -33.4, 4.9, 5.3), duz(ten)); c.drawPath(yol([(-3.8, -36.8), (0, -40), (5, -37), (5.2, -30.6), (2.4, -33)]), duz(sac))
    if yuk == 'testi': koy(c, yol([(-3, -50), (-6, -45), (-3, -39.6), (3, -39.6), (6, -45), (3, -50)]), duz('kiremit'), [('krem', 1)])
    elif yuk == 'demet': koy(c, yol([(-13, -26), (-3, -31), (12, -24), (11, -19), (-3, -25), (-12, -21)]), duz('zirnik'), [('bal', 1.6)])
    c.restore()
def koyun(c, x, y, k=1., t=0., s=0, ters=False):
    yer(c, x, y, k, 0, ters); e = 2.2*max(0, math.sin(t*1.1+s)); [ciz(c, cizgi([(q, -6), (q, 0)]), 'toprak', 1.9) for q in (-5, -1, 4, 7)]; koy(c, yol([(-10, -9), (-7, -15), (0, -16.5), (8, -15), (11, -9), (7, -4), (-6, -4)]), duz('krem'), [('kum', 3), ('beyaz', 1.6)], ('bal', .8)); koy(c, daire(-12, -12+e, 3.6, 4.2), duz('toprak')); c.restore()
# ---- birinci şehir
def bel(c, u, x, y, f):
    """damladan açılan parça: u 0→1; önce renkli damla, sonra şekil"""
    if u <= 0: return
    if u >= 1: return f()
    k = 1-math.cos(min(1, u)*math.pi*.5)**3; k *= 1+.18*math.sin(u*math.pi); c.save(); c.translate(x, y-12); c.scale(k, k); c.translate(-x, -y+12); f(); c.restore()
    if u < .55: koy(c, daire(x, y-12, 17*math.sin(u/.55*math.pi)), duz('krem', .9), [('altin', 1.5)])
def sira(u, i, n, ort=.35):
    """n parçadan i'nincinin kendi 0..1'i"""
    return max(0., min(1., (u*(1+ort)-i/max(1, n))/ort))
def _nobet(c, x, y, t, i):
    c.save(); c.translate(x, y); c.scale(1.12, 1.12); s = .5*math.sin(t*1.3+i); ciz(c, cizgi([(9+s, -47), (8, 1)]), 'is_', 1.7); c.drawPath(yol([(9+s, -57, 1), (6+s, -47), (12+s, -47)]), duz('is_')); koy(c, yol([(0, -29), (-6, -24), (-8, -3), (8, -3), (6, -24)]), duz('asi'), [('krem', 1.6)], ('is_', .8)); koy(c, daire(0, -33, 5, 5.6), duz('ten2')); koy(c, yol([(-6.4, -32, 1), (-6, -38), (0, -42), (6, -38), (6.4, -32, 1), (0, -35)]), duz('tunc'), [('isik', 1.4)], ('is_', .8)); koy(c, daire(-3.5, -15, 9.6), duz(('kiremit', 'bal')[i % 2]), [('tunc', 2.6), ('isik', 1)], ('is_', 1)); c.restore()
def sade(c, t=0., tarla=1., agac=1., pinar=1., evler=1., tepe=1., halk=1., asker=1.):
    G = ('fistik', 'zeytin', 'kum', 'bal', 'yesil'); r = _rs(4); D = daire(0, 0, 400); c.save(); c.clipPath(D, True)
    c.drawPaint(boya('battal', ('fistik', 'zeytin', 'kum', 'bal', 'yesil'), .72, 0, -200, -300))
    for i, (x, y, w, h, a, q) in enumerate([(-250, 190, 190, 120, -18, 0), (-60, 270, 210, 110, 6, 1), (170, 240, 200, 120, 20, 2), (-330, 20, 130, 150, 8, 1), (320, 60, 130, 170, -10, 0)]):
        v = sira(tarla, i, 5); v = v*v*(3-2*v)
        if v <= 0: continue
        c.save(); c.translate(x, y); c.rotate(a); c.scale(v, v); koy(c, yol([(-w/2, -h/2), (w/2, -h/2), (w/2+8, h/2), (-w/2-6, h/2)], ger=.25), boya('tarakli', [('kum', 'zeytin', 'fistik', 'bal', 'yesil'), ('fistik', 'yesil', 'zeytin', 'kum', 'bal'), ('bal', 'kiremit', 'kum', 'zeytin', 'toprak')][q], .55, 90, x, y), [('krem', 2.4)], ('zeytin', 2)); c.restore()
    for k_, (w, h, r1, r2) in enumerate([(300, 215, 'kum', 'kiremit'), (240, 168, 'bal', 'kum'), (178, 122, 'kiremit', 'krem'), (128, 84, 'kum', 'bal')]):
        v = sira(tepe, k_, 4, .5); v = 1-(1-v)**3
        if v <= 0: continue
        w, h = w*v, h*v
        P = [(w*math.cos(a)*(1+.07*math.sin(3*a+k_*1.3)), -52-k_*20+h*math.sin(a)*(1+.06*math.cos(2*a+k_))) for a in np.linspace(0, 6.283, 15)[:-1]]; koy(c, yol(P), boya('iri', ('kum', 'bal', 'zeytin', 'kum', 'toprak') if k_ % 2 == 0 else ('bal', 'kum', 'fistik', 'bal', 'kum'), .5, 30*k_), [('krem', 9), (r1, 6.5), (r2, 2.4)], ('toprak', 1.4))
    if asker > 0:                                                                                                                        # tepenin sırtında nöbet: kalkan ve mızrak
        for i, x in enumerate((-128, -92, -54, -14, 28, 68, 104, 138)): bel(c, sira(asker, i, 8), x, -168+.0021*x*x, lambda: _nobet(c, x, -168+.0021*x*x, t, i))
    if pinar > 0: S = [(8, -86), (30, -40), (-6, 10), (34, 70), (6, 140), (54, 220), (40, 330), (70, 420)]; c.save(); c.clipRect(skia.Rect.MakeLTRB(-400, -140, 400, -140+560*yumusak(pinar))); c.drawPath(serit(S, (5, 8, 9, 12, 14, 18, 24, 30), 60), boya('dalga', DENIZ, .5, 90, 60, t*14)); [ciz(c, cizgi([(x+q, y) for x, y in S]), 'krem', 1.6, .8) for q in (-3, 5)]; c.restore(); koy(c, daire(6, -92, 15*min(1, pinar*5), 9*min(1, pinar*5)), duz('mavi'), [('krem', 2.6), ('acik', 4.6)], ('toprak', 1.6))
    E = [(-104, -106), (-62, -120), (-20, -128), (30, -130), (74, -122), (112, -104), (-92, -66), (-50, -76), (56, -76), (96, -64)]
    for i, (x, y) in enumerate(sorted(E, key=lambda q: q[1])): bel(c, sira(evler, i, 10), x, y, lambda: ev(c, x, y, 1.18))
    for i, (x, y) in enumerate([(-150, -20), (-196, -62), (170, -10), (210, -58), (-120, 60), (120, 50), (-215, 70), (232, 92), (-160, 118), (160, 130), (-20, 180), (-300, -110), (300, -120), (-262, -180), (262, -196), (-90, 330), (150, 330), (-190, 270), (258, 286), (-330, 130), (340, 170)]): q = 1.15+.3*r.random(); bel(c, sira(agac, i, 21), x, y, lambda: zeytin(c, x, y, q, s=i))
    if halk > 0:                                                                                                                         # su taşıyan, tarladan dönen, aynı sofraya oturan insanlar
        L = []; koy(c, daire(6, -40, 40*min(1, halk*2), 13*min(1, halk*2)), duz('toprak'), [('bal', 3), ('krem', 1)]); [koy(c, daire(6+q, -43, 3.4, 2), duz('krem'), [('kiremit', 1)]) for q in (-24, -8, 9, 25)]
        for i, (x0, y0, x1, y1, T_, r_, yk) in enumerate([(16, -84, -150, 40, 26, 'krem', 'testi'), (-250, 170, -90, -52, 34, 'kiremit', 'demet'), (190, 200, 66, -50, 30, 'zeytin', 'demet'), (-20, 200, -36, 10, 24, 'bal', None), (120, 30, 20, -74, 22, 'gul', 'testi')]): u = (t/T_+i*.23) % 2; g_ = u > 1; u = 2-u if g_ else u; L.append((y0+(y1-y0)*u, x0+(x1-x0)*u, r_, i, 1., (x1 > x0) != g_, yk))
        L += [(-34+dy, x, r_, 7+j, 0., x < 6, None) for j, (x, dy, r_) in enumerate(((-42, 0, 'asi'), (-16, 14, 'krem'), (28, 14, 'yesil'), (54, 0, 'bal')))]
        for y, x, r_, i, w, te, yk in sorted(L): bel(c, sira(halk, i % 9, 9), x, y, lambda: insan(c, x, y, .82, r_, t, i, w, te, yk, sac=('toprak', 'is_', 'kum')[i % 3]))
        for i, (x, y) in enumerate(((-240, -30), (-262, -14), (-226, -8), (-282, -34), (-250, 6))): bel(c, sira(halk, i, 5), x, y, lambda: koyun(c, x+5*math.sin(t*.2+i), y, 1., t, i, i % 2 > 0))
    for i, (x, y) in enumerate([(-150, -230), (-110, -262), (150, -244), (190, -226), (-240, -270), (60, -300), (-30, -306)]): bel(c, sira(agac, i, 7), x, y, lambda: servi(c, x, y, .95))
    c.restore(); ciz(c, D, 'krem', 7); ciz(c, D, 'zeytin', 2.4)
# ---- ikinci şehir
HR = (400, 316, 252, 190, 142, 100)   # dış sur, deniz3, kara2, deniz2, kara1/deniz1, merkez
def pinarlar(c, t, u):
    """sıcak ve soğuk iki kaynak"""
    for x, r1, r2, sicak in ((-66, 'nar', 'gul', 1), (68, 'mavi', 'acik', 0)):
        yer(c, x, 92, u*.92); koy(c, daire(0, 0, 21, 11), duz('krem'), [('tunc', 1.4)], ('toprak', 1)); koy(c, daire(0, -1, 16, 7.5), duz(r1), [(r2, 3), ('krem', 1)])
        for i in range(3): q = (t*(.55 if sicak else .9)+i/3) % 1; h_ = 1.5 if sicak else .8; c.drawPath(serit([(-8+8*i, -4-q*30*h_), (-2+8*i+5*math.sin(t*1.7+i), -16-q*34*h_), (-9+8*i-4*math.sin(t*1.3+i), -28-q*38*h_)], (.3, 2.2 if sicak else 1.5, .2), 12), duz('krem' if sicak else r2, .62*min(1, (1-q)*q*4.4)))
        c.restore()
def halkali(c, t=0., parla=1., gemi_=1., fil_=1., halka_=1., kopru=1., sur=1., saray_=1., evler=1., pinar=1.):
    r = _rs(9); D = daire(0, 0, 400); K = ('kum', 'kiremit', 'bal', 'krem', 'zeytin'); c.save(); c.clipPath(D, True); h = [1-(1-sira(halka_, i, 4, .45))**3 for i in range(4)]
    c.drawPath(D, kboya('tas', K)); Rn = [HR[1]*h[0], HR[2]*h[1], HR[3]*h[2], HR[4]*h[3]]
    for q, b in zip(Rn, (kboya('dalga', DENIZ, t*3), kboya('tas', ('kum', 'bal', 'kiremit', 'zeytin', 'krem'), 40), kboya('dalga', DENIZ, -t*4), boya('tas', ('zirnik', 'bal', 'altin', 'kum', 'isik'), .3, 25, 60, 20))):
        if q > 1: c.drawPath(daire(0, 0, q), b); ciz(c, daire(0, 0, q), 'krem', 4.5); ciz(c, daire(0, 0, q), 'toprak', 1.3)
    if kopru > 0:
        L = 410-(410-HR[4])*yumusak(kopru); c.save(); c.clipPath(yol([(-19, HR[4]-14, 1), (19, HR[4]-14, 1), (27, 410, 1), (-27, 410, 1)]), True); c.clipRect(skia.Rect.MakeLTRB(-60, L, 60, 410)); c.drawPaint(boya('dalga', DENIZ, .55, 90, 30, -t*18)); c.restore()                    # tek kanal, güneyden
        for q in (-1, 1): z = [(q*(19+8*(y-HR[4]+10)/(404-HR[4]+10)), y) for y in (max(L, HR[4]-10), 404)]; ciz(c, cizgi(z), 'krem', 4.5); ciz(c, cizgi(z), 'toprak', 1.2)
        w = (400-HR[4]+6)*yumusak(kopru); c.save(); c.rotate(-34); koy(c, dik(HR[4]-22, -10, w, 20, 2), duz('krem'), [('kum', 3), ('bal', 1.4)], ('toprak', 1.4)); [ciz(c, cizgi([(HR[4]-10+i*21, -9), (HR[4]-10+i*21, 9)]), 'bal', 1.2) for i in range(12) if HR[4]-10+i*21 < HR[4]-22+w]; c.restore()                                                     # tek köprü yolu, çaprazdan
    for i, (R_, w, re_, f, is_) in enumerate(((392, 15, 'tunc', 0, 'isik'), (HR[2]-9, 13, 'kalay', 2, 'beyaz'), (HR[4]-9, 14, 'nar', 4, 'isik'))):
        u = sira(sur, i, 3, .4)
        if u > 0: maden(c, R_, w*u, re_, t*(1+.4*(i == 2))+f, is_)
    N = []
    for R_, n, k_ in ((352, 36, 1.0), (222, 20, .86)):
        for i in range(n):
            a = i/n*6.2832+.06; x, y = R_*math.cos(a), R_*math.sin(a); d = math.degrees(a) % 360; z = r.random(4)
            if abs(d-90) < (9 if R_ > 300 else 13) or abs(d-326) < 9 or (R_ < 300 and (d < 62 or min(abs(d-q) for q in (292, 158, 352)) < 12) and r.random() < 2):
                if R_ < 300 and i % 2 == 0 and abs(d-326) > 9: N.append((y+9, 's', x*1.06, y*1.06+7, k_*.9, i))
                continue
            N.append((y+9, 'e' if z[0] < .68 else 's', x+z[1]*14-7, y+9+z[2]*14-7, k_*(.9+.25*z[3]), i))
    if sur > .9: N += [(R_*math.sin(math.radians(a)), 'k', R_*math.cos(math.radians(a))*(.62 if R_ < 200 else .42), R_*math.sin(math.radians(a))+14, 1.25, 0) for a, R_ in ((116, HR[1]), (64, HR[1]), (120, HR[3]), (60, HR[3]))]
    if fil_ > 0:
        for i, (a0, yon) in enumerate(((292, 1), (158, -1), (3, 1), (20, 1), (39, 1))): a = math.radians(a0+(yon*6*math.sin(t*.25+i) if i < 2 else -1.6*(t % 60)+48)); N += [(222*math.sin(a)+16, 'f', 222*math.cos(a), 222*math.sin(a)+16, (.62, .62, .70, .56, .65)[i], i+1)] if i < 2 or -75 < math.degrees(a) < 75 else []
    n = len(N)
    for j, (y_, q, x, y, k_, i) in enumerate(sorted(N)):
        f = (lambda: ev(c, x, y, k_, ('gulbahar', 'kiremit', 'nar')[i % 3], 'beyaz', i % 2 > 0)) if q == 'e' else (lambda: servi(c, x, y, k_*.8)) if q == 's' else (lambda: kule(c, x, y, k_)) if q == 'k' else (lambda: fil(c, x, y, k_, t*1.3, i, i >= 3)); bel(c, sira(evler, j, n) if q in 'es' else fil_ if q == 'f' else 1, x, y, f)
    if gemi_ > 0:
        G = [(200, 284, .62), (238, 284, .56), (300, 285, .6), (150, 284, .6), (20, 284, .58), (212, 167, .44), (15, 167, .44)]
        for i, (a, R_, k_) in enumerate(G): a = math.radians(a+t*2.2*(1 if R_ > 200 else -1)); x, y = R_*math.cos(a), R_*math.sin(a)+10; bel(c, sira(gemi_, i, 8), x, y, lambda: gemi(c, x, y, k_, ('beyaz', 'krem')[i % 2], 'toprak', ('nar', 'altin', 'gulbahar')[i % 3], t, i, ters=math.sin(a)*(1 if R_ > 200 else -1) < 0))
        gemi_ >= 1 and gemi(c, 0, 352-(t*9) % 60, .6, 'beyaz', 'toprak', 'altin', t, 5)
    if saray_ > 0: bel(c, sira(saray_, 0, 3, .5), -62, 26, lambda: saray(c, -62, 26, .72)); bel(c, sira(saray_, 1, 3, .5), 64, 28, lambda: saray(c, 64, 28, .72, 3, 'krem', 'turkuaz')); bel(c, sira(saray_, 2, 3, .5), 0, 66, lambda: tapinak(c, 0, 66, 1.12))
    if pinar > 0: pinarlar(c, t, yumusak(pinar))
    if parla > 0: c.drawPath(daire(0, -30, 230), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((0, -30), 230, [ren('isik', .42*parla), ren('isik', 0)]), BlendMode=skia.BlendMode.kPlus))
    c.restore(); ciz(c, D, 'krem', 7); ciz(c, D, 'tunc', 2.4)
from su import _desen_im
