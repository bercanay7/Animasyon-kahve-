"""C: Avlu ve araba. Bahar paltosuyla eksi yirmiye çıkış → kapalı arabalar → cam (Speşnev) → uzayan yol."""
from s_b import *
from s_b import _gok
from kizak import arabaci
LAKSI = rgb('1d2434'); SPES = rgb('2c3f74'); ASKER = rgb('6b7078')
def safak(b, ufuk=640, a=1.):
    """Doğmadan önceki gök."""
    b.boya(tum(), rgb('101c3c'), doku='tem', aci=.02, ol=2.2, ton=(0, 0, 0, ufuk, rgb('4a6e96'))); b.sis(daire(1300, ufuk+30, 1100, 170), rgb('d59a78'), .45, 90); r = rg(5, 5); [b.altin(daire(r.uniform(0, W), r.uniform(0, 300), r.uniform(.8, 1.8)), dolu=True, a=.6, h=0) for i in range(40)]
def teker(b, x, y, r, f, n=10):
    b.boya(daire(x, y, r), rgb('14121a'), doku=None, h=3, kab=6); p = daire(x, y, r-9); b.boya(p, (0, 0, 0), 0., doku=None); T = []
    for i in range(n): a = f+i*2*math.pi/n; T.append(kalem([(x+9*math.cos(a), y+9*math.sin(a)), (x+(r-8)*math.cos(a), y+(r-8)*math.sin(a))], 7, 5))
    b.boya(p, rgb('55627c'), doku=None); b.boya(topla(T), rgb('5a2a22'), h=3, kab=4, doku=None); b.altin(topla([kalem([(x+9*math.cos(f+i*2*math.pi/n), y+9*math.sin(f+i*2*math.pi/n)), (x+(r-10)*math.cos(f+i*2*math.pi/n), y+(r-10)*math.sin(f+i*2*math.pi/n))], 1.6, 1.4) for i in range(n)]), a=.8, dolu=True); b.altin(daire(x, y, r-9), 2.6, .9); b.altin(daire(x, y, 11), dolu=True, h=5)
def _araba_govde(b, tohum, cam, surucu):
    # gövde
    g = egri([(-86, -330, 's'), (210, -330, 's'), (226, -240), (196, -150), (120, -104), (-10, -104), (-78, -150), (-104, -240)]); b.boya(g, LAKSI, h=10, kab=60, doku='kumas', aci=0., ton=(0, -330, 0, -100, rgb('0b0e18'))); b.altin(g, 3.4, .95); q = egri([(-66, -314, 's'), (190, -314, 's'), (204, -240), (178, -164), (112, -122), (-4, -122), (-62, -164), (-84, -240)]); b.altin(q, 1.5, .7)
    b.boya(egri([(-100, -330), (-60, -352), (60, -362), (190, -352), (228, -330), (60, -326)]), rgb('10131f'), h=6, kab=16, doku='duz'); fir(b, egri([(-104, -338), (-60, -368), (60, -380), (190, -368), (232, -338), (180, -348), (60, -356), (-50, -346)]), (242, 246, 252)); b.altin(egri([(-100, -332), (60, -330), (228, -332)], False), 2, .8)
    k = dik(8, -306, 122, -118, 16); b.altin(k, 2.2, .8); c = dik(24, -292, 106, -196, 12); b.boya(c, rgb('2a4468'), h=-2, kab=8, doku=None, ton=(0, -292, 0, -196, rgb('a8c2dc')))
    r = rg(tohum, 61); C = []; [C.extend(don_kristal(24+82*r.random(), -192 if i % 2 else -296, r.uniform(26, 60), (-1 if i % 2 else 1)*math.pi/2+r.uniform(-.6, .6), r)) for i in range(7)]; b.save(); b.kirp(c); fir(b, topla(C), rgb('e2eef8'), .9); (cam(b) if cam else None); b.restore(); b.altin(c, 2.6); b.altin(daire(108, -160, 6), dolu=True, h=4)
    sus(b, -40, -200, .55, .1, 1, 2.6, .8); sus(b, 168, -200, .55, math.pi-.1, -1, 2.6, .8)
    # sürücü yeri
    if surucu:
        b.boya(egri([(214, -250, 's'), (330, -262, 's'), (350, -206), (330, -150), (226, -150)]), rgb('241a1c'), h=6, kab=16); b.altin(egri([(214, -250), (330, -262), (350, -206), (330, -150)], False), 2.2, .8); b.save(); b.kirp(dik(214, -640, 460, -150)); b.tasi(262, -330); b.olc(.285); arabaci(b, tohum); b.restore()
        q = egri([(212, -222, 's'), (262, -238), (322, -226), (356, -200), (358, -166, 's'), (336, -148), (230, -144, 's')]); b.boya(q, rgb('5c2420'), h=7, kab=22, doku='kumas', aci=.2, ton=(0, -284, 0, -146, rgb('2e1418'))); kivrim(b, [(250, -230), (300, -200), (316, -152)], 9, rgb('5c2420'), q, 1); kivrim(b, [(292, -230), (336, -204), (344, -160)], 8, rgb('5c2420'), q, 1); b.altin(q, 1.8, .6); fir(b, egri([(212, -226), (262, -244), (324, -230), (318, -220), (262, -232), (214, -214)]), rgb('c9b090'), .9)
