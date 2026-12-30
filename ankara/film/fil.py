"""Savaş filleri: keçe deri, dikiş dikiş kırışık, sırmalı örtü. Yandan (sola bakar) ve önden."""
from at import *
DERI = rgb('7d7482')
def kirisik(b, D, col, w=2.4, g=-3., a=.8):
    p = skia.Path(); [p.addPath(egri(q, False)) for q in D]; b.kabart(serit(ornek(D[0], 8), .1), 0, 1) if False else None
    q = _p(BlendMode=skia.BlendMode.kPlus, MaskFilter=bul(w*1.3)); z = b.olcek(); kalemle(q, w*2.2); q.setColor4f(_c4(0, abs(g)*z/HU, 0, 1)); b.H.drawPath(p, q); b.C.drawPath(p, kalemle(_p(Color=renk(kar(col, (30, 14, 30), .55), a*.75)), w*.8))
def dis(b, P, w0, w1=5, halka=(.30, .56), h=20):
    Q = ornek(P, 30); u = np.linspace(0, 1, 30); w = w0+(w1-w0)*u**1.25; p = serit(Q, w); b.parca(p, KEMIK, 'atlas', h, w0*.55, w0*.42, ton=(*Q[0], *Q[-1], (255, 250, 232)), dokuH=.3); [b.kivrim(Q[2:-3]+[0, w0*k], 4, -1.6, p, .3) for k in (-.15, .18)]
    for v in halka: i = int(v*29); q = serit(Q[i-2:i+3], w[i-2:i+3]*1.16); b.parca(q, ALTIN, 'sirma', h+6, 9, 7, aci=1.2, ol=.7); b.kordon(q, SAFRAN, 3.4)
def hortum(b, P, w0, w1, col, h=16, uc=True):
    Q = ornek(P, 60); u = np.linspace(0, 1, 60); w = w0+(w1-w0)*u**.80; p = serit(Q, w); d = np.gradient(Q, axis=0); d /= np.hypot(d[:, 0], d[:, 1])[:, None]; Nn = np.stack([-d[:, 1], d[:, 0]], 1); b.parca(p, col, 'kece', h, w0*.55, w0*.36); b.boya(serit(Q+Nn*(w*.30)[:, None], w*.34), kar(col, (232, 170, 160), .55), .35, w0*.07)
    D = [[Q[i]+Nn[i]*w[i]*.47, Q[i]+d[i]*w[i]*.10, Q[i]-Nn[i]*w[i]*.47] for i in range(3, 57, 2)]; kirisik(b, D, col, 2.6, -4.2)
    if uc: q = Q[-1]; e = w1*.5; b.parca(egri([tuple(q+Nn[-1]*e), tuple(q+d[-1]*e*1.5+Nn[-1]*e*.6), tuple(q+d[-1]*e*.6), tuple(q+d[-1]*e*1.3-Nn[-1]*e*.7), tuple(q-Nn[-1]*e)]), kar(col, (214, 140, 136), .5), 'kece', h+2, 8, 6); b.parca(egri([tuple(q+Nn[-1]*e*.5+d[-1]*2), tuple(q+d[-1]*e*.55), tuple(q-Nn[-1]*e*.5+d[-1]*2), tuple(q-d[-1]*e*.3)]), (60, 24, 34), 'kadife', h+3, 5, -4)
