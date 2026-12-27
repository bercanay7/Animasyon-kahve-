"""D: sefer, tarak, öteki şehir, Sais'e dönüş"""
from s_c import *
import s_h
from gecis import _cephe
from s_b import _konus
from sehir import _rs
KIR = ('kiremit', 'bal', 'asi', 'kum', 'toprak')
def sefer(k, t):
    """karada arabalar, denizde gemiler: hepsi aynı yöne"""
    c = k.c; a = Z['D01'][0]; c.drawPaint(boya('bulbul', ('altin', 'zirnik', 'bal', 'isik', 'krem'), 1.6, 0, -t*22, 0)); ar = kel('D01', 'Yalnız'); q = 1+.12*ara(t, a-1, a+9); c.save(); c.translate(960, 540); c.scale(q, q); c.translate(-960, -540)
    for i, (y, tur) in enumerate(((300, 'd'), (400, 'k'), (560, 'd'), (720, 'k'), (930, 'd'))):
        h = 26+7*i; f = lambda x: y-60+h*.32*math.sin(x*.0044+i*1.9+(t*.9 if tur == 'd' else 0)); koy(c, yol([(x, f(x)) for x in range(-120, 2061, 90)]+[(2060, 1200, 1), (-120, 1200, 1)]), boya('dalga', DENIZ, .7+.13*i, 0, -t*(60+30*i), y) if tur == 'd' else boya('tarakli', ('bal', 'kum', 'kiremit', 'krem', 'zeytin'), .8, 0, -t*(90+30*i), y), [('krem', 6+i), ('acik' if tur == 'd' else 'bal', 3)])
        g = ara(t, a-1.2+i*.2, a+1.6+i*.2); hz = 70+34*i; n = (9, 6, 6, 4, 4)[i]; kk = (1.25, .74, 2.1, 1.2, 3.3)[i]
        for j in range(n):
            X = (j*2500/n+t*hz) % 2500-330-(1-g)*2300
            if X < -420: continue
            if tur == 'd': gemi(c, X, y+(10, 0, 34, 0, 70)[i], kk, ('zirnik', 'isik', 'altin')[(i+j) % 3], ('toprak', 'asi')[j % 2], ('nar', 'gulbahar')[j % 2], t*1.3, i*5+j, True)
            else: araba(c, X, y+(12 if i == 1 else 26), kk, t*1.05, j*1.7+i, 'altin', ('civit', 'gulbahar')[j % 2], ('bal', 'krem', 'toprak')[j % 3])
    c.restore()
YUNAN = [(1350, -40, 1), (1390, 200), (1420, 300), (1384, 380), (1424, 470), (1396, 560), (1440, 650), (1504, 690), (1536, 768), (1582, 706), (1640, 776), (1694, 692), (1772, 652), (1812, 560), (1780, 470), (1830, 380), (1800, 290), (1860, -40, 1)]                  # yarımada: Atina deniz ortasında ada gibi durmasın
def _harita_yer(k, t):
    """iki kıta ve arasındaki deniz: her halkın kendi rengi"""
    c = k.c; c.drawPaint(boya('dalga', DENIZ, 1.0, 0, t*14))
    K = [s_h.CIZME, [(-80, 1160, 1), (-80, 800), (240, 742), (520, 772), (820, 740), (1080, 800), (1300, 838), (1480, 800), (1700, 822), (2000, 760), (2000, 1160, 1)]]
    for i, P in enumerate(K):
        p = yol(P) if i else birlestir(yol(P), yol(YUNAN)); koy(c, p, boya('iri', [('fistik', 'yesil', 'zeytin', 'kum', 'yesim'), ('kum', 'bal', 'krem', 'zirnik', 'toprak')][i], 1.3, 0, 100, 60*i), [('krem', 10), ('bal', 4)], ('toprak', 1.6)); c.save(); c.clipPath(p, True)
        for j in range(7): x = 90+j*290; y = (90, 1000)[i]+(40 if j % 2 else -10); r_ = [('kum', 'toprak', 'krem', 'tunc', 'bal'), ('turkuaz', 'yesim', 'krem', 'acik', 'turkuaz'), ('mor', 'gul', 'krem', 'gulbahar', 'mor'), ('zirnik', 'bal', 'krem', 'kiremit', 'zirnik')][(j+i) % 4]; koy(c, yol([(x+(118+14*math.sin(3*q+j))*math.cos(q), y+(74+9*math.cos(2*q+j))*math.sin(q)) for q in np.linspace(0, 6.283, 12)[:-1]]), boya('battal', r_, .5, 0, x, y), [('krem', 6), (r_[0], 3)], ('toprak', 1.2))
        c.restore()
    for i in range(2):
        for j in range(7): x = 90+j*290; y = (90, 1000)[i]+(40 if j % 2 else -10); [ev(c, x+dx, y+dy, 1.5, ('kiremit', 'turkuaz', 'gulbahar', 'zeytin')[(j+i) % 4], ters=dx > 0) for dx, dy in ((-44, 10), (4, -8), (44, 18))]; zeytin(c, x-80, y+26, 1.5, s=j)
