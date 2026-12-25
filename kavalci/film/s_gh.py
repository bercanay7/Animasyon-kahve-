"""G: fareler niye geldi. H: davulsuz sokak."""
from ortak import *; from ortak import _yol; import s_c
from s_d import R9, R9B, SAC9
G1T, G2T, G3T = B['G'], Z['G02'][0]-.4, Z['G03'][0]-.45
FR3 = ('8A8F98', 'A79A86', '6E7680')
def G1(t):
    """C'de düşen fareler geri tırmanır"""
    v = Vit(); u = t-G1T; kay = 14*u; v.koy(gokyuzu(33, 2300, 900, MOR, 1, 70), -kay*.4-100, 0); v.koy(yer_(6, 2600), -kay-90, 0); v.kur = 9
    for i in range(6): x = 70+i*372-kay; q = kemer(x-150, 760, 300, 664); v.cam(q, (ton(MOR, .8), VISNE)[i % 2], 11, i); bezekli(v, q, .42); inci(v, kemer(x-172, 762, 344, 696), 6)
    with v.yer(KX, KY-10, .92): kiz(v)
    for i in range(10):
        x, y = 470+i*146-(i % 2)*40-kay, 975-(i % 3)*48; a = t-(Z['G01'][0]+.35+i*.12); g = esnek(a/.5, 1.2) if a > 0 else 0; r = R_(i)
        if g < .97:
            with v.yer(x, y, .95): v.cam(egri(FARE_B.tolist(), True, .3), 'FFFFFF', 9, 1, oyna=0)
        if a > 0:
            with v.yer(x+r.uniform(-120, 160)*(1-g), y+300*(1-g), .95, (1-g)*r.uniform(-2, 2)): fare(v, t, FR3[i % 3], tohum=i, kos=.3+.5*(a > .6))
    return dict(v=v, kay=kay, odak=[(960, 900, 700, .4), sagdan(t)], E=1.1)
KS = [(500, KOBALT, GOK, 'bone', YAKUT, 1.2, 62), (800, ZUMRUT, YOSUN, 'ortu', AK, 1., 71), (1110, YAKUT, KEHRI, 'bone', MOR, 1.3, 83), (1410, TURKU, SARI, 'ortu', ACIK, 1.05, 95), (1700, MOR, VISNE, 'bone', ZUMRUT, 1.15, 57)]
def G2(t):
    """her suçlamada bir kese açılır; içinden altın değil, fare çıkar"""
    v = Vit(); u = t-G2T; kay = 12*(u-3); v.koy(gokyuzu(83, 2300, 1120, GECE, 1, 70, (GECE, KOBALT, ton(KOBALT, .8))), -kay*.4-100, 0); v.koy(yer_(8, 2600, 820, 1090), -kay-90, 0); v.kur = 9
    with v.yer(KX, KY-10, .92): kiz(v)
    an = [sz('G02', 'kendilerinde')+.1, sz('G02', 'cimrilik')-.1, sz('G02', 'cimrilik')+.5, sz('G02', 'akılsızlık')-.1, sz('G02', 'akılsızlık')+.45]
    for i, (x, r1, r2, bs, br, gn, th) in enumerate(KS):
        a = t-an[i]; b = yumusak(t, an[i]-.45, an[i]); xx = x-kay; ky = .50+.06*b
        with v.yer(xx, 985, 1.02): yetiskin(v, t, r1, r2, ('5A3418', 'E0B070', '2E2014', '7A4A26', 'C9C2B4')[i], ('bone', 'yok', 'bone', 'cicek', 'yok')[i], br, kas=.9*b, goz=(.10, .75*b), agiz='kapali', kol=(-.12, ky), genis=gn, tohum=th, egil=.03*b)
        kx, kz = xx+118+20*b, 985-250                                   # elindeki kese
        ag = esnek(ara_(t, an[i]-.1, an[i]+.25), 1.2) if a > -.1 else 0; v.cam(egri([(kx-30, kz-34), (kx-58, kz+24), (kx-44, kz+74), (kx, kz+88), (kx+44, kz+74), (kx+58, kz+24), (kx+30, kz-34)], True, .5), (KEHRI, KAHVE, 'B98A4A', KEHRI, KAHVE)[i], 9, 200+i); v.cam(egri([(kx-30-14*ag, kz-34-12*ag), (kx, kz-24), (kx+30+14*ag, kz-34-12*ag), (kx+24, kz-54-16*ag), (kx-24, kz-54-16*ag)], True, .4), YAKUT, 7, 210+i); v.cz(egri([(kx-26, kz+6), (kx-34, kz+52)]), 4); v.cz(egri([(kx+24, kz+6), (kx+30, kz+52)]), 4)
        if a > 0:
            q = min(1, a/.75); X_ = kx+10+a*(250+i*16); Y_ = kar(kz-50, 1000-(i % 2)*34, q*q)-150*math.sin(q*math.pi)
            if X_ < 2080:
                with v.yer(X_, Y_, kar(.35, .95, min(1, q*1.6)), 1.0*math.sin(q*math.pi)*(q < 1)): fare(v, t, FR3[i % 3], tohum=i, kos=1)
            for j in range(3):                                        # birkaç altın da düşer
                q2 = a-.05*j; 
                if q2 > 0 and kz-40+900*q2*q2-260*q2 < 1080: v.cam(elips(kx+(j-1)*46*q2*3, kz-40+900*q2*q2-260*q2, 15*abs(math.cos(q2*9+j))+2, 15), SARI, 5, 220+j)
    return dict(v=v, kay=kay, odak=[(1100, 560, 700, .35), sagdan(t)], E=1.12)
