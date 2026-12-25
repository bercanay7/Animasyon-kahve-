"""E: anneler. F: ne oldu?"""
from ortak import *; from ortak import _yol; from s_c import yere, _penc; from s_d import R9, R9B, SAC9, KOC
T1, T2, T3 = B['E'], Z['E02'][0]-.55, Z['E03'][0]-.45
def _izduser(v, t, f, r, s): 
    """kurşunsuz, tek renk koşan çocuk (zemindeki ışık lekesi)"""
    b = -abs(math.sin(f))*14
    with v.yer(0, b, s):
        for i in (0, 1): a = math.sin(f+i*math.pi)*.7; v.cam(uzuv([(0, -118), (50*math.sin(a), -62), (90*math.sin(a)-14*max(0, math.cos(f+i*math.pi)), -6)], [34, 28, 20], 6), r[1], 3, 1); v.cam(uzuv([(0, -214), (44*math.sin(-a)+8, -172), (70*math.sin(-a)+26, -140)], [28, 24, 18], 5), r[0], 3, 2)
        v.cam(egri([(-34, -234), (34, -234), (44, -108), (-46, -106)], True, .4), r[0], 3, 3); v.cam(elips(8, -286, 46, 50), r[2], 3, 4)
def _sirt(x): return 1010-560*ss(ara_(x, 800, 1560))+150*ss(ara_(x, 1560, 2150))
def E1(t):
    """zemine düşen ışık: çocuklar kapıdan çıkar, sırta tırmanır, sırtın ardında tek tek kaybolur"""
    v = Vit(); u = t-T1; tp = .30+.70*yumusak(t, sz('E01', 'tepeye')-.7, sz('E01', 'tepeye')+.2); kp = yumusak(t, sz('E01', 'doğu')-.5, sz('E01', 'doğu')+.1); K = []; hx = 1560
    for i in range(27):
        r = R_(i*3+2); a = u-.1-i*.115
        if a < 0: continue
        x = -60+a*(300+r.uniform(-20, 40)); y = 930+r.uniform(-40, 90); s = .92
        if i < 9: x += 330+i*92; y = KOC[i][1]+40
        q = ara_(x, 760, 1080); y = y*(1-ss(q))+(_sirt(x)+6)*ss(q) if x > 760 else y; s *= 1-.42*ara_(x, 900, hx); 
        if x > hx+260: continue
        if x > hx: y += (x-hx)*1.5
        K.append((x, y, s, i, min(1, a*3)))
    def ciz(L):
        for x, y, s, i, al in L:
            with v.yer(x, y):
                with v.kat(al): _izduser(v, t, t*8+i, (R9[i % 9], R9B[i % 9], SAC9[i % 9]), s)
    kr = lambda c, k: karis('000000', c, k)
    if kp > 0: v.cam(kutu(372, 470, 74, 470), kr(KEHRI, kp), 5, 30); v.cam(kutu(352, 430, 114, 50), kr(SARI, kp), 5, 31); v.cam(cok([(352, 430), (409, 330), (466, 430)]), kr(YAKUT, kp), 5, 32)
    ciz([q for q in K if q[0] > hx-30])
    for i in range(4):
        P_ = [(x, _sirt(x)+i*88+(0 if i == 0 else 26*math.sin(x*.006+i*2))) for x in range(720+i*70, 2060, 60)]; v.cam(cok(P_+[(2060, 1120), (720+i*70, 1120)]), kr((ton(ZUMRUT, .8), YOSUN, ZUMRUT, ton(YOSUN, 1.15))[i], tp), 5, 6+i, oyna=.1)
    ciz([q for q in K if q[0] <= hx-30])
    if kp > 0:                                                        # öndeki kule ve kemer: çocuklar altından geçer
        v.cam(cok([(446, 470), (640, 470), (640, 540), (620, 580), (590, 560), (543, 540), (496, 560), (466, 580), (446, 540)]), kr(SARI, kp), 5, 33); v.cam(kutu(640, 470, 74, 500), kr(KEHRI, kp), 5, 34); v.cam(kutu(620, 430, 114, 50), kr(SARI, kp), 5, 35); v.cam(cok([(620, 430), (677, 330), (734, 430)]), kr(YAKUT, kp), 5, 36)
    with v.yer(KX, KY, .92): kiz(v, kur=5)
    return dict(im=yere(v, t, yum=2.4, guc=2.1, ort=.05))
