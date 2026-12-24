"""I: Eşikte dört duruş. Kahraman en küçük çocuk (turkuaz; J'de Kassandra'nın rengi): ipe dokunmak ister, sesi duyan tek o, sayan da o; sonunda o da şarkıya kaçar.
I01 biz surun içindeyiz: atın göğsü kemere sıkışır, taş çatlar · aynı kadraj açılır: on çentik parlar, üç Truvalı kazmayla çentiklerin üstüne vurur; duvar kendi ağırlığıyla iner, toz.
I02 atın ayağına teker takılır · ilmek boynuna oturur ve orada kalır · üç çocuk ipin altında birbirini omuzlar; en küçüğü parmağının ucuyla dokunur (altın bütün ip boyunca koşar), sonra ipe asılır.
I03-I08 TEK SABİT KADRAJ (s_I_esik.py): solda at, ortada eşik ve söve, sağda çekenler. İp gerilir, at yürür, teker eşiğe çarpar, sekip geri yuvarlanır, demir sesi, herkes donar, başlar karna döner. Dört kez; her seferinde bekleme kısalır, bakan azalır, dördüncüde kimse bakmaz. Çocuk her durakta söveye bir çentik atar: I II III IIII.
"daha yüksek sesle söylediler": teker eşiği tırmanır, atın gölgesi söyleyenlerin üstünden geçip kadrajı karartır · karanlıktan çocuk: ipe asılmış, gözü sımsıkı yumulu, bağıra bağıra söylüyor; omzunun yanındaki budak deliğinden bir göz ona bakar (imza). Sola savrulma."""
from motor import *
from zaman import A, hikaye, Z
import motor, oyun as O, kass_oyna as KO, s_I_cocuk as CO, s_I_duvar as DU, s_I_insan as IN, s_I_esik as ES
from at import at
from at_kapak import mizrak
from s_I_goz import budak_goz, BUDAK
import at_goz
T0, T1 = Z['SAHNE']['I'], Z['SAHNE']['J']
DEM = [q for q in (hikaye(v)[0] for v in Z['DEMIR']) if T0 < q < T1]                                   # dört demir, hikâye zamanında
# ---------------------------------------------------------------- anlar
tSIG = A('I01@sığmadı')+.03; tDUS = A('I01@Düşmanın'); tON, tYIL = A('I01@on'), A('I01@yılda$'); tGED = A('I01@gediği'); tKEN, tELL, tACT = A('I01@kendi'), A('I01@elleriyle'), A('I01@açtılar')
tTEK = A('I02@tekerlek')+.06; tTAK = A('I02@taktılar')+.05; tBOY = A('I02@boynuna'); tIPG = A('I02@geçirdiler')+.04; tCOC = A('I02@Çocuklar'); tSRK = A('I02@şarkı'); tIPE = A('I02@o'); tBIR = A('I02@bir'); tDOK = A('I02@dokunabilmek')+.20; tITI = A('I02@birbirini'); t2S = A('I02$')
tTAM = A('I03@Tam'); tESK = A('I03@eşikte'); tJ1 = min(A('I03@durdu')+.05, DEM[0]-.40); tKES = max(A('I04@Şarkı'), DEM[0]+1.0); t4S = A('I04$')
tCK = A('I05@Çektiler'); tJ2 = min(A('I05@durdu')+.05, DEM[1]-.22); tBU = max(A('I06@Bu'), DEM[1]+.5); tCAB = A('I06@çabuk'); t6S = A('I06$')
tCK3 = min(t6S-.25, DEM[2]-1.1); tJ3 = DEM[2]-.24; tUC = max(A('I07@Üçüncüde'), DEM[2]+.4); tSUS = A('I07@susan'); t7S = A('I07$')
tCK4 = min(t7S+.05, DEM[3]-.7); tJ4 = DEM[3]-.24; tDRT = max(A('I08@Dördüncüde'), DEM[3]+.4); tYUK = A('I08@yüksek'); tSOY = A('I08@söylediler'); t8S = A('I08$'); tSON = T1
tTOZ0, tTOZ1 = tACT+.75, max(tACT+1.75, A('I02@Atın')-.10)                                                # toz perdesi: örter, açılır
VUR = ((tKEN+.02, (406, 214), 38.), (tELL+.04, (496, 212), 44.), (tACT-.10, (452, 206), 58.), (tACT+.05, (376, 184), 92.), (tACT+.20, (308, 146), 122.), (tACT+.34, (330, 236), 150.), (tACT+.50, (446, 262), 112.))
SOK_ = ((tGED+.05, (452, 212)), (tKEN+.10, (416, 206)), (tKEN+.22, (398, 222)), (tKEN+.34, (428, 226)), (tELL+.02, (486, 226)), (tELL+.12, (504, 204)), (tELL+.20, (474, 206)), (tELL+.28, (440, 196)))
tUF = [A('I08@daha')-.02, tYUK+.02, A('I08@sesle')]; tHAL = max(DEM[3]+.62, tDRT-.10); tINE = tSOY-.34; tSN = tINE+.17                          # borazanların anları (ses okuyor; kadrajda değiller)
tKAR = min(t8S+.30, T1-1.7); _q = min(1., (T1-.12-tKAR)/1.98); tKUL = tKAR+.02; tKAP, tSAR, tAYR, tGOZ, tBIZ = [tKAR+v*_q for v in (.24, .36, .50, .70, 1.10)]      # gölge kadrajı kapatır, çocuk belirir; elleri kulağında, söyler; budak deliğinde göz; bize bakar
ES.anlar(globals())
def duz(L, e=.03):
    """seslendirme kayınca sıra bozulmasın: her an bir öncekinden sonra"""
    o = [L[0]]; [o.append((max(q[0], o[-1][0]+e),)+tuple(q[1:])) for q in L[1:]]; return o
