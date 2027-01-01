"""F: Ok. İki ışık; kâğıtta üç yol; eski sofra; sönen ışıklar."""
from ortak import *
from s_b import levha, yazar, rahle, golge_c, KISI, GIY
from s_a import sofra, ok_, yatay, tutulan
from s_d import minik, _has
KISI['selim'] = dict(KISI['musg'], sac=rgb('7a4a28'), en=12, kk=1.1, burun=-2, cu=4, serpus='kavuk', renk=ZUMRUT, sakal='kisa', ten=rgb('f2cfae')); GIY['selim'] = (HARDAL, lambda: karanfil(NAR, ZUMRUT), KUM, None, NAR)
KISI['bay'] = dict(KISI['mus'], en=-9, burun=5, cu=1, kk=1.2, serpus='kavuk', renk=LAL, sac=rgb('3a2618')); GIY['bay'] = (GOK, lambda: lale(LACIVERT, AK, GOK), KUM, None, LACIVERT)
# ---- F01: kardeşler sırayla; son yer boş
def _yolk(b): b.boya(tum(), rgb('c9b98f'), ton=(0, 0, 0, 760, rgb('efe0b8'))); dag(b, 111, 430, 110, rgb('b0a48e'), rgb('e3d6b4'), 900, 1.6); dag(b, 112, 620, 90, rgb('c9a77c'), rgb('ead8ae'), 1000, 1.4, 20); [cadir(b, x, 760+y, s, c) for x, y, s, c in ((130, 0, .8, rgb('c8b48c')), (430, -30, .55, rgb('c98a6a')), (1790, 10, 1.05, LAL))]; q = dik(-100, 780, W+100, H+100); b.boya(q, rgb('c3ab78')); b.kontur(dik(-100, 778, W+100, H+200), 5, en=90)
def kardes(t, S):
    a, e = s0('F01')-.8, s1('F01'); k3 = kel('F01', 'Sıra'); b = Tuval(S); b.save(); kamera(b, 930, 560, 1.03+.12*sm(t, k3-.3, e+1.4)); sakla(b, 'yolk', _yolk, 1.15); f = lambda X, Y: (-(X-1150)/1.28, (Y-400)/1.28-128+150); d = (k3-a-.2)/2; hx, hy = lerp(730, 742, sm(t, a+d-.2, a+d+.3)), lerp(612, 648, sm(t, a+d-.2, a+d+.3))
    for j in (1, 0):
        q = (t-a)/d-j; op = sm(q, .22, (.48, .42)[j])*(1-sm(q, (.66, .80)[j], .95)); x = lerp(150, (632, 655)[j], sm(q, -.35, .22))-720*sm(q, .90, 1.24)
        if -.5 < q < 1.3: kisi(b, x, lerp((450, 425)[j], (478, 510)[j], op), (1.2, 1.14)[j], 1, ['bay', 'selim'][j], dict(bak=((.6, .8)[j], (.7, -.1+.8*op)[j]), goz=lerp(1, (.12, .05)[j], op)*goz_kirp(t, j), gul=(.1, .5)[j]), egil=lerp((.2, -.1)[j], (1.45, 2.0)[j], op), golge=(-30, 26, .42, 24), alt='ayak')
    bo = sm(t, k3-.2, e+.6); el_ = 9*math.sin(t*2.1)*bo; kisi(b, 1150, 400+nef(t, 1), 1.28, -1, 'babay', dict(bak=(lerp(.5, .9, bo), lerp(.7, -.05, bo)), goz=goz_kirp(t, 2), gul=-.05), egil=.3-.2*bo, sol=dict(b=f(hx-10*bo, hy+el_), a=-.02, p='uzat'), sag=dict(b=(90, 500), a=.1), golge=(36, 26, .42, 24), alt='ayak'); b.restore(); return b, dict(isik=900, doy=.62)
