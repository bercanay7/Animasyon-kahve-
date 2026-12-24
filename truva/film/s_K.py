"""K: Gece. Truva on yıldır ilk kez korkmadan uyur; ada, gemiler, bir el.
K01 atın başı ay altında, ardında şehrin pencereleri tek tek söner; kamera bacaklarından aşağı iner: ayakta uyuklayan nöbetçinin elinden mızrağı kayar, önde genç adam başını kapağa kaldırır. DONMA 4 ikisini de yarıda yakalar: mızrak havada, baş yolda; o bize bakar, bir kez kırpar. Sonra mızrak yere iner, nöbetçi uyanmaz.
K02 C01'deki boş deniz ve iki tepeli ada, aynı kadraj, gece (s_K_deniz). Işık tek yönde artar: ay vurdukça adanın ardındaki direkler tek tek çizilir; hiç gitmemişler. Baş gemi burnunu adanın arkasından çıkarır, kara yelkeni açılır, üstümüze büyür.
K03 aynı gemi: kıçında başkomutan, sepette ateş, üç işaret; ışık atın böğrüne vurur (kesme ışığın içinde). Bacağın dibi artık boş; bir elin gölgesi kapağa tırmanır.
K04 kamera kapağa dalar: beyaz tahta, iki altın menteşe, altın sürgü; bir el girer, çeker; kapak üç parmak açılır, içeride bir göz.
K05 yen geri kayar, ip izi çıkar. K06 kamera kolu tırmanır: o yüz; ağzı ilk kez anlatıcıyla birlikte oynar."""
from s_K_gece import *
from s_K_gece import _r
from zaman import A, Z, DURMA
from scipy.interpolate import PchipInterpolator
from at_kapak import _warp
import s_K_deniz as DN, s_K_gemi as GM
T0 = Z['SAHNE']['K'] if 'SAHNE' in Z else A('K01')-.9; T1 = Z['SAHNE']['L'] if 'SAHNE' in Z else A('L01')-.6
tDON = next((d for d, s in DURMA if A('K01') < d < A('K02')), A('K01$')+.25)
tAY = A('K02'); tDEN = A('K02@deniz'); tGEM = A('K02@Gemiler'); tASL = A('K02@Aslında'); tHIC = A('K02@hiç'); tYIL = A('K02@yılanların'); tARK = A('K02@arkasında'); tBEK = A('K02@geceyi'); t3 = A('K03'); tATE = A('K03@ateşle'); tISA = A('K03@işaret'); tVER = A('K03@verdiler'); t4 = A('K04'); tUZ = A('K04@uzandı'); tKAR = A('K04@karnındaki'); tSUR = A('K04@sürgüyü')+.05; tDAY = A('K04$')+.02; tARA = A('K04$')+.36; t5 = A('K05'); tYAR = A('K05@yarası'); tIP = A('K05@ip'); t6 = A('K06'); tBEN = A('K06@benimdi'); tSON = A('K06$')
def trap(u, a=.24):
    """yumuşak kalkış, sabit hız, yumuşak duruş: aynı sürede io'dan daha düşük tepe hızı (kayan görüntü bulanmasın)"""
    u = kis(u); v = 1/(1-a); return v*u*u/(2*a) if u < a else 1-v*(1-u)**2/(2*a) if u > 1-a else v*(u-a/2)
def akis(L):
    """[(t, değerler)] arasından duraksamadan geçen, taşmayan eğri"""
    T = [q[0] for q in L]; F = PchipInterpolator(T, np.array([q[1] for q in L], np.float64)); return lambda t: F(kis(t, T[0], T[-1]))
# ---------- K01: atın başı, sönen pencereler, nöbetçi, donma (166r)
BEKX, BEKY = 424., 1262.; tIN = A('K01@gece$')-.20; tDIP = A('K01@ilk')+.06                                  # kameranın inişi
tMIZRAK_KAYAR = A('K01@ilk')+.12                      # mızrak elinden kaymaya başlar (ses: hafif sürtünme)
tMIZRAK = tDON+.285                                    # yere iner (ses: çayıra boğuk düşüş, bir küçük sekme)
tBASI = tDON-.24                                       # genç adam başını kapağa kaldırır; donma yarısında yakalar
KGOZ, KDIP = (492., 712., 2.20), (524., 1077., 2.50)
def kam_sehir(t):
    y = [(T0, KGOZ), (tIN, (496, 716, 2.29), io), (tDIP, KDIP, trap), (tDON, (525, 1077, 2.52), io), (tAY, (526, 1076, 2.56), io)]; x, y_, z = yol(t, y); a, b = el(t, 1.6, 2); return ay.sigdir((x+a/z, y_+b/z, z))
