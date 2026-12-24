"""C02-C04a, tek kamera (dünya sC_kumsal): sur kapısı açılır, şehir kumsala dökülür -> boş kamp, miğferli çocuk, parmağın gösterdiği yerde altın çadır ve gemiler -> gölge düşer, herkes başını kaldırır -> soldan dev tahta toynak girer, biri vurur, mine kabuğu düşer, altından tahta çıkar.
sahil(t, q): q anlar (s_C'nin sabitleri)"""
import kukla_ince
from motor import *
import oyun as O, masal as MS
from kapi import kapi, kapi_maske
from k_levha import duzey_ciz
from s_C_yuru import yuru, TARIF, _ayak
from s_C_kosan import kos
from s_C_halk import ifad, kar, levhali
B_ = lambda y: .93*(y-1736); COC = .62/199.                                        # o derinlikte duran insanın boyu; çocuk ölçeği = B_*COC
kos_ = lambda u: .5-.5*math.cos(math.pi*kis(u))
AT0, ATS = (-98., 2078.), .87                                                     # toynağın kökü (dünya), ölçeği
# ---------- kamera
def kam_(t, q):
    k0 = q.tKAP-.16; L = [(k0, (2648, 1846, 2.10)), (q.tACT+.36, (2640, 1840, 2.22), io), (q.tKUM-.06, (1722, 1900, .93), lambda u: (lambda v: v*v/.45 if v < .15 else (v-.075)/.75*.9+.0 if v < .85 else 1-(1-v)**2/.45)(kis(u)) if False else kos_(u)*.55+.45*(lambda v: v*v*(3-2*v))(kis(u))), (q.t3-.52, (1690, 1902, .94), lambda u: u), (q.t3+.62, (1330, 1952, 1.40), kos_), (q.tGEM-.22, (1336, 1950, 1.47), lambda u: u), (q.tGEM+.72, (1085, 1945, 1.42), kos_), (q.tGOL+.02, (1080, 1944, 1.44), lambda u: u), (q.t4-.12, (398, 1912, 1.35), kos_), (q.tCIK, (408, 1904, 1.42), lambda u: u)]
    x, y, z = yol(t, L); a, b = el(t, 1.8, 31); s = O.sars(t, [(q.tACT-.14, 5.), (q.tACT+.34, 9.)]+[(v, 5.) for v in q.tVUR]); return x+(a+s[0])/z, y+(b+s[1])/z, z
# ---------- yürüyenlerin yolu: boy cinsinden uzunluk (derinlik kısalır)
@functools.lru_cache(None)
def _yol(P):
    A = egri(np.array(P, float), 240); d = np.diff(A, axis=0); m = (A[1:]+A[:-1])/2; b = .93*(m[:, 1]-1736); s = np.r_[0, np.cumsum(np.hypot(d[:, 0]/b, d[:, 1]*1612/(m[:, 1]-1736)**2))]; return s, A[:, 0], A[:, 1]
def konum(P, s_):
    s, X, Y = _yol(P); s_ = kis(s_, s[0], s[-1]); x, y = float(np.interp(s_, s, X)), float(np.interp(s_, s, Y)); e = .12; a, b = kis(s_-e, s[0], s[-1]), kis(s_+e, s[0], s[-1]); g = max(b-a, 1e-6); return x, y, (float(np.interp(b, s, X))-float(np.interp(a, s, X)))/g/B_(y), (float(np.interp(b, s, Y))-float(np.interp(a, s, Y)))/g/B_(y)
def git_(P, V, t, t0=None, x45=None, t45=45.):
    """t anında yeri; x45 verilirse t45'te o x'te olur"""
    if x45 is not None: s, X, Y = _yol(P); i = int(np.argmin(np.abs(X-x45))); t0 = t45-s[i]/V
    s_ = (t-t0)*V; return (s_, *konum(P, s_)) if s_ > 0 else None