# ---------------------------------------------------------------- I01: duvarın içinden
def kam_duv(t):
    y = [(T0-.3, (239, 236, 5.9)), (tSIG, (238, 233, 6.3), io), (tDUS-.30, (239, 232, 6.35), io), (tON+.42, (360, 212, 3.72), lambda u: u*u*(3-2*u)), (tACT, (356, 210, 3.62), io), (tTOZ1, (340, 206, 3.4), io)]
    x, y_, z = yol(t, duz(y)); a, b = el(t, 2.2, 3); return x+a/z, y_+b/z, z
KIS_L = [('l_kisi_02', 0), ('l_kisi_08', 0), ('l_kisi_06', 0), ('l_kisi_07', 0), ('l_kisi_05', 0), ('l_kisi_04', 0), ('l_kisi_03', 0), ('l_kisi_01', 0)]; KIS_A = ['l_kisi_11', 'l_kisi_10', 'l_kisi_14', 'l_kisi_09', 'l_kisi_13', 'l_kisi_12', 'l_kisi_16', 'l_kisi_17', 'l_kisi_22', 'l_kisi_19', 'l_kisi_15', 'l_kisi_23', 'l_kisi_21', 'l_kisi_20', 'l_kisi_18']
def disari(t, kd):
    """kemerden görünen dünya: gerçek levha. At göğsünü kemere dayar, sığmaz, zorlar; duvar inince herkes yerinde"""
    X, Y, z = kd; ex, ey = lambda x: (x-X)*z+960, lambda y: (y-Y)*z+540; ac = float(sg(t, tACT+.10, tACT+.66)); zb = .60*(1-ac)+.47*ac; it = O.zarf(t, tSIG-.02, .05, .10, .35)+.8*O.zarf(t, tSIG+.52, .07, .12, .4)+.35*O.zarf(t, tON, .1, .2, .4)
    w = kf(t, [(T0-.3, .92), (tSIG-.30, 1.10, io), (tSIG, 1.25, lambda u: u*u), (tSIG+.30, 1.18, cik), (tSIG+.52, 1.30, lambda u: u*u), (tSIG+.95, 1.25, cik), (tACT, 1.25)])*z/5.4; w = w if t < tACT+.10 else w+(kf(t, [(tACT, .66), (tACT+.5, .52, io), (tTOZ1, .66, lambda u: u*u)])-w)*ac
    od = kf(t, [(T0-.3, (1782., 2540.)), (tSIG, (1772., 2478.), io), (tACT+.10, (1772., 2474.)), (tACT+.66, (1880., 2960.), io), (tTOZ1, (1860., 2820.), io)]); yur = abs(math.sin((t-T0)*7.4))*4*(t < tSIG); hx, hy = ex(236)*(1-ac)+ex(316)*ac, (ey(248)-yur)*(1-ac)+ey(196)*ac
    ko = (1890., 2560.+450*ac, zb); K = levha('levha_z').ciz(ko, kenar=cv2.BORDER_REPLICATE); sc = w/zb; rt = -.035*it+.02*math.sin((t-tSIG)*2.6)*(t > tSIG); c, n = math.cos(rt)*sc, math.sin(rt)*sc; u, v = od[0]-1800, od[1]-3870; x = ko[0]+(hx-960)/zb-(u*c-v*n); y = ko[1]+(hy-540)/zb-(u*n+v*c)
    bk = O.gec(t, [(T0-.5, (-.1, .3)), (tSIG+.10, (.9, .2)), (tSIG+.42, (-.9, .2)), (tSIG+.80, (.0, -.9)), (tDUS+.35, (.8, .1)), (tKEN, (.9, .3)), (tACT+.5, at_goz.BIZ)], .13, 0, .05); kp = max(O.zarf(t, tSIG-.01, .04, .10, .10), O.zarf(t, tKEN-.02, .04, .05, .1)*.8, O.zarf(t, tELL, .04, .05, .1)*.8)
    if ac > .02:
        for j, (ad_, _) in enumerate(KIS_L): O.kisi(K, ad_, ko, t, egil=.03*math.sin(t*6+j)*ac, bas_rot=.06*math.sin(t*5+j*2), golge=.2)
    yer = at(K, ko, x, y, sc, rot=rt, bakis=tuple(bk), kirp=kp, bas=-.06*it+.02*math.sin((t-T0)*3.1), ac=0., golge=.3, t=t); m = yer((2134., 2874.)); mizrak(K, ko, float(m[0]), float(m[1]), rot=rt, sc=sc)
    if ac > .02:
        for j, ad_ in enumerate(KIS_A): O.kisi(K, ad_, ko, t, egil=.03*math.sin(t*6.6+j*1.3)*ac, bas_rot=.07*math.sin(t*5.4+j*2.1), ziplama=26*ac*abs(math.sin(t*5.2+j*.9)), golge=.2)
    isikla(K, t, .3, -.6, guc=.8, altin=.9, cam=.4); K[0][:] = K[0]*(1.10+.10*ac); return K
