"""E: üç yüz yıl. Büyükanne uzun bir şerit açar (ömür), ucu köpük olur; kısa şeridin ucundaki ışık yukarı çıkar. İki sopa yürür. Köpük avuca yağar, avuç boş."""
from dunya import *; from dunya import _d; from saat import Z, kel; import s_d1
a_ = lambda i: Z[i][0]
def T_e(): return a_('E01')-1.5
def T_e3(): return a_('E03')-.55                                                         # yakın plan; ondan önceki 1,2 sn süzülerek yaklaşırız
def nine(c, t, x, y, s, ka, kb, basa=0., el=0., agiz=0., gul=.3, kas=.2, bak=.1, goz=None):
    denizkizi(c, x, y, s, -1, t+3, a0=1.56, kiv=(0, .25, .55), vur=.05, hiz=1.5, basa=basa, ka=ka, kb=kb, sac_=dict(L=120, n=9, a0=2.3, hiz=1.), gul=gul, kas=kas, agiz=agiz, bak=bak, h=6, sus=0, goz=goz if goz is not None else (0 if (t % 4.7) > 4.57 else .92), **s_d1.NINE)
    c.save(); c.translate(x, y); c.scale(-s, s); q = basa; c.translate(9+30*math.sin(q), -38+10*abs(q)); c.rotate(D2(q)); kagit(c, yol([(-34, -52), (-40, -84), (-22, -66), (-10, -96), (2, -68), (18, -90), (22, -62), (34, -74), (30, -46)], True), ALTIN, 5); [kagit(c, skia.Path().addCircle(x_, y_, 5), AK, 2) for x_, y_ in ((-40, -86), (-10, -98), (18, -92))]
    k = kalem(kar(AK, (110, 90, 100), .55), 1.6, .8); [c.drawPath(yol(q_), k) for q_ in ([(8, -2), (3, 2)], [(9, 2), (4, 7)], [(27, 24), (24, 30)], [(20, -28), (29, -29)])]; c.restore()                  # ince çizgiler: yaş
def konus(t, a, b, h=10.): return (.30+.30*math.sin(t*h)+.10*math.sin(t*h*1.7)) if a < t < b else 0.
def omur(t, u, x0=1322, x1=-60, y=548):
    """Uzun şeridin eğrisi; u açılma."""
    s = np.linspace(0, u, 90); return np.stack([x0+(x1-x0)*s, y+46*np.sin(s*7.5-t*1.1)*np.minimum(1, s*5)-60*np.sin(np.pi*s)], 1)
def kopuk(c, x, y, r, a=1.): kagit(c, skia.Path().addCircle(x, y, r), KOPUK, 5, a); c.drawCircle(x-r*.3, y-r*.3, r*.28, duz((255, 255, 255), .7*a))
def kare_e(c, t):
    """Oda tek plan kalmaz: göz sözün gittiği yere süzülür, yakın plandan önce bütüne döner."""
    A = lambda s: kel('E01', s); B = lambda s: kel('E02', s); a1, b1 = Z['E01']; a2, b2 = Z['E02']; ts, tk, ti, so, ol, ku, ip = A('"Biz'), A('Sonra'), A('İnsanın'), B('"Bir insan'), B('Ama olmaz'), B('O güzel'), B('İlle')
    c.save(); kam(c, *ara(t, [(ts-.2, (960, 540, 1.)), (tk-.3, (975, 500, 1.13)), (tk+2.3, (960, 520, 1.02)), (ti+.7, (1215, 520, 1.36)), (a2-1.1, (1200, 500, 1.36)), (a2+.1, (600, 480, 1.48)), (so-.1, (600, 480, 1.52)), (so+1., (1130, 575, 1.27)), (ol+.2, (1140, 570, 1.29)), (ku+.6, (660, 655, 1.33)), (ip-.1, (660, 655, 1.35)), (ip+.8, (1080, 610, 1.18)), (b2, (960, 540, 1.))])); _kare_e(c, t); c.restore()
