"""Kişiler: iğneyle çekilmiş damlalar. Baş yandan, burun sola bakar; baş boyu ~120 birim, merkez kulak önü.
Kumaş ince tarak, sakal ve saç saçak deseni, yanak iç içe damla."""
from sehir import *
KIM = dict(
    solon=dict(ten='ten', sac=(kar('toprak', 'kalay', .55), 'toprak', 'kalay', 'krem', 'is_'), sakal=1.0, sacb='kivir', bant='altin', bez=('krem', 'beyaz', 'kum', 'acik', 'krem'), kenar='lacivert', ortu=('lacivert', 'civit', 'mavi', 'acik', 'civit'), yas=.55),
    rahip=dict(ten='ten2', sac=None, sakal=0, sacb=None, bez=('beyaz', 'krem', 'gumus', 'kum', 'beyaz'), kenar='turkuaz', gerdan=True, yas=1.25, zayif=1),
    platon=dict(ten='ten', sac=('kum', 'toprak', 'krem', 'bal', 'gumus'), sakal=1.15, sacb='kisa', bez=('bal', 'kum', 'kiremit', 'toprak', 'bal'), kenar='asi', ortu=('asi', 'kiremit', 'toprak', 'bal', 'asi'), yas=.8),
    dede=dict(ten='ten', sac=('beyaz', 'kalay', 'krem', 'gumus', 'kum'), sakal=1.45, sacb='seyrek', bez=('zeytin', 'fistik', 'krem', 'yesil', 'zeytin'), kenar='krem', yas=1.3, zayif=1),
    cocuk=dict(ten='ten', sac=('toprak', 'is_', 'asi', 'bal', 'toprak'), sakal=0, sacb='cocuk', bez=('krem', 'beyaz', 'kum', 'gul', 'krem'), kenar='nar', yas=0, genc=1),
    kiz=dict(ten='ten', sac=('is_', 'toprak', 'asi', 'mor', 'is_'), sakal=0, sacb='uzun', bez=('beyaz', 'gul', 'krem', 'acik', 'beyaz'), kenar='mercan', yas=0, genc=.6),
    kral=dict(ten='ten', sac=('is_', 'is_', 'toprak', 'kalay', 'is_'), sakal=.7, sacb='kisa', tac=True, bez=('civit', 'gece', 'lacivert', 'mavi', 'civit'), kenar='altin', yas=.2),
    er=dict(ten='ten', sac=('toprak', 'is_', 'bal', 'asi', 'toprak'), sakal=.45, sacb='kisa', migfer=True, bez=('kiremit', 'asi', 'bal', 'kum', 'kiremit'), kenar='krem', yas=.1),
    kadin=dict(ten='ten', sac=('toprak', 'is_', 'asi', 'bal', 'toprak'), sakal=0, sacb='topuz', migfer=True, bez=('kiremit', 'asi', 'bal', 'kum', 'kiremit'), kenar='krem', yas=0),
    coban=dict(ten='ten2', sac=('toprak', 'is_', 'asi', 'bal', 'toprak'), sakal=.6, sacb='kisa', petasos=True, bez=('kum', 'krem', 'toprak', 'bal', 'kum'), kenar='toprak', yas=.7))
def birlestir(*L):
    b = skia.OpBuilder(); [b.add(p, skia.PathOp.kUnion_PathOp) for p in L]; return b.resolve()
def ince(c, P, renk, g=(.3, 1.6, .3), a=1.): c.drawPath(serit(P, g, 18), duz(renk, a))
def cizgiler(c, P, Q, n, renk, g=(.3, 1.4, .3), a=1.):
    """P'den Q'ya eşit aralıkla iğne çizgileri"""
    P, Q = np.array(P, float), np.array(Q, float)
    for i in range(n): u = i/max(1, n-1); ince(c, P+(Q-P)*u, renk, g, a)