CAT = [((268, 224), (277, 217), (283, 222), (296, 209), (301, 214), (319, 200)), ((203, 236), (195, 227), (188, 233), (175, 218), (169, 223), (152, 206)), ((244, 180), (250, 168), (244, 160), (253, 143), (248, 136), (257, 116)), ((268, 258), (280, 263), (285, 257), (301, 270), (315, 268)), ((203, 264), (192, 271), (186, 265), (170, 280)), ((283, 222), (289, 233), (300, 238)), ((188, 233), (183, 246), (172, 250))]
def catlak(K, kd, t):
    """göğsün dayandığı yerlerde taş çatlar"""
    X, Y, z = kd; F = K[0]; a = 1-float(sg(t, tACT, tACT+.2))
    for i, P in enumerate(CAT):
        u = .62*kis((t-tSIG-.01*i)/.12)+.38*kis((t-tSIG-.54)/.14)
        if u <= 0 or a <= 0: continue
        P = np.array(P, float); e = np.vstack([np.linspace(a_, b_, 10) for a_, b_ in zip(P, P[1:])]); n = max(3, int(len(e)*u)); q = (e[:n]-(X, Y))*z*S+(W/2, H/2); cizgi(F, q+(.5*z*S, .6*z*S), 1.0*z*S, (.40, .50, .56), .7*a, uc=(.8, .1)); cizgi(F, q, 1.15*z*S, (.03, .025, .03), a, uc=(1., .05))
def kirinti(K, kd, t):
    """kemerden kopup dümdüz düşen taş kırıntıları"""
    r = np.random.default_rng(5); X, Y, z = kd
    for i in range(26):
        a, b, c, d = r.random(4); t0 = tSIG+(0 if i % 2 else .53)+.10*a; u = t-t0; x, y = [(204, 206), (268, 206), (236, 180)][i % 3]; x += (b-.5)*44; y += 6*c+.5*420*u*u if u > 0 else 0
        if not 0 < u < .9 or y > 322: continue
        koy(K, f'c_tugla_{i % 8}', x, y, kd, sc=.14+.20*d, rot=u*(b-.5)*9, ton=(.95, 1., 1.1))
