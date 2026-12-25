"""I: son satır. Kız hep oradaydı."""
from ortak import *; from ortak import _yol; from s_d import _satirlar, PARS, R9, R9B, SAC9
T1, T2, T3, T4, T5 = B['I'], Z['I02'][0]-.4, Z['I03'][0]-.45, Z['I04'][0]-.45, Z['I05'][0]-.55; DUR = AN['dur']; T7 = Z['I07'][0]-.5; TG = AN['geri']; T8 = AN['gerison']; TK = AN['kara']
SACK = 'E9C46A'; AKS = (1., .86, .66)
def I1(t):
    v = Vit(); u = t-T1; kay = 9*u; v.kur = 9; v.cam(kutu(-20, -20, 1960, 1130), PARS, 0, 2, oyna=.05, doku=PARDOKU)
    v.koy(_satirlar(12, 1300, 11), 440-kay, 110, 1.); k = yumusak(t, Z['I01'][1]-1.35, Z['I01'][1]+.25)
    if k < 1: 
        P_ = [(440-kay+i*46, 770+(9 if i % 2 else -9)) for i in range(27)]; v.cz(egri(P_), 20, .5, .3, a=int(170*(1-k)))
    if k > 0: yazi(v, 'Et mater domini Johannis de Lude decani', 440-kay, 760, 86, R('1A0F0A'), 'fr', orta=False, al=k); yazi(v, 'vidit pueros recedentes', 440-kay, 890, 86, R('1A0F0A'), 'fr', orta=False, al=k)
    with v.yer(KX+4, KY-8, .92): m = kutu(-130, -340, 268, 420); v.cam(m, KOBALT, 10, 6); bezekli(v, m, .4); inci(v, kutu(-116, -326, 240, 392), 6); kiz(v)
    return dict(v=v, kay=kay, odak=[(1000, 820, 420, .5*k), sagdan(t)], renk=AKS, E=1.0)
@bellek
def _tenduvar():
    v = Vit(2100, 1230); v.kur = 11; v.doku = PARDOKU; halkali(v, 2100, 1230, [karis(TEN, 'D8A882', .5), karis(TEN, 'C99470', .5), karis(TEN, 'E3BC98', .5), karis(TEN, 'CF9C80', .5)], 8, 11, mx=1050, my=640, adim=(150, 215), dilim=430, bez=False, oyna=.08); return v.levha()
