"""D03 ve E03-E05: Timur'un kozu, Hindistan, su tası, fil anı, otuz iki."""
from mekan import *; import s_a, s_c
from s_c import konus
z_ = lambda i: Z[i][0]
TIM = dict(y=dict(sakal=rgb('8c4a2c'), sakalt='kisa', sboy=.75, biyik=1.3, ten=rgb('c98f64'), en=1.14, burun=.9, goz=.72, cat=.4, yas=.8, tohum=9), kaf=rgb('1d3a44'), kusak=ALTIN)
def bork(c, tas=True, col=rgb('e9dfca'), kurk=rgb('4a2c1c')): kulah(c, -4, -62, col, kurk, uc=.80, en=92); (c.parca(daire(18, -78, 13), ALTIN, 'sirma', 24, 9, 8), c.parca(daire(18, -78, 8), NAR, 'atlas', 30, 6, 6)) if tas else None
# ---- eşya
def alev(b, x, y, s, t, tohum=1, a=1.):
    """Kat kat saten dil; içi sarı."""
    if a <= .02: return
    b.isik(daire(x, y-40*s, 120*s*a), (255, 150, 50), .40*a, 50*s); r = _r(95, tohum); f = r.uniform(0, 6)
    for k, (c, w, h) in enumerate(((rgb('d8361f'), 62, 190), (rgb('f2842a'), 44, 140), (rgb('ffd257'), 26, 88))):
        for j in range(3 if k < 2 else 2):
            q = (j-1)*w*.62 if k < 2 else (j-.5)*w*.7; hh = h*s*a*(.72+.28*math.sin(t*9+f+j*2.1+k))*(1 if j == 1 or k == 2 else .74); e = 16*s*math.sin(t*7+f+j*1.7+k*.8); W_ = w*s*.55*a; b.parca(egri([(x+q*s-W_, y+4, 's'), (x+q*s-W_*1.05+e*.2, y-hh*.35), (x+q*s-W_*.2+e*.7, y-hh*.72), (x+q*s+e*1.5, y-hh, 's'), (x+q*s+W_*.55+e*.6, y-hh*.62), (x+q*s+W_*1.05+e*.2, y-hh*.30), (x+q*s+W_, y+4, 's')]), c, 'atlas', 60+8*k, 14, 9, aci=1.57)
