"""E: anneler. F: ne oldu?"""
from ortak import *; from ortak import _yol; from s_c import yere, _penc; from s_d import R9, R9B, SAC9, KOC
T1, T2, T3 = B['E'], Z['E02'][0]-.55, Z['E03'][0]-.45
def _izduser(v, t, f, r, s): 
    """kurşunsuz, tek renk koşan çocuk (zemindeki ışık lekesi)"""
    b = -abs(math.sin(f))*14
    with v.yer(0, b, s):
        for i in (0, 1): a = math.sin(f+i*math.pi)*.7; v.cam(uzuv([(0, -118), (50*math.sin(a), -62), (90*math.sin(a)-14*max(0, math.cos(f+i*math.pi)), -6)], [34, 28, 20], 6), r[1], 3, 1); v.cam(uzuv([(0, -214), (44*math.sin(-a)+8, -172), (70*math.sin(-a)+26, -140)], [28, 24, 18], 5), r[0], 3, 2)
        v.cam(egri([(-34, -234), (34, -234), (44, -108), (-46, -106)], True, .4), r[0], 3, 3); v.cam(elips(8, -286, 46, 50), r[2], 3, 4)
def E1(t):
    v = Vit(); u = t-T1; hx, hy = 1480, 560; tp = yumusak(t, sz('E01', 'tepeye')-.7, sz('E01', 'tepeye')+.2)
    if tp > 0:
        v.cam(egri([(960, 1010), (1130, 800), (1290, 520), (hx, 400), (1680, 500), (1860, 800), (2010, 1010), (1500, 1040)], True, .5), karis('000000', ton(ZUMRUT, .8), tp), 4, 5)
        for i in range(5): v.cam(egri([(1040+i*170, 1000), (1100+i*150, 820-(i % 2)*60), (1220+i*140, 830), (1240+i*150, 990)], True, .4), karis('000000', (YOSUN, ZUMRUT)[i % 2], tp*.8), 4, 6+i)
    for i in range(27):
        r = R_(i*3+2); a = u-.1-i*.115; 
        if a < 0: continue
        x = -60+a*(300+r.uniform(-20, 40)); y = 900+r.uniform(-60, 120); s = .92
        if i < 9: x += 330+i*92; y = KOC[i][1]+40
        q = ara_(x, 1000, hx+30); y = y-ss(q)*(y-430); s *= 1-.55*q; g = 1-yumusak(x, hx-60, hx+40)
        if g <= .02: continue
        with v.yer(x, y):
            with v.kat(g*min(1, a*3)): _izduser(v, t, t*8+i, (R9[i % 9], R9B[i % 9], SAC9[i % 9]), s)
    with v.yer(KX, KY, .92): kiz(v, kur=5)
    return dict(im=yere(v, t, yum=3.2, guc=2.1, ort=.05))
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
    with v.yer(kar(520, 1010, yumusak(u, 0, dr)), 1000, .98): yetiskin(v, t, KEHRI, VISNE, '5A3418', 'ortu', 'D8C49A', kas=.9*1, agiz='sas' if hz > .3 else 'kapali', goz=(.8, -.1) if hz > .15 else (.75*math.cos(u*2.2), 0), kol=(-.9*math.sin(f)*hz-.1, 1.15*hz+.25+.5*math.sin(f)*hz), yuru=f if hz > .05 else 0, hiz_=1.2*hz, egil=.13*hz, tohum=71)
    X_, Y_ = izgara(); kr = .95-.50*yumusak(u, 0, dr); sol = 1-.35*np.exp(-((X_)/520)**2)*(1-yumusak(u, dr-.5, dr+.4)); n = int(2480/dr/30*hz*.35*OLC)|1
    return dict(v=v, kenar_=False, sus=(kr*sol).astype(f32), odak=[(1010, 560, 380, .55)], E=1.25)
