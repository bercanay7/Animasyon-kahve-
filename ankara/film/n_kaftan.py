"""F09-F10: Timur'un otağı. Kaftan, kılıç, altın, otuz at; sonra atlar açılır, arkada iki at arasında tahtırevan. Kılıcın ağzında iki kardeş birbirine girer."""
from ortak import *
from mekan import *
from yardim import bos_kaftan
from s_h import kf
from s_e1 import gen
K9 = lambda s, son=False: ykel('F09', s, son); K10 = lambda s, son=False: ykel('F10', s, son)
ZUM, ZUK = rgb('17505a'), rgb('0f3540'); KAFT = kar(MUS, KEMIK, .34)
def T0(): return y0('F09')-1.6
def T_kil(): return y0('F10')-.75                                                        # kılıcın yakınına kesme
MX, TX, YR_ = 700, 1330, 992
def _duvar(b):
    g = 384; b.parca(tum(), rgb('0c2a33'), 'kadife', 26, 1, 0)
    for i in range(-1, 6): pano(b, i*g+18, -140, (i+1)*g-18, 748, ZUM if i % 2 == 0 else ZUK, rgb('8c2f3a'), h=30, tohum=i)
def _yer(b): hali(b, 762, rgb('123f4a'), rgb('7a2430'), rgb('d9b56a')); b.kordon(yol([(-50, 760), (W+50, 760)]), ALTIN, 10, h=5)
def _dis(b):
    gok(b, 960, -300, rgb('6d88a8'), rgb('f2c79a'), 30, None, 14, tohum=61, ton=.05)
    for P, c1, c2, s, n in (([(-60, 400), (500, 350), (1100, 410), (1980, 360)], '8a90a0', '7a8498', 111, 9), ([(-60, 540), (600, 510), (1300, 548), (1980, 520)], '9a9a72', '868a5c', 112, 11), ([(-60, 650), (700, 636), (1980, 654)], 'a8a470', '8f8c58', 113, 9)): q = tepe(b, P, rgb(c1), h=4+2*(s-110), kabH=16); tarla(b, q, P, s, rgb(c1), rgb(c2), n, 130, .75, .2)
_AK = {}
def atcik(S, k, f):
    """Armağan at: binicisiz, eyerli, küçük; hazır resim."""
    a = (S, k, f)
    if a not in _AK: b = Bez(S*1.2, 330, 330, saydam=True); b.tasi(150, 312); b.olc(.50); b.dol = 1.8; at(b, 0, 0, 1, 1, f*math.pi/2+.4, col=(DORU, KIR, YAGIZ, AL, rgb('b98a5a'))[k], yele=kar((DORU, KIR, YAGIZ, AL, rgb('b98a5a'))[k], SIYAH, .55), yur=.9, ortu=(KIREM, LACI, rgb('7a2a5a'), rgb('1f5a5a'), KIZIL)[k], dizgin=(ALTIN, KIZIL, SAFRAN, KIZIL, LACI)[k], tohum=k+3); _AK[a] = b.resim()
    return _AK[a]
def suru(b, t):
    """Otuz at, üç sıra: sekerek gelir; 'babasını'da ikiye açılır."""
    T = K9('otuz')-.25; q = K9('Sonra')+.1
    for sr in range(3):
        for i in range(10):
            n = sr*10+i; a = T+.035*((i*7) % 10)+.16*sr; u = ln(t, a, a+.75)
            if u <= 0: continue
            v = 1-(1-u)**2.2; yo = 1 if i < 5 else -1; x1 = 215+166*i+(sr % 2)*40; ay = sm(t, q+.05*abs(i-4.5), q+.95+.05*abs(i-4.5)); x = lerp(x1-yo*1000, x1, v)-yo*1050*ay; hz = (u < 1) or (0 < ay < 1); f = int((t*9+n) % 4) if hz else 0; yn = yo*(-1 if ay > .02 else 1); Y_ = 640+62*sr-(16*abs(math.sin(t*14+n)) if hz else 3*max(0, math.sin(t*2.+n*1.7))**6); im = atcik(b.S, (n*3+sr) % 5, f); k = .80+.12*sr; b.save(); b.tasi(x, Y_); b.olc(k*yn, k); b.koy(im, -150, -312, b.S*1.2); b.restore()
