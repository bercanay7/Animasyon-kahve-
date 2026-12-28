"""C: dip. Tek dünya: yığılı kuleler, saray, bahçe; tek kamera. Sonra ablaların anlattıkları ve fırtınadaki şarkı."""
from dunya import *; from saat import Z, kel, SOZ, SON
D = 4900; XK, XS, XB = 560, 1560, 3800; YB = D+30                                          # dip; kuleler, saray, bahçe
ABLA = [((rgb('2f2c4a'), rgb('211f36')), LILA), ((rgb('7d4a32'), rgb('5f3524')), TURK), ((rgb('d8cfb6'), rgb('bdb294')), rgb('4d78a8')), ((rgb('466b63'), rgb('33514b')), SEFT), ((rgb('5b3b63'), rgb('45294d')), LIM)]
SU = [(560, rgb('9ad8c6')), (1330, rgb('62bdae')), (2150, rgb('3a9c99')), (3000, rgb('257d82')), (3850, rgb('1b6069'))]; DIP = rgb('123f4c')
a_ = lambda i: Z[i][0]
def T_dip(): return a_('C01')-1.35
def t_zinc(): return a_('C02')-.75
def t_kop(): return Z['C02'][1]-.35
def t_yuz(): return t_kop()+.75
def t_bah(): return kel('C03', 'Bahçesini')-.2
def t_hey(): return kel('C03', 'Ortasında')-.15
def t_yuk(): return a_('C04')-1.1
def t_mercek(): return kel('C04', 'döndüklerinde')-.7
def kamera(t):
    t0, t1 = T_dip()+.35, Z['C01'][1]-1.5; u = ln(t, t0, t1); u = u**1.35*(1-.0)+0; u = 1-(1-u)**1.0 if u < 1 else 1.; q = sm(t, t0, t1)*.55+.45*ln(t, t0, t1); y = 120+(D-330-120)*q; x = XK+(XS-XK)*sm(t, t1-1.7, t1+.7); z = 1.
    z = ara(t, [(t1-.6, 1.), (t_zinc()+.5, 1.20), (t_yuz()+.1, 1.20), (t_yuz()+2.2, 1.06)]); y += ara(t, [(t1-.6, 0.), (t_zinc()+.5, 55.), (t_yuz(), 55.), (t_yuz()+2.2, -30.), (t_yuk(), -30.), (t_yuk()+2.6, -680.)]); x = x+(XB-XS)*sm(t, t_yuz()+.05, t_yuz()+2.4); return x, y, z
GUN = (XB+30, D-1450, 250)                                                                 # dipten görünen solgun güneş
def bahce(c, t, ac, cic, x=XB, y=YB, rx=500, ry=118, n=96, on=None):
    """ac: yatağın çizilmesi; cic: çiçeklerin açılması. on=True yalnız öndekiler, False yalnız arkadakiler."""
    if on is not True and ac > 0: p = skia.Path(); a = -360*ac; r_ = skia.Rect.MakeLTRB(x-rx*1.07, y-ry*1.08, x+rx*1.07, y+ry*1.14); p.addOval(r_) if ac >= .999 else (p.moveTo(x, y), p.arcTo(r_, -90, 359.9*ac, False), p.close()); kagit(c, p, rgb('24314e'), 9)
    if cic <= 0: return
    Q = []
    for i in range(n): b = i*2.39996; q = math.sqrt((i+.6)/n); Q.append((math.sin(b)*q, math.cos(b)*q, 27+9*((i*37) % 10)/10., b, q))
    for sy, cx_, r, b, q in sorted(Q):
        if on is not None and (sy > .02) != on: continue
        if q < .16: continue
        u = yay(ln(cic, q*.75, q*.75+.25))
        if u > .02: cicek(c, x+cx_*rx, y+sy*ry-7, r*u*(1+.10*sy), b+.10*math.sin(t+b), h=6, ac=.74)
