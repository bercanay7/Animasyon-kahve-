"""A: cam ve çatlak. B: gelincik, kuyu, ip, karanlık."""
from ortak import *
CAT = 4.8                                                              # çatlağın vuruşu
GOZ_X, GOZ_Y, YSC = 960, 640, 1.42
def a_zemin(c, u=1., t=0.):
    zemin(c, '0A1A38', '0C3F4C'); g = np.random.default_rng(3)
    for i in range(46): x, y, r = g.uniform(-60, W+60), g.uniform(-40, 640), g.choice([5, 7, 10, 15]); abs(x-960) > 300 and yildiz(c, x, y, r*(1+.15*math.sin(t*2+i)), i)
    for i, (P, r) in enumerate([([(90, 1130), (210, 900), (110, 700), (260, 520), (190, 330)], AK), ([(400, 1120), (470, 930), (380, 780), (520, 660)], NARC), ([(1830, 1130), (1710, 900), (1810, 700), (1660, 520), (1730, 330)], PEMBE), ([(1520, 1120), (1450, 930), (1540, 780), (1400, 660)], AK)]): dal(c, P, u, w=11, yL=96, cic=r, cr=56, faz=t+i)
def a_yuz(c, t, **k): yuz(c, GOZ_X, GOZ_Y, YSC, t, **k)
GOZ_YOL = egri([(1, 8), (18, -8), (38, -34), (68, -37), (96, -14), (68, 4), (38, 6), (20, -6), (40, -20), (56, -36), (77, -15), (56, 6), (35, -15), (56, -34), (57, -16), (56, 2)], False, .9)
def A(t):
    z = kar(3.4, 1., yum_(t, .1, 3.3)); c0 = Cizgi(); z2 = z*(1+.010*t)
    kx = kar(GOZ_X+56*YSC, W/2, yum_(t, .3, 3.4)); ky = kar(GOZ_Y-15*YSC, H/2, yum_(t, .3, 3.4)); kirp = 0. if not 7.6 < t < 7.9 else math.sin((t-7.6)/.3*math.pi)
    son = None
    if t < 3.4:                                                        # kazıma hâli
        zemin(c0, '0B0809', '0B0809')
        with kam(c0, kx, ky, z2):
            u = hat(t, 1.15, 3.0)
            if u > 0: a_zemin(c0, 1., t); a_yuz(c0, t)
        cz = c0.diz(); m = yayil(gir(u)*.96, W/2, H/2, 1500, 90, 40, 4) if u > 0 else np.zeros((PH, PW), f32); k = Cizgi(); zemin(k, '0B0809', '0B0809')
        with kam(k, kx, ky, z2):
            with k.yer(GOZ_X, GOZ_Y, YSC): d, son = parca(GOZ_YOL, 0, max(.012, gir(hat(t, -.12, 1.35))*.999+0)); Cizgi.cz(k, d, 11)
        L = karis(cz, k.diz(), m)
    if t > 1.7:                                                       # boya yürür
        c = Cam(); 
        with kam(c, kx, ky, z2): a_zemin(c, 1., t); a_yuz(c, t, kirp=kirp, sal=.25*math.sin(t*1.3), bak=(.25*math.sin(t*.7), .1))
        if t > CAT: c = c; akan(c, t-CAT-.12, duzey=kar(H+30, 660, yum_(t, 8.2, 12.9))-1000*yum_(t, 12.9, 14.35)**1.6)
        r = c.diz(); L = r if t >= 3.4 else karis(r, L, yayil(yum_(t, 1.7, 3.4), GOZ_X+30, GOZ_Y+20, 1250, 110, 30, 8))
    return dict(L=L, isik=(.10+.5*math.sin(t*.55-1.2), -.25), parlak=1.+.9*math.exp(-abs(t-CAT)*5)+(.5 if t < 1.5 else 0.), catlak=(gir(hat(t, CAT-.02, CAT+.22)), 0.), uc=None if t > 1.35 or son is None else (W/2+((son[0]*YSC+GOZ_X)-kx)*z2, H/2+((son[1]*YSC+GOZ_Y)-ky)*z2), titre=9*math.exp(-abs(t-CAT)*7) if t >= CAT-.01 else 0.)
