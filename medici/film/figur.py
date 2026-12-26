"""Kişiler: hepsi taş parçasından. Baş yandan (madalyon duruşu); birim: baş boyu ~120, burun sola bakar. T(..) ile yerine konur.
Yüz düzlem düzlem: her düzlem ayrı kesilmiş bir taş, gölge boya değil koyu taştır."""
from tezgah import *
def _p(P, tas, y, ton=0., yon=None, n=7, dikis=.45, a=1., sert=(), aci=None, parla=.8): return Parca(egri(P, n=n, sert=sert), tas, y, aci, .6, ton, yon, 0., a, parla, dikis=dikis)
def boyun(ten='ten', g=0.):
    k = {'ten': 'ten2', 'ten2': 'agac'}.get(ten, ten); return [_p([(4, 26), (4, 56), (-4, 80), (-16, 104), (44, 104), (38, 76), (33, 50), (32, 16)], ten, 1, -.10+g, (.2, .3), sert=(3, 4)), _p([(-8, 57), (6, 48), (18, 28), (30, 18), (30, 44), (14, 72), (2, 78)], k, 1.5, -.08+g, dikis=.3)]
def yuz(burun=1., kemer_=0., cene=0., yas=0., ten='ten', goz=1., bak=0., agiz=0., kas=0., kasrenk='agac', kulak=True, ince=0., g=0., boy=False):
    """goz 1 açık 0 kapalı; bak -1 aşağı 1 yukarı; agiz 0 kapalı 1 açık; kas + kalkık - çatık; yas 0..1; ince: çukur yanak"""
    b, k, ag = burun, kemer_, agiz; j = 5*ag
    P = [(-10, -56), (-25, -50), (-33.5, -38), (-37, -26), (-37.8, -17.5), (-34.2, -9.5), (-37.6-2.2*k, -2.5), (-41.8-1.6*b-2.4*k, 5), (-46.2-3.4*b, 14), (-45.8-2.6*b, 18+1.6*k), (-38.6, 20.8), (-37.6, 24.6), (-40.6, 28.4), (-37.4, 31.8), (-39.6, 35.4+j*.8), (-36.2, 40.2+j), (-37.8-2*cene, 47+j), (-37.4-2*cene, 54+j), (-31-cene, 60+j), (-18, 60+j*.8), (4, 49+j*.4), (15, 32), (20, 4), (18, -34), (6, -52)]
    O = boyun(ten, g) if boy else []
    O += [_p(P, ten, 2, g, (.35, .16, .12), sert=(9,), dikis=.7)]
    O += [_p([(-2, -54), (6, -52), (18, -34), (20, 4), (15, 32), (4, 49+j*.4), (-18, 60+j*.8), (-24, 58+j), (-16, 46), (-2, 34), (2, 16), (-2, -4), (4, -20)], ten, 3, -.20+g, (.2, .22, .0), dikis=.3)]                         # şakak, yanak, çene: gölge düzlemi
    O += [_p([(-15, 5), (-4, 3), (0, 14), (-6, 27), (-15, 34), (-22, 26), (-22, 13)], ten, 4, .10+g-.28*ince, dikis=.18), _p([(-33, -36), (-24, -46), (-12, -48), (-8, -36), (-16, -26), (-30, -24)], ten, 5, .12+g, dikis=.18)]                                 # elmacık ve alın: aydınlık
    O += [_p([(-34, -9), (-31.5, -3), (-32, 8), (-36, 15), (-41.5-1.4*b, 10), (-38-1.6*k, 0)], ten, 6, .14+g, dikis=.15), _p([(-46-2.6*b, 18.4+1.6*k), (-41-b, 14.6), (-35, 13), (-31, 17), (-34, 21.4), (-39, 20.6)], ten, 7, -.24+g, dikis=.25)]       # burun yanı, kanadı
    O += [_p([(-35, -10), (-30, -13.5), (-17, -11), (-11, -5), (-18, .5), (-29, 1)], ten, 8, -.22+g, dikis=.15)]                                                                                                             # göz çukuru
    if yas: O += [_p(serit([(-31, 18), (-26, 27), (-28, 40)], (.4, 1.6, .4), 6)[::3], ten, 9, -.55, n=2, dikis=0, a=yas), Parca(serit([(-28, 3), (-20, 5.6), (-13, 3)], (.3, 1.3, .3), 6), ten, 10, ton=-.5, dikis=0, a=yas)]+[Parca(serit([(-32+i, -29-i*6), (-20, -31-i*6), (-9, -28-i*6)], (.3, 1.1, .3), 6), ten, 11+i, ton=-.4, dikis=0, a=yas*.8) for i in range(2)]
    O += [_p([(-40.6, 28.2), (-37.4, 25.6), (-31, 28), (-25.6, 31.4), (-37, 32.2)], 'tugla', 12, -.18+g, dikis=.15, n=5), _p([(-36.8, 32.4+j*.5), (-39.6, 35.6+j*.8), (-34.6, 38.4+j), (-26, 32.2+j*.3)], 'tugla', 13, .02+g, dikis=.15, n=5)]
    if ag > .12: O += [_p([(-37.4, 31.8), (-26, 31.4), (-36.6, 32.6+j*.7)], 'kara', 14, n=4, dikis=0)]
    c = 4.4*goz
    if goz > .12:
        O += [_p([(-32.4, -5.4), (-27, -6.4-c*.75), (-18.5, -4.6), (-24, -3.6+c*.42), (-30.4, -3.6+c*.3)], 'fildis', 15, .05, n=6, dikis=.2)]
        q = daire(-28., -5.2-1.3*bak, 2.7, 4.); q = q[(q[:, 1] > -7.6-c*.55) & (q[:, 1] < -3.2+c*.36)]
        if len(q) > 4: O += [Parca(q, 'agac', 16, ton=-.35, dikis=0), Parca(daire(-28.6, -5.2-1.3*bak, 1.25, 1.9), 'kara', 17, dikis=0), Parca(daire(-29.3, -6.7-1.3*bak, .8), 'fildis', 18, ton=.8, dikis=0)]
    O += [Parca(serit([(-33.4, -5.2), (-27, -7-c*.75), (-20, -5.6-c*.12), (-15.6, -3.4)], (.7, 2., 1.5, .4), 7), kasrenk, 19, ton=-.45, dikis=0)]                                                                              # kirpik çizgisi
    O += [_p([(-37.4+2*min(0, kas), -16.4-2.6*max(0, kas)-3.6*min(0, kas)), (-28, -21-2.6*kas), (-17, -19-1.6*kas), (-9, -14.6), (-18, -15.6-1.4*kas), (-28, -17-2.4*kas), (-35.4+2*min(0, kas), -13-2.4*max(0, kas)-3.6*min(0, kas))], kasrenk, 20, -.1, dikis=.2, n=5)]
    if kulak: O += [_p([(5, -10), (12, -15), (18, -10), (16.6, 0), (11, 10), (6, 8), (6, -1)], ten, 21, .02+g, (.5, .3), dikis=.35), _p([(9, -9), (14, -9), (12.6, 0), (9.4, 4), (9.6, -3)], ten, 22, -.42+g, dikis=.1)]
    return O
