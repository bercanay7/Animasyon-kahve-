"""O: Kelime. Kanun, terazi, eve dönen esir, türbe, bütün işleme; iğne seyirciye uzatılır."""
from yardim import *
import s_a, s_g, s_n, ulke
from s_a import satir
from s_h import kf, kd
from ulke import zemin, kur, TUM_KAM, TUM_L
from s_k import turbe, sanduka, selvi, koy_resim, KRM
T_ = lambda i, w, **k: kel(i, w, **k)
def T0(): return z_('O01')-1.45
def T_1(): return T0()+1.75                                                               # kapıdan geçildi, sayfa kareyi doldurdu
def T_2(): return z_('O02')-.95                                                           # sayfa düşer, terazi kalır
def T_3(): return z_('O03')-1.15                                                          # şerit sağa kayar
def T_4(): return z_('O04')-1.95
def T_5(): return z_('O05')-1.75
def T_6(): return z_('O06')-.75
# ---- O01: kanun sayfası
KSY = [satir(980, 1750, 452+104*i, 40+i, 1.62) for i in range(3)]
MD = (520, 520, 300)                                                                      # minyatürün yeri
def _kanun(b):
    b.parca(tum(), rgb('e9dcbc'), 'keten', 0, 1, 0, kal=.8, dokuH=.55)
    for k, c, m in ((26, rgb('1f4a5c'), 'kadife'), (66, rgb('8c2230'), 'kadife')): p = skia.Path(); p.addPath(dik(k, k, W-k, H-k, 16)); p.addPath(dik(k+26, k+26, W-k-26, H-k-26, 10)); p.setFillType(skia.PathFillType.kEvenOdd); b.parca(p, c, m, 6, 11, 7)
    p = skia.Path(); p.addPath(dik(50, 50, W-50, H-50, 10)); p.addPath(dik(68, 68, W-68, H-68, 10)); p.setFillType(skia.PathFillType.kEvenOdd); b.parca(p, rgb('c8963a'), 'sirma', 5, 8, 4)
    b.kordon(dik(25, 25, W-25, H-25, 16), ALTIN, 6); b.kordon(dik(98, 98, W-98, H-98, 8), ALTIN, 6)
    for x, y in ((62, 62), (W-62, 62), (W-62, H-62), (62, H-62)): b.parca(daire(x, y, 42), rgb('1f4a5c'), 'kadife', 14, 20, 10); gunes_(b, x, y, 33, ALTIN, KIZIL, 12, 22)
    # başlık tezhibi: lacivert bir kubbe
    p = egri([(960, 330, 's'), (960, 236), (1060, 210), (1210, 200), (1365, 128, 's'), (1520, 200), (1670, 210), (1770, 236), (1770, 330, 's')]); b.parca(p, LACI, 'kadife', 10, 24, 12); b.kordon(p, ALTIN, 8, h=4); b.save(); b.kirp(p)
    for i, (x, y, r) in enumerate(((1365, 262, 44), (1220, 276, 28), (1510, 276, 28), (1090, 288, 22), (1640, 288, 22))): gunes_(b, x, y, r, ALTIN, KIZIL, 12, 22)
    for z in (-1, 1): [b.kordon(egri([(1365+z*(60+130*j), 316), (1365+z*(90+130*j), 286), (1365+z*(126+130*j), 306), (1365+z*(112+130*j), 322)], False), TURKU, 5, met=.2) for j in range(3)]
    b.restore(); [b.dikis(yol([(975, y), (1755, y)]), rgb('c8b48a'), 14, 12, 2.6, .7) for y in (486, 590, 694)]
    x, y, r = MD; q = egri([(x-r*.86, y+r, 's'), (x-r*.86, y-r*.30), (x-r*.62, y-r*.86), (x, y-r*1.18), (x+r*.62, y-r*.86), (x+r*.86, y-r*.30), (x+r*.86, y+r, 's')]); b.parca(q, rgb('c98a3a'), 'atlas', 8, 26, 14); b.kordon(q, ALTIN, 12, h=6)
def _burc(b, x, y, dx, w_, h_, k): b.parca(dik(x+dx-w_/2, y+90-h_*k, x+dx+w_/2, y+100, 3), rgb('dcc8a0'), 'keten', 18, 9, 7, dokuH=.4); [b.parca(p, rgb('dcc8a0'), 'keten', 20, 5, 4, dokuH=.4) for p in s_a._dis(b, x+dx-w_/2-4, x+dx+w_/2+4, y+90-h_*k, 18, 15)]; b.dikis(yol([(x+dx-w_/2, y+120-h_*k), (x+dx+w_/2, y+120-h_*k)]), rgb('b4543a'), 14, 8, 4)
def _minyatur(b, u, t):
    """Kemerin içinde taht ve surlu şehir; oturan, kanunun ait sayıldığı kişi (canlandırma)."""
    x, y, r = MD; q = egri([(x-r*.80, y+r-14, 's'), (x-r*.80, y-r*.28), (x-r*.57, y-r*.80), (x, y-r*1.09), (x+r*.57, y-r*.80), (x+r*.80, y-r*.28), (x+r*.80, y+r-14, 's')]); b.save(); b.kirp(q); b.parca(q, rgb('5f9aa8'), 'atlas', 10, 20, 4)
    b.parca(egri([(x-r, y+60, 's'), (x-120, y+20), (x+60, y+44), (x+r, y+10, 's'), (x+r, y+r, 's'), (x-r, y+r, 's')]), rgb('7f8f4a'), 'kadife', 14, 20, 8)
    for i, (dx, w_, h_) in enumerate(((-176, 74, 150), (-96, 60, 110), (100, 60, 118), (182, 78, 156))): k = yay(u, .05*i, .35+.05*i, .6) if u < 1 else 1.; k = max(k, 0) if u > .05*i else -1; (None if k <= 0 else _burc(b, x, y, dx, w_, h_, k)) if True else None # x+dx+w_/2, y+100, 3), rgb('dcc8a0'), 'keten', 18, 9, 7, dokuH=.4); [b.parca(p, rgb('dcc8a0'), 'keten', 20, 5, 4, dokuH=.4) for p in s_a._dis(b, x+dx-w_/2-4, x+dx+w_/2+4, y+90-h_*k, 18, 15)]; b.dikis(yol([(x+dx-w_/2, y+120-h_*k), (x+dx+w_/2, y+120-h_*k)]), rgb('b4543a'), 14, 8, 4)
    g = yay(u, .30, .85, .7)
    if g > .01:
        b.save(); b.tasi(x, y+r+330*(1-g)); taht(b, 0, -20, .66, rgb('8c2230'), h=30); b.tasi(0, -250); b.olc(.86); kf_ = rgb('8a2a34')
        bust(b, 0, 0, 1., 1, kf_, None, KAHVE, cap=kar(kf_, FIL, .5), kusak=ALTIN, uz=430, tohum=61); yuz(b, 0, 0, 1., a=0, sakal=rgb('3a221a'), sakalt='kisa', sboy=.5, biyik=1., ten=rgb('d9a578'), en=.96, burun=1.12, tohum=161, bak=(.7, .15), kas=.2, goz=kirp_goz(t, T_('O01', 'sayılan'), T_('O01', 'öldürebilir')+.6)); sarik(b, 0, -86, 122, 74, col=FIL, tepe=rgb('8c2230'), tepeh=40, n=6, tohum=9); b.restore()
    b.restore()