SEH = ((KEHRI, 'A8501E'), (MOR, VISNE), (ZUMRUT, TURKU), (YAKUT, VISNE), (KOBALT, GECE), ('5A6672', '39434E'), ('4A4F55', '2C3036'))
@bellek
def _sehir(i):
    v = Vit(620, 1080); v.kur = 8; c, d = SEH[min(i, 6)]; v.cam(kutu(-10, -10, 640, 1100), '14130F', 0, 1, oyna=0); q = kemer(34, 1040, 552, 960)
    with v.icinde(q):
        mozaik(v, (20, 60, 600, 1050), 30, [c, ton(c, 1.15), ton(c, .85)], 70+i, 7, oyna=.12); bezekli(v, q, .42); r = R_(i+5); x = 10
        while x < 600:
            w, h = r.uniform(70, 130), r.uniform(150, 420); tip = (i+int(x)) % 3; b = karis(d, SUT, .18+.2*r.random())
            for k in range(3): v.cam(kutu(x, 800-h*(k+1)/3, w, h/3), ton(b, 1-.1*k), 7, k)
            if tip == 0: v.cam(cok([(x-8, 800-h), (x+w/2, 800-h-w*1.2), (x+w+8, 800-h)]), d, 8, 4)
            elif tip == 1: v.cam(egri([(x-6, 800-h), (x+w*.1, 800-h-w*.6), (x+w/2, 800-h-w), (x+w*.9, 800-h-w*.6), (x+w+6, 800-h)], True, .5), d, 8, 5)
            else: [v.cam(kutu(x+k*w/3, 800-h-26, w/5, 28), d, 6, 6+k) for k in range(3)]
            v.cam(kemer(x+w*.3, 800-h*.45, w*.4, h*.3), karis(SARI, c, .25), 6, 9); x += w+6
        tas(v, 800, 1050, 4, [ton(d, .8), ton(c, .6), ton(d, 1.1)], i, 620)
    inci(v, kemer(16, 1060, 588, 1000), 6.5); return v.levha()
def E2(t):
    v = Vit(); v.cam(kutu(-10, -10, 1940, 1100), '14130F', 0, 1, oyna=0); u = t-T2; dr = Z['E02'][1]+.55-T2; q = min(u, dr); X = 2480*q/dr*(1 if q < dr*.75 else 1); hz = 1.; f = ara_(u, dr-.9, dr); X = 620*4*((1-(1-min(1, u/dr))**1.55)); hz = max(0., 1-u/dr)**.55 if u < dr else 0.
    for i in range(-1, 8):
        x = i*620-X+30-8*max(0, u-dr)
        if -620 < x < 1920: v.koy(_sehir(max(0, i)), x, 0)
    x4 = 4*620-X+30-8*max(0, u-dr)
    if x4 < 700:
        with v.yer(x4+166, KY-20, .92): kiz(v)
    f = u*11 if hz > .05 else dr*11; v.kur = 10
    with v.yer(kar(520, 1010, yumusak(u, 0, dr)), 1010, .88): yetiskin(v, t, KEHRI, VISNE, '5A3418', 'ortu', 'D8C49A', kas=.9*1, agiz='sas' if hz > .3 else 'kapali', goz=(.8, -.1) if hz > .15 else (.75*math.cos(u*2.2), 0), kol=(-.9*math.sin(f)*hz-.1, 1.15*hz+.25+.5*math.sin(f)*hz), yuru=f if hz > .05 else 0, hiz_=1.2*hz, egil=.13*hz, tohum=71)
    X_, Y_ = izgara(); kr = .95-.50*yumusak(u, 0, dr); sol = 1-.35*np.exp(-((X_)/520)**2)*(1-yumusak(u, dr-.5, dr+.4)); n = int(2480/dr/30*hz*.35*OLC)|1
    return dict(v=v, kenar_=False, sus=(kr*sol).astype(f32), odak=[(1010, 560, 380, .55)], E=1.25)
