"""K: Kanca. Okun ucundaki kâğıt, okuyan, tutanlar, perde. Perdenin kırmızısı yeşile döner: yirmi yedi yıl önce."""
from ortak import *
from esya import *
from s_a import ok_, yatay, el_koy, tutulan, perde_sal, PS
from s_b import KISI, GIY
from s_f import _cadirb
def _mumlu(b, t, x=560, y=940, k=.60, r=1300): f = 1+.045*math.sin(t*9)+.03*math.sin(t*23); karart(b, k, rgb('2c1c30'), [(x, y, r*f, .96)])
# ---- A20: ok bezi deler, gövdesine sarılı kâğıt aşağı açılır
def okk(b, x0, y0, an, L0, s, kg, ti=0., t=0.):
    """Bezi delmiş ok; (x0,y0) yırtık. Bezin içinde kalan kısım görünmez."""
    r = rg(31); g = s/2.7; yr_ = egri([(x0-6*g, y0-70*g, 's'), (x0+15*g, y0-26*g), (x0+18*g, y0+14*g), (x0+4*g, y0+84*g, 's'), (x0-14*g, y0+22*g), (x0-16*g, y0-20*g)]); b.boya(yr_, rgb('4a2c24')); b.kontur(yr_, 4*g)
    for i in range(20): u_ = float(r.uniform(-1, 1)); sd = 1 if i % 2 else -1; l = float(r.uniform(14, 46))*g*(1.15-abs(u_)); sw = 7*math.sin(t*2+i); xx, yy = x0+sd*15*g*(1-u_**2), y0+6+72*u_*g; b.hat(firca([(xx, yy), (xx+sd*l*.6, yy+sw*.4), (xx+sd*l+sw*.5, yy+8+l*.2)], 4.4*g, uc=(.9, .05)), rgb('f6e6bd') if i % 3 else MUREKKEP, .9)
    b.save(); b.tasi(x0, y0); b.don(an+.045*ti); b.kirp(dik(-2000, -260, 6, 260)); b.yika(firca([(-L0+20, 24), (0, 16)], 16*g, uc=(.3, 1)), SEPYA, .5, 7); ok_(b, -L0, 0, s, kg); b.restore()
IPLIK = rgb('5a4332')
def kanca1(t, S):
    o = .14; v = t-o; g = kel('A20', 'gitme'); e = s1('A20'); b = Tuval(S); ti = math.exp(-max(0, v)*2.3)*math.sin(v*47)*(v > 0); ac = ln(t, o+.42, o+1.25); ac = yay_(ac, 1.1) if ac > 0 else 0.; yk = 1-sm(t, o+.25, o+1.35)
    z = lerp(1.0, 1.55, yk)+.05*math.exp(-max(0, v)*6)*(v > 0)+.13*sm(t, g-.1, e+.9); b.save(); kamera(b, lerp(960, 900, yk), lerp(lerp(556, 590, sm(t, g-.1, e+.9)), 330, yk), z, a=.007*ti); sakla(b, 'cadirb', _cadirb, 1.5); _mumlu(b, t, k=lerp(.50, .66, sm(t, g, e+.8)))
    X0, Y0, an, L0 = 1390, 250, -.07, 830
    if v > -.03:
        px, py, w, h = X0-428, Y0+30+300+6, 960, 610; rk = ln(v, -.03, .05)
        if ac > .02: notk(b, px, py, w, h, -.012+.010*math.sin(t*1.7)*math.exp(-t*.4), ln(t, o+.75, g+.35), yay_(ln(t, g-.08, g+.42), 1.4) if t > g-.08 else 0., False, max(.05, ac))
        if 0 < ac < .995: yy = py-h/2+h*ac; q = dik(px-w/2-12, yy-10, px+w/2+12, yy+lerp(40, 8, min(1, ac)), 16); b.boya(q, rgb('e2cfa4')); b.yika(dik(px-w/2-12, yy+8, px+w/2+12, yy+44), SEPYA, .45, 7); b.kontur(q, 4, en=80)
        okk(b, X0, Y0, an, L0*(1-(1-rk)**2), 2.7, 1. if ac <= .02 else 0., ti, t)
        if ac > .02:                                                                       # kâğıdı oka bağlayan kaba keten iplik (al iplik kan gibi okunuyordu)
            for i, d in enumerate((-370, -120, 130, 380)): x_ = px+d; y_ = Y0+30-d*math.tan(-an)*-1*0+(X0-x_)*math.sin(-an)-28; b.hat(firca([(x_-7, y_-22), (x_+5, y_+2), (x_-3, y_+30)], 9, uc=(.7, .6), us=.2), IPLIK); b.hat(firca([(x_-3, y_+26), (x_+10+6*math.sin(t*3+i), y_+52), (x_+4+9*math.sin(t*2.6+i), y_+80)], 5, uc=(.9, .2)), IPLIK)
    b.restore(); return b, dict(isik=700, doy=.92)
