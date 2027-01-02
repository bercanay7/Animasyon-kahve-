"""H: Üçüncü kaşık. I: Oğlum. Renk yok; yalnız mürekkep."""
from ortak import *
import ortak
from s_b import yazar, KISI, GIY
from s_a import zemin, yatay, tutulan, KAS, _yakin, _masa
from s_b import _bahcem, minyat
from s_d import _has
from s_e import _uzak, YG
from s_l import _otagi, _asker_g, sirtbaba
from golge import *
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
        asker_(b, x, y+nef(t, i)*1.2, s, yn, kar(KRK, MUREKKEP, .12*(i % 3)), 1400+i, bak=bk, yuz=dict(yz, goz=yz['goz']*goz_kirp(t, i, 4.5)), egil=eg, sag=sg, alt='bagdas')
    sini(b, 960, 1010, 780, 130); kase(b, 960, 950, 1.3); buhar(b, 960, 900, t, .7*(1-sm(t, a, e-1.5)), 200, c=rgb('e6dcc6')); [kasik(b, x, y, r, 1.05) for x, y, r in ((420, 985, .1), (640, 1048, -.06), (1180, 1052, math.pi+.10))]; b.restore(); return b, dict(isik=500, doy=.07)
# ---- H02: mürekkep durmaz, kâğıdın bir yanı çöker
def _rahley(b): b.boya(tum(), rgb('6a6058')); [b.kontur(dik(-100, -40+150*i, W+100, 110+150*i), 4, en=90) for i in range(9)]; b.yika(tum(), MUREKKEP, .25)
def yahyaz(t, S):
    a = s0('H02')-.9; b = Tuval(S); b.save(); kamera(b, 900, 540, 1.0+.05*sm(t, a, a+3)); sakla(b, 'kamp', _kamp, 1.15); yazar(b, t, 640, 330, 1.05, 'yahya', .2+.3*sm(t, a, a+3), dict(bak=(.5, .9), huz=1., gul=-.6, goz=.8*goz_kirp(t, 4)), gl=None); b.restore(); adi(b, 'Yahya', 1400, 250, t, kel('H02', 'Yahya')-.1, 2.6, boy=82, a=.02); return b, dict(isik=500, doy=.07)
def meded(t, S):
    """İkinci satırın bir yanı çöker: harfler yerinden kayar, ıslak mürekkep aşağı süzülür. Kâğıt yırtılmaz."""
    a, c, e = kel('H02', 'Meded')-.5, kel('H02', 'Bu cihanın'), s1('H02'); yk_ = kel('H02', 'yıkıldı'); b = Tuval(S); b.save(); kamera(b, 960, 540, 1.0+.06*sm(t, a, e+2)); sakla(b, 'rahley', _rahley, 1.1); (u1, u2), uc = el_yeri(t, [(a+.4, c-.1, 430, 1490, 360, 50, 221), (c, yk_+.5, 430, 1490, 550, 50, 222)], .26, 40); dd = sm(t, yk_+.15, e+1.5); kx = 1000
    kagit(b, 960, 545, 1240, 860, 0, rgb('e9dfc9'), altin_=False); b.save(); b.kirp(dik(345, 120, 1575, 970)); sag = dik(kx, -200, 2000, 1300); sol = dik(-200, -200, kx, 1300)
    b.save(); b.kirp(sag); [yaziz(b, 430, 1490, 360+190*i, 50, 221+i, u) for i, u in ((0, u1), (1, u2)) if u > 0]; b.restore()
    N = 26                                                                                 # sol yarı: her harf kendi ağırlığıyla iner
    for k in range(N):
        xa, xb = lerp(345, kx, k/N), lerp(345, kx, (k+1)/N); w = ((kx-(xa+xb)/2)/(kx-345)); dy = (150*w**1.7+16*w*math.sin(k*2.3))*dd; b.save(); b.tasi(xb, 550); b.don(-.24*w*dd); b.tasi(-xb, -550+dy); b.kirp(dik(xa-1, 440, xb+1, 700)); (yaziz(b, 430, 1490, 550, 50, 222, u2) if u2 > 0 else None); b.restore()
    b.save(); b.kirp(dik(-200, -200, kx, 440)); yaziz(b, 430, 1490, 360, 50, 221, u1) if u1 > 0 else None; b.restore()
    for i in range(8):                                                                     # süzülen mürekkep
        g = ln(t, yk_+.5+.14*i, yk_+3.3+.14*i); x = 450+62*i+12*math.sin(i*3.); w = (kx-x)/(kx-345); y0 = 562+150*w**1.7*dd; h = (70+130*abs(math.sin(i*2.1)))*sm(g)
        if g > 0: b.hat(firca([(x, y0), (x+3*math.sin(i), y0+h*.5), (x, y0+h)], 6+3*math.sin(i*1.7), uc=(1, .55)), MUREKKEP, .9); b.hat(daire(x, y0+h, 5+1.6*math.sin(i)), MUREKKEP, .9)
    b.restore(); g = 1-sm(t, yk_+.3, yk_+1.3)
    if g > 0 and t > a: b.save(); b.tasi(0, 700*(1-g)); el_yazan(b, uc[0]-2, uc[1]+4*math.sin(t*17), 1.5, GIY['yahya'][0], None, KUM, KISI['yahya']['ten'], kol=((900, 700), (400, 320))); b.restore()
    b.restore(); return b, dict(isik=300, doy=.06)
