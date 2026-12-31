"""Kişiler: giysi, el, kol, ayakta gövde. Yüz: yuz.py. Yüz sağa bakar (yon=-1 aynalar)."""
from yuz import *
# ---- kumaş
def acikmi(c): return min(c) > 150                                                          # beyaz keten: gölgesi siyah değil, mor-mavi
def kivrim(b, P, w, col, kirp=None, n=3, sol=1, a=.8, ara=5.5, h=5):
    """Kat: ince koyu çizgi, bir yanında eriyen gölge, öbür yanında ışık ve oluğa koşut incelen altın teller."""
    if kirp is not None: b.save(); b.kirp(kirp)
    Q = ornek(P, 30); d = turev(Q); d /= np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-6)[:, None]; N_ = np.stack([-d[:, 1], d[:, 0]], 1)*sol; ak = acikmi(col); b.sis(ince(Q[::3]-N_[::3]*w*.30, w*.95), kar(col, (52, 46, 84) if ak else (6, 4, 10), .60 if ak else .75), .50, w*.24); b.sis(ince(Q[::3]+N_[::3]*w*.55, w*.55), kar(col, (255, 240, 215), .45), .42, w*.20); fir(b, ince(P, max(2.2, w*(.10 if ak else .17)), 26, .8), kar(col, (56, 48, 82), .72) if ak else kar(col, (8, 4, 10), .78), .75 if ak else .95); b.kabart(ince(Q[::3]+N_[::3]*w*.5, w*.7), h*.8, w*.3)
    for i in range(n): k = .07*i; q = Q[int(30*k):int(30*(1-k*1.6))]; b.altin(kalem(q+N_[int(30*k):int(30*(1-k*1.6))]*(w*.42+ara*(i+.3)), 2.2, .5, 18), a=a*(1-.18*i), dolu=True, h=.25)
    if kirp is not None: b.restore()
def kumas(b, p, col, h=10, kab=50, isikli=None, a=1.):
    """Giysi yüzeyi: koyu zemin üstünde ışıklı boya, altın kenar çizgisi yok."""
    b.boya(p, col, a, h=h, kab=kab, ton=isikli, doku='kumas', aci=1.2, ol=.8)
# ---- el
ELLER = {
 'acik': ([(0, -24), (34, -33), (76, -31), (86, -8), (80, 22), (44, 33), (0, 23)], [[(70, 18), (100, 26), (122, 33)], [(78, 6), (114, 9), (143, 13)], [(80, -9), (119, -11), (151, -9)], [(73, -24), (108, -32), (139, -33)], [(22, -26), (50, -54), (80, -66)]]),
 'gevsek': ([(0, -23), (34, -31), (72, -29), (82, -8), (76, 20), (42, 31), (0, 22)], [[(66, 18), (90, 30), (100, 48)], [(75, 8), (106, 16), (122, 36)], [(78, -7), (113, -4), (132, 14)], [(72, -22), (106, -23), (130, -9)], [(24, -25), (54, -44), (84, -46)]]),
 'tut': ([(0, -23), (32, -31), (62, -30), (74, -10), (70, 20), (40, 30), (0, 22)], [[(58, 22), (80, 24), (72, 34)], [(64, 10), (92, 11), (84, 24)], [(66, -5), (97, -4), (90, 10)], [(62, -20), (92, -20), (88, -4)], [(22, -24), (50, -40), (78, -30)]]),
 'parmak': ([(0, -23), (32, -31), (62, -30), (74, -10), (70, 20), (40, 30), (0, 22)], [[(58, 22), (80, 24), (72, 34)], [(64, 10), (92, 11), (84, 24)], [(66, -5), (97, -4), (90, 10)], [(66, -20), (108, -23), (146, -24)], [(22, -20), (50, -22), (76, -12)]]),
 'kalem': ([(0, -23), (32, -30), (64, -28), (74, -8), (68, 20), (38, 30), (0, 22)], [[(56, 22), (76, 34), (66, 42)], [(62, 14), (88, 28), (76, 38)], [(66, 0), (98, 14), (104, 34)], [(62, -20), (98, -14), (116, 16)], [(20, -22), (56, -30), (92, 2)]]),
}
def yan(Q, N, W, a):
    """Parmağın bir yanı; sıkı kıvrımda parmağın kendi içine düşen noktalar atılır."""
    E = Q+N; i = np.arange(len(Q)); d = np.hypot(E[:, None, 0]-Q[None, :, 0], E[:, None, 1]-Q[None, :, 1])-W[None]*.47+np.where(abs(i[:, None]-i[None]) < 4, 99, 0); return E[a:][d.min(1)[a:] > 0]
