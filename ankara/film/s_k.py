"""K: Perde. Bursa önü, tek kesme, şişman dost, türbe; sonra film geri sarılır ve üç örtü kaldırılır."""
from yardim import *
import s_h, s_i, s_j, ulke, importlib
from s_h import kf, kd, donen
from ulke import zemin, kur, TUM_KAM, TUM_L
from s_d import alev, odun
T_ = lambda i, w, **k: kel(i, w, **k)
def T0(): return z_('K01')-1.95
def T_1(): return T0()+2.15                                                               # yakınlaşma biter
def T_kes(): return T_('K02', 'baktı')-.12
def T_3(): return z_('K03')+.62                                                           # fener alevi kareyi doldurur
def T_4(): return z_('K04')-1.7
def T_5(): return z_('K04')+(s_('K04')-z_('K04'))+.45                                     # geri sarma
def _p_gok(b):
    gok(b, 1500, -560, rgb('2a2550'), rgb('a04a4a'), 34, None, 16, tohum=41, ton=.07); [bulut(b, x, y, s, rgb(c), .9, 'bez', tohum=i+410, ic=rgb('c87a68'), en=1.5, h=7) for i, (x, y, s, c) in enumerate(((250, 210, 1.5, '5a3a62'), (980, 130, 1.1, '6a4060'), (1700, 260, 1.4, '7a4458')))]
def _p_yer(b):
    P = [(-1000, 772), (-200, 742), (600, 760), (1400, 736), (2200, 762), (3400, 744)]; q = egri([(P[0][0], 1500, 's'), (*P[0], 's')]+P[1:-1]+[(*P[-1], 's'), (P[-1][0], 1500, 's')]); b.parca(q, rgb('5f5a52'), 'kece', 16, 60, 26); tarla(b, q, P, 121, rgb('6a5f50'), rgb('4a5a4a'), 15, 200, .8, .3); yolcuk(b, [(-900, 960), (300, 930), (900, 900), (1700, 930), (3300, 960)], (80, 100), rgb('9a8468'), 24)
KRM = rgb('74777d')
def krm_er(b, x, y, s, yon, i, t, **k):
    r = _r(831, i); yk = dict(sakal=[rgb('2a1c18'), rgb('5a3a24'), rgb('7f7468'), rgb('4a2c1c')][i % 4], sakalt=['kisa', 'catal', 'yok', 'top'][i % 4], sboy=.4+.3*r.random(), biyik=.9+.4*r.random(), ten=[rgb('c08a5c'), rgb('d6a274'), rgb('b57c52')][i % 3], en=.92+.22*r.random(), burun=.8+.5*r.random(), tohum=170+i, **k.pop('ifade', {})); adam(b, x, y, s, yon, (KRM, rgb('6a4a34'), rgb('4a5a5a'), rgb('7a6a3a'))[i % 4], kusak=KIREM, yuzk=yk, baslik=lambda c: kalpak(c, (KRM, rgb('6a4a34'), rgb('4a5a5a'), rgb('7a6a3a'))[i % 4]), tohum=170+i, t=t, **k)
def tx(t): return kd(t, (T_1()-.6, -760), (T_('K01', 'kapıdaydı')+.1, 560), (T_('K01', 'dediler')-.2, 860), (T_('K01', 'dediler')+.3, 880))
def k1(b, t, yak=True):
    a, kp, mu, dd, in_, gi, yu = z_('K01'), T_('K01', 'kapıdaydı'), T_('K01', 'Musa'), s_('K01'), T_('K02', 'inanmadı'), T_('K02', 'Gidip'), T_('K02', 'yüzüne')
    cx, cy, cz = kf(t, (T_1(), (960, 540, 1.)), (kp, (900, 580, 1.14)), (dd, (1010, 610, 1.26)), (gi, (1060, 640, 1.42)), (yu, (950, 660, 1.95)), (yu+.6, (940, 650, 2.2))) if yak else (960, 540, 1.)
    bas(b, 'pgok', _p_gok, 1.); b.save(); kamera(b, cx, cy, cz); b.save(); b.tasi(1180, 700); bolge(b, 'bursag', lambda c: s_h.bursa(c, .8), -920, -790, 720, 80, 1.); b.restore(); bolge(b, 'pyer', _p_yer, -1000, 700, 3400, 1300, .7)
    for i, (x, y, s) in enumerate(((90, 800, .55), (420, 786, .42), (1640, 800, .5), (1860, 830, .62))): cadir(b, x, y, s, (KRM, rgb('6a4a34'))[i % 2], .8, i)
    for i, (x, y, s) in enumerate(((250, 850, .55), (640, 812, .38), (1500, 826, .45), (1780, 900, .7), (-80, 900, .7))): odun(b, x, y, s, i); alev(b, x, y-16*s, s, t, i)
    don = sm(t, mu-.3, mu+.4)
    for i, (x, y, s, yo) in enumerate(((150, 905, .50, 1), (360, 890, .46, 1), (1400, 890, .47, -1), (1590, 915, .52, -1))): krm_er(b, x, y, s, yo, i, t, ifade=dict(bak=(.8, 0), kas=.5*don))
    x = tx(t); yr = min(1., abs(tx(t+.05)-tx(t-.05))*10/200.); ac = sm(t, yu-.25, yu+.25); tahtirevan(b, x, 1000, .80, 1, t*4.4, yr, t, .75, rgb('3a4a3c'), uc=MUS, perde=.35, kalkik=.45*ac)
    kx = kf(t, (dd+.1, 1440), (gi-.1, 1440), (yu-.15, 1010), (9e9, 1010)); ky = math.sin(math.pi*ln(t, gi-.1, yu-.15)); fe = sm(t, gi+.1, yu-.1); boydan(b, 'karaman', kx, 1040, .88, -1, ifade=dict(bak=(.85, .1), kas=.5*sm(t, mu, mu+.3), cat=.6*sm(t, dd+.6, in_+.2), agiz=0), t=t, faz=t*8, yur=ky, kol2=((56, 44), (lerp(88, 78, fe), lerp(96, -26, fe))), on=lambda c: (fener(c, lerp(150, 142, fe), lerp(-236, -372, fe), 1.0)))
    b.isik(daire(kx-118, lerp(850, 730, fe), 240), (255, 160, 70), .22, 80)
    for i, (x_, s) in enumerate(((40, .80), (1880, .84))): krm_er(b, x_, 1130, s, 1 if x_ < 900 else -1, i+6, t, ifade=dict(bak=(.8, 0), kas=.4*don))
    b.restore()
PERDE_L = isik_((-.45, -.66, .60), (.86, .74, .80), (.24, .22, .36), (.14, .07, .07), [], (1500, 480, 1300, ((255, 170, 120), (170, 80, 90), (50, 36, 80)), (0, .4, 1), .55), 1.08, ruz=.5, parla=.7)
def kesme_goz(T):
    """Bey yüzü okur: bakış satır satır gezer, sonunda kalkar."""
    a, e, s_ = ykel('K03', 'O yüz'), ykel('K03', 'kazanmış'), ykel('K03', 'sıra'); return kf(T, (a-.3, (.75, .95)), (a, (.35, .90)), (a+.45, (.90, .92)), (a+.62, (.35, .96)), (a+1.05, (.90, .98)), (a+1.22, (.45, 1.)), (e+.05, (.85, 1.)), (e+.4, (.70, .10)), (s_-.1, (.70, .10)), (s_+.12, (-.85, .05)), (s_+.55, (-.85, .05)), (s_+.75, (.75, .0)), (9e9, (.75, .0)))