def miz_aci(t):
    """devrilen çubuk: önce kıl payı, sonra gitgide hızlı; tMIZRAK'ta yere vurur, bir kez seker"""
    if t < tMIZRAK: u = kis((t-tMIZRAK_KAYAR)/(tMIZRAK-tMIZRAK_KAYAR)); return -.075+.006*math.sin(t*2.1)*(1-u)+.10*trap((t-tMIZRAK_KAYAR+.22)/.42)+(MIZ_YER-.025)*(math.cosh(3.6*u)-1)/(math.cosh(3.6)-1)
    v = t-tMIZRAK; return MIZ_YER-.085*abs(math.sin(math.pi*v/.17))*math.exp(-v*9.)
GX, GY, GEN = 1452., 512., 232.                       # genç adamın yüzü: ekran yeri ve yüz genişliği (1080p px)
def genc_yeri(t):
    k, d = kam_sehir(t), kam_sehir(tDON); return GX-(k[0]-d[0])*k[2]*1.5, GY-(k[1]-d[1])*k[2]*1.75, GEN*(k[2]/d[2])**1.3
def genc_bas(t): return .85-1.75*trap((t-tBASI)/.52, .3)+.25*O.zarf(t, tMIZRAK+.10, .14, .22, .24)      # 1: çenesi göğsünde, -1: gözü kapakta
def pencere_ac(t): return yanma(t, T0+.34, tIN+.30, .13, 1.25)
def sehir(t, don):
    k = kam_sehir(t); X, Y, z = k; y = pencere_ac(t); K = zemin(k, y, 1.9); F, E = K; ac = float(sg(t, T0-.02, T0+.34)); dip = float(sg(Y, 860, 1040))
    F[:] = gece(F, .55)*.98+F*.30; L = F @ np.array([.20, .55, .25], f32); F += np.clip(.20-L, 0, None)[..., None]*np.array((.17, .10, .055), f32)*1.3                       # ay ışığı: gölgeler lacivert açılır
    wx, wy = (xx/S-960)/z+X, (yy/S-540)/z+Y; F *= (1-.30*sg(wy, 720, 560))[..., None]; F += (np.exp(-((wx-470)/250.)**2-((wy-1262)/52.)**2)*.30)[..., None]*np.array((.36, .30, .20), f32)                                      # uzak evler geri çekilir; atın dibinde ay ışığı gölü
    F += (dip*np.clip(.34-F.max(2), 0, None)*(.30+.55*np.exp(-((wx-470)/330.)**2-((wy-1180)/170.)**2)))[..., None]*np.array((.62, .52, .34), f32)      # aşağı inince ay çayıra vurur: donan kare aydınlık kalsın
    koy(K, 'sK_at', kam=k, golge=.30, gx=7, gy=4, gb=12, ton=(1.0+.10*dip, .95+.10*dip, .92+.10*dip)); F *= (1-.40*sg(wx, 545, 668)*np.exp(-((wy-900)/330.)**4)-.16*sg(wy, 640, 1010)*np.exp(-((wx-520)/170.)**4))[..., None]       # ay soldan: sağrı ve karın altı gölgede
    if Y+540/z > 1010:
        uy = float(sg(t, A('K01@yıldır')+.05, A('K01@kez')+.10)); n = math.sin(t*2.0); sar = O.zarf(t, tMIZRAK+.02, .06, .04, .5); bekci(K, k, t, BEKX, BEKY, egil=.055+.050*uy+.010*sar, bas=.02+.20*uy+.014*n*uy-.10*sar, kirp=float(sg(t, A('K01@yıldır')-.1, A('K01@yıldır')+.15)), miz=miz_aci(t), ton=(1.10, 1.02, 1.0), golge=.5)
        if t > tMIZRAK: O.toz(F, k, BEKX-150, BEKY+10, t, tMIZRAK, en=170, yuk=16, n=12, sure=.7, guc=.20, renk=(.40, .42, .36), tohum=4)
    isik(F, k, [], .60+.52*ac+.12*dip, taban=np.array((1.08, .97, .88), f32)); hale(F, k, y, 1.5, 8.)
    gx, gy, gen = genc_yeri(t)
    if gy-gen*1.6 < 1080:
        bs = genc_bas(t); bk = O.gec(t, [(T0, (-.95, .55)), (tBASI+.02, (-.75, -.75)), (tMIZRAK+.10, (-1., .8)), (tMIZRAK+.52, (-.7, -.85))], .14, 0, .04)
        if don is not None: bk = (0., 0.)
        kp = max(0., 1-abs(don-.55)/.09) if don is not None else O.zarf(t, tMIZRAK+.50, .05, .02, .08)
        dx, dy = (xx/S-gx-90)/520., (yy/S-gy-250)/560.; F *= (1-.50*np.exp(-(dx*dx+dy*dy)*1.6))[..., None]                                                             # ardındaki duvar geri çekilir, yüz öne çıkar
        portre.sinon(K, gx, gy, BOYB*gen/78., bakis=bk, kirp=kp, bas=bs, nefes=.5*math.sin(t*1.7), ton=(1.17, 1.08, 1.01), golge=.45, gx=10, gy=6, gb=16); dy = np.clip((yy/S-gy-150)/430., 0, 1); F *= (1-.55*dy*sg(xx/S, gx-330, gx-150))[..., None]      # ay yüze vurur, omuz karanlıkta kalır
    if t < T0+.34: F *= ac*.94+.06
    return K, k
