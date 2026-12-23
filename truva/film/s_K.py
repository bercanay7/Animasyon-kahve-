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
tAY = A('K02'); tDEN = A('K02@deniz'); tGEM = A('K02@Gemiler'); tASL = A('K02@Aslında'); tHIC = A('K02@hiç'); tYIL = A('K02@yılanların'); tARK = A('K02@arkasında'); tBEK = A('K02@geceyi'); t3 = A('K03'); tATE = A('K03@ateşle'); tISA = A('K03@işaret'); tVER = A('K03@verdiler'); t4 = A('K04'); tUZ = A('K04@uzandı'); tSUR = A('K04@sürgüyü')+.05; tDAY = A('K04$')+.02; tARA = A('K04$')+.36; t5 = A('K05'); tYAR = A('K05@yarası'); t6 = A('K06'); tBEN = A('K06@benimdi'); tSON = A('K06$')
# ---------- K01 ve ay: 166r
AT_ = (520., 1275.); BEKX = 423.; SG = .27; SX, SY = 553., 1086.; DKAM = (480., 1118., 4.2)
def kam_sehir(t):
    y = [(T0, (690, 350, 2.35)), (A('K01@gece')-.1, (640, 470, 1.92), io), (A('K01@ilk')-.15, (600, 962, 1.625), io), (A('K01@kez')+.1, (585, 965, 1.70), io), (A('K01@uyudu')+.05, DKAM, io), (tDON+.04, (480, 1117, 4.26), io), (tAY-.02, (905, -62, 3.7), git), (tAY+.62, (898, -58, 3.55), io), (tDEN+.05, (815, 118, 2.56), git), (tGEM-.62, (818, 126, 2.62), io), (tGEM-.06, (1078, 262, 15.), gir)]
    x, y_, z = yol(t, y); a, b = el(t, 1.7, 2); g = 1. if t < tDON-.5 else .5; return ay.sigdir((x+a*g/z, y_+b*g/z, z))
def bekci_yeri(t):
    """-> x, egil, bas, kirp, alev, adim"""
    ta, tb = A('K01@gece')-.35, A('K01@kez')+.02; u = kis((t-ta)/(tb-ta)); x = 95+(392-95)*(u if u < 1 else 1); yur = u*7.; ts = A('K01@korkmadan'); tu = A('K01@uyudu')
    bak = O.zarf(t, tb-.05, .16, .10, .22); yas = O.vur(t, ts+.02, .34, 0, .10); x += (BEKX-392)*yas; d = O.vur(t, tu+.02, .30, .0, .22)
    return x, .02+.085*yas, -.16*bak+.06*yas+.17*d, float(sg(t, tu-.02, tu+.12)), 1-float(sg(t, tu+.04, tu+.30)), (yur*.5 if 0 < u < 1 else 0.)
def sehir(t, don):
    k = kam_sehir(t); X, Y, z = k; y = yanma(t, A('K01@gece')-.25, A('K01@uyudu')-.15, .18, .9)
    ac = [float(sg(t, T0+.05+.50*_r[i], T0+.30+.50*_r[i])) for i in range(len(PEN))]; y = [a*b for a, b in zip(y, ac)]; K = zemin(k, y); isk = kf(t, [(T0, .02), (A('K01')-.05, .06), (A('K01@gece'), .62), (A('K01@ilk'), .84), (A('K01@uyudu')+.3, .80), (tDON, .90)])
    L = []; u = None
    if Y > 500:
        uy = (0., 0.) if don is not None else (-.95, -.25); kp = max(0., 1-abs(don-.55)/.09) if don is not None else 0.
        if t < tDON+.7 and z > 1.5: genc(K, k, SX, SY, SG, bakis=uy, kirp=kp, ton=(.66, .54, .50))
        koy(K, 'g_at_kapali', kam=k, golge=.45); bx, eg, bs, kr, al, ad = bekci_yeri(t); u = bekci(K, k, t, bx, 1262+3*math.sin(ad*6.28), egil=eg, bas=bs, kirp=kr, adim=ad); fl = 1+.10*gur(t, 5, 6.); L = [(u[0], u[1]-14, 118, .95*al*fl), (u[0]+10, u[1]+120, 90, .30*al*fl)]
    if Y < 420: ay.yildiz(K, k, t); ay.ay(K, k, t=t); ay.yol(K, k, t)
    F, E = K; isik(F, k, L, isk); hale(F, k, y, .55+.6*(1-float(sg(isk, .1, .7))))
    if u is not None and al > .02: alev_(K, k, u, t, 40*(.35+.65*al), al, -.5 if ad else 0.)
    elif u is not None and tDON+.5 > t: duman(F, k, u[0], u[1], t, A('K01@uyudu')+.2)
    return K, k
