"""E: Yaz. Nefes buharı buluta, siyah tahtalar çayıra döner; çocuk, hanım, mektup, demet, altın arı."""
from meydan import *
from kadin import *
YAZ_L = dict(key=(-.40, -.56, .72), kr=(1.30, 1.16, .92), ort=(.50, .52, .56), cila=.20, cx=1400, esik=.95, kos=.34, parla=.5)
def _ygok(b, gx=420): b.boya(tum(), rgb('3f9cd8'), doku='duz', ol=1.6, ton=(0, -40, 0, 700, rgb('a8dce8'))); b.sis(dik(-200, 520, W+200, 760), rgb('ffdcb0'), .85, 90); b.sis(daire(gx, 170, 420, 300), (255, 240, 190), .70, 110); [b.altin(ince([(gx+math.cos(w)*96, 170+math.sin(w)*96), (gx+math.cos(w)*(150+34*(i % 2)), 170+math.sin(w)*(150+34*(i % 2)))], 6), a=.8, dolu=True, h=.5) for i, w in enumerate(np.linspace(0, 2*math.pi, 25)[:-1])]; b.altin(daire(gx, 170, 66), dolu=True, h=8); b.isik(daire(gx, 170, 150), (255, 210, 110), .30, 50)
def _yufuk(b):
    """Uzak tarlalar, ırmak. 2048'de yinelenir."""
    for i, (y, c, c2) in enumerate(((600, 'c9c25e', 'f0dc86'), (640, '9dbb58', 'd8d878'), (690, '7daa4a', 'b8cc62'))):
        P = [(-576+512*j, y+18*math.sin(j*math.pi/2*(1+i % 2)+i)) for j in range(7)]; p = egri(P+[(2600, H+80, 's'), (-600, H+80, 's')]); b.boya(p, rgb(c), h=2, kab=40, doku='tem', aci=.05, ton=(0, y-20, 0, y+140, rgb(c2))); b.altin(egri(P, False), 1.8, .5)
        if i == 0: b.boya(egri([(-700, 632), (-64, 622), (448, 634), (960, 626), (1472, 636), (1984, 622), (2700, 632), (2700, 652), (1984, 640), (1472, 652), (960, 644), (448, 652), (-64, 640), (-700, 652)]), rgb('7cc0dc'), h=1, kab=8, doku='duz')
    for i in range(16): x = 64+128*i; ot_yigini(b, x, 700+26*math.sin(i*2.4), .42+.1*math.sin(i*1.7))
def _konak(b):
    """Ak sütunlu konak; taban ortası (960, 700)."""
    b.boya(dik(560, 420, 1360, 706), rgb('fbe7c4'), h=4, kab=24, doku='duz', ton=(560, 0, 1360, 0, rgb('e4bf98'))); b.boya(egri([(530, 424, 's'), (640, 330, 's'), (1280, 330, 's'), (1390, 424, 's')]), rgb('4a7f68'), h=6, kab=26, doku='kumas'); [b.altin(yol([(560+i*52, 420), (650+i*41, 334)]), 1.4, .5) for i in range(16)]
    for x in (600, 690, 1190, 1280):
        for y in (456, 580): b.boya(dik(x, y, x+44, y+84, 4), rgb('5a86a8'), h=-3, kab=8, doku=None, ton=(x, y, x+44, y+84, rgb('d8ecf0'))); [b.cizgi(yol(q), (255, 250, 238), 4, 1, 1) for q in ([(x+15, y), (x+15, y+84)], [(x+29, y), (x+29, y+84)], [(x, y+28), (x+44, y+28)])]; b.altin(dik(x-4, y-4, x+48, y+88, 4), 2., .7)
    b.boya(dik(790, 398, 1130, 712), rgb('fff2da'), h=6, kab=14, doku='duz'); b.boya(yol([(770, 402), (960, 300), (1150, 402)], True), rgb('fff2da'), h=8, kab=20, doku='duz'); b.altin(yol([(770, 402), (960, 300), (1150, 402)], True), 3., .9); b.boya(dik(908, 540, 1012, 706, 40), rgb('8a4a34'), h=5, kab=14, doku='tem', aci=1.5); b.altin(dik(908, 540, 1012, 706, 40), 2.4)
    for x in (812, 872, 1048, 1108): b.sis(dik(x-4, 420, x+30, 706), rgb('9a7a70'), .5, 8); b.boya(kalem([(x, 706), (x, 420)], 30, 25), (255, 252, 244), h=8, kab=11, doku='duz', ton=(x-14, 0, x+16, 0, rgb('dcb8a0'))); [b.boya(dik(x-19, q, x+19, q+11, 3), (255, 252, 244), h=4, kab=4, doku=None) for q in (408, 698)]
    b.boya(yol([(770, 712), (1150, 712), (1180, 740), (740, 740)], True), rgb('f3dcc0'), h=4, kab=8, doku='duz')
