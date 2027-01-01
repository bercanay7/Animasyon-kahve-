"""H: Üçüncü kaşık. I: Oğlum. Renk yok; yalnız mürekkep."""
from ortak import *
import ortak
from s_b import yazar, KISI, GIY
from s_a import zemin, yatay, tutulan, KAS, _yakin, _masa
import s_g
from esya import tahtaat
KRK = rgb('8f8272')
# ---- H01: dokunulmayan yemek
def _kamp(b): b.boya(tum(), rgb('cfc7b6'), ton=(0, 0, 0, 500, rgb('ece0c6'))); dag(b, 211, 330, 40, rgb('b3aa9c'), rgb('d8ccb4'), 1100, 1.); q = dik(-100, 420, W+100, H+100); b.boya(q, rgb('d5c6a4')); ordugah(b, 212, 440, 520, 26, .3, .6, [rgb('bfae90'), rgb('a9a294'), rgb('c8b8a0'), rgb('9fa0a0')])
def lokma(t, S):
    a, e = s0('H01')-1.2, s1('H01')+1.3; b = Tuval(S); b.save(); kamera(b, 960, lerp(520, 600, sm(t, a, e)), lerp(1.0, 1.10, sm(t, a, e))); sakla(b, 'kamp', _kamp, 1.15)
    al = lambda q: dict(huz=1.7, gul=-1.6, kas=-.3, **q)
    for i, (x, y, s, yn, bk, yz, eg, sg) in enumerate((
        (1290, 408, .66, 1, (-.9, -.1), al(dict(goz=.9)), -.2, dict(b=(60, 500), a=.2, p='dur')),                                                  # başka yere bakan
        (690, 400, .68, 1, (.3, .9), al(dict(goz=.10)), 2.0+.10*math.sin(t*6.), dict(b=(150, 118+3*math.sin(t*6.)), a=-2.75, p='tut', d=(250, 300))),   # yüzünü kapatan
        (985, 436, .70, -1, (.2, .9), al(dict(goz=.70)), .9, dict(b=(60, 500), a=.2, p='dur')),                                                     # kâseye bakan
        (330, 520, .86, 1, (.3, .85), al(dict(goz=.30)), 1.7, dict(b=(70, 510), a=.2, p='dur')),                                                    # başı düşen
        (1610, 510, .84, -1, (.4, .6), al(dict(goz=.8)), .5, dict(b=(150, 470-26*sm(t, a+1.2, a+2.4)+52*sm(t, a+3., a+4.4)), a=.1, p='kalem', e=lambda q: tutulan(q, math.pi-.15, .9))))):    # kaşığı indiren
        asker_(b, x, y+nef(t, i)*1.2, s, yn, kar(KRK, MUREKKEP, .12*(i % 3)), 1400+i, bak=bk, yuz=dict(yz, goz=yz['goz']*goz_kirp(t, i, 4.5)), egil=eg, sag=sg, golge=(0, 16, .4, 20), alt='bagdas')
    sini(b, 960, 1010, 780, 130); kase(b, 960, 950, 1.3); buhar(b, 960, 900, t, .7*(1-sm(t, a, e-1.5)), 200, c=rgb('e6dcc6')); [kasik(b, x, y, r, 1.05) for x, y, r in ((420, 985, .1), (640, 1048, -.06), (1180, 1052, math.pi+.10))]; b.restore(); return b, dict(isik=500, doy=.07)
# ---- H02: mürekkep durmaz, kâğıdın bir yanı çöker
def _rahley(b): b.boya(tum(), rgb('6a6058')); [b.kontur(dik(-100, -40+150*i, W+100, 110+150*i), 4, en=90) for i in range(9)]; b.yika(tum(), MUREKKEP, .25)
def yahyaz(t, S):
    a = s0('H02')-.9; b = Tuval(S); b.save(); kamera(b, 900, 540, 1.0+.05*sm(t, a, a+3)); sakla(b, 'kamp', _kamp, 1.15); yazar(b, t, 640, 330, 1.05, 'yahya', .2+.3*sm(t, a, a+3), dict(bak=(.5, .9), huz=1., gul=-.6, goz=.8*goz_kirp(t, 4))); b.restore(); return b, dict(isik=500, doy=.07)