def I2(t):
    """göz: içinden çocuklar geçer"""
    v = Vit(); u = t-T2; g = sz('I02', 'Onun')-.35; z = kar(1., 1.12, ara_(t, T2, T3)); ac = esnek(ara_(t, g, g+.7), .8); v.koy(_tenduvar(), -90, -80)
    if t < g+.05:
        bz = 250; v.cam(kutu(-20, -20, 1960, 1130), PARS, 0, 2, oyna=.05, doku=PARDOKU); W1 = [('Et ', 0), ('mater ', 1), ('domini ', 0), ('Johannis ', 2), ('de Lude', 0)]; xs = [0]
        for w, _ in W1: xs.append(xs[-1]+_yol(w, bz, 'fr')[1])
        kJ = yumusak(t, sz('I02', 'Johann')-.15, sz('I02', 'Johann')+.4); kM = yumusak(t, g-.75, g-.1); kx = kar((xs[3]+xs[4])/2-60, (xs[1]+xs[2])/2-30, kM); zz = 1+.9*kM**2
        with v.yer(960, 760, zz):
            for (w, r), x in zip(W1, xs): h = kM if r == 1 else kJ*(1-kM) if r == 2 else 0; yazi(v, w, x-kx, 0, bz, R(karis('1A0F0A', 'B80E1C', h)), 'fr', orta=False, al=1 if r else 1-.45*max(kJ, kM))
            if kJ > .02:                                              # Johann'ın küçük portresi
                with v.kat(kJ*(1-kM)):
                    q = elips((xs[3]+xs[4])/2-kx-30, -400, 172, 178); v.kur = 9; v.cam(q, KOBALT, 13, 6); bezekli(v, q, .4); inci(v, elips((xs[3]+xs[4])/2-kx-30, -400, 196, 202), 7)
                    with v.icinde(q):
                        with v.yer((xs[3]+xs[4])/2-kx-34, 30, .72): yetiskin(v, t, KAHVE, ton(KAHVE, 1.3), '8A7A5A', 'yok', goz=(-.3, 0), tohum=66)
        return dict(v=v, kay=10*u, odak=[(960, 620, 460, .45)], renk=AKS, E=1.)
    v.kur = 12; kp = max(.03, ac*(1-.96*math.exp(-((t-Z['I02'][1]-.55)/.10)**2))); cx, cy = 960, 560
    with v.yer(cx, cy, z):
        for i in range(7): v.cz(egri([(700+i*22, -120+i*74), (820+i*30, -90+i*66), (960+i*20, -120+i*84)]), 7, .2, .1, a=120); v.cz(egri([(-660-i*18, 160+i*30), (-420, 300+i*34), (-60, 360+i*36), (360, 330+i*34), (640+i*18, 210+i*30)]), 7, .1, .1, a=110) if i < 4 else None
        for i in range(3): v.cz(egri([(-760, -330-i*52), (-420, -470-i*46), (60, -500-i*44), (520, -430-i*48), (800, -300-i*50)]), 17-i*4, .2, .1, a=230 if i == 0 else 120)
        U = [(-700, 60), (-420, -190*kp), (0, -290*kp), (420, -190*kp), (700, 70)]; A_ = [(420, 210*kp+20), (0, 270*kp+20), (-420, 200*kp+20)]; q = egri(U+A_, True, .6); v.cam(q, 'F4EFE0', 16, 5, oyna=.04)
        with v.icinde(q):
            v.cam(elips(30, -10, 286), KOBALT, 14, 6)
            for i in range(20): a = i*math.pi/10; v.cz(egri([(30+205*math.cos(a), -10+205*math.sin(a)), (30+272*math.cos(a+.05), -10+272*math.sin(a+.05))]), 9, .3, .3, a=170)
            ic = elips(30, -10, 206); v.cam(ic, 'F2C268', 10, 7)
            with v.icinde(ic):
                with v.yer(30-206, -10-206, .40): v.koy(gokyuzu(4, 2300, 780, KEHRI, 1, 60, (KEHRI, SARI, KIZIL)), -100, 0); v.koy(sokak(6, 3000, 742), -300, 60); v.koy(yer_(5, 3000), -100, 40); v.kur = 13
                for i in range(18):
                    x = 30-330-i*62+(t-g)*170; 
                    if -230 < x < 290: v.kur = 4.5; c = COC[(i*7) % 10]; 
                    else: continue
                    with v.yer(x, 120+(i % 3)*16, .40): v.kur = 9; kosan(v, t, *c[:3], tohum=i, etek=c[3], yuzlu=False, hiz=9)
            v.C.drawCircle(-60, -110, 34, skia.Paint(AntiAlias=True, Color=R('FFFFFF', 235)))
        v.cz(egri(U), 44, .4, .5); v.cz(egri([U[-1]]+A_+[U[0]]), 15, .4, .4)
        for i in range(13): a = -1.0+i*.167; p = ara(U, .10+i*.066); v.cz(egri([p, p+np.array([math.sin(a)*34, -58*math.cos(a)]), p+np.array([math.sin(a)*96, -96*math.cos(a)])]), 12, .9, .05)
    return dict(v=v, kenar_=False, odak=[(980, 540, 520, .55)], renk=AKS, E=1.0)
@bellek
def _kirik():
    """levhadaki camın kenarda kalmış dişleri: (çokgen, renk, düşer mi)"""
    r = R_(17); x0, y0, w, h = 0., 0., 960., 290.; L = 2*(w+h); O = []; u = 0.
    def nk(u): u %= L; return (x0+u, y0) if u < w else (x0+w, y0+u-w) if u < w+h else (x0+w-(u-w-h), y0+h) if u < 2*w+h else (x0, y0+h-(u-2*w-h))
    while u < L-30:
        g = min(r.uniform(60, 135), L-u); m = u+g*r.uniform(.3, .7); a, b, c = nk(u), nk(u+g), nk(m); d = r.uniform(26, 92) if r.random() < .75 else r.uniform(92, 128); nx, ny = (0, 1) if c[1] == y0 else (0, -1) if c[1] == y0+h else (-1, 0) if c[0] == x0+w else (1, 0); O.append(([a, (c[0]+nx*d+r.uniform(-20, 20), c[1]+ny*d+r.uniform(-12, 12)), b]+([(x0+w, y0)] if u < w < u+g else [(x0+w, y0+h)] if u < w+h < u+g else [(x0, y0+h)] if u < 2*w+h < u+g else []), (KOBALT, GOK, KOBALT, MOR)[len(O) % 4], d > 88)); u += g
    return O