def fil_goz(b, x, y, s=1., yon=1, o=1., bak=0.):
    """Küçük, yuvarlak, kırışıklar içinde; ağır kapaklı."""
    b.save(); b.tasi(x, y); b.olc(s*yon, s); K = (54, 38, 58)
    for i in range(4): b.ip(egri([(-30-5*i, 0+8*i), (-14, 15+9*i), (12, 16+9*i), (32+4*i, 0+7*i)], False), K, 2.2, .75-.12*i, .4, .1)
    for i in range(3): b.ip(egri([(-31-3*i, -6-8*i), (-10, -21-8*i), (14, -20-8*i), (33+3*i, -3-7*i)], False), K, 2.2, .75-.15*i, .4, .1)
    p = egri([(-21, 3), (-13, -11*o), (4, -15*o), (18, -8*o), (23, 4), (12, 12*o), (-8, 12*o)]); b.parca(p, (212, 176, 146), 'atlas', 24, 6, 6, dokuH=0); b.C.save(); b.C.clipPath(p, True); b.C.drawCircle(1+bak*6, -1, 12.5, _p(Color=renk((126, 62, 22)))); b.C.drawCircle(1+bak*6, -1, 9.6, _p(Color=renk((178, 104, 38)))); b.C.drawCircle(1+bak*6, -1, 6.6, _p(Color=renk((20, 8, 12)))); b.C.drawCircle(bak*6-3.5, -5.5, 3., _p(Color=renk((255, 250, 235)))); b.C.restore()
    b.ip(egri([(-25, 5), (-14, -12*o), (4, -17*o), (19, -10*o), (27, 6)], False), (30, 16, 26), 5.5, 1., 3., .2); b.ip(egri([(-22, 6), (-8, 13*o), (12, 13*o), (24, 7)], False), (60, 36, 50), 3.2, .9, 1.6, .2); r = _r(3); b.ip(demet([(2, -16*o), (14, -12*o), (25, 3)], [(14, -8), (30, -2), (39, 14)], 7, r, .02, (.7, 1.1), 2), (30, 16, 26), 1.8, .9, 1.2, .4); b.restore()
def dilim(P, n, d):
    """P boyunca aşağı sarkan dilimli kenar noktaları."""
    Q = ornek(P, n*8+1); o = []
    for i in range(n*8+1): o.append((Q[i][0], Q[i][1]+d*abs(math.sin(math.pi*i/8))**.7))
    return o
