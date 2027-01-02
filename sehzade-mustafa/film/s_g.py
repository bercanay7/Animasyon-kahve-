"""G: Beyaz. Sabah, son yürüyüş, son perde; dışarıda bekleyen at."""
from ortak import *
from s_b import levha, KISI, GIY
from s_a import perde_kapi, PRC
from s_d import minik
from s_e import alin_, _gokalin
from s_c import kilic
from s_f import _cadiri
from s_a import yatay
from esya import kese_
from el import MANSET, SON_EL
KISI['bekci'] = dict(KISI['kapici'], sac=rgb('3a2618'), tel=MUREKKEP, sakal='kisa', renk=rgb('7a5a74'), burun=9, en=-6, kk=1.5, yas=.2); GIY['bekci'] = (rgb('5f6b8a'), lambda: nokta(KUM), KUM, None, HARDAL)
KISI['ulak'] = dict(KISI['kapici'], sakal='yok', biyik=1., sac=rgb('3a2618'), tel=MUREKKEP, renk=CAGLA, burun=2, en=4); GIY['ulak'] = (rgb('8a6a4a'), None, KUM, None, LACIVERT)
KISI['gor'] = dict(KISI['kapici'], sakal='kisa', sac=rgb('6e655c'), tel=rgb('4e463f'), renk=rgb('8a7a6a'), burun=4, en=0, yas=.55); GIY['gor'] = (rgb('8f8272'), lambda: nokta(rgb('6e6254')), KUM, None, rgb('5d5346'))
KISI['seyisb'] = dict(KISI['kapici'], sakal='uzun', sac=rgb('b9b2a6'), tel=rgb('8a8378'), renk=rgb('7c4a44'), burun=8, en=8, yas=.6); GIY['seyisb'] = (rgb('6d6a72'), lambda: bulut(rgb('57545c')), KUM, None, rgb('4a4048'))
KISI['yahya'] = dict(KISI['asker'], burun=12, en=-12, cu=6, kk=1.35, sakal='kisa', sac=rgb('2a1c16'), tel=rgb('4a342a')); GIY['yahya'] = (rgb('4a5a70'), None, KUM, None, NAR)
SAB1, SAB2 = rgb('dcae8c'), rgb('f8e0b0')
def _mm(k, d): KISI[k].setdefault('yas', d)
# ---- G01: armağanlar yola çıkar
def _sabah(b):
    d = dik(-200, -200, 2700, 900); b.boya(d, SAB1, ton=(0, 0, 0, 640, SAB2)); dag(b, 151, 520, 80, rgb('a9a6b8'), rgb('e2cdb4'), 1000, 1.2, x0=-300, x1=2700); dag(b, 152, 640, 40, rgb('bfae94'), rgb('e6d3ae'), 1000, 1., 20, x0=-300, x1=2700); q = dik(-200, 690, 2700, 1400); b.boya(q, rgb('d6c296'), ton=(0, 690, 0, 1080, rgb('bda67a'))); b.kontur(dik(-200, 688, 2700, 1500), 4, en=90); ordugah(b, 153, 715, 800, 34, .10, .24, None, 0., x0=1700, x1=2600); r = rg(154); [ot_(b, float(x), float(y), float(s), r) for x, y, s in zip(r.uniform(-100, 2600, 50), r.uniform(840, 1060, 50), r.uniform(.6, 1.1, 50))]
def deste(b, x, y, s, c, sv=0.):
    """İki kolun üstüne serilmiş kürk: önden arkaya sarkar, etekleri sallanır."""
    b.save(); b.tasi(x, y); b.olc(s); p = egri([(-58, -20), (-20, -34), (40, -32), (78, -16), (86, 30), (92+sv, 120), (84+sv*1.5, 196), (40+sv*1.6, 210), (-8+sv*1.6, 200), (-52+sv*1.4, 208), (-74+sv, 150), (-66, 50)]); b.boya(p, c); b.save(); b.kirp(p); r = rg(7)
    for i in range(190): u, v = float(r.uniform(-78, 92)), float(r.uniform(-34, 204)); q = max(0., (v+20)/220); b.hat(firca([(u+sv*q, v), (u+sv*q+float(r.uniform(-7, 7)), v+22)], 3.6, uc=(.8, .05)), kar(c, MUREKKEP, .55) if i % 3 else kar(c, AK, .35), .75)
    b.yika(egri([(-80, -10), (100, -10), (100, 24), (-80, 24)]), MUREKKEP, .30, 9); b.restore(); b.kontur(p, 4.4, en=34); et = [(-74+sv, 168), (-52+sv*1.4, 208), (-8+sv*1.6, 200), (40+sv*1.6, 210), (84+sv*1.5, 196), (92+sv, 150)]
    [b.hat(firca([et[k], (et[k][0]+float(r.uniform(-4, 4)), et[k][1]+15)], 5, uc=(.9, .05)), kar(c, MUREKKEP, .4)) for k in range(1, 5)]; b.restore()
def hediye(t, S):
    a, e = s0('G01')-.9, s1('G01')+1.6; b = Tuval(S); u = ln(t, a, e); b.save(); kamera(b, lerp(930, 960, u), lerp(610, 620, u), lerp(1.16, 1.20, u)); levha(b, 'sabah', _sabah, 2900, 1500, -200, -200, 1.); v = 165*(t-a)
    for i, (c, yl, x0) in enumerate(((KIR, rgb('8f8272'), 80), (AL, rgb('7a4326'), -560), (KULA, rgb('5a4630'), -1200))): x = x0+620+v; f_ = v/27.+i*1.7; at(b, x, 985, .98, 1, t*5+i*1.3, c, yl, 1., t=t+i, ortu=rgb('b9ab92'), eyer=True, yer=adimla(v/.98+61*i, 176., 30.), bas=.05*math.sin(v/28.+i)); kisi(b, x+356, 985-1110*.42-6*abs(math.cos(f_)), .42, 1, ['kapici', 'seyis', 'ulak'][i], dict(bak=(.6, .2)), alt='ayak', yur=1., faz=f_, sag=dict(b=(120, 430), a=.1, p='tut'), golge=None); b.hat(firca([(x+389, 985-235), (x+330, 985-262), (x+268, 985-318)], 5, uc=(.8, .8)), NAR)
    b.yika(daire(300, 1042, 120, 12), SEPYA, .5, 8); sirt(b, 300, 1040-1110*.50+nef(t)*.5, .50, None); b.restore(); return b, dict(isik=1700, doy=.95)
# ---- G02: film boyunca giydiği kaftan kenara konur; kese yanında gider
def _sabahic(b):
    _cadiri(b); b.yika(tum(), rgb('ffd9a0'), .30); b.boya(egri([(1240, -100, 's'), (1560, -100, 's'), (1180, 1180, 's'), (760, 1180, 's')]), rgb('ffe7b4'), .30, 40); q = egri([(300, 800), (420, 742), (960, 726), (1500, 742), (1620, 800), (1640, 1200, 's'), (280, 1200, 's')]); kumas(b, q, NAR, saz(rgb('d9a25a'), LACIVERT), 1.5, kay=(300, 740)); b.boya(dik(286, 812, 1634, 834), HARDAL); b.kontur(dik(286, 812, 1634, 834), 4, en=80)
def katkaftan(b, x, y, s=1.):
    "Katlanmış kaftan: üç kat, yakası üstte."
    c, D, ic = mk(); b.save(); b.tasi(x, y); b.olc(s); b.yika(daire(0, 10, 400, 30), MUREKKEP, .55, 16)
    for j, (w_, h_) in enumerate(((372, 0), (360, -62), (350, -122))): p = egri([(-w_, h_-6, 's'), (-w_-10, h_-34), (-w_+6, h_-62), (0, h_-70), (w_-6, h_-62), (w_+10, h_-34), (w_, h_-6, 's'), (0, h_+2)]); kumas(b, p, c, D, 1.1, kay=(-w_+40*j, h_-60), kon=False); b.kontur(p, 5, en=90); kivrim(b, [(-w_+30, h_-20), (-60, h_-12), (w_-90, h_-18)], 4, a=.6)
    y_ = egri([(-120, -186), (-60, -204), (0, -176), (60, -204), (120, -186), (76, -146), (0, -128), (-76, -146)]); b.boya(y_, rgb('d8b48c')); b.desen(y_, nokta(NAR), 0, -190, .8); b.kontur(y_, 4.4, en=50); b.restore()
def soyun(t, S):
    a, k = s0('G02')-2.7, kel('G02', 'Mustafa')-.3; b = Tuval(S); gl = sm(t, a-.1, a+1.1); bi = sm(t, a+1.35, a+2.0); al = sm(t, a+2.0, a+2.55); gi = sm(t, a+2.75, a+3.7); b.save(); kamera(b, 960, lerp(560, 600, ln(t, a, k)), lerp(1.06, 1.14, ln(t, a, k))); sakla(b, 'sabahic', _sabahic, 1.12); y = lerp(330, 742, gl)
    kx, ky = lerp(960, 1420, gi), lerp(y-262, 120, gi*gi); ten, ak = KISI['mus']['ten'], rgb('e6dcc6'); el1 = lambda: yatay(b, lerp(1128, 2150, bi), y+20-60*bi, 1.9, -1, AK, None, ak, ten, 'ver', a=-.04, tohum=7); el2 = lambda: yatay(b, lerp(792, -230, bi), y+20-60*bi, 1.9, 1, AK, None, ak, ten, 'ver', a=-.04, tohum=8)
    (el1() if bi < 1 else None); (el2() if bi < 1 else None); katkaftan(b, 960, y, 1.); kese_(b, kx, ky+20, 1.05, 0., 0., 3*math.sin(t*6)*(gi > 0))
    if al > 0: yatay(b, lerp(2050, kx-4, al), lerp(160, ky+48, al), 1.75, -1, AK, None, ak, ten, 'kalem', a=.10, tohum=7)
    isik_(b, 1180, 300, 900, rgb('ffe2a6'), .30); b.restore(); return b, dict(isik=1100, doy=.95)