def el_o(b, x, y, col, t, a=3.55, w0=150, w1=104, L=1., ten=rgb('c99a72'), h=60):
    """İşleyen el: iğneyi tutar; kol sağ alttan gelir."""
    kol(b, [(x+560*L, y+640*L), (x+330*L, y+300*L), (x+62, y+58)], w0, w1, col, 'kadife', h, ten=ten, els=2.4, a=a)
ACK = (1, 1)                                                                              # "o kelime": bu yazıda örtüsüz duran kelime (satır, sıra)
def _acilan(b, n):
    """O kelime: yaması sökülür, düşer; altından kızıl iplikle yazılmış söz çıkar."""
    P = np.array(KSY[ACK[0]][ACK[1]]); x, y = (P[:, 0].min()+P[:, 0].max())/2, P[:, 1].mean()-4; w = np.ptp(P[:, 0])+60; s_ = ykel('O01', 'sonunda')-.05; d = ykel('O01', 'kanuna')-.05; u = ln(n, d, d+.95)
    b.ip(yol(ornek([tuple(p) for p in P], 60)), rgb('b3202a'), 12, 1., 5., .5)
    if u < 1: b.save(); b.tasi(x+70*u, y+620*u*u); b.don(-.55*u); b.olc(1+.25*math.sin(math.pi*min(1, u*1.6))); s_a.yama_ciz(b, 0, 0, w, 92, 1-.80*sm(n, s_, d), tohum=5, h0=16+60*sm(u, 0, .3)); b.restore()
def kanun(b, t):
    bas(b, 'kanun', _kanun, 1.2); _minyatur(b, ln(t, T_('O01', "Mehmed'in")+.25, T_('O01', "Fatih'e")+.75), t)
    a, z = T_('O01', 'Tahta')-.15, T_('O01', 'öldürebilir')+.62; N_ = sum(len(P) for S_ in KSY for P in S_); u = ln(t, a, z)*N_; uc = None
    for S_ in KSY:
        for P in S_:
            if u <= 0: break
            n = min(len(P), u); u -= len(P); Q = ornek(P, 60)[:max(2, int(60*n/len(P)))]; uc = Q[-1]
            if YT[0] is None or P is not KSY[ACK[0]][ACK[1]]: b.ip(yol(Q), LACI, 10, 1., 4., .5); [b.ip(daire(P[j][0], P[j][1]-32, 2.6), LACI, 6, 1., 3., .4) for j in range(2, int(n)-1, 5)]
    if YT[0] is not None: _acilan(b, YT[0])
    # el: ilk kez duraksamadan; satır sonundan başına sıçramaz, kayar
    def yer(q):
        v = ln(q, a, z)*N_
        for S_ in KSY:
            for P in S_:
                if v <= len(P): return ornek(P, 60)[min(59, int(60*max(v, 0)/len(P)))]
                v -= len(P)
        return P[-1]
    Q_ = [yer(t+.025*i) for i in range(-4, 5)]; ex, ey = sum(p[0] for p in Q_)/9, sum(p[1] for p in Q_)/9; gi, ci = sm(t, a-1.2, a-.1), sm(t, z+.05, z+.9); dk = 16*math.sin(t*21)*(a < t < z); X, Y = ex+700*(1-gi)+760*ci, ey+640*(1-gi)+520*ci
    # mühür: "Uygundur"
    m = T_('O01', 'Uygundur')
    if t > m-.32:
        d = dus_(t, m-.32, m+.02); q = 1-d; b.save(); b.tasi(1110, 792-240*q); b.olc(1+.9*q); b.kat(min(1, d*4)); b.parca(egri([(86*(1+.05*math.sin(i*2.4))*math.cos(i*.3927), 86*(1+.05*math.sin(i*2.4))*math.sin(i*.3927)) for i in range(16)]), rgb('b3202a'), 'atlas', 20+50*q, 18, 13); b.kordon(daire(0, 0, 66), rgb('e07a5a'), 6, met=.4, h=4); gunes_(b, 0, 0, 50, ALTIN, None, 16, 40+50*q); b.restore(); b.restore()
    if gi > 0 and ci < 1:
        igne(b, X, Y, 300, math.pi+.62+.05*math.sin(t*21), 11, (236, 230, 214), h=70); g = (X+math.sin(.62)*288, Y-math.cos(.62)*288); b.ip(egri([g, (g[0]+60, g[1]+90), (g[0]-30, g[1]+240), (g[0]+90, g[1]+420), (g[0]+260, g[1]+700)], False), LACI, 7, 1., 5., .5); el_o(b, X+26, Y-44+dk*.5, rgb('23564a'), t, a=3.75)
KAN_L = isik_((-.55, -.66, .52), (1.16, 1.06, .88), (.34, .34, .38), (.10, .08, .06), [], (560, 300, 1700, ((255, 240, 204), (244, 218, 168), (180, 150, 116)), (0, .5, 1), .35), 1.0, ruz=.3)
KZ = 6.2; KC = (960, 800)                                                                 # kapıdan geçiş: büyüme ve merkez
def gecit(b, t):
    """N03'ün suru; kapının içinde kanun sayfası küçücük durur, üstüne yürürüz."""
    v = sm(t, T0(), T_1()); z = math.exp(math.log(KZ)*v); cx, cy = lerp(960, KC[0], v**.6), lerp(590, KC[1], v**.6); b.save(); b.tasi(960-(960-540*0-0)*0, 540); b.olc(z); b.tasi(-cx, -cy); s_n.sur_(b, t); b.save(); b.kirp(s_a.KAPI(1)); b.kat(sm(t, T0(), T0()+.45)); b.tasi(KC[0], KC[1]); b.olc(1/KZ); b.tasi(-960, -540); kanun(b, t) if v > .02 else None; b.restore(); b.restore(); b.restore()
# ---- O02: terazi
def _tduvar(b):
    b.parca(dik(-60, -60, 2140, 1140), rgb('1f4a48'), 'kadife', 0, 1, 0, kal=1.1)
    for i in range(7): x = -30+340*i; b.kordon(yol([(x, 150), (x, 800)]), rgb('8a7a3a'), 6, met=.3, a=.8)
    for i in range(6): x = 140+340*i; k = egri([(x-118, 760, 's'), (x-118, 380), (x-70, 280), (x, 240), (x+70, 280), (x+118, 380), (x+118, 760, 's')]); b.parca(k, rgb('27605a'), 'atlas', 6, 24, 10); b.kordon(k, rgb('b9983e'), 6, h=3); gunes_(b, x, 480, 40, rgb('c9a24a'), rgb('8c2230'), 14, 12)
    b.parca(dik(-60, 836, 2140, 1200, 0), rgb('5a2a2a'), 'kadife', 10, 40, 16); b.kordon(yol([(-60, 838), (2140, 838)]), ALTIN, 10, h=5); sacakli(b, 120, 60, 16, rgb('8c2230'), x0=-60, x1=2140, ust=-120)
