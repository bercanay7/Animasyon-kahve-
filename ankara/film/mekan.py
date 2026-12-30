"""Mekânlar: otağın içi, taht, sur, sayfa."""
from oyuncu import *
def pano(b, x0, y0, x1, y1, col, ic, sus=ALTIN, h=6, tohum=1):
    """Duvar panosu: kadife zemin, sırma çerçeve, ortada yuvarlak şemse, köşelerde kıvrım."""
    p = dik(x0, y0, x1, y1, 10); b.parca(p, col, 'kadife', h, 60, 22, kal=.9); w, g = x1-x0, y1-y0; cx, cy = (x0+x1)/2, (y0+y1)/2; q = dik(x0+22, y0+26, x1-22, y1-26, 8); b.kordon(q, sus, 6); b.dikis(dik(x0+36, y0+40, x1-36, y1-40, 6), kar(sus, FIL, .3), 10, 9, 2.4)
    if ic is not None: _semse(b, cx, cy, w, ic, col, sus, h)
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)): X, Y = cx+sx*(w/2-48), cy+sy*(g/2-54); b.kordon(egri([(X-sx*2, Y+0-sy*0), (X-sx*34, Y-sy*4), (X-sx*48, Y-sy*24), (X-sx*32, Y-sy*36), (X-sx*20, Y-sy*24)], False), sus, 5); b.kordon(egri([(X, Y), (X-sx*2, Y-sy*34), (X-sx*8, Y-sy*62)], False), sus, 5)
def _semse(b, cx, cy, w, ic, col, sus, h):
    m = egri([(cx+math.cos(a)*(w*.27+(9 if i % 2 else 0)), cy+math.sin(a)*(w*.36+(11 if i % 2 else 0))) for i, a in enumerate(np.linspace(0, 2*math.pi, 17)[:-1])]); b.parca(m, ic, 'atlas', h+6, 24, 12); b.kordon(m, sus, 5.5); gunes_(b, cx, cy, w*.17, sus, col, 12, h+16)
    for z in (-1, 1): b.parca(yaprak(cx, cy+z*w*.40, z*math.pi/2, w*.22, w*.045), sus, 'sirma', h+6, 6, 5, ol=.7)
def sacakli(b, y, d, n, col, sus=ALTIN, h=20, x0=-80, x1=W+80, ust=-100, sal=0.):
    D = dilim([(x0, y), ((x0+x1)/2, y+18+sal), (x1, y)], n, d); p = egri([(x0, ust, 's'), (x1, ust, 's')]+[(a, c) if i % 8 else (a, c, 's') for i, (a, c) in enumerate(D[::-1])]); b.parca(p, col, 'kadife', h, 40, 20); b.kordon(egri([(a, c) if i % 8 else (a, c, 's') for i, (a, c) in enumerate(D)], False), sus, 8, h=4); b.kordon(egri([(x0, y-46), ((x0+x1)/2, y-28+sal), (x1, y-46)], False), sus, 6)
    for i in range(n): a, c = D[i*8+4]; gunes_(b, a, c-d*.72, d*.40, sus, kar(col, SIYAH, .3), 12, h+12)
    for i in range(1, n): a, c = D[i*8]; b.parca(daire(a, c+7, 9), sus, 'sirma', h+8, 7, 7, ol=.6); sacak(b, [(a-8, c+13), (a+8, c+13)], sus, 40, 6, i)
def hali(b, y0, col=rgb('6b1a26'), ic=rgb('24406e'), sus=rgb('d9b56a')):
    """Yer: önden görünen halı, uzağa daralır."""
    X = lambda x, y: 960+(x-960)*(1+(y-y0)/520.); b.parca(yol([(-200, y0), (W+200, y0), (W+200, H+200), (-200, H+200)], True), kar(col, SIYAH, .35), 'kece', 4, 20, 6)
    p = yol([(X(120, y0+14), y0+14), (X(1800, y0+14), y0+14), (X(1800, H+160), H+160), (X(120, H+160), H+160)], True); b.parca(p, col, 'kece', 9, 20, 8); b.kordon(p, sus, 7, met=0)
    y = y0+40
    for k in range(5):
        d = 34*(1+(y-y0)/330.); r = (1+(y-y0)/520.)
        for i in range(-7, 8): x = 960+i*118*r; q = egri([(x-44*r, y+d*.5, 's'), (x, y, 's'), (x+44*r, y+d*.5, 's'), (x, y+d, 's')]); b.parca(q, (ic, sus, ZEYTIN)[(i+k) % 3], 'kece', 13, 8, 5); b.dikis(q, FIL, 7, 7, 2.2)
        y += d*1.5
