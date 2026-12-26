"""A: kılıç havada, sabah, ad. B: Şehrazat ve kral. Kesme yok: her resim bir sonrakine dönüşür.
çekirdek -> cinin gözü, hurma dalı -> pala, pala -> kralın kılıcı, çelik -> ad, ad -> lamba -> küpler -> halı -> odanın halısı"""
from sahne import *; from donus import *; from masal import _palaK
A0 = Z['A01'][0]; ATI = sz('A01', 'fırlatmış'); BIR = Z['A02'][0]; KOC = sz('A02', 'kocaman'); CIN = sz('A02', 'cin'); ELI = sz('A02', 'elinde'); KAL = sz('A03', 'Kaldırmış'); S1 = AN['sabah1']; KU = 74.
SEN = sz('A02', 'Attığın'); SIM = sz('A02', 'Şimdi'); Y3 = Z['A03'][0]; DIN = sz('A03', 'cin'); YALN = Z['A05'][0]; OLC_ = sz('A05', 'ölecekti'); INIS = Z['A04'][1]-.35; KAP = AN['ad']-.45
GZ = 445.                                                             # cinin gözlerinin yüksekliği: çekirdek burada durur
def cekirdek_yeri(u): w = 1-(1-u)**2.; return (kar(-122, KU, w), kar(178, GZ, w)+46*math.sin(math.pi*w)*(1-w))
def ilk_masal(t, eksik=None):
    """hurma, tüccar, çekirdek; hem A'da hem E'de aynı resim"""
    p = Perde(); kork = ss((t-BIR-.25)/.7); yol(p, -390, 390, 92); agac(p, -300, 92, 1.32, t, eksik=eksik); at = ss((t-ATI+.25)/.35); yemek = .5+.5*math.sin((t-A0)*5.2); K = [(20, 62), (kar(36, 40, at), kar(46, 66, at)), (kar(kar(16, 22, yemek), 52, at), kar(kar(70, 60, yemek), 88, at))]
    yal = ss((t-Y3)/.5)*(1-ss((t-KAL)/.5)); tuccar(p, -205, 92, 1.32, kork, .9*yal*abs(math.sin(t*9)), t, 1, t < ATI, K if kork < .02 else None)
    u = (t-ATI)/(BIR-.14-ATI)
    if 0 < u < 1:
        for i in range(9): x, y = cekirdek_yeri(max(0, u-.030*i)); p.dol(elips(x, y, 4.4-.4*i, 5.4-.5*i), AK, 1-.11*i)
        x, y = cekirdek_yeri(u); p.dol(elips(x, y, 20), AMB, .55, 7)
    return p
_NZ = {}
def _acil(im, t):
    """cin gözlerinden dışarı doğru doğar: önce yalnız iki göz, sonra ateş gibi yayılan gövde -> örtü 0..1, kor kenar"""
    h, w = im.shape[:2]; q = w/800.; a, b = h//4, w//4
    if (a, b) not in _NZ: g = lambda s, th: (lambda n: n/n.std())(cv2.GaussianBlur(np.random.default_rng(th).standard_normal((a, b)).astype(f32), (0, 0), s*q/4)); yy, xx = np.mgrid[0:a, 0:b].astype(f32); X, Y = xx*4/q-400, 640-yy*4/q; _NZ[a, b] = X, Y, g(26, 51)*.6+g(9, 52)*.4
    X, Y, N = _NZ[a, b]; ac_ = ss((t-BIR+.02)/.30)*(1-.92*max(0., 1-abs(t-BIR-.62)/.09)); R_ = kar(0, 25, ss((t-BIR+.06)/.2))+620*max(0., (t-KOC+.05)/1.25)**1.7; e = min(1., max(0., (R_-30)/80)); d = np.minimum(np.hypot(X-KU-37, (Y-GZ)/kar(.60*max(.04, ac_), 1, e)), np.hypot(X-KU+37, (Y-GZ)/kar(.60*max(.04, ac_), 1, e))); m = np.clip((R_-d+N*46*e)/kar(3, 26, e), 0, 1).astype(f32); m = cv2.resize(m, (w, h), interpolation=cv2.INTER_LINEAR)[..., None]; return m, 4*m*(1-m)*e
