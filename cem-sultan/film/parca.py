"""Bütün filmin ortak parçaları: sayfa kamerası, kesilmiş kişiler, oyma diliyle çizilmiş nesneler, harita, terazi, kule."""
from pilot import *
CER = {5: (529, 343, 2283, 3312), 9: (558, 332, 2310, 3278), 23: (678, 391, 2432, 3378), 29: (622, 424, 2393, 3425), 31: (652, 423, 2422, 3494), 35: (717, 521, 2467, 3454), 37: (684, 436, 2452, 3388), 43: (683, 533, 2433, 3485), 45: (683, 468, 2441, 3476), 48: (0, 432, 1921, 3418), 50: (0, 317, 1974, 3330), 53: (692, 449, 2440, 3395), 57: (692, 466, 2443, 3412), 61: (633, 460, 2395, 3408), 63: (670, 380, 2440, 3387), 65: (675, 491, 2444, 3429), 68: (0, 408, 1891, 3402), 72: (0, 422, 1918, 3380), 75: (667, 462, 2435, 3409), 80: (5, 393, 1940, 3338), 83: (699, 466, 2455, 3407), 85: (683, 465, 2443, 3397), 89: (707, 460, 2445, 3382), 104: (0, 332, 1938, 3335), 109: (671, 360, 2427, 3359), 112: (1, 364, 1970, 3332), 115: (662, 388, 2427, 3385), 119: (622, 413, 2387, 3417), 122: (255, 298, 2014, 3342)}
_B = {}
def cek(F, t, n, K, acil=None, a=1., pay=30, r=0., X=960, Y=540, ton=1.05):
    """Sayfa kamerası. K: [(t, (sayfa x, sayfa y, büyütme), yumuşatma)]; o nokta ekranın (X,Y) yerine gelir."""
    kk = (n, tuple(k[1] for k in K), X, Y)
    if kk not in _B:
        x0, y0, x1, y1 = CER[n]; g = [(x-X/s-pay, y-Y/s-pay, x+(W-X)/s+pay, y+(H-Y)/s+pay) for _, (x, y, s), *_e in K]; c = (max(x0-6, int(min(q[0] for q in g))), max(y0-6, int(min(q[1] for q in g))), min(x1+8, int(max(q[2] for q in g))), min(y1+8, int(max(q[3] for q in g)))); s = max(k[1][2] for k in K); al = (c[2]-c[0])*(c[3]-c[1]); _B[kk] = blok(n, *c, min(3., max(1.2, s), math.sqrt(1.1e7/al)))
    p = _B[kk]; x, y, s = kf(t, K); return bas(F, p, MT(p, x, y, X, Y, s, r=r), a=a, acil=1. if acil is None else sg(t, acil-.18, acil+.28), ton=ton)
def ters(F):   # siyah zemin, beyaz çizgi
    g = cv2.cvtColor(np.clip(F, 0, 1).astype(f32), cv2.COLOR_BGR2GRAY)/.80; g = np.clip(g, 0, 1.1)[..., None]; F[:] = np.array((.045, .040, .044), f32)*g+KAGIT*f32(.96)*np.clip(1-g, 0, 1); return F
def tonla(F, k): F *= np.array(k[::-1], f32); return F                                  # k: r,g,b
TON = dict(B=(1, 1, 1), C=(.94, .975, 1.02), D=(.96, .955, .985), E=(1.0, .955, .90), F=(1.02, 1.0, .93), G=(.92, .93, .95), H=(1, 1, 1))
def cizgi(F, i, a=1., renk=MUR): i = i*f32(a) if a != 1 else i; carp(F, 1-i); F += cv2.merge([i*f32(c) for c in renk]); return F
def yumus(F, t, a, b, G):  # a–b arasında F'den G'ye
    u = io(sg(t, a, b)); return F*(1-u)+G*u if 0 < u < 1 else (G if u >= 1 else F)
def kara(F, t, a, b, c=9e9, d=9e9): u = sg(t, a, b)*(1-sg(t, c, d)); return F*(1-u) if u > 0 else F
# ── çizim tahtası ──
class T:
    def __init__(s, w, h, seed=1): s.i = np.zeros((h, w), f32); s.m = np.zeros((h, w), f32); s.r = random.Random(seed); s.w, s.h = w, h
    q = staticmethod(lambda p: [np.round(np.array(p, f32)*8).astype(np.int32)])
    def alan(s, p, k=7, dolu=0.): cv2.fillPoly(s.i, s.q(p), dolu, cv2.LINE_AA, 3); cv2.fillPoly(s.m, s.q(p), 1., cv2.LINE_AA, 3); k and cv2.polylines(s.i, s.q(p), True, 1., k, cv2.LINE_AA, 3); return s
    def cz(s, p, k=5, kap=False): cv2.polylines(s.i, s.q(p), kap, 1., k, cv2.LINE_AA, 3); return s
    def tara(s, p, aci, ara, k=3, bos=.12, sin=None):       # çokgenin içini oyma çizgileriyle tarar
        m = np.zeros_like(s.i); cv2.fillPoly(m, s.q(p), 1., cv2.LINE_AA, 3); L = np.zeros_like(s.i); q = np.array(p, f32); c = q.mean(0); R_ = float(np.hypot(*(q-c).T).max())+10; d = np.array((math.cos(aci), math.sin(aci))); n = np.array((-d[1], d[0]))
        for j in np.arange(-R_, R_, ara):
            x = -R_+s.r.uniform(0, 30)
            while x < R_: l = s.r.uniform(60, 220); a = c+n*(j+s.r.uniform(-1.2, 1.2))+d*x; b = c+n*(j+s.r.uniform(-1.2, 1.2))+d*(x+l); cv2.line(L, tuple(np.round(a).astype(int).tolist()), tuple(np.round(b).astype(int).tolist()), 1., k, cv2.LINE_AA); x += l+l*bos*s.r.uniform(.4, 2)
        np.maximum(s.i, L*m, out=s.i); return s
    def P(s, k=1.): return P(s.i, s.m, (0, 0), k)
def yum(p, n=3):   # köşeleri yuvarlar
    q = np.array(p, float)
    for _ in range(n): z = np.roll(q, -1, 0); q = np.stack([q*.78+z*.22, q*.22+z*.78], 1).reshape(-1, 2)
    return [tuple(v) for v in q]
