"""G: ikinci gece. Tüccarın bir yılı, üç ihtiyar, kılıcın hurma dalına dönmesi, gölgenin bize bağlanması."""
from sahne import *; from donus import *; import s_ef
G1, G2, G3, G4, G5, G6, G7, G8, G9 = [Z[f'G0{i}'][0] for i in range(1, 10)]; GS = AN['Gson']; YL = sz('G02', 'yıl'); SON2 = sz('G02', 'sonra'); KOL2 = sz('G02', 'Kolunun'); IHT_ = sz('G03', 'üç'); DEM = sz('G03', 'demişler'); IND = sz('G04', 'indirmiş'); OLD = sz('G05', 'öldürecek'); VZG = sz('G05', 'vazgeçen'); BLK_ = sz('G07', 'balıkçının')
TUC = dict(kaf=(AMB, SARI), ic=MERC, baslik=(LACI, TURK), kus=NARC); YV = 84.; BY = 1.22
def _yuru(t, a, b, x0, x1): u = np.clip((t-a)/(b-a), 0, 1); return kar(x0, x1, u), (1. if 0 < u < 1 else 0.)
SRT = [(TURK, LACI, AK), (R('f6c65a'), R('8a3a12'), R('c4d8e0')), (R('d98ac0'), R('5d2a4a'), R('a9b6ea'))]                                   # şeridin rengi, kenarı, üstünde yürüyen hayvan
def serit(p, x, y, B, t, i, u0, u1, w=21.):
    """ihtiyarın hikâyesi: ağzından çıkan renkli kuşak cinin bileğine gider; üstünde o hikâyenin hayvanı yürür (ceylan, köpek, katır)"""
    h = (250, 286, 322)[i]; K = [(x, y), (x-22, y+14), (kar(x-22, B[0], .20), h-8+10*math.sin(t*1.5+i)), (kar(x-22, B[0], .45), h-16+13*math.sin(t*1.3+i+1)), (kar(x-22, B[0], .72), h-22+11*math.sin(t*1.4+i+2)), (B[0]+40, B[1]-8+i*9), (B[0]+4, B[1]-10+i*10)]; m = skia.PathMeasure(egri(K), False); L = m.getLength(); q = [(o.x(), o.y()) for o in (m.getPosTan(L*kar(u0, u1, j/60))[0] for j in range(61))]; r0, r1, r2 = SRT[i]
    if u1-u0 < .02: return
    p.cz(q, w+6, r1, .10, .5); p.cz(q, w, r0, .10, .5); [p.dol(egri([(a, b+5.5), (a+7, b), (a, b-5.5), (a-7, b)], True, .1), r1, .8) for a, b in q[4::5]]
    v = np.clip((t-SOZ[i]-.5)/5.0, 0, 1)*.80; o = m.getPosTan(L*v)[0]; g = ss((v-.05)/.06)*(1-ss((v-.70)/.07))*(1-ss((u0-v+.05)/.05)); g > .01 and v < u1-.02 and hayvan(p, o.x(), o.y()+w*.42, 1.9, i, t, g, -1, r2)
SOZ = [sz('G03', 'hikâye')-.75+.55*i for i in range(3)]; MS0, MS1 = G3-.55, G3+.50; DD0, DD1 = IND+.36, IND+1.46; SH0, SH1 = sz('G05', 'Şehrazat')-.45, sz('G05', 'Şehrazat')+.65; KG = []; TX, TS = -262., 1.22; H0 = GS-.95; CNX, CNV = -8., YV-24
_KOLT = [(20, 62), (34, 44), (10, 52)]
def _tuc_ayak(p, t): adam(p, -84, YV, BY, 1, t, 0, 0., rk=TUC, baslik='kulah', kefen=True, bas_eg=-.12, goz=.7)
def _tuc_otur(p, t, kork=.55, al=1.): tuccar(p, TX, YV, TS, kork, 0, t, 1, False, _KOLT, True, al)
_VG = {}
def _hz(ad, f, **k):
    if ad not in _VG: a = levha(f); _VG[ad] = (a, kontur(a, **k))
    return _VG[ad]
