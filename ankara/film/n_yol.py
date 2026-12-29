"""Y: yol. Sis, iki at, perdeli tahtırevan, yanında yürüyen tek kişi. Film burada başlar, F05'te bu yola geri gelir."""
from ortak import *
import s_f
from s_e1 import gen
from s_f import KY_, badem
def T0(): return 0.
# ---- sabahın dünyası (ilk ışık, sis, kavaklar)
def _y_gok(b): gok(b, 1500, 760, rgb('6f8fa8'), rgb('f6c9a0'), 34, None, 15, tohum=41, ton=.05); [bulut(b, x, y, s, rgb('f0c4b0'), .6, tohum=i+410, ic=rgb('fbe6d2'), en=1.9, h=6) for i, (x, y, s) in enumerate(((300, 210, .9), (1000, 330, 1.0), (1750, 180, .8)))]
def _y_dag(b):
    for P, c, c2, s in (([(-60, 230), (300, 90), (640, 190), (1080, 40), (1560, 200), (2050, 70), (2600, 190), (3060, 110)], '7c93a6', '8aa0ae', 101), ([(-60, 330), (700, 270), (1500, 330), (2300, 270), (3060, 330)], '8a9c94', '7d9088', 102)): q = tepe(b, P, rgb(c), h=5, kabH=16); tarla(b, q, P, s, rgb(c), rgb(c2), 12, 130, .7, .2)
def kavak(b, x, y, s, i=0, col=rgb('5f7a52')):
    """Kavak: ince uzun; yolun iki yanındaki sıra."""
    b.save(); b.tasi(x, y); b.olc(s); b.parca(serit(ornek([(0, 10), (2, -60), (0, -150)], 8), np.linspace(13, 8, 8)), KAHVE, 'iplik', 10, 6, 5, aci=1.57); r = _r(420+i)
    for k in range(5): h0 = -80-72*k; w = (44, 52, 47, 36, 20)[k]; p = egri([(-w, h0+20), (-w*.8+r.uniform(-5, 5), h0-50), (r.uniform(-6, 6), h0-104), (w*.8+r.uniform(-5, 5), h0-46), (w, h0+22), (0, h0+44)]); b.parca(p, kar(col, KEMIK, .03*k), 'kece', 12+3*k, 22, 13); b.kivrim([(-w*.3, h0+20), (0, h0-30), (w*.1, h0-80)], 12, 5, p)
    b.restore()
def _y_orta(b):
    b.tasi(0, 420); P = [(-60, 190), (800, 160), (1700, 196), (2700, 158), (3700, 190), (4600, 166), (5460, 190)]; q = tepe(b, P, rgb('96a07a'), h=9, kabH=20); tarla(b, q, P, 103, rgb('a0a880'), rgb('839270'), 22, 140, .8, .2); [kavak(b, x, 200+10*math.sin(x), .66+.09*(i % 3), i) for i, x in enumerate((180, 330, 470, 1190, 1320, 2050, 2210, 2360, 2500, 3300, 3440, 4200, 4330, 4460, 5150))]
def _y_yer(b):
    b.tasi(0, 260); P = [(-60, 60), (1000, 30), (2100, 66), (3300, 34), (4400, 64), (5460, 40)]; q = tepe(b, P, rgb('98985a'), h=16, kabH=26); tarla(b, q, P, 104, rgb('a4a262'), rgb('82905a'), 30, 150, .85, .22); yolcuk(b, [(-60, 262), (1300, 244), (2600, 268), (3960, 250), (5460, 262)], (84, 104), rgb('d8c8a4'), 26); ot(b, np.linspace(20, 5400, 64)+34*np.sin(np.arange(64)*2.7), 480, 1.6, rgb('74844a'), 25, 0., rgb('e8e0f0'))
SOGUK = isik_((.46, -.60, .52), (.70, .68, .80), (.27, .30, .42), (.08, .08, .10), [], (1500, 720, 1500, ((255, 214, 176), (188, 170, 186), (84, 108, 146)), (0, .42, 1), .70), 1.10, parla=.7, ruz=.6)
ILIK = isik_((.50, -.56, .56), (1.28, 1.00, .70), (.32, .32, .38), (.14, .10, .07), [], (1500, 640, 1600, ((255, 232, 170), (246, 188, 130), (120, 138, 160)), (0, .42, 1), .80), 1.02, parla=.7, ruz=.6)
def sis(b, t, y, s, a, n=6, hiz=9., tohum=430, col=rgb('e4e4e6'), h=60, x0=-1900, ad=780):
    """Alçak sis: üst üste ince tül şeritler, uçları sivrilir; yuvarlak bulut değil."""
    for i in range(n):
        r = _r(tohum+i); x = x0+ad*i+((hiz*t*(1 if i % 2 else 1.4)) % ad)+r.uniform(-90, 90); w = s*r.uniform(760, 1080); k = s*r.uniform(34, 58); Y = y+r.uniform(-34, 34)*s+7*math.sin(t*.5+i); d = 10*math.sin(t*.7+i*2)
        p = egri([(x-w/2, Y+6, 's'), (x-w*.30, Y-k*.55+d), (x-w*.05, Y-k), (x+w*.22, Y-k*.62-d), (x+w/2, Y-4, 's'), (x+w*.24, Y+k*.55), (x-w*.02, Y+k*.72+d), (x-w*.28, Y+k*.5)]); b.boya(p, tuple(col), a*.92, 24*s) if h > 100 else b.parca(p, col, 'tul', h+i, 60, 7, a=a, kal=.5, dokuH=.25)          # öndeki sis yumuşak: ayağı kesen keskin kenar buz gibi duruyordu