def araba(b, x, y, s=1., t=0., yol_=0., tohum=1, fener=1., cam=None, surucu=True, atlar=1, adim=1.):
    """Kapalı kira arabası, sağa gider. (x,y) arka tekerin yere bastığı yer. yol_: gidilen px (tekerler, atlar)."""
    b.save(); b.tasi(x, y); b.olc(s); sl = 2.5*math.sin(yol_*.045+tohum)*adim; f = yol_/74.
    b.sis(daire(170, 6, 330, 18), rgb('33466a'), .55, 10)
    # oklar ve at
    b.boya(kalem([(330, -92), (560, -112), (840, -118)], 11, 7), rgb('3a221a'), h=4, kab=5, doku=None)
    for i in range(atlar): at(b, 640-26*i, -4-10*i, .92, 1, yol_/42.+i*.9, col=(rgb('6b3f28'), rgb('3a2a2c'))[(tohum+i) % 2], yur=adim, t=t, tohum=tohum+i, dizgin=rgb('8c2a22'), goz=.8)
    b.cizgi(egri([(338, -266), (440, -226), (640, -266), (836, -330)], False), rgb('7a2a22'), 4, 1, .5)
    teker(b, 300, -58, 58, f*74/58, 9); b.save(); b.tasi(0, sl)
    onbp(b, ('ar', tohum, cam is None, surucu), lambda l: _araba_govde(l, tohum, cam, surucu), -150, -470, 390, -60)
    if fener: b.boya(dik(206, -300, 226, -262, 4), rgb('ffc060'), doku=None); b.altin(dik(204, -304, 228, -258, 4), 2.4); b.isik(dik(208, -298, 224, -264, 4), (255, 180, 80), .8*fener); b.isik(daire(216, -280, 60), (255, 150, 60), .30*fener, 22)
    b.restore(); teker(b, 0, -74, 74, f, 11); b.restore()
def _avlu(b):
    safak(b, 620); b.boya(yol([(-60, 330), (640, 330), (640, 250), (1180, 250), (1180, 330), (1980, 330), (1980, 900), (-60, 900)], True), rgb('4c4a62'), h=3, kab=12, doku='tem', ton=(0, 250, 0, 800, rgb('6c6c86')))
    r = rg(15, 2)
    for j in range(8):
        for i in range(13): x = 160*i+80*(j % 2)-60; b.cizgi(yol([(x, 350+58*j), (x+148, 350+58*j), (x+148, 398+58*j)]), rgb('2a2a40'), 2., .42, 0)
    fir(b, egri([(-60, 336, 's'), (100, 316), (636, 322), (644, 238, 's'), (900, 226), (1176, 240), (1186, 320, 's'), (1500, 314), (1980, 322), (1980, 342, 's'), (1186, 342, 's'), (1178, 260, 's'), (642, 260, 's'), (638, 342, 's'), (-60, 344, 's')]), (240, 245, 252)); b.altin(yol([(-60, 344), (640, 344), (640, 262), (1180, 262), (1180, 344), (1980, 344)]), 2, .8)
    kk = lambda e: egri([(250-120-e, 830, 's'), (250-120-e, 560), (250-90-e*.8, 470-e*.6), (250, 436-e), (250+90+e*.8, 470-e*.6), (250+120+e, 560), (250+120+e, 830, 's')]); b.boya(kk(30), rgb('35303c'), h=4, kab=14); b.altin(kk(30), 2, .7); b.boya(kk(0), rgb('a8642a'), doku='tem', ton=('r', 250, 640, 260, rgb('ffcf78')))
    for x in (1000, 1320, 1640): b.boya(egri([(x-40, 520, 's'), (x-40, 440), (x, 410), (x+40, 440), (x+40, 520, 's')]), rgb('14162a'), doku=None); [b.boya(dik(x-22+18*i, 412, x-17+18*i, 520), rgb('3a3a4c'), doku=None, h=2, kab=3) for i in range(3)]; b.altin(egri([(x-40, 520, 's'), (x-40, 440), (x, 410), (x+40, 440), (x+40, 520, 's')]), 1.8, .7)