KIR, MAV, YES, MOR, TUR = (.62, .66, 1.12), (1.25, .92, .62), (.72, 1.05, .70), (1.05, .72, .92), (1.18, 1.10, .66)      # giysi renkleri (BGR çarpanı)
KAHK, GUL_ = 'kahkaha', 'gul'
def cik_yol(ly, x1=60, dx=0): u = lambda x: ly+(1998-ly)*max(0., (x-1950)/640.)**1.0 if x > 1950 else ly+(1950-x)*.055; return ((2652+dx, 1981), (2590, 1994), *[(x, u(x)) for x in (2480, 2300, 2120, 1950, 1700, 1450, 1200, 800, 400, 0) if x > x1+60], (x1, u(x1)))
CIKAN = [('23', 2086, 1.02, None, 2060), ('k3', 2040, .98, None, 2110), ('20', 2150, 1.05, None, 2150), ('bk', 2060, 1.0, KIR, 2190), ('21', 2118, .94, KIR, 2240), ('17', 2030, .96, TUR, 2210), ('20', 2076, 1.0, YES, 2330), ('k3', 2140, .92, KIR, 2380), ('23', 2048, .98, MAV, 2290), ('bk', 2104, .95, MOR, 2450), ('21', 2036, .92, None, 2400), ('20', 2120, .95, MOR, 2520), ('17', 2060, .92, None, 2480)]
COCUK = [(None, .20, 1.34, ((2650, 1980), (2560, 2008), (2340, 2120), (1850, 2350), (1100, 2470), (0, 2520))), ('bor', .36, 1.20, ((2640, 1980), (2520, 2014), (2250, 2090), (1850, 2200), (1560, 2262))), ('lac', .52, 1.10, ((2662, 1980), (2570, 2010), (2300, 2050), (1800, 2085), (1200, 2120), (300, 2170)))]
ONCE = [  # geri çekilince görünenler: çoktan kumda (no, 45. saniyedeki x, y, hız, giysi); sağdakiler kadraja sonradan girer
    ('bk', 1640, 2010, .78, KIR), ('23', 1330, 2024, .72, MOR), ('17', 1120, 2008, .70, None), ('21', 905, 2020, .66, YES), ('20', 720, 2036, .66, None),
    ]
def duz_yol(x, y): return ((x+1500, y-10), (x+700, y-4), (x, y), (x-700, y+6), (x-1700, y+14), (x-3600, y+24))
def halk(K, k, t, q):
    """kapıdan çıkanlar ve kumdakiler; uzaktan yakına"""
    L = []; X, Y, z = k; son = q.t3+.95; ks = q.t3+.55
    for i, (no, x, y, V, gy) in enumerate(ONCE):
        if t < q.tACT+.45 or t > ks+5: continue
        r = git_(duz_yol(x, y), V, t, x45=x)
        if r: L.append((r[2], lambda no=no, r=r, V=V, gy=gy, i=i: yuru(K, no, k, t, r[1], r[2], B_(r[2])*(1+.05*math.sin(i*2.3)), r[0]/.76+i*.37, r[3], r[4], ifad(KAHK if i % 3 == 0 else GUL_), giysi=gy)))
    for i, (no, ly, V, gy, xs) in enumerate(CIKAN):
        t0 = q.tACT+.55+i*.150; P = cik_yol(ly, xs, 14*math.sin(i*2.1)); r = git_(P, V, t, t0)
        if r is None: continue
        yr = float(sg(_yol(P)[0][-1]-r[0], -.02, .25)); r = (min(r[0], _yol(P)[0][-1]), *r[1:])
        g = float(sg(r[0], .02, .38)); L.append((r[2]-(300 if g < 1 else 0), lambda no=no, r=r, V=V, gy=gy, i=i, g=g, yr=yr: yuru(K, no, k, t, r[1], r[2], B_(r[2])*(1+.05*math.sin(i*1.7+1)), r[0]/.76+i*.43, r[3], r[4], ifad(KAHK if i % 2 == 0 else GUL_), giysi=gy, ton=(.42+.58*g,)*3, adim=.38*yr)))
    for i, (tip, d, V, P) in enumerate(COCUK):
        t0 = q.tACT+d; r = git_(P, V, t, t0)
        if r is None or (i == 1 and t > q.t3-.25): continue
        yk = float(sg(_yol(P)[0][-1]-r[0], .0, .3))
        g = float(sg(r[0], .02, .30)); w = 2*math.pi*(r[0]/(.62*1.55)); L.append((r[2], lambda tip=tip, r=r, g=g, w=w, i=i, yk=yk: kos(K, k, t, r[1], r[2], B_(r[2])*COC, r[0]/(.62*1.55)+i*.3, -1, yk, adim=yk, tip=tip, ton=(.45+.55*g,)*3, gul=1., agiz=.75, kas=.7, bakis=(.6, -.1), sol=('avuc', -.55+.45*math.sin(w), .75), sag=('avuc', 2.2+.5*math.sin(w+math.pi), .8))))
    for _, f in sorted(L, key=lambda e: e[0]): f()