def kesme(b, t):
    """Tek kesme: örtülü tabut ve feneri tutan yüz. Yüzü açılmaz."""
    q = t-T_kes(); T = YT[0]; yk = sm(T, ykel('K03', 'Tanıdı')-.1, ykel('K03', 'kazanmış')+.25) if T else 0.; b.save(); (b.tasi(960, 540), b.olc(1+1.05*yk), b.tasi(-lerp(960, 1300, yk), -lerp(540, 420, yk))) if yk > 0 else None; b.parca(tum(), rgb('2a2230'), 'kadife', 0, 1, 0); [b.kivrim([(x, -40), (x+20*math.sin(i), 500), (x-10, 1100)], 90, 26) for i, x in enumerate(range(-20, 2000, 170))]; b.kordon(egri([(-60, 46), (960, 84), (1980, 46)], False), ALTIN, 12, h=6); tr = 1.6*math.sin(t*23)*(q > .35)
    z = 1+.035*q; b.save(); b.tasi(960, 560); b.olc(z); b.tasi(-960, -560)
    b.save(); b.tasi(1400, 372); b.olc(-1, 1); K = KIM['karaman']; bust(b, 0, 0, 1.12, 1, K['kaf'], None, None, cap=kar(K['kaf'], FIL, .5), kusak=K['kusak'], uz=700, tohum=24); yuz(b, 0, 0, 1.12, a=.05, **dict(K['y'], goz=lerp(1.0, 1.42, sm(q, .1, .45)), bak=(.75, .95) if not yk else kesme_goz(T), kas=.9*sm(q, .1, .5), cat=-.4*sm(q, .2, .6), agiz=.26*sm(q, .3, .7)*(1-sm(T or 0, ykel('K03', 'Tanıdı'), ykel('K03', 'Tanıdı')+.4)*(yk > 0)))); b.save(); b.olc(1.12); K['bas'](b); b.restore(); b.restore()
    # tabut: içinde sarı kaftan, ucunda sarık; bey örtünün ucunu kaldırmış, yüz örtünün ardında kalır
    kl = sm(q, -.25, .55); ox, oy = 806+tr, 640-70*kl+tr*.6
    b.parca(yol([(-120, 742), (1210, 706), (1300, 770), (1300, 900), (-120, 930)], True), rgb('8a5f3e'), 'iplik', 40, 20, 12, aci=-.02); b.boya(yol([(-120, 776), (1190, 742), (1262, 790), (1262, 900), (-120, 930)], True), (24, 12, 14), .78, 10)
    b.parca(egri([(884, 752), (1060, 744), (1236, 770), (1240, 860), (1050, 880), (880, 872)]), rgb('7a2a30'), 'kadife', 62, 40, 24)                    # baş yastığı
    b.save(); b.tasi(1010, 802); q_ = dict(KIM['musa']['sar']); en, by = q_.pop('en'), q_.pop('boy'); sarik(b, 0, 0, en*.80, by*.92, a=1.50, tohum=4, **q_); b.restore()
    kf_ = egri([(-140, 742, 's'), (120, 716), (330, 706), (520, 700), (690, 716), (780, 770), (800, 850), (780, 930, 's'), (-140, 960, 's')]); b.parca(kf_, MUS, 'kadife', 92, 60, 40, ton=(0, 700, 0, 930, kar(MUS, (60, 24, 20), .42))); [b.kivrim(P, w_, 14, kf_) for P, w_ in (([(700, 730), (600, 790), (440, 800)], 36), ([(560, 706), (470, 760), (400, 770)], 30), ([(200, 720), (120, 790), (-60, 800)], 40), ([(230, 860), (90, 880), (-80, 868)], 34))]
    b.kordon(egri([(778, 800), (560, 772), (380, 778), (200, 766), (-140, 780)], False), ALTIN, 9, h=8); [b.parca(daire(700-92*i, 792-10*math.sin(i*1.3)-6*(i > 0), 10), ALTIN, 'sirma', 104, 9, 9) for i in range(4)]
    g = serit(ornek([(690, 880), (500, 846), (300, 862), (180, 880)], 30), np.linspace(120, 96, 30)); b.parca(g, kar(MUS, FIL, .07), 'kadife', 104, 40, 24); [b.kivrim(P, 18, 10, g) for P in ([(560, 810), (530, 860), (540, 900)], [(440, 810), (420, 860), (430, 900)])]; b.kordon(yol([(180, 832), (176, 926)]), ALTIN, 11)
    ks = egri([(286, 700, 's'), (352, 698, 's'), (372, 790), (360, 940, 's'), (282, 940, 's'), (300, 790)]); b.parca(ks, KIM['musa']['kusak'], 'atlas', 112, 18, 12); [b.kivrim([(x, 700), (x+20, 790), (x+4, 930)], 8, 7, ks) for x in (304, 328)]
    b.parca(yol([(-120, 900), (1330, 858), (1420, 1240), (-120, 1240)], True), rgb('6a4630'), 'iplik', 120, 26, 14, aci=-.03); b.parca(yol([(-120, 884), (1334, 842), (1342, 884), (-120, 928)], True), rgb('9a6d48'), 'iplik', 130, 16, 10, aci=-.03); [b.parca(daire(x, 1000-.03*x, 15), rgb('3a2a28'), 'sirma', 130, 12, 9) for x in (140, 1240)]
    ot = egri([(ox-14, oy-8, 's'), (ox-70, oy+90), (ox-150, 800), (ox-196, 960), (ox-150, 984), (ox-86, 962), (ox-20, 990), (ox+50, 958), (ox+116, 984), (ox+176, 950), (ox+128, 800), (ox+66, oy+90), (ox+16, oy-8, 's')]); b.parca(ot, rgb('e2d3b4'), 'keten', 140, 40, 26, dokuH=.5); [b.kivrim([(ox+k*6, oy+16), (ox+k*52, lerp(oy, 960, .55)), (ox+k*112, 966)], 26, 15, ot) for k in (-1.1, -.55, 0, .5, 1.05)]; b.dikis(egri([(ox-182, 938), (ox-90, 936), (ox-20, 962), (ox+50, 932), (ox+162, 926)], False), KIREM, 15, 10, 6)
    kol(b, [(1420, 700), (1130, 690), (ox+34, oy+4)], 140, 84, kar(K['kaf'], SIYAH, .10), h=150, ten=K['y']['ten'], els=2.7)
    fx, fy = 1060+tr, 330+tr*.6; kol(b, [(1640, 690), (1400, 720), (fx+34, fy-6)], 150, 92, K['kaf'], h=130, ten=K['y']['ten'], els=3.0); fener(b, fx, fy+30, 2.5); b.restore(); b.restore()
def kes_isik(t): q = t-T_kes(); f = 1+.08*math.sin(t*19)*math.sin(t*7); return isik_((-.30, -.62, .66), (.40, .34, .36), (.15, .13, .20), (.03, .02, .03), [(1030, 440, 300, 900, (1.15*f, .74*f, .34*f))], None, 1.10, ruz=.12, parla=.8)
# ---- K03: kaçış
def yolx(t): return 560*(t-T_3())
def dur(t): return sm(t, T_('K03', 'ölüsünden')-.35, T_('K03', 'ölüsünden')+.05)
def fx_(t):
    td = T_('K03', 'ölüsünden')-.35; return min(yolx(t), yolx(td)+560*.2*sm(t, td, td+.4))
def _g_gok(b):
    gok(b, 1400, -480, rgb('241f4c'), rgb('5a3560'), 34, None, 16, tohum=42, ton=.07); ay(b, 1500, 210, 74, a=.4, hale=.6); [bulut(b, x, y, s, rgb(c), .85, 'bez', tohum=i+420, ic=rgb('8a6a8c'), en=1.5, h=7) for i, (x, y, s, c) in enumerate(((330, 220, 1.3, '3d2f58'), (980, 150, .9, '46345e')))]
def k3_on(b, t, dy=0.):
    """Şişman dost at üstünde, hoplaya hoplaya."""
