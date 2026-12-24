"""K: Gece. Şehirdeki her ışık söner, bir tek göz açık kalır.
K01 karanlıkta yıldız gibi pencereler; ay ışığı yükselince şehir oldukları anlaşılır, tepeden meydana doğru söner. Gece bekçisi ateş sepetiyle ata gelir, başını kaldırıp bakar, bacağına yaslanır, sepeti söner: "uyudu". Son ışık gidince gölgedeki genç adam seçilir. DONMA 4: bize bakar, bir kez kırpar.
K02 göz aya sıçrar, ay yolundan denize iner. Tenedos'un kuleleri kıpırdar: kule değil direkmiş. "Aslında hiç gitmemişlerdi": aynı kadraj bir an gündüze döner (C01'de gördüğümüz hâli), sonra gemiler sırayla ayrılır.
K03 kara gemide tek alev; üç kez yükselir; suda kızıl yol; ışık atın böğrüne vurur. Bacağın dibi artık boş.
K04 bekçi sürgünün altında uyuyor; bir el girer, çeker; bekçi kıpırdar, el donar; kapak üç parmak açılır, içeride bir göz.
K05 yen geri kayar, ip izi çıkar. K06 kamera kolu tırmanır: o yüz; ağzı ilk kez anlatıcıyla birlikte oynar."""
from s_K_gece import *
from s_K_gece import _r
from zaman import A, Z, DURMA
T0 = Z['SAHNE']['K'] if 'SAHNE' in Z else A('K01')-.9; T1 = Z['SAHNE']['L'] if 'SAHNE' in Z else A('L01')-.6
tDON = next((d for d, s in DURMA if A('K01') < d < A('K02')), A('K01$')+.25)
tAY = A('K02'); tDEN = A('K02@deniz'); tGEM = A('K02@Gemiler'); tASL = A('K02@Aslında'); tHIC = A('K02@hiç'); tYIL = A('K02@yılanların'); tARK = A('K02@arkasında'); tBEK = A('K02@geceyi'); t3 = A('K03'); tATE = A('K03@ateşle'); tISA = A('K03@işaret'); tVER = A('K03@verdiler'); t4 = A('K04'); tUZ = A('K04@uzandı'); tKAR = A('K04@karnındaki'); tSUR = A('K04@sürgüyü')+.05; tDAY = A('K04$')+.02; tARA = A('K04$')+.36; t5 = A('K05'); tYAR = A('K05@yarası'); tIP = A('K05@ip'); t6 = A('K06'); tBEN = A('K06@benimdi'); tSON = A('K06$')
# ---------- K01 ve ay: 166r
AT_ = (520., 1275.); BEKX = 423.; SG = .27; SX, SY = 633., 1080.; DKAM = (480., 1118., 4.2)
def kam_sehir(t):
    y = [(T0, (690, 350, 2.35)), (A('K01@gece')-.1, (636, 480, 1.92), io), (A('K01@yıldır')-.28, (622, 500, 1.84), io), (A('K01@ilk')+.12, (596, 962, 1.625), io), (A('K01@korkmadan')-.10, (588, 966, 1.67), io), (A('K01@uyudu')+.05, DKAM, io), (tDON+.04, (480, 1117, 4.26), io), (tAY-.02, (905, -62, 3.7), git), (tAY+.62, (898, -58, 3.55), io), (tDEN+.05, (815, 118, 2.56), git), (tGEM-.62, (818, 126, 2.62), io), (tGEM-.06, (1078, 262, 15.), gir)]
    x, y_, z = yol(t, y); a, b = el(t, 1.7, 2); g = 1. if t < tDON-.5 else .5; return ay.sigdir((x+a*g/z, y_+b*g/z, z))
def bekci_yeri(t):
    """-> x, egil, bas, kirp, alev, adim"""
    ta, tb = A('K01@yıldır')-.45, A('K01@kez')+.16; u = kis((t-ta)/(tb-ta)); x = 205+(392-205)*(u if u < 1 else 1); yur = u*5.; ts = A('K01@korkmadan'); tu = A('K01@uyudu')
    bak = O.zarf(t, tb-.05, .16, .10, .22); yas = O.vur(t, ts+.02, .34, 0, .10); x += (BEKX-392)*yas; d = O.vur(t, tu+.02, .30, .0, .22)
    return x, .02+.085*yas, -.16*bak+.06*yas+.17*d, float(sg(t, tu-.02, tu+.12)), 1-float(sg(t, tu+.04, tu+.30)), (yur*.5 if 0 < u < 1 else 0.)
