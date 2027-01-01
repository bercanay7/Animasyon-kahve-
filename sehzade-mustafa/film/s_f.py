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
    a, e = s0('F01')-.8, s1('F01'); k3 = kel('F01', 'Sıra'); b = Tuval(S); b.save(); kamera(b, 930, 560, 1.03+.12*sm(t, k3-.3, e+1.4)); sakla(b, 'yolk', _yolk, 1.15); f = lambda X, Y: (-(X-1150)/1.28, (Y-400)/1.28-128+150); hx, hy = 700, 600; d = (k3-a-.2)/2
    for j in (1, 0):
        q = (t-a)/d-j; op = sm(q, .22, .48)*(1-sm(q, .70, .92)); x = lerp(150, 575, sm(q, -.35, .22))-640*sm(q, .88, 1.22)
        if -.5 < q < 1.3: kisi(b, x, lerp(450, 470, op), 1.2, 1, ['bay', 'selim'][j], dict(bak=(.6, .7), goz=lerp(1, .12, op)*goz_kirp(t, j), gul=.25), egil=lerp(.2, 1.7, op), golge=(-30, 26, .42, 24))
    bo = sm(t, k3-.2, e+.6); el_ = 9*math.sin(t*2.1)*bo; kisi(b, 1150, 400+nef(t, 1), 1.28, -1, 'babay', dict(bak=(lerp(.5, .9, bo), lerp(.7, -.05, bo)), goz=goz_kirp(t, 2), gul=-.05), egil=.3-.2*bo, sol=dict(b=f(hx-10*bo, hy+el_), a=-.02, p='uzat'), sag=dict(b=(90, 500), a=.1), golge=(36, 26, .42, 24)); b.restore(); return b, dict(isik=900, doy=.62)
# ---- F02: alacakaranlıkta iki ışık
def _ova2(b):
    d = dik(-200, -200, 2900, 760); b.boya(d, rgb('4a4a6a'), ton=(0, 0, 0, 700, rgb('c98a6a'))); b.yika(d, rgb('2e2b46'), .35, ton=(0, 0, 0, 420, AK)); dag(b, 121, 560, 70, rgb('5a5470'), rgb('7a6a74'), 900, 1.2, x0=-300, x1=2900); q = dik(-200, 690, 2900, 1400); b.boya(q, rgb('5a5058'), ton=(0, 690, 0, 1080, rgb('3a3644'))); b.kontur(dik(-200, 688, 2900, 1500), 4, en=90); r = rg(122); [b.boya(daire(float(x), float(y), float(s)), rgb('f3e6c4'), .7) for x, y, s in zip(r.uniform(-100, 2800, 60), r.uniform(0, 330, 60), r.uniform(1.2, 3.2, 60))]
    ordugah(b, 123, 700, 905, 40, .16, .44, [rgb('7a5a52'), rgb('6a5a5e'), rgb('5a5f74'), rgb('75604e')], .95, x0=-60, x1=1150); cadir(b, 560, 800, .92, rgb('8a2c2a'), None, .15, 1., buyuk=True); cadir(b, 2330, 860, .40, rgb('b9ab9a'), None, .3, 1.)
def ikiisik(t, S):
    a, e = s0('F02'), s1('F02'); k = kel('F02', 'Mustafa'); i_ = kel('F02', 'Aralarında'); u = sm(t, k-.4, k+3.2); g = sm(t, i_, e+1); b = Tuval(S); b.save(); z_ = lerp(lerp(1.05, 1.15, u), .745, g); kamera(b, min(2795-960/z_, lerp(lerp(820, 2000, u), 1440, g)), lerp(560, 600, g), z_, 960, 560); levha(b, 'ova2', _ova2, 2960, 1500, -150, -150, 1.); r = rg(5)
    for x in r.uniform(-40, 1120, 46): f = .5+.5*math.sin(t*(2+x % 3)+x); isik_(b, float(x), float(r.uniform(720, 900)), 30+18*f, a=.5)
    isik_(b, 560, 780, 300, a=.5+.05*math.sin(t*7)); isik_(b, 2330, 835, 130+8*math.sin(t*8), a=.95); b.boya(daire(2330, 852, 7), rgb('fff3cf')); b.restore(); return b, dict(isik=700, doy=.8)