def k3(b, t, dy=0.):
    a, at_, kc, sm_, se, ol = z_('K03'), T_('K03', 'ateşe'), T_('K03', 'kaçtı'), T_('K03', 'Şişman'), T_('K03', 'seslendi'), T_('K03', 'ölüsünden'); d = dur(t); X = fx_(t); f = t*10.4; kos = 1-d
    b.save(); b.tasi(0, .18*dy); bas(b, 'ggok2', _g_gok, 1.3, pay=300); yildizlar(b, 70, 14, 560, t=t, sk=(1500, 210, 110)); b.restore(); z = kf(t, (T_3(), 1.0), (sm_-.2, 1.04), (se, 1.24), (ol, 1.36), (ol+.6, 1.75), (9e9, 1.75)); cx, cy = kf(t, (T_3(), (960, 540)), (sm_, (930, 560)), (se, (880, 580)), (ol, (850, 590)), (ol+.6, (800, 560)), (9e9, (800, 560)))
    b.save(); b.tasi(0, dy); kamera(b, cx, cy, z)
    b.save(); b.tasi(620-X*.10, 760); b.olc(.62); bolge(b, 'bursag', lambda c: s_h.bursa(c, .8), -920, -790, 720, 80, 1.); b.restore()
    yan = sm(t, T_3()-.2, at_+.3)
    for i in range(13): u = i/12; ax = 620-X*.10+lerp(-520, 520, u); ay_ = 770+20*math.sin(math.pi*u); alev(b, ax, ay_, (.50+.16*math.sin(i*2.3))*yan, t, i)
    [bulut(b, 620-X*.10-330+190*i+60*((t*.25+i*.3) % 1), 560-240*((t*.25+i*.3) % 1), .5+.6*((t*.25+i*.3) % 1), rgb('4a3a52'), .55*math.sin(math.pi*((t*.25+i*.3) % 1)), tohum=i+430, ic=rgb('7a5a68'), h=20, n=6) for i in range(5)]
    P = 2600; b.save(); b.tasi(-(X*1. % P), 0); [(b.save(), b.tasi(k*P, 0), bolge(b, 'kyer', _k_yer, -40, 430, P+40, 1300, .7), b.restore()) for k in (-1, 0, 1)]; b.restore()
    # Karamanoğlu ve atlıları önde, uzaklaşır
    ileri = 60+520*sm(t, kc-.2, se)+900*sm(t, se, ol)+900*sm(t, ol-.3, ol+1.2)
    if ileri < 1900:
        [krm_atli(b, 1130+ileri*1.05+190*i, 860+18*(i % 2), .64, f+i*1.7, i, t) for i in range(2)]; atli(b, 'karaman', 950+ileri, 930, .82, 1, f, 1., 1., at_=dict(col=YAGIZ, ortu=rgb('3a3d44')), ifade=dict(bak=(-.8, 0), kas=1., goz=1.3, cat=-.4), bin=dict(kol_=((30, 40), (96, 10)), pelerin=rgb('55585e'), ruz=1.2, egil=.10), t=t)
    ho = abs(math.sin(f*.5))*kos; kn = konus(t, T_('K03', 'Osmanoğlu')-.05, s_('K03'), 14); ef = .22+.18*math.sin(t*13); K = KIM['sisman']; sx = lerp(-420, 640, sm(t, kc, sm_+.5)); yz = dict(K['y'], goz=1.05+.15*d, kas=.9, bak=(lerp(.9, 0, sm(t, ol, ol+.3)), lerp(-.1, .05, d)), agiz=kn if kn > 0 else ef*(1-.6*d), cat=-.3)
    b.save(); b.tasi(sx, 1010); at(b, 0, 0, .82, 1, f*lerp(1, .0, d), rgb('b9a48a'), rgb('7a6a58'), yur=.2+.8*kos, kos=.6*kos, t=t, ortu=rgb('7a5a3a'), bas=.30*sm(t, ol, ol+.4)+.1, tohum=6); b.save(); b.tasi(0, -6-46*ho); b.olc(.82); sisman_bin(b, yz, t, ho, d); b.restore(); b.restore()
    for i in range(6):                                                                    # nefes nefese: ağızdan çıkan küçük buğular
        u = ((t*1.7+i/6) % 1); bulut(b, sx+130+130*u, 596-46*ho*.8-50*u, .07+.16*u, rgb('e8e2ea'), .55*math.sin(math.pi*u)*(1-.5*d), tohum=i+440, h=150, n=4) if i % 2 == 0 else None
    b.restore()
def _k_yer(b):
    P = [(0, 780), (520, 752), (1100, 776), (1700, 750), (2200, 772), (2600, 780)]; q = egri([(0, 1500, 's'), (*P[0], 's')]+P[1:-1]+[(*P[-1], 's'), (2600, 1500, 's')]); b.parca(q, rgb('4a4658'), 'kece', 16, 60, 26); tarla(b, q, P, 122, rgb('524a58'), rgb('3a4a50'), 13, 200, .8, .3); yolcuk(b, [(0, 960), (900, 930), (1700, 950), (2600, 960)], (90, 90), rgb('7a6a72'), 24); [selvi(b, x, y, s) for x, y, s in ((340, 800, .8), (440, 806, .6), (1360, 790, .7), (2120, 806, .9), (2010, 800, .6))]
def selvi(b, x, y, s, col=rgb('24403e')): b.parca(egri([(x-26*s, y, 's'), (x-44*s, y-150*s), (x, y-330*s, 's'), (x+44*s, y-150*s), (x+26*s, y, 's')]), col, 'kadife', 30, 24, 16)
def krm_atli(b, x, y, s, faz, i, t):
    b.save(); b.tasi(x, y); b.olc(s); at(b, 0, 0, 1, 1, faz, col=[DORU, KIR][i % 2], yur=1., kos=1., t=t, ortu=rgb('3a3d44'), tohum=i+13); b.tasi(0, -14*abs(math.sin(faz))); binici(b, dict(sakal=rgb('3a241a'), sakalt='kisa', sboy=.5, ten=rgb('c08a5c'), en=1., burun=1., tohum=190+i, bak=(-.6, 0), kas=.8, goz=1.2), lambda c_: kalpak(c_, KRM), kaf=(rgb('6a4a34'), KRM)[i % 2], kusak=KIREM, faz=faz, t=t, kol_=((26, 60), (90, 60))); b.restore()
def sisman_bin(b, yz, t, ho, d):
    """Koca göbek at sırtında; (0,0) atın yeri, birim atın ölçeği."""
    K = KIM['sisman']; kf_ = K['kaf']; g = 10*math.sin(t*10.4*.5*2)*(1-d); b.save(); b.tasi(-6, -300)
    b.parca(egri([(40, 60), (96, 130), (86, 220), (60, 250), (24, 230), (30, 140), (-10, 90)]), kar(kf_, SIYAH, .2), 'kadife', 60, 20, 14); b.parca(egri([(50, 226), (100, 236), (112, 258), (40, 262)]), KAHVE, 'kadife', 64, 10, 8)
    kol(b, [(-96, -128), (-170, -30), (-60, 20)], 78, 50, kf_, h=56, ten=K['y']['ten'], els=1.6)
    G = egri([(-70, -190), (-150, -130), (-196, -10+g*.3), (-176, 84+g*.5), (-60, 128+g*.6), (90, 122+g), (188, 66+g), (206, -30+g), (150, -132), (72, -190), (0, -204)]); b.parca(G, kf_, 'kadife', 66, 110, 52); b.kordon(egri([(4, -196), (60, -90), (72, 20+g), (30, 122+g)], False), ALTIN, 6); [b.parca(daire(lerp(24, 70, k/4), -150+66*k+g*k/4, 9), ALTIN, 'sirma', 84, 8, 8) for k in range(5)]; ks = egri([(-190, 22+g*.4), (0, 66+g*.6), (200, 14+g), (196, 62+g), (0, 116+g*.7), (-184, 70+g*.4)]); b.parca(ks, K['kusak'], 'atlas', 78, 16, 12)
    el = (lerp(150, 214, .5+.5*math.sin(t*7)*(1-d)), lerp(-60, -150, 1-d*.4)); kol(b, [(110, -130), (190, -60), el], 78, 50, kf_, h=92, ten=K['y']['ten'], els=1.7)
    b.tasi(20, -262); yuz(b, 0, 0, 1.0, a=.05*math.sin(t*5)*(1-d), **yz); K['bas'](b); b.restore()
