"""F: Hüküm. Güneş, hasırlı araba, okunan kâğıt, cebe giren kâğıt, beyaz gömlekler, ilk üç, saat."""
from s_e import *
CEKET = rgb('37415c')
def memur_bust(b, x, y, s, yon=-1, a=0., t=0., **f): bust(b, x, y, s, yon, CEKET, rgb('8c2a22'), None, KISI['memur']['ten'], yaka='dik', uz=760, a=a*.3); bas_(b, x+4*yon, y+4, s, yon, a, 'memur', **{**dict(golge=.3, goz=.7*goz_kirp(t, 15), bak=(.3, .5), kas=-.1, cat=.3), **f}); b.save(); b.tasi(x+4*yon, y+4); b.olc(s*yon, s); b.don(a); memur_sapka(b); b.restore()
def arka_s(b, t, cx, cy, z, **k): # kub ve gx ekran yeridir
    b.save(); kamera(b, cx, cy, z); meydan_arka(b, t, cx, z, **k); b.restore()
SAHNE_ON = lambda b, y=1000: (b.boya(dik(-40, y, W+40, H+60), SIYAHK, h=5, kab=20, doku='kumas'), b.altin(yol([(-40, y), (W+40, y)]), 2.4, .7))
def olamaz(t, S):
    """F01-F02: güneş yüzüne vurur, Durov'a döner; Durov kenarı gösterir."""
    b = Lake(S); a = s0('F01'); g = sm(t, kel('F01', 'güneş')-.4, kel('F01', 'güneş')+.9)*(1-.35*sm(t, s0('F02'), s0('F02')+2)); m = kel('F01', '"Olamaz'); dn = sm(t, kel('F01', 'öbür')-.2, kel('F01', 'öbür')+.6); g2 = sm(t, s0('F02')-.1, s0('F02')+.8); arka_s(b, t, 1280, 470, 1.5, gun=1+.5*g, kub=190, gx=1710); q = 3*math.sin(t*1.5); kn = sm(t, m-.05, m+.1)*(1-sm(t, s1('F01')-.1, s1('F01')+.1))*(.5+.5*math.sin(t*12))*(.65+.35*math.sin(t*5.1))
    X1, X2 = 1290, 740; D = rgb('6a4438'); yr = -1; bas2 = lerp(0, 1, dn); yk_, gk_, _ = cevir(t, kel('F01', 'öbür')+.2)
    bust(b, X2, 500-q, 1.5, 1, D, SUT, None, KISI['durov']['ten'], uz=760); bas_(b, X2+6, 504-q, 1.5, 1, .02-.05*g2, 'durov', golge=.35, goz=(.9-.15*g2)*goz_kirp(t, 21), bak=(lerp(.7, .5, g2), lerp(.0, .3, g2)), kas=.2+.5*g2, gul=-.2*g2)
    bust(b, X1, 500+q, 1.5, math.copysign(lerp(.94, 1, (abs(yk_)-.5)*2), yk_), BAHAR, SUT, NAR, uz=760); bas_(b, X1+8*yk_, 504+q, 1.5, yk_, .04*(1-2*dn), 'dos', golge=.45 if dn > .5 else .15, isik=-1 if dn > .5 else 1, goz=(.9+.1*dn)*goz_kirp(t, 4)*gk_, kas=.2+.5*dn, gul=.35*dn*(1-g2), agiz=.35*max(0, kn), bak=(lerp(.7, lerp(.6, .95, g2), dn), lerp(-.3, lerp(0, .35, g2), dn)))
    if g > 0: b.isik(daire(X1+60, 460, 220), (255, 190, 100), .24*g, 80)
    if g2 > 0: bkol(b, X2, 500-q, 1.5, 1, -1, (lerp(-230, -292, g2), lerp(560, 366, g2)), (lerp(-200, -362, g2), lerp(760, 236, g2)), D, 'parmak' if g2 > .25 else 'gevsek', ela=lerp(1.4, math.pi+.02, g2), tohum=3)
    nefes(b, X1-150*(1 if dn > .5 else -1), 590, t, 1.3, yon=-1 if dn > .5 else 1, a=.7, tohum=3); kar_yag(b, t, 70, 31, 60, (2, 6), -30, .9); cerceve(b); return b, dict(ASKER_L, noktalar=[(1560, 250, 320, 1000, (1.2*g, .85*g, .42*g))])
