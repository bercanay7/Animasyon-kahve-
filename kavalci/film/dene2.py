import sys, time; from vitray import *; from figur import *; from dene import ev
def tas(v, y0, y1, n, renkler, tohum):
    """kaldırım: sıra sıra taş"""
    r = random.Random(tohum); y = y0
    for i in range(n):
        h = (y1-y0)*(.5+i)/(n*n/2); x = -40-r.uniform(0, 120)
        while x < W+40: w = h*r.uniform(1.5, 2.9); v.cam(egri([(x, y), (x+w*.5, y-3), (x+w, y), (x+w, y+h), (x+w*.5, y+h+3), (x, y+h)], True, .15), r.choice(renkler), None, r.randint(0, 9999)); x += w
        y += h
def cali(v, x, y, s, renk, tohum):
    r = random.Random(tohum)
    for k in range(5): a = -pi/2+(k-2)*.42+r.uniform(-.1, .1); L = s*(1.1-.12*abs(k-2)); p = (x+L*cos(a), y+L*sin(a)); q = uzuv([(x, y), (x+L*.5*cos(a)-6, y+L*.5*sin(a)), p], [s*.1, s*.34, s*.04]); v.cam(q, renk, v.kur*.7, tohum*10+k); v.cz(egri([(x, y), (x+L*.5*cos(a)-6, y+L*.5*sin(a)), p]), 3.6)
def kare(t=2.):
    v = Vit(); v.kur = 8
    ust = cok([(0, 0), (W, 0), (W, 760), (0, 760)]); mozaik(v, (-20, -20, 1940, 760), 80, [KOBALT, KOBALT, ton(KOBALT, 1.15), ton(KOBALT, .85), ton(GOK, .85)], 4, 7, oyna=.12); bezekli(v, ust, .42)
    x = -60; r = random.Random(3)
    for i, (w, h, d, dm) in enumerate(((180, 230, (AK, SUT, ACIK), YAKUT), (140, 330, (KEHRI, SARI), ZUMRUT), (200, 200, (SUT, AK), KIZIL), (130, 300, (VISNE, 'A8596B'), KEHRI), (190, 240, (AK, SUT, ACIK), YAKUT), (150, 350, (KEHRI, SARI), MOR), (200, 220, (AK, SUT), ZUMRUT), (150, 300, (VISNE, 'A8596B'), KIZIL), (190, 230, (SUT, AK), YAKUT), (160, 330, (KEHRI, SARI), ZUMRUT), (180, 230, (SUT, AK), KIZIL))): v.kur = 6.5; ev(v, x, 742, w, h, d, dm, 11+i, .95); x += w+10
    v.kur = 7; tas(v, 735, 1090, 5, [ton(YOSUN, .75), ZUMRUT, ton(KAHVE, .9), ton(YOSUN, 1.), ton(ZUMRUT, .8), 'A08A3C'], 5)
    for i, (x, y, s) in enumerate(((60, 800, 90), (1010, 790, 80), (1180, 1075, 120))): cali(v, x, y, s, (ZUMRUT, YOSUN)[i % 2], 40+i)
    v.kur = 9
    for x, y, s, d in [(250, 1010, 1.2, dict(r1=GOK, r2=YAKUT, kol=(1.9, -2.2), bacak=(.5, -.4), diz=(.2, .7), tohum=2)), (460, 905, 1.08, dict(r1=KIZIL, r2=GOK, sac='5A3418', kol=(.9, 1.2), bacak=(.1, -.1), etek=True, sacb='uzun', tohum=3)), (670, 1035, 1.24, dict(r1=SARI, r2=ZUMRUT, sac='7A4A26', kol=(-1.2, 2.4), bacak=(.7, -.5), diz=(0, .9), egil=.12, tohum=4)), (880, 910, 1.05, dict(r1=ZUMRUT, r2=VISNE, sac=SARI, kol=(-.6, -.9), bacak=(-.2, .3), sacb='uzun', etek=True, tohum=5))]:
        with v.yer(x, y, s): cocuk(v, t, **d)
    v.kur = 10
    with v.yer(1420, 1050, .98): kavalci(v, t, ac=.4)
    # üstte ve altta gerçek cam panosu gibi kenar: beyaz file + inci
    for y, yy in ((24, 58), (H-20, H-54)): v.kur = 7; serit(v, [(-30, y), (W/2, y), (W+30, y)], 44, [YAKUT, AK, KOBALT, AK, YAKUT, SARI], 74, tohum=int(y)); inci(v, [(-20, yy), (W/2, yy), (W+20, yy)], 7)
    return v
if __name__ == '__main__':
    t0 = time.time(); v = kare(); t1 = time.time(); a = isik(v, 2., E=1.2, odak=[(1480, 330, 460, .75), (560, 820, 420, .25)]); t2 = time.time(); cv2.imwrite(sys.argv[1], a); print(round(t1-t0, 2), round(t2-t1, 2))
