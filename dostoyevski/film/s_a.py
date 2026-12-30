"""A: Kutu. Karanlıkta siyah lake kutu; kapağındaki kızak canlanır."""
from s_b import *
from kizak import *
def cam_agaci(b, x, y, s, tohum=1, kar_=1.):
    """Karlı çam."""
    r = rg(tohum, 71); b.save(); b.tasi(x, y); b.olc(s); b.boya(dik(-9, -30, 9, 6), rgb('2a1a16'), doku=None)
    for i in range(6):
        w, q = 120-17*i, -26-52*i; p = egri([(-w, q, 's'), (-w*.55, q-18), (-w*.18, q-78, 's'), (0, q-92, 's'), (w*.18, q-78, 's'), (w*.55, q-18), (w, q, 's'), (w*.5, q+10), (0, q+4), (-w*.5, q+10)]); b.boya(p, kar(rgb('1f4a3e'), rgb('12303a'), i/6), h=5, kab=18, doku='tem', aci=1.2)
        if kar_: fir(b, egri([(-w, q-1, 's'), (-w*.55, q-20), (-w*.18, q-79, 's'), (0, q-94, 's'), (w*.18, q-79, 's'), (w*.55, q-20), (w, q-1, 's'), (w*.42, q-16+r.uniform(-4, 4)), (w*.1, q-30), (-w*.2, q-22+r.uniform(-4, 4)), (-w*.6, q-10)]), (236, 243, 252), .95)
        b.altin(egri([(-w, q), (-w*.55, q-18), (-w*.18, q-78)], False), 1.8, .6)
    b.restore()
def _tepe(b):
    """Kapak resminin sonsuz arka tepesi (2048'de yinelenir)."""
    karyer(b, [(-576, 690), (-64, 650), (448, 610), (960, 668), (1472, 612), (1984, 650), (2496, 610)], tohum=51, n=9, sar=2048, isilti=60); r = rg(4, 77); bo = r.uniform(.42, .8, 17)
    for i in range(-1, 19): j = i % 17; cam_agaci(b, -64+2048/17*i, 664+16*math.sin(j*2.1), bo[j], j+3)
def _on(b): karyer(b, [(-576, 820), (-64, 838), (448, 822), (960, 842), (1472, 824), (1984, 838), (2496, 822)], tohum=52, n=9, sar=2048, isilti=90)
def _gece(b):
    b.boya(tum(), rgb('0c1734'), doku='tem', aci=.02, ol=2., ton=(0, 0, 0, 700, rgb('33588c'))); r = rg(9, 5); [b.altin(daire(r.uniform(0, W), r.uniform(0, 520), r.uniform(1.4, 3.4)), dolu=True, a=.9, h=1) for i in range(90)]
    b.sis(daire(1460, 230, 210), rgb('9db4d8'), .30, 60); b.altin(daire(1460, 230, 66), dolu=True, h=9)
def _yildiz(b): pass
def kapak_resmi(b, t, X, z=1.):
    """Kapağın içindeki dünya: altın kızak gece ormanından geçer. X: gidilen yol."""
    kat(b, 'gece', _gece, 1.); m = (X*.35) % 2048; b.save(); b.tasi(-m, 0); dizi_sar(b, 'tepe', _tepe, 960+m, 1.); b.restore(); m = X % 2048; b.save(); b.tasi(-m, 0); dizi_sar(b, 'onkar', _on, 960+m, 1.); b.restore()
    kizak(b, 780+30*math.sin(t*.6), 940, 1.12, t, X, yolcu=yolcu_kurye, atcol=(rgb('8a4a26'),), kos=1.)
def kurye_ust(b, at=0, **f):
    """Kuryenin üstü: koyu pelerin, kukuleta. Başın ortası (0,0)."""
    PEL = rgb('2b4a78'); bust(b, 0, 0, 1., col=PEL, ic=OKRA, yaka='dik', uz=420, apolet=False, omuz=.96); bas_(b, 6, 6, 1., 1, .04, 'genc', **{**dict(golge=.5, goz=.8, bak=(.7, .1)), **f})
    b.save(); b.tasi(0, at); a = egri([(-92, 60), (-60, -4), (10, -10), (84, -22), (96, 14), (84, 66), (30, 104), (-50, 100)]); b.boya(a, OKRA, h=9, kab=30, doku='kumas', aci=.2); [kivrim(b, P_, 10, OKRA, a, 1) for P_ in ([(-84, 40), (0, 24), (90, 8)], [(-74, 74), (0, 62), (84, 40)])]; b.restore()
    u_ = [(116, -46, 's'), (84, -72), (10, -78), (-54, -50), (-70, 10), (-62, 74)]; k = egri([(-92, 116), (-130, 30), (-138, -80), (-116, -186), (-30, -246), (74, -222), (120, -140)]+u_); b.boya(k, PEL, h=12, kab=44, doku='kumas', aci=1.2); kivrim(b, [(-104, 60), (-116, -60), (-88, -170), (-10, -214)], 16, PEL, k, 2); b.altin(egri(u_, False), 7, .95)