def sehir(t, don):
    k = kam_sehir(t); X, Y, z = k; y = yanma(t, A('K01@o')-.02, A('K01@uyudu')-.12, .16, 1.9)
    ac = [float(sg(t, T0+.02+.42*_r[i], T0+.16+.42*_r[i])) for i in range(len(PEN))]; y = [a*b for a, b in zip(y, ac)]; K = zemin(k, y); isk = kf(t, [(T0, .02), (A('K01')-.05, .06), (A('K01@gece'), .62), (A('K01@yıldır'), .84), (A('K01@uyudu')+.3, .80), (tDON, .90)])
    L = []; u = None
    if Y+540/z > 600:                                  # at kadraja alttan girer (merkeze bakınca tek karede beliriyordu)
        uy = (0., 0.) if don is not None else (-.95, -.25); kp = max(0., 1-abs(don-.55)/.09) if don is not None else 0.
        if t < tDON+.7: genc(K, k, SX, SY, SG, bakis=uy, kirp=kp, ton=(.62, .52, .50), maske=surlu(k))
        koy(K, 'g_at_kapali', kam=k, golge=.45); bx, eg, bs, kr, al, ad = bekci_yeri(t); u = bekci(K, k, t, bx, 1262+3*math.sin(ad*6.28), egil=eg, bas=bs, kirp=kr, adim=ad); fl = 1+.10*gur(t, 5, 6.); L = [(u[0], u[1]-14, 118, .95*al*fl), (u[0]+10, u[1]+120, 90, .30*al*fl)]
    if Y < 420: ay.yildiz(K, k, t); ay.ay(K, k, t=t); ay.yol(K, k, t)
    F, E = K; isik(F, k, L, isk); hale(F, k, y, .95+.65*(1-float(sg(isk, .1, .7))), 5.+3.*(1-float(sg(isk, .1, .7))))
    if u is not None and al > .02: alevli(K, k, u[0], u[1]+3, t, 40*(.35+.65*al), al*(1+.08*gur(t, 5, 6.)), -.45 if ad else 0.)
    elif u is not None and tDON+.5 > t: duman(F, k, u[0], u[1], t, A('K01@uyudu')+.2)
    return K, k
def duman(F, k, x, y, t, t0):
    X, Y, z = k
    for i in range(3):
        v = (t-t0-i*.12)/1.4
        if 0 < v < 1: P = [((x+3*math.sin(q*5+i*2+t*1.6)*q*1.6-X)*z*S+W/2, (y-(18+46*v)*q-6-Y)*z*S+H/2) for q in np.linspace(0, 1, 14)]; cizgi(F, P, np.linspace(.8, 2.2, 14)*z*S*(.5+v), (.62, .58, .56), .22*(1-v)*math.sin(math.pi*min(1, v*3+.15)), uc=(.2, .2))
# ---------- K02a: körfezde kara gemiler (178r denizi)
GOLR = (.095, .050, .032); KSC = .62
def filo(t):
    """[(x, y, ölçek)] uzaktan yakına; sola, kıyıya süzülürler"""
    u = t-tGEM; u = u+.055*math.sin(2*math.pi*u/.62-1.2)*(u > 0); return [(1034-9*u, 260, .15), (985-14*u, 290, .25), (985-26*u, 374, KSC)]
def direk(t): x, y, sc = filo(t)[2]; return x-(152-176)*sc, y+(84-338)*sc      # yakın geminin çanaklığı (ayna)
def kam_korfez(t):
    d = direk(tASL+.1); y = [(tGEM-.10, (905, 330, 14.)), (tGEM+.40, (912, 337, 3.12), cik), (tASL-.12, (903, 337, 3.32), io), (tASL+.17, (d[0], d[1], 46.), gir)]; x, y_, z = yol(t, y); a, b = el(t, 1.8, 8); return x+a/z, y_+b/z, z
