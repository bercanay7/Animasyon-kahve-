"""L03: hafıza. Lacivert minede dört portre, hepsinin önünden geçen tek altın iplik. İplik ANLATICININ SESİDİR: duyulan her hecede titrer; kaynağı en sağdaki ağızdır.
Rahip, kral ve Kassandra kendi sözlerini kendi ağız hareketleriyle söyler (sesleri beyaz çizgi olur, ipliği kıpırdatamaz); kamera ipliği izleyip sesin çıktığı ağza varır.
Dünya birimi: 1080p pikseli; (0,0) genç adamın karesinin ortası. kam=(x,y,z): ekran = (X-x)*z+960."""
from motor import *
from zaman import A, C
import oyun as O, portre, kass_oyna as KO, masal as MS
from s_L_serit import banderol
SIN, KAS, KRA, RAH = (0., 60., 980.), (-2050., 40., 1010.), (-4080., 20., 960.), (-6150., 70., 1060.)      # x, y, boy
IPK = [(-186, 187), (-330, 262), (-640, 338), (-1050, 322), (-1500, 366), (-2050, 392), (-2800, 344), (-3500, 372), (-4080, 398), (-4850, 340), (-5500, 368), (-6150, 392), (-7000, 330), (-8200, 372)]
@functools.lru_cache(1)
def ipyol():
    P = egri(IPK, 1600); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; return P, s
def zarf_ses(t, L): return portre.soz_agzi(t, L)
def iplik_ciz(K, k, t, L, g=1., uc=1., bas=None, kalin=6.5):
    """titreyen iplik. uc 0..1: ne kadarı çıkmış (dudaktan sola). bas: ipliğin dudaktaki ucunun ekran yeri (1080p)"""
    F, E = K; X, Y, z = k; P, s = ipyol(); q = np.stack([(P[:, 0]-X)*z+960, (P[:, 1]-Y)*z+540], 1)
    if bas is not None: d = np.exp(-s/260.)[:, None]; q = q+d*(np.array(bas)-q[0])
    i = (q[:, 0] > -160) & (q[:, 0] < 2080) & (s <= uc*s[-1])
    if i.sum() < 3 or g <= 0: return K
    j0, j1 = np.nonzero(i)[0][[0, -1]]; q, s_ = q[j0:j1+1], s[j0:j1+1]; tt = np.arange(0, s_[-1]+1200, 400.); zr = np.array([zarf_ses(t-v/21000., L) for v in tt]); e = np.interp(s_, tt, zr)*(1-np.exp(-s_/150.)); A_ = 30.*z**.5; faz = [0., .23, .52]
    for n, f in enumerate(faz):
        dy = A_*e*np.sin(2*math.pi*(s_/172.+t*8.3+f))*(.75+.25*np.sin(s_/61.)); r = q.copy(); r[:, 1] += dy; cizgi(F, r*S, np.full(len(r), kalin*z**.5*S), np.array(ALTIN)*(.80 if n else .98), g*(1. if n == 0 else .36), E=E if n == 0 else None, golge=.5 if n == 0 else 0.)
    m = np.clip(e, 0, 1); n = len(q)
    for u in np.linspace(0, n-1, 26).astype(int): isik_noktasi(F, q[u, 0], q[u, 1], 24*z**.5, .085*g*(.15+1.7*m[u]), (.38, .74, 1.))
    if uc < 1: isik_noktasi(F, *q[-1], 30, 1.1*g)
    return K
