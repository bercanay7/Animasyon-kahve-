"""Ortak eşya: tahta at, okun ucundaki kâğıt, kese. Birkaç sahnede aynı nesne görünür; o yüzden tek yerde çizilir."""
from ortak import *
AHSAP = rgb('cf9a5c')
def tahtaat(b, x, y, s=1., a=0., yon=1, eski=0., kosum=0., golge=True, dizgin=True):
    """Oyuncak at; (x,y) gövde ortası, ayak tabanı y+96. a: yan yatışı. eski: boyası dökülmüş. kosum: üstünden taşan taşlı at takımı."""
    b.save(); b.tasi(x, y); b.olc(s*yon, s); (b.olc(1, 1-.40*sm(abs(a), 1.0, 1.7)) if abs(a) > 1 else None); b.don(a); L = _L(b); c = kar(AHSAP, rgb('a98a66'), eski); K = kar(c, SEPYA, .55); eg = kar(LAL, rgb('a8705c'), eski*.75)
    if golge: b.save(); b.don(-a); b.yika(daire(6, 96 if abs(a) < .5 else 74, 118, 15), SEPYA, .5*float(golge), 9); b.restore()
    def bac(x0, x1, w0, w1, k): p = egri([(x0-w0, 28, 's'), (x0+w0, 28, 's'), (x1+w1, 92), (x1+w1*.6, 98, 's'), (x1-w1, 98, 's'), (x1-w1-1, 90)]); b.boya(p, kar(c, K, k)); b.kontur(p, 4.4*L, en=40)
    bac(-44, -40, 14, 9, .5); bac(42, 60, 13, 9, .5)
    if kosum < 1: ku = firca([(-86, -24), (-112, -6), (-120, 34), (-112, 62)], 26, uc=(.5, .1), bas=(.5, 1., .9, .2)); b.hat(ku, kar(MUREKKEP, rgb('6a5a4e'), eski*.6)); [b.hat(firca([(-88, -22), (-116+9*i, 4), (-122+13*i, 60+6*i)], 5, uc=(.6, .1)), kar(MUREKKEP, K, .5)) for i in range(3)]
    g = egri([(-92, 2), (-96, -24), (-78, -44), (-40, -44), (6, -40), (30, -58), (44, -96), (56, -122), (58, -140, 's'), (72, -126), (98, -112), (122, -84), (126, -66), (112, -56), (90, -64), (78, -58), (74, -28), (70, 6), (52, 30), (0, 34), (-60, 32)]); b.boya(g, c); b.save(); b.kirp(g); b.yika(egri([(-110, 8), (-20, 18), (70, 2), (90, 60), (-110, 60)]), K, .6, 9); [kivrim(b, P, 2.4, K, .7) for P in ([(-84, -18), (-30, -24), (30, -16), (66, -30)], [(-88, 2), (-30, -2), (40, 6), (70, -6)], [(50, -98), (70, -84), (96, -90)])]; b.restore(); b.kontur(g, 5.*L, en=80)
    bac(-66, -76, 15, 10, 0.); bac(52, 42, 14, 10, 0.); ek = egri([(-84, 10), (-50, 4), (-44, 34), (-80, 40)]); b.yika(ek, c, .01)
    ye = ornek([(56, -126), (40, -96), (26, -58), (10, -42)], 9); [b.hat(firca([tuple(q), (q[0]-16-3*(i % 2), q[1]+4), (q[0]-22-4*(i % 3), q[1]+22)], 12, bas=(.6, 1., .1)), kar(MUREKKEP, rgb('6a5a4e'), eski*.5)) for i, q in enumerate(ye[:-1])]
    e = egri([(-52, -46, 's'), (8, -42, 's'), (14, 8, 's'), (-18, 14), (-54, 8, 's')]); b.boya(e, eg); b.altin(egri([(-50, 0), (-18, 5), (12, 0)], False), 1-.6*eski, 5); [b.altin(daire(u, v, 4.6), 1-.7*eski) for u, v in ((-36, -24), (-18, -20), (0, -24), (-27, -8), (-9, -8))]; b.kontur(e, 4.*L, en=40); ka = egri([(-48, -44), (-44, -62), (-26, -50), (-8, -48), (8, -62), (12, -42), (-18, -36)]); b.boya(ka, kar(eg, SEPYA, .35)); b.kontur(ka, 4.*L, en=40)
    b.boya(daire(84, -98, 6.4, 7.4), MUREKKEP); b.boya(daire(86, -101, 2.2), AK); kivrim(b, [(108, -70), (116, -72), (122, -76)], 3.2)
    if dizgin: b.hat(firca([(104, -106), (100, -84), (92, -64)], 6.5, uc=(.8, .8), us=.15), eg); b.hat(firca([(96, -82), (60, -70), (22, -56)], 5, uc=(.8, .8), us=.15), eg)
    if eski > .2:                                                                            # dökülen boya, ince çatlak
        for u, v, r_ in ((-40, -34, 7), (-8, -30, 9), (2, 0, 6), (-30, 2, 5), (-46, -10, 5)): b.boya(daire(u, v, r_*1.3*eski, r_*.8*eski), kar(c, K, .15))
        kivrim(b, [(20, -36), (34, -10), (28, 20)], 2.6, K, .9*eski); kivrim(b, [(-70, -30), (-64, -6), (-72, 22)], 2.2, K, .8*eski)
    if kosum > 0:                                                                            # koca atın takımı, küçük atın üstünde
        k = kosum; b.save(); b.tasi(0, -60*(1-sm(k))); b.kat(min(1, k*2)); o = egri([(-98, -58, 's'), (-20, -46), (44, -62, 's'), (62, 70), (30, 92), (-30, 84), (-86, 96), (-112, 64)]); b.boya(o, LACIVERT); b.desen(o, bulut(), -98, -58, .8); b.kontur(o, 5*L, en=70); b.altin(egri([(-106, 62), (-60, 82), (0, 76), (56, 66)], False), 1., 8); [(b.hat(firca([(-104+17*i, 78+5*math.sin(i*1.3)), (-104+17*i, 104+5*math.sin(i*1.3))], 6), SAFRAN)) for i in range(10)]
        for P in ([(46, -126), (74, -112), (104, -118)], [(98, -116), (96, -86), (88, -58)], [(58, -124), (66, -84), (84, -62)]): b.hat(firca(P, 17, uc=(.8, .8), us=.15), LAL); b.altin(firca(P, 7, uc=(.8, .8), us=.15))
        for u, v, r_, tc in ((98, -114, 11, ZUMRUT), (62, -100, 9, NAR), (90, -62, 9, LACIVERT), (-20, 20, 15, LAL), (-64, 30, 11, ZUMRUT), (24, 24, 11, ZUMRUT)): b.altin(daire(u, v, r_)); b.boya(daire(u, v, r_*.55), tc); b.kontur(daire(u, v, r_), 3.4*L, en=24)
        tu = firca([(70, -132), (78, -176), (100, -204)], 22, bas=(.3, 1., .1)); b.hat(tu, LAL); b.restore(); b.restore()
    b.restore()
