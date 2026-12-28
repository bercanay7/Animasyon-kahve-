"""H: şarkıcılar, dans, bahçeye dönen kesikler, kapı önündeki minder, gece merdiveni, kumdaki yüz, iki yüz."""
from kara import *; from kara import _d, _pen; from kisi import YUZ, istiridye; from saat import Z, kel; from s_c import ABLA; from s_f import konus; import s_d3
a_ = lambda i: Z[i][0]; b_ = lambda i: Z[i][1]
def T_h1(): return a_('H01')-1.55
def t_dans(): return a_('H02')+.55
def t_egim(): return a_('H03')-1.0
def T_h4(): return a_('H04')-1.5
def T_h5(): return a_('H05')-1.5
def T_h6(): return a_('H06')-1.55
def T_h7(): return a_('H07')-1.0
# ---- yandan üstten görülen salon
CXS, CYS, RS = 960, 800, 640
N_AD = 42
def _yol():
    """Dansın izi: dıştan içe sarmal; (açı, yarıçap)."""
    P = []; r = .92; b = 2.5
    for i in range(N_AD): P.append((b, r)); q = min(.285, 1.15*max(r, .12)); b += q/max(r, .12); r = max(0., r-q*.285/(2*math.pi*max(r, .12)))
    return P
YOL = _yol()
def t_ad(i): return t_dans()+.30+.245*i
def yer(i, k): i = max(0., min(N_AD-1., i)); j = int(i); f = i-j; A = YOL[j]; B = YOL[min(N_AD-1, j+1)]; g = lambda q: (CXS+math.cos(q[0])*q[1]*RS, CYS+math.sin(q[0])*q[1]*RS*k); u, v = g(A), g(B); return u[0]+(v[0]-u[0])*f, u[1]+(v[1]-u[1])*f
SEYIR = [(66, 1), (212, 1), (1520, -1), (1665, -1), (1815, -1)]
RENK = [rgb('5b7f94'), rgb('6f8a68'), rgb('7a628c'), rgb('4d6a8a'), rgb('8a7a58'), rgb('6d5f86')]
def kasr(c, t, k):
    """Kara sarayının salonu. k: zeminin bakışa göre açıklığı (.26 yandan, 1 tepeden)."""
    q = (k-.26)/.74; dy = -1050*q; zemin(c, rgb('efe4cf'), ('r', 960, 800, 1200, rgb('fbf4e4')))
    if q < 1:
        c.save(); c.translate(0, dy); kagit(c, yol([(-60, -60), (W+60, -60), (W+60, 640), (-60, 640)], True), rgb('dba552'), 9, isik=(0, 0, 0, 640, rgb('f0ca80')))
        for i in range(6): x = 110+340*i; p = _pen(x, 632, 214, 500); kagit(c, p, rgb('f6e6c2'), 7); p = _pen(x, 622, 172, 456); kagit(c, p, rgb('27305a'), 1); c.save(); c.clipPath(p, True); yildizlar(c, t+i, 14, 20+i, 500, .9); c.restore(); golge(c, p, 0)
        for i in range(5):                                                                 # mumlu aplikler
            x = 280+340*i; parla(c, x, 330, 130, rgb('fff0b8'), .6+.06*math.sin(t*7+i*2)); kagit(c, egri([(x-34, 372, 's'), (x+34, 372, 's'), (x+18, 404), (x, 414), (x-18, 404)], True), rgb('a4693a'), 5); [(kagit(c, _d(x+z*20-5, 344, x+z*20+5, 374), KREM, 3), kagit(c, damla(x+z*20, 336, 8+1.2*math.sin(t*9+z+i)), rgb('ffb84a'), 2)) for z in (-1, 1)]
        kagit(c, yol([(-60, 626), (W+60, 626), (W+60, 662), (-60, 662)], True), rgb('a4693a'), 6); c.restore()
    for r in (1.16, 1.02): kagit(c, skia.Path().addOval(skia.Rect.MakeLTRB(CXS-RS*r*1.28, CYS-RS*r*k, CXS+RS*r*1.28, CYS+RS*r*k)), rgb('e2d2b4') if r > 1.1 else rgb('f7eeda'), 4)
def seyirci(c, t, k, al=0., h=1., on=None):
    for i, (x, yon) in enumerate(SEYIR):
        b = math.atan2(0, 1); y0 = 700+34*(i % 2); kg_ = (k-.26)/.74; y = CYS+(y0-CYS)*(1+2.6*kg_); x = CXS+(x-CXS)*(1+2.3*kg_**1.3); c.save(); c.translate(x, y); c.scale(1, max(.02, h)); el = 13*abs(math.sin(t*9+i*1.3))*al; ka = i in (1, 2, 4); F = dict(etek=(kar(RENK[i], KREM, .25), 180, 205, .03*math.sin(t+i)), sactur='topuz') if ka else dict(alt=rgb('6a5a50'))
        insan(c, 0, 0, 1.0, yon, t+i, ust=RENK[i], kb=(66, 86-el), ka=(60, 92+el), sacr=((70+20*i, 52+8*i, 44), (50+14*i, 36+6*i, 34)), kirpik=1 if ka else 0, gul=.7, basa=.03*math.sin(t*1.4+i), h=5, **F); c.restore()
