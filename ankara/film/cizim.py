"""Filmin oyuncuları: fil, insan, at. Hepsi yerel birimde çizilir, D(P) ile dünyaya taşınır."""
import numpy as np
from kalem import egri, don, elips, RENK
def boru(M, w):
    """Omurga M ve yarım en w -> kapalı çokgen."""
    M = np.asarray(M, float); D = np.gradient(M, axis=0); N = np.c_[-D[:, 1], D[:, 0]]/(np.hypot(*D.T)[:, None]+1e-9); w = np.broadcast_to(w, len(M))[:, None]; a, b = M+N*w, M-N*w
    uc = M[-1]; th = np.linspace(0, np.pi, 8)[1:-1]; n, d = N[-1], D[-1]/(np.hypot(*D[-1])+1e-9); k = uc+w[-1]*(np.cos(th)[:, None]*n+np.sin(th)[:, None]*d); return np.vstack([a, k, b[::-1]])
def G(D, S): return lambda P: D(np.asarray(P, float))

# ---------- fil, önden ----------
def fil_on(L, x, y, s=1., t=0., hortum=None, kulak=0., bak=(0, 0), ac=0., tohum=0, ayna=False, govde=True):
    """(x, y) alın ortası; kafa yarı eni ~100 birim. hortum: omurga noktaları (yerel). kulak -1..1 açıklık. bak: göz bebeği. ac: ağız/borazan."""
    D = lambda P: don(P, s=s, x=x, y=y, ayna=ayna); K = lambda P, e, **k: L.cizgi(D(P), e*s, tohum=tohum, **k)
    if govde:
        gv = egri([(-176, 0), (-120, -104), (0, -142), (120, -104), (176, 0), (200, 170), (168, 300), (90, 352), (0, 366), (-90, 352), (-168, 300), (-200, 170)], True, 7)
        for sx in (-1, 1):                                                # arka ve ön bacak
            b = egri([(sx*62, 250), (sx*58, 420), (sx*66, 560), (sx*62, 640)], n=8); L.bicim(D(boru(b, np.linspace(66, 60, len(b)))), 'fil', kenar=.75, gen=34*s, kont=3.4*s, kat=[(D(egri([(sx*62-50, 380+i*52), (sx*62, 392+i*52), (sx*62+50, 378+i*52)])), .7) for i in range(4)], katg=12*s)
            for i in range(-1, 2): L.bicim(D(elips(sx*62+i*34, 648, 17, 13)), 'ak', kenar=.4, gen=8*s, kont=2.2*s)
        L.bicim(D(gv), 'fil', kenar=1.0, gen=60*s, kont=4*s, kat=[(D(egri([(-150+i*8, 80+i*70), (-90, 120+i*70), (-60, 190+i*60)])), .7) for i in range(3)]+[(D(egri([(150-i*8, 80+i*70), (90, 120+i*70), (60, 190+i*60)])), .7) for i in range(3)], katg=16*s)
    for sx in (-1, 1):                                                    # kulaklar
        a = kulak*.22; ku = np.array([(70, -72), (128, -112), (196, -84), (214, 6), (186, 92), (138, 142), (112, 96), (84, 40)], float); ku[:, 0] = 70+(ku[:, 0]-70)*(1+a); ku[:, 1] += (ku[:, 0]-70)*(-a*.5); E = egri(ku*[sx, 1], True, 8)
        L.bicim(D(E), 'fil', yog=.9, kenar=.95, gen=30*s, kont=3.6*s, kat=[(D(egri([(sx*(92+i*5), -50+i*30), (sx*(140+i*6), -62+i*42), (sx*(184-i*8), -30+i*46)])), .8) for i in range(4)], katg=13*s)
        for i in range(4): K(egri([(sx*(96+i*6), -46+i*34), (sx*(142+i*6), -56+i*44), (sx*(178-i*10), -22+i*46)]), 2.2, guc=.55)
    bas = egri([(0, -96), (44, -122), (88, -100), (112, -40), (104, 26), (78, 84), (56, 122), (0, 134), (-56, 122), (-78, 84), (-104, 26), (-112, -40), (-88, -100), (-44, -122)], True, 7)
    L.bicim(D(bas), 'fil', yog=.75, kenar=.85, gen=44*s, kont=3.8*s, kat=[(D(egri([(sx*84, -58), (sx*52, -40), (sx*40, 6), (sx*52, 60)])), .8) for sx in (-1, 1)]+[(D(egri([(0, -92), (3, -50), (0, -14)])), .5)], katg=20*s)
    for i in range(5): w = 40-i*3.; yy = -58+i*15; K(egri([(-w, yy+4), (-w*.4, yy-3), (0, yy+2), (w*.4, yy-3), (w, yy+4)]), 2., guc=.5, uc=(.1, .1))
    for sx in (-1, 1):                                                    # göz: badem ak, bebek, kat kat kapak
        gx, gy = sx*62, 6
        L.bicim(D(egri([(gx-21, gy+2), (gx, gy-12), (gx+21, gy+2), (gx, gy+11)], True, 8)), 'ak', kenar=.25, gen=7*s, kont=3*s); L.bicim(D(elips(gx+bak[0]*7, gy+bak[1]*4, 8.4, 9)), 'koyu', yog=2.2, kenar=.6, gen=5*s, kont=0); L.bicim(D(elips(gx+bak[0]*7-2.6, gy+bak[1]*4-3, 2.2, 2.2)), 'ak', kenar=0, kont=0)
        for i in range(3): K(egri([(gx-27-i*4, gy+2-i*5), (gx, gy-16-i*8), (gx+27+i*4, gy+2-i*5)]), 3.4-i*.7, guc=.9-i*.2, uc=(.1, .1))
        for i in range(3): K(egri([(gx-20+i*3, gy+13+i*7), (gx, gy+17+i*7), (gx+20-i*3, gy+12+i*7)]), 2, guc=.6, uc=(.1, .1))
    for sx in (-1, 1):                                                    # diş ve altın bilezik
        d = egri([(sx*50, 92), (sx*66, 150), (sx*98, 200), (sx*146, 214), (sx*176, 190)], n=8); w = np.interp(np.linspace(0, 1, len(d)), [0, .6, 1], [16, 13, 2]); L.bicim(D(boru(d, w)), 'ak', kenar=.4, gen=11*s, kont=3.2*s)
        for u in (10, 16): p, q = d[u], d[u+1]-d[u]; n = np.array([-q[1], q[0]])/np.hypot(*q); L.yaldiz(D(boru(np.array([p-n*15, p, p+n*15]), 5)))
    h = np.asarray(hortum if hortum is not None else [(0, 40), (0, 130), (-8, 230), (6, 330), (34, 400), (78, 404)], float); m = egri(h, n=10); u = np.linspace(0, 1, len(m)); w = np.interp(u, [0, .12, .4, .85, 1], [44, 45, 34, 23, 25+6*ac])
    dn = np.gradient(m, axis=0); nn = np.c_[-dn[:, 1], dn[:, 0]]/(np.hypot(*dn.T)[:, None]+1e-9); kat = []
    l = np.r_[0, np.cumsum(np.hypot(*np.diff(m, axis=0).T))]
    for q in np.arange(60, l[-1]-8, 21): j = int(np.searchsorted(l, q)); j = min(j, len(m)-1); d_ = dn[j]/np.hypot(*dn[j]); kat.append((np.array([m[j]+nn[j]*w[j]*.98, m[j]+nn[j]*w[j]*.5+d_*7, m[j]+d_*9, m[j]-nn[j]*w[j]*.5+d_*7, m[j]-nn[j]*w[j]*.98]), .8))
    P = boru(m, w); L.bicim(D(P), 'fil', eri=(D([m[3]])[0], 34*s, 78*s), yog=.8, kenar=1.0, gen=24*s, kont=0, kat=[(D(egri(a, n=4)), g) for a, g in kat], katg=9*s, katk=.6); n_ = len(m); K(P[9:n_+6+n_-9], 3.8, uc=(.02, .02))
    for i, (a, g) in enumerate(kat): K(egri(a, n=5), 2.3, guc=min(.6, .12*i), uc=(.3, .1))
    e, dd = m[-1], dn[-1]/np.hypot(*dn[-1]); a = np.arctan2(dd[1], dd[0]); L.bicim(D(elips(*(e+dd*w[-1]*.55), 9+4*ac, 19+5*ac, a)), 'koyu', yog=1.6, kenar=.6, gen=6*s, kont=2.6*s)