def fil_yan(b, x, y, s=1., yon=1, faz=0., col=DERI, ortu=KIZIL, hort=None, agiz=.0, kulak=0., goz=1., bas=0., kule=True, t=0., tohum=1, ayakvar=True, kuleb=None, susl=ALTIN, okcu=None):
    """Sola bakar. (x,y) ayakların ortası, yerde. hort: hortum noktaları; kulak: -1..1 çırpma; bas: başın dönüşü (rad)."""
    b.save(); b.tasi(x, y+3*math.sin(2*faz)); b.olc(s*yon, s); K = kar(col, (30, 14, 40), .42); L = kar(col, (255, 230, 214), .16)
    def ayak(kx, f, uz):
        q = .16*math.sin(f); ge = max(0, math.cos(f))*26; k = (kx-150*math.sin(q), -160-ge*.6); P = [(kx, -330), k, (k[0]-20*math.sin(q)+ge*.2, -8-ge)]; Q = ornek(P, 20); w = np.interp(np.linspace(0, 1, 20), [0, .4, .8, 1], [170, 124, 112, 134]); p = serit(Q, w); c = K if uz else col; b.parca(p, c, 'kece', 3 if uz else 10, 50, 30); kirisik(b, [[(Q[i][0]-w[i]*.42, Q[i][1]), (Q[i][0], Q[i][1]+9), (Q[i][0]+w[i]*.42, Q[i][1])] for i in (8, 10, 12, 14)], c); [b.parca(egri([(Q[-1][0]-56+i*30, Q[-1][1]+2), (Q[-1][0]-44+i*30, Q[-1][1]-26), (Q[-1][0]-30+i*30, Q[-1][1]+2)]), kar(KEMIK, c, .25), 'atlas', 12, 7, 5) for i in range(4)]
    if ayakvar: ayak(-120, faz+math.pi, 1); ayak(300, faz, 1)
    b.ip(egri([(438, -500), (478+12*math.sin(t*2), -380), (462+26*math.sin(t*2-.6), -260)], False), K, 15, 1., 8, .1); killar(b, [(456+26*math.sin(t*2-.6), -266), (470+26*math.sin(t*2-.6), -264)], [(436+34*math.sin(t*2-.9), -190), (490+34*math.sin(t*2-.9), -192)], ton4(SIYAH), 24, 3, 3.4)
    G = egri([(-240, -500), (-190, -640), (-60, -706), (120, -722), (300, -680), (414, -570), (446, -420), (424, -280), (330, -226), (120, -196), (-90, -204), (-220, -300)]); b.parca(G, col, 'kece', 8, 190, 70, ton=('r', 60, -640, 460, L)); kirisik(b, [[(380-i*14, -560+i*60), (400-i*6, -500+i*60), (392-i*10, -450+i*56)] for i in range(4)]+[[(-120+i*120, -226), (-80+i*120, -240), (-20+i*120, -228)] for i in range(4)], col, 3.2)
    if ayakvar: ayak(-150, faz, 0); ayak(330, faz+math.pi, 0)
    if ortu:                                                                             # sırt örtüsü
        E_ = dilim([(-172, -338), (90, -300), (372, -352)], 9, 26); p = egri([(-206, -650, 's'), (-60, -716), (120, -732), (300, -690), (366, -640, 's')]+[(q[0], q[1]) if i % 8 else (q[0], q[1], 's') for i, q in enumerate(E_[::-1])]); b.parca(p, ortu, 'kadife', 18, 60, 26, pay=6); [b.kivrim([(-130+90*i, -700), (-140+92*i, -520), (-136+94*i, -330)], 34, 13, p) for i in range(6)]
        b.kordon(p, susl, 9, h=4); u = [(-192, -380), (90, -344), (368, -396)]; b.kordon(egri(u, False), susl, 7, h=3.4); b.kordon(egri([(q[0], q[1]-22) for q in u], False), susl, 5, h=3.); [gunes_(b, -120+112*i, -520+14*math.cos(i*1.6), 46, susl, LACI, 14, 26) for i in range(5)]; [gunes_(b, -66+112*i, -430+16*math.sin(i), 22, susl, ortu, 10, 24) for i in range(4)]
        for i in range(10): q = E_[i*8]; b.parca(daire(q[0], q[1]+8, 9), susl, 'sirma', 24, 7, 7, ol=.6); sacak(b, [(q[0]-7, q[1]+14), (q[0]+7, q[1]+14)], susl, 34, 5, i)
    if kule: kule_(b, 90, -706, 1., kuleb, tohum, okcu)
    # baş
    b.save(); b.tasi(-230, -560); b.don(bas); b.tasi(230, 560); hort = hort or [(-440, -560), (-545, -500), (-600, -380), (-590, -240), (-540, -160), (-500, -190)]
    if agiz > .02: b.parca(egri([(-456, -478), (-400, -452), (-352, -420), (-372, -392+18*agiz), (-420, -398+22*agiz), (-462, -432+14*agiz)]), (128, 32, 44), 'atlas', 10, 14, -6)
    b.save(); b.tasi(-330, -440); b.don(-.16*agiz); b.tasi(330, 440); b.parca(egri([(-262, -462), (-330, -446), (-392, -424), (-434, -402), (-450, -380), (-436, -362), (-396, -354), (-340, -362), (-284, -392), (-236, -440)]), col, 'kece', 11, 30, 18); b.restore()
    hortum(b, [(-408, -640)]+list(hort), 150, 44, col, 13)
    B_ = egri([(-200, -560), (-214, -690), (-270, -760), (-340, -778), (-404, -748), (-440, -694), (-456, -630), (-462, -566), (-452, -500), (-420, -456), (-366, -432), (-300, -420), (-226, -450)]); b.parca(B_, col, 'kece', 16, 90, 44, ton=('r', -350, -680, 260, L)); b.kabart(egri([(-420, -650), (-380, -680), (-350, -640), (-390, -610)]), 8, 16, B_); b.kabart(egri([(-360, -540), (-300, -560), (-270, -500), (-320, -460)]), 9, 18, B_); b.kabart(egri([(-400, -600), (-350, -604), (-346, -570), (-396, -566)]), -6, 10, B_)
    dis(b, [(-420, -468), (-500, -404), (-600, -392), (-680, -452)], 44)
    p = egri([(-222, -700, 's'), (-272, -772), (-344, -790), (-410, -758), (-452, -690), (-486, -606, 's'), (-440, -640), (-420, -610, 's'), (-392, -652), (-362, -626, 's'), (-338, -668), (-300, -650, 's'), (-270, -690)]); b.parca(p, ortu or KIZIL, 'kadife', 26, 24, 12); b.kordon(p, susl, 6.5, h=3.4); gunes_(b, -400, -700, 28, susl, LACI, 12, 34); gunes_(b, -330, -724, 24, susl, LACI, 12, 34); [sacak(b, [(q[0]-6, q[1]+3), (q[0]+6, q[1]+3)], susl, 26, 5, i) for i, q in enumerate(((-486, -604), (-420, -608), (-362, -624), (-300, -648)))]
    fil_goz(b, -378, -586, 1.05, -1, goz, .3)
    kx = 1-.22*kulak; b.save(); b.tasi(-262, -560); b.olc(kx, 1); b.don(-.10*kulak); b.tasi(262, 560); p = egri([(-280, -660), (-220, -706), (-130, -694), (-70, -620), (-66, -520), (-104, -420), (-150, -350), (-190, -372), (-214, -440), (-262, -500), (-286, -580)]); b.parca(p, kar(col, K, .18), 'kece', 30, 40, 18, ton=('r', -170, -560, 170, kar(col, (226, 160, 150), .42))); [b.kivrim(q, 17, 8, p) for q in ([(-250, -640), (-170, -560), (-110, -470)], [(-262, -590), (-196, -500), (-150, -390)], [(-220, -680), (-130, -620), (-84, -540)])]; b.dikis(egri([(-222, -690), (-136, -680), (-84, -614), (-80, -522), (-116, -426), (-152, -368)], False), kar(col, (20, 8, 24), .5), 12, 9, 3); b.restore()
    b.restore(); b.restore()