def E3(t):
    """son harften çıkan çizginin ucu açık kalır"""
    v = Vit(); u = t-T3; v.cam(kutu(-20, -20, 1960, 1130), PARS_, 0, 2, oyna=.05, doku=PARDOKU); mozaik_x = 980; kay = 10*u; v.kur = 8
    yazi(v, 'nihil penitus', 420-kay, 420, 128, R('24140C'), 'fr', orta=False); w = _yol('invenerunt', 128, 'fr')[1]; yazi(v, 'invenerunt', 420-kay, 610, 128, R('24140C'), 'fr', orta=False)
    k = ara_(t, Z['E03'][0]+.1, Z['E03'][1]+.6)**.8; x0 = 420-kay+w; n = 90; r = R_(3)
    for i in range(int(n*k)):                                         # çizgi incelir, kurur, kesilir
        a_ = i/n; x1 = x0-4+a_*980; y1 = 592+12*math.sin(a_*9)+7*math.sin(a_*23); g = (1-a_)**.8
        if r.random() < .15+a_*.75 and a_ > .3: continue
        x2 = x1+980/n+2; y2 = 592+12*math.sin((a_+1/n)*9)+7*math.sin((a_+1/n)*23); v.C.drawLine(x1, y1, x2, y2, skia.Paint(AntiAlias=True, StrokeWidth=2+13*g, StrokeCap=skia.Paint.kRound_Cap, Color=R('24140C', int(80+175*g))))
    with v.yer(KX+4, KY-8, .92): m = kutu(-130, -340, 268, 420); v.cam(m, KOBALT, 10, 6); bezekli(v, m, .4); inci(v, kutu(-116, -326, 240, 392), 6); kiz(v)
    return dict(v=v, kay=kay, odak=[(1200, 560, 500, .3)], E=.95-.12*yumusak(t, Z['E03'][1], Z['E03'][1]+1.4))
PARS_ = 'E9D9B2'
# ---- F
F1T, F2T, F3T, F4T = B['F'], Z['F02'][0]-.45, Z['F03'][0]-.5, Z['F04'][0]-.45
@bellek
def _duvar(tohum=7):
    v = Vit(2300, 1120); v.kur = 9; halkali(v, 2300, 1120, [KOBALT, MOR, GECE, ton(KOBALT, .8), VISNE, ton(MOR, .8)], tohum, 9, mx=1080, my=560, adim=(105, 160), dilim=170, oyna=.15); return v.levha()
def _bosluk(v, x, y, s, renk='FFFFFF'):
    with v.yer(x, y, s): v.cam(COCUK_YOL, renk, 13/s, 1, oyna=0 if renk == 'FFFFFF' else .12)
def _tutan(v, x, y, a, renk, kol, tohum=1, s=1.):
    """kenardan uzanan el ve kol; (x,y) parmak ucu, a kolun geldiği yön"""
    with v.yer(x, y, s, a): v.cam(uzuv([(820, 40), (420, 20), (170, 0)], [210, 170, 112], 8), kol, 11, tohum); v.cam(uzuv([(200, 2), (150, 0)], [128, 116], 3), AK, 9, tohum+1); v.cam(egri([(166, 46), (80, 50), (30, 30), (14, 0), (40, -34), (96, -52), (166, -46)], True), TEN, 11, tohum+2, oyna=.05); [v.cam(uzuv([(96, yy), (40, yy-3), (2, yy-2)], [30, 28, 20], 6), TEN, 9, tohum+3+j, oyna=.05) for j, yy in enumerate((-30, -2, 26))]