KACIS_L = isik_((.40, -.68, .56), (.66, .66, .92), (.22, .22, .38), (.08, .06, .12), [(560, 700, 500, 1000, (.42, .20, .08))], (1500, 210, 1300, ((210, 200, 235), (130, 110, 180), (44, 36, 90)), (0, .32, 1), .6), 1.16, ruz=.7, parla=.7)
# ---- K04: türbe
def _t_yer(b): P = [(-80, 830), (500, 806), (1200, 800), (2000, 826)]; q = tepe(b, P, rgb('4a4658'), h=16, kabH=24); tarla(b, q, P, 123, rgb('524a58'), rgb('3a4a50'), 9, 200, .8, .3); yolcuk(b, [(-60, 990), (500, 960), (900, 900), (1240, 846)], (120, 70), rgb('7a6a72'), 24)
def turbe(b, x, y, s=1., gece=1., ac=1., ic=None, icisik=0.):
    """Kubbeli türbe; kapısı açık, içi karanlık. (x,y) eşiğin ortası."""
    G = lambda c: kar(c, rgb('2a2850'), .45*gece); T = G(rgb('d8c6a2')); b.save(); b.tasi(x, y); b.olc(s)
    b.parca(dik(-330, -430, 330, 20, 4), T, 'keten', 24, 24, 12, dokuH=.45); [b.dikis(yol([(-326, yy), (326, yy)]), kar(T, SIYAH, .3), 26, 10, 3, faz=yy) for yy in (-370, -310, -250, -190, -130, -70, -10)]; [b.parca(p, T, 'keten', 30, 7, 6, dokuH=.4) for p in s_a._dis(b, -340, 340, -430, 26, 28)]
    b.parca(egri([(-250, -440, 's'), (-240, -500), (240, -500), (250, -440, 's')]), T, 'keten', 28, 14, 9, dokuH=.4); k = egri([(-236, -494, 's'), (-226, -610), (-140, -720), (0, -770), (140, -720), (226, -610), (236, -494, 's')]); b.parca(k, G(rgb('6f8a98')), 'kadife', 34, 110, 60); [b.dikis(egri([(z*236, -498), (z*170, -650), (0, -766)], False), G(rgb('dfe8ea')), 12, 10, 3) for z in (-1, -.55, 0, .55, 1)]; b.kordon(yol([(0, -770), (0, -836)]), ALTIN, 9); b.parca(daire(0, -800, 12), ALTIN, 'sirma', 44, 9, 9)
    K = lambda d: egri([(-108-d, 20, 's'), (-108-d, -190), (-70-d*.7, -276-d*.4), (0, -316-d), (70+d*.7, -276-d*.4), (108+d, -190), (108+d, 20, 's')]); b.parca(K(34), G(rgb('b9a27a')), 'keten', 38, 16, 11, dokuH=.4); b.kordon(K(22), ALTIN if gece < .5 else G(ALTIN), 7); b.save(); b.kirp(K(0)); b.parca(K(4), rgb('120e1c'), 'bez', 30, 8, -4, kal=.3)
    if ic: ic(b)
    b.restore(); b.kordon(K(0), G(rgb('8f7a58')), 9)
    for z in (-1, 1): w = lerp(100, 34, ac); p = yol([(z*108, 20), (z*108, -196), (z*(108-z*0)+z*w*.0+z*w, -186-10*(1-ac)), (z*(108+w), 34)], True); b.parca(p, G(rgb('6a4426')), 'iplik', 44, 12, 9, aci=1.57)
    b.restore()
def sanduka(b, x, y, w, h, col, ort=None, u=0, hb=40, a=1., sar=True):
    """Örtülü sanduka, önden: üçgen kapaklı, başında sarık."""
    b.kat(a) if a < 1 else None; g = egri([(x-w/2, y, 's'), (x-w/2, y-h*.55), (x-w*.36, y-h*.86), (x, y-h, 's'), (x+w*.36, y-h*.86), (x+w/2, y-h*.55), (x+w/2, y, 's')]); b.parca(g, col, 'kadife', hb, w*.3, w*.14); b.kordon(egri([(x-w/2, y-h*.5), (x, y-h*.62), (x+w/2, y-h*.5)], False), ort or ALTIN, max(3, w*.035)); b.kordon(egri([(x-w/2, y-6), (x, y-h*.06), (x+w/2, y-6)], False), ort or ALTIN, max(3, w*.04))
    if sar: b.parca(serit(ornek([(x, y-h), (x, y-h*1.16)], 4), w*.11), kar(KAHVE, FIL, .20), 'iplik', hb+4, 3, 3); sarik(b, x, y-h*1.20, w*.31, w*.22, col=rgb('e6dcc4'), tepe=rgb('8f8a7c'), tepeh=w*.09, n=4, tohum=9)
    b.restore() if a < 1 else None
def k4(b, t, dy=0.):
    T = T_4(); b.save(); b.tasi(0, .18*dy); bas(b, 'ggok2', _g_gok, 1.3, pay=300); yildizlar(b, 70, 14, 560, t=t, sk=(1500, 210, 110)); b.restore(); cx, cy, cz = kf(t, (z_('K04')-.2, (960, 540, 1.)), (s_('K04')+.9, (1150, 660, 1.5))); b.save(); b.tasi(0, dy); kamera(b, cx, cy, cz); bas(b, 'tyer', _t_yer, 1.2, pay=60)
    def ic(c): sanduka(c, 0, -4, 176, 128, rgb('5f5a4a'), rgb('a8965e'), hb=34)
    turbe(b, 1240, 850, .92, 1., 1., ic); b.isik(daire(1240, 800, 90), (255, 190, 120), .30, 46); [selvi(b, x, y, s) for x, y, s in ((820, 850, .9), (1690, 860, 1.05), (1820, 880, .8))]
    tahtirevan(b, 470, 1010, .74, 1, .4, 0, t, .7, rgb('3a4a3c'), uc=MUS, perde=.2); b.restore()
TURBE_L = isik_((.44, -.66, .56), (.56, .60, .92), (.19, .21, .36), (.07, .06, .11), [(1240, 700, 160, 520, (.34, .20, .10))], (1500, 210, 1300, ((210, 200, 235), (120, 110, 180), (40, 36, 90)), (0, .32, 1), .6), 1.16, ruz=.4, parla=.7)
# ---- K05: film bir şerittir; geri sarılır
_KRE = {}
def film_kare(mod, t, S):
    """Eski saatle başka bölümün bitmiş karesi (ışıklı)."""
    k = (mod, round(t*60), round(S, 4))
    if k not in _KRE:
        if len(_KRE) > 6: _KRE.pop(next(iter(_KRE)))
        import film; _KRE[k] = np.asarray(film.eski_kare(round(t*60)/60., S))
    return _KRE[k]
SER = [(None, T_5(), 0.), ('j', 408.9, 5.), ('i', 351.0, 6.), ('h', 295.6, 5.), ('g', None, 5.), ('e', None, 5.), ('d', None, 5.), ('c', None, 5.), ('b', None, 0.)]
def _ser():
    """Şeritteki resimler: (bölüm, başlangıç anı, geri akış hızı)."""
    return [(T_5()-.08, 0.), (z_('J03')-3.6, 4.), (s_i.T_or()+3.3, 5.), (s_h.T_or()+1.1, 4.), (z_('E07')+6., 5.), (z_('D02')+3., 5.), (z_('C03')+3., 5.), (z_('B05')+3., 5.), (T_b2(), 0.)]
def T_b2(): return kel('B02', 'Sabahtan')+.35                                             # ip dolu: düğümler daha çözülmemiş
ARA = 70                                                                                  # iki resim arasındaki keten pay
def ser_x(t):
    """Şeridin yeri: resim sayısı cinsinden."""
    n = len(_ser())-1; u = ln(t, T_5(), z_('K05')+.35); return n*(sm(u, 0, 1)*.55+.45*u) if u < 1 else float(n)