# ---- F02: alacakaranlıkta iki ışık
def _ova2(b):
    d = dik(-200, -200, 2900, 760); b.boya(d, rgb('4a4a6a'), ton=(0, 0, 0, 700, rgb('c98a6a'))); b.yika(d, rgb('2e2b46'), .35, ton=(0, 0, 0, 420, AK)); dag(b, 121, 560, 70, rgb('5a5470'), rgb('7a6a74'), 900, 1.2, x0=-300, x1=2900); q = dik(-200, 690, 2900, 1400); b.boya(q, rgb('5a5058'), ton=(0, 690, 0, 1080, rgb('3a3644'))); b.kontur(dik(-200, 688, 2900, 1500), 4, en=90); r = rg(122); [b.boya(daire(float(x), float(y), float(s)), rgb('f3e6c4'), .7) for x, y, s in zip(r.uniform(-100, 2800, 60), r.uniform(0, 330, 60), r.uniform(1.2, 3.2, 60))]
    ordugah(b, 123, 700, 905, 40, .16, .44, [rgb('7a5a52'), rgb('6a5a5e'), rgb('5a5f74'), rgb('75604e')], .95, x0=-60, x1=1120); cadir(b, 560, 800, .92, rgb('8a2c2a'), None, .15, 1., buyuk=True); cadir(b, 1760, 860, .44, rgb('b9ab9a'), None, .3, 1.)
def ikiisik(t, S):
    a, e = s0('F02'), s1('F02'); k = kel('F02', 'Mustafa'); i_ = kel('F02', 'Yürüse'); u = sm(t, k-.4, k+2.6); g = sm(t, i_-1.7, e-.3); b = Tuval(S); b.save(); z_ = lerp(lerp(1.05, 1.15, u), .90, g); kamera(b, min(2795-960/z_, lerp(lerp(820, 1480, u), 1160, g)), lerp(560, 590, g), z_, 960, 560); levha(b, 'ova2', _ova2, 2960, 1500, -150, -150, 1.); r = rg(5)
    for x in r.uniform(-40, 1120, 46): f = .5+.5*math.sin(t*(2+x % 3)+x); isik_(b, float(x), float(r.uniform(720, 900)), 30+18*f, a=.5)
    isik_(b, 560, 780, 300, a=.5+.05*math.sin(t*7)); isik_(b, 1760, 832, 140+8*math.sin(t*8), a=.95); b.boya(daire(1760, 851, 7), rgb('fff3cf')); b.restore(); return b, dict(isik=700, doy=.8)
# ---- F03: ok kâğıdı deler
def _cadirb(b): b.boya(tum(), rgb('e0b878'), ton=('r', 900, 560, 1200, rgb('f6dca0'))); [b.yika(egri([(x-10, -100), (x+50, -100), (x+70, H+100), (x+4, H+100)]), rgb('8a5a36'), .38, 18) for x in (180, 620, 1180, 1660)]; [kivrim(b, [(x, -100), (x+12, 500), (x+26, H+100)], 4, rgb('8a5a36'), .6) for x in (180, 620, 1180, 1660)]; b.desen(tum(), nokta(rgb('c98f52'), 46), 0, 0, 1.5, a=.35)
def _dis(b):
    """Gece, onun çadırı dışarıdan. Uzakta babasının ordugâhı."""
    d = dik(-200, -200, 2200, 900); b.boya(d, rgb('2c2b48'), ton=(0, 0, 0, 760, rgb('6d5a70'))); r = rg(141); [b.boya(daire(float(x), float(y), float(s)), rgb('f3e6c4'), .8) for x, y, s in zip(r.uniform(-100, 2100, 80), r.uniform(-40, 430, 80), r.uniform(1.2, 3.2, 80))]; dag(b, 142, 620, 70, rgb('3c3854'), rgb('5a5068'), 900, 1.2, x0=-200, x1=2200); q = dik(-200, 740, 2200, 1400); b.boya(q, rgb('4a4250'), ton=(0, 740, 0, 1080, rgb('2f2b3c'))); b.kontur(dik(-200, 738, 2200, 1500), 4, en=90)
    ordugah(b, 143, 742, 800, 20, .12, .26, [rgb('6a5058'), rgb('5f5468'), rgb('70605a')], .95, x0=-60, x1=760); cadir(b, 200, 800, .46, rgb('8a2c2a'), None, .1, 1., buyuk=True); [ot_(b, float(x), float(y), 1.2, r) for x, y in zip(r.uniform(0, 1900, 26), r.uniform(900, 1060, 26))]; cadir(b, 1330, 1010, 2.05, rgb('cdb086'), None, .22, 1.)
