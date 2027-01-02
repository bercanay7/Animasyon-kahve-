"""Yerler ve eşya: dağ, yol, çadır, ordugâh, saray, mektup, kalabalık, kuş, mum, bulut."""
from at import *
from oda import *
from at import _L
from yuz import _gri
# ---- kâğıt ve manzara
def gok(b, ust, alt_, y=700, blur=0): b.boya(dik(-700, -400, W+700, y), ust, ton=(0, -60, 0, y, alt_))
def sirt_yolu(tohum, y, gen, x0=-700, x1=W+700, adim=46, dik_=1.):
    """Dağ sırtı: minyatürdeki gibi yuvarlak, üst üste binen kaya dilleri."""
    r = rg(tohum, 5); f = r.uniform(0, 6.28, 5); X = np.arange(x0, x1+adim, adim); Y = y-gen*(.55*np.sin(X*.0021*dik_+f[0])+.30*np.sin(X*.0053*dik_+f[1])+.20*np.sin(X*.0117*dik_+f[2])+.08*np.sin(X*.031+f[3])); return list(zip(X.tolist(), Y.tolist()))
def dag(b, tohum, y, gen, c, c2=None, alt_=H+300, cizgi=.8, ot=0, cer=0., kay=0., dik_=1., x0=-700, x1=W+700, otc=None):
    """Bir sıra dağ. ot: üstüne serpilen çiçek öbeği."""
    P = sirt_yolu(tohum, y, gen, x0, x1, dik_=dik_); b.save(); b.tasi(kay, 0); p = egri([(x0, alt_, 's')]+P+[(x1, alt_, 's')]); ym = min(q[1] for q in P); b.boya(p, c, ton=(0, ym, 0, ym+gen*2.4+120, c2 or kar(c, AK, .45))); L = _L(b); b.save(); b.kirp(p); r = rg(tohum, 8); G = kar(c, MUREKKEP, .45)
    b.yika(egri([(q[0], q[1]+18) for q in P]+[(x1, ym-400, 's'), (x0, ym-400, 's')]), G, .16, 16)
    for i in range(int(13*cizgi+.5)):                                                     # kaya dilleri: sırttan aşağı kıvrılan kamış çizgileri
        j = int(r.integers(2, len(P)-3)); x, y_ = P[j]; h = r.uniform(.3, .9)*gen+30; s_ = r.choice((-1, 1)); kivrim(b, [(x, y_+6), (x+s_*26, y_+h*.35), (x+s_*(10+r.uniform(-20, 20)), y_+h*.7), (x+s_*46, y_+h)], 3.4, G, .6, uc=(.5, .05))
    for i in range(ot):
        x = r.uniform(x0, x1); j = int((x-x0)/46); y_ = P[min(len(P)-1, j)][1]+r.uniform(18, 200+gen); ot_(b, x, y_, r.uniform(.6, 1.1), r, otc)
    b.restore(); b.hat(firca([(q[0], q[1]) for q in P], 5.*L, n=150, uc=(.6, .6), us=.15), MUREKKEP, .9); b.restore(); return P
def ot_(b, x, y, s, r, otc=None):
    c = otc or [LAL, SAFRAN, GUL, AK, LILA][int(r.integers(0, 5))]
    for i in range(3): a = -1.57+(i-1)*.45+r.normal(0, .1); h = s*r.uniform(16, 26); b.hat(firca([(x, y), (x+h*.5*math.cos(a), y+h*.55*math.sin(a)), (x+h*math.cos(a+.1), y+h*math.sin(a))], 2.6, uc=(.8, .3)), ZUMRUT); b.boya(daire(x+h*math.cos(a+.1), y+h*math.sin(a), 4.6*s), c)
def servi(b, x, y, h=160, c=ZUMRUT, sal=0.):
    p = egri([(x-h*.05, y), (x-h*.15, y-h*.26), (x-h*.11+sal, y-h*.66), (x+sal*2, y-h, 's'), (x+h*.11+sal, y-h*.66), (x+h*.15, y-h*.26), (x+h*.05, y)]); b.boya(p, c); b.save(); b.kirp(p); b.yika(egri([(x-h*.2, y), (x-h*.2, y-h), (x-h*.02, y-h), (x-h*.04, y)]), MUREKKEP, .35, h*.03); [kivrim(b, [(x+(i-2)*h*.05, y-h*.05), (x+(i-2)*h*.06, y-h*.4), (x+sal, y-h*.86)], 2., a=.35) for i in range(5)]; b.restore(); b.kontur(p, 3.4*_L(b)); b.hat(firca([(x, y), (x, y+h*.07)], h*.05, uc=(1, 1), us=.1), SEPYA)
