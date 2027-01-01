"""D: Hâşâ. Kış; renk çekilmiş, çoğu mürekkep. Bu kez öpülen el onunki. Sonra bir baba, boş bir kâğıt."""
from ortak import *
from s_b import levha, golge_c, rahle, hokka, KISI, GIY
from s_b import tepeler
def minik(b, x, y, s=1., c=MUREKKEP, faz=0., miz=True, a=1., bor=None):
    """Uzaktaki asker: birkaç fırça vuruşu."""
    k = 7*math.sin(faz); b.save(); b.tasi(x, y); b.olc(s); b.hat(egri([(-15, -72), (13, -72), (25, -8+k*.2), (-27, -8-k*.2)]), c, a); b.hat(firca([(-9, -10), (-10+k, 2)], 9, uc=(1, .6)), c, a); b.hat(firca([(9, -10), (10-k, 2)], 9, uc=(1, .6)), c, a); b.hat(daire(1, -82, 9.5), kar(c, rgb('caa27c'), .55), a); b.hat(egri([(11, -86, 's'), (8, -114), (-8, -118), (-24, -96), (-25, -66, 's'), (-15, -70), (-9, -90)]), bor or kar(c, rgb('cfc6b4'), .55), a)
    if miz: b.hat(firca([(18, -4), (22, -165)], 4.2, uc=(1, 1), us=.1), c, a); b.hat(egri([(18, -160), (22.5, -192, 's'), (28, -160)]), c, a)
    b.restore()
def kar_yag(b, t, n=90, tohum=1, hiz=80, boy=5., a=.95, ruz=40, c=AK):
    """Kar: boyanmamış benekler."""
    r = rg(tohum, 77); X, Y, V, B = r.uniform(0, W+200, n), r.uniform(0, H+80, n), r.uniform(.6, 1.5, n), r.uniform(.5, 1.5, n)
    L = [daire(float((X[i]-ruz*V[i]*t+30*math.sin(t*.9+i)) % (W+200))-100, float((Y[i]+hiz*V[i]*t) % (H+80))-40, float(boy*B[i])) for i in range(n)]; b.boya(topla(L), c, a)
KA = (rgb('dfe3e4'), rgb('c6cdd2'), rgb('a7b0b8'), rgb('8b939c'))
def kis_zemin(b, x1=3000):
    d = dik(-400, -200, x1, 800); b.boya(d, rgb('8f9aa6'), ton=(0, 0, 0, 640, rgb('d9dad4'))); dag(b, 101, 420, 130, rgb('aab3bb'), rgb('e3e5e3'), 1400, 2.6, x0=-400, x1=x1); dag(b, 102, 540, 130, rgb('b9c0c4'), rgb('ebebe6'), 1400, 2.4, x0=-400, x1=x1); dag(b, 103, 690, 90, rgb('cfd4d5'), rgb('f0efe8'), 1400, 1.4, x0=-400, x1=x1); r = rg(104)
    for x in r.uniform(-300, x1, 26): kuru(b, float(x), float(r.uniform(660, 760)), float(r.uniform(.5, 1.)), int(x) % 97)
def kuru(b, x, y, s, tohum=1):
    """Yapraksız ağaç: birkaç kuru dal."""
    r = rg(tohum, 12); b.save(); b.tasi(x, y); b.olc(s); b.hat(firca([(0, 10), (4, -60), (-4, -130)], 13, uc=(1, .3)), MUREKKEP, .85)
    for i in range(7): y_ = -40-14*i; k = (-1)**i; h = float(r.uniform(40, 80)); b.hat(firca([(0, y_), (k*h*.5, y_-h*.35), (k*h*.8, y_-h*.95)], 6, uc=(.9, .05)), MUREKKEP, .8)
    b.restore()
# ---- D01
def _kis(b): kis_zemin(b); q = egri([(-400, 1500, 's'), (-400, 800), (600, 770), (1500, 800), (3000, 780), (3000, 1500, 's')]); b.boya(q, rgb('e6e6df'), ton=(0, 780, 0, 1080, rgb('cfd3d2'))); b.kontur(q, 4, en=120)
def kis(t, S):
    a = s0('D01'); b = Tuval(S); k = (t-a+3)*34; b.save(); kamera(b, 960, 540, 1.02+.05*sm(t, a-2, a+6)); b.save(); b.tasi(-k*.5, 0); levha(b, 'kis', _kis, 2600, 1280, -80, -100); b.restore()
    for sr, (y, s, n) in enumerate(((800, .62, 30), (860, .80, 26), (936, 1.05, 20))):
        for i in range(n): x = W+260-i*(W+700)/n-60*sr+.5*((i*37) % 23); minik(b, x, y+5*math.sin(i*2.1)-abs(4*math.sin(t*5+i)), s, kar(MUREKKEP, rgb('5d6b7a'), .25*(2-sr)), t*5+i)
    atli(b, 1180, 1036, .98, 1, t*6, 'rus', KULRENGI, rgb('4a443e'), t=t, ortu=LACIVERT, yuz=dict(bak=(.4, .1), cat=.25, goz=goz_kirp(t, 5)), bas=.1+.05*math.sin(t*3)); kar_yag(b, t, 120, 1); b.restore(); return b, dict(isik=1200, doy=.42)
def kurk(b, x, y, s):
    """Omuzlara atılmış kürk."""
    b.save(); b.tasi(x, y); b.olc(s); p = egri([(-64, 150), (-180, 196), (-262, 300), (-290, 470), (-286, 620), (-150, 640), (-120, 420), (-60, 260), (4, 236), (64, 260), (110, 420), (130, 640), (270, 620), (262, 440), (226, 290), (160, 196), (66, 150), (4, 190)]); b.boya(p, rgb('7a5a40')); b.save(); b.kirp(p); r = rg(3)
    for i in range(210): u, v = float(r.uniform(-290, 270)), float(r.uniform(150, 640)); b.hat(firca([(u, v), (u+float(r.uniform(-8, 8)), v+26)], 4.5, uc=(.8, .05)), rgb('3c2a1e') if i % 3 else rgb('b08a64'), .6)
    b.restore(); b.kontur(p, 5, en=110); b.restore()