def I3(t):
    """adın yazılı olması gereken levha: camı kırık, içinden yalnız ışık geçer"""
    v = Vit(); u = t-T3; kay = 10*u; from s_ef import _duvar; v.koy(_duvar(13), -kay-200, -20); X0, Y0 = 540-kay, 350; ad = sz('I03', 'adını')-.1
    v.kur = 13; v.cam(kutu(X0-44, Y0-44, 1048, 378), KEHRI, 13, 4); inci(v, kutu(X0-22, Y0-22, 1004, 334), 8); v.cam(kutu(X0, Y0, 960, 290), 'FFFFFF', 12, 5, oyna=0); v.kur = 6
    for i, (P_, r, dus) in enumerate(_kirik()):
        c = t-ad-(i % 5)*.16 if dus else -1; q = [(X0+x, Y0+y) for x, y in P_]
        if c > 0:
            mx, my = np.mean(q, 0); dy = 1150*c*c; a = c*(2.2 if i % 2 else -1.8)
            if my+dy > 1200: continue
            q = [(mx+(x-mx)*math.cos(a)-(y-my)*math.sin(a), my+dy+(x-mx)*math.sin(a)+(y-my)*math.cos(a)) for x, y in q]
        k = cok(q); v.cam(k, r, 6, 300+i); bezekli(v, k, .3)
    for i in range(4): x, y = ((X0-44, Y0-44), (X0+1004, Y0-44), (X0-44, Y0+334), (X0+1004, Y0+334))[i]; v.cam(elips(x, y, 34), KEHRI, 10, 7+i)
    yazi(v, 'JOHANN\'IN ANNESİ', X0+480, 850, 86, R('FFE9B0'), al=yumusak(t, T3+.3, T3+.9))
    v.kur = 9
    with v.yer(KX, KY, .92): kiz(v)
    return dict(v=v, kay=kay, odak=[(X0+480, 495, 330, .75+.6*yumusak(t, ad, ad+.6)+.12*math.sin(t*1.3)), (KX, 700, 150, .25)], renk=AKS, E=.95)
def _omuz(v, renk, yaka, ten, tohum):
    """boyun, yaka, omuz: yüzün altı boş kalmasın"""
    q = egri([(-214, 372), (-186, 232), (-112, 172), (-44, 150), (52, 150), (120, 172), (196, 232), (224, 372)], True, .5); v.cam(q, renk, 6, tohum, oyna=.08, yon=0)
    with v.icinde(q):
        for s_ in (-1, 1): v.kursun(egri([(4+s_*78, 158), (4+s_*98, 250), (4+s_*104, 380)]), 5)
        for x in (-150, -124, -56, -26, 6, 38, 66, 134, 160): v.cz(egri([(x*.72, 196+abs(x)*.12), (x*.92, 270), (x*1.05, 372)]), 3.4, .1, .4, a=170)
    b = egri([(-38, 52), (-41, 112), (-66, 156), (4, 184), (74, 156), (47, 112), (46, 52)], True, .45); v.cam(b, ten, 5, tohum+1, oyna=.05); v.golge(b, (4, 78), (4, 146), 170)
    v.cam(egri([(-76, 148), (-40, 176), (4, 188), (48, 176), (84, 148), (96, 168), (56, 204), (4, 218), (-48, 204), (-88, 168)], True, .4), yaka, 5, tohum+2); inci(v, egri([(-80, 160), (-42, 190), (4, 203), (52, 190), (88, 160)]), 3.6)
