"""N: Sonu. Müziksiz, yakınlaşmadan; en sonunda kapak bizim üstümüze kapanır.
N01 aralık kapak; karanlıktan parmaklar çıkar, kenarı tutar. N02 kapak kalkar; içerisi, "bizimkiler"; aralıktan aşağı; at karnından sırayla inerler; kapı içeriden açılır, ışık bekleyen ordunun yüzüne vurur; bekçi uyanır; K01'de sönen pencereler aynı sırayla bu kez alevle yanar.
N03 aynı kadraj, aynı ip: önce onun çözülen elleri, sonra Kassandra'nın bağlanan elleri. N04 kral, adının altında; ışığı kesilir, adı kalır; sabah, kumsal, uzakta gövde; harfler tek tek kuma düşer.
N05 karanlıkta boş şerit bize döner, ip gıcırdar. N06 şerit atın kapağının aralığıymış: biz içerideyiz; kapanır, sürgü. Bitiş: ay altında at."""
from s_K_gece import *
from s_K_gece import _r
from zaman import A, Z
import at_goz, sb_oynat as SB
from at import at, mizrak
try: import ic2 as IC
except ImportError: import ic as IC
T0 = Z['SAHNE']['N']; DUR = Z['DUR']; tBIT = DUR-12.
tACI = A('N02@açıldı')-.10; tBIZ = A('N02@bizimkiler'); tIN = A('N02@indi'); tKAP = A('N02@kapılarını'); tACT = A('N02@açtılar'); tTRU = A("N02@Truva'yı"); tUYK = A('N02@uykusunda'); tBAS = A('N02@bastılar'); tSEH = A('N02@Şehir'); tYAN = A('N02@yandı')
t3 = A('N03'); tCOZ = A('N03@çözmüştü'); tKAS = A('N03@Kassandranın'); tBAG = A('N03@bağladı'); t4 = A('N04'); tBZD = A('N04@bizdensin'); tKEN = A('N04@kendi'); tOLD = A('N04@öldürüldü'); tGOV = A('N04@Gövdesini'); tISM = A('N04@isimsiz'); tDOK = A('N04$')+.55; t5 = A('N05'); tGIC = A('N05$')+1.35; t6 = A('N06'); tONU = A('N06@onu'); tALM = A('N06@almışsın'); tSUR = A('N06$')+.62
# ---------- N01: kapak (gerçek levha). ilk kare M'nin son karesidir
def _mkam():
    try: import s_M; return s_M.kam_(T0), s_M.kapak_ac(T0-.001)
    except Exception as e: return (2002., 3043., 4.76), .33
_MK, _MA = _mkam(); tDAL = tBIZ-.10
def kam_kapak(t):
    x, y, z = yol(t, [(T0, _MK), (tACI-.1, (_MK[0]-4, _MK[1]+3, _MK[2]*1.02), io), (tDAL-.42, (1990, 3046, 4.5), io), (tDAL, (1972, 3060, 34.), gir)]); a, b = el(t, 1.4*float(sg(t, T0, T0+.6)), 11); return x+a/z, y+b/z, z
def parmak(K, k, x, y, aci, u, boy=46., en=15.):
    """karanlıktan çıkıp kenarı kavrayan parmak (levha birimi)"""
    if u <= 0: return
    F, E = K; X, Y, z = k; c, s = math.cos(aci), math.sin(aci); L = boy*u; P = np.array([(x-c*26, y-s*26), (x+c*L*.35, y+s*L*.35), (x+c*L*.75, y+s*L*.75+3), (x+c*L, y+s*L+8*u)]); Q = (egri(P, 24)-(X, Y))*z*S+(W/2, H/2); w = np.linspace(1.06, .82, len(Q))*en*z*S
    cizgi(F, Q, w+3.4*z*S, (.075, .06, .07), golge=.35); cizgi(F, Q, w, (.80, .77, .80)); n = np.gradient(Q, axis=0); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-6); n = np.stack([-n[:, 1], n[:, 0]], 1); cizgi(F, Q-n*w[:, None]*.20, w*.42, (.955, .945, .95), .9); cizgi(F, Q+n*w[:, None]*.34, w*.16, (.60, .55, .60), .8)
    e = Q[int(len(Q)*.62)]; m = n[int(len(Q)*.62)]*w[0]*.30; cizgi(F, np.array([e-m, e+m]), max(1., .9*z*S), (.10, .08, .09), .8, uc=(.3, .3))
    q = Q[-2]; d = (Q[-1]-Q[-4]); d /= max(1e-6, np.linalg.norm(d)); cizgi(F, np.array([q-d*w[-1]*.42, q+d*w[-1]*.12]), w[-1]*.52, (.86, .82, .90), .95); E[..., 0] *= 1
