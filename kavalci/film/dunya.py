"""Filmin nesneleri: kız, fare, koşan çocuk, evler, zeminler, kenarlar. Hepsi bellekli."""
from figur import *; import functools
KX, KY = 196, 842                     # kızın değişmez yeri (ayak ortası), boyu 300
R_ = random.Random
def kar(a, b, u): return a+(b-a)*u
def ara_(t, a, b): return min(1., max(0., (t-a)/(b-a+1e-9)))
def yumusak(t, a, b): return ss(ara_(t, a, b))
def esnek(u, k=1.7): u = min(1., max(0., u))-1; return u*u*((k+1)*u+k)+1
def bellek(f):
    B = {}
    @functools.wraps(f)
    def g(*a):
        if a not in B:
            if len(B) > 60: B.pop(next(iter(B)))
            B[a] = f(*a)
        return B[a]
    return g
def kutu(x, y, w, h): return cok([(x, y), (x+w, y), (x+w, y+h), (x, y+h)])
def kiz(c, yuz_=0., renk=None, bak=.0, kur=None, sac=None, kas=0., kirp=0.):
    """Boyanmamış çocuk: uzun saçlı, düz elbiseli, kıpırdamaz. yuz_=0 bomboş beyaz cam; 1 yüzü ve kıvrımı var. Ayak (0,0), boy ~305"""
    k = c.kur if kur is None else kur; a = renk or SUT
    for x in (-20, 18): c.cam(egri([(x-13, -34), (x-14, -6), (x+20, -4), (x+22, -14), (x+12, -34)], True, .35), ton(a, .93), k, 905, oyna=.05)
    for s_ in (-1, 1): c.cam(uzuv([(s_*30, -186), (s_*50, -140), (s_*48, -92)], [30, 27, 19], 8), ton(a, .96), k, 906, oyna=.05)
    c.cam(egri([(-32, -200), (-38, -150), (-52, -80), (-62, -26), (0, -20), (62, -26), (52, -80), (38, -150), (32, -200), (0, -206)], True, .5), a, k, 901, oyna=.07)
    if yuz_ > 0:
        with c.kat(yuz_):
            for x in (-30, -8, 16, 36): c.cz(egri([(x*.6, -188), (x*.8, -110), (x*1.3, -30)]), 4.2, .1, .5, a=150)
            c.cz(egri([(-38, -146), (0, -138), (38, -146)]), 4, a=170); c.cz(egri([(-26, -200), (0, -186), (26, -200)]), 4.4)
    with c.yer(0, -240):
        if yuz_ < 1 or True:
            hr = ton(a, .95) if yuz_ <= 0 else karis(ton(a, .95), sac or 'E9C46A', yuz_)
            for s_ in (-1, 1):                                        # iki örgü
                P_ = [(s_*42, 12), (s_*50, 40), (s_*48, 74), (s_*42, 104)]
                for i in range(3): p0, p1 = ara(P_, i/3), ara(P_, (i+1)/3); c.cam(uzuv([p0, (p0+p1)/2, p1], [13, 20, 12], 4), hr, k*.75, 907+i, oyna=.04)
                c.cam(uzuv([ara(P_, 1.), (s_*42, 122)], [8, 17], 3), hr, k*.7, 911, oyna=.04)
        if yuz_ < 1:
            c.cam(egri([(-46, 14), (-50, -14), (-34, -48), (0, -58), (34, -48), (50, -14), (46, 14), (0, 4)], True, .5), ton(a, .95), k, 902, oyna=.05); c.cam(egri([(-40, -8), (-38, 14), (-22, 38), (0, 44), (22, 38), (38, 14), (40, -8), (14, -16), (0, -10), (-14, -16)], True, .4), a, k*.85, 903, oyna=.04)
        if yuz_ > 0:
            with c.kat(yuz_):
                with c.yer(-2, 0, .46): yuz(c, sac or 'E9C46A', ten='EFD3B4', agiz='kapali', goz=(bak, 0), kur=k/.46, cocuk=True, sacbicim='kase', tohum=905, kas=kas, kirp=kirp)
def bos_cocuk(c, renk=AK, kur=None, poz=0, s=1.):
    """gitmiş çocuk: kurşunu kalmış, camı düz beyaz"""
    k = c.kur if kur is None else kur
    c.cam(egri([(-40, -246), (-60, -150), (-58, -96), (-34, -92), (-34, -2), (-6, -2), (0, -88), (8, -2), (36, -2), (34, -92), (58, -96), (60, -150), (40, -246), (0, -256)], True, .4), renk, k, 910+poz, oyna=.06); c.cam(elips(4, -300, 50, 54), renk, k, 920+poz, oyna=.05)
