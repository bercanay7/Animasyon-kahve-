"""Kişiler: adı olan herkes tek yerden gelir, sahneden sahneye aynı kalır. bas_(kim) yandan baş; tam(kim) boydan; Galileo'nun yüzü bir de önden."""
from yer import *; from figur import _p
KIM = dict(
    cosimo=dict(y=dict(burun=1.0, kemer_=.55, cene=.1, yas=.7, ince=.8, ten='ten', kasrenk='boz'), sac=('boz', 'ense', .0), sakal=None, bas=('kizil', -.12), renk='kizil', ic='kara', ton=-.10),
    lorenzo=dict(y=dict(burun=.35, kemer_=-.55, cene=1.6, yas=.25, ten='ten2', kasrenk='kara'), sac=('kara', 'omuz', .10), sakal=None, bas=None, renk='mercan', ic='kara', ton=-.04),
    kardes=dict(y=dict(burun=.75, kemer_=.25, cene=.2, ten='ten', kasrenk='kara'), sac=('kara', 'kivir', .12), sakal=None, bas=None, renk='lapis', ic='fildis', ton=.12),
    katil=dict(y=dict(burun=1.15, kemer_=.4, cene=.5, yas=.8, ince=.6, ten='ten2', kasrenk='kara'), sac=('gri', 'kisa', -.25), sakal=('gri', .15, -.3), bas=None, renk='porfir', ic='kara', ton=-.25),
    papa=dict(y=dict(burun=1.0, kemer_=.5, cene=.7, yas=.9, ten='ten', kasrenk='boz'), sac=('fildis', 'ense', -.12), sakal=None, bas=('takke', 0), renk='fildis', ic='kizil', ton=-.04),
    papa2=dict(y=dict(burun=.65, kemer_=-.25, cene=1.3, yas=.55, ten='ten', kasrenk='gri'), sac=('gri', 'ense', .10), sakal=None, bas=('takke', 'kizil'), renk='kizil', ic='fildis', ton=.04),
    papa3=dict(y=dict(burun=.75, kemer_=-.15, cene=.2, yas=.5, ten='ten', kasrenk='agac'), sac=('agac', 'ense', -.05), sakal=('agac', .7, .02), bas=('takke', 'kizil'), renk='kizil', ic='fildis', ton=.08),
    fatih=dict(y=dict(burun=.9, kemer_=.75), sac=None, sakal=('agac', .35, .04), bas=('kavuk', 0), renk='kizil', ic='lapis', ton=0),
    cem=dict(y=dict(burun=.95, kemer_=.7, kasrenk='agac'), sac=None, sakal=('agac', .1, .12), bas=('kavuk2', 0), renk='turkuaz', ic='fildis', ton=-.05),
    bellini=dict(y=dict(burun=.8, kemer_=.2, yas=.6, kasrenk='boz'), sac=('agac', 'omuz', .06), sakal=None, bas=('kep', 0), renk='kara', ic='fildis', ton=.12),
    usta=dict(y=dict(burun=.9, kemer_=.1, yas=.6, ten='ten2', kasrenk='boz'), sac=('boz', 'kisa', -.05), sakal=('boz', .55, .0), bas=None, renk='siena', ic='fildis', ton=-.25),
    cocukmik=dict(y=dict(burun=.45, kemer_=-.2, cene=-.3, ten='ten', kasrenk='agac'), sac=('agac', 'kivir', .02), sakal=None, bas=None, renk='yesil', ic='fildis', ton=.05),
    cocukleo=dict(y=dict(burun=.4, kemer_=-.1, cene=-.5, ten='ten', kasrenk='agac'), sac=('agac', 'omuz', .10), sakal=None, bas=None, renk='mercan', ic='fildis', ton=0),
    cocukklem=dict(y=dict(burun=.55, kemer_=.1, cene=-.2, ten='ten', kasrenk='kara'), sac=('kara', 'kivir', .14), sakal=None, bas=None, renk='lapis', ic='fildis', ton=.15),
    mik=dict(y=dict(burun=.2, kemer_=-1.1, cene=.2, yas=.8, ince=.5, ten='ten2', kasrenk='kara'), sac=('agac', 'kisa', -.35), sakal=('agac', .5, -.35), bas=None, renk='kara', ic='gri', ton=.14),
    duk=dict(y=dict(burun=.9, kemer_=.3, cene=.9, ten='ten', kasrenk='agac'), sac=('agac', 'omuz', -.1), sakal=('biyik', 0, 0), bas=None, renk='gece', ic='altin', ton=.08),
    galileo=dict(y=dict(burun=.7, kemer_=.1, yas=1., ten='ten', kasrenk='kalsedon'), sac=('kalsedon', 'ense', -.05), sakal=('kalsedon', 1.0, .02), bas=None, renk='kara', ic='fildis', ton=.16),
    annamaria=dict(y=dict(burun=.35, kemer_=-.55, yas=.55, cene=.5, ten='ten', kasrenk='boz'), sac=('fildis', 'kabarik', -.10), sakal=None, bas=None, renk='porfir', ic='kalsedon', ton=.08),
    sonduk=dict(y=dict(burun=1.0, kemer_=.2, cene=1.7, yas=.8, ten='ten', kasrenk='boz'), sac=('fildis', 'peruk', -.16), sakal=None, bas=None, renk='kizil', ic='altin', ton=.0),
    avr1=dict(y=dict(burun=1.2, kemer_=.3, cene=.6, yas=.5, ten='ten', kasrenk='boz'), sac=('fildis', 'peruk', -.12), sakal=None, bas=('uckose', 0), renk='porfir', ic='fildis', ton=.06),
    avr2=dict(y=dict(burun=.6, kemer_=-.2, cene=1.2, yas=.2, ten='ten', kasrenk='boz'), sac=('fildis', 'peruk', -.06), sakal=None, bas=None, renk='lapis', ic='altin', ton=.04),
    avr3=dict(y=dict(burun=1.0, kemer_=.7, cene=.2, yas=.7, ten='ten2', kasrenk='boz'), sac=('fildis', 'peruk', -.18), sakal=None, bas=('tac', 0), renk='yesil', ic='altin', ton=.04),
    avr4=dict(y=dict(burun=.8, kemer_=.1, cene=.9, yas=.4, ten='ten', kasrenk='agac'), sac=('fildis', 'peruk', -.10), sakal=('biyik', 0, 0), bas=('uckose', 0), renk='kizil', ic='fildis', ton=.0),
    rakip=dict(y=dict(burun=1.1, kemer_=.7, cene=.6, yas=.5, ten='ten2', kasrenk='kara'), sac=('gri', 'ense', 0), sakal=None, bas=('malakit', -.3), renk='malakit', ic='kara', ton=-.3),
    banker=dict(y=dict(burun=1.3, kemer_=.15, cene=.9, yas=.45, ten='ten', kasrenk='agac'), sac=('agac', 'ense', -.1), sakal=('biyik', 0, 0), bas=('kep', 0), renk='siena', ic='kara', ton=-.10),
    gardiyan=dict(y=dict(burun=.8, kemer_=-.3, cene=.8, ten='ten2', kasrenk='agac'), sac=('agac', 'kisa', -.2), sakal=('agac', .4, -.2), bas=None, renk='gri', ic='agac', ton=-.12),
    asker=dict(y=dict(burun=.9, cene=1., ten='ten2', kasrenk='kara'), sac=('agac', 'ense', -.2), sakal=('agac', .1, -.2), bas=('migfer', 0), renk='gri', ic='agac', ton=-.05),
    rahip=dict(y=dict(burun=.8, cene=.2, yas=.3, ten='ten', kasrenk='agac'), sac=('agac', 'tepe', -.1), sakal=None, bas=None, renk='kara', ic='kara', ton=.10),
    kral=dict(y=dict(burun=1.1, kemer_=.2, cene=1., yas=.6, ten='ten2', kasrenk='kara'), sac=('gri', 'omuz', -.1), sakal=None, bas=('tac', 0), renk='porfir', ic='altin', ton=.06),
    yonetici=dict(y=dict(burun=.7, kemer_=-.2, cene=1.1, yas=.35, ten='ten2', kasrenk='kara'), sac=('kara', 'ense', .1), sakal=('biyik', 0, 0), bas=('kep', 0), renk='lapis', ic='altin', ton=.05),
    buyuk=dict(y=dict(burun=1.0, kemer_=.8, yas=.4, kasrenk='kara'), sac=None, sakal=('kara', .35, .10), bas=('kavuk', 0), renk='malakit', ic='fildis', ton=-.1),
    kral2=dict(y=dict(burun=.7, kemer_=-.3, cene=1.4, yas=.5, ten='ten2', kasrenk='kara'), sac=('kara', 'ense', .1), sakal=None, bas=('tac', 0), renk='lapis', ic='altin', ton=0),
    kral3=dict(y=dict(burun=1.2, kemer_=.3, cene=.2, ten='ten', kasrenk='agac'), sac=('agac', 'omuz', .08), sakal=None, bas=('tac', 0), renk='lapis', ic='altin', ton=.04),
    misir=dict(y=dict(burun=1.15, kemer_=.3, yas=.8, ten='ten2', kasrenk='kalsedon'), sac=None, sakal=('kalsedon', .9, .0), bas=('kavuk', 0), renk='porfir', ic='fildis', ton=0),
    leo=dict(y=dict(burun=.6, kemer_=-.2, cene=1.0, yas=.3, ten='ten', kasrenk='agac'), sac=('agac', 'ense', .05), sakal=None, bas=('takke', 0), renk='fildis', ic='kizil', ton=-.04),
    klem=dict(y=dict(burun=1.0, kemer_=.2, cene=.3, yas=.3, ten='ten', kasrenk='kara'), sac=('kara', 'ense', .1), sakal=None, bas=('takke', 0), renk='fildis', ic='kizil', ton=-.04),
    dukb=dict(y=dict(burun=.8, kemer_=.4, cene=.7, ten='ten', kasrenk='kara'), sac=('kara', 'ense', .1), sakal=('kara', .12, .1), bas=('tac', 0), renk='kizil', ic='altin', ton=-.02),
    dost=dict(y=dict(burun=.9, kemer_=.1, cene=.2, yas=.3, ten='ten', kasrenk='agac'), sac=('agac', 'kivir', .02), sakal=('agac', .25, .02), bas=None, renk='malakit', ic='fildis', ton=-.05),
    katip=dict(y=dict(burun=1.15, kemer_=.2, cene=-.2, yas=.5, ince=.7, ten='ten', kasrenk='boz'), sac=('boz', 'ense', -.1), sakal=None, bas=('kep', 0), renk='gri', ic='kara', ton=-.15),
    yasli=dict(y=dict(burun=1.3, kemer_=.25, cene=.6, yas=1., ten='ten', kasrenk='kalsedon'), sac=('kalsedon', 'ense', -.02), sakal=('kalsedon', .5, .0), bas=('kep', 0), renk='siena', ic='kara', ton=-.10),
    adam1=dict(y=dict(burun=.95, kemer_=.2, cene=.5, yas=.2, ten='ten', kasrenk='agac'), sac=('agac', 'ense', .0), sakal=('agac', .15, .0), bas=('malakit', -.2), renk='malakit', ic='kara', ton=-.15),
    adam2=dict(y=dict(burun=.6, kemer_=-.2, cene=1., yas=.4, ten='ten', kasrenk='boz'), sac=('siena', 'ense', -.1), sakal=None, bas=('kep', 0), renk='siena', ic='fildis', ton=-.15),
    gelin=dict(y=dict(burun=.35, kemer_=-.4, cene=-.2, ten='ten', kasrenk='agac'), sac=('agac', 'omuz', .16), sakal=None, bas=None, renk='mercan', ic='altin', ton=.10),
    damat=dict(y=dict(burun=.8, kemer_=.1, cene=.8, yas=.2, ten='ten', kasrenk='kara'), sac=('kara', 'kisa', .08), sakal=('kara', .12, .05), bas=None, renk='lapis', ic='altin', ton=.05),
    leog=dict(y=dict(burun=.6, kemer_=-.2, cene=.6, ten='ten', kasrenk='agac'), sac=('agac', 'omuz', .10), sakal=None, bas=None, renk='mercan', ic='fildis', ton=0),
    klemg=dict(y=dict(burun=.95, kemer_=.2, cene=.2, ten='ten', kasrenk='kara'), sac=('kara', 'kivir', .14), sakal=None, bas=None, renk='lapis', ic='fildis', ton=.12),
    halk=dict(y=dict(), sac=('agac', 'omuz', 0), sakal=None, bas=None, renk='yesil', ic=None, ton=0))