# ---- I05: dışarıda askerin gölgesi Paşa'yı gösterir; Paşa mührü sahibinin avucuna koyar. Renk yalnız o yende
def muhur_(b, x, y, s=1., a=0., yat=0.):
    """Yuvarlak altın mühür: kazınmış üç kavis, çevresinde inci sırası; tepesindeki halkadan ipiyle sarkar. yat: avuca inince yassılır."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); R = 45; ry = R*(1-.60*yat); cy = -14+18*yat; L = _L(b); hx, hy = 34*yat, cy-ry-9+12*yat; ip = firca([(hx, hy-4), (lerp(3, 74, yat), lerp(-84, cy-34, yat)), (lerp(0, 118, yat), lerp(-108, cy+6, yat))], 7, uc=(.9, .5), us=.1); b.hat(ip, LAL); b.kontur(ip, 2.2*L, en=24)
    b.kontur(daire(hx, hy, 9, 9*(1-.4*yat)), 7.5*L, en=20); b.altin(daire(hx, hy, 9, 9*(1-.4*yat)), 1., 5); kn = daire(0, cy+7*yat+3, R, ry); b.altin(kn); b.kontur(kn, 4.2, en=50); b.yika(kn, SEPYA, .35); p = daire(0, cy, R, ry); b.altin(p); b.kontur(p, 3.8, en=50); m = lambda P: [(u, cy+v*ry/R) for u, v in P]; b.tel(daire(0, cy, R*.80, ry*.80), SEPYA, 2.4*L, .9)
    [b.boya(daire(R*.90*math.cos(q), cy+ry*.90*math.sin(q), 1.9), SEPYA, .8) for q in np.linspace(0, 2*math.pi, 25)[:-1]]
    b.save(); b.tasi(0, cy); b.olc(1, ry/R); yl_ = []                                       # kazınmış üç satır: altını siler, oyuk kalır
    for k_, (x_, y_) in enumerate(((20, -15), (29, 3), (20, 21))): P, N = satir(-x_, x_, y_, 12, 811+k_); yl_ += [serit(ornek(q, 14), 3.4*(.6+.5*np.abs(np.sin(np.linspace(.4, 3.0, 14)+i_)))) for i_, q in enumerate(P)]+[daire(*q, 1.7) for q in N]
    b.boya(topla(yl_), rgb('3a260c'), .95); b.restore()
    b.restore()
def muhur(t, S):
    """Askerin gölgesi duvarda yükselir, kollar Paşa'yı gösterir; Paşa mühre bakar."""
    a, su, am = s0('I05')-1.0, kel('I05', 'suçladı'), kel('I05', 'Ama'); b = Tuval(S); ra = sm(t, a+.1, su+.1); pu = sm(t, a, am+.3); al = sm(t, su+.2, am+.1); b.save(); kamera(b, lerp(900, 950, pu), lerp(530, 560, pu), lerp(1.02, 1.16, pu)); sakla(b, 'otagi', _otagi, 1.3); isik_(b, 960, 330, 1100, rgb('fff0cf'), .55)
    ko = [firca([(250+170*i, 560), (300+150*i+(40 if i < 3 else -40), 470), (lerp(300+150*i, 700, .55), 400+14*i)], 40, uc=(.9, .35), us=.2) for i in range(1, 7) if abs(i-3) > 0]
    b.yika(birles([koy_(_asker_g(20), 90, 330+520*(1-ra), 1.05)]+[koy_(k, 0, 620*(1-sm(t, su-.8, su+.1)), 1.) for k in ko]), KG, .58, 7.)
    kisi(b, 760, 430+nef(t)*1.3, 1.30, 1, 'rus', dict(bak=(lerp(-.7, .35, al), lerp(-.1, .95, al)), huz=.9, gul=-.8, cat=.3*(1-al), goz=lerp(1., .62, al)*goz_kirp(t, 5)), egil=.2+.5*al, sag=dict(b=(lerp(96, 176, al), lerp(452, 300, al)), a=lerp(.10, -.05, al), p='kalem', e=lambda q: muhur_(q, 92, 104, 1.05, -lerp(.10, -.05, al))), golge=(-46, 30, .5, 30)); b.restore(); karart(b, .40, rgb('1c1824'), [(lerp(900, 950, pu), 520, 1000, .95)]); return b, dict(isik=900, doy=.10)