def kin_yaprak(T, u, sol, t, y=0., isik=1.):
    """kınımızdan süren hurma yaprakları; sol: kuruyup düşme. Masal bitince dökülürler"""
    n = 13; r = np.random.default_rng(21).uniform(0, 1, (n, 4)); Y = 980+y; Lx = lambda q, a, b: skia.Color(*(int(kar((int(a) >> j) & 255, (int(b) >> j) & 255, q)) for j in (16, 8, 0)))
    if u <= 0: return
    X = np.linspace(400, 985, 30)[:max(2, int(30*ss(u*1.3)))]; so_ = ss(sol*1.6); T.cz([(x, Y+3+7*math.sin(x*.03)) for x in X], 9, Lx(so_, YESK, R('5a4326')), .9, .3, .5*isik, .5, al=1-ss((sol-.75)/.25))
    for i in range(n):
        x = 408+i*47+14*(r[i, 0]-.5); g = ss((u*1.5-(x-400)/585*.8)/.55); w = np.clip(sol*2.1-r[i, 1]*1.0, 0, 1); d = np.clip((sol-.30-r[i, 1]*.38)/.32, 0, 1)
        if g <= .02 or d >= 1: continue
        b = (124+62*r[i, 2])*g; a_ = (-.62+1.24*(i % 2))*(.6+.5*r[i, 3])+.06*math.sin(t*1.7+i)+1.1*w*(.5-(i % 2))*-1+d*3*(r[i, 0]-.5)
        with T.yer(x+60*d*(r[i, 2]-.5), Y+3+7*math.sin(x*.03)+230*d*d, 1, a_):
            e = 23*(1-.45*w); q = egri([(0, 0), (-e, -b*.35), (-e*.75, -b*.72), (0, -b), (e*.75, -b*.72), (e, -b*.35)], True, .5); T.dol(q, ((0, 0), (0, -b), Lx(w, YESK, R('4a2f18')), Lx(w, YES, R('a06a2c'))), ((0, 0), (0, -b), .45*isik, .95*isik), .6); T.cz([(0, -4), (1.5, -b*.5), (0, -b*.92)], 3, Lx(w, R('2f5a26'), R('3a2412')), .8, .2, .4*isik, .4)
