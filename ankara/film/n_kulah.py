"""J18-J20: Musa keçe külahla kardeşinin ordugâhında. Külah, akşam ordugâhı, ateş başındaki tanıdık yüzler, yeşil çadırda okuyan gölge, üç söz."""
from ortak import *
from yardim import *
from beyler_ import *
from s_h import kf
from s_e1 import gen
from s_d import alev, odun
from s_h import kd
import gecisler
K8 = lambda s, son=False: ykel('J18', s, son)
K9 = lambda s, son=False: ykel('J19', s, son)
KC = lambda s, son=False: ykel('J23', s, son)
KD = lambda s, son=False: ykel('J20', s, son)
def T0(): return y0('J18')-1.2
def T1(): return K8('kardeşinin')-.55                                                      # ordugâh
def T2(): return y0('J19')-.55                                                             # çadırların arası
def T3(): return K9('ateşlerin')-.35                                                       # ateş başı
def T4(): return y0('J23')-.75                                                             # yeşil çadır
def T5(): return y0('J20')-.9                                                              # dönüş
YES = rgb('2f7a4a')
# ---- 1. külah
def _cad(b): otag_ici(b, rgb('6a5230'), rgb('8a6a2c'), 5, 830, rgb('5a4a34'), bos=(0, 1, 2, 3, 4))
def giy(b, t):
    k = K8('keçe'); q = K8('Kılığını')-.1; cx, cy, z = kf(t, (T0()-.2, (960, 520, 1.10)), (k, (960, 470, 1.36)), (K8('belki')-.25, (960, 480, 1.34)), (K8('Saruca')-.05, (1080, 500, 1.22)), (q, (1070, 505, 1.24)), (q+.8, (960, 510, 1.32)), (T1()+.3, (960, 540, 1.42))); b.save(); kamera(b, cx, cy, z); bas(b, 'kucad', _cad, 1.4, pay=170); d = ln(t, k-.35, K8('geçirdi')+.05); ot = 1-(1-d)**2.4; kp = sm(t, q, q+.95)
    yarim(b, 'musa' if ot < .93 else 'musak', 960, 520, 1.12, 1, .05*math.sin(math.pi*ln(t, k+.35, k+.9)), uz=640, bak=kf(t, (T0(), (.1, .2)), (k-.3, (0, -.6)), (k+.7, (0, -.2)), (q, (-.4, .5)), (q+1., (.7, .0))), cat=.35, kas=.1, goz=.95*kirp_goz(t, k+.75), agiz=0) if False else None
    K = KIM['musak']; e = K['kaf']; K['kaf'] = KIM['musa']['kaf']; ku_ = 0 < d and ot < .97; (b.save(), b.kirp(dik(-600, 520+lerp(-500, 0, ot)-1.12*84, 2600, 2400))) if ku_ else None; yarim(b, 'musa' if ot < .97 else 'musak', 960, 520, 1.12, 1, .05*math.sin(math.pi*ln(t, k+.35, k+.9)), uz=640, bak=kf(t, (T0(), (.1, .2)), (k-.3, (0, -.6)), (k+.7, (0, -.2)), (q, (-.4, .5)), (q+1., (.7, .0))), cat=.35, kas=.1, goz=.95*kirp_goz(t, k+.75), agiz=0); K['kaf'] = e; b.restore() if ku_ else None        # külah inerken sarık içinde kalır, tepesi taşmaz
    y = lerp(-500, 0, ot)
    if ot < .97: b.save(); b.tasi(960, 520+y); b.olc(1.12); kulah(b, -4, -44, rgb('7a5c40'), rgb('5a4230'), uc=.50, en=112); b.restore()
    # kaba keçe pelerin iki yandan kapanır; ortada bir şerit sarı kalır
    if kp > 0:
        for s_ in (-1, 1): X = lambda v: 960+s_*lerp(1000+v*.6, v, kp); P = egri([(X(74), 604, 's'), (X(200), 640), (X(330), 760), (X(380), 1250, 's'), (X(26), 1250, 's'), (X(30), 900), (X(44), 720)]); b.parca(P, rgb('6b523c'), 'kece', 70, 60, 34); [b.kivrim([(X(120+70*i), 680+30*i), (X(110+84*i), 1200)], 30, 14, P) for i in range(3)]; b.dikis(egri([(X(60), 640), (X(46), 900), (X(42), 1240)], False), KEMIK, 16, 13, 5)
    # Saruca yandan girer, külahın kenarına son dikişi atar
    ge = sm(t, K8('belki')-.35, K8('Saruca')+.05)*(1-sm(t, q+.1, q+.75))
    if ge > 0:
        C = KIM['saruca']; xs = lerp(1960, 1372, ge); d = sm(t, K8('Saruca')+.1, K8('dikmişti')-.05); c = sm(t, K8('dikmişti')+.05, K8('dikmişti')+.55); yarim(b, 'saruca', xs, 560+3*math.sin(t*2), 1.04, -1, .04, uz=640, bak=(.85, lerp(-.35, .1, c)), kas=.3, gul=.8, goz=.9*kirp_goz(t, K8('dikmişti')+.5)); n = 6*d
        [b.kordon(yol([(998+15*i-4, 440-3*i), (998+15*i+5, lerp(440, 466, min(1, n-i))-3*i)]), rgb('8a3418'), 6.5, h=60, met=0) for i in range(int(math.ceil(n-.02)))]; nx, ny = lerp(1088, 1168, c)+(xs-1372), lerp(436+14*math.sin(t*11)*(0 < d < 1), 372, c)
        b.ip(egri([(1078, 446), ((1078+nx)/2, (446+ny)/2+16*(1-c)), (nx, ny)], False), rgb('8a3418'), 5, 1., 60, .7) if ge > .93 or d >= 1 else None; igne(b, nx+14, ny-6, 58, 2.3, 7, h=170); kol(b, [(xs-128, 760), (xs-150, 850), (nx+44, ny+26)], 92, 54, C['kaf'], h=182, ten=C['y']['ten'], els=2.0, a=-2.2)
    # eller
    el = sm(t, k-.55, k-.2)*(1-sm(t, K8('geçirdi', True)-.05, K8('geçirdi', True)+.42))
    if el > 0: b.kat(sm(el, 0, .10)); [kol(b, [(960+s_*236, 790), (960+s_*lerp(262, 360, sm(el, 0, .5)), lerp(1000, 640, el)), (960+s_*lerp(250, 118, el), lerp(1150, 446+y, el))], 118, 70, KIM['musa']['kaf'], h=130, ten=KIM['musa']['y']['ten'], els=2.2, a=-1.2 if s_ > 0 else -1.9) for s_ in (-1, 1)]; ex, ey = 960-lerp(262, 360, sm(el, 0, .5)), lerp(1000, 640, el); dikis5(b, (lerp(724, ex, .42), lerp(790, ey, .42)), (lerp(724, ex, .92), lerp(790, ey, .92)), 74, 1.9, 60); b.restore()          # dikiş aynı kolda
    b.restore()
