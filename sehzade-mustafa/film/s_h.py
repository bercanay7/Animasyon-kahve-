"""H: Üçüncü kaşık. I: Oğlum. Renk yok; yalnız mürekkep."""
from ortak import *
import ortak
from s_b import yazar, KISI, GIY
from s_a import zemin, yatay, tutulan, KAS, _yakin, _masa
import s_g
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
# ---- H03: defter
def _defter(b):
    sakla(b, 'masa', _masa); b.yika(tum(), MUREKKEP, .3); b.save(); b.tasi(18, 26); b.yika(dik(300, 90, 1620, 1000, 10), SEPYA, .7, 20); b.restore(); d = dik(290, 74, 1630, 990, 14); b.boya(d, rgb('5a3a34')); b.kontur(d, 6, en=90); p = egri([(320, 96, 's'), (640, 84), (956, 110, 's'), (956, 978, 's'), (640, 956), (320, 966, 's')]); q = egri([(1600, 96, 's'), (1280, 84), (962, 110, 's'), (962, 978, 's'), (1280, 956), (1600, 966, 's')]); [(b.boya(o, rgb('e6d8b8')), b.kontur(o, 4, SEPYA, en=80)) for o in (p, q)]; b.yika(dik(900, 100, 1020, 980), SEPYA, .45, 26)
    for j in range(11): yaziz(b, 380, 880-(70 if j % 4 == 0 else 0), 170+70*j, 20, 230+j, 1., rgb('5a4a3c'), .7)
    for j in range(5): yaziz(b, 1050, 1530-(120 if j == 0 else 0), 190+84*j, 25, 250+j, 1., MUREKKEP, .92)
def defter(t, S):
    a, n, h = s0('H03')-1., kel('H03', 'Yanına')+.2, kel('H03', 'Hazinede'); e = s1('H03'); b = Tuval(S); z = sm(t, a+1, h+.5); b.save(); kamera(b, lerp(960, 1230, z), lerp(540, 690, z), lerp(1.0, 1.62, z)); sakla(b, 'defter', _defter, 1.7); u = ln(t, n, h+1.); uc = None
    b.save(); b.tasi(1300, 740); b.don(-.10); b.tasi(-1300, -740); uc = yaziz(b, 1120, 1480, 740, 34, 262, min(1, u*1.0), rgb('7c1a1c'), .95) if u > 0 else (1480, 740); b.restore(); g = sm(t, n-.7, n-.1)*(1-sm(t, h+1.1, h+2.))
    if g > 0: b.save(); b.tasi(0, 560*(1-g)); dx, dy = uc[0]-1300, uc[1]-740; el_yazan(b, 1300+dx*.995+dy*.1, 740+dy-dx*.1+3*math.sin(t*17), 1.1, rgb('5d5346'), None, KUM, KISI['gor']['ten'], kol=((800, 640), (380, 300))); b.restore()
    b.restore(); return b, dict(isik=1230, doy=.22)