def muhury(t, S):
    """Yakın: Paşa'nın parmakları mührü bırakır, babanın avucu kapanır. Renk yalnız o yende."""
    a, vm, ba, e = kel('I05', 'Ama')-.12, kel('I05', 'vermemişti'), kel('I05', 'Babası'), s1('I05'); b = Tuval(S); z = lerp(1.0, 1.16, sm(t, a, e+1.6)); HX, HY = 760, 700; b.save(); kamera(b, lerp(960, 1010, sm(t, a, e+1.6)), lerp(540, 590, sm(t, a, e+1.6)), z); b.boya(tum(), rgb('2b2530')); b.save(); b.tasi(-700, -560); b.olc(2.1); sakla(b, 'otagi', _otagi, 1.3); b.restore(); b.yika(tum(), rgb('17131c'), .72); isik_(b, 900, 520, 900, rgb('fff0cf'), .30)
    al = sm(t, a-.75, a+.45); br = vm+.28; dus = ln(t, br, br+.22)**2; ge = sm(t, br+.12, br+1.0); gel = sm(t, a-.95, a+.62); kp = sm(t, ba-.02, ba+.10); kq = 1-sm(t, ba+.06, ba+.20); nf = 5*math.sin(t*1.3); hx, hy = lerp(2300, HX, al), HY+nf+150*sm(t, ba+.22, e+1.4)+16*math.exp(-max(0, t-br-.22)*7)*math.sin(max(0, t-br-.22)*22)*(t > br+.22); sx, sy = hx+196, hy-40
    if t < br+1.05:                                                                        # Paşa'nın eli mührü avucun üstüne getirir, bırakır; mühür elindeyken durduğu yerden düşer
        px, py = lerp(-500, 990, gel)-1400*ge, lerp(38, 350, gel)-230*ge+10*math.sin(min(t, br)*1.9)
        for pz_, ga_ in (('kalem', 1-ln(t, br+.03, br+.08)), ('dur', ln(t, br, br+.045))):
            if ga_ > 0: b.kat(ga_) if ga_ < 1 else None; yatay(b, px, py, 3.0, 1, rgb('3f5a4a'), karanfil(rgb('b9c0a0'), rgb('6f8a72')), rgb('b7ac8c'), KISI['rus']['ten'], pz_, e=(lambda q: muhur_(q, 92, 17+66*.83, .83, 0)) if t < br else None, a=.10, tohum=5); b.restore() if ga_ < 1 else None
    if kq > 0:
        b.kat(kq) if kq < 1 else None
        if t >= br: muhur_(b, lerp(990-34.2, sx, dus), lerp(350+10*math.sin(br*1.9)+178.65, sy-30, dus), lerp(2.6145, 2.3, dus), .10*(1-dus), yat=.52*dus)
        yatay(b, hx+60*sm(t, ba+.25, e+1.4), hy, 3.7, -1, NAR, cintemani(NAR), rgb('8a7a5c'), KISI['babay']['ten'], 'ver', a=.02, tohum=9); b.restore() if kq < 1 else None
    if kp > 0: b.kat(kp) if kp < 1 else None; yatay(b, hx+60*sm(t, ba+.25, e+1.4), hy, 3.7, -1, NAR, cintemani(NAR), rgb('8a7a5c'), KISI['babay']['ten'], 'tut', a=.02+.16*sm(t, ba+.22, e+1.4), tohum=9); b.restore() if kp < 1 else None
    b.restore(); karart(b, .36, rgb('120e16'), [(900, 620, 1000, .95)]); cx_, cy_ = lerp(960, 1010, sm(t, a, e+1.6)), lerp(540, 590, sm(t, a, e+1.6)); return b, dict(isik=1000, doy=.10, yerel=(960+(hx+760-cx_)*z, 540+(hy+190-cy_)*z, 900*z, 520*z, .95, 1))