def odun(b, x, y, s=1., tohum=1):
    r = _r(96, tohum); b.save(); b.tasi(x, y); b.olc(s)
    for i in range(9): dx, dy = (i % 5-2)*20+r.uniform(-4, 4)+(10 if i > 4 else 0), -(i//5)*26-r.uniform(0, 6); a = r.uniform(-.10, .10); L = r.uniform(74, 96); c = (rgb('8a5a34'), rgb('6e4426'), rgb('a06c40'))[i % 3]; Q = [(dx-L*math.cos(a), dy-L*math.sin(a)), (dx+L*math.cos(a), dy+L*math.sin(a))]; b.parca(serit(ornek(Q, 6), 23), c, 'iplik', 30+i, 9, 9, aci=a); b.parca(daire(*Q[1], 11.5), rgb('d9b483'), 'bez', 36+i, 5, 4); b.dikis(daire(*Q[1], 6), rgb('9a6a3c'), 6, 5, 1.8)
    for z in (-1, 1): b.kordon(egri([(z*44-6, 18), (z*46, -20), (z*42, -62)], False), KEMIK, 7, h=4, met=0)
    b.restore()
def deve(b, x, y, s=1., yon=1, faz=0., yur=1., col=rgb('c89a5c'), t=0., yuk=0., atesli=0., tohum=1, kos=0., goz=1.):
    """Sağa bakar; (x,y) ayaklar. yuk: 0-1 odun yükü yerine oturur; atesli: alev boyu."""
    b.save(); b.tasi(x, y-12*abs(math.sin(faz))*(.4*yur+kos)); b.olc(s*yon, s); K = kar(col, (50, 20, 20), .40); L = kar(col, (255, 236, 200), .30)
    def ayak(kx, ky, f, on, uzak):
        A = (.32+.40*kos)*yur; q = math.sin(f)*A; g = max(0, math.cos(f))*yur; L1, L2 = 104, 100; a1 = q+(0 if on else -.10); k = (kx+L1*math.sin(a1), ky+L1*math.cos(a1)); a2 = a1+(-.7*g if on else -.9*g)+(.02 if on else .14); m = (k[0]+L2*math.sin(a2), min(-10, k[1]+L2*math.cos(a2))); bacak(b, [(kx, ky-14), k, m], [66 if not on else 52, 34, 22, 26], K if uzak else col, kar(col, SIYAH, .5), 2 if uzak else 8)
    ayak(-96, -196, faz+math.pi, 0, 1); ayak(110, -196, faz+math.pi*1.5, 1, 1); b.ip(egri([(-150, -270), (-178, -220), (-172, -160-10*math.sin(t*5))], False), K, 9, 1., 6); killar(b, [(-176, -170), (-168, -168)], [(-186, -120), (-162, -118)], ton4(K), 14, 3, 2.6)
    Hy = 10*math.sin(faz*2)*yur; Q = ornek([(112, -262), (196, -222), (246, -262+Hy*.5), (256, -346+Hy), (286, -412+Hy)], 30); b.parca(serit(Q, np.linspace(104, 44, 30)), col, 'kece', 6, 30, 18); r = _r(97, tohum); b.ip(demet(Q[3:22]+[-4, 26], Q[3:22]+[-12, 62], 60, r, .02, (.6, 1.1), 4), K, 2.6, .9, 2.)
    G = egri([(-150, -230), (-168, -290), (-120, -338), (-66, -372), (-26, -436), (14, -440), (52, -376), (110, -334), (160, -296), (164, -236), (110, -196), (0, -186), (-96, -196)]); b.parca(G, col, 'kece', 9, 76, 40, ton=('r', 0, -380, 220, L)); b.ip(demet(ornek([(-40, -410), (0, -440), (36, -406)], 12), ornek([(-54, -380), (0, -396), (54, -374)], 12), 70, r, .02, (.6, 1.1), 5), K, 2.6, .8, 2.)
    ayak(-104, -196, faz, 0, 0); ayak(116, -196, faz+math.pi*.5, 1, 0)
    p = egri([(-96, -350, 's'), (0, -400), (92, -340, 's'), (104, -214, 's'), (0, -192), (-104, -214, 's')]); b.parca(p, rgb('a4342a'), 'kadife', 16, 30, 16, pay=4); b.kordon(p, ALTIN, 6); [gunes_(b, -58+58*i, -262, 20, ALTIN, LACI, 10, 26) for i in range(3)]; sacak(b, [(-104, -214), (0, -192), (104, -214)], ALTIN, 24, 24, tohum)
    b.save(); b.tasi(290, -424+Hy); b.don(.05*math.sin(faz)+(-.22 if kos > .3 else .04)); [b.parca(egri([(-16+dx, -18, 's'), (-26+dx, -44), (-10+dx, -52, 's'), (0+dx, -22, 's')]), c, 'kece', h, 8, 6) for dx, c, h in ((8, K, 8), (0, col, 14))]; p = egri([(-30, 12), (-24, -20), (8, -34), (42, -26), (84, -10), (104, 8), (104, 26), (88, 36), (50, 36), (14, 40), (-18, 38)]); b.parca(p, col, 'kece', 12, 26, 18, ton=('r', 30, -10, 90, L)); b.boya(egri([(76, -6), (106, 8), (104, 32), (74, 32)]), (90, 50, 30), .35, 8); b.ip(egri([(62, 30), (84, 22), (104, 24)], False), K, 3., 1., 1.2, .4); b.ip(egri([(88, 2), (96, 6), (94, 12)], False), SIYAH, 3.4, .9, 1.)
    o = goz; e = egri([(12, -10, 's'), (22, -10-10*o), (36, -8-6*o), (42, 0, 's'), (26, 6)]); b.parca(e, (250, 236, 206) if o > 1.05 else rgb('3a2016'), 'atlas', 18, 6, 5, dokuH=0); b.C.drawCircle(30, -6, 6.4, _p(Color=renk((36, 16, 12)))); b.C.drawCircle(28, -9, 2.2, _p(Color=renk((255, 250, 235)))); b.ip(egri([(8, -9), (22, -14-9*o), (38, -11-6*o), (47, 1)], False), (26, 12, 12), 4.4, 1., 1.6, .3); [b.kordon(egri(q, False), KIZIL, 6, met=0, h=3) for q in ([(-6, -28), (4, 4), (4, 40)], [(4, 4), (50, 4), (66, 34)])]; b.parca(daire(4, 4, 7), ALTIN, 'sirma', 24, 5, 5); b.restore()
    if yuk > 0: k = 1-yuk; b.save(); b.tasi(0, -430-420*k); b.olc(1+.08*math.sin(math.pi*min(1, yuk)), 1); odun(b, 0, 0, 1.12, tohum); b.restore(); (alev(b, 0, -466, 1.25*(1+.25*kos), t, tohum, atesli) if atesli > 0 else None)
    b.restore()
def palmiye(b, x, y, s=1., t=0., tohum=1, eg=.12):
    r = _r(98, tohum); b.save(); b.tasi(x, y); b.olc(s); Q = ornek([(0, 0), (30*eg*4, -180), (110*eg*4, -400), (170*eg*4, -520)], 26); b.parca(serit(Q, np.linspace(46, 26, 26)), rgb('8a5e3a'), 'iplik', 12, 16, 12, aci=1.4); [b.ip(yol([tuple(Q[i]+[-16, 6]), tuple(Q[i]+[0, -3]), tuple(Q[i]+[16, 6])]), rgb('5a3822'), 4, .9, 2.6) for i in range(2, 25, 2)]; T = Q[-1]
    for i, a in enumerate((-2.9, -.25, -2.45, -.7, -2.0, -1.1, -1.55)):
        a += .05*math.sin(t*1.5+i); L = r.uniform(210, 270); d = np.array([math.cos(a), math.sin(a)]); E_ = T+d*L*.75+[0, 90+60*abs(d[0])]; M = T+d*L*.55; P = ornek([tuple(T), tuple(M), tuple(E_)], 22); p = serit(P, np.interp(np.linspace(0, 1, 22), [0, .3, 1], [16, 62, 6])); c = (rgb('3f7a45'), rgb('2f6a48'), rgb('58904a'))[i % 3]; b.parca(p, c, 'atlas', 18+3*i, 16, 9, aci=a); b.dikis(yol(P[1:-1]), kar(c, KEMIK, .4), 12, 7, 3.); [b.ip(yol([tuple(P[j]), tuple(P[j]+[8*z, 24])]), kar(c, SIYAH, .35), 2.2, .7, 1.) for j in range(4, 20, 2) for z in (-1, 1)]
    [b.parca(daire(T[0]+k*20, T[1]+18+6*abs(k), 14), rgb('b5652c'), 'kadife', 46, 12, 11) for k in (-1, 0, 1)]; b.restore()
def suvari(b, x, y, s, yon, faz, yur, kos, sah, t, i=0, goz=.95, el_=0.):
    kf = (rgb('5a7a3c'), rgb('8a4a66'), rgb('c07a2c'))[i % 3]; yk = (dict(sakal=rgb('2a1c18'), sakalt='yok', biyik=1.2, ten=rgb('c08a5c'), en=1.12, tohum=31), dict(sakal=rgb('6a4a30'), sakalt='sivri', sboy=.4, ten=rgb('d6a274'), en=.94, burun=1.3, tohum=32), dict(sakal=rgb('8a7f74'), sakalt='kisa', ten=rgb('b57c52'), en=1.04, yas=.7, tohum=33))[i % 3]
    b.save(); b.tasi(x, y); b.olc(s*yon, s); b.tasi(-110, 0); b.don(-sah); b.tasi(110, 0); at(b, 0, 0, 1, 1, faz, col=(KIR, AL, YAGIZ)[i % 3], yele=(rgb('6a5a50'), SIYAH, rgb('14101a'))[i % 3], yur=yur, kos=kos, t=t, ortu=(KIZIL, LACI, ZEYTIN)[i % 3], goz=goz, kulak=.9*(goz > 1), agiz=.8*(goz > 1), boyun=.1-.2*sah, tohum=i+3, dizgin=(LACI, KIZIL, HARDAL)[i % 3]); b.tasi(0, -4*abs(math.sin(faz))*yur-14*kos*abs(math.sin(faz))); binici(b, dict(yk, goz=1.+.35*(goz > 1), agiz=.7*(goz > 1), kas=.8*(goz > 1), bak=(.7, -.2)), lambda c: bork(c, False, (KIREM, rgb('d8c49a'), rgb('8f3a30'))[i % 3]), kaf=kf, kusak=HARDAL, faz=faz, t=t, egil=.18*sah, kol_=((26, 66), (88, 92-40*el_))); b.restore()
# ---- örtünün altındaki koz
def T_k(): return z_('D03')-1.0
def T_hi(): return kel('D03', 'Birkaç')+.10
FX, FY, FS = 1290, 962, .84
def _k_arka(b):
    gok(b, 420, -500, rgb('3f8f94'), rgb('f0c27a'), 34, None, 16, tohum=12, ton=.08); P = [(-80, 700), (420, 650), (980, 700), (1500, 640), (2000, 690)]; q = tepe(b, P, rgb('6c8a72'), h=6, kabH=18); tarla(b, q, P, 51, rgb('7f9a6c'), rgb('4f7f7a'), 9, 150, .8, .25)
    [cadir(b, x, y, s, c, .5, i) for i, (x, y, s, c) in enumerate(((120, 705, .55, FIL), (330, 690, .48, KIZIL), (1800, 690, .6, rgb('1d3a44')), (610, 706, .40, HARDAL)))]; [bulut(b, x, y, s, rgb('f7dcb0'), .5, tohum=i+70, ic=rgb('fff2d0'), en=1.4, h=6) for i, (x, y, s) in enumerate(((330, 260, 1.2), (1560, 190, 1.0)))]
    P = [(-80, 860), (500, 830), (1100, 850), (1500, 834), (2000, 850)]; q = tepe(b, P, rgb('b58a4a'), h=20, kabH=28); tarla(b, q, P, 52, rgb('c2964f'), rgb('8f8a48'), 8, 170, .85, .25); ot(b, np.linspace(10, 1910, 18)+30*np.sin(np.arange(18)*2.1), 1064, 1.2, rgb('7d7a38'), 8)
def _ortu(b, t):
    """Kocaman bir şeyin üstüne atılmış örtü; soluk alıp veriyor."""
    n = .5+.5*math.sin(t*2.2); w = 10*n; X, Y, s = FX, FY, FS; F = lambda x, y: (X+x*s, Y+y*s); P = [F(-700, 6)+('s',), F(-676-w, -190), F(-628-w, -350), F(-560, -520), F(-470, -690-w), F(-340, -800-w), F(-262, -762-w), F(-214, -790), F(-206, -950-w)+('s',), F(-132, -962-w), F(-88, -1042-w), F(-40, -966-w), F(40, -958-w), F(98, -966-w), F(146, -1040-w), F(190, -958-w), F(300, -940-w)+('s',), F(318, -770), F(362, -716), F(452+w, -600), F(520+w, -330), F(560+w, 6)+('s',)]
    k = sm(t, T_k()+1.45, T_k()+1.9)*(1-sm(t, T_hi()-.25, T_hi()))                                  # örtünün altından bir uç görünür
    if k > 0: b.save(); b.kirp(yol([(0, 0), (W, 0), (W, FY+6), (0, FY+6)], True)); hortum(b, [F(-560, -40), F(-690-60*k, -30), F(-760-60*k, -62-20*math.sin(t*6)), F(-764-70*k, -118-26*math.sin(t*6))], 66*s, 40*s, DERI, 120); b.restore()
    p = egri(P[:-1]+[P[-1]]+[(X+q*s, Y+(18+10*(i % 2))*s) for i, q in enumerate(range(480, -700, -80))]); b.C.save(); b.C.restore(); b.parca(p, rgb('6e2a5c'), 'kadife', 40, 120, 70, pay=8, ton=('r', *F(-100, -800), 700*s, rgb('a04a7a')))
    for q in ([(-340, -800), (-420, -500), (-560, 0)], [(-240, -770), (-270, -420), (-360, 10)], [(-196, -940), (-176, -560), (-190, 10)], [(-86, -1020), (-60, -620), (-70, 10)], [(146, -1020), (120, -620), (110, 10)], [(290, -930), (262, -560), (240, 10)], [(330, -720), (380, -400), (420, 10)], [(-470, -680), (-580, -400), (-650, -20)]): (b.kivrim([F(x+w*.4*math.sin(x), y) for x, y in q], 70, 60, p), b.save(), b.kirp(p), b.boya(serit(ornek([F(x+46+w*.4*math.sin(x), y) for x, y in q], 20), np.linspace(18, 74, 20)), (34, 6, 34), .42, 20), b.boya(serit(ornek([F(x-34+w*.4*math.sin(x), y) for x, y in q], 20), np.linspace(10, 40, 20)), (214, 130, 190), .30, 14), b.restore())
    b.kabart(egri([F(-470, -640), F(-390, -700), F(-330, -640), F(-390, -560)]), 14, 24, p); K = [F(-694, -26)]+[F(q, -8+10*math.sin(i*1.3)) for i, q in enumerate(range(-600, 560, 80))]; b.kordon(egri(K, False), ALTIN, 9, h=5); b.kordon(egri([(x, y-24) for x, y in K], False), ALTIN, 6, h=4); sacak(b, K, ALTIN, 26, 80, 7); [gunes_(b, *F(x, y), 34, ALTIN, KIZIL, 12, 90) for x, y in ((-420, -300), (-190, -300), (60, -330), (300, -300), (50, -850), (-250, -560), (190, -580))]
def koz(b, t):
    v = sm(t, T_k(), T_hi()+.6); b.save(); kamera(b, lerp(1000, 960, v), lerp(560, 540, v), lerp(1.10, 1.0, v)); bas(b, 'karka', _k_arka, pay=70); K = TIM; e = sm(t, T_hi()-.55, T_hi()-.05); adam(b, 440, 1010, 1.12, 1, K['kaf'], faz=.3, yur=0., kusak=K['kusak'], yuzk=dict(K['y'], bak=(lerp(-.1, .85, sm(t, T_k()+1.5, T_k()+1.75)), -.1), kas=.4*e, gul=.5*e), baslik=lambda q: bork(q), kol1=((-30, 74), (-6, 132)), kol2=((62, 30), (126, -6-46*e)), t=t); _ortu(b, t); b.restore()
KOZ = isik_((-.50, -.72, .55), (1.20, .98, .70), (.28, .30, .36), (.12, .08, .05), [], (420, 300, 1600, ((255, 220, 150), (240, 170, 110), (70, 110, 130)), (0, .4, 1), .7), 1.0, ruz=.7)
# ---- Hindistan
def T_ka(): return kel('D03', 'Sonra')-.30
def _i_arka(b):
    gok(b, 1300, -480, rgb('e8b23a'), rgb('f8e29a'), 34, None, 17, tohum=13, ton=.07); b.parca(daire(1010, 210, 96), rgb('fff0b0'), 'atlas', 3, 50, 10); b.dikis(daire(1010, 210, 82), rgb('fffbe0'), 12, 10, 3.6)
    for i, (x0, x1, y) in enumerate(((-90, 420, 560), (420, 760, 600), (1500, 2010, 580))):                                                      # kum taşından eğik sur
        p = yol([(x0+26, y), (x1-26, y), (x1+20, 780), (x0-20, 780)], True); b.parca(p, rgb('c8694a'), 'keten', 7, 30, 18, dokuH=.5); [b.parca(egri([(x, y+6, 's'), (x, y-22), (x+20, y-44), (x+40, y-22), (x+40, y+6, 's')]), rgb('d67c58'), 'keten', 8, 9, 7) for x in np.arange(x0+34, x1-60, 58)]; [b.dikis(yol([(x0+20, y+40+j*44), (x1-20, y+40+j*44)]), rgb('8f4230'), 24, 9, 2.8, .8) for j in range(4)]
    P = [(-80, 770), (420, 740), (980, 770), (1500, 736), (2000, 770)]; q = tepe(b, P, rgb('8fa03e'), h=12, kabH=22); tarla(b, q, P, 61, rgb('a0a848'), rgb('5f8a48'), 9, 160, .85, .22); palmiye(b, 90, 800, .86, 0, 1, .10); palmiye(b, 1850, 800, .95, 0, 2, -.10); palmiye(b, 660, 780, .6, 0, 3, .08)
    P = [(-80, 880), (500, 850), (1100, 868), (1500, 850), (2000, 870)]; q = tepe(b, P, rgb('d0a24a'), h=24, kabH=28); tarla(b, q, P, 62, rgb('d8ac54'), rgb('a89a44'), 8, 190, .85, .22)
def _i_on(b): ot(b, np.linspace(0, 1920, 20)+34*np.sin(np.arange(20)*2.7), 1074, 1.5, rgb('5f8a3a'), 9, 0., rgb('e0563c'))
def donus(t, a, d=.20): u = ln(t, a, a+d); c = math.cos(math.pi*u); return math.copysign(max(.42, abs(c)), c)     # kâğıt inceliğine inmez
def adim_i(t): return [q for q in np.arange(T_hi()+1.0, kel('D03', 'üstlerine')+.2, .92)]
def hint(b, t):
    T, K_, O, A_, R = T_hi(), kel('D03', 'Atları')-.05, kel('D03', 'O da')-.1, kel('D03', 'ateşe'), kel('D03', 'üstlerine')-.05; v = sm(t, T, K_); w = sm(t, O-.2, O+1.); q = sm(t, R, R+1.4); b.save(); kamera(b, lerp(lerp(1000, 960, v), 900, w)+110*q, lerp(lerp(560, 540, v), 560, w), lerp(lerp(1.12, 1.0, v), 1.10, w)); bas(b, 'iarka', _i_arka, pay=90)
    kac = max(0, t-R-.45); ko = sm(t, R+.30, R+.7); X = lerp(FX+30, FX-60, ln(t, T+.4, K_+.8)); kx = donus(t, R+.30); f = t*lerp(1.7, 6.5, ko)
    # arkadaki fil
    fil_yan(b, 1800-20*ln(t, T, R)+900*kac**1.3, 890, .58*1, 1, 0) if False else None
    b.save(); b.tasi(1790+760*kac**1.25, 880); b.olc(donus(t, R+.38), 1); fil_yan(b, 0, 0, .56, 1, f+1.2, kulak=.5*math.sin(t*2.6+1), t=t, tohum=5, ortu=rgb('2f6a5a'), kuleb=rgb('8a2a3a'), goz=1+.4*ko, okcu=None); b.restore()
    ka = sm(t, K_-.1, K_+.2)*(1-sm(t, K_+.9, K_+1.5)); h0 = [(-440, -560), (-545, -500), (-600, -380), (-590, -240), (-540, -160), (-500, -190)]; h1 = [(-440, -560), (-560, -540), (-660, -590), (-700, -690), (-660, -790), (-590, -800)]; hx = max(ka, .9*ko); hr = [(lerp(a[0], c[0], hx)+8*math.sin(t*3+i), lerp(a[1], c[1], hx)) for i, (a, c) in enumerate(zip(h0, h1))]
    b.save(); b.tasi(X+840*kac**1.25, FY); b.olc(kx, 1); fil_yan(b, 0, 0, FS, 1, f, hort=hr, agiz=.9*hx, kulak=.35*math.sin(t*2.4)+.6*hx, t=t, tohum=1, goz=1+.45*ko, bas=-.06*ka); b.restore()
    # süvariler ürker
    for i, (x, y, s) in enumerate(((640, 905, .60), (400, 950, .68), (150, 1005, .76))):
        a = K_+.10*i; c = max(0, t-a-.62); sh = .50*sm(t, a, a+.32)*(1-sm(t, a+.45, a+.75)); g = sm(t, a+.5, a+.8); X_ = x-760*c**1.4
        if X_ > -420: b.save(); b.tasi(X_, y); b.olc(donus(t, a+.45), 1); suvari(b, 0, 0, s, 1, t*(1.2+8*g)+i, max(.18, g), g, sh, t, i, 1.0 if t < a else 1.25); b.restore()
    # develer
    if t > O:
        for i, (x, y, s, c) in enumerate(((620, 905, .74, 'c89a5c'), (300, 960, .86, 'b8824a'), (-20, 1020, .96, 'd8b070'))):
            g = 1-(1-ln(t, O+.05*i, O+1.0+.05*i))**2; X_ = lerp(-560-160*i, x, g)+(690+30*i)*max(0, t-R-.05*i)**1.35; ks = sm(t, R, R+.3); od = kel('D03', 'odun')-.15+.13*i; yk = yay(t, od, od+.42, 1.3); deve(b, X_, y, s, 1, t*lerp(5, 11, ks)+i*1.4, max(ks, 1-g if g < 1 else .06), rgb(c), t, yk, sm(t, A_+.10*i, A_+.45+.10*i), i+1, ks, 1+.4*sm(t, A_, A_+.2))
    for i in range(5):                                                                   # kaçanların tozu
        u = t-R-.35-.16*i
        if u > 0: bulut(b, 1050+170*i+130*u, 985-10*i, .5+.7*sm(u, 0, .8), rgb('f2d488'), .85*sm(u, 0, .25), tohum=i+80, ic=rgb('fff2c4'), h=60)
    b.restore(); bas(b, 'ion', _i_on, pay=20)
def hint_isik(t):
    A_, R = kel('D03', 'ateşe'), kel('D03', 'üstlerine')-.05; u = sm(t, A_, A_+.5); L = dict(OGLE); L['arka'] = (1010, 210, 1500, ((255, 246, 190), (255, 210, 110), (200, 130, 60)), (0, .4, 1), .75)
    if u > 0: x = 300+690*max(0, t-R)**1.35; L['nok'] = [(x+k, 430, 220, 420, tuple(v*u*(1+.15*math.sin(t*17+k)) for v in (1.1, .46, .12))) for k in (0, 330)]
    return L
# ---- su tası: fil kafilesi tasın kuşağına dönüşür
RX, RY = 520., 104.
def _tas(th, v): k = v/470.; w = RX*(1-.42*max(0, k)**2.0); return w*math.sin(th), v+RY*(1-.45*k)*math.cos(th)
def kusak_(v0, v1, a=1.571): A = np.linspace(-a, a, 41); return yol([_tas(q, v0) for q in A]+[_tas(q, v1) for q in A[::-1]], True)
def cizgi_(v, a=1.44): return yol([_tas(q, v) for q in np.linspace(-a, a, 41)])
def kase(b, t, yuru, H_=(), ay_=0.):
    """(0,0) ağız elipsinin ortası. yuru: kuşaktaki kafilenin yolu (rad); H_: su halkalarının yaşları."""
    b.parca(yol([(-190, 440), (190, 440), (230, 520), (-230, 520)], True), rgb('8a5a22'), 'sirma', 20, 26, 14); b.parca(skia.Op(kusak_(0, 470), daire(0, 0, RX, RY), skia.PathOp.kUnion_PathOp), rgb('24407e'), 'kadife', 30, 120, 60)
    B_ = kusak_(56, 250); b.parca(B_, rgb('e58a3c'), 'atlas', 34, 30, 6, ton=(0, 120, 0, 340, rgb('ffd27a'))); b.save(); b.kirp(B_); b.parca(kusak_(196, 262), rgb('6a5a34'), 'kece', 36, 14, 8); b.parca(kusak_(212, 262), rgb('8a7a3e'), 'kece', 37, 10, 5); [b.dikis(cizgi_(v), rgb('c8b060'), 8, 6, 1.8, .8, 1.) for v in (224, 236)]; x, y = _tas(.16, 96); b.parca(daire(x, y, 20), rgb('ffe9a0'), 'atlas', 36, 14, 4)
    r = _r(99); mizrak(b, [_tas(q, 0)[0] for q in np.linspace(-1.2, 1.2, 90)], 300, 246, rgb('7a4226'), 1.1, rgb('f6dca0'), 5, .04) if False else None
    dt = .262; n0 = int(math.floor((yuru-1.3)/dt))
    for i in range(n0, n0+11):
        th = i*dt-yuru
        if abs(th) < 1.30: x, y = _tas(th, 212); x2, y2 = _tas(th+.05, 212); b.save(); b.tasi(x, y); b.don(math.atan2(y2-y, x2-x)); b.olc(max(.25, math.cos(th)), 1); q = yuru*30+i*1.7; fil_yan(b, 0, 0, .108, 1, q, hort=[(-440, -560), (-530, -500), (-600, -420), (-660, -350), (-712, -300), (-728, -262)], kulak=.4*math.sin(q*.8), t=t, tohum=i % 5+1, ortu=(KIZIL, LACI, rgb('6e2a5c'), ZEYTIN)[i % 4], kuleb=(LACI, rgb('8a2a3a'), HARDAL, KIZIL)[i % 4]); b.restore()
    b.restore(); [b.kordon(cizgi_(v), ALTIN, w, h=5) for v, w in ((52, 9), (254, 9), (36, 5), (272, 5))]; [gunes_(b, *_tas(q, 330), 26*math.cos(q)+2, ALTIN, KIZIL, 12, 60) for q in np.linspace(-1.1, 1.1, 7)]
    b.parca(daire(0, 0, RX, RY), rgb('17295a'), 'kadife', 60, 20, -10); W_ = daire(0, 10, RX*.93, RY*.86); b.parca(W_, rgb('3f86a8'), 'atlas', 58, 30, 6, ton=('r', -120, -10, 420, rgb('ffcf86'))); b.save(); b.kirp(W_)
    for a in H_:
        if 0 <= a < 1.3:
            for j in range(3):
                q = a*1.5-.22*j
                if q > 0: k = q*RX*.9; g = math.exp(-a*1.9); p = daire(0, 10, max(4, k), max(1, k*RY/RX*.93)); b.kordon(p, rgb('e8f6fa'), 7*g+1, a=min(1, g*1.3), h=7*g, met=.3)
    b.dikis(egri([(-300, 6), (-180, -20), (-40, -26)], False), rgb('d8f0f4'), 22, 14, 4, .8); b.restore(); b.kordon(daire(0, 0, RX, RY), ALTIN, 15, h=7); b.kordon(daire(0, 3, RX*.94, RY*.88), rgb('c98a2c'), 6, h=3)
# ---- Ankara ovası, öğleden sonra
KX, KY, KK = 352, 806, .45
def T_ge(): return kel('D03', 'götürdü', True)-.15
def T_ge1(): return z_('E03')+.15
def t_dus(): return z_('E04')-1.0
def t_boru(): return kel('E04', 'getirmiş', True)+.10
def gum(): d = t_dus(); return [T_ge1()+.10, T_ge1()+.85, d-.42, d+.30, d+1.0]
GX, GY = 770, 330
def _e_arka(b):
    gok(b, 1000, -420, rgb('d9742c'), rgb('f0ab44'), 34, None, 17, tohum=2, ton=.07); b.parca(daire(GX, GY, 150), rgb('f7cf6c'), 'bez', 3, 60, 8, kal=.6); b.dikis(daire(GX, GY, 132), rgb('fff0c0'), 14, 12, 4)
    P = [(-520, 660), (-60, 640), (300, 600), (700, 640), (1100, 590), (1500, 600), (1980, 560), (2300, 570)]; q = tepe(b, P, rgb('c4713a'), h=4, kabH=14); tarla(b, q, P, 3, rgb('d08a44'), rgb('b4683a'), 11, 150, .8, .20); mizrak(b, np.linspace(-500, 1160, 74), 650, 490, rgb('6e3226'), 4, rgb('e8c58a'), 3, .04, (rgb('a03030'), rgb('d58a34')))
def _e_fil(i): return lambda b: (fil_on(b, *((70, 540, .36), (480, 600, .27), (1180, 560, .30))[i], tohum=(4, 5, 7)[i]), b.pusla(rgb('e8a052'), .50))
TOZ = [((-330, 830, 1.2), (120, 800, 1.0), (640, 780, 1.0), (1100, 770, .9), (1560, 800, 1.1), (1990, 780, 1.1)), ((-120, 1010, 1.4), (760, 1000, 1.5), (1180, 980, 1.3), (1700, 1000, 1.4)), ((1500, 1130, 1.5), (1890, 1090, 1.5), (1120, 1190, 1.4))]
def _e_toz(k): return lambda b: [bulut(b, x, y, s, (rgb('e9ab60'), rgb('eeb66a'), rgb('f3c47c'))[k], (.84, .86, .88)[k], tohum=i+4*k, ic=(rgb('f8dca0'), rgb('fbe2ac'), rgb('fff0c8'))[k], h=(14, 26, 60)[k]) for i, (x, y, s) in enumerate(TOZ[k])]
def _e_sis(b): [bulut(b, x, y, s, rgb('f0b468'), .93, tohum=i+30, ic=rgb('fbdca0'), h=20, en=1.2) for i, (x, y, s) in enumerate(((1250, 420, 1.7), (1750, 380, 1.7), (1500, 640, 2.0), (1000, 650, 1.3), (1950, 720, 1.6)))]
H_SAR = [(-440, -560), (-552, -520), (-660, -560), (-722, -680), (-696, -800), (-600, -836), (-560, -776)]
H_KOK = [(-440, -560), (-500, -470), (-580, -436), (-650, -456), (-696, -505), (-706, -556), (-684, -600)]
H_YUK = [(-440, -560), (-530, -560), (-600, -630), (-640, -730), (-690, -820), (-750, -850), (-800, -826)]
def ara(A, C, u): return [(lerp(a[0], c[0], u), lerp(a[1], c[1], u)) for a, c in zip(A, C)]
def parmak(b, x, y, zz):
    """Tasın karnını saran dört parmak ve başparmak."""
    T = KIM['bayezid']['y']['ten']; b.save(); b.tasi(x, y); b.olc(-zz, 1); b.parca(egri([(-70, 0), (-52, -30), (-16, -22), (2, 14), (0, 66), (-34, 88), (-66, 74), (-78, 36)]), T, 'ten', 98, 26, 14)
    for i in range(4): p = egri([(-24, -4+20*i), (20, -7+20*i), (44-4*abs(i-1.2), -3+20*i), (50-4*abs(i-1.2), 5+20*i), (42-4*abs(i-1.2), 13+20*i), (16, 14+20*i), (-24, 14+20*i)]); b.parca(p, T, 'ten', 104+i, 10, 8); b.ip(egri([(-8, 15+20*i), (20, 15+20*i), (42-4*abs(i-1.2), 13+20*i)], False), kar(T, (92, 34, 22), .7), 2.6, .8, 1.2)
    p = egri([(-58, -14), (-40, -44), (-10, -62), (10, -60), (12, -46), (-8, -34), (-22, -8)]); b.parca(p, T, 'ten', 112, 12, 9); b.ip(egri([(-22, -8), (-8, -34), (12, -46)], False), kar(T, (92, 34, 22), .7), 2.4, .7, 1.); b.restore()
def ova(b, t):
    ara_ = 'E02' in Z; T0, T1, D, B = T0b() if ara_ else T_ge(), T_ge1(), t_dus(), t_boru(); u = sm(t, T0, T1); y0 = KY+KK*_tas(0, 150)[1]; eg = 1-u if ara_ and t >= T0 else 0.; z0, z1 = (2.973/KK if eg > 0 else 5.75/KK), 1.52; z = math.exp(lerp(math.log(z0), math.log(z1), u)); w = (1/z-1/z0)/(1/z1-1/z0); cx, cy = lerp(KX, 372, w), lerp(KY if eg > 0 else y0, 640, w); g = sm(t, D+.62, D+2.0); z = lerp(z, 1., g); cx, cy = lerp(cx, 960, g), lerp(cy, 540, g); V = gum(); e = min([t-q for q in V if t >= q] or [9]); sars = 10*math.exp(-e*5)*math.sin(e*38); bo = sm(t, B, B+.16)*(1-.5*sm(t, B+1.5, B+2.2)); tr = bo*math.sin(t*41)
    ks = math.exp(-(t-B)*2.1)*sm(t, B, B+.05) if t > B else 0; b.save(); kamera(b, cx+(17*math.sin(t*67)-46*sm(t, B, B+.14)*math.exp(-max(0, t-B)*1.4))*ks, cy+sars/z+13*math.sin(t*53+1)*ks, z*(1+.055*sm(t, B, B+.13)-.03*sm(t, B+.3, B+1.3)), .006*math.sin(t*47)*ks)     # boru: kamera geri tepmek yerine sarsılır
    if z*KK < 2.6:
        bas(b, 'earka', _e_arka, pay=520, y=0)
        for i, d in enumerate((.35, .75, 1.05)): k = 1-(1-ln(t, D+d+.3, D+d+1.3))**2; (bas(b, 'efil%d' % i, _e_fil(i), y=330*(1-k)) if k > 0 else None)
        dr = 16*math.sin(t*.5); bas(b, 'etoz0', _e_toz(0), pay=520, x=dr-70*bo); si = sm(t, D+.2, D+1.9); (bas(b, 'esis', _e_sis, a=1-si, x=260*si, y=-60*si) if si < 1 else None); bas(b, 'etoz1', _e_toz(1), pay=520, x=-dr*1.4-120*bo)
        ye = 1-(1-ln(t, D+.55, D+2.05))**2.4
        if t > D+.5: hu = sm(t, D+2.05, D+2.55); hb = sm(t, B-.16, B+.12); Q = ara(ara(H_YUK, H_KOK, hu), H_SAR, hb); Q = [(x+7*math.sin(t*2.2+i*.6)*i/6+5*tr*(i/6), y+5*math.sin(t*1.7+i)*i/6) for i, (x, y) in enumerate(Q)]; fil_yan(b, 1640+300*(1-ye), 1360+1020*(1-ye)+14*math.sin(t*2.1)*ye, 1.47, faz=.4+.5*ye, hort=Q, agiz=max(.12, hb), kulak=.25*math.sin(t*2.3)+.55*bo+.12*tr, tohum=1, t=t, goz=1.+.12*bo, bas=-.05*hb)
        bas(b, 'etoz2', _e_toz(2), pay=520, x=dr*2-160*bo)
        # at ve Bayezid
        ay_ = sm(t, D+.7, D+1.3); hy = 420*(1-ay_)
        if ay_ > 0: at_boyun(b, 640-16*bo, 930+hy, [(585, 1010+hy), (520, 1130+hy), (470, 1260+hy)], 150, 270, DORU, SIYAH, 2)
        yk = sm(t, V[0]+.05, V[0]+.2); yk2 = sm(t, V[1]+.05, V[1]+.22); ka = sm(t, V[2], V[2]+.25); s = z_('E04'); ag = max(konus(t, s, B-.05, 19)+.12*(s < t < B), .88*sm(t, B-.04, B+.10), .10*sm(t, D, D+.25)); gz = lerp(lerp(lerp(.55, .95, yk), 1.12, yk2), 1.34, ka); bx = lerp(lerp(.05, .15, yk), .72, yk2); by = lerp(lerp(1.1, .1, yk), -.25, yk2)-.4*g; kr = 1-.95*max(0, 1-abs(t-V[0]-.55)/.08); a_ = lerp(.05, -.10, max(ka*.4, g))-.05*bo; ky = 1.6*tr
        b.save(); b.tasi(330-14*bo+ky, 690+3*math.sin(t*1.2)+sars*.5); bust(b, 0, 0, 1.42, 1, KIM['bayezid']['kaf'], 'cinte', rgb('5a3320'), uz=420, tohum=3); yuz(b, 0, 0, 1.42, a=a_, goz=gz*kr, kas=.9*max(yk2*.6, ka), agiz=ag, bak=(bx, by), **KIM['bayezid']['y']); q = dict(KIM['bayezid']['sar']); kl = 34*bo*(1+.3*math.sin(t*23)); sarik(b, -14-10*bo, -106-kl, 174, 118, a=a_-.16*bo, tohum=1, tas=NAR, seritr=ALTIN, col=rgb('f4ead2')); b.restore()
        if ay_ > 0: at_bas(b, 650-22*bo, 890+hy, 1.6, -.30-.14*bo, DORU, SIYAH, .95+.3*sm(t, D+1.5, D+1.8), kulak=.2+.9*bo, agiz=.15+.6*bo, dizgin=LACI, akitma=FIL, soluk=1.)
    # tas ve eller
    f = max(0, t-D); ky_ = -120*f+1500*f*f if f > 0 else 0; hop = 12*math.exp(-e*6)*abs(math.sin(e*20)) if t < D else 0
    if ky_ < 900:
        kd = KY-hop+ky_; kl = sm(t, T1-.4, T1+.1)*0
        if z*KK < 2.6:
            for zz in (-1, 1): el_x = KX+zz*RX*KK*.80; kol(b, [(330+zz*310, 1000+ky_*.4), (KX+zz*352, 1010+ky_*.5), (el_x+zz*26, kd+128+ky_*.1)], 120, 74, KIM['bayezid']['kaf'], h=60, ten=KIM['bayezid']['y']['ten'], els=2.7, a=-1.57-zz*.75)
        b.save(); b.tasi(KX, kd); b.don(.9*f*f); b.olc(KK); H_ = [t-q for q in V[:3]]; yr = (min(t, T1)-T_ka())*.11
        if eg > 0: import s_e1; s_e1.tas_(b, t, yr, 1., eg, H_, lambda c: s_e1.saf(c, t), sm(t, T0+.05, T0+.75))     # savaş düzeni tasın dibindeymiş; üstünü son yudum örter
        else: kase(b, t, yr, H_)
        b.restore()
        if z*KK < 2.6: [parmak(b, KX+zz*RX*KK*.80, kd+112+ky_*.1, zz) for zz in (-1, 1)]
        if f > 0:
            r = _r(101)
            for i in range(18): zz = 1 if i % 2 else -1; vx, vy = zz*r.uniform(260, 760), r.uniform(-820, -260); X_, Y_ = KX+zz*RX*KK*r.uniform(.72, .95)+vx*f, KY-10+vy*f+1500*f*f; q = r.uniform(9, 20); b.parca(egri([(X_-q, Y_), (X_, Y_-q*1.5), (X_+q, Y_), (X_, Y_+q)]), rgb('5aa6c4'), 'atlas', 70, 9, 9)
    b.restore()
    if YT[0] is not None: soz_seridi(b, YT[0])
OVA = isik_(nok=[(620, 560, 420, 620, (.70, .46, .24))], arka=(GX, GY, 1350, ((255, 220, 130), (255, 140, 50), (130, 34, 24)), (0, .42, 1), 1.2), ruz=.5)
KUSAK = isik_((-.45, -.74, .55), (1.25, 1.0, .70), (.32, .27, .28), (.14, .09, .05), [], (960, 300, 1500, ((255, 220, 140), (240, 150, 80), (120, 60, 50)), (0, .4, 1), .5), 1.05, ruz=.3)
def ova_dalga(t, S):
    B = t_boru(); D_ = [halka(S, 372, 900, 120+900*(t-q), 7*math.exp(-(t-q)*3.4), en=120) for q in gum()[:4] if 0 < t-q < .8]
    if t > B:
        for i in range(8):
            a = t-B-.20*i
            if 0 < a < 1.0: D_.append(halka(S, 817, 219, 40+1750*a, 34*math.exp(-a*1.5)*sm(a, 0, .08), L=190, en=160))
    return topla(*D_) if D_ else None
# ---- otuz iki
def T_s(): return t_boru()+1.30
def _s_bos(b):
    b.parca(tum(), rgb('eadcb8'), 'keten', 0, 1, 0, kal=.8, dokuH=.55)
    for k, c in ((26, LACI), (62, HARDAL)): p = skia.Path(); p.addPath(dik(k, k, W-k, H-k, 16)); p.addPath(dik(k+22, k+22, W-k-22, H-k-22, 10)); p.setFillType(skia.PathFillType.kEvenOdd); b.parca(p, c, 'kadife', 6, 10, 7)
    b.kordon(dik(25, 25, W-25, H-25, 16), ALTIN, 6); b.kordon(dik(90, 90, W-90, H-90, 8), ALTIN, 6)
    for x, y in ((58, 58), (W-58, 58), (W-58, H-58), (58, H-58)): b.parca(daire(x, y, 40), LACI, 'kadife', 14, 20, 10); gunes_(b, x, y, 32, ALTIN, KIZIL, 12, 22)
    p = dik(130, 130, 640, 950, 6); b.parca(p, rgb('4d6b58'), 'kadife', 8, 20, 8); b.save(); b.kirp(p); [b.kivrim([(150+80*i, 120), (140+82*i, 500), (150+80*i, 960)], 34, 9) for i in range(7)]; P = [(100, 690), (380, 660), (680, 700)]; q = tepe(b, P, rgb('b98a48'), h=12, kabH=20); tarla(b, q, P, 71, rgb('c89a54'), rgb('8f8a48'), 4, 150, .8, .25); b.restore(); b.dikis(dik(114, 114, 656, 966, 10), LACI, 12, 9, 3.2)
_FI = {}
def _filcik(k, S):
    if (k, S) not in _FI: b = Bez(S*1.5, 160, 150, saydam=True); fil_yan(b, 82, 142, .118, 1, .5+k, ortu=(KIZIL, LACI, rgb('6e2a5c'), rgb('2f6a4a'))[k], kuleb=(LACI, HARDAL, KIZIL, rgb('8a2a3a'))[k], tohum=k+1); _FI[k, S] = b.resim()
    return _FI[k, S]
def yer_(i): r, c = divmod(i, 10); return (762+c*107+(26 if c > 4 else 0), 480+r*146) if i < 30 else (900+c*142, 962)
def fil_an():
    a, c = kel('E05', 'Ama')+.10, kel('E05', 'otuz')-.55; return [a+(c-a)*(i//5)/5.+.075*(i % 5) for i in range(30)]+[kel('E05', 'otuz')+.05, kel('E05', 'iki')+.02]
_SS = s_a.satir(1010, 1770, 236, 7, 1.15)
def sapka(b):
    """Kenarı kalkık keçe şapka."""
    c = rgb('9c3b2c'); b.parca(egri([(-80, -58), (-74, -120), (-30, -156), (34, -152), (74, -112), (80, -58), (0, -44)]), c, 'kece', 12, 40, 26); p = egri([(-104, -66, 's'), (-60, -92), (0, -98), (62, -90), (104, -62, 's'), (60, -44), (0, -38), (-60, -46)]); b.parca(p, kar(c, SIYAH, .25), 'kece', 20, 18, 12); b.dikis(egri([(-92, -66), (0, -86), (92, -64)], False), KEMIK, 9, 7, 3.); [b.parca(yaprak(62, -110, -1.1-.16*i, 96-14*i, 11), (FIL, KIREM)[i % 2], 'atlas', 28+i, 6, 5) for i in range(2)]
def SONU(): return z_('E06')-.55 if 'E06' in Z else SON['t']                     # sayfanın son anı
def sayfa2(b, t):
    T = T_s(); E_ = z_('E05'); A = fil_an(); b.save(); k = sm(t, T, SONU()); so = max([math.exp(-(t-q)*7) for q in A[30:] if t >= q]+[0]); kamera(b, 960, 540+7*so*math.sin(t*50), 1+.03*k); bas(b, 'sbos', _s_bos, 1.2, pay=20)
    # satır ve yaması
    yn = YT[0]; TA = ykel('E05', 'Orduda')-.15 if yn is not None else 0                     # TA: esirin çerçevesi açılır
    if yn is not None: uydurma(b, yn)
    for i, P in enumerate(_SS if yn is None else ()): b.ip(egri(P, False), LACI, 7, 1., 3.4, .45); [b.ip(daire(P[j][0], P[j][1]-23, 2), LACI, 4.4, 1., 2.8, .4) for j in range(2, len(P)-1, 5)]
    (b.dikis(yol([(760, 330), (1790, 330)]), rgb('b09a6a'), 14, 10, 2.6) if yn is None else None); Y = np.array(_SS[-1]); ym = Y.mean(0) if yn is None else np.array(YM_); yu = ln(t, T+.45, E_+1.25) if yn is None else 1.; pz = t-A[31]-2.12; zp = math.exp(-pz*1.9)*sm(pz, 0, .06) if pz > 0 else 0; b.save(); b.tasi(ym[0], ym[1]-2-26*zp*abs(math.sin(pz*11))); b.don(.13*zp*math.sin(pz*23)); b.olc(1+.20*zp*abs(math.sin(pz*11+.6))); s_a.yama_ciz(b, 0, 0, np.ptp(Y[:, 0])+34 if yn is None else YW_, 66 if yn is None else 92, yu, tohum=5); b.restore()     # uzaktan bir boru daha: yamanın altındaki söz kıpırdar
    # filler
    for i, q in enumerate(A):
        if t < q: continue
        x, y = yer_(i); u = yay(t, q, q+.36, 1.1); g_ = ln(t, q, q+.36); ox, oy = (800, 700) if yn is None or i >= 8 else (YM_[0]-20, YM_[1]+30); ux, uy = lerp(ox, x, 1-(1-g_)**2), lerp(oy, y, g_*g_)-(170 if i < 30 else 90)*(4 if (ox, oy) == (800, 700) else .9)*g_*(1-g_); sn = SONU()-3.6+.045*i; hp = 26*math.sin(math.pi*ln(t, sn, sn+.32)); bb = 1. if i < 30 else 1.25; b.save(); b.tasi(ux, uy-hp); b.don(-.5*(1-g_)*math.sin(g_*6)); b.olc(bb*max(.05, u), bb*max(.05, u)); im = _filcik((i*3+i//5) % 4, b.S); b.koy(im, -82, -142, b.S*1.5); b.restore()
    # yazan genç
    p = dik(130, 130, 640, 950, 6); b.save(); b.kirp(p); bk = sm(t, kel('E05', 'Schilt')-.1, kel('E05', 'Schilt')+.2)*(1-sm(t, kel('E05', 'sayısını')-.1, kel('E05', 'sayısını')+.2)); sn = sm(t, SONU()-3.4, SONU()-3.1); gk = 1-.95*max([0]+[1-abs(t-q)/.08 for q in (E_+.9, kel('E05', 'oradaydı')+.4, SONU()-2.)]); X, Y_ = 372, 470; TN = rgb('efc8a4'); b.save(); b.tasi(X, Y_+4*math.sin(t*1.3)); SC = rgb('d9b060'); b.parca(egri([(-112, -90), (-150, 0), (-160, 110), (-120, 186), (0, 176), (120, 186), (160, 110), (150, 0), (112, -90)]), kar(SC, (60, 30, 10), .35), 'iplik', 8, 40, 12, aci=1.57); bust(b, 0, 0, 1.2, 1, rgb('8a7a48'), None, None, cap=KEMIK, kusak=KIZIL, uz=520, tohum=12, mat='kece')
    gy = sm(t, A[31]+2.30, A[31]+2.48); r = _r(103); [killar(b, np.array(ornek([(z*40, -96), (z*112, -84), (z*124, 0), (z*112, 60)], 20)), np.array(ornek([(z*70, 40), (z*140, 90), (z*170, 130), (z*118, 196)], 20)), ton4(SC), 200, 13+z, 6, .02, (.75, 1.1), 8) for z in (-1, 1)]; yuz(b, 0, 0, 1.2, a=.05-.05*bk, ten=TN, sakal=SC, sakalt='yok', biyik=0, en=.93, burun=.85, goz=1.08*gk, bak=(lerp(lerp(.85, .15, bk), .8, sn), lerp(.25, 0, bk)-.9*gy), kas=.3+.5*bk+.4*so+.5*gy, gul=.35+.5*sn, tohum=12, kasr=rgb('9a6a30'), don=.3*(1-bk)); b.save(); b.olc(1.2); b.don(.04); sapka(b); b.restore(); b.restore(); b.restore()
    if yn is not None and yn < TA+.7:                                                      # portrenin önünde örtü: esirden söz edilince iki yana çekilir
        q_ = sm(yn, TA, TA+.65); b.save(); b.kirp(p)
        for z in (-1, 1): x0 = 385+z*8; w_ = 268*(1-.94*q_); xk = 385+z*262; P_ = egri([(xk, 120, 's'), (xk-z*w_, 120, 's'), (xk-z*w_+z*10*math.sin(yn*3), 540), (xk-z*w_, 960, 's'), (xk, 960, 's')]); b.parca(P_, rgb('7a5a34'), 'kadife', 110, 30, 14); [b.kivrim([(xk-z*w_*k, 120), (xk-z*w_*k+z*6*math.sin(yn*2.4+k*5), 540), (xk-z*w_*k, 960)], 26*(1-.6*q_), 14, P_) for k in (.2, .42, .64, .86)]; b.kordon(yol([(xk-z*w_, 120), (xk-z*w_, 960)]), ALTIN, 8, h=114)
        b.restore()
    b.kordon(dik(127, 127, 643, 953, 6), ALTIN, 10, h=4)
    if yn is not None: adlik(b, 'Schiltberger, esir', 372, 178, rgb('6a5a2a'), sm(yn, ykel('E05', 'Alman')-.05, ykel('E05', 'Alman')+.45), 46)
    if yn is not None and yn < TA+.35: b.restore(); return
    # iğne tutan kol çerçeveden taşar; filler iğnenin ucundan sıçrar
    if t < A[0]-.45: u = sm(t, E_+1.3, A[0]-.45); hx, hy = lerp(ym[0]-40, 800, u)+26*math.sin(t*9)*(yu < 1), lerp(ym[1]+46, 700, u)+10*math.sin(t*18)*(yu < 1)
    else: e = min([t-q for q in A if t >= q] or [9]); ck = sm(t, A[31]+.5, A[31]+1.1); hx, hy = lerp(800, 740, ck)+22*math.exp(-e*9), lerp(700, 1010, ck)-60*math.exp(-e*8)*abs(math.sin(e*14))
    if yn is not None: q_ = sm(yn, TA+.35, TA+.8); hx, hy = lerp(640, hx, q_), lerp(900, hy, q_)
    d = np.array([hx-560, hy-800]); L_ = max(1, np.hypot(*d)); d /= L_; e = np.array([hx, hy])-d*130; igne(b, hx, hy, 210, math.atan2(d[0], -d[1]), 10, (238, 232, 216), h=44, ip_=KIZIL if YT[0] is None else None); kol(b, [(548, 800), tuple((np.array([548, 800])+e)/2+[0, 40]), tuple(e)], 92, 58, rgb('8a7a48'), 'kece', 58, ten=TN, manset=KEMIK, els=2.1); b.restore()
YM_, YW_, _HF = (1690, 268), 196, []
def harfler(m='Adam fil getirmiş a', boy=104):
    """Uydurma sözün harfleri: (yol, x, genişlik)."""
    if not _HF:
        f = skia.Font(skia.Typeface.MakeFromFile(os.path.join(YER, 'font', 'EBGaramond_500Medium.ttf')), boy); x = 0.
        for c, g, w in zip(m, f.textToGlyphs(m), f.getWidths(f.textToGlyphs(m))): _HF.append((c, f.getPath(g), x, w)); x += w
    return _HF
def uydurma(b, yn):
    """Sayfada nakışlı uydurma söz; 'uydurdum' sözünde sökülüp düşer. Son söz yamalıdır, yazılmaz."""
    H_ = harfler(); W_ = H_[-1][2]+H_[-1][3]; x0 = YM_[0]-YW_/2-16-W_; T = ykel('E05', 'uydurdum')+.15; r = _r(551); n = len(H_); C_ = kar(LACI, KIZIL, .25)
    for i, (c, P, x, w) in enumerate(H_):
        a = T+.075*((i*7) % n)+.12*r.random(); f = max(0., yn-a); don = r.uniform(-2.4, 2.4)*f*f; X, Y = x0+x+w/2+60*r.uniform(-1, 1)*f, YM_[1]+34+(1500*f*f-150*f if f > 0 else 0)
        if c == ' ' or P is None or Y > 1250: continue
        b.save(); b.tasi(X, Y); b.don(don); q = skia.Path(P); q.offset(-w/2, 0); b.parca(q, C_, 'atlas', 24, 6, 5, aci=1.25, ol=.7); b.kordon(q, kar(C_, FIL, .4), 2, met=.8, h=1.6); b.restore()
    tt = ln(yn, T, T+2.0)                                                                  # sökülen iplik bir çizgi hâlinde kalır, sonra çekilip gider
    if 0 < tt < 1: N = 70; w = np.linspace(0, 1, N); X = x0+W_*w; k = np.clip(tt*1.6-w*.6, 0, 1); b.ip(yol(np.stack([X+30*np.sin(w*40+yn*4), YM_[1]+20+16*np.sin(w*55)+160*k*k+500*np.clip(tt*2-1, 0, 1)**2], 1)), C_, 5, 1-tt**4, 5, .5)
def soz_seridi(b, yn):
    """Fili görünce ağzından çıkan söz, kurdelede; son sözün üstüne boru sesiyle bir yama iner."""
    a = ykel('E04', 'Adam'); H_ = harfler(); W_ = H_[-1][2]+H_[-1][3]; B = y1('E04')+.02; u = sm(yn, a-.15, a+.2); g = sm(yn, a-.05, B-.35)
    if u <= 0: return
    e = max(0., yn-B); d_ = 26*math.exp(-e*1.6)*(e > 0); x0, y0_ = 210, 190; XS = [x0-70, x0+lerp(120, W_+260, g)]; n = 40; X = np.linspace(XS[0], XS[1], n); dal = lambda x: 7*math.sin(x*.009-yn*4)+d_*math.sin(x*.012-yn*24)*(.3+(x-x0)/900.)
    b.save(); b.tasi(0, -40*(1-u)); b.kat(u) if u < 1 else b.save(); ust, alt = [(x, y0_-78+dal(x)) for x in X], [(x, y0_+58+dal(x)) for x in X[::-1]]; P = yol(ust+[(XS[1]-34, y0_-10+dal(XS[1]))]+alt+[(XS[0]+34, y0_-10+dal(XS[0]))], True); b.parca(P, FIL, 'atlas', 190, 16, 10); b.kordon(P, KIZIL, 8, h=194)
    ks = [ykel('E04', w) for w in ('Adam', 'fil', 'getirmiş')]+[B-.30]; wi = 0
    for i, (c, G, x, w) in enumerate(H_):
        if c == ' ': wi += 1; continue
        v = sm(yn, ks[wi]-.06, ks[wi]+.16)
        if v <= 0: continue
        q = skia.Path(G); q.offset(-w/2, 0); xx = x0+x+w/2; b.save(); b.tasi(xx, y0_+30+dal(xx)-30*(1-v)); b.olc(.4+.6*v); b.parca(q, KIZIL, 'atlas', 204, 6, 5, aci=1.25, ol=.7); b.kordon(q, kar(KIZIL, FIL, .4), 2, met=.8, h=1.6); b.restore()
    ya = yay(yn, B+.02, B+.42, 1.6)
    if ya > 0: xx = x0+W_+112; b.save(); b.tasi(xx, y0_-8+dal(xx)); b.don(-.05+.05*math.sin(yn*31)*math.exp(-e*2)); b.olc(max(.05, 1.9-.9*ya)); import s_a as s_a_; s_a_.yama_ciz(b, 0, 0, YW_, 96, 1., tohum=5); b.restore()
    b.restore(); b.restore()
SAYFA = isik_((-.55, -.66, .52), (1.18, 1.06, .88), (.34, .34, .38), (.10, .08, .06), [], (560, 300, 1700, ((255, 236, 196), (244, 214, 160), (190, 150, 110)), (0, .5, 1), .35), 1.0, ruz=.30)
def T0(): return T_k()
def T0b(): return Z['E02'][1]+.20                                                     # E01-E02 araya girer (s_e1); tas geri gelir
def sahne(t, S):
    Tk, Th, Ta, Ts = T_k(), T_hi(), T_ka(), T_s()
    if t < Th: import s_cd; return s_cd.koz_acilis(t, S)                                  # yere saplanan ok, örtünün eteğini mıhlamış
    if t < Th: b = Bez(S); koz(b, t); return b, KOZ, None
    if t < Th+.95:
        b = Bez(S); hint(b, t); f = Bez(S); koz(f, t); u = ln(t, Th, Th+.95); mx, my, dh = dus_perde(S, u, tohum=2.); n = my.shape[0]; return birles(b, f, mx[::-1].copy(), (n-1-my[::-1]).astype(np.float32), 30, dh[::-1].copy()), harman(KOZ, hint_isik(t), sm(u)), None
    if t < Ta:
        b = Bez(S); hint(b, t); D_ = [halka(S, 1180, 960, 60+900*(t-q), 7*math.exp(-(t-q)*4), en=110) for q in adim_i(t) if 0 < t-q < .6]; return b, hint_isik(t), topla(*D_) if D_ else None
    b = Bez(S)
    if t < Ta+1.15:                                                                       # götürülen fil önümüzden geçer; arkasında kafile artık bir su tasının kuşağıdır
        u = ln(t, Ta-.1, Ta+1.15); X_ = lerp(3240, -960, u); f = Bez(S); hint(f, t); ova(b, t); A, B_ = f.dizi(), b.dizi(); k = int(max(0, min(A[0].shape[1], (X_+150)*S))); o = [np.concatenate([p[:, :k], q[:, k:]], 1) for p, q in zip(A, B_)]; g = Bez(S, saydam=True); fil_yan(g, X_, 1420+10*math.sin(t*9), 1.95, 1, t*6.2, kulak=.5*math.sin(t*5), t=t, tohum=1, ortu=KIZIL); return ustune(o, g), harman(hint_isik(t), KUSAK, sm(u, .3, .75)), None
    if t < Ts: ova(b, t); import s_e1; return b, (harman(s_e1.SAFI, OVA, sm(t, T0b()+.2, T_ge1()-.1)) if 'E02' in Z and t > T_ge()+.5 else harman(KUSAK, OVA, sm(t, T_ge()+.4, T_ge1()))), ova_dalga(t, S)
    if t < Ts+.95:                                                                        # borunun halkası bezi açar: geçtiği yerde sayfa kalır
        ova(b, t); g = Bez(S); sayfa2(g, t); u = ln(t, Ts, Ts+.95); X, Y = izgara(S); d = np.hypot(X-817, Y-219)+30*np.sin(np.arctan2(Y-219, X-817)*7+2); R_ = -160+1720*u*(.55+.45*u); m = cv2.GaussianBlur((d < R_).astype(np.float32), (0, 0), 1.1*S)[..., None]; A = [np.where(m > .5, q, p) if i == 1 else (p*(1-m)+q*m+.5).astype(np.uint8) for i, (p, q) in enumerate(zip(b.dizi(), g.dizi()))]; k = np.exp(-((d-R_-26)/104)**2); GX_, GY_ = np.meshgrid(np.arange(X.shape[1], dtype=np.float32), np.arange(X.shape[0], dtype=np.float32)); kay = -(d-R_)/230*k*36*S; r_ = np.maximum(d, 1); e = ova_dalga(t, S); D = (GX_+kay*(X-817)/r_, GY_+kay*(Y-219)/r_, (k*84*S).astype(np.float32)); D = (D[0].astype(np.float32), D[1].astype(np.float32), D[2]); return A, harman(OVA, SAYFA, sm(u, .2, .85)), D if e is None else topla(D, e)
    sayfa2(b, t); D_ = [halka(S, *yer_(30+i), 30+900*(t-q), 8*math.exp(-(t-q)*4), en=110) for i, q in enumerate(fil_an()[30:]) if 0 < t-q < .6]; return b, SAYFA, topla(*D_) if D_ else None
__all__ = [n for n in globals() if not n.startswith('__')]
