"""K: Kanca. Okun ucundaki kâğıt, okuyan, tutanlar, perde. Perdenin kırmızısı yeşile döner: yirmi yedi yıl önce."""
from ortak import *
from esya import *
from s_a import ok_, IPLIK, yatay, el_koy, tutulan, perde_sal, PS
from s_b import KISI, GIY
from s_f import _cadirb
def _mumlu(b, t, x=560, y=940, k=.60, r=1300): f = 1+.045*math.sin(t*9)+.03*math.sin(t*23); karart(b, k, rgb('2c1c30'), [(x, y, r*f, .96)])
# ---- A20: ok bezi deler, gövdesine sarılı kâğıt aşağı açılır
OKBOY = 500                                                                                # kancada, gecede ve babanın önünde aynı ok
def yirtik(b, x0, y0, an, s, t=0.):
    """Bezdeki yırtık: dik bir yarık, kenarı bize doğru kıvrılmış bez, çevresinde hafif gerginlik. Kâğıttan önce çizilir."""
    r = rg(31); g = s/2.7; b.save(); b.tasi(x0, y0); b.don(an*.5)
    for a_, l in ((2.75, 260), (3.1, 320), (3.5, 250), (2.3, 170), (3.95, 170), (.35, 150), (-.4, 140), (1.5, 120), (-1.5, 130)): c_, s_ = math.cos(a_), math.sin(a_); b.yika(firca([(c_*30*g, s_*70*g), (c_*(30+l*.5)*g+2*math.sin(t*1.7+a_), s_*(70+l*.5)*g), (c_*(30+l)*g, s_*(70+l)*g)], 30*g, uc=(.6, .05), us=.5), SEPYA, .20, 11*g)
    b.boya(egri([(-3*g, -96*g, 's'), (17*g, -46*g), (24*g, 2*g), (15*g, 52*g), (2*g, 104*g, 's'), (-15*g, 50*g), (-21*g, -4*g), (-13*g, -52*g)]), rgb('2c1b1c'))
    for yn, P in ((1, [(-3, -96, 's'), (17, -46), (24, 2), (15, 52), (2, 104, 's'), (34, 58), (46, 4), (33, -50)]), (-1, [(-3, -96, 's'), (-13, -52), (-21, -4), (-15, 50), (2, 104, 's'), (-36, 54), (-46, -2), (-31, -58)])): kv = egri([(q[0]*g, q[1]*g)+tuple(q[2:]) for q in P]); b.boya(kv, rgb('efdcb2') if yn > 0 else rgb('d3b988')); b.kontur(kv, 3.6*g)
    for i in range(16): u_ = float(r.uniform(-.8, .8)); sd = 1 if i % 2 else -1; l = float(r.uniform(12, 34))*g; sw = 5*math.sin(t*2+i); xx, yy = sd*40*g*(1-u_**2), 96*u_*g; b.hat(firca([(xx, yy), (xx+sd*l*.6, yy+sw*.4), (xx+sd*l+sw*.5, yy+7+l*.25)], 3.4*g, uc=(.9, .05)), rgb('f6e6bd') if i % 3 else MUREKKEP, .85)
    b.restore()
def okk(b, x0, y0, an, L0, s, ti=0.):
    """Bezi delmiş ok; (x0,y0) yırtık. Bezin dışında kalan kısım görünmez."""
    g = s/2.7; b.save(); b.tasi(x0, y0); b.don(an+.045*ti); b.kirp(dik(-2400, -260, 6, 260)); b.yika(firca([(-L0+20, 24*g), (0, 16*g)], 16*g, uc=(.3, 1)), SEPYA, .5, 7*g); ok_(b, -L0, 0, s, 0., OKBOY); b.restore()