NOTC = rgb('8a1a1a')
def notk(b, x, y, w=900, h=560, a=0., u=1., g=1., delik=True, ac=1., yz=1.):
    """Okun ucundaki kâğıt. u: satırlar; g: 'gitme' belirir; ac: dikey açılma (rulo). Filmin başında, ok gecesinde ve babanın elinde aynı kâğıt."""
    b.save(); b.tasi(x, y); b.don(a); L = _L(b); hh = h*ac; p = egri([(-w/2, -h/2, 's'), (-w*.2, -h/2-5), (w*.25, -h/2+3), (w/2, -h/2, 's'), (w/2+5, -h/2+hh*.5), (w/2-2, -h/2+hh, 's'), (w*.1, -h/2+hh+4), (-w/2+2, -h/2+hh, 's'), (-w/2-5, -h/2+hh*.5)])
    b.save(); b.tasi(16, 22); b.yika(p, SEPYA, .6, 16); b.restore(); b.boya(p, rgb('f6e9cc'), ton=(-w/2, -h/2, w/2, h/2, rgb('ead7ae'))); b.save(); b.kirp(p); b.yika(dik(-w/2, -h/2+hh-46, w/2, -h/2+hh+20), SEPYA, .30*(1-sm(ac, .80, .99)), 16)
    R = [(-.12, 0), (.72, .0), (3.34, .0), (4.16, .12)]; st = h/5.6
    for i, (j, k) in enumerate(R): v = min(1., max(0., u*4-i)); (yaziz(b, -w*.40+w*k, w*.40-(w*.12 if i == 0 else 0), -h/2+st*(j+.92), h*.045, 141+i, v, MUREKKEP, .85*yz) if v > 0 else None)
    b.restore(); b.kontur(p, 4.6*L, SEPYA, en=90)
    if delik: q = egri([(w*.36, -h*.41), (w*.385, -h*.45), (w*.41, -h*.40), (w*.395, -h*.345), (w*.37, -h*.36)]); b.boya(q, rgb('3a2a22')); b.kontur(q, 3*L, en=20)
    if 0 < g < 1: b.save(); b.kirp(p); yaziz(b, -w*.30, w*.30, -h/2+st*3.0, h*.075, 777, min(1., g*5+.01), NOTC, .92*(1-sm(g, .3, .85)), h*.022); b.restore(); g = sm(g, .4, 1.)
    if g > 0: by = h*.335; b.save(); b.kirp(p); b.yika(daire(0, -h/2+st*3.0, w*.27, h*.10), SEPYA, .12*g, 26); yazi(b, 'gitme', 0, -h/2+st*3.26, by, g, 1., renk_=NOTC, ara=by*.02); b.restore()
    b.restore()
