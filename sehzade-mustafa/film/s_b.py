"""B: İzin. Yol mektup olur, mektup yola döner. Atlar gider, kendisi kalır."""
from ortak import *
LV = {}
def levha(b, ad, ciz, w, h, x=0., y=0., pay=1.):
    """Ekrandan geniş durağan resim: bir kez çizilir, (x,y)'ye konur."""
    k = (ad, b.S, pay)
    if k not in LV:
        if len(LV) > 3: LV.pop(next(iter(LV)))
        S = b.S*pay; q = Tuval(S, w, h, saydam=True); q.alt = True; q.tasi(-x, -y); ciz(q); LV[k] = [i.withDefaultMipmaps() for i in q.resim()]
    b.save(); b.tasi(x, y); b.koy(LV[k], 0, 0, b.S*pay); b.restore()
GOK1, GOK2 = rgb('b9d3d6'), rgb('f3e6c4')
def tepeler(b, x1=3400, y0=-500, y1=1400, altin_=False):
    """Yazın ülkesi: üst üste binen dağlar."""
    d = dik(-400, y0, x1+400, y1); (b.altin(d, .85) if altin_ else b.boya(d, GOK1, ton=(0, 0, 0, 620, GOK2)))
    dag(b, 21, 470, 150, rgb('a9b9cc'), rgb('e9e6da'), y1, 2.2, x0=-400, x1=x1+400); dag(b, 22, 560, 170, LILA, rgb('ead9dc'), y1, 2.4, x0=-400, x1=x1+400); dag(b, 23, 660, 150, rgb('e0b48a'), rgb('f2dfb8'), y1, 2.2, 26, x0=-400, x1=x1+400)
# ---- B01: yol
YOL = [(396, 622), (452, 668), (600, 700), (566, 752), (720, 800), (980, 790), (1180, 846), (1420, 912), (1720, 900), (2050, 940), (2500, 930)]
YQ = ornek(YOL, 500)
def yer_(u): i = max(0, min(498, u*499)); j = int(i); p = YQ[j]*(1-i+j)+YQ[j+1]*(i-j); return p[0], p[1], lerp(.055, .50, sm(p[1], 600, 925)**1.1)
def _ova(b):
    tepeler(b, 2600, -100, 1180, True); dag(b, 31, 760, 70, rgb('a9bb84'), rgb('dfe0ae'), 1400, 1.2, 50, x0=-400, x1=3000); dag(b, 32, 980, 40, CAGLA, rgb('c9cf8c'), 1400, .8, 60, x0=-400, x1=3000)
    [servi(b, x, y, h) for x, y, h in ((150, 690, 170), (214, 712, 130), (760, 720, 120), (1560, 800, 190), (1650, 822, 150), (2260, 830, 200))]; saray(b, 320, 626, .74, pencere=rgb('ffe7b0')); [bulut_(b, *q) for q in ((640, 170, 1.1), (1500, 120, .9), (2150, 220, 1.2))]
def arkadas(b, x, y, s, yon, t, faz, **q): atli(b, x, y, s, yon, faz, 'anne', DORU, YAGIZ, t=t, ortu=MOR, **q)
def yol(t, S):
    a, e = s0('B01'), s1('B01'); b = Tuval(S); u = ln(t, a-.6, e+2.2); c = sm(t, a+1.5, e+1.5); x, y, s = yer_(u**.85); b.save(); kamera(b, lerp(960, max(960, x-60), c), lerp(540, 590, c), lerp(1.0, 1.22, c)); levha(b, 'ova', _ova, 2760, 1280, -80, -100, 1.15)
    cz = ln(t, a-1., e+.2); b.hat(firca(YOL, 15, uc=(.25, .5), n=140, us=.5, t=max(.02, cz), bas=(.35, .5, .8, 1., 1.)), MUREKKEP, .88)
    xa, ya, sa = yer_(max(0, u**.85-.05)); arkadas(b, xa, ya-4, sa, 1, t, t*7.5+1, yuz=dict(bak=(-.8, 0))); atli(b, x, y, s, 1, t*7.5, 'musg', YAGIZ, MUREKKEP, t=t, yuz=dict(bak=(.4, 0)))
    b.restore(); return b, dict(isik=900)
# ---- B02: yolda; arkaya bakan anne
def _yakinyol(b): tepeler(b, 3000, -100, 1200, True); dag(b, 33, 800, 60, rgb('a9bb84'), rgb('dfe0ae'), 1400, 1.4, 60, x0=-400, x1=3300)
def _on(b): dag(b, 34, 985, 26, CAGLA, rgb('c9cf8c'), 1400, 1., 90, x0=-400, x1=3300)
def yolda(t, S):
    a = s0('B02'); b = Tuval(S); k = (t-a+1)*46; b.save(); b.tasi(-k*.35, 0); levha(b, 'yakinyol', _yakinyol, 2760, 1280, -80, -100); b.restore(); b.save(); b.tasi(-k, 0); levha(b, 'on', _on, 2760, 400, -80, 880); b.restore(); z = 1+.05*sm(t, a-1, a+5); b.save(); kamera(b, 900, 560, z)
    g = sm(t, a+.8, a+1.5)*(1-sm(t, a+3.0, a+3.8)); atli(b, 1180, 1030, 1.42, 1, t*6.4, 'musg', YAGIZ, MUREKKEP, t=t, yuz=dict(bak=(.5-.2*g, .1), gul=.1, goz=goz_kirp(t, 3)), kulak=.15*math.sin(t*1.7)); atli(b, 560, 1052, 1.36, 1, t*5.5+2.6, 'anne', DORU, YAGIZ, t=t, ortu=MOR, yuz=dict(bak=(lerp(.5, -1., g), .1), gul=-.35, huz=.5, goz=goz_kirp(t, 6))); b.restore()
    return b, dict(isik=lerp(700, 1200, sm(t, a-1, a+5)))