GIY_L = isik_((-.45, -.66, .60), (1.14, .86, .60), (.27, .25, .31), (.12, .08, .05), [(960, 520, 420, 760, (.42, .27, .13))], (900, 300, 1400, ((255, 216, 150), (180, 120, 70), (50, 40, 50)), (0, .42, 1), .55), 1.04, ruz=.2)
# ---- 2. ordugâh
def _og(b): gok(b, 1300, -260, rgb('1c2a4a'), rgb('c0634a'), 30, None, 14, tohum=181, ton=.05); yildizlar(b, 46, 1810, 330)
def _ou(b):
    for P, c1, c2, sd in (([(-60, 430), (560, 330), (1200, 400), (1900, 320), (2860, 410)], '3a4a68', '33425e', 161), ([(-60, 560), (640, 480), (1420, 560), (2160, 470), (2860, 540)], '46603f', '3c5437', 162)): q = tepe(b, P, rgb(c1), h=4+3*(sd-161), kabH=20); tarla(b, q, P, sd, rgb(c1), rgb(c2), 12, 150, .85, .22)
    P = [(-60, 700), (900, 660), (1800, 700), (2860, 650)]; q = tepe(b, P, rgb('5c6c42'), h=14, kabH=26); tarla(b, q, P, 163, rgb('5c6c42'), rgb('4c5c3a'), 11, 160, .9, .2)
    r = _r(1811)
    for j, (y0_, n, s) in enumerate(((500, 11, .26), (590, 10, .38), (700, 8, .56))): [cadir(b, x+r.uniform(-30, 30), y0_+r.uniform(-16, 16)+(30 if j else 0), s, (YES, rgb('3d8a58'), rgb('276240'))[(i+j) % 3], tohum=i+20*j) for i, x in enumerate(np.linspace(520+70*j, 2700, n))]