def _cayir(b, y=800, tohum=201):
    P = [(-576+512*j, y+14*math.sin(j*math.pi/2)) for j in range(7)]; p = egri(P+[(2600, H+80, 's'), (-600, H+80, 's')]); b.boya(p, rgb('5f9a3e'), h=3, kab=60, doku='tem', aci=.04, ton=(0, y-10, 0, H, rgb('9cc452')))
    r = rg(tohum, 3); D = [[], [], []]
    for i in range(330): x, yy = r.uniform(0, 2048), y+10+(H-y)*r.random()**1.1; h = 12+44*(yy-y)/(H-y); [D[i % 3].append(ince([(x+dx, yy), (x+dx+h*.12*(i % 5-2), yy-h*.6), (x+dx+h*.2*(i % 5-2), yy-h)], 2.4+5*(yy-y)/(H-y))) for dx in (-2048, 0, 2048) if -80 < x+dx < 2010]
    b.boya(topla(D[0]), rgb('3f7a34'), h=1.5, kab=3, doku=None); b.boya(topla(D[1]), rgb('c3d462'), h=1.5, kab=3, doku=None); b.altin(topla(D[2][:60]), dolu=True, a=.6, h=.4)
    for i in range(46): x, yy = r.uniform(0, 2048), y+30+(H-y)*r.random(); [cicek(b, x+dx, yy, .22+.42*(yy-y)/(H-y), i) for dx in (-2048, 0, 2048) if -60 < x+dx < 1990]
def yaz_arka(b, t, cx=0., z=1., bul_=1., konak=None, gy=0., gx=420):
    """cx: dünyada kameranın ortası; uzak katlar yavaş kayar. b kamerasız gelir."""
    kat(b, f'ygok{gx}', lambda l: _ygok(l, gx)); [bulut(b, ((x+t*v-cx*.06+500) % 2900)-500, y, s, k, bul_) for x, y, s, k, v in ((300, 330, .8, 3, 6), (1050, 220, 1.05, 5, 9), (1750, 360, .7, 8, 5), (2350, 250, .9, 11, 8))]
    kx = 960+(cx-960)*.30; b.save(); b.tasi(960, 700); b.olc(1+(z-1)*.5); b.tasi(-kx, -700+gy*.5); dizi_sar(b, 'yufuk', _yufuk, kx, 1.); (kat(b, 'konak', _konak, 1.4, x=konak, pay=0) if konak is not None else None); b.restore()
def cayir_(b, cx, z=1., y=800): b.save(); b.tasi(960, 540); b.olc(z); b.tasi(-cx, -540); dizi_sar(b, f'cayir{y}', (lambda l: _cayir(l, y)), cx, z); b.restore()
def dunya_(b, cx, z=1., cy=540): kamera(b, cx, cy, z)
def _kusak(b): b.boya(egri([(-196, 586), (0, 606), (196, 586), (196, 626), (0, 648), (-196, 626)]), SAFRAN, h=6, kab=12, doku='kumas'); b.altin(egri([(-196, 592), (0, 612), (196, 592)], False), 2.4); [b.boya(kalem([(40+14*k, 630), (56+26*k, 700), (50+34*k, 760)], 16, 12), SAFRAN, h=4, kab=5, doku='kumas') for k in (0, 1)]
COCUK = dict(ust=_kusak, k='cocuk', col=rgb('d5412a'), yaka='gomlek', uz=820, etek=20, pant=rgb('2f5d9e'), kb=.61, omuz=.8)
def cocuk(b, x, y, s, yon=1, **k): adam(b, x, y, s, yon, **{**COCUK, **k})
# ---- E01-E02
def fisilti(t, S, gec=1):
    """Arkalarından nöbetçi geçer, ikisi de başka yöne bakar; o uzaklaşınca başlar döner, dudak kıpırdar. Nefes büyür, buluta döner; tahtadan ot biter. gec=0: hatıradaki hâli."""
    b = Lake(S); a = s0('E01'); e = s1('E02'); u = sm(t, kel('E02', 'Hücrede'), e+1.1); f = sm(t, a+2., a+3.) if gec else 1.; z = 1.55+.05*sm(t, a, e); b.save(); kamera(b, 700, 470, z); meydan_arka(b, t, 700, z); b.restore(); (yd, gd, _), (ym, gm, _) = (cevir(t, a+1.55, -1), cevir(t, a+1.95, 1)) if gec else ((1, 1., 1), (-1, 1., 1)); T = t-a; yan = 1-sm(T, 1.5, 2.1) if gec else 0.
    if gec and T < 3.2: from s_g import er_bust; X = 640+520*(T+.7); er_bust(b, X, 500+9*abs(math.sin(T*5.6)), 1.05, 1, t, kim='gard', goz=.75*goz_kirp(t, 12), bak=(.2, .25), kas=-.2, agiz=0., allik=.4)
    if u > 0: b.sis(tum(), rgb('8fd0ee'), .72*u, 1); b.sis(dik(-100, 620, W+100, H+60), rgb('9cc452'), .5*u, 60)
    if u > 0:                                                                              # bulutlar başların arkasında açılır
        for i, (dx, dy, s, k) in enumerate(((980, 170, 1.15, 5), (1580, 190, 1.2, 3), (400, 190, 1.15, 8), (1010, 50, 1.25, 11))): v = sm(u, .06*i, .62+.1*i); bulut(b, lerp(966, dx, sm(v, .45, 1)), lerp(585, dy, v), s*(.05+.95*sm(v, .1, 1)), k, a=min(1, v*3.2))
    x1, x2 = 690, 1240; dd = kel('E02', 'Hikâyesini'); ko = 1-sm(t, e-.1, e+.2); kn = (sm(t, a+2.6, a+2.9)*(1-sm(t, s1('E01')-.2, s1('E01')))*.5+sm(t, s0('E02'), s0('E02')+.2)*ko)*(.5+.5*math.sin(t*11.3))*(.6+.4*math.sin(t*4.1)); q = 3*math.sin(t*1.5)
    bust(b, x2, 470-q*.5, 1.5, -1, rgb('4d6a4a'), NAR, None, KISI['momb']['ten'], yaka='dik', uz=700); bas_(b, x2-6, 474-q*.5, 1.5, ym, (-.05-.07*f)*(1-yan), 'momb', golge=.3, goz=(1.-.2*f)*goz_kirp(t, 9)*gm, bak=(.55*f-.75*yan*sm(T, .2, .5), .15), kas=.1+.4*sm(t, dd-.1, dd+.5), gul=.35*sm(t, dd, dd+.8), agiz=.05)
    bust(b, x1, 480+q, 1.5, 1, BAHAR, SUT, NAR, uz=700); bas_(b, x1+8+16*f, 484+q, 1.5, yd, .02+.10*f, 'dos', golge=.35, goz=(.85-.2*f)*goz_kirp(t, 4)*gd, bak=(.8*f-.75*yan*(1-sm(T, .3, .7)), .1), agiz=.28*max(0, kn), gul=.3*sm(t, dd-.2, dd+.6), kas=.25)
    nefes(b, x1+150, 560, t, 1.4, a=.8*(1-u), tohum=3)
    if u > 0:                                                                              # tahta → çayır
        for i, (yy, n, by) in enumerate(((1010, 70, (60, 170)), (1070, 60, (90, 230)))): v = sm(u, .15+.1*i, .95); b.save(); b.tasi(0, (1-v)*300); otluk(b, -40, W+40, yy, 31+i, n, by, cic=9); b.restore()
    kar_yag(b, t, int(60*(1-u)), 21, 60, (2, 6), -30, .9*(1-u)) if u < .98 else None; cerceve(b); return b, harman(dict(ASKER_L), YAZ_L, u)