# ---- I01: aynı eşik, aynı yol. Uzakta bir nokta belirir; gelen o değildir
def yoldan(t, S):
    a, g, e = s0('I01')-1.3, kel('I01', 'Annesi'), s0('I02')-1.0; b = Tuval(S); u = ln(t, a-.2, g+.2); v = lerp(1., .50, u**.8); z = 1.16; b.save(); kamera(b, lerp(900, 880, sm(t, a, e)), 560, z+.05*sm(t, a, e)); sakla(b, 'uzak', _uzak, 1.15); p = YG[min(299, int(40+259*v))]; s = float(np.interp(v, [0, .35, .7, .9, 1], [.52, .26, .09, .03, .012])); al = sm(t, a, a+.5)
    if s < .05: b.boya(daire(float(p[0]), float(p[1])-170*s, 7, 9), MUREKKEP, al)
    else: atli(b, float(p[0]), float(p[1]), s, -1 if YG[min(299, int(44+259*v))][0] >= p[0] else 1, t*8, 'haber', YAGIZ, MUREKKEP, t=t, yuz=dict(bak=(.5, .5)))
    kl = sm(t, a+.7, a+1.5)*(1-sm(t, g-.7, g+.8)); sr = sm(t, g+.2, g+1.6); um = sm(t, a+.5, a+1.4)*(1-sm(t, g-.6, g+.3)); hx, hy = lerp(150, 318, kl), lerp(262, -42, kl)
    kv = dict(b=(lerp(70, 126, sr), lerp(520, 250, sr)), a=lerp(.1, -.55, sr), p='dur')          # yakın kolu: çocuğun başını kendine çeker
    kisi(b, 430, 470+nef(t)*1.6, 1.85, 1, 'annei', dict(bak=(.95, lerp(lerp(.15, .0, um), .8, sr)), huz=.7+.9*sr-.3*um, gul=-.3+.35*um-.6*sr, goz=lerp(1., .32, sr)*goz_kirp(t, 3)), egil=.05+.5*sr, sag=kv)
    kisi(b, 850, 772+nef(t, 2)*1.2, 1.30, 1, 'torun', dict(bak=(.9, lerp(-.15, -.40, kl)), gul=.35*um-.05, goz=goz_kirp(t, 6)), sag=dict(b=(58, 470), a=.1), sol=dict(b=(hx, hy), a=lerp(-.5, -.75, kl), p='kalem', on=1), ara=lambda q: tahtaat(q, hx+44, hy-40, .92, a=.05, eski=.9, golge=False))
    if sr > 0: b.save(); b.kirp(dik(560, 560, 1200, 1400)); kol_(b, 430, 470+nef(t)*1.6, 1.85, 1, 'annei', kv, uzak=False); b.restore()
    b.restore(); return b, dict(isik=1300, doy=.12)
KISI['haber'] = dict(KISI['kapici'], sakal='kisa', renk=rgb('4a4048')); GIY['haber'] = (rgb('3f3844'), None, KUM, None, rgb('2c2632'))
# ---- I02: babaannenin yanındaki yer
def kucuk(t, S):
    """Mahidevran ile torunu sofrada. Sonra çocuğun rengi çekilir, yeri çıplak kâğıt kalır; kadının omzundaki eli havada kalır, sonra iner."""
    a, e = s0('I02'), s1('I02'); k = kel('I02', 'öldürdüler'); m = a+1.0; gi = sm(t, k-.5, k+1.7); dn = sm(t, k+1.2, k+3.2); z = sm(t, k+.6, e+4.2); b = Tuval(S); b.save(); kamera(b, lerp(930, 940, z), lerp(520, 610, z), lerp(1.02, 1.22, z)); sakla(b, 'kucukm', _kucukm, 1.45); ys = sal(t, a+.2, m+1.)
    du = sm(t, k+2.6, k+5.)                                                                 # el, çocuğun omzundaydı; o gidince bir süre havada kalır
    if gi < 1: b.kat(1-gi); kisi(b, 1150, 560+nef(t, 3)*.9, 1.30, -1, 'torun', dict(bak=(.45, lerp(.55, -.35, sm(t, m, m+.9))), gul=.45*(1-sm(t, k-1.4, k-.4)), goz=goz_kirp(t, 6, 3.1)), egil=.25+.5*ys, sag=dict(b=(-60+lerp(0, 6, ys), 300), a=.7, p='kalem'), golge=(0, 20, .45, 26)); b.restore()
    kisi(b, 560, 400+nef(t)*.9, 1.30, 1, 'annei', dict(bak=(lerp(.85, .6, dn), lerp(.55, .95, dn)), huz=.7+.9*dn, gul=lerp(lerp(.15, -.5, gi), -1., dn), goz=lerp(.95, .45, dn)*goz_kirp(t, 3)), egil=lerp(.35, 1.1, dn), sag=None, golge=(-30, 24, .42, 26))
    if gi > 0: b.yika(daire(1150, 700, 300, 330), rgb('efe7d6'), .55*math.sin(min(1, gi*1.1)*math.pi*.5)*(1-.45*sm(gi, .6, 1)), 60)
    sini(b, 960, 1030, 900, 150); (b.yika(daire(900, 968, 120, 20), SEPYA, .4*du, 9) if du > 0 else None); kol_(b, 560, 400+nef(t)*.9, 1.30, 1, 'annei', dict(b=(lerp(330, 236, du), lerp(352+2*math.sin(t*1.3), 448, du)), a=lerp(.42+.30*gi, .16, du), p='dur', d=(196, lerp(372, 400, du))), uzak=False); kase(b, 1100, 975, 1.0); buhar(b, 1100, 915, t, .55*(1-gi), 170, c=rgb('e6dcc6')); oy_ = sal(t, a+.3, k-1.1, 5)*(t < k-1.1); tahtaat(b, 1300+34*oy_, 944-16*abs(oy_), .92, yon=-1, a=-.10*oy_, eski=.9); b.restore(); adi(b, 'Mahidevran', 590, 100, t, kel('I02', 'Mahidevran')-.1, 3.2, boy=76); adi(b, 'Mehmed', 1600, 560, t, kel('I02', 'Mehmed')-.1, k+2.6-kel('I02', 'Mehmed'), boy=76, a=.03); return b, dict(isik=960, doy=lerp(.34, .06, gi))