def kivir(renk, ton=0.):
    """kıvırcık saç: iç içe lüleler"""
    O = [_p([(-34, -38), (-36, -56), (-14, -78), (18, -76), (44, -54), (50, -20), (44, 14), (34, 40), (20, 36), (17, 14), (12, -10), (-2, -28), (-18, -36), (-30, -34)], renk, 50, -.2+ton, dikis=.6)]; r = np.random.default_rng(4)
    for i, (x, y) in enumerate([(-28, -46), (-18, -62), (0, -70), (19, -66), (35, -50), (43, -30), (43, -8), (38, 14), (28, 28), (-12, -46), (6, -50), (23, -44), (31, -24), (29, -2), (24, 14)]):
        R_ = 11.5; a = r.random()*6; O += [Parca(daire(x, y, R_, n=20), renk, 51+i, .3, .5, ton-.06*(i % 2), (.8, .3, .2), dikis=.45), Parca(serit([(x+R_*.6*(1-k/5)*math.cos(a+k*1.3), y+R_*.6*(1-k/5)*math.sin(a+k*1.3)) for k in range(5)], (.4, 1.7, .4), 4), renk, 70+i, ton=ton+.30, dikis=0, a=.8)]
    return O
def kivirli_kavuk(bez='fildis', ic='turkuaz'): return T(kavuk(bez, ic), olc(.90, .84, 6, -30))
def migfer(): return [_p([(-41, -22), (-38, -58), (-14, -82), (18, -80), (42, -56), (48, -14), (62, 18), (44, 14), (28, 4), (8, -14), (-14, -22)], 'gri', 60, .08, (.6, .5, .4), dikis=.8, sert=(6,)), Parca(serit([(-30, -58), (4, -84), (40, -54)], (1, 5, 1), 7), 'gri', 61, ton=.45, dikis=.3), Parca(daire(6, -20, 4), 'altin', 62, dikis=.4)]
def takke(renk='fildis'): return [_p([(-30, -46), (-22, -62), (2, -70), (26, -60), (36, -38), (30, -26), (4, -38)], renk, 60, .1, (.8, .4, .2), dikis=.7)]
def kep(renk='kara', ton=.18): return [_p([(-40, -40), (-44, -54), (-24, -76), (12, -80), (42, -62), (48, -38), (20, -44), (-16, -42)], renk, 60, ton, (1.2, .4, .3), dikis=.7), Parca(serit([(-41, -43), (0, -46), (47, -40)], (5, 8, 5), 6), renk, 61, ton=ton+.1, dikis=.5)]
def peruk(renk='fildis', ton=0.):
    """1700'lerin pudralı peruğu: şakakta sucuk lüleler, ensede kurdeleli kuyruk"""
    return [Parca(serit([(38, 10), (50, 36), (50, 62), (44, 88)], (9, 9, 7, 2), 8), renk, 48, .1, .5, ton-.14, (.4, .4, .15), dikis=.6), _p([(-30, -42), (-31, -58), (-12, -76), (18, -77), (42, -60), (50, -28), (46, 6), (36, 24), (20, 20), (15, -6), (4, -26), (-14, -38), (-26, -38)], renk, 50, -.04+ton, (.7, .4, .15), dikis=.7)]+[Parca(serit(P, (.4, 1.4, .4), 7), renk, 51+i, ton=ton-.4, dikis=0, a=.8) for i, P in enumerate([[(-22, -52), (8, -58), (36, -34)], [(-12, -44), (12, -46), (32, -22)], [(-20, -64), (14, -68), (42, -42)]])]+[q for i, (x, y) in enumerate([(24, -10), (25, 3), (27, 16)]) for q in (_p([(x-12, y), (x-8, y-6), (x+8, y-6), (x+13, y), (x+8, y+6), (x-8, y+6)], renk, 55+i*2, ton+.06, (1.57, .5, .2), dikis=.6), Parca(daire(x+9, y, 2.4, 4., 12), renk, 56+i*2, ton=ton-.4, dikis=0))]+[_p([(44, 22), (34, 14), (36, 32), (45, 27), (60, 34), (58, 14)], 'kara', 64, .1, n=2, sert=(0, 1, 2, 3, 4, 5), dikis=.5)]
