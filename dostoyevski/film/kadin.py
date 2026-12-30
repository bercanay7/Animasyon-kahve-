"""Kadın giysisi, küçük canlılar, mektup, demet. Baş ölçüsü adam() ile aynı: baş (0,0), yer 1857."""
from s_c import *
KREM = rgb('fff0dc')
def _korse(b, col, sal, yaka, ten):
    T0, T1, T2, T3 = ten; p = egri([(-40, 60), (-46, 120), (-66, 176), (0, 214), (64, 170), (44, 120), (38, 90)]); b.boya(p, kar(T1, T2, .5), h=6, kab=36, doku=None, yum=True); b.sis(egri([(-50, 84), (0, 104), (46, 96), (46, 124), (6, 142), (-42, 128)]), kar(T0, T1, .3), .8, 9)
    g = egri([(-60, 158, 's'), (-112, 190), (-158, 236), (-156, 330), (-132, 440), (-96, 596, 's'), (0, 612), (96, 596, 's'), (134, 440), (152, 330), (148, 234), (104, 186), (56, 152, 's'), (0, 216)]); b.boya(g, col, h=10, kab=70, doku='kumas', aci=1.4, ol=.8); b.save(); b.kirp(g); b.sis(egri([(-190, 200), (-120, 240), (-96, 440), (-60, 640), (-220, 640)]), (30, 10, 24), .42, 20); b.sis(egri([(60, 230), (150, 250), (120, 400), (70, 360)]), (255, 250, 236), .45, 18); b.restore()
    for q in ([(-120, 236), (-60, 400), (-22, 590)], [(110, 236), (62, 400), (24, 590)], [(-72, 214), (-34, 400), (-6, 596)], [(64, 210), (34, 400), (8, 596)]): kivrim(b, q, 10, col, g, 3, a=.45)
    q = egri([(-66, 146), (-30, 176), (0, 184), (34, 174), (60, 140), (74, 172), (36, 214), (0, 226), (-34, 216), (-78, 178)]); b.boya(q, yaka, h=5, kab=12, doku='duz'); b.altin(q, 1.8, .7); [b.altin(daire(1, 250+52*i, 6), dolu=True, h=4) for i in range(6)]
    if sal: k = egri([(-74, 156), (-150, 196), (-196, 262), (-214, 420), (-150, 560), (-60, 520), (10, 452), (74, 530), (150, 540), (200, 400), (182, 254), (138, 194), (68, 150), (110, 260), (60, 380), (8, 430), (-52, 380), (-112, 260)]); b.boya(k, sal, h=9, kab=34, doku='kumas', aci=.8); [kivrim(b, q, 12, sal, k, 3, a=.6) for q in ([(-110, 190), (-160, 330), (-110, 520)], [(110, 190), (150, 330), (110, 500)])]; b.altin(k, 2., .7); [b.altin(ince([(-206+22*i, 470+10*(i % 3)), (-212+22*i, 548+12*(i % 2))], 2.6), a=.7, dolu=True) for i in range(5)]
def _sirt(b, col, sal, K):
    """Arkadan: topuz, ense, sırtta üçgen şal."""
    T0, T1, T2, T3 = K['ten']; S0, S1, S2, S3 = K['sac']; b.boya(egri([(-38, 60), (-42, 130), (-60, 180), (0, 200), (60, 180), (42, 130), (38, 60)]), kar(T1, T2, .5), h=6, kab=30, doku=None); g = egri([(-60, 164, 's'), (-112, 190), (-158, 236), (-156, 330), (-132, 440), (-96, 596, 's'), (0, 612), (96, 596, 's'), (134, 440), (152, 330), (148, 234), (104, 186), (56, 164, 's')]); b.boya(g, col, h=10, kab=70, doku='kumas', aci=1.4, ol=.8)
    p = egri([(-52, 110), (-84, 40), (-92, -40), (-70, -116), (0, -156), (70, -116), (92, -40), (84, 40), (52, 110), (0, 124)]); b.boya(p, S1, h=12, kab=50, doku=None, ton=('r', -20, -90, 150, S2)); [fir(b, ince([(q*88, -20-30*abs(q)), (q*60, -96), (q*14, 20)], 3.4), S3 if i % 3 == 0 else S0, .6) for i, q in enumerate(np.linspace(-1, 1, 23))]; q = daire(0, 22, 54, 48); b.boya(q, S1, h=12, kab=30, doku=None, ton=('r', -14, 4, 70, S2)); [b.cizgi(egri([(54*k*math.cos(w), 22+48*k*math.sin(w)) for w in np.linspace(0, 5.5, 14)], False), S0, 2.6, .7) for k in (.85, .6, .34)]; b.altin(egri([(-56, 6), (0, -30), (56, 6)], False), 5, 1.)
    if sal: k = egri([(-70, 156), (-150, 196), (-206, 270), (-190, 400), (-100, 540), (0, 668), (100, 540), (190, 400), (200, 262), (146, 194), (66, 150), (0, 176)]); b.boya(k, sal, h=9, kab=34, doku='kumas', aci=.8); [kivrim(b, w, 14, sal, k, 3, a=.6) for w in ([(-100, 190), (-80, 380), (-10, 600)], [(100, 190), (80, 380), (10, 600)], [(-160, 240), (-140, 360), (-80, 490)], [(160, 240), (140, 360), (80, 490)])]; b.altin(k, 2.4, .8); [b.altin(ince([(X, 668-abs(X)*1.30), (X, 726-abs(X)*1.30)], 3), a=.8, dolu=True) for X in range(-150, 151, 20)]
