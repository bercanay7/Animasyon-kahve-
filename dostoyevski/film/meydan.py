"""Semyonov meydanı: gün doğarken kar, siyah kaplı sahne, üç direk, halk, askerler. Bütün D-H bölümü bu dünyada geçer."""
from s_c import *
ASKER_L = dict(key=(.62, -.42, .66), kr=(1.10, .88, .70), ort=(.36, .37, .52), cila=.22, cx=1500, esik=.95, kos=.38, parla=.5)
SIYAHK = rgb('1a1722')
def _gokm(b):
    """Şafak: tepede lacivert, ufukta altın gül."""
    b.boya(tum(), rgb('2b4a86'), doku='tem', aci=.02, ol=2.4, ton=(0, 0, 0, 620, rgb('f3b48c'))); b.sis(daire(1450, 560, 1200, 220), rgb('ffd9a0'), .55, 110); r = rg(17, 4)
    for i in range(15): x, y, L_ = r.uniform(-100, W), 70+27*i+r.uniform(-10, 10), r.uniform(260, 700); p = ince([(x, y), (x+L_*.3, y-10), (x+L_*.7, y+6), (x+L_, y-4)], 13+i*.8); b.sis(p, kar(rgb('9fb0d8'), rgb('ffc6a0'), i/14), .5, 7); b.altin(ince([(x+10, y+6), (x+L_*.5, y+4), (x+L_-20, y+4)], 1.8), a=.20+.16*i/14, dolu=True, h=1)
def gunes(b, x=1560, y=470, r=74, g=1.):
    b.sis(daire(x, y, r*3.4), rgb('ffcf80'), .55*g, 70); b.altin(daire(x, y, r), dolu=True, h=7); b.isik(daire(x, y, r), (255, 176, 80), .55*g, 3); b.isik(daire(x, y, r*2.6), (255, 170, 90), .22*g, 60)
