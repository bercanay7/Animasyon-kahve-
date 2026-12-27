"""B: Solon, deniz, Nil, Sais"""
from film import *
KOLLAR = [(('kiremit', 'asi', 'bal', 'krem', 'kiremit'), 'ten', 'isaret'), (('fistik', 'zeytin', 'kum', 'krem', 'fistik'), 'ten2', 'acik'), (('gul', 'mercan', 'krem', 'beyaz', 'gul'), 'ten', 'acik'), (('turkuaz', 'yesim', 'krem', 'acik', 'turkuaz'), 'tenk', 'isaret'), (('kum', 'bal', 'krem', 'toprak', 'kum'), 'ten', 'acik'), (('mor', 'gulbahar', 'gul', 'krem', 'mor'), 'ten2', 'isaret'), (('acik', 'mavi', 'krem', 'beyaz', 'acik'), 'ten', 'acik')]
for i, (b, tn, p) in enumerate(KOLLAR): KIM[f'k{i}'] = dict(ten=tn, bez=b, kenar=b[1], yas=0, sac=None, sakal=0, sacb=None)
def sutunlar(c, X, y0, y1, w, renk=('krem', 'beyaz', 'kum', 'acik', 'krem'), koyu='kum'):
    for x in X:
        koy(c, yol([(x-w*.5, y1, 1), (x-w*.46, (y0+y1)/2), (x-w*.40, y0, 1), (x+w*.40, y0, 1), (x+w*.46, (y0+y1)/2), (x+w*.5, y1, 1)]), boya('kumas', renk, .7, 0, x, 0, goz=0), [(koyu, 4)], None)
        for i in range(5): q = (i-2)*w*.17; ciz(c, cizgi([(x+q*.86, y0+8), (x+q, y1)]), kar(renk[0], koyu, .8), 3)
        koy(c, dik(x-w*.62, y0-w*.32, w*1.24, w*.34, 8), duz(renk[0]), [(koyu, 4), ('beyaz', 1.6)], (koyu, 1.5))
def solon_kapi(k, t):
    """her gün biri gelir: uzanan kollar"""
    c = k.c; t0 = Z['B02'][0]; c.drawPaint(boya('hafif', ('krem', 'acik', 'mavi', 'acik', kar('acik', 'mavi', .4)), 1.7, 15, 200, 80)); sutunlar(c, (170, 560, 950, 1340, 1730), 60, 900, 120); koy(c, yol([(-40, 860), (500, 845), (1100, 868), (1960, 850), (1960, 1120, 1), (-40, 1120, 1)]), boya('tas', ('kum', 'bal', 'krem', 'kiremit', 'kum'), .8), [('krem', 6), ('bal', 2.5)])
    a = kel('B02', 'Her gün'); g = ara(t, a, a+3.2)
    w = ara(t, t0-1.2, t0-.4)*(1-ara(t, a, a+.5)); st = (a-t0+1.4)/4.8; y5 = min(4.78, max(0, (t-t0+1.4)/st)); f5 = y5 % 1; q5 = f5/.78 if f5 < .78 else 1-yumusak((f5-.78)/.22); hx = -270+150*q5*w+(1-w)*70+10*g; hy = 176+13*(int(y5)+yumusak((f5-.78)/.22))*w-16*math.sin(math.pi*max(0, (f5-.78)/.22))*w+2.5*math.sin(t*15)*w-(1-w)*20+14*math.sin(t*1.9)*g
    def tablet():
        c.save(); c.translate(1000, 905); c.rotate(-2); koy(c, yol([(-330, -150, 1), (250, -150, 1), (330, 40, 1), (-400, 40, 1)]), boya('kumas', ('bal', 'kum', 'kiremit', 'toprak', 'bal'), .7, 90, 0, 0, goz=0), [('krem', 9), ('toprak', 4)], ('toprak', 3)); koy(c, dik(-400, 40, 730, 34, 3), duz('toprak'), [('bal', 3)])
        for i in range(5):
            y = -118+i*32; u = max(0, min(1, ((t-t0+1.4)/st-i)/.78)); X0, X1 = -290-i*14, 210+i*13
            for j in range(int(15*u)): x = X0+(X1-X0)*j/15; z = (i*7+j*5) % 4; ciz(c, cizgi([(x, y), (x+(4, 13, 9, 15)[z], y-(13, 3, 14, 9)[z]), (x+19, y+(0, -3, 2, -12)[z])], ger=.2), 'is_', 3)
        c.restore()
    X0_ = 1440+26*g; yarim(c, 'solon', X0_, 330, 2.35, False, t, 1, egik=3+5*g, one=-6*g, kas=.1+.9*g, bak=-.9*w+.5*math.sin(t*2.1)*g, agiz=.0); tablet(); n = 1.6*math.sin(t*1.35+2.1)
    c.save(); c.translate(X0_, 330); c.scale(2.35, 2.35); c.save(); c.rotate(-24, hx-24, hy); c.drawPath(serit([(hx-20, hy-32), (hx-26, hy+34)], (3, 2.2, .6)), duz('asi')); c.restore(); kol(c, 'solon', (-34, 196), (hx, hy), 1, L=(112, 118), w=(36, 28, 21), poz='tut', ela=-10); c.restore()
    for i in range(7):
        u = yumusak((t-a-i*.42)/.8)
        if u <= 0: continue
        y = 210+118*i+(18 if i % 2 else -10); x = 560+150*((i*37) % 5)/4+(-60 if i in (0, 6) else 60)+22*math.sin(t*2.2+i*1.7); c.save(); c.translate(-60-980*(1-u), y+60+(1-u)*(-130 if i < 3 else 130)); c.scale(-2.1, 2.1); kol(c, f'k{i}', (0, 40 if i < 3 else -20), (-(x+60)/2.1, -28+6*math.sin(t*2.6+i)), 1 if i < 3 else -1, L=(210, 200), w=(52, 40, 27), poz=KOLLAR[i][2], elk=1.35, elters=i % 3 == 1); c.restore()
