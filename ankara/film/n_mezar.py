"""H06: Bursa, mezar başı. Sarı ile yeşil iki yanda; duvarda Mehmed'in gölgesi atına binip küçülür. Gözler karşılaşmaz."""
from ortak import *
from s_h import kf
from s_k import sanduka
import s_e
K6 = lambda s, son=False: ykel('H06', s, son)
def T0(): return y0('H06')-1.3
def _oda(b):
    b.parca(tum(), rgb('b9a888'), 'keten', 0, 1, 0); [b.dikis(yol([(-60+(20 if j % 2 else 0), 70+j*58), (1980, 70+j*58)]), rgb('98876a'), 40, 12, 3, .7, 2.) for j in range(9)]; b.parca(dik(-80, 520, 2000, 800, 2), rgb('2d6470'), 'keten', 8, 14, 8); r = _r(741)
    for i in range(17):
        for j in range(2): x, y = -10+124*i+(62 if j else 0), 592+126*j; b.parca(egri([(x, y-50, 's'), (x+50, y, 's'), (x, y+50, 's'), (x-50, y, 's')]), (rgb('3f8f98'), rgb('2f5f9c'))[(i+j) % 2], 'atlas', 13, 12, 9); gunes_(b, x, y, 19, rgb('e8dcc0'), KIZIL, 10, 18)
    b.kordon(yol([(-60, 520), (1980, 520)]), ALTIN, 9, h=5); b.kordon(yol([(-60, 800), (1980, 800)]), ALTIN, 9, h=5)
    A = egri([(806, 470, 's'), (806, 250), (838, 180), (960, 96, 's'), (1082, 180), (1114, 250), (1114, 470, 's')]); b.parca(A, rgb('f6d9a2'), 'atlas', 3, 14, -6, dokuH=0); b.kordon(A, rgb('8f5a3a'), 20, h=12, met=0); [b.kordon(yol([(x, 130), (x, 470)]), rgb('6a4a34'), 9, h=6, met=0) for x in (884, 960, 1036)]; [b.kordon(yol([(806, y), (1114, y)]), rgb('6a4a34'), 9, h=6, met=0) for y in (260, 366)]
    P = [(-60, 806), (960, 798), (1980, 806)]; q = tepe(b, P, rgb('8f7f66'), h=14, kabH=20); b.parca(egri([(350, 880, 's'), (1570, 880, 's'), (1760, 1200, 's'), (160, 1200, 's')]), rgb('7a1c2a'), 'kece', 24, 16, 8); b.kordon(egri([(382, 900, 's'), (1538, 900, 's'), (1706, 1190, 's'), (214, 1190, 's')]), ALTIN, 7)
def golge_atli(b, t):
    """Mehmed'in arkasındaki duvarda: atlı gölgesi döner, gider, küçülür."""
    a = K6('Mehmed')-.1; u = ln(t, a+.15, K6('gidenlerdendi', True)+.7)
    if u <= 0 or u >= 1: return
    al = sm(u, 0, .16)*(1-sm(u, .82, 1)); q = sm(u, .22, 1.); s = math.exp(lerp(math.log(1.02), math.log(.16), q)); x, y = lerp(1560, 1830, q), lerp(812, 560, q); g = Bez(b.S, saydam=True); g.save(); kamera(g, *kam(t)); s_e.sancak(g, x-84*s, y-6*s, s, MEH, t, 1, ruz=1.4); atli(g, 'mehmed', x, y, s, 1, t*7.5, 1, .4, bin=dict(pelerin=MEH, ruz=1.), t=t); g.restore(); m = g.dizi()[0][..., 3].astype(np.float32)/255; return cv2.GaussianBlur(m, (0, 0), 2.2*b.S)*al