def _yakinkiz(v, bak, kirp=0.):
    _omuz(v, SUT, 'E9DFC4', karis('D9B596', 'EBC5A2', 1.), 40)
    for s_ in (-1, 1):
        P_ = [(s_*84+4, -22), (s_*112+4, 40), (s_*126+4, 120), (s_*122+4, 200), (s_*108+4, 268)]
        for i in range(6): p0, p1 = ara(P_, i/6), ara(P_, (i+1)/6); v.cam(uzuv([p0, (p0+p1)/2, p1], [34, 56, 30], 6), ton(SACK, 1.0 if i % 2 else .92), 5, 30+i); [v.cz(egri([p0+np.array([d-6, 12]), (p0+p1)/2+np.array([d, 0]), p1+np.array([d*.4+4, -10])]), 2.4, .3, .3, a=170) for d in (-10, 10)]
        v.cam(uzuv([ara(P_, 1.), (s_*104+4, 284)], [34, 30], 3), YAKUT, 5, 39)
    yuz(v, SACK, ten='EBC5A2', agiz='kapali', goz=bak, kur=5, cocuk=True, sacbicim='kase', tohum=905, kirp=kirp)
    for x, y in ((-32, 24), (-22, 30), (-38, 32), (40, 26), (50, 30)): v.C.drawCircle(x, y, 2., skia.Paint(AntiAlias=True, Color=R('A8623C', 150)))
def _yakinyasli(v, bak, kirp=0., ortu=1.):
    if ortu > 0:
        with v.kat(ortu):
            v.cam(egri([(-120, 340), (-150, 150), (-146, -30), (-88, -136), (8, -156), (98, -122), (136, -20), (134, 140), (128, 340)], True), 'EFEBDD', 6, 20); [v.cz(egri([(x, -124+abs(x)*.5), (x*1.3, 20), (x*1.28, 190), (x*1.2, 330)]), 3, a=140) for x in (-104, -84, 90, 106)]
    _omuz(v, VISNE, 'EFEBDD', 'D9B596', 50); yuz(v, 'D8D6CC', ten='D9B596', agiz='kapali', goz=bak, kur=5, cocuk=True, sacbicim='kase', tohum=905, kirp=max(kirp, .14))
    for P_ in ([(-44, -58), (-14, -64), (20, -60)], [(-38, -48), (-10, -53), (12, -50)], [(-46, 10), (-32, 17), (-14, 15)], [(-44, 18), (-30, 26), (-10, 22)], [(64, 10), (52, 17), (36, 14)], [(-14, 30), (-22, 46), (-18, 64)], [(48, 30), (56, 44), (52, 60)], [(-50, 2), (-60, -4)], [(-50, 6), (-62, 8)], [(66, 0), (74, -6)], [(4, 76), (22, 80), (38, 74)], [(-40, 50), (-30, 66), (-12, 76)]): v.cz(egri(P_), 2.7, .2, .2, a=205)
def I4(t):
    """aynı yüz: soldan geçen bir ışık çizgisi yaşlı kadını on dört yaşına indirir"""
    v = Vit(); u = t-T4; m = ara_(t, sz('I04', 'gün')-.5, sz('I04', 'yaşındaydı')-.05); kay = 8*u; v.koy(gokyuzu(91, 2300, 1120, MOR, 1, 60, (MOR, KOBALT, VISNE)), -kay-100, -10); v.kur = 9; kp = .95 if (t % 3.9) < .12 else 0; b = (.15, 0); orr = 1-ss(ara_(m, 0, .38)); rr = 430*ara_(m, .30, 1)**.8; IC = elips(4, 0, max(1, rr)); DIS = skia.Path(); DIS.addRect(skia.Rect(-500, -400, 500, 500)); DIS.addOval(skia.Rect(4-rr, -rr, 4+rr, rr)); DIS.setFillType(skia.PathFillType.kEvenOdd)
    with v.yer(800+8*math.sin(t*.5), 486, 3.1):
        if m < 1:
            with v.icinde(DIS): _yakinyasli(v, b, kp, orr)
        if m > 0:
            with v.icinde(IC): _yakinkiz(v, b, kp)
    X, Y = izgara(); d_ = np.hypot(X-812, Y-486)-rr*3.1; su = 1+1.0*np.exp(-(d_/30)**2)*(rr > 1 and m < 1)
    return dict(v=v, kay=kay, odak=[(800, 500, 300, .75), sagdan(t)], renk=(1., .93, .82), E=1.0, sus=su.astype(f32))