ATS = []
def atesler():
    if not ATS: r = _r(1812); [ATS.append((float(x+r.uniform(-60, 60)), float(y+r.uniform(-12, 14)), s, float(r.random()))) for y, s, n in ((520, .20, 12), (622, .30, 11), (748, .44, 9)) for x in np.linspace(560, 2680, n)]
    return ATS
def ordu(b, t):
    a, s_ = T1(), K8('Askeri')-.15; e = T2(); cx, cy, z = kf(t, (a-.2, (760, 620, 1.34)), (s_, (1080, 600, 1.12)), (e+.6, (1420, 560, .92))); b.save(); b.tasi((960-cx)*.06, (600-cy)*.15); bas(b, 'orgok', _og, pay=200); b.restore(); b.save(); kamera(b, cx, cy, z); gen(b, 'oruz', _ou, 2800, 1300, .8, -120, 0); A = atesler(); sr = sorted(range(len(A)), key=lambda i: A[i][3])
    for k, i in enumerate(sr): x, y, s, _ = A[i]; yan = 1. if k < 3 else sm(t, s_+(k-3)*.052*(1-.35*k/len(A)), s_+(k-3)*.052*(1-.35*k/len(A))+.25); (alev(b, x-120, y, s, t, i, yan), b.isik(daire(x-120, y+4, 90*s, 26*s), (255, 160, 70), .5*yan, 10*s+2)) if yan > 0 else None
    x = kd(t, (a-.6, 420), (e+.8, 1010)); boydan(b, 'musak', x, 992, .80, 1, ifade=dict(bak=(.8, -.1), kas=.2), t=t, faz=t*6.2, yur=.8, kol1=((-20, 80), (30, 140)), kol2=((20, 80), (60, 136)), bas=.04); b.restore()
OR_L = isik_((-.50, -.62, .56), (.80, .62, .66), (.20, .22, .36), (.08, .05, .07), [], (300, 420, 1500, ((255, 170, 110), (190, 100, 100), (40, 46, 92)), (0, .40, 1), .75), 1.12, ruz=.3, parla=.8)
# ---- 3. çadırların arasından; ateş başındaki yüzler
def _gg(b): gok(b, 1300, -260, rgb('131d3a'), rgb('33406e'), 30, None, 14, tohum=182, ton=.05); yildizlar(b, 70, 1820, 420)
def _gu(b):
    P = [(-60, 560), (900, 500), (2100, 570), (3300, 500), (4460, 560)]; q = tepe(b, P, rgb('2c4238'), h=5, kabH=20); [cadir(b, x, 600+(i % 3)*22, .62+.08*(i % 2), (YES, rgb('276240'))[i % 2], .5, tohum=i) for i, x in enumerate(range(120, 4400, 330))]; P = [(-60, 690), (1500, 670), (3000, 690), (4460, 670)]; q = tepe(b, P, rgb('4a5236'), h=14, kabH=26); tarla(b, q, P, 164, rgb('4a5236'), rgb('3e4730'), 12, 170, .9, .2)
