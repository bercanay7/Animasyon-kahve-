"""N: Sonu. Müziksiz, yakınlaşmadan; en sonunda kapak bizim üstümüze kapanır.
N01 aralık kapak; karanlıktan parmaklar çıkar, kenarı tutar. N02 kapak kalkar; içerisi, "bizimkiler"; aralıktan aşağı; at karnından sırayla inerler; kapı içeriden açılır, ışık bekleyen ordunun yüzüne vurur; bekçi uyanır; K01'de sönen pencereler aynı sırayla bu kez alevle yanar.
N03 aynı kadraj, aynı ip: önce onun çözülen elleri, sonra Kassandra'nın bağlanan elleri. N04 kral, adının altında; ışığı kesilir, adı kalır; sabah, kumsal, uzakta gövde; harfler tek tek kuma düşer.
N05 karanlıkta boş şerit bize döner, ip gıcırdar. N06 şerit atın kapağının aralığıymış: biz içerideyiz; kapanır, sürgü. Bitiş: ay altında at."""
from s_K_gece import *
from s_K_gece import _r
from zaman import A, Z
import at_goz, sb_oynat as SB
from at import at, mizrak
import at_kapak as AK
try: import ic2 as IC
except ImportError: import ic as IC
T0 = Z['SAHNE']['N']; DUR = Z['DUR']; tBIT = DUR-12.
tPAR = A('N01$')-.05; tIC = A('N02@Kapak')-.04; tACI = A('N02@açıldı')-.10; tBIZ = A('N02@bizimkiler'); tKON = tBIZ+.10; KON = (0., .31, .52, .93, 1.16); tKAP = A('N02@kapılarını'); tACT = A('N02@açtılar$')+.10; tTRU = A("N02@Truva'yı"); tUYK = A('N02@uykusunda'); tBAS = A('N02@bastılar'); tSEH = A('N02@Şehir'); tYAN = A('N02@yandı')      # KON: iniş sesleri (ses/muzik.py b_N)
t3 = A('N03'); tCOZ = A('N03@çözmüştü'); tKAS = A('N03@Kassandranın'); tBAG = A('N03@bağladı'); t4 = A('N04'); tBZD = A('N04@bizdensin'); tKEN = A('N04@kendi'); tOLD = A('N04@öldürüldü'); tGOV = A('N04@Gövdesini'); tISM = A('N04@isimsiz'); tDOK = A('N04$')+.55; t5 = A('N05'); tGIC = A('N05$')+1.35; t6 = A('N06'); tONU = A('N06@onu'); tALM = A('N06@almışsın'); tSUR = A('N06$')+.62
# ---------- N01: kapak (gerçek levha). ilk kare M'nin son karesidir
def _mkam():
    try: import s_M; return s_M.kam_(T0), s_M.kapak_ac(T0-.001)
    except Exception as e: return (2002., 3043., 4.76), .33
_MK, _MA = _mkam()
def kam_kapak(t):
    x, y, z = yol(t, [(T0, _MK), (tIC-.40, (_MK[0]-6, _MK[1]+4, _MK[2]*1.04), io), (tIC, (1934, 3096, 40.), gir)]); a, b = el(t, 1.4*float(sg(t, T0, T0+.6)), 11); return x+a/z, y+b/z, z
