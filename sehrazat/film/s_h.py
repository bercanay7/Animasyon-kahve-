"""H: geceler. İç içe masallar, kırpılan geceler, akşamı bekleyen eller, geri dönen ışıklar."""
from sahne import *; from donus import *; import s_g, s_cd
H1, H2, H3, H4 = [Z[f'H0{i}'][0] for i in range(1, 5)]; HS = AN['Hson']; H0 = s_g.H0; LT0, LT1 = H0+.05, H0+1.3; IC1, IC2 = sz('H01', 'içinden')-.9, sz('H01', 'çıktı')-.4; GUN = [sz('H01', 'güzel')+.55, sz('H02', 'Yüz')-.28, sz('H02', 'Bin')-.28]; SAF = H3-1.05; MN0, MN1 = H3+.12, H3+1.22; HC0 = Z['H03'][1]+.05
def ic_ice(p, t, u, soz=0.):
    """u 0..3: adamın ağzı -> kuşun gagası -> gemi. Her resim bir sonrakinin içinden çıkar"""
    Z0 = 15.; UU, VV = 0., 236.
    def kat_(i): return Z0**(u-i)
    with p.yer(UU, VV):
        s = kat_(0)
        if .02 < s < 60:                                                  # adam: ağzı (0,0)'da
            with p.yer(0, 0, s*3.3), p.kat(1-ss((u-1.02)/.25)):
                p.dol(egri([(-50, -120), (-47, -52), (-34, -22), (-14, -12), (14, -12), (33, -22), (46, -52), (50, -120)], True, .5), ((-50, 0), (50, 0), *BLK['kaf'])); p.cz([(-10, -14), (-2, -46), (-4, -120)], 6, AMB, .8, .5); bas(p, -4, 9.5, 1., 1, 'kisa', 'bere', max(soz, 1.15*ss(u*3.2)), 0., 1., 0., {**BLK, 'yakin': 1})
        s = kat_(1)
        if .035 < s < 60:                                                 # kuş: gagası (0,0)'da
            with p.yer(0, 0, s*1.25), p.kat(ss((u-.12)/.25)*(1-ss((u-1.80)/.22))): kus(p, -84, -28, 1., t, 1.0*ss((u-.9)*3))
        s = kat_(2)
        if .035 < s:
            with p.yer(0, 0, s*.98), p.kat(ss((u-1.12)/.25)): _deniz(p, t)
def _deniz(p, t):
    q = elips(0, 0, 176)
    with p.icinde(q): p.dol(q, ((0, 170), (0, -60), R('16244a'), R('3a5a86')), .9); [p.dol(elips(-130+i*37, 60+(i*53 % 90), 1.8), AK) for i in range(8)]; dalga(p, -44, t, LACI, TURK, 8, 0., -200, 200, -190); gemi(p, 0, -40, 1.0, t); dalga(p, -60, t*1.1, LACI, R('2f7f90'), 9, 2., -200, 200, -190, .97)
    p.cz([(176*math.cos(a), 176*math.sin(a)) for a in np.linspace(0, 6.283, 40)], 5, SARI, .9, .9)
