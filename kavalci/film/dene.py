import sys, time; from vitray import *; from figur import *
def ev(v, x, y, w, h, duvar, dam, tohum, cati=1.0):
    """üçgen alınlıklı ahşap ev; (x,y) sol alt"""
    r = random.Random(tohum); k = v.kur
    for i in range(3):
        for j in range(3): v.cam(cok([(x+w*j/3, y-h*i/3), (x+w*(j+1)/3, y-h*i/3), (x+w*(j+1)/3, y-h*(i+1)/3), (x+w*j/3, y-h*(i+1)/3)]), r.choice(duvar), k*.7, tohum*31+i*3+j)
    a = w*cati; T = (x+w/2, y-h-a); 
    v.cam(cok([(x-w*.09, y-h+6), (x+w/2, y-h-a), (x+w/2, y-h+6)]), dam, k, tohum*31+20); v.cam(cok([(x+w*1.09, y-h+6), (x+w/2, y-h-a), (x+w/2, y-h+6)]), ton(dam, .8), k, tohum*31+21)
    for i in range(1, 6): u = i/6; v.cz(egri([(x-w*.09+(w*.59)*u, y-h+2-a*u), (x+w/2, y-h-a*u*.92+8), (x+w*1.09-(w*.59)*u, y-h+2-a*u)]), 3.5, a=170)
    for j in (0, 1): xx = x+w*(.2+.42*j); v.cam(egri([(xx, y-h*.45), (xx, y-h*.78), (xx+w*.1, y-h*.88), (xx+w*.2, y-h*.78), (xx+w*.2, y-h*.45)], True, .3), SARI, k*.8, tohum*31+25+j)
    v.cam(egri([(x+w*.38, y), (x+w*.38, y-h*.3), (x+w*.5, y-h*.38), (x+w*.62, y-h*.3), (x+w*.62, y)], True, .3), KAHVE, k*.8, tohum*31+30)
def kare(t=2.):
    v = Vit(); v.kur = 8
    mozaik(v, (-20, -20, 1940, 800), 105, [KOBALT, KOBALT, ton(KOBALT, 1.2), GOK, ton(KOBALT, .8), GECE], 4, 7)
    x = -30
    for i, (w, h, d, dm) in enumerate(((190, 230, (AK, SUT, ACIK), YAKUT), (160, 300, (SARI, KEHRI, AK), ZUMRUT), (210, 210, (SUT, AK), KIZIL), (150, 270, (VISNE, 'C98A9A'), KEHRI), (200, 230, (AK, SUT, ACIK), YAKUT), (170, 300, (KEHRI, SARI), MOR), (220, 220, (AK, SUT), ZUMRUT), (170, 280, (VISNE, 'C98A9A'), KIZIL), (200, 220, (SUT, AK), YAKUT))): ev(v, x, 700, w, h, d, dm, 11+i, .8); x += w+26
    mozaik(v, (-20, 690, 1940, 1110), 60, [YOSUN, ZUMRUT, ton(YOSUN, .8), ton(ZUMRUT, 1.2), 'A3B84A'], 9, 7)
    v.kur = 9
    v2 = [(210, 1010, 1.18, dict(r1=GOK, r2=YAKUT, kol=(1.9, -2.2), bacak=(.5, -.4), diz=(.2, .7), tohum=2)), (420, 900, 1.05, dict(r1=KIZIL, r2=GOK, sac='5A3418', kol=(.9, 1.2), bacak=(.1, -.1), etek=True, sacb='uzun', tohum=3)), (610, 1030, 1.2, dict(r1=SARI, r2=ZUMRUT, sac='7A4A26', kol=(-1.2, 2.4), bacak=(.7, -.5), diz=(0, .9), egil=.12, tohum=4)), (800, 905, 1.02, dict(r1=ZUMRUT, r2=VISNE, sac=SARI, kol=(-.6, -.9), bacak=(-.2, .3), sacb='uzun', etek=True, tohum=5))]
    for x, y, s, d in v2:
        with v.yer(x, y, s): cocuk(v, t, **d)
    v.kur = 11
    with v.yer(1440, 1035, 1.04): kavalci(v, t)
    return v
if __name__ == '__main__':
    t0 = time.time(); v = kare(); t1 = time.time(); a = isik(v, 2., odak=[(1500, 380, 420, .5)]); t2 = time.time(); cv2.imwrite(sys.argv[1], a); print(round(t1-t0, 2), round(t2-t1, 2))