# ---------- insan, dörtte üç, sağa bakar ----------
def bas(L, D, s, tip='kavuk', ten='ten', agiz=0., goz=(.5, 0), kas=0., sakal=1., renk='ak', sakal_renk=None, yas=.5, kulah='kizil'):
    """Baş yerel: çene ucu ~(6, 56), ortası (0,0). agiz 0..1 açık; kas -1 çatık .. 1 kalkık; goz bebeğin yeri; yas kırışık."""
    K = lambda P, e, **k: L.cizgi(D(P), e*s, **k); B = lambda P, r, **k: L.bicim(D(P), r, gen=k.pop('gen', 8)*s, kont=k.pop('kont', 2.6)*s, **k); ag = agiz; up = max(kas, 0); cat = max(-kas, 0)
    yuz = egri([(-38, -30), (-6, -46), (28, -36), (39, -20), (39, -4), (42, 12), (38, 30+ag*8), (28, 48+ag*18), (6, 58+ag*20), (-22, 44+ag*8), (-42, 10)], True, 8)
    B(yuz, ten, kenar=.62, gen=24, kont=3, kat=[(D(egri([(-6, 2), (6, 20), (-2, 40)])), .7), (D(egri([(30, 6), (36, 18), (30, 30)])), .5), (D(egri([(-34, -26), (0, -36), (34, -28)])), .6)], katg=11*s, katk=.4)
    B(egri([(-36, -8), (-47, -15), (-53, 0), (-46, 18), (-35, 14)], True, 6), ten, kenar=.6); K(egri([(-46, -7), (-42, 1), (-45, 10)]), 1.9, guc=.8)
    if sakal:
        sr = sakal_renk if sakal_renk is not None else RENK['koyu']*1.7; u = 46*sakal; sk = [(-40, 2), (-42, 30), (-30, 58+u*.35), (-12, 66+u*.8), (8, 64+u*1.05+ag*18), (26, 58+u*.6+ag*18), (39, 38+ag*16), (39, 24+ag*8), (30, 33+ag*18), (14, 36+ag*18), (0, 28+ag*6), (-16, 20), (-26, 6)]; B(egri(sk, True, 7), sr, yog=.8, kenar=.75, gen=14, kont=0)
        r = np.random.default_rng(4)
        for i in range(26):                                               # tel tel, uçlar dışarı taşar
            q = i/25; x0, y0 = -38+q*74, 8+30*np.sin(q*2.6)+ag*14*q; x1 = -44+q*76; y1 = 40+u*(.45+.75*np.sin(q*2.9))+26*np.sin(q*3)+ag*18*q; K(egri([(x0, y0), ((x0+x1)/2-3+r.normal()*2, (y0+y1)/2), (x1+r.normal()*3+3, y1+r.normal()*5)]), 1.9, guc=.85, uc=(.5, .02), tohum=i)
    if ag > .06: B(egri([(8, 24+ag*3), (20, 21), (33, 23+ag*2), (34, 28+ag*13), (22, 30+ag*24), (9, 28+ag*14)], True, 7), 'koyu', yog=2.4, kenar=.7, gen=5, kont=2.4); ag > .3 and B(elips(21, 27+ag*20, 8, 1+ag*4, .1), 'kizil', yog=.55, kenar=.35, gen=4, kont=0)
    else: K(egri([(8, 27), (21, 28), (33, 25)]), 3, uc=(.2, .2))
    if sakal:                                                             # bıyık: iki yandan sarkan kalın fırça
        B(egri([(33, 14), (22, 13), (8, 19), (-6, 30+ag*3), (-14, 42+ag*4), (-2, 35+ag*2), (12, 26), (26, 21), (34, 19)], True, 7), sr, yog=1.2, kenar=.5, gen=5, kont=0); B(egri([(33, 14), (40, 17), (45, 30+ag*3), (44, 38+ag*4), (39, 28), (33, 20)], True, 6), sr, yog=1.2, kenar=.5, gen=5, kont=0)
    for gx, gw, gy in ((8, 13, -8), (33, 8.5, -9)):
        h = (4.6+4.2*up)*(1-.25*cat); B(egri([(gx-gw, gy+2), (gx-gw*.3, gy-h*1.25), (gx+gw*.5, gy-h), (gx+gw, gy+1), (gx, gy+h*.95)], True, 8), 'ak', kenar=.3, gen=5, kont=0); r = 4.9-.8*up; B(elips(gx+goz[0]*gw*.45, gy-.6+goz[1]*3, r*(.78 if gw < 10 else 1), min(r, h*1.15)), 'koyu', yog=3.2, kenar=.3, gen=3, kont=0)
        K(egri([(gx-gw-5, gy+4), (gx-gw*.3, gy-h*1.3-1), (gx+gw*.5, gy-h-1), (gx+gw+2, gy+2)]), 4.4, uc=(.15, .25)); K(egri([(gx-gw, gy+3), (gx, gy+h+1.5), (gx+gw*.9, gy+3)]), 1.7, guc=.7); K(egri([(gx-gw-3, gy-3), (gx-gw*.2, gy-h-7-2*up), (gx+gw, gy-h-3)]), 1.8, guc=.6)
        for i in range(int(1+2*yas)): K(egri([(gx-gw*.7, gy+h+5+i*4), (gx+gw*.1, gy+h+8+i*4), (gx+gw*.8, gy+h+4+i*4)]), 1.5, guc=.5, uc=(.1, .1))
    d = kas*8; B(egri([(-14, -17-d*.5), (-2, -28-d*1.1), (14, -27-d+cat*3), (24, -18-d*.4+cat*5), (14, -21-d+cat*3), (0, -22-d*1.1)], True, 6), RENK['koyu']*1.7, kenar=.5, gen=4, kont=0); B(egri([(29, -18-d*.4+cat*5), (37, -26-d*.9), (45, -20-d*.6), (37, -21-d*.9)], True, 6), RENK['koyu']*1.7, kenar=.5, gen=4, kont=0)
    for i in range(int(round(3*max(up, cat*.7, yas*.7)))): K(egri([(-10+i*3, -34-i*4-d*.5), (10, -38-i*4-d*.7), (32-i*2, -33-i*4-d*.5)]), 1.6, guc=.55, uc=(.1, .1))
    if cat > .2: K([(25, -22), (24, -12)], 2.2); K([(29, -21), (29, -13)], 1.8)
    B(egri([(23, -14), (29, -12), (37, 0), (46, 10), (43, 18), (33, 19), (22, 16), (19, 8)], True, 7), ten, kenar=.5, gen=9, kont=0, eri=(D([(24, -10)])[0], 6*s, 20*s)); K(egri([(29, -14), (35, -2), (47, 10), (44, 18), (35, 20)]), 3.1, uc=(.15, .3)); K(egri([(23, 7), (18, 13), (23, 19), (28, 16)]), 2.5, uc=(.1, .2)); K(egri([(16, 8), (8, 18), (4, 28)]), 2.1, guc=.7, uc=(.1, .1))
    if tip == 'kavuk':
        kp = egri([(-24, -62), (-20, -102), (-4, -120), (14, -106), (22, -64)], True, 7); B(kp, 'sari' if kulah == 'altin' else kulah, yog=.75, kenar=.7, gen=13, kont=2.8, kat=[(D(egri([(-10, -112), (-6, -90), (-8, -66)])), .6), (D(egri([(6, -108), (8, -90), (10, -66)])), .6)], katg=7*s)
        if kulah == 'altin': L.yaldiz(D(kp), .9); L.cevre(D(kp), 2.8*s); [K(egri([(-14+i*11, -110+4*abs(i-1)), (-12+i*11, -90), (-14+i*11, -66)]), 2, guc=.8) for i in range(3)]
        sr_ = egri([(-58, -30), (-68, -58), (-50, -86), (-8, -98), (36, -88), (58, -62), (52, -36), (30, -29), (-6, -31), (-38, -22)], True, 8); k_ = [egri(q) for q in ([(-60, -34), (-30, -48), (12, -52), (54, -40)], [(-66, -50), (-34, -66), (8, -70), (58, -58)], [(-60, -72), (-28, -84), (8, -86), (46, -80)], [(-34, -24), (-10, -46), (0, -72), (-10, -97)])]
        B(sr_, 'ak', kenar=.6, gen=20, kont=3.4, kat=[(D(q+[0, 4]), .8) for q in k_], katg=9*s, katk=.4); [K(q, 2.6, guc=.85, uc=(.15, .1), tohum=i) for i, q in enumerate(k_)]
    if tip == 'kulah':                                                    # kürklü keçe külah
        B(egri([(-44, -30), (-40, -66), (-22, -104), (-34, -126), (-2, -120), (32, -74), (42, -30), (0, -40)], True, 7), renk, kenar=.75, gen=18, kont=3, kat=[(D(egri([(-34, -62), (0, -72), (32, -60)])), .6), (D(egri([(-24, -92), (0, -94), (18, -86)])), .7)], katg=9*s); kr = egri([(-52, -24), (-52, -44), (-24, -54), (10, -54), (44, -44), (50, -26), (20, -34), (-16, -34)], True, 7); B(kr, 'boz', yog=1.2, kenar=.6, gen=9, kont=0)
        for i in range(30): q = i/29; x = -52+q*102; y = -36-14*np.sin(q*3.1); K([(x, y), (x+5*np.cos(i*2.4), y+(-9 if i % 2 else 9))], 2, guc=.7, uc=(.6, .05))