def _kare_e(c, t):
    s_d1.oda(c, t); A = lambda s: kel('E01', s); B = lambda s: kel('E02', s); a1, b1 = Z['E01']; a2, b2 = Z['E02']; ts = A('"Biz')-.1; tk = A('Sonra')-.1; tb = A('bizden'); ti = A('İnsanın')-.2; tr = A('Ama bir')-.1; dn = sm(t, A('Büyükannesine')-.3, A('Büyükannesine')+.3)
    so = kel('E02', '"Bir insan'); el2 = B('"Bir insan')-.1; ol = B('Ama olmaz')-.1; ku = B('O güzel')-.1; ip = B('İlle')-.2
    # büyükanne
    kon = konus(t, ts, b1)+konus(t, so, b2); u = sm(t, ts, ts+2.6); kr = ln(t, tk, tk+2.6); e2 = sm(t, ip-.1, ip+.4)*(1-sm(t, b2+.3, b2+.9)); n_ = sm(t, ol, ol+.3)*(1-sm(t, ku, ku+.4))
    uz = sm(t, ts-.4, ts)*(1-sm(t, tk+2.2, tk+2.8)); ks = sm(t, ti, ti+.5)*(1-sm(t, a2-.6, a2)); gz = sm(t, b2+.05, T_e3()); mx = lambda p, q: p+(q-p)*gz; nine(c, t, 1500+1100*gz, 420+60*gz, 1.62+.5*gz, (80+20*ks, 120-34*ks-20*e2), (86+22*uz+14*e2, 76-0*uz-60*n_-26*e2), .06+.06*math.sin(t*9)*n_+.05*uz, agiz=kon, kas=.5*n_, gul=.25+.45*e2-.5*sm(t, tb-.2, tb+.5)*(1-ks))
    # uzun şerit: üç yüz çentik
    if u > 0 and kr < 1:
        P = omur(t, u); m = max(3, int(90*(1-kr))); P = P[:m]; w = np.full(m, 54.); kagit(c, serit(P, w), AK, 13); N = np.gradient(P, axis=0); N /= np.linalg.norm(N, axis=1)[:, None]+1e-9; r = skia.Path(); s_ = np.linspace(0, u, 90)[:m]
        for i in range(100):
            q = (i+.5)/100
            if q < s_[-1]: j = np.searchsorted(s_, q); j = min(j, m-1); x, y = P[j]; nx, ny = -N[j][1], N[j][0]; g = 25 if i % 10 == 0 else 13; r.moveTo(x-nx*26, y-ny*26); r.lineTo(x-nx*(26-g), y-ny*(26-g))
        c.drawPath(r, kalem(rgb('8d6f8f'), 3.2))
    if kr > 0:                                                                             # uçtan başlayarak köpük olur
        rr = np.random.default_rng(17)
        for i in range(74):
            q = i/74.; t1 = tk+2.6*(1-q)*.97 if True else 0; v = t-t1; x0, y0 = omur(t1, 1.)[int(q*89)]; f = rr.uniform(0, 6.3); R = rr.uniform(8, 23); y0 += rr.uniform(-24, 24); tav = 118+rr.uniform(0, 60)
            if v > 0: y = y0-(y0-tav)*(1-math.exp(-v*.55*rr.uniform(.7, 1.3))); kopuk(c, x0+26*math.sin(v*1.1+f), y, R*min(1, v*5), .95*(1-sm(gz, .1, .7)))
    # kısa şerit ve ışığı
    if ks > 0: x, y = 1318, 596; L = 150*ks; P = np.array([(x-L*q, y+10*math.sin(q*4+t*1.3)) for q in np.linspace(0, 1, 20)]); kagit(c, serit(P, np.full(20, 46.)), rgb('f7d9b2'), 11, ks); [c.drawPath(yol([(P[k][0], P[k][1]-22), (P[k][0], P[k][1]-10)]), kalem(rgb('b9822e'), 3)) for k in range(2, 19, 3)]
    if t > tr:
        v = t-tr; g = sm(v, 0, .5); yk = 1-(1-ln(v, .7, 3.6))**1.0; x = 1160-200*sm(v, .8, 2.6); y = 596-760*yk**1.6
        if y > -200: parla(c, x, y, 300, rgb('ffe39a'), .75*g); kagit(c, damla(x, y, 21+3*math.sin(t*9)), rgb('ffd37a'), 8, g); kagit(c, damla(x, y+5, 11+2*math.sin(t*11)), KREM, 2, g)
    # iki sopa
    if e2 > 0:
        v = t-ip; X = 1200-120*v; y = 800
        for z in (0, 1): f = v*7.5+z*math.pi; ax = 42*math.sin(f); ky = -26*max(0, math.cos(f)); hop = -10*abs(math.sin(v*7.5)); c.save(); c.translate(X+z*20, y+ky+hop); c.rotate(-ax*.55); kagit(c, _d(-15, -250*e2, 15, 0, 6), KAHVE if z else kar(KAHVE, MUR, .3), 9); [c.drawPath(yol([(-8, -60-60*k), (6, -72-60*k)]), kalem(rgb('4a2c22'), 2.6)) for k in range(3)]; c.restore()
    # el ele iki kâğıt bebek: "severse, evlenirse"
    g = yay(ln(t, el2+.6, el2+1.5))*(1-sm(t, ol, ol+.35))
    if g > .02: c.save(); c.translate(1010, 640-40*g); c.scale(max(.03, g), 1); insan(c, -58, 190, .62, 1, 0, ton=AK, ka=(-10, 150), kb=(94, 118)); insan(c, 58, 190, .62, -1, 0, ton=kar(AK, KREM, .5), etek=(AK, 190, 200, 0), ka=(-10, 150), kb=(94, 118)); c.restore()
    # kız
    sor = sm(t, a2-.2, a2+.3)*(1-sm(t, so+.2, so+.8)); bk = sm(t, ku+.2, ku+.7)*(1-sm(t, ip+.8, ip+1.4)); hz = sm(t, tb-.3, tb+.5)*(1-sm(t, tr, tr+.8)); yu = 1-dn; um = sm(t, tr+.4, tr+1.4)*(1-sm(t, a2-.2, a2+.2))
    if gz > 0: c.drawRect(skia.Rect.MakeWH(W, H), duz(rgb('2c2444'), .45*gz)); c.save(); kam(c, 960, 540, 1+.02*gz)
    denizkizi(c, mx(420, 520), mx(400, 640)+7*math.sin(t*1.2), mx(1.62, 2.75), 1, t, a0=mx(1.62, 1.5), kiv=(0, mx(-.35, .05), mx(-.62, .1)), vur=mx(.07, .22), hiz=1.7, basa=mx(-.42*yu-.22*um+.36*bk+.05*hz, .12), ka=(mx(60, 150), mx(84-44*sor, 60)), kb=(mx(78+10*sor-20*hz, 166), mx(82-30*sor-24*hz, 42)), sac_=dict(L=mx(225, 238), n=11, a0=mx(2.4, 2.35)), gul=mx(.3+.3*um-1.1*hz-.8*bk+.1*sor, .15), kas=mx(.4+.5*sor+.3*hz, .4), agiz=konus(t, a2, so-.15, 9), bak=mx(.2+.4*um, .35), h=mx(6, 8), goz=1.06 if (t % 3.6) < 3.47 else 0)
    if gz > 0: c.restore()