_KN = {}
def _hazir(ad, f, **k):
    """sabit resmin levhası ve çizgisi: bir kez"""
    if ad not in _KN: im = levha(f); _KN[ad] = (im, kontur(im, **k))
    return _KN[ad]
D0, D1 = ELI-.42, ELI+.42                                              # dal kopar, kılıç ele oturur
def ilk_levha(t, kilic_=True):
    """bütün duvar: (levha, savrulan benekler için liste)"""
    ucar = D0 < t < D1; a = ilk_masal(t, 6 if t > D0 else None).al().copy(); S_ = []; kol = max(.12*ss((t-ELI-.4)/.8), ss((t-KAL)/1.1))
    if BIR-.16 < t < BIR+.2:                                              # çekirdek ikiye bölünür, badem olur
        p = Perde(); v = ss((t-BIR+.16)/.22); g = 1-ss((t-BIR-.02)/.16); [p.dol(elips(KU+37*c*v, GZ, kar(4.6, 21, v), kar(5.4, 2.2, v)), AK, g) for c in (-1, 1)]; [p.dol(elips(KU+37*c*v, GZ, 30, 12), AMB, .5*g, 6) for c in (-1, 1)]; a = np.maximum(a, p.al())
    if t > BIR-.06:
        p = Perde(); bx = -1. if t < SIM-.2 or Y3 < t < DIN else (.9 if DIN < t < KAL-.1 else 0.); cin(p, KU, t, 1., kol, 1., (bx, -.9), agiz=.25+.75*konus(t) if SEN < t < Z['A02'][1] else .45, bilek=.42, elde=t >= D1 and kilic_, dalli=1); c = p.al(); m, kor = _acil(c, t) if t < KOC+1.6 else (np.float32(1.), 0.); al = cv2.GaussianBlur((c.max(-1) > 3).astype(f32), (0, 0), .8)[..., None]*m; a = a*(1-al)+c*al; a = np.clip(a+al*kor*np.array([255, 150, 60], f32)*.8, 0, 255).astype(np.uint8)
    if ucar:
        u = (t-D0)/(D1-D0); A, PA = _hazir('dal', lambda p: dal(p, -300, 92, 1.32, D0)); B, PB = _hazir('pala', lambda p: pala(p, KU, 0.)); r = morf(A, PA, B, PB, ss(u), .25, .3); a = ustune(a, r); S_.append((r[2], u))
    return a, S_
def _kam_a(t):
    """kralın bakışı: adama yakın, çekirdeğin peşinden karanlığa, sonra söz kime gidiyorsa ona; sabah olunca kadına iner"""
    return kam(t, [(0., dict(pitch=5.2, dz=-30, f=1.42, yaw=-20)), (A0+.8, dict(f=1.52, yaw=-20.5)), (ATI-1.2, dict(pitch=5.4, f=1.72, yaw=-20)), (ATI+.02, dict(f=1.74)), (BIR-.05, dict(pitch=19.6, dz=-90, f=1.20, yaw=0)), (KOC-.1, dict(f=1.27, pitch=20.)), (KOC+1.3, dict(pitch=17.5, dz=-130, f=.90, yaw=2)), (SEN-.3, dict(pitch=17.8)), (SEN+.9, dict(pitch=15.4, dz=-90, f=1.0, yaw=-4)), (SIM-.4, dict(yaw=-3)), (SIM+.7, dict(pitch=21.5, dz=-60, f=1.14, yaw=5)), (Y3-.1, dict(f=1.19)), (Y3+.75, dict(pitch=9., dz=0, f=1.25, yaw=-15)), (DIN-.15, dict(f=1.29)), (DIN+.6, dict(pitch=19, dz=-100, f=1.0, yaw=3)), (KAL-.2, dict(f=1.02)), (KAL+1.0, dict(pitch=22, dz=-120, f=.96, yaw=3)), (S1+.3, dict(pitch=22.6, dz=-105)), (S1+1.7, dict(pitch=-1., dz=0, f=1.02, yaw=-1)), (YALN+.4, dict(pitch=-3)), (YALN+1.8, dict(pitch=-9.5, f=1.06)), (KAP+.3, dict(pitch=-10, f=1.10))])