def kol(L, D, s, omuz, dirsek, el, renk, yog=.85, en=(27, 25, 21), ten='ten', arka=False, parmak=0., kat=1):
    """Bol yenli kol; el yumruk ya da açık (parmak 0..1)."""
    K = lambda P, e, **k: L.cizgi(D(P), e*s, **k); o_, q_, e_ = (np.array(v, float) for v in (omuz, dirsek, el)); v_ = np.linspace(0, 1, 25)[:, None]; c_ = q_+(q_-(o_+e_)/2)*.55; m = o_*(1-v_)**2+2*c_*v_*(1-v_)+e_*v_**2; u = np.linspace(0, 1, len(m)); w = np.interp(u, [0, .16, .5, 1], (en[0]*.35, en[0], en[1], en[2])); d = m[-1]-m[-4]; d = d/np.hypot(*d); n = np.array([-d[1], d[0]]); e = m[-1]
    H = e+d*20
    if parmak > .15:
        for i, a in enumerate(np.linspace(-.62, .55, 4)): a *= parmak; v = d*np.cos(a)+n*np.sin(a); p = boru(np.array([H+v*3, H+v*(17+3*(i in (1, 2))), H+v*(29+4*(i in (1, 2)))]), [5.4, 4.8, 3.6]); L.bicim(D(p), ten, kenar=.35, gen=5*s, kont=2.1*s)
        v = d*.35-n*.94; L.bicim(D(boru(np.array([H+v*3, H+v*14, H+v*21+d*4]), [5.8, 5, 4])), ten, kenar=.35, gen=5*s, kont=2.1*s)
    L.bicim(D(elips(*H, 16, 13.5, np.arctan2(d[1], d[0]))), ten, kenar=.4, gen=8*s, kont=2.4*s)
    if parmak <= .15:
        for i in range(3): q = H+d*(7)+n*(-7+i*7); K(np.array([q-d*5, q+d*5]), 2, guc=.8)
    P = boru(m, w); P = P[:]; k = []
    for q in (.22, .40, .52, .64, .82): j = int(q*(len(m)-1)); g = np.gradient(m, axis=0)[j]; g /= np.hypot(*g); nn = np.array([-g[1], g[0]]); k.append((egri([m[j]+nn*w[j]*.95-g*5, m[j]+g*8, m[j]-nn*w[j]*.95-g*3]), .8*kat))
    L.bicim(D(P), renk, yog=yog, kenar=.6, gen=15*s, kont=3.4*s, kat=[(D(a), g) for a, g in k], katg=11*s, eri=None if arka else (D([m[0]])[0], 12*s, 40*s))
    for a, g in k[1:4]: K(a[2:-4], 2.2, guc=.75)
    j = e; L.bicim(D(egri([e-n*(w[-1]+3)-d*5, e-n*(w[-1]+2)+d*7, e+d*10, e+n*(w[-1]+2)+d*7, e+n*(w[-1]+3)-d*5, e-d*2], True, 5)), 'ak', kenar=.4, gen=7*s, kont=2.6*s)