ADAM = [dict(g='lacivert', b='sI_bas_s3', k='bordo', hx=402, hy=213, s=1, y=330, sc=.50, H=(tKEN+.02, tACT+.05)), dict(g='bordo', b='sI_bas_a2', k='lacivert', hx=500, hy=211, s=-1, y=328, sc=.49, H=(tELL+.04, tACT+.20)), dict(g='zeytin', b='c_cocuk_1_bas', k='kahve', hx=452, hy=208, s=-1, y=340, sc=.52, H=(tGED+.05, tACT-.10))]
def kazmacilar(K, kd, t):
    """üç Truvalı on çentiğin üstüne kazma vurur"""
    gel0, gel1 = tDUS+.25, tGED-.12
    if t < gel0: return
    for i, q in enumerate(ADAM):
        s_, sc = q['s'], q['sc']; vz = max([O.zarf(t, h-.02, .02, .10, .30) for h in q['H']]); ind = 0.
        for h in q['H']: ind = max(ind, gir(kis((t-h+.11)/.11)) if t < h else 1-float(sg(t, h+.10, h+.40)))
        u = kis((t-gel0-.10*i)/(gel1-gel0-.12)); kac = float(sg(t, tACT+.30+.05*i, tACT+.85+.05*i)); L = np.array((88., 60.*s_*-1.))*np.array((1., 1.)); th = math.radians(-150 if s_ < 0 else -30); ust = math.radians(-74 if s_ < 0 else -106); a = ust+(th-ust)*ind
        v = lambda a_: (np.array((88*math.cos(a_)+60*math.sin(a_)*(1 if s_ < 0 else -1), 88*math.sin(a_)-60*math.cos(a_)*(1 if s_ < 0 else -1))))*sc; b1 = np.array((q['hx'], q['hy']))-v(th); X = b1[0]-s_*27; dx = (300*(1-float(cik(u)))+(260 if s_ < 0 else 300)*kac); b0 = np.array((X-s_*15, 158.)); b = b0+(b1-b0)*ind+np.array((dx, 0)); X += dx; hop = 3*abs(math.sin(t*9+i))*(u < 1 or kac > 0); ay = IN.adimlar(-dx if s_ < 0 else -dx, 34, 9, i*.3); d = np.array((math.cos(a), math.sin(a)))*sc; yat = (.30-.62*ind if s_ < 0 else -.30+.62*ind)*(1 if u >= 1 else .4)
        ES.temas(K, kd, [(X+e*sc, q['y'], 20*sc, 5*sc, .7) for e, _ in ay]); e1, e2 = b+d*6, b+d*42; koy(K, 'sI_kazma', b[0], b[1]-hop, kd, sc=sc, rot=a if s_ < 0 else a, ayna=False, sy=1. if s_ < 0 else -1., golge=.2)
        B = IN.insan(K, kd, t, X, q['y'], q['g'], q['b'], q['k'], sc=sc, yat=yat, cok=6+10*ind+hop, ayak=ay, diz=s_, sol=tuple(e1 if s_ > 0 else e2), sag=tuple(e2 if s_ > 0 else e1), dirsek=(1, -1), yon=s_, bakis=(.8*s_, -.2+.6*ind), agiz=.55*vz+.08, kas=1.45, tohum=i, golge=.15); IN.yumruklar(K, kd, [B['sol'], B['sag']], sc)
def duvar_kare(t):
    kd = kam_duv(t); K = disari(t, kd); L = [(tSIG, 13.), (tSIG+.54, 9.), (tGED+.05, 7.)]+[(q[0], 8.+i*2) for i, q in enumerate(VUR)]; s = O.sars(t, L); cen = 0. if t < tON-.05 else 10*float(kis((t-tON+.05)/max(.2, tYIL-tON+.05))); DU.duvar(K, kd, t, VUR, SOK_, isik=1.15, sars=(s[0]/kd[2], s[1]/kd[2]), centik=max(.001, cen)); catlak(K, kd, t); koy(K, 'sI_yer', 0, 0, kd, ton=(.70,)*3); kirinti(K, kd, t); DU.dusen(K, kd, t, VUR, SOK_); kazmacilar(K, kd, t); F, E = K
    for a, g, no in ((tSIG, .60, 2), (tSIG+.54, .50, 3)): O.toz(F, kd, 236, 192, t, a, en=100, yuk=-70, n=18, sure=1.3, guc=g, renk=(.66, .66, .72), tohum=no)
    for i, (t0, (x, y), R) in enumerate(VUR): O.toz(F, kd, x, y+8, t, t0+.02, en=R*1.2, yuk=26, n=12, sure=.9, guc=.38, renk=(.66, .66, .72), tohum=i+3); O.toz(F, kd, x, 322, t, t0+.34, en=R*2.2, yuk=70, n=14, sure=1.4, guc=.42, renk=(.62, .62, .68), tohum=i+13); O.kivilcim(F, kd, x, y, t, t0, n=9, hiz=120, sure=.4, r=1.8, tohum=i, guc=.8) if i < 3 else None
    O.kivilcim(F, kd, 452, 212, t, tGED+.05, n=9, hiz=120, sure=.4, r=1.8, tohum=9, guc=.8); isikla(K, t, -.2, -.3, guc=.75, altin=.9, cam=.25); F = parla(F, .84, 18, .40); return yolbul(F, kam_duv, t, 30, .5)
