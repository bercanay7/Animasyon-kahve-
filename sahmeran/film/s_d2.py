"""D'nin üçüncü turu: evler soru sorar, şişeler dağ olur, gölge taç giyer, dev vezir şehri yıkar."""
from s_de import *
EVLER = [(150, 1.02, (R('E9A08C'), R('8E3A2A'), LAC), 0), (470, 1.12, (SARI, NARC, MAVI), 1), (800, .98, (R('BFD8C8'), R('A8442A'), NARC), 0), (1150, 1.10, (AK, R('C2461E'), YESIL), 0), (1470, 1.0, (R('F0D9A0'), R('9A3A22'), MOR), 1), (1790, 1.12, (R('E9A08C'), R('8E3A2A'), YESIL), 0)]
def merakli_ev(c, x, y, s, r, kubbe, eg, uz, bx, by, goz):
    """yaşayan ev: eg eğilme, uz uzama, pencereler göz olur"""
    w, h = 190, 250
    with c.yer(x, y, s, eg):
        for q in c.T: q.save(); q.scale(1-.10*uz, 1+.30*uz)
        ev(c, 0, 0, w, h, *r, kubbe=bool(kubbe), isik=False)
        if goz > .02:
            for k in (1, -1): X, Y_ = k*w*.27, -h*.64; c.dol(kutu(k*w*.31-21, -h*.83, k*w*.31+21, -h*.465), r[0]); q = oval(X, Y_, 29, 36*goz); c.konturlu(q, AK, 5); goz > .5 and (c.dol(daire(X+bx*10, Y_+by*11, 11), SIYAH), c.dol(daire(X+bx*10-4, Y_+by*11-4, 3.4), AK)); c.cz(egri([(X-34, Y_-38-8*goz), (X, Y_-50-10*goz), (X+34, Y_-38-8*goz)], False, 1.), 7, uc=.5, ucb=.3)
        for q in c.T: q.restore()
def D1(t):
    """evler eğilip sorar, o ağzını kapatır; hamam peşinden zıplar"""
    a0 = B['D']; e0 = sz('D01', 'Yerini')-.25; e1 = sz('D01', 'söylemedi', uc=1)-.1; h = sz('D01', 'hamama')-.05; a, b, f = Cam(), Cam(), Cam(); z = kar(1.06, 1.14, yum_(t, e0, e0+.6))-.1*yum_(t, h, h+.5); cx = 960
    with kam(a, cx, 540, z, .3): gunduz(a, t)
    with kam(b, cx, 540, z, .7): b.koy(sehir(), -120, -60)
    x = kar(-160, 960, gir(hat(t, a0+.1, e0-.1))); ka = hat(t, h+.35, B['D']+5.5); x -= 1350*ka**1.25; yur = math.sin(t*(11 if t < h else 17))*((t < e0-.1) or t > h+.35); L_ = yum_(t, e0, e0+.45)*(1-yum_(t, e1, e1+.25)); sa = math.sin((t-e0)*13)*L_*yum_(t, sz('D01', 'kimseye'), sz('D01', 'kimseye')+.2)
    with kam(f, cx, 540, z):
        for i, (X, s, r, k) in enumerate(EVLER):
            v = esnek(yum_(t, e0+i*.05, e0+.5+i*.05), 2.2)*(1-esnek(hat(t, e1+i*.03, e1+.35+i*.03), 1.2)); d = 1 if X < 960 else -1; yk_ = max(.25, 1-abs(X-960)/1300); merakli_ev(f, X-d*20, 905, s*1.05, r, k, d*(.30+.16*yk_)*v+.012*math.sin(t*2+i), v*.8+.05*nabiz(t), d*(.9 if v > .1 else .2), .7*v, min(1., v*1.2) if v > .05 else 0.)
        c_ = f; c_.konturlu(cok([(-400, 900), (2320, 900), (2320, 1400), (-400, 1400)]), R('C99A5A'), 8); g = np.random.default_rng(4); [c_.cz(egri([(x_, y_), (x_+30, y_-8), (x_+66, y_+3)], False, 1.), 4, R('9A6E38'), uc=.2, ucb=.2) for x_, y_ in zip(g.uniform(-200, 2100, 60), g.uniform(930, 1090, 60))]
        if t > h-.1:                                                   # hamam zıplar
            p = (t-h)/.42; j = int(max(0, p)); fr = max(0., p-j); X = 2350-j*265-265*ss(fr); Y_ = 985-190*math.sin(fr*math.pi); ez = max(0., 1-min(fr, 1-fr)*7)
            for q in f.T: q.save(); q.translate(X, Y_); q.scale(1+.13*ez, 1-.16*ez)
            hamam_dis(f, 0, 0, .92)
            for k in (1, -1): q = oval(k*150, -185, 34, 38); f.konturlu(q, AK, 6); f.dol(daire(k*150-13, -180, 14), SIYAH); f.dol(daire(k*150-18, -186, 4.5), AK)
            for q in f.T: q.restore()
        kap = yum_(t, e0+.15, e0+.45)*(1-yum_(t, h+.3, h+.45)); kos = t > h+.35; yn = -1 if kos else 1
        with f.yer(x, 1015, 1., (.035*math.sin(t*11) if t < e0 else -.14*kos*1.)), f.yer(-x, -1015): insan(f, x, 1015-abs(yur)*(10 if not kos else 26), .95, yn, 'camsab', 'camsab', don=.6 if not L_ > .3 else .75*sa, yurur=yur*(1.6 if kos else 1.), kollar=[dict(P=[(-92, -420), (kar(-160, -170, kap), kar(-300, -350, kap)), (kar(-130-26*yur, -34, kap), kar(-200, -478, kap))], el_poz='tut' if kap < .5 else 'uzan', **({'rot': 1.15} if kap >= .5 else {})), dict(P=[(92, -420), (kar(160, 170, kap), kar(-300, -350, kap)), (kar(130+26*yur, 34, kap), kar(-200, -478, kap))], el_poz='tut' if kap < .5 else 'uzan', **({'rot': -1.15, 'ayna': -1} if kap >= .5 else {}))], kafa_=dict(sakal=.42, kas=1.*yum_(t, e0, e0+.2)+.1, bak=((.9*math.sin((t-e0)*6) if L_ > .3 else .3), .0), kirp=1. if 0 < t-a0-1.2 < .13 else 0., agiz=.5*kos))
    return dict(L=ust(f.diz(), ust(bulan(b.diz(), 1.6), bulan(a.diz(), 1.6), .3), .45, 12, 14, 16), isik=(.2*math.sin(t*.9), -.3), arka=.10, parlak=1.05, titre=5*max(0., 1-((t-h) % .42)*9) if t > h+.42 else 0.)