def meded(t, S):
    """İkinci satırın bir yanı çöker: harfler yerinden kayar, ıslak mürekkep aşağı süzülür. Kâğıt yırtılmaz."""
    a, c, e = kel('H02', 'Meded')-.5, kel('H02', 'Bu cihanın'), s1('H02'); yk_ = kel('H02', 'yıkıldı'); b = Tuval(S); b.save(); kamera(b, 960, 540, 1.0+.06*sm(t, a, e+2)); sakla(b, 'rahley', _rahley, 1.1); u1, u2 = ln(t, a+.4, c-.1), ln(t, c, yk_+.5); dd = sm(t, yk_+.15, e+1.5); kx = 1000
    kagit(b, 960, 545, 1240, 860, 0, rgb('e9dfc9'), altin_=False); uc = None; b.save(); b.kirp(dik(345, 120, 1575, 970)); sag = dik(kx, -200, 2000, 1300); sol = dik(-200, -200, kx, 1300)
    b.save(); b.kirp(sag); [yaziz(b, 430, 1490, 360+190*i, 50, 221+i, u) for i, u in ((0, u1), (1, u2)) if u > 0]; b.restore()
    N = 26                                                                                 # sol yarı: her harf kendi ağırlığıyla iner
    for k in range(N):
        xa, xb = lerp(345, kx, k/N), lerp(345, kx, (k+1)/N); w = ((kx-(xa+xb)/2)/(kx-345)); dy = (150*w**1.7+16*w*math.sin(k*2.3))*dd; b.save(); b.tasi(xb, 550); b.don(-.24*w*dd); b.tasi(-xb, -550+dy); b.kirp(dik(xa-1, 440, xb+1, 700)); (yaziz(b, 430, 1490, 550, 50, 222, u2) if u2 > 0 else None); b.restore()
    b.save(); b.kirp(dik(-200, -200, kx, 440)); yaziz(b, 430, 1490, 360, 50, 221, u1) if u1 > 0 else None; b.restore()
    for i in range(8):                                                                     # süzülen mürekkep
        g = ln(t, yk_+.5+.14*i, yk_+3.3+.14*i); x = 450+62*i+12*math.sin(i*3.); w = (kx-x)/(kx-345); y0 = 562+150*w**1.7*dd; h = (70+130*abs(math.sin(i*2.1)))*sm(g)
        if g > 0: b.hat(firca([(x, y0), (x+3*math.sin(i), y0+h*.5), (x, y0+h)], 6+3*math.sin(i*1.7), uc=(1, .55)), MUREKKEP, .9); b.hat(daire(x, y0+h, 5+1.6*math.sin(i)), MUREKKEP, .9)
    b.restore(); g = 1-sm(t, yk_+.3, yk_+1.3); v = u2 if u2 > 0 else u1; uc = (lerp(430, 1490, v), 550 if u2 > 0 else 360)
    if g > 0 and t > a: b.save(); b.tasi(0, 700*(1-g)); el_yazan(b, uc[0]-2, uc[1]+4*math.sin(t*17), 1.5, GIY['yahya'][0], None, KUM, KISI['yahya']['ten'], kol=((900, 700), (400, 320))); b.restore()
    b.restore(); return b, dict(isik=300, doy=.06)