def gecit(b, t):
    a, e = T2(), T3(); u = ln(t, a-.4, e+.6); cx = lerp(900, 1500, u); b.save(); b.tasi((960-cx)*.04, 0); bas(b, 'gegok', _gg, pay=200); b.restore(); b.save(); kamera(b, cx, 600, 1.12); gen(b, 'geuz', _gu, 4400, 1300, .7, -200, 0); [(alev(b, x, 838, .62, t, i+4), odun(b, x, 850, .5, i)) for i, x in enumerate((700, 1420, 2200))]; [yaya(b, x, 872, .62, y, MEH, 90+i, t) for i, (x, y) in enumerate(((560, 1), (850, -1), (1290, 1), (1560, -1), (2060, 1)))]
    x = kd(t, (a-.6, 640), (e+.8, 1640)); boydan(b, 'musak', x, 1004, .98, 1, ifade=dict(bak=(kf(t, (a, (.8,)), (a+.7, (-.8,)), (a+1.4, (.9,)))[0], .1), kas=.3, goz=.95), t=t, faz=t*6.2, yur=.7, kol1=((-20, 80), (30, 140)), kol2=((20, 80), (60, 136)), bas=.08); b.restore(); b.save(); X = (1500-cx)*1.9; cadir(b, 260+X-600, 1180, 2.7, rgb('1f4a30'), .25, 5); cadir(b, 2300+X-300, 1200, 3.0, rgb('1f4a30'), .25, 6); b.restore()
YUZ = [('bey0', 420, .86, 1), ('bey2', 1500, .86, -1), ('bey3', 420, .86, 1), ('evrenos', 1480, .90, -1)]
def T_ate(): m = K9('Şimdi'); return m-.30
def ates_basi(b, t, ik):
    """İki yüz, aralarında ateş. ik=0: mor ile kızıl kahve bey; 1: mavi bey ile Evrenos (gözleri açık)."""
    a = T3() if ik == 0 else T_ate(); u = t-a; cx, cy, z = kf(t, (a-.3, (900, 560, 1.06)), (a+4., (990, 552, 1.16))); b.save(); b.tasi((960-cx)*.05, 0); bas(b, 'gegok', _gg, pay=200); b.restore(); b.save(); kamera(b, cx*.6+380+ik*420, 600, 1.05); gen(b, 'geuz', _gu, 4400, 1300, .7, -200, 0); b.restore(); b.save(); kamera(b, cx, cy, z)
    # Musa arkada, karanlıkta geçer; bakar
    X = kd(t, (a-.3, 640 if ik == 0 else 700), (a+4.6, 1160 if ik == 0 else 980)); dn = sm(t, a+1.0, a+1.5); boydan(b, 'musak', X, 1010, 1.10, 1, ifade=dict(bak=(lerp(.7, -.5 if ik == 0 else .8, dn), .5), kas=.45, goz=1.05*kirp_goz(t, a+1.9), cat=-.1), t=t, faz=t*4.6, yur=.42*(1-.6*(ik == 1)*sm(t, a+1.5, a+2.2)), kol1=((-20, 80), (30, 140)), kol2=((20, 80), (60, 136)), bas=.10); b.parca(egri([(-200, 860, 's'), (400, 836), (960, 850), (1500, 834), (2200, 860, 's'), (2200, 1300, 's'), (-200, 1300, 's')]), rgb('3a3a28'), 'kece', 40, 30, 14)
    for j, (ad, x, s, yo) in enumerate(YUZ[ik*2:ik*2+2]): g = 1. if ad == 'evrenos' else .75; q = math.sin(t*2.1+j*2); yarim(b, ad, x, 620+4*q, s*1.12, yo, .03*q, uz=620, bak=(.7, .35), kas=.25, cat=-.2, goz=.95*kirp_goz(t, a+.7+j*.8, a+2.6+j*.5), gul=2.6*g, agiz=.05*(ad == 'evrenos')*abs(math.sin(t*7))); kol(b, [(x+yo*150, 830), (x+yo*240, 930), (x+yo*330, 836+6*q)], 96, 60, KIM[ad]['kaf'], h=100, ten=KIM[ad]['y']['ten'], els=2.1, a=-.5 if yo > 0 else math.pi+.5, tut=False)
    odun(b, 960, 1010, 1.25, 3+ik); alev(b, 960, 978, 1.15, t, 11+ik)
    # alevin içinden iplik iplik kıvılcım
    for i in range(16): v = (t*.55+i*.137) % 1; b.isik(daire(960+60*math.sin(i*2.4+v*5)+(i % 5-2)*20, 880-560*v, 4.5*(1-v)+1), (255, 200, 110), .8*(1-v), 1.5)
    # ateşin içinde Ankara: küçük atlılar gider
    gr = sm(t, K9("Ankara'da")-.1, K9("Ankara'da")+.35)*(1-sm(t, K9('görmüştü')+.25, T_ate())) if ik == 0 else 0
    if gr > 0: v = ln(t, K9("Ankara'da")-.1, K9('görmüştü')+.4); [ruh(b, 610+190*i+260*v, 420-50*(i % 2)-40*v-7*abs(math.sin(t*8+i)), .44, gr*(1-.55*v)) for i in range(4)]
    b.restore()