_HP = ornek(egri([(-338, -188), (-322, -238), (-170, -292), (0, -270), (120, -300), (240, -264), (326, -236), (340, -188)], False), 120)
def _elbise(b, X, y, i):
    """Katlı kaba kaftan: yaka, düğme, yan tahtadan sarkan kol."""
    c = (rgb('8d8f98'), rgb('6f7078'), rgb('7f7a74'))[i % 3]; p = egri([(X-70, y+34), (X-74, y-10), (X-48, y-38), (X, y-44), (X+50, y-36), (X+74, y-8), (X+70, y+34), (X, y+40)]); b.boya(p, c, h=9, kab=26, doku='kumas'); kivrim(b, [(X-62, y-4), (X, y+10), (X+64, y-6)], 12, c, p, 0); b.boya(egri([(X-30, y-42), (X, y-20), (X+32, y-40), (X+22, y-50), (X, y-40), (X-22, y-50)]), kar(c, GECE, .35), h=5, kab=8, doku='kumas'); [b.boya(daire(X+k, y+2+j, 4.5), rgb('4a3a30'), h=3, kab=3, doku=None) for k, j in ((-8, 0), (-6, 16))]
    if i % 2 == 0: Q = [(X+44, y+2), (X+64, y+44), (X+56+8*math.sin(i), y+104)]; q = serit(ornek(egri(Q, False), 16), np.linspace(34, 30, 16)); b.boya(q, kar(c, (255, 255, 255), .06), h=7, kab=14, doku='kumas'); b.boya(egri([(Q[2][0]-17, Q[2][1]-12), (Q[2][0]+17, Q[2][1]-12), (Q[2][0]+18, Q[2][1]+4), (Q[2][0]-17, Q[2][1]+4)]), kar(c, GECE, .4), h=5, kab=6, doku='kumas')
def hasir_araba(b, x, y, s=1., kalk=0., ic=True, kal=0.):
    """Hasır örtülü yük arabası; kalk 0-1: hasır sola çekilir, yere yığılır, altından elbiseler çıkar. kal: sağ ucunun kaldırılışı."""
    b.save(); b.tasi(x, y); b.olc(s); b.sis(daire(10, -2, 350, 15), rgb('33466a'), .6, 9); [teker(b, k*190, -72, 80, .3, 10) for k in (-1, 1)]; [(b.sis(daire(k*190+6, 0, 74, 9), rgb('26365a'), .7, 5), b.boya(egri([(k*190-104, 16), (k*190-60, 1), (k*190-16, -5), (k*190+36, -4), (k*190+78, 3), (k*190+112, 16), (k*190, 21)]), rgb('d3dcee'), h=4, kab=9, doku='kar')) for k in (-1, 1)]; b.boya(yol([(-330, -190), (330, -190), (300, -110), (-300, -110)], True), rgb('5c4030'), h=6, kab=12, doku='tem', aci=.02); [b.boya(dik(-320+128*i, -214, -306+128*i, -106, 3), rgb('6e4e3a'), h=4, kab=5, doku='tem', aci=1.5) for i in range(6)]
    if ic and kalk > .02: [_elbise(b, -244+122*i, -232, i+1) for i in range(5)]; [_elbise(b, -196+128*i, -204, i) for i in range(4)]; [_elbise(b, X, -200, 1) for X in (-276, 290)]
    k = kalk; xr = lerp(340, -330, k); T = [(X, Y-kal*74*sm(X, 120, 340)**1.5) for X, Y in _HP if X < xr]; P = [(-340, -178, 's')]+[tuple(map(float, q)) for q in T[::5]]
    if k <= .02 and kal <= 0: P += [(340, -188), (340, -178, 's'), (0, -166)]
    else: yt = T[-1][1] if T else -190; P += [(xr+8, yt+6, 's'), (xr+22, lerp(yt, -170, .35)-kal*18), (xr+4, lerp(yt, -170, .7)-kal*46), (xr+16, -166-kal*70, 's'), (lerp(-340, xr, .6), -168-kal*8), (lerp(-340, xr, .3), -167)]
    p = egri(P); d = 340-xr; hy = lerp(-150, 2, min(1, k*2.2)); L = [p]
    if k > .02: L.insert(0, egri([(-318, -250), (-352, -262), (-392, -206), (-402, -110), (-404-20*k, hy, 's'), (-352-10*k, hy+3, 's'), (-342, -110), (-334, -178)]))
    for i, q in enumerate(L):
        b.boya(q, rgb('b8934e') if q is p else rgb('a5823f'), h=9, kab=30, doku='kumas', aci=.5); b.save(); b.kirp(q); o_ = (d % 17); r0, r1 = (-420, 380); [b.cizgi(yol([(X-o_, -430), (X-o_+220, 20)]), rgb('7a5a2c'), 2.4, .7) for X in range(r0-230, r1, 17)]; [b.cizgi(yol([(X-o_+220, -430), (X-o_, 20)]), rgb('e0c27c'), 1.8, .6) for X in range(r0-230, r1, 17)]; b.restore(); b.altin(q, 2., .6)
    for i in range(4):                                                                     # yere yığılan katlar
        v = sm(k, .32+.16*i, .46+.16*i)
        if v > 0: w = lerp(50, 92-9*i, v); yy = -8-19*i; q = egri([(-404-w, yy+4), (-404-w*.7, yy-13*v), (-396, yy-16*v), (-396+w*.7, yy-12*v), (-396+w, yy+4), (-400, yy+12)]); b.boya(q, rgb('b8934e') if i % 2 else rgb('a98643'), h=7, kab=14, doku='kumas'); b.save(); b.kirp(q); [b.cizgi(yol([(X, -120), (X+60, 20)]), rgb('7a5a2c'), 2.2, .6) for X in range(-560, -280, 15)]; b.restore(); b.altin(q, 1.8, .5)
    for X, w in ((-150, 1.), (110, 1.1), (232, .8)):                                        # üstündeki kar hasırla kayar, kenardan dökülür
        X_ = X-d*.98; f_ = sm(X_, -300, -390); yy = float(np.interp(X_, _HP[:, 0], _HP[:, 1])) if X_ > -338 else -240; yy += 250*sm(-X_, 330, 560); a_ = 1-sm(-X_, 470, 580)
        if a_ > 0: r = rg(17, int(X+200)); (b.boya(egri([(X_-60*w, yy+6), (X_-24*w, yy-12), (X_+22*w, yy-10), (X_+66*w, yy+6), (X_, yy+11)]), rgb('f4f2f8'), h=3, kab=8, doku=None) if X_ > -300 else [fir(b, daire(max(X_, -440)+r.uniform(-26, 26), yy+r.uniform(-34, 34), r.uniform(4, 13)), (248, 248, 253), a_) for _ in range(22)])
    b.restore()
