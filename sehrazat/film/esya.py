"""Masalların nesneleri: kuş, gemi, dalga, balık, ağ, küp, kitap, kutu, yaprak, sofra; Boya: ışık figürünü boyanmış figüre çevirir."""
from masal import *
class Boya:
    """Perde figürünü Tuval'e boyayla çizer (v yukarı)"""
    def __init__(s, T, x, y, sc, fen=.5, gun=.5, ayna=1, al=1.): s.T, s.f, s.g, s.a = T, fen, gun, al; s.B = []; s.M = (x, y, sc, ayna)
    @contextmanager
    def ac(s):
        x, y, sc, ay = s.M
        for c in s.T.T: c.save(); c.translate(x, y); c.scale(sc*ay, -sc)
        yield s
        for c in s.T.T: c.restore()
    @contextmanager
    def yer(s, x=0, y=0, sc=1., rot=0., ayna=1):
        with s.T.yer(x, y, sc, rot, ayna): yield
    @contextmanager
    def icinde(s, q):
        with s.T.icinde(q): yield
    @contextmanager
    def kat(s, al=1.): a = s.a; s.a = a*al; yield; s.a = a
    def dol(s, q, r, al=1., b=0.):
        if b: return
        if isinstance(r, tuple): r = r[3] if r[0] == 'o' or len(r) != 4 else r
        s.T.dol(q, r, s.f, s.g, al=al*s.a)
    def cz(s, P, w=3., r=R('080304'), uc=.15, ucb=.15, kap=False, al=1.): s.T.cz(P, w, r, uc, ucb, s.f, s.g, kap, al*s.a)
def kus(p, u, v, s=1., t=0., gaga=0., ay=1, al=1., rk=(TURK, YES, SARI)):
    """yandan, sağa bakan masal kuşu; gaga 0..1 açılır; kanat çırpar"""
    k = math.sin(t*5.2)
    with p.yer(u, v, s, .06*k, ay), p.kat(al):
        for i, (a, b) in enumerate(((-128, 18), (-138, -8), (-124, -36))): p.dol(uzuv([(-38, -4), (-84, (b-4)*.6+6*math.sin(t*3+i)), (a, b+10*math.sin(t*3+i))], [20, 17, 5], 12), (rk[0], rk[2], MERC)[i]); p.dol(elips(a+6, b+10*math.sin(t*3+i), 6), AK)
        p.dol(uzuv([(-10, 12), (-34, 40+34*k), (-70, 58+74*k)], [40, 34, 6], 14), ((-10, 10), (-70, 60), LACI, rk[0]))
        a = 16*gaga; p.dol(cok([(60, 38), (60, 16), (90, 27)]), KOY) if gaga > .1 else None; p.dol(egri([(58, 44), (80, 39+a*.4), (106, 30+a), (84, 30+a*.25), (58, 27)], True, .25), SARI); p.dol(egri([(56, 30), (78, 27-a*.2), (99, 23-a), (76, 18-a*.55), (54, 12)], True, .25), AMB)
        g = egri([(-52, -6), (-22, 24), (18, 28), (38, 44), (62, 46), (74, 30), (66, 14), (46, -4), (20, -24), (-20, -26)], True); p.dol(g, ((-50, 0), (70, 30), rk[0], rk[1])); [p.dol(uzuv([(2+i*17, -13+i*6), (8+i*17, -7+i*6), (15+i*17, -11+i*7)], [1.2, 2.2, .8], 10), KOY, .7) for i in range(3)]
        p.dol(uzuv([(-4, 10), (-30, 34+44*k), (-64, 40+92*k)], [44, 36, 6], 14), ((0, 10), (-64, 80), rk[1], SARI)); [p.cz([(-8-i*8, 8), (-28-i*9, 30+40*k), (-46-i*6, 38+70*k)], 2.) for i in range(3)]
        p.dol(elips(58, 35, 4.6), KOY); p.dol(elips(59.5, 36.5, 1.7), AK)
        for i in range(3): p.dol(uzuv([(48, 40), (39-i*7, 57+i*3), (30-i*9, 66+i*2)], [4.5, 3.4, 1.6], 12), rk[2]); p.dol(elips(30-i*9, 66+i*2, 4), MERC)