# ---- B
def gelincik(c, x, y, r, rot=0., sal=0., kok=(0, 1500), al=KIRMIZI, tomur=0., goz=0., bak=0.):
    X, Y_ = x+kok[0], y+kok[1]; P = [(X, Y_), (X-18, Y_-kok[1]*.4), (x+8, y+190), (x, y+r*.2)]; c.cz(egri(P, False, 1.), r*.13+4, SIYAH, uc=1, ucb=1); c.cz(egri(P, False, 1.), r*.08+1, YESIL, uc=1, ucb=1)
    with c.yer(x, y, r/100., rot+sal):
        for i, a in enumerate((-2.5, -.65, .75, 2.35)): u = np.array([math.cos(a), math.sin(a)*.86]); v = np.array([-u[1], u[0]]); q = egri([u*6, u*48+v*58, u*92+v*50, u*104+v*8, u*98-v*40, u*50-v*56], True, .9); c.konturlu(q, al if i % 2 else R('D0281F'), 7); [c.cz(egri([u*24+v*k*10, u*58+v*k*20, u*80+v*k*24], False, 1.), 4, R('6E0E12'), uc=.6, ucb=.1) for k in (-1, 0, 1)]
        c.dol(daire(0, 0, 27+7*goz), SIYAH); c.yaldizli(daire(3*bak*goz, 0, 13+10*goz), w=4); goz > .05 and c.dol(oval(3*bak*goz+4*bak*goz, 0, 1.5+2.6*goz, 21*goz), SIYAH); [c.yal(daire((25+5*goz)*math.cos(k), (25+5*goz)*math.sin(k), 3.6)) for k in np.arange(12)*math.pi/6]
GX = [(170, 880, 150, .1), (520, 960, 120, -.2), (930, 900, 165, .05), (1330, 980, 130, .25), (1700, 890, 155, -.1), (2060, 960, 140, .1), (350, 1060, 90, 0), (1130, 1075, 95, .2), (1520, 1080, 90, -.2), (-160, 950, 140, .2), (2400, 900, 150, 0.)]
def gelincikler(c, t, t0=0.):
    """'siz bilirsiniz': gelinciklerin ortası göz olur, hep birlikte bize eğilir"""
    s = sz('B01', 'ben')-.25; e = sz('B01', 'Gece')+.35
    for i, (x, y, r, a) in enumerate(GX): k = yum_(t, s+(i*.618 % 1)*.4, s+.35+(i*.618 % 1)*.4)*(1-yum_(t, e+(i*.37 % 1)*.3, e+.3+(i*.37 % 1)*.3)); kp = 1.-(1. if 0 < t-s-1.35-(i % 3)*.05 < .1 else 0.); gelincik(c, x, y-14*k, r*(1+.05*k), a+(-.16 if x > 960 else .16)*k, .045*math.sin(t*1.25+x*.01)+.03*nabiz(t), al=KIRMIZI if i % 3 else R('A81218'), goz=k*kp, bak=(1 if x < 960 else -1)*.6)
@bellek
def b_gok():
    c = Cam(2600, 1200); c.gecis(kutu(0, 0, 2600, 1200), (0, 0), (0, 1000), R('0A1736'), R('24506B')); g = np.random.default_rng(12)
    for i in range(110): x, y = g.uniform(0, 2600), g.uniform(0, 640); yildiz(c, x, y, float(g.choice([4, 5, 7, 10, 14], p=[.35, .3, .2, .1, .05])), i, n=int(g.choice([5, 7, 8])))
    c.yaldizli(daire(1560, 250, 120), GUMUS, 8); c.cz(daire(1560, 250, 96), 3.5); [c.cz(egri([(1560+a, 250+b-8), (1560+a+12, 250+b+4), (1560+a, 250+b+14)], False, 1.), 4, R('5C6470')) for a, b in ((-40, -30), (30, 20), (-20, 40), (50, -40))]
    for k in range(3): w = 150+k*34; c.cz(daire(1560, 250, w), 3.5, R('C9D2DE', 120-k*30))
    return c.levha()
