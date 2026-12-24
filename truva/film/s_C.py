"""C: Kumsal. On yılın sonu, ilk sabah. (İkinci tur: üç uzun plan ve iki yakın; savrulma yerine süzülen kamera.)
C01 (s_C_sur) levhanın denizine dalış; altın filo; geri çekilince kral Priamos'un omzu: mazgalın taşına on çentik kazır, uyuyakalır; sabah önce bir gözü açılır; gemiler yaprak yaldız gibi silinir; bomboş deniz, iki tepeli ada, ardında tek direk ucu (kimse söylemez)
C02-C04a (s_C_sahil) kapı açılır, şehir kumsala dökülür; boş kampta miğferli çocuk, parmağın ucunda altın çadır ve gemiler; gölge düşer, herkes başını kaldırır; dev tahta toynak, biri vurur, mine kabuğu düşer
C04b dağ gibi: levhanın tek parça göğünde baş; gözünü bize indirir   C05 her öneri altınla gelir, at gözüyle izler; burgu kapağın ortasına dayanır   C06 kapağın aralığında bir göz; ürküp kaçış"""
import kukla_ince, types
from motor import *
from zaman import A, Z
import oyun as O, masal as MS, at_goz
from at import at
from k_levha import duzey_ciz
from s_C_halk import *
from s_C_oneri import alev, burgu, DIL2
B_ = Z.get('SAHNE') or {}; T0 = B_.get('C', A('C01')-.68); T1 = B_.get('D', A('D01')-.30)
def sirala(*L, ara=.06):
    """arka arkaya gelen anlar: seslendirme kaysa da sıra bozulmaz"""
    o = [L[0]]
    for t in L[1:]: o.append(max(t, o[-1]+ara))
    return o
# ---------- anlar
tDAL, tSEH, tON, tKUS, tSAB, tUYA, tKI, tDEN, tTEK, tYOK, t1S = sirala(T0+.40, A('C01@şehri'), A('C01@on'), A('C01@kuşattı$'), A('C01@Bir'), A('C01@Truva'), A('C01@ki'), A('C01@denizde'), A('C01@tek'), A('C01@yok'), A('C01$'))
tKAP, tACT, tCOL, tCOC, tBUT, tKUM, tDOK, t2S = sirala(A('C02@Kapıları'), A('C02@açtılar'), A('C02@Çoluk'), A('C02@çocuk'), A('C02@bütün'), A('C02@kumsala'), A('C02@döküldü'), A('C02$'))
t3, tKMP, tBIR, tGOS, tASL, tSUA, tGEM, tBUR, tDUR, t3S = sirala(A('C03'), A('C03@kampını'), A('C03@birbirlerine'), A('C03@gösteriyorlardı'), A("C03@Aşil'in"), A('C03@şuradaydı'), A('C03@gemiler'), A('C03@burada'), A('C03@dururdu'), A('C03$'))
t4, tAT, tDUU, tTAH, tDAG, tGIB, t4S = sirala(A('C04'), A('C04@at'), A('C04@duruyordu'), A('C04@Tahtadan'), A('C04@dağ'), A('C04@gibi'), A('C04$'))
tGOL = min(t3S+.08, t4-.98); tBEY = t4-.07                                      # gölge; toynağın beyazı
tADA = min(tYOK+.42, tKAP-.80)                                                    # adaya sıçrama
tSUR = tON-.22; tBAK = min(tKI+.12, tDEN-.42)                                    # taşa varış; bekçinin gözünü izleyip denize sıçrama
CEN = [tON-.16+(tKUS+.24-tON+.16)*i/9 for i in range(10)]                               # on çentik
# ---------- boş deniz: K sahnesi 5:57'de TAM BU kadraja geceleyin döner (K bu iki satırı dosyadan okur)
DENIZ_KAM = (520., 200., 4.2)                                                     # dünya y_deniz; ufuk (y=150) ekranda 330/1080. Aynı kadraj: s_C_sur.bos_deniz(t)
DIREK = (556., 121.3)                                                             # ipucu direğin adanın belinden çıktığı yer (y_deniz)
tCIK = tDAG-.10; tVAR = tCIK+.98; tIND = max(tVAR+.10, t4S+.12); tBIZE = min(tIND+.85, A('C05')-.42); tVUR = [tTAH, tTAH+.27]      # başa düz kesme; varış; bakışın bize inişi; toynağa iki vuruş
q = types.SimpleNamespace(**{k: v for k, v in globals().items() if k[:1] == 't' and k[1:2].isupper() or k in ('t3', 't4', 't1S', 't2S', 't3S', 't4S', 'CEN')})
import s_C_sur as SUR, s_C_sahil as SAH
# ---------- C01a: levhanın denizinden 156v'nin denizine
def kam_dalis(t):
    import s_B
    x, y, z = s_B.kam_(T0); return yol(t, [(T0, (x, y, z)), (tDAL+.06, (1400, 1555, 8.5), gir)])