# ---- B02b: pencere. Yeni aile, uzaklaşan ak nokta
KISI['k1'] = dict(KISI['musc'], serpus='akc', renk=SAFRAN, sarikr=rgb('e6c58a'), goz=rgb('4a5a3a'), en=6); KISI['k2'] = dict(KISI['musc'], serpus='akc', renk=GOK, sarikr=rgb('b9c9c4'), goz=rgb('3a2617'), en=14, burun=-14); GIY['k1'] = (ZUMRUT, lambda: nokta(SAFRAN), KUM, None, NAR); GIY['k2'] = (SOMON, lambda: nokta(AK), KUM, None, LACIVERT)
def _penc(b):
    b.boya(tum(), rgb('d9c49a')); d = dik(-100, -100, W+100, H+100); b.desen(d, karanfil(rgb('b8504a'), rgb('8a9a6a')), 20, 20, 1.5, a=.55); q = kemer(640, 1300, 70, 800, .5); b.boya(q, LACIVERT); b.desen(q, bulut(), 0, 0, 1.1); b.kontur(q, 7, en=80); i = kemer(710, 1230, 150, 800, .5); b.save(); b.kirp(i); b.boya(i, GOK1, ton=(0, 150, 0, 620, GOK2)); dag(b, 21, 430, 90, rgb('a9b9cc'), rgb('e9e6da'), 1000, 1.2); dag(b, 23, 540, 90, rgb('e0b48a'), rgb('f2dfb8'), 1000, 1.2, 20); dag(b, 31, 640, 50, rgb('a9bb84'), rgb('dfe0ae'), 1000, .8, 40); b.hat(firca([(860, 800), (930, 720), (1060, 690), (990, 640), (1090, 600), (1180, 574)], 15, uc=(1., .15)), MUREKKEP, .85); servi(b, 780, 740, 170); b.restore(); b.kontur(i, 7, en=80)
    k = dik(-100, 800, W+100, 842); b.boya(k, SAFRAN); b.kontur(k, 5, en=80); h = dik(-100, 842, W+100, H+100); b.boya(h, NAR); b.desen(h, saz(rgb('d9a25a'), LACIVERT), 0, 830, 1.5); b.yika(d, SEPYA, .16)
def pencere(t, S):
    a = kel('B02', 'Babasının'); e = s1('B02'); b = Tuval(S); b.save(); kamera(b, 970, 520, 1.02+.08*sm(t, a-.5, e+1.6)); sakla(b, 'penc', _penc, 1.1); v = ln(t, a-.6, e+1.8); P = ornek([(990, 640), (1060, 612), (1110, 594), (1180, 574)], 60); q = P[int(v*59)]; atli(b, q[0], q[1]-22*(1-.4*v), .16*(1-.4*v), 1, t*1.6, 'mus', YAGIZ, t=t)
    dn = sm(t, e+.1, e+.9); ku = sm(t, a+.6, a+1.6); kisi(b, 420, 420+nef(t), 1.16, 1, 'baba', dict(bak=(lerp(.55, .9, dn), lerp(.75, -.05, dn)), gul=lerp(.75, .1, dn), goz=goz_kirp(t, 2)), sol=dict(b=(310, 342-20*ku), a=-.3, p='uzat'), sag=dict(b=(120, 500), a=.05), golge=(46, 26, .42, 24), egil=.5*(1-dn))
    b.yika(egri([(1330, 1000), (1400, 640), (1500, 330), (1640, 250), (1760, 420), (1860, 1000)]), SEPYA, .34, 26)
    kisi(b, 800, 640+nef(t, 2)-10*abs(math.sin(t*3.4))*(1-dn), .80, -1, 'k1', dict(bak=(.3, -.8), gul=.8, agiz=.2*abs(math.sin(t*5)), goz=goz_kirp(t, 9)), sag=dict(b=(120, 380-40*math.sin(t*3.4)), a=-.7, p='uzat'), golge=(-30, 20, .42, 20)); kisi(b, 1370, 690+nef(t, 4), .74, -1, 'k2', dict(bak=(.5, -.4), gul=.5, goz=goz_kirp(t, 12)), sag=dict(b=(60, 500), a=.3), golge=(-30, 20, .42, 20))
    kisi(b, 1620, 440+nef(t, 3), 1.10, -1, 'hur', dict(bak=(lerp(.7, .6, dn), lerp(.75, .1, dn)), gul=lerp(.55, .2, dn), goz=goz_kirp(t, 5)), sag=dict(b=(205, 404), a=.15, p='dur'), sol=dict(b=(150, 480), a=.2), golge=None, egil=.45*(1-dn))
    b.yika(daire(960, 1076, 1180, 200), MUREKKEP, .4, 30); sini(b, 960, 1092, 1180, 190); kase(b, 1090, 976, .86); buhar(b, 1090, 946, t, .3, 100); kasik(b, 700, 1000, .12, .92); kasik(b, 1400, 1006, 3.0, .92); b.restore(); return b, dict(isik=700)                       # önlerinde yeni ailenin sofrası
# ---- B03-B04: babanın mektubu; kenarda mürekkepten açılan resimler
def _kirmizi(b): b.boya(tum(), LAL); d = dik(-100, -100, W+100, H+100); b.desen(d, cintemani(LAL), 0, 0, 1.9); b.yika(d, MUREKKEP, .38); b.yika(daire(960, 540, 1200, 700), SEPYA, .3, 150)
def hokka(b, x, y, s, u):
    b.save(); b.tasi(x, y); b.olc(s); b.kat(u); p = egri([(-52, 40), (-60, 0), (-40, -28), (40, -28), (60, 0), (52, 40), (0, 50)]); b.boya(p, LACIVERT); b.desen(p, bulut(), 0, 0, .5); b.kontur(p, 4.5); q = daire(0, -30, 40, 13); b.boya(q, MUREKKEP); b.kontur(q, 4); b.altin(firca([(-54, 20), (0, 32), (54, 20)], 5, uc=(.8, .8), us=.2)); b.restore(); b.restore()
