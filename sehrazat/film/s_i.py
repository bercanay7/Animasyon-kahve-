"""I: kitap, kutu, iç içe oda, filmin kendi kareleri, telefon."""
from sahne import *; from donus import *; import s_ab, s_cd, s_ef, s_g, s_h
I1, I2, I3, I4, I5, I6, I7, I8, I9, I10 = [Z[f'I{i:02d}'][0] for i in range(1, 11)]; IS = AN['Ison']; SOY = sz('I01', 'söylemiyor'); KES = sz('I01', 'kesiliyor'); YAN = sz('I02', 'Yanlış'); CIK = sz('I02', 'çıkmış')
RU, RV, RW = 172., 202., 368.; RH = RW*9/16                               # duvardaki iç odanın yeri (cm)
IB0, IB1, IK0, IK1, IO = I1+.95, I1+2.0, I2-.40, I2+.75, I4-.2; ELA, ELB = sz('I05', 'Ben'), sz('I05', 'tanıyorum'); DAL, NOK = I6-.1, sz('I06', 'hikâyem')-.5; SEH3 = sz('I03', 'Şehrazat')
KIZ4 = sz('I04', 'gece'); MSL = sz('I04', 'masal'); KIZL = [sz('I04', 'akşam')-.1, sz('I04', 'evlenir')-.1, sz('I04', 'olunca')-.25, sz('I04', 'öldürtürmüş')-.1]
KO = [(IO-1.3, dict(pitch=1., yaw=7.5, f=1.0, dz=-10)), (I4+.2, dict(yaw=8., f=1.05)), (I4+2.0, dict(pitch=2.6, yaw=10.5, f=1.32)), (KIZ4+.2, dict(f=1.38)), (MSL+1.2, dict(pitch=1.6, yaw=9, f=1.14)), (I5+.4, dict(pitch=1., yaw=8.5, f=1.08)), (NOK, dict(yaw=8, f=1.10)), (NOK+1.9, dict(pitch=-3.5, yaw=-1, f=1.62, dz=16)), (I7+1.4, dict(f=1.78, dz=20)), (I8+1, dict(f=1.82)), (sz('I09', 'Sen')-.6, dict(pitch=-4, f=1.34, dz=10)), (I10-1.4, dict(f=1.46, dz=14)), (I10+.4, dict(pitch=-3.2, f=1.22, dz=8, yaw=0))]
KA = [(HS_, d) for HS_, d in ((B['I']-1., dict(pitch=9.5, f=1.02, dz=-40, yaw=0)), (IB0, dict(f=1.06)), (IB1+.1, dict(pitch=9, f=1.0, dz=-20)), (SOY, dict(pitch=9.5, f=1.1)), (SOY+1.2, dict(pitch=9, f=1.22, yaw=-3)), (KES, dict(pitch=6.5, f=1.75, yaw=-6.5)), (IK0, dict(f=1.82)), (IK1, dict(pitch=9, f=1.0, yaw=0)), (YAN-.2, dict(pitch=8, f=1.08)), (YAN+.6, dict(pitch=4.6, f=1.5)), (CIK-.3, dict(f=1.5)), (CIK+.8, dict(pitch=10.5, f=1.0)), (I3+.3, dict(pitch=9.5, f=1.0)))]+KO
def _oda_kam(t): return kam(t, KA, .6)
def _kitap(p, t, al=1.):
    ce = 2.4*(min(t, SOY+.6)-IB1); so = ss((t-SOY-.7)/.3)*np.clip((t-SOY-.7)/(KES+.1-SOY-.7), 0, 1); kitap(p, 0, 212, 1.55, t, ce if t > IB1 else 0., max(.001, so) if t > SOY+.6 else 0., al)
def _kadin_i(T, k, t, Y=SY, **q): return kadin(T, k, t, Y=Y, kirp=0. if NOK < t < I8 or t > I9 else kirpma(t), gul=.08+.22*ss((t-sz('I09', 'Sen'))/2.), agiz=konus(t), don=kar(.30, .04, ss((t-NOK)/1.5))+.02*math.sin(t*.5), bak=(0, 0), **q)
def _d(t): return max(math.sin(math.pi*np.clip((t-ELA-.1)/1.2, 0, 1)), math.sin(math.pi*np.clip((t-ELB+.1)/1.1, 0, 1)))
KLG = I4-.30                                                           # "Bir kral varmış": masal kılıcı geri getirir
def _el(T, t, y=26., isik=1.):
    """kitap ve kutu boyunca eller boş (kral kılıcı bırakmıştı); masal başlayınca yumruklar kılıçla kalkar"""
    b = ss((t-KLG)/.50); b < 1 and eller(T, t, 'bos', y=kar(40, 400, b)+330*(1-ss((t-B['I']-.15)/.8)), isik=isik); t > KLG+.12 and eller(T, t, y=y+360*(1-ss((t-KLG-.12)/.62)), x=0, isik=isik)