def gokyuzu(c, t, renk=('krem', 'acik', 'gumus', 'beyaz', 'gul'), k=1.25): c.drawPaint(boya('bulbul', renk, k, 0, -t*9, 40+4*math.sin(t*.3)))
def dalgalar(c, t, y0, n=6, dy=78, renk=DENIZ, hiz=1., one=None, one_i=2):
    """kıyıdan öne dalga şeritleri; one: şeritlerin arasına çizilen"""
    for i in range(n):
        y = y0+i*dy*(1+.10*i); a = 13+5.5*i; f = .0050-.00035*i; P = [(x, y+a*math.sin(x*f+t*hiz*(.7+.12*i)*(1 if i % 2 else -1)+i*1.9)+a*.4*math.sin(x*f*2.3-t*hiz*.9+i)) for x in range(-120, 2061, 90)]; p = yol(P+[(2060, 1200, 1), (-120, 1200, 1)])
        koy(c, p, boya('dalga', [DENIZ, ('civit', 'lacivert', 'mavi', 'turkuaz', 'gece'), ('turkuaz', 'mavi', 'acik', 'lacivert', 'yesim')][i % 3] if renk is DENIZ else renk, .8+.12*i, 0, t*hiz*(26+9*i)*(1 if i % 2 else -1), y), [('krem', 7+i), ('acik', 4+i*.6), ('civit', 1.6)])
        if one and i == one_i: one()
def solon_gemi(k, t):
    c = k.c; u = (t-Z['B02'][1]+3.4); gokyuzu(c, t); koy(c, daire(1500, 240, 92), duz('isik'), [('krem', 10), ('zirnik', 5)])
    c.save(); c.translate(-u*46, 0); koy(c, yol([(-200, 470), (60, 392), (240, 350), (430, 372), (560, 440), (760, 500), (760, 700, 1), (-200, 700, 1)]), boya('iri', ('kum', 'bal', 'fistik', 'zeytin', 'kiremit'), .8), [('krem', 7), ('bal', 3)], ('toprak', 1.5)); [ev(c, x, y, 1.6) for x, y in ((180, 372), (260, 362), (340, 376), (424, 398))]; [zeytin(c, x, y, 1.7, s=x) for x, y in ((90, 400), (500, 432), (590, 470))]; c.restore()
    def g():
        x = 640+u*74; y = 596+11*math.sin(t*1.1); gemi(c, x, y, 4.1, 'beyaz', 'toprak', 'lacivert', t, 0, a=2*math.sin(t*.9)); c.save(); c.clipRect(skia.Rect.MakeLTRB(x-300, y-400, x+300, y-8)); c.translate(x+82, y-56); c.rotate(2*math.sin(t*.9)); c.scale(.30, .30); yarim(c, 'solon', 0, -205, 1.0, True, t, 1); c.restore()
        koy(c, yol([(x-196, y-58, 1), (x-160, y-8), (x-110, y+25), (x+100, y+25), (x+176, y-16), (x+236, y-92, 1), (x+150, y-42), (x, y-20), (x-120, y-32)]), boya('kumas', ('toprak', 'kiremit', 'asi', 'bal', 'toprak'), .5, 90, x, y, goz=0), [('kiremit', 12), ('krem', 5), ('toprak', 2)], ('is_', 3))
    dalgalar(c, t, 560, one=g, one_i=0)