def dalis(t):
    """B'nin son karesinden devam: aynı levha, aynı ışık (yönü, gücü, altını), aynı parlama ve yumuşama"""
    import s_B
    k = kam_dalis(t); K = s_B.mine(k) if hasattr(s_B, 'mine') else levha('levha').ciz(k, kenar=cv2.BORDER_REPLICATE); K = (K[0].copy(), K[1].copy()); lx = kf(T0, [(s_B.tS, -.1), (s_B.tS+.9, -.6)]) if hasattr(s_B, 'tS') else -.6; isikla(K, t, lx, -.35, guc=1.35, altin=.85, cam=.5); F = parla(K[0], .84, 18, .34); F = odak(F, 0, 0, .62, 4.5, 1.); return yolbul(F, kam_dalis, t, 30, .5)
def ek_karsila(F, t):
    """film.py bu ekte EK_RENK['C'] ile çarpıyor (eski B'ye göre ölçülmüştü); çarpan durdukça etkisi burada geri alınır, kalkarsa kendiliğinden susar"""
    if t-T0 >= .3: return F
    try: from film import EK_RENK
    except Exception: return F
    r = EK_RENK.get('C'); u = 1-(t-T0)/.3; u = u*u*(3-2*u); return F if r is None else F/(1+(np.asarray(r, f32)-1)*f32(u))
# ---------- C04b: dağ gibi. Baş levhanın tek parça göğünde; yele ve baş planın başından sonuna kadrajda
GOK_KAM = (1332., 1062., 1.53)                                                   # yazı şeridi, kesik bulut yok
def kam_bas(t): x, y, z = yol(t, [(tCIK-.02, (1822, 2640, 1.06)), (tVAR, (1800, 2492, 1.36), lambda u: .5-.5*math.cos(math.pi*kis(u))), (tBIZE+.30, (1792, 2452, 1.62), io), (t5, (1791, 2448, 1.66), io)]); a, b = el(t, 1.8, 61); return x+a/z, y+b/z, z
def marti(K, x, y, b, t, yon=1):
    """küçük mine martı: iki kanat yayı; ölçek duygusu"""
    F, E = K; c = math.sin(t*8.3+x); w = np.linspace(0, 1, 14); L = np.stack([x-yon*b*w, y-b*(.42*np.sin(w*2.2)*(.35+.65*c)-.10*w)], 1); R = np.stack([x+yon*b*.92*w, y-b*(.42*np.sin(w*2.2)*(.35+.65*c)-.02*w)], 1)
    for P in (L, R): cizgi(F, P*S, b*.17*S, (.09, .075, .09), 1., uc=(.6, .05)); cizgi(F, P*S, b*.105*S, (.95, .94, .945), 1., uc=(.6, .05))