# ---- G02: dünya boyanır, ortada kâğıt kalır
def _gundogdu(b): b.boya(tum(), rgb('e9a77c'), ton=(0, 0, 0, 720, rgb('f8dfa8'))); [bulut_(b, *q, rgb('f6e2c8')) for q in ((360, 190, 1.5), (1500, 130, 1.8), (1180, 330, 1.))]; dag(b, 155, 560, 110, rgb('8f86a8'), rgb('e0b89a'), 1100, 1.3); dag(b, 156, 700, 60, rgb('b08a78'), rgb('e6c69a'), 1100, 1., 20); q = dik(-100, 770, W+100, H+100); b.boya(q, rgb('c9a468'), ton=(0, 770, 0, 1080, rgb('a88450'))); b.kontur(dik(-100, 768, W+100, H+200), 5, en=90); ordugah(b, 157, 795, 850, 22, .16, .30, None, 0., bos=lambda x, y: 700 < x < 1240); cadir(b, 300, 1010, 1.5, rgb('b98a5a'), nokta(rgb('e0b878')), .3); r = rg(158); [ot_(b, float(x), float(y), 1.1, r) for x, y in zip(r.uniform(0, 1900, 40), r.uniform(880, 1060, 40))]
def giydi(t, S):
    """Beyaz kumaş bütün kareyi doldurur; parmaklar düğmeleri ilikler, göz yüze çıkar. Sonra çadırın duvarları sabaha açılır; o yerinde kalır."""
    a, g = kel('G02', 'Mustafa')-.3, s0('G01')-.9; u = sm(t, a-.1, a+2.35); z = lerp(3.0, 1.24, u); cx, cy = lerp(1000, 1030, u), lerp(1010, 560, u); dg = max(0., (t-a+.5)*1.7); i = min(2, int(dg)); fr = dg-i; by = 300+74*(i+(sm(fr, .55, 1.) if i < 2 else 0)); in_ = sm(t, a+1.5, a+2.3); cim = (1-in_)*4*math.sin(t*15)*(fr < .55); yu = sm(t, a+1.1, a+2.3)
    def ben(q): q.save(); kamera(q, cx, cy, z); kisi(q, 960, 330+nef(t)*1.4, 1.45, 1, 'mus', dict(bak=(lerp(.35, .8, yu), lerp(.95, -.12, yu)), gul=.30*yu, huz=.15, goz=goz_kirp(t, 4)), egil=.35*(1-yu), alt='ayak', golge=(-40, 26, .30, 26), sag=dict(b=(lerp(34, 112, in_), lerp(by, 505, in_)+cim), a=lerp(-.30, .1, in_), p=pz('kalem', 'dur', in_, .35)), sol=dict(b=(lerp(-26, -150, in_), lerp(by+10, 520, in_)-cim), a=lerp(-.30, .1, in_), p='kalem') if in_ < .9 else None); q.restore()
    A = Tuval(S); A.save(); kamera(A, 960+(cx-960)*.5, lerp(430, 366, u), 1.25+.25*(z-1.24)); sakla(A, 'sabahic', _sabahic, 1.12); A.restore(); ben(A); isik_(A, 1500, 300, 1000, rgb('ffe2a6'), .36); Ai = bas_(A, isik=1100, doy=.95); v = ln(t, a+2.2, g-.1)
    if v <= 0: return Ai
    b = Tuval(S); b.save(); kamera(b, 1010, 500, 1.12); sakla(b, 'gundogdu', _gundogdu, 1.1); b.restore(); ben(b); isik_(b, 1560, 260, 900, rgb('ffe2a6'), .30); Bi = bas_(b, isik=960, doy=.97); im = yayil(Ai, Bi, v, S, 1560, 150, rgb('d9a25a')); q = Tuval(S, saydam=True); ben(q); m = cv2.GaussianBlur(q.dizi()[0][..., 3].astype(np.float32)/255., (0, 0), 1.2)[..., None]
    return (im*(1-m)+erit(Ai, Bi, v)*m).astype(np.uint8)                                   # mürekkep yalnız arkasından geçer; yüzüne ve kaftanına değmez
# ---- G04: koyu kalabalıktan geçen ak
def _kalab(b):
    d = dik(-700, -300, 3900, 1400); b.boya(d, rgb('e0b08a'), ton=(0, -100, 0, 520, rgb('f6dfae'))); ordugah(b, 161, 380, 470, 40, .5, .8, [rgb('b0996a'), rgb('9a8a78'), rgb('a07058'), rgb('7f8a98')], 0., x0=-300, x1=3900); ordugah(b, 167, 380, 470, 4, .5, .8, [rgb('b0996a'), rgb('9a8a78'), rgb('a07058'), rgb('7f8a98')], 0., x0=-640, x1=-340); r = rg(162); r2 = rg(163)
    for k, (y, s, st) in enumerate(((492, .40, 132), (590, .50, 168), (704, .61, 210))):
        for i in range(-int(400/st), int(4200/st)): r_ = r if i >= 0 else r2; asker_(b, -300+i*st+float(r_.uniform(-24, 24))+(st/2 if k == 1 else 0), y+float(r_.uniform(-14, 14)), s, 1 if (i*7+k) % 2 else -1, None, 1000+100*k+i % 16, bak=(.5, .25), golge=(0, 16, .5, 16), mizrak=(i*5+k) % 7 == 0)
def onsaf(b, t, x0, x1, hiz, tohum):
    """Ön sırada, arkası dönük koyu başlar."""
    r = rg(tohum)
    for i in range(int((x1-x0)/420)): x = x0+i*420+float(r.uniform(-70, 70))-hiz; b.save(); b.tasi(x, 985+float(r.uniform(-16, 40))+3*math.sin(t*1.7+i)); b.olc(1.2); b.tasi(0, 60); g = egri([(-60, 100), (-150, 150), (-215, 260), (-230, 460), (230, 460), (215, 260), (150, 150), (60, 100)]); b.boya(g, rgb('2a2233')); b.kontur(g, 5, en=60); bn = egri([(-46, 20), (46, 20), (58, 120), (-58, 120)]); b.boya(bn, rgb('3a2a34')); sa = egri([(-96, 10), (-122, -50), (-96, -112), (-30, -140), (40, -138), (102, -104), (122, -44), (92, 14), (0, 30)]); b.boya(sa, rgb('3d3448')); b.kontur(sa, 5, en=60); [kivrim(b, [(-108+14*k_i, -60+26*k_i), (0, -96+34*k_i), (110-12*k_i, -56+24*k_i)], 3.4, rgb('665a70'), .8) for k_i in range(3)]; b.restore()