def kabarik(renk='fildis', ton=0.):
    """yukarı toplanmış pudralı saç, inci dizisi, omza inen iki lüle"""
    O = [Parca(serit(P, (3, 8, 7, 1.5), 8), renk, 48+i, .1, .5, ton-.06*i, (.4, .4, .15), dikis=.6) for i, P in enumerate([[(34, 4), (44, 30), (36, 56), (42, 84)], [(24, 10), (30, 34), (24, 54), (28, 74)]])]
    O += [_p([(-31, -40), (-42, -62), (-38, -92), (-14, -116), (20, -116), (46, -90), (50, -52), (45, -14), (34, 12), (20, 8), (16, -12), (4, -31), (-16, -41)], renk, 50, ton, (.8, .4, .15), dikis=.7)]+[lule(q, (2, 9, 8, 1.5), renk, 51+i, ton+(.05 if i % 2 else -.08)) for i, q in enumerate([[(-30, -46), (-32, -78), (-8, -104), (22, -104)], [(-20, -44), (-14, -74), (10, -90), (36, -78)], [(-6, -38), (8, -58), (28, -62), (44, -46)], [(8, -26), (24, -36), (38, -32), (44, -14)]])]
    return O+[Parca(daire(-36+i*10.6, -64-13*math.sin(i/7*math.pi), 3.4, n=14), 'kalsedon', 60+i, .2, .5, .3, dikis=.4) for i in range(8)]