# ---- H04: bohçanın üstündeki el
def _sandikd(b): b.boya(tum(), rgb('4a3a3c')); b.desen(tum(), karanfil(rgb('6e5046'), rgb('4f5a48')), 0, 0, 2.); b.yika(tum(), MUREKKEP, .4); q = dik(-100, 800, W+100, H+100); b.boya(q, kar(NAR, MUREKKEP, .3)); b.kontur(q, 5, en=90)
def bohca(t, S):
    a, e = s0('H04')-1., s1('H04'); b1 = kel('H04', 'Belki de'); df = kel('H04', 'Defter'); b = Tuval(S); b.save(); kamera(b, 960, 560, 1.0+.07*sm(t, a, e+1)); sakla(b, 'sandikd', _sandikd, 1.1); cl = sm(t, df+.3, df+1.7)**1.4; rn = sm(t, b1-.5, b1+2.)*(1-sm(t, df, df+1.4))
    th = 1.74*cl; ty = 560-380*math.cos(th); tx = 30*math.sin(th); kp = egri([(420-tx, 560, 's'), (1500+tx, 560, 's'), (1530+tx, ty, 's'), (390-tx, ty, 's')])
    def kapak():
        b.boya(kp, kar(rgb('7a4a2e'), MUREKKEP, .25*math.cos(th) if th < 1.57 else 0)); b.kontur(kp, 7, en=90); m = egri([(470, 560+(ty-560)*.12, 's'), (1450, 560+(ty-560)*.12, 's'), (1470, 560+(ty-560)*.86, 's'), (450, 560+(ty-560)*.86, 's')]); b.altin(m, .8, 6)
    if th < 1.25: kapak()
    ar = egri([(380, 620, 's'), (1540, 620, 's'), (1500, 560, 's'), (420, 560, 's')]); b.boya(ar, rgb('2a1f1c')); b.kontur(ar, 5)
    b.save(); b.kirp(dik(-200, -200, W+200, 622)); b.tasi(0, 215*sm(cl, .05, .62))
    p = egri([(590, 640), (560, 590), (610, 530), (760, 470), (900, 432), (960, 426), (1020, 432), (1160, 470), (1310, 530), (1360, 590), (1330, 640)]); b.boya(p, LAL); b.desen(p, cintemani(LAL), 560, 420, .9); b.yika(egri([(560, 610), (960, 570), (1360, 610), (1360, 680), (560, 680)]), MUREKKEP, .4, 14); b.kontur(p, 5, en=70)
    [kivrim(b, q_, 4.4) for q_ in ([(930, 436), (800, 500), (620, 590)], [(945, 440), (880, 520), (800, 640)], [(960, 442), (958, 540), (964, 640)], [(976, 440), (1040, 520), (1120, 640)], [(990, 436), (1120, 500), (1300, 590)])]
    for yn in (-1, 1): ku_ = egri([(960, 430, 's'), (960+60*yn, 384), (960+150*yn, 352), (960+236*yn, 372, 's'), (960+176*yn, 404), (960+92*yn, 436)]); b.boya(ku_, LAL); b.desen(ku_, cintemani(LAL), 560, 420, .9); b.kontur(ku_, 4.6, en=40); kivrim(b, [(960+20*yn, 424), (960+96*yn, 394), (960+190*yn, 376)], 3.6)
    nb = egri([(916, 426), (930, 398), (962, 390), (994, 400), (1006, 428), (990, 454), (958, 460), (928, 450)]); b.boya(nb, kar(LAL, MUREKKEP, .12)); b.kontur(nb, 4.6); [kivrim(b, [(936+18*k_, 404), (940+16*k_, 428), (938+18*k_, 450)], 3) for k_ in range(3)]
    b.restore()
    hy = 372-130*sm(t, df-.5, df+.5)+4*math.sin(t*1.2); hx = lerp(2000, 1060, sm(t, a+.2, a+1.6))+900*sm(t, df+.1, df+1.3); yatay(b, hx, hy, 1.9, -1, KISI['babay'].get('renk', LAL) if 0 else GIY['babay'][0], GIY['babay'][1]() if callable(GIY['babay'][1]) else GIY['babay'][1], KUM, KISI['babay']['ten'], 'dur', a=.10)
    g = egri([(360, 620, 's'), (1560, 620, 's'), (1530, 960, 's'), (390, 960, 's')]); b.boya(g, rgb('7a4a2e')); b.kontur(g, 7, en=90); [(b.boya(o, rgb('a8743c')), b.kontur(o, 4)) for o in (dik(440, 680, 900, 900), dik(1020, 680, 1480, 900))]; b.altin(dik(930, 610, 990, 720)); b.kontur(dik(930, 610, 990, 720), 4); [b.altin(daire(x, y, 9)) for x in (400, 1520) for y in (660, 920)]
    if th >= 1.25: kapak()
    b.restore(); return b, dict(isik=960, doy=.08+.62*rn)
