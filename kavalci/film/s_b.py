"""B: masal. On yapraklı gül pencere; her cümlede bir yaprak sağa döner."""
from ortak import *
RM, N10 = 1050., 10; T0 = Z['B01'][0]-.35
YAP = egri([(-150, 312), (-262, 90), (-330, -110), (-296, -262), (-150, -300), (0, -352), (150, -300), (296, -262), (330, -110), (262, 90), (150, 312), (0, 330)], True, .55)
DUR = [Z['B0%d' % i][0]-.42 for i in (1, 2, 3, 4, 5)]
def _zem(v, renk, tohum, yer_c=ZUMRUT, yy=150): mozaik(v, (-350, -370, 350, 350), 26, [renk, ton(renk, 1.15), ton(renk, .85)], tohum, 6, oyna=.12); bezekli(v, YAP, .34) ; tas(v, yy, 350, 3, [ton(yer_c, .8), yer_c, ton(YOSUN, .9)], tohum, 400) if yer_c else None
@bellek
def _ev_l(i): v = Vit(900, 900); v.kur = 5.5; [ev(v, 100+j*170, 620, 140, (150, 210, 170, 130)[(j+i) % 4], *EVLER[(j*3+i) % 8], tohum=i*9+j) for j in range(4)]; return v.levha()
def y0(v, t):                                                          # fareler basar
    _zem(v, KOBALT, 3); v.koy(_ev_l(0), -390, -450); u = t-Z['B01'][0]; v.kur = 5.5; n = int(min(46, max(0, (u-1.6)*17)))
    for i in range(n):
        r = R_(i*5+1); a = u-1.6-i/17; yk = r.random() < .3
        if yk: j = i % 4; x, y = -290+j*170+70+r.uniform(-34, 34), (18, -52, -8, 36)[j]-r.uniform(0, 26); s = .34
        else: x, y = -420+a*r.uniform(230, 330), r.uniform(150, 300); x = min(x, r.uniform(-240, 330)); s = .5
        with v.yer(x, y+(-60*max(0, 1-a*4) if yk else 0), s*min(1, .2+a*6)): fare(v, t, ('8A8F98', 'A79A86', '6E7680')[i % 3], tohum=i, kos=1. if a < 1.2 else .25)
def y1(v, t):                                                          # yabancı: geçtiği camlar renklenir
    u = ara_(t, Z['B02'][0]-.2, Z['B02'][0]+1.7); x = kar(-420, 0, ss(u)); r = R_(5); _zem(v, 'AEB9BE', 4, None)
    for i in range(7):
        xx = -345+i*100; w = 92; yan = yumusak(x, xx-10, xx+80); c0 = (YAKUT, KOBALT, ZUMRUT, MOR, KEHRI, TURKU, VISNE)[i]; v.cam(kemer(xx, 170, w, 400), karis('C9D0CC', c0, yan), 6, 60+i)
    tas(v, 165, 350, 3, ['A9B2AA', 'BFC6BE', '98A39C'], 4, 400); v.kur = 11
    with v.yer(x, 318, .545): kavalci(v, t, yuru=t*5 if u < .98 else 0, goz=(.2, 0), ac=.3)
    v.kur = 6; ku = yumusak(t, sz('B02', 'para')-.2, sz('B02', 'para')+.2)
    for i in range(3): a = t*2.2+i*2.1; v.cam(elips(200+36*math.cos(a), -40-120*ku+i*52+14*math.sin(a*1.3), 24*ku+.1), SARI, 5, 80+i) if ku > .05 else None
def y2(v, t):                                                          # nehir farelerden
    _zem(v, GOK, 6, None); v.kur = 5.5; u = t-Z['B03'][0]; su = yumusak(t, sz('B03', 'nehirde')-.5, Z['B03'][1])
    with v.yer(250, 60, .40): v.kur = 12; kavalci(v, t, yuru=t*4)
    v.kur = 5.5
    for s_ in range(6):
        y = -40+s_*62
        for i in range(9):
            x = -480+((i*118+s_*47+t*(150+s_*22)) % 1010); yy = y+20*math.sin(x*.014+t*2.2+s_); m = min(1., max(0., su*1.5-(5-s_)*.06)); rn = karis(('8A8F98', 'A79A86', '6E7680')[(i+s_) % 3], (GOK, KOBALT, TURKU)[(i+s_) % 3], m)
            if m > .5: P_ = bicim(FARE_B, np.array([[-150+300*q, 26*math.sin(q*math.pi*2)-18] for q in np.linspace(0, 1, 72)]+[[150-300*q, 26*math.sin((1-q)*math.pi*2)+34] for q in np.linspace(0, 1, 72)]), (m-.5)*2); 
            if m > .5:
                with v.yer(x, yy, .56): v.cam(P_, rn, 9, i)
            else:
                with v.yer(x, yy, .56): fare(v, t, rn, tohum=i+s_, kur=9)
