"""G: Beş dakika, gerçek süresiyle. Çerçevenin altın teli saattir. İki dakika arkadaşlar, iki dakika kendisi, gerisi etrafa bakmak."""
from s_f import *
from meydan import _gokm, _kentm
from s_d import _sahnem_, omuzdan
from sirt import *
KAL = lambda t: max(0., 1-(t-T0)/300.)
G0 = lambda s: T0+s
def cer(b, t): cerceve(b, KAL(t))
def yen_uc(b, q, d, w, L, sal=0., tohum=1):
    """Yenin elden taşan boş ucu: bilekte kırılır, kendi ağırlığıyla aşağı sarkar. q bilek, d kolun yönü, w en, L sarkan boy, sal salınım."""
    q = np.array(q, float); d = np.array(d, float); n = np.array([-d[1], d[0]]); n = n if n[1] > 0 else -n; f = 1 if d[0] >= 0 else -1; A = q-n*w*.5-d*w*.10; B = q+n*w*.5-d*w*.22; g = np.array([0., 1.]); X = lambda u, v: np.array([q[0]+f*w*u+sal*v*v, q[1]+L*v])
    P = [tuple(A)+('s',), tuple(A+d*w*.34+n*w*.05), tuple(X(.62, .22)), tuple(X(.66, .62)), tuple(X(.72, 1.))+('s',), tuple(X(.40, 1.05)), tuple(X(.08, .985)), tuple(X(-.26, 1.03))+('s',), tuple(X(-.20, .72)), tuple(B+g*w*.05)+('s',)]
    p = egri(P); b.sis(egri([tuple(np.array(v[:2], float)+[8, 14])+tuple(v[2:]) for v in P]), rgb('2a2a44'), .30, w*.10); b.boya(p, KETEN, h=9, kab=w*.42, doku='kumas', aci=1.5); b.save(); b.kirp(p); b.sis(egri([tuple(X(-.34, .2)), tuple(X(-.08, .3)), tuple(X(-.02, 1.1)), tuple(X(-.36, 1.1))]), rgb('3c3a58'), .55, w*.09); b.sis(egri([tuple(X(-.2, .93)), tuple(X(.3, .98)), tuple(X(.8, .93)), tuple(X(.8, 1.1)), tuple(X(-.2, 1.1))]), rgb('4a4766'), .45, w*.05); b.restore()
    for u0, u1, k in ((.30, .34, 1), (.08, .10, -1), (.50, .54, 1)): kivrim(b, [tuple(X(u0*.7, .10)), tuple(X((u0+u1)/2, .5)), tuple(X(u1, .94))], w*.13, KETEN, p, 2, sol=k, a=.6, h=4)
    b.cizgi(egri([tuple(X(-.24, .985)), tuple(X(.08, .94)), tuple(X(.40, 1.0)), tuple(X(.70, .955))], False), kar(KETEN, (60, 54, 84), .55), max(1.5, w*.018), .8)
def yen(b, x, y, s, yon, yan, dirsek, uc, a=None, tohum=1, w1=120, L=120, sal=0.):
    """Eli örten uzun gömlek yeni; ucu boş sarkar. Büst ölçüsünde."""
    b.save(); b.tasi(x, y); b.olc(s*yon, s); P = ([(-150, 236), (-184, 322)] if yan < 0 else [(134, 234), (166, 318)])+[dirsek, uc]; q = np.array(uc, float); d = q-np.array(dirsek, float); d /= max(1e-6, np.hypot(*d)); kol(b, P, 122, w1*.86, KETEN, None, 1., tohum=tohum, omz=True); yen_uc(b, q-d*10, d, w1*.92, L, sal, tohum); b.restore()
def atki(b, x, y, s, yon=-1, a=0.):
    """Şairin mavi atkısı: gömleğin üstünde kalmış."""
    b.save(); b.tasi(x, y); b.olc(s*-yon, s); b.don(-yon*a); b.boya(egri([(-73, 113), (-27, 148), (40, 145), (71, 107), (75, 148), (33, 187), (-33, 188), (-79, 153)]), rgb('3f5f8a'), h=8, kab=20, doku='kumas'); [b.altin(egri([(-72, 124+9.3*i), (-20, 155+9.3*i), (43, 151+9.3*i), (72, 116+9.3*i)], False), 1.6, .6) for i in range(4)]; b.restore()
def _yenkup(b, P, an): yen_uc(b, np.array(P[-1], float)-np.array([math.cos(an), math.sin(an)])*10, (math.cos(an), math.sin(an)), 92, 112, 0., 3)
def gsar(b, A, B, x, y, s, t, u, iz=0.):
    """Beyaz gömlekli iki kişi yandan sarılır: başlar birbirinin yanından geçer."""
    gv = lambda k, yn: lambda X, Y, S_, a: (gbust(b, X, Y, S_, yn, ten=KISI[k]['ten'], uz=900, a=a*yn), atki(b, X, Y, S_, yn, a*yn) if k == 'ple' else None)
    ba = lambda X, Y, S_, a: bas_(b, X, Y, S_, 1, a, A, golge=.3, goz=lerp(1., .10, sm(u, .8, 1)), kas=.45, gul=.1, bak=(.7, 0)); bb = lambda X, Y, S_, a: bas_(b, X, Y, S_, -1, -a, B, golge=.25, goz=lerp(1., .08, sm(u, .7, .95)), kas=.35+.3*u, gul=.1, bak=(.6, .1), isik=1)
    gecer(b, x, y, s, t, u, (gv(A, 1), ba), (gv(B, -1), bb), kolA=lambda X, Y, S_, u_: yen(b, X, Y, S_, 1, -1, (lerp(-210, -40, sm(u_, .5, 1)), lerp(500, 500, u_)), (lerp(20, 176, sm(u_, .5, 1)), lerp(560, 400, sm(u_, .5, 1))), tohum=9), iz=iz)
def kucak(t, S, b_=0):
    """G01-G03: önce şair, sonra Durov. Arada boş yenler birbirini arar."""
    b = Lake(S); a = s0('G02'); e = s1('G02'); y1 = kel('G02', 'Ona'); y2 = kel('G02', 'Gömleğin'); y3 = kel('G02', 'Sonra'); z = 1.35+.06*sm(t, T0, G0(28)); arka_s(b, t, 960, 500, z, kub=1420 if b_ == 1 else -900 if b_ == 0 else 330, gx=420 if b_ == 1 else -900)
    if b_ != 1:
        ilk = b_ == 0; u = .30+.28*sm(t, T0+.6, y1-1.2)+.42*sm(t, y1-.9, y1+.3) if ilk else sm(t, y3-.2, y3+1.2); [gomlekli(b, k, x, 1010, .72, yn, t, ifade=dict(goz=.6, bak=(.2, .7))) for x, k, yn in ((((96, 'spes', 1), (1836, 'kas', -1)) if ilk else ((250, 'spes', 1), (1836, 'kas', -1))))]; (gsar(b, 'dos', 'ple', 980, 470, 1.40, t, u, 0) if ilk else (b.save(), b.tasi(1920, 0), b.olc(-1, 1), omuzdan(b, 'durov', 'dos', 940, 470, 1.40, t, u, KETEN, KETEN, iz=2, gomlek=True, kup=_yenkup, ifade=dict(goz=lerp(1., .16, sm(u, .8, 1))*goz_kirp(t, 4), kas=.55, gul=.05, bak=(.5, .1))), b.restore()))
    else:                                                                                  # boş yenler
        v = sm(t, y2, y2+1.); b.sis(tum(), rgb('8fa0c4'), .30, 1); q = t-y2; ox = 30*math.sin(q*2.7)*(1-sm(q, 1.8, 3.)); oy = 26*math.sin(q*2.1+1); g = sm(q, 1.5, 3.0); b.save(); b.tasi(960, 540); b.olc(1.04+.05*v); b.tasi(-960, -540); [(gbust(b, x_, 330+3*math.sin(t*1.5+i), 2.05, yn_, ten=KISI[k_]['ten'], uz=520), atki(b, x_, 330+3*math.sin(t*1.5+i), 2.05) if k_ == 'ple' else None, bas_(b, x_+12*yn_, 336+3*math.sin(t*1.5+i), 2.05, yn_, .16, k_, golge=.35, goz=.7*goz_kirp(t, 4+17*i), bak=(.6, .9), kas=.45, gul=.25*g)) for i, (x_, yn_, k_) in enumerate(((150, 1, 'dos'), (1770, -1, 'ple')))]
        for P, k in (([(2140, 900), (1600, 740), (1090-96*g+ox, 500+oy*(1-g))], 1), ([(-220, 960), (330, 760), (800+110*g-ox, 520-oy*(1-g))], -1)): e_, an = kol(b, P, 330, 226, KETEN, None, 1., tohum=5); yen_uc(b, np.array(P[-1], float)-np.array([math.cos(an), math.sin(an)])*14, (math.cos(an), math.sin(an)), 244, 330, (70*math.sin(q*2.7+.9*k)*(1-.7*g)-34*k*g), 5+k)
        G = daire(960, 580, 84, 104); b.incelt(G, .85*g, 60); b.isik(G, (255, 196, 110), .20*g, 50); b.restore()
    kar_yag(b, t, 90, 41, 56, (2, 6), -30, .9); cer(b, t); return b, dict(ASKER_L)
def kucak1(t, S):
    """G02: şaire sarılır. Dostoyevski'yi arkadan görürüz; omzunda şairin yüzü. Durov'dakinin aynadaki eşi."""
    b = Lake(S); y1 = kel('G02', 'Ona'); u = .46+.54*sm(t, y1-1.4, y1+.3); arka_s(b, t, 900, 500, 1.35, kub=-900, gx=-900); [gomlekli(b, k_, x_, 1010, .72, yn_, t, ifade=dict(goz=.6, bak=(.2, .7))) for x_, k_, yn_ in ((96, 'spes', 1), (1836, 'kas', -1))]
    X, Y, s = 930, 480, 1.42; q = 4*math.sin(t*1.7+3); omuzdan(b, 'dos', 'ple', X, Y, s, t, u, KETEN, KETEN, iz=3, gomlek=True, kup=_yenkup, ifade=dict(goz=lerp(1., .10, sm(u, .75, 1)), kas=.6, gul=.12, bak=(.55, .05)), boy_b=lambda xb, yb, sb, a: atki(b, xb, yb, sb, -1, a))
    kar_yag(b, t, 90, 141, 56, (2, 6), -30, .9); cer(b, t); return b, dict(ASKER_L)
def murekkep(b, L, u, w=4.6, col=rgb('2a1c1a'), a=.92):
    """Yolları kalemle çizer gibi sırayla açar; ucu döner."""
    uc = None; n = len(L)
    for i, p in enumerate(L):
        v = sm(u, i/n, (i+1)/n)
        if v <= 0: break
        q = skia.Path(); m = skia.PathMeasure(p, False)
        while True:
            K = m.getLength(); m.getSegment(0, K*v, q, True); g = m.getPosTan(K*v) if K > 0 else None; uc = (g[0].fX, g[0].fY) if g else uc
            if not m.nextContour(): break
        b.cizgi(q, col, w, a, 0)
    return uc
def _defter_g(b):
    """Yıllar sonraki müsvedde: sık satırlar; ortası, çizim için boş."""
    b.boya(tum(), rgb('4a2a1c'), doku='tem', aci=.02, ol=2.); kagit(b, [(250, -60), (1600, -90), (1650, 1140), (300, 1160)], 61, col=rgb('e4cd9e'), satir=5, yazili=0); r = rg(62, 3); L = []
    for i in range(17):
        y = 30+66*i; x = 340+3.2*i
        while x < 1560:
            w = r.uniform(36, 110); w = min(w, 1570-x)
            if w > 24 and not (250 < y < 800 and 640 < x+w/2 < 1290): m = max(3, int(w/11)); L.append(egri([(x+w*j/m, y-1.5*i*.2+(-9 if j % 2 else 6)*r.uniform(.4, 1.25)) for j in range(m+1)], False))
            x += w+17
    b.cizgi(topla(L), rgb('3a2622'), 2.6, .80, 0)
def roman(t, S):
    """G04 başı: yıllar sonra, mum ışığında müsvedde. Satırların arasına iki yüz çizer (müsveddelerine gerçekten yüzler çizerdi); yüzler meydana açılır."""
    b = Lake(S); a = G0(27.9); e = kel('G04', 'O sırada'); z = 1.02+.22*sm(t, a, e+.6)**1.3; b.save(); kamera(b, lerp(960, 965, sm(t, a, e)), lerp(560, 520, sm(t, a, e)), z); kat(b, 'defter_g', _defter_g, 1.4); u = ln(t, a-.3, e-.15)
    A = bas_cizgi(790, 500, 1.05, 1, 1, 0, .03); B = bas_cizgi(1140, 500, 1.02, -1, 0, 0, .03); uc = murekkep(b, A[:7]+A[8:]+B[:7]+B[8:], u) or (700, 380); q = sm(t, e-.35, e+.2); ux, uy = uc; ux += 500*q; uy += 420*q; kol(b, [(1960, 1240), (1690+.42*(ux-960), 960+.42*(uy-520)), (ux+142, uy+52)], 230, 150, rgb('4a3a44'), 'kalem', 1.45, ten=KISI['yasli']['ten'], ela=math.pi+.30+.10*math.sin(t*9.)*(1-q), yon=-1, tohum=7, manset=SUT); tuy(b, ux+4, uy-4, .25+.10*math.sin(t*9.)*(1-q)); b.restore(); cer(b, t); return b, mum_l(1500, 160, t, 1.05, 1500)
def _kitap_g(b):
    """Kalede bir masa; açık bir kitap, sağ sayfası yarıda kesilmiş."""
    b.boya(tum(), rgb('3e3040'), doku='tem', aci=.03, ol=2.); b.sis(daire(980, 610, 900, 440), (4, 3, 8), .6, 60)
    for k in (-1, 1): X = lambda u, v: (960+k*u, v); b.boya(egri([(*X(0, 180), 's'), X(300, 120), (*X(800, 170), 's'), (*X(830, 930), 's'), X(320, 870), (*X(0, 940), 's')]), rgb('8c2f26'), h=8, kab=20, doku='duz'); [b.boya(egri([(*X(0, 190-3*i), 's'), X(280, 120+2*i), (*X(782-9*i, 178), 's'), (*X(806-9*i, 902), 's'), X(300, 846), (*X(0, 922), 's')]), kar(rgb('efe0bc'), (120, 96, 70), .16*(3-i)), h=3, kab=12, doku='duz') for i in range(4)]; b.sis(egri([X(0, 180), X(90, 160), X(80, 900), X(0, 930)]), (70, 50, 40), .5, 26)
    r = rg(33, 2)
    for k, n in ((-1, 15), (1, 8)):
        for i in range(n):
            L = []; x = 110; son = 700 if not (k > 0 and i == n-1) else 330
            while x < son: w = min(r.uniform(26, 90), son-x); L.append(yol([(960+(x if k > 0 else x-810), 232+42*i-30*math.sin(math.pi*(x if k > 0 else 810-x)/800)), (960+(x+w if k > 0 else x+w-810), 232+42*i-30*math.sin(math.pi*(x+w if k > 0 else 810-x-w)/800))])); x += w+10
            b.cizgi(topla(L), rgb('3a2c2c'), 5.5, .66, 0)