def cati(b, p, col): b.boya(p, col, doku=None); fir(b, p, col)      # fırça altındaki varağı örtmez: önce kat, yoksa güneş çatının önünde kalır
def _kentm(b):
    """Ufuktaki kışla, evler, kilise kubbesi. -400…2320."""
    r = rg(41, 3)
    for i in range(23):
        x = -420+122*i; w = r.uniform(108, 126); h = r.uniform(70, 150); c = (rgb('c79a56'), rgb('b8705a'), rgb('9a94ac'), rgb('d1b083'))[int(r.integers(4))]
        if 560 < x+w/2 < 900: continue
        b.boya(dik(x, 560-h, x+w, 640), kar(c, rgb('6a5f86'), .30), h=2, kab=8, doku='duz'); cati(b, egri([(x-6, 562-h, 's'), (x+w/2, 536-h), (x+w+6, 562-h, 's'), (x+w/2, 566-h)]), (250, 240, 240)); [b.boya(dik(x+12+k*26, 578-h+36*m, x+24+k*26, 600-h+36*m, 2), rgb('ffd27a') if r.random() > .6 else rgb('3a3c62'), doku=None) for k in range(int(w//28)) for m in range(int(h//44))]
    b.boya(dik(540, 470, 930, 640), rgb('d9b26a'), h=3, kab=14, doku='duz', ton=(0, 470, 0, 640, rgb('b98a56'))); cati(b, egri([(528, 474, 's'), (735, 452), (942, 474, 's'), (735, 482)]), (252, 244, 240)); [b.boya(dik(566+32*i, 500, 574+32*i, 600), rgb('f4e6cc'), h=4, kab=5, doku=None) for i in range(12)]
def _kilise(b):
    X = 1140; b.boya(dik(X-120, 420, X+120, 640), rgb('b3a6b6'), h=4, kab=18, doku='duz'); b.boya(dik(X-78, 300, X+78, 430), rgb('c5b9c4'), h=4, kab=22, doku='duz'); [b.boya(dik(X-60+30*i, 324, X-46+30*i, 410, 7), rgb('454a78'), doku=None) for i in range(5)]; [cati(b, egri([(X-w, y, 's'), (X, y-16), (X+w, y, 's'), (X, y+5)]), (252, 244, 240)) for w, y in ((128, 424), (84, 304))]
def kubbe(b, g=0., X=1140):
    """Yaldızlı kubbe; tepesi düz topuz. g: ışıma."""
    k = egri([(X-92, 304, 's'), (X-88, 230), (X-52, 164), (X, 128), (X+52, 164), (X+88, 230), (X+92, 304, 's'), (X, 314)]); b.altin(k, dolu=True, h=10); [b.cizgi(egri([(X+j*27, 304), (X+j*24, 214), (X+j*3, 132)], False), rgb('6a4212'), 2., .7, 0) for j in range(-3, 4)]; b.altin(kalem([(X, 134), (X, 96)], 12, 5), dolu=True, h=5); b.altin(daire(X, 92, 9), dolu=True, h=6)
    if g > 0: b.isik(k, (255, 200, 110), .26*g, 2); b.isik(daire(X+34, 200, 100), (255, 200, 120), .42*g, 40); b.isik(daire(X+30, 206, 150), (255, 214, 140), .30*g, 60); [b.isik(kalem([(X+j*24+4, 150+14*abs(j)), (X+j*30+6, 214), (X+j*27+4, 292)], 9-1.5*abs(j-1), 2), (255, 236, 180), .75*g*(1-.22*abs(j-1)), 3) for j in (-1, 0, 1, 2)]
def baca(b, x, y, s=1.):
    """Karlı tuğla baca; (x, y) ağzının ortası."""
    b.boya(dik(x-11*s, y, x+11*s, y+46*s, 1), rgb('6b3b34'), h=4, kab=7, doku='tem', ton=(x-11*s, 0, x+11*s, 0, rgb('9a5a44'))); b.boya(dik(x-15*s, y-3*s, x+15*s, y+7*s, 2), rgb('7e4a3e'), h=4, kab=4, doku=None); b.boya(egri([(x-16*s, y-3*s), (x-9*s, y-8*s), (x, y-6*s), (x+10*s, y-9*s), (x+16*s, y-3*s), (x, y)]), (246, 248, 254), h=3, kab=4, doku=None)
def duman_sutunu(b, x, y, h, w, t, j=0, a=1., altinli=False):
    """Donuk havada dimdik yükselen ince duman: tek şerit, yukarı doğru genişler ve erir. Kıvrımı aşağıdan yukarı akar."""
    n = 34; u = np.linspace(0, 1, n); X = x+w*(3+30*u**1.2)*np.sin(u*(5.2+.6*(j % 3))-t*.55+j*1.7)+w*22*u*u; Y = y-h*u; W_ = w*(7+30*u**.85)*(1+.13*np.sin(u*15-t*1.5+j*2.1)); Q = np.stack([X, Y], 1); K1, K2, K3 = rgb('e79aa2'), rgb('ffd9c4'), rgb('8a5a86'); f = lambda k: [(0, k[0], 0), (.05, k[0], k[1]*a), (.45, k[0], k[1]*.72*a), (1, k[0], 0)]
    b.sis_g(serit(Q, W_*2.), x, y, x, y-h, f((K1, .62)), 5*w); b.sis_g(serit(Q+np.stack([-W_*.42, W_*0], 1), W_*.7), x, y, x, y-h, f((K3, .30)), 5*w); b.sis_g(serit(Q+np.stack([W_*.36, W_*0], 1), W_*.8), x, y, x, y-h, f((K2, .75)), 4*w)
    if altinli:
        for k, m in ((.80, 24), (.1, 19), (-.62, 15)): b.altin(egri([(X[i]+W_[i]*(k+.16*math.sin(u[i]*11-t*.9+j+k*4)), Y[i]) for i in range(2, m, 2)], False), 1.3, .55*a)
def dumanlar(b, t, g=1.):
    """Bacalardan dimdik yükselen pembe duman (hava donuk)."""
    for j, (x, y) in enumerate(((-180, 470), (120, 452), (420, 466), (1390, 460), (1720, 440), (2060, 462))): duman_sutunu(b, x, y, 380+40*(j % 3), .72, t, j, .9*g)
RENKH = [rgb(c) for c in ('5a2f2a', '2f3d5e', '4a4038', '6b3b34', '28483f', '5b4a6e', '7a5a34', '33303c', '8a3a30', '41547a')]
def _yuzcuk(b, x, y, r, sak=.4):
    """Uzaktaki yüz: kaş, göz, burun, bazısında sakal."""
    k = DOSTEN[0]; [fir(b, daire(x+q, y-1, 1.7, 2.1), k, .95) for q in (-5.4, 5.6)]; [fir(b, ince([(x+q-3.4, y-5.4), (x+q, y-6.6), (x+q+3.4, y-5.2)], 1.7), k, .8) for q in (-5.4, 5.6)]; fir(b, ince([(x+1, y), (x+2.8, y+5), (x+.4, y+5.6)], 1.5), DOSTEN[1], .9); fir(b, ince([(x-3, y+9.4), (x+.5, y+10), (x+4, y+9.2)], 1.6), rgb('8f4038'), .9); [b.sis(daire(x+q, y+5, 3.6, 2.8), rgb('d2705c'), .45, 2) for q in (-8.5, 8.5)]
    if r.random() < sak: c = kar(rgb('2a1a14'), rgb('b8945c'), r.random()**2); fir(b, egri([(x-14, y+1), (x-9, y+7), (x, y+7.4), (x+9, y+7), (x+14, y+1), (x+10, y+17), (x, y+23), (x-11, y+17)]), c)
def kisicik(b, x, y, s, r, kad=None):
    """Uzaktaki halktan biri: palto, baş, şapka ya da yemeni."""
    c = RENKH[int(r.integers(len(RENKH)))]; k = r.random() if kad is None else kad; w = r.uniform(26, 33); b.save(); b.tasi(x, y); b.olc(s); b.boya(egri([(-w, 0, 's'), (-w*.95, -58), (-w*.5, -94), (0, -100), (w*.5, -94), (w*.95, -58), (w, 0, 's')]), c, h=5, kab=18, doku='duz'); b.boya(daire(0, -116, 15, 18), DOSTEN[2], h=4, kab=10, doku=None); _yuzcuk(b, 2, -114, r)
    if k < .35: q = RENKH[int(r.integers(len(RENKH)))]; q = kar(q, SUT, .35); b.boya(egri([(-19, -92), (-21, -122), (-10, -141), (10, -141), (21, -122), (19, -92), (12, -108), (10, -126), (-10, -126), (-12, -108)]), q, h=4, kab=8, doku=None)
    elif k < .7: b.boya(egri([(-17, -122), (-16, -138), (0, -145), (16, -138), (17, -122), (0, -126)]), kar(c, (12, 8, 14), .5), h=4, kab=8, doku=None)
    else: b.boya(dik(-12, -156, 12, -126, 3), rgb('17151d'), h=3, kab=6, doku=None); b.boya(dik(-19, -129, 19, -124, 2), rgb('17151d'), doku=None)
    b.altin(egri([(-w*.95, -58), (-w*.5, -94), (0, -100)], False), 1.6, .5); b.restore()
def _halk(b):
    """Karlı toprak seddin üstündeki kalabalık. 2048'de yinelenir."""
    karyer(b, [(-576, 640), (-64, 626), (448, 634), (960, 622), (1472, 634), (1984, 626), (2496, 632)], tohum=61, n=6, sar=2048, isilti=40); L = []; r = rg(71, 5)
    for sira in range(3): L += [(x0, 626+22*sira+r.uniform(-5, 5), .50+.05*sira, i*7+sira*100) for i, x0 in enumerate(np.arange(-64, 1984, 32.)+r.uniform(-7, 7, 64)+16*(sira % 2))]
    for x, y, s, k in sorted(L, key=lambda q: q[1]):
        for dx in (-2048, 0, 2048):
            if -120 < x+dx < 2040: kisicik(b, x+dx, y, s, rg(k, 9))
    karyer(b, [(-576, 700), (-64, 690), (448, 698), (960, 688), (1472, 700), (1984, 690), (2496, 696)], tohum=62, n=5, sar=2048, isilti=50)
def askercik(b, x, y, s, tuf=1, yuz=1):
    """Küçük asker, omzunda tüfek."""
    b.save(); b.tasi(x, y); b.olc(s*yuz, s); [b.boya(dik(k-9, -34, k+9, 0, 5), rgb('2a2226'), doku=None, h=3, kab=5) for k in (-11, 12)]; b.boya(egri([(-30, -28, 's'), (-25, -86), (-28, -128), (0, -142), (28, -128), (25, -86), (31, -28, 's')]), rgb('7a8296'), h=6, kab=20, doku='duz'); b.boya(egri([(-14, -134), (0, -128), (14, -134), (13, -146), (-13, -146)]), NAR, h=2, kab=4, doku=None); b.boya(daire(2, -160, 15, 18), DOSTEN[2], h=4, kab=10, doku=None); _yuzcuk(b, 4, -157, rg(int(x), 3), .0); b.boya(egri([(-17, -166), (-18, -184), (0, -192), (19, -182), (19, -166), (0, -171)]), rgb('3b4152'), h=4, kab=10, doku=None); b.boya(egri([(-17, -166), (-17, -173), (0, -178), (19, -172), (19, -165), (0, -170)]), NAR, doku=None); [b.altin(daire(4, -116+22*i, 3), dolu=True) for i in range(4)]
    if tuf: b.boya(kalem([(22, -52), (30, -150), (36, -214)], 7, 4), rgb('4a2a1c'), h=2, kab=3, doku=None); b.boya(kalem([(36, -210), (40, -258)], 3, 1), rgb('c9d2e2'), h=2, kab=3, doku=None)
    b.restore()
def _askerler(b):
    """Karenin iki yanında dizili asker, 2048'de yinelenir."""
    for x in np.arange(-128, 2100, 64.): askercik(b, x, 742, .62)
def _zemin(b): karyer(b, [(-576, 742), (-64, 736), (448, 742), (960, 734), (1472, 742), (1984, 736), (2496, 740)], tohum=63, n=16, sar=2048, isilti=130)
# sahne: üst yüz ve ön yüz
SX0, SX1, SY0, SY1, SAL = 560, 1300, 690, 800, 930
def _sahnem(b):
    """Siyah kumaş kaplı sahne, solda merdiven, alçak korkuluk."""
    ust = yol([(SX0+46, SY0), (SX1-46, SY0), (SX1+30, SY1), (SX0-30, SY1)], True); on = yol([(SX0-30, SY1), (SX1+30, SY1), (SX1+22, SAL), (SX0-22, SAL)], True); b.sis(yol([(SX0-90, SAL-10), (SX1+90, SAL-10), (SX1+130, SAL+30), (SX0-150, SAL+30)], True), rgb('40588a'), .55, 16)
    b.boya(ust, rgb('2a2632'), doku='kumas', aci=.02, ton=(0, SY0, 0, SY1, rgb('3b3546'))); b.boya(on, SIYAHK, h=6, kab=26, doku='kumas', aci=1.5)
    for i in range(15): x = SX0+10+(SX1-SX0-20)*i/14; kivrim(b, [(x, SY1+4), (x+6*math.sin(i*2.), SY1+66), (x+3, SAL-4)], 13, SIYAHK, on, 1)
    b.altin(yol([(SX0-30, SY1), (SX1+30, SY1)]), 2.6, .8); b.altin(ust, 1.4, .4)
    for i in range(5): y = SY1+i*26; b.boya(dik(SX0-54-30*i, y, SX0-20-0*i, SAL, 2), kar(SIYAHK, rgb('3b3546'), .3+.1*i), h=4, kab=6, doku='kumas'); b.altin(yol([(SX0-54-30*i, y), (SX0-22, y)]), 1.4, .5); b.boya(dik(SX1+20, y, SX1+46+24*i, SAL, 2), kar(SIYAHK, rgb('3b3546'), .3+.1*i), h=4, kab=6, doku='kumas'); b.altin(yol([(SX1+22, y), (SX1+46+24*i, y)]), 1.4, .5)
def korkuluk_a(b):
    for x in np.linspace(SX0+46, SX1-46, 9): b.boya(dik(x-4, SY0-46, x+4, SY0), SIYAHK, h=3, kab=4, doku=None)
    b.boya(dik(SX0+36, SY0-52, SX1-36, SY0-40, 3), SIYAHK, h=4, kab=5, doku='kumas'); b.altin(yol([(SX0+36, SY0-51), (SX1-36, SY0-51)]), 1.6, .7)
DIREK = [(1500, 926), (1640, 946), (1780, 966)]
def direk(b, x, y, s=1.):
    """Düz, kolsuz direk."""
    b.sis(daire(x+30*s, y, 46*s, 9*s), rgb('40588a'), .5, 7); p = egri([(x-18*s, y+4, 's'), (x-17*s, y-110*s), (x-18*s, y-226*s, 's'), (x, y-228*s), (x+18*s, y-226*s, 's'), (x+17*s, y-110*s), (x+18*s, y+4, 's')]); b.boya(p, rgb('4a3a38'), h=8, kab=12, doku='tem', aci=1.57, ton=(x-18*s, 0, x+18*s, 0, rgb('7a6258'))); fir(b, egri([(x-16*s, y-226*s), (x-11*s, y-232*s), (x, y-234*s), (x+11*s, y-232*s), (x+16*s, y-226*s)]), (232, 230, 240)); b.sis(egri([(x-34*s, y+6), (x-16*s, y-8), (x, y-13), (x+18*s, y-8), (x+36*s, y+6), (x, y+12)]), rgb('f2f0f8'), .95, 3)
def meydan_arka(b, t, cx=960, z=1., g=0., gun=1., dum=1., kub=None, gx=None):
    """Gök → kent → halk → askerler → kar. b kamera uygulanmış gelir. Uzak kat kenara gelince durur. kub: kubbenin ekrandaki yeri (başın arkasına düşmesin), gx: güneşinki."""
    L_, R_x = cx-960/z, cx+960/z; k = min(0, L_)+max(0, R_x-W) if R_x-L_ <= W else 0; dx = (cx+(kub-960)/z-1140) if kub is not None else k; b.save(); b.tasi(k, 0); kat(b, 'gokm', _gokm, 1.); gunes(b, (cx+(gx-960)/z-k) if gx is not None else 1560, g=gun); b.restore()
    b.save(); b.tasi(dx, 0); kubbe(b, g); b.restore(); b.save(); b.tasi(k, 0); kat(b, 'kentm', _kentm, 1.); b.restore(); b.save(); b.tasi(dx, 0); kat(b, 'kilise', _kilise, 1.); b.restore(); b.save(); b.tasi(k, 0); dumanlar(b, t, dum); b.restore(); dizi_sar(b, 'halk', _halk, cx, z); dizi_sar(b, 'askerler', _askerler, cx, z); dizi_sar(b, 'zeminm', _zemin, cx, z)
# ---- üstleri, sahnedekiler
MAHKUM = [('dos', BAHAR, NAR), ('durov', rgb('6a4438'), None), ('momb', rgb('4d6a4a'), None), ('spes', SPES, None), ('ahs', rgb('4a4a5e'), None), ('ple', rgb('8a6a3a'), rgb('3f5f8a')), ('kas', rgb('5b7a94'), None), ('gri', rgb('7a5a6e'), None), ('pet', rgb('2e2c36'), None), ('keske', rgb('5c5240'), None)]
def mahkum(b, i, x, y, s, yon=1, t=0., yur=None, **k):
    """Mahkûm i (0-19), kendi nisan paltosuyla."""
    kk, col, boy = MAHKUM[i % len(MAHKUM)]; col = col if i < 10 else kar(col, (120, 96, 80), .4); k.setdefault('kol1', ((-190, 520), (-60, 660))); k.setdefault('kol2', ((190, 510), (60, 620))); ifd = dict(golge=.25, goz=round(goz_kirp(t, i+3)*4)/4, kas=.2); ifd.update(k.pop('ifade', {})); adam(b, x, y, s, yon, kk, col, 'dik' if kk == 'momb' else 'devrik', ic=NAR if kk == 'momb' else SUT, boyun=boy, uz=1180+30*(i % 3), pant=rgb('3d4356'), yur=yur, ifade=ifd, **k)
KETEN = rgb('ece6e0')
def kapson_arka(b):
    """Geride duran yumuşak, yuvarlak başlık."""
    p = egri([(-60, 108), (-120, 120), (-178, 178), (-186, 250), (-140, 292), (-80, 262), (-40, 200)]); b.boya(p, kar(KETEN, GECE, .12), h=8, kab=36, doku='duz'); kivrim(b, [(-90, 130), (-140, 190), (-130, 270)], 14, KETEN, p, 0)
def kapson(b):
    """Başa ve gözlere inen yuvarlak bez başlık."""
    K_ = rgb('bdb4ac'); p = egri([(-150, 214), (-158, 130), (-128, 40), (-140, -50), (-112, -136), (-30, -170), (62, -156), (120, -92), (126, 0), (112, 70), (142, 150), (132, 220), (60, 246), (-40, 250)]); b.boya(p, K_, h=12, kab=60, doku='kumas', aci=.3, ton=(-60, -200, 80, 200, kar(K_, GECE, .34))); b.sis(egri([(-130, 60), (0, 96), (118, 74), (112, 112), (0, 136), (-134, 104)]), rgb('5a5068'), .5, 14); [kivrim(b, P, w, K_, p, 0) for P, w in (([(-128, 60), (-40, 104), (30, 78)], 16), ([(116, 72), (40, 120), (-30, 128)], 14), ([(-70, -130), (-96, -50), (-84, 30)], 14), ([(70, -120), (60, -40), (84, 40)], 12), ([(-90, 130), (-100, 180), (-80, 232)], 14), ([(40, 140), (60, 190), (50, 236)], 14))]
def kapson_u(b, u):
    """Başlık enseden başa çekilir: u 0 geride, 1 gözlerin üstünde."""
    b.save(); b.tasi(-113*(1-u), 182*(1-u)-46*math.sin(math.pi*u)); b.olc(lerp(.47, 1, u), lerp(.44, 1, u)); b.don(-.35*math.sin(math.pi*u)*(1-u)); kapson(b); b.restore()
def gomlekli(b, i, x, y, s, yon=1, t=0., bas_ort=False, kap=0., **k):
    """Beyaz uzun gömlek: kolları elleri örter."""
    kk = MAHKUM[i % len(MAHKUM)][0] if isinstance(i, int) else i; k.setdefault('kol1', ((-200, 540), (-150, 800))); k.setdefault('kol2', ((196, 540), (170, 800))); ifd = dict(golge=.2, goz=round(goz_kirp(t, (i if isinstance(i, int) else 1)+3)*4)/4, kas=.3); ifd.update(k.pop('ifade', {})); adam(b, x, y, s, yon, kk, KETEN, 'gomlek', uz=1560, etek=40, pant=rgb('3d4356'), el1=None, el2=None, w0=128, ifade=ifd, baslik=kapson if bas_ort else (lambda l: kapson_u(l, kap)) if kap > .3 else None, once=None if bas_ort or kap > .3 else (lambda l: kapson_u(l, kap)) if kap > 0 else kapson_arka, **k)
def gbust(b, x, y, s, yon=1, a=0., ten=DOSTEN, **k):
    """Beyaz gömlekli büst."""
    b.save(); b.tasi(x, y); b.olc(s*yon, s); b.don(a); kapson_arka(b); b.restore(); bust(b, x, y, s, yon, KETEN, KETEN, None, ten, yaka='gomlek', a=a, uz=k.pop('uz', 700), **k)
__all__ = [n for n in globals() if not n.startswith('__')]