def serit_p(b, u, t, yama):
    """Kefedeki satır: çiğ keten şerit, üstünde işleme satır; yama: birinde bir kelime örtülüdür."""
    p = egri([(-186, -150, 's'), (0, -160), (186, -150, 's'), (190, -92), (186, -22, 's'), (0, -30), (-186, -22, 's'), (-190, -92)]); b.parca(p, rgb('ecdfc0'), 'keten', 98, 12, 8, dokuH=.6); b.kordon(p, rgb('b9a27a'), 4, met=0)
    S_ = satir(-160, 162, -86, 91 if yama else 92, 1.18)
    for i, P in enumerate(S_): b.ip(egri(P, False), LACI, 8, 1., 3.5, .5)
    if yama: P = np.array(S_[1]); m = P.mean(0); k = u; b.save(); b.tasi(m[0], m[1]-6); b.don(-.05-.42*k); b.tasi(26*k, -30*k); w_, h_ = np.ptp(P[:, 0])+30, 74; b.parca(egri([(-w_/2, -h_/2, 's'), (0, -h_/2+3), (w_/2, -h_/2, 's'), (w_/2-2, 0), (w_/2, h_/2, 's'), (0, h_/2+2), (-w_/2, h_/2, 's')]), rgb('f6ecd6'), 'keten', 106+40*k, 11, 7, dokuH=.7); [b.ip(yol([(q*w_, -h_/2-7), (q*w_+6, h_/2+7)]), KIZIL, 6, 1-.7*k, 4., .5) for q in (-.3, 0, .3)]; b.restore()
def ip_sag(): return [(1230, 552), (1500, 540), (1800, 470), (2060, 520), (2400, 430), (2900, 470), (3300, 420), (3760, 520), (4040, 640), (4290, 640)]
def tera(b, t):
    bas(b, 'tduvar', _tduvar, pay=160); g = yay(t, T_2()+.30, T_2()+1.15, .7); q = T_('O02', 'saklıyordu'); w = T_('O02', 'utancından'); s_ = T_('O02', 'saklamadı'); e = .055*math.sin(t*2.1)+.02*math.sin(t*5.3)
    b.save(); b.tasi(0, 1100*(1-g)); kk = math.sin(math.pi*ln(t, w-.15, w+.75))**2*.62+.12*math.sin(math.pi*ln(t, q-.05, q+.4)); pr = sm(t, s_-.1, s_+.3)*(1-sm(t, s_+.9, s_+1.7))
    sol = lambda c: serit_p(c, kk, t, True)
    def sag(c): serit_p(c, 0, t, False); c.isik(dik(-190, -160, 190, -20, 20), (255, 220, 150), .22*pr, 40) if pr > 0 else None
    s_g.terazi(b, t, e, sol, sag, 1.)
    for yan, ad, c, i in ((-1, 'Kronik', KIZIL, 'Kronik'), (1, 'Kanun', LACI, 'Kanun')): X_, Y_ = s_g.kefe_yeri(yan, e); b.kordon(yol([(X_, Y_+72), (X_, Y_+118)]), ALTIN, 6, h=60, met=.4); adlik(b, ad, X_, Y_+150, c, sm(t, T_('O02', i)-.10, T_('O02', i)+.5), 62)
    b.restore()
def _ciz_ip(b, t):
    """Düz satırın ipi kefeden çıkar, bizi sağa götürür."""
    u = ln(t, T_('O02', 'saklamadı')+.25, T_('O03', 'Kitabında')); P = ornek(ip_sag(), 220); n = max(2, int(219*sm(u))); b.kordon(yol(P[:n]), LACI, 7, met=0, h=6) if u > 0 else None
# ---- O03: şerit dünya: terazi (0) | Bavyera sokağı (2080-3360) | ev (3360-4760) | Bursa (4860-7000)
EV = 4040; EY_ = 1010
def _k_gok(b): gok(b, 2700, 300, rgb('8fb4b8'), rgb('f3dcae'), 34, None, 16, tohum=51, ton=.06, R=2400) if False else None
def _sokak(b):
    b.parca(dik(2060, -60, 3420, 1200), rgb('9cbcb8'), 'atlas', 0, 1, 0, kal=.8, ton=(0, 60, 0, 760, rgb('f6e2b4'))); [bulut(b, x, y, s, rgb('fbf3e0'), .9, 'bez', tohum=i+510, ic=rgb('d8cfb8'), en=1.5, h=6) for i, (x, y, s) in enumerate(((2330, 200, 1.1), (2800, 120, 1.4), (3230, 240, .9)))]
    b.parca(egri([(2060, 640, 's'), (2300, 560), (2620, 620), (2980, 540), (3420, 600, 's'), (3420, 1200, 's'), (2060, 1200, 's')]), rgb('6f9478'), 'kece', 12, 50, 20)
    def evcik(x, y, w, h, c, ca, i):
        b.parca(dik(x-w/2, y-h, x+w/2, y, 3), c, 'keten', 20, 14, 8, dokuH=.4); [b.parca(yol(P, True), rgb('6a3f26'), 'iplik', 26, 6, 5) for P in ([(x-w/2, y-h), (x-w/2+16, y-h), (x-w/2+16, y), (x-w/2, y)], [(x+w/2-16, y-h), (x+w/2, y-h), (x+w/2, y), (x+w/2-16, y)], [(x-w/2, y-h*.52), (x+w/2, y-h*.52), (x+w/2, y-h*.52+15), (x-w/2, y-h*.52+15)], [(x-w*.44, y-h*.5), (x-w*.36, y-h*.5), (x-w*.10, y), (x-w*.18, y)])]
        b.parca(egri([(x-w*.62, y-h+14, 's'), (x, y-h-w*.80, 's'), (x+w*.62, y-h+14, 's')]), ca, 'kadife', 28, 22, 14); [b.dikis(yol([(x-w*.62*q, y-h+14-w*.8*(1-q)), (x+w*.62*q, y-h+14-w*.8*(1-q))]), kar(ca, SIYAH, .35), 18, 10, 4) for q in (.3, .55, .8)]; [b.parca(dik(x+dx-20, y-h*.86, x+dx+20, y-h*.62, 3), rgb('f2c860'), 'atlas', 30, 7, 6) for dx in (-w*.2, w*.2)]
    for i, (x, y, w, h, c, ca) in enumerate(((2290, 790, 210, 220, rgb('efe2c4'), rgb('a8442e')), (2520, 770, 180, 180, rgb('e8cfa0'), rgb('7a4030')), (2760, 780, 230, 250, rgb('f0e6cf'), rgb('b8562e')), (3010, 770, 190, 190, rgb('dfd0b0'), rgb('8f3a2c')), (3230, 790, 200, 230, rgb('efdcb4'), rgb('a04a30')))): evcik(x, y, w, h, c, ca, i)
    P = [(2040, 800), (2500, 782), (3000, 790), (3420, 784)]; q = tepe(b, P, rgb('8f8a5a'), h=34, kabH=24); tarla(b, q, P, 131, rgb('9a9460'), rgb('7a8450'), 6, 160, .8, .3); yolcuk(b, [(2040, 990), (2700, 980), (3440, 992)], (110, 110), rgb('c8b48c'), 40)