@functools.lru_cache(1)
def _yumak(): r = np.random.default_rng(23); return [(r.uniform(-.12, 1.12), r.uniform(0, 1), r.uniform(.17, .36), r.uniform(0, .42), r.uniform(-1, 1), i) for i in range(46)]
def toz_perde(F, u, t):
    """u 0..1 örter, 1..2 dağılır: yerden kabaran, üstü ışık alan toz yumakları (minenin bulutları gibi yuvarlak, kıvrım çizgili)"""
    if u <= 0 or u >= 2: return F
    q = 4; h, w = H//q, W//q; Y, X = np.mgrid[0:h, 0:w].astype(f32); A_ = np.zeros((h, w), f32); C = np.zeros((h, w), f32); k = min(u, 1.); g = max(0., u-1.)
    for a, b, r0, ge, dn, i in sorted(_yumak(), key=lambda v: v[1]-v[2]):
        v = kis((k*1.55-ge-.10)/.62); v = 1-(1-v)**2.2; so = kis((g*1.35-(.42-ge)*.35-.10*b)/.62)
        if v <= 0 or so >= 1: continue
        cx = (a+.03*math.sin(t*1.3+i)+dn*.10*g)*w; cy = (1.22-(1.22-(b*1.05-.02))*v-.26*g*g)*h; r = r0*w*(.35+.75*v)*(1+.35*g); dx, dy = (X-cx)/r, (Y-cy)/r; th = np.arctan2(dy, dx); m = np.sqrt(dx*dx+dy*dy)*(1+.07*np.sin(th*5+i+t*.8*dn)+.045*np.sin(th*9-i*2)); al = np.clip((1-m)*3.4, 0, 1); al = al*al*(3-2*al)*(1-so)**1.3
        sh = np.clip(.66-.34*dy-.10*dx-.20*np.clip(m-.55, 0, 1)-.035*np.sin(m*17+th*1.5)*(m > .45), .22, 1.); C = C*(1-al)+sh*al; A_ = A_*(1-al)+al
    A_ = cv2.resize(A_, (W, H), interpolation=cv2.INTER_CUBIC)[..., None]; C = cv2.resize(C, (W, H), interpolation=cv2.INTER_CUBIC)[..., None]; A_ = np.clip(A_, 0, 1); return F*(1-A_)+C*np.array((.74, .72, .76), f32)+(A_-C)*np.array((.13, .075, .12), f32)
# ---------------------------------------------------------------- I02: aynı dünyanın üç yakın kadrajı
tP1, tP2, tP3 = tBOY-.08, tCOC-.10, tTAM-1.05                                 # kesmeler: teker -> boyun -> ip -> geniş kadraj
def bitis(K, t, kam, kamf, lx=-.2, od=0.):
    isikla(K, t, lx, -.5, guc=.9, altin=.9, cam=.5); F = parla(K[0], .86, 16, .30); F = odak(F, 0, 0, .72, 4., od) if od else F; return yolbul(F, kamf, t, 30, .5)