def araba_b(t, S):
    """F02-F03: kenardaki araba; hasırın altında kabarıklar. Kamera yaklaşır."""
    b = Lake(S); a = kel('F02', 'Kenardaki'); u = sm(t, a, s1('F03')+1.); arka_s(b, t, 420, 640, 1.25+.2*u); b.save(); kamera(b, 960, 700, 1.0+.32*u); hasir_araba(b, 960, 960, 1.55); b.restore(); d = sm(t, s0('F03')-.3, s1('F03')); b.sis(daire(960, 1000, 1100, 300), (14, 12, 30), .45*d, 120); kar_yag(b, t, 90, 32, 60, (2, 6), -30, .95); cerceve(b); return b, harman(dict(ASKER_L), dict(ASKER_L, poz=.62), d)
F4 = lambda t: sum(sm(t, kel('F04', k)+d, kel('F04', k)+d+.55) for k, d in (('Bir', -.1),))
def hukum(t, S):
    """F04: memur sıranın önünden adım adım; her durduğu yüz söner. Kamera onunla kayar."""
    b = Lake(S); a = s0('F04'); e = s1('F04'); K1 = kel('F04', 'Bir'); K0 = kel('F04', 'Kurşuna'); N = [(K0-1.6, 0), (K1-.1, 1), (e-.9, 2)]; u = -1+sum(sm(t, z_-.35, z_+.35) for z_, _ in N)+.0; u = u+1; dx = 520; cx = 520+dx*(u-1)*1.; ad_ = u*math.pi*3; q = lambda i: 2.5*math.sin(t*1.4+i)
    b.save(); b.tasi(960, 540); b.olc(1.3); b.tasi(-960-cx*.12+60, -480); meydan_arka(b, t, 960+cx*.12, 1.3, kub=-900); b.restore(); L = [('dos', BAHAR, NAR), ('durov', rgb('6a4438'), None), ('ahs', rgb('4a4a5e'), None), ('ple', rgb('8a6a3a'), rgb('3f5f8a')), ('kas', rgb('5b7a94'), None), ('gri', rgb('7a5a6e'), None), ('pet', rgb('2e2c36'), None)]; KY = [3, 2, 0, 1, 4, 5, 6]
    for i in range(6):
        k, c, bo = L[KY[i]]; X = 200+dx*i-cx+460; vur = sm(u, i+.7-.2, i+1.1) if False else sm(t, [K0-1.6, K1-.1+.0, e-.9, 9e9, 9e9, 9e9][max(0, min(5, i-0))]+.5, [K0-1.6, K1-.1, e-.9, 9e9, 9e9, 9e9][max(0, min(5, i))]+1.4)
        if not -300 < X < W+300: continue
        bust(b, X, 470+q(i), 1.12, 1, kar(c, (40, 40, 60), .45*vur), SUT, bo, KISI[k]['ten'], uz=900); bas_(b, X+5, 474+q(i)+8*vur, 1.12, 1, .05*vur, k, golge=.3+.4*vur, goz=lerp(.95, .72, vur)*goz_kirp(t, i+40), bak=(.7*(1-vur)+.1*vur, .05+.35*vur), kas=.5-.2*vur, gul=-.25*vur, agiz=.12*vur); nefes(b, X+120, 550+q(i), t, 1., a=.6*(1-.5*vur), tohum=i+3)
    xm = 200+dx*u-cx+460-330+dx*.0; st = sum(math.sin(math.pi*ln(t, z_-.35, z_+.35)) for z_, _ in N); konus = (sm(t, K0, K0+.1)*(1-sm(t, K1-.5, K1-.35))+sm(t, kel('F04', 'Kurşuna')+2.9, kel('F04', 'Kurşuna')+3.))*.5
    SAHNE_ON(b, 1010); b.restore() if False else None
    adam(b, xm-40, 2196-24*abs(math.sin(ad_))*min(1, st*2), 2.50, 1, 'memur', CEKET, 'dik', ic=rgb('8c2a22'), uz=1350, kol1=((-200, 560), (130, 700)), kol2=((240, 560), (330, 690)), el1='tut', el2='tut', baslik=memur_sapka, ifade=dict(golge=.5, goz=.6, bak=(.3, .6), kas=-.1, cat=.35, agiz=.22*max(0, math.sin(t*13))*min(1, konus*2)), basa=.07, egil=.030*math.sin(ad_)*min(1, st*2), ust=lambda l: kagit(l, [(120, 470), (350, 450), (372, 720), (136, 740)], 9, satir=12)); kar_yag(b, t, 70, 33, 60, (2, 6), -30, .9); cerceve(b); return b, dict(ASKER_L)