def kare_e3(c, t):
    """Yakın: köpük kırpıntıları avucuna yağar; kapar, açar, boş."""
    a, b = Z['E03']; T0 = T_e3(); tk = kel('E03', 'Silinip')-.1; kp = sm(t, tk, tk+.35)*(1-sm(t, tk+1.25, tk+1.75)); bos = t > tk+.4; z = 1.02+.06*sm(t, T0, b+2); s_d1.oda(c, t); c.drawRect(skia.Rect.MakeWH(W, H), duz(rgb('2c2444'), .45)); c.save(); kam(c, 960, 540, z); rr = np.random.default_rng(23); AX, AY = 1012, 742+7*math.sin(t*1.2)
    for i in range(46):
        v = t-(T0+.05*i); f = rr.uniform(0, 6.3); R = rr.uniform(9, 24); x0 = rr.uniform(700, 1750); hx = rr.uniform(-50, 62); kon = i % 2 == 0
        if v < 0: continue
        yh = AY-24-rr.uniform(0, 26) if kon else 1300; y = -60+430*v; x = x0+(AX+hx-x0)*sm(y, 0, yh) if kon else x0+30*math.sin(v*2+f)
        if y >= yh: y = yh; (not bos) and kopuk(c, x, y, R*(1-.0)*(1-kp))
        elif y < 1200: kopuk(c, x, y, R)
    y = 640+7*math.sin(t*1.2); el_ = 1-1.2*kp
    denizkizi(c, 520, y, 2.75, 1, t, a0=1.5, kiv=(0, .05, .1), basa=.12+.14*sm(t, tk+1.2, tk+2.2), ka=(150, 60), kb=(166, 42), sac_=dict(L=238, n=11, a0=2.35), gul=.15-1.0*sm(t, tk+1.4, tk+2.1), kas=.4+.6*sm(t, tk+1.3, tk+2.), bak=.35, h=8, vur=.22, hiz=1.7, goz=1.06-.18*sm(t, tk+1.3, tk+2.))
    if kp > .02: c.save(); c.translate(AX-16, AY+2); c.scale(kp, kp); kagit(c, egri([(-34, -10), (-10, -42), (30, -40), (56, -14), (52, 20), (16, 36), (-24, 26)]), AK, 8); [c.drawPath(yol([(6+15*k, -40+6*k), (12+15*k, -6+4*k)]), kalem(kar(AK, (110, 90, 100), .4), 2.6)) for k in range(3)]; c.restore()
    c.restore()