# ---- H05: küçük kaşık
def kucuk(t, S):
    """Mehmed sofrada. Sonra rengi çekilir, yeri çıplak kâğıt kalır; kaşık sinide durur."""
    a, e = s0('H05'), s1('H05'); k = kel('H05', 'öldürdüler'); gi = sm(t, k-.5, k+1.7); z = sm(t, k+.8, e+2.4); b = Tuval(S); b.save(); kamera(b, lerp(960, 1010, z), lerp(520, 800, z), lerp(1.0, 1.42, z)); sakla(b, 'kucukm', _kucukm, 1.45); ys = sal(t, a-.4, a+1.7); wg = lambda q: q
    if gi < 1: b.kat(1-gi); kisi(b, 980, 560+nef(t)*.9, 1.34, -1, 'torun', dict(bak=(.2, lerp(.55, -.15, sm(t, a+1.4, a+2.2))), gul=.3*(1-sm(t, k-1.2, k)), goz=goz_kirp(t, 6, 3.1)), egil=.25+.5*ys, sag=dict(b=(lerp(60, 96, ys), lerp(420, 300, ys)), a=-.3, p='dur'), golge=(0, 20, .45, 26)); b.restore()
    if gi > 0: b.yika(daire(980, 700, 300, 330), rgb('efe7d6'), .55*math.sin(min(1, gi*1.1)*math.pi*.5)*(1-.45*sm(gi, .6, 1)), 60)
    sini(b, 960, 1010, 900, 170); kase(b, 800, 960, 1.05); buhar(b, 800, 900, t, .55*(1-gi), 170, c=rgb('e6dcc6')); x, y, r, s = 1090, 1000, math.pi+.10, .80; b.yika(firca([(x-110, y-2), (x+20, y+14), (x+90, y+22)], 20, bas=(.6, 1., .5, .2)), SEPYA, .5, 8); kasik(b, x, y, r, s*1.2); b.restore(); return b, dict(isik=960, doy=lerp(.30, .06, gi))
def _kucukm(b): b.boya(tum(), rgb('a9a294')); d = dik(-300, -300, W+300, H+300); b.desen(d, karanfil(rgb('8a7f74'), rgb('7f8676')), 0, 0, 1.7, a=.6); b.yika(d, MUREKKEP, .12); k = dik(-300, 860, W+300, H+300); b.boya(k, rgb('8a7a70')); b.kontur(k, 5, en=90)
# ---- H06: sofrada bir kişi
def _odab(b): zemin(b, 0., 0., 0)
KISI['babae'] = dict(KISI['babay'], sac=rgb('e2ddd2'), tel=rgb('8f887e'), yas=1.5, zayif=1.25, goz=rgb('5a5248')); GIY['babae'] = GIY['babay']
def yalniz(t, S):
    """Yaşlı adam önündeki kaşığa bakar; sonra öbürlerine. Kadraj açılır, yanında kimse yoktur."""
    a, g = s0('H06'), kel('H06', 'Şimdi'); e = s0('H07')-1.0; b = Tuval(S); u = sm(t, g+.2, e); k1, k2, k3 = sm(t, a-2.6, a-1.4), sm(t, a+.3, a+1.3), sm(t, g+.4, g+2.2); b.save(); kamera(b, lerp(600, 960, u), lerp(530, 540, u), lerp(1.72+.05*sm(t, a-3, g), 1.0, u)); sakla(b, 'odab', _odab, 1.75)
    kisi(b, 430, 440+nef(t)*.9, .98, 1, 'babae', dict(bak=(lerp(lerp(.15, .75, k1), .95, k2)*(1-.55*k3), lerp(lerp(.9, .6, k1), .35, k2)*(1-k3)+.95*k3), huz=1.5+.6*k2, gul=-1.2-1.0*k2, kas=-.4, cat=.1, agiz=.07*k2*(1-k3), goz=lerp(.82, .20, k3)*(1-.9*sal(t, a+1.0, a+2.0, 1))*goz_kirp(t, 2, 5.6)), egil=lerp(.9, .5, k2)+1.2*k3+.05*k2*math.sin(t*7.), sag=dict(b=(120, 492), a=.25, p='dur'), golge=(46, 26, .42, 24)); sini(b, 960, 985, 800, 130); kase(b, 930, 925, 1.05); [(b.yika(firca([(x-90, y+6), (x, y+20), (x+70, y+24)], 24, uc=(.4, .2)), SEPYA, .5, 8), kasik(b, x, y, r, 1.05)) for x, y, r in ((500, 958, math.pi+.05), (1010, 1030, .0), (1420, 965, .12))]; b.restore(); return b, dict(isik=500, doy=.07)