def E3(t):
    """son harften çıkan çizginin ucu açık kalır"""
    v = Vit(); u = t-T3; v.cam(kutu(-20, -20, 1960, 1130), PARS_, 0, 2, oyna=.05); mozaik_x = 980; kay = 10*u; v.kur = 8
    yazi(v, 'nihil penitus', 420-kay, 420, 128, R('24140C'), 'fr', orta=False); w = _yol('invenerunt', 128, 'fr')[1]; yazi(v, 'invenerunt', 420-kay, 610, 128, R('24140C'), 'fr', orta=False)
    k = ss(ara_(t, Z['E03'][0]+.2, Z['E03'][1]+.5)); x0 = 420-kay+w; P_ = [(x0-6, 590), (x0+110, 612), (x0+230, 540), (x0+330, 640), (x0+470, 700), (x0+590, 560), (x0+650, 420), (x0+780, 470), (x0+800, 640)]
    if k > 0: p_ = skia.Path(); m = skia.PathMeasure(egri(P_), False); m.getSegment(0, m.getLength()*k, p_, True); v.kursun(p_, 15)
    with v.yer(KX+4, KY-8, .92): m = kutu(-130, -340, 268, 420); v.cam(m, KOBALT, 10, 6); bezekli(v, m, .4); inci(v, kutu(-116, -326, 240, 392), 6); kiz(v)
    return dict(v=v, kay=kay, odak=[(1200, 560, 500, .3)], E=.95-.12*yumusak(t, Z['E03'][1], Z['E03'][1]+1.4))
PARS_ = 'E9D9B2'
# ---- F
F1T, F2T, F3T, F4T = B['F'], Z['F02'][0]-.45, Z['F03'][0]-.5, Z['F04'][0]-.45
@bellek
def _duvar(tohum=7):
    v = Vit(2300, 1120); v.kur = 9; mozaik(v, (-20, -20, 2320, 1140), 150, [KOBALT, MOR, VISNE, GECE, ZUMRUT, ton(KOBALT, .8), ton(MOR, .8)], tohum, 9, oyna=.16); bezekli(v, kutu(0, 0, 2300, 1120), .42); return v.levha()
def _bosluk(v, x, y, s, renk='FFFFFF'):
    with v.yer(x, y, s): v.cam(egri(COCUK_B.tolist(), True, .3), renk, 13/s, 1, oyna=0 if renk == 'FFFFFF' else .1)
def _tutan(v, x, y, a, renk, kol, tohum=1, s=1.):
    """kenardan uzanan el ve kol; (x,y) parmak ucu, a kolun geldiği yön"""
    with v.yer(x, y, s, a): v.cam(uzuv([(820, 40), (420, 20), (170, 0)], [210, 170, 112], 8), kol, 11, tohum); v.cam(uzuv([(200, 2), (150, 0)], [128, 116], 3), AK, 9, tohum+1); v.cam(egri([(166, 46), (80, 50), (30, 30), (14, 0), (40, -34), (96, -52), (166, -46)], True), TEN, 11, tohum+2, oyna=.05); [v.cam(uzuv([(96, yy), (40, yy-3), (2, yy-2)], [30, 28, 20], 6), TEN, 9, tohum+3+j, oyna=.05) for j, yy in enumerate((-30, -2, 26))]
def _parca(v, x, y, r, renk, tohum, s=1.):
    g = R_(tohum); n = g.choice((4, 5, 6)); 
    with v.yer(x, y, s, r): q = cok([((130+g.uniform(-34, 40))*math.cos(i*2*math.pi/n), (150+g.uniform(-34, 40))*math.sin(i*2*math.pi/n)) for i in range(n)]); v.cam(q, renk, 12, tohum); bezekli(v, q, .5)
def F1(t):
    v = Vit(); u = t-F1T; kay = 12*u; v.koy(_duvar(), -kay-60, -20); v.kur = 10; _bosluk(v, 960, 900, 1.75)
    dn = [(.25, 2.9, YAKUT, KEHRI, 4, 11), (.95, .35, SARI, ZUMRUT, 5, 23), (1.65, -.5, ZUMRUT, YAKUT, 6, 35), (2.3, 2.4, GOK, MOR, 8, 47)]
    for a, yon, r, kl, th, h in dn:
        q = u-a
        if 0 < q < 1.5:
            g = ss(min(1, q/.55)) if q < .75 else 1-ss((q-.75)/.75); ti = 14*math.sin(q*30)*(.45 < q < .8); ux, uy = math.cos(yon), math.sin(yon); x, y = 960+ux*kar(1300, 60, g)+ti, 590+uy*kar(900, 40, g); _parca(v, x, y, .3*math.sin(q*9), r, th); _tutan(v, x+ux*110, y+uy*110, yon, r, kl, h)
    v.kur = 9
    with v.yer(KX, KY, .92): kiz(v)
    return dict(v=v, kay=kay, odak=[(960, 560, 330, .8), sagdan(t)], E=1.05)