KAYA = [(1064, 261), (1077, 271), (1084, 298), (1091, 332), (1097, 352), (1110, 364), (1114, 380), (1124, 388), (1136, 396), (1152, 422), (1182, 446), (1214, 482), (1214, 520), (1040, 520), (1046, 470), (1016, 442), (1005, 422), (1000, 396), (1000, 352), (1008, 326), (1029, 311), (1039, 286), (1050, 270)]
def kaya(k): X, Y, z = k; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(((np.array(KAYA, np.float64)-(X, Y))*z*S+(W/2, H/2))*8).astype(np.int32)], 255, cv2.LINE_AA, 3); return 1-m.astype(f32)/255
def korfez(t):
    k = kam_korfez(t); X, Y, z = k; my = kaya(k); K = levha('178r_z').ciz(k); F, E = K; F[:] = gece(F, .94)*1.02; E[..., 0] *= .3; ay.yol(K, k, t, x=905, y=((217, 462, 11, 64),), n=(64,), deniz=False, a=1.05)
    for i, (x, y, sc) in enumerate(filo(t)):
        rt = .014*math.sin(t*1.2+i*2); y_ = y+1.4*sc*math.sin(t*1.5+i); koy(K, 'sK_karagemi', x, y_-1, k, sc, ayna=True, sy=-.55, a=.42, bul=1.4*sc*z*.5, dolu=(GOLR, .9), maske=my); koy(K, 'sK_karagemi', x, y_, k, sc, rot=rt, ayna=True, dolu=(GOLR, .80-.18*(i == 2)), ton=(1., .78, .66), maske=my); iz(F, k, x, y_, sc, t, i, maske=my)
    return K, k
def iz(F, k, x, y, sc, t, i, yon=-1, maske=None):
    """teknenin altında ve ardında gümüş su çizgileri"""
    X, Y, z = k; F0 = F.copy() if maske is not None else None
    for j in range(6):
        u = (j+.5)/6; L = 150*sc*(1-.35*u); o = -yon*sc*(20+70*u); P = np.stack([np.linspace(x-L+o, x+L+o, 22), y+sc*(2+9*j)+1.1*sc*np.sin(np.linspace(0, 9, 22)+t*2.4+j*1.7)], 1); cizgi(F, (P-(X, Y))*z*S+(W/2, H/2), max(.7, 2.0*sc*z*S*(1-.5*u)), (.86, .82, .80), .55*(1-u*.7), uc=(.1, .1))
    if maske is not None: F *= maske[..., None]; F += F0*(1-maske[..., None])
# ---------- K02b: 156v, Tenedos. gündüz -> akşam -> gece; kuleler direkmiş
KADA = (292., 410., 3.42); NEST = (232., 346.)
def gecelik(t): return float(sg(t, tYIL+.35, tBEK-.15))
def kam_ada(t):
    y = [(tASL+.13, (*NEST, 34.)), (tASL+.62, KADA, cik), (tYIL, (293, 410, 3.50), io), (tBEK-.1, (300, 411, 3.62), io), (t3-.05, (318, 414, 3.9), io)]; x, y_, z = yol(t, y); a, b = el(t, 1.8, 8); return max(x+a/z, 960/z+.5), y_+b/z, z
def gemi_kay(i, t): v = max(0., t-(tBEK-.36+{4: 0., 3: .31, 2: .62, 1: .93}[i])); return {4: 66., 3: 62., 2: 58., 1: 55.}[i]*(v-.30*(1-math.exp(-v/.30))+.05*math.sin(2*math.pi*(t-tGEM)/.62)*min(1, v*2))
@functools.lru_cache(4)
def deniz156(k):
    X, Y, z = k; m = np.zeros((H, W), np.uint8)
    for P in ([(-5, 344), (447, 344), (447, 392), (459, 400), (459, 470), (300, 490), (-5, 440)], [(160, 510), (292, 509), (292, 545), (250, 560), (210, 556), (190, 540)]): cv2.fillPoly(m, [np.round(((np.array(P, np.float64)-(X, Y))*z*S+(W/2, H/2))*8).astype(np.int32)], 255, cv2.LINE_AA, 3)
    return cv2.GaussianBlur(m.astype(f32)/255, (0, 0), 2*S)[..., None]