def tabut(b, t=0.):
    """Kutunun içinde: örtülü tabut, başucunda padişahın kavuğu."""
    p = dik(-128, -180, 128, -116, 8); b.parca(p, rgb('7c1420'), 'kadife', 19, 14, 10); b.kordon(yol([(-120, -170), (120, -170)]), ALTIN, 5); [b.parca(daire(x, -146, 9), ALTIN, 'sirma', 20, 6, 6, ol=.5) for x in (-84, -28, 28, 84)]
    q = dict(KIM['bayezid']['sar']); b.save(); b.tasi(6, -186); sarik(b, 0, -14, q.pop('en')*.33, q.pop('boy')*.33, tohum=1, **q); b.restore()
def kafile(b, t, d, kalkik=0., isik=0., musa=True, mk=None, xm=-262, g=1., ruz=.5, faz=None):
    """Sola yürüyen tahtırevan (kutu x=0'da durur, yer d kadar geri kayar) ve yanında Musa."""
    f = d*.043+.4 if faz is None else faz; tahtirevan(b, 0, KY_, 1., -1, f, g, t, isik, perde=ruz, aortu=rgb('2f2a44'), kalkik=kalkik, ici=(lambda c: tabut(c, t)) if kalkik > .01 else None)
    if musa: m = dict(ifade=dict(bak=(.75, .25), kas=-.05, cat=.5, goz=.95*kirp_goz(t, 2.6, 6.1, 9.9, 12.4)), kol1=((-34, 74), (22, 128)), kol2=((44, 72), (52, 126))); m.update(mk or {}); boydan(b, 'musa', xm, KY_+44, 1.02, -1, faz=d*.05, yur=g, t=t, **m)
def dunya_(b, t, d, cx, cy, z, kay=0.):
    """kay: uzak katmanların kayması için d'den çıkarılan pay (uzun yolda kenar görünmesin)."""
    e = d-kay
    b.save(); b.tasi((960-cx)*.02, -(cy-560)*.05); bas(b, 'ygok', _y_gok, pay=170); b.restore(); b.save(); kamera(b, cx*.25+900-e*.03, 560+(cy-560)*.4, 1+(z-1)*.35); gen(b, 'ydag', _y_dag, 3000, 800, .7, -600, 330); b.restore()
    b.save(); kamera(b, cx*.6+600-e*.35, 560+(cy-560)*.7, 1+(z-1)*.65); gen(b, 'yorta', _y_orta, 5400, 1300, .7, -1500, 0); sis(b, t, 640, 1.2, .62, 9, 14., 430, h=30, x0=-1900, ad=520); sis(b, t+20, 700, 1.0, .5, 9, 20., 455, h=34, x0=-1900, ad=520); b.restore()
    b.save(); kamera(b, cx, cy, z); [gen(b, 'yyer', _y_yer, 5400, 900, .7, x, 388) for x in (-2900+d-5380, -2900+d) if x+5400 > cx-960/z-200 and x < cx+960/z+200]; b.restore()
def kam(t):
    """Geniş yol -> perdenin aralığı -> Musa'nın yüzü."""
    a, c, e = ykel('Y01', 'Tabutta'), ykel('Y01', 'yanında'), y0('Y02')
    from s_h import kf
    return kf(t, (0., (-150, 560, .80)), (a-.9, (-90, 600, .98)), (a+1.0, (-10, 640, 1.80)), (c-.35, (-20, 636, 1.88)), (c+1.05, (-250, 610, 1.86)), (e-.25, (-262, 578, 2.02)), (e+1.0, (-268, 545, 2.70)), (e+3., (-268, 542, 2.80)))
def y1_(b, t, L=True):
    d = 118*(t+3.); cx, cy, z = kam(t); dunya_(b, t, d, cx, cy, z); b.save(); kamera(b, cx, cy, z); a = ykel('Y01', 'Tabutta'); c = ykel('Y01', 'yanında'); e = y0('Y02')
    ka = sm(t, a-.25, a+.75)*(1-sm(t, c-.1, c+.7)); bk = sm(t, e-.4, e+.1); kafile(b, t, d, 1.45*ka*(1+.08*math.sin(t*2.6)), .30, mk=dict(ifade=dict(bak=(lerp(.75, .55, bk), lerp(.30, .02, bk)), kas=.12*bk, cat=.5-.2*bk, goz=(.92+.12*bk)*kirp_goz(t, 2.6, 6.1, 9.9, 12.2))), ruz=.45+.5*ka)
    a_ = 1-.75*sm(t, 5, 12.5); sis(b, t, KY_+8, 1.0, .42*a_, 8, 26., 440, h=150, x0=-1900, ad=470); sis(b, t+9, KY_+120, 1.5, .46*a_, 7, 34., 470, h=156, x0=-1900, ad=560); b.restore()
    b.boya(dik(-60, 600, 1980, 1140), (226, 224, 230), .42*a_, 70)
    u = sm(t, e+.05, e+.55)*(1-sm(t, e+2.6, e+3.0)); adlik(b, 'Musa', 1385, 800, MUS, u, 58)
def isik_y(t): return harman(SOGUK, ILIK, sm(t, 6.5, 13.))
def sahne(t, S): b = Bez(S); y1_(b, t); return b, isik_y(t), None
kare = kareci(sahne)