def sarki_yolu(t, u, x0, y0, n=90):
    from scipy.interpolate import CubicSpline
    K = np.array([(x0, y0), (x0+110, y0-60), (x0+260, y0-20), (1300, 330), (1440, 250), (1560, 330), (1500, 470), (1370, 520), (1330, 420)], float); s = np.linspace(0, 1, len(K)); q = np.linspace(0, u, n); P = CubicSpline(s, K)(q); P[:, 1] += 11*np.sin(q*19-t*2.4)*np.minimum(1, q*8); return P
def kare_h1(c, t, bahce_=True):
    a, b = Z['H01']; a2, b2 = Z['H02']; T1 = T_h1(); tz = kel('H01', 'Kız')-.5; td = t_dans(); te = t_egim(); a3, b3 = Z['H03']; eg = sm(t, te, te+2.1); k = .26+.74*eg; hh = math.sqrt(max(0, 1-(eg*.99)**2)); tb = kel('H01', '"Bir bilse')-.2
    CX, CY, CZ = ara(t, [(T1, (1010, 540, 1.06)), (tz, (1010, 540, 1.06)), (tz+1.5, (560, 500, 1.55)), (b-.1, (580, 500, 1.62)), (a2+1.0, (960, 560, 1.)), (te, (960, 590, 1.04)), (te+2.1, (960, 800, .84)), (T_h4(), (960, 800, .88))]); c.save(); kam(c, CX, CY, CZ); kasr(c, t, k)
    # şarkıcılar
    cek = sm(t, b-.2, td+.2); al = sm(t, kel('H01', 'alkışladı')-.6, kel('H01', 'alkışladı'))*(1-sm(t, tz+.4, tz+1.6)); u = sm(t, T1+.9, a+1.9); u0 = sm(t, tz-.4, tz+1.4)
    if cek < 1:
        P = sarki_yolu(t, u, 962, 420); n = len(P); i0 = int(n*u0)
        for i, (x, col, sr) in enumerate(((770, rgb('6f8a68'), (120, 78, 46)), (690+0, rgb('7a628c'), (52, 44, 58)), (900, rgb('5b7f94'), (168, 112, 60)))):
            if i == 1: x = 640
            m = i == 2; ag = (.45+.35*math.sin(t*(3.1 if m else 2.6)+i))*(1-u0)*(t > T1+.8); insan(c, x-900*cek**1.4*(1+.1*i)*1.0, 742+(24 if m else 0), 1.0, 1, t+i, ust=col, etek=(kar(col, KREM, .3), 185, 205, .04*math.sin(t*1.2+i)), sactur='topuz', sacr=(sr, tuple(int(v*.7) for v in sr)), ka=(50, 120-20*ag), kb=(66+30*m*(1-u0), 104-70*m*(1-u0)), basa=-.10*(1-u0), agiz=max(0, ag), goz=1 if (t+i) % 3.4 < 3.28 else 0, gul=.4)
        if i0 < n-3 and u > .02: kurdele(c, P[i0:], 36, -t*1.2, 7, 9, col=(rgb('ecb0c0'), rgb('c67f98')))
    # prens
    c.save(); px, py = 1330+60*0, 745; pyk = CYS+(py-CYS)*(1+2.6*eg); px = CXS+(px-CXS)*(1+2.6*eg**1.3); c.translate(px, pyk); c.scale(1, max(.02, hh)); el = 16*abs(math.sin(t*8.6))*max(al, .9*sm(t, a3-.2, a3+.4)); insan(c, 0, 0, 1.06, -1, t, **{**PRENS, **dict(kb=(70, 78-el), ka=(64, 88+el), gul=.8, basa=-.04+.03*math.sin(t*1.6), goz=1 if (t % 3.9) < 3.78 else 0)}); c.restore()
    seyirci(c, t, k, max(al*.9, sm(t, a3-.3, a3+.3)), hh)
    # kesikler: her basışta biri
    bh = sm(t, a3+.2, a3+1.7)*(1 if bahce_ else 0); eg_o = t if bahce_ else None                                                              # bahçeye dönüş
    if bh > 0: kagit(c, skia.Path().addOval(skia.Rect.MakeLTRB(CXS-RS*1.06, CYS-RS*1.06*k, CXS+RS*1.06, CYS+RS*1.06*k)), rgb('24314e'), 5, bh)
    for i in range(N_AD if bahce_ else 0):
        o = sm(t, t_ad(i), t_ad(i)+.26)
        if o <= 0: continue
        x, y = yer(i, k); b_a = YOL[i][0]+math.pi/2+.35*(-1)**i; c.save(); c.translate(x, y); c.scale(1, k)
        if bh < 1: kesik(c, 0, 0, 96, b_a, o*(1-bh*.6), .17)
        if bh > 0: q_ = yay(ln(bh, .35*i/N_AD, .35*i/N_AD+.65)); cicek(c, 0, 0, 80*q_+.01, b_a+.06*math.sin(t+i), MERCAN, MERK, 7, 6, .82)
        c.restore()
    # kız
    if t < td+.3:                                                                          # solda durur, boynuna dokunur
        bo = sm(t, tz+.7, tz+1.5)*(1-sm(t, b-.2, b+.4)); x = 360; bak_ = sm(t, tb+1.0, tb+1.6)*(1-sm(t, b, b+.3)); q = ln(t, a2, td+.3); x0, y0 = yer(0, .26); X = x+(x0-x)*q*q*(3-2*q); yr = math.sin(t*7.5)*(0 < q < 1); kiz(c, X, 830+(y0-830)*q, 1.10, 1, t, ay=((-13-26*yr, -8*max(0, yr)), (13+26*yr, -8*max(0, -yr))), kb=(66-50*bo, 104-88*bo), ka=(34, 160), basa=.10*bo-.06*bak_, gul=.15-.6*bo+.5*bak_, kas=.6*bo, bak=.3*bak_, goz=1 if (t % 3.6) < 3.47 else 0, h=7)
    else:
        i = (t-t_ad(0))/.245; x, y = yer(i, k); bit = i > N_AD-1; hop = abs(math.sin(math.pi*max(0, i)))*(0 if bit else 1); dn = (t-td)*2.35 if not bit else (t_ad(N_AD-1)-td)*2.35+.35*(t-t_ad(N_AD-1)); cs = math.cos(dn*math.pi*.62); yon = 1 if cs >= 0 else -1; w_ = .10+.90*abs(cs)
        if eg < .97:
            c.save(); c.translate(x, y); c.scale(w_, max(.02, hh)); kol_ = math.sin(t*2.1); kiz(c, 0, 0, 1.12, yon, t, ay=((-15-10*kol_, -16*hop), (17+16*hop, -4)), sal=.55*math.sin(dn*2), en=250, boy=192, kb=(96, 20-70*max(0, kol_)), ka=(-88, 26-60*max(0, -kol_)), basa=-.16+.10*math.sin(t*1.7), gul=.35, goz=.0 if math.sin(t*.9) > .5 else 1, L=250, sac_=dict(a0=2.4, cek=.4*math.sin(dn*2)), h=8); c.restore()
        if eg > .55 and bahce_: kiz_tepe(c, x, y, k, -D2(dn*1.2), sm(eg, .55, .97))
    c.restore()