def bas(c, kim, goz_=1., agiz=0., kas=0., bak=0.):
    k = KIM[kim]; T = k['ten']; ac, ko = kar(T, 'krem', .45), kar(T, 'asi', .45); gg = k.get('genc', 0); z = k.get('zayif', 0); y = k['yas']; j = 6*agiz; B = 1-.45*gg
    td = boya('hafif', (T, kar(T, 'krem', .16), kar(T, 'gul', .28), kar(T, 'bal', .22), kar(T, 'krem', .1)), .34, 20, 30, 10, goz=20)
    if gg >= .9: return _cocuk(c, k, goz_, agiz, kas, bak)
    if k['sacb'] == 'topuz': _sac_arka(c, k)
    P = [(-8, -60), (-26, -52), (-35, -38), (-37.5, -24), (-36.5, -14), (-35, -8), (-38, -1), (-43-1*B, 7), (-48.5-2*B, 15), (-46-B, 20.5), (-39.4, 22.4), (-38.6, 26), (-42, 30), (-38.8, 33.4), (-40.8, 37.4+j*.8), (-36.6, 42+j), (-38.4, 50+j), (-34, 60+j), (-20, 63+j*.8), (2, 54+j*.4), (17, 36), (26, 6), (28, -28), (14, -56)]
    if gg: P = [(x*.96-(1.5 if 20 < q < 60 else 0), q) for x, q in P]
    F = yol(P); koy(c, F, td, [(kar(T, 'krem', .2), 5.5), (kar(T, 'krem', .06), 3.4), (kar(T, 'asi', .35), .9)], None)
    c.save(); c.clipPath(F, True)
    c.drawPath(yol([(30, -60), (6, -50), (2, -10), (8, 18), (-4, 40), (-22, 58+j), (-16, 74+j), (40, 60)]), duz(ko, .22)); m = (-13, 20) if not z else (-12, 24)                                       # şakaktan çeneye gölge
    if not z: [koy(c, daire(m[0], m[1], q, q*.9), duz(r_)) for q, r_ in ((11, kar(T, 'gul', .55)), (8, kar(T, 'mercan', .25)), (4.6, kar(T, 'gul', .7)))]
    else: c.drawPath(yol([(-22, 14), (-8, 8), (2, 20), (-6, 40), (-18, 36)]), duz(ko, .5))
    c.drawPath(yol([(-36, -10), (-26, -13), (-12, -9), (-9, -2), (-18, 5), (-31, 4)]), duz(ko, .42))
    if y > .3:
        cizgiler(c, [(-36, -36), (-22, -38), (-6, -33)], [(-37, -25), (-24, -27), (-10, -23)], 3 if y > 1 else 2, ko, (.2, 1.5, .2), min(1, y)); cizgiler(c, [(-9, -4), (0, -8), (8, -10)], [(-8, 2), (1, 4), (8, 9)], 4 if y > 1 else 2, ko, (.2, 1.3, .2), min(1, y)); ince(c, [(-35, 17), (-27, 26), (-29, 41)], ko, (.4, 1.9, .3), min(1, y)); ince(c, [(-28, 7), (-20, 9), (-12, 6)], ko, (.2, 1.4, .2), min(1, y))
        if z: cizgiler(c, [(-22, 26), (-17, 38), (-20, 50)], [(-6, 18), (-2, 32), (-10, 48)], 4, ko, (.2, 1.3, .2), .8)
    c.restore()
    ince(c, [(-37, -4), (-34, 8), (-33, 17), (-38, 21)], ko, (.2, 1.5, .8)); koy(c, yol([(-47, 19.4), (-41, 15.6), (-35, 17.4), (-35.6, 21.6), (-40, 21.6)]), duz(ko, .55))
    koy(c, yol([(-42, 30), (-38.6, 26.8), (-31, 29.6), (-25, 32.8), (-38, 34)]), duz(kar('asi', T, .25))); koy(c, yol([(-38.4, 34+j*.4), (-41, 37.4+j*.8), (-36, 40.6+j), (-26, 33.6+j*.3)]), duz(kar('mercan', T, .4)))
    if agiz > .1: koy(c, yol([(-38.8, 33.2, 1), (-25, 32.6, 1), (-37.6, 34+j*.75, 1)]), duz('is_'))
    o = 4.8*goz_; e = 1+.18*gg                                                                                                             # göz: tek damla
    if goz_ > .12:
        p = yol([(-34.4, -4.6, 1), (-28, -5.6-o*.9*e), (-17.5, -4, 1), (-24, -2.2+o*.5), (-31, -2.4+o*.4)]); koy(c, p, duz('beyaz')); c.save(); c.clipPath(p, True); koy(c, daire(-28.4, -5-1.6*bak, 3.7*e, 5*e), duz('toprak'), [('is_', 1)]); c.drawPath(daire(-29, -5-1.6*bak, 1.8, 2.6), duz('is_')); c.drawPath(daire(-30.2, -7-1.6*bak, 1.), duz('beyaz')); c.restore()
    ince(c, [(-35.6, -4), (-28, -6.4-o*.9*e), (-20, -5.2-o*.15), (-14, -2.4)], 'is_', (.6, 2.5, 1.8, .3))
    kr = k['sac'][1] if k['sac'] else kar(T, 'is_', .62); kr = 'gumus' if kim == 'dede' else kr
    ince(c, [(-38, -15.4-2.6*max(0, kas)+3.4*max(0, -kas)), (-29, -20-3.4*kas), (-18, -18.6-2.4*kas), (-8, -12.6)], kr, (1.2, 3., 2.2, .3) if y < 1 else (.8, 2, 1.6, .2))
    _sac(c, k, kim, T, ko, ac, j)