ICERI = [('23', 2618, 1972, .92, .50), ('17', 2700, 1971, .94, .46), ('20', 2660, 1976, .97, .66), ('k3', 2606, 1978, .88, .74), ('21', 2708, 1979, .96, .78)]
def kapi_ici(K, k, t, q):
    """parmaklığın ardında bekleşenler (kapının karanlığında, maskeyle)"""
    if t > q.tACT+1.5: return
    m = kapi_maske(k)[..., None]; F, E = K; P = (F.copy(), E.copy()); P[0][:] *= .55
    for i, (no, x, y, b, g) in enumerate(ICERI):
        if t >= q.tACT+.55+i*.150: continue
        it = .03*math.sin(t*5.2+i*2.1)+.05*O.zarf(t, q.tACT-.12, .08, .10, .2); yuru(P, no, k, t, x+3*math.sin(t*3.1+i*1.9), y, B_(1981)*b, .30, -1., 0., ifad('merak' if t < q.tACT else GUL_), adim=0., egil=.05+it, ton=(g, g, g*1.03), temas=0)
    for i, (tip, d, V, _) in enumerate(COCUK):
        if t < q.tACT+d: kos(P, k, t, (2632, 2672, 2655)[i]+2*math.sin(t*6+i*2), 1981, B_(1981)*COC*1.06, .15, -1, 0., adim=0., bob=abs(math.sin(t*7+i))*3., tip=tip, ton=(.80, .80, .82), gul=.6, agiz=.3, kas=.7, bakis=(.2, -.7 if t > q.tACT-.1 else 0.), egil=.02, sol=('tut', -.9, .5), sag=('tut', -2.2, -.5), temas=0)
    F *= 1-m; F += P[0]*m; E *= 1-m; E += P[1]*m
def parmaklik(t, q): return kis(.05*O.vur(t, q.tACT-.16, .10, 0, .25)+.11*O.vur(t, q.tACT-.01, .09, 0, .2)+.86*O.vur(t, q.tACT+.13, .26, 0, .03), 0, 1.02)
def buyuk(K, k, t, q):
    """önden geçen iki üç büyük gülen yüz: adımıyla iner çıkar"""
    for no, x0, x1, ta, tb, y, sc, on, ay_, eg, faz in (('03', 1830, 640, q.tCOC-.67, q.t3-.05, 3820, 2.45, 'l_kisi_', False, .02, .4), ('k3', 3330, 2150, q.tCOC-.62, q.t3+.05, 3760, 2.45, 'x_kisi_', False, -.02, 0.)):
        if not ta < t < tb+1.4: continue
        X, Y, z = k; fk = max(1., z/.95)**2.1 if t > q.tKUM else 1.; u = min(1., (t-ta)/(tb-ta)); x = x0+(x1-x0)*u; x, y, sc = X+(x-X)*fk, y+(y-3000)*(fk-1)*.55, sc*fk**.8; f = t*1.75+faz; ad_ = '03' if on == 'x_kisi_' else no; ag = .55+.45*abs(math.sin(t*6.1+faz*5)); fc = {**ifad(KAHK), 'ag': ag, 'bx': .5*math.sin(t*1.7+faz*4)}
        levhali(K, ad_, k, t, x, y-13*abs(math.sin(math.pi*f))*sc, sc, egil=eg+.022*math.sin(math.pi*f), bas_rot=.05*math.sin(2*math.pi*f+.6), on=on, ifade=fc, golge=0., k=4., ayna=ay_) if on == 'l_kisi_' else _kadin(K, k, t, x, y-13*abs(math.sin(math.pi*f))*sc, sc, eg+.022*math.sin(math.pi*f), .05*math.sin(2*math.pi*f+.6), fc)