def _avlu_kar(b): karyer(b, [(-80, 826), (420, 812), (960, 830), (1500, 814), (2000, 828)], tohum=22, n=10, isilti=90)
def buz_cerceve(b, u, tohum=5):
    """Çerçevenin köşelerinden içeri yürüyen buz."""
    if u <= 0: return
    r = rg(tohum, 21); C = []
    for i in range(46): k = r.integers(4); q = r.random(); x, y, a = ((30, 40+q*1000, 0), (1890, 40+q*1000, math.pi), (40+q*1840, 1050, -math.pi/2), (700+q*1180, 30, math.pi/2))[k]; ks = min(1., abs(q-.5)*2.0+.25); C += don_kristal(x, y, r.uniform(120, 260)*ks*sm(u, .3*r.random(), .6+.4*r.random()), a+r.uniform(-.5, .5), r)
    fir(b, topla(C), rgb('dcebf6'), .85); b.kabart(topla(C), 1.4, .9)
def _icerde(b):
    """Binen iki kişinin buzlu camdaki karaltısı."""
    for x, y, r in ((50, -240, 13), (84, -244, 14)): b.sis(daire(x, y, r, r*1.3), (14, 18, 34), .75, 4); b.sis(daire(x, y+48, r*2., 30), (14, 18, 34), .75, 5)
def avlu(t, S):
    """Eşik: arkası sıcak, önü eksi yirmi. Bahar paltosuyla çıkar; arabalar sırayla dizilir."""
    b = Lake(S); a = s0('B07')-1.4; c = s0('C01'); u = sm(t, a+.2, c+3.0); gz = sm(t, c+.6, c+6.); z = 1.75*math.exp(math.log(1.45)*(1-sm(t, a, s1('B07')))-math.log(1.75)*sm(t, s1('B07')+.1, c+3.)); cx, cy = max(966/z, lerp(420, 960, sm(t, s1('B07')+.1, c+3.))), lerp(lerp(600, 690, sm(t, a+.4, s1('B07'))), 545, sm(t, s1('B07')+.1, c+3.)); b.save(); kamera(b, cx, cy, z); kat(b, 'avlu', _avlu, 1.5); kat(b, 'avlukar', _avlu_kar, 1.4); b.isik(yol([(140, 826), (360, 826), (460, 960), (150, 990)], True), (255, 170, 80), .16, 22)
    x = lerp(250, 520, u); y = lerp(838, 884, u); bin_ = sm(t, c+3.3, c+3.9)                   # kapının önüne yürür, araba önlerinde durur, ayaklar basamağa kalkar
    if t < c+3.95: b.save(); b.kirp(dik(-400, 0, 3000, lerp(1100, 850, bin_))); adam(b, x, y+14, .405, 1, 'dos', BAHAR, 'devrik', boyun=NAR, uz=1180, pant=rgb('3d4356'), yur=(x-250)/19. if 0 < u < 1 else None, kol1=((-150, 520), (40, 470)), kol2=((170, 500), (30, 540)), el1='tut', el2='tut', ifade=dict(golge=.3, goz=.75*goz_kirp(t, 5), kas=.2, cat=.2), egil=.05+.012*math.sin(t*21)*(t < c)); adam(b, x-lerp(70, 112, sm(t, a, s1('B07'))), y+4, .415, 1, 'gard', ASKER, 'dik', ic=NAR, apolet=False, uz=1350, yur=(x-250)/19.+1 if 0 < u < 1 else None, kol1=((-226, 500), (-120, 720)), kol2=((230, 500), (190, 720)), ifade=dict(golge=.3), baslik=kasket); nefes(b, x+38, y-326, t, .9, a=.8*(1-bin_), tohum=2, sure=1.9); b.restore()
    # arabalar soldan girip sırayla durur
    T = s1('C01'); ad = [(c-.4, c+3.1), (c+4.0, c+6.9), (T-.1, T+2.4)]; PX = lambda q: 1350*sum((lambda v: v*v*(3-2*v))(ln(q, *k)) for k in ad); hiz = PX(t+.03)-PX(t)
    for i in range(3):                                                                   # arabalar tek sıra: kapıda durur, birini alır, yol verir
        x = -1000-300*(1-sm(t, c-.4, c+2.))-1350*i+PX(t)
        if -1300 < x < 2200: araba(b, x, 1024, 1.36, t, PX(t)/1.36, 3+i, atlar=1, adim=min(1, hiz/7), cam=_icerde if i == 0 and t > c+3.6 else None)
    b.restore(); kar_yag(b, t, 170, 7, 120, (1.6, 5.), -130, .95); buz_cerceve(b, sm(t, s0('B07')-.2, s1('B07')+.5)*(1-sm(t, c+1., c+3.))); cerceve(b)
    return b, dict(harman(GECE_L, GUN_L, .45), noktalar=[(960+(250-cx)*z, 540+(660-cy)*z, 220, 420*z, (1.5, .9, .4))])