def _tel(k, aci=0, s=.30, x=0, y=0): return boya('sacak', k['sac'], s, aci, x, y, goz=0)
def _sac_arka(c, k):
    b = k['sacb']
    if b == 'uzun': koy(c, yol([(0, -62), (30, -56), (46, -20), (48, 30), (60, 90), (52, 140), (20, 150), (12, 96), (14, 40)]), _tel(k, -6), [(k['sac'][1], 3)], None)
    if b == 'topuz': koy(c, daire(44, -18, 20, 18), _tel(k, 60), [(k['sac'][1], 3)], None)
def _sac(c, k, kim, T, ko, ac, j):
    b = k['sacb']; S = k['sac']
    koy(c, yol([(7, -11), (15, -17), (22, -10), (20, 3), (13, 13), (7, 9), (7, -1)]), duz(T), [(ac, 2.2), (ko, .9)]); ince(c, [(17, -10), (12, -8), (12, 2), (15, 5)], ko, (.4, 1.8, .4))                                       # kulak
    if k['sakal']:
        u = k['sakal']; Q = [(12, -6), (4, 14), (-8, 24), (-24, 25), (-36, 24.6), (-45, 32), (-41, 43+j), (-45, 58+j), (-41, 74*u+8+j), (-26, 96*u+6+j), (-20, 112*u+4+j, 1), (-6, 92*u+6+j*.7), (10, 66*u+6), (21, 38), (24, 8)]; koy(c, yol(Q), _tel(k, 8, .26, -10, 0), [(S[2], 2.6), (S[0], 1.2)], None)
        c.save(); c.clipPath(yol(Q), True)
        for i in range(6): x = -34+i*9; ince(c, [(x+4, 34+i*2+j), (x-1, 56*u+j), (x+6-i*2, (84-abs(i-2)*9)*u+j)], S[2] if i % 2 else S[1], (.3, 2., .3))
        c.restore()
        koy(c, yol([(-39, 25), (-30, 23), (-14, 30), (-8, 42), (-20, 38), (-33, 32), (-46, 33)]), _tel(k, 60, .2), [(S[2], 1)]); koy(c, yol([(-39.6, 35+j*.6), (-41, 38+j*.9), (-35, 40.6+j), (-27, 35+j*.4)]), duz(kar('mercan', T, .35)))
    if b in ('kisa', 'kivir', 'topuz', 'uzun', 'cocuk'):
        H = [(-24, -52), (-34, -42), (-22, -40), (-10, -36), (0, -26), (4, -12), (12, -18), (22, -10), (22, 14), (30, 22), (40, 4), (43, -26), (32, -58), (6, -74), (-14, -68)]
        if b == 'cocuk': H = [(-36, -44), (-38, -26), (-28, -31), (-20, -26), (-10, -30), (0, -20), (4, -8), (14, -16), (22, -8), (22, 18), (32, 28), (42, 4), (44, -28), (32, -60), (4, -76), (-20, -68)]
        if b == 'uzun': H[8:10] = [(24, 24), (38, 40)]
        koy(c, yol(H), _tel(k, 70, .26), [(S[1], 2.6), (S[2], 1.)], None)
        for i in range(6): u = i/5; ince(c, [(-22+20*u, -50-8*u), (2+16*u, -62+10*u), (24+12*u, -34+26*u)], S[2] if i % 2 else S[4], (.3, 1.8, .3), .9)
        if b == 'kivir':
            for x, q, r in [(-28, -50, 8), (-15, -62, 9), (2, -69, 10), (19, -65, 10), (33, -51, 10), (41, -33, 9.5), (42, -14, 9), (37, 5, 9), (30, 20, 8), (50, 0, 9), (50, 15, 9), (44, 29, 8.5), (35, 33, 7), (-14, -46, 7), (2, -52, 8.5), (18, -46, 9), (29, -32, 9), (29, -14, 8), (8, -33, 7)]: lule(c, x, q, r*.86, S, x*.13+q*.07)
    if b == 'seyrek': koy(c, yol([(10, -40), (24, -34), (24, 10), (34, 24), (42, 4), (42, -24), (32, -44)]), _tel(k, 80, .26), [(S[1], 2)], None)
    if b == 'kulah': koy(c, yol([(-36, -32), (-34, -54), (-8, -78), (24, -74), (44, -44), (44, -14), (20, -24), (-10, -28)]), boya('ince', ('kum', 'krem', 'bal', 'toprak', 'krem'), .5), [('krem', 5), ('bal', 2.4)], ('toprak', 1.4))
    if k.get('petasos'): koy(c, yol([(-30, -46), (-24, -72), (0, -84), (26, -74), (38, -44)]), duz('kum'), [('krem', 5), ('bal', 2)], ('toprak', 1.6)); c.save(); c.rotate(-5, 0, -46); koy(c, daire(2, -46, 66, 13), duz('kum'), [('krem', 4), ('bal', 2)], ('toprak', 1.6)); c.restore()
    if k.get('bant'): koy(c, yol([(-35, -40), (-10, -49), (20, -45), (43, -30), (42, -23), (20, -37), (-10, -41), (-35.6, -32)]), duz(k['bant']), [('isik', 2.2)], ('tunc', .8))
    if k.get('tac'): koy(c, yol([(-39, -34, 1), (-41, -58, 1), (-26, -50), (-14, -76, 1), (0, -58), (16, -78, 1), (28, -56), (46, -62, 1), (44, -24, 1), (6, -40)]), boya('kumlu', ('altin', 'zirnik', 'bal', 'isik', 'isik'), .3), [('isik', 3), ('altin', 1.6)], ('tunc', 1.4)); [koy(c, daire(x, q, 3.6), duz('nar'), [('gul', 1)]) for x, q in ((-26, -40), (0, -47), (26, -42))]
    if k.get('migfer') and k.get('_m', True): koy(c, yol([(-37, -30), (-38, -52), (-14, -80), (18, -80), (44, -54), (50, -12), (60, 26), (38, 20), (28, 2), (4, -18), (-12, -28)]), boya('hafif', ('tunc', 'bal', 'altin', 'kiremit', 'tunc'), .3), [('isik', 4.6), ('tunc', 3), ('krem', 1)], ('is_', 1.2)); koy(c, yol([(-24, -72), (0, -104), (40, -96), (66, -56), (70, -14, 1), (52, -50), (24, -78)]), _tel(dict(sac=('nar', 'gulbahar', 'mercan', 'is_', 'nar')), 40, .22), [('gulbahar', 3)], None)