def alev_(K, k, u, t, boy, g, ruzgar=0.):
    X, Y, z = k; ates.mesale(K, k, u[0], u[1]+3, t, boy=boy, isik=.5*g, a=min(1., g*1.6), ruzgar=ruzgar); isik_noktasi(K[0], (u[0]-X)*z+960, (u[1]-boy*.42-Y)*z+540, boy*.42*z, .62*g, (.16, .50, .95))
def duman(F, k, x, y, t, t0):
    X, Y, z = k
    for i in range(3):
        v = (t-t0-i*.12)/1.4
        if 0 < v < 1: P = [((x+3*math.sin(q*5+i*2+t*1.6)*q*1.6-X)*z*S+W/2, (y-(18+46*v)*q-6-Y)*z*S+H/2) for q in np.linspace(0, 1, 14)]; cizgi(F, P, np.linspace(.8, 2.2, 14)*z*S*(.5+v), (.62, .58, .56), .22*(1-v)*math.sin(math.pi*min(1, v*3+.15)), uc=(.2, .2))
# ---------- K02: 156v, Tenedos
KADA = (290., 412., 3.42)
def kam_ada(t):
    y = [(tGEM-.10, (352, 392, 14.)), (tGEM+.42, KADA, cik), (tASL, (298, 414, 3.5), io), (tYIL, (296, 414, 3.5), io), (tBEK, (330, 424, 3.75), io), (t3-.62, (352, 432, 4.1), io), (t3-.02, (392, 452, 13.), gir)]
    x, y_, z = yol(t, y); a, b = el(t, 1.8, 8); return max(x+a/z, 960/z+.5), y_+b/z, z
def gemi_yeri(i, t):
    """gemi i'nin ilk yerinden kayması (dünya birimi): önce kıpırdar, sonra süzülür"""
    b = {4: tGEM+.28, 3: tGEM+.78, 2: tASL+.0, 1: tARK-.1}[i]; hiz = {4: 30., 3: 27., 2: 33., 1: 36.}[i]; v = max(0., t-b); return hiz*(v-.9*(1-math.exp(-v/.9)))
GOLR = (.115, .062, .040)
def ada(t):
    k = kam_ada(t); X, Y, z = k; g = O.zarf(t, tHIC-.16, .10, max(.3, A('K02@gitmemişlerdi$')-tHIC-.18), .26)
    if g < 1:
        K = levha('156v_z').ciz(k); koy(K, 'k_ufuk_yama', kam=k); F, E = K; F[:] = gece(F, .92)*.92; E[..., 0] *= .35
        ay.yol(K, k, t, x=352, y=((366, 522, 15, 42),), n=(38,), deniz=False)
        for i in (1, 2, 3, 4):
            p = parca(f'sK_gemi_{i}'); d = gemi_yeri(i, t); x = p.mil[0]+d; yy_ = p.mil[1]+d*.05+1.2*math.sin(t*1.7+i)*min(1, d/20)
            koy(K, p, x, yy_, k, 1+d*.0012, rot=.012*math.sin(t*1.3+i*2)*min(1, d/20), dolu=(GOLR, .80), ton=(.9, .7, .6))
            if d > 6: iz(K[0], k, x, yy_-2, d, t, i)
        koy(K, 'k_ada_kara', kam=k, dolu=(GOLR, .62), ton=(1., .75, .62)); koy(K, 'k_kiyi_agac', kam=k, dolu=(GOLR, .55), ton=(1., .75, .62)); isikla(K, t, -.2, -.6, guc=.35, altin=.4, cam=.6)
    if g > 0:
        G = levha('156v_z').ciz(k); isikla(G, t, .1, -.5, guc=.9, altin=1.05, cam=.5)
        if g >= 1: return G, k
        F = K[0]*(1-g)+G[0]*g+ (4*g*(1-g))*np.array((.10, .13, .16), f32); return (F, K[1]*(1-g)+G[1]*g), k
    return K, k