def _ev(b):
    b.parca(dik(3360, -60, 4780, 1200), rgb('a8683a'), 'kadife', 40, 30, 10, kal=1.); [b.parca(dik(3380+200*i, 60, 3392+200*i, 830, 2), rgb('8a5028'), 'iplik', 44, 5, 4) for i in range(7)]; b.parca(dik(3360, 830, 4780, 1200), rgb('6a4026'), 'iplik', 44, 24, 10); [b.dikis(yol([(3360, y), (4780, y)]), rgb('4a2a18'), 40, 30, 4) for y in (900, 980, 1060)]
    [b.parca(dik(3360, y, 4780, y+34, 4), rgb('5f3a20'), 'iplik', 52, 12, 9) for y in (30,)]; r = _r(512)
    for y, x0, x1 in ((330, 3560, 3900),):                                                # raf ve kitaplar
        x = x0+8
        while x < x1-30: w = r.uniform(20, 36); h_ = r.uniform(80, 118); b.parca(dik(x, y-h_, x+w, y, 4), (KIZIL, LACI, ZEYTIN, HARDAL, BORDO, TURKU)[int(r.integers(6))], 'kadife', 56, 8, 7); b.kordon(yol([(x, y-h_*.75), (x+w, y-h_*.75)]), ALTIN, 4); x += w+r.uniform(0, 8)
        b.parca(dik(x0-10, y, x1+10, y+18, 4), rgb('4f2f1a'), 'iplik', 62, 8, 7)
    # pencere: kasabanın akşamı
    k = egri([(4430, 560, 's'), (4430, 330), (4470, 250), (4540, 220), (4610, 250), (4650, 330), (4650, 560, 's')]); b.parca(k, rgb('f6d890'), 'atlas', 48, 14, -6); b.save(); b.kirp(k); b.parca(egri([(4420, 500, 's'), (4500, 470), (4580, 500), (4660, 476, 's'), (4660, 570, 's'), (4420, 570, 's')]), rgb('7f9a78'), 'kece', 52, 10, 6); [b.parca(egri([(x-34, 520, 's'), (x, 470, 's'), (x+34, 520, 's')]), rgb('a8442e'), 'kadife', 56, 8, 6) for x in (4480, 4580)]; b.restore(); b.kordon(k, rgb('5f3a20'), 18, met=0, h=10); b.kordon(yol([(4540, 226), (4540, 556)]), rgb('5f3a20'), 9, met=0, h=8); b.parca(dik(4400, 556, 4680, 582, 4), rgb('5f3a20'), 'iplik', 60, 9, 8)
    # ocak
    b.parca(egri([(3460, 830, 's'), (3460, 560), (3500, 480), (3560, 460), (3620, 480), (3660, 560), (3660, 830, 's')]), rgb('4a7a6a'), 'atlas', 58, 40, 22); [b.dikis(yol([(3462, y), (3658, y)]), rgb('d9e0c0'), 20, 12, 4) for y in (560, 640, 720)]; b.parca(egri([(3510, 820, 's'), (3510, 740), (3560, 706), (3610, 740), (3610, 820, 's')]), rgb('2a1712'), 'bez', 64, 10, -6)
def _ev_on(b):
    """Evin kesik duvarı: kapı dikmesi ve çatı."""
    b.parca(dik(3300, -60, 3440, 1200, 4), rgb('5f3a20'), 'iplik', 200, 34, 22, aci=1.57); [b.dikis(yol([(x, -40), (x, 1190)]), rgb('3a2010'), 60, 30, 5, .7) for x in (3335, 3370, 3405)]; b.parca(egri([(3240, 30, 's'), (4040, -260, 's'), (4860, 30, 's'), (4860, -400, 's'), (3240, -400, 's')]), rgb('a8442e'), 'kadife', 190, 30, 16); b.parca(dik(4740, -60, 4880, 1200, 4), rgb('5f3a20'), 'iplik', 200, 34, 22, aci=1.57)
TOP = [(ISA, -505, 176, 58), (SUL, -404, 206, 62), (MUS, -300, 164, 56)]                  # kumaş topları: renk, x, boy, yarı en
def _masa_o(b):
    x = EV; b.parca(dik(x-640, 786, x+620, 842, 6), rgb('8a5a34'), 'iplik', 150, 16, 12); b.dikis(yol([(x-630, 814), (x+610, 814)]), rgb('5a3820'), 50, 30, 4, .7); [b.parca(dik(x+dx-26, 836, x+dx+26, 1200, 4), rgb('6f4526'), 'iplik', 140, 14, 11, aci=1.57) for dx in (-560, 540)]
def toplar(b, vur=0.):
    for i, (c, dx, h_, r_) in enumerate(TOP):
        k = vur if i == 1 else 0; x = EV+dx; y = 790-10*k; b.parca(dik(x-r_*.86, y-h_, x+r_*.86, y, 10), kar(c, FIL, .10*k), 'kadife', 172, 30, 22, aci=1.57); b.parca(daire(x, y-h_, r_*.86, 17), kar(c, FIL, .25), 'kadife', 182, 10, 7); [b.kordon(daire(x, y-h_, r_*.86*q, 17*q), kar(c, SIYAH, .25), 4, met=0) for q in (.7, .4)]; b.kivrim([(x-r_*.3, y-h_+20), (x-r_*.36, y-10)], 14, 8); b.kordon(yol([(x-r_*.86, y-h_*.42), (x+r_*.86, y-h_*.42)]), ALTIN, 5)
KS = (EV+352, 590, 178)
def kasnak(b, t, on, kolu):
    """Kasnakta kendi resmi: diz çökmüş çocuk; üstünde bir kol eksik."""
    x, y, r = KS; b.parca(dik(x-12, y+r-10, x+12, 792, 3), rgb('7a4a26'), 'iplik', 152, 8, 7, aci=1.57); b.parca(dik(x-70, 770, x+70, 792, 5), rgb('7a4a26'), 'iplik', 156, 9, 8); b.parca(daire(x, y, r), CIG, 'keten', 160, 10, 4, dokuH=.7); b.save(); b.kirp(daire(x, y, r-10)); b.parca(egri([(x-r, y+92, 's'), (x, y+74), (x+r, y+96, 's'), (x+r, y+r, 's'), (x-r, y+r, 's')]), rgb('b98a4a'), 'kece', 166, 20, 10)
    b.save(); b.tasi(x-52, y+62); b.olc(.62); yarim(b, 'oglan', 0, 0, 1., 1, .0, uz=230, bak=(.5, -.8), kas=.6, agiz=0); b.restore()
    if kolu > 0: hx, hy = x+18, y-46; dx, dy = 420*(1-kolu), 130*(1-kolu); cig_kol(b, [(x+260+dx, y-40+dy), (x+150+dx, y+6+dy), (hx+dx, hy+dy)], 88, 62, h=196, els=1.9, a=4.1)
    b.restore(); p = skia.Path(); p.addPath(daire(x, y, r+12)); p.addPath(daire(x, y, r-10)); p.setFillType(skia.PathFillType.kEvenOdd); b.parca(p, rgb('9a6434'), 'iplik', 206, 12, 10); b.parca(dik(x-18, y-r-34, x+18, y-r-4, 4), ALTIN, 'sirma', 210, 8, 7)
    e = sm(t, T_('O03', 'adını')-.15, T_('O03', 'adını')+.3)                               # altındaki ad etiketi: boş kalır
    if e > 0: b.save(); b.tasi(x, y+r+26); b.olc(e, 1); b.parca(dik(-94, -24, 94, 24, 5), rgb('f3e7cd'), 'keten', 216, 9, 7, dokuH=.7); b.dikis(dik(-84, -15, 84, 15, 4), rgb('b9a27a'), 12, 9, 3); b.restore()