def _parca(v, x, y, r, renk, tohum, s=1.):
    g = R_(tohum); n = g.choice((4, 5, 6)); 
    with v.yer(x, y, s, r): q = cok([((130+g.uniform(-34, 40))*math.cos(i*2*math.pi/n), (150+g.uniform(-34, 40))*math.sin(i*2*math.pi/n)) for i in range(n)]); v.cam(q, renk, 12, tohum); bezekli(v, q, .5)
def F1(t):
    """her yandan bir neden gelir, boşluğa çarpar; hiçbiri uymaz, seker düşer"""
    v = Vit(); u = t-F1T; kay = 12*u; v.koy(_duvar(), -kay-60, -20); v.kur = 10; _bosluk(v, 960, 900, 1.75); vu = 0.
    dn = [(.82, 2.9, YAKUT, 4, 1.), (.98, .9, TURKU, 9, .62), (1.52, .35, SARI, 5, 1.), (1.66, 3.6, MOR, 12, .6), (2.22, -.5, ZUMRUT, 6, 1.05), (2.34, 2.3, KEHRI, 14, .66), (2.87, 2.5, GOK, 8, 1.), (3.0, -.9, VISNE, 17, .64)]
    for h, yon, r, th, s_ in dn:
        q = u-h; ux, uy = math.cos(yon), math.sin(yon); hx, hy = 960+ux*(225 if s_ > .9 else 190), 600+uy*(250 if s_ > .9 else 215)
        if -.55 < q <= 0: g = 1+q/.55; g = g*g; x, y, d_ = hx+ux*1250*(1-g), hy+uy*950*(1-g), (1-g)*5*(1 if th % 2 else -1)
        elif 0 < q < 1.6: x, y, d_ = hx+ux*420*q, hy+uy*260*q-260*q+1350*q*q, q*4.2*(-1 if th % 2 else 1)
        else: continue
        if q > 0: vu = max(vu, math.exp(-q*7)*s_)
        if y < 1300: _parca(v, x, y, d_, r, th, s_)
    v.kur = 9
    with v.yer(KX, KY, .92): kiz(v)
    return dict(v=v, kay=kay, odak=[(960, 560, 330, .8+.7*vu), sagdan(t)], E=1.05)
def F2(t):
    """iki neden daha: ikisi de yanlış yılda durur, boşluğa varamaz"""
    v = Vit(); u = t-F2T; kay = 6*u; v.koy(_duvar(), -kay-90, -20); v.kur = 10; iv, ih = sz('F02', 'Vebadan'), sz('F02', 'Haçlı'); it = sz('F02', 'İkisinin'); d = yumusak(t, it-.2, it+.5); yb = 610
    _bosluk(v, 960, yb, 1.32); q = egri([(-40, 652), (960, 640), (1960, 652), (1960, 800), (960, 788), (-40, 800)], True, .3); v.cam(q, PARS_, 11, 3, oyna=.04, doku=PARDOKU)
    for i in range(27): x = 120+i*66; v.cz(egri([(x, 652), (x, 668 if i % 5 else 682)]), 4, .8, .8)
    yaz = lambda s_, x, y, b, al=1., r='24140C': yazi(v, s_, x, y, b, R(r), al=al); yaz('1284', 960, 768, 104)
    def gel(a, x0, x1, renk, ad, yil, yon):
        k = yumusak(t, a-.15, a+.7); q_ = max(0, t-a-.7); x = kar(x0, x1, k)-yon*30*math.sin(q_*8)*math.exp(-q_*1.8)+yon*70*d
        if k <= 0: return x
        with v.yer(x, yb, 1.32, yon*.07*d): v.cam(COCUK_YOL, renk, 10, 4 if yon > 0 else 5, oyna=.2); bezekli(v, COCUK_YOL, .5, al=.8)
        yaz(yil, x, 768, 104, k); yazi(v, ad, x, 872, 62, R('FFF1C8'), al=k); return x
    xv = gel(iv, 2150, 1490, '66727F', 'VEBA', '1347', 1); xh = gel(ih, -260, 548, 'B0482A', 'HAÇLI SEFERİ', '1212', -1)
    if d > 0: yazi(v, '72 YIL ÖNCE', (xh+960)/2-6, 560, 52, R('FFD98A'), al=d); yazi(v, '63 YIL SONRA', (xv+960)/2+6, 560, 52, R('FFD98A'), al=d)
    v.kur = 9
    with v.yer(KX, KY-0, .92): kiz(v)
    return dict(v=v, kay=kay, odak=[(960, 420, 280, .8), (xv, 420, 220, .25)], E=1.05)