def kaftan(L, D, s, renk='kir', yog=.85, omuz=64, etek=112, boy=250, kusak='altin', salla=0., yan=0., yuru=0.):
    """Gövde: boyun (0,0), etek ucu boy aşağıda. salla etek ucunu yana atar, yuru adımla dalgalandırır."""
    K = lambda P, e, **k: L.cizgi(D(P), e*s, **k); q = salla; b = boy; bel = b*.45; N = 7; al = []
    for i in range(N*2+1): u = i/(N*2); x = etek*(1-2*u)*(1+.04*np.sin(i*2.1)); al.append((x+q+6*np.sin(yuru+i*1.7), b+(9 if i % 2 else -5)+5*np.sin(yuru*1.0+i*2.3)-16*abs(1-2*u)**3))
    sol = egri([(-etek+q, b-20), (-etek*.80+q*.55, b*.74), (-omuz*.92+q*.15, bel+6), (-omuz*1.12, bel-34), (-omuz*1.06, 34), (-omuz*.62, 6), (-20, -14)], n=7); sag = egri([(20, -14), (omuz*.66, 4), (omuz*1.04, 32), (omuz*1.10, bel-34), (omuz*.94+q*.15, bel+4), (etek*.80+q*.55, b*.74), (etek+q, b-20)], n=7); P = np.vstack([sol, sag, egri(al, n=5)])
    kt = []; ln = []
    for i, x0 in enumerate(np.linspace(-.86, .86, 8)):                    # etek kıvrımları: kemerden dalganın çukuruna
        u = x0*omuz*.86; a = egri([(u+q*.1, bel+14), (u*1.12+q*.35+4*np.sin(i*2), b*.66), (u*1.42+q*.75, b*.85), (x0*etek*.98+q, b-6)]); ln.append((a, 2.2+1.6*(i % 3 == 1))); kt.append((D(a+[7, 0]), .95 if i % 2 else .55))
    for sx in (-1, 1):                                                    # göğüs: omuzdan kuşağa çapraz, uçları kancalı
        for i in range(4): a = egri([(sx*(omuz*.94-i*13), 18+i*7), (sx*(omuz*.70-i*12), 48+i*9), (sx*(omuz*.30-i*9), bel*.78+i*3), (sx*(6-i*5), bel-4)]); ln.append((a, 2.6-.3*i)); kt.append((D(a+[sx*-4, 5]), .8-.12*i))
    L.bicim(D(P), renk, yog=yog, kenar=.85, gen=34*s, kont=4.*s, kat=kt, katg=17*s, katk=.62)
    for i, (a, e) in enumerate(ln): K(a, e, guc=.88, uc=(.05, .35 if i < 8 else .1), tohum=i)
    K(egri([(20, -12), (10, 26), (2, bel*.66), (-14, bel)]), 4.2, guc=.92, uc=(.4, .3)); K(egri([(-20, -12), (-8, 10), (10, 28)]), 3.4, uc=(.4, .2)); K(egri([(-6+q*.1, bel+16), (0+q*.4, b*.7), (6+q, b)]), 3.6, uc=(.2, .4))
    if kusak:
        g = omuz*.98; ks = egri([(-g+q*.12, bel-12), (-g*.4, bel+1), (g*.4, bel+1), (g+q*.12, bel-13), (g+q*.15, bel+10), (g*.4, bel+25), (-g*.4, bel+25), (-g+q*.15, bel+11)], True, 7)
        if kusak == 'altin': L.bicim(D(ks), 'sari', kont=0); L.yaldiz(D(ks)); L.cevre(D(ks), 3.4*s); [K(egri([(-g+5, bel-4+i*9), (0, bel+8+i*9), (g-5, bel-5+i*9)]), 2, guc=.8) for i in range(2)]
        else: L.bicim(D(ks), kusak, kenar=.7, gen=9*s, kont=3*s); [K(egri([(-g+5, bel-4+i*9), (0, bel+8+i*9), (g-5, bel-5+i*9)]), 2, guc=.8) for i in range(2)]
