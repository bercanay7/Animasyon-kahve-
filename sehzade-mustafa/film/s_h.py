"""H: Üçüncü kaşık. I: Oğlum. Renk yok; yalnız mürekkep."""
from ortak import *
from s_b import yazar, KISI, GIY
from s_a import zemin, yatay, tutulan, KAS, _yakin, _masa
import s_g
KRK = rgb('8f8272')
# ---- H01: dokunulmayan yemek
def _kamp(b): b.boya(tum(), rgb('cfc7b6'), ton=(0, 0, 0, 500, rgb('ece0c6'))); dag(b, 211, 330, 40, rgb('b3aa9c'), rgb('d8ccb4'), 1100, 1.); q = dik(-100, 420, W+100, H+100); b.boya(q, rgb('d5c6a4')); ordugah(b, 212, 440, 520, 26, .3, .6, [rgb('bfae90'), rgb('a9a294'), rgb('c8b8a0'), rgb('9fa0a0')])
def lokma(t, S):
    a, e = s0('H01')-1.2, s1('H01')+1.3; b = Tuval(S); b.save(); kamera(b, 960, lerp(520, 600, sm(t, a, e)), lerp(1.0, 1.10, sm(t, a, e))); sakla(b, 'kamp', _kamp, 1.15)
    for i, (x, y, s, yn) in enumerate(((360, 480, .78, 1), (700, 440, .74, 1), (1220, 440, .74, -1), (1560, 480, .78, -1), (960, 430, .74, 1))): asker_(b, x, y+nef(t, i)*1.2, s, yn, kar(KRK, MUREKKEP, .1*(i % 3)), 1400+i, bak=(.3, .85 if i != 2 else .2), yuz=dict(huz=.9, gul=-.5, goz=min(1, .62+.2*(i == 2))*goz_kirp(t, i, 4.5)), egil=.9, sag=dict(b=(60, 500), a=.2, p='dur'), golge=(0, 16, .4, 20))
    sini(b, 960, 1010, 780, 130); kase(b, 960, 950, 1.3); buhar(b, 960, 900, t, .7*(1-sm(t, a, e-1.5)), 200, c=rgb('e6dcc6')); [kasik(b, x, y, r, 1.05) for x, y, r in ((420, 985, .1), (640, 1048, -.06), (1180, 1052, math.pi+.10), (1420, 992, math.pi-.12))]; b.restore(); return b, dict(isik=500, doy=.07)
# ---- H02: mürekkep durmaz, kâğıdın bir yanı çöker
def _rahley(b): b.boya(tum(), rgb('6a6058')); [b.kontur(dik(-100, -40+150*i, W+100, 110+150*i), 4, en=90) for i in range(9)]; b.yika(tum(), MUREKKEP, .25)
def yahyaz(t, S):
    a = s0('H02')-.9; b = Tuval(S); b.save(); kamera(b, 900, 540, 1.0+.05*sm(t, a, a+3)); sakla(b, 'kamp', _kamp, 1.15); yazar(b, t, 640, 330, 1.05, 'yahya', .2+.3*sm(t, a, a+3), dict(bak=(.5, .9), huz=1., gul=-.6, goz=.8*goz_kirp(t, 4))); b.restore(); return b, dict(isik=500, doy=.07)