def kitap(t, S):
    """G05: belki yarım kalmış bir kitabın sonu. Sağ sayfa yarısından sonra boş; kurdele yerinde, boşluğa altın harf tozu yağar, söz olmadan söner."""
    b = Lake(S); a = kel('G05', 'Belki yarım'); e = kel('G05', 'Belki o'); z = 1.0+.14*sm(t, a-.6, e+.5); b.save(); kamera(b, lerp(960, 1075, sm(t, a-.4, e)), lerp(540, 590, sm(t, a-.4, e)), z); kat(b, 'kitap_g', _kitap_g, 1.2); s_ = 10*math.sin(t*1.1); p = serit(ornek([(1010, 150), (1090, 420), (1060+s_, 700), (1110+s_, 1010)], 24), np.full(24, 26.)); b.boya(p, NAR, h=5, kab=9, doku='kumas'); b.altin(p, 1.4, .7); r = rg(34, 4)
    for i in range(150):
        u0, u1, u2, u3 = r.random(4); w = ln(t, a-.3+1.6*u3, a+1.6+1.8*u3)
        if 0 < w < 1: x = 1100+520*u0+16*math.sin(w*5+i); y = 590+250*u1-90*(1-w)**2; b.altin(kalem([(x-7-9*u2, y+4*math.sin(i)), (x, y-5), (x+9+12*u2, y+4*math.cos(i))], 7.5, 2.5, 6), dolu=True, a=math.sin(math.pi*w)*.95, h=1.5)
    g = sm(t, a-.2, a+1.1); kol(b, [(2060, 1240), (1840, 1080), (1640-70*g, 900+4*math.sin(t*1.7))], 220, 146, KETEN, 'gevsek', 1.5, ten=KISI['dos']['ten'], ela=math.pi+.5, yon=-1, tohum=4); b.restore(); cer(b, t); return b, mum_l(420, 120, t, 1., 1500)
def _orgu_g(b):
    """Mavi atkının örgüsü yakından: V ilmekler sıra sıra."""
    b.boya(tum(), rgb('6a4a34'), doku='tem', aci=.02, ol=2.); C0 = rgb('3f5f8a'); p = yol([(430, 520), (1490, 520), (1506, 1160), (414, 1160)], True); b.sis(p, (6, 4, 8), .7, 26); b.boya(p, kar(C0, (10, 14, 30), .45), h=8, kab=30, doku='kumas')
    for j in range(10):
        for i in range(21): x = 456+50*i; y = 556+62*j; [b.boya(egri([(x, y+40), (x+k*21, y+12), (x+k*25, y-14), (x+k*9, y-10), (x, y+20)]), kar(C0, (150, 180, 215), .10+.10*((i*7+j*3) % 5)/5), h=6, kab=9, doku='kumas') for k in (-1, 1)]
def orgu(t, S):
    """G05 sonu: belki o atkıyı kimin ördüğü. İki el, iki şiş; ilmekler sırayla altın yanar, sıra uzar."""
    b = Lake(S); a = kel('G05', 'Belki o'); q = t-a; z = 1.18-.12*sm(t, a-.6, s1('G05')+2.); b.save(); kamera(b, 960, lerp(560, 600, sm(t, a, a+4)), z); kat(b, 'orgu_g', _orgu_g, 1.3); C0 = rgb('3f5f8a'); d = math.sin(q*5.2); il = max(0., q*2.6+3); n = int(il)
    X = 1456-50*(il % 21); X = lerp(X, 960, .25); iplik = ornek([(X+18, 498), (X+150, 420+18*d), (1560, 470), (1720, 760), (1990, 900)], 40); b.boya(ince(iplik, 11, 40, .9), kar(C0, (150, 180, 215), .2), h=5, kab=6, doku='kumas')
    ts = lambda P, Q: (b.sis(kalem([(P[0]+8, P[1]+18), (Q[0]+8, Q[1]+18)], 16, 12), (6, 4, 8), .5, 9), b.boya(kalem([P, Q], 19, 6), rgb('d8a860'), h=6, kab=8, doku='tem'), b.boya(daire(P[0], P[1], 19), rgb('a8322a'), h=6, kab=9, doku=None), b.altin(daire(P[0], P[1], 19), 2, .8)); ts((236, 494+7*d), (X+90, 508)); ts((1716, 434-14*d), (X-70, 524+10*d))
    for i in range(21):
        x = 456+50*i; k = 1-abs(i-(20-il % 21))/1.6; b.boya(egri([(x-20, 540), (x-23, 508), (x, 484), (x+23, 508), (x+20, 540), (x+9, 540), (x+10, 514), (x, 503), (x-10, 514), (x-9, 540)]), kar(C0, (170, 196, 226), .22), h=6, kab=8, doku='kumas'); (b.isik(daire(x, 512, 30), (255, 210, 130), .5*k, 12), b.altin(daire(x, 512, 20), 3, k)) if k > 0 else None
    E_ = KISI['hanim']['ten']; kol(b, [(-120, 1180), (150, 930), (372, 556+6*d)], 230, 150, rgb('6a3f5c'), 'tut', 1.6, ten=E_, ela=-.55, tohum=3, manset=SUT); kol(b, [(2060, 1160), (1810, 880), (1584-5*d, 520-12*d)], 230, 150, rgb('6a3f5c'), 'tut', 1.6, ten=E_, ela=math.pi+.5, yon=-1, tohum=5, manset=SUT); b.restore(); cer(b, t); return b, dict(mum_l(1500, 100, t, 1.0, 1700), ort=(.40, .36, .38))
def ayna(f):
    """Aynı planı meydanın öbür yanından gösterir; çerçeve ve ışık yerinde kalır."""
    def g(t, S):
        global Lake, cer; L0, c0 = Lake, cer
        def L_(S_): b = L0(S_); b.save(); b.tasi(W, 0); b.olc(-1, 1); return b
        try: Lake = L_; cer = lambda b, t_: (b.restore(), c0(b, t_)); return f(t, S)
        finally: Lake, cer = L0, c0
    return g
def soru_y(t, S):
    """Sorunun kendisi: şairin yüzü. Dinler, gözleri büyür; söz bize gelmez."""
    b = Lake(S); a = s1('G04'); e = s0('G05'); eg = sm(t, a+.4, a+1.7); dus = sm(t, a+3.1, a+3.9)*(1-sm(t, e-1.2, e-.6)); bul = sm(t, e-1., e+.2); q = 3*math.sin(t*1.5); z = 2.5+.12*sm(t, a, e+3); arka_s(b, t, 1500, 470, 2.2, kub=-900, gx=-900); gbust(b, 1090, 540+q, z, -1, ten=KISI['ple']['ten'], uz=600); atki(b, 1090, 540+q, z); bas_(b, 1080, 546+q, z, -1, -.02-.06*eg-.05*dus+.05*bul, 'ple', golge=.35, goz=(.88+.26*eg-.16*dus)*goz_kirp(t, 23), bak=(.72-.95*dus, .06-.1*eg-.52*dus), kas=.25+.6*eg-.2*dus, gul=.12*sm(t, e+.4, e+2.)+.42*bul, agiz=.025*eg*(1-sm(t, e-.4, e+.4))); nefes(b, 720, 760, t, 1.9, yon=-1, a=.6, tohum=7); kar_yag(b, t, 50, 47, 60, (3, 8), -34, .9); cer(b, t); return b, dict(ASKER_L)
def cevap_y(t, S):
    """Şair cevap verir, bu kez onun yüzünü görürüz: önce çok ciddi, sonra gülümser."""
    b = Lake(S); y0 = s1('G06')+.8; q = 3*math.sin(t*1.5); g = sm(t, y0+1.6, y0+3.1); z = 2.45+.12*sm(t, y0, y0+6); arka_s(b, t, 300, 480, 2.2, kub=-900, gx=-900); gbust(b, 830, 545+q, z, 1, ten=KISI['dos']['ten'], uz=600); bas_(b, 840, 551+q, z, 1, .03+.05*g, 'dos', golge=.35, goz=(1.08-.34*g)*goz_kirp(t, 4), bak=(.75, .04), kas=.75-.3*g, gul=.75*g, agiz=.06*(1-g), allik=.45); nefes(b, 1210, 770, t, 1.9, a=.6, tohum=3); kar_yag(b, t, 50, 46, 60, (3, 8), -34, .9); cer(b, t); return b, dict(ASKER_L)
def soru(t, S):
    """G04-G06: sessiz soru. Dudak kıpırdar, söz duyulmaz; nefesin içinde altın bir kitap, altın bir atkı belirir."""
    b = Lake(S); a = s0('G04'); m = kel('G04', 'O sırada'); e = s1('G04'); k5 = kel('G05', 'Belki yarım'); k6 = kel('G05', 'Belki o atkıyı'); y0 = s1('G06')+.8; z = 1.45+.12*sm(t, a, y0); arka_s(b, t, 700, 480, z, kub=1700); eg = sm(t, m-.4, m+1.); ko = sm(t, e-1., e-.6)*(1-sm(t, s0('G05')-1.2, s0('G05')-.8)); kn = ko*max(0, .5+.5*math.sin(t*10.7))*(.6+.4*math.sin(t*3.9)); cv = sm(t, y0, y0+.4)*(1-sm(t, y0+4.2, y0+4.7)); cn = cv*max(0, .5+.5*math.sin(t*9.7))*(.6+.4*math.sin(t*4.7)); q = 3*math.sin(t*1.5); me = sm(t, e-.6, e+.6)
    X1, X2 = 640, 1300; gbust(b, X2, 490-q, 1.5, -1, ten=KISI['ple']['ten'], uz=800); atki(b, X2, 490-q, 1.5); bas_(b, X2-6, 494-q, 1.5, -1, -.04-.05*eg, 'ple', golge=.3, goz=(1.+.1*ko)*goz_kirp(t, 23), bak=(.6, .1), kas=.3+.5*ko, agiz=.30*cn, gul=.35*cv)
    gbust(b, X1+26*eg, 500+q, 1.5, 1, ten=KISI['dos']['ten'], uz=800, a=.07*eg); bas_(b, X1+8+28*eg, 504+q, 1.5, 1, .02+.08*eg, 'dos', golge=.35, goz=(.95+.15*me)*goz_kirp(t, 4), bak=(.8, .05), agiz=.30*kn, kas=.35+.5*me*(1-cv), gul=.45*sm(t, y0+1.5, y0+3.), cat=0.)
    nefes(b, X1+190, 600, t, 1.3, a=.7, tohum=3); nefes(b, X2-170, 590, t, 1.3, yon=-1, a=.6, tohum=7); kar_yag(b, t, 90, 42, 52, (2, 6), -30, .9); cer(b, t); return b, dict(ASKER_L)
def tozlar(t, S):
    """G07-G08: Speşnev'in alaycı gülüşü; avucundaki kar rüzgârda dağılır, toz altın olur."""
    b = Lake(S); a = s0('G07'); m = kel('G07', '"Mesih'); g = kel('G08', 'Alaycı'); d = kel('G08', '"Bir'); arka_s(b, t, 640, 490, 1.5+.04*sm(t, a, a+14), kub=1770); X1, X2 = 620, 1290; q = 3*math.sin(t*1.5); kn = sm(t, m-.05, m+.1)*(1-sm(t, kel('G07', 'dedi')-.1, kel('G07', 'dedi')+.1))*max(0, .5+.5*math.sin(t*12))*(.6+.4*math.sin(t*4.3)); kn2 = sm(t, d-.05, d+.1)*(1-sm(t, kel('G08', 'dedi')-.1, kel('G08', 'dedi')+.1))*max(0, .5+.5*math.sin(t*9)); gl = sm(t, g-.2, g+1.); hy = sm(t, kel('G07', 'Heyecanla')-.3, kel('G07', 'Heyecanla')+.6)*(1-.7*sm(t, d, d+2.5))
    gbust(b, X2, 480-q, 1.52, -1, ten=KISI['spes']['ten'], uz=800); bas_(b, X2-6, 484-q, 1.52, -1, .05*gl, 'spes', golge=.4, goz=lerp(.8, .5, gl)*goz_kirp(t, 27), bak=(.6, .25), gul=.75*gl, kas=.35*gl, agiz=.22*kn2); gbust(b, X1+16*hy, 495+q, 1.5, 1, ten=KISI['dos']['ten'], uz=800, a=.05*hy); bas_(b, X1+8+16*hy, 499+q, 1.5, 1, .02+.06*hy, 'dos', golge=.3, goz=(.9+.32*hy)*goz_kirp(t, 4), bak=(.8, -.1-.5*hy), agiz=max(.36*kn, .12*hy*(1-kn)), kas=.3+.7*hy, gul=.95*hy)
    av = sm(t, d-1.4, d-.4); r = rg(91, 2)
    if av > 0:
        hx, hy_ = 1000, lerp(1240, 860, av); kol(b, [(1560, 1160), (1330, lerp(1300, 1010, av)), (hx+120, hy_+30)], 210, 150, KETEN, 'acik', 1.5, ten=KISI['spes']['ten'], ela=math.pi+.10, yon=-1, tohum=6); p = egri([(hx-100, hy_+4), (hx-40, hy_-34), (hx+20, hy_-30), (hx+70, hy_+6), (hx-20, hy_+18)]); ert = 1-sm(t, d+.4, d+4.); b.boya(p, (250, 252, 255), a=ert, h=8, kab=18, doku='kar')
        for i in range(260):
            t0 = d+.3+3.6*r.random(); w = ln(t, t0, t0+3.4); u0, u1, u2 = r.random(3)
            if 0 < w < 1: x = hx-20+80*(u0-.5)-1100*w**1.25*(.6+.6*u1); y = hy_-24-260*w*(u2-.15)+60*math.sin(w*5+i)*w; b.altin(daire(x, y, 2.8+4.4*u1), dolu=True, a=math.sin(math.pi*w)**.5, h=2)
    nefes(b, X1+180, 596, t, 1.4, a=.7*(1-.8*av), tohum=3); kar_yag(b, t, 80, 43, 52, (2, 6), -30, .9); cer(b, t); return b, dict(ASKER_L)
def cam_ani(t, S):
    """G07 içinde: arabadaki cam. Kazıdığı delik yeniden buz tutar; saat işlemeye devam eder."""
    from s_c import cam
    b, L = cam(s1('C03')-1.3+1.15*(t-kel('G07', 'Hani')+.4), S)[:2]; cer(b, t); return b, L
def gulus(t, S):
    """G08: Speşnev'in yüzü, çok yakın. Gülüş ağzın bir ucundan başlar."""
    b = Lake(S); g = kel('G08', 'Alaycı'); gl = sm(t, g-.9, g+.5); z = 2.75+.10*ln(t, g-2, g+2); arka_s(b, t, 520, 500, 2.3, kub=-900, gx=-900); q = 3*math.sin(t*1.5); gbust(b, 1080, 560+q, z, -1, ten=KISI['spes']['ten'], uz=600); bas_(b, 1072, 566+q, z, -1, .03+.05*gl, 'spes', golge=.45, goz=lerp(.85, .5, gl)*goz_kirp(t, 27), bak=(.7, lerp(-.1, .2, gl)), gul=1.55*gl, kas=.6*gl, cat=.15*(1-gl)); nefes(b, 700, 760, t, 1.9, yon=-1, a=.6, tohum=7); kar_yag(b, t, 46, 49, 60, (3, 8), -34, .9); cer(b, t); return b, dict(ASKER_L)
def tel(b, kalan, a, w=16):
    """Çerçevenin kalan telini parlatır."""
    x0, y0, x1, y1 = 30, 30, W-30, H-30; P = ornek(yol([(960, y0), (x1-24, y0), (x1, y0+24), (x1, y1-24), (x1-24, y1), (x0+24, y1), (x0, y1-24), (x0, y0+24), (x0+24, y0), (960, y0)]), 400)[int(400*(1-kalan)):]; b.isik(serit(P, np.full(len(P), w)), (255, 196, 100), a, 7) if a > .01 and len(P) > 3 else None
def genis(t, S):
    """G06: uzaktan. Koca meydanda iki küçük insan; çerçevenin teli yürür."""
    b = Lake(S); a = s0('G06'); d = kel('G06', 'Dört'); m = kel('G06', 'hâlâ'); u = sm(t, a-1.6, s1('G06')+1.5); z = lerp(1.04, 1.34, u); cx, cy = lerp(1010, 930, u), lerp(560, 640, u); b.save(); kamera(b, cx, cy, z); meydan_arka(b, t, cx, z); kat(b, 'sahnem', _sahnem_, 1.); Y0 = SY0+42
    for i in range(10):
        if i in (4, 5): continue
        mahkumg(b, i, 560+72*i+(26 if i > 5 else -26), Y0+44*(i % 2), .285, 1 if i < 7 else -1, t)
    mahkumg(b, 'dos', 866, Y0+40, .31, 1, t); mahkumg(b, 'ple', 962, Y0+42, .31, -1, t); b.isik(daire(914, Y0-150, 120, 150), (255, 206, 130), .30*sm(t, m-.4, m+.6), 50); [bagli(b, k, x, y+4, .30, t, 0.) for (x, y), k in zip(DIREK, ('momb', 'gri', 'pet'))]; b.restore(); kar_yag(b, t, 150, 50, 30, (1.6, 4.2), -22, .9); cer(b, t); tel(b, KAL(t), .75*sm(t, d-.2, d+.3)*(1-sm(t, d+1.2, d+2.4))); return b, dict(ASKER_L)