_g = genc_yeri(tDON); _q = dict(x=_g[0], y=_g[1], boy=BOYB*_g[2]/78., bas=genc_bas(tDON), nefes=.5*math.sin(tDON*1.7)); _y = portre.yeri('sinon', 'orta', **_q); DON_YUZ = (round(_y[0], 1), round(_y[1], 1), round(_g[2], 1)); DON_GOZ = tuple(round(v, 1) for v in portre.yeri('sinon', 'goz', **_q)[:2])      # donan karede yüz ortası + eni, gözü (1080p px)
# ---------- K02 ve K03'ün başı: ada, direkler, kara gemi (s_K_deniz dünyası). Kesme yok: ay, boş deniz, ada, gemi, kıçtaki ateş tek kamerada
tKES = tAY-.30                                         # sehirden denize kesme; boş denizin kadrajına varış (C01'deki DENIZ_KAM)
DX, DY, DZ = DN.DKAM_
_kd = akis([(tKES-.1, (512, 88, math.log(4.30))), (tAY-.10, (512, 89, math.log(4.30))), (tDEN+.44, (DX, DY, math.log(DZ))), (tGEM-.26, (DX, DY-.4, math.log(DZ*1.004))), (tGEM+1.16, (541, 127, math.log(4.40))), (tYIL+.10, (530, 117, math.log(4.80))), (tARK-.30, (512, 118, math.log(4.78))), (tBEK+.30, (440, 131, math.log(4.45))), (t3+.05, (366, 134, math.log(4.30))), (tATE-.10, (330, 131, math.log(4.32))), (t4, (318, 128, math.log(4.55)))])
def kam_deniz(t): x, y, z = _kd(t); z = math.exp(z); a, b = el(t, 1.6, 8); g = 1-.8*float(sg(t, tDEN+.1, tDEN+.4)*(1-sg(t, tGEM-.3, tGEM))); return x+a*g/z, y+b*g/z, z
# adanın ardındakiler: (su çizgisinin ortası x, ölçek, faz, ay ışığının vurduğu an, kayma hızı). İlkinin direği C01'deki ipucu direktir.
# Yelkenler yarı açık ve dolgun, serenler 9-15 derece eğik, boylar farklı, gemiler birbirinin önüne biner: çıplak direk + yatay seren telefonda haç okunuyordu.
FILO = [(616., .365, 4., A('K02@geri')+.02, -7., (.62, .52), (.115, .06)), (662., .235, 5.5, tASL+.02, -6., (.52, .60), (.07, .12)), (DN.DIREK[0]-25*.295, .295, 2., tGEM+.02, -14., (.55, .62), (.075, .10))]      # (su çizgisinin ortası x, ölçek, faz, belirdiği an, kayma hızı, yelken açıklığı, ek seren eğimi); arkadan öne
BAS = (505., .328, 0., A('K02@geliyordu')+.04)          # baş gemi: ayın önündeki direk
tDIREK = sorted([q[3] for q in FILO]+[BAS[3]])          # direklerin belirdiği anlar (ses)
def ada_boy(t): return 1+.14*io((t-(tGEM-.26))/(tASL+.6-(tGEM-.26)))      # C01'deki boydan başlar, yaklaşırken büyür
_bg = akis([(BAS[3]+.12, (BAS[0], math.log(BAS[1]), 152.6)), (tASL-.10, (470., math.log(.331), 152.6)), (tYIL-.7, (447., math.log(.334), 152.6)), (tARK-.35, (417., math.log(.340), 152.6)), (tBEK-.05, (382., math.log(.368), 154.)), (tBEK+.62, (331., math.log(.47), 172.)), (t3+.02, (268., math.log(.66), 210.)), (tATE-.10, (170., math.log(1.24), 326.)), (tVER, (146., math.log(1.42), 352.)), (t4, (130., math.log(1.56), 372.))])
def bas_gemi(t): x, sc, y = _bg(t); return float(x), float(y), math.exp(sc)
def parilti(t):
    """üç işaret: yanar, yükselir, iner"""
    v = 0.
    for t0, g, kl, sn in ((tATE, 1., .12, .34), (tISA+.02, 1.1, .12, .30), (tVER+.02, 1.25, .62, .50)): v = max(v, g*O.zarf(t, t0, .10, kl, sn))
    return max(v, .42*float(sg(t, tATE, tATE+.1)))*(1+.12*gur(t, 3, 7.))