def dalga(p, y, t, r0=LACI, r1=TURK, am=9., faz=0., x0=-420, x1=420, dib=-40, al=1.):
    X = np.arange(x0, x1+1, 14.); Y_ = y+am*np.sin(X*.024+t*1.1+faz)+am*.45*np.sin(X*.052-t*1.6+faz*2); q = skia.Path(); q.moveTo(float(X[0]), dib)
    for a, b in zip(X, Y_): q.lineTo(float(a), float(b))
    q.lineTo(float(X[-1]), dib); q.close(); p.dol(q, ((0, y+am), (0, y-60), r1, r0), al)
    for i in range(int((x1-x0)/90)):
        c = x0+40+i*90+18*math.sin(faz*5+i); b = float(np.interp(c, X, Y_)); p.cz([(c-26, b-10), (c-8, b-3), (c+10, b-9), (c+3, b-16)], 2.6, AK, .1, .3, al=al*.75)
def gemi(p, u, v, s=1., t=0., al=1., rk=(TUR, SARI)):
    with p.yer(u, v+3*math.sin(t*1.3), s, .05*math.sin(t*1.1)), p.kat(al):
        p.dol(cok([(-3, 20), (3, 20), (2.4, 150), (-2.4, 150)]), AMB); g = egri([(-6, 148), (40, 128+3*math.sin(t*2)), (66, 84), (58, 42), (4, 34), (22, 90)], True); p.dol(g, ((0, 90), (66, 80), AK, SARI)); [p.cz([(8+i*12, 44+i*1), (24+i*11, 88), (10+i*10, 134-i*8)], 2.4, MERC) for i in range(4)]
        p.dol(egri([(-8, 132), (-40, 92), (-52, 48), (-10, 40), (-20, 86)], True), ((0, 90), (-52, 60), SARI, AMB)); p.dol(egri([(0, 150), (-14, 160+3*math.sin(t*5)), (-32, 152+4*math.sin(t*5+1)), (-14, 148)], True), MERC)
        g = egri([(-104, 44), (-84, 16), (-52, -10), (46, -10), (84, 14), (112, 54), (92, 40), (60, 28), (-60, 26), (-88, 34)], True); p.dol(g, ((-100, 10), (110, 30), NARC, rk[0])); p.cz([(-84, 24), (-30, 14), (40, 14), (88, 30)], 4, SARI, .5, .5); [p.dol(elips(-44+i*24, 4, 4.4), SARI) for i in range(5)]
def balik(p, u, v, s=1., t=0., al=1., ay=1, rk=(TURK, YES)):
    k = 8*math.sin(t*6)
    with p.yer(u, v, s, .05*math.sin(t*3), ay), p.kat(al):
        p.dol(egri([(-46, 0), (-78, 26+k), (-92, 30+k), (-80, k*.6), (-90, -26+k), (-76, -22+k)], True), ((-46, 0), (-90, 0), AMB, MERC)); p.dol(egri([(-20, 24), (2, 44), (28, 30), (24, 20)], True), AMB); p.dol(egri([(-10, -22), (4, -38), (20, -22)], True), AMB)
        g = egri([(-56, 0), (-20, 26), (28, 28), (62, 8), (68, 0), (62, -8), (28, -26), (-20, -24)], True); p.dol(g, ((-50, 0), (66, 6), *rk))
        with p.icinde(g):
            for i in range(5):
                for j in range(4): x, y = -42+i*15+(j % 2)*7, -20+j*13; p.cz([(x-6, y+6), (x+1, y), (x-6, y-6)], 1.8)
            p.cz([(34, 28), (28, 0), (34, -28)], 3.)
        p.dol(elips(48, 6, 6), AK); p.dol(elips(49, 6, 3), KOY); p.cz([(66, -2), (58, -6), (54, -5)], 2.)