def kese_(b, x, y, s=1., ag=0., ic=0., sal_=0., c=rgb('7a4a3a')):
    """Kuşağa asılı kese; (x,y) ağzının ortası. ag: ağzı açık; ic: içinden görünen kâğıt."""
    b.save(); b.tasi(x, y); b.don(.05*sal_); b.olc(s); L = _L(b); b.yika(daire(14, 150, 104, 92), SEPYA, .35, 16)
    if ic > 0: b.save(); b.tasi(6, -110*ic); b.don(.10); q = dik(-44, -10, 44, 130, 3); b.boya(q, rgb('f2e3c2')); b.yika(dik(-44, -10, -14, 130), SEPYA, .25, 6); b.kontur(q, 4*L, SEPYA, en=40); b.restore()
    w = lerp(30, 62, ag); g = egri([(-w, 0), (-w-10, 26), (-96, 84), (-108, 156), (-66, 214), (0, 226), (66, 214), (108, 156), (96, 84), (w+10, 26), (w, 0), (0, 12*ag+4)]); b.boya(g, c); b.desen(g, nokta(rgb('c99a5a'), 30), 0, 0, 1.5, a=.9); b.save(); b.kirp(g); b.yika(egri([(-120, 40), (-60, 60), (-50, 200), (-120, 240)]), MUREKKEP, .45, 16); [kivrim(b, [(u*w*.8, 4), (u*w*1.0, 50), (u*84, 120)], 3.4, a=.7) for u in (-.9, -.45, 0, .45, .9)]; b.restore(); b.kontur(g, 5*L, en=70)
    b.hat(firca([(-w-8, 24), (0, 34), (w+8, 24)], 10, uc=(.8, .8), us=.1), HARDAL); b.kontur(firca([(-w-8, 24), (0, 34), (w+8, 24)], 10, uc=(.8, .8), us=.1), 2.6*L, en=30)
    for u, v in ((62, 86), (80, 66)):                                                          # ip yana sarkar, ucu püskül
        b.hat(firca([(w-6, 28), (w+22, 34), (w+u*.5, v)], 5, uc=(.9, .7), us=.1), HARDAL); X_, Y_ = w+u*.5, v; b.hat(firca([(X_, Y_-4), (X_+1, Y_+9)], 10, uc=(.9, .9), us=.1), rgb('a8742c')); [b.hat(firca([(X_-4+2.7*j, Y_+6), (X_-7+4.6*j, Y_+30)], 2.8, uc=(.9, .4), us=.2), HARDAL if j % 2 else rgb('a8742c')) for j in range(4)]
    b.restore()
__all__ = [n for n in globals() if not n.startswith('_')]+['_L']
