"""D: Hâşâ. Kış; renk çekilmiş, çoğu mürekkep. Bu kez öpülen el onunki. Sonra bir baba, boş bir kâğıt."""
from ortak import *
from s_b import golge_c, tepeler, KISI, GIY
from golge import birles, golge_b
KA = (rgb('dfe3e4'), rgb('c6cdd2'), rgb('a7b0b8'), rgb('8b939c'))
def kis_zemin(b, x1=3000):
    d = dik(-400, -200, x1, 800); b.boya(d, rgb('8f9aa6'), ton=(0, 0, 0, 640, rgb('d9dad4'))); dag(b, 101, 420, 130, rgb('aab3bb'), rgb('e3e5e3'), 1400, 2.6, x0=-400, x1=x1); dag(b, 102, 540, 130, rgb('b9c0c4'), rgb('ebebe6'), 1400, 2.4, x0=-400, x1=x1); dag(b, 103, 690, 90, rgb('cfd4d5'), rgb('f0efe8'), 1400, 1.4, x0=-400, x1=x1); r = rg(104)
    for x in r.uniform(-300, x1, 26): kuru(b, float(x), float(r.uniform(660, 760)), float(r.uniform(.5, 1.)), int(x) % 97)
def kuru(b, x, y, s, tohum=1):
    """Yapraksız ağaç: birkaç kuru dal."""
    r = rg(tohum, 12); b.save(); b.tasi(x, y); b.olc(s); U = lambda p, q: float(r.uniform(p, q)); eg = U(-26, 26); G_ = [(0., 12.), (eg*.3+U(-7, 7), -44.), (eg, -92.-U(0, 26))]; b.hat(firca(G_, 15, uc=(1, .42)), MUREKKEP, .85); Q = ornek(G_, 20)
    def dal(p, a, l, w, d):
        e = (p[0]+l*math.sin(a), p[1]-l*math.cos(a)); m = ((p[0]+e[0])/2+l*U(-.13, .13), (p[1]+e[1])/2-l*U(0, .10)); b.hat(firca([p, m, e], w, uc=(.95, .25 if d else .05)), MUREKKEP, .82)
        if d: [dal(e if j == 0 else (m[0]*.4+e[0]*.6, m[1]*.4+e[1]*.6), a+(U(-.75, -.2) if (j+d) % 2 else U(.15, .8)), l*U(.48, .82), w*.58, d-1) for j in range(2+(r.random() < .35))]
    y0 = int(U(8, 11)); [dal(tuple(float(v) for v in Q[k_]), a_, U(38, 66)*(1.05-.02*(k_-8)), 7.5-.16*(k_-8), 2) for k_, a_ in ((y0, U(.55, 1.05)*(1 if eg < 0 else -1)), (y0+4, U(.4, .95)*(-1 if eg < 0 else 1)), (19, eg*.012+U(-.3, .3)), (17, U(-.75, .75)))]
    b.restore()
# ---- bir kış önce: Rüstem ordunun başında
KS = s0('D07')-3.4
def _kis(b): kis_zemin(b); q = egri([(-400, 1500, 's'), (-400, 800), (600, 770), (1500, 800), (3000, 780), (3000, 1500, 's')]); b.boya(q, rgb('e6e6df'), ton=(0, 780, 0, 1080, rgb('cfd3d2'))); b.kontur(q, 4, en=120)
def kis(t, S):
    a = KS; b = Tuval(S); k = (t-a+1)*34; b.save(); kamera(b, 960, 540, 1.02+.05*ln(t, a-1, a+5)); b.save(); b.tasi(-k*.5, 0); levha(b, 'kis', _kis, 2600, 1280, -80, -100); b.restore()
    for sr, (y, s, n) in enumerate(((800, .62, 30), (860, .80, 26), (936, 1.05, 20))):
        for i in range(n): x = W+260-i*(W+700)/n-60*sr+.5*((i*37) % 23); i_ = i*3+sr*7; x += 22*math.sin(i_*1.9); (minik(b, x, y+7*math.sin(i*2.1)-abs(4*math.sin(t*5+i)), s, None, t*5+i, i_ % 4 != 0, tohum=i_) if sr < 2 or abs(x-1180) > 215 else None)
    atli(b, 1180, 1036, .98, 1, t*6, 'rus', KULRENGI, rgb('4a443e'), t=t, ortu=LACIVERT, yuz=dict(bak=(.4, .1), cat=.25, goz=goz_kirp(t, 5)), bas=.1+.05*math.sin(t*3)); kar_yag(b, t, 120, 1); adi(b, 'Rüstem Paşa', 1130, 330, t, a+.7, 2.3, boy=80); b.restore(); return b, dict(isik=1200, doy=.42)
def kurk(b, x, y, s):
    """Omuzlara atılmış kürk."""
    b.save(); b.tasi(x, y); b.olc(s); p = egri([(-64, 150), (-180, 196), (-262, 300), (-290, 470), (-286, 620), (-150, 640), (-120, 420), (-60, 260), (4, 236), (64, 260), (110, 420), (130, 640), (270, 620), (262, 440), (226, 290), (160, 196), (66, 150), (4, 190)]); b.boya(p, rgb('7a5a40')); b.save(); b.kirp(p); r = rg(3)
    for i in range(210): u, v = float(r.uniform(-290, 270)), float(r.uniform(150, 640)); b.hat(firca([(u, v), (u+float(r.uniform(-8, 8)), v+26)], 4.5, uc=(.8, .05)), rgb('3c2a1e') if i % 3 else rgb('b08a64'), .6)
    b.restore(); b.kontur(p, 5, en=110); b.restore()