def yuru(t, S):
    a, e = s0('G04')-.8, kel('G04', 'Aralarında')-.2; b = Tuval(S); u = ln(t, a, e+4); X = 380+335*(t-a); b.save(); kamera(b, X+60, 560, 1.0); levha(b, 'kalab', _kalab, 4300, 1560, -620, -240, 1.); b.restore(); karart(b, .36, rgb('5a4048'), [(920, 580, 760, .97)]); b.save(); kamera(b, X+60, 560, 1.0); x0 = int((X-1200)//130)*130; yk = lambda x: 960+9*math.sin(x*.0071)+6*math.sin(x*.0193+1); yl = egri([(x0-60, 1500, 's')]+[(x0+130*i, yk(x0+130*i)) for i in range(20)]+[(x0+130*20, 1500, 's')]); b.boya(yl, rgb('c0955e'), ton=(0, 960, 0, 1090, rgb('94703f'))); b.kontur(yl, 4, en=90); isik_(b, X, 620, 520, rgb('fff0cc'), .18); isik_(b, X+30, 1030, 330, rgb('ffe7b8'), .22); b.yika(daire(X+10, 1044, 390, 24), MUREKKEP, .55, 11); atli(b, X, 1038, 1.56, 1, t*6, 'mus', YAGIZ, MUREKKEP, t=t, yuz=dict(bak=(.6, -.05), gul=.15, goz=goz_kirp(t, 4)), ortu=rgb('b9ab92')); b.restore(); return b, dict(isik=960, doy=.95)
def _saf(b):
    b.boya(tum(), rgb('d8a888'), ton=(0, 0, 0, 900, rgb('f2d6a4'))); r = rg(165)
    for y, s, st in ((330, .80, 250), (430, 1.0, 330)): [asker_(b, -60+i*st+float(r.uniform(-20, 20)), y, s, 1, None, 1200+int(st)+i, bak=(.6, .1), golge=(0, 16, .5, 16), alt='ayak') for i in range(int(2100/st)+1)]
def yahya(t, S):
    """Kalabalıkta bir yüz; ışık önünden geçer."""
    a, e = kel('G04', 'Aralarında')-.2, kel('G04', 'Çiçek')-.45; b = Tuval(S); u = ln(t, a, e); lx = lerp(-500, 2500, sm(u, .05, 1.)); p = math.exp(-((lx-1000)/700)**2); b.save(); kamera(b, 960, 540, 1.02+.08*sm(u)); sakla(b, 'saf', _saf, 1.1); kisi(b, 960, 410+nef(t)*1.4, 1.62, 1, 'yahya', dict(bak=(lerp(-.9, .95, sm(u, .15, .9)), -.25), goz=(1.0+.06*p)*goz_kirp(t, 9, 5.5), huz=.25, agiz=.10*p, gul=.05), egil=-.2); karart(b, .34, rgb('5a4048'), [(lx, 560, 1150, .98)]); isik_(b, lx, 600, 760, rgb('fff0cc'), .30); b.restore(); return b, dict(isik=lx, doy=.92)
# dal dal açılan ağaç
def _dal():
    r = rg(171); D = []
    def dal(x, y, a, l, w, d, t0):
        x1, y1 = x+l*math.cos(a), y+l*math.sin(a); m = ((x+x1)/2+l*.10*math.sin(a)*r.choice((-1, 1)), (y+y1)/2-l*.10*math.cos(a)); D.append(((x, y), m, (x1, y1), w, d, t0))
        if d < 5: [dal(x1, y1, a+s+float(r.normal(0, .12)), l*float(r.uniform(.68, .82)), w*.64, d+1, t0+.13) for s in ((-.48, .42) if d % 2 else (-.38, .10, .56))[:3]]
    dal(0, 0, -1.57, 235, 52, 0, 0.); return D
DAL = _dal()
def _ovas(b):
    """Şairin gözündeki sayfa: turkuaz gök, çiçekli çayır, iki yanda dizilmiş ordu."""
    b.boya(tum(), rgb('3c9290'), ton=(0, 0, 0, 780, rgb('bfe0c8'))); [bulut_(b, x, y, s, rgb('f6e2b0'), 1., rgb('b98a4a')) for x, y, s in ((300, 180, 1.35), (1560, 250, 1.5), (1180, 110, .9), (620, 340, .7))]; dag(b, 174, 700, 46, rgb('7fb09a'), rgb('cfe0b4'), 1000, 1., 24); ordugah(b, 176, 742, 772, 20, .20, .34, [rgb('c0785a'), rgb('d9b46a'), rgb('7f93a8'), rgb('b98a9a')], 0., bos=lambda x, y: 560 < x < 1360); r = rg(172); C = [rgb('6d7f8f'), rgb('8a5f48'), rgb('5f7a6a'), rgb('a8704a'), rgb('7a6a8a')]
    [minik(b, x, 842+8*math.sin(i*1.7), 1.5+.2*((i*7) % 3), None, 0, i % 3 == 0, tohum=i*3, yon=1 if x < 960 else -1) for i, x in enumerate(np.linspace(-40, 1960, 32)) if abs(x-960) > 330]
    q = egri([(-200, 836, 's'), (300, 820), (960, 808), (1600, 822), (2200, 840, 's'), (2200, 1400, 's'), (-200, 1400, 's')]); b.boya(q, rgb('bcc983'), ton=(0, 810, 0, 1080, rgb('93ab66'))); b.kontur(q, 5, en=90); [ot_(b, float(x), float(y), 1.1, r) for x, y in zip(r.uniform(-40, 1960, 60), r.uniform(860, 1070, 60))]; F = [rgb('e06a50'), rgb('f2e2b4'), rgb('d98aa0'), rgb('f0b84a')]
    for i, (x, y) in enumerate(zip(r.uniform(-20, 1940, 90), r.uniform(858, 1066, 90))): x, y = float(x), float(y); b.hat(firca([(x, y+16), (x+1, y)], 2.6), rgb('5f7a44')); [b.boya(daire(x+4.6*math.cos(o*1.257), y+4.6*math.sin(o*1.257), 4), F[i % 4]) for o in range(5)]; b.boya(daire(x, y, 2.6), HARDAL)
ALTIN1 = rgb('e6c070')
DAL_BAS, DAL_SUR = (.56, .85, 1.02, 1.16, 1.28, 1.39), (.29, .17, .14, .12, .11, .10)                   # gövde, sonra dal dal: çocuk dal, anası bitmeden başlamaz
_CK = []
def _cicekler():
    """Atlı çiçeğe durur: çiçekler her yerinde birden, seyrekten sıka, yuvarlak bir bahar bulutu gibi açar (at biçiminde kalırsa ya da ayakları en sona kalırsa koyuna benziyor); alttakiler önce kalkar, hepsi dalındaki yerine konar. Yerler atlının ayak ucuna göre."""
    if _CK: return _CK
    r = rg(173); H = []; X_, Y_ = np.meshgrid(np.arange(-420., 460., 4), np.arange(-760., 60., 4)); th = np.arctan2(Y_+335, X_-22); M = np.stack([X_, Y_], -1)[np.hypot((X_-22)/352, (Y_+335)/352) < 1+.055*np.sin(3*th+1)+.02*np.sin(5*th+2)+.04*np.sin(8*th)]
    for i, (p0, m, p1, w, d, t0) in enumerate(x for x in DAL if x[4] >= 2):
        for j in range(3 if i % 2 else 2): H.append((p1, d, float(r.normal(0, 26)), float(r.normal(0, 22)), float(r.uniform(16, 28)), i, j))
    P = [M[int(r.integers(len(M)))]]                                                         # bulutu aralıksız dolduran noktalar: her yeni nokta ötekilere en uzak adaydır
    while len(P) < len(H): A = M[r.integers(0, len(M), 14)]; P.append(A[int(np.argmax(np.min(np.hypot(A[:, None, 0]-np.array(P)[None, :, 0], A[:, None, 1]-np.array(P)[None, :, 1]), 1)))])
    P = sorted(((float(x), float(y)) for x, y in P), key=lambda p: p[0]+float(r.normal(0, 60))); H.sort(key=lambda h: h[0][0]+h[2])
    for (x, y), (p1, d, dx, dy, s, i, j) in zip(P, H):
        ac = .10*min(1., math.hypot(x-4, y+400)/400)+.27*float(r.random()); k_ = .50+.26*max(0., -y/690)*float(r.uniform(.4, 1.))+float(r.uniform(0, .12)); _CK.append((p1, d, dx, dy, s, (x, y), ac, k_, max(k_+float(r.uniform(.55, .85)), DAL_BAS[d]+DAL_SUR[d]*.85), float(r.uniform(-1, 1)), i, j))
    _CK[:] = [_CK[int(o)] for o in r.permutation(len(_CK))]; return _CK
def bahar(b, x, y, g, u, ren):
    """Beş yapraklı bahar çiçeği: dışında ince bir çizgi, ortasında pembelik ve altın tozu."""
    P = [(x+g*.60*math.cos(q*1.257+u), y+g*.60*math.sin(q*1.257+u)) for q in range(5)]; [b.boya(daire(*p, g*.56+1.3), rgb('b98a80'), .85) for p in P]; [b.boya(daire(*p, g*.56), ren) for p in P]; b.boya(daire(x, y, g*.42), ren)
    if g > 7: [b.hat(firca([(x+g*.20*math.cos(q*1.257+u+.628), y+g*.20*math.sin(q*1.257+u+.628)), (x+g*.74*math.cos(q*1.257+u+.628), y+g*.74*math.sin(q*1.257+u+.628))], 1.7, uc=(.9, .2), us=.1), rgb('d3a096'), .8) for q in range(5)]; b.boya(daire(x, y, g*.24), rgb('efb3a6'), .9); [b.boya(daire(x+g*.27*math.cos(q*1.257+u), y+g*.27*math.sin(q*1.257+u), max(1., g*.055)), rgb('c98a3a')) for q in range(5)]; b.boya(daire(x, y, g*.09), rgb('b9603f'))
def agac(t, S):
    """Şairin gözünde: ak atlı, durduğu yerde çiçek açmış bir ağaca döner. Çiçek üstünde tek tek açılır, atıyla birlikte onu içine alır; sonra bulut kalkar, altından büyüyen dallara konar."""
    k0 = kel('G04', 'Çiçek'); a, e = k0-.45, s0('G05')-.6; b = Tuval(S); u = ln(t, a+.15, s1('G04')+1.5); q0 = (t-k0)/1.28; b.save(); kamera(b, 960, 540, lerp(1.10, 1.0, sm(u))+.02*ln(t, a, e)); sakla(b, 'ovas', _ovas, 1.13); ax = lerp(800, 925, sm(t, a-.6, a+1.5)); isik_(b, 960, 440, 860, rgb('fff3d0'), .20+.34*sm(u, .2, .9))
    b.yika(daire(ax+30, 1012, 330, 30), rgb('4a5a34'), .5, 14); yer_ = lambda p1, d, dx=0, dy=0: (ax+20+1.11*(p1[0]+3*d*math.sin(t*1.3+d)+dx), 1008+1.11*(p1[1]+dy))
    b.save(); b.tasi(ax+20, 1008); b.olc(1.11)
    for p0, m, p1, w, d, t0 in DAL:
        v = ln(q0, DAL_BAS[d], DAL_BAS[d]+DAL_SUR[d]); sw = 3*d*math.sin(t*1.3+d)
        if v > 0: Q = np.array(ornek([(p0[0]+sw*.7, p0[1]), (m[0]+sw*.85, m[1]), (p1[0]+sw, p1[1])], 24)); f = np.linspace(0, v*(len(Q)-1), 12); Q = [(float(x), float(y)) for x, y in zip(np.interp(f, np.arange(len(Q)), Q[:, 0]), np.interp(f, np.arange(len(Q)), Q[:, 1]))]; W_ = w*(1-.34*v*np.linspace(0, 1, 12)); b.hat(serit(Q, W_), rgb('6e4a38')); b.altin(serit(Q, W_*.30), .9)
    b.restore()
    if q0 < .62:
        v = sm(q0, .44, .60); b.kat(1-v) if v > 0 else None; atli(b, ax, 1006, 1.06, 1, t*5, 'mus', YAGIZ, MUREKKEP, yur=.8*(1-sm(q0, -.2, .3)), t=t, yuz=dict(bak=(.5, -.1), gul=.25, goz=goz_kirp(t, 4)), ortu=rgb('b9ab92')); b.restore() if v > 0 else None
    for p1, d, dx, dy, s, P, ac, k_, kon, sav, i, j in _cicekler():
        if q0 <= ac: continue
        x, y = yer_(p1, d, dx, dy); X0, Y0 = ax+1.06*P[0], 1006+1.06*P[1]; z = ln(q0, k_, kon); w = z*z*(3-2*z); X = lerp(X0, x, w)+52*sav*math.sin(z*math.pi); Y = lerp(Y0, y, w**.85)-30*math.sin(z*math.pi); g = s*1.13*(1.22-.22*w)*yay_(ln(q0, ac, ac+.26), 1.4)*(1-.34*math.sin(min(1., z*1.15)*math.pi)**.8)*(1+.16*math.sin(ln(q0, kon-.05, kon+.35)*math.pi)); u_ = i+2.4*sav*w; ren = rgb('f8dcd4') if (i+j) % 4 == 0 else rgb('fffaf2')
        if g > .6: bahar(b, X, Y, g, u_, ren)
    r = rg(174)
    for i in range(34): z = ((t-a)*.16+float(r.random())) % 1; x = float(r.uniform(250, 1700))+70*math.sin(t*1.1+i)+160*z; y = 120+float(r.uniform(-60, 200))+900*z; al = sm(q0, 1.9, 2.8); b.save(); b.tasi(x, y); b.don(t*1.6+i); q = egri([(-9, 0), (0, -6), (10, 0), (0, 6)]); b.boya(q, rgb('fffaf2'), al); b.tel(q, rgb('b98a80'), 1.6, .7*al); b.restore()
    b.restore(); return b, dict(isik=960, doy=1.)
# ---- G05: atla veda, dizgin el değiştirir
def _gokveda(b): b.boya(tum(), rgb('c9b9a8'), ton=(0, 0, 0, 760, rgb('efdcb8'))); ordugah(b, 175, 560, 760, 26, .5, 1.2, [rgb('b98a5a'), rgb('a07058'), rgb('c8b48c'), rgb('8f9aa6')], 0.)
def veda(t, S):
    a, e = s0('G05'), s0('G06')-1.0; k = kel('G05', 'dizgini'); b = Tuval(S); gi = sm(t, k+.9, k+2.3); b.save(); kamera(b, 980, 510, lerp(1.0, 1.12, sm(t, a-.6, e))); sakla(b, 'gokveda', _gokveda, 1.15); alin_(b, t, a, e, kol=False, gi=gi)
    # dizgin baştan beri elinde; seyisin avucuna geçer, kendi eli boş kalır, ata gider
    n = 5*math.sin(t*1.5); d = sm(t, k-.35, k+.4); v = sm(t, k+.45, k+.9); w = d*(1-sm(t, k+.95, k+2.0)); g2 = 1-sm(t, k+1.0, k+1.8); xs, ys = 1010, 806; sy = 420*(1-d*g2) if t > k+.9 else 420*(1-d)
    ax, ay = lerp(lerp(900, 1080, gi), 986, w), lerp(lerp(900, 742, gi)+n*.6, ys, w); th = lerp(.1, .60, gi); R_ = (lerp(1500, 1128, gi)-3.05*(39.4*math.cos(th)-100.5*math.sin(th)), lerp(330, 262, gi)+n*.5+3.05*(39.4*math.sin(th)+100.5*math.cos(th)))
    se = d*g2 > 0; E_ = (lerp(ax-88, xs+214, v), lerp(ay+14, ys+34+sy, v)) if se or t < k else (R_[0]-70, 1260)
    def seyis_(f):
        b.save(); b.tasi(xs+130, ys+40+sy); b.olc(-1.7, 1.7); f(); b.restore()
    if se: seyis_(lambda: (yen(b, (-420, 200), (-250, 120), (-96, 6), 160, 84, rgb('7a8a5c'), nokta(KUM), .95, tohum=4, kol_agzi=KUM), (b.kat(1-ln(v, .76, .92)) if v > .76 else None), el(b, -104, 2, -.05, 1.05, 'ver', 1, KISI['asker']['ten']) if v < .92 else None, (b.restore() if v > .76 else None)))
    b.hat(firca([R_, ((R_[0]+E_[0])/2-20, max(R_[1], min(E_[1], 980))+lerp(70, 34, v)*(se or t < k)), E_], 12, uc=(.8, .8)), NAR)
    if se or t < k: b.hat(firca([E_, (E_[0]-24, E_[1]+70), (E_[0]-14, E_[1]+150)], 11, uc=(.8, .5)), NAR)
    if se and v > .62: MANSET[0] = MANSET[0] or SON_EL[0][2]; seyis_(lambda: ((b.kat(ln(v, .62, .82)) if v < .82 else None), el(b, -104, 2, -.05, 1.05, 'tut', 1, KISI['asker']['ten']), (b.restore() if v < .82 else None)))          # avuç dizginin üstüne kapanır
    b.save(); b.tasi(ax, ay); b.olc(1.62); yen(b, (-420, lerp(190, 250, w)), (-250, lerp(190, 140, w)), (-96, 10), 155, 84, *mk()[:2], .95, tohum=7, kol_agzi=mk()[2]); el(b, -104, 8, lerp(-.45, -.1, w), 1.05, pz('tut', 'uzat', v, .3), 1, KISI['mus']['ten']); b.restore()
    b.restore(); return b, dict(isik=980, doy=.92)
# ---- G06-G09: çadır çadır
PRG = [(rgb('b98a4a'), lambda: karanfil(rgb('8a4a2a'), rgb('7f7a48')), .10), (rgb('3f6a5c'), lambda: karanfil(rgb('a9904a'), rgb('6f9478')), .30), (rgb('3a3f6a'), lambda: bulut(rgb('8a7a4a')), .48)]
def perdeg(b, i, ac, t, sl=.1, kk=0.):
    if i < 3: c, D, k = PRG[i]; D = D()
    else: c, D, k = LAL, cintemani(LAL), 0.
    for yn in (1, -1):
        b.save()
        if yn < 0: b.tasi(W, 0); b.olc(-1, 1)
        perde(b, -60, 1010, -60, H+40, c, D, sl, ac, 9, t+(0 if yn > 0 else 1.3), w=6, tohum=3+i if i < 3 else 7); b.restore()
    if k+kk > 0: b.yika(dik(-900, -900, W+900, H+900), MUREKKEP, min(.9, k+kk))
def _bosoda(b, i): c = PRG[i][0]; b.boya(tum(), kar(c, MUREKKEP, .45)); [b.yika(egri([(x, -700), (x+50, -700), (x+80, 1000), (x+10, 1000)]), MUREKKEP, .45, 22) for x in range(-500, 2500, 230)]; q = dik(-900, 930, W+900, H+900); b.boya(q, kar(NAR, MUREKKEP, .25)); b.desen(q, saz(kar(HARDAL, MUREKKEP, .3), MUREKKEP), 0, 930, 1.5, a=.7); s = dik(360, 820, 1560, 950, 24); b.boya(s, kar(ZUMRUT, MUREKKEP, .35)); b.kontur(s, 6, en=90); [b.boya(dik(420+380*j, 740, 720+380*j, 850, 40), kar([HARDAL, NAR, HARDAL][j], MUREKKEP, .3)) for j in range(3)]; [b.kontur(dik(420+380*j, 740, 720+380*j, 850, 40), 5, en=70) for j in range(3)]
def sirtg(b, t, s, y=1040, yr=0., kol=None, don=0., g=.6): b.yika(daire(960, y, 300*s, 36*s), SEPYA, g, 14) if g > 0 else None; b.save(); b.tasi(960+10*math.sin(t*3.1)*yr, y-1130*s+7*abs(math.sin(t*6.2))*yr); sirt(b, 0, nef(t)*1.5, s, faz=t*6.2, yur=.8*yr, kol=kol, egil=don); b.restore()
def cadirlar(t, S):
    """Arkasından: kapalı perde, içerisi, bir sonraki perde."""
    i = 0 if t < s0('G07')-.9 else 1 if t < s0('G08')-.9 else 2; a = [s0('G06'), s0('G07'), s0('G08')][i]-.9; e = [s0('G07'), s0('G08'), s0('G09')][i]-.9; b = Tuval(S); b.boya(tum(), MUREKKEP); tk = [kel('G06', 'Kılıcını'), a+.3, kel('G08', 'şimdi')+1.0][i]; op = [e-1.25, a+.35, e-1.15][i]; u = ln(t, op, op+1.0); bu = sm(t, op+.3, e)
    b.save(); kamera(b, 960, 560, lerp(1.0, 1.22, bu) if i != 1 else lerp(1., 1.1, sm(t, a, e))); _bosoda(b, min(2, i+1) if i < 2 else 2) if u > 0 else None; (b.yika(dik(-900, -900, W+900, H+900), MUREKKEP, [.25, .30, .6][i]) if u > 0 else None); perdeg(b, i, sm(u), t, .10+.5*(u > 0)*(1-u)); b.boya(dik(-900, 944, W+900, H+900), kar(NAR, MUREKKEP, [.0, .2, .4][i])) if u <= 0 or 1 else None; b.restore()
    yr = [1-sm(t, a+.5, a+1.1)+sm(t, op+.2, op+.5), 1., 1-sm(t, a+.5, a+1.1)+sm(t, op+.2, op+.5)][i]; kd = sm(t, tk, tk+.7)*(1-sm(t, tk+1.5, tk+2.2)) if i == 0 else 0
    sirtg(b, t, lerp(.70, .66, bu), yr=min(1, yr), kol=(lerp(202, 262, kd), lerp(622, 548, kd), 'tut', lerp(1.5, .30, kd)) if kd > 0 else None)
    if i == 0:                                                                             # kılıç teslim
        g = sm(t, tk-.3, tk+.5); ck = sm(t, tk+1.1, tk+2.1); x = 1500+560*ck; al = sm(t, tk+.1, tk+.5); b.save(); b.tasi(x+120+500*(1-g), 826+40*ck); b.olc(-1.6, 1.6); yen(b, (-520, 260), (-270, 150), (-96, 6), 160, 84, rgb('8f8272'), None, .95, tohum=4, kol_agzi=KUM); el(b, -104, 2, -.04, 1.1, 'ver', 1, KISI['bekci']['ten']); b.restore(); b.kat(al); kilic(b, x-250, 772+40*ck+14*(1-al), .03, 1.05); b.restore()
    if i == 2:                                                                             # görevli: bekle
        g = sm(t, a+.1, a+.9)*(1-sm(t, op-.2, op+.5)); ko = abs(math.sin(t*8.5))*(kel('G08', 'Bekle') < t < s1('G08')); kisi(b, 1660+620*(1-g), 420+nef(t, 1), 1.12, -1, 'bekci', dict(bak=(.7, lerp(.0, .8, sm(t, kel('G08', 'şimdi'), s1('G08')))), agiz=.26*ko, huz=.5, goz=goz_kirp(t, 6)), sag=dict(b=(lerp(110, 210, sm(t, kel('G08', 'Bekle')-.3, kel('G08', 'Bekle')+.2)), lerp(490, 330, sm(t, kel('G08', 'Bekle')-.3, kel('G08', 'Bekle')+.2))), a=-.9, p='dur'), alt='ayak', golge=(40, 26, .5, 26)) if g > 0 else None; b.yika(dik(1100, -100, W+100, H+100), MUREKKEP, .30*g, 60)
    return b, dict(isik=lerp(700, 1200, i/2), doy=[.9, .85, .8][i])
# iç içe üç çadır: arkasından yürürüz; perdeler iki yandan geçer, ışık geride kalır
CP = (0., 1.72, 3.02)                                                                      # perdelerin derinliği (1 birim ≈ 4 m)
def _yol_():
    """Mustafa'nın derinlikteki yeri: durur, yürür, durur. Hız yumuşak başlar ve biter."""
    a, ac, du = s0('G06')-.9, s0('G07')-1.35, kel('G08', 'Bekle')-.55; T = np.arange(a-2, du+3, .02); v = lambda p, q: np.clip((T-p)/.45, 0, 1)*np.clip((q-T)/.45, 0, 1); P = np.cumsum(.34*(v(a-4, a+1.35)+v(ac+.15, du))*.02); return T, P-np.interp(a+1.35, T, P)-.34
_YT, _YP = _yol_()
def yer_(t): return float(np.interp(t, _YT, _YP))
def _odad(b, z0, z1, cam, c, kr, t, tavan=True):
    """İki perde arasındaki oda: bez yanlar, çatı, ortada yol halısı. kr: karanlık."""
    HW, H0 = 1020, 500; z0 = max(z0, cam+.16); K = lambda z: 1/(z-cam); X = lambda z, x: 960+x*K(z); Y = lambda z, y: H0+(y-H0)*K(z); ck = kar(c, MUREKKEP, kr)
    if z1 <= z0: return
    b.boya(egri([(X(z0, -HW), Y(z0, 1040), 's'), (X(z1, -HW), Y(z1, 1040), 's'), (X(z1, HW), Y(z1, 1040), 's'), (X(z0, HW), Y(z0, 1040), 's')]), kar(rgb('6a2a26'), MUREKKEP, kr*.9))
    if tavan: [b.boya(egri([(X(z0, sn*HW), Y(z0, -420), 's'), (X(z1, sn*HW), Y(z1, -420), 's'), (960, Y(z1, -760), 's'), (960, Y(z0, -760), 's')]), kar(ck, MUREKKEP, .12 if sn < 0 else .3)) for sn in (-1, 1)]
    for sn in (-1, 1): q = egri([(X(z0, sn*HW), Y(z0, -420), 's'), (X(z1, sn*HW), Y(z1, -420), 's'), (X(z1, sn*HW), Y(z1, 1040), 's'), (X(z0, sn*HW), Y(z0, 1040), 's')]); b.boya(q, ck, ton=(X(z0, sn*HW), 0, X(z1, sn*HW), 0, kar(ck, MUREKKEP, .45))); b.kontur(q, 4, en=60)
    n0 = int(math.ceil(z0/.145)); n1 = int(z1/.145)
    for i in range(n0, n1+1):                                                              # bezin dikişleri
        z = i*.145; k = K(z)
        for sn in (-1, 1): sl_ = 14*math.sin(t*1.3+i)*k; b.hat(firca([(X(z, sn*HW), Y(z, -420)), (X(z, sn*HW)+sl_, Y(z, 300)), (X(z, sn*HW), Y(z, 1040))], min(16, 5*k+1.5), uc=(.8, .8)), MUREKKEP, .55); b.hat(firca([(X(z, sn*HW), Y(z, -420)), (960, Y(z, -760))], min(12, 3*k+1), uc=(.8, .8)), MUREKKEP, .40)
    w = 330; n0 = int(math.floor(z0/.24)); n1 = int(z1/.24)+1
    for i in range(n0, n1+1):                                                              # yol halısı: şeritler bize doğru akar
        p, q = max(z0, i*.24), min(z1, (i+1)*.24)
        if q <= p: continue
        c_ = kar((NAR, LACIVERT)[i % 2], MUREKKEP, kr); b.boya(egri([(X(p, -w), Y(p, 1040), 's'), (X(q, -w), Y(q, 1040), 's'), (X(q, w), Y(q, 1040), 's'), (X(p, w), Y(p, 1040), 's')]), c_); m = (p+q)/2; d_ = (q-p)*.36
        if q-p > .12: [b.boya(egri([(X(m, x-70), Y(m, 1040), 's'), (X(m+d_, x), Y(m+d_, 1040), 's'), (X(m, x+70), Y(m, 1040), 's'), (X(m-d_, x), Y(m-d_, 1040), 's')]), kar((HARDAL, NAR)[i % 2], MUREKKEP, kr)) for x in (-190, 0, 190)]
    for x in (-w, w): [b.boya(egri([(X(z0, x+u0), Y(z0, 1040), 's'), (X(z1, x+u0), Y(z1, 1040), 's'), (X(z1, x+u1), Y(z1, 1040), 's'), (X(z0, x+u1), Y(z0, 1040), 's')]), kar(cc, MUREKKEP, kr)) for u0, u1, cc in ((-26, 26, HARDAL), (-12, 12, rgb('3a1f22')))]
def _duzlem(b, i, z, cam, ac, t, kr):
    """z derinliğindeki perde; açılınca iki yana toplanır."""
    d = z-cam
    if d < .10: return
    k = 1/d; kr = kr*sm(d, .10, .50); c, D = (PRG[i][0], PRG[i][1]()) if i < 3 else (LAL, cintemani(LAL)); b.save(); b.tasi(960, 500); b.olc(k); b.tasi(-960, -500)
    for yn in (1, -1):
        b.save()
        if yn < 0: b.tasi(W, 0); b.olc(-1, 1)
        perde(b, -70, 1000, -70, 1046, c, D, .10+.55*ac*(1-ac)*4, ac, 9, t+(0 if yn > 0 else 1.3)+i, w=6, tohum=3+i); b.restore()
    v = egri([(-70, -430, 's'), (960, -770, 's'), (1990, -430, 's'), (1990, -40, 's'), (-70, -40, 's')]); b.boya(v, c); b.desen(v, D, 0, 0, 1.25); b.yika(v, MUREKKEP, .35); b.kontur(v, 6, en=90); [b.altin(dik(-70, y, 1990, y+h), .8) for y, h in ((-66, 9), (-50, 4))]
    b.restore(); q = dik(960-1040*k, 500-1300*k, 960+1040*k, 500+560*k); b.yika(q, MUREKKEP, kr) if kr > 0 else None
def koridor(t, S):
    """Birinci çadır, ikinci çadır, üçüncü. Her perde geçildikçe gün ışığı azalır."""
    p = yer_(t); cam = yer_(t-.32)-1.; b = Tuval(S); b.boya(tum(), MUREKKEP); tk = kel('G06', 'Kılıcını')-.15; o1, o2 = s0('G07')-1.35, float(np.interp(CP[1]-.74, _YP, _YT)) if 0 else None; o2 = float(_YT[int(np.searchsorted(_YP, CP[1]-.72))]); a1, a2 = sm(t, o1, o1+1.15), sm(t, o2, o2+1.25); yr = min(1, max(0, (yer_(t+.05)-yer_(t-.05))/.034)); K = lambda z: 1/(z-cam)
    KR = (.06, .30, .52); Cz = [PRG[0][0], PRG[1][0], PRG[2][0], rgb('5a2a2a')]; b.save(); b.tasi(0, 3*abs(math.sin(t*6.2))*yr)
    gec = lambda i: 1-sm(t, float(_YT[int(np.searchsorted(_YP, CP[i]))]), float(_YT[int(np.searchsorted(_YP, CP[i]))])+.45)                  # perdeyi geçtiği an kararmaz: öndeki hali yarım saniyede söner
    def ben(g=.6):
        k = K(p); s = .66*k; kd = sm(t, tk, tk+.6)*(1-sm(t, tk+1.45, tk+2.1)); b.save(); b.tasi(960, 0); b.tasi(-960, 0); sirtg(b, t, s, y=500+540*k, yr=yr, kol=(lerp(202, 356, kd), lerp(622, 462, kd)-40*math.sin(kd*math.pi), pz('dur', 'tut', kd, .25, .07), lerp(math.pi/2, .06, kd), (lerp(169, 196, kd), lerp(438, 452, kd))) if kd > 0 else None, don=.55*math.sin((t-s0('G07'))*2.1)*sm(t, s0('G07')+.9, s0('G07')+1.4)*(1-sm(t, s0('G08')-1.2, s0('G08')-.6)), g=g); b.restore()
        if kd > 0 or 0 < t-tk < 2.6:                                                       # kılıcı uzatır, kapıdaki el alır
            g = sm(t, tk-.1, tk+.75); ck = ln(t, tk+1.25, tk+2.25)**2; hx, hy = 960+356*s, 500+540*k-1130*s+470*s; x = hx+118+1150*ck; b.kat(sm(t, tk+.05, tk+.4)); kilic(b, x-60, hy+150*ck, .05+.25*ck, 1.0); b.restore(); b.save(); b.tasi(x+250+560*(1-g), hy+52+190*ck); b.don(.25*ck); b.olc(-1.55, 1.55); yen(b, (-620, 300), (-300, 160), (-96, 6), 160, 84, rgb('8f8272'), None, .95, tohum=4, kol_agzi=KUM); el(b, -104, 2, -.04, 1.1, 'ver', 1, KISI['bekci']['ten']); b.restore()
    def minder(z, i):
        k = K(z)
        for sn in (-1, 1):
            x, y = 960+sn*760*k, 500+540*k; q = egri([(x-206*k, y-64*k), (x-176*k, y-112*k), (x, y-104*k), (x+176*k, y-112*k), (x+206*k, y-64*k), (x+180*k, y-10*k), (x, y-16*k), (x-180*k, y-10*k)]); b.boya(q, kar(LACIVERT, MUREKKEP, .18)); b.desen(q, nokta(SAFRAN), x, y, 1.5*k, a=.55); b.kontur(q, 5, en=70); q = egri([(x-118*k+sn*30*k, y-150*k), (x-96*k+sn*30*k, y-206*k), (x+sn*30*k, y-196*k), (x+96*k+sn*30*k, y-206*k), (x+118*k+sn*30*k, y-150*k), (x+98*k+sn*30*k, y-98*k), (x+sn*30*k, y-106*k), (x-98*k+sn*30*k, y-98*k)]); b.boya(q, kar((HARDAL, NAR)[i % 2], MUREKKEP, .36)); b.kontur(q, 5, en=60)
    # en uzaktan yakına
    _odad(b, CP[1], CP[2]+.02, cam, PRG[2][0], .55, t) if a2 > 0 else None
    if a2 > 0:
        _duzlem(b, 3, CP[2], cam, 0., t, .46); z = CP[2]-.42; k = K(z); isik_(b, 960+560*k, 500+120*k, 520*k, rgb('ffb060'), .5+.04*math.sin(t*9)); s = .66*k; yw = s0('G08'); kisi(b, 960+470*k, 500+540*k-1138*s, s, -1, 'bekci', dict(bak=(.8, .1), huz=.4, goz=goz_kirp(t, 6)), sag=dict(b=(90, 500), a=.1), alt='ayak', golge=None)
    one = lambda c: (b.yika(daire(960, 500+540*K(p), 198*K(p), 24*K(p)), SEPYA, .6*c, 14), b.kat(c), ben(0.), b.restore()) if c > 0 else None
    if p > CP[1]: ben(.6*(1-gec(1)))
    if a1 > 0: _duzlem(b, 2, CP[1], cam, a2, t, .30); _odad(b, CP[0], CP[1], cam, PRG[1][0], .28, t); [minder(z, i) for i, z in enumerate((1.46, 1.02, .58)) if z > cam+.25]; (_duzlem(b, 2, CP[1], cam, a2, t, .30) if 0 else None)
    if CP[0] < p <= CP[1]: ben(.6*(1-gec(0)))
    if p > CP[1]: one(gec(1))
    _duzlem(b, 0, CP[0], cam, a1, t, .05); _odad(b, cam, CP[0], cam, rgb('c8b48c'), .05, t)
    if p <= CP[0]: ben()
    else: one(gec(0))
    b.restore(); return b, dict(isik=lerp(700, 1200, sm(t, o1, o2+2)), doy=lerp(.92, .8, sm(t, o1, o2)))
def beklet(t, S):
    """Omzunun üstünden: görevli eliyle durdurur, gözlerini indirir. Arkasında son perde."""
    a, k, e = kel('G08', 'Bekle'), kel('G08', 'şimdi'), s1('G08'); g = s0('G09')-.9; b = Tuval(S); f = 1+.03*math.sin(t*9)+.02*math.sin(t*23); b.save(); kamera(b, lerp(960, 1010, sm(t, a-.6, g)), 540, 1.02+.07*sm(t, a-.6, g)); b.boya(tum(), rgb('2a1216')); b.save(); b.tasi(-260, -220); b.olc(1.32); perde(b, -60, 960, -80, 1040, LAL, cintemani(LAL), .10, 0, 9, t, w=6, tohum=7); b.tasi(1920, 0); b.olc(-1, 1); perde(b, -60, 972, -80, 1040, LAL, cintemani(LAL), .10, 0, 9, t+1.3, w=6, tohum=7); b.restore(); b.yika(dik(-300, -300, W+300, H+300), rgb('160c14'), .62); isik_(b, 1660, 640, 620*f, rgb('ffb060'), .42)
    el_ = sm(t, a-.35, a+.15)*(1-.55*sm(t, k+.5, e+.5)); ko = abs(math.sin(t*8.5))*((a < t < a+.45) or (k < t < e)); in_ = sm(t, k+.1, k+1.0)*(1-sm(t, e+.9, e+1.5)); ak = sm(t, e+.5, e+1.2)
    kisi(b, 1290, 430+nef(t, 1)*1.3, 1.22, -1, 'bekci', dict(bak=(lerp(.75, lerp(.45, -.7, ak), max(in_, ak)), lerp(.02, .95, in_)), agiz=.28*ko, huz=.45+.5*in_, kas=.15, goz=lerp(1., .72, in_)*goz_kirp(t, 6)), egil=.05+.45*in_, sag=dict(b=(lerp(96, 232, el_), lerp(500, 296, el_)), a=lerp(.1, -1.12, el_), p='dur'), alt='ayak', golge=(50, 30, .5, 30))
    b.save(); b.tasi(430, 560+nef(t)*1.6); sirt(b, 0, 0, 1.95, alt='yok', egil=.08*math.sin(t*.9)-.35*ak); b.restore(); b.yika(dik(-300, -300, 760, H+300), rgb('160c14'), .34, 60); b.restore(); karart(b, .34, rgb('120a12'), [(1240, 560, 980*f, .95)]); return b, dict(isik=1560, doy=.82)
def sonperde(t, S):
    """Filmin adı belirdiğindeki kare. Perde kalkar, ak girer, perde düşer."""
    a, e = s0('G09')-.9, s1('G12'); kl = e+1.3; gr = e+2.5; du = e+4.1; b = Tuval(S); b.boya(tum(), MUREKKEP); yk = ln(t, du+.5, BK+.1); yk = (yk-.14*(1-math.exp(-yk/.14)))/(1-.14*(1-math.exp(-1/.14))); z = lerp(.58, .99, sm(t, a+.7, e+2.))*(1+.085*yk); b.save(); kamera(b, 960, 1010, z, 960, 1010); ac = .36*sm(t, kl, kl+1.1)*(1-sm(t, du, du+.7)); ic = sm(t, gr, gr+1.5); q = (t-du-.5); sl = .12+.30*sm(t, kl, kl+.6)+(1.5*math.exp(-max(0, q)*.20)-.30)*sm(q, 0, .5); s = .628; yr = (1-sm(t, a+.4, a+1.2)) if t < e else sm(t, gr-.1, gr+.2)*(1-sm(t, gr+1.6, gr+2.))
    if ac > .004: b.boya(dik(300, -60, 1620, 940), rgb('3a1f22')); isik_(b, 960, 420, 620, rgb('c98a4a'), .35); b.boya(dik(300, 860, 1620, 940), rgb('4a1a1e'))
    kk = sm(t, kl-.5, kl+.3)*(1-sm(t, gr+.1, gr+.6)); kol = (lerp(202, 340, kk), lerp(622, 268, kk), pz('dur', 'tut', kk, .45), lerp(math.pi/2, -.95, kk), (lerp(180, 292, kk), lerp(438, 398, kk))) if kk > 0 else None; fig = lambda: sirtg(b, t, lerp(s, s*.90, ic), y=lerp(1035, 914, ic), yr=yr, kol=kol)
    gc_ = gr+.66
    if t > gc_ and t < du+.9: fig(); b.yika(dik(700, -60, 1220, 940), MUREKKEP, .45*sm(t, gc_, gr+1.6))
    perdeg(b, 3, ac, t, sl); b.boya(dik(-900, 930, W+900, H+900), NAR); b.kontur(dik(-62, -66, W+62, 932), 9, en=80)
    if t <= gc_: fig()
    elif t < gr+1.6: b.save(); b.kirp(dik(500, 926, 1420, 1200)); fig(); b.restore()                        # ayakları eşikten en son geçer
    if t > du+1.2:                                                                         # kapanan perdenin üstünden bir bulut gölgesi geçer: bekleyiş donmuş sanılmaz, içeriye dair bir şey de söylemez
        u = ln(t, du+1.2, du+8.6); X = lerp(-1500, 2300, u); p = egri([(X-900, -400), (X-420, -460), (X+260, -430), (X+760, -200), (X+880, 300), (X+640, 760), (X+820, 1250), (X-500, 1300), (X-980, 900), (X-760, 420), (X-1060, 60)]); b.yika(p, rgb('241016'), .46, 150); b.A.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0, 120), MaskFilter=bul(150)))
    b.restore(); return b, dict(isik=lerp(1700, 960, sm(t, e, e+5)), doy=lerp(1., .9, sm(t, du, du+2)))