def parmak(K, k, x, y, aci, u, boy=46., en=15., ic=(-1., 0.), tohum=0):
    """karanlıktan çıkıp kapağın kenarını kavrayan parmak (levha birimi). (x,y): kenar; aci: kapağın üstüne doğru; ic: karanlığın yönü. İçeride kalan kısmı karanlıkta erir"""
    if u <= 0: return
    F, E = K; X, Y, z = k; q = z*S; c, s = math.cos(aci), math.sin(aci); nx, ny = -s, c; L = boy*min(1.12, max(.05, u)); kv = .16*L      # kv: boğumdan bükülme
    P = egri([(x-c*30, y-s*30-2), (x-c*4, y-s*4-1.5), (x+c*L*.36-nx*kv*.5, y+s*L*.36-ny*kv*.5), (x+c*L*.72-nx*kv*.10, y+s*L*.72-ny*kv*.10), (x+c*L+nx*kv*.55, y+s*L+ny*kv*.55)], 48); Q = (P-(X, Y))*q+(W/2, H/2); n_ = len(Q); v = np.linspace(0, 1, n_)
    w = en*q*(1.0-.20*v+.07*np.exp(-((v-.52)/.05)**2)+.05*np.exp(-((v-.80)/.05)**2)); pay = int(w.max()*1.2)+8; x0, y0, x1, y1 = max(0, int(Q[:, 0].min())-pay), max(0, int(Q[:, 1].min())-pay), min(W, int(Q[:, 0].max())+pay), min(H, int(Q[:, 1].max())+pay)
    if x1-x0 < 3 or y1-y0 < 3: return
    g = np.gradient(Q, axis=0); g /= np.maximum(np.linalg.norm(g, axis=1, keepdims=True), 1e-6); N = np.stack([-g[:, 1], g[:, 0]], 1); T = np.zeros((H, W, 3), f32) if False else F.copy()
    cizgi(F, Q, w+3.0*q, (.075, .06, .07), golge=.4); cizgi(F, Q, w, (.70, .66, .70)); cizgi(F, Q-N*w[:, None]*.10, w*.74, (.86, .835, .855), 1.); cizgi(F, (Q-N*w[:, None]*.20)[6:-3], (w*.36)[6:-3], (.965, .955, .960), .95, uc=(.2, .2))
    for vv_, sg_ in ((.50, 1.), (.535, .7), (.79, .8)):                      # boğum çizgileri
        i = int(vv_*(n_-1)); e = Q[i]; m = N[i]*w[i]*.5; cizgi(F, np.array([e-m*.75, e-m*.1+g[i]*w[i]*.05, e+m*.55]), max(.8, .75*q), (.16, .13, .15), .75*sg_, uc=(.2, .2))
    i = n_-3; e = Q[i]-g[i]*w[i]*.30-N[i]*w[i]*.04; cizgi(F, np.array([e-g[i]*w[i]*.24, e, e+g[i]*w[i]*.24]), w[i]*.60, (.20, .16, .19)); cizgi(F, np.array([e-g[i]*w[i]*.24, e, e+g[i]*w[i]*.24]), w[i]*.60-1.5*q, (.86, .83, .93)); cizgi(F, np.array([e-g[i]*w[i]*.20-N[i]*w[i]*.12, e+g[i]*w[i]*.10-N[i]*w[i]*.12]), w[i]*.13, (.985, .975, .985), .9)
    sl = (slice(y0, y1), slice(x0, x1)); d = ((xx[sl]-W/2)/q+X-x)*ic[0]+((yy[sl]-H/2)/q+Y-y)*ic[1]; m = (1-sg(d, 3., 21.))[..., None]; F[sl] = F[sl]*m+T[sl]*(1-m); E[..., 0][sl] *= .3
def kapak_kare(t):
    """aralık kapak; dört parmak tek tek çıkıp kenarı tutar, kapak onların elinde titrer"""
    k = kam_kapak(t); K = levha('levha').ciz(k); it = float(sg(t, tIC-.34, tIC-.02)); ac = _MA+.05*it+.012*math.sin(t*31)*float(sg(t, tPAR+.45, tPAR+.6))*(1-it); at(K, k, bakis=at_goz.BIZ, ac=ac, gozler=0., t=t); mizrak(K, k); q = AK.acik(ac)[0]; A_, B_ = np.array(q[0]), np.array(q[3]); d = B_-A_; n = np.array((-d[1], d[0])); n = n/np.linalg.norm(n)*(1 if -d[1] < 0 else -1)
    for i, v in enumerate((.36, .50, .63, .755)): p = A_+d*v; u = O.vur(t, tPAR+.02+(.0, .13, .22, .34)[i], .14, 0, .12); parmak(K, k, p[0], p[1], math.atan2(-.24, 1.)+(i-1.5)*.07, u, 43-4*abs(i-1.2), 14.5, tuple(n), i)
    isikla(K, t, .5*math.sin(t*.7), -.5, guc=.95, altin=.55, cam=.55); return K, k
# ---------- N02a: içerisi. kapak açılır, ışık yüzlere vurur
def kam_ic(t): x, y, z = yol(t, [(tIC-.02, (960, 640, 1.55)), (tIC+.50, (961, 556, 1.10), cik), (tBIZ-.16, (962, 564, 1.17), io), (tBIZ+.05, (962, 880, 15.), gir)]); a, b = el(t, 2.4, 4); return x+a/z, y+b/z, z
def ic_kare(t):
    k = kam_ic(t); ac = .22+.78*float(sg(t, tACI-.12, tACI+.62)); F = IC.ic(t, olay=[(tIC-1, 'kapak'), (tACI+.52, 'biz')], isik=1., karanlik=float(1-sg(t, tIC-.02, tIC+.16))*.95, kam=k, kapak=ac, disari='gece', salla=0.); return F, k