def okd(t, S):
    """Babasının çadırlarının yönünden bir ok gelir, onun çadırına saplanır."""
    o = kel('F03', 'o ok')+.16; v = t-o; b = Tuval(S); ti = math.exp(-max(0, v)*2.8)*math.sin(v*44)*(v > 0); b.save(); kamera(b, lerp(930, 1060, sm(t, o-1., o+1.2)), 560, lerp(1.0, 1.24, sm(t, o-.4, o+1.5))+.03*math.exp(-max(0, v)*7)*(v > 0), a=.005*ti); sakla(b, 'dis', _dis, 1.3); r = rg(144); [isik_(b, float(x), float(y), 26+14*math.sin(t*(2+i % 3)+i), a=.5) for i, (x, y) in enumerate(zip(r.uniform(-20, 720, 16), r.uniform(752, 800, 16)))]; isik_(b, 1330, 800, 560, rgb('ffcf86'), .30+.03*math.sin(t*8)+.10*math.exp(-max(0, v)*4)*(v > 0))
    X, Y, an = 1196, 560, .20; u = ln(t, o-.34, o); g = (1-u); px, py = X-2100*g, Y-2100*math.tan(an)*g-170*g*u
    if u > 0: b.save(); b.tasi(px, py); b.don(an+.12*g+.05*ti); b.kirp(dik(-900, -200, 2, 200)) if u >= 1 else None; b.olc(-1, 1); ok_(b, -10 if u < 1 else 0, 0, 1.55, 1.); b.restore()
    if 0 < u < 1: b.hat(firca([(px-620, py-620*math.tan(an)-60), (px-300, py-300*math.tan(an)-20), (px-120, py-24)], 7, uc=(.05, .6)), rgb('f3e6c4'), .5)
    if v > 0: [b.yika(firca([(X+4, Y+4), (X+(40+130*min(1, v*4))*c_, Y+(40+130*min(1, v*4))*s_)], 9, uc=(.9, .05)), rgb('5a3a2c'), .55, 4) for c_, s_ in ((.3, -.95), (-.1, .99), (.8, .5))]
    b.restore(); return b, dict(isik=1330, doy=.82)
def okkagit(t, S):
    """Omzunun üstünden: kâğıt elinde açılır."""
    from esya import notk
    a = kel('F03', 'kâğıdı')-.35; c = kel('F03', 'gitme'); e = s1('F03'); b = Tuval(S); ac = yay_(ln(t, a+.15, c-.75), .6) if t > a+.15 else 0.; f = 1+.04*math.sin(t*9)+.03*math.sin(t*23); pu = sm(t, c-.5, e+.8); b.save(); kamera(b, lerp(960, 1040, pu), lerp(540, 520, pu), lerp(1.0, 1.22, pu)); sakla(b, 'cadiri', _cadiri, 1.2); mumlu(b, 1690, 690, 1500*f); isikver(b, 1690, 690, 1750*f); mum(b, 1730, 900, 2.0, .7, t); isik_(b, 1730, 690, 430*f, rgb('ffc983'), .38); nx, ny = 1130, 520+5*math.sin(t*1.3); isikta(b, lambda: notk(b, nx, ny, 900, 590, .02, 1., 1., False, max(.06, ac)))
    if ac < .97: yy = ny-295+590*min(1, ac); q = dik(nx-466, yy-22, nx+466, yy+26, 20); b.boya(q, rgb('e2cfa4')); b.yika(dik(nx-466, yy+4, nx+466, yy+30), SEPYA, .45, 7); b.kontur(q, 4, en=80)
    yy = ny-295+590*min(1, max(.06, ac)); [(b.save(), b.tasi(xx, yh), b.olc(1.75*yn, 1.75), yen(b, (-420, 430), (-250, 210), (-90, 8), 170, 84, *mk()[:2], .95, tohum=5+yn, kol_agzi=mk()[2]), el(b, -98, 4, -.30, 1.05, 'kalem', 1, KISI['mus']['ten']), b.restore()) for yn, xx, yh in ((-1, nx+452, ny-190+lerp(0, 330, min(1, ac))),)]
    b.save(); b.tasi(430, 560); sirt(b, 0, nef(t)*1.4, 1.95, alt='yok', egil=.5+.35*sm(t, c, e)); b.restore(); b.restore(); return b, dict(isik=1560, doy=.95)