# ---- A21: okur, katlar
def kanca2(t, S):
    a, k = s0('A21')-.55, kel('A21', 'kesesine')-.25; o = kel('A21', 'okudu'); b = Tuval(S); b.save(); kamera(b, lerp(980, 1060, sm(t, a, k+.4)), 500, lerp(1.0, 1.10, sm(t, a, k+.4))); sakla(b, 'cadirb', _cadirb, 1.5); _mumlu(b, t, 640, 900, .52, 1350); okk(b, 560, 300, -.10, 430, 1.9, 0., 0., t)
    for i, d in enumerate((-250, -170)): x_ = 560+d; y_ = 300-d*.10; b.hat(firca([(x_-3, y_-12), (x_+4, y_+4), (x_+8+7*math.sin(t*2.6+i), y_+46)], 5, uc=(.9, .2)), IPLIK)   # boş kalan iplik
    oku = (t*.62) % 1; gz = lerp(.95, .25, oku); ky = sm(t, o-.1, o+.5); kt = sm(t, o+.25, k+.2); yz = dict(bak=(lerp(gz, .85, ky), lerp(.95, -.15, ky)), huz=lerp(.25, .85, ky), kas=.2*ky, gul=lerp(-.05, .28, sm(t, o+.5, k+.3)), goz=lerp(.72, .95, ky)*goz_kirp(t, 4, 5.))
    def kg(c):
        c.save(); c.tasi(196, 352+nef(t, 2)*1.5); c.don(-.10); h = lerp(168, 84, kt); q = egri([(-128, -h, 's'), (0, -h-4), (128, -h+4, 's'), (132, 0), (126, h*.35, 's'), (0, h*.35+5), (-126, h*.35, 's'), (-131, 0)]); c.boya(q, rgb('f2e3c0')); c.yika(egri([(-130, -h), (-60, -h), (-40, h), (-130, h)]), SEPYA, .28, 9); c.yika(daire(10, -h*.35, 58, 20), SEPYA, .26, 10); c.kontur(q, 4.4, SEPYA, en=60); c.restore()
    kisi(b, 1400, 392+nef(t)*.9, 1.52, -1, 'mus', yz, egil=lerp(.75, .15, ky), sol=dict(b=(318, 388+nef(t, 2)*1.5), a=-.95, p='tut', on=1), sag=dict(b=(84, 410+nef(t, 2)*1.5), a=-.62, p='tut'), ara=kg, golge=(70, 30, .5, 30)); mum(b, 660, 1010, 1.7, .6, t); isik_(b, 660, 860, 420, a=.42); b.restore(); return b, dict(isik=800, doy=.92)
# ---- kesesine koydu
def _kus(b):
    """Kaftanın önü: iki etek, içlik, kuşak."""
    c, D, _ = mk(); ic, Di, ku = GIY['mus'][2:]; K_ = kar(c, MUREKKEP, .55); b.boya(tum(), c); b.desen(tum(), D, 0, 40, 2.3); r = rg(77); [kivrim(b, [(x, -100), (x+14*math.sin(x), 500), (x+40*math.sin(x*.7), H+100)], 4.6, MUREKKEP, .55) for x in (150, 360, 560, 1330, 1500, 1720)]; b.yika(dik(-100, -100, 420, H+100), K_, .6, 110); b.yika(dik(1560, -100, W+100, H+100), K_, .45, 110)
    i_ = egri([(1020, -100, 's'), (1210, -100, 's'), (1150, 320), (1130, 500), (1180, H+100, 's'), (930, H+100, 's'), (980, 480), (990, 300)]); b.boya(i_, ic); b.desen(i_, Di, 0, 0, 2.); b.yika(egri([(1020, -100), (1070, -100), (1030, 400), (990, H+100), (930, H+100)]), SEPYA, .4, 14); b.kontur(i_, 5, en=90); [(b.altin(daire(1232-15*i, 30+92*i, 15)), b.kontur(daire(1232-15*i, 30+92*i, 15), 3.6)) for i in range(3)]
    k = egri([(-100, 300, 's'), (500, 322), (1200, 306), (W+100, 268, 's'), (W+100, 452, 's'), (1200, 492), (500, 506), (-100, 474, 's')]); b.boya(k, ku); b.desen(k, nokta(SAFRAN, 30), 0, 300, 1.7, a=.8); b.save(); b.kirp(k); [kivrim(b, [(-100, 340+34*i), (600, 360+34*i), (W+100, 306+34*i)], 4, MUREKKEP, .6) for i in range(5)]; b.restore(); b.kontur(k, 6, en=120)