# ---------- N02b: meydan, inenler
_r2 = np.random.default_rng(4).random(len(PEN))
KR = (('g_kral_1', 80), ('g_kral_2', 152), ('g_kral_3', 214), ('g_kral_4', 282), ('g_kral_5', 354))
def kam_in(t): x, y, z = yol(t, [(tBIZ+.02, (552, 950, 8.)), (tBIZ+.30, (470, 1045, 2.55), cik), (tKAP-.52, (440, 1050, 2.35), io), (tKAP-.12, (812, 1200, 2.75), git)]); a, b = el(t, 1.8, 6); s_ = O.sars(t, [(tKON+d, 6.) for d in KON]); return ay.sigdir((x+(a+s_[0])/z, y+(b+s_[1])/z, z))
def inen(K, k, t):
    """beş zırhlı iple iner; her biri yere bastığı anda (KON) çöker, doğrulur, yerine geçer"""
    F = K[0]; O.ip(K, k, [(552, 958), (549+2*math.sin(t*5), 1100), (547, 1286)], kalin=3.4, gergin=.99, t=t, titre=1.6)
    for i, (ad, gx) in enumerate(((KR[4]), (KR[3]), (KR[2]), (KR[1]), (KR[0]))):
        a = tKON+KON[i]; p = parca(ad); u = (t-a+.26)/.26
        if u <= 0: continue
        if u < 1: x, y, sq, rt = 549, p.mil[1]-300*(1-u*u), 1.04, .05*math.sin(u*9+i)
        else: w = t-a; v = kis((w-.10)/.30); x = 549+(gx-549)*(v*v*(3-2*v)); y = p.mil[1]-30*math.sin(math.pi*v)*(v < 1); sq = 1-.13*math.exp(-11*w)*math.cos(w*16)-.06*math.exp(-14*max(0, w-.40))*(w > .40); rt = -.11*math.sin(math.pi*v)
        koy(K, p, x, y, k, sc=1., rot=rt, sy=sq, golge=.4); O.toz(F, k, x, p.mil[1], t, a, en=80, yuk=20, n=8, sure=.6, guc=.40, tohum=i, renk=(.52, .48, .48))
def meydan(t):
    k = kam_in(t); K = zemin(k); koy(K, 'g_at_acik', kam=k, golge=.45); inen(K, k, t); isik(K[0], k, [(700, 1100, 150, .45)], .84); return K, k
# ---------- N02c: kapı
def kam_kapi(t): x, y, z = yol(t, [(tKAP-.12, (812, 1200, 2.75)), (tKAP+.06, (842, 1240, 3.12), cik), (tACT, (838, 1246, 3.30), io), (tTRU-.24, (820, 1246, 3.25), io), (tTRU+.10, (470, 1130, 3.7), git)]); a, b = el(t, 1.8, 9); s_ = O.sars(t, [(tACT, 9.)]); return ay.sigdir((x+(a+s_[0])/z, y+(b+s_[1])/z, z))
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
    """dışarıda karanlıkta bekleyen ordu; kapı içeriden açılır, aralıktan taşan ışık miğferleri tek tek yakalar; açanın elinde anahtar"""
    k = kam_kapi(t); X, Y, z = k; K = zemin(k); m = kemer_maske(k); u = kis((t-tKAP+.10)/(tACT-tKAP+.10)); ac = .04*float(sg(t, tKAP-.10, tKAP))+.96*u**1.6; g = float(sg(ac, .0, .55)); fl = 1+.12*gur(t, 5, 6.); F, E = K
    koy(K, 'sN_kemer', kam=k); G = levha('166r_z').ciz((X-235, Y-70, z))[0]*(np.array((.30, .62, 1.05), f32)*1.75*fl); F[:] = F*(1-m[..., None])+(G*.8+F*.2)*m[..., None]; gx = 768.; koy(K, 'g_genc', gx, 1396, k, .92, maske=m, ton=(.72, .92, 1.10)); ux, uy = gx+18*.92, 1396-149*.92; rt = -.10+.06*math.sin(t*3); koy(K, 'g_mesale', ux, uy, k, .92, rot=rt, maske=m, ton=(.8, .95, 1.1)); fu = ates.uc(ux, uy, rt, .92); alevli(K, k, *fu, t, 34, 1.)
    kapi_kanat(K, k, kis(ac, 0, 1.03)); s = float(sg(t, tACT-.05, tTRU+.3)); L = 1-float(sg(t, tKAP-.3, tKAP+.2))
    koy(K, 'g_askerler', 1010+52-120*s, 1419+4-30*s+1.6*math.sin(t*9)*s, k, 1., golge=.35)
    isik(F, k, [(775-30*ac, 1330, 70+95*g, 1.45*g*fl), (905, 1290, 60+90*g, .75*g*fl)], .64-.10*g); return K, k