# ---- H07-H08: kitap. Kül rengi odada tek renk, sayfadaki küçük resim
from s_c import elop
def _masa2(b): b.boya(tum(), rgb('6a6460')); d = dik(-100, -100, W+100, H+100); b.desen(d, saz(rgb('8f8878'), rgb('7a6a66')), 0, 0, 2.2); b.yika(d, MUREKKEP, .35)
def kitapr(t, S):
    """Yaprağı o çevirir. Parmağı resme uzanır, değmeden durur."""
    a, h, e = s0('H07'), s0('H08'), s0('I01')-1.; b = Tuval(S); z = lerp(.98, 1.22, sm(t, a+1.5, e)); cx, cy = 960, 560; b.save(); kamera(b, cx, cy, z); sakla(b, 'masa3', _masa2, 1.25); R = (600, 190, 1320, 800)
    for q, c in ((dik(250, 50, 1670, 1060, 14), rgb('5a3a34')), (dik(272, 62, 1648, 1046, 8), rgb('ddd0b4'))): b.boya(q, c); b.kontur(q, 5)
    p = dik(296, 70, 1624, 1034, 4); b.boya(p, rgb('efe4ca')); [yaziz(b, 420, 1500, y, 24, 401+i, 1., rgb('5a4a3c'), .75) for i, y in enumerate((130, 880, 950))]; x0, y0, x1, y1 = R; b.altin(dik(x0-16, y0-16, x1+16, y1+16), 1., 12); b.save(); b.kirp(dik(*R)); k = ('elop_r', b.S)
    if k not in SAK: q = elop(s1('C03')+.4, S); SAK[k] = [i.withDefaultMipmaps() for i in q[0].resim()[:1]]+[q[0].yu[1].makeImageSnapshot().withDefaultMipmaps()]
    b.boya(dik(*R), rgb('b4402c')); b.save(); b.tasi(x0-210, y0+96); b.olc(.56); b.koy(SAK[k], 0, 0, S); b.restore(); dg = dik(x0, y0, x1, y0+150); b.altin(dg, .9); [cadir(b, x, y0+152, .42*s, c, tepe=True) for x, s, c in ((670, .8, GOK), (820, 1., LAL), (960, 1.3, ZUMRUT), (1110, 1., SAFRAN), (1250, .8, LILA))]; b.restore(); b.tel(dik(x0-4, y0-4, x1+4, y1+4), MUREKKEP, 4); b.tel(dik(x0-26, y0-26, x1+26, y1+26), LACIVERT, 3.4)
    u = sm(t, a-.7, a+1.5)                                                                 # çevrilen yaprak
    if u < 1: w = math.cos(u*math.pi); xa = 296; xb = 296+1328*w; kv = 70*math.sin(u*math.pi); q = egri([(xa, 70, 's'), ((xa+xb)/2, 70-kv*1.1), (xb, 70-kv, 's'), (xb, 1034-kv, 's'), ((xa+xb)/2, 1034-kv*.6), (xa, 1034, 's')]); b.boya(q, rgb('e6dabd')); b.yika(q, SEPYA, .28*math.sin(u*math.pi)); b.kontur(q, 4); ([yaziz(b, xa+80*w, xb-90*w, 170+92*i-kv*.5, 24*max(.2, w), 420+i, 1., rgb('5a4a3c'), .7) for i in range(9)] if w > .25 else None)
    g = sm(t, a-1.3, a-.6); uz = sm(t, h-1.6, h+.6); ge = sm(t, e-1.5, e+.2); hx, hy = (lerp(1500, 620, sm(t, a-.6, a+1.1)), lerp(760, 690, sm(t, a-.6, a+1.1))) if t < a+1.6 else (lerp(2020, 1372, uz)+560*ge, lerp(1330, 640, uz)+560*ge); g *= 1-sm(t, a+.9, a+1.5) if t < a+1.6 else 1.; tr = 2.2*math.sin(t*11)+1.4*math.sin(t*17); xg = 700*(1-g)
    b.save(); b.tasi(hx+xg, hy+tr*.7+.5*xg); b.don(.30); b.olc(-1.55, 1.55); yen(b, (-620, 120), (-330, 70), (-104, 2), 168, 84, GIY['babay'][0], GIY['babay'][1]() if callable(GIY['babay'][1]) else GIY['babay'][1], .95, tohum=6, kol_agzi=KUM); el(b, -112, 0, 0, 1.0, 'uzat', 1, KISI['babay']['ten']); b.restore(); b.restore()
    sx = lambda X: 960+(X-cx)*z; sy = lambda Y_: 540+(Y_-cy)*z; ren = sm(u, .55, 1.); return b, dict(isik=sx(960), doy=.10, yerel=(sx((x0+x1)/2), sy((y0+y1)/2), (x1-x0)/2*z*1.02, (y1-y0)/2*z*1.02, lerp(.10, .95, ren)))