def yuksel(t): return sum(g*O.zarf(t, a-.04, .12, k_, .20) for a, g, k_ in ((tATE, 9., .10), (tISA+.02, 11., .10), (tVER+.02, 14., .55)))
def belir(K, u, y0, y1, ciz):
    """ay ışığı yukarıdan aşağı iner: çizilen şey direk ucundan başlayarak belirir. y0..y1 ekran (gerçek px)"""
    if u >= 1: ciz(); return
    if u <= 0: return
    F0, E0 = K[0].copy(), K[1].copy(); ciz(); w = (y1-y0)*.45; m = np.clip((y0+(y1-y0+w)*u-yy)/w, 0, 1); m = (m*m*(3-2*m))[..., None]
    for q, o in ((K[0], F0), (K[1], E0)): q *= m; o *= 1-m; q += o
def deniz(t):
    k = kam_deniz(t); X, Y, z = k; g = 1.; hiz = abs(kam_deniz(t+1/60)[1]-kam_deniz(t-1/60)[1])*z      # kamera inip çıkarken sık su çizgileri incelir: titremez
    K = DN.zemin(k, t, g, sis=1+.35*float(sg(t, tGEM-.1, tASL)), cizik=1-.72*float(sg(hiz, 2.5, 8.))); F, E = K; DN.ayli(K, k, t, g); bx, by, bs = bas_gemi(t); one = t > tBEK+.12; p = parilti(t) if t > tATE else 0.
    if t < tGEM+.5: DN.ipucu(K, k, t, 1-float(sg(t, tGEM+.15, tGEM+.45)))
    def geri(x, sc, fz, t0, yel, eg, y=152.6):
        u = kis((t-t0)/.42); par = 1+1.1*math.exp(-max(0, t-t0)/.30); q = z*S
        if u > 0: belir(K, u, (152.-336*sc-Y)*q+H/2, (124.-Y)*q+H/2, lambda: GM.gemi(K, k, x, y, sc, t, yel=yel, faz=fz, ay=par, eg=eg, kalk=9., onden=float(sg(x, 500, 530))))
    for i, (x, sc, fz, t0, hz, y0_, eg) in enumerate(FILO):
        v = max(0., t-(tASL+.15+.25*(i if i < 2 else 0))); x += hz*(v-.6*(1-math.exp(-v/.6))); ac_ = [O.vur(t, tBEK+.55+.35*i+.12*j, .55, 0, .06) for j in (0, 1)]; geri(x, sc, fz, t0, tuple(a+(1-a)*b for a, b in zip(y0_, ac_)), tuple(e*(1-.6*kis(b)) for e, b in zip(eg, ac_)))
    ac_ = [O.vur(t, tARK-.10+.16*j, .55, 0, .07) for j in (0, 1)]; yel = tuple(a+(1-a)*b for a, b in zip((.52, .60), ac_))
    if not one: geri(bx, bs, 0., BAS[3], yel, tuple(e*(1-kis(b)) for e, b in zip((.12, .085), ac_)), y=by)
    DN.ada(K, k, g, ada_boy(t)); DN.yolu(K, k, t, g)
    if p > 0:                                          # ateşin sudaki kızıl yolu, kıçın altından bize doğru
        Yr = GM.Yer(k, bx, by, bs); fx = float(Yr.dunya((12., 165.))[0]); ay.yol(K, k, t*1.7, x=fx+16., y=((DN.UF+5, 290, 7, 26),), n=(46,), deniz=False, a=min(1.5, 1.3*p), renk=(.10, .38, .98), tohum=21)
    if one:
        ge = float(sg(t, tBEK+.12, tBEK+.72)); DN.koyu_yansi(K, k, bx, by, bs, .62*ge, t); ty = float(sg(bs*z, 1.42, 1.95))*ge      # adanın önüne geçerken tayfa ve su aksi tek karede belirmez
        GM.gemi(K, k, bx, by, bs, t, yel=yel, p=p, kalk=9.*(1-float(sg(t, tBEK+.12, tBEK+.9))), tayfali=ty, yuk=yuksel(t), koyu=.80-.22*float(sg(bs, .5, 1.1))); DN.kopuk(K, k, bx, by, bs, t, float(sg(t, tBEK+.12, tBEK+.50)))
        if p > 0:
            Yr = GM.Yer(k, bx, by, bs, 0.); fx, fy = Yr.dunya((12., 163.-yuksel(t))); isik(F, k, [(fx, fy-6, 34*bs, 1.5*p), (fx-26*bs, fy+60*bs, 74*bs, .85*p)], 1.-.14*min(1, p), taban=np.ones(3, f32)); alevli(K, k, fx, fy, t, 34*bs*(.55+.62*p), 1., -.25, .95*p)
    return K, k