def bohca(c): c.kordon(yol([(-96, 150), (60, -40)]), KAHVE, 12, met=0, h=8); c.parca(egri([(-150, 96), (-104, 60), (-60, 110), (-64, 176), (-112, 206), (-158, 170)]), rgb('b8562e'), 'kece', 30, 34, 20); c.dikis(egri([(-146, 130), (-108, 116), (-68, 132)], False), FIL, 14, 9, 4)
def schx(t): return kd(t, (T_3()-.2, 2360), (T_('O03', 'döndü')+.05, 3370), (T_('O03', 'Kitabında')+.10, 3960), (9e9, 3960))
def schilt_(b, t):
    a, dn, ki, sh, yz, ad, su, de = z_('O03'), T_('O03', 'döndü'), T_('O03', 'Kitabında'), T_('O03', 'şehzadeyi'), T_('O03', 'yazdı'), T_('O03', 'adını'), T_('O03', "Süleyman'dı"), T_('O03', 'değildi'); x = schx(t); yu = 1-sm(t, ki-.15, ki+.15); s = 1.14; eski = x > 3370
    if not eski: boydan(b, 'schilt', x, EY_, s, 1, dict(bak=(.7, 0), kas=.4, gul=.3), faz=t*7.4, yur=yu, t=t, arka=bohca, kol2=((44, 60), (30, 20))); return
    yk = dict(bak=(lerp(lerp(.7, .75, sm(t, ki, ki+.3)), -.9, sm(t, ad+.75, su-.1))*(1-1.0*sm(t, de+.1, de+.5)), .45*sm(t, ki, ki+.4)), kas=.35+.4*sm(t, su-.4, su), cat=.3*sm(t, ad, ad+.4), goz=kirp_goz(t, dn+.9, yz+.7, de+.55)); r = 1-math.cos(0)
    # eller: önce ketenden kolu kasnağa koyar, sonra kızıla uzanır, dokunur, çeker
    el_s = kf(t, (ki, (60, 132)), (sh-.25, (120, 96)), (yz+.05, (196, 24)), (ad, (120, 100)), (9e9, (96, 112))); so = kf(t, (ad+.4, (22, 128)), (su-.10, (-250, 18)), (de-.35, (-250, 18)), (de+.35, (-60, 110)), (9e9, (-40, 116)))
    boydan(b, 'schilt2', x, EY_, s, 1, yk, faz=t*6.4, yur=yu, t=t, egil=.03, kol1=((-60 if so[0] > -120 else -130, 90), so), kol2=((70, 80), el_s))
def _bursa_g(b):
    b.parca(dik(4800, -60, 7100, 1200), rgb('8ec0cc'), 'atlas', 0, 1, 0, kal=.8, ton=(0, 40, 0, 760, rgb('f8ecc8'))); [bulut(b, x, y, s, rgb('fffaf0'), .9, 'bez', tohum=i+530, ic=rgb('d8e4e0'), en=1.5, h=6) for i, (x, y, s) in enumerate(((5140, 190, 1.2), (6420, 150, 1.5), (6820, 300, .9)))]; b.parca(egri([(4800, 640, 's'), (5200, 500), (5560, 330), (5760, 360), (6100, 520), (6500, 600), (7100, 560, 's'), (7100, 1200, 's'), (4800, 1200, 's')]), rgb('5f8a96'), 'kece', 12, 60, 30); b.parca(egri([(5430, 392), (5560, 326), (5760, 356), (5850, 410), (5760, 398), (5690, 440), (5600, 396), (5520, 436)]), FIL, 'kece', 24, 14, 9)
    P = [(4780, 820), (5400, 796), (6100, 800), (7120, 812)]; q = tepe(b, P, rgb('87a05a'), h=36, kabH=24); tarla(b, q, P, 132, rgb('98ad62'), rgb('6f9050'), 9, 190, .8, .3); yolcuk(b, [(4780, 1010), (5400, 1000), (5800, 950), (TBX, 866)], (150, 110), rgb('d8c496'), 44); [selvi(b, x, y, s, rgb('3a6a4a')) for x, y, s in ((5420, 850, 1.05), (5290, 870, .8), (6400, 850, 1.1), (6540, 872, .85), (6680, 890, 1.))]; [ot(b, x, y, 24, 5, rgb('6f8a42'), i) if False else None for i, (x, y) in enumerate(())]
TBX = 5900
def bursa_o(b, t):
    """Aynı türbe, bu kez gündüz: kapısı açık, içinden ışık geçer."""
    def ic(c): c.isik(egri([(-60, -260), (60, -260), (110, 20), (-110, 20)]), (255, 210, 130), .5, 22); sanduka(c, 0, -4, 176, 128, rgb('5f7a5a'), rgb('c8a24a'), hb=34)
    turbe(b, TBX, 866, 1.06, 0., 1., ic)
def kamo(t):
    a, dn, ki, ad, su, de = z_('O03'), T_('O03', 'döndü'), T_('O03', 'Kitabında'), T_('O03', 'adını'), T_("O03", "Süleyman'dı"), T_('O03', 'değildi')
    return kf(t, (T_3(), (960, 540, 1.)), (a+.45, (2830, 580, 1.10)), (dn, (3330, 590, 1.12)), (ki+.25, (4030, 600, 1.42)), (T_('O03', 'yazdı'), (4080, 590, 1.55)), (ad+.55, (4080, 590, 1.55)), (su, (3880, 600, 1.58)), (de+.45, (3950, 595, 1.52)), (T_4()+1.95, (TBX, 560, 1.)), (T_4()+3.4, (TBX, 590, 1.12)))
def o3(b, t):
    b.save(); cx, cy, cz = kamo(t); kamera(b, cx, cy, cz); x0, x1 = cx-960/cz, cx+960/cz
    if x0 < 2080: tera(b, t)
    if x1 > 2060 and x0 < 3420: bolge(b, 'sokak', _sokak, 2060, -60, 3420, 1200, 1.1)
    if x1 > 3360 and x0 < 4780: bolge(b, 'evo', _ev, 3360, -60, 4780, 1200, 1.4)
    if x1 > 4800: bolge(b, 'bursao', _bursa_g, 4800, -60, 7100, 1200, 1.); bursa_o(b, t)
    if x0 < 2200: b.parca(dik(1990, -200, 2110, 1300, 4), rgb('5f3a20'), 'iplik', 200, 34, 22, aci=1.57)
    if 2060 < x1 and x0 < 4900:
        _ciz_ip(b, t); (schilt_(b, t) if t > T_3()-.3 else None)
        if x1 > 3360: bolge(b, 'masao', _masa_o, EV-660, 760, EV+660, 1200, 1.5); toplar(b, math.sin(math.pi*ln(t, T_('O03', "Süleyman'dı")-.05, T_('O03', "Süleyman'dı")+.6))); kasnak(b, t, None, sm(t, T_('O03', 'şehzadeyi')-.35, T_('O03', 'yazdı')+.1)); bolge(b, 'evon', _ev_on, 3240, -400, 4880, 1200, 1.)
    b.restore()
SOKAK_L = isik_((-.44, -.68, .58), (1.16, 1.04, .86), (.34, .35, .38), (.11, .09, .06), [], (500, 260, 1700, ((255, 244, 208), (240, 214, 164), (150, 150, 130)), (0, .45, 1), .40), 1.0, ruz=.4)
EVI_L = isik_((.50, -.58, .60), (1.04, .82, .58), (.28, .25, .26), (.10, .06, .04), [], (1500, 300, 1500, ((255, 220, 150), (214, 140, 80), (80, 44, 34)), (0, .4, 1), .55), 1.04, ruz=.3)
def o3_isik(t):
    c = kamo(t)[0]; return harman(harman(harman(s_g.KEFE_ISIK, SOKAK_L, sm(c, 1500, 2500)), EVI_L, sm(c, 3250, 3750)), SOKAK_L, sm(c, 4500, 5300))