# ---- cam
CX0, CY0, CW, CH = 1000, 430, 300, 330
def _araba_ic(b):
    b.boya(tum(), rgb('1c2238'), doku='kumas', aci=.05, ton=('r', 1000, 430, 1100, rgb('36436c'))); r = rg(3, 9)
    for i in range(12):
        for j in range(7): x, y = 170*i+85*(j % 2), 170*j+20; b.sis(daire(x, y, 74, 74), rgb('4a5a88'), .20, 26); b.altin(daire(x+85, y+85, 6), dolu=True, a=.8, h=4); [b.sis(ince([(x+85, y+85), (x+85+75*math.cos(k), y+85+75*math.sin(k))], 7), (6, 8, 18), .6, 3) for k in (.785, 2.356, 3.927, 5.498)]
    f = dik(CX0-CW-46, CY0-CH-46, CX0+CW+46, CY0+CH+46, 60); b.boya(f, rgb('4a2a1c'), h=10, kab=30, doku='tem', aci=.03); b.altin(f, 4, .95); b.altin(dik(CX0-CW-22, CY0-CH-22, CX0+CW+22, CY0+CH+22, 44), 2, .7); [sus(b, CX0+k*(CW+26), CY0+m*(CH+26), .5, (0 if k < 0 else math.pi)+k*m*.3, k*m, 3, .7) for k in (-1, 1) for m in (-1, 1)]
CAMP = lambda: dik(CX0-CW, CY0-CH, CX0+CW, CY0+CH, 34)
def _don(b):
    r = rg(8, 3); C = []
    for i in range(15): u = i/14; C += don_kristal(CX0-CW+2*CW*u, CY0+CH+4, CH*r.uniform(.55, 1.25)*(1.15-.5*math.sin(math.pi*u)), -math.pi/2+r.uniform(-.35, .35), r)
    for i in range(12): C += don_kristal(CX0-CW if i % 2 else CX0+CW, CY0-CH+60*i, CW*r.uniform(.55, 1.1), (0 if i % 2 else math.pi)+r.uniform(-.5, .5), r)
    for i in range(7): C += don_kristal(CX0-CW+100*i, CY0-CH, CH*r.uniform(.3, .6), math.pi/2+r.uniform(-.4, .4), r)
    b.boya(CAMP(), rgb('8fb0cf'), doku='duz', ton=(0, CY0-CH, 0, CY0+CH, rgb('c9dcec'))); b.save(); b.kirp(CAMP()); fir(b, topla(C), (246, 251, 255), .92); b.kabart(topla(C), 1.6, .9); b.restore()