def _tur(p, i, t):
    """ayın içindeki gece: her gecenin masalı başka"""
    q = elips(0, 0, 176)
    with p.icinde(q):
        if i == 0:                                                        # deniz dibi
            p.dol(q, ((0, 170), (0, -170), R('2a7c8c'), R('10264a'))); [p.cz([(-190+j*62+9*math.sin(t+j), -190), (-182+j*62, -120), (-196+j*62+16*math.sin(t*1.1+j), -62-22*(j % 3))], 13, (YESK, YES)[j % 2], .9, .1) for j in range(7)]; [p.dol(elips(-120+j*58, -100+((j*67+t*70) % 260), 4+j % 3*2), AK, .7) for j in range(5)]
            for x, y, b, a in ((-52, 66, 1.6, 1), (66, 4, 2.1, 1), (-70, -46, 1.15, 1)): balik(p, x+12*math.sin(t*1.3+y), y+6*math.sin(t*2+x), b, t+x, 1., a, (TURK, YES) if b > 1.3 else (AMB, MERC))
        elif i == 1:                                                      # çöl: güneşe yürüyen kervan
            p.dol(q, ((0, 170), (0, -120), R('8e2f2a'), R('f0a24a'))); p.dol(elips(40, 34, 62), R('ffe2a0')); [p.dol(egri([(-220, y), (-110, y+h), (10, y-6), (120, y+h*.7), (230, y), (230, -200), (-220, -200)], True, .5), r) for y, h, r in ((-34, 26, R('c4672a')), (-78, -20, R('8a3f1c')))]
            for j in range(3): x = -112+j*92+10*(t % 7); hayvan(p, x, -66+4*math.sin(j*2.), 1.9, (2, 0, 2)[j], t+j, 1., 1, R('2c0f0c')); adam(p, 170+10*(t % 7)-110*0, -72, .52, 1, t, 1., rk=dict(kaf=(R('2c0f0c'), R('5a2014')), ic=R('2c0f0c'), baslik=(R('5a2014'), R('c4672a')))) if j == 2 else None
        else:                                                             # damların üstünde kuş
            p.dol(q, ((0, 170), (0, -170), R('1c1444'), R('7a3f78'))); [p.dol(elips(-150+(j*71 % 300), 30+(j*47 % 130), 2.2), AK) for j in range(14)]; r = np.random.default_rng(3)
            for j in range(9): x, h = -178+j*42, r.uniform(40, 96); p.dol(cok([(x, -200), (x, -150+h), (x+38, -150+h), (x+38, -200)]), R('241036')); p.dol(egri([(x, -150+h), (x+4, -132+h), (x+19, -122+h), (x+34, -132+h), (x+38, -150+h)], True, .5), R('241036')) if j % 2 else None; [p.dol(cok([(x+a, -160+h-b), (x+a, -148+h-b), (x+a+8, -148+h-b), (x+a+8, -160+h-b)]), AMB) for a, b in ((7, 0), (23, 16)) if (j*3+int(a)) % 4]
            kus(p, -34, 8+9*math.sin(t*2.2), 1.3, t, .1)
    p.cz([(176*math.cos(a), 176*math.sin(a)) for a in np.linspace(0, 6.283, 40)], 5, SARI, .9, .9)
def _kafes(p, al=1.):
    """sabah güneşinin duvardaki kafesi"""
    q = cok([(203, 71), (146, 243), (109, 295), (-53, 298), (-59, 248), (2, 70)]); p.dol(q, R('e8b898'), al)
    with p.icinde(q):
        for i in range(15):
            for j in range(12): x, y = -80+j*20+(i % 2)*10+(300-i*17-190)*-.30, 306-i*17; p.cz([(x+11*math.cos(a), y+11*math.sin(a)) for a in np.linspace(math.pi/6, math.pi*13/6, 7)], 2.2, R('4a2c30'), .9, .9, al=al)
def gun_(t): """gecelerin arasından geçen gündüzler"""; return max([.96*(1-ss((t-H0-.1)/1.2))]+[.90*math.exp(-((t-a)/w)**2) for a, w in zip(GUN, (.42, .21, .21))]+[.96*ss((t-SAF)/.6)])
def yer_minderi(T, x, y, s):
    """yere konan minder: kralın dizindekinin aynısı"""
    with T.yer(x, y, s):
        T.dol(elips(4, 4, 104, 17), R('150a1c'), .02, .1, al=.7); a = egri([(-88, -13), (0, -8), (88, -13), (87, 1), (0, 8), (-87, 1)], True, .12); T.dol(a, R('4a2540'), ((-90, 0), (90, 0), .25, .6), .6); q = egri([(-63, -47), (0, -50), (63, -47), (89, -13), (0, -6), (-89, -13)], True, .10); T.dol(q, R('7e4468'), ((-90, 0), (90, 0), .4, .95), .9)
        with T.icinde(q): [T.dol(egri([(c, -28-h), (c+w, -28), (c, -28+h), (c-w, -28)], True, .15), ALT, .75, .9) for c, w, h in ((0, 21, 10), (-42, 12, 6), (42, 12, 6))]; T.dol(egri([(0, -32.5), (9, -28), (0, -23.5), (-9, -28)], True, .15), R('7e4468'), .6, .8)
        T.cz([(-57, -44), (0, -46.5), (57, -44), (79, -15.5), (0, -9.5), (-79, -15.5), (-57, -44)], 2.6, ALT, .9, .9, .6, .85); [T.cz([(a*b, c), (a*(b+7), c+5), (a*(b+9), c+13)], 5, ALT, .9, .5, .6, .85) for a in (-1, 1) for b, c in ((88, -9), (63, -46))]