def bulut_(b, x, y, s=1., c=AK, a=1., cc=None):
    """Çin bulutu: kıvrımlı, kuyruğu uzun."""
    b.save(); b.tasi(x, y); b.olc(s); b.kat(a); p = egri([(-120, 10), (-96, -22), (-60, -18), (-44, -52), (4, -58), (26, -30), (62, -40), (92, -14), (150, -8), (250, 6), (150, 16), (80, 22), (10, 26), (-60, 24)]); b.boya(p, c); b.kontur(p, 3.4*_L(b), cc or GOK); [kivrim(b, q, 3., cc or GOK) for q in ([(-80, 8), (-62, -8), (-44, 4), (-56, 14)], [(-20, -6), (0, -34), (20, -14), (4, 2)], [(50, 4), (70, -18), (88, -2), (74, 8)])]; b.restore(); b.restore()
def yagmur_(b, x, y): pass
# ---- çadır ve ordugâh
def cadir(b, x, y, s=1., c=LAL, D=None, ac=0., isik=0., tepe=True, kon=1., sal=0., ic=None, buyuk=False, yum=0.):
    """Otağ ya da çadır; (x,y) taban ortası. ac: kapı eteği açık 0-1; isik: içeride ışık. yum: etek kıpırdarken yarıktan açıklığa kayarak geçer."""
    b.save(); b.tasi(x, y); b.olc(s); L = _L(b)*kon; b.yika(daire(20, 6, 190, 22), SEPYA, .45, 12); K = kar(c, MUREKKEP, .55) if sum(c) < 735 else rgb('cbbfa8')
    if buyuk: [b.hat(firca([(0, -250), (i*300, 16)], 3.*L, uc=(.6, .6)), SEPYA, .8) for i in (-1, -.8, .8, 1)]
    go = egri([(-150, -120, 's'), (-156, -20), (-160, 6, 's'), (0, 16), (160, 6, 's'), (156, -20), (150, -120, 's')]); b.boya(go, c); (b.desen(go, D, 0, 0, .7) if D else None); b.save(); b.kirp(go)
    if isik: b.boya(go, rgb('ffe2a0'), isik*.75, 0, ('r', 0, -50, 170, rgb('fff3cf')))
    for i in range(9): u = i/8; xx = -150+300*u; b.yika(egri([(xx-3, -130), (xx+16, -130), (xx+18+sal*6, 20), (xx-2+sal*6, 20)]), K, .5, 5); kivrim(b, [(xx, -126), (xx+4*(u-.5)+sal*3, -50), (xx+14*(u-.5)+sal*6, 14)], 2.8*kon, a=.55)
    b.restore(); w_ = sm(ac, 0, yum) if yum else float(ac >= .05); m_ = lambda u, v: u+(v-u)*w_; ka = egri([(-m_(34, 26+22*ac), m_(12, 14), 's'), (-m_(38*ac+4, 22+12*ac), m_(-40, -50)), (m_(-10, 0), -112, 's'), (m_(38*ac+4, 22+12*ac), m_(-40, -50)), (m_(34, 26+22*ac), m_(12, 14), 's')]) if w_ < 1 else egri([(-26-22*ac, 14, 's'), (-22-12*ac, -50), (0, -112, 's'), (22+12*ac, -50), (26+22*ac, 14, 's')]); b.boya(ka, ic or (kar(c, MUREKKEP, .82) if sum(c) < 735 else SEPYA)); (b.boya(ka, rgb('ffe2a0'), isik, 3) if isik else None); b.kontur(ka, 3.6*L); b.kontur(go, 4.6*L, en=60)
    ca = egri([(-168, -112, 's'), (-96, -176), (-40, -236), (0, -286, 's'), (40, -236), (96, -176), (168, -112, 's'), (84, -98), (0, -94), (-84, -98)]); b.boya(ca, c); (b.desen(ca, D, 0, -100, .7) if D else None); b.save(); b.kirp(ca)
    if isik: b.boya(ca, rgb('ffe2a0'), isik*.5, 0, ('r', 0, -120, 150, rgb('fff3cf')))
    b.yika(egri([(-180, -100), (-60, -190), (0, -290), (-20, -180), (-50, -90)]), K, .55, 10); [kivrim(b, [(0, -280), (i*26, -190), (i*52, -98)], 2.8*kon, a=.55) for i in (-2.4, -1.2, 0, 1.2, 2.4)]; b.restore(); b.kontur(ca, 4.6*L, en=60)
    n = 13
    for i in range(n): u = (i+.5)/n; xx = -164+328*u; yy = -112+16*math.sin(u*math.pi); q = egri([(xx-12, yy-2, 's'), (xx+12, yy-2, 's'), (xx+2+sal*3, yy+22, 's')]); b.boya(q, SAFRAN if sum(c) < 735 else rgb('efe6d6')); b.tel(q, MUREKKEP, 2.*L, .8)
    if tepe: b.hat(firca([(0, -282), (0, -308)], 5, uc=(1, 1), us=.1), SEPYA); b.altin(daire(0, -314, 10)); b.altin(egri([(-5, -322), (0, -344, 's'), (5, -322)])); b.tel(daire(0, -314, 10), MUREKKEP, 2*L)
    b.restore()
