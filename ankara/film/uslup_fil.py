"""Üslup karesi: fil anı."""
import sys, time
from esya import *
GX, GY = 770, 330
def ciz(b, t=1.2):
    gok(b, 1000, -420, rgb('d9742c'), rgb('f0ab44'), 34, None, 17, tohum=2, ton=.07)
    b.parca(daire(GX, GY, 150), rgb('f7cf6c'), 'bez', 3, 60, 8, kal=.6); b.dikis(daire(GX, GY, 132), rgb('fff0c0'), 14, 12, 4)
    P = [(-60, 640), (300, 600), (700, 640), (1100, 590), (1500, 600), (1980, 560)]; q = tepe(b, P, rgb('c4713a'), h=4, kabH=14); tarla(b, q, P, 3, rgb('d08a44'), rgb('b4683a'), 9, 150, .8, .20)
    mizrak(b, np.linspace(-20, 1160, 52), 650, 490, rgb('6e3226'), 4, rgb('e8c58a'), 3, .04, (rgb('a03030'), rgb('d58a34')))
    f = Bez(saydam=True); fil_on(f, 70, 540, .36, t=t, tohum=4); fil_on(f, 480, 600, .27, tohum=5); fil_on(f, 1180, 560, .30, tohum=7); f.pusla(rgb('e8a052'), .50); b.koy(f.resim())
    for i, (x, y, s) in enumerate(((120, 800, 1.0), (640, 780, 1.0), (1100, 770, .9))): bulut(b, x, y, s, rgb('e9ab60'), .84, tohum=i, ic=rgb('f8dca0'))
    for i, (x, y, s) in enumerate(((760, 1000, 1.5), (1180, 980, 1.3))): bulut(b, x, y, s, rgb('eeb66a'), .86, tohum=i+4, ic=rgb('fbe2ac'), h=26)
    fil_yan(b, 1640, 1360, 1.47, faz=.4, hort=[(-440, -560), (-552, -520), (-660, -560), (-722, -680), (-696, -800), (-600, -836), (-560, -776)], agiz=1., kulak=.5, tohum=1, t=t)
    for i, (x, y, s) in enumerate(((1500, 1130, 1.5), (1890, 1090, 1.5))): bulut(b, x, y, s, rgb('f3c47c'), .88, tohum=i+9, ic=rgb('fff0c8'), h=60)
    at_boyun(b, 640, 930, [(585, 1010), (520, 1130), (470, 1260)], 150, 270, DORU, SIYAH, 2)
    b.save(); b.tasi(330, 690); bust(b, 0, 0, 1.42, 1, rgb('8f1622'), 'cinte', rgb('5a3320'), uz=420, tohum=3)
    yuz(b, 0, 0, 1.42, sakal=rgb('a4501f'), sakalt='top', goz=1.32, kas=.9, agiz=.85, bak=(.6, -.6), a=-.10, ten=rgb('e3b088'))
    sarik(b, -14, -106, 174, 118, tas=NAR, seritr=ALTIN, a=-.10, col=rgb('f4ead2')); b.restore()
    at_bas(b, 650, 890, 1.6, -.30, DORU, SIYAH, 1.3, kulak=.9, agiz=.5, dizgin=LACI, akitma=FIL, soluk=1.)
def isikla(b, **k):
    ar = arka_ciz(lambda c: (c.drawPaint(_p(Shader=skia.GradientShader.MakeRadial((GX, GY), 1350, [renk((255, 220, 130)), renk((255, 140, 50)), renk((130, 34, 24))], [0, .42, 1])))))*1.2
    return isla(b, key=(.45, -.72, .60), kr=(1.25, .98, .66), ort=(.36, .30, .34), yer=(.20, .11, .05), noktalar=[(620, 560, 420, 620, (.70, .46, .24))], arka=ar, poz=1.05, **k)
if __name__ == '__main__': t0 = time.time(); b = Bez(); ciz(b); print('ciz', time.time()-t0); yaz(sys.argv[1], isikla(b))