def F2(t):
    v = Vit(); u = t-F2T; kay = 6*u; v.koy(_duvar(), -kay-90, -20); v.kur = 10; _bosluk(v, 960, 760, 1.35); iv, ih, it = sz('F02', 'Vebadan'), sz('F02', 'Haçlı'), sz('F02', 'İkisinin')
    q = egri([(-40, 852), (960, 838), (1960, 852), (1960, 992), (960, 978), (-40, 992)], True, .3); v.cam(q, AK, 11, 3, oyna=.04); yz = lambda s, x, al=1.: yazi(v, s, x, 958, 96, R('24140C'), al=al)
    for i in range(27): x = 120+i*66; v.cz(egri([(x, 852), (x, 870 if i % 5 else 884)]), 4, .8, .8)
    yz('1284', 960)
    # kara veba: sağdan gelir, varamaz
    k = yumusak(t, iv-.1, iv+.8); d = yumusak(t, it-.2, it+.5); x = kar(2150, 1500, k)+26*math.sin(max(0, t-iv-.8)*7)*math.exp(-max(0, t-iv-.8)*1.6)*(t > iv+.8)+90*d
    with v.yer(x, 470+500*0, 1.25, .10*d): 
        g = egri(COCUK_B.tolist(), True, .3); v.yer; 
        with v.yer(0, 160): v.cam(g, '1C2220', 11, 4, oyna=.3); [v.cam(elips(p[0], p[1], p[2]), 'B9C4A0', 5, 9) for p in ((-22, -190, 13), (18, -130, 17), (-6, -70, 9), (20, -292, 9), (-20, -310, 7))]
    yz('1347', x, k*(1-.0*d))
    k2 = yumusak(t, ih-.1, ih+.8); x2 = kar(-260, 470, k2)-26*math.sin(max(0, t-ih-.8)*7)*math.exp(-max(0, t-ih-.8)*1.6)*(t > ih+.8)-60*d
    with v.yer(x2, 470, 1.25, -.10*d):                                 # küçük bir gemi (uzak sefer); işaret yok
        g = egri(COCUK_B.tolist(), True, .3)
        with v.yer(0, 160): v.cam(g, YAKUT, 11, 5); v.boya(egri([(-44, -118), (44, -118), (28, -88), (-28, -88)], True, .3), 230); v.cz(egri([(0, -118), (0, -206)]), 6, .9, .9); v.boya(egri([(6, -200), (44, -150), (6, -132)], True, .3), 200); v.cz(egri([(-52, -76), (-26, -68), (0, -76), (26, -68), (52, -76)]), 5)
    yz('1212', x2, k2)
    if d > 0:                                                          # aradaki yıllar
        for a, b, s in ((x2+110, 850, '72 YIL ÖNCE'), (1070, x-110, '63 YIL SONRA')): yazi(v, s, (a+b)/2, 822, 50, R('FFF1C8'), al=d) if b-a > 60 else None
    v.kur = 9
    with v.yer(KX, KY-60, .92): kiz(v)
    return dict(v=v, kay=kay, odak=[(960, 480, 300, .8), (x, 470, 240, .25*k)], E=1.05)