def ag(p, P, Q, n=9, w=2.2, r=AK, al=1., sark=.18):
    """P ve Q kenarları arasında gerili balık ağı"""
    P, Q = np.asarray(P, float), np.asarray(Q, float); U = np.linspace(0, 1, n); I = lambda A, u: np.stack([np.interp(u, np.linspace(0, 1, len(A)), A[:, j]) for j in (0, 1)], -1); A, B = I(P, U), I(Q, U); m = 7
    N_ = [[A[i]+(B[i]-A[i])*(j/m) for j in range(m+1)] for i in range(n)]
    for i in range(n-1):
        for j in range(m): a, b, c, d = N_[i][j], N_[i+1][j+1], N_[i+1][j], N_[i][j+1]; p.cz([tuple(a), tuple((a+b)/2+(0, -2)), tuple(b)], w, r, .9, .9, al=al*.85); p.cz([tuple(c), tuple((c+d)/2+(0, -2)), tuple(d)], w, r, .9, .9, al=al*.85)
    for E_ in (P, Q): p.cz([tuple(x) for x in E_], w*2, r, .8, .8, al=al)
def kup(p, u, v, s=1., al=1., muhur=1., rot=0.):
    with p.yer(u, v, s, rot), p.kat(al):
        g = egri([(-24, 0), (-52, 38), (-54, 78), (-30, 112), (-20, 126), (20, 126), (30, 112), (54, 78), (52, 38), (24, 0)], True); p.dol(g, ((-54, 60), (54, 74), R('8a3a1a'), R('d8843c')))
        with p.icinde(g): p.dol(egri([(22, 0), (60, 30), (60, 90), (26, 124), (44, 80), (42, 40)], True), SARI, .5, 5); p.dol(egri([(-30, 34), (-37, 66), (-26, 100), (-19, 104), (-26, 68), (-21, 36)], True), AK, .72, 4); [p.dol(elips(-46+j*13.5+6.7*(i % 2), 12+i*11.5, 4.2, 3.4), (AK, R('5a1e0c'))[(i+j) % 2], .20, 1.2) for i in range(10) for j in range(9)]          # dövme bakır: keskin parıltı, çekiç izleri
        [p.cz([(a*22, 119), (a*50, 122), (a*57, 101), (a*46, 90)], 6.5, R('d8843c'), .8, .8) for a in (-1, 1)]; p.cz([(-20, 122), (0, 119), (20, 122)], 5, R('ffc27a'), .8, .8)
        p.cz([(-50, 84), (0, 74), (52, 84)], 3); p.cz([(-52, 40), (0, 30), (52, 40)], 3); p.cz([(-52, 80), (0, 70), (53, 80)], 2, R('ffc27a'), .8, .8, al=.8); p.cz([(-51, 36), (0, 26), (51, 36)], 2, R('ffc27a'), .8, .8, al=.8); p.dol(egri([(-28, 124), (-25, 136), (25, 136), (28, 124)], True, .3), SARI)
        if muhur > 0: p.dol(egri([(-22, 136), (-20, 150), (0, 155), (20, 150), (22, 136)], True, .4), MERC, muhur); p.dol(egri([(0, 151), (7, 144), (0, 138), (-7, 144)], True, .3), SARI, muhur)
def satir(p, x0, x1, y, w=3.4, al=1., th=0, dolu=1.):
    """soyut el yazısı satırı: aralıklı, boyu değişen sözcük izleri (hiçbir alfabe değil). dolu 0..1: sağdan sola yazılan kısım"""
    g = np.random.default_rng(1000+th); x = x1; son = x1-(x1-x0)*dolu
    while x > x0+3:
        b = min(x-x0, g.uniform(9, 24)); a = max(x-b, son)
        if x > son+1.5: p.cz([(x, y), ((x*2+a)/3, y+w*.30), ((x+a*2)/3, y-w*.22), (a, y+w*.12)], w, R('5a2412'), .7, .5, al=al)
        x -= b+g.uniform(4.5, 7)