def kapak_kare(t):
    k = kam_kapak(t); K = levha('levha').ciz(k); u = kis((t-tACI)/(.62)); ac = _MA+(1.-_MA)*(u*u*(3-2*u))-.035*float(sg(t, tACI-.30, tACI-.04))*(1-float(sg(t, tACI, tACI+.1))); at(K, k, bakis=at_goz.BIZ, ac=ac, gozler=0., t=t); mizrak(K, k)
    isikla(K, t, .5*math.sin(t*.7), -.5, guc=.95, altin=.55, cam=.55); F, E = K; return K, k
# ---------- N02a: içerisi
def kam_ic(t): x, y, z = yol(t, [(tDAL, (960, 700, 1.9)), (tDAL+.45, (962, 560, 1.12), cik), (tIN-.22, (960, 566, 1.16), io), (tIN+.06, (962, 880, 14.), gir)]); a, b = el(t, 2.4, 4); return x+a/z, y+b/z, z
def ic_kare(t):
    k = kam_ic(t); F = IC.ic(t, olay=[(tDAL-1, 'kapak'), (tDAL+.42, 'biz')], isik=1., karanlik=float(1-sg(t, tDAL-.05, tDAL+.25))*.9, kam=k, kapak=float(.45+.55*sg(t, tDAL-.1, tDAL+.4)), disari='gece', salla=0.); return F, k
# ---------- N02b: meydan, inenler
KR = (('g_kral_1', 80), ('g_kral_2', 152), ('g_kral_3', 214), ('g_kral_4', 282), ('g_kral_5', 354))
def kam_in(t): x, y, z = yol(t, [(tIN+.02, (552, 950, 9.)), (tIN+.36, (420, 1010, 2.15), cik), (tKAP-.42, (410, 1020, 2.05), io), (tKAP-.02, (800, 1190, 2.7), git)]); a, b = el(t, 1.8, 6); return ay.sigdir((x+a/z, y+b/z, z))
def inen(K, k, t):
    r0 = tIN-.02; F = K[0]
    O.ip(K, k, [(552, 958), (549+2*math.sin(t*5), 1100), (547, 1286)], kalin=3.4, gergin=.99, t=t, titre=1.6)
    for i, (ad, gx) in enumerate(((KR[4]), (KR[3]), (KR[2]), (KR[1]), (KR[0]))):
        a = r0+i*.17; p = parca(ad); u = (t-a)/.20
        if u <= 0: continue
        if u < 1: x, y, sq, rt = 549, 985+(p.mil[1]-985)*u*u, 1.05, .05*math.sin(u*9+i)
        else:
            v = kis((t-a-.20)/.26); x = 549+(gx-549)*(v*v*(3-2*v)); y = p.mil[1]-34*math.sin(math.pi*v)*(1 if v < 1 else 0); sq = 1-.10*math.exp(-9*(t-a-.20))+(.05*O.yay(t-a-.46, 3., 9.) if hasattr(O, 'yay') else 0); rt = -.12*math.sin(math.pi*v)
        koy(K, p, x, y, k, sc=1., rot=rt, sy=sq, golge=.4); O.toz(F, k, x, y, t, a+.46, en=70, yuk=16, n=7, sure=.7, guc=.35, tohum=i, renk=(.50, .46, .46))
def meydan(t):
    k = kam_in(t); K = zemin(k); koy(K, 'g_at_acik', kam=k, golge=.45); inen(K, k, t); bekci(K, k, t, BEKX, 1262, egil=.105, bas=.23+.012*math.sin(t*2.1), kirp=1.) if False else None; isik(K[0], k, [(700, 1080, 150, .5)], .80); return K, k
