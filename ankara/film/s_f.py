"""F01-F04: mızraklar kafes, kafes tahtırevan olur; Akşehir'de fener söner; iki yöne iki yol; kervan dikişe döner."""
from ortak import *
import s_d, s_e, s_l
from s_d import donus as donus_
from s_e1 import gen, atlicik, _koy_at
def T0(): return z_('F01')-1.15
def T_ak(): return T0()+.95                                                              # bütün parmaklık dikildi
def T_muh(): return kel('F01', 'yaşlı')-.35
def T_ata(): return kel('F01', 'iki')-.35
def T_2(): return z_('F02')-.95                                                            # kar iner: Akşehir
def T_yak(): return kel('F02', 'Kimi')-.30
def T_3(): return z_('F03')-1.0                                                            # kar kalkar: bahar
def T_yol(): return kel('F03', 'sonra')-.30
def T_yur(): return z_('F05')-1.0                                                           # Musa babasının yanında ağır ağır yürür
def F3E(t): q = max(0, min(t, T_yol()+.2)-T_yur()-.1); return 48*(q-.5*(1-math.exp(-q*2)))
def babam(t): return sm(t, z_('F05')-.5, z_('F05')+.3)*(1-sm(t, T_yol()-.7, T_yol()-.1))
def T_kv(): return kel('F03', 'Timur doğuya')-.75
def T_4(): return z_('F04')-.55
KY_ = 900; KZ = 5.2; KUT = (0, KY_-255)                                                   # yer; kafes yakınlığı; kutunun ortası
# ---- arka planlar
def _saf_gok(b): gok(b, 960, 860, rgb('43548c'), rgb('f0b49a'), 30, None, 17, tohum=31, ton=.06); ay(b, 1530, 190, 58, a=.4, hale=.6); [bulut(b, x, y, s, rgb('e8a8a0'), .55, tohum=i+370, ic=rgb('f8d8c4'), en=1.7, h=6) for i, (x, y, s) in enumerate(((420, 300, .9), (1150, 420, 1.1), (1780, 360, .8)))]
def _saf_uzak(b):
    for P, c, c2, s in (([(-60, 170), (400, 60), (900, 150), (1500, 30), (2100, 150), (2560, 80)], '5a6396', '6a6fa0', 91), ([(-60, 270), (600, 220), (1300, 280), (1900, 220), (2560, 270)], '555a80', '6d6a86', 92)): q = tepe(b, P, rgb(c), h=5, kabH=16); tarla(b, q, P, s, rgb(c), rgb(c2), 10, 130, .7, .2)
def _saf_yer(b):
    b.tasi(0, 260); P = [(-60, 70), (900, 40), (1900, 76), (2900, 44), (3960, 70)]; q = tepe(b, P, rgb('5f6a5c'), h=16, kabH=26); tarla(b, q, P, 93, rgb('6c7a5e'), rgb('56605e'), 20, 150, .85, .22); yolcuk(b, [(-60, 262), (1300, 244), (2600, 268), (3960, 250)], (78, 96), rgb('a59a92'), 26); [agac(b, x, 120+14*math.sin(x), 1.15, rgb('4c5f56'), i+4) for i, x in enumerate((260, 980, 1500, 2350, 3050, 3700))]; ot(b, np.linspace(20, 3900, 44)+34*np.sin(np.arange(44)*2.7), 470, 1.5, rgb('6f7a58'), 23)
SAFAK = isik_((.30, -.70, .56), (.92, .74, .76), (.24, .25, .40), (.10, .07, .08), [], (960, 820, 1300, ((255, 208, 176), (190, 140, 168), (60, 74, 134)), (0, .4, 1), .72), 1.12, parla=.7, ruz=.6)
# ---- kafes: tahtırevanın kutusuna oturur (yerel koordinat: kutu tabanı -118, tavanı -392)
def cubuk_x(i): return -150+300/7*i                                                      # sekiz çubuk: yüz ikisinin arasında kalır
def kafes(b, t, u, v, bk):
    """u: demir->ahşap, incelir; v: perde yukarıdan iner; bk: bakış."""
    yp = lerp(-398, -100, v); c = dik(-172, yp, 172, -96, 2)
    if v >= 1: return
    b.save(); b.kirp(c); b.parca(dik(-154, -396, 154, -112, 3), rgb('191a30'), 'kadife', 34, 20, -8, ton=('r', 0, -280, 190, rgb('3a3354'))); b.save(); b.kirp(dik(-150, -392, 150, -116, 3)); so = 1.2*math.sin(t*2.); b.save(); b.tasi(-7, -282+so); b.olc(.25); yarim(b, 'bayezid', 0, 0, 1., 1, .02*math.sin(t*.9), uz=780, bak=bk, kas=.25, cat=.35, goz=.95*kirp_goz(t, T0()+1.5, T0()+3.5, T_muh()+.4)); b.restore(); b.restore()
    k = kar(rgb('6b7388'), rgb('7a4e2c'), u); w = lerp(9.4, 3.2, u); m = 'atlas' if u < .5 else 'iplik'
    [b.parca(dik(cubuk_x(i)-w/2, -400, cubuk_x(i)+w/2, -104, w*.45), k, m, 74, 3.4, 5, aci=1.57, dokuH=.2) for i in range(8)]; [b.parca(dik(-158, y-w*.6, 158, y+w*.6, w*.4), k, m, 82, 3.2, 5, dokuH=.2) for y in (-386, -122)]; [b.parca(daire(cubuk_x(i), y, w*.62), kar(k, FIL, .25), 'sirma', 88, 2.4, 4, ol=.5) for i in range(8) for y in (-386, -122)] if u < .9 else None
    b.restore()
    if v > 0: b.kat(min(1, v/.06)); b.kordon(yol([(-156, yp), (156, yp)]), ALTIN, 7, h=5); sacak(b, [(-154, yp+2), (154, yp+2)], ALTIN, 26, 24, 5); b.restore()
MUH = dict(sakal=rgb('dcd4c4'), sakalt='uzun', sboy=.55, biyik=1.2, ten=rgb('c98f68'), en=1.0, burun=1.25, goz=.88, yas=1., kasr=rgb('cfc6b4'), tohum=81)
def muhafiz(b, t):
    """Yaşlı muhafız: elinde fener, bize dönüp anlatır."""
    T, Te = T_muh(), T_ata()+.55; u = sm(t, T-.35, T+.40)*(1-sm(t, Te, Te+.75)); 
    if u <= .01: return None
    x = lerp(-820, 430, u); y = 470+5*math.sin(t*1.7); s = 1.30; w = sm(t, T+.9, T+1.3); k = rgb('6e3a34'); b.save(); b.tasi(x, y); hx, hy = 420+8*math.sin(t*1.6), 190-26*w; bust(b, 0, 0, s, 1, k, None, rgb('5a4234'), kusak=ALTIN, uz=760, tohum=81, cap=ALTIN); yuz(b, 0, 0, s, a=.03*math.sin(t*2.2)+.03*w, **dict(MUH, bak=(lerp(.9, .15, sm(t, T+.45, T+.65)), .1), goz=.88*kirp_goz(t, T+.55, T+1.7, T+3.0), agiz=konus(t, T+.55, kel('F01', 'anlatmış')+.35), kas=.35+.3*w)); b.save(); b.olc(s); bork(b, False, rgb('f0e8d4'), rgb('c9a24a'), 92, .98); b.restore()
    kol(b, [(190, 330), (300, 430), (hx-40, hy+54)], 112, 70, k, h=90, ten=MUH['ten'], els=2.4, a=-.5); b.save(); b.tasi(hx+8, hy+44); b.don(.06*math.sin(t*2.1)); fener(b, 0, 26, 2.6, 1.); b.restore(); b.restore(); return x+hx+8, y+hy+150, u
def f1_arka(b, t, cx, cy, z, d):
    b.save(); k = 1+(z-1)*.10; b.tasi(960, 700); b.olc(k); b.tasi(-960, -700-(cy-600)*.05); bas(b, 'sfgok', _saf_gok, pay=150); b.restore()
    b.save(); kamera(b, cx*.35+960, 560+(cy-560)*.5, 1+(z-1)*.35); gen(b, 'sfuzak', _saf_uzak, 2500, 760, .8, -200-d*.18, 500); b.restore(); b.save(); kamera(b, cx, cy, z); gen(b, 'sfyer', _saf_yer, 3900, 900, .7, -1200-d, 388); b.restore()
def f1_kam(t):
    """(cx, cy, z): kafes -> muhafızın yanında -> iki at arası."""
    a, c = sm(t, T_muh()-.55, T_muh()+.65), sm(t, T_ata()-.10, T_ata()+1.35); z = math.exp(lerp(lerp(math.log(KZ*lerp(1.0, .95, sm(t, T_ak(), T_muh()-.5))), math.log(1.95), a), math.log(1.15), c)); cx = lerp(lerp(0, -165, a), -80, c); cy = lerp(lerp(KUT[1], KUT[1]+36, a), 648, c); y = sm(t, z_('F07')-.7, z_('F07')+1.4)*(1-sm(t, T_gz()-.2, T_gz()+1.4)); cx, cy, z = lerp(cx, 0, y), lerp(cy, KY_-250, y), lerp(z, 2.15, y); e = sm(t, T_kn()-.90, T_kn()); return lerp(cx, -190, e), lerp(cy, KUT[1]+20, e), lerp(z, 1.72, e)