def kagitarka(c, h, kt=0., gl=1.):
    """Arkadan ışık vuran kâğıt: öbür yüzündeki kırmızı söz ters okunur."""
    q = egri([(-150, -h, 's'), (0, -h-4), (150, -h+3, 's'), (153, 0), (148, h, 's'), (0, h+5), (-148, h, 's'), (-153, 0)]); c.boya(q, rgb('f2dfb4'), ton=(-150, 0, 150, 0, rgb('fbeecb'))); c.save(); c.kirp(q); [c.yika(firca([(-120, -h*.78+h*.42*j), (0, -h*.80+h*.42*j), (118-30*(j == 3), -h*.76+h*.42*j)], 9, uc=(.5, .5)), SEPYA, .26, 4) for j in (0, 3, 4)]
    c.save(); c.olc(-1, 1); yazi(c, 'gitme', 0, h*.20, 104, 1., .62*gl, renk_=rgb('8a1a1a'), ara=2); c.restore(); c.yika(daire(0, 0, 130, h*.5), rgb('8a1a1a'), .08*gl, 20); c.restore(); c.kontur(q, 4.4, SEPYA, en=60)
def sandi(t, S):
    """F12: kâğıdı muma tutar; başını iki yana sallar, katlar, kesesine koyar."""
    from esya import kese_
    a, r, k, e = s0('F12')-.9, kel('F12', "Rüstem'in"), kel('F12', 'Kâğıdı'), s1('F12'); ks = kel('F12', 'kesesine'); b = Tuval(S); f = 1+.04*math.sin(t*9)+.03*math.sin(t*23); b.save(); kamera(b, 980, lerp(520, 585, sm(t, k, ks+.3)), lerp(1.10, 1.2, sm(t, a, e))); sakla(b, 'cadiri', _cadiri, 1.25); mumlu(b, 1500, 760, 1450*f); duvar(b, 470+6*math.sin(t*5), 250, 1.75*(1+.008*math.sin(t*9)), 1, .62, 18); isikver(b, 1500, 760, 1500*f); mum(b, 1500, 960, 2.0, .9, t); bs = math.sin((t-r)*5.2)*sal_(t, r-.1, r+1.1); kt = sm(t, k-.1, ks-.15); in_ = sm(t, ks-.2, ks+.55)
    nx, ny = lerp(300, 96, in_)-60*kt*(1-in_), lerp(300, 452, in_)+20*kt*(1-in_); h = lerp(108, 40, kt)
    def ara(q):
        kese_(q, 84, 486, .74, lerp(.0, 1., sm(t, k, ks-.2))*(1-sm(t, ks+.6, ks+1.)), 0., 1.2*math.sin(t*1.9))
        q.save(); (q.kirp(dik(-400, -300, 700, 492)) if in_ > .2 else None); q.tasi(nx, ny); q.don(lerp(-.06, .10, in_)); q.olc(lerp(1., .46, in_)); kagitarka(q, h, kt, 1-kt); q.restore()
    kisi(b, 800, 372+nef(t)*1.2, 1.30, 1, 'mus', dict(bak=(lerp(.85, .5, kt)+.35*bs, lerp(.15, .85, kt)), cat=.35*sm(t, a, r)*(1-sm(t, r+.5, k)), gul=lerp(-.1, .42, sm(t, r, r+.8)), huz=.25, goz=lerp(1., .72, kt)*goz_kirp(t, 4)), egil=.1+.3*kt+.16*bs, alt='bagdas', golge=(-50, 28, .45, 28), sol=dict(b=(lerp(250, 190, kt), lerp(372, 430, kt)), a=-.35, p='kalem'), sag=dict(b=(nx-150*(1-.55*in_), ny+lerp(54, -52, in_)), a=lerp(-.35, .9, in_), p='kalem'), ara=ara); isik_(b, 1500, 760, 420*f, rgb('ffc983'), .34); b.restore(); return b, dict(isik=1400, doy=.95)