def cebe(t, S):
    """F05: kâğıt katlanır, yan cebe kaydırılır; kabartma altın iz kalır. Geride Dostoyevski'nin gözü."""
    b = Lake(S); a = s0('F05'); k1 = sm(t, a+.1, a+.7); k2 = sm(t, a+.7, a+1.3); c = sm(t, kel('F05', 'yan')-.3, kel('F05', 'koydu')+.2); g = sm(t, kel('F05', 'Dostoyevski')-.4, kel('F05', 'Dostoyevski')+.8); w = sm(t, kel('F05', 'indi')-.5, kel('F05', 'indi')+1.1); arka_s(b, t, 640, 560, 1.7); q = 3*math.sin(t*1.5); b.save(); b.tasi(960, 540); b.olc(1+.16*g); b.tasi(-960, -540); bust(b, 560, 470+q, 1.6, 1, BAHAR, SUT, NAR, uz=760); bas_(b, 568, 474+q, 1.6, 1, .05+.05*g, 'dos', golge=.35, goz=(1.+.12*g)*goz_kirp(t, 4), bak=(.85, .55), kas=.3+.3*g, agiz=.06*g); b.restore()
    X = 1300+960*w; b.save(); b.tasi(X, 0); et = egri([(-250, -80, 's'), (-262, 300), (-330, 760), (-420, 1200, 's'), (760, 1200, 's'), (700, -80, 's')]); b.boya(et, CEKET, h=14, kab=120, doku='kumas', aci=1.35); [kivrim(b, Q, 34, CEKET, et, 3, a=.6) for Q in ([(-170, 700), (-220, 1100)], [(160, 640), (150, 1100)], [(400, 0), (430, 600), (520, 1100)])]; [b.altin(daire(120, 40+150*i, 20), dolu=True, h=9) for i in range(4)]; b.boya(egri([(-262, 540), (700, 520), (700, 590), (-270, 610)]), rgb('8c2a22'), h=6, kab=16, doku='kumas') if False else None
    cp = egri([(-200, 646, 's'), (62, 616, 's'), (74, 706, 's'), (-194, 736, 's')]); yc = lerp(424, 716, c); en, boy = lerp(330, 196, k1), lerp(350, 232, k2); ka = lerp(-.03, -.11, c); b.save(); b.kirp(skia.Op(dik(-900, -200, 900, 1300), egri([(-206, 680, 's'), (68, 650, 's'), (82, 1300, 's'), (-210, 1300, 's')]), skia.PathOp.kDifference_PathOp)); b.tasi(-70, yc); b.don(ka)
    kagit(b, [(-en/2, -boy/2), (en/2, -boy/2), (en/2, boy/2), (-en/2, boy/2)], 9, satir=int(lerp(11, 5, k2)), yazili=1-.8*k2); (b.cizgi(yol([(0, -boy/2), (0, boy/2)]), rgb('b09a7c'), 3, .8) if k1 > .1 else None); (b.cizgi(yol([(-en/2, 0), (en/2, 0)]), rgb('b09a7c'), 3, .8) if k2 > .1 else None); b.restore()
    b.boya(cp, kar(CEKET, (255, 240, 220), .10), h=8, kab=14, doku='kumas', aci=1.3); b.altin(cp, 3., .9); [b.altin(daire(xx, yy, 9), dolu=True, h=5) for xx, yy in ((-160, 704), (30, 682))]
    if c > .9: b.isik(cp, (255, 190, 90), .35*g, 14); b.incelt(cp, .5*g, 18)
    ko = kel('F05', 'koydu'); e1 = 1-sm(t, ko+.75, ko+1.4); vr_ = math.sin(math.pi*ln(t, ko+.25, ko+.5))-.35*math.sin(math.pi*ln(t, ko+.5, ko+.72)); kol(b, [(330, 60), (380, 420), (lerp(lerp(188, 112, k1), 100, c)+150*(1-e1), yc-lerp(20, 74, c)-34*vr_+60*(1-e1))], 260, 170, CEKET, 'tut', 1.45, ten=KISI['memur']['ten'], tohum=4, yon=-1, manset=SUT, ela=math.pi+.10); b.restore(); kar_yag(b, t, 60, 34, 60, (2, 6), -30, .9); cerceve(b); return b, dict(ASKER_L)