def surlar(k):                                        # gemiler Truva'nın surlarının arkasında kalır
    X, Y, z = k; P = [(-20, 200), (446.5, 200), (446.5, 396), (459.5, 402), (459.5, 520), (-20, 520)]; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(((np.array(P, np.float64)-(X, Y))*z*S+(W/2, H/2))*8).astype(np.int32)], 255, cv2.LINE_AA, 3); return m.astype(f32)/255
def yilan_iz(K, k, t, maske):
    """o adadan gelen iki yılan (H02'nin hatırası, aynı yılan.py): kıvrımları suyun üstünde görünüp kaybolur, kızıl ibikleri önde"""
    import yilan as YL
    for i in (0, 1):
        v = (t-(tYIL-.05)-i*.16)/1.75
        if not 0 < v < 1: continue
        Y0 = 392+13*i; YOL = [(286, Y0-3), (330, Y0-1), (372, Y0-5), (420, Y0-2), (470, Y0-4)]; P, bat = YL.yuzen(YOL, 24+176*v, 66, A=6.4-.6*i, dalga=21., t=t+i*.7, hiz=.9, bas_yuk=2.7, n=150); G = (K[0].copy(), K[1].copy()); YL.yilan(K, P, k, t, en=3.1, bat=bat, golge=.25, agiz=.25, dil=.7*(math.sin(t*9+i) > .2), tohum=i, a=1.); m = (maske*min(1., v*9)*min(1., (1-v)*9))[..., None]; K[0][:] = G[0]*(1-m)+K[0]*m; K[1][:] = G[1]*(1-m)+K[1]*m
def ada(t):
    k = kam_ada(t); X, Y, z = k; n = gecelik(t); d = 4*n*(1-n); K = levha('156v_z').ciz(k); koy(K, 'k_ufuk_yama', kam=k); F, E = K
    if n > 0: m = deniz156(k); F[:] = F*(1-n)+gece(F, .93)*(.62+.62*m)*n; E[..., 0] *= 1-.6*n
    F *= np.array((1-.30*d, 1-.20*d, 1+.06*d), f32)
    if n > .4: ay.yol(K, k, t, x=356, y=((346, 470, 12, 34),), n=(34,), deniz=False, a=float(sg(n, .45, 1.)))
    vurgu = O.zarf(t, tHIC-.05, .25, max(.2, A('K02@gitmemişlerdi$')-tHIC-.35), .3); F *= 1-.42*vurgu
    ms = surlar(k)
    if tYIL-.1 < t < tYIL+2.0: yilan_iz(K, k, t, ms)
    for i in (1, 2, 3, 4):
        p = parca(f'sK_gemi_{i}'); c = gemi_kay(i, t); x, y = p.mil[0]+c, p.mil[1]+c*.05+1.1*math.sin(t*1.7+i)*min(1, c/20); par = 1+.52*O.zarf(t, tHIC-.02+(4-i)*.24, .08, .10, .45)-.12*vurgu
        rt = .014*math.sin(t*1.3+i*2)*min(1, c/20); ayk = float(sg(n, .55, 1.))
        if ayk > 0: koy(K, p, x+1.15, y-.35, k, 1+c*.0010, rot=rt, dolu=((1.16, 1.02, .90), 1.), a=.80*ayk, maske=ms)      # ay arkadan vurur: direklerin sağ kenarı parlar
        koy(K, p, x, y, k, 1+c*.0010, rot=rt, dolu=(GOLR, .78*n), ton=np.array((1., 1., 1.), f32)*par*(1-n)+np.array((.95, .75, .62), f32)*n, maske=ms)
        if c > 5: iz(F, k, x, y-2, .16, t, i, 1)
    koy(K, 'k_ada_kara', kam=k, dolu=(GOLR, .66*n), ton=np.array((1., 1., 1.), f32)*(1-.42*vurgu)*(1-n)+np.array((1., .75, .62), f32)*n); koy(K, 'k_kiyi_agac', kam=k, dolu=(GOLR, .60*n), ton=np.array((1., 1., 1.), f32)*(1-.42*vurgu)*(1-n)+np.array((1., .75, .62), f32)*n)
    v = (t-(t3-1.10))/1.05                             # baş gemi yakından geçer: kara gövdesi kareyi karartır
    if v > 0: s_ = 7.5/z; koy(K, 'sK_karagemi', X+(-2350+2230*cik(v*.92))/z, Y+(548+8*math.sin(t*1.9))/z, k, s_, rot=.010*math.sin(t*1.4), dolu=((.012, .008, .006), 1.), bul=3); F *= 1-float(sg(v, .62, .98))
    isikla(K, t, .1-.3*n, -.5, guc=.85*(1-.6*n), altin=1.05*(1-.65*n), cam=.5); return K, k