def el(b, x, y, a=0., s=1., yon=1, poz='gevsek', ten=DOSTEN, once=None, isik=-1):
    """Bilek (0,0), parmaklar +x. once(b): parmakların altında kalan nesne (tutulan şey). Zemin yüzle aynı ten tonudur. Avuç ve parmaklar tek parça kabarır; parmaklar sırayla, kökü çizgisiz boyanır (kök çizilirse kesik kutu gibi duruyordu)."""
    T0, T1, T2, T3 = ten; A, F = ELLER[poz]; b.save(); b.tasi(x, y); b.don(a); b.olc(s, s*yon); si = b.sis; Z = kar(T1, T2, .56); G = kar(T0, T1, .62); C = kar(T0, T1, .18); p = egri(A); U = p; PR = []
    for k, w in enumerate((14.5, 16.5, 17, 16.5, 18)):
        Q = ornek(F[k], 24); u = np.linspace(0, 1, 24); W_ = w*(1.02-.10*u+.07*np.sin(u*9.)); W_[-5:] *= (.98, .94, .86, .72, .46); t = np.gradient(Q, axis=0); t /= np.hypot(t[:, 0], t[:, 1])[:, None]; N = np.stack([-t[:, 1], t[:, 0]], 1)*W_[:, None]/2
        q = serit(Q, W_); PR.append((w, Q, W_, q, np.concatenate([yan(Q, N, W_, 6 if k < 4 else 8), Q[-1:]+t[-1]*w*.10, yan(Q, -N, W_, 4 if k < 4 else 3)[::-1]]))); U = skia.Op(U, q, skia.PathOp.kUnion_PathOp)
    if poz in ('tut', 'kalem') and once: once(b)
    [b.boya(serit(Q, W_+2.8), C, h=3, kab=w*.5, doku=None) for w, Q, W_, _, _ in PR]; b.boya(U, Z, h=5, kab=24, doku=None, yum=True)
    b.save(); b.kirp(p); si(egri([(0, 34), (44, 44), (86, 30), (80, 12), (40, 19), (0, 9)]), G, .66, 7); si(egri([(8, isik*17), (40, isik*23), (70, isik*17), (62, 1), (20, 3)]), kar(T2, T3, .40), .7, 7); si(egri([(-4, -26), (10, -28), (10, 26), (-4, 26)]), G, .5, 5)
    for i in range(3): si(ince([(30, 12-11*i), (52, 11-12*i), (72, 10-13*i)], 4), G, .30, 2.2)
    b.restore(); kontur(b, [A[1], (54, -33), A[2]], 1.5, C, .7); kontur(b, [A[-1], A[-2], A[-3]], 1.8, C, .8)
    for k, (w, Q, W_, q, E_) in enumerate(PR):
        si(serit(Q[3:], W_[3:]), Z, 1., 1.2); si(daire(Q[2][0], Q[2][1], w*.62), Z, .9, 4); b.save(); b.kirp(q); si(serit((Q-[0, isik*w*.42])[4:], W_[4:]*.44), G, .72, w*.13); si(serit(Q[4:-1]+[0, isik*w*.16], W_[4:-1]*.34), kar(T2, T3, .45), .75, w*.12); si(daire(Q[-2][0], Q[-2][1]+isik*w*.1, w*.34), PEMBE, .42, 2.4)
        for j in (10, 16): si(egri([Q[j]+[-1.4, -w*.34], Q[j]+[1.4, -w*.34], Q[j]+[1.4, w*.1], Q[j]+[-1.4, w*.1]]), G, .5, 1.2)
        b.restore(); fir(b, ince(E_, 1.7, 40, .5), C, .85)
        if k < 4: si(daire(Q[0][0]+4, Q[0][1]-1, 6, 4.6), kar(T2, T3, .4), .5, 3)
    b.restore()
