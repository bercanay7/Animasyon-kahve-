"""At: kamış kalemle çizilmiş minyatür atı. Birleşik gövde tek çizgi, yele ve kuyruk fırça vuruşu. Sağa bakar; ayak tabanı y=0, sağrı ~-250."""
from kisi import *
from kisi import _L
DORU, KIR, YAGIZ, AL, KULA = rgb('8a5330'), rgb('d9cdb8'), rgb('3a3233'), rgb('b4643a'), rgb('c99a58')
def bacak(P, W_): Q = ornek(P, 24); u = np.linspace(0, 1, 24); return serit(Q, np.interp(u, np.linspace(0, 1, len(W_)), W_)), Q
def at_bas(b, x, y, s=1., a=0., col=DORU, yele=YAGIZ, goz=1., kulak=0., agiz=0., dizgin=NAR, soluk=0., bakis=0., kas=0.):
    """Baş; (x,y) ense. goz 0 kapalı, 1 açık."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); L = _L(b); K = kar(col, SEPYA, .55); ak = sum(col) > 735; K = rgb('cbbfa8') if ak else K
    for dx, k in ((-10, 0), (10, 1)): p = egri([(dx-12, 4, 's'), (dx-15-kulak*14, -24), (dx+3-kulak*28, -54, 's'), (dx+15-kulak*8, -22), (dx+14, 6, 's')]); b.boya(p, kar(col, K, .35*(1-k))); b.kontur(p, 4*L); (b.yika(egri([(dx-4, 0), (dx-5-kulak*12, -22), (dx+3-kulak*24, -42), (dx+7-kulak*8, -20), (dx+7, 2)]), K, .7, 2) if k else None)
    p = egri([(-30, 10), (-8, -12), (24, -18), (50, -6), (76, 36), (102, 82), (126, 110), (136, 132), (126, 152), (106, 156+10*agiz), (88, 148+8*agiz), (74, 128), (50, 106), (22, 96), (-8, 84), (-34, 48)]); b.boya(p, col); b.save(); b.kirp(p); b.yika(egri([(-40, 40), (10, 70), (60, 88), (100, 130), (100, 180), (-40, 120)]), K, .55, 9); b.yika(egri([(40, 40), (62, 46), (92, 92), (80, 96), (56, 66)]), K, .30, 6); b.yika(egri([(104, 100), (140, 120), (130, 158), (98, 150)]), K, .6, 7); b.restore(); b.kontur(p, 4.8*L, en=60)
    b.hat(egri([(114+2*soluk, 112), (126+3*soluk, 119), (123+2*soluk, 129+2*soluk), (113, 125+2*soluk)])); kivrim(b, [(84, 136), (100, 142), (122, 138)], 3.2, uc=(.1, .5)); kivrim(b, [(8, 80), (26, 66), (28, 40)], 2.6, a=.5)
    o = goz; e = egri([(27, 31, 's'), (33, 28-6.5*o), (44, 27-10*o), (55, 31-7*o), (64, 41, 's'), (55, 41+3.5*o), (44, 40+5*o), (34, 37+4*o)])          # iri bir badem; köşeli ve tek parça siyah olunca yakın planda oyuncak gözü gibi duruyordu
    if o > .15: b.boya(e, rgb('21130d')); b.save(); b.kirp(e); b.boya(daire(47, 43+2*o, 13, 6), rgb('7d4d2e'), .85, blur=3.5); b.restore(); b.boya(daire(41+bakis*4, 27.5, 3.1, 2.5), AK); b.kontur(e, 3.2*L)
    kivrim(b, [(21, 33), (33, 27-6.5*o), (45, 26-10*o), (57, 30-7*o), (70, 44)], 5.0, a=1., uc=(.2, .3)); kivrim(b, [(24, 18-6*kas), (42, 8-7*o-4*kas), (62, 17-6*o)], 2.6, a=.6)
    if o <= .15: [kivrim(b, [(34+9*i, 31+3*i), (31+9*i, 40+3*i)], 2.2) for i in range(4)]
    if dizgin:
        for q in ([(14, -14), (4, 30), (20, 94)], [(70, 26), (62, 68), (52, 106)], [(8, 8), (38, 4), (66, 22)], [(36, 102), (70, 98), (100, 78)]): b.hat(firca(q, 8*L**.5, uc=(.8, .8), us=.15), dizgin); b.hat(firca(q, 2.*L, uc=(.8, .8), us=.15), MUREKKEP, .6)
        for q in ((56, 78), (38, 102), (68, 23), (9, 10)): b.altin(daire(*q, 7)); b.tel(daire(*q, 7), MUREKKEP, 2*L)
    b.restore()
def at(b, x, y, s=1., yon=1, faz=0., col=DORU, yele=YAGIZ, yur=1., kos=0., bas=0., boyun=0., goz=1., eyer=True, ortu=LAL, ortud=None, dizgin=NAR, t=0., kuyruk=0., kulak=0., tohum=2, golge=True, seki=None, agiz=0., soluk=0., kalem=1., yal=1., eyc=rgb('6a3a24'), yer=None, yas=0., cok=0., geri=0.):
    """yer: dört toynağın yerdeki noktası [(x, kalkış)] x4 (sol arka, sağ ön, sol ön ...: F sırası); verilince ayaklar yere kilitli. yas: geri yaslanma (rad), cok: gövdenin çökmesi, geri: boynun geri çekilmesi."""
    b.save(); b.tasi(x, y-4*abs(math.sin(faz))*yur-16*kos*abs(math.sin(faz))); b.olc(s*yon, s); L = _L(b)*kalem; ak = sum(col) > 735; K = rgb('cbbfa8') if ak else kar(col, SEPYA, .55); uz_ = kar(col, K, .55) if not ak else rgb('efe7d8')
    if golge: b.yika(daire(10, 4, 215, 20), SEPYA, .42, 14)
    if cok or yas: b.tasi(0, cok); b.don(-yas)
    def ayaky(kx, ky, i, on):
        """Toynak yerde durur; diz ve topuk ona göre kırılır."""
        X, kl = yer[i]; ca, sa = math.cos(yas), math.sin(yas); wy = -cok-kl; N = np.array([X*ca-wy*sa, X*sa+wy*ca])+np.array([0, -8.]); L1, L2, L3 = (70, 58, 32) if on else (76, 63, 34); a3 = (.30 if on else .16)-.9*min(1., kl/40); m = N-L3*np.array([math.sin(a3), math.cos(a3)]); v = m-np.array([kx, ky]); D = float(np.hypot(*v)); u = max(1., D/((L1+L2)*.995)); L1, L2 = L1*u, L2*u; be = math.acos(max(-1., min(1., (L1*L1+D*D-L2*L2)/(2*L1*D+1e-6)))); a1 = math.atan2(v[0], v[1])+(be if on else -be); k = (kx+L1*math.sin(a1), ky+L1*math.cos(a1))
        p, Q = bacak([(kx, ky-16), k, tuple(m), tuple(N)], [56 if on else 78, 31 if on else 36, 18, 15, 16]); q, d = Q[-1], Q[-1]-Q[-3]; d = d/(np.hypot(*d)+1e-6); h = np.array([-d[1], d[0]]); g = lambda u, v: tuple(q+d*u+h*v); return p, yol([g(-2, 9), g(13, 13), g(13, -12), g(-2, -9)], True), Q
    def ayak(kx, ky, f, on):
        A = (.40+.45*kos)*yur; q = math.sin(f)*A; ge = max(0, math.cos(f))*yur; L1, L2, L3 = (74, 62, 34) if on else (78, 66, 36); a1 = q+(.05 if on else -.20); dz = (-.95*ge if on else .75*ge)*(1+.5*kos); k = (kx+L1*math.sin(a1), ky+L1*math.cos(a1)); a2 = a1+(.0 if on else .42)+(dz if on else -.25-(.50+.40*min(1, 2*kos))*ge); m = (k[0]+L2*math.sin(a2), k[1]+L2*math.cos(a2)); a3 = a2+(.18-.5*ge); n = (m[0]+L3*math.sin(a3), min(-8, m[1]+L3*math.cos(a3)))
        p, Q = bacak([(kx, ky-16), k, m, n], [56 if on else 78, 31 if on else 36, 18, 15, 16]); q, d = Q[-1], Q[-1]-Q[-3]; d = d/(np.hypot(*d)+1e-6); h = np.array([-d[1], d[0]]); g = lambda u, v: tuple(q+d*u+h*v); return p, yol([g(-2, 9), g(13, 13), g(13, -12), g(-2, -9)], True), Q
    def boyaayak(A, c, kon=True):
        p, tn, Q = A; b.boya(p, c)
        if seki is not None: b.boya(serit(Q[15:22], np.full(7, 17.)), seki)
        b.boya(tn, MUREKKEP if not ak else rgb('b9ab92')); (b.kontur(p, 4.2*L, en=40), b.kontur(tn, 3*L)) if kon else None
    F = (0, math.pi, math.pi*.5, math.pi*1.5) if kos < .5 else (0, .5, 2.6, 3.1); AY = (lambda kx, ky, i, on: ayaky(kx, ky, i, on)) if yer is not None else (lambda kx, ky, i, on: ayak(kx, ky, faz+F[i], on)); dur_ = 24*(1-min(1., yur))*(yer is None and kos < .1); boyaayak(AY(-106+dur_, -170, 1, 0), uz_); boyaayak(AY(100-dur_*1.2, -166, 3, 1), uz_)          # dururken öbür iki ayak da görünsün
    kf = kuyruk+.10*math.sin(t*2.1+faz); r = rg(31, tohum); T0 = (-152, -232)
    for i in range(7): v = i/6; U = (-198-90*kf-70*kos+34*v, -66-70*kos+14*math.sin(i*2.1)); M = (-196-30*kf-44*kos+26*v, -176-26*kos); b.hat(firca([T0, M, U], 24, uc=(.5, .05), bas=(.5, 1., .8, .05)), yele if i % 2 else kar(yele, K, .4))
    ex, ey = 212-60*boyun-58*geri, -396+130*boyun-16*geri; bn = boyun; ki = max(0., bn-.45); G = egri([(-158, -176), (-166, -226), (-126, -258), (-50, -246), (30, -250), (92, -272), (142, -250), (164, -206), (148, -160), (96, -138), (0, -130), (-96, -142)]); B_ = egri([(64, -258), (108, -312+30*bn), (150-20*bn, -372+70*bn), (ex-24, ey-8), (ex+6-24*ki, ey+4+10*ki), (ex+22-38*ki, ey+46-4*ki), (206-20*bn-60*ki, -300+60*bn+30*ki), (184-44*ki, -240+30*ki), (156, -178), (96, -170)])
    on1, on2 = AY(-112, -168, 0, 0), AY(108, -166, 2, 1); gv = skia.Op(G, B_, skia.kUnion_PathOp) or G
    for A in (on1, on2): gv = skia.Op(gv, A[0], skia.kUnion_PathOp) or gv
    b.boya(gv, col); b.save(); b.kirp(gv); b.yika(egri([(-180, -170), (-90, -158), (0, -150), (100, -158), (170, -190), (190, -110), (-180, -90)]), K, .6 if not ak else .35, 12); b.yika(egri([(150, -350), (196, -320), (176, -220), (150, -190), (164, -270)]), K, .5 if not ak else .3, 10); b.yika(egri([(-172, -230), (-140, -210), (-150, -150), (-180, -150)]), K, .5 if not ak else .3, 9); b.restore()
    for A in (on1, on2): boyaayak(A, col, False); b.kontur(A[1], 3*L)
    b.kontur(gv, 5.*L, en=90); b.save(); b.kirp(gv); [kivrim(b, q, 3.*kalem, a=.6) for q in ([(-92, -236), (-70, -200), (-84, -156)], [(86, -250), (66, -212), (84, -166)], [(132, -210), (118, -180), (128, -152)], [(150-30*bn, -330+72*bn), (160-22*bn, -280+44*bn), (152, -240+8*bn)])]; b.restore()
    if eyer:
        p = egri([(-118, -264, 's'), (-60, -254), (10, -256), (56, -270, 's'), (70, -150, 's'), (-20, -130), (-126, -146, 's')]); b.boya(p, ortu); (b.desen(p, ortud, -118, -262, .6) if ortud else None); b.save(); b.kirp(p); b.yika(egri([(-130, -180), (-30, -160), (80, -180), (80, -120), (-130, -120)]), SEPYA, .35, 8); b.restore(); b.kontur(p, 4.6*L); (b.altin(egri([(-120, -160), (-20, -143), (68, -164)], False), yal, 6) if yal > 0 else None); [b.hat(firca([(-122+19*i, -146+12*math.sin(i*.32)), (-122+19*i, -122+12*math.sin(i*.32))], 5), SAFRAN if sum(ortu) < 735 else KULRENGI) for i in range(11)]
        e = egri([(-76, -256), (-66, -284), (-40, -268), (4, -268), (26, -292), (40, -258), (-20, -246)]); b.boya(e, eyc); b.kontur(e, 4.4*L); (b.altin(firca([(-64, -274), (-20, -262), (28, -280)], 6, uc=(.7, .7), us=.2), yal) if yal > 0 else None); b.save(); b.kirp(gv); gk = [(62, -212), (98, -192), (134, -184), (182, -200)]; b.hat(firca(gk, 15, uc=(1, 1), us=.05), MUREKKEP); b.hat(firca(gk, 10, uc=(1, 1), us=.05), dizgin); [(b.altin(daire(*q_, 4.6), yal) if yal > 0 else b.boya(daire(*q_, 4.6), HARDAL)) for q_ in ornek(gk, 6)[1:-1]]; b.restore()
    M = [(66, -262), (100, -318+30*bn), (140-20*bn, -376+70*bn), (ex-16, ey-16)]; Q = ornek(M, 13); gk_ = 1-.62*min(1., geri)
    if geri > .01: b.hat(firca([(q[0]-5*geri, q[1]+7*geri) for q in Q], 30*min(1., 1.5*geri), uc=(.25, .12), bas=(.55, 1., 1., .7)), yele)          # boyun dikilince yele havada asılı kalmasın: sırtı boyunca yapışık bir dip
    for i in range(12): d = Q[min(12, i+1)]-Q[i]; q = Q[i]; h = 50+14*math.sin(i*2.3+tohum); b.hat(firca([tuple(q+(0, -6)), (q[0]-26*gk_-10*kos*2, q[1]+6+3*math.sin(t*1.7+i)), (q[0]-30*gk_-30*kos-h*.15*gk_, q[1]+h*(.9-.4*kos))], 17, bas=(.5, 1., .6, .04)), yele if i % 3 else kar(yele, K, .4))
    at_bas(b, ex-4, ey+4, .92, bas, col, yele, goz, kulak, agiz, dizgin if eyer else None, soluk); b.hat(firca([(ex-12, ey-14), (ex+14, ey+2), (ex+26, ey+28)], 16, bas=(.14, .95, .8, .05)), yele)
    b.restore()
def atli(b, x, y, s=1., yon=1, faz=0., k='mus', col=YAGIZ, yele=MUREKKEP, yur=1., yuz=None, giy=None, pelerin=0., t=0., **q):
    """Atın üstünde kişi; (x,y) yer çizgisi."""
    bo = 4*abs(math.sin(faz))*yur; at(b, x, y, s, yon, faz, col, yele, yur, t=t, **q); b.save(); b.tasi(x, y-bo*s); b.olc(s*yon, s); L = _L(b); c, D, ic, Di, ku = giy or GIY[k]; D = D() if callable(D) else D
    p = egri([(-58, -268), (-20, -300), (30, -296), (62, -250), (86, -176), (80, -120), (44, -112), (30, -150), (-16, -196), (-62, -222)]); kumas(b, p, c, D, .45, w=4., kay=(0, -250)); q_ = egri([(48, -120), (80, -120), (86, -98), (112, -84), (106, -74), (58, -74)]); b.boya(q_, HARDAL if sum(c) < 735 else rgb('efe7d8')); b.kontur(q_, 4*L); b.restore()
    b.save(); b.tasi(x+(-10)*s*yon, y-(474+bo)*s); kisi(b, 0, 0, s*.40, yon, k, yuz, sag=dict(b=(190, 430), p='tut', a=.0), sol=dict(b=(210, 420), p='tut', a=.0), giy=giy); b.restore()
    b.save(); b.tasi(x, y-bo*s); b.olc(s*yon, s); dz = q.get('boyun', 0.); b.hat(firca([(72, -312), (130, -296), (200-50*dz, -330+110*dz), (262-60*dz, -318+130*dz)], 6, uc=(.8, .8), us=.1), NAR if sum(c) < 735 else SEPYA); b.restore()
def adimla(X, adim=150., kalk=26., duz=.62, taban=(-104, -112, 112, 104)):
    """Gövde X yolunu gidince dört toynağın yerdeki noktası (gövdeye göre x, kalkış): basan ayak yerde kalır, kayma olmaz. X: gövdenin aldığı yol (at ölçüsünde); ileri artar, geri azalır."""
    R = []
    for i, (fz, tb) in enumerate(zip((0., .5, .75, .25), taban)):
        u = X/adim+fz; n = math.floor(u); f = u-n; g = sm(f, duz, 1.); wx = (n-fz+g)*adim+adim*.31; R.append((tb+wx-X, kalk*math.sin(math.pi*ln(f, duz, 1.))))
    return R
__all__ = [n for n in globals() if not n.startswith('_')]+['_L']