def kiz_tepe(c, x, y, k, a, o=1., s=1.):
    """Tepeden: beyaz etek, altın saç."""
    c.save(); c.translate(x, y); c.scale(s, s*k); c.rotate(a); n = 14; kagit(c, egri([((112+(9 if j % 2 else -7))*math.cos(j*math.pi/n), (112+(9 if j % 2 else -7))*math.sin(j*math.pi/n)) for j in range(2*n)], True, 1.), AK, 10, o); [c.drawPath(yol([(40*math.cos(j*math.pi/n*2), 40*math.sin(j*math.pi/n*2)), (104*math.cos(j*math.pi/n*2+.12), 104*math.sin(j*math.pi/n*2+.12))]), kalem(rgb('d9cdb8'), 2.4, o)) for j in range(n)]
    [kagit(c, serit(np.array([(math.cos(z)*16, math.sin(z)*16), (math.cos(z)*104, math.sin(z)*104)]), 17), AK, 6, o) for z in (.2, math.pi+.2)]; kagit(c, skia.Path().addCircle(0, 0, 34), MERCAN, 5, o)
    for j in range(13): z = j*2*math.pi/13; q = np.linspace(0, 1, 12); kagit(c, serit(np.stack([np.cos(z+.9*q)*(8+66*q), np.sin(z+.9*q)*(8+66*q)], 1), 17*(1-q**2)), kar(ALTIN, BAL, .5+.5*math.sin(j*2.4)), 4, o)
    kagit(c, skia.Path().addCircle(0, 0, 21), ALTIN, 4, o); c.restore()
# ---- kapı, minder
def oturan(c, x, y, s, t, basa=0., ust=MERCAN, etr=AK, kb=(96, 92), sal=0., L=232, h=6, yon=1, aya=True, **k):
    """Yerde dizlerini çekmiş oturan elbiseli kız; (x,y) boyun."""
    c.save(); c.translate(x, y); c.scale(yon*s, s); sac(c, -16+30*math.sin(basa), -46+6*abs(basa), 2.0-.3*basa, L, 12, t, 34, 24, col=(ALTIN, BAL), h=4); kol(c, -2, 42, kb[0]-14, kb[1]+6, 1, 70, 66, h=4, kolluk=(ust, .3, .2))
    if aya: [ayak(c, ax, 236-6*i, .92, 1, 4) for i, ax in enumerate((118, 146))]
    boyun(c, 2+30*math.sin(basa), -24, 2, 10, 5); kagit(c, egri([(-28, 26, 's'), (28, 22, 's'), (36, 70), (40, 132), (-40, 138), (-34, 70)], True, 1.), ust, 6); kagit(c, egri([(-40, 116, 's'), (34, 108, 's'), (92, 92), (130, 96), (140, 130), (146, 214, 's'), (60, 230), (-40, 232), (-74, 220, 's'), (-60, 160)], True, 1.), etr, 7); [c.drawPath(yol(q_), kalem(kar(etr, (90, 80, 110), .35), 2.2, .8)) for q_ in ([(-20, 130), (20, 180), (30, 226)], [(20, 120), (74, 150), (90, 226)], [(100, 104), (122, 150), (124, 220)])]
    bas_yan(c, 9+30*math.sin(basa), -38+14*abs(basa), basa, 1., 1, h=6, **k); kol(c, 14, 44, *kb, yon=1, u=70, l=66, h=6, kolluk=(ust, .3, .2)); c.restore()
