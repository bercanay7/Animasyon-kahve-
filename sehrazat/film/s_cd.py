"""C: şehir, sönen pencereler. D: vezirin evi, ışıktan çizilen baba ve iki kız."""
from sahne import *
C0, C2, C3, C4, CS = B['C'], Z['C02'][0], Z['C03'][0], Z['C04'][0], AN['Cson']; SAO = sz('C01', 'öldürttü')+.15
_ilk = [i for i in range(N_K) if 640 < PK[i, 1] < 830 and 680 < PK[i, 0] < 1240]; _sec = []
for i in _ilk:
    if len(_sec) < 7 and all(np.hypot(*(PK[i, :2]-PK[j, :2])) > 95 for j in _sec): _sec.append(i)
KIR = [C2+.9+j*(C3-C2-1.4)/len(_sec) for j in range(len(_sec))]; _a = C3+.1; KIR2 = []
for d in (.0, .66, .55, .47, .36, .28, .22, .19, .18, .17, .17): _a += d; KIR2.append(_a)
_DER = [.97]*(len(KIR)+4)+[.52, .38, .30, .26, .24, .22, .20]                  # hızlanınca kapak kısılır: tam kare saniyede üçten çok yanıp sönmesin (ışığa duyarlı izleyici)
_n = [6, 14, 30, 56, 86, 118, 140, 150, 145, 130]; _n.append(N_K-len(_sec)-sum(_n)); SON_AN = np.zeros(N_K); _k = [i for i in range(N_K) if i not in _sec]; SON_AN[_sec] = KIR; _j = 0
for a, n in zip(KIR2, _n): SON_AN[_k[_j:_j+n]] = a+np.linspace(-.05, .16, n); _j += n
_r = np.random.default_rng(5); _KV = _r.uniform(0, 1, (N_K, 3)); GIT = C4+.2+_r.uniform(0, 1, len(PB))*(Z['C04'][1]-C4-.6)
def yanan(t): return np.clip((SON_AN-t)/.10, 0, 1)
def kivilcim(t, L=2.3):
    """sönen pencerenin ışığı kıvılcım olur, içeri (bize) süzülür"""
    u = (t-SON_AN)/L; q = np.nonzero((u > 0) & (u < 1))[0]; O = []
    for i in q: w = u[i]; e = w**1.7; x, y, b = PK[i]; O.append((x+(_KV[i, 0]-.5)*700*e+18*math.sin(w*9+i), y-90*math.sin(w*2.4)+(_KV[i, 1]*.7+.25)*900*e, 2.2+11*e*(.5+_KV[i, 2]), min(1, w*9)*(1-e**3)*.9))
    if 0 < (t-SAO)/3 < 1: w = (t-SAO)/3; e = w**1.7; x, y, b = SARAY; O.append((x+240*e+20*math.sin(w*9), y-120*math.sin(w*2.4)+620*e, 3+13*e, min(1, w*9)*(1-e**3)))
    return O
def C(t):
    b = anahtar(t, [(C0, dict(x=960, y=540, z=0., c=1.0)), (C0+2.6, dict(z=.03)), (SAO-.5, dict(x=720, y=560, z=.52, c=1.4)), (SAO+1.0, dict(x=715, y=562, z=.56, c=1.45)), (C2+.8, dict(x=960, y=728, z=.86, c=1.9)), (C3-.3, dict(x=960, y=720, z=.80, c=1.85)), (KIR2[-1]+.3, dict(x=960, y=540, z=0., c=1.0)), (C4, dict(x=985, y=530, z=.02)), (Z['C04'][1]-1.6, dict(x=1400, y=430, z=.50, c=1.5)), (CS-1.5, dict(x=1390, y=440, z=.50, c=1.5)), (CS-.75, dict(x=VEV[0], y=VEV[1]-3, z=1.1, c=2.2)), (CS+.35, dict(z=3.35, c=6.))]); b['z'] = math.exp(b['z'])
    kv = np.clip((t-GIT-.3)/5.2, 0, 1); kv = kv[kv > 0]; im = sehir(t, yanan(t), np.clip((GIT-t)/.5, 0, 1), saray=float(np.clip((SAO-t)/.12, 0, 1)), kervan=kv if len(kv) else None, bak=(b['x']+4*math.sin(t*.5)/b['z'], b['y']+3*math.sin(t*.7)/b['z'], b['z']), kivil=kivilcim(t))
    T = Tuval(); cerceve(T, b['c'], isik=.9); eller(T, t, 'diz', y=20+260*ss((b['c']-2)/3), isik=.62); im = uzerine(im, T, .62, t=t); im = bitir(im, t, ton=1.+1.2*ss((t-CS+.5)/.8)); return goz_kapagi(im, max(d*goz_kirp(t, [a], .15) for a, d in zip(KIR+KIR2, _DER)))