KN_Y = 1036.; _K1 = _palaK(1.)[2]; _kt = lambda L: np.array([_K1(a, b) for a, b in L])+(KU, 0)
_l0, _l1 = np.linspace(4, 446, 31), np.linspace(446, 4, 30); _CEL = _kt(list(zip(_l0, np.interp(_l0, [4, 120, 240, 340, 400, 446], [-7, -10, -12, -11, -3, 14])))+list(zip(_l1[1:], np.interp(_l1[1:], [4, 120, 230, 330, 396, 446], [7, 7, 8, 10, 13, 14]))))   # çelik: sırt, uç, ağız
_KIN = np.array([(KLC-(KLC+80)*i/30, KN_Y-28+kav(KLC-(KLC+80)*i/30)) for i in range(31)]+[(-80+(KLC+80)*i/29, KN_Y+30+kav(-80+(KLC+80)*i/29)) for i in range(1, 30)])
_SAP, _SAP1 = _kt([(6, -5), (-22, -6), (-46, -7), (-52, 0), (-46, 7), (-22, 6), (6, 5)]), np.array([(KLC+14, KN_Y-21), (KLC+230, KN_Y-24), (KLC+440, KN_Y+6), (KLC+500, KN_Y+90), (KLC+430, KN_Y+70), (KLC+230, KN_Y+24), (KLC+14, KN_Y+21)])
def dusen(T, t):
    """masaldaki pala duvardan kopar, sabah ışığında kadının önünden süzülüp kralın dizine iner; çelik kına girer. Havada boyanmış, gerçek bir nesnedir -> havadaki ışık"""
    k0 = _kam_a(S1+.22); u = ss((t-S1-.25)/1.35); v = ss((t-INIS+.70)/.70)**1.3; al = ss((t-S1-.05)/.12); f = lambda P: k0.pr(duvar(P)[0])[:, :2]; C0, S0 = f(_CEL), f(_SAP); m = C0.mean(0); h = np.array((kar(0, 40, u)+4*math.sin(t*2.1), kar(0, 690-m[1], u)+7*math.sin(t*2.7)*u*(1-v))); r = (.05*math.sin(t*1.9)-.03)*u*(1-v); R_ = np.array([[math.cos(r), math.sin(r)], [-math.sin(r), math.cos(r)]])
    yer_ = lambda P, Q: ((P-m)@R_*(1-.10*u)+m+h)*(1-v)+Q*v; C, S = yer_(C0, _KIN), yer_(S0, _SAP1); e = .45*(1-ss((t-S1-.1)/.6)); renk_ = lambda a, b: skia.Color(*(int(kar(x, y, ss(v*1.4-.4))) for x, y in zip(a, b))); w = 60*(1-v)+30*v; kab = C[0]*.5+C[-1]*.5; T.dol(cok(S), renk_((124, 26, 24), (36, 26, 32)), .8, .6, e*.4, al=al)
    T.dol(cok(C), renk_((172, 180, 192), (74, 28, 31)), (tuple(C[8]), tuple(C[-8]), 1., kar(.62, .5, v)), (kar(1., .45, v), kar(.58, .45, v)), e, al=al); T.cz([tuple(q) for q in (C[:30:4]*.45+C[:30:-1][:30:4]*.55)], 5*(1-v)+.6, R('8a6a4a'), .8, .1, .5, .5, al=al*(1-v)); T.cz([tuple(q) for q in C[31:59:4]], 4*(1-v)+.6, R('fff6e4'), .8, .1, 1., 1., al=al*(1-v))
    a = math.atan2(*(C[3]-C[0])[::-1])
    with T.yer(kab[0]+10*v, kab[1], 1, a): balcak(T, lambda f: f, .78+.22*v, al)
    return ekran_sekil(C, (1., .93, .80), .05*al*(1-v)*(1+4*e), 1.5, 16, 1.2)