# ---- F03: ok kâğıdı deler
def _cadirb(b): b.boya(tum(), rgb('e0b878'), ton=('r', 900, 560, 1200, rgb('f6dca0'))); [b.yika(egri([(x-10, -100), (x+50, -100), (x+70, H+100), (x+4, H+100)]), rgb('8a5a36'), .38, 18) for x in (180, 620, 1180, 1660)]; [kivrim(b, [(x, -100), (x+12, 500), (x+26, H+100)], 4, rgb('8a5a36'), .6) for x in (180, 620, 1180, 1660)]; b.desen(tum(), nokta(rgb('c98f52'), 46), 0, 0, 1.5, a=.35)
def okd(t, S):
    a = kel('F03', 'bir ok'); o = a+.38; k2 = kel('F03', 'Ucunda'); v = t-o; b = Tuval(S); ti = math.exp(-max(0, v)*3.2)*math.sin(v*44)*(v > 0); z = 1.03+.05*sm(t, a-2, o)+.05*math.exp(-max(0, v)*6)*(v > 0)+.25*sm(t, k2-.2, k2+1.2); b.save(); kamera(b, lerp(960, 1010, sm(t, k2-.2, k2+1.2)), lerp(540, 560, sm(t, k2-.2, k2+1.2)), z, a=.006*ti); sakla(b, 'cadirb', _cadirb, 1.3); karart(b, .30, rgb('3a2430'), [(900, 600, 1300, .9)])
    if v > -.03:                                                                           # yırtık: lif lif
        x0, y0 = 760, 640; g = ln(v, -.03, .10); r = rg(31); P = [(x0+(58+30*math.sin(7*th+1)+16*math.sin(13*th))*g*math.cos(th)*1.25, y0+(44+22*math.sin(5*th+2)+14*math.sin(11*th))*g*math.sin(th)) for th in np.linspace(0, 6.283, 40)[:-1]]; b.boya(egri(P), rgb('2a1f26')); b.kontur(egri(P), 4)
        for i in range(34): th = float(r.uniform(0, 6.283)); l = float(r.uniform(40, 170))*g; c, s_ = math.cos(th), math.sin(th); sw = 14*math.sin(t*2+i)*math.exp(-max(0, v)*.4); b.hat(firca([(x0+56*c, y0+42*s_), (x0+(56+l*.5)*c+sw, y0+(42+l*.5)*s_+8), (x0+(56+l)*c+sw*1.6, y0+(42+l*.9)*s_+22*(l/170))], 7, uc=(.9, .05)), rgb('f6e6bd') if i % 3 else MUREKKEP, .9)
        [b.hat(firca([(x0+70*c, y0+50*s), (x0+(70+150*g)*c+10, y0+(50+120*g)*s-6), (x0+(70+300*g)*c, y0+(50+230*g)*s)], 4, uc=(.9, .02)), MUREKKEP, .75) for c, s in ((-.9, -.35), (-.5, .8), (.2, -.95), (.35, .9))]
        gi = 1-(1-ln(v, -.03, .06))**2; an = -.42+.05*ti; c_, s_ = math.cos(an), math.sin(an); L0 = 560*gi; b.save(); b.tasi(x0, y0); b.don(an); b.kirp(dik(-900, -200, 6, 200)); b.yika(firca([(-L0+20, 26), (0, 18)], 18, uc=(.3, 1)), SEPYA, .5, 7); ok_(b, -L0, 0, 2.7, 1.); b.restore()
    b.restore(); return b, dict(isik=900, doy=.85)
