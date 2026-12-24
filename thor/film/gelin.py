"""Duvaklı Thor, önden yakın plan."""
import sys, math; from cizim import *; from dokuma import Kumas
TEN = R('DDB596')
def sag(p): return [(-x, y) for x, y in p]
def thor(t, x, y, sc=1., kas=1., kor=1., ac=0., nefes=0., bak=0., kirp=0.):
    """kas: çatıklık 0..1, kor: gözdeki ateş 0..1, ac: duvağın kalkışı 0..1 (0 göz hizasında)"""
    t.yer(x, y, sc)
    # omuz ve gelin giysisi
    om = [(-150, 190), (-460, 250), (-660, 390), (-740, 800), (740, 800), (660, 390), (460, 250), (150, 190)]; t.dolu(om, MAV, kal=11)
    for s in (1, -1):
        k = [(s*460, 250), (s*660, 390), (s*740, 800), (s*500, 800), (s*410, 500)]; t.cizgili(k, (MAV, MAV, CIV), 26, .5*s); t.cizgi(k, KAH, 9, True)
    gog = [(-190, 420), (190, 420), (250, 800), (-250, 800)]; t.dolu(gog, SOM, kal=9); t.cizgili([(-150, 440), (150, 440), (205, 800), (-205, 800)], (KIR, ALT, KIR, KREM), 34, 0.)
    for i in range(9): u = (i-4)/4.; X, Y = u*300, 500-140*u*u+34; t.dolu([(X, Y-40), (X+30, Y), (X, Y+44), (X-30, Y)], ALT if i % 2 else KREM, KAH, 7)      # kolye
    # saç: iki kalın kızıl örgü
    sc_ = [(-120, -452), (0, -470), (120, -452), (232, -385), (300, -230), (312, -60), (290, 120), (-290, 120), (-312, -60), (-300, -230), (-232, -385)]; t.dolu(sc_, KIZIL, kal=10)
    for s in (1, -1):
        for q in range(6): y0 = 40+q*86; x0 = s*(318+10*q-3*q*q*.4); t.dolu([(x0-46, y0), (x0, y0-34), (x0+46, y0), (x0+34, y0+70), (x0, y0+98), (x0-34, y0+70)], TURUN if q % 2 else KIZIL, KAH, 8); t.cizgi([(x0-26, y0+16), (x0+4, y0+66)], KIR2, 7)
    # sakal: diş diş kızıl
    sk = [(-235, -40), (-296, 120), (-278, 260), (-190, 376), (-60, 446), (0, 462), (60, 446), (190, 376), (278, 260), (296, 120), (235, -40)]; t.dolu(sk, KIZIL, kal=11)
    def tara(t):
        for i in range(-9, 10):
            x0 = i*31; u = abs(i)/9; yb = 440-190*u*u; t.dolu([(x0-9, 90+40*u), (x0+9, 90+40*u), (x0*.93+4, yb), (x0*.93-4, yb)], TURUN if i % 2 else KIR2, None)
            if i % 2 == 0: t.dolu([(x0-5, 210), (x0+5, 210), (x0*.96, yb-60)], ALT, None)
    t.icine(sk, tara); t.cizgi(sk, KAH, 11, True)
    # yüz
    yz = [(-150, -330), (0, -385), (150, -330), (236, -240), (262, -120), (240, 60), (150, 170), (-150, 170), (-240, 60), (-262, -120), (-236, -240)]; t.dolu(yz, TEN, kal=9)
    for s in (1, -1): t.dolu([(s*240, 60), (s*262, -60), (s*165, 35), (s*120, 160), (s*150, 170)], KIZIL, None); t.disli((s*250, -40), (s*140, 165), TURUN, 46, 30, s)
    bx = bak*14
    for s in (1, -1):                                        # göz: örtülerdeki köprü biçimi, içi kor
        g = [(s*42, -92), (s*62, -138), (s*150, -146+10*kas), (s*182, -96), (s*150, -66), (s*66, -64)]; t.dolu(g, KETEN if kor < .5 else R('F2B24A'), KIR2, 9)
        if kor > .05: t.dolu([(s*108+bx+dx*34*kor, -104+dy*34*kor) for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0))], R('E2561E'), None)
        t.dolu([(s*108+bx+dx, -104+dy) for dx, dy in ((0, -20), (15, 0), (0, 20), (-15, 0))], KAH, None)
        t.dolu([(s*22, -118+34*kas), (s*30, -166+44*kas), (s*215, -196-18*kas), (s*222, -160-14*kas)], KIZIL, KAH, 8)       # kaş
        t.disli((s*40, -150+42*kas), (s*212, -186-16*kas), TURUN, 24, 30, -s)
    if kirp > .5:
        for s in (1, -1): t.dolu([(s*42, -92), (s*62, -138), (s*150, -146+10*kas), (s*182, -96), (s*150, -66), (s*66, -64)], TEN, KIR2, 8); t.cizgi([(s*50, -84), (s*110, -72), (s*174, -92)], KAH, 10)
    if kas > .3: t.cizgi([(-12, -150), (-16, -188)], KIR2, 8); t.cizgi([(12, -150), (16, -188)], KIR2, 8)
    t.dolu([(-26, -70), (26, -70), (64, 44), (-64, 44)], TEN, None); t.cizgi([(-26, -76), (-64, 44), (64, 44), (26, -76)], KIR, 8)           # burun: ters boyunduruk
    bi = [(0, 58), (90, 64), (200, 118), (150, 150), (60, 118), (0, 104), (-60, 118), (-150, 150), (-200, 118), (-90, 64)]; t.dolu(bi, KIZIL, KAH, 8); t.dolu([(-150, 146), (-60, 122), (0, 110), (60, 122), (150, 146), (120, 200), (-120, 200)], KIZIL, None); t.disli((-190, 122), (0, 66), TURUN, 30, 26, 1); t.disli((0, 66), (190, 122), TURUN, 30, 26, 1)
    t.cizgi([(-46, 126), (0, 118), (46, 126)], KAH, 9)
    t.yer(); return t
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
        for k, (X, Y) in enumerate(((330, -140), (372, 20), (404, 175), (436, 325))): [r.dolu([(s*X+dx+q*16, Y+dy) for dx, dy in ((0, -15), (12, 0), (0, 15), (-12, 0))], ALT if q else KIR, None) or al.dolu([(s*X+dx+q*16, Y+dy) for dx, dy in ((0, -15), (12, 0), (0, 15), (-12, 0))], G(1.), None) for q in (-1, 1, 0)]
    for j in range(4):
        for i in range(-3, 4):
            if -270+j*84-ac*200 > -310 and -270+j*84-ac*200 < h: al.dolu([(i*88+44*(j % 2)+dx, -270+j*84-ac*200+dy) for dx, dy in ((0, -13), (11, 0), (0, 13), (-11, 0))], G(.96), None)
    return r.a, al.a[..., 0].copy()
if __name__ == '__main__':
    import metal
    O = '/tmp/claude-0/s/168265060195/scratchpad/thor/'; tac = cv2.imread(O+'metal/tac.png', -1); K = Kumas(1920, 1080, 7.4)
    for ad, ac in (('g2', 0.), ('g3', .78)):
        t = Tuval(KIR); baklava(t, SOM); thor(t, 960, 610, .86); F = K.doku(t.a, duvak(960, 610, .86, ac), yas=.8); F = metal.koy(F, tac, 966, 372, 640, golge=(8, 26, 16, .6)); cv2.imwrite(O+f'film/{ad}.png', (np.clip(F, 0, 1)*255).astype(np.uint8))