# ---- I01: babaannenin yanındaki yer
def kucuk(t, S):
    """Mahidevran ile torunu sofrada. Sonra çocuğun rengi çekilir, yeri çıplak kâğıt kalır; kadının omzundaki eli havada kalır, sonra iner."""
    a, e = s0('I01'), s1('I01'); k = kel('I01', 'öldürdüler'); m = kel('I01', 'Yanında'); gi = sm(t, k-.5, k+1.7); dn = sm(t, k+1.2, k+3.2); z = sm(t, k+.6, e+4.2); b = Tuval(S); b.save(); kamera(b, lerp(930, 940, z), lerp(520, 610, z), lerp(1.02, 1.22, z)); sakla(b, 'kucukm', _kucukm, 1.45); ys = sal(t, a+.2, m+1.)
    du = sm(t, k+2.6, k+5.)                                                                 # el, çocuğun omzundaydı; o gidince bir süre havada kalır
    if gi < 1: b.kat(1-gi); kisi(b, 1150, 560+nef(t, 3)*.9, 1.30, -1, 'torun', dict(bak=(.45, lerp(.55, -.35, sm(t, m, m+.9))), gul=.45*(1-sm(t, k-1.4, k-.4)), goz=goz_kirp(t, 6, 3.1)), egil=.25+.5*ys, sag=dict(b=(-60+lerp(0, 6, ys), 300), a=.7, p='kalem'), golge=(0, 20, .45, 26)); b.restore()
    kisi(b, 560, 400+nef(t)*.9, 1.30, 1, 'annei', dict(bak=(lerp(.85, .6, dn), lerp(.55, .95, dn)), huz=.7+.9*dn, gul=lerp(lerp(.15, -.5, gi), -1., dn), goz=lerp(.95, .45, dn)*goz_kirp(t, 3)), egil=lerp(.35, 1.1, dn), sag=dict(b=(lerp(330, 226, du), lerp(352+2*math.sin(t*1.3), 452, du)), a=.42+.30*gi, p='dur', d=(196, 372)), golge=(-30, 24, .42, 26))
    if gi > 0: b.yika(daire(1150, 700, 300, 330), rgb('efe7d6'), .55*math.sin(min(1, gi*1.1)*math.pi*.5)*(1-.45*sm(gi, .6, 1)), 60)
    sini(b, 960, 1030, 900, 150); kase(b, 1100, 975, 1.0); buhar(b, 1100, 915, t, .55*(1-gi), 170, c=rgb('e6dcc6')); oy_ = sal(t, a+.3, k-1.1, 5)*(t < k-1.1); tahtaat(b, 1300+34*oy_, 944-16*abs(oy_), .92, yon=-1, a=-.10*oy_, eski=.9); b.restore(); return b, dict(isik=960, doy=lerp(.34, .06, gi))
def _kucukm(b): b.boya(tum(), rgb('a9a294')); d = dik(-300, -300, W+300, H+300); b.desen(d, karanfil(rgb('8a7f74'), rgb('7f8676')), 0, 0, 1.7, a=.6); b.yika(d, MUREKKEP, .12); k = dik(-300, 860, W+300, H+300); b.boya(k, rgb('8a7a70')); b.kontur(k, 5, en=90)
# ---- H06: sofrada bir kişi
def _odab(b): zemin(b, 0., 0., 0)
KISI['babae'] = dict(KISI['babay'], sac=rgb('e2ddd2'), tel=rgb('8f887e'), yas=1.5, zayif=1.25, goz=rgb('5a5248')); GIY['babae'] = GIY['babay']
def yalniz(t, S):
    """Yaşlı adam önündeki kaşığa bakar; sonra öbürlerine. Kadraj açılır, yanında kimse yoktur."""
    a, g = s1('I08')+2., s1('I08')+4.; e = s0('I01')-1.4; b = Tuval(S); u = sm(t, g+.2, e); k1, k2, k3 = sm(t, a-2.6, a-1.4), sm(t, a+.3, a+1.3), sm(t, g+.4, g+2.2); b.save(); kamera(b, lerp(600, 960, u), lerp(530, 540, u), lerp(1.72+.05*sm(t, a-3, g), 1.0, u)); sakla(b, 'odab', _odab, 1.75)
    kisi(b, 430, 440+nef(t)*.9, .98, 1, 'babae', dict(bak=(lerp(lerp(.15, .75, k1), .95, k2)*(1-.55*k3), lerp(lerp(.9, .6, k1), .35, k2)*(1-k3)+.95*k3), huz=1.5+.6*k2, gul=-1.2-.3*k2, kas=-.4, cat=.1, agiz=0., goz=lerp(.82, .20, k3)*(1-.9*sal(t, a+1.0, a+2.0, 1))*goz_kirp(t, 2, 5.6)), egil=lerp(.9, .5, k2)+1.2*k3+.05*k2*math.sin(t*7.), sag=dict(b=(120, 492), a=.25, p='dur'), golge=(46, 26, .42, 24)); sini(b, 960, 985, 800, 130); kase(b, 930, 925, 1.05); [(b.yika(firca([(x-90, y+6), (x, y+20), (x+70, y+24)], 24, uc=(.4, .2)), SEPYA, .5, 8), kasik(b, x, y, r, 1.05)) for x, y, r in ((500, 958, math.pi+.05), (1010, 1030, .0), (1420, 965, .12))]; b.restore(); return b, dict(isik=500, doy=.07)