def dikis_ara(im, S, x0):
    """Resimler arası: teyelli keten şerit."""
def ket(S, w, h):
    k = ('ket', round(S, 4), w, h)
    if k not in _KRE: b = Bez(S, w/S, h/S); b.parca(dik(-20, -20, w/S+20, h/S+20, 0), CIG, 'keten', 0, 1, 0, dokuH=.7); b.dikis(yol([(9, -10), (9, h/S+10)]), KIZIL, 24, 18, 5); b.dikis(yol([(w/S-9, -10), (w/S-9, h/S+10)]), KIZIL, 24, 18, 5); _KRE[k] = np.asarray(isikla(b, dict(CIG_L, ruz=0.), 0., S))
    return _KRE[k]
def seritli(t, S):
    """Işıklı kareleri yan yana dikilmiş gösterir."""
    X = ser_x(t); v = (ser_x(t+1/60)-ser_x(t-1/60))*30; w, h = int(round(W*S)), int(round(H*S)); g = int(round(ARA*S)); P = w+g; x0 = X*P; o = np.zeros((h, w, 3), np.float32); L = _ser()
    for i in range(int(X), min(len(L), int(X)+2)):
        a = int(round(i*P-x0)); q = L[i]; tt = q[0]-q[1]*max(0., t-T_5()-.12*i)
        if -w < a < w: im = film_kare(i, tt, S); l, r = max(0, a), min(w, a+w); o[:, l:r] = im[:, l-a:r-a]
        a2 = a+w
        if -g < a2 < w: k = ket(S, g, h); l, r = max(0, a2), min(w, a2+g); o[:, l:r] = k[:, l-a2:r-a2]
    bl = int(abs(v)*P/60*.55)
    if bl > 2: o = cv2.blur(o, (bl, 1), borderType=cv2.BORDER_REFLECT)
    return np.clip(o, 0, 255).astype(np.uint8)
def tb2(t): a = T_('K05', 'kelimeyi'); return lerp(T_b2(), kel('B02', 'öldürdüler', True)+.75, sm(t, a-.4, T_('K05', 'Öldürdüler')+.75))      # aynı sahne, bu kez kelimenin üstünde biter
def k5(b, t):
    """B02'nin ipi: düğümler çözülür, ip gevşer. (Söylenen kelimenin örtüsüz hâli.)"""
    import s_b; s_b.b2(b, tb2(t))
# ---- K06: üç resim masada; örtüler kalkar
def T_6(): return s_('K05')+.35
def _resim(k, S):
    """k: 0 deniz, 1 sofra, 2 sabah; durmuş resim (beş dizi)."""
    q = ('R', k, round(S, 4))
    if q not in _KRE:
        if k == 0: A, _ = s_h.deniz(z_('H03')+3.2, S) if False else deniz_dur(S)
        elif k == 1: A = s_i.sofra_ust(z_('I06')+5., S, 1., 0., 1, [1., 1.], False)
        else: A = sabah_dur(S)
        _KRE[q] = [np.asarray(p) for p in A]
    return _KRE[q]
def deniz_dur(S):
    t = z_('H03')+2.6; return s_h.deniz(t, S)
def sabah_dur(S):
    k = ulke.J_KAM; A, _ = zemin(S, k, 409.4, 1., 1., (1, 1, 1), cerceve=False); U = Bez(S, saydam=True); U.save(); kur(U, k); s_j.yama_gunes(U, 409.4, 1.); U.restore(); return ustune(A, U)
RENK3 = (ISA, SUL, MUS); KUS3 = (ALTIN, SAFRAN, KIREM)
def koy_resim(A, R, S, x, y, w, h, u=0., kal=14, golge=1., a=1., t=0.):
    """R resmini (x,y,w,h) yerine bir bez parçası gibi koyar; u: sağdan sola kalkışı (0-1)."""
    if u >= 1 or a <= 0: return A
    H0, W0 = A[0].shape[:2]; X, Y = np.meshgrid(np.arange(W0, dtype=np.float32)/S, np.arange(H0, dtype=np.float32)/S); p, q = (X-x)/w, (Y-y)/h; f = 1.02-1.9*sm(u)-.16*(q-.5)*math.sin(math.pi*min(1, u*1.2))+.025*np.sin(q*9+u*7)*sm(u, 0, .10); kn = 6./w*S*0+1.
    ke = lambda v, e: np.clip(v/e+.5, 0, 1); ic = ke(p, 1.4/w)*ke(1-p, 1.4/w)*ke(q, 1.4/h)*ke(1-q, 1.4/h); on = ic*ke(f-p, 1.4/w) if u > 0 else ic; Rh, Rw = R[0].shape[:2]; mx, my = np.clip(p, 0, 1)*(Rw-1), np.clip(q, 0, 1)*(Rh-1); K = 1.7; pb = f+(f-p)*K; bk = (ke(p-(f-(1-f)/K), 1.6/w)*ke(f-p, 1.4/w)*ke(q+.02*(f-p)*5, 1.4/h)*ke(1-q+.02*(f-p)*5, 1.4/h))*(f < 1) if u > 0 else 0*ic; o = []
    hk = np.minimum(np.minimum(p*w, (1-p)*w), np.minimum(q*h, (1-q)*h)); yk = kal*np.clip(hk/12., 0, 1)**.5; fl = np.clip((f-p)*w/90., 0, 1); kv = np.sin(np.pi*np.clip((f-p)*K/np.maximum(1-f, .02), 0, 1)); yb = kal+26+64*np.sqrt(np.clip(fl*(2-fl), 0, 1))*np.minimum(1, (1-f)*6)+10*np.sin(q*8+pb*9)*kv; gl = np.exp(-np.maximum(p-f, 0)*w/70.)*(p > f)*ke(q, .04)*ke(1-q, .04)*sm(u, 0, .05)*(f > -.1); gk = np.exp(-np.maximum(np.maximum(np.maximum(x-X, X-x-w), np.maximum(y-Y, Y-y-h)), 0)/16.)*(1-ic)*golge
    mb, nb = np.clip(pb, 0, 1)*(Rw-1), np.clip(q, 0, 1)*(Rh-1)
    for i in range(5):
        P0 = A[i].astype(np.float32); r1 = cv2.remap(R[i].astype(np.float32), mx, my, cv2.INTER_AREA if Rw > w*S*1.3 else cv2.INTER_LINEAR); al, be = (on*a)[..., None], (bk*a)[..., None]
        if i == 0: P0[..., :3] *= (1-.45*gl-.30*gk)[..., None]
        if i == 1: r1 = r1.copy(); r1[..., 0] = r1[..., 0]*.8+yk/HU
        P1 = P0*(1-al)+r1*al
        if u > 0:
            r2 = cv2.remap(R[i].astype(np.float32), mb.astype(np.float32), nb.astype(np.float32), cv2.INTER_LINEAR)
            if i == 0: g = r2[..., :3].mean(-1, keepdims=True); r2 = r2.copy(); r2[..., :3] = r2[..., :3]*.30+(np.array(CIG[:3], np.float32) if max(CIG[:3]) > 1.5 else np.array(CIG[:3], np.float32)*255)*.62*(.75+.35*g/255)
            if i == 1: r2 = r2.copy(); r2[..., 0] = r2[..., 0]*.15+yb/HU
            P1 = P1*(1-be)+r2*be
        o.append(P1 if i == 1 else np.clip(P1, 0, 255).astype(np.uint8))
    return o
def t_kal(i): return (T_('K06', 'İsa')+.10, T_('K06', 'Süleyman')+.05, T_('K06', "Musa'yı")+.05)[i]
RW, RH = 1500, 844
K10X = [360, 960, 1560]
def t_ad(i): return (z_('K10'), kel('K10', 'Esirler'), kel('K10', 'Babasının'))[i]
def nal_izi(b, x, y, a, s=1., u=1.):
    """Keten üstüne basılmış at izi: küçük, açık ağızlı nal."""
    if u <= 0: return
    b.save(); b.tasi(x, y); b.don(a); b.olc(s*(1.25-.25*u)); b.kat(min(1, u*1.4)); b.kordon(egri([(-9, 14, 's'), (-15, -2), (0, -17), (15, -2), (9, 14, 's')], False), rgb('6b4a30'), 7, h=-3); b.restore(); b.restore()
