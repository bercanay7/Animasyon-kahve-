"""B: İzin. Yol mektup olur, mektup yola döner. Atlar gider, kendisi kalır."""
from ortak import *
from golge import golge_b, yol_b, koy_, kat_golge
from kapi import *
def tepeler(b, x1=3400, y0=-500, y1=1400, altin_=False):
    """Yazın ülkesi: üst üste binen dağlar."""
    d = dik(-400, y0, x1+400, y1); b.boya(d, *((rgb('dcae58'),) if altin_ else (GOK1,)), ton=(0, 0, 0, 620, rgb('f3dca2') if altin_ else GOK2)); (b.altin(d, .30) if altin_ else None)
    dag(b, 21, 470, 150, rgb('a9b9cc'), rgb('e9e6da'), y1, 2.2, x0=-400, x1=x1+400); dag(b, 22, 560, 170, LILA, rgb('ead9dc'), y1, 2.4, x0=-400, x1=x1+400); dag(b, 23, 660, 150, rgb('e0b48a'), rgb('f2dfb8'), y1, 2.2, 26, x0=-400, x1=x1+400)
# ---- B01: yol
YOL = [(396, 622), (452, 668), (600, 700), (566, 752), (720, 800), (980, 790), (1180, 846), (1420, 912), (1720, 900), (2050, 940), (2500, 930)]
YQ = ornek(YOL, 500)
def yer_(u): i = max(0, min(498, u*499)); j = int(i); p = YQ[j]*(1-i+j)+YQ[j+1]*(i-j); return p[0], p[1], lerp(.055, .50, sm(p[1], 600, 925)**1.1)
def _ova(b):
    tepeler(b, 2600, -100, 1180, True); tp = egri([(-300, 1200, 's'), (-300, 660), (-120, 634), (120, 628), (420, 632), (640, 640), (760, 672), (850, 736), (900, 840), (920, 1200, 's')]); b.boya(tp, rgb('c9b98a'), ton=(0, 620, 0, 860, rgb('e6dcb0'))); b.yika(dik(20, 622, 630, 650), SEPYA, .35, 8); [kivrim(b, P, 3.2, SEPYA, .45) for P in ([(-60, 660), (-40, 720), (-80, 790)], [(700, 664), (724, 720), (700, 770)], [(800, 712), (806, 760), (840, 800)])]; b.kontur(tp, 4.6, en=110)
    dag(b, 31, 760, 70, rgb('a9bb84'), rgb('dfe0ae'), 1400, 1.2, 50, x0=-400, x1=3000); dag(b, 32, 980, 40, CAGLA, rgb('c9cf8c'), 1400, .8, 60, x0=-400, x1=3000)
    [servi(b, x, y, h) for x, y, h in ((-34, 660, 210), (30, 674, 150), (706, 668, 170), (764, 690, 120), (1560, 800, 190), (1650, 822, 150), (2260, 830, 200))]; saray(b, 320, 626, .74, pencere=rgb('ffe7b0')); [bulut_(b, *q) for q in ((640, 170, 1.1), (1500, 120, .9), (2150, 220, 1.2))]
def arkadas(b, x, y, s, yon, t, faz, **q): atli(b, x, y, s, yon, faz, 'anne', DORU, YAGIZ, t=t, ortu=MOR, **q)
def yol(t, S):
    a, e = s0('B01'), s1('B01'); b = Tuval(S); u = ln(t, a-.6, e+2.2); c = sm(t, a+1.5, e+1.5); x, y, s = yer_(u**.85); b.save(); kamera(b, lerp(960, max(960, x-60), c), lerp(540, 590, c), lerp(1.0, 1.22, c)); levha(b, 'ova', _ova, 2760, 1280, -80, -100, 1.15)
    cz = max(.03, ln(t, a-1., e+.2)); n_ = max(6, int(round(160*cz))); U_ = np.linspace(0, cz, n_); R_ = [yer_(float(q)) for q in U_]; G_ = [max(5., 150*q[2]**1.15)*(1-.8*sm(float(u_), cz-.05, cz)) for q, u_ in zip(R_, U_)]; yb = serit([q[:2] for q in R_], G_); b.boya(yb, rgb('f0e0b6')); b.kontur(yb, 4.2, en=90)          # yol kendini çizer: iki kenarı mürekkep, içi toprak
    xa, ya, sa = yer_(max(0, u**.85-.05)); arkadas(b, xa, ya-4, sa, 1, t, t*7.5+1, yuz=dict(bak=(-.8, 0))); atli(b, x, y, s, 1, t*7.5, 'musg', YAGIZ, MUREKKEP, t=t, yuz=dict(bak=(.4, 0)))
    b.restore(); return b, dict(isik=900)
# ---- B02: yolda; arkaya bakan anne
def _yakinyol(b): tepeler(b, 3000, -100, 1200, True); dag(b, 33, 800, 60, rgb('a9bb84'), rgb('dfe0ae'), 1400, 1.4, 60, x0=-400, x1=3300)
def _on(b): dag(b, 34, 985, 26, CAGLA, rgb('c9cf8c'), 1400, 1., 90, x0=-400, x1=3300)
def yolda(t, S):
    a = s0('B02'); b = Tuval(S); k = (t-a+1)*46; b.save(); b.tasi(-k*.35, 0); levha(b, 'yakinyol', _yakinyol, 2760, 1280, -80, -100); b.restore(); b.save(); b.tasi(-k, 0); levha(b, 'on', _on, 2760, 400, -80, 880); b.restore(); z = 1+.05*sm(t, a-1, a+5); b.save(); kamera(b, 900, 560, z)
    g = sm(t, a+.8, a+1.5)*(1-sm(t, a+3.0, a+3.8)); atli(b, 1180, 1030, 1.42, 1, t*6.4, 'musg', YAGIZ, MUREKKEP, t=t, yuz=dict(bak=(.5-.2*g, .1), gul=.1, goz=goz_kirp(t, 3)), kulak=.15*math.sin(t*1.7)); atli(b, 560, 1052, 1.36, 1, t*5.5+2.6, 'anne', DORU, YAGIZ, t=t, ortu=MOR, yuz=dict(bak=(lerp(.5, -1., g), .1), gul=-.35, huz=.5, goz=goz_kirp(t, 6))); b.restore()
    adi(b, 'Mahidevran', 455, 150, t, kel('B02', 'Mahidevran')-.1, 2.1, boy=82); return b, dict(isik=lerp(700, 1200, sm(t, a-1, a+5)))
# ---- B02b: pencere. Yeni aile, uzaklaşan ak nokta
KISI['k1'] = dict(KISI['musc'], serpus='akc', renk=SAFRAN, sarikr=rgb('e6c58a'), goz=rgb('4a5a3a'), en=6); KISI['k2'] = dict(KISI['musc'], serpus='akc', renk=GOK, sarikr=rgb('b9c9c4'), goz=rgb('3a2617'), en=14, burun=-14); GIY['k1'] = (ZUMRUT, lambda: nokta(SAFRAN), KUM, None, NAR); GIY['k2'] = (SOMON, lambda: nokta(AK), KUM, None, LACIVERT)
def _penc(b):
    b.boya(tum(), rgb('d9c49a')); d = dik(-100, -100, W+100, H+100); b.desen(d, karanfil(rgb('b8504a'), rgb('8a9a6a')), 20, 20, 1.5, a=.55); q = kemer(640, 1300, 70, 800, .5); b.boya(q, LACIVERT); b.desen(q, bulut(), 0, 0, 1.1); b.kontur(q, 7, en=80); i = kemer(710, 1230, 150, 800, .5); b.save(); b.kirp(i); b.boya(i, GOK1, ton=(0, 150, 0, 620, GOK2)); dag(b, 21, 430, 90, rgb('a9b9cc'), rgb('e9e6da'), 1000, 1.2); dag(b, 23, 540, 90, rgb('e0b48a'), rgb('f2dfb8'), 1000, 1.2, 20); dag(b, 31, 640, 50, rgb('a9bb84'), rgb('dfe0ae'), 1000, .8, 40); b.hat(firca([(860, 800), (930, 720), (1060, 690), (990, 640), (1090, 600), (1180, 574)], 15, uc=(1., .15)), MUREKKEP, .85); servi(b, 780, 740, 170); b.restore(); b.kontur(i, 7, en=80)
    k = dik(-100, 800, W+100, 842); b.boya(k, SAFRAN); b.kontur(k, 5, en=80); h = dik(-100, 842, W+100, H+100); b.boya(h, NAR); b.desen(h, saz(rgb('d9a25a'), LACIVERT), 0, 830, 1.5); b.yika(d, SEPYA, .16)