BX, BY, BS_ = 1080, 1012, 2.62
@bellek
def _yigin():
    """çocuk biçimli boşluğu dolduran fareler: yer, açı, boy, geliş sırası"""
    r = R_(21); P = []; q = COCUK_YOL
    for _ in range(5000):
        x, y = r.uniform(-100, 105), r.uniform(-345, -6)
        if q.contains(x, y) and all((x-a[0])**2+((y-a[1])*1.35)**2 > 34**2 for a in P): P.append((x, y))
    P.sort(key=lambda a: -a[1]+r.uniform(-60, 60)); return [(x, y, r.uniform(-.9, .9), r.uniform(.30, .40), i, r.random() < .5) for i, (x, y) in enumerate(P)]
N5 = NOTA['k5']
def G3(t):
    """göz alan tek bir boşluk; fareler gelip onu kapatır, ışık diner. Beş notada akıp giderler"""
    v = Vit(); u = t-G3T; kay = 5*(u-5); from s_ef import _duvar; v.koy(_duvar(9), -kay-60, -20); v.kur = 10; Y = _yigin(); n = len(Y); t0, t1 = Z['G03'][0]+1.5, sz('G03', 'neden', 1)+.3; cx = BX-kay
    with v.yer(KX, KY, .92): kiz(v)
    # ışıktan gözünü sakınan iki kasabalı
    gun_ = 1-ss(ara_(t, t0+.4, t1)) if t < N5[0] else ss(ara_(t, N5[0], N5[4]+.4))
    for x, sg, i in ((590, 1, 0), (1600, -1, 2)):
        with v.yer(x-kay, 1000, .80): yetiskin(v, t, KS[i][1], KS[i][2], '5A3418', ('bone', 'yok')[i > 0], KS[i][4], goz=(.8*sg*(1-gun_), .2), kirp=0, kol=(kar(.2, 1.5, gun_)*(sg > 0)-.2*(sg < 0), kar(-.2, -1.5, gun_)*(sg < 0)+.2*(sg > 0)), tohum=61+i*7, egil=-.05*sg*gun_, kas=.8*gun_) if False else yetiskin(v, t, KS[i][1], KS[i][2], '5A3418', ('bone', 'yok')[i > 0], KS[i][4], goz=(.8*sg*(1-.6*gun_), .3*gun_), kol=((kar(.25, 2.0, gun_), -.15) if sg > 0 else (.15, kar(-.25, -2.0, gun_))), tohum=61+i*7, egil=-.06*sg*gun_, kas=.8*gun_)
    with v.yer(cx, BY, BS_): v.cam(COCUK_YOL, 'FFFFFF', 7, 1, oyna=0)
    K_dis = []
    with v.yer(cx, BY, BS_):
        ek = 0
        with v.icinde(COCUK_YOL):
            for x, y, a, s, i, ay in Y:
                g = t0+(t1-t0)*(i/n)**.85; c = t-(N5[0]+.05+i/n*1.9)
                if t < g or c > 0: K_dis.append((x, y, a, s, i, ay, g, c)); continue
                q = esnek((t-g)/.3, 1.6); v.kur = 3.4
                with v.yer(x, y, s*max(.05, q)*1.18, a, -1 if ay else 1): fare(v, t, FR3[i % 3], tohum=i, kos=.06, kur=3.4/s*.5)
        v.kursun(COCUK_YOL, 7)
    v.kur = 8
    for x, y, a, s, i, ay, g, c in K_dis:
        X_, Y_ = cx+x*BS_, BY+y*BS_
        if c > 0:                                                      # sağa akış
            xx = X_+c*(520+i*9)+420*c*c; yy = min(1000-(i % 4)*34, Y_+900*c*c)
            if xx < 2100:
                with v.yer(xx, yy, .92): fare(v, t, FR3[i % 3], tohum=i, kos=1)
        elif g-t < .85:                                                # koşup zıplar
            q = 1-(g-t)/.85; yon = -1 if i % 2 else 1; gx = X_-yon*1100; xx = kar(gx, X_, ss(q)); yy = kar(1000-(i % 3)*30, Y_, ss(max(0, q-.45)/.55)); 
            with v.yer(xx, yy, .92, 0, yon): fare(v, t, FR3[i % 3], tohum=i, kos=1)
    dl = ara_(t, t0, t1) if t < N5[0] else 1-ara_(t, N5[0], N5[4]); X, YY_ = izgara(); 
    pa = yumusak(t, Z['G04'][0], Z['G04'][0]+.8)*(1-yumusak(t, N5[0]-.1, N5[0]+.4)); su = 1-.6*pa*(1-np.exp(-(((X-cx)/330)**2+((YY_-560)/470)**2)))
    return dict(v=v, kay=kay, odak=[(cx, 560, 420, 1.5*(1-dl)**1.2+.22), sagdan(t, 1.3)], hale=.15+.35*(1-dl), sus=su.astype(f32), E=1.02)
