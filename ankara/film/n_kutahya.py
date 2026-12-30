"""G04: Kütahya. Avluda sehpaya inmiş tahtırevan, iki at saman yer, Musa dibinde bekler; kapı açık, yol boş. Günler ağacın dalından geçer. Sonunda yolda yeşil bir ulak belirir."""
from ortak import *
from s_h import kf
from s_e1 import gen
from s_f import KY_, badem, _ayak_sehpa
import s_a
K4 = lambda s, son=False: ykel('G04', s, son)
def T0(): return y0('G04')-.9
def T_ulak(): return y1('G04')+.25
KX = 560                                                                                   # kapının ortası (dünya x; tahtırevan 0'da)
def _gok(b): gok(b, 1500, -300, rgb('8fb0bc'), rgb('f0dcae'), 32, None, 14, tohum=71, ton=.05); [bulut(b, x, y, s, rgb('f2e6cc'), .7, tohum=i+710, ic=rgb('fffaf0'), en=1.7, h=6) for i, (x, y, s) in enumerate(((360, 190, .9), (1240, 130, 1.1), (1800, 260, .8)))]
def _uzak(b):
    P = [(-60, 520), (400, 430), (820, 330), (1080, 300), (1330, 340), (1800, 460), (2500, 400), (3060, 480)]; q = tepe(b, P, rgb('8f9a7e'), h=5, kabH=20); tarla(b, q, P, 121, rgb('9aa588'), rgb('7a8a6c'), 13, 130, .8, .2)
    b.save(); b.tasi(620, -40); b.olc(.62); s_a._duvar(b, 340, 1080, 500, 660, rgb('cdb68e'), 10); [s_a._kule(b, x, w, y, 680, 16) for x, w, y in ((360, 120, 430), (600, 100, 450), (820, 130, 410), (1060, 110, 440))]; b.restore()
def _avlu(b):
    """Avlu duvarı, sağda kemerli açık kapı; yer taş."""
    b.tasi(1250, 0); c = rgb('cbb58c'); r = _r(721)
    P0 = [(170, 650), (480, 640), (760, 656), (960, 646)]; b.save(); b.kirp(dik(KX-150, 300, KX+150, 780)); q = tepe(b, P0, rgb('a3a868'), h=10, kabH=16); b.parca(serit(ornek([(KX+30, 800), (KX+10, 720), (KX-34, 680), (KX-10, 646)], 16), np.linspace(150, 14, 16)), rgb('dcc9a0'), 'keten', 14, 12, 6); b.restore()
    A = egri([(KX-122, 800, 's'), (KX-122, 500), (KX-96, 420), (KX, 356, 's'), (KX+96, 420), (KX+122, 500), (KX+122, 800, 's')]); D = skia.Path().addRect(skia.Rect.MakeLTRB(-1260, 452, 1260, 790)); D = skia.Op(D, dik(KX-176, 330, KX+176, 800, 6), skia.PathOp.kUnion_PathOp); D = skia.Op(D, A, skia.PathOp.kDifference_PathOp); b.parca(D, c, 'keten', 26, 26, 12, dokuH=.45); b.save(); b.kirp(D)
    for y in (510, 628, 744): b.parca(dik(-1280, y, 1280, y+24, 2), rgb('b0563c'), 'kece', 30, 7, 5); [b.dikis(yol([(-1260, y+7+j*10), (1260, y+7+j*10)]), rgb('f0d2a8'), 12, 6, 2.2, .8, .8, faz=j*9) for j in range(2)]
    [b.dikis(yol([(-1260+(17 if j % 2 else 0), 548+j*20+118*k), (1260, 548+j*20+118*k)]), rgb('a08a64'), 26, 8, 2.4, .8, 2.) for j in range(4) for k in range(2)]; b.restore(); b.kordon(egri([(KX-122, 800, 's'), (KX-122, 500), (KX-96, 420), (KX, 356, 's'), (KX+96, 420), (KX+122, 500), (KX+122, 800, 's')], False), rgb('b0563c'), 20, h=10, met=0); [b.parca(yol([(x, 446), (x+30, 416), (x+60, 446)], True), rgb('a4482f'), 'kadife', 34, 8, 6) for x in np.arange(-1260, KX-200, 74)]
    [b.parca(egri([(KX+z*122, 800, 's'), (KX+z*122, 500), (KX+z*150, 470), (KX+z*196, 520), (KX+z*196, 820, 's')]), rgb('6a4426'), 'iplik', 40, 14, 10, aci=1.57) for z in (-1, 1)]; [b.parca(daire(KX+z*158, y, 7), ALTIN, 'sirma', 52, 6, 5) for z in (-1, 1) for y in (560, 660, 760)]
    P = [(-1310, 790), (-400, 778), (500, 792), (1310, 782)]; q = tepe(b, P, rgb('b8a684'), h=34, kabH=24); b.save(); b.kirp(q); [b.parca(egri([(x+w*math.cos(a)*(1+.2*r.random()), y+w*.24*math.sin(a)) for a in np.linspace(0, 6.28, 9)[:-1]]), kar(rgb('c8b792'), rgb('a39070'), r.random()), 'keten', 36, 16, 8, dokuH=.4) for x, y, w in ((r.uniform(-1250, 1250), 815+r.uniform(0, 340), r.uniform(80, 170)) for _ in range(40))]; b.restore()