def _etek(b, col, otur):
    if otur: p = egri([(-96, 588, 's'), (-220, 640), (-430, 780), (-640, 930, 's'), (-500, 962), (-160, 976), (260, 978), (640, 962), (820, 930, 's'), (690, 800), (420, 664), (96, 588, 's'), (0, 606)]); F = [([(-60, 610), (-240, 760), (-470, 950)], 34), ([(-20, 612), (-90, 780), (-190, 970)], 30), ([(20, 612), (90, 780), (120, 974)], 32), ([(50, 610), (260, 740), (420, 968)], 36), ([(80, 604), (430, 720), (680, 946)], 34)]; H = [(-600, 922), (-200, 950), (240, 950), (640, 934), (770, 916)]
    else: p = egri([(-96, 588, 's'), (-190, 740), (-316, 1160), (-420, 1800, 's'), (-240, 1850), (0, 1866), (240, 1850), (430, 1800, 's'), (322, 1160), (194, 740), (96, 588, 's'), (0, 606)]); F = [([(-70, 620), (-200, 1100), (-300, 1830)], 36), ([(-30, 620), (-90, 1100), (-140, 1850)], 34), ([(6, 620), (20, 1100), (20, 1860)], 32), ([(40, 620), (120, 1100), (180, 1850)], 34), ([(76, 620), (220, 1100), (320, 1830)], 34)]; H = [(-405, 1720), (-200, 1770), (0, 1786), (200, 1770), (412, 1720)]
    b.boya(p, col, h=12, kab=120, doku='kumas', aci=1.4, ol=.8); [kivrim(b, q, w, col, p, 3, a=.6, sol=1 if i < 2 else -1) for i, (q, w) in enumerate(F)]; b.altin(egri(H, False), 3., .8); Q = ornek(H, 15); [b.altin(yaprak(x, y, -math.pi/2+k*.8, 34, 9), dolu=True, h=2, a=.75) for x, y in Q for k in (-1, 0, 1)]; b.boya(egri([(-98, 578), (0, 600), (98, 578), (100, 610), (0, 634), (-100, 610)]), LAZUR, h=5, kab=10, doku='kumas')
def kadin(b, x, y, s=1., yon=1, k='hanim', col=KREM, sal=None, otur=False, arka=False, kol1=((-190, 500), (-60, 640)), kol2=((190, 500), (70, 640)), el1='gevsek', el2='gevsek', ifade=None, basa=0., egil=0., sala=0., once=None, tut=None, yaka=SUT):
    """(x,y) yerde. otur: otların üstünde yayılmış etek. sala: eteğin salınışı. tut(b): ellerin altında kalan şey."""
    b.save(); b.tasi(x, y); b.olc(s*OLC*yon, s*OLC); b.tasi(0, -960 if otur else -1857); ten = KISI[k]['ten']; b.save(); m = skia.Matrix(); m.setSkew(-sala, 0, 0, 600); b.ekle(m); onbp(b, ('etek', col, otur), lambda l: _etek(l, col, otur), -700, 560, 860, 1000 if otur else 1890); b.restore(); b.save(); b.tasi(0, 600); b.don(egil); b.tasi(0, -600)
    if kol2: kol(b, [(120, 290), kol2[0], kol2[1]], 104, 66, kar(col, (40, 14, 30), .22), el2, .84, ten=ten, tohum=5)
    if once: once(b)
    onbp(b, ('korse', col, sal, yaka, ten, arka, k if arka else ''), lambda l: _sirt(l, col, sal, KISI[k]) if arka else _korse(l, col, sal, yaka, ten), -260, -260 if arka else 40, 260, 700)
    if not arka: bas_(b, 4, 4, 1., 1, basa, k, **(ifade or {}))
    if tut: tut(b)
    if kol1: kol(b, [(-128, 292), kol1[0], kol1[1]], 108, 68, col, el1, .84, ten=ten, tohum=4)
    b.restore(); b.restore()