# ---- I02-I03: iki kâğıt, bir söz
def _masai(b): b.boya(tum(), rgb('4a3e3a')); b.desen(tum(), altigen(rgb('5a4c46'), rgb('665650'), rgb('5a3a36')), 0, 0, 2.2, a=.7); b.yika(tum(), MUREKKEP, .25)
def gen(m, boy, font='EBGaramond_500Medium.ttf'): yazi(Tuval(.05), 'a', 0, 0, boy, a=0.); f = ortak._YF[(font, boy)]; return sum(f.getWidths(f.textToGlyphs(m)))
def oglum(t, S):
    """Solda genç babanın mektubu, sağda yaşlı padişahın buyruğu. İkisinde de aynı söz; üst üste gelir."""
    a = s0('I03')-.9; o1, o2 = kel('I03', 'Merhum'), kel('I03', 'oğlum', 0); g, e = s1('I03')+.9, s0('I04')-4.4; m3 = s1('I03')+1.9; b = Tuval(S); ay = sm(t, g-1.0, g+.2); bi = sm(t, m3+.4, m3+2.1); b.save(); kamera(b, 960, 540, lerp(1.0, 1.14, bi)+.035*ln(t, a, e+1)); sakla(b, 'masai', _masai, 1.25); X = lerp(960, 1400, ay)-58*bi; XL = lerp(-500, 520, ay)+58*bi; gel = sm(t, a-.2, a+1.); yy = lerp(1160, 0, gel); BY = 76; u = ln(t, a+.8, o1-.1); so = 1-sm(t, m3-.25, m3+.55)
    if ay > 0: kagit(b, XL, 540, 800, 940, -.02, rgb('f4e6c8'), altin_=True); [yaziz(b, XL-310, XL+310-(80 if i == 0 else 0), 200+90*i, 24, 310+i, 1., rgb('5a4a3c'), .6) for i in (0, 1, 2, 6, 7)]
    kagit(b, X, 540+yy, 800, 940, .02, rgb('e9dcc0'), altin_=False); [yaziz(b, X-310, X+310-(80 if i == 0 else 0), 200+90*i+yy, 24, 320+i, min(1, max(0, u*5-j)), rgb('5a4a3c'), .6) for j, i in enumerate((0, 1, 2, 6, 7)) if u*5 > j]; w_ = gen('oğlum', BY)
    def satir(xo, on, v1, v2, son=None, vs=0., so2=1.):                                            # "on" + oğlum; oğlum ayrı çizilir ki yerinden kalkabilsin
        wo = gen(on+' ', BY); x0 = xo-(wo+w_)/2; (yazi(b, on, x0, 560, BY, v1, so, orta=False, renk_=MUREKKEP) if v1 > 0 and so > .01 else None); (yazi(b, son, xo, 654, BY*.72, vs, so, renk_=MUREKKEP) if son and vs > 0 and so > .01 else None); xs, hh = lerp(x0+wo, 960-w_*.85, bi), lerp(560, 575, bi)
        if v2 > 0 and so2 > .01: b.save(); b.tasi(xs, hh); b.olc(lerp(1., 1.7, bi)); yazi(b, 'oğlum', 0, 0, BY, v2, so2, orta=False, renk_=NAR); b.restore()
    if t > o1: satir(X, 'Merhum', ln(t, o1, o1+.7), ln(t, o2-.05, o2+.6), None, 0.)
    if ay > .5: satir(XL, 'Gözümün nuru,', sm(ay, .5, .9), sm(ay, .5, .9), so2=1-sm(bi, .40, .66))
    isik_(b, 960, 545, 620, rgb('ffe7b0'), .35*bi); b.restore(); return b, dict(isik=960, doy=lerp(.48, .85, bi))