def uckose(tas='kara'):
    """üç köşeli şapka, yandan"""
    return [_p([(-34, -52), (-26, -80), (6, -88), (32, -80), (40, -52), (4, -46)], tas, 65, .05, (.8, .4, .2), dikis=.6), _p([(-66, -50), (-36, -66), (-8, -78), (24, -80), (46, -74), (68, -64), (44, -48), (8, -42), (-30, -43)], tas, 66, .20, (1.2, .4, .3), n=8, sert=(0, 5), dikis=.7), Parca(serit([(-66, -50), (-36, -66), (-8, -78), (24, -80), (46, -74), (68, -64)], (1.5, 3.4, 1.5), 8), 'altin', 67, ton=.05, dikis=.4)]
def dantel(): return [_p([(-40, 78), (-54, 100), (-30, 120), (-6, 172), (18, 120), (52, 104), (42, 78), (2, 92)], 'fildis', 97, .10, (.2, .4, .15), n=6, sert=(3,), dikis=.8)]+[Parca(serit(P, (.5, 2., .5), 6), 'boz', 98+i, ton=.1, dikis=0, a=.8) for i, P in enumerate([[(-44, 96), (-20, 116), (-6, 152)], [(44, 98), (20, 114), (-2, 152)]])]+[Parca(daire(-30+i*9, 78+9*math.sin(i/6*math.pi), 4.4, n=14), 'kalsedon', 101+i, .2, .5, .35, dikis=.4) for i in range(7)]
def tac_(tas='altin'): return [Parca(np.array([(-38, -36), (-46, -76), (-26, -58), (-14, -86), (2, -60), (18, -86), (28, -57), (48, -74), (42, -34), (4, -44)], float), tas, 60, .1, .5, .02, (.5, .4, .3), dikis=.7)]+[Parca(daire(-26+i*18, -51-2*(i % 2), 3.6), 'kizil', 62+i, dikis=.4) for i in range(4)]
def bas_(kim, boy=False, ton=0., **k):
    """yandan baş; k: goz, bak, agiz, kas"""
    q = KIM[kim]; O = yuz(boy=boy, g=ton, **{**q['y'], **k}); s = q['sakal']; b = q['bas']; c = q['sac']
    if c and c[1] in ('peruk', 'kabarik'): O += dict(peruk=peruk, kabarik=kabarik)[c[1]](c[0], c[2]+ton)
    elif c and c[1] not in ('kivir', 'topuz', 'tepe'): O += sac(c[0], c[1], c[2]+ton)
    elif c and c[1] == 'kivir': O += kivir(c[0], c[2]+ton)
    elif c and c[1] == 'tepe': O += sac(c[0], 'ense', c[2]+ton)+[_p([(-31, -38), (-30, -49), (-20, -50), (4, -42), (24, -30), (20, -18), (4, -30), (-14, -38)], c[0], 58, c[2]+ton, dikis=.5)]
    elif c: O += sac(c[0], 'kisa', c[2]+ton)+[_p([(20, -62), (44, -74), (62, -52), (54, -26), (34, -24)], c[0], 58, c[2]+ton-.05, (.6, .3, .2), dikis=.6)]
    if s: O += ([_p([(-41, 28), (-36, 23), (-27, 24), (-17, 31), (-10, 29), (-18, 35), (-29, 32), (-37, 30)], q['y'].get('kasrenk', 'agac'), 44, ton-.05, dikis=.4), _p([(-39, 47), (-33, 45), (-32, 58), (-37, 66), (-40, 57)], q['y'].get('kasrenk', 'agac'), 45, ton-.05, dikis=.4)] if s[0] == 'biyik' else sakal(s[0], s[1], s[2]+ton))
    if b: O += dict(kavuk=kavuk, kavuk2=kivirli_kavuk, migfer=migfer, takke=lambda: takke(b[1] or 'fildis'), kep=kep, kepk=lambda: kep('kizil', -.05), tac=tac_, uckose=uckose).get(b[0], lambda: basortu(b[0], b[1]+ton))()
    return O