def lule(c, x, y, r, S, a=0.):
    koy(c, daire(x, y, r, r*.92), duz(S[0]), [(kar(S[0], S[1], .7), 1.3)]); p = [(x+r*(.80-.70*u)*math.cos(a+u*6.6), y+r*(.76-.68*u)*math.sin(a+u*6.6)) for u in np.linspace(0, 1, 14)]; c.drawPath(serit(p, (r*.05, r*.16, r*.06), 26), duz(kar(S[0], S[2], .75)))
def gerdanlik(c, n=0.):
    P = [(-40, 110), (-16, 122), (12, 127), (42, 121), (66, 106)]
    for w, r_ in ((46, 'turkuaz'), (36, 'krem'), (32, 'lacivert'), (23, 'krem'), (19, 'altin'), (10, 'krem'), (7, 'turkuaz')): ciz(c, cizgi([(12+(x-12)*(1+w*.012), y+w*.62-n) for x, y in P]), r_, w if w > 60 else w)
    for i in range(9): u = i/8; x = -50+124*u; koy(c, daire(x, 151-n-19*abs(u-.5)**2*4, 3.6), duz('altin'), [('isik', 1.4)])
def govde(c, kim, gen=1., nefes=0.):
    """bel üstü gövde (y 560'a kadar iner)"""
    k = KIM[kim]; g = gen*(1-.10*k.get('zayif', 0)-.22*k.get('genc', 0)*(not k.get('genis'))); n = nefes; G = yol([(-26*min(1, g), 100-n), (-46*g, 106-n), (-86*g, 134-n), (-108*g, 205), (-112*g, 330), (-128*g, 600, 1), (178*g, 600, 1), (160*g, 330), (146*g, 200), (118*g, 134-n), (74*g, 103-n), (50, 96-n), (34, 118-n), (10, 128-n), (-12, 120-n)])
    koy(c, G, boya('kumas', k['bez'], .62, 0, 20, 0, goz=0), [(kar(k['bez'][0], 'toprak', .35), 5), (k['bez'][1], 3), (kar(k['bez'][0], 'toprak', .5), .9)]); c.save(); c.clipPath(G, True); d = kar(k['bez'][0], 'toprak', .5)
    for i in range(9): x = (-92+i*29)*g; ince(c, [(12+(x-12)*.42, 122), (x*.92, 230), (x*1.06, 420), (x*1.16, 620)], d if i % 2 else k['bez'][1], (.3, 2.6, 3.4, 2), .8)
    if k.get('ortu'):                                                                                                                      # omuzdan inen şal
        Q = yol([(60*g, 96), (120*g, 128), (152*g, 210), (166*g, 340), (190*g, 610, 1), (-140*g, 610, 1), (-130*g, 470), (-70*g, 380), (20*g, 290), (52*g, 200)]); koy(c, Q, boya('kumas', k['ortu'], .6, 32, 0, 0, goz=0), [(k['kenar'], 13), ('krem', 7.5), (k['ortu'][0], 5)])
        for i in range(7): u = i/6; ince(c, [(74*g+u*52, 120+u*12), (62*g+u*72, 260+u*30), (-20*g+u*130, 390+u*50), (-120*g+u*190, 480+u*90)], k['ortu'][3] if i % 2 else k['ortu'][1], (.3, 3., 3.4, 1.), .85)
    c.restore()
    Y = cizgi([(-30*min(1, g), 100-n), (-12, 120-n), (10, 128-n), (34, 118-n), (52, 96-n)]); ciz(c, Y, k['kenar'], 7); ciz(c, Y, 'krem', 1.6)