# ---- I04: avlu, yirmi yedi yıl
MV = [(rgb('c3cfd6'), rgb('ece2c8'), rgb('a9b48c')), (rgb('b4cdd2'), rgb('f2e6c0'), rgb('8f9f74')), (rgb('cdbfa9'), rgb('ecd8b4'), rgb('b99a66')), (rgb('bcc2c9'), rgb('e4e4df'), rgb('dedcd3'))]
def _fidan():
    r = rg(371); D = []
    def dal(x, y, a, l, w, d, t0):
        x1, y1 = x+l*math.cos(a), y+l*math.sin(a); m = ((x+x1)/2+l*.11*math.sin(a)*r.choice((-1, 1)), (y+y1)/2-l*.11*math.cos(a)); D.append(((x, y), m, (x1, y1), w, d, t0))
        if d < 5: [dal(x1, y1, a+s+float(r.normal(0, .14)), l*float(r.uniform(.66, .84)), w*.62, d+1, t0+.15) for s in ((-.50, .40) if d % 2 else (-.42, .06, .52))]
    dal(0, 0, -1.50, 190, 44, 0, 0.); return D
FID = _fidan()
def _avlut(b, k):
    """Avlu: arkada alçak kubbeli taş yapı, önünde toprak ve taş peyke."""
    g1, g2, y = MV[k]; b.boya(tum(), g1, ton=(0, -50, 0, 560, g2)); dag(b, 51, 420, 60, kar(g1, rgb('8f8f9a'), .35), g2, 900, 1.2); kb = egri([(1290, 400, 's'), (1302, 300), (1400, 214), (1540, 190), (1680, 214), (1778, 300), (1790, 400, 's')]); b.boya(kb, rgb('9aa6ac')); [kivrim(b, [(1540+62*i, 206+6*abs(i)**1.6), (1540+74*i, 400)], 3, a=.45) for i in range(-3, 4)]; b.kontur(kb, 6, en=70); gv = dik(1262, 396, 1818, 740); b.boya(gv, rgb('cdbf9f')); r = rg(5); [b.tel(dik(float(x), float(z), float(x)+80, float(z)+34, 4), SEPYA, 2.6, .3) for x, z in zip(r.uniform(1262, 1730, 34), r.uniform(400, 700, 34))]; b.kontur(gv, 6, en=80); sc = dik(1244, 384, 1836, 416, 4); b.boya(sc, rgb('b9a684')); b.kontur(sc, 5, en=70); [(b.boya(q, rgb('8a7a66')), b.kontur(q, 5, en=50)) for q in (kemer(1330, 1420, 470, 620, .5), kemer(1660, 1750, 470, 620, .5))]; q = dik(1466, 502, 1614, 738, 3); b.boya(q, rgb('b8a886')); b.kontur(q, 5, en=60); q = dik(1484, 522, 1596, 738); b.boya(q, rgb('7a5233')); [b.hat(firca([(1484+28*i, 522), (1484+28*i, 738)], 3+2*(i == 2), uc=(1, 1), us=.03), MUREKKEP, .8) for i in (1, 2, 3)]; [b.hat(firca([(1484, y), (1596, y)], 6, uc=(1, 1), us=.03), rgb('3f3a3c')) for y in (540, 584)]; b.kontur(q, 5, en=50)
    dv = dik(-100, 600, 1262, 744); b.boya(dv, rgb('c0b294')); b.kontur(dv, 5, en=90); ds = dik(-100, 584, 1262, 614); b.boya(ds, rgb('a8806a')); b.kontur(ds, 5, en=80); z = dik(-100, 738, W+100, H+100); b.boya(z, y, ton=(0, 738, 0, 1080, kar(y, SEPYA, .2))); b.kontur(dik(-100, 736, W+100, H+200), 5, en=90); r = rg(6); [ot_(b, float(x), float(v), 1.1, r) for x, v in zip(r.uniform(0, 1900, 46), r.uniform(780, 1060, 46))] if k != 3 else None; b.yika(daire(930, 960, 130, 26), SEPYA, .45, 10)
    py = dik(330, 880, 690, 922, 6); b.boya(py, rgb('c9bda4')); b.kontur(py, 5.5, en=70); [(b.boya(dik(x, 920, x+46, 985), rgb('b0a48c')), b.kontur(dik(x, 920, x+46, 985), 5, en=50)) for x in (360, 614)]