def y3(v, t):                                                          # paraların üstüne kapanan el
    _zem(v, VISNE, 8, None); k = yumusak(t, Z['B04'][0]+.15, Z['B04'][1]-.1); v.kur = 8
    v.cam(egri([(-380, 250), (-210, 140), (-80, 112), (-56, 226), (-190, 350), (-380, 430)], True), ZUMRUT, None, 3); v.cam(egri([(-226, 118), (-168, 92), (-112, 240), (-166, 276)], True, .3), KEHRI, None, 4)
    if k < .55:                                                       # açık avuç, içinde altınlar
        v.cam(egri([(-150, 112), (-60, 20), (70, 0), (160, 40), (170, 130), (90, 200), (-40, 222), (-130, 190)], True), TEN, None, 5, oyna=.06)
        for i in range(5): xx, yy = (-50, 30, 96, 0, 66)[i], (90, 60, 110, 134, 152)[i]; v.cam(elips(xx, yy, 34, 30), SARI, 6, 30+i); v.cz(elips(xx, yy, 21, 18), 3.4)
    else:                                                             # sımsıkı kapanan yumruk: parmak aralarından altın görünür
        j = min(1, (k-.55)/.3); v.cam(egri([(-150, 96), (-118, 4), (-30, -34), (90, -30), (160, 20), (168, 130), (120, 214), (-20, 226), (-120, 196)], True, .5), TEN, None, 5, oyna=.06)
        for i in range(3): v.cam(elips(-28+i*62, kar(60, 88, j), 24, 30), SARI, 6, 60+i)
        for i in range(4):
            x0 = -62+i*62; y0 = (4, -12, -8, 10)[i]; v.cam(egri([(x0-28, y0+20), (x0-20, y0-22), (x0+16, y0-26), (x0+30, y0+14), (x0+27, y0+72*j+26), (x0+2, y0+92*j+28), (x0-25, y0+72*j+26)], True, .5), TEN, None, 40+i, oyna=.05); v.cz(egri([(x0-18, y0+20), (x0+2, y0+13), (x0+21, y0+19)]), 4)
        v.cam(uzuv([(-132, 92), (-96, 150), (-10, 160), (kar(40, 92, j), 146)], [58, 62, 54, 40], 10), TEN, None, 50, oyna=.05); v.cz(egri([(kar(20, 68, j), 134), (kar(44, 94, j), 134), (kar(48, 98, j), 150)]), 3.4)
        return
    e = min(1., k/.55)
    for i in range(4):
        x0 = -14+i*47; L = (150, 172, 166, 132)[i]
        a = kar(-1.45+i*.12, -.2, e**2); p1 = (x0+L*.5*math.cos(-1.35+i*.1), 30-i*2+L*.5*math.sin(-1.35+i*.1)*(1-.3*e)); p2 = (p1[0]+L*.55*math.cos(a), p1[1]+L*.55*math.sin(a)); v.cam(uzuv([(x0, 34), p1, p2], [48, 50, 38], 8), TEN, None, 40+i, oyna=.05); v.cz(egri([(p1[0]-20, p1[1]-2), (p1[0]+16, p1[1]+4)]), 4)
    v.cam(uzuv([(-110, 70), (-150+40*e, -10+30*e), (-150+40*e+90*math.cos(-2.7+1.6*e), -10+30*e+90*math.sin(-2.7+1.6*e))], [54, 50, 36], 8), TEN, None, 50, oyna=.05)
