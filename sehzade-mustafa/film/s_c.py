"""C: Sivas. Filmin en aydınlık yeri: bir el öpülür, öbür el havada bekler."""
from ortak import *
from s_b import levha, tepeler, DB_, GOK1, GOK2, KISI, GIY
def altin_gok(b, x0=-400, x1=2400, y1=700, a=1.):
    """Minyatürün altın göğü; üstünde ak-mavi bulutlar."""
    b.altin(dik(x0, -400, x1, y1), .80*a)
def kilic(b, x, y, a=0., s=1.):
    """Kınında kılıç; (x,y) balçak. Kın +x yönünde hafif kavisli."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); p = egri([(0, -13, 's'), (160, -10), (330, 12), (470, 62, 's'), (462, 84), (320, 42), (150, 18), (0, 15, 's')]); b.boya(p, rgb('3a2a30')); b.kontur(p, 4.4); [(lambda q: (b.altin(q), b.tel(q, MUREKKEP, 2.4)))(egri([(u, -14+v, 's'), (u+34, -13+v*1.15, 's'), (u+34, 19+v*1.15, 's'), (u, 17+v, 's')])) for u, v in ((52, 0), (226, 8), (396, 42))]; k = egri([(-8, -12), (-70, -10), (-112, -22), (-128, 2), (-104, 20), (-66, 12), (-8, 13)]); b.boya(k, rgb('7a4e30')); b.kontur(k, 4.2); q = egri([(-14, -46), (4, -48), (8, 0), (4, 48), (-14, 46), (-10, 0)]); b.altin(q); b.kontur(q, 4.); b.altin(daire(-112, 0, 9)); b.restore()
# ---- C01
def _sivas(b):
    d = dik(-400, -300, 3100, 900); altin_gok(b, -400, 3100, 640); dag(b, 81, 430, 110, rgb('a9b9cc'), rgb('e9e6da'), 1400, 2., x0=-400, x1=3000); dag(b, 82, 520, 120, LILA, rgb('ead9dc'), 1400, 2., x0=-400, x1=3000); dag(b, 83, 610, 60, rgb('a9bb84'), rgb('dfe0ae'), 1400, 1., 90, x0=-400, x1=3000)
    ordugah(b, 8, 640, 1000, 62, .18, .62, renk_=(LAL, GOK, ZUMRUT, SAFRAN, SOMON, LILA, KUM, LACIVERT), bos=lambda x, y: abs(x-1560) < 330 and y > 690, x0=640, x1=2560); cadir(b, 1560, 930, 1.35, LAL, cintemani(LAL), tepe=True, buyuk=True, ac=0)
    [bulut_(b, *q, cc=LACIVERT) for q in ((420, 130, 1.3), (1180, 90, 1.1), (1900, 180, 1.4))]
def _tepe(b): p = egri([(-400, 1500, 's'), (-400, 640), (-100, 690), (200, 760), (480, 870), (800, 980), (1100, 1100), (1200, 1500, 's')]); b.boya(p, CAGLA, ton=(0, 640, 0, 1200, rgb('c9cf8c'))); b.kontur(p, 6, en=90); r = rg(77); [ot_(b, float(x), 700+.34*max(0, float(x))+float(r.uniform(30, 260)), float(r.uniform(.8, 1.4)), r) for x in r.uniform(-60, 800, 60)]
def sivas(t, S):
    a, e = s0('C01'), s1('C01'); b = Tuval(S); u = sm(t, a-1.5, e+1.5); b.save(); kamera(b, lerp(760, 1060, u), lerp(560, 580, u), lerp(1.12, 1.0, u)); levha(b, 'sivas', _sivas, 2760, 1300, -80, -100, 1.1)
    sakla(b, 'tepe', _tepe); v = ln(t, a-.8, e+2.); x = lerp(-60, 640, v); y = lerp(718, 942, v); [atli(b, x-190-130*i, y-52-34*i, .40, 1, t*6.6+i, '_m%d' % i, [DORU, KULRENGI, YAGIZ][i], t=t, ortu=[GOK, NAR, HARDAL][i]) for i in (2, 1, 0)]; b.save(); b.tasi(x, y); b.don(.16); atli(b, 0, 0, .62, 1, t*6.6, 'mus', YAGIZ, MUREKKEP, t=t, yuz=dict(bak=(.6, 0), gul=.3)); b.restore(); b.restore(); return b, dict(isik=lerp(300, 1700, ln(t, a-1, e+2)))
for _i, _c in enumerate((rgb('7f9a86'), rgb('a5705a'), rgb('6d7f8f'))): KISI['_m%d' % _i] = dict(KISI['asker'], en=4-6*_i, burun=3*_i); GIY['_m%d' % _i] = (_c, None, KUM, None, NAR)
# ---- C02: kılıç, perde
def _otag(b): d = dik(-100, -100, W+100, H+100); b.boya(d, LAL); b.desen(d, cintemani(LAL), 0, 0, 2.3); [b.yika(egri([(x-16, -100), (x+44, -100), (x+60, H+100), (x-6, H+100)]), MUREKKEP, .42, 16) for x in range(60, 2000, 230)]; [kivrim(b, [(x, -100), (x+10, 500), (x+22, H+100)], 5, a=.6) for x in range(60, 2000, 230)]
def kilicb(t, S):
    a, e = s0('C02'), kel('C02', 'Sonra'); k = kel('C02', 'kılıcını'); b = Tuval(S); b.save(); kamera(b, 960, 540, 1.0+.05*sm(t, a-1, e)); sakla(b, 'otag', _otag); v = sm(t, k-.3, k+1.5); w = sm(t, k+1.7, k+2.6)
    b.save(); b.tasi(720, 380); b.olc(1.5); g = egri([(-230, -400), (190, -400), (230, 0), (215, 180), (260, 600), (-260, 600), (-215, 180), (-236, 0)]); b.save(); b.tasi(50, 30); b.yika(g, SEPYA, .5, 30); b.restore(); kumas(b, g, AK, cintemani(AK, rgb('efe8da')), .95); i_ = egri([(-10, -400), (46, -400), (44, 0), (60, 600), (-6, 600)]); b.boya(i_, rgb('fbf7ee')); kivrim(b, [(-10, -400), (-4, 0), (-10, 600)], 5); kivrim(b, [(46, -400), (44, 0), (62, 600)], 5); q = egri([(-226, 60), (0, 92), (226, 58), (224, 150), (0, 186), (-224, 150)]); kumas(b, q, rgb('f0e9da'), None); [kivrim(b, [(-220, 78+20*j), (0, 110+19*j), (220, 78+20*j)], 3, a=.6) for j in range(4)]; b.restore()
    kx, ky = lerp(640, 1060, v), lerp(560, 640, v); ka = lerp(.95, .05, v); kilic(b, kx, ky+10*math.sin(t*1.5)*v, ka, 1.45) if w < .99 or 1 else None
    b.save(); b.tasi(kx, ky); b.olc(1.55); yen(b, (-360, -360), (-330, -40), (-104, 2), 170, 84, AK, None, .95, tohum=6, kol_agzi=AK); el(b, -110, 2, .1, 1.05, 'tut', 1, KISI['mus']['ten']); b.restore()
    if t > k+.2: u = sm(t, k+.2, k+1.5); b.save(); b.tasi(lerp(2300, 1500, u), lerp(900, 742, u)); b.olc(-1.5, 1.5); [(yen(b, (-560, 260+130*j), (-330, 190+60*j), (-96, 10), 160, 80, HARDAL, lale(NAR, ZUMRUT, HARDAL), .95, tohum=8+j, kol_agzi=KUM), el(b, -102, 8, -.1, 1.05, 'ver', 1, KISI['kapici']['ten'])) for j in (0,)]; b.restore()
    b.restore(); return b, dict(isik=900)
def perdeac(t, S):
    """Arkasından: eli perdeyi yana çeker, içeriden ışık gelir."""
    a, e = kel('C02', 'Sonra'), s1('C02'); u = sm(t, a+.45, e+.5); b = Tuval(S); b.boya(tum(), rgb('f2d48a')); isik_(b, 1000, 560, 900, AK, .6); b.save(); kamera(b, 960, 540, 1.0+.14*sm(t, a, e+.8)); xk = lerp(628, 1290, u); b.yika(dik(xk-90, -120, xk, H+120), MUREKKEP, .35*u, 30); perde(b, xk, 2160, -120, H+120, LAL, cintemani(LAL), .15+1.2*u*(1-u), .25*u, 9, t, w=6); d = dik(-100, -100, 620, H+100); b.boya(d, LAL); b.desen(d, cintemani(LAL), 0, 0, 2.); b.yika(d, MUREKKEP, .35); b.kontur(d, 6, en=80)
    hx = (lerp(1180, xk+30, u)-800)/1.35; sirt(b, 800, 400, 1.35, alt='yok', kol=(hx-70*u, lerp(480, 215, u), 'tut', lerp(.3, -.12, u), (lerp(300, 300, u), lerp(470, 400, u))), D=cintemani(AK, rgb('efe8da'))); b.restore(); return b, dict(isik=1200)
# ---- C03: el
def _ic(b):
    d = dik(-100, -100, W+100, H+100); b.boya(d, rgb('b4402c')); b.desen(d, karanfil(SAFRAN, rgb('8fb08a')), 0, 0, 2.); b.yika(d, SEPYA, .2); [(b.boya(dik(x, -100, x+34, H+100), SAFRAN), b.desen(dik(x, -100, x+34, H+100), nokta(NAR, 30), x, 0, .9), b.kontur(dik(x, -100, x+34, H+100), 4.5, en=90)) for x in (250, 930, 1610)]; q = dik(-100, 900, W+100, H+100); b.boya(q, LACIVERT); b.desen(q, saz(rgb('d9a25a'), LAL), 0, 880, 1.7); b.kontur(dik(-100, 896, W+100, 920), 5, en=80); isik_(b, 200, 300, 900, a=.35)
def elop(t, S):
    """İki kişi, iki el. op: el öpülür · al: alna değer · in_: eller iner, bırakmaz · om: babanın öbür eli kalkar, havada bekler · ko: konar."""
    a = s0('C03'); uz = sm(t, a-.2, a+1.1); op = sm(t, kel('C03', 'Mustafa')-.4, kel('C03', 'öptü')+.1); al = sm(t, s1('C03')+.6, s1('C03')+1.6); in_ = sm(t, s1('C03')+2.5, s1('C03')+3.5); om = sm(t, s1('C03')+3.0, s1('C03')+4.3); ko = sm(t, s1('C03')+5.5, s1('C03')+6.0); b = Tuval(S); g = sm(t, s1('C03')+1.6, s1('C03')+4.4); b.save(); kamera(b, lerp(930, 800, g), lerp(560, 560, g), lerp(1.04, 1.45, g)); sakla(b, 'ic', _ic, 1.3)
    b.save(); b.tasi(1080, 690); b.olc(1.25); o = egri([(-60, 60), (330, 40), (540, 60), (560, 420), (-90, 420)]); b.boya(o, NAR); b.desen(o, nokta(None, 34), 0, 0, 1.3); b.kontur(o, 6); b.restore()          # sedir
    L3 = lambda p, q, r, w: tuple(lerp(lerp(lerp(w[i], p[i], op), q[i], al), r[i], in_) for i in (0, 1)); hx, hy = L3((772, 664), (806, 560), (800, 872), (800, 770)); x0, y0 = lerp(980, hx, uz), lerp(830, hy, uz)
    M = (600, lerp(452, 500, op)+nef(t)); fm = lambda X, Y: ((X-M[0])/1.22, (Y-M[1])/1.22-128+150); f = lambda X, Y: (-(X-1150)/1.28, (Y-400)/1.28-128+150)
    kisi(b, *M, 1.22, 1, 'mus', dict(bak=(lerp(.7, .5, op), lerp(-.5, .9, op)), goz=lerp(1., .10, op), gul=.1+.25*op, huz=.3+.3*al), egil=lerp(.1, 1.75, op)+.35*al*(1-in_)-.3*in_, alt='bagdas', golge=(-30, 26, .42, 24))
    kisi(b, 1150, 400+nef(t, 1), 1.28, -1, 'baba', dict(bak=(lerp(.5, .75, op), lerp(.5, .95, op)), goz=goz_kirp(t, 2), gul=lerp(.1, .3, op), huz=.45*g), egil=.5*op+.3*g, sol=dict(b=f(x0, y0), a=lerp(.3, -.02+.25*al*(1-in_)+.35*in_, uz), p='uzat'), golge=(36, 26, .42, 24))
    tu = sm(t, a+.5, a+1.3); b.save(); b.tasi(*M); b.olc(1.22); b.tasi(0, 128-150); w = fm(lerp(640, hx-64, tu), lerp(940, hy+62, tu)); yen(b, (-134, 244), (-96, 430), w, 128, 66, AK, cintemani(AK, rgb('efe8da')), .95, tohum=7, kol_agzi=rgb('fbf7ee')); el(b, *w, lerp(.1, -.55, tu), 1.02, 'ver', 1, KISI['mus']['ten']); b.restore()
    if om > 0 or 1:                                                                        # öbür el: kucakta durur, kalkar, bekler, omza konar
        x1, y1 = lerp(1040, 886, om), lerp(850, 560, om)+lerp(0, 168, ko)+5*math.sin(t*2.3)*om*(1-ko); b.save(); b.tasi(1150, 400); b.olc(-1.28, 1.28); b.tasi(0, 128-150); w = f(x1, y1); yen(b, (-134, 244), (lerp(-170, -60, om), lerp(430, 330, om)), w, 128, 66, LAL, DB_(), .95, tohum=7, kol_agzi=rgb('d8c49a')); el(b, *w, lerp(.2, lerp(.10, .42, ko), om), 1.02, 'uzat', 1, KISI['baba']['ten']); b.restore()
    b.restore(); return b, dict(isik=lerp(400, 900, g))
def yuzc(t, S):
    """C04: öpen adamın yüzü; omzunda babasının eli."""
    a, e = s0('C04'), s1('C04'); b = Tuval(S); b.save(); kamera(b, 940, 500, lerp(1.0, 1.1, sm(t, a-1, e+1.5))); b.save(); b.tasi(-400, -160); b.olc(1.6); sakla(b, 'ic', _ic, 1.3); b.restore(); ac = sm(t, a-.2, a+1.); gz = lerp(.1, .95, ac)*goz_kirp(t, 4)
    kisi(b, 900, 480+nef(t)*1.6, 1.95, 1, 'mus', dict(bak=(.55, lerp(.5, -.5, sm(t, a+.8, a+2.))), goz=gz, gul=lerp(.2, .55, sm(t, kel('C04', 'Yıllardır'), e)), huz=.55), egil=lerp(.7, -.35, ac), golge=(-50, 30, .42, 32)); b.save(); b.tasi(1120, 850+nef(t)*2); b.olc(-1.9, 1.9); yen(b, (-420, -80), (-300, -30), (-96, 2), 190, 92, LAL, DB_(), .95, tohum=8, kol_agzi=rgb('d8c49a')); el(b, -102, 0, .12, 1.05, 'uzat', 1, KISI['baba']['ten']); b.restore(); b.restore(); return b, dict(isik=lerp(500, 1200, sm(t, a, e)))
# ---- C05: kitaptaki resim
def _masa2(b): b.boya(tum(), LACIVERT); d = dik(-100, -100, W+100, H+100); b.desen(d, saz(rgb('c99a4a'), LAL), 0, 0, 2.2); b.yika(d, MUREKKEP, .35)
def kitapr(t, S):
    """Kitabın yaprağı çevrilir; ortada o günün resmi, kendi çizgimizle."""
    a, e = s0('C05'), s1('C05'); b = Tuval(S); z = lerp(.92, 1.16, sm(t, a-1, e+2.)); b.save(); kamera(b, 960, 560, z); sakla(b, 'masa2', _masa2); [b.boya(q, c) or b.kontur(q, 5) for q, c in ((dik(330, 40, 1590, 1080, 14), rgb('7a2a22')), (dik(350, 50, 1570, 1066, 6), rgb('eadbb8')))]; p = dik(372, 58, 1548, 1054, 4); b.boya(p, rgb('f2e4c4')); b.altin(dik(520, 120, 1400, 1000), 1., 14); b.tel(dik(508, 108, 1412, 1012), MUREKKEP, 3); b.tel(dik(532, 132, 1388, 988), LACIVERT, 5); b.save(); b.kirp(dik(534, 134, 1386, 986))
    k = ('elop_r', b.S)
    if k not in SAK: q = elop(s1('C03')+.4, S); SAK[k] = [i.withDefaultMipmaps() for i in q[0].resim()[:1]]+[q[0].yu[1].makeImageSnapshot().withDefaultMipmaps()]
    b.save(); b.tasi(470, 290); b.olc(.60); b.boya(dik(-200, -400, 2200, 1400), rgb('b4402c')); b.koy(SAK[k], 0, 0, S); b.restore(); d = dik(534, 134, 1386, 330); b.altin(d, .9); [cadir(b, x, 332, .5*s, c, tepe=True) for x, s, c in ((620, .8, GOK), (800, 1., LAL), (1010, 1.35, ZUMRUT), (1230, 1., SAFRAN), (1340, .8, LILA))]; h = dik(534, 860, 1386, 986); b.boya(h, CAGLA); r = rg(9); [ot_(b, float(r.uniform(540, 1380)), float(r.uniform(890, 980)), 1.1, r) for _ in range(40)]; b.tel(h, MUREKKEP, 4); b.restore()
    u = sm(t, a-1.0, a+.9)
    if u < 1: w = math.cos(u*math.pi); x0 = 372; x1 = 372+1176*w; q = egri([(x0, 58, 's'), (x1, 58-60*math.sin(u*math.pi), 's'), (x1, 1054-60*math.sin(u*math.pi), 's'), (x0, 1054, 's')]); b.boya(q, rgb('eedfbd')); b.yika(q, SEPYA, .25*math.sin(u*math.pi)); b.kontur(q, 4)
    b.restore(); return b, dict(isik=lerp(400, 1500, sm(t, a, e+1)))
# ---- C06: iki at, iki gölge
def _ayri(b): altin_gok(b, -400, 3700, 700); dag(b, 91, 470, 120, rgb('a9b9cc'), rgb('e9e6da'), 1400, 2., x0=-400, x1=3700); dag(b, 92, 590, 100, rgb('e0b48a'), rgb('f2dfb8'), 1400, 1.6, 30, x0=-400, x1=3700); q = dik(-400, 700, 3700, 1500); b.boya(q, rgb('c9cf8c'), ton=(0, 700, 0, 1080, CAGLA)); b.kontur(dik(-400, 698, 3700, 1500), 5, en=120); r = rg(13); [ot_(b, float(r.uniform(-300, 3500)), float(r.uniform(740, 1070)), float(r.uniform(.7, 1.3)), r) for _ in range(120)]
def ayri(t, S):
    """Yan yana; sonra biri durur, öbürü gider. Kadraj duranla kalır, rengi çekilir."""
    a, e = s0('C06'), s1('C06'); b = Tuval(S); k = kel('C06', 'Sonra'); dur = sm(t, k-.3, k+1.); cz = sm(t, kel('C06', 'Üç yıl')-.4, e+.8); y_ = lambda q: 150*(min(q, k)-a+1.5)+75*(1-math.exp(-max(0, q-k)*2)); d = max(0, t-k); g = 46*d+62*d*d; b.save(); kamera(b, lerp(960, 1010, dur), 560, lerp(1.10, .94, sm(t, k, e+1))); b.save(); b.tasi(-y_(t), 0); levha(b, 'ayri', _ayri, 3600, 1280, -80, -100); b.restore()
    for x, y, c in ((1060+g, 984, 0), (800, 1012, 1)): b.save(); b.tasi(x, y); b.yika(egri([(-240, 10), (-330, 60), (-420, 96), (-120, 100), (120, 84), (250, 10)]), SEPYA, .5, 12); b.restore()
    atli(b, 1060+g, 984, 1.10, 1, t*6.2, 'baba', KULRENGI, rgb('5a524a'), t=t, ortu=ZUMRUT, yuz=dict(bak=(lerp(-.8*sm(t, a, a+1), .5, sm(t, k-.6, k)), .1), gul=.4*(1-dur))); atli(b, 800, 1012, 1.10, 1, min(t, k+.6)*6.2+1.2, 'mus', YAGIZ, MUREKKEP, 1-dur, t=t, yuz=dict(bak=(.8, 0), gul=.5*(1-dur)-.15*cz, goz=goz_kirp(t, 4))); b.restore(); return b, dict(isik=1100, doy=lerp(1., .26, cz))
k_ = kel
PLAN = [('sivas', s0('C01')-1.5, sivas, dict(sure=1.8, x=1100, y=760)), ('kilicb', s0('C02')-.9, kilicb, None), ('perdeac', k_('C02', 'Sonra')-.1, perdeac, None), ('elop', s0('C03')-.75, elop, None), ('yuzc', s0('C04')-.5, yuzc, None), ('kitapr', s0('C05')-1.1, kitapr, None), ('ayri', s0('C06')-1.4, ayri, dict(sure=1.5, x=960, y=600, c=LACIVERT))]