def kilic(b, x, y, L, a, w=26., h=60):
    """Eğri kılıç; kabza (x,y)'de, ağız a yönünde."""
    b.save(); b.tasi(x, y); b.don(a); P = ornek([(0, 0), (L*.45, 6), (L*.8, -L*.03), (L, -L*.11)], 30); b.parca(serit(P, np.interp(np.linspace(0, 1, 30), [0, .75, .9, 1], [w, w*1.05, w*.8, 2])), rgb('dfe6ee'), 'atlas', h, 8, 7, dokuH=0); b.ip(egri([(10, -3), (L*.45, 2), (L*.8, -L*.035)], False), rgb('9fb0c4'), 3, 1., 1., .2)
    b.parca(serit(np.array([[0, -30], [0, 30]], float), 12), ALTIN, 'sirma', h+4, 7, 7); b.parca(serit(ornek([(0, 0), (-40, 4), (-76, 18)], 10), np.linspace(18, 24, 10)), rgb('3a2030'), 'kadife', h+2, 10, 8); b.parca(daire(-80, 20, 15), ALTIN, 'sirma', h+6, 8, 8); b.restore()
def altinlar(b, t):
    T = K9('altın')-.15; r = _r(601); K = sorted(((r.uniform(-120, 120), r.uniform(0, 1), i) for i in range(46)), key=lambda q: q[1])
    ts = yay(t, T-.30, T+.05, 1.1)
    if ts > .02: b.save(); b.tasi(MX+250, 1030); b.olc(ts); b.tasi(-MX-250, -1030); b.parca(egri([(MX+250-170, 992), (MX+250, 978), (MX+250+170, 992), (MX+250+130, 1024), (MX+250, 1036), (MX+250-130, 1024)]), rgb('8a5a22'), 'sirma', 40, 16, 12); b.restore()        # sini yerden kabarır
    if t < T: return
    for n, (dx, v, i) in enumerate(K):
        a = T+.9*v; u = ln(t, a, a+.42)
        if u <= 0: continue
        yh = 996-(60*max(0, 1-(abs(dx)/125.))**.8)*min(1, n/40.); x = MX+250+dx; y = lerp(300, yh, u*u); y -= 22*math.sin(math.pi*ln(t, a+.42, a+.66)) if u >= 1 else 0; fl = 1. if u >= 1 else abs(math.cos(u*13+i)); b.parca(daire(x, y, 21, max(3, 15*fl)), kar(ALTIN, SAFRAN, .3*(i % 3)), 'sirma', 52+n*.4, 7, 7, ol=.7); (b.dikis(daire(x, y, 13, 9), rgb('fff0b0'), 6, 5, 1.8) if u >= 1 else None)