def cokmus(b, kim, mx, yer, ms, yon, t, bak, bas=.03, **k):
    """Yere oturmuş, dizleri kaftanın altında; (mx, yer) dizlerin önü."""
    K = KIM[kim]; my = yer-212; so = 1.6*math.sin(t*1.5); s = ms/.50; et = egri([(mx-128*s, yer, 's'), (mx-122*s, yer-44*s), (mx-78*s, yer-74*s), (mx, yer-86*s), (mx+78*s, yer-74*s), (mx+122*s, yer-44*s), (mx+128*s, yer, 's'), (mx, yer+14*s)]); q = _p(Color=renk((0, 0, 0), .32), MaskFilter=bul(9)); b.C.drawPath(egri([(mx-140*s, yer+4), (mx, yer-8), (mx+144*s, yer+4), (mx, yer+20)]), q)
    my = yer-212*s; yarim(b, kim, mx, my+so, ms, yon, bas, uz=330, bak=bak, **k); b.parca(et, kar(K['kaf'], SIYAH, .06), 'kadife', 74, 30, 20); [b.kivrim([(mx+j*30*s, yer-78*s), (mx+j*62*s, yer-48*s), (mx+j*92*s, yer-8*s)], 14, 9, et) for j in (-1, 0, 1)]; b.kordon(egri([(mx-128*s, yer-2), (mx, yer+12), (mx+128*s, yer-2)], False), ALTIN, 6)
    kol(b, [(mx-46*s, my+62*s+so), (mx-76*s, my+118*s+so), (mx-10*s, yer-78*s)], 40*s, 27*s, K['kaf'], 'kadife', 96, ten=K['y']['ten'], els=.95*s, a=.3)
MEV = (rgb('f4d2d6'), rgb('7a9a4e'), rgb('d08a34'))
def agac_(b, x, y, s, t):
    """Aynı dallar: çiçek, yaprak, güz; 'bekledi'ye kadar üç kez döner."""
    a0 = K4('tabutun')-.5; q = max(0, (t-a0)/(y1('G04')-.1-a0))*3.0; badem(b, x, y, s, 0, t); r = _r(731); D = [[(2, -130), (-70, -220), (-150, -270)], [(4, -170), (80, -260), (170, -300)], [(-4, -250), (-40, -340), (-90, -420)], [(-2, -260), (40, -350), (70, -440)], [(-70, -220), (-130, -230), (-200, -210)]]; b.save(); b.tasi(x, y); b.olc(s)
    for i in range(120):
        p = ornek(D[i % 5], 30)[int(r.uniform(5, 29))]; X, Y = p[0]+r.uniform(-32, 32), p[1]+r.uniform(-28, 28); v = r.random()*.45; m = r.uniform(.8, 1.25); an = r.uniform(0, 6.28); dip = 40+r.uniform(-4, 40); k = sm(q, .0+v, .35+v) if q < 1.2 else 1.; c = kar(MEV[0], MEV[1], sm(q, .7+v, 1.0+v)); c = kar(c, MEV[2], sm(q, 1.7+v, 2.0+v)); d = max(0, q-2.45-v)
        if d > 0: d = min(d, (math.sqrt(3600+2080*max(0, dip-Y))-60)/1040); X += 60*d+18*math.sin(d*9+i); Y += 520*d*d+60*d; an += d*6      # yere değince durur, havada asılı kalmaz; dip önceden çekilir (burada çekilince öteki yapraklar her karede yer değiştiriyordu)
        (b.parca(yaprak(X, Y, an, 26*m*k, 13*m*k), c, 'atlas', 54+i % 5, 6, 5) if k > .05 else None)
    b.restore()
def ulak(b, t):
    a = T_ulak(); u = ln(t, a, a+1.5); v = 1-(1-u)**1.5
    if u <= 0: return
    x, y, s = lerp(KX-20, KX-70, v), lerp(664, 842, v), lerp(.14, .74, v); hz = 1-sm(u, .8, 1.); b.save()
    if v < .5: b.kirp(egri([(KX-122, 800, 's'), (KX-122, 500), (KX-96, 420), (KX, 356, 's'), (KX+96, 420), (KX+122, 500), (KX+122, 800, 's')]))
    KIM.setdefault('ulak', dict(y=dict(sakal=rgb('3a2618'), sakalt='yok', biyik=1.2, ten=rgb('c98d63'), en=1., burun=1., tohum=74), kaf=MEH, kusak=ALTIN, bas=lambda c: bork(c, False, rgb('f0e8d4'), MEH, 90, .95)))
    e = sm(u, .72, 1.); atli(b, 'ulak', x, y, s, -1, t*8, hz, .5*hz, at_=dict(col=YAGIZ, yele=SIYAH, ortu=MEH, boyun=.06), ifade=dict(bak=(.8, .2)), bin=dict(kol_=((26, 66), (lerp(88, 150, e), lerp(92, 40, e))), elde=(lambda q, p: _mektup(q, p[0]+16, p[1]-6, 1.0)) if e > .1 else None), t=t); b.restore()