def F3(t):
    """kavalcının yanında doğunun haritası açılır; gençler yola koyulur"""
    v = Vit(); u = t-F3T; kay = 8*(u-4); v.koy(gokyuzu(71, 2300, 1120, GECE, 1, 70, (GECE, KOBALT, ton(KOBALT, .8))), -kay*.4-100, -10); v.koy(yer_(6, 2300, 850, 1090), -kay-100, 0); v.kur = 10; ac = ss(ara_(t, sz('F03', 'doğuda')-1.0, sz('F03', 'doğuda')+.5)); xl, xr = 350-kay, 350-kay+1010*max(.03, ac); yt, yb = 150, 800
    ic = egri([(xl, yt+10), ((xl+xr)/2, yt-6), (xr, yt+10), (xr, yb-10), ((xl+xr)/2, yb+8), (xl, yb-10)], True, .2); v.cam(ic, 'C9A86A', 12, 3, doku=PARDOKU)
    with v.icinde(ic):
        for i in range(24):
            a, b = i % 6, i//6; x0, y0 = xl-20+a*186+(b % 2)*70-70, yt+20+b*172; v.cam(egri([(x0, y0+12), (x0+94, y0-14), (x0+184, y0+8), (x0+178, y0+158), (x0+88, y0+176), (x0-8, y0+158)], True, .35), (YOSUN, KEHRI, ZUMRUT, SARI, TURKU, 'C98A2C')[(i*5) % 6], 8, 10+i, oyna=.12)
            for k in range(4): v.cz(egri([(x0+14, y0+30+k*32), (x0+90, y0+12+k*32), (x0+172, y0+30+k*32)]), 4, a=110)
        yol = [(xl-80, 770), (xl+150, 700), (xl+330, 720), (xl+520, 590), (xl+470, 450), (xl+680, 360), (xl+860, 330)]; v.C.drawPath(egri(yol), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=50, Color=R('050506'))); v.C.drawPath(egri(yol), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=34, Color=R('F3E6C2'))); v.kur = 6
        for i, (dx, dy, w) in enumerate(((190, 560, 96), (330, 400, 84), (720, 660, 118), (900, 520, 96), (560, 300, 80), (860, 260, 84), (110, 330, 74))): k = esnek(ara_(t, sz('F03', 'köylere')-.6+i*.13, sz('F03', 'köylere')-.1+i*.13)); ev(v, xl+dx-w/2, dy+w*.4, w*max(.02, k), w*.8*max(.02, k), *EVLER[(i*3+1) % 8], tohum=30+i) if k > .02 else None
    bu = yumusak(t, sz('F03', 'gençleriydi')-1.2, sz('F03', 'gençleriydi')+.2); P_ = [(-160, 940), (xl+20, 900), (xl+190, 730), (xl+350, 735), (xl+520, 610), (xl+480, 470), (xl+680, 380), (xl+850, 350)]
    for i in range(9):                                                 # soldan gelip haritanın yoluna girerler
        a = t-(Z['F03'][0]+.7)-i*.62
        if a < 0: continue
        q = min(.97, a*.118); p = ara(P_, q); s = .80*(1-.60*ss(max(0, q-.12)/.85))*(1+.22*bu); v.kur = 7.5; c = COC[(i*3) % 10]
        with v.yer(p[0], p[1]+14, s):
            if bu < 1:
                with v.kat(1-bu): kosan(v, t, *c[:3], tohum=i, etek=c[3], hiz=7)
            if bu > 0:
                with v.kat(bu):
                    with v.yer(0, 0, .60): yetiskin(v, t, c[0], ton(c[0], .8), c[2], 'cicek' if c[3] else 'yok', kol=(.5*math.sin(t*7+i), -.5*math.sin(t*7+i)), yuru=t*7+i, tohum=61+i)
    for x, sg in ((xl, -1), (xr, 1)):                                    # rulonun iki ucu
        v.cam(kutu(x-26, yt-34, 52, yb-yt+68), KAHVE, 11, 40+sg); [v.cam(elips(x, y, 34, 26), KEHRI, 9, 42) for y in (yt-44, yb+44)]
    v.kur = 10
    with v.yer(1640-kay, 1000, .84): kavalci(v, t, goz=(-.5, .2), ac=.3)
    v.kur = 9
    with v.yer(KX, KY-10, .92): kiz(v)
    return dict(v=v, kay=kay, odak=[(xl+500, 480, 520, .4*ac), sagdan(t)], E=1.1)