def izler():
    """İsa'nın yolu: kareden çıkar, geri gelir. (x, y, açı)"""
    P = ornek([(470, 762), (330, 758), (180, 768), (20, 764), (-110, 774), (-170, 812), (-110, 852), (20, 862), (180, 852), (330, 860), (470, 846)], 25); D = np.gradient(P, axis=0); return [(x, y, math.atan2(dy, dx)+math.pi/2) for (x, y), (dx, dy) in zip(P, D)]
def kalanlar(b, t):
    """K10: üç boş kaftanın her birinde kendinden kalan bir şey. İzler, çözülmüş ip, tahtırevan."""
    a, e, m = t_ad(0), t_ad(1), t_ad(2); L = izler(); n = len(L)
    for i, (x, y, r) in enumerate(L): nal_izi(b, x+(9 if i % 2 else -9)*math.cos(r), y+(9 if i % 2 else -9)*math.sin(r), r, 1.15, ln(t, a-.05+1.65*i/n, a+.10+1.65*i/n))
    u = ln(t, e-.10, e+.35)
    if u > 0:
        c = sm(t, kel('K10', 'araya')-.05, kel('K10', 'giren')+.45); y = 800+16*c; w = sm(u); q = [(960-250*w, y+10), (960-120*w, y-10*(1-c)+8*c)]; r = 34*(1-c)
        P = q+[(960+r*.9, y+r*.2), (960+r*.7, y-r*1.1), (960-r*.7, y-r*1.1), (960-r*.9, y+r*.2)]+[(960+120*w, y-10*(1-c)-10*c), (960+250*w, y+14)]; Q = ornek(P, 90); b.ip(yol([tuple(p) for p in Q], False) if False else egri([tuple(p) for p in Q[::3]], False), rgb('c79a5a'), 15, min(1, u*2), 6., .6)
        if c < 1: b.kordon(egri([(938, y-6), (960, y+6), (982, y-8)], False), rgb('a87c42'), 13*(1-c)+.1, h=9)
    if t > m-.2: g = sm(t, m-.15, m+1.7); b.save(); b.kirp(dik(1290, 640, 1990, 1000)); tahtirevan(b, lerp(2130, 1580, g), 905, .34, -1, t*4.6, 1-sm(t, m+1.4, m+1.8), t, .55, rgb('3a4a3c'), uc=MUS, perde=.35); b.restore()
def masa(t, S):
    """Çiğ keten masa: kamera üç resmin önünden geçer; her birinin örtüsü kalkar, altında boş bir kaftan."""
    D = W; kz = sm(t, s_('K06')+.15, z_('K10')-.05); k = kf(t, (t_kal(0)+1.0, 0.), (t_kal(1)-.10, 1.), (t_kal(1)+1.0, 1.), (t_kal(2)-.10, 2.), (9e9, 2.)); b = Bez(S); bas(b, 'cig', cig_bez); 
    for i in range(3):
        dx = (i-k)*D; X_ = lerp(960+dx, K10X[i], kz); on = sm(t, t_ad(i)-.10, t_ad(i)+.40)*(kz > 0)
        if -400 < X_ < W+400: bos_kaftan(b, X_, lerp(520, 432-10*on, kz), lerp(1.12, .84+.035*on, kz), (-.16, .13, -.08)[i]*(1-.5*on)+.010*math.sin(((s_j.YT[0] if hasattr(s_j, "YT") else None) or t)*1.7+i), RENK3[i], KUS3[i], t, h=16+8*on)
        if kz < 1 and abs(dx) < D: q = dik(960+dx-RW/2-16, 540-RH/2-16, 960+dx+RW/2+16, 540+RH/2+16, 6); b.dikis(q, rgb('b39d70'), 22, 18, 4, .8*(1-sm(kz, 0, .35)))
        if kz > 0: adlik(b, ('İsa', 'Süleyman', 'Musa')[i], K10X[i], 150, RENK3[i], sm(t, s_('K06')+.75+.14*i, s_('K06')+1.3+.14*i), 46, 30)
    if kz > 0: kalanlar(b, t)
    A = b.dizi()
    for i in range(3):
        dx = (i-k)*D; u = ln(t, t_kal(i), t_kal(i)+1.15)
        if abs(dx) < D and u < 1: A = koy_resim(A, _resim(i, S), S, 960+dx-RW/2, 540-RH/2, RW, RH, u, golge=1-sm(u, .70, .98), t=t)
    U = Bez(S, saydam=True)
    for i in range(3):                                                                    # sökülen yama ipleri
        u = ln(t, t_kal(i)-.25, t_kal(i)+.75); dx = (i-k)*D; yx, yy = ((960, 834), (960, 560), (1206, 540))[i]
        if 0 < u < 1:
            for j in range((3, 2, 1)[i]): X, Y = 960+dx-RW/2+yx*RW/W+(j-1)*40, 540-RH/2+yy*RH/H; U.ip(egri([(X+j*20, Y-380*u*(1-.35*u)+30*j), (X+34*math.sin(u*9+j), Y-380*u*(1-.35*u)+60+30*j), (X-20+30*math.sin(u*7+j), Y-380*u*(1-.35*u)+120+30*j)], False), KIZIL, 8, min(1, 3*(1-u)), 6., .6)
    return ustune(A, U)
# ---- K07-K08
def T_7(): return z_('K07')-1.05
def t_fil(): return T_('K07', 'fil')-.25
YER4 = [(960+(i-1.5)*462, 668) for i in range(4)]
def _fil_resim(t, S):
    import s_d; tt = min(s_d.t_boru()+1.1, s_d.t_boru()-.35+(t-t_fil())); return film_kare('fil', tt, S)
def yama4(b, i, u, t):
    x, y = YER4[i]
    if u > 0: s_h.yama_say(b, x, y, 3, [ln(u, .0, .45), ln(u, .3, .75), ln(u, .55, 1.)], 250, 112, 11+i, h0=26, ip_=rgb('b3202a'))
UC_ = [(960+(i-1)*622, 540) for i in range(3)]
def k78(t, S):
    """Keten: önce fil anı, sonra dört yama, sonra üç güzel resim; bir dalga hepsini götürür."""
    uc, an, k8, hr, gc = T_('K07', 'Üç'), T_('K07', 'anında'), z_('K08'), T_('K08', 'Baktın'), T_('K08', 'geçtin'); T = T_7(); b = Bez(S); bas(b, 'cig', cig_bez); A = b.dizi(); dol = sm(t, k8-.9, k8+.1); git = ln(t, gc-.05, gc+1.25)
    if git < 1:
        # fil resmi: büyükten küçüğe
        q = sm(t, an-.5, an+.1); R = None
        if t > T and dol < 1:
            im = _fil_resim(t, S); R = [np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]) if A[0].shape[2] == 4 else im]; gir = sm(t, T, T+.75); w = lerp(1500, 430, q); h = w*9/16; x = lerp(960, YER4[0][0], q)+(1-gir)*2000-900*dol; y = lerp(500, 430, q); A = koy_resim(A, isiksiz(im, S), S, x-w/2, y-h/2, w, h, a=1., t=t)
        for i in range(3):
            g = sm(t, uc-.15+.42*i, uc+.30+.42*i)
            if g > 0: xa, ya = YER4[i+1][0], 430; w, h = lerp(430, 590, dol), lerp(430*9/16, 700, dol); x, y = lerp(xa, UC_[i][0], dol), lerp(ya, 470, dol)+60*(1-g); A = koy_resim(A, kirpik(i, S, w/h), S, x-w/2, y-h/2, w, h, a=g, t=t)
        U = Bez(S, saydam=True)
        for i in range(4):
            u = ln(t, an-.05, an+.75) if i == 0 else ln(t, uc+.05+.42*(i-1), uc+.65+.42*(i-1)); U.kat(1-sm(dol, 0, .5)) if dol > 0 else None; yama4(U, i, u, t); U.restore() if dol > 0 else None
        A = ustune(A, U)
        if git > 0:                                                                       # bez bir kez dalgalanır; geçtiği yerde resim kalmaz
            C = b.dizi(); x0 = lerp(-300, 2300, sm(git)); X, Y = np.meshgrid(np.arange(A[0].shape[1], dtype=np.float32)/S, np.arange(A[0].shape[0], dtype=np.float32)/S); d = X-x0+.12*(Y-540)+26*np.sin(Y*.008); m = np.clip(d/60.+.5, 0, 1)[..., None]; A = [np.where(m > .5, p, q_) if i == 1 else (p*m+q_*(1-m)).astype(np.uint8) for i, (p, q_) in enumerate(zip(A, C))]; A = yuk_ekle(A, 60*np.exp(-(d/120.)**2)-22*np.exp(-((d-210)/110.)**2)-22*np.exp(-((d+210)/110.)**2), renk_=.08)
    return A