@bellek
def b_tepe():
    c = Cam(3000, 1200); g = np.random.default_rng(5)
    for j, (r, y0, a) in enumerate(((R('123A52'), 560, 60), (R('0E4A46'), 640, 50), (R('0B3B33'), 720, 40))):
        P = [(x, y0+a*math.sin(x*.0021+j*2)+a*.5*math.sin(x*.0053+j)) for x in range(-40, 3080, 60)]; q = cok(P+[(3080, 1240), (-40, 1240)])
        for x in np.arange(60+j*70, 3000, 150-j*20): xx = x+g.uniform(-40, 40); yy = np.interp(xx, [p[0] for p in P], [p[1] for p in P]); selvi(c, xx, yy+20, g.uniform(170, 260)+j*60, (R('0F3F4A'), R('0C4A3C'), ZUMRUT)[j], (R('2A6B78'), R('2C7A5C'), YESIL)[j])
        c.dol(q, r); c.cz(cok(P, False), 7, uc=1, ucb=1); [c.cz(egri([(x, np.interp(x, [p[0] for p in P], [p[1] for p in P])+k*34+10), (x+40, np.interp(x+40, [p[0] for p in P], [p[1] for p in P])+k*34-4), (x+86, np.interp(x+86, [p[0] for p in P], [p[1] for p in P])+k*34+8)], False, 1.), 3.5, (R('2B6A85'), R('1F7A6A'), R('1E8A5C', 160))[j], uc=.2, ucb=.2) for k in range(1, 9) for x in np.arange(-20+k*30, 3000, 170)]
    return c.levha()