def lule(yol, g, tas, y, ton=0.): return Parca(serit(yol, g, 7), tas, y, None, .5, ton, (1.2, .4, .25), dikis=.35)
def sakal(renk='agac', uzun=1., ton=0., biyik=True):
    """üst üste binen lüleler"""
    u = 24*uzun; G = [(9, -14), (17, -10), (18, 12), (15, 34), (4, 54), (-14, 64+u*.8), (-31, 66+u), (-40, 58+u*.6), (-40.5, 47), (-34, 41), (-27, 41.5), (-23, 35), (-14, 32), (-3, 20), (3, 4), (6, -8)]
    O = [_p(G, renk, 32, -.22+ton, (.6, .4, .12), dikis=.6)]
    for i, (x, y, dx, dy, w) in enumerate([(11, -8, 0, 34, 7), (13, 14, -8, 30, 8), (6, 24, -10, 32, 8), (-2, 30, -10, 30+u*.5, 9), (-10, 36, -8, 26+u*.75, 9), (-19, 40, -6, 22+u*.95, 9), (-28, 43, -3, 18+u*.9, 8), (-35, 44, -1, 14+u*.6, 6)]): O += [lule([(x, y), (x+dx*.3-2, y+dy*.5), (x+dx, y+dy)], (2.5, w, .8), renk, 33+i, ton+(.02 if i % 2 else -.10))]
    if biyik: O += [_p([(-40.5, 27.5), (-36, 22.6), (-28, 24), (-20, 31), (-17, 43), (-22, 40), (-29, 32.4), (-37, 30.2)], renk, 44, ton-.02, dikis=.4)]
    return O