KH = [(H0, anahtar(H0, s_g.KG))] if s_g.KG else []
def _kam_h(t):
    global KH
    if not KH: s_g.G(H0); KH = [(H0, anahtar(H0, s_g.KG))]
    if len(KH) == 1: KH += [(H1+.3, dict(pitch=8., f=.98, dz=-40, yaw=0)), (IC1, dict(pitch=8.6, f=1.02)), (GUN[0]-.3, dict(pitch=9.5, f=1.08)), (H2+.1, dict(pitch=6., yaw=-8, f=.96, dz=-30)), (GUN[1]-.1, dict(f=1.0)), (GUN[1]+.5, dict(pitch=3.4, yaw=7, f=.98, dz=-18)), (GUN[2]-.1, dict(f=1.03)), (GUN[2]+.5, dict(pitch=1.8, yaw=4, f=1.0, dz=-6)), (SAF-.05, dict(f=1.05)), (SAF+.65, dict(pitch=10.5, f=1.0, dz=-20)), (MN0+.1, dict(pitch=-6, f=1.0, dz=0, yaw=0)), (MN1, dict(pitch=-9, f=1.02)), (HC0, dict(pitch=-7, f=1.10)), (HC0+1.2, dict(pitch=-5.5, f=1.12))]
    return kam(t, KH)
_OB = {}
def _obje(ad, f):
    if ad not in _OB: T = Tuval(); f(T); a = tuple(q.copy() for q in T.al()); _OB[ad] = (a, tkontur(a))
    return _OB[ad]