# ------------------------------------------------------------------ D
D1, D2, D3, D4, D5, D6, DS = [Z[f'D0{i}'][0] for i in range(1, 7)]+[AN['Dson']]; VZ = dict(rk=VEZ, baslik='kavuk', sakal='uzun'); Y0 = 78.; BOY = 1.42; CX = -200.; VX = 170.; GX = 130.
YAL, KIZ, KOR, VAZ, YAO, BUR = sz('D04', 'yalvardı'), sz('D04', 'kızdı'), sz('D04', 'korkuttu'), sz('D04', 'vazgeçmedi'), sz('D04', 'Ya'), sz('D04', 'burada'); ACI = sz('D05', 'unutmadığı'); PLN = sz('D05', 'planı')
def _ev_isik(p, x, y, s, al):
    """vezirin evi: ışıktan çizgilerle kapı ve pencere"""
    with p.yer(x, y, s), p.kat(al):
        for q in ([(-120, 0), (-120, 150), (-60, 170), (0, 205), (60, 170), (120, 150), (120, 0)],): p.cz(q, 5, AMB, .8, .8)
        d = egri([(-34, 0), (-34, 66), (-22, 92), (0, 106), (22, 92), (34, 66), (34, 0)], False, .5); d.close(); p.dol(d, ((0, 0), (0, 106), SARI, AMB), .85)
        for a in (-76, 76): w = egri([(a-14, 70), (a-14, 96), (a, 114), (a+14, 96), (a+14, 70)], False, .5); w.close(); p.dol(w, SARI)
_KIT = [(x, 96+r_*66, w, h, c) for r_ in range(4) for x, w, h, c in (lambda g: [(-385+i*25.5+g.uniform(-2, 2), g.uniform(15, 22), g.uniform(36, 54), int(g.integers(0, 6))) for i in range(31)])(np.random.default_rng(40+r_))]
def raf(p, t, al, acil):
    """bin kitaplık raflar; acil 0..1: kitaplar tek tek açılır, içleri ışır"""
    C_ = (NARC, TUR, LACI, YESK, AMB, R('5d2a4a'))
    with p.kat(al):
        for r_ in range(5): p.cz([(-398, 92+r_*66), (0, 91+r_*66), (398, 92+r_*66)], 4.4, AMB, .9, .9, al=.7)
        for i, (x, y, w, h, c) in enumerate(_KIT):
            g = ss(acil*2.2-(i*37 % 124)/124*1.2); p.dol(egri([(x, y-2), (x+w, y-2), (x+w, y+h), (x, y+h)], True, .1), C_[c], .75)
            p.cz([(x+3, y+h*.75), (x+w-3, y+h*.75)], 2., SARI, .9, .9, al=.7)
        for i, (x, y, w, h, c) in enumerate(_KIT):
            g = ss(acil*2.2-(i*37 % 124)/124*1.2)
            if g > 0 and i % 3 == 0:
                X, W_, Y = x+w/2, 24*g, y+h*.30+7*g; q = egri([(X, Y-14), (X-W_*.5, Y-9), (X-W_, Y-11), (X-W_, Y+18), (X-W_*.5, Y+21), (X, Y+15), (X+W_*.5, Y+21), (X+W_, Y+18), (X+W_, Y-11), (X+W_*.5, Y-9)], True, .3); p.dol(q, ((X-W_, Y), (X+W_, Y), SARI, AK), g*(.86+.1*math.sin(t*4+i))); p.cz([(X, Y-13), (X, Y+14)], 2, KOY, al=g); [p.cz([(X+d*W_*.25, Y+10-j*7), (X+d*W_*.82, Y+11-j*7)], 1.6, R('5a2412'), .8, .8, al=g*.8) for d in (-1, 1) for j in range(3)]
