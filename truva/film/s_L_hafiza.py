"""L03: tek kare, dört kişi yan yana, karanlıkta. Işık sırayla birinden ötekine geçer; söz kimdeyse ağzından KENDİ teli çıkar (rahip köşeli kızıl, kral burgulu gümüş, Kassandra saçaklı mor) ve tepedeki şeride kendi sözünü yazar:
DELİRDİNİZ Mİ · ARTIK BİZDENSİN · TRUVA YANACAK (sonuncu harf harf dökülür: ona kimse inanmadı). En sağda, karanlıkta genç adam baştan beri oradadır: anlatıcının her hecesinde ağzı oynar, dudağındaki ince altın tel titrer.
"O genç adam": ışık ona gelir. Kamera hiç kıpırdamaz."""
from motor import *
from zaman import A
import oyun as O, portre, kass_oyna as KO, masal as MS, s_L_yazi as YZ, s_L_tel as TL, s_L_ad as AD
t3 = A('L03'); tRA = t3; tKR = A('L03@kral'); tKA = A('L03@Kassandra'); tO = A('L03@O'); tGE = A('L03@genç'); tHE = A('L03@hep'); tBN = A('L03@benim'); tSE = A('L03@sesimle'); t3S = A('L03$')
YER = dict(rahip=((296, 634, 620), (318, 628, 760)), kral=((764, 634, 620), (790, 626, 760)), kass=((1206, 626, 590), (1200, 612, 720)), sinon=((1648, 632, 600), (1452, 596, 840)))      # karanlıkta / ışıkta: x, y, boy
ACIK = dict(rahip=(tRA-.14, tKR-.10), kral=(tKR-.08, tKA-.10), kass=(tKA-.08, tO-.06), sinon=(tO-.10, 1e9))
SES_ = dict(rahip=(tRA+.10, .74), kral=(tKR+.06, .66), kass=(tKA+.06, .66))                      # şeridin (ve ağzının) başladığı an, süresi
KOYU = np.array((.150, .135, .130)); tCEK = AD.tTOP                                              # tCEK: L02'nin portresi karanlığa, sağdaki yerine çekilir
def isik(kim, t): a, b = ACIK[kim]; return float(sg(t, a, a+.15))*(1-float(sg(t, b, b+.16)))
def one(kim, t): a, b = ACIK[kim]; return O.vur(t, a, .32, 0., .05)*(1-float(sg(t, b, b+.28)))
def yer(kim, t): a, b = YER[kim]; w = one(kim, t); return tuple(p+(q-p)*w for p, q in zip(a, b))
def agzi(kim, t):
    """kendi sözünü söyler: beş hece, şeritle birlikte"""
    t0, s = SES_[kim]; u = (t-t0)/s; return 0. if not 0 < u < 1.25 else (.30+.55*abs(math.sin(math.pi*u*5))**.8)*(1-float(sg(u, 1., 1.25)))
def zemin(t):
    F, E = kara(); F[:] = AD.lac(); return F, E
# ---------- dört portre
def rahip(K, x, y, b, ag, tn, t):
    n = .5+.5*math.sin(t*1.7+1); f = portre.yuz_laokoon((-.25, .0), O.kirpma(t, 3, 3.1), .16+.84*ag, .6+.4*ag, 1.); portre._kur(K, 'laokoon', [('p_laokoon_govde', None, (3040, 2262-1.7*n), 0., {}), portre._bas('laokoon', 'sL_rahip_bas', f, -.10*ag, n, None)], x, y, b, None, 0., True, dict(ton=tn, golge=.4, gx=8, gy=10, gb=14))
def kral(K, x, y, b, ag, tn, t):
    n = .5+.5*math.sin(t*1.5+2); f = portre.yuz_priamos((.55, .0), O.kirpma(t, 9, 3.3), ag*.8, 0., 1., 0.); portre._kur(K, 'priamos', [('p_priamos_govde', None, (893, 1992-1.7*n), 0., {}), portre._bas('priamos', 'p_priamos_bas', f, .06*ag, n, None)], x, y, b, None, 0., False, dict(ton=tn, golge=.4, gx=8, gy=10, gb=14))