def bogaz(c, kim, n=0.):
    k = KIM[kim]; T = k['ten']; ko = kar(T, 'asi', .45); koy(c, yol([(-6, 34), (-6, 66), (-18, 92), (-44, 112-n), (-20, 150), (50, 150), (70, 108-n), (44, 88), *(((33, 60), (31, 36), (24, 6, 1)) if k['sac'] else ((26, 60), (15, 26)))]), boya('hafif', (T, kar(T, 'krem', .14), kar(T, 'gul', .2), kar(T, 'bal', .2), T), .34, 20, 30, 10, goz=20), [(ko, 1.2)])
    c.drawPath(yol([(-8, 44), (25, 12) if k['sac'] else (15, 27), (32, 40) if k['sac'] else (24, 48), (10, 66), (-8, 72)]), duz(ko, .4)); k.get('zayif') and cizgiler(c, [(2, 66), (0, 88), (-8, 108)], [(26, 60), (28, 86), (26, 110)], 3, ko)
ELLER = dict(acik=([(6, -12), (-10, -15), (-27, -14), (-46, -11), (-62, -6), (-61, -1.5), (-48, -1), (-60, 3), (-58, 7), (-44, 6), (-52, 10), (-48, 13.6), (-32, 12), (-22, 13), (-14, 23), (-8, 25), (-5, 17), (6, 12)], [[(-46, -1), (-28, -2)], [(-44, 6), (-28, 4)]]),
    isaret=([(6, -12), (-12, -15), (-30, -14), (-50, -12.6), (-68, -10), (-69, -5.4), (-50, -4.6), (-34, -4), (-36, 3), (-32, 9), (-22, 13), (-8, 13), (6, 12)], [[(-34, -3), (-20, -3)], [(-35, 3), (-21, 3)]]),
    tut=([(6, -12), (-9, -15), (-24, -17), (-36, -13), (-44, -5), (-42, 1), (-34, 0), (-43, 5), (-39, 10), (-30, 8), (-33, 14), (-24, 17), (-12, 15), (6, 12)], [[(-34, 0), (-20, -2)], [(-30, 8), (-18, 6)], [(-10, -13), (-20, -7), (-31, -8)]]),
    koy=([(6, -12), (-10, -17), (-30, -19), (-46, -11), (-53, 3), (-49, 6), (-41, -1), (-30, -4), (-24, 3), (-27, 13), (-23, 17), (-14, 11), (6, 12)], [[(-40, -4), (-26, -8)], [(-32, -5), (-20, -6)]]))