def _kucukm(b): b.boya(tum(), rgb('a9a294')); d = dik(-300, -300, W+300, H+300); b.desen(d, karanfil(rgb('8a7f74'), rgb('7f8676')), 0, 0, 1.7, a=.6); b.yika(d, MUREKKEP, .12); k = dik(-300, 860, W+300, H+300); b.boya(k, rgb('8a7a70')); b.kontur(k, 5, en=90)
KISI['babae'] = dict(KISI['babay'], sac=rgb('e2ddd2'), tel=rgb('8f887e'), yas=1.5, zayif=1.25, goz=rgb('5a5248')); GIY['babae'] = GIY['babay']
# ---- I02-I03: iki kâğıt, bir söz
def _masai(b): b.boya(tum(), rgb('4a3e3a')); b.desen(tum(), altigen(rgb('5a4c46'), rgb('665650'), rgb('5a3a36')), 0, 0, 2.2, a=.7); b.yika(tum(), MUREKKEP, .25)
def gen(m, boy, font='EBGaramond_500Medium.ttf'): yazi(Tuval(.05), 'a', 0, 0, boy, a=0.); f = ortak._YF[(font, boy)]; return sum(f.getWidths(f.textToGlyphs(m)))
def oglum(t, S):
    """Solda genç babanın mektubu, sağda yaşlı padişahın buyruğu. İkisinde de aynı söz; üst üste gelir."""
    a = kel('I03', 'sonunda')-.2; o1, o2 = kel('I03', 'Merhum'), kel('I03', 'oğlum', 0); g, e = s1('I03')+.9, s0('H06')-.8; m3 = s1('I03')+1.5; b = Tuval(S); ay = sm(t, g-1.0, g+.2); bi = sm(t, m3+.3, m3+1.9); w1_, w2_ = gen('Merhum ', 76)/2, gen('Gözümün nuru, ', 76)/2; b.save(); kamera(b, 960, lerp(540, 556, bi), lerp(1.0, 1.44, bi)+.035*ln(t, a, e+1)); sakla(b, 'masai', _masai, 1.25); X = lerp(lerp(960, 1400, ay), 960-w1_, bi); XL = lerp(lerp(-500, 520, ay), 960-w2_, bi); gel = sm(t, a-.2, a+1.); yy = lerp(1160, 0, gel); BY = 76; u = ln(t, a+.8, o1-.1); so = 1-sm(t, m3-.25, m3+.55)
    if ay > 0: kagit(b, XL, 540, 800, 940, -.02, rgb('f4e6c8'), altin_=True); [yaziz(b, XL-310, XL+310-(80 if i == 0 else 0), 200+90*i, 24, 310+i, 1., rgb('5a4a3c'), .6) for i in (0, 1, 2, 6, 7)]
    kagit(b, X, 540+yy, 800, 940, lerp(.02, -.008, bi), rgb('e9dcc0'), altin_=False); [yaziz(b, X-310, X+310-(80 if i == 0 else 0), 200+90*i+yy, 24, 320+i, min(1, max(0, u*5-j)), rgb('5a4a3c'), .6) for j, i in enumerate((0, 1, 2, 6, 7)) if u*5 > j]; w_ = gen('oğlum', BY)
    if bi > 0: isik_(b, 960, 545, 760, rgb('ffe7b0'), .50*bi); b.save(); b.kirp(dik(X-398, 74, XL+398, 1006)); b.kat(.55*sm(bi, .1, .6)); [yaziz(b, XL-310, XL+310-(80 if i == 0 else 0), 200+90*i, 24, 310+i, 1., rgb('5a4a3c'), .6) for i in (0, 1, 2, 6, 7)]; b.hat(firca([(XL+372, 96), (XL+374, 540), (XL+371, 984)], 3.4, uc=(1, 1), us=.1), rgb('b98a3a'), .7); b.hat(firca([(XL+397, 76), (XL+399, 540), (XL+396, 1004)], 3., uc=(1, 1), us=.1), SEPYA, .5); b.restore(); b.restore()      # alttaki yaprağın yazısı ışıkta üsttekinden geçer
    def satir(xo, on, v1, v2, son=None, vs=0., so2=1.):                                            # "on" + oğlum; oğlum ayrı çizilir ki yerinden kalkabilsin
        wo = gen(on+' ', BY); x0 = xo-(wo+w_)/2; (yazi(b, on, x0, 560, BY, v1, so, orta=False, renk_=MUREKKEP) if v1 > 0 and so > .01 else None); (yazi(b, son, xo, 654, BY*.72, vs, so, renk_=MUREKKEP) if son and vs > 0 and so > .01 else None); xs = x0+wo
        if v2 > 0 and so2 > .01: yazi(b, 'oğlum', xs, 560, BY, v2, so2, orta=False, renk_=NAR)
    if ay > .5: satir(XL, 'Gözümün nuru,', sm(ay, .5, .9), sm(ay, .5, .9), so2=1-sm(bi, .90, 1.))
    if t > o1: satir(X, 'Merhum', ln(t, o1, o1+.7), ln(t, o2-.05, o2+.6), None, 0.)
    b.restore(); return b, dict(isik=960, doy=lerp(.48, .85, bi))