def kitap(b, x, y, s, u):
    b.save(); b.tasi(x, y); b.olc(s); b.kat(u); p = egri([(-90, 30, 's'), (-84, -44, 's'), (-20, -58), (0, -44, 's'), (20, -58), (84, -44, 's'), (90, 30, 's'), (30, 20), (0, 36, 's'), (-30, 20)]); b.boya(p, rgb('efdcb4')); b.kontur(p, 4.5); kivrim(b, [(0, -44), (0, 34)], 4); [yaziz(b, x0, x0+50, -26+15*i, 6, 40+i) for i in range(3) for x0 in (-72, 18)]; b.hat(firca([(-96, 36), (-30, 30), (0, 46), (30, 30), (96, 36)], 9, uc=(.8, .8), us=.2), NAR); b.restore(); b.restore()
def mektup(t, S):
    a, e = s0('B03'), s1('B04'); b = Tuval(S); z = lerp(1.0, 1.07, sm(t, a-1.5, e+1)); b.save(); kamera(b, 960, 540, z); sakla(b, 'kirmizi', _kirmizi); kagit(b, 900, 590, 1240, 1180, -.012, altin_=True); st = [(a+.1, a+3.2), (a+3.5, s1('B03')), (s0('B04')+.1, s0('B04')+1.5), (s0('B04')+1.6, kel('B04', 'Yakında')-.25), (kel('B04', 'Yakında')+.05, e-.15)]; uc = (1390, 250)
    for i, (p, q) in enumerate(st):
        v = ln(t, p, q)
        if v > 0: uc = yaziz(b, 560 if i < 4 else 800, 1400 if i else 1240, 230+112*i, 27, 60+i, v)
    for ad, f, x, y, s in (('Kalemin', hokka, 420, 330, 1.12), ('kitabın', kitap, 428, 690, 1.16)): u = sm(t, kel('B04', ad)-.3, kel('B04', ad)+.9); f(b, x, y, s, u) if u > 0 else None
    u = sm(t, kel('B04', 'Kalemin')-.3, kel('B04', 'Kalemin')+.9)
    if u > 0: b.kat(u); kalem(b, 350, 560, -.75, .72); b.restore()
    u = sm(t, kel('B04', 'Yakında')+.2, e)                                                   # kavuşma: satırın ucunda iki küçük kişi
    if u > 0: b.kat(u); kisi(b, 1060, 870, .30, -1, 'baba', dict(bak=(.3, .4), gul=.6), sag=dict(b=(190, 360), a=-.2, p='uzat')); kisi(b, 940, 930, .24, 1, 'musc', dict(bak=(.3, -.6), gul=.5), sag=dict(b=(150, 380), a=-.5, p='uzat')); b.restore()
    d = 1-sm(t, e+.2, e+1.); el_yazan(b, uc[0]+lerp(260, 0, d), uc[1]+lerp(140, 0, d)+3*math.sin(t*17)*(d > .9), 1.62, LAL, DB_(), rgb('d8c49a'), KISI['baba']['ten']); b.restore(); return b, dict(isik=lerp(500, 1300, sm(t, a, e)))
def DB_(): return GIY['baba'][1]()
# ---- B05-B07: gece, yazan genç
def _gece(b):
    b.boya(tum(), rgb('5d7480')); d = dik(-100, -100, W+100, H+100); b.desen(d, altigen(rgb('4f6b7c'), rgb('93a7a8'), rgb('a05a4a')), 30, 0, 1.6); k = dik(-100, 760, W+100, 800); b.boya(k, HARDAL); b.kontur(k, 5, en=80); h = dik(-100, 800, W+100, H+100); b.boya(h, NAR); b.desen(h, saz(rgb('d9a25a'), LACIVERT), 0, 790, 1.5)
    q = kemer(1420, 1800, 90, 700, .5); b.boya(q, rgb('a8743c')); b.kontur(q, 7, en=80); i = kemer(1464, 1756, 150, 690, .5); b.save(); b.kirp(i); b.boya(i, rgb('1f2a44'), ton=(0, 150, 0, 690, rgb('4a5a78'))); r = rg(5); [b.altin(daire(r.uniform(1470, 1750), r.uniform(170, 470), r.uniform(1.6, 3.6))) for _ in range(22)]; dag(b, 6, 600, 60, rgb('2c3650'), rgb('465370'), 900, .8); b.restore(); b.kontur(i, 6, en=80)
    r_ = dik(150, 180, 560, 196); [(b.boya(dik(150, y, 560, y+16), rgb('7a4e30')), b.kontur(dik(150, y, 560, y+16), 4, en=50)) for y in (330, 500)]; x = 170
    for y in (330, 500):
        x = 176
        for j in range(9): w = float(r.uniform(22, 40)); hh = float(r.uniform(84, 124)); p = dik(x, y-hh, x+w, y); b.boya(p, [LAL, ZUMRUT, LACIVERT, HARDAL, MOR, SOMON][int(r.integers(0, 6))]); b.kontur(p, 3.6, en=30); b.altin(dik(x+4, y-hh+14, x+w-4, y-hh+19)); x += w+(4 if r.random() < .8 else 26)
def rahle(b, x, y, w=560, c=rgb('8a5a36')):
    p = egri([(x-w/2, y, 's'), (x+w/2, y, 's'), (x+w/2-16, y+34, 's'), (x-w/2+16, y+34, 's')]); b.yika(daire(x, y+190, w*.55, 26), SEPYA, .6, 16); [(b.boya(q, kar(c, SEPYA, .3)), b.kontur(q, 5)) for q in (egri([(x+i*(w/2-60)-26, y+30, 's'), (x+i*(w/2-60)+26, y+30, 's'), (x+i*(w/2-40)+20, y+190, 's'), (x+i*(w/2-40)-20, y+190, 's')]) for i in (-1, 1))]; b.boya(p, c); b.kontur(p, 5, en=60)