def el(c, x, y, a, ten, poz='acik', k=1., ters=False):
    P, L = ELLER[poz]; c.save(); c.translate(x, y); c.rotate(a); c.scale(k, -k if ters else k); koy(c, yol(P), duz(ten), [(kar(ten, 'krem', .4), 2.6), (ten, 1.2)], (kar(ten, 'asi', .55), 1.2)); [ince(c, l, kar(ten, 'asi', .6), (.3, 1.2, .3)) for l in L]; c.restore()
def kol(c, kim, omuz, uc, buk=1., L=(120, 116), w=(36, 27, 19), poz='acik', elk=1.15, renk=None, elters=False, ela=0., yen=True, er=True, elsiz=False, elm=None):
    """omuzdan ele: dirsek kendi bulunur; buk işareti dirseğin yönü. El her zaman kola bağlıdır."""
    k = KIM[kim]; ox, oy = omuz; dx, dy = uc[0]-ox, uc[1]-oy; d = math.hypot(dx, dy); a, b = L; m = (a+b)*.995; f = max(1., d/m); a, b = a*f, b*f; q = math.acos(max(-1, min(1, (a*a+d*d-b*b)/(2*a*max(d, 1e-6))))); t = math.atan2(dy, dx)+q*buk; ex, ey = ox+a*math.cos(t), oy+a*math.sin(t); s = math.atan2(uc[1]-ey, uc[0]-ex); bz = renk or k['bez']; koyu = kar(bz[0], 'toprak', .5)
    elsiz or el(c, uc[0], uc[1], math.degrees(s)+180+ela if elm is None else 180-elm, k['ten'], poz, elk, elters)          # elm: elin baktığı mutlak yön (0 sağ, 90 yukarı)
    wx, wy = uc[0]-4*math.cos(s), uc[1]-4*math.sin(s); p = birlestir(serit([(ox, oy), (ex, ey)], (w[0], w[0]*1.02, w[1])), daire(ox, oy, w[0]), daire(ex, ey, w[1]), serit([(ex, ey), (wx, wy)], (w[1], w[1]*.92, w[2])))
    r_ = max(a*(.46 if er is True else er or .1), w[0]*1.10+.20*a); B_ = p.getBounds().makeOutset(8, 8)
    def soldur(q0, q1): c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kDstIn, Shader=skia.GradientShader.MakeRadial((ox, oy), q1, [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 255)], [0, q0/q1, 1]))); c.restore()
    if er: c.saveLayer(B_)                                                                                # kumaş omuz yuvarlağının içinde gövdeye karışır, kolun geri kalanı örtücü kalır; çizgiler daha geç başlar
    koy(c, p, boya('kumas', bz, .5, math.degrees(s)+90, 0, 0, goz=0))
    if er: ux, uy = math.cos(t)*w[0], math.sin(t)*w[0]; c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kDstIn, Shader=skia.GradientShader.MakeLinear([(ox-.05*ux, oy-.05*uy), (ox+1.25*ux, oy+1.25*uy)], [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 255)]))); c.restore(); c.saveLayer(B_)
    koy(c, p, duz('krem', 0.), [(koyu, 4.4), (bz[1], 2.8), (koyu, .8)]); c.save(); c.clipPath(p, True); f = lambda u, q, X, Y, a_: (X[0]+(Y[0]-X[0])*u-math.sin(a_)*q, X[1]+(Y[1]-X[1])*u+math.cos(a_)*q); O, E_, W_ = (ox, oy), (ex, ey), (wx, wy)
    kes = abs((math.degrees(s-t)+180) % 360-180) > 62                                                       # keskin dirsekte kıvrımlar dolanıp düğüm olmasın: iki parça ayrı çizilir
    for i in range(4):
        q = (i-1.5)*.42; r3 = koyu if i % 2 else bz[1]; U = [f(.1+.1*i, q*w[0], O, E_, t), f(.75, q*w[1]*1.3, O, E_, t)]; A = [f(.12, q*w[1]*1.5, E_, W_, s), f(.85, q*w[2]*1.2, E_, W_, s)]
        if kes: ince(c, [U[0], f(.45, q*w[1]*1.35, O, E_, t), U[1]], r3, (.3, 2., .3), .8); ince(c, [f(.16+.07*i, q*w[1]*1.3, E_, W_, s), f(.5, q*w[1]*1.1, E_, W_, s), A[1]], r3, (.3, 2.2, .3), .8)
        else: ince(c, U+A, r3, (.3, 2.4, 2., .3), .8)
    c.restore()
    if er: soldur(w[0]*1.10, r_)
    n = (-math.sin(s), math.cos(s)); ciz(c, cizgi([(wx+n[0]*w[2], wy+n[1]*w[2]), (wx-n[0]*w[2], wy-n[1]*w[2])]), k['kenar'], 6); return ex, ey