def isiksiz(im, S):
    """Işıklı bir kareyi düz bez resmi yapar (renk = kare, yükseklik kendi parlaklığından az)."""
    B = Bez(S*.999 if False else S); B.parca(tum(), KEMIK, 'keten', 0, 1, 0, dokuH=.4); A = [p.copy() for p in B.dizi()]; A[0] = A[0].copy(); A[0][..., :3] = np.clip(im[:A[0].shape[0], :A[0].shape[1], :3].astype(np.float32)*.86, 0, 255).astype(np.uint8); return A
def kirpik(i, S, oran):
    """Resmin en güzel yerinden, istenen en/boy oranında kesit."""
    R = _resim(i, S); h, w = R[0].shape[:2]; cw = min(w, int(h*oran)); m = (.60, .50, .64)[i]; x = int(max(0, min(w-cw, m*w-cw/2))); return [p[:, x:x+cw] for p in R]
# ---- K09: iplik seçilir
def makara(b, x, y, s, col, a=0., dolu=1.):
    """Tahta makara, üstünde sarılı iplik. a: yuvarlanma (sarım kayar)."""
    b.save(); b.tasi(x, y); b.olc(s); [b.parca(egri([(-88, q-15, 's'), (0, q-21), (88, q-15, 's'), (88, q+13, 's'), (0, q+20), (-88, q+13, 's')]), rgb('b9824e'), 'iplik', 60, 12, 9) for q in (112, -112)]
    if dolu > .02:
        w = 40+38*dolu; g = egri([(-w, -94, 's'), (-w-7*dolu, 0), (-w, 94, 's'), (0, 101), (w, 94, 's'), (w+7*dolu, 0), (w, -94, 's'), (0, -88)]); b.parca(g, col, 'atlas', 48, w*.8, 26); b.save(); b.kirp(g); [b.kordon(egri([(-w-14, q+9), (0, q+15), (w+14, q-7)], False), (col, kar(col, FIL, .16), kar(col, SIYAH, .12))[j % 3], 10, met=0, h=5) for j, q in enumerate(np.arange(-108+(a*60) % 14, 112, 14.))]; b.restore()
    else: b.parca(dik(-34, -96, 34, 96, 4), rgb('9a6a3c'), 'iplik', 48, 14, 12)
    b.restore()
def makas(b, x, y, s, a, ac=.22):
    b.save(); b.tasi(x, y); b.don(a); b.olc(s)
    for z in (-1, 1): b.save(); b.don(z*ac); b.parca(egri([(-9, 26, 's'), (-12, -30), (0, -290, 's'), (12, -30), (11, 26, 's')]), rgb('cfd4da'), 'sirma', 40+4*z, 7, 6, ol=.7); b.kordon(egri([(0, 24), (z*-10, 60), (z*-52, 96), (z*-66, 150), (z*-34, 184), (z*4, 160), (z*2, 110), (0, 70)]), rgb('8a5a34'), 17, met=.2, h=12); b.restore()
    b.parca(daire(0, 0, 11), ALTIN, 'sirma', 70, 6, 6); b.restore()
def _k9_masa(b):
    """Terzinin masası: kesik kumaşlar, tebeşirle çizilmiş kaftan kalıbı."""
    [b.dikis(P, rgb('f7f0de'), 22, 15, 5, .95, 1.) for P in (egri([(210, 940, 's'), (250, 560), (330, 250), (430, 190, 's'), (520, 236), (610, 190, 's'), (710, 250), (790, 560), (830, 940, 's')], False), egri([(332, 252), (190, 470), (120, 720, 's'), (214, 760, 's'), (290, 560)], False), egri([(708, 252), (850, 470), (920, 720, 's'), (826, 760, 's'), (750, 560)], False))]
def k9(b, t):
    """Terzi masasında üç makara; el kızılı çeker, iğneye geçirir. Son: iğne (1180,300)-(1180,640), kızıl iplik."""
    bas(b, 'cig', cig_bez); a, se, ko = z_('K09'), T_('K09', 'seçtim'), T_('K09', 'Kolay'); su = T_('K09', "Süleyman'ınkini"); isa, mus = T_('K09', 'İsa'), T_('K09', 'Musa')
    al = sm(t, su-.15, se+.05); u0 = sm(t, a-1.55, a-.5); cik = ln(t, ko+.05, ko+1.75); c2 = cik*cik*(3-2*cik)
    if c2 < 1: b.save(); b.kat(1-c2) if c2 > 0 else b.save(); b.tasi(0, 60*(1-u0)); b.kat(u0); bas(b, 'k9masa', _k9_masa); b.restore(); b.restore(); b.restore()
    gx_ = -1300*(1-u0)**1.0-1500*c2; dn_ = (gx_/88.)
    if c2 < 1:
        makas(b, 1560+900*(1-u0)+900*c2, 760, 1.05, .9+.5*c2)
        for i, (c, x, y) in enumerate(((ISA, 250, 470), (SUL, 520, 520), (MUS, 790, 470))):
            kp = math.sin(math.pi*ln(t, (isa, 0, mus)[i]-.12, (isa, 0, mus)[i]+.62)) if i != 1 else math.sin(math.pi*ln(t, su-.1, su+.5)); X = x+gx_*(1+.12*i); b.boya(daire(X, y+178, 130, 22), (60, 40, 20), .30, 14); makara(b, X, y-26*kp, 1.28*(1+.05*kp), c, dn_ if gx_ else .0, 1. if i != 1 else 1-.55*sm(t, su, se+.4))
            if i != 1 or al <= 0: b.ip(egri([(X+88, y+60-26*kp), (X+118, y+120), (X+84, y+190), (X+110, y+250), (X+70, y+300)], False), c, 11, 1., 9., .5)
    # iğne ve el: iğnenin ucu yukarıda (1180, 300); sonda iplik gözünden geçmiştir
    ey, eL = .16, 250; EX_, EY_ = 1180-eL*math.sin(ey), 300+eL*math.cos(ey); g0 = 1-sm(t, a-1.3, a-.3); gd = sm(t, se+.55, ko+.15)
    if al > 0:
        g2 = sm(t, su+.15, se+.45); A_ = [(690, 590), (660, 640), (640, 690), (600, 700), (612, 640), (608, 580)]; B_ = [(EX_, EY_), (1050, 640), (900, 730), (760, 700), (650, 610), (610, 560)]; C_ = [(1180, 300), (1181, 360), (1182, 420), (1182, 500), (1181, 570), (1180, 640)]; P = [(lerp(lerp(p[0], q[0], g2), r_[0], gd), lerp(lerp(p[1], q[1], g2), r_[1], gd)) for p, q, r_ in zip(A_, B_, C_)]; b.ip(egri(P, False), SUL, lerp(15, 9, gd), 1., 12., .5)
    igne(b, 1180+500*g0, 300-700*g0, eL, ey, 11, (236, 230, 214), h=90); hx, hy = kf(t, (a-1.3, (1800, -200)), (a-.3, (1230, 420)), (su-.45, (1230, 420)), (su+.15, (690, 590)), (se+.45, (EX_+30, EY_+6)), (ko+.05, (EX_+30, EY_+6)), (ko+1.2, (2100, 900)), (9e9, (2300, 1000)))
    cig_kol(b, [(hx+1250, hy+1050), (hx+520, hy+350), (hx+40, hy+20)], 176, 112, h=130, els=2.9, a=3.0)
