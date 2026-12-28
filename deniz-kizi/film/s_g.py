"""G: vedasız yükseliş, merdiven, iki bacak, sorunun karşısında susan kız."""
from kara import *; from kara import _d, _pen; from saat import Z, kel; from s_c import ABLA; from s_d3 import _ust; import s_f; from s_f import konus
a_ = lambda i: Z[i][0]; b_ = lambda i: Z[i][1]
def T_g1(): return a_('G01')-1.55
def t_cik(): return kel('G01', 'yukarı')-.35
def T_g2(): return a_('G02')-1.35
def T_g3(): return a_('G03')-1.75
CIC = [LILA, TURK, rgb('5c8fc4'), SEFT, LIM]
def buket(c, x, y, s, n, t, a=0.):
    for i in range(int(n)): b = a+(i-(n-1)/2.)*.34; X, Y = x+math.sin(b)*62*s, y-math.cos(b)*62*s; k = skia.Path(); k.moveTo(x, y+16*s); k.quadTo(x+math.sin(b)*20*s, y-20*s, X, Y); c.drawPath(k, kalem(rgb('3f7a58'), 4*s)); cicek(c, X, Y, 26*s, i+.1*math.sin(t+i), CIC[i], KREM, 6, 5)
def kare_g1(c, t):
    T0 = T_g1(); tr = t_cik(); T2 = T_g2(); up = max(0., t-tr); E = 1150*sm(up, .1, 2.6)*(1+.5*up/2.6); zemin(c, kar(rgb('0f2f3d'), rgb('2b5a78'), sm(up, .6, 2.6)), ('r', 960, 200, 1200, kar(rgb('1b4d5c'), rgb('4f86a0'), sm(up, .6, 2.6))))
    c.save(); c.translate(0, E); kagit(c, yol([(-60, 130), (W+60, 130), (W+60, 900), (-60, 900)], True), rgb('4b3a63'), 12)
    KX = [230+365*i for i in range(5)]; XG = lambda q: -240+(1900+240)*q; gx = XG(ln(t, T0+.1, tr+.2)) if t < tr else XG(ln(t, T0+.1, tr+.2)); P = [T0+.1+(tr+.1-T0)*(x-60+240)/2140. for x in KX]
    for i, x in enumerate(KX):
        p = _pen(x, 660, 292, 520); kagit(c, p, rgb('8d6f8f'), 9); p = _pen(x, 660, 250, 478); kagit(c, p, rgb('12303f'), 1); c.save(); c.clipPath(p, True); parla(c, x, 380, 240, rgb('5f9aa8'), .35); kiz_on(c, x, 520+5*math.sin(t*1.1+i), 1.28, t*.4+i, sacr=ABLA[i][0], ust=ABLA[i][1], kolA=(-34, 120), kolB=(34, 120), sacL=200, basa=(.34, -.30, .26, -.34, .30)[i], goz=0, gul=.35, yanak=.4); c.restore(); golge(c, p, 0)
        kagit(c, _d(x-140, 652, x+140, 716, 8), rgb('6d4f6e'), 10)
        for j in range(5):
            if j == 2 and t > P[i]: continue
            cicek(c, x-104+52*j, 640-14*(j % 2)+3*math.sin(t+j+i), 30, j+i, CIC[i], KREM, 6, 6)
    c.restore()
    for k in range(5):                                                                     # yapraklar alttan kapanır
        a = tr+.45+.42*k; u = ln(t, a, a+1.0)
        if u > 0: su_kati(c, 1240-(1240-820+150*k)*(1-(1-u)**2), 46, 60+k, kar(rgb('123f4c'), rgb('46a39f'), k/5.), 24, t*2, sal=2.)
    n = sum(t > p+.30 for p in P); q = sm(t, tr-.1, tr+.6); x = gx+(960-gx)*sm(t, tr-.2, tr+1.4); y = 868+12*math.sin(t*1.6)-430*q-60*sm(up, 1.6, 2.6); a0 = 2.75*(1-q)+1.62*q
    denizkizi(c, x, y, 1.25, 1, t, a0=a0, kiv=(0, .05, .1), vur=.18+.12*q, hiz=4+4*q, basa=-.30-.12*q, ka=(80, -30), kb=(92, -58-30*q), sac_=dict(L=250, n=11, a0=2.8-.9*q), gul=-.25, kas=.5, bak=.2, h=8)
    bx, by = x+1.25*(92+12), y+1.25*(-58-30*q)-8; buket(c, bx, by, 1.25, n, t, .25)
    for i, p in enumerate(P):
        u = ln(t, p, p+.30)
        if 0 < u < 1: cicek(c, KX[i]+(bx-KX[i])*u, 640+(by-60-640)*u-40*math.sin(math.pi*u), 34, i+u*3, CIC[i], KREM, 6, 9)
    kabarciklar(c, t, 12, 5, 0, W, 60+200*q)