def yolcu_kurye(b):
    """Arkada oturan kurye, kucağında kutu."""
    PEL = rgb('2b4a78'); b.save(); b.tasi(-60, -236); b.olc(.38); kurye_ust(b); bkol(b, 0, 0, 1., 1, 1, (250, 430), (268, 330), PEL, None, 108, 78); b.restore()
    b.boya(dik(-40, -142, 38, -104, 4), rgb('0d0b12'), h=7, kab=10, doku=None); k = yol([(-32, -164), (30, -164), (39, -143), (-41, -143)], True); b.boya(k, rgb('24407a'), h=4, kab=6, doku=None, ton=(0, -166, 0, -143, rgb('dfe6f4'))); b.altin(k, 2.6); b.altin(dik(-40, -141, 38, -104, 4), 2.6); b.altin(daire(-1, -122, 5), dolu=True, h=5)
    b.save(); b.tasi(-60, -236); b.olc(.38); bkol(b, 0, 0, 1., 1, -1, (-90, 440), (62, 330), PEL, 'tut', 112, 80, 1.05, tohum=3, ten=KISI['genc']['ten']); b.restore()
def _masa_a(b):
    b.boya(tum(), rgb('0a080c'), doku='tem', ol=1.6, ton=('r', 960, 420, 1100, rgb('2c1a1c')))
    b.boya(yol([(-80, 640), (2000, 640), (2000, 1160), (-80, 1160)], True), rgb('0b0708'), doku='tem', aci=.01, ol=2., ton=(0, 640, 0, 1080, rgb('3a1f18'))); b.sis(yol([(-80, 632), (2000, 632), (2000, 650), (-80, 650)], True), (0, 0, 0), .8, 14)
Q0 = np.array([(590, 400), (1330, 400), (1452, 668), (468, 668)], float); Q1 = np.array([(0, 0), (W, 0), (W, H), (0, H)], float)
def kutu_on(b, q, h, a=1.):
    """Kutunun ön yüzü: q kapağın dört köşesi."""
    (x0, y0), (x1, y1) = q[3], q[2]; n = 26*(x1-x0)/984; p = egri([(x0, y0, 's'), (x1, y1, 's'), (x1-n, y1+h, 's'), (x0+n, y0+h, 's')]); b.sis(egri([(x0-30, y0+h-6), (x1+30, y1+h-6), (x1+60, y1+h+34), (x0-60, y0+h+34)]), (0, 0, 0), .8, 18); b.boya(p, rgb('0c0a10'), h=8, kab=30, doku=None, ton=(0, y0, 0, y0+h, rgb('1c1720')))
    k = (x1-x0)/984; b.save(); b.tasi((x0+x1)/2, y0+h*.52); b.olc(k); b.altin(dik(-450, -h/k*.34, 450, h/k*.36, 14), 2.6, .9); [sus(b, 60*s, 0, .8, 0 if s > 0 else math.pi, s, 3.2, .95) for s in (-1, 1)]; [sus(b, 430*s, 0, .8, math.pi if s > 0 else 0, -s, 3.2, .95) for s in (-1, 1)]; b.altin(daire(0, 0, 26, 30), dolu=True, h=8); b.boya(daire(0, -4, 6), (6, 4, 6), doku=None); b.boya(kalem([(0, 0), (0, 14)], 5, 8), (6, 4, 6), doku=None); b.restore(); b.altin(yol([(x0, y0+3), (x1, y1+3)]), 3.4, 1.)
def kutu(t, S, u=None):
    """A01: ışık karanlıkta gezinir, kutuyu bulur; kapak büyüyüp kare olur."""
    b = Lake(S); a = s0('A01'); u = sm(t, s1('A01')-.1, s1('A01')+1.9) if u is None else u; u = u*u*(3-2*u); g = sm(t, a-1.0, a+1.1); lx = lerp(240, 1130, sm(t, a-1.2, s1('A01')+.2)); X = 330*max(0, t-a+.2)*sm(t, a+.4, a+2.2); q = Q0+(Q1-Q0)*u; hh = 176*(1+2.2*u); yk = 1+1.4*u; b.save(); kat(b, 'masa_a', _masa_a, 1.)
    if u < .98: kutu_on(b, q, hh)
    m = skia.Matrix(); m.setPolyToPoly([skia.Point(0, 0), skia.Point(W, 0), skia.Point(W, H), skia.Point(0, H)], [skia.Point(*p) for p in q.tolist()]); b.save(); b.ekle(m); p = dik(0, 0, W, H, 26*(1-u)+1); b.save(); b.kirp(p); kapak_resmi(b, t, X); kar_yag(b, t, 90, 3, 160, (2, 5), -260, .9); b.restore(); cerceve(b); (b.altin(dik(4, 4, W-4, H-4, 26), 9*(1-u)+.1, 1-u) if u < .97 else None); b.restore(); b.restore()
    if u > .98: cerceve(b)
    v = max(u, .0); L = dict(key=(-.3, -.5, .8), kr=tuple(c*lerp(.10+.32*g, 1, v) for c in (.38, .42, .56)), ort=tuple(c*lerp(.12+.5*g, 1, v) for c in (.22, .24, .34)), noktalar=[(lx, 470, 230, 700, tuple(c*g*(1-.75*v) for c in (2.1, 1.6, 1.0)))], cila=.25+.2*(1-v), cx=lerp(-200, 1500, sm(t, a-.6, a+2.6)), esik=.95, kos=.5)
    return b, L
PLAN = [('kutu', -9., kutu, None)]