def I_a(t):
    """son pencere kitap olur, kitap kutu, son yaprak iç içe odanın duvarı"""
    k = _oda_kam(t); p = Perde(); f = lambda a, b, s=.5: ss((t-a)/s)*(1-ss((t-b)/s)); Lv = ben = None; T = Tuval(); oda_ = ss((t-I3-.35)/1.2)
    b = ss((t-IK0-.2)/.8)*(1-ss((t-I3-.35)/1.1))
    if b > 0: s_cd.raf(p, t, .34*b, 0.)
    if t < IB0: s_cd._pen_d(p, t)
    elif t < IB1: pass
    elif t < IK0:
        _kitap(p, t); t > KES and p.dol(elips(1.55*(-14-100*.46-9), 212+1.55*(-18), 3.2), MERC, .5+.5*math.sin((t-KES)*7))
    elif t >= IK1 and b > 0: kutu(p, 0, 160, 1.25, ss((t-CIK+.35)/.7), b, ss((t-YAN-.05)/.4))
    for a, c, A, B_ in ((IB0, IB1, ('pn', lambda q: s_cd._pen_d(q, IB0)), ('kt', lambda q: _kitap(q, IB1))), (IK0, IK1, ('k2', lambda q: _kitap(q, IK0)), ('ku', lambda q: kutu(q, 0, 160, 1.25, 0., 1., 0.)))):
        if a <= t < c: u = (t-a)/(c-a); r = morf(*s_g._hz(*A), *s_g._hz(*B_), ss(u), .3, .35); Lv = ustune(p.al(), r); ben = savrul(k, r[2], Lv.shape[1]/800., u, t, 420)
    if t > CIK-.2:                                                        # yapraklar savrulur, sıraya girer; sonuncusu iç odanın yeri olur
        n = 14
        for i in range(n):
            u = np.clip((t-CIK-i*.07)/1.25, 0, 1)
            if u <= 0: continue
            w = ss(u); hx, hy = -306+(i % 7)*102, 300-(i//7)*112; r = np.random.default_rng(i); th = r.uniform(0, 6.28); sw = math.sin(math.pi*w); x = kar(r.uniform(-50, 50), hx, w)+150*sw*math.cos(th+w*5); y = kar(236, hy, w)+90*sw*math.sin(th*1.7+w*4)+3*math.sin(t*1.5+i)
            if i < n-1: al = 1-ss((t-I3-.30)/.7); al > 0 and yaprak(p, x, y, 1., (r.uniform(-2, 2))*(1-w)+.04*math.sin(t+i), al, i, 1.2*sw); continue
            v = ss((t-I3-.25)/1.75)
            if v <= 0: yaprak(p, x, y, 1., (r.uniform(-2, 2))*(1-w)+.04*math.sin(t+i), 1., i, 1.2*sw)
            else: _sayfa(p, x, y, v, t, i)
    if oda_ > 0: _kadin_i(T, k, t, SY-150*(1-oda_), isik=1.25*ss((t-I3-.4)/.9)); ben = topla_isik(ben, bosta(k, t, .55*ss((t-I3-.9)/1.1)))
    _el(T, t, isik=kar(.75, 1., oda_)); return kare_(k, T, t, dusur(k, p if Lv is None else Lv), ben, kar(.4, .9, oda_))
def _sayfa(p, x, y, v, t, i):
    """son yaprak büyür, yatar, duvarda boş bir ışık dörtgeni olur"""
    a, b, X, Y = kar(35, RW/2, v), kar(47.5, RH/2, v), kar(x, RU, v), kar(y, RV, v); s_ = math.sin(math.pi*v); K = [(X-a-6*s_, Y-b), (X+a, Y-b+5*s_), (X+a+6*s_, Y+b), (X-a, Y+b-5*s_)]; p.dol(cok(K), ((X-a, 0), (X+a, 10), SARI, AK)); so = 1-ss((v-.45)/.5)
    for j in range(6): so > .02 and satir(p, X-a*.7, X+a*.7, Y+b*(.70-j*.26), kar(2.8, 7, v), .85*so, i*7+j)
# ---------------------------------------------------------------- iç içe oda
def _oda_yalin(t, el=True, isik=1.):
    k = _oda_kam(t); T = Tuval(); _kadin_i(T, k, t)
    if el: _el(T, t, 26-120*_d(t))
    return k, birles(k, T, bosta(k, t, .55 if t < NOK+.5 else 1.), None, .9*isik, t=t)
_KR = [dict(SEH_R, kaf=R(a), kafk=R(b), orta=R(c), ortk=R(d)) for a, b, c, d in (('9a2f28', '5a1614', 'd8a04a', '7a4a14'), ('4f7a3c', '2a4422', 'c9b48a', '6a5a3a'), ('6a4a90', '36254e', 'b06a8a', '5a2f48'), ('a8752a', '5f3d12', '8a3a2e', '4a1a16'))]
def _ic_oda(t, k):
    """duvardaki oda söz söz kurulur: önce yalnız eller; gelip sönen kızlar; sonra Şehrazat; en son duvarına ışık vurur"""
    T = Tuval(); g = 0.
    for i, a in enumerate(KIZL):
        u = (t-a)/.92
        if 0 < u < 1: y = ss(u/.35); sn = ss((u-.62)/.34); kadin(T, k, t+i*3, Y=SY-150*(1-y), rk=_KR[i], kirp=1., agiz=0., gul=0., isik=1.45*(1-sn)*ss(u/.2), don=(-.55, .60, -.1, -.7)[i], eg=.05*(1, -1, 1, -1)[i]); g = max(g, .75*math.exp(-((u-.80)/.16)**2))
    s_ = ss((t-KIZ4+.55)/1.1)
    if s_ > 0: _kadin_i(T, k, t, SY-150*(1-s_), isik=1.25*s_)
    eller(T, t, y=26, isik=ss((t-I4-.05)/.5), x=0); fe = .20+.55*ss((t-I4)/.6)+.20*s_; return birles(k, T, bosta(k, t, .55*ss((t-MSL+.3)/.8)), None, fe, g, t=t)
def _yapistir(R0, R1, H, al=1., parla=0., isi=1.):
    """R1'i R0'ın duvarındaki dörtgene ışık olarak düşürür"""
    W_ = cv2.warpPerspective(R1, H, (PW, PH), flags=cv2.INTER_AREA); m = np.zeros((PH, PW), np.uint8)+255; m = cv2.warpPerspective(m, H, (PW, PH)); m = cv2.GaussianBlur(m, (0, 0), 1.6*OLC+.3).astype(f32)[..., None]/255*al; hd = cv2.GaussianBlur(cv2.resize(m[..., 0], (PW//8, PH//8)), (0, 0), 5*OLC+1); hd = cv2.resize(hd, (PW, PH))[..., None]*(1-m); return np.clip(R0*(1-m)+np.minimum(255, W_*(1+np.array([-.02, .08, .16], f32)*isi)*(1+parla)+3*isi)*m+hd*np.array([10, 22, 34], f32)*(1+3*parla), 0, 255).astype(np.uint8)
def _kose(k): return np.array([k.pr([RU+a*RW/2, RV+b*RH/2, Z1])[:2] for a, b in ((-1, 1), (1, 1), (1, -1), (-1, -1))], f32)
def _nokta(k, g): I_ = ekran_benek([_delik(k)], 7+5*g, g, (1., .84, .52)); return I_*1.6+yay_buyuk(I_, 26)*2.6
def _Hk(K): return cv2.getPerspectiveTransform(np.float32([[0, 0], [PW, 0], [PW, PH], [0, PH]]), np.float32(K)*OLC)
_DL = BOS[int(np.argmin(np.linalg.norm(BOS-np.array([RU-30, RV+18, Z1]), axis=1)))]                  # bütün odaların kapandığı ışık: duvardaki deliklerden biri
def _delik(k): return k.pr([_DL])[0, :2]
def _goz(k, t): x, y, s = yerles(k, SX, SY, SZ); return x+(49+9*kar(.30, .04, ss((t-NOK)/1.5)))*s, y+2*math.sin(t*1.5)-197*s, s
def I_oda(t, el=True):
    """iç içe oda. Sonunda bütün odalar tek noktada, duvardaki ışıklardan birinde kapanır"""
    k, R0 = _oda_yalin(t, el); gz = np.clip((t-NOK+.1)/1.45, 0, 1)
    if gz >= 1 or t > I7: g = math.exp(-max(0., t-NOK-1.35)/.55); return perdele(R0, _nokta(k, g)) if g > .02 and t < I7 else R0
    K = _kose(k)
    if gz > 0:
        w = gz*gz*(3-2*gz); x, y = _delik(k); E_ = np.array([(x+a*3.2, y+b*1.8) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], f32); c0, c1 = K.mean(0), E_.mean(0); r = (1-w)**1.6; K = (K-c0)*r+(E_-c1)*(1-r)+c0*(1-w)+c1*w
    H = _Hk(K); R1 = R0
    if t < MSL+1.4:
        L1 = _ic_oda(t, k); a2 = ss((t-MSL)/.9); R1 = L1
        if a2 > 0:
            for _ in range(3): R1 = _yapistir(L1, R1, H, a2, .22)
    else:
        for _ in range(4): R1 = _yapistir(R0, R1, H, 1., .22)
    q = 3.*ss((t-DAL)/(NOK-DAL))
    if q <= 0 or q >= 3:
        im = _yapistir(R0, R1, H, 1-ss((gz-.90)/.1), .22*(1-ss(gz/.3))+1.6*ss((gz-.5)/.4)); gz > .6 and (im := perdele(im, _nokta(k, ss((gz-.6)/.4)))) is None; pg = 1-ss((t-IO)/.8)
        if pg <= 0: return im
        p = Perde(); _sayfa(p, RU, RV, 1., t, 13); T = Tuval(); _kadin_i(T, k, t); _el(T, t); return cv2.addWeighted(kare_(k, T, t, dusur(k, p), bosta(k, t, .55), .9), pg, im, 1-pg, 0)          # boş yaprağın ışığı odaya açılır
    f = q % 1; w, V = np.linalg.eig(H); c = [np.real(V[:, i]/V[2, i]) for i in range(3)]; c = [x[:2] for x in c if 0 < x[0] < PW and 0 < x[1] < PH]; c = c[0] if c else np.array([PW*.66, PH*.4]); pt = lambda *P: cv2.perspectiveTransform(np.float32([P]), H)[0]; a_, b_ = pt((PW, 0), (0, 0)); sg = np.linalg.norm(a_-b_)/PW; S = sg**(-f); M = np.array([[S, 0, c[0]*(1-S)], [0, S, c[1]*(1-S)], [0, 0, 1.]]); D = cv2.warpPerspective(R0, M, (PW, PH)); g_ = 1-ss((f-.15)/.85); return _yapistir(D, R1, M@H, 1., .22*g_, g_)          # içeri girdikçe oda kendi ışığına kavuşur: katlar arasında sıçrama olmaz
# ---------------------------------------------------------------- filmin kendi kareleri: hiç kesilmez, pencereler birbirinin içinden açılır, eller kıpırdamaz
YUZ = sz('I08', 'Kralın'); KIL = sz('I09', 'Kılıç'); GIT = sz('I09', 'Gitmedin'); SENI = sz('I09', 'dinledikçe')-.45; DK0 = I8-.45; TL0 = I10-1.60
DIZ = [(DK0, 'oda'), (DK0+.02, None), (sz('I08', 'başından')-.30, 1.9), (sz('I08', 'beri')+.16, s_h.IC2+1.35), (YUZ-.22, None),
       (I9-.12, 44.4), (KIL-.16, s_ab.KAL+.2), (GIT-.16, 'oda')]
MRK = {2: (960, 470), 3: (1330, 420), 4: (960, 520), 5: (960, 430), 6: (790, 330), 7: (960, 430)}
_KEM = None
def _kemer(cx, cy, r):
    """pencere biçimi (ekran birimi), r: yarı eni"""
    global _KEM
    if _KEM is None: q = s_cd._PC(); q.close(); _KEM = np.array(ornek(q, 90))*(1, -1)+(0, 20)
    return _KEM*(r/100.)+(cx, cy)
def _hy(t):
    """karanlıkta eller göz hizasına kalkar; sahneler geçerken filmdeki yerlerinde durur"""
    a = ss((t-DK0-.1)/.7)*(1-ss((t-DIZ[2][0]+.05)/.55)); b = ss((t-YUZ-.05)/.8)*(1-ss((t-I9+.25)/.6)); return kar(kar(26, 14, ss((t-DK0)/.6)), 26, ss((t-SENI)/.8))-215*a-240*b
def I_kare(t):
    import film
    def elsiz(q):
        ELSIZ[0] = True
        try: return film.kare(q)
        finally: ELSIZ[0] = False
    def al_(j):
        t0, T0 = DIZ[j]; return I_oda(t, False) if T0 == 'oda' else np.full((PH, PW, 3), 5, np.uint8) if T0 is None else elsiz(T0+(t-t0))
    j = max(i for i, q in enumerate(DIZ) if q[0] <= t+1e-6); S = .52; i = j
    if DIZ[1][0] <= t < DIZ[2][0]: d = ss((t-DK0)/.8); im = np.clip(I_oda(t, False).astype(f32)*(1-d)+5*d, 0, 255).astype(np.uint8) if d < 1 else al_(1)      # oda kararır, eller kalır
    else:
        while i > 1 and t-DIZ[i][0] < S: i -= 1
        im = al_(i); par = None
        for n in range(i+1, j+1):
            u = np.clip((t-DIZ[n][0])/S, 0, 1); r = 10+1560*ss(u)**1.5*.5+1560*u**2.2*.5; P = _kemer(*MRK[n], r); m = poli(P, 1.6); im = np.clip(im.astype(f32)*(1-m)+al_(n).astype(f32)*m, 0, 255).astype(np.uint8); im = perdele(im, ekran_cizgi(P, 5+r*.012, (1., .74, .36), .8*(1-ss((u-.6)/.4)) if DIZ[n][1] is not None else .22*(1-u)))
    T = Tuval(); eller(T, t, y=_hy(t), x=0, isik=kar(1., 1.12, ss((t-DK0)/.6)*(1-ss((t-SENI)/.8)))+.25*(np.clip((14-_hy(t))/200, 0, 1))); return s_ef.el_ustu(im, T, t, 1., .9)
# ---------------------------------------------------------------- telefon
def _cerceve_yol(u, a):
    """çeliğin ışığı: kabzadan çıkar, karenin (sonra telefonun) kenarını iki yandan dolaşır, tepede birleşir. a 0..1"""
    x0, y0, x1, y1 = [kar(p, q, w) for p, q, w in zip((6., 6., 1914., 1006.), EKR, (u, u, u, ss(u*2)))]; r = 6+10*u; q = skia.Path(); q.addRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), r, r)); m = skia.PathMeasure(q, False); L = m.getLength(); P = np.array([(o.x(), o.y()) for o in (m.getPosTan(L*i/400)[0] for i in range(400))]); i0 = int(np.argmin(np.hypot(P[:, 0]-KLC-50, P[:, 1]-y1))); n = int(200*a); i = np.arange(i0-n, i0+n+1) % 400; return P[i]
def I_tel(t, u=None, ekran=None):
    """başparmak kılıcı iter; çeliğin ışığı uzar, ekranın kenarı olur. Eller aynı eller"""
    ger = u is not None; u = ss((t-I10+.92)/1.25) if u is None else u; e = I_oda(t, False) if ekran is None else ekran; im, ya = telefon_yap(e, t, u); a = 0. if ger else 1-ss((u-.05)/.35); T = Tuval(); it = 0. if ger else ss((t-TL0-.05)/.35)*(1-ss((t-TL0-.95)/.5)); ck = 0. if ger else ss((t-TL0-.10)/.40)
    if a > 0: kilic(T, y=26, cik=74*ck, isik=a); [parmaklar(T, s, y=26, isik=a, t=t) for s in (-1, 1)]; im = uzerine(im, _solgun(T, a), .8, t=t)
    T = Tuval(); y = 26-196*u+3*math.sin(t*1.35)*(1 if ger else ss(u*3))+(460*ss((.75-u)/.6) if ger else 0); [avuc_bas(T, s, y=y, rot=.20*u, isik=kar(1., .85, u), t=t, yuzuk=True, it=(10*u+24*it*(1-u)) if s < 0 else 10*u, x=-34*u) for s in (-1, 1)]; im = uzerine(im, T, kar(.85, .30, u), gece=.7, t=t, ya=ya*.9, ton_f=[kar(1., .8, u), kar(.62, .74, u), kar(.33, .86, u)]); im = bitir(im, t, vin=.6)
    if not ger:
        a = ss((t-TL0-.35)/.75); g = ss((t-TL0-.30)/.2)*(1-.96*ss((t-I10-.35)/.9))
        if a > 0 and g > .02: im = perdele(im, ekran_yol(_cerceve_yol(u, a), 6-2*u, (1., .96, .90), g))
    return im
def _solgun(T, a): x, y = T.al(); return (x.astype(f32)*a).astype(np.uint8), (y.astype(f32)*a).astype(np.uint8)