def _hasta(b):
    b.boya(tum(), rgb('8d6a72')); d = dik(-100, -100, W+100, H+100); b.desen(d, karanfil(rgb('b98a7a'), rgb('7f8a7a')), 20, 0, 1.9); b.yika(d, MUREKKEP, .25); q = kemer(1160, 1740, 60, 760, .5); b.boya(q, LACIVERT); b.desen(q, bulut(), 0, 0, 1.1); b.kontur(q, 7, en=80); i = kemer(1224, 1676, 136, 750, .5); b.save(); b.kirp(i); b.boya(i, rgb('8f9aa6'), ton=(0, 130, 0, 600, rgb('dcdcd4'))); dag(b, 105, 440, 50, rgb('b9c0c4'), rgb('e9e9e4'), 900, 1.); b.boya(dik(1200, 500, 1700, 900), rgb('7f92a0'), ton=(0, 500, 0, 760, rgb('a9b6bc'))); [kivrim(b, [(1230+50*j, 560+26*(j % 4)), (1260+50*j, 552+26*(j % 4)), (1290+50*j, 560+26*(j % 4))], 3, rgb('4a5a68')) for j in range(9)]; saray(b, 1450, 512, .44, c=rgb('d9d3c4'), cati=rgb('c9d0d4')); b.restore(); b.kontur(i, 6, en=80)
    k = dik(-100, 800, W+100, 842); b.boya(k, HARDAL); b.kontur(k, 5, en=80); h = dik(-100, 842, W+100, H+100); b.boya(h, NAR); b.desen(h, saz(rgb('d9a25a'), LACIVERT), 0, 830, 1.5)
def hasta(t, S):
    a, e = s0('D09'), kel('D09', 'Babası'); b = Tuval(S); b.save(); kamera(b, 900, 540, 1.0+.07*sm(t, a-.5, e+1)); sakla(b, 'hasta', _hasta, 1.1); i = kemer(1224, 1676, 136, 750, .5); b.save(); b.kirp(i); kar_yag(b, t, 70, 4, 60, 4.); b.restore(); ok = math.exp(-((t-kel('D09', 'hasta')-.1)/.16)**2)+math.exp(-((t-kel('D09', 'hasta')-.55)/.16)**2)
    kisi(b, 720, 440+nef(t)*2+9*ok, 1.35, 1, 'babay', dict(bak=(.8, .1), gul=-.2, huz=.3, goz=(1-.7*min(1, ok))*.85*goz_kirp(t, 2)), sag=dict(b=(lerp(120, 60, min(1, ok)), 470), a=-.1), egil=.35+.4*ok, golge=(-50, 26, .5, 26)); kurk(b, 720, 440+(128-150)*1.35+nef(t)*2+9*ok, 1.35); b.restore(); return b, dict(isik=700, doy=.6)
# ---- D02: akan kalabalık
def _kapi(b):
    kis_zemin(b, 2400); q = egri([(-400, 1500, 's'), (-400, 740), (600, 760), (1300, 720), (2400, 740), (2400, 1500, 's')]); b.boya(q, rgb('e6e6df'), ton=(0, 740, 0, 1080, rgb('cfd3d2'))); b.kontur(q, 4, en=120); d = dik(1330, 262, 2200, 806); b.boya(d, rgb('dccfb2')); b.yika(d, SEPYA, .12); sh = dik(1330, 262, 2200, 330); b.yika(sh, MUREKKEP, .42, 12); b.kontur(d, 6, en=90)
    for x in (1342, 1772, 2040): q = dik(x, 262, x+30, 806); b.boya(q, rgb('7a5a3c')); b.kontur(q, 4.4, en=80)                                                                # konağın ahşap dikmeleri
    for y in (262, 360): q = dik(1330, y, 2200, y+24); b.boya(q, rgb('7a5a3c')); b.kontur(q, 4.4, en=80)
    k = dik(1440, 402, 1742, 806); b.boya(k, rgb('6a4a30')); b.kontur(k, 5, en=80); i = dik(1470, 432, 1712, 806); b.boya(i, rgb('3a2a22'), ton=('r', 1590, 760, 420, rgb('8a5a34'))); b.kontur(i, 4.6, en=80); [(b.boya(q, rgb('8f6a42')), [b.kontur(dik(x0+12, y, x1-12, y+104), 3, en=60) for y in (450, 570, 690)], b.kontur(q, 4.6, en=80)) for x0, x1 in ((1470, 1524), (1658, 1712)) for q in (dik(x0, 432, x1, 806),)]
    w = dik(1826, 446, 2010, 650); b.boya(w, rgb('4a3a30')); [b.tel(yol([p_, q_]), rgb('a98a5c'), 5) for j in range(9) for p_, q_ in (((1826+23*j, 446), (1826+23*j, 650)), ((1826, 446+25.5*j), (2010, 446+25.5*j)))]; b.kontur(w, 5, en=70); [(b.boya(q, rgb('c9c4b6')), b.yika(q, SEPYA, .1*j), b.kontur(q, 4.4, en=80)) for j, q in enumerate((dik(1420, 802, 1764, 826), dik(1396, 824, 1788, 850)))]
    c = egri([(1236, 268, 's'), (1262, 232, 's'), (1480, 176), (1800, 150), (2240, 150, 's'), (2240, 268, 's')]); b.boya(c, rgb('a8553a')); b.save(); b.kirp(c); [b.kontur(egri([(x, 270), (x+46, 200), (x+110, 120)], False), 3, en=40) for x in range(1236, 2240, 34)]; b.boya(egri([(1220, 236, 's'), (1480, 168), (1800, 142), (2240, 140, 's'), (2240, 186, 's'), (1800, 190), (1500, 214), (1262, 262, 's')]), rgb('f0eee8')); b.restore(); b.kontur(c, 6, en=80); [kuru(b, x, 770, s, j) for j, (x, s) in enumerate(((160, 1.5), (420, 1.1), (1150, 1.25)))]
def akin(t, S):
    a, e = s0('D02'), s1('D02'); b = Tuval(S); u = ln(t, a-1., e+.3); b.save(); kamera(b, lerp(900, 1040, u), lerp(560, 580, u), lerp(1.0, 1.10, u)); sakla(b, 'kapi', _kapi, 1.1); r = rg(33); n = 120; L = []
    for i in range(n):                                                                     # her biri kapının önünde yerini bulur
        v, w = float(r.uniform(0, 1)), float(r.uniform(0, 1)); yx = lerp(1290-1150*v**1.2, 1400-1150*v**1.2, w)-220*w*(1-v); yy = 800+250*w; g = 1.2*v+float(r.uniform(0, .5)); q = sm(t, a-1.2+g*1.5, a+2.6+g*2.0); L.append((yy, lerp(-240-700*v, yx, q), .62+.62*w, q, i))
    for y in (0,): b.yika(egri([(-500, 1150), (-500, 800), (lerp(-300, 900, u), 790), (lerp(-200, 1300, u), 850), (lerp(-200, 1340, u), 1000), (lerp(-300, 1000, u), 1180)]), MUREKKEP, .26, 46)
    kisi(b, 1590, 512+nef(t), .47, -1, 'mus', dict(bak=(.7, .2), goz=goz_kirp(t, 4)), sag=dict(b=(lerp(60, 170, sm(t, kel('D02', 'elini')-.3, kel('D02', 'elini')+.5)), lerp(520, 380, sm(t, kel('D02', 'elini')-.3, kel('D02', 'elini')+.5))), a=.05, p='uzat'), alt='ayak', golge=(10, 6, .4, 12)) if 1 else None
    for y, x, s, q, i in sorted(L): minik(b, x, y, s, None, t*7+i if q < .98 else 0, i % 3 != 0, tohum=i*5)
    kar_yag(b, t, 90, 2); b.restore(); return b, dict(isik=1500, doy=.30)