# ---- bekleyen at
def ruz(t): return lerp(1., 0., sm(t, RZ0, RZ0+1.6)) if t < RZ1 else sm(t, RZ1, RZ1+2.2)
def atz(t):
    """Atın kendi saati: ruz'un toplamı. Rüzgâr kesilince yavaşlayıp durur, dönünce kaldığı yerden başlar; kuyruk tek karede yer değiştirmez."""
    u, w = min(1., max(0., (t-RZ0)/1.6)), min(1., max(0., (t-RZ1)/2.2)); return min(t, RZ0)+1.6*(u-u**3+u**4/2)+2.2*(w**3-w**4/2)+max(0., t-RZ1-2.2)
def _disari(b): b.boya(tum(), rgb('c3c0b4'), ton=(0, 0, 0, 640, rgb('efdcb4'))); dag(b, 181, 500, 60, rgb('b3aa9c'), rgb('e0cfae'), 1000, 1.); dag(b, 182, 590, 30, rgb('c9b48a'), rgb('e6d6ae'), 1000, .8, 12); q = dik(-100, 640, W+100, H+100); b.boya(q, rgb('dac699'), ton=(0, 640, 0, 1080, rgb('c6ad7c'))); b.kontur(dik(-100, 638, W+100, H+200), 4, en=90); r = rg(183); [kivrim(b, [(float(x), float(y)), (float(x)+30, float(y)-5), (float(x)+float(w), float(y)+2)], 2.6, SEPYA, .4) for x, y, w in zip(r.uniform(0, 1900, 40), r.uniform(700, 1060, 40), r.uniform(60, 160, 40))]; ordugah(b, 184, 655, 690, 12, .12, .2, None, 0., bos=lambda x, y: x > 900)
def atgolge(b, x, y, s, u):
    """Atın yerdeki gölgesi; u: uzama."""
    k = lerp(.5, 1.9, u); q = lambda p: (x+s*(p[0]-p[1]*k), y+s*(-p[1]*-.16*(.6+.5*u))); P = [(-170, -150), (-166, -226), (-60, -252), (60, -262), (150, -372), (204, -398), (300, -300), (320, -262), (230, -300), (176, -200), (150, -150), (0, -140)]; A = egri([q(p) for p in P]); b.yika(A, rgb('4a3a46'), .42, 5); [b.yika(firca([q((a, 0)), q((a+6, -170))], 20*s, uc=(.8, 1), us=.1), rgb('4a3a46'), .42, 4) for a in (-118, -100, 96, 116)]
