"""C: ada, halkalar, saray, atlar, liman, on kral, gece yargısı, altın"""
from esya import *
from sehir import _rs
def cebeli(k, t):
    """iki kayanın arasından açık denize"""
    c = k.c; a, b = Z['C01']; u = ara(t, a-1.6, b+1.4); gokyuzu(c, t, ('bal', 'zirnik', 'krem', 'gul', 'isik'), 1.5); isik_hale(c, 960, 470, 620, 'isik', .75)
    s = .55+.95*u**1.5; y = 556; c.save(); c.translate(960, y); c.scale(s, s); koy(c, yol([(-250, 40, 1), (-200, 4), (-96, -34), (-40, -92), (10, -112), (56, -82), (110, -30), (210, 2), (260, 40, 1)]), boya('iri', ('fistik', 'zeytin', 'kum', 'bal', 'yesil'), .6), [('krem', 6), ('zeytin', 3)], ('yesil', 1.4)); [zeytin(c, x, q, 1.1, s=x) for x, q in ((-110, -22), (-70, -48), (84, -46), (130, -16))]; c.restore()
    dalgalar(c, t, 566, n=6, dy=80, hiz=1.1)
    for i, z in enumerate((-1, 1)):                                                                                                   # kayalar yana kayar
        x = 960+z*(330+900*u**1.35); g = z*(1+.8*u); P = [(x-g*40, 1140, 1), (x-g*20, 860), (x+g*30, 700), (x+g*26, 560), (x+g*96, 430-40*i), (x+g*104, 330), (x+g*190, 210+50*i), (x+g*300, 190-60*i), (x+g*420, 90+30*i), (x+g*640, 60), (x+g*1100, -40, 1), (x+g*1500, -60, 1), (x+g*1500, 1140, 1)]; koy(c, yol(P), boya('tarakli', ('toprak', 'kiremit', 'asi', 'bal', 'is_'), 1.5, 90+z*24, x, 0), [('krem', 11), ('bal', 5)], ('is_', 2.4))
        [zeytin(c, x+g*q, y_, 2.6, s=q) for q, y_ in ((250, 202-10*i), (400, 110+20*i), (520, 84))]
    dalgalar(c, t+3, 1000, n=1, hiz=1.2)                                                                                                 # öndeki dalga kayaların dibini örter: köpük kayada değil suda durur
def kiz_tepe(k, t):
    """denizden kalkan dalga kıza eğilir"""
    c = k.c; a = Z['C02'][0]; u = ara(t, a-.6, a+3.2); gokyuzu(c, t, ('acik', 'gumus', 'krem', 'gul', 'beyaz'), 1.7); isik_hale(c, 1500, 190, 560, 'isik', .6)
    koy(c, yol([(-80, 652), (300, 640), (700, 620), (1300, 632), (1990, 610), (1990, 1130, 1), (-80, 1130, 1)]), boya('dalga', DENIZ, 1.2, 0, -t*20), [('krem', 7)])
    n = 5
    for i in range(n):                                                                                                                 # iç içe kıvrılan dalga
        q = 1-i*.13; yk = (640*u+70*math.sin(t*.8))*q; x0 = 1960; X = lambda v: x0-160*i*.4-(720*u)*v*v*q-260*(1-q); P = [(2080, 1100), (1980-60*i, 760), (1820-70*i, 1000-yk*1.05), (1560-60*i, 860-yk*1.02), (1330-20*i+60*(1-u), 900-yk*.92), (1230+16*i+120*(1-u), 1010-yk*.72), (1262+12*i+110*(1-u), 1050-yk*.55)]; c.drawPath(serit(P, (190*q, 200*q, 150*q, 96*q, 60*q, 26*q, 3), 60), boya('dalga', [DENIZ, ('turkuaz', 'mavi', 'acik', 'lacivert', 'yesim')][i % 2], .9, -40, t*60, i*90)); c.drawPath(serit([(x-6, y-6) for x, y in P], (3, 5, 6, 7, 6, 5, 1), 60), duz('krem' if i % 2 == 0 else 'acik', ara(u, .12, .45)))
    isik_hale(c, 1262+110*(1-u), 1050-(640*u+70*math.sin(t*.8))*.55, 210, 'isik', .9*u)
    koy(c, yol([(-60, 860), (160, 800), (420, 790), (760, 850), (1060, 1010), (1160, 1130, 1), (-60, 1130, 1)]), boya('iri', ('fistik', 'zeytin', 'yesil', 'kum', 'bal'), 1.1, 0, 60, 30), [('krem', 10), ('zeytin', 5)], ('yesil', 2))
    r = _rs(3)
    yarim(c, 'kiz', 520, 420, 2.2, True, t, 2, egik=-4*u, bak=.7*u, kas=.3); e = ara(t, a+1.6, a+3.); c.save(); c.translate(520, 420); c.scale(-2.2, 2.2); kol(c, 'kiz', (-40, 192), (-150-40*e, 250-96*e+3*math.sin(t*1.3)), -1, L=(110, 104), w=(29, 21, 15.5), poz='acik', ela=10-26*e, elters=True); c.restore()
    for i in range(26): x, y = r.uniform(-20, 900), 0; y = 900+.12*abs(x-420)+r.uniform(0, 150); [koy(c, daire(x+6*math.cos(q*1.257), y+6*math.sin(q*1.257), 4.6), duz(('nar', 'beyaz', 'gul', 'zirnik')[i % 4])) for q in range(5)]; c.drawPath(daire(x, y, 3.4), duz('altin'))