def rulo_(b, x0, y0, an, d0, d1, s, t, ka=1.):
    """Kâğıdın oka sarılı kısmı ve iki sıkı bağ. ka: sarımın kalınlığı (açıldıkça incelir)."""
    b.save(); b.tasi(x0, y0); b.don(an); h = 9.6*s*ka; p = egri([(d0, -h, 's'), (d0*.5+d1*.5, -h-2), (d1, -h, 's'), (d1+7, 0), (d1, h*1.25, 's'), (d0*.5+d1*.5, h*1.25+2), (d0, h*1.25, 's'), (d0-7, 0)]); b.boya(p, rgb('efddb4')); b.save(); b.kirp(p); b.yika(dik(d0-20, h*.35, d1+20, h*1.6), SEPYA, .55, 6); b.yika(dik(d0-20, -h-6, d1+20, -h*.6), SEPYA, .25, 4); b.restore(); b.kontur(p, 4.2, en=90); [b.hat(firca([(d_, -h*.72), (d_+sg*3, 0), (d_, h*.9)], 2.4, uc=(.5, .5)), SEPYA, .6) for d_, sg in ((d1-5, 1), (d0+5, -1))]
    for i, u in enumerate((.17, .80)):
        x = lerp(d0, d1, u); [(b.hat(firca([(x+13*j-6, -h-3), (x+13*j+2, 0), (x+13*j-4, h*1.25+3)], 9.5, uc=(.8, .8), us=.15), IPLIK), b.hat(firca([(x+13*j-8, -h-1), (x+13*j, 0), (x+13*j-6, h*1.2)], 2.4, uc=(.5, .5)), rgb('c9ac7c'), .9)) for j in range(4)]
        for k_, (dx, dy) in enumerate(((-34, 54), (30, 62))): sw = 6*math.sin(t*2.3+i*2+k_); b.hat(firca([(x+14, h*1.1), (x+14+dx*.5, h*1.1+dy*.4), (x+14+dx+sw, h*1.1+dy)], 6, uc=(.9, .35)), IPLIK)
        b.boya(daire(x+14, h*1.12, 10, 8), IPLIK); b.kontur(daire(x+14, h*1.12, 10, 8), 2.6)
    b.restore()
OK1 = (1640, 236, -.030, 1290, 2.7, -1162, -222)                                            # yırtık x, y, açı, içerideki boy, ölçek, kâğıdın iki ucu
def kanca1(t, S):
    o = .14; v = t-o; g = kel('A20', 'gitme'); e = s1('A20'); b = Tuval(S); ti = math.exp(-max(0, v)*2.3)*math.sin(v*47)*(v > 0); ac = ln(t, o+.42, o+1.25); ac = yay_(ac, 1.1) if ac > 0 else 0.; yk = 1-sm(t, o+.25, o+1.35)
    z = lerp(1.0, 1.42, yk)+.05*math.exp(-max(0, v)*6)*(v > 0)+.13*sm(t, g-.1, e+.9); b.save(); kamera(b, lerp(960, 985, yk), lerp(lerp(540, 580, sm(t, g-.1, e+.9)), 345, yk), z, a=.007*ti); sakla(b, 'cadirb', _cadirb, 1.5); _mumlu(b, t, k=lerp(.50, .66, sm(t, g, e+.8)))
    X0, Y0, an, L0, s_, d0, d1 = OK1
    if v > -.03:
        w, h = d1-d0, 610; mx = (d0+d1)/2; px, py = X0+mx*math.cos(an), Y0+mx*math.sin(an)+h/2+2; rk = ln(v, -.03, .05); yirtik(b, X0, Y0, an, s_, t)
        if ac > .02: notk(b, px, py, w, h, an+.006*math.sin(t*1.7)*math.exp(-t*.4), ln(t, o+.75, g+.35), yay_(ln(t, g-.08, g+.42), 1.4) if t > g-.08 else 0., False, max(.05, ac))
        if 0 < ac < .995: b.save(); b.tasi(px, py); b.don(an); yy = -h/2+h*ac; q = dik(-w/2-12, yy-10, w/2+12, yy+lerp(40, 8, min(1, ac)), 16); b.boya(q, rgb('e2cfa4')); b.yika(dik(-w/2-12, yy+8, w/2+12, yy+44), SEPYA, .45, 7); b.kontur(q, 4, en=80); b.restore()
        okk(b, X0, Y0, an, L0*(1-(1-rk)**2), s_, ti)
        if rk >= 1: rulo_(b, X0, Y0, an+.045*ti, d0, d1, s_, t, lerp(1.5, 1., sm(ac, 0, .8)))
    b.restore(); return b, dict(isik=700, doy=.92)