# ---- merdiven
def gok_erken(c, t, g=0.):
    zemin(c, kar(rgb('27305a'), rgb('8fc6d2'), g), (0, 0, 0, 640, kar(rgb('a8788f'), rgb('fde7c4'), g))); (yildizlar(c, t, 34, 6, 300, .7*(1-g)) if g < 1 else None)
def _yarim(o, z, us, ac, ayak_=0.):
    """Kuyruğun bir yarısı: us'tan uca kadar ayrılmış. ac: açılma, ayak_: bacağa dönüş."""
    u = np.linspace(.20, .985, 44); X = np.interp(u, o.u, o.X); Y = np.interp(u, o.u, o.Y); wd = np.interp(u, o.u, o.w)*.5; ig = np.interp(u, [.20, .32, .55, .72, .86, .985], [21, 20, 15.5, 14.5, 11, 9]); g = np.clip((u-us)/.16, 0, 1); g = g*g*(3-2*g); bos = g*(3+9*ac+(u-us)*46*ac)
    dw = wd*(1-ayak_)+(ig*1.0)*ayak_; ic = bos*(1-ayak_)+(6+14*(u-.2))*ayak_*np.minimum(1, g*2+0) if ayak_ > 0 else bos; dis = ic+dw if ayak_ > 0 else wd+bos*.75; ic = np.where(u > us, ic, 0); dis = np.where(u > us, dis, wd)
    return np.stack([X+z*ic, Y], 1), np.stack([X+z*dis, Y], 1)
def ikiye(c, x, y, s, t, us, ac, ay, **k):
    """Önden kız; kuyruğu uçtan us'a kadar yarık. ay=1: iki bacak."""
    o = Omurga(0, 0, 1., math.pi/2, (0, 0, 0), .05*(1-ay), t, 2.2, 400); c.save(); c.translate(x, y); c.scale(s, s)
    for z in (-1, 1):
        A, B = _yarim(o, z, us, ac, ay); p = yol(list(A)+list(B[::-1]), True)
        fx, fy = (A[-1]+B[-1])/2
        if ay < 1: c.save(); c.translate(fx, fy-6); c.rotate(-z*(32-14*ay)); c.scale((1-ay*.8), 1-ay*.7); kagit(c, egri([(-12, -8, 's'), (12, -8), (30, 40), (34, 90), (12, 128, 's'), (4, 92), (-8, 118, 's'), (-22, 60)], True), AK, 5, 1-ay**4); c.restore()
        if ay > .3: c.save(); c.translate(fx, fy); c.scale(z, 1); kagit(c, egri([(-10, -16, 's'), (9, -16), (14, 6), (19, 20*ay), (8, 26*ay, 's'), (-9, 21*ay), (-12, 6)], True), AK, 4, sm(ay, .3, .6)); [c.drawPath(yol([(q_, 17*ay), (q_+.6, 23*ay)]), kalem(rgb('9d8f86'), 1.2, .8*sm(ay, .6, 1))) for q_ in (-3, 3, 9)]; c.restore()
        kagit(c, p, AK, 5)
        if ay < 1:                                                                         # pullar bacakla birlikte silinir
            for i in range(9): j = 6+4*i; X0, Y0 = A[j]; X1, Y1 = B[j]; [c.drawPath(yaprak(X0+(X1-X0)*q_-5, Y0, math.pi/2-.5, 11, 3), duz(rgb('9fb0b4'), .7*(1-ay))) for q_ in (.25, .72)]
    c.restore()