# ---- H
H1T, H2T, H3T = B['H'], Z['H02'][0]-.45, Z['H03'][0]-.45
def H1(t):
    """sokağa giren her şey rengini eşikte bırakır"""
    v = Vit(); u = t-H1T; es = kar(1500, -260, ss(ara_(t, H1T+1.6, Z['H01'][1]+.3)*.96)); kay = 40*u
    v.koy(gokyuzu(4, 2600, 780), -kay*.4-60, 0); v.koy(sokak(0, 3600, 742), -kay*.9-60, 0); v.koy(yer_(5, 3600), -kay-60, 0)
    with v.icinde(cok([(es, -10), (1960, -10), (1960, 1100), (es-90, 1100)])): v.koy(gokyuzu(5, 2600, 780, 'C9D0CC', 1, 100, ('D4DAD2', 'C3CBC6', 'DDE2DA', 'B7C2C4')), -kay*.4-60, 0); v.koy(sokak(0, 3600, 742, .93), -kay*.9-60, 0); v.koy(yer_(5, 3600, 735, 1090, .9), -kay-60, 0)
    v.kur = 8
    with v.yer(KX, KY-40, .92): kiz(v)
    K = [(-140+i*300, 880+(i % 3)*56, i) for i in range(9)]
    for x0, y, i in sorted(K, key=lambda q: q[1]):
        x = x0+u*150-150; bz = 1-yumusak(x, es-60, es+60) if es > -200 else 0.; g = lambda h: karis('CDD3CB', h, bz)
        if not -200 < x < 2120: continue
        with v.yer(x, y+60, .74): yetiskin(v, t, g((KOBALT, YAKUT, ZUMRUT, KEHRI, MOR)[i % 5]), g((GOK, SARI, YOSUN, YAKUT, VISNE)[i % 5]), g(('5A3418', 'E0B070', '2E2014')[i % 3]), ('bone', 'ortu', 'cicek')[i % 3], g((YAKUT, AK, KOBALT)[i % 3]) if i % 3 != 2 else ('renksiz' if bz < .5 else 'x'), kol=(.4*math.sin(u*6+i), -.4*math.sin(u*6+i)), yuru=u*6+i, ten=karis('D9DDD3', TEN, bz), tohum=61+i, km=g(SARI), ay=karis('8E968E', KAHVE, bz))
    ren = ara_(es, 1500, -260); s_ = yumusak(t, Z['H01'][0]+1.5, Z['H01'][1]); return dict(v=v, kay=kay, kenar_renk=round(s_*.9, 1), odak=[(1000, 500, 700, .3*(1-ren)), sagdan(t)], E=1.12)