def G(t):
    global KG
    gu = max(.30*ss((t-G6-1.6)/2.5), .96*sabah(t, G9-.5, 1.3)); L = ss((t-G8)/1.4)*(1-ss((t-G9+.4)/.7))
    KG = KG or [(G1-1.2, dict(pitch=5, f=1.02, dz=-40, yaw=0)), (G1+1.2, dict(pitch=3.5, f=.94, dz=-60)), (G2-.2, dict(f=.96)), (G2+1.0, dict(pitch=9.5, f=1.10, dz=-20, yaw=2)), (YL, dict(yaw=0, f=1.12)), (SON2, dict(yaw=-1, f=1.16)), (KOL2-.2, dict(yaw=-4, f=1.22)), (KOL2+1.0, dict(pitch=9, yaw=-9, f=1.72)), (MS0-.1, dict(f=1.78)), (G3+1.1, dict(pitch=14.2, yaw=-1, f=.85, dz=-100)), (DEM-.3, dict(yaw=1, f=.88)), (DEM+1.4, dict(pitch=14.5, yaw=5, f=1.02, dz=-90)), (G4-.9, dict(pitch=16., yaw=4, f=1.08)), (G4+.35, dict(pitch=21.5, yaw=0, f=1.36, dz=-70)), (IND-1.05, dict(f=1.42)), (IND-.05, dict(pitch=15.5, f=.86, dz=-100)), (IND+1.2, dict(pitch=12.5, f=.92, yaw=-1)), (G5+.2, dict(pitch=10.5, f=.98)), (G5+1.9, dict(pitch=1.5, f=.98, dz=-50, yaw=0)), (VZG, dict(pitch=-3, f=1.08, dz=-18)), (G6-.2, dict(pitch=-6, f=1.24, dz=4)), (G6+1.4, dict(pitch=-11, f=1.16)), (G7-.4, dict(pitch=-11, f=1.20)), (G7+.7, dict(pitch=-1., f=1.04, dz=-8)), (G7+4., dict(f=1.14)), (G8+1.3, dict(pitch=-6, f=1.42, dz=26)), (G9-.5, dict(f=1.48, dz=28)), (G9+.7, dict(pitch=-7, f=1.12, dz=0)), (GS+.4, dict(pitch=-6, f=1.08))]
    k = kam(t, KG); p = Perde(); T = Tuval(); ben = ust = res = None; f = lambda a, b, s=.5: ss((t-a)/s)*(1-ss((t-b)/s)); top = None; Lv = None; S_ = []; OR = (YL+KOL2)/2; kw = ss((t-MS0)/1.5)
    if t < G6+2.6:
        son = 1-ss((t-SH1-.2)/.9); yol(p, -395, 395, YV, son); m = 4*ss((t-YL)/(KOL2-YL+.2)); Sx = 1080*(ss((t-YL+.3)/(OR-YL+.3))-ss((t-OR)/(KOL2-OR+.1)))
        for j in (-2, -1, 0):                                             # ağaçlar yürüyenin yanından akar; sonuncusu cinin ağacıdır, dalı kılıçta
            x = 78+Sx+j*540 if t < MS0-.1 else kar(78, -345, kw)
            if (j == 0 or t < MS0-.1) and -520 < x < 520: agac(p, x, YV, kar(1.5, 1.35, kw), t+j*(t < MS0), 1., m, 6 if t < DD1 else None)
        kis = max(0., 1-abs(m-2)/.8)*(t < KOL2+1)
        if kis > 0:
            for i in range(70): x = -390+(i*97.3 % 780)+10*math.sin(t*1.3+i); y = YV+((i*53.7-t*46) % 262); p.dol(elips(x, y, 1.8+i % 3*.6), AK, .85*kis)
        elif .4 < m < 1.9:
            for i in range(16): y = (i*37.7-t*60) % 200; x = 40+i*11-60+14*math.sin(t*2+i); p.dol(elips(x, YV+y, 5, 2.4), R('e08a34'), .8)
    if t < MS0+.02:                                                       # izin ister; bir yıl gider, döner; koluna yağan kar kefen olur
        c = 1-ss((t-YL-.2)/1.3); al_ = ss((t-G2+.8)/.8)
        if al_ > 0 and c > 0:
            with p.yer(258, YV-6, .50): cin(p, 0, t, min(1., al_)*c, 0., .4, (-1., -.6), al=1., keyif=.3, v=0.)
        if t < YL-.3: x, y = -128, 0.; ay = 1; eg = -.10*ss((t-G2-.6)/.6)*(1-ss((t-YL+1.)/.5))
        else: x, y, ay, eg = kar(-128, -84, ss((t-OR)/1.5)), 1. if t < KOL2+.1 else 0., -1 if t < OR else 1, 0.
        KF = OR+1.05; adam(p, x, YV, BY, ay, t, y*1.25, eg, rk=TUC, baslik='kulah', kefen=t > KF, kol1=[(16, 118), (30, 98), (12, 92)] if t < YL-.3 else None, bas_eg=-.12*ss((t-KOL2)/.5), goz=.7 if t > KOL2 else 1.)
        for i in range(90):
            u = (t-OR+.1-.55*(i*.618 % 1))/.9
            if 0 < u < 1: v = ss(u); X0_, Y0_ = -390+(i*97.3 % 780), YV+60+(i*53.7 % 200); p.dol(elips(kar(X0_, x-22+(i % 9)*5-14, v), kar(Y0_, YV+BY*94+(i % 5)*5, v)+30*math.sin(math.pi*v)*math.sin(i), 2.2+i % 3*.7), AK, min(1, u*6))
        gz = math.exp(-((t-KF)/.16)**2); gz > .02 and p.dol(elips(x-20, YV+BY*98, 44, 24), AK, .9*gz, 9)
        if t < G1+3.2: top = p
    elif t < G5+4.6:                                                      # üç ihtiyar
        ke = max(.35*ss((t-SOZ[1])/3.), ss((t-G4)/2.)); kl = 1-ss((t-IND+.62)/.9); aln = 1-ss((t-OLD-.1)/1.5); dig = 1-ss((t-SH0-.3)/1.2); bagli = ss((t-SOZ[0]-1.6)/1.2)*(1-ss((t-IND+.75)/.6)); bi = .72+.28*ss(ss((t-SOZ[0]-1.4)/1.)+ke*ss((t-G4)/.5)); hz = t < DD0
        cin(p, CNX, t, ss((t-MS0-.25)/1.7), kl if hz else 0., 1-.9*ke, (kar(-.9, .9, ss((t-IHT_-.4)/.8)*(1-ss((t-G4-1.)/1.))), -.7), aln, ke, 1. if hz else 0., CNV, None, bi, 1. if hz else 0.) if aln > .01 else None
        hx, hy = CNX+kar(-244, -262, bi), YV-78+kar(172, 288, bi)+34
        if dig > .01:
            with p.kat(dig):
                for i in (2, 1, 0):
                    x1 = (118, 226, 330)[i]; (x, y) = _yuru(t, IHT_-.6+.35*i, IHT_+2.6+.35*i, x1+330, x1); s = (1.12, 1.2, 1.08)[i]; ko = ss((t-SOZ[i]+.3)/.5); kn = 1-ss((t-IND)/.8)
                    K1 = [kr([(16, 118), (31, 94), (30, 72)], [(16, 118), (40, 112), (52, 132+4*math.sin(t*3))], ko*kn), None, kr([(16, 118), (31, 94), (30, 72)], [(16, 118), (28, 100), (10, 104)], ko)][i]; K2 = [None, kr([(-16, 118), (-31, 92), (-22, 70)], [(-16, 118), (-40, 116), (-46, 142+3*math.sin(t*2.6))], ko*kn), kr([(-16, 118), (-31, 92), (-22, 70)], [(-14, 118), (0, 96), (12, 98)], ko)][i]
                    adam(p, x, YV, s, -1, t+i*1.3, y, .05*(i-1), rk=IHT[i], sakal='uzun', baslik=('sarik', 'kavuk', 'bere')[i], degnek=i == 1, agiz=.6*abs(math.sin(t*6+i*2))*ko*(t < Z['G03'][1]+.2), goz=1., bas_eg=.10*ko, kol1=K1, kol2=K2, al=ss((402-x)/66))                    # duvarın kenarında kesilmesin, ışıktan belirsin
                for i in (2, 1, 0): s = (1.12, 1.2, 1.08)[i]; t > SOZ[i] and serit(p, (118, 226, 330)[i]-9*s, YV+s*139, (hx, hy), t, i, ss((t-IND+1.35-.10*i)/.95), ss((t-SOZ[i])/1.5))
                bagli > .02 and [p.cz([(hx+27*math.cos(b), hy-10+i*12+7*math.sin(b)) for b in np.linspace(-.4, math.pi*2*bagli-.4, 24)], 10, SRT[i][0], .9, .9) for i in range(3)]
        if t >= MS1: _tuc_otur(p, t, .55*(1-ss((t-IHT_-1)/1.5)), 1-ss((t-SH0)/.6))
        Lv = p.al()
        if t < MS1: u = (t-MS0)/(MS1-MS0); r = morf(*_hz('ay', lambda q: _tuc_ayak(q, MS0)), *_hz('ot', lambda q: _tuc_otur(q, MS1)), ss(u), .3, .35); Lv = ustune(Lv, r); S_.append((r[2], u, 420))
        if DD0 <= t < DD1:                                                # kılıç dala döner, ağacına geri takılır
            u = (t-DD0)/(DD1-DD0); r = morf(*_hz('pl', lambda q: pala(q, CNX, 0., CNV)), *_hz('dl', lambda q: dal(q, -345, YV, 1.35, DD1, 6)), ss(u), .35, .4); Lv = ustune(Lv, r); S_.append((r[2], u, 420))
        for M, u, n in S_: ben = topla_isik(ben, savrul(k, M, Lv.shape[1]/800., u, t, n))
    doc = t < G6+2.6; BL0, BL1 = BLK_-.05, G8-.35; ba = np.clip((t-BL0)/(BL1-BL0), 0, 1)
    fx, fy = kar(100, 236, ba), 146+76*4*ba*(1-ba)
    if 0 < ba < 1:                                                        # çeliğin parıltısı balık olur, sıçrar, dalar
        doc = True; [p.dol(elips(fx-14*i*.9, fy-(3+i*5)*(1-2*ba)*2, 4.4-.35*i), AK, max(0, .8-.08*i)*min(1, ba*6)*(1-ss((ba-.86)/.14))) for i in range(9)]
        with p.yer(fx, fy, 1.7, kar(.9, -1.0, ba)): balik(p, 0, 0, 1., t, min(1, ba*8, (1-ba)*7))
        for a, b in ((ba, 108), (ba-.80, 238)): a > 0 and [p.dol(elips(b+q*math.cos(i*.9), 146+q*.35*math.sin(i*.9)+18*a, 3.6), AK, max(0., 1-a*(1 if b < 200 else 5))*.9) for i in range(7) for q in (16+90*a*(1 if b < 200 else 4),)]
    if doc: res = dusur(k, p if Lv is None else Lv)
    if doc and OLD+.1 < t < G6+2.6: res = un(res, ss((t-OLD-.2)/1.7))        # masal biter: geride kalan ağaç un gibi dağılır
    if top is not None: res = res*ss(((t-G1+.7)/2.2-.6)/.4)
    # cinin iki elinden akan kızıl ışık: duvar, zemin, bizim iki elimiz
    par = ss((t-OLD-.55)/.7)*(1-.85*ss((t-VZG+.2)/1.3))*(1-ss((t-G6)/.8)); ak = (t-OLD+.35)/1.35
    if 0 < ak < 2.2:
        n = 90; q = np.arange(n)/(n-1); g = np.clip((ak-q)/.16, 0, 1)*np.clip((q-(ak-1.05))/.35, 0, 1); s, c = _yuzey(); r = np.random.default_rng(12).uniform(0, 1, (70, 4))
        for d, (u0, v0) in ((-1, (CNX-262, 300.)), (1, (CNX+262, 300.))):
            A, C_ = k.pr([duvar([u0, v0])[0]])[0, :2], np.array((960+d*800., 985.)); b1, b2 = np.array((A[0]+d*30, kar(A[1], C_[1], .62))), np.array((960+d*560., kar(A[1], C_[1], .93))); yol_ = lambda q: (lambda s_: (1-s_)**3*A+3*(1-s_)**2*s_*b1+3*(1-s_)*s_**2*b2+s_**3*C_)(np.atleast_1d(q)[:, None])
            for h in range(5):                                            # beş ince alev ipliği, birbirine dolanarak iner
                P = yol_(q); a = q*(7+h*1.3)-t*(3.4+.5*h)+h*1.9; P[:, 0] += (16+44*q)*np.sin(a)*np.sin(np.pi*np.clip(q, 0, 1))**.7; P[:, 1] += 9*np.cos(a*1.3)*np.sin(np.pi*q)
                for m in range(n-1): g[m] > .02 and c.drawLine(*map(float, P[m]), *map(float, P[m+1]), skia.Paint(AntiAlias=True, StrokeCap=skia.Paint.kRound_Cap, StrokeWidth=float((2.2+1.3*(h % 3))*(.5+1.1*math.sin(math.pi*min(1, q[m]+.08)))), Color4f=skia.Color4f(1., (.34, .52, .24, .66, .42)[h], (.08, .16, .05, .26, .12)[h], float(g[m]*(.95, .7, .8, .6, .9)[h]))))
            u = (r[:, 0]+t*(.35+.4*r[:, 1])) % 1.; P = yol_(u); gg = np.clip((ak-u)/.16, 0, 1)*np.clip((u-(ak-1.05))/.35, 0, 1); [gg[m] > .05 and c.drawCircle(float(P[m, 0]+(r[m, 2]-.5)*150*u[m]), float(P[m, 1]+(r[m, 3]-.5)*70), 1.6+2.*float(r[m, 1]), skia.Paint(AntiAlias=True, Color4f=skia.Color4f(1., .62, .24, float(gg[m])))) for m in range(70)]
        I_ = _dizi(s); ust = I_*1.1+yay_buyuk(I_, 10)*.9+yay_buyuk(I_, 46)*.8
    # kadın
    cz = ss((t-SH1+.35)/.7); kad = max(cz, (1-ss((t-G2+.1)/.7))*(t < G5)); kd = dict(kas=.7*f(G7+.2, G8+1.5)+.15, gul=.12+.35*f(BLK_, G9)+.25*ss((t-G9)/1.), bak=(0, 0))
    if kad > .01:
        x, y, s = kadin(T, k, t, isik=1.25*kad, Y=SY-(70*(1-kad) if t < G5 else 0), **kd); h = f(G1-.5, G2-.2, .7); h2 = f(BLK_-.75, G8-.1, .6)
        if h > .02 and t < G2+1: el(T, x+335*s, y+kar(620, 0, h)*s, 1.2*s, rot=.40+.05*math.sin(t*2), poz='yassi', yen=SEH_R['kaf'], isik=1.3)
        if h2 > .02: el(T, x+335*s, y+kar(620, 20, h2)*s, 1.2*s, rot=.42, poz='acik', yen=SEH_R['kaf'], isik=1.3)
    if SH0 < t < SH1+.8:                                                  # tüccarın çizgisi kopar, anlatanın çizgisi olur
        TK = Tuval(); kadin(TK, k, t, **kd); P1 = tkontur(TK.al(), 420)/OLC; P0 = k.pr(duvar(cm(kontur(_hz('ot2', lambda q: _tuc_otur(q, SH0, 0.))[0], 420), _VG['ot2'][0].shape[1]/800.))[0])[:, :2]; P1 = hizala(P0, P1); w = np.clip((t-SH0)/(SH1-SH0)*1.35-.35*(.5+.5*np.cos(np.arange(420)/420*6.283)), 0, 1); w = (w*w*(3-2*w))[:, None]; P = P0*(1-w)+P1*w; gz = ss((t-SH0)/.25)*(1-ss((t-SH1+.18)/.34)); I_ = ekran_cizgi(P, 5, (1., .66, .30), gz, 12, 1.1); r = np.random.default_rng(8).uniform(0, 1, (120, 3)); Q = P[(r[:, 0]*419).astype(int)]+np.stack([np.cos(r[:, 1]*6.28+t*2), np.sin(r[:, 1]*6.28+t*2)], -1)*46*np.sin(np.pi*w[(r[:, 0]*419).astype(int)])*r[:, 2:]; I_ = I_+ekran_benek(Q, 2.4, gz*.7, (1., .58, .24)); ust = I_ if ust is None else ust+I_
    if t > G9-.5: kardes(T, k, t, X=DX+22, Y=DY-22*(1-ss((t-G9+.4)/.9)), Z_=DZ_+34, gul=.4, isik=1.)
    cik = 96*ss((t-G6-1.1)/1.2)*(1-ss((t-BLK_+.42)/.5)); br = ss((t-G9-.1)/.8); yy = 28-150*f(VZG-.35, BLK_-.1, .9); w0 = 1-ss((t-s_ef.KZ1-.1)/.5)
    if br < 1: eller(T, t, y=yy, cik=cik, it=30*ss((t-G6-1.)/.8)*(1-ss((t-BLK_+.5)/.6)), par=par, isik=kar(.62, 1, kad), nesne=True) if br <= 0 else (kilic(T, y=yy+3.2*math.sin(t*1.35)+1.6*math.sin(t*.7), x=1.5*math.sin(t*.9)), eller(T, t, y=yy+330*br, nesne=False))
    elif br >= 1: kilic(T, y=28+3.2*math.sin(t*1.35)+1.6*math.sin(t*.7), x=1.5*math.sin(t*.9))
    if VZG-.4 < t < G6+2.6: kin_yaprak(T, np.clip((t-VZG+.35)/1.7, 0, 1), np.clip((t-sz('G06', 'masal')+.1)/1.9, 0, 1), t, yy, 1.)
    bo = ss((t-G9-.65)/.7)
    if bo > 0: eller(T, t, 'bos', y=kar(330, 40, bo))
    if BLK_-.42 < t < BLK_+.30:                                           # çelikten kopan parıltı duvardaki balığa uçar
        r = np.random.default_rng(4).uniform(0, 1, (170, 4)); A = np.stack([KLC+2+92*r[:, 0], 990+yy+26*r[:, 1]], -1); B_ = k.pr(duvar(np.stack([106+52*np.sqrt(r[:, 2])*np.cos(6.283*r[:, 3]), 146+17*np.sqrt(r[:, 2])*np.sin(6.283*r[:, 3])], -1))[0])[:, :2]; w = np.clip((t-BLK_+.42)/.55*1.35-r[:, 0]*.35, 0, 1); w = (w*w*(3-2*w))[:, None]; P = A*(1-w)+B_*w+np.stack([90*np.sin(np.pi*w[:, 0])*(r[:, 1]-.2), -80*np.sin(np.pi*w[:, 0])*r[:, 3]], -1); I_ = ekran_benek(P, 3.2, 1-ss((t-BLK_-.1)/.2), (1., .86, .62)); I_ = I_*2.2+yay_buyuk(I_, 12)*1.8; ust = I_ if ust is None else ust+I_
    b0 = topla(k, 'G', top, (t-G1+.4)/1.9, t) if top is not None and t > G1-.2 else bosta(k, t, ss((t-VZG)/1.8)*(1-gu)*(1-.5*(0 < ba < 1))) if t > VZG else None
    ben = topla_isik(ben, b0); im = kare_(k, T, t, res, ben, .85, gu, ust=ust)
    if w0 > 0:                                                            # bez geceye karışır; eller yerinde
        TE = Tuval(); eller(TE, t, y=yy); m = TE.al()[0][..., 3:4].astype(f32)/255; im = np.clip(im+s_ef.bez_isik(t).astype(f32)*(1-m), 0, 255).astype(np.uint8)
    return im