def otag(b, t):
    T = T0(); ko = K9('otuz')-.55; ka = sm(t, ko, ko+.75); so = K9('Sonra'); ba = K9('babasını')
    cx, cy, z = kf(t, (T-.6, (1330, 560, 1.72)), (K9('Timur'), (1330, 566, 1.60)), (K9('çağırttı')+.35, (1010, 610, 1.12)), (K9('Sırtına')-.15, (1000, 610, 1.12)), (K9('kaftan')+.35, (760, 600, 1.62)), (K9('kuşattı')+.25, (770, 640, 1.70)), (K9('altın')+.3, (880, 680, 1.42)), (ko+.55, (985, 560, 1.03)), (so-.1, (985, 560, 1.05)), (ba+.55, (965, 600, 1.30)), (T_kil()+.8, (962, 604, 1.40)))
    b.save(); kamera(b, cx, cy, z)
    if ka > 0:
        b.save(); b.tasi((cx-960)*.22, 0); bas(b, 'kdis', _dis, 1.3, pay=170); b.restore(); d = sm(t, so-.1, so+.5)
        if d > 0:                                                                           # atların ardından yükselir
            s = .60; tahtirevan(b, 965, 745+200*(1-d), s, -1, .4, 0, t, .30*(1+0*d), perde=.22, bas=(.05+.03*math.sin(t*1.1), .10), aortu=rgb('2f2a44'))
        suru(b, t); sacak(b, [(-60, 100+0*ka), (1980, 100)], ALTIN, 44, 120, 3) if ka < 1 else None
    if ka < 1: b.save(); b.tasi(0, -890*ka); b.kirp(dik(-600, -1400, 2600, 752)); bas(b, 'kduvar', _duvar, 1.2, pay=170); b.parca(serit(np.array([[-80, 744], [2000, 744]], float), 30), ALTIN, 'sirma', 44, 12, 12) if ka > 0 else None; b.restore()
    bas(b, 'kyer', _yer, 1.2, pay=170); sacakli(b, 60, 62, 11, ZUK, h=70, sal=4*math.sin(t*1.3))
    [(b.parca(serit(ornek([(x, -80), (x+3, 420), (x, 1000)], 12), 30), rgb('6a4024'), 'iplik', 60, 14, 14, aci=1.57), [b.kordon(yol([(x-18, y), (x+18, y+8)]), ALTIN, 7) for y in (250, 268, 700, 718)]) for x in (150, 1790)]
    # Timur
    el = sm(t, K9('kılıç')-.5, K9('kılıç')+.1)*(1-sm(t, K9('kuşattı')+.3, K9('kuşattı')+.8)); ve = sm(t, ba-.35, ba+.25); ay = sm(t, so+.1, ba+.6)
    bk = lerp(-.1, .8, sm(t, K9("Musa'yı")-.2, K9("Musa'yı")+.1)); boydan(b, 'timur', TX+215*ay, YR_-10, 1.22, -1, ifade=dict(bak=(bk, .12), kas=.25+.2*ve, cat=.35, goz=.98*kirp_goz(t, T+.9, K9('kaftan'), K9('altın')+.4, ba-.2)), kol1=((lerp(-34, 40, el), 74), (lerp(22, 172, el), lerp(128, 96, el))), kol2=((lerp(40, 66, ve), lerp(74, 40, ve)), (lerp(60, 150, ve), lerp(132, 70, ve))), t=t)
    # Musa
    kn = K9('kaftan')+.05; ko_ = K9('giydirdi')-.05; gi = ln(t, kn-.35, ko_); ot = math.exp(-(t-ko_)*5)*math.sin((t-ko_)*17) if t > ko_ else 0; x = MX-330*ay*0-lerp(420, 0, 1-(1-ln(t, K9("Musa'yı")-.4, K9('çağırttı')+.25))**1.7); hz = 1-sm(t, K9('çağırttı'), K9('çağırttı')+.3); x -= 215*sm(t, so+.1, ba+.6)
    gz = kf(t, (T, (.75, -.1)), (kn-.4, (.75, -.1)), (kn-.15, (.1, -.9)), (ko_, (.2, .6)), (K9('beline')-.1, (.2, .6)), (K9('kılıç'), (.5, .8)), (K9('altın')-.2, (.7, .5)), (K9('altın')+.1, (.8, .9)), (ko+.1, (.8, .4)), (ko+.4, (.9, -.1)), (so, (.6, .1)), (ba, (.9, .0)))
    boydan(b, 'musa', x, YR_+10*max(0, ot), 1.12, 1, faz=t*7, yur=hz, ifade=dict(bak=gz, cat=.4+.25*sm(t, so, ba), kas=.2+.35*sm(t, ba-.1, ba+.2), goz=1.04*kirp_goz(t, T+2.0, K9('beline')-.2, K9('altın')+.8, so-.2)), kaftan=KAFT if t >= ko_ else None, kol1=((-38, 74), (14, 130)), kol2=((40, 78), (30, 134)), t=t, bas=.02+.05*max(0, ot)+.05*sm(t, K9('beline'), K9('kılıç'))*(1-sm(t, ko, ko+.4)), egil=.02*ot)
    kv = 1-ln(t, ko_, ko_+.14)                                                            # sırtına oturunca boş kaftan yedi karede giyilmişine karışır
    if gi > 0 and kv > 0: v = 1-(1-gi)**1.3; b.kat(kv); bos_kaftan(b, x+4+26*math.sin(gi*7), lerp(-470, YR_-262, v), lerp(1.25, .96, v), .22*math.sin(gi*6)*(1-gi), KAFT, ALTIN, t, h=120); b.restore()
    kk = K9('kılıç')-.35; q = sm(t, kk, K9('kuşattı')-.05)
    if t > kk: X, Y_ = lerp(TX-190, x+56, q), lerp(YR_-560, YR_-268, q); kilic(b, X, Y_, 330, lerp(-2.75, 2.35-math.pi*0, q) if False else lerp(3.5, 2.30, q), 24, h=66)
    altinlar(b, t); b.restore()