def ruh(b, x, y, s, a):
    """Ateşin üstünde giden atlı: kıvılcım renginde teyel."""
    global _RP
    if _RP is None: q = ornek(ATLI_P, 74); _RP = skia.Path(); [_RP.addCircle(float(u), float(v), 9.) for u, v in q]
    b.save(); b.tasi(x, y); b.olc(s); b.isik(_RP, (255, 196, 104), 1.*a, 2); b.isik(_RP, (255, 150, 60), .5*a, 16); b.restore()
_RP = None
def ates_L(ik, t): f = .9+.1*math.sin(t*11)*math.sin(t*4.3); return isik_((.0, .62, .78), (.40, .27, .18), (.17, .19, .31), (.04, .04, .08), [(960, 900, 150, 960, (1.35*f, .74*f, .32*f))], (960, 300, 1300, ((90, 96, 150), (50, 60, 110), (16, 22, 52)), (0, .4, 1), .45), 1.14, ruz=0., parla=.7)
GEC_L = isik_((.40, -.70, .52), (.50, .56, .86), (.17, .20, .34), (.05, .05, .09), [(700, 800, 60, 420, (.7, .38, .16)), (1500, 800, 60, 420, (.7, .38, .16))], (1300, 200, 1300, ((120, 130, 190), (70, 84, 150), (20, 26, 66)), (0, .35, 1), .5), 1.18, ruz=.2, parla=.8)
# ---- 4. yeşil çadır: bezde iki gölge
def _bez(b):
    b.parca(tum(), rgb('3c9a62'), 'keten', 0, 1, 0, dokuH=.45); [b.kivrim([(x, -40), (x+8, 540), (x-6, 1130)], 26, 12) for x in range(-60, 2040, 300)]; [(b.dikis(yol([(x+16, -40), (x+16, 1130)]), rgb('d9e8c0'), 15, 12, 4), b.dikis(yol([(x-16, -40), (x-16, 1130)]), rgb('d9e8c0'), 15, 12, 4)) for x in (90, 1830)]; b.parca(dik(-80, 960, 2000, 1200), rgb('1c4a30'), 'kadife', 16, 14, 8); b.kordon(yol([(-80, 960), (2000, 960)]), ALTIN, 9)
