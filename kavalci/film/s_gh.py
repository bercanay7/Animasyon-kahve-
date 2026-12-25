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
    """her suçlamada göğüsten fare biçimli bir parça çıkar"""
    v = Vit(); u = t-G2T; kay = 12*(u-3); v.koy(gokyuzu(83, 2300, 800, GECE, 1, 70, (GECE, KOBALT, ton(KOBALT, .8))), -kay*.4-100, 0); v.koy(sokak(2, 3000), -kay*.9-120, 0); v.koy(yer_(8, 2600), -kay-90, 0); v.kur = 9
    with v.yer(KX, KY-40, .92): kiz(v)
    an = [sz('G02', 'kendilerinde')+.1, sz('G02', 'cimrilik')-.1, sz('G02', 'cimrilik')+.5, sz('G02', 'akılsızlık')-.1, sz('G02', 'akılsızlık')+.45]
    for i, (x, r1, r2, bs, br, gn, th) in enumerate(KS):
        a = t-an[i]; b = yumusak(t, an[i]-.35, an[i]); xx = x-kay; vur = -math.sin(min(1, max(0, a/.35+1)*.5)*math.pi)*.0
        with v.yer(xx, 965, .86): yetiskin(v, t, r1, r2, ('5A3418', 'E0B070', '2E2014', '7A4A26', 'C9C2B4')[i], bs, br, kas=.9*b, goz=(.0, .55*b), agiz='kapali', kol=(-.25-.5*b*(i % 2 == 0), .3+.35*b), genis=gn, tohum=th, egil=.03*b)
        gx, gy = xx+4, 965-.86*420
        if a > 0:
            with v.yer(gx, gy, .62): v.cam(egri(FARE_B.tolist(), True, .3), 'FFFFFF', 13, 1, oyna=0)
            q = ss(min(1, a/1.0)); X_ = gx+a*(210+i*12)+0*q; Y_ = gy-190*math.sin(min(1, a/.9)*math.pi)*(a < .9)+(kar(gy, 985-(i % 2)*40, min(1, a/.9))-gy); 
            if X_ < 2050:
                with v.yer(X_, Y_, kar(.62, .9, min(1, a/.9)), .5*math.sin(min(1, a/.9)*math.pi*2)): fare(v, t, FR3[i % 3], tohum=i, kos=1)
    return dict(v=v, kay=kay, odak=[(1100, 600, 700, .3), sagdan(t)], E=1.1)
