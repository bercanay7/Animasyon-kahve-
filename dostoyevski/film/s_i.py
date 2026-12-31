"""I: Öteki yazar. O sabah önceden yazılmıştı: çarın masasında küçük bir tiyatro. Saklanan af, saklanan mektup: aynı mühür."""
from s_h import *
from meydan import _gokm, _kentm, _zemin
from s_d import ikili_sapka, suvari
LACI = rgb('24365e'); MASA_L = dict(key=(-.45, -.55, .72), kr=(1.02, .86, .64), ort=(.34, .30, .34), cila=.24, cx=600, esik=.95, kos=.42, parla=.5)
def muhur(b, x, y, s=1., a=0.):
    """Aynı kırmızı balmumu mühür: hem mektupta hem çarın kâğıdında."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); q = egri([(math.cos(i*.524)*(50+5*math.sin(i*5)), math.sin(i*.524)*(48+5*math.cos(i*3))) for i in range(12)]); b.sis(daire(5, 8, 52), (20, 6, 6), .5, 8); b.boya(q, NAR, h=12, kab=18, doku=None); b.boya(daire(0, 0, 32), kar(NAR, (255, 190, 170), .12), h=-6, kab=8, doku=None); L = [egri([(0, 16), (-3, 2), (0, -14)], False)]+[egri([(0, -14+7*j), (k*9, -21+7*j), (k*15, -16+7*j), (k*8, -9+7*j), (0, -10+7*j)], False) for j in range(3) for k in (-1, 1)]; [b.cizgi(p, kar(NAR, (255, 220, 200), .45), 2.6, 1, 3) for p in L]; b.isik(egri([(-34, -30), (-10, -42), (-20, -24)]), (255, 210, 200), .35, 4); b.restore()
def polis_kasket(b):
    """Koyu yeşil, geniş tepeli, siperli kasket."""
    Y = rgb('24403a'); b.boya(egri([(-104, -104), (-150, -160), (-132, -204), (-20, -232), (96, -214), (134, -168), (108, -112), (40, -124), (-40, -122)]), Y, h=10, kab=40, doku='kumas'); b.boya(egri([(-104, -98), (-104, -136), (0, -152), (108, -138), (106, -100), (40, -116), (-40, -116)]), rgb('8c2a22'), h=4, kab=9, doku=None); b.altin(egri([(-104, -136), (0, -152), (108, -138)], False), 2.4, .8)
    b.boya(egri([(-6, -114, 's'), (60, -118), (112, -104), (158, -72), (146, -62), (92, -82), (30, -90, 's')]), rgb('15131c'), h=7, kab=10, doku=None); b.altin(daire(62, -126, 10, 12), dolu=True, h=6)
def biliyor(t, S):
    """I01-I02: sahnenin kenarından eğilen çocuk, aşağıdaki polis şefi, altın fısıltı. Birkaç adım ötede o, dakikalarını saymaktadır."""
    b = Lake(S); a = s0('I01'); f = kel('I01', 'adam'); e = s1('I01'); g = s0('I02'); u = sm(t, g-.3, g+2.0); z = 1.0; dx = 1020*u; b.save(); kamera(b, 620+dx*.35, 520, 1.6); meydan_arka(b, t, 620+dx*.35, 1.6, kub=-900, gx=-900); b.restore(); q = 3*math.sin(t*1.5); kn = sm(t, f+1., f+1.2)*(1-sm(t, e-.1, e+.1))*max(0, .5+.5*math.sin(t*11))*(.6+.4*math.sin(t*3.7)); k0 = sm(t, kel('I01', 'eğilip'), kel('I01', 'eğilip')+.2)*(1-sm(t, f, f+.2))*max(0, math.sin(t*12))
    X = 1240+dx; eg = sm(t, kel('I01', 'eğilip')-.7, kel('I01', 'eğilip')+.4); [gomlekli(b, i, 1500+dx+220*j, 1130, 1.0, -1, t, ifade=dict(goz=.8*goz_kirp(t, 90+j), bak=(.4, .4))) for j, i in enumerate((4, 5, 8))]
    b.boya(dik(620+dx, 960, W+1400, H+60), SIYAHK, h=8, kab=30, doku='kumas'); b.altin(yol([(620+dx, 962), (W+1400, 962)]), 4, .9)
    b.save(); b.tasi(X, 960); b.don(-.24*eg); b.tasi(-X, -960); gbust(b, X, 480+q, 1.32, -1, ten=KISI['kas']['ten'], uz=520); bas_(b, X-6, 484+q, 1.32, -1, -.10+.16*eg, 'kas', golge=.2, goz=1.1*goz_kirp(t, 44), bak=(.6, .5), kas=.4+.5*sm(t, e-.8, e), agiz=.25*k0+.14*sm(t, e-.4, e+.3), gul=.5*sm(t, e-.3, e+.6)); b.restore()
    P = X-690; bust(b, P, 760-q*.5, 1.32, 1, rgb('2f4a44'), NAR, None, KISI['polis']['ten'], yaka='dik', uz=500); bas_(b, P+6, 764-q*.5, 1.32, 1, -.16, 'polis', golge=.25, goz=.8*goz_kirp(t, 45), bak=(.8, -.5), agiz=.24*kn, kas=.2); b.save(); b.tasi(P+6, 764-q*.5); b.olc(1.32); b.don(-.16); polis_kasket(b); b.restore()
    for n_ in range(2 if kn > 0 else 0): nefes(b, P+150+40*n_, 838-30*n_, t+n_*.7, 1.1, a=.5, tohum=11+n_)
    if u > 0:                                                                              # birkaç adım ötede
        X2 = 760-1500*(1-u); gbust(b, X2, 500+q, 1.62, 1, ten=KISI['dos']['ten'], uz=800); say = max(0, math.sin((t-g)*3.1)); bas_(b, X2+8, 504+q, 1.62, 1, .02, 'dos', golge=.4, goz=.75*goz_kirp(t, 4), bak=(.4, -.35), kas=.35, agiz=.07*say); nefes(b, X2+215, 620, t, 1.5, a=.7*u, tohum=3)
    kar_yag(b, t, 90, 66, 46, (2, 6), -30, .9); cerceve(b, 1 if u <= 0 else 1-.62*u); return b, dict(ASKER_L)
# ---- masadaki tiyatro
def _calisma(b):
    b.boya(tum(), rgb('3a5a52'), doku='kumas', aci=1.5, ton=(0, 0, W, 0, rgb('1c2f34'))); [b.altin(egri([(60+190*i+dx, 80+150*j-26), (60+190*i+dx+14, 80+150*j), (60+190*i+dx, 80+150*j+26), (60+190*i+dx-14, 80+150*j)]), dolu=True, a=.30, h=.6) for j in range(5) for i in range(11) for dx in (95*(j % 2),)]; pencere(b, 1500, 300, 190, 260, gece=rgb('16233f'), isik=rgb('5a7aa8'), demir=False, tohum=8, buz=.8); [b.boya(egri([(1500+k*150, 0, 's'), (1500+k*330, 0, 's'), (1500+k*350, 640), (1500+k*250, 650), (1500+k*205, 330)]), rgb('7a2430'), h=10, kab=40, doku='kumas') for k in (-1, 1)]; [b.altin(egri([(1500+k*250, 650), (1500+k*300, 662), (1500+k*350, 640)], False), 6) for k in (-1, 1)]
def _masa_c(b): b.boya(egri([(-60, 760, 's'), (960, 742, 's'), (1980, 760, 's'), (1980, 1140, 's'), (-60, 1140, 's')]), rgb('3a1c14'), h=6, kab=30, doku='tem', aci=.02); b.boya(egri([(60, 800, 's'), (960, 780, 's'), (1860, 800, 's'), (1960, 1140, 's'), (-40, 1140, 's')]), rgb('1f4a3c'), h=3, kab=20, doku='kumas'); b.altin(egri([(60, 800, 's'), (960, 780, 's'), (1860, 800, 's'), (1960, 1140, 's'), (-40, 1140, 's')]), 3.4, .85)
def oyuncak(b, t, u=1., g=0., us=1., dk=None):
    """Masadaki kâğıt-tahta meydan: her şey elle dizilmiş. u: kaçı yerinde, g: altının yanışı."""
    b.boya(yol([(620, 900), (1560, 900), (1680, 1040), (500, 1040)], True), rgb('e8e4ec'), h=6, kab=14, doku='kar'); b.altin(yol([(620, 900), (1560, 900), (1680, 1040), (500, 1040)], True), 3)
    if u > .02: v = sm(u, 0, .16); b.save(); b.tasi(880, 936-60*(1-v)); b.boya(dik(-190, -70, 190, 14), SIYAHK, a=min(1, v*3), h=6, kab=12, doku='kumas'); b.boya(dik(-200, -82, 200, -66, 3), rgb('4a3a3c'), a=min(1, v*3), h=5, kab=6, doku='tem'); [(b.boya(dik(-190-24*j, -52+22*j, -160-24*j, 14), rgb('4a3a3c'), a=min(1, v*3), h=5, kab=6, doku='tem'), b.boya(dik(160+20*j, -52+22*j, 190+20*j, 14), rgb('4a3a3c'), a=min(1, v*3), h=5, kab=6, doku='tem')) for j in range(3)]; b.restore()
    for i in range(9):                                                                     # gömlekli bebekler
        v = sm(u, .16+.045*i, .24+.045*i)
        if v > 0: x, y = 730+37*i, 856-46*(1-v); b.sis(daire(x+4, 862, 13, 4), (0, 0, 0), .5*v, 3); b.boya(egri([(x-14, y, 's'), (x-9, y-46), (x, y-54), (x+9, y-46), (x+14, y, 's')]), KETEN, h=7, kab=10, doku=None); b.boya(daire(x, y-64, 9.5), rgb('e8b890'), h=5, kab=6, doku=None); b.boya(egri([(x-10, y-64), (x-7, y-76), (x+6, y-76), (x+10, y-65), (x, y-70)]), RENKH[i % 5], h=3, kab=4, doku=None)
    for i in range(3):                                                                     # direkler
        v = sm(u, .62+.07*i, .72+.07*i) if dk is None else dk[i]
        if v > 0: x, y = 1270+88*i, 964-70*(1-v)+8*i; b.sis(daire(x+6, 970+8*i, 14, 4), (0, 0, 0), .5*v, 3); b.boya(dik(x-7, y-112, x+7, y, 3), rgb('5a4038'), h=6, kab=7, doku='tem', aci=1.5)
    for i in range(7): x, y = 1040+34*i, 1012-4*i; b.boya(egri([(x-9, y, 's'), (x-8, y-34), (x+8, y-34), (x+9, y, 's')]), ASKER, h=5, kab=8, doku=None); b.boya(daire(x, y-42, 7.5), rgb('e6b48c'), h=4, kab=5, doku=None); b.boya(dik(x-9, y-56, x+9, y-47, 3), NAR, h=4, kab=4, doku=None)
    b.save(); b.tasi(600, 1020); b.olc(.16); hasir_araba(b, 0, 0, 1.); b.restore()
    if g > 0: b.isik(yol([(620, 860), (1560, 860), (1680, 1040), (500, 1040)], True), (255, 190, 90), .30*g, 40)
def ik(ox, oy, x, y, L1, L2, yon=1):
    """İki kemik: omuzdan bileğe dirsek yeri; dirsek hep aşağı kırılır. Uzaksa kol gerilir."""
    d = max(1., math.hypot(x-ox, y-oy)); k = max(1., d/(L1+L2-6)); L1, L2 = L1*k, L2*k; a_ = math.acos(max(-1., min(1., (L1*L1+d*d-L2*L2)/(2*L1*d)))); f = math.atan2(y-oy, x-ox)+yon*a_; return ox+L1*math.cos(f), oy+L1*math.sin(f)
def uzat(ox, oy, x, y, k=.15):
    """Masanın üstünden öne uzanan kol: kısalmış görünür, dirsek hafifçe yukarı kırılır."""
    d = max(1., math.hypot(x-ox, y-oy)); nx, ny = (y-oy)/d, -(x-ox)/d; return ox+(x-ox)*.47+nx*k*d, oy+(y-oy)*.47+ny*k*d
MAVI = rgb('9cc8de')
def kusak(b, x, y, s, yon=1):
    """Açık mavi kordon ve yıldız: çarı her sahnede tanıtan işaret."""
    b.save(); b.tasi(x, y); b.olc(s*yon, s); Q = ornek([(-112, 196), (-40, 290), (40, 420), (96, 560), (120, 760)], 24); p = serit(Q, np.full(24, 46.)); b.sis(serit(Q+np.array([7, 5]), np.full(24, 50.)), (4, 6, 16), .35, 8); b.boya(p, MAVI, h=5, kab=16, doku='kumas', aci=1.1); [b.altin(egri([(q[0]+k*20, q[1]-k*11) for q in Q[::4]], False), 1.6, .6) for k in (-1, 1)]
    b.altin(yol([(104+math.cos(i*math.pi/8)*(24 if i % 2 == 0 else 11), 330+math.sin(i*math.pi/8)*(24 if i % 2 == 0 else 11)) for i in range(16)], True), dolu=True, h=5); b.boya(daire(104, 330, 8), rgb('3f6fa8'), h=4, kab=5, doku=None); b.restore()
def car_(b, x, y, s, t, yas=1., **f): bust(b, x, y, s, 1, LACI, NAR, None, KISI['car']['ten'], yaka='dik', uz=760); kusak(b, x, y, s); bas_(b, x+5, y+4, s, 1, f.pop('a', .08), 'car' if yas else 'cargenc', **{**dict(golge=.35, goz=.7*goz_kirp(t, 71), bak=(.6, .6), kas=-.05), **f})
def damga(b, x, y, a=0.):
    """Mühür damgası: ceviz topuz, pirinç taban. (x, y) tabanın altı."""
    b.save(); b.tasi(x, y); b.don(a); b.sis(daire(5, 2, 40, 10), (0, 0, 0), .45, 6); b.boya(egri([(-13, -22), (-10, -52), (-24, -72), (-20, -98), (0, -108), (20, -98), (24, -72), (10, -52), (13, -22)]), rgb('5a2c1a'), h=9, kab=16, doku='tem', aci=1.5); b.altin(dik(-32, -26, 32, 0, 6), dolu=True, h=7); b.restore()
def car_kol(b, x, y, s, yan, dx, dy, bx, by, poz, tohum, **k): return bkol(b, x, y, s, 1, yan, ((dx-x)/s, (dy-y)/s), ((bx-x)/s, (by-y)/s), LACI, poz, w0=k.pop('w0', 120), w1=84, tohum=tohum, manset=SUT, ten=KISI['car']['ten'], **k)
def ust_el(b, x, y, s, dx, dy, bx, by, r, poz, els=.92):
    """Kolun ucundaki eli kolun üstüne bir daha çizer (el kendi pazısının önünden geçerken yenin altında kalmasın). r: car_kol'un döndürdüğü."""
    ux, uy = bx-dx, by-dy; L_ = max(1., math.hypot(ux, uy)); ux, uy = ux/L_, uy/L_; b.save(); b.kirp(yol([(bx+ux*q-uy*w, by+uy*q+ux*w) for q, w in ((9, -190), (9, 190), (260, 190), (260, -190))], True)); b.tasi(x, y); b.olc(s); el(b, r[0][0], r[0][1], r[1], els, 1, poz, KISI['car']['ten']); b.restore()