CR = (rgb('d8c49a'), rgb('c8b48c'), GOK, CAGLA, rgb('c98a6a'), HARDAL, rgb('b6c4bc'), rgb('dccfb8'))
def ordugah(b, tohum, y0, y1, n, s0=.20, s1=.6, renk_=None, isik=0., bos=None, x0=-60, x1=W+60, t=0., on=None):
    """Uzaktan yakına dizilmiş çadırlar. bos(x,y): oraya çadır konmaz."""
    r = rg(tohum, 3); L = []
    for i in range(n*3):
        u = r.uniform(0, 1)**.8; x = r.uniform(x0, x1); y = y0+(y1-y0)*u; s = s0+(s1-s0)*u
        if (bos and bos(x, y)) or any(abs(x-a)*.8 < (s+c_)*128 and abs(y-d) < (s+c_)*50 for a, d, c_, _ in L): continue
        L.append((x, y, s, int(r.integers(0, 99))))
        if len(L) >= n: break
    for x, y, s, k in sorted(L, key=lambda q: q[1]): c = (renk_ or CR)[k % len(renk_ or CR)]; cadir(b, x, y, s, c, isik=isik*(.5+.5*math.sin(k*1.7+t*.7)) if isik else 0., tepe=s > .3, kon=.8, sal=.3*math.sin(t*1.3+k))
    return L