# ---- I01: kirasını ödeyemeyen anne
def _sokak(b):
    b.boya(tum(), rgb('d9ccb0')); d = dik(-100, -100, W+100, 900); b.boya(d, rgb('cdbd9c')); r = rg(231); [b.tel(dik(float(x), float(y), float(x)+110, float(y)+46, 8), SEPYA, 3, .30) for x, y in zip(r.uniform(-60, 1900, 46), r.uniform(-40, 850, 46))]; sc = egri([(980, 96, 's'), (1320, 28), (1660, 96, 's'), (1680, 132, 's'), (960, 132, 's')]); b.boya(sc, rgb('a8705a')); b.kontur(sc, 6, en=70); [kivrim(b, [(1010+66*i, 92-4*math.sin(i)), (1006+66*i, 130)], 3) for i in range(10)]
    q = kemer(1060, 1580, 190, 910, .42); b.boya(q, rgb('b9a684')); b.kontur(q, 7, en=90); k = kemer(1108, 1532, 244, 910, .42); b.boya(k, rgb('8a6a4a')); b.save(); b.kirp(k); [kivrim(b, [(1108+46*i, 240), (1110+46*i, 560), (1107+46*i, 910)], 2.6, a=.4) for i in range(1, 9)]; [(b.boya(dik(1108, y, 1532, y+30), rgb('6e5138')), b.kontur(dik(1108, y, 1532, y+30), 3.4, en=70)) for y in (430, 760)]; [b.boya(daire(1136+46*i, y+15, 6), rgb('3a2e28')) for i in range(9) for y in (430, 760)]; b.restore(); b.kontur(k, 7, en=90); b.hat(firca([(1320, 240), (1322, 910)], 7, uc=(1, 1), us=.05), rgb('3a2e28')); [(b.boya(daire(x, 604, 13), rgb('6a5a50')), b.tel(daire(x, 632, 22, 26), rgb('3a2e28'), 7)) for x in (1280, 1362)]
    q = dik(-100, 900, W+100, H+100); b.boya(q, rgb('b9a67e')); b.kontur(q, 5, en=90); es = dik(1040, 884, 1600, 926, 5); b.boya(es, rgb('c9bda4')); b.kontur(es, 5, en=70)
def kira(t, S):
    a, e = s0('I01')-1., s1('I01'); k = kel('I01', 'Evinin'); b = Tuval(S); b.save(); kamera(b, 900, 540, 1.0+.06*sm(t, a, e+1)); sakla(b, 'sokak', _sokak, 1.1); g = sm(t, k-.4, k+.3); tr = sm(t, k+.5, k+1.1)
    kisi(b, 700, 470+nef(t), 1.3, 1, 'annei', dict(bak=(.7, lerp(.2, .7, g)), huz=.9, gul=-.4, goz=goz_kirp(t, 3)), egil=.5, sag=dict(b=(lerp(60, 270, g), lerp(500, 236, g)), a=-.1, p='tut'), alt='ayak', golge=(-40, 28, .4, 28)); cx, cy = 700+1.3*352-98, 470+1.3*256+6
    if g > .2: p = egri([(cx-34, cy-26), (cx+30, cy-30), (cx+44, cy+40+30*tr), (cx+22, cy+96+20*tr), (cx-30, cy+92+24*tr), (cx-48, cy+36)]) ; b.boya(p, rgb('6a5a50')); b.kontur(p, 4.5); kivrim(b, [(cx-26, cy-6), (cx+2, cy+4), (cx+32, cy-8)], 5); [kivrim(b, [(cx-20+16*i, cy+10), (cx-22+18*i, cy+80)], 3) for i in range(3)]; (b.boya(egri([(cx-22, cy+94), (cx+18, cy+96), (cx+26, cy+132+14*tr), (cx-24, cy+134+14*tr)]), rgb('cbbfa8'), tr), b.kontur(egri([(cx-22, cy+94), (cx+18, cy+96), (cx+26, cy+132+14*tr), (cx-24, cy+134+14*tr)]), 3.4)) if tr > .3 else None
    yatay(b, lerp(2300, 1330, sm(t, k-.9, k-.1)), 830+6*math.sin(t*2), 1.7, -1, rgb('5d5346'), None, KUM, KISI['gor']['ten'], 'ver'); b.restore(); return b, dict(isik=500, doy=.08)
