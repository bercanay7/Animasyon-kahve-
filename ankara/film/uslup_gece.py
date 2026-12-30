"""Üslup karesi: sakin gece."""
import sys, time
from esya import *
def ciz(b, t=1.2):
    AX, AY = 1450, 235
    gok(b, 560, -520, rgb('131d4c'), rgb('2a3f80'), 34, None, 17, tohum=4, ton=.12, kal=.7)
    yildizlar(b, 170, 3, 560, t=t, sk=(AX, AY, 210)); ay(b, AX, AY, 124)
    P = [(-60, 500), (260, 440), (560, 500), (900, 420), (1300, 510), (1650, 452), (1980, 490)]; q = tepe(b, P, rgb('5a6eae'), 'kadife', 5, 24, 90, None); tarla(b, q, P, 5, rgb('6474b8'), rgb('4a7aa0'), 9, 120, .8, .22)
    for i, (x, y, s) in enumerate(((300, 560, 1.1), (980, 540, 1.3), (1700, 560, 1.1))): bulut(b, x, y, s, rgb('8fa0dc'), .34, tohum=i+3, en=1.4, h=8)
    for i, (x, y, s) in enumerate(((1130, 478, .26), (1186, 494, .30), (1262, 508, .24))): cadir(b, x, y, s, (KIZIL, FIL, CIVIT)[i], 1., i)
    P = [(-60, 640), (300, 575), (700, 640), (1150, 556), (1560, 640), (1980, 566)]; q = tepe(b, P, rgb('3c4f92'), 'kadife', 9, 28, 90, None); tarla(b, q, P, 7, rgb('4a4f9c'), rgb('2f6a8a'), 8, 170, .85, .34)
    for i, (x, y, s) in enumerate(((150, 618, .66), (268, 596, .5), (1800, 612, .78), (640, 644, .5), (1360, 612, .46))): agac(b, x, y, s, rgb('5b7d74'), i, t)
    for i, (x, y, s) in enumerate(((420, 790, 1.2), (1200, 770, 1.3), (1880, 780, 1.))): bulut(b, x, y, s, rgb('7f92d4'), .30, tohum=i+7, en=1.4, h=12)
    P = [(-60, 800), (400, 742), (900, 800), (1400, 736), (1980, 790)]; tepe(b, P, rgb('2b3a76'), 'kadife', 14, 34, 90, None); ot(b, np.linspace(30, 1900, 26)+18*np.sin(np.arange(26)*2.1), lambda x: float(np.interp(x, [p[0] for p in P], [p[1] for p in P]))+16, .8, rgb('5f7fa8'), 2, t)
    yolcuk(b, [(1990, 640), (1740, 690), (1560, 770), (1000, 890), (300, 940), (-80, 960)], (16, 190), rgb('8f97c4'), 18)
    tahtirevan(b, 800, 962, .92, 1, .7, 1., t, .9, rgb('9c1c30'), uc=SAFRAN, perde=.6, aortu=rgb('24407e'))
    yk = dict(sakal=rgb('3a2a26'), sakalt='kisa', goz=.8, ten=rgb('c08a62'), tohum=4, bak=(.8, 0))
    adam(b, 1640, 950, .80, 1, rgb('2f6b58'), faz=.9, yur=1., yuzk=yk, baslik=lambda q: sarik(q, -2, -76, 110, 74, tepe=KIREM, tohum=5), kusak=KIREM, kol1=((-30, 74), (6, 132)), kol2=((62, 34), (128, 2)), t=t, egil=.05); fener(b, 1640+.80*214, 950-.80*392, 1.35)
    P = [(-60, 1010), (500, 975), (1100, 1022), (1600, 985), (1980, 1020)]; tepe(b, P, rgb('18224e'), 'kadife', 30, 34, 70, None); ot(b, np.linspace(-10, 1930, 22)+30*np.sin(np.arange(22)*1.7), lambda x: float(np.interp(x, [p[0] for p in P], [p[1] for p in P]))+26, 1.5, rgb('3d5a86'), 3, t, GUL)
    return AX, AY
def isikla(b, A):
    ar = arka_ciz(lambda c: (c.drawPaint(_p(Shader=skia.GradientShader.MakeRadial(A, 1150, [renk((150, 160, 215)), renk((104, 124, 205)), renk((26, 34, 90))], [0, .30, 1])))))*.62
    return isla(b, key=(.42, -.72, .50), kr=(.50, .60, .92), ort=(.13, .165, .31), yer=(.05, .05, .10), noktalar=[(1812, 676, 130, 430, (3.6, 1.90, .66)), (800, 770, 200, 330, (1.5, .70, .26)), (A[0], 470, 420, 620, (.30, .36, .54))], arka=ar, poz=1.25, parla=.8)
if __name__ == '__main__': t0 = time.time(); b = Bez(); A = ciz(b); print('ciz', time.time()-t0); yaz(sys.argv[1], isikla(b, A))