def F4(t):
    """yollar uçtan geriye kararır, gök boş kalır"""
    v = Vit(); u = t-F4T; kay = 14*(u-2.5); v.koy(gokyuzu(73, 2500, 700, GOK, 1, 60, (GOK, ACIK, ton(GOK, .9), 'B9D6EC')), -kay*.4-60, 0); v.kur = 9; son = yumusak(t, sz('F04', 'neden')-.3, Z['F04'][1]+.9)
    for i in range(30):
        a, b = (i % 10)/10, i//10; x0 = -260+a*2500+(b % 2)*120-kay; y0 = 600+b*170; dk = yumusak(son*1.35, .95-(x0+260)/2500, 1.25-(x0+260)/2500); c = (YOSUN, SARI, ZUMRUT, 'C98A2C', ton(YOSUN, 1.25), KEHRI)[(i*5) % 6]; v.cam(egri([(x0, y0+14), (x0+130, y0-18), (x0+260, y0+10), (x0+252, y0+190), (x0+120, y0+206), (x0-8, y0+186)], True, .35), karis(c, '10131C', dk*.9), 9, 10+i)
    yol = [(-120-kay, 1010), (300-kay, 900), (720-kay, 930), (1080-kay, 790), (1440-kay, 760), (1720-kay, 660), (2060-kay, 610)]; m = skia.PathMeasure(egri(yol), False); L = m.getLength(); p_ = skia.Path(); m.getSegment(0, L, p_, True)
    v.C.drawPath(p_, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=58, Color=R('050506'))); q = skia.Path(); m.getSegment(0, L*(1-son*.93), q, True); v.C.drawPath(q, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=40, Color=R('F3E6C2')))
    v.kur = 6
    for i, (x, y, w) in enumerate(((560, 870, 130), (980, 740, 116), (1330, 860, 124), (1660, 610, 96), (1840, 760, 110))): dk = yumusak(son*1.35, .95-x/2100, 1.2-x/2100); dv, dm = EVLER[(i*3+1) % 8]; ev(v, x-kay, y, w, w*.9, tuple(karis(h, '10131C', dk*.85) for h in dv), karis(dm, '10131C', dk*.85), 30+i, pen=karis(SARI, '0A0C12', dk))
    v.kur = 9
    with v.yer(KX-kay*.0, KY-30, .92): kiz(v)
    return dict(v=v, kay=kay, odak=[(1500, 260, 520, .35*(1-son))], E=1.1-.35*son)