def _sac(t, n=N_ISIK):
    """raflardan kızın saçına süzülen, saçında kalan benekler: masal düzleminde yer ve güç"""
    g = _h[:n]; a = ACI+.3+g[:, 0]*3.0; w = np.clip((t-a)/1.5, 0, 1); w = w*w*(3-2*w); i = (g[:, 1]*(len(_KIT)//3)).astype(int)*3; K = np.array([(x+9, y+30) for x, y, *_ in _KIT])[i]; th = g[:, 2]*6.283; rr = np.sqrt(g[:, 3]); sx, sy = GX+BOY*(-12+np.cos(th)*rr*15-rr*np.maximum(0, -np.sin(th))*8), Y0+BOY*(118+np.sin(th)*rr*32); S = np.stack([sx, sy], -1); P = K+(S-K)*w[:, None]; P[:, 1] += np.sin(np.pi*w)*40; return P, np.where(t > a, 1.1*np.sin(np.pi*np.clip((t-a)/1.5, 0, 1))+.10*w*(.6+.8*np.sin(t*3+g[:, 1]*40)**2), 0.)
def profil(p, x, ay, r, sac, ort, kaf, t, soz=0., s=1., al=1.):
    """koca profil yüz; ay=1 sağa bakar. Örtünün önü, yüz ve uzanan el ortadaki fenerin kenarıdır"""
    d = 3.*soz; KS = R('7a3418')
    with p.yer(x, 60*(1-s), s, 0, ay), p.kat(al):
        p.dol(egri([(-420, 50), (-392, 330), (-316, 424), (-206, 456), (-122, 446), (-78, 420), (-66, 396), (-92, 380), (-150, 330), (-200, 200), (-190, 50)], True, .45), ((-420, 0), (-80, 0), ort, ort))         # örtü, arka
        yz = egri([(-300, 50), (-300, 330), (-200, 424), (-116, 412), (-88, 384), (-79, 356), (-80, 334), (-86, 318), (-80, 302), (-68, 286), (-58, 273), (-63, 264), (-78, 260), (-79, 252), (-73, 245), (-78, 238-d*.4), (-75, 230-d), (-83, 221-d), (-82, 209-d), (-93, 197-d), (-116, 193-d*.6), (-152, 194), (-176, 186), (-184, 160), (-188, 110), (-196, 50)], True, .42); p.dol(yz, ((-270, 0), (-60, 0), *r))
        with p.icinde(yz): p.dol(elips(-136, 252, 30, 24), MERC, .22, 14); p.dol(egri([(-150, 196), (-210, 196), (-210, 60), (-186, 60), (-180, 150), (-172, 182)], True), R('c87a48'), .55, 9)
        p.dol(egri([(-312, 50), (-316, 330), (-232, 432), (-134, 424), (-92, 392), (-88, 380), (-122, 378), (-156, 346), (-170, 296), (-176, 240), (-198, 180), (-214, 110), (-222, 50)], True, .45), sac)
        for i in range(7): p.cz([(-104-i*17, 402+i*2), (-162-i*13, 366), (-182-i*14, 280), (-206-i*13, 180), (-232-i*11, 60)], 2.2, KOY, .1, .1, al=.55)
        p.cz([(-330, 414), (-214, 450), (-128, 441), (-84, 414), (-72, 396)], 9, SARI if ort != SARI else TUR, .4, .3); p.cz([(-330, 402), (-216, 437), (-132, 429), (-94, 404)], 2., KOY, .3, .3, al=.6)
        # kaş, göz, burun, dudak
        p.cz([(-148, 330), (-124, 343), (-98, 340), (-90, 332)], 6.5, KOY, .1, .4); g = egri([(-140, 299), (-122, 310), (-104, 309), (-95, 300), (-104, 292), (-122, 291)], True); p.dol(g, AK)
        with p.icinde(g): p.dol(elips(-105, 301, 9, 10), KS); p.dol(elips(-103, 301, 4.6, 6), KOY); p.dol(elips(-101, 304, 1.8, 2.), AK)
        p.cz([(-156, 296), (-140, 302), (-121, 313), (-103, 311), (-91, 301)], 5.6, KOY, .15, .5); p.cz([(-138, 296), (-120, 289), (-102, 291)], 2., KS, .3, .3); p.cz([(-134, 316), (-116, 322), (-100, 318)], 2., KS, .3, .3)
        p.cz([(-84, 276), (-86, 265), (-76, 263)], 2.6, KS, .4, .4); p.dol(egri([(-106, 239), (-90, 249), (-75, 247), (-79, 239-d*.3)], True, .35), R('b8322a')); p.dol(egri([(-106, 239), (-80, 238-d*.6), (-76, 230-d), (-90, 227-d*.8)], True, .35), MERC)
        p.dol(elips(-196, 262, 11, 19), r[0]); p.cz([(-192, 272), (-200, 262), (-194, 252)], 2.2, KS, .3, .3); p.cz([(-196, 243), (-198, 234)], 3, SARI); p.dol(egri([(-198, 236), (-190, 222), (-198, 208), (-206, 222)], True, .2), TURK)
        # boyun, yaka, uzanan kol
        p.dol(egri([(-430, 40), (-420, 96), (-300, 108), (-236, 110), (-196, 92), (-176, 40)], True, .4), kaf); p.cz([(-300, 112), (-236, 113), (-196, 94), (-184, 60)], 8, SARI, .5, .5)
        kl = uzuv([(-260, 50), (-160, 74), (-92, 106)], [84, 60, 40], 20); p.dol(kl, kaf); [p.cz([(-220+i*36, 66+i*8), (-200+i*36, 50+i*12)], 2.2, KOY, al=.5) for i in range(3)]
        p.dol(egri([(-94, 92), (-72, 104), (-58, 118), (-46, 136), (-36, 150), (-52, 154), (-78, 142), (-104, 122)], True, .4), r[1]); p.cz([(-106, 88), (-86, 104), (-98, 128)], 9, SARI, .9, .9)
        for i, (a, b) in enumerate(((-9, 171), (-5, 160), (-8, 149), (-16, 139))): p.dol(uzuv([(-56, 146-i*7), (-30, 154-i*7), (a, b)], [11, 10, 6.5], 12), r[1])
        for i in range(3): p.cz([(-44, 146-i*7), (-28, 150-i*7.5), (-12, 164-i*11)], 1.5, KS, .2, .4, al=.8)
        p.dol(uzuv([(-72, 140), (-62, 162), (-48, 178)], [14, 11, 7.5], 12), r[1])
_FB = [(0, 420), (24, 418), (56, 406), (82, 386), (74, 360), (76, 334), (82, 318), (76, 302), (64, 287), (55, 273), (62, 262), (74, 252), (70, 240), (76, 222), (76, 206), (64, 192), (44, 182), (18, 172), (8, 160), (14, 142), (0, 138)]
def D(t):
    """vezir ve iki kız tek bir sahnede sürer: kimse sönüp yeniden belirmez; vezir küçülür, dev olur, kapı olur"""
    k = kam(t, [(D1-1., dict(pitch=9.5, dz=-40, f=1.02, yaw=0)), (D1+4.5, dict(yaw=2, f=1.06)), (D2-.2, dict(yaw=1, f=1.06)), (D2+1.6, dict(yaw=-5, f=1.06)), (D3, dict(yaw=-4, f=1.12)), (D4-.3, dict(yaw=1, f=1.18)), (KIZ-.2, dict(yaw=4, f=1.16)), (KIZ+.6, dict(yaw=5, pitch=12.5, f=1.0)), (KOR+.5, dict(yaw=7, pitch=11, f=1.06)), (YAO-.1, dict(yaw=9, f=1.14)), (YAO+1.4, dict(yaw=11, pitch=11.5, f=1.6)), (D5-.4, dict(f=1.7)), (D5+.9, dict(yaw=6, pitch=11.5, f=1.0)), (ACI+.5, dict(f=1.06)), (PLN, dict(pitch=12, yaw=11, f=1.7)), (D6-.3, dict(f=1.85)), (D6+.7, dict(pitch=11.2, f=1.14, yaw=0)), (DS-1.3, dict(f=1.24)), (DS+.3, dict(f=1.8))], .8)
    p = Perde(); ben = None; f = lambda a, b, s=.5: ss((t-a)/s)*(1-ss((t-b)/s)); a1 = f(D1-1.2, D2-.4, .6)
    if a1 > 0:                                                            # vezir eve döner
        q = sz('D01', 'Bir'); yol(p, -395, 395, Y0, a1); _ev_isik(p, 232, Y0, 1.25, a1*ss((t-q+.8)/.8)); g = 1-ss((t-D1+.4)/.9)
        if g > 0: q = egri([(-120, 60), (-120, 250), (-70, 330), (0, 372), (70, 330), (120, 250), (120, 60)], False, .5); q.close(); p.dol(q, SARI, g)
    a2 = f(D2-.3, D4-.1, .55); ad = ss((t-sz('D03', 'beni')+.2)/2.0); DI = sz('D02', 'bu')
    if a2 > 0:                                                            # çember
        cz_ = ss((t-DI+.3)/1.3); r = 156*(1+.01*math.sin(t*2)); g = (1-.8*ad)*ss((t-DI-.5)/1.); p.dol(elips(CX, Y0+112, r, r*.97), ((CX-156, 100), (CX+150, 300), AMB, SARI), .22*a2*g, 8); th0 = .9*ad
        if cz_ > .02: p.cz([(CX+r*math.cos(a), Y0+112+r*.97*math.sin(a)) for a in np.linspace(th0+.03, th0+.03+(2*math.pi-2*th0-.06)*cz_, 40)], 5, SARI, .9, .9, al=a2*(1-.5*ad))
        kiz(p, CX-48, Y0+4, BOY*.80, 1, t+1, rk=DUNK, al=a2)
    ae = f(D1-1.2, KOR+.02, .22) if t > D4 else ss((t-D1+1.2)/.6); b3 = ss((t-KOR+.2)/.22); ak = 1-ss((t-D5+.35)/.5)
    if ae > 0 and b3 < 1:                                                 # vezir: aynı adam, önce yorgun, sonra yalvarır, sonra dev
        yu = 1. if D1-1.2 < t < sz('D01', 'döndü')+.3 else 0.; x = kar(kar(-330, 96, ss((t-D1)/(sz('D01', 'döndü')-D1+.6))), VX, ss((t-D2+.3)/1.2)); don = kar(1., -1., ss((t-D2-.3)/.35)); don = don if abs(don) > .08 else .08
        kc = ss((t-D4+.1)/.6); de = ss((t-KIZ+.3)/.45); s_ = BOY*kar(kar(1., .60, kc), 2.2, de); K1 = [(16, 118), (26, 92), (30-5*math.sin(t*4.2)*yu, 66)]; K1 = kr(K1, [(16, 118), (34, 100), (46, 104)], ad); K1 = kr(K1, [(16, 118), (36, 104), (46, 122)], kc); K1 = kr(K1, [(16, 120), (46, 100), (70, 128)], de); K2 = kr(kr([(-16, 118), (-31, 92), (-22, 70)], [(-14, 118), (20, 98), (42, 114)], kc), [(-16, 118), (-46, 100), (-66, 124)], de)
        adam(p, x-30*de, Y0-80*de, s_, don, t, yu, -.05*(t < D2)+.08*kc, kol1=K1, kol2=K2, bas_eg=kar(-.22, -.05, ss((t-D2)/1.))+.12*de, goz=kar(.55, 1., ss((t-D2-.3)/.8)), kork=(.5*ad+.2*kc)*(1-de)-.4*de, agiz=.4*kc+.6*de, al=ae, **VZ)
    if b3 > 0 and ak > 0:                                                 # kapı: vezirin kaftanı kapı kanadı olmuş
        ge = ss((t-VAZ+.3)/.8)
        with p.yer(VX-30, Y0-4, 1.75), p.kat(b3*ak):
            d = egri([(-76, 0), (-76, 100), (-58, 146), (0, 178), (58, 146), (76, 100), (76, 0)], False, .5); d.close(); p.dol(d, KOY); p.dol(d, SARI, .8*ge, 6)
            for a in (-1, 1):
                w = 1-.72*ge; q = egri([(a*66, 2), (a*66, 98), (a*(66-w*20), 140), (a*(66-w*66), 166*w+118*(1-w)), (a*(66-w*66), 2)], True, .15); p.dol(q, ((a*66, 0), (0, 0), NARC, MERC)); [p.dol(egri([(a*(66-w*(16+36*(i % 2))), 24+i*26), (a*(66-w*(30+36*(i % 2))), 36+i*26), (a*(66-w*(16+36*(i % 2))), 48+i*26), (a*(66-w*(4+36*(i % 2))), 36+i*26)], True, .3), SARI, .9) for i in range(4)]
            p.cz([(-82, 0), (-82, 100), (-64, 154), (0, 190), (64, 154), (82, 100), (82, 0)], 14, LACI, .9, .9); p.cz([(-75, 0), (-75, 100), (-58, 148), (0, 180), (58, 148), (75, 100), (75, 0)], 3, SARI, .8, .8)
    a5 = f(D5-.3, D6-.3, .55)
    if a5 > 0:
        raf(p, t, a5*(1-.45*ss((t-PLN+.6)/.8)), ss((t-ACI)/3.2))
    a6_ = f(D2-.3, D6-.3, .55)
    if a6_ > 0:                                                           # Şehrazat: çemberden kitaplığa kadar tek figür
        d1 = ss((t-D4)/(VAZ-D4)); d2 = ss((t-VAZ+.1)/2.2); x = kar(CX+32, 14, ad)+34*d1+(GX-48)*d2; yu = 1. if .02 < ad < .98 or D4 < t < VAZ+1.9 else 0.; ok = ss((t-D5+.2)/.8)
        A1 = kr([(11, 105), (22, 90), (26, 80+6*ad)], [(11, 105), (24, 92), (22, 108)], ok); A2 = kr([(-11, 104), (-20, 87), (1, 77)], [(-11, 104), (-24, 88), (16, 98)], ok); kiz(p, x, Y0+4, BOY, 1, t, yu, rk=SEHK, al=a6_, kol1=A1, kol2=A2)
    if a5 > 0:
        P, g = _sac(t); ben = benek(k, duvar(P)[0], 1.5, guc=g*a5)
    a6 = f(D6-.2, DS+3, .6)
    if a6 > 0:
        so = abs(math.sin(t*7))*(1. if sz('D06', 'Gece')-.3 < t < Z['D06'][1] else .15); ya = kar(46, 10, ss((t-D6)/2.4))+16*ss((t-DS+1.9)/1.4)+2*math.sin(t*.8); p.C.save(); p.C.translate(0, 38); p.C.scale(.80, .80); profil(p, -ya, 1, (TENI, AK), R('5a2416'), SARI, TURK, t, so, 1., a6); profil(p, ya+4, -1, (R('e8a86c'), AK), R('6a3018'), YES, PEM, t+1, 0, .93, a6)
        g = ss((t-DS+1.7)/1.2)
        if g > 0:
            q = egri([(-x*.86, y) for x, y in _FB[::-1]]+[(x*.86, y) for x, y in _FB[1:]], True, .4); p.dol(q, ((0, 134), (0, 416), AMB, SARI), g*.9)
            with p.icinde(q): [p.dol(elips((j-4+(i % 2)*.5)*19, 196+i*17, 3.4), AK, g) for i in range(12) for j in range(9)]; [p.cz([(-90, y), (0, y-5), (90, y)], 7, NARC, .9, .9, al=g) for y in (186, 404)]
        p.C.restore()
    res = dusur(k, p); T = Tuval(); eller(T, t, y=34, isik=.75); im = kare_(k, T, t, res, ben, .38, resim_g=3.0); u = (t-DS+.55)/.55
    return im if u <= 0 else cv2.addWeighted(im, 1-.8*ss(u), np.full_like(im, (120, 190, 250)), .8*ss(u), 0)