# ---- saray
def saray(b, x, y, s=1., pencere=None, kapi=0., c=rgb('e9dcc0'), cati=rgb('6f8fa8'), isik=None):
    """Topkapı gibi: kule, kubbeler, revak. (x,y) taban ortası. pencere: ışıklı pencere rengi."""
    b.save(); b.tasi(x, y); b.olc(s); L = _L(b); K = kar(c, SEPYA, .5)
    def kutu(x0, y0, x1, c_=c): p = dik(x0, y0, x1, 6); b.boya(p, c_); b.yika(dik(x0, y0, x0+(x1-x0)*.25, 6), K, .55, 8); b.kontur(p, 4.2*L, en=40)
    def kubbe(x_, y_, r): p = egri([(x_-r, y_, 's'), (x_-r*.92, y_-r*.52), (x_-r*.4, y_-r*.92), (x_, y_-r), (x_+r*.4, y_-r*.92), (x_+r*.92, y_-r*.52), (x_+r, y_, 's')]); b.boya(p, cati); b.save(); b.kirp(p); b.yika(egri([(x_-r, y_), (x_-r, y_-r), (x_-r*.3, y_-r), (x_-r*.5, y_)]), MUREKKEP, .4, r*.1); [kivrim(b, [(x_, y_-r), (x_+i*r*.34, y_-r*.6), (x_+i*r*.45, y_)], 2., a=.4) for i in (-2, -1, 0, 1, 2)]; b.restore(); b.kontur(p, 4.*L, en=36); b.altin(firca([(x_, y_-r), (x_, y_-r-20)], 5, uc=(1, 1), us=.1)); b.altin(daire(x_, y_-r-22, 5))
    def pen(x_, y_, w=20, h=34, i=0): q = egri([(x_-w/2, y_, 's'), (x_-w/2, y_-h*.6, 's'), (x_, y_-h, 's'), (x_+w/2, y_-h*.6, 's'), (x_+w/2, y_, 's')]); b.boya(q, (pencere if pencere and (isik is None or i in isik) else rgb('4a5a70'))); b.kontur(q, 3*L)
    kutu(-420, -120, 420); [kubbe(-360+90*i, -120, 40) for i in range(9)]
    kutu(-90, -300, -10, kar(c, AK, .2)); p = egri([(-104, -300, 's'), (-50, -420, 's'), (4, -300, 's')]); b.boya(p, cati); b.kontur(p, 4*L); b.altin(daire(-50, -428, 6)); [pen(-50, -230-0*i, 24, 40, 20+i) for i in range(1)]
    [pen(-380+62*i, -44, 22, 42, i) for i in range(5)]; [pen(180+54*i, -44, 22, 42, 6+i) for i in range(5)]
    q = egri([(20, 8, 's'), (20, -70, 's'), (40, -96), (70, -112, 's'), (100, -96), (120, -70, 's'), (120, 8, 's')]); b.boya(q, rgb('3a2c26')); (b.boya(q, pencere or rgb('ffe7b0'), kapi) if kapi else None); b.kontur(q, 4.4*L)
    if kapi < .98: w = 50*(1-kapi); [(b.boya(dik(*sorted((70+i*50, 70+i*(50-w)))[:1], -84, sorted((70+i*50, 70+i*(50-w)))[1], 8), rgb('8a5a36')), b.tel(dik(sorted((70+i*50, 70+i*(50-w)))[0], -84, sorted((70+i*50, 70+i*(50-w)))[1], 8), MUREKKEP, 2.6*L)) for i in (-1, 1)]
    b.restore()
# ---- yazı, kâğıt
def satir(x0, x1, y, h=16, tohum=1, adim=None):
    """El yazısı izi: sağdan sola akan kıvrımlı satır; okunacak harf yok. Noktalar ayrı."""
    r = rg(tohum, 21); P = []; x = x1; N = []
    while x > x0:
        w = r.uniform(1.1, 2.3)*h; k = int(r.integers(0, 4)); P += [[(x, y), (x-w*.25, y-h*(.9 if k == 0 else .35)), (x-w*.5, y+h*(.5 if k == 1 else .05)), (x-w*.8, y-h*(.5 if k == 2 else .1)), (x-w, y+h*(.15 if k != 3 else .6))]]; (N.append((x-w*.5, y+(h*.85 if k % 2 else -h*.95))) if r.random() < .7 else None); x -= w+(h*.55 if r.random() < .28 else -h*.05)
    return P, N
def yaziz(b, x0, x1, y, h=16, tohum=1, u=1., c=MUREKKEP, a=.92, w=None):
    """Satırı u oranında yazar; ucun yerini döndürür."""
    P, N = satir(x0, x1, y, h, tohum); n = len(P); uc = (x1, y); k = u*n; w = w or h*.26; L = []
    for i, q in enumerate(P):
        if k <= i: break
        v = min(1., k-i); z = w*(.55+.5*np.abs(np.sin(np.linspace(.4, 3.0, 14)+i))); Q, z = kes_(ornek(q, 14), z, v); L.append(serit(Q, z)); uc = tuple(Q[-1])
    [L.append(daire(*q, w*.42)) for q in N if q[0] > uc[0]]; (b.hat(topla(L), c, a) if L else None); return uc