KAPX = 800
def kare_h4(c, t, arka=True, disk=True):
    T4 = T_h4(); a, b = Z['H04']; tk = kel('H04', 'Kapısının')+.1; T5 = T_h5(); kp = sm(t, tk, tk+1.7)
    if arka: _kapi(c, t, a, b, tk, kp)
    if disk: _minder(c, t, a, b, tk, T4)
def _kapi(c, t, a, b, tk, kp):
    zemin(c, rgb('343a66'), ('r', KAPX, 500, 1100, rgb('56588a'))); [kagit(c, _d(x-3, -20, x+3, 830), rgb('2c3159'), 2) for x in range(60, 1960, 170)]
    kagit(c, yol([(-60, 838), (W+60, 838), (W+60, H+80), (-60, H+80)], True), rgb('4a3f63'), 10); isk = 1-kp
    if isk > .01: c.drawPath(yol([(KAPX-250, 838), (KAPX+250, 838), (KAPX+250+420*isk+120, 1110), (KAPX-250-200*isk, 1110)], True), duz(rgb('ffd98a'), .45*isk))
    p = _pen(KAPX, 838, 640, 860); kagit(c, p, rgb('d9b98a'), 14); p = _pen(KAPX, 838, 540, 780); kagit(c, p, rgb('f6c772'), 1, isik=('r', KAPX, 420, 520, rgb('ffe9b4'))); c.save(); c.clipPath(p, True)
    ts, te = kel('H04', '"küçük')-.1, kel('H04', 'dedi')-.05; gor = 1-sm(t, tk+.7, tk+1.5); insan(c, KAPX-10-60*sm(t, tk-.2, tk+1.2), 832, 1.32, 1 if t < tk else 1, t, **{**PRENS, **dict(kb=(110-60*sm(t, tk-.6, tk), 70+60*sm(t, tk-.6, tk)), ka=(24, 170), gul=.8, basa=.05, agiz=konus(t, ts, te, 9))})
    for z in (-1, 1): w = 270*(.12+.88*kp); q = _d(0, 40, w, 842); c.save(); c.translate(KAPX+z*270, 0); c.scale(-z, 1); kagit(c, q, rgb('7a4a34'), 14); [kagit(c, _d(w*.16, 150+330*j, w*.84, 420+330*j, 6), rgb('8d5a3f'), 3) for j in range(2)]; kagit(c, skia.Path().addOval(skia.Rect.MakeLTRB(w*.86-9*kp-2, 548, w*.86+9*kp+2, 578)), ALTIN, 4); c.restore()
    c.restore(); golge(c, p, 0); isl = .75+.10*math.sin(t*1.7)
    if kp > .4: parla(c, KAPX, 850, 330, rgb('ffcf7a'), .55*sm(kp, .4, 1)*(1-sm(t, T_h5()-.55, T_h5()-.05))); c.drawRect(skia.Rect.MakeLTRB(KAPX-262, 834, KAPX+262, 846), duz(rgb('ffe6a6'), sm(kp, .5, 1)))
def _minder(c, t, a, b, tk, T4):
    MX, MY = 1330, 962; ot = sm(t, tk+.5, tk+1.5); uy = sm(t, b-1.2, b+.1)
    q = sm(t, T4+.1, T4+1.5); R = RS*1.06*.88*(1-q)+212*q; kk = 1-.72*q; X = 960+(MX-960)*q; Y = 540+(MY-540)*q                               # bahçe minder olur
    col = kar(rgb('24314e'), rgb('b0413a'), sm(q, .4, 1)); kagit(c, skia.Path().addOval(skia.Rect.MakeLTRB(X-R, Y-R*kk+26*q, X+R, Y+R*kk+40*q)), kar(col, (0, 0, 0), .28), 12); kagit(c, skia.Path().addOval(skia.Rect.MakeLTRB(X-R, Y-R*kk-10*q, X+R, Y+R*kk+4*q)), col, 3)
    for i in range(N_AD if q < .95 else 0): (bb, r) = YOL[i]; cicek(c, X+math.cos(bb)*r*R/1.06, Y-4*q+math.sin(bb)*r*R*kk/1.06, 80*.88*R/(RS*.93)*(1-q**2), bb+math.pi/2+.35*(-1)**i+.06*math.sin(t+i)*(1-q), MERCAN, MERK, 7, 5*(1-q)+1, .82)
    if q < .6: dn = (t_ad(N_AD-1)-t_dans())*2.35+.35*(t-t_ad(N_AD-1)); kiz_tepe(c, X, Y, kk, -D2(dn*1.2), 1-sm(q, .4, .6), .88*(1-.5*q))
    if q > .35:
        g = sm(q, .35, .8); TO = tk+1.0; c.save(); c.translate(MX, 0); c.scale(max(.05, math.sin(math.pi/2*min(1., abs(t-TO)/.14))), 1); c.translate(-MX, 0)
        if ot < .5: kiz(c, X-20, Y+14+30*ot, 1.16*(.35+.65*g), -1, t, basa=.05, kb=(60, 100), ka=(40, 130), gul=.7, h=7)
        else: oturan(c, MX+26, MY-250+34*sm(ot, .5, 1)+3*math.sin(t*1.5), 1.05, t, basa=.05+.42*uy, yon=-1, gul=.15, goz=(1-uy)*(1 if (t % 3.3) < 3.17 else 0), kas=.2, kb=(108, 96), h=7)
        c.restore()