def f1(b, t):
    cx, cy, z = f1_kam(t); d = 118*max(0, t-T0()); g = T_ata()+.2; u = sm(t, T_muh()+.55, g); v = sm(t, kel('F01', 'başka')-.1, g+.35); (f1_arka(b, t, cx, cy, z, d) if kenar_x(t, T_gz()) > -100 else None); mevsimler(b, t, cx, cy, z, d); b.save(); kamera(b, cx, cy, z); faz = t*4.6; at_g = 1-sm(z, 2.3, 4.2); (b.kat(at_g), [_koy_at(b, i % 3, 'ti', X, KY_-150+6*(i % 2), t, 1, 1.5, 5, i) for i in range(9) for X in [-1250+330*i+14*(t-T0())]], b.restore()) if at_g > .01 else None; tahtirevan(b, 0, KY_, 1., 1, faz, 1., t, .55, perde=.35); PARCA[0] & 2 and golge_baba(b, t, 2.6*math.sin(2*faz), sm(t, z_('F07')-.6, z_('F07')+.1)); b.save(); b.tasi(0, KY_+2.6*math.sin(2*faz)); b.don(.010*math.sin(2*faz+.6)); PARCA[0] & 2 and kafes(b, t, u, v, (lerp(0, -.7, sm(t, T_muh()+.2, T_muh()+.4)), lerp(0, .55, sm(t, T_muh()-1., T_muh()-.7)*(1-sm(t, T_muh()+.2, T_muh()+.4))))); b.restore()
    [bulut(b, -900+640*i+30*math.sin(t*.4+i)-.5*(d % 1280), KY_+70+12*(i % 2), .8, rgb('b9b4c8'), .5, tohum=i+380, ic=rgb('e0d8e0'), h=60, en=1.6) for i in range(6)] if z < 3 and t < z_('F07')+1. and False else None; b.restore(); cubuk_soner(b, t); yaprak_u(b, t); return muhafiz(b, t)
def cubuk_soner(b, t):
    """Mızraktan dönen parmaklığın parlaklığı kafesin kendi rengine yavaşça iner."""
    q = 1-sm(t, T_ak(), T_ak()+.55)
    if q > .01 and t >= T_ak() and PARCA[0] & 2: b.kat(q); [igne(b, 960+cubuk_x(i)*KZ, -520, 2400, 0, 48, rgb('6b7388'), h=96) for i in range(8)]; b.restore()
def f1_isik(t, m):
    if not m: return SAFAK
    x, y, u = m; return dict(SAFAK, nok=[(x, y, 170, 480, (.95*u, .56*u, .22*u))])
# ---- F07: mevsimler tahtırevanın arkasından geçer; F08: konak, perdeden uzanan el
def T_gz(): return kel('F07', 'Timur yola')-.25                                            # güz bezi sağdan serilir
def T_ks(): return kel('F07', 'önünden')+.15                                               # kış bezi
def T_kn(): return kel('F07', 'durunca')-.30                                               # atlar gider, tahtırevan iner: konak
def T_ay(): return kel('F07', 'Yedi')-.35                                                  # yedi ay, yedi ay
def T_el8(): return kel('F08', 'Belki')+.35                                                # el perdeden çıkar
def _gz_gok(b): gok(b, 960, 860, rgb('7f9aa0'), rgb('f2cf94'), 30, None, 17, tohum=31, ton=.06); [bulut(b, x, y, s, rgb('f0d6a4'), .6, tohum=i+470, ic=rgb('fbeccb'), en=1.7, h=6) for i, (x, y, s) in enumerate(((420, 300, .9), (1150, 420, 1.1), (1780, 360, .8)))]
def _ks_gok(b): gok(b, 960, 860, rgb('8b9bb4'), rgb('dfe0e0'), 30, None, 17, tohum=31, ton=.06); [bulut(b, x, y, s, rgb('e6e9ee'), .6, tohum=i+480, ic=rgb('fbfbfa'), en=1.7, h=6) for i, (x, y, s) in enumerate(((420, 300, .9), (1150, 420, 1.1), (1780, 360, .8)))]
def _uzak_(b, A, B):
    for P, (c, c2), s in (([(-60, 170), (400, 60), (900, 150), (1500, 30), (2100, 150), (2560, 80)], A, 91), ([(-60, 270), (600, 220), (1300, 280), (1900, 220), (2560, 270)], B, 92)): q = tepe(b, P, rgb(c), h=5, kabH=16); tarla(b, q, P, s, rgb(c), rgb(c2), 10, 130, .7, .2)
def _gz_uzak(b): _uzak_(b, ('8f8a7a', 'a0927a'), ('b98a50', 'a8763e'))
def _ks_uzak(b): _uzak_(b, ('a4b0c4', 'b2bccc'), ('c2cad6', 'b4bece'))
def _yer_(b, c, c2, yolc, ag, ot_, kar_=False):
    b.tasi(0, 260); P = [(-60, 70), (900, 40), (1900, 76), (2900, 44), (3960, 70)]; q = tepe(b, P, rgb(c), h=16, kabH=26); tarla(b, q, P, 93, rgb(c), rgb(c2), 20, 150, .85, .22); yolcuk(b, [(-60, 262), (1300, 244), (2600, 268), (3960, 250)], (78, 96), rgb(yolc), 26)
    for i, x in enumerate((260, 980, 1500, 2350, 3050, 3700)):
        y = 120+14*math.sin(x)
        if kar_: badem(b, x, y, .95, 0, 0.); [b.parca(egri([(x+X-26, y-Y), (x+X, y-Y-13), (x+X+28, y-Y+2), (x+X, y-Y+7)]), rgb('f6f7f8'), 'kece', 60, 8, 6) for X, Y in ((-140, 262), (74, 250), (-60, 214), (62, 352), (-46, 336))]
        else: agac(b, x, y, 1.15, rgb(ag), i+4)
    ot(b, np.linspace(20, 3900, 44)+34*np.sin(np.arange(44)*2.7), 470, 1.5, rgb(ot_), 23)
def _gz_yer(b): _yer_(b, 'c39a4e', 'a8743a', 'd8bd8c', 'c8602c', 'a87a34')
def _ks_yer(b): _yer_(b, 'dde2e8', 'c6cfda', 'b9bcc2', None, 'b4bcc4', True)
GUZ_L = isik_((-.42, -.70, .58), (1.16, .96, .70), (.32, .31, .34), (.12, .08, .05), [], (960, 820, 1300, ((255, 232, 186), (222, 172, 120), (110, 124, 140)), (0, .4, 1), .66), 1.04, parla=.6, ruz=.6)
KIS_L = isik_((-.45, -.72, .55), (.84, .86, .92), (.28, .30, .36), (.07, .08, .10), [], (960, 820, 1400, ((244, 244, 244), (190, 200, 216), (116, 130, 160)), (0, .45, 1), .6), 1.05, ruz=.5)
def kenar_x(t, T): u = ln(t, T, T+1.5); return lerp(W+90, -120, u*u*(3-2*u))              # serilen bezin kenarı (ekran x)
def mevsim_kat(b, t, ad, F, x0, cx, cy, z, d):
    """Bir mevsimin göğü, uzağı, yeri: x0'ın sağında görünür."""
    b.save(); b.kirp(dik(max(-20, x0), -20, W+20, H+20)) if x0 > -20 else None; b.save(); k = 1+(z-1)*.10; b.tasi(960, 700); b.olc(k); b.tasi(-960, -700-(cy-600)*.05); bas(b, ad+'gok', F[0], pay=150); b.restore()
    b.save(); kamera(b, cx*.35+960, 560+(cy-560)*.5, 1+(z-1)*.35); gen(b, ad+'uzak', F[1], 2500, 760, .8, -200-d*.18, 500); b.restore(); b.save(); kamera(b, cx, cy, z); gen(b, ad+'yer', F[2], 3900, 900, .7, -1100-(d-F[3]), 388); b.restore(); b.restore()
    if -100 < x0 < W+80: Y = np.linspace(-40, H+40, 14); q = egri([(x0+9*math.sin(y*.013+t*5), y) for y in Y], False); b.parca(serit(ornek([(x0+13+9*math.sin(y*.013+t*5), y) for y in Y], 50), 30), F[4], 'kadife', 70, 15, 14); [b.kivrim([(x0+52+36*i, -20), (x0+60+40*i, H+20)], 22, 12-3*i) for i in range(3)]; b.kordon(q, ALTIN, 7, h=6)
def mevsimler(b, t, cx, cy, z, d):
    D = lambda T: 118*(T-T0()); x1, x2 = kenar_x(t, T_gz()), kenar_x(t, T_ks())
    if x1 < W+60 and x2 > -100: mevsim_kat(b, t, 'gz', (_gz_gok, _gz_uzak, _gz_yer, D(T_gz()), rgb('c8822e')), x1, cx, cy, z, d)
    if x2 < W+60: mevsim_kat(b, t, 'ks', (_ks_gok, _ks_uzak, _ks_yer, D(T_ks()), rgb('dfe4ea')), x2, cx, cy, z, d)