def sal_(t, a, b): return sm(t, a, a+.25)*(1-sm(t, b-.35, b))
# ---- F04: yalvaranlar
def _cadiri(b): b.boya(tum(), rgb('8a5f48')); d = dik(-100, -100, W+100, H+100); b.desen(d, karanfil(rgb('b07a54'), rgb('6f7a5a')), 0, 0, 1.6, a=.8); [b.yika(egri([(x-10, -100), (x+60, -100), (x+80, H+100), (x+4, H+100)]), MUREKKEP, .4, 18) for x in (240, 760, 1300, 1760)]; k = dik(-100, 860, W+100, H+100); b.boya(k, NAR); b.desen(k, saz(rgb('d9a25a'), LACIVERT), 0, 850, 1.4); b.kontur(dik(-100, 856, W+100, 880), 5, en=80); b.hat(firca([(1010, -100), (1014, 880)], 34, uc=(1, 1), us=.05), rgb('6a4630')); b.kontur(dik(994, -100, 1030, 880), 4, en=90)
def yalvar(t, S):
    a, e = s0('F04'), s1('F04'); b = Tuval(S); f = 1+.04*math.sin(t*9.)+.03*math.sin(t*23); b.save(); kamera(b, 940, 540, 1.02+.06*sm(t, a-1, e+1)); sakla(b, 'cadiri', _cadiri, 1.1); k1 = kel('F04', 'Babanla'); mumlu(b, 1090, 800, 1500*f); duvar(b, 1700, 330, 1.35, -1, .5, 18); isikver(b, 1090, 800, 1400*f)
    for j, (x, y, s, c, th, yd) in enumerate(((150, 470, 1.0, rgb('7c5a44'), 61, .2), (700, 440, 1.02, rgb('5d6b7a'), 62, 1.1), (420, 520, 1.16, rgb('5f6b4e'), 63, 2.1))): q = .5+.5*math.sin(t*2.2+yd); asker_(b, x, y+nef(t, j), s, 1, c, th, bak=(.9, .05), yuz=dict(huz=.7, cat=.2, gul=-.4, agiz=.28*abs(math.sin(t*8+j*2))*(j == 2)*(k1 < t < e), goz=goz_kirp(t, j)), sag=dict(b=(lerp(170, 250, q), lerp(430, 350, q)), a=-.3-.2*q, p='ver'), egil=.5+.5*q, alt='bagdas', golge=(-46, 26, .4, 24))
    kisi(b, 1500, 430+nef(t, 2), 1.28, -1, 'mus', dict(bak=(lerp(.6, .2, sm(t, k1, e)), lerp(.1, .6, sm(t, k1, e))), huz=.3, gul=.12, goz=.9*goz_kirp(t, 4)), egil=.2, alt='bagdas', golge=(46, 30, .45, 28)); mum(b, 1090, 960, 1.9, .55, t); isik_(b, 1090, 800, 400*f, rgb('ffc983'), .34); b.restore(); return b, dict(isik=1090, doy=.95)
# ---- F05-F08: üç yol. Islak mürekkep çadır bezinde açılır; ilk ikisini kendi koluyla siler
from s_d import sil
def _bez(b): b.boya(tum(), rgb('e4cfa0'), ton=('r', 960, 430, 1250, rgb('f6e6bd'))); [b.yika(egri([(x-12, -200), (x+36, -200), (x+52, H+200), (x+2, H+200)]), rgb('8a6a44'), .26, 20) for x in (60, 690, 1250, 1840)]; [kivrim(b, [(x, -200), (x+10, 500), (x+24, H+200)], 3.6, rgb('8a6a44'), .45) for x in (60, 690, 1250, 1840)]
def leke_(b, x, y, rx, ry, c, a, tohum, yum=22): th = np.linspace(0, 6.283, 34)[:-1]; f = tohum*1.7; b.yika(egri([(x+rx*(1+.13*math.sin(3*q+f)+.09*math.sin(7*q+2*f))*math.cos(q), y+ry*(1+.11*math.sin(4*q+f)+.08*math.sin(9*q))*math.sin(q)) for q in th]), c, a, yum)
def hayal1(b, t, v, e):
    """Gece, kaçan atlı; ardından sözler yetişir."""
    leke_(b, 400, 400, 470*(.4+.6*v), 350*(.4+.6*v), rgb('2b2a44'), .95*v, 1); r = rg(311); [b.boya(daire(float(x), float(y), float(z)), rgb('f6e6bd'), .9*v) for x, y, z in zip(r.uniform(90, 740, 26), r.uniform(120, 330, 26), r.uniform(2, 4.5, 26))]; b.hat(firca([(-60, 560), (200, 520), (430, 552), (640, 508), (860, 560)], 9, uc=(.1, .1)), MUREKKEP, v); atli(b, lerp(560, 330, sm(t, e-4.5, e+4)), 690, .66, -1, t*9, 'mus', rgb('17131a'), MUREKKEP, t=t, yuz=dict(bak=(.5, .2), goz=goz_kirp(t, 2)))
    for i in range(3): g = ln(t, e+.25*i, e+1.9+.25*i); (yaziz(b, 850-30*i-lerp(0, 300-40*i, g), 850-30*i, 330+84*i+10*math.sin(t*1.3+i), 24, 320+i, 1., rgb('e08a6c'), .95*min(1, g*3)) if g > .05 else None)
