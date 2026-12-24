"""Duvaklı Thor, önden yakın plan."""
import sys, math; from cizim import *; from dokuma import Kumas
TEN = R('DDB596')
def sag(p): return [(-x, y) for x, y in p]
def thor(t, x, y, sc=1., kas=1., kor=0., ac=0., nefes=0., bak=0., kirp=0., giysi='gelin', govde=True, daginik=0., kolye=1., agiz=0., goz=1., baky=0.):
    """kas: çatıklık 0..1, kor: gözdeki ateş 0..1, ac: duvağın kalkışı 0..1 (0 göz hizasında)"""
    t.yer(x, y, sc)
    # omuz ve giysi: 'gelin' mavi gelin bluzu, 'er' kendi yeleği
    ger = giysi == 'gelin'; U1, U2 = (MAV, CIV) if ger else (R('4A4F35'), R('2C2A20'))
    if govde:
        om = [(-150, 190), (-460, 250), (-660, 390), (-740, 800), (740, 800), (660, 390), (460, 250), (150, 190)]; t.dolu(om, U1, kal=11)
        for s in (1, -1):
            k = [(s*460, 250), (s*660, 390), (s*740, 800), (s*500, 800), (s*410, 500)]; t.cizgili(k, (U1, U1, U2) if ger else (KIR2, R('7A3A2C')), 26, .5*s); t.cizgi(k, KAH, 9, True)
        if ger: gog = [(-190, 420), (190, 420), (250, 800), (-250, 800)]; t.dolu(gog, SOM, kal=9); t.cizgili([(-150, 440), (150, 440), (205, 800), (-205, 800)], (KIR, ALT, KIR, KREM), 34, 0.)
        else:
            for s in (1, -1): t.cizgili([(s*20, 330), (s*400, 260), (s*400, 800), (s*20, 800)], (U1, U2, U1, ALT, U1, U2), 30, .72*s)
            t.cizgi([(0, 420), (0, 800)], KREM, 12)
    if ger and kolye:
        for i in range(9):
            u = (i-4)/4.; X, Y = u*300, 500-140*u*u+34
            if (i+.5)/9 <= kolye: t.dolu([(X, Y-40), (X+30, Y), (X, Y+44), (X-30, Y)], ALT if i % 2 else KREM, KAH, 7)      # kolye
    # saç: iki kalın kızıl örgü
    sc_ = [(-120, -452), (0, -470), (120, -452), (232, -385), (300, -230), (312, -60), (290, 120), (-290, 120), (-312, -60), (-300, -230), (-232, -385)]; t.dolu(sc_, KIZIL, kal=10)
    def tel_(t):                                            # saç telleri: ortadan ayrık, yana taranmış (kukuleta okunmasın)
        for s in (1, -1):
            for q in range(7): t.cizgi([(s*(8+q*7), -470+q*4), (s*(70+q*34), -430+q*22), (s*(150+q*30), -330+q*40), (s*(236+q*13), -170+q*46), (s*(262+q*9), 110)], (TURUN, KIR2, ALT)[q % 3], 9)
    t.icine(sc_, tel_); t.cizgi([(0, -472), (0, -372)], KAH, 9); t.cizgi(sc_, KAH, 10, True)
    for s in (1, -1):
        for q in range(6): y0 = 40+q*86; x0 = s*(318+10*q-3*q*q*.4); t.dolu([(x0-46, y0), (x0, y0-34), (x0+46, y0), (x0+34, y0+70), (x0, y0+98), (x0-34, y0+70)], TURUN if q % 2 else KIZIL, KAH, 8); t.cizgi([(x0-26, y0+16), (x0+4, y0+66)], KIR2, 7)
    if daginik > .02:
        for i in range(21): q = math.pi*(.02+.96*i/20); r = 330+daginik*(95+55*math.sin(i*4.7)); c, n = math.cos(q), math.sin(q); t.dolu([(c*285-n*34, -150-n*285-c*34), (c*r*1.02+20*math.sin(i*3.1), -150-n*r), (c*285+n*34, -150-n*285+c*34)], (KIZIL, TURUN)[i % 2], KAH, 7)
    # sakal: diş diş kızıl
    sk = [(-235, -40), (-296, 120), (-278, 260), (-190, 376), (-60, 446), (0, 462), (60, 446), (190, 376), (278, 260), (296, 120), (235, -40)]; t.dolu(sk, KIZIL, kal=11)
    def tara(t):
        for i in range(-9, 10):
            x0 = i*31; u = abs(i)/9; yb = 440-190*u*u; t.dolu([(x0-9, 90+40*u), (x0+9, 90+40*u), (x0*.93+4, yb), (x0*.93-4, yb)], TURUN if i % 2 else KIR2, None)
            if i % 2 == 0: t.dolu([(x0-5, 210), (x0+5, 210), (x0*.96, yb-60)], ALT, None)
    t.icine(sk, tara); t.cizgi(sk, KAH, 11, True)
    if daginik > .02:
        for i in range(-6, 7): x0 = i*46; yb = 450-190*(abs(i)/6.5)**2; t.dolu([(x0-24, yb-30), (x0+24, yb-30), (x0*1.25+16*math.sin(i*5.), yb+daginik*(70+26*math.sin(i*3.3)))], (KIZIL, TURUN)[i % 2], KAH, 7)
    # yüz
    yz = [(-150, -330), (0, -385), (150, -330), (236, -240), (262, -120), (240, 60), (150, 170), (-150, 170), (-240, 60), (-262, -120), (-236, -240)]; t.dolu(yz, TEN, kal=9)
    for s in (1, -1): t.dolu([(s*240, 60), (s*262, -60), (s*165, 35), (s*120, 160), (s*150, 170)], KIZIL, None); t.disli((s*250, -40), (s*140, 165), TURUN, 46, 30, s)
    bx = bak*26
    for s in (1, -1):                                        # göz: örtülerdeki köprü biçimi, içi kor
        g = [(s*42, -92), (s*62, -138), (s*150, -146+10*kas), (s*182, -96), (s*150, -66), (s*66, -64)]; g = [(q[0], -100+(q[1]+100)*goz) for q in g]; t.dolu(g, KETEN if kor < .5 else R('F2B24A'), KIR2, 9)
        if kor > .05: t.dolu([(s*108+bx+dx*34*kor, -104+dy*34*kor) for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0))], R('E2561E'), None)
        t.dolu([(s*108+bx+dx, -104+baky*16+dy) for dx, dy in ((0, -20), (15, 0), (0, 20), (-15, 0))], KAH, None)
        t.dolu([(s*22, -118+34*kas), (s*30, -166+44*kas), (s*215, -196-18*kas), (s*222, -160-14*kas)], KIZIL, KAH, 8)       # kaş
        t.disli((s*40, -150+42*kas), (s*212, -186-16*kas), TURUN, 24, 30, -s)
    if kirp > .5:
        for s in (1, -1): t.dolu([(s*42, -92), (s*62, -138), (s*150, -146+10*kas), (s*182, -96), (s*150, -66), (s*66, -64)], TEN, KIR2, 8); t.cizgi([(s*50, -84), (s*110, -72), (s*174, -92)], KAH, 10)
    if kas > .3: t.cizgi([(-12, -150), (-16, -188)], KIR2, 8); t.cizgi([(12, -150), (16, -188)], KIR2, 8)
    t.dolu([(-26, -70), (26, -70), (64, 44), (-64, 44)], TEN, None); t.cizgi([(-26, -76), (-64, 44), (64, 44), (26, -76)], KIR, 8)           # burun: ters boyunduruk
    gl = max(0., -agiz); bi = [(0, 58), (90, 64), (200+14*gl, 118-74*gl), (150+20*gl, 150-66*gl), (60, 118), (0, 104), (-60, 118), (-150-20*gl, 150-66*gl), (-200-14*gl, 118-74*gl), (-90, 64)]; t.dolu(bi, KIZIL, KAH, 8); t.dolu([(-150, 146), (-60, 122), (0, 110), (60, 122), (150, 146), (120, 200), (-120, 200)], KIZIL, None); t.disli((-190, 122), (0, 66), TURUN, 30, 26, 1); t.disli((0, 66), (190, 122), TURUN, 30, 26, 1)
    if agiz > .03: t.dolu([(-60, 122), (0, 112), (60, 122), (46, 124+70*agiz), (0, 130+84*agiz), (-46, 124+70*agiz)], R('4A1512'), KAH, 8)
    elif agiz < -.03: t.cizgi([(-92, 116+34*agiz), (-46, 130), (0, 134), (46, 130), (92, 116+34*agiz)], KAH, 11)
    else: t.cizgi([(-46, 126), (0, 118), (46, 126)], KAH, 9)
    t.yer(); return t