def ari(b, x, y, s=1., t=0., a=0., iz=None):
    """Altın arı. iz: geçtiği noktalar (altın iplik gibi kalan yol)."""
    if iz is not None and len(iz) > 3: n = len(iz); [b.altin(ince([iz[i], iz[min(n-1, i+1)]], 3.*(i/n)*s**.5, 4), a=.75*(i/n)**1.5, dolu=True, h=.2) for i in range(0, n-1, 2)]
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); v = .5+.5*math.sin(t*90); [b.sis(yaprak(-6, -18, -math.pi/2+k*.62+.16*v*k, 62, 21), (255, 250, 232), .60, 1.6) for k in (-1, .55)]; [b.altin(ince([(-6, -18), (-6+k*18, -46), (-6+k*31, -72)], 1.6), a=.9) for k in (-1, .6)]
    p = egri([(-52, 2), (-34, -20), (0, -23), (28, -16), (40, 0), (28, 16), (0, 22), (-34, 18)]); b.altin(p, dolu=True, h=10); b.isik(p, (255, 190, 70), .35, 4); [b.boya(egri([(q-6, -21+abs(q+8)*.18), (q+3, -21+abs(q+8)*.18), (q+4, 0), (q+2, 20-abs(q+8)*.18), (q-7, 20-abs(q+8)*.18), (q-4, 0)]), rgb('1c120e'), h=2, kab=3, doku=None) for q in (-36, -18, 1)]; b.boya(daire(42, -2, 14, 13), rgb('3a2414'), h=6, kab=9, doku=None); fir(b, daire(47, -6, 4, 5), (255, 236, 180)); [b.cizgi(egri([(50, -10), (62, -22), (72, -20-6*k)], False), rgb('3a2414'), 2.2) for k in (0, 1)]; b.restore()
def mektup(b, x, y, s=1., a=0., muh=True, ic=False):
    """Katlanmış aşk mektubu, küçük kırmızı mühürlü."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); p = dik(-92, -58, 92, 58, 3); b.sis(dik(-88, -48, 100, 70), (20, 10, 10), .45, 8); b.boya(p, rgb('fbf0dc'), h=3, kab=10, doku='duz'); [b.cizgi(yol(q), rgb('b59a78'), 2., .8) for q in ([(-92, -58), (0, 14), (92, -58)], [(-92, 58), (-22, -4)], [(92, 58), (22, -4)])]; b.altin(p, 1.6, .6)
    if muh: q = egri([(math.cos(i*.785)*(19+2*math.sin(i*5)), 10+math.sin(i*.785)*(18+2*math.cos(i*3))) for i in range(8)]); b.boya(q, NAR, h=8, kab=9, doku=None); b.boya(daire(0, 10, 10), kar(NAR, (255, 200, 180), .2), h=-3, kab=5, doku=None)
    b.restore()
def demetc(b, x, y, s=1., a=0., t=0., u=1., mek=0., n=15, bas_n=0, kurdele=1.):
    """Kır çiçeği demeti; (x,y) tutulan yer. u: kaçı toplandı (0-1), mek: mektubun girişi (1 içeride)."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); O = [(i*7 % n) for i in range(n)]
    def c(j): i = O[j]; w = -.74+1.48*i/(n-1); v = sm(u*n-j, 0, 1.4); b.save(); b.don(w); cicek(b, 0, 30, (.98+.2*math.sin(i*2.3)-.22*(j/n))*1.12, 6*i+(0, 3, 1, 4, 2, 5)[j % 6], v, t); b.restore()
    if u > .02: b.boya(topla([kalem([(0, 20), (-math.sin(w)*30, 80), (-math.sin(w)*62, 146-abs(w)*20)], 5.5, 4) for w in np.linspace(-.8, .8, max(2, int(8*u)))]), rgb('4c7a34'), h=2, kab=4, doku=None)
    for j in range(int(n*.55)): c(j)
    if mek > 0: b.save(); b.kirp(dik(-400, -500, 400, 10 if bas_n < 2 or mek > .5 else 200)); mektup(b, lerp(-206 if bas_n == 2 else -200, 4, mek), lerp(-250 if bas_n == 0 else -200, -112, mek) if bas_n < 2 else lerp(20, -112, sm(mek, 0, .75))-120*math.sin(math.pi*min(1, mek*1.1)), .80, lerp(.05, 1.32, sm(mek, .3, 1))); b.restore()
    for j in range(int(n*.55), n): c(j)
    if kurdele: q = egri([(-20, 14), (0, 20), (20, 14), (22, 34), (0, 42), (-22, 34)]); b.boya(q, NAR, h=5, kab=8, doku=None)
    b.restore()