def etek(renk, ton=0., t=0., yuru=0., gen=1., kisa=0., s=88):
    """boydan giysi: omuzdan yere. yuru: adım salınımı"""
    a = 10*math.sin(t*5.2)*yuru; b = 14*math.sin(t*5.2+.9)*yuru; g = gen; y1 = 712-kisa
    P = [(4, 66), (-34*g, 86), (-60*g, 128), (-66*g, 220), (-60*g, 330), (-74*g+a*.4, 520), (-90*g+a-10*yuru, y1-6), (-40*g+a*.6, y1+4), (20*g, y1+2), (72*g+b*.6, y1+5), (104*g+b+16*yuru, y1-4), (88*g+b*.4, 520), (72*g, 330), (80*g, 210), (68*g, 118), (36, 76)]
    O = [Parca(egri([(-52*g+a*1.6, y1-12), (-86*g+a*1.7-6, y1+18), (-92*g+a*1.7-6, y1+26), (-30*g+a*1.6, y1+26), (-24*g+a*1.4, y1-8)], n=5), 'agac', s-3, ton=-.45, dikis=.6), Parca(egri([(26*g+b*1.4, y1-12), (2*g+b*1.6, y1+18), (-6*g+b*1.6, y1+25), (56*g+b*1.5, y1+25), (58*g+b*1.4, y1-8)], n=5), 'agac', s-2, ton=-.5, dikis=.6)] if not kisa else []
    O += [_p(P, renk, s, ton, (.15, .5, .14), n=9, sert=(6, 10), dikis=.9)]
    for i, (x0, x1, w) in enumerate([(-34, -58, 5), (-6, -22, 7), (22, 24, 7), (48, 66, 6)]): O += [Parca(serit([(x0*g, 300+18*i), (x0*g*1.05+a*.2, 480), (x1*g+(a if i < 2 else b)*.8, y1-8)], (.5, w, w*.7), 8), renk, s+2+i, ton=ton-.42, dikis=0, a=.62)]
    return O
def tam(kim, t=0., yuru=0., renk=None, ton=None, ic=True, kollar=None, bas=True, gen=1., egik=0., kemer_r=None, ek=None, bk=None):
    """boydan kişi, sola bakar; ayak (0, 738), baş ortası (0, 0). kollar: [(dirsek, bilek, tut)] omuzdan; egik: başın eğimi"""
    q = KIM[kim]; r = renk or q['renk']; tn = q['ton'] if ton is None else ton; k_ = kollar if kollar is not None else [((-34, 262), (-84, 330), .3)]; O = []
    if len(k_) > 1: O += kol((-26, 128), *k_[1][:2], r, (52, 46, 32), 380, tn-.22, tut=k_[1][2], elo=1.0, ten=q['y'].get('ten', 'ten'))
    O += boyun(q['y'].get('ten', 'ten'))+etek(r, tn, t, yuru, gen)
    if ic and q['ic']: O += [_p([(-22, 82), (-34*gen, 100), (-46*gen, 200), (-44*gen, 330), (-58*gen, 540), (-72*gen+10*math.sin(t*5.2)*yuru, 706), (-34*gen+8*math.sin(t*5.2)*yuru, 708), (-26*gen, 520), (-20*gen, 330), (-18, 200), (-6, 96)], q['ic'], 95, .02, (.1, .4, .1), n=7, sert=(5, 6), dikis=.6)]
    if kemer_r: O += [Parca(serit([(-62*gen, 326), (0, 342), (74*gen, 324)], 15, 6), kemer_r, 97, dikis=.6)]
    if ek: O += ek
    if bas: O += T(bas_(kim, **(bk or {})), don(-egik, 14, 56))
    if k_: O += kol((22, 132), *k_[0][:2], r, (62, 54, 36), 400, tn+.04, tut=k_[0][2], elo=1.08, ten=q['y'].get('ten', 'ten'))
    return tek(O, f'K|{kim}|tam')