def kass(K, x, y, b, ag, tn, t): KO.kassandra(K, x, y, b, bakis=(.18, .02), kirp=O.kirpma(t, 4, 3.0), agiz=ag, kas=1+.6*ag, bas=.02*math.sin(t*1.3)-.03*ag, ton=tn, golge=.4, gx=8, gy=10, gb=14)
def genc(K, x, y, b, tn, t, bakis=None, kay=None, a=1.):
    bk = O.gec(t, [(0, (-1., .1)), (tRA-.02, (-1., -.1)), (tO+.02, (0., 0.))], .16, 0, .05) if bakis is None else bakis; ag = portre.soz_agzi(t, ['L02', 'L03'])*.7 if kay is None else kay; kp = max(O.zarf(t, tO+.02, .06, .02, .10), O.zarf(t, tHE-.10, .06, .02, .10)); portre.sinon(K, x, y, b, bakis=bk, agiz=ag, kirp=kp, nefes=.5+.5*math.sin(t*1.6), ton=tn, a=a, golge=.4, gx=8, gy=10, gb=14)
def dudak(kim, x, y, b):
    if kim == 'kass': s = b/142.; return x+(764-764+3)*s, y+(1064-1036)*s
    return portre.yeri({'rahip': 'laokoon', 'kral': 'priamos', 'sinon': 'sinon'}[kim], 'dudak', x, y, b, ayna=kim == 'rahip')[:2]
# ---------- şeritler: tepede, hep aynı okuma yerinde
SRT = dict(rahip=(424., 158., 1.94, 'kizil'), kral=(420., 158., 1.72, 'gumus'), kass=(470., 158., 1.78, 'mor'))      # sol ucu x, orta y, px/birim, teli
def tel_yolu(kim, x, y):
    if kim == 'rahip': return [(x, y), (x+58, y+16), (x+128, y-14), (x+176, y-92), (x+178, y-196), (x+150, y-300), (x+146, y-390), (x+176, y-470)]
    if kim == 'kral': return [(x, y), (x+62, y+14), (x+128, y-10), (x+186, y-78), (x+214, y-176), (x+200, y-286), (x+206, y-392), (x+230, y-500)]
    return [(x, y), (x+46, y+10), (x+104, y-14), (x+142, y-84), (x+140, y-178), (x+112, y-262), (x+108, y-356), (x+118, y-440), (x+140, y-510)]
DUS = [0, 7, 3, 10, 5, 1, 8, 11, 4, 2, 9, 6]                                                      # Kassandra'nın harflerinin düşüş sırası
def soz(K, kim, t):
    t0, s = SES_[kim]; b = ACIK[kim][1]
    if not t0-.02 < t < b+.9: return
    x, y = dudak(kim, *yer(kim, t)); x0, y0, q, tur = SRT[kim]; u = float(io((t-t0)/s))*.55+.45*kis((t-t0)/s); g = isik(kim, t); a = g if kim != 'kass' else 1-float(sg(t, b+.05, b+.45)); P = tel_yolu(kim, x, y)
    ses = lambda v: agzi(kim, v); kop = float(sg(t, tO-.42, tO-.1)) if kim == 'kass' else 0.
    TL.tel(K, P, t, tur, ses, u0=.55*kop, u1=kis((t-t0+.06)/.16), kal=5.2, gen=9., a=g, uc_isik=0. if t > t0+.12 else 1.)
    def harf(i, c):
        if kim != 'kass':
            v = (t-t0)/s*len(YZ.dizgi(kim)[0]); w = kis((v-i*.92)*.9); return dict(dy=-10*math.sin(math.pi*w)*(1-w)) if w > 0 else {}
        d = tO-.86+.055*DUS.index(i); v = t-d
        if v <= 0: return {}
        r = np.random.default_rng(i*7+1); g_ = v*v*1500; return dict(dx=(r.random()-.5)*150*v, dy=-26*v*8*math.exp(-6*v)+g_, rot=(r.random()-.5)*7*v, dolu=((.72, .74, .84), float(sg(v, .02, .20))), a=1-float(sg(v, .55, .85)))
    yy_ = y0+(26*float(gir(kis((t-tO+.30)/.7))) if kim == 'kass' else 0.); YZ.serit(K, kim, x0, yy_, q, min(1., u), t, rot=.012*math.sin(t*1.1), dal=.75, hiz=2.6, a=a, harf=harf)