def nil(k, t):
    """delta yukarıdan: ırmak tarak gibi kollara ayrılır, gemi bir koldan içeri girer"""
    c = k.c; t0 = Z['B03'][0]; u = t-t0; z = 1+.10*ara(t, t0-1, t0+3.4); c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-960, -540); c.drawPaint(boya('battal', ('kum', 'bal', 'kum', 'zirnik', 'krem'), 1.1, 10)); D = [(-140, 1130, 1), (-140, 190), (330, 235), (960, 215), (1560, 238), (2060, 180), (2060, 1130, 1)]
    yesil_ = yol([(960, 1010), (300, 230), (640, 205), (960, 200), (1300, 206), (1640, 232)]); koy(c, yesil_, boya('tarakli', ('fistik', 'yesil', 'zeytin', 'kum', 'fistik'), .8, 0, 0, 0), [('krem', 10), ('bal', 4)])
    deniz_ = yol([(-100, -100, 1), (-100, 180), (300, 232), (640, 208), (960, 198), (1300, 210), (1640, 236), (2040, 170), (2040, -100, 1)]); koy(c, deniz_, boya('dalga', DENIZ, 1., 0, t*30, 0), [('krem', 11), ('acik', 6)])
    q = ara(t, t0-1.2, t0+1.6); W_ = boya('dalga', DENIZ, .6, 90, 0, t*36)
    for i, X in enumerate((360, 640, 960, 1290, 1600)):
        P = [(960, 1200), (960, 1000), (960+(X-960)*.42+20*math.sin(i*2), 640), (960+(X-960)*.86, 390), (X, 170)]; c.drawPath(serit(P, (30, 26, 17, 15, 20), 50), duz('krem')); c.drawPath(serit(P, (24, 20, 12, 10, 15), 50), W_)
    for i, (x, y) in enumerate([(520, 330), (820, 360), (1130, 330), (1430, 350), (760, 560), (1150, 560), (330, 640), (1540, 660), (250, 880), (1650, 900), (700, 870), (1230, 850)]): _palmiye(c, x, y, 1.5 if y < 600 else 1.9, t, i)
    for x, y in ((300, 760), (1500, 800), (1590, 830)): _piramit(c, x, y, 1.)
    v = yumusak((u+.4)/3.4); q = 1-v; X, Y = (640*q**2+2*q*v*690+v*v*822), 150+390*v; X = float(np.interp(Y, (150, 170, 390, 640), (640, 640, 685, 826))); gemi(c, X, Y, 1.35, 'beyaz', 'toprak', 'lacivert', t, 2)
    _tapinakcik(c, 905, 560, 1.35); c.restore()
def _palmiye(c, x, y, k, t, s):
    yer(c, x, y, k); c.drawPath(serit([(0, 0), (3, -16), (1+2*math.sin(t+s), -36)], (3, 2.2, 1.8)), duz('toprak'))
    for i in range(7): a = -2.9+i*.45+.05*math.sin(t*1.4+s+i); X, Y = 1+2*math.sin(t+s), -36; c.drawPath(serit([(X, Y), (X+13*math.cos(a), Y+11*math.sin(a)-3), (X+24*math.cos(a), Y+18*math.sin(a)+6)], (1.4, 4., .3)), duz('yesil' if i % 2 else 'zeytin'))
    c.restore()