def gomlek(t, S):
    """F06: palto iner, uzun beyaz gömlek giyilir; biri kollarını sallayıp güler."""
    b = Lake(S); a = s0('F06'); g = kel('F06', 'giydirdiler'); m = kel('F06', '"Şu'); gir = sm(t, m-1., m-.2); arka_s(b, t, 1000, 500, 1.35, kub=-900, gx=-900); u = sm(t, a+.2, g+.6); q = 3*math.sin(t*1.5)
    for i, (X, k, c, bo) in enumerate(((330-400*gir, 'durov', rgb('6a4438'), None), (1640-440*gir, 'momb', rgb('4d6a4a'), None), (960-420*gir, 'dos', BAHAR, NAR))):
        v = sm(t, a+.2+.25*i, g+.4+.25*i); sm_ = 1.26 if i == 2 else 1.1; Y = 480 if i == 2 else 470; bust(b, X, Y+q, sm_, 1 if i != 1 else -1, c, NAR if k == 'momb' else SUT, bo, KISI[k]['ten'], uz=800, yaka='dik' if k == 'momb' else 'devrik')
        if v > .01: b.save(); yh = lerp(Y+110, H+160, v); b.kirp(egri([(X-430, -200, 's'), (X+430, -200, 's'), (X+430, yh-90, 's'), (X+210, yh-10), (X, yh+22), (X-210, yh-10), (X-430, yh-90, 's')])); gbust(b, X, Y+q, sm_, 1 if i != 1 else -1, ten=KISI[k]['ten'], uz=800); b.save(); yn_ = 1 if i != 1 else -1; b.kirp(egri([(X+px*sm_*yn_, Y+q+py*sm_, *r_) for px, py, *r_ in ((-66, 146, 's'), (-120, 186), (-196, 226), (-236, 300), (-252, 430), (-262, 800, 's'), (244, 800, 's'), (232, 430), (214, 300), (178, 226), (112, 184), (62, 142, 's'))])); sl = 9*math.sin(t*7+i); E_ = lambda dy: [(X-330, yh-74+dy), (X-210, yh-12+dy+sl), (X-70, yh+18+dy-sl), (X+70, yh+18+dy+sl), (X+210, yh-12+dy-sl), (X+330, yh-74+dy)]; b.sis(ince(E_(14), 34), (14, 10, 24), .55, 10); b.boya(serit(ornek(E_(-6), 40), np.full(40, 17.)), (238, 236, 244), h=8, kab=9, doku='duz'); b.cizgi(egri(E_(4), False), rgb('8f8aa8'), 2.2, .7); b.restore(); b.restore()
        yn = 1 if i != 1 else -1; bas_(b, X+5*yn, Y+4+q, sm_, yn, .06, k, golge=.3, goz=.8*goz_kirp(t, i+50), bak=(.2, .8*(1-gir)+.1), kas=.4, gul=(-.2+.7*gir) if i == 2 else -.1, agiz=.02)
        yk = sm(t, kel('F06', 'kolları')-.35+.22*i, kel('F06', 'kolları')+.65+.22*i)      # "kolları ellerini örten": kolunu kaldırır, el görünmez, yenin ucu sarkar
        if yk > 0: from s_g import yen; yen(b, X, Y+q, sm_, yn, -1, (lerp(-214, -196, yk), lerp(620, 452, yk)), (lerp(-150, 66, yk), lerp(820, 372, yk)), tohum=11+i, L=112, sal=16*math.sin(t*4.4+i)*(1-.6*sm(t, m, m+1)))
    if gir > 0:                                                                            # gülen: kollar boşta sallanan yenler
        X = lerp(2600, 1590, gir); h = .5+.5*math.sin(t*9); w = .5*math.sin(t*6.2); gomlekli(b, 'ahs', X, 2560-14*h, 2.66, -1, t, kol1=((-230, 420+20*w), (-360+190*w, 900+60*abs(w))), kol2=((240, 420-20*w), (370+190*w, 890+50*abs(w))), ifade=dict(gul=1., agiz=.55*(.4+.6*h) if t > m else .1, goz=.6, kas=.7, bak=(.3, 0)), basa=-.10-.05*h)
    kar_yag(b, t, 80, 35, 60, (2, 6), -30, .9); cerceve(b); return b, dict(ASKER_L)