def semaver(b, x, y, s=1.):
    """Pirinç semaver, tepesinde çaydanlık; (x,y) taban ortası."""
    b.save(); b.tasi(x, y); b.olc(s); T = lambda *P: egri(P); G = [T((-44, 0, 's'), (-40, -12), (-16, -20), (16, -20), (40, -12), (44, 0, 's')), T((-14, -16), (-10, -34), (10, -34), (14, -16)), T((-24, -30), (-54, -66), (-60, -116), (-44, -150, 's'), (44, -150, 's'), (60, -116), (54, -66), (24, -30)), dik(-50, -162, 50, -146, 5), T((-26, -160), (-20, -184), (20, -184), (26, -160))]
    [b.altin(ince([(k*56, -128), (k*92, -140), (k*94, -104), (k*60, -92)], 9), dolu=True, h=5) for k in (-1, 1)]; [b.altin(p, dolu=True, h=12) for p in G]; b.sis(T((-56, -120), (-48, -60), (-22, -32), (-10, -32), (-34, -70), (-40, -140)), rgb('5a2c0c'), .6, 7); [b.cizgi(p, rgb('5a3410'), 2.2, .85) for p in G]; b.altin(kalem([(-2, -56), (-4, -44), (-2, -28)], 12, 8), dolu=True, h=6); b.altin(kalem([(-14, -66), (10, -66)], 7, 7), dolu=True, h=4); b.cizgi(daire(0, -104, 22, 18), rgb('5a3410'), 2, .7)
    p = T((-28, -186), (-38, -206), (-24, -228), (24, -228), (38, -206), (28, -186)); b.boya(p, (252, 248, 242), h=9, kab=18, doku=None, ton=(-30, 0, 34, 0, rgb('d8b8b0'))); b.boya(kalem([(30, -204), (52, -212), (60, -230)], 10, 6), (252, 248, 242), h=4, kab=5, doku=None); b.cizgi(egri([(-34, -218), (-56, -214), (-52, -194), (-32, -194)], False), (240, 230, 224), 5); b.boya(daire(0, -230, 7), NAR, h=4, kab=4, doku=None); [b.boya(daire(q, -206, 5), LAZUR, doku=None) for q in (-14, 0, 14)]; b.altin(p, 1.6); b.restore()