AV0, AVS = s0('I04')-4.3, s0('J02')-1.1                                                   # avlu başlar; yüzyıllar biter
def _sehir(b, u, g):
    """Yüzyılların sonu: duvarın ardında apartmanlar yükselir, pencereler yanar."""
    r = rg(641)
    for i in range(13):
        x, w, h = -40+98*i+float(r.uniform(-12, 12)), float(r.uniform(70, 104)), float(r.uniform(130, 300))*sm(u, .04*i, .04*i+.45)
        if h < 6: continue
        q = dik(x, 592-h, x+w, 592); b.boya(q, kar([rgb('b9b0a8'), rgb('a9a6ac'), rgb('c4b6a2')][i % 3], rgb('4a4a66'), .55*g)); b.kontur(q, 3.6, en=50)
        for a in range(int(h//34)):
            for c in range(3): on = float(r.random()) < .45; b.boya(dik(x+12+c*(w-24)/3, 592-h+12+34*a, x+12+c*(w-24)/3+14, 592-h+30+34*a), kar(rgb('7f8a92'), rgb('f6c46a'), g if on else 0.), .9)
def avlu(t, S):
    """Bir fidan diker. Mevsimler döner; ağaç büyür, kadın küçülür, bir bahar peyke boş kalır. Sonra yüzyıllar."""
    a = AV0; b = Tuval(S); dk = a+1.5; N = 7; E2 = s0('I04')+1.1; Y1, Y2 = s1('I04')+.9, AVS-.1; yz = ln(t, Y1, Y2); M = 8; D = (E2-dk)/N; q = max(0., min(N, (t-dk)/D)); i = int(min(N-1, q)) if t < E2 else N; f = q-int(q) if t < E2 else 0.; yas = min(1., q/N); cz = sm(t, E2, E2+2.2); son = sm(t, E2-.5, E2+1.2)*(1-sm(yz, .0, .06))
    if yz > 0: q = M*yz; i = N+int(min(M-1, q)); f = q-int(q) if q < M else 1.
    kent = sm(yz, .52, .95); ak_ = sm(yz, .70, 1.); yk_ = ln(t, AVS, kel('J02', 'Yıllarca')+.7)**2
    ms = lambda j: (j % 4) if j < N else (j-N) % 4; b.save(); kamera(b, lerp(900, 1000, yas)+150*yk_, lerp(600, 530, yas)+40*yk_, lerp(1.14, 1.0, yas)+.30*yk_); sakla(b, 'avlu%d' % ms(i), lambda q_: _avlut(q_, ms(i)), 1.16); gc = sm(f, .70, 1.) if i < N else sm(f, .15, .95) if yz > 0 and i < N+M-1 else 0.
    if gc > 0: b.kat(gc); sakla(b, 'avlu%d' % ms(i+1), lambda q_: _avlut(q_, ms(i+1)), 1.16); b.restore()
    m = ms(i) if gc < .5 else ms(i+1); G = lerp(.24, 1., (yas**.8)); ol = lerp(.46, 1.40, yas**.9)*lerp(1., 1.62, yz**.7); (_sehir(b, kent, ak_), b.save(), b.kirp(dik(-100, 584, 1262, 746)), sakla(b, 'avlu%d' % m, lambda q_: _avlut(q_, m), 1.16), b.restore()) if kent > 0 else None; b.save(); b.tasi(930, 958); b.olc(ol); UC = []; r = rg(173)
    for p0, mm, p1, w, d, t0 in FID:
        v = ln(G, t0*1.1, t0*1.1+.22)
        if v <= 0: continue
        sw = 2.6*d*math.sin(t*1.3+d); Q = ornek([(p0[0]+sw*.7, p0[1]), (mm[0]+sw*.85, mm[1]), (p1[0]+sw, p1[1])], 12); n = max(2, int(12*v)); b.hat(serit(Q[:n], np.linspace(w, w*.66, 12)[:n]*lerp(.5, 1., yas)), rgb('4a3a30')); (UC.append((*Q[n-1], t0, d)) if d >= 2 or yas < .3 else None)
    for j, (x, y, t0, d) in enumerate(UC):
        for z in range(3):
            dx, dy, s = float(r.normal(0, 24)), float(r.normal(0, 20)), float(r.uniform(11, 21)); c1, c2, al = [(rgb('a3ad86'), rgb('c3c89c'), .9), (rgb('7f8f68'), rgb('98a67c'), .95), (rgb('b9835a'), rgb('cfa070'), .9), (None, None, 0)][m]
            if yz > 0 and i < N: pass
            if son > .5 and yz <= 0 or (yz > 0 and m == 0): g = 1. if yz > 0 else yay_(ln(cz, .5*(j % 11)/11, .5*(j % 11)/11+.35), 1.1); ([b.boya(daire(x+dx+s*.6*math.cos(o*1.257+j), y+dy+s*.6*math.sin(o*1.257+j), s*.55*g), [rgb('e9a9a4'), rgb('f0c0b8'), rgb('dd8f8e')][(j+z) % 3]) for o in range(5)], b.boya(daire(x+dx, y+dy, s*.24*g), rgb('a84a48'))) if g > .03 else None
            elif c1: b.boya(daire(x+dx, y+dy, s*lerp(.6, 1., yas), s*.7), c1 if (j+z) % 2 else c2, al*(1-sm(t, E2-.7, E2-.1) if yz <= 0 else 1.))
    b.restore()
    if m == 3 or (i < N and ms(i) == 3): al = (1-gc) if ms(i) == 3 else gc; r2 = rg(9); [b.boya(daire((x+30*math.sin(t+x)) % 1960-20, (z+110*t) % 1120-20, float(w)), rgb('f4f2ea'), al) for x, z, w in zip(r2.uniform(0, 1960, 90), r2.uniform(0, 1120, 90), r2.uniform(2.5, 6, 90))]
    if son > 0: r3 = rg(12); [(b.save(), b.tasi((float(x)+120*((t-E2)*.3+float(p))+40*math.sin(t*1.2+x)) % 1900, 260+(float(y)+90*(t-E2)) % 760), b.don(t*1.5+x), b.boya(egri([(-9, 0), (0, -6), (10, 0), (0, 6)]), rgb('e9a9a4'), sm(t, E2+1., E2+2.4)*(1-sm(yz, 0, .1))), b.restore()) for x, y, p in zip(r3.uniform(300, 1500, 34), r3.uniform(0, 760, 34), r3.random(34))]
    va = 1-sm(t, E2-D*.55, E2-.1)                                                          # kadın
    if va > 0:
        b.kat(va); ot = sm(t, dk-.5, dk+.7); ks = 'annei' if yas < .45 else 'anney'; sc = lerp(.66, .56, yas); ey = sal(t, a-.5, dk-.2)
        if ot < .5: kisi(b, 700, 600+nef(t)*.5, .70, 1, 'annei', dict(bak=(.6, .9), huz=.8, gul=-.3, goz=.75*goz_kirp(t, 3)), egil=1.3+.5*ey, alt='bagdas', sag=dict(b=(250, 420+20*ey), a=.5, p='uzat'), sol=dict(b=(270, 440+20*ey), a=.5, p='uzat'), golge=(-16, 12, .4, 14))
        else: b.kat(sm(ot, .5, 1.)); kisi(b, 500, lerp(560, 618, yas)+nef(t)*.5, sc, 1, ks, dict(bak=(.9, lerp(.3, -.25, yas)), huz=.7, gul=lerp(-.3, .05, yas), goz=lerp(.95, .7, yas)*goz_kirp(t, 3, 4.4)), egil=lerp(.3, 1.6, yas), alt='bagdas', sag=dict(b=(70, 470), a=.2, p='dur'), golge=(-16, 12, .4, 14)); b.restore()
        b.restore()
    if ak_ > 0: b.yika(tum(), rgb('3a3a66'), .55*ak_); isik_(b, 420, 560, 700, rgb('ffc98a'), .16*ak_)
    b.restore(); return b, dict(isik=900, doy=lerp(.16, .60, max(son, sm(yz, 0, .05))))
k_ = kel
PLAN = [('lokma', s0('H01')-1.2, lokma, dict(sure=1.0, erit=1, x=960, y=540)), ('yahyaz', s0('H02')-1.3, yahyaz, None), ('meded', k_('H02', 'Meded')-.5, meded, None), ('kucuk', s0('I01')-1.1, kucuk, None), ('oglum', s0('I03')-.7, oglum, None), ('avlu', AV0, avlu, None)]