def pencere(t, S):
    a = kel('B02', 'Babasının'); e = s1('B02'); b = Tuval(S); b.save(); kamera(b, 970, 520, 1.02+.08*sm(t, a-.5, e+1.6)); sakla(b, 'penc', _penc, 1.1); v = ln(t, a-.6, e+1.8); P = ornek([(990, 640), (1060, 612), (1110, 594), (1180, 574)], 60); q = ara_(P, v); atli(b, q[0], q[1]-22*(1-.4*v), .16*(1-.4*v), 1, t*1.6, 'mus', YAGIZ, t=t)
    dn = sm(t, e+.1, e+.9); ku = sm(t, a+.6, a+1.6); kisi(b, 420, 420+nef(t), 1.16, 1, 'baba', dict(bak=(lerp(.55, .9, dn), lerp(.75, -.05, dn)), gul=lerp(.75, .1, dn), goz=goz_kirp(t, 2)), sol=dict(b=(310, 342-20*ku), a=-.3, p='uzat'), sag=dict(b=(120, 500), a=.05), golge=(46, 26, .42, 24), egil=.5*(1-dn))
    b.yika(egri([(1330, 1000), (1400, 640), (1500, 330), (1640, 250), (1760, 420), (1860, 1000)]), SEPYA, .34, 26)
    kisi(b, 800, 640+nef(t, 2)-10*abs(math.sin(t*3.4))*(1-dn), .80, -1, 'k1', dict(bak=(.3, -.8), gul=.8, agiz=.2*abs(math.sin(t*5)), goz=goz_kirp(t, 9)), sag=dict(b=(120, 380-40*math.sin(t*3.4)), a=-.7, p='uzat'), golge=(-30, 20, .42, 20)); kisi(b, 1370, 690+nef(t, 4), .74, -1, 'k2', dict(bak=(.5, -.4), gul=.5, goz=goz_kirp(t, 12)), sag=dict(b=(60, 500), a=.3), golge=(-30, 20, .42, 20))
    kisi(b, 1620, 440+nef(t, 3), 1.10, -1, 'hur', dict(bak=(lerp(.7, .6, dn), lerp(.75, .1, dn)), gul=lerp(.55, .2, dn), goz=goz_kirp(t, 5)), sag=dict(b=(205, 404), a=.15, p='dur'), sol=dict(b=(150, 480), a=.2), golge=None, egil=.45*(1-dn))
    b.yika(daire(960, 1076, 1180, 200), MUREKKEP, .4, 30); sini(b, 960, 1092, 1180, 190); kase(b, 1090, 976, .86); buhar(b, 1090, 946, t, .3, 100); kasik(b, 700, 1000, .12, .92); kasik(b, 1400, 1006, 3.0, .92); b.restore(); adi(b, 'Hürrem', 1400, 120, t, kel('B02', 'Hürrem')-.1, 2.9, boy=82, a=.02); return b, dict(isik=700)                       # önlerinde yeni ailenin sofrası
# ---- B03-B04: babanın mektubu; kenarda mürekkepten açılan resimler
def _kirmizi(b): b.boya(tum(), LAL); d = dik(-100, -100, W+100, H+100); b.desen(d, cintemani(LAL), 0, 0, 1.9); b.yika(d, MUREKKEP, .38); b.yika(daire(960, 540, 1200, 700), SEPYA, .3, 150)
def hokka(b, x, y, s, u):
    b.save(); b.tasi(x, y); b.olc(s); b.kat(u); p = egri([(-52, 40), (-60, 0), (-40, -28), (40, -28), (60, 0), (52, 40), (0, 50)]); b.boya(p, LACIVERT); b.desen(p, bulut(), 0, 0, .5); b.kontur(p, 4.5); q = daire(0, -30, 40, 13); b.boya(q, MUREKKEP); b.kontur(q, 4); b.altin(firca([(-54, 20), (0, 32), (54, 20)], 5, uc=(.8, .8), us=.2)); b.restore(); b.restore()
def minyat(b, x0, y0, x1, y1, ciz):
    """Sayfanın kenarındaki küçük resim: cetvel çekilmiş altın çerçeve, içinde ciz(b)."""
    q = dik(x0, y0, x1, y1); b.save(); b.kirp(q); ciz(b); b.restore(); b.altin(dik(x0-7, y0-7, x1+7, y1+7), 1., 13); b.kontur(dik(x0-15, y0-15, x1+15, y1+15), 3.4, LACIVERT, en=90); b.kontur(q, 3.4, en=90)
def _bahcem(b): b.altin(dik(300, 100, 840, 430), .85); dag(b, 72, 420, 34, LILA, rgb('ead9dc'), 760, .8, x0=280, x1=860); dag(b, 73, 486, 20, CAGLA, rgb('c9cf8c'), 760, .6, 60, x0=280, x1=860); [servi(b, x, 500, h) for x, h in ((764, 250), (720, 190), (372, 170))]; bulut_(b, 500, 200, .62, cc=LACIVERT)
def mektup(t, S):
    """Babanın eli yazar; kenardaki resimde çocuk ona koşar."""
    a, e = s0('B03'), s1('B03'); y_ = kel('B03', 'Yakında'); b = Tuval(S); b.save(); kamera(b, lerp(960, 900, sm(t, y_-.6, e+.6)), lerp(540, 500, sm(t, y_-.6, e+.6)), lerp(1.0, 1.16, sm(t, y_-.6, e+.9))); sakla(b, 'kirmizi', _kirmizi, 1.1); kagit(b, 900, 590, 1240, 1180, -.012, altin_=True); g = kel('B03', 'Gözümün'); o = kel('B03', 'oğlum')
    st = [(a+.2, g-.15, 870, 1300), (g, o-.1, 930, 1420), (o, y_-.2, 980, 1420), (y_, kel('B03', 'inşallah')-.1, 870, 1420), (kel('B03', 'inşallah'), e+.1, 1130, 1420)]; uc = (1300, 250)
    ko = sm(t, y_-.2, e+.5); u = ln(t, y_-.1, e+.3); kx = lerp(392, 556, u)
    def ciz(q):
        _bahcem(q); q.yika(daire(700, 622, 130, 18), SEPYA, .5, 8); kisi(q, 694, 372+nef(t)*.4, .40, -1, 'baba', dict(bak=(lerp(.3, .6, ko), .35), gul=lerp(.15, .8, ko), goz=goz_kirp(t, 2)), egil=.35*ko, sag=dict(b=(lerp(70, 250, ko), lerp(500, 350, ko)), a=-.15, p='uzat'), sol=dict(b=(lerp(120, 300, ko), lerp(480, 320, ko)), a=-.35, p='ver'), alt='bagdas')
        yr = 1. if 0 < u < 1 else 0.; kisi(q, kx, 352-7*abs(math.sin(t*9))*yr, .335, 1, 'musc', dict(bak=(.9, -.1), gul=.3+.5*ko, goz=goz_kirp(t, 5)), sag=dict(b=(lerp(100, 300, ko), lerp(500, 300, ko)), a=-.3, p='ver'), sol=dict(b=(lerp(130, 320, ko), lerp(480, 270, ko)), a=-.5, p='ver'), alt='ayak', yur=yr, faz=t*9)
    b.save(); b.tasi(900, 590); b.don(-.012); b.tasi(-900, -590); minyat(b, 322, 130, 800, 650, ciz); b.restore()
    uc = yaz_el(b, t, [(p, q, x0, x1, 238+104*i, 27, 60+i) for i, (p, q, x0, x1) in enumerate(st)], .32)
    d = 1-sm(t, e+.1, e+.9); el_yazan(b, uc[0]+lerp(320, 0, d), uc[1]+lerp(240, 0, d)+3*math.sin(t*17)*(d > .9), 1.62, LAL, DB_(), rgb('d8c49a'), KISI['baba']['ten']); b.restore(); return b, dict(isik=lerp(500, 1000, sm(t, a, e)))