# ---- gece merdiveni
def gece_deniz(c, t, ay=1., ev=.0, ax=560, ay_y=210):
    zemin(c, rgb('151c3c'), (0, 0, 0, 700, rgb('3a4a86'))); yildizlar(c, t, 80, 8, 560, .9); parla(c, ax, ay_y, 330, rgb('f4ecc8'), .34*ay); p = skia.Path().addCircle(ax, ay_y, 74); kagit(c, p, rgb('f8f0d2'), 9, ay)
    if ev > 0: c.save(); c.clipPath(p, True); c.drawCircle(ax-162*(1-ev), ay_y-14*(1-ev), 78, duz(rgb('232c55'), .96)); c.restore()
def kare_h5(c, t):
    T5 = T_h5(); a, b = Z['H05']; tb = kel('H05', 'Bir gece')-.6; te = kel('H05', 'El salladı')-.2; tn = kel('H05', 'Ondan')-.1; tt = kel('H05', 'onu tanıdılar')-.2; ev = (t-tn)/1.35 if t > tn else 0.; ev_ = 1-abs(1-2*(ev % 1.)) if t > tn and t < tn+4.05 else 0.
    CX, CY, CZ = ara(t, [(T5, (1240, 640, 1.45)), (tb-.6, (1220, 640, 1.42)), (tb+1.6, (960, 540, 1.)), (b+2, (940, 540, 1.04))]); c.save(); kam(c, CX, CY, CZ); gece_deniz(c, t, 1, 1.05*ev_); dalga_kati(c, 600, 7, 420, t*.7, rgb('2b4a86'), 14, 8)
    [c.drawPath(yaprak(560+34*math.sin(i*2.3+t*.8)*(1+i*.12)-40-6*i, 626+27*i, 0, 80+12*i, 7), duz(rgb('f4ecc8'), .55*(1-i/13.)*(1-.6*ev_))) for i in range(12)]
    gel = sm(t, tb, tb+2.2); tan = sm(t, tt, tt+.6); SX = [(250, 700), (420, 660), (590, 720), (760, 664), (900, 726)]; Q = []
    dalga_kati(c, 690, 9, 440, -t*.8+1, rgb('24407a'), 16, 9)
    for i in (1, 3, 0, 2, 4):
        x, y = SX[i]; s = .74 if i in (1, 3) else .88; y = y+230*(1-gel)+8*math.sin(t*1.3+i*1.4)+40*ev_; x -= 160*(1-gel); el = sm(t, tt+.12*i, tt+.4+.12*i)*(1-sm(t, tn+.3, tn+1)); sm_ = math.sin(t*8+i)
        denizkizi(c, x, y, s, 1, t+i, a0=1.5, kiv=(0, .1, .2), basa=-.14, ka=(52, 90), kb=(66+14*el*sm_, 88-158*el), sac_=dict(L=200, n=9, a0=2.4), sacr=ABLA[i][0], ust=ABLA[i][1], gul=-.3+1.*tan, kas=.7*(1-tan)+.2, agiz=(.35+.25*math.sin(t*2.4+i))*gel*(t > tb+1), h=6, sus=0); Q.append((x+s*56, y-s*22, i))
    dalga_kati(c, 782, 12, 470, t*.9, rgb('1d3568'), 20, 9)
    u = sm(t, tb+1.4, te+.2)*(1-0); u0 = sm(t, tn+.2, tn+2.2)
    # basamaklar sağda
    for k in range(5, -1, -1): y = 860-84*k; x0 = 1180+118*k; kagit(c, yol([(x0, y+24), (W+140, y+24), (W+140, H+200), (x0, H+200)], True), kar(rgb('55608f'), rgb('2a3160'), .10*k), 10); kagit(c, yol([(x0-14, y), (W+140, y), (W+140, y+28), (x0-14, y+28)], True), rgb('8d97c0'), 6)
    sl = sm(t, te, te+.3)*(1-sm(t, tn-.1, tn+.4)); tr = math.sin(t*9)*sl; kz = 1 if (t % 3.7) < 3.57 else 0; X, Y = 1330, 640
    c.save(); c.translate(X, Y+4*math.sin(t*1.3)); c.scale(-1.2, 1.2); basa = .16*(1-gel)-.06*gel; sac(c, -16+30*math.sin(basa), -46, 1.95, 232, 12, t, 34, 24, col=(ALTIN, BAL), h=4); kol(c, -2, 42, -40, 150, -1, 70, 66, h=4, kolluk=(MERCAN, .3, .2))
    for i in range(2): x_ = 150+26*i+5*math.sin(t*1.6+i*2); kagit(c, serit(np.array([(112+16*i, 150), (134+20*i, 190), (x_-6, 250), (x_, 300)]), np.array([26, 24, 21, 18])), AK, 5); ayak(c, x_+3, 322, .9, 1, 4, .25)
    boyun(c, 2+30*math.sin(basa), -24, 2, 10, 5); kagit(c, egri([(-28, 26, 's'), (28, 22, 's'), (32, 70), (34, 124), (-38, 128), (-32, 70)], True, 1.), MERCAN, 6); kagit(c, egri([(-40, 108, 's'), (34, 100, 's'), (100, 112), (150, 134), (166, 186, 's'), (150, 236), (96, 222), (20, 200), (-50, 196, 's')], True, 1.), AK, 7); bas_yan(c, 9+30*math.sin(basa), -38+10*abs(basa), basa, 1., 1, h=6, goz=kz*(.75+.25*gel), gul=-.35+.8*sl, kas=.5+.4*gel, bak=.3, agiz=.5*sm(t, te-.9, te-.6)*(1-sm(t, te-.1, te+.2))); kol(c, 14, 44, 66+30*sl+16*tr, 96-190*sl, yon=1 if sl < .3 else -1, u=70, l=66, h=6, kolluk=(MERCAN, .3, .2)); c.restore()
    if u > 0 and u0 < 1:                                                                   # şarkı ona ulaşır; ondan çıkan yok
        for x, y, i in Q: n = 70; q = np.linspace(u0, u, n); X1, Y1 = 1262, 596-14*i; P = np.stack([x+(X1-x)*q, y+(Y1-y)*q-(120+26*((i*2) % 5))*np.sin(np.pi*q)+14*np.sin(q*15-t*2+i)*np.sin(np.pi*q)], 1); kurdele(c, P, 15, -t+i, 6, 6, col=(kar(ABLA[i][1], KREM, .35), kar(ABLA[i][1], (40, 40, 90), .3)))
    sg = 1-sm(t, tb-.4, tb+1.4); yn = X-1.2*170; dalga_kati(c, 962, 10, 500, -t*.9+2, rgb('172c5a'), 24, 9)
    for i in range(3): v = (t*.42+i/3.) % 1.; c.drawOval(skia.Rect.MakeLTRB(yn-30-150*v, 1000-8-20*v, yn+30+110*v, 1000+8+20*v), kalem(kar(MERCAN, rgb('a8dff0'), min(1, v*1.6)), 4*(1-v)+.5, .75*(1-v)))
    parla(c, yn, 990, 90, MERCAN, .28*sg+.08); c.restore()