def kare_g2(c, t):
    T2 = T_g2(); a, b = Z['G02']; ti = kel('G02', 'iksiri')-.5; tk = kel('G02', 'İçinden')-.1; ty = tk+1.55; tb = b+.35; v = sm(t, T2, T2+1.15); g = .10*sm(t, a, b+2)
    zz = 1+.50*sm(t, a+.4, ti+.8)-.12*sm(t, tb, tb+1.2); yy = 540-10*sm(t, a+.4, ti+.8)+78*sm(t, tk-.7, tk+.3)-24*sm(t, tb-.3, tb+.9); c.save(); c.translate(0, 560*(1-v)); kam(c, 960, yy, zz); gok_erken(c, t, g); bulut(c, 300+5*t % 400, 170, .9, rgb('8d6f8f'), 8, 4); bulut(c, 1560, 120, .7, rgb('8d6f8f'), 8, 7); konak(c, 372, .30+.3*g, s=.92); merdiven(c, isik=.42+.3*g)
    ot = sm(t, T2+.95, a+1.1); X = 960-300*(1-ot); Y = 416+700*(1-ot)+3*math.sin(t*1.4)*(1-ot); us = 1-.72*ln(t, tk+.40, tk+1.45) if t > tk else 1.; ac = sm(t, tk+.2, ty+.4); ay = sm(t, ty, ty+.9); s = 1.32
    acI = sm(t, tk, tk+.2)*(1-sm(t, tb, tb+.6)); by = sm(t, tb, tb+.9); ic = sm(t, ti, ti+.6)*(1-sm(t, tk-.35, tk)); ti2 = sm(t, a+.9, a+1.3)
    TO = a+1.1; kd = max(.05, math.sin(math.pi/2*min(1., abs(t-TO)/.14))); ot_ = sm(t, TO+.05, TO+.85)*(1-sm(t, tk-.30, tk+.08)); Y += 96*ot_; c.save(); c.translate(X, 0); c.scale(kd, 1); c.translate(-X, 0)
    if ot < 1: denizkizi(c, X, Y, 1.32, 1, t, a0=1.9-.25*ot, vur=.2, hiz=5, basa=-.2, ka=(60, 40), kb=(74, 20), sac_=dict(L=240, n=11, a0=2.3), gul=-.1, kas=.4, h=8)
    else:
        if t < tk+.08: kiz_on(c, X, Y, s, t, sal=1.12*ot_, kolA=(-46-14*ot_, 104-10*ot_), kolB=(52-4*ic, 78-94*ic), sacL=250, basa=-.04, goz=1 if ic < .4 else 0, bak=(0, .5*(1-ic)-.3), gul=-.2, kas=.5, h=7)
        else:
            tit = 3*math.sin(t*52)*acI*(1-sm(t, tk+.5, tk+1.6)); ikiye(c, X+tit, Y+6*by, s, t, us, ac, ay); c.save(); c.translate(X+tit, Y+6*by); c.scale(s, s); o = Omurga(0, 0, 1., math.pi/2, (0, 0, 0), .05, t, 2.2, 400); sac_on(c, 0, -38, 1., 250+40*by, t*(1-.8*by), (ALTIN, BAL), 1., 3)
            for q_, z in (((-46-10*acI, 104-20*acI+30*by), -1), ((52+8*acI, 86-10*acI+46*by), 1)): kol(c, z*24, 34, *q_, yon=z, h=5)
            boyun(c, 0, -10, 0, 16, 7); ustluk(c, o, MERCAN, h=5); ek = 1+1.75*sm(t, tk+.02, tk+.62); [[kagit(c, yaprak((i-3)*15+7*(j % 2), 88+30*j*(ek-1), math.pi/2+(3-i)*.075, 66*(1+.45*(ek-1))-5*abs(i-3), 14+3*(ek-1)), kar(MERCAN, MERK, .25*((i+j) % 2)), 4) for i in range(7)] for j in range(2 if ek > 1.1 else 0, -1, -1)]; bas_on(c, 0, -38+7*by, .42*by, h=7, t=t, goz=1.35*acI+(1-acI)*(1-by), agiz=.75*acI*(1-by), gul=-.4, kas=1.2*acI, bak=(0, -.2)); c.restore()
    c.restore()
    if t > ti-.9 and ot >= 1 and t < tk+1.2: q = max(0., t-tk+.05); sise(c, X+s*(56-34*ic)+36*ic+60*q, Y+s*(70-92*ic)+900*q*q, -1.7*ic+4*q, 1.05, dolu=1-sm(t, ti+.6, tk-.3))
    if t > tk:                                                                              # kılıç: sahneyi köşeden köşeye geçen tek ışık
        q = sm(t, tk, tk+.24); q0 = sm(t, tk+.16, tk+.52); w = 1-sm(t, tk+.42, tk+.9); A, B = (X-900, Y-430), (X+900, Y+640); P_ = lambda r: (A[0]+(B[0]-A[0])*r, A[1]+(B[1]-A[1])*r); nx_, ny_ = -.511, .860
        if q > q0: (x0_, y0_), (x1_, y1_) = P_(q0), P_(q); mx_, my_ = (x0_+x1_)/2, (y0_+y1_)/2; [c.drawPath(egri([(x0_, y0_, 's'), (mx_+nx_*g_, my_+ny_*g_), (x1_, y1_, 's'), (mx_-nx_*g_, my_-ny_*g_)], True), duz(k_, a_g*w)) for g_, k_, a_g in ((13, rgb('ffd98a'), .75), (5, (255, 250, 236), 1.))]; parla(c, x1_, y1_, 150, rgb('fff0c4'), .8*w)
        parla(c, X, Y+s*150, 330, rgb('fff0c4'), .55*sm(t, tk+.05, tk+.2)*(1-sm(t, tk+.3, tk+1.3)))
        for i_ in range(8):                                                                  # istiridyeler dökülür
            d_ = t-tk-.08-.035*i_; x_, y_, a_i = isyeri(Omurga(0, 0, 1., math.pi/2, (0, 0, 0), .05, t, 2.2, 400), i_); e_ = max(0, d_); yn_ = 1 if x_ > 0 else -1; (istiridye(c, X+s*x_+yn_*150*e_, Y+s*y_-160*e_+1250*e_*e_, a_i+yn_*4*e_, 31*s, .15, 7) if e_ < 1.1 else None)
    dalga_kati(c, 985, 9, 420, t*.9, rgb('2c4a78'), 18, 9); dalga_kati(c, 1040, 10, 470, -t*.8+1, rgb('233d68'), 22, 9); c.restore()