# ---------- K03: limanda kara gemi, tek alev, atın böğrü
GEM = (1052., 934., .56)
def kam_gemi(t):
    y = [(t3-.05, (990, 860, 6.2)), (tATE-.12, (971, 872, 4.7), io), (tATE+.4, (968, 884, 4.45), io), (tVER-.02, (966, 890, 4.35), io), (tVER+.50, (560, 985, 2.9), git), (t4-.42, (556, 965, 3.5), io), (t4-.02, (560, 938, 9.), gir)]
    x, y_, z = yol(t, y); a, b = el(t, 1.8, 14); return ay.sigdir((x+a/z, y_+b/z, z))
def parilti(t):
    """üç işaret: yanar, yükselir, iner"""
    v = 0.
    for t0, g, kl, sn in ((tATE, 1., .12, .34), (tISA+.02, 1.1, .12, .30), (tVER+.02, 1.25, .62, .50)): v = max(v, g*O.zarf(t, t0, .10, kl, sn))      # sonuncusu uzun: ışığı atın böğründe görürüz
    return max(v, .42*float(sg(t, tATE, tATE+.1)))*(1+.12*gur(t, 3, 7.))
def tirnak(K, k):
    """Kassandra'nın tırnak izi (s_J J03): kapağın yanından sağrıya giden dört çizgi; son işaretin ışığı tam üstüne düşer"""
    X, Y, z = k; n = np.linspace(0, 1, 46)
    for i, (x0, x1, y) in enumerate(((583, 646, 862), (585, 655, 871.5), (584, 652, 881), (587, 637, 890))):
        P = np.stack([x0+(x1-x0)*n, y-5*n+1.1*np.sin(n*9+i*1.7)+.5*np.sin(n*23+i)], 1); q = (P-(X, Y))*z*S+(W/2, H/2); w = (1.75+.35*np.sin(n*15+i*2))*z*S
        cizgi(K[0], q+(.6*z*S, .8*z*S), w*.8, (1., .97, .95), .55, uc=(.2, .6)); cizgi(K[0], q, w, (.085, .06, .075), 1., uc=(.25, .85))