# ---------- altın tel: genç adamın dudağından; önce karanlıkta kısa, sonra bütün kareye uzanır
def altin_yol(t, x, y, w=1.):
    s = lambda i: 5*math.sin(t*1.2+i*1.7); return [(x, y), (x-60, y+24+s(1)), (x-150, y+66+s(2)), (x-270, y+74+s(3)), (x-420, y+44+s(4)), (x-600, y+58+s(5)), (x-800, y+88+s(6)), (x-1000, y+62+s(7)), (x-1200, y+80+s(8)), (x-1500, y+60)]
def altin_boy(t): return kf(t, [(tCEK+.5, 0.), (tCEK+.8, .105), (tO-.05, .115), (tGE, .15), (tHE-.05, .20), (tSE+.05, .86, io), (t3S, 1.)])
def kare(t):
    s0 = float(sg(t, tCEK+.10, tCEK+.60)); w = float(io((t-tCEK)/.66))
    if s0 < 1 and t < AD.tKOP+.5: K, (x, y, b) = AD.ad_kare(t)
    else: K = zemin(t); x, y, b = AD.PORT
    F, E = K; ak = [k for k in ('rahip', 'kral', 'kass', 'sinon') if isik(k, t) > 0]
    if s0 > 0:
        for k_, g in ((k_, isik(k_, t)) for k_ in ak):       # söz kimdeyse arkasında soluk bir ışık
            X, Y_, B = yer(k_, t); F += (np.exp(-(((xx-X*S)/(430*S))**2+((yy-(Y_-20)*S)/(420*S))**2))*g*(.9 if k_ != 'sinon' else .7))[..., None]*np.array((.105, .055, .034), f32)
        F *= 1-.0*s0; sus = 1-.72*float(sg(t, tO-.05, tO+.35)); tn = lambda k_: tuple(float(v) for v in (KOYU*sus+(1-KOYU*sus)*isik(k_, t))*s0)
        for k_, f in (('rahip', rahip), ('kral', kral), ('kass', kass)): X, Y_, B = yer(k_, t); f(K, X, Y_, B, agzi(k_, t), tn(k_), t)
    # genç adam: L02'nin portresi karanlığa çekilir; "O genç adam"da ışığa gelir
    X, Y_, B = yer('sinon', t); X, Y_, B = x+(X-x)*w, y+(Y_-y)*w, b*(B/b)**w; g = 1-w*(1-.0) if t < tRA+.2 else 0.; g = max(g, isik('sinon', t)); ts = tuple(float(v) for v in KOYU*1.15+(1-KOYU*1.15)*g)
    lx, ly = dudak('sinon', X, Y_, B); u = altin_boy(t); P = altin_yol(t, lx-4, ly)
    genc(K, X, Y_, B, ts, t, a=float(sg(t, AD.tKOP-.04, AD.tKOP+.18)))        # levhanın kendi başı erirken portresi belirir
    if t > tCEK+.4: TL.tel(K, P, t, 'altin', lambda v: portre.soz_agzi(v, 'L03'), u1=u, kal=4., gen=15., parlak=.80+.30*isik('sinon', t))
    m = np.zeros((H, W), f32)+.10
    for k_ in ak: X, _, B = yer(k_, t); m = np.maximum(m, np.exp(-(((xx-X*S)/(B*.62*S))**2)**2)*isik(k_, t))
    E[..., 0] *= np.maximum(m, 1-w) if t < tRA+.2 else m
    isikla(K, t, kf(t, [(AD.tKOP, .1), (tRA, -.6), (tKR, -.2), (tKA, .2), (tO, .5)]), -.5, guc=.85, altin=.8, cam=.28)
    AD.sinon_serit(K, t); [soz(K, k_, t) for k_ in ('rahip', 'kral', 'kass')]
    return parla(K[0], .84, 16, .30)