def yazar(b, t, x, y, s, k, u, yz, sat=4, tohum=80, dur=0.):
    """Bağdaş kurmuş, rahlede yazan kişi. u: yazının ilerlemesi."""
    kisi(b, x, y+nef(t)*1.2, s, 1, k, yz, sol=dict(b=(300, 392), a=.05, p='dur'), alt='bagdas', egil=.5, golge=(-54, 20, .5, 26)); rx, ry = x+250*s, y+560*s*.80; rahle(b, rx, ry, 620*s); p = egri([(rx-210*s, ry+4, 's'), (rx+60*s, ry-26*s), (rx+230*s, ry-4*s, 's'), (rx+210*s, ry+26*s, 's'), (rx-200*s, ry+28*s, 's')]); b.boya(p, KUM); b.kontur(p, 4); i = min(sat-1, int(u*sat)); v = u*sat-i
    ux, uy = rx+(150-240*v)*s, ry+(-8+7*i)*s; [b.hat(firca([(rx+150*s, ry+(-8+7*j)*s), (rx+20*s, ry+(-13+7*j)*s), (rx+(150-240*(1 if j < i else v))*s, ry+(-8+7*j)*s)], 3.4*s, uc=(.6, .6)), MUREKKEP, .85) for j in range(i+1)]
    kx, ky = (ux-x)/s, (uy-y)/s; b.save(); b.tasi(x, y); b.olc(s); bx, by = kx-96, ky-28-60*dur; B, a_ = yen(b, (-134, 218), (-150, 410), (bx, by), 128, 66, AK if k[:3] == 'mus' else GIY[k][0], None, .95, tohum=7, kol_agzi=AK if k[:3] == 'mus' else KUM); el(b, bx+6, by+2, .28-.3*dur, 1.02, 'kalem', 1, KISI[k]['ten'], elde=lambda q: kalem(q, 112, 44, -2.3, .62)); b.restore()
def gece(t, S):
    a, e = s0('B05'), s1('B05'); b = Tuval(S); b.save(); kamera(b, 900, 560, lerp(1.0, 1.08, sm(t, a-1, e+1))); sakla(b, 'gece', _gece, 1.1); oz = sm(t, kel('B05', 'Seni')-.1, kel('B05', 'özledim')+.4)*(1-sm(t, kel('B05', 'İzin')-.1, kel('B05', 'İzin')+.5)); f = 1+.04*math.sin(t*9.)+.03*math.sin(t*23); karart(b, .66, rgb('2a2440'), [(1235, 620, 900*f, .9)]); yazar(b, t, 720, 410, 1.0, 'musg', ln(t, a-.6, e+.6)*.9, dict(bak=(lerp(.5, .9, oz), lerp(.95, -.1, oz)), gul=lerp(-.1, .15, oz), goz=lerp(.8, 1., oz)*goz_kirp(t, 4)), dur=oz); mum(b, 1230, 800, 1.3, .9, t); isik_(b, 1235, 600, 420*f, a=.30); b.restore(); return b, dict(isik=1150)
def gecey(t, S):
    """B06-B07: yüzü; 'özür dileyeyim'de kalem durur."""
    a, e = s0('B06'), kel('B07', 'Neyin'); b = Tuval(S); b.save(); kamera(b, 900, 520, lerp(1.0, 1.09, sm(t, a-.6, e+.5))); b.save(); b.tasi(-260, -120); b.olc(1.45); sakla(b, 'gece', _gece, 1.1); b.restore(); f = 1+.04*math.sin(t*9.)+.03*math.sin(t*23); karart(b, .62, rgb('2a2440'), [(1700, 900, 1500*f, .9)]); oz = sm(t, kel('B07', 'özür')-.2, kel('B07', 'özür')+.4)
    kisi(b, 860, 470+nef(t)*1.4, 1.85, 1, 'musg', dict(bak=(lerp(.45, .8, oz), lerp(.9, .05, oz)), gul=-.25-.25*oz, huz=.25+.5*oz, goz=lerp(.72, 1., oz)*goz_kirp(t, 4), agiz=.0), egil=.6-.5*oz, golge=(-60, 20, .5, 30)); b.restore(); isik_(b, 1760, 960, 700*f, a=.38); return b, dict(isik=1300)
# ---- B07c-B09: satırın yolculuğu
def _panorama(b):
    tepeler(b, 3500, -700, 1600); dag(b, 41, 800, 110, rgb('b9a784'), rgb('e3d6a8'), 1700, 2.4, 60, x0=-400, x1=3900); dag(b, 42, 960, 60, rgb('a9bb84'), rgb('dfe0ae'), 1700, 1.6, 80, x0=-400, x1=3900); [servi(b, x, y, h) for x, y, h in ((140, 810, 200), (830, 800, 150), (1560, 800, 170), (2000, 840, 150), (2400, 800, 190), (2880, 800, 200), (3330, 820, 170))]; saray(b, 420, 800, 1.05, pencere=rgb('ffe7b0')); ev(b, 1760, 800, 1.); ev(b, 3080, 812, 1.0); [yazi(b, m, x, y, 84, renk_=MUREKKEP, a=.88) for m, x, y in (('İstanbul', 420, 884), ('Manisa', 1700, 884), ('Amasya', 3030, 896))]; [bulut_(b, *q) for q in ((900, 60, 1.2), (1900, 10, 1.), (2600, 90, 1.3))]
def ev(b, x, y, s):
    b.save(); b.tasi(x, y); b.olc(s); K = kar(KUM, SEPYA, .45)
    for x0, h, w in ((-130, 150, 260), (20, 220, 130)): p = dik(x0, -h, x0+w, 6); b.boya(p, rgb('efe0bf')); b.yika(dik(x0, -h, x0+40, 6), K, .5, 8); b.kontur(p, 4.5, en=40); c = egri([(x0-22, -h, 's'), (x0+w/2, -h-64, 's'), (x0+w+22, -h, 's')]); b.boya(c, rgb('b4553c')); b.kontur(c, 4.5, en=40)
    [(b.boya(q, rgb('4a5a70')), b.kontur(q, 3.4)) for q in (kemer(-100+62*i, -66+62*i, -112, -56, .5) for i in range(2))]; q = kemer(60, 108, -190, -128, .5); b.boya(q, rgb('ffe7b0')); b.kontur(q, 4); b.restore()
