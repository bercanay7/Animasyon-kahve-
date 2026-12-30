"""L: Kosova. İplik otağ olur; bezin ardında bir gölge; altın kuşak dereye, dere Yakub'a akar; turuncu, filmin ilk göğünü boyar."""
from ortak import *
YK = rgb('e07a2a')                                                                          # boyaya dönen turuncu
KIM.update(haberci=dict(y=dict(sakal=rgb('3a2a22'), sakalt='yok', biyik=1.1, ten=rgb('c98f66'), en=.96, burun=1.2, goz=1.05, kas=.3, tohum=61), bas=lambda c: bork(c, False, rgb('b8ab92'), rgb('5a4634'), 88, .62), kaf=rgb('6d6480'), kusak=rgb('c9b48a')))
GENC = dict(sakalt='kisa', sboy=.55, biyik=.9)                                               # Bayezid on üç yıl önce
def T0(): return z_('L01')-1.1
def T_goz(): return kel('L01', 'Murad')-.75                                                   # duvara yaklaşma biter
def T_bay(): return z_('L02')-.95
def T_yak(): return kel('L02', 'öteki')-.55
def T_l3(): return z_('L03')-.25
def T_l4(): return z_('L04')-.95
def T_son(): return kel('L04', 'gibi')+.35                                                    # içerideki kandil söner
def T_boya(): return s_('L04')+.10
def T_l5(): return z_('L05')-1.7
KOS = isik_((-.45, -.72, .56), (1.16, 1.08, .92), (.30, .35, .40), (.10, .10, .07), [], (760, 240, 1600, ((244, 248, 222), (172, 208, 190), (70, 120, 124)), (0, .4, 1), .58), 1.0, ruz=.7)
# ---- otağ
def _duv(): return egri([(-430, 0, 's'), (-402, -330, 's'), (402, -330, 's'), (430, 0, 's'), (0, 22)])
def _cati(): return egri([(-484, -314, 's'), (-250, -446), (-70, -586), (0, -640, 's'), (70, -586), (250, -446), (484, -314, 's'), (0, -272)])
def otag_(b, x, y, s=1., col=rgb('8c1c2c'), col2=rgb('27407c'), sus=ALTIN, ac=0., ic=0., t=0., tek=False):
    """Büyük yuvarlak otağ. (x,y) eteğin ortası. ac: kapı kanatları 0-1; ic: içerideki kandil. tek: tek renge boyanmış (yalnız kabartısı kalır)."""
    b.save(); b.tasi(x, y); b.olc(s); e = b.dol; b.dol = e/max(.5, s); su = kar(col, SAFRAN, .35) if tek else sus; c2 = kar(col, SIYAH, .10) if tek else col2
    q = _p(Color=renk((0, 0, 0), .35), MaskFilter=bul(24)); b.C.drawPath(egri([(-520, 14), (0, -14), (540, 14), (0, 54)]), q)
    for z in (-1, 1): [b.kordon(yol([(z*(470-60*i), -316+14*i), (z*(640-50*i), 10+8*i)]), kar(KEMIK, KAHVE, .3), 5, met=0) for i in range(2)]
    g = _duv(); b.parca(g, col, 'kadife', 8, 60, 34, kal=.8); [b.kivrim([(i*88, -322), (i*93+4, -160), (i*97, 8)], 20, 11, g) for i in range(-4, 5) if i]
    for X in (-318, -204, 204, 318):                                                       # duvardaki kemerli yamalar
        a = egri([(X-42, -40, 's'), (X-42, -190), (X, -246), (X+42, -190), (X+42, -40, 's')]); b.parca(a, c2, 'atlas', 14, 18, 10); b.kordon(a, su, 5); gunes_(b, X, -140, 24, su, col, 12, 24); b.dikis(egri([(X-52, -30, 's'), (X-52, -194), (X, -260), (X+52, -194), (X+52, -30, 's')]), kar(su, FIL, .4), 9, 8, 2.4)
    k = egri([(-104, 14, 's'), (-98, -236), (0, -298), (98, -236), (104, 14, 's')]); b.parca(k, kar(SIYAH, SAFRAN, .10+.55*ic), 'bez', 9, 10, 0, kal=.35)
    if ic > .02: b.isik(k, (255, 170, 80), .62*ic, 5)
    for z in (-1, 1):                                                                      # kapı kanadı
        d = 74*ac; w = 5*math.sin(t*2.1+z)*(.3+ac); p = egri([(z*106, -290, 's'), (z*1, -300, 's'), (z*(2+d*.5), -200), (z*(3+d)+w, -90), (z*(3+d*.9)+w, 14, 's'), (z*112, 18, 's'), (z*108, -120)]); b.parca(p, kar(col, SIYAH, .14), 'kadife', 16, 16, 10); [b.kivrim([(z*(24+24*i+d*.25), -286), (z*(24+24*i+d*.5)+w, -120), (z*(24+24*i+d*.55)+w, 12)], 13, 9, p) for i in range(3)]; b.kordon(egri([(z*1, -298), (z*(2+d*.5), -200), (z*(3+d)+w, -90), (z*(3+d*.9)+w, 14)], False), su, 6)
    q = _cati(); b.parca(q, kar(col, SIYAH, .10), 'kadife', 20, 60, 34, kal=.8)
    for i in range(-3, 4):
        u0, u1 = (i-.5)/3.5, (i+.5)/3.5; w = egri([(0, -634, 's'), (u0*170, -470), (u0*478, -300+30*(1-abs(u0)), 's'), (u1*478, -300+30*(1-abs(u1)), 's'), (u1*170, -470)]); b.save(); b.kirp(q); (b.parca(w, c2, 'kadife', 24, 40, 20) if i % 2 else None); b.kordon(egri([(0, -634), (u1*170, -470), (u1*478, -296)], False), su, 6); b.restore()
    D = dilim([(-484, -314), (0, -270), (484, -314)], 13, 42); p = egri([(-484, -328, 's'), (0, -286), (484, -328, 's')]+[(a, c) if i % 8 else (a, c, 's') for i, (a, c) in enumerate(D[::-1])]); b.parca(p, kar(su, col, .15), 'atlas', 28, 14, 10); b.kordon(p, kar(su, FIL, .35), 5); [gunes_(b, D[i*8+4][0], D[i*8+4][1]-26, 13, col, None, 8, 36) for i in range(13)]
    b.parca(daire(0, -650, 17), su if tek else ALTIN, 'sirma', 30, 12, 12, ol=.6); b.parca(yaprak(0, -660, -1.571, 44, 7), su if tek else ALTIN, 'sirma', 30, 5, 5, ol=.5); b.dol = e; b.restore()
def otag_yol(x, y, s):
    """Dış çizgi, tepeden başlayıp soldan aşağı, etekten sağa, yine tepeye."""
    return [(x+a*s, y+c*s, 's') for a, c in ((0, -650), (-250, -446), (-484, -314), (-402, -300), (-430, 0), (0, 16), (430, 0), (402, -300), (484, -314), (250, -446), (0, -650))]
# ---- ova
def _l_gok(b):
    gok(b, 1080, -460, rgb('6fa6a4'), rgb('dfe8cc'), 34, None, 17, tohum=2, ton=.07)          # dikişleri A01'in göğüyle aynı
    for i, (x, y, s, a) in enumerate(((240, 250, 1.3, .8), (820, 170, .8, .7), (1690, 220, 1.4, .8))): bulut(b, x, y, s, rgb('f2f3e4'), a, tohum=i+330, ic=rgb('9cc2bc'), en=1.4, h=7)