def kule_(b, x, y, s, renk_=None, tohum=1, okcu=None):
    """Sırttaki savaş kulesi: gergin bez, sırma şerit, iki okçu."""
    c = renk_ or LACI; b.save(); b.tasi(x, y); b.olc(s)
    for i, (kx, tn, sk, st, en_, br, ys, ck, kk) in enumerate(((-70, rgb('b9805a'), SIYAH, 'yok', 1.05, .8, 0, .9, KIREM), (68, rgb('9c6242'), rgb('8d8378'), 'sivri', .90, 1.3, 1, .4, TURKU))):
        b.save(); b.tasi(kx, -166); b.olc(-.52, .52); bust(b, 0, 0, 1., 1, (ZEYTIN, HARDAL)[i], None, KAHVE, mat='bez', uz=190, omuz=.74); yuz(b, 0, 0, 1., 1, sakal=sk, sakalt=st, sboy=.6, ten=tn, tohum=tohum+i, goz=.8, cat=ck, en=en_, burun=br, yas=ys, bak=(.4, .5)); kulah(b, -2, -60, kk, uc=(1., .72)[i]); b.restore()
    p = egri([(-160, -118, 's'), (0, -106), (160, -118, 's'), (140, 20, 's'), (0, 34), (-140, 20, 's')]); b.parca(p, c, 'kadife', 26, 40, 18, pay=5); [b.kivrim([(-110+44*i, -110), (-104+42*i, -40), (-98+40*i, 28)], 18, 8, p) for i in range(6)]
    b.kordon(p, ALTIN, 8, h=3.6); b.kordon(egri([(-154, -84), (0, -72), (154, -84)], False), ALTIN, 6, h=3.); b.kordon(egri([(-146, -8), (0, 4), (146, -8)], False), ALTIN, 6, h=3.); [gunes_(b, -96+64*i, -40+4*math.cos(i), 24, ALTIN, KIZIL, 12, 34) for i in range(4)]; b.restore()
def kulah(b, x, y, col=KIREM, kurk=KAHVE, uc=1., en=92, a=0., tohum=4):
    """Sivri keçe külah, kürk kenarlı."""
    b.save(); b.tasi(x, y); b.don(a); p = egri([(-en*.86, 6), (-en*.74, -70), (-en*.30, -150*uc), (0, -212*uc, 's'), (en*.32, -146*uc), (en*.80, -66), (en*.92, 4), (0, 20)]); b.parca(p, col, 'kece', 10, 50, 28); [b.kivrim([(k*en*.8, 0), (k*en*.5, -90*uc), (0, -200*uc)], 9, -6, p, 0.) for k in (-.5, .05, .55)]; T = ton4(kurk); Q = ornek([(-en*.98, 8), (-en*.4, -8), (en*.4, -8), (en*1.02, 6)], 40); b.parca(serit(Q, 46), T[0], 'iplik', 16, 18, 10); r = _r(6, tohum); [b.ip(demet(Q+[0, o], Q+[6, o+17*(1 if o > 0 else -1)], 90, r, .02, (.6, 1.2), 3), T[j+1], 2.6, 1., 2., .5) for j, o in enumerate((-10, 2, 10))]; b.restore()