def kivil(P, v, t, gen=12., n=170, kal=7., dus=0.):
    """El yazısı gibi kıvrılan uçan satır. v: ne kadarı çizili."""
    n *= 4; Q = ornek(P, n); m = max(4, int(n*v)); d = np.gradient(Q, axis=0); d = d/(np.hypot(d[:, 0], d[:, 1])[:, None]+1e-6); N = np.stack([-d[:, 1], d[:, 0]], 1); i = np.arange(n)/4.; g = gen*(.45+.55*np.sin(i*.23+2)**2); A = g*np.sin(i*.95-t*3)+.5*gen*np.sin(i*.31+t*1.6); B = g*.9*np.cos(i*.95-t*3)*(np.sin(i*.41) > -.2); Q = Q+N*A[:, None]+d*B[:, None]; Q[:, 1] += dus*np.sin(np.pi*np.arange(n)/n)*120; w = kal*(.45+.55*np.abs(np.sin(i*.48))); w[:20] *= np.linspace(.2, 1, 20); return serit(Q[:m], w[:m]), tuple(Q[m-1])
def zarf(b, x, y, a, s=1., c=rgb('f6ead0')):
    """Rulo yapılmış, al iple bağlı mektup; satırın ucunda gider."""
    b.save(); b.tasi(x, y); b.don(a-.10); b.olc(s); p = dik(-76, -19, 72, 19, 9); b.save(); b.tasi(5, 9); b.yika(p, SEPYA, .5, 8); b.restore(); b.boya(p, c); b.yika(dik(-76, 4, 72, 19, 8), SEPYA, .35, 5); b.kontur(p, 4.6, en=40); k = egri([(-58, -18, 's'), (-52, -33), (50, -35, 's'), (58, -18, 's')]); b.boya(k, c); b.kontur(k, 4, en=30)
    for u in (-76, 72): q = daire(u, 0, 8, 18); b.boya(q, kar(c, SEPYA, .25)); b.kontur(q, 3.8, en=24); kivrim(b, [(u, -8), (u+4, 1), (u-1, 8)], 2.6)
    b.hat(firca([(-4, -36), (-1, 0), (-5, 21)], 11, uc=(1, 1), us=.1), LAL); b.boya(daire(-3, 0, 9), NAR); b.hat(firca([(-3, 6), (-16, 26), (-12, 44)], 6, uc=(1, .3)), LAL); b.hat(firca([(-3, 6), (10, 28), (14, 42)], 6, uc=(1, .3)), LAL); b.restore()
Y1 = [(1844, 640), (1700, 380), (1440, 420), (1180, 250), (900, 330), (680, 560), (500, 760)]; Y2 = [(3164, 652), (2960, 360), (2650, 430), (2340, 170), (1980, 290), (1640, 160), (1240, 310), (900, 240), (680, 520), (500, 760)]
def ucan(t, S):
    a = kel('B07', 'Neyin'); ol = kel('B08', 'Olmaz')-.1; b = Tuval(S); g = s0('B09'); w = sm(t, g-.2, g+2.6); b.save(); kamera(b, lerp(1110, 1760, w), lerp(470, 450, w), lerp(1.0, .575, w)*(1+.02*math.sin((t-a)*.3))); levha(b, 'panorama', _panorama, 3700, 2200, -100, -650, .9)
    o2 = kel('B09', 'Oradan'); o3 = kel('B09', 'Yine olmaz'); v1 = sm(t, a-.2, ol-.15); v2 = sm(t, o2-.35, o3-.1); ge = 1+.9*w
    for P, v, q0 in ((Y1, v1, ol), (Y2, v2, o3)):                                            # kapıdan döner: mektup eşiğe düşer, çizgisi solar
        dr = sm(t, q0, q0+1.2); dz = ln(t, q0+.05, q0+.55)**2; so = 1-sm(t, q0+.7, q0+2.4); kay_ = 1-sm(t, q0+2.0, q0+3.2)
        if v > .01 and kay_ > .01: p, u = kivil(P, v, t, 15*ge, kal=8.5*ge, dus=1.6*dr, n=170 if P is Y1 else 260); b.hat(p, MUREKKEP, .92*so); b.save(); b.kat(kay_); zarf(b, u[0]-26*dz*ge, u[1]+((26 if P is Y1 else -16)*dz-9*math.sin(math.pi*ln(t, q0+.55, q0+.85)))*ge, lerp(.16*math.sin(t*2.3), -.14, dz), 1.05*ge); b.restore()
    [ (lambda d: b.yika(daire(498, 770, 70+150*d, 40+90*d), MUREKKEP, .5*(1-d), 16))(ln(t, q, q+.8)) for q in (ol-.1, o3) if q < t < q+.8]
    b.restore(); return b, dict(isik=900, doy=lerp(.9, .68, sm(t, a, o3)))
# ---- B10: gölgesi dokuz yaşında
def _duvar(b): b.boya(tum(), rgb('d8a65c')); d = dik(-100, -100, W+100, H+100); b.desen(d, nokta(rgb('c08a44'), 46), 0, 0, 1.6, a=.6); k = dik(-100, 800, W+100, 836); b.boya(k, LACIVERT); b.desen(k, bulut(), 0, 800, .6); b.kontur(k, 5, en=80); h = dik(-100, 836, W+100, H+100); b.boya(h, NAR); b.desen(h, saz(rgb('d9a25a'), LACIVERT), 0, 830, 1.5)
def golge_c(b, x, y, s, t, a=.75, kas=0.):
    """Duvardaki çocuk gölgesi; elinde kalem yerine kaşık."""
    b.save(); b.tasi(x, y+2*math.sin(t*7)); b.olc(s*(1+.006*math.sin(t*11)), s); p = egri([(-118, -84), (-138, -130), (-118, -186), (-60, -214), (-22, -216), (-16, -250, 's'), (34, -250, 's'), (40, -216), (88, -206), (126, -160), (118, -112), (84, -88, 's'), (80, -50), (74, -26, 's'), (98, 2), (78, 12, 's'), (88, 24), (78, 36), (82, 50), (66, 84), (20, 98), (-4, 94, 's'), (0, 126, 's'), (62, 146), (118, 190), (150, 430), (-170, 430), (-150, 200), (-96, 150), (-52, 130, 's'), (-52, 80), (-92, 20), (-92, -60)])
    c_, s_ = math.cos(-1.32), math.sin(-1.32); ky = 208-60*kas; R = lambda u, v: (206+u*c_-v*s_, ky+u*s_+v*c_); q = [firca([(-120, 190), (40, 300), (200, 214-60*kas)], 64, uc=(.9, .7), us=.2), firca([R(-10, 0), R(150, 0)], 15, uc=(.9, .9), us=.1), egri([R(192+62*math.cos(w*.3927), 44*math.sin(w*.3927)) for w in range(16)])]
    for q_ in q: p = skia.Op(p, q_, skia.kUnion_PathOp) or p                                # üst üste binen yer koyulaşmasın
    b.yika(p, MUREKKEP, a, 7/s); b.restore()