def _tapin_(c, x, y, k): [koy(c, yol([(x+q-26*k, y, 1), (x+q-19*k, y-56*k, 1), (x+q+19*k, y-56*k, 1), (x+q+26*k, y, 1)]), duz('kum'), [('krem', 4), ('bal', 2)], ('toprak', 1.5)) for q in (-34*k, 34*k)]
def harita(k, t):
    """gemiler tarak dişi gibi ilerler; geçtikleri yerin rengi altına taranır"""
    S = k.S; a = kel('D01', 'Afrika\'da'); dy = kel('D01', 'dayanmışlardı'); kl = kel('D01', 'Kalanını'); d2 = Z['D02'][0]; _harita_yer(k, t); [s_h.piramit(k.c, x, y, z) for x, y, z in ((1246, 878, .8), (1450, 884, .95), (1348, 902, 1.3))]; koy(k.c, yol([(964, 612), (1040, 606), (1092, 600), (1078, 646), (1010, 640)]), boya('iri', ('fistik', 'yesil', 'zeytin', 'kum', 'yesim'), 1.), [('krem', 8), ('bal', 3)], ('toprak', 1.6)); [koy(k.c, daire(x, y_, a, a*.6), duz('fistik'), [('krem', 5)], ('toprak', 1.2)) for x, y_, a in ((1850, 640, 18), (1872, 560, 13), (1826, 716, 17), (1756, 748, 13))]; d = ara(t, d2-.4, d2+1.1); sx = 1604
    if d > 0: k.c.save(); k.c.translate(sx, 500); k.c.scale(.44*d, .44*d); sade(k.c, t); ciz(k.c, daire(0, 0, 400), 'krem', 16); k.c.restore()
    A = k.al(); g = Kat(S); g.c.drawPaint(boya('tarakli', ('altin', 'zirnik', 'bal', 'isik', 'tunc'), 1.1, 90, 0, 0)); B = g.al(); on = -340+1420*ara(t, a-1.3, dy+.4)+26*math.sin(t*1.1)*ara(t, dy, dy+1)+90*ara(t, kl, kl+1.6)
    m = Harita(S); X, Y, M = _cephe(m.x, m.y, 0., 128., 60., 230., 17., on, 420., 1.); m.x, m.y = X, Y; O = karistir(m.bas(A), B, np.clip((M-.30)/.16, 0, 1)); c2 = Kat(S); c = c2.c
    for i in range(-1, 9): y = 60+i*128+30*math.sin(i*2.7); x = on+40+10*math.sin(t*1.7+i)+58*math.sin(i*1.9+1); gemi(c, x, y+10, 1.75+.22*math.sin(i*3.1), ('zirnik', 'isik')[i % 2], 'toprak', 'nar', t, i, True); [gemi(c, x-150-j*150+46*math.sin(i*2.3+j*1.7), y+10+(64 if j % 2 == 0 else 0)+22*math.sin(i*1.3+j*2.9), 1.5+.2*math.sin(i+j*2), 'altin', 'asi', 'gulbahar', t, i+j*3, True) for j in range(3)]
    ms, it_ = kel('D01', "Mısır'a"), kel('D01', "İtalya'ya"); sn = 1-ara(t, d2-.5, d2+.1); s_h.etiket(c, 'MISIR', 1640, 858, ara(t, ms-.25, ms+.2)*sn); s_h.etiket(c, 'İTALYA', 1262, 610, ara(t, it_-.25, it_+.2)*sn)
    O = ustune(O, c2.al()); return O[..., :3].copy()