def _piramit(c, x, y, k): yer(c, x, y, k); koy(c, yol([(-62, 0, 1), (0, -78, 1), (62, 0, 1)]), duz('bal'), [('krem', 5), ('kum', 3)], ('toprak', 1.4)); koy(c, yol([(0, -78, 1), (62, 0, 1), (18, 0, 1)]), duz('kiremit'), (), ('toprak', 1.2)); c.restore()
def _tapinakcik(c, x, y, k): yer(c, x, y, k); [koy(c, yol([(q-26, 0, 1), (q-19, -56, 1), (q+19, -56, 1), (q+26, 0, 1)]), duz('kum'), [('krem', 4), ('bal', 2)], ('toprak', 1.5)) for q in (-34, 34)]; koy(c, dik(-12, -36, 24, 36), duz('asi'), [('altin', 2)], ('toprak', 1.2)); koy(c, dik(-64, -62, 60, 7, 1), duz('turkuaz'), (), ('toprak', 1)); koy(c, dik(4, -62, 60, 7, 1), duz('turkuaz'), (), ('toprak', 1)); c.restore()
# ---- Sais tapınağının içi
YAZI = ['dalga', 'kus', 'kamis', 'goz', 'tuy', 'ay', 'agac', 'balik']
def im_(c, q, x, y, k, renk='asi'):
    yer(c, x, y, k)
    if q == 'dalga': [ciz(c, cizgi([(-15+i*6, d+(-3 if i % 2 else 3)) for i in range(6)], ger=0), renk, 2.4) for d in (-6, 2)]
    elif q == 'kus': c.drawPath(yol([(-13, -9), (-6, -14), (0, -7), (12, -2), (20, 9, 1), (4, 7), (-5, 2)]), duz(renk)); ciz(c, cizgi([(1, 7), (1, 15), (-5, 15)], ger=0), renk, 2)
    elif q == 'kamis': [c.drawPath(serit([(d, 15), (d, -3), (d+3, -15)], (1, 3.4, .5)), duz(renk)) for d in (-8, 2)]
    elif q == 'goz': koy(c, yol([(-15, 0, 1), (0, -8), (15, 0, 1), (0, 7)]), duz('krem'), [(renk, 2)]); c.drawPath(daire(0, -.5, 4), duz(renk))
    elif q == 'tuy': c.drawPath(yol([(-3, 15, 1), (-7, -4), (2, -16, 1), (7, -4), (1, 13)]), duz(renk))
    elif q == 'ay': c.drawPath(yol([(-13, -5), (0, 7), (13, -5, 1), (9, 6), (0, 12), (-9, 6)]), duz(renk))
    elif q == 'agac': c.drawPath(daire(0, -6, 9, 8), duz(renk)); ciz(c, cizgi([(0, 0), (0, 15)]), renk, 3)
    else: c.drawPath(yol([(-15, 0), (-4, -7), (8, 0, 1), (16, -7, 1), (15, 7, 1), (8, 0, 1), (-4, 7)]), duz(renk))
    c.restore()
def msutun(c, x, y0, y1, w, t=0.):
    """Mısır sütunu: papirüs başlıklı"""
    koy(c, yol([(x-w*.5, y1, 1), (x-w*.5, y0+w*.9), (x-w*.36, y0+w*.55, 1), (x+w*.36, y0+w*.55, 1), (x+w*.5, y0+w*.9), (x+w*.5, y1, 1)]), boya('kumlu', ('kum', 'krem', 'bal', 'bal', 'kiremit'), .8, 0, x), [('bal', 7), ('krem', 3)], ('toprak', 1.5))
    koy(c, yol([(x-w*.36, y0+w*.58, 1), (x-w*.52, y0+w*.2), (x-w*.86, y0-w*.12, 1), (x+w*.86, y0-w*.12, 1), (x+w*.52, y0+w*.2), (x+w*.36, y0+w*.58, 1)]), duz('turkuaz'), [('krem', 6), ('yesim', 3)], ('toprak', 1.5))
    for i in range(7): q = (i-3)/3; c.drawPath(serit([(x+q*w*.30, y0+w*.56), (x+q*w*.44, y0+w*.2), (x+q*w*.76, y0-w*.08)], (1, w*.045, w*.02)), duz('krem' if i % 2 else 'lacivert'))
    for j, r_ in enumerate(('lacivert', 'krem', 'turkuaz')): koy(c, dik(x-w*.47, y0+w*.62+j*w*.12, w*.94, w*.1, 2), duz(r_))
    for j in range(int((y1-y0-w*1.3)//(w*.52))): im_(c, YAZI[(j*3+int(x*.013)) % 8], x, y0+w*1.35+j*w*.52, w*.0125)
def sais_zemin(c, t):
    c.drawPaint(boya('tarakli', (kar('bal', 'kiremit', .30), kar('bal', 'kiremit', .62), kar('bal', 'kiremit', .16), 'kiremit', kar('kiremit', 'asi', .35)), 2.6, 0, 300, 120)); c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((960, 560), 1150, [ren('isik', .42), ren('bal', .12), ren('asi', .78)], [0, .5, 1])))
    for x, w in ((130, 150), (560, 120), (1360, 120), (1790, 150)): msutun(c, x, 90, 1200, w)
