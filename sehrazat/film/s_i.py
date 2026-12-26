"""I: kitap, kutu, iç içe oda, filmin kendi kareleri, telefon."""
from sahne import *; import s_ab, s_cd, s_ef, s_g, s_h
I1, I2, I3, I4, I5, I6, I7, I8, I9, I10 = [Z[f'I{i:02d}'][0] for i in range(1, 11)]; IS = AN['Ison']; SOY = sz('I01', 'söylemiyor'); KES = sz('I01', 'kesiliyor'); YAN = sz('I02', 'Yanlış'); CIK = sz('I02', 'çıkmış')
def I_a(t):
    """yarım kalan kitap; yanlış etiketli kutudan çıkan yapraklar; son yaprak odanın duvarı olur"""
    k = kam(t, [(I1-1., dict(pitch=9, f=1.0, dz=-20, yaw=0)), (SOY, dict(pitch=9.5, f=1.1)), (SOY+1.2, dict(pitch=9, f=1.22, yaw=3)), (KES, dict(pitch=6.5, f=1.75, yaw=6.5)), (I2-.3, dict(f=1.85)), (I2+.6, dict(pitch=9, f=1.0, yaw=0)), (YAN-.2, dict(pitch=8, f=1.06)), (YAN+.7, dict(pitch=4.6, f=1.5)), (CIK-.3, dict(f=1.5)), (CIK+.9, dict(pitch=10.5, f=1.0)), (I3+1., dict(pitch=11, f=1.06)), (I4+.2, dict(pitch=11, f=1.12))], .8); p = Perde(); f = lambda a, b, s=.5: ss((t-a)/s)*(1-ss((t-b)/s))
    a = f(I1-1.1, I2-.25); g = 1-ss((t-I1+.2)/.8)
    if a > 0:
        ce = 2.4*(min(t, SOY+.6)-I1); so = ss((t-SOY-.7)/.3)*np.clip((t-SOY-.7)/(KES+.1-SOY-.7), 0, 1); kitap(p, 0, 212, 1.55, t, ce, max(.001, so) if t > SOY+.6 else 0., a)
        if t > KES: x = 114-100*.46-9; p.dol(elips(1.55*(x+0), 212+1.55*(-18), 3.2), MERC, a*(.5+.5*math.sin((t-KES)*7)))
    if g > 0: q = egri([(-120, 60), (-120, 250), (-70, 330), (0, 372), (70, 330), (120, 250), (120, 60)], False, .5); q.close(); p.dol(q, SARI, g)
    b = f(I2-.2, I3+1.2)
    if b > 0:
        s_cd.raf(p, t, .30*b, 0.); kutu(p, 0, 160, 1.25, ss((t-CIK+.35)/.7), b)
    if t > CIK-.2:                                                        # yapraklar: savrulur, sıraya girer
        n = 14
        for i in range(n):
            u = np.clip((t-CIK-i*.09)/1.9, 0, 1); 
            if u <= 0: continue
            w = ss(u); hx, hy = -306+(i % 7)*102, 300-(i//7)*112; r = np.random.default_rng(i); th = r.uniform(0, 6.28); sw = math.sin(math.pi*w); x = kar(r.uniform(-50, 50), hx, w)+150*sw*math.cos(th+w*5); y = kar(236, hy, w)+90*sw*math.sin(th*1.7+w*4)+3*math.sin(t*1.5+i); al = 1.
            if i == n-1: b_ = ss((t-I3-.7)/1.5); x, y, s = kar(x, 0, b_), kar(y, 235, b_), kar(1., 13., b_**2); 
            else: s = 1.; al = 1-ss((t-I3-.8)/.8)
            if al > 0: yaprak(p, x, y, s, (r.uniform(-2, 2))*(1-w)+.04*math.sin(t+i), al, i, 1.2*sw)
    T = Tuval(); eller(T, t, y=34, isik=.75); im = kare_(k, T, t, dusur(k, p), None, .4); u = ss((t-I4+1.0)/.6); return im if u <= 0 else cv2.addWeighted(im, 1-.7*u, np.full_like(im, (120, 190, 250)), .7*u, 0)
# ---------------------------------------------------------------- iç içe oda
RU, RV, RW = 168., 206., 292.; RH = RW*9/16; ELA, ELB = sz('I05', 'Ben'), sz('I05', 'tanıyorum'); DAL, NOK = I6-.1, sz('I06', 'hikâyem')-.5
def _oda_kam(t):
    return kam(t, [(I4-1., dict(pitch=0., yaw=7.5, f=1.0, dz=-10)), (I4+5, dict(yaw=8.5, f=1.05)), (I5, dict(yaw=8.5, f=1.08)), (NOK, dict(yaw=8, f=1.10)), (NOK+1.9, dict(pitch=-3.5, yaw=-1, f=1.62, dz=16)), (I7+1.4, dict(f=1.78, dz=20)), (I8+1, dict(f=1.82)), (sz('I09', 'Sen')-.6, dict(pitch=-4, f=1.34, dz=10)), (I10-1.4, dict(f=1.46, dz=14)), (I10+.4, dict(pitch=-3.2, f=1.22, dz=8, yaw=0))], .6)
def _oda_yalin(t, el=True, isik=1.):
    k = _oda_kam(t); T = Tuval(); bakis = I6 < t; d = max(math.sin(math.pi*np.clip((t-ELA-.1)/1.2, 0, 1)), math.sin(math.pi*np.clip((t-ELB+.1)/1.1, 0, 1)))
    kadin(T, k, t, kirp=0. if NOK < t < I8 or t > I9 else kirpma(t), gul=.08+.22*ss((t-sz('I09', 'Sen'))/2.), agiz=konus(t), don=kar(.30, .04, ss((t-NOK)/1.5))+.02*math.sin(t*.5), bak=(0, 0))
    if el: eller(T, t, y=26-120*d, x=0)
    return k, birles(k, T, bosta(k, t, .55 if t < NOK+.5 else 1.), None, .9*isik, t=t)
def _yapistir(R0, R1, H, al=1.):
    """R1'i R0'ın duvarındaki dörtgene ışık olarak düşürür"""
    W_ = cv2.warpPerspective(R1, H, (PW, PH), flags=cv2.INTER_AREA); m = np.zeros((PH, PW), np.uint8)+255; m = cv2.warpPerspective(m, H, (PW, PH)); m = cv2.GaussianBlur(m, (0, 0), 1.6*OLC+.3).astype(f32)[..., None]/255*al; hd = cv2.GaussianBlur(cv2.resize(m[..., 0], (PW//8, PH//8)), (0, 0), 5*OLC+1); hd = cv2.resize(hd, (PW, PH))[..., None]*(1-m); return np.clip(R0*(1-m)+np.minimum(255, W_*np.array([.98, 1.08, 1.16], f32)+3)*m+hd*np.array([10, 22, 34], f32), 0, 255).astype(np.uint8)
def _H(k):
    K = np.array([k.pr([RU+a*RW/2, RV+b*RH/2, Z1])[:2] for a, b in ((-1, 1), (1, 1), (1, -1), (-1, -1))], f32)*OLC; return cv2.getPerspectiveTransform(np.float32([[0, 0], [PW, 0], [PW, PH], [0, PH]]), K)
def I_oda(t, el=True):
    if el and sz('I09', 'Sen')-.6 > t > I8+99: el = False
    k, R0 = _oda_yalin(t, el); al = ss((t-I4+.7)/.6)*(1-ss((t-NOK-.1)/.7))
    if al <= 0: return R0
    H = _H(k); R1 = R0
    for _ in range(4): R1 = _yapistir(R0, R1, H, 1.)
    q = 3.*ss((t-DAL)/(NOK-DAL))
    if q <= 0 or q >= 3: return _yapistir(R0, R1, H, al)
    f = q % 1; w, V = np.linalg.eig(H); c = [np.real(V[:, i]/V[2, i]) for i in range(3)]; c = [x[:2] for x in c if 0 < x[0] < PW and 0 < x[1] < PH]; c = c[0] if c else np.array([PW*.66, PH*.4]); sg = np.hypot(*(H[:2, 0]))/abs(H[2, 2]) if False else np.linalg.norm(cv2.perspectiveTransform(np.float32([[[PW, 0]], [[0, 0]]]), H)[0, 0]-cv2.perspectiveTransform(np.float32([[[0, 0]]]), H)[0, 0])/PW; S = sg**(-f); M = np.array([[S, 0, c[0]*(1-S)], [0, S, c[1]*(1-S)], [0, 0, 1.]]); D = cv2.warpPerspective(R0, M, (PW, PH)); return _yapistir(D, R1, M@H, 1.)
# ---------------------------------------------------------------- filmin kendi kareleri
YUZ = sz('I08', 'yüzünü'); HEP = I9; KIL = sz('I09', 'Kılıç'); GIT = sz('I09', 'Gitmedin'); SENI = sz('I09', 'Sen', -1) if False else sz('I09', 'dinledikçe')-.45
_K8 = [s_ab.SEN+1.2, s_cd.D2+5., s_cd.ACI+1.6, s_ef.E4+3., s_ef.KEF+1.6, s_g.G3+7.5, s_g.OLD+.6, s_h.H1+2.4]; _K9 = [Z['B03'][1]-1., s_ef.EV-.6, s_ef.E7+3.2, s_g.G8+1.8]
def _dizi_plan():
    L = []; n = len(_K8); [L.append((I8-.1+i*(YUZ-.1-I8)/n, T0)) for i, T0 in enumerate(_K8)]; L.append((YUZ-.1, None)); n = len(_K9); [L.append((HEP-.15+i*(KIL-HEP+.0)/n, T0)) for i, T0 in enumerate(_K9)]; L.append((KIL-.1, s_ab.KAL+.2)); L.append((GIT-.1, s_g.G8+1.2)); return L
DIZ = _dizi_plan()
def _karanlik(t): T = Tuval(); eller(T, t, y=18, isik=1.15); return bitir(uzerine(np.zeros((PH, PW, 3), f32)+np.array([.0022, .0018, .003], f32), T, .8, gece=.4, t=t), t)
def I_kare(t):
    import film
    i = max(j for j, q in enumerate(DIZ) if q[0] <= t+1e-6) if t >= DIZ[0][0] else 0; t0, T0 = DIZ[i]
    if T0 is None:                                                        # yüzü hiç görünmeyen: karanlıkta yalnız eller
        im = _karanlik(t); u = ss((t-t0)/.3)
    else: im = film.kare(T0+(t-t0)); u = ss((t-t0)/.14)
    if u < 1:                                                             # öncekinden erir; ilk kare odadan, karanlıktan çıkış siyahtan
        if i == 0: a = I_oda(t)
        elif DIZ[i-1][1] is None: a = _karanlik(t)
        else: a = film.kare(DIZ[i-1][1]+(t-DIZ[i-1][0]))
        im = cv2.addWeighted(a, 1-u, im, u, 0)
    par = 26*(1-ss((t-t0)/.22)) if T0 is not None else 0; return np.clip(im.astype(np.int16)+int(par), 0, 255).astype(np.uint8) if par > 1 else im
# ---------------------------------------------------------------- telefon
def I_tel(t, u=None, ekran=None):
    """oda küçülür, kılıcın yerinde telefon kalır; eller aynı eller"""
    u = ss((t-I10+1.35)/1.25) if u is None else u; e = I_oda(t, False) if ekran is None else ekran; im, ya = telefon_yap(e, t, u); a = 1-ss((u-.05)/.35); T = Tuval()
    if a > 0: kilic(T, y=26, isik=a*.8); [parmaklar(T, s, y=26, isik=.9, t=t) for s in (-1, 1)]; im = uzerine(im, _solgun(T, a), .8, t=t)
    T = Tuval(); y = 26-104*u+3*math.sin(t*1.35); [avuc_bas(T, s, y=y, isik=kar(1., .85, u), t=t, yuzuk=True, it=20*u, x=-14*u) for s in (-1, 1)]; im = uzerine(im, T, kar(.85, .30, u), gece=.7, t=t, ya=ya*.9, ton_f=[kar(1., .8, u), kar(.62, .74, u), kar(.33, .86, u)]); return bitir(im, t, vin=.6)
def _solgun(T, a): x, y = T.al(); return (x.astype(f32)*a).astype(np.uint8), (y.astype(f32)*a).astype(np.uint8)