def serce(b, x, y, s, yon, uc, t, bas=0.):
    """Serçe. uc: 1 uçar, 0 konmuş. bas: başını çevirir."""
    b.save(); b.tasi(x, y); b.olc(s*yon, s); K1, K2 = rgb('8a6242'), rgb('d9c6a4')
    if uc < .5: [b.hat(firca([(x_, 12), (x_+2, 26)], 3), SEPYA) for x_ in (-3, 7)]
    q = egri([(-62, 14, 's'), (-58, 4, 's'), (-22, -8), (4, -18), (22, -10), (22, 6), (6, 18), (-14, 15)]); b.boya(q, K2, ton=(0, -18, 0, 14, K1)); b.kontur(q, 3.4); hx, hy = 22+2*bas, -20; h = daire(hx, hy, 14, 13); b.boya(h, K1); b.boya(daire(hx+3, hy+6, 9, 6), K2); b.kontur(h, 3.2); yb = 1 if bas > -.5 else -1; b.boya(egri([(hx+12*yb, hy-3, 's'), (hx+24*yb, hy+1, 's'), (hx+12*yb, hy+4, 's')]), MUREKKEP); b.boya(daire(hx+5*yb, hy-3, 2.4), MUREKKEP)
    if uc < .5: w = egri([(10, -10), (-8, -12), (-40, 4, 's'), (-16, 8), (6, 2)]); b.boya(w, kar(K1, MUREKKEP, .25)); b.kontur(w, 2.8)
    else:
        v = math.sin(t*44)
        for d_ in (0, 10): w = egri([(8-d_, -8, 's'), (-8-d_, -34*v-10), (-34-d_, -52*v-4, 's'), (-20-d_, -18*v), (-12-d_, 0, 's')]); b.boya(w, kar(K1, MUREKKEP, .2), .9); b.kontur(w, 2.8)
    b.restore()
