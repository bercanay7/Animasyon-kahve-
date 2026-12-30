"""I: Süleyman. Sofra, kayık, kar, hamam, sakal; kar sofra örtüsü olur. (İkinci örtü.)"""
from yardim import *
from saat import YT
import s_h
from s_h import kf, kd, donen, yama_say, tul_
import s_cd
from s_i8 import sahne8, olay8, T_ort, is_u
T_ = lambda i, w, **k: kel(i, w, **k)
def T0(): return s_h.T_i()
# ---- I01: gölgelik ve sofra
def _i_gok(b):
    gok(b, 1300, -480, rgb('f0a862'), rgb('ffe3a4'), 34, None, 16, tohum=23, ton=.06); [bulut(b, x, y, s, rgb('ffe0b6'), .85, tohum=i+150, ic=rgb('fff6dc'), en=1.5, h=6) for i, (x, y, s) in enumerate(((260, 300, 1.0), (1650, 260, 1.1)))]
    b.parca(egri([(-60, 470, 's'), (1980, 470, 's'), (1980, 640, 's'), (-60, 640, 's')]), rgb('3f74bd'), 'atlas', 8, 4, 0, ton=(0, 640, 0, 470, rgb('9cc0dc'))); [b.dikis(egri([(x, y), (x+60, y-7), (x+130, y+2)], False), rgb('eef4f0'), 13, 9, 3, .8) for i, (x, y) in enumerate(((90, 510), (420, 540), (760, 500), (1180, 530), (1480, 505), (1750, 545), (300, 580), (1010, 575)))]
    P = [(-80, 600), (300, 560), (700, 590), (1200, 575), (1600, 552), (2000, 600)]; q = tepe(b, P, rgb('9aa65a'), h=14, kabH=22); tarla(b, q, P, 81, rgb('b0b060'), rgb('6f9654'), 9, 130, .85, .2); [agac(b, x, y, s, ZEYTIN, i) for i, (x, y, s) in enumerate(((110, 640, .55), (1810, 630, .6), (1560, 610, .42)))]
def _i_bahce(b):
    P = [(-80, 760), (960, 742), (2000, 760)]; q = tepe(b, P, rgb('8a4a34'), h=20, kabH=20); b.save(); b.kirp(q); [b.parca(egri([(x-70, y, 's'), (x, y-22, 's'), (x+70, y, 's'), (x, y+22, 's')]), (rgb('24507a'), rgb('d9a441'), rgb('a8323a'))[(i+j) % 3], 'kece', 26, 9, 6) for j, y in enumerate((800, 846, 892)) for i, x in enumerate(range(-40+70*(j % 2), 2000, 140))]; b.restore(); b.kordon(egri(P, False), ALTIN, 7)
def minder_ot(b, x, y, w, col): p = egri([(x-w, y, 's'), (x-w*.9, y-46), (x, y-58), (x+w*.9, y-46), (x+w, y, 's'), (x, y+18)]); b.parca(p, col, 'kadife', 30, 26, 18); b.kordon(p, ALTIN, 5); [b.parca(daire(x+z*w, y-6, 11), ALTIN, 'sirma', 40, 8, 8) for z in (-1, 1)]
CANTENT = [(-60, 330), (300, 226), (960, 172), (1620, 226), (1980, 330)]
def golgelik(b, t, col=FIL, col2=KIZIL):
    """Yelkenden kalan gölgelik: şeritli bez, dilimli etek, sarkan püsküller."""
    r = 9*math.sin(t*1.7); D = dilim([(-80, 350+r), (400, 250-r), (960, 206+r), (1520, 250-r), (2000, 350+r)], 12, 54); p = egri([(-80, -120, 's'), (2000, -120, 's')]+[(a, c) if i % 8 else (a, c, 's') for i, (a, c) in enumerate(D[::-1])]); b.parca(p, col, 'keten', 60, 60, 34, kal=.55, dokuH=.5); b.save(); b.kirp(p)
    for i in range(-6, 7): b.parca(yol([(960+i*70-22, -120), (960+i*70+22, -120), (960+i*250+70, 460), (960+i*250-70, 460)], True), col2, 'atlas', 66, 14, 4, kal=.6)
    b.restore(); b.kordon(egri([(a, c) if i % 8 else (a, c, 's') for i, (a, c) in enumerate(D)], False), ALTIN, 9, h=5)
    for i in range(1, 12): a, c = D[i*8]; b.parca(daire(a, c+8, 9), ALTIN, 'sirma', 74, 8, 8, ol=.6); sacak(b, [(a-9, c+14), (a+9, c+14)], ALTIN, 44, 7, i)