# ---------- K03'ün sonu: atın böğrü (166r)
tBOGUR = tVER+.32                                      # üçüncü ışık patlarken kesme: aynı kızıl ışık atın böğründe
def kam_bogur(t):
    x, y_, z = yol(t, [(tBOGUR-.05, (545, 1000, 2.62)), (t4-.22, (560, 944, 3.18), io), (t4+.12, (560., 908., 11.5), gir)]); a, b = el(t, 1.8, 14); return ay.sigdir((x+a/z, y_+b/z, z))
def tirnak(K, k):
    """Kassandra'nın tırnak izi (s_J J03): kapağın yanından sağrıya giden dört çizgi; işaretin ışığı tam üstüne düşer"""
    X, Y, z = k; n = np.linspace(0, 1, 46)
    for i, (x0, x1, y) in enumerate(((590, 648, 862), (592, 656, 871.5), (591, 653, 881), (594, 639, 890))):
        P = np.stack([x0+(x1-x0)*n, y-5*n+1.1*np.sin(n*9+i*1.7)+.5*np.sin(n*23+i)], 1); q = (P-(X, Y))*z*S+(W/2, H/2); w = (1.75+.35*np.sin(n*15+i*2))*z*S
        cizgi(K[0], q+(.6*z*S, .8*z*S), w*.8, (1., .97, .95), .55, uc=(.2, .6)); cizgi(K[0], q, w, (.085, .06, .075), 1., uc=(.25, .85))
def bogur(t):
    k = kam_bogur(t); X, Y, z = k; K = zemin(k); F, E = K; F[:] = gece(F, .55)*.98+F*.30; koy(K, 'sK_at', kam=k, golge=.30, gx=7, gy=4, gb=12, ton=(1.0, .95, .92)); tirnak(K, k); p = max(.62, parilti(t)*(1-float(sg(t, tVER+.7, t4+.1)))+.62*float(sg(t, tVER+.7, t4+.1)))
    bekci(K, k, t, BEKX, BEKY, egil=.105, bas=.22+.014*math.sin(t*2.0), kirp=1.)
    golge_el(K, k, t); isik(F, k, [(690, 930, 210, .95*p), (600, 905, 90, .30*p)], .50); return K, k
def golge_el(K, k, t):
    """kızıl ışığın böğre düşürdüğü gölge: bir el kapağa doğru tırmanır"""
    u = trap((t-tBOGUR-.22)/(t4-.10-tBOGUR-.22), .3)
    if u <= 0: return
    F0 = K[0].copy(); m = at_maskesi(k); K2 = kara(); sc, r = .46, -.98+.06*math.sin(t*2.3); ux, uy = 700-128*u, 1000-66*u; p = parca('l_el_goge'); c, n = math.cos(r), math.sin(r); koy(K2, p, ux, uy, k, sc, rot=r, dolu=((1., 1., 1.), 1.), bul=2.4*z_(k)); X, Y, z = k      # (ux,uy): bileğin yeri
    d = np.array((-n, c)); e = np.array((c, n)); o = np.array((ux, uy)); L = lambda a, w: o+d*a+e*w; Q = np.array([L(-6, -15), L(-6, 15), L(150, 26), L(150, -26)]); mm = np.zeros((H, W), np.uint8); cv2.fillPoly(mm, [np.round(((Q-(X, Y))*z*S+(W/2, H/2))*8).astype(np.int32)], 255, cv2.LINE_AA, 3); mm = cv2.GaussianBlur(mm.astype(f32)/255, (0, 0), 2.6*z_(k)*S)
    s = np.clip(np.maximum(K2[0][..., 0], mm), 0, 1)*m*.80*float(sg(u, 0, .12)); K[0][:] = F0*(1-s[..., None])+F0*np.array((.24, .13, .11), f32)*s[..., None]