def kitap(p, u, v, s, t, cev, son=0., al=1.):
    """açık, ışıktan masal kitabı; sağdan sola: dolu sayfa sağda, yarım kalan solda. cev: çevrilen sayfa sayısı (sürekli); son 0..1: son sayfanın satırları belirir, yarım kalır"""
    with p.yer(u, v, s), p.kat(al):
        for a in (-1, 1): p.dol(egri([(0, -70), (a*60, -82), (a*132, -74), (a*138, 74), (a*62, 68), (0, 78)], True, .3), NARC); q = egri([(0, -60), (a*60, -72), (a*124, -64), (a*128, 80), (a*62, 72), (0, 84)], True, .3); p.dol(q, ((0, 0), (a*128, 0), SARI, AK))
        for a in (-1, 1):
            for i in range(9):
                y = 66-i*14; x0, x1 = (-114, -14) if a < 0 else (14, 114); w = 1.
                if a > 0 and i in (2, 3, 4): continue
                if a < 0 and son > 0: w = np.clip(son*8-i, 0, 1)*(1. if i < 6 else .46 if i == 6 else 0.)
                if w > .02: satir(p, x0, x1, y, 3.6, .9, i+20*(a > 0), w)
        q = egri([(22, 44), (64, 45), (106, 44), (108, 24), (106, 4), (64, 3), (22, 4), (20, 24)], True, .3); p.dol(q, LACI); p.dol(egri([(24, 17), (44, 21), (64, 17), (84, 21), (104, 17), (104, 7), (24, 7)], True, .3), TURK); p.dol(egri([(44, 21), (50, 11), (78, 11), (86, 23)], True, .3), MERC); p.dol(egri([(63, 23), (62, 41), (82, 25)], True, .3), AK); p.dol(elips(36, 35, 4), SARI); p.cz(q, 2.6, NARC, 1, 1)      # küçük resim: masal kitabı olduğu görülsün
        f = cev % 1
        if 0 < f < 1 and son <= 0:
            for d in (0., .33, .66): g = (f+d) % 1; c = -math.cos(math.pi*g); h = 20*math.sin(math.pi*g); q = egri([(0, -60), (c*60, -72+h*.7), (c*124, -64+h), (c*128, 80+h), (c*62, 72+h*.7), (0, 84)], True, .12); p.dol(q, ((0, 0), (c*128+.01, 0), AMB, AK), .9)
        p.cz([(0, 84), (0, 10), (0, -66)], 4)
def yaprak(p, x, y, s=1., rot=0., al=1., th=0, kiv=0.):
    with p.yer(x, y, s, rot), p.kat(al):
        k = math.cos(kiv); g = egri([(-34*k, -46), (0, -50), (35*k, -45), (32*k, 0), (35*k, 47), (2, 44), (-34*k, 48), (-31*k, 4)], True, .08); p.dol(g, ((-34, 0), (34, 10), SARI, AK))
        for i in range(6): satir(p, (-24+14*((i*7+th*3) % 5 == 0))*k, 24*k, 33-i*12.5, 2.8, .85, th*7+i)