def sac(renk='agac', bicim='kisa', ton=0.):
    if bicim == 'omuz': P = [(-33, -40), (-30, -56), (-8, -73), (22, -70), (42, -50), (48, -18), (47, 16), (52, 44), (44, 66), (24, 68), (13, 52), (14, 20), (7, -8), (-4, -28), (-18, -36), (-30, -34)]; S = [[(-14, -66), (20, -62), (38, -30), (38, 20), (42, 60)], [(-20, -58), (10, -52), (27, -24), (27, 24), (30, 62)], [(-24, -48), (0, -42), (16, -18), (18, 24), (19, 58)], [(-4, -71), (30, -60), (45, -16), (46, 20), (49, 48)]]
    elif bicim == 'ense': P = [(16, -40), (34, -34), (42, -10), (38, 18), (27, 34), (19, 24), (18, 0), (12, -18)]; S = [[(24, -36), (34, -8), (28, 26)], [(18, -34), (25, -6), (23, 22)]]
    else: P = [(-33, -40), (-29, -56), (-6, -71), (24, -65), (40, -42), (41, -8), (33, 24), (22, 34), (17, 16), (12, -12), (-2, -30), (-18, -37), (-30, -34)]; S = [[(-16, -64), (16, -60), (34, -30), (32, 14)], [(-22, -56), (6, -50), (24, -24), (24, 22)], [(-26, -46), (-4, -42), (14, -20), (17, 6)]]
    O = [_p(P, renk, 50, -.14+ton, (.7, .4, .15), dikis=.6)]
    return O+[lule(q, (2, 9, 8, 1.5), renk, 51+i, ton+(.04 if i % 2 else -.05)) for i, q in enumerate(S)]
def kavuk(bez='kalsedon', ic='kizil'):
    """Fatih'in kavuğu: dilimli kırmızı külah, çevresinde dolanan iri kıvrımlar"""
    O = []; X = np.linspace(-14, 46, 8)
    for i in range(7): x0, x1 = X[i], X[i+1]; t0, t1 = 16+(x0-16)*.5, 16+(x1-16)*.5; O += [Parca(egri([(x0, -90), (x0*.98+.2, -112), (t0, -126), (16, -131), (t1, -126), (x1*.98+.2, -112), (x1, -90)], n=6, sert=(0, 6)), ic, 70+i, None, .6, -.15*abs(i-2)/2.5+.05, (.0, .28, .1), dikis=.45)]
    O += [_p([(-44, -34), (-52, -54), (-44, -80), (-18, -100), (16, -106), (48, -96), (68, -68), (70, -34), (54, -8), (36, -2), (20, -22), (-14, -38)], bez, 79, -.28, dikis=.8, n=9)]
    K = [([(38, -4), (62, -30), (66, -66), (44, -92), (14, -100)], (5, 24, 26, 20, 4)), ([(22, -20), (44, -34), (52, -62), (34, -86), (0, -99), (-22, -94)], (4, 22, 26, 24, 16, 3)), ([(-20, -92), (-42, -74), (-49, -52), (-40, -36)], (4, 20, 19, 5)), ([(32, -14), (28, -44), (4, -70), (-26, -84), (-42, -74)], (5, 24, 27, 19, 4)), ([(26, -22), (6, -42), (-20, -58), (-46, -60)], (5, 22, 24, 6)), ([(44, -8), (20, -28), (-12, -40), (-46, -44)], (4, 15, 18, 7))]
    for i, (P, w) in enumerate(K): O += [Parca(serit(P, w, 9), bez, 80+i, .3+i, .9, .10-.05*(i % 2), (1.0, .38, .26), dikis=.7), Parca(serit([A(*p)+A(1.5, 3) for p in P[1:-1]], (.3, 1.6, .3), 7), bez, 86+i, ton=-.4, dikis=0, a=.5)]
    return O
def tuy(P, w, tas, y, ton=0., n=15, boy=26.):
    """kürk: yol boyunca balıksırtı dizilmiş ince taşlar"""
    C = egri(P, False, 12); d = np.gradient(C, axis=0); d /= np.hypot(*d.T)[:, None]; O = [Parca(serit(P, w, 12), tas, y, 1.5, .5, ton-.22, dikis=.6)]
    for i in range(n):
        k = int(i/n*(len(C)-3)); c, t = C[k], d[k]; m = A(-t[1], t[0])
        for s in (-1, 1): a = c+m*s*w*.02; b = c+m*s*w*.34+t*boy*.55; e = c+m*s*w*.56+t*boy*1.25; O += [Parca(egri([a, b+m*s*4-t*6, e, b-m*s*5+t*6], n=5, sert=(2,)), tas, y+i+s*.3, 1.5+s*.5, .5, ton+(.10 if (i+s) % 3 else -.06), dikis=.35)]
    return O