OTL = isik_((-.42, -.74, .56), (.96, .84, .66), (.24, .24, .27), (.08, .07, .06), [(960, 330, 700, 560, (.42, .30, .14))], (960, 300, 1500, ((255, 206, 140), (120, 130, 130), (30, 50, 66)), (0, .45, 1), .7), 1.06, ruz=.3)
def otag_isik(t): a = K9('otuz')-.5; L = harman(OTL, isik_((-.42, -.70, .56), (1.12, .98, .78), (.30, .30, .33), (.10, .08, .06), [(960, 330, 700, 560, (.22, .16, .08))], (960, 420, 1500, ((255, 226, 170), (236, 176, 126), (80, 100, 130)), (0, .45, 1), .8), 1.02, ruz=.4), sm(t, a, a+.8)); return L
# ---- kılıcın ağzı: içinde iki kardeş
def agiz_yolu(): return ornek([(46, 930), (330, 822), (700, 716), (1120, 625), (1580, 540)], 80)
_W = ornek([(0, 2), (30, 78), (90, 176), (170, 268), (290, 352), (430, 384), (620, 352), (1000, 330)], 300)
def agiz_en(n): return np.interp(np.linspace(0, 1000, n), _W[:, 0], _W[:, 1])               # ucu genişleyen eğri kılıç
def _kar_yer(b):
    gok(b, 960, 0, rgb('d9803e'), rgb('f4bd68'), 26, None, 12, tohum=66, ton=.05); P = [(-60, 720), (500, 700), (1100, 726), (1980, 696)]; q = tepe(b, P, rgb('b0703c'), h=10, kabH=18); tarla(b, q, P, 117, rgb('bd8246'), rgb('8f5632'), 12, 120, .8, .2)
def carpis(b, t):
    """Mavi ile yeşil: koşar, çarpar, geri açılır, yine koşar; ortada boş taht."""
    T = K10('kardeşleri')-.35; per = 1.45; q = (t-T)/per; n = math.floor(q); u = q-n; taht(b, 960, 760, .62, h=30); [b.boya(daire(960, 560, 200), (255, 220, 130), .28, 60)]
    if t < T: d, hz = 760, 0.
    elif u < .5: d = lerp(620 if n else 760, 128, (u/.5)**1.5); hz = 1.
    else: d = lerp(128, 620, 1-(1-(u-.5)/.5)**1.6); hz = .6
    sa = .34*max(0, 1-abs(u-.52)/.16) if t > T else 0
    for z, k, c, ak in ((-1, 'isa', ISA, KIR), (1, 'mehmed', MEH, AL)): x = 960+z*d; atli(b, k, x, 806, .86, -z, t*9+(z > 0), hz, .55*hz, sa, at_=dict(col=ak, yele=kar(ak, SIYAH, .6), boyun=.08), ifade=dict(bak=(.8, 0), cat=.9, kas=-.1, agiz=.3*(sa > .05)), bin=dict(pelerin=kar(c, SIYAH, .25), ruz=1.), t=t); kilic(b, x-z*70, 806-330, 190, (-.9 if z < 0 else -math.pi+.9)+(.9*sa*3 if z < 0 else -.9*sa*3), 15, h=90)
    if t > T:
        e = (u-.5)*per
        if 0 < e < .5: [b.ip(yol([(960+math.cos(a)*(20+320*e), 430+math.sin(a)*(20+320*e)), (960+math.cos(a)*(60+420*e), 430+math.sin(a)*(60+420*e))]), rgb('fff0b0'), 8*(1-e/.5)+1, 1., 5, .3) for a in np.arange(0, 6.28, .7)]