def _mektup(b, x, y, s): b.save(); b.tasi(x, y); b.don(-.25); b.olc(s); b.parca(dik(-14, -34, 62, 16, 4), rgb('f6ecd0'), 'keten', 80, 10, 6, dokuH=.4); b.kordon(yol([(-14, -34), (24, -8), (62, -34)]), rgb('c9b48a'), 4, met=0); b.parca(daire(24, -6, 11), MEH, 'atlas', 90, 8, 8); b.restore()
def avlu(b, t):
    T = T0(); a = K4('Orada'); u_ = T_ulak(); cx, cy, z = kf(t, (T, (250, 560, .96)), (K4('gelebildi')-.2, (230, 570, 1.02)), (a+.9, (-70, 664, 1.62)), (K4('onları'), (-64, 662, 1.70)), (u_-.15, (30, 652, 1.50)), (u_+.9, (240, 640, 1.30)), (u_+2.2, (300, 610, 1.50)))
    b.save(); b.tasi((250-cx)*.06, (560-cy)*.1); bas(b, 'kugok', _gok, pay=170); b.restore(); b.save(); kamera(b, cx*.4+180, lerp(560, cy, .3), 1+(z-1)*.35); gen(b, 'kuuzak', _uzak, 3000, 900, .7, -1250, 0); b.restore()
    b.save(); kamera(b, cx, cy, z); gen(b, 'kuavlu', _avlu, 2500, 1200, .8, -1250, 0); agac_(b, -520, 868, 1.18, t)
    hu = math.sin(t*1.3); [at(b, x, y, .80, yo, .4, col=c, yele=yl, yur=0, dizgin=KIZIL, boyun=.42+.05*math.sin(t*1.7+i), bas=.30+.06*math.sin(t*4.3+i*2)*(math.sin(t*.8+i) > 0), kuyruk=.4*hu, kulak=.4*max(0, math.sin(t*2.1+i)), t=t) for i, (x, y, yo, c, yl) in enumerate(((345, 830, -1, KIR, rgb('5a4a44')),))]; b.parca(egri([(120, 846), (170, 806), (236, 812), (262, 846), (190, 860)]), SAFRAN, 'iplik', 60, 20, 12, aci=.5)
    b.save(); b.tasi(0, KY_); _ayak_sehpa(b); b.restore(); b.save(); kp = skia.Path(); kp.addRect(skia.Rect.MakeLTRB(-196, 0, 196, KY_-352)); kp.addRect(skia.Rect.MakeLTRB(-166, KY_-353, 166, KY_+60)); kp.setFillType(skia.PathFillType.kWinding); b.kirp(kp); tahtirevan(b, 0, KY_, 1., -1, 0, 0, t, .30, perde=.22); b.restore()
    k = [K4('onları')-.2+.0*i for i in range(1)][0]; bk = kf(t, (T, (.75, .05)), (a+.6, (.75, .05)), (a+1.0, (-.1, .75)), (k, (-.1, .75)), (k+.35, (.85, -.05)), (y1('G04')-.7, (.85, -.05)), (y1('G04')-.35, (.2, .6)), (u_+.45, (.2, .6)), (u_+.75, (.9, -.1)))
    cokmus(b, 'musa', 132, KY_+56, .54, 1, t, bk, bas=.04*(1-sm(t, u_+.4, u_+.8)), kas=.15+.4*sm(t, u_+.45, u_+.8), cat=.35, goz=1.02*kirp_goz(t, T+1.4, a+1.6, k+1.2, y1('G04')-.6)); ulak(b, t); b.restore()
def isik_k(t):
    """Bekleyiş: üç gün üç gece."""
    a, c = K4('tabutun')-.4, y1('G04')+.05; q = ln(t, a, c)*3; f = q-math.floor(q)
    if q <= 0 or q >= 3: return GUNL
    return harman(harman(GUNL, AKSAM_K, sm(f, .15, .42)), GECE_K, sm(f, .42, .60)) if f < .78 else harman(GECE_K, GUNL, sm(f, .78, 1.))
GUNL = isik_((.46, -.70, .58), (1.30, 1.10, .82), (.36, .36, .40), (.14, .11, .07), [], (1500, 260, 1600, ((255, 246, 206), (232, 214, 170), (140, 166, 176)), (0, .42, 1), .72), 1.02, ruz=.35)
AKSAM_K = isik_((-.52, -.58, .56), (1.26, .82, .50), (.33, .27, .34), (.15, .08, .06), [], (400, 400, 1500, ((255, 214, 140), (240, 140, 80), (110, 70, 100)), (0, .42, 1), .95), 1.04, ruz=.35)
GECE_K = dict(GECE_, poz=1.15)
def sahne(t, S): b = Bez(S); avlu(b, t); return b, isik_k(t), None
kare = kareci(sahne)