# ---- D03: öpülen el onunki. C03'ün aynası
def _avlu2(b): d = dik(-100, -100, W+100, H+100); b.boya(d, rgb('a9b2b8')); b.desen(d, altigen(rgb('9aa6ae'), rgb('c9cfcf'), rgb('7a5a54')), 20, 0, 2.); b.yika(d, MUREKKEP, .22); [(b.boya(dik(x, -100, x+34, H+100), rgb('8f8672')), b.kontur(dik(x, -100, x+34, H+100), 4.5, en=90)) for x in (250, 930, 1610)]; q = dik(-100, 900, W+100, H+100); b.boya(q, rgb('5d6472')); b.kontur(dik(-100, 896, W+100, 920), 5, en=80)
def elleri(t, S):
    """Biri öpmüş, eğile eğile geri çekilir; arkasından öbürü gelir, eğilir."""
    a, e = s0('D03')-.9, s1('D03'); b = Tuval(S); b.save(); kamera(b, 930, 560, 1.04+.06*sm(t, a, e+1)); sakla(b, 'avlu2', _avlu2, 1.2); [minik(b, 60+150*i, 900+12*(i % 2)+3*math.sin(t*1.6+i*2), 3.1, kar(MINIK[(i*5+1) % 6], rgb('9aa4ab'), .42), 0, i % 2 == 0, tohum=i*4+1) for i in range(6)]
    f = lambda X, Y: (-(X-1150)/1.28, (Y-400)/1.28-128+150); hx, hy = 806, 646+6*math.sin(t*1.7); o1 = 1-sm(t, a+.45, a+1.0); g1 = sm(t, a+.85, a+1.9); y1 = sal(t, a+.85, a+1.9); g2 = sm(t, a+.95, a+2.05); y2 = sal(t, a+.95, a+2.05); o2 = sm(t, a+1.95, a+2.75); el_ = lambda x, y, s, u: dict(b=(lerp(90, (hx-44-x)/s, u), lerp(500, (hy+46-y)/s+22, u)), a=lerp(.1, -.42, u), p='ver' if u > .4 else 'dur')
    x, y, s_ = lerp(660, 215, g1), lerp(lerp(470, 520, o1), 430, g1)-7*abs(math.sin(t*8.5))*y1, lerp(1.2, .96, g1); asker_(b, x, y, s_, 1, rgb('5d6b7a'), 41, yuz=dict(goz=lerp(.9, .12, o1), gul=.12), bak=(.7, lerp(.35, .8, o1)), egil=lerp(.62, 1.7, o1)-.35*g1+.08*math.sin(t*8.5)*y1, alt='ayak', golge=(-30, 26, .42, 24), sag=el_(x, y, s_, sm(o1, .3, .9)))
    x, y = lerp(-330, 656, g2), lerp(472, 520, o2)-9*abs(math.sin(t*8.5+1))*y2; asker_(b, x, y, 1.2, 1, rgb('7c5a44'), 42, yuz=dict(goz=lerp(1, .15, o2), gul=.1), bak=(.7, lerp(.2, .8, o2)), egil=lerp(.2, 1.7, o2)+.10*math.sin(t*8.5+1)*y2, alt='ayak', golge=(-30, 26, .42, 24), sag=el_(x, y, 1.2, sm(t, a+1.8, a+2.2)))
    kisi(b, 1150, 400+nef(t, 1), 1.28, -1, 'mus', dict(bak=(lerp(.5, .6, 1), lerp(.8, -.1, sm(t, kel('D03', "Mustafa'ydı")-.3, e+.4))), goz=goz_kirp(t, 2), gul=.05, huz=.4), egil=.3, sol=dict(b=f(hx, hy), a=-.02, p='uzat'), sag=dict(b=(90, 500), a=.1), alt='ayak', golge=(36, 26, .42, 24)); kar_yag(b, t, 60, 5, 70, 6.); b.restore(); return b, dict(isik=700, doy=.34)
