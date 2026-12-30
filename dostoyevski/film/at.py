"""Atlar: yandan, sağa bakar. Gövde dolgulu kumaş, yele ve kuyruk iplik."""
from uyum import *
from uyum import _r
DORU, KIR, YAGIZ, AL, KULA = rgb('7a4426'), rgb('c9c2b4'), rgb('2c2530'), rgb('a5532a'), rgb('c09458')
def bacak(b, P, W_, col, toyn=SIYAH, h=5., seki=None):
    Q = ornek(P, 22); u = np.linspace(0, 1, 22); w = np.interp(u, np.linspace(0, 1, len(W_)), W_); g = skia.Path(serit(Q, w)); g = skia.Op(g, daire(Q[0][0], Q[0][1], w[0]*.52, w[0]*.62), skia.PathOp.kUnion_PathOp) or g; b.parca(g, col, 'kadife', h, 26, 8, ton=(Q[8][0], Q[8][1], Q[0][0], Q[0][1]-w[0]*.4, kar(col, (255, 226, 190), .16))); 
    if seki is not None: b.parca(serit(Q[14:20], w[14:20]*1.04), seki, 'kadife', h+1, 10, 6)
    q, d = Q[-1], Q[-1]-Q[-3]; d /= np.hypot(*d); n = np.array([-d[1], d[0]]); f = lambda a, c: tuple(q+d*a+n*c); b.parca(yol([f(-1, 8), f(12, 12), f(12, -11), f(-1, -8)], True), toyn, 'atlas', h+2, 5, 4)
def at_boyun(b, x, y, P, w0, w1, col=DORU, yele=SIYAH, tohum=2, dizgin=None):
    """Ense (x,y)'den aşağı inen boyun: P orta çizgi noktaları; yele üst kenarda."""
    Q = ornek([(x, y)]+list(P), 40); u = np.linspace(0, 1, 40); w = w0+(w1-w0)*u; d = turev(Q); d /= np.hypot(d[:, 0], d[:, 1])[:, None]; Nn = np.stack([-d[:, 1], d[:, 0]], 1); p = serit(Q, w); b.parca(p, col, 'kadife', 8, w0*.4, w0*.20, ton=('r', *Q[14], w1, kar(col, (255, 226, 190), .18))); [b.kivrim(Q[6+4*i:26+3*i]-Nn[6+4*i:26+3*i]*w1*(.05+.10*i), 16, 6, p) for i in range(2)]
    U = Q+Nn*w[:, None]*.46; T = ton4(yele); b.parca(serit(U[1:-2], 26), T[0], 'iplik', 14, 12, 8, aci=1.2); killar(b, U, U-Nn*w[:, None]*.42+d*w0*.35, T, 150, tohum+70, 3.2, .02, (.7, 1.25), 9)