def kalkan(c, x, y, r, i, ry=1.): p = daire(x, y, r, r*ry); koy(c, p, boya('bulbul', [('kiremit', 'asi', 'bal', 'kum', 'krem'), ('asi', 'toprak', 'kiremit', 'bal', 'kum'), ('zeytin', 'yesil', 'kum', 'bal', 'krem'), ('bal', 'kum', 'kiremit', 'krem', 'asi')][i % 4], .8*r/150, 40*i, x+r*.4, y-r*.3), [('tunc', r*.13), ('isik', r*.05)], ('is_', 2)); c.drawPath(serit(yay(x, y, r*.72, 200, 290, ry), (.5, r*.035, .5), 18), duz('krem', .55))
KIM['er2'] = dict(KIM['er'], ten='ten2', sac=('is_', 'toprak', 'asi', 'bal', 'is_'), bez=('zeytin', 'yesil', 'fistik', 'kum', 'zeytin')); KIM['kadin2'] = dict(KIM['kadin'], ten='ten2', sac=('is_', 'toprak', 'mor', 'asi', 'is_'), bez=('bal', 'kum', 'kiremit', 'krem', 'bal'))
def savascilar(k, t):
    """kadınlı erkekli, omuz omuza"""
    c = k.c; a = Z['D03'][0]; u = ara(t, a-.8, a+3.6); c.drawPaint(boya('sal', ('kum', 'bal', 'krem', 'gul', 'zirnik'), 1.7, 0, t*10, 0)); isik_hale(c, 60, 420, 900, 'isik', .55+.25*u); c.save(); c.translate(960, 540); z = 1.12-.12*u; c.scale(z, z); c.translate(-960-60*(1-u), -540)
    koy(c, yol([(-60, 800), (400, 740), (960, 770), (1500, 720), (1990, 780), (1990, 1200, 1), (-60, 1200, 1)]), boya('iri', ('kum', 'bal', 'zeytin', 'kiremit', 'fistik'), .9), [('krem', 8)])
    for j in range(9): x = 80+j*235+20*math.sin(j*2); y = 470+16*math.sin(j*1.7); c.drawPath(serit([(x-16, 40), (x+16, 700)], (2, 4, 4), 10), duz('toprak')); c.drawPath(yol([(x-17, 6, 1), (x-28, 46), (x-16, 62), (x-4, 46)]), duz('tunc')); c.save(); c.translate(x, y); c.scale(.95, .95); _basi(c, ('er2', 'kadin', 'er', 'kadin2')[j % 4], t, j); c.restore()
    for j, (x, kim) in enumerate(((1700, 'er2'), (1290, 'kadin'), (880, 'er'), (470, 'kadin2'))):
        y = 400+(18 if j % 2 else 0)+4*math.sin(t*1.2+j); c.drawPath(serit([(x+128, -30), (x+190, 1100)], (5, 7, 7), 10), duz('toprak')); c.drawPath(yol([(x+127, -70, 1), (x+108, 0), (x+128, 34), (x+148, 0)]), duz('tunc')); yarim(c, kim, x, y, 1.95, False, t, j, egik=-2+3*u*(j % 2), kas=-.35, bak=.1); kalkan(c, x-40, y+520+8*math.sin(t*1.3+j*1.4), 188, j)
    c.restore()