def yurut(t, K):
    """Elin yolu: (an, x, y, yay) durakları; durağa yavaşlayarak varır, arada yay kadar kalkar."""
    i = max(0, sum(t >= k[0] for k in K)-1); k0, k1 = K[i], K[min(i+1, len(K)-1)]; v = sm(t, k0[0], k1[0]) if k1[0] > k0[0] else 1.; return lerp(k0[1], k1[1], v), lerp(k0[2], k1[2], v)-k1[3]*math.sin(math.pi*v)*(k1[0] > k0[0])
def tiyatro(t, S):
    """I03: önce yalnız iki el, yüzü kadrajın dışında: meydanı diziyor. "Çar" denince yüzü. Kâğıt önüne gelir; imzalar, mührü basar, elini mührün üstüne kapatır."""
    b = Lake(S); a = s0('I03'); o = kel('I03', 'Çar'); p_ = kel('I03', 'sahnenin'); m = kel('I03', 'affım'); e = s1('I03'); kes = o-.22; b.save()
    if t < kes:                                                                            # dizen eller
        z = 1.40+.06*ln(t, a-.8, kes); kamera(b, 1060, 812, z); kat(b, 'calisma', _calisma, 1.6); XC, YC, SK = 1066, -78+3*math.sin(t*1.3), 1.66; bust(b, XC, YC, SK, 1, LACI, NAR, None, KISI['car']['ten'], yaka='dik', uz=760); kusak(b, XC, YC, SK); kat(b, 'masa_c', _masa_c, 1.6); b.boya(dik(-100, 1070, W+100, 1300), rgb('3a1c14'), h=7, kab=24, doku='tem', aci=.02); b.altin(yol([(-100, 1070), (W+100, 1070)]), 3.4, .85); u = .02+.98*ln(t, a+.2, kes-.5); oyuncak(b, t, u)
        n = min(8., max(0, (u-.16)/.045)); f = 1-sm(u, .56, .64); g = sm(u, .02, .10); hx, hy = lerp(lerp(640, 820, g) if u < .16 else 712+37*n, 640, 1-f), lerp(808 if u > .12 else lerp(838, 822, g), 846, 1-f)-24*abs(math.sin(math.pi*n))*f*(u > .16)
        car_kol(b, XC, YC, SK, -1, lerp(664, 800, ln(hx, 640, 1010)), lerp(640, 672, ln(hx, 640, 1010)), hx-22, hy-96, 'tut' if f > .4 else 'gevsek', 5, ela=lerp(1.45, 1.05, ln(hx, 640, 1010)))
        r = sm(u, .54, .62); n2 = min(2., max(0, (u-.64)/.07)); f2 = sm(u, .90, .99); gx, gy = lerp(lerp(1392, 1270+88*n2, r), 1440, f2), lerp(lerp(842, 856+8*n2, r)-46*math.sin(math.pi*r)*(r < 1), 846, f2)-34*abs(math.sin(math.pi*n2))*(r >= 1)*(f2 <= 0); car_kol(b, XC, YC, SK, 1, 1462+.5*(gx-1392), 640, gx+26, gy-116, 'tut' if r > .5 and f2 < .5 else 'gevsek', 7, ela=1.85)
        tiyatro.ari = (1000, 700, z)
    else:                                                                                  # yüzü, kâğıt, iki el
        z = 1.02+.07*sm(t, kes, e); kamera(b, 940, 548, z); kat(b, 'calisma', _calisma); XC, YC = 830, 338+3*math.sin(t*1.3); ku = sm(t, o-.15, o+.75); bk = sm(t, m+.2, m+1.); se = m-.15; el_ = t > o+1.1; im = sm(t, o+1.55, o+2.6); PX, PY = 860, 880
        car_(b, XC, YC, 1.30, t, a=.12-.09*bk, bak=(.35+.2*bk, .8-.6*bk), goz=(.58+.27*bk)*goz_kirp(t, 71)); kat(b, 'masa_c', _masa_c); mum(b, 215, 905, 1.05, t, boy=130); b.save(); b.tasi(1500, 905); b.olc(.60); b.tasi(-1090, -970); oyuncak(b, t, 1., sm(t, e-1.5, e)); b.restore()
        b.save(); b.tasi(PX, PY+470*(1-ku)); b.don(-.02+.10*(1-ku)); b.olc(1, .82); b.sis(yol([(-250, -110), (262, -118), (330, 150), (-300, 158)], True), (6, 14, 12), .5, 16); kagit(b, [(-240, -128), (244, -134), (306, 132), (-296, 140)], 77, satir=9, yazili=.8); (tuy(b, 128, -40, 1.12) if not el_ else None); (b.cizgi(egri([(30, 96), (74, 74), (92, 112), (130, 80), (150, 106), (232, 86)][:max(2, int(6*im)+1)], False), LACI, 6, 1, 1) if im > .1 else None)
        if t > se-.03: b.save(); b.tasi(-110, 74); b.olc(1, .80); muhur(b, 0, 0, 1.12, .1); b.restore()
        b.restore()
        sx, sy = PX-110, PY+62; L = [(o, 690, 838, 0), (m-1.75, 690, 838, 0), (m-1.2, 461, 845, 26), (m-.95, 461, 845, 0), (m-.42, sx-44, sy-190, 30), (se, sx-44, sy-80, 0), (m+.12, sx-44, sy-80, 0), (m+.68, 461, 845, 70), (m+.80, 461, 845, 0), (m+1.32, sx-54, sy-20, 54)]; lx, ly = yurut(t, L); tas = m-1.0 < t < m+.70; dx_, dy_ = (lx+44, ly+80) if tas else (505, 925); damga(b, dx_, dy_, 0.)
        car_kol(b, XC, YC, 1.30, -1, lerp(388, 500, ln(lx, 461, 690))+.2*max(0, lx-690), lerp(764, 792, ln(lx, 461, 690)), lx, ly, 'acik' if t > m+.95 else 'tut' if t > m-1.35 else 'gevsek', 5, ela=.22 if t > m+.95 else .12)
        R = [(o+.3, 1050, 836, 0), (o+.65, 1050, 836, 0), (o+1.1, 972, 858, 20), (o+1.5, 884, 936, 10), (o+2.6, 1084, 936, 0), (o+3.4, 1062, 874, 16)]; rx, ry = yurut(t, R); ry += 9*math.sin(im*16) if 0 < im < 1 else 0; car_kol(b, XC, YC, 1.30, 1, 1200+.32*(rx-1040), 812, rx+50, ry-16, 'kalem' if el_ else 'tut', 7, ela=2.85)
        if el_: tuy(b, rx-6, ry-12, lerp(1.12, .25, sm(t, o+1.1, o+1.5))+.22*sm(t, o+2.6, o+3.4))
        q = ln(t, p_-.6, p_+3.4); AX, AY = XC+1.30*150, YC+1.30*186                                 # arı: masanın altın gezgini
        if q > 0: qe = q*q*(3-2*q); f = lambda v: (lerp(2060, AX, v)+90*math.sin(v*9.4)*(1-v), lerp(742, AY, v)-34*math.sin(v*math.pi)+22*math.sin(v*15)*(1-v)); iz = [f(max(0, qe-.10+.10*i/24)) for i in range(25)]; (ari(b, 0, 0, .001, t, iz=iz) if q < 1 else None); x, y = f(qe); b.save(); tiyatro.ari = (x+20, y-12, z); b.tasi(x, y); b.olc(-1, 1); ari(b, 0, 0, .95, t if q < .97 or (t % 2.6) < .35 else 0., .1*math.sin(t*4)*(q < 1)); b.restore()
    b.restore(); cerceve(b); return b, dict(MASA_L, noktalar=[(215 if t >= kes else 1740, 640, 200, 640, (1.2, .8, .4))])