# ---- O04: türbenin içi
PN = (1640, 390, 128, 176)                                                                # pencere: merkez, yarı en, yarı boy
def _pen(d=0): x, y, w, h = PN; return egri([(x-w-d, y+h+d, 's'), (x-w-d, y-h*.35), (x-w*.62-d*.7, y-h*.84-d*.4), (x, y-h-d*1.3), (x+w*.62+d*.7, y-h*.84-d*.4), (x+w+d, y-h*.35), (x+w+d, y+h+d, 's')])
def _tb_ic(b):
    p = skia.Op(dik(-60, -60, 1980, 700), _pen(), skia.PathOp.kDifference_PathOp); b.parca(p, rgb('cbb78e'), 'keten', 0, 1, 0, dokuH=.5, kal=.8); [b.dikis(yol([(-60, y), (1980, y)]), rgb('a8916a'), 60, 34, 3, .6, faz=y*3) for y in range(60, 420, 90) if not (PN[1]-190 < y < PN[1]+190 and False)] if False else None
    c = skia.Op(dik(-60, 470, 1980, 706), _pen(30), skia.PathOp.kDifference_PathOp); b.parca(c, rgb('24606c'), 'atlas', 6, 20, 9); b.save(); b.kirp(c)
    for i in range(18):
        for j in range(2): x, y = 30+112*i+56*(j % 2), 530+110*j; b.parca(egri([(x-44, y), (x, y-44), (x+44, y), (x, y+44)]), (rgb('2f7f86'), rgb('1f4a70'))[(i+j) % 2], 'atlas', 10, 9, 7); gunes_(b, x, y, 20, rgb('e8d9a8'), KIZIL, 10, 14)
    b.restore(); b.kordon(yol([(-60, 470), (1980, 470)]), ALTIN, 9, h=5) if False else None; P0 = yol([(-60, 470), (PN[0]-PN[2]-34, 470)]); b.kordon(P0, ALTIN, 9, h=5); b.kordon(yol([(PN[0]+PN[2]+34, 470), (1980, 470)]), ALTIN, 9, h=5)
    k = egri([(-60, 210, 's'), (230, 40), (560, 210), (890, 40), (1220, 210), (1550, 40), (1880, 210), (1980, 160, 's'), (1980, -60, 's'), (-60, -60, 's')]); b.parca(k, rgb('b89f72'), 'keten', 24, 40, 18, dokuH=.4); b.kordon(egri([(-60, 210), (230, 40), (560, 210), (890, 40), (1220, 210), (1550, 40), (1880, 210), (1980, 160)], False), rgb('8c5a3a'), 12, met=0, h=6)
    q = skia.Op(_pen(30), _pen(), skia.PathOp.kDifference_PathOp); b.parca(q, rgb('e3d2a8'), 'keten', 26, 12, 10, dokuH=.4); b.kordon(_pen(16), rgb('b4543a'), 7, met=0, h=4)
    for x_ in (330, 1290): b.parca(daire(x_, 330, 74), rgb('b98a4a'), 'kece', 8, 20, 8); b.kordon(daire(x_, 330, 74), rgb('8c5a3a'), 6, met=0, h=3); gunes_(b, x_, 330, 56, rgb('e8d9a8'), KIZIL, 16, 12)
    b.parca(dik(-60, 700, 1980, 1200, 0), rgb('8f7a5a'), 'kece', 14, 50, 14); b.kordon(yol([(-60, 702), (1980, 702)]), rgb('5f4a34'), 10, met=0, h=5)
    h_ = yol([(330, 1010), (1560, 1010), (1470, 770), (420, 770)], True); b.parca(h_, rgb('8c2230'), 'kadife', 20, 14, 8); b.kordon(yol([(350, 1000), (1540, 1000), (1456, 780), (434, 780), (350, 1000)]), ALTIN, 7); [gunes_(b, 480+110*i, 984, 18, SAFRAN, LACI, 10, 26) for i in range(10)]
SND = [(930, 930, 400, 330, None, 'Murad', rgb('5f6a4e')), (500, 960, 250, 200, MUS, 'Süleyman', rgb('6a6656')), (1330, 960, 250, 200, SUL, 'Musa', rgb('6a6656')), (1690, 842, 200, 158, YAK, 'Yakub', rgb('6a6656'))]
def tb_ic(b, t):
    bas(b, 'tbic', _tb_ic, 1.5, pay=60, ) ; hp = T_('O04', 'Hepsi')
    # kandil: zincirsiz, tek ışık
    sl = 5*math.sin(t*1.1); b.kordon(yol([(930, -60), (930+sl, 300)]), ALTIN, 5, h=20); b.parca(egri([(930+sl-46, 300, 's'), (930+sl-34, 352), (930+sl, 372), (930+sl+34, 352), (930+sl+46, 300, 's')]), rgb('d8a84a'), 'atlas', 40, 14, 11); b.isik(daire(930+sl, 292, 20, 26), (255, 214, 130), .9, 8)
    for i in (3, 0, 1, 2):
        x, y, w, h_, c, ad, g = SND[i]; k = sm(t, T_('O04', ad)-.15, T_('O04', ad)+.7); q = daire(x, y+4, w*.62, w*.10); b.boya(q, (30, 20, 20), .45, 12); col = g if c is None else kar(kar(g, SIYAH, .30), c, .14+.44*k); col = kar(col, SIYAH, .22*(1-k)); sanduka(b, x, y, w, h_, col, kar(ALTIN, SIYAH, .35*(1-k)), hb=40+10*i)
    # kapıdan giren ışık
    u = sm(t, T_ac()+.2, T_('O04', 'Murad')+.2); b.isik(yol([(960-330, 1120), (960+330, 1120), (960+190, 640), (960-190, 640)], True), (255, 224, 160), .26*u, 60)
def T_ac(): return T_('O04', 'var')+.18                                                   # türbenin önü perde gibi ikiye açılır
def tb_isik(t):
    N_ = [(930, 640, 420, 760, (.34*sm(t, T_ac()+.2, T_('O04', 'Murad')+.3), .28*sm(t, T_ac()+.2, T_('O04', 'Murad')+.3), .16))]
    for i, (x, y, w, h_, c, ad, g) in enumerate(SND[1:]): k = sm(t, T_('O04', ad)-.15, T_('O04', ad)+.6); N_.append((x, y-120, 180, 330, (.50*k, .38*k, .20*k)))
    return isik_((.34, -.66, .60), (.62, .58, .60), (.20, .20, .27), (.05, .04, .05), N_, None, 1.10, ruz=.12)