def yaprak_u(b, t):
    """Güz yaprağı, sonra kar: serilen bezle gelir, rüzgârla sola akar."""
    r = _r(471); a, c = sm(t, T_gz()+.5, T_gz()+1.3)*(1-sm(t, T_ks()+.3, T_ks()+1.1)), sm(t, T_ks()+.6, T_ks()+1.5)
    for i in range(26 if a > .01 else 0): v = r.uniform(150, 300); x = (r.uniform(0, 2300)-v*(t-T_gz())) % 2300-150; y = (r.uniform(0, 1200)+r.uniform(50, 110)*(t-T_gz())) % 1200-60+22*math.sin(t*2.2+i); b.parca(yaprak(x, y, t*2.4+i*1.7, r.uniform(22, 38), 8), (rgb('c8502a'), rgb('dc9a34'), rgb('9a3a2a'))[i % 3], 'atlas', 150, 7, 6, a=a)
    r = _r(472)
    for i in range(60 if c > .01 else 0): v = r.uniform(120, 260); x = (r.uniform(0, 2200)-v*(t-T_ks())) % 2200-120; y = (r.uniform(0, 1200)+r.uniform(90, 170)*(t-T_ks())) % 1200-60; s = r.uniform(4, 9); b.parca(daire(x, y, s), rgb('fbfbf8'), 'kece', 150, s, s*.8, a=c)
def golge_baba(b, t, sal, a=1., d=0.):
    """Kafes pencerenin ardında kavuklu bir baş."""
    if a < .01: return
    b.save(); b.tasi(0, KY_+sal); b.kirp(dik(-126, -371, 126, -301, 8)); b.tasi(-6+7*math.sin(t*1.1)+d, -334+1.5*math.sin(t*2.3)); p = egri([(-30, 60), (-24, 14), (-27, -4), (-38, -16), (-30, -34), (0, -42), (30, -34), (38, -16), (27, -4), (28, 8), (22, 26), (34, 60)]); b.parca(p, rgb('2a1420'), 'bez', 26, 10, 4, a=a, kal=.4); b.restore(); b.save(); b.tasi(0, KY_+sal); b.kirp(dik(-126, -371, 126, -301, 8)); L = skia.Path(); [(L.moveTo(-128+i*21.4, -372), L.lineTo(-128+i*21.4-34, -300), L.moveTo(-128+i*21.4, -372), L.lineTo(-128+i*21.4+34, -300)) for i in range(13)]; b.ip(L, KAHVE, 5.5, a, 3., .3); b.restore()
# konak: gece, Timur'un otağının önü; tahtırevan sehpada
def _kn_gok(b): gok(b, 1500, -500, rgb('26315c'), rgb('5b6796'), 32, None, 15, tohum=38, ton=.06); yildizlar(b, 90, 38, 620)
def _kn_yer(b):
    P = [(-60, 500), (500, 420), (1100, 480), (1700, 410), (2560, 490)]; q = tepe(b, P, rgb('5c6a92'), h=5, kabH=18); tarla(b, q, P, 94, rgb('66749c'), rgb('54628a'), 9, 140, .7, .2); [b.kordon(yol([(x, 640), (x+8*math.sin(x), 640-L)]), rgb('6a5a5a'), 9, h=4) or b.parca(egri([(x+8*math.sin(x), 640-L, 's'), (x+92, 654-L), (x+8*math.sin(x), 690-L, 's')]), rgb('1f6a6c'), 'atlas', 12, 12, 8) for x, L in ((260, 300), (420, 270), (580, 320))]
    P = [(-60, 652), (900, 636), (1800, 654), (2560, 640)]; q = tepe(b, P, rgb('b4c0d8'), h=30, kabH=26); tarla(b, q, P, 95, rgb('c0cade'), rgb('a2b0cc'), 12, 150, .7, .16); r = _r(481)
    for i in range(13): x, y, w = r.uniform(0, 2500), 740+r.uniform(0, 380), r.uniform(120, 280); b.parca(egri([(x+w*math.cos(a)*(1+.25*r.random()), y+w*.22*math.sin(a)) for a in np.linspace(0, 6.28, 9)[:-1]]), rgb('d4dceb'), 'kece', 34, 18, 9)
def kn_kam(t):
    u, g = sm(t, z_('F08')-.6, T_el8()+.5), sm(t, s_('F08')-.05, T_2()); u *= 1-g; cx, cy, z = -190, KUT[1]+20, 1.72; e = sm(t, T_kn(), T_kn()+1.2)*(1-sm(t, z_('F08')-.7, z_('F08')+.5)); cx, cy, z = cx+60*e, cy-80*e, z-.30*e; return lerp(cx, -96, u), lerp(cy, KY_-196, u), math.exp(lerp(math.log(z), math.log(2.62), u))
def yedi_ay(b, t):
    """Yedi ay: incecikten doluna, dolundan inceye; her biri bir ay."""
    s_ = 1-sm(t, z_('F08')-.45, z_('F08')+.15)
    for i in range(7 if YT[0] is None else 1):                                             # yeni kurguda öbür altı ay n_aksehir.py'de geçer
        k = yay(t, T_ay()+.13*i, T_ay()+.13*i+.45, 1.3)*s_
        if k <= .01: continue
        x, y = 330+210*i+(300 if YT[0] is not None else 0), 250-86*math.sin(math.pi*(i+.5)/7)-(40 if YT[0] is not None else 0); R = 62; f = (.22, .5, .8, 1., .8, .5, .22)[i]; z = 1 if i < 3 else -1; b.save(); b.tasi(x, y); b.olc(max(.02, k)); g = daire(0, 0, R); b.isik(daire(0, 0, R*1.35), (150, 165, 240), .22, 26); b.parca(g, rgb('39457a'), 'bez', 9, 20, 8)
        p = g if f >= 1 else egri([(0, -R, 's')]+[(z*R*math.cos(q), R*math.sin(q)) for q in np.linspace(-1.35, 1.35, 9)]+[(0, R, 's')]+[(z*R*(1-2*f)*math.cos(q), R*math.sin(q)) for q in np.linspace(1.35, -1.35, 9)]); b.parca(p, rgb('f0ead2'), 'bez', 30, 26, 12, ton=('r', -18, -18, 100, rgb('fffaf0'))); b.isik(p, (255, 246, 222), .35, 3); b.kordon(p, rgb('e4e2dc'), 4, h=2); b.restore()
def FEN(): return (322, KY_-112)                                                           # fener yerde durur (asılı hâli darağacı gibi okunuyordu)
def konak(b, t):
    cx, cy, z = kn_kam(t); b.save(); b.tasi(0, (KUT[1]+20-cy)*.10); bas(b, 'kngok', _kn_gok, pay=90); b.restore(); yedi_ay(b, t)
    b.save(); kamera(b, cx*.8, lerp(cy, 620, .25), 1+(z-1)*.72); gen(b, 'knyer', _kn_yer, 2500, 1200, .8, -1250, 60); s_l.otag_(b, 560, KY_-120, .74, rgb('1f5a60'), rgb('7a2a34'), ic=.8, t=t); b.restore()
    e8 = sm(t, T_el8(), T_el8()+.9)*(1-sm(t, s_('F08')+.35, s_('F08')+1.1)); kn = .34*sm(t, T_el8()-.35, T_el8()+.35)*(1-sm(t, s_('F08')+.7, s_('F08')+1.2))
    b.save(); kamera(b, cx, cy, z); b.tasi(0, KY_); _ayak_sehpa(b); b.tasi(0, -KY_); b.save(); kp = skia.Path(); kp.addRect(skia.Rect.MakeLTRB(-196, 0, 196, KY_-352)); kp.addRect(skia.Rect.MakeLTRB(-166, KY_-353, 166, KY_+60)); kp.setFillType(skia.PathFillType.kWinding); b.kirp(kp); tahtirevan(b, 0, KY_, 1., 1, 0, 0, t, .55, perde=.30, kalkik=kn); b.restore(); golge_baba(b, t, 0, 1.-.6*sm(t, T_el8()-.6, T_el8()), 0)
    b.save(); b.tasi(*FEN()); fener(b, 0, 26, 1.15, 1.); b.restore()
    # Musa yere oturmuş, sırtı perdede
    g = sm(t, T_el8()+.55, T_el8()+1.05); mx, my, ms = -92, KY_-160, .50; so = 1.6*math.sin(t*1.5); K = KIM['musa']; et = egri([(mx-128, KY_+52, 's'), (mx-122, KY_+8), (mx-78, KY_-22), (mx, KY_-34), (mx+78, KY_-22), (mx+122, KY_+8), (mx+128, KY_+52, 's'), (mx, KY_+66)]); q = _p(Color=renk((0, 0, 0), .32*sm(t, T_kn()+.30, T_kn()+.48)), MaskFilter=bul(9)); b.C.drawPath(egri([(mx-140, KY_+56), (mx, KY_+44), (mx+144, KY_+56), (mx, KY_+72)]), q)
    ga = sm(t, T_kn()+.30, T_kn()+.48); b.kat(ga) if ga < 1 else b.save(); yarim(b, 'musa', mx, my+so, ms, -1, .03+.05*g, uz=330, bak=(lerp(.35, -.85, sm(t, T_el8()+.5, T_el8()+.7)*(1-sm(t, T_el8()+1.7, T_el8()+2.0))), lerp(.55, .15, g)), kas=.1+.35*g, cat=lerp(.35, -.3, g), goz=lerp(.86, .72, g)*kirp_goz(t, T_kn()+1.7, z_('F08')+.7, T_el8()+2.1)*(1-.85*sm(t, T_el8()+2.35, T_el8()+2.65)*(1-sm(t, s_('F08')+.1, s_('F08')+.4))), gul=.5*g)
    b.parca(et, kar(K['kaf'], SIYAH, .06), 'kadife', 74, 30, 20); [b.kivrim([(mx+k*30, KY_-26), (mx+k*62, KY_+4), (mx+k*92, KY_+44)], 14, 9, et) for k in (-1, 0, 1)]; b.kordon(egri([(mx-128, KY_+50), (mx, KY_+64), (mx+128, KY_+50)], False), ALTIN, 6)
    kol(b, [(mx-46, my+62+so), (mx-76, my+118+so), (mx-10, KY_-26)], 40, 27, K['kaf'], 'kadife', 96, ten=K['y']['ten'], els=.95, a=.3); b.restore()
    if e8 > 0:                                                                             # perdeden yaşlı bir el: omza konur
        X, Y_ = lerp(26, mx+48, e8), lerp(KY_-190, my+58+so, e8); b.save(); b.kirp(dik(-400, KY_-292, 22, KY_) if YT[0] is None else yol([(-400, KY_-292), (1, KY_-292), (30, KY_-120), (30, KY_), (-400, KY_)], True)); kol(b, [(70, KY_-226), (44, lerp(KY_-206, KY_-196, e8)), (X, Y_-6*math.sin(math.pi*e8))], 34, 25, rgb('5e1626'), 'kadife', 120, ten=KIM['bayezid']['y'].get('ten', TEN), manset=ALTIN, els=1.02, a=math.pi-.35); b.restore()
    b.restore(); return cx, cy, z