def z_(k): return max(.6, k[2]/3.2)
def at_maskesi(k): Q = kara(); koy(Q, 'sK_at', kam=k, dolu=((1., 1., 1.), 1.)); return Q[0][..., 0]
# ---------- K04-K06: sürgü, bilek, yüz (portre.uzanan dünyası; kapak s_K_kapak'tan)
tDAL = t4+.10                                          # böğürden kapağa dalış burada el değiştirir
KX0, KX1, KY0, KY1 = -186., 216., -128., 162.          # kapağın köşeleri; menteşe ekseni sağda
tTIR = A('K05$')-.18                                   # kamera kolu tırmanmaya başlar: önce açılır, sonra kayar (yüz sözle birlikte kadraja girer)
_tir = akis([(tTIR, (150, 28, math.log(10.5))), (tTIR+.52, (172, 27, math.log(7.7))), (tTIR+.98, (229, 17, math.log(5.75))), (tTIR+1.44, (303, -17, math.log(4.75))), (tTIR+1.92, (349, -41, math.log(4.33)))])
def lkam(x, y, boy):
    """sinon(K,x,y,boy) ile aynı görüntüyü uzanan dünyasında veren kamera (acik=1)"""
    q = boy/BOYB; kx = .35*74; return (portre.YUZ_YERI[0]+kx-(x-960)/q, portre.YUZ_YERI[1]-(y-540)/q, q)
def kam_el(t):
    s = lkam(960, 600, 980); y = [(tDAL-.02, (14, 14, 1.72)), (tDAL+.36, (-8, 14, 3.42), cik), (tSUR-.1, (-1, 11, 3.72), io), (tDAY+.05, (2, 9, 3.8), io), (t5-.12, (-14, 8, 3.72), io), (t5+.26, (146, 28, 9.6), git), (tTIR, (150, 28, 10.5), io), (tTIR+1.92, (349, -41, 4.33)), (tSON+.35, (s[0]+2, s[1]+3, s[2]*1.02), io), (T1, s, io)]
    x, y_, z = yol(t, y)
    if tTIR < t < tTIR+1.92: x, y_, z = _tir(t); z = math.exp(z)
    a, b = el(t, 1.7*(1-float(sg(t, T1-.5, T1-.02))), 17); q = O.sars(t, [(tDAY, 8.)]); return x+(a+q[0])/z, y_+(b+q[1])/z, z
def surgu_ac(t):
    """önce bir yoklama (sıkışır), sonra çekiş; tDAY'da dayanır"""
    u = kis((t-tSUR)/(tDAY-tSUR)); y = .055*O.vur(t, tKAR+.02, .10, 0, .25)*(1-u); return float(y+(1-y)*u**1.35*(1+.05*math.sin(u*40)*(1-u)))
def kapi_ac(t): return .86*float(sg(t, tARA, tARA+.62))+.14*float(sg(t, tARA+.55, tARA+1.7))          # kapak: önce üç parmak, sonra ağır ağır biraz daha
ACI = math.radians(26.)
def kanat(x, y, ka):
    """kapağın (x,y) noktası, kapak ka kadar açıkken nerede görünür: menteşe ekseni sağda, sol kenar bize doğru gelir"""
    a = math.acos(1-(1-math.cos(ACI))*ka); w = KX1-x; b = 1+.10*ka*w/(KX1-KX0); return KX1-w*math.cos(a), 17+(y-17)*b