# ---- I02-I03: iki kâğıt, bir söz
def _masai(b): b.boya(tum(), rgb('4a3e3a')); b.desen(tum(), altigen(rgb('5a4c46'), rgb('665650'), rgb('5a3a36')), 0, 0, 2.2, a=.7); b.yika(tum(), MUREKKEP, .25)
def gen(m, boy, font='EBGaramond_500Medium.ttf'): yazi(Tuval(.05), 'a', 0, 0, boy, a=0.); f = ortak._YF[(font, boy)]; return sum(f.getWidths(f.textToGlyphs(m)))
def oglum(t, S):
    """Solda genç babanın mektubu, sağda yaşlı padişahın buyruğu. İkisinde de aynı söz; üst üste gelir."""
    a = s0('I02')-.9; o1, o2 = kel('I02', 'Merhum'), kel('I02', 'oğlum'); g, e = s0('I03'), s0('I04')-.8; m3 = kel('I03', 'Merhum'); b = Tuval(S); ay = sm(t, g-1.0, g+.2); bi = sm(t, m3+.4, m3+2.1); b.save(); kamera(b, 960, 540, lerp(1.0, 1.14, bi)+.035*ln(t, a, e+1)); sakla(b, 'masai', _masai, 1.25); X = lerp(960, 1400, ay)-58*bi; XL = lerp(-500, 520, ay)+58*bi; gel = sm(t, a-.2, a+1.); yy = lerp(1160, 0, gel); BY = 76; u = ln(t, a+.8, o1-.1); so = 1-sm(t, m3-.25, m3+.55)
    if ay > 0: kagit(b, XL, 540, 800, 940, -.02, rgb('f4e6c8'), altin_=True); [yaziz(b, XL-310, XL+310-(80 if i == 0 else 0), 200+90*i, 24, 310+i, 1., rgb('5a4a3c'), .6) for i in (0, 1, 2, 6, 7)]
    kagit(b, X, 540+yy, 800, 940, .02, rgb('e9dcc0'), altin_=False); [yaziz(b, X-310, X+310-(80 if i == 0 else 0), 200+90*i+yy, 24, 320+i, min(1, max(0, u*5-j)), rgb('5a4a3c'), .6) for j, i in enumerate((0, 1, 2, 6, 7)) if u*5 > j]; w_ = gen('oğlum', BY)
    def satir(xo, on, v1, v2, son=None, vs=0., so2=1.):                                            # "on" + oğlum; oğlum ayrı çizilir ki yerinden kalkabilsin
        wo = gen(on+' ', BY); x0 = xo-(wo+w_)/2; (yazi(b, on, x0, 560, BY, v1, so, orta=False, renk_=MUREKKEP) if v1 > 0 and so > .01 else None); (yazi(b, son, xo, 654, BY*.72, vs, so, renk_=MUREKKEP) if son and vs > 0 and so > .01 else None); xs, hh = lerp(x0+wo, 960-w_*.85, bi), lerp(560, 575, bi)
        if v2 > 0 and so2 > .01: b.save(); b.tasi(xs, hh); b.olc(lerp(1., 1.7, bi)); yazi(b, 'oğlum', 0, 0, BY, v2, so2, orta=False, renk_=NAR); b.restore()
    if t > o1: satir(X, 'Merhum', ln(t, o1, o1+.7), ln(t, o2-.05, o2+.6), 'Sultan Mustafa', ln(t, o2+.5, o2+1.5))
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
    g1, g2, y = MV[k]; b.boya(tum(), g1, ton=(0, -50, 0, 560, g2)); dag(b, 51, 420, 60, kar(g1, rgb('8f8f9a'), .35), g2, 900, 1.2); kb = egri([(1290, 400, 's'), (1302, 300), (1400, 214), (1540, 190), (1680, 214), (1778, 300), (1790, 400, 's')]); b.boya(kb, rgb('9aa6ac')); [kivrim(b, [(1540+62*i, 206+6*abs(i)**1.6), (1540+74*i, 400)], 3, a=.45) for i in range(-3, 4)]; b.kontur(kb, 6, en=70); gv = dik(1262, 396, 1818, 740); b.boya(gv, rgb('cdbf9f')); r = rg(5); [b.tel(dik(float(x), float(z), float(x)+80, float(z)+34, 4), SEPYA, 2.6, .3) for x, z in zip(r.uniform(1262, 1730, 34), r.uniform(400, 700, 34))]; b.kontur(gv, 6, en=80); sc = dik(1244, 384, 1836, 416, 4); b.boya(sc, rgb('b9a684')); b.kontur(sc, 5, en=70); [(b.boya(q, rgb('8a7a66')), b.kontur(q, 5, en=50)) for q in (kemer(1330, 1420, 470, 620, .5), kemer(1660, 1750, 470, 620, .5), kemer(1480, 1600, 500, 738, .5))]
    dv = dik(-100, 600, 1262, 744); b.boya(dv, rgb('c0b294')); b.kontur(dv, 5, en=90); ds = dik(-100, 584, 1262, 614); b.boya(ds, rgb('a8806a')); b.kontur(ds, 5, en=80); z = dik(-100, 738, W+100, H+100); b.boya(z, y, ton=(0, 738, 0, 1080, kar(y, SEPYA, .2))); b.kontur(dik(-100, 736, W+100, H+200), 5, en=90); r = rg(6); [ot_(b, float(x), float(v), 1.1, r) for x, v in zip(r.uniform(0, 1900, 46), r.uniform(780, 1060, 46))] if k != 3 else None; b.yika(daire(930, 960, 130, 26), SEPYA, .45, 10)
    py = dik(330, 880, 690, 922, 6); b.boya(py, rgb('c9bda4')); b.kontur(py, 5.5, en=70); [(b.boya(dik(x, 920, x+46, 985), rgb('b0a48c')), b.kontur(dik(x, 920, x+46, 985), 5, en=50)) for x in (360, 614)]