def acil_(b, t, u):
    """Dış cephe, kapı ekseninden ikiye ayrılıp yanlara toplanır."""
    d = Bez(b.S, saydam=True); d.save(); o3(d, t); d.restore(); im = d.resim(); S = b.S
    for z in (-1, 1):
        b.save(); x0 = 960+z*960; k = 1-.985*u; b.tasi(x0, 0); b.olc(k, 1); b.tasi(-x0, 0); b.kirp(dik(0 if z < 0 else 960, -60, 960 if z < 0 else 1920, 1140)); koy_im(b, im); [b.kivrim([(x, -40), (x+12, 540), (x-6, 1120)], 70, 34*math.sin(math.pi*min(1, u*1.1))) for x in range(90 if z < 0 else 1050, 960 if z < 0 else 1900, 190)] if u > .03 else None; b.restore(); xk = x0-z*960*k; b.kordon(egri([(xk, -40), (xk+10*math.sin(u*5), 540), (xk, 1120)], False), ALTIN, 12*min(1, u*6), h=60)
def koy_im(b, im): b.koy(im, 0, 0, b.S)
# ---- O05: bütün işleme
KSK = (560, 3420, 214, 150)                                                               # yazı kuşağı (dünya): x0, x1, orta y, boy
KSS = satir(1130, 3340, 222, 77, 2.3)
def _kusak(b): x0, x1, y, h = KSK; p = egri([(x0-60, y-h/2, 's'), ((x0+x1)/2, y-h/2-8), (x1+60, y-h/2, 's'), (x1+20, y), (x1+60, y+h/2, 's'), ((x0+x1)/2, y+h/2-8), (x0-60, y+h/2, 's'), (x0-20, y)]); b.parca(p, CIG, 'keten', 70, 18, 10, dokuH=.7); b.dikis(dik(x0+10, y-h/2+14, x1-10, y+h/2-20, 8), rgb('b39d70'), 26, 20, 5)
def istanbul(b, u, t):
    """Denizin kıyısında küçük surlu şehir; 'aldı' sözünde yeşil sancak."""
    if u <= 0: return
    x, y, al = 1090, 1390, T_('O05', 'aldı'); b.save(); b.tasi(x, y); b.olc(1.1, 1.1*yay(u, 0, 1, .6) if u < 1 else 1.1); [b.parca(daire(dx, -h_, r), rgb('8f9aa8'), 'kadife', 40, 20, 13) for dx, h_, r in ((-60, 150, 34), (30, 176, 50), (110, 146, 30))]; b.parca(dik(-150, -140, 170, 0, 3), rgb('e0cda4'), 'keten', 46, 12, 9, dokuH=.4); [b.parca(p, rgb('e0cda4'), 'keten', 50, 6, 5, dokuH=.4) for p in s_a._dis(b, -160, 180, -140, 24, 20)]; b.dikis(yol([(-150, -80), (170, -80)]), rgb('b4543a'), 14, 9, 7); [b.parca(dik(dx-24, -190, dx+24, 4, 3), rgb('d2bd96'), 'keten', 56, 10, 8, dokuH=.4) for dx in (-150, 170)]; b.parca(egri([(-26, 4, 's'), (-26, -56), (10, -84), (46, -56), (46, 4, 's')]), rgb('3a2430'), 'bez', 58, 7, -5)
    f = sm(t, al-.1, al+.4)
    if f > 0: b.kordon(yol([(170, -190), (170, -190-120*f)]), KAHVE, 8, met=0, h=6); w_ = 10*math.sin(t*4); b.parca(egri([(174, -190-118*f, 's'), (230, -190-112*f+w_), (290*1, -190-104*f, 's'), (280, -190-64*f), (292, -190-44*f+w_, 's'), (230, -190-58*f-w_*.5), (174, -190-54*f, 's')]), MEH, 'atlas', 74, 12, 8)
    b.restore()
def k_kam(t):
    """Kapanış: bütün pano, sonra kuşağın boş kalan yerine yaklaşır."""
    v = sm(t, T_6(), T_('O06', 'söyle')+.9); w = sm(t, z_('O06')+4.4, SON['t']-1.4); g = v*(1-.80*w); z = math.exp(lerp(math.log(.5), math.log(1.58), g)); f = (1/z-1/1.58)/(2-1/1.58); return (lerp(905, 1920, f), lerp(452, 1080, f), z)            # iğne uzatılır, bekler; sonra bütün işleme yeniden açılır
KAB = [(470, 1800, 430, 330), (2790, 1740, 230, 200), (2160, 560, 190, 190)]
ERK = ((1950, 1150, .62), (2360, 1130, .52), (1240, 1180, .50), (2620, 1420, .72), (2010, 1560, .86), (1480, 1650, .80), (3560, 1560, .74), (3420, 1240, .42))
PK = [None]                                                                                # n_ogece: kamera; son karede Mehmed o resme bakar
def pano_o(t, S):
    k = PK[0] or (k_kam(t) if t > T_6()-.1 else TUM_KAM); A, _ = zemin(S, k, t, turuncu=1., erg=1.); U = Bez(S, saydam=True); U.save(); kur(U, k); ulke.tahtta(U, t, 'mehmed', ifade=dict(bak=(.35*math.sin(t*.7), .05) if len(PK) < 2 else PK[1], gul=0, kas=.15, goz=kirp_goz(t, 652.2, 655.6, 658.4))); ulke.canli(U, t, k); istanbul(U, ln(t, T_('O05', "İstanbul'u")-.35, T_('O05', "İstanbul'u")+.45), t); d = T_('O05', 'Dördünü'); p = sm(t, d-.02, d+.34)*(1-sm(t, d+.55, d+1.5)); y0 = z_('O05')-.35
    g = sm(t, y0, y0+.9)
    if g > 0:
        b_ = U; x0 = lerp(3480, 480, g); U.save(); U.kirp(dik(x0, 60, 3600, 400)); bolge(U, 'kusako', _kusak, 440, 90, 3540, 340, .8); a, z_n = y0+.55, d+.10; N_ = sum(len(P) for P in KSS); u = ln(t, a, z_n)*N_; uc = (KSS[0][0][0], KSS[0][0][1])
        for P in KSS:
            if u <= 0: break
            n = min(len(P), u); u -= len(P); Q = ornek(P, 60)[:max(2, int(60*n/len(P)))]; U.ip(yol(Q), LACI, 15, 1., 6., .5); uc = tuple(Q[-1])
        U.restore(); (U.parca(dik(x0-26, 118, x0+26, 312, 20), CIG, 'keten', 110, 26, 20) if g < 1 else None)
        igne_o(U, t, uc) if len(PK) < 2 else None
    U.restore(); A = ustune(A, U)
    if p > .003:                                                                          # dört renk altından bir kez kabarır
        h, w = A[0].shape[:2]; X, Y = np.meshgrid((np.arange(w, dtype=np.float32)/S-W/2)/k[2]+k[0], (np.arange(h, dtype=np.float32)/S-H/2)/k[2]+k[1]); m = np.zeros_like(X); mi = np.zeros_like(X)
        for cx, cy, rx, ry in KAB+[(x-10, y-200*s*1.1, 150*s*1.5, 150*s*1.4) for x, y, s in ERK]: q = np.clip(1-((X-cx)/rx)**2-((Y-cy)/ry)**2, 0, 1); v_ = q*q*(3-2*q)*min(1., rx/200.); m = np.maximum(m, v_); mi = np.maximum(mi, v_*(2.6 if (cx, cy) == KAB[0][:2] else 1.))
        A = yuk_ekle(A, 74*p*m, None, .16) if False else kabar_(A, 74*p*m, mi*p)
    return A