def _aksam(v, t, kay, kac=0., ger=1.):
    """akşam meydanı; kac: dünyanın sağa kayması"""
    xs = kac-(kay+60)*ger if kac > 0 else -50
    for c in v.T: c.save(); c.clipRect(skia.Rect(max(-50, xs), -20, 2000, 1100)); c.translate(kac, 0); c.scale(ger, 1)
    v.koy(gokyuzu(95, 2600, 780, KEHRI, 1, 90, (KEHRI, SARI, KIZIL, 'C85A8A', VISNE)), -kay*.4-100, 0); v.koy(sokak(6, 3000, 742), -kay-100, 0); v.koy(yer_(5, 3000), -kay-90, 0)
    for c in v.T: c.restore()
    if kac > 30: v.kursun(cok([(xs, -20), (xs, 1100)], False), 30)
def _buyur(v, t, yz):
    """kız olduğu yerde büyür, ondan bir parça ayrılıp oğlu olur; sonra yine kız kalır"""
    bs, os_ = sz('I05', 'Büyümüş')-.1, sz('I05', 'oğlu')-.25; dn = yumusak(t, Z['I05'][1]+1.45, Z['I05'][1]+2.25); b = yumusak(t, bs, bs+.8)*(1-dn); g = ss(ara_(b, .25, .75)); o = esnek(ara_(t, os_, os_+.55), 1.3)*(1-dn)
    if o > .02:
        rk = yumusak(t, os_+.15, os_+.6); x = KX+6+116*ss(ara_(t, os_, os_+.6))*(1-dn)
        with v.yer(x, KY-26, .60*max(.05, o)):
            v.kur = 11
            if rk < 1: cocuk(v, t, AK, AK, AK, kol=(-.75, .25), tohum=5, bos=AK)
            if rk > 0:
                with v.kat(rk): cocuk(v, t, KIZIL, KOBALT, SACK, kol=(-.75, .25), goz=(.5, 0), tohum=5)
        v.kur = 8.5
    if g < 1:
        with v.kat(1-g) if g > 0 else v.yer():
            with v.yer(KX, KY-40, .92*kar(1, 1.36, b)): kiz(v, yz, bak=kar(.8, 0, yumusak(t, DUR+1.2, DUR+2.2)), sac=SACK)
    if g > 0:
        with v.kat(g) if g < 1 else v.yer():
            with v.yer(KX, KY-40, kar(.44, .60, b)):
                yetiskin(v, t, KEHRI, VISNE, SACK, 'yok', AK, goz=(.5, 0), kol=(-.12, .42), tohum=71, km=SARI, ten='EFD3B4'); [v.cam(uzuv([(s_*66+4, -590), (s_*86+4, -510), (s_*76+4, -420)], [24, 40, 16], 6), SACK, 8, 9) for s_ in (-1, 1)]