KISI['torun'] = dict(KISI['musc'], sarikr=rgb('cdbf9f'), renk=CAGLA, burun=-9, kk=.5); GIY['torun'] = (rgb('8fa884'), lambda: nokta(rgb('e6dcb8')), KUM, None, HARDAL)
def golge(t, S):
    """Mektup yazan baba; oğlu Mehmed eski tahta atı rahlenin kenarında koşturur. Sonra duvarda öbür çocuğun gölgesi."""
    from esya import tahtaat
    a, e = s0('B10'), s1('B10'); c = kel('B10', 'Ama'); m = kel('B10', 'çocukları'); b = Tuval(S); g = sm(t, c-.1, c+1.8); z2 = sm(t, e+.1, e+1.4); b.save(); kamera(b, lerp(lerp(820, 1010, g), 960, z2), lerp(lerp(600, 520, g), 640, z2), lerp(lerp(1.22, 1.0, g), 1.22, z2)); sakla(b, 'duvar', _duvar, 1.2); f = 1+.04*math.sin(t*9.)+.03*math.sin(t*23); karart(b, .5, rgb('3a2430'), [(300, 760, 1900*f, .95)]); golge_c(b, 1500, 400, 1.16, t, .50*sm(t, c-.1, c+1.7)*(1-.4*z2), sm(t, c+1., e)); gl = sm(t, m-.75, m+.1); bk_ = sm(t, m-.25, m+.25)*(1-sm(t, c+.1, c+.7)); sl = sm(t, m+.05, m+.4)
    yazar(b, t, 600, 440, .96, 'mus', .30+.55*ln(t, a-.6, e+.8), dict(bak=(lerp(.5, .95, bk_), lerp(.95, .15, bk_)), gul=lerp(-.1, .9, bk_), goz=lerp(.8, .95, bk_)*goz_kirp(t, 4)), tohum=90, dur=.3*bk_); mum(b, 300, 930, 1.5, .7, t); isik_(b, 300, 790, 460*f, a=.34)
    if gl > 0:                                                                             # rahlenin ucunda: at koşar, rahlenin üstünde
        kos = sl*(1-.65*sm(t, c, c+1.)); hp = abs(math.sin(t*6.2)); bx0, by0 = lerp(130, 232, sm(t, m, e+1.2))+8*math.sin(t*6.2)*kos, 262-46*hp*kos
        kisi(b, lerp(1640, 1236, gl), 620+nef(t, 3)+9*abs(math.sin(gl*9)), 1.06, -1, 'torun', dict(bak=(.75, lerp(.35, .55, sl)), gul=lerp(.1, .8, sl), kas=.3*sl, goz=goz_kirp(t, 9)), egil=.35*sl, sag=dict(b=(bx0-36, by0-76), a=.80, p='kalem'), ara=lambda q: tahtaat(q, bx0+18, by0-4, 1.10, a=-.16*math.cos(t*6.2)*kos, eski=.9, golge=False), alt='bagdas', golge=(40, 24, .42, 24))
    b.restore(); return b, dict(isik=500)
def tutulan_(q, a, s): kasik(q, 90-120*s*math.cos(a), 17-120*s*math.sin(a), a, s)
# ---- B11: at
def _avlu(b): b.boya(tum(), rgb('e6d3a4')); tepeler(b, 2100, -100, 1200); dag(b, 51, 800, 40, rgb('b9c48c'), rgb('e6e2b4'), 1400, 1., 60); [servi(b, x, y, h) for x, y, h in ((190, 830, 420), (1720, 840, 360))]; q = dik(-100, 960, W+100, H+100); b.boya(q, CAGLA)
def atver(t, S):
    a, e = s0('B11'), s1('B11'); k = kel('B11', 'Ona atlar'); b = Tuval(S); u = max(0., t-k-.75); b.save(); kamera(b, 960, 540, 1.0+.04*sm(t, a-1, k)); sakla(b, 'avlu', _avlu, 1.05); x = 1160+560*u*u+120*u; kos = sm(u, .1, .8); ok = sm(t, a-.2, a+.9)*(1-sm(t, k+.35, k+.8))
    at(b, x, 1030, 1.95, 1, 9.5*u*(.5+.5*kos), KULRENGI, rgb('5a524a'), sm(u, 0, .3), kos, t=t, ortu=ZUMRUT, ortud=karanfil(SAFRAN, rgb('9cc08a')), kulak=.3*math.sin(t*1.9), goz=goz_kirp(t, 7), bas=.05*math.sin(t*1.3), kuyruk=.4*kos)
    kisi(b, 560, 470+nef(t), 1.18, 1, 'mus', dict(bak=(.85, lerp(-.1, .1, ok)), gul=lerp(.15, .55, ok)*(1-.6*sm(u, .6, 1.6)), goz=goz_kirp(t, 4)), sag=dict(b=(lerp(120, 330, ok), lerp(500, 330+14*math.sin(t*2.4), ok)), a=lerp(.1, -.25, ok), p='uzat'), golge=(40, 30, .4, 26)); b.restore(); return b, dict(isik=900)
# ---- B12: dağları aşan atlar; kapıda kalan
AT_Y = [(300, 872), (560, 800), (760, 640), (980, 520), (1160, 560), (1340, 470), (1560, 360), (1760, 330), (2000, 260)]
def _asilan(b):
    d = dik(-400, -200, W+400, H+200); b.boya(d, rgb('c3d4d2'), ton=(0, 0, 0, 620, GOK2)); dag(b, 61, 330, 120, rgb('a9b9cc'), rgb('e9e6da'), 1400, 2.); dag(b, 62, 470, 190, LILA, rgb('ead9dc'), 1400, 2.6); dag(b, 63, 640, 170, rgb('e0b48a'), rgb('f2dfb8'), 1400, 2.4, 30); dag(b, 64, 850, 90, rgb('a9bb84'), rgb('dfe0ae'), 1400, 1.4, 60); [bulut_(b, *q) for q in ((420, 130, 1.1), (1500, 90, .8))]; servi(b, 420, 930, 240)