# ---- D04: birer altın
def _tas(b): b.boya(tum(), rgb('8a919a')); d = dik(-100, -100, W+100, H+100); b.yika(d, MUREKKEP, .35, 0); r = rg(5); [b.tel(egri([(x, y, 's'), (x+176, y-5, 's'), (x+180, y+92, 's'), (x-3, y+96, 's')]), MUREKKEP, 4, .4) for y in range(-60, 1200, 104) for x in range(-100+(y//104 % 2)*90, 2050, 184)]
def kazan(b, x, y, s, t):
    """Bakır kazan, üç taş üstünde; altında köz."""
    b.save(); b.tasi(x, y); b.olc(s); b.yika(daire(0, 40, 330, 40), SEPYA, .6, 14); isik_(b, 0, 10, 260, rgb('ff9a4a'), .5+.06*math.sin(t*9)); [(b.boya(daire(u, 20, 62, 40), rgb('6a6a70')), b.kontur(daire(u, 20, 62, 40), 5)) for u in (-190, 0, 190)]; r = rg(61); [b.hat(firca([(u, 34), (u+8*math.sin(t*6+u), 6-h*.5), (u+14*math.sin(t*5+u), -h)], 18, uc=(.8, .05)), c, .85) for u, h, c in zip(r.uniform(-150, 150, 9), r.uniform(26, 62, 9), [rgb('e8743a'), rgb('f2b04a'), rgb('d9542e')]*3)]
    p = egri([(-280, -300, 's'), (-296, -190), (-250, -60), (-120, -4), (120, -4), (250, -60), (296, -190), (280, -300, 's')]); b.boya(p, rgb('a8623a'), ton=(-290, 0, 290, 0, rgb('d08a54'))); b.yika(egri([(-290, -300), (-296, -190), (-240, -60), (-120, -4), (-170, -120), (-190, -300)]), MUREKKEP, .4, 14); b.kontur(p, 6, en=70); a = daire(0, -300, 286, 66); b.boya(a, rgb('7a4630')); b.kontur(a, 6, en=60); ic = daire(0, -294, 250, 50); b.boya(ic, rgb('e2c48c')); [b.boya(daire(float(u), -294+float(v), 9, 5), rgb('c98a4a')) for u, v in zip(r.uniform(-190, 190, 26), r.uniform(-28, 28, 26))]; b.tel(ic, SEPYA, 3); [b.tel(daire(u, -190, 26, 40), MUREKKEP, 8) for u in (-300, 300)]; b.restore()
def altinlar(t, S):
    """Önce yemek: kazan, kâseler, buhar. Sonra avuca bırakılan tek altın; el üstüne kapanır."""
    a, e = s0('D04'), s1('D04'); k = kel('D04', 'birer')-.25; b = Tuval(S)
    if t < k:
        b.save(); kamera(b, 940, 560, 1.0+.05*sm(t, a-1, k)); sakla(b, 'avlu2', _avlu2, 1.2); [minik(b, 40+170*i, 890+12*(i % 2), 3.0, kar(MINIK[(i*5+1) % 6], rgb('9aa4ab'), .42), 0, i % 3 == 0, tohum=i*4+1) for i in range(12)]; kazan(b, 800, 1128, 1.10, t); buhar(b, 800, 790, t, .9, 360, 5, c=rgb('eef0ee'))
        kisi(b, 1290, 390+nef(t, 1), 1.16, -1, 'mus', dict(bak=(.75, .5), goz=goz_kirp(t, 2), gul=.25), egil=.35, sag=dict(b=(lerp(150, 205, sm(t, a-.2, a+.8)), lerp(470, 410, sm(t, a-.2, a+.8))), a=-.2, p='ver', e=lambda q: kase(q, 128, -6, .62)), alt='ayak', golge=(36, 26, .42, 24))
        for j, (x, y, s_, c, th) in enumerate(((180, 470, 1.02, rgb('5d6b7a'), 41), (455, 410, .96, rgb('7c5a44'), 42))): g = .5+.5*math.sin(t*1.9+j*2.2); asker_(b, x, y+nef(t, j), s_, 1, c, th, bak=(.4, lerp(.9, .3, g)), yuz=dict(huz=.1, gul=.25, goz=lerp(.55, 1, g)*goz_kirp(t, j+5)), egil=.5+.3*(1-g), sag=dict(b=(160, lerp(330, 372, g)), a=-.25, p='ver', e=lambda q: kase(q, 122, -6, .62)), alt='ayak', golge=(-30, 26, .42, 24))
        b.restore(); return b, dict(isik=800, doy=.5)
    b.save(); kamera(b, 820, 520, 1.5); sakla(b, 'avlu2', _avlu2, 1.5); b.restore(); karart(b, .30, rgb('2c3140'), [(900, 600, 1100, .9)]); n = 2; D = (e+.9-k)/n; ck = [rgb('5d6b7a'), rgb('7c5a44')]
    for i in range(n):                                                                     # iki asker, aynı hareket: bırakır, avucunu kapatır
        u = (t-k)/D-i
        if -.15 < u < 1.15 or (i == n-1 and u >= 1):
            ge = sm(u, -.15, .12); gi = sm(u, .88, 1.15) if i < n-1 else 0; x, y = 900-1200*(1-ge)-1300*gi, 690+6*math.sin(t*1.7+i); b.save(); b.tasi(x, y); b.olc(2.5); yen(b, (-460, 210), (-290, 120), (-104, 10), 176, 84, ck[i], None, .95, tohum=4+i, kol_agzi=KUM); el(b, -112, 4, -.02, 1.1, 'ver', 1, kar(KISI['asker']['ten'], rgb('b5805a'), .35*i)); b.restore()
            in_ = sm(u, .10, .34); ka = sm(u, .50, .66); up = sm(u, .84, 1.12) if i < n-1 else 0; X, Y = lerp(2500, 812, in_)+1380*up, lerp(40, 548, in_)-46*sm(u, .36, .48)*(1-ka)+14*ka-460*up; al = u > .36; ds = ln(u, .36, .36+.10/D)**2; tb = k+(i+.36)*D     # ds: altın parmaktan avuca düşer; tb: parmaklar açılır
            if al: cx, cy, rx, ry = lerp(X-9.4, x-128, ds), lerp(Y+75.6, y-30, ds), lerp(45, 40, ds), lerp(45, 20, ds); q = daire(cx, cy, rx, ry); b.yika(daire(x-126, y-20, 44, 16), SEPYA, .5*ds, 6); b.altin(q); b.kontur(q, lerp(6.8, 4, ds)); b.altin(daire(cx, cy, rx*.675, ry*.6), ds, 3); isik_(b, x-128, y-30, 190, a=.55*(1-ka)*ds)
            b.save(); b.tasi(X, Y); b.olc(-2.4, 2.4); b.don(lerp(.34, .10, ka)); yen(b, (-520, -210), (-300, -110), (-100, -6), 176, 86, *mk()[:2], .95, tohum=9, kol_agzi=mk()[2])
            for pz_, ga_ in (('kalem', 1-ln(t, tb+.03, tb+.08)), ('dur', ln(t, tb, tb+.045))):
                if ga_ > 0: b.kat(ga_) if ga_ < 1 else None; el(b, -106, -8, .10, 1.1, pz_, 1, KISI['mus']['ten'], elde=(lambda q: (q.altin(daire(112, 22, 17)), q.kontur(daire(112, 22, 17), 2.6))) if not al else None); b.restore() if ga_ < 1 else None
            b.restore()
    return b, dict(isik=1000, doy=.56)
def clamp_(x): return max(200, min(1700, x))
# ---- D03: öpülecek el bir an geri çekilir, sonra yerine döner
def elcek(t, S):
    a = kel('D03', 'Elini'); q = a+.15; r = s1('D03')+.1; e = s0('D04'); b = Tuval(S); ge = sm(t, q-.25, q+.45)*(1-sm(t, r-.1, r+.55)); op = lerp(.34, .80, sm(t, a-.6, q-.2)); op = lerp(op, .68, ge)+.06*sm(t, r+.35, r+1.05)           # el bir an gerilir, yerinde kalır: söz 'çekmedi' diyor
    b.save(); kamera(b, 980, 560, 1.0+.09*sm(t, a-1, e+.4)); b.save(); b.tasi(-380, -240); b.olc(1.45); sakla(b, 'avlu2', _avlu2, 1.5); b.restore(); karart(b, .34, rgb('2c3140'), [(900, 600, 1050, .9)])
    asker_(b, lerp(430, 640, op), lerp(360, 470, op)+nef(t), 2.02, 1, rgb('5d6b7a'), 44, bak=(.75, lerp(.9, .15, ge)), yuz=dict(goz=lerp(lerp(.85, .10, sm(op, .5, .9)), 1., ge)*goz_kirp(t, 3), gul=.12, huz=.25*ge), egil=lerp(.3, 1.65, op), golge=(-40, 30, .45, 30))
    hx, hy = lerp(430, 640, op)+4+46*ge, lerp(360, 470, op)+264-10*ge+nef(t); yatay_(b, hx, hy, 2.1, -1, *mk(), KISI['mus']['ten'], 'uzat', a=lerp(.10, .17, ge)); kar_yag(b, t, 46, 7, 70, 9.); b.restore(); return b, dict(isik=900, doy=.40)
def yatay_(*a, **k):
    from s_a import yatay
    yatay(*a, **k)
# ---- D06: bir paşaya yazmış
def _masad(b): b.boya(tum(), rgb('55606c')); d = dik(-100, -100, W+100, H+100); b.desen(d, bulut(rgb('7d8894')), 0, 0, 2.); b.yika(d, MUREKKEP, .3)
def tahtk(b, x, y, s):
    from s_a import taht_
    b.save(); b.tasi(x, y+150*s); b.olc(.56*s); b.tasi(0, -880); taht_(b); b.restore()
def babamdan(t, S):
    a, e = s0('D06'), s1('D06'); k = kel('D06', 'ancak'); b = Tuval(S); b.save(); kamera(b, 960, 540, 1.02+.06*sm(t, a-1, e+1)); sakla(b, 'masad', _masad); kagit(b, 940, 600, 1300, 1220, .010, altin_=True); uc = (1480, 330); u = sm(t, kel('D06', 'Taht')-.2, kel('D06', 'Taht')+.8); w = sm(t, k-.1, k+.8); z = sm(t, kel('D06', 'sonra')-.3, e+.1)
    if u > 0: b.kat(u); tahtk(b, 760, 420, .95); b.restore()
    if w > 0: b.kat(w); kisi(b, 760, 330+nef(t)*.3, .36, 1, 'baba', dict(bak=(.3, .2)), sag=dict(b=(40, 500), a=.2), alt='bagdas'); b.restore()
    if z > 0: b.kat(z); kisi(b, 1120, 392, .27, -1, 'musc', dict(bak=(.3, -.5), gul=.2), sag=dict(b=(60, 500), a=.3), alt='ayak'); b.restore()
    uc = yaz_el(b, t, [(p, q, 420 if i else 560, 1450, 700+96*i, 26, 110+i) for i, (p, q) in enumerate(((a-.4, kel('D06', 'bir mektubunda')), (kel('D06', 'bir mektubunda')+.1, kel('D06', 'Taht,')-.1), (kel('D06', 'Taht,')+.1, e+.1)))], .32)
    el_yazan(b, uc[0], uc[1]+3*math.sin(t*17), 1.55, *mk(), KISI['mus']['ten']); b.restore(); return b, dict(isik=lerp(500, 1000, ln(t, a, e)), doy=.62)
# ---- D07: damla, kuş
def damla(t, S):
    a = s0('D07'); k = kel('D07', 'haber'); b = Tuval(S); z = 1.03+.08*sm(t, a-1, k+1.5); b.save(); kamera(b, 860, 560, z); sakla(b, 'masad', _masad); kagit(b, 820, 600, 1240, 1240, -.012, altin_=False, c=rgb('e9dfc8')); uc = (1330, 300)
    uc = yaz_el(b, t, [(a-1.2+.9*i, a-.3+.9*i, 300, 1340, 300+92*i, 26, 130+i) for i in range(3)], .24)
    q = sm(t, k-.1, k+1.9); cx, cy = 430, 600; r = 300*q**1.6
    if t > k-.1: h = ln(t, k-.1, k+.12); b.boya(daire(cx, lerp(490, cy, h), 12, 17), MUREKKEP) if h < 1 else None
    if r > 2: th = np.linspace(0, 2*math.pi, 26)[:-1]; p = egri([(cx+r*(1+.16*math.sin(3*x+1)+.10*math.sin(7*x+2))*math.cos(x), cy+r*.82*(1+.14*math.sin(4*x)+.08*math.sin(9*x))*math.sin(x)) for x in th]); b.yika(p, MUREKKEP, .5, 20); b.boya(p, MUREKKEP); rr = rg(8); [b.hat(firca([(cx+r*.8*math.cos(x), cy+r*.66*math.sin(x)), (cx+r*(1.10+.16*float(rr.random()))*math.cos(x+.05), cy+r*(.92+.14*float(rr.random()))*math.sin(x+.05))], 34, uc=(1, .25)), MUREKKEP) for x in rr.uniform(0, 6.28, 9)]; [b.boya(daire(cx+r*u*math.cos(x), cy+r*.84*u*math.sin(x), q_, q_*.86), MUREKKEP) for x, u, q_ in zip(rr.uniform(0, 6.28, 15), rr.uniform(1.22, 1.62, 15), rr.uniform(3, 11, 15)*min(1, r/160))]
    el_yazan(b, uc[0]+1150*sm(t, k+.05, k+1.3), uc[1]+520*sm(t, k+.05, k+1.3)+3*math.sin(t*17)*(q < .05), 1.6, ZUMRUT, GIY['rus'][1](), HARDAL, KISI['rus']['ten']); b.restore(); return b, dict(isik=900, doy=.5)
def _ist(b): kis_zemin(b, 2800); dz = egri([(1060, 1400, 's'), (1090, 930), (1210, 842), (1400, 794), (1660, 762, 's'), (2900, 760, 's'), (2900, 1400, 's')]); b.boya(dz, rgb('7f92a0'), ton=(0, 760, 0, 1080, rgb('9fadb5'))); kivrim(b, [(1090, 930), (1210, 842), (1400, 794), (1660, 762)], 4, a=.7); saray(b, 2050, 768, 1.1, pencere=rgb('ffe7b0'), c=rgb('d9d3c4'), cati=rgb('b9c2c8')); q = egri([(-400, 1500, 's'), (-400, 860), (500, 820), (1200, 860), (1560, 980), (1620, 1500, 's')]); b.boya(q, rgb('dcdedb')); b.kontur(q, 5, en=80)
def karakus(b, x, y, s, t, a=0.):
    """Mürekkepten kuş: kanat ucu saçaklı fırça."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); k = math.sin(t*8.5); q = .25+.75*k
    def kanat(x0, al, q, ge):
        T = np.array([x0-70, -205*q-10*(1-abs(q))]); R2 = np.array([x0+46, -12]); R1 = np.array([x0-44, -4]); M = np.array([x0+30, -118*q-34*(1-abs(q))]); P = [(*R2, 's'), tuple(M), (*T, 's')]; n = 6
        for i in range(1, n+1): u = i/n; e = T*(1-u)+R1*u+np.array([-64*ge*(1-.5*u), 26*q*u]); ic_ = T*(1-u+.07)+R1*(u-.07)+np.array([-18, 0]); P += [(*ic_, 's'), (*e, 's')] if i < n else [(*R1, 's')]
        b.hat(egri(P), MUREKKEP, al)
    kanat(20, .72, q*.92+.06, 1.); b.hat(egri([(-60, 12), (-20, -18), (44, -22), (74, -14), (92, -16), (128, -2, 's'), (92, 4), (40, 22), (-30, 22), (-70, 16)]), MUREKKEP); b.hat(egri([(-56, 2), (-130, 4, 's'), (-112, 16, 's'), (-138, 26, 's'), (-106, 32, 's'), (-116, 44, 's'), (-50, 20)]), MUREKKEP); kanat(6, 1., q, 1.); b.restore()
def kusyol(t, S):
    a, e = kel('D07', 'Asker'), s0('D08'); b = Tuval(S); u = ln(t, a-.4, e-.3); b.save(); b.tasi(-lerp(0, 700, sm(u)), 0); levha(b, 'ist', _ist, 2760, 1280, -80, -100); b.restore(); kar_yag(b, t, 90, 6, 70, 5., ruz=160); x, y = lerp(200, 1380, u), 470-170*math.sin(u*2.6)+lerp(0, 190, u**3); karakus(b, x, y, lerp(1.9, .32, u**.9), t, lerp(-.25, .35, u)); return b, dict(isik=1500, doy=.34)
# ---- D08-D09: hâşâ
def _has(b): b.boya(tum(), rgb('7c4a46')); d = dik(-100, -100, W+100, H+100); b.desen(d, cintemani(NAR, rgb('b98a5a')), 0, 0, 2.); b.yika(d, MUREKKEP, .45); [b.yika(dik(x, -100, x+70, H+100), MUREKKEP, .3, 20) for x in (160, 760, 1420, 1800)]
def hasa(t, S):
    a, e = s0('D08'), s1('D08'); h = kel('D08', 'Hâşâ'); it = sm(t, h-.1, h+.7); gr = 0.; b = Tuval(S); b.save(); kamera(b, 900, 520, 1.0+.10*sm(t, a-1, e+1)); sakla(b, 'has', _has); kon = abs(math.sin(t*7.5))*(.45+.55*abs(math.sin(t*3.3))) if h+.05 < t < s1('D08')-.15 else 0
    kisi(b, 760, 450+nef(t)*1.8, 1.72, 1, 'babay', dict(bak=(.55, lerp(lerp(.85, -.15, it), .75, gr)), cat=.5*it*(1-gr), huz=.3+.4*gr, gul=-.3, agiz=.30*kon, goz=lerp(.8, 1.05, it)*goz_kirp(t, 2)*(1-.15*gr)), egil=lerp(.6, -.2, it)+.5*gr, golge=(60, 34, .45, 32))
    px, py = lerp(1190, 1560, it), lerp(800, 900, it); kagit(b, px, py, 400, 300, lerp(-.15, .22, it), rgb('e9dfc8'), 5, 1., 130, 9, altin_=False); b.save(); b.tasi(lerp(1010, 1330, it), lerp(860, 890, it)); b.olc(1.72); yen(b, (-330, 130), (-210, 90), (-96, 2), 160, 78, NAR, cintemani(NAR), .95, tohum=7, kol_agzi=rgb('8a7a5c')); el(b, -100, 0, lerp(-.25, -.1, it), 1.05, 'dur' if it > .15 else 'uzat', 1, KISI['babay']['ten']); b.restore(); b.restore(); return b, dict(isik=700, doy=.6)
# ---- D16: aynı minderde baba ile en küçük oğlu
def _cihoda(b):
    b.boya(tum(), rgb('93505a')); d = dik(-100, -100, W+100, H+100); b.desen(d, karanfil(rgb('c08a6a'), rgb('7f8a6a')), 20, 0, 1.9); b.yika(d, MUREKKEP, .22); q = kemer(770, 1210, 40, 700, .5); b.boya(q, rgb('3a3a5a')); b.desen(q, bulut(rgb('6d7596')), 0, 0, 1.); b.kontur(q, 7, en=80); i = kemer(824, 1156, 112, 690, .5); b.save(); b.kirp(i); b.boya(i, rgb('39446a'), ton=(0, 112, 0, 690, rgb('8f9ab4'))); [b.boya(daire(x, y, r_), rgb('f0ead8'), .8) for x, y, r_ in ((880, 220, 2.6), (1000, 180, 3.2), (1090, 260, 2.4), (940, 330, 2.2))]; dag(b, 521, 600, 40, rgb('7f8aa4'), rgb('b4bdcc'), 700, 1.); b.restore(); b.kontur(i, 6, en=80)
    m = egri([(120, 800), (400, 770), (1500, 770), (1800, 800), (1840, 1000), (1820, 1300, 's'), (100, 1300, 's'), (84, 1000)]); b.boya(m, rgb('3f5a6a')); b.desen(m, nokta(HARDAL, 40), 0, 0, 1.4); b.yika(egri([(84, 980), (1840, 980), (1840, 1300), (84, 1300)]), MUREKKEP, .35, 20); b.kontur(m, 6, en=110)
def cihan(t, S):
    """Oğlu kendine güler, baba da onunla; sonra babanın içi çekilir, kolu oğlunun omzuna iner."""
    a, k1, k2, ic, k3, k4, e = s0('D16'), kel('D16', 'Benden'), kel('D16', 'Bana'), kel('D16', 'Babası içini'), kel('D16', 'Mustafa'), kel('D16', 'hepinizin'), s1('D16'); b = Tuval(S); pu = sm(t, ic-.3, e+.8); f = 1+.03*math.sin(t*9)+.02*math.sin(t*21)
    b.save(); kamera(b, lerp(1060, 930, pu), lerp(560, 520, pu), lerp(1.10, 1.34, pu)); sakla(b, 'cihoda', _cihoda, 1.35); gu = sm(t, k1-.2, k1+.6)*(1-sm(t, ic+.2, ic+1.2)); ah = sal(t, ic-.2, ic+1.7, 1); ag = sm(t, ic+.3, ic+1.8); ko = abs(math.sin(t*8.3))*(k1-.05 < t < ic-.35); kb = abs(math.sin(t*7.1))*(k3-.05 < t < e-.1); kol = sm(t, k4-.9, k4+.9); ss = sm(t, k3+.2, k4+.6); yk = 26*kol
    gg = sm(t, k3-.2, k4+.5)                                                              # korktuğu şey: duvarda yalnız bir gölge, kendisi yok
    if gg > 0: golge_b(b, lerp(1960, 1478, gg)+4*math.sin(t*5), 486, .96, -1, t, 0., .62*sm(gg, 0, .3), 0., 'ak', 9., kol=False)
    bx, by = 700, 384-10*ah+nef(t)*1.3; cx, cy = 1200-yk, 500+nef(t, 2)*1.1+8*kol
    kisi(b, bx, by, 1.30, 1, 'babay', dict(bak=(lerp(.85, .35, ag*(1-kol*.6)), lerp(.45, .80, ag*(1-kol*.5))), gul=lerp(.12+.75*gu, -.55, ag), kas=.25*gu, huz=.2+.9*ag, goz=(lerp(.95, .62, max(ah, .35*ag)))*goz_kirp(t, 2), agiz=.22*kb+.10*ah), egil=.35-.35*ah+.5*ag, alt='bagdas', golge=(-46, 24, .42, 26))
    ku = sm(t, k4-1.0, k4-.1)
    if ku > 0: p = serit(ornek([(bx+150, by+270), (lerp(bx+210, bx+330, ku), lerp(by+350, by+250, ku)), (lerp(bx+216, cx+40, ku), lerp(by+420, cy+190, ku))], 24), np.linspace(150, 110, 24)); kumas(b, p, NAR, cintemani(NAR), .95, kay=(bx+150, by+270))
    kurk(b, bx, by+(128-150)*1.3, 1.30)
    km = egri([(cx+40, cy+150), (cx+120, cy+96), (cx+196, cy+140), (cx+232, cy+250), (cx+210, cy+380), (cx+60, cy+400)]); kumas(b, km, GOK, nokta(AK), .95, kay=(cx, cy+100)); kivrim(b, [(cx+150, cy+140), (cx+186, cy+220), (cx+184, cy+320)], 3.4)        # sırtı kambur
    kisi(b, cx, cy, 1.14, -1, 'cih', dict(bak=(lerp(.7, .25, ss), lerp(-.35, .75, ss)), gul=lerp(.35+.55*gu, -.25, ss), kas=.35*gu, huz=.75*ss, goz=goz_kirp(t, 6), agiz=.28*ko), egil=.75+.25*ss, alt='bagdas', golge=(40, 24, .42, 24), sag=dict(b=(lerp(70, lerp(190, 90, ss), gu if ss < .5 else 0.), lerp(470, 356, gu*(1-ss))), a=lerp(.2, -.35, gu*(1-ss)), p='ver' if gu*(1-ss) > .3 else 'dur'))
    ke = sm(t, k4-.35, k4+.75)
    if ke > 0: b.save(); b.kirp(birles([km, daire(cx+50, cy+300, 176, 210)])); b.tasi(lerp(cx+330, cx+168, ke), lerp(cy+190, cy+236, ke)); b.olc(-1.24, 1.24); el(b, 0, 0, lerp(.40, .62, ke), 1.05, 'dur', 1, KISI['babay']['ten']); b.restore()
    isik_(b, 420, 1060, 900*f, rgb('ffb870'), .34); b.restore(); karart(b, .30, rgb('2c2238'), [(lerp(900, 860, pu), 620, 1050*f, .95)]); adi(b, 'Cihangir', 1640, 700, t, kel('D16', 'Cihangir')-.1, 3., boy=82, a=.02); return b, dict(isik=700, doy=lerp(.72, .5, ss))
# ---- D17: yaşayan dört kardeş, dört kaşık. Biri yerinden kalkar, ötekilerin yüzü kapanır
def kasikt(b, x, y, a, s, c):
    """Yüzüstü kapanmış kaşık: sırtı görünür."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); L = _L(b); p = egri([(40, -7), (110, -6), (178, -7), (192, 0), (178, 7), (110, 6), (40, 7)]); b.boya(p, c); b.kontur(p, 3.8*L, en=40); q = egri([(52, -8), (30, -25), (-8, -31), (-44, -20), (-56, 0), (-44, 20), (-8, 31), (30, 25), (52, 8)]); b.boya(q, c); b.yika(egri([(40, 6), (20, 26), (-10, 33), (-50, 24), (-60, 0), (-30, 14), (0, 18)]), SEPYA, .5, 4); b.kontur(q, 4.2*L, en=44); b.hat(firca([(-30, -10), (0, -15), (26, -9)], 4, uc=(.2, .2)), kar(c, AK, .5), .6); b.restore()
def _ortu(b): b.boya(tum(), rgb('6a2f30')); d = dik(-100, -100, W+100, H+100); b.desen(d, saz(rgb('a8634a'), rgb('4a3a52')), 0, 0, 2.3); b.yika(d, MUREKKEP, .30); [b.altin(dik(-100, y, W+100, y+7), .8) for y in (70, 1000)]; [b.altin(dik(-100, y, W+100, y+3), .6) for y in (88, 990)]
def bes(t, S):
    a, k1, k2, e = s0('D17'), kel('D17', 'tahta'), kel('D17', 'ötekiler'), s1('D17'); b = Tuval(S); b.save(); kamera(b, 960, 540, 1.0+.07*sm(t, a-1, e+1)); sakla(b, 'ortu', _ortu, 1.1); cz = sm(t, k1-.1, k1+1.2); KX = [420+360*i for i in range(4)]; i0 = 2; T = [k2+.42*j for j in range(3)]; j = 0
    isik_(b, KX[i0], lerp(420, 300, cz), 300+220*cz, rgb('ffe2a0'), .25+.45*cz)
    for i, x in enumerate(KX):
        y = 660-(150*cz if i == i0 else 0); s = 2.35; g = 0.
        if i != i0: g = ln(t, T[j], T[j]+.42); j += 1
        fl = abs(math.cos(g*math.pi)); c = kar(rgb('c48a4e'), rgb('5c4038'), sm(g, .45, 1.)); b.save(); b.tasi(18, 24+30*(cz if i == i0 else 0)); b.yika(firca([(x, y-380*0-340), (x, y)], 34, uc=(.6, .9)), rgb('1c1418'), .55, 10+12*(cz if i == i0 else 0)); b.restore(); b.save(); b.tasi(x, y); b.olc(max(.06, fl), 1+.05*math.sin(g*math.pi)); (kasik(b, 0, 0, -math.pi/2, s, c) if g < .5 else kasikt(b, 0, 0, -math.pi/2, s, c)); b.restore()
    karart(b, .46*sm(t, k2, e+.4), rgb('1c1420'), [(KX[i0], 420, 520, .95)]); b.restore(); return b, dict(isik=KX[i0], doy=lerp(.55, .4, sm(t, k2, e)))
# ---- D11: iki yanı. Bir yanda ay ışığı ve mektup, öbür yanda omzunda uyuyan oğlu
# ---- D12: aynı imza, başka el; sonra el karanlığa çekilir. Kimin eli olduğu belli değil
def _kara(b): b.boya(tum(), rgb('3a3640')); d = dik(-100, -100, W+100, H+100); b.desen(d, saz(rgb('6a5f58'), rgb('4f4a58')), 0, 0, 2.2); b.yika(d, MUREKKEP, .45)
def sahte(t, S):
    """Yazan elin önüne geçeriz. Geri çekilince yanındaki gerçek mektup görünür: imza ona bakılarak atılıyor."""
    a, k1, d0, k2, k5, e = s0('D12'), kel('D12', 'Mustafa'), kel('D12', 'Düşmanla'), kel('D12', 'Sahte'), s1('D12')-.35, s1('D12'); b = Tuval(S); f = 1+.03*math.sin(t*9)+.02*math.sin(t*23); ac = sm(t, k1+.5, k1+2.5); pu = sm(t, k2-.5, k2+1.5); b.save(); kamera(b, lerp(lerp(1300, 960, ac), 845, pu), lerp(lerp(420, 540, ac), 680, pu), lerp(lerp(1.62, 1.0, ac), 1.14, pu)); sakla(b, 'kara', _kara, 1.2)
    kagit(b, 470, 520, 760, 900, -.035, rgb('efe2c4'), altin_=False); b.save(); b.tasi(470, 520); b.don(-.035); b.tasi(-470, -520); [yaziz(b, 170, 770-(90 if i == 0 else 0), 190+78*i, 23, 80+i, 1., rgb('5a4a3c'), .75) for i in range(5)]; yazi(b, 'Mustafa', 400, 740, 124, 1., renk_=rgb('5a3a2c')); b.hat(firca([(210, 786), (400, 800), (600, 776)], 7, uc=(.1, .1)), rgb('5a3a2c'), .8); b.restore()
    X = 1340; kagit(b, X, 560, 760, 900, .03, rgb('e6dcc8'), altin_=False); b.save(); b.tasi(X, 560); b.don(.03); b.tasi(-X, -560); x0 = X-300; T = (d0-.5-a+2.6)/5; uc = yaz_el(b, t, [(a-2.6+T*i, a-2.6+T*(i+1), x0, x0+600-(90 if i == 0 else 0), 230+78*i, 23, 180+i) for i in range(5)], .26, a=.9); uc = X+(uc[0]-X)-.03*(uc[1]-560), uc[1]+.03*(uc[0]-X)   # kâğıt .03 dönük
    im = ln(t, d0-.05, kel('D12', 'anlaşıyormuş')); yazi(b, 'Mustafa', X-70, 780, 124, im, renk_=rgb('17131a')) if im > 0 else None; al = ln(t, k2-.35, k2+.1); b.hat(firca([(X-260, 826), (X-70, 840), (X-260+390*al, 816)], 7, uc=(.1, .1)), MUREKKEP, .9) if al > 0 else None; b.restore()
    c = rgb('3a3644'); gi = sm(t, k5+.1, e+.5); ix, iy = uc; gc = sm(t, d0-.5, d0-.05); ix, iy = lerp(ix, X-310+470*im, gc), lerp(iy, 748+22*math.sin(im*24)*(1-sm(im, .9, 1.)), gc)
    ga = sm(t, k2-.65, k2-.33); ix, iy = lerp(ix, X-260+390*al, ga), lerp(iy, 816, ga)-34*math.sin(math.pi*ga)      # addan altındaki çizgiye kalkıp geçer
    ix, iy = ix+520*gi, iy+420*gi; el_yazan(b, ix, iy+2*math.sin(t*17)*(1-sm(im, .9, 1.)), 1.45, c, None, kar(c, rgb('8a7f74'), .35), rgb('c9a284'), a=-2.62) if gi < 1 else None
    karart(b, .50, rgb('1c1824'), [(lerp(lerp(1300, 960, ac), 860, pu), lerp(560, 690, pu), lerp(900, 1000, ac)*f*(1-.25*gi), .95)]); b.restore(); return b, dict(isik=1000, doy=.5)
k_ = kel
PLAN = [('kis', KS, kis, dict(sure=1.5, x=960, y=100, c=rgb('dfe3e4'), guc=.2)), ('damla', s0('D07')-.7, damla, None), ('kusyol', k_('D07', 'Asker')-.3, kusyol, dict(sure=.9, x=760, y=640)), ('hasa', s0('D08')-.9, hasa, None), ('akin', s0('D02')-.9, akin, None), ('elleri', s0('D03')-.9, elleri, None), ('elcek', k_('D03', 'Elini')-.35, elcek, None), ('altinlar', s0('D04')-.6, altinlar, None), ('babamdan', s0('D06')-1.0, babamdan, None),
 ('hasta', s0('D09')-.9, hasta, None), ('cihan', s0('D16')-1.1, cihan, None), ('bes', s0('D17')-.7, bes, None), ('sahte', s0('D12')-.8, sahte, dict(sure=.35, erit=True))]