def I5(t):
    v = Vit(); u = t-T5; kay = 12*min(u, DUR-T5)-70; k = max(0., t-DUR); kac = 60*k+300*k**2.1; ger = 1+.55*min(1.5, k); yz = yumusak(t, T5+.1, T5+1.3)
    v.koy(gokyuzu(97, 2100, 1120, 'E4E8DC', 0, 34, ('F1EEDC', 'EAE8D6', 'F5F1E2', 'E2E2D2')), -60, -10); _aksam(v, t, kay, kac, ger); v.kur = 8.5
    px = 1010+u*92+(0 if k == 0 else 900*k**1.6); K = []
    for i in range(26):
        r = R_(i*7+3); y = 800+r.uniform(0, 210); s = .62+.42*(y-800)/210; x = 290+i*17+r.uniform(-50, 50)+u*92*r.uniform(.9, 1.05)+(0 if k == 0 else 800*k**1.6); K.append((y, x, i, s))
    K.append((948, px, -1, .8))
    v.kur = 8.5
    on = [q for q in K if q[0] < KY-40]; ar = [q for q in K if q[0] >= KY-40]
    def ciz(L):
        for y, x, i, s in sorted(L):
            if not -200 < x < 2150: continue
            if i < 0:
                with v.yer(x, 1000, s): v.kur = 10; kavalci(v, t, yuru=t*5.2, ac=.5); v.kur = 8.5
            else:
                c = COC[(i*7) % 10]
                with v.yer(x, y, s): kosan(v, t, *c[:3], tohum=i, etek=c[3], hiz=8+i % 3, yuzlu=s > .8)
    ciz(on); dk = sz('I05', 'durdurdu')-.5; d = yumusak(t, dk, dk+.7)*(1-yumusak(t, dk+.95, dk+1.7))
    _buyur(v, t, yz)
    if d > .01:                                                       # renk eteğinden beline kadar çıkar, durur, geri iner
        yk = KY-40-190*d; dl = [(KX-100+i*20, yk+7*math.sin(i*1.1+t*5)) for i in range(11)]
        with v.icinde(cok(dl+[(KX+100, KY+20), (KX-100, KY+20)])):
            with v.yer(KX, KY-40, .92): kiz(v, 0., renk=YAKUT); [v.cz(egri([(x*.8, -110), (x*1.3, -30)]), 4.2, .1, .5, a=150) for x in (-30, -8, 16, 36)]
    ciz(ar); s_ = yumusak(k, .8, 3.); 
    return dict(v=v, kay=kay-kac*.0, kenar_renk=round(.9*s_, 1), odak=[(KX, 660, 210, .35+.35*s_), (1500, 330, 460, .4*(1-s_)), sagdan(t)], renk=tuple(kar(a, b, s_) for a, b in zip(AKS, (1., .93, .82))), E=1.08-.1*s_)
def I7(t):
    v = Vit(); v.koy(gokyuzu(97, 2100, 1120, 'E4E8DC', 0, 34, ('F1EEDC', 'EAE8D6', 'F5F1E2', 'E2E2D2')), -60, -10); v.kur = 8.5; z = kar(1., 1.10, ss(ara_(t, T7, TG)))
    with v.yer(KX, KY-40, .92): kiz(v, 1., bak=0., sac=SACK, kirp=.95 if 0 < t-Z['I07'][1]-.05 < .12 else 0)
    return dict(v=v, kenar_renk=.9, odak=[(KX, 660, 210, .7)], renk=(1., .93, .82), E=.98)