# ---- A21: okur, katlar
def kanca2(t, S):
    a, k = s0('A21')-.55, kel('A21', 'kesesine')-.25; o = kel('A21', 'okudu'); b = Tuval(S); b.save(); kamera(b, lerp(980, 1060, sm(t, a, k+.4)), 500, lerp(1.0, 1.10, sm(t, a, k+.4))); sakla(b, 'cadirb', _cadirb, 1.5); _mumlu(b, t, 640, 900, .52, 1350); yirtik(b, 1040, 286, -.05, 1.6, t); okk(b, 1040, 286, -.05, 764, 1.6)
    for i, d in enumerate((-594, -243)): x_ = 1040+d*math.cos(.05); y_ = 286-d*math.sin(.05); [b.hat(firca([(x_+8*j-5, y_-10), (x_+8*j+1, y_), (x_+8*j-4, y_+12)], 5.6, uc=(.8, .8), us=.15), IPLIK) for j in range(4)]; [b.hat(firca([(x_+8, y_+10), (x_+8+d2*.5, y_+28), (x_+8+d2+5*math.sin(t*2.6+i), y_+d3)], 4., uc=(.9, .25)), IPLIK) for d2, d3 in ((-20, 50), (18, 58))]   # boş kalan iplik
    oku = (t*.62) % 1; gz = lerp(.95, .25, oku); ky = sm(t, o-.1, o+.5); kt = sm(t, o+.25, k+.2); yz = dict(bak=(lerp(gz, .85, ky), lerp(.95, -.15, ky)), huz=lerp(.25, .85, ky), kas=.2*ky, gul=lerp(-.05, .28, sm(t, o+.5, k+.3)), goz=lerp(.72, .95, ky)*goz_kirp(t, 4, 5.))
    def kg(c):
        c.save(); c.tasi(196, 352+nef(t, 2)*1.5); c.don(-.10); h = lerp(168, 84, kt); q = egri([(-128, -h, 's'), (0, -h-4), (128, -h+4, 's'), (132, 0), (126, h*.35, 's'), (0, h*.35+5), (-126, h*.35, 's'), (-131, 0)]); c.boya(q, rgb('f2e3c0')); c.yika(egri([(-130, -h), (-60, -h), (-40, h), (-130, h)]), SEPYA, .28, 9); c.yika(daire(10, -h*.35, 58, 20), SEPYA, .26, 10); c.kontur(q, 4.4, SEPYA, en=60); c.restore(); el_yine(c)
    kisi(b, 1400, 392+nef(t)*.9, 1.52, -1, 'mus', yz, egil=lerp(.75, .15, ky), sol=dict(b=(372, 356+nef(t, 2)*1.5), a=math.pi+.10, p='sar', y=-1, on=1, d=(330, 520)), sag=dict(b=(18, 386+nef(t, 2)*1.5), a=-.06, p='sar'), ara=kg, golge=(70, 30, .5, 30)); mum(b, 660, 1010, 1.7, .6, t); isik_(b, 660, 860, 420, a=.42); b.restore(); return b, dict(isik=800, doy=.92)
# ---- kesesine koydu
def _kus(b):
    """Kaftanın önü: iki etek, içlik, kuşak."""
    c, D, _ = mk(); ic, Di, ku = GIY['mus'][2:]; K_ = kar(c, MUREKKEP, .55); b.boya(tum(), c); b.desen(tum(), D, 0, 40, 2.3); r = rg(77); [kivrim(b, [(x, -100), (x+14*math.sin(x), 500), (x+40*math.sin(x*.7), H+100)], 4.6, MUREKKEP, .55) for x in (150, 360, 560, 1330, 1500, 1720)]; b.yika(dik(-100, -100, 420, H+100), K_, .6, 110); b.yika(dik(1560, -100, W+100, H+100), K_, .45, 110)
    i_ = egri([(1020, -100, 's'), (1210, -100, 's'), (1150, 320), (1130, 500), (1180, H+100, 's'), (930, H+100, 's'), (980, 480), (990, 300)]); b.boya(i_, ic); b.desen(i_, Di, 0, 0, 2.); b.yika(egri([(1020, -100), (1070, -100), (1030, 400), (990, H+100), (930, H+100)]), SEPYA, .4, 14); b.kontur(i_, 5, en=90); [(b.altin(daire(1232-15*i, 30+92*i, 15)), b.kontur(daire(1232-15*i, 30+92*i, 15), 3.6)) for i in range(3)]
    k = egri([(-100, 300, 's'), (500, 322), (1200, 306), (W+100, 268, 's'), (W+100, 452, 's'), (1200, 492), (500, 506), (-100, 474, 's')]); b.boya(k, ku); b.desen(k, nokta(SAFRAN, 30), 0, 300, 1.7, a=.8); b.save(); b.kirp(k); [kivrim(b, [(-100, 340+34*i), (600, 360+34*i), (W+100, 306+34*i)], 4, MUREKKEP, .6) for i in range(5)]; b.restore(); b.kontur(k, 6, en=120)