def kam(t): return kf(t, (T0()-.6, (960, 560, 1.14)), (K6('Mehmed')-.3, (960, 566, 1.08)), (K6('tepeden'), (1180, 540, 1.24)), (K6('gidenlerdendi', True)+.3, (1180, 540, 1.26)), (K6('Musa')-.1, (960, 500, 1.52)), (y1('H06')-.5, (960, 500, 1.60)), (y1('H06')+1.6, (960, 520, 1.50)))
def mezar(b, t):
    b.save(); kamera(b, *kam(t)); bas(b, 'mzoda', _oda, 1.4, pay=170); a, c, e = K6('yüzüne'), K6('bakabildi'), K6('bilmiyorum'); y_ = K6('gömdüler')
    so = 1.2*math.sin(t*1.6); sanduka(b, 960, 960+0*so, 380, 226, rgb('8c1c2c'), rgb('d9b56a'), hb=40)
    # Mehmed'in bakışı: yarı yola kadar çıkar, döner; o inince Musa bakar
    mb = kf(t, (T0(), (.45, .75)), (K6('Mehmed')-.1, (.45, .75)), (K6('Mehmed')+.3, (-.6, .2)), (K6('tepeden')+.4, (-.6, .2)), (K6('Mezarın'), (.45, .75)), (a-.1, (.5, .75)), (a+.55, (.62, .34)), (c+.25, (.62, .34)), (c+.7, (.4, .8)), (y1('H06')+1.6, (.4, .8)))
    ub = kf(t, (T0(), (.45, .75)), (K6('Mehmed')+.6, (.45, .75)), (K6('gidenlerdendi'), (.8, -.05)), (K6('Mezarın')-.1, (.8, -.05)), (K6('Mezarın')+.4, (.45, .8)), (e-.35, (.45, .8)), (e+.15, (.85, -.05)), (y1('H06')+.9, (.85, -.05)), (y1('H06')+1.25, (.45, .8)))
    boydan(b, 'musa', 560, 1010, 1.24, 1, ifade=dict(bak=ub, cat=.4, kas=.15, goz=1.*kirp_goz(t, T0()+1.2, y_+.4, a-.3, e-.3)), kol1=((-20, 80), (52, 124)), kol2=((36, 80), (4, 128)), t=t, bas=.10-.07*sm(t, e-.3, e+.1))
    boydan(b, 'mehmed', 1360, 1010, 1.24, -1, ifade=dict(bak=mb, cat=-.1, kas=.25+.2*sm(t, a, a+.5)*(1-sm(t, c+.3, c+.7)), goz=1.*kirp_goz(t, T0()+1.8, K6('Mehmed'), K6('Mezarın')+.2, c+.6)), kol1=((-20, 80), (52, 124)), kol2=((36, 80), (4, 128)), t=t+2, bas=.10-.05*sm(t, a, a+.5)+.05*sm(t, c+.3, c+.8)); b.restore()
def ML(t):
    cx, cy, z = kam(t); f = lambda x, y: ((x-cx)*z+960, (y-cy)*z+540); return isik_((.02, -.66, .62), (.86, .76, .62), (.30, .28, .32), (.09, .07, .06), [(*f(960, 330), 330*z, 560*z, (.62, .44, .20)), (*f(960, 760), 420*z, 420*z, (.30, .18, .10))], (960, 280, 1500, ((255, 224, 170), (170, 130, 110), (50, 48, 70)), (0, .45, 1), .55), 1.08, ruz=.15)
def sahne(t, S):
    b = Bez(S); mezar(b, t); return b, ML(t), None
_k = kareci(sahne)
def kare(t, S=1.):
    o = np.asarray(_k(t, S)); m = golge_atli(Bez(S*0+S), t)
    if m is None: return o
    m = m[:o.shape[0], :o.shape[1]]; f = Bez(S, saydam=True); f.save(); kamera(f, *kam(t)); boydan(f, 'mehmed', 1360, 1010, 1.24, -1, t=t+2, bas=.10); f.restore(); on = f.dizi()[0][..., 3].astype(np.float32)[:o.shape[0], :o.shape[1]]/255; k = (m*(1-on)*.62)[..., None]; return (o*(1-k)+np.array([24, 20, 34], np.float32)*k+.5).astype(np.uint8)