def meded(t, S):
    a, c, e = kel('H02', 'Meded')-.5, kel('H02', 'Bu cihanın'), s1('H02'); yk_ = kel('H02', 'yıkıldı'); b = Tuval(S); b.save(); kamera(b, 960, 540, 1.0+.04*sm(t, a, e+2)); sakla(b, 'rahley', _rahley, 1.1); u1, u2 = ln(t, a+.4, c-.1), ln(t, c, yk_+.5); d = ln(t, yk_, e+2.2); dd = sm(d)
    xy = [(1000, 130), (946, 330), (1010, 470), (930, 640), (985, 800), (940, 960)]
    def yaprak(yn):
        L = [(350, 120, 's'), (350, 965, 's'), (1570, 965, 's'), (1570, 120, 's')] if d <= 0 else [(350, 120, 's')]+[(x, y, 's') for x, y in xy]+[(350, 965, 's')] if yn < 0 else [(1570, 120, 's')]+[(x, y, 's') for x, y in xy]+[(1570, 965, 's')]; p = egri(L); b.save()
        if yn < 0: b.tasi(960, 960); b.don(-.17*dd); b.tasi(-960-40*dd, -960+420*dd**2)
        b.save(); b.tasi(14, 20); b.yika(p, SEPYA, .5, 14); b.restore(); b.boya(p, rgb('e9dfc9')); (b.kontur(p, 4.5, SEPYA, en=60) if d > 0 else None); b.save(); b.kirp(p); uc = None
        for i, u in ((0, u1), (1, u2)):
            if u > 0: uc = yaziz(b, 430, 1490, 380+190*i, 50, 221+i, u)
        for i in range(9):                                                                 # akan mürekkep
            g = ln(t, yk_+.35+.14*i, yk_+3.0+.14*i); x = 450+56*i+10*math.sin(i*3.); h = (150+190*abs(math.sin(i*2.1)))*sm(g)
            if g > 0: b.hat(firca([(x, 575), (x+3*math.sin(i), 575+h*.5), (x, 578+h)], 9+4*math.sin(i*1.7), uc=(1, .55)), MUREKKEP); b.hat(daire(x, 578+h, 6.5+2*math.sin(i)), MUREKKEP)
        b.restore(); b.restore(); return uc
    yaprak(1) if d > 0 else None; uc = yaprak(-1); g = 1-sm(t, yk_+.1, yk_+.9)
    if g > 0 and t > a: uc = uc or (1490, 380); b.save(); b.tasi(0, 700*(1-g)); el_yazan(b, uc[0]-2, uc[1]+4*math.sin(t*17), 1.5, GIY['yahya'][0], None, KUM, KISI['yahya']['ten'], kol=((900, 700), (400, 320))); b.restore()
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
    p = egri([(560, 640), (540, 560), (640, 500), (960, 478), (1280, 500), (1380, 560), (1360, 640)]); b.boya(p, LAL); b.desen(p, cintemani(LAL), 560, 470, .9); b.yika(egri([(540, 600), (960, 560), (1380, 600), (1380, 680), (540, 680)]), MUREKKEP, .4, 14); b.kontur(p, 5, en=70); [kivrim(b, q_, 4) for q_ in ([(620, 520), (800, 560), (960, 548), (1120, 560), (1300, 520)], [(960, 480), (950, 560), (960, 640)])]; nb = egri([(900, 490), (870, 440), (930, 452), (960, 478), (990, 452), (1050, 440), (1020, 490), (960, 506)]); b.boya(nb, LAL); b.kontur(nb, 4.5)
    hy = 455-130*sm(t, df-.5, df+.5)+4*math.sin(t*1.2); hx = lerp(2000, 1010, sm(t, a+.2, a+1.6))+900*sm(t, df+.1, df+1.3); yatay(b, hx, hy, 1.9, -1, KISI['babay'].get('renk', LAL) if 0 else GIY['babay'][0], GIY['babay'][1]() if callable(GIY['babay'][1]) else GIY['babay'][1], KUM, KISI['babay']['ten'], 'dur', a=.10)
    g = egri([(360, 620, 's'), (1560, 620, 's'), (1530, 960, 's'), (390, 960, 's')]); b.boya(g, rgb('7a4a2e')); b.kontur(g, 7, en=90); [(b.boya(o, rgb('a8743c')), b.kontur(o, 4)) for o in (dik(440, 680, 900, 900), dik(1020, 680, 1480, 900))]; b.altin(dik(930, 610, 990, 720)); b.kontur(dik(930, 610, 990, 720), 4); [b.altin(daire(x, y, 9)) for x in (400, 1520) for y in (660, 920)]
    if th >= 1.25: kapak()
    b.restore(); return b, dict(isik=960, doy=.08+.62*rn)
# ---- H05: küçük kaşık
def kucuk(t, S):
    a, e = s0('H05'), s1('H05'); al = e+1.4; b = Tuval(S); b.save(); kamera(b, 960, 640, 1.10+.10*sm(t, a-1, e+3)); sakla(b, 'yakin', _yakin, 1.3); sini(b, 960, 880, 1120, 330); kase(b, 900, 640, .8); x, y, r, s = 960, 800, math.pi+.08, .72; gx, gy = x+176*math.cos(r)*s/.97, y+176*math.sin(r)*s/.97; u = sm(t, al-.9, al); w = sm(t, al+.25, al+1.7)
    if w <= 0: b.yika(firca([(x-120, y-4), (x+20, y+14), (x+90, y+26)], 24, bas=(.6, 1., .5, .2)), SEPYA, .55, 8); kasik(b, x, y, r, s*1.5/1.05)
    if t > al-1: yatay(b, lerp(lerp(-200, x-178*s, u), -260, w), lerp(lerp(980, y-14, u), 700, w), 1.5, 1, rgb('4a4048'), None, KUM, KISI['gor']['ten'], 'kalem', (lambda q: tutulan(q, r, s*.97)) if w > 0 else None)
    b.restore(); return b, dict(isik=960, doy=.06)