OVA_P = [(-420, 700), (0, 690), (520, 716), (1100, 690), (1700, 706), (2360, 690)]
def _l_yer(b):
    for P, c1, c2, s in (([(-420, 590), (60, 560), (520, 600), (1100, 556), (1600, 590), (2360, 560)], '6f9a90', '5c8a84', 21), ([(-420, 650), (200, 634), (800, 656), (1400, 630), (2360, 650)], '86a47a', '6a9478', 22)): q = tepe(b, P, rgb(c1), h=5, kabH=16); tarla(b, q, P, s, rgb(c1), rgb(c2), 10, 130, .85, .2)
    r = _r(331); mizrak(b, np.linspace(-400, 2320, 170)+r.uniform(-6, 6, 170), 676, 560, rgb('4a4440'), 4, rgb('f4eed8'), 33, .05, (rgb('a8402f'), rgb('c08a3a'), rgb('4a6a5a')))
    p = skia.Path(); [p.addCircle(x, 676+r.uniform(-6, 6), r.uniform(13, 19)) for x in np.linspace(-400, 2320, 118)]; p.setFillType(skia.PathFillType.kWinding); b.parca(p, rgb('5a5348'), 'kece', 14, 12, 8)
    q = tepe(b, OVA_P, rgb('9aa252'), h=20, kabH=26); tarla(b, q, OVA_P, 23, rgb('a8ac58'), rgb('6f9350'), 12, 170, .9, .22)
    P = [(-420, 880), (200, 862), (900, 880), (1500, 858), (2360, 880)]; q = tepe(b, P, rgb('7f9348'), h=26, kabH=26); tarla(b, q, P, 24, rgb('8f9e50'), rgb('5f8648'), 12, 170, .9, .25)
def _l_on(b): ot(b, np.linspace(-390, 2330, 34)+30*np.sin(np.arange(34)*2.1), 1070, 1.5, rgb('5a7a3a'), 34, 0., rgb('e9dfc0'))
OX, OY, OS = 1180, 862, .80
ASK = ((150, 1030, .98, 1, rgb('7a4a3a'), dict(sakal=rgb('3a2a20'), sakalt='kisa', ten=rgb('c48c64'), en=1.05, tohum=41), rgb('f0e8d4')), (420, 1046, 1.06, 1, rgb('4f6470'), dict(sakal=rgb('8a6a4a'), sakalt='yok', biyik=1.3, ten=rgb('d8a47c'), en=.94, burun=1.2, tohum=42), rgb('b8452f')), (668, 1010, .90, 1, rgb('8a7a4e'), dict(sakal=rgb('9a9288'), sakalt='sivri', sboy=.5, yas=.8, ten=rgb('cf9a72'), tohum=43), rgb('f0e8d4')), (1740, 1040, 1.02, -1, rgb('6a4a5a'), dict(sakal=rgb('54341f'), sakalt='top', sboy=.7, ten=rgb('ba7f58'), en=1.12, tohum=44), rgb('b8452f')))
def askerler(b, t):
    a, c = kel('L01', 'Osmanlı'), kel('L01', 'ama')-.05; z = sm(t, a-.05, a+.35)*(1-sm(t, c, c+.5)); d = sm(t, c, c+.5)
    for i, (x, y, s, yon, kf, yk, bk) in enumerate(ASK):
        k = yay(t, T0()+2.05+.13*i, T0()+2.75+.13*i, 1.); hp = 26*z*abs(math.sin(t*7.4+i)); 
        if k <= 0: continue
        Y = y+700*(1-k)-hp; hy = lerp(92, -52-18*math.sin(t*7.4+i), z); hx = lerp(-58, -74, z); b.save(); b.tasi(x, Y); b.olc(s*yon, s); b.tasi(-x, -Y)
        L0 = lambda q: igne(q, hx-66, -396+hy-430, 640, .03*math.sin(t*2+i), 13, h=16, flama=(rgb('a8402f'), rgb('c08a3a'))[i % 2], t=t+i); b.tasi(x, Y)
        adam(b, 0, 0, 1., 1, kf, kusak=(rgb('d9a441'), rgb('a8322c'), rgb('2f6f74'), rgb('c98a2e'))[i % 4], yuzk=dict(yk, agiz=.75*z*(.6+.4*abs(math.sin(t*9+i))), gul=.8*z, kas=.3+.5*z-.2*d, bak=(lerp(.2, .8 if yon > 0 else -.2, d), -.25*z+.2*d), goz=1-.25*d), baslik=lambda q, bk=bk, i=i: bork(q, False, bk, rgb('6a4a30'), 90, .62), kol1=((lerp(-52, -78, z), lerp(66, 26, z)), (hx, hy)), kol2=((40, 74), (30, 130)), arka=L0, bas=.10*d, t=t+i); b.restore()
def iplik_(b, P, w=8): b.ip(yol(P), SUL, w, 1., 12., .5)                                    # K09'daki ipliğin aynısı
def l1(b, t):
    """Çiğ ketenin üstüne iplikten otağ, sonra yama yama ova."""
    T = T0(); bas(b, 'l_cig', cig_bez); v = sm(t, T+2.2, kel('L01', 'ama')); w = sm(t, kel('L01', 'ama')-.1, T_goz()+.1); z = math.exp(lerp(math.log(lerp(1., 1.07, v)), math.log(3.5), w)); b.save(); kamera(b, lerp(lerp(960, 1000, v), OX+205, w), lerp(lerp(540, 548, v), OY-120, w), z)
    u = 1-ln(t, T+1.05, T+2.55)
    if u > 0:                                                                              # ova parça parça iner, ketene dikilir
        if t > T+1.0:
            f = Bez(b.S, saydam=True); bas(f, 'l_gok', _l_gok, pay=60); bas(f, 'l_yer', _l_yer, pay=400)
            def d(i, c, _):
                m = math.hypot(c[0]-OX, c[1]-560)/1300; k = sm(t, T+1.0+.75*m, T+1.65+.75*m); g = 1-k; ux, uy = c[0]-OX, c[1]-500; n = math.hypot(ux, uy)+1; return ux/n*1350*g*g, uy/n*900*g*g-120*g*k, .5*g*(-1 if i % 2 else 1), 4+90*g
            yirt(b, f.resim(), b.S, min(1, u*1.2), 9, 9, KEMIK, d)
    else: bas(b, 'l_gok', _l_gok, pay=60); bas(b, 'l_yer', _l_yer, pay=400)
    k = sm(t, T+.95, T+1.75)
    if k > 0:                                                                              # tepeden eteğe bez iner
        b.save(); (b.kirp(dik(OX-700, OY-600, OX+700, lerp(OY-560, OY+60, k))) if k < 1 else None); otag_(b, OX, OY, OS, ic=.75*sm(t, kel('L01', 'ama')-.2, kel('L01', 'Murad')), t=t); b.restore()
    g = ln(t, T, T+1.05)
    if t < T+1.9:
        P = ip_gez([(1180, 300), (1182, 420), (1180, 640)], otag_yol(OX, OY, OS), g, 40); a = 1-sm(t, T+1.5, T+1.9); b.kat(a); iplik_(b, P, lerp(9, 7, g)); b.restore()
        if t < T+.6: y = -900*dus_(t, T, T+.6); igne(b, 1180, 300+y, 250, .16, 11, (236, 230, 214), h=30)                                                             # iğne yukarı çekilir
    askerler(b, t); bas(b, 'l_on', _l_on, pay=400, y=500*(1-sm(t, T+1.9, T+2.6))); yk = 1-sm(t, kel('L01', 'ama')-.35, kel('L01', 'ama')+.05); n_ = YT[0]; A_ = (kel('L01', '1389')-.05, kel('L01', 'Kosova')-.05)
    if n_ is not None: t = n_; A_ = (ykel('L01', 'savaş')-.55, ykel('L01', 'meydan')-.1); yk = 1-sm(t, ykel('L01', 'babası')+.15, ykel('L01', 'babası')+.55)     # v6: iki levha birlikte, okunacak kadar
    if yk > 0: [adlik(b, m, 470, y, KIZIL, sm(t, a, a+.5)*yk, by, 90) for m, y, by, a in (('1389', 190, 104, A_[0]), ('Kosova', 316, 60, A_[1]))]
    b.restore()