KONAK_L = isik_((.40, -.70, .56), (.52, .56, .84), (.20, .22, .36), (.05, .05, .09), [], (1500, 200, 1500, ((130, 146, 200), (74, 88, 146), (30, 38, 82)), (0, .45, 1), .6), 1.14, parla=.7, ruz=.45)
def konak_isik(t, q):
    cx, cy, z = q; ti = 1+.05*math.sin(t*11)*math.sin(t*3.7); f = lambda x, y: ((x-cx)*z+960, (y-cy)*z+540); a, c = f(FEN()[0], FEN()[1]+50), f(0, KY_-336); return dict(KONAK_L, nok=[(*a, 170*z/1.7, 560*z/1.7, (.92*ti, .54*ti, .22*ti)), (*c, 120*z/1.7, 330*z/1.7, (.42, .24, .10))])
def f1_isik2(t, m): return harman(harman(f1_isik(t, m), GUZ_L, sm(t, T_gz()+.2, T_gz()+1.3)), KIS_L, sm(t, T_ks()+.2, T_ks()+1.3))
# ---- F02: Akşehir, mart
def _ak_gok(b): gok(b, 960, -700, rgb('aab4c4'), rgb('d6d4d0'), 30, None, 14, tohum=33, ton=.05)
def _ak_yer(b):
    """Avlu: taş duvar, üstünde kar; çıplak badem; yerde kar yamaları."""
    P = [(-60, 300), (500, 170), (1100, 260), (1700, 130), (2560, 280)]; q = tepe(b, P, rgb('8a97ac'), h=5, kabH=18); tarla(b, q, P, 94, rgb('98a4b6'), rgb('7f8ca4'), 9, 140, .7, .2); [b.parca(egri([(x-w, y+w*.5), (x-w*.3, y-4), (x+w*.2, y-2), (x+w, y+w*.55), (x+w*.4, y+w*.34), (x, y+w*.62), (x-w*.5, y+w*.3)]), rgb('eef0f2'), 'kece', 8, 18, 9) for x, y, w in ((500, 172, 230), (1700, 132, 260))]
    s_a._duvar(b, -60, 2560, 420, 760, rgb('b4ab9e'), 18); b.parca(egri([(-60, 440, 's')]+[(x, 428+13*math.sin(x*.021)+7*math.sin(x*.05)) for x in range(0, 2560, 70)]+[(2560, 440, 's'), (2560, 396, 's')]+[(x, 392+8*math.sin(x*.017)) for x in range(2500, -60, -110)]+[(-60, 396, 's')]), rgb('f4f5f4'), 'kece', 40, 22, 14)
    P = [(-60, 742), (900, 728), (1800, 744), (2560, 732)]; q = tepe(b, P, rgb('8d8478'), h=30, kabH=26); tarla(b, q, P, 95, rgb('988e80'), rgb('7d766e'), 12, 150, .8, .2); r = _r(381)
    for i in range(15): x, y, w = r.uniform(0, 2500), 800+r.uniform(0, 330), r.uniform(90, 240); b.parca(egri([(x+w*math.cos(a)*(1+.25*r.random()), y+w*.26*math.sin(a)) for a in np.linspace(0, 6.28, 9)[:-1]]), rgb('eff1f2'), 'kece', 34, 18, 9)
def badem(b, x, y, s, ac, t):
    """Çıplak badem; dalında birkaç tomurcuk, F03'te çiçek (ac)."""
    r = _r(382); b.save(); b.tasi(x, y); b.olc(s); K = kar(KAHVE, SIYAH, .35); sa = 5*math.sin(t*1.2); b.parca(serit(ornek([(0, 8), (-12, -90), (12, -180), (-4, -270)], 18), np.linspace(34, 16, 18)), K, 'iplik', 44, 11, 9, aci=1.4); D = [[(2, -130), (-70, -220), (-150+sa, -270)], [(4, -170), (80, -260), (170+sa, -300)], [(-4, -250), (-40, -340), (-90+sa, -420)], [(-2, -260), (40, -350), (70+sa, -440)], [(-70, -220), (-130, -230), (-200+sa, -210)]]; [b.parca(serit(ornek(P, 12), np.linspace(14, 4, 12)), K, 'iplik', 46, 5, 5, aci=.8) for P in D]
    for i in range(110):
        q = ornek(D[i % 5], 30)[int(r.uniform(6, 29))]; X, Y = q[0]+r.uniform(-20, 20), q[1]+r.uniform(-20, 20); k = sm(ac*1.6-r.random()*.6); (b.parca(daire(X, Y, 4+6.5*k), kar(rgb('d8a0a8'), rgb('fbe6e6'), k), 'atlas', 52, 6, 5) if i < 10 or k > .02 else None)
    b.restore()
def _ayak_sehpa(b):
    """At yokken tahtırevanın altındaki iki sehpa ve sırık uçları."""
    for z in (-1, 1): X = z*205; [b.parca(serit(np.linspace([X+k*8, -196], [X+k*42, 4], 8), 15), rgb('6a4a30'), 'iplik', 16, 7, 7, aci=1.4) for k in (-1, 1)]; b.parca(dik(X-34, -84, X+34, -70, 4), rgb('6a4a30'), 'iplik', 18, 6, 6)
    [b.parca(serit(np.linspace([z*196, y], [z*240, y-1], 8), 13), KAHVE, 'iplik', 20, 6, 6) for z in (-1, 1) for y in (-189,)]; [b.kordon(yol([(z*231-3, -201), (z*231+3, -178)]), ALTIN, 6) for z in (-1, 1)]