def govde(renk='kizil', kurk=None, gen=1., ic=None, motif=None, ton=0., yaka='fildis', dugme='altin'):
    """yakın plan gövde: omuzdan göğse; boyun kökü (12, 78)"""
    g = gen; O = [_p([(2, 62), (-34*g, 80), (-70*g, 104), (-94*g, 150), (-104*g, 220), (-108*g, 380), (130*g, 380), (126*g, 220), (112*g, 142), (82*g, 98), (52, 74), (34, 60)], renk, 90, ton, (.4, .5, .16), n=9, sert=(5, 6), dikis=.9)]
    O += [Parca(serit([(-62*g, 122), (-70*g, 190), (-66*g, 380)], (1, 5, 3), 9), renk, 92, ton=ton-.4, dikis=0), Parca(serit([(92*g, 120), (100*g, 190), (98*g, 380)], (1, 5, 3), 9), renk, 93, ton=ton-.45, dikis=0)]   # kol dikişi
    if motif: O += [q for i, (x, y) in enumerate([(-84, 176), (-88, 250), (-86, 322), (98, 170), (108, 244), (106, 318), (80, 122)]) for q in cinte(x*g, y, 8., motif, 100+i)]
    if ic: O += [_p([(0, 74), (-22, 110), (-32, 200), (-34, 380), (22, 380), (22, 200), (20, 110), (22, 76)], ic, 91, 0, (.0, .4), n=8, sert=(3, 4))]+([Parca(daire(-7+i*.3, 128+i*30, 3.4), dugme, 95+i, dikis=.4) for i in range(8)] if dugme else [])
    if yaka and not kurk: O += [_p([(-14, 72), (-20, 80), (6, 92), (32, 86), (42, 70), (34, 64), (10, 78)], yaka, 97, 0, dikis=.5)]
    if kurk: O += tuy([(-4, 74), (-30, 104), (-42, 190), (-46, 390)], 44, kurk, 200)+tuy([(32, 72), (40, 110), (38, 190), (38, 390)], 44, kurk, 300)
    return O
def cinte(x, y, r, tas, y0=0):
    """üç benek: Osmanlı kumaşının çintemanisi"""
    return [q for dx, dy in ((0, -1.25*r), (-1.3*r, r), (1.3*r, r)) for q in (Parca(daire(x+dx, y+dy, r), tas, y0+1, dikis=.4), Parca(daire(x+dx+.2*r, y+dy, r*.62), 'kizil', y0+2, dikis=.2, ton=-.25))]
def el(ten='ten', tut=0., ton=0.):
    """bilek (0,0), parmaklar sola (-x); tut 0 açık 1 kavramış. birim: el boyu ~52"""
    k = tut; O = [_p([(6, -11), (-10, -14), (-26, -12), (-30, 2), (-24, 13), (-8, 13), (6, 9)], ten, 1, ton, (1.2, .3, .1), dikis=.4)]
    for i, (y, L) in enumerate([(-9.5, 23), (-3.4, 27), (2.8, 26), (8.6, 20)]): a = (-.12+i*.07)*(1-k); x1, y1 = -28-L*.5*(1-.25*k), y+L*.5*(a+.9*k); x2, y2 = x1-L*.5*(1-1.55*k), y1+L*.5*(a+.75*k); O += [Parca(serit([(-20, y), (x1, y1), (x2, y2)], (8, 7.4, 5.2), 7), ten, 2+i, ton=ton-.05*(i % 2)-.03, yon=(1.2, .25, .1), dikis=.4)]
    return O+[Parca(serit([(-6, -9), (-20, -17+4*k), (-33+6*k, -17+10*k)], (9, 8, 5), 7), ten, 7, ton=ton+.05, dikis=.4)]