def ayak(L, D, s, x, y, yon=1): L.bicim(D(egri([(x-20*yon, y-16), (x-22*yon, y+6), (x+10*yon, y+10), (x+40*yon, y+7), (x+48*yon, y-10), (x+26*yon, y-10), (x+8*yon, y-22)], True, 6)), 'odun', yog=1.2, kenar=.7, gen=9*s, kont=2.8*s)

def bacak(P0, faz, boy, yon=1, kalk=.30, adim=.42):
    """İki kemikli bacak: gövdedeki kök P0, adım fazı -> (kök, diz, bilek, tırnak)."""
    a = np.sin(faz); up = max(0., np.cos(faz)); x = P0[0]+a*adim*boy; y = P0[1]+boy*(1-kalk*up**1.5); k = np.array([x, y]); o = np.array(P0, float); d = k-o; L = np.hypot(*d); u, v = boy*.54, boy*.52; L = min(L, (u+v)*.999); c = (u*u+L*L-v*v)/(2*u*L); q = np.arctan2(d[1], d[0])-yon*np.arccos(np.clip(c, -1, 1)); return o, o+u*np.array([np.cos(q), np.sin(q)]), o+d/np.hypot(*d)*L
def at(L, x, y, s=1., faz=0., ayna=False, renk='boz', bas_a=0., yele=0., hiz=1., sahlan=0., agiz=0., tohum=0, eyer=True, D0=None, on_kalk=None):
    """At, yandan, sağa bakar; (x, y) sırtın altı. faz dörtnala evresi, sahlan 0..1 şaha kalkış, bas_a boyun açısı."""
    dik = -sahlan*.75+.05*np.sin(faz+1)*hiz; D = lambda P: don(don(P, o=(-90, 40), a=dik)+[-90, 40], s=s, x=x, y=y, ayna=ayna); K = lambda P, e, **k: L.cizgi(D(P), e*s, tohum=tohum, **k); B = lambda P, r, **k: L.bicim(D(P), r, gen=k.pop('gen', 14)*s, kont=k.pop('kont', 3.4)*s, **k)
    def bac(P0, f, boy, yon, uz, w=(27, 14, 9.5)):
        a, b, c = bacak(P0, f, boy, yon, .34*hiz+.02, .5*hiz) if not (sahlan > .05 and P0[0] > 0) else (np.array(P0, float), np.array(P0)+boy*.55*np.array([np.cos(.1+.25*np.sin(f)), np.sin(.25)]), np.array(P0)+boy*.55*np.array([np.cos(.1), np.sin(.25)])+boy*.42*np.array([-.25, .95]))
        m = egri([a, b, c], n=9); u = np.linspace(0, 1, len(m)); B(boru(m, np.interp(u, [0, .10, .35, .55, .8, 1], [w[0]*.4, w[0], w[1]*1.15, w[1], w[2], w[2]*1.25])), renk, yog=1.25 if uz else .95, kenar=.8, eri=(D([a])[0], 14*s, 58*s)); d = (c-b)/np.hypot(*(c-b)); n = np.array([-d[1], d[0]])*-1
        B(egri([c-n*10, c+n*11, c+n*19+d*20, c-n*10+d*20], True, 5), 'koyu', yog=1.8, kenar=.5, gen=6)
    bac((74, 14), faz+2.4, 170, -1, True); bac((-96, 10), faz+4.4, 172, 1, True)
    for i in range(16):                                                   # kuyruk: rüzgârda teller
        q = i/15; w0 = np.sin(faz*1.0+q*2)*10; K(egri([(-140, -24+q*10), (-184-10*hiz, -20+q*26+w0*.4), (-216-26*hiz+q*20, 24+q*56-20*hiz+w0), (-232-40*hiz+q*44, 74+q*52-46*hiz+w0*1.6)]), 5-2*q, guc=.9, uc=(.8, .02))
    gv = egri([(-150, -14), (-132, -52), (-70, -62), (0, -46), (64, -60), (112, -44), (128, 6), (104, 48), (40, 56), (-30, 60), (-84, 50), (-138, 34)], True, 8); B(gv, renk, yog=.95, kenar=.95, gen=30, kont=4, kat=[(D(egri([(-126, -34), (-88, -14), (-84, 34)])), .8), (D(egri([(66, -46), (84, -8), (72, 40)])), .8)]+[(D(egri([(-40+i*24, 14), (-34+i*24, 32), (-44+i*24, 50)])), .35) for i in range(4)], katg=17*s)
    for i in range(3): K(egri([(-128+i*9, -20+i*6), (-94+i*4, -6+i*4), (-88+i*3, 30-i*4)]), 2.4, guc=.6, uc=(.1, .1)); K(egri([(72+i*7, -40+i*8), (88+i*5, -8+i*4), (80+i*5, 30-i*4)]), 2.4, guc=.6, uc=(.1, .1))
    bac((86, 12), faz, 174, -1, False, (31, 15, 10)); bac((-106, 4), faz+3.4, 176, 1, False, (37, 17, 10))
    A = lambda P: don(P, o=(84, -10), a=bas_a)+[84, -10]                  # boyun ve baş
    ks = [A(egri([(142-i*8, -164+i*17), (128-i*9, -176+i*19), (96-i*8-30*yele, -170+i*21+8*np.sin(faz+i)), (84-i*6-44*yele, -146+i*22+12*np.sin(faz+i))])) for i in range(8)]
    by = A(egri([(62, -54), (86, -112), (122, -160), (146, -172), (166, -150), (156, -110), (134, -62), (130, 6), (100, 34), (66, 10)], True, 8)); B(by, renk, yog=.95, kenar=.9, gen=22, kont=3.8, kat=[(D(A(egri([(146, -140), (118, -92), (104, -30)]))), .8), (D(A(egri([(154, -128), (134, -84), (118, -30)]))), .5)], katg=13*s, eri=(D(A([(76, 6)]))[0], 30*s, 74*s))
    ce = egri([(132, -170), (152, -186), (172, -178), (196, -148), (218, -122), (222, -106), (208, -96+agiz*4), (190, -104), (168, -122), (146, -130)], True, 7); al = egri([(168, -124), (190, -106), (206, -96+agiz*12), (202, -86+agiz*16), (184, -92+agiz*8), (160, -108)], True, 7); B(A(al), renk, yog=1.1, kenar=.7); B(A(ce), renk, yog=.9, kenar=.7, kat=[(D(A(egri([(164, -168), (184, -140), (204, -116)]))), .5)], katg=8*s)
    for dx in (0, 10): B(A(egri([(142+dx, -176), (138+dx, -204), (150+dx, -196), (156+dx, -178)], True, 5)), renk, yog=1.1, kenar=.6, gen=6, kont=2.8)
    B(A(elips(172, -158, 7.5, 6)), 'ak', kenar=.3, gen=4, kont=2.6); B(A(elips(174, -157, 4, 4.4)), 'koyu', yog=3, kenar=.3, gen=3, kont=0); K(A(egri([(160, -160), (170, -169), (182, -160)])), 3.4); K(A(elips(212, -112, 3.6, 5, .5)), 2.6); K(A(egri([(222, -106), (206, -100), (192, -106)])), 2.2)
    for i, q in enumerate(ks): K(q, 7.5, guc=.92, uc=(.7, .03)); K(q+[5, 6], 4.5, guc=.9, uc=(.6, .03))
    K(A(egri([(150, -128), (166, -150), (160, -178)])), 3.6, guc=.9); K(A(egri([(202, -98), (206, -118), (196, -146)])), 3.4, guc=.9)
    if eyer: B(egri([(-52, -58), (-40, -76), (-20, -62), (10, -60), (24, -80), (34, -56), (30, 10), (-8, 18), (-46, 8)], True, 7), 'odun', yog=1.1, kenar=.8, gen=12, kat=[(D(egri([(-34, -44), (-6, -34), (22, -44)])), .7)], katg=8*s)
    return D, A