def yakin_kare(t): f, k = (ES.teker_kare, ES.kam_teker) if t < tP1 else (ES.boyun_kare, ES.kam_boyun) if t < tP2 else (ES.ip_kare, ES.kam_ip); kam = k(t); return bitis(f(t, kam), t, kam, k, od=.5)
# ---------------------------------------------------------------- I03-I08: tek sabit kadraj, dört kez
KAM_W = (100., -236., 1.34)
def kam_w(t): s = O.sars(t, [(tJ1, 13.), (tJ2, 10.), (tJ3, 8.), (tJ4, 6.), (tSOY-.04, 6.)]); return KAM_W[0]+s[0]/1.34, KAM_W[1]+s[1]/1.34, KAM_W[2]
YAKIN = ((max(tKES-.12, DEM[0]+1.05), min(tKES+1.35, tCK-.35), (272., -276., 3.45)), (max(tBU+.18, DEM[1]+.92), tCAB-.05, (362., -296., 4.4)), (max(A('I07@Üçüncüde')-.02, DEM[2]+.80), tCK4-.05, (596., -292., 4.1)), (max(tDRT+.02, DEM[3]+.72), tYUK+.17, (452., -264., 3.62)))      # her duruşun yüz planı: donan ve dönen başlar · vazgeçen tek baş · susmayan ağızlar · yumulu gözler
def kam_g(t):
    """sabit geniş kadraj; dört duruşta birer düz kesme yakın plan (aynı dünya, yalnız kamera)"""
    for a, b, (x, y, z) in YAKIN:
        if a <= t < b: u = (t-a)/(b-a); q, w = el(t, 1.6, 9); z = z*(1+.045*u); return x+q/z, y+w/z, z
    return kam_w(t)
def genis_kare(t):
    kam = kam_g(t); yk = kam[2] > 2
    if yk:                                              # levhanın kendi insanları
        import s_I_yakin as YP
        i, (a, b, _) = next((i, q) for i, q in enumerate(YAKIN) if q[0] <= t < q[1]); K = YP.plan(i, t, a, b, kam); ES.demir(K, kam, t); return bitis(K, t, kam, lambda v: kam, lx=.1, od=.35)
    K = levha('sI_esik').ciz(kam); koy(K, 'sJ_kule', 380.1, -597.8, kam, sc=1.12, ton=(.78, .78, .78)); ES.uzak_sove(K, kam); ES.soyleyenler(K, kam, t); koy(K, 'sI_esik2', 0, 0, kam, ton=(1.22, 1.22, 1.18)); bk = O.gec(t, [(T0, (.55, .15)), (DEM[0]+.10, (.2, .3)), (tKES+.9, (.6, 1.)), (tCK, (.6, .1)), (DEM[1]+.1, (.0, .1)), (tBU, (.6, .2)), (tCK4, (.6, .1))], .30, 0, .02); kp = max([O.zarf(t, a, .04, .05, .10) for a in (tJ1, tJ2, tJ3, tJ4, tCK)]); ES.at_grubu(K, kam, t, bakis=bk, kirp=kp); Lh = [p for i in range(5) for p in ES.el_yeri(t, i)[2:]]
    YM = ES.cekenler(K, kam, t); ES.halat(K, kam, t, Lh); IN.yumruklar(K, kam, YM); ES.yavrular(K, kam, t, ES.YAV, Lh)
    if t < tJ1+.06: ES.kucuk_koy(K, kam, t)
    ES.moloz(K, kam); ES.sove(K, kam, t)
    if t >= tJ1+.06: ES.kucuk_koy(K, kam, t)
    F = K[0]
    for a, g in ((tJ1, .6), (tJ2, .5), (tJ3, .42), (tJ4, .36), (tSOY-.04, .4)): O.toz(F, kam, -62, 6, t, a, en=120, yuk=46, n=14, sure=1.2, guc=g, renk=(.60, .66, .70), tohum=int(a) % 60); O.kivilcim(F, kam, -59, -40, t, a, n=12, hiz=170, sure=.45, r=2.2, tohum=int(a) % 50) if a < tSOY-.1 else None
    ES.golge_at(K, kam, t); ES.demir(K, kam, t); return bitis(K, t, kam, kam_w if not yk else (lambda v: kam), od=.45 if yk else 0.)
# ---------------------------------------------------------------- karanlıktan çocuk: vazgeçiş ve arkasındaki göz
SX, SY, SF = 712., 868., 1.9; AYF = SY-124-BUDAK[1]*SF
def hxf(t): return SX-98+(431-BUDAK[0])*SF+(t-tBIZ)*16.                        # kapağın ortası; budak deliği tBIZ anında çocuğun omzunun yanında
def kam_son(t):
    y = [(tKAR-.1, (SX-20, SY-134, 5.7)), (tGOZ, (SX-26, SY-138, 6.1), io), (tSON-.26, (SX-29, SY-140, 6.5), io), (tSON+.10, (150, SY-150, 5.6), lambda u: u**2.2)]; x, y_, z = yol(t, duz(y)); a, b = el(t, 2.0, 11); return x+a/z, y_+b/z, z