def yarim(c, kim, x, y, k=1., ters=False, t=0., s=0, kollar=(), arka=(), egik=0., one=0., **y_):
    """bel üstü kişi. kollar: (omuz, uç, bük, {…}) öne; arka: gövdenin arkasına"""
    c.save(); c.translate(x, y); c.scale(-k if ters else k, k); n = 1.6*math.sin(t*1.35+s*2.1); u = (t+s*1.37) % 3.7; y_ = dict(y_); y_['goz_'] = y_.get('goz_', 1.)*(1-math.exp(-((u-1.7)/.07)**2)); q = KIM[kim]
    for o, e, b, z in arka: kol(c, kim, o, e, b, **z)
    bogaz(c, kim, n); govde(c, kim, nefes=n)
    if q['sacb'] == 'uzun': c.save(); c.translate(-8-one, 14-n*.5); c.rotate(egik+.7*math.sin(t*.8+s), 14, 70); _sac_arka(c, q); c.restore()
    if not q.get('gerdan'): [kol(c, kim, o, e, b, **z) for o, e, b, z in kollar if z.get('altta')]
    c.save(); c.translate(-8-one, 14-n*.5); c.rotate(egik+.7*math.sin(t*.8+s), 14, 70); bas(c, kim, **y_); c.restore()
    for o, e, b, z in kollar: kol(c, kim, o, e, b, **z)
    if q.get('gerdan'): gerdanlik(c, n)
    c.restore()