def DB_(): return GIY['baba'][1]()
# ---- B05-B07: gece, yazan genç
def _gecez(b): _gece(b, False)
def _gece(b, raf=True):
    b.boya(tum(), rgb('5d7480')); d = dik(-100, -100, W+100, H+100); b.desen(d, altigen(rgb('4f6b7c'), rgb('93a7a8'), rgb('a05a4a')), 30, 0, 1.6); k = dik(-100, 760, W+100, 800); b.boya(k, HARDAL); b.kontur(k, 5, en=80); h = dik(-100, 800, W+100, H+100); b.boya(h, NAR); b.desen(h, saz(rgb('d9a25a'), LACIVERT), 0, 790, 1.5)
    q = kemer(1420, 1800, 90, 700, .5); b.boya(q, rgb('a8743c')); b.kontur(q, 7, en=80); i = kemer(1464, 1756, 150, 690, .5); b.save(); b.kirp(i); b.boya(i, rgb('1f2a44'), ton=(0, 150, 0, 690, rgb('4a5a78'))); r = rg(5); [b.altin(daire(r.uniform(1470, 1750), r.uniform(170, 470), r.uniform(1.6, 3.6))) for _ in range(22)]; dag(b, 6, 600, 60, rgb('2c3650'), rgb('465370'), 900, .8); b.restore(); b.kontur(i, 6, en=80)
    if not raf: return
    r_ = dik(150, 180, 560, 196); [(b.boya(dik(150, y, 560, y+16), rgb('7a4e30')), b.kontur(dik(150, y, 560, y+16), 4, en=50)) for y in (330, 500)]; x = 170
    for y in (330, 500):
        x = 176
        for j in range(9): w = float(r.uniform(22, 40)); hh = float(r.uniform(84, 124)); p = dik(x, y-hh, x+w, y); b.boya(p, [LAL, ZUMRUT, LACIVERT, HARDAL, MOR, SOMON][int(r.integers(0, 6))]); b.kontur(p, 3.6, en=30); b.altin(dik(x+4, y-hh+14, x+w-4, y-hh+19)); x += w+(4 if r.random() < .8 else 26)
def rahle(b, x, y, w=560, c=rgb('8a5a36')):
    p = egri([(x-w/2, y, 's'), (x+w/2, y, 's'), (x+w/2-16, y+34, 's'), (x-w/2+16, y+34, 's')]); b.yika(daire(x, y+190, w*.55, 26), SEPYA, .6, 16); [(b.boya(q, kar(c, SEPYA, .3)), b.kontur(q, 5)) for q in (egri([(x+i*(w/2-60)-26, y+30, 's'), (x+i*(w/2-60)+26, y+30, 's'), (x+i*(w/2-40)+20, y+190, 's'), (x+i*(w/2-40)-20, y+190, 's')]) for i in (-1, 1))]; b.boya(p, c); b.kontur(p, 5, en=60)
def yazar(b, t, x, y, s, k, u, yz, sat=4, tohum=80, dur=0., gl=(-54, 20, .5, 26)):
    """Bağdaş kurmuş, rahlede yazan kişi. u: yazının ilerlemesi."""
    kisi(b, x, y+nef(t)*1.2, s, 1, k, yz, sol=dict(b=(300, 392), a=.05, p='dur'), alt='bagdas', egil=.5, golge=gl); isikta(b, lambda: _yazar2(b, t, x, y, s, k, u, sat, dur))
def _yazar2(b, t, x, y, s, k, u, sat, dur):
    rx, ry = x+250*s, y+560*s*.80; rahle(b, rx, ry, 620*s); p = egri([(rx-210*s, ry+4, 's'), (rx+60*s, ry-26*s), (rx+230*s, ry-4*s, 's'), (rx+210*s, ry+26*s, 's'), (rx-200*s, ry+28*s, 's')]); b.boya(p, KUM); b.kontur(p, 4); i = min(sat-1, int(u*sat)); v = u*sat-i
    w = sm(v, 0, .17) if i else 1.; v = ln(v, .17, 1.) if i else v; ux, uy = rx+lerp(-90, 150-240*v, w)*s, ry+(-8+7*(i-1+w)-15*math.sin(math.pi*w))*s   # satır başına kalkıp döner
    [b.hat(firca([(rx+150*s, ry+(-8+7*j)*s), (rx+(150-130*v_)*s, ry+(-8-5*v_+7*j)*s), (rx+(150-240*v_)*s, ry+(-8+7*j)*s)], 3.4*s, uc=(.6, .6)), MUREKKEP, .85) for j, v_ in ((j, 1. if j < i else v) for j in range(i+1)) if v_ > .02]          # satır uçtan uca değil, kalemin ucundan uzar
    kx, ky = (ux-x)/s, (uy-y)/s; b.save(); b.tasi(x, y); b.olc(s); bx, by = kx-96, ky-28-60*dur; B, a_ = yen(b, (-134, 218), (-150, 410), (bx, by), 128, 66, *GIY[k][:2], .95, tohum=7, kol_agzi=mk()[2] if k[:3] == 'mus' else KUM); el(b, bx+6, by+2, .28-.3*dur, 1.02, 'kalem', 1, KISI[k]['ten'], elde=lambda q: kalem(q, 112, 44, -2.3, .62)); b.restore()
def gece(t, S):
    a, e = s0('B05'), s1('B05'); b = Tuval(S); X, Y = 1236, 588; f = 1+.04*math.sin(t*9.)+.03*math.sin(t*23); b.save(); kamera(b, 900, 560, lerp(1.0, 1.08, sm(t, a-1, e+1))); sakla(b, 'gece', _gece, 1.1); mumlu(b, X, Y, 1550*f, a=.88); duvar(b, 330+4*math.sin(t*5), 210, 1.42*(1+.008*math.sin(t*9)), 1, .5, 18); isikver(b, X, Y, 1550*f, g=.72)
    oz = sm(t, kel('B05', 'Seni')-.1, kel('B05', 'özledim')+.4)*(1-sm(t, kel('B05', 'Gelmeme')-.1, kel('B05', 'Gelmeme')+.5)); yazar(b, t, 720, 410, 1.0, 'musg', ln(t, a-.6, e+.6)*.9, dict(bak=(lerp(.5, .9, oz), lerp(.95, -.1, oz)), gul=lerp(-.1, .15, oz), goz=lerp(.8, 1., oz)*goz_kirp(t, 4)), dur=oz); mum(b, X, 800, 1.3, .9, t); isik_(b, X, Y, 400*f, rgb('ffc983'), .34); b.restore(); return b, dict(isik=1150)