def _calgi(v, tur, t, el_=1.):
    if tur == 'davul':
        v.cam(egri([(-20, -330), (100, -350), (190, -300), (190, -200), (100, -150), (-20, -170)], True), 'B9C0B8', 9, 5); v.cam(elips(4, -250, 40, 82), 'DDE2D8', 9, 6); [v.cz(egri([(40+j*42, -338), (62+j*42, -160)]), 5, a=150) for j in range(4)]
def H2(t):
    """gelin alayı sessizce geçer"""
    v = Vit(); u = t-H2T; bitis = AN['susson']; kay = 18*u; v.koy(gokyuzu(5, 2900, 780, 'C9D0CC', 1, 100, ('D4DAD2', 'C3CBC6', 'DDE2DA', 'B7C2C4')), -kay*.4-60, 0); v.koy(sokak(0, 3600, 742, .93), -kay*.9-260, 0); v.koy(yer_(5, 3600, 735, 1090, .9), -kay-260, 0); v.kur = 8.5; G = 'CDD3CB'; T_ = 'D9DDD3'; ad = u*4.2; X0 = -1240+u*150
    with v.yer(KX, KY-40, .92): kiz(v)
    sir = [(0, 'cocuk'), (190, 'es'), (430, 'es2'), (720, 'gelin'), (960, 'damat'), (1240, 'davul'), (1490, 'zurna')]
    for dx, ne in sir:
        x = X0+dx; 
        if not -260 < x < 2200: continue
        a = ad+dx*.01; y = 990+(dx % 3)*14
        with v.yer(x, y, .80):
            if ne == 'gelin':
                yetiskin(v, t, 'F2F4EC', 'E4E9E0', 'C4C9BF', 'cicek', 'renksiz', goz=(.3, .4), kol=(.22, -.1), yuru=a, ten=T_, km='D3D8CE', ay='8E968E', tohum=61, genis=1.05); v.cam(egri([(-58, -668), (-104, -560), (-150, -380), (-220, -190), (-350, -14), (-150, -6), (-104, -240), (-70, -430), (-44, -560)], True, .5), 'EEF1EA', 8, 3, oyna=.05)
                for j in range(5): v.cam(elips(70+(j % 3)*20-20, -330-(j//3)*22, 13), 'E4E9E0', 5, 20+j)
            elif ne == 'davul':
                yetiskin(v, t, 'BFC6BD', 'AEB6AD', 'A2A89F', 'bone', 'B4BBB2', goz=(.4, .2), kol=(.3, .5), yuru=a, ten=T_, km='D3D8CE', ay='8E968E', tohum=64); _calgi(v, 'davul', t); h = 9*math.sin(ad*.9); v.cam(uzuv([(-40, -470), (10, -440+h), (52, -420+h)], [44, 36, 28], 6), 'BFC6BD', 8, 11); el(v, 60, -412+h, .55, .9, T_, 7, tohum=8)
            elif ne == 'zurna':
                yetiskin(v, t, 'C6CDC4', 'B2BAB1', 'A9AFA6', 'bone', 'C9CFC6', goz=(.4, .3), kol=(-.1, .1), yuru=a, ten=T_, km='D3D8CE', ay='8E968E', tohum=67); v.cam(uzuv([(96, -290), (104, -190), (112, -90)], [16, 24, 58], 6), 'E8ECE4', 7, 4)
            elif ne == 'cocuk':
                with v.yer(0, 0, 1.12): cocuk(v, t, 'BFC6BD', 'B2BAB1', 'A9AFA6', kol=(.1, -.1), bacak=(.3*math.sin(a*1.3), -.3*math.sin(a*1.3)), gulus='kapali', tohum=5, ten=T_, soluk=True)
            else: yetiskin(v, t, G if ne != 'damat' else 'AEB6AD', 'BAC1B8', ('B4B0A4', 'A2A89F')[ne == 'es'], {'es': 'ortu', 'es2': 'bone', 'damat': 'bone'}[ne], 'DDE2D8', goz=(.35, .3), kol=(.15, -.15), yuru=a, ten=T_, km='D3D8CE', ay='8E968E', tohum={'es': 71, 'es2': 58, 'damat': 77}[ne])
    return dict(v=v, kay=kay, kenar_renk=.9, odak=[(960, 480, 800, .2)], E=1.02, renk=(.94, .98, 1.), bulut=.12)
def H3(t):
    """geçen yıllar cama tek tek kazınır; gün batar"""
    v = Vit(); u = t-H3T; kay = 18*(H3T-H2T)+10*u; v.koy(gokyuzu(5, 2900, 780, 'C9D0CC', 1, 100, ('D4DAD2', 'C3CBC6', 'DDE2DA', 'B7C2C4')), -kay*.4-60, 0); v.koy(sokak(0, 3600, 742, .93), -kay*.9-260, 0); v.koy(yer_(5, 3600, 735, 1090, .9), -kay-260, 0); v.kur = 8.5
    with v.yer(KX, KY-40, .92): kiz(v)
    on, yz = sz('H03', 'on')-.9, sz('H03', 'yüz')-.9; T = list(np.linspace(on-.9, on+.7, 9))+list(on+.7+(yz+1.3-on-.7)*np.linspace(0, 1, 91)[1:]**.8); T = [on-1.2]+T; k = yumusak(t, on-1.3, on-.7); v.C.drawRect(skia.Rect(0, 0, W, 760), skia.Paint(Color=R('10141C', int(150*k)))); N = sum(t >= a for a in T[:100])
    for i, a in enumerate(T[:100]):
        if t < a: break
        g, j = divmod(i, 5); sy, st = divmod(g, 7); x0, y0 = 330+st*216, 118+sy*196; r = R_(i); q = min(1, (t-a)/.14)
        P_ = [(x0+j*32+r.uniform(-4, 4), y0+r.uniform(-6, 6)), (x0+j*32+r.uniform(-7, 7), y0+138+r.uniform(-8, 8))] if j < 4 else [(x0-24, y0+112), (x0+126, y0+24)]
        p1 = (P_[0][0]+(P_[1][0]-P_[0][0])*q, P_[0][1]+(P_[1][1]-P_[0][1])*q); [v.C.drawLine(*P_[0], *p1, skia.Paint(AntiAlias=True, StrokeWidth=w_, StrokeCap=skia.Paint.kRound_Cap, Color=R(h))) for w_, h in ((17, '0A0D12'), (9, 'FFF6DC'))]
    gb = yumusak(t, yz-.5, yz+1.6)
    if N:
        s_ = 'ON YIL' if N >= 10 and t < yz-.55 else 'YÜZ YIL' if t > yz+.5 else ''; al = yumusak(t, on+.55, on+.9)*(1-yumusak(t, yz-.8, yz-.55)) if t < yz else yumusak(t, yz+.5, yz+.9)
        if s_: q_, w_ = _yol(s_, 190, 'cz'); p_ = skia.Path(q_); p_.offset(1080-w_/2, 600 if s_[0] == 'O' else 610); [v.C.drawPath(p_, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=36, StrokeJoin=skia.Paint.kRound_Join, Color=R('0A0D12', int(255*al)))), v.C.drawPath(p_, skia.Paint(AntiAlias=True, Color=R('FFD98A', int(255*al))))]
    return dict(v=v, kay=kay, kenar_renk=.9, odak=[(1040, 420, 600, .15)], E=1.02+.1*gb, renk=tuple(kar(a, b, gb) for a, b in zip((.94, .98, 1.), (1., .80, .58))), bulut=.12)