# ---- I03: Bursa'da bir avlu. Kadın bir fidan diker; on yıl geçer, ağaç çiçek açar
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
    py = dik(244, 880, 756, 922, 6); b.boya(py, rgb('c9bda4')); b.kontur(py, 5.5, en=70); [(b.boya(dik(x, 920, x+46, 985), rgb('b0a48c')), b.kontur(dik(x, 920, x+46, 985), 5, en=50)) for x in (286, 668)]
AV0 = s0('I03')-5.4
def avlu(t, S):
    """Bir fidan diker. Mevsimler döner; ağaç büyür, kadın küçülür. Bir bahar ağaç çiçek açar."""
    a = AV0; b = Tuval(S); dk = a+1.5; N = 7; E2 = kel('I03', 'ödeyemedi')-.2; yz = 0.; M = 8; D = (E2-dk)/N; q = max(0., min(N, (t-dk)/D)); i = int(min(N-1, q)) if t < E2 else N; f = q-int(q) if t < E2 else 0.; yas = min(1., q/N); cz = sm(t, E2, E2+2.2); son = sm(t, E2-.5, E2+1.2)*(1-sm(yz, .0, .06))
    if yz > 0: q = M*yz; i = N+int(min(M-1, q)); f = q-int(q) if q < M else 1.
    ak_ = yk_ = 0.
    ms = lambda j: (j % 4) if j < N else (j-N) % 4; b.save(); kamera(b, lerp(900, 1000, yas)+150*yk_, lerp(600, 530, yas)+40*yk_, lerp(1.14, 1.0, yas)+.30*yk_); sakla(b, 'avlu%d' % ms(i), lambda q_: _avlut(q_, ms(i)), 1.16); gc = sm(f, .70, 1.) if i < N else sm(f, .15, .95) if yz > 0 and i < N+M-1 else 0.
    if gc > 0: b.kat(gc); sakla(b, 'avlu%d' % ms(i+1), lambda q_: _avlut(q_, ms(i+1)), 1.16); b.restore()
    YP = [(rgb('a3ad86'), rgb('c3c89c'), .9), (rgb('7f8f68'), rgb('98a67c'), .95), (rgb('b9835a'), rgb('cfa070'), .9), (None, None, 0)]; p0_, p1_ = YP[ms(i)], YP[ms(i+1)] if gc > 0 else YP[ms(i)]; yr_ = [kar(p0_[o] or p1_[o], p1_[o] or p0_[o], gc) if p0_[o] or p1_[o] else None for o in (0, 1)]; ya_ = lerp(p0_[2], p1_[2], gc)          # yaprağın rengi mevsimle birlikte döner
    m = ms(i) if gc < .5 else ms(i+1); G = lerp(.24, 1., (yas**.8)); ol = lerp(.46, 1.40, yas**.9)*lerp(1., 1.62, yz**.7); b.save(); b.tasi(930, 958); b.olc(ol); UC = []; r, r1 = rg(173), rg(174); OF = [[(float(o.normal(0, 24)), float(o.normal(0, 20)), float(o.uniform(11, 21))) for _ in range(3)] for o in [r if f_[4] >= 2 else r1 for f_ in FID]]; jd = -1; w0_ = np.linspace(1, .66, 12)
    for (p0, mm, p1, w, d, t0), of in zip(FID, OF):
        v = ln(G, t0*1.1, t0*1.1+.22); jd += d >= 2
        if v <= 0: continue
        sw = 2.6*d*math.sin(t*1.3+d); Q = ornek([(p0[0]+sw*.7, p0[1]), (mm[0]+sw*.85, mm[1]), (p1[0]+sw, p1[1])], 12); L_ = max(.3, min(11., 12*v-1)); n = min(10, int(L_)); f_ = max(.02, L_-n); u_ = Q[n]+(Q[n+1]-Q[n])*f_; b.hat(serit(np.vstack([Q[:n+1], u_]), np.append(w0_[:n+1], w0_[n])*w*lerp(.5, 1., yas)), rgb('4a3a30')); bu = sm(v, 0, .35)*(1. if d >= 2 else 1-sm(yas, .18, .34)); (UC.append((*u_, jd, of, bu)) if bu > .02 else None)      # dal adım adım değil, sürekli uzar; yaprak ucunda açılır
    for x, y, j, of, bu in UC:
        for z, (dx, dy, s) in enumerate(of):
            c1, c2, al = *yr_, ya_
            if yz > 0 and i < N: pass
            if t >= E2 and yz <= 0 or (yz > 0 and m == 0): g = 1. if yz > 0 else yay_(ln(cz, .5*(j % 11)/11, .5*(j % 11)/11+.35), 1.1); ([b.boya(daire(x+dx+s*.6*math.cos(o*1.257+j), y+dy+s*.6*math.sin(o*1.257+j), s*.55*g), [rgb('e9a9a4'), rgb('f0c0b8'), rgb('dd8f8e')][(j+z) % 3]) for o in range(5)], b.boya(daire(x+dx, y+dy, s*.24*g), rgb('a84a48'))) if g > .03 else None
            elif c1: b.boya(daire(x+dx*bu, y+dy*bu, s*bu*lerp(.6, 1., yas), s*bu*.7), c1 if (j+z) % 2 else c2, al*(1-sm(t, E2-.7, E2-.1) if yz <= 0 else 1.))
    b.restore()
    if ms(i) == 3 or (gc > 0 and ms(i+1) == 3): al = (1-gc) if ms(i) == 3 else gc; r2 = rg(9); [b.boya(daire((x+30*math.sin(t+x)) % 1960-20, (z+110*t) % 1120-20, float(w)), rgb('f4f2ea'), al) for x, z, w in zip(r2.uniform(0, 1960, 90), r2.uniform(0, 1120, 90), r2.uniform(2.5, 6, 90))]
    if son > 0: r3 = rg(12); [(b.save(), b.tasi((float(x)+120*((t-E2)*.3+float(p))+40*math.sin(t*1.2+x)) % 1900, 260+(float(y)+90*(t-E2)) % 760), b.don(t*1.5+x), b.boya(egri([(-9, 0), (0, -6), (10, 0), (0, 6)]), rgb('e9a9a4'), sm(t, E2+1., E2+2.4)*(1-sm(yz, 0, .1))), b.restore()) for x, y, p in zip(r3.uniform(300, 1500, 34), r3.uniform(0, 760, 34), r3.random(34))]
    va = 1.
    if va > 0:
        b.kat(va); ot = sm(t, dk-.5, dk+.7); ks = ('annei', 1.) if yas < .52 else ('anney', 1.), ('anney', sm(yas, .38, .52) if yas < .52 else 0.); sc = lerp(.66, .56, yas); ey = sal(t, a-.5, dk-.2)
        if ot < .64: b.kat(1-sm(ot, .34, .64)); kisi(b, 700, 600+nef(t)*.5, .70, 1, 'annei', dict(bak=(.6, .9), huz=.8, gul=-.3, goz=.75*goz_kirp(t, 3)), egil=1.3+.5*ey, alt='bagdas', sag=dict(b=(250, 420+20*ey), a=.5, p='uzat'), sol=dict(b=(270, 440+20*ey), a=.5, p='uzat')); b.restore()
        if ot > .36:
            b.kat(sm(ot, .36, .70))
            for kk_, ga_ in ks:
                if ga_ > 0: b.kat(ga_) if ga_ < 1 else None; kisi(b, 500, lerp(498, 556, yas)+nef(t)*.5, sc, 1, kk_, dict(bak=(.9, lerp(.3, -.25, yas)), huz=.7, gul=lerp(-.3, .05, yas), goz=lerp(.95, .7, yas)*goz_kirp(t, 3, 4.4)), egil=lerp(.3, 1.6, yas), alt='bagdas', sag=dict(b=(70, 470), a=.2, p='dur')); b.restore() if ga_ < 1 else None
            b.restore()
        b.restore()
    if ak_ > 0: b.yika(tum(), rgb('3a3a66'), .55*ak_); isik_(b, 420, 560, 700, rgb('ffc98a'), .16*ak_)
    b.restore(); return b, dict(isik=900, doy=lerp(.16, .60, max(son, sm(yz, 0, .05))))