def kagit(b, x, y, w, h, a=0., c=rgb('f4e6c8'), satirlar=0, u=1., tohum=3, sh=20, golge=True, altin_=True, ic=None, kiv=0.):
    """Bir yaprak kâğıt; (x,y) ortası. ic(b): kâğıdın üstüne çizer (orta 0,0)."""
    b.save(); b.tasi(x, y); b.don(a); p = egri([(-w/2, -h/2, 's'), (0, -h/2-3), (w/2, -h/2, 's'), (w/2+3, 0), (w/2, h/2-kiv*18, 's'), (0, h/2+4), (-w/2, h/2, 's'), (-w/2-3, 0)])
    if golge: b.save(); b.tasi(14, 18); b.yika(p, SEPYA, .5, 14); b.restore()
    b.boya(p, c, ton=(-w/2, -h/2, w/2, h/2, kar(c, AK, .55))); L = _L(b); b.kontur(p, 3.6*L, SEPYA, en=60); uc = None
    if altin_: b.altin(dik(-w/2+22, -h/2+22, w/2-22, h/2-22), 1., 3.2)
    if satirlar: st = (h-110)/max(1, satirlar); k = u*satirlar; [None for _ in ()]; uc = [yaziz(b, -w/2+58, w/2-58-(0 if i else w*.18), -h/2+70+st*i, sh, tohum+i, min(1., k-i)) for i in range(satirlar) if k > i]; uc = uc[-1] if uc else (w/2-58-w*.18, -h/2+70)
    if ic: ic(b)
    m = b.C.getTotalMatrix(); b.restore()
    if uc is not None: q = m.mapXY(*uc); return q.x()/b.S, q.y()/b.S