def kutu(p, u, v, s=1., ac_=0., al=1., ciz=1.):
    """kütüphane kutusu, hafif yandan; ac_ 0..1 kapak kalkar. Etiketin üstü çizilidir"""
    with p.yer(u, v, s), p.kat(al):
        Y = 62; K = R('16344f')
        if ac_ > .01:                                                     # kapak arka kenardan menteşeli kalkar
            f = lambda q, r: (kar(q[0], r[0], ac_), kar(q[1], r[1]+0, ac_)+26*math.sin(math.pi*ac_)); A, B = f((-106, Y), (-66, Y+116)), f((106, Y), (142, Y+114)); p.dol(cok([(-80, Y+28), (130, Y+28), B, A]), ((0, Y+20), (0, Y+120), R('1c5a70'), TURK)); p.cz([A, B], 7, R('17506a'), .9, .9)
            p.dol(cok([(-104, Y-2), (104, Y-2), (126, Y+28), (-80, Y+28)]), K); p.dol(cok([(-104, Y-2), (104, Y-2), (126, Y+28), (-80, Y+28)]), SARI, .75*ac_, 9)
        else: p.dol(cok([(-106, Y), (106, Y), (130, Y+28), (-80, Y+28)]), ((-100, 0), (120, 0), TURK, R('6cc0b4')))
        p.dol(cok([(104, Y), (128, Y+27), (128, -34), (104, -60)]), K); p.dol(cok([(-104, Y), (104, Y), (104, -60), (-104, -60)]), ((-100, 0), (100, 0), LACI, TURK)); p.dol(cok([(-106, Y), (106, Y), (106, Y-13), (-106, Y-13)]), R('17506a')); [p.dol(cok([(a-7, Y+1), (a+7, Y+1), (a+7, Y-24), (a-7, Y-24)]), SARI) for a in (-70, 70)]
        p.dol(cok([(-48, 28), (47, 30), (46, -26), (-47, -27)]), AK); [p.cz([(-36, 16-i*14), (0, 17-i*14), (34-i*9, 16-i*14)], 3.4, R('5a2412'), .7, .7) for i in range(3)]; ciz > .03 and p.cz([(-52, 32), (-52+53*ciz, 32-32*ciz), (-52+106*ciz, 32-64*ciz)], 6, MERC, .7, .4, al=.9)
def hayvan(p, x, y, s, tur, t, al=1., ay=1, rk=None):
    """küçük, yürüyen dört ayaklı: 0 ceylan, 1 köpek, 2 katır"""
    r = rk or (AMB, KOY, NARC)[tur]; f = math.sin(t*6); b = (0, -3, 4)[tur]
    with p.yer(x, y, s, 0, ay), p.kat(al):
        for a, z in ((-13, f), (-9, -f), (11, -f), (15, f)): p.dol(uzuv([(a, 16), (a+z*2, 8), (a+z*5, 0)], [5.4, 4, 2.6], 8), r)
        p.dol(egri([(-19, 20), (-14, 27), (10, 26), (20, 25), (18, 14), (-14, 14)], True), r); p.dol(uzuv([(15, 22), (22, 32+b), (25, 38+b)], [9, 7, 6], 8), r); p.dol(uzuv([(24, 39+b), (34, 35+b)], [9, 5], 8), r)
        if tur == 0: p.cz([(24, 42), (20, 52), (25, 60)], 2.6, r, .8, .4)
        else: p.dol(uzuv([(22, 41+b), (19, 48+b+(4 if tur == 2 else -4))], [5, 2.5], 8), r)
        p.cz([(-18, 22), (-26, 24+4*f if tur == 1 else 14), (-29, 30+5*f if tur == 1 else 8)], 3., r, .8, .4)
class Isikla:
    """Tuval çizim dilini (fen, gun) Perde ışığına çevirir: boyanmış elin ışıktan ikizi"""
    def __init__(s, p, al=1.): s.p, s.a = p, al
    @contextmanager
    def yer(s, x=0, y=0, sc=1., rot=0., ayna=1):
        with s.p.yer(x, y, sc, rot, ayna): yield
    @contextmanager
    def icinde(s, q):
        with s.p.icinde(q): yield
    def dol(s, q, r, fen=.5, gun=.5, e=0., al=1.): s.p.dol(q, r, al*s.a)
    def isik(s, *a, **k): pass
    def ton(s, *a, **k): pass
    def cz(s, P, w=6., r=KOY, uc=.2, ucb=.2, fen=.3, gun=.4, kap=False, al=1.): s.p.cz(P, w, KOY, uc, ucb, kap, al*s.a)