def kare_g2w(c, t):
    """Su yüzeyinin geçişi: alttan yukarı değil, üstten aşağı iner."""
    T2 = T_g2(); v = sm(t, T2, T2+1.15)
    if v <= 0: return kare_g1(c, t)
    kare_g2(c, t)
    if v < 1: e = -140+1330*v; c.save(); p = _ust(e, t); golge(c, p, 26); c.clipPath(p, True); c.translate(0, 420*v); kare_g1(c, t); c.restore(); c.drawPath(_ust(e, t, 0), kalem(KOPUK, 12))
# ---- "Sen kimsin?"
def sarili(c, x, y, s, t, kalk=0., basa=0., kb=None, **k):
    """Prensin pelerinine sarılı, basamakta oturan kız. (x,y) boyun."""
    c.save(); c.translate(x, y); c.scale(s, s); sac(c, -16+30*math.sin(basa), -46, 2.15, 232, 12, t, 34, 24, col=(ALTIN, BAL), h=4)
    for i, ax in enumerate((186, 214)): ayak(c, ax, 236-6*i, .95, 1, 4)
    P = [(-10, 4, 's'), (14, 6), (38, 34), (56, 80), (120, 116), (196, 138), (222, 214, 's'), (120, 226), (-20, 232), (-66, 222, 's'), (-58, 120), (-42, 40)]; boyun(c, 2+30*math.sin(basa), -24, 2, 10, 5); kagit(c, egri(P, True, 1.), MAVI, 8); [c.drawPath(yol(q_), kalem(kar(MAVI, (16, 22, 48), .45), 2.6, .8)) for q_ in ([(8, 30), (30, 110), (60, 206)], [(-24, 50), (-18, 130), (-26, 214)], [(50, 100), (110, 140), (150, 212)])]; kagit(c, egri([(-34, 22, 's'), (4, 2), (34, 20), (26, 40), (0, 30), (-26, 44)], True), kar(MAVI, KREM, .25), 4); kagit(c, skia.Path().addCircle(18, 32, 7), ALTIN, 3)
    bas_yan(c, 9+30*math.sin(basa), -38+10*abs(basa), basa, 1., 1, h=6, **k)
    if kb: kol(c, 14, 44, *kb, yon=1, u=70, l=66, h=6, kolluk=(MAVI, .55, .5))
    c.restore()