def _hasta(b):
    b.boya(tum(), rgb('8d6a72')); d = dik(-100, -100, W+100, H+100); b.desen(d, karanfil(rgb('b98a7a'), rgb('7f8a7a')), 20, 0, 1.9); b.yika(d, MUREKKEP, .25); q = kemer(1160, 1740, 60, 760, .5); b.boya(q, LACIVERT); b.desen(q, bulut(), 0, 0, 1.1); b.kontur(q, 7, en=80); i = kemer(1224, 1676, 136, 750, .5); b.save(); b.kirp(i); b.boya(i, rgb('8f9aa6'), ton=(0, 130, 0, 600, rgb('dcdcd4'))); dag(b, 105, 440, 50, rgb('b9c0c4'), rgb('e9e9e4'), 900, 1.); b.boya(dik(1200, 500, 1700, 900), rgb('7f92a0'), ton=(0, 500, 0, 760, rgb('a9b6bc'))); [kivrim(b, [(1230+50*j, 560+26*(j % 4)), (1260+50*j, 552+26*(j % 4)), (1290+50*j, 560+26*(j % 4))], 3, rgb('4a5a68')) for j in range(9)]; saray(b, 1450, 512, .44, c=rgb('d9d3c4'), cati=rgb('c9d0d4')); b.restore(); b.kontur(i, 6, en=80)
    k = dik(-100, 800, W+100, 842); b.boya(k, HARDAL); b.kontur(k, 5, en=80); h = dik(-100, 842, W+100, H+100); b.boya(h, NAR); b.desen(h, saz(rgb('d9a25a'), LACIVERT), 0, 830, 1.5)
def hasta(t, S):
    a, e = s0('D15'), s1('D15'); b = Tuval(S); b.save(); kamera(b, 900, 540, 1.0+.07*sm(t, a-.5, e+1)); sakla(b, 'hasta', _hasta, 1.1); i = kemer(1224, 1676, 136, 750, .5); b.save(); b.kirp(i); kar_yag(b, t, 70, 4, 60, 4.); b.restore(); ok = math.exp(-((t-kel('D15', 'hasta')-.1)/.16)**2)+math.exp(-((t-kel('D15', 'hasta')-.55)/.16)**2)
    kisi(b, 720, 440+nef(t)*2+9*ok, 1.35, 1, 'babay', dict(bak=(.8, .1), gul=-.2, huz=.3, goz=(1-.7*min(1, ok))*.85*goz_kirp(t, 2)), sag=dict(b=(lerp(120, 60, min(1, ok)), 470), a=-.1), egil=.35+.4*ok, golge=(-50, 26, .5, 26)); kurk(b, 720, 440+(128-150)*1.35+nef(t)*2+9*ok, 1.35); b.restore(); return b, dict(isik=700, doy=.6)
# ---- D02: akan kalabalık
def _kapi(b):
    kis_zemin(b, 2400); q = egri([(-400, 1500, 's'), (-400, 740), (600, 760), (1300, 720), (2400, 740), (2400, 1500, 's')]); b.boya(q, rgb('e6e6df'), ton=(0, 740, 0, 1080, rgb('cfd3d2'))); b.kontur(q, 4, en=120); d = dik(1330, 250, 2100, 800); b.boya(d, rgb('d6cdb8')); b.desen(d, altigen(GOK, rgb('e0e2dc'), LAL), 30, 0, 1.1, a=.35); b.yika(d, SEPYA, .2); b.kontur(d, 6, en=90); c = egri([(1290, 250, 's'), (1420, 170), (1700, 130), (2000, 160), (2140, 250, 's')]); b.boya(c, rgb('7c8c98')); b.kontur(c, 6, en=60); k = kemer(1440, 1740, 330, 800, .5); b.boya(k, LACIVERT); b.desen(k, bulut(), 0, 0, .8); b.kontur(k, 6, en=70); i = kemer(1486, 1694, 384, 806, .5); b.boya(i, rgb('2c2622')); b.kontur(i, 5, en=70); [kuru(b, x, 770, s, j) for j, (x, s) in enumerate(((160, 1.5), (420, 1.1), (1240, 1.3)))]
def akin(t, S):
    a, e = s0('D02'), s1('D02'); b = Tuval(S); u = ln(t, a-1., e+.3); b.save(); kamera(b, lerp(900, 1040, u), lerp(560, 580, u), lerp(1.0, 1.10, u)); sakla(b, 'kapi', _kapi, 1.1); r = rg(33); n = 120; L = []
    for i in range(n):                                                                     # her biri kapının önünde yerini bulur
        v, w = float(r.uniform(0, 1)), float(r.uniform(0, 1)); yx = lerp(1290-1150*v**1.2, 1400-1150*v**1.2, w)-220*w*(1-v); yy = 800+250*w; g = 1.2*v+float(r.uniform(0, .5)); q = sm(t, a-1.2+g*1.5, a+2.6+g*2.0); L.append((yy, lerp(-240-700*v, yx, q), .62+.62*w, q, i))
    for y in (0,): b.yika(egri([(-500, 1150), (-500, 800), (lerp(-300, 900, u), 790), (lerp(-200, 1300, u), 850), (lerp(-200, 1340, u), 1000), (lerp(-300, 1000, u), 1180)]), MUREKKEP, .55, 46)
    kisi(b, 1590, 512+nef(t), .47, -1, 'mus', dict(bak=(.7, .2), goz=goz_kirp(t, 4)), sag=dict(b=(lerp(60, 170, sm(t, kel('D02', 'elini')-.3, kel('D02', 'elini')+.5)), lerp(520, 380, sm(t, kel('D02', 'elini')-.3, kel('D02', 'elini')+.5))), a=.05, p='uzat'), alt='ayak', golge=(10, 6, .4, 12)) if 1 else None
    for y, x, s, q, i in sorted(L): minik(b, x, y, s, kar(MUREKKEP, rgb('3c4654'), .5*((i*13) % 7)/7), t*7+i if q < .98 else 0, i % 3 != 0)
    kar_yag(b, t, 90, 2); b.restore(); return b, dict(isik=1500, doy=.30)