SK0, SK1 = bq(9.4), RZ0+.05                                                                 # serçe boş eyere konar; rüzgâr kesilince kaçar
def eyerkusu(b, t):
    if not SK0-1.1 < t < SK1+1.3: return
    X, Y = 440, 525
    if t < SK0: u = ln(t, SK0-1.1, SK0); u = 1-(1-u)**2; serce(b, lerp(-60, X, u), lerp(250, Y, u)-60*math.sin(u*math.pi), 1.05, 1, 1, t)
    elif t > SK1: u = (t-SK1)/1.1; serce(b, X-520*u*u-60*u, Y-760*u+120*u*u, 1.05, -1, 1, t)
    else:
        z = t-SK0; hp = [2.9, 6.6, 7.05]; n = sum(z > h for h in hp); dx = [0, 26, 8, -14][n]; px = [0, 0, 26, 8][n]; hu = ln(z, hp[n-1], hp[n-1]+.22) if n else 1.; yn = [1, 1, -1, -1][n]; cv = abs(math.sin(t*9))*(any(0 < t-bq(c) < .7 for c in (10.4, 16.2, 21.2))); ba = -1. if (z*.37) % 1 > .62 and z < 14 else 0.
        serce(b, X+lerp(px, dx, hu), Y-22*math.sin(hu*math.pi)-3*cv, 1.05, yn, 0, t, ba)
def disari(t, S, k=None):
    k = k or {}; b = Tuval(S); u = ln(t, BK-1, RZ1); rz = ruz(t); rk = k.get('renk', 1-.93*sm(t, RZ1+.2, RZ1+3.2)); b.save(); kamera(b, 960, 560, 1.0); sakla(b, 'disari', _disari, 1.02); sl = rz*(.9*math.sin(t*1.25)+.5*math.sin(t*2.3+1)); q = t-BK
    gk = egri([(1180, 1010), (1290, 880), (1700, 880), (2100-0, 960), (2200, 1060), (1400, 1050)]); b.yika(gk, rgb('4a3a46'), .35, 20); ge = sal(t, bq(12.2), bq(16.8)); tt = math.sin(t*38)*.05*ge+.02*rz*math.sin(t*2)       # çadır ipi gerilir
    cadir(b, 1400, 960, 2.55, LAL, cintemani(LAL), k.get('ac', 0.), 0., buyuk=False, sal=sl, ic=rgb('4a2024'), yum=.5); K = (958+0, 372); YK = (700, 1000)
    for (x0, y0), (x1, y1), g in (((980, 690), YK, ge), ((1826, 690), (2030, 1000), 0)): m = ((x0+x1)/2, (y0+y1)/2+lerp(30+6*sl, -2, g)+60*tt); b.hat(firca([(x0, y0), m, (x1, y1)], 7, uc=(.9, .9), us=.1, n=40), SEPYA)
    b.hat(firca([(YK[0]-6, YK[1]-44), (YK[0]+8, YK[1]+16)], 17, uc=(1, .4), us=.2), rgb('8a5a36')); b.kontur(dik(YK[0]-14, YK[1]-46, YK[0]+4, YK[1]+12, 5), 3.4); r = rg(186)
    for x, y in zip(r.uniform(0, 1900, 26), r.uniform(1000, 1078, 26)): [b.hat(firca([(float(x)+6*j, float(y)), (float(x)+9*j+5*sl, float(y)-16), (float(x)+13*j+13*sl, float(y)-30)], 4, uc=(.9, .05)), rgb('7f8a5c'), .8) for j in (-1, 0, 1)]
    if not k.get('atsiz'):
        bo = lerp(.62, .0, sm(t, bq(21.3), bq(23))) if t < RZ1+3 else k.get('boyun', lerp(0., .25, sm(t, RZ1+3, RZ1+7))); ku = .9*max(0, sal(t, bq(3.2), bq(4.4), 2))+.8*max(0, sal(t, bq(9.0), bq(10.1), 2))+.7*max(0, sal(t, bq(17.4), bq(18.4), 2)); kl = .9*max(0, sal(t, bq(6.3), bq(6.8)))+.9*sm(t, bq(19.0), bq(19.3))*(1-sm(t, bq(20.3), bq(20.8)))+.8*sm(t, bq(21.5), bq(22))*(1-sm(t, RZ1+5, RZ1+6)); ax, ay, yn = k.get('ax', 470), 985, k.get('yon', 1); atgolge(b, ax, ay, 1.5, u)
        at(b, ax, ay, 1.5, yn, k.get('faz', .0), YAGIZ, MUREKKEP, k.get('yur', 0.), bas=lerp(.25, -.08, sm(t, bq(21.3), bq(23.2))), boyun=bo, goz=goz_kirp(t, 7, 4.6) if not RZ0 < t < RZ1 else 1., kuyruk=ku+.25*sl, kulak=kl, t=atz(t), ortu=rgb('b9ab92'), golge=False, soluk=.5*max(0, math.sin(t*1.5))*rz)
        if 'dizgin' in k: k['dizgin'](b)
        elif yn > 0: bx, by = ax+1.5*(300-70*bo), ay-1.5*(318-150*bo); b.hat(firca([(bx, by), ((bx+YK[0])/2+30, max(by+150, 930)), (YK[0]-4, YK[1]-30)], 7, uc=(.9, .9), n=40), NAR)
        if 'ax' not in k: eyerkusu(b, t)
        if bq(4.6) < t < bq(20): z = t-BK; fx, fy = ax-120+260*math.sin(z*.9)+60*math.sin(z*5.1), ay-470+70*math.sin(z*1.7)+30*math.sin(z*7.3); b.boya(daire(fx, fy, 4.2), MUREKKEP); [b.hat(firca([(fx, fy), (fx+7*s, fy-8-3*math.sin(t*90))], 3), MUREKKEP, .5) for s in (-1, 1)]
    if 'ek' in k: k['ek'](b)
    b.restore(); return b, dict(isik=lerp(300, 120, u), doy=.08+.86*rk, leke=.15)