def kabar_(A, dh, m): A = yuk_ekle(A, dh); A = list(A); C = A[0].astype(np.float32); C[..., :3] *= (1+.22*m)[..., None]; A[0] = np.clip(C, 0, 255).astype(np.uint8); return A
def igne_o(U, t, uc):
    """Kuşağı işleyen iğne; 'Dördünü'den sonra kalkar, durur, sonra gözü bize döner."""
    d = T_('O05', 'Dördünü'); q = sm(t, d+.15, d+1.0); v = sm(t, T_6()+.25, T_('O06', 'söyle')+.75); x, y = uc; dik_ = 20*math.sin(t*19)*(t < d+.10); X, Y = lerp(x, 850, q), lerp(y, 236, q)-90*math.sin(math.pi*q); X, Y = lerp(X, 1060, v), lerp(Y, 690, v); bk_ = sm(t, z_('O06')+1.4, z_('O06')+3.); X += 7*bk_*math.sin(t*1.3); Y += 9*bk_*math.sin(t*1.9+.6); L = lerp(560, 520, v); a = lerp(.62, -.42, v)+.04*math.sin(t*19)*(t < d); al_ = 1.
    if v > 0:                                                                              # kol, iğneyi ucundan tutup uzatır
        hx, hy = X+34, Y-20; e_ = 3.3*(1-sm(t, T_6()+.25, T_6()+1.3))+2.6*sm(t, z_('O06')+3.9, z_('O06')+6.4); e_ < 3.55 and cig_kol(U, [(hx+2300+900*e_, hy+1700+500*e_), (hx+900+900*e_, hy+560+500*e_), (hx+52+900*e_, hy+30+500*e_)], 260, 150, h=150, els=3.7, a=3.5)
    igne(U, X, Y+dik_, L, math.pi+a, 19, (240, 234, 218), h=170); g = (X+math.sin(a)*(L-22), Y+dik_-math.cos(a)*(L-22)); bk = sm(t, z_('O06')+1.4, z_('O06')+3.); w = (9+17*bk)*math.sin(t*1.7); U.ip(egri([g, (g[0]+70, g[1]+110+w), (g[0]+10+w, g[1]+250), (g[0]+100, g[1]+380-w), (g[0]+60, g[1]+560)], False), lerp3(LACI, KIZIL, v), 13, 1., 7., .5)
def lerp3(a, b, u): return kar(a, b, u)
def tb_pano(t, S):
    """Türbenin penceresinden bütün işlemeye: pencere büyür, arkasında resim durur."""
    v = sm(t, T_5(), T_5()+1.75); z = math.exp(math.log(8.4)*v); cx, cy = lerp(960, PN[0], min(1, 1.12*(1-1/z)/(1-1/8.4)) if v < 1 else 1), lerp(540, PN[1]+8, min(1, 1.12*(1-1/z)/(1-1/8.4)) if v < 1 else 1); zx, zy = 960+(PN[0]-cx)*z, 540+(PN[1]-cy)*z; h = ((1.25*2*PN[3]*z)**-14+1080.**-14)**(-1/14.); f = ln(h, 700, 1080); R = pano_o(t, S); B = Bez(S); B.parca(tum(), rgb('d8702e'), 'atlas', 0, 1, 0); hw = h*16/9; A = koy_resim(B.dizi(), R, S, lerp(zx, 960, f)-hw/2-2*f, lerp(zy, 540, f)-h/2-2*f, hw+4*f, h+4*f, 0., kal=1, golge=0.); U = Bez(S, saydam=True); U.save(); U.tasi(960, 540); U.olc(z); U.tasi(-cx, -cy); tb_ic(U, t); U.restore(); return ustune(A, U), harman(tb_isik(t), TUM_L, sm(v, .35, 1.)), None
def sahne(t, S):
    if t < T_1():
        b = Bez(S); gecit(b, t); return b, harman(s_n.n3_isik(t), KAN_L, sm(t, T0()+.4, T_1())), None
    if t < T_2(): b = Bez(S); kanun(b, t); return b, KAN_L, None
    if t < T_3():
        b = Bez(S); u = ln(t, T_2(), T_2()+.95)
        if u < 1: tera(b, t); y = 1250*u*u; b.save(); b.tasi(0, y); b.tasi(960, 0); b.don(.05*u); b.tasi(-960, 0); (b.boya(dik(-80, -90, 2000, 40), (20, 10, 10), .5, 40) if u > 0 else None); kanun(b, t); b.restore(); return b, harman(KAN_L, s_g.KEFE_ISIK, sm(u)), None
        tera(b, t); _ciz_ip(b, t); return b, s_g.KEFE_ISIK, None
    if t < T_ac(): b = Bez(S); o3(b, t); return b, o3_isik(t), None
    if t < T_5():
        u = sm(t, T_ac(), T_ac()+1.25); hp = T_('O04', 'Hepsi'); b = Bez(S); b.save(); z = kf(t, (T_ac(), 1.10), (T_('O04', 'Murad')+.6, 1.14), (hp-.4, 1.10), (hp+1.0, 1.0), (9e9, 1.0)); cx = kf(t, (T_('O04', 'Murad')+.4, 930), (T_('O04', 'Süleyman'), 880), (T_('O04', 'Musa')+.3, 960), (T_('O04', 'Yakub'), 1020), (hp+1.0, 960), (9e9, 960)); kamera(b, cx, 560 if z > 1.06 else 540, z) if False else (b.tasi(960, 540), b.olc(z), b.tasi(-sinir1(cx, z), -540)); R = _pencere_gok(b); tb_ic(b, t); b.restore(); acil_(b, t, u) if u < 1 else None; return b, harman(o3_isik(t), tb_isik(t), sm(u)), None
    if t < T_5()+1.75: return tb_pano(t, S)
    A = pano_o(t, S); so = sm(t, SON['t']-2.6, SON['t']-.35); L = dict(TUM_L); 
    if so > 0: L = harman(L, isik_((-.42, -.72, .56), (0., 0., 0.), (0., 0., 0.), (0., 0., 0.), [], None, 1.0, ruz=.1), so)
    return A, L, None
def sinir1(cx, z): return max(960/z, min(1920-960/z, cx))
def _pencere_gok(b): b.parca(_pen(6), rgb('e8863a'), 'atlas', 0, 1, 0, ton=(0, PN[1]-170, 0, PN[1]+170, rgb('ffd08a')))
kare = kareci(sahne)
def olay():
    O = [(T0()+.1, 'kapi_gecis', .7, 1.6), (T_('O01', 'Tahta')-.15, 'igne_dizi', .5, T_('O01', 'öldürebilir')+.75-T_('O01', 'Tahta')), (T_('O01', 'Uygundur')-.02, 'muhur', 1., .6), (T_2(), 'bez_duser', .7, .9), (T_2()+.6, 'zincir', .5, .6), (T_3(), 'yuruyus', .4, 3.4), (T_('O03', 'şehzadeyi')-.2, 'kumas_kes', .5, .8), (T_ac(), 'perde_ac', .8, 1.2), (T_5(), 'yel', .6, 1.7), (z_('O05')+.2, 'igne_dizi', .5, T_('O05', 'Dördünü')-z_('O05')-.1), (T_('O05', "İstanbul'u")-.35, 'bez_kabar', .5, .6), (T_('O05', 'Dördünü'), 'dort_kabar', 1., 1.4), (T_('O05', 'Dördünü')+.1, 'sus', 1., 9.)]; return O
__all__ = [n for n in globals() if not n.startswith('__')]