_KIL = lambda T, y=0., x=0.: kilic(T, y=28+y, x=x); _TEP = lambda T: tepsi(T, y=-22); _MIN = lambda T: minder(T, y=14)
AKS = sz('H03', 'akşamı')-.15
def _soluk(T, a): x, y = T.al(); return (x.astype(f32)*a).astype(np.uint8), (y.astype(f32)*a).astype(np.uint8)
def _yer_m(T, t): k = _kam_h(t); x, y, z = k.pr([SX, 0., 268.]); yer_minderi(T, x, y, k.f/z*.50)
def H(t):
    """geceler: hiç kesilmez. Güneş kafesi -> masalcının yüzü -> kuş -> gemi -> ay; gündüzler geçer, ay her gece başka masal taşır; kılıç -> tepsi -> minder -> kadının yeri"""
    k = _kam_h(t); p = Perde(); g = gun_(t); ben = ust = res = None; w = ss((t-H3-1.5)/2.0); T0, T2 = Tuval(), Tuval(); leke = 1.; Lv = None; q3 = lambda i, s=.5: ss((t-GUN[i]+.22)/s)
    if t < LT1:
        u = (t-LT0)/(LT1-LT0)
        if u > 0: r = morf(*s_g._hz('kf', _kafes), *s_g._hz('yz', lambda q: ic_ice(q, 0., 0.), kapa=5), ss(u), .3, .3); Lv = ustune(p.al(), r); ben = savrul(k, r[2], Lv.shape[1]/800., u, t, 420); res = dusur(k, Lv)*ss((t-LT0)/.3)
        leke = 1-ss((t-LT0)/.35)
    elif t < SAF+.75:
        soz = .55*abs(math.sin(t*6.5))*(LT1 < t < IC1) if t < IC1 else 0.; a_ = 1-.75*g
        if t < GUN[0]+.4: ic_ice(p, t, min(2.03, ss((t-IC1)/1.5)+1.03*ss((t-IC2)/1.5)), soz)
        for i in range(3):                                                # yeni gece eskisinin ortasından açılır
            a = (t-GUN[i]+.20)/.55
            if a > 0 and (i == 2 or t < GUN[i+1]+.4):
                with p.yer(0, 236, .98): p.C.save(); p.C.clipPath(elips(0, 0, 180*ss(a)), doAntiAlias=True); _tur(p, i, t); a < 1 and p.cz([(178*ss(a)*math.cos(b), 178*ss(a)*math.sin(b)) for b in np.linspace(0, 6.283, 40)], 7, AK, .9, .9); p.C.restore()
        res = dusur(k, p)*a_*(1-ss((t-SAF)/.6)); leke = ss((t-SAF-.1)/.5) if t > SAF-.5 else 0.
    ck = ss((t-SAF+.15)/.95)
    if ck < 1:                                                            # kadın: her gündüz bir parça daha yakın
        Z_ = SZ-15*(q3(0)+q3(1)+q3(2)) if t > H1+3 else SZ; x, y, s = kadin(T0, k, t, Y=SY+9*q3(1)+7*q3(2), Z_=Z_, gul=.15+.15*q3(1)+.30*q3(2), don=.22+.12*q3(0)-.30*q3(1)+.14*q3(2), kas=.35*(1-q3(1)), isik=1.2); h = ss((t-H1+.1)/.7)*(1-ss((t-GUN[0]+.3)/.6))
        if h > .02: el(T0, x+335*s, y+kar(620, 20, h)*s, 1.2*s, rot=.40+.07*math.sin(t*2), poz='yassi', yen=SEH_R['kaf'], isik=1.3)
    if t < LT1+.4: kardes(T0, k, t, X=DX+22, Y=DY-150*ss((t-LT0-.1)/.9), Z_=DZ_+34, gul=.4, isik=1.)
    # dizdeki nesne: kılıç -> tepsi -> minder -> yerdeki minder
    ob = None; A = [('kil', _KIL, GUN[1]-.34, GUN[1]+.30), ('tep', _TEP, GUN[2]-.34, GUN[2]+.30), ('min', _MIN, MN0, MN1)]; T1 = Tuval(); sd = 1-ss((t-H0)/3.); L = [_soluk(T0, 1-ck) if ck > 0 else T0]                  # gün ışığında silinir, akşam kararınca yerine gelir
    for i, (ad, f, a, b) in enumerate(A):
        if t < a: _KIL(T1, (3.2*math.sin(t*1.35)+1.6*math.sin(t*.7))*sd, 1.5*math.sin(t*.9)*sd) if i == 0 else f(T1); ob = T1; break
        if t < b:
            n = A[i+1][:2] if i < 2 else ('yer', lambda T: _yer_m(T, MN1)); r = tmorf(*_obje(ad, f), *_obje(*n), ss((t-a)/(b-a)), .15); ob = r[:2]; ust = ekran_savrul(r[2], (t-a)/(b-a), t, 260, 60) ; break
    if ob is None: _yer_m(T1, t); ob = T1
    gl = ss((t-AKS)/1.0)
    if gl > 0: T3 = Tuval(); kadin(T3, k, t, gul=.45, don=.05, isik=1.25); L.append(ob); ob = _soluk(T3, gl)
    L.append(ob); vr = [ss((t-MN1-.1)/.4)*max(0., math.sin(t*7.2-j*.75))**3 for j in range(4)]; it = ss((t-MN0+.3)/.5)*(1-ss((t-MN1+.2)/.6)); eller(T2, t, 'bos', y=40-6*ss((t-H3)/1.)-70*it, x=26*it, vur=vr); L.append(T2)
    if t > H3+1: ben = bosta(k, t, ss((w-.55)/.45)*.8)
    gu = g*(1-.92*w); return kare_c(k, L, t, res, ben, .85*(.12+.88*w) if t > SAF+.3 else .85, gu, gunrenk=(kar(.62, .50, w), kar(.74, .36, w), kar(1., .62, w)) if t > SAF else None, leke=leke*(1-.6*w) if t > SAF or t < LT1 else .0, ust=ust)