# ---- kumdaki yüz
def _yuzcizgi():
    p = egri([list(q) for q in YUZ], True, 1.); k = skia.Path(); k.moveTo(14, -7); k.cubicTo(19, -18, 30, -18, 35, -9); k.moveTo(14, -22); k.cubicTo(21, -28, 29, -28, 36, -21); k.moveTo(33, 20); k.cubicTo(38, 20, 42, 21, 45, 20); S = []
    for i in range(5): q = skia.Path(); q.moveTo(26-9*i, -48-3*i+2*i*i*.3); q.cubicTo(-20-9*i, -64+8*i, -62-6*i, -20+10*i, -66-9*i, 74-9*i); S.append(q)
    return p, k, S
def cizim(c, x, y, s, u, col=rgb('a57c46'), w=2.6, a=1.):
    """u: çizilen oran; önce yüz, sonra göz, sonra saç."""
    c.save(); c.translate(x, y); c.scale(s, s); p, k, S = _yuzcizgi(); L = [p, k]+S; W_ = [.40, .16]+[.088]*5; t0 = 0.
    for q, w_ in zip(L, W_):
        v = ln(u, t0, t0+w_); t0 += w_
        if v <= 0: continue
        m = skia.PathMeasure(q, False)
        while True:
            l = m.getLength(); r = skia.Path(); (l > 0 and m.getSegment(0, l*v, r, True)); c.save(); c.translate(.9, 1.1); c.drawPath(r, kalem((255, 244, 214), w, .7*a)); c.restore(); c.drawPath(r, kalem(col, w, a))
            if not m.nextContour(): break
    c.restore()
def cizim_uc(u): p, _, S = _yuzcizgi(); m = skia.PathMeasure(p if u < .4 else S[min(4, max(0, int((u-.56)/.088)))], False); q = m.getPosTan(m.getLength()*(u/.4 if u < .4 else ln((u-.56)/.088 % 1., 0, 1)))[0]; return q.x(), q.y()
FX, FY, FS = 930, 625, 4.7
def kiz_golge(c, x, y, s, a, eg=0.):
    c.save(); c.translate(x, y); c.skew(eg, 0); c.scale(s, s); p = egri([list(q) for q in YUZ], True, 1.); q = skia.Path(p)
    for r in _yuzcizgi()[2]: pass
    q.addPath(egri([(30, -50, 's'), (-14, -66), (-52, -44), (-70, 4), (-82, 74, 's'), (-60, 70), (-48, 84, 's'), (-36, 52), (-26, 60, 's'), (-22, 20), (6, -30)], True, 1.)); q.addPath(yol([(-20, 24), (12, 34), (16, 110), (-28, 110)], True)); q = skia.Simplify(q) or q; c.drawPath(q, skia.Paint(AntiAlias=True, Color=skia.Color(58, 40, 86, int(255*a)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, .35))); c.restore()