# ---------- kendi sesleri: ağızdan çıkan beyaz şerit (konuşma şeridi)
def ses_serit(F, x, y, z, t, t0, tur, tb):
    """tur: 'rahip' gergin, köşeli, hızla fırlar · 'kral' ağır ağır dalgalanarak akar · 'kass' yükselir, sonra takatsiz yere düşer. x,y: dudak (ekran). tb: bittiği an"""
    u = t-t0
    if u <= 0: return
    a = 1-float(sg(t, tb-.10, tb+.12)); Q = lambda L: [(x+px*z, y+py*z) for px, py in L]
    if tur == 'rahip':                                 # gergin, köşeli: bağırış
        s = 9*math.sin(t*29)*math.exp(-1.8*u); L = [(-10, 0), (-130, -30), (-215, 26-s), (-330, -70+s), (-450, -8-s), (-600, -120+s*2), (-760, -40-s*2), (-960, -170+s*2), (-1150, -120)]; P = np.array(Q(L)); D = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; q = np.linspace(0, D[-1], 300); P = np.stack([np.interp(q, D, P[:, i]) for i in (0, 1)], 1); P = cv2.GaussianBlur(P.astype(f32)[:, None], (1, 31), 4.2, borderType=cv2.BORDER_REPLICATE)[:, 0]; banderol(F, P, 112*z, (90+1500*cik(u/.55)+160*u)*z, kivrim=.13/z, faz=.10+.16*math.sin(t*19), a=a, tohum=3, sert=1.)
    if tur == 'kral': d = lambda i: 14*math.sin(t*2.6-i*.9); banderol(F, Q([(6, 0), (120, 20+d(1)), (250, -44+d(2)), (400, -96+d(3)), (560, -30+d(4)), (720, 34+d(5)), (900, -40+d(6)), (1120, -100)]), 104*z, (50+760*cik(u/1.2))*z, kivrim=.50/z, faz=-.25+t*.35-tb*.35, a=a, tohum=5)
    if tur == 'kass':                                  # yükselir, ağzından kopar, iki karış ötede yere düşer
        kop = max(0., u-.66); s = 6*math.sin(t*5); L = [(6, -4), (74, -44), (150, -140+s), (250, -232-s), (372, -262+s), (478, -206), (548, -104-s), (600, 30)]; banderol(F, Q(L), 98*z, (40+920*cik(u/.62))*z, d0=0. if kop <= 0 else (70+130*cik(kop/.3))*z, kivrim=(.55+.5*min(1, kop))/z, faz=.15+u*.5+kop*1.3, a=a, tohum=9, oteleme=(22*kop*z, .5*1500*kop*kop*z), don=.9*kop*kop)
def gorunur(k, x, boy): return abs((x-k[0])*k[2]) < 960+boy*k[2]*.85
def zemin(k, t, g=1.):
    K = MS.zemin((k[0]*.55, k[1], .9+.1*k[2]), t, guc=g, yildiz=.8); return K[0].copy(), K[1].copy()
# ---------- zaman ve kamera
t3 = A('L03'); tKR = A('L03@kral'); tKA = A('L03@Kassandra'); tO = A('L03@O'); tGE = A('L03@genç'); tHE = A('L03@hep'); tSE = A('L03@sesimle'); t3S = A('L03$'); tKOP = t3S+.12
_c = {}
def cevir_(k): return (-(1225-k[0])*4.9, 60-(1955-k[1])*4.9, k[2]*200/980)      # levha kamerası -> bu dünya (genç adam aynı yerde kalır)
def kam(t):
    b = _c['b']; y = [(b+.14, cevir_(_c['lev'](b+.14))), (t3-.14, (RAH[0]-60, 10, 1.), lambda u: git(u, 2.4)), (tKR-.42, (RAH[0]-30, 0, 1.05), io), (tKR+.02, (KRA[0]+30, 0, 1.0), git), (tKA-.42, (KRA[0]+60, -4, 1.05), io), (tKA+.02, (KAS[0]-20, 0, 1.0), git), (min(tO-.24, tKA+1.75), (KAS[0], -10, 1.07), io), (tO+.24, (0, 0, .94), git), (tSE, (0, 0, 1.0), io), (t3S+.6, (0, 0, 1.0), io)]
    if t < b+.14: X, Y, z = cevir_(_c['lev'](t))
    else: X, Y, z = yol(t, y)
    c, d = el(t, 2.2*float(sg(t, t3-.3, t3))*(1-float(sg(t, t3S-.2, t3S+.2))), 21); return X+c/z, Y+d/z, z