HZ = dict(sakal=rgb('4a3428'), sakalt='kisa', sboy=.6, biyik=1., ten=rgb('c89070'), en=.98, burun=1.05, goz=.72, tohum=82)
def T_kat(): return (z_('F02')+.35, kel('F02', 'öldü')-.05, kel('F02', 'öldü')+.70)          # iki kat, yastığa bırakış
def f2(b, t, yak=0.):
    T, (a1, a2, a3) = T_2(), T_kat(); so = sm(t, kel('F02', 'öldü')-.05, kel('F02', 'öldü')+.25); e = sm(t, T_yak()-.15, T_yak()+.85); c3 = sm(t, T_3()-.2, T_3()+1.35); cx, cy, z = lerp(-190, -130, e), KUT[1]+lerp(20, 40, e), lerp(1.72, 2.30, e)+.03*sm(t, T_yak()+.8, T_3()); cx, cy, z = f3_gec(t, cx, cy, z) if t > T+.56 else f1_kam(t)
    b.save(); b.tasi(0, 10); bas(b, 'akgok', _ak_gok, pay=60); b.restore(); b.save(); kamera(b, cx*.8, lerp(cy, 620, .25), 1+(z-1)*.72); gen(b, 'akyer', _ak_yer, 2500, 1200, .8, -1250, 60); b.restore()
    b.save(); kamera(b, cx, cy, z); badem(b, -560, KY_-40, 1.05, 0, t); b.tasi(0, KY_); _ayak_sehpa(b); b.tasi(0, -KY_); es = sm(t, a1+.4, a1+1.1)*(1-sm(t, kel('F02', 'eliyle')-.05, kel('F02', 'eliyle')+.45)); kn = .30*es*(1+.22*math.sin(t*2.3)); b.save(); kp = skia.Path(); kp.addRect(skia.Rect.MakeLTRB(-196, 0, 196, KY_-352)); kp.addRect(skia.Rect.MakeLTRB(-166, KY_-353, 166, KY_+60)); kp.setFillType(skia.PathFillType.kWinding); b.kirp(kp); tahtirevan(b, 0, KY_, 1., 1, 0, 0, t, 0., perde=.35+.8*es, kalkik=kn); b.restore()
    # perdenin üstünde iki gölge: biri fısıldar, biri başka söyler
    g = sm(t, T_yak()+.15, T_yak()+.6)*(1-sm(t, T_3()-.55, T_3()-.1))
    if g > .01:
        b.save(); b.kirp(egri([(-152, -298+KY_, 's'), (152, -298+KY_, 's'), (158, -112+KY_, 's'), (0, -118+KY_), (-158, -112+KY_, 's')])); k1, k2 = sm(t, kel('F02', 'Kimi')-.1, kel('F02', 'Kimi')+.3), sm(t, kel('F02', 'kimi kendi')-.1, kel('F02', 'kimi kendi')+.3)
        b.boya(dik(-152, -290+KY_, 152, -118+KY_), (255, 176, 120), .42*g, 12)
        for z_i, (X, q) in enumerate(((-104, k1*(1-k2)), (104, k2))):
            y = z_i*2-1; b.save(); b.tasi(X+y*(-14+16*q), KY_-196+3*math.sin(t*2+z_i)); b.olc(-y*1.12, 1.12); b.don(.12*q); p = skia.Path(); p.addPath(egri([(-58, 90), (-52, 32), (-20, 16), (16, 16), (46, 36), (56, 92)])); p.addPath(egri([(-22, -34), (18, -38), (25, -20), (38, -8), (27, -2), (29, 8+3*q*math.sin(t*15)), (20, 24), (-14, 26), (-24, 0)])); p.addPath(egri([(-32, -34), (-30, -62), (0, -74), (28, -62), (28, -36), (0, -28)])); p.setFillType(skia.PathFillType.kWinding); b.boya(skia.Simplify(p) or p, (20, 8, 26), .80*g, 2.2); b.restore()
        b.restore()
    # fener: öldü sözünde söner
    fx, fy = FEN(); b.save(); b.tasi(fx, fy); fener(b, 0, 26, 1.15, 1-so); b.restore()
    for i in range(1):
        u = (t-kel('F02', 'öldü')-.12-.32*i)/1.7
        if 0 < u < 1: X = fx+16*math.sin(u*5+i); b.ip(egri([(X, fy+18-150*u), (X+13, fy-6-150*u), (X-9, fy-32-160*u), (X+8, fy-60-170*u)], False), rgb('dfe2ea'), 5, .7*math.sin(math.pi*u), 1.5, .2)
    # hizmetçi, kuşak ve yastık
    X = -432; yt = KY_-96; rs = 350*(1-sm(t, T_2()+.40, T_2()+1.15))      # hizmetçi masanın arkasından doğrulur
    b.save(); b.kirp(dik(X-700, KY_-1500, X+700, yt-6)); b.tasi(0, rs)
    on = sm(t, a3+.10, a3+.7); egl = lerp(.0, .10, sm(t, a2, a3)); yy = KY_-418+6*on+2*math.sin(t*1.8); yarim(b, 'hizmet', X, yy, .60, 1, egl, uz=560, bak=(lerp(.0, .75, sm(t, a3+.45, a3+.7)), lerp(.9, .15, sm(t, a3+.45, a3+.7))), kas=.35, cat=-.5, goz=.74*kirp_goz(t, a1+.5, a3+.45, a3+1.9)); b.restore()
    b.parca(egri([(X-150, yt, 's'), (X+150, yt, 's'), (X+140, KY_+30, 's'), (X-140, KY_+30, 's')]), rgb('5c3a28'), 'iplik', 60, 14, 10); b.parca(dik(X-164, yt-12, X+164, yt+10, 5), rgb('7a5034'), 'iplik', 66, 8, 7);
    ys = egri([(X-112, yt-14, 's'), (X-92, yt-44), (X, yt-54), (X+92, yt-44), (X+112, yt-14, 's'), (X, yt-6)]); b.parca(ys, rgb('5a2a5a'), 'atlas', 74, 24, 20); b.kordon(ys, ALTIN, 4); [sacak(b, [(X+k*112-5, yt-18), (X+k*112+5, yt-18)], ALTIN, 24, 5, 3) for k in (-1, 1)]
    b.save(); (b.kirp(dik(X-700, KY_-1500, X+700, yt-20)), b.tasi(0, rs)) if rs > 0 else None
    k1, k2 = sm(t, a1, a1+.62), sm(t, a2, a2+.55); kn_ = sm(t, a3-.05, a3+.35); yb = lerp(KY_-262+10*math.sin(math.pi*k1), yt-52, kn_); g_ = 168.                          # kuşak
    def dilimle(x0, x1, y, kat, h):
        if abs(x1-x0) < 3: return
        Q = [(lerp(x0, x1, u), y+(1-kn_)*(1-k2)*15*math.sin(math.pi*u)) for u in np.linspace(0, 1, 9)]; p = serit(ornek(Q, 20), 25); b.parca(p, SAFRAN, 'sirma', h, 7, 7, ol=.6); [b.parca(daire(lerp(x0, x1, u), y+(1-kn_)*(1-k2)*15*math.sin(math.pi*u), 9.5*min(1, abs(x1-x0)/150)+2, 9.5), kar(ALTIN, KIZIL, .75), 'atlas', h+6, 7, 6) for u in (.18, .5, .82)]; b.kordon(p, FIL, 2.4)
    s0, s1 = X-g_, X+g_; m = X; r1 = m+(s1-m)*math.cos(math.pi*k1); dilimle(s0, m, yb+3, 0, 82); dilimle(m, r1, yb-26*math.sin(math.pi*k1)-3*k1, 1, 90)
    hx1 = lerp(r1, X+70, kn_); T_ = HZ['ten']; ay_ = 1-sm(t, a3+.2, a3+.75)
    for zz, hx in ((-1, lerp(s0, X-90, kn_)), (1, hx1)): hx, hy = lerp(X+zz*132, hx, ay_), lerp(yt-20, yb+3, ay_)-26*math.sin(math.pi*k1)*(zz > 0); kol(b, [(X+zz*98, yy+206), (X+zz*170, yy+300), (hx+zz*10, hy+10)], 54, 34, rgb('6f8a7a'), 'kece', 98, ten=T_, els=1.25, manset=KEMIK, a=-1.57-zz*.9)
    b.restore(); b.restore(); kar_yag(b, t, 1-sm(t, T_yak(), T_3()+.3)*.5); return fx, fy, 1-so, cx, cy, z
KIM['hizmet'] = dict(y=HZ, bas=lambda c: sarik(c, -6, -76, 118, 66, rgb('e8e0cc'), rgb('6f8a7a'), n=4, tepeh=26, tohum=82), kaf=rgb('6f8a7a'), kusak=HARDAL, mat='kece', cap=KEMIK)
def kar_yag(b, t, a=1., n=70):
    r = _r(383)
    for i in range(n): v = r.uniform(70, 150); x0, y0, s = r.uniform(-80, 2000), r.uniform(0, 1160), r.uniform(4, 10); y = (y0+v*(t-T_2()+5)) % 1160-40; x = x0+30*math.sin(t*.9+i)+18*math.sin(t*1.7+i*2); b.parca(daire(x, y, s), rgb('fbfbf8'), 'kece', 150, s, s*.8, a=a)
AKSEHIR = isik_((-.45, -.72, .55), (.78, .82, .92), (.27, .29, .36), (.07, .08, .10), [], (500, 100, 1500, ((240, 240, 240), (186, 196, 214), (110, 124, 158)), (0, .45, 1), .55), 1.06, ruz=.45)
def f2_isik(q): fx, fy, u, cx, cy, z = q; return dict(AKSEHIR, nok=[((fx-cx)*z+960, (fy+50-cy)*z+540, 160, 460, (.8*u, .46*u, .18*u))]) if u > .01 else AKSEHIR
# ---- F03: bahar; tahtırevan sola, kervan sağa
def _bh_gok(b): gok(b, 1500, -560, rgb('9cc4c4'), rgb('f4e6bc'), 32, None, 16, tohum=35, ton=.06); [bulut(b, x, y, s, rgb('fbf6e8'), .85, tohum=i+390, ic=rgb('c4d8cc'), en=1.4, h=6) for i, (x, y, s) in enumerate(((300, 240, 1.0), (1020, 170, .8), (1640, 290, 1.2)))]
def _bh_uzak(b):
    for P, c, c2, s in (([(-60, 160), (500, 60), (1100, 150), (1800, 40), (2500, 140), (3260, 70)], '8fae9e', '7f9f94', 96), ([(-60, 300), (700, 240), (1600, 290), (2400, 230), (3260, 290)], 'a9b06c', '8fa262', 97)): q = tepe(b, P, rgb(c), h=5, kabH=16); tarla(b, q, P, s, rgb(c), rgb(c2), 14, 130, .8, .2)
def _bh_yer(b):
    b.tasi(0, 260); P = [(-60, 60), (1000, 30), (2100, 66), (3300, 34), (4400, 64), (5460, 40)]; q = tepe(b, P, rgb('a8a850'), h=16, kabH=26); tarla(b, q, P, 98, rgb('b4b258'), rgb('8c9c4c'), 30, 150, .85, .22); yolcuk(b, [(-60, 262), (1300, 244), (2600, 268), (3960, 250), (5460, 262)], (84, 104), rgb('e4d2a0'), 26); [agac(b, x, 110+14*math.sin(x), 1.1, rgb('7c9450'), i+14) for i, x in enumerate((260, 640, 2120, 2380, 3420, 4300, 5000))]; ot(b, np.linspace(20, 5400, 64)+34*np.sin(np.arange(64)*2.7), 480, 1.6, rgb('7d8f3e'), 25, 0., rgb('e8e0f0'))