def okkagit(t, S):
    """Sarılı kâğıt açılır; kırmızı yazı."""
    a = kel('F03', 'kâğıt vardı')-.2; c = kel('F03', 'Babanın'); u = sm(t, a+.1, c+.1); e = s1('F03'); b = Tuval(S); b.save(); kamera(b, 960, 540, 1.0+.07*sm(t, a, e+1)); sakla(b, 'cadirb', _cadirb, 1.3); karart(b, .55, rgb('3a2430'), [(700, 540, 1300, .95)]); w = lerp(70, 1120, u); h = 520; x0 = 960-560
    b.save(); b.tasi(18, 24); b.yika(dik(x0, 290, x0+w, 290+h), SEPYA, .6, 18); b.restore(); p = egri([(x0, 288, 's'), (x0+w*.5, 280+6*math.sin(t)), (x0+w, 290, 's'), (x0+w, 290+h, 's'), (x0+w*.5, 300+h), (x0, 292+h, 's')]); b.boya(p, rgb('f4e6c8')); b.save(); b.kirp(p)
    for i in range(4): yaziz(b, x0+90, x0+1040-(110 if i == 0 else 0), 400+104*i, 36, 140+i, 1., rgb('7c1a1c') if i > 1 else MUREKKEP)
    b.restore(); b.kontur(p, 5, SEPYA, en=80)
    for xr, k in ((x0+w, 1), (x0, 0)): r_ = 46 if k else 30; q = dik(xr-r_*.5, 270, xr+r_*.9, 312+h, 20); b.boya(q, rgb('e6d3ac')); b.yika(dik(xr+r_*.2, 262, xr+r_, 320+h), SEPYA, .5, 9); b.kontur(q, 5, en=70); kivrim(b, [(xr+r_*.2, 290), (xr+r_*.15, 560), (xr+r_*.2, 300+h)], 3.4, a=.6)
    for yn, xx, yy in ((1, x0-10, 640), (-1, x0+w+30, 660)): b.save(); b.tasi(xx, yy+6*math.sin(t*1.6+yn)); b.olc(1.7*yn, 1.7); yen(b, (-560, 330), (-300, 160), (-96, 6), 170, 84, AK, None, .95, tohum=5+yn, kol_agzi=rgb('fbf7ee')); el(b, -104, 2, -.12, 1.05, 'kalem', 1, KISI['mus']['ten']); b.restore()
    b.restore(); return b, dict(isik=700, doy=.85)
# ---- F04: yalvaranlar
def _cadiri(b): b.boya(tum(), rgb('8a5f48')); d = dik(-100, -100, W+100, H+100); b.desen(d, karanfil(rgb('b07a54'), rgb('6f7a5a')), 0, 0, 1.6, a=.8); [b.yika(egri([(x-10, -100), (x+60, -100), (x+80, H+100), (x+4, H+100)]), MUREKKEP, .4, 18) for x in (240, 760, 1300, 1760)]; k = dik(-100, 860, W+100, H+100); b.boya(k, NAR); b.desen(k, saz(rgb('d9a25a'), LACIVERT), 0, 850, 1.4); b.kontur(dik(-100, 856, W+100, 880), 5, en=80); b.hat(firca([(1010, -100), (1014, 880)], 34, uc=(1, 1), us=.05), rgb('6a4630')); b.kontur(dik(994, -100, 1030, 880), 4, en=90)
def yalvar(t, S):
    a, e = s0('F04'), s1('F04'); b = Tuval(S); f = 1+.04*math.sin(t*9.)+.03*math.sin(t*23); b.save(); kamera(b, 940, 540, 1.02+.06*sm(t, a-1, e+1)); sakla(b, 'cadiri', _cadiri, 1.1); k1 = kel('F04', 'Onunla')
    for j, (x, y, s, c, th, yd) in enumerate(((150, 470, 1.0, rgb('7c5a44'), 61, .2), (700, 440, 1.02, rgb('5d6b7a'), 62, 1.1), (420, 520, 1.16, rgb('5f6b4e'), 63, 2.1))): q = .5+.5*math.sin(t*2.2+yd); asker_(b, x, y+nef(t, j), s, 1, c, th, bak=(.9, .05), yuz=dict(huz=.7, cat=.2, gul=-.4, agiz=.28*abs(math.sin(t*8+j*2))*(j == 2)*(k1 < t < e), goz=goz_kirp(t, j)), sag=dict(b=(lerp(170, 250, q), lerp(430, 350, q)), a=-.3-.2*q, p='ver'), egil=.5+.5*q, golge=(-46, 26, .4, 24))
    karart(b, .46, rgb('33263a'), [(1080, 700, 1250*f, .95)]); kisi(b, 1500, 430+nef(t, 2), 1.28, -1, 'mus', dict(bak=(lerp(.6, .2, sm(t, k1, e)), lerp(.1, .6, sm(t, k1, e))), huz=.3, gul=.12, goz=.9*goz_kirp(t, 4)), egil=.2, golge=(46, 30, .45, 28)); mum(b, 1090, 960, 1.9, .55, t); isik_(b, 1090, 800, 420*f, a=.4); b.restore(); return b, dict(isik=1090, doy=.78)
