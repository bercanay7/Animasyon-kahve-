"""I: son satır. Kız hep oradaydı."""
from ortak import *; from ortak import _yol; from s_d import _satirlar, PARS, R9, R9B, SAC9
T1, T2, T3, T4, T5 = B['I'], Z['I02'][0]-.4, Z['I03'][0]-.45, Z['I04'][0]-.45, Z['I05'][0]-.55; DUR = AN['dur']; T7 = Z['I07'][0]-.5; TG = AN['geri']; T8 = AN['gerison']; TK = AN['kara']
SACK = 'E9C46A'; AKS = (1., .86, .66)
def I1(t):
    v = Vit(); u = t-T1; kay = 9*u; v.kur = 9; v.cam(kutu(-20, -20, 1960, 1130), PARS, 0, 2, oyna=.05)
    v.koy(_satirlar(12, 1300, 11), 440-kay, 110, 1.); k = yumusak(t, Z['I01'][1]-1.35, Z['I01'][1]+.25)
    if k < 1: 
        P_ = [(440-kay+i*46, 770+(9 if i % 2 else -9)) for i in range(27)]; v.cz(egri(P_), 20, .5, .3, a=int(170*(1-k)))
    if k > 0: yazi(v, 'Et mater domini Johannis de Lude decani', 440-kay, 760, 86, R('1A0F0A'), 'fr', orta=False, al=k); yazi(v, 'vidit pueros recedentes', 440-kay, 890, 86, R('1A0F0A'), 'fr', orta=False, al=k)
    with v.yer(KX+4, KY-8, .92): m = kutu(-130, -340, 268, 420); v.cam(m, KOBALT, 10, 6); bezekli(v, m, .4); inci(v, kutu(-116, -326, 240, 392), 6); kiz(v)
    return dict(v=v, kay=kay, odak=[(1000, 820, 420, .5*k), sagdan(t)], renk=AKS, E=1.0)
def I2(t):
    """göz: içinden çocuklar geçer"""
    v = Vit(); u = t-T2; g = sz('I02', 'Onun')-.35; z = kar(1., 1.12, ara_(t, T2, T3)); ac = esnek(ara_(t, g, g+.7), .8); v.cam(kutu(-20, -20, 1960, 1130), karis(TEN, 'C99E78', .35), 0, 3, oyna=.12)
    if t < g+.05:
        bz = 250; v.cam(kutu(-20, -20, 1960, 1130), PARS, 0, 2, oyna=.05); W1 = [('Et ', 0), ('mater ', 1), ('domini ', 0), ('Johannis ', 2), ('de Lude', 0)]; xs = [0]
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
        for i in range(9): a = -1.0+i*.25; p = ara(U, .12+i*.095); v.cz(egri([p, p+np.array([math.sin(a)*70, -80*math.cos(a)])]), 13, .8, .1)
    return dict(v=v, kenar_=False, odak=[(980, 540, 520, .55)], renk=AKS, E=1.0)
def I3(t):
    """camsız çerçeve: adın yeri"""
    v = Vit(); u = t-T3; kay = 10*u; from s_ef import _duvar; v.koy(_duvar(13), -kay-200, -20); v.kur = 11; q = kutu(560-kay, 380, 900, 250)
    v.cam(kutu(520-kay, 340, 980, 330), KEHRI, 13, 4); inci(v, kutu(540-kay, 360, 940, 290), 7); v.cam(q, 'FFFFFF', 14, 5, oyna=0); k = yumusak(t, sz('I03', 'adını')-.6, sz('I03', 'adını')+.4)
    for i in range(4): x, y = ((520-kay, 340), (1500-kay, 340), (520-kay, 670), (1500-kay, 670))[i]; v.cam(elips(x, y, 34), YAKUT, 10, 7+i)
    yazi(v, 'JOHANN\'IN ANNESİ', 1010-kay, 800, 62, R('FFE9B0'), al=yumusak(t, T3+.3, T3+.9))
    v.kur = 9
    with v.yer(KX, KY, .92): kiz(v)
    X, Y = izgara(); hz = .5+.5*np.sin((X+Y*.6)*.012-t*.5); return dict(v=v, kay=kay, odak=[(1010-kay, 505, 330, 1.0+.3*math.sin(t*1.3))], renk=AKS, E=.95)