BAHAR = isik_((-.40, -.74, .58), (1.22, 1.08, .84), (.33, .35, .36), (.13, .10, .06), [], (1500, 140, 1500, ((255, 246, 206), (240, 226, 160), (150, 184, 170)), (0, .42, 1), .62), .98, ruz=.6)
def f3_gec(t, cx, cy, z): u = sm(t, T_3()-.1, T_3()+1.35); return lerp(cx, -150, u), lerp(cy, 640, u), math.exp(lerp(math.log(z), math.log(1.46), u))
KVX = 2650                                                                                # kervanın başı (dünya x)
def f3_kam(t):
    T = T_3(); cx, cy, z = f3_gec(t, -130, KUT[1]+40, 2.33); a = T_kv(); w = sm(t, T_yol()+.1, a); k = sm(t, T_yol()-.6, T_yol()+.9); cx += 130*k-430*w-F3E(t)-26*babam(t); cy = lerp(cy, 606, k); z = lerp(z*(1+.02*max(0, min(t, T_yur()+.6)-T-1.35)+.10*sm(t, z_('F05')-.6, s_('F05')+1.2)), .98, k); cy -= 20*babam(t); v = sm(t, a, a+1.05); s = sm(t, a+1.35, a+2.55); cx = lerp(cx, KVX-190, v)-1850*s+70*max(0, t-a-1.05); return cx+70*sm(t, a+2.45, T_4()-.1), lerp(cy, 596, v)-26*s+20*sm(t, a+2.45, T_4()-.1), z*(1-.10*math.sin(math.pi*v))+.24*s+.62*sm(t, a+2.45, T_4()-.1)
def kervan(b, t, X, y=KY_, sc=1., yur=1., son=True):
    """Baş X'te, sağa yürür: Timur, süvariler, yüklü develer, en arkada ipin ucunda genç tanık."""
    f = t*5.; Q = []
    s_d.suvari(b, X-560*sc, y-52*sc, .80*sc, 1, f+1, yur, 0, 0, t, 1); s_d.suvari(b, X-900*sc, y-46*sc, .80*sc, 1, f+2.2, yur, 0, 0, t, 2); atli(b, 'timur', X, y, .96*sc, 1, f, yur, 0, at_=dict(col=YAGIZ, yele=rgb('14101a'), ortu=rgb('1f4a56')), ifade=dict(bak=(.8, .05), goz=kirp_goz(t, 238.2)), bin=dict(pelerin=rgb('24605e'), ruz=.5), t=t); s_d.suvari(b, X-410*sc, y+20*sc, .86*sc, 1, f+.6, yur, 0, 0, t, 0)
    for i, d in enumerate((960, 1360)): s_d.deve(b, X-d*sc, y+(8 if i else 0)*sc, .92*sc, 1, f*.8+i, yur, col=(rgb('c89a5c'), rgb('b98650'))[i], t=t, tohum=i+3); yuk(b, X-d*sc, y-(300 if 1 else 0)*sc, sc, i)
def yuk(b, x, y, s, i):
    c = (KIZIL, rgb('1f4a56'))[i]; b.save(); b.tasi(x-10*s, y+4*s); b.olc(s*.9); [b.parca(egri([(-84, -20), (-60, -74), (0, -92), (60, -74), (84, -20), (74, 60), (0, 74), (-74, 60)]), c, 'kadife', 40, 30, 22)]; [b.kordon(egri([(k*50-4, -84), (k*56, 0), (k*48, 66)], False), rgb('c79a5a'), 9, h=5, met=0) for k in (-1, 0, 1)]; b.parca(egri([(-66, -70), (-30, -112), (30, -112), (66, -70), (0, -58)]), kar(c, KEMIK, .3), 'atlas', 46, 18, 12); b.restore()
def tanik(b, t, X, y, sc=1., don=0., yur=1.):
    """Schiltberger yürür, döner bize bakar. don 0: arkası bize dönük gibi yolda; 1: geriye bakar."""
    yon = 1 if don < .5 else -1; k = max(.34, abs(1-2*don)); g = lerp(.8, .55, don); b.kordon(egri([(X+330*sc, y-196*sc), (X+190*sc, y-150*sc+8*math.sin(t*4)), (X+36*sc, y-214*sc)], False), rgb('b98a4c'), 8*sc, h=5, met=0); boydan(b, 'schiltg', X, y+16*sc, .98*sc, yon*k, dict(bak=(g, -.02), kas=.75*don+.2, cat=-.55, goz=1.08*kirp_goz(t, T_4()-1.1, T_4()+.15)), kol1=((-30, 66), (26, 96)), kol2=((36, 66), (48, 92)), faz=t*5.4, yur=yur, t=t)
def f3(b, t):
    cx, cy, z = f3_kam(t); T, Ty, a = T_3(), T_yol(), T_kv(); g = sm(t, Ty, Ty+.5); d = 122*max(0, t-Ty-.2)*g+F3E(t); g = max(g, .62*sm(t, T_yur(), T_yur()+.6)); b.save(); b.tasi((960-cx)*.03, 0); bas(b, 'bhgok', _bh_gok, pay=170); b.restore(); b.save(); kamera(b, cx*.32+700, 560+(cy-560)*.5, 1+(z-1)*.5); gen(b, 'bhuzak', _bh_uzak, 3200, 800, .7, -700, 450); b.restore(); b.save(); kamera(b, cx, cy, z); gen(b, 'bhyer', _bh_yer, 5400, 900, .7, -1700, 388)
    if t < a+1.1:
        # Timur'un süvarileri arka yoldan sağa geçer; Timur bir kez bakar
        badem(b, -790, KY_-130, 1.5, sm(t, T-.2, T+1.6), t); X0 = -760+330*(t-T); [_koy_at(b, i % 3, 'ti', X0-60-200*i, KY_-226+7*(i % 2), t, 1, 1.35, 6, i) for i in range(1, 12) if -1500 < X0-210*i < 1500]; atli(b, 'timur', X0, KY_-210, .66, 1, t*6.5, 1., 0, at_=dict(col=YAGIZ, yele=rgb('14101a'), ortu=rgb('1f4a56')), ifade=dict(bak=(.8 if t < T+2.3 or t > T+3.1 else -.7, .2)), bin=dict(pelerin=rgb('24605e'), ruz=.7), t=t) if X0 < 1500 else None
        tahtirevan(b, -d, KY_, 1., -1, d*.043+.4, g, t, 0., perde=.5, aortu=rgb('3a2a4a')); k = sm(t, kel('F03', 'bıraktı')-.2, kel('F03', 'bıraktı')+.1); bk = lerp(.75, -.15, k); bk = lerp(bk, .75, sm(t, Ty-.1, Ty+.2)); hz = babam(t); hz2 = sm(t, z_('F05')-.5, z_('F05')+.3); bk = lerp(bk, lerp(.55, -.95, sm(t, kel('F05', 'babasının')-.35, kel('F05', 'babasının'))), hz); ge = ln(t, T+.55, T+2.25); xm = lerp(-960, -262, 1-(1-ge)**1.6)-d; ym = donus_(t, T+2.20, .26); boydan(b, 'musa', xm, KY_+44, 1.02, ym if t < T+2.5 else -1, dict(bak=(bk, lerp(lerp(.35, .05, k), .30, hz)), kas=-.05+.1*hz, cat=.6, goz=.96*kirp_goz(t, T+2.35, T+3.6, Ty+.9)), faz=d*.05+(xm+960)*.021*(ge < 1), yur=max(g, .9*(ge > 0)*(1-sm(t, T+2.0, T+2.3))), t=t, kol1=((lerp(-34, -74, hz), lerp(74, 62, hz)), (lerp(22, -128, hz), lerp(128, 36, hz))), tut=(hz < .5, True), kol2=((50, lerp(70, 40, sm(t, T+2.3, T+2.7)*(1-hz2))), (lerp(56, 96, sm(t, T+2.3, T+2.7)*(1-hz2)), lerp(124, -4, sm(t, T+2.3, T+2.7)*(1-hz2)))))
        if t > Ty-.4: kn = sm(t, kel('F03', "Mehmed'e")-1.1, kel('F03', "Mehmed'e")-.1); Xm = lerp(-1500, -1090, kn)-F3E(t); s_e.sancak(b, Xm-60, KY_-20, .84, MEH, t, 1, h=30); atli(b, 'mehmed', Xm, KY_+6, .90, 1, t*6*(kn < 1), 1-kn if kn < 1 else 0, 0, at_=dict(col=AL, yele=SIYAH), ifade=dict(bak=(.85, .1), kas=.4, cat=-.3, goz=kirp_goz(t, Ty+1.8)), bin=dict(pelerin=kar(MEH, SIYAH, .3)), t=t)
    if t > a-.1: X = KVX+92*(t-a-1.05); dn = sm(t, kel('F03', "Schiltberger'i")-.25, kel('F03', "Schiltberger'i")+.15); kervan(b, t, X); tanik(b, t, X-1850, KY_, 1., dn)
    b.restore(); return cx, cy, z