def gemi(t):
    k = kam_gemi(t); X, Y, z = k; p = parilti(t) if t > tATE else 0.; K = zemin(k); F, E = K; GX, GY, sc = GEM; GY = GY+1.2*math.sin(t*1.5); rt = .010*math.sin(t*1.1); fx, fy = GX+171*sc, GY-211*sc-3; ay.yol(K, k, t, x=0, kay=985, y=((1, 2, 1, 1), (690, 1118, 26, 60)), n=(1, 46), a=.8*(1-.5*p)); kiy = X+960/z > 900
    if kiy:
        su = F.copy(); koy(K, 'g_gemi', GX, GY, k, sc, rot=rt); wx, wy = (xx-W/2)/(z*S)+X, (yy-H/2)/(z*S)+Y; ks = GY-6.5+1.3*np.sin(wx*.21+t*2.1)+.7*np.sin(wx*.47-t*1.6); m = np.clip((wy-ks)*z*S*.7+.5, 0, 1)*ay.maske(k); go = np.exp(-np.clip(wy-ks, 0, None)/34)*(1-sg(np.abs(wx-GX+4), 104, 142))*.62; F[:] = F*(1-m[..., None])+su*m[..., None]*(1-go)[..., None]
        for j in range(5): P = np.stack([np.linspace(GX-122+j*9, GX+122-j*16, 40), GY-6+j*3.4+1.3*np.sin(np.linspace(GX-122, GX+122, 40)*.21+t*2.1+j*.5)], 1); cizgi(F, (P-(X, Y))*z*S+(W/2, H/2), .8*z*S*(1-.12*j), (.80, .74, .72), .5-.08*j, uc=(.1, .1))
        if p > 0: ay.yol(K, k, t*1.6, x=0, kay=fx-4, y=((1, 2, 1, 1), (GY+1, 1118, 10, 40)), n=(1, 54), a=min(1.6, 1.7*p), renk=(.13, .42, 1.), tohum=21); ates.hale(K, k, fx-4, GY+34, 26, .30*p, (.04, .16, .62)); ates.hale(K, k, fx-4, GY+86, 34, .22*p, (.04, .14, .55))
    if X-960/z < 700: koy(K, 'g_at_kapali', kam=k, golge=.45); tirnak(K, k); bekci(K, k, t, BEKX, 1262, egil=.105, bas=.23+.012*math.sin(t*2.1), kirp=1.)
    isik(F, k, [(fx, fy-10, 95, 1.35*p), (GX-10, GY-60, 130, .62*p), (655, 930, 200, .95*p*float(sg(t, tVER, tVER+.3)))], .44+.12*float(sg(t, t3-.05, t3+.5)))
    if p > 0 and kiy: alevli(K, k, fx, fy, t, 44*(.50+.62*p), 1., 0., .95*p)
    return K, k
# ---------- K04-K06: sürgü, bilek, yüz (portre.uzanan dünyası)
def lkam(x, y, boy):
    """sinon(K,x,y,boy) ile aynı görüntüyü uzanan dünyasında veren kamera (acik=1)"""
    q = boy/BOYB; kx = .35*74; return (portre.YUZ_YERI[0]+kx-(x-960)/q, portre.YUZ_YERI[1]-(y-540)/q, q)
def kam_el(t):
    s = lkam(960, 600, 980); y = [(t4-.10, (-8, 14, 3.55)), (tSUR-.1, (0, 10, 3.75), io), (tDAY+.05, (2, 9, 3.8), io), (t5-.12, (-14, 8, 3.72), io), (t5+.26, (146, 28, 9.6), git), (tYAR+.30, (150, 28, 10.6), io), (A('K05$')+.06, (156, 30, 10.4), io), (t6+.02, (250, 44, 6.4), io), (tBEN-.14, (350, -40, 4.35), io), (tSON+.35, (s[0]+2, s[1]+3, s[2]*1.02), io), (T1, s, io)]
    x, y_, z = yol(t, y); a, b = el(t, 1.7*(1-float(sg(t, T1-.5, T1-.02))), 17); q = O.sars(t, [(tDAY, 8.)]); return x+(a+q[0])/z, y_+(b+q[1])/z, z
def surgu_ac(t):
    """önce bir yoklama (sıkışır), sonra çekiş; tDAY'da dayanır"""
    u = kis((t-tSUR)/(tDAY-tSUR)); y = .055*O.vur(t, tKAR+.02, .10, 0, .25)*(1-u); return float(y+(1-y)*u**1.35*(1+.05*math.sin(u*40)*(1-u)))
def kapi_ac(t): return .86*float(sg(t, tARA, tARA+.62))+.14*float(sg(t, tARA+.55, tARA+1.7))          # kapak: önce üç parmak, sonra ağır ağır biraz daha
ARA = -186.
def kanat_ciz(K, k, ac, ciz):
    """kapağı (tahta, köprü, sürgü) kirişten ayırır: sağa kayar, sol kenarı bize doğru büyür; arada karanlık açılır"""
    X, Y, z = k; q = z*S; P = kara(); ciz(P, (X-40.*ac, Y, z)); F, E = K; d = 40.*ac; b = .055*ac; kx = (ARA+d-X)*q+W/2; xe = (430-X)*q+W/2; ym = -Y*q+H/2
    b = b*kis(kx/(.06*W)); my = ym+(yy-ym)/(1+b*np.clip((xe-xx)/max(1., xe-kx), 0, 1)) if b > 1e-4 else None; wr = lambda I: I if my is None else cv2.remap(I, xx, my.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); A_, B_ = wr(P[0]), wr(P[1])
    m = np.clip((xx-kx)+.5, 0, 1)[..., None]; xs = kx-d*q; kr = np.clip((xx-xs)*.8+.5, 0, 1)[..., None]*(1-m); F *= 1-kr*.985; E[..., 0] *= 1-kr[..., 0]; F *= 1-m; F += A_*m; E *= 1-m; E += B_*m      # aralık: içerisi simsiyah
    F += (np.exp(-((xx-kx-2.2*S)/(1.6*S))**2)*min(1., ac*3))[..., None]*np.array((.16, .26, .34), f32); F *= 1-.45*(np.exp(-np.clip(kx-xx, 0, None)/(7*S))*(xx < kx))[..., None]