def _kadin(K, k, t, x, y, sc, egil, br, fc):
    from s_C_halk import hafif, _eyuz
    p = hafif('x_kisi_03', 4.); z = k[2]*S*sc; P, Q = O.omurga(p, t, egil, 0., 1., 2.); koy(K, p, x, y, k, sc=sc, kukla=(P, Q)); b = _eyuz('k3', fc, z); hx, hy, ha = O.tasi(P, Q, *b.mil); koy(K, b, x+(hx-p.mil[0])*sc, y+(hy-p.mil[1])*sc, k, sc=sc, rot=ha+br)
# ---------- boş kamp
KAMP = [  # (no, x, y, geliş anı t3'e göre, giysi, faz)
    ('k3', 1010, 2106, .10, None, 0.), ('21', 1215, 2124, .35, None, .3), ('20', 1372, 2140, .20, None, .5), ('23', 1092, 2066, -.30, MOR, .2), ('bk', 1590, 2090, -1.35, None, .8)]
CADIR, GEMI = (1800., 2196., 352.), ((596., 2062., 345.), (872., 1996., 235.))
def altin(K, k, t, q):
    F, E = K; x, y, b = CADIR; u = kis((t-q.tASL+.02)/max(.4, q.tSUA+.16-q.tASL)); s_ = kis((t-q.tGEM+.10)/.62)
    if u > 0 and s_ < 1:
        p = MS.resim('sC_cadir'); sc = b/p.boy; yy_ = y+(p.mil[1]-p.y0-p.boy)*sc
        MS.ciz(K, 'sC_cadir', k, u, x, yy_, sc=sc, ortu=.93) if s_ <= 0 else MS.dagit(K, 'sC_cadir', k, s_, ruzgar=(420, -160), x=x, y=yy_, sc=sc, ortu=.93*(1-s_), parlak=.8, tane=9000)
    for i, (x, y, b) in enumerate(GEMI):
        u = kis((t-q.tGEM+.06-i*.20)/.55); so = kis((t-q.tGOL-.05-i*.05)/.42)
        if u > 0 and so < 1: p = MS.resim('m_gemi_2'); sc = b/p.boy; MS.ciz(K, 'm_gemi_2', k, u, x, y+(p.mil[1]-p.y0-p.boy)*sc*.965, sc=sc, sx=-1 if i == 1 else 1, ortu=.95*(1-so), a=1-so, parlak=.72, rot=.006*math.sin(t*1.3+i))
def don_(t, L):
    """başın dönüşü: L [(an, sağ mı)] -> (ters mi, sx)"""
    s = L[0][1]; sx = 1.
    for a, v in L[1:]:
        if v == s: continue
        w = (t-a)/.17
        if w >= 1: s = v
        elif w > 0: sx = max(.58, abs(1-2*w)); s = v if w > .5 else s
        if 0 < w < 1: break
    return bool(s), sx