# ---- F04: kervan küçülür, yolu dikiş olur; dikişten keten açılır; süslü yeşil yen
YOL = [(-160, 960), (260, 880), (620, 800), (900, 700), (1130, 610), (1290, 548), (1400, 512), (1480, 494)]          # ekranda: kervanın ufka gidişi
SAT = lambda i: 430+148*i                                                                  # satır aralığı
def T_pg(): return kel('F04', 'kronikler')-1.15                                            # keten dikişten açılır
_YZ = None
def yazi_yol():
    """Üç satırlık el yazısı (okunmaz): tek ip gibi sürer."""
    global _YZ
    if _YZ is None: _YZ = [P for i in range(3) for P in s_a.satir(400, 1600, SAT(i), 40+i, 1.5)]
    return _YZ
def yaz_ucu(t):
    """Yazının neresinde: (parça sayısı kesirli, uç noktası)."""
    P = yazi_yol(); L = [float(np.hypot(*np.diff(np.array(p, float), axis=0).T).sum()) for p in P]; G = [0.]+[.42*math.dist(P[k-1][-1], P[k][0]) for k in range(1, len(P))]; T, E = T_pg()+1.25, kel('F04', 'yazıldı')+.35; q = ln(t, T, E)*(sum(L)+sum(G))
    for k in range(len(P)):                                                                # sözler ve satırlar arasında iğne kalkar, yürür
        if q < G[k]: v = q/G[k]; v = v*v*(3-2*v); a, c = np.array(P[k-1][-1], float), np.array(P[k][0], float); return k, 0., a*(1-v)+c*v-[0, .10*G[k]*math.sin(math.pi*v)]
        q -= G[k]
        if q <= L[k] or k == len(P)-1: u = min(1, q/max(1, L[k])); return k, u, ornek(P[k], 60)[int(59*u)]
        q -= L[k]
def yen_kol(b, hx, hy, t, u=1.):
    """İğneyi tutan süslü yeşil yen: sırma şemseler, geniş manşet."""
    a = -.72; e = np.array([hx+196, hy+128]); om = np.array([hx+690, hy+900]); di = (e+om)/2+np.array([10, -40])
    b.save(); d = np.array([hx, hy])-e; d /= np.hypot(*d); igne(b, hx, hy, 330, math.atan2(d[0], -d[1]), 12, rgb('f0ead8'), h=112); T = rgb('d9a67e'); kol(b, [tuple(om), tuple(di), tuple(e)], 330, 150, MEH, 'kadife', 130, ten=T, els=3.6, manset=ALTIN, a=math.atan2(d[1], d[0])); Q = ornek([tuple(om), tuple(di), tuple(e)], 60)
    p = serit(Q[44:56], np.linspace(196, 172, 12)); b.parca(p, SAFRAN, 'sirma', 150, 20, 16, ol=.8); [b.parca(daire(*Q[50]+np.array([math.cos(q), math.sin(q)])*r_*46, 9), KIZIL, 'atlas', 160, 9, 8) for q, r_ in zip(np.linspace(-2.4, .8, 4)+0, (1.1, .4, .4, 1.1))]; b.kordon(p, KIZIL, 6, h=4); [gunes_(b, *Q[i], 48+4*j, ALTIN, kar(MEH, SIYAH, .35), 12, 150) for j, i in enumerate((35, 23, 11))]; [b.dikis(yol(serit_kenar_(Q[4:43], z*lerp(120, 90, .5))), ALTIN, 14, 9, 5, 1.) for z in (-1, 1)]; b.restore()
def _keten(b):
    """Kronik sayfası: keten, tezhipli yeşil kenar."""
    b.parca(dik(-300, -300, W+300, H+300, 2), rgb('eadcb8'), 'keten', 0, 1, 0, kal=.8, dokuH=.7); q = dik(120, 200, 1900, 900, 12); b.kordon(q, ALTIN, 9, h=4); b.kordon(dik(146, 226, 1874, 874, 8), MEH, 5, met=0)
    p = dik(100, 150, 1920, 340, 14); b.parca(p, rgb('1f6a48'), 'kadife', 10, 26, 12); b.kordon(p, ALTIN, 7, h=4); gunes_(b, 1010, 246, 72, ALTIN, KIZIL, 16, 22); [gunes_(b, 1010+k*x, 246, r, ALTIN, LACI, 12, 20) for k in (-1, 1) for x, r in ((200, 42), (400, 54), (600, 42), (790, 54))]
def dikis_yol(): return egri(YOL, False)
KETEN = isik_((-.55, -.66, .52), (1.18, 1.06, .88), (.34, .34, .38), (.10, .08, .06), [], (700, 300, 1700, ((255, 240, 204), (246, 220, 170), (190, 156, 116)), (0, .5, 1), .35), 1.0, ruz=.35)
def ufuk(b, t):
    """Yukarıdan bakan geniş ova: yol kıvrılıp ufka gider; kervan yol boyunca küçülür."""
    T = T_4(); bas(b, 'bhgok', _bh_gok, pay=170); bas(b, 'uf', _ufuk, pay=60); u = ln(t, T+.15, T_pg()+.55); X = [];
    q = skia.PathMeasure(dikis_yol(), False); L = q.getLength()
    for i, (tip, k) in enumerate((('t', 0), ('s', 0), ('s', 1), ('s', 2), ('d', 0), ('s', 1), ('d', 1), ('y', 0))):
        v = lerp(-.10, 1.02, u**.8)+.62*(1-u)**1.2*.55-i*lerp(.115, .012, u); 
        if not 0 < v < 1: continue
        o = q.getPosTan(L*v)[0]; s = lerp(.62, .045, sm(v)**.75); X.append((o.y(), tip, k, o.x(), s, i))
    st = skia.Path(); q.getSegment(0, L*max(0, min(1, lerp(-.10, 1.0, u**.8)-.10)), st, True); b.dikis(st, rgb('8a2a34'), 26, 15, 8, 1., 4)
    for y, tip, k, x, s, i in sorted(X):
        if tip == 't': atli(b, 'timur', x, y, s, 1, t*6, 1, 0, at_=dict(col=YAGIZ, yele=rgb('14101a'), ortu=rgb('1f4a56')), bin=dict(pelerin=rgb('24605e')), t=t)
        elif tip == 's': s_d.suvari(b, x, y, s*.9, 1, t*6+i, 1, 0, 0, t, k)
        elif tip == 'd': s_d.deve(b, x, y, s, 1, t*5+i, 1, t=t, tohum=k+3); yuk(b, x, y-300*s, s, k)
        else: boydan(b, 'schiltg', x, y, s*1.05, 1, dict(bak=(.6, 0)), faz=t*6, yur=1, t=t)
def _ufuk(b):
    for P, c, c2, s, h in (([(-80, 470), (400, 400), (900, 470), (1480, 480), (2000, 430)], '8fae9e', '7f9f94', 101, 4), ([(-80, 520), (500, 500), (1100, 512), (1480, 492), (2000, 520)], 'b4b466', '98a458', 102, 8), ([(-80, 640), (500, 600), (1100, 640), (2000, 610)], 'a8a850', '8c9c4c', 103, 12), ([(-80, 800), (600, 770), (1300, 830), (2000, 790)], 'b4b258', '94a04c', 104, 16)): q = tepe(b, P, rgb(c), h=h, kabH=20); tarla(b, q, P, s, rgb(c), rgb(c2), 13, 130, .85, .22)
    Q = ornek(YOL, 60); b.parca(serit(Q, np.linspace(150, 7, 60)), rgb('e4d2a0'), 'kece', 20, 20, 7); [agac(b, x, y, s, rgb('7c9450'), i+24) for i, (x, y, s) in enumerate(((380, 640, .55), (1560, 700, .75), (1750, 600, .5), (180, 560, .34), (900, 560, .3), (1720, 900, 1.2)))]
def sayfa4(b, t):
    """Keten sayfa: dikiş ilk satır olur, iğne yazmayı sürdürür. Önce yen görünmez, sonra kamera ona kayar."""
    T, a = T_pg(), kel('F04', 'kazananın')-.45; e = sm(t, a, a+1.1); z = lerp(1.32, 1.02, e); b.save(); i, u, p = yaz_ucu(t); cx = lerp(lerp(900, p[0]+90, .35), 1120, e); cy = lerp(lerp(560, p[1], .4), 590, e); kamera(b, cx, cy, z); bas(b, 'keten', _keten, 1.2, pay=290)
    P = yazi_yol(); [b.ip(egri(q, False), rgb('5a1a2a'), 9, 1., 4.2, .45) for q in P[:i]]; [[b.ip(daire(P[k][j][0], P[k][j][1]-32, 2.6), rgb('5a1a2a'), 5.4, 1., 3.2, .4) for j in range(2, len(P[k])-1, 5)] for k in range(i)]
    if u > .02 and t > T+1.25: Q = ornek(P[i], 60); b.ip(yol(Q[:max(2, int(60*u))]), rgb('5a1a2a'), 9, 1., 4.2, .45)
    k = ln(t, T+.55, T+1.25); k = k*k*(3-2*k); w = 8*abs(math.sin(t*15)) if T+1.25 < t < kel('F04', 'yazıldı')+.35 else 0; h = np.array([lerp(1760, p[0], k), lerp(760, p[1]-w, k)]); s1 = sm(t, kel('F04', 'yazıldı')+.35, kel('F04', 'yazıldı')+.8); h += s1*np.array([110, -90]); b.ip(egri([tuple(p), (p[0]+40*s1+14, p[1]+34-20*s1), (h[0]+30, h[1]+60)], False), rgb('8a2a34'), 6, 1., 5, .5) if k > .9 else None; yen_kol(b, h[0], h[1], t); b.restore(); return cx, cy, z