# ---- H06: öbür oğluna yazdığı ağıt; sonra yaprak yaprak aranan, bulunmayan
def _defter(b):
    _rahley(b); b.yika(dik(200, 70, 1724, 1032), MUREKKEP, .5, 34); k = dik(206, 60, 1714, 1010, 10); b.boya(k, rgb('5a3a34')); b.kontur(k, 6, en=90)
YP0, YP1, YPY, YPB = 250, 956, 96, 972
def _yaprak(b, i, t, ters=False):
    """Bir sayfa, 706x876: 0 ağıt · 1-5 başka şiirler · 6 boş."""
    w, h = YP1-YP0, YPB-YPY; b.boya(dik(0, 0, w, h), rgb('ece0c6'), ton=(0, 0, w, 0, rgb('f6ecd4')) if not ters else (w, 0, 0, 0, rgb('f6ecd4'))); b.altin(skia.Op(dik(34, 34, w-34, h-34), dik(40, 40, w-40, h-40), skia.kDifference_PathOp), .8, 2.4)
    if i >= 6: return
    y0 = 96
    if i == 0 and not ters: b.save(); b.tasi(-140, 0); b.tasi(0, -10); b.olc(.80); b.tasi(40, 0); minyat(b, 322, 130, 800, 560, lambda q: (_bahcem(q), q.yika(daire(700, 622, 130, 18), SEPYA, .5, 8), kisi(q, 650, 376, .40, -1, 'baba', dict(bak=(.45, .95), gul=-.45, huz=.9, goz=.6), egil=.9, sag=dict(b=(150, 486), a=.1, p='ver'), sol=dict(b=(190, 470), a=-.1, p='ver'), alt='bagdas'))); b.restore(); y0 = 520
    n = int((h-90-y0)/66)
    for j in range(n): [yaziz(b, x0, x1, y0+66*j, 18, 700+97*i+7*j+k+(50 if ters else 0), 1., MUREKKEP, .85) for k, (x0, x1) in enumerate(((w/2+22, w-70), (70, w/2-22)))]