def tekne(c, x, y, k, t, tufan=0.):
    """alçak yuvarlak havuz; suyunda küçük tufan canlanır"""
    yer(c, x, y, k); koy(c, yol([(-240, -8), (-226, 60), (-150, 104), (150, 104), (226, 60), (240, -8)]), boya('kumlu', ('kiremit', 'asi', 'bal', 'altin', 'toprak'), .6), [('bal', 8), ('krem', 3)], ('toprak', 2)); koy(c, daire(0, 0, 246, 66), duz('krem'), [('altin', 4)], ('toprak', 2)); p = daire(0, 0, 226, 54); c.save(); c.clipPath(p, True); c.drawPaint(boya('dalga', DENIZ, .42, 0, t*22))
    if tufan > 0:
        s = ara(tufan, .28, .8); b = ara(tufan, 0, .2)
        for i, (X, Y, h) in enumerate(((-52, 14, 40), (46, -6, 66), (140, 10, 46))): H = h*b*(1-.86*s*(1-.25*(i == 1))); koy(c, yol([(X-56*b, Y+10, 1), (X-26, Y-H*.55), (X, Y-H, 1), (X+26, Y-H*.5), (X+56*b, Y+10, 1)]), duz('fistik'), [('krem', 3), ('zeytin', 1.6)], ('yesil', 1.4)); s < .5 and ev(c, X-6, Y-H*.45, .62*b*(1-s*2))
        c.drawPath(yol([(-250, 62-70*s+4*math.sin(t*3)), (-120, 48-66*s+7*math.sin(t*3.4+1)), (0, 60-72*s+7*math.sin(t*3+2)), (120, 50-66*s+6*math.sin(t*3.6+3)), (250, 62-70*s), (250, 80, 1), (-250, 80, 1)]), boya('dalga', DENIZ, .42, 0, -t*40, 20))
    c.restore()
    if tufan > .45: u = ara(tufan, .45, .62); X = 0+70*(tufan-.45)*1.6; koy(c, yol([(X-26*u, -16+3*math.sin(t*3), 1), (X-20*u, 2*u+3*math.sin(t*3)), (X+20*u, 2*u+3*math.sin(t*3)), (X+26*u, -16+3*math.sin(t*3), 1)]), duz('toprak'), [('kum', 3)], ('is_', 1.2)); koy(c, yol([(X-15*u, -14+3*math.sin(t*3), 1), (X-15*u, -28*u+3*math.sin(t*3), 1), (X, -40*u+3*math.sin(t*3), 1), (X+15*u, -28*u+3*math.sin(t*3), 1), (X+15*u, -14+3*math.sin(t*3), 1)]), duz('krem'), [('kiremit', 3)], ('is_', 1.2))
    ciz(c, daire(0, 0, 226, 54), 'toprak', 2.2); c.restore()
def sais_kam(t):
    a4, a5 = Z['B04'], Z['B05']; g = ara(t, a4[0]+.2, a4[1]+.2); d = ara(t, a5[0]+1.1, a5[0]+2.4); return 1+.42*g*(1-d)+.44*d, 960+400*g*(1-d)-400*d, 540-135*g*(1-d)-120*d