def fil_on(b, x, y, s=1., col=DERI, ortu=KIZIL, t=0., kulak=0., hort=None, goz=1., tohum=1, susl=ALTIN, h0=0, ayak=True):
    """Önden; (x,y) başın ortası. Alın kubbesi, iki yana açılan kulak."""
    b.save(); b.tasi(x, y); b.olc(s); K = kar(col, (30, 14, 40), .40); L = kar(col, (255, 230, 214), .16)
    if ayak: b.parca(egri([(-250, -60), (-300, 160), (-290, 420), (-270, 900, 's'), (270, 900, 's'), (290, 420), (300, 160), (250, -60)]), K, 'kece', 2, 120, 40); [b.parca(egri([(z*250, 260), (z*262, 620), (z*270, 900, 's'), (z*110, 900, 's'), (z*110, 620), (z*120, 300)]), kar(col, K, .5), 'kece', 6, 50, 30) for z in (-1, 1)]
    for z in (-1, 1):
        b.save(); b.tasi(z*120, -60); b.olc(z*(1-.16*kulak*z*math.sin(1.)), 1); p = egri([(-20, -110), (70, -170), (190, -160), (270, -80), (270, 40), (200, 150), (120, 220), (60, 200), (10, 110), (-20, 0)]); b.parca(p, kar(col, K, .25), 'kece', 6, 40, 18, ton=('r', 120, 0, 190, kar(col, (226, 160, 150), .45))); [b.kivrim(q, 18, 8, p) for q in ([(20, -80), (120, -60), (220, 0)], [(20, -20), (110, 20), (170, 100)], [(10, 40), (70, 100), (100, 180)])]; b.dikis(egri([(76, -156), (186, -146), (256, -74), (256, 38), (190, 140), (118, 206)], False), kar(col, (20, 8, 24), .5), 12, 9, 3); b.restore()
    B_ = egri([(0, -224), (-46, -250), (-110, -236), (-156, -170), (-170, -70), (-156, 30), (-120, 120), (-70, 180), (0, 200), (70, 180), (120, 120), (156, 30), (170, -70), (156, -170), (110, -236), (46, -250)]); b.parca(B_, col, 'kece', 16, 110, 56, ton=('r', 0, -130, 230, L)); [b.kabart(egri([(z*60, -190), (z*120, -180), (z*130, -90), (z*66, -80)]), 12, 24, B_) for z in (-1, 1)]; [b.kabart(egri([(z*92, -20), (z*140, -24), (z*136, 26), (z*96, 26)]), -8, 12, B_) for z in (-1, 1)]
    for z in (-1, 1): dis(b, [(z*92, 128), (z*150, 220), (z*190, 330), (z*150, 430)], 46, 6, h=14)
    hortum(b, [(0, -70)]+list(hort) if hort else [(0, -70), (0, 40), (6, 180), (-14, 330), (10, 470), (60, 540), (104, 500)], 150, 50, col, 24)
    p = egri([(-150, -176, 's'), (-108, -248), (-46, -262), (0, -236), (46, -262), (108, -248), (150, -176, 's'), (128, -110), (96, -96, 's'), (70, -30), (34, -20, 's'), (0, 60), (-34, -20, 's'), (-70, -30), (-96, -96, 's'), (-128, -110)]); b.parca(p, ortu, 'kadife', 34, 30, 14); b.kordon(p, susl, 7.5, h=3.6); gunes_(b, 0, -120, 48, susl, LACI, 16, 42); [gunes_(b, z*78, -182, 26, susl, LACI, 12, 42) for z in (-1, 1)]; [sacak(b, [(q[0]-7, q[1]+3), (q[0]+7, q[1]+3)], susl, 30, 6, i) for i, q in enumerate(((-96, -94), (-34, -18), (0, 60), (34, -18), (96, -94)))]
    [fil_goz(b, z*118, 0, 1.0, z, goz, -.3) for z in (-1, 1)]; b.restore()
__all__ = [n for n in globals() if not n.startswith('__')]                                    # alt çizgili adlar da geçsin