def uzuv(t, p, en, r, kal=9, cizgi=None):
    """kalın kol: kırık çizgi boyunca şerit"""
    p = np.asarray(p, float); d = np.diff(p, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]+1e-9; n = np.stack([-d[:, 1], d[:, 0]], 1); n = np.vstack([n[:1], (n[:-1]+n[1:])/2, n[-1:]]) if len(p) > 2 else np.vstack([n, n]); w = np.linspace(1.12, .78, len(p))[:, None]*en/2; q = np.vstack([p+n*w, (p-n*w)[::-1]]); t.dolu(q, r, KAH, kal)
    if cizgi: t.cizgili(q, (r, cizgi), 24, .9); t.cizgi(q, KAH, kal, True)
def pence(t, x, y, b=1.):
    t.dolu([(x-58*b, y-40*b), (x+10*b, y-62*b), (x+60*b, y-34*b), (x+62*b, y+30*b), (x+14*b, y+58*b), (x-56*b, y+40*b)], TEN, KAH, 9); [t.cizgi([(x+q*26*b, y-6*b), (x+q*28*b, y+50*b)], KIR, 6) for q in (-1, 0, 1)]
def tam(t, x, y, sc, giysi='er', kol=None, adim=0., egik=0., etek=0., halka=False, **k):
    """ayakta tam boy Thor. (x, y): ayakların yeri; sc: baş ölçüsü; kol: ((dirsek, el), (dirsek, el)) sol/sağ, figür biriminde; adim: -1..1 yürüyüş"""
    Y0 = y-2060*sc; ger = giysi == 'gelin'; U1, U2 = (MAV, CIV) if ger else (R('4A4F35'), R('2C2A20')); t.yer(x, Y0, sc, egik)
    if ger:
        for s in (1, -1): t.dolu([(s*60+adim*60*s, 1960), (s*230+adim*60*s, 1960), (s*270+adim*60*s, 2060), (s*40+adim*60*s, 2060)], KAH, KAH, 6)
        w = 620+etek; sk = [(-320, 860), (320, 860), (w+adim*50, 1990), (-w+adim*50, 1990)]; t.dolu(sk, KIR, kal=11); t.cizgili(sk, (KIR, KIR2, KIR, CIV), 54, .0); t.cizgi(sk, KAH, 11, True)
        on = [(-190, 860), (190, 860), (290+adim*40, 1960), (-290+adim*40, 1960)]; t.dolu(on, KREM, kal=9)
        def onl(t):
            for j in range(9):
                for i in range(-4, 5): X, Y = i*92+46*(j % 2)+adim*20*j/8, 960+j*112; t.dolu([(X, Y-48), (X+36, Y), (X, Y+48), (X-36, Y)], (SOM, ALT)[j % 2], KIR2, 5)
        t.icine(on, onl); t.cizgi(on, KAH, 9, True)
        for y1, r in ((1740, ALT), (1880, MAV)): q = (y1-860)/1130; a = 320+(w-320)*q; dx = adim*50*q; t.dolu([(-a+dx, y1), (-190-100*q+dx, y1), (-196-104*q+dx, y1+64), (-a-16+dx, y1+64)], r, KAH, 6); t.dolu([(a+dx, y1), (190+100*q+dx, y1), (196+104*q+dx, y1+64), (a+16+dx, y1+64)], r, KAH, 6)
    else:
        for s in (1, -1):
            dx = adim*150*s; t.dolu([(s*130+dx*.75-74, 1430), (s*130+dx*.75+74, 1430), (s*130+dx+58, 1970), (s*130+dx-58, 1970)], KIR, kal=10); t.dolu([(s*130+dx-72, 1960), (s*130+dx+72, 1960), (s*130+dx+110, 2060), (s*130+dx-110, 2060)], KAH, KAH, 6)
            b = [(s*8, 900), (s*330, 900), (s*350+dx*.4, 1180), (s*240+dx*.75, 1480), (s*50+dx*.75, 1480), (s*8, 1120)]; t.dolu(b, R('8C6B3C'), kal=11); t.cizgili(b, (R('8C6B3C'), R('8C6B3C'), KAH), 52, .06*s); t.cizgi(b, KAH, 11, True)
    gv = [(-150, 190), (-440, 250), (-380, 560), (-335, 930), (335, 930), (380, 560), (440, 250), (150, 190)]; t.dolu(gv, U1, kal=11)
    if ger: t.cizgili([(-150, 440), (150, 440), (120, 880), (-120, 880)], (KIR, ALT, KIR, KREM), 34, 0.)
    else:
        for s in (1, -1): t.cizgili([(s*14, 330), (s*400, 260), (s*372, 560), (s*330, 900), (s*14, 900)], (U1, U2, U1, ALT, U1, U2), 30, .72*s)
        t.cizgi([(0, 420), (0, 880)], KREM, 12)
    t.dolu([(-345, 870), (345, 870), (350, 960), (-350, 960)], ALT if ger else KAH, KAH, 9); t.dolu([(-60, 860), (60, 860), (60, 970), (-60, 970)], KREM if ger else ALT, KAH, 8)
    kol = kol or (((-600, 620), (-420, 930)), ((600, 620), (420, 930)))
    for s, (E, H) in zip((-1, 1), kol): uzuv(t, [(s*400, 320), E, H], 190, U1 if ger else KIR2, 10, U2 if ger else R('7A3A2C')); halka and [t.dolu([(E[0]+(H[0]-E[0])*q-62-8, E[1]+(H[1]-E[1])*q-20), (E[0]+(H[0]-E[0])*q+62, E[1]+(H[1]-E[1])*q-20), (E[0]+(H[0]-E[0])*q+62, E[1]+(H[1]-E[1])*q+22), (E[0]+(H[0]-E[0])*q-62-8, E[1]+(H[1]-E[1])*q+22)], KIR, KAH, 7) for q in (.42, .62, .82)]; pence(t, H[0], H[1], 1.05)
    M = t.M; c, n = math.cos(egik), math.sin(egik); ks = k.pop('sal', 0.); thor(t, x+ks, Y0, sc, giysi=giysi, govde=False, **k); return x+ks, Y0, sc