def binici(L, D, s, renk='kir', yog=.85, tip='kavuk', kulah='altin', kusak='altin', el=None, parmak=0., agiz=0., kas=0., goz=(.5, 0), sakal=1., egik=0., mizrak=None, basr='ak', tohum=0.):
    """Eyerde oturan adam; D atın yerelinden dünyaya."""
    k = .78; E = lambda P: D(don(P, s=k, x=-12, y=-176, a=.06+egik)); u = s*k; B = lambda P, r, **o: L.bicim(D(P), r, gen=o.pop('gen', 14)*s, kont=o.pop('kont', 3.2)*s, **o)
    ky = egri([(-40, -80), (0, -92), (44, -74), (56, -34), (38, 12), (22, 44), (-16, 48), (-22, 8), (-44, -34)], True, 7); kaftan(L, E, u, renk, yog, omuz=66, etek=98, boy=214, kusak=kusak, yuru=tohum)
    B(ky, renk, yog=yog, kenar=.85, kat=[(D(egri([(-34+i*17, -72), (-26+i*17, -20), (-22+i*12, 34)])), .8) for i in range(4)], katg=10*s, eri=(D([(-10, -88)])[0], 30*s, 74*s)); [L.cizgi(D(egri([(-34+i*17, -56), (-27+i*17, -10), (-22+i*12, 36)])), 2.4*s, guc=.8, uc=(.1, .3)) for i in range(4)]
    B(egri([(-20, 36), (14, 34), (22, 62), (46, 70), (46, 80), (4, 82), (-14, 66)], True, 6), 'odun', yog=1.3, kenar=.7, gen=8)
    el = el or (112, 86)
    if mizrak: L.cizgi(E([(el[0]-150*mizrak[0], el[1]-150*mizrak[1]), (el[0]+300*mizrak[0], el[1]+300*mizrak[1])]), 8*u, uc=(.8, .2), oyna=.1)
    kol(L, E, u, (46, 32), (92, 84) if el[1] > 40 else (96, 60), el, renk, yog, en=(28, 30, 23), parmak=parmak)
    bas(L, lambda P: E(don(P, s=.92, x=6, y=-48, a=-egik*.6)), u*.92, tip=tip, kulah=kulah, agiz=agiz, kas=kas, goz=goz, sakal=sakal, renk=basr); return E