def gecey(t, S):
    """B07-B14: yüzü ve duvar. Dilediği buluşma gölgelerde olur: babasının gölgesi elini uzatır, kendi gölgesi eğilir. Baba çekilince duvarda eli kaşıklı bir çocuk kalır."""
    a, n, e = s0('B07'), s0('B14'), s1('B14'); b = Tuval(S); X, Y = 1560, 700; f = 1+.04*math.sin(t*9.)+.03*math.sin(t*23); b.save(); z = lerp(1.0, 1.08, sm(t, a-.6, n))*lerp(1., .95, sm(t, n+.6, e)); kamera(b, lerp(1000, 905, sm(t, a+1.5, n)), 520, z); b.save(); b.tasi(-420, -160); b.olc(1.5); sakla(b, 'gecez', _gecez, 1.1); b.restore()
    oz = sm(t, kel('B07', 'özür')-.2, kel('B07', 'özür')+.4); su = sm(t, kel('B14', 'suçu')-.2, e+.3); bg = sm(t, kel('B07', 'seferden')-.3, kel('B07', 'izin')+.3); v = sm(t, kel('B07', 'dönünce')-.1, kel('B07', 'izin')+.5); uz = sm(t, kel('B07', 'Gelip')-.35, kel('B07', 'göreyim')+.2); eg = sm(t, kel('B07', 'özür')-.25, kel('B07', 'dileyeyim')+.8); u = sm(t, kel('B14', 'çocuk')-.45, kel('B14', 'çocuk')+.45); gt = sm(t, kel('B14', 'uzaklaşınca')-.3, kel('B14', 'kendinde')+.5); ba = lerp(.45, .95, oz)*(1-su)
    mumlu(b, X, Y, lerp(2350, 2750, bg)*f, a=lerp(.80, .70, bg)); tm = kel('B07', 'Mustafa')+.1; yn = math.cos(math.pi*sm(t, tm-.2, tm+.2)); yn = math.copysign(max(.5, abs(yn)), yn)
    L_ = []; w_ = uz*(1-gt); bx = lerp(-420, 222, bg)-800*gt+4*math.sin(t*4.3); gs_ = 1+.006*math.sin(t*11)
    if bg > 0: L_.append((koy_(yol_b(t, 0., 0., 'hunkar', dict(B=(lerp(236, 356, w_), lerp(560, 318, w_)), a=lerp(1.1, .16, w_), poz='uzat')), bx, 372, .98*gs_, .98), bg))
    if u < 1:
        gx, gy, gs = lerp(lerp(430, 830, v), 742, eg)+5*math.sin(t*5)*(1-v), lerp(lerp(270, 424, v), 640, eg), lerp(1.95, .88, v)*(1+.008*math.sin(t*9))
        if t < tm: duvar(b, gx, gy, gs, yn, .76*(1-u), lerp(20, 9, v))
        elif v < .98: golge_b(b, gx, gy, gs, yn, t, 0., .78*(1-u), 0., 'ak', lerp(18, 7, v), kol=False, egil=2.9*eg)
        else: L_.append((koy_(yol_b(t, 0., 0., 'ak', False), gx, gy, gs*yn*gs_, gs, 2.9*.12*eg), 1-u))
    if L_: kat_golge(b, .80, L_, 7.)
    if u > 0: golge_c(b, lerp(778, 640, u), lerp(600, 500, u), lerp(1.0, 1.28, u), t, .86*u, lerp(1., -.9, su), -1)
    isikver(b, X, Y, 1750*f, g=.80)
    kisi(b, 1210, 480+nef(t)*1.4, 1.72, 1, 'musg', dict(bak=(lerp(lerp(.45, .8, oz), .55, su), lerp(lerp(.9, .05, oz), .85, su)), gul=-.25-.25*oz, huz=.25+.5*oz, goz=lerp(lerp(.72, 1., oz), .62, su)*goz_kirp(t, 4)), egil=.6-.5*oz+.45*su, golge=(-60, 20, .5, 30)); isik_(b, X+260, Y+120, 640*f, rgb('ffc983'), .36); b.restore(); return b, dict(isik=1300)
def _panorama(b):
    tepeler(b, 3500, -700, 1600); dag(b, 41, 800, 110, rgb('b9a784'), rgb('e3d6a8'), 1700, 2.4, 60, x0=-400, x1=3900); dag(b, 42, 960, 60, rgb('a9bb84'), rgb('dfe0ae'), 1700, 1.6, 80, x0=-400, x1=3900); [servi(b, x, y, h) for x, y, h in ((140, 810, 200), (830, 800, 150), (1560, 800, 170), (2000, 840, 150), (2400, 800, 190), (2880, 800, 200), (3330, 820, 170))]; saray(b, 420, 800, 1.05, pencere=rgb('ffe7b0')); ev(b, 1760, 800, 1.); ev(b, 3080, 812, 1.0); [yazi(b, m, x, y, 84, renk_=MUREKKEP, a=.88) for m, x, y in (('İstanbul', 420, 884), ('Manisa', 1700, 884), ('Amasya', 3030, 896))]; [bulut_(b, *q) for q in ((900, 60, 1.2), (1900, 10, 1.), (2600, 90, 1.3))]
def _panorama2(b):
    """Amasya ile İstanbul arası: ulağın döndüğü ve çıktığı yer saraydır (Manisa bu yolda yok)."""
    tepeler(b, 3500, -700, 1600); dag(b, 41, 800, 110, rgb('b9a784'), rgb('e3d6a8'), 1700, 2.4, 60, x0=-400, x1=3900); dag(b, 42, 960, 60, rgb('a9bb84'), rgb('dfe0ae'), 1700, 1.6, 80, x0=-400, x1=3900); [servi(b, x, y, h) for x, y, h in ((140, 810, 200), (830, 800, 190), (960, 812, 130), (1740, 820, 150), (2000, 840, 150), (2400, 800, 190), (2880, 800, 200), (3330, 820, 170))]; saray(b, 1290, 800, 1.05, pencere=rgb('ffe7b0')); ev(b, 3080, 812, 1.0); [yazi(b, m, x, y, 84, renk_=MUREKKEP, a=.88) for m, x, y in (('İstanbul', 1290, 884), ('Amasya', 3030, 896))]; [bulut_(b, *q) for q in ((900, 60, 1.2), (1900, 10, 1.), (2600, 90, 1.3))]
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
_SX = sirt_yolu(42, 960, 60, -400, 3900)
def sirt_y(x): return float(np.interp(x, [q[0] for q in _SX], [q[1] for q in _SX]))
def iz_(b, x0, x1, t, g=13.):
    """Geçtiği yol yazı olur: nal izinin yerinde bir satır."""
    if abs(x1-x0) < 60: return
    p, _ = kivil([(x0+(x1-x0)*i/8, sirt_y(x0+(x1-x0)*i/8)+30) for i in range(9)], 1., 0., g, max(20, int(abs(x1-x0)/17)), 7.); b.hat(p, MUREKKEP, .85)
def mevsim(b, t, k):
    """0 yaz · 1 güz · 2 kış · 3 yine yaz."""
    k = k % 3; g = sm(k, .3, 1.)*(1-sm(k, 1.3, 1.9)); w = sm(k, 1.3, 1.9)*(1-sm(k, 2.5, 3.)); (b.yika(tum(), rgb('e8a050'), .55*g) if g > 0 else None)
    if w > 0: b.boya(tum(), AK, .30*w); b.yika(tum(), rgb('8ea4cc'), .46*w); kar_yag(b, t, int(190*w), 9, 120, 5.)