def nar(b, x, y, r): b.parca(daire(x, y, r), rgb('c23a34'), 'kadife', 70, r*.9, r*.6); b.parca(egri([(x-r*.3, y-r*.8, 's'), (x-r*.34, y-r*1.3, 's'), (x, y-r*1.05, 's'), (x+r*.34, y-r*1.3, 's'), (x+r*.3, y-r*.8, 's')]), rgb('d9743a'), 'kadife', 76, 5, 4)
def sahan(b, x, y, w, ne=0, t=0.):
    """Yandan görünen bakır sahan ve yemeği."""
    b.parca(egri([(x-w, y-8, 's'), (x+w, y-8, 's'), (x+w*.62, y+26), (x, y+34), (x-w*.62, y+26)]), rgb('b8763a'), 'sirma', 66, 14, 10); b.kordon(yol([(x-w, y-8), (x+w, y-8)]), ALTIN, 7, h=4)
    if ne == 0: b.parca(egri([(x-w*.8, y-10, 's'), (x-w*.4, y-46), (x, y-62), (x+w*.4, y-46), (x+w*.8, y-10, 's')]), rgb('f4e6bc'), 'kece', 62, 20, 16); [b.parca(daire(x+k*w*.28, y-34-6*(k % 2), 5), rgb('b5542c'), 'kadife', 74, 3, 3) for k in (-2, -1, 0, 1, 2)]
    elif ne == 1: [nar(b, x+dx*w, y-24+dy, 22) for dx, dy in ((-.45, 0), (.0, 0), (.45, 0), (-.2, -34), (.24, -34))]
    elif ne == 2: [b.parca(daire(x+((i % 5)-2)*15+(i//5)*7, y-14-15*(i//5), 10), rgb('6a3a7a') if i % 3 else rgb('8a5296'), 'atlas', 68+i, 7, 7) for i in range(13)]
    elif ne == 3: [b.parca(daire(x+k*w*.42, y-16, w*.36, 15), rgb('d9a45c'), 'kece', 66+k, 12, 10) for k in (-1, 1, 0)]
def sofra_yan(b, x0=150, x1=1770, y=800, titre=None, t=0.):
    """Yandan sofra: önü örtülü."""
    ust = egri([(x0, y-26, 's'), (x1, y-26, 's'), (x1+26, y+18, 's'), (x0-26, y+18, 's')]); et = egri([(x0-26, y+16, 's'), (x1+26, y+16, 's'), (x1+10, y+330, 's'), ((x0+x1)/2, y+345), (x0-10, y+330, 's')]); b.parca(et, rgb('efe6d2'), 'keten', 56, 30, 14, dokuH=.5); [b.kivrim([(x, y+20), (x+10*math.sin(i*2.), y+170), (x+16*math.sin(i*3.), y+330)], 36, 11, et) for i, x in enumerate(np.linspace(x0+20, x1-20, 15))]
    if titre: titre(et)
    b.parca(ust, rgb('fbf6e8'), 'keten', 62, 16, 7, dokuH=.5); b.kordon(yol([(x0-26, y+18), (x1+26, y+18)]), rgb('d9c9a0'), 6, met=0); b.dikis(yol([(x0-22, y+34), (x1+22, y+34)]), rgb('c23a34'), 14, 10, 3.6)
def kopuz(b, x, y, a, s=1., tel=0.):
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); b.parca(serit(ornek([(40, 0), (240, 0), (330, -4)], 12), np.linspace(24, 15, 12)), rgb('6a3d20'), 'iplik', 90, 8, 7); p = egri([(-120, 0), (-92, -56), (-20, -62), (50, -14, 's'), (50, 14, 's'), (-20, 62), (-92, 56)]); b.parca(p, rgb('b0703a'), 'iplik', 92, 40, 24, aci=.05); b.kordon(p, rgb('6a3d20'), 6, met=0); b.parca(daire(-24, 0, 15), rgb('3a2016'), 'bez', 96, 6, -4); [b.ip(egri([(-86, k*7), (100, k*5+3*tel*math.sin(k*2+tel*9)), (322, k*3-3)], False), KEMIK, 2.6, 1., 2.) for k in (-1, 0, 1)]; [b.parca(daire(300+i*16, -14 if i % 2 else 10, 6), KEMIK, 'atlas', 98, 4, 4) for i in range(3)]; b.restore()
SAIR = dict(sakal=rgb('8a7a6a'), sakalt='sivri', sboy=.6, ten=rgb('d8a67e'), en=.92, burun=1.3, tohum=81)
SAZ = dict(sakal=rgb('3a241a'), sakalt='kisa', sboy=.5, ten=rgb('b98058'), en=1.05, burun=1.0, tohum=82)
def misafir(b, x, y, s, yon, kaf, yk, sar, **k):
    b.save(); b.tasi(x, y); b.olc(yon, 1); bust(b, 0, 0, s, 1, kaf, None, None, cap=kar(kaf, FIL, .5), kusak=HARDAL, uz=520, tohum=yk['tohum']); yuz(b, 0, 0, s, **dict(yk, **k)); sarik(b, -6*s, -76*s, 118*s, 84*s, col=rgb('f0e6d0'), tepe=sar, tepeh=46*s, n=5, tohum=yk['tohum']); b.restore()
def sehir_tabak(b, x, y, s, ne, t):
    """Tabağa konmuş küçük şehir: 0 Bursa (dağlı), 1 Ankara (kaleli)."""
    b.save(); b.tasi(x, y); b.olc(s); b.parca(egri([(-170, -8, 's'), (170, -8, 's'), (106, 34), (0, 44), (-106, 34)]), rgb('b8763a'), 'sirma', 96, 16, 12); b.kordon(yol([(-170, -8), (170, -8)]), ALTIN, 9, h=5)
    if ne == 0: b.save(); b.tasi(0, -8); b.olc(.215); s_h.bursa(b); b.restore()
    else:
        b.parca(egri([(-150, -8, 's'), (-120, -60), (-50, -104), (40, -112), (120, -66), (150, -8, 's')]), rgb('b98a4a'), 'kece', 92, 30, 18); [b.parca(q, rgb('d8c49a'), 'keten', 100, 6, 6, dokuH=.4) for q in s_a._dis(b, -66, 66, -150, 12, 14)]; b.parca(dik(-66, -150, 66, -92, 2), rgb('d8c49a'), 'keten', 100, 9, 7, dokuH=.4); [b.parca(dik(X-15, -176, X+15, -88, 2), rgb('e2d0a8'), 'keten', 106, 7, 6, dokuH=.4) for X in (-60, 0, 60)]; [(b.parca(dik(X, -52, X+26, -20, 2), rgb('ecdfc0'), 'keten', 104, 5, 5, dokuH=.3), b.parca(yol([(X-4, -50), (X+13, -66), (X+30, -50)], True), rgb('a4482f'), 'kadife', 106, 4, 4)) for X in (-110, -66, -20, 30, 76)]
    b.restore()
def yudum(t): a = T_('I01', 'iyi'); return sm(t, a-.2, a+.3)*(1-sm(t, a+1.0, a+1.4))
def i1(b, t, oda=True):
    T = T0(); a = T_('I01', 'Şairleri'); c = T_('I01', 'sofrası'); h = T_('I01', 'hamamı'); d = T_('I01', 'Bir ara'); br, an = T_('I01', "Bursa'yı"), T_('I01', "Ankara'yı"); al = T_('I01', 'aldı'); so = s_('I01')
    cx, cy, cz = kf(t, (T+.6, (960, 540, 1.0)), (a-.5, (960, 560, 1.10)), (a+.1, (520, 560, 1.45)), (c-.2, (560, 570, 1.45)), (c+.35, (960, 700, 1.75)), (h-.2, (1010, 690, 1.75)), (h+.4, (1390, 520, 1.38) if YT[0] is None else (1235, 510, 1.40)), (d-.1, (1360, 520, 1.36) if YT[0] is None else (1235, 508, 1.50)), (d+.6, (960, 560, 1.22)), (so+.1, (960, 545, 1.16)), (z_('I08')-.15, (965, 470, 1.86)), (T_ort()-.45, (965, 466, 1.92)), (T_ort()+.35, (960, 984, 3.7))); cx, cy, cz = sinir(cx, cy, cz, -40, 1960)
    b.save(); kamera(b, cx, cy, cz); bas(b, 'igok', _i_gok, 1.3, pay=60)
    if h-.9 < t < d+1.: k = sm(t, h-.7, h+.1)*(1-sm(t, d+.1, d+.8)); hamam_kubbe(b, 1880, 700+330*(1-k), t) if YT[0] is None else (b.save(), b.tasi(1262, 640+420*(1-k)), b.olc(1.16), hamam_kubbe(b, 0, 0, t), b.restore())
    bas(b, 'ibahce', _i_bahce, 1.2, pay=60); golgelik(b, t); so_ = .6+.4*math.sin(t*3.2); g = .55+.45*sm(t, T, T+1.); kah = max(sm(t, z_('I01')+.7, z_('I01')+1.1)*(1-sm(t, a, a+.5)), sm(t, al-.1, al+.2)); su = 7*abs(math.sin(t*10))*kah
    minder_ot(b, 960, 800, 330, rgb('24507a')); [minder_ot(b, x, 812, 190, c_) for x, c_ in ((380, rgb('6a7a3a')), (1540, rgb('8a4a66')))]
    # şair ve sazcı
    kn = s_h.konus(t, a-.2, c-.2, 13) if hasattr(s_h, 'konus') else 0; misafir(b, 360, 560+4*math.sin(t*1.7), .66, 1, rgb('5a7a5e'), SAIR, rgb('5a7a5e'), a=-.06+.04*math.sin(t*2), agiz=kn, bak=(.4, -.5), kas=.7, gul=.4); b.parca(egri([(470, 640, 's'), (610, 610, 's'), (640, 700, 's'), (500, 736, 's')]), rgb('f3e7cd'), 'keten', 92, 10, 7); [b.ip(egri([(500+i*4, 664+22*i-0), (560+i*4, 648+22*i), (606+i*4, 642+22*i)], False), LACI, 3, 1., 2.) for i in range(3)]; kol(b, [(420, 690), (452, 770), (506, 716)], 56, 38, rgb('5a7a5e'), h=96, ten=SAIR['ten'], els=1.5)
    misafir(b, 1560, 575+4*math.sin(t*1.9+1), .66, -1, rgb('a8663a'), SAZ, rgb('7a3a4a'), a=.05*math.sin(t*3.2), bak=(.6, .5), gul=.5, goz=.7); kopuz(b, 1450, 748, -2.72+.02*math.sin(t*6), .92, abs(math.sin(t*6.4))); kol(b, [(1500, 690), (1460, 770), (1476, 742+9*math.sin(t*12.8))], 54, 36, rgb('a8663a'), h=100, ten=SAZ['ten'], els=1.4); kol(b, [(1610, 700), (1420, 850), (1268, 662)], 54, 36, rgb('a8663a'), h=88, ten=SAZ['ten'], els=1.4) if False else None
    # Süleyman
    ta = [sm(t, br-.35, br+.35), sm(t, an-.35, an+.35)]; yu = yudum(t); yarim(b, 'suleyman', 960, 520-su, .86, 1, .03*math.sin(t*1.4)-.06*kah, uz=430, goz=1.-.35*kah, gul=.5+.5*kah, agiz=.55*kah*so_, kas=.3+.3*kah, bak=(lerp(.5, -.75, ta[0]*(1-ta[1]))+.3*ta[1], .3*max(ta)))
    sofra_yan(b, t=t); X = [250, 470, 700, 1000, 1240, 1450, 1660]; [sahan(b, x, 772, 78, n) for x, n in zip(X, (1, 0, 2, 3, 0, 1, 2))]
    b.parca(egri([(846, 700, 's'), (906, 700, 's'), (896, 752), (884, 770, 's'), (868, 770, 's'), (856, 752)]), ALTIN, 'sirma', 90, 14, 12) if yu < .02 else None
    for i, (q, xa, xb) in enumerate(((ta[0], -260, 640), (ta[1], 2200, 1290))):
        if q > 0: x = lerp(xa, xb, 1-(1-q)**2); sehir_tabak(b, x, 756+4*math.sin(t*30)*math.sin(math.pi*q), 1., i, t)
    l_, r_ = sm(ta[0], .35, 1.), sm(ta[1], .35, 1.); e = (lerp(lerp(860, 1000, yu), 806, l_), lerp(lerp(735, 640, yu), 748, l_)); kol(b, [(1160, 700), (1186+22*r_, 806), (lerp(1066, 1116, r_), 746)], 92, 58, SUL, h=108, ten=KIM['suleyman']['y']['ten'], els=2.1, a=3.0); kol(b, [(760, 700), (752-20*l_, 804), e], 92, 58, SUL, h=108, ten=KIM['suleyman']['y']['ten'], els=2.1); (b.parca(egri([(e[0]-10, e[1]-76, 's'), (e[0]+60, e[1]-76, 's'), (e[0]+46, e[1]-14), (e[0]+30, e[1]+4, 's'), (e[0]+12, e[1]+4, 's'), (e[0]+2, e[1]-14)]), ALTIN, 'sirma', 100, 14, 12) if yu > .02 else None)
    adlik(b, 'Süleyman', *((960, 906) if YT[0] is None else (1226, 300)), SUL, sm(t, z_('I01')+.1, z_('I01')+.65)*(1-sm(t, z_('I01')+2.3, z_('I01')+2.6)), 50); b.restore()
def hamam_kubbe(b, x, y, t):
    """Bahçenin ucundaki hamam: kubbesi delik delik, bacasından buhar."""
    b.save(); b.tasi(x, y); b.parca(dik(-230, -150, 230, 80, 4), rgb('d9c4a0'), 'keten', 24, 20, 12, dokuH=.4); g = egri([(-190, -150, 's'), (-180, -250), (-100, -340), (0, -366), (100, -340), (180, -250), (190, -150, 's')]); b.parca(g, rgb('8f97aa'), 'kadife', 30, 80, 44); [b.parca(daire(dx, dy, 13), rgb('ffe6a8'), 'atlas', 46, 7, 5) for dx, dy in ((-100, -230), (-34, -260), (34, -260), (100, -230), (-66, -300), (0, -318), (66, -300), (-130, -180), (130, -180), (0, -200))]; b.parca(egri([(-44, 82, 's'), (-44, -40), (0, -84), (44, -40), (44, 82, 's')]), rgb('4a2c30'), 'bez', 32, 8, -4)
    for i in range(4): u = (t*.32+i*.25) % 1.; bulut(b, 130+40*math.sin(i*2+t)+50*u, -330-250*u, .22+.42*u, rgb('fbf6ea'), .8*math.sin(math.pi*u), tohum=i+160, ic=rgb('e0dcd0'), h=50, n=5)
    b.restore()
SOFRA_L = isik_((-.40, -.72, .56), (1.26, 1.04, .74), (.33, .30, .34), (.16, .10, .05), [(960, 420, 300, 700, (.30, .20, .10))], (1300, 240, 1600, ((255, 236, 170), (255, 190, 110), (170, 90, 60)), (0, .4, 1), .85), 1.03, ruz=.5)
# ---- I02: kıyı, kayık
def _k_gok(b): s_h._d_gok(b)
def _k_kiyi(b): P = [(-900, 930), (-300, 880), (240, 860), (640, 900), (900, 1010), (1040, 1140)]; q = tepe(b, P, rgb('dcb878'), h=26, kabH=30, kab=60); r = _r(660); [b.parca(daire(r.uniform(-300, 800), r.uniform(980, 1090), r.uniform(6, 16), r.uniform(5, 10)), (rgb('c99a6a'), FIL, rgb('a9785a'))[i % 3], 'kece', 40, 6, 5) for i in range(20)]; [b.dikis(egri([(x-10*i, y+24+22*i) for x, y in P], False), rgb('c79a5e'), 16, 14, 3, .8, faz=9*i) for i in range(4)]; b.kordon(egri(P, False), rgb('f6f4ea'), 11, met=0, h=4)
def kayik(b, x, y, s, yon, t, kim='musa', ifade=None, kurek=True, kolk=0.):
    """Alçak kayık: içinde bir yolcu, bir kürekçi."""
    b.save(); b.tasi(x, y+5*math.sin(t*1.4)*s); b.don(.02*math.sin(t*1.2)); b.olc(s*yon, s); w = t*2.4; b.save(); b.kirp(skia.Path.Rect(skia.Rect(-900, -1400, 900, 30)) if hasattr(skia.Path, 'Rect') else yol([(-900, -1400), (900, -1400), (900, 30), (-900, 30)], True))
    yaya(b, -200, 150, .82, 1, rgb('6a5a48'), 3, t, kol1=((40, 60), (110+20*math.sin(w), 86+16*math.cos(w))), kol2=((50, 60), (118+20*math.sin(w), 70+16*math.cos(w))), bas=.06*math.sin(w), egil=.10*math.sin(w)); boydan(b, kim, 90, 140, .98, 1, ifade=ifade, kol1=((-10+20*kolk, 78-10*kolk), (lerp(26, 88, kolk), lerp(128, 40, kolk))), t=t); b.restore()
    g = egri([(-400, -70, 's'), (-260, -34), (0, -18), (250, -36), (400, -96, 's'), (330, 10), (200, 62), (0, 74), (-220, 62), (-340, 14)]); b.parca(g, rgb('8a4e2a'), 'iplik', 60, 40, 24, aci=.02); b.kordon(egri([(-400, -70), (-260, -34), (0, -18), (250, -36), (400, -96)], False), ALTIN, 9, h=5); b.dikis(egri([(-360, -6), (-180, 24), (0, 32), (200, 24), (350, -14)], False), KEMIK, 16, 10, 4.4)
    if kurek: b.parca(serit(ornek([(-100+20*math.sin(w), -160+16*math.cos(w)), (-20, -30), (60-70*math.sin(w), 110-20*math.cos(w))], 12), np.linspace(13, 30, 12)), rgb('6a3d20'), 'iplik', 80, 6, 5, aci=1.2)
    b.ip(egri([(-420, 60), (-200, 84+4*math.sin(t*2)), (0, 88-4*math.sin(t*2)), (230, 82), (420, 48)], False), rgb('eef6f4'), 9, .95, 6., .5); b.restore()
def T_2(): return s_('I11')+.35
def i2(t, S):
    """Aynı deniz: Mehmed kıyıda, Musa kayıkta."""
    a, y, m, g, so = z_('I02'), T_('I02', 'yolladı'), T_('I02', 'Musa,'), T_('I02', 'bağlı'), s_('I02'); T3 = T_3(); cx, cy, cz = kf(t, (T_2(), (960, 540, 1.0)), (a+.4, (760, 560, 1.12)), (y-.6, (780, 560, 1.16)), (m-.4, (1120, 560, 1.12)), (m+.5, (1290, 640, 1.75)), (so, (1330, 640, 1.85)), (T3+.6, (1500, 610, 1.3))); cx, cy, cz = sinir(cx, cy, cz, 0, 1920)
    y0 = 540+(424-cy)*cz; A = s_h.deniz_(S, t, y0, .35, par=.8, gokf=lambda b: (b.save(), kamera(b, cx, cy, cz), bas(b, 'dgok', s_h._d_gok, 1.3), b.restore())); U = Bez(S, saydam=True); U.save(); kamera(U, cx, cy, cz); s_h.marti(U, t, 4)
    q = sm(t, y-.55, y+2.6)**1.2; X = lerp(900, 1330, q)+60*max(0, t-m); Y = lerp(905, 800, q); el_ = sm(t, m+.1, m+.5); kn = s_h.konus(t, g-.7, so-.35, 15); kayik(U, X, Y, lerp(.98, .80, q), 1, t, ifade=dict(bak=(lerp(-.9, .15, sm(t, so-.5, so)), .05-.1*el_), cat=.25, gul=.35*el_*(1-sm(t, so-.35, so+.1)), kas=.3*el_, agiz=kn), kolk=1-abs(1-el_)*1. if False else 0.) if False else None
    ek = dict(bak=(-.8+.95*sm(t, so-.45, so-.05), 0), cat=.25+.3*sm(t, so-.45, so), gul=.4*el_*(1-sm(t, so-.45, so)), agiz=kn); kayik(U, X, Y, lerp(.98, .80, q), 1, t, ifade=ek, kolk=el_*.62)
    bas(U, 'kkiyi', _k_kiyi, 1., pay=700 if False else 380); om = sm(t, a+.5, a+.9)*(1-sm(t, y-.5, y-.1)); vur = max(0, math.sin((t-a-.9)*9))*(a+.9 < t < a+1.7); X2 = 470; ks = sm(t, y+.1, y+.5); it = sm(t, y-.45, y-.1)*(1-sm(t, y+.1, y+.5))
    boydan(U, 'mehmed', X2, 1040, 1.42, 1, ifade=dict(bak=(.8, -.1), gul=.4*om, kas=.2, cat=.15*(1-om)), kol1=((-20, 80), (18, 138)), kol2=((lerp(60, 96, max(om, it)), lerp(70, 92, max(om, it))), (lerp(70, 236+20*it, max(om, it)), lerp(130, 104-20*vur, max(om, it)))), t=t); U.restore(); return ustune(A, U), s_h.DENIZ_L
# ---- I03: kar, baskın
def T_3(): return z_('I03')-.75
def T_hm(): return T_('I03', 'Süleyman hamamdaydı')-.55
def _g_gok(b):
    gok(b, 1450, -480, rgb('2c3a6c'), rgb('5a6a9c'), 34, None, 16, tohum=24, ton=.08); [bulut(b, x, y, s, rgb(c), .95, 'kadife', tohum=i+170, ic=rgb('a8b4d8'), en=1.4, h=8) for i, (x, y, s, c) in enumerate(((300, 200, 1.5, '3e4c80'), (1050, 130, 1.2, '4a588c'), (1700, 230, 1.6, '42507f')))]
def _g_yer(b):
    for P, c, c2, s in (([(-900, 640), (0, 590), (900, 640), (1900, 580), (2900, 640)], '8f9cc4', 'a9b4d4', 91), ([(-900, 760), (200, 730), (1100, 752), (2000, 724), (2900, 760)], 'd6dcec', 'c2cbe2', 92)): q = egri([(P[0][0], 1500, 's'), (*P[0], 's')]+P[1:-1]+[(*P[-1], 's'), (P[-1][0], 1500, 's')]); b.parca(q, rgb(c), 'kece', 12, 70, 28); tarla(b, q, P, s, rgb(c), rgb(c2), 13, 170, .7, .12)
    [agac(b, x, y, s, rgb('8f9ab8'), i) for i, (x, y, s) in enumerate(((-300, 700, .8), (300, 690, .6), (1500, 690, .7), (2300, 700, .9)))]
def _edirne(b):
    """Karlı surlu şehir, gece."""
    TS = rgb('8a8fae'); r = _r(670)
    for k in range(3):
        for x in np.arange(-430+50*k, 420-60*k, 80): h = r.uniform(60, 100); y0 = -90-54*k; b.parca(dik(x, y0-h, x+72, y0+60, 3), rgb('7f86a8'), 'keten', 10-k, 12, 6, dokuH=.4); b.parca(egri([(x-9, y0-h+6, 's'), (x+36, y0-h-34), (x+81, y0-h+6, 's'), (x+36, y0-h-6)]), rgb('eef1f8'), 'kece', 13, 12, 9); pn = dik(x+26, y0-h+22, x+46, y0-h+50, 3); b.parca(pn, rgb('3a3050'), 'bez', 12, 4, -2); b.isik(pn, (255, 178, 84), .85*(r.random() > .3), 2)
    [(b.parca(p, TS, 'keten', 24, 8, 6, dokuH=.4)) for p in s_a._dis(b, -520, 500, -130, 34, 32)]; b.parca(dik(-520, -130, 500, 60, 3), TS, 'keten', 24, 20, 10, dokuH=.4); b.dikis(yol([(-520, -70), (500, -70)]), rgb('5a6088'), 22, 9, 3); b.dikis(yol([(-520, -20), (500, -20)]), rgb('5a6088'), 22, 9, 3); b.parca(egri([(-50, 62, 's'), (-50, -50), (0, -96), (50, -50), (50, 62, 's')]), rgb('241c34'), 'bez', 28, 8, -4); [b.parca(egri([(x-60, -128, 's'), (x, -146), (x+60, -128, 's'), (x, -118)]), rgb('f2f4fa'), 'kece', 36, 9, 7) for x in np.arange(-480, 500, 122)]
def i3(b, t):
    a, y, vz, kis, bs = z_('I03'), T_('I03', 'yenildi'), T_('I03', 'vazgeçmedi'), T_('I03', 'kışında'), T_('I03', 'bastı'); T3 = T_3(); cx, cy, cz = kf(t, (T3, (500, 560, 1.15)), (a+1.4, (560, 570, 1.18)), (y-.1, (900, 640, 1.42)), (vz, (880, 690, 1.75)), (vz+.7, (900, 660, 1.6)), (kis+.2, (980, 560, 1.0)), (bs, (1080, 560, 1.06)), (T_hm()+.5, (1380, 560, 1.7)))
    bas(b, 'ggok', _g_gok); b.save(); kamera(b, cx, cy, cz); bolge(b, 'gyer', _g_yer, -900, 480, 2900, 1300, .7)
    ke = yay(t, kis-1.05, kis-.25, .8)                                                        # kale kardan kabarır
    if ke > .01: b.save(); b.tasi(1690, 800); b.olc(1, ke); bolge(b, 'edirne', _edirne, -560, -420, 560, 80, 1.); b.restore()
    # Süleyman dörtnala döner, Musa'yı devirir; Musa kalkar
    sx = kd(t, (T3, -500), (a+.2, 160), (y-.1, 760), (y+.5, 1060), (y+1.5, 2500)); f = t*9.8; de = yay(t, y-.08, y+.40, .6); kal = sm(t, vz-.05, vz+.7); dus = de*(1-kal); bu = sm(t, kis-.9, bs+.2)
    if t < y+1.7:
        [er(b, sx-240-150*i, 870+22*(i % 2), .72, 1, f+i*1.8, 1., SUL, i+20, t) for i in range(3)]; atli(b, 'suleyman', sx, 930, .86, 1, f, 1., 1., at_=dict(col=YAGIZ, ortu=rgb('7a1f2a')), ifade=dict(bak=(.8, 0), cat=.5), bin=dict(kol_=((30, 40), (96, 10)), pelerin=rgb('8c1c28'), ruz=1.), t=t)
        [bulut(b, sx-200-110*((t*3+i*.3) % 1)-60*i, 985, .24+.1*i, rgb('eef1f8'), .6*(1-((t*3+i*.3) % 1))*sm((t*3+i*.3) % 1, 0, .22), tohum=i+176, h=30, n=5) for i in range(3)]
    at_x = kd(t, (kis-1.25, 60), (kis-.62, 1010), (kis-.35, 1010)); zip_ = sm(t, kis-.62, kis-.35)                # binicisiz at gelir, Musa sıçrayıp biner
    if kis-1.25 < t < kis-.35: at(b, at_x, 950, 1.0, 1, f, col=DORU, ortu=rgb('7a4a1c'), yur=min(1., (kis-.62-t)*4+.1) if t < kis-.62 else 0., t=t)
    if t < kis-.35: b.save(); b.tasi(1010+60*dus-10*zip_, 1000-215*math.sin(math.pi/2*zip_)); b.olc(1-.10*zip_); b.don(-1.28*dus); boydan(b, 'musa', 0, 0, .96, -1 if t < vz+.2 else 1, ifade=dict(cat=.6+.5*kal, bak=(.7, .2), agiz=.35*dus*(1-kal), goz=1-.3*dus), kol1=((-30, 70), (lerp(20, 60, kal), lerp(130, 60, kal))), t=t); b.restore(); (kar_yigin(b, 1000, 1010, .8*dus) if dus > .05 else None)
    else:                                                                                # atına biner; ardı kalabalıklaşır
        mx = kd(t, (kis-.35, 1010), (bs, 1050), (T_hm()+.6, 1130)); n = 11
        for i in range(n):
            g = 1-(1-ln(t, kis-.3+.13*i, kis+.55+.13*i))**2.2
            if g <= 0: continue
            X = mx-230-118*(i % 6)-60*(i//6)-(1100-118*(i % 6))*(1-g); Yy = 880-46*(i % 3)-12*(i//6); er(b, X, Yy, .64+.05*(2-i % 3), 1, t*5.5+i*1.7, .15, MUS, i+30, t, .8); (fener(b, X+58, Yy-300, .8), b.isik(daire(X+58, Yy-272, 90), (255, 150, 60), .25, 30)) if i % 3 == 0 else None
        atli(b, 'musa', mx, 950, 1.0, 1, t*5.5, .8, 0., at_=dict(col=DORU, ortu=rgb('7a4a1c'), goz=1.), ifade=dict(cat=.95, bak=(.8, 0)), bin=dict(pelerin=rgb('c98f1e'), ruz=1., kol_=((34, 30), (104, -4))), t=t)
    b.restore(); kar_yagisi(b, t, int(30+90*sm(t, y, kis)), a=sm(t, y-.8, y+.6), ruz=-120)
def kar_yigin(b, x, y, u): p = egri([(x-190, y+16, 's'), (x-120, y-34*u), (x, y-56*u), (x+130, y-30*u), (x+200, y+16, 's'), (x, y+30)]); b.parca(p, rgb('eef1f8'), 'kece', 40, 30, 20)
GECEKAR = isik_((.40, -.70, .54), (.66, .72, 1.0), (.22, .26, .42), (.09, .09, .14), [], (1450, 200, 1300, ((170, 185, 235), (110, 130, 205), (40, 50, 110)), (0, .35, 1), .55), 1.18, ruz=.6, parla=.8)
# ---- hamam
def _hamam(b):
    b.parca(tum(), rgb('9fb0b4'), 'keten', 0, 1, 0, dokuH=.4); r = _r(680)
    for j in range(5):
        for i in range(-1, 9): b.parca(dik(i*240+120*(j % 2)-6, 60+150*j, i*240+120*(j % 2)+226, 60+150*j+142, 4), kar(rgb('b9c6c4'), rgb('8fa4aa'), r.random()), 'atlas', 5, 12, 5, dokuH=.4)
    g = egri([(-60, 330, 's'), (200, 60), (960, -120), (1720, 60), (1980, 330, 's'), (1980, -200, 's'), (-60, -200, 's')]); b.parca(g, rgb('6f8088'), 'kadife', 20, 120, 40)
    for k, (n, y, w) in enumerate(((7, 40, 1300), (6, 120, 1500), (9, 214, 1780))): [b.parca(daire(960+(i-(n-1)/2)*w/n, y+.00012*((i-(n-1)/2)*w/n)**2, 23, 19), rgb('ffe9b4'), 'atlas', 34, 12, 8) for i in range(n)]
    for x in (250, 1670): b.parca(egri([(x-150, 760, 's'), (x-150, 470), (x, 360), (x+150, 470), (x+150, 760, 's')]), rgb('5f7078'), 'bez', 12, 24, -10); b.kordon(egri([(x-150, 760, 's'), (x-150, 470), (x, 360), (x+150, 470), (x+150, 760, 's')], False), rgb('d9c9a0'), 9, met=.3)
def _havuz_on(b): p = egri([(-80, 960, 's'), (500, 920), (960, 910), (1420, 920), (2000, 960, 's'), (2000, 1200, 's'), (-80, 1200, 's')]); b.parca(p, rgb('c4cfcc'), 'atlas', 90, 40, 26, dokuH=.4); b.kordon(egri([(-80, 960), (500, 920), (960, 910), (1420, 920), (2000, 960)], False), rgb('e8e0c8'), 12, met=0, h=6); [b.dikis(yol([(x, 960), (x+20*(i-3), 1090)]), rgb('8fa4a8'), 18, 10, 4) for i, x in enumerate(range(200, 1800, 260))]
AGA_X = 1420
def hamam(b, t):
    """Buhar içinde Süleyman suda; ağa kenarda yalvarır."""
    T = T_hm(); q0 = T_('I03', '"Musa'); qs = s_('I03'); a4, ya, kk, ge, su, sk, yo = z_('I04'), T_('I04', 'yalvardı'), T_('I04', 'Kalk'), T_('I04', 'geldiler'), T_('I04', 'Süleyman'), T_('I04', 'sakalını'), T_('I04', 'yoldurdu'); T5 = T_5()
    cx, cy, cz = kf(t, (T, (900, 560, 1.0)), (q0, (800, 580, 1.22)), (qs, (790, 580, 1.34)), (z_('I07')+.9, (1080, 540, 1.10)), (s_('I07')+.9, (1090, 536, 1.14)), (s_('I12')+.6, (1150, 545, 1.20)), (a4+.4, (1250, 570, 1.18)), (kk, (1420, 540, 1.42)), (su-.2, (1420, 540, 1.46)), (su+.4, (900, 580, 1.32)), (sk-.25, (980, 580, 1.2)), (yo+.1, (1330, 590, 1.36)), (s_('I04')+.25, (1160, 800, 1.9)), (T5+.8, (1140, 850, 2.5))); cx, cy, cz = sinir(cx, cy, cz, -30, 1950)
    b.save(); kamera(b, cx, cy, cz); bas(b, 'hamam', _hamam, 1.3, pay=40); s = b.C.getSaveCount() if hasattr(b.C, 'getSaveCount') else 0
    # su
    p = yol([(x, 772+5*math.sin(x*.012+t*1.6)+3*math.sin(x*.03-t*2.1)) for x in range(-100, 2060, 60)]+[(2060, 1200), (-100, 1200)], True); b.parca(p, rgb('3f97a4'), 'atlas', 24, 20, 10, ton=(0, 1000, 0, 770, rgb('9ad4d2')), dokuH=.4)
    sal = sm(t, q0-.2, q0+.2)*(1-sm(t, qs+.1, qs+.6)); kn = s_h.konus(t, q0, qs, 14); em = sm(t, su, su+.3); an_ = sm(t, z_('I07')+.7, z_('I07')+1.2)*(1-sm(t, a4+.3, a4+.7)); da = sm(t, kel('I07', 'Belki')+.9, kel('I07', 'Belki')+1.5)*(1-sm(t, a4+.2, a4+.5)); yuz_ = dict(goz=lerp(lerp(.52, .62, an_)*(1-da), .95, em)-.12*sal+.0, gul=(.6+1.6*da)*(1-em), cat=.9*em, kas=.55*sal, agiz=max(kn, .4*em*(1-sm(t, su+.7, su+1.))), bak=(lerp(.3, .95, max(sm(t, a4+.6, a4+1.), em, an_)), lerp(lerp(-.2, -.45, an_), 0, em)))
    buyuyen(b, t); X, Y = 760, 560+5*math.sin(t*1.3); K = KIM['suleyman']; b.save(); b.tasi(X, Y); TN = K['y']['ten']; b.parca(egri([(-60, 84), (-190, 140), (-250, 230), (-262, 420, 's'), (262, 420, 's'), (250, 230), (190, 140), (60, 84)]), TN, 'ten', 26, 90, 40); hv = egri([(-226, 160), (-150, 128), (-60, 150), (0, 176), (70, 150), (160, 126), (232, 166), (256, 420, 's'), (-256, 420, 's')]); b.parca(hv, rgb('f4efe2'), 'kece', 34, 40, 20); [b.dikis(egri([(-236, 200+30*i), (0, 236+30*i), (240, 204+30*i)], False), SUL, 14, 10, 4.4) for i in range(2)]; b.restore(); b.save(); b.tasi(X, Y); bas_ciz(b, 'suleyman', 1.0, .05*math.sin(t*1.1)-.06*sal, **yuz_); b.restore()
    bas(b, 'su_on', lambda c: (c.parca(egri([(-100, 836, 's'), (400, 822), (960, 832), (1500, 820), (2060, 838, 's'), (2060, 1200, 's'), (-100, 1200, 's')]), rgb('3a8c9c'), 'atlas', 60, 24, 10, ton=(0, 1000, 0, 820, rgb('86c8c8')), dokuH=.4), [c.kordon(egri([(X-300-60*i, 846+14*i), (X, 868+16*i), (X+300+60*i, 846+14*i)], False), rgb('dff2ee'), 5, met=.2, a=.7) for i in range(2)]), 1.2, x=6*math.sin(t*.9), pay=60)
    w = t*7.5; hx = X+330+70*math.sin(w)*sal; b.parca(daire(X+232, 800, 40), TN, 'ten', 70, 20, 10) if False else None; el_y = lerp(870, 600, sal); (b.save(), b.kirp(dik(-100, -100, 2060, 846)), kol(b, [(X+186, 726+150*(1-sal)), (X+318, 836+60*(1-sal)), (hx, el_y+60*(1-sal))] if YT[0] is None else [(X+176, 716+300*(1-sal)), (X+322, 776+300*(1-sal)), (hx+14, 588+300*(1-sal))], 92, 50, TN, 'ten', 72, ten=TN, manset=TN, els=2.3, tut=False, a=-1.4+.5*math.sin(w)*sal), b.restore()) if sal > .02 else None
    # ağa
    g = sm(t, a4-.5, a4+.3)
    if g > 0:
        yk = sm(t, yo-.1, yo+.2); tit = 3*math.sin(t*37)*(yk+.3*sm(t, kk, kk+.2)); ax = lerp(2250, AGA_X, g); ay = 520+26*math.sin(math.pi*ln(t, ya-.1, ya+.5)); kn2 = s_h.konus(t, kk-.05, ge+.6, 15); b.save(); b.tasi(ax+tit, ay); b.olc(-1, 1); K2 = KIM['aga']; bust(b, 0, 0, .9, 1, K2['kaf'], None, None, cap=kar(K2['kaf'], FIL, .5), kusak=K2['kusak'], uz=620, tohum=27); o = dict(K2['y']); o['sboy'] = lerp(.62, .16, yk); o['sakalt'] = 'uzun' if yk < .5 else 'kisa'; yuz(b, 0, 0, .9, a=.10*math.sin(t*2.2)-.05+.12*yk, agiz=max(kn2, .75*yk*(1-sm(t, yo+.9, yo+1.4))), bak=(.8, .1), **dict(o, kas=1.2, cat=-.7, goz=1.15 if yk < .1 else lerp(1.15, .5, sm(t, yo, yo+.15))+.6*sm(t, yo+.6, yo+.9))); b.save(); b.olc(.9); K2['bas'](b); b.restore(); b.restore()
        em2 = sm(t, ya-.2, ya+.2)*(1-sm(t, sk-.2, sk)); [kol(b, [(ax-z*150+tit, 700), (ax-z*150-70, 830), (ax-70-22*z-26*em2+tit, 720-60*em2+8*math.sin(t*6))], 76, 50, K2['kaf'], h=70, ten=K2['y']['ten'], els=1.9) for z in (-1, 1)]
        if t > sk-.5:                                                                     # iki yandan iki el sakala uzanır
            c = sm(t, sk-.45, yo-.02); ge_ = sm(t, yo, yo+.35)
            for z in (-1, 1): hx, hy = ax+z*lerp(420, 62, c)+z*230*ge_, 660-70*ge_+tit; kol(b, [(ax+z*(600 if z > 0 else 500), 1330), (ax+z*(500 if z > 0 else 420), 900), (hx, hy)], 96, 52, (rgb('4a6a72'), rgb('6a4a5a'))[z > 0], h=84, ten=(rgb('c08a5c'), rgb('d6a274'))[z > 0], els=2.0); (killar(b, [(hx-z*10-14, hy-8), (hx-z*10+14, hy-8)], [(hx-z*20-34, hy+74), (hx-z*20+16, hy+82)], ton4(KIM['aga']['y']['sakal']), 40, 5, 3.4, .05) if ge_ > 0 else None)
    # suya düşen tutam
    if t > yo+.35:
        u = ln(t, yo+.35, yo+1.15); x, y = lerp(1270, 1150, u)+10*math.sin(t*5), lerp(620, 850, u*u)+(4*math.sin(t*2.2) if u >= 1 else 0); b.save(); b.tasi(x, y); b.don(.9*math.sin(t*2.4)*(1-u*.8)+.4); b.olc(1.05); killar(b, np.array(ornek([(-20, -8), (0, -12), (20, -8)], 12)), np.array(ornek([(-52, 74), (6, 92), (56, 66)], 12)), ton4(KIM['aga']['y']['sakal']), 90, 9, 4.4, .06, (.6, 1.1), 6, hh=3.); b.kordon(egri([(-24, -4), (0, 2), (24, -4)], False), rgb('8f8676'), 9, met=0); b.restore()
        if u >= 1: [b.kordon(daire(1150, 862, 60+90*((t*.6+i*.5) % 1), 14+20*((t*.6+i*.5) % 1)), rgb('e8f8f4'), 5, a=.8*(1-((t*.6+i*.5) % 1)), met=.2) for i in range(2)]
    for i in range(5): u = (t*.10+i*.2) % 1; bulut(b, 200+390*i+60*math.sin(t*.4+i), 900-640*u, .7+.7*u, rgb('f4f6f2'), .20*math.sin(math.pi*u), tohum=i+180, h=80, n=6, ic=rgb('dfe8e6'))
    b.restore(); return cx, cy, cz
ANX, ANY = 1440, 372                                                                       # buharda açılan anı
def ani_u(t): return sm(t, z_('I07')+.95, z_('I07')+1.75)*(1-sm(t, z_('I12')-.35, z_('I12')+.45))
def ani_buhar(D, t, S, kam):
    """I07: buharın içinde açılan anı: Süleyman küçük Musa'nın kuşağını bağlıyor (C05)."""
    g0 = ani_u(t); g = sm(g0, 0, .35); D = D.dizi() if isinstance(D, Bez) else D        # resim belirmez, buhar açılır
    if g <= 0: return D
    cx, cy, cz = kam; ox, oy = 960+(ANX-cx)*cz, 540+(ANY-cy)*cz; C = Bez(S); C.save(); C.tasi(ox-960, oy-540); s_cd.ani5(C, t-z_('I07')); C.restore(); q = .12+.88*g0
    def f(X, Y): a = np.arctan2(Y-oy, X-ox); r = np.hypot((X-ox)/(420*cz*q), (Y-oy)/(276*cz*q)); return np.clip((1-r+.075*np.sin(a*7+t*.7)+.05*np.sin(a*4-t*.9))*7, 0, 1)
    m = (alan(S, f)*g)[..., None]; A = C.dizi(); A[0] = np.clip(A[0].astype(np.float32)*np.array([1.10, .98, .80, 1], np.float32), 0, 255).astype(np.uint8); o = [np.where(m > .5, p, k) if i == 1 else (k*(1-m)+p*m+.5).astype(np.uint8) for i, (p, k) in enumerate(zip(A, D))]
    U = Bez(S, saydam=True); U.save(); kamera(U, cx, cy, cz)
    for i in range(15): a = i*2*math.pi/15+.1*math.sin(t*.5+i); bulut(U, ANX+430*q*math.cos(a), ANY+22+290*q*math.sin(a), (.34+.10*math.sin(i*2.3))*q, rgb('f4f6f2'), .80*g, tohum=i+240, h=70, n=6, ic=rgb('dfe8e6'))
    U.restore(); return ustune(o, U)
def buyuyen(b, t):
    """I12: buharda küçük kardeş; Süleyman bakmazken büyür."""
    a, k, bu, so = z_('I12'), kel('I12', 'küçüğün'), kel('I12', 'büyüdüğünü'), s_('I12'); g = sm(t, a-.25, a+.45)*(1-sm(t, so+.55, so+1.35))
    if g <= 0: return
    ds = bu+.42; y1 = sm(t, k+.05, ds); y2 = sm(t, ds-.05, kel('I12', 'fark')+.35); q = float(t > ds); x = 1440; pf = 1-min(1., abs(t-ds)/.42)
    b.save(); b.kat(g) if g < 1 else None
    if not q: cocuk(b, 'musa', x, 1010+60*y1, lerp(.98, 1.16, y1), -1, dict(bak=(.8, -.1), gul=.8, kas=.4), t, kol1=((-34, 70), (-6, 128)), kol2=((38, 74), (52, 132)))
    else: boydan(b, 'musa', x, lerp(1090, 1130, y2), lerp(1.12, 1.56, y2), -1, ifade=dict(bak=(.85, .15), cat=.6, kas=.1, goz=1.*kirp_goz(t, so+.2)), kol1=((-34, 74), (-10, 134)), kol2=((40, 74), (56, 134)), t=t)
    (b.restore() if g < 1 else None); b.restore()
    for i in range(6): u = (t*.16+i/6.) % 1; bulut(b, x-330+130*i+30*math.sin(t*.6+i), 930-200*u-40*(i % 2), .42+.25*u, rgb('f4f6f2'), .50*g*math.sin(math.pi*u), tohum=i+260, h=60, n=6, ic=rgb('dfe8e6'))
    for i, (dx, dy, r) in enumerate(((-30, 640, .95), (110, 700, .85), (-150, 730, .80), (30, 520, .72), (-80, 590, .62), (90, 600, .60), (10, 420, .50), (200, 780, .55), (-240, 800, .50), (0, 860, .60))):
        pi_ = 1-min(1., abs(t-ds-.05*math.sin(i*2.7))/(.62-.05*(i % 3))); (bulut(b, x+dx*(.8+.35*(1-pi_))+90*(t-ds), dy-70*(t-ds), r*(.45+.65*sm(pi_, 0, .8)), kar(rgb('f8faf6'), rgb('dfe9e6'), .35*(i % 3)), min(1., pi_*1.9), tohum=i+266, h=70+6*i, n=6, ic=rgb('e4ebe8')) if pi_ > 0 else None)
HAMAM_L = isik_((-.25, -.80, .55), (1.06, 1.0, .84), (.34, .40, .44), (.12, .12, .11), [(960, 260, 420, 700, (.34, .28, .16))], (960, 140, 1300, ((255, 240, 200), (190, 200, 190), (90, 120, 130)), (0, .4, 1), .5), 1.04, ruz=.35, parla=.8)
# ---- I05: kaçış, köy, dantel kar, sofra örtüsü
def T_5(): return z_('I05')-.45
def T_ko(): return T_('I05', 'Sabah')-.25
def T_or(): return T_('I05', 'köyden')-.55
MX, MY = 960, 560                                                                         # köyün ortası = çiçeğin yeri
def _koy_yer(b):
    b.parca(tum(), rgb('dfe5f0'), 'kece', 0, 1, 0); r = _r(690)
    for i in range(46): x, y = r.uniform(-300, 2200), r.uniform(-250, 1300); b.parca(egri([(x+r.uniform(120, 240)*math.cos(k*1.05), y+r.uniform(50, 110)*math.sin(k*1.05)) for k in range(6)]), kar(rgb('eef1f8'), rgb('c3cde4'), r.random()), 'kece', 3+i % 3, 40, 14, a=.8)
    for a in np.arange(0, 6.28, .5): b.dikis(egri([(MX+260*math.cos(a), MY+170*math.sin(a)), (MX+700*math.cos(a+.1), MY+460*math.sin(a+.1)), (MX+1400*math.cos(a+.05), MY+900*math.sin(a+.05))], False), rgb('a9b6d6'), 18, 16, 4, .8)
def dam_ust(b, x, y, a, s, tohum=1):
    """Tepeden bakılan karlı dam."""
    r = _r(691, tohum); b.save(); b.tasi(x, y); b.don(a); b.olc(s); w, h = 120*r.uniform(.9, 1.3), 84*r.uniform(.9, 1.15); q = _p(Color=renk((30, 36, 80), .30), MaskFilter=bul(14)); b.C.drawPath(dik(-w+20, -h+26, w+34, h+40, 8), q); b.parca(dik(-w, -h, w, h, 6), rgb('9a4a38'), 'kadife', 40, 12, 9); [b.dikis(yol([(-w+i*28, -h), (-w+i*28, h)]), rgb('6a2f2a'), 12, 7, 3) for i in range(1, int(2*w/28)+1)]
    p = egri([(-w-6, -h-6, 's'), (w+6, -h-6, 's'), (w-10, -h*.1), (w*.4, h*.22), (0, -h*.05), (-w*.5, h*.30), (-w+10, 0)]); b.parca(p, rgb('f4f6fb'), 'kece', 52, 26, 18); b.kordon(yol([(-w, 0), (w, 0)]), rgb('6a2f2a'), 8, met=0); b.parca(dik(w*.4, -h*.55, w*.4+30, -h*.55+30, 4), rgb('5a4a58'), 'kece', 64, 7, 7); b.restore()
DAM = [(MX+640*math.cos(a)*(1+.05*math.sin(i*2.)), MY+400*math.sin(a)*(1+.05*math.cos(i*3.)), a+1.57+.1*math.sin(i*5.), 1.0) for i, a in enumerate(np.linspace(0, 2*math.pi, 12)[:-1])]+[(MX+1050*math.cos(a), MY+680*math.sin(a), a+1.5, 1.05) for a in np.linspace(.2, 6.48, 15)[:-1]]
def _koy(b): [dam_ust(b, x, y, a, s, i) for i, (x, y, a, s) in enumerate(DAM)]
def ust_adam(b, x, y, a, s, col, bas_, t=0., sopa=True):
    """Tepeden bakılan insan: omuzlar ve başlık."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); q = _p(Color=renk((30, 36, 80), .34), MaskFilter=bul(8)); b.C.drawPath(daire(10, 12, 34, 26), q); b.parca(egri([(-46, 2), (-34, -17), (0, -21), (34, -17), (46, 2), (30, 18), (0, 21), (-30, 18)]), col, 'kadife', 34, 18, 12); [b.parca(serit(ornek([(z*36, 0), (z*(44 if z > 0 else 40), -20), (z*(34 if z > 0 else 26), -40)], 8), np.linspace(17, 12, 8)), kar(col, SIYAH, .12), 'kadife', 38, 7, 7) for z in (-1, 1)]
    if sopa: b.parca(serit(ornek([(26, 14), (34, -30), (38, -74)], 8), 7), rgb('6a4426'), 'iplik', 44, 4, 4, aci=1.57); b.isik(daire(38, -78, 26), (255, 160, 70), .7, 9); b.parca(yaprak(38, -70, -1.5+.2*math.sin(t*9+x), 26, 8), rgb('ffb84a'), 'atlas', 50, 5, 4)
    b.parca(daire(0, -2, 19), bas_, 'bez', 52, 14, 12); w_ = np.linspace(.8, 11., 40); b.ip(yol([(float(17.5*(1-.075*q)*math.cos(q+x)), float(-2+17.5*(1-.075*q)*math.sin(q+x))) for q in w_]), kar(bas_, KAHVE, .42), 2.2, .9, 2.); b.restore()                  # sarık: dolanan bez
def ust_atli(b, x, y, a, s, t, kos=1.):
    """Tepeden bakılan kızıl atlı: sağrı, yele, kulaklar, dizgini tutan kollar, sarılmış sarık."""
    f = t*11*kos; b.save(); b.tasi(x, y); b.don(a); b.olc(s); q = _p(Color=renk((30, 36, 80), .36), MaskFilter=bul(9)); b.C.drawPath(daire(14, 14, 40, 112), q); K, KO, YE = rgb('8a4a2a'), rgb('6a3420'), rgb('241318'); bs = 4*math.sin(f*.5)
    [b.parca(serit(ornek([(z*20, dy), (z*34, dy+20*math.sin(f+p_))], 5), 12), KO, 'kadife', 22, 5, 5) for z, dy, p_ in ((-1, -48, 0), (1, -48, 2.), (-1, 62, 3.), (1, 62, 5.))]
    [b.ip(egri([(0, 104), (5*math.sin(f*.5+k), 138), (k*6+13*math.sin(f*.5+k*.5), 178+4*k)], False), YE if k % 2 else rgb('3a2024'), 7, 1., 34+k, .7) for k in (-2, -1, 0, 1, 2)]
    b.parca(egri([(0, 112), (-30, 100), (-37, 62), (-27, 14), (-31, -34), (-20, -74), (0, -90), (20, -74), (31, -34), (27, 14), (37, 62), (30, 100)]), K, 'kadife', 36, 32, 24, ton=(-36, 0, 36, 0, kar(K, (255, 210, 150), .25)))
    b.parca(egri([(-15, -70), (-14, -112+bs), (-19, -138+bs), (-12, -172+bs), (0, -182+bs), (12, -172+bs), (19, -138+bs), (14, -112+bs), (15, -70), (0, -56)]), K, 'kadife', 46, 15, 14); b.parca(egri([(-5, -146+bs), (-4, -168+bs), (0, -174+bs), (4, -168+bs), (5, -146+bs), (0, -138+bs)]), FIL, 'kadife', 58, 5, 4); [b.parca(yaprak(z*13, -128+bs, -1.57+z*.42, 24, 9), KO, 'kadife', 60, 5, 4) for z in (-1, 1)]
    [b.ip(egri([(0, y0), (k*5, y0+8), (k*13+3*math.sin(f+y0), y0+22)], False), YE, 5, 1., 62, .7) for y0 in range(-122, -44, 9) for k in (-1, .1, 1)]; b.kordon(egri([(-17, -150+bs), (-26, -96), (-13, -46)], False), ALTIN, 4, h=8); b.kordon(egri([(17, -150+bs), (26, -96), (13, -46)], False), ALTIN, 4, h=8)
    b.parca(dik(-33, -6, 33, 56, 9), rgb('24304e'), 'keten', 46, 10, 8); b.kordon(dik(-33, -6, 33, 56, 9), ALTIN, 4, h=8); w = 9*math.sin(f*.7)
    b.parca(egri([(-26, 2), (-33, 40), (-28-w*.6, 96), (-10-w, 122), (12-w*.6, 108), (29-w*.3, 90), (33, 40), (26, 2), (0, -14)]), kar(SUL, SIYAH, .10), 'kadife', 58, 26, 18); [b.kivrim([(z*8, 16), (z*14-w*.2, 60), (z*12-w*.7, 108)], 9, 9, None) for z in (-1, .1, 1.1)]
    for z in (-1, 1): b.parca(serit(ornek([(z*27, 2), (z*35, -26), (z*13, -48)], 10), np.linspace(22, 15, 10)), SUL, 'kadife', 66, 10, 8); b.parca(daire(z*9, -51, 8), rgb('dba47c'), 'ten', 72, 6, 5)
    b.parca(daire(0, 2, 38, 23), SUL, 'kadife', 70, 18, 14); b.save(); b.tasi(0, -2); b.don(.25); b.parca(daire(0, 0, 28, 25), rgb('cdb596'), 'bez', 84, 16, 12)
    for i in range(6): c = i*1.05+.3; v_ = np.linspace(0, 1, 16); b.parca(serit([(lerp(24, 15, v)*math.cos(c+2.1*v), lerp(21, 13, v)*math.sin(c+2.1*v)) for v in v_], 3+12*np.sin(np.pi*np.clip(v_, .06, .94))), rgb('f2e6d0') if i % 2 else rgb('e6d6ba'), 'bez', 92+i, 6, 5)
    for i in range(6): c = i*1.05+.5; b.ip(egri([(lerp(25, 13, v)*math.cos(c+1.9*v), lerp(22, 12, v)*math.sin(c+1.9*v)) for v in (0, .5, 1)], False), rgb('a88c68'), 1.8, .8, 100, .5)
    b.parca(egri([(-10, 7), (-13, -3), (-5, -13), (6, -12), (12, -3), (8, 8)]), SUL, 'kadife', 104, 12, 9); [b.kivrim([(-2, -4), (9*math.cos(c), 9*math.sin(c)-2)], 3, 6, None) for c in (.3, 1.5, 2.8, 4.1, 5.3)]; b.restore(); b.restore()
def dantel(b, x, y, r, a, h=60, tohum=1, al=1.):
    """Tığ işi büyük kar tanesi: ortası delikli dantel."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(r/100.); n = 8+2*(tohum % 2); D = egri([((100 if j % 2 else 86)*math.cos(j*math.pi/n), (100 if j % 2 else 86)*math.sin(j*math.pi/n)) for j in range(2*n)]); d2 = skia.Path(D); [d2.addPath(yaprak(34*math.cos(q), 34*math.sin(q), q, 38, 9)) for q in np.arange(n)*2*math.pi/n]; [d2.addCircle(80*math.cos(q+math.pi/n), 80*math.sin(q+math.pi/n), 5.5) for q in np.arange(n)*2*math.pi/n]; d2.setFillType(skia.PathFillType.kEvenOdd); b.parca(d2, rgb('fbfaf4'), 'keten', h, 5, 5, a=al, dokuH=.6, kal=.4); b.kordon(D, rgb('ffffff'), 5, met=0, h=3, a=al); b.kordon(daire(0, 0, 29), rgb('ffffff'), 5, met=0, h=3, a=al); gunes_(b, 0, 0, 21, rgb('f2eee2'), None, 8, h+4) if al > .5 else None; b.restore()
def _yagan():
    r = _r(692); O = []
    for k, (nx, ny) in enumerate(((9, 5), (10, 6))):                                         # iki kat: ikincisi boşluğu kapatır
        for j in range(ny):
            for i in range(nx): O.append((-20+(i+.5*(j % 2))*1960/(nx-1)+r.uniform(-46, 46), -10+j*1100/(ny-1)+r.uniform(-40, 40), r.uniform(150, 200), r.uniform(0, 6.3), min(1., .5*k+.5*r.random())))
    return sorted(O, key=lambda o: o[4])
_YG = _yagan()
CIC = [(0, 1.)]
def cicek(b, x, y, s, u, t=0.):
    """Kızıl nakış çiçek: u 0→1 taç taç işlenir."""
    if u <= 0: return
    b.save(); b.tasi(x, y); b.olc(s)
    for i, (a, L) in enumerate(((2.5, 210), (.62, 215), (1.62, 190))): v = sm(u, .02+.10*i, .30+.10*i); Q = ornek([(0, 0), (L*.5*math.cos(a)+18, L*.5*math.sin(a)), (L*math.cos(a), L*math.sin(a))], 24)[:max(2, int(24*v))]; b.kordon(yol(Q), rgb('3f7a4c'), 9, met=.2); (b.parca(yaprak(*Q[-1], a+.5, 74*v, 20*v), rgb('4a8a54'), 'iplik', 8, 9, 7, aci=a+.5), b.parca(yaprak(*Q[len(Q)//2], a-.9, 60*v, 17*v), rgb('5f9a58'), 'iplik', 8, 9, 7, aci=a-.9)) if v > .05 else None
    for k, (n, R, c, w) in enumerate(((8, 158, kar(SUL, SIYAH, .16), 46), (8, 118, SUL, 40), (6, 74, rgb('e8524a'), 30))):
        for i in range(n):
            v = sm(u*1.5-.25-.22*k-.03*i, 0, .22); a = i*2*math.pi/n+k*.39
            if v > 0: b.parca(yaprak(12*math.cos(a), 12*math.sin(a), a, R*v, w*v), c, 'iplik', 14+7*k, 16, 11, aci=a); b.ip(yol([(18*math.cos(a), 18*math.sin(a)), (R*.86*v*math.cos(a), R*.86*v*math.sin(a))]), kar(c, SIYAH, .4), 3, .8, 1.)
    v = sm(u, .8, 1.); b.parca(daire(0, 0, 26*v+.1), SAFRAN, 'sirma', 40, 12, 10, ol=.7); b.restore()
def tabak(b, x, y, r, ne, h=26):
    """Tepeden bakılan tabak."""
    q = _p(Color=renk((40, 20, 20), .30), MaskFilter=bul(12)); b.C.drawPath(daire(x+8, y+12, r), q); b.parca(daire(x, y, r), (rgb('b8763a'), rgb('24507a'), rgb('d9c9a0'))[ne % 3], 'sirma' if ne % 3 == 0 else 'atlas', h, r*.3, 12); b.kordon(daire(x, y, r-3), ALTIN, 7, h=4); b.parca(daire(x, y, r*.76), kar((rgb('b8763a'), rgb('24507a'), rgb('d9c9a0'))[ne % 3], SIYAH, .25), 'atlas', h-6, 14, -6); rr = _r(693, ne)
    if ne % 5 == 0: [nar(b, x+r*.36*math.cos(k*1.257+1.57), y+r*.36*math.sin(k*1.257+1.57), r*.25) for k in range(5)]
    elif ne % 5 == 1: b.parca(daire(x, y, r*.66), rgb('f4e6bc'), 'kece', h+4, r*.5, 24); [b.parca(daire(x+r*.5*q_*math.cos(a), y+r*.5*q_*math.sin(a), r*.05), rgb('b5542c'), 'kadife', h+26, 4, 4) for q_, a in zip(rr.random(16)**.5, rr.random(16)*6.3)]
    elif ne % 5 == 2: [b.parca(daire(x+r*.62*q_*math.cos(a), y+r*.62*q_*math.sin(a), r*.12), rgb('6a3a7a') if i % 3 else rgb('8a5296'), 'atlas', h+6+i, 8, 8) for i, (q_, a) in enumerate(zip(rr.random(24)**.5, rr.random(24)*6.3))]
    elif ne % 5 == 3: [b.parca(egri([(x+r*.5*math.cos(a+k)*(.9 if j % 2 else .75)*.6+r*.28*math.cos(k*2.1), y+r*.5*math.sin(a+k)*(.9 if j % 2 else .75)*.6+r*.28*math.sin(k*2.1)) for j, a in enumerate(np.linspace(0, 6.283, 9)[:-1])]), rgb('d9a45c'), 'kece', h+8+k, r*.2, 14) for k in range(3)]
    else: [b.parca(yaprak(x, y, a, r*.62, r*.16), (rgb('5f8a48'), rgb('8aa84e'))[i % 2], 'kadife', h+4+i, 9, 7) for i, a in enumerate(np.arange(9)*.698)]
TAB = ((330, 300, 128, 0), (330, 780, 120, 1), (1590, 300, 122, 1), (1600, 790, 130, 5), (690, 150, 92, 2), (1230, 150, 96, 3), (640, 940, 94, 3), (1290, 945, 90, 2), (110, 545, 90, 4), (1810, 545, 92, 4))
def _ortu_bez(b):
    b.parca(tum(), rgb('fbf8ee'), 'keten', 0, 1, 0, dokuH=.8); [dantel(b, x, y, 118, i*.3, 5, i, 1.) for i, (x, y) in enumerate([(x, y) for x in range(-60, 2060, 212) for y in (-20, 1100)]+[(x, y) for y in range(150, 1000, 190) for x in (-30, 1950)])]; b.dikis(dik(90, 90, W-90, H-90, 40), SUL, 18, 12, 5); b.dikis(dik(108, 108, W-108, H-108, 34), rgb('d9b56a'), 9, 9, 3.4)
def sofra_ust(t, S, cic=None, kb=None, tab=None, yama=None, el_=True):
    """Tepeden sofra (beş dizi): K06 ve K08 da çağırır."""
    To = T_or(); Tb = To+2.05; b = Bez(S); bas(b, 'ortubez', _ortu_bez); u = cic if cic is not None else ln(t, Tb+1.95, Tb+3.5); 
    for i, (x, y, r, n) in enumerate(TAB):
        q = 1. if tab is not None else yay(t, Tb+.35+.09*i, Tb+.80+.09*i, .5); 
        if q > 0: b.save(); b.tasi(x, y); b.olc(1+.9*(1-q)); b.tasi(-x, -y); b.kat(min(1, q*2.5)); tabak(b, x, y, r, n, 26+90*max(0, 1-q)); b.restore(); b.restore()
    cicek(b, MX, MY, 1.12*(1+.020*math.sin(t*1.7)*(cic is None)), u, t); A = b.dizi(); k = (sm(t, To+.7, To+1.5)*(1-sm(t, Tb+1.05, Tb+2.0))) if kb is None else kb
    if k > 0: hx = sm(t, Tb+.9, Tb+2.0); g = alan(S, lambda X, Y: np.exp(-(((X-MX+.3*(Y-MY))/215.)**2+((Y-MY)/128.)**2)**1.25)*60*(1+.09*np.sin(X*.034+Y*.02+1.4*np.sin(Y*.02)))); A = yuk_ekle(A, g*k)
    g_ = (1-sm(t, Tb-.2, Tb+.9)) if kb is None else 0
    if g_ > 0: A = yuk_ekle(A, alan(S, lambda X, Y: 16*(np.sin(X*.013+Y*.006+1.2*np.sin(Y*.007))*np.sin(Y*.011-X*.003)+.6*np.sin(X*.021-Y*.017)))*g_)
    U = Bez(S, saydam=True); K = rgb('5a7a86')
    if el_ and Tb+.55 < t < Tb+2.75:                                                      # örtüyü okşayıp düzelten el
        q = sm(t, Tb+.6, Tb+1.0); w = sm(t, Tb+2.1, Tb+2.7); v = ln(t, Tb+1.0, Tb+2.1); hx, hy = MX+lerp(330, -210, sm(v))+60*math.sin(v*9.4)*(1-v)+900*(1-q)+1700*w, MY+40+26*math.sin(v*6.3)+260*(1-q)+520*w; kol(U, [(hx+1180, hy+720), (hx+520, hy+236), (hx+70, hy+8)], 150, 92, K, h=110, ten=rgb('d6a274'), manset=ALTIN, els=3.4, tut=False, a=3.1)
    n = yama if yama is not None else [ln(t, z_('I06')-.45+.42*i, z_('I06')+.0+.42*i) for i in range(2)]
    if n[0] > 0:
        yama_say(U, MX, MY, 2, n, 150, 84, 5)
    if yama is None and z_('I06')-.95 < t < z_('I06')+1.9:                              # iğne sağ üstten gelir, ilmekten ilmeğe kayar
        x, y = np.mean([s_h.yama_uc(MX, MY, 2, [ln(t+w_, z_('I06')-.45+.42*i, z_('I06')+.42*i) for i in range(2)], 150, 84) for w_ in np.linspace(-.08, .08, 9)], 0); g = sm(t, z_('I06')+.8, z_('I06')+1.4)+1-sm(t, z_('I06')-.95, z_('I06')-.40)
        if g < 1: igne(U, x+1500*g, y-1000*g+6*math.sin(t*20)*(n[1] < 1), 330, .75, 12, (238, 232, 216), h=70, ip_=KIZIL)
    return ustune(A, U)
SOFRA_UST = isik_((-.48, -.62, .60), (1.20, 1.10, .92), (.36, .36, .40), (.10, .09, .08), [], (700, 200, 1700, ((255, 244, 214), (240, 214, 170), (180, 150, 130)), (0, .5, 1), .28), .98, ruz=.34, parla=.4)
SAFAK = isik_((.46, -.66, .56), (1.02, .92, .90), (.32, .36, .48), (.10, .10, .12), [], (1500, 200, 1500, ((255, 226, 200), (210, 200, 220), (130, 140, 190)), (0, .4, 1), .35), 1.0, ruz=.35)
def kacis(b, t):
    """Gece: karda kızıl atlı."""
    T = T_5(); bas(b, 'ggok', _g_gok); b.save(); kamera(b, lerp(900, 1080, ln(t, T, T+2)), 620, 1.35); bolge(b, 'gyer', _g_yer, -900, 480, 2900, 1300, .7); f = t*10; x = kd(t, (T, 700), (T+2.2, 1260)); b.isik(daire(1520, 250, 90), (200, 210, 255), .5, 30); atli(b, 'suleyman', x, 940, .92, 1, f, 1., 1., at_=dict(col=YAGIZ, ortu=rgb('7a1f2a'), goz=1.1), ifade=dict(bak=(-.8+.0*t, 0), kas=.8, cat=-.2, goz=1.2), bin=dict(kol_=((30, 40), (96, 10)), pelerin=rgb('b0262a'), ruz=1.2, egil=.10), t=t); [bulut(b, x-200-110*((t*3+i*.3) % 1)-60*i, 995, .26+.1*i, rgb('eef1f8'), .7*(1-((t*3+i*.3) % 1))*sm((t*3+i*.3) % 1, 0, .22), tohum=i+176, h=30, n=5) for i in range(3)]; b.restore(); kar_yagisi(b, t, 130, 7, ruz=-300, hiz=160)
def koy(b, t):
    """Sabah, tepeden: damların halkası, ortada kızıl."""
    T = T_ko(); e, sr, To = T_('I05', 'etrafını'), T_('I05', 'sardılar'), T_or(); ya = tek_u(t); z = lerp(lerp(1.55, 1.12, sm(t, T, sr+.6)), 7., ya**1.6); b.save(); kamera(b, MX, MY-10, z, .06*(1-sm(t, T, To+1.))); bas(b, 'koyyer', _koy_yer, .9, pay=300); bas(b, 'koy', _koy, .9, pay=300)
    r = _r(694); n = 26
    for i in range(n):
        a = i*2*math.pi/n+.08*math.sin(i*3.); q = sm(t, e-.35+.02*i, sr+.45+.01*i); R = lerp(900, 330+34*(i % 2), q); ust_adam(b, MX+R*math.cos(a), MY+R*.72*math.sin(a), a-1.57+.08*math.sin(t*3+i), .92, (rgb('6a5a48'), rgb('4a5a6a'), MUS, rgb('7a4a3a'), rgb('5a6a4a'))[i % 5], (rgb('d8c49a'), rgb('8a7a5a'), rgb('efe6d0'))[i % 3], t, i % 3 == 0)
    u = ln(t, T-.1, e+.4); dn = 3.2*sm(t, e+.1, sr+.7); x, y = (MX, MY) if u >= 1 else yol_nokta([(MX-900, MY+560), (MX-420, MY+240), (MX-150, MY+110), (MX, MY)], sm(u))[:2]; ust_atli(b, x, y, lerp(1.05, 1.05+dn, 1), lerp(1.85, 1.5, sm(t, e, sr)), t, 1-.85*sm(t, e, sr)); b.restore()
def tek_u(t): return sm(t, z_('I10')-.62, z_('I10')-.02)*(1-sm(t, s_('I10')+.22, s_('I10')+.80))
TK_ = (('tk0', 'c08a5c', '6a4a30', 'kisa', '6a5a48', 'd8c49a'), ('tk1', 'd6a274', '8a7f74', 'uzun', '4a5a6a', 'efe6d0'), ('tk2', 'b57c52', '2a1c18', 'top', '7a4a3a', 'cdb88a'), ('tk3', 'e0b086', '4a2c1c', 'sivri', '5a6a4a', 'e4d6b4'), ('tk4', 'c99468', 'b8aa98', 'top', '6a4a5a', 'd8c49a'), ('tk5', 'cf9c70', '3a2a20', 'yok', '58606a', 'efe6d0'))
for i_, (k_, tn, sk, st, kf_, bs) in enumerate(TK_): KIM[k_] = dict(y=dict(sakal=rgb(sk), sakalt=st, sboy=.5+.1*(i_ % 3), biyik=1., ten=rgb(tn), en=.94+.05*(i_ % 3), burun=.9+.12*(i_ % 3), goz=.95, yas=.4, tohum=121+i_), sar=dict(en=120, boy=78, col=rgb(bs), tepe=rgb(kf_), tepeh=26, n=4), kaf=rgb(kf_), kusak=rgb('8a7a5a'), mat='kece', cap=KEMIK)
def _tek_arka(b):
    gok(b, 1300, -480, rgb('8f94c0'), rgb('f2cdb8'), 34, None, 16, tohum=27, ton=.06); [bulut(b, x, y, s, rgb('d8c4cc'), .9, tohum=i+280, ic=rgb('f4e2dc'), en=1.5, h=7) for i, (x, y, s) in enumerate(((330, 170, 1.2), (1040, 100, .9), (1660, 210, 1.3)))]
    P = [(-80, 520), (300, 486), (800, 512), (1300, 480), (2000, 520)]; q = egri([(-80, 1200, 's'), (-80, 520, 's')]+P[1:-1]+[(2000, 520, 's'), (2000, 1200, 's')]); b.parca(q, rgb('dfe5f0'), 'kece', 12, 60, 26); tarla(b, q, P, 95, rgb('dfe5f0'), rgb('c6cfe2'), 11, 190, .7, .12); r = _r(699)
    for i, x in enumerate((60, 330, 610, 1210, 1500, 1790)): w, h, y = 104+16*(i % 3), 96+14*(i % 2), 590+26*(i % 3); b.parca(dik(x-w, y-h, x+w, y+40, 3), rgb('b98f6a') if i % 2 else rgb('a87f60'), 'keten', 22, 14, 9, dokuH=.4); b.parca(dik(x-22, y-h+34, x+20, y-h+82, 3), rgb('4a3040'), 'bez', 24, 5, -3); b.parca(egri([(x-w-26, y-h+12, 's'), (x, y-h-92, 's'), (x+w+26, y-h+12, 's')]), rgb('9a4a38'), 'kadife', 32, 12, 9); b.parca(egri([(x-w-28, y-h+6, 's'), (x-w*.3, y-h-70), (x, y-h-104), (x+w*.3, y-h-70), (x+w+28, y-h+6, 's'), (x+w*.5, y-h-20), (x, y-h-44), (x-w*.5, y-h-20)]), rgb('f4f6fb'), 'kece', 40, 20, 15)
def tek(b, t, kam=None):
    """Halkanın içinde, göz hizasında: o da birini arar; bakışını tutan çıkmaz."""
    a, r_, o = z_('I10'), kel('I10', 'araya'), kel('I10', 'olmadı'); so = s_('I10'); b1, b2 = sm(t, a-.10, a+.22), sm(t, r_-.02, r_+.32); b3 = sm(t, o-.12, o+.22); bk_ = b2
    if YT[0] is not None: b1, b2, b3, bk_ = sm(t, 466.7, 467.7), sm(t, 468.0, 469.0), sm(t, 468.9, 470.2), 0.          # yeni sözde üç jest yarım saniyeye sıkışıyordu: tek kol uzanır, gözler döner
    bx = lerp(lerp(.2, -.9, b1), .92, b2)*(1-b3)
    b.save(); kamera(b, *(kam or (960, 540, 1.04+.07*sm(t, a-.5, so+.8)))); bas(b, 'tekarka', _tek_arka, pay=60)
    for i, (x, y, s, yon) in enumerate(((190, 452, .60, 1), (470, 430, .54, 1), (1450, 432, .54, -1), (1730, 456, .60, -1))):
        g = (b1*(1-0) if yon > 0 else b2); d_ = sm(g, .45, 1.); yarim(b, 'tk%d' % i, x+2*math.sin(t+i), y+3*math.sin(t*1.2+i)+16*d_, s, yon, .15*d_, uz=1700, bak=(lerp(.75, .35, d_), lerp(0, .95, d_)), goz=lerp(1.02, .42, d_), kas=.3, cat=.1)
    y = 420+3*math.sin(t*1.6); uz_ = b1*(1-b3); K = KIM['suleyman']; yon_h = -1 if t < r_+.12 else 1
    yarim(b, 'suleyman', 960, y+20*b3, 1.10, 1, -.04*b1+.08*b2-.02*b3, uz=760, bak=(bx, .1+.35*b3), goz=lerp(1.12, .82, b3)*kirp_goz(t, o+.55), kas=.9-.5*b3, cat=-.45, gul=-.2, agiz=0.)
    e = lerp(0, 1, uz_)*abs(lerp(-1, 1, bk_)); zz = lerp(-1, 1, bk_); (b.kat(sm(e, .01, .14)), kol(b, [(960+zz*168, y+226), (960+zz*lerp(210, 330, e), y+lerp(420, 330, e)), (960+zz*lerp(120, 560, e), y+lerp(560, 236, e))], 122, 74, K['kaf'], h=90, ten=K['y']['ten'], els=2.5, tut=False, a=(math.pi if zz < 0 else 0)), b.restore()) if e > .01 else None
    for i, (x, y_, s, yon) in enumerate(((40, 640, 1.25, 1), (1880, 650, 1.28, -1))):                                        # önde sırtı dönük iki adam
        c = (rgb('4a4238'), rgb('3f4a52'))[i]; x += 6*math.sin(t*.8+i*2); b.save(); b.tasi(x, y_); b.olc(s*yon, s); bust(b, 0, 0, 1., 1, c, None, None, cap=c, ic=c, uz=560, tohum=i+3, mat='kece'); b.parca(daire(0, -6, 82, 92), rgb('6a4a34'), 'ten', 60, 40, 20); sarik(b, 0, -58, 128, 88, col=(rgb('d8c49a'), rgb('e6dcc4'))[i], tepe=c, tepeh=24, n=5, tohum=i+5); b.restore()
    b.restore(); kar_yagisi(b, t, 60, 8, ruz=-60)
def ortu2(b, t):
    """Dantel dantel inen kar; kat kat örter."""
    To = T_or()
    for i, (x, y, r, a, v) in enumerate(_YG):
        t0 = To-.55+1.75*v**.8; u = ln(t, t0-.95, t0)
        if u <= 0: continue
        g = u*u*(3-2*u); k = 1-u; dantel(b, x+90*k*math.sin(i), y-520*k*k, r*(1+.55*k), a+1.4*k, 34+130*k, i, min(1, u*4))
def sahne(t, S):
    T = T0(); T2, T3, Th, T5, Tk, To = T_2(), T_3(), T_hm(), T_5(), T_ko(), T_or()
    if T_ort()-.05 < t < T2+1.15:                                                       # örtüdeki anı, sonra Amasya'daki sofra
        A, L = sahne8(t, S); g = is_u(t)
        if g < 1: b = Bez(S); i1(b, t); return [np.where(g > .5, p, k) if i == 1 else (k*(1-g)+p*g+.5).astype(np.uint8) for i, (p, k) in enumerate(zip(A, b.dizi()))], harman(SOFRA_L, L, g), None
        if t > T2: A = A.dizi() if isinstance(A, Bez) else A; B, L2 = i2(t, S); u = ln(t, T2, T2+1.15); return tente(A, B, S, u, t, False), harman(L, L2, sm(u)), None
        return A, L, None
    if t < T2:
        b = Bez(S); i1(b, t); L = SOFRA_L
        if t < T+2.: return yelken_gir(b, t, S)
        return b, L, None
    if t < T3+.8:
        A, L = i2(t, S)
        if t < T3: return A, L, None
        b = Bez(S); i3(b, t); u = ln(t, T3, T3+.8); return karla(A, b.dizi(), S, u, t), harman(L, GECEKAR, sm(u)), None
    if t < Th+.9:
        b = Bez(S); i3(b, t)
        if t < Th: return b, GECEKAR, None
        c = Bez(S); hamam(c, t); u = ln(t, Th, Th+.9); return karla(b.dizi(), c.dizi(), S, u, t), harman(GECEKAR, HAMAM_L, sm(u)), None
    if t < T5+.8:
        b = Bez(S); kam = hamam(b, t)
        if ani_u(t) > 0: return ani_buhar(b, t, S, kam), HAMAM_L, None
        if t < T5: return b, HAMAM_L, None
        c = Bez(S); kacis(c, t); u = ln(t, T5, T5+.8); return karla(b.dizi(), c.dizi(), S, u, t), harman(HAMAM_L, GECEKAR, sm(u)), None
    if t < Tk+.7:
        b = Bez(S); kacis(b, t)
        if t < Tk: return b, GECEKAR, None
        c = Bez(S); koy(c, t); u = ln(t, Tk, Tk+.7); return karla(b.dizi(), c.dizi(), S, u, t), harman(GECEKAR, SAFAK, sm(u)), None
    if t < To+2.05:
        gt = sm(tek_u(t), .62, .95); b = Bez(S); koy(b, t); ortu2(b, t); u = sm(t, To+1.25, To+2.0); A = b.dizi()
        if gt > 0: c = Bez(S); tek(c, t); A = [np.where(gt > .5, p, k) if i == 1 else (k*(1-gt)+p*gt+.5).astype(np.uint8) for i, (p, k) in enumerate(zip(c.dizi(), A))]
        if u > 0: B = sofra_ust(t, S); A = [(p.astype(np.float32)*(1-u)+q.astype(np.float32)*u).astype(p.dtype if i != 1 else np.float32) for i, (p, q) in enumerate(zip(A, B))]
        return A, harman(SAFAK, SOFRA_UST, sm(t, To+.4, To+2.)), None
    return sofra_ust(t, S), SOFRA_UST, None
def karla(A, B, S, u, t):
    """Yakın plandan geçen kar ve buhar bulutu; ardında resim değişmiştir."""
    m = np.clip(alan(S, lambda X, Y: (u*1.5-.25-(X*.00030+Y*.00012)+.10*np.sin(X*.006+Y*.004+t)+.06*np.sin(X*.013-Y*.011-t*2))*7), 0, 1)[..., None]; o = [np.where(m > .5, b_, a_) if i == 1 else (a_*(1-m)+b_*m).astype(np.uint8) for i, (a_, b_) in enumerate(zip(A, B))]; U = Bez(S, saydam=True); q = lerp(-500, 2500, u)
    for i in range(14): r = _r(696, i); x, y = q+r.uniform(-300, 300)-(i % 7)*0, -40+1160*((i*.618) % 1); bulut(U, x-90+.25*(540-y), y+70, r.uniform(.9, 1.5), kar(rgb('f4f6f8'), rgb('dfe6f0'), r.random()), .93*math.sin(math.pi*min(1, max(0, u)))**.3, tohum=i+200, ic=rgb('ffffff'), h=70, n=6)
    return ustune(o, U)
def tente(A, B, S, u, t, serit_=True):
    """Gölgeliğin tentesi iner, kareyi örter; ardında deniz vardır, tente yelken olup gider."""
    U = Bez(S, saydam=True); d, g = 1-(1-ln(u, 0, .46))**2.2, ln(u, .54, 1.)**1.7; dx, dy = 2500*g, -1480*(1-d); sis = 190*math.sin(math.pi*min(1, g*1.3)); r = 26*math.sin(t*5); U.save(); U.tasi(dx, dy)
    al = [(2160-200*i, 1190+(64 if i % 2 else 0)+10*math.sin(t*6+i)) for i in range(13)]; p = egri([(-200, -220, 's'), (960, -240), (2140, -220, 's'), (2170+sis, 480+r)]+al+[(-240, 1180, 's'), (-160+sis, 480+r)]); U.parca(p, FIL, 'keten', 60, 90, 50, kal=.6, dokuH=.8); U.save(); U.kirp(p)
    if not serit_: [U.dikis(egri([(-150+sis*.8, 480+r+z), (960, 1050+z), (2060+sis, 480+r+z)], False), KIZIL, 18, 12, 5) for z in (0, 26)]
    [U.parca(egri([(-240+310*i, -260), (-85+310*i, -260), (-85+310*i+sis*.8, 480+r), (-85+310*i, 1300), (-240+310*i, 1300), (-240+310*i+sis*.8, 480+r)]), KIZIL, 'atlas', 66, 14, 4, kal=.6) for i in range(8 if serit_ else 0)]; [U.kivrim([(x, -200), (x+sis, 480+r), (x+30, 1240)], 70, 20, p) for x in range(-100, 2200, 260)]; U.restore(); U.kordon(p, ALTIN, 13, h=6)
    [U.parca(yaprak(al[i][0], al[i][1]+34, 1.57, 78, 15), ALTIN, 'sirma', 70, 9, 7) for i in range(1, 13, 2)]; U.restore(); return ustune(A if u < .5 else B, U)
def iris(A, B, S, u):
    """Uzaktaki deniz şeridi büyür, öbür kıyı olur."""
    k = sm(u)**1.5; y0, y1 = lerp(430, -60, k), lerp(560, 1140, k); m = np.clip(alan(S, lambda X, Y: np.minimum(Y-(y0+10*np.sin(X*.008)), (y1+12*np.sin(X*.009+1))-Y)/9.+.5, 2), 0, 1)[..., None]*sm(u, 0, .25); return [np.where(m > .5, b_, a_) if i == 1 else (a_*(1-m)+b_*m).astype(np.uint8) for i, (a_, b_) in enumerate(zip(A, B))]
def yelken_gir(b, t, S):
    """Yakından geçen geminin yelkeni kareyi tutar; açılınca gölgelik."""
    T = T0(); D, L0 = s_h.deniz(t, S); u = ln(t, T, T+1.05); v = ln(t, T+.95, T+1.95); U = Bez(S, saydam=True)
    A = D if v <= 0 else b.dizi(); x = lerp(-2080, 120, 1-(1-u)**2); r = 40*math.sin(t*2.2)
    if v < 1:                                                                              # yelken: sonra üst kenarı gölgeliğe oturur
        q = sm(v); al = [(x-60, -180), (x+900, -160), (x+1760+r, 60), (x+1960+r, 560), (x+1840, 1000), (x+900, 1130), (x-200, 1100), (x-300, 500)]; ge = [(-80, -120), (960, -120), (2000, -120), (2000, 100), (2000, 340), (960, 210), (-80, 340), (-80, 100)]; P = [(lerp(a[0], g[0], q), lerp(a[1], g[1], q)) for a, g in zip(al, ge)]; p = egri(P); U.kat(1-sm(v, .82, 1.)); U.parca(p, FIL, 'keten', 60, 90, 50, kal=.6, dokuH=.5); U.save(); U.kirp(p)
        for i in range(-7, 8): U.parca(yol([(lerp(x+840+i*300-60, 960+i*70-22, q), lerp(-200, -120, q)), (lerp(x+840+i*300+60, 960+i*70+22, q), lerp(-200, -120, q)), (lerp(x+840+i*300+90, 960+i*250+70, q), lerp(1200, 460, q)), (lerp(x+840+i*300-30, 960+i*250-70, q), lerp(1200, 460, q))], True), KIZIL, 'atlas', 66, 14, 4, kal=.6)
        U.restore(); [U.kivrim([(lerp(x+200+260*i, 200+260*i, q), -100), (x+260*i+300+r, lerp(500, 90, q)), (lerp(x+200+260*i, 200+260*i, q), lerp(1000, 200, q))], 60, 20, p) for i in range(7)]; U.kordon(p, ALTIN, 12, h=6); U.restore()
    return ustune(A, U), harman(L0, SOFRA_L, sm(t, T+.6, T+1.7)), None
kare = kareci(sahne)
def olay():
    O = [(T0(), 'yelken', .8, 1.6), (z_('I01')-.3, 'kopuz_sofra', .7, 7.), (z_('I01')+.7, 'kahkaha', .5, 1.4), (T_('I01', "Bursa'yı")-.1, 'tabak', .7, .3), (T_('I01', "Ankara'yı")-.1, 'tabak', .7, .3), (T_2(), 'yelken', .8, 1.2), (T_2()+.5, 'deniz', .6, 7.5), (T_('I02', 'yolladı')-.4, 'kayik', .6, 4.), (T_3()-.1, 'ruzgar', .8, 10.), (T_3()+.3, 'at_kos', .8, 2.6), (T_('I03', 'yenildi')-.05, 'dusus', .8, .5), (T_('I03', 'kışında')-1.2, 'ordu_yuru', .8, 4.3), (T_hm()+.2, 'hamam', .6, 10.), (T_('I04', 'yoldurdu')+.02, 'yolma', .9, .4), (T_('I04', 'yoldurdu')+1.1, 'damla', .6, .4), (T_5()+.1, 'at_kos', .8, 1.4), (T_ko()+.2, 'kalabalik', .6, 3.), (T_or()-.4, 'kar_ortu', .9, 3.)]; Tb = T_or()+2.05; return O+olay8()+[(Tb+.55+.09*i, 'tabak', .5, .25) for i in range(len(TAB))]+[(Tb+1.0, 'bez_oksa', .7, 1.1), (Tb+2.0, 'igne_hizli', .5, 1.4)]+[(z_('I06')-.30+.42*i, 'igne', .7, .25) for i in range(2)]
__all__ = [n for n in globals() if not n.startswith('__')]