def l1_isik(t): T = T0(); L = harman(CIG_L, KOS, sm(t, T+1.0, T+2.4)); return harman(L, DUV_L(t), sm(t, kel('L01', 'ama')+.2, T_goz()+.1))
# ---- şerit dünya: gölgeli duvar (0-2560) → kapı önünde Bayezid → dere → Yakub (2560-5200)
def DUV_L(t): return isik_((-.40, -.76, .52), (.34, .31, .36), (.11, .11, .17), (.03, .02, .03), [], None, 1.12, parla=.8, ruz=.8)
def _l_duvar(b):
    b.save(); b.tasi(-400, 0); C1 = rgb('97283a'); b.parca(dik(-400, -400, 2560, 2000), C1, 'bez', 6, 1, 0, kal=.42)
    for i in range(0, 5): x = 40+520*i; [b.kivrim([(x+k*130, 130), (x+k*130+12, 480), (x+k*130, 900)], 40, 9) for k in range(4)]; b.parca(dik(x-34, 60, x+34, 940), rgb('5a1428'), 'kadife', 14, 20, 12, kal=1.4); b.kordon(yol([(x-34, 60), (x-34, 930)]), ALTIN, 7); b.kordon(yol([(x+34, 60), (x+34, 930)]), ALTIN, 7); [gunes_(b, x, 200+170*j, 22, ALTIN, None, 12, 24) for j in range(5)]
    P = [(-400, 890), (400, 896), (1200, 890), (2000, 896), (2560, 890)]; b.parca(egri([(-400, 1500, 's')]+[(a, c, 's') if i in (0, 4) else (a, c) for i, (a, c) in enumerate(P)]+[(2560, 1500, 's')]), rgb('4a1226'), 'kadife', 16, 20, 12, kal=1.4); b.kordon(egri(P, False), ALTIN, 9, h=4)
    D = dilim([(-400, 70), (1000, 96), (2560, 70)], 19, 60); p = egri([(-400, -300, 's'), (2560, -300, 's')]+[(a, c) if i % 8 else (a, c, 's') for i, (a, c) in enumerate(D[::-1])]); b.parca(p, rgb('7a1a2c'), 'kadife', 26, 40, 20, kal=1.4); b.kordon(egri([(a, c) if i % 8 else (a, c, 's') for i, (a, c) in enumerate(D)], False), ALTIN, 9, h=4); [(gunes_(b, D[i*8+4][0], D[i*8+4][1]-42, 24, ALTIN, None, 12, 38), sacak(b, [(D[i*8][0]-8, D[i*8][1]+8), (D[i*8][0]+8, D[i*8][1]+8)], ALTIN, 40, 6, i)) for i in range(1, 19)]
    q = tepe(b, [(-420, 952), (600, 946), (1500, 956), (2600, 950)], rgb('4f5a3a'), h=40, kabH=20); b.restore()
def _yatan(c):
    """Bezin ardındaki gölge: sedirde sırtüstü yatan; yanında kavuğu. Dünya koordinatı."""
    q = skia.Paint(AntiAlias=True, Color=skia.ColorBLACK); f = lambda P, k=True: c.drawPath(egri(P, k), q)
    c.drawPath(dik(470, 742, 1270, 800, 18), q); [c.drawPath(dik(x, 790, x+34, 900), q) for x in (500, 1206)]; f([(500, 748, 's'), (508, 690), (560, 668), (640, 676), (680, 748, 's')])     # sedir ve yastık
    f([(740, 742, 's'), (600, 748), (536, 728), (522, 676), (540, 630), (576, 604), (610, 598), (624, 600), (634, 582), (642, 578), (650, 588), (654, 604), (662, 600), (670, 604), (678, 598), (694, 590), (718, 592), (748, 610), (780, 640), (790, 690)])                       # yüz yukarı, sakal
    f([(690, 748, 's'), (716, 668), (770, 628), (850, 612), (940, 630), (1010, 660), (1080, 672), (1140, 662), (1190, 636), (1216, 640), (1232, 690), (1236, 748, 's')]); f([(800, 640), (838, 598), (880, 588), (930, 600), (946, 640), (880, 660)])                                         # gövde, kavuşmuş eller, ayak ucu
def gol(t, cam, a, ek=0.):
    """Duvarın arkasındaki kandil: (anahtar) döner; dunya._AR'a tek karelik koyar."""
    x, y, z = cam; k = ('l_g', round(t, 3)); [_AR.pop(q) for q in [q for q in _AR if q.startswith("('l_g'")]]
    def f(c):
        c.translate(W/2, H/2); c.scale(z, z); c.translate(-x, -y); ti = 1+.05*math.sin(t*9)+.03*math.sin(t*23); c.drawRect(skia.Rect.MakeLTRB(-900, -900, 2560, 1500), skia.Paint(Shader=skia.GradientShader.MakeRadial((900, 520), 1050*ti, [renk((255, 214, 130)), renk((255, 150, 66)), renk((120, 34, 24)), renk((30, 8, 12))], [0, .30, .72, 1]))); _yatan(c)
    _AR[repr(k)] = arka_ciz(f, .25, 4*z)*(2.1*a); return k
def kavuk_yastik(b, x, y, s):
    """Minder üstünde padişahın kavuğu; boş."""
    b.save(); b.tasi(x, y); b.olc(s); p = egri([(-190, 0), (-176, -52), (0, -74), (176, -52), (190, 0), (170, 40), (0, 54), (-170, 40)]); b.parca(p, rgb('24407e'), 'atlas', 60, 40, 28); b.kordon(p, ALTIN, 7); [(b.parca(daire(z*188, 4, 13), ALTIN, 'sirma', 70, 9, 9, ol=.6), sacak(b, [(z*188-8, 14), (z*188+8, 14)], ALTIN, 34, 8)) for z in (-1, 1)]; q = dict(KIM['murad']['sar']); sarik(b, 0, -66, q.pop('en')*.98, q.pop('boy')*.98, tohum=23, **q); b.restore()
MX, MY = 3930, 600                                                                         # uzaktaki küçük otağ
def _l_cayir(b):
    b.save(); b.tasi(-2900, 0); b.kirp(dik(2500, -500, 5700, 1600)); b.save(); b.tasi(2960, 0); b.olc(1.16, 1); gok(b, 700, -480, rgb('74aeae'), rgb('e6ecce'), 34, None, 17, tohum=14, ton=.07); [bulut(b, x, y, s, rgb('f4f5e6'), .85, tohum=i+340, ic=rgb('a4c8c0'), en=1.4, h=7) for i, (x, y, s) in enumerate(((420, 230, 1.1), (1260, 160, .8), (1900, 270, 1.4)))]; b.restore()
    for P, c1, c2, s in (([(2400, 600), (3000, 560), (3600, 606), (4300, 566), (5000, 600), (5800, 560)], '74a096', '5f8c84', 25), ([(2400, 640), (3200, 620), (3900, 598), (4700, 630), (5800, 610)], '8fae7c', '6f9a74', 26)): q = tepe(b, P, rgb(c1), h=5, kabH=16); tarla(b, q, P, s, rgb(c1), rgb(c2), 11, 130, .85, .2)
    P = [(2400, 720), (3100, 700), (3900, 716), (4600, 696), (5800, 716)]; q = tepe(b, P, rgb('9cab58'), h=16, kabH=24); tarla(b, q, P, 27, rgb('a8b25c'), rgb('74994e'), 12, 170, .9, .2); [agac(b, x, y, s, rgb('5f7d3c'), i+4) for i, (x, y, s) in enumerate(((2860, 716, .75), (4760, 706, .9), (5130, 712, .7)))]
    b.restore()