def t_ag(): return b_('G03')+.45
def t_adim(): return b_('G04')+1.75
def kare_g3(c, t):
    T3 = T_g3(); a, b = Z['G03']; a4, b4 = Z['G04']; ts = kel('G03', '"Sen')-.1; tg = t_ag(); tu = b4+.15; uy = sm(t, a+.1, a+.7); tad = t_adim(); ka_ = sm(t, tu+.5, tu+1.4)
    CX, CY, CZ = ara(t, [(T3, (960, 540, 1.)), (tg-.4, (960, 540, 1.05)), (tg+1.0, (760, 470, 1.42)), (tu-.2, (780, 480, 1.46)), (tu+1.0, (960, 560, 1.06)), (tad-.2, (960, 580, 1.10)), (tad+.9, (1000, 800, 1.9))])
    c.save(); kam(c, CX, CY, CZ, .6); gok_erken(c, t, 1.); bulut(c, 760+6*(t-T3), 150, .9, rgb('fdf3df'), 8, 3); bulut(c, 1560+5*(t-T3), 210, .7, rgb('fdf3df'), 8, 6); dalga_kati(c, 610, 8, 360, t*.8, rgb('7fc3bf'), 12, 8); c.restore()
    c.save(); kam(c, CX, CY, CZ); 
    for k in range(4, -1, -1):                                                             # yandan basamaklar: sağa doğru yükselir
        y = 912-92*k; x0 = -80+310*k; kagit(c, yol([(x0, y+26), (W+140, y+26), (W+140, H+200), (x0, H+200)], True), kar(MER2, (90, 90, 120), .05*k), 10); kagit(c, yol([(x0-16, y), (W+140, y), (W+140, y+30), (x0-16, y+30)], True), MER, 6)
    dv = 1 if (t % 3.7) < 3.58 else 0; eg = sm(t, a-.3, a+.6); uz = sm(t, tu-.2, tu+.5)
    # prens: üst basamakta, eğilmiş
    px, py = 1420, 820; insan(c, px+10*ka_, py, 1.42, -1, t+2, **{**PRENS, **dict(gov=.26*eg*(1-.7*ka_), basa=.10*eg, kb=(86+30*uz, 128-8*uz-50*ka_), ka=(20, 170), agiz=konus(t, ts, b, 9), gul=.55, kas=.5, bak=.1, ay=((-26, 0), (22, 0)), goz=1 if (t % 4.4) < 4.28 else 0)})
    # kız
    ag = sm(t, tg+.5, tg+.9)*(1-sm(t, tg+2.0, tg+2.35))+.8*sm(t, a4+.1, a4+.3)*(1-sm(t, a4+.8, a4+1.1))
    KX, KY = 600, 640; TK = next(q_ for q_ in np.arange(tu+.5, tu+1.4, .005) if sm(q_, tu+.5, tu+1.4) >= .02); xd = KX+50; kd = max(.05, math.sin(math.pi/2*min(1., abs(t-TK)/.14))); c.save(); c.translate(xd, 0); c.scale(kd, 1); c.translate(-xd, 0)
    if ka_ < .02: sarili(c, KX, KY, 1.42, t, basa=.34*(1-uy)-.20*uy-.04*ag+.16*sm(t, b4-.2, b4+.2)*(1-uz), kb=None if uz <= 0 else (60+66*uz, 60-46*uz), goz=uy*dv*(1+.08*ag), agiz=ag, gul=.1-.7*sm(t, tg+2.1, tg+2.6)+.5*uz, kas=.5+.4*ag, bak=.3)
    else:                                                                                  # kalkar, ilk adım
        q = ka_; ad = sm(t, tad-.45, tad); hop = math.sin(math.pi*ad)*20; X = KX+86+150*ad; Y = 912; kiz(c, X, Y+150*(1-q), 1.42, 1, t, etr=MAVI, ust=MAVI, en=150, boy=170, ay=((-20, 0), (22+40*math.sin(math.pi*ad), -hop)), sal=.05*math.sin(t*2), kb=(118-20*ad, 34+20*ad), ka=(30, 150), basa=-.10+.28*sm(t, tad, tad+.12)*(1-sm(t, tad+.9, tad+1.3)), gul=.4-1.3*sm(t, tad, tad+.12), kas=.4+.6*sm(t, tad, tad+.12), goz=dv*(1+.2*sm(t, tad, tad+.12)), bak=.3); kesik(c, X+44, 926, 118, -.03, sm(t, tad+.02, tad+.4)); (parla(c, X+44, 926, 130, MERCAN, .5*sm(t, tad, tad+.3)) if t > tad else None)
    c.restore()
    if t > tg+.6:                                                                           # şeridin yeri: boş
        u = sm(t, tg+.7, tg+1.7); o = sm(t, tg+.7, tg+1.)*(1-sm(t, tg+2.3, tg+2.9)); n = 60; q = np.linspace(0, u, n); x = KX+1.42*56+420*q; y = KY-1.42*24-46*np.sin(q*5.2)-30*q+10*np.sin(q*9-t*2); bosluk(c, np.stack([x, y], 1), o, 34)
    dalga_kati(c, 1010, 9, 420, t*.9, rgb('4aa0a4'), 18, 9); c.restore()
from kisi import Omurga, ustluk, sac_on, bas_on, yuzgec