def golge(b, P, a=1., bl=5): b.boya(P, (10, 36, 24), .80*a, bl)
def yesil(b, t):
    a = T4(); du = KC('durdu'); ic = KC('İçeride'); so = y1('J23'); cx, cy, z = kf(t, (a-.2, (900, 560, 1.02)), (T5()+.5, (980, 540, 1.20))); b.save(); kamera(b, cx, cy, z); bas(b, 'kubez', _bez, 1.3, pay=170); nf = 1+.015*math.sin(t*3.1)+.01*math.sin(t*7.7)
    b.isik(daire(1330, 560, 620*nf), (255, 226, 140), .30, 190); b.isik(daire(1500, 640, 150), (255, 236, 170), .40, 70)
    # içerideki: oturmuş okuyor (kavuk, sakal, kitap); bir an başını kaldırır
    kl = sm(t, so+.15, so+.55)*(1-sm(t, so+1.35, so+1.8)); b.save(); b.tasi(1250, 960); b.olc(1.08*nf); G = egri([(-250, 10, 's'), (-236, -120), (-190, -270), (-110, -372), (-40, -392), (60, -360), (118, -270), (150, -160), (260, -96), (300, -30), (300, 10, 's')]); golge(b, G); b.save(); b.tasi(-30, -380); b.don(lerp(.30, -.06, kl)); golge(b, egri([(-70, 26), (-92, -40), (-84, -110), (-20, -140), (52, -120), (66, -70), (92, -44), (70, -26), (72, 0), (60, 30), (70, 84), (20, 60), (-20, 50)])); golge(b, egri([(-128, -118), (-140, -190), (-70, -258), (30, -262), (110, -206), (112, -132), (40, -110), (-60, -104)])); [golge(b, serit(ornek([(4, -236), (4+20*v, -300), (4+58*v, -366+18*abs(v))], 10), np.linspace(9, 5, 10)), .75, 3) for v in (-1, -.6, -.2, .2, .6, 1)]; b.restore()      # sorguç: tek sivri uç kedi kulağı gibi okunuyordu
    ki = 5*math.sin(t*.9); b.save(); b.tasi(190, -230+ki*.4); b.don(-.10); golge(b, egri([(0, 20, 's'), (-96, -30, 's'), (-108, -128, 's'), (0, -84, 's'), (108, -128, 's'), (96, -30, 's')])); b.restore(); golge(b, serit(ornek([(40, -290), (130, -190), (196, -196)], 14), 46)); y_ = ln(t, ic+.2, ic+.95); (golge(b, egri([(190, -250, 's'), (190+100*math.cos(math.pi*y_), -300-90*math.sin(math.pi*y_)), (190+104*math.cos(math.pi*y_), -340-60*math.sin(math.pi*y_), 's'), (190, -322, 's')]), .8, 4) if 0 < y_ < 1 else None); b.restore()
    # mum
    golge(b, dik(1688, 800, 1712, 960, 4), .7); b.isik(egri([(1700, 800), (1684, 776), (1700, 734+6*math.sin(t*9)), (1716, 776)]), (255, 244, 190), 1., 4); b.isik(daire(1700, 768, 70), (255, 220, 130), .55, 26)
    # dışarıdaki: Musa'nın kendi gölgesi aynı beze düşer
    x = kf(t, (a-.6, (-260,)), (du-.1, (560,)), (so+1.9, (590,)), (T5()+.6, (500,)))[0]; yr = 1-sm(t, du-.35, du+.05); st = 10*math.sin(t*6.2)*yr; e = sm(t, so-.25, so+.35)*(1-sm(t, so+1.15, so+1.7)); b.save(); b.tasi(x, 1000+abs(st)*.5); b.olc(1.20)
    golge(b, egri([(-120+st, 80, 's'), (-128, -120), (-118, -300), (-86, -420), (-20, -452), (50, -420), (84, -300), (100, -120), (112-st, 80, 's')]), .92, 9); golge(b, egri([(-64, -430), (-84, -500), (-70, -570), (-10, -596), (54, -574), (66, -534), (90, -508), (68, -494), (70, -470), (54, -440), (0, -420)]), .92, 9); golge(b, egri([(-92, -556, 's'), (-96, -596), (-52, -660), (-6, -716), (44, -660), (84, -600), (82, -560, 's'), (0, -574)]), .92, 9)
    if e > 0: golge(b, serit(ornek([(40, -380), (lerp(110, 190, e), lerp(-250, -350, e)), (lerp(120, 330, e), lerp(-160, -400, e))], 16), np.linspace(66, 38, 16)), .92*sm(e, 0, .14), 9); golge(b, daire(lerp(120, 340, e), lerp(-160, -404, e), 30, 26), .92*sm(e, 0, .14), 8)
    b.restore(); b.restore()