# ---- D03: öpülen el onunki. C03'ün aynası
def _avlu2(b): d = dik(-100, -100, W+100, H+100); b.boya(d, rgb('a9b2b8')); b.desen(d, altigen(rgb('9aa6ae'), rgb('c9cfcf'), rgb('7a5a54')), 20, 0, 2.); b.yika(d, MUREKKEP, .22); [(b.boya(dik(x, -100, x+34, H+100), rgb('8f8672')), b.kontur(dik(x, -100, x+34, H+100), 4.5, en=90)) for x in (250, 930, 1610)]; q = dik(-100, 900, W+100, H+100); b.boya(q, rgb('5d6472')); b.kontur(dik(-100, 896, W+100, 920), 5, en=80)
def elleri(t, S):
    a, e = s0('D02')+0., s1('D03'); a = s0('D03')-.9; b = Tuval(S); b.save(); kamera(b, 930, 560, 1.04+.06*sm(t, a, e+1)); sakla(b, 'avlu2', _avlu2, 1.2); [minik(b, 60+150*i, 900+12*(i % 2), 3.2, rgb('39424e'), 0, i % 2 == 0, .55) for i in range(6)]; d = 1.55
    f = lambda X, Y: (-(X-1150)/1.28, (Y-400)/1.28-128+150); hx, hy = 806, 646
    for j in (1, 0):                                                                       # askerler sırayla eğilir
        q = (t-a+.9)/d-j; op = sm(q, .25, .5)*(1-sm(q, .78, .98)); x = lerp(180, 652, sm(q, -.3, .25))-680*sm(q, .95, 1.3)
        if q > -.4: asker_(b, x, lerp(470, 520, op), 1.2, 1, [rgb('5d6b7a'), rgb('7c5a44')][j % 2], 41+j, yuz=dict(goz=lerp(1, .15, op), gul=.1), bak=(.6, .8), egil=lerp(.2, 1.7, op), alt='ayak', golge=(-30, 26, .42, 24))
    kisi(b, 1150, 400+nef(t, 1), 1.28, -1, 'mus', dict(bak=(lerp(.5, .6, 1), lerp(.8, -.1, sm(t, kel('D03', 'onunkiydi')-.3, e+.4))), goz=goz_kirp(t, 2), gul=.05, huz=.4), egil=.3, sol=dict(b=f(hx, hy), a=-.02, p='uzat'), sag=dict(b=(90, 500), a=.1), alt='ayak', golge=(36, 26, .42, 24)); kar_yag(b, t, 60, 5, 70, 6.); b.restore(); return b, dict(isik=700, doy=.34)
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
        b.save(); kamera(b, 940, 560, 1.0+.05*sm(t, a-1, k)); sakla(b, 'avlu2', _avlu2, 1.2); [minik(b, 40+170*i, 890+12*(i % 2), 3.0, rgb('39424e'), 0, False, .5) for i in range(12)]; kazan(b, 800, 1010, 1.05, t); buhar(b, 800, 690, t, .9, 330, 5, c=rgb('eef0ee'))
        kisi(b, 1290, 390+nef(t, 1), 1.16, -1, 'mus', dict(bak=(.75, .5), goz=goz_kirp(t, 2), gul=.25), egil=.35, sag=dict(b=(lerp(150, 205, sm(t, a-.2, a+.8)), lerp(470, 410, sm(t, a-.2, a+.8))), a=-.2, p='ver', e=lambda q: kase(q, 128, -6, .62)), golge=(36, 26, .42, 24))
        for j, (x, y, s_, c, th) in enumerate(((180, 470, 1.02, rgb('5d6b7a'), 41), (455, 410, .96, rgb('7c5a44'), 42))): g = .5+.5*math.sin(t*1.9+j*2.2); asker_(b, x, y+nef(t, j), s_, 1, c, th, bak=(.4, lerp(.9, .3, g)), yuz=dict(huz=.1, gul=.25, goz=lerp(.55, 1, g)*goz_kirp(t, j+5)), egil=.5+.3*(1-g), sag=dict(b=(160, lerp(330, 372, g)), a=-.25, p='ver', e=lambda q: kase(q, 122, -6, .62)), golge=(-30, 26, .42, 24))
        kar_yag(b, t, 60, 5, 70, 6.); b.restore(); return b, dict(isik=800, doy=.5)
    b.save(); kamera(b, 820, 520, 1.5); sakla(b, 'avlu2', _avlu2, 1.5); b.restore(); karart(b, .30, rgb('2c3140'), [(900, 600, 1100, .9)]); n = 2; D = (e+.9-k)/n; ck = [rgb('5d6b7a'), rgb('7c5a44')]
    for i in range(n):                                                                     # iki asker, aynı hareket: bırakır, avucunu kapatır
        u = (t-k)/D-i
        if -.15 < u < 1.15 or (i == n-1 and u >= 1):
            ge = sm(u, -.15, .12); gi = sm(u, .88, 1.15) if i < n-1 else 0; x, y = 900-1200*(1-ge)-1300*gi, 690+6*math.sin(t*1.7+i); b.save(); b.tasi(x, y); b.olc(2.5); yen(b, (-460, 210), (-290, 120), (-104, 10), 176, 84, ck[i], None, .95, tohum=4+i, kol_agzi=KUM); el(b, -112, 4, -.02, 1.1, 'ver', 1, kar(KISI['asker']['ten'], rgb('b5805a'), .35*i)); b.restore()
            in_ = sm(u, .10, .34); ka = sm(u, .50, .66); up = sm(u, .84, 1.06) if i < n-1 else 0; X, Y = lerp(1900, 812, in_)+760*up, lerp(150, 548, in_)-46*sm(u, .34, .46)*(1-ka)+14*ka-460*up; al = u > .36
            if al: q = daire(x-128, y-30, 40, 20); b.yika(daire(x-126, y-20, 44, 16), SEPYA, .5, 6); b.altin(q); b.kontur(q, 4); b.altin(daire(x-128, y-30, 27, 12), 1., 3); isik_(b, x-128, y-30, 190, a=.55*(1-ka))
            b.save(); b.tasi(X, Y); b.olc(-2.4, 2.4); b.don(lerp(.34, .10, ka)); yen(b, (-520, -210), (-300, -110), (-100, -6), 176, 86, AK, cintemani(AK, rgb('efe8da')), .95, tohum=9, kol_agzi=rgb('fbf7ee')); el(b, -106, -8, .10, 1.1, 'kalem' if not al else 'dur', 1, KISI['mus']['ten'], elde=(lambda q: (q.altin(daire(112, 22, 17)), q.kontur(daire(112, 22, 17), 2.6))) if not al else None); b.restore()
    kar_yag(b, t, 40, 5, 70, 8.); return b, dict(isik=1000, doy=.56)