def A(t):
    k = _kam_a(t); T = Tuval(); g = sabah(t, S1, 1.4); ben = res = ust = None
    if g < 1:
        a, S_ = ilk_levha(min(t, S1+1.5), t < S1+.12); u = (t+1.0)/(A0+1.2); res = dusur(k, a)*ss((u-.62)/.5); res = un(res, g); ben = topla(k, 'A2', ilk_masal(t), u, t, 1.2) if t < BIR else None
        for M, w in S_: ben = topla_isik(ben, savrul(k, M, a.shape[1]/800., w, t, 300))
    if t > S1+.5: a = ss((t-S1-1.7)/1.5); xy = kadin(T, k, t, gul=0., bak=(.3*(1-a), .35*(1-a)), kirp=max(kirpma(t), max(0., 1-abs(t-INIS-.05)/.13))); a < .98 and el(T, xy[0]+(330-30*a)*xy[2], xy[1]+(20+620*a)*xy[2], 1.25*xy[2], rot=.42+.4*a, poz='yassi', yen=SEH_R['kaf'], isik=1.1)
    if t < S1+1.4: eller(T, t, 'diz', y=22+150*ss((t-ATI-.1)/.7)*(1-.12*ss((t-KOC-.2)/1.))+300*ss((t-S1-.2)/1.), isik=kar(1.0, 1.25, ss((t-CIN)/1.5)))
    if S1+.05 < t < INIS: ust = topla_isik(ust, dusen(T, t))
    if t > INIS-.75 and t >= S1+1.4:
        v = (t-INIS)/.5; ic = ss((t-OLC_+.05)/.22); y = 30+300*(1-ss((t-INIS+.75)/.75))**2+(16*math.sin(v*math.pi)*math.exp(-v*2.2) if v > 0 else 0.); eller(T, t, y=y, isik=1.15, nesne=t > INIS-.02, cik=34*ic, it=30*ic, bas=ic)
        if t < INIS+.28: X_ = KLC-1500*ss((t-INIS)/.28); ust = topla_isik(ust, ekran_sekil([(X_-70, KN_Y-25), (X_, KN_Y-29), (X_+70, KN_Y-25), (X_, KN_Y-21)], (1., .93, .80), .9*math.sin(math.pi*min(1, max(0, (t-INIS)/.28))), 2, 18, 1.2)) if t >= INIS else ust
        if ic > 0: r = ic*(.55+.45*math.exp(-max(0, t-OLC_-.2)*2.)); ust = ekran_sekil([(KLC, KN_Y-18), (KLC+36, KN_Y-19), (KLC+36, KN_Y+2), (KLC, KN_Y+2)], (.92, .97, 1.), .9*r, 1.5, 24, 1.6)
    im = kare_(k, T, t, res, ben, .5, g*.95, ton=min(1., .35+t*1.5), ust=ust); u = (t-KAP)/.42
    return im if u <= 0 else _yarik(goz_kapagi(im, .97*ss(u)), t)
YAR = .628                                                              # kapağın kapandığı yer: son kalan ışık yarığı
def _yarik(im, t): u = ss((t-KAP-.26)/.34); return perdele(im, ekran_sekil([(960-960*u, YAR*H-2.2), (960+960*u, YAR*H-2.2), (960+960*u, YAR*H+2.2), (960-960*u, YAR*H+2.2)], (1., .86, .62), ss((t-KAP-.24)/.12), 1., 9, 1.2)) if u > 0 else im
# ------------------------------------------------------------------ B
TI = KAP+.62; AD_YOL = yazi_yol('ŞEHRAZAT', 236, 960, 610, 16); _b = AD_YOL.getBounds(); AS = 440./(_b.right()-_b.left()); ADV = 262.; _m = skia.Matrix(); _m.setAll(AS, 0, -960*AS, 0, -AS, ADV+AS*(_b.top()+_b.bottom())/2, 0, 0, 1); AD_W = skia.Path(AD_YOL); AD_W.transform(_m)
AD_P = doldur(AD_YOL, N_ISIK); AD_P = np.stack([(AD_P[:, 0]-960)*AS, ADV-AS*(AD_P[:, 1]-(_b.top()+_b.bottom())/2)], -1); AD_P = AD_P[np.argsort(AD_P[:, 0]+np.random.default_rng(2).normal(0, 26, N_ISIK))]; CZG = np.stack([np.linspace(-420, 420, N_ISIK), np.full(N_ISIK, ADV)], -1)
def _lamba(p, x, y, s, al):
    with p.yer(x, y, s), p.kat(al):
        g = egri([(-46, 6), (-30, -12), (18, -14), (44, 0), (92, 22), (84, 30), (46, 18), (18, 26), (-26, 26), (-48, 18)], True); p.dol(g, ((-40, 0), (80, 20), TUR, SARI)); p.cz([(-44, 12), (-76, 28), (-80, 4), (-52, 0)], 7, SARI, .6, .6); p.dol(egri([(-22, 27), (-8, 40), (0, 50), (8, 40), (20, 26)], True), MERC); p.dol(elips(0, 54, 4.5), SARI); p.dol(egri([(-20, -13), (-28, -28), (28, -28), (16, -14)], True, .3), TUR); [p.cz(q, 2.2) for q in ([(-40, 8), (0, 2), (44, 10)], [(-24, 20), (0, 17), (30, 18)])]
        for i in range(5): t_ = i*.6; p.dol(uzuv([(90+i*5, 30+i*17), (98+i*7+8*math.sin(t_), 42+i*18), (94+i*8, 58+i*19)], [3, 9+3*i, 3]), TURK, .75-.1*i)