def bekle(t, S): return disari(t, S)
def gorevli(t, S):
    """Aynı kare: görevli çıkar, yüzünü kapar."""
    a, e = s0('G13'), s1('G13'); o = sm(t, a-.5, a+.2)*(1-sm(t, a+2.2, a+3.)); g = sm(t, a-.2, a+2.2); gd = 1-sm(t, e+.25, e+1.25)          # aynı kadrajda sonraki plana geçilir: görevli bir anda kaybolmaz, dağılır
    def ek(b):
        h = sm(t, a+.5, a+1.3); sr = (4.5*math.sin(t*9.5)+2.5*math.sin(t*6.1))*h*(.55+.45*math.sin(t*1.7)); x, y, s = lerp(1400, 1180, g), lerp(930, 1018, g), lerp(.36, .50, g); b.yika(daire(x, y, 130, 13), SEPYA, .5*g*gd, 8); b.kat(sm(t, a-.2, a+.25)*gd)
        kisi(b, x, y-1110*s+sr, s, -1, 'gor', dict(bak=(.4, .95), goz=lerp(1, .05, h), huz=1., gul=-.8, agiz=.10*h), alt='ayak', yur=1-sm(t, a+1.6, a+2.3), faz=t*4.2, egil=1.9*h, sag=dict(b=(lerp(110, 84, h), lerp(490, 92, h)), d=(lerp(120, 150, h), lerp(380, 300, h)), a=lerp(.1, -1.75, h), p='dur'), sol=dict(b=(lerp(200, 90, h), lerp(490, 420, h)), a=.2, p='tut')); b.restore()
    return disari(t, S, dict(ac=.9*o, ek=ek, renk=0.))
def seyisbasi(t, S):
    """Dizgini alır, atı çadırın önünden geçirir. At kapının önünde bir an durur."""
    a = s0('G14'); k = kel('G14', 'dizgininden'); ge = sm(t, a-.7, a+1.9); al = sm(t, k-.3, k+.2); v = t-k-.8; R_ = lambda q: 0. if q <= 0 else q*q/.7 if q < .35 else q-.175; d = 205*(R_(v)-R_(v-2.7)+R_(v-4.0)); hz = ln(v, 0, .35)-ln(v, 2.7, 3.05)+ln(v, 4.0, 4.35); du = sal(t, k+3.5, k+4.9); ax = 470+d; xs = lerp(2150, 1060, ge)+d; dn = ln(t, k+.42, k+.58); yo = -math.cos(math.pi*dn); yo = math.copysign(max(.5, abs(yo)), yo); wa = max(1-sm(ge, .90, .99), hz); ip = sm(t, k-.3, k+.5); bo_ = lerp(.25, .16, sm(t, a-.5, a+.6))*(1-du)          # önceki planla aynı boyun: kesmede baş oynamaz
    def dz(b):
        bo = bo_; bx, by = ax+1.5*(300-70*bo), 985-1.5*(318-150*bo); hx, hy = xs+lerp(-75, -31, dn), 985-1110*.50+225; Q0 = ornek([(bx, by), ((bx+700)/2+30, max(by+150, 930)), (696, 970)], 40)
        Q = Q0*(1-ip)+ornek([(bx, by), ((bx+hx)/2, max(by, hy)+26), (hx, hy), (hx+5, hy+90), (hx-5, hy+180)], 40)*ip if ip > 0 else Q0; b.hat(firca([tuple(q_) for q_ in Q], 7, uc=(.9, .9), n=40), NAR)               # ip kazıktan çözülür, ucu adamın elinden sarkar
    def ek(b): b.yika(daire(xs, 990, 130, 13), SEPYA, .5, 8); kisi(b, xs, 990-1110*.50+4*math.sin(t*5)*wa, .50, yo, 'seyisb', dict(bak=(.6, .55), huz=.6, gul=-.3, goz=goz_kirp(t, 3)), alt='ayak', yur=wa, faz=t*5.2, egil=.3, sag=dict(b=(lerp(-55, lerp(-75, -35, dn), al)/.5/yo, lerp(490, lerp(430, 470, dn), al)), a=-.1 if yo < 0 else 2.8, p='tut'))
    return disari(t, S, dict(renk=0., ek=ek, dizgin=dz, boyun=bo_, ax=ax, yon=1, yur=.64*hz, faz=d/41))
# ---- boş eyer
PB, PO = kel('G14', 'babasının')-.1, kel('G15', 'o attan')-.5
def _yolcad(b):
    d = dik(-400, -200, 4700, 1300); b.boya(d, rgb('c9c2b2'), ton=(0, -100, 0, 560, rgb('ece0c6'))); dag(b, 191, 330, 50, rgb('b3aa9c'), rgb('d8ccb4'), 1100, 1., x0=-400, x1=4700); q = dik(-400, 520, 4700, 1300); b.boya(q, rgb('d5c6a4')); r = rg(192)
    for i in range(18): cadir(b, -250+i*275+float(r.uniform(-30, 30)), 640+float(r.uniform(-10, 24)), 1.0+float(r.uniform(-.1, .25)), [rgb('bfae90'), rgb('a9a294'), rgb('c8b8a0'), rgb('9fa0a0')][i % 4], None, .15 if i % 3 == 0 else 0.)