def rahip(b, x, y, s=1., yon=1, t=0., f=0., **k):
    """Siyah cüppeli, küçük haçlı yaşlı rahip; haç avucunda, küçük."""
    adam(b, x, y, s, yon, 'rah', rgb('241f2c'), 'dik', ic=rgb('241f2c'), uz=1640, etek=70, apolet=False, yur=f, kol1=((-170, 520), (180, 500)), kol2=((220, 520), (270, 470)), el1='tut', el2='tut', baslik=lambda l: (l.boya(egri([(-84, -96), (-88, -190), (-60, -222), (60, -222), (88, -186), (80, -96), (0, -112)]), rgb('17141d'), h=9, kab=30, doku='kumas'), None)[1], **k)
def hac_yakin(t, S):
    """F07 'Hepsi': inanmayan da eğilir. Speşnev yakından; bakar, durur, sonra başı iner."""
    b = Lake(S); a = kel('F07', 'Hepsi'); e = sm(t, kel('F07', 'eğilip')-.25, kel('F07', 'haçı')+.15)*(1-.75*sm(t, s1('F07')+.15, s1('F07')+.9)); q = 3*math.sin(t*1.5); arka_s(b, t, 1150, 520, 1.9+.03*(t-a), kub=-900); X, Y = 1250, 420+q
    gbust(b, 1790, 470-q, 1.5, -1, ten=KISI['durov']['ten'], uz=800); bas_(b, 1784, 474-q, 1.5, -1, .04, 'durov', golge=.45, goz=.7*goz_kirp(t, 51), bak=(.8, .35), kas=.4)
    gbust(b, X-24*e, Y+52*e, 1.74, -1, ten=KISI['spes']['ten'], uz=900, a=-.05*e); bas_(b, X-30-104*e, Y+4+116*e, 1.74, -1, .02+.30*e, 'spes', golge=.35, goz=lerp(.85, .06, sm(e, .15, .8))*goz_kirp(t, 27), bak=(.75, .55), kas=.25+.3*e, gul=0.)
    hx, hy = 640+36*sm(t, a-.6, a+.5)+164*e+3*math.sin(t*1.1), 905-26*e+3*math.sin(t*1.7); cx_, cy_ = hx+92, hy-196; b.sis(daire(cx_+16, cy_+40, 110, 170), (14, 12, 30), .35, 40)
    kol(b, [(-260, 1160), (120, 1130), (hx-60, hy+26)], 330, 230, rgb('241f2c'), None, 1., tohum=5)
    for P_, w_ in (([(cx_, cy_-128), (cx_, cy_+190)], 25), ([(cx_-70, cy_-48), (cx_+70, cy_-48)], 23), ([(cx_-34, cy_+44), (cx_+34, cy_+62)], 17)): b.altin(kalem(P_, w_, w_), dolu=True, h=9)
    el(b, hx-30, hy+22, -.10, 2.35, 1, 'tut', KISI['rah']['ten']); kar_yag(b, t, 70, 39, 60, (2, 6), -30, .9); cerceve(b); return b, dict(ASKER_L)