def bas_plan(t):
    k = kam_bas(t); u = (k[2]-1.06)/.60; K = levha('levha_z').ciz((GOK_KAM[0]+16*(1-u), GOK_KAM[1]-30*(1-u), GOK_KAM[2]*(1+.05*u))); K = (K[0].copy(), K[1].copy()); F, E = K; F *= np.array((1.10, 1.06, 1.02), f32)
    for i, (x0, y0, b, h) in enumerate(((1500, 190, 30, -70), (1610, 262, 21, -58), (300, 300, 24, 52))): marti(K, x0+h*(t-tCIK), y0+14*math.sin(t*1.3+i)-60*(1-u), b, t+i*.7, 1 if h > 0 else -1)
    iz_ = io(kis((t-tIND)/(tBIZE-tIND))); bak = tuple(p+(q_-p)*iz_ for p, q_ in zip((.62, -.62), (-.32, .30))); kr = .28*math.sin(math.pi*min(1, iz_*1.05))
    at(K, k, 1800, 3870, 1., bakis=bak, kirp=kr, bas=-.050+.110*iz_, golge=0., t=t)
    isikla(K, t, kf(t, [(tCIK, .5), (tVAR, -.5), (tBIZE, -.2)]), -.6, guc=.85, altin=1., cam=.6); F = parla(F, .90, 14, .26); return yolbul(F, kam_bas, t, 30, .2)
# ---------- C05: iki kişi atın önünde tartışır; söyledikleri atın başına altınla gelir. At gözüyle izler
t5, tICE, tALA, tDE1, tBAS, tKAR, tCKT, tDNZ, tATA, tDE2, tYA, tYAK, tHIC2, tKRN, tDEL, tICI, tBAK5, t5S = sirala(A('C05'), A('C05@içeri'), A('C05@alalım'), A('C05@dedi'), A('C05@başkası'), A('C05@karşı'), A('C05@çıktı'), A('C05@Denize'), A('C05@atalım'), A('C05@dedi#2'), A('C05@ya'), A('C05@yakalım'), A('C05@Hiç'), A('C05@karnını'), A('C05@delip'), A('C05@içine'), A('C05@bakalım'), A('C05$'))
t6, tIC6, tBKM, tENB, tAKL, tGEL, t6S = sirala(A('C06'), A('C06@içine'), A('C06@bakmak'), A('C06@en'), A('C06@akıllarına'), A('C06@geldi'), A('C06$'))
KEM_ = (1870., 3390.)
def kam_tart(t):
    y = [(t5-.05, (1872, 2572, .965)), (tBAS-.15, (1862, 2560, 1.03), io), (tCKT-.12, (1874, 2560, 1.06), io), (tCKT+.16, (1868, 2556, .99), git), (tYAK-.1, (1858, 2550, 1.02), io), (tYAK+.14, (1850, 2470, .97), cik), (tHIC2-.20, (1850, 2474, .985), io), (tBAK5+.12, (2100, 2946, 2.45), lambda u: .5-.5*math.cos(math.pi*kis(u))), (t5S+.10, (2106, 2954, 2.62), io), (t6-.05, (2110, 2964, 2.95), io)]
    x, y_, z = yol(t, y); a, b = el(t, 2.2, 71); s = O.sars(t, [(tCKT+.02, 8.), (tATA+.02, 15.), (tYAK+.02, 10.)]); return x+(a+s[0])/z, y_+(b+s[1])/z, z