def otag_ici(b, col=rgb('8c1c2c'), ic=rgb('1f3566'), n=5, dip=760, renk2=None, bos=()):
    b.parca(tum(), kar(col, SIYAH, .45), 'kadife', 0, 1, 0); g = W/n
    for i in range(-1, n+1): pano(b, i*g+18, 96, (i+1)*g-18, dip-10, col if i % 2 == 0 else (renk2 or kar(col, MOR, .45)), None if i in bos else ic, h=5, tohum=i)
    hali(b, dip); b.kordon(yol([(-50, dip), (W+50, dip)]), ALTIN, 10, h=5); sacakli(b, 92, 62, 11, kar(col, SIYAH, .15))
def taht(b, x, y, s=1., col=rgb('a3202c'), sus=ALTIN, minder=rgb('24407e'), h=26):
    """Boş taht: geniş alçak sedir, dilimli arkalık. (x,y) yerde orta."""
    b.save(); b.tasi(x, y); b.olc(s); A = egri([(-176, -96, 's'), (-184, -330), (-164, -398, 's'), (-128, -430), (-88, -404, 's'), (-52, -462), (0, -496, 's'), (52, -462), (88, -404, 's'), (128, -430), (164, -398, 's'), (184, -330), (176, -96, 's')])
    q = _p(Color=renk((0, 0, 0), .4), MaskFilter=bul(26)); b.C.drawPath(egri([(-240, 14), (0, -10), (250, 14), (0, 46)]), q)
    b.parca(A, col, 'kadife', h, 60, 30); b.save(); b.kirp(A); [[b.dikis(yol([(-200+i*54, -500), (-200+i*54+z*260, -60)]), kar(col, SIYAH, .4), 16, 6, 3., .9, 5) for i in range(-5, 13)] for z in (-1, 1)]; b.restore(); b.kordon(A, sus, 10, h=5); gunes_(b, 0, -330, 58, sus, LACI, 14, h+16); [gunes_(b, z*112, -350, 26, sus, LACI, 12, h+14) for z in (-1, 1)]; b.parca(daire(0, -506, 14), sus, 'sirma', h+10, 10, 10, ol=.7)
    o = egri([(-214, -168, 's'), (0, -178), (214, -168, 's'), (222, -96, 's'), (0, -88), (-222, -96, 's')]); b.parca(o, minder, 'atlas', h+18, 40, 26); [b.kivrim([(-150+60*i, -166), (-154+61*i, -98)], 16, 6, o) for i in range(6)]; b.kordon(o, sus, 6)
    e = egri([(-232, -100, 's'), (0, -90), (232, -100, 's'), (238, -8, 's'), (0, 6), (-238, -8, 's')]); b.parca(e, kar(col, SIYAH, .18), 'kadife', h+10, 30, 16); b.kordon(e, sus, 8, h=4); [gunes_(b, -168+84*i, -50, 26, sus, LACI, 12, h+22) for i in range(5)]
    for z in (-1, 1): k = egri([(z*222, -240, 's'), (z*250, -250), (z*262, -228), (z*254, -2, 's'), (z*216, -2, 's')]); b.parca(k, rgb('6a3d20'), 'iplik', h+20, 14, 10, aci=1.57); b.parca(daire(z*240, -262, 24), sus, 'sirma', h+30, 18, 16, ol=.8)
    [b.parca(egri([(z*190-16, -4), (z*190+16, -4), (z*196+12, 34), (z*196-10, 34)]), rgb('6a3d20'), 'iplik', h+2, 8, 6, aci=1.57) for z in (-1, 1)]; b.restore()
__all__ = [n for n in globals() if not n.startswith('__')]