def cevir(L): return T(L, olc(-1, 1))
def koy(L, x, y, k=1., ters=False):
    """ayağı (x, y) noktasına basar; k: 1 iken 800 piksel boy"""
    M = tasi(x, y)@olc(-k if ters else k, k)@tasi(0, -738); return T(L, M)
def mini(renk, s=0, bas='sac', ten='ten', ton=0., kavuk_=False):
    """küçük kalabalık: 5-6 taş; ayak (0,0), boy ~200; sola bakar"""
    r = R(s*31+7); w = 1+.18*(r.random()-.5); h = 1+.12*(r.random()-.5); O = [_p([(-4, -152*h), (-24*w, -138*h), (-29*w, -90), (-26*w, -50), (-34*w, 0), (36*w, 0), (28*w, -56), (30*w, -110), (20*w, -146*h), (8, -154*h)], renk, s*9+1, ton, (.2, .45, .15), n=6, sert=(4, 5), dikis=.75), Parca(serit([(-6, -90), (-10, -40), (-12, -2)], (1, 4, 3), 5), renk, s*9+2, ton=ton-.4, dikis=0, a=.6)]
    y = -172*h; O += [_p([(-14, y-14), (-17, y-4), (-22, y+4), (-16, y+7), (-17, y+15), (-10, y+22), (6, y+20), (14, y+4), (12, y-14), (0, y-20)], ten, s*9+3, 0, (.3, .3, .1), n=5, dikis=.6)]
    if bas == 'sac': O += [_p([(-15, y-12), (-10, y-24), (8, y-26), (21, y-10), (20, y+14), (12, y+24), (6, y+4), (-4, y-8)], ['agac', 'kara', 'siena', 'boz'][int(r.random()*4)], s*9+4, .0, (.8, .3, .1), n=5, dikis=.6)]
    elif bas: O += [_p([(-18, y-10), (-15, y-26), (6, y-30), (22, y-18), (20, y-2), (24, y+26), (13, y+16), (8, y-6)], bas, s*9+4, -.05, (.8, .3, .1), n=5, dikis=.6)]
    return tek(O, f'M|{s}')
def kalabalik(n, x0, x1, y, k=1., s=1, taslar=('kizil', 'lapis', 'yesil', 'siena', 'porfir', 'malakit', 'mercan', 'gri'), ters=None, ton=0., t=None, bosluk=None):
    r = R(s); O = []
    for i in range(n):
        x = x0+(x1-x0)*(i+.5*r.random())/max(1, n-1); q = r.random(5); u = 0 if t is None else 3*math.sin(t*1.1+q[4]*6); tr = q[1] < .5 if ters is None else ters
        if bosluk is not None and i in bosluk: continue
        O += T(mini(taslar[int(q[0]*len(taslar))], s*50+i, ['sac', 'sac', 'kizil', 'kara', 'fildis'][int(q[2]*5)], 'ten' if q[3] < .6 else 'ten2', ton), tasi(x, y+u)@olc(-k if tr else k, k))
    return O
SIRT = [(-26, 62), (-38, 40), (-43, 22), (-52, 14), (-54, -14), (-46, -16), (-44, -46), (-24, -68), (0, -73), (24, -68), (44, -46), (46, -16), (54, -14), (52, 14), (43, 22), (38, 40), (26, 62), (34, 84), (84, 102), (128, 124), (150, 176), (160, 260), (166, 350), (158, 420), (140, 440), (136, 560), (150, 706), (-150, 706), (-136, 560), (-140, 440), (-158, 420), (-166, 350), (-160, 260), (-150, 176), (-128, 124), (-84, 102), (-34, 84)]
def sirt(renk='karanlik', ton=0., sac_='karanlik', bas=True, ten='ten'):
    """arkası dönük adam: (siluet, taşlar). baş ortası (0,0), ayak 706; açılışın ve sonun adamı"""
    S_ = egri(SIRT, n=7, sert=(26, 27)); f = lambda P, tas, y, tn, **k: _p(P, tas, y, tn+ton, **k); O = []
    te = renk if renk == 'karanlik' else ten; O += [_p([(-24, 40), (-30, 88), (0, 108), (30, 88), (24, 40)], te, 1, .20+ton if te == renk else -.12, yon=(1.57, .5, .1), dikis=.7)]
    O += [f([(-34, 84), (-84, 102), (-128, 124), (-150, 176), (-160, 260), (-166, 350), (-158, 420), (-140, 440), (-136, 560), (-150, 706), (150, 706), (136, 560), (140, 440), (158, 420), (166, 350), (160, 260), (150, 176), (128, 124), (84, 102), (34, 84), (0, 100)], renk, 2, .0, yon=(.15, .5, .2), n=8, sert=(9, 10), dikis=1.)]
    O += [Parca(serit(P, w, 8), renk, 5+i, ton=ton-.45, dikis=0, a=.75) for i, (P, w) in enumerate([([(-112, 176), (-118, 300), (-122, 436)], (.6, 5, 3)), ([(112, 176), (118, 300), (122, 436)], (.6, 5, 3)), ([(-66, 330), (-70, 520), (-82, 704)], (.6, 6, 5)), ([(-18, 300), (-20, 520), (-24, 704)], (.6, 7, 5)), ([(34, 320), (38, 520), (44, 704)], (.6, 7, 5)), ([(80, 340), (86, 520), (98, 704)], (.6, 6, 5))])]
    O += [f([(-34, 82), (0, 96), (34, 82), (44, 92), (0, 116), (-44, 92)], renk, 9, .26, yon=(1.57, .4, .1), dikis=.6)]
    if bas:
        O += [_p([(q*43, -16), (q*54, -15), (q*52, 14), (q*42, 20)], te, 10+q, .16+ton if te == renk else -.04, dikis=.5) for q in (-1, 1)]+[f([(-26, 58), (-40, 36), (-46, -8), (-44, -46), (-24, -68), (0, -73), (24, -68), (44, -46), (46, -8), (40, 36), (26, 58), (0, 50)], sac_, 12, .10, yon=(.5, .5, .25), dikis=.8)]
        O += [Parca(serit([(x*.15, -52), (x*.8, -20), (x*.72, 44)], (.4, 4.5, .8), 7), sac_, 14+i, ton=ton-.32, dikis=0, a=.7) for i, x in enumerate((-40, -22, -4, 14, 32))]
    return S_, tek(O, 'K|sirt|on')