def konus(t, a, b, f=0.): return float(sg(t, a, a+.08))*(1-float(sg(t, b, b+.15)))*(.42+.40*math.sin(t*17+f)*math.sin(t*7.3+f))
BURGU_UC, BURGU_ACI = (2010., 3016.), -.50                                        # kapağın ortası: menteşenin altı, sürgünün üstü
def burgu_elli(K, k, t):
    """T saplı burgu: iki yumrukla sağ üst köşeden gelir, kapağın ortasına dayanır; kaçışta geri çekilir"""
    gel = 1-float(sg(t, tKRN+.02, tBAK5+.08)); kac = kis((t-t6-.02)/.30)**2; of = 640*gel**1.15+900*kac
    if of > 1300 or t < tKRN: return
    c, s = math.cos(BURGU_ACI), math.sin(BURGU_ACI); tit = .9*math.sin(t*39)*(gel < .02)*(1-kac); ux, uy = BURGU_UC[0]+c*of+tit, BURGU_UC[1]+s*of+tit*.4; tw = 3.2*(1-gel)+.55*math.sin(t*6.5)*(gel < .3); olc = .60; burgu(K, k, ux, uy, t, tw, .455, BURGU_ACI, 1., olc)
    L_ = 350*olc+34; mx, my = ux+c*L_, uy+s*L_; eg = .30*math.sin(tw*2*math.pi*.5); nx, ny = -math.sin(BURGU_ACI+eg), math.cos(BURGU_ACI+eg); X, Y, z = k; w = lambda x, y: ((x-X)*z*S+W/2, (y-Y)*z*S+H/2); B_ = 104.
    P = np.array([w(mx+nx*v, my+ny*v) for v in np.linspace(-B_, B_, 16)]); cizgi(K[0], P, 27*z*S, (.07, .055, .07), 1.); cizgi(K[0], P, 22*z*S, (.12, .24, .40), 1.); cizgi(K[0], P-(c*4*z*S, s*4*z*S), 5*z*S, (.30, .52, .72), .9)      # tahta sap
    for v, no, dr in ((-60, 2, .06), (58, 3, -.05)): koy(K, f'sF1_el_{no}', mx+nx*v, my+ny*v, k, 1.02, BURGU_ACI-.285+eg*.35+dr, golge=.45, gx=-6, gy=12, gb=9)