YES_L = isik_((.30, -.40, .86), (.62, .66, .50), (.40, .44, .34), (.03, .05, .04), [(1330, 560, 420, 1100, (.62, .55, .24))], None, 1.10, ruz=.25, parla=.3)
# ---- 5. dönüş: üç söz
def _dg(b): gok(b, 1300, -260, rgb('101a36'), rgb('2c3a66'), 30, None, 14, tohum=183, ton=.05); yildizlar(b, 90, 1830, 470); b.parca(daire(1480, 210, 62), rgb('f0ead2'), 'atlas', 8, 14, 10)
def _du(b):
    P = [(-60, 520), (700, 440), (1500, 520), (2400, 450), (3660, 520)]; tepe(b, P, rgb('24365a'), h=5, kabH=20); P = [(-60, 620), (900, 560), (2000, 630), (3660, 580)]; q = tepe(b, P, rgb('2f4a52'), h=9, kabH=24); r = _r(1831); [cadir(b, x, 610-20*(i % 2), .24+.05*(i % 3), YES, .7, tohum=i) for i, x in enumerate(range(40, 760, 96))]
    # yol: dikilmiş bir kitap yaprağı gibi, satır satır
    P = egri([(-80, 706, 's'), (900, 690), (2000, 712), (3680, 690, 's'), (3680, 1060, 's'), (1900, 1074), (800, 1050), (-80, 1066, 's')]); b.parca(egri([(-80, 660, 's'), (1800, 650), (3680, 660, 's'), (3680, 1400, 's'), (-80, 1400, 's')]), rgb('2c3f3c'), 'kece', 16, 24, 10); b.parca(P, rgb('eadfc0'), 'keten', 26, 16, 8, dokuH=.5); [b.dikis(egri([(-60, y+14), (900, y), (2000, y+18), (3660, y)], False), rgb('b8a679'), 26, 12, 3.2) for y in (770, 930, 1010)]; b.kordon(egri([(-80, 706), (900, 690), (2000, 712), (3680, 690)], False), rgb('b08a3a'), 8)
SOZL = ('mahzun,', 'kırgın,', 'umutsuz.')
def T_s(i): return KD(('mahzun', 'kırgın', 'umutsuz')[i])
def donus(b, t):
    # son sözden sonra kamera durur, adam yürür: üç söz de kadrajda kalır (önce ilk harf soldan taşıyordu)
    a, e = T5(), y1('J20'); v = 200.; q2 = T_s(2)+.75; xm = lambda q: 520+v*(min(q, q2)-a)+80*max(0, q-q2); x = xm(t); d = max(0, t-q2); d = d*d/1.6 if d < .8 else d-.4; cx = x+lerp(60, -520, sm(t, KD('Kronik'), T_s(1)))-80*d; z = kf(t, (a-.2, (1.30,)), (KD('Kronik'), (1.16,)), (T_s(2)+.4, (.98,)), (e+1.4, (.94,)))[0]; cy = kf(t, (a-.2, (640,)), (KD('Kronik'), (640,)), (e+1.4, (600,)))[0]
    b.save(); b.tasi((960-cx)*.03, 0); bas(b, 'dogok', _dg, pay=200); b.restore(); b.save(); kamera(b, cx, cy, z); gen(b, 'douz', _du, 3600, 1400, .8, -200, 0)
    [b.parca(daire(xx, 990+9*(j % 2), 17, 6.5), rgb('b5a47c'), 'keten', 27, 6, -7) for j, xx in enumerate(np.arange(300, x-30, 62))]
    X = xm(q2)-150-1250
    for i, s in enumerate(SOZL): (yazi(b, s, X+(205, 620, 1040)[i], 900, 124, rgb('3a2430'), sm(t, T_s(i)-.12, T_s(i)+.62), 'atlas', 40, tohum=i) if t > T_s(i)-.2 else None)
    dus = sm(t, KD('umutsuz')-.1, KD('umutsuz')+.8); boydan(b, 'musak', x, 1000, 1.0, 1, ifade=dict(bak=(.55, lerp(.35, .95, dus)), goz=lerp(.85, .55, dus)*kirp_goz(t, a+1.3, KD('üç')), kas=.55, cat=-.35), t=t, faz=(x-520)/45., yur=.55, kol1=((-16, 82), (14, 148)), kol2=((14, 82), (40, 146)), bas=lerp(.12, .26, dus), egil=.03+.03*dus); b.restore()