def _basi(c, kim, t, s): q = KIM[kim]; bogaz(c, kim, 0); govde(c, kim); c.save(); c.translate(-8, 14); bas(c, kim, goz_=1.); c.restore()
MUT = [(205, 620, ('kum', 'toprak', 'krem', 'tunc', 'bal'), 'asi'), (250, 560, ('turkuaz', 'yesim', 'krem', 'acik', 'turkuaz'), 'turkuaz'), (296, 610, ('mor', 'gul', 'krem', 'gulbahar', 'mor'), 'mor'), (338, 640, ('zirnik', 'bal', 'krem', 'kiremit', 'zirnik'), 'kiremit'), (22, 650, ('yesim', 'fistik', 'krem', 'yesil', 'yesim'), 'yesil'), (66, 560, ('acik', 'mavi', 'krem', 'gumus', 'acik'), 'lacivert'), (112, 575, ('civit', 'acik', 'krem', 'lacivert', 'mavi'), 'nar'), (158, 640, ('kum', 'zeytin', 'krem', 'bal', 'kum'), 'zeytin')]
def koycuk(c, x, y, r, desen, cati, t, i, el_=0.):
    """bir halkın damlası: kendi rengi, kendi evleri"""
    c.save(); c.translate(x, y); c.scale(r/110, r/110); koy(c, yol([(110*math.cos(q)*(1+.05*math.sin(3*q+i)), 104*math.sin(q)*(1+.05*math.cos(2*q+i))) for q in np.linspace(0, 6.283, 13)[:-1]]), boya('battal', desen, .5, 20*i, 0, 0), [('krem', 8), (desen[0], 4)], ('toprak', 1.4)); [ev(c, dx, dy, 1.5, cati, ters=dx > 0) for dx, dy in ((-46, -22), (6, -38), (50, -12))]; zeytin(c, -70, 24, 1.3, s=i)
    for j, (dx, dy) in enumerate(((-28, 40), (8, 52), (42, 36))): insan(c, dx, dy, 1.35, cati, t, j+i, .15+el_, j % 2 > 0); el_ > .1 and [ciz(c, cizgi([(dx+z*6, dy-30), (dx+z*15, dy-46-5*math.sin(t*7+j))]), 'ten', 3) for z in (-1, 1)]
    c.restore()
def kusatma(k, t):
    c = k.c; bs, so, tk = kel('D03', 'Başta'), kel('D03', 'Sonra'), kel('D03', 'Tek'); w = Z['D04'][0]+.12; d5 = Z['D05'][0]; hp = kel('D05', 'Hepsini'); z = 1+.22*ara(t, tk-.2, w-.4)*(1-ara(t, w, w+1.4)); c.drawPaint(boya('dalga', DENIZ, 1.0, 0, t*14)); c.save(); c.translate(960, 540); c.scale(z, z)
    R_ = 1350-560*ara(t, bs-1, so+.5)-440*ara(t, so+.6, tk+1.6)+16*math.sin(t*1.6); v = adim(t, w, w+1.9); R_ += 1500*(1-(1-v)**2.4)
    if t > d5-.7:                                                                                                                      # altının altından herkesin kendi rengi çıkar
        for i, (a, r, ds, ct) in enumerate(MUT+[(q, 900, MUT[(j*3) % 8][2], MUT[(j*3) % 8][3]) for j, q in enumerate((14, 40, 140, 166, 194, 220, 320, 346))]): u = cik(adim(t, d5-.5+i*.16, d5+.5+i*.16)); s = ara(t, hp-.1, hp+1.6); an = math.radians(a); X, Y = r*1.12*math.cos(an), r*.62*math.sin(an); u > 0 and koycuk(c, X+26*s*math.cos(an)+9*math.sin(t*.7+i), Y+18*s*math.sin(an)+7*math.cos(t*.8+i), 118*u, ds, ct, t, i, s)
    else:
        for i, (a, r, ds, ct) in enumerate(MUT):                                                                                       # müttefikler tek tek kayıp gider
            u = cik(adim(t, bs-1.6+i*.10, bs-.7+i*.10)); g = yumusak(adim(t, so-.1+(i*5 % 8)*.17, so+1.1+(i*5 % 8)*.17)); an = math.radians(a); X, Y = r*.86*math.cos(an), r*.56*math.sin(an); q = 1+1.9*g
            if u > 0 and g < 1: koycuk(c, X*q, Y*q, 96*u*(1-.25*g), ds, ct, t, i)
    if R_ < 1500:
        n = 26; P = []
        for i in range(n*12): th = i/(n*12)*6.2832; f = abs((i/12) % 1.-.5)*2; e = math.exp(-(1-f)/.16); P.append(((R_-e*92*(1-v*.5)+14*math.sin(th*5+t))*math.cos(th), (R_-e*92*(1-v*.5)+14*math.sin(th*5+t))*math.sin(th)*.80))
        p = skia.Path(); p.moveTo(*P[0]); [p.lineTo(*q) for q in P[1:]]; p.close(); q = dik(-1500, -1200, 3000, 2400); q.addPath(p); q.setFillType(skia.PathFillType.kEvenOdd); koy(c, q, boya('gelgit', ('altin', 'zirnik', 'bal', 'isik', 'tunc'), 1.3, 0, 0, 0)); ciz(c, p, 'krem', 9); ciz(c, p, 'tunc', 3)
        for i in range(n):
            th = (i+.0)/n*6.2832; r = R_+34; x, y = r*math.cos(th), r*math.sin(th)*.80; b = v*(1.4+.5*math.sin(i*2.2)); gemi(c, x, y+18, 1.35, ('zirnik', 'isik')[i % 2], 'toprak', 'nar', t, i, v == 0, x > 0, a=70*b*(1 if i % 2 else -1))
    dm = t-w                                                                                                                           # tek koyu damla
    c.save(); s = .60*(1+.10*math.sin(min(1, max(0, dm)/.7)*math.pi)); c.scale(s, s); sade(c, t); c.restore()
    if -.6 < dm < 0: q = 1+dm/.6; r = 60-34*q; koy(c, daire(130*(1-q)**2, -260*(1-q)**2, r), duz('krem'), [('beyaz', r*.4), ('fistik', r*.12)], ('is_', 1.5))
    if 0 <= dm < 2.2:
        for i in range(3): q = adim(dm, i*.16, 1.4+i*.2); r_ = 1-(1-q)**2.2; 0 < q < 1 and [c.drawPath(serit([((1500*r_+22*math.sin(4*th+i*2+t*2))*math.cos(th), (1200*r_+18*math.sin(5*th+i))*math.sin(th)) for th in np.linspace(math.radians(a0), math.radians(a0+62), 14)], (.6, (30-8*i)*(1-q)+2, .6), 30), duz(('krem', 'fistik', 'acik')[i], 1-q)) for a0 in range(int(30*i), 360+int(30*i), 90)]
    c.restore()