@bellek
def sise(i):
    c = Cam(110, 170); r = (YESIL, MAVI, NARC, MOR, SARI, R('1E7A8C'), KIRMIZI)[i % 7]; X = 55; c.konturlu(egri([(X-13, 34), (X+13, 34), (X+15, 66), (X+44, 104), (X+38, 156), (X-38, 156), (X-44, 104), (X-15, 66)], True, .8), r, 6); c.dol(egri([(X-28, 108), (X-20, 92), (X-16, 120), (X-24, 142)], True, 1.), R('FFFFFF', 90)); c.yaldizli(kutu(X-16, 12, X+16, 36, 5), w=5); c.konturlu(kutu(X-24, 108, X+24, 136, 4), AK, 3.5); c.cz(cok([(X-14, 122), (X+14, 122)], False), 3.5, uc=1, ucb=1); return c.levha()
def _sise_yeri():
    L = []; g = np.random.default_rng(12)
    for r in range(6):
        n = 17-r; [L.append((960+(j-(n-1)/2)*118, 1085-r*128, r, int(g.integers(0, 7)), float(g.uniform(-.05, .05)))) for j in sorted(range(n), key=lambda j: g.uniform(0, 1))]
    return L
SISE = _sise_yeri()
def D2(t):
    """biraz rahatsızlandı: her öksürükte ilaç şişeleri yağar, dağ olur"""
    a0 = Z['D02'][0]-.4; m = Z['D03'][0]-.1; e = Z['D04'][0]-.35; u = hat(t, a0, e); a, b, f = Cam(), Cam(), Cam(); z = 1.+.06*ss(u); OKS = (Z['D02'][0]+.02, Z['D02'][1]-.48, Z['D03'][1]+.12); inl = max((math.exp(-(t-q)*4.5) for q in OKS if t >= q), default=0.); inl2 = max(0, math.sin(t*2.6))**2
    with kam(a, 960, 520, z, .8): a.koy(oda(), -90, -60)
    with kam(b, 960, 520, z):
        b.dol(kutu(352, 130, 1568, 830), R('2A0A18')); b.allik(960, 480, 430, 'E9AE2B', 95)
        with b.icinde(kutu(352, 130, 1568, 830)):
            g = R('120610')
            with b.yer(1090, 505, 1.0, 0), b.yer(0, 330, 1., -.05-.20*inl), b.yer(0, -330): b.dol(birles(oval(0, 0, 64, 78), egri([(-50, -24), (-92, 12), (-88, 20), (-54, 26)], True, .5), egri([(-60, 22), (-84, 96), (-40, 112), (14, 60), (0, 20)], True, .8), oval(8, -64, 96, 34), oval(12, -98, 82, 30), egri([(-26, -116), (10, -172), (48, -116)], True, .7), egri([(6, 48), (96, 96), (172, 230), (190, 420), (-120, 420), (-96, 260), (-46, 130)], True, 1.)), g); b.dol(boru([(-60, 250), (-170, 200), (-118, 96+10*inl2)], [70, 54, 40]), g); b.dol(oval(-104, 80+10*inl2, 30, 26), g)
            b.dol(egri([(380, 860), (400, 720), (450, 690), (520, 730), (760, 760), (960, 730), (1240, 750), (1440, 780), (1460, 860)], True, 1.), R('2E1020'))
        with b.yer(960, 0), b.yer(-960+14*inl*math.sin(t*40), 0): perde(b, t+inl*2)
        karyola(b)
    with kam(f, 960, 540, z, 1.2):
        for i, (x, tp, s) in enumerate(((150, 'halk3', 1.15), (1780, 'halk2', 1.18))): r = (R('35608F'), MOR)[i]; y = 800-40*inl; kaftan(f, x, y+140, 420, en=(130, 220), r=r, desen=None, ic=AK, kusak=None); kafa(f, x, y+6*math.sin(t*2+i), s*.95, .75*math.sin(t*3.4+i*1.3), .05*math.sin(t*2+i), 1, tp, kas=1., bak=(.5 if x < 960 else -.5, .8*u), gul=-.8)
        n = len(SISE); hx = 960
        for k, (x, y, r, ren, ro) in enumerate(SISE):
            tk = a0+.45+(e-a0-1.1)*((k+.5)/n)**.62; v = t-tk
            if v < -.38: continue
            if v < 0: Y_ = y-(y+260)*(1-((v+.38)/.38)**2); R_ = ro+3.*v*(1 if k % 2 else -1); sq = 1.
            else: hp = 26*abs(math.sin(min(v*9, 2*math.pi)))*math.exp(-v*7); Y_ = y-hp; R_ = ro+.05*inl*math.sin(t*37+k)*min(1, v*4); sq = 1-.18*math.exp(-v*16)
            for q in f.T: q.save(); q.translate(x, Y_-9*inl*(r+1)*.35*(v > .3)); q.rotate(math.degrees(R_)); q.scale(1.38/max(.8, sq)**.5, 1.38*sq)
            f.koy(sise(ren), 0, 0, 1., mx=55, my=158)
            for q in f.T: q.restore()
        d = esnek(hat(t, m+.15, m+.6))
        if d > .02: w_ = .30*math.exp(-max(0, t-m-.45)*1.4)*math.cos((t-m-.45)*6.5); hy = kar(300, 655, d)
        if d > .02:
            with f.yer(hx, hy-160, 1., w_): el(f, 0, 150, 1.0, math.pi, 1, 'uzan', R('C9AC88'), False, 90, 6.5); desenli(f, boru([(0, -372), (6, -160), (0, 60)], [84, 104, 88]), KIRMIZI, SARI, 52, 'cicek', w=6); f.yaldizli(kutu(-50, 44, 50, 74, 5), w=5)
    return dict(L=ust(f.diz(), ust(b.diz(), bulan(a.diz(), 1.2), .5), .5, 12, 18, 20), isik=(-.25+.3*u, -.25), parlak=1.05, goz=(960, 560, 1150, .55), titre=5*inl)