def _l_kiyi(b): b.save(); b.tasi(-2900, 0); P = [(2400, 968), (3200, 950), (4000, 962), (4800, 948), (5800, 966)]; q = tepe(b, P, rgb('7d9a46'), h=34, kabH=26); tarla(b, q, P, 28, rgb('8aa44c'), rgb('5f8a44'), 12, 150, .9, .25); ot(b, np.linspace(2540, 5600, 40)+30*np.sin(np.arange(40)*2.3), lambda x: float(np.interp(x, [p[0] for p in P], [p[1] for p in P]))+12, 1.6, rgb('5a803a'), 36, 0., rgb('f0e2c0')); b.restore()
KUS = [(2240, 756), (2410, 776), (2590, 770), (2750, 784), (2900, 812)]; DER = [(2790, 794), (2900, 812), (3240, 850), (3760, 820), (4300, 860), (4900, 836), (5700, 870)]
def dere(b, t):
    """Altın kuşağın devamı: önce sırma, sonra su."""
    yn = YT[0] is not None; Q = ornek(DER if not yn else [(2540, 806), (2760, 822), (3000, 838)]+DER[2:], 90); w = np.interp(np.linspace(0, 1, 90), [0, .06, .3, 1], [72, 80, 150, 190] if not yn else [118, 122, 150, 190]); p = serit(Q, w); b.parca(p, rgb('3f86a6'), 'atlas', 18, 26, -8, ton=(2860, 0, 3000, 0, rgb('3f86a6'))); b.save(); b.kirp(p); [(b.kat(1-i/12), b.parca(serit(Q[max(0, 2*i-1):2*i+3], w[max(0, 2*i-1):2*i+3]+4), ALTIN, 'sirma', 20, 3, 2, ol=.8), b.restore()) for i in range(12 if not yn else 0)]
    for j in range(5):                                                                    # akan pırıltı dikişleri
        o = (j-2)*26; b.dikis(yol(Q+np.stack([np.zeros(90), o+5*np.sin(np.arange(90)*.5+t*3+j)], 1)), (rgb('d8f0ee'), rgb('f2cf7a'))[j % 2], 34, 46, 4.4, .85, 1.4, faz=-t*150-j*31, met=.4*(j % 2))
    b.restore(); [b.kordon(yol(serit_kenar_(Q, z*w*.5)), kar(ALTIN, KEMIK, .4), 5, met=.6) for z in (-1, 1)]
def kova(b, x, y, s=1., a=0., su=1.):
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); p = egri([(-92, -70, 's'), (92, -70, 's'), (72, 96, 's'), (0, 108), (-72, 96, 's')]); b.parca(p, rgb('8a5a34'), 'iplik', 74, 40, 24, aci=1.57); [b.kordon(egri([(-90+k*8, -46+k*56), (0, -34+k*56), (90-k*8, -46+k*56)], False), rgb('c9a56a'), 9, met=0, h=4) for k in (0, 2)]; b.parca(daire(0, -70, 92, 25), rgb('5a3822'), 'iplik', 78, 8, 4); b.parca(daire(0, -66, 80, 19), rgb('6fb4c4'), 'atlas', 78, 14, 5) if su else None; b.restore()
def damla(b, P, r=7): p = skia.Path(); [p.addOval(skia.Rect.MakeLTRB(x-r*k, y-r*k*1.3, x+r*k, y+r*k*1.3)) for x, y, k in P if k > .05]; b.parca(p, rgb('a8dcea'), 'atlas', 130, 6, 6)
def gulus(b, x, y, s, yon=1, a=0., u=1., don=0., en=.98):
    """Yüzün üstüne gerçek bir gülümseme: geniş dudak çizgisi, dolan yanak, gözaltı."""
    if u < .05: return
    b.save(); b.tasi(x, y); b.olc(yon, 1); b.don(a); b.olc(s*en, s); d = 9*don; ax, ay = 34+d*1.2, 72; w = 24+14*u; k = 13*u; T = KIM['yakub']['y']['ten']
    b.parca(egri([(ax-w, ay-k, 's'), (ax-w*.5, ay+2-k*.2), (ax, ay+3), (ax+w*.5, ay+1-k*.2), (ax+w*.86, ay-k, 's'), (ax+w*.52, ay+12), (ax, ay+18), (ax-w*.55, ay+13)]), (178, 98, 76), 'ten', 24, 10, 7); b.ip(egri([(ax-w-4, ay-k-4), (ax-w*.5, ay+1-k*.2), (ax, ay+3), (ax+w*.5, ay-k*.2), (ax+w*.86+4, ay-k-4)], False), (84, 26, 24), 4.2, 1., .8, .3)
    for q in ([(ax-w-6, ay-k-16), (ax-w-13, ay-k-2), (ax-w-8, ay-k+12)], [(ax+w*.86+6, ay-k-15), (ax+w*.86+11, ay-k-3), (ax+w*.86+6, ay-k+9)]): b.ip(egri(q, False), kar(T, (92, 34, 22), .6), 2.6, .8*u, .7, .2)
    b.boya(daire(-34+d, 26, 24, 16), (214, 96, 70), .30*u, 9); b.boya(daire(66+d, 24, 14, 13), (214, 96, 70), .28*u, 8); b.restore()
def yikan(t): a = kel('L03', '"Gel')+.30; return a, a+.55, a+1.15                              # avuç kalkar, yüzde, iner
def serit_cam(t):
    A = [(T_goz()-.3, (940, 580, 1.08)), (T_bay(), (930, 590, 1.20)), (T_bay()+1.0, (2230, 560, 1.04)), (T_yak(), (2280, 560, 1.10)), (T_yak()+1.05, (3990, 560, 1.0)), (kel('L02', 'haberi'), (4000, 548, 1.05)), (T_l3()+.1, (4010, 560, 1.03)), (T_l3()+1.0, (4390, 545, 1.08)), (T_l4(), (4396, 532, 1.15))]
    for (a, p), (c, q) in zip(A[:-1], A[1:]):
        if t < c: u = sm(t, a, c); return tuple(lerp(x, y, u) for x, y in zip(p, q))
    return A[-1][1]
L4Z = 8.36                                                                                 # küçük otağdan l4'ün otağına
KAM = [None]                                                                               # v6: n_kosova kamerayı kendi sürer
def _yak_cam(t):
    """L03 sonu: kamera uzaktaki otağa koşar."""
    if KAM[0]: return KAM[0], 0.
    c = serit_cam(t); u = sm(t, T_l4(), T_l4()+1.0)
    if u <= 0: return c, 0.
    z = math.exp(lerp(math.log(c[2]), math.log(L4Z*1.5), u)); w = (1/z-1/c[2])/(1/(L4Z*1.5)-1/c[2]); return (lerp(c[0], MX-12, w), lerp(c[1], MY-16.5, w), z), u