def at_bas(b, x, y, s=1., a=0., col=DORU, yele=SIYAH, goz=1., kulak=0., agiz=0., dizgin=KIZIL, t=0., akitma=None, tohum=2, puskul=True, soluk=0.):
    """Baş; (x,y) ense. a: başın eğimi."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); K = kar(col, (20, 8, 10), .55); L = kar(col, (255, 226, 190), .22)
    for dx, k in ((-8, .55), (10, 1.)): p = egri([(dx-12, 2, 's'), (dx-16+kulak*-14, -24), (dx+2-kulak*26, -52, 's'), (dx+14-kulak*8, -22), (dx+14, 4, 's')]); b.parca(p, kar(col, K, .3*(1-k)), 'kadife', 6+4*k, 9, 7); b.parca(egri([(dx-4, 0), (dx-6-kulak*14, -22), (dx+2-kulak*22, -40), (dx+7-kulak*8, -20), (dx+8, 0)]), kar(col, (190, 110, 100), .5), 'kadife', 8+4*k, 6, -4) if k == 1 else None
    if agiz > .02: b.save(); b.tasi(66, 96); b.don(.42*agiz); b.tasi(-66, -96); 
    p = egri([(30, 66), (62, 96), (96, 128), (112, 146), (106, 160), (86, 156), (48, 122), (18, 86)]); b.parca(p, kar(col, K, .25), 'kadife', 7, 12, 8)
    if agiz > .02: b.restore(); b.parca(egri([(70, 104), (108, 128), (104, 140+16*agiz), (74, 120+8*agiz)]), (120, 34, 40), 'atlas', 8, 6, -3)
    p = egri([(-26, 8), (-8, -16), (24, -18), (50, -4), (76, 38), (104, 84), (128, 112), (138, 134), (126, 152), (104, 150), (80, 126), (52, 104), (22, 92), (-10, 78), (-34, 44)]); b.parca(p, col, 'kadife', 12, 40, 26, ton=('r', 30, 30, 120, L))
    B = lambda P, g, w: b.kabart(egri(P), g, w, p); B([(0, 40), (30, 36), (40, 66), (16, 84), (-12, 66)], 7, 9); B([(60, 40), (100, 92), (92, 100), (50, 56)], 5, 6); B([(100, 100), (130, 118), (128, 142), (104, 140)], 6, 6)
    if akitma is not None: b.parca(egri([(28, -8), (46, 4), (76, 44), (108, 92), (96, 92), (62, 48), (34, 10)]), akitma, 'kadife', 13, 6, 3)
    b.sis(egri([(108, 100), (136, 118), (130, 150), (100, 148), (92, 126)]), (30, 14, 18), .45, 7); q = egri([(116+2*soluk, 112), (126+3*soluk, 118), (124+2*soluk, 128+2*soluk), (114, 126+2*soluk)]); b.parca(q, (24, 10, 14), 'kadife', 12, 5, -4); b.ip(egri([(72, 112), (92, 132), (112, 142)], False), K, 2.4, .9, .8, .3)
    # göz
    o = goz; P = [(28, 26, 's'), (40, 26-13*o), (56, 28-9*o), (64, 38, 's'), (52, 38+6*o), (38, 36+6*o)]; e = egri(P); b.parca(e, (240, 226, 200) if o > 1.05 else (46, 24, 20), 'atlas', 17, 6, 5, dokuH=0); b.C.save(); b.C.clipPath(e, True); b.C.drawCircle(48+3*(o > 1.05), 31, 8.2, skia.Paint(AntiAlias=True, Color=renk((38, 18, 16)))); b.C.drawCircle(46, 27, 2.6, skia.Paint(AntiAlias=True, Color=renk((255, 246, 230)))); b.C.restore(); b.ip(egri([(25, 28), (40, 24-13*o), (57, 26-9*o), (67, 38)], False), (22, 10, 12), 3.6, 1., 1.8, .3); b.ip(egri([(26, 14-4*o), (42, 8-9*o), (60, 14-8*o)], False), K, 2.4, .7, 1., .3)
    if dizgin:
        for q in ([(14, -12), (4, 30), (22, 92)], [(68, 24), (58, 66), (54, 104)], [(8, 8), (36, 12), (64, 22)], [(26, 88), (60, 92), (92, 134)]): b.kordon(egri(q, False), dizgin, 6.5, met=0, h=3.)
        for q in ((58, 76), (90, 132), (64, 22), (10, 12)): b.parca(daire(*q, 6.5), ALTIN, 'sirma', 22, 5, 5, ol=.5)
        if puskul: killar(b, [(-2, 96), (12, 96)], [(-12, 142), (16, 146)], ton4(dizgin)[1:], 30, 5, 2.6, .05, (.8, 1.05), 3); b.parca(daire(5, 95, 8), ALTIN, 'sirma', 22, 6, 6, ol=.5)
    b.restore()
def at(b, x, y, s=1., yon=1, faz=0., col=DORU, yele=SIYAH, yur=1., bas=0., goz=.9, ortu=None, ortud=ALTIN, eyer=True, dizgin=KIZIL, t=0., akitma=None, seki=None, kos=0., tohum=2, kuyruk=0., kulak=0., agiz=0., boyun=0.):
    """faz: yürüyüş evresi (rad); yur 0-1 adım boyu; kos 0-1 dörtnal; bas/boyun: eğim."""
    b.save(); b.tasi(x, y-4*abs(math.sin(faz))*yur-14*kos*abs(math.sin(faz))); b.olc(s*yon, s); K = kar(col, (16, 6, 12), .42); r = _r(31, tohum)
    def ayak(kx, ky, f, on, uzak):
        A = (.40+.45*kos)*yur; q = math.sin(f)*A; ge = max(0, math.cos(f))*yur; L1, L2, L3 = (74, 62, 34) if on else (78, 66, 36); a1 = q+(.05 if on else -.20); dz = (-.95*ge if on else .75*ge)*(1+.5*kos)
        k = (kx+L1*math.sin(a1), ky+L1*math.cos(a1)); a2 = a1+(.0 if on else .42)+(dz if on else -.25-.9*ge); m = (k[0]+L2*math.sin(a2), k[1]+L2*math.cos(a2)); a3 = a2+(.18-.5*ge); n = (m[0]+L3*math.sin(a3), min(-8, m[1]+L3*math.cos(a3))); bacak(b, [(kx, ky-16), k, m, n], [54 if on else 74, 32 if on else 36, 20, 17, 17], K if uzak else col, h=2 if uzak else 6, seki=seki)
    F = (0, math.pi, math.pi*.5, math.pi*1.5) if kos < .5 else (0, .5, 2.6, 3.1)
    ayak(-106, -170, faz+F[1], 0, 1); ayak(100, -166, faz+F[3], 1, 1)
    # kuyruk
    kf = kuyruk+.10*math.sin(t*2.1+faz); T = ton4(yele); K0 = [(-150, -226), (-162, -214)]; U = [(-196-90*kf-60*kos, -70+60*kos*-1), (-168-60*kf-50*kos, -40-50*kos), (-150-40*kf-60*kos, -58-70*kos)]; b.parca(egri([(-150, -232), (-190-20*kf, -190), (-200-70*kf-60*kos, -90-60*kos), (-170-60*kf-50*kos, -52-50*kos), (-158-30*kf, -120-30*kos), (-152, -200)]), T[0], 'iplik', 3, 14, 9, aci=1.5); killar(b, K0, U, T, 90, tohum+40, 2.6, .05, (.8, 1.1), 10)
    G = egri([(-158, -176), (-166, -226), (-126, -258), (-50, -248), (30, -250), (92, -272), (142, -250), (164, -206), (148, -160), (96, -136), (0, -130), (-96, -140)]); bn = boyun; ex, ey = 212-60*bn, -396+110*bn
    B_ = egri([(70, -262), (110, -312+30*bn), (150-20*bn, -372+70*bn), (ex-22, ey-10), (ex+10, ey+2), (ex+20, ey+44), (206-20*bn, -300+60*bn), (184, -240), (156, -178), (100, -170)]); b.parca(B_, col, 'kadife', 5, 34, 20)
    b.parca(G, col, 'kadife', 6, 70, 36, ton=('r', -20, -240, 220, kar(col, (255, 220, 180), .20)))
    b.kabart(egri([(-150, -230), (-100, -250), (-60, -210), (-90, -150), (-140, -160)]), 9, 16, G); b.kabart(egri([(80, -250), (140, -240), (150, -180), (100, -150), (70, -200)]), 8, 14, G); [b.kivrim(q, 12, 5, B_) for q in ([(120, -300), (150, -250), (160, -200)], [(150, -340), (180, -290), (182, -240)])]
    ayak(-112, -168, faz+F[0], 0, 0); ayak(108, -166, faz+F[2], 1, 0)
    b.save(); b.kirp(egri([(-200, -300, 's'), (300, -420, 's'), (300, -178, 's'), (150, -176), (108, -168), (62, -178), (-20, -182), (-70, -180), (-112, -170), (-160, -182), (-200, -190, 's')])); b.parca(B_, col, 'kadife', 5, 34, 20); b.parca(G, col, 'kadife', 6, 70, 36, ton=('r', -20, -240, 220, kar(col, (255, 220, 180), .20))); b.kabart(egri([(80, -250), (140, -240), (150, -180), (100, -150), (70, -200)]), 8, 14, G); [b.kivrim(q, 12, 5, B_) for q in ([(120, -300), (150, -250), (160, -200)], [(150, -340), (180, -290), (182, -240)])]; b.restore()
    if ortu:
        p = egri([(-128, -262, 's'), (-60, -254), (20, -256), (66, -268, 's'), (74, -150, 's'), (-20, -128), (-134, -146, 's')]); b.parca(p, ortu, 'kadife', 13, 24, 12, pay=5); b.kordon(p, ortud, 5.5); q = egri([(-120, -160), (-20, -142), (64, -162)], False); b.kordon(q, ortud, 4.5); sacak(b, [(-134, -146), (-20, -128), (74, -150)], ortud, 24, 26, tohum); [b.kivrim([(-90+48*i, -250), (-94+50*i, -190), (-96+50*i, -140)], 16, 7, p) for i in range(4)]
        for i in range(3): gunes_(b, -84+58*i, -200+6*(i % 2), 17, ortud)
    # yele
    M = [(78, -268), (104, -318+30*bn), (142-20*bn, -374+70*bn), (ex-14, ey-16)]; UU = [(58, -226), (72, -274+30*bn), (104-20*bn, -330+70*bn), (ex-50, ey+14)]; b.parca(egri(M+UU[::-1]), T[0], 'iplik', 9, 10, 6, aci=1.2); killar(b, M, UU, T, 110, tohum+50, 2.6, .03, (.7, 1.25), 7)
    at_bas(b, ex-4, ey+2, .92, bas, col, yele, goz, kulak, agiz, dizgin, t, akitma, tohum); killar(b, [(ex-10, ey-12), (ex+14, ey-14)], [(ex+4, ey+20), (ex+24, ey+16)], T, 16, tohum+60, 2.4, .05, (.7, 1.0), 3)
    b.restore()
def sacak(b, P, col, boy=22, n=30, tohum=3, met=.5):
    Q = ornek(P, n); p = skia.Path(); r = _r(8, tohum)
    for q in Q:
        for k in range(2): x = q[0]+r.uniform(-3, 3); p.moveTo(x, q[1]); p.lineTo(x+r.uniform(-2, 2), q[1]+boy*r.uniform(.85, 1.1))
    b.ip(p, kar(col, (30, 10, 6), .25), 3.4, 1., 2., .5*(1-met), met); r = _r(9, tohum); p = skia.Path()
    for q in Q: x = q[0]+r.uniform(-4, 4); p.moveTo(x, q[1]); p.lineTo(x+r.uniform(-2, 2), q[1]+boy*r.uniform(.75, 1.05))
    b.ip(p, kar(col, (255, 244, 200), .25), 2.2, 1., 2., .5*(1-met), met)
def gunes_(b, x, y, r, col=ALTIN, zem=None, n=12, h=16):
    """Sırma ışınlı benek."""
    p = skia.Path()
    for i in range(n): a = i*2*math.pi/n; p.addPath(yaprak(x+r*.5*math.cos(a), y+r*.5*math.sin(a), a, r*.62, r*.13))
    p.setFillType(skia.PathFillType.kWinding); b.parca(p, col, 'sirma', h, 4, 3, ol=.6); b.parca(daire(x, y, r*.46), col, 'sirma', h+2, r*.4, 5, ol=.6); b.parca(daire(x, y, r*.20), zem or KIZIL, 'atlas', h+4, r*.2, 4)
__all__ = [n for n in globals() if not n.startswith('__')]                                    # alt çizgili adlar da geçsin