def B1(t):
    T0 = B['B']; u = t-T0; cx = kar(960, 1160, yum_(t, T0, Z['B01'][1]+1)); z = kar(1.10, 1.0, gir(u/5))
    a = Cam(); 
    with kam(a, cx, H/2, z, .25): a.koy(b_gok(), -300, -60)
    b = Cam()
    uz = .9*yum_(t, sz('B01', 'Gece')-.05, Z['B01'][1]+.55)      # 'gece uzun': serviler göğe uzar
    with kam(b, cx, H/2, z, .55):
        for q in b.T: q.save(); q.translate(0, 860); q.scale(1, 1+1.05*uz); q.translate(0, -860)
        b.koy(b_tepe(), -400, -40)
        for q in b.T: q.restore()
    f = Cam()
    with kam(f, cx, H/2, z, 1.2): gelincikler(f, t)
    fl = f.diz(); L = ust(fl, ust(bulan(b.diz(), .8), bulan(a.diz(), 1.6), .35), .45, 14, 18, 22)
    if u < 2.6:                                                        # kırmızı, gelinciklerin içine çekilir
        al = (fl[0][..., 2] > .45) & (fl[0][..., 1] < .3) & (fl[0][..., 3] > .9); q = cv2.resize(al.astype(np.uint8), (PW//4, PH//4), interpolation=cv2.INTER_AREA); d = cv2.resize(cv2.distanceTransform((1-q).astype(np.uint8), cv2.DIST_L2, 5)*4/OLC, (PW, PH)); r = kar(980, -30, gir(yum_(u, .0, 2.4))); m = np.clip((r-d+gurultu(31, 40)*26)/14+.5, 0, 1); k = Cam(); zemin(k, 'C01A1E', 'B3161C'); L = karis(k.diz(), L, m)
        kn = np.clip(1-np.abs(r-d+gurultu(31, 40)*26-3)/7, 0, 1)*(m < .99)*hat(u, .05, .3)*min(1., max(0., (r-10)/110)); L = (L[0]*(1-kn[..., None]*np.array([.9, .9, .9, 0], f32)), L[1]*(1-kn[..., None]))
    return dict(L=L, isik=(-.3+.2*u*.1, -.3), arka=.05)
# kuyu dünyası: yerin kesiti
KX, YER = 1000, 640
KAT = [(YER, 'yer', R('1C5A3A')), (720, 'a', R('5A3216')), (900, 'b', R('7E4A1E')), (1120, 'c', R('3E2440')), (1350, 'd', R('5B2A1C')), (1620, 'e', R('2B2036')), (1980, 'f', R('1C1626'))]
@bellek
def kesit():
    """toprağın katları; katların arasında kıvrılmış uyuyan yılanlar (izleyici ancak dönünce fark eder)"""
    c = Cam(2400, 2500); g = np.random.default_rng(8)
    with c.yer(240, 0):
        for j, (y0, ad, r) in enumerate(KAT[1:]):
            P = [(x, y0+20*math.sin(x*.004+j*1.7)+12*math.sin(x*.013+j)) for x in range(-300, 2220, 50)]; y1 = KAT[j+2][0] if j+2 < len(KAT) else 2560; c.dol(cok(P+[(2220, 2600), (-300, 2600)]), r); c.cz(cok(P, False), 7, uc=1, ucb=1)
            for i in range(26):
                x, y = g.uniform(-260, 2180), g.uniform(y0+45, min(y1-10, 2480)); s = g.uniform(.6, 1.4)
                if j % 3 == 0: c.konturlu(oval(x, y, 17*s, 11*s), R('8C5A2C'), 4)
                elif j % 3 == 1: c.cz(egri([(x-30*s, y), (x-10*s, y-9), (x+10*s, y+7), (x+32*s, y-3)], False, 1.), 5, R('C07A34'), uc=.3, ucb=.3)
                else: p = cok([(x, y-13*s), (x+15*s, y), (x, y+13*s), (x-15*s, y)]); c.yaldizli(p, (.75, .5, .2), 4)
        q = cok([(x, YER+10*math.sin(x*.006)) for x in range(-300, 2220, 50)]+[(x, 722+20*math.sin(x*.004)+12*math.sin(x*.013)) for x in range(2220, -300, -50)]); c.konturlu(q, R('1C5A3A'), 7); [c.cz(egri([(x, YER+6), (x-6, YER-14), (x-13, YER-24-8*(x % 3))], False, 1.), 5, YESIL, uc=1, ucb=.1) for x in range(-280, 2200, 23)]
    return c.levha()
UYKU = [(250, 960, .8, 0), (1640, 1010, .7, 2), (120, 1230, .9, 1), (700, 1250, .6, 3), (1420, 1230, .8, 0), (1840, 1300, .7, 1), (420, 1480, .9, 2), (1700, 1530, 1., 3), (60, 1720, .9, 0), (640, 1800, .8, 1), (1380, 1790, 1., 2), (1860, 1840, .9, 0)]
def sarmal(c, x, y, sc, i=0, goz=0., t=0., bak=0.):
    """kıvrılıp uyuyan yılan; goz açılır"""
    r, r2 = ((ZUMRUT, SARI), (LAC, AK), (NARC, SARI), (R('5A2358'), PEMBE))[i % 4]
    with c.yer(x, y, sc, 0, 1 if i % 2 else -1): P = [((78-k*3.15)*math.cos(k*.52+i)*1.25, (78-k*3.15)*math.sin(k*.52+i)*.62) for k in range(0, 20)]; yilancik(c, P[:-1]+[(P[-1][0]+14, P[-1][1]-26), (P[-1][0]+44, P[-1][1]-34)], 27, r, r2, goz=goz, bak=-.15+bak)
def kuyu_dun(c, t, bal=1., goz=0., ip=None, camsab=None, on=None):
    """kesit + kuyu; bal 1..0 düzey"""
    c.koy(kesit(), -240, 0); [sarmal(c, x, y, s, i, goz) for x, y, s, i in UYKU]
    k0, k1, dip = KX-118, KX+118, 1870; q = egri([(k0, YER-60), (k0-8, 1000), (k0+6, 1400), (k0-60, 1600), (k0-150, 1760), (k0-120, dip), (KX, dip+40), (k1+120, dip), (k1+150, 1760), (k1+60, 1600), (k1-6, 1400), (k1+8, 1000), (k1, YER-60)], True, .8); c.dol(q, R('0D0B14'))
    with c.icinde(q):
        c.gecis(kutu(0, YER-60, 2000, 1500), (0, YER-60), (0, 1450), R('2A4A66'), R('0D0B14')); y = kar(dip+60, 1560, bal); P = [(x, y+7*math.sin(x*.03+t*2)) for x in range(600, 1420, 24)]; c.yal(cok(P+[(1420, 2000), (600, 2000)]), (1., .58, .10)); [c.cz(cok([(hx+26*math.cos(k*math.pi/3+.52), hy+26*math.sin(k*math.pi/3+.52)) for k in range(6)]), 3.4, R('8A4A08'), uc=1, ucb=1) for j_ in range(9) for i_ in range(14) for hx, hy in [(700+i_*45+(22 if j_ % 2 else 0), y+58+j_*39)]]; c.cz(cok(P, False), 7, uc=1, ucb=1); [c.cz(egri([(a, y+b), (a+30, y+b+8), (a+64, y+b)], False, 1.), 4, R('7A4A10'), uc=.2, ucb=.2) for a, b in ((760, 60), (900, 100), (1060, 50), (1140, 130), (840, 160))]
    c.cz(q, 10)
    for s in (0, 1):
        for i in range(8): y = YER+30+i*62; X = (k0-36, k1+36)[s]; c.konturlu(kutu(X-34, y-26, X+34, y+24, 10), R('8C8A92') if (i+s) % 2 else R('6C6A78'), 5)
def kuyu_agzi(c):
    for i in range(7): x = KX-186+i*62; c.konturlu(kutu(x-30, YER-66, x+30, YER-22, 9), R('A09CA6') if i % 2 else R('7C7A88'), 5.5); i < 6 and c.konturlu(kutu(x+2, YER-22, x+60, YER+16, 9), R('8C8A92') if i % 2 else R('A09CA6'), 5.5)
    for s in (1, -1): c.konturlu(kutu(KX+s*170-13, YER-330, KX+s*170+13, YER-60, 5), R('7A4A22'), 6)
    c.konturlu(kutu(KX-200, YER-352, KX+200, YER-322, 8), R('8E5A2A'), 6); c.yaldizli(daire(KX, YER-337, 26), (.8, .55, .25), 6)
def odunlu(c, x, y, sc, ayna=1): 
    with c.yer(x, y, sc, 0, ayna):
        for i in range(5): c.konturlu(kutu(-150+i*2, -420+i*26, -40, -400+i*26, 9), R('8E5A2A') if i % 2 else R('A86E36'), 5); c.konturlu(oval(-150+i*2, -410+i*26, 7, 10), SARI, 4)
def B2(t):
    """yer üstü: dört oduncu, kuyunun başı; sonra yerin altına iniş"""
    a0 = Z['B01'][1]+.35; in0 = sz('B02', 'içi')-.55; u = yum_(t, in0, in0+1.9); cy = kar(500, 1230, u); cx = kar(860, KX, yum_(t, a0, a0+3.)); z = kar(1.0, 1.08, u)
    a = Cam()
    with kam(a, cx, 540+(cy-500)*.35, z, .5): a.koy(b_gok(), -300, -60); a.koy(b_tepe(), -500, -30)
    c = Cam(); gor = lambda s: gir(hat(t, s, s+.5))
    with kam(c, cx, cy, z):
        kuyu_dun(c, t); kuyu_agzi(c); g1 = sz('B02', 'Camsab')-.35; yu = lambda k: .5*math.sin(t*5+k)
        for i, (x0, x1, tp, ay) in enumerate(((-420, 380, 'oduncu2', 1), (-560, 150, 'oduncu3', 1), (2300, 1480, 'oduncu1', -1))): g = sz('B02', 'Arkada')-.9+i*.18; v = gir(hat(t, g, g+1.5)); x = kar(x0, x1, v); y = YER+6-abs(math.sin(t*7+i))*12*(v < .97); egil = .10*yum_(t, sz('B02', 'kuyu'), sz('B02', 'kuyu')+.4); odunlu(c, x, y, .72, ay); insan(c, x, y, .72, ay, tp, tp, don=.6, yurur=yu(i)*(v < .97), egik=egil, kollar=[dict(P=[(92, -420), (170, -330), (190, -430+60*egil*8)], el_poz='isaret' if i == 2 else 'tut')], kafa_=dict(agiz=.6*max(0, math.sin(t*9+i*2))*(t > g+1), gul=.8, bak=(.7, .5*u)))
        v = gir(hat(t, g1, g1+1.1)); x = kar(-200, 655, v); y = YER+6-abs(math.sin(t*7))*12*(v < .97); odunlu(c, x, y, .80); insan(c, x, y, .80, 1, 'camsab', 'camsab', don=kar(-.1, .7, yum_(t, sz('B02', 'kuyu'), sz('B02', 'kuyu')+.5)), yurur=yu(0)*(v < .97), kollar=[dict(P=[(-92, -420), (-150, -320), (-120, -230)], el_poz='tut'), dict(P=[(92, -420), (150, -300), (110, -210)], el_poz='tut')], kafa_=dict(kirp=1. if .0 < (t-g1-1.7) < .13 else 0., gul=.7, bak=(.5, .5*u)))
    f = Cam()
    with kam(f, 1160+(cx-860), 540+(cy-500)*1.5, z, 1.2): gelincikler(f, t)
    k = 1-yum_(u, .3, .7); fl = tuple(q*k for q in f.diz()); L = ust(fl, ust(c.diz(), bulan(a.diz(), 1.2), .3), .4*k, 14, 18, 22); return dict(L=L, isik=(-.25+.35*u, -.2), arka=.05, parlak=1+.5*u)
def B3(t):
    """ip, inen Camsab, çıkan küpler, eksilen bal"""
    a0 = Z['B03'][0]-.35; son = Z['B04'][0]-.2; in_ = yum_(t, a0, a0+1.5); bal = kar(1., .06, hat(t, a0+1.5, son)); y = kar(700, 1500, in_)+(1-bal)*150; cy = kar(1150, 1480, in_); c = Cam(); sl = 14*math.sin(t*2.1)
    with kam(c, KX, cy, 1.28):
        kuyu_dun(c, t, bal); c.cz(egri([(KX-30, 500), (KX-60+sl*.3, (y+500)/2), (KX-119+sl, y-376)], False, 1.), 9, SIYAH, uc=1, ucb=1); c.cz(egri([(KX-30, 500), (KX-60+sl*.3, (y+500)/2), (KX-119+sl, y-376)], False, 1.), 4.5, R('D9B36A'), uc=1, ucb=1)
        for i in range(5):                                           # küpler: vuruşta bir küp
            g = a0+1.5+i*.62; v = hat(t, g, g+1.9)
            if 0 < v < 1: yy = kar(1600, 420, v*v*.35+v*.65); c.cz(cok([(KX+66, 400), (KX+66, yy-120)], False), 8, SIYAH, uc=1, ucb=1); c.cz(cok([(KX+66, 400), (KX+66, yy-120)], False), 4, R('D9B36A'), uc=1, ucb=1); kup(c, KX+66, yy, .62, (NARC, MAVI, YESIL, MOR, KIRMIZI)[i], bal=.8, rot=.05*math.sin(t*6+i))
        d = math.sin(t*6.)*.5+.5; X = KX-40+sl
        insan(c, X, y+90, .66, 1, 'camsab', 'camsab', don=.35, boy=380, kollar=[dict(P=[(-92, -380), (-186, -500), (-122, -690)], el_poz='tut'), dict(P=[(92, -380), (170, -300), (190+20*d, -240+60*d)], el_poz='tut')], kafa_=dict(gul=.8, bak=(.3, .6), agiz=.2)); c.cz(egri([(X-74, y-120), (X, y-104), (X+74, y-120)], False, 1.), 12, R('D9B36A'), uc=1, ucb=1); in_ > .95 and tas_(c, X+142, y-60+44*d, .34, ALTIN, 0.)
    return dict(L=c.diz(), isik=(.2+.1*math.sin(t), .1), parlak=1.25, goz=(960, 700, 900, .45), vin=.6)
def B4(t):
    """aşağıdan yukarı: gökten bir yuvarlak, üç baş. İp kesilir, kapak kapanır"""
    a0 = Z['B04'][0]-.2; kes = sz('B04', 'ipi')+.12; kap = yum_(t, sz('B04', 'İnsanlık')-.1, Z['B04'][1]+.25); c = Cam(); zemin(c, '08070C', '08070C'); R0 = 330; X, Y_ = 960, 500
    for k in range(7, 0, -1):                                          # kuyunun taş halkaları
        r = R0+k*k*13+k*42; c.dol(daire(X, Y_, r), R(('1A1822', '14121A')[k % 2])); c.cz(daire(X, Y_, r), 6); [c.cz(cok([(X+(r-(k*26+30))*math.cos(a), Y_+(r-(k*26+30))*math.sin(a)), (X+r*math.cos(a), Y_+r*math.sin(a))], False), 5, uc=1, ucb=1) for a in np.arange(14)*2*math.pi/14+k*.22]
    q = daire(X, Y_, R0); kk = 0.
    with c.icinde(q):
        c.gecis(q, (0, 150), (0, 850), R('12305A'), R('2C6E8E')); c.yaldizli(daire(X+70, Y_-60, 74), GUMUS, 7); [yildiz(c, X+a, Y_+b, r, i) for i, (a, b, r) in enumerate(((-150, -120, 12), (-60, 160, 9), (210, 90, 13), (-230, 30, 8), (20, -230, 10), (170, -190, 8), (-120, 60, 6)))]
        cek = yum_(t, kes+.7, kes+1.5)
        for i, (a, tp) in enumerate(((-2.45, 'oduncu2'), (-.55, 'oduncu1'), (1.6, 'oduncu3'))): g = gir(hat(t, a0+i*.12, a0+.5+i*.12))*(1-cek); r = kar(R0+190, R0-84, g); kafa(c, X+r*math.cos(a), Y_+r*math.sin(a), .92, (-.4, .4, 0)[i], a+math.pi/2+math.pi+.06*math.sin(t*3+i), 1, tp, bak=((.8, -.8, 0)[i]*(1 if t < kes-.5 else -.2), .3), gul=.3, kas=(0, .7, -.6)[i], agiz=0.)
    c.cz(q, 13)
    if kap > 0:
        with c.icinde(q): xk = kar(X-2*R0-60, X, kap); c.konturlu(daire(xk, Y_, R0+16), R('5E5A66'), 12); [c.cz(egri([(xk-200+i*80, Y_-150+(i % 3)*90), (xk-170+i*80, Y_-130+(i % 3)*90), (xk-150+i*80, Y_-100+(i % 3)*90)], False, 1.), 6, R('3E3A46')) for i in range(6)]
    v = hat(t, kes, kes+1.15)                                          # ip
    if v <= 0: P = [(X-150, Y_-290), (X-60, Y_-60), (X-10, Y_+240), (X+20, 1120)]
    else: f = v**1.6; P = [(X-150-60*f, Y_-290+1500*f), (X-60-190*f, Y_-60+1400*f), (X+60+220*f, Y_+240+1200*f), (X+20+40*f, 1120+900*f)]
    if v < 1: s = kar(1., 3.2, v); c.cz(egri(P, False, 1.), 30*s, SIYAH, uc=.55, ucb=1); c.cz(egri(P, False, 1.), 20*s, R('D9B36A'), uc=.55, ucb=1); o = ornekle(egri(P, False, 1.), 26) if v < 1 else []; [c.cz(cok([p+np.array([-8, -5])*s*kar(.5, 1, i/26), p+np.array([8, 5])*s*kar(.5, 1, i/26)], False), 4*s, R('7A5420')) for i, p in enumerate(o)]
    if t < kes+.35:
        w = hat(t, kes-1.1, kes); k = X-150+kar(-300, -10, gir(w*1.5))+(10*math.sin(t*34) if .6 < w < 1 else 0)
        with c.icinde(q): c.konturlu(cok([(k-24, Y_-262), (k+92, Y_-286), (k+104, Y_-262), (k-24, Y_-226)]), R('C9D2DE'), 6); el(c, k-64, Y_-226, .62, 1.35, 1, 'tut', avuc=False)
    kar_ = yum_(t, Z['B04'][1]+.05, Z['B04'][1]+.75); return dict(L=c.diz(), isik=(.1, -.3), goz=(960, 500, 760, .25), vin=.7, son_kar=1-kar_)
KAZI = None
def _kazi():
    """parmak kazıma izleri: el biçimi dörtlü yaylar, sırayla büyüyen alan"""
    global KAZI
    if KAZI is None:
        g = np.random.default_rng(17); KAZI = []
        for i in range(KAZN): a = g.uniform(-.45, .45)+(i % 2)*math.pi; x, y = 1120+g.normal(0, 16+i*19), 520+g.normal(0, 10+i*13); KAZI.append((x, y, a, .62+i*.105, 1 if i % 2 else -1))
    return KAZI
def B5(t):
    """kara boya; incecik ışık; parmaklar boyayı kazır, altından yaldız çıkar"""
    a0 = Z['B04'][1]+.6; c = Cam(); zemin(c, '0A080C', '0A080C'); y0 = sz('B05', 'incecik')-.25; k0 = sz('B05', 'Eliyle')-.1; k1 = B['C']; u = hat(t, y0, y0+1.2)
    with c.yer(0, 0):
        ay = yum_(t, y0, y0+1.4); kaftan(c, 540, 860, 700, en=(300, 460), r=R('2E7F8C'), desen=(R('F4EBD6'), 100, 'dal'), ic=SARI, kusak=None, w=9); c.konturlu(egri([(490, 770), (620, 770), (640, 860), (560, 905), (470, 860)], True, .7), TEN, 8); kafa(c, 560, 560, 2.15, .55, .05, 1, 'camsab', kirp=(0. if t > a0+1.4 else 1.) if not (a0+2.2 < t < a0+2.35) else 1., bak=(.95, .1), kas=.6, agiz=.18)
    kb, ky_ = c.diz(); X, Y_ = izgara(); d = np.hypot(X-1120, (Y_-520)*1.1); is_ = np.clip(1.15-d/ (420+500*ay), 0, 1)**1.4*(.10+.62*ay+.5*hat(t, k0, k1)); yan = np.clip((X-330)/520, .12, 1)*is_; kb = np.dstack([kb[..., 0]*yan*.62, kb[..., 1]*yan*.95, kb[..., 2]*yan*1.25, kb[..., 3]]); L = (kb, ky_*np.clip(yan*1.3, 0, 1)[..., None]); g_z = yum_(t, a0+.75, a0+1.05)*(1-ay)*(0. if a0+1.75 < t < a0+1.88 else 1.)
    if g_z > .02:
        gz = Cam(); bk = .9*math.sin((t-a0)*2.1)
        with gz.yer(560, 560, 2.15, .05):
            for s_ in (1, -1): X0 = s_*44+14.3; gz.dol(egri([(X0-28, -10), (X0-9, -30), (X0+13, -30), (X0+31, -12), (X0+11, 2), (X0-11, 2)], True, 1.), R('CFC6B4')); gz.dol(daire(X0+bk*11, -14, 12), SIYAH)
        L = ust(tuple(q*.55*g_z for q in gz.diz()), L)
    s = Cam(); son = None
    if u > 0: q = egri([(1120, 380), (1112, 470), (1124, 560), (1116, 660)], False, 1.); p, _ = parca(q, 0, max(.02, gir(u))); s.yal(boru(ornekle(p, 12), [3, 9, 8, 4]), (1., .86, .5))
    n = hat(t, KAZ0, KAZ1)**1.2*KAZN; UC = []
    for i, (x, y, a, sc, yo) in enumerate(_kazi()):
        v = min(1., (n-i-.22)/.78); q0 = np.array([(-150*yo+300*yo*k/8, -54+52+16*math.sin(k*.5+1.5)-20*(k/8-.5)**2*4) for k in range(9)]); dn = lambda p: (x+sc*(p[0]*math.cos(a)-p[1]*math.sin(a)), y+sc*(p[0]*math.sin(a)+p[1]*math.cos(a))); UC.append((dn(q0[0]), dn(q0[-1]), dn(ornekle(egri([tuple(p) for p in q0], False, 1.), 30)[max(0, min(29, int(30*gir(max(0., v)))-1))]), sc))
        if n-i <= 0: UC.pop(); break
        if v <= 0: continue
        with s.yer(x, y, sc, a):
            for j in range(4): P = [(-150*yo+300*yo*k/8, -54+j*35+16*math.sin(k*.5+j)-20*(k/8-.5)**2*4) for k in range(9)]; q = ornekle(egri(P, False, 1.), 30); m = max(3, int(30*gir(v))); s.yal(boru(q[:m], [16, 32, 34, 24], m), (1., .84, .46))
    ac = yum_(t, k1-.75, k1); 
    if ac > 0: s.yal(egri([(1120+1560*ac**1.5*(1+.10*math.sin(q*3+1)+.07*math.sin(q*7)+.05*math.sin(q*13+2))*math.cos(q), 520+1560*ac**1.5*(1+.10*math.sin(q*3+1)+.07*math.sin(q*7)+.05*math.sin(q*13+2))*math.sin(q)) for q in np.arange(44)*2*math.pi/44], True, 1.), (1., .84, .46))
    if UC and ac < .8:
        i = len(UC)-1; f = min(1., (n-i)/.22) if n < KAZN else 1.; p0 = UC[i-1][1] if i else (UC[0][0][0]-60, UC[0][0][1]+260); hx, hy = [kar(u_, w_, ss(f)) for u_, w_ in zip(p0, UC[i][0])] if f < 1 else UC[i][2]; k = 1+.30*(UC[i][3]-.6)
        kol2(s, (430, 1240), (hx, hy), .98*k, .62+.0006*(hx-1100), 'uzan', 1, (190*k, 150*k, 92*k), R('2E7F8C'), (R('F4EBD6'), 78, 'dal'), ten=R('E3B384'), yon=-1)
    sb, sy = s.diz()
    if UC and ac < .8: g_ = np.clip(1.22-np.hypot(X-hx, (Y_-hy)*.9)/(430+520*hat(t, k0, k1)+2600*ac), .16, 1); sb = np.dstack([sb[..., 0]*g_**1.3, sb[..., 1]*g_**1.12, sb[..., 2]*g_, sb[..., 3]]).astype(np.float32)      # kol, kazınan yarığın ışığıyla aydınlanır
    L = ust((sb, sy), L, .25, 6, 8, 10); return dict(L=L, isik=(.25*math.sin(t*1.7), -.05), parlak=1.15+.8*ac, vin=.5, cam=.5, son_kar=yum_(t, a0-.1, a0+.4), pul=0, catlak_guc=.10)