def fil_yan(L, x, y, s=1., faz=0., ayna=False, hortum=None, kulak=0., tohum=0, hiz=1., goz=(0, 0), yuk=None):
    """Fil, yandan, sağa bakar; (x, y) gövde ortası, yer y+250*s."""
    D = lambda P: don(P, s=s, x=x, y=y+4*s*np.sin(faz*2), ayna=ayna); K = lambda P, e, **k: L.cizgi(D(P), e*s, tohum=tohum, **k); B = lambda P, r, **k: L.bicim(D(P), r, gen=k.pop('gen', 26)*s, kont=k.pop('kont', 3.8)*s, **k)
    def bc(X, f, uz):
        a = np.sin(f)*46*hiz; up = max(0, np.cos(f))*20*hiz; m = egri([(X, 8), (X+a*.35+up*.3, 130), (X+a, 236-up)], n=8); B(boru(m, np.interp(np.linspace(0, 1, len(m)), [0, .14, 1], [30, 60, 45])), 'fil', yog=1.25 if uz else 1., kenar=.95, kat=[(D(egri([(X-44+a*.5, 120+i*26), (X+a*.5, 130+i*26), (X+44+a*.5, 118+i*26)])), .6) for i in range(4)], katg=9*s, eri=(D([(X, 8)])[0], 40*s, 118*s))
        for i in range(-1, 2): B(elips(X+a+8+i*26, 262-up, 13, 11), 'ak', kenar=.5, gen=7, kont=2.2)
    bc(118, faz+2.6, True); bc(-128, faz+4.1, True); K(egri([(-196, -40), (-222, 20), (-218, 88), (-232, 118)]), 9, uc=(.8, .4)); [K(egri([(-230, 112), (-236+i*7, 134), (-240+i*9, 156)]), 4, uc=(.7, .05)) for i in range(4)]
    B(egri([(-196, -30), (-170, -110), (-90, -164), (20, -160), (110, -130), (170, -100), (186, 0), (150, 90), (60, 128), (-60, 132), (-160, 96), (-200, 40)], True, 8), 'fil', kenar=1.1, gen=54, kont=4.2, kat=[(D(egri([(-160+i*30, -90+i*8), (-120+i*34, -10+i*8), (-130+i*36, 84)])), .6) for i in range(6)], katg=18*s)
    for i in range(5): K(egri([(-150+i*44, -60+i*4), (-124+i*46, 0), (-134+i*46, 70)]), 2.2, guc=.4, uc=(.1, .1))
    bc(132, faz, False); bc(-104, faz+3.3, False)
    H = lambda P: np.asarray(P, float)+[196, -70]; ds = egri([(44, 44), (84, 96), (140, 104), (178, 74)], n=8)
    hr = np.asarray(hortum if hortum is not None else [(56, 6), (92, 70), (98, 150), (92, 220), (112, 262), (140, 262)], float); m = egri(hr, n=10); u = np.linspace(0, 1, len(m)); w = np.interp(u, [0, .15, .5, 1], [40, 38, 27, 17]); dn = np.gradient(m, axis=0); nn = np.c_[-dn[:, 1], dn[:, 0]]/(np.hypot(*dn.T)[:, None]+1e-9); kat = []
    bs = egri([(-58, -62), (-14, -96), (40, -84), (78, -36), (82, 20), (60, 62), (10, 72), (-48, 50), (-74, 0)], True, 8); B(H(boru(m, w)), 'fil', yog=.85, kenar=1., gen=20, kat=[(D(H(egri([m[j]+nn[j]*w[j], m[j]+dn[j]/np.hypot(*dn[j])*8, m[j]-nn[j]*w[j]]))), .8) for j in range(8, len(m)-2, 3)], katg=8*s); [K(H(egri([m[j]+nn[j]*w[j]*.9, m[j]+dn[j]/np.hypot(*dn[j])*7, m[j]-nn[j]*w[j]*.9])), 2, guc=.6, uc=(.2, .1)) for j in range(8, len(m)-2, 3)]
    B(H(bs), 'fil', yog=.8, kenar=.85, gen=30, kont=3.8, kat=[(D(H(egri([(20, -60), (30, -20), (24, 30)]))), .7)], katg=16*s, eri=(D(H([(66, 34)]))[0], 8*s, 40*s))
    B(H(egri([(30, -8), (46, -20), (62, -8), (46, 2)], True, 7)), 'ak', kenar=.3, gen=6, kont=2.8); B(H(elips(48+goz[0]*5, -9+goz[1]*3, 6.5, 7)), 'koyu', yog=2.4, kenar=.4, gen=4, kont=0); [K(H(egri([(24-i*3, -8-i*5), (46, -25-i*7), (68+i*2, -8-i*4)])), 3.2-i*.7, guc=.9-.2*i, uc=(.1, .1)) for i in range(3)]; [K(H(egri([(30, 6+i*7), (46, 10+i*7), (62, 4+i*7)])), 1.9, guc=.6, uc=(.1, .1)) for i in range(2)]
    B(H(boru(ds, np.interp(np.linspace(0, 1, len(ds)), [0, .6, 1], [15, 12, 2]))), 'ak', kenar=.5, gen=9, kont=3)
    ku = np.array([(4, -64), (-40, -86), (-92, -56), (-104, 8), (-78, 72), (-40, 96), (-22, 44), (4, 10)], float); ku[:, 0] = 4+(ku[:, 0]-4)*(1+.25*kulak); B(H(egri(ku, True, 8)), 'fil', yog=.9, kenar=.95, gen=24, kat=[(D(H(egri([(-10-i*6, -56+i*24), (-46-i*4, -54+i*30), (-84+i*8, -14+i*28)]))), .8) for i in range(4)], katg=11*s); [K(H(egri([(-12-i*5, -46+i*24), (-46-i*4, -46+i*30), (-78+i*8, -8+i*28)])), 2, guc=.6, uc=(.1, .1)) for i in range(4)]
    return D