def iz(F, k, x, y, d, t, i):
    """geminin ardında gümüş su izi"""
    X, Y, z = k; n = 5
    for j in range(n):
        u = (j+.5)/n; L = min(d*.9, 46)*(1-u*.6); yy_ = y+1.5+j*2.6; x0 = x-20-L*(.3+u); P = np.stack([np.linspace(x0, x+24-u*10, 16), yy_+.9*np.sin(np.linspace(0, 5, 16)+t*3+j)], 1); cizgi(F, (P-(X, Y))*z*S+(W/2, H/2), max(.7, .55*z*S), (.95, .92, .90), .62*(1-u*.6), uc=(.1, .1))
# ---------- K03: limanda kara gemi, tek alev, atın böğrü
GEM = (1030., 938., .56)
def kam_gemi(t):
    y = [(t3-.05, (985, 868, 6.0)), (tATE-.12, (965, 880, 4.6), io), (tATE+.4, (957, 890, 4.35), io), (tVER-.02, (954, 896, 4.2), io), (tVER+.50, (560, 985, 2.9), git), (t4-.42, (556, 965, 3.5), io), (t4-.02, (560, 938, 9.), gir)]
    x, y_, z = yol(t, y); a, b = el(t, 1.8, 14); return ay.sigdir((x+a/z, y_+b/z, z))
def parilti(t):
    """üç işaret: yanar, yükselir, iner"""
    v = 0.
    for t0, g in ((tATE, 1.), (tISA+.02, 1.1), (tVER+.02, 1.25)): v = max(v, g*(O.zarf(t, t0, .10, .12, .34)))
    return max(v, .42*float(sg(t, tATE, tATE+.1)))*(1+.12*gur(t, 3, 7.))
def gemi(t):
    k = kam_gemi(t); X, Y, z = k; p = parilti(t) if t > tATE else 0.; K = zemin(k); GX, GY, sc = GEM; GY = GY+1.2*math.sin(t*1.5); rt = .010*math.sin(t*1.1); fx, fy = GX+171*sc, GY-211*sc-3
    ay.yol(K, k, t, x=0, kay=975, y=((1, 2, 1, 1), (690, 1118, 26, 60)), n=(1, 46), a=.8*(1-.5*p))
    if p > 0: ay.yol(K, k, t*1.6, x=0, kay=fx-6, y=((1, 2, 1, 1), (GY+2, 1118, 12, 34)), n=(1, 40), a=min(1.25, 1.25*p), renk=(.12, .38, .98), tohum=21)
    koy(K, 'g_gemi', GX, GY, k, sc, rot=rt)
    for (ex, ey, en) in ((1044.2, 965.2, 5.5), (1036.3, 964.3, 3.8)): pass
    if X-960/z < 700: genc_yok = True; koy(K, 'g_at_kapali', kam=k, golge=.45); bekci(K, k, t, BEKX, 1262, egil=.105, bas=.23+.012*math.sin(t*2.1), kirp=1.)
    F, E = K; isik(F, k, [(fx, fy-10, 95, 1.5*p), (GX-10, GY-60, 120, .55*p), (640, 930, 210, .30*p)], .46+.10*float(sg(t, t3-.05, t3+.5)))
    if p > 0: boy = 46*(.55+.6*p); ates.mesale(K, k, fx, fy, t, boy=boy, isik=1.1*p); isik_noktasi(F, (fx-X)*z+960, (fy-boy*.4-Y)*z+540, 9*z*(.6+.6*p), .75*p, (.16, .50, .95))
    return K, k
# ---------- K04-K06: sürgü, bilek, yüz (portre.uzanan dünyası)
def lkam(x, y, boy):
    """sinon(K,x,y,boy) ile aynı görüntüyü uzanan dünyasında veren kamera (acik=1)"""
    q = boy/BOYB; kx = .35*74; return (portre.YUZ_YERI[0]+kx-(x-960)/q, portre.YUZ_YERI[1]-(y-540)/q, q)