for _i, _c in enumerate((rgb('7f9a86'), rgb('a5705a'), rgb('6d7f8f'))): KISI['_m%d' % _i] = dict(KISI['asker'], en=4-6*_i, burun=3*_i); GIY['_m%d' % _i] = (_c, None, KUM, None, NAR)
def ulak1(t, S):
    """Mektup Manisa'dan İstanbul'a gider."""
    a, e = s1('B14')+.35, s0('B08')-.6; b = Tuval(S); u = ln(t, a-.4, e); x = lerp(1790, 640, u); y = sirt_y(x)+34; b.save(); kamera(b, max(742, x-250), 690, 1.16); levha(b, 'panorama', _panorama, 3700, 2200, -100, -650, .9); iz_(b, x+80, 1830, t); atli(b, x, y, .46, -1, t*12.5, 'ulak', DORU, YAGIZ, t=t, kos=1., yuz=dict(bak=(.9, .1), huz=.2), kuyruk=.6); zarf(b, x-22, y-176+4*math.sin(t*12.5), -.5, .40); b.restore(); return b, dict(isik=900, doy=.95)
def ulak2(t, S):
    """Yıllar geçer, daha uzağa gider; oradan da bir ulak çıkar, karda."""
    a, o = s0('B09')-.9, kel('B09', 'Oradan'); e = kel('B09', 'yine')-.2; b = Tuval(S); u = ln(t, a-.3, o-.25); x = lerp(1560, 2900, 1-(1-u)**1.35); w = ln(t, o-.15, e+.5); xu = lerp(2900, 1560, w**1.25); tk = sm(t, o-.1, o+.9); z = lerp(lerp(.98, 1.16, sm(u)), 1.16, tk); cx = min(3590-960/z, lerp(x+120, xu-230, tk)); b.save(); kamera(b, cx, 660, z); geri = t > o-.15; levha(b, 'panorama2' if geri else 'panorama', _panorama2 if geri else _panorama, 3700, 2200, -100, -650, .9)
    yr = 1-sm(t, o-.5, o-.2); ka = 1-sm(t, o-.45, o+.1); b.kat(ka); [atli(b, x-dx, sirt_y(x-dx)+30, s_, 1, t*6.8+i, k, c, yl, yr, t=t+i, ortu=o_) for i, (dx, s_, k, c, yl, o_) in enumerate(((360, .38, '_m0', DORU, YAGIZ, NAR), (185, .38, '_m1', KULRENGI, rgb('5a524a'), GOK), (0, .44, 'mus', YAGIZ, MUREKKEP, LAL)))] if ka > 0 else None; b.restore()
    if t > o-.2: iz_(b, xu+70, 2930, t); yy = sirt_y(xu)+34; atli(b, xu, yy, .46, -1, t*12.5, 'ulak', DORU, YAGIZ, t=t, kos=1., yuz=dict(bak=(.9, .1), huz=.3), kuyruk=.6); zarf(b, xu-22, yy-176+4*math.sin(t*12.5), -.5, .40)
    b.restore(); mevsim(b, t, lerp(0, 5., sm(t, a+.2, o+.1))); return b, dict(isik=900, doy=.9)
# ---- kapı: yüzüne kapanır · karda kapalı · atlara aralanır
def _sert(t, k, s=.42): u = ln(t, k, k+s); return u*u                                           # kanat hızlanarak çarpar
def guvercin(b, x, y, s, yon, t, a=0.):
    """Ak güvercin: gövde, kuyruk, iki kanat; kanat çırpar."""
    k = math.sin(t*9); b.save(); b.tasi(x, y); b.don(a*yon); b.olc(s*yon, s); ak_ = rgb('f6eedd'); go = rgb('d9cdb8')
    for i in (1, 0):
        w = egri([(9, -3, 's'), (2-3*i, -20*k-7), (-16-5*i, -40*k-5*i-2, 's'), (-22-3*i, -26*k), (-16, -9*k+1), (-11, 3, 's')]); g = egri([(-46, 9, 's'), (-44, -3, 's'), (-22, 0), (-4, -8), (14, -8), (22, -6), (30, -1, 's'), (22, 3), (8, 9), (-14, 8)])
        b.boya(w, go if i else ak_); b.kontur(w, 2.0, en=30)
        if i: b.boya(g, ak_); b.kontur(g, 2.0, en=36); b.boya(daire(19, -4, 1.3), MUREKKEP)
    b.restore()
def kapi1(t, S):
    a, o = s0('B08')-.9, kel('B08', 'Olmaz'); h, d_ = s0('B15'), kel('B15', 'Oysa'); b = Tuval(S); ac = .70*(1-_sert(t, o-.05)); ac += .022*math.exp(-(t-o-.37)*9)*abs(math.sin((t-o-.37)*22)) if t > o+.37 else 0.; v = sm(t, h-.45, h+.55); w = sm(t, d_-.35, d_+.95); ti = math.exp(-max(0, t-o-.37)*7)*math.sin((t-o)*60)*(t > o+.37)
    b.save(); kamera(b, lerp(lerp(960, 1752, v), 960, w), lerp(lerp(560, 62, v), 250+38*ln(t, d_+.4, d_+8.), w)+5*ti, lerp(lerp(lerp(1.0, 1.07, sm(t, a, o+1.)), 2.55, v), .64, w)*(1+.075*ln(t, d_+.4, d_+8.))); y = sm(t, a-.3, a+.9); u = sm(t, a+.5, a+1.2)*(1-sm(t, o+.5, o+1.4))
    kapi(b, t, ac, ic=lambda q: sirt(q, 960, 543-10*ln(t, a, o), .040*(1-.12*ln(t, a, o)), c=LAL, yur=.8, faz=t*6), pen=sm(t, h-.3, h+.2)*(1-sm(t, d_-.3, d_+.3)), hur=sm(t, h-.1, h+.5)*(1-sm(t, d_-.3, d_+.3)), kit=sm(t, d_+.1, d_+.7), kisi_=lambda q: ulak_s(q, t, 960, lerp(690, 600, y), lerp(.47, .40, y), u, 0., sm(t, o+.6, o+1.4)*(1-sm(t, d_+1.9, d_+2.7)) - 1.1*sm(t, d_+2.1, d_+3.1)))
    for i, (x0, y0, x1, y1, s_, g_) in enumerate(((430, -30, 60, -520, 3.0, 0.), (560, 70, 330, -560, 2.7, .30), (250, 60, -190, -455, 2.9, .62), (480, -50, 470, -500, 2.5, 1.05), (330, -60, -330, -560, 2.6, 1.6))):          # ağaçtan kalkan güvercinler surun üstünden içeri geçer; o aşağıda kalır
        q_ = ln(t, d_+1.5+g_, d_+5.4+g_)
        if 0 < q_ < 1: w_ = q_**.9; yn_ = 1 if x1 > x0 else -1; guvercin(b, lerp(x0, x1, w_)-yn_*60*math.sin(math.pi*w_), lerp(y0, y1, w_)-70*math.sin(math.pi*min(1, q_*1.15))*(1-q_), s_*lerp(1., .30, w_)*min(1, q_*10), yn_, t*1.15+i*.9, -.55*(1-q_))
    b.restore(); return b, dict(isik=960, doy=.95)
def kapi2(t, S):
    a, e = kel('B09', 'yine')-.2, s0('B10')-.9; b = Tuval(S); z = sm(t, a-.5, e+.6); b.save(); kamera(b, lerp(930, 860, z), lerp(560, 480, z), lerp(1.06, .82, z)); kapi(b, t, 0., kis=1, golge=.34, ton=rgb('4a62c4'), kisi_=lambda q: ulak_s(q, t, 960, 600, .40, 0., 1., .5+.5*z)); b.restore(); return b, dict(isik=960, doy=.72)