def son_kare(t):
    """o da şarkıya kaçar: gözünü sımsıkı yumar, ipe asılıp bağırır; omzunun yanındaki delikten bir göz ona bakar"""
    kam = kam_son(t); K = levha('164v_z').ciz(kam); F, E = K; F *= .55; g = (kam[0]/SF, (kam[1]-AYF)/SF, kam[2]*SF); dx = hxf(t)/SF-431; yer = KO.at(K, g, 330+dx, 1262, rot=.004*math.sin(t*5), t=t, ac=0., bakis=(.6, .1), celenk=0)
    a = float(sg(t, tGOZ-.12, tGOZ+.18)); budak_goz(K, g, yer, bakis=O.gec(t, [(tGOZ-1, (-.5, .3)), (tGOZ+.10, (.80, .10)), (tBIZ, (.95, -.30))], .14, 0, .04), kirp=O.zarf(t, tBIZ+.34, .05, .02, .07), a=min(1., a*1.5), gir=a)
    # halat göğsünün önünden, omuz hizasından geçer, öbür yanında sol alta iner: gergin tek çizgi; iki el göğüs hizasında tutar
    yum = float(sg(t, tKAP-.12, tKAP)); sk = float(sg(t, tKAR, tKAR+.2)); r = math.sin((t-tKAR)*2*math.pi*1.45); as_ = .5+.5*r; L_ = lambda x: SY-119+2.5*as_-.40*(x-(SX-12)); hx1, hx2 = SX+45-6*as_, SX-57-6*as_; h1, h2 = (hx1, L_(hx1)), (hx2, L_(hx2))
    ip_ = lambda: O.ip(K, kam, [(SX+300., L_(SX+300.)), (SX-420., L_(SX-420.))], kalin=5.1, gergin=1., t=t, titre=.5*as_, golge=0., **ES.IPR)
    B = CO.cocuk(K, kam, t, SX+2, SY, .96, egil=-.13-.05*as_, bas_rot=-.13+.05*r, bakis=(.7, -.2), kirp=yum, agiz=min(1., .80+.30*KO.sarki(t, 3, 1., 1.25))*sk+.3*(1-sk), kas=-1., tac=.14, tac_rot=-.05, sag=('tut', h1, -1), sol=('tut', h2, 1), ziplama=1.6*as_, golge=.25); ip_()
    for ad, h, v in (('sol', h2, 1), ('sag', h1, -1)):          # yumruklar halatın önünde: kolun yalnız el parçası yeniden konur
        o_ = B['omuz'][ad]; sc_ = .96*CO.GSC; ac_, bk_ = CO.ters(o_, h, sc_, 1, v); ex, ey = ek_(kam, *B['el'][ad]); R_ = 11.5*sc_*kam[2]*S; m = np.clip((R_-np.hypot(xx-ex, yy-ey))/(1.5*S)+.5, 0, 1).astype(f32); CO.kol_yeniden(K, kam, 'tut', o_, ac_, bk_, sc_, m)
    F = bitis(K, t, kam, kam_son, od=.7); return F*(.06+.94*float(sg(t, tKAR-.02, tKAR+.34)))      # atın gölgesi üstünden çekilir
@functools.lru_cache(1)
def onceki():
    try:
        from film import modul
        return modul('H').kare(T0-.001).astype(f32)/255
    except Exception: return None
def kare(t, don=None):
    tD = tTOZ0+.56; F = duvar_kare(t) if t < tD else yakin_kare(t) if t < tP3 else genis_kare(t) if t < tKAR else son_kare(t)
    if tD-.24 < t < tD+.28: F = toz_perde(F, 1+(t-tD)/.24 if t < tD else 1+(t-tD)/.28, t)
    u = (t-T0)/.80
    if u < 1:
        a = onceki(); F = eri(a if a is not None else np.zeros_like(F)+f32(.03), F, max(0., u), 3) if u > 0 or a is None else a
    return bitir(F, int(t*30), ken=1.)