def kanca3(t, S):
    a, e = kel('A21', 'kesesine')-.25, s0('A22')-.35; kb = kel('A21', 'koydu'); b = Tuval(S); b.save(); kamera(b, 940, 560, lerp(1.0, 1.10, sm(t, a, e+.4))); sakla(b, 'kus', _kus, 1.15); u = sm(t, a-.1, kb+.05); g = sm(t, kb+.05, kb+.55); _mumlu(b, t, 420, 620, .34, 1500); kb_ = lambda z: kese_(b, 900, 448, 2.05, lerp(1., 0., g), z, 1.6*math.sin(t*2.1)*(.4+g))
    b.hat(firca([(840, 400), (900, 470), (960, 400)], 15, uc=(.9, .9), us=.1), HARDAL); kb_(0.); px, py = 905, lerp(150, 430, u)
    if g < .6: b.save(); b.kirp(dik(-100, -100, W+100, 462)); b.tasi(px, py); b.don(.06); q = dik(-88, -130, 88, 128, 5); b.boya(q, rgb('f2e3c2')); b.yika(dik(-88, -130, -30, 128), SEPYA, .22, 9); b.yika(daire(12, 0, 56, 22), NOTC, .30, 9); b.kontur(q, 5, SEPYA, en=60); kivrim(b, [(-86, 6), (0, 10), (86, 4)], 3.4, SEPYA, .6); b.restore()
    hx, hy = 985+60*g, lerp(86, 318, u)-240*sm(t, kb+.2, kb+.9); el_koy(b, hx, hy+26, 1., *mk(), KISI['mus']['ten'], None, 2.0, 2.0); b.restore(); return b, dict(isik=900, doy=.92)
# ---- A22: tutanlar. Arkası bize dönük; hepsi ona bakar, yani bize
def _sabahd(b): b.boya(tum(), rgb('e2bd84'), ton=(0, 0, 0, H, rgb('f4dfb0'))); b.desen(tum(), saz(rgb('cf8f6a'), rgb('c39a62')), 0, 20, 1.9, a=.5); q = dik(-100, 880, W+100, H+100); b.boya(q, rgb('a5623f')); b.kontur(q, 5, en=90); [b.yika(egri([(x, -100), (x+130, -100), (x+330, H+100), (x+120, H+100)]), rgb('fff3cf'), 0.01) for x in (200,)]
ORTA = (960, 430, 1.34)
def arkadan(b, t, x, y, s, yr=0., eg=0.): b.save(); b.tasi(x+9*math.sin(t*3.1)*yr, y+7*abs(math.sin(t*6.2))*yr); sirt(b, 0, nef(t)*1.2, s, alt='yok', egil=eg+.03*math.sin(t*1.1)); b.restore()
def kanca4(t, S):
    a, d, e = s0('A22')-.35, kel('A22', 'Dostları')-.15, s0('A23')-.3; b = Tuval(S); z = 1.0+.05*sm(t, a, e); b.save(); kamera(b, 960, 540, z); sakla(b, 'sabahd', _sabahd, 1.1); u = sm(t, a-.3, a+.55); v = sm(t, d, d+.5); ko = .30*abs(math.sin(t*8.3)); tr = 2.4*math.sin(t*9); cek = sm(t, e-.2, e+.5)
    for j, (x, y, s, c, th, yd) in enumerate(((1730, 410, 1.08, rgb('5d6b7a'), 62, 1.1), (1500, 560, 1.26, rgb('7c5a44'), 61, .2))): asker_(b, x+900*(1-v), y+nef(t, j), s, -1, c, th, bak=(.75, -.35), yuz=dict(huz=1.1, cat=.25, gul=-.7, agiz=ko*(t > d+.2)*(.6+.4*j), goz=goz_kirp(t, j+5)), sag=dict(b=(lerp(150, 330, v), lerp(430, 330, v)+tr), a=-.35, p='ver'), egil=.9, golge=(40, 26, .4, 24))
    x0, y0, s0_ = ORTA; arkadan(b, t, x0, y0, s0_, .5*cek, -.25*u)
    kisi(b, lerp(160, 455, u)-40*cek, 455+nef(t, 2)*1.2, 1.40, 1, 'annei', dict(bak=(.9, -.62), huz=1.7, kas=.35, gul=-.95, agiz=ko*(t < d+.1)+.05, goz=1.02*goz_kirp(t, 3)), egil=.9*u, sag=dict(b=(lerp(150, 262, u), 300+tr), a=-.22, p='tut', on=1), sol=dict(b=(lerp(170, 292, u), 392+tr*.7), a=-.10, p='tut', on=1), golge=(-44, 28, .42, 26)); b.restore(); return b, dict(isik=960, doy=.95)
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