def kanca3(t, S):
    a, e = kel('A21', 'kesesine')-.25, s0('A22')-.35; kb = kel('A21', 'koydu'); b = Tuval(S); b.save(); kamera(b, 940, 560, lerp(1.0, 1.10, sm(t, a, e+.4))); sakla(b, 'kus', _kus, 1.15); u = sm(t, a-.1, kb+.05); g = sm(t, kb+.05, kb+.55); _mumlu(b, t, 420, 620, .34, 1500); kb_ = lambda z: kese_(b, 900, 448, 2.05, lerp(1., 0., g), z, 1.6*math.sin(t*2.1)*(.4+g))
    b.hat(firca([(840, 400), (900, 470), (960, 400)], 15, uc=(.9, .9), us=.1), HARDAL); kb_(0.); px, py = 905, lerp(150, 430, u)+185*sm(t, kb-.02, kb+.36)      # kâğıt ağızda yarım kalıp yok olmaz, içeri iner
    if py < 600: b.save(); b.kirp(dik(-100, -100, W+100, 462)); b.tasi(px, py); b.don(.06); q = dik(-88, -130, 88, 128, 5); b.boya(q, rgb('f2e3c2')); b.yika(dik(-88, -130, -30, 128), SEPYA, .22, 9); b.yika(daire(12, 0, 56, 22), SEPYA, .34, 9); b.kontur(q, 5, SEPYA, en=60); kivrim(b, [(-86, 6), (0, 10), (86, 4)], 3.4, SEPYA, .6); b.restore()
    hx, hy = 985+60*g, lerp(86, 318, u)-240*sm(t, kb+.2, kb+.9); el_koy(b, hx, hy+26, 1., *mk(), KISI['mus']['ten'], None, 2.0, 2.0); b.restore(); return b, dict(isik=900, doy=.92)