def kapi_ciz(K, k, d, ka, t):
    X, Y, z = k; q = z*S; F, E = K; T = lambda P: (np.asarray(P, np.float64)-(X, Y))*q+(W/2, H/2)
    if ka < .002:
        koy(K, 'sK_kapi', kam=k); koy(K, 'sK_surgu', d, 0, k, golge=.45, gx=5, gy=8, gb=6); koy(K, 'sK_kopru', 0, 0, k, golge=.4, gx=4, gy=7, gb=5); return
    P = T([(KX0, KY0), (KX1, KY0), (KX1, KY1), (KX0, KY1)]); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(P*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(f32)[..., None]/255; F *= 1-m*.988; E[..., 0] *= 1-m[..., 0]                    # açıklık: içerisi simsiyah
    icgoz(K, k, t, ka); G = [kanat(*c, ka) for c in ((KX0, KY0), (KX1, KY0), (KX1, KY1), (KX0, KY1))]; Q = T(G); kal = 21.*math.sin(math.acos(1-(1-math.cos(ACI))*ka))*q
    g = np.zeros((H//2, W//2), np.uint8); cv2.fillPoly(g, [np.round((Q+np.array([(-14, 10), (0, 6), (0, 16), (-14, 20)])*ka*q)*4).astype(np.int32)], 255, cv2.LINE_AA, 3); g = cv2.resize(cv2.GaussianBlur(g.astype(f32)/255, (0, 0), max(1., 5*q/2)), (W, H))[..., None]; F *= 1-.40*g*(1-m)                                                    # kapağın karna düşen gölgesi
    L = np.array([Q[0], Q[3], Q[3]-(kal, -kal*.10), Q[0]-(kal, kal*.10)]); mm = np.zeros((H, W), np.uint8); cv2.fillPoly(mm, [np.round(L*16).astype(np.int32)], 255, cv2.LINE_AA, 4); w = mm.astype(f32)[..., None]/255; F *= 1-w; F += w*np.array((.085, .20, .34), f32); E[..., 0] *= 1-w[..., 0]; cizgi(F, L[2:4], max(.8, 1.8*q), (.05, .04, .045)); [cizgi(F, np.array([L[0]*(1-v)+L[3]*v, L[1]*(1-v)+L[2]*v]), max(.5, .7*q), (.04, .09, .16), .7) for v in (.38, .70)]      # tahtanın kalınlığı
    M = lambda dx: cv2.getPerspectiveTransform(np.array([(KX0-dx, KY0), (KX1-dx, KY0), (KX1-dx, KY1), (KX0-dx, KY1)], f32), Q.astype(f32)); _warp(K, 'sK_kapi', M(0.)); _warp(K, 'sK_surgu', M(d)); _warp(K, 'sK_kopru', M(0.))
ARA = KX0
def icgoz(K, k, t, ac):
    """aralıkta bir göz: önce karanlık, sonra parlayan ak; dışarıyı yoklar, sonra ele bakar"""
    from ic import boya_goz
    a = float(sg(t, tARA+.22, tARA+.42)); X, Y, z = k
    if a <= 0 or t > t5+.5: return
    F, E = K; en = 40*z*S; x, y = (ARA+15.5-X)*z*S+W/2, (-34-Y)*z*S+H/2; r = int(en)+3; X0, Y0 = int(x)-r, int(y)-r; a0, b0, a1, b1 = max(0, X0), max(0, Y0), min(W, X0+2*r), min(H, Y0+2*r)
    if a1-a0 < 3 or b1-b0 < 3: return
    b = O.gec(t, [(tARA, (.75, .1)), (tARA+.50, (.55, .75))], .12, 0, .04); q = np.zeros((2*r, 2*r, 4), f32); boya_goz(q, x-X0, y-Y0, en, .05, b[0], b[1], O.zarf(t, tARA+.72, .05, .02, .07), 1., -.2, 1); q = q[b0-Y0:b1-Y0, a0-X0:a1-X0]; w = np.clip(((ARA+44.*ac-X)*z*S+W/2-xx[b0:b1, a0:a1])*.5, 0, 1)*np.clip((xx[b0:b1, a0:a1]-((ARA-X)*z*S+W/2))*.5, 0, 1); w = w[..., None]*a; f = F[b0:b1, a0:a1]; f *= 1-q[..., 3:]*w; f += q[..., :3]*w*np.array((1.25, 1.10, 1.02), f32)
def eldeki(t):
    k = kam_el(t); X, Y, z = k; K = kara(); F, E = K; ze = np.array((.10, .045, .03), f32)*(1-.45*np.clip(uu**2*.5+vv**2*.6, 0, 1))[..., None]; F[:] = ze; ac = surgu_ac(t); ka = kapi_ac(t); u = float(sg(t, tUZ-.52, tUZ+.10)); v = 1-cik(u); d = 74*ac; vr = float(sg(t, tSON+.10, tSON+.34))
    kd = kanat(d, 0., ka)[0]-d                         # kapakla birlikte giden el
    if vr < 1:
        wx, wy = (xx-W/2)/(z*S)+X, (yy-H/2)/(z*S)+Y; koy(K, 'sK_karin', 0, 0, k); koy(K, 'sK_yuva', 0, 0, k, golge=.4, gx=4, gy=7, gb=5); F *= .80; kapi_ciz(K, k, d, ka, t)
        yak = float(sg(t, t5-.1, t5+.35)); F *= ((.36+.24*np.exp(-((wx+20)/210.)**2-((wy-10)/130.)**2))*(1-.42*yak)*(1-.97*sg(wx, 196, 318)))[..., None]; g_ = np.clip(E[..., 0], 0, 1)[..., None]; F += g_*np.array((.03, .16, .27), f32)*(1-.5*yak)*(1-sg(wx, 196, 318))[..., None]; E[..., 0] *= 1-.94*sg(wx, 205, 330)      # ay elin çevresine düşer; tahta gölgede, altın parlar
        if vr > 0: F *= 1-vr; F += ze*vr; E[..., 0] *= 1-vr
    if t < tUZ+.4: s_ = float(sg(t, tUZ-.90, tUZ-.02)); w_ = 1-cik(s_); koy(K, 'l_el_surgu', d+w_*330+26, w_*100+30, k, rot=.10*w_, dolu=((.02, .012, .012), 1.), a=.55*(1-.8*u), bul=13)
    if u > 0 and t < tSON+1.12:
        ind = io((t-tSON-.16)/.95)      # kapağı bırakır, kolunu indirir
        hx, hy, hr = d+v*330+kd-20*ind, v*100+.6*math.sin(t*3)*(1-ind)+150*ind, .10*v-.10*ind; koy(K, 'l_el_surgu', hx, hy, k, rot=hr, golge=.62, gx=9, gy=16, gb=12); yn = 1-O.vur(t, tIP-.02, .30, .06, .06)
        if yn > .004: pq = parca('sK_yen'); c, s = math.cos(hr), math.sin(hr); mx, my = pq.mil[0]-54*yn, pq.mil[1]-14*yn; koy(K, pq, hx+mx*c-my*s, hy+mx*s+my*c, k, rot=hr-.015*yn, golge=.30*min(1, yn*4), gx=-5, gy=3, gb=6)
    if t > t5+.4:
        b = O.gec(t, [(t5, (-1., .25)), (tBEN-.04, (0., 0.))], .16, 0, .05); kx = .35*d+kd*(1-float(sg(t, tSON, T1-.3))); portre.sinon(K, bakis=b, agiz=portre.soz_agzi(t, 'K06')*.8, kirp=O.zarf(t, tSON+.80, .06, .02, .10), nefes=.5, kam=(k[0]+ORT[0]-portre.YUZ_YERI[0]-kx, k[1]+ORT[1]-portre.YUZ_YERI[1], k[2]), golge=.35, gx=6, gy=10, gb=10)
    F *= np.array((1.10, .94, .85), f32)*1.02*(1-vr)+vr*np.ones(3, f32)
    return K, k
def kare(t, don=None):
    if t < tKES: K, k = sehir(t, don); km = kam_sehir
    elif t < tBOGUR: K, k = deniz(t); km = kam_deniz
    elif t < tDAL: K, k = bogur(t); km = kam_bogur
    else: K, k = eldeki(t); km = kam_el; isikla(K, t, kf(t, [(t4, .5), (t5, -.3), (t6, .4), (T1, 0.)]), -.5, guc=.9, altin=.9, cam=.4)
    F, E = K
    if tKES <= t < tBOGUR:                             # kamera inip çıkarken suyun sık çizgileri titremesin: yalnız su, dikey hız kadar erir
        a, b = kam_deniz(t-1/60), kam_deniz(t+1/60); n = int(abs(b[1]-a[1])*b[2]*S*.75) | 1; y0 = int((540+(DN.UF+9-k[1])*k[2])*S)
        if n > 2 and 0 < y0 < H-4: F[y0:] = cv2.blur(F[y0:], (1, n))
    F = parla(F, .84, 16, .34)
    if don is None: F = yolbul(F, km, t, 30, .22 if tTIR < t < tTIR+1.92 else .30 if t < tKES else .5)
    return bitir(F, int(t*30))