def kosan(c, t, r1, r2, sac, tohum=1, hiz=9., s=1., yuzlu=True, etek=False):
    """sağa koşan çocuk (küçük boy); t evre"""
    k = c.kur; f = t*hiz+tohum*1.7; b = -abs(sin(f))*16; h = 112
    with c.yer(0, -h+b, s if s != 1 else 1., .10):
        for i in (0, 1):
            a = sin(f+i*pi)*.85; d = max(0, cos(f+i*pi))*1.1+.15; hx = -4+8*i; p1 = (hx+54*sin(a), 54*cos(a)); p2 = (p1[0]+54*sin(a-d), p1[1]+54*cos(a-d)); c.cam(uzuv([(hx, -8), p1, p2], [32, 26, 19], 7), r2, k, tohum*10+i); c.cam(egri([(p2[0]-12, p2[1]-6), (p2[0]-11, p2[1]+9), (p2[0]+26, p2[1]+9), (p2[0]+12, p2[1]-8)], True), KAHVE, k*.9, 3)
        def kl(i): a = -sin(f+i*pi)*1.05+.1; p = (46*sin(a), -100+44*cos(a)); q = (p[0]+40*sin(a+.9), p[1]+40*cos(a+.9)); c.cam(uzuv([(0, -104), p, q], [30, 26, 20], 6), ton(r1, .85), k, 5+i); c.cam(elips(q[0], q[1], 11), TEN, k*.8, 7, oyna=.05)
        kl(0); g = 56 if etek else 46; w = 10*sin(f*2); c.cam(egri([(-34, -128), (6, -134), (36, -124), (36, -66), (g*.7+w*.3, 16), (-g+w, 14), (-40, -66)], True, .45), r1, k, tohum*10+9); c.cz(egri([(-8, -116), (-12, -40), (-22+w*.5, 8)]), 4, a=170); kl(1)
        with c.yer(10, -176, .54, -.05+.05*sin(f*2)):
            if yuzlu: yuz(c, sac, agiz='gul', goz=(.6, 0), kur=k*.9/.54, cocuk=True, sacbicim='uzun' if etek else 'kase', tohum=tohum)
            else: c.cam(elips(-6, -18, 108, 104), sac, k*.9/.54, 11); c.cam(egri([(-20, -40), (-40, 20), (-6, 84), (40, 80), (80, 20), (70, -40), (20, -60)], True), TEN, k*.9/.54, 12, oyna=.05); c.boya(elips(18, 6, 8, 10)); c.boya(elips(56, 6, 8, 10)); c.cz(egri([(8, 46), (32, 60), (58, 44)]), 8)
def fare(c, t=0., renk='8A8F98', s=1., kos=1., tohum=1, kur=None, goz=True):
    """sağa koşan fare; gövde ortası (0,0), boy ~150"""
    k = c.kur if kur is None else kur; f = t*13+tohum*2.1; b = -abs(sin(f))*7*kos
    with c.yer(0, b, s, .06*sin(f)*kos):
        ku = [(-62, 8), (-104, 2+10*sin(f*.7)), (-140, -16+14*sin(f*.7+1)), (-176, -6+18*sin(f*.7+2))]; c.cz(egri(ku), 11, .9, .15, a=255)
        for i, x in enumerate((-36, -18, 26, 40)): a = sin(f+i*1.6)*.8*kos; c.cam(uzuv([(x, 18), (x+16*sin(a), 34), (x+26*sin(a)+6, 44)], [17, 11, 7], 4), ton(renk, .8), k*.7, 21)
        c.cam(egri([(-66, 6), (-58, -26), (-20, -44), (24, -38), (56, -22), (90, 4), (92, 12), (62, 22), (10, 28), (-44, 26)], True, .5), renk, k, 22+tohum % 5)
        c.cam(elips(36, -40, 17, 18), ton(renk, 1.15), k*.8, 23); c.cam(elips(36, -39, 9, 10), 'D98A8A', k*.4, 24)
        for i in range(3): c.cz(egri([(-40+i*22, -30), (-34+i*22, -8), (-40+i*22, 14)]), 3.4, .1, .4, a=140)
        if goz: c.boya(elips(62, -10, 5.5)); c.C.drawCircle(63.5, -12, 1.8, skia.Paint(AntiAlias=True, Color=R('FFFFFF')))
        c.boya(elips(92, 7, 4.5)); 
        for i in (-1, 0, 1): c.cz(egri([(82, 10), (104, 12+i*8), (118, 10+i*15)]), 2.4, .6, .2, a=170)