def clamp_(x): return max(200, min(1700, x))
# ---- D05: kendi eline bakar
def elbak(t, S):
    a, e = s0('D05'), s1('D05'); c = kel('D05', 'Kaşığı'); b = Tuval(S); b.save(); kamera(b, 960, 540, 1.0+.10*sm(t, a-1, e+1)); b.boya(tum(), rgb('b9a98c')); d = dik(-100, -100, W+100, H+100); b.desen(d, nokta(rgb('a08c6a'), 46), 0, 0, 1.6, a=.6); b.yika(daire(960, 600, 1500, 900), MUREKKEP, .0); karart(b, .55, rgb('33303c'), [(300, 860, 1700, .9)]); g = sm(t, c-.2, c+1.6); golge_c(b, 1330, 430, 1.75, t*.4, .62*g, sm(t, kel('D05', 'sıranın')-.3, e+.3))
    kisi(b, 780, 430+nef(t)*1.6, 1.6, 1, 'mus', dict(bak=(.45, lerp(.9, .35, sm(t, e-.8, e+.6))), goz=.9*goz_kirp(t, 4), huz=.5, gul=-.2), egil=.7, sag=dict(b=(196, 398+4*math.sin(t*1.2)), a=-.20, p='ver', d=(-70, 440)), golge=(40, 30, .4, 30)); b.restore(); return b, dict(isik=500, doy=.55)
# ---- D06: bir paşaya yazmış
def _masad(b): b.boya(tum(), rgb('55606c')); d = dik(-100, -100, W+100, H+100); b.desen(d, bulut(rgb('7d8894')), 0, 0, 2.); b.yika(d, MUREKKEP, .3)
def tahtk(b, x, y, s):
    b.save(); b.tasi(x, y); b.olc(s); ar = egri([(-150, 100, 's'), (-160, -140), (-90, -260), (0, -320, 's'), (90, -260), (160, -140), (150, 100, 's')]); b.altin(ar); b.kontur(ar, 6); ic = egri([(-118, 60, 's'), (-126, -130), (-70, -220), (0, -268, 's'), (70, -220), (126, -130), (118, 60, 's')]); b.boya(ic, LACIVERT); b.desen(ic, bulut(), 0, 0, .7); b.kontur(ic, 5); o = dik(-180, 60, 180, 150, 6); b.altin(o); b.kontur(o, 6); b.restore()
def babamdan(t, S):
    a, e = s0('D06'), s1('D06'); k = kel('D06', 'ancak'); b = Tuval(S); b.save(); kamera(b, 960, 540, 1.02+.06*sm(t, a-1, e+1)); sakla(b, 'masad', _masad); kagit(b, 940, 600, 1300, 1220, .010, altin_=True); uc = (1480, 330); u = sm(t, kel('D06', 'Taht')-.2, kel('D06', 'Taht')+.8); w = sm(t, k-.1, k+.8); z = sm(t, kel('D06', 'sonra')-.3, e+.1)
    if u > 0: b.kat(u); tahtk(b, 760, 420, .95); b.restore()
    if w > 0: b.kat(w); kisi(b, 760, 330+nef(t)*.3, .36, 1, 'baba', dict(bak=(.3, .2)), sag=dict(b=(40, 500), a=.2), alt='bagdas'); b.restore()
    if z > 0: b.kat(z); kisi(b, 1120, 392, .27, -1, 'musc', dict(bak=(.3, -.5), gul=.2), sag=dict(b=(60, 500), a=.3), alt='ayak'); b.restore()
    for i, (p, q) in enumerate(((a-.4, kel('D06', 'Bir paşaya')), (kel('D06', 'Bir paşaya')+.1, kel('D06', 'Taht,')-.1), (kel('D06', 'Taht,')+.1, e+.1))):
        v = ln(t, p, q)
        if v > 0: uc = yaziz(b, 420 if i else 560, 1450, 700+96*i, 26, 110+i, v)
    el_yazan(b, uc[0], uc[1]+3*math.sin(t*17), 1.55, AK, cintemani(AK, rgb('efe8da')), rgb('fbf7ee'), KISI['mus']['ten']); b.restore(); return b, dict(isik=lerp(500, 1000, ln(t, a, e)), doy=.62)
# ---- D07: damla, kuş
def damla(t, S):
    a = s0('D07'); k = kel('D07', 'haberi'); b = Tuval(S); z = 1.0+.10*sm(t, a-1, k+1.5); b.save(); kamera(b, 860, 560, z); sakla(b, 'masad', _masad); kagit(b, 820, 600, 1240, 1240, -.012, altin_=False, c=rgb('e9dfc8')); uc = (1330, 300)
    for i in range(3): v = ln(t, a-1.2+.9*i, a-.3+.9*i); uc = yaziz(b, 300, 1340, 300+92*i, 26, 130+i, v) if v > 0 else uc
    q = sm(t, k-.1, k+1.9); cx, cy = 430, 600; r = 300*q**1.6
    if t > k-.1: h = ln(t, k-.1, k+.12); b.boya(daire(cx, lerp(490, cy, h), 12, 17), MUREKKEP) if h < 1 else None
    if r > 2: th = np.linspace(0, 2*math.pi, 26)[:-1]; p = egri([(cx+r*(1+.16*math.sin(3*x+1)+.10*math.sin(7*x+2))*math.cos(x), cy+r*.82*(1+.14*math.sin(4*x)+.08*math.sin(9*x))*math.sin(x)) for x in th]); b.yika(p, MUREKKEP, .5, 20); b.boya(p, MUREKKEP); rr = rg(8); [b.hat(firca([(cx+r*.8*math.cos(x), cy+r*.66*math.sin(x)), (cx+r*(1.10+.16*float(rr.random()))*math.cos(x+.05), cy+r*(.92+.14*float(rr.random()))*math.sin(x+.05))], 34, uc=(1, .25)), MUREKKEP) for x in rr.uniform(0, 6.28, 9)]; [b.boya(daire(cx+r*u*math.cos(x), cy+r*.84*u*math.sin(x), q_, q_*.86), MUREKKEP) for x, u, q_ in zip(rr.uniform(0, 6.28, 15), rr.uniform(1.22, 1.62, 15), rr.uniform(3, 11, 15)*min(1, r/160))]
    el_yazan(b, uc[0]+1150*sm(t, k+.05, k+1.3), uc[1]+520*sm(t, k+.05, k+1.3)+3*math.sin(t*17)*(q < .05), 1.6, ZUMRUT, GIY['rus'][1](), HARDAL, KISI['rus']['ten']); b.restore(); return b, dict(isik=900, doy=.5)