def serce(b, x, y, s=1., yon=1, t=0., tohum=1, golge=1):
    """Serçe: seker, başını çevirir."""
    c = (t*.8+tohum*.3) % 1.; zp = -16*math.sin(math.pi*min(1, c*5)) if c < .2 else 0; dn = 1 if int(t*.8*1.0+tohum) % 3 else -1; b.sis(daire(x, y+2, 34*s, 6*s), (30, 20, 50), .4, 5) if golge else None; b.save(); b.tasi(x, y+zp*s); b.olc(s*yon, s); [b.cizgi(yol([(q, -18), (q+3, 0), (q+13, 1)]), rgb('8a5236'), 3.4) for q in (-6, 8)]
    b.boya(egri([(-34, -46), (-84, -34), (-92, -24), (-82, -20), (-30, -28)]), rgb('4a3020'), h=3, kab=6, doku=None); p = egri([(-42, -42), (-24, -66), (8, -74), (34, -58), (38, -34), (20, -16), (-10, -12), (-34, -24)]); b.boya(p, rgb('c9b8a6'), h=8, kab=18, doku='duz'); w = egri([(-48, -34), (-30, -62), (2, -64), (14, -48), (-4, -30), (-34, -26)]); b.boya(w, rgb('8a5230'), h=6, kab=12, doku=None); [b.cizgi(egri([(-40+6*i, -34+2*i), (-18+6*i, -44+2*i), (4+3*i, -52+5*i)], False), rgb('2f1c12'), 2.6) for i in range(3)]; b.altin(egri([(-44, -38), (-28, -62), (4, -64)], False), 1.6, .8)
    b.save(); b.tasi(26, -76); b.olc(dn, 1); b.boya(daire(0, 0, 22, 20), rgb('d8cabb'), h=7, kab=12, doku=None); b.boya(egri([(-22, -2), (-18, -20), (2, -23), (18, -12), (6, -8), (-8, -2)]), rgb('7a4a32'), h=4, kab=8, doku=None); b.boya(egri([(6, 6), (18, 4), (14, 18), (2, 18)]), rgb('241814'), doku=None, h=1, kab=3); b.boya(egri([(18, -5, 's'), (33, 1, 's'), (18, 6, 's')]), rgb('3a2c26'), h=2, kab=3, doku=None); fir(b, daire(8, -4, 4), (14, 8, 8)); fir(b, daire(9.4, -5.4, 1.4), (255, 255, 255)); b.restore(); b.restore()
# ---- yaz bitkileri
def bulut(b, x, y, s=1., tohum=1, a=1., renk_=(255, 253, 247), golge=rgb('f3b9a4')):
    """Minyatür bulutu: ayrı ayrı gölgelenen kıvrımlar, altın kenar."""
    r = rg(tohum, 77); b.save(); b.tasi(x, y); b.olc(s); L = []
    for sira, (n, y0, g, R0) in enumerate(((4, -104, 150, 62), (6, -58, 225, 58), (7, -16, 285, 44))):
        for i in range(n): u = (i+.5)/n*2-1; L.append((u*g+r.uniform(-12, 12), y0+26*u*u*(1.5-sira*.6)+r.uniform(-6, 6), R0*(1.16-.42*u*u)+r.uniform(-4, 4), sira))
    b.kat(a) if a < .99 else b.save(); al = skia.Op(egri([(-330, 4), (-250, -40), (0, -60), (250, -40), (330, 4), (200, 18), (0, 22), (-200, 18)]), skia.Path(), skia.PathOp.kUnion_PathOp); b.boya(al, kar(renk_, golge, .7), doku=None, h=4, kab=20)
    for cx, cy, R, sira in L: p = daire(cx, cy, R, R*.86); b.boya(p, kar(renk_, golge, .50+.12*sira), h=7, kab=R*.8, doku=None, ton=('r', cx-R*.25, cy-R*.45, R*1.45, renk_)); b.altin(egri([(cx+R*.985*math.cos(w), cy+R*.845*math.sin(w)) for w in np.linspace(3.3, 6.0, 8)], False), 2.2, .8); (b.altin(egri([(cx+R*k*math.cos(w)+R*.12, cy+R*.86*k*math.sin(w)+R*.1) for w, k in zip(np.linspace(3.5, 7.6, 9), np.linspace(.62, .30, 9))], False), 1.5, .55) if sira < 2 or r.random() < .5 else None)
    b.restore(); b.restore()