# ---- A22: tutanlar. Arkası bize dönük; hepsi ona bakar, yani bize
def _sabahd(b): b.boya(tum(), rgb('e2bd84'), ton=(0, 0, 0, H, rgb('f4dfb0'))); b.desen(tum(), saz(rgb('cf8f6a'), rgb('c39a62')), 0, 20, 1.9, a=.5); q = dik(-100, 880, W+100, H+100); b.boya(q, rgb('a5623f')); b.kontur(q, 5, en=90); [b.yika(egri([(x, -100), (x+130, -100), (x+330, H+100), (x+120, H+100)]), rgb('fff3cf'), 0.01) for x in (200,)]
ORTA = (960, 430, 1.34)
def arkadan(b, t, x, y, s, yr=0., eg=0.): b.save(); b.tasi(x+9*math.sin(t*3.1)*yr, y+7*abs(math.sin(t*6.2))*yr); sirt(b, 0, nef(t)*1.2, s, alt='yok', egil=eg+.03*math.sin(t*1.1)); b.restore()
def kanca4(t, S):
    a, d, e = s0('A22')-.35, kel('A22', 'Dostları')-.15, s0('A23')-.3; b = Tuval(S); z = 1.0+.05*sm(t, a, e); b.save(); kamera(b, 960, 540, z); sakla(b, 'sabahd', _sabahd, 1.1); u = sm(t, a-.3, a+.55); v = sm(t, d, d+.5); ko = .30*abs(math.sin(t*8.3)); tr = 2.4*math.sin(t*9); cek = sm(t, e-.2, e+.5)
    for j, (x, y, s, c, th, yd) in enumerate(((1730, 410, 1.08, rgb('5d6b7a'), 62, 1.1), (1500, 560, 1.26, rgb('7c5a44'), 61, .2))): asker_(b, x+900*(1-v), y+nef(t, j), s, -1, c, th, bak=(.75, -.35), yuz=dict(huz=1.1, cat=.25, gul=-.7, agiz=ko*(t > d+.2)*(.6+.4*j), goz=goz_kirp(t, j+5)), sag=dict(b=(lerp(150, 330, v), lerp(430, 330, v)+tr), a=-.35, p='ver'), egil=.9, golge=(40, 26, .4, 24), alt=('ayak', 'yok')[j])          # arkadakinin gövdesi kadrajın içinde bitmez
    x0, y0, s0_ = ORTA; arkadan(b, t, x0, y0, s0_, .5*cek, -.25*u)
    kisi(b, lerp(160, 455, u)-40*cek, 455+nef(t, 2)*1.2, 1.40, 1, 'annei', dict(bak=(.9, -.62), huz=1.7, kas=.35, gul=-.95, agiz=ko*(t < d+.1)+.05, goz=1.02*goz_kirp(t, 3)), egil=.9*u, sag=dict(b=(lerp(60, 176, u), 196+tr), a=.10, p='dur'), sol=dict(b=(lerp(110, 176, u), 372+tr*.7), a=.02, p='tut', on=1), golge=(-44, 28, .42, 26)); b.restore(); return b, dict(isik=960, doy=.95)
# ---- A23-A24: aynı sırt, önünde kırmızı perde. Omzunun üstünden geçip kumaşa varırız
PZ, PC = 3.3, (960, 200)                                                                  # kaşıklar planının ilk kadrajı da bu
def perdek(b, t, sl, c=LAL, D=None, a=1.): (b.kat(a) if a < 1 else None); perde(b, 640, 1280, -140, 430, c, D or cintemani(LAL), sl, 0, 7, t, w=5); (b.restore() if a < 1 else None)
def perdeonu(b, t, u, sl):
    """Kapalı kırmızı perde. u 0: önünde durduğumuz yer, 1: kumaş ekranı doldurur."""
    z = 1.42*(PZ/1.42)**u; b.boya(tum(), rgb('3a1418')); b.save(); kamera(b, PC[0], lerp(222, PC[1], u), z)
    for k in (-1, 1): b.save(); b.tasi(620*k, 0); perdek(b, t+1.3*k, sl*.7); b.restore()
    b.boya(dik(-400, 428, 2400, 900), NAR); b.desen(dik(-400, 428, 2400, 900), saz(rgb('d9a25a'), LACIVERT), 0, 430, 1.1); b.yika(dik(-400, 420, 2400, 470), MUREKKEP, .6, 10); perdek(b, t, sl); b.restore()
    b.yika(dik(-100, -100, W+100, H+100), rgb('1a0c12'), .22*(1-u)); isik_(b, 960, 420, 900, rgb('ffdf9c'), .30*(1-.7*u))
def kanca5(t, S):
    a = s0('A23')-.3; g = kel('A23', 'gitti'); n = s0('A24'); u = ln(t, g-.1, PS-.1); u = u*u*(3-2*u); b = Tuval(S); perdeonu(b, t, u, 1.7*(.10+.85*sm(t, n-.2, PS)*.999))
    yr = sm(t, g-.2, g+.2); q = sm(t, g+.15, PS-.55); x0, y0, s_ = ORTA; arkadan(b, t, x0+1420*q**1.25, y0+60*yr*(1-q)+190*q, s_*(1+1.05*q), yr); return b, dict(isik=lerp(960, 500, u), doy=1.)
PLAN = [('kanca1', 0., kanca1, None), ('kanca2', s0('A21')-.55, kanca2, None), ('kanca3', kel('A21', 'kesesine')-.25, kanca3, None), ('kanca4', s0('A22')-.35, kanca4, None), ('kanca5', s0('A23')-.3, kanca5, dict(sure=.75, x=960, y=1120, c=rgb('d8a648'), guc=.7))]