# ---- H06: sofrada bir kişi
def _odab(b): zemin(b, 0., 0., 0)
def yalniz(t, S):
    a, e = s0('H06')-4., s0('I01')-.9; b = Tuval(S); u = sm(t, a, e); b.save(); kamera(b, lerp(930, 960, u), lerp(560, 540, u), lerp(1.16, 1.0, u)); sakla(b, 'odab', _odab, 1.18); g = kel('H06', 'Şimdi'); kisi(b, 400, 430+nef(t)*.8, .92, 1, 'babay', dict(bak=(lerp(.7, .5, sm(t, g, g+1)), lerp(.1, .8, sm(t, g, g+1.5))), huz=.7, gul=-.15, goz=.9*goz_kirp(t, 2, 4.6)), egil=.5+.4*sm(t, g, g+2), sag=dict(b=(110, 500), a=.1), golge=(46, 26, .42, 24)); sini(b, 960, 975, 800, 130); kase(b, 930, 915, 1.05); [(b.yika(firca([(x-90, y+6), (x, y+20), (x+70, y+24)], 24, uc=(.4, .2)), SEPYA, .5, 8), kasik(b, x, y, r, 1.05)) for x, y, r in ((470, 950, math.pi+.05), (1000, 1020, .0), (1420, 955, .12))]; b.restore(); return b, dict(isik=500, doy=.07)
# ---- I01: kirasını ödeyemeyen anne
def _sokak(b): b.boya(tum(), rgb('d9ccb0')); d = dik(-100, -100, W+100, 900); b.boya(d, rgb('cdbd9c')); r = rg(231); [b.tel(dik(float(x), float(y), float(x)+110, float(y)+46, 8), SEPYA, 3, .35) for x, y in zip(r.uniform(-60, 1900, 70), r.uniform(-40, 850, 70))]; k = dik(1080, 130, 1560, 960); b.boya(k, rgb('5a4636')); b.kontur(k, 9, en=90); [b.boya(dik(1100+112*i, 150, 1204+112*i, 960), rgb('8a6a4a')) for i in range(4)]; [b.kontur(dik(1100+112*i, 150, 1204+112*i, 960), 4, en=70) for i in range(4)]; q = dik(-100, 900, W+100, H+100); b.boya(q, rgb('b9a67e')); b.kontur(q, 5, en=90)
def kira(t, S):
    a, e = s0('I01')-1., s1('I01'); k = kel('I01', 'Evinin'); b = Tuval(S); b.save(); kamera(b, 900, 540, 1.0+.06*sm(t, a, e+1)); sakla(b, 'sokak', _sokak, 1.1); g = sm(t, k-.4, k+.3); tr = sm(t, k+.5, k+1.1)
    kisi(b, 700, 470+nef(t), 1.3, 1, 'annei', dict(bak=(.7, lerp(.2, .7, g)), huz=.9, gul=-.4, goz=goz_kirp(t, 3)), egil=.5, sag=dict(b=(lerp(60, 270, g), lerp(500, 236, g)), a=-.1, p='tut'), golge=(-40, 28, .4, 28)); cx, cy = 700+1.3*352-98, 470+1.3*256+6
    if g > .2: p = egri([(cx-34, cy-26), (cx+30, cy-30), (cx+44, cy+40+30*tr), (cx+22, cy+96+20*tr), (cx-30, cy+92+24*tr), (cx-48, cy+36)]) ; b.boya(p, rgb('6a5a50')); b.kontur(p, 4.5); kivrim(b, [(cx-26, cy-6), (cx+2, cy+4), (cx+32, cy-8)], 5); [kivrim(b, [(cx-20+16*i, cy+10), (cx-22+18*i, cy+80)], 3) for i in range(3)]; (b.boya(egri([(cx-22, cy+94), (cx+18, cy+96), (cx+26, cy+132+14*tr), (cx-24, cy+134+14*tr)]), rgb('cbbfa8'), tr), b.kontur(egri([(cx-22, cy+94), (cx+18, cy+96), (cx+26, cy+132+14*tr), (cx-24, cy+134+14*tr)]), 3.4)) if tr > .3 else None
    yatay(b, lerp(2300, 1330, sm(t, k-.9, k-.1)), 830+6*math.sin(t*2), 1.7, -1, rgb('5d5346'), None, KUM, KISI['gor']['ten'], 'ver'); b.restore(); return b, dict(isik=500, doy=.08)