BS = [(470, 520, 1.), (720, 500, 1.), (970, 520, 1.), (1220, 500, 1.), (1470, 520, 1.), (1720, 500, 1.), (560, 930, 1.05), (810, 950, 1.05), (1060, 930, 1.05), (1310, 950, 1.05), (1560, 930, 1.05), (1790, 950, 1.05)]
N5 = NOTA['k5']; DOL = [Z['G03'][0]+1.7+i*.40 for i in range(12)]
def G3(t):
    """fareler çocuk biçimli boşluklara oturur; beş notada sağa akıp giderler"""
    v = Vit(); u = t-G3T; kay = 6*(u-5); from s_ef import _duvar; v.koy(_duvar(9), -kay-120, -20); v.kur = 10
    with v.yer(KX, KY, .92): kiz(v)
    for i, (x, y, s) in enumerate(BS):
        x -= kay; r = R_(i*3); 
        with v.yer(x, y, s): v.cam(egri(COCUK_B.tolist(), True, .3), 'FFFFFF', 12, 1, oyna=0)
        a = t-DOL[i]; c = t-(N5[0]+.12+i*.12)
        if a < -1.0: continue
        rn = FR3[i % 3]
        if c > 0:                                                      # yine fare olur, sağa akar
            m = 1-ss(min(1, c/.4)); X_ = x+(max(0, c-.25)*620+240*max(0, c-.25)**2); 
            if X_ < 2150:
                if m > .02:
                    with v.yer(X_, y-40*(1-m), s): v.cam(bicim(FARE_B*1.15+[0, -60], COCUK_B, m), rn, 11, i)
                else:
                    with v.yer(X_, y-60, s*1.15): fare(v, t, rn, tohum=i, kos=1)
            continue
        if a < 0:                                                      # koşarak gelir
            q = 1+a; gx = -260 if i % 2 == 0 else x-900; X_, Y_ = kar(gx, x, ss(q)), y-60-120*math.sin(q*math.pi)
            with v.yer(X_, Y_, s*1.15): fare(v, t, rn, tohum=i, kos=1)
        else:
            m = ss(min(1, a/.45)); 
            with v.yer(x, y, s):
                if m > .9: [v.cam(elips(sg*44, -346, 27*(m-.9)*10, 29*(m-.9)*10), ton(rn, 1.1), 10, 3) or v.cam(elips(sg*44, -345, 14*(m-.9)*10, 15*(m-.9)*10), 'D98A8A', 5, 4) for sg in (-1, 1)]
                q = bicim(FARE_B*1.15+[0, -60], COCUK_B, m); v.cam(q, rn, 11, i, oyna=.2)
                if m > .9:                                            # içine kıvrılmış fare boyası
                    v.cz(egri([(-26, -30), (-40, -120), (-10, -200), (30, -190), (34, -110), (6, -70)]), 8, .3, .6); v.boya(elips(-14, -298, 5.5)); v.boya(elips(18, -298, 5.5)); v.boya(elips(2, -276, 6)); [v.cz(egri([(2+sg*8, -274), (2+sg*40, -274+d)]), 2.6, .6, .2) for sg in (-1, 1) for d in (-8, 6)]
    g = yumusak(t, Z['G04'][0], Z['G04'][1]); return dict(v=v, kay=kay, odak=[(1100, 560, 560, .35), sagdan(t, 1.3)], E=1.05)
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
    """her yıl bir ince cam: saydam, üst üste koyu yeşil"""
    v = Vit(); u = t-H3T; kay = 18*(H3T-H2T)+10*u; v.koy(gokyuzu(5, 2900, 780, 'C9D0CC', 1, 100, ('D4DAD2', 'C3CBC6', 'DDE2DA', 'B7C2C4')), -kay*.4-60, 0); v.koy(sokak(0, 3600, 742, .93), -kay*.9-260, 0); v.koy(yer_(5, 3600, 735, 1090, .9), -kay-260, 0); v.kur = 8.5
    with v.yer(KX, KY-40, .92): kiz(v)
    on, yz = sz('H03', 'on')-.9, sz('H03', 'yüz')-.9; n = 1+9*yumusak(t, on-1.2, on+.7)+90*yumusak(t, yz-.7, yz+1.3) if t > Z['H03'][0]+.6 else 0; N = int(n); fr = n-N
    # saydam levhalar: soldan girip üst üste biner; her biri yeşili biraz koyultur
    k = 1-math.exp(-n/34.); g = (int(255*(1-.93*k)), int(255*(1-.55*k)), int(255*(1-.84*k))); v.C.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=skia.Color(*g), BlendMode=skia.BlendMode.kMultiply))
    m = min(26, N)
    for i in range(m+1):
        q = 1. if i < m else fr if N < 26 else (n*3 % 1); x = kar(-2000, 0, ss(q))+300+i*52.; 
        if n <= 0: break
        v.C.drawRect(skia.Rect.MakeXYWH(x-1960, 0, 1960, H), skia.Paint(Color=skia.Color(226, 246, 234), BlendMode=skia.BlendMode.kMultiply)) if i == m and q < 1 else None
        v.C.drawRect(skia.Rect.MakeXYWH(x, 0, 7, H), skia.Paint(AntiAlias=True, Color=R('DFF5E6', int(210*(1-.5*k))))); v.C.drawRect(skia.Rect.MakeXYWH(x+7, 0, 4, H), skia.Paint(AntiAlias=True, Color=R('0A2A1A', 150)))
    if n > .5:
        q_, w_ = _yol(f'{max(1, N)}. YIL', 210, 'cz'); p_ = skia.Path(q_); p_.offset(1040-w_/2, 580); v.C.drawPath(p_, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=20, StrokeJoin=skia.Paint.kRound_Join, Color=R('0C1812', int(255*min(1, n))))); v.C.drawPath(p_, skia.Paint(AntiAlias=True, Color=R('F6FBF2', int(255*min(1, n)))))
    return dict(v=v, kay=kay, kenar_renk=.9, odak=[(1040, 520, 420, .5*k)], E=1.02+.25*k, renk=(.94, .98, 1.), bulut=.12)