GERI = [8.0, 24.6, 53.9, 42.2, 99.5, 163.5, 169.4, 186.2, 194.2, 207.0]
from s_zaman import CAMT
USL = [0, .05, .08, .11, .15, .20, .26, .33, .42, .55, .8]            # altta kalan camların ağırlığı: yığın kalınlaştıkça kararır
@bellek
def _kizcam():
    """yalnız kız: biçim maskesi ve arkasından ışık vuran beyaz camı"""
    v = Vit(); v.kur = 8
    with v.yer(KX, KY-40, .92): kiz(v)
    C, K = v.diz(); m = np.maximum(C[..., 3], K[..., 3]).astype(f32)/255; X, Y = izgara(); im = isik(v, 0., 1.5, (1., .97, .9), [(KX, 660, 200, .5)], bulut=.1, hale=.1, kenar=.4).astype(f32); h = buyut(cv2.GaussianBlur(cv2.resize(m, (PW//4, PH//4), interpolation=cv2.INTER_AREA), (0, 0), 16*OLC)); return im, m[..., None], h[..., None]
@bellek
def _cam(i):
    """eski sahnenin bir karesi, kız hep aynı yere otursun diye hizalanmış"""
    import film; t = GERI[i]; k = max(j for j, q in enumerate(film.plan.PLAN) if q[0] <= t); im = film.goster(film.P(film.plan.PLAN[k][1])(t), t); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); r = cv2.cvtColor(_kizcam()[0].astype(np.uint8), cv2.COLOR_BGR2GRAY); o = OLC; y0, y1, x0, x1 = [int(q*o) for q in (505, 815, 120, 272)]; p = r[y0:y1, x0:x1]; a = int(64*o); R_c = cv2.matchTemplate(g[y0-a:y1+a, max(0, x0-a):x1+a], p, cv2.TM_CCOEFF_NORMED); _, mv, _, (mx, my) = cv2.minMaxLoc(R_c); dx, dy = (x0-min(x0, a)+mx)-x0+(0), my-a
    _cam.bilgi = (i, round(mv, 2), dx/o, dy/o); return cv2.warpAffine(im, np.float32([[1, 0, -dx], [0, 1, -dy]]), (PW, PH), borderMode=cv2.BORDER_REFLECT)
@bellek
def _log(n):
    """ilk n camın logaritma toplamı (yarı boy)"""
    if n == 0: return np.zeros((PH//2, PW//2, 3), f32)
    return _log(n-1)+np.log(cv2.resize(_cam(n-1), (PW//2, PH//2), interpolation=cv2.INTER_AREA).astype(f32)/255*.97+.03)
def _yig(n, us=None, sol=0.):
    """n cam üst üsteyken görünen: en üstteki açık, alttakiler giderek koyu; kız hep ışıklı"""
    if n == 0: O = _taban().astype(f32)
    else: O = _cam(n-1).astype(f32)*(1-sol)*cv2.resize(np.exp(_log(n-1)*(USL[n-1] if us is None else us)), (PW, PH))
    im, m, h = _kizcam(); g = min(1., n); return O*(1-m)*(1+0*h)+im*m+h*(1-m)*np.array([150, 190, 215], f32)*.42*g*(.4+.6*n/10)
@bellek
def _taban(): import film; return film.goster(I7(TG-.01), TG-.01)
def I7g(t):
    n = sum(t >= a for a in CAMT); 
    if n == 0: return dict(im=film_(I7(t), t))
    q = (t-CAMT[n-1])/.34; son = yumusak(t, CAMT[-1]+.34, T8-.05) if n == 10 else 0
    if q >= 1: return dict(im=np.clip(_yigk(n) if son == 0 else _yig(n, USL[n-1]+1.8*son, son), 0, 255).astype(np.uint8))
    x = int(PW*(1-(1-(1-q)**3))); A = np.clip(_yigk(n-1), 0, 255); B_ = np.clip(_yigk(n), 0, 255); O = A.copy(); 
    if x < PW: O[:, x:] = B_[:, :PW-x]
    w = int(34*OLC); a, b = max(0, x-w), min(PW, x); O[:, a:b] = O[:, a:b]*.0+np.linspace(10, 30, b-a)[None, :, None] if b > a else 0
    hz = int(3*(1-q)**2*90*OLC)
    if hz > 2 and x < PW-4: O[:, x:] = cv2.blur(O[:, x:], (hz, 1))
    return dict(im=O.astype(np.uint8))
_yk = {}
def _yigk(n):
    if n not in _yk:
        for k in [k for k in _yk if k < n-1]: del _yk[k]
        _yk[n] = _yig(n)
    return _yk[n]
def film_(r, t): import film; return film.goster(r, t)
def I8(t):
    if t < TK:
        v = Vit(); v.koy(gokyuzu(97, 2100, 1120, 'E4E8DC', 0, 34, ('F1EEDC', 'EAE8D6', 'F5F1E2', 'E2E2D2')), -60, -10); b = kar(.95, 0, yumusak(t, sz('I08', 'Sen')-.1, sz('I08', 'Sen')+.25)); v.kur = 9
        with v.yer(520, 500, 2.9): _yakinkiz(v, (b, 0))
        return dict(v=v, kenar_=False, odak=[(520, 500, 260, .55)], renk=(1., .93, .82), E=1.0*(1-.999*yumusak(t, TK-.28, TK)))
    v = Vit(); v.koy(gokyuzu(97, 2100, 1120, '3A4A8A', 1, 60, (KOBALT, GECE)), -60, -10); v.kur = 8.5; k6 = NOTA['k6']; son = 1-yumusak(t, SON-1.0, SON-.25)
    with v.yer(KX, KY-40, .92): kiz(v, 1., bak=0., sac=SACK, kirp=.95 if 0 < t-k6[4]-1.1 < .13 else 0)
    X, Y = izgara(); a = .30*yumusak(t, TK+.4, TK+1.6)*son; su = a*np.exp(-(((X-KX)/105)**2+((Y-665)/190)**2)**2)+1.7*nota(t, 2.2)*np.exp(-((X-1960)/190)**2)*(.55+.45*np.exp(-((Y-540)/420)**2))
    return dict(v=v, kenar_=False, sus=su.astype(f32), E=1.25, renk=(1., .93, .82))