def atlar(t, S):
    a, e = s0('B12'), s0('B13'); b = Tuval(S); b.save(); z = lerp(1.14, 1., sm(t, a-1, e-1)); kamera(b, lerp(860, 960, sm(t, a-1, e-1)), lerp(600, 540, sm(t, a-1, e-1)), z); sakla(b, 'asilan', _asilan, 1.15); Q = ornek(AT_Y, 400); r = rg(61); K = ((KULRENGI, rgb('5a524a')), (DORU, YAGIZ), (YAGIZ, MUREKKEP), (rgb('c98a4a'), rgb('6a3a20')), (rgb('e9dcc0'), rgb('a89878')), (DORU, MUREKKEP), (YAGIZ, MUREKKEP))
    for i in reversed(range(7)):
        u = (t-a+2.6-1.25*i)/8.6
        if 0 < u < 1: j = min(398, int(u*399)); p = Q[j]; d = Q[j+1]-Q[j]; s = lerp(.62, .10, u**.7); m = sm(u, .25, .7); b.save(); b.tasi(float(p[0]), float(p[1])+16*math.sin(i*2.)); b.don(.45*math.atan2(d[1], d[0])); at(b, 0, 0, s, 1, t*9+i*1.3, *K[i], 1., .9, t=t, ortu=[ZUMRUT, NAR, LACIVERT, MOR, HARDAL, LAL, ZUMRUT][i], eyer=True, kuyruk=.6, golge=u < .5); b.restore()
    kp = egri([(-300, -300, 's'), (520, -300, 's'), (520, 1400, 's'), (430, 1400, 's'), (430, 620), (370, 470), (240, 380, 's'), (110, 470), (50, 620), (50, 1400, 's'), (-300, 1400, 's')]); b.boya(kp, rgb('e9dcc0')); b.desen(kp, altigen(GOK, rgb('eef0ea'), LAL), 20, 30, 1.); b.yika(kp, SEPYA, .30); b.kontur(kp, 7, en=120); b.altin(firca([(64, 1400), (64, 625), (122, 482), (240, 400), (358, 482), (416, 625), (416, 1400)], 12, uc=(1, 1), us=.1, n=90)); b.yika(daire(240, 1096, 130, 16), SEPYA, .45, 10); sirt(b, 240, 640, .40, D=None, egil=.2); b.restore(); return b, dict(isik=1300, doy=lerp(1., .8, sm(t, e-3, e)))
# ---- B13-B14: armağanlar, birleşen gölgeler
def _meydan(b): b.boya(tum(), rgb('e3cf9c'), ton=(0, 400, 0, 1080, rgb('efe3c0'))); dag(b, 71, 470, 90, rgb('c9a27a'), rgb('ead8ae'), 640, 1.4); ordugah(b, 7, 500, 560, 9, .22, .34); q = dik(-100, 600, W+100, H+100); b.boya(q, rgb('e3cf9c'), ton=(0, 600, 0, 1080, rgb('d6bd86')))
def nesne(b, i):
    """Armağan: kese, kaftan kumaşı, hançer değil kemer, kitap."""
    j = i % 3
    if j == 0: p = egri([(146, -22), (126, 30), (150, 66), (196, 70), (226, 40), (210, -18), (200, -30, 's'), (158, -32, 's')]); b.boya(p, NAR); b.desen(p, nokta(SAFRAN, 30), 120, -20, .7); b.kontur(p, 4); q = egri([(160, -30), (142, -64), (166, -56), (180, -70), (194, -54), (218, -60), (200, -30)]); b.boya(q, NAR); b.kontur(q, 3.6); b.altin(firca([(150, -28), (180, -22), (208, -28)], 9, uc=(1, 1), us=.1)); [b.altin(daire(150+13*k, 78, 7)) for k in ()]
    elif j == 1: p = egri([(110, -24, 's'), (236, -30, 's'), (244, 22, 's'), (232, 96), (200, 92), (186, 100), (150, 90), (118, 98, 's')]); b.boya(p, MOR); b.desen(p, lale(GUL, CAGLA, MOR), 110, -20, .5); b.kontur(p, 3.8); b.altin(firca([(112, -14), (238, -20)], 7, uc=(1, 1), us=.1))
    else:                                                                                 # top kumaş
        p = dik(112, -34, 238, 32, 26); b.boya(p, GOK); b.desen(p, karanfil(AK, LACIVERT), 112, -30, .5); b.kontur(p, 4, en=40); q = daire(232, -1, 18, 32); b.boya(q, rgb('cfe0da')); b.kontur(q, 3.6, en=30); kivrim(b, [(232, -18), (241, 0), (231, 14), (224, 2), (231, -6)], 3); f = egri([(118, 28), (214, 30), (222, 66), (112, 62)]); b.boya(f, GOK); b.kontur(f, 3.6, en=30); b.altin(firca([(114, 56), (220, 60)], 7, uc=(1, 1), us=.1))