def heykel(c, x, y, s, a=0.): c.save(); c.translate(x, y); c.rotate(D2(a)); kagit(c, _d(-76, -26, 76, 4, 4), rgb('b9c6c6'), 6); insan(c, 0, -24, s, 1, 0, ton=rgb('e6ece8'), ka=(-20, 150), kb=(24, 150), ay=((-20, 0), (20, 0)), basa=-.05); c.restore()
from dunya import _d
def zincir(c, t):
    """Altı kız, katlı kâğıttan el ele açılır."""
    tz = t_zinc(); u = ln(t, tz+.30, tz+2.3); v = u*u*(3-2*u)*(1+.10*math.sin(math.pi*u)*u); fi = 1.42*(1-v); w = math.cos(fi)
    if t < tz+.2: return
    A = 236*w; y = D-335; kap = sm(t, tz+.2, tz+.8); s0 = .55+.25*kap; tk = t_kop(); don_ = ln(t, tk+.05, tk+.42); ay = 60*yay(ln(t, tk, tk+.6)); top = sm(t, tk+1.6, tk+2.8)
    for i in (0, 5, 1, 4, 2, 3):
        x = XS+(i-2.5)*A+(ay if i == 5 else -10*sm(t, tk, tk+.7)); yy = y+16*math.sin(t*1.5+i*.9)*v+(1-kap)*120; sg = 1 if i % 2 else -1; q = w*(1+.0*sg)
        ks = lambda z: (z*(150-6*math.sin(t+i)), 74+10*math.sin(t*1.5+i*.9+z*.45))
        kA, kB = ks(-1), ks(1); 
        if i == 0: kA = (-96, 110)
        if i == 5: kB = (96, 110)
        if i == 4 and t > tk: kB = (150-46*yay(ln(t, tk, tk+.7)), 74+30*yay(ln(t, tk, tk+.7)))
        if i == 5 and t > tk: kA = (-150+48*yay(ln(t, tk, tk+.4)), 74+34*yay(ln(t, tk, tk+.4)))
        if i == 5 and don_ >= .5: continue
        c.save(); c.translate(x, yy); c.scale(max(.03, q*(math.cos(don_*math.pi) if i == 5 else 1)), 1); sr, us = ((ALTIN, BAL), MERCAN) if i == 5 else ABLA[i]; kiz_on(c, 0, 0, s0, t+i, sacr=sr, ust=us, kolA=kA, kolB=kB, sacL=165, sal=.10*math.sin(t*1.5+i*.9), gul=.65, bak=(.5 if i < 5 and t > tk+.3 else 0, 0)); c.restore()
def kucuk(c, t):
    """Küçük kız: zincirden kopar, bahçeye yüzer, çevresinde döner, yukarı bakar."""
    tk = t_kop(); t0 = tk+.235
    if t < t0: return False
    x0, y0 = XS+2.5*236+60, D-335; tb, th, ty = t_bah(), t_hey(), t_yuk()
    x = ara(t, [(t0, x0), (t_yuz()+2.3, XB-430), (tb+.6, XB-470), (tb+3.6, XB+520), (th+.4, XB+470), (th+4.2, XB+395), (ty, XB+390)])
    y = ara(t, [(t0, y0), (t_yuz()+1.2, D-430), (t_yuz()+2.3, D-420), (tb+2.1, D-560), (tb+3.6, D-400), (th+4.2, D-350)])+12*math.sin(t*1.6)
    vx = (ara(t+.05, [(t0, x0), (t_yuz()+2.3, XB-430), (tb+.6, XB-470), (tb+3.6, XB+520), (th+.4, XB+470), (th+4.2, XB+395), (ty, XB+390)])-ara(t-.05, [(t0, x0), (t_yuz()+2.3, XB-430), (tb+.6, XB-470), (tb+3.6, XB+520), (th+.4, XB+470), (th+4.2, XB+395), (ty, XB+390)]))*10
    h = max(0., min(1., abs(vx)/620)); ds = th+.15; yon = 1 if t < ds else -1; fl = abs(math.cos(math.pi*ln(t, ds-.22, ds+.22))) if abs(t-ds) < .22 else 1.; ac = abs(math.cos(math.pi*(.5+.5*ln(t, t0, t0+.2)))) if t < t0+.2 else fl
    yu = sm(t, ty-1.6, ty-.5); du = sm(t, t_yuz()+2.0, t_yuz()+2.7)*(1-sm(t, tb-.1, tb+.4)); a0 = math.pi/2+1.02*h+.10*(1-h)
    c.save(); c.translate(x, y); c.scale(max(.04, ac), 1); denizkizi(c, 0, 0, .86, yon, t, a0=a0, kiv=(.05, -.25+.2*h, .75-.5*h), vur=.16+.18*h, hiz=2.2+3.2*h, basa=(-.62*h if h > .05 else 0)-.42*yu+.10*du, ka=(96-10*h, 34+26*(1-h)-70*yu) if not du > .5 else (62, 46), kb=(106, 60*(1-h)-66*yu) if du < .5 else (52, 22), sac_=dict(L=250, a0=2.45+.5*h), gul=.45, bak=-.2*yu, goz=0. if (t % 3.7) > 3.56 else 1., kas=.3*yu); c.restore(); return True