def tartisma(t):
    k = kam_tart(t); X, Y, z = k; K = levha('levha_z').ciz(k); F, E = K
    ge, gd = kis((t-tICE+.10)/max(.4, tDE1+.05-tICE+.10)), kis((t-tCKT+.02)/1.05)      # kapı: çizilir; ikinci adam elinin tersiyle dağıtır
    dz, dzs = O.vur(t, tATA-.16, .34, .0, .10), float(sg(t, tYA+.02, tYAK+.02)); dg = dz*(1-dzs); ya = kis((t-tYAK+.10)/.30)*(1-float(sg(t, tHIC2+.05, tHIC2+.55)))
    if ge > 0 and gd < 1:
        bs = .84+.16*O.vur(t, tALA+.05, .45, .1, .08); X0, Y0 = KEM_; yy_ = Y0-(1-bs)*560
        if gd <= 0: MS.ciz(K, 'sC_kemer', k, ge, X0, yy_, sc=bs, ortu=.90, merkez=k[:2])
        else: MS.dagit(K, 'sC_kemer', k, gd, x=X0, y=yy_, sc=bs, kip='pul', ruzgar=(-520, 0), dusme=1100., tane=26000, hucre=64, merkez=k[:2])
    if ya > 0: alev(K, k, t, ya)
    # at: her öneriye gözü ve bedeniyle karşılık verir
    bk = O.gec(t, [(t5-1, at_goz.BIZ), (t5+.42, (-.9, .15)), (tICE+.12, (.1, -1.)), (tDE1+.1, (-.6, -.7)), (tBAS+.05, (.85, .10)), (tCKT+.05, (.1, -.8)), (tDNZ-.05, (.85, .1)), (tATA-.12, (-1., .30)), (tDE2, (-.8, .9)), (tYA+.05, (.85, .05)), (tYAK+.02, (0., -1.)), (tHIC2, (.9, .1)), (tKRN+.02, (.95, .80)), (tDEL+.35, (.8, 1.))], .11, 0, 0)
    sal = dg*math.sin(t*5.2); ro = -.050*O.zarf(t, tATA-.02, .10, .06, .5)+.032*sal-.018*O.zarf(t, tCKT, .05, .05, .3); yk = -46*dg*(1+.25*math.sin(t*5.2+1.3)); irk = O.zarf(t, tYAK, .06, .1, .5); sas = min(1., O.zarf(t, tATA-.05, .08, .5, .4)+O.zarf(t, tYAK, .08, .5, .4)+.8*O.zarf(t, tKRN+.1, .1, 1.2, .5)); tir = .0025*math.sin(t*70)*O.zarf(t, tDEL, .2, 1., .4)
    at(K, k, 1800-14*irk, 3870+yk, 1., ro+tir, bakis=bk, kirp=O.kirpma(t, 4, 2.6, .14, yasak=[(tATA-.2, tDE2), (tYAK-.2, tHIC2), (tKRN, t6)])*.9, bas=-.045*irk-.03*O.zarf(t, tICE+.1, .2, .5, .4)+.04*float(sg(t, tKRN, tDEL))-.05*O.zarf(t, tATA-.05, .1, .2, .5), ac=.03, sasir=sas, golge=.4, t=t)
    if ya > 0: alev(K, k, t, ya, DIL2)
    if dg > .01:                                      # dalga: soldan kalkar, karnına vurur; at yüzer
        vz = 1-dg; MS.ciz(K, 'm_firtina_on', k, 1., 1900, 3270+520*vz, sc=1.0, ortu=.96, bukum=MS.dalgali(t, 24, 520, 2.4), merkez=k[:2]); cr = O.vur(t, tATA-.12, .30, 0, .06)*(1-float(sg(t, tATA+.35, tDE2+.25))); MS.ciz(K, 'm_firtina_dev', k, 1., 1330+110*cr, 3240+950*(1-cr), sc=1.02, sx=-1, ortu=.96, bukum=MS.dalgali(t, 14, 700, 2.), merkez=k[:2])
        O.kivilcim(F, k, 1420, 2980, t, tATA+.03, n=46, hiz=900, sure=.8, r=4.2, tohum=4, aci=-1.1, yay_=1.0); O.halka(K, k, 1450, 3000, t, tATA+.02, hiz=700, en=60, bukme=6, altin=.6, ak=.06, omur=.7, sik=1)
    burgu_elli(K, k, t)
    # öndeki iki tartışmacı
    gA = O.vur(t, t5+.10, .26, 0, .12)*(1-float(sg(t, tKRN+.05, tKRN+.7))); gB = O.vur(t, tBAS-.10, .22, 0, .14)*(1-float(sg(t, tDEL-.05, tDEL+.7)))
    kA = O.zarf(t, tKAR-.02, .08, .4, .5)+.8*O.zarf(t, tATA, .08, .3, .5)+1.1*O.zarf(t, tYAK, .08, .4, .5); ag_ = konus(t, tICE-.05, tDE1-.05); fA = kar(ifad('gul', by=-.15, bx=.8), ifad('irkil', bx=.95, by=-.1), min(1., kA)) if IF else None
    if fA: fA = {**fA, 'ag': max(fA['ag']*(.5 if t < tICE else 1), ag_), 'bx': .9 if t > tICE else .3}
    levhali(K, '18', k, t, 1138-700*(1-gA)-46*kA, 3960+120*(1-gA), 1.55, egil=.07*O.zarf(t, tICE, .1, .6, .4)-.07*kA+.02*math.sin(t*2.2), bas_rot=.10*O.zarf(t, tICE, .1, .3, .3)+.05*math.sin(t*9)*ag_-.10*kA, ifade=fA, golge=.5, k=4.)
    hB = O.zarf(t, tCKT-.10, .09, .10, .4)+.8*O.zarf(t, tDNZ-.05, .12, .5, .4)+.9*O.zarf(t, tYAK-.12, .10, .3, .4)+.6*O.zarf(t, tHIC2, .2, .8, .6); ag_ = konus(t, tKAR-.1, tCKT+.35, 1)+konus(t, tDNZ, tDE2, 2)+konus(t, tYA+.05, tYAK+.45, 3)+konus(t, tHIC2, tBAK5, 4); fB = kar(ifad('alay', ic=-.5), ifad('duz', ic=-.7, kas=.2, gul=-.2), .5+.5*math.sin(t*1.9)) if IF else None
    if fB: fB = {**fB, 'ag': ag_, 'bx': .8, 'by': 0.}
    levhali(K, '20', k, t, 2420+900*(1-gB)-70*hB, 3900+120*(1-gB), 1.55, egil=-.10*hB+.02*math.sin(t*2.6+1), bas_rot=-.09*hB+.05*math.sin(t*8.3)*ag_, ifade=fB, golge=.5, k=4.)
    isikla(K, t, kf(t, [(t5, -.4), (tKAR, .4), (tATA, -.6), (tYAK, .0), (tDEL, .5)]), -.6, guc=.85, altin=1., cam=.55); F = parla(K[0], .88, 14, .30); return yolbul(F, kam_tart, t, 30, .2)