# ---- E03
def konakta(t, S):
    """Kamera sağa kayar: çocuk, konak, gülenler, gülmeyen."""
    b = Lake(S); a = s0('E03'); T = [a-.8, kel('E03', 'Yazın'), kel('E03', 'Orada'), kel('E03', 'bir tek'), s1('E03')+1.]; cx = 560+560*sm(t, T[1]-.7, T[1]+1.5)+900*sm(t, T[2]-.5, T[2]+1.4)+760*sm(t, T[3]-.4, T[3]+1.); z = 1.22+.22*sm(t, T[3]-.2, T[3]+1.3); yaz_arka(b, t, cx, z, konak=60); cayir_(b, cx, z, 760); b.save(); kamera(b, cx, 600, z)
    ihlamur(b, 1960, 800, 1.05, 5); ihlamur(b, 3020, 800, .98, 9, rgb('5f9a44'))
    # gülenler: masa
    X = 2010; gl = lambda i: .55+.45*math.sin(t*7+i*2.1)
    for i, (dx, k, c, yn, h) in enumerate(((-300, 'gnl', rgb('4f6a94'), 1, 0), (-118, 'mis', rgb('c86a7e'), 1, 1), (136, 'mihail', rgb('6e7f4a'), -1, 0), (306, 'kas', rgb('b0713a'), -1, 0))): bust(b, X+dx, 690+5*gl(i), .62, yn, c, SUT, None, KISI[k]['ten'], uz=520); bas_(b, X+dx, 692+5*gl(i), .62, yn, -.16-.07*gl(i), k, golge=.1, gul=1., agiz=.45+.35*gl(i), goz=.35, kas=.6)
    b.boya(egri([(X-410, 862, 's'), (X-396, 836), (X+396, 836), (X+410, 862, 's'), (X+424, 1100), (X, 1110), (X-424, 1100)]), (255, 250, 242), h=8, kab=24, doku='kumas'); [kivrim(b, [(X-360+90*i, 862), (X-366+91*i, 1040)], 18, (255, 250, 242), None, 2) for i in range(9)]; b.boya(daire(X, 842, 400, 22), (255, 252, 246), h=3, kab=10, doku='duz')
    semaver(b, X+12, 838, .86); [(b.boya(dik(X+q-15, 800, X+q+15, 836, 6), rgb('d8ecf0'), h=5, kab=8, doku=None, a=.9), b.altin(dik(X+q-15, 800, X+q+15, 836, 6), 1.6)) for q in (-280, -160, 170, 300)]; nefes(b, X+36, 670, t, .8, a=.7, tohum=31); otluk(b, X-470, X+470, 1012, 46, 50, (40, 100), cic=6); [b.boya(daire(X+105+13*(i % 4), 826-9*(i//4), 9), rgb('b8283a'), h=4, kab=5, doku=None) for i in range(7)]
    # gülmeyen
    gz = goz_kirp(t, 11); kadin(b, 2800, 985, .98, 1, sal=rgb('a8465a'), otur=True, kol1=((-200, 470), (-40, 640)), kol2=((170, 480), (90, 650)), ifade=dict(goz=.72*gz, bak=(.5, .5), gul=-.35, kas=.35, golge=.1), basa=.07+.01*math.sin(t*1.3)); otluk(b, 2400, 3300, 1010, 44, 60, (30, 80), cic=6)
    # çocuk
    xc = 330+(t-a+.8)*96; xc = min(xc, 900); yu = xc/26. if xc < 900 else None; cocuk(b, xc, 960, .92, 1, yur=yu, kol1=((-208+24*math.sin(xc/26.), 470), (-150+92*math.sin(xc/26.), 650)), kol2=((200-24*math.sin(xc/26.), 470), (158-92*math.sin(xc/26.), 640)), ifade=dict(gul=.5, golge=.1, goz=1.*goz_kirp(t, 3), bak=(.6, 0))); otluk(b, 100, 1300, 1000, 45, 90, (30, 90), cic=9); b.restore(); cerceve(b); return b, dict(YAZ_L)
# ---- E04
def dusen(t, S):
    """Kayın ağaçlı yol; hanım uzaklaşır, mektup düşer, kırmızı kollu el alır."""
    b = Lake(S); a = s0('E04'); d = kel('E04', 'mektup'); v = kel('E04', 'Çocuk'); yaz_arka(b, t, 1500, 1.1); cayir_(b, 1500, 1., 720); b.boya(egri([(1180, 716, 's'), (1240, 716, 's'), (1130, 800), (1180, 900), (1500, 1120, 's'), (330, 1120, 's'), (760, 900), (980, 800)]), rgb('e8cf98'), h=2, kab=30, doku='kuru', ton=(0, 720, 0, 1080, rgb('f6e6bc'))); [kayin(b, x, y, by, k, w) for x, y, by, k, w in ((880, 760, 760, 3, 30), (1360, 752, 760, 4, 28), (620, 830, 900, 5, 46), (1580, 826, 900, 6, 44), (250, 980, 1200, 7, 78), (1820, 960, 1200, 8, 74))]
    p = (t-a+.8); s_ = .84*math.exp(-.125*max(0, p)); xw = 930+36*p+10*s_*math.sin(t*3.2); yw = 716+250*s_*1.0; kadin(b, xw, yw, s_, 1, arka=True, sal=rgb('a8465a'), sala=.05*math.sin(t*3.2), kol1=((-190, 500), (-70, 700)), kol2=((180, 500), (60, 680)), ifade=dict(goz=.6, bak=(.4, .6), gul=-.3), basa=.05)
    q = ln(t, d-.35, d+1.5); al = sm(t, v+.1, v+.9); kx, ky = 1000, 930
    if q > 0: x = lerp(950, kx, q)+70*math.sin(q*9)*(1-q); y = lerp(820, ky, q**1.4); s = lerp(.34, 1.05, q); b.sis(daire(x+6, ky+36, 100*s*q, 18*q), rgb('7a5a30'), .5*q*(1-al), 10); mektup(b, lerp(x, 1010, al), lerp(y, 610, al), s*(1+.35*al), 1.9*math.sin(q*8)*(1-q)*.6-.12*(1-al)+.10*al)
    if al > 0 or t > v-.5: w = sm(t, v-.5, v+.15); X, Y = lerp(lerp(-160, 890, w), 860, al), lerp(lerp(1130, 930, w), 616, al); kol(b, [(-200, 1190), (lerp(120, 380, w), lerp(1150, 1010-110*al, w)), (X-70, Y+10*(1-al))], 168, 112, rgb('d5412a'), 'tut' if w > .95 else 'acik', 1.35, tohum=5)
    b.restore() if False else None; otluk(b, -40, 520, 1080, 51, 36, (60, 170), cic=5); otluk(b, 1420, 1960, 1080, 52, 36, (60, 170), cic=5); cerceve(b); return b, dict(YAZ_L)
# ---- E05
def dusun(t, S):
    """Çocuk mektuba bakar; iki yanında iki ihtimal: kızaran yüz, ağlayan yüz."""
    b = Lake(S); a = s0('E05'); ki = kel('E05', 'Yüzü'); ag = kel('E05', 'Vermesem'); kos = kel('E05', 'Koşmuş'); yaz_arka(b, t, 700, 1.25, konak=None, gx=-900); cayir_(b, 700, 1.15, 760)
    for i, (x, t0, kw) in enumerate(((330, kel('E05', 'her şeyi')-.3, dict(allik=1., goz=.35, gul=-.2, kas=.7, bak=(-.5, .9))), (1590, ag+.1, dict(goz=.5, gul=-.7, kas=.9, bak=(-.3, .8), allik=.4)))):
        v = sm(t, t0, t0+.9)
        if v <= 0: continue
        b.save(); b.tasi(x, 420+30*(1-v)); b.olc(.7+.3*v); bulut(b, 0, 250, 1.35, 5+3*i, a=v); q = daire(0, -10, 262, 280); b.kat(v); b.boya(q, rgb('fbe9c8') if i == 0 else rgb('b8d4e4'), h=4, kab=30, doku='duz'); b.save(); b.kirp(q); yn = 1 if i == 0 else -1; bust(b, 0, -40, 1.42, yn, KREM, SUT, None, KISI['hanim']['ten'], yaka='gomlek', uz=420); b.boya(egri([(-250, 330), (-180, 190), (-96, 170), (-20, 300), (70, 176), (170, 190), (240, 330)]), rgb('a8465a'), h=8, kab=20, doku='kumas'); bas_(b, 4, -36, 1.42, yn, .10, 'hanim', golge=.1, **kw)
        if i == 0: g = sm(t, ki, ki+.8); [b.sis(daire(q_, 6, 44, 34), rgb('e2564a'), .36*g, 22) for q_ in (-34, 78)]
        else: [(lambda w: fir(b, egri([(X_, -34+92*w), (X_-8, -14+92*w), (X_, -6+92*w), (X_+8, -14+92*w)]), (214, 240, 250), .95*math.sin(math.pi*min(1, w*1.05))))(((t-ag)*.55+j*.5) % 1) for j, X_ in enumerate((-62, 26)) if t > ag+.6]
        b.restore(); b.altin(q, 5, .95); b.altin(daire(0, -10, 272, 290), 2, .6); b.restore(); b.restore()
    bk = -1.*sm(t, a+.6, a+1.1)*(1-sm(t, ag-.2, ag+.3))+1.*sm(t, ag-.2, ag+.4); al = sm(t, ag+1.6, ag+2.2); y0 = 470; q = 3*math.sin(t*1.8); bust(b, 960, y0+q, 1.7, 1, rgb('d5412a'), rgb('d5412a'), None, KISI['cocuk']['ten'], yaka='gomlek', uz=620, omuz=.8); bas_(b, 964, y0+6+q, 1.7, 1, .06-.05*al, 'cocuk', golge=.1, goz=(.95+.2*al)*goz_kirp(t, 6), bak=(bk*(1-al)*.9+.5*al, .25-.6*al), kas=.5+.3*al, gul=-.15+.9*al, agiz=.05)
    mektup(b, 1000, 912+q, 1.5, -.08); kol(b, [(660, 1180), (700, 1010), (812, 930+q)], 170, 120, rgb('d5412a'), 'tut', 1.5, tohum=3); kol(b, [(1340, 1180), (1290, 1010), (1186, 930+q)], 170, 120, rgb('d5412a'), 'tut', 1.5, tohum=4, yon=-1); cerceve(b); return b, dict(YAZ_L)
def kosu(t, S):
    """Koşar; çiçekler çayırdan kalkıp demete girer."""
    b = Lake(S); a = kel('E05', 'Koşmuş'); m = kel('E05', 'mektubu'); cx = 900+(t-a+.8)*560; yaz_arka(b, t, cx, 1.1, konak=300); cayir_(b, cx, 1.12, 770); u = sm(t, a-.1, m-.2); f = cx/44.; X, Y = 860, 1010; hy = abs(math.sin(f))*24; tx, ty = X+270, Y-520-hy
    for i in range(18):                                                                     # uçan çiçekler
        t0 = a-.3+(m-a)*i/19; q = ln(t, t0, t0+.75)
        if 0 < q < 1: x0 = X+700-190*(i % 4)-300*q; x = lerp(x0, tx, q**1.6); y = lerp(1000, ty-90, sm(q))-150*math.sin(math.pi*q); b.save(); b.tasi(x, y); b.don(q*5+i); cicek(b, 0, 60, lerp(.75, .6, q), i*3+1, 1., t); b.restore()
    b.sis(daire(X+10, Y+8, 150-hy, 16), rgb('1e4a20'), .45, 10); cocuk(b, X, Y, 1.34, 1, yur=f, egil=.13, kol1=((-150, 470), (250, 520)), kol2=((230, 470), (330, 440)), el1='tut', el2='acik', ifade=dict(gul=1., agiz=.35, golge=.1, goz=1.1, bak=(.8, -.1), kas=.4), basa=-.08, once=lambda l: demetc(l, 300, 470, 2.05, .35, t, .12+.88*u, kurdele=0)); b.save(); b.tasi(-(cx*1.5) % 1400-1400, 0); [(b.save(), b.tasi(1400*k, 0), otluk(b, 0, 1400, 1080, 53, 80, (50, 140), cic=12), b.restore()) for k in range(4)]; b.restore(); cerceve(b); return b, dict(YAZ_L)
def saklar(t, S):
    """Mektup çiçeklerin içine kayar; demet el değiştirir."""
    b = Lake(S); a = kel('E05', 'mektubu'); v = kel('E05', 'öyle'); yaz_arka(b, t, 2300, 1.6); cayir_(b, 2300, 1.6, 800); b.sis(tum(), rgb('fff0c4'), .22, 1); mk = sm(t, a-.1, a+1.1); g = sm(t, v-.2, v+1.1); X, Y = lerp(860, 1090, g), lerp(790, 740, g)+4*math.sin(t*2); el_ = lerp(0, -.12, 1-g)
    kol(b, [(2060, 960), (1640, 900), (lerp(1560, X+96, sm(g, .1, .8)), lerp(900, Y+40, sm(g, .1, .8)))], 210, 130, KREM, 'tut' if g > .75 else 'acik', 1.5, ten=KISI['hanim']['ten'], yon=-1, tohum=8, ela=math.pi+.1); demetc(b, X, Y, 2.5, el_, t, 1., mk); e = 1-sm(t, a+.9, a+1.5); w = sm(g, .8, 1.)
    kol(b, [(-120, 1010), (360, 940), (X-64-330*w, Y+66+90*w)], 210, 136, rgb('d5412a'), 'tut' if w < .1 else 'acik', 1.55, tohum=6)
    if e > 0: xm, ym = X+lerp(-200, 4, mk)*2.5, Y+lerp(-250, -112, mk)*2.5; k = lerp(420, 0, sm(t, a-.7, a-.2)) if t < a else 0; kol(b, [(-200, 330), (xm-430-520*(1-e)-k, ym+110-200*(1-e)), (xm-190-520*(1-e)-k, ym+30-200*(1-e))], 180, 118, rgb('d5412a'), 'tut' if e > .9 else 'acik', 1.35, tohum=9)
    cerceve(b); return b, dict(YAZ_L)
# ---- E06-E07
ARI_T = lambda q: (lerp(2050, 965, sm(q, 0, 1.6))+120*math.cos(q*3.3)*sm(q, .5, 1.6)+60*math.sin(q*7.7), lerp(180, 430, sm(q, 0, 1.6))+90*math.sin(q*4.1)*sm(q, .3, 1.4)+26*math.cos(q*9))
def _bacak(b, H, F, L1, L2, w, col, cizme, o, yon=-1):
    """Kalçadan ayağa: diz yukarı kırılır; bot baldırın doğrultusunda."""
    d = max(1., math.hypot(F[0]-H[0], F[1]-H[1])); k = max(1., d/(L1+L2-1)); l1, l2 = L1*k, L2*k; a_ = math.acos(max(-1., min(1., (l1*l1+d*d-l2*l2)/(2*l1*d)))); f = math.atan2(F[1]-H[1], F[0]-H[0])+yon*a_; K = (H[0]+l1*math.cos(f), H[1]+l1*math.sin(f)); v = (F[0]-K[0], F[1]-K[1]); m = math.hypot(*v)
    b.boya(serit(ornek([H, ((H[0]+K[0])/2, (H[1]+K[1])/2), K, ((K[0]+F[0])/2, (K[1]+F[1])/2), (F[0]-v[0]/m*50*o, F[1]-v[1]/m*50*o)], 18), np.linspace(74, 44, 18)*w), col, h=6, kab=20); b.save(); b.tasi(*F); b.olc(o); bot(b, 0, 0, -math.atan2(v[0], v[1]), cizme); b.restore()
def uzanan(b, x, y, s, u, t, yur=None, ayak=0., ifade=None):
    """Çocuk: u 0 ayakta (ya da yürür), .45 oturdu, 1 sırtüstü. Ayaklar yerde kalır, kalça iner, sonra gövde arkaya yatar."""
    if u <= 0: cocuk(b, x, y, s, 1, yur=yur, kol1=((-206+24*math.sin(yur or 0), 450), (-150+90*math.sin(yur or 0), 640)), kol2=((200-24*math.sin(yur or 0), 450), (156-90*math.sin(yur or 0), 630)), ifade=ifade); return
    o = s*OLC; kb = COCUK['kb']; hk = 780; top = (1857-hk)*o*kb; L1, L2 = top*.53, top*.53; c = sm(u, 0, .42); z = sm(u, .36, .66); w = sm(u, .52, 1.); H = (x-lerp(0, 150, c), lerp(y-top, y-34*s, c)-10*math.sin(math.pi*c)); fx = x+lerp(6, 236, z); dr = lerp(0, .34, math.sin(math.pi*min(1, c)*.9))*(1-w)-1.50*w; nf = .008*math.sin(t*1.7)*w
    P_, C_ = COCUK['pant'], KOMUR; _bacak(b, (H[0]+16*s, H[1]), (fx+34*s, y-10-8*z), L1, L2, s, kar(P_, (0, 0, 0), .25), kar(C_, (0, 0, 0), .2), o)
    b.save(); b.tasi(*H); b.don(dr+nf); b.save(); b.kirp(dik(-600, -1200, 600, (COCUK['uz']+18-hk)*o*kb)); e1 = (lerp(-208, -330, w), lerp(440, 120, w)); cocuk(b, 0, top, s, 1, kol1=(e1, (lerp(-170, -150, w)-150*math.sin(math.pi*sm(u, .3, .8)), lerp(620, -40, w))), kol2=((lerp(206, 240, w), 440), (lerp(170, 200, w), 620)), ifade=ifade, basa=-.10*w+.10*math.sin(math.pi*sm(u, .1, .7))); b.restore(); b.restore()
    _bacak(b, (H[0]-10*s, H[1]+4), (fx, y-4*z+ayak*60*z), L1, L2, s, P_, C_, o)
def golgede(t, S):
    """Ihlamurun altı: hanım, yanında demet, otların üstünde uyur gibi yapan çocuk; altın arı; demetten düşen mektup."""
    b = Lake(S); a = s0('E06'); uz = kel('E06', 'Çocuk')-.2; r_ = s0('E07'); kv = kel('E07', 'sallamış'); d = kel('E07', 'içinden'); z = 1.02+.05*sm(t, a, s1('E07')); yaz_arka(b, t, 2600, 1.1, konak=None); cayir_(b, 2600, 1., 740); b.save(); kamera(b, 960, 540, z); ihlamur(b, 1500, 850, 1.45, 5)
    koy = sm(t, a+.3, a+1.5); kal = sm(t, kv-.7, kv-.1); bit = sm(t, d+1.6, d+2.4); sl = math.sin((t-kv)*13)*sm(t, kv-.2, kv)*(1-sm(t, kv+1.1, kv+1.5)); X, Y, s = 1290, 985, 1.08; hx = lambda px, py: (X+px*s*OLC, Y+(py-960)*s*OLC)
    P1 = np.array([330., 560.]); P2 = np.array([-560., 800.]); P3 = np.array([-250+190*sl, 150+70*abs(sl)]); P = P1*(1-koy)+P2*koy; P = P*(1-kal)+P3*kal; an = lerp(lerp(.1, -1.15, koy), -.3+.9*sl, kal); bs = ari_yak = sm(t, r_+1.2, r_+1.8)
    bilek1 = P+np.array([20, 40.]); serb = koy*(1-kal); B1 = bilek1*(1-serb)+np.array([-90., 760.])*serb; dr = np.array([-128., 292.]); D1 = (dr+B1)/2+np.array([-70., 90.])
    kadin(b, X, Y, s, 1, sal=rgb('a8465a'), otur=True, kol1=(tuple(D1), tuple(B1)), kol2=((180, 480), (130, 700)), el1='tut' if serb < .5 else 'gevsek', ifade=dict(goz=(.7+.45*bs)*goz_kirp(t, 12), bak=(.75*(1-bs)-.7*bs, .1-.4*bs+1.2*bit), gul=-.3, kas=.35+.5*bs, golge=.1, agiz=.12*bs), basa=.03-.10*bs, tut=(lambda l: demetc(l, P[0], P[1], 1.75, an, t, 1., 1. if t < d else 0., kurdele=1)))
    # çocuk yürür, çömelir, oturur, arkaya uzanır
    gel = sm(t, a-.2, uz-.35); yat = ln(t, uz-.25, uz+1.55); gk = sm(t, kel('E06', 'gözünü'), kel('E06', 'gözünü')+.4); tk = sm(t, r_+.9, r_+1.4)*(1-sm(t, kv, kv+.4)); uzanan(b, lerp(-120, 640, gel), 968, 1.06, yat, t, yur=(lerp(-120, 640, gel)/27.) if 0 < gel < 1 else None, ayak=.10*math.sin(t*2.1)*(1-sm(t, r_+.6, r_+1.2)), ifade=dict(goz=lerp(.9*goz_kirp(t, 14), .07, gk)+.28*tk, gul=.25, golge=.1, bak=(.6, .3), kas=.3))
    q = ln(t, d, d+1.1)
    if q > 0: x0, y0 = hx(-300, 120); mektup(b, lerp(x0, 1010, q)+40*math.sin(q*8)*(1-q), lerp(y0, 965, q**1.6), .80, 2.2*math.sin(q*7)*(1-q)-.15)
    otluk(b, -60, 1000, 1056, 61, 90, (30, 84), cic=9); otluk(b, 900, 1980, 1078, 62, 70, (40, 110), cic=9); b.restore()
    qa = t-r_+.1
    if 0 < qa < 6.5: k = sm(t, kv+.9, kv+2.2); f = lambda w: (lambda p, k_: (p[0]+900*k_, p[1]-500*k_))(ARI_T(w), sm(w+r_-.1, kv+.9, kv+2.2)); iz = [f(max(0, qa-.55+.55*i/24)) for i in range(25)]; x, y = f(qa); x2, y2 = f(qa+.03); b.save(); b.tasi(x, y); yn = 1 if x2 > x else -1; b.restore(); ari(b, 0, 0, .001, t, iz=iz); b.save(); b.tasi(x, y); b.olc(yn, 1); ari(b, 0, 0, 1.25, t, .3*math.atan2(y2-y, abs(x2-x)+1e-3)); b.restore()
    cerceve(b); return b, dict(YAZ_L)
# ---- E08-E09
def yuzu(t, S):
    """Çocuğun yumulu gözleri; göz kapağının altında dünya altın."""
    b = Lake(S); a = s0('E08'); g = sm(t, s0('E09')-.4, kel('E09', '"O')+1.6); sk = sm(t, a, a+.7); b.save(); b.tasi(960, 540); b.olc(1.7+.10*sm(t, a, s1('E09')+1)); b.tasi(-960, -560); yaz_arka(b, t, 2600, 1.1); cayir_(b, 2600, 1., 640)
    b.save(); b.tasi(1400, 742); b.olc(.60); kadin(b, 0, 0, 1., -1, sal=rgb('a8465a'), otur=True, kol1=((-60, 470), (150, 420)), kol2=((190, 470), (190, 400)), el1='tut', el2='tut', ifade=dict(goz=.5, bak=(.5, .9), gul=.1, kas=.9, golge=.1, allik=.9), basa=.12, tut=lambda l: kagit(l, [(120, 270), (290, 250), (310, 420), (130, 430)], 5, satir=5)); b.restore(); b.restore(); b.sis(tum(), rgb('fff0c4'), .20, 1)
    b.save(); b.tasi(700, 680); b.don(-math.pi/2*.80+.01*math.sin(t*1.6)); bust(b, 0, 0, 2.3, 1, rgb('d5412a'), rgb('d5412a'), None, KISI['cocuk']['ten'], yaka='gomlek', uz=520, omuz=.8); bas_(b, 4, 4, 2.3, 1, -.05, 'cocuk', isik=1, golge=.05, goz=.05, gul=.3+.2*g, kas=.5-.9*sk+.5*g, cat=.6*sk*(1-g), allik=.7); b.restore(); otluk(b, -60, W+60, 1090, 63, 80, (90, 250), cic=10, s=1.5); G = daire(840, 480, 1200, 800); b.incelt(G, .80*g, 200); b.isik(G, (255, 176, 70), .20*g, 200); cerceve(b); return b, dict(YAZ_L)
# ---- E10
def memur_sapka(b): b.boya(egri([(-104, -96), (-96, -150), (-30, -196), (60, -192), (108, -146), (104, -98), (60, -116), (-40, -116)]), rgb('2b3348'), h=9, kab=40, doku='duz'); b.boya(egri([(-104, -98), (-100, -122), (0, -140), (106, -122), (104, -98), (40, -116), (-40, -116)]), rgb('8c2a22'), h=3, kab=8, doku=None)
def geri(t, S):
    """Yine siyah sahne: iki baş yan yana; memur elinde kâğıtla girer."""
    b = Lake(S); a = s0('E10'); m = kel('E10', 'Sahneye'); z = 1.7; b.save(); kamera(b, 600, 470, z); meydan_arka(b, t, 600, z); b.restore(); f = 1-sm(t, m-.1, m+.7); yk_, gk_, _ = cevir(t, m+.3, -1); w = sm(t, m-.3, s1('E10')+.5); xm = lerp(2360, 1470, w); q = 3*math.sin(t*1.5)
    bust(b, 1040, 520-q*.5, 1.32, math.copysign(lerp(.94, 1, (abs(yk_)-.5)*2), yk_), rgb('4d6a4a'), NAR, None, KISI['momb']['ten'], yaka='dik', uz=760); bas_(b, 1040+4*yk_, 524-q*.5, 1.32, yk_, -.10*f, 'momb', golge=.35, goz=(1.-.15*f)*goz_kirp(t, 9)*gk_, bak=(.6, .1), kas=.5*(1-f)+.2, gul=.35*f)
    bust(b, 560, 530+q, 1.32, 1, BAHAR, SUT, NAR, uz=760); bas_(b, 566+12*f, 534+q, 1.32, 1, .08*f, 'dos', golge=.35, goz=.9*goz_kirp(t, 4), bak=(.8, .1), kas=.3+.3*(1-f), gul=.3*f, agiz=.1*f)
    if w > 0: st = 6*abs(math.sin(xm/50.))*(1-w); adam(b, xm, 1560-st, 1.62, -1, 'memur', rgb('37415c'), 'dik', ic=rgb('8c2a22'), uz=1350, kol1=((-190, 540), (150, 520)), kol2=((230, 520), (300, 480)), el1='tut', el2='tut', baslik=memur_sapka, ifade=dict(golge=.3, goz=.7, bak=(.3, .6), kas=-.1, cat=.3), basa=.05, once=None, ust=lambda l: kagit(l, [(150, 330), (420, 300), (440, 620), (160, 640)], 9, satir=12))
    kar_yag(b, t, 80, 22, 60, (2, 6), -30, .9); cerceve(b); return b, dict(ASKER_L)
PLAN = [('fisilti', s0('E01')-.7, fisilti, dict(sure=1.1, merkez=(1300, 500), en=440)), ('konakta', s0('E03')-.8, konakta, dict(sure=1.2, merkez=(960, 300), en=520)), ('dusen', s0('E04')-.6, dusen, dict(sure=1.1, aci=.4)), ('dusun', s0('E05')-.6, dusun, dict(sure=1.0, merkez=(1000, 800), en=440)), ('kosu', kel('E05', 'Koşmuş')-.6, kosu, dict(sure=.9, aci=0.)), ('saklar', kel('E05', 'mektubu')-.5, saklar, dict(sure=.9, merkez=(1100, 560), en=440)), ('golgede', s0('E06')-.7, golgede, dict(sure=1.1, merkez=(1290, 700), en=440)), ('yuzu', s0('E08')-.6, yuzu, dict(sure=1.1, merkez=(700, 700), en=440)), ('geri', s0('E10')-.8, geri, dict(sure=1.4, merkez=(960, 540), en=520))]