def kam_el(t):
    s = lkam(960, 600, 980); y = [(t4-.10, (22, 12, 3.75)), (tSUR-.1, (30, 8, 4.0), io), (tDAY+.05, (34, 8, 4.1), io), (tARA+.52, (6, 6, 3.95), io), (t5+.30, (140, 30, 10.5), git), (A('K05$')+.05, (142, 29, 11.2), io), (t6+.10, (262, 46, 6.2), io), (tBEN-.06, (352, -42, 4.3), io), (tSON+.35, (s[0]+2, s[1]+3, s[2]*1.02), io), (T1, s, io)]
    x, y_, z = yol(t, y); a, b = el(t, 1.7*(1-float(sg(t, T1-.5, T1-.02))), 17); q = O.sars(t, [(tDAY, 7.)]); return x+(a+q[0])/z, y_+(b+q[1])/z, z
def surgu_ac(t): u = kis((t-tSUR)/(tDAY-tSUR)); return float(u**1.35*(1+.05*math.sin(u*40)*(1-u)))
def kapi_ac(t): return .92*float(sg(t, tARA, tARA+.9))+.08*float(sg(t, tARA+.8, tARA+2.))
def eldeki(t):
    k = kam_el(t); X, Y, z = k; K = kara(); F, E = K; F[:] = np.array((.10, .045, .03), f32)*(1-.45*np.clip(uu**2*.5+vv**2*.6, 0, 1))[..., None]; ac = surgu_ac(t); u = float(sg(t, tUZ-.62, tUZ+.02)); v = 1-cik(u); d = 74*ac; ay_ = float(sg(t, t4-.05, t4+.5)); koyul = float(sg(t, tSON+.1, T1-.35))
    koy(K, 'l_surgu_tahta', 0, 0, k)
    koy(K, 'l_surgu', d, 0, k, golge=.45, gx=5, gy=8, gb=6); koy(K, 'l_surgu_kopru', 0, 0, k, golge=.4, gx=4, gy=7, gb=5)
    if koyul > 0: F *= 1-koyul; F += koyul*np.array((.10, .045, .03), f32)*(1-.45*np.clip(uu**2*.5+vv**2*.6, 0, 1))[..., None]; E[..., 0] *= 1-koyul
    if u > 0: koy(K, 'l_el_surgu', d+v*330, v*100, k, rot=.10*v, golge=.5, gx=8, gy=14, gb=10)
    if t > t5+.4:
        b = O.gec(t, [(t5, (-1., .25)), (tBEN-.02, (0., 0.))], .16, 0, .05); kx = .35*d; portre.sinon(K, bakis=b, agiz=portre.soz_agzi(t, 'K06')*.8, kirp=O.zarf(t, tSON+.75, .06, .02, .10), nefes=.5, kam=(k[0]+ORT[0]-portre.YUZ_YERI[0]-kx, k[1]+ORT[1]-portre.YUZ_YERI[1], k[2]), golge=.35, gx=6, gy=10, gb=10)
    F *= (np.array((1.05, .86, .74), f32)*(.10+.72*ay_))*(1-koyul)+koyul*np.ones(3, f32)
    return K, k
def kare(t, don=None):
    if t < tGEM-.08: K, k = sehir(t, don); km = kam_sehir
    elif t < t3-.05: K, k = ada(t); km = kam_ada
    elif t < t4-.06: K, k = gemi(t); km = kam_gemi
    else: K, k = eldeki(t); km = kam_el; isikla(K, t, kf(t, [(t4, .5), (t5, -.3), (t6, .4), (T1, 0.)]), -.5, guc=.9, altin=.9, cam=.4)
    F, E = K; F = parla(F, .84, 16, .34)
    if don is None: F = yolbul(F, km, t, 30, .5)
    if t3-.62 < t < t3+.30: F = F*(1-float(sg(t, t3-.42, t3-.08))+float(sg(t, t3+.0, t3+.3)))
    if t4-.5 < t < t4+.1: F = F*(1-float(sg(t, t4-.36, t4-.08))+float(sg(t, t4-.05, t4+.1)))
    return bitir(F, int(t*30))
_xy = kam_sehir(tDON); DON_YUZ = (round((SX-_xy[0])*_xy[2]+960, 1), round((SY-_xy[1])*_xy[2]+540, 1), round(yuz_eni(_xy, SG), 1))