# ---- F05-F08: kâğıtta üç yol
def _rahlek(b): b.boya(tum(), rgb('4a3634')); d = dik(-100, -100, W+100, H+100); b.desen(d, karanfil(rgb('6e5046'), rgb('4f5a48')), 0, 0, 2.); b.yika(d, MUREKKEP, .35); b.boya(dik(120, 20, 1800, 1100), rgb('7a5236')); b.kontur(dik(120, 20, 1800, 1100), 6, en=90); kagit(b, 960, 560, 1460, 980, .006, rgb('f4e6c8'), altin_=True)
YOL3 = [[(960, 900), (860, 780), (700, 700), (560, 560), (470, 380)], [(960, 900), (950, 740), (985, 600), (940, 460), (962, 340)], [(960, 900), (1070, 780), (1230, 720), (1330, 580), (1452, 430)]]
def silinti(b, P, v, tohum):
    """Parmakla silinen ıslak çizgi: dağılmış leke kalır."""
    if v <= 0: return
    Q = ornek(P, 60); m = max(3, int(60*v)); w = 34+18*np.sin(np.arange(60)*.7+tohum); b.yika(serit(Q[:m], w[:m]), MUREKKEP, .45, 7); b.yika(serit(Q[:m]+np.array([10, 6]), w[:m]*.5), MUREKKEP, .35, 3); r = rg(tohum, 7); [b.hat(firca([tuple(Q[int(i)]+(float(dx), float(dy))), tuple(Q[min(59, int(i)+7)]+(float(dx)*1.1, float(dy)))], 3.2, uc=(.7, .1)), MUREKKEP, .4) for i, dx, dy in zip(r.integers(0, max(1, m-8), 26), r.normal(0, 13, 26), r.normal(0, 8, 26)) if i < m-7]
def ucyol(t, S):
    a = s0('F05'); K1, K2, K3 = kel('F05', 'Kaçabilirdi'), s0('F06'), s0('F07'); si = s0('F08'); e = s1('F08'); b = Tuval(S); b.save(); z = 1.0+.05*sm(t, a, e); kamera(b, lerp(960, 1010, sm(t, si, e+1)), 540, z); sakla(b, 'rahlek', _rahlek, 1.1)
    g1, g2, g3 = ln(t, K1-.3, K1+1.1), ln(t, K2-.3, K2+1.0), ln(t, K3-.1, K3+1.2); ks = kel('F08', 'belki'); s1_, s2_ = ln(t, kel('F08', 'Ama')-.1, kel('F08', 'Ama')+.9), ln(t, kel('F08', 'bir daha')+.1, kel('F08', 'bir daha')+1.1); al1, al2 = 1-.86*sm(s1_, .3, 1.), 1-.86*sm(s2_, .3, 1.)
    q = sm(t, K1+.7, K1+2.)                                                                 # 1: gece, tek atlı
    if q > 0: b.kat(q*al1); b.yika(daire(440, 260, 270, 170), rgb('2e2b46'), .92, 26); [b.boya(daire(300+47*i, 180+37*((i*5) % 4), 3.4), AK) for i in range(7)]; atli(b, 452, 372, .30, -1, t*7, 'musc', rgb('1e181c'), MUREKKEP, t=t); b.restore()
    q = sm(t, K2+.7, K2+1.9)                                                                # 2: mızraklı asker, önünde boş taht
    if q > 0: b.kat(q*al2); [minik(b, 800+54*i+8*(i % 2), 330+14*(i % 2), 1.02, MUREKKEP, 0, True) for i in range(7)]; b.restore()
    q = sm(t, K3+.8, K3+2.1)                                                                # 3: otağ ve ışık
    if q > 0: b.kat(q); isik_(b, 1490, 330, 260, rgb('ffdf9a'), .8); cadir(b, 1490, 420, .80, LAL, cintemani(LAL), .25, .6, buyuk=True); b.restore()
    uc = (960, 900)
    for P, g, al in ((YOL3[0], g1, al1), (YOL3[1], g2, al2), (YOL3[2], g3, 1.)):
        if g > 0: Q = ornek(P, 90); m = max(3, int(90*g)); w = 13+3*np.sin(np.arange(90)*.3); w[:12] = np.linspace(6, 13, 12); b.hat(serit(Q[:m], w[:m]), MUREKKEP, al); uc = tuple(Q[m-1]) if g < 1 or P is YOL3[2] or t < (K2 if P is YOL3[0] else K3) else uc
    silinti(b, YOL3[0][::-1], s1_, 3); silinti(b, YOL3[1][::-1], s2_, 9); b.boya(daire(960, 902, 15), MUREKKEP); gz = sm(t, a-.8, a)*(1-sm(t, K3+1.5, K3+2.2))
    if gz > 0: b.save(); b.tasi(0, 700*(1-gz)); el_yazan(b, uc[0], uc[1]+3*math.sin(t*17), 1.5, AK, cintemani(AK, rgb('efe8da')), rgb('fbf7ee'), KISI['mus']['ten'], kol=((1000, 760), (420, 330))); b.restore()
    ge = sm(t, kel('F08', 'Ama')-.7, kel('F08', 'Ama')-.1)
    if ge > 0:                                                                             # silen parmak
        pz = lambda P, v: ornek(P[::-1], 60)[min(59, int(59*v))]; p1, p2 = pz(YOL3[0], s1_), pz(YOL3[1], s2_); m = sm(t, kel('F08', 'bir daha')-.5, kel('F08', 'bir daha')+.1); son = sm(t, kel('F08', 'bir daha')+1.2, kel('F08', 'bir daha')+2.1); x, y = (p1*(1-m)+p2*m); x, y = lerp(x, 1180, son), lerp(y, 700, son); wb = 14*math.sin(t*16)*(0 < s1_ < 1 or 0 < s2_ < 1); b.save(); b.tasi(0, 800*(1-ge)); b.save(); b.tasi(x+wb, y); b.olc(1.55); b.don(.85 if son < .01 else lerp(.85, .2, son)); b.tasi(100, -12); b.olc(-1, 1); yen(b, (-1100, 260), (-420, 80), (-4, 0), 176, 84, AK, cintemani(AK, rgb('efe8da')), .95, tohum=6, kol_agzi=rgb('fbf7ee')); el(b, -12, 0, 0, 1.05, 'uzat' if son < .5 else 'ver', 1, KISI['mus']['ten']); kr = max(s1_*.7, s2_); b.yika(egri([(72, 2), (92, -4), (110, 10), (100, 30), (80, 18)]) if son < .5 else egri([(70, -14), (96, -16), (112, -4), (98, 12), (72, 10)]), MUREKKEP, .85*kr, 2.5); b.restore(); b.restore()
    karart(b, .28, rgb('33263a'), [(960, 560, 1300, .9)]) if 0 else None; b.restore(); return b, dict(isik=1400, doy=.85)