def sahne(t, S):
    b = Bez(S); T, T2, T3, T4, Tp = T0(), T_2(), T_3(), T_4(), T_pg()
    if t < T_ak():                                                                          # mızraklar yerden yükselir: parmaklık; aralarına gece dolar
        s_e.ip_sahne(b, t); f = Bez(S, saydam=True); cl = skia.Path(); n = 0; f.save()
        for i in range(-1, 9):
            u = sm(t, T+.30+.05*abs(i-3), T+.62+.05*abs(i-3)); X = 960+cubuk_x(i)*KZ
            if u > 0: cl.addRect(skia.Rect.MakeLTRB(X-113*u, -20, X+113*u, H+20)); n += 1
        cl.setFillType(skia.PathFillType.kWinding)
        if n: f.save(); f.kirp(cl); f1(f, t); f.restore()
        for i in range(8):
            a = T+.05*((i*3) % 8); u = ln(t, a, a+.30); y = lerp(1220, -520, 1-(1-u)**2); k = sm(t, T+.55, T_ak()); igne(f, 960+cubuk_x(i)*KZ+.0, y, 2400, 0, 48, kar(rgb('dfe3ea'), rgb('6b7388'), k), h=96) if u > 0 else None
        f.restore(); u = sm(t, T+.25, T_ak()); return ustune(b.dizi(), f), harman(s_e.IPL, SAFAK, u), None
    TK = T_kn()
    if t < TK: m = f1(b, t); return b, f1_isik2(t, m), None
    if t < TK+.95: u = ln(t, TK, TK+.95); q = konak(b, t); g = Bez(S); PARCA[0] = 1; f1(g, t); PARCA[0] = 3; return iki_kanat(b, g, sm(u)**.9, S, t, (0, 0, 0, *q)), harman(KIS_L, konak_isik(t, q), sm(u, .1, .9)), None
    if t < T2+.10: q = konak(b, t); return b, konak_isik(t, q), None
    if t < T2+1.05:                                                                         # kış sağdan yürür, Musa bütün hâlinde silinir (ortadan açılınca önce başı gidiyordu); tahtırevan yerinde kalır
        u = ln(t, T2+.10, T2+1.05); q = f2(b, t); g = Bez(S); qk = konak(g, t); X, Y = izgara(S); r = 800+2300*u*u*(3-2*u); m = 1-np.clip((np.hypot(X-2820, (Y-540)*.6)-r)/160+.5, 0, 1).astype(np.float32); m = (m*m*(3-2*m))[..., None]; return [np.where(m > .5, p, k) if i == 1 else (k*(1-m)+p*m+.5).astype(np.uint8) for i, (p, k) in enumerate(zip(b.dizi(), g.dizi()))], harman(konak_isik(t, qk), f2_isik(q), sm(u, .1, .9)), None
    if t < T3: q = f2(b, t); return b, f2_isik(q), None
    if t < T3+1.05:                                                                         # tersi: bahar iki yandan gelir, atlar tahtırevana yanaşır
        u = ln(t, T3, T3+1.05); q = f2(b, t); g = Bez(S); PARCA[0] = 1; f3(g, t); PARCA[0] = 3; return iki_kanat(b, g, 1-sm(u)**.9, S, t, q), harman(f2_isik(q), BAHAR, sm(u, .1, .9)), None
    if t < T4: f3(b, t); return b, BAHAR, None
    if t < T4+1.:                                                                           # tanıktan yükseliriz: yakın plan aşağı iner, ova açılır
        u = sm(t, T4+.24, T4+1.); b.save(); ufuk(b, t); b.restore(); es = 1-sm(t, T4, T4+.28); (lambda g: (f3(g, t), b.koy(g.resim(), 0, 0, S, es)))(Bez(S)) if es > .01 else None; f = Bez(S, saydam=True); k = u; f.save(); f.tasi(0, 1240*k); yer_on(f, t); f.restore(); return ustune(b.dizi(), f), BAHAR, None
    if t < Tp: ufuk(b, t); return b, BAHAR, None
    if t < Tp+.85:                                                                          # dikiş çizgisinden keten açılır
        u = ln(t, Tp, Tp+.85); ufuk(b, t); g = Bez(S); sayfa4(g, t); X, Y = izgara(S); Q = ornek(YOL, 200); yl = np.interp(X[0]/1., Q[:, 0], Q[:, 1])[None, :]; r = 1240*u*u; d = np.abs(Y-yl)+14*np.sin(X*.013)*min(1, r/200); m = cv2.GaussianBlur((d < r).astype(np.float32), (0, 0), 1.1*S)[..., None]; A = [np.where(m > .5, q, p) if i == 1 else (p*(1-m)+q*m+.5).astype(np.uint8) for i, (p, q) in enumerate(zip(b.dizi(), g.dizi()))]; kb = np.exp(-((d-r+20)/46)**2)*34*min(1, r/80); Gx, Gy = np.meshgrid(np.arange(X.shape[1], dtype=np.float32), np.arange(X.shape[0], dtype=np.float32)); return A, harman(BAHAR, KETEN, sm(u)), (Gx, Gy, (kb*S).astype(np.float32))
    sayfa4(b, t); return b, KETEN, None
def yer_on(f, t):
    """F03'ün son karesi, ön katman: tanık ve yer (gök yok)."""
    cx, cy, z = f3_kam(min(t, T_4()+.02)); a = T_kv(); f.save(); kamera(f, cx, cy, z); gen(f, 'bhyer', _bh_yer, 5400, 900, .7, -1700, 388); X = KVX+92*(t-a-1.05); f.save(); f.kirp(dik(cx-1200, -400, cx+1400, 1500)); s_d.deve(f, X-1360, KY_+8, .92, 1, t*4.+1, 1., col=rgb('b98650'), t=t, tohum=4); yuk(f, X-1360, KY_-300, 1., 1); tanik(f, t, X-1850, KY_, 1., 1.); f.restore(); f.restore()
def iki_kanat(b, g, u, S, t, q):
    """g'nin iki yarısı tahtırevanın ortasından perde gibi açılır (u 0-1), altında b durur; tahtırevanın kutusu hep b'den, en üstte."""
    cx, cy, z = q[3:]; X = (0-cx)*z+960; A = b.dizi(); G = g.dizi(); w = A[0].shape[1]; x0 = int(round(X*S)); d = int(round(u*(max(X, W-X)+90)*S)); o = [a.copy() for a in A]
    for p, k in zip(o, G):
        if x0-d > 0: p[:, :x0-d] = k[:, d:x0]
        if x0+d < w: p[:, x0+d:] = k[:, x0:w-d]
    f = Bez(S, saydam=True)
    if 0 < u < 1:                                                                          # kanatların sırma kenarı ve kıvrımı
        for k in (-1, 1): e = X+k*d/S; Y = np.linspace(-40, H+40, 14); P = [(e+k*(5+5*math.sin(y*.012+t*6)), y) for y in Y]; f.parca(serit(ornek(P, 60), 26), rgb('7a5a8a') if t < T_2()+3 else rgb('8fa262'), 'atlas', 60, 13, 12); [f.kivrim([(e+k*(40+34*i), -20), (e+k*(46+38*i), H+20)], 20, 12*math.sin(math.pi*min(1, u*1.6))) for i in range(3)]; f.kordon(egri(P, False), ALTIN, 7, h=6)
    o = ustune(o, f); m = arka_ciz(lambda c: (c.translate(W/2, H/2), c.scale(z, z), c.translate(-cx, KY_-cy), c.drawPath(egri([(-192, -390, 's'), (-120, -430), (0, -462), (120, -430), (192, -390, 's'), (190, -366, 's'), (166, -360, 's'), (168, -88, 's'), (-168, -88, 's'), (-166, -360, 's'), (-190, -366, 's')]), skia.Paint(AntiAlias=True, Color=skia.ColorWHITE))), S)[:A[0].shape[0], :w, 0:1]
    return [np.where(m > .5, a, p) if i == 1 else (p*(1-m)+a*m+.5).astype(np.uint8) for i, (p, a) in enumerate(zip(o, A))]
kare = kareci(sahne)
def olay():
    T, (a1, a2, a3) = T0(), T_kat()
    return [(T, 'mızraklar yerden çıkar', .9, .6), (T+.55, 'demir parmaklık', .7, .5), (T_muh()-.2, 'fener gıcırtısı', .4, .6), (kel('F01', 'başka')-.1, 'perde iner', .5, .9), (T_ata(), 'tahtırevan gıcırtısı, at adımı', .5, 3.4), (T_2()+.1, 'kar rüzgârı', .5, 5.), (a1, 'kumaş katlanır', .5, .6), (kel('F02', 'öldü')-.05, 'fener söner', .8, .5), (a3, 'kuşak yastığa', .5, .4), (kel('F02', 'eliyle'), 'perde iner', .5, .5), (T_3(), 'bahar kuşu', .4, 3.), (T_3()+.4, 'süvari geçişi', .5, 3.), (T_yol(), 'tahtırevan gıcırtısı, at adımı', .4, 2.), (T_kv()+.6, 'kervan çanı', .6, 4.6), (T_pg(), 'keten açılır', .6, .8), (T_pg()+1.25, 'iğne diker', .5, 3.8), (kel('F04', 'yazıldı')+.35, 'ip gerilir', .5, .5)]
__all__ = [n for n in globals() if not n.startswith('__')]