RW = [84, 64, 62, 48]     # dıştan içe: kara, deniz, kara, deniz (halkali ölçüsü)
def halka_dogum(k, t):
    """tepeye beş damla düşer; her damla öncekini dışarı iter"""
    c = k.c; an = [kel('C02', 'kara,'), kel('C02', 'deniz,'), kel('C02', 'kara,', 1), kel('C02', 'deniz.')]; b = [cik(adim(t, a-.12, a+.85)) for a in an]; kp = kel('C03', 'Halkaların'); hz = ara(t, kp-1.0, kp-.1); z = 1.75-.50*ara(t, an[0]-.5, an[3]+1)+.12*ara(t, kp, kp+4); sl = 5*math.sin(t*.5)
    c.save(); c.translate(960, 540+sl); c.scale(z, z); c.drawPath(daire(0, 0, 1200), boya('dalga', DENIZ, .95, 0, t*16, 0)); [c.drawPath(serit(yay(0, 0, 440+i*70+20*math.sin(t*.4+i), i*77+t*3, i*77+70+t*3), (.4, 3.4, .4), 30), duz('acik', .7)) for i in range(9)]
    ct = kel('C03', 'Çocukları'); ck = kel('C03', 'kral')
    if hz < 1:
        kn = [142+sum(RW[j]*b[j] for j in range(i, 4)) for i in range(4)]+[142]
        for i in range(4):
            if b[i] <= 0: continue
            d = daire(0, 0, kn[i]); koy(c, d, kboya('tas', ('kum', 'kiremit', 'bal', 'krem', 'zeytin'), i*30) if i % 2 == 0 else kboya('dalga', DENIZ, t*3+i*50), [('krem', 6), ('toprak', 1.4)]); f = 1-adim(t, an[i], an[i]+1.1); f > 0 and ciz(c, daire(0, 0, 142+RW[i]*b[i]*.5), 'isik', 14*f, f)
        koy(c, yol([(142*math.cos(q)*(1+.03*math.sin(3*q)), 142*math.sin(q)) for q in np.linspace(0, 6.283, 13)[:-1]]), boya('iri', ('fistik', 'zeytin', 'kum', 'bal', 'yesil'), .5), [('krem', 8), ('zeytin', 4)], ('yesil', 1.5)); [zeytin(c, x, y, 1.1, s=i) for i, (x, y) in enumerate(((-84, -30), (-60, 62), (80, -40), (92, 40), (20, 92), (-20, -78)))]; ev(c, -14, 22, 1.2); insan(c, 34, 34, 1.15, 'beyaz', t, 0, 0, sac='is_')
        if t < an[0]:                                                                                                                 # ilk "deniz": çevredeki su halkalanır
            q = adim(t, kel('C02', 'Deniz,')-.1, an[0]); q > 0 and [ciz(c, daire(0, 0, 150+(120+70*i)*q), 'krem', 5*(1-q)+1, 1-q) for i in range(3)]
        bir = kel('C02', 'halkalar'); q = ara(t, bir-.2, bir+.5)*(1-ara(t, an[3]+.3, an[3]+1)); 
        if q > 0: f = t*2.2; [koy(c, daire((166+i*2)*math.cos(f-i*.12), (166+i*2)*math.sin(f-i*.12), (13-i*1.6)*q), duz('isik', 1-.12*i)) for i in range(7)]                       # tanrı bir ışıktır; halkayı çizerek döner
    if hz > 0:
        c.saveLayerAlpha(None, int(255*hz)); halkali(c, t, parla=0, gemi_=(t-kp-2.6)/1.5, fil_=0, halka_=2, kopru=ara(t, kp+.1, kp+3.2), sur=0, saray_=0, evler=(t-kp+.6)/3.6, pinar=0); c.restore()
    if ct-.4 < t < kp+2.7:                                                                                                               # beş çift ikiz: on çocuk halkaya dizilir, her birine bir taç konur
        for i in range(10):
            an_ = math.radians(-90+36*i+18); R_ = 221; w = ara(t, ct-.35+i*.05, ct+.1+i*.05)*(1-ara(t, kp+1.5+i*.04, kp+2.2+i*.04)); x, y = R_*math.cos(an_), R_*math.sin(an_)+28
            if w > .01: c.save(); c.translate(x, y); c.scale(w, w); koy(c, daire(0, -40, 51), duz('krem'), [('altin', 7), ('beyaz', 3)], ('tunc', 1.4)); insan(c, 0, 0, 1.55, 'lacivert', t, i, 0, i % 2 > 0, sac=('toprak', 'is_', 'kum')[i//2 % 3]); v = ara(t, ck-.35+i*.03, ck+.05+i*.03); v > .02 and (c.translate(0, -63-24*(1-v)), c.scale(.74, .74), koy(c, yol([(-17, 5, 1), (-21, -15, 1), (-10, -5), (0, -22, 1), (10, -5), (21, -15, 1), (17, 5, 1)]), duz('altin', v), [('isik', 2)], ('is_', 2.4))); c.restore()
    c.restore()
KRAL_BEZ = [('civit', 'gece', 'lacivert', 'mavi', 'civit'), ('gulbahar', 'nar', 'mercan', 'gul', 'gulbahar'), ('turkuaz', 'yesim', 'acik', 'krem', 'turkuaz'), ('mor', 'gulbahar', 'gul', 'krem', 'mor'), ('zeytin', 'fistik', 'kum', 'krem', 'zeytin')]
for i, b in enumerate(KRAL_BEZ): KIM[f'kr{i}'] = dict(ten='ten2' if i % 2 else 'ten', bez=b, kenar='altin', yas=0, sac=None, sakal=0, sacb=None)
def saray_yuk(k, t):
    """her kral bir kat ekler; saray durmadan uzar"""
    c = k.c; a = kel('C03', 'Her'); T = [a-.9+i*.52*(1-.02*i) for i in range(15)]; hk = 128; nk = sum(cik(adim(t, q, q+.6)) for q in T); y0 = 900; zk = 1-.42*ara(nk, 3, 12); cam = max(0, nk*hk-430/zk); gokyuzu(c, t, ('acik', 'krem', 'gumus', 'gul', 'beyaz'), 1.7); isik_hale(c, 960, 330, 700, 'isik', .35+.03*nk)
    c.save(); c.translate(0, cam*.35); koy(c, yol([(-60, 960), (300, 930), (1000, 915), (1700, 935), (1990, 960), (1990, 2200, 1), (-60, 2200, 1)]), boya('tas', ('kum', 'bal', 'krem', 'kiremit', 'kum'), .9), [('krem', 8), ('bal', 3)]); c.restore(); c.save(); c.translate(960, 900); c.scale(zk, zk); c.translate(-960, -900+cam)
    [c.drawPath(serit([(x-150+20*math.sin(t*.3+i), y), (x, y-14), (x+170, y+4)], (2, 26, 2), 20), duz('beyaz', .55)) for i, (x, y) in enumerate(((240, 260), (1660, 60), (330, -300), (1600, -560), (260, -820)))]
    for i, q in enumerate(T):
        v = cik(adim(t, q, q+.6)); w = 620-24*i
        if v <= 0: continue
        y = y0-i*hk; f = (gecis_(t, T[i], T[i]+.6)); r1 = [('krem', 'gulbahar'), ('gul', 'civit'), ('beyaz', 'turkuaz'), ('kum', 'nar'), ('acik', 'mor')][i % 5]
        yon = -1 if i % 2 else 1; X = 960+yon*(1-v)*820; Y = y-(1-v)*110
        koy(c, dik(X-w/2, Y-hk+16, w, hk-16, 3), boya('kumlu', (r1[0], kar(r1[0], 'krem', .4), kar(r1[0], 'bal', .4), 'bal', 'krem'), .7, 0, X, Y), [('krem', 6), ('kum', 2.4)], ('toprak', 1.8)); m = int(w/78)
        for j in range(m): x = X-w/2+w*(j+.5)/m; koy(c, yol([(x-16, Y, 1), (x-16, Y-58), (x, Y-80), (x+16, Y-58), (x+16, Y, 1)]), duz(r1[1]), [('altin', 4), ('isik', 1.4)], ('toprak', 1.2))
        koy(c, dik(X-w/2-16, Y-hk+2, w+32, 18, 5), duz(r1[1]), [('altin', 4)], ('toprak', 1.4))
        g = ara(t, q+.55, q+1.05); g < 1 and _krkol(c, X+yon*(w/2-20), Y-hk*.4, yon, i, g, zk)
    c.restore()
def _krkol(c, x, y, yon, i, g, zk=1.): c.save(); c.translate(x+yon*g*700, y); c.scale(-2.1*yon, 2.1); kol(c, f'kr{i % 5}', (-640*max(1, .82/zk), 110 if i % 3 else -120), (0, 0), 1 if i % 3 else -1, L=(350*max(1, .82/zk), 330*max(1, .82/zk)), w=(54, 42, 26), poz='acik', elk=1.3, er=False); c.restore()
def tapinak_ici(c, t, a=1.):
    c.drawPaint(boya('kumas', ('civit', 'gece', 'lacivert', 'civit', 'gece'), 1.6, 90)); sutunlar(c, (120, 480, 1440, 1800), 130, 960, 116, ('gumus', 'beyaz', 'kalay', 'acik', 'gumus'), 'kalay'); koy(c, dik(-20, 0, 1960, 74), boya('kumlu', ('altin', 'zirnik', 'bal', 'isik', 'isik'), .7), [('isik', 5), ('tunc', 2)], ('is_', 2))
    koy(c, yol([(-40, 955), (960, 940), (1960, 955), (1960, 1130, 1), (-40, 1130, 1)]), boya('tas', ('kalay', 'gumus', 'acik', 'kalay', 'civit'), .9), [('beyaz', 5), ('kalay', 2)])
def altin_at(k, t):
    """altın dökülür, içinden kanatlı atlar koşar"""
    c = k.c; a = Z['C04'][0]; ar = kel('C04', 'Arabasını'); bs = kel('C04', 'başı'); u = ara(t, bs-.5, bs+1.); d = ara(t, a-1.2, a+.5)*(1-ara(t, ar-.3, ar+.5)); c.save(); c.translate(0, 190*u); c.translate(960, 540); z = 1.0+.16*ara(t, ar, bs)*(1-u); c.scale(z, z); c.translate(-960, -540); c.save(); c.translate(0, -190); c.drawRect(skia.Rect.MakeWH(1920, 200), duz('gece')); c.restore(); tapinak_ici(c, t); isik_hale(c, 1180, 470, 820, 'zirnik', .55); A_ = lambda *q: boya('kumlu', ALTIN, .9, *q)
    # dev giysi eteği ve dizginler: heykelin yalnız altı görünür
    g = ara(t, a-.2, a+1.6); e = lambda x: 74+(900-74)*g
    v = ara(t, a+.4, ar+.5); ku = 960-960*g; ust = [(x, ku+16*math.sin(x*.021+t*3)+9*math.sin(x*.05-t*2)) for x in range(1040, 1761, 40)]; doldu = yol(ust+[(1760, 1000, 1), (1040, 1000, 1)]) if g < 1 else dik(1000, 0, 800, 1000)
    at_ = [(620, 890, 2.1, 0., 1), (400, 905, 2.35, 1.9, 2), (690, 938, 2.6, 3.7, 3)]; kn = ara(t, kel('C04', 'kanatlı')-.3, kel('C04', 'kanatlı')+.6)
    for x, y, kk, s, i in at_:                                                                                                           # atlar eteğin arkasından çıkar, dizginler tavana gider
        b = ara(t, a+.8+i*.22, a+2.3+i*.22); X = 1420+(x-1420)*b
        if b > 0: c.save(); c.translate(X, y); c.scale(-1, 1); at(c, 0, 0, kk*(.7+.3*b), t*.62, s, 'altin', .45+.95*kn, 'tunc', yele='isik', desen=A_(0, 0, 0)); c.restore(); ince(c, [(X-70*kk, y-134*kk), (X+(1330-X)*.5, 430-60*i), (1370, 74)], 'isik', (1.6, 3.4, 2.4), b)
    # dökülen altın yerde birikir, aşağıdan yukarı eteğe dönüşür
    if d > 0: X = 1390; c.drawPath(serit([(X, 40), (X+8*math.sin(t*5), 400), (X-10, 700), (X, 930)], (70*d, 46*d, 54*d, 90*d), 30), A_(90, 0, t*400)); koy(c, daire(X-40, 952, 420*d, 44*d), A_(0, t*30, 0), [('isik', 6), ('altin', 3)], ('tunc', 1.6))
    if g > 0:
        P = yol([(1290, 20, 1), (1262, 340), (1212, 660), (1160, 896, 1), (1230, 878), (1300, 902), (1380, 880), (1460, 904), (1540, 880), (1628, 900, 1), (1600, 600), (1556, 300), (1530, 20, 1)]); c.save(); c.clipPath(doldu, True); koy(c, P, A_(4, 100, 0), [('isik', 9), ('altin', 4)], ('tunc', 2.5)); c.save(); c.clipPath(P, True); g < 1 and c.drawPath(serit(ust, (12, 14, 12), 60), duz('isik', .9)); [ince(c, [(1310+i*27, 20), (1286+i*32, 360), (1190+i*56, 900)], ('tunc', 'isik', 'toprak')[i % 3], (2, 8, 6)) for i in range(8)]; [ciz(c, cizgi([(1150, 868-q), (1230, 850-q), (1300, 874-q), (1380, 852-q), (1460, 876-q), (1540, 852-q), (1630, 872-q)]), z_, 7) for q, z_ in ((0, 'nar'), (20, 'isik'))]; c.restore(); c.restore(); 
    w = ara(t, a+1.0, a+2.1)
    if w > 0:                                                                                                                            # arabanın kasası ve tekerleği: etek arabanın içinde durur
        c.save(); c.translate(1360, 930); c.scale(w, w); c.translate(-1360, -930); c.drawPath(serit([(1110, 850), (900, 832), (700, 800)], (13, 11, 8), 16), duz('tunc')); K = yol([(1106, 872, 1), (1078, 760), (1086, 640), (1128, 596), (1176, 640), (1262, 712), (1390, 744), (1530, 750), (1622, 744, 1), (1650, 800), (1640, 872, 1)]); koy(c, K, boya('dalga', ('asi', 'gulbahar', 'nar', 'tunc', 'asi'), .8, 0, 0, 0), [('altin', 15), ('isik', 6)], ('is_', 2)); [ciz(c, cizgi([(1140+i*92, 838), (1160+i*92, 800), (1190+i*92, 800), (1196+i*92, 826), (1176+i*92, 830)]), 'altin', 6) for i in range(5)]
        c.translate(1400, 868); c.rotate(-28*(1-w)*3); koy(c, halka(0, 0, 108, 88), A_(), [('isik', 4)], ('tunc', 2)); [ciz(c, cizgi([(0, 0), (90*math.cos(i*6.283/9), 90*math.sin(i*6.283/9))]), 'altin', 9) for i in range(9)]; koy(c, daire(0, 0, 20), duz('isik'), [('altin', 6)], ('tunc', 2)); c.restore()
    isik_hale(c, 1400, 20, 420*(.6+.6*u), 'isik', .95*max(g*.5, u)); c.restore()
PAL_A = dict(yel=('beyaz', 'krem', 'zirnik', 'beyaz', 'gul'), ser=('nar', 'altin', 'gulbahar', 'civit', 'nar'), gov=('toprak', 'asi', 'mor'), cat=('gulbahar', 'kiremit', 'nar'), duv='beyaz', tap=('gumus', 'altin'), kul='tunc')
PAL_B = dict(yel=('acik', 'beyaz', 'mavi', 'krem', 'yesim'), ser=('civit', 'turkuaz', 'lacivert', 'is_', 'civit'), gov=('is_', 'civit', 'toprak'), cat=('turkuaz', 'lacivert', 'yesim'), duv='kum', tap=('krem', 'turkuaz'), kul='kalay')
def liman(c, t, p, t0, gun=None):
    """yelken yelken üstüne: aynı liman iki kez kurulur, renkleri ayrıdır (p)"""
    g = .5-.5*math.cos((t-t0)*1.7) if gun is None else gun; gk = [kar(a_, b_, g) for a_, b_ in zip(('acik', 'krem', 'gumus', 'beyaz', 'gul'), ('civit', 'gece', 'lacivert', 'mavi', 'mor'))]; c.drawPaint(boya('sal', tuple(tuple(int(v) for v in q) for q in gk), 1.5, 0, -t*8, 60)) if gun is not None else (c.drawPaint(boya('sal', ('acik', 'gumus', 'krem', 'acik', 'gul'), 1.5, 0, 0, 60)), c.saveLayerAlpha(None, int(255*g)), c.drawPaint(boya('sal', ('civit', 'gece', 'lacivert', 'gece', 'mor'), 1.5, 0, 0, 60)), c.restore())
    a_ = (t-t0)*1.7/2 if gun is None else 1.2; isik_hale(c, 960+700*math.cos(a_+2.2), 420-330*abs(math.sin(a_+2.2)), 230, 'isik', .9); r = _rs(21)
    koy(c, yol([(-40, 470), (420, 440), (960, 425), (1500, 440), (1960, 470), (1960, 700, 1), (-40, 700, 1)]), boya('tas', ('kum', 'bal', 'krem', 'kiremit', 'kum'), .8), [('krem', 6), ('bal', 2.4)], ('toprak', 1.6))
    for i in range(30):
        x = -10+i*67; y = 470-34*math.sin((x+40)/2000*math.pi)+(i % 3)*20
        if abs(x-960) > 150: ev(c, x, y, 1.9+.6*r.random(), p['cat'][i % 3], p['duv'], i % 2 > 0); g > .4 and isik_hale(c, x-6, y-18, 26, 'kor', g)
    saray(c, 660, 466, 1.75, 4, p['duv'], p['cat'][0]); saray(c, 1260, 466, 1.75, 4, p['duv'], p['cat'][1]); tapinak(c, 960, 470, 2.1, *p['tap']); [kule(c, x, 520, 3.4, p['kul'], p['cat'][0]) for x in (120, 1800)]
    for i in range(4):
        y = 560+i*128; koy(c, yol([(x, y+(8+3*i)*math.sin(x*.005+t*(1+.1*i)*(1 if i % 2 else -1)+i*2)) for x in range(-120, 2061, 90)]+[(2060, 1200, 1), (-120, 1200, 1)]), boya('dalga', [DENIZ, ('civit', 'lacivert', 'mavi', 'turkuaz', 'gece')][i % 2], .8+.1*i, 0, t*20*(1 if i % 2 else -1), y), [('krem', 6), ('acik', 3)]); kk = 1.35+i*.85; n = [15, 10, 7, 5][i]; yn = 1 if i % 2 else -1
        for j in range(n): X = ((j+.5*(i % 2))*2300/n+yn*(t-t0)*(34+20*i)) % 2300-190; gemi(c, X, y+44+i*16+(j % 2)*12, kk*(1+.12*((j*7) % 3)), p['yel'][(i+j) % 5], p['gov'][(i+j) % 3], p['ser'][(i*2+j) % 5], t, i*3+j, True, yn < 0)
def liman_a(k, t): liman(k.c, t, PAL_A, kel('C04', 'Liman')-.6)
def on_el(k, t):
    """on el tek sütunda: birbirinize silah çekmeyeceksiniz"""
    c = k.c; a, b = Z['C05']; g = ara(t, a-1, b+1); c.drawPaint(boya('kumas', ('civit', 'gece', 'lacivert', 'civit', 'mavi'), 1.6, 0)); z = 1+.08*g; c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-960, -540); en = kel('C05', 'En'); ya = kel('C05', 'Birbirinize'); pr = .45+.55*ara(t, ya-.2, ya+1.2); isik_hale(c, 960, 540, 760, 'kor', .55*pr)
    koy(c, yol([(800, -20, 1), (808, 540), (796, 1100, 1), (1124, 1100, 1), (1112, 540), (1120, -20, 1)]), boya('kumlu', ('tunc', 'kor', 'altin', 'isik', 'isik'), .9, 0, 0, 0), [('isik', 14), ('altin', 6)], ('is_', 3)); r = _rs(2)
    for i in range(17):                                                                                                                  # sütundaki yasa: satırlar yanar
        y = 60+i*62; v = ara(t, en-.2+i*.10, en+.5+i*.10); x = 846
        while x < 1066: w = r.uniform(12, 30); ince(c, [(x, y+r.uniform(-6, 6)), (x+w*.5, y+r.uniform(-15, 15)), (x+w, y+r.uniform(-6, 6))], kar('asi', 'beyaz', v), (1.4, 4, 1.4)); x += w+9
    for i in range(10):
        yon = -1 if i % 2 else 1; j = i//2; t1 = a+.35+i*.24; v = cik(adim(t, t1, t1+.9)); y = 128+j*206+(60 if yon > 0 else 0)
        if v <= 0: continue
        X = 960-yon*(112+(j*37) % 40); c.save(); c.translate(X-yon*(1-v)*1000, y+3*math.sin(t*1.1+i)+(1-v)*60); c.scale(-2.05*yon, 2.05); kol(c, 'kral', (440, (-64, 10, 50, 80, 110)[j]*.6), (0, 0), 1 if j > 1 else -1, L=(240, 225), w=(46, 37, 26), poz='acik', elk=1.35, elters=j % 2 > 0); c.restore()
    isik_hale(c, 960, 540, 420, 'isik', .30*pr*ara(t, ya, ya+1.)); c.restore()
KON = [(math.radians(i*36), i) for i in range(10)]      # hiçbir baş közün tam önünde durmasın (hale gibi okunuyordu)
def _yuze(t, giris):
    """kamera halkadan 0. kralın yüzüne girer (giris) ya da yüzden halkaya çıkar: (oran, büyütme, ekrandaki baş yeri). Portreyle aynı ölçüde buluşur."""
    if giris: h = kel('C06', 'haksızlık'); return ara(t, h-2.7, h-.25), 2.7*1.75/(.40*KB0), 1097, 431
    a = kel('C07', 'Hep'); return 1-ara(t, a-.55, a+1.5), 2.7/(.40*KB0), 1208, 368
KB0 = 1.5+.35*250/500                                                                                                                     # 0. kralın ölçüsü (x 1600, y 660)
def yargi(k, t, altin=None):
    """karanlıkta yere oturmuş on kral, ortada köz"""
    c = k.c; a, b = Z['C06']; so = kel('C06', 'söndürür'); u = ara(t, a-.5, b); g = altin(t) if altin else 0.; c.drawPaint(boya('kumas', ('gece', 'gece', 'civit', 'gece', 'civit'), 2., 0)); z = 1.0+.13*u; yu, yz, yx, yy = _yuze(t, not altin); X0, Y0 = 1600, 660-114*KB0-1.1*math.sin(t*.9)*KB0; q_ = yz/z; z2 = z*q_**yu; v_ = (z2-z)/(yz-z); sx, sy = 960+(X0-960)*z, 590+(Y0-590)*z; sx, sy = sx+(yx-sx)*yu, sy+(yy-sy)*yu; c.save(); c.translate(sx, sy); c.scale(z2, z2); c.translate(-X0, -Y0)
    isik = 1-ara(t, kel('C06', 'bütün')-.4, so+.5); 
    koy(c, daire(960, 640, 860, 380), boya('tas', ('civit', 'gece', 'lacivert', 'gece', 'civit'), .9), [(kar('civit', 'altin', max(isik*.7, g)), 5)]); sn_ = ara(t, so-.5, so+1.)*(1-g); kz = (.85+.15*math.sin(t*3.1)*math.sin(t*1.9+1))*(1-.55*sn_); isik_hale(c, 960, 640, 640-220*sn_, 'kor', .5*kz*(1-isik*.5)); g > 0 and isik_hale(c, 960, 640, 980*g+60, 'altin', .8*g)
    for i in range(12):                                                                                                                  # çevredeki kandiller tek tek söner
        x = 60+i*164; q = 1-ara(t, kel('C06', 'bütün')-.5+i*.14, kel('C06', 'bütün')-.1+i*.14); q = max(q, 0); y = 170+36*math.sin(i*1.9); ince(c, [(x, -10), (x, y-26)], 'lacivert', (1, 1.6, 1)); koy(c, yol([(x-24, y-14, 1), (x-14, y+10), (x+14, y+10), (x+24, y-14, 1), (x, y-6)]), duz('tunc'), [(kar('tunc', 'isik', q), 3)]); 
        if q > 0: isik_hale(c, x, y-30, 120*q, 'isik', .8*q); koy(c, yol([(x-7*q, y-14), (x, y-44*q-4+3*math.sin(t*9+i), 1), (x+7*q, y-14)]), duz('isik'), [('kor', 2)])
        elif t < so+3: v = t-(kel('C06', 'bütün')-.1+i*.14); 0 < v < 2.6 and ince(c, [(x, y-18), (x+9*math.sin(v*2+i), y-60-v*26), (x-6*math.sin(v*2.4), y-90-v*48)], 'acik', (.4, 4, .4), .45*(1-v/2.6))
    gi = ara(t, a-.2, a+1.6); L_ = []
    for q, i in KON: x, y = 960+640*math.cos(q), 660+250*math.sin(q); L_.append((y, x, i))
    L_.append((655, 960, -1))
    for y, x, i in sorted(L_):
        if i < 0:
            [koy(c, yol([(960+dx-26, 668+dy, 1), (960+dx-14, 640+dy), (960+dx+6, 632+dy), (960+dx+24, 650+dy), (960+dx+28, 668+dy, 1)]), duz(kar(kar(('asi', 'kor', 'nar')[j % 3], 'isik', max(g, .25+.3*math.sin(t*2.6+j*1.7))), ('is_', 'asi', 'toprak')[j % 3], .72*sn_)), [(kar('kor', 'asi', .7*sn_), 4), ('is_', 1)]) for j, (dx, dy) in enumerate(((-54, 0), (-20, -10), (22, -8), (56, 2), (-34, 14), (4, 18), (38, 16)))]; isik_hale(c, 960, 648, 170, kar('kor', 'isik', ara(g, .3, .8)), .9*kz); continue
        ga = ara(g, .15+.06*((i*3) % 10), .55+.04*((i*3) % 10)) if i or not altin else ara(t, kel('C07', 'Hep')-1.2, kel('C07', 'Hep')+.9); oturan(c, x, y, 1.5+.35*(y-410)/500, kar('nar' if i % 3 else 'turkuaz', 'civit', ara(t, kel('C06', 'lacivert')-.3+i*.05, kel('C06', 'lacivert')+.6+i*.05)), kar('kor', 'isik', g), 1 if x < 960 else -1, ga, t, i, ga if i or not altin else 1., ara(g, .7, 1.))
    c.restore()
KIM['kralg'] = dict(KIM['kral'], bez=ALTIN, kenar='nar'); KIM['kraly'] = dict(KIM['kral'], tac=False)
TAC = [(-39, -34, 1), (-41, -58, 1), (-26, -50), (-14, -76, 1), (0, -58), (16, -78, 1), (28, -56), (46, -62, 1), (44, -24, 1), (6, -40)]
def kral_yakin(k, t):
    """kralın yüzü; tacı yerde, yük gibi durur: eliyle öteye iter. Sonra eli geri uzanır, onu alır ve takar."""
    c = k.c; a7, b7 = Z['C07']; h = kel('C06', 'haksızlık'); s_ = kel('C07', 'Sonra'); hp = kel('C07', 'Hep'); g = ara(t, s_+.6, hp-.3); w_ = ara(t, h+.6, a7+.4); z = 1.75-.75*w_; ay = kel('C07', 'Altını'); al = ara(t, s_+1.0, hp-1.2); tk = al >= .999
    c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-1130+170*w_, -430-110*w_); c.drawPaint(boya('kumas', ('gece', 'gece', 'civit', 'gece', 'civit'), 2., 0)); isik_hale(c, 330, 1000, 900, 'kor', .55*(1-.6*g)); g > 0 and isik_hale(c, 700, 1080, 1100, 'altin', .75*g)
    oturan(c, 250, 900, 3.4, 'civit', kar('kor', 'isik', g), 1, 0, t, 1, 0); oturan(c, 60, 1010, 4.0, 'civit', kar('kor', 'isik', g), 1, 0, t, 2, 0)
    bk = -.9*ara(t, a7+.1, ay-.2)*(1-ara(t, ay+1.0, s_))-.8*ara(t, s_+.2, s_+.8)*(1-ara(t, hp-1.7, hp-1.1))+.4*ara(t, hp-1.2, hp-.6); eg = 2*math.sin(t*.7)-3+4*bk*(bk < 0)+3*g; n = 1.6*math.sin(t*1.35+2.1); yarim(c, 'kral' if tk else 'kraly', 1230, 330, 2.7, False, t, 1, egik=eg, bak=bk, kas=-.1+.6*g, goz_=.8+.2*g, agiz=0.)
    c.save(); c.translate(1230, 330); c.scale(2.7, 2.7); ea = eg+.7*math.sin(t*.8+1); it = ara(t, ay+.35, ay+1.0); F = (-172-30*it, 268); q = al; B = lambda i, m: (1-q)**2*F[i]+2*q*(1-q)*m+q*q*0; dx, dy = B(0, -165), B(1, 0)
    u1 = ara(t, ay-.3, ay+.35)*(1-ara(t, ay+1.0, ay+1.7)); u2 = ara(t, s_+.3, s_+1.0); u3 = ara(t, hp-1.2, hp-.45)
    if u1 > .01: X, Y = dx+80, dy-14; kol(c, 'kral', (-52, 214), (X+(-70-X)*(1-u1), Y+(420-Y)*(1-u1)), -1, L=(134, 128), w=(36, 26, 18), poz='acik', elk=1.2, elm=172)                      # iter: parmak uçları tacın yanına dayanır
    if u2 > .01:                                                                                                                         # alır: tacın ön kenarını başparmakla öteki parmaklar arasında tutar, taç eliyle birlikte kalkar
        th = 100-78*yumusak(min(1, q*1.1))+40*u3; ux, uy = math.cos(math.radians(th)), -math.sin(math.radians(th)); gx, gy = -40+dx-7*q, -13+dy-9*q; X, Y = gx-34*ux, gy-34*uy; Y += (420-Y)*(1-u2); X, Y = (1-u3)**2*X+2*u3*(1-u3)*(-190)+u3*u3*(-120), (1-u3)**2*Y+2*u3*(1-u3)*20+u3*u3*430
        kol(c, 'kral', (-52, 214), (X, Y), -1, L=(134, 128), w=(36, 26, 18), poz='tut', elk=1.2, elm=th, elters=True)
    if not tk:
        isik_hale(c, dx-5, dy-40, 90, 'altin', .30+.35*g); c.save(); c.translate(-8+dx, 14-n*.5*q+dy); c.rotate(ea*q-7*(1-q), 14*q, 70*q); koy(c, yol(TAC), boya('kumlu', ('altin', 'zirnik', 'bal', 'isik', 'isik'), .3), [('isik', 3), ('altin', 1.6)], ('tunc', 1.4)); [koy(c, daire(x, y, 3.6), duz('nar'), [('gul', 1)]) for x, y in ((-26, -40), (0, -47), (26, -42))]; c.restore()
    if u2 > .01: ten = KIM['kral']['ten']; px, py = uy, -ux; koy(c, serit([(X+6*ux+13*px, Y+6*uy+13*py), (X+24*ux+13*px, Y+24*uy+13*py), (X+45*ux+5*px, Y+45*uy+5*py)], (7.5, 6.6, 4.6), 12), duz(ten), [(kar(ten, 'krem', .4), 1.6)], (kar(ten, 'asi', .55), 1.1))
    c.restore(); c.restore()