def kamp(K, k, t, q):
    """boş kampı gezenler: önce birbirlerine, sonra çadırın yerine, sonra gemilerin yerine bakarlar; gölge düşünce susup başlarını kaldırırlar, bazısı toynağa yürür"""
    L = []; go = q.tGOL+.30; su = lambda g: O.vur(t, go+g, .20, .06, .1)
    for i, (no, x, y, _, gy, fz) in enumerate(KAMP):
        ta_ = q.t3+KAMP[i][3]; kl = max(0., ta_-t); xi = x+.55*B_(y)*(kl+.16*(1-math.exp(-kl/.16))*0); yur = float(sg(kl, -.02, .22)); f = -(xi-x)/B_(y)/.76+fz
        P = None
        if i in (2, 1, 0) and t > go+.25:            # toynağa yürür
            hx, hy = {2: (380, 2116), 1: (867, 2098), 0: (482, 2050)}[i]; V = {2: 1.15, 1: .72, 0: .5}[i]; t0 = go+.30+.22*(2-i); P = ((x, y), (x*.6+hx*.4, y*.6+hy*.4), (hx, hy)); r = git_(P, V, t, t0)
            if r and i != 0: s, X_, Y_ = _yol(P); kal_ = s[-1]-r[0]; xi, y = r[1], r[2]; yur = float(sg(kal_, -.02, .22)); f = min(r[0], s[-1])/.76+fz
        sag = don_(t, [(0, i in (1, 3)), (q.tBIR+.1*i, i in (0, 2, 4)), (q.tASL-.10+.07*i, True), (q.tGEM-.12+.06*i, False), (go+.05*i, False)]); kon = max(0., math.sin(t*9+i*2.4)*math.sin(t*3.1+i))*(1-su(.05*i))*(1 if q.tBIR-.2 < t < q.tGOL else .4); sr = su(.07*i); vr = sum(O.vur(t, v-.05, .06, .3, .0)-O.vur(t, v+.04, .16, 0, .1) for v in q.tVUR) if i == 2 else 0.
        fc = kar({**ifad(GUL_), 'ag': .25+.7*kon}, ifad('irkil', by=-.9, ag=.30), min(1., sr)); L.append((y, lambda no=no, xi=xi, y=y, gy=gy, f=f, yur=yur, fc=fc, sag=sag, sr=sr, i=i, vr=vr: yuru(K, no, k, t, xi, y, B_(y)*(1+.03*math.sin(i*2.)), f, -1., 0., fc, adim=.38*yur, egil=.05+.02*math.sin(t*1.4+i)+.045*math.sin(t*2.7+i*1.9)*(1-sr)*(1-yur)*float(sg(t, q.tBIR-.2, q.tBIR+.2))-.045*sr*(1-yur)+.17*vr, bas=-.16*sr*(1-.6*yur)+.07*math.sin(t*2.1+i*1.7)*(1-sr)*(1-yur)+.10*O.zarf(t, q.tGOS+.25*((i*2) % 5), .15, .25, .25), giysi=gy, don=sag if yur < .3 else None)))
    # iki çocuk: biri düşman miğferiyle kör yürür, kazığa toslar; öteki parmağıyla gösterir
    tb = q.t3+.72; ta = tb-.86; tc = tb+.46; u = kis((t-ta)/(tb-ta)); kal = O.vur(t, tc, .22, .1, .12); x1, y1 = 1168+122*u, 2246-20*u; TY = ((1290, 2226), (960, 2212), (622, 2150)); r2 = git_(TY, 1.35, t, go+.18); ko = r2 is not None and t < q.t4+1.2; yk = 1.
    carp = O.zarf(t, tb, .04, .06, .30); sr = su(.0); sc = B_(y1)*COC
    if t > q.tACT+.45:
        if ko: s, X_, Y_ = _yol(TY); yk = float(sg(s[-1]-r2[0], .0, .3)); x1, y1 = r2[1], r2[2]; sc = B_(y1)*COC
        elif t > go+.18: x1, y1, yk = *TY[-1], 0.; sc = B_(y1)*COC
        fz = r2[0]/(.62*1.5) if ko else (t-ta)*2.0 if t < tb else .30; saga = t < go; hz = yk if ko else 0.; gz = (.9, -.1) if q.tASL < t < q.tGEM else (-.9, -.1) if t < go and t > q.tGEM else (.1, -1.2) if t > go else (.3, 0.); bakan = 1 if (saga and not q.tGEM < t < go) else -1
        def mig(K, B):                               # miğfer başta: kör yürürken gözüne inmiş, sonra alnına kalkar
            hx, hy, hr = B['bas']; fall = 0. if t < q.tVUR[0]+9 else 0.; s2 = sc*1.05; koy(K, 'sC_migfer', hx+(2-7*kal)*s2*bakan, hy-(12+30*kal)*s2-2.2*abs(math.sin(t*9))*(t < tb)*s2, k, s2*.70, (-.42*kal*bakan)+.20*carp*math.sin(t*50))
        el_ = dict(sol=('avuc', -.25+.2*math.sin(t*5), -.3), sag=('avuc', -.10+.2*math.sin(t*5+2), .3)) if t < tb+.1 else dict(sol=('avuc', 1.9, -.6), sag=('avuc', 1.2, .6)) if not ko else dict(sol=('avuc', -.55+.45*math.sin(fz*6.28), .75), sag=('avuc', 2.2+.5*math.sin(fz*6.28+3.1), .8))
        def ciz1(): B = kos(K, k, t, x1-9*carp*(sc/1.4), y1, sc, fz, bakan if not ko and t < go else -1, hz, adim=(yk if ko else 1. if ta < t < tb else 0.), bob=None if (ko or t < tb) else 0., tip='sar', gul=0. if t < tc or sr > .5 else 1., agiz=.8*kal*(1-sr)+.45*sr, kas=.8 if sr < .5 else .5, bakis=gz, kirp=0., egil=.03 if not ko else None, bas=-.12*sr, **el_); mig(K, B)
        L.append((y1, ciz1))
        if tb < t < tb+.6: L.append((2300, lambda: O.kivilcim(K[0], k, 1322, y1-150*sc, t, tb+.01, n=14, hiz=230, sure=.45, r=2.6, tohum=3, aci=-1.57, yay_=1.5)))
        x2, y2 = 1560, 2262; P2 = ((1560, 2262), (1150, 2250), (772, 2172)); r3 = git_(P2, 1.30, t, go+.34); k3_ = 0.
        if r3: s, X_, Y_ = _yol(P2); x2, y2 = r3[1], r3[2]; k3_ = float(sg(s[-1]-r3[0], .0, .3))
        gu = O.vur(t, tb+.08, .2, 0, .1)*(1-float(sg(t, q.tBIR+.6, q.tBIR+1.0))); ti = float(sg(t, q.tASL-.06, q.tASL+.12)); tg = float(sg(t, q.tGEM-.10, q.tGEM+.10)); y_sag = (q.tASL-.05 < t < q.tGEM-.02); ho = abs(math.sin((t-tb)*10))*9*gu; s2 = B_(y2)*COC*1.03; sr2 = su(.12); yn2 = 1 if q.tGOS+.36 <= t < q.tGEM-.04 else -1
        ka = kf(t, [(q.tBIR-.24, 1.9), (q.tBIR-.06, .10), (q.tGOS+.22, .10), (q.tGOS+.36, 1.7), (q.tGOS+.54, -.62), (q.tASL-.42, -.62), (q.tASL-.26, 1.5), (q.tASL-.04, -.30), (q.tGEM-.18, -.30), (q.tGEM-.04, 1.6), (q.tGEM+.14, -.30), (go+.12, -.30), (go+.32, 1.9)]); gos = ka < 1.2; kol = ('dokun' if gos else 'avuc', ka+(.05*math.sin(t*7) if gos else 0.), .05 if gos else .05-.55*float(sg(ka, 1.2, 1.9)))
        def ciz2(): kos(K, k, t, x2, y2, s2, r3[0]/(.62*1.5) if k3_ > .02 else .30, yn2 if t < go else -1, k3_, adim=k3_, bob=None if k3_ > .02 else ho, tip='bor', gul=1. if sr2 < .5 else 0., agiz=.85*max(gu, .35)*(1-sr2)+.4*sr2, kas=.8, bakis=(.8, -.1) if t < go else (.2, -1.2), egil=(.10*gu if k3_ < .02 else None), bas=.10*gu-.12*sr2, sag=kol, sol=('avuc', 1.6, -.6))
        if t > q.t3-.25: L.append((y2, ciz2))
    for _, f in sorted(L, key=lambda e: e[0]): f()