def tacyer(x, y, sc): return x+6*sc, y-288*sc, 744*sc
def duvak(x, y, sc=1., ac=0., sal=0.):
    """saydam keten: tacın altından iner, ön kanadı buruna, yanları göğse. ac: ön kanadın kalkışı. (renk, saydamsızlık)"""
    r = Tuval(KETEN); al = Tuval((0., 0., 0.)); G = lambda q: (q, q, q); h = 30-ac*300
    for t in (r, al): t.yer(x, y, sc)
    on = [(-285, -330), (285, -330), (330, -100), (300+sal, h), (150, h+26), (0, h+34), (-150, h+26), (-300+sal, h), (-330, -100)]; al.dolu(on, G(.46), None)
    for i in range(-3, 4):                                    # kıvrım: üst üste gelen yerde ağ sıklaşır
        a = i*84; al.cizgi([(a*.8, -330), (a+14*math.sin(i*2.), h+20)], G(.74), 12)
    for s in (1, -1):
        yn = [(s*250, -350), (s*350, -210), (s*430, 60), (s*520+sal, 420), (s*360+sal, 470), (s*310, 200), (s*300, -60)]; al.dolu(yn, G(.86), None); r.dolu(yn, R('DDD0B4'), None)
        for k in range(4): r.cizgi([(s*(285+k*26), -300+k*30), (s*(338+k*38), 100), (s*(384+k*44)+sal, 440-k*12)], R('C3B492'), 8); al.cizgi([(s*(270+k*26), -300+k*30), (s*(320+k*38), 100), (s*(368+k*44)+sal, 446-k*12)], G(.95), 9)
        al.dolu([(s*352+sal, 436), (s*523+sal, 386), (s*528+sal, 424), (s*360+sal, 476)], G(1.), None); r.disli((s*358+sal, 470), (s*528+sal, 420), KIR, 44, 34, -s); r.cizgi([(s*356+sal, 442), (s*522+sal, 392)], CIV, 9)
    al.cizgi([(-300+sal, h), (-150, h+26), (0, h+34), (150, h+26), (300+sal, h)], G(1.), 22); r.cizgi([(-300+sal, h-6), (-150, h+20), (0, h+28), (150, h+20), (300+sal, h-6)], KIR, 8)
    for s in (1, -1):
        for k, (X, Y) in enumerate(((330, -140), (372, 20), (404, 175), (436, 325))): (r.dolu([(s*X, Y-24), (s*X+18, Y), (s*X, Y+24), (s*X-18, Y)], KIR, None), al.dolu([(s*X, Y-24), (s*X+18, Y), (s*X, Y+24), (s*X-18, Y)], G(1.), None))
    for j in range(4):
        for i in range(-3, 4):
            if -270+j*84-ac*200 > -310 and -270+j*84-ac*200 < h: al.dolu([(i*88+44*(j % 2)+dx, -270+j*84-ac*200+dy) for dx, dy in ((0, -13), (11, 0), (0, 13), (-11, 0))], G(.96), None)
    return r.a, al.a[..., 0].copy()
if __name__ == '__main__':
    import metal
    O = '/tmp/claude-0/s/168265060195/scratchpad/thor/'; tac = cv2.imread(O+'metal/tac.png', -1); K = Kumas(1920, 1080, 7.4)
    for ad, ac in (('g2', 0.), ('g3', .78)):
        t = Tuval(KIR); baklava(t, SOM); thor(t, 960, 610, .86); F = K.doku(t.a, duvak(960, 610, .86, ac), yas=.8); F = metal.koy(F, tac, 966, 372, 640, golge=(8, 26, 16, .6)); cv2.imwrite(O+f'film/{ad}.png', (np.clip(F, 0, 1)*255).astype(np.uint8))