def hayal2(b, t, v, k):
    """Kalkan mızraklar; duvardaki gölge oyununun iki kişisi."""
    leke_(b, 1530, 420, 450*(.4+.6*v), 340*(.4+.6*v), rgb('a88f6c'), .62*v, 4); [minik(b, 1200+60*i+26*(j % 2), 560+66*j+5*math.sin(t*3+i*2+j), 1.75+.30*j, kar(MUREKKEP, rgb('6b5c48'), (.55, .30, 0)[j]), 0, True, v*(.55, .78, 1)[j], kar(MUREKKEP, rgb('cfc6b4'), (.42, .30, .22)[j])) for j in range(3) for i in range(12)]
    if k > 0: b.kat(k*v); sil(b, 1420, 420, .84, 'genc', t); sil(b, 1640+60*k, 420, .78, 'yasli', t); b.restore()
def hayal3(b, t, v):
    """Otağ, sabah ışığı, yol."""
    isik_(b, 960, 300, 560*v, rgb('ffe7a8'), .8*v); q = egri([(880, 440), (930, 360), (990, 360), (1040, 440), (1130, 800), (790, 800)]); b.yika(q, rgb('fff3cf'), .7*v, 12); cadir(b, 960, 372, .92, LAL, cintemani(LAL), .3, .7, buyuk=True)
def siler(b, al, yn, v, hx, ciz):
    """Silinen hayal: kolun geçtiği yer bulanır, ileride kalan durur."""
    if v <= 0: ciz(); return
    ön = egri([(hx, -300, 's'), (hx+yn*70, 200), (hx-yn*40, 520), (hx+yn*60, 1300, 's'), (hx+yn*2200, 1300, 's'), (hx+yn*2200, -300, 's')]); b.save(); b.kirp(ön); ciz(); b.restore(); x0 = 960+yn*120
    b.save(); b.kirp(skia.Op(dik(-200, -200, W+200, H+200), ön, skia.kDifference_PathOp)); b.kat(.16*(1-.5*al)); ciz(); b.restore()
    r = rg(330+yn)
    for i in range(13): y = float(r.uniform(150, 690)); u0, u1 = float(r.uniform(0, .35)), float(r.uniform(.7, 1.)); x1 = hx+yn*20; xa, xb = lerp(x0, x1, u0), lerp(x0, x1, u1); ku_ = float(r.uniform(-34, 10)); b.yika(firca([(xa, y+30), ((xa+xb)/2, y+ku_), (xb, y+24)], float(r.uniform(38, 84)), uc=(.2, .7), bas=(.3, 1., .9)), rgb('4a4454'), .28*(1-.55*al), 16); (b.hat(firca([(xa, y+44), ((xa+xb)/2, y+16+ku_), (xb, y+40)], float(r.uniform(2, 6)), uc=(.05, .2)), MUREKKEP, .22*(1-.5*al)) if i % 3 == 0 else None)
    b.restore()