def tepecik(c, u, t, k=1.):
    """havuzun suyunda beliren tepe"""
    if u <= 0: return
    c.save(); c.clipRect(skia.Rect.MakeLTRB(-260, -300, 260, 26)); c.translate(0, 130*(1-u)*k); koy(c, yol([(-150, 40, 1), (-118, -10), (-62, -52), (-10, -74), (44, -62), (96, -22), (150, 40, 1)]), boya('iri', ('kum', 'bal', 'kiremit', 'zeytin', 'krem'), .4), [('krem', 5), ('kum', 2.6)], ('toprak', 1.6)); [ev(c, x, y, 1.0) for x, y in ((-56, -42), (-18, -60), (22, -58), (60, -38), (-30, -28), (30, -26))]; [zeytin(c, x, y, .95, s=x) for x, y in ((-96, -8), (98, -8), (0, -14))]; c.drawPath(serit([(4, -70), (10, -30), (-4, 0), (10, 34)], (2, 4, 7, 11), 20), boya('dalga', DENIZ, .4, 90, 0, t*20)); c.restore(); koy(c, halka(0, 24, 150*u, 138*u, .2), duz('krem', .8*u))
def sais_d(k, t):
    """rahip eliyle Solon'u gösterir; Solon suya dokununca tepe dağılır"""
    c = k.c; a6, b6 = Z['D06']; a7, b7 = Z['D07']; a8, b8 = Z['D08']; bn = kel('D06', 'Ben'); g = ara(t, a7-.9, a7+.3); g2 = ara(t, b7+.8, b7+2.6); s = 1.36-.14*g-.16*g2; X = 1210-450*g+130*g2; Y = 470+140*g-70*g2; at_ = kel('D07', 'Atina'); fy = ara(t, at_+.15, at_+1.25)*(1-ara(t, a8-.5, a8+.9)); s += (2.25-s)*fy; X += (610-X)*fy; Y += (372-Y)*fy; c.save(); c.translate(960, 540); c.scale(s, s); c.translate(-X, -Y); sais_zemin(c, t); sk = ara(t, at_+.05, at_+.6)*(1-ara(t, a8+.4, a8+1.6))
    dk = ara(t, kel('D08', 'Şehrinin')+.4, kel('D08', 'Şehrinin')+1.5); dg = adim(t, kel('D08', 'Şehrinin')+1.3, b8+1.4)
    yarim(c, 'rahip', 1440, 322, 2.35, False, t, 0, egik=-3+2*math.sin(t*.5)-4*ara(t, bn, bn+.6), kas=.2+.3*g, agiz=_konus(t, 'D07'), bak=.5*ara(t, bn-.2, bn+.4)*(1-ara(t, a7-1, a7)))
    yarim(c, 'solon', 480, 330, 2.35, True, t, 1, egik=1+4*ara(t, a7-.1, a7+.8)-10*sk-5*dk, kas=.2+2.2*sk, goz_=1+1.1*sk, bak=-.55*ara(t, at_+2.3, at_+2.7)*(1-ara(t, a8+.4, a8+1.))-.7*ara(t, a8+.6, a8+1.4), agiz=1.7*sk)
    tekne(c, 960, 950, 1.95, t); c.save(); c.translate(960, 950); c.scale(1.95, 1.95); u = ara(t, a7-.3, kel('D07', 'Atina')+.1)
    if dg <= 0: tepecik(c, u, t)
    else:
        c.saveLayerAlpha(None, int(255*(1-dg)**1.5)); c.translate(0, 26*dg); c.scale(1+.5*dg, 1-.55*dg); tepecik(c, 1., t); c.restore(); r = _rs(5)
        for i in range(34): an = r.uniform(0, 6.283); q = dg*(60+170*r.random()); koy(c, daire(q*math.cos(an), 6+q*.23*math.sin(an), 9*(1-dg*.6)*(.5+r.random()), 4*(1-dg*.6)), duz(('kum', 'kiremit', 'zeytin', 'bal', 'krem')[i % 5], min(1, dg*6)*(1-dg*.7)))
        [ciz(c, daire(-60, 4, (30+170*adim(dg, i*.15, 1)), (30+170*adim(dg, i*.15, 1))*.22), 'krem', 3, (1-dg)*.9) for i in range(3)]
    c.restore()
    c.save(); c.translate(480, 330); c.scale(-2.35, 2.35); kol(c, 'solon', (-46, 200), (-74-92*dk+(16*math.sin((t-at_)*3.4) if dg > 0 else 0)*min(1, dg*3), 262-14*dk+4*math.sin(t*1.7)), -1, L=(74+16*dk, 72+16*dk), w=(36, 26, 18), poz='acik', ela=6-30*dk, elters=True, er=.36); c.restore()
    q = ara(t, a6-.2, a6+1.)*(1-ara(t, b7+.8, b7+2.)); c.save(); c.translate(1440, 322); c.scale(2.35, 2.35); kol(c, 'rahip', (-46, 210), (-60-58*q*ara(t, b6-.6, a7+.2)-10*q+3*math.sin(t*1.9), 320-96*q-26*ara(t, b6-.6, a7+.2)*q+170*(1-q)), -1, L=(112, 112), w=(34, 25, 17.5), poz='isaret' if t > b6-.5 else 'acik', ela=4-62*ara(t, b6-.6, b6-.1)); gerdanlik(c, 1.6*math.sin(t*1.35)); c.restore(); c.restore()
def ekle(ek):
    z, k = Z, kel
    ek('sefer', s_h.sefer, z['D01'][0]-1.2, 'damla', 2., x=960, y=540, serpme=9, par=.08); ek('harita', harita, k('D01', "Afrika'da")-.5, 'tarak', 2., aci=0, ar=128, guc=430); ek('savascilar', savascilar, z['D03'][0]-.7, 'damla', 1.7, x=1604, y=500, esnek=.3); ek('kusatma', kusatma, k('D03', 'Başta')-.4, 'damla', 1.7, x=880, y=910, esnek=.2); ek('direnis', s_h.direnis, k('D03', 'Tek')+1.75, 'tarak', 1.3, aci=0, ar=128, duzA=True, duzB=True); ek('serbest', kusatma, z['D05'][0]-.55, 'damla', 1.3, x=1420, y=900, esnek=.2)
    ek('sais_d', sais_d, z['D06'][0]-.9, 'kap', 2.4, x=620, y=1180)