def onden(renk=1., goz=1., bak=(0, 0), agiz=0., kas=0., govde_=True, isilti=0.):
    """Galileo önden: ak sakallı, yorgun. renk 0..1: taşlar gölgeden renge döner. baş ortası (0,0)"""
    O = []; f = lambda P, tas, y, tn=0., **k: O.append(_p(P, tas, y, tn-(1-renk)*.72, **k))
    if govde_:
        f([(-34, 84), (-84, 102), (-128, 124), (-150, 176), (-160, 260), (-166, 350), (-158, 420), (-140, 440), (-136, 560), (-150, 706), (0, 706), (0, 100)], 'kara', 2, .17, yon=(.2, .5, .22), n=8, sert=(9, 10, 11), dikis=1.); f([(34, 84), (84, 102), (128, 124), (150, 176), (160, 260), (166, 350), (158, 420), (140, 440), (136, 560), (150, 706), (0, 706), (0, 100)], 'kara', 3, .11, yon=(.1, .5, .12), n=8, sert=(9, 10, 11), dikis=1.)
        O += [Parca(serit(P, w, 8), 'kara', 4+i, ton=-.3-(1-renk)*.4, dikis=0, a=.8) for i, (P, w) in enumerate([([(-112, 176), (-118, 300), (-122, 436)], (.6, 5, 3)), ([(112, 176), (118, 300), (122, 436)], (.6, 5, 3)), ([(-60, 380), (-66, 540), (-76, 704)], (.6, 6, 5)), ([(60, 380), (66, 540), (76, 704)], (.6, 6, 5))])]
        f([(-66, 82), (-40, 104), (0, 120), (40, 104), (66, 82), (52, 66), (0, 84), (-52, 66)], 'fildis', 4, -.02, yon=(1.57, .4, .1), dikis=.7)
        for i in range(6): f(daire(0, 180+i*58, 5.5), 'altin', 5+i, -.1, dikis=.5)
    f([(-24, 34), (-30, 84), (0, 100), (30, 84), (24, 34)], 'ten2', 11, -.2)
    for s in (-1, 1): f([(s*44, -14), (s*55, -18), (s*56, 2), (s*48, 20), (s*42, 14)], 'ten', 12+s, -.10, dikis=.5)
    f([(-43, 10), (-46, -18), (-41, -46), (-22, -66), (0, -71), (22, -66), (41, -46), (46, -18), (43, 10), (34, 40), (0, 58), (-34, 40)], 'ten', 14, .0, yon=(.2, .3, .14), dikis=.8)
    f([(16, -66), (40, -48), (46, -18), (42, 12), (32, 40), (16, 44), (26, 16), (30, -10), (24, -40)], 'ten', 15, -.20, dikis=.3); f([(-30, -52), (-6, -64), (12, -56), (8, -40), (-24, -38)], 'ten', 16, .16, dikis=.2)
    for i, y in enumerate((-47, -39, -31)): O.append(Parca(serit([(-26+i*2, y+2), (0, y-1.5), (24-i*2, y+2.5)], (.3, 1.4, .3), 6), 'ten', 17+i, ton=-.42-(1-renk)*.5, dikis=0, a=.8))
    for s in (-1, 1):   # saç yanda, kaş, göz
        f([(s*40, -44), (s*54, -36), (s*62, -8), (s*58, 24), (s*46, 30), (s*47, 2), (s*42, -20)], 'kalsedon', 20+s, -.04 if s < 0 else -.18, yon=(.9, .3, .2), dikis=.6); f([(s*8, -20+2*kas), (s*20, -26-3*kas), (s*35, -20), (s*36, -15), (s*20, -20-3*kas), (s*9, -14+2*kas)], 'kalsedon', 24+s, .0, dikis=.35)
        f([(s*8, -12), (s*20, -17), (s*35, -11), (s*34, 2), (s*20, 6), (s*9, 1)], 'ten', 26+s, -.26, dikis=.2)
        if goz > .1: f([(s*10.5, -4), (s*16, -5-5*goz), (s*26, -5-5.4*goz), (s*33, -3), (s*26, -3+3.6*goz), (s*16, -3+3*goz)], 'fildis', 29+s, .02, dikis=.3); X = s*21+bak[0]*4.5; Y_ = -4.2+bak[1]*2.5; o = daire(X, Y_, 5., n=20); o[:, 1] = np.clip(o[:, 1], -4.6-4.6*goz, -3.+3.0*goz); f(o, 'agac', 32+s, -.1, dikis=.2, n=1); O += [Parca(daire(X, Y_, 2.3, n=14), 'kara', 35+s, dikis=0)]+[Parca(daire(X+dx, Y_+dy, .95+.5*isilti), 'fildis', 38+s*3+j, ton=.9, dikis=0, a=.35+.65*isilti if j else 1.) for j, (dx, dy) in enumerate([(-1.6, -1.8), (1.9, 1.2)][:2 if isilti else 1])]
        f([(s*9, -4.5), (s*17, -6-6*goz), (s*26, -6-6*goz), (s*35, -2.4), (s*26, -4-5.4*goz), (s*17, -4-5.2*goz)], 'agac', 41+s, -.35, dikis=0)
        f([(s*13, 9), (s*22, 12), (s*33, 7), (s*28, 15), (s*18, 16)], 'ten', 44+s, -.26, dikis=0, a=.75)
    f([(-5, -16), (5, -16), (7, 6), (13, 17), (9, 24), (0, 27), (-9, 24), (-13, 17), (-7, 6)], 'ten', 47, .05, yon=(.05, .42, .2), dikis=.4); f([(-4.5, -10), (0, -12), (1.5, 8), (3, 18), (-3, 20), (-6, 8)], 'ten', 48, .22, dikis=0); f([(-10, 21), (-3, 25), (3, 25), (10, 21), (6, 27.5), (-6, 27.5)], 'ten', 49, -.45, dikis=0)
    G = [(-46, 4), (-50, 34), (-46, 66), (-32, 104), (-14, 134), (2, 146), (18, 132), (34, 102), (47, 66), (50, 34), (46, 4), (36, 24), (20, 32), (0, 31), (-20, 32), (-36, 24)]; f(G, 'kalsedon', 50, -.22, yon=(.3, .4, .15), dikis=.8)
    for i, (x0, y0, x1, y1, w) in enumerate([(-41, 22, -40, 78, 11), (41, 22, 41, 78, 11), (-31, 34, -28, 104, 13), (32, 34, 30, 104, 13), (-18, 44, -15, 126, 14), (19, 44, 17, 126, 14), (0, 50, 1, 142, 15)]): f(serit([(x0, y0), ((x0+x1)/2-4*(1 if x0 < 0 else -1), (y0+y1)/2), (x1, y1)], (3, w, 1), 7), 'kalsedon', 51+i, .04 if x0 <= 0 else -.10, n=1, yon=(.8, .28, .2), dikis=.4)
    f([(-13, 38), (0, 35.5), (13, 38), (9, 42+7*agiz), (0, 44+9*agiz), (-9, 42+7*agiz)], 'tugla', 60, -.3, dikis=.3)
    for s in (-1, 1): f([(0, 28), (s*10, 27), (s*24, 33), (s*33, 46), (s*22, 43), (s*8, 38), (0, 35)], 'kalsedon', 61+s, .08 if s < 0 else -.04, yon=(1.2, .25, .2), dikis=.45)
    return tek(O, 'K|sirt|on')