def hac(t, S):
    """F07: rahip sıranın önünden geçer; başlar haçı izler, sonra yakın plan. Işık haçtan değil gökten."""
    if t > kel('F07', 'Hepsi')-.12: return hac_yakin(t, S)
    kv = lambda i: dict(kol1=((-200+14*math.sin(i*2.1), 540), (-150-34*math.sin(i*1.7+1), 800-22*(i % 3))), kol2=((196+12*math.sin(i*1.3), 540), (170+30*math.sin(i*2.7), 800-18*((i+1) % 3))))
    b = Lake(S); a = s0('F07'); arka_s(b, t, 860, 520, 1.12, kub=-900); SAHNE_ON(b, 930); u = ln(t, a-.6, s1('F07')+.8); X = lerp(60, 1560, u)
    for i in range(8): xi = 240+205*i; e = math.exp(-((X+150-xi)/150)**2); y_ = math.tanh((X+136-xi)/160); gomlekli(b, (0, 3, 2, 1, 5, 6, 7, 4)[i], xi, 940-10*(i % 2), .80, -1, t, egil=.02*e+.012*math.sin(i*1.9), basa=.17*e+.05*math.sin(i*2.3), ifade=dict(bak=(-.8*y_, .35+.35*e), goz=.85-.25*e, gul=-.1), **kv(i)) if xi > X-120 else gomlekli(b, (0, 3, 2, 1, 5, 6, 7, 4)[i], xi, 940-10*(i % 2), .80, -1, t, egil=.012*math.sin(i*1.9), basa=.05*math.sin(i*2.3)+.10, ifade=dict(bak=(-.5, .55), goz=.7), **kv(i))
    f = X/26.; ya = abs(math.sin(f)); rahip(b, X, 1030-9*ya, .98, 1, t, f, egil=.022*math.sin(f), ifade=dict(goz=.6, bak=(.6, .4), golge=.3), basa=.05); hx, hy = X+136+13*math.sin(f), 1030-586-9*ya; b.altin(kalem([(hx, hy+40), (hx, hy-66)], 11, 11), dolu=True, h=5); b.altin(kalem([(hx-30, hy-30), (hx+30, hy-30)], 11, 11), dolu=True, h=5); b.altin(kalem([(hx-15, hy+2), (hx+15, hy+9)], 8, 8), dolu=True, h=4)
    kar_yag(b, t, 110, 36, 60, (2, 5), -30, .9); cerceve(b); return b, dict(ASKER_L)
def yuruyus(b, t, a, e, n=3, x0=1180, y0=780, sec=(4, 2, 5)):
    """İlk üçü: sahneden direklere, arkadan."""
def ilk_uc(t, S):
    """F08: üç beyaz gömlekli, iki yanda asker, direklere yürür; Mombelli dönüp bakar."""
    b = Lake(S); a = s0('F08'); m = kel('F08', 'Mombelli'); u = sm(t, a-.5, s1('F08')+1.4); z = 1.35; cx = lerp(1180, 1420, u); b.save(); kamera(b, cx, 700, z); meydan_arka(b, t, cx, z); kat(b, 'sahnem', _sahnem_, 1.6); [mahkumg(b, i, 640+66*i, SY0+42+36*(i % 2), .285, 1, t) for i in range(8)]
    for x, y in DIREK: direk(b, x, y, 1.1)
    for i, (k, d) in enumerate((('pet', 0.), ('gri', .12), ('momb', .26))):
        v = ln(u, d*.6, .72+d*.6); X, Y = lerp(1330-10*i, DIREK[2-i][0]-46, v), lerp(870+22*i, DIREK[2-i][1]+8, v); yr = X/9. if 0 < v < 1 else None; dn = sm(t, m-.1, m+.4)*(1-sm(t, s1('F08')+.2, s1('F08')+.8)) if k == 'momb' else 0
        adam(b, X-62, Y-6, .335, 1, 'er' if i else 'gard', ASKER, 'dik', ic=NAR, apolet=False, uz=1350, yur=yr, baslik=kasket, kol1=((-226, 500), (-120, 720)), kol2=((230, 500), (190, 720))); gomlekli(b, k, X, Y, .34, -1 if dn > .5 else 1, t, yur=yr if dn < .5 else None, ifade=dict(goz=1.0, bak=(.6, -.1), kas=.4*dn))
    b.restore(); kar_yag(b, t, 120, 37, 60, (2, 5), -30, .9); cerceve(b); return b, dict(ASKER_L)