def _kup(p, x, y, s, al, r=(TUR, SARI), ac_=0.):
    with p.yer(x, y, s), p.kat(al):
        g = egri([(-20, 0), (-44, 34), (-46, 70), (-26, 100), (-17, 112), (17, 112), (26, 100), (46, 70), (44, 34), (20, 0)], True); p.dol(g, ((-40, 40), (44, 60), *r)); p.cz([(-40, 70), (0, 62), (42, 70)], 3); p.cz([(-38, 36), (0, 28), (40, 36)], 3); [p.dol(egri([(a, 58), (a+8, 48), (a, 38), (a-8, 48)], True, .3), KOY, .85) for a in (-26, 0, 26)]
        p.dol(egri([(-23, 112), (-20, 122), (20, 122), (23, 112)], True, .3), SARI)
        if ac_ < 1: p.dol(egri([(-16, 122), (-12, 134), (12, 134), (16, 122)], True, .4), MERC, 1-ac_)
def _hali(p, x, y, s, al, t, dal=1.):
    with p.yer(x, y, s), p.kat(al):
        d = lambda a: 9*dal*math.sin(a*.05+t*3.2); U = [(a, 26+d(a)) for a in range(-110, 111, 22)]; A_ = [(a*1.08-16, -22+d(a+30)) for a in range(110, -111, -22)]; g = egri(U+A_, True, .3); p.dol(g, ((-110, 0), (110, 0), NARC, MERC)); p.cz([(a*.94-4, 16+d(a)) for a in range(-110, 111, 22)], 4, SARI, .9, .9); p.cz([(a*1.0-13, -12+d(a+30)) for a in range(-110, 111, 22)], 4, SARI, .9, .9); [p.dol(egri([(a-8, 12+d(a)), (a+6, 2+d(a)), (a-10, -9+d(a)), (a-24, 1+d(a))], True, .3), (TURK, SARI)[i % 2]) for i, a in enumerate(range(-84, 105, 30))]
        for a in range(-108, 111, 18): p.cz([(a*1.08-16, -23+d(a+30)), (a*1.08-18, -34+d(a+26))], 3, SARI)
BA, BL, BK, BM = B['B'], sz('B01', "Alaaddin'i"), sz('B01', 'Ali'), sz('B01', 'Binbir')
O2 = sz('B02', 'öldürecek'); N1, N2, N3 = BL-.42, BK-.30, BM-.30; NS = .78; HL = Z['B02'][0]-.62; HS = 1.75; B3 = Z['B03'][0]; HAY = 236.
_adlev = lambda p: p.dol(AD_W, ((-220, ADV+26), (220, ADV-26), SARI, AMB))
_lam = lambda p: _lamba(p, -6, HAY, 1.25, 1.)
KUPS = ((-134, 192, .8, (LACI, TURK)), (4, 172, 1.15, (TUR, SARI)), (142, 192, .8, (NARC, MERC)))
def _kupler(p, t=None): [_kup(p, x, y+(0 if t is None else 3*math.sin(t*1.8+i*2)), s, 1., r) for i, (x, y, s, r) in enumerate(KUPS)]
def _halik(p, t): _hali(p, 0, HAY, 1.25, 1., t)
def _hx(t): return 34*math.sin((t-N3-NS)*1.15)*ss((t-N3-NS)/.6)*(1-ss((t-HL+.5)/.5)), 9*math.sin((t-N3)*2.1)
def _uc(A, kA, B, kB, u):
    """bir resim üç parçaya, üç parça bir resme"""
    return [morf(A, a, B, b, u) for a, b in zip(kA, kB)]