def kol(b, P, w0, w1, col, elp='gevsek', els=.95, ela=None, yon=1, ten=DOSTEN, manset=None, once=None, katn=4, tohum=1, kirp=None, altin=True, omz=False):
    """Omuz, dirsek, bilek; ucunda el. Dirsekte katlar toplanır."""
    Q = ornek(P, 40); u = np.linspace(0, 1, 40); w = w0+(w1-w0)*u; w = w*(1+.06*np.exp(-((u-.5)/.12)**2)); w = w*(.34+.66*np.sin(np.pi/2*np.clip(u/.20, 0, 1))) if omz else w; p = serit(Q, w) if omz else skia.Op(serit(Q, w), daire(Q[0][0], Q[0][1], w0*.5), skia.PathOp.kUnion_PathOp); D1, D2 = Q[4:-4]-Q[:-8], Q[8:]-Q[4:-4]; B_ = np.abs(np.arctan2(D1[:, 0]*D2[:, 1]-D1[:, 1]*D2[:, 0], (D1*D2).sum(1))); je = int(np.argmax(B_))+4
    if B_.max() > 1.1: p = skia.Op(p, daire(Q[je][0], Q[je][1], w[je]*.53), skia.PathOp.kUnion_PathOp)
    d = Q[-1]-Q[-4]; a = math.atan2(d[1], d[0]) if ela is None else ela
    e = Q[-1]+[math.cos(a)*-6, math.sin(a)*-6]
    if elp: el(b, e[0], e[1], a, els, yon, elp, ten, once)
    d_ = turev(Q); d_ /= np.maximum(np.hypot(d_[:, 0], d_[:, 1]), 1e-6)[:, None]; N_ = np.stack([-d_[:, 1], d_[:, 0]], 1); r = rg(tohum, 7)
    if manset: q = serit(Q[36:]+d_[36:]*10, w[36:]*.86); b.boya(q, manset, h=6, kab=8, doku='duz')
    ak = acikmi(col); b.boya(p, col, h=9, kab=w0*.8, doku='duz' if ak else 'kumas', aci=0 if ak else 1.2, ol=1 if ak else .8); b.save(); b.kirp(p); b.sis(serit(Q+N_*w[:, None]*.36, w*.42), kar(col, (52, 46, 88), .62) if ak else (6, 4, 6), .55, w0*.10); b.sis(serit(Q-N_*w[:, None]*.24, w*.26), kar(col, (255, 240, 215), .40), .6, w0*.09); b.restore()
    ic_ = float(np.sign(D1[je-4, 0]*D2[je-4, 1]-D1[je-4, 1]*D2[je-4, 0])) or 1.; bk = B_.max() > .35; j0 = je if bk else 18                     # katlar dirseğin iç yanından yelpaze gibi açılır, birbirini kesmez
    if bk:                                                                                # bükük dirsek: iç köşeden açılan üç kısa kat, kolun iki yarısında birer uzun kat; hiçbiri kesişmez
        I_ = Q[je]+N_[je]*w[je]*.46*ic_; T_, D_ = d_[je], -N_[je]*ic_; sk_ = min(1., (B_.max()-.35)/.5)
        for o_ in (-1, 0, 1): c_, s_ = math.cos(o_*.62), math.sin(o_*.62); V_ = D_*c_+T_*s_; P0 = I_+T_*(o_*w[je]*.13); L_ = w[je]*(.60 if o_ == 0 else .50)*(.6+.4*sk_); kivrim(b, [P0, P0+V_*L_*.55+T_*(o_*w[je]*.02), P0+V_*L_+T_*(o_*w[je]*.07)], w[je]*.15, col, p, 1 if altin else 0, sol=ic_*(1 if o_ >= 0 else -1), a=.45, h=3)
        for a_, z_ in ((3, je-6), (je+6, 35)):
            if z_-a_ >= 7: m_ = (a_+z_)//2; kivrim(b, [Q[a_]-N_[a_]*w[a_]*.10*ic_, Q[m_]-N_[m_]*w[m_]*.17*ic_, Q[z_]-N_[z_]*w[z_]*.12*ic_], w0*.12, col, p, 2 if altin else 0, sol=ic_, a=.5, ara=4.5, h=3)
    else:
        for i in range(katn): o_ = i-(katn-1)/2; j = int(np.clip(j0+o_*2.2+r.uniform(-.5, .5), 2, 36)); j2 = int(np.clip(j0+o_*(6.5 if bk else 4.6)+(0 if bk else 5), 3, 38)); A_ = Q[j]+N_[j]*w[j]*.50*ic_; B_ = Q[j2]-N_[j2]*w[j2]*(.20-.05*abs(o_))*ic_; M_ = (A_+B_)/2+(d_[j]*w[j]*.05*o_); kivrim(b, [A_, M_, B_], w[j]*.17, col, p, 3 if altin else 0, sol=ic_*(1 if o_ > 0 else -1), a=.6, ara=4.5, h=3)
        for i in range(2): j0 = 2+8*i; kivrim(b, [Q[j0]+N_[j0]*w[j0]*(.1+.18*i), Q[j0+7]+N_[j0+7]*w[j0]*(.15+.12*i), Q[j0+13]+N_[j0+13]*w[j0]*.05], w0*.13, col, p, 3 if altin else 0, a=.6, ara=4.5, h=3)
    if altin: b.altin(ince((Q-N_*w[:, None]*.485)[6:], 1.8, 30), a=.55, dolu=True, h=.2); b.altin(kalem(Q[34:]*0+np.linspace(Q[38]-N_[38]*w[38]*.5, Q[38]+N_[38]*w[38]*.5, 6), 2.4, 2.4, 8), a=.8, dolu=True)
    return e, a