def sais(k, t, solon='solon'):
    c = k.c; a3, a4, a5 = Z['B03'], Z['B04'], Z['B05']; g = ara(t, a4[0]+.2, a4[1]+.2); s, X, Y = sais_kam(t); d = ara(t, a5[0]+1.1, a5[0]+2.4)
    c.save(); c.translate(960, 540); c.scale(s, s); c.translate(-X, -Y); sais_zemin(c, t); an = kel('B03', 'Büyük'); tf = (t-an+.3)/3.2; el_ = ara(t, an-1.2, an)
    q = ara(t, a5[0]+.1, a5[0]+1.); w = ara(t, a5[0]+2.6, a5[0]+3.4); b = ara(t, an+2.6, an+3.6); n0, n1 = 1.6*math.sin(t*1.35), 1.6*math.sin(t*1.35+2.1)
    yarim(c, 'rahip', 1440, 322, 2.35, False, t, 0, egik=-3+2*math.sin(t*.5)-3*q, kas=.15+.4*q, agiz=_konus(t, 'B05'), bak=-.6*(1-ara(t, a4[0], a4[0]+.8)))
    yarim(c, solon, 480, 330, 2.35, True, t, 1, egik=2-4*b, kas=.2+.6*b, bak=-.7*(1-ara(t, an+2.4, an+3.2)))
    h = 1-ara(t, an+2.2, an+3.2)
    def solon_kol(): c.save(); c.translate(480, 330); c.scale(-2.35, 2.35); kol(c, solon, (-46, 200), (-138-14*h+12*math.sin(t*1.7)*el_+66*(1-h), 226-24*h*el_-62*(1-h)), -1, L=(104, 104), w=(36, 26, 18), poz='acik', ela=10-30*h, elters=True); c.restore()
    solon_kol(); tekne(c, 960, 950, 1.95, t, max(0, tf)); on_ = ara(h, .25, .75)                                                         # eli sakalına gidince dirseği havuzun arkasında kalır, suya girmez
    if on_ > .01: c.saveLayerAlpha(None, int(255*on_)); solon_kol(); c.restore()
    q *= 1-ara(t, a5[0]+1.2, a5[0]+2.1); w = 0                                                                                             # kamera Solon'a girerken rahibin eli iner, sahipsiz el kalmaz
    if q > 0: c.save(); c.translate(1440, 322); c.scale(2.35, 2.35); kol(c, 'rahip', (-46, 210), (-70-104*q+5*math.sin(t*2.3), 330-120*q-66*w), -1, L=(104, 104), w=(34, 25, 17.5), poz='acik', ela=-10*w+8); gerdanlik(c, n0); c.restore()
    c.restore()
def _konus(t, *I): a = 0.; [a := max(a, (.35+.35*math.sin(t*13.1)+.3*math.sin(t*21.7+1))*gecis_(t, *Z[i])) for i in I]; return max(0., a)
def gecis_(t, a, b): return ara(t, a, a+.12)*(1-ara(t, b-.15, b))
def sais_cocuk(k, t):
    """rahip 'hep çocuksunuz' deyince Solon'un yüzünden bir girdap geçer: çocuk olur"""
    a = kel('B05', 'çocuksunuz')-.25; b = Z['B05'][1]+.9
    if a < t < a+1.3:
        S = k.S; u = ara(t, a, a+1.25); k1 = Kat(S); sais(k1, t); A = k1.al()[..., :3]
        if u <= 0: return A.copy()
        k2 = Kat(S); sais(k2, t, 'solonc'); B = k2.al()[..., :3]; s, X, Y = sais_kam(t); x, y = 960+(495-X)*s, 540+(362-Y)*s
        X_, Y_ = _izgara(A.shape[1], A.shape[0], S); y += (-210+280*yumusak(u*1.25))*s/1.44; R_ = 345*s/1.44*u**1.1; an = np.arctan2(Y_-y, X_-x); d = R_*(1+.03*np.sin(an*5+t*3)+.02*np.sin(an*3-t*2))-np.hypot(X_-x, Y_-y); M = np.clip(d/3+.5, 0, 1).astype(f32); O = karistir(A, B, M)     # tepesine bir ebru damlası düşer: içinde aynı adam çocuktur, yüz hiç bükülmez
        hal = lambda w0, w1: (np.clip((d-w0)/3+.5, 0, 1)*np.clip((w1-d)/3+.5, 0, 1)).astype(f32)*(1 if u < .8 else max(0, (1-u)/.2)); kr = lambda O, m, renk: np.clip(O*(1-m[..., None])+np.array(rgb(renk), f32)*m[..., None], 0, 255).astype(np.uint8); g = 13*s; O = kr(O, hal(-g, 0), 'krem'); O = kr(O, hal(0, g*.7), 'turkuaz'); return kr(O, hal(g*.7, g*1.2), 'krem')
    sais(k, t, 'solonc' if t >= a+1.3 else 'solon')
from gecis import _gi
from su import _izgara