def kapi3(t, S):
    """Atı içeri alırlar, kapı kapanır. Bir gün geçer. 'Gel' der, açılır."""
    a, g, e = s1('B12')+.75, kel('C01', 'Gel'), kel('C01', 'Padişah')-.6; b = Tuval(S); k = a+2.15; ac = .62*(1-_sert(t, k, .7)) if t < g-.15 else yay_(ln(t, g-.1, g+1.15), .35); v = ln(t, a-.3, k+.35); gun = sal(t, k+.5, g-.1); b.save(); kamera(b, 960, lerp(540, 470, sm(t, g, e+1.2)), lerp(1.0, 1.06, sm(t, a, g))*lerp(1., 1.5, sm(t, g+.2, e+1.4)))
    def on(q): x = lerp(250, 1560, v); y = lerp(1000, 946, v); at(q, x, y, .84, 1, t*7.2, KULRENGI, rgb('5a524a'), 1., t=t, ortu=ZUMRUT, ortud=karanfil(SAFRAN, rgb('9cc08a'))); kisi(q, x+300, y-1118*.40+4*abs(math.sin(t*7.2)), .40, 1, 'seyis', dict(bak=(.6, .1)), alt='ayak', yur=1., faz=t*7.2, sag=dict(b=(-60, 420), a=2.6, p='tut')); q.hat(firca([(x+276, y-276), (x+240, y-262), (x+206, y-286)], 5, uc=(.8, .8)), NAR)
    kapi(b, t, ac, golge=lerp(.44, .74, gun)*(1-.55*sm(t, g, g+1.2)), ton=kar(rgb('4650a4'), rgb('3a3474'), gun), on=on if v < 1 else None); b.restore(); gz = sm(t, g+.35, e+1.); (isik_(b, 960, 520, 300+1300*gz, rgb('fff0c0'), .85*gz) if gz > 0 else None); return b, dict(isik=960, doy=.95)
# ---- B10: gölgesi dokuz yaşında
def _duvar(b): b.boya(tum(), rgb('d8a65c')); d = dik(-100, -100, W+100, H+100); b.desen(d, nokta(rgb('c08a44'), 46), 0, 0, 1.6, a=.6); k = dik(-100, 800, W+100, 836); b.boya(k, LACIVERT); b.desen(k, bulut(), 0, 800, .6); b.kontur(k, 5, en=80); h = dik(-100, 836, W+100, H+100); b.boya(h, NAR); b.desen(h, saz(rgb('d9a25a'), LACIVERT), 0, 830, 1.5)
def golge_c(b, x, y, s, t, a=.75, kas=0., yon=1):
    """Duvardaki çocuk gölgesi; elinde kalem yerine kaşık."""
    b.save(); b.tasi(x, y+2*math.sin(t*7)); b.olc(s*yon*(1+.006*math.sin(t*11)), s); p = egri([(-118, -84), (-138, -130), (-118, -186), (-60, -214), (-22, -216), (-16, -250, 's'), (34, -250, 's'), (40, -216), (88, -206), (126, -160), (118, -112), (84, -88, 's'), (80, -50), (74, -26, 's'), (98, 2), (78, 12, 's'), (88, 24), (78, 36), (82, 50), (66, 84), (20, 98), (-4, 94, 's'), (0, 126, 's'), (62, 146), (118, 190), (150, 430), (-170, 430), (-150, 200), (-96, 150), (-52, 130, 's'), (-52, 80), (-92, 20), (-92, -60)])
    c_, s_ = math.cos(-1.32), math.sin(-1.32); ky = 208-60*kas; R = lambda u, v: (206+u*c_-v*s_, ky+u*s_+v*c_); q = [firca([(-120, 190), (40, 300), (200, 214-60*kas)], 64, uc=(.9, .7), us=.2), firca([R(-10, 0), R(150, 0)], 15, uc=(.9, .9), us=.1), egri([R(192+62*math.cos(w*.3927), 44*math.sin(w*.3927)) for w in range(16)])]
    for q_ in q: p = skia.Op(p, q_, skia.kUnion_PathOp) or p                                # üst üste binen yer koyulaşmasın
    b.yika(p, MUREKKEP, a, 7/s); b.restore()
KISI['torun'] = dict(KISI['musc'], sarikr=rgb('cdbf9f'), renk=CAGLA, burun=-9, kk=.5); GIY['torun'] = (rgb('8fa884'), lambda: nokta(rgb('e6dcb8')), KUM, None, HARDAL)
def _vali(b):
    """Amasya'daki oda: geniş pencerede ırmak, kaya ve üst üste evler."""
    b.boya(tum(), rgb('d8a65c')); d = dik(-100, -100, W+100, H+100); b.desen(d, nokta(rgb('c08a44'), 46), 0, 0, 1.6, a=.6); q = kemer(900, 1560, 40, 770, .42); b.boya(q, LACIVERT); b.desen(q, bulut(), 0, 0, 1.); b.kontur(q, 7, en=90); i = kemer(956, 1504, 108, 770, .42); b.save(); b.kirp(i); b.boya(i, GOK1, ton=(0, 100, 0, 560, GOK2)); dag(b, 24, 330, 130, rgb('a9a0a8'), rgb('e3d9d0'), 900, 2.4, x0=800, x1=1700); dag(b, 25, 480, 60, rgb('c9a67c'), rgb('ead8ae'), 900, 1.6, 16, x0=800, x1=1700)
    for j, (y, s_) in enumerate(((470, .30), (530, .36), (600, .44))): [ev(b, x+40*(j % 2), y+10*math.sin(x), s_) for x in range(980, 1560, (118, 142, 172)[j])]
    w = dik(900, 640, 1600, 720); b.boya(w, GOK); [b.hat(firca([(960+k*70, 668+9*(k % 3)), (990+k*70, 662+9*(k % 3)), (1022+k*70, 670+9*(k % 3))], 4, uc=(.2, .2)), AK, .8) for k in range(8)]; b.kontur(w, 4, en=80); k = egri([(1150, 724, 's'), (1160, 640), (1230, 612), (1300, 640), (1310, 724, 's'), (1276, 724, 's'), (1230, 664), (1184, 724, 's')]); b.boya(k, rgb('d8c6a4')); b.kontur(k, 4, en=60); b.boya(dik(900, 716, 1600, 800), CAGLA); b.restore(); b.kontur(i, 6, en=90)
    k = dik(-100, 800, W+100, 836); b.boya(k, LACIVERT); b.desen(k, bulut(), 0, 800, .6); b.kontur(k, 5, en=80); h = dik(-100, 836, W+100, H+100); b.boya(h, NAR); b.desen(h, saz(rgb('d9a25a'), LACIVERT), 0, 830, 1.5)