# ---------- dev toynak
def yer_(x, y): return AT0[0]+x*ATS, AT0[1]+y*ATS
def toynak(K, k, t, q):
    F, E = K; X, Y, z = k
    if AT0[0]+1060*ATS < X-960/z: return
    koy(K, 'sC_toynak', AT0[0]-330, 2012, k, ATS*.80, ton=(.92, .92, .92))      # öteki ön bacak, biraz arkada
    for cx, cy, rx, ry, g in ((338, 2, 330, 46, .85), (470, 10, 420, 80, .35)): ex, ey = yer_(cx, cy); ex, ey = (ex-X)*z*S+W/2, (ey-Y)*z*S+H/2; a, b = rx*ATS*z*S, ry*ATS*z*S; F *= (1-g*np.exp(-(((xx-ex)/a)**2+((yy-ey)/b)**2)*1.3))[..., None]
    koy(K, 'sC_toynak', *AT0, k, ATS, ton=(1.26, 1.29, 1.32))
    v = q.tVUR[0]+.03                                 # kabuk: vurunca kalkar, düşer
    if t > v:
        wx, wy = yer_(330, -236); koy(K, 'sC_yonga', wx, wy, k, ATS*1.02, -.12, ton=(1.40, 1.36, 1.32)); u = t-v; hy = wy-60*u*3+900*u*u; dus = min(1., u/.62); yb = yer_(0, 14)[1]
        koy(K, 'sC_kabuk', wx+150*min(u, .62), min(hy, yb), k, ATS*1.02, -.12+4.2*min(u, .60), sy=1. if hy < yb else .38, ton=(1.26, 1.30, 1.34))
        O.kivilcim(F, k, wx, wy, t, v, n=16, hiz=260, sure=.4, r=2.6, tohum=5, aci=-.6, yay_=1.6)
    kum_(F, k)