def ev(v, x, y, w, h, duvar, dam, tohum, cati=1., pen=SARI, kapi=KAHVE):
    """üçgen alınlıklı ev; (x,y) sol alt"""
    r = R_(tohum); k = v.kur
    for i in range(3):
        for j in range(3): v.cam(kutu(x+w*j/3, y-h*(i+1)/3, w/3, h/3), r.choice(duvar), k*.7, tohum*31+i*3+j)
    a = w*cati; T = (x+w/2, y-h-a); v.cam(cok([(x-w*.09, y-h+6), T, (x+w/2, y-h+6)]), dam, k, tohum*31+20); v.cam(cok([(x+w*1.09, y-h+6), T, (x+w/2, y-h+6)]), ton(dam, .8), k, tohum*31+21)
    for i in range(1, 6): u = i/6; v.cz(egri([(x-w*.09+(w*.59)*u, y-h+2-a*u), (x+w/2, y-h-a*u*.92+8), (x+w*1.09-(w*.59)*u, y-h+2-a*u)]), 3.5, a=170)
    for j in (0, 1): xx = x+w*(.2+.42*j); v.cam(egri([(xx, y-h*.45), (xx, y-h*.78), (xx+w*.1, y-h*.88), (xx+w*.2, y-h*.78), (xx+w*.2, y-h*.45)], True, .3), pen, k*.8, tohum*31+25+j)
    v.cam(egri([(x+w*.38, y), (x+w*.38, y-h*.3), (x+w*.5, y-h*.38), (x+w*.62, y-h*.3), (x+w*.62, y)], True, .3), kapi, k*.8, tohum*31+30)
EVLER = (((AK, SUT, ACIK), YAKUT), ((KEHRI, SARI), ZUMRUT), ((SUT, AK), KIZIL), ((VISNE, 'A8596B'), KEHRI), ((AK, SUT, ACIK), YAKUT), ((KEHRI, SARI), MOR), ((AK, SUT), ZUMRUT), ((VISNE, 'A8596B'), KIZIL))
BOYLAR = ((180, 230), (140, 330), (200, 200), (130, 300), (190, 240), (150, 350), (200, 220), (150, 300))
@bellek
def sokak(tohum, w, y=742, renksiz=0, olcek=1.):
    """uzun ev sırası levhası (arkası saydam)"""
    v = Vit(w, 1080); v.kur = 6.5; x = -60; i = tohum
    while x < w+40:
        (dv, dm), (gw, gh) = EVLER[i % 8], BOYLAR[(i*3+tohum) % 8]; gw, gh = gw*olcek, gh*olcek
        if renksiz: g = lambda h: karis(h, 'BFC6BE', renksiz); dv, dm = tuple(map(g, dv)), g(dm)
        ev(v, x, y, gw, gh, dv, dm, 11+i, .95, pen=SARI if not renksiz else karis(SARI, 'C9CFC6', renksiz), kapi=karis(KAHVE, '9AA39B', renksiz)); x += gw+10; i += 1
    return v.levha()
@bellek
def gokyuzu(tohum, w, h, renk=KOBALT, bez=1, n=80, renkler=None):
    v = Vit(w, h); v.kur = 8; halkali(v, w, h, renkler or [renk, ton(renk, .85), ton(renk, 1.12), renk, karis(renk, GOK, .45)], tohum, 8, mx=w*(.42+.16*((tohum*7) % 5)/4), my=h*(1.18+.12*(tohum % 3)), bez=bez); return v.levha()
def tas(v, y0, y1, n, renkler, tohum, w=W):
    r = R_(tohum); y = y0
    for i in range(n):
        h = (y1-y0)*(.5+i)/(n*n/2); x = -40-r.uniform(0, 120)
        while x < w+40: g = h*r.uniform(1.5, 2.9); v.cam(egri([(x, y), (x+g*.5, y-3), (x+g, y), (x+g, y+h), (x+g*.5, y+h+3), (x, y+h)], True, .15), r.choice(renkler), None, r.randint(0, 9999)); x += g
        y += h
TAS = [ton(YOSUN, .75), ZUMRUT, ton(KAHVE, .9), ton(YOSUN, 1.), ton(ZUMRUT, .8), 'A08A3C']
@bellek
def yer_(tohum, w, y0=735, y1=1090, renksiz=0):
    v = Vit(w, 1080); v.kur = 7; tas(v, y0, y1, 5, [karis(r, 'C6CCC2', renksiz) for r in TAS], tohum, w); return v.levha()