def dis_gorunus(b, t):
    """Camdan görünen: kayan çatılar, uzakta altın kubbe, şafak."""
    K_ = CX0+500-((t*62) % 2300)
    b.boya(CAMP(), rgb('101d44'), doku=None, ton=(0, CY0-CH, 0, CY0+CH*.9, rgb('46659c'))); r = rg(12, 4)
    for i in range(14):
        w, h = r.uniform(120, 175), r.uniform(330, 500); x = CX0-900+(i*170-t*62) % 2300; b.boya(dik(x, CY0+CH-h, x+w, CY0+CH+20), kar(rgb('2c3560'), rgb('5a3f58'), r.random()), doku=None); fir(b, egri([(x-8, CY0+CH-h, 's'), (x+w/2, CY0+CH-h-34), (x+w+8, CY0+CH-h, 's'), (x+w/2, CY0+CH-h+4)]), (246, 248, 252)); [b.boya(dik(x+18+k*48, CY0+CH-h+34+74*m, x+42+k*48, CY0+CH-h+74+74*m), rgb('ffcc77') if r.random() > .45 else rgb('161c36'), doku=None) for m in range(4) for k in range(int((w-20)//48))]
IZ = [(-20, 10), (76, -46), (-26, 44), (96, 10), (-50, -30), (40, 86), (130, -30), (6, -84), (-70, 30), (110, 76), (60, -90), (150, 34)]
def cam(t, S):
    b = Lake(S); a = s0('C02'); k0 = kel('C02', 'parmağıyla')-.6; k1 = kel('C02', 'Yanındaki')-.1; y0_ = kel('C02', '"Yapmayın'); don = sm(t, s1('C03')+.1, s1('C03')+2.6); z = lerp(1.02, 1.12, sm(t, a, s1('C03'))); sars = 3*math.sin(t*7.1)+2*math.sin(t*11.3); b.save(); kamera(b, 960+20*(z-1), 545+sars*.5, z); kat(b, 'araba_ic', _araba_ic); b.save(); b.kirp(CAMP()); dis_gorunus(b, t); b.restore()
    # buz: kazınan yer açık kalır
    v = ln(t, k0, k1); n = v*len(IZ); GX, GY = CX0-120, CY0+20; D = skia.Path(); el_ = (GX, GY)
    for i, (dx, dy) in enumerate(IZ):
        w = min(1, max(0, n-i))
        if w <= 0: break
        p0 = (GX+(IZ[i-1][0] if i else -30), GY+(IZ[i-1][1] if i else 20)); p1 = (GX+dx, GY+dy); e = (lerp(p0[0], p1[0], w), lerp(p0[1], p1[1], w)); D = skia.Op(D, skia.Op(serit([p0, e], [54, 54]), topla([daire(*p0, (27+9*math.sin(i*2.4))), daire(*e, (27+9*math.sin(i*2.4+2.4)))]), skia.PathOp.kUnion_PathOp), skia.PathOp.kUnion_PathOp); el_ = e
    b.save()
    if not D.isEmpty(): [k_.clipPath(D, skia.ClipOp.kDifference, True) for k_ in b.k]
    kat(b, 'don', _don); b.restore()
    if don > 0 and not D.isEmpty(): b.save(); b.kirp(D); kat(b, 'don', _don, a=don); b.restore()
    if not D.isEmpty(): b.cizgi(D, (250, 253, 255), 3.4, .95*(1-don), 1.5); b.isik(D, (255, 190, 130), .10*(1-don), 14)
    r = rg(4, 4)
    for i in range(26):                                                                    # dökülen buz talaşı
        t0 = k0+(k1-k0)*i/26; q = t-t0
        if 0 < q < 1.3: fir(b, daire(GX+r.uniform(-30, 100)+20*q*r.uniform(-1, 1), GY+20+300*q*q+30*q, r.uniform(2, 4.5)), (250, 253, 255), 1-q/1.3)
        else: r.uniform(size=3)
    # asker sağda, Speşnev solda
    ko = sm(t, y0_-.5, y0_+.1); kn = .5+.5*math.sin(t*15); ag = (.35+.4*kn)*(sm(t, y0_, y0_+.1)*(1-sm(t, kel('C02', 'dedi'), kel('C02', 'dedi')+.15))+sm(t, kel('C02', 'Sonra'), kel('C02', 'Sonra')+.1)*(1-sm(t, s1('C02')-.15, s1('C02')))); ax = lerp(1640, 1590, ko); bust(b, ax, 470+sars, 1.5, -1, ASKER, NAR, uz=700, yaka='dik', a=-.02, apolet=False); bas_(b, ax-10, 474+sars, 1.5, -1, .04+.05*ko, 'er', isik=1, goz=(.85+.25*ko)*goz_kirp(t, 21), bak=(.35+.3*ko, .1), kas=.9*ko, cat=.2*ko, agiz=ag, golge=.3); b.save(); b.tasi(ax-10, 474+sars); b.olc(-1.5, 1.5); kasket(b, rgb('4a5266')); b.restore()
    ck = sm(t, s0('C03')-.1, s0('C03')+1.5); bk = sm(t, y0_, y0_+.5); sx, sy = 420, 480+sars*.8; bust(b, sx, sy, 1.62, 1, SPES, SUT, uz=700, yaka='devrik', a=.03*(1-ck)); bas_(b, sx+10+14*(1-bk), sy+4, 1.62, 1, .06*(1-bk), 'spes', goz=(.95-.35*ck)*goz_kirp(t, 17), bak=(lerp(.55, .95, bk)*(1-.3*ck), .1+.7*ck), kas=.4*bk*(1-ck), cat=.1, golge=.35)
    hx, hy = lerp(el_[0]-10, 470, ck), lerp(el_[1]+34, 1010, ck)
    if t > k0-.8: g = sm(t, k0-.8, k0); hx, hy = lerp(560, hx, g), lerp(1060, hy, g); ti = 5*math.sin(t*26)*(0 < v < 1); bkol(b, sx, sy, 1.62, 1, -1, (-70, 440), ((hx-150-sx)/1.62, (hy+70-sy+ti)/1.62), SPES, 'parmak' if 'parmak' in ELLER else 'kalem', ela=-.42*(1-ck)+.5*ck, tohum=8)
    b.restore(); cerceve(b); return b, dict(key=(.35, -.5, .8), kr=(.52, .54, .66), ort=(.27, .29, .40), noktalar=[(CX0, CY0-40, 340, 900, (.9, .95, 1.15)), (1700, 90, 260, 700, (.55, .34, .16))], cila=.2, cx=400, esik=.95, kos=.45)
ELLER['parmak'] = ([(0, -23), (32, -31), (62, -30), (74, -10), (70, 20), (40, 30), (0, 22)], [[(58, 22), (82, 26), (74, 38)], [(64, 12), (94, 16), (84, 32)], [(66, -3), (98, 2), (90, 18)], [(64, -20), (98, -26), (124, -23)], [(22, -24), (56, -34), (88, -14)]])
# ---- yol
def _ufuk_kent(b):
    """2048'de yinelenen uzak kent: sarı cepheler, kubbe, kar."""
    r = rg(33, 1)
    for i in range(20):
        w = 2048/20; x = -64+w*i; h = r.uniform(110, 230); c = (rgb('b98a4e'), rgb('a86a56'), rgb('8b8fa6'), rgb('c4a274'))[int(r.integers(4))]; b.boya(dik(x+3, 640-h, x+w-3, 700), kar(c, rgb('3b4a72'), .42), h=2, kab=8, doku='duz'); fir(b, egri([(x-3, 640-h+2, 's'), (x+w/2, 640-h-26), (x+w+3, 640-h+2, 's'), (x+w/2, 640-h+6)]), (240, 245, 252))
        for k in range(3):
            for m in range(int(h//52)): q = dik(x+14+k*28, 640-h+20+48*m, x+28+k*28, 640-h+48+48*m, 2); b.boya(q, rgb('f0b860') if r.random() > .72 else rgb('262d4c'), doku=None)
    X = 1240; b.boya(dik(X-92, 480, X+92, 700), rgb('8a8298'), h=3, kab=16, doku='duz'); b.boya(dik(X-58, 372, X+58, 490), rgb('a49cac'), h=3, kab=20, doku='duz'); [b.boya(dik(X-44+22*i, 392, X-34+22*i, 474, 5), rgb('2c3150'), doku=None) for i in range(5)]; k = egri([(X-72, 376, 's'), (X-66, 316), (X-34, 270), (X, 250), (X+34, 270), (X+66, 316), (X+72, 376, 's')]); b.altin(k, dolu=True, h=8); [b.cizgi(egri([(X+j*22, 374), (X+j*18, 310), (X+j*2, 252)], False), rgb('6a4212'), 1.6, .8, 0) for j in range(-3, 4)]; b.altin(kalem([(X, 254), (X, 214)], 7, 3), dolu=True, h=3)
def _yol_kar(b): karyer(b, [(-576, 690), (-64, 698), (448, 686), (960, 700), (1472, 688), (1984, 698), (2496, 686)], tohum=44, n=12, sar=2048, isilti=80)
def _korkuluk(b):
    for i in range(-1, 17): x = -64+128*i; b.boya(dik(x+58, 866, x+72, 1010), rgb('141828'), h=5, kab=6, doku=None); b.altin(daire(x+65, 862, 9), dolu=True, h=5); [b.cizgi(egri([(x+72+k*4, 900+k*30), (x+128, 930-k*20+k*k*10), (x+186-k*4, 900+k*30)], False), rgb('141828'), 7, 1, 1) for k in (0, 1, 2)]
    b.boya(dik(-90, 884, 2010, 896), rgb('141828'), h=4, kab=5, doku=None); b.boya(dik(-90, 990, 2010, 1002), rgb('141828'), h=4, kab=5, doku=None); b.altin(yol([(-90, 885), (2010, 885)]), 2, .8); fir(b, egri([(-576, 884), (-64, 878), (448, 881), (960, 877), (1472, 881), (1984, 878), (2496, 882), (2496, 888, 's'), (-576, 888, 's')]), (246, 249, 255))
def _beyaz_buz(b):
    """Karın bütün kareyi örttüğü an: düz beyaz değil, donmuş cam."""
    b.boya(tum(), rgb('eef3fa'), doku=None); r = rg(17, 4); C = []
    for i in range(64): k = i % 4; q = r.random(); x, y, a = ((10, 1080*q, 0), (1910, 1080*q, math.pi), (1920*q, 1070, -math.pi/2), (1920*q, 10, math.pi/2))[k]; C += don_kristal(x, y, r.uniform(240, 560), a+r.uniform(-.5, .5), r)
    p = topla(C); fir(b, p, rgb('b4cbe0'), .9); b.kabart(p, 1.8, .9)
def beyaz_buz(b, a):
    if a > 0: b.save(); b.kat(a) if a < 1 else None; kat(b, 'beyaz_buz', _beyaz_buz); b.restore(); b.restore() if a < 1 else None
def yol_(t, S):
    """Yol uzadıkça uzar: arabalar küçülür, kar her şeyi örter."""
    b = Lake(S); a = s0('C04')-1.2; X = (t-a)*250; uz = ln(t, a, s1('C04')+1.); uz = uz*uz*(2-uz); z = lerp(1.12, .94, uz); b.save(); kamera(b, 960, 560, z); safak(b, 640); dizi_sar_(b, 'kent', _ufuk_kent, X*.30, z); dizi_sar_(b, 'yolkar', _yol_kar, X*.8, z)
    for i in range(-1, 4): s_ = lerp(.86, .34, uz); araba(b, 960+(130-900*i)*s_+40*math.sin(t*.35+i)*(1-uz), lerp(850, 742, uz)+4*(i % 2), s_, t, 400+X*lerp(.95, 1.5, uz)+i*60, 3+i, atlar=1)
    dizi_sar_(b, 'korkuluk', _korkuluk, X*1.5, z); b.restore(); kar_yag(b, t, 240, 9, 130, (1.6, 6.), -330, .95); w = sm(t, s1('C04')-1.8, s0('D01')-1.3)
    beyaz_buz(b, w)
    cerceve(b); return b, harman(harman(GECE_L, GUN_L, .55), GUN_L, w)
def dizi_sar_(b, ad, f, kx, z): m = kx % 2048; b.save(); b.tasi(-m, 0); dizi_sar(b, ad, f, 960+m, z); b.restore()
PLAN = [('avlu', s0('B07')-1.2, avlu, dict(sure=1.1, merkez=(1500, 560), en=440)), ('cam', s0('C02')-.9, cam, dict(sure=1.3, merkez=(480, 690), en=460)), ('yol', s0('C04')-1.1, yol_, dict(sure=1.4, merkez=(CX0, CY0), en=460))]