def boseyer(t, S):
    """At geçer; önünden geçtiği her asker ayağa kalkar."""
    a = PB; X = 500+245*(t-a); b = Tuval(S); b.save(); kamera(b, X+60, 560, 1.0); levha(b, 'yolcad', _yolcad, 5100, 1500, -400, -200, 1.); r = rg(193)
    for i in range(54):
        ar = i < 27; x = -140+(i % 27)*172+(86 if ar else 0)+float(r.uniform(-22, 22)); z = float(r.uniform(-.25, .25))
        if abs(x-X) > 1150: continue
        k = sm(t, a+(x-500)/245-2.5+z, a+(x-500)/245-1.3+z); s = (.47 if ar else .56)+.02*(i % 3); asker_(b, x, lerp(585, 318, k)-(8 if ar else 0)+nef(t, i), s, -1 if x > X+40 else 1, kar([rgb('8f8272'), rgb('7f8a98'), rgb('9a8a78')][i % 3], MUREKKEP, .1), 1300+i, bak=(.7, lerp(.35, .25, k)), yuz=dict(huz=.75*k, gul=-.35*k, goz=goz_kirp(t, i)), egil=lerp(.8, .1, k), golge=(0, 10, .35, 10), alt='ayak')
    x0 = int((X-1300)//130)*130; ky = lambda x: 866+13*math.sin(x*.0071)+9*math.sin(x*.0193+1); set_ = egri([(x0-60, 1500, 's')]+[(x0+130*i, ky(x0+130*i)) for i in range(22)]+[(x0+130*22, 1500, 's')]); b.boya(set_, rgb('cdbb94')); b.kontur(set_, 3.6, en=90); [b.hat(firca([(x_+dx, ky(x_)+dy+6), (x_+dx*1.9, ky(x_)+dy-22)], 3.2), rgb('8f8058'), .8) for x_ in range(x0, x0+2860, 65) for dx, dy in ((-7+(x_*7 % 11), (x_*13) % 40), (6, (x_*13) % 40))]; sx = X+690; b.yika(daire(sx, 1018, 150, 14), SEPYA, .5, 8); kisi(b, sx, 1018-1110*.64+5*math.sin(t*5), .64, 1, 'seyisb', dict(bak=(.3, .8), huz=.5, gul=-.4), alt='ayak', yur=1., faz=t*5, sag=dict(b=(-80, 470), a=2.8, p='tut'), egil=.5); at(b, X, 1040, 1.80, 1, t*5, YAGIZ, MUREKKEP, .68, boyun=.28, kulak=.2, t=t, ortu=rgb('b9ab92')); b.hat(firca([(X+507, 1040-507), (X+560, 1040-396), (sx-53, 1018-1110*.64+299)], 7, uc=(.9, .9)), NAR); b.restore(); return b, dict(isik=960, doy=.10)
# ---- ordu ayağa kalkar
def _genis(b): b.boya(tum(), rgb('d8cfbc'), ton=(0, 0, 0, 400, rgb('ece0c6'))); dag(b, 195, 250, 40, rgb('b3aa9c'), rgb('d8ccb4'), 1100, 1.); q = dik(-100, 300, W+100, H+100); b.boya(q, rgb('d9cba8'), ton=(0, 300, 0, 1080, rgb('c6b48c'))); ordugah(b, 196, 320, 430, 40, .18, .34, [rgb('bfae90'), rgb('a9a294'), rgb('c8b8a0'), rgb('9fa0a0')]); b.yika(egri([(1960, 560), (1300, 610), (700, 760), (-60, 830), (-60, 900), (720, 830), (1320, 670), (1960, 610)]), rgb('efe3c4'), .8, 14)
YRD = ornek([(-160, 870), (700, 795), (1300, 640), (2050, 585)], 200)
def ordu(t, S):
    a, e = PO, s0('G16')-.8; u = ln(t, a-1.5, e+1.5); b = Tuval(S); b.save(); kamera(b, 960, 560, lerp(1.10, 1.0, sm(t, a, e))); sakla(b, 'genis', _genis, 1.12); p = YRD[int(199*u)]; r = rg(197); L = []
    for i in range(150):
        x, y = float(r.uniform(-60, 1980)), float(r.uniform(470, 1070)); yy = float(np.interp(x, YRD[:, 0], YRD[:, 1]))
        if -74 < y-yy < 40+46*(y-yy > 0): continue
        L.append((y, x, math.hypot(x-p[0], (y-p[1])*1.8), float(r.random())))
    for y, x, d, q in sorted(L)+[]: 
        k = sm((float(p[0])+300-x)/260+q*.4); s = lerp(.30, .78, (y-470)/600); b.save(); b.tasi(x, y); b.yika(daire(6*s, 2, 60*s, 9*s), SEPYA, .5, 3); b.restore(); b.save(); b.tasi(x, y); yo = (float(p[0])-x)/55; yo = math.copysign(max(.64, min(1., abs(yo))), yo); b.olc(s*1.6*yo, s*1.6); iq = int(q*997); minik(b, 0, 0, 1.12, None, 0., sm(k, .05, .75) if iq % 3 == 1 else 0., k=k, tohum=iq, huz=.7*k); b.restore()
    s = float(np.interp(p[1], [585, 870], [.21, .38])); at(b, float(p[0]), float(p[1])+20, s, 1, t*5, YAGIZ, MUREKKEP, 1., boyun=.28, t=t, ortu=rgb('b9ab92')); kisi(b, float(p[0])+390*s, float(p[1])+14-1110*s*.40, s*.40, 1, 'seyisb', dict(bak=(.3, .8)), alt='ayak', yur=1., faz=t*5); b.restore(); return b, dict(isik=300, doy=.09)
# ---- ahır
def _ahir(b):
    """Ahır: ardına kadar açık kapıdan ordugâh görünür; duvarda tahta, askıda keçeler, yerde saman ve kova."""
    b.boya(tum(), rgb('7a6450')); [b.kontur(dik(-100, -40+74*i, W+100, 34+74*i), 3.4, en=90) for i in range(12)]; r = rg(202); [kivrim(b, [(x, y), (x+w*.5, y+6), (x+w, y-2)], 2.2, rgb('54422f'), .5) for x, y, w in zip(*(map(float, v) for v in (r.uniform(600, 1900, 44), r.uniform(0, 850, 44), r.uniform(40, 130, 44))))]
    q = dik(-100, 860, W+100, H+100); b.boya(q, rgb('b39a6c')); k = dik(100, 172, 552, 902); b.save(); b.kirp(k)                                                           # kapının ardı: gök, tepe, çadırlar, toprak
    b.boya(k, rgb('bccfd0'), ton=(0, 170, 0, 640, rgb('f2e2b8'))); dag(b, 181, 612, 46, rgb('a9b0a8'), rgb('dcd3b0'), 700, .8); b.boya(dik(60, 690, 600, 960), rgb('d6bf8a'), ton=(0, 690, 0, 900, rgb('c2a468'))); ordugah(b, 183, 700, 760, 7, .34, .56, [rgb('c0785a'), rgb('d9b46a'), rgb('8f9fae'), rgb('b98a9a')], 0.); [b.tel(daire(float(x), float(y), 30, 7), SEPYA, 2.4, .35) for x, y in zip(r.uniform(110, 540, 9), r.uniform(790, 890, 9))]; b.yika(dik(60, 150, 600, 300), rgb('3a3038'), .35, 40); b.restore()
    for d in (dik(58, 176, 106, 904), dik(546, 176, 594, 904), dik(40, 122, 612, 180)): b.boya(d, rgb('5f4a38')); b.kontur(d, 6, en=80)
    [kivrim(b, P, 2.6, rgb('3c2d22'), .7) for P in ([(74, 200), (80, 520), (72, 880)], [(566, 210), (574, 560), (564, 880)], [(60, 150), (320, 156), (590, 148)])]; b.yika(egri([(106, 900), (546, 900), (1300, 1080), (200, 1080)]), rgb('f6e6c0'), .6, 26)
    [b.hat(firca([(float(x), float(y)), (float(x)+float(w), float(y)-8)], 3), rgb('8a7450'), .7) for x, y, w in zip(r.uniform(0, 1900, 120), r.uniform(890, 1070, 120), r.uniform(20, 70, 120))]
    for x in (700, 1120, 1540): d = dik(x, -20, x+32, 870); b.boya(d, rgb('5a4636')); b.kontur(d, 5, en=90); kivrim(b, [(x+10, 20), (x+15, 420), (x+9, 850)], 2.4, rgb('3c2d22'), .6)
    d = dik(640, 196, W+100, 218); b.boya(d, rgb('6a5240')); b.kontur(d, 4.5, en=90)                            # askı sırığı, üstünde atların keçeleri
    for x, w, h, c, ds in ((792, 236, 176, LAL, cintemani(LAL)), (1222, 214, 150, rgb('4f7fa0'), nokta(AK, 46)), (1650, 226, 168, ZUMRUT, karanfil(SAFRAN, rgb('9cc08a')))):
        p = egri([(x, 196, 's'), (x+w, 194, 's'), (x+w+5, 196+h*.5), (x+w-4, 198+h, 's'), (x+w*.5, 206+h), (x+5, 199+h, 's'), (x-4, 196+h*.5)]); b.boya(p, c); b.desen(p, ds, x, 196, .8); b.yika(egri([(x+w*.62, 196), (x+w*.70, 196), (x+w*.68, 206+h), (x+w*.58, 206+h)]), MUREKKEP, .35, 9); b.kontur(p, 5, en=70); [b.altin(firca([(x+10+16*i, 199+h), (x+10+16*i, 215+h)], 4.5, uc=(.9, .5))) for i in range(int((w-10)/16))]
def _kova(b, x, y, s=1.):
    """Tahta kova: iki çember, içinde su."""
    b.save(); b.tasi(x, y); b.olc(s); b.yika(daire(14, 2, 92, 16), SEPYA, .5, 9); p = egri([(-74, -112, 's'), (74, -112, 's'), (58, -4, 's'), (0, 6), (-58, -4, 's')]); b.boya(p, rgb('8a6a48')); [kivrim(b, [(x0, -106), (x0*.9, -50), (x0*.8, -2)], 2.4, rgb('4a3626'), .7) for x0 in (-44, -14, 18, 48)]; [b.hat(firca([(-70+5*i, -92+54*i), (0, -84+55*i), (70-5*i, -92+54*i)], 9, uc=(1, 1)), rgb('5a5348')) for i in (0, 1)]; b.kontur(p, 5, en=50); a_ = daire(0, -112, 74, 17); b.boya(a_, rgb('5f7f86')); b.kontur(a_, 5, en=40); b.hat(firca([(-40, -114), (-6, -119), (30, -115)], 3.4), rgb('cfe0dc'), .8); b.restore()
def _saman(b):
    """Kapının yanında ot yığını: atın ayakları yığının ardından çıkar."""
    r = rg(204); p = egri([(-160, 1160, 's'), (-160, 812), (-60, 776), (40, 806), (118, 868), (186, 950), (232, 1040), (262, 1160, 's')]); b.yika(egri([(-160, 1180), (60, 980), (250, 1000), (330, 1100), (300, 1180)]), SEPYA, .45, 18); b.boya(p, rgb('c2a257'), ton=(0, 780, 0, 1100, rgb('8f7440'))); b.save(); b.kirp(p)
    for i in range(150): u, v = float(r.uniform(-.1, 1)), float(r.uniform(0, 1)); x, y = lerp(-150, 250, u), lerp(790+190*max(0, u)**1.5, 1110, v); a_ = float(r.normal(.55, .5)); L_ = float(r.uniform(34, 84)); b.hat(firca([(x, y), (x+L_*.5*math.cos(a_), y+L_*.5*math.sin(a_)-5), (x+L_*math.cos(a_), y+L_*math.sin(a_))], 3.4, uc=(.7, .2)), (rgb('e0c77c'), rgb('a3823f'), rgb('7b6233'), rgb('d4b666'))[i % 4], .9)
    b.restore(); b.kontur(p, 5, en=70); [b.hat(firca([(x, y), (x+.5*dx, y-.6*dy), (x+dx, y-dy)], 3.6, uc=(.9, .2)), (rgb('c9a552'), rgb('7b6233'), MUREKKEP)[i % 3], .9) for i, (x, y, dx, dy) in enumerate(((-30, 782, -16, 30), (10, 796, 14, 34), (52, 818, 26, 26), (88, 846, 34, 22), (126, 880, 34, 24), (160, 922, 36, 16), (196, 972, 34, 14), (70, 830, 6, 34), (216, 1014, 30, 6)))]
def ahir(t, S):
    """Yıllardır yolladığı atlar kapıya döner."""
    a, e = s0('G16'), s1('G16'); k = kel('G16', 'bir at'); b = Tuval(S); b.save(); kamera(b, lerp(900, 980, sm(t, a, e+5.2)), 560, 1.0+.05*sm(t, a, e+5.2)); sakla(b, 'ahir', _ahir, 1.06); g = sm(t, k-.6, k+2.2)
    for i, (x, c, yl) in enumerate(((1040, KIR, rgb('8f8272')), (1450, AL, rgb('7a4326')), (1860, KULA, rgb('5a4630')))): u = sm(t, k+.5+.55*i, k+1.5+.55*i); at(b, x, 960-14*(i % 2), 1.28, -1, 0, c, yl, 0., boyun=lerp(1.05, .0, u), bas=lerp(.35, -.05, u), kulak=.7*u, goz=goz_kirp(t, i+2), eyer=False, t=t+i, kuyruk=.2*math.sin(t*.9+i))
    b.save(); b.kirp(dik(105, 175, 2000, 1200)); x = lerp(-420, 262, g); yr = 1-sm(t, k+1.9, k+2.5); at(b, x, 985, 1.28, 1, t*5*yr, YAGIZ, MUREKKEP, yr, boyun=.1, t=t, ortu=rgb('b9ab92')); b.restore(); _saman(b)
    r = rg(203); [b.hat(firca([(float(x), 812.), (float(x)+float(e_)*.5, 800-float(h)*.6), (float(x)+float(e_), 800-float(h))], 3.6, uc=(.9, .2)), (rgb('c9a552'), rgb('a98a44'), rgb('d9bd72'))[i % 3]) for i, (x, e_, h) in enumerate(zip(r.uniform(640, 1900, 210), r.uniform(-26, 26, 210), r.uniform(8, 44, 210)))]
    m = dik(620, 800, W+100, 872); b.boya(m, rgb('6a5240')); b.kontur(m, 6, en=90); [kivrim(b, [(640+330*i, 826+9*(i % 2)), (760+330*i, 832), (900+330*i, 824)], 2.6, rgb('3c2d22'), .6) for i in range(4)]; _kova(b, 742, 1012, .9); karart(b, .42, rgb('3a3038'), [(330, 560, 1000, .9), (1200, 620, 700, .45)]); b.restore(); return b, dict(isik=300, doy=.14)
k_ = kel
PLAN = [('soyun', s0('G02')-2.7, soyun, dict(sure=.9, erit=True)), ('giydi', k_('G02', 'Mustafa')-.3, giydi, None), ('hediye', s0('G01')-.9, hediye, None), ('yuru', s0('G04')-.9, yuru, None), ('yahya', k_('G04', 'Aralarında')-.2, yahya, None), ('agac', k_('G04', 'Çiçek')-.45, agac, dict(sure=.7, erit=True)), ('veda', s0('G05')-.6, veda, dict(sure=.9, erit=True)), ('koridor', s0('G06')-.9, koridor, None), ('beklet', kel('G08', 'Bekle')-.5, beklet, None), ('sonperde', s0('G09')-.9, sonperde, None), ('bekle', BK, bekle, None), ('gorevli', s0('G13')-.6, gorevli, None), ('seyisbasi', s0('G14')-.7, seyisbasi, None),
        ('boseyer', PB, boseyer, None), ('ordu', PO, ordu, None), ('ahir', s0('G16')-.8, ahir, None)]