def duvar_b(t):
    """duvardaki resim zinciri -> (levha | None, savrulanlar)"""
    if t < TI+.7 or t > HL: return None, []
    S_ = []; ad, kad = _hazir('ad', _adlev, kapa=22); lm, klm = _hazir('lamba', _lam, esik=70); kp, _ = _hazir('kup', _kupler); hl, _ = _hazir('hali', lambda p: _halik(p, N3+NS))
    if 'dilim' not in _KN: d3 = ((0, .34), (.33, .67), (.66, 1.)); _KN['dilim'] = ([kontur(lm, dilim=d, esik=70) for d in d3], [kontur(kp, dilim=d) for d in ((0, .30), (.30, .70), (.70, 1.))], [kontur(hl, dilim=d) for d in d3])
    dl, dk, dh = _KN['dilim']; bos_ = lambda: np.zeros_like(ad)
    if t < N1: g = ss((t-TI-.7)/.6); return (ad*g).astype(np.uint8), S_
    if t < N1+NS: u = (t-N1)/NS; r = morf(ad, kad, lm, klm, ss(u), .3); return ustune(bos_(), r), [(r[2], u)]
    if t < N2: return levha(lambda p: _lamba(p, -6, HAY+3*math.sin((t-N1-NS)*2)*ss((t-N1-NS)/.4)*(1-ss((t-N2+.3)/.3)), 1.25, 1.)), S_
    if t < N2+NS:
        u = (t-N2)/NS; a = bos_()
        for r in _uc(lm, dl, kp, dk, ss(u)): a = ustune(a, r); S_.append((r[2], u))
        return a, S_
    if t < N3: s = ss((t-N2-NS)/.3)*(1-ss((t-N3+.3)/.3)); return levha(lambda p: [_kup(p, x, y+3*s*math.sin(t*1.8+i*2), z, 1., r) for i, (x, y, z, r) in enumerate(KUPS)]), S_
    if t < N3+NS:
        u = (t-N3)/NS; a = bos_()
        for r in _uc(kp, dk, hl, dh, ss(u)): a = ustune(a, r); S_.append((r[2], u))
        return a, S_
    x, y = _hx(t); return levha(lambda p: _hali(p, x, HAY+y, 1.25, 1., t)), S_
def seril(k, t):
    """halı duvardan kayar, kadının arkasından yere iner, odaya serilir -> yüzey ışığı"""
    u = (t-HL)/HS; x, y = _hx(HL); im = levha(lambda p: _hali(p, 0, HAY, 1.25, 1., t, 1-.85*ss(u*2.4))); q = im.shape[1]/800.; on, ar = ss(u*1.35), ss(u*1.35-.35); s1 = kar(-(HAY+y-56), 522, on); s0 = kar(-(HAY+y+58), 38, ar); yr = kar(152, 304, ss(u*1.2)); cx = x*(1-ss(u*1.6))
    P = oda(k)[3]; yer_ = P[..., 1] < .5; ark = P[..., 2] > Z1-.05; s = np.where(yer_, Z1-P[..., 2], -P[..., 1]); ok = (yer_ | ark); a = (P[..., 0]-cx)/yr*152; b = HAY+58-(s-s0)/(s1-s0)*114; mx = np.where(ok, (a+400)*q, -99).astype(f32); my = np.where(ok, (640-b)*q, -99).astype(f32); L = LIN[cv2.remap(im, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)]
    return cv2.GaussianBlur(L, (0, 0), 1.2*OLC)*(1+3.2*yer_[..., None]*(1-.5*u))*(1-ss((u-.80)/.34))