def kol(*a, uz=0., **k): return tek(_kol(*a, uz=uz, **k), f"E|{a[3]}{int(uz > 0)}")
def _kol(o, d, b, renk, w=(40, 40, 28), y=400, ton=0., elk=None, ten='ten', tut=0., manset=None, elo=1., bol=0., uz=0.):
    """omuz, dirsek, bilek: tek parça kıvrılan yen; bol: sarkan geniş yen ağzı"""
    o, d, b = A(*o), A(*d), A(*b); a = math.atan2(*(b-d)[::-1]); O = T(el(ten, tut, ton*.4), tasi(*b)@don(a+math.pi)@olc(elo)) if elk is None else list(elk); q = lambda v, p: o+(d-o)*v if p else d+(b-d)*v
    C = egri([o, q(.55, 1), d+(o-d)*.10+(b-d)*.10, q(.5, 0), b], False, 9); t = np.linspace(0, 1, len(C)); g = np.interp(t, [0, .3, .5, .75, 1], [w[0]*.9, w[0], w[1]*1.12, (w[1]+w[2])/2, w[2]+bol]); e = np.gradient(C, axis=0); e /= np.hypot(*e.T)[:, None]; n = np.stack([-e[:, 1], e[:, 0]], -1); a0 = math.atan2(*(-e[0])[::-1])
    bas = np.array([C[0]+w[0]*.45*A(math.cos(a0+v), math.sin(a0+v)) for v in np.linspace(math.pi/2, -math.pi/2, 9)])+uz*A(math.cos(a0), math.sin(a0)); P = np.vstack([C+n*g[:, None]/2, (C-n*g[:, None]/2)[::-1], bas[::-1] if np.hypot(*(bas[-1]-(C-n*g[:, None]/2)[0])) < np.hypot(*(bas[0]-(C-n*g[:, None]/2)[0])) else bas])
    ust = math.atan2(*(d-o)[::-1])+1.57; O += [Parca(P, renk, y, None, .8, ton, (ust if math.sin(ust) > 0 else ust+math.pi, .42, .16), dikis=.9)]; k = int(len(C)*.5); s_ = 1 if (d-o)[0]*(b-d)[1]-(d-o)[1]*(b-d)[0] > 0 else -1
    ac_ = math.acos(max(-1, min(1, float(e[max(0, k-7)]@e[min(len(e)-1, k+8)])))); h_ = min(1., .7*np.hypot(*np.diff(C[max(0, k-7):k+9], axis=0).T).sum()/(ac_+1e-3)/(g[k]/2))      # keskin dirsekte kırışıklar kesişmesin
    for i, (v, L) in enumerate([(-7, .72), (-2, .8), (3, .8), (8, .66)] if ac_ < .62 else []): c = C[k+v]; m = n[k+v]*s_*g[k+v]/2*h_; O += [Parca(serit([c+m*.95, c+m*(1-L)+e[k+v]*v*1.6, c+m*(1-L*1.35)+e[k+v]*v*3.2], (3.2*w[0]/60, 4.5*w[0]/60, .4), 6), renk, y+2+i, ton=ton-.5, dikis=0, a=.7)]   # dirsek kırışığı
    return O+([Parca(serit([b-(b-d)/np.hypot(*(b-d))*w[2]*.42, b+(b-d)/np.hypot(*(b-d))*w[2]*.06], (w[2]*1.1+bol,)*2, 3), manset, y+9, dikis=.7)] if manset else [])
def basortu(renk='kizil', ton=0.):
    """Floransalı erkeğin başlığı (cappuccio): başı saran simit, tepeden sarkan kumaş"""
    return [_p([(6, -62), (34, -66), (58, -40), (62, 0), (56, 52), (66, 104), (50, 118), (36, 96), (40, 40), (34, -4), (16, -30)], renk, 60, ton-.12, (.4, .4, .2), dikis=.7)]+[_p([(-42, -40), (-46, -58), (-34, -78), (-4, -88), (30, -82), (50, -62), (50, -40), (36, -28), (10, -38), (-18, -42)], renk, 61, ton+.04, (1.3, .5, .3), dikis=.8)]+[Parca(serit([(-40+i*17, -44+3*i*(i > 2)), (-34+i*15, -62), (-22+i*12.5, -83)], (.5, 2.6, .5), 7), 'kara', 62+i, dikis=0, a=.32) for i in range(6)]
def fatih(**k): return boyun()+govde('kizil', 'agac', 1.12, 'lapis', 'altin')+yuz(burun=.9, kemer_=.75, **k)+sakal('agac', .35, .04)+kavuk()
def mektup(w=150, h=96, muhur='kizil', ac=1.):
    """katlanmış mektup: ortası (0,0)"""
    O = [Parca(kutu(-w/2, -h/2, w, h), 'fildis', 1, .1, .7, .1, (.6, .2, .1), dikis=.8), Parca(A((-w/2, -h/2), (w/2, -h/2), (0, h*.12)), 'fildis', 2, .4, .7, .0, (1.57, .28, .1), dikis=.7)]
    mk = max(1., w/230)
    if muhur: O += [_p([(16*mk*math.cos(a)*(1+.10*math.sin(a*5)), h*.12+15*mk*math.sin(a)*(1+.08*math.cos(a*4))) for a in np.linspace(0, 6.28, 13)[:-1]], muhur, 3, .0, (.7, .5, .4), dikis=.7), Parca(daire(0, h*.12, 9*mk), muhur, 4, ton=-.2, dikis=.4)]
    return O