def buradayim(t, S):
    """G12: "Şimdi buradayım." Gözün içinde meydan ve üç direk."""
    from s_a2 import ya_goz
    a = s0('G12'); return ya_goz(s0('A03')+.5+.55*(t-a+.5), S, lambda b: cer(b, t), False)
MY = [(420, '1846'), (780, '1847'), (1140, '1848'), (1500, '1849')]
def _mum_oda(b): b.boya(tum(), rgb('2c2238'), doku='kumas', aci=1.5, ton=(0, 0, 0, 900, rgb('1c1626'))); [b.altin(egri([(60+130*i, 60+120*j), (76+130*i, 40+120*j), (92+130*i, 60+120*j), (76+130*i, 84+120*j)], True), 1.6, .32) for j in range(7) for i in range(15)]; b.boya(dik(-60, 800, W+60, H+60), rgb('4a2c22'), h=8, kab=24, doku='tem', aci=.01, ton=(0, 800, 0, 1080, rgb('2a1812'))); b.altin(yol([(-60, 802), (W+60, 802)]), 3, .8)
def dort_mum(t, S):
    """G18: dört yıl, dört mum. Her biri ötekinden önce biter."""
    b = Lake(S); d = kel('G18', 'Ne oldu'); e = s1('G18'); b.save(); b.tasi(0, -106); b.boya(dik(-60, 1080, W+60, 1300), rgb('3a2018'), h=3, kab=20, doku='tem', aci=.02); kat(b, 'mum_oda', _mum_oda);            # yıllar iki satır altyazının üstünde kalsın
    no = []; dt = (e+.5-d)/4
    for j, (x, yy) in enumerate(MY):
        t0 = d+dt*j-.1; u = ln(t, t0, t0+dt); s_ = 1-sm(t, t0+dt-.12, t0+dt+.12); boy = lerp(200, 62, u**.85); yan = sm(t, t0-.5, t0) if j else 1.; b.isik(daire(x, 800-boy*1.9, 250, 230), (255, 160, 70), .20*s_, 90); b.sis(daire(x+6, 834, 110, 16), (10, 6, 10), .5, 10)
        if u > .05: b.boya(egri([(x-34-40*u, 822), (x-10, 806-8*u), (x+30+34*u, 820), (x+20+46*u, 834), (x-20, 838), (x-30-38*u, 834)]), rgb('e8cfa0'), h=5, kab=10, doku='duz')
        mum(b, x, 822, 1.9, t+j*1.7, boy, guc=max(.0, s_), samdan=False) if s_ > .02 else (b.save(), b.boya(egri([(x-30, 822, 's'), (x-28, 786), (x, 776), (x+28, 788), (x+30, 822, 's')]), rgb('d8b98a'), h=7, kab=20, doku='duz'), b.cizgi(yol([(x, 780), (x+3, 760)]), rgb('1a1210'), 5, .9), b.restore())
        w = ln(t, t0+dt, t0+dt+2.6)
        if 0 < w < 1: [b.sis(daire(x+4+34*math.sin(k*.5+t*1.6)*(k/16.), 754-26*k*min(1, w*2.4), 9+2.2*k), (196, 190, 214), .34*(1-w)*(1-k/17.), 8) for k in range(16)]
        yazi(b, yy, x, 955, 84, 1., lerp(.25, 1., s_)); (no.append((x, 684-boy*1.9, 170, 720, (1.25*s_, .74*s_, .32*s_))) if s_ > .01 else None)
    b.restore(); cer(b, t); return b, dict(key=(-.3, -.5, .8), kr=(.42, .38, .50), ort=(.26, .22, .32), noktalar=no, cila=.2, cx=1500, esik=.92, kos=.5)
CUVAL = rgb('7d766c')
def cuval(b, katli=False):
    """Kaba, kül rengi çuval; ağzı bükülmüş, tepesi yuvarlak yığılır. (0,0) başın ortası."""
    if katli:
        p = egri([(-120, -40), (-20, -62), (112, -44), (126, 30), (40, 66), (-96, 56), (-132, 10)]); b.boya(p, CUVAL, h=9, kab=30, doku='kumas', aci=.2); kivrim(b, [(-110, 10), (0, 22), (118, 0)], 14, CUVAL, p, 0); return
    p = egri([(-136, 176), (-150, 70), (-134, -30), (-128, -104), (-96, -156), (-40, -168), (6, -152), (52, -172), (100, -150), (124, -92), (120, -10), (140, 78), (130, 184), (50, 206), (-50, 204)]); b.boya(p, CUVAL, h=11, kab=56, doku='kumas', aci=.25, ton=(-120, -160, 120, 200, kar(CUVAL, GECE, .30)))
    b.sis(egri([(-130, 80), (0, 112), (124, 84), (126, 130), (0, 158), (-134, 132)]), rgb('3a3438'), .5, 12); [kivrim(b, P, w, CUVAL, p, 0) for P, w in (([(6, -150), (-50, -104), (-70, -30)], 15), ([(8, -150), (60, -96), (60, -20)], 15), ([(-120, 40), (-40, 84), (40, 66)], 14), ([(108, 60), (40, 110), (-20, 116)], 13), ([(-96, 130), (-84, 196)], 12), ([(60, 130), (76, 196)], 12))]
def _ipler(b, x, y, s, q=0.):
    """Gövdeyi direğe saran ip; q: çözülüp ayak dibine düşer."""
    b.save(); b.tasi(x, y); b.olc(s*OLC); d = 1120*q*q; w = 206+90*math.sin(math.pi*min(1, q))+20*q
    for j, yy in enumerate((690, 722, 752)): Y = -1857+yy+d*(1-.02*j); b.cizgi(egri([(-w, Y-16*(1-q)), (-w*.5, Y+14+20*q), (0, Y+22+26*q), (w*.5, Y+14+20*q), (w, Y-16*(1-q))], False), rgb('6e5a34'), 15, 1, 2); b.cizgi(egri([(-w, Y-19*(1-q)), (0, Y+18+26*q), (w, Y-19*(1-q))], False), rgb('c8ac70'), 4, .8, 1)
    b.restore()
def bagli(b, k, x, y, s, t, u, tohum=1, ip=0., son=0.):
    """Direğe sırtını vermiş, arkadan bağlı; başı önünde. u: çuvalın inişi (0 yok, 1 inmiş). ip: ipin çözülüşü."""
    direk(b, x+3, y-8, s*4.6); o = s*OLC; ba = .16*(1-son); gomlekli(b, k, x, y, s, -1, t, basa=ba, kol1=((lerp(-196, -214, son), 540), (lerp(-96, -150, son), 800)), kol2=((lerp(186, 206, son), 540), (lerp(100, 160, son), 800)), ifade=dict(goz=lerp(.75, 1.1, son), bak=(.4, lerp(.4, 0, son)), kas=.5))
    _ipler(b, x, y, s, ip)
    if u > 0: C = cuval_yer(x, y, s, 1+u); b.save(); b.tasi(C[0], C[1]); b.olc(-o, o); b.don(ba*u); cuval(b); b.restore()
def cuval_yer(x, y, s, h):
    """h 1: başın üstünde tutuluyor, 2: inmiş. Dünya yeri."""
    o = s*OLC; return x-6*o, y-1857*o-300*o*(2-h)
def basci(b, x, y, s, t, h, D, k='er4', yon=1, yur=None, bos=False, **kw):
    """Direktekinin yanındaki er. h: 0 çuval karnında katlı, 1 başın üstünde açık, 2 indi. D: karşısındakinin (x, y, s) yeri. bos: elinde çuval yok."""
    o = s*OLC; Y = lambda X_, Y_: ((X_-x)/o*yon, (Y_-y)/o+1857); hv = min(1., h); od = D[2]*OLC; cx, cy = cuval_yer(*D, max(1., h)); A1, A2 = Y(cx-128*od, cy+168*od), Y(cx+124*od, cy+168*od)
    if yon < 0: A1, A2 = A2, A1
    P = lambda A, R: (lerp(R[0], A[0], hv), lerp(R[1], A[1], hv)-90*math.sin(math.pi*hv)); e1, e2 = P(A1, (30, 700)), P(A2, (180, 690)); dir_ = lambda O, E, c: ((O[0]+E[0])/2+c, max(O[1], E[1])*.5+(O[1]+E[1])*.25+90)
    adam(b, x, y, s, yon, k, ASKER, 'dik', ic=NAR, apolet=False, uz=1350, baslik=kasket, yur=yur, kol1=(dir_((-184, 298), e1, -40*(1-hv)), e1), kol2=(dir_((170, 296), e2, 40), e2), el1='tut', el2='tut', ifade=dict(goz=.75, bak=(.6, .1)), ust=None if bos or hv > .02 else (lambda l: (l.save(), l.tasi(110, 690), cuval(l, True), l.restore())))
    if 0 < h < 1 and not bos: v = sm(hv, 0, 1); b.save(); b.tasi(lerp(x+110*o*yon, cx, v), lerp(y-(1857-690)*o, cy, v)-40*o*math.sin(math.pi*v)); b.olc(-o*lerp(.6, 1, v), o*lerp(.35, 1, v)); cuval(b); b.restore(); [el(b, *(np.array(e_)*[yon, 1]*o+[x, y-1857*o]), -1.2, o, 1, 'tut', KISI[k]['ten']) for e_ in (e1, e2)]
def indir(t, p):
    """Çuvalı kaldır, indir, bırak: p inişin başı."""
    return sm(t, p-1.0, p-.25)+sm(t, p, p+.8), sm(t, p+1.0, p+1.5)
def manga(b, t, x0, y, s, n, tuf=0., tohum=1, tit=0.):
    """Sırtı dönük olmayan, yandan asker sırası; tuf: 0 omuzda, 1 doğrultulmuş."""
    for i in range(n):
        x = x0+i*118*s; d = tuf; adam(b, x, y+(i % 3)*3, s*.62, 1, ERLER[(i*3+1) % 5], ASKER, 'dik', ic=NAR, apolet=False, uz=1350, kol1=((lerp(-200, -120, d), lerp(500, 420, d)), (lerp(60, 250, d), lerp(560, 330, d))), kol2=((230, lerp(500, 380, d)), (lerp(150, 420, d), lerp(640, 260, d))), el1='tut', el2='tut', baslik=kasket, ifade=dict(goz=.7, bak=(.6, 0)), once=lambda l: (l.boya(kalem([(lerp(120, -60, d), lerp(760, 330, d)), (lerp(150, 700, d), lerp(-260, 236, d))], 52, 26), rgb('5a3220'), h=7, kab=14, doku=None), l.boya(kalem([(lerp(148, 420, d), lerp(-180, 262, d)), (lerp(160, 960, d), lerp(-560, 206, d))], 20, 14), rgb('c4ccda'), h=6, kab=8, doku=None)))
GOLGE_YON = (-.93, .37)
def tepeden(b, x, y, a, col, bas_c, s=1., kep=None, golge=96., tufek=False, baslik_=False):
    """Tepeden bir insan: gölgesi, omuzları, başı. a: baktığı yön."""
    gx_, gy_ = GOLGE_YON; g = golge*s; b.sis(kalem([(x, y+4), (x+gx_*g*.5, y+gy_*g*.5+3), (x+gx_*g, y+gy_*g)], 30*s, 17*s), rgb('4a5c96'), .50, 3)
    b.save(); b.tasi(x, y); b.olc(s); b.don(a); p = egri([(-15, -33), (4, -36), (15, -22), (17, 0), (15, 22), (4, 36), (-15, 33), (-20, 0)]); b.boya(p, col, h=7, kab=20, doku='duz'); b.altin(egri([(-8, -34), (-15, 0), (-8, 34)], False), 1.6, .55)
    if tufek: b.boya(kalem([(-14, 27), (44, 25)], 5, 3), rgb('5a3220'), h=3, kab=4, doku=None); b.altin(egri([(40, 25), (60, 24)], False), 2., .9)
    if baslik_: b.boya(egri([(-34, -13), (-24, -17), (-12, -13), (-12, 13), (-24, 17), (-34, 13)]), kar(col, GECE, .10), h=5, kab=10, doku='duz')
    if kep: b.boya(egri([(10, -11), (24, -7), (24, 7), (10, 11)]), rgb('15131b'), h=3, kab=4, doku=None); b.boya(daire(2, 0, 17), kep, h=6, kab=12, doku=None); b.altin(daire(2, 0, 11), 1.6, .8)
    else: b.boya(daire(3, 0, 16, 15), bas_c, h=7, kab=14, doku=None); [b.cizgi(egri([(-10, k_*7), (0, k_*9), (14, k_*5)], False), kar(bas_c, (255, 255, 255), .25), 1.6, .5) for k_ in (-1, 0, 1)]
    b.restore()
KUS_SAH = (330, 330, 1010, 750)                                                            # tepeden sahnenin yeri
KUS_DIR = [(1240, 340), (1268, 540), (1240, 740)]
def _kus_zemin(b):
    """Meydan tepeden: kar, tekerlek ve ayak izleri, asker karesi, kenarda kalabalık, kara örtülü sahne."""
    r = rg(501, 3); b.boya(dik(-400, -300, W+400, H+300), rgb('dfe6f4'), doku='kar', ton=(300, -200, 1500, 1300, rgb('b4c2e2')))
    for i in range(26): x, y = r.uniform(-300, W+300), r.uniform(-200, H+200); L = r.uniform(160, 420); b.sis(ince([(x-L, y+L*.3), (x, y-20), (x+L, y-L*.36)], r.uniform(18, 46)), rgb('8fa2cf'), .34, 14)
    for k in (0, 34): b.sis(kalem([(-380, 1180-k), (120, 960-k), (900, 905-k*1.3), (1700, 960-k*1.6), (2300, 1180-k*2)], 8, 8), rgb('8094c6'), .55, 2)
    P = ornek([(1030, 560), (1110, 520), (1190, 420)], 13); Q = ornek([(1030, 580), (1120, 590), (1210, 580)], 12); R = ornek([(1030, 600), (1110, 660), (1190, 730)], 13)
    for L in (P, Q, R):
        for i, (x, y) in enumerate(L): b.sis(daire(x, y+(8 if i % 2 else -8), 6, 4), rgb('7488be'), .8, 1)
    for i in range(900):                                                                   # kalabalık: karenin dışında
        x, y = r.uniform(-380, W+380), r.uniform(-280, H+280); d = max(abs(x-990)/1020, abs(y-540)/560)
        if d > 1.06+.05*r.random(): c = RENKH[int(r.integers(len(RENKH)))]; tepeden(b, x, y, math.atan2(540-y, 990-x)+r.uniform(-.3, .3), c, kar(rgb('2a1a14'), rgb('b8945c'), r.random()**2) if r.random() < .5 else rgb('17151d') if r.random() < .5 else kar(c, SUT, .4), .92, golge=70)
    for x in np.arange(30, 1960, 62.): tepeden(b, x, 42, math.pi/2, ASKER, None, .86, kep=NAR, tufek=True, golge=80); tepeden(b, x, 1042, -math.pi/2, ASKER, None, .86, kep=NAR, tufek=True, golge=80)
    for y in np.arange(104, 1000, 62.): tepeden(b, 26, y, 0, ASKER, None, .86, kep=NAR, tufek=True, golge=80); tepeden(b, 1948, y, math.pi, ASKER, None, .86, kep=NAR, tufek=True, golge=80)
    x0, y0, x1, y1 = KUS_SAH; b.sis(yol([(x0, y0), (x0-70, y0+30), (x0-70, y1+30), (x1-70, y1+30), (x1, y1)], True), rgb('4a5c96'), .55, 5); b.boya(dik(x0-10, y0-10, x1+10, y1+10, 6), rgb('1b1620'), h=8, kab=14, doku='kumas'); b.altin(dik(x0-10, y0-10, x1+10, y1+10, 6), 4, .9); b.boya(dik(x0+14, y0+14, x1-14, y1-14, 4), rgb('2a2030'), h=3, kab=20, doku='tem', aci=0.)
    for i in range(6): b.cizgi(egri([(x0+14, y0+14+i*66), (x1-14, y0+14+i*66)], False), rgb('0f0b12'), 3, .8)
    for i in range(4): b.boya(dik(x1+10+i*20, 505, x1+28+i*20, 615, 3), kar(rgb('2a2030'), SUT, .12*i), h=4, kab=6, doku='tem'); b.boya(dik(x0-28-i*20, 505, x0-10-i*20, 615, 3), kar(rgb('2a2030'), SUT, .12*i), h=4, kab=6, doku='tem')
    for i in range(60): x, y = r.uniform(x0+20, x1-20), r.uniform(y0+20, y1-20); b.sis(ince([(x-r.uniform(20, 60), y), (x, y-3), (x+r.uniform(20, 60), y)], 5), (236, 242, 252), .30, 3)
    for i in range(110): b.altin(daire(r.uniform(0, W), r.uniform(80, 1000), r.uniform(1., 2.2)), dolu=True, a=.8, h=1)