def bos(t, S):
    a, ar, bl, e = s0('H06')-.8, kel('H06', "Mustafa'ya"), kel('H06', 'Bulamadım'), s1('H06'); b = Tuval(S); N = 6; T0, T1 = ar-.1, bl+.25; u = sm(t, bl-.1, bl+2.6); b.save(); kamera(b, lerp(lerp(700, 960, sm(t, ar-1.2, ar+.1)), 704, u), lerp(500, 540, sm(t, ar-1., ar)), lerp(lerp(1.52, 1.04, sm(t, ar-1.2, ar+.1))*(1+.085*(1-ln(t, a, ar+.4))), 1.24, u)); sakla(b, 'defter', _defter, 1.1); w = YP1-YP0
    q = 0. if t < T0 else N*(ln(t, T0, T1)**.92); i = min(N, int(q)); f = q-i if i < N else 0.; f = f*f*(3-2*f); th = math.pi*f
    b.save(); b.tasi(964, YPY); _yaprak(b, 1+(i % 5) if i else 5, t, True); b.yika(dik(0, 0, 46, YPB-YPY), SEPYA, .5, 18); b.restore()                                    # sağ: çevrilmiş yaprakların arkası
    b.save(); b.tasi(YP0, YPY); _yaprak(b, min(6, i+1) if f > 0 else i, t); b.yika(dik(w-46, 0, w, YPB-YPY), SEPYA, .5, 18); b.restore()
    if f > 0:
        c = math.cos(th); b.save(); b.tasi(960, YPY); b.olc(max(.02, abs(c)), 1)
        if c > 0: b.tasi(-w, 0); _yaprak(b, i, t); b.yika(dik(0, 0, w, YPB-YPY), SEPYA, .34*math.sin(th))
        else: b.tasi(4, 0); _yaprak(b, 1+((i+1) % 5), t, True); b.yika(dik(0, 0, w, YPB-YPY), SEPYA, .34*math.sin(th))
        b.restore()
    gx = lerp(-700, 900, ln(t, bl, e+3.5)); b.save(); b.kirp(dik(YP0, YPY, YP1, YPB)); [b.yika(egri([(gx+230*j, -200), (gx+150+230*j, -200), (gx-170+230*j, 1300), (gx-320+230*j, 1300)]), rgb('fff6dc'), .5*sm(t, bl, bl+1.), 16) for j in range(4)]; b.restore(); b.restore(); karart(b, .42, rgb('1c1824'), [(lerp(960, 540, u), 540, 1050, .95)]); return b, dict(isik=600, doy=.10)
k_ = kel
PLAN = [('lokma', s0('H01')-1.2, lokma, dict(sure=1.0, erit=1, x=960, y=540)), ('yahyaz', s0('H02')-1.3, yahyaz, None), ('meded', k_('H02', 'Meded')-.5, meded, None), ('muhur', s0('I05')-1.0, muhur, None), ('muhury', k_('I05', 'Ama')-.12, muhury, None), ('yoldan', s0('I01')-1.3, yoldan, dict(sure=.9, erit=1)), ('kucuk', s0('I02')-1.0, kucuk, None), ('avlu', AV0, avlu, dict(sure=1.1, erit=1)), ('oglum', k_('I03', 'sonunda')-.2, oglum, None), ('bos', s0('H06')-.8, bos, dict(sure=.8, erit=1))]