TACG = [(-126, 0), (-158, -126), (-116, -88), (-98, -186), (-54, -112), (0, -244), (54, -112), (98, -186), (116, -88), (158, -126), (126, 0)]
def D4(t):
    """iyi yürekli vezir gülümser; arkasında gölgesi başka bir iş yapar"""
    a0 = Z['D04'][0]-.35; g = sz('D04', 'Dinlensin')-.55; u = yum_(t, g, g+.85); a, b, h = Cam(), Cam(), Cam(); cy = kar(420, 1010, u); z = kar(1.0, 1.22, u); ac = gir(hat(t, g-.35, g+.5)); k0 = sz('D04', 'vardı')-.1; ko = sz('D04', 'yürekli')+.25; v = yum_(t, k0, ko); ot = math.exp(-max(0, t-ko)*9)*(t > ko)
    with kam(a, 960, 500+(cy-420)*.5, z, .7): a.koy(oda(), -90, -60)
    with kam(h, 960, 500+(cy-420)*.5, z, .8):                         # gölge: tacı alır, başına koyar
        G_ = R('0A0408'); x0, y0, s = 1395, 1150, 1.13; yy = 10*math.sin(t*1.3)
        with h.yer(x0, y0+yy, s, .02*math.sin(t*1.1)):
            golge_vezir(h, 0, 0, 1., G_); tx, ty = kar(420, 6, v), kar(-330, -742+8*ot, v)-190*math.sin(v*math.pi); el_ = max(0., 1-yum_(t, ko+.15, ko+.8)); ex, ey = (tx+120, ty+20) if el_ > .99 else (kar(360, 126, el_), kar(-160, ty+20, el_))
            h.dol(cok([(tx+p, ty+q*1.02) for p, q in TACG]), G_); [h.dol(daire(tx+p, ty+q-8, 12), G_) for p, q in (TACG[1], TACG[3], TACG[5], TACG[7], TACG[9])]; h.dol(boru([(150, -380), (330, -420+120*(1-v)), (ex, ey)], [120, 88, 52]), G_); h.dol(daire(ex, ey, 34), G_)
    H_ = tuple(q*.86 for q in bulan(h.diz(), 5.))
    with kam(b, 960, cy, z):
        kaftan(b, 900, 560, 1100, en=(330, 560), r=MOR, desen=(R('9A5A92'), 120, 'baklava'), ic=R('26102A'), kusak=None, w=9); kafa(b, 900, 330, 1.75, kar(-.25, .1, ac), 0, 1, 'vezir', gul=1.6*yum_(t, sz('D04', 'iyi')-.2, sz('D04', 'iyi')+.4), kas=-.5, bak=(.1 if t < ko+.3 else kar(.1, 1., yum_(t, ko+.3, ko+.5))*(1-u), kar(.1, 1., u)), kirp=max(.2, 1. if 0 < t-a0-1.0 < .12 else 0.))
        X, Y_ = 960, 1080; w = 640*ac
        if ac > .02:
            for s_ in (1, -1): q = egri([(X, Y_-250), (X+s_*w*.5, Y_-280), (X+s_*w, Y_-250), (X+s_*w, Y_+260), (X+s_*w*.5, Y_+232), (X, Y_+262)], True, .5); b.konturlu(egri([(X, Y_-262), (X+s_*w*1.04, Y_-268), (X+s_*w*1.04, Y_+282), (X, Y_+284)], True, .2), R('7A1420'), 8); b.konturlu(q, R('F0DFB8'), 6)
            if ac > .7:
                kes = hat(t, sz('D04', 'Dinlensin')-.1, Z['D04'][1]+.2); x_ = [(X-104, X-116), (X+176, X+160)]; i = min(1, int(kes*2)); vv = min(1., kes*2-i); ex, ey = kar(*x_[i], vv), Y_-225+440*vv
                with b.icinde(kutu(X-w, Y_-290, X+w, Y_+290)):
                    with b.yer(X-560, Y_-268, .56): tablo_govde(b, t*1.6); yuz(b, 610, 420, .98, t, kirp=0., kas=1., gul=-.9, bak=(max(-1., min(1., (ex-(X-218))/160)), max(-1., min(1., (ey-(Y_-33))/200))) if kes > 0 else (0, -.6))      # kitaptaki resim parmağı izler
                for j_, (p0, p1) in enumerate(x_): vj = min(1., max(0., kes*2-j_)); [b.cz(cok([(kar(p0, p1, j/11), Y_-225+j*40), (kar(p0, p1, (j+.55)/11), Y_-225+(j+.55)*40)], False), 11, KIRMIZI, uc=1, ucb=1) for j in range(int(11.99*vj))]
                if kes > 0: kol2(b, (X+640, Y_+620), (ex+3, ey+6), .82, -.62, 'isaret', 1, (190, 150, 88), MOR, (R('9A5A92'), 90, 'baklava'), yon=1)
    return dict(L=ust(b.diz(), ust(H_, bulan(a.diz(), 1.2)), .5, 12, 18, 20), isik=(-.3+.5*u, -.2), parlak=1.05, goz=(1060, 520, 1150, .5), titre=5*ot)