def gelin_(L, a): return [p.kop(a=p.a*a) for p in L]
if __name__ == '__main__':
    import sys; L = []; n = 0
    if sys.argv[1] == 'bas':
        for kim in KIM:
            if kim == 'halk': continue
            x, y = 150+(n % 8)*232, 190+(n//8)*350; L += T(boyun(KIM[kim]['y'].get('ten', 'ten'))+T(govde(KIM[kim]['renk'], None, .72, KIM[kim]['ic'], ton=KIM[kim]['ton']), olc(1, .4, 0, 78))+bas_(kim), tasi(x, y)@olc(1.35)); n += 1
    else:
        L += koy(tam('cosimo', 1., 1.), 200, 1000, .95)+koy(tam('lorenzo', 1., 0, kollar=[((-60, 240), (-170, 250), 0), ((-90, 220), (-190, 200), 0)]), 520, 1000, 1.05)+koy(tam('papa'), 860, 1000, 1.)+kalabalik(6, 1040, 1420, 1000, 1.4, 3); s_, o = sirt(); L += T([Parca(kutu(-160, -100, 320, 810), 'porfir', 1)]+o, tasi(1560, 320)@olc(.95))+T([Parca(kutu(-150, -100, 300, 810), 'gece', 1)]+onden(isilti=1), tasi(1800, 320)@olc(.95))
    cv2.imwrite(sys.argv[2], kare(L))