def _buyukyuz(v, t, u, bak):
    """u=0 yaşlı kadın, u=1 kız; aynı yüz"""
    S_ = 3.1
    if u < 1:
        with v.kat(1-u): v.cam(egri([(-80, 260), (-142, 120), (-138, -40), (-80, -134), (10, -152), (92, -116), (126, -20), (122, 120), (92, 260)], True), AK, 5, 20); [v.cz(egri([(x, -120+abs(x)*.5), (x*1.35, 20), (x*1.15, 200)]), 3, a=130) for x in (-100, -76, 86, 104)]
    if u > 0:
        with v.kat(u):
            for s_ in (-1, 1):
                P_ = [(s_*84, 40), (s_*122, 90), (s_*128, 170), (s_*112, 250)]
                for i in range(4): p0, p1 = ara(P_, i/4), ara(P_, (i+1)/4); v.cam(uzuv([p0, (p0+p1)/2, p1], [32, 52, 28], 5), SACK, 5, 30+i); v.cz(egri([p0+np.array([-10, 14]), (p0+p1)/2, p1+np.array([8, -10])]), 2.6, a=170)
    yuz(v, karis('D8D6CC', SACK, u), ten=karis('D9B596', 'EBC5A2', u), agiz='kapali', goz=bak, kur=5, cocuk=True, sacbicim='kase', tohum=905, kirp=.95 if (t % 3.9) < .12 else .12*(1-u))
    if u < 1:
        a = int(210*(1-u))
        for P_ in ([(-44, -58), (-14, -64), (20, -60)], [(-38, -48), (-10, -53), (12, -50)], [(-46, 10), (-32, 17), (-14, 15)], [(-44, 18), (-30, 26), (-10, 22)], [(64, 10), (52, 17), (36, 14)], [(-14, 30), (-22, 46), (-18, 64)], [(48, 30), (56, 44), (52, 60)], [(-50, 2), (-60, -4)], [(-50, 6), (-62, 8)], [(66, 0), (74, -6)], [(4, 76), (22, 80), (38, 74)], [(-40, 50), (-30, 66), (-12, 76)]): v.cz(egri(P_), 2.7, .2, .2, a=a)
def I4(t):
    v = Vit(); u = t-T4; m = yumusak(t, sz('I04', 'fazla')-.7, sz('I04', 'yaşındaydı')+.2); kay = 8*u; v.koy(gokyuzu(91, 2300, 1120, MOR, 1, 60, (MOR, KOBALT, VISNE)), -kay-100, -10); v.kur = 9
    with v.yer(760+10*math.sin(t*.5), 520, 3.1): v.cam(egri([(-150, 330), (-120, 170), (-40, 120), (50, 120), (130, 170), (160, 330)], True), karis(VISNE, SUT, m), 5, 40); _buyukyuz(v, t, m, (.15, 0))
    v.kur = 9
    return dict(v=v, kay=kay, odak=[(760, 520, 420, .5), sagdan(t)], renk=AKS, E=1.0)
def _aksam(v, t, kay, kac=0., ger=1.):
    """akşam meydanı; kac: dünyanın sağa kayması"""
    xs = kac-(kay+60)*ger if kac > 0 else -50
    for c in v.T: c.save(); c.clipRect(skia.Rect(max(-50, xs), -20, 2000, 1100)); c.translate(kac, 0); c.scale(ger, 1)
    v.koy(gokyuzu(95, 2600, 780, KEHRI, 1, 90, (KEHRI, SARI, KIZIL, 'C85A8A', VISNE)), -kay*.4-100, 0); v.koy(sokak(6, 3000, 742), -kay-100, 0); v.koy(yer_(5, 3000), -kay-90, 0)
    for c in v.T: c.restore()
    if kac > 30: v.kursun(cok([(xs, -20), (xs, 1100)], False), 30)
def I5(t):
    v = Vit(); u = t-T5; kay = 12*min(u, DUR-T5)-70; k = max(0., t-DUR); kac = 60*k+300*k**2.1; ger = 1+.55*min(1.5, k); yz = yumusak(t, T5+.1, T5+1.3)
    v.koy(gokyuzu(97, 2100, 1120, 'E4E8DC', 0, 34, ('F1EEDC', 'EAE8D6', 'F5F1E2', 'E2E2D2')), -60, -10); _aksam(v, t, kay, kac, ger); v.kur = 8.5
    px = 930+u*92+(0 if k == 0 else 900*k**1.6); K = []
    for i in range(26):
        r = R_(i*7+3); y = 800+r.uniform(0, 210); s = .62+.42*(y-800)/210; x = 400+i*17+r.uniform(-50, 50)+u*92*r.uniform(.9, 1.05)+(0 if k == 0 else 800*k**1.6); K.append((y, x, i, s))
    K.append((948, px, -1, .8))
    ev_ = yumusak(t, sz('I05', 'Büyümüş')-.3, sz('I05', 'Büyümüş')+.6)*(1-yumusak(t, DUR-.6, DUR+.2))
    if ev_ > 0:                                                       # arkasındaki pencerede: büyümüş hâli ve oğlu
        with v.kat(ev_):
            q = kutu(300, 420, 236, 300); v.cam(q, 'F2D58A', 13, 5); v.kur = 8
            with v.icinde(q):
                with v.yer(382, 742, .50): yetiskin(v, t, ZUMRUT, YOSUN, SACK, 'yok', AK, goz=(.4, .5), kol=(-.15, .5), tohum=71); [v.cam(uzuv([(s_*64, -560), (s_*84, -490), (s_*74, -410)], [22, 38, 14], 5), SACK, 8, 9) for s_ in (-1, 1)]
                with v.yer(476, 738, .62): cocuk(v, t, KIZIL, KOBALT, SACK, kol=(-.7, .25), goz=(-.6, -.3), tohum=5)
            for xx in (300, 418, 536): v.kursun(cok([(xx, 420), (xx, 720)], False), 9)
            v.cam(kutu(286, 716, 264, 20), KAHVE, 8, 6)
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
    with v.yer(KX, KY-40, .92): kiz(v, yz, bak=kar(.8, 0, yumusak(t, DUR+1.2, DUR+2.2)), sac=SACK)
    if d > 0.02:                                                      # sağdan gelen renk eteğine değer, geri çekilir
        P_ = [(1250, 640), (900, 720), (560, 690), (KX+66, KY-150)]; pt = egri([ara(P_, 1-(1-j/20)*1.) for j in range(int(20*(1-d)*0), 21)]); m = skia.PathMeasure(pt, False); q = skia.Path(); m.getSegment(0, m.getLength()*d, q, True); [v.C.drawPath(q, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, Color=R(h))) for w, h in ((54, '050506'), (40, YAKUT), (12, 'FFC0B0'))]; v.K.drawPath(q, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=40, StrokeCap=skia.Paint.kRound_Cap, BlendMode=skia.BlendMode.kClear))
    ciz(ar); s_ = yumusak(k, .8, 3.); 
    return dict(v=v, kay=kay-kac*.0, kenar_renk=round(.9*s_, 1), odak=[(KX, 660, 210, .35+.35*s_), (1500, 330, 460, .4*(1-s_)), sagdan(t)], renk=tuple(kar(a, b, s_) for a, b in zip(AKS, (1., .93, .82))), E=1.08-.1*s_)