def ucyol(t, S):
    """Arkasından. Karşısındaki bez, ıslak kâğıt gibi."""
    a = s0('F05'); K1, K2, K3 = kel('F05', 'Kaçabilirdi'), s0('F06'), s0('F07'); c1, c2, e = kel('F08', 'Ama')-.2, kel('F08', 'bir daha')-.1, s1('F08'); b = Tuval(S); b.save(); kamera(b, 960, 540, 1.0+.06*sm(t, a, e+1)); sakla(b, 'bez', _bez, 1.1); f = 1+.012*math.sin(t*9)
    v1, v2, v3 = sm(t, K1-.3, K1+1.2), sm(t, K2-.3, K2+1.2), sm(t, K3-.1, K3+1.5); w1, w2 = ln(t, c1, c1+1.25), ln(t, c2, c2+1.25); q1, q2 = sm(w1), sm(w2); so1, so2 = sm(t, c1+1.3, c1+3.2), sm(t, c2+1.3, c2+3.2)
    if v3 > 0: b.kat(v3); hayal3(b, t, v3); b.restore()
    if v1 > 0: b.kat(min(1, v1*1.3)); siler(b, so1, -1, w1, lerp(840, -160, q1), lambda: hayal1(b, t, v1, kel('F05', 'O zaman'))); b.restore()
    if v2 > 0: b.kat(min(1, v2*1.3)); siler(b, so2, 1, w2, lerp(1080, 2080, q2), lambda: hayal2(b, t, v2, sm(t, kel('F06', 'Dedesi')-.2, kel('F06', 'Dedesi')+1.2))); b.restore()
    b.yika(egri([(620, 1300), (650, 900), (790, 720), (960, 640), (1140, 720), (1280, 900), (1300, 1300)]), rgb('8a6a44'), .26, 34)
    k1, k2 = sm(t, c1-.5, c1+.1)*(1-sm(t, c1+1.2, c1+1.8)), sm(t, c2-.5, c2+.1)*(1-sm(t, c2+1.3, c2+2.1)); yn = 1 if k2 > 0 or t > c2-.5 else -1; kk, q = (k2, q2) if yn > 0 else (k1, q1); kol = (lerp(196, lerp(236, 430, q), kk), lerp(606, lerp(150, 90, q)-50*math.sin(q*math.pi), kk), 'dur', lerp(1.5, lerp(-.95, -.30, q), kk)) if kk > 0 else None
    b.save(); b.tasi(960, 742); b.olc(1.16*yn, 1.16); sirt(b, 0, nef(t)*1.5, 1., kol=kol, alt='yok'); cr = max(0., min(1., q*1.2))*kk
    if kol and cr > 0: b.yika(daire(kol[0]+74*math.cos(kol[3]), kol[1]+74*math.sin(kol[3]), 40, 32), MUREKKEP, .8*cr, 7)
    b.restore(); b.restore(); return b, dict(isik=960, doy=.85)
# ---- F09: yüzü
def yuz9(t, S):
    a, e = s0('F09'), s1('F09'); c = kel('F09', 'Ben babama'); d = kel('F09', 'Kimse'); b = Tuval(S); f = 1+.04*math.sin(t*9.)+.03*math.sin(t*23); ko = abs(math.sin(t*7.7))*(.5+.5*math.sin(t*11.3)) if (c < t < kel('F09', 'dedi')) or (d < t < e-.1) else 0; b.save(); kamera(b, 900, 500, 1.0+.12*sm(t, a-1, e+1)); sakla(b, 'cadiri', _cadiri, 1.1); mumlu(b, 1420, 770, 1450*f); duvar(b, 420+5*math.sin(t*5), 300, 2.1*(1+.008*math.sin(t*9)), 1, .62, 20); isikver(b, 1420, 770, 1500*f); w = sm(t, a+.2, a+1.4)
    kisi(b, 780, 470+nef(t)*1.6, 1.72, 1, 'mus', dict(bak=(lerp(.5, .8, w), lerp(.8, -.15, w)), goz=goz_kirp(t, 4), agiz=.30*ko, gul=.15, kas=.25*w, huz=.25), egil=lerp(.6, -.2, w)+.25*ko*math.sin(t*2.7), golge=(-60, 34, .5, 32), sag=dict(b=(lerp(190, 120, w), lerp(380, 480, w)), a=lerp(-.5, -.1, w), p='kalem', e=lambda q: kagit(q, 130, 30, 150, 90, .1, rgb('f4e6c8'), 3, 1., 140, 7, altin_=False, golge=False)))
    mum(b, 1420, 980, 2.3, .6, t); isik_(b, 1420, 770, 420*f, rgb('ffc983'), .34); b.restore(); return b, dict(isik=1300, doy=.95)