def cali(v, x, y, s, renk, tohum):
    r = R_(tohum)
    for k in range(5): a = -pi/2+(k-2)*.42+r.uniform(-.1, .1); L = s*(1.1-.12*abs(k-2)); p = (x+L*cos(a), y+L*sin(a)); v.cam(uzuv([(x, y), (x+L*.5*cos(a)-6, y+L*.5*sin(a)), p], [s*.1, s*.34, s*.04]), renk, v.kur*.7, tohum*10+k); v.cz(egri([(x, y), (x+L*.5*cos(a)-6, y+L*.5*sin(a)), p]), 3.6)
KEN_R = [YAKUT, AK, KOBALT, AK, YAKUT, SARI]
@bellek
def _kenar(renksiz=0, w=2700):
    v = Vit(w, 80); v.kur = 7; serit(v, [(-30, 24), (w/2, 24), (w+30, 24)], 44, [karis(r, 'C6CCC2', renksiz) for r in KEN_R], 74, tohum=24); inci(v, [(-20, 60), (w/2, 60), (w+20, 60)], 7); return v.levha()
def kenar(v, kay=0., renksiz=0):
    """üst ve alt bordür; kay ile sağdan sola akar (kamera sağa yürür)"""
    L = _kenar(renksiz); d = kay % 444
    v.koy(L, -d, 0)
    for c in v.T: c.save(); c.translate(0, 1080); c.scale(1, -1)
    v.koy(L, -d-111, 0)
    for c in v.T: c.restore()
COC = [(GOK, YAKUT, KEHRI, 0), (KIZIL, GOK, '5A3418', 1), (SARI, ZUMRUT, '7A4A26', 0), (ZUMRUT, VISNE, SARI, 1), (MOR, SARI, '5A3418', 0), (TURKU, KIZIL, KEHRI, 1), (YOSUN, MOR, '3A2414', 0), (YAKUT, KOBALT, SARI, 1), (KEHRI, TURKU, '7A4A26', 0), ('C85A8A', ZUMRUT, KEHRI, 1)]
# ---- parça parça ışık: kurşunla çevrili her cam ayrı yanar
def parcalar(v):
    """K maskesinden parça etiketleri (çeyrek boy)"""
    K = v.diz()[1][..., 0]; k = cv2.resize(K, (PW//2, PH//2), interpolation=cv2.INTER_AREA); n, L, st, ce = cv2.connectedComponentsWithStats((k < 90).astype(np.uint8), connectivity=4); return L, st, ce/ (OLC*.5)
def parca_isik(L, g):
    """g[etiket] parlaklığı -> isik() için ek harita (tam boy)"""
    m = g[L].astype(f32); m = cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5), np.uint8)), (0, 0), 1.2); return cv2.resize(m, (PW//4, PH//4), interpolation=cv2.INTER_AREA)

def cekil(v, sinir, kay=0., yon=1):
    """rengi cam cam çeker: sinir x'i, yon=1 sağdan sola, -1 soldan sağa ilerleyen cephe. Her parça kendi vaktinde solar"""
    C, K = v.diz(); k = cv2.resize(K[..., 0], (PW//2, PH//2), interpolation=cv2.INTER_AREA); n, L, st, ce = cv2.connectedComponentsWithStats((k < 90).astype(np.uint8), connectivity=4); x, y = ce[:, 0]/(OLC*.5), ce[:, 1]/(OLC*.5); w = x+kay
    g = 120*np.sin(w*.021+y*.013)+85*np.sin(y*.037-w*.011)+50*np.sin(w*.06+y*.05); m = np.clip((x+g-sinir)*yon/60, 0, 1).astype(f32); m[0] = 0; M = m[L]; M = np.where(L == 0, cv2.dilate(M, np.ones((7, 7), np.uint8)), M); M = cv2.resize(M, (PW, PH), interpolation=cv2.INTER_LINEAR)
    c = C[..., :3].astype(f32)/255; V = c.max(2); M = M*np.clip((V-c.min(2))*7, 0, 1); G = np.clip((V-.10)/.22, 0, 1)*(.55+.30*V); C2 = C.copy(); C2[..., :3] = np.clip((c*(1-M[..., None])+(G*M)[..., None]*np.array([.955, .985, .965], f32))*255, 0, 255); v.diz = lambda: (C2, K)