def _ist(b): kis_zemin(b, 2800); b.boya(dik(1500, 760, 2900, 1400), rgb('7f92a0'), ton=(0, 760, 0, 1080, rgb('9fadb5'))); saray(b, 2050, 768, 1.1, pencere=rgb('ffe7b0'), c=rgb('d9d3c4'), cati=rgb('b9c2c8')); q = egri([(-400, 1500, 's'), (-400, 860), (500, 820), (1200, 860), (1560, 980), (1620, 1500, 's')]); b.boya(q, rgb('dcdedb')); b.kontur(q, 5, en=80)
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
    a, e = s0('D08'), s1('D09'); h = kel('D08', 'Hâşâ'); it = sm(t, h-.1, h+.7); gr = sm(t, s0('D09')-.3, e+.8); b = Tuval(S); b.save(); kamera(b, 900, 520, 1.0+.10*sm(t, a-1, e+1)); sakla(b, 'has', _has); kon = abs(math.sin(t*7.5))*(.45+.55*abs(math.sin(t*3.3))) if h+.05 < t < s1('D08')-.15 else 0
    kisi(b, 760, 450+nef(t)*1.8, 1.72, 1, 'babay', dict(bak=(.55, lerp(lerp(.85, -.15, it), .75, gr)), cat=.5*it*(1-gr), huz=.3+.4*gr, gul=-.3, agiz=.30*kon, goz=lerp(.8, 1.05, it)*goz_kirp(t, 2)*(1-.15*gr)), egil=lerp(.6, -.2, it)+.5*gr, golge=(60, 34, .45, 32))
    px, py = lerp(1190, 1560, it), lerp(800, 900, it); kagit(b, px, py, 400, 300, lerp(-.15, .22, it), rgb('e9dfc8'), 5, 1., 130, 9, altin_=False); b.save(); b.tasi(lerp(1010, 1330, it), lerp(860, 890, it)); b.olc(1.72); yen(b, (-330, 130), (-210, 90), (-96, 2), 160, 78, NAR, cintemani(NAR), .95, tohum=7, kol_agzi=rgb('8a7a5c')); el(b, -100, 0, lerp(-.25, -.1, it), 1.05, 'dur' if it > .15 else 'uzat', 1, KISI['babay']['ten']); b.restore(); b.restore(); return b, dict(isik=700, doy=.6)
# ---- D10: eski korku, gölge oyunu
def _perdeg(b): b.boya(tum(), rgb('e2b56a')); b.yika(daire(960, 520, 1300, 800), rgb('fff0c0'), 0); d = dik(-200, -200, W+200, H+200); b.boya(d, rgb('dca95c')); isik_(b, 1000, 430, 1000, a=.7); ce = skia.Op(d, dik(230, 90, 1690, 800, 20), skia.kDifference_PathOp); b.boya(ce, rgb('5c2a26')); b.desen(ce, karanfil(rgb('a8643c'), rgb('5d6a4a')), 0, 0, 1.7); b.yika(ce, MUREKKEP, .45); b.kontur(dik(230, 90, 1690, 800, 20), 8, en=120); b.altin(dik(214, 74, 1706, 816, 24), 1., 7)
def sil(b, x, y, s, tur, t=0., c=MUREKKEP, a=.92):
    """Gölge oyunu kişileri."""
    b.save(); b.tasi(x, y); b.olc(s)
    if tur == 'genc': p = egri([(-26, -250), (-32, -292), (4, -318), (40, -290), (36, -252), (46, -236, 's'), (32, -222), (20, -206), (14, -192), (62, -170), (70, -90), (92, 0, 's'), (-84, 0, 's'), (-60, -100), (-58, -168), (-16, -192), (-18, -214)]); b.hat(p, c, a); b.hat(firca([(30, -150), (86, -120), (104, -150)], 26, uc=(.9, .7)), c, a); b.hat(firca([(104, 0), (106, -400)], 8, uc=(1, 1), us=.1), c, a); b.hat(egri([(98, -396), (106, -430, 's'), (114, -396), (128, -340), (112, -300, 's'), (104, -350), (92, -310, 's'), (88, -350)]), c, a)
    elif tur == 'yasli': p = egri([(-4, -214), (-16, -256), (20, -284), (58, -258), (56, -220), (68, -206, 's'), (58, -190), (62, -150), (40, -136), (30, -168), (26, -130), (60, -80), (80, 0, 's'), (-80, 0, 's'), (-66, -100), (-44, -156), (4, -186)]); b.hat(p, c, a); b.hat(firca([(40, -120), (96, -96), (104, 0)], 10, uc=(1, 1)), c, a)
    b.restore()
def araba(b, x, y, s, t, yur):
    b.save(); b.tasi(x, y); b.olc(s); b.hat(egri([(-150, -60, 's'), (-160, -170), (-90, -220), (10, -222), (80, -170), (78, -60, 's')]), MUREKKEP, .92); b.hat(firca([(70, -80), (200, -96)], 9, uc=(1, 1)), MUREKKEP, .92)
    for wx in (-100, 30):
        b.tel(daire(wx, -44, 42), MUREKKEP, 9, .92)
        for i in range(4): an = i*.785+yur; b.hat(firca([(wx-40*math.cos(an), -44-40*math.sin(an)), (wx+40*math.cos(an), -44+40*math.sin(an))], 5, uc=(1, 1), us=.1), MUREKKEP, .92)
    b.restore(); at(b, x+300*s, y, .78*s, 1, yur*1.6, MUREKKEP, MUREKKEP, min(1., abs(t)), eyer=False, golge=False, goz=1.)