def gok_h67(c, t):
    """Kumsalın göğü; kum yaprağı düşerken ufuk aşağı iner ve H07'nin denizi olur."""
    T7 = T_h7(); m = sm(t, T7+.05, T7+1.0); L = lambda a, b: a+(b-a)*m; v = 5*(t-T7); zemin(c, rgb('9fd6d4'), (0, 0, 0, L(260, 800), rgb('fdf0cf'))); bulut(c, L(590, 420)+v, L(96, 170), L(.7, 1.1), rgb('fdf3df'), L(7, 9), 2); bulut(c, L(1570, 1330)+v, L(70, 130), L(.8, .9), rgb('fdf3df'), L(7, 9), 5); dalga_kati(c, L(178, 640), L(6, 10), 330, t*.8, rgb('6db9b8'), L(10, 14), L(7, 9)); dalga_kati(c, L(226, 740), L(8, 13), 420, -t*.7, rgb('4aa0a4'), L(12, 18), L(8, 9))
def kare_h6(c, t):
    T6 = T_h6(); a, b = Z['H06']; ts = kel('H06', '"Bir')-.1; tc = kel('H06', 'Kıyıda')-.3; tg = kel('H06', 'Sen ona')-.25; T7 = T_h7(); u = ln(t, tc, kel('H06', 'Dünyada')+1.2); gok_h67(c, t)
    dus = 1500*sm(t, T7+.05, T7+1.0)**1.3; c.save(); c.translate(0, dus); x = np.linspace(-60, W+60, 50); yk = 300+9*np.sin(x/170.)+5*np.sin(t*1.1); kagit(c, yol([(-60, H+80)]+list(zip(x, yk))+[(W+60, H+80)], True), KUM, 14, isik=(0, 300, 0, 1080, rgb('e2c08a'))); c.drawPath(yol(list(zip(x, yk-4))), kalem(KOPUK, 10)); r = np.random.default_rng(3); [c.drawCircle(r.uniform(0, W), r.uniform(340, 1070), r.uniform(1.5, 3.5), duz(rgb('c9a566'), .5)) for _ in range(90)]; [istiridye(c, xx, yy, aa, 26, .5, 4) for xx, yy, aa in ((250, 420, -1.2), (1700, 980, -2.), (1240, 1030, -1.))]
    gg = sm(t, T6, T6+1.); q = sm(t, tg-.1, tg+1.05); sx = 610+(FX-610)*q; sy = 870+(FY-870)*q; ss = 2.6+(FS-2.6)*q; c.save(); c.clipPath(yol([(-60, H+600)]+list(zip(x, yk))+[(W+60, H+600)], True), True); kiz_golge(c, sx, sy, ss, .30+.16*q, -.5*(1-q)); c.restore()
    cizim(c, FX, FY, FS, u)
    kon = konus(t, ts, b, 8.5); X, Y = 1560, 1000; ux, uy_ = cizim_uc(min(.999, max(0, u))) if 0 < u < 1 else (60, 40); tx, ty = FX+ux*FS, FY+uy_*FS; cz = sm(t, tc-.5, tc)*(1-sm(t, tc+(kel('H06', 'Dünyada')+1.2-tc), kel('H06', 'Dünyada')+1.7)); hx = max(70, min(136, (X-tx-90)/1.44)); hy = max(20, min(150, (ty-60-(Y-383*1.44))/1.44)); hx, hy = 60+(hx-60)*cz, 130+(hy-130)*cz
    insan(c, X, Y, 1.44, -1, t, **{**PRENS, **dict(ka=(20, 168), kb=(hx, hy), basa=.16*cz-.05*(1-cz), gov=.10*cz, gul=.4, kas=.4, agiz=kon, goz=1 if (t % 4.2) < 4.08 else 0, bak=.2)})
    if cz > .02:                                                                           # değnek elinin içinden geçer
        gv = .10*cz; cg, sg_ = math.cos(gv), math.sin(gv); nx_, ny_ = 4*cg+178*sg_, -205+4*sg_-178*cg; ox_, oy_ = 2*cg+152*sg_+2, -205+2*sg_-152*cg+4; dx_, dy_ = nx_+hx-ox_, ny_+hy-oy_; d_ = math.hypot(dx_, dy_); o_ = min(1, 137.5/d_); a_e = math.atan2(dy_, dx_); ex, ey = X-1.44*(ox_+dx_*o_+14*math.cos(a_e)), Y+1.44*(oy_+dy_*o_+14*math.sin(a_e)); L_ = max(1., math.hypot(tx-ex, ty-ey)); bx_, by_ = ex-(tx-ex)/L_*70, ey-(ty-ey)/L_*70; R_ = yol([(bx_, by_), (ex+(tx-ex)*cz, ey+(ty-ey)*cz)]); c.drawPath(R_, kalem(rgb('6b4a30'), 9)); c.drawPath(R_, kalem(rgb('8d6844'), 4)); kagit(c, egri([(ex-15, ey-13), (ex+12, ey-15), (ex+17, ey+4), (ex+6, ey+17), (ex-14, ey+13)], True), AK, 3)
    kiz(c, 330, 1000, 1.44, 1, t, basa=.14*sm(t, tc, tc+1)-.10*q, kb=(60-24*q, 104-20*q), ka=(36, 160), gul=.4-.9*q, kas=.3+.7*q, goz=1.+.1*q if (t % 3.4) < 3.28 else 0, bak=.2, h=8); c.restore()