def deve(L, x, y, s=1., faz=0., alev=0., t=0., ayna=False, tohum=0):
    """Sırtında odun yükü, isteğe göre alevli deve; sağa koşar."""
    D = lambda P: don(P, s=s, x=x, y=y+6*s*np.sin(faz*2), ayna=ayna); K = lambda P, e, **k: L.cizgi(D(P), e*s, tohum=tohum, **k); B = lambda P, r, **k: L.bicim(D(P), r, gen=k.pop('gen', 16)*s, kont=k.pop('kont', 3.4)*s, **k); dv = RENK['odun']*.75
    def bc(P0, f, yon, uz):
        a, b, c = bacak(P0, f, 214, yon, .28, .38); m = egri([a, b, c], n=9); B(boru(m, np.interp(np.linspace(0, 1, len(m)), [0, .1, .4, .55, .9, 1], [10, 29, 14, 15, 8, 12])), dv, yog=1.35 if uz else 1., kenar=.8, eri=(D([a])[0], 14*s, 60*s)); B(egri([c+[-12, -2], c+[16, -4], c+[24, 12], c+[-12, 12]], True, 5), 'koyu', yog=1.2, kenar=.5, gen=6)
    bc((66, 6), faz+2.4, -1, True); bc((-80, 2), faz+4.2, 1, True)
    B(egri([(-124, -10), (-100, -60), (-40, -100), (0, -108), (44, -76), (96, -50), (118, 0), (80, 46), (0, 54), (-80, 48), (-122, 24)], True, 8), dv, kenar=.95, gen=30, kont=3.8, kat=[(D(egri([(-90+i*36, -40), (-70+i*36, 0), (-78+i*36, 40)])), .6) for i in range(5)], katg=13*s)
    by = egri([(48, -34), (136, -18), (176, -60), (176, -120), (190, -150), (216, -140), (208, -96), (200, -30), (150, 24), (60, 30)], True, 8); B(by, dv, kenar=.9, gen=18, eri=(D([(56, 0)])[0], 34*s, 74*s)); [K([(186-i*5, -40+i*12), (182-i*7, -14+i*13)], 3, guc=.7, uc=(.6, .05)) for i in range(5)]
    B(egri([(178, -150), (196, -174), (222, -166), (262, -148), (268, -132), (254, -122), (222, -126), (192, -126)], True, 7), dv, yog=.95, kenar=.7, gen=12); B(egri([(182, -166), (178, -184), (194, -172)], True, 5), dv, kenar=.6, gen=5, kont=2.6); B(elips(216, -154, 6, 5), 'ak', kenar=.3, gen=3, kont=2.6); B(elips(218, -153, 3.6, 3.8), 'koyu', yog=3, kenar=.2, gen=2, kont=0); K(egri([(206, -156), (216, -164), (226, -155)]), 3); K(egri([(266, -132), (248, -134), (236, -140)]), 2.4)
    bc((74, 8), faz, -1, False); bc((-84, 0), faz+3.3, 1, False); r = np.random.default_rng(tohum+3)
    for i in range(13): a = r.uniform(-.35, .35)+(.0 if i % 2 else np.pi); cx, cy = r.uniform(-34, 30), -92-i*4.5-r.uniform(0, 10); d = np.array([np.cos(a), np.sin(a)]); L_ = r.uniform(56, 84); B(boru(np.array([(cx, cy)-d*L_, (cx, cy)+d*L_*.2, (cx, cy)+d*L_]), 7), 'odun', yog=1.2, kenar=.7, gen=5, kont=2.8); B(elips(*((cx, cy)+d*L_), 4, 7, a), 'ak', yog=1.3, kenar=.5, gen=3, kont=2)
    if alev > 0: ates(L, D, s, -4, -120, 78, 190*alev, t+tohum)
def ates(L, D, s, x, y, w, h, t, ters=1.):
    """Mürekkepten alev: kıvrılan diller, içi boş kâğıt, ucu duman."""
    for i in range(9):
        q = (i*.618) % 1; f = .55+.45*np.sin(t*5.1+i*2.2); x0 = x-w+2*w*(i+.5)/9; hh = h*(.45+.55*np.sin(np.pi*(i+.5)/9))*(.75+.35*f); sw = 14*np.sin(t*3.4+i*1.7)-12*ters; m = egri([(x0, y+10), (x0+sw*.4+6, y-hh*.35), (x0+sw*1.6-8, y-hh*.7), (x0+sw*2.8, y-hh)], n=8); L.bicim(D(boru(m, np.interp(np.linspace(0, 1, len(m)), [0, .3, .7, 1], [w*.16, w*.2, w*.10, 1.]))), boya_alev[i % 3], yog=.9, kenar=.55, gen=9*s, kont=2.8*s)
from kalem import boya
boya_alev = [boya(226, 142, 62), boya(214, 108, 58), boya(236, 178, 92)]