def I7(t):
    v = Vit(); v.koy(gokyuzu(97, 2100, 1120, 'E4E8DC', 0, 34, ('F1EEDC', 'EAE8D6', 'F5F1E2', 'E2E2D2')), -60, -10); v.kur = 8.5; z = kar(1., 1.10, ss(ara_(t, T7, TG)))
    with v.yer(KX, KY-40, .92): kiz(v, 1., bak=0., sac=SACK, kirp=.95 if 0 < t-Z['I07'][1]-.05 < .12 else 0)
    return dict(v=v, kenar_renk=.9, odak=[(KX, 660, 210, .7)], renk=(1., .93, .82), E=.98)
GERI = [8.95, 20.4, 42.2, 53.9, 84.2, 98.9, 140.9, 186.2, 213.2, 169.4]
@bellek
def _eski(i):
    import film; t = GERI[i]; k = max(j for j, q in enumerate(film.plan.PLAN) if q[0] <= t); im = film.goster(film.P(film.plan.PLAN[k][1])(t), t).astype(f32); X, Y = izgara(); m = buyut((.20+1.05*np.exp(-(((X-KX)/150)**2+((Y-690)/250)**2)**1.4)).astype(f32))[..., None]; return np.clip(im*m, 0, 255).astype(np.uint8)
def I7g(t):
    d = (T8-TG)/len(GERI); i = min(len(GERI)-1, int((t-TG)/d)); q = (t-TG)/d-i; im = _eski(i)
    if q < .16: im = np.clip(im.astype(f32)*(1+.55*(1-q/.16)), 0, 255).astype(np.uint8)
    return dict(im=im)
def I8(t):
    if t < TK:
        v = Vit(); v.koy(gokyuzu(97, 2100, 1120, 'E4E8DC', 0, 34, ('F1EEDC', 'EAE8D6', 'F5F1E2', 'E2E2D2')), -60, -10); b = kar(.95, 0, yumusak(t, sz('I08', 'Sen')-.1, sz('I08', 'Sen')+.25)); v.kur = 9
        with v.yer(520, 540, 2.7): v.cam(egri([(-150, 330), (-120, 170), (-40, 120), (50, 120), (130, 170), (160, 330)], True), SUT, 5, 40); _buyukyuz(v, 1.+t*.0, 1., (b, 0))
        return dict(v=v, kenar_=False, odak=[(520, 540, 420, .45)], renk=(1., .93, .82), E=1.0*(1-.999*yumusak(t, TK-.28, TK)))
    v = Vit(); v.koy(gokyuzu(97, 2100, 1120, '3A4A8A', 1, 60, (KOBALT, GECE)), -60, -10); v.kur = 8.5; k6 = NOTA['k6']; son = 1-yumusak(t, SON-1.0, SON-.25)
    with v.yer(KX, KY-40, .92): kiz(v, 1., bak=0., sac=SACK, kirp=.95 if 0 < t-k6[4]-1.1 < .13 else 0)
    X, Y = izgara(); a = .30*yumusak(t, TK+.4, TK+1.6)*son; su = a*np.exp(-(((X-KX)/105)**2+((Y-665)/190)**2)**2)+1.0*nota(t, 2.6)*np.exp(-((X-1960)/150)**2)*(.55+.45*np.exp(-((Y-540)/420)**2))
    return dict(v=v, kenar_=False, sus=su.astype(f32), E=1.25, renk=(1., .93, .82))