# ---- F09: yüzü
def yuz9(t, S):
    a, e = s0('F09'), s1('F09'); c = kel('F09', 'Ben'); d = kel('F09', 'Bana'); b = Tuval(S); f = 1+.04*math.sin(t*9.)+.03*math.sin(t*23); ko = abs(math.sin(t*7.7))*(.5+.5*math.sin(t*11.3)) if (c < t < kel('F09', 'dedi')) or (d < t < e-.1) else 0; b.save(); kamera(b, 900, 500, 1.0+.12*sm(t, a-1, e+1)); sakla(b, 'cadiri', _cadiri, 1.1); karart(b, .5, rgb('33263a'), [(1330, 640, 1250*f, .95)]); w = sm(t, a+.2, a+1.4)
    kisi(b, 780, 470+nef(t)*1.6, 1.72, 1, 'mus', dict(bak=(lerp(.5, .8, w), lerp(.8, -.15, w)), goz=goz_kirp(t, 4), agiz=.30*ko, gul=.15, kas=.25*w, huz=.25), egil=lerp(.6, -.2, w)+.25*ko*math.sin(t*2.7), golge=(-60, 34, .5, 32), sag=dict(b=(lerp(190, 120, w), lerp(380, 480, w)), a=lerp(-.5, -.1, w), p='kalem', e=lambda q: kagit(q, 130, 30, 150, 90, .1, rgb('f4e6c8'), 3, 1., 140, 7, altin_=False, golge=False)))
    mum(b, 1420, 980, 2.3, .6, t); isik_(b, 1420, 770, 520*f, a=.42); b.restore(); return b, dict(isik=1300, doy=.8)