def F3(t):
    """ceketin içi bir haritadır"""
    v = Vit(); u = t-F3T; kay = 10*(u-4); v.koy(gokyuzu(71, 2300, 1120, GECE, 1, 70, (GECE, KOBALT, ton(KOBALT, .8))), -kay*.4-100, -10); v.koy(yer_(6, 2300, 830, 1090), -kay-100, 0); v.kur = 10; ac = esnek(ara_(t, sz('F03', 'doğuda')-.9, sz('F03', 'doğuda')+.4), 1.); cx = 1130-kay; gn = kar(300, 620, ac)
    L_ = [(cx-60, 210), (cx-gn*.72, 420), (cx-gn*.98, 700), (cx-gn*1.05, 1110)]; R_e = [(cx+60, 210), (cx+gn*.72, 420), (cx+gn*.98, 700), (cx+gn*1.05, 1110)]
    ic = egri([ara(L_, j/8) for j in range(9)]+[ara(R_e, j/8) for j in range(8, -1, -1)], True, .5); v.cam(ic, 'C9A86A', 12, 3)
    with v.icinde(ic):                                                 # harita: tarlalar, yollar, evler
        r = R_(6)
        for i in range(26):
            a, b = (i % 6)/6, (i//6)/4.4; x0 = cx-640+a*1280+((i//6) % 2)*70; y0 = 400+b*760; v.cam(egri([(x0, y0+12), (x0+110, y0-14), (x0+214, y0+8), (x0+206, y0+160), (x0+100, y0+176), (x0-8, y0+158)], True, .35), (YOSUN, SARI, ZUMRUT, 'C98A2C', ton(YOSUN, 1.25), KEHRI)[(i*5) % 6], 8, 10+i)
            for k in range(4): v.cz(egri([(x0+16, y0+30+k*32), (x0+104, y0+12+k*32), (x0+196, y0+30+k*32)]), 4, a=110)
        yol = [(cx-560, 1120), (cx-330, 960), (cx-60, 930), (cx+120, 800), (cx+20, 680), (cx+190, 560), (cx+330, 470)]; v.C.drawPath(egri(yol), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=50, Color=R('050506'))); v.C.drawPath(egri(yol), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=34, Color=R('F3E6C2')))
        v.kur = 6
        for i, (dx, dy, w) in enumerate(((-420, 780, 96), (-250, 660, 84), (250, 900, 110), (330, 700, 84), (-60, 560, 74), (420, 560, 76), (-430, 560, 70))): k = esnek(ara_(t, sz('F03', 'köylere')-.6+i*.13, sz('F03', 'köylere')-.1+i*.13)); ev(v, cx+dx-w/2, dy+w*.4, w*max(.02, k), w*.8*max(.02, k), *EVLER[(i*3+1) % 8], tohum=30+i) if k > .02 else None
        gy = sz('F03', 'Çocuk')-.3; bu = yumusak(t, sz('F03', 'gençleriydi')-1.3, sz('F03', 'gençleriydi')+.2)
        for i in range(8):
            a = t-(Z['F03'][0]+1.9)-i*.55
            if a < 0: continue
            q = min(.98, a*.125); p = ara(yol, q); s = .74*(1-.55*q)*(1+.28*bu); v.kur = 7.5
            with v.yer(p[0], p[1]+16, s): 
                if bu < .5: kosan(v, t, *COC[(i*3) % 10][:3], tohum=i, etek=COC[(i*3) % 10][3], hiz=7)
                else:
                    with v.yer(0, 0, .54): yetiskin(v, t, COC[(i*3) % 10][0], ton(COC[(i*3) % 10][0], .8), COC[(i*3) % 10][2], 'cicek' if COC[(i*3) % 10][3] else 'yok', kol=(.5*math.sin(t*7+i), -.5*math.sin(t*7+i)), yuru=t*7+i, tohum=61+i)
    v.kur = 11
    for sg, K_, c0 in ((-1, L_, 0), (1, R_e, 1)):                          # açılan ön yakalar
        dis = [(p[0]+sg*(150-60*ac+j*9), p[1]+(j*4)) for j, p in enumerate(ara(K_, j/8) for j in range(9))]; ii = [ara(K_, j/8) for j in range(9)]
        for m in range(4): A = [np.array(a)*(1-m/4)+np.array(b)*(m/4) for a, b in zip(ii, dis)]; B_ = [np.array(a)*(1-(m+1)/4)+np.array(b)*((m+1)/4) for a, b in zip(ii, dis)]; v.cam(egri(A+B_[::-1], True, .5), CIZGI[(m+c0) % 4], 9, 80+m+c0*5)
        inci(v, egri(ii), 7); k0 = ara(K_, .34); el(v, k0[0]+sg*20, k0[1], (.2 if sg > 0 else math.pi-.2)+math.pi, 1.35, kur=9, tohum=90)
    with v.yer(cx-4, 300, 1.12): v.kur = 10; yuz(v, SARI, agiz='kapali', goz=(.1, .25), kur=10, tohum=140); 
    with v.yer(cx-4, 300, 1.12):
        v.cam(egri([(-104, -62), (-88, -120), (-60, -176), (-108, -206), (-150, -214), (-120, -238), (-40, -236), (40, -176), (98, -66), (0, -86)], True, .6), YAKUT, 10, 150); v.cam(egri([(-60, -176), (-20, -196), (12, -200), (44, -160), (70, -112), (20, -132), (-50, -128), (-80, -118)], True, .4), ZUMRUT, 8, 151); v.cam(egri([(-126, -48), (-120, -78), (0, -104), (112, -78), (120, -50), (0, -74)], True, .6), AK, 8, 152)
        v.cam(egri([(-130, 118), (-70, 92), (0, 108), (70, 92), (134, 118), (110, 190), (50, 160), (0, 196), (-50, 160), (-110, 190)], True, .4), KEHRI, 9, 130)
    v.kur = 9
    with v.yer(KX, KY-10, .92): kiz(v)
    return dict(v=v, kay=kay, odak=[(cx, 720, 520, .55*ac), sagdan(t)], E=1.1)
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