def agiz(b, t):
    """Kılıç Musa'nın belinde, eli kabzasında; ağzında önce Timur, sonra iki kardeş yansır."""
    T = T_kil(); u = sm(t, T, y1('F10')+1.2); b.save(); kamera(b, lerp(985, 850, u), lerp(560, 640, u), 1.02+.13*u); so = 6*math.sin(t*1.4)
    b.parca(dik(-200, -200, 2120, 1280), kar(MUS, SIYAH, .10), 'kadife', 0, 1, 0); b.parca(yol([(700, -200), (1010, -200), (1060, 1300), (770, 1300)], True), FIL, 'atlas', 8, 16, 8); [b.kivrim([(x, -60), (x+30*math.sin(i), 500), (x+60*math.sin(i*2.), 1160)], 60, 26) for i, x in enumerate((90, 330, 560, 1230, 1500, 1800))]; [b.parca(yol([(x0, -200), (x1, -200), (x1+z*90, 1300), (x0+z*70, 1300)], True), KAFT, 'kadife', 16, 50, 26) for x0, x1, z in ((-280, 520, -1), (1200, 2240, 1))]; [b.kordon(yol([(x, -200), (x+z*80, 1300)]), ALTIN, 20, h=10) for x, z in ((520, -1), (1200, 1))]
    p = egri([(-280, 96+so), (960, 170+so), (2200, 96+so), (2200, 330+so), (960, 404+so), (-280, 330+so)]); b.parca(p, KIREM, 'atlas', 24, 50, 30); [b.kivrim([(-260, 140+44*i+so), (960, 214+44*i+so), (2180, 140+44*i+so)], 18, 11, p) for i in range(5)]
    k = 1-(1-ln(t, T-.1, T+.8))**2.6; b.save(); b.tasi(lerp(1500, 0, k), lerp(-300, 0, k)+so*.5); P = agiz_yolu(); w = agiz_en(len(P)); A = serit(P, w); b.parca(A, rgb('dfe6ee'), 'atlas', 70, 26, 20, dokuH=0); I = serit(P[5:]+np.array([0, 6]), np.maximum(6, w[5:]-58))
    b.save(); b.kirp(I); g = K10('kardeşleri')-.9; a = sm(t, g, g+.7); at_ = sm(t, T+.30, T+.85)
    if at_ > 0 and a < 1: b.save(); b.tasi(820, 690); b.don(-.17); b.kat(at_); b.parca(dik(-1200, -500, 1200, 500), rgb('3c7680'), 'kadife', 72, 20, 4); bk = lerp(-.2, -.75, sm(t, K10('ona')-.2, K10('ona')+.1)); yarim(b, 'timur', 0, -22+3*math.sin(t*1.5), .84, -1, .02*math.sin(t*1.1), uz=900, bak=(bk, .25), cat=.5, kas=.1, goz=.95*kirp_goz(t, K10('adam')+.2)); b.restore(); b.restore()
    if a > 0: b.save(); b.tasi(856, 720); b.don(-.19); b.olc(.74); b.tasi(-960, -590); b.kat(a); bas(b, 'kkar', _kar_yer, 1., pay=500); carpis(b, t); b.restore(); b.restore()
    # çeliğin kendi ışığı yansımanın üstünde kalır: kılıç olduğu unutulmaz
    n = P[6:]; ww = w[6:]; b.boya(serit(n+np.stack([ww*0, -ww*.30], 1), 26), (255, 255, 255), .42, 7); b.boya(serit(n+np.stack([ww*0, ww*.33], 1), 20), (255, 255, 255), .30, 9); [b.boya(yol([(x, 300), (x+70, 300), (x-70, 1100), (x-140, 1100)], True), (240, 246, 255), .20, 16) for x in (420, 1330, 1500)]
    for q in (g-.05, y1('F10')+.35):                                                       # pırıltı ağız boyunca geçer
        v = ln(t, q, q+.95)
        if 0 < v < 1: X = lerp(-500, 2400, v); b.isik(yol([(X, 200), (X+150, 200), (X-60, 1100), (X-210, 1100)], True), (255, 255, 250), .85, 40); b.isik(yol([(X+230, 200), (X+270, 200), (X+60, 1100), (X+20, 1100)], True), (255, 255, 250), .6, 14)
    b.restore(); b.ip(yol(P+np.stack([w*0, -w/2+20], 1)), rgb('8fa2b8'), 7, 1., 3, .3); b.ip(yol(P+np.stack([w*0, w/2-14], 1)), rgb('ffffff'), 5, 1., 3, .3)
    b.save(); b.tasi(1580, 540); b.don(-.19); b.parca(egri([(14, -46), (380, -40), (430, -60), (440, 44), (380, 44), (14, 50)]), rgb('3a2030'), 'kadife', 88, 20, 16); [b.kordon(yol([(60+62*i, -44), (84+62*i, 46)]), ALTIN, 7, h=4) for i in range(6)]; b.parca(egri([(-104, -158, 's'), (-58, -128), (4, -84), (28, -30), (28, 34), (4, 88), (-58, 132), (-104, 162, 's'), (-82, 112), (-40, 66), (-24, 2), (-40, -62), (-82, -108)]), ALTIN, 'sirma', 96, 20, 16); [b.parca(daire(-100, y_, 27), ALTIN, 'sirma', 100, 18, 14) for y_ in (-156, 160)]; b.restore()          # kısa ve ağza doğru kıvrık balçak: düzü haça benziyordu
    K_ = KIM['musa']; kol(b, [(2240, -60), (2230, 330), (1836, 470)], 250, 150, K_['kaf'], 'kadife', 118, ten=K_['y']['ten'], els=3.7, a=math.pi-.1); b.restore(); b.restore()
AGL = isik_((-.44, -.70, .55), (1.10, .94, .74), (.30, .29, .32), (.12, .10, .08), [], (960, 300, 1500, ((255, 226, 170), (190, 150, 110), (60, 60, 80)), (0, .45, 1), .5), 1.02, ruz=.2)
def sahne(t, S):
    b = Bez(S)
    if t < T_kil(): otag(b, t); return b, otag_isik(t), None
    agiz(b, t); return b, AGL, None
kare = kareci(sahne)