def golge(t, S):
    """Vali, şehri, askeri, çocuğu. Her 'var'da biri gelir; sonra yüzü kalır."""
    from esya import tahtaat
    a, e = s0('B10'), s1('B10'); sh, ak, m, ba = kel('B10', 'şehri'), kel('B10', 'askeri'), kel('B10', 'çocukları'), kel('B10', 'babasını'); b = Tuval(S); g = sm(t, ba-.3, e+.9); b.save(); kamera(b, lerp(960, 800, g), lerp(560, 500, g), lerp(1.02, 1.26, g)); sakla(b, 'vali', _vali, 1.2); ys = 1-sm(t, sh-.35, sh+.5); (b.boya(kemer(956, 1504, 108, 770, .42), rgb('ead9b0'), .86*ys) if ys > 0 else None); gl = sm(t, m-.75, m+.25); bk_ = sm(t, m-.1, m+.4)*(1-sm(t, ba-.2, ba+.5)); sl = sm(t, m+.15, m+.5); gk = sm(t, ak-.45, ak+.25)
    if gk > 0: asker_(b, lerp(2160, 1716, gk), 330+nef(t, 2)-8*abs(math.sin(gk*9)), .88, -1, rgb('5d6b7a'), 62, bak=(.8, 0), mizrak=True, alt='ayak', yur=1-gk, faz=t*7, golge=(30, 20, .4, 22), sag=dict(b=(96, 430), a=-1.2, p='tut'))
    yazar(b, t, 560, 430, 1.0, 'mus', .30+.45*ln(t, a-.6, ba), dict(bak=(lerp(lerp(.5, .95, bk_), .85, g), lerp(lerp(.95, .2, bk_), .1, g)), gul=lerp(lerp(-.05, .9, bk_), -.15, g), huz=.45*g, goz=lerp(.8, .97, max(bk_, g))*goz_kirp(t, 4)), tohum=90, dur=max(.3*bk_, .5*g))
    if gl > 0:                                                                             # rahlenin ucunda: at koşar, rahlenin üstünde
        kos = sl*(1-sm(t, ba, ba+1.)); hp = abs(math.sin(t*6.2)); bx0, by0 = lerp(130, 232, sm(t, m, e+.6))+8*math.sin(t*6.2)*kos, 262-46*hp*kos
        kisi(b, lerp(2260, 1214, gl), 620+nef(t, 3)+9*abs(math.sin(gl*9)), 1.06, -1, 'torun', dict(bak=(.75, lerp(.35, .3, sl)), gul=lerp(.1, .8, sl)*(1-.6*g), kas=.3*sl, goz=goz_kirp(t, 9)), egil=.35*sl, sag=dict(b=(bx0-36, by0-76), a=.80, p='kalem'), ara=lambda q: tahtaat(q, bx0+18, by0-4, 1.10, a=-.16*math.cos(t*6.2)*kos, eski=.9, golge=False), alt='bagdas', golge=(40, 24, .42, 24))
    b.restore(); return b, dict(isik=lerp(1100, 800, g), doy=lerp(1., .84, g))