def oyun(t, S):
    a, e = s0('D10'), s1('D10'); k1, k2, k3 = kel('D10', 'babası Selim'), kel('D10', 'Selim o'), kel('D10', 'Yaşlı padişah'); b = Tuval(S); z = 1.0+.05*sm(t, a-1, e+1); b.save(); kamera(b, 980, 500, z); sakla(b, 'perdeg', _perdeg, 1.1); b.save(); b.kirp(dik(236, 96, 1684, 794, 18)); f = 1+.012*math.sin(t*8)
    yur = 1-(1-ln(t, a-.9, kel('D10', 'asker')+.8))**1.7; gel = sm(t, k1-.5, k1+.9); in_ = sm(t, kel('D10', 'tahttan')-.5, kel('D10', 'tahttan')+.9); gi = sm(t, k2+.1, kel('D10', 'tahttan')-.4); ar = ln(t, k3-.7, e-1.3); so = sm(t, k3-1.3, k3-.3)
    for i in range(13): x = lerp(330+74*i-980, 330+74*i, yur)+lerp(0, 90, gi)-1500*so; minik(b, x, 800+4*math.sin(t*5+i), 2.0+.1*((i*5) % 3), MUREKKEP, t*5+i if yur < 1 or 0 < gi < 1 else 0, True, .9, MUREKKEP)
    sil(b, lerp(-200, 760, gel)+lerp(0, 170, gi)-1700*so, lerp(800, 640, gel), 1.15*f, 'genc', t)
    if gi > 0: b.save(); b.tasi(1500, 800); b.kat((1-so)*sm(gi, 0, .3)); p = egri([(-120, 0, 's'), (-126, -250), (0, -390, 's'), (126, -250), (120, 0, 's'), (86, 0, 's'), (88, -230), (0, -330, 's'), (-88, -230), (-86, -70, 's'), (86, -70, 's'), (86, 0, 's')]); b.hat(p, MUREKKEP, .9); b.restore(); b.restore()
    if gi > 0 and so < 1: b.kat(1-so); sil(b, 1500+lerp(0, 130, in_), lerp(734, 800, in_), 1.1, 'yasli', t); b.restore()
    if ar > 0: v = 1-(1-ar)**2.2; x = lerp(-420, 980, v); araba(b, x, 792, 1.25, 1-ar, v*16)
    dr = sm(t, e-1.0, e+.7); b.yika(dik(200, 60, 1720, 830), MUREKKEP, .55*dr); b.restore(); kisi(b, 300, 660+nef(t)*1.6, 1.25, 1, 'babay', dict(bak=(1., -.5), goz=.95*goz_kirp(t, 2), huz=.4, gul=-.3), egil=-.1, golge=None); b.restore(); return b, dict(isik=900, doy=.72)
# ---- D11: iki yanı
def yarim(t, S):
    a, e = s0('D11'), s1('D11'); k = kel('D11', 'Öbür'); b = Tuval(S); b.save(); kamera(b, 960, 500, 1.02+.08*sm(t, a-1, e+1)); sakla(b, 'has', _has); kisi(b, 940, 470+nef(t)*1.8, 2.05, 1, 'babay', dict(bak=(lerp(.5, -.35, sm(t, k-.2, k+.6)), .05), goz=.95*goz_kirp(t, 2), huz=.35, gul=-.3, cat=.35*sm(t, k, k+1)), golge=(60, 34, .45, 32)); w = sm(t, k-.5, k+1.4); x = lerp(-420, 985, w); g = egri([(-300, -300, 's'), (x, -300, 's'), (x+26, 160), (x-34, 420), (x+30, 620), (x-10, 900), (x+40, 1400, 's'), (-300, 1400, 's')]); b.yika(g, MUREKKEP, .80, 10)
    if w > 0: [b.yika(egri([(x-60-130*i, 1300), (x-52-130*i, 120+60*(i % 2)), (x-46-130*i, 40+60*(i % 2), 's'), (x-40-130*i, 120+60*(i % 2)), (x-36-130*i, 1300)]), MUREKKEP, .6*w, 5) for i in range(7)]
    b.restore(); return b, dict(isik=1300, doy=.58)
# ---- D12: elden ele
def _kara(b): b.boya(tum(), rgb('3a3640')); d = dik(-100, -100, W+100, H+100); b.desen(d, saz(rgb('6a5f58'), rgb('4f4a58')), 0, 0, 2.2); b.yika(d, MUREKKEP, .45)
def sahte(t, S):
    a, e = s0('D12'), s1('D12'); b = Tuval(S); b.save(); kamera(b, 960, 540, 1.0+.06*sm(t, a-1, e+1)); sakla(b, 'kara', _kara); kk = [a-.6, kel('D12', 'Mustafa'), kel('D12', 'Daha o'), kel('D12', "Kimi Rüstem'i"), kel('D12', "kimi Hürrem'i"), e+9]; P = [(260, 560, -.25), (700, 430, .12), (1080, 620, -.10), (1420, 420, .20), (1240, 700, -.3), (960, 545, .04)]; j = max(0, sum(t >= q for q in kk)-1); u = sm(t, kk[j], kk[j]+.9) if j else 1.; p0, p1 = P[max(0, j-1)], P[j]; x, y, an = (lerp(p0[i], p1[i], u) for i in (0, 1, 2)); y -= 50*math.sin(u*math.pi)
    KL = [(rgb('6d7f8f'), None, 'asker', 1, .4), (rgb('77684e'), None, 'asker', -1, -.5), (rgb('8a5a3a'), None, 'yahya', 1, .9), (ZUMRUT, GIY['rus'][1], 'rus', -1, .3), (GUL, lambda: nokta(NAR), 'anne', 1, 1.0)]
    def kol_(q, i, hx, hy, al):
        c, D_, te, yn, ak = KL[i]; q.kat(al); q.save(); q.tasi(hx, hy); q.olc(1.7*yn, 1.7); q.don(ak*.5); yen(q, (-1150, 300), (-420, 86), (-96, 2), 190, 80, c, D_() if D_ else None, .95, tohum=5+i, kol_agzi=KUM); el(q, -100, 0, -.05, 1.05, 'kalem', 1, KISI[te]['ten']); q.restore(); q.restore()
    for i in range(5):                                                                     # veren çekilir, alan yetişir
        ge = sm(t, kk[i]-.2, kk[i]+.8) if i else 1.; gi = sm(t, kk[i+1]+.55, kk[i+1]+1.3)
        if ge > 0 and gi < 1: yn = KL[i][3]; X, Y = (x, y) if j == i or (j == i+1 and u < .6) else P[i][:2]; X, Y = (P[i][0], P[i][1]) if j < i else (X, Y); d = (1-ge)+gi; kol_(b, i, X-190*yn-900*yn*d, Y+70+260*d, 1.)
    kagit(b, x, y, 470, 330, an, rgb('eadfc6'), 5, 1., 150, 11, altin_=False); b.boya(daire(x+150*math.cos(an), y+118, 26), NAR); b.kontur(daire(x+150*math.cos(an), y+118, 26), 3.5); b.restore(); return b, dict(isik=lerp(300, 1100, ln(t, a, e)), doy=.5)