def icgoz(K, k, t, ac):
    """aralıkta bir göz: önce karanlık, sonra parlayan ak; dışarıyı yoklar, sonra ele bakar"""
    from ic import boya_goz
    a = float(sg(t, tARA+.22, tARA+.42)); X, Y, z = k
    if a <= 0 or t > t5+.5: return
    F, E = K; en = 40*z*S; x, y = (ARA+15.5-X)*z*S+W/2, (-34-Y)*z*S+H/2; r = int(en)+3; X0, Y0 = int(x)-r, int(y)-r; a0, b0, a1, b1 = max(0, X0), max(0, Y0), min(W, X0+2*r), min(H, Y0+2*r)
    if a1-a0 < 3 or b1-b0 < 3: return
    b = O.gec(t, [(tARA, (.75, .1)), (tARA+.50, (.55, .75))], .12, 0, .04); q = np.zeros((2*r, 2*r, 4), f32); boya_goz(q, x-X0, y-Y0, en, .05, b[0], b[1], O.zarf(t, tARA+.72, .05, .02, .07), 1., -.2, 1); q = q[b0-Y0:b1-Y0, a0-X0:a1-X0]; w = np.clip(((ARA+40.*ac-X)*z*S+W/2-xx[b0:b1, a0:a1])*.5, 0, 1)*np.clip((xx[b0:b1, a0:a1]-((ARA-X)*z*S+W/2))*.5, 0, 1); w = w[..., None]*a; f = F[b0:b1, a0:a1]; f *= 1-q[..., 3:]*w; f += q[..., :3]*w*np.array((1.0, .86, .78), f32)*.92
def uyuyan(K, k, t):
    """önde, sürgünün altında uyuyan bekçi: iri, hafif bulanık. sürgü dayanınca kıpırdar, gözü açılacak gibi olur, yine uyur"""
    if t > t5+.45: return
    X, Y, z = k; n = math.sin(2*math.pi*t/2.9); u = O.zarf(t, tDAY+.05, .07, .16, .30); n += .8*O.zarf(t, tKAR+.10, .15, .1, .5); sc = .92; p = parca('sK_bekci_bas'); x, y = -96+1.2*n+3*u, 142-2.2*n-7*u; rt = .30+.018*n-.10*u; pq = .55*z/3.7
    koy(K, p, x, y, k, sc, rot=rt, bul=1.1, golge=.55, gx=14, gy=10, gb=16); c, s = math.cos(rt), math.sin(rt); dx, dy = (865-p.mil[0])*sc, (1006-p.mil[1])*sc; ex, ey = x+dx*c-dy*s, y+dx*s+dy*c; goz_kapa(K, (ex-X)*z+960, (ey-Y)*z+540, 14.5*sc*z, 1-.55*u, 1, rt, ten=(.84, .83, .88))