def isyan(t, S):
    """I04a: başka bir aralık meydanı; saflar, kurşunlar altın çizgi. Genç çar atının üstünde."""
    b = Lake(S); a = s0('I04'); k = kel('I04', 'kurşunlar'); ce = sm(t, k-.1, k+.1); z = 1.35; b.save(); b.tasi(960, 540); b.olc(z); b.tasi(-960, -560); kat(b, 'gokm', _gokm); kat(b, 'kentm', _kentm, 1.6); kat(b, 'zeminm', _zemin); b.restore(); b.sis(tum(), rgb('3a4a78'), .38, 1)
    for s in range(3):
        for i in range(16-2*s): x = 1000+62*i+30*(s % 2); y = 770+66*s; askercik(b, x, y, .92+.12*s, tuf=1)
    sic = 22*ce*math.exp(-max(0, t-k)*2.)*math.sin((t-k)*20) if t > k else 0; suvari(b, t, 'cargenc', LACI, rgb('8a5a3a'), kusakli=True, xr=452+sic, bas=-.12*ce, a=-.02-.05*ce, pant=rgb('e8e4e0'), ifade=dict(goz=(.85+.3*ce)*goz_kirp(t, 72), bak=(.9, .05), kas=.2+.5*ce, golge=.3)); r = rg(31, 4)
    for i in range(12):
        t0 = k-.15+.20*i+.1*r.random(); q = ln(t, t0, t0+.34); Y = r.uniform(170, 700); (b.altin(ince([(lerp(1700, -300, q)+190, Y-5), (lerp(1700, -300, q), Y)], 5), dolu=True, h=2, a=.8) if 0 < q < 1 else None); kx, kk_ = r.uniform(620, 1100), ln(t, t0+.16, t0+.75); ([b.sis(daire(kx+(j-2)*22*kk_, 905+40*(i % 3)-(70-9*(j-2)**2)*math.sin(math.pi*kk_), 9+8*kk_), (250, 251, 255), .9*(1-kk_), 3) for j in range(5)] if 0 < kk_ < 1 else None); f = ln(t, t0-.05, t0+.5); (b.isik(daire(1180+520*r.random(), 750+90*r.random(), 26+60*f, 20+46*f), (255, 210, 140), .8*(1-f), 12) if 0 < f < 1 else None)
    [b.sis(daire(1100+140*i+30*t % 60, 620-14*math.sin(t+i), 130, 60), (226, 222, 236), .34*ce, 40) for i in range(6)]; kar_yag(b, t, 90, 67, 60, (2, 6), -40, .9); cerceve(b); return b, dict(ASKER_L)