def D6(t):
    """bütün şehir yıkansın: ufuktan yükselen vezir şehrin üstüne su döker, boyalar akar"""
    a0 = Z['D06'][0]-.4; e = Z['D06'][1]+.35; g = sz('D06', 'bütün')-.15; a, v_, b, f, s = Cam(), Cam(), Cam(), Cam(), Cam(); u = hat(t, a0, e); y = kar(620, 0, gir(hat(t, a0+.05, a0+1.0))); w = hat(t, g+.15, e-.15); xw = kar(330, 1640, ss(w)); z = 1.04+.05*u
    with kam(a, 960, 540, z, .3): gunduz(a, t)
    with kam(v_, 960, 540, z, .6):
        with v_.yer(0, y): kaftan(v_, 960, 470, 900, en=(420, 640), r=MOR, desen=(R('9A5A92'), 130, 'baklava'), ic=R('26102A'), kusak=None, w=9); kafa(v_, 960, 292, 1.62, .35*(xw-960)/700, 0, 1, 'vezir', gul=1.3, kas=-.5, agiz=.7*soyler(t, 'D06')*(t > g), bak=((xw-960)/800, .8))
    with kam(b, 960, 540, z): b.koy(sehir(), -560, 170)
    SB, SY = b.diz(); X, Y_ = izgara()
    if t > g:                                                          # yıkanan şehir: çizgi kalır, renk aşağı akar
        n = np.random.default_rng(6); k = np.interp(X[0], np.linspace(0, W, 130), n.uniform(.35, 1.25, 130)).astype(f32); tw = np.interp(X[0], [kar(330, 1640, ss(q))-0 for q in np.linspace(0, 1, 40)], np.linspace(g+.4, e+.05, 40)); tau = np.clip(t-tw, 0, 9).astype(f32)[None, :]; lum = SB[..., :3].max(-1); ci = np.clip((lum-.16)/.12, 0, 1); al = SB[..., 3]; yk = np.clip(tau*3.2, 0, 1)*np.ones_like(al)
        D_ = cv2.remap(SB, (X*OLC).astype(f32), ((Y_-330*tau*k[None, :])*OLC).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); Dc = np.clip((D_[..., :3].max(-1)-.2)/.1, 0, 1); iz = np.clip((k[None, :]-.55-.42*tau)*5, 0, 1)*Dc*(tau > 0)*np.clip((Y_-430)/160, 0, 1)
        ak = np.stack([.86+.05*ci, .88+.04*ci, .86+.04*ci], -1)*(ci*al)[..., None]*(.90+.10*np.clip(gurultu(9, 50), -1, 1))[..., None]; yik = SB[..., :3]*(1-ci[..., None])+ak; rgb = SB[..., :3]*(1-yk[..., None])+yik*yk[..., None]; rgb = rgb*(1-iz[..., None]*.92*al[..., None])+D_[..., :3]*(iz*.92*al)[..., None]; SB = np.dstack([rgb, al]).astype(f32); SY = SY*(1-.35*yk[..., None])
    with kam(f, 960, 540, z):                                          # tas, su
        yt = 300+y; ro = 1.15*yum_(t, g-.05, g+.3)*(1-yum_(t, e-.25, e)); 
        if t > g+.12:
            pr = hat(t, g+.12, g+.42); q = egri([(xw+96, yt+36), (xw+72, yt+210), (xw+20, yt+470), (xw-60, 1120), (xw+290, 1120), (xw+225, yt+470), (xw+176, yt+210), (xw+142, yt+44)], True, .9); q = kesis(q, kutu(0, 0, W+200, yt+40+900*pr)); f.dol(q, skia.Color(150, 205, 225, 205)); f.cz(q, 6, R('2A6E92')); [f.cz(egri([(xw+104+i*9, yt+70), (xw+80+i*26+7*math.sin(t*20+i), yt+360), (xw-20+i*62, yt+min(860, 900*pr))], False, 1.), 6, AK, uc=.2, ucb=.2) for i in range(5)]
            if pr >= 1: [f.konturlu(daire(xw+110+(i-7)*34+14*math.sin(t*9+i*2), 1000-abs(math.sin(t*7+i*1.7))*(110-abs(i-7)*9), 13+(i*5 % 9)), R('CDE8F0'), 4) for i in range(15)]
        om = kar(640, 1290, yum_(xw, 560, 1300)); kolu(f, [(om, 640+y), (kar(om, xw+110, .5)+kar(90, 170, hat(xw, 330, 1640)), 600+y), (xw+110, yt+10)], (230, 190, 120), MOR, (R('9A5A92'), 100, 'baklava'), ALTIN, 'tut', 1.05, False); tas_(f, xw+40, yt-6, 1.7, GUMUS, 0. if t > g+.5 else 1., ro)
    bh = .75*hat(t, e-1.4, e+.1); L = ust(f.diz(), ust((SB, SY), ust(v_.diz(), bulan(a.diz(), 1.2), .35, 10, 12, 18), .4, 8, -6, 16), .45, 12, 14, 16)
    return dict(L=ust(buhar(t, .10+bh, 61, 100), L), isik=(.2*math.sin(t), -.35), parlak=1.15, arka=.06, titre=3*(g+.4 < t < e))