def _kam_b(t): return kam(t, [(TI, dict(pitch=18.5, f=1.17, dz=0, yaw=0)), (TI+.9, dict(pitch=14.2)), (Z['B01'][0]-1.1, dict(f=1.21)), (Z['B01'][0]+.35, dict(pitch=2., f=.98, dz=-14)), (HL-.1, dict(pitch=1.6, f=1.0)), (HL+1.1, dict(pitch=-4.5, f=1.04, dz=0)), (HL+2.3, dict(pitch=-11.5, f=1.08)), (O2-.3, dict(pitch=-11.8, f=1.12)), (O2+.9, dict(pitch=-9.5, f=1.20, dz=6)), (B3+.2, dict(pitch=-8.5)), (B3+1.6, dict(pitch=-3.5, f=1.26, dz=16)), (Z['B03'][1], dict(f=1.42, dz=22)), (Z['B03'][1]+1.6, dict(f=1.60, dz=30))], .8)
def _kadin_b(T, k, t, gec):
    ac_ = ss((t-Z['B01'][0]+.25)/.35); q = dict(bak=(0, 0), agiz=0., gul=.35*ss((t-BL)/.6)*(1-ss((t-Z['B02'][0])/.5)), kas=.4*gec, kirp=max(1-ac_, kirpma(t))); return kadin(T, k, t, **q)
def B_(t, el_y=0., sade=False):
    k = _kam_b(t); a, S_ = duvar_b(t); L = ss((t-Z['B01'][0]+1.15)/1.1); gec = ss((t-BL+.9)/.5)*(1-ss((t-HL-.3)/.8)); res = dusur(k, a) if a is not None else (seril(k, t) if HL <= t < HL+HS*1.2 else None); ben = bosta(k, t, L*(1-.72*gec)*ss((t-N1)/.6))
    if t < N1+.3:                                                         # yarık bin bir beneğe dağılır, benekler harf olur
        w = np.clip((t-TI-.12-_h[:, 0]*.38)/.75, 0, 1); w = (w*w*(3-2*w))[:, None]; th = _h[:, 2]*6.283+t*2; P = CZG*(1-w)+AD_P*w+np.stack([np.cos(th), np.sin(th)], -1)*26*np.sin(np.pi*w); g = (.75+.25*np.sin(t*5+_h[:, 1]*30))*(1-ss((t-N1)/.3)); ben = topla_isik(ben, benek(k, duvar(P)[0], 1.15, guc=g))
    for M, w in S_: ben = topla_isik(ben, savrul(k, M, a.shape[1]/800., w, t, 420 if len(S_) == 1 else 200))
    T = Tuval(); x, y, s = _kadin_b(T, k, t, gec)
    if gec > .02:                                                         # el resimleri yönetir: her dönüşümde bilek döner
        v = sum(math.sin(math.pi*min(1, max(0, (t-n+.1)/(NS+.1)))) for n in (N1, N2, N3)); el(T, x+(322+26*v)*s, y+kar(470, 24-46*v, gec)*s, 1.2*s, rot=.92+.05*math.sin(t*2)-.50*v, poz='yassi', yen=SEH_R['kaf'], isik=1.25)
    ic = ss((t-O2-.45)/.35)*(1-ss((t-O2-2.3)/.4))
    if ic > 0: T.isik(uzuv([(x-40*s, y+2*s), (x+4*s, y-14*s), (x+44*s, y-34*s)], [3*s, 15*s, 4*s]), 1., .9, .75*ic, 5, .22)               # çekilen çeliğin ışığı boynuna vurur
    yk = ss((t-sz('B02', 'adam')+.3)/1.1)*(1-ss((t-B3-.5)/1.2)); eller(T, t, y=26-150*yk+el_y+230*(1-ss((t-Z['B01'][0]+1.)/1.)), bas=ic, cik=(36+90*ss((t-O2-.45)/.7)*yk)*ic, it=(30+70*ss((t-O2-.45)/.7)*yk)*ic, isik=1.1)
    im = kare_(k, T, t, res, ben, .95*L, gece=kar(.004, 1, L)); return _yarik(im, t) if t < TI+.02 else im
def kadin_cizgi(t, n=220):
    """kadının dış çizgisi (ekran birimi)"""
    T = Tuval(); _kadin_b(T, _kam_b(t), t, 0.); m = (T.al()[0][..., 3] > 120).astype(np.uint8); C, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); return yonlu(_esit(max(C, key=cv2.contourArea)[:, 0].astype(float)/OLC, n))
AD = B_                                                                # eski ad (kurgu ve ses kodu için)