def soz(t, S):
    """I04b: bir gece önce, mum ışığında karısı. Eller."""
    b = Lake(S); a = kel('I04', 'Bir gece'); c = kel('I04', 'Cesur'); e = s1('I04'); b.boya(tum(), rgb('24304e'), doku='kumas', aci=1.5, ton=('r', 960, 620, 900, rgb('7a4a38'))); [b.altin(yaprak(80+150*(i % 13)+75*((i//13) % 2), 60+130*(i//13), -1.57+k*.7, 22, 6), dolu=True, a=.22, h=.6) for i in range(65) for k in (-1, 0, 1)]; q = 2.5*math.sin(t*1.4); kn = sm(t, c, c+.15)*(1-sm(t, e-.15, e))*max(0, .5+.5*math.sin(t*10))*(.6+.4*math.sin(t*3.3)); y = sm(t, a, e)
    b.save(); b.tasi(960, 540); b.olc(1+.06*y); b.tasi(-960, -540); bust(b, 1300, 450-q, 1.42, -1, rgb('c9d6e6'), SUT, None, KISI['aleks']['ten'], yaka='gomlek', uz=700, omuz=.86, apolet=False); bas_(b, 1294, 454-q, 1.42, -1, .06, 'aleks', golge=.35, goz=.95*goz_kirp(t, 73), bak=(.6, -.05), kas=.55, gul=-.15, allik=.4); car_(b, 640, 430+q, 1.45, t, 0, a=.05, goz=.9*goz_kirp(t, 74), bak=(.85, .15), kas=.35, agiz=.28*kn, golge=.4); mum(b, 1010, 800, 1.05, t, boy=130); kol(b, [(1176, 716), (1244, 906), (1094, 822)], 128, 88, rgb('c9d6e6'), 'tut', 1.12, ten=KISI['aleks']['ten'], yon=-1, tohum=9, omz=True)
    kol(b, [(1452, 712), (1512, 820), (1400, 1060), (1072, 992)], 156, 96, rgb('c9d6e6'), 'gevsek', 1.25, ten=KISI['aleks']['ten'], yon=-1, tohum=8, omz=True); kol(b, [(452, 700), (404, 826), (580, 1064), (962, 1004)], 190, 118, LACI, 'tut', 1.3, ten=KISI['car']['ten'], tohum=7, manset=SUT, omz=True); b.restore(); cerceve(b); return b, mum_l(1010, 594, t, 1.35, 1300, ort=(.24, .22, .30))
def oyun_atli(b):
    """Oyuncak suvari: genç çarın kendisi. (0,0) sorgucun ucu, taban y=150."""
    d = rgb('8a5a3a'); b.boya(dik(-52, 138, 52, 151, 4), rgb('5a4038'), h=6, kab=7, doku='tem'); [b.boya(ince([(x0, 112), (x1, 140)], 9), kar(d, (30, 14, 8), .25), h=4, kab=5, doku=None) for x0, x1 in ((-26, -30), (-17, -12), (22, 18), (31, 34))]
    b.boya(egri([(-34, 96), (-30, 120), (0, 124), (32, 121), (40, 104), (30, 92), (0, 96)]), d, h=9, kab=16, doku=None); b.boya(egri([(-26, 104), (-40, 74), (-52, 66), (-66, 78), (-62, 86), (-48, 86), (-38, 112)]), d, h=8, kab=10, doku=None); b.boya(ince([(38, 98), (50, 112), (47, 134)], 8), rgb('33201c'), h=4, kab=5, doku=None); b.boya(ince([(-43, 68), (-32, 84), (-25, 100)], 8), rgb('33201c'), h=3, kab=5, doku=None)
    b.boya(egri([(-12, 96), (-8, 122), (4, 122), (8, 98)]), rgb('e8e4e0'), h=5, kab=6, doku=None); b.boya(egri([(-13, 98, 's'), (-13, 74), (0, 68), (13, 74), (14, 98, 's'), (0, 102)]), LACI, h=7, kab=10, doku=None); b.altin(yol([(-9, 73), (9, 97)]), 3., .9); b.boya(dik(-8, 64, 8, 71, 3), NAR, h=3, kab=3, doku=None); b.boya(daire(0, 57, 10), rgb('e8b890'), h=5, kab=6, doku=None); b.boya(egri([(-13, 54, 's'), (-15, 36), (15, 36), (13, 54, 's'), (0, 50)]), rgb('241e2c'), h=5, kab=6, doku=None); b.altin(yol([(-13, 51), (0, 48), (13, 51)]), 2.2); b.boya(egri([(-5, 37), (-7, 14), (0, 0), (7, 14), (5, 37)]), SUT, h=5, kab=5, doku=None)
def ayni_sabah(t, S):
    """I05: masadaki meydandan kendini, atlı oyuncağı kaldırır; ışıkta çevirir, atlı direğe döner; onu kendi yerine diker."""
    b = Lake(S); a = s0('I05'); hy = kel('I05', 'O hayatla'); s_ = kel('I05', 'bu sabahı'); kon = kel('I05', 'kurdu'); e = s1('I05'); tut_ = a+.75; X = 1446; ac = sm(t, tut_+.1, tut_+1.7); gr = sm(t, s_-.7, kon-.1); z = lerp(lerp(1.95, 1.36, ac), 1.12, gr)+.06*sm(t, kon, e+.8); cx, cy = lerp(lerp(1392, 1238, ac), 1100, gr), lerp(lerp(796, 500, ac), 552, gr); b.save(); kamera(b, cx, cy, z); kat(b, 'calisma', _calisma, 1.7); YC = 322+3*math.sin(t*1.3); ge = sm(t, kon+.4, kon+1.4); XC = 1130-30*ge
    hx, h_ = yurut(t, [(a-.6, X+180, 716, 0), (tut_, X+26, 800, 0), (tut_+.12, X+26, 800, 0), (hy-.3, X-34, 486, 0), (s_-.5, X-38, 492, 0), (kon, X+26, 838, 26), (kon+.4, X+26, 836, 0), (kon+1.4, X+90, 834, 30)]); d_ = math.pi*sm(t, hy+.1, kel('I05', 'yirmi')+1.); dir = math.cos(d_) < 0; kal = sm(t, tut_, hy-.3)*(1-sm(t, s_-.5, kon)); tasi = tut_ <= t < kon
    car_(b, XC, YC, 1.30, t, a=.13-.12*kal-.05*ge, bak=(lerp(.75, .95, kal), lerp(.75, .22, kal)), goz=(.6+.22*kal+.06*ge)*goz_kirp(t, 71), kas=-.1+.25*kal); kat(b, 'masa_c', _masa_c, 1.7); mum(b, 1806, 900, 1.05, t, boy=130); oyuncak(b, t, .70, sm(t, s_, e), dk=(1, 1, float(t >= kon))); car_kol(b, XC, YC, 1.30, -1, XC-372, 800, XC-300, 884, 'gevsek', 5, ela=.35)
    ox, oy = (hx-26, h_+30) if tasi else (X, 830); b.sis(daire(X+6, 978, 46 if t < kon-.02 and not tasi else 14, 6), (0, 0, 0), .5*(1-kal), 4)
    ex, ey, bx, by, poz = lerp(hx+120, 1560, kal), lerp(748, 838, kal), hx+34, h_-8, 'tut' if tut_-.12 < t < kon+.42 else 'gevsek'
    def nesne():
        b.save(); b.tasi(ox, oy); b.don(.05*math.sin(t*2.1)*kal); b.olc(max(.06, abs(math.cos(d_))), 1.)
        if dir: b.boya(dik(-7, -12, 7, 112, 3), rgb('5a4038'), h=6, kab=7, doku='tem', aci=1.5)
        else: oyun_atli(b)
        b.restore(); don = math.exp(-((d_-math.pi/2)/.5)**2); (b.isik(daire(ox, oy+70, 74, 96), (255, 200, 110), .55*don, 24) if don > .02 else None)
    (nesne() if t < tut_ else None); r_ = car_kol(b, XC, YC, 1.30, 1, ex, ey, bx, by, poz, 7, ela=2.75); (nesne() if tasi else None); ust_el(b, XC, YC, 1.30, ex, ey, bx, by, r_, poz)
    b.restore(); cerceve(b); return b, dict(MASA_L, noktalar=[(960+(1786-cx)*z, 540+(506-cy)*z, 240, 900*z/1.12, (1.2, .8, .4))])
def iki_muhur(t, S):
    """I06: ortadan altın çizgi. Solda yaz: çocuk mektubu çiçeğe saklar. Sağda kış: çar affı kâğıtların altına. Mühür aynı. Sonra yalnız çocuk aydınlık kalır."""
    b = Lake(S); a = s0('I06'); m = kel('I06', 'Mektubu'); c = kel('I06', 'Çar da'); f = kel('I06', 'Ama'); e = s1('I06'); ac = sm(t, a-.2, a+.8); ac2 = sm(t, c-.6, c+.3); so = sm(t, f, f+1.8); bol = lerp(W+80, 960, ac2); q = 3*math.sin(t*1.5)
    # sağ
    if ac2 > 0:
        b.save(); b.kirp(dik(bol, -60, W+60, H+60)); b.save(); b.tasi(300, 0); kat(b, 'calisma', _calisma, x=-300); b.restore(); v = sm(t, kel('I06', 'bir şey')-.1, kel('I06', 'saklıyordu')+.55); car_(b, 1300, 330-q, 1.22, t, a=.10+.03*v, goz=(.72-.14*v)*goz_kirp(t, 71), bak=(.45+.2*v, .85), golge=.4); kat(b, 'masa_c', _masa_c)      # çar: mühürlü kâğıdın üstüne yazılı kâğıtları çeker; mühür altta kalır
        b.save(); b.tasi(1412, 912); b.don(-.05); b.sis(dik(-142, -92, 150, 104), (0, 0, 0), .40, 10); kagit(b, [(-146, -98), (146, -98), (146, 98), (-146, 98)], 78, satir=1, yazili=0); b.cizgi(yol([(-144, -96), (0, 12), (144, -96)]), rgb('a89878'), 2.4, .8); muhur(b, 0, 14, .62); b.restore()
        px, py = lerp(1846, 1452, v), lerp(944, 918, v)-10*math.sin(math.pi*v); b.save(); b.tasi(px, py); b.don(lerp(.10, -.03, v)); [(b.save(), b.tasi(9*k_, 7*k_), b.don(.03*k_), b.sis(dik(-206, -120, 214, 136), (0, 0, 0), .30, 9), kagit(b, [(-206, -126), (206, -130), (212, 126), (-210, 130)], 79+k_, satir=8), b.restore()) for k_ in (1, 0)]; b.restore()
        car_kol(b, 1300, 330-q, 1.22, -1, 1046, 900, 1196, 948, 'gevsek', 6); wx, wy = px+112, py-24; r_ = car_kol(b, 1300, 330-q, 1.22, 1, lerp(1752, 1690, v), lerp(772, 790, v), wx, wy, 'gevsek', 8, ela=lerp(1.9, 2.75, v)); ust_el(b, 1300, 330-q, 1.22, lerp(1752, 1690, v), lerp(772, 790, v), wx, wy, r_, 'gevsek'); b.sis(dik(bol, -60, W+60, H+60), LAKE, .90*so, 1); b.restore()
    b.save(); b.kirp(dik(-60, -60, bol, H+60)); yaz_arka(b, t, 2300, 1.2, gx=1090); cayir_(b, 2300, 1.2, 760); xk = lerp(960, 470, ac2); mk = sm(t, m+.1, m+1.5); y_a = 130*(1-ac2); bust(b, xk-150-y_a, 420+q, 1.30, 1, rgb('d5412a'), rgb('d5412a'), None, KISI['cocuk']['ten'], yaka='gomlek', uz=760, omuz=.8, apolet=False); bas_(b, xk-144-y_a, 424+q, 1.42, 1, .08, 'cocuk', golge=.1, goz=(.9+.1*so)*goz_kirp(t, 14), bak=(.7, .6-.5*so), gul=.3+.5*so, kas=.4, allik=.7); demetc(b, xk+150, 840, 1.95, .05, t, 1., max(mk, .001), bas_n=2, kurdele=1); xm, ym = xk+150+lerp(-206, 4, mk)*1.95, 840+(lerp(20, -112, sm(mk, 0, .75))-120*math.sin(math.pi*min(1, mk*1.1)))*1.95; kol(b, [(xk+30-y_a, 700), (xk+20-y_a*.5, 960), (xk+128, 890)], 122, 88, rgb('d5412a'), 'tut', 1.2, tohum=6, ten=KISI['cocuk']['ten']); (kol(b, [(xk-330-y_a, 690), (xk-340-y_a, 900), (xm-150, ym+50)], 122, 88, rgb('d5412a'), 'tut', 1.15, tohum=9, ten=KISI['cocuk']['ten']) if mk < .8 else kol(b, [(xk-330-y_a, 690), (xk-300-y_a, 960), (lerp(xm-150, xk+60, sm(mk, .8, 1)), lerp(ym+50, 920, sm(mk, .8, 1)))], 122, 88, rgb('d5412a'), 'tut', 1.15, tohum=9, ten=KISI['cocuk']['ten'])); b.restore()
    if ac2 > 0: b.boya(dik(bol-9, -60, bol+9, H+60), LAKE, doku=None); b.altin(dik(bol-5, -60, bol+5, H+60), dolu=True, h=5)
    cerceve(b); return b, harman(dict(YAZ_L), dict(YAZ_L, kr=(1.16, 1.02, .82), ort=(.44, .44, .48)), ac2)
PLAN = [('biliyor', s0('I01')-.7, biliyor, dict(sure=1.1, aci=.2)), ('tiyatro', s0('I03')-.8, tiyatro, dict(sure=1.4, merkez=(960, 800), en=520)), ('isyan', s0('I04')-.6, isyan, dict(sure=1.2, merkez=(1200, 900), en=480)), ('soz', kel('I04', 'Bir gece')-.7, soz, dict(sure=1.1, merkez=(960, 760), en=440)), ('ayni_sabah', s0('I05')-.6, ayni_sabah, dict(sure=1.1, merkez=(960, 760), en=440)), ('iki_muhur', s0('I06')-.7, iki_muhur, dict(sure=1.2, merkez=(700, 420), en=460))]