# ---------- C06: kapağın aralığı, karanlıkta bir göz; ürküp kaçış
import s_C_yarik as YR
SON = (1990., 3010., 4.0)                                                   # D sahnesinin ilk kadrajı
tGIT = t6+.02; tACI = min(tBKM-.16, tENB-.5); tGOR = tENB-.10; tKPN = tAKL-.05; tKAC = tGEL-.03
def aralik(t):
    """kapağın açıklığı: içerideki biri dışarı bakmak için iter, görülünce çeker"""
    return .030+.096*O.vur(t, tACI, .55, 0, .06)*(1-O.vur(t, tKPN+.10, .16, 0, .0))+.004*math.sin(t*9)*O.zarf(t, tACI, .3, max(.1, tKPN-tACI-.4), .2)
def kam_yarik(t):
    y = [(tGIT-.2, (2110, 2964, 3.0)), (tGIT+.12, (2106, 2966, 3.05), io), (tACI+.02, (1903, 3078, 13.6), git), (tKAC, (1903.5, 3078.4, 15.0), io), (tKAC+.26, (1992, 3008, 3.62), lambda u: git(u, 2.4)), (tKAC+.75, SON, io)]
    x, y_, z = yol(t, y); g = 1-float(sg(t, tKAC+.5, T1-.12)); a, b = el(t, 2.2*g, 81); s = O.sars(t, [(tKAC+.20, 9.)]); return x+(a+s[0])/z, y_+(b+s[1])/z, z
def yarik(t):
    k = kam_yarik(t); X, Y, z = k; ac = aralik(t); w = float(sg(math.log(z), math.log(8.6), math.log(11.8))); lx = kf(t, [(t6, .5), (tACI, -.5), (tKAC, -.4), (T1, -.3)]); K = None
    if w < 1:
        K = levha('levha_z').ciz(k); K = (K[0].copy(), K[1].copy()); at(K, k, bakis=at_goz.SAG, ac=min(ac, .10), golge=.35, t=t)
    if w > 0:                                         # yakında ayrı, keskin çizim (s_C_yarik)
        kp = kf(t, [(tACI+.24, .62), (tACI+.46, .0), (tGOR+.10, .0), (tKPN-.16, .14), (tKPN+.02, 1.)]); bk = O.gec(t, [(tACI, (.95, -.55)), (tACI+.86, (-.15, .10)), (tGOR, (.02, .05))], .08, 0, 0); Y_ = (kara()); YR.ciz(Y_, k, ac, tuple(float(v) for v in bk), float(np.clip(kp+O.zarf(t, tACI+.92, .04, .02, .07), 0, 1)), t)
        if K is None: K = Y_
        else: K[0][:] = K[0]*(1-w)+Y_[0]*w; K[1][:] = K[1]*(1-w)+Y_[1]*w
    isikla(K, t, lx, -.5, guc=.95 if t > tKAC else .8, altin=1., cam=.6); F = parla(K[0], .88, 14, .28-.06*w); return yolbul(F, kam_yarik, t, 30, .5)
def kare(t, don=None):
    if t < tDAL: F = dalis(t)
    elif t < tKAP-.15: F = SUR.duvar(t, q)
    elif t < tCIK: F = SAH.sahil(t, q)
    elif t < t5-.03: F = bas_plan(t)
    elif t < t6: F = tartisma(t)
    else: F = yarik(t)
    if t6 <= t < t6+.30: u = float(sg(t, t6-.02, t6+.30)); F = tartisma(t)*(1-u)+F*u      # öndeki adam kapanırken erir (tek karede yok olmasın)
    w = .05
    if abs(t-tDAL) < w: u = float(sg(t, tDAL-w, tDAL+w)); F = dalis(t)*(1-u)+SUR.duvar(t, q)*u
    return bitir(ek_karsila(F, t), int(t*30), ken=1.-.15*float(sg(t, tKAC, T1-.1)))