def dip(c, t, sis=None):
    cx, cy, z = kamera(t); es = esin(t, (t_bah(), t_yuk()))
    zemin(c, DIP, ('r', 960, 420, 1250, rgb('1f6a72')))
    if cy < 4300:
        for i in range(len(SU)-1, -1, -1):
            yy, col = SU[i]; e = H/2+(yy-cy)*z
            if e > -120: su_kati(c, min(e, H+400), 42, 5+i, col, 26, t, alt=False, isik=(0, e-700, 0, e, kar(col, DERIN, .10)))
        e = H/2+(0-cy)*z
        if e > -200: c.save(); su_kati(c, e, 20, 31, KOPUK, 14, t, alt=False); su_kati(c, e-14, 20, 31, rgb('f7d9b0'), 6, t, alt=False, isik=(0, e-500, 0, e, rgb('fbe9cc'))); bulut(c, 1380+8*t, e-150, .9, AK, 8, 3); bulut(c, 330+6*t, e-215, .7, AK, 8, 5); c.restore()
    c.save(); kam(c, cx, cy, z, .82)                                                       # arka tepeler
    if cy > 3300: Y = (D-60)*.82; [su_kati(c, Y+q, 60, k, col, 14, t*.3, x0=-300, x1=5200) for q, k, col in ((-330, 41, rgb('1a5560')), (-170, 44, rgb('174c58')))]
    c.restore(); gx, gy, gr = GUN; gg = sm(t, t_hey()+2.4, t_yuk()+.4)
    c.save(); kam(c, cx, cy, z)
    if gg > 0: c.save(); parla(c, gx, gy, 900*gg, rgb('ffe0a8'), .30*gg); isinlar(c, gx, gy, t, 9, KOPUK, .13*gg, 1500); gunes_su(c, gx, gy, gr*(.6+.4*gg), t, (rgb('e8a04a'), SEFT, KREM), gg); c.restore()
    if cy < 5400 and cx < 1700:                                                            # kule yığını: geçtikçe yerine oturur
        s = 1.17; hh = 700*s; TIP = (0, 4, 1, 3, 5, 2)
        for i in range(5, -1, -1):
            y1 = -30+(i+1)*(D+30)/6.; g = y1-hh/2; m = (cy-g)/820.; sal = math.exp(-max(0, m+.9)*2.2)*math.cos(max(0, m+.9)*7)*4.2 if m > -.9 else 4.2
            if abs(y1-hh/2-cy) < 1100: c.save(); c.translate(XK+sal*7, y1); kule(c, TIP[i], 0, 0, s, .10+.62*((i+.5)/6)**1.1, math.radians(sal*.55+.35*math.sin(t*1.2+i))); c.restore()
        r = np.random.default_rng(12)
        for i in range(9): yy = 500+i*470; (abs(yy-cy) < 800 and balik_surusu(c, XK+(560 if i % 2 else -470)+(40*t if i % 2 else -36*t) % 160, yy, 4, t, .78, -1 if i % 2 == 0 else 1, i, kar((GUL, SEFT, LIM)[i % 3], DERIN, .5*yy/D), 95))
    if 1700 < cy < 3700 and cx < 1500: balina(c, XK+660-46*(t-T_dip()), 3020, 1.25, t, kar(rgb('3a7f92'), DERIN, .25), -1)
    if cy > 3600:
        su_kati(c, D-32, 14, 47, rgb('1a4a52'), 12, 0, x0=-600, x1=5400)
        if cx < 3300: [yosun(c, XS+q, D+20, L, t, rgb('1d6269'), k, tur=k % 2, eg=-.10*es) for q, L, k in ((-900, 420, 1), (-780, 300, 2), (820, 380, 3), (930, 270, 4))]; saray(c, XS, D+6, 1.18, t, .35+.65*sm(t, Z['C01'][1]-2.6, Z['C01'][1]-.6), sm(t, t_zinc()-.1, t_zinc()+.5))
        if cx > 2500:
            [yosun(c, XB+q, D+16, L, t, rgb('1d6269') if k % 2 else rgb('217079'), k, tur=k % 3 % 2, eg=-.16*esin(t, (t_bah(), t_yuk()), 960+q)) for q, L, k in ((-900, 520, 5), (-760, 340, 6), (790, 430, 7), (930, 560, 8), (-1100, 420, 10))]; mercan(c, XB-640, D+22, 82, rgb('7b6f8d'), 3); mercan(c, XB+690, D+20, 74, rgb('8a7a52'), 12)
            v_ = t-t_yuz(); balik_surusu(c, XB+900-95*v_, D-640, 7, t, .8, -1, 4, kar(SEFT, DIP, .35), 110); balik_surusu(c, XB-900+70*v_, D-830, 6, t, .62, 1, 6, kar(LIM, DIP, .45), 90); [deniz_anasi(c, XB+q, D-dy-14*v_, s_, t+i, kar(k_, DIP, .35)) for i, (q, dy, s_, k_) in enumerate(((-560, 560, .75, SEFT), (650, 700, .9, LILA), (-240, 780, .5, GUL)))]
            tb = t_bah(); ac = sm(t, tb, tb+1.1); cic = ln(t, tb+.7, tb+3.0); th = t_hey(); v = t-th
            hy = lambda: ara(t, [(th-.4, D-1500), (th+3.0, YB-4)]); bahce(c, t, ac, cic, on=False)
            if v > -.4: q = sm(t, th+2.2, th+3.0); heykel(c, XB+34*math.sin(v*1.7)*(1-q), hy(), 1.14, .20*math.sin(v*1.7+.6)*(1-q)); 
            bahce(c, t, ac, cic, on=True)
            if v > -.4:                                                                    # batık geminin parçaları
                for i in range(6): r = (i*53 % 10)/10.; yy = D-1650-90*i+300*max(0, v)*(.8+.5*r); (yy < D-10 and (c.save(), c.translate(XB+(-560, -420, -300, 300, 640, 760)[i]+20*math.sin(v*2+i), yy), c.rotate(30*math.sin(v*1.2+i*2)), kagit(c, _d(-46-20*r, -9, 46+20*r, 9, 2), KAHVE, 8), c.restore()))
        if cx < 2700: zincir(c, t)
        yk = t_yuk()                                                                       # ablalar sırayla yükselir
        if t > yk-.2:
            for i in range(5):
                v = t-yk-.42*i
                if v > 0: q = v/2.6; x = XB-520+230*i-0*v; y = D+350-1750*q*(.55+.45*q); o = 1-.35*q; denizkizi(c, x+(gx-x)*.55*min(1, q)**1.5, y, .66*o, 1 if i < 3 else -1, t+i, a0=math.pi/2+.12, kiv=(0, .1, .2), vur=.34, hiz=8, basa=-.25, ka=(44, -92), kb=(58, -84), sac_=dict(L=200, n=8, a0=1.75), sacr=ABLA[i][0], ust=ABLA[i][1], gul=.6)
        kucuk(c, t)
    c.restore()
    c.save(); kam(c, cx, cy, z, 1.32); Y = D*1.32                                          # ön kat
    if cy > 3700: [yosun(c, X*1.32+q, Y+330, L, t, DERIN, k, en=52, tur=k % 2, h=26, eg=-.18*es) for X in (XS, XB) for q, L, k in ((-1010, 640, 21), (-880, 430, 22), (900, 520, 23), (1030, 700, 24))]
    elif cy > 700: 
        for i in range(8): yy = 1500+i*640; (abs(yy-cy*1.32) < 1400 and yosun(c, XK*1.32+(-1010 if i % 2 else 1010), yy+420, 900, t, kar(rgb('1b6069'), DERIN, i/7.), 40+i, en=60, tur=(i//2) % 2, h=26, eg=.12 if i % 2 else -.12))
    c.restore(); kabarciklar(c, t, 12, 3, 40, W-40, 75) if cy > 300 else None
# ---- anlatılanlar: güneş mercek olur
def cember_kat(c, x, y, r, t, col, h, k=0): p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(-300, -300, W+300, H+300)); n = 260; b = np.linspace(0, 2*np.pi, n, endpoint=False); q = r*(1+.030*np.sin(9*b+t*.4+k)+.018*np.sin(15*b-t*.5+k)); ekle(p, yol(list(zip(x+q*np.cos(b), y+q*np.sin(b))), True)); kagit(c, p, col, h)
def sehir(c, t, u, sz, ink):
    """Gece şehri; pencereler sz ile söner (kuğu olur), ink ile iner."""
    c.save(); c.translate(0, 900*ink); r = np.random.default_rng(6); PN = []
    for k, (y0, col, hm) in enumerate(((760, rgb('3b3f74'), 300), (850, rgb('2c2f5e'), 260), (960, rgb('201f45'), 230))):
        x = 180-60*k; q = [(100, 1250)]; X = []
        while x < 1760: w = r.uniform(95, 165); hh = hm*r.uniform(.45, 1.); tp = r.integers(0, 3); yy = y0-hh*u; q += [(x, y0), (x, yy)]+([(x+w/2, yy-w*.55)] if tp == 0 else [(x+w*.3, yy), (x+w*.3, yy-26), (x+w*.7, yy-26), (x+w*.7, yy)] if tp == 1 else [])+[(x+w, yy), (x+w, y0)]; X.append((x, yy, w, y0)); x += w+r.uniform(-6, 16)
        kagit(c, yol(q+[(1820, y0), (1820, 1250), (100, 1250)], True), col, 12)
        for x, yy, w, y1 in X:
            m = int((w-22)//38)
            for a in range(m):
                for b in range(int(max(0, y1+90-yy-20)//52)):
                    if r.random() < .66:
                        px, py, i = x+w/2+(a-(m-1)/2)*38, yy+34+b*52, len(PN); PN.append((px, py, k)); g = 1-ln(sz, (i % 17)/24., (i % 17)/24.+.18)
                        if g > .03: parla(c, px, py, 30, ALTIN, .32*g*u); c.drawPath(_pen(px, py+11, 15, 25), boya(kar(rgb('2a2a50'), rgb('ffd37a'), g*u)))
    c.restore(); return PN
from dunya import _pen
KUGU = [(-70, 6), (-58, 26), (-20, 38), (26, 34), (52, 12), (60, -18), (54, -52), (62, -74), (84, -76), (96, -66), (78, -62), (72, -48), (76, -18), (64, 20), (30, 44), (-24, 48)]
def kugu(c, x, y, s, t, a=0., yon=1, kn=1., h=9):
    """Uçan kuğu: uzun boyun, açılan iki kanat."""
    f = math.sin(t*5.2); c.save(); c.translate(x, y); c.scale(s*yon, s); c.rotate(D2(a)); kagit(c, egri([(6, -4, 's'), (-34, -58-42*f*kn), (-92, -96-86*f*kn, 's'), (-84, -40-36*f*kn), (-58, 2)], True), kar(AK, SIG, .35), h*.7)
    kagit(c, egri([(-92, 4, 's'), (-46, -16), (10, -18), (54, -12), (104, -30), (134, -34), (150, -26), (176, -20, 's'), (148, -16), (128, -20), (96, -8), (52, 14), (0, 20), (-50, 16)], True), AK, h); c.drawPath(yol([(152, -22), (176, -20), (152, -17)], True), duz(rgb('e58a3c'))); c.drawCircle(144, -26, 2.6, duz(MUR))
    kagit(c, egri([(24, -8, 's'), (6, -76-60*f*kn), (-44, -138-120*f*kn, 's'), (-46, -88-60*f*kn), (-74, -92-66*f*kn, 's'), (-60, -44-30*f*kn), (-78, -34-14*f*kn, 's'), (-34, 2)], True), AK, h*1.3); c.restore()
BUZ = [[(-250, 60), (-214, -120), (-150, -170), (-96, -330), (-30, -260), (24, -392), (92, -220), (150, -190), (214, -60), (262, 60)], [(-190, 60), (-160, -90), (-104, -120), (-52, -250), (4, -200), (40, -286), (78, -150), (128, -120), (160, -40), (196, 60)], [(-150, 60), (-124, -60), (-84, -90), (-44, -188), (0, -150), (34, -214), (64, -112), (98, -90), (128, -24), (154, 60)]]
YELP = [[(x-w, 40), (x-w*.99, -60), (x-w*.96, -150), (x-w*.86, -250), (x-w*.4, -330), (x+w*.35, -330), (x+w*.95, -240), (x+w*1.06, -140), (x+w*1.02, -50), (x+w, 40)] for x, w in ((0, 118), (0, 92), (0, 88))]
def buz(c, x, y, s, i, u, col=AK, h=12):
    """u: 0 buz dağı, 1 yelken."""
    P = morf(BUZ[i], YELP[i], u); c.save(); c.translate(x, y); c.scale(s, s); kagit(c, yol(P, True) if u < .3 else egri(P, True, 1.1*sm(u, .3, 1)), kar(col, KREM, u), h)
    if u < .95: a = 1-u; [c.drawPath(yol(q, True), duz(rgb('9cc9d6'), .55*a)) for q in ([P[5], P[6], P[7], P[8], (P[5][0]*.4+30, 40)], [P[3], P[4], (P[4][0], 30), (P[3][0]*.7, 50)])]
    c.restore()
def t_kugu(): return kel('C04', 'kuğular')-.35
def t_buz(): return kel('C04', 'buz')-.35
def t_yel(): return a_('C05')-.95
def kare_c4(c, t):
    """Mercekte: şehrin ışıkları → kuğular → buz dağları. Önde anlatan abla ile dinleyen kız."""
    tm, tk, tz = t_mercek(), t_kugu(), t_buz(); g = sm(t, tm, tm+1.05); al = sm(t, tk-.2, tk+1.0); bz = sm(t, tz-.2, tz+1.0); ty = t_yel(); cik = ln(t, ty-.72, ty)**2; X = 960
    er = sm(t, tm, tm+.35)
    if g < 1: dip(c, t); cx, cy, z = kamera(t); (c.saveLayerAlpha(None, int(255*er)) if er < 1 else None); sx, sy, sr0 = W/2+(GUN[0]-cx)*z, H/2+(GUN[1]-cy)*z, GUN[2]*z
    else: sx, sy, sr0 = X, 470, 0
    X_, Y = sx+(X-sx)*g, sy+(470-sy)*g; R = sr0*.92*(1-g)+460*g+980*cik; ge = kar(kar(GECE, rgb('f4b183'), al), rgb('8fd0cf'), bz); gg_ = sm(t, tm+.05, tm+.6); ge = kar(KREM, ge, gg_)
    if g < 1:
        for rr, cc in ((sr0*1.75*(1-g)+(R+230)*g, rgb('e6a24e')), (sr0*1.32*(1-g)+R*g, SEFT)): n = 60; b_ = np.linspace(0, 2*np.pi, n, endpoint=False); q = rr*(1+.045*np.sin(5*b_+t*.7)*(1-g)+.03*np.sin(9*b_-t*.9)); kagit(c, egri(list(zip(X_+q*np.cos(b_), Y+q*np.sin(b_)))), cc, 10)
    c.save(); p = skia.Path().addCircle(X_, Y, R*1.055); c.clipPath(p, True); zemin(c, ge, ('r', X, 700+60*bz, 700+200*bz, kar(KREM, kar(kar(rgb('4a3f7a'), rgb('fbd9a0'), al), rgb('dff3ea'), bz), gg_))); X0_ = X; Y = 470
    if al < .8: yildizlar(c, t, 60, 9, 620, (1-al*1.25)*gg_)
    if al > 0 and bz < 1: gunes(c, 1130, 640+200*(1-al)+260*bz, 150, t, a=min(1, al*2))
    c.save(); c.translate(X, 640); c.scale(.62+.38*g, .62+.38*g); c.translate(-X, -640); (al < 1 and sehir(c, t, sm(t, tm+.25, tm+1.15), al, sm(t, tk+.1, tk+1.3))); c.restore()
    if al > 0:
        r = np.random.default_rng(3)
        for i in range(7):
            v = t-tk-.09*i; q = sm(v, 0, 1.0); x0, y0 = X-330+110*i, 760-40*(i % 3); x1, y1 = X-300+105*i+30*math.sin(t+i), 300+60*abs(i-3)+14*math.sin(t*1.3+i); s = .10+.62*q
            if v > 0 and bz < .98: b_ = sm(t, tz-.25+.06*i, tz+.6+.06*i); c.save(); kugu(c, x0+(x1-x0)*q+60*(v), y0+(y1-y0)*q+320*b_, s*(1+.7*b_), t+i*.35, -.12*(1-b_), 1, 1-b_); c.restore()
    if t > tz-.42:
        for i, (x, s, d) in enumerate(((X+190, .86, .10), (X-250, .92, .18), (X-10, 1.02, 0))): u = 1-(1-ln(t, tz-.12+d*2, tz+.85+d*2))**3; buz(c, x, 770+520*(1-u)+7*math.sin(t*1.1+i), s, (1, 2, 0)[i], 0)
        c.save(); c.translate(0, 330*(1-sm(t, tz-.42, tz+.22))); dalga_kati(c, 795, 12, 400, t*1.1, rgb('4fa7ab'), 18, 8); dalga_kati(c, 868, 13, 470, -t*1.2, rgb('348b93'), 24, 10); c.restore()
    c.restore()
    Yk = sy+(470-sy)*g; ka = (1-g)**1.3
    for k, (dr, col, h) in enumerate(((0, rgb('e6a24e'), 24), (62, rgb('1f6a72'), 26), (150, rgb('174c58'), 28), (270, rgb('123f4c'), 30))): (k == 0 and g < 1) or cember_kat(c, X_, Yk, R+dr+(1350+120*k)*ka+cik*90*k, t+k, col, h, k*1.7)
    if g < 1: n = 260; b_ = np.linspace(0, 2*np.pi, n, endpoint=False); f_ = lambda r_: yol(list(zip(X_+r_*np.cos(b_), Yk+r_*np.sin(b_))), True); w1 = (1+.030*np.sin(9*b_+t*.4)+.018*np.sin(15*b_-t*.5)); kagit(c, ekle(f_((sr0*1.32*(1-g)+(R+66)*g)*w1), f_(R*w1)), kar(SEFT, rgb('e6a24e'), g), 16)
    q = yay(ln(t, tm+.1, tm+1.1)); ac = sm(t, tm+.2, tm+.8)                               # abla ve küçük kız
    sr, us = ABLA[0 if t < tk else 1 if t < tz else 2]; yy = 660+520*(1-q)+620*cik; f = 1.
    for T_ in (tk, tz): f = min(f, abs(math.cos(math.pi*ln(t, T_-.18, T_+.18))) if abs(t-T_) < .18 else 1)
    c.save(); c.translate(395, yy); c.scale(max(.05, f), 1); denizkizi(c, 0, 0, 1.5, 1, t, a0=1.5, kiv=(0, .2, .3), basa=-.10+.05*math.sin(t*3), ka=(112, -34-10*math.sin(t*2)), kb=(124, -4+8*math.sin(t*2.3)), sac_=dict(L=230), sacr=sr, ust=us, gul=.8, agiz=.25+.25*math.sin(t*9)); c.restore()
    denizkizi(c, 1560, 700+520*(1-q)+620*cik, 1.42, -1, t+2, a0=1.5, kiv=(0, .2, .3), basa=-.16, ka=(40, 40), kb=(30, 28), sac_=dict(L=250), gul=.55, bak=.3, kas=.7, goz=1.08 if (t % 2.9) < 2.8 else 0); (c.restore() if er < 1 else None)
def t_ses(): return a_('C05')+.4
def T_c6(): return a_('C06')-1.2
def kare_c5(c, t):
    """Buz dağları yelken olur; beş kız geminin önünde söyler, şarkı gemiye varınca rüzgârdır."""
    ty = t_yel(); u = sm(t, ty+.1, ty+1.25); f = sm(t, ty+.2, ty+1.8); ts = t_ses(); te = kel('C05', 'Denizciler')-.4; bo = sm(t, te-.2, te+1.4); gk = kar(rgb('8fd0cf'), rgb('4a5a73'), f)
    zemin(c, gk, ('r', 960, 760, 900, kar(rgb('dff3ea'), rgb('8b8fa0'), f)))
    for i in range(6): bulut(c, -120+400*i+(16+4*i)*(t-ty)-300*(1-f), 100+70*(i % 3)-260*(1-f), 1.5-.1*(i % 3), kar(rgb('3a4560'), rgb('2a3350'), (i % 3)/2), 14, i+20)
    dal = 1+1.5*f; ex = 960; eg = (3.2*math.sin(t*1.25)+5.*bo)*f; gy = 742+16*math.sin(t*1.25+1)*f
    dalga_kati(c, 795-75*f, 12*(1-f)+35*f, 400, t*1.1, kar(rgb('4fa7ab'), rgb('2f6a7a'), f), 18, 8)
    vk = ln(t, ty+1.20, ty+1.70); kap = max(.03, abs(math.cos(math.pi*vk)))                  # yekpare yelken direğinde döner, dönünce ikiye bölünmüştür
    if vk < .5:
        for i, (x, s, k) in enumerate(((1150, .86, 1), (710, .92, 2), (950, 1.02, 0))): XX = (ex+232, ex-228, ex+8)[i]; c.save(); c.translate(XX, 0); c.scale(kap, 1); c.translate(-XX, 0); buz(c, x+(XX-x)*u, 770+7*math.sin(t*1.1+i)+(gy-150-770)*u, s*(1-u)+(1.05, 1.0, 1.25)[i]*u, k, u); c.restore()
    if u > .5: q = sm(u, .5, .95); c.save(); c.translate(0, 190*(1-q)); gemi(c, ex, gy, 1.14, t, eg, 0., 26+64*bo+10*math.sin(t*4)*bo, 0., .16*f, yel=1. if vk >= .5 else 0., pencere=True, en=kap if vk >= .5 else 1.); c.restore()
    if u > .9:                                                                             # güvertede üç denizci: şapkasını tutan, kulağını kapatan
        c.save(); c.translate(ex, gy); c.rotate(eg); c.scale(1.14, 1.14); a = sm(u, .9, 1)
        for i, (x, col) in enumerate(((-118, rgb('3f6f8f')), (92, rgb('a5483d')), (300, rgb('55704a')))): k = 1.*bo; ho = ((118, 34), (16, -46), (8, -104))[i]; c.save(); c.translate(x, -96); c.scale(.34*a, .34*a); yo = 1 if i != 1 else -1; bx, by = insan(c, 0, 60, 1., yo, t, ust=col, alt=KREM, kb=(18+(ho[0]-18)*k, 170+(ho[1]-170)*k), ka=(26, 170), gov=.10*k, sacr=(MUR, MUR), kirpik=0, agiz=.0, gul=.3-.9*k, kas=.8*k); c.save(); c.translate(0, 60); c.scale(yo, 1); sapka(c, bx, by, .10*k, KAHVE); c.restore(); c.restore()
        c.restore()
    N = 5
    dalga_kati(c, 868-18*f, 13*(1-f)+50*f, 470, -t*1.2, kar(rgb('348b93'), rgb('26566a'), f), 24, 10)
    q = yay(ln(t, ty+.7, ty+1.8))
    for i in range(N):
        X0 = 190+385*i; Y0 = 800+20*math.sin(t*1.6+i*1.3)+420*(1-q); an = t > ts+.22*i; kiz_on(c, X0, Y0, 1.02, t+i, sacr=ABLA[i][0], ust=ABLA[i][1], kolA=(-104, 60-70*math.sin(t*1.6+i)**2*(an)), kolB=(104, 60-70*math.cos(t*1.6+i)**2*(an)), sacL=190, basa=.06*math.sin(t*1.9+i), agiz=(.55+.4*math.sin(t*5+i*1.4)) if an and t < Z['C05'][1]+.3 else 0, gul=.7, bak=((960-X0)/900., -.8))
                                                                                          # şarkı şeritleri
    for i in range(N):
        v = t-ts-.22*i; X0 = 190+385*i; Y0 = 800+20*math.sin(t*1.6+i*1.3)
        if v > 0:
            L = min(1, v/2.0); hx, hy = ex+(-270, -30, 60, 178, 236)[i], gy-330-26*(i % 3)-(60 if i == 4 else 0); s = np.linspace(0, L, 60); ay = np.sin(s*9-t*4+i)*30*np.sin(np.pi*np.clip(s, 0, 1))**1.4; yd = 1 if i < 3 else -1; b0, b1, b2, b3 = (1-s)**3, 3*s*(1-s)**2, 3*s*s*(1-s), s**3; Px = b0*(X0+4*yd)+b1*(X0+(250 if i != 2 else 215)*yd)+b2*(hx-(90 if i != 2 else -120)*yd)+b3*hx; Py = b0*(Y0-13)+b1*(Y0-20)+b2*(hy+270)+b3*hy+ay; w = 17*(1-.30*s)*np.clip(s/.10, .30, 1); rz = sm(t, te, te+.8); cut = .60 if rz > 0 else 1.1; m = s <= cut+.5*(1-rz)
            if m.sum() > 3: kurdele(c, np.stack([Px+16*np.sin(s*17-t*2.4+i)*np.sin(np.pi*np.clip(s, 0, 1)), Py], 1)[m], 27, -t*1.3+i, 7*L, 8, col=(kar(ABLA[i][1], AK, .20), kar(ABLA[i][1], (30, 34, 60), .28)))
            if rz > 0 and L > .7:                                                          # sözün rüzgâra döndüğü yer
                for j in range(5): q = ((t*1.5+j*.2+i*.13) % 1); xx, yy = ex-520+q*1240, gy-520+95*j+17*i; Lr = 130*math.sin(math.pi*q)*rz; k = skia.Path(); k.moveTo(xx-Lr, yy); k.cubicTo(xx-Lr*.4, yy-14, xx+Lr*.4, yy+14, xx+Lr, yy-4); c.drawPath(k, kalem(rgb('cfd8e2'), 4.5, .55*rz*math.sin(math.pi*q)))
    dalga_kati(c, 1160-212*sm(t, ty, ty+1.2), 24*dal, 430, t*1.25+1, kar(rgb('2a7a84'), rgb('1e4760'), f), 28, 11, tohum=3); (yagmur_ciz(c, t, bo))
def yagmur_ciz(c, t, a):
    if a <= 0: return
    r = np.random.default_rng(2); p = skia.Path()
    for i in range(70): x, v = r.uniform(-100, W+500), r.uniform(1500, 2100); y = (r.uniform(0, H)+t*v) % (H+200)-100; p.moveTo(x-y*.28, y); p.lineTo(x-y*.28-11, y+42)
    c.drawPath(p, kalem(rgb('dfe8ee'), 3., .38*a))
# ---- C06: tek başına
def kare_c6(c, t, son=None):
    """Karanlık bahçe, yakın. Gözün altında damla biçiminde bir kesik açılır; içi boş."""
    ta = kel('C06', 'gözyaşı')-.45; t0 = T_c6(); z = 1+.05*sm(t, t0, t0+4)+.17*sm(t, ta-1.6, ta+3.2); k = sm(t, ta, ta+.9); zemin(c, rgb('12404c'), ('r', 1330, -60, 1250, rgb('2f8a8b')))
    c.save(); kam(c, 960, 540, z, .5); gunes_su(c, 1410, 60, 120, t, (rgb('c98f52'), rgb('dbb592'), rgb('e6d9bd')), .85); isinlar(c, 1410, 40, t, 7, KOPUK, .10, 1500, 1.3, 1.9); c.restore()
    r = np.random.default_rng(5)                                                           # giden ablalar: küçücük
    for i in range(5): v = (t-t0); denizkizi(c, 1160+105*i+20*v, 330-46*i-34*v+10*math.sin(t*2+i), .17*(1-.05*v), 1, t+i, a0=2.2, vur=.3, hiz=6, ka=(80, -40), kb=(90, -20), sacr=ABLA[i][0], ust=ABLA[i][1], sac_=dict(n=5, L=170), h=3)
    c.save(); kam(c, 960, 540, z, .8); su_kati(c, 850, 50, 41, rgb('16505c'), 14, 0); [yosun(c, x, 940, L, t, rgb('1b5d66'), k_, tur=k_ % 2) for x, L, k_ in ((1240, 300, 3), (1420, 420, 5), (1700, 360, 6), (1830, 520, 9), (1010, 220, 12))]; c.restore()
    c.save(); kam(c, 960, 540, z); su_kati(c, 962, 20, 47, rgb('133f4b'), 16, 0); [cicek(c, 60+105*i+20*math.sin(i*3), 1000+26*math.sin(i*2.3), 58+10*math.sin(i*5), i+.06*math.sin(t+i), h=9, ac=.8) for i in range(19)]
    bl = 0. if 2.2 < (t % 4.3) < 2.33 else 1.; uz = sm(t, kel('C06', 'Ağlamak')-.2, kel('C06', 'Ağlamak')+.8); sol = 7*math.sin(t*1.3)
    kk = 0 if KALK[0] is None else max(0., t-KALK[0]); up = -60*sm(kk, 0, .28)*-1-2300*max(0., kk-.22)**2
    denizkizi(c, 610, 560+sol+up, 2.55, 1, t, a0=1.52, kiv=(0, .1, .2), basa=-.26+.12*uz, ka=(34, 78), kb=(52, 70), sac_=dict(L=255, a0=2.2, n=12), gul=.25-.75*uz, bak=.15, goz=bl*(1-.18*uz), kas=.9*uz, damla_=k, h=7)
    [cicek(c, -20+150*i, 1066+16*math.sin(i*2.9), 84+10*math.sin(i*4), i*2+.05*math.sin(t+i), h=14, ac=.8) for i in range(14)]; c.restore(); kabarciklar(c, t, 9, 8, 900, W, 46)
KALK = [None]                                                                              # küçük kızın fırlayıp çıktığı an
def T_c4(): return t_mercek()
def kare_c(c, t):
    if t < T_c4(): dip(c, t)
    elif t < t_yel(): kare_c4(c, t)
    else: kare_c5(c, t)