# ---- D16: tek taht. Biri çıkarsa ötekiler mürekkebe batar; anneleri önlerine geçer
import s_f
def _tekt(b):
    b.boya(tum(), rgb('574a5c')); d = dik(-100, -100, W+100, H+100); b.desen(d, karanfil(rgb('6e5d70'), rgb('665a62')), 0, 0, 2.1); b.yika(d, MUREKKEP, .22); q = dik(-100, 880, W+100, H+100); b.boya(q, kar(NAR, MUREKKEP, .35)); b.desen(q, saz(rgb('9a6a5a'), rgb('4a4a68')), 0, 880, 1.3, a=.7); b.kontur(q, 5, en=90)
def tektaht(t, S):
    a, k1, k2, k3, e = s0('D16')-.7, kel('D16', 'tek oğul'), kel('D16', 'kardeşleri'), kel('D16', "Hürrem'in"), s1('D16'); b = Tuval(S); b.save(); kamera(b, lerp(960, 1080, sm(t, k3-.2, e+1)), 560, 1.0+.09*sm(t, a, e+1.6)); sakla(b, 'tekt', _tekt, 1.15); is_ = sm(t, k1-.4, k1+.8); ba = sm(t, k2-.1, k2+1.5)*(1-sm(t, k3-.4, k3+.9)); hu = sm(t, k3-.5, k3+.9)
    b.yika(daire(890, 905, 330, 34), SEPYA, .6, 12); tahtk(b, 890, 660, 1.5); isik_(b, 890, 520, 620, rgb('ffe2a0'), .22+.42*is_*(1-.5*hu)); ad = sm(t, k1, k1+1.6); kisi(b, lerp(290, 395, ad), 330+nef(t), .62, 1, 'mus', dict(bak=(lerp(.8, .9, is_), -.15*is_-.1*hu), gul=.05, huz=.15+.5*ba, goz=goz_kirp(t, 3)), sag=dict(b=(90, 500), a=.15), alt='ayak', yur=.6*math.sin(ad*math.pi), faz=t*5, golge=(20, 14, .4, 18))
    if hu > 0: b.kat(hu); kisi(b, 1520, 262+nef(t, 2), .70, -1, 'hur', dict(bak=(.75, .05), huz=.55, gul=-.25, goz=goz_kirp(t, 6)), alt='ayak', golge=(20, 14, .4, 18)); b.restore()
    for i, (k, x, y, s) in enumerate((('selim', 1345, 352, .60), ('bay', 1705, 366, .59))):
        if ba > 0: y0 = 1060-640*ba; r = rg(61+i); [b.yika(daire(x+float(r.uniform(-70, 70)), y0+float(r.uniform(0, 1))*(1060-y0), float(r.uniform(50, 105)), float(r.uniform(60, 130))), rgb('17131d'), .9*min(1, ba*2), 18) for _ in range(int(22*ba)+4)]
        b.kat(1-.93*sm(ba, .25, .95)); kisi(b, x, y+nef(t, i+1), s, -1, k, dict(bak=(lerp(.8, .4, hu), lerp(-.1, .1, ba)), gul=.05-.3*ba, huz=.6*ba+.2*hu, goz=goz_kirp(t, 5+i)), sag=dict(b=(70, 500), a=.2), alt='ayak', golge=(18, 12, .4, 16)); b.restore()
    if hu > 0:                                                                             # kolları iki oğlunun önünde
        b.kat(hu)
        for yn, hx, hy in ((-1, 1300, 610), (1, 1746, 618)): b.save(); b.tasi(1520, 262); b.olc(.70*yn, .70); w = ((hx-1520)/.70*yn, (hy-262)/.70); yen(b, (100, 262), (210, 430), w, 118, 64, GIY['hur'][0], GIY['hur'][1](), .95, tohum=7, kol_agzi=KUM); el(b, *w, .25, .98, 'dur', 1, KISI['hur']['ten']); b.restore()
        b.restore()
    b.restore(); return b, dict(isik=960, doy=.55)