def kare(t, lev, b, kam_lev):
    _c['b'], _c['lev'] = b, kam_lev; k = kam(t); X, Y, z = k; g = float(sg(t, b-.02, b+.34)); K = zemin(k, t); F, E = K; F *= .55+.45*float(sg(t, b+.2, t3)); hiz = abs(kam(t+.017)[0]-kam(t-.017)[0])*z
    sx = lambda x: (x-X)*z+960; sy = lambda y: (y-Y)*z+540
    if lev is not None and g < 1: (L, M_), _ = lev(t); F *= g; F += L*(1-g); E *= g; E += M_*(1-g)
    durak = hiz < 260                                 # savrulurken yüz işlevlerini atla (hız)
    if gorunur(k, RAH[0], RAH[2]*1.25):
        dt = t3-A('D02'); ag = portre.soz_agzi(t-dt, 'D02') if durak else 0.; b_ = O.gec(t, [(0, (-1., 0.)), (min(tKR-.62, A('L03@konuştu')), (-.5, 1.))], .15, 0, .05); u = O.vur(t, t3+.02, .3, .1, .15); portre.laokoon(K, sx(RAH[0])+10*ag, sy(RAH[1]), RAH[2]*z, bakis=b_, agiz=.40+.60*ag, kas=1., bas=.25*u*ag, kol=.12+.22*u+.03*math.sin(t*9)*ag, nefes=ag, golge=.4, kirp=O.zarf(t, tKR-.60, .05, .02, .09))
        if durak: p = portre.yeri('laokoon', 'dudak', sx(RAH[0]), sy(RAH[1]), RAH[2]*z); ses_serit(F, p[0]-4*z, p[1]+8*z, z, t, t3+.04, 'rahip', tKR-.40)
    if gorunur(k, KRA[0], KRA[2]):
        dt = tKR-A('F12'); ag = portre.soz_agzi(t-dt, 'F12') if durak else 0.; portre.priamos(K, sx(KRA[0]), sy(KRA[1]), KRA[2]*z, bakis=O.gec(t, [(0, (0., 0.)), (tKR+.30, (1., .15))], .15, 0, .05), agiz=ag*.85, bas=.5*O.zarf(t, tKR+.35, .18, .25, .4), yas=.16, nefes=.5+.5*math.sin(t*1.7), golge=.4)
        if durak: p = portre.yeri('priamos', 'dudak', sx(KRA[0]), sy(KRA[1]), KRA[2]*z); ses_serit(F, p[0]+6*z, p[1]+2*z, z, t, tKR+.08, 'kral', tKA-.36)
    if gorunur(k, KAS[0], KAS[2]):
        dt = tKA-A('J02'); ag = portre.soz_agzi(t-dt, 'J02') if durak else 0.; son_ = float(sg(t, A('L03@sesiyle#3')+.1, A('L03@sesiyle#3')+.7)); KO.kassandra(K, sx(KAS[0]), sy(KAS[1])+8*son_, KAS[2]*z, bakis=O.gec(t, [(0, (0., 0.)), (A('L03@sesiyle#3')+.15, (-.2, .9))], .2, 0, .05), agiz=ag, kas=1.6-.5*son_, bas=-.05*math.sin(t*3.1)*(1-son_)+.09*son_, kirp=.45*son_, golge=.4)
        if durak: ses_serit(F, sx(KAS[0])+22*z, sy(KAS[1])+92*z, z, t, tKA+.10, 'kass', tO-.16)
    uc = kis((t-b+.04)/1.05)**1.6; kop = kis((t-tKOP)/.42); don_ = None
    if gorunur(k, SIN[0], SIN[2]):
        ag = portre.soz_agzi(t, ['L02', 'L03'])*.72; gu = .55*float(sg(t, t3S-.05, t3S+.25)); w = float(sg(t, tHE, tHE+.2)); portre.sinon(K, sx(0), sy(SIN[1]), SIN[2]*z, bakis=(0., 0.) if t > b+.5 or t < t3 else (0., 0.), kirp=O.zarf(t, tHE-.42, .06, .02, .10), agiz=ag, gulus=gu, bas=.12*math.sin(t*2.7)*w*(1-float(sg(t, t3S, t3S+.2))), nefes=.5+.5*math.sin(t*1.6), golge=.4, a=min(1., g*1.25) if lev is not None else 1.)
    dd = portre.yeri('sinon', 'dudak', sx(0), sy(SIN[1]), SIN[2]*z)
    if kop < 1: iplik_ciz(K, k if kop == 0 else (X, Y-900*kop*kop, z), t, ['L02', 'L03'], g=(1-kop)**.7, uc=uc, bas=dd[:2] if kop == 0 else None)
    isikla(K, t, kf(t, [(b, .15), (t3, -.3), (tKR, .2), (tKA, -.2), (tO, .1), (t3S, 0.)]), -.5, guc=.9, altin=.85, cam=.4); F = parla(K[0], .84, 16, .34); return yolbul(F, kam, t, 30, .5)