def mombelli_gider(t, S):
    """F08 yakın: Mombelli önümüzden geçer; Dostoyevski'nin omzunun üstünden bir kez geri bakar."""
    b = Lake(S); a = kel('F08', 'Mombelli'); w = (t-a+.6)/3.6; X = lerp(520, 1560, sm(w, -.25, 1.15)); yn, gk, u = cevir(t, a+.75, 1); yn2, gk2, u2 = cevir(t, a+2.35, -1); don_ = t > a+1.55; yn, gk = (yn2, gk2) if don_ else (yn, gk); geri = u*(1-(u2 if don_ else 0)); q = 9*math.sin(t*6.6); arka_s(b, t, lerp(900, 1010, sm(w, 0, 1)), 520, 1.5, kub=-900, gx=-900)
    for dx, k, s_ in ((-560, 'er4', 1.16), (520, 'gard', 1.16)): bust(b, X+dx, 430+8*math.sin(t*6.6+dx), s_, 1, ASKER, NAR, None, KISI[k]['ten'], yaka='dik', uz=900, apolet=False); bas_(b, X+dx+4, 434+8*math.sin(t*6.6+dx), s_, 1, 0, k, golge=.4, goz=.8, bak=(.7, 0)); b.save(); b.tasi(X+dx+4, 434+8*math.sin(t*6.6+dx)); b.olc(s_); kasket(b); b.restore()
    gbust(b, X, 430+q, 1.42, 1, ten=KISI['momb']['ten'], uz=900); b.save(); b.tasi(X+4, 434+q); b.olc(abs(yn), 1); bas_(b, 0, 0, 1.42, math.copysign(1, yn), .03, 'momb', golge=.3, goz=1.05*gk*goz_kirp(t, 11), bak=(.7, lerp(-.05, .12, geri)), kas=.25+.4*geri, gul=.18*geri); b.restore(); nefes(b, X+150, 560, t, 1.2, a=.6, tohum=5)
    v = sm(t, a-.2, a+1.2); sirt(b, 300, 560, 1.9, KETEN, .02, keten=True, uz=700); ense(b, 300, 560, 1.9, .03+.09*v, 'dos'); kar_yag(b, t, 90, 39, 56, (2, 6), -30, .9); cerceve(b); return b, dict(ASKER_L)
def mahkumg(b, i, x, y, s, yon, t, **k): gomlekli(b, i, x, y, s, yon, t, **k)
def saat_(t, S):
    """F09-F10: sayar; çerçevenin altın teli tam boy parlar, saat o olur."""
    b = Lake(S); a = s0('F09'); g = sm(t, s0('F10')-.5, s1('F10')); arka_s(b, t, 900, 500, 1.45, kub=1312); c = sum(sm(t, a+.5+.8*i, a+.7+.8*i) for i in range(3)); z = 1+.08*sm(t, a, s1('F10')+.5); b.save(); b.tasi(960, 540); b.olc(z); b.tasi(-960, -540); q = 3*math.sin(t*1.5); X = 960; [(gbust(b, x, 500+q*.5, 1.05, yn, ten=KISI[k]['ten']), bas_(b, x+5*yn, 504+q*.5, 1.05, yn, .04, k, golge=.4, goz=.7*goz_kirp(t, j+60), bak=(.2, .5), kas=.3)) for j, (x, k, yn) in enumerate(((300, 'durov', 1), (1610, 'ple', -1)))]
    gbust(b, X, 500+q, 1.62, 1, ten=KISI['dos']['ten']); bas_(b, X+8, 504+q, 1.62, 1, .02, 'dos', golge=.3, goz=(.95+.1*g)*goz_kirp(t, 4), bak=(.8-.8*g, -.1+.05*math.sin(c*6)), kas=.35+.2*g, agiz=.05); b.restore(); nefes(b, X+170, 610, t, 1.4, a=.7, tohum=3)
    kar_yag(b, t, int(80*(1-.8*g)), 38, 60*(1-.6*g), (2, 6), -30, .9); b.sis(tum(), (12, 10, 24), .30*g, 1); cerceve(b); b.save(); [b.isik(dik(m, m, W-m, H-m, 34), (255, 205, 110), 0, 1) for m in (24,)]; b.restore(); p = kalemle_yol(24, 34); b.altin(p, 5*g+.01, g); b.isik(cizgi_yol(24, 34, 9), (255, 196, 96), .55*g, 6); return b, harman(dict(ASKER_L), dict(ASKER_L, poz=.86), g)
def kalemle_yol(m, r): return dik(m, m, W-m, H-m, r)
def cizgi_yol(m, r, w): return skia.Op(dik(m-w/2, m-w/2, W-m+w/2, H-m+w/2, r), dik(m+w/2, m+w/2, W-m-w/2, H-m-w/2, r), skia.PathOp.kDifference_PathOp)
from s_d import _sahnem_
from sirt import *
PLAN = [('olamaz', s0('F01')-.8, olamaz, dict(sure=1.1, aci=3.)), ('araba_b', kel('F02', 'Kenardaki')+.3, araba_b, dict(sure=.9, merkez=(1300, 620), en=440)), ('hukum', s0('F04')-.7, hukum, dict(sure=1.1, merkez=(960, 700), en=440)), ('cebe', s0('F05')-.5, cebe, dict(sure=.9, merkez=(1200, 500), en=440)), ('gomlek', s0('F06')-.6, gomlek, dict(sure=1.0, aci=1.4)), ('hac', s0('F07')-.6, hac, dict(sure=1.0, aci=.2)), ('ilk_uc', s0('F08')-.6, ilk_uc, dict(sure=1.1, aci=.2)), ('mombelli_gider', kel('F08', 'Mombelli')-.35, mombelli_gider, None), ('saat', s0('F09')-.7, saat_, dict(sure=1.1, merkez=(960, 500), en=440))]