def avlu(t, S):
    """Bir fidan diker. Mevsimler döner; ağaç büyür, kadın küçülür. Bir bahar ağaç çiçek açar, peyke boştur."""
    a, e = s0('I04')-.8, s0('J01')-.9; b = Tuval(S); dk = a+2.6; N = 9; E2 = e-4.2; D = (E2-dk)/N; q = max(0., min(N, (t-dk)/D)); i = int(min(N-1, q)) if t < E2 else N; f = q-int(q) if t < E2 else 0.; son = sm(t, E2-.5, E2+1.2); yas = min(1., q/N); cz = sm(t, E2, E2+2.6)
    ms = lambda j: (j % 4) if j < N else 0; b.save(); kamera(b, lerp(900, 1000, yas), lerp(600, 530, yas), lerp(1.14, 1.0, yas)); sakla(b, 'avlu%d' % ms(i), lambda q_: _avlut(q_, ms(i)), 1.16); gc = sm(f, .70, 1.) if i < N else 0.
    if gc > 0: b.kat(gc); sakla(b, 'avlu%d' % ms(i+1), lambda q_: _avlut(q_, ms(i+1)), 1.16); b.restore()
    m = ms(i) if gc < .5 else ms(i+1); G = lerp(.10, 1., (yas**.8)); ol = lerp(.34, 1.40, yas**.9); b.save(); b.tasi(930, 958); b.olc(ol); UC = []; r = rg(173)
    for p0, mm, p1, w, d, t0 in FID:
        v = ln(G, t0*1.1, t0*1.1+.22)
        if v <= 0: continue
        sw = 2.6*d*math.sin(t*1.3+d); Q = ornek([(p0[0]+sw*.7, p0[1]), (mm[0]+sw*.85, mm[1]), (p1[0]+sw, p1[1])], 12); n = max(2, int(12*v)); b.hat(serit(Q[:n], np.linspace(w, w*.66, 12)[:n]*lerp(.5, 1., yas)), rgb('4a3a30')); (UC.append((*Q[n-1], t0, d)) if d >= 2 or yas < .3 else None)
    for j, (x, y, t0, d) in enumerate(UC):
        for z in range(3):
            dx, dy, s = float(r.normal(0, 24)), float(r.normal(0, 20)), float(r.uniform(11, 21)); c1, c2, al = [(rgb('a3ad86'), rgb('c3c89c'), .9), (rgb('7f8f68'), rgb('98a67c'), .95), (rgb('b9835a'), rgb('cfa070'), .9), (None, None, 0)][m]
            if son > 0: g = yay_(ln(cz, .5*(j % 11)/11, .5*(j % 11)/11+.35), 1.1); ([b.boya(daire(x+dx+s*.6*math.cos(o*1.257+j), y+dy+s*.6*math.sin(o*1.257+j), s*.55*g), [rgb('e9a9a4'), rgb('f0c0b8'), rgb('dd8f8e')][(j+z) % 3]) for o in range(5)], b.boya(daire(x+dx, y+dy, s*.24*g), rgb('a84a48'))) if g > .03 else None
            elif c1: b.boya(daire(x+dx, y+dy, s*lerp(.6, 1., yas), s*.7), c1 if (j+z) % 2 else c2, al*(1-sm(t, E2-.7, E2-.1)))
    b.restore()
    if m == 3 or (i < N and ms(i) == 3): al = (1-gc) if ms(i) == 3 else gc; r2 = rg(9); [b.boya(daire((x+30*math.sin(t+x)) % 1960-20, (z+110*t) % 1120-20, float(w)), rgb('f4f2ea'), al) for x, z, w in zip(r2.uniform(0, 1960, 90), r2.uniform(0, 1120, 90), r2.uniform(2.5, 6, 90))]
    if son > 0: r3 = rg(12); [(b.save(), b.tasi((float(x)+120*((t-E2)*.3+float(p))+40*math.sin(t*1.2+x)) % 1900, 260+(float(y)+90*(t-E2)) % 760), b.don(t*1.5+x), b.boya(egri([(-9, 0), (0, -6), (10, 0), (0, 6)]), rgb('e9a9a4'), sm(t, E2+1., E2+2.4)), b.restore()) for x, y, p in zip(r3.uniform(300, 1500, 34), r3.uniform(0, 760, 34), r3.random(34))]
    va = 1-sm(t, E2-D*.55, E2-.1)                                                          # kadın
    if va > 0:
        b.kat(va); ot = sm(t, dk-.5, dk+.7); ks = 'annei' if yas < .45 else 'anney'; sc = lerp(.66, .56, yas); ey = sal(t, a-.5, dk-.2)
        if ot < .5: kisi(b, 700, 600+nef(t)*.5, .70, 1, 'annei', dict(bak=(.6, .9), huz=.8, gul=-.3, goz=.75*goz_kirp(t, 3)), egil=1.3+.5*ey, alt='bagdas', sag=dict(b=(250, 420+20*ey), a=.5, p='uzat'), sol=dict(b=(270, 440+20*ey), a=.5, p='uzat'), golge=(-16, 12, .4, 14))
        else: b.kat(sm(ot, .5, 1.)); kisi(b, 500, lerp(560, 618, yas)+nef(t)*.5, sc, 1, ks, dict(bak=(.9, lerp(.3, -.25, yas)), huz=.7, gul=lerp(-.3, .05, yas), goz=lerp(.95, .7, yas)*goz_kirp(t, 3, 4.4)), egil=lerp(.3, 1.6, yas), alt='bagdas', sag=dict(b=(70, 470), a=.2, p='dur'), golge=(-16, 12, .4, 14)); b.restore()
        b.restore()
    b.restore(); return b, dict(isik=900, doy=lerp(.16, .60, son))
k_ = kel
PLAN = [('lokma', s0('H01')-1.2, lokma, dict(sure=1.0, erit=1, x=960, y=540)), ('yahyaz', s0('H02')-1.3, yahyaz, None), ('meded', k_('H02', 'Meded')-.5, meded, None), ('defter', s0('H03')-.9, defter, None), ('bohca', s0('H04')-.8, bohca, None), ('kucuk', s0('H05')-1.1, kucuk, None), ('yalniz', s0('H06')-2.9, yalniz, None), ('kitapr', s0('H07')-1.4, kitapr, None), ('kira', s0('I01')-1.1, kira, None), ('oglum', s0('I02')-.7, oglum, None), ('avlu', s0('I04')-.8, avlu, None)]