def elips(cx, cy, a, b, n=40, a0=0, a1=2*math.pi): return [(cx+a*math.cos(a0+(a1-a0)*i/n), cy+b*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
@once
def kaftan():   # Sinan Bey'in kaftanı: üç benekli, geniş kollu; filmde iki kez döner
    s = T(1100, 1300, 4); g = [(380, 120), (470, 80), (630, 80), (720, 120), (800, 330), (840, 700), (900, 1220), (560, 1250), (200, 1220), (260, 700), (300, 330)]; sol = [(380, 120), (290, 160), (170, 420), (60, 760), (200, 830), (300, 560), (330, 330)]; sag = [(1100-x, y) for x, y in sol]
    for k in (sol, sag): s.alan(k, 9); s.tara(k, 1.9 if k is sol else 1.25, 22, 3)
    s.alan(g, 10); s.tara([(200, 1220), (260, 700), (300, 330), (350, 330), (330, 720), (300, 1220)], 1.62, 15, 4); s.tara([(900, 1220), (840, 700), (800, 330), (750, 330), (770, 720), (800, 1220)], 1.52, 15, 4)
    for x, y in ((420, 420), (420, 680), (400, 950), (690, 420), (690, 680), (710, 950), (120, 700), (985, 700), (225, 420), (880, 420)):
        for dx, dy in ((0, -30), (-30, 22), (30, 22)): cv2.circle(s.i, (x+dx, y+dy), 22, 0., -1, cv2.LINE_AA); cv2.circle(s.i, (x+dx, y+dy), 19, 1., 6, cv2.LINE_AA); cv2.circle(s.i, (x+dx+4, y+dy+3), 7, 1., -1, cv2.LINE_AA)
    s.alan([(470, 80), (630, 80), (590, 330), (585, 1246), (520, 1246), (515, 330)], 8); y = 380
    while y < 1230: s.cz([(520, y), (585, y+s.r.uniform(-4, 4))], 4); y += 17
    for k in ([(200, 1190), (560, 1222), (900, 1190)], [(75, 730), (212, 798)], [(1025, 730), (888, 798)]): s.cz(k, 7)
    return s.P()
@once
def pabuc():   # Oğuz çizilmez: kapının önünde bir çift küçük pabuç
    s = T(520, 300, 3)
    for ox, oy in ((150, 0), (0, 70)):
        g = [(40+ox, 120+oy), (70+ox, 70+oy), (130+ox, 66+oy), (170+ox, 110+oy), (250+ox, 128+oy), (310+ox, 118+oy), (336+ox, 80+oy), (344+ox, 112+oy), (320+ox, 168+oy), (260+ox, 190+oy), (70+ox, 190+oy), (42+ox, 170+oy)]; s.alan(yum(g, 2), 8); s.tara([(44+ox, 150+oy), (330+ox, 140+oy), (300+ox, 178+oy), (70+ox, 188+oy)], .05, 11, 4); s.alan([(66+ox, 84+oy), (100+ox, 96+oy), (150+ox, 98+oy), (134+ox, 68+oy), (76+ox, 68+oy)], 5, 1.); s.cz([(150+ox, 104+oy), (200+ox, 126+oy), (240+ox, 160+oy)], 5)
        for i in range(4): cv2.circle(s.i, (int(215+ox+i*22), int(146+oy-i*2)), 4, 1., -1, cv2.LINE_AA)
    return s.P()
@once
def oda():     # kemerli kapı, taş duvar, karo zemin (ekran boyu)
    s = T(W, H, 8); uf = 690
    for y in np.arange(20, uf-6, 26):
        x = -20
        while x < W: l = s.r.uniform(50, 230); s.cz([(x, y+s.r.uniform(-2, 2)), (x+l, y+s.r.uniform(-2, 2))], 3); x += l+s.r.uniform(16, 60)
    dis = [(690, uf), (690, 330)]+elips(960, 330, 270, 260, 40, math.pi, 2*math.pi)+[(1230, uf)]; ic = [(750, uf), (750, 340)]+elips(960, 340, 210, 205, 40, math.pi, 2*math.pi)+[(1170, uf)]; s.alan(dis, 11); s.alan(ic, 9, 1.)
    for i in range(23): a = math.pi+math.pi*i/22; s.cz([(960+214*math.cos(a), 340+209*math.sin(a)), (960+266*math.cos(a), 332+256*math.sin(a))], 5)
    for y in range(390, uf, 62): s.cz([(694, y), (746, y)], 5); s.cz([(1174, y), (1226, y)], 5)
    s.cz([(-5, uf), (W+5, uf)], 11)
    for i in range(-14, 15): s.cz([(960+i*70, uf), (960+i*330, H+40)], 5)
    for u in (.07, .17, .31, .5, .75, 1.05): y = uf+(H-uf)*u; s.cz([(-5, y+s.r.uniform(-2, 2)), (W/2, y+s.r.uniform(-3, 3)), (W+5, y)], 5)
    return P(s.i, None, (0, 0), 1.)
def odaF(t, z=1., cx=960, cy=560, pab=1., kapan=0., X=960, Y=560):
    F = zemin(t, 210); o = oda(); M = np.array(((z, 0, X-cx*z), (0, z, Y-cy*z)), f32); bas(F, o, M)
    if pab > 0: p = pabuc(); s = .62*z; x, y = X+(960-cx)*z, Y+(800-cy)*z; bas(F, p, np.array(((s, 0, x-255*s), (0, s, y-150*s)), f32), a=pab, golge=.5, off=(10, 8))
    return F
@once
def anahtar():
    s = T(1200, 420, 5); s.alan(elips(190, 210, 165, 165), 12); cv2.fillPoly(s.i, T.q(elips(190, 210, 96, 96)), 0, cv2.LINE_AA, 3); s.cz(elips(190, 210, 96, 96), 10); cv2.fillPoly(s.m, T.q(elips(190, 210, 92, 92)), 0, cv2.LINE_AA, 3); s.alan([(345, 182), (1130, 182), (1130, 240), (345, 240)], 11); s.alan([(345, 160), (400, 160), (400, 262), (345, 262)], 9); s.alan([(900, 240), (1100, 240), (1100, 390), (1050, 390), (1050, 330), (1015, 330), (1015, 390), (965, 390), (965, 320), (935, 320), (935, 390), (900, 390)], 10); s.tara([(400, 214), (1130, 214), (1130, 240), (400, 240)], .0, 9, 4); s.tara([(900, 250), (940, 250), (940, 390), (900, 390)], 1.57, 10, 4)
    for i in range(26): a = 2*math.pi*i/26; s.cz([(190+132*math.cos(a), 210+132*math.sin(a)), (190+158*math.cos(a), 210+158*math.sin(a))], 4)
    return s.P()
@once
def gul():
    s = T(300, 300, 6)
    for R_, n, f in ((128, 7, 0.), (92, 6, .4), (58, 5, .9), (28, 3, .2)):
        for i in range(n): a = f+2*math.pi*i/n; c = (150+R_*.52*math.cos(a), 150+R_*.52*math.sin(a)); s.alan([(c[0]+R_*.56*math.cos(a+u)*(1+.12*math.sin(3*u)), c[1]+R_*.56*math.sin(a+u)) for u in np.linspace(-1.9, 1.9, 18)]+[(150, 150)], 5); s.cz([(c[0]+R_*.40*math.cos(a+u), c[1]+R_*.40*math.sin(a+u)) for u in np.linspace(-1., 1., 10)], 3)
    cv2.circle(s.i, (150, 150), 9, 1., -1, cv2.LINE_AA); return s.P()
@once
def yaprak(): s = T(120, 120, 7); s.alan([(60, 12), (96, 40), (100, 78), (60, 108), (22, 80), (24, 42)], 5); s.cz([(60, 100), (60, 40)], 3); s.cz([(60, 80), (82, 56)], 3); s.cz([(60, 80), (38, 56)], 3); return s.P()
def satir(s, x0, x1, y, h=20, k=4):     # okunmayan işlek el yazısı: bağlı harfler, uzun çekişler, noktalar
    x = x0; r = s.r
    while x < x1-36:
        l = min(r.uniform(60, 150), x1-x); n = max(2, int(l/20)); q = [(x, y)]
        for j in range(n):
            a, b = x+l*j/n, x+l*(j+1)/n; t = r.random(); yk = h*(1.5 if t < .18 else .55 if t < .7 else -.75)
            q += [(lerp(a, b, u), y-yk*math.sin(u*math.pi)**(1.2 if yk > 0 else .9)+2*math.sin(j+u*3)) for u in (np.arange(1, 8)/8)]+[(b, y)]
            if r.random() < .35: [cv2.circle(s.i, (int(a+l/n*.5+d), int(y+(h*.95 if yk > 0 else -h*.75))), 4, 1., -1, cv2.LINE_AA) for d in ((0,) if r.random() < .6 else (-6, 6))]
        s.cz(q, k); r.random() < .3 and s.cz([(x+l, y), (x+l+10, y+h*.7), (x+l-16, y+h*1.05)], k); x += l+r.uniform(18, 30)
@once
def belge(sat=9, w=1000, h=1200, dip=True, seed=11):
    s = T(w, h, seed); g = [(30, 24)]+[(x, 24+s.r.uniform(-5, 5)) for x in range(90, w-60, 60)]+[(w-28, 30), (w-34, h-30)]+[(x, h-26+s.r.uniform(-6, 6)) for x in range(w-90, 60, -60)]+[(26, h-28)]; s.alan(g, 8); s.tara([(w-60, 40), (w-34, 40), (w-38, h-36), (w-64, h-36)], .1, 13, 3)
    for i in range(sat): satir(s, 110, w-120-(260 if i == sat-1 else s.r.uniform(0, 50)), 130+i*(h-260)/max(1, sat), 26)
    return s.P()
@once
def bosk(w=1100, h=800, seed=13): s = T(w, h, seed); g = [(30, 24)]+[(x, 26+s.r.uniform(-5, 5)) for x in range(90, w-60, 60)]+[(w-28, 30), (w-34, h-30)]+[(x, h-26+s.r.uniform(-6, 6)) for x in range(w-90, 60, -60)]+[(26, h-28)]; s.alan(g, 8); s.tara([(w-60, 40), (w-34, 40), (w-38, h-36), (w-64, h-36)], .1, 13, 3); s.tara([(34, h-60), (w-40, h-60), (w-40, h-32), (34, h-32)], 1.5, 14, 3); return s.P()
def sandikP():
    s = T(900, 700, 9); on = [(70, 260), (830, 260), (830, 640), (70, 640)]; s.alan(on, 11)
    for v in (.25, .5, .75): s.cz([(70, 260+380*v), (830, 260+380*v)], 5)
    s.tara([(80, 560), (820, 560), (820, 634), (80, 634)], .0, 12, 4)
    for v in range(4):
        for i in range(9): x = s.r.uniform(90, 720); y = 280+95*v+s.r.uniform(0, 60); s.cz([(x, y), (x+s.r.uniform(40, 120), y+s.r.uniform(-3, 3))], 3)
    for x in (170, 700): s.alan([(x, 256), (x+62, 256), (x+62, 644), (x, 644)], 8); [cv2.circle(s.i, (x+31, y), 8, 1., -1, cv2.LINE_AA) for y in range(290, 640, 58)]
    return s
@once
def sandik(): return sandikP().P()
@once
def kapak():
    s = T(900, 300, 10); g = [(60, 280), (70, 150), (130, 70), (450, 40), (770, 70), (830, 150), (840, 280)]; s.alan(g, 11); s.tara([(70, 200), (835, 200), (840, 270), (62, 270)], 0, 13, 4)
    for x in (170, 700): s.alan([(x, 74 if x == 170 else 72), (x+62, 62), (x+62, 282), (x, 282)], 8); [cv2.circle(s.i, (x+31, y), 8, 1., -1, cv2.LINE_AA) for y in range(100, 280, 52)]
    s.alan([(400, 210), (500, 210), (500, 330), (450, 350), (400, 330)], 8); return s.P()
@once
def tabut():
    s = T(1500, 560, 12); ust = [(140, 60), (1400, 40), (1470, 170), (60, 200)]; on = [(60, 200), (1470, 170), (1440, 470), (90, 510)]; s.alan(on, 11); s.alan(ust, 11); s.tara(ust, -.016, 20, 3, .3); s.tara([(80, 420), (1445, 385), (1440, 465), (90, 505)], -.02, 11, 4); s.tara([(70, 215), (1465, 185), (1455, 300), (74, 330)], -.02, 27, 3, .35)
    for u in (.2, .5, .8): x = lerp(60, 1470, u); s.alan([(lerp(140, 1400, u)-16, lerp(60, 40, u)), (lerp(140, 1400, u)+16, lerp(60, 40, u)), (x+18, lerp(200, 170, u)), (x+14, lerp(510, 470, u)), (x-18, lerp(510, 470, u)), (x-18, lerp(200, 170, u))], 6); [s.cz([(x-16, lerp(210, 180, u)+i*13), (x+14, lerp(210, 180, u)+i*13-8)], 3) for i in range(22)]
    return s.P()
@once
def mum():
    s = T(300, 900, 14); s.alan([(110, 330), (190, 326), (196, 800), (104, 800)], 9); s.tara([(160, 335), (190, 335), (194, 795), (164, 795)], .1, 12, 4); s.alan([(110, 330), (150, 312), (190, 326), (186, 372), (170, 352), (160, 420), (146, 356), (124, 364)], 7); s.alan(elips(150, 812, 128, 32), 9); s.cz([(150, 318), (152, 286)], 7); return s.P()
@once
def alev(): s = T(200, 300, 15); s.alan([(100, 20), (138, 110), (150, 190), (128, 258), (100, 272), (72, 258), (50, 190), (66, 110)], 7); s.cz([(100, 250), (92, 190), (102, 130)], 4); return s.P()
@once
def kadeh():
    s = T(420, 620, 16); s.alan([(110, 60), (310, 60), (290, 260), (250, 330), (170, 330), (130, 260)], 10); s.alan([(186, 330), (234, 330), (228, 480), (192, 480)], 8); s.alan(elips(210, 520, 120, 40), 9); s.alan(elips(210, 62, 100, 26), 8, 1.); s.tara([(240, 90), (302, 90), (284, 258), (244, 320)], 1.4, 13, 4); s.cz([(124, 190), (298, 190)], 6); s.cz([(128, 206), (296, 206)], 4); s.tara([(214, 335), (232, 335), (226, 478), (212, 478)], .1, 12, 3); return s.P()
@once
def fil():       # Mantegna'nın benzetmesi: ressamın defterinde fil
    s = T(1500, 1050, 17); s.alan(yum([(330, 330), (470, 210), (700, 160), (950, 170), (1160, 250), (1270, 400), (1290, 600), (1250, 700), (1260, 960), (1100, 965), (1090, 740), (850, 760), (640, 740), (630, 965), (470, 965), (460, 720), (360, 600)]), 11)
    s.alan(yum([(840, 750), (900, 750), (910, 930), (790, 935), (800, 760)]), 9); s.alan(yum([(140, 350), (230, 240), (350, 230), (430, 300), (440, 450), (380, 560), (300, 600), (270, 720), (260, 860), (200, 930), (130, 900), (150, 850), (195, 830), (190, 700), (180, 580), (130, 470)]), 11); s.alan(yum([(370, 250), (480, 230), (540, 330), (520, 480), (440, 540), (390, 450)]), 10); s.tara([(440, 260), (530, 330), (515, 470), (440, 530)], 1.2, 16, 4); s.tara([(1100, 260), (1280, 420), (1285, 640), (1180, 700)], 1.25, 17, 4); s.tara([(560, 650), (1200, 660), (1150, 740), (640, 735)], .02, 13, 4); s.tara([(200, 600), (270, 600), (255, 850), (205, 850)], .1, 15, 4); cv2.circle(s.i, (268, 372), 12, 1., -1, cv2.LINE_AA); s.cz([(236, 350), (270, 340), (300, 356)], 6); s.alan(yum([(210, 560), (110, 640), (40, 640), (110, 610), (190, 520)]), 8); s.cz([(1286, 470), (1360, 600), (1350, 760)], 10); s.cz([(1350, 760), (1335, 810)], 14)
    for a in (470, 1100): [s.cz([(a+20+i*36, 940), (a+34+i*36, 925), (a+48+i*36, 940)], 5) for i in range(4)]
    return s.P()
# ── kule: yedi kat, kesit ──
KAT = 300; KB = 560
@once
def kesit():
    s = T(1500, 7*KAT+420, 18); g = s.h-60; x0, x1 = 330, 1170
    s.alan([(x0-60, g), (x0-60, g-7*KAT), (x1+60, g-7*KAT), (x1+60, g)], 12)
    for y in range(int(g-7*KAT), int(g), 50):
        k = (y//50) % 2
        for a, b in ((x0-60, x0), (x1, x1+60)): s.cz([(a, y), (b, y)], 4); s.cz([(a+20+25*k, y), (a+20+25*k, y+50)], 4)
    for n in range(8): y = g-n*KAT; s.alan([(x0-(80 if n == 7 else 0), y-14), (x1+(80 if n == 7 else 0), y-14), (x1+(80 if n == 7 else 0), y+14), (x0-(80 if n == 7 else 0), y+14)], 7); s.tara([(x0, y-12), (x1, y-12), (x1, y+12), (x0, y+12)], 1.2, 20, 3)
    for n in range(7):         # merdiven: her katta yön değiştirir
        y = g-n*KAT-14; a, b = (x0+30, x0+330); N = 9
        for i in range(N): xa = a+(b-a)*i/N; ya = y-(KAT-28)*i/N; s.cz([(xa, ya), (xa, ya-(KAT-28)/N), (xa+(b-a)/N, ya-(KAT-28)/N)], 6)
        s.cz([(a+20, y), (b+10, y-(KAT-28)+20)], 5); s.alan([(x1, y-190), (x1+60, y-205), (x1+60, y-90), (x1, y-105)], 6)
    for i in range(7): x = x0-80+i*150; s.alan([(x, g-7*KAT-14), (x, g-7*KAT-100), (x+100, g-7*KAT-100), (x+100, g-7*KAT-14)], 8)
    s.cz([(0, g), (s.w, g)], 12); return s.P()
def kesit_yer(kat, u=0.): g = kesit().ink.shape[0]-60; return (330+30+300*u, g-kat*KAT-14-(KAT-28)*u)
# ── denizli geniş plan ──
@once
def deniz_ink(h=560, seed=2):
    r = np.random.default_rng(seed); i = np.zeros((h, W+400), f32)
    y = 6.
    while y < h:
        k = y/h; x = -r.uniform(0, 200)
        while x < W+400: l = r.uniform(60, 200)*(1+2.0*k); X = np.arange(x, x+l, 8); cv2.polylines(i, [np.stack([X, y+(2+9*k)*np.sin(X/(26+60*k)+y)+(1+3*k)*np.sin(X/(11+20*k))], 1).astype(np.int32)], False, 1., int(2+3*k), cv2.LINE_AA); x += l+r.uniform(8, 50)*(1+k)
        y += 9+20*k
    return i
def deniz(F, t, uf=560, hiz=14, a=1.):
    D = deniz_ink(); F[uf:] = kagit(30, 200, 1.0)[uf:]; n = H-uf; o = int(t*hiz) % 380; d = np.zeros((H, W), f32); q = D[:n, o:o+W]
    d[uf:uf+q.shape[0]] = q; cv2.line(d, (0, uf), (W, uf), 1., 6, cv2.LINE_AA); return cizgi(F, d, a)
def Zz(ox, oy, k, dx, L): return [(ox+(x-dx)/k, oy+y/k) for x, y in L]
GEMI = once(lambda: kes(63, Zz(650, 550, .7222, 0, [(55, 700), (60, 620), (90, 560), (150, 510), (175, 505), (170, 610), (250, 630), (398, 520), (430, 440), (430, 180), (440, 175), (540, 200), (600, 270), (670, 270), (680, 130), (645, 60), (772, 45), (745, 140), (850, 205), (840, 240), (990, 412), (965, 520), (930, 620), (960, 660), (1080, 540), (1095, 440), (1070, 380), (1108, 300), (1025, 255), (1160, 310), (1165, 360), (1198, 390), (1198, 605), (1258, 632), (1240, 760), (1210, 820), (1203, 960), (1172, 1055), (1140, 1120), (1130, 1185), (1050, 1220), (1000, 1335), (930, 1380), (700, 1415), (500, 1380), (400, 1310), (200, 1150), (80, 1110), (90, 1095), (225, 1118), (110, 900), (60, 760)]), 1.5, 4))
CEM119 = once(lambda: kes(119, Zz(1050, 1750, .6667, 0, [(100, 80), (150, 62), (200, 95), (258, 106), (268, 130), (292, 148), (283, 175), (292, 232), (298, 270), (262, 264), (287, 290), (285, 312), (322, 350), (330, 328), (355, 315), (380, 345), (367, 400), (385, 470), (378, 508), (342, 522), (335, 552), (302, 590), (332, 690), (348, 890), (333, 907), (328, 990), (378, 988), (382, 1030), (352, 1054), (290, 1058), (263, 907), (160, 907), (152, 1022), (120, 1037), (76, 985), (103, 900), (70, 880), (92, 760), (94, 600), (102, 505), (82, 440), (108, 345), (76, 300), (83, 270), (105, 242), (62, 215), (92, 160)]), 2.0, 4))
ELCI = once(lambda: kes(85, [(935, 1580), (1010, 1510), (1110, 1468), (1192, 1475), (1242, 1540), (1230, 1600), (1200, 1655), (1224, 1720), (1206, 1780), (1216, 1808), (1186, 1868), (1156, 1838), (1112, 1902), (1130, 1922), (1200, 1905), (1252, 1965), (1245, 1998), (1172, 2004), (1230, 2092), (1290, 2085), (1330, 2010), (1420, 1945), (1450, 1935), (1512, 1960), (1470, 2010), (1452, 2080), (1395, 2130), (1372, 2200), (1290, 2282), (1175, 2300), (1080, 2235), (1010, 2300), (965, 2330), (1040, 2465), (1050, 2520), (1130, 2830), (1118, 2888), (1060, 2925), (1110, 3090), (1260, 3190), (1250, 3240), (1180, 3252), (1040, 3170), (980, 2935), (742, 2955), (742, 2300), (712, 2205), (830, 1900), (905, 1740), (985, 1730), (945, 1680)], 2.0, 4))
MUHAF = once(lambda: kes(89, Zz(680, 900, .7561, 0, [(330, 580), (370, 550), (410, 526), (432, 540), (440, 590), (462, 620), (482, 660), (502, 690), (482, 700), (492, 722), (455, 745), (490, 760), (532, 800), (562, 880), (592, 1000), (572, 1052), (520, 1062), (540, 1100), (557, 1148), (522, 1130), (515, 1235), (505, 1400), (508, 1440), (548, 1650), (565, 1660), (530, 1672), (460, 1638), (512, 1668), (522, 1688), (400, 1692), (333, 1665), (328, 1640), (395, 1540), (398, 1500), (448, 1410), (440, 1244), (300, 1217), (323, 1080), (298, 1020), (298, 850), (318, 762), (338, 742), (313, 690), (318, 620)]), 1.8, 4))
CEM57T = once(lambda: kes(57, [(1868, 1745), (1880, 1692), (1955, 1690), (2040, 1635), (2092, 1610), (2098, 1660), (2078, 1765), (2060, 1800), (2066, 1850), (2110, 1900), (2150, 1960), (2168, 2130), (2165, 2260), (2140, 2320), (2150, 2560), (2170, 2700), (2160, 2935), (2040, 2948), (2050, 3010), (2095, 3070), (2060, 3110), (1975, 3080), (1960, 3180), (1950, 3240), (1850, 3260), (1828, 3225), (1890, 3130), (1895, 2945), (1745, 2905), (1712, 2860), (1740, 2500), (1770, 2380), (1750, 2310), (1790, 2290), (1790, 2210), (1755, 2110), (1690, 2060), (1690, 2020), (1760, 2025), (1810, 1960), (1840, 1900), (1815, 1880), (1868, 1810)], 2.0, 4))
TURK75 = once(lambda: kes(75, Zz(850, 1300, .9091, 0, [(95, 280), (130, 200), (190, 140), (270, 130), (302, 190), (300, 250), (340, 310), (325, 350), (348, 420), (300, 425), (330, 450), (370, 530), (412, 620), (380, 640), (355, 760), (330, 850), (350, 900), (380, 960), (480, 1290), (430, 1320), (435, 1385), (400, 1395), (440, 1550), (490, 1620), (480, 1640), (385, 1620), (330, 1450), (180, 1450), (190, 1590), (160, 1640), (85, 1570), (90, 1515), (105, 1450), (30, 1400), (60, 1050), (75, 920), (45, 700), (30, 500), (50, 400), (120, 360)]), 1.8, 4))
# Bayezid haberi alırken arkadan: gövde ve iki kol (37. sayfa)
SR = [(1155, 2070), (1190, 2000), (1290, 1935), (1312, 1935), (1400, 1965), (1442, 2020), (1430, 2100), (1400, 2150), (1430, 2230), (1440, 2300), (1420, 2560), (1445, 2700), (1470, 2900), (1180, 2900), (1190, 2700), (1165, 2560), (1150, 2390), (1140, 2320), (1200, 2230), (1185, 2135), (1165, 2130)]
SIRT = once(lambda: kes(37, SR, 3.0, 4)); KOLS = once(lambda: kes(37, [(1000, 2085), (1040, 2065), (1110, 2110), (1190, 2145), (1200, 2230), (1165, 2290), (1060, 2280), (1000, 2240)], 3.0, 4)); KOLD = once(lambda: kes(37, [(1410, 2160), (1500, 2075), (1510, 2030), (1545, 2020), (1560, 1960), (1612, 1935), (1622, 1960), (1590, 2000), (1572, 2050), (1575, 2130), (1550, 2230), (1480, 2300), (1430, 2290)], 3.0, 4))
ANNE = once(lambda: kes(109, [(1300, 2430), (1312, 2385), (1345, 2356), (1390, 2348), (1432, 2372), (1456, 2425), (1456, 2480), (1440, 2520), (1450, 2580), (1458, 2650), (1440, 2690), (1390, 2690), (1330, 2690), (1300, 2640), (1262, 2590), (1240, 2530), (1300, 2480)], 5.0, 3))
SARIK = once(lambda: kes(72, [(900+x/1.0588, 1050+y/1.0588) for x, y in [(290, 90), (335, 53), (387, 63), (457, 183), (503, 208), (473, 272), (447, 292), (424, 264), (350, 256), (285, 266), (262, 262), (238, 222), (232, 180)]], 3.0, 3))
# ── harita ──
import base64
class Harita:
    def __init__(s, lon=(-6, 44), lat=(28, 53), w=4200):
        s.lon, s.lat = lon, lat; s.w = w; my = lambda f: math.log(math.tan(math.pi/4+math.radians(f)/2)); s.my = my; s.k = w/math.radians(lon[1]-lon[0]); s.h = int((my(lat[1])-my(lat[0]))*s.k); J = json.load(open(KOK+'/harita/package/land-50m.json')); sc, tr = J['transform']['scale'], J['transform']['translate']; arc = []
        for a in J['arcs']: q = np.cumsum(np.array(a, float), 0); arc.append(q*sc+tr)
        m = np.zeros((s.h, w), np.uint8); H_ = []
        for g in J['objects']['land']['geometries']:
            for pol in (g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]):
                R_ = []
                for ring in pol: R_.append(np.concatenate([arc[i] if i >= 0 else arc[~i][::-1] for i in ring]))
                if R_[0][:, 0].max() < lon[0] or R_[0][:, 0].min() > lon[1]: continue
                H_ += [np.round([s.xy(x, max(-80, min(84, y))) for x, y in r]).astype(np.int32) for r in R_]
        cv2.fillPoly(m, H_, 255, cv2.LINE_AA); s.kara = m; i = np.zeros((s.h, w), f32); r = np.random.default_rng(4); y = 4.
        while y < s.h:
            x = -r.uniform(0, 100)
            while x < w: l = r.uniform(40, 170); X = np.arange(x, x+l, 7); cv2.polylines(i, [np.stack([X, y+3*np.sin(X/21+y)], 1).astype(np.int32)], False, 1., 3, cv2.LINE_AA); x += l+r.uniform(8, 40)
            y += 15
        i *= 1-m.astype(f32)/255; e = cv2.dilate(m, np.ones((5, 5), np.uint8))-cv2.erode(m, np.ones((3, 3), np.uint8)); ic = cv2.distanceTransform((m > 127).astype(np.uint8), cv2.DIST_L2, 3); t = np.zeros_like(i)
        for y in range(0, s.h, 9): cv2.line(t, (0, y), (w, y+int(r.integers(-3, 4))), 1., 2, cv2.LINE_AA)
        i = np.maximum(np.maximum(i, e.astype(f32)/255), t*(ic > 0)*(ic < 14+10*cv2.resize(r.random((s.h//30, w//30)).astype(f32), (w, s.h)))); s.p = P(cv2.GaussianBlur(i, (0, 0), .8), None, (0, 0), 1.)
    def xy(s, lon, lat): return ((math.radians(lon-s.lon[0]))*s.k, (s.my(s.lat[1])-s.my(lat))*s.k)
HAR = once(Harita)
YER = dict(istanbul=(28.97, 41.01), edirne=(26.55, 41.67), bursa=(29.06, 40.19), rodos=(28.22, 36.44), fransa=(1.75, 45.95), roma=(12.45, 41.9), napoli=(14.25, 40.84), kahire=(31.24, 30.04), macar=(19.05, 47.5), amasya=(35.83, 40.65), konya=(32.48, 37.87), nis=(7.27, 43.7))
def hrt(F, t, K, **kw):   # K: [(t, (lon, lat, büyütme))]
    h = HAR(); lon, lat, z = kf(t, K); x, y = h.xy(lon, lat); M = np.array(((z, 0, 960-x*z), (0, z, 540-y*z)), f32); bas(F, h.p, M); return lambda ad: tuple(M@np.array((*h.xy(*(YER[ad] if isinstance(ad, str) else ad)), 1)))
def yol(F, pts, u, renk=MUR, k=9, kesik=26, a=1.):   # kesik çizgili yol; u: ne kadarı çizildi
    q = np.array(pts, float); d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))]); L = d[-1]*u; i = np.zeros((H, W), f32); f = lambda s: (np.interp(s, d, q[:, 0]), np.interp(s, d, q[:, 1])); s = 0
    while s < L: e = min(L, s+kesik); A_, B_ = f(s), f(e); cv2.line(i, tuple(int(v) for v in A_), tuple(int(v) for v in B_), 1., k, cv2.LINE_AA); s += kesik*1.65
    cizgi(F, i, a, renk); return f(L)
def egri(A_, B_, k=.18, n=30): a, b = np.array(A_, float), np.array(B_, float); d = b-a; m = (a+b)/2+np.array((d[1], -d[0]))*k; return [tuple((1-u)**2*a+2*u*(1-u)*m+u*u*b) for u in np.linspace(0, 1, n)]
def nokta(F, p, a=1., r=15): i = np.zeros((H, W), f32); cv2.circle(i, (int(p[0]), int(p[1])), r, 1., -1, cv2.LINE_AA); return cizgi(F, i, a)
ad_ = lambda F, s, p, a=1., b=64, dy=-58: yazi(F, s, p[0], p[1]+dy, b, 'bebas', a, serit=True)
# ── terazi ──
def terazi(F, t, egim, cx=960, cy=250, L=560, ip=330, a=1.):
    """eğim >0: sağ kefe ağır. Döndürür: sol ve sağ kefe ortası"""
    i = np.zeros((H, W), f32); m = np.zeros((H, W), f32); c, n = math.cos(egim), math.sin(egim); A_ = (cx-L*c, cy-L*n); B_ = (cx+L*c, cy+L*n); I = lambda p: (int(round(p[0])), int(round(p[1])))
    cv2.fillPoly(m, [np.array([I((cx-22, cy)), I((cx+22, cy)), I((cx+34, H+20)), I((cx-34, H+20))])], 1., cv2.LINE_AA); cv2.polylines(i, [np.array([I((cx-22, cy)), I((cx+22, cy)), I((cx+34, H+20)), I((cx-34, H+20))])], True, 1., 9, cv2.LINE_AA)
    for y in range(int(cy)+20, H, 15): cv2.line(i, (cx+2, y), (cx+20+int((y-cy)*.012), y+3), 1., 4, cv2.LINE_AA)
    d = np.array((-n, c)); k = np.array([np.array(A_)-d*9, np.array((cx, cy))-d*30, np.array(B_)-d*9, np.array(B_)+d*9, np.array((cx, cy))+d*20, np.array(A_)+d*9]); cv2.fillPoly(i, [k.astype(np.int32)], 0.); cv2.fillPoly(m, [k.astype(np.int32)], 1., cv2.LINE_AA); cv2.polylines(i, [k.astype(np.int32)], True, 1., 8, cv2.LINE_AA)
    for j in range(60): u = -1+2*(j+.5)/60; q = np.array((cx, cy))+np.array((c, n))*L*u; cv2.line(i, I(q+d*2), I(q+d*(17-9*abs(u))), 1., 3, cv2.LINE_AA)
    cv2.circle(i, (cx, int(cy)), 26, 0., -1); cv2.circle(m, (cx, int(cy)), 28, 1., -1); cv2.circle(i, (cx, int(cy)), 26, 1., 8, cv2.LINE_AA); U = []
    for q in (A_, B_):
        x, y = q[0], q[1]+ip; U.append((x, y))
        for dx in (-205, 205): cv2.line(i, I(q), I((x+dx, y)), 1., 6, cv2.LINE_AA)
        g = np.array(elips(x, y, 235, 74, 30, 0, math.pi)).astype(np.int32); cv2.fillPoly(i, [g], 0.); cv2.fillPoly(m, [g], 1., cv2.LINE_AA); cv2.polylines(i, [g], True, 1., 9, cv2.LINE_AA)
        for j in range(26): u = -1+2*(j+.5)/26; cv2.line(i, I((x+225*u, y+8)), I((x+205*u, y+68*math.sqrt(1-u*u))), 1., 3, cv2.LINE_AA)
    if a != 1: i *= a; m *= a
    carp(F, 1-m); F += carp(kagit(10, 10, 1.05).copy(), m); cizgi(F, i); return U
def kefe_altin(F, x, y, n, tum=90, s=.30, seed=5, dus=None):   # kefenin üstünde altın yığını: ilk n para
    for yy_, xx_, e, q, p, k in yigin(tum, 0, 0, 92, 190, seed):
        v = n-k*tum
        if v <= 0: continue
        h = (1-min(1, v/3.))**2*420 if dus else 0; koy(F, SIK, x+xx_, y+min(yy_, 4)-10-h, s, rot=q, sy=e, par=p, golge=.35, off=(4, 6))
def buyuk(F, s, t, t0, y=300, b=150, x=960, ad='bebas', a=1., t1=9e9, renk=(30, 20, 14), serit=False): return yazi(F, s, x, y, b, ad, sg(t, t0, t0+.18)*(1-sg(t, t1-.2, t1))*a, renk, serit=serit)
def satirlar(F, t, L, x=960, b=78, renk=(30, 20, 14), hiza='m', serit=False):   # L: [(metin, y, giriş)]
    for s, y, a in L: yazi(F, s, x, y+16*(1-ou(sg(t, a, a+.4))), b, 'serif', sg(t, a, a+.3), renk, hiza, serit)
    return F
def gorsel_govde(F, p, X, Y, s, dx, dy, r=0., sx=1, a=1., **k): return bas(F, p, MT(p, dx, dy, X, Y, s, r=r, sx=sx), a=a, **k)
KREM = (240, 226, 196)

TURBAN = once(lambda: kes(85, [(935, 1590), (960, 1540), (1010, 1505), (1110, 1466), (1192, 1475), (1244, 1540), (1230, 1600), (1200, 1655), (1140, 1690), (1080, 1720), (985, 1735), (945, 1680)], 3.0, 3))
def sah(t, n, K, acil=None, isk=None, a=1., dx=0, kay=True, **kw):
    F = zemin(t, dx); cek(F, t, n, K, acil=acil, a=a, **kw); F = kaynat(F, t) if kay else F; return isik(F, *(isk or (960, 480, .72, .62)))
KOLUST = once(lambda: kes(37, [(1410, 2165), (1470, 2110), (1525, 2078), (1575, 2105), (1578, 2150), (1550, 2230), (1480, 2300), (1430, 2290)], 3.0, 4)); KOLALT = once(lambda: kes(37, [(1505, 2110), (1500, 2075), (1510, 2030), (1545, 2020), (1560, 1960), (1612, 1935), (1624, 1960), (1590, 2000), (1572, 2050), (1578, 2125), (1545, 2140)], 3.0, 4))
def bayezid_arka(F, X, Y, s, kol=0., bas_=0.):   # kol 0: yanda, 1: iki el başında (dirsekler dışarıda)
    b, h, u, d = SIRT(), TURBAN(), KOLUST(), KOLALT(); E = lambda x, y: (X+(x-1300)*s, Y+(y-2300)*s); M = lambda p, dx, dy, q, rr=0., sx=1, k=1.: MT(p, dx, dy, *q, s*k, r=rr, sx=sx)
    bas(F, b, M(b, 1300, 2300, E(1300, 2300)), golge=.5, off=(16, 20)); bas(F, h, M(h, 1090, 1600, E(1300, 2050+bas_), -.12, k=1.02), golge=.35); ru, rd = lerp(2.15, .50, kol), lerp(2.25, -1.12, kol)
    for yn in (-1, 1):
        om = (1300+yn*132, 2242); L = 178*1.08; a = -1.07+ru; di = (om[0]+yn*L*math.cos(a), om[1]+L*math.sin(a)); bas(F, u, M(u, 1450, 2262, E(*om), yn*ru, yn, 1.08), golge=.35); bas(F, d, M(d, 1540, 2108, E(*di), yn*rd, yn, 1.10), golge=.45, off=(8, 10))
    return F
KURSUN = R.__new__(R); _g = MUH.c.mean(axis=2, keepdims=True); KURSUN.a, KURSUN.c, KURSUN.w, KURSUN.h = MUH.a, (_g*np.array((1.15, 1.25, 1.35), f32)*1.25).astype(f32), MUH.w, MUH.h
KUL = {'a': once(lambda: kes(68, [(262, 640), (290, 590), (360, 565), (430, 590), (462, 640), (445, 720), (445, 1045), (285, 1045), (285, 720)], 2.2, 4)), 'b': once(lambda: kes(68, [(992, 1000), (1020, 950), (1070, 930), (1130, 955), (1148, 1005), (1135, 1050), (1135, 1385), (1010, 1385), (1010, 1050)], 2.4, 4)), 'c': once(lambda: kes(23, [(1614, 855), (1826, 855), (1826, 960), (1800, 965), (1800, 1455), (1640, 1455), (1640, 965), (1614, 960)], 2.0, 4)), 'd': once(lambda: kes(23, [(2150, 850), (2190, 790), (2260, 760), (2330, 790), (2362, 850), (2350, 920), (2350, 1420), (2170, 1420), (2170, 920)], 2.0, 4))}
KULK = dict(a=(365, 1045, 480), b=(1072, 1385, 455), c=(1720, 1455, 600), d=(2260, 1420, 660))   # taban ortası, yükseklik
def kuleler(F, L, a=1.):  # L: [(ad, X, Y, ekran yüksekliği)]
    for k, X, Y, h in L: p = KUL[k](); q = KULK[k]; bas(F, p, MT(p, q[0], q[1], X, Y, h/q[2]), a=a, golge=.4)
    return F
def kuleM(cx, cy, z): return np.array(((z, 0, 960-cx*z), (0, z, 540-cy*z)), f32)
def kule_ic(F, t, cx, cy, z, cem=3, sinan=None, bekci=True, no=(), ust=None, altbekci=0.):   # kesit; cx,cy: kesit pikseli
    p = kesit(); M = kuleM(cx, cy, z); Q = P(p.ink, p.mask, p.o, p.k)
    if ust is not None: y = int(cl(ust, 0, 1)*p.ink.shape[0]); Q.ink = p.ink.copy(); Q.ink[:p.ink.shape[0]-y] = 0; Q.mask = p.mask.copy(); Q.mask[:p.ink.shape[0]-y] = 0
    bas(F, Q, M, golge=.45); E = lambda x, y: (M[0, 0]*x+M[0, 2], M[1, 1]*y+M[1, 2]); g = p.ink.shape[0]-60
    def kisi(q, dx, dy, x, y, h, H_, sx=1, r=0.): X, Y = E(x, y); s = h*z/H_; (-200 < X < W+200 and -300 < Y < H+500) and bas(F, q, MT(q, dx, dy, X, Y, s, sx=sx, r=r), golge=.4, off=(6, 6))
    if bekci and ust is None:
        for x, sx in ((440, 1), (1010, -1)): kisi(MUHAF(), 1230, 3150, x, g-7*KAT-14, 250, 1600, sx)
    if cem is not None: kisi(CEM57T(), 1950, 3230, 960, g-cem*KAT-14, 245, 1640)
    if altbekci: kisi(MUHAF(), 1230, 3150, 1330, g, 250, 1600, -1, .05*math.sin(t*6)*altbekci)
    if sinan is not None: k = int(min(6, math.floor(sinan))); x, y = kesit_yer(k, sinan-k); kisi(TURK75(), 1100, 3080, x+20, y, 225, 1780, 1, .05*math.sin(t*11))
    for n, a in no: X, Y = E(740, g-n*KAT-150); yazi(F, str(n+1), X, Y, int(150*z/ .6) if False else 120, 'bebas', a)
    return F
def mektupM(X, Y, s, r=-.045): c, n = math.cos(r)*s, math.sin(r)*s; return np.array(((c, -n, X-c*540+n*360), (n, c, Y-n*540-c*360)), f32)
@once
def muh_yari():   # ortadan kırılmış mühür
    r = random.Random(5); y = np.arange(MUH.h); k = np.interp(y, np.linspace(0, MUH.h, 15), [MUH.w/2+r.uniform(-34, 34) for _ in range(15)]).astype(f32)[:, None]; x = np.arange(MUH.w, dtype=f32)[None]; m = np.clip(k-x+.5, 0, 1); L = []
    for q in (m, 1-m): z = R.__new__(R); z.a = MUH.a*q; z.c = MUH.c*q[..., None]; z.w, z.h = MUH.w, MUH.h; L.append(z)
    return L
def uzak_kule(F, t, cx=1400, uf=560, s=.16): p = TEPE(); bas(F, p, MT(p, 1190, 3286, cx, uf+22, s*1.9, sy=.55), golge=0); return kuleler(F, [('c', cx+10, uf-40*s/.16*.55, 210*s/.16)])

CEM72B = once(lambda: kes(72, Zz(900, 1050, 1.0588, 0, [(290, 90), (335, 53), (387, 63), (457, 183), (503, 208), (473, 272), (447, 292), (442, 350), (428, 382), (482, 430), (532, 540), (578, 640), (584, 700), (562, 738), (470, 738), (382, 770), (372, 812), (290, 822), (260, 797), (185, 777), (88, 692), (78, 640), (113, 530), (178, 400), (248, 343), (300, 343), (268, 300), (283, 265), (238, 222), (232, 180)]), 2.6, 3))
KASE = once(lambda: kes(72, Zz(900, 1050, 1.0588, 0, [(286, 922), (340, 930), (420, 903), (530, 903), (613, 935), (613, 982), (587, 1020), (606, 1060), (592, 1088), (480, 1102), (368, 1072), (338, 1056), (350, 1010), (328, 970), (335, 947)]), 2.4, 3))
SAPKA = once(lambda: kes(115, [(674, 1470), (702, 1448), (778, 1440), (790, 1412), (850, 1398), (920, 1413), (928, 1448), (990, 1458), (1012, 1474), (962, 1496), (850, 1507), (720, 1497)], 4.0, 3))
PAPA = once(lambda: kes(119, [(1395, 1180), (1410, 960), (1500, 830), (1540, 770), (1590, 830), (1680, 960), (1680, 1090), (1660, 1180), (1700, 1330), (1760, 1500), (1880, 1640), (1890, 1760), (1850, 1980), (1600, 1960), (1540, 2000), (1440, 1880), (1180, 1850), (1160, 1640), (1260, 1510), (1330, 1330)], 2.0, 4))
@once
def tahtS():   # taht: arkalık, minder, etek, basamak
    s = T(1100, 1500, 31); s.alan([(200, 120), (900, 120), (900, 1100), (200, 1100)], 11); s.tara([(240, 180), (860, 180), (860, 1060), (240, 1060)], 1.57, 20, 3, .2); s.cz([(240, 160), (860, 160), (860, 1090), (240, 1090)], 7, True)
    for x in (200, 900): s.alan([(x-34, 60), (x+34, 60), (x+34, 1300), (x-34, 1300)], 9); s.alan(elips(x, 34, 40, 34), 8); s.tara([(x+4, 70), (x+30, 70), (x+30, 1290), (x+4, 1290)], 0, 15, 4)
    s.alan([(60, 1300), (1040, 1300), (1090, 1400), (10, 1400)], 10); s.alan([(10, 1400), (1090, 1400), (1090, 1480), (10, 1480)], 10); s.tara([(20, 1410), (1080, 1410), (1080, 1470), (20, 1470)], 1.57, 16, 4)
    e = [(300, 860), (800, 860), (860, 1100), (900, 1330), (560, 1360), (200, 1330), (240, 1100)]; s.alan(e, 10); r = s.r
    for u in (.08, .2, .34, .47, .6, .74, .9): s.cz([(lerp(310, 790, u), 900), (lerp(250, 850, u)+r.uniform(-14, 14), 1110), (lerp(215, 885, u), 1335)], 6); s.tara([(lerp(310, 790, u)+4, 930), (lerp(310, 790, u)+22, 930), (lerp(215, 885, u)+44, 1330), (lerp(215, 885, u)+6, 1330)], .1, 18, 3)
    return s.P()
def tahtta(F, X, Y, s, a=1.):   # Cem tahtta; (X,Y): basamağın alt ortası
    p = tahtS(); bas(F, p, np.array(((s, 0, X-550*s), (0, s, Y-1480*s)), f32), a=a, golge=.4); q = CEM72B(); bas(F, q, MT(q, 1212, 1830, X, Y-(1480-985)*s, 1.02*s), a=a, golge=.3); return F
def tas(F, uf, t=0):  # sade salon: duvar çizgileri ve karo
    o = oda(); k = P(o.ink.copy(), None, (0, 0), 1.); k.ink[:690, 640:1280] = o.ink[:690, 0:640]; z = max(1.02, (H-uf)/388); bas(F, k, np.array(((z, 0, 960-960*z), (0, z, uf-690*z)), f32), a=.8); return F

ELBAS = once(lambda: kes(85, [(935, 1580), (1010, 1510), (1110, 1468), (1192, 1475), (1242, 1540), (1230, 1600), (1200, 1655), (1224, 1720), (1206, 1780), (1216, 1808), (1186, 1868), (1156, 1838), (1112, 1890), (1122, 1960), (1140, 2150), (760, 2150), (742, 2160), (830, 1900), (905, 1740), (985, 1730), (945, 1680)], 3.0, 4))
ELEL = once(lambda: kes(85, [(1230, 2092), (1290, 2085), (1330, 2010), (1420, 1945), (1450, 1935), (1512, 1960), (1470, 2010), (1452, 2080), (1395, 2130), (1372, 2200), (1290, 2282), (1200, 2240)], 3.0, 4))

SULEY = once(lambda: kes(75, [(1200+x/.8533, 950+y/.8533) for x, y in [(238, 367), (223, 310), (243, 260), (268, 180), (273, 130), (264, 105), (290, 92), (314, 110), (322, 150), (352, 200), (412, 250), (438, 290), (433, 340), (424, 385), (488, 455), (517, 540), (527, 640), (527, 720), (503, 800), (503, 893), (472, 872), (492, 1000), (522, 1150), (517, 1250), (492, 1372), (467, 1387), (472, 1440), (522, 1500), (533, 1553), (478, 1553), (440, 1492), (403, 1492), (398, 1388), (332, 1388), (327, 1503), (272, 1542), (213, 1562), (198, 1522), (223, 1480), (273, 1440), (268, 1388), (188, 1378), (163, 1312), (188, 1130), (198, 1010), (188, 920), (208, 850), (148, 800), (113, 720), (103, 630), (128, 580), (213, 500), (207, 455), (253, 385)]], 2.4, 4))

@once
def yastik():   # yastık ve yorgan
    t = T(900, 620, 51); t.alan(yum([(60, 60), (520, 40), (560, 200), (530, 330), (80, 340), (40, 200)], 2), 9); t.tara([(70, 260), (530, 250), (510, 325), (90, 332)], -.02, 13, 4); [t.cz([(x, y), (x+dx, y+dy)], 6) for x, y, dx, dy in ((62, 66, -34, -26), (522, 48, 34, -26), (80, 336, -36, 24))]; return t.P()
@once
def yorgan():
    t = T(900, 620, 52); g = yum([(420, 150), (880, 130), (890, 560), (380, 590), (400, 380)], 2); t.alan(g, 9); t.tara([(400, 470), (885, 440), (885, 555), (390, 585)], -.04, 14, 4)
    for k in range(5): t.cz([(440+k*92, 160+6*k), (430+k*96, 340), (452+k*92, 560)], 4)
    t.cz([(420, 180), (640, 172), (880, 160)], 6); return t.P()
def kapali_kafa():
    p = cem_goz(0, 0, 1.); Z = yum([(900+x/1.0588, 1050+y/1.0588) for x, y in [(290, 90), (335, 53), (387, 63), (457, 183), (503, 208), (473, 272), (447, 292), (442, 350), (428, 382), (380, 420), (330, 400), (300, 343), (268, 300), (283, 265), (238, 222), (232, 180)]], 2); m = np.zeros(p.ink.shape, np.uint8); cv2.fillPoly(m, [np.array([p.yer(*z) for z in Z]).astype(np.int32)], 255, cv2.LINE_AA); return P(p.ink*(m.astype(f32)/255), cv2.GaussianBlur(cv2.dilate(m, np.ones((13, 13), np.uint8)).astype(f32)/255, (0, 0), 1.2), p.o, p.k)
KKAFA = once(kapali_kafa)
def uyuyan(F, X, Y, s, a=1.): bas(F, yastik(), MT(yastik(), 450, 310, X, Y, s), a=a, golge=.35); bas(F, KKAFA(), MT(KKAFA(), 1262, 1290, X-140*s, Y-120*s, s*1.55, r=-.95), a=a, golge=.35); return bas(F, yorgan(), MT(yorgan(), 450, 310, X, Y, s), a=a, golge=.35)
SEHIR = once(lambda: kes(68, [(172, 900), (315, 896), (315, 590), (360, 560), (430, 585), (462, 640), (450, 915), (690, 990), (985, 1160), (1040, 1185), (1040, 1070), (1010, 1050), (1022, 960), (1088, 935), (1155, 955), (1172, 1040), (1152, 1070), (1150, 1370), (1090, 1420), (895, 1595), (870, 1640), (780, 1650), (510, 1640), (505, 1680), (400, 1690), (355, 1660), (172, 1640)], 2.0, 4))
def sehir(F, X, Y, s, sx=1): p = SEHIR(); return bas(F, p, MT(p, 660, 1650, X, Y, s, sx=sx), golge=.4)
@once
def GEMI2():   # bayraklarındaki haç silinmiş gemi: tabutu getiren
    g = GEMI(); q = P(g.ink.copy(), g.mask, g.o, g.k)
    for b in ([(1262, 850), (1400, 835), (1415, 1010), (1275, 1040)], [(2140, 1150), (2270, 1150), (2270, 1290), (2145, 1290)]): cv2.fillPoly(q.ink, [np.array([q.yer(*z) for z in b]).astype(np.int32)], 0, cv2.LINE_AA)
    return q
def elci_atli(F, X, Y, s, t, dur=0.):   # papanın elçisi: geniş şapkalı atlı
    f = t*13*(1-dur); q = ATLI(); r = .07*math.sin(f+.6)*(1-dur)-.10*dur; M = MT(q, 900, 2700, X, Y-abs(math.sin(f))*46*s*(1-dur), s, r=r); bas(F, q, M, golge=.6, off=(14, 20), ton=1.16); h = SAPKA(); v = M@np.array((*q.yer(822, 2140), 1), f32); return bas(F, h, MT(h, 842, 1480, v[0], v[1]+26*s, s*1.0, r=r-.05), golge=.5, off=(6, 8), ton=1.16)