# ---------- N02d: bekçi uyanır
def kam_bek(t): x, y, z = yol(t, [(tTRU+.08, (470, 1130, 3.7)), (tTRU+.32, (456, 1112, 4.7), cik), (tBAS+.1, (452, 1108, 5.0), io), (tSEH-.26, (450, 1108, 5.1), io), (tSEH+.10, (560, 800, 1.7), git)]); a, b = el(t, 1.8, 12); return ay.sigdir((x+a/z, y+b/z, z))
def bekci_uyan(t):
    """K01'deki kadraj: önce gölgeler geçer üstünden, sonra gözü açılır, başı kalkar; zırhlılar önünü kapatır"""
    k = kam_bek(t); X, Y, z = k; K = zemin(k); koy(K, 'g_at_acik', kam=k, golge=.45); a = tUYK+.26; w = O.vur(t, a, .20, 0, .14); kr = 1-float(sg(t, a-.06, a+.04)); bekci(K, k, t, BEKX, 1262, egil=.105-.11*w, bas=.23-.40*w, kirp=kr); g = float(sg(t, tTRU+.05, tUYK+.35)); fl = 1+.12*gur(t, 5, 6.)
    isik(K[0], k, [(640-60*g, 1110, 190, 1.25*g*fl)], .72)
    for i, ad in enumerate(('g_kral_2', 'g_kral_4', 'g_kral_1', 'g_kral_3', 'g_kral_5', 'g_kral_4', 'g_kral_2')):      # önden koşan zırhlılar: iri, bulanık, koyu; önce tek tük, sonra sık
        s0 = tTRU+.30+(0., .62, 1.02, 1.22, 1.40, 1.56, 1.70)[i]; v = (t-s0)/.55
        if 0 < v < 1: x = X+(1.35-2.7*v)*200; koy(K, ad, x, Y+262+12*abs(math.sin(v*13)), k, 2.0, rot=-.10+.05*math.sin(v*13), ayna=ad in ('g_kral_1', 'g_kral_2', 'g_kral_3'), bul=4., ton=(.26, .30, .38))
    return K, k
# ---------- N02e: şehir yanar
def kam_yan(t): x, y, z = yol(t, [(tSEH+.02, (560, 700, 1.7)), (tSEH+.40, (618, 520, 1.86), cik), (tYAN-.1, (612, 540, 1.80), io), (t3-.42, (596, 640, 1.63), io), (t3-.05, (545, 760, 5.), gir)]); a, b = el(t, 1.6, 13); return ay.sigdir((x+a/z, y+b/z, z))
def yanan(t):
    k = kam_yan(t); X, Y, z = k; n = len(PEN); a, b = tSEH+.02, tYAN+.05; yan = [float(sg(t, a+(b-a)*(RANK[i]/(n-1))**1.1, a+(b-a)*(RANK[i]/(n-1))**1.1+.12)) for i in range(n)]; K = zemin(k, yan, 1.9); F, E = K; g = kis((t-tYAN+.25)/1.5)
    if g > 0: ates.sehir(K, k, t, g, isik=.55)
    for i, ((x, y, w, h, gg), v) in enumerate(zip(PEN, yan)):
        if v > 0 and abs(x-X)*z < 1000 and abs(y-Y)*z < 600: u = float(sg(t, a+(b-a)*(RANK[i]/(n-1))**1.1+.05, a+(b-a)*(RANK[i]/(n-1))**1.1+.5)); ates.alev(K, k, ('k1', 'k3', 'k4', 'k5')[i % 4], t, x=x+w/2, y=y+h+1, olc=(.62+.25*_r2[i])*(.4+.6*u), g=u, tohum=i)
    koy(K, 'g_at_acik', kam=k, golge=.45); isik(F, k, [(300, 480, 300, .55*g), (700, 420, 300, .55*g), (520, 760, 200, .30*g)], .84-.10*g); hale(F, k, yan, 1.35*(1-.6*g), 8.); ates.kivilcim(K, k, t, n=50, a=g) if g > .2 else None; return K, k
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
    if t < tIC: K, k = kapak_kare(t); km = kam_kapak; K = (K[0]*(1-float(sg(t, tIC-.13, tIC-.01))), K[1])
    elif t < tBIZ+.04: F, k = ic_kare(t); K = (F, None); km = kam_ic
    elif t < tKAP-.12: K, k = meydan(t); km = kam_in
    elif t < tTRU+.09: K, k = kapi_kare(t); km = kam_kapi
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