def serit_ciz(b, t):
    cam, u4 = _yak_cam(t); b.save(); kamera(b, *cam); x = cam[0]; y0 = x-W/2/cam[2]; y1 = x+W/2/cam[2]
    if y1 > 2500:
        bas(b, 'l_cayir', _l_cayir, x=2900, pay=640); otag_(b, MX, MY, .11, ic=.6, t=t); b.boya(dik(MX-90, MY-80, MX+90, MY+8), (200, 220, 205), .16, 8)
        haberci_kos(b, t); dere(b, t); bas(b, 'l_kiyi', _l_kiyi, x=2900, pay=640)
    if y0 < 3000:
        bas(b, 'l_duvar', _l_duvar, x=400, pay=400); b.parca(dik(2536, -400, 2572, 1000), rgb('6a4326'), 'iplik', 40, 16, 12, aci=1.57)
        kavuk_yastik(b, 1420, 936, .86)
        for i, (X, yk, kf, yo) in enumerate(((190, ASK[2][5], rgb('4f6470'), 1),)):                      # başı önde bir nöbetçi
            b.save(); b.tasi(X, 560); bust(b, 0, 0, .86, 1, kf, None, None, cap=kar(kf, FIL, .5), kusak=HARDAL, uz=560, tohum=7); b.don(.20); yuz(b, 0, 0, .86, a=.05+.02*math.sin(t*1.1), goz=.32, bak=(.2, .9), kas=.5, **yk); b.olc(.86); bork(b, False, rgb('f0e8d4'), rgb('6a4a30'), 90, .62); b.restore()
        bayezid_(b, t)
    if y1 > 3000: yakub_(b, t, u4)
    b.restore(); return cam