def yargi_altin(k, t): a = kel('C07', 'Hep'); return yargi(k, t, lambda q: ara(q, a-1.6, a+2.6))
def parlak(k, t):
    """en parlak hâli; bir an gölge geçer (görmeyi bilen), sonra ışık her yeri örter (bilmeyen)"""
    c = k.c; a, b = Z['C08']; g1 = kel('C08', 'çirkinleştiklerini'); b1 = kel('C08', 'Bilmeyene'); d = ara(t, g1-.7, g1+.6)*(1-ara(t, b1-.3, b1+.7)); p = ara(t, b1, b+.6); c.drawPaint(boya('dalga', DENIZ, 1.1, 0, t*18)); z = 1.12+.9*ara(t, a-1, b+2.6); c.save(); c.translate(960, 540); c.scale(z, z); halkali(c, t, parla=1+1.2*p); c.restore()
    if d > 0:
        m = Kat(k.S); m.c.drawPaint(duz('is_', 0)); A = k.al(); n = Harita(k.S); n.tarak(0, 74, 0, 90*d, 12); O = n.bas(A).astype(f32); gr = O[..., :3].mean(-1, keepdims=True); O = O[..., :3]*(1-.62*d)+(gr*np.array((.42, .36, .46), f32))*.62*d; return np.clip(O, 0, 255).astype(np.uint8)
    for i in range(9): r = _rs(i); f = t*.9+i*2.1; q = max(0, math.sin(f))**6*(.4+.6*p); q > .02 and isik_hale(c, 960+r.uniform(-420, 420)*z, 540+r.uniform(-360, 360)*z, 120*q+20, 'beyaz', q)
    p > 0 and isik_hale(c, 960, 520, 400+1100*p, 'altin', .6*p); q = ara(t, b-1.2, b+2.4)
    if q > 0: koy(c, daire(960, 540, 1260*q), boya('kumlu', ALTIN, 1.2, t*3, 960, 540), [('isik', 12)])