# ---- D13: boş kâğıt
def _gecesar(b):
    b.boya(tum(), rgb('8b8fa0')); r = rg(301)
    for y in range(-80, 1200, 96):
        for x in range(-160+(y//96 % 2)*104, 2080, 208): q = egri([(x, y, 's'), (x+202, y-3, 's'), (x+204, y+90, 's'), (x+2, y+92, 's')]); b.boya(q, kar(rgb('9a9cab'), rgb('7c7f92'), float(r.random()))); b.tel(q, MUREKKEP, 3.2, .45)
    u = dik(-100, -100, W+100, 70); b.boya(u, rgb('5d6a80')); b.kontur(u, 6, en=90); [b.kontur(dik(-60+120*i, -100, 60+120*i, 64), 4, en=60) for i in range(17)]; q = kemer(770, 1310, 150, 900, .5); b.boya(q, rgb('4a5470')); b.desen(q, bulut(rgb('7f88a4')), 0, 0, 1.1); b.kontur(q, 7, en=80)
def geceler(t, S):
    """Dışarıdan: yüksek duvarda tek ışıklı pencere. Geceler geçer, içeride bir gölge gidip gelir; sonra ışık söner. İçerisi görünmez."""
    a, e = s0('D13')-1., kel('D13', 'Ondan')-.5; b = Tuval(S); b.save(); kamera(b, 1000, 540, lerp(1.0, 1.16, sm(t, a, e+.6))); sakla(b, 'gecesar', _gecesar, 1.18); ic = kemer(824, 1256, 226, 892, .5); N = 3.; q = ln(t, a, e-1.4)*N; f = q % 1 if q < N else 1.; gun = math.sin(min(1, max(0, (f-.62)/.38))*math.pi) if q < N-.4 else 0.; so = 1-sm(t, e-1.0, e-.35); lo = so*(1-.75*gun)*(1+.03*math.sin(t*9)+.03*math.sin(t*23))
    b.boya(ic, rgb('3a3446')); b.kat(max(0, min(1, lo))); b.boya(ic, rgb('f2c878'), ton=(0, 226, 0, 892, rgb('dc9a4c'))); b.restore(); b.save(); b.kirp(ic); i = int(min(N-1, q)); x = [lerp(700, 1380, sm(f, 0, .8)), lerp(1400, 680, sm(f, 0, .8)), lerp(700, 1060, sm(f, 0, .55))][i]; b.kat(.90*max(.0, so*(1-gun))); sirtk = topla([egri([(x-30, 560), (x-52, 500), (x-90, 478), (x-106, 424), (x-78, 366), (x-32, 346), (x-26, 300), (x+4, 288), (x+32, 300), (x+36, 346), (x+82, 368), (x+108, 426), (x+92, 480), (x+56, 502), (x+34, 560)]), egri([(x-60, 556), (x+60, 556), (x+150, 620), (x+184, 1000), (x-184, 1000), (x-150, 620)])]); b.yika(sirtk, rgb('2a1a1e'), 1., 5); b.restore()
    [b.hat(firca([(824+54*j, 200), (824+54*j, 900)], 7, uc=(1, 1), us=.05), rgb('3a2c30')) for j in range(1, 8)]; [b.hat(firca([(810, 226+74*j), (1270, 226+74*j)], 7, uc=(1, 1), us=.05), rgb('3a2c30')) for j in range(1, 9)]; b.restore(); b.kontur(ic, 7, en=80); isik_(b, 1040, 560, 760, rgb('ffcf86'), .34*lo); b.yika(skia.Op(dik(-200, -200, W+200, H+200), ic, skia.kDifference_PathOp), rgb('1e2138'), lerp(.56, .10, gun)+.16*(1-so), 3); isik_(b, 1040, 640, 420, rgb('ffcf86'), .30*lo); mx = lerp(-200, 2100, f); b.yika(egri([(mx-420, -200), (mx+120, -200), (mx-200, 1300), (mx-760, 1300)]), rgb('c9d2e6'), .16*(1-gun)*so, 60); b.restore(); return b, dict(isik=1040, doy=.68)
def _bos(b):
    b.boya(tum(), rgb('6b4a52')); k = dik(-100, -100, W+100, H+100); b.boya(k, rgb('6a4630')); [kivrim(b, [(-100, 40+120*i), (700, 60+120*i), (1400, 32+120*i), (W+100, 56+120*i)], 5, a=.35, uc=(.6, .6)) for i in range(9)]; kagit(b, 960, 560, 1180, 860, -.02, rgb('efe4c9'), altin_=True)
def bos(t, S):
    """Boş kâğıt, kurumuş kalem. Sabah ışığı üstünden geçer, satır yoktur."""
    a, e = kel('D13', 'Ondan')-.5, s1('D13')+1.; b = Tuval(S); u = ln(t, a, e+1.); b.save(); kamera(b, 960, 560, 1.0+.08*u); sakla(b, 'bos', _bos, 1.1); b.save(); b.tasi(1040, 560); b.don(-.34); b.yika(firca([(-330, 26), (0, 18), (330, 30)], 20), SEPYA, .5, 8); kalem(b, -330, 0, 0, 1.25) if 0 else None; p = egri([(-340, 0, 's'), (-262, -11), (320, -13, 's'), (330, 12, 's'), (-262, 11)]); b.boya(p, rgb('b98a4a')); b.yika(dik(-262, 2, 326, 13), SEPYA, .5, 4); b.kontur(p, 4, en=60); b.boya(egri([(-340, 0, 's'), (-270, -10), (-270, 10)]), MUREKKEP); [b.boya(dik(v, -12, v+9, 12), rgb('8a5a30')) for v in (-60, 120)]; b.restore(); [b.boya(daire(*q), MUREKKEP) for q in ((716, 690, 9), (700, 712, 4))]
    gx = lerp(-900, 1500, u); b.yika(dik(-200, -200, W+200, H+200), rgb('1e2138'), .30); [b.yika(egri([(gx+230*j, -200), (gx+150+230*j, -200), (gx-170+230*j, 1300), (gx-320+230*j, 1300)]), rgb('fff0c8'), .36, 16) for j in range(4)]; b.restore(); return b, dict(isik=lerp(300, 1500, u), doy=.5)
k_ = kel
PLAN = [('kis', s0('D01')-2.4, kis, dict(sure=1.8, x=960, y=100)), ('hasta', s0('D15')-.9, hasta, None), ('akin', s0('D02')-.8, akin, None), ('elleri', s0('D03')-.9, elleri, None), ('altinlar', s0('D04')-.7, altinlar, None), ('elbak', s0('D05')-.9, elbak, None), ('babamdan', s0('D06')-1.0, babamdan, None), ('damla', s0('D07')-1.1, damla, None), ('kusyol', k_('D07', 'Asker')-.3, kusyol, dict(sure=.9, x=760, y=640)), ('hasa', s0('D08')-.9, hasa, None), ('oyun', s0('D10')-1.0, oyun, dict(sure=1.3, x=1000, y=400)), ('yarim', s0('D11')-.9, yarim, None), ('sahte', s0('D12')-.8, sahte, dict(sure=1.1, x=500, y=540)), ('tektaht', s0('D16')-.7, tektaht, None), ('geceler', s0('D13')-1.0, geceler, None), ('bos', k_('D13', 'Ondan')-.5, bos, None)]