# ---- F10: karanlıkta eski sofra; Paşa silinir, kaşığı kalır
def eskisofra(t, S):
    a, e = s0('F10'), s1('F10'); k = kel('F10', 'öldürtmüştü'); al = 1-sm(t, k-.5, k+.9); b = Tuval(S); gr = sm(t, a-.5, a+1.2); u = sm(t, k+.5, e+.8); sofra(.0+t*.5, S, b=b, ye=1-sm(t, a+1.6, a+2.6), ia=al, bos=1, kal=[(1370, 1.)] if al < 1 else (), z=lerp(1.02, 1.30, u), cx=lerp(960, 1170, u), cy=lerp(540, 640, u), cyz=dict(bak=(-.5, .1), gul=.1), cyon=1 if 0 else -1, by=dict(bak=(.7, 0), gul=.3*(1-sm(t, kel('F10', 'Babası bir'), k))))
    if 0 < al < 1: cx = 1540; b.yika(daire(1540, 660, 330*(1-al)+80, 420), MUREKKEP, .55*math.sin(al*math.pi), 46)
    b.yika(dik(-200, -200, W+200, H+200), rgb('1c1620'), lerp(1., .46, gr)); isik_(b, lerp(900, 1380, u), lerp(900, 960, u), lerp(900, 420, u), rgb('ffd89a'), .30*gr); return b, dict(isik=900, doy=.55)
# ---- F11: uzaktaki ışıklar söner; biri kalır
def _geceova(b): d = dik(-100, -100, W+100, H+100); b.boya(d, rgb('2e2b46'), ton=(0, 0, 0, 760, rgb('5a4f6a'))); r = rg(131); [b.boya(daire(float(x), float(y), float(s)), rgb('f3e6c4'), .75) for x, y, s in zip(r.uniform(0, 1920, 70), r.uniform(0, 420, 70), r.uniform(1.2, 3., 70))]; dag(b, 132, 620, 70, rgb('3a3650'), rgb('4a445a'), 900, 1.); q = dik(-100, 730, W+100, H+100); b.boya(q, rgb('35303e')); b.kontur(dik(-100, 728, W+100, H+200), 4, en=90)
ISK = [(1010+float(x), 742+float(y)) for x, y in zip(rg(133).uniform(0, 840, 30), rg(134).uniform(0, 90, 30))]
def sonisik(t, S):
    a, e, g = s0('F11'), s1('F11'), s0('G01')-1.2; c = kel('F11', 'Babam'); b = Tuval(S); z = 1.0+.10*ln(t, a-1, g+1); ko = abs(math.sin(t*6.9))*(.5+.5*math.sin(t*10.7)) if c < t < e-.1 else 0; b.save(); kamera(b, 900, 520, z); sakla(b, 'geceova', _geceova, 1.1); n = len(ISK)
    for i, (x, y) in enumerate(ISK):
        so = e-1.4+(g-e+.6)*((i*7) % n)/n; al = 1-sm(t, so, so+.35)
        if al > 0: f = .8+.2*math.sin(t*(3+i % 4)+i); isik_(b, x, y, 34*f, a=.7*al); b.boya(daire(x, y, 3.4), rgb('fff0c0'), al)
    isik_(b, 1430, 770, 90+5*math.sin(t*8), a=.9); b.boya(daire(1430, 772, 6.5), rgb('fff6da')); du = sm(t, e+.2, e+2.)
    kisi(b, 620, 480+nef(t)*1.8, 1.85, 1, 'mus', dict(bak=(.85, .12), goz=lerp(1., .92, du)*goz_kirp(t, 4, 4.4), agiz=.28*ko, gul=.1, huz=.35+.2*du), egil=-.05+.2*du, golge=None); ce = egri([(-200, -200), (230, -200), (150, 300), (190, 700), (130, 1300), (-200, 1300)]); b.yika(ce, rgb('1c1620'), .8, 8); b.restore(); return b, dict(isik=1430, doy=lerp(.75, .55, du))
k_ = kel
PLAN = [('kardes', s0('F01')-.8, kardes, dict(sure=1., x=1500, y=500)), ('ikiisik', s0('F02')-.8, ikiisik, None), ('okd', s0('F03')-1.0, okd, None), ('okkagit', k_('F03', 'kâğıt vardı')-.15, okkagit, None), ('yalvar', s0('F04')-.9, yalvar, None), ('ucyol', s0('F05')-.9, ucyol, None), ('yuz9', s0('F09')-.9, yuz9, None), ('eskisofra', s0('F10')-.9, eskisofra, dict(sure=1.2, x=1400, y=600)), ('sonisik', s0('F11')-1.1, sonisik, dict(sure=1.1, x=960, y=540, erit=1))]