def y4(v, t):                                                          # her notada bir fare sağa kaçar, yerine bir çocuk zıplar
    _zem(v, KOBALT, 9, ZUMRUT, 96); v.kur = 7; n0 = NOTA['k2']
    for i in range(5):
        a = t-n0[i]-.05; x = -208+i*104; y = 196-(i % 2)*34; rx = x+(0 if a < 0 else 260*a+1250*a*a)
        if rx < 480:
            with v.yer(rx, y-26, .70): fare(v, t, ('8A8F98', 'A79A86', '6E7680')[i % 3], tohum=i, kos=.4 if a < 0 else 1.)
    for i in range(5):
        a = t-n0[i]-.05; x = -208+i*104; y = 196-(i % 2)*34; c = COC[(i*3+1) % 10]
        if a > 0:
            q = min(1., a/.34)
            with v.yer(x+(t-n0[0])*8, y-150*(1-q)**2, .74*(.35+.65*esnek(q, 1.5))): kosan(v, t, *c[:3], tohum=i, etek=c[3], hiz=10)
def ys(v, t, i):                                                       # süs yaprağı: asma
    c = (YAKUT, KOBALT, MOR, ZUMRUT, YAKUT)[i % 5]; mozaik(v, (-350, -370, 350, 350), 16, [c, ton(c, 1.15), ton(c, .85)], 20+i, 6, oyna=.1); v.cz(egri([(0, 320), (-40, 160), (30, 0), (-20, -160), (0, -300)]), 13)
    for j in range(6): y = 220-j*92; s_ = 1 if j % 2 else -1; v.cam(egri([(0, y), (s_*60, y-60), (s_*170, y-50), (s_*190, y+6), (s_*110, y+34)], True), ((TURKU, GOK) if i % 5 in (0, 4) else (YOSUN, ZUMRUT) if i % 5 != 3 else (ACIK, TURKU))[j % 2], 6, j); v.cz(egri([(0, y), (s_*90, y-20), (s_*170, y-22)]), 4)
    for j in range(3): v.cam(elips((-1) ** j*96, 180-j*170, 30), AK if j == 1 or i % 5 in (0, 3, 4) else SARI, 6, 70+j)
@bellek
def _sus(i, q=0):
    v = Vit(720, 760); v.kur = 6
    with v.yer(360, 390):
        with v.icinde(YAP): ys(v, 0, i) if q == 0 else None
    return v.levha()
def kizcam(v, r=1.):
    """çarkla dönmeyen yan pencereler: solda kız, sağda beyaz vazo"""
    for x0, s_ in ((56, 0), (1584, 1)):
        q = kemer(x0, 1100, 280, 980); v.cam(q, '000000', 26, 1)
        with v.icinde(q):
            mozaik(v, (x0-10, 100, x0+290, 1090), 16, [YAKUT, ton(YAKUT, .85), ton(YAKUT, 1.1)], 31+s_, 7, oyna=.1); bezekli(v, q, .4); v.kur = 8
            tas(v, 850, 1090, 3, [ton(MOR, .9), KOBALT, ton(KOBALT, 1.2)], 7+s_, 2000)
            if s_ == 0:
                with v.yer(KX, KY+20, .92): kiz(v)
            else:                                                      # karşısında beyaz bir ağaç
                v.cam(uzuv([(x0+138, 866), (x0+142, 760), (x0+138, 690)], [34, 24, 18], 6), ton(SUT, .92), 8, 5); [v.cam(elips(x0+140+dx, y_, r_), ton(SUT, f_), 8, 9+i) for i, (dx, y_, r_, f_) in enumerate(((-46, 676, 40, .95), (48, 670, 42, .98), (-26, 606, 42, 1.), (36, 604, 38, .94), (4, 642, 40, 1.03)))]
        inci(v, kemer(x0+16, 1110, 248, 966), 6.5)