# ---- I02-I03: iki kâğıt, bir söz
def _masai(b): b.boya(tum(), rgb('4a3e3a')); b.desen(tum(), altigen(rgb('5a4c46'), rgb('665650'), rgb('5a3a36')), 0, 0, 2.2, a=.7); b.yika(tum(), MUREKKEP, .25)
def soz(b, x, y, h, c, u=1.): return yaziz(b, x-h*3.0, x+h*3.0, y, h, 302, u, c, .95, w=h*.34)       # iki kâğıtta da aynı söz, aynı şekil
def oglum(t, S):
    a = s0('I02')-.9; o1 = kel('I02', 'Merhum'); o2 = kel('I02', 'oğlum'); g, e = s0('I03'), s0('I04')-.8; gz = kel('I03', 'Gözümün'); b = Tuval(S); ay = sm(t, g-.9, g+.3); bi = sm(t, kel('I03', 'Merhum')-.2, kel('I03', 'Merhum')+1.3); b.save(); kamera(b, 960, 540, lerp(1.0, 1.22, bi)); sakla(b, 'masai', _masai, 1.25); X = lerp(960, 1380, ay); gel = sm(t, a-.2, a+1.); K1, K2 = rgb('e9dcc0'), rgb('f4e6c8')
    if ay > 0: kagit(b, lerp(-500, 520, ay), 540, 760, 940, -.02, K2, altin_=True); xl = lerp(-500, 520, ay); [yaziz(b, xl-300, xl+300-(80 if i == 0 else 0), 200+90*i, 24, 310+i, 1., rgb('5a4a3c'), .6) for i in (0, 1, 2, 5, 6, 7)]
    kagit(b, X, lerp(1700, 540, gel), 760, 940, .02, K1, altin_=False); yy = lerp(1160, 0, gel); u = ln(t, a+.8, o1-.1); [yaziz(b, X-300, X+300-(80 if i == 0 else 0), 200+90*i+yy, 24, 320+i, min(1, max(0, u*6-j)), rgb('5a4a3c'), .6) for j, i in enumerate((0, 1, 2, 5, 6, 7)) if u*6 > j]
    so = ln(t, o1, o2+.5); al = 1-sm(bi, .0, .25) if 0 else 1.; KX = NAR
    if so > 0: x1 = lerp(X, 960, bi); soz(b, x1, 545, lerp(52, 84, bi), KX, so)
    if ay > .5: x2 = lerp(lerp(-500, 520, ay), 960, bi); soz(b, x2, 545, lerp(52, 84, bi), KX, sm(ay, .5, .9))
    (isik_(b, 960, 545, 620, rgb('ffe7b0'), .35*bi)); b.restore(); return b, dict(isik=960, doy=lerp(.48, .85, bi))
# ---- I04: pencere, yirmi yedi yıl
MV = [(rgb('b9c9d8'), rgb('e6dcc0'), rgb('a9bb84')), (rgb('a8cbd6'), rgb('f2e2b0'), rgb('7f9a68')), (rgb('c9b49a'), rgb('ecd2a0'), rgb('c08a4a')), (rgb('b4bac6'), rgb('dfe0dc'), rgb('e6e2d8'))]
def _duvarp(b):
    b.boya(tum(), rgb('8a7c70')); r = rg(241); [b.tel(dik(float(x), float(y), float(x)+130, float(y)+56, 8), SEPYA, 3, .35) for x, y in zip(r.uniform(-60, 1900, 60), r.uniform(-40, 1060, 60))]; b.yika(tum(), MUREKKEP, .22); q = dik(660, 120, 1260, 800, 6); b.boya(q, rgb('d9c9a8')); b.kontur(q, 7, en=90)