@functools.lru_cache(1)
def _kum_sirt():
    r = np.random.default_rng(9); x = np.linspace(66, 604, 90); u = (x-66)/538.; ty = 6-19*np.sin(np.pi*u)**.45*(.55+.45*np.abs(np.sin(x/23.)*np.sin(x/9.7+1)))+r.normal(0, 1.1, 90); al = 22+15*np.sin(np.pi*u)**.6; return x, ty, al, [(r.uniform(80, 585), r.random(), r.uniform(12, 30)) for _ in range(46)]
def kum_(F, k):
    """toynağın gömüldüğü kum: tabanı örten alçak sırt, kendi koyu vuruşlarıyla"""
    X, Y, z = k; x, ty, al, V = _kum_sirt(); w = lambda a, b: (np.stack([AT0[0]+np.asarray(a)*ATS, AT0[1]+np.asarray(b)*ATS], -1)-(X, Y))*z*S+(W/2, H/2); P = np.vstack([w(x, ty), w(x, al)[::-1]]); x0, y0 = np.floor(P.min(0)-8*S).astype(int).clip(0); x1, y1 = np.ceil(P.max(0)+8*S).astype(int); x1, y1 = min(W, x1), min(H, y1)
    if x1-x0 < 4 or y1-y0 < 4: return
    m = np.zeros((y1-y0, x1-x0), np.uint8); cv2.fillPoly(m, [np.round((P-(x0, y0))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(f32)/255; g = np.clip((np.arange(y0, y1)-w(300, -14)[1])/max(1., w(300, 34)[1]-w(300, -14)[1]), 0, 1)[:, None]; m = m*(1-g**2.2); f = F[y0:y1, x0:x1]; c = np.array((.40, .575, .70), f32)*(1.10-.22*g[..., None]); f *= 1-m[..., None]; f += c*m[..., None]
    cizgi(F, w(x, ty-1.2), 2.6*ATS*z*S, (.10, .13, .15), .85, uc=(.1, .1))
    for a, v, b in V: ya = float(np.interp(a, x, ty))+4+v*18; cizgi(F, w([a, a+b*.5, a+b], [ya, ya-1.5, ya+1.5]), 3.0*ATS*z*S, (.13, .19, .235), .8, uc=(.4, .4))
def sahil(t, q):
    k = kam_(t, q); X, Y, z = k; K = duzey_ciz(levha('sC_kumsal'), k, cv2.BORDER_REFLECT_101); K = (K[0].copy(), K[1].copy()); F, E = K
    if t < q.tKUM+.6:
        kapi_ici(K, k, t, q); kapi(K, k, parmaklik(t, q), kemer=False)
    sab = float(sg(t, q.tACT+.4, q.tKUM)); F *= np.array((1.05, 1.05, 1.04), f32)*(1+.08*sab)
    if t < q.tKMP+3: halk(K, k, t, q)
    if q.tASL-.1 < t < q.tGOL+.8: altin(K, k, t, q)
    if t > q.tGEM-.15: toynak(K, k, t, q)
    if t > q.tACT+.45: kamp(K, k, t, q)
    if q.tCOC-.7 < t < q.t3+1.6: buyuk(K, k, t, q)
    if t < q.tACT+1.2: O.toz(F, k, 2660, 1984, t, q.tACT+.30, en=110, yuk=26, n=16, sure=1.0, guc=.5, renk=(.50, .62, .70), tohum=3)
    gu = kis((t-q.tGOL-.12)/.62)                          # gölge soldan ilerler, sonra atın ayağının çevresinde kalır
    if gu > 0: kn = np.clip((gu*3.0-1.15-(uu*.92+vv*.22)-.62*float(sg(t, q.tGOL+.5, q.t4+.2)))*1.5, 0, 1); kn = kn*kn*(3-2*kn); F *= (1-.26*kn)[..., None]*(1-np.array((-.01, .04, .07), f32)*kn[..., None])
    isikla(K, t, kf(t, [(q.tKAP, -.2), (q.tKUM, -.6), (q.tASL, .3), (q.tGEM, -.5), (q.t4, .4)]), -.6, guc=.80, altin=1., cam=.6); return yolbul(parla(F, .90, 16, .26), lambda s_: kam_(s_, q), t, 30, .15)
if __name__ == '__main__':
    import sys, time, s_C as C
    T = []
    if sys.argv[2] == 'kirp':                         # kirp t x0 y0 x1 y1 ...: tam boyda kırpma (1080p px)
        a = list(map(float, sys.argv[3:]))
        for i in range(0, len(a), 5): G = bitir(sahil(a[i], C.q), int(a[i]*30)); x0, y0, x1, y1 = [int(v*S) for v in a[i+1:i+5]]; c = G[y0:y1, x0:x1]; h_ = 760; T.append(cv2.resize(c, (int(c.shape[1]*h_/c.shape[0]), h_), interpolation=cv2.INTER_AREA))
        cv2.imwrite(sys.argv[1], np.hstack(T), [1, 90]); sys.exit()
    for t in map(float, sys.argv[2:]): t0 = time.time(); G = bitir(sahil(t, C.q), int(t*30)); print(t, round(time.time()-t0, 2), flush=True); T.append(cv2.resize(G, (854, 480), interpolation=cv2.INTER_AREA))
    while len(T) % 3: T.append(T[-1]*0)
    cv2.imwrite(sys.argv[1], np.vstack([np.hstack(T[i:i+3]) for i in range(0, len(T), 3)]), [1, 90])