def ekle(ek):
    z, k = Z, kel
    ek('cebeli', cebeli, z['C01'][0]-1.5, 'tarak', 2.4, aci=0); ek('kiz', kiz_tepe, z['C02'][0]-.6, 'damla', 1.8, x=960, y=500, esnek=.3); ek('halka', halka_dogum, k('C02', 'Kızın')+.2, 'damla', 1.8, x=1060, y=520, esnek=.12)
    ek('saray', saray_yuk, k('C03', 'Her')-.7, 'tarak', 1.8, aci=-90); ek('at', altin_at, z['C04'][0]-.7, 'bat', 1.5, par=.08); ek('liman', liman_a, k('C04', 'Liman')-.35, 'damla', 1.7, x=1330, y=960)
    ek('on_el', on_el, z['C05'][0]-.9, 'tarak', 2., aci=90, par=.06); ek('yargi', yargi, z['C06'][0]-1.1, 'bat', 1.9, par=.05); ek('kral', kral_yakin, k('C06', 'haksızlık')-.1, 'erit', .6, par=.05, guc=0); ek('yargi2', yargi_altin, k('C07', 'Hep')-.6, 'damla', 1.1, par=.07, x=1200, y=330, esnek=.0); ek('parlak', parlak, z['C08'][0]-.8, 'damla', 1.8, x=960, y=640, esnek=.3)