def pencerey(t, S):
    a, e = s0('I04')-.8, s0('J01')-.9; b = Tuval(S); b.save(); kamera(b, 960, 540, lerp(1.0, 1.12, sm(t, a, e))); sakla(b, 'duvarp', _duvarp, 1.15); N = 8; D = (e-2.6-a)/N; q = min(N, (t-a)/D); i = int(min(N-1, q)); f = q-i if q < N else 1.; ic = dik(700, 160, 1220, 760); b.save(); b.kirp(ic)
    def mevsim(k, al):
        g1, g2, y = MV[k % 4]; b.kat(al); b.boya(ic, g1, ton=(0, 160, 0, 560, g2)); dag(b, 51, 480, 60, rgb('a9a6b0'), rgb('d6c8b0'), 900, .6, x0=500, x1=1400); c = egri([(600, 800, 's'), (600, 620), (960, 590), (1320, 620), (1320, 800, 's')]); b.boya(c, y); b.kontur(c, 4); b.hat(firca([(1060, 690), (1054, 560), (1066, 430)], 30, uc=(1, .5)), rgb('4a342a')); [b.hat(firca([(1060, 560-40*j), (1060+s*(70-8*j), 480-46*j), (1060+s*(130-18*j), 420-44*j)], 13-2*j, uc=(1, .2)), rgb('4a342a')) for j in range(3) for s in (-1, 1)]; r = rg(250+k % 4)
        if k % 4 != 3: [b.boya(daire(float(x), float(z), float(w_)), kar([rgb('f6d4cf'), rgb('6f8f5a'), rgb('d08a3a')][k % 4], [rgb('fdf3ec'), rgb('93ab6c'), rgb('b4553c')][k % 4], float(v))) for x, z, w_, v in zip(r.normal(1060, 78, 70), r.normal(380, 62, 70), r.uniform(9, 19, 70), r.random(70))]
        if k % 4 == 3: [b.boya(daire(700+float((x+24*math.sin(t+x))%520), 160+float((y_+70*t) % 600), float(z)), rgb('f2efe6')) for x, y_, z in zip(r.uniform(0, 520, 60), r.uniform(0, 600, 60), r.uniform(2.5, 5, 60))]
        if k % 4 == 2: [(b.save(), b.tasi(700+float((x+40*math.sin(t*1.3+x)) % 520), 160+float((y_+90*t) % 600)), b.don(t*2+x), b.boya(daire(0, 0, 9, 5), rgb('c0702e')), b.restore()) for x, y_ in zip(r.uniform(0, 520, 14), r.uniform(0, 600, 14))]
        b.restore()
    mevsim(i, 1.); (mevsim(i+1, sm(f, .72, 1.)) if i < N-1 and f > .72 else None); b.restore(); b.kontur(ic, 7, en=80); [b.hat(firca([(700+130*j, 156), (700+130*j, 764)], 8, uc=(1, 1), us=.05), rgb('5a4636')) for j in range(1, 4)]; [b.hat(firca([(696, 160+150*j), (1224, 160+150*j)], 8, uc=(1, 1), us=.05), rgb('5a4636')) for j in range(1, 4)]
    ss = dik(620, 760, 1300, 812, 5); b.boya(ss, rgb('bda88a')); b.kontur(ss, 6, en=80); b.yika(dik(-200, -200, W+200, H+200), rgb('2a2433'), .25); eg = min(1, q/N); va = 1-sm(t, e-2.8, e-1.5)
    if va > 0: b.kat(va); kisi(b, 560, lerp(500, 590, eg)+nef(t), lerp(1.16, 1.06, eg), 1, 'annei', dict(bak=(.85, lerp(-.1, .25, eg)), huz=.7, gul=lerp(-.3, .05, eg), goz=lerp(.95, .7, eg)*goz_kirp(t, 3, 4.4)), egil=lerp(.1, 1.7, eg), sag=dict(b=(60, 500), a=.2), golge=(-30, 26, .4, 26)); b.restore()
    mum(b, 1230, 770, 1.15, .8, t); isik_(b, 1230, 640, 330+12*math.sin(t*9), a=.55); b.restore(); return b, dict(isik=1230, doy=lerp(.14, .42, .5-.5*math.cos(q*math.pi*2/4)) if 0 else .34)
k_ = kel
PLAN = [('lokma', s0('H01')-1.2, lokma, dict(sure=1.0, erit=1, x=960, y=540)), ('yahyaz', s0('H02')-1.3, yahyaz, None), ('meded', k_('H02', 'Meded')-.5, meded, None), ('defter', s0('H03')-.9, defter, None), ('bohca', s0('H04')-.8, bohca, None), ('kucuk', s0('H05')-1.1, kucuk, None), ('yalniz', s0('H06')-1.1, yalniz, None), ('kira', s0('I01')-1.1, kira, None), ('oglum', s0('I02')-.7, oglum, None), ('pencerey', s0('I04')-.8, pencerey, None)]