KET_L = CIG_L
# ---- akış
def sahne(t, S):
    T, T1, Tk, T3, T4, T5, T6, T7 = T0(), T_1(), T_kes(), T_3(), T_4(), T_5(), T_6(), T_7(); T9 = T_('K08', 'geçtin')+1.25
    if t < T1:
        u = ln(t, T, T1-.15); z = math.exp(lerp(math.log(.5), math.log(2.), sm(u))); f = (1/z-2)/(.5-2); k = (lerp(1920, 3130, f), lerp(1080, 1020, f), z); A, _ = zemin(S, k, t, 1.); U = Bez(S, saydam=True); U.save(); kur(U, k); ulke.tahtta(U, t); ulke.canli(U, t, k); s_j.yama_gunes(U, t, 1., (1-sm(t, T+.2, T+.6))); U.restore(); A = ustune(A, U); L = harman(TUM_L, PERDE_L, sm(t, T+.5, T1)); v = ln(t, T1-1.0, T1-.05)
        if v > 0: b = Bez(S); k1(b, t); Y0 = lerp(-90, 1190, v*v*(3-2*v)); ke = lambda x: Y0+34*np.sin(x*.0065+t*2.2)+14*np.sin(x*.017-t*3.); m = np.clip(alan(S, lambda X, Y: (ke(X)-Y)/3.+.5), 0, 1)[..., None]; A = [np.where(m > .5, r, p) if i == 1 else (p*(1-m)+r*m).astype(np.uint8) for i, (p, r) in enumerate(zip(A, b.dizi()))]; U = Bez(S, saydam=True); U.kordon(yol([(x, float(ke(x))) for x in range(-40, 2000, 40)]), ALTIN, 12, h=40, met=.6); A = ustune(A, U)
        return A, L, None
    if t < Tk: b = Bez(S); k1(b, t); return b, PERDE_L, None
    if t < T3+.9:
        L0 = kes_isik(t); v = t-T3; b = Bez(S)
        if YT[0] is not None:                                                                # v6: ateş yok; yüz okunur, sonra kaçış keser
            if YT[0] < ykel('K03', 'Kuşatmayı')-.12: kesme(b, t); return b, L0, None
            k3(b, t); return b, KACIS_L, None
        if t < T3+.1: kesme(b, t); L = L0
        else: k3(b, t); L = KACIS_L
        if v > -.75:                                                                      # fenerin alevi büyür, kareyi tutar; indiğinde şehir yanıyordur
            u = sm(v, -.75, 0); w = sm(v, .15, .9); U = Bez(S, saydam=True); y = lerp(1500, 1120, min(1, u*1.5))+900*w; bo = lerp(0, 7.2, u)*(1-w)
            U.parca(egri([(-60, 1200, 's'), (-60, lerp(1200, -200, u)+1500*w, 's')]+[(x, lerp(1220, -160, u)+90*math.sin(x*.012+t*7)+1500*w) for x in range(100, 1900, 150)]+[(1980, lerp(1200, -200, u)+1500*w, 's'), (1980, 1200, 's')]), rgb('f2842a'), 'atlas', 80, 40, 20) if u > .1 and w < 1 else None
            for k in range(4 if w < 1 else 0):                                              # kat kat: her sıranın dibini öndeki dalga örter
                yb = lerp(2050+60*k, 330+250*k, min(1, u*1.25)**.8)+1500*w; [alev(U, -40+260*i+130*(k % 2)+30*math.sin(i*2.+k), yb+24*math.sin(i*1.7+k), 2.7+.5*((i+k) % 3)*.6, t, i+20+10*k) for i in range(9)]; U.parca(egri([(-80, 1500+1500*w, 's'), (-80, yb-30, 's')]+[(x, yb-26+30*math.sin(x*.011+k*2+t*4)) for x in range(80, 1900, 140)]+[(2000, yb-30, 's'), (2000, 1500+1500*w, 's')]), (rgb('f2842a'), rgb('e8662a'), rgb('d9482a'), rgb('c23a24'))[k], 'atlas', 84+6*k, 30, 14)
            A = ustune(b.dizi(), U); q = u*(1-w); return A, harman(L, dict(KACIS_L, kr=(1.1, .9, .7), ort=(.44, .34, .30)), q), None
        return b, L, None
    if t < T4: b = Bez(S); k3(b, t); return b, KACIS_L, None
    if t < T5:
        b = Bez(S); u = sm(t, T4, T4+1.75); d1 = 1500*sm(u, 0, .55)**1.0; d2 = 1500*(1-sm(u, .45, 1.))
        if u < .5: k3(b, t, d1)
        else: k4(b, t, d2)
        return b, harman(KACIS_L, TURBE_L, u), None
    if t < z_('K05')+.35: return seritli(t, S), None, None
    if t < T6+1.0:
        def bb(): import s_b; b = Bez(S); k5(b, t); return isikla(b, s_b.b2_isik(tb2(t)), t, S)
        im = np.asarray(bb())
        if t < T6: return im, None, None
        u = sm(t, T6, T6+1.0); g = np.asarray(isikla(masa(t, S), CIG_L, t, S)); w = im.shape[1]; k = int(round(u*w)); o = np.concatenate([im[:, k:], g[:, :k]], 1); v = 1.9*math.sin(math.pi*ln(t, T6, T6+1.0))*w/60*.5; return (cv2.blur(o, (int(v), 1)) if v > 2 else o), None, None
    if t < T7: return masa(t, S), CIG_L, None
    if t < T7+.8 and t < t_fil()+1: pass
    if t < T9:
        A = k78(t, S)
        if t < T7+.75: B = masa(t, S); u = sm(t, T7, T7+.75); w = A[0].shape[1]; k = int(round(u*w)); b = Bez(S); A = [np.concatenate([p[:, k:], q[:, w-k:] if False else np.roll(q, 0, 1)[:, w-k:]], 1) for p, q in zip(B, A)] if k > 0 else B
        return A, CIG_L, None
    b = Bez(S); k9(b, t); return b, CIG_L, None
kare = kareci(sahne)
def olay():
    O = [(T0(), 'nal_uzak', .7, 3.), (T_1()-1.0, 'perde iner', .6, 1.), (T_1()-.4, 'ates_catir', .6, 11.), (T_('K01', 'dediler')+.1, 'dur_at', .5, .5), (T_('K02', 'Gidip'), 'adim', .5, 1.), (T_kes(), 'kesme_sus', 1., 2.4), (T_3()+.6, 'at_kos', .9, 6.), (T_('K03', 'ölüsünden')-.35, 'dur_at', .8, .6), (T_4()+.2, 'gece', .6, 4.), (T_5(), 'geri_sar', 1., z_('K05')+.35-T_5()), (T_('K05', 'Öldürdüler')-.1, 'ip_coz', .6, 1.)]
    O += [(t_kal(i)-.1, 'bez_kaldir', .9, 1.2) for i in range(3)]; import s_d; O += [(t_fil()+.35, 'boru_kisa', 1., 1.2)]; an, uc = T_('K07', 'anında'), T_('K07', 'Üç'); O += [(an+.2+.25*j, 'igne', .5, .2) for j in range(3)]+[(uc+.2+.42*i, 'igne', .6, .25) for i in range(3)]+[(T_('K08', 'geçtin')-.05, 'ruzgar_bez', .8, 1.2), (T_('K09', 'seçtim')-.1, 'igne', .7, .3)]; return O
__all__ = [n for n in globals() if not n.startswith('__')]