# ---- iki yüz: karşı karşıya
def ikiyuz(c, t, uyanik=1., agiz=0., kbasa=0., gul=.0, kas=.5, x=0., gol=1., pg=.35, pb=0., ust=MERCAN, say=0., pbak=.2, kg=1., pag=0.):
    SA = tuple(kar(q, r, .85*say) for q, r in zip((ALTIN, BAL), (rgb('f6ecd0'), rgb('e2d5b8')))); ust = kar(ust, rgb('e4f0f1'), say); ME = kar(MERK, rgb('cfe2e6'), say)
    """Baştaki kareyle aynı kadraj. x: kenarlardan giriş (1 dışarıda)."""
    c.save(); c.translate(-900*x, 0); c.translate(600, 520+6*math.sin(t*1.2)); c.scale(3.1, 3.1); ka = kbasa; (c.saveLayerAlpha(None, int(255*kg*(1-.42*say))) if say > 0 or kg < 1 else None); sac(c, -24, -8, 2.35, 230, 13, t, 34, 26, col=SA, h=6); boyun(c, -6, 14, -14, 52, 7, w=22, omz=36); kagit(c, egri([(-62, 78, 's'), (-14, 62), (34, 76, 's'), (46, 190, 's'), (-80, 190, 's')], True, 1.), ust, 9); [kagit(c, yaprak(-46+22*i, 72, math.pi/2-.1*(i-2), 40, 15), kar(ust, ME, .2*(i % 2)), 4) for i in range(4)]; bas_yan(c, 0, 0, ka, 1., 1, h=8, sacr=SA, goz=1. if (t % 4.3) < 4.17 else 0, agiz=agiz, gul=gul, kas=kas, bak=.4); (c.restore() if say > 0 or kg < 1 else None); c.restore()
    c.save(); c.translate(900*x, 0); c.translate(1320, 545+6*math.sin(t*1.2+1)); c.scale(-3.1, 3.1); boyun(c, -6, 14, -14, 52, 7, w=25, omz=40); kagit(c, egri([(-72, 82, 's'), (-14, 64), (40, 80, 's'), (52, 190, 's'), (-90, 190, 's')], True, 1.), MAVI, 9); kagit(c, egri([(-34, 66, 's'), (-8, 78), (22, 68, 's'), (16, 104), (-6, 120, 's'), (-28, 98)], True, 1.), AK, 4); A = pb-.62*(1-uyanik); bas_yan(c, 0, 0, A, 1., 1, h=8, onsac=False, sacr=((38, 34, 44), (22, 20, 28)), kirpik=0, yanak=.3, goz=uyanik*(1. if (t % 3.7) < 3.57 else 0), gul=pg, kas=.3, bak=pbak, agiz=pag); c.save(); c.rotate(D2(A)); erkek_sac(c, ((38, 34, 44), (22, 20, 28)), 'kisa'); c.restore(); c.restore()
def kare_h7(c, t):
    T7 = T_h7(); a, b = Z['H07']; x = 1-sm(t, T7+.35, a+.25); g = sm(t, T7, T7+.5)
    (kare_h6 if t < T7+1.05 else gok_h67)(c, t)
    ag = sm(t, b+.35, b+.75)*(1-sm(t, b+1.75, b+2.1)); ikiyuz(c, t, 1., agiz=.75*ag, gul=.1-.8*sm(t, b+2., b+2.6), kas=.5+.5*ag, x=x, pg=.55, kbasa=-.05*ag+.10*sm(t, b+2.1, b+2.8)); dalga_kati(c, 985+170*(1-g), 15, 520, t+1, rgb('2f8089'), 28, 10)
from kisi import erkek_sac
from s_d3 import KUM
def kare_h(c, t):
    T4, T5, T7 = T_h4(), T_h5(), T_h7()
    if t < T4: kare_h1(c, t)
    elif t < T5:
        g = sm(t, T4, T4+.8)
        if g < 1: kare_h1(c, t, False); c.saveLayerAlpha(None, int(255*g)); kare_h4(c, t, disk=False); c.restore(); kare_h4(c, t, arka=False)
        else: kare_h4(c, t)
        k = sm(t, T5-.9, T5-.05)
        if k > 0: c.drawRect(skia.Rect.MakeWH(W, H), duz(rgb('10173a'), k)); parla(c, KAPX, 842, 330, rgb('ffcf7a'), .5*k); c.drawRect(skia.Rect.MakeLTRB(KAPX-262, 834, KAPX+262, 846), duz(rgb('ffe6a6')))
    elif t < T_h6()+3: 
        kare_h5(c, t); k = 1-sm(t, T5, T5+1.1)
        if k > 0: q = 1-k; c.drawRect(skia.Rect.MakeWH(W, H), duz(rgb('10173a'), k)); c.drawRect(skia.Rect.MakeLTRB(KAPX-262-500*q, 834-10*q, KAPX+262+300*q, 846-14*q), duz(kar(rgb('ffe6a6'), rgb('f4ecc8'), q), k)); parla(c, KAPX-100*q, 842, 330, rgb('ffcf7a'), .5*max(0, 1-2.2*q))
    else: kare_h7(c, t) if t > T7 else kare_h6(c, t)