KIM['solonc'] = dict(KIM['solon'], sakal=0, sacb='cocuk', yas=0, genc=1, genis=1, sac=('toprak', 'is_', 'asi', 'bal', 'toprak'))   # rahibin gözünde Solon
def _cocuk(c, k, goz_, agiz, kas, bak):
    """çocuk başı: yuvarlak alın, küçük burun, iri göz"""
    T = k['ten']; ac, ko = kar(T, 'krem', .4), kar(T, 'asi', .4); j = 5*agiz; c.save(); c.translate(6, 22); c.scale(.86, .86)
    F = yol([(-6, -62), (-27, -56), (-40, -42), (-43, -25), (-40, -11), (-37, -3), (-38, 2), (-42, 8), (-45, 12.5), (-42.4, 17), (-37.6, 18.6), (-37.4, 21.6), (-40.4, 25), (-37.4, 28), (-39, 31+j*.7), (-34.6, 35+j), (-35.6, 42+j), (-29, 50+j), (-16, 52+j*.7), (4, 45), (20, 28), (30, 4), (32, -28), (16, -56)])
    koy(c, F, boya('hafif', (T, kar(T, 'krem', .2), kar(T, 'gul', .3), kar(T, 'krem', .1), T), .34, 20, 30, 10, goz=10), [(ac, 4), (kar(T, 'krem', .1), 2.4), (ko, .9)]); [koy(c, daire(-15, 18, q, q*.9), duz(r_)) for q, r_ in ((12.5, kar(T, 'gul', .55)), (9, kar(T, 'mercan', .25)), (5, kar(T, 'gul', .7)))]
    koy(c, yol([(-40.4, 25), (-37.4, 22.2), (-31, 24.6), (-26.6, 27.4), (-37, 28.6)]), duz(kar('mercan', T, .15))); koy(c, yol([(-37.2, 28.6+j*.4), (-39, 31+j*.8), (-34.6, 34+j), (-27.6, 28.2)]), duz(kar('mercan', 'gul', .35)))
    if agiz > .1: koy(c, yol([(-37.4, 28, 1), (-27, 27.6, 1), (-36.4, 29+j*.8, 1)]), duz('is_'))
    o = 7*goz_
    if goz_ > .12: p = yol([(-36.4, -2, 1), (-29.6, -4-o*.95), (-17.4, -1.4, 1), (-24, 1.2+o*.55), (-32, 1+o*.45)]); koy(c, p, duz('beyaz')); c.save(); c.clipPath(p, True); koy(c, daire(-29, -1.6-1.8*bak, 5.4, 7), duz('toprak'), [('is_', 1.2)]); c.drawPath(daire(-29.8, -1.6-1.8*bak, 2.7, 3.7), duz('is_')); c.drawPath(daire(-31.4, -4.6-1.8*bak, 1.7), duz('beyaz')); c.restore()
    ince(c, [(-37.6, -1.6), (-29.6, -4.8-o*.95), (-20, -3.4-o*.2), (-14, 0)], 'is_', (.6, 2.6, 1.9, .3)); ince(c, [(-40, -17-3*kas), (-30, -22-4*kas), (-17, -17-2*kas)], k['sac'][1], (.8, 2.3, .4))
    koy(c, yol([(7, -7), (15, -13), (23, -6), (21, 7), (14, 16), (8, 11), (7, 2)]), duz(T), [(ac, 2.2), (ko, .9)]); ince(c, [(17, -6), (12, -4), (12, 6), (15, 8)], ko, (.4, 1.8, .4))
    koy(c, yol([(-42, -44), (-43, -26), (-36, -33), (-31, -23), (-25, -32), (-17, -22), (-11, -31), (-3, -19), (3, -7), (14, -15), (24, -6), (24, 20), (33, 30), (45, 8), (48, -28), (34, -62), (4, -78), (-24, -70)]), _tel(k, 70, .26), [(k['sac'][1], 2.6), (k['sac'][2], 1.)], None)
    for i in range(6): u = i/5; ince(c, [(-24+22*u, -54-8*u), (2+16*u, -64+10*u), (26+12*u, -36+28*u)], k['sac'][2] if i % 2 else k['sac'][4], (.3, 1.8, .3), .9)
    if k.get('bant'): koy(c, yol([(-42, -42), (-14, -52), (18, -48), (47, -32), (46, -24), (18, -40), (-14, -44), (-42.6, -34)]), duz(k['bant']), [('isik', 2.2)], ('tunc', .8))
    c.restore()