_GR = np.random.default_rng(12).uniform(0, 1, len(PB)); HZ0 = HS-1.72; _SB = None
def _varis(): return H4+.25+2.9*_GR
def H_sehir(t):
    """ilk yanan benekler geri dönen ışıklar olur; eski pencerelerin yeri karanlık kalır. Sonunda bir pencere yaklaşır"""
    global _SB
    b = anahtar(t, [(HC0, dict(x=1330, y=440, z=.46, c=1.9)), (HC0+1.3, dict(x=1325, y=442, z=.42, c=1.36)), (H4+1.6, dict(x=1240, y=470, z=.34, c=1.3)), (HZ0, dict(x=980, y=540, z=.06, c=1.05))]); x, y, zl = b['x'], b['y'], b['z']; c = b['c']
    if t > HZ0:                                                           # pencereye tek çizgide dalış
        xc, yc, zc = s_cd.bakis(s_cd.CS); u = ss((t-HZ0)/(HS-HZ0)); z1 = kar(zl, zc, u); q = (math.exp(-z1)-math.exp(-zc))/(math.exp(-zl)-math.exp(-zc)); x, y, zl = xc+(x-xc)*q, yc+(y-yc)*q, z1; c = c*math.exp(.8*(z1-.06))
    z = math.exp(zl); ya = ss((zl-1.0)/.9); vr = _varis(); kv = 1-np.clip((t-H4+1.6-np.linspace(0, 3.6, 120))/3.0, 0, 1); kv = kv[(kv > 0) & (kv < 1)]; w0 = ss((t-HC0)/1.15); bk = (x, y, zl)
    im = sehir(t, None, ss_dizi((t-vr)/.35)*(1-.97*ya), saray=.9*(1-ya), vezir=1-ya, kervan=kv if len(kv) and ya < .5 else None, bak=(x, y, z), ek0=s_cd._tas(bk, VEV, 0.) if zl > 1.2 else None); im = s_cd.yakin(im, t, bk, VEV, HS+9, s_cd._vez_golge) if zl > 1. else im
    T = Tuval(); c < 2.6 and cerceve(T, c, isik=.9); el_ = ss((zl-.4)/1.); el_ < 1 and eller(T, t, 'bos', y=kar(34, 20, w0)+330*el_, isik=.62); im = uzerine(im, T, .62, t=t); ust = None
    if t < H4+3.4:
        kr0 = _kam_h(HC0); S = kr0.pr(BOS)[:, :2]
        if _SB is None: j = np.nonzero((S[:, 0] > 40) & (S[:, 0] < 1880) & (S[:, 1] > 10) & (S[:, 1] < 760))[0]; j = np.random.default_rng(5).choice(j, len(PB), replace=len(j) < len(PB)); _SB = np.empty(len(PB), int); _SB[np.argsort(PB[:, 0])] = j[np.argsort(S[j, 0])]
        A = _kam_h(min(t, HC0+1.2)).pr(BOS[_SB])[:, :2]; E_ = (PB[:, :2]-(x, y))*z+(960, 540); w = np.clip((t-vr+1.2)/1.2, 0, 1); w = (w*w*(3-2*w))[:, None]; P = A*(1-w)+E_*w; P[:, 1] -= 60*np.sin(np.pi*w[:, 0]); I = ekran_benek(P, 3.4-1.2*w[:, 0], ss((t-HC0+.1)/.4)*(1-ss_dizi((t-vr-.05)/.3)), (1., .72, .36)); ust = I*2.4+yay_buyuk(I, 12)*1.8
    im = bitir(im, t, ust)
    return im if w0 >= 1 else np.clip(H(t).astype(f32)*(1-w0)+im.astype(f32)*w0, 0, 255).astype(np.uint8)
def ss_dizi(x): x = np.clip(x, 0, 1); return x*x*(3-2*x)