def kusbakisi(t, S):
    """G09 sonu: aynı meydan, tepeden. Üç direğin gölgesi karda uzanır; sahnenin kenarında bir tek o öne çıkmıştır."""
    b = Lake(S); a = KUS_T(); u = ln(t, a-.6, G0(118)); z = lerp(.93, 1.20, sm(u, 0, 1)); b.save(); kamera(b, lerp(980, 1040, u), 545, z, lerp(-.07, .05, u)); kat(b, 'kuszemin', _kus_zemin, 1.3, pay=300); gx_, gy_ = GOLGE_YON
    for i, (x, y) in enumerate(KUS_DIR):                                                    # direk, gölgesi, direktekinin omzu
        b.sis(kalem([(x, y), (x+gx_*190, y+gy_*190)], 26, 22), rgb('3e5090'), .62, 3); b.sis(kalem([(x+12, y), (x+gx_*120, y+gy_*120)], 40, 30), rgb('3e5090'), .35, 4)
        b.save(); b.tasi(x+16, y+1.2*math.sin(t*1.7+i)); b.boya(egri([(-15, -33), (4, -36), (15, -22), (17, 0), (15, 22), (4, 36), (-15, 33), (-20, 0)]), KETEN, h=7, kab=20, doku='duz'); b.boya(daire(5, 0, 18, 17), CUVAL, h=8, kab=14, doku='kumas'); kivrim(b, [(-8, -8), (4, 0), (-6, 10)], 7, CUVAL, None, 0); b.restore()
        b.boya(daire(x-12, y, 15), rgb('5a4434'), h=7, kab=10, doku='tem'); b.boya(daire(x-13, y-1, 10), (244, 248, 254), h=4, kab=10, doku='kar')
    for i in range(15):                                                                    # manga: üç sıra
        x, y = 1560+66*(i % 3), 372+84*(i//3); tepeden(b, x, y+.8*math.sin(t*1.5+i), math.pi, ASKER, None, 1., kep=rgb('3b4152'), tufek=True, golge=92)
    w = ln(t, a-.4, a+5.2); xs = lerp(1330, 1505, w); [b.sis(daire(1322+22*i, 806+(7 if i % 2 else -7), 6, 4), rgb('7488be'), .8, 1) for i in range(int((xs-1322)/22))]; tepeden(b, xs, 806, .10*math.sin(t*7), ASKER, None, 1., kep=rgb('3b4152'), golge=92)          # çuvalı geçiren er yerine döner
    r = rg(77, 8); S_ = {k: v for k, v in ()}
    for i in range(16): x, y = 400+62*(i % 8)+r.uniform(-9, 9), 462+118*(i//8)+r.uniform(-12, 12); tepeden(b, x, y+.9*math.sin(t*1.3+i), r.uniform(-.25, .25), KETEN, kar(rgb('2a1a14'), rgb('a07844'), r.random()**1.6), 1., golge=92, baslik_=True)
    v = sm(t, a+.8, a+3.4); tepeden(b, 960+16*v, 566, 0, KETEN, rgb('c39a58'), 1.08, golge=108, baslik_=True); b.sis(daire(960+16*v, 566, 60), (255, 214, 140), .16*v, 24)
    b.restore(); r = rg(41, 6)
    for i in range(70):                                                                    # kar bizden aşağı düşer: küçülür, ortaya toplanır
        q = (t*r.uniform(.16, .30)+r.random()) % 1; an, R = r.uniform(0, 6.283), r.uniform(120, 1500); m = 1.5-.75*q; b.sis(daire(960+math.cos(an)*R*m*.75, 540+math.sin(an)*R*m*.5, lerp(9, 2, q)), (255, 255, 255), .95*math.sin(math.pi*min(1, q*1.02)), lerp(2.4, .4, q))
    cer(b, t); return b, dict(ASKER_L)
KUS_T = lambda: s1('G08')+4.8+3.2+3.8*2+2.2                                                 # üçüncü çuval indikten sonra
def direkte(t, S):
    """97-118: söz yok. Üçü direklerde, uzaktan; başlıklar sırayla iner, askerler dizilir. Dostoyevski'nin omzu önde."""
    b = Lake(S); a = s1('G08')+4.8; z = 1.7+.12*sm(t, a, G0(118)); cx, cy = 1545, 770; b.save(); kamera(b, cx, cy, z); meydan_arka(b, t, cx, z); x_ = lerp(700, 1100, sm(t, a, a+7)); manga(b, t, x_-60, 905, .50, 5)
    P = [a+3.2+3.8*i for i in range(3)]; Dx = [DIREK[i][0]-58 for i in range(3)]; N = [(a-1., Dx[0]-420)]+sum(([(P[i]-1.1, Dx[i]), (P[i]+1.5, Dx[i])] for i in range(3)), [])+[(P[2]+6.8, Dx[2]+560)]; X_ = float(np.interp(t, [n_[0] for n_ in N], [n_[1] for n_ in N])); yu = abs(float(np.interp(t+.05, [n_[0] for n_ in N], [n_[1] for n_ in N]))-X_) > .5; m = min(2, sum(t > p+1.5 for p in P[:2]))
    for i, ((x, y), k) in enumerate(zip(DIREK, ('momb', 'gri', 'pet'))):
        h, r_ = indir(t, P[i]); bagli(b, k, x, y+4, .345, t, max(0, h-1) if h > 1 else 0, i+1)
        if i == m: basci(b, X_, 938+.14*(X_-1430), .35, t, h*(1-r_), (x, y+4, .345), yur=X_/9.5 if yu else None, bos=(i == 2 and r_ > 0) or 0 < r_ < 1)
    b.restore()
    kar_yag(b, t, 130, 44, 46, (2, 6), -30, .95); q = 3*math.sin(t*1.5); gbust(b, 250, 640+q, 1.9, 1, ten=KISI['dos']['ten'], uz=800); bas_(b, 258, 644+q, 1.9, 1, .02, 'dos', golge=.6, goz=1.05*goz_kirp(t, 4), bak=(.95, .1), kas=.45, agiz=.05); nefes(b, 480, 760, t, 1.8, a=.6, tohum=3); cer(b, t); return b, dict(ASKER_L)
def arkadan(t, S):
    """G10: iki dakika kendine. Onu ilk kez arkadan görürüz; karşısında direkler, sıra, boş kar."""
    b = Lake(S); a = G0(116.6); u = sm(t, a, a+11); z = lerp(1.55, 1.75, u); b.save(); kamera(b, 1420, 720, z); meydan_arka(b, t, 1420, z); manga(b, t, 1010, 905, .50, 5); [bagli(b, k, x, y+4, .345, t, 1.) for (x, y), k in zip(DIREK, ('momb', 'gri', 'pet'))]; b.restore(); kar_yag(b, t, 90, 144, 40, (2, 5), -30, .95)
    q = 3*math.sin(t*1.5); s = lerp(1.75, 1.95, u); X = lerp(620, 600, u); sirt(b, X, 600+q, s, KETEN, 0., uz=700, keten=True); ense(b, X, 600+q, s, .05*math.sin((t-a)*.55), 'dos'); nefes(b, X+190, 640, t, 1.5, a=.75, tohum=3); kar_yag(b, t, 40, 145, 60, (3, 7), -36, .9); cer(b, t); return b, dict(ASKER_L)
def avuc(t, S):
    """G08: avuçtaki kar rüzgârda dağılır, toz altın olur. Yakın."""
    b = Lake(S); d = kel('G08', '"Bir'); a = kel('G08', 'Alaycı'); in_ = 520*sm(t, d+4.7, d+6.0); gl = sm(t, d-1.4, d+.2); kp = sm(t, d+4.15, d+4.5); dn = sm(t, d+6.7, d+7.2); arka_s(b, t, 640, 500, 1.9, kub=-900); b.sis(tum(), rgb('38406a'), .30, 1); q = 3*math.sin(t*1.5); X1 = 430; gbust(b, X1, 470+q, 1.75, 1, ten=KISI['dos']['ten'], uz=800); bas_(b, X1+8, 474+q, 1.75, 1, .05+.05*gl-.07*dn, 'dos', golge=.3, goz=(1.05-.2*gl+.25*dn)*goz_kirp(t, 4), bak=(lerp(.8, -.75, dn), lerp(.55, .05, dn)), kas=.4+.25*dn, agiz=.05)
    hx, hy = 1330, 800+4*math.sin(t*1.9)+260*(1-sm(t, d-2.4, d-1.))+in_; an = math.pi+.06; b.save(); b.tasi(hx, hy); b.don(.03*math.sin(t*1.3)); b.tasi(-hx, -hy); b.sis(daire(hx-250, hy+110, 330, 60), (14, 14, 34), .35, 40); el(b, hx, hy, an, 2.7*(1-.05*math.sin(math.pi*kp)), -1, 'acik' if kp < .3 else 'gevsek' if kp < .7 else 'tut', tuple(kar(c_, (255, 226, 200), .22) for c_ in KISI['spes']['ten'])); ert = 1-sm(t, d+.4, d+4.4)
    r = rg(92, 4); b.save(); b.tasi(hx-172, hy+8); k_ = .30+.70*ert                    # avuçta gevşek kar: tane tane, kenarı dağınık
    b.sis(daire(6, 18, 118*k_, 34*k_), (60, 34, 50), .45*min(1, ert*2), 12)
    for i in range(300): w = r.random()**.6; q_ = r.uniform(0, 6.28); x, y = 116*w*math.cos(q_), 32*w*math.sin(q_)+10; yk = -44*(1-w)**1.1*r.random(); a_ = 1 if r.random() < ert*1.15-.10 else 0; c_ = kar((252, 253, 255), rgb('a9b6d4'), max(0, min(1, .5+.55*(y-10)/32-.6*(1-w)+.25*r.normal()))); (fir(b, daire(x*k_, (y+yk)*k_, r.uniform(3.5, 9.5)*(.6+.4*k_)), c_) if a_ else None)
    [fir(b, daire(116*r.normal(0, .55), 12+30*r.normal(0, .55), r.uniform(1.5, 3.5)), (255, 255, 255), .9) for _ in range(int(60*ert))]; b.restore()
    kol(b, [(2140, 1030+1.5*in_), (1760, 900+1.25*in_), (hx+46, hy-4)], 420, 306, KETEN, None, 1., tohum=6); b.boya(egri([(hx+40, hy-160, 's'), (hx+16, hy), (hx+44, hy+150, 's'), (hx+96, hy+146, 's'), (hx+74, hy), (hx+96, hy-150, 's')]), KETEN, h=8, kab=26, doku='duz'); b.altin(egri([(hx+40, hy-160), (hx+16, hy), (hx+44, hy+150)], False), 3, .7); b.restore(); r = rg(91, 2)
    for i in range(420):
        t0 = d+.2+3.9*r.random(); w = ln(t, t0, t0+3.); u0, u1, u2 = r.random(3)
        if 0 < w < 1: x = hx-170+190*(u0-.5)-1500*w**1.2*(.6+.6*u1); y = hy-in_-60-330*w*(u2-.2)+70*math.sin(w*5+i)*w; b.altin(daire(x, y, 3.4+6.*u1), dolu=True, a=math.sin(math.pi*w)**.5, h=2)
    kar_yag(b, t, 60, 143, 60, (2, 6), -60, .9); cer(b, t); return b, dict(ASKER_L)
def dusunce(t, S):
    """G10-G13: kendi kendine. Boya çekilir, yalnız altın çizgisi kalır, geri gelir: biri mi, bir şey mi."""
    b = Lake(S); a = s0('G10'); m = kel('G12', 'Üç dakika'); e = kel('G12', 'Bunu'); u = sm(t, m-.3, m+1.6)*(1-sm(t, e+.3, e+2.2)); dn = sm(t, G0(119.5), G0(121.5)); z = 1.5+.16*sm(t, a, s1('G13')+2); arka_s(b, t, 1010, 480, z, kub=1560); b.boya(tum(), LAKE, a=.95*u, doku=None) if u > .003 else None; q = 3*math.sin(t*1.5); X, Y, s = 900, 510, 1.75; b.save(); b.kat(1-u*.985); gbust(b, X, Y+q, s, 1, ten=KISI['dos']['ten'], uz=800); bas_(b, X+8, Y+4+q, s, 1, .03*(1-2*dn), 'dos', golge=.35, goz=(.9+.1*dn)*goz_kirp(t, 4), bak=(.7-.6*dn, .2-.5*sm(t, s0('G12'), s0('G12')+1.)), kas=.35, cat=.35*sm(t, m, e)*(1-sm(t, s0('G13'), s0('G13')+1))); b.restore(); b.restore()
    if u > 0:
        G = [egri([(X+w[0]*s, Y+w[1]*s) for w in Q], False) for Q in ([(-66, 146), (-140, 200), (-236, 300), (-262, 560)], [(62, 126), (140, 196), (232, 300), (250, 560)], [(-66, 128), (-26, 170), (44, 162), (66, 126)], [(-60, 130), (-140, 120), (-186, 210), (-150, 290)], [(-110, 380), (-128, 560)], [(120, 380), (140, 560)], [(20, 400), (30, 560)])]; ciz(b, bas_cizgi(X+8, Y+4+q, s, 1, 0, 1, .02)+G, min(1, u*1.05), 3.2, u)
    nefes(b, X+230, 640, t, 1.6, a=.7*(1-u), tohum=3); kar_yag(b, t, int(90*(1-u)), 45, 50, (2, 6), -30, .9*(1-u)) if u < .98 else None; cer(b, t); return b, dict(ASKER_L)
def venedik():
    """Altın telden, kimsenin görmediği Venedik."""
    L = [egri([(330, 420), (700, 410), (1100, 424), (1620, 412)], False)]
    for x, w, h in ((380, 90, 170), (490, 110, 130), (1290, 100, 150), (1410, 120, 190), (1550, 80, 130)): L += [yol([(x, 418), (x, 418-h), (x+w, 418-h), (x+w, 418)])]+[egri([(x+14+30*i, 418-h+70), (x+14+30*i, 418-h+36), (x+24+30*i, 418-h+22), (x+34+30*i, 418-h+36), (x+34+30*i, 418-h+70)], False) for i in range(int(w//34))]
    for x, r in ((680, 44), (760, 66), (850, 44)): L += [egri([(x-r, 300), (x-r*.9, 300-r*.9), (x, 300-r*1.6), (x+r*.9, 300-r*.9), (x+r, 300)], False), yol([(x-r, 300), (x-r, 418)]), yol([(x+r, 300), (x+r, 418)]), egri([(x-r*.5, 418), (x-r*.5, 370), (x, 344), (x+r*.5, 370), (x+r*.5, 418)], False)]
    L += [yol([(960, 418), (960, 150), (985, 96), (1010, 150), (1010, 418)]), egri([(1040, 418), (1100, 360), (1160, 340), (1220, 360), (1280, 418)], False), egri([(1070, 418), (1120, 384), (1160, 376), (1200, 384), (1250, 418)], False)]
    return L
GOND = [egri([(-150, -26), (-120, 8), (0, 22), (120, 8), (156, -44)], False), egri([(-150, -26), (-90, -2), (0, 4), (110, -6), (156, -44)], False), egri([(60, 0), (56, -60), (66, -96)], False), egri([(56, -60), (90, -40), (118, -8)], False), daire(68, -108, 11), egri([(-40, 2), (-36, -34), (0, -46), (30, -30), (32, 2)], False)]
VEN = venedik(); VEN = [skia.Path(p) for p in VEN]; [p.offset(0, -34) for p in VEN]
def yolda(t, S):
    """G14: iki delikanlı, açık yaylı araba, mayıs. Mihail yazar; Fyodor'un baktığı yerde altın telden bir şehir kurulur."""
    b = Lake(S); a = s0('G14'); k = kel('G14', 'o da kafasında'); g = kel('G14', 'görmemişti'); cx = 900+(t-a)*120; v = sm(t, k-.1, k+3.2); yaz_arka(b, t, cx*1.6, 1.05, bul_=max(.02, 1-1.6*v)); cayir_(b, cx*2.2, 1., 760); w = 1-.75*sm(t, g, g+1.6); hp = 5*abs(math.sin(t*5.2)); f = (t-a)*6.
    if v > 0:
        b.sis(dik(-100, -100, W+100, 470), rgb('1d4a86'), .82*v*w, 90); ciz(b, VEN, v, 3.6, w); xg = lerp(300, 1500, ln(t, k+1.4, g+3)); b.save(); b.tasi(xg, 462+4*math.sin(t*2)); ciz(b, GOND, sm(t, k+1.2, k+2.4), 3.4, w); [b.altin(egri([(-170+120*i, 40+10*(i % 2)), (-120+120*i, 34+10*(i % 2)), (-70+120*i, 42+10*(i % 2))], False), 2.4, .7*v*w) for i in range(3)]; b.restore()
    b.save(); b.tasi(-130, 92-hp); q = 2*math.sin(t*1.6); yaz_ = sm(t, kel('G14', 'Yolda')-.2, kel('G14', 'Yolda')+.4)
    b.boya(egri([(320, 860, 's'), (300, 640), (360, 560), (980, 560), (1580, 560), (1640, 640), (1620, 860, 's')]), rgb('7a3428'), h=10, kab=50, doku='kumas'); b.altin(egri([(320, 860), (300, 640), (360, 560), (980, 560), (1580, 560), (1640, 640), (1620, 860)], False), 4, .9)
    bust(b, 740, 520+q, 1.02, 1, rgb('4a6a86'), SUT, rgb('d8a83a'), KISI['mihg']['ten'], uz=440); bas_(b, 746, 524+q, 1.02, 1, .16, 'mihg', golge=.1, goz=.62*goz_kirp(t, 31), bak=(.4, .9), gul=.3, kas=.2, cat=.1); bust(b, 1200, 522-q, 1.02, -1, rgb('5a7a4e'), SUT, NAR, KISI['fedg']['ten'], uz=440); bas_(b, 1194, 526-q, 1.02, -1, .10+.05*v, 'fedg', golge=.1, goz=(.9+.2*v)*goz_kirp(t, 32), bak=(.3, -.9*sm(t, k-.6, k)), gul=.35+.3*v, kas=.5*v, agiz=.14*v)
    b.boya(egri([(250, 860, 's'), (240, 800), (960, 786), (1690, 800), (1680, 860, 's'), (1600, 1000), (960, 1020), (330, 1000)]), rgb('5a241c'), h=12, kab=50, doku='tem', aci=.05); b.altin(egri([(240, 804), (960, 790), (1690, 804)], False), 5, .9); [sus(b, 960+q_*330, 910, 1., 0, q_ if q_ else 1) for q_ in (-1, 1)]; P = [(800, 800), (960, 782), (990, 850), (820, 868)]; kagit(b, P, 4, satir=4, yazili=.3+.7*yaz_); dx = 24*math.sin(t*6.)*yaz_; bkol(b, 740, 520+q, 1.02, 1, -1, (-90, 400), (128+dx, 330), rgb('4a6a86'), 'kalem', tohum=3); tuy(b, 912+dx, 846, 0.); b.restore(); b.save(); b.tasi(-130, 0); at(b, 2116, 1250, 2.05, 1, (t-a)*7.2, col=rgb('8a5a3a'), yur=1., t=t, tohum=6, dizgin=rgb('8c2a22'), goz=.8); [b.boya(kalem([(1600, 986+d_-hp*.5), (1760, 962+d_), (2120, 946+d_)], 20, 15), kar(rgb('4a2a1c'), (20, 10, 8), k_), h=6, kab=7, doku='tem') for d_, k_ in ((-34, .35), (0, 0))]; b.cizgi(egri([(1560, 846-hp), (1760, 842), (2140, 720)], False), rgb('7a2a22'), 7, 1, 1.); [teker(b, x, 1110, 170, f, 12) for x in (420, 1500)]; b.restore(); cer(b, t); return b, dict(YAZ_L)
def _oda_m(b):
    """Mihail'in yemek odası: sabah, buzlu pencere, semaver."""
    b.boya(tum(), rgb('b4694a'), doku='kumas', aci=1.5); r = rg(5, 5); [b.altin(yaprak(80+150*(i % 13)+75*((i//13) % 2), 60+110*(i//13), -1.57+k*.7, 22, 6), dolu=True, a=.28, h=.6) for i in range(78) for k in (-1, 0, 1)]; b.sis(tum(), rgb('3a1420'), .16, 1); pencere(b, 1330, 330, 330, 420, isik=rgb('cfe4f4'), gece=rgb('a9c8e4'), demir=False, tohum=9, buz=.7); [b.boya(egri([(1330+k*250, 90, 's'), (1330+k*330, 90, 's'), (1330+k*350, 620), (1330+k*230, 640), (1330+k*200, 380), (1330+k*120, 200), (1330+k*60, 110)]), rgb('e8d8b8'), h=9, kab=30, doku='kumas') for k in (-1, 1)]; b.boya(dik(960, 60, 1700, 96, 10), rgb('5a2c1c'), h=6, kab=10, doku='tem')
def _masa_m(b):
    """Örtülü masa: ışık alan üst yüz, altında sarkan örtü. Eşyalar üst yüzde, gölgeleriyle."""
    OR = rgb('f4ead8'); b.boya(dik(-60, 980, W+60, H+60), kar(OR, rgb('7a5a6a'), .30), h=5, kab=20, doku='kumas'); [kivrim(b, [(60+170*i, 992), (52+172*i, 1100)], 26, kar(OR, rgb('7a5a6a'), .30), None, 2, a=.5) for i in range(12)]
    b.boya(egri([(-60, 838, 's'), (960, 826, 's'), (1980, 838, 's'), (1980, 990, 's'), (1500, 996), (960, 992), (420, 996), (-60, 990, 's')]), OR, h=6, kab=14, doku='duz', ton=(0, 830, 0, 990, kar(OR, rgb('c89a7a'), .18))); b.sis(dik(-60, 826, W+60, 852), rgb('6a3a34'), .34, 12); b.altin(egri([(-60, 990, 's'), (420, 996), (960, 992), (1500, 996), (1980, 990, 's')], False), 3, .8)
    [b.sis(daire(x, y, rx, ry), rgb('4a2a34'), .42, 10) for x, y, rx, ry in ((1352, 918, 150, 20), (532, 936, 140, 20))]; semaver(b, 1330, 910, 1.65); b.boya(daire(520, 926, 124, 24), (255, 255, 252), h=4, kab=10, doku=None); b.altin(daire(520, 926, 124, 24), 2.4); [b.boya(daire(490+34*(i % 3), 914-14*(i//3), 22, 15), rgb('c98a48'), h=6, kab=9, doku='tem') for i in range(5)]
def cay(t, S):
    """G15-G16: Mihail çay içer, hiçbir şeyden habersiz. Bardağın buharı altın yazıya döner; başını kaldırır."""
    b = Lake(S); a = s0('G15'); m = s0('G16'); y = sm(t, kel('G16', '"Son')-.3, s1('G16')); kl = sm(t, kel('G16', '"Son')+1.2, kel('G16', '"Son')+2.6); ic = sm(t, a+2.4, a+3.6)*(1-.34*sm(t, a+5.0, a+6.2))*(1-sm(t, m-.4, m+.6)); yd = sm(t, a+3.4, a+4.)*(1-sm(t, a+4.8, a+5.4)); z = 1.04+.05*sm(t, a, s1('G16')+3); b.save(); kamera(b, 930, 545, z); kat(b, 'oda_m', _oda_m); q = 3*math.sin(t*1.4); bust(b, 660, 450+q, 1.22, 1, rgb('4a6a5e'), SUT, None, KISI['mihail']['ten'], yaka='halat', uz=560); bas_(b, 667, 454+q, 1.22, 1, .14-.10*ic-.16*kl, 'mihail', isik=1, golge=.15, goz=lerp(.6, 1., kl)*goz_kirp(t, 33), bak=(.4+.3*kl, .8-1.*kl), gul=.15, kas=.2+.35*kl); kat(b, 'masa_m', _masa_m); bx, by = lerp(1040, 772, ic), lerp(906, 606, ic); (b.sis(daire(bx+14, 944, 62, 10), rgb('4a2a34'), .4*(1-ic), 7) if ic < 1 else None)
    b.save(); b.tasi(bx, by); b.don(-.30*yd); b.tasi(-bx, -by); b.boya(dik(bx-40, by-84, bx+40, by+30, 8), rgb('b0501e'), a=.92, h=8, kab=16, doku=None, ton=(bx-40, 0, bx+40, 0, rgb('ec9a3c'))); b.altin(dik(bx-44, by-30, bx+44, by+36, 6), dolu=True, h=7); b.altin(dik(bx-40, by-84, bx+40, by-30, 6), 2); b.restore(); kol(b, [(800, 716+q), (lerp(836, 850, ic), lerp(806, 790, ic)), (lerp(880, 936, ic), lerp(896, 852, ic)), (lerp(bx-50, bx+30, ic), by+lerp(8, 44, ic))], 118, 88, rgb('4a6a5e'), 'tut', 1.12, yon=1 if ic < .5 else -1, tohum=5, ela=lerp(.02, -2.2, ic), omz=True)
    for i in range(9): w = (t*.22+i/9) % 1; b.sis(daire(bx+22*math.sin(w*6+i)+30*w, by-96-300*w, 13+34*w, 20+36*w), (255, 246, 232), .30*(1-w)*math.sin(math.pi*min(1, w*4))*(1-.6*y), 12)
    if y > 0:                                                                              # buharın içinden yazı
        r = rg(77, 1); L = []
        for i in range(5):
            X = 1196+(26, 8, -4, -14, -20)[i]; Y = 210+66*i; end = X+(220, 262, 284, 300, 170)[i]
            while X < end: w = min(r.uniform(36, 84), max(30, end-X)); L.append(egri([(X+w*j/7, Y+(-14 if j % 2 else 9)*r.uniform(.4, 1.2)-6*math.sin(j+i)) for j in range(8)], False)); X += w+18
        k = sm(t, s1('G16')+1.2, s1('G16')+3.); b.sis(dik(1170, 160, 1500, 540), rgb('2a3a5a'), .42*min(1, y*3)*(1-k), 60); ciz(b, L[::1], y, 4.2, 1-k)
    b.restore(); cer(b, t); return b, dict(key=(.55, -.5, .66), kr=(1.10, 1.02, .92), ort=(.40, .36, .38), cila=.22, cx=1500, esik=.95, kos=.4, parla=.5)
# ---- beyaz gece + dört yıl: aynı pencere
MEV = [('f2c6d2', 'b9c4ea'), ('e2b27a', '7a86a8'), ('8aa0c8', '3a4a78'), ('b8d8b0', '7ab0d8'), ('f0b070', 'a05a6a'), ('7a90b8', '2c3a64'), ('d8c0e0', '90a8d8'), ('c88a5a', '5a6a90'), ('6a80a8', '222e54')]
def _oda_b(b):
    b.boya(tum(), rgb('6a6a8c'), doku='kumas', aci=1.5, ton=(0, 0, W, 0, rgb('8a7a94'))); b.boya(dik(-60, 900, W+60, H+60), rgb('5a4038'), h=3, kab=20, doku='tem', aci=.02); b.altin(yol([(-60, 900), (W+60, 900)]), 2, .6)
    [b.altin(yaprak(80+150*(i % 13)+75*((i//13) % 2), 60+110*(i//13), -1.57+k*.7, 22, 6), dolu=True, a=.24, h=.6) for i in range(104) for k in (-1, 0, 1) if 60+110*(i//13) < 880]
    b.boya(dik(250, 760, 860, 790, 4), rgb('6e4630'), h=6, kab=8, doku='tem'); [b.boya(dik(x, 786, x+26, 1000), rgb('5c3826'), h=5, kab=8, doku='tem', aci=1.5) for x in (280, 806)]; [kagit(b, [(300+6*i, 742-9*i), (470+4*i, 740-9*i), (478+4*i, 758-9*i), (296+6*i, 760-9*i)], i, yazili=0) for i in range(5)]; b.boya(dik(700, 690, 720, 762, 4), rgb('f4ead0'), h=5, kab=8, doku=None); b.altin(daire(710, 764, 30, 7), dolu=True, h=4)
    b.boya(dik(1330, 190, 1700, 902, 6), rgb('3f2c28'), h=6, kab=20, doku='tem', aci=1.5); b.altin(dik(1330, 190, 1700, 902, 6), 2.6, .8)
def _pen_b(b, a_, c_, u):
    q = dik(300, 130, 760, 640, 10); b.boya(q, rgb(c_), doku='duz', ton=(0, 130, 0, 640, rgb(a_))); b.save(); b.kirp(q); b.boya(dik(260, 560, 800, 660), kar(rgb(c_), rgb(a_), .4), doku='duz'); [b.boya(dik(300+66*i, 520-34*(i*3 % 4), 362+66*i, 600), kar(rgb(c_), (60, 50, 90), .35), h=3, kab=6, doku=None) for i in range(7)]; b.boya(kalem([(520, 560), (520, 380)], 10, 3), kar(rgb(c_), (60, 50, 90), .45), doku=None); b.altin(kalem([(520, 400), (520, 330)], 5, 1), dolu=True); b.restore(); [b.boya(dik(*k, 4), rgb('efe6da'), h=6, kab=8, doku=None) for k in ((284, 114, 776, 134), (284, 636, 776, 664), (284, 114, 304, 660), (756, 114, 776, 660), (522, 134, 538, 640))]; [b.boya(dik(304, y_, 756, y_+10), rgb('efe6da'), h=5, kab=5, doku=None) for y_ in (250, 420)]; b.altin(q, 1.8, .6)
NE_ = lambda: s0('G03')-5.9
def ne_denir(t, S):
    """G03: kucak çözülür, yüz yüzeler. İkisi aynı anda söze başlar, ikisi de susar; bir daha; sonra gülerler. Soru gülüş sönerken gelir."""
    b = Lake(S); a = NE_(); e = G0(28.6); arka_s(b, t, 900, 480, 1.62+.07*sm(t, a, e), kub=-900, gx=-900); q = 3*math.sin(t*1.5); T = t-a; ac = lambda u, p: sm(u, p, p+.28)*(1-sm(u, p+.6, p+.8)); sas = sm(T, 1.9, 2.15)*(1-sm(T, 2.45, 2.7))+sm(T, 3.35, 3.6)*(1-sm(T, 3.8, 4.1)); in_ = sm(T, 5.6, 7.2); g = sm(T, 3.6, 4.4)*(1-.6*in_); hh = g*7*max(0, math.sin((T-3.7)*9.5))*(1-sm(T, 5.2, 5.9))*(T > 3.7); X1, X2 = 620, 1300
    for k, X, yn, dy, gec in (('durov', X2, -1, -q, .06), ('dos', X1, 1, q, 0.)):
        sg = max(ac(T-gec, 1.2), ac(T-gec, 2.7)); L_ = 26*sg-10*sas; ka = .02+.07*sg-.05*sas+.025*g*math.sin(max(0, T-3.7)*4.7)*(1-in_)+.06*in_
        gbust(b, X+yn*L_*.8, 480+dy-hh, 1.62, yn, ten=KISI[k]['ten'], uz=800, a=.05*sg*yn); bas_(b, X+yn*(8+L_), 484+dy-hh*1.3, 1.62, yn, ka, k, golge=.25, goz=lerp(lerp(1., 1.12, sas), .5, g*(1-in_))*(1-.35*in_)*goz_kirp(t, 4 if yn > 0 else 21), bak=(.7*(1-.3*in_), .05+.6*in_), agiz=.40*sg*(.6+.4*math.sin(t*15))+.22*g*(1-sm(T, 5., 5.9)), kas=.25+.6*sas-.1*g, gul=.95*g+.15*sas, allik=.4)
        nefes(b, X+yn*185, 600+dy, t, 1.3, yon=yn, a=.6, tohum=3 if yn > 0 else 8)
    kar_yag(b, t, 90, 47, 56, (2, 6), -30, .9); cer(b, t); return b, dict(ASKER_L)
def beyaz_gece(t, S):
    """G17-G18: kararmayan gece, zil, iki genç, üç kişilik kucak. Sonra aynı pencerede dört yılın mevsimleri akar, o hep orada."""
    b = Lake(S); a = s0('G17'); zl = kel('G17', 'Zil'); g = kel('G17', '"Bu uykudan'); c = kel('G17', 'boynuna'); d = kel('G18', 'Ne oldu'); e = s1('G18'); u = sm(t, zl+.6, c+.6); git = sm(t, G0(210.6), G0(212.4)); n = ln(t, kel('G18', 'dört yıl')+.2, e+.4)*8; i = min(8, int(n)); fr = sm(n-i, .55, 1.) if i < 8 else 0; ca, cb = MEV[i], MEV[min(8, i+1)]; ka = tuple(int(v) for v in kar(rgb(ca[0]), rgb(cb[0]), fr)); kb_ = tuple(int(v) for v in kar(rgb(ca[1]), rgb(cb[1]), fr)); h_ = lambda c: '%02x%02x%02x' % c; z = 1.05+.05*sm(t, a, e); b.save(); kamera(b, 940, 530, z); kat(b, 'oda_b', _oda_b); _pen_b(b, h_(ka), h_(kb_), 0)
    g0 = 1-sm(n, .2, 1.4); b.save(); b.kirp(dik(304, 134, 756, 636)); b.sis(daire(640, 520, 200, 120), rgb('ffd9b0'), .9*g0, 50); b.altin(yol([(304, 604), (756, 604)]), 2, .5*g0); [b.altin(ince([(330+60*i, 616+7*(i % 2)), (390+60*i, 616+7*(i % 2))], 2.4), a=.7*g0, dolu=True) for i in range(7)]; b.restore()
    b.isik(yol([(300, 640), (760, 640), (1180, 1080), (420, 1080)], True), ka, .20, 60); T1_, T2_ = G0(210.2), G0(212.6); kp = sm(t, zl+.7, zl+1.4)*(1-sm(t, T2_-.2, T2_+.7))   # kapı içeri doğru açılır, ardında bekleyenler görünür
    q = 2.5*math.sin(t*1.5); yas = sm(n, 0, 8); yk_, gk_, _ = cevir(t, zl+.3, -1) if t < G0(200) else cevir(t, G0(212.6), 1); uz_ = {'grg': (zl+1.35, c+.35, T1_+.5, T2_-.1), 'nek': (zl+1.9, c+.9, T1_, T2_-.5)}
    vk = {k: sm(t, *z_[:2])*(1-sm(t, *z_[2:])) for k, z_ in uz_.items()}; gor = zl+.6 < t < T2_+.8; dis_ = lambda k: uz_[k][0]+.25 < t < uz_[k][3]-.12; gc = lambda k: cevir(t, uz_[k][2]-.1, -1)
    kn = sm(t, g-.05, g+.1)*(1-sm(t, kel('G17', 'deyip')-.1, kel('G17', 'deyip')))*max(0, math.sin(t*12)); GX = lerp(620, 690, sm(t, zl+.6, c+.35)*(1-sm(t, T1_+.3, T2_)))
    def biri(k, col, X, Y, s_, a, **f):                                                    # kapıda küçük, yaklaştıkça büyür
        yn, gz_, _ = gc(k); bust(b, X, Y, s_, yn, col, SUT, None, KISI[k]['ten'], uz=1120, a=a*yn); bas_(b, X+6*yn, Y+4, s_, yn, a*yn, k, **{**dict(golge=.15, isik=1), **f, 'goz': f.get('goz', 1.)*gz_})
    def grg(): v = vk['grg']; biri('grg', rgb('7c6a32'), lerp(1515, 1046, v), lerp(500, 456, v)-q, lerp(.60, 1.10, v), -.04*v, goz=1.05*goz_kirp(t, 12), gul=.8, kas=.7, agiz=.10+.35*kn, bak=(.7, 0))
    def nek(): v = vk['nek']; biri('nek', rgb('2f3f5e'), lerp(1515, 1400, v), lerp(496, 470, v)+q, lerp(.60, 1.02, v), -.05*v, goz=goz_kirp(t, 9), gul=.7, kas=.6, agiz=.2*(1-v), bak=(.7, .1))
    if kp > 0:
        b.boya(dik(1346, 206, 1684, 900), rgb('d8b890'), doku='duz')
        if gor: b.save(); b.kirp(dik(1346, 206, 1684, 900+180*sm(t, zl+1.2, zl+1.6)*(1-sm(t, T2_-.4, T2_-.1)))); [f_() for k, f_ in (('nek', nek), ('grg', grg)) if not dis_(k)]; b.restore()
        b.save(); kanat(b, 1346, 1684, 206, 900, kp)
    else: b.save()
    b.boya(dik(1346, 206, 1684, 900, 4), rgb('7a4a34'), h=6, kab=20, doku='tem', aci=1.5); [b.altin(dik(1380, y0, 1650, y1, 6), 2.4, .7) for y0, y1 in ((250, 500), (540, 860))]; b.altin(daire(1652, 560, 12), dolu=True, h=6); b.restore(); zs = math.sin(t*38)*.35*sm(t, zl, zl+.05)*(1-sm(t, zl+.9, zl+1.4)); b.save(); b.tasi(1112, 118); b.don(zs); b.altin(yol([(0, 0), (0, 26)]), 3); p = egri([(-26, 74, 's'), (-20, 40), (0, 24), (20, 40), (26, 74, 's'), (0, 80)]); b.altin(p, dolu=True, h=8); b.altin(daire(6*zs*8, 84, 7), dolu=True, h=4); b.restore()
    if dis_('grg'): grg()
    v = vk['grg']; k_ = sm(v, .5, 1); ag = .03*k_
    bust(b, GX, 474+q, 1.2, 1, rgb('5a4a6a'), SUT, None, KISI['genc']['ten'], yaka='halat', uz=900, a=ag); bas_(b, GX+6, 478+q, 1.2, yk_, .03+ag, 'genc', golge=.2+.3*yas, goz=lerp(.8, 1.1, v)*goz_kirp(t, 4)*gk_, bak=(.7, -.1+.5*yas), gul=.55*v-.35*yas, kas=.3+.5*v+.3*yas, allik=.3)
    if dis_('nek'): nek(); vn = vk['nek']*(1-sm(t, T1_-.9, T1_-.2)); vk_ = vk['nek']; bkol(b, lerp(1515, 1400, vk_), lerp(496, 470, vk_)+q, lerp(.60, 1.02, vk_), gc('nek')[0], -1, (-210, 500), (-150, 700), rgb('2f3f5e'), 'gevsek', ela=1.3, tohum=8, manset=SUT)
    b.restore(); b.sis(tum(), rgb('1a1830'), .28*yas, 1); cer(b, t); L = dict(key=(-.6, -.35, .7), kr=tuple(.55+.0021*v_ for v_ in ka), ort=(.38, .38, .48), cila=.22, cx=500, esik=.95, kos=.42, parla=.5); return b, L
def sarilis(t, S):
    """G17: kucak yakından. Ortada o, iki yanda iki genç; kollar göğsünde çapraz. Üçü birlikte sallanır, gözler dolar."""
    b = Lake(S); c = kel('G17', 'boynuna'); T1_ = G0(210.2); z = 1.0+.07*sm(t, c-1, T1_+.5); u = sm(t, c-.7, c+.5); g = sm(t, c+.6, c+2.2); sal = math.sin((t-c)*2.1); q = 8*sal; pat = sum(math.sin(math.pi*ln(t, c+z_, c+z_+.30)) for z_ in (2.5, 2.95, 3.4)); ac = sm(t, c+3.9, c+4.6); n1, n2 = math.sin((t-c)*1.5+.6), math.sin((t-c)*1.7+2.2); omz_ = sm(t, c+1.4, c+3.2); b.save(); kamera(b, 960, 540, 1.75); b.tasi(424, 90); kat(b, 'oda_b', _oda_b); _pen_b(b, MEV[0][0], MEV[0][1], 0); b.restore(); b.sis(tum(), rgb('3a2a4a'), .30, 1); b.isik(daire(420, 420, 620, 520), (255, 205, 160), .30, 160)
    b.save(); kamera(b, 960, 540, z); b.tasi(960, 1100); b.don(.020*sal); b.tasi(-960, -1100); K1, K2 = rgb('7c6a32'), rgb('2f3f5e'); X1, X2 = lerp(420, 606, u), lerp(1520, 1322, u); a1, a2 = lerp(-.02, .17, u), lerp(-.02, .15, u)
    bust(b, X1, 500, 1.62, 1, K1, SUT, None, KISI['grg']['ten'], uz=700, a=a1*.4); bust(b, X2, 520, 1.62, -1, K2, SUT, None, KISI['nek']['ten'], uz=700, a=-a2*.4)
    kol(b, [(lerp(300, 800, u), 930), (lerp(420, 900, u), 850), (lerp(620, 980, u), 830+q), (lerp(700, 1040, u), 850+q)], 170, 124, K1, None, 1.5, tohum=5, manset=None)
    bust(b, 960, 520+q, 1.78, 1, rgb('5a4a6a'), SUT, None, KISI['genc']['ten'], yaka='halat', uz=700); bas_(b, 968, 526+q, 1.78, 1, .02-.05*g, 'genc', golge=.1, isik=1, goz=lerp(lerp(1.15, .10, sm(t, c+.9, c+2.)), .95, ac)*goz_kirp(t, 4), bak=(.2-.5*ac, -.2*u-.35*ac), gul=.3+.5*g+.2*ac, kas=.9, allik=.5, agiz=.10*(1-g))
    bas_(b, X1+10+16*omz_, 506+5*n1, 1.62, 1, a1+.05*omz_+.018*n1, 'grg', golge=.1, isik=1, goz=lerp(.7, .08, u), gul=.8, kas=.8, allik=.6, bak=(.6, .1)); bas_(b, X2-10-14*omz_, 526+5*n2, 1.62, -1, a2+.05*omz_+.018*n2, 'nek', golge=.15, isik=1, goz=lerp(.8, .10, sm(t, c, c+1.2)), gul=.6, kas=.8, allik=.5, bak=(.6, .1))
    kol(b, [(lerp(1700, 1500, u), 900), (lerp(1640, 1370, u), 1000), (lerp(1500, 1110, u), 960), (lerp(1420, 850, u)-10*pat, 850+q-26*pat)], 190, 124, K2, 'gevsek', 1.55, ten=KISI['nek']['ten'], yon=1, tohum=8, manset=SUT, ela=math.pi+.28)
    for i, (xx, yy, s_) in enumerate(((X1-46+16*omz_, 536+5*n1, 0), (X2+36-14*omz_, 556+5*n2, .5), (926, 566+q, .8))):   # "neredeyse ağlıyorlardı": akmayan, parlayan bir damla
        w = sm(t, c+1.6+s_, c+2.4+s_); (b.isik(daire(xx, yy, 13, 11), (255, 240, 220), .8*w, 6), fir(b, daire(xx, yy, 6, 8), (240, 248, 255), .8*w)) if w > 0 else None
    b.restore(); cer(b, t); return b, dict(key=(-.6, -.35, .7), kr=(1.10, .95, .98), ort=(.40, .38, .46), cila=.22, cx=500, esik=.95, kos=.42, parla=.5)
def ya_olmesem(t, S):
    """G19-G20: kar havada durur, her tane altın bir dakika olur; öfkeyle hepsi düşer."""
    b = Lake(S); a = s0('G19'); k = kel('G19', 'Hepsi'); f = s0('G20'); of = sm(t, f+.2, f+1.6); g = sm(t, k-.6, k+1.8); dus = max(0, t-kel('G20', 'öfkeye')); arka_s(b, t, 900, 480, 1.6, kub=1620); b.sis(tum(), rgb('14122a'), .55*g*(1-.4*of), 1); q = 3*math.sin(t*1.5)*(1-of); X = 860; z = 1+.10*sm(t, a, f+3); b.save(); b.tasi(960, 540); b.olc(z); b.tasi(-960, -540); gbust(b, X, 520+q, 1.75, 1, ten=KISI['dos']['ten'], uz=800); bas_(b, X+8, 524+q, 1.75, 1, .03-.10*g*(1-of)+.05*of, 'dos', golge=.35, goz=(1.+.15*g*(1-of)-.25*of)*goz_kirp(t, 4), bak=(.75, -.45*g*(1-of)+.1), kas=.4+.5*g-1.4*of, cat=.95*of, gul=.4*g*(1-of)-.4*of, agiz=.10*g*(1-of)); b.restore()
    r = rg(101, 7); T = a+.6; yv = lambda w: 60*w                                         # duran, altına dönen taneler
    for i in range(330):
        x0, y0, h, rr, d = r.uniform(0, W), r.uniform(-1500, H), r.uniform(.6, 1.4), r.uniform(2.4, 5.6), r.random(); ts = min(t, k)-0; ya = (y0+80*h*(ts-(a-8))) ; ya = ya+80*h*max(0, min(t, k+2)-k)*.35; yy = ya+(dus**2)*520*h if dus > 0 else ya; yy = yy if yy < H+30 else 1e9
        if yy < -20 or yy > H+20 or (abs(x0-X-10) < 200 and abs(yy-520) < 290): continue
        gi = sm(t, k-.4+2.2*d, k+.6+2.2*d); R = rr*(1+1.9*gi); (b.sis(daire(x0, yy, rr), (245, 248, 255), .9*(1-gi), 1) if gi < 1 else None)
        if gi > 0: b.altin(daire(x0, yy, R), dolu=True, a=gi, h=6); b.isik(daire(x0, yy, R*2.6), (255, 200, 110), .30*gi*(1-of), 6)
    nefes(b, X+230, 650, t, 1.6, a=.7*(1-.7*g+.7*of), tohum=3); cer(b, t); return b, harman(dict(ASKER_L), dict(ASKER_L, ort=(.34, .30, .40)), g)
SAY = [(i, 0) for i in range(5)]+[(i+.5, 1) for i in range(4)]+[(i+1, 2) for i in range(3)]+[(1.5, 3), (2.5, 3)]+[(2., 4)]      # yenin üstünde birikişi: sıra, kat
def SAY_T(): a = s1('G19')+.5; return [a+.36*i for i in range(len(SAY))]
def sayar(t, S):
    """G19 sonu: dakikalar birer birer boş yenine konar; dudağıyla sayar. Biri kayar, düşürmeden yakalar. Öfke gelince kol iner, hepsi saçılır."""
    b = Lake(S); T = SAY_T(); n = len(T); ka = 2*T[-1]-T[-2]+.35; of = sm(t, s0('G20')+.1, s0('G20')+1.2); du = max(0, t-kel('G20', 'öfkeye')-.05); arka_s(b, t, 900, 470, 2.1, kub=1800); b.sis(tum(), rgb('14122a'), .52, 1); r = rg(77, 3)
    for i in range(70): x0, y0, v, R, f = r.uniform(0, W), r.uniform(-200, H), r.uniform(6, 20), r.uniform(6, 15), r.uniform(0, 6.3); y = (y0+v*(t-550)) % (H+240)-120+900*du*du*(.6+.05*v); x = x0+26*math.sin(t*.5+f); (b.isik(daire(x, y, R*2.4), (255, 196, 100), .26*(1-of), 9), b.altin(daire(x, y, R), dolu=True, a=.8, h=6)) if y < H+30 and not (abs(x-700) < 270 and abs(y-560) < 370) else None
    kay = ln(t, ka, ka+.95); dal = math.sin(math.pi*sm(kay, .18, 1.))*(kay > 0); s_ = max(range(n), key=lambda i: -abs(t-T[i]-.12)); son = ln(t, T[s_]-.38, T[s_]); vur = math.exp(-max(0, t-T[s_])*7)*(t >= T[s_]); ya = T[0]-.4 < t < T[-1]+.3; gz = lerp(-.55, .62, son) if ya else .62; ky = sm(t, ka, ka+.12)*(1-sm(t, ka+.9, ka+1.3)); q = 3*math.sin(t*1.5)
    X, Y, z = 690, 560+q, 2.12; gbust(b, X, Y, z, 1, ten=KISI['dos']['ten'], uz=700); bas_(b, X+8, Y+4, z, 1, .06+.05*ky-.10*of, 'dos', golge=.35, goz=(.98+.24*ky-.30*of)*goz_kirp(t, 4), bak=(.8, gz*(1-of)), kas=.6+.3*ky-1.7*of, cat=.95*of, gul=(.25+.30*sm(t, ka+1., ka+1.6))*(1-of)-.4*of, agiz=(.16*vur*ya+.20*ky)*(1-of))
    gir = 1-sm(t, T[0]-1.0, T[0]-.35); ini = sm(du, 0, .30); ox, oy = 26*dal+20*ini, 40*dal+330*ini+420*gir+5*vur*ya; uc = (332+ox/z, 118+oy/z); yen(b, X, Y, z, 1, 1, (36, 222+(.35*oy)/z), uc, tohum=4, w1=128, L=104, sal=16*math.sin(t*1.1)+60*dal); PX, PY = X+uc[0]*z-214, Y+uc[1]*z-78
    b.isik(daire(PX+84, PY-40, 170, 110), (255, 200, 110), .34*sm(t, T[0], T[-1])*(1-of), 46)
    for i, (u, kt) in enumerate(SAY):
        w = ln(t, T[i]-.55, T[i]); R = 21
        if w <= 0: continue
        hx, hy = PX+u*2*R*.98, PY-kt*R*1.72+10*(4-u)/4; x, y = hx+(1-w)*30*math.sin(i*2.3), lerp(hy-520, hy, w*w)-(7*abs(math.sin((t-T[i])*14))*math.exp(-(t-T[i])*9) if w >= 1 else 0)
        if i == n-1 and kay > 0: p = [(hx, hy), (hx+92, hy+74), (hx+150, hy+96), (hx+182, hy+176), (hx+186, hy+196), (hx+150, hy+100)]; f = min(4.999, kay*5); j = int(f); x, y = lerp(p[j][0], p[j+1][0], f-j), lerp(p[j][1], p[j+1][1], f-j)
        if du > 0: d_ = max(0, du-.012*i); x += (260*math.sin(i*1.9)+90)*d_; y = hy-330*ini-(330+60*math.cos(i*3.1))*d_+1500*d_*d_
        if y < H+40: (b.isik(daire(x, y, R*1.9), (255, 200, 110), .34*(1-w)*(1-of), 8) if w < 1 else None); b.altin(daire(x, y, R), dolu=True, a=min(1, w*4), h=9); b.altin(daire(x, y, R*.62), 1.8, .8)
    nefes(b, X+300, 700, t, 2., a=.45*(1-of)+.8*of, tohum=3); kar_yag(b, t, 34, 47, 40, (3, 7), -30, .6); cer(b, t); return b, harman(dict(ASKER_L), dict(ASKER_L, ort=(.34, .30, .40)), 1-.6*of)
# ---- son dakika: söz yok
KUB_T = 96.                                                                              # kubbe topuzunun tepesi (dünya)
SON_ = [253.8, 260.8, 267., 273., 279., 285., 290.2, 295., 300.4]                       # kubbe duman tane serçe çocuk asker arı kubbe
def bak_(t, S):
    """G21: başını kaldırır; gözler açılır."""
    b = Lake(S); a = s0('G21'); u = sm(t, a, kel('G21', 'Sen')+.6); arka_s(b, t, 1140, 420-60*u, 1.5, kub=1500, g=.5*u); q = 3*math.sin(t*1.5); X = 760; z = 1.7+.25*u; gbust(b, X, 560+q, z, 1, ten=KISI['dos']['ten'], uz=700); bas_(b, X+8, 564+q, z, 1, .06-.16*u, 'dos', golge=.35-.2*u, goz=(.6+.5*u)*goz_kirp(t, 4), bak=(.7, .5-1.1*u), kas=.2+.4*u, agiz=.08*u); yz = daire(X+60, 560, 260, 300); b.isik(yz, (255, 196, 120), .16*u, 90); nefes(b, X+240, 700, t, 1.7, a=.6, tohum=3); kar_yag(b, t, 70, 46, 40, (2, 6), -24, .9); cer(b, t); return b, dict(ASKER_L)
def kubbe_(t, S, son=False):
    """Kubbede ışık. Son kez: ışık bütün boyanın altından geçer."""
    b = Lake(S); t0 = G0(SON_[7] if son else SON_[0]); u = sm(t, t0-.4, t0+6.6); g = .35+.65*sm(t, t0+.3, t0+3.); z = (2.5-.0*u) if not son else lerp(2.5, 1.0, sm(t, t0, t0+5.2)); cx, cy = (1140+lerp(-40, 30, u), 230) if not son else (lerp(1140, 960, sm(t, t0, t0+5.2)), lerp(230, 545, sm(t, t0, t0+5.2))); b.save(); kamera(b, cx, cy, z); meydan_arka(b, t, cx, z, g=g)
    if son and z < 2.: kat(b, 'sahnem', _sahnem_, 1.); [mahkumg(b, i, 600+68*i, SY0+42+44*(i % 2), .285, 1, t) for i in range(10)]; [bagli(b, k, x, y+4, .30, t, 1.) for (x, y), k in zip(DIREK, ('momb', 'gri', 'pet'))]
    if not son:                                                                            # tepedeki topuza bir serçe konar; kubbenin omzundan ince bir kar kayar
        T = t-t0; tx, ty = 1140, KUB_T; u_ = sm(T, 1.6, 3.2); v_ = max(0, T-5.7)
        if u_ < 1: ucan(b, lerp(tx+330, tx, u_), lerp(ty-46, ty, u_)-34*math.sin(math.pi*u_), .40, -1, t*24, lerp(-.1, -.45, u_)) if u_ > 0 else None
        elif v_ <= 0: b.save(); b.tasi(tx, ty+2.4*math.exp(-(T-3.2)*6)); serce(b, 0, 0, .40, -1, t*.9, 1, 0); b.restore()
        else: ucan(b, tx-560*v_**1.4, ty-150*v_, .40, -1, t*26, -.35)
        r = rg(48, 3); k0 = 3.25; [fir(b, daire(tx+(26+58*w_)+r.uniform(-7, 7), ty+44+120*w_**1.6+r.uniform(-7, 7), r.uniform(1.5, 4.2)), (250, 250, 255), .95*(1-sm(w_, .75, 1))) for w_ in [ln(T, k0+.02*i_, k0+1.1+.02*i_) for i_ in range(46)] if 0 < w_ < 1]
    b.restore(); kar_yag(b, t, 70, 47, 34, (2, 5), -20, .85); f = sm(t, t0+1.2, t0+5.) if son else 0; cer(b, t); return b, dict(ASKER_L, dikkat=.92*f if son else 0., varak=((t-t0)*150, 0) if son else (0, 0))
def duman_(t, S):
    b = Lake(S); t0 = G0(SON_[1]); cx, cy, z = 250+14*(t-t0), 330-9*(t-t0), 2.0; b.save(); kamera(b, cx, cy, z); L_ = cx-960/z; k = min(0, L_); b.tasi(k, 0); kat(b, 'gokm', _gokm); kat(b, 'kentm', _kentm, 1.6); b.tasi(-k, 0)
    [(duman_sutunu(b, x, y-4, h, w, t, j, 1., True), baca(b, x, y, 1.15)) for j, (x, y, h, w) in enumerate(((-60, 462, 640, 1.), (176, 446, 700, 1.25), (420, 452, 620, .95), (610, 462, 660, 1.05)))]
    r = rg(49, 5); g_ = t-t0
    for i in range(7):                                                                     # kuş sürüsü dumanların arasından geçer
        X, Y = cx-620+175*g_+60*(i % 4)-44*(i//4)+14*r.normal(), cy-40-16*g_-30*abs(i-3)+12*math.sin(t*1.3+i); v = math.sin(t*13+i*1.9); fir(b, topla([ince([(X, Y), (X-9, Y-9*v-3), (X-20, Y-15*v)], 3.4, 12, .4), ince([(X, Y), (X+9, Y-9*v-3), (X+20, Y-15*v)], 3.4, 12, .4), kalem([(X-1, Y-3), (X+1, Y+6)], 4, 2)]), rgb('2a2238'), .95)
    b.restore(); kar_yag(b, t, 50, 48, 30, (2, 5), -16, .8); cer(b, t); return b, dict(ASKER_L)
def kristal(b, x, y, R, u=1., a0=0., altin=True):
    """Altı kollu kar tanesi."""
    L = []
    for i in range(6):
        w = a0+i*math.pi/3; c, s_ = math.cos(w), math.sin(w); f = lambda p, q: (x+(p*c-q*s_)*R, y+(p*s_+q*c)*R); L.append(yol([f(0, 0), f(.98*u, 0)])); [L.append(yol([f(p, 0), f(p+l*.62, k*l)])) for p, l in ((.34, .20), (.56, .27), (.76, .16)) for k in (-1, 1) if p < u]; L.append(yol([f(.20, 0), f(.17, .10), f(.10, .173)]))
    p = topla(L); b.cizgi(p, (255, 255, 255), R*.075, .98, 1.4); b.altin(p, R*.030, .95) if altin else None
def damla_(b, x, y, R):
    """Kumaşın üstünde boncuk gibi duran su."""
    b.sis(daire(x+R*.12, y+R*.30, R*1.02, R*.86), rgb('4a3c60'), .50, 10); p = daire(x, y, R, R*.88); b.sis(p, rgb('b9c3da'), .55, 2); b.sis(daire(x+R*.2, y+R*.26, R*.66, R*.5), (255, 250, 240), .75, R*.2); b.cizgi(p, rgb('7f7a9c'), max(1.2, R*.045), .55, 1.5); b.sis(daire(x-R*.34, y-R*.36, R*.24, R*.15), (255, 255, 255), .98, max(1, R*.035)); b.altin(egri([(x-R*.72, y+R*.42), (x, y+R*.80), (x+R*.70, y+R*.40)], False), max(1, R*.04), .8)
def tane_(t, S, sk=1.):
    """Kendi kolunda bir kar tanesi; yavaşça damlaya döner."""
    b = Lake(S); t0 = G0(SON_[2]); b.boya(tum(), rgb('e9e2dc'), doku='kumas', aci=.3, ol=3.4); z = 1+.10*sm(t, t0, t0+6); b.save(); b.tasi(960, 540); b.olc(z); b.don(-.05); b.tasi(-960, -540); [(b.sis(ince(P, w), rgb('8d7f96'), .50, w*.30), b.sis(ince([(p_[0]-10, p_[1]-w*.55) for p_ in P], w*.6), (255, 252, 246), .75, w*.2), b.kabart(ince(P, w*.8), -7, w*.4)) for P, w in (([(-200, 820), (300, 420), (700, 120), (1000, -120)], 120), ([(300, 1240), (760, 900), (1300, 820), (2100, 420)], 130), ([(1300, -120), (1500, 160), (1800, 260), (2150, 240)], 90))]; b.sis(daire(960, 560, 560, 330), (255, 250, 244), .5, 120)
    dus = sm(t, t0-.5, t0+1.1); y = lerp(120, 560, dus); x = 980+70*math.sin(dus*5)*(1-dus); R = lerp(70, 190, dus); b.sis(daire(x+16, y+26, R*.8), rgb('6a5a7a'), .34*dus, 26); er = sm(t, t0+3.2, t0+6.2); (b.save(), b.kat(1-sm(er, .55, .95)) if er > .55 else b.save(), kristal(b, x, y, R*(1-.30*er), 1-.62*er, .5*(1-dus)+.1), b.restore(), b.restore()); g = sm(t, t0+1.6, t0+4.); b.isik(daire(x, y, R*1.2), (255, 214, 150), .20*g, 40); (damla_(b, x, y+4, 74*sm(er, .12, 1))) if er > .12 else None; b.restore()
    for i, (xx, yy, rr, dd) in enumerate(((420, 300, 26, .3), (1540, 760, 30, 1.6), (1250, 240, 20, 2.6), (640, 860, 22, 3.4))): w = sm(t, t0+dd, t0+dd+1.); e = sm(t, t0+dd+1.3, t0+dd+2.6); (b.save(), b.kat(w*(1-e)) if 0 < w*(1-e) < 1 else b.save(), kristal(b, xx, lerp(yy-160, yy, w), rr, 1, i, False), b.sis(daire(xx, yy, rr*.5), rgb('b8c8dc'), .5*e*(1-sm(t, t0+dd+2.6, t0+dd+4)), 8), b.restore(), b.restore()) if w > 0 and w*(1-e) > 0 else None
    cer(b, t); return b, dict(ASKER_L)
def serce_(t, S):
    """Siyah kumaşın kenarında bir serçe."""
    b = Lake(S); t0 = G0(SON_[3]); arka_s(b, t, 1180, 640, 2.5); b.sis(tum(), rgb('9fb0d0'), .25, 1); b.boya(dik(-60, 760, W+60, H+60), SIYAHK, h=8, kab=30, doku='kumas'); b.sis(dik(-60, 760, W+60, 800), rgb('6a6080'), .4, 14); b.altin(yol([(-60, 762), (W+60, 762)]), 4, .9); [kivrim(b, [(120+230*i, 780), (126+232*i, 930), (118+230*i, 1100)], 40, SIYAHK, None, 2, a=.6) for i in range(9)]; b.boya(egri([(200, 764), (420, 744), (760, 750), (900, 766)]), (246, 246, 252), h=5, kab=10, doku='kar')
    T = t-t0; T_ = (T+.4)*.78; i = int(T_); f = T_-i; hs = min(1, f*3.4); X = 640+150*(min(i, 3)+(sm(hs) if i < 3 else 0)); h = 60*math.sin(math.pi*hs) if i < 3 else 0; sr = sm(T, 3.7, 4.05)*(1-sm(T, 4.55, 4.8)); tt = max(0, T-4.95)
    if tt <= 0: b.sis(daire(X+8, 772, 92-h*.5, 13), (6, 4, 12), .55, 8); b.save(); b.tasi(X, 770-h+(10*sm(T, 4.78, 4.95))); b.olc((1+.13*sr)*(1+.012*sr*math.sin(t*60)), (1+.09*sr)*(1-.10*sm(T, 4.78, 4.95))); serce(b, 0, 0, 2.5, 1, 0. if i < 3 else t, 1, golge=0); b.restore()
    else: b.sis(daire(X+8+400*tt, 772, 92, 13), (6, 4, 12), .55*(1-min(1, tt*1.6)), 8+20*tt); ucan(b, X+760*tt+420*tt*tt, 770-560*tt-160*tt*tt, 2.5, 1, tt*31+1.2, -.45); r = rg(5, 5); [fir(b, daire(X+r.uniform(-60, 60)*(1+tt), 764-r.uniform(20, 120)*tt+260*tt*tt, r.uniform(2, 6)), (250, 250, 255), 1-min(1, tt*1.3)) for _ in range(24)]
    kar_yag(b, t, 60, 49, 34, (3, 7), -16, .9); cer(b, t); return b, dict(ASKER_L)
def cocuk_omuzda(b, x, y, s, t, sal=1., uz=900):
    """Babasının omzunda çocuk; kırmızı eldivenini kıpırdatır. (x,y) babanın başı."""
    PAL = rgb('4a3a34'); C = rgb('d8b058'); xx, yy = x+6*s, y-372*s
    kol(b, [(xx-104*s, yy+176*s), (xx-150*s, yy+250*s), (xx-84*s, yy+318*s)], 84*s, 64*s, C, None, 1., tohum=5); bust(b, xx, yy, s*.72, 1, C, SUT, rgb('8c4a5e'), KISI['cocuk']['ten'], uz=460, omuz=.86); bas_(b, xx+4*s, yy-2*s, s*.92, 1, -.05, 'cocuk', golge=.1, goz=1.1*goz_kirp(t, 37), bak=(.7, .1), gul=.35, kas=.5, allik=.8); b.save(); b.tasi(xx+4*s, yy-2*s); b.olc(s*1.13); b.boya(egri([(-88, -46), (-86, -104), (-10, -156), (80, -110), (86, -50), (0, -80)]), rgb('8c4a5e'), h=8, kab=24, doku='kumas'); b.boya(daire(-6, -156, 24), (250, 246, 240), h=8, kab=14, doku='kar'); b.restore()
    bust(b, x, y, s, 1, PAL, SUT, rgb('5a6a86'), KISI['mihail']['ten'], uz=uz)
    for k in (-1, 1):
        P = [(x+k*70*s, y+70*s), (x+k*128*s, y+160*s), (x+k*118*s, y+286*s)]; kol(b, P, 96*s, 74*s, rgb('b9603c'), None, 1., tohum=3+k); b.boya(egri([(P[2][0]-44*s, P[2][1]-14*s), (P[2][0]+44*s, P[2][1]-14*s), (P[2][0]+52*s, P[2][1]+56*s), (P[2][0]+70*s, P[2][1]+92*s), (P[2][0]+10*s, P[2][1]+100*s), (P[2][0]-44*s, P[2][1]+84*s)]), rgb('5a3a26'), h=9, kab=24*s, doku='duz')
    bas_(b, x, y, s, 1, .04, 'baba', golge=.25, goz=.8*goz_kirp(t, 36), bak=(.6, -.1), kas=.3); b.boya(egri([(x-108*s, y-70*s), (x-100*s, y-140*s), (x, y-196*s), (x+104*s, y-136*s), (x+104*s, y-72*s), (x, y-96*s)]), rgb('3a2a24'), h=9, kab=30*s, doku='kuru', aci=1.4)
    [kol(b, [(x+k*210*s, y+330*s), (x+k*250*s, y+470*s), (x+k*150*s, y+318*s)], 104*s, 74*s, PAL, 'tut', 1.*s, ten=KISI['mihail']['ten'], yon=-k, tohum=8+k) for k in (-1, 1)]
    w = .34*math.sin(t*6.4)*sal; ex, ey = xx+(190+92*w)*s, yy+(70-10*abs(w))*s; kol(b, [(xx+100*s, yy+170*s), (xx+170*s, yy+210*s), (ex, ey)], 80*s, 62*s, C, None, 1., tohum=6); b.save(); b.tasi(ex, ey); b.don(w*1.6-.1); b.olc(s); m = egri([(-34, 20), (-40, -30), (-22, -78), (12, -84), (36, -50), (34, 16)]); b.boya(m, rgb('d8261e'), h=10, kab=26, doku='kumas'); b.boya(egri([(-30, -6), (-62, -30), (-64, -52), (-46, -54), (-26, -30)]), rgb('d8261e'), h=7, kab=12, doku='kumas'); b.boya(dik(-38, 12, 38, 34, 8), (250, 244, 236), h=6, kab=8, doku='kar'); [b.altin(egri([(-26, -20+16*i), (0, -14+16*i), (28, -22+16*i)], False), 2, .7) for i in range(2)]; b.restore()
def cocuk_(t, S):
    b = Lake(S); t0 = G0(SON_[4]); arka_s(b, t, 1500, 560, 1.9, gx=300); r = rg(6, 6)
    for i, (x, y, s, k, c) in enumerate(((180, 560, .78, 'h3', '7a4a5e'), (470, 520, .80, 'h2', '3a4a68'), (1500, 540, .80, 'mis', '5e6a4a'), (1780, 580, .78, 'grg', '6b3b34'))): q_ = 2.4*math.sin(t*(1.2+.13*i)+1.9*i); bust(b, x, y+q_, s, 1, rgb(c), SUT, None, KISI[k]['ten'], uz=900); bas_(b, x, y+q_, s, 1, .03+.045*math.sin(t*(.7+.17*i)+2.3*i), k, golge=.3, goz=.8*goz_kirp(t, 60+i), bak=(.5+.4*math.sin(t*(.55+.1*i)+i), .1), kas=.3+.25*math.sin(t*.8+2*i))
    cocuk_omuzda(b, 985, 640+2*math.sin(t*1.4), .98, t); [(b.save(), b.tasi(x, 968+2*math.sin(t*1.1+j)), b.olc(1.32), bust(b, 0, 0, 1., 1, rgb(c), SUT, None, KISI[k]['ten'], uz=500), bas_(b, 0, 4, 1., 1, .02+.035*math.sin(t*.9+2.7*j), k, golge=.4, goz=.8*goz_kirp(t, 70+j), bak=(.5, 0)), b.boya(egri([(-110, -53), (-101, -126), (0, -166), (103, -126), (105, -53), (0, -78)]), rgb(h), h=8, kab=26, doku='kumas'), b.restore()) for j, (x, k, c, h) in enumerate(((196, 'h4', '4a4038', '5a3a2a'), (1742, 'er4', '41547a', '2a2a3a')))]; kar_yag(b, t, 80, 50, 34, (2, 6), -16, .9); cer(b, t); return b, dict(ASKER_L)
def er_bust(b, x, y, s, yon, t, tit=0., tuf=1., kim='er', **k):
    """Genç asker; tüfeğin namlusu titrer."""
    q = tit*(3.2*math.sin(t*23)+2.*math.sin(t*37+1)); bust(b, x, y, s, yon, ASKER, NAR, None, KISI[kim]['ten'], yaka='dik', uz=760, apolet=False); bas_(b, x+5*yon, y+4, s, yon, .03, kim, **{**dict(golge=.2, goz=1.1*goz_kirp(t, 38), bak=(.6, 0), kas=.75, agiz=.06, allik=.7), **k}); b.save(); b.tasi(x+5*yon, y+4); b.olc(s*yon, s); b.don(.03); kasket(b); b.restore()
    if tuf > 0: b.save(); b.tasi(x+230*s*yon, y+560*s); b.olc(s*yon, s); b.don(.10+q*.0052); b.boya(kalem([(0, 260), (0, -300)], 62, 40), rgb('6a3a22'), h=10, kab=20, doku='tem', aci=1.5); b.boya(kalem([(0, -60), (0, -820)], 26, 20), rgb('aab4c6'), h=9, kab=9, doku=None, ton=(-12, 0, 12, 0, rgb('5a6478'))); [b.altin(dik(-24, yy, 24, yy+20, 4), dolu=True, h=5) for yy in (-120, -300)]; b.boya(kalem([(1, -770), (4, -1040)], 15, 2), rgb('dfe6f2'), h=6, kab=5, doku=None, ton=(-6, 0, 8, 0, rgb('9aa6ba'))); b.altin(dik(-13, -822, 13, -796, 4), dolu=True, h=5); b.restore()
def asker_(t, S):
    b = Lake(S); t0 = G0(SON_[5]); arka_s(b, t, 1180, 560, 1.9, kub=-900); [(bust(b, x, 640, .80, -1, ASKER, NAR, None, KISI[('gard', 'h2')[i]]['ten'], yaka='dik', uz=900, apolet=False), bas_(b, x-4, 643, .80, -1, .02, ('gard', 'h2')[i], golge=.4, goz=.7*goz_kirp(t, 80+i), bak=(.6, 0)), b.save(), b.tasi(x-4, 643), b.olc(-.80, .80), kasket(b), b.restore()) for i, x in enumerate((400, 1560))]; z = 1+.06*sm(t, t0, t0+5); b.save(); b.tasi(960, 540); b.olc(z); b.tasi(-960, -540); tr = .55+.45*math.sin(t*2.1-.6); er_bust(b, 1040, 640, 1.28, -1, t, 1.5*tr); q = 2.4*tr*math.sin(t*23); kol(b, [(1256, 1019), (1077, 1183), (763+q, 967)], 171, 112, ASKER, 'tut', 1.27, ten=KISI['er']['ten'], yon=-1, tohum=7); b.restore(); nefes(b, 840, 640, t, 1.6, yon=-1, a=.7, sure=1.7, tohum=9); kar_yag(b, t, 70, 51, 34, (2, 6), -16, .9); cer(b, t); return b, dict(ASKER_L)
def ari_(t, S):
    """Siyah kumaşın üstünde altın bir arı. Aralıkta."""
    b = Lake(S); t0 = G0(SON_[6]); b.boya(tum(), SIYAHK, doku='kumas', aci=.4, ol=3.); [kivrim(b, P, w, SIYAHK, None, 3, a=.8, h=9) for P, w in (([(-100, 200), (700, 300), (1500, 180), (2020, 260)], 100), ([(-100, 900), (600, 820), (1300, 930), (2020, 860)], 120), ([(1560, -80), (1640, 500), (1580, 1160)], 90))]; b.sis(daire(960, 560, 620, 340), rgb('4a4260'), .55, 130); u = t-t0+.4; kz = max(0, u-4.0); X = 760+66*min(u, 3.7)+120*kz**1.6; Y = 580-14*min(u, 3.7)+5*math.sin(min(u, 3.7)*9)-230*kz**1.5;  b.sis(daire(X+6, Y+62+260*kz**1.4, 170, 26), (0, 0, 0), .6*(1-min(1, kz*.8)), 14+30*kz); [b.cizgi(egri([(X+dx, Y+34), (X+dx+k*20+8*math.sin(u*16+dx), Y+62), (X+dx+k*34+14*math.sin(u*16+dx), Y+82)], False), rgb('6a4a24'), 6) for dx, k in ((-50, -1), (-6, -.3), (44, 1))]; ari(b, X, Y, 3.1, t if (u % 1.6) < .5 or u > 3.75 else 0., -.05-.22*min(1, kz)); b.isik(daire(X, Y, 330, 220), (255, 190, 90), .14, 90); [kristal(b, x, y, r_, 1, x, False) for x, y, r_ in ((420, 330, 26), (1430, 760, 32), (1270, 250, 20), (560, 850, 22))]; cer(b, t); return b, dict(ASKER_L)
def kubbe1(t, S): return kubbe_(t, S)
def kubbe2(t, S): return kubbe_(t, S, True)
_c = lambda i: G0(SON_[i])-.35
PLAN = [('kucak', T0+.3, kucak, dict(sure=1.0, merkez=(960, 500), en=440)), ('kucak1', kel('G02', 'Ona')-1.7, kucak1, dict(sure=.6, merkez=(960, 500), en=460)), ('yenler', kel('G02', 'Gömleğin')-.35, lambda t, S: kucak(t, S, 1), dict(sure=.7, merkez=(960, 620), en=420)), ('kucak2', kel('G02', 'Sonra')-.55, lambda t, S: kucak(t, S, 2), dict(sure=.7, merkez=(960, 580), en=420)), ('ne_denir', NE_(), ne_denir, dict(sure=.8, merkez=(960, 480), en=460)), ('roman', G0(27.9), roman, dict(sure=1.0, aci=.3)), ('soru', kel('G04', 'O sırada')-.1, soru, dict(sure=1.0, merkez=(960, 500), en=460)), ('soru_y', s1('G04')+1.9, soru_y, dict(sure=.8, merkez=(1200, 480), en=460)), ('kitap', kel('G05', 'Belki yarım')-.6, kitap, dict(sure=.9, aci=2.9)), ('orgu', kel('G05', 'Belki o')-.6, orgu, dict(sure=.9, aci=.2)), ('genis', s0('G06')-1.6, genis, dict(sure=1.0, merkez=(1300, 720), en=460)), ('soru2', s1('G06')+.2, soru, dict(sure=1.0, merkez=(900, 520), en=460)), ('cevap_y', s1('G06')+2.5, cevap_y, dict(sure=.7, merkez=(760, 480), en=460)), ('tozlar', G0(73.2), ayna(tozlar), dict(sure=1.0, aci=3.0)), ('cam_ani', kel('G07', 'Hani')-.4, cam_ani, dict(sure=.8, merkez=(1290, 420), en=440)), ('tozlar2', kel('G07', 'Heyecanla')-.8, ayna(tozlar), dict(sure=.8, merkez=(960, 460), en=440)), ('gulus', s0('G08')-.6, ayna(gulus), dict(sure=.7, merkez=(1290, 480), en=440)), ('tozlar3', kel('G08', '"Bir')-1.1, ayna(avuc), dict(sure=.7, merkez=(1000, 900), en=440)), ('direkte', G0(97.), direkte, dict(sure=1.2, aci=2.8)), ('kusbakisi', KUS_T(), kusbakisi, None), ('dusunce', G0(116.6), arkadan, dict(sure=1.1, merkez=(300, 620), en=440)), ('buradayim', s0('G12')-.7, buradayim, dict(sure=.9, merkez=(1010, 480), en=460)), ('dusunce2', kel('G12', 'Üç')-1., dusunce, dict(sure=.8, merkez=(960, 560), en=440)), ('yolda', G0(146.8), yolda, dict(sure=1.4, merkez=(900, 500), en=520)), ('cay', G0(165.8), cay, dict(sure=1.2, aci=0.)), ('beyaz_gece', G0(188.4), beyaz_gece, dict(sure=1.3, merkez=(1300, 330), en=480)), ('sarilis', kel('G17', 'boynuna')-.75, sarilis, None), ('yalniz', G0(210.2)+.6, beyaz_gece, dict(sure=.8, erit=1)), ('dort_mum', kel('G18', 'Ne oldu')-.7, dort_mum, dict(sure=1.0, merkez=(560, 380), en=460)), ('ya_olmesem', G0(223.2), ya_olmesem, dict(sure=1.2, merkez=(620, 470), en=460)), ('sayar', s1('G19')+.1, sayar, None), ('ofke', kel('G20', 'öfkeye')+.42, ya_olmesem, None), ('bak', G0(247.8), bak_, dict(sure=1.0, aci=1.57)), ('kubbe1', _c(0), kubbe1, dict(sure=.8, merkez=(960, 400), en=440)), ('duman', _c(1), duman_, dict(sure=.8, aci=3.1)), ('tane', _c(2), tane_, dict(sure=.8, merkez=(960, 200), en=440)), ('serce', _c(3), serce_, dict(sure=.8, merkez=(980, 560), en=440)), ('cocuk', _c(4), cocuk_, dict(sure=.8, aci=1.57)), ('asker', _c(5), asker_, dict(sure=.8, aci=0.)), ('ari', _c(6), ari_, dict(sure=.8, merkez=(960, 700), en=440)), ('kubbe2', _c(7), kubbe2, dict(sure=.8, merkez=(1000, 540), en=440))]