# ---------- N02c: kapı
def kam_kapi(t): x, y, z = yol(t, [(tKAP-.02, (800, 1190, 2.7)), (tKAP+.18, (835, 1235, 3.0), cik), (tTRU-.32, (846, 1240, 3.25), io), (tTRU+.04, (480, 1130, 3.6), git)]); a, b = el(t, 1.8, 9); return ay.sigdir((x+a/z, y+b/z, z))
def kemer_maske(k, tuy=.8):
    from s_K_parca import KEMER
    X, Y, z = k; z *= S; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(((np.array(KEMER, np.float64)-(X, Y))*z+(W/2, H/2))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(m.astype(f32)/255, (0, 0), max(.6, tuy*z*.3))
def kapi_kanat(K, k, ac):
    """kapı kanadı içeri (bizden uzağa) açılır: sağ kenarından menteşeli"""
    p = parca('sN_kapi'); F, E = K; X, Y, z = k; z *= S; k_, R, Ek = p.d[0]; th = math.radians(84)*ac; x1, y0, y1 = 824., p.y0, p.y0+p.boy; w = x1-p.x0; ux = x1-w*math.cos(th); d = .30*math.sin(th); ym = 1330.
    Q = np.array([(ux, ym+(y0-ym)*(1-d)), (x1, y0), (x1, y1), (ux, ym+(y1-ym)*(1-d))], np.float64); D = ((Q-(X, Y))*z+(W/2, H/2)).astype(f32); g = z/k_
    for c in p.d:
        if c[0] >= z*.98: k_, R, Ek = c
    h, w_ = R.shape[:2]; M = cv2.getPerspectiveTransform(f32([(0, 0), (w_, 0), (w_, h), (0, h)]), D); r = cv2.warpPerspective(R, M, (W, H), flags=cv2.INTER_LINEAR).astype(f32)/255; r = np.clip(r, 0, 1); al = r[..., 3:]; F *= 1-al; F += r[..., :3]*(1-.55*math.sin(th)); E *= 1-al
def kapi_kare(t):
    k = kam_kapi(t); X, Y, z = k; K = zemin(k); m = kemer_maske(k); ac = O.vur(t, tKAP+.02, .62, 0, .04); g = float(sg(t, tKAP+.02, tKAP+.5)); fl = 1+.12*gur(t, 5, 6.); F, E = K
    koy(K, 'sN_kemer', kam=k)
    G = (levha('166r_z').ciz((X-235, Y-70, z))[0]*(np.array((.30, .62, 1.05), f32)*g*1.7*fl)); F[:] = F*(1-m[..., None])+(G*.8+F*.2)*m[..., None]; koy(K, 'g_genc', 748, 1392, k, .86, a=1., maske=m, ton=(.85, .92, 1.05)); ux, uy = 748+18*.86, 1392-149*.86; koy(K, 'g_mesale', ux, uy, k, .86, rot=-.12, maske=m); u = ates.uc(ux, uy, -.12, .86); ates.mesale(K, k, *u, t, boy=34, isik=1.*g)
    kapi_kanat(K, k, kis(ac, 0, 1.03)); s = float(sg(t, tACT, tTRU+.2))
    for i, (ad, dx, dy, sc) in enumerate((('g_askerler', 0, 0, 1.),)): koy(K, ad, 1010+dx-70*s, 1419+dy-26*s+1.5*math.sin(t*9), k, sc, golge=.35)
    isik(F, k, [(745, 1330, 130, 1.25*g*fl), (860, 1290, 120, .55*g*fl)], .62); ates.mesale(K, k, *u, t, boy=34, isik=.5*g) if False else None; return K, k
# ---------- N02d: bekçi uyanır
def kam_bek(t): x, y, z = yol(t, [(tTRU+.02, (480, 1130, 3.6)), (tTRU+.30, (462, 1120, 4.3), cik), (tSEH-.30, (455, 1116, 4.6), io), (tSEH+.06, (560, 800, 1.7), git)]); a, b = el(t, 1.8, 12); return ay.sigdir((x+a/z, y+b/z, z))
def bekci_uyan(t):
    k = kam_bek(t); X, Y, z = k; K = zemin(k); koy(K, 'g_at_acik', kam=k, golge=.45); w = O.vur(t, tUYK+.12, .22, 0, .1); kr = 1-float(sg(t, tUYK+.10, tUYK+.20)); bekci(K, k, t, BEKX, 1262, egil=.105-.10*w, bas=.23-.36*w, kirp=kr)
    g = float(sg(t, tTRU, tUYK+.3)); isik(K[0], k, [(700-120*g, 1120, 200, 1.1*g*(1+.1*gur(t, 5, 6.)))], .75)
    for i, ad in enumerate(('g_kral_2', 'g_kral_4', 'g_kral_1', 'g_kral_3', 'g_kral_5')):      # önden koşan zırhlılar: iri, bulanık
        a = tTRU+.42+i*.27; v = (t-a)/.62
        if 0 < v < 1: x = X+330-660*v; koy(K, ad, x, Y+250+14*abs(math.sin(v*14)), k, 2.1, rot=-.10+.05*math.sin(v*14), ayna=ad in ('g_kral_1', 'g_kral_2', 'g_kral_3'), bul=3., ton=(.38, .42, .52))
    return K, k
# ---------- N02e: şehir yanar
def kam_yan(t): x, y, z = yol(t, [(tSEH+.02, (560, 700, 1.7)), (tSEH+.42, (612, 520, 1.80), cik), (tYAN+.1, (606, 560, 1.72), io), (t3-.42, (600, 700, 1.63), io), (t3-.05, (545, 760, 5.), gir)]); a, b = el(t, 1.6, 13); return ay.sigdir((x+a/z, y+b/z, z))
def yanan(t):
    k = kam_yan(t); X, Y, z = k; n = len(PEN); a, b = tSEH+.02, tYAN+.05; yan = [float(sg(t, a+(b-a)*(RANK[i]/(n-1))**1.1, a+(b-a)*(RANK[i]/(n-1))**1.1+.12)) for i in range(n)]; K = zemin(k, yan, 1.9); F, E = K; g = kis((t-tYAN+.25)/1.5)
    if g > 0: ates.sehir(K, k, t, g)
    for i, ((x, y, w, h, gg), v) in enumerate(zip(PEN, yan)):
        if v > 0 and abs(x-X)*z < 1000 and abs(y-Y)*z < 600: u = float(sg(t, a+(b-a)*(RANK[i]/(n-1))**1.1+.05, a+(b-a)*(RANK[i]/(n-1))**1.1+.5)); ates.alev(K, k, ('k1', 'k3', 'k4', 'k5')[i % 4], t, x=x+w/2, y=y+h+1, olc=.42*(.4+.6*u), g=u, tohum=i)
    koy(K, 'g_at_acik', kam=k, golge=.45); isik(F, k, [(300, 480, 300, .55*g), (700, 420, 300, .55*g), (520, 760, 200, .30*g)], .84-.10*g); hale(F, k, yan, .8); ates.kivilcim(K, k, t, n=50, a=g) if g > .2 else None; return K, k
# ---------- N03: aynı ip
KEL = (1262., 2250., 5.3)
def kam_el(t): x, y, z = yol(t, [(t3-.10, (1262, 2254, 5.9)), (t3+.5, KEL, cik), (t4-.3, (1262, 2251, 5.5), io), (t4+.02, (1262, 2262, 5.6), io)]); a, b = el(t, 1.3, 15); s = O.sars(t, [(tBAG+.02, 9.)]); return x+(a+s[0])/z, y+(b+s[1])/z, z
def eller(t):
    k = kam_el(t); X, Y, z = k; K = kara(); F, E = K; g = float(sg(t, tKAS-.35, tKAS+.35)); kizil = np.array((.05, .10, .26), f32); F[:] = (np.array((.055, .070, .045), f32)*(1-g)+kizil*g*(.8+.2*gur(t, 8, 4.)))*(1-.5*np.clip(uu**2*.5+vv**2*.6, 0, 1))[..., None]
    c = float(sg(t, tCOZ-.10, tCOZ+.28)); d = kis((t-tCOZ-.16)/.55); b = O.vur(t, tBAG-.02, .13, 0, .18); gel = kis((t-(tBAG-.62))/.60); titr = math.sin(t*46)*.5*math.exp(-3*max(0, t-tBAG)) if t > tBAG else 0.
    if g < 1: koy(K, 'l_sinon_eller_bos', kam=k, a=1.)
    if g > 0: koy(K, 'sN_eller', kam=k, a=g, x=1266+titr, y=2262)
    p = parca('l_ip_bag'); mx, my = 1266, 2262
    if d < 1 and t < tKAS: koy(K, p, mx+6*d, my+330*d*d-4*c, k, sc=1+.10*c, rot=.55*d+.05*c*math.sin(t*20)*(1-d), golge=.45)
    elif gel > 0: v = cik(gel); koy(K, p, mx+titr, my+300*(1-v)-6*(1-b)*(v > .9), k, sc=1.13-.13*b, rot=-.5*(1-v), golge=.45)
    s_ = np.array((1., 1., 1.), f32)*(1-g)+np.array((.50, .72, 1.08), f32)*g*(1+.08*gur(t, 9, 5.)); F *= s_*(.55+.45*float(sg(t, t3-.1, t3+.4))); return K, k
# ---------- N04: kral, adının altında; sonra kumsal
SERX, SERY, SERB = 960., 250., 900.       # şeridin ekrandaki yeri ve eni (1080p)
def ser_koy(K, x, y, en, rot=0., dus=None, a=1.): SB.ad_seridi(K, (960., 540., 1.), x, y, en/96., rot, dus)
DUSS = {6: (0., 1020, 905, -.4), 5: (.30, 1130, 868, 1.0), 3: (.62, 740, 890, -.7), 2: (.92, 610, 930, .5), 7: (1.22, 1330, 925, 2.2), 4: (1.62, 880, 948, -1.9), 1: (2.15, 500, 872, .8)}
def serit_dus(t): return {i: (float(kis((t-tDOK-a)/.62)), x, y, r) for i, (a, x, y, r) in DUSS.items() if t > tDOK+a}
def kral(t):
    K = kara(); F, E = K; F[:] = np.array((.10, .045, .03), f32)*(1-.45*np.clip(uu**2*.5+vv**2*.6, 0, 1))[..., None]; w = lambda a: A(a); ag = max(O.zarf(t, tBZD+.02, .05, .05, .08), O.zarf(t, tBZD+.22, .05, .05, .08), O.zarf(t, tBZD+.42, .05, .05, .12))*.55; b = O.gec(t, [(t4-1, (1., .05)), (tBZD-.05, (0., 0.)), (tKEN+.05, (.35, 1.))], .2, 0, .05)
    k = 1-float(sg(t, tOLD-.02, tOLD+.14)); a = float(sg(t, t4-.35, t4+.15)); fl = float(sg(t, tKEN, tKEN+.4))
    if k > 0: portre.priamos(K, 960, 700, 760, bakis=b, agiz=ag, kirp=max(O.zarf(t, tBZD+.85, .06, .02, .10), float(sg(t, tOLD-.22, tOLD-.06))), nefes=1.); isikla(K, t, .3-.6*fl, -.5, guc=1., altin=1.); F *= (np.array((.98, 1., 1.02), f32)*(1-fl)+np.array((.38, .66, 1.12), f32)*(1+.16*gur(t, 6, 7.))*fl)*k*a
    ser_koy(K, SERX, SERY+4*math.sin(t*.9), SERB, .01*math.sin(t*.8)); return K
KAMK = (668., 560., 1.62)
def kumsal(t):
    a, b = el(t, 1.2, 21); k = (KAMK[0]+a/KAMK[2], KAMK[1]+b/KAMK[2], KAMK[2]); K = levha('178r_z').ciz(k); dalga(K, k, t, _deniz(k), 2.2, 120., .35); koy(K, 's_govde', 792, 566, k, .42, -.72, golge=.5, gx=4, gy=5, gb=4); F, E = K; F[:] = gece(F, .42)*np.array((1.02, .96, .94), f32)*1.02; return K
@functools.lru_cache(4)
def _deniz(k): X, Y, z = k; m = np.zeros((H, W), np.uint8); P = np.array([(500, 214), (1209, 214), (1209, 430), (1010, 452), (900, 442), (780, 400), (742, 360), (776, 330), (800, 300), (770, 262), (700, 236)], np.float64); cv2.fillPoly(m, [np.round(((P-(X, Y))*z*S+(W/2, H/2))*8).astype(np.int32)], 255, cv2.LINE_AA, 3); return cv2.GaussianBlur(m.astype(f32)/255, (0, 0), 3*S)
def ad_kare(t):
    if t < tOLD+.2: K = kral(t); return K
    g = float(sg(t, tGOV-.25, tGOV+.55))*(1-float(sg(t, t5-.95, t5-.15))); K = kumsal(t) if g > 0 else kara(); F, E = K; F *= g; E[..., 0] *= g; d = serit_dus(t); v = float(sg(t, t5-.7, t5+.8))
    if v < 1: q = kara(); ser_koy(K, SERX, SERY+4*math.sin(t*.9)+(540-SERY)*0*v, SERB, .01*math.sin(t*.8), d if g > .02 else {i: (1., 0, 5000, 0) for i in range(1, 8)} if t > t5-2 else None); K[0][:] *= 1-v*1.
    if v > 0: bos(K, t, v)
    return K
# ---------- N05: boş şerit
def bos(K, t, a=1.):
    u = cik((t-(t5-.7))/2.2); s = 0.
    if t > tGIC: w = t-tGIC; s = .030*math.exp(-.55*w)*math.sin(2*math.pi*.62*w)
    y = 540-(290)*(1-io(kis((t-(t5-.7))/1.5))); koy(K, 's_serit_bos', 960+3*math.sin(t*.5), y+3*math.sin(t*.7), (960., 540., 1.), sc=.66*(1+.03*kis((t-t5)/8)), sx=.80+.20*u, rot=-.06*(1-u)+.006*math.sin(t*.6)+s, a=a, golge=.0); F = K[0]; F *= (.90+.10*np.exp(-((uu+.2)**2+(vv*1.6)**2)))[..., None]; return K
# ---------- N06: şerit atın kapağının aralığıymış
IK0, IK1 = (960., 829., 3.55), (960., 560., 1.10)
def kam_son(t): x, y, z = yol(t, [(tONU-.02, IK0), (tSUR+.10, IK1, io)]); return x, y, z
def son_kare(t):
    k = kam_son(t); v = kis((t-tONU)/(tSUR+.28-tONU)); ac = .50*(1-v**.8)**1.25; ac = max(0., ac); du = float(sg(t, tSUR+.30, tSUR+.36)); F = IC.ic(t, olay=[(tONU-1, 'kapak'), (tALM+.05, 'biz')], isik=(1.-.9*du)*float(sg(t, tONU+.1, tALM)), karanlik=float(1-.12*sg(t, tONU+.4, tALM+.2)), kam=k, kapak=ac, disari='gece', salla=0., pala=False, serit=.6)
    X, Y, z = k; KP = IC.KAPAK; Q = IC._kanat(ac)[0] if ac > .002 else KP; P = np.array([KP[0], KP[1], Q[1] if ac > .002 else KP[1], Q[0] if ac > .002 else KP[0]], np.float64); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(((P-(X, Y))*z*S+(W/2, H/2))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = (m.astype(f32)/255)[..., None]; F = F*(1-m)+m*np.array((.93, .93, .94), f32); return (F, kara()[1]), k
# ---------- bitiş ekranı
def bitis(t):
    k = (597., 20., 1.625); K = levha('166r_zs').ciz(k); koy(K, 'sK_yama', kam=k); ay.yildiz(K, k, t); ay.ay(K, k, 900, -150, 62, t=t); ay.yol(K, k, t, x=900); F, E = K; F *= .75
    k2 = (560., 850., 1.35); koy(K, 'g_at_kapali', 520, 1160, k2, 1.); return K, k
def kare(t, don=None):
    km = None
    if t < tDAL: K, k = kapak_kare(t); km = kam_kapak; K = (K[0]*(1-float(sg(t, tDAL-.16, tDAL-.02))), K[1])
    elif t < tIN+.03: F, k = ic_kare(t); K = (F, None); km = kam_ic
    elif t < tKAP-.02: K, k = meydan(t); km = kam_in
    elif t < tTRU+.02: K, k = kapi_kare(t); km = kam_kapi
    elif t < tSEH+.02: K, k = bekci_uyan(t); km = kam_bek
    elif t < t3-.10: K, k = yanan(t); km = kam_yan
    elif t < t4-.05: K, k = eller(t); km = kam_el; isikla(K, t, .2, -.5, guc=.9, altin=.9, cam=.4)
    elif t < tONU-.02: K = ad_kare(t)
    elif t < tBIT: K, k = son_kare(t); km = kam_son
    else: K, k = bitis(t)
    F = K[0]; F = parla(F, .84, 16, .34)
    if km is not None: F = yolbul(F, km, t, 30, .5)
    if t > tSUR+.3: F = F*((1-float(sg(t, tSUR+.34, tSUR+.75))) if t < tBIT else float(sg(t, tBIT, tBIT+1.2)))
    return bitir(F, int(t*30))
BEKX = 423.