# ---- B16: kalem. Kırılır, mürekkep damlar; B11'de leke at olur
ATY = (1160, 1030, 1.95)
def _sayfa(b): b.boya(tum(), rgb('f4e6c8'), ton=('r', 1000, 620, 1300, rgb('fbf2da'))); b.altin(dik(120, -60, 126, H+100)); b.altin(dik(1790, -60, 1796, H+100)); b.kontur(dik(108, -100, 1808, H+200), 3.4, LACIVERT, en=160); [yaziz(b, 220+(260 if i == 3 else 0), 1690, 118+118*i, 30, 92+i, 1., MUREKKEP, .9) for i in range(4)]
def yarimk(b, x, y, a, s, p):
    """Kırık kamış. p 1: uçlu yarısı, 2: öbürü."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); q = egri([(0, 0, 's'), (22, -8), (40, -10), (118, -11, 's'), (126, -3, 's'), (114, 0, 's'), (128, 5, 's'), (116, 10, 's'), (40, 9), (14, 5)]) if p == 1 else egri([(128, -11, 's'), (138, -4, 's'), (126, 1, 's'), (140, 6, 's'), (130, 11, 's'), (250, 11, 's'), (254, 0), (250, -11, 's')]); b.boya(q, rgb('a8743c')); b.kontur(q, 3.6*_L(b)); (b.boya(egri([(0, 0, 's'), (20, -7), (30, -2), (14, 5)]), MUREKKEP) if p == 1 else None); b.restore()
def leke(x, y, r, tohum=5, oyn=0.): th = np.linspace(0, 6.283, 40)[:-1]; return egri([(x+r*(1+.16*math.sin(3*q+tohum)+.10*math.sin(7*q+2*tohum+oyn)+.05*math.sin(13*q))*math.cos(q), y+r*.86*(1+.14*math.sin(4*q+tohum)+.09*math.sin(9*q+oyn))*math.sin(q)) for q in th])
def kalemk(t, S):
    a, n, k = s0('B16'), kel('B16', 'kızmadı'), kel('B16', 'Kızmıştır')+.14; c = s0('B11'); b = Tuval(S); b.save(); ti = math.exp(-max(0, t-k)*8)*math.sin((t-k)*70)*(t > k); kamera(b, lerp(1010, 960, sm(t, k+.8, c)), lerp(590, 540, sm(t, k+.8, c))+5*ti, lerp(1.0, 1.14, sm(t, a-.6, k))*lerp(1., .877, sm(t, k+.8, c))); sakla(b, 'sayfa', _sayfa, 1.15); X, Y = 1150, 590
    g = sm(t, a-.1, a+.9)*(1-sm(t, k+.5, k+1.3)); golge_c(b, 560, 560, 1.7, t, .30*g, lerp(.2, 1.2, sm(t, a, n))) if g > 0 else None
    sik = sm(t, n-.3, k); gi = sm(t, k+.55, k+1.25); tr = 3.2*math.sin(t*46)*sik*(t < k); m = .9 if t < k else 0.; z = 2.3; bx, by = X+150*z/1.6+gi*420+tr, Y+96*z/1.6+gi*420
    if t > k:                                                                              # leke
        v = max(0., t-k); r = 16+34*(1-math.exp(-v*3.2))+9*min(v, 2.); b.hat(leke(X, Y, r), MUREKKEP); [b.hat(daire(X+R*math.cos(h)*min(1, v*9), Y+R*.8*math.sin(h)*min(1, v*9), q), MUREKKEP) for R, h, q in ((96, -2.5, 7), (132, -2.1, 4.5), (88, 2.7, 5), (150, 2.9, 3.6), (118, -.9, 5), (74, 1.9, 4))]
        u = sm(t, c-1.9, c+.15)
        if u > 0:                                                                          # leke yayılır, içinden at çıkar
            R = lerp(50, 760, u); p = leke(X+30*u, Y+60*u, R, 5, t*.6); b.yika(p, rgb('6a6474'), .55*(1-.75*sm(u, .5, 1.)), 26); b.save(); b.kirp(p); Mk = rgb('2a2430'); at(b, *ATY, 1, 0., Mk, MUREKKEP, 0., t=t, ortu=rgb('4a4452'), dizgin=rgb('5a5462'), yal=sm(u, .55, .95), eyc=kar(rgb('3a3038'), rgb('6a3a24'), sm(u, .55, 1.)), kulak=.3*math.sin(t*1.9), bas=.05*math.sin(t*1.3)-.10*sal(t, c-.5, c+.5), goz=goz_kirp(t, 7)); (b.hat(p, MUREKKEP, 1-sm(u, .10, .55)) if u < .55 else None); b.restore()
    if gi < 1:
        b.save(); el_(b, bx, by, z, t < k, tr); b.restore()
    if t > k: v = t-k; yarimk(b, X+40-420*v*(v < 1.4)-588*(v >= 1.4), Y-60-620*v+1500*v*v, -.9-7.5*v, 1.5, 1) if v < 1.2 else None; yarimk(b, X+330+560*v, Y+120-420*v+1300*v*v, -.8+6*v, 1.5, 2) if v < 1.2 else None
    b.restore(); return b, dict(isik=1100, doy=.85)
def el_(b, x, y, z, kal, tr):
    """Yazan el; kalem kırılınca yumruk."""
    b.tasi(x, y); b.olc(z); D_ = mk(); yen(b, (560, 400), (250, 190), (4, 4), 190, 84, D_[0], D_[1], .95, tohum=5, kol_agzi=D_[2]); el(b, 0, 0, -2.62 if kal else -2.75, 1.05, 'kalem' if kal else 'tut', -1, KISI['mus']['ten'], elde=(lambda q: kalem(q, 112, 38, -2.32, .78)) if kal else None)
def tutulan_(q, a, s): kasik(q, 90-120*s*math.cos(a), 17-120*s*math.sin(a), a, s)
# ---- B11: at
def _avlu(b): b.boya(tum(), rgb('e6d3a4')); tepeler(b, 2100, -100, 1200); dag(b, 51, 800, 40, rgb('b9c48c'), rgb('e6e2b4'), 1400, 1., 60); [servi(b, x, y, h) for x, y, h in ((190, 830, 420), (1720, 840, 360))]; b.boya(dik(-300, 1010, W+300, H+300), CAGLA, .85, blur=52)
def atver(t, S):
    a, e = s0('B11'), s1('B11'); k = kel('B11', 'gönderdi')-.55; a = kel('B11', 'babasına'); b = Tuval(S); u = max(0., t-k-.75); b.save(); kamera(b, 960, 540, 1.0+.04*sm(t, a-1, k)); sakla(b, 'avlu', _avlu, 1.05); x = 1160+560*u*u+120*u; kos = sm(u, .1, .8); ok = sm(t, a-.9, a-.1)*(1-sm(t, k+.45, k+.95))
    at(b, x, 1030, 1.95, 1, 9.5*u*(.5+.5*kos), KULRENGI, rgb('5a524a'), sm(u, 0, .3), kos, t=t, ortu=ZUMRUT, ortud=karanfil(SAFRAN, rgb('9cc08a')), kulak=.3*math.sin(t*1.9), goz=goz_kirp(t, 7), bas=.05*math.sin(t*1.3), kuyruk=.4*kos)
    kisi(b, 560, 470+nef(t), 1.18, 1, 'mus', dict(bak=(.85, lerp(-.1, .1, ok)), gul=lerp(.15, .55, ok)*(1-.6*sm(u, .6, 1.6)), goz=goz_kirp(t, 4)), sag=dict(b=(lerp(120, 330, ok), lerp(500, 330+14*math.sin(t*2.4), ok)), a=lerp(.1, -.25, ok), p='uzat')); b.restore(); return b, dict(isik=900)
# ---- B12: dağları aşan atlar; kapıda kalan
AT_Y = [(300, 872), (560, 800), (760, 640), (980, 520), (1160, 560), (1340, 470), (1560, 360), (1760, 330), (2000, 260)]
def _asilan(b):
    d = dik(-400, -200, W+400, H+200); b.boya(d, rgb('c3d4d2'), ton=(0, 0, 0, 620, GOK2)); dag(b, 61, 330, 120, rgb('a9b9cc'), rgb('e9e6da'), 1400, 2.); dag(b, 62, 470, 190, LILA, rgb('ead9dc'), 1400, 2.6); dag(b, 63, 640, 170, rgb('e0b48a'), rgb('f2dfb8'), 1400, 2.4, 30); dag(b, 64, 850, 90, rgb('a9bb84'), rgb('dfe0ae'), 1400, 1.4, 60); [bulut_(b, *q) for q in ((420, 130, 1.1), (1500, 90, .8))]; servi(b, 420, 930, 240)
def atlar(t, S):
    a, e = s0('B12'), s1('B12')+.9; b = Tuval(S); b.save(); z = lerp(1.14, 1., sm(t, a-1, e-1)); kamera(b, lerp(860, 960, sm(t, a-1, e-1)), lerp(600, 540, sm(t, a-1, e-1)), z); sakla(b, 'asilan', _asilan, 1.15); Q = ornek(AT_Y, 400); r = rg(61); K = ((KULRENGI, rgb('5a524a')), (DORU, YAGIZ), (YAGIZ, MUREKKEP), (rgb('c98a4a'), rgb('6a3a20')), (rgb('e9dcc0'), rgb('a89878')), (DORU, MUREKKEP), (YAGIZ, MUREKKEP))
    for i in reversed(range(7)):
        u = (t-a+2.6-1.25*i)/8.6
        if -.27 < u < 1: j = min(398, max(0, int(u*399))); d = Q[j+1]-Q[j]; p = Q[j]+d*(min(0., u)*399); s = lerp(.62, .10, max(0., u)**.7); m = sm(u, .25, .7); b.save(); b.tasi(float(p[0]), float(p[1])+16*math.sin(i*2.)); b.don(.45*math.atan2(d[1], d[0])); at(b, 0, 0, s, 1, t*9+i*1.3, *K[i], 1., .9, t=t, ortu=[ZUMRUT, NAR, LACIVERT, MOR, HARDAL, LAL, ZUMRUT][i], eyer=True, kuyruk=.6, golge=u < .5); b.restore()
    kp = egri([(-300, -300, 's'), (520, -300, 's'), (520, 1400, 's'), (430, 1400, 's'), (430, 620), (370, 470), (240, 380, 's'), (110, 470), (50, 620), (50, 1400, 's'), (-300, 1400, 's')]); b.boya(kp, rgb('e9dcc0')); b.desen(kp, altigen(GOK, rgb('eef0ea'), LAL), 20, 30, 1.); b.yika(kp, SEPYA, .30); b.kontur(kp, 7, en=120); b.altin(firca([(64, 1400), (64, 625), (122, 482), (240, 400), (358, 482), (416, 625), (416, 1400)], 12, uc=(1, 1), us=.1, n=90)); b.yika(daire(240, 1096, 130, 16), SEPYA, .45, 10); sirt(b, 240, 640, .40, D=None, egil=.2); b.restore(); return b, dict(isik=1300, doy=lerp(1., .8, sm(t, e-3, e)))
# ---- askerler: her yüz ayrı
for _ad, _q in (('e_koca', dict(sac=rgb('e3ded2'), tel=rgb('a39b8e'), sakal='uzun', yas=1.05, burun=12, en=2, kk=1.5)), ('e_toy', dict(sakal='yok', biyik=0., burun=-3, en=-9, cu=-4, kk=.7, gz=1.12, ten=rgb('f3d3b4'))), ('e_iri', dict(sac=rgb('8a4a24'), tel=rgb('5c2e16'), sakal='yok', biyik=1.5, burun=5, en=18, cu=9, kk=1.4)), ('e_ince', dict(sac=rgb('2a1c16'), sakal='kisa', burun=16, en=-12, cu=7, zayif=.9, kk=1.)), ('e_kir', dict(sac=rgb('7c7266'), tel=rgb('544c42'), sakal='kisa', burun=3, en=6, yas=.5, ten=rgb('d6a57e')))): KISI[_ad] = dict(KISI['asker'], **_q)
for _ad, _c, _k in (('e_koca', rgb('7c4a44'), LACIVERT), ('e_toy', rgb('6b7a52'), HARDAL), ('e_iri', rgb('5d6b7a'), NAR), ('e_ince', rgb('8f7a58'), ZUMRUT), ('e_kir', rgb('6a5470'), HARDAL)): GIY[_ad] = (_c, None, KUM, None, _k)
k_ = kel
PLAN = [('yol', s0('B01')-1.4, yol, dict(sure=1.7, x=960, y=900)), ('yolda', s0('B02')-.8, yolda, None), ('pencere', k_('B02', 'Babasının')-.25, pencere, None), ('mektup', s0('B03')-1.1, mektup, dict(sure=1.5, x=1160, y=580)), ('gece', s0('B05')-1.0, gece, dict(sure=1.2, x=960, y=800)), ('gecey', s0('B07')-.6, gecey, None),
 ('ulak1', s1('B14')+.45, ulak1, dict(sure=.9, x=1890, y=430)), ('kapi1', s0('B08')-.9, kapi1, dict(sure=.7, erit=True)), ('ulak2', s0('B09')-.9, ulak2, dict(sure=1.1, x=1480, y=400)), ('kapi2', k_('B09', 'yine')-.25, kapi2, dict(sure=.6, erit=True)),
 ('golge', s0('B10')-.9, golge, dict(sure=1.1, x=1700, y=500)), ('kalemk', s0('B16')-.7, kalemk, None), ('atver', k_('B11', 'babasına')-.20, atver, dict(sure=1.15, x=1150, y=620, c=rgb('5a5462'))), ('atlar', s0('B12')-.7, atlar, None), ('kapi3', s1('B12')+.75, kapi3, dict(sure=.9, erit=True))]