# ---- D14: karanlıkta eski sofra; Paşa silinir, kaşığı kalır
def eskisofra(t, S):
    a, e = s0('D14'), s1('D14'); k = kel('D14', 'öldürtmüştü'); al = 1-sm(t, k-.5, k+.9); b = Tuval(S); gr = sm(t, a-.5, a+1.2); u = sm(t, k+.5, e+.8); sofra(.0+t*.5, S, b=b, ye=1-sm(t, a+1.6, a+2.6), ia=al, bos=1, kal=[(1370, 1.)] if al < 1 else (), z=lerp(1.02, 1.30, u), cx=lerp(960, 1170, u), cy=lerp(540, 640, u), cyz=dict(bak=(-.5, .1), gul=.1), cyon=1 if 0 else -1, by=dict(bak=(.7, 0), gul=.3*(1-sm(t, kel('D14', 'Padişah'), k))))
    if 0 < al < 1: cx = 1540; b.yika(daire(1540, 660, 330*(1-al)+80, 420), MUREKKEP, .55*math.sin(al*math.pi), 46)
    b.yika(dik(-200, -200, W+200, H+200), rgb('1c1620'), lerp(1., .46, gr)); isik_(b, lerp(900, 1380, u), lerp(900, 960, u), lerp(900, 420, u), rgb('ffd89a'), .30*gr); return b, dict(isik=900, doy=.55)
# ---- F11: uzaktaki ışıklar söner; biri kalır
def _geceova(b): d = dik(-100, -100, W+100, H+100); b.boya(d, rgb('2e2b46'), ton=(0, 0, 0, 760, rgb('5a4f6a'))); r = rg(131); [b.boya(daire(float(x), float(y), float(s)), rgb('f3e6c4'), .75) for x, y, s in zip(r.uniform(0, 1920, 70), r.uniform(0, 420, 70), r.uniform(1.2, 3., 70))]; dag(b, 132, 620, 70, rgb('3a3650'), rgb('4a445a'), 900, 1.); q = dik(-100, 730, W+100, H+100); b.boya(q, rgb('35303e')); b.kontur(dik(-100, 728, W+100, H+200), 4, en=90)
ISK = [(1010+float(x), 742+float(y)) for x, y in zip(rg(133).uniform(0, 840, 30), rg(134).uniform(0, 90, 30))]
def sonisik(t, S):
    a, e, g = s0('F11'), s1('F11'), s0('G01')-1.2; c = kel('F11', 'Bu canı'); b = Tuval(S); z = 1.0+.10*ln(t, a-1, g+1); ko = abs(math.sin(t*6.9))*(.5+.5*math.sin(t*10.7)) if c < t < e-.1 else 0; b.save(); kamera(b, 900, 520, z); sakla(b, 'geceova', _geceova, 1.1); n = len(ISK)
    for i, (x, y) in enumerate(ISK):
        so = e-1.4+(g-e+.6)*((i*7) % n)/n; al = 1-sm(t, so, so+.35)
        if al > 0: f = .8+.2*math.sin(t*(3+i % 4)+i); isik_(b, x, y, 34*f, a=.7*al); b.boya(daire(x, y, 3.4), rgb('fff0c0'), al)
    isik_(b, 1430, 770, 90+5*math.sin(t*8), a=.9); b.boya(daire(1430, 772, 6.5), rgb('fff6da')); du = sm(t, e+.2, e+2.)
    kisi(b, lerp(770, 620, sm(t, a+.1, a+4.2)), 480+nef(t)*1.8, 1.85, 1, 'mus', dict(bak=(.85, .12), goz=lerp(1., .92, du)*goz_kirp(t, 4, 4.4), agiz=.28*ko, gul=.1, huz=.35+.2*du), egil=-.05+.2*du, golge=None); ce = (lambda o: egri([(-200, -200), (230+o, -200), (150+o, 300), (190+o, 700), (130+o, 1300), (-200, 1300)]))(lerp(166, 0, sm(t, a+.1, a+4.2))); b.yika(ce, rgb('1c1620'), .8, 8); b.restore(); return b, dict(isik=1430, doy=lerp(.75, .55, du))
k_ = kel
PLAN = [('kardes', s0('F01')-.8, kardes, dict(sure=1., x=1500, y=500)), ('ikiisik', s0('F02')-.8, ikiisik, None), ('okd', s0('F03')-.9, okd, None), ('okkagit', k_('F03', 'kâğıdı')-.35, okkagit, None), ('sandi', s0('F12')-.9, sandi, None), ('yalvar', s0('F04')-.9, yalvar, None), ('ucyol', s0('F05')-.9, ucyol, None), ('yuz9', s0('F09')-.9, yuz9, None), ('eskisofra', s0('D14')-.9, eskisofra, dict(sure=1.2, x=1400, y=600)), ('sonisik', s0('F11')-1.1, sonisik, dict(sure=1.1, x=960, y=540, erit=1))]