def kalem(b, x, y, a=-.9, s=1.):
    """Kamış kalem; ucu (x,y)."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); p = egri([(0, 0, 's'), (22, -8), (40, -10), (250, -11, 's'), (254, 0), (250, 11, 's'), (40, 9), (14, 5)]); b.boya(p, rgb('a8743c')); b.yika(egri([(0, 2), (250, 2), (250, 14), (0, 14)]), SEPYA, .5, 4); b.boya(egri([(0, 0, 's'), (20, -7), (30, -2), (14, 5)]), MUREKKEP); b.kontur(p, 3.4*_L(b)); [kivrim(b, [(110+70*i, -11), (114+70*i, 0), (110+70*i, 11)], 3.) for i in range(2)]; b.restore()
def el_yazan(b, x, y, s=1.5, c=LAL, D=None, ic=rgb('d8c49a'), ten=None, a=-2.62, kol=None):
    """Yazan sağ el: kalemin ucu (x,y); kol sağ alttan gelir. Kalem parmakların arasından geçip elin sırtına yatar."""
    T = ten or KISI['baba']['ten']; ca, sa = math.cos(a), math.sin(a); ux, uy = 118*ca+40*sa, 118*sa-40*ca; b.save(); b.tasi(x, y); b.olc(s); b.tasi(-ux, -uy); wx, wy = -8*ca, -8*sa; yen(b, kol[0] if kol else (1150, 830), kol[1] if kol else (470, 345), (wx, wy), 186 if kol else 330, 88, c, D, .95, tohum=5, kol_agzi=ic); el(b, 0, 0, a, 1.05, 'kalem', -1, T, elde=lambda q: kalem(q, 112, 38, -2.32, .78)); b.restore()
def ucu(x0, x1, y, h, tohum, u):
    """yaziz satırı u oranında yazıldığında kalemin ucu."""
    P, _ = satir(x0, x1, y, h, tohum); k = min(u, 1.)*len(P); i = math.ceil(k)-1
    if i < 0: return float(x1), float(y)
    return tuple(ara_(ornek(P[i], 14), k-i))
def el_yeri(t, L, d=.28, kalk=30, uc=ucu):
    """Sırayla yazılan satırlarda her satırın yazılan oranı ve kalemin ucu. L: (başlar, biter, x0, x1, y, h, tohum[, dict(o=oran, c=renk)]).
    Satır değişirken kalem kalkar ve öbür satırın başına süzülür (tek karede atlamaz); mürekkep kalem inince başlar."""
    n = len(L); o = [(q[7] if len(q) > 7 else {}).get('o', 1.) for q in L]; A = [q[0]+(.6*d if i else 0.) for i, q in enumerate(L)]; B = [min(q[1], A[i+1]-d) if i < n-1 else q[1] for i, q in enumerate(L)]; u = [ln(t, a, z)*k for a, z, k in zip(A, B, o)]
    i = max([j for j in range(n) if t >= A[j]-d] or [0]); x, y = uc(*L[i][2:7], u[i])
    if i and t < A[i]: g = sm(t, A[i]-d, A[i]); x0, y0 = uc(*L[i-1][2:7], o[i-1]); x, y = x0+(x-x0)*g, y0+(y-y0)*g-kalk*math.sin(math.pi*g)
    return u, (x, y)
def yaz_el(b, t, L, d=.28, kalk=30, ciz=yaziz, uc=ucu, **kw):
    """Satırları sırayla yazar, yazan elin yerini döndürür."""
    u, p = el_yeri(t, L, d, kalk, uc); [ciz(b, *q[2:7], v, **{**kw, **({'c': q[7]['c']} if len(q) > 7 and 'c' in q[7] else {})}) for q, v in zip(L, u) if v > 0]; return p
def mum(b, x, y, s=1., boy=1., t=0., yan=1., eg=0., maden=None):
    """maden: şamdan altın yerine bu renkte (rengi çekilmiş sahnede tek parlayan şey olmasın)."""
    al_ = (lambda q: b.boya(q, maden)) if maden is not None else b.altin; b.save(); b.tasi(x, y); b.olc(s); L = _L(b); h = 150*boy; ay = egri([(-26, 8, 's'), (-34, 22, 's'), (34, 22, 's'), (26, 8, 's')]); al_(ay); b.kontur(ay, 3.2*L); p = daire(0, 0, 66, 15); al_(p); b.save(); b.kirp(p); b.yika(daire(0, 7, 66, 13), SEPYA, .45, 4); b.restore(); b.kontur(p, 3.6*L, en=44); b.tel(daire(0, -3, 51, 9.5), rgb('5a3c1c'), 2.2*L); ho = egri([(-22, -4, 's'), (-19, -24, 's'), (19, -24, 's'), (22, -4, 's'), (0, 1)]); al_(ho); b.kontur(ho, 3.*L, en=30); q = egri([(-15, -16, 's'), (-15, -16-h, 's'), (0, -20-h), (15, -16-h, 's'), (15, -16, 's')]); b.boya(q, rgb('f3e2bd')); b.yika(dik(-16, -20-h, -6, -14), SEPYA, .35, 3); b.kontur(q, 3.6*L); b.hat(firca([(0, -18-h), (2, -32-h)], 4, uc=(1, 1), us=.1))
    if yan: f = 1+.08*math.sin(t*11)+.05*math.sin(t*17+1); e = 5*math.sin(t*3.1)+eg; b.boya(egri([(-11, -38-h), (-5+e*.3, -62-h), (e, -62-h-38*f, 's'), (8+e*.3, -60-h), (11, -38-h), (0, -26-h)]), rgb('f08a2c'), yan); b.boya(egri([(-6, -38-h), (e*.4, -60-h-12*f, 's'), (6, -38-h), (0, -29-h)]), rgb('ffe9a8'), yan)
    b.restore()
def isik_(b, x, y, r, c=rgb('ffdf9a'), a=.6):
    """Islak kâğıtta açılan ışık: koyu boyayı açar."""
    b.C.drawPath(daire(x, y, r), _p_(c, a, x, y, r))
def _p_(c, a, x, y, r): return skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x, y), r, [renk(c, a), renk(c, a*.35), renk(c, 0)], [0, .45, 1]), BlendMode=skia.BlendMode.kScreen)
def karart(b, a, c=rgb('241d2c'), isiklar=()):
    """Gece: bütün resmi koyu yıkar; ışıkların çevresi açık kalır."""
    if a <= 0: return
    C = b.C; C.save(); C.saveLayer(None, skia.Paint(BlendMode=CARP)); C.drawPath(tum(), skia.Paint(Color=renk(kar(AK, c, a))))
    for x, y, r, g in isiklar: C.drawPath(daire(x, y, r), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x, y), r, [renk(AK, g), renk(AK, g*.5), renk(AK, 0)], [0, .4, 1])))
    C.restore(); C.restore()
def mumlu(b, x, y, r, koyu=rgb('1b1530'), a=1., ic=.13, orta=.46, sicak=rgb('ffdca6'), ara=rgb('a8645a')):
    """Tek mumun aydınlattığı yer: yakını sıcak, uzağı gece mavisi; altın da karanlıkta söner. Kişilerden önce çağrılır."""
    G = lambda R: skia.GradientShader.MakeRadial((x, y), r, R, [0, ic, orta, 1.]); g = lambda v: _gri(1-a*(1-v)); B_ = MODU if b.saydam else CARP
    b.C.drawPath(tum(), skia.Paint(Shader=G([renk(kar(AK, rgb('fff3dc'), a)), renk(kar(AK, sicak, a)), renk(kar(AK, ara, a)), renk(kar(AK, koyu, a))]), BlendMode=B_)); b.A.drawPath(tum(), skia.Paint(Shader=G([g(1.), g(.95), g(.42), g(.08)]), BlendMode=MODU))
def duvar(b, x, y, s=1., yon=1, a=.6, blur=16., egil=0., c=rgb('160f24'), tur='mus'):
    """Mumun çadır bezine düşürdüğü kocaman gölge. (x,y) baş merkezi."""
    b.save(); b.tasi(x, y); b.don(egil*.12); b.olc(s*yon, s); t = [(-62, -150), (-120, -176), (-132, -226), (-92, -272), (-30, -292), (-24, -346), (8, -358), (40, -346), (44, -290), (96, -262), (118, -214), (104, -160), (78, -138)]; yz = [(80, -60), (86, -30), (98, 4), (82, 18), (84, 44), (70, 66), (64, 104), (30, 140)] if tur != 'yasli' else [(80, -60), (88, -30), (102, 4), (84, 18), (88, 44), (82, 110), (48, 196), (14, 190)]
    b.yika(egri(t+yz+[(54, 176), (150, 210), (210, 320), (236, 620), (250, 900), (-260, 900), (-236, 600), (-210, 320), (-150, 212), (-58, 176), (-66, 100), (-92, 40), (-84, -60)]), c, a, blur); b.restore()
def kus(b, x, y, s, t, c=MUREKKEP, a=0.):
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); k = math.sin(t*9); b.hat(egri([(-26, 2), (-4, -6), (18, -5), (30, 0, 's'), (16, 5), (-8, 6), (-40, 10, 's')]), c); [b.hat(egri([(8, -3, 's'), (-6, -24*k-6), (-24-6*i, -44*k-6*i, 's'), (-14, -16*k), (-12, 2, 's')]), c, .95 if i == 0 else .7) for i in (0, 1)]; b.restore()
def asker_(b, x, y, s, yon=1, c=None, tohum=1, bak=(0, 0), isik=0., mizrak=False, **q):
    """Kalabalıktaki yeniçeri: yüz çizgili, gövde sade."""
    r = rg(tohum, 90); cc = [rgb('6d7f8f'), rgb('8a5a3a'), rgb('6b7a52'), rgb('7c4a44'), rgb('8f7a58'), rgb('5d6478')]; c = c or cc[int(r.integers(0, 6))]; K_ = dict(KISI['asker']); K_.update(burun=float(r.uniform(-5, 12)), en=float(r.uniform(-8, 14)), cu=float(r.uniform(-4, 8)), kk=float(r.uniform(.8, 1.5)), sakal=('yok', 'yok', 'kisa', 'uzun')[int(r.integers(0, 4))], sac=[R for R in (rgb('3a2618'), rgb('6e655c'), rgb('231612'), rgb('7a4a28'))][int(r.integers(0, 4))], ten=kar(KISI['asker']['ten'], rgb('c98f62'), float(r.uniform(0, .5))))
    if mizrak: b.hat(firca([(x-70*s*yon, y+600*s), (x-74*s*yon, y-560*s)], 9*s+1, uc=(1, 1), us=.1), SEPYA); b.boya(egri([(x-74*s*yon, y-640*s, 's'), (x-60*s*yon, y-570*s), (x-74*s*yon, y-540*s, 's'), (x-88*s*yon, y-570*s)]), rgb('a9b4ba')); b.kontur(egri([(x-74*s*yon, y-640*s, 's'), (x-60*s*yon, y-570*s), (x-74*s*yon, y-540*s, 's'), (x-88*s*yon, y-570*s)]), 2.4)
    K_['tel'] = kar(K_['sac'], MUREKKEP, .5); KISI['_a%d' % tohum] = K_; GIY['_a%d' % tohum] = (c, None, KUM, None, [NAR, LACIVERT, ZUMRUT, HARDAL][int(r.integers(0, 4))]); kisi(b, x, y, s, yon, '_a%d' % tohum, dict(bak=bak, **q.pop('yuz', {})), **q)
__all__ = [n for n in globals() if not n.startswith('_')]+['_L', '_p_']