def ihlamur(b, x, y, s=1., tohum=1, renk_=rgb('4f8a3c')):
    """Yaz ağacı: yaprak yığınları, altın yaprak uçları."""
    r = rg(tohum, 91); b.save(); b.tasi(x, y); b.olc(s); b.sis(daire(60, 0, 300, 26), rgb('28441c'), .55, 16); b.boya(kalem([(0, 10), (-14, -160), (6, -330), (-10, -470)], 74, 40), rgb('5c3a28'), h=10, kab=26, doku='tem', aci=1.5, ton=(-40, 0, 40, 0, rgb('9a6a48'))); [b.boya(kalem([(0, -290), (k*90, -390), (k*170, -470)], 30, 14), rgb('5c3a28'), h=6, kab=10, doku='tem', aci=1.) for k in (-1, 1)]
    Y = [(-190, -470, 120), (190, -480, 126), (-90, -560, 140), (100, -590, 146), (-230, -590, 110), (240, -610, 112), (0, -700, 140), (-140, -700, 116), (150, -720, 112), (0, -500, 120), (10, -810, 96)]
    for i, (cx, cy, R) in enumerate(Y):
        c = kar(renk_, rgb('24482a') if i < 2 else rgb('a8c04c'), .30 if i < 2 else .06*i*.7); n = 11; p = egri([(cx+R*(1+.10*(j % 2)+r.uniform(-.04, .04))*math.cos(2*math.pi*j/n), cy+R*.86*(1+.10*(j % 2)+r.uniform(-.04, .04))*math.sin(2*math.pi*j/n)) for j in range(n)]); b.sis(egri([(cx-R, cy+R*.3), (cx, cy+R*1.05), (cx+R, cy+R*.3), (cx, cy+R*.5)]), rgb('16301a'), .55, 16); b.boya(p, c, h=12, kab=50, doku='tem', aci=.8, ton=('r', cx-R*.3, cy-R*.4, R*1.3, kar(c, rgb('e6d868'), .5))); K = []; A = []
        for j in range(54): w, q = r.uniform(0, 6.28), R*math.sqrt(r.uniform(.05, .92)); X, Yy = cx+q*math.cos(w), cy+.86*q*math.sin(w); (A if (j % 3 == 0) else K).append(yaprak(X, Yy, w*.4+r.uniform(-.6, .6)-1.2, 21, 6.5))
        b.boya(topla(K), kar(c, rgb('e8e08a'), .35), h=2, kab=4, doku=None, a=.8); b.altin(topla(A), dolu=True, a=.75, h=1.5)
    b.restore()
def kayin(b, x, y, boy, tohum=1, kal=34):
    """Ak kabuklu kayın gövdesi."""
    r = rg(tohum, 93); Q = [(x, y+10), (x+r.uniform(-12, 12), y-boy*.5), (x+r.uniform(-20, 20), y-boy)]; p = kalem(Q, kal, kal*.6); b.boya(p, rgb('f6efe4'), h=7, kab=kal*.4, doku='duz', ton=(x-kal*.5, 0, x+kal*.5, 0, rgb('c0aab0'))); b.save(); b.kirp(p); [b.boya(egri([(x-kal, y-boy*u), (x-kal+r.uniform(18, 44), y-boy*u-4), (x-kal, y-boy*u-9)]), rgb('2e2228'), doku=None) if r.random() < .5 else b.boya(egri([(x+kal, y-boy*u), (x+kal-r.uniform(18, 44), y-boy*u-4), (x+kal, y-boy*u-9)]), rgb('2e2228'), doku=None) for u in np.arange(.04, 1, .055)]; b.restore(); b.altin(egri([(q[0]-kal*.42, q[1]) for q in Q], False), 1.6, .6)
def otluk(b, x0, x1, y, tohum=1, n=60, boy=(40, 110), renk_=rgb('5b9440'), cic=0, s=1.):
    """Ön ot sırası; dipte koyu, uçta sarı; cic: çiçek sayısı."""
    r = rg(tohum, 95); G, K, A = [], [], []
    for i in range(n): x = lerp(x0, x1, (i+r.random())/n); h = r.uniform(*boy); k = r.uniform(-.35, .35)*h; q = ince([(x, y+14), (x+k*.3, y-h*.55), (x+k, y-h)], r.uniform(9, 14)*s); [G, K, A][0 if i % 3 == 0 else 1 if i % 3 == 1 else 0].append(q); (A.append(ince([(x+3, y), (x+k*.3+3, y-h*.5), (x+k+1, y-h*.94)], 1.8*s)) if i % 4 == 0 else None)
    b.boya(topla(G), kar(renk_, rgb('24482a'), .35), h=2, kab=5, doku=None); b.boya(topla(K), kar(renk_, rgb('cfd35a'), .32), h=2, kab=5, doku=None); b.altin(topla(A), dolu=True, a=.7, h=.4)
    for i in range(cic): cicek(b, lerp(x0, x1, (i+.5+r.uniform(-.35, .35))/cic), y+12, s*r.uniform(.55, .85), int(r.integers(1000)))
__all__ = [n for n in globals() if not n.startswith('__')]