for _ad, _q in (('e_koca', dict(sac=rgb('e3ded2'), tel=rgb('a39b8e'), sakal='uzun', yas=1.05, burun=12, en=2, kk=1.5)), ('e_toy', dict(sakal='yok', biyik=0., burun=-3, en=-9, cu=-4, kk=.7, gz=1.12, ten=rgb('f3d3b4'))), ('e_iri', dict(sac=rgb('8a4a24'), tel=rgb('5c2e16'), sakal='yok', biyik=1.5, burun=5, en=18, cu=9, kk=1.4)), ('e_ince', dict(sac=rgb('2a1c16'), sakal='kisa', burun=16, en=-12, cu=7, zayif=.9, kk=1.)), ('e_kir', dict(sac=rgb('7c7266'), tel=rgb('544c42'), sakal='kisa', burun=3, en=6, yas=.5, ten=rgb('d6a57e')))): KISI[_ad] = dict(KISI['asker'], **_q)
for _ad, _c, _k in (('e_koca', rgb('7c4a44'), LACIVERT), ('e_toy', rgb('6b7a52'), HARDAL), ('e_iri', rgb('5d6b7a'), NAR), ('e_ince', rgb('8f7a58'), ZUMRUT), ('e_kir', rgb('6a5470'), HARDAL)): GIY[_ad] = (_c, None, KUM, None, _k)
def kaftan_(b, x, y, s, c, D, sv=0.):
    """İki kolun üstünde katlı yeni kaftan; ucu sarkar."""
    b.save(); b.tasi(x, y); b.olc(s); p = egri([(-104, -16, 's'), (-60, -30), (60, -32), (108, -14, 's'), (112, 26), (84+sv, 120), (60+sv, 132), (-64+sv, 128), (-96+sv, 112), (-110, 24)]); kumas(b, p, c, D, .7); kivrim(b, [(-106, 14), (0, 26), (110, 12)], 3.4); kivrim(b, [(-60, 30), (-58+sv*.6, 120)], 3.); kivrim(b, [(50, 30), (58+sv*.6, 122)], 3.); b.altin(firca([(-94+sv, 104), (0+sv, 118), (84+sv, 110)], 7, uc=(1, 1), us=.1)); b.restore()
def armagan(t, S):
    """Beş asker, beş ayrı sevinç. Sonra hepsi ona bakar."""
    a, g, e = s0('B13'), kel('B13', 'Asker onu'), s1('B13'); b = Tuval(S); K = sm(t, g-.5, e+1.3); don = sm(t, g-.2, g+.7); v = sm(t, a-.35, a+.55); b.save(); kamera(b, lerp(1010, 960, K), lerp(500, 540, K), lerp(1.30, 1.04, K)); sakla(b, 'meydan', _meydan, 1.3); isik_(b, 1500, 200, 1300, rgb('ffe2a0'), .35)
    gr = dict(alt='ayak', golge=(-20, 24, .4, 24)); gs_ = dict(alt='ayak', golge=(20, 24, .4, 24)); tt = .5+.5*math.sin(t*5.2)
    kisi(b, 236, 470+nef(t, 1), .96, 1, 'e_kir', dict(bak=(lerp(-.5, .95, don), lerp(.5, 0, don)), gul=.55, goz=goz_kirp(t, 11)), sag=dict(b=(120+14*tt, 330), a=-.5, p='ver', e=lambda q: (q.save(), q.tasi(-60, -30), nesne(q, 0), q.restore())), **gr)                                        # keseyi avucunda tartar
    kisi(b, 1716, 452+nef(t, 2), 1.0, -1, 'e_iri', dict(bak=(lerp(.2, .95, don), lerp(.8, 0, don)), gul=.95, agiz=.16*(1-don), goz=goz_kirp(t, 12)), sag=dict(b=(150, 306), a=-.35, p='ver'), sol=dict(b=(190, 330), a=-.3, p='ver', on=1), ara=lambda q: kaftan_(q, 236, 330, 1.05, MOR, lale(GUL, CAGLA, MOR), 7*math.sin(t*2.3)), **gs_)                    # yeni kumaşı kaldırıp bakar
    kisi(b, 1452, 420+nef(t, 3), .98, -1, 'e_ince', dict(bak=(lerp(-.7, .95, don), lerp(.3, .05, don)), gul=.6, goz=goz_kirp(t, 13)), egil=-.3, sag=dict(b=(60, 470), a=.2, p='dur'), **gs_)
    kisi(b, 560, 440+nef(t, 4), 1.02, 1, 'e_koca', dict(bak=(lerp(.15, .9, don), lerp(.85, -.05, don)), gul=.45, huz=.35, goz=lerp(.6, 1, don)*goz_kirp(t, 14)), egil=.3*(1-don), sag=dict(b=(92, 318), a=-.9, p='dur'), **gr)                                                   # eli göğsünde
    kisi(b, 870, 402+nef(t), 1.14, 1, 'mus', dict(bak=(.85, lerp(.35, .1, v)), gul=lerp(.3, .62, v)-.3*K, goz=goz_kirp(t, 4)), sag=dict(b=(lerp(150, 232, v), lerp(420, 372, v)), a=-.05, p='ver'), **gr)
    kisi(b, 1206, 446+nef(t, 5), 1.02, -1, 'e_toy', dict(bak=(.8, lerp(.75, -.4, sm(t, a+.4, a+1.3))), gul=lerp(.05, .85, sm(t, a+.5, a+1.4)), kas=.5*sm(t, a+.4, a+1.), goz=1.05*goz_kirp(t, 15)), egil=.35, sag=dict(b=(150, 372), a=-.1, p='ver'), sol=dict(b=(196, 388), a=-.1, p='ver', on=1), ara=lambda q: kaftan_(q, lerp(330, 232, v), 380, 1.06, GOK, karanfil(AK, LACIVERT), 5*math.sin(t*2.1)), **gs_); b.restore(); return b, dict(isik=1300, doy=lerp(1., .86, K))
k_ = kel
PLAN = [('yol', s0('B01')-1.4, yol, dict(sure=1.7, x=960, y=900)), ('yolda', s0('B02')-.8, yolda, None), ('pencere', k_('B02', 'Babasının')-.25, pencere, None), ('mektup', s0('B03')-1.1, mektup, dict(sure=1.5, x=1160, y=580)), ('gece', s0('B05')-1.2, gece, dict(sure=1.2, x=960, y=800)), ('gecey', s0('B06')-.5, gecey, None), ('ucan', k_('B07', 'Neyin')-.3, ucan, None),
 ('golge', s0('B10')-.9, golge, dict(sure=1.1, x=1700, y=500)), ('atver', s0('B11')-.95, atver, dict(sure=1.05, x=980, y=760)), ('atlar', s0('B12')-.7, atlar, None), ('armagan', s0('B13')-.8, armagan, None)]