def T_ge(): return KD('Kronik')-.12                                                       # önünden geçen nöbetçi kareyi örter, geniş yol açılır
def nobetci(b, x, y, s, yon, t, i, **k):
    yk = dict(sakal=[rgb('2a1c18'), rgb('6a4a30')][i % 2], sakalt=['kisa', 'top'][i % 2], sboy=.5, biyik=1.1, ten=[rgb('c08a5c'), rgb('d6a274')][i % 2], en=1.02, burun=1.05, tohum=170+i); yk.update(k); b.save(); b.tasi(x, y+7*abs(math.sin(t*6.+i))); b.olc(yon, 1); bust(b, 0, 0, s, 1, MEH, None, None, cap=kar(MEH, FIL, .5), kusak=HARDAL, uz=760, tohum=170+i); yuz(b, 0, 0, s, a=.03*math.sin(t*6.+i), **yk); b.save(); b.olc(s); kulah(b, -4, -62, kar(MEH, KEMIK, .3), rgb('4a3222'), uc=.7, en=100); b.restore(); b.restore()
def yakin_don(b, t):
    """Kimse onu tanımadı: başı önde yürür, yanından geçenler dönüp bakmaz."""
    a, e = T5(), T_ge(); u = t-a; cx = 1500+190*u; b.save(); b.tasi((960-cx)*.03, 0); bas(b, 'dogok', _dg, pay=200); b.restore(); b.save(); kamera(b, cx, 560, 1.30); gen(b, 'geuz', _gu, 4400, 1300, .7, -200, 0); b.restore(); f = t*6.1
    x = lerp(2250, -420, ln(t, a+.15, e+.55)); nobetci(b, x, 470, 1.12, -1, t, 0, bak=(.8, -.05), goz=.95, kas=.1, agiz=.10*abs(math.sin(t*9)))
    yarim(b, 'musak', 930+10*math.sin(f), 455+13*abs(math.sin(f)), 1.36, 1, .035*math.sin(f)+.06, uz=760, bak=(lerp(-.6, .45, sm(t, a+.9, a+1.3)), .75), kas=.6, cat=-.35, goz=.74*kirp_goz(t, a+1.45), gul=-.35)
    x = lerp(3300, 930, ln(t, e-.95, e)); nobetci(b, x, 380, 2.9, -1, t, 1, bak=(.8, 0), goz=.95, kas=.1)
DO_L = isik_((.46, -.66, .56), (.66, .74, 1.02), (.22, .26, .40), (.06, .06, .10), [], (1480, 210, 1300, ((160, 170, 220), (104, 124, 200), (24, 32, 80)), (0, .28, 1), .5), 1.16, ruz=.35, parla=.8)
def _c(f, L):
    def g(t, S, *a): b = Bez(S); f(b, t, *a); return np.asarray(isikla(b, L(t, *a) if callable(L) else L, t, S))
    return g
C7 = _c(yakin_don, DO_L); C1, C2, C3, C4, C5, C6 = _c(giy, GIY_L), _c(ordu, OR_L), _c(gecit, GEC_L), _c(ates_basi, lambda t, ik: ates_L(ik, t)), _c(yesil, YES_L), _c(donus, DO_L)
def erit(A, B, u): u = sm(u); return (A*(1-u)+B*u).astype(np.uint8)
def kare(t, S=1.):
    P = [(T1(), .55, 'karart'), (T2(), .6, 'erit'), (T3(), .5, 'erit'), (T_ate(), .5, 'erit'), (T4(), .9, 'perde'), (T5(), .7, 'erit'), (T_ge(), 0, '')]; F = [lambda: C1(t, S), lambda: C2(t, S), lambda: C3(t, S), lambda: C4(t, S, 0), lambda: C4(t, S, 1), lambda: C5(t, S), lambda: C7(t, S), lambda: C6(t, S)]
    for i, (q, d, ne) in enumerate(P):
        if t < q: return F[i]()
        if t < q+d: u = (t-q)/d; A, B = F[i](), F[i+1](); return gecisler.perde(A, B, u, t, S) if ne == 'perde' else erit(A, B, u)
    return F[-1]()