def eldeki(t):
    k = kam_el(t); X, Y, z = k; K = kara(); F, E = K; ze = np.array((.10, .045, .03), f32)*(1-.45*np.clip(uu**2*.5+vv**2*.6, 0, 1))[..., None]; F[:] = ze; ac = surgu_ac(t); ka = kapi_ac(t); u = float(sg(t, tUZ-.52, tUZ+.10)); v = 1-cik(u); d = 74*ac; ay_ = float(sg(t, t4-.05, t4+.5)); vr = float(sg(t, tSON+.10, tSON+.34))
    kd = 40.*ka                                # kapakla birlikte giden el
    if vr < 1:
        def ciz(P, kq, dd=d):
            koy(P, 'l_surgu_tahta', 0, 0, kq)
            if dd is not None: koy(P, 'l_surgu', dd, 0, kq, golge=.45, gx=5, gy=8, gb=6)
            koy(P, 'l_surgu_kopru', 0, 0, kq, golge=.4, gx=4, gy=7, gb=5)
        ciz(K, k, d if ka < .002 else None)
        if ka >= .002: kanat_ciz(K, k, ka, ciz); icgoz(K, k, t, ka)
        wx = (xx-W/2)/(z*S)+X; F *= (1-.94*sg(wx, 205, 330))[..., None]; E[..., 0] *= 1-.94*sg(wx, 205, 330)
        if vr > 0: F *= 1-vr; F += ze*vr; E[..., 0] *= 1-vr
    if t < tUZ+.4: s_ = float(sg(t, tUZ-.90, tUZ-.02)); w_ = 1-cik(s_); koy(K, 'l_el_surgu', d+w_*330+26, w_*100+30, k, rot=.10*w_, dolu=((.02, .012, .012), 1.), a=.55*(1-.8*u), bul=13)
    if u > 0 and t < tSON+1.12:
        ind = io((t-tSON-.16)/.95)      # kapağı bırakır, kolunu indirir
        hx, hy, hr = d+v*330+kd-20*ind, v*100+.6*math.sin(t*3)*(1-ind)+150*ind, .10*v-.10*ind; koy(K, 'l_el_surgu', hx, hy, k, rot=hr, golge=.5, gx=8, gy=14, gb=10); yn = 1-O.vur(t, tIP-.02, .30, .06, .06)
        if yn > .004: pq = parca('sK_yen'); c, s = math.cos(hr), math.sin(hr); mx, my = pq.mil[0]-54*yn, pq.mil[1]-14*yn; koy(K, pq, hx+mx*c-my*s, hy+mx*s+my*c, k, rot=hr-.015*yn, golge=.30*min(1, yn*4), gx=-5, gy=3, gb=6)
    if t > t5+.4:
        b = O.gec(t, [(t5, (-1., .25)), (tBEN-.04, (0., 0.))], .16, 0, .05); kx = .35*d+kd*(1-float(sg(t, tSON, T1-.3))); portre.sinon(K, bakis=b, agiz=portre.soz_agzi(t, 'K06')*.8, kirp=O.zarf(t, tSON+.80, .06, .02, .10), nefes=.5, kam=(k[0]+ORT[0]-portre.YUZ_YERI[0]-kx, k[1]+ORT[1]-portre.YUZ_YERI[1], k[2]), golge=.35, gx=6, gy=10, gb=10)
    uyuyan(K, k, t)
    F *= (np.array((1.05, .86, .74), f32)*(.10+.78*ay_))*(1-vr)+vr*np.ones(3, f32)
    return K, k
def kare(t, don=None):
    if t < tGEM-.08: K, k = sehir(t, don); km = kam_sehir
    elif t < tASL+.15: K, k = korfez(t); km = kam_korfez
    elif t < t3-.05: K, k = ada(t); km = kam_ada
    elif t < t4-.06: K, k = gemi(t); km = kam_gemi
    else: K, k = eldeki(t); km = kam_el; isikla(K, t, kf(t, [(t4, .5), (t5, -.3), (t6, .4), (T1, 0.)]), -.5, guc=.9, altin=.9, cam=.4)
    F, E = K; F = parla(F, .84, 16, .34)
    if don is None: F = yolbul(F, km, t, 30, .5)
    if t3-.05 <= t < t3+.35: F = F*float(sg(t, t3-.03, t3+.32))
    if t4-.5 < t < t4+.1: F = F*(1-float(sg(t, t4-.36, t4-.08))+float(sg(t, t4-.05, t4+.1)))
    return bitir(F, int(t*30))
_xy = kam_sehir(tDON); DON_YUZ = (round((SX-_xy[0])*_xy[2]+960, 1), round((SY-_xy[1])*_xy[2]+540, 1), round(yuz_eni(_xy, SG), 1))