YS = [y0, y1, y2, y3, y4]
def gul(v, t, aci, cx, cy, z=1., canli=(0, 1, 2, 3, 4), gevsek=0.):
    for i in range(N10):
        th = (aci-i*36)*math.pi/180; x, y = cx+RM*z*math.sin(th), cy-RM*z*math.cos(th)
        if x < -420*z-40 or x > 1960+420*z or y > 1100+400*z or y < -400*z-20: continue
        with v.yer(x, y, z, th):
            if i < 5 and i in canli:
                with v.icinde(YAP): YS[i](v, t)
            else: v.koy(_sus(i), -360, -390)
            inci(v, YAP, 9); v.kur = 13; v.kursun(YAP, 16)
    with v.yer(cx, cy, z, aci*math.pi/180):
        for i in range(N10):
            a = (i+.5)*math.pi/5; v.cam(egri([(690*math.sin(a-.13), -690*math.cos(a-.13)), (900*math.sin(a-.05), -900*math.cos(a-.05)), (930*math.sin(a), -930*math.cos(a)), (900*math.sin(a+.05), -900*math.cos(a+.05)), (690*math.sin(a+.13), -690*math.cos(a+.13))], True, .4), (SARI, AK)[i % 2], 9, 90+i); b = i*math.pi/5
            v.cam(uzuv([(240*math.sin(b), -240*math.cos(b)), (440*math.sin(b), -440*math.cos(b)), (660*math.sin(b), -660*math.cos(b))], [70, 210, 60], 8), (KOBALT, YAKUT)[i % 2], 9, 120+i); v.cz(egri([(270*math.sin(b), -270*math.cos(b)), (620*math.sin(b), -620*math.cos(b))]), 9)
            v.cam(elips(1390*math.sin(a), -1390*math.cos(a), 54), AK if i % 2 else SARI, 9, 150+i)
        for i in range(5): a = i*2*math.pi/5; v.cam(uzuv([(0, 0), (110*math.sin(a), -110*math.cos(a)), (215*math.sin(a), -215*math.cos(a))], [50, 120, 40], 7), (YAKUT, SARI)[i % 2], 9, 140+i)
        v.cam(elips(0, 0, 62), SARI, 10, 160)
def _fareli(v, t, sl=0.):
    a = (_FA)*math.pi/180
    with v.yer(579*math.sin(a), -579*math.cos(a), 1., -(_carka(TK+3))*math.pi/180):
        v.cam(egri([(-175, 35), (-100, -105), (75, -115), (190, 20), (75, 90), (-100, 90)], True), 'FFFFFF', 12, 1, oyna=0)
        with v.yer(0, 0, 1.55, sl): v.kur = 9; fare(v, t, '8A8F98', kos=0., tohum=2)
def _aci(t):
    a = 0.
    for i, d in enumerate(DUR[1:]): u = ara_(t, d-.05, d+.62); a += 36*esnek(u, 1.15)
    return a
TC = Z['B06'][0]-.35; TK = sz('B07', 'Ama')-.15; ZK = .40
def _carka(t):
    """B06: bütün pencere döner; B07'de takılır"""
    u = t-TC; w = 26.; dur = TK-TC; k = min(u, dur); a = 144+w*k*k/(k+.6); 
    if u > dur: a += 5*math.exp(-(u-dur)*7)*math.cos((u-dur)*26)-5
    return a
_FA = math.degrees(math.atan2(50, 226))-_carka(TK+3)
def B_(t):
    v = Vit(); v.koy(gokyuzu(21, 1960, 1120, '1A2A6E', 1, 60), -10, -10)
    if t < TC:
        a = _aci(t); zz = 1+.52*(yumusak(t, DUR[1]+.35, DUR[1]+1.3)*(1-yumusak(t, DUR[2]-.35, DUR[2]+.3))+yumusak(t, DUR[3]+.2, DUR[3]+.9)*(1-yumusak(t, DUR[4]-.4, DUR[4]+.25)))
        with v.yer(960-960*zz, 540-530*zz, zz): gul(v, t, a, 960, 1580); kizcam(v)
    else:
        s = yumusak(t, TC, TC+1.0); z = kar(1., ZK, s); cx, cy = 960, kar(1580, 556, s); zy = yumusak(t, TK+.45, TK+2.0); 
        fx, fy = 1010, 330                                             # gevşeyen fare parçasının ekrandaki yeri (üst yaprakta)
        with v.yer(960-kar(960, fx, zy)*kar(1., 3.1, zy), 540-kar(540, fy, zy)*kar(1., 3.1, zy), kar(1., 3.1, zy)):
            gul(v, t, _carka(t), cx, cy, z, canli=(0, 1, 2, 3, 4))
            tt = max(0, t-TK); sl = .10*math.exp(-tt*1.2)*math.sin(tt*15)+.16*yumusak(t, TK, TK+.5)+.10*yumusak(t, Z['B07'][1]-.6, Z['B07'][1]+1.) if t > TK else 0.
            dx, dy, dr = duser(t, B['C']-.55, 3, 1500.)
            with v.yer(cx, cy, z, _carka(t)*math.pi/180): _fareli(v, t, sl)
        if zy < .98: 
            with v.yer(-zy*400, 0): kizcam(v) if zy < .5 else None
    O = [(960, 500, 520, .35), sagdan(t)]
    if t > TK: q = yumusak(t, TK+.4, TK+2.); O = [(960, 540, 260+500*q, .35+.5*q)]
    return dict(v=v, kenar_=False, odak=O)