def kemer_(b, t, dy):
    """İki elin uzattığı altın kuşak: ortası sarkar, ucunda toka."""
    s_ = 5*math.sin(t*1.9); Q = ornek([(2226, 842), (2290, 800), (2360, 784), (2506, 806+s_), (2650, 784), (2722, 800), (2786, 842)], 64)+[0, dy]; p = serit(Q, 74); b.parca(p, ALTIN, 'sirma', 120, 14, 10, ol=.8); [b.kordon(yol(serit_kenar_(Q, z*34)), SAFRAN, 6) for z in (-1, 1)]
    [(b.parca(daire(*Q[i], 14), (KIZIL, TURKU)[k % 2], 'atlas', 132, 11, 8), b.kordon(daire(*Q[i], 15), SAFRAN, 3.4)) for k, i in enumerate((7, 15, 23, 40, 48, 56))]
    for q, z in ((Q[0], -1), (Q[-1], 1)): x, y = q; b.parca(dik(x-22, y-44, x+22, y+44, 10), ALTIN, 'sirma', 134, 12, 10); b.kordon(dik(x-22, y-44, x+22, y+44, 10), SAFRAN, 5)      # ucundaki kapaklar
    x, y = Q[len(Q)//2]; b.parca(daire(x, y, 62), ALTIN, 'sirma', 138, 18, 14); b.kordon(daire(x, y, 62), SAFRAN, 7); b.parca(daire(x, y, 40), KIZIL, 'atlas', 146, 14, 12); b.kordon(daire(x, y, 41), SAFRAN, 5); b.parca(daire(x, y, 13), FIL, 'atlas', 156, 8, 6)      # orta toka
def bayezid_(b, t):
    a = kel('L02', 'Biri'); X, Y = 2030, 480; k = sm(t, a-.5, a+.1); g = kirp_goz(t, a-.55, a+.75); g2 = sm(t, a+.55, a+.8)
    yarim(b, 'bayezid', X, Y+4*math.sin(t*1.4), 1.10, 1, .02*math.sin(t*1.2)+.05*k*(1-g2), uz=700, **dict(GENC, bak=(lerp(.5, .95, g2), lerp(.35, .75, k)*(1-g2)+.0*g2), goz=g*(1.02-.18*k*(1-g2)), cat=.35+.3*g2, kas=.25*k-.1*g2))
    u = yay(t, a-.95, a-.25, .8); dy = 460*(1-u)+4*math.sin(t*1.7); Q = ornek(KUS, 50)+[0, dy]; [kol(b, [(hx+60*z, 1190+dy), (hx+34*z, 1000+dy), (hx, 846+dy)], 118, 84, rgb('5c6a74'), h=70, ten=rgb('d9a782'), els=2.2, a=-1.5, tut=False, manset=KEMIK) for hx, z in ((2360, -1), (2650, 1))]
    if YT[0] is not None: kemer_(b, t, dy); return
    p = serit(Q, 78); b.parca(p, ALTIN, 'sirma', 120, 14, 9, ol=.8); [b.kordon(yol(serit_kenar_(Q, z*36)), SAFRAN, 6) for z in (-1, 1)]; [(b.parca(daire(*Q[i], 17), KIZIL if i % 2 else TURKU, 'atlas', 132, 12, 10), b.kordon(daire(*Q[i], 18), SAFRAN, 4)) for i in range(5, 46, 8)]
def haberci_kos(b, t):
    a, c = T_l3()+.05, T_l3()+1.12; u = ln(t, a, c)
    if 0 < u < 1: v = u**1.6; X = lerp(MX+6, 4262, v); Y = lerp(MY+10, 1010, v); s = lerp(.10, 1.02, v); boydan(b, 'haberci', X, Y, s, 1, faz=t*13, yur=1.25, kol1=((-40, 40), (10+44*math.sin(t*13), 60)), kol2=((40, 40), (50-44*math.sin(t*13), 60)), egil=.10, ifade=dict(agiz=.4, kas=.6, bak=(.6, 0)), t=t)
def yakub_(b, t, u4):
    """Atına su veren, sonra babasına hazırlanan Yakub."""
    y, l3 = kel('L02', 'öteki'), T_l3(); don_ = l3+1.05; dn = math.cos(math.pi*ln(t, don_, don_+.26)); yo = -math.copysign(max(.42, abs(dn)), dn); sag = t > don_+.13
    e = t*2.0; kf = 1-sm(t, l3+.45, l3+1.02)
    at_ad = ln(t, l3+.10, l3+1.0)                                                          # at da sahibinin ardından bir iki adım atar: boynu kadrajda kalır
    if u4 < .55: at(b, 3300+96*sm(at_ad), 1200, 1.62, 1, .15+5.2*at_ad, col=KULA, yele=rgb('4a2f1e'), yur=.45*math.sin(math.pi*at_ad), bas=.10+.05*math.sin(t*5.2)+.10*(1-kf), boyun=.13+.02*math.sin(t*2.6), kulak=.5*math.sin(t*1.7)**4, ortu=rgb('2f6f7a'), dizgin=rgb('2f6f7a'), goz=.95*kirp_goz(t, y+1.4, y+3.3), t=t, tohum=7)
    X, Y = 4300, 470; g1 = sm(t, kel('L02', 'Yakub.')-.15, kel('L02', 'Yakub.')+.2)*(1-sm(t, kel('L02', 'haberi')-.1, kel('L02', 'haberi')+.3)); w0, w1, w2 = yikan(t); av = sm(t, w0, w1-.1)*(1-sm(t, w2, w2+.25)); yk = sm(t, w2+.20, w2+.45)
    ifd = dict(gul=.75, cat=-.25, bak=((.75*(1-g1)-.05*g1 if not sag else lerp(.8, .15, yk)), .35*(1-g1)*(1-sag)), goz=(1.08+.10*g1)*kirp_goz(t, y+.95, y+2.6, l3+.5, w2+.6)*(1-.95*av), kas=.25+.35*g1+.3*sag*(1-av), don=-.2*g1)
    if sag:
        h = 1-(1-ln(t, don_-.05, don_+.50))**2.5; ko = konus(t, kel('L03', '"Gel'), s_('L03')); ba = sm(t, kel('L03', 'baban')-.1, kel('L03', 'baban')+.15); h = 1-(1-ln(t, don_+.20, don_+.64))**2.5; yarim(b, 'haberci', lerp(4600, 4850, h), 540+820*(1-h)-6*abs(math.sin(t*9))*(1-sm(t, don_+.4, don_+1.)), .98, -1, .10*ba, uz=700, agiz=max(ko, .18*(1-sm(t, don_+.4, don_+.8))), bak=(lerp(.7, .1, ba), lerp(0, .9, ba)), kas=.7, cat=-.3, goz=.95*kirp_goz(t, don_+.7))
    if not sag: n_ = max(.42, abs(yo)); ok = 7*math.sin(t*2.6); kol(b, [(X-150*n_, 700), (lerp(X-230*n_, 4030, kf), lerp(940, 712, kf)), (lerp(X-150*n_, 3812, kf), lerp(1130, 672+ok, kf))], 112, 70, YAK, h=40, ten=KIM['yakub']['y']['ten'], els=2.2, a=3.25, tut=False, manset=rgb('2f6f7a'))          # öteki eli atın yanağında: yüzü görünmeden de bir insan
    b.save(); b.tasi(X, Y+5*math.sin(t*1.5)+12*av); b.olc(abs(yo) if False else 1, 1); yarim(b, 'yakub', 0, 0, 1.12, yo, (ba := .05*math.sin(t*1.1)-.06*g1+.10*av), uz=740, **ifd); gulus(b, 0, 0, 1.12, yo, ba, (.55+.45*max(g1, yk))*(1-.35*av)*(1-.6*sm(t, l3+.1, l3+.4)*(1-yk)), -.2*g1); b.restore()
    if not sag: kx, ky = 3830, 800+5*math.sin(e)+300*(1-kf); n_ = max(.42, abs(yo)); kol(b, [(X-220*n_, 730), (lerp(X-250*n_, 4040, kf), lerp(965, 930, kf)), (lerp(X-150*n_, 3912, kf), lerp(1150, 792+5*math.sin(e), kf))], 128, 82, YAK, h=66, ten=KIM['yakub']['y']['ten'], els=2.3, a=3.1, manset=rgb('2f6f7a')); kova(b, kx, ky+30, 1.02, .04*math.sin(e)); el(b, lerp(X-150*n_, 3912, kf)-8, lerp(1150, 792+5*math.sin(e), kf), 3.1, 2.3, KIM['yakub']['y']['ten'], True, 150)          # kovayı kenarından tutan el
    else:
        for z in (-1, 1):                                                                 # iki avuç su yüze, sonra yaka
            ae, ye = sm(t, w0, w1-.1), sm(t, w2-.05, w2+.70)                              # eller yüzden yakaya doğrudan iner: önce inip geri çıkınca çeyrek saniyede kadrajdan kaybolup dönüyordu
            hx = X+z*lerp(150, 62, ae)+14*(1-ae); hy = lerp(1130, Y+42, ae); hx, hy = lerp(hx, X+18+z*58, ye), lerp(hy, 660+6*math.sin(t*13)*z, ye); ek = max(.42, abs(dn)) if t < don_+.26 else 1; hx = X+(hx-X)*ek; kol(b, [(X+z*225*ek, 760), (X+z*250*ek, 960), (hx, hy)], 124*ek, 80, YAK if YT[0] is None else kar(YAK, SIYAH, .15), h=100, ten=KIM['yakub']['y']['ten'], els=2.35, a=-1.57-z*.25, tut=ye > .6, manset=rgb('2f6f7a'))
        q = t-w1+.12
        if 0 < q < 1.1: r = _r(341); damla(b, [(X+(a:=r.uniform(-1.3, 1.3))*150*(.5+q), Y+30-r.uniform(60, 260)*q+620*q*q, (1-q/1.1)*r.uniform(.6, 1.4)) for _ in range(22)], 9)
def serit_isik(t, cam):
    a = sm(cam[0], 2320, 3300); g = sm(t, T_goz()-.55, T_goz()+.25); L = DUV_L(t); L['arka'] = gol(t, cam, g) if a < 1 else None
    if a >= 1: return KOS
    k = sm(cam[0], 1000, 2100); L['nok'] = [(W/2+(1420-cam[0])*cam[2], 470, 330, 420, tuple(.9*g*v for v in (1.1, .86, .56))), (W/2+(2130-cam[0])*cam[2], 360, 420, 640, tuple(1.35*k*v for v in (1.2, .92, .62)))]; return harman(L, KOS, a)
# ---- L04: otağa girer; bez arkasından kapanır; turuncu
TX4, TY4, TS4 = 960, 900, .92
def l4_cam(t):
    u = sm(t, T_l4()+.95, T_l4()+1.4); a = sm(t, z_('L04')+1.0, kel('L04', '"Onu')+.2); c = sm(t, T_boya()-.55, T_boya()+1.7); q = (950, 762, 1.5); p = (760, 770, 1.72); k = tuple(lerp(x, y, a) for x, y in zip(q, p)); return tuple(lerp(x, y, c) for x, y in zip(k, (960, 540, 1.0)))
def _otk(col, tek): return lambda b: otag_(b, TX4, TY4, TS4, col, tek=tek)
def l4(b, t, turuncu=False, atli_=True):
    """Otağın önü. turuncu: aynı kare, boyanmış hâli (A01'in göğü)."""
    b.save(); kamera(b, *l4_cam(t)); a = sm(t, z_('L04')-.35, z_('L04')+.10)*(1-sm(t, z_('L04')+.95, z_('L04')+1.4)); ic = .75*(1-sm(t, T_son()-.05, T_son()+.30))*(1+.05*math.sin(t*9))
    if turuncu: bas(b, 'a1arka', s_a._a1_arka, 1.4); bas(b, 'l_otT', _otk(YK, True), 1.2)
    else:
        bas(b, 'l_gok', _l_gok, pay=60); bas(b, 'l_yer', _l_yer, x=-220, pay=400)
        if t < z_('L04')+2.: otag_(b, TX4, TY4, TS4, ac=a, ic=ic, t=t)
        else: bas(b, 'l_otK', _otk(rgb('8c1c2c'), False), 1.6)
        if ic > .02: _ic_golge(b, t, ic)
    if atli_: yakub_gir(b, t); bekleyen(b, t)
    b.restore()
def _ic_golge(b, t, ic):
    """Kandil bezden sızar; içeride duran tek gölge."""
    b.save(); b.tasi(TX4, TY4); b.olc(TS4); g = _duv(); b.isik(g, (255, 120, 44), .30*ic, 6); b.isik(daire(150, -150, 230, 170), (255, 150, 60), .30*ic, 60); u = sm(t, z_('L04')+1.25, z_('L04')+2.3)
    if u > 0:
        x = lerp(40, 255, u); q = _p(Color=skia.Color(0, 0, 0, int(225*u)), MaskFilter=bul(4)); b.E.save(); b.E.clipPath(g, True); b.E.drawPath(egri([(x-30, 8, 's'), (x-26, -90), (x-30, -140), (x-16, -166), (x-14, -180), (x-24, -194), (x-22, -214), (x, -224), (x+22, -214), (x+24, -194), (x+14, -180), (x+16, -166), (x+30, -140), (x+27, -90), (x+34, 8, 's')]), q); b.E.restore()
    b.restore()
def yakub_gir(b, t):
    a, c = T_l4()+.55, z_('L04')+.45; u = ln(t, a, c); g = ln(t, c, c+.55)
    if t > c+1.0 or t < a-.3: return
    b.kat(1-sm(t, c+.50, c+.95)); b.save();                                             # silueti kapının ışığında erir
    b.kirp(egri([(TX4-92, TY4+14, 's'), (TX4-88, TY4-216), (TX4, TY4-272), (TX4+90, TY4-216), (TX4+94, TY4+14, 's')])) if g > .02 else None; x = lerp(610, TX4-6, u); boydan(b, 'yakub', x+10*g, TY4+34-34*g, .50*(1-.16*g), 1, faz=t*8.5, yur=.9*(u < 1 or g < .8), ifade=dict(gul=2., bak=(.8, 0), kas=.3, cat=.2), t=t); (b.boya(dik(TX4-140, TY4-400, TX4+140, TY4+60), (30, 8, 10), .9*sm(g, .2, .9)) if g > .2 else None); b.restore(); b.restore()
def bekleyen(b, t):
    """Yakub'un atı kapıda bekler; içeri, sonra göğe bakar."""
    k = sm(t, T_boya()+1.0, T_boya()+2.0); u = 1-(1-ln(t, T_l4()+.55, z_('L04')+.1))**2; ku = max(0, math.sin(t*2.3))**6; at(b, lerp(330, 560, u), TY4+42, .54, 1, t*7*(u < 1), col=KULA, yele=rgb('4a2f1e'), yur=.8*(1-u), bas=.16-.42*k+.06*math.sin(t*.9), boyun=.22-.30*k, kulak=.3+.7*ku, ortu=rgb('2f6f7a'), dizgin=rgb('2f6f7a'), goz=.95*kirp_goz(t, z_('L04')+2.4, z_('L04')+3.9, T_boya()+.6)+.12*k, kuyruk=.25*math.sin(t*1.4), t=t, tohum=7)
_GU = {}
def _gurultu(h, w):
    if (h, w) not in _GU: r = _r(351); a = cv2.resize(r.standard_normal((34, 60)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); c = cv2.resize(r.standard_normal((130, 230)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); _GU[h, w] = .9*a+.1*c
    return _GU[h, w]
def boya_alan(t, S, cam):
    """Boyanın yayılması: (maske, ön kenar). Yumuşak boya lekesi (sivri dilliyken alev gibi okunuyordu): etekten tırmanır, tepeden göğün dilimlerine geçer."""
    X, Y = izgara(S); x, y, z = cam; X = (X-W/2)/z+x; Y = (Y-H/2)/z+y; n = _gurultu(*X.shape); T = T_boya()
    c = arka_ciz(lambda c: (c.translate(W/2, H/2), c.scale(z, z), c.translate(-x, -y), c.translate(TX4, TY4), c.scale(TS4, TS4), c.drawPath(_duv(), skia.Paint(AntiAlias=True, Color=skia.ColorWHITE)), c.drawPath(_cati(), skia.Paint(AntiAlias=True, Color=skia.ColorWHITE)), c.drawPath(daire(0, -652, 22), skia.Paint(AntiAlias=True, Color=skia.ColorWHITE)), c.drawPath(yaprak(0, -660, -1.571, 46, 9), skia.Paint(AntiAlias=True, Color=skia.ColorWHITE))), S)[..., 0]; dl = X.shape; h_, w_ = min(c.shape[0], X.shape[0]), min(c.shape[1], X.shape[1]); c, X, Y, n = c[:h_, :w_], X[:h_, :w_], Y[:h_, :w_], n[:h_, :w_]     # küsuratlı ölçekte bir piksel fark edebiliyor
    par = .030*np.sin((X-960)*.021+.6); d1 = (TY4-Y)/(655*TS4)+np.abs(X-960)/2100+par*np.clip((TY4-Y)/200, 0, 1)+.022*n; u1 = lerp(-.08, 1.32, ln(t, T, T+2.0)**.9)
    th = np.arctan2(Y+460, X-1080)*34/(2*np.pi); i = np.floor(th).astype(int) % 34; r = _r(352).uniform(-.015, .015, 34).astype(np.float32); f_ = th-np.floor(th); d2 = np.hypot(X-960, (Y-300)*1.25)/1250+.003*n; u2 = lerp(-.06, 1.30, dus_(t, T+1.55, T+3.75)**.72)
    m = np.maximum(np.clip((u1-d1)/.07, 0, 1)*c, np.clip((u2-d2)/.10, 0, 1)); o = np.maximum(np.exp(-((u1-d1-.03)/.035)**2)*c*(u1 < 1.3), np.exp(-((u2-d2-.03)/.03)**2)*(u2 < 1.25)); pd = lambda q: np.pad(q, ((0, dl[0]-h_), (0, dl[1]-w_)), 'edge').astype(np.float32); return pd(m), pd(o)
def karistir(A, B, m):
    m3 = m[..., None]; return [(a.astype(np.float32)*(1-m3)+b_.astype(np.float32)*m3) if i == 1 else (a*(1-m3)+b_*m3+.5).astype(np.uint8) for i, (a, b_) in enumerate(zip(A, B))]
TURUN = dict(AKSAM, arka=(1330, 400, 1500, ((255, 215, 120), (250, 120, 46), (120, 28, 26)), (0, .42, 1), 1.15), nok=[])                                              # A01'in ışığı
def l4_isik(t): u = sm(t, z_('L04')+1.0, T_son()+.2); D = isik_((-.40, -.74, .54), (.62, .66, .80), (.18, .22, .30), (.06, .06, .06), [], (760, 240, 1500, ((190, 214, 214), (90, 140, 150), (30, 56, 74)), (0, .4, 1), .42), 1.05, ruz=.6); return harman(KOS, D, .75*u)
# ---- L05: filmin ilk göğü, ilk tepesi
def oturan(b, kim, x, y, s=1., yon=1, ifade=None, kol1=((-44, 96), (6, 168)), kol2=((40, 96), (22, 166)), t=0., egil=0., kaf=None, h=60, bas=0.):
    """Tahtta oturan; (x,y) mekan.taht ile aynı yer. Diz ve etek önde."""
    K = KIM[kim]; o = dict(K['y']); o.update(ifade or {}); kf = kaf or K['kaf']; b.save(); b.tasi(x, y-4*0); b.olc(s*yon, s); e = b.dol; b.dol = e/max(.35, s)**.6; b.tasi(0, -150); b.don(egil); b.tasi(0, 150)
    [b.parca(egri([(z*44-20, -34), (z*44+20, -34), (z*46+28, 12), (z*46+26, 24), (z*44-22, 24)]), KAHVE, 'kadife', h, 12, 8) for z in (-1, 1)]
    g = egri([(-70, -186), (-128, -150), (-140, -96), (-128, -8, 's'), (0, 6), (128, -8, 's'), (140, -96), (128, -150), (70, -186), (0, -196)]); b.parca(g, kf, 'kadife', h+4, 44, 28); [b.kivrim([(z*(24+30*i), -178), (z*(44+32*i), -110), (z*(38+32*i), 0)], 18, 10, g) for z in (-1, 1) for i in range(3)]; b.kivrim([(2, -180), (0, -90), (2, 0)], 16, -8, g)            # belden aşağısı tek renk: beyaz iç gömlek kuşakla haç yapmasın
    G = egri([(-36, -358), (-80, -332), (-90, -262), (-76, -176), (0, -164), (76, -176), (90, -262), (80, -332), (40, -358)]); b.parca(G, kf, 'kadife', h+10, 56, 30)
    if K.get('desen') == 'cinte' and kaf is None: cintemani(b, G, -140, -350, 140, -170, 62, ALTIN, kf, .5)
    b.parca(egri([(-10, -352), (14, -270), (8, -178, 's'), (34, -178, 's'), (34, -270), (30, -352)]), FIL, 'atlas', h+14, 9, 4); [b.kordon(egri([(-34, -310+24*i), (12, -302+24*i), (56, -310+24*i)], False), ALTIN, 5, h=2.6) for i in range(3)]
    ks = K['kusak'] if min(K['kusak'][:3]) < 170 else SAFRAN; p = egri([(-80, -206), (0, -190), (78, -206), (76, -168), (0, -154), (-78, -168)]); b.parca(p, ks, 'sirma' if ks in (ALTIN, SAFRAN) else 'atlas', h+18, 10, 7, ol=.7)
    kol(b, [(64, -328), (64+kol2[0][0], -328+kol2[0][1]), (64+kol2[1][0], -328+kol2[1][1])], 50, 34, kar(kf, SIYAH, .10), h=h+20, ten=o['ten']); b.save(); b.tasi(4, -404); b.don(bas); b.bas_olc = s; yuz(b, 0, 0, .44, **o); b.save(); b.olc(.44); baslik_(kim)(b); b.restore(); b.bas_olc = 1.; b.restore(); kol(b, [(-66, -328), (-66+kol1[0][0], -328+kol1[0][1]), (-66+kol1[1][0], -328+kol1[1][1])], 54, 36, kf, h=h+24, ten=o['ten']); b.dol = e; b.restore()
def T_at(): return kel('L05', "Ankara'daki")-.35
def l5_cam(t):
    A = _l5_cam(t)
    if YT[0] is None: return A
    w = sm(t, kel('L05', 'tepede'), s_('L05')-.05); return lerp(A[0], 1115, w), lerp(A[1], 415, w), math.exp(lerp(math.log(A[2]), math.log(1.95), w))      # yeni kurgu: güneş kadrajda kalır, geçiş ondan
def _l5_cam(t): v = sm(t, T_at()+.2, kel('L05', 'başına')); w = sm(t, kel('L05', 'tepede'), s_('L05')+.75); z0 = 1.10**v; z = math.exp(lerp(math.log(z0), math.log(2.8), w)); a = (1/z-1/z0)/(1/2.8-1/z0); return lerp(lerp(960, 930, v), 945, a), lerp(lerp(540, 530, v), 402, a), z
def l5(b, t):
    """A01'in tepesi; üstünde önce taht, sonra at. Son kare filmin ilk karesidir."""
    T = T_l5(); k = 1-(1-ln(t, T, T+1.75))**2.4; A = T_at(); dn = ln(t, A, A+.42); c = math.cos(math.pi*dn); kx = max(.12, abs(c)); dy = 560*(1-k); b.save(); kamera(b, *l5_cam(t)); bas(b, 'a1arka', s_a._a1_arka, 1.4)
    q = ln(t, T+.10, T+1.55)                                                             # otağ soluğunu verir, iner; yükselen tepe üstünü örter
    if q < 1: sy = max(.02, 1-q**1.7*(1+.10*math.sin(q*9)*(1-q))); b.save(); b.tasi(TX4, TY4); b.olc(1+.16*q**1.5, sy); b.don(.02*math.sin(q*7)*(1-q)); b.tasi(-TX4, -TY4); bas(b, 'l_otT', _otk(YK, True), 1.2); b.restore()
    if t < T+1.8: b.save(); b.tasi(0, 260*k); bekleyen(b, t); b.restore()
    mt = lambda q: q; s_a._mizraklar(b, t, 0, A+.35, A+1.6); bas(b, 'a1tepe', s_a._a1_tepe, y=dy, pay=0)
    b.save(); b.tasi(905, dy); b.olc(kx, 1); hu = math.sin(t*1.9)
    if c > 0: gz = kirp_goz(t, T+1.9, T+3.0); taht(b, 0, 762, .60, h=30); oturan(b, 'bayezid', 0, 762, .60, 1, dict(GENC, bak=(.15, .05), kas=.2, cat=.3, goz=gz), t=t, h=70)
    else:
        q = t-A-.42; gz = .15+.7*sm(q, .3, .42)-1.6*sm(q, 1.0, 1.14)+1.5*sm(q, 1.7, 1.84); atli(b, 'bayezid', 0, 762, .92, 1, 0, 0, at_=dict(bas=.06+.05*hu, boyun=.05+.10*math.sin(t*1.3), kulak=.4, goz=1.*kirp_goz(t, A+1.7), kuyruk=.3*hu, yele=SIYAH), ifade=dict(bak=(gz, .1), kas=.45, cat=.35, goz=1.05*kirp_goz(t, A+1.3, A+2.9)), bin=dict(pelerin=KOYUY, ruz=.6), t=t)
    b.restore(); b.restore()
def l5_isik(t): return TURUN
KES_C = .62                                                                           # küçük çadırdan büyüğüne eriyerek değil, atılıp keserek geçilir
def sahne(t, S):
    Tg, Tl, Tb, T5 = T_goz(), T_l4(), T_boya(), T_l5(); b = Bez(S)
    if t < Tg-.35: l1(b, t); return b, l1_isik(t), None
    if t < Tg+.15:                                                                        # otağın duvarı kareyi doldurur
        l1(b, t); f = Bez(S, saydam=True); cam = serit_ciz(f, t); a = sm(t, Tg-.35, Tg+.15); b.kat(a); b.koy(f.resim(), 0, 0, S); b.restore(); return b, harman(l1_isik(t), serit_isik(t, cam), a), None
    if t < Tl+.42 or (YT[0] is not None and t < Tl+KES_C): cam = serit_ciz(b, t); return b, serit_isik(t, cam), None
    if t < Tl+.80 and YT[0] is None: serit_ciz(b, t); f = Bez(S, saydam=True); l4(f, t); b.kat(sm(t, Tl+.42, Tl+.78)); b.koy(f.resim(), 0, 0, S); b.restore(); return b, KOS, None
    if t < Tb: l4(b, t); return b, l4_isik(t), None
    if t < T5:
        cam = l4_cam(t); l4(b, t, atli_=False); g = Bez(S); l4(g, t, True, False); m, o = boya_alan(t, S, cam); A = karistir(b.dizi(), g.dizi(), m); A[0] = np.clip(A[0].astype(np.float32)*(1-.30*o[..., None]*np.array([.35, .8, 1., 0], np.float32)), 0, 255).astype(np.uint8)     # ıslak ön kenar koyudur
        u = Bez(S, saydam=True); u.save(); kamera(u, *cam); bekleyen(u, t); u.restore(); return ustune(A, u), harman(l4_isik(t), TURUN, sm(t, Tb+.6, Tb+3.4)), None
    l5(b, t); return b, TURUN, None
kare = kareci(sahne)
def olay():
    T = T0(); w = yikan(0); A = T_at(); return [(T+.2, 'iplik akar', .5, .8), (T+1.1, 'bez iner', .6, .7)]+[(T+1.3+.18*i, 'yama oturur', .5, .15) for i in range(7)]+[(kel('L01', 'Osmanlı'), 'kalabalık sevinir', .5, 1.4), (T_goz()-.5, 'kandil yanar', .4, .6), (T_bay()+.2, 'bez savrulur', .3, .7), (kel('L02', 'Biri')-.7, 'sırma şıkırtı', .4, .5), (T_yak()+.1, 'dere', .6, 5.5), (kel('L02', 'öteki')+.8, 'at içer', .3, 2.), (T_l3()+.1, 'koşan adım', .5, 1.2), (w[1]-.1, 'su çarpar', .6, .6), (T_l4()+.1, 'rüzgâr koşar', .5, 1.), (z_('L04')-.3, 'kapı bezi açılır', .5, .4), (z_('L04')+1.0, 'kapı bezi kapanır', .7, .5), (T_son(), 'kandil söner', .5, .3), (T_boya(), 'boya yürür', .7, 3.8), (T_boya()+1.9, 'geniş nefes', .8, 3.), (A, 'dönüş', .4, .4), (A+.5, 'mızraklar dikilir', .5, 1.4)]
__all__ = [n for n in globals() if not n.startswith('__')]