def bust(b, x, y, s=1., yon=1, col=FEROZ, ic=SUT, boyun=None, ten=DOSTEN, tohum=1, uz=560, omuz=1., yaka='devrik', a=0., egil=0., altin=True, etek=20., apolet=True):
    """Başın altındaki gövde; (x,y) başın ortası. Yaka: 'devrik' palto, 'halat' hırka/sabahlık, 'dik' üniforma, 'gomlek' keten."""
    T0, T1, T2, T3 = ten; b.save(); b.tasi(x, y); b.olc(s*yon, s); b.don(a); E = lambda *P: egri(P); o = omuz; al = 3 if altin else 0
    p = E((-52, 60), (-60, 120), (-76, 176), (0, 210), (74, 170), (50, 120), (44, 90)); b.boya(p, kar(T1, T2, .35), h=7, kab=40, doku=None, yum=True); b.save(); b.kirp(p); b.sis(E((-70, 60), (-46, 60), (-50, 120), (-60, 190), (-90, 190)), kar(T0, T1, .3), .8, 12); b.sis(E((-60, 84), (0, 104), (54, 96), (56, 128), (10, 146), (-50, 128)), kar(T0, T1, .25), .85, 9); b.restore(); b.cizgi(egri([(18, 128), (4, 160), (6, 192)], False), kar(T0, T1, .3), 3, .55, 0); b.cizgi(egri([(-50, 90), (-60, 126), (-70, 156)], False), T0, 2.6, .45, 0); b.cizgi(egri([(48, 100), (52, 124), (62, 148)], False), T0, 3, .8, 0)
    uzun = uz > 800; et = etek
    sola = [(-236*o, 300), (-252*o, 430), (-262*o, uz)] if not uzun else [(-222*o, 300), (-204*o, 460), (-188*o, 640), (-236*o-et*.4, min(900, uz-70)), (-262*o-et, uz-10, 's'), (-120, uz+16), (0, uz+20), (120, uz+14)]
    saga = [(244*o, uz), (232*o, 430), (214*o, 300)] if not uzun else [(252*o+et, uz-10, 's'), (226*o+et*.4, min(900, uz-70)), (176*o, 640), (190*o, 460), (206*o, 300)]
    G = [(-66, 146, 's'), (-120, 186), (-196*o, 226)]+sola+saga+[(178*o, 226), (112, 184), (62, 142, 's'), (20, 214), (-30, 214)]; p = egri(G)
    ick = E((-62, 142), (-30, 176), (0, 190), (34, 176), (60, 140), (70, 300), (20, 420), (-30, 300)); b.boya(ick, kar(ic, (60, 50, 60), .15), h=4, kab=16, doku=None)
    if boyun: q = E((-66, 118), (-30, 150), (10, 158), (46, 146), (62, 116), (66, 158), (30, 190), (-24, 196), (-70, 166)); b.boya(q, boyun, h=8, kab=20); kivrim(b, [(-60, 140), (0, 176), (58, 144)], 9, boyun, q, al, a=.6)
    if yaka == 'gomlek':
        b.boya(p, col, h=10, kab=90, doku='duz', ton=(-200, 0, 240, 300, kar(col, GECE, .30)))
        q = E((-66, 128), (-30, 166), (8, 178), (44, 162), (62, 126), (74, 160), (30, 206), (-26, 210), (-80, 170)); b.boya(q, kar(col, (255, 255, 255), .15), h=5, kab=18, doku='duz')
        if uzun:
            for X_, w in ((-170, 34), (-96, 26), (-20, 30), (62, 26), (140, 34)): kivrim(b, [(X_*.75, 560), (X_*.95, 900), (X_*(1.1+et/300), uz)], w, col, p, al, a=.5, sol=1 if X_ < 0 else -1)
        for P_, w in (([(-140, 220), (-110, 380), (-128, min(uz, 560))], 26), ([(-40, 230), (-30, 380), (-52, min(uz, 560))], 22), ([(60, 226), (52, 390), (70, min(uz, 560))], 22), ([(140, 226), (120, 380), (140, min(uz, 560))], 24)): kivrim(b, P_, w, col, p, al, a=.55)
    else:
        q0 = skia.Path(p); on = E((-66, 146, 's'), (-20, 250), (4, 420), (2, uz+20), (24, uz+20), (28, 420), (46, 250), (62, 142, 's'), (30, 176), (-24, 180)) if yaka != 'dik' else None
        b.boya(p, col, h=10, kab=110, doku='kumas', aci=1.35, ol=.8)
        if yaka != 'dik': b.boya(on, kar(ic, (50, 40, 50), .12), h=-0., doku=None); [b.cizgi(egri([(-6+i*2, 214+44*i), (12, 217+44*i), (28-i, 214+44*i)], False), kar(ic, (60, 40, 40), .5), 2., .7) for i in range(5)]; b.sis(egri([(-60, 150), (-24, 250), (0, 420), (0, uz), (12, uz), (12, 420), (-4, 250), (-40, 160)]), (10, 6, 10), .55, 7)
        b.save(); b.kirp(p); b.sis(E((-270*o, 280), (-190*o, 260), (-170*o, 420), (-190*o, uz+40), (-300*o, uz+40)), (6, 4, 6), .60, 26); b.sis(E((70, 220), (170*o, 236), (176*o, 330), (90, 300)), kar(col, (255, 240, 215), .30), .5, 24); b.restore()
        if uzun:
            for X_, w in ((-180, 34), (-112, 28), (-52, 20), (84, 24), (160, 34)): kivrim(b, [(X_*.72, 620), (X_*.95, 900), (X_*(1.12+et/300), uz)], w, col, p, al, a=.55, sol=1 if X_ < 0 else -1)
        ub = min(uz, 600)
        for P_, w, sl in (([(-150*o, 226), (-128*o, 330), (-150*o, ub)], 24, 1), ([(-96, 240), (-70, 380), (-60, ub)], 18, 1), ([(150*o, 232), (128*o, 330), (146*o, ub)], 22, -1), ([(100, 250), (84, 380), (80, ub)], 16, -1)): kivrim(b, P_, w, col, p, al, sol=sl, a=.65)
        if yaka in ('devrik', 'halat'):
            for k, L_ in enumerate(([(-66, 128), (-82, 150), (-118, 196), (-104, 250), (-122, 266), (-64, 352), (-6, 440), (-22, 330), (-44, 240), (-54, 176)], [(62, 122), (78, 146), (108, 190), (96, 246), (112, 262), (74, 346), (26, 440), (38, 330), (52, 240), (56, 172)])):
                if yaka == 'halat': L_ = [(q[0]+(8 if k == 0 else -8)*(i in (2, 3, 4)), q[1]) for i, q in enumerate(L_) if i != 3]
                q = egri(L_); b.boya(q, kar(col, (255, 236, 210), .13) if yaka == 'devrik' else kar(col, (10, 8, 14), .28), h=4, kab=16, doku='kumas', aci=1.3, ol=.8); (b.altin(egri(L_[:7], False), 2.2, .85) if altin else None)
                if altin: tara(b, [L_[1], L_[2], L_[3]], [L_[8], L_[8], L_[7]], 11, None, 1.3, .5, tohum+k, (.35, .7), .01, .5)
        if yaka == 'dik':
            q = E((-70, 116), (-30, 150), (10, 158), (46, 146), (64, 112), (70, 156), (30, 192), (-24, 198), (-78, 166)); b.boya(q, ic, h=8, kab=16); b.altin(egri([(-76, 164), (-24, 196), (30, 190), (69, 156)], False), 3., .9); b.altin(egri([(-68, 120), (-30, 152), (10, 160), (46, 148), (62, 116)], False), 2.4, .9)
            for i in range(max(0, min(6, int((uz-36-238)//58)+1))): b.altin(daire(6, 238+58*i, 8), dolu=True, h=5); b.sis(daire(9, 243+58*i, 9), (0, 0, 0), .4, 3)
            b.sis(egri([(10, 200), (16, uz), (22, uz), (20, 200)]), (0, 0, 0), .5, 3)
            for k in (-1, 1) if not apolet else (): q = E((k*112, 190), (k*196*o, 216), (k*204*o, 238), (k*118, 214)); b.boya(q, ic, h=4, kab=8); b.altin(q, 1.8, .6)
            for k in (-1, 1) if apolet else (): q = E((k*110, 192), (k*204*o, 222), (k*222*o, 262), (k*190*o, 262), (k*116, 222)); b.boya(q, kar(ALTIN, UMBER, .35), h=8, kab=10); tara(b, [(k*112, 196), (k*200*o, 226)], [(k*118, 222), (k*216*o, 262)], 22, None, 2., .9, 5+k, (.9, 1.1), 0., .3)
    if altin: b.altin(egri([(-66, 148), (-120, 187), (-196*o, 227)]+sola[:2], False), 1.6, .55); b.altin(egri([(62, 144), (112, 185), (178*o, 227)]+saga[::-1][:2], False), 1.6, .65)
    b.restore()
def bkol(b, x, y, s, yon, yan, dirsek, bilek, col, elp='gevsek', w0=116, w1=82, els=.92, **k):
    """Bust'a bağlı kol; noktalar bust ölçüsünde. yan: -1 yakın (arka) omuz, 1 baktığı yandaki."""
    b.save(); b.tasi(x, y); b.olc(s*yon, s); O_ = (-150, 236) if yan < 0 else (134, 234); M_ = (-184, 322) if yan < 0 else (166, 318); r = kol(b, [O_, M_, dirsek, bilek], w0, w1, col, elp, els, omz=True, **k); b.restore(); return r
# ---- başın önbelleği: ifade yuvarlanır, resim bir kez çizilir
_BON = {}
def bas_(b, x, y, s=1., yon=1, a=0., k='dos', **kw):
    """bas() ile aynı; ama başı önbellekten basar."""
    q = {n: (tuple(round(v*24)/24 for v in w) if n in ('bak',) else round(w*20)/20 if isinstance(w, float) else w) for n, w in kw.items()}; z = b.olcek()*b.S*s; z = max(.08, round(z*24)/24*1.04) if z < 1.2 else round(z*8)/8+.125; an = (k, z, tuple(sorted(q.items(), key=str)))
    if an not in _BON:
        if len(_BON) > 90: _BON.pop(next(iter(_BON)))
        l = Lake(z, 400, 500, saydam=True); l.tasi(200, 240); bas(l, 0, 0, 1., 1, 0., k, **q); _BON[an] = l.resim()
    b.save(); b.tasi(x, y); b.don(a); b.olc(s*yon, s); b.tasi(-200, -240); b.koy(_BON[an], 0, 0, z); m = b.C.getTotalMatrix(); p_ = m.mapXY(200, 230); b.yuz.append((p_.x()/b.S, p_.y()/b.S, 128*b.olcek())); b.restore()
_PON = {}
def onbp(b, anahtar, f, x0, y0, x1, y1, a=1.):
    """Yerel parça önbelleği: f(l) çizimi (x0,y0)-(x1,y1) kutusunda bir kez çizilir, o anki ölçekte basılır."""
    z = b.olcek()*b.S; z = min(2600/max(x1-x0, y1-y0), max(.10, math.ceil(z*(20 if z < 1.2 else 6))/(20 if z < 1.2 else 6))); an = (anahtar, z)
    if an not in _PON:
        if len(_PON) > 60: _PON.pop(next(iter(_PON)))
        l = Lake(z, x1-x0, y1-y0, saydam=True); l.tasi(-x0, -y0); f(l); _PON[an] = l.resim()
    else: _PON[an] = _PON.pop(an)
    b.koy(_PON[an], x0, y0, z, a)
OLC = .42                                                                                  # ayakta kişide baş ölçüsü
def bot(b, x, y, a=0., col=KOMUR, s=1.):
    """Çizme; (x,y) topuk, yere basar. Baş ölçüsünde."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); p = egri([(-44, -330), (40, -330), (46, -120), (66, -62), (128, -34), (142, -4), (120, 6, 's'), (-46, 6, 's'), (-52, -60), (-40, -160)]); b.boya(p, col, h=8, kab=50, doku='duz', ton=(-50, 0, 60, -40, kar(col, (200, 180, 170), .30))); b.altin(egri([(-44, -326), (0, -318), (40, -326)], False), 3, .5); b.altin(ince([(52, -100), (74, -54), (126, -26)], 5), a=.5, dolu=True); b.restore()
def adam(b, x, y, s=1., yon=1, k='dos', col=FEROZ, yaka='devrik', ic=SUT, boyun=None, uz=1230, etek=30., pant=KURSUN, cizme=KOMUR, yur=None, kol1=((-236, 520), (-150, 740)), kol2=((214, 520), (170, 740)), el1='gevsek', el2='gevsek', ifade=None, basa=0., egil=0., baslik=None, once=None, omuz=1., ust=None, kolr=None, w0=118, kb=1., apolet=True):
    """Ayakta kişi; (x,y) yerde. Baş ölçüsünde çizilir. yur: yürüyüş evresi (rad) ya da None. kol1 yakın, kol2 uzak: (dirsek, bilek). ust(b): giysinin üstüne."""
    b.save(); b.tasi(x, y); b.olc(s*OLC*yon, s*OLC*kb); b.tasi(0, -1857)                     # kb < 1: gövde kısalır, baş aynı kalır (çocuk)
    f = yur if yur is not None else 0.; g = 0. if yur is None else 1.; zp = 15*math.sin(f)**2*g; b.tasi(0, zp)
    for i in ((1, 0) if math.cos(f) > 0 else (0, 1)):
        q = f+math.pi*i; fz = (q+math.pi/2) % (2*math.pi); dx = 190*(math.sin(q) if fz < math.pi else 1-2*(fz-math.pi)/math.pi)*g+(-64 if i == 0 else 58)*(1-g*.7); ka = max(0, math.cos(q))*g*84; an = (.25*math.sin(q))*g; X0 = -60 if i == 0 else 56; ba = -an*.8+.35*sm(ka, 0, 40); hx, hy = dx-8, 1857-ka-zp; kx, ky = hx+262*math.sin(ba), hy-262*math.cos(ba); p = serit(ornek([(X0, uz-160), (X0+(kx-X0)*.5+ka*.5, (uz+ky)/2), (kx, ky)], 14), np.linspace(150, 84, 14)); b.boya(p, kar(pant, (0, 0, 0), .25*i), h=6, kab=50); bot(b, hx, hy, ba, kar(cizme, (0, 0, 0), .2*i))
    b.save(); b.tasi(0, 640); b.don(egil); b.tasi(0, -640); c2 = kolr or col
    if kol2: kol(b, [(170, 296), kol2[0], kol2[1]], w0, 82, kar(c2, (6, 4, 8), .28), el2, .95, tohum=5)
    if once: once(b)
    ten = KISI[k]['ten'] if isinstance(k, str) else k['ten']; onbp(b, ('g', col, ic, boyun, ten, uz, etek, yaka, omuz, apolet), lambda l: bust(l, 0, 0, 1., 1, col, ic, boyun, ten, uz=uz, etek=etek, yaka=yaka, omuz=omuz, apolet=apolet), -340-etek, 50, 340+etek, uz+50)
    if ust: ust(b)
    b.save(); b.tasi(0, 150); b.olc(1, 1/kb); b.tasi(0, -150); bas_(b, 6, 4, 1., 1, basa, k, **(ifade or {}))
    if baslik: b.save(); b.tasi(6, 4); b.don(basa); baslik(b); b.restore()
    b.restore()
    if kol1: kol(b, [(-184, 298), kol1[0], kol1[1]], w0, 84, c2, el1, .95, tohum=4)
    b.restore(); b.restore()
__all__ = [n for n in globals() if not n.startswith('__')]
