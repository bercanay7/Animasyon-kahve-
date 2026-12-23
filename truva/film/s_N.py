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
t3 = A('N03'); tCOZ = A('N03@çözmüştü'); tKAS = A('N03@Kassandranın'); tBAG = A('N03@bağladı'); t4 = A('N04'); tBZD = A('N04@bizdensin'); tKEN = A('N04@kendi'); tOLD = A('N04@öldürüldü'); tGOV = A('N04@Gövdesini'); tISM = A('N04@isimsiz'); tDOK = A('N04$')+.55; t5 = A('N05'); tGIC = A('N05$')+1.35; t6 = A('N06'); tONU = A('N06@onu'); tALM = A('N06@almışsın'); tSUR = A('N06$')+.62      # sürgünün oturduğu an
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
    sl = (slice(y0, y1), slice(x0, x1)); d = ((xx[sl]-W/2)/q+X-x)*ic[0]+((yy[sl]-H/2)/q+Y-y)*ic[1]; m = (1-sg(d, 1., 19.))[..., None]**1.7; F[sl] = F[sl]*m+T[sl]*(1-m); E[..., 0][sl] *= .3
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
    k = kam_in(t); K = zemin(k); koy(K, 'g_at_acik', kam=k, golge=.45); inen(K, k, t); koy(K, 'g_askerler', 1010+52, 1419+4, k, 1., golge=.35) if k[0]+960/k[2] > 735 else None; u_ = float(sg(t, tKAP-.50, tKAP-.14)); isik(K[0], k, [(700, 1100, 150, .45*(1-u_))], .84-.20*u_); return K, k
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
    koy(K, 'sN_kemer', kam=k); G = levha('166r_z').ciz((X-235, Y-70, z))[0]*(np.array((.30, .62, 1.05), f32)*1.75*fl); F[:] = F*(1-m[..., None])+(G*.8+F*.2)*m[..., None]; F0 = F.copy(); gs = .80; gx = 722+30*ac; gy = 1395+1.5*math.sin(t*7)*(ac < .95); koy(K, 'g_genc', gx, gy, k, gs, ton=(.72, .92, 1.10)); ux, uy = gx+18*gs, gy-149*gs; rt = -.08+.05*math.sin(t*3); koy(K, 'g_mesale', ux, uy, k, gs, rot=rt, ton=(.8, .95, 1.1)); fu = ates.uc(ux, uy, rt, gs); alevli(K, k, *fu, t, 30, 1.); F *= m[..., None]; F += F0*(1-m[..., None])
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
def kam_yan(t): x, y, z = yol(t, [(tSEH+.02, (560, 700, 1.7)), (tSEH+.40, (618, 520, 1.86), cik), (tYAN-.1, (612, 540, 1.80), io), (t3-.42, (596, 640, 1.63), io), (t3-.06, (549, 936, 24.), gir)]); a, b = el(t, 1.6, 13); return ay.sigdir((x+a/z, y+b/z, z))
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
SERX, SERY, SERB = 800., 236., 880.       # şeridin ekrandaki yeri ve eni (1080p)
def ser_koy(K, x, y, en, rot=0., dus=None, a=1.): SB.ad_seridi(K, (960., 540., 1.), x, y, en/96., rot, dus)
DUSS = {6: (0., 1020, 905, -.4), 5: (.30, 1130, 868, 1.0), 3: (.62, 740, 890, -.7), 2: (.92, 610, 930, .5), 7: (1.22, 1330, 925, 2.2), 4: (1.62, 880, 948, -1.9), 1: (2.15, 500, 872, .8)}
def serit_dus(t): return {i: (float(kis((t-tDOK-a)/.62)), x, y, r) for i, (a, x, y, r) in DUSS.items() if t > tDOK+a}
def kral(t):
    """F12'deki iki yüz: kral bana bakar, "bizdensin" der (ses yok, hatıra); ateşin rengi vurur, ışığı kesilir. ben gözümü indiririm"""
    K = kara(); F, E = K; F[:] = np.array((.10, .045, .03), f32)*(1-.45*np.clip(uu**2*.5+vv**2*.6, 0, 1))[..., None]; ag = max(O.zarf(t, tBZD+.02, .05, .05, .08), O.zarf(t, tBZD+.22, .05, .05, .08), O.zarf(t, tBZD+.42, .05, .05, .12))*.36; b = O.gec(t, [(t4-1, (1., .05)), (tKEN+.05, (.35, 1.))], .2, 0, .05)
    k = 1-float(sg(t, tOLD-.02, tOLD+.12)); a = float(sg(t, t4-.30, t4+.15)); fl = float(sg(t, tKEN, tKEN+.4)); ts = 1+.16*gur(t, 6, 7.)
    if k > 0 or t < tOLD+.5:
        G = kara(); portre.priamos(G, 760, 700, 760, bakis=b, agiz=ag, kirp=max(O.zarf(t, tBZD+.85, .06, .02, .10), float(sg(t, tOLD-.22, tOLD-.06))), nefes=1.); isikla(G, t, .1-.4*fl, -.5, guc=1., altin=1.); al = np.clip(G[0].max(2)*14, 0, 1)[..., None]; F *= k; F += (G[0]*(np.array((.98, 1., 1.02), f32)*(1-fl)+np.array((.38, .66, 1.12), f32)*ts*fl)-F*al)*k
        sn = kara(); bs = O.gec(t, [(t4-1, (-1., 0.)), (tKEN-.1, (-.35, 1.))], .22, 0, .05); portre.sinon(sn, 1440, 690, 760, bakis=bs, kirp=max(O.zarf(t, tBZD+.70, .06, .02, .10), .35*float(sg(t, tKEN, tKEN+.2))), nefes=1.); al = np.clip(sn[0].max(2)*14, 0, 1)[..., None]; ks = 1-float(sg(t, tOLD+.10, tOLD+.42)); F *= 1-al*ks; F += sn[0]*(np.array((.42, .32, .28), f32)*(1-fl)+np.array((.12, .24, .46), f32)*ts*fl*(.35+.65*k))*ks
    F *= a; ser_koy(K, SERX, SERY+4*math.sin(t*.9), SERB, .01*math.sin(t*.8), a=1.); return K
KAMK = (662., 590., 1.66); GOV = (905., 668.)
def kumsal(t):
    """sabah: durgun deniz, sönen duman, uzakta küçük bir gövde. kamera yaklaşmaz"""
    a, b = el(t, 1.0, 21); k = (KAMK[0]+a/KAMK[2], KAMK[1]+b/KAMK[2], KAMK[2]); X, Y, z = k; K = levha('178r_z').ciz(k); dz = _deniz(KAMK); dalga(K, k, t, dz, 2.0, 120., .30); F, E = K; L = (F @ np.array([.114, .587, .299], f32))[..., None]
    F[:] = L+(F-L)*.72; F *= np.array((1.34, 1.24, 1.16), f32); F *= (1+.30*np.exp(-((uu-.55)/.75)**2-((vv+.75)/.55)**2))[..., None]                      # soğuk sabah ışığı denizden gelir
    F += (dz*(.05+.035*np.sin((yy/S)*.21+np.sin(xx/S*.013+t*.5)*2+t*1.1)))[..., None]*np.array((1., .95, .9), f32)
    koy(K, 's_govde', *GOV, k, .74, -.72, golge=.6, gx=6, gy=8, gb=7, ton=(1.38, 1.30, 1.24))
    F += (np.exp(-((yy/S-470)/120)**2)*(.10+.05*np.sin(xx/S*.004+t*.25+np.sin(yy/S*.02)*.8))*(1-.55*np.exp(-((uu+.75)/.35)**2)))[..., None]*np.array((1., .97, .93), f32)      # denizden gelen sis
    for i in range(5):                                 # kumda ince rüzgâr
        v = ((t*.10+i*.23) % 1); P = np.stack([np.linspace(-200+2300*v, 160+2300*v, 20), 700+i*62+7*np.sin(np.linspace(0, 5, 20)+t+i)], 1)*S; cizgi(F, P, 1.6*S, (.62, .66, .68), .22*math.sin(math.pi*v), uc=(.05, .05))
    return K
@functools.lru_cache(4)
def _deniz(k): X, Y, z = k; m = np.zeros((H, W), np.uint8); P = np.array([(500, 214), (1209, 214), (1209, 430), (1010, 452), (900, 442), (780, 400), (742, 360), (776, 330), (800, 300), (770, 262), (700, 236)], np.float64); cv2.fillPoly(m, [np.round(((P-(X, Y))*z*S+(W/2, H/2))*8).astype(np.int32)], 255, cv2.LINE_AA, 3); return cv2.GaussianBlur(m.astype(f32)/255, (0, 0), 3*S)
tDON5 = min(t5-.62, tDOK+3.1); tDN2 = tDON5+.55
def ad_kare(t):
    if t < tOLD+.2: return kral(t)
    g = float(sg(t, tGOV-.25, tGOV+.55))*(1-float(sg(t, tDON5-.55, tDON5+.10))); K = kumsal(t) if g > 0 else kara(); F, E = K; F *= g; E[..., 0] *= g
    if t < tDN2-.02:                                   # adlı şerit: harfleri dökülür, sonra kendi ekseninde döner
        u = kis((t-tDON5)/(tDN2-tDON5)); sx = max(.02, math.cos(u*math.pi/2)); q = kara(); ser_koy(q, SERX, SERY+4*math.sin(t*.9), SERB, .01*math.sin(t*.8), serit_dus(t) if t < tDON5-.05 else {i: (1., 0, 9000, 0) for i in range(1, 8)}) if u > 0 else None
        if u <= 0: ser_koy(K, SERX, SERY+4*math.sin(t*.9), SERB, .01*math.sin(t*.8), serit_dus(t))
        else: M = np.array([[sx, 0, SERX*S*(1-sx)], [0, 1, (420-SERY)*S*u*u*.55]], np.float64); F += cv2.warpAffine(q[0], M, (W, H))*(1-.45*u)
    else: bos(K, t)
    return K
# ---------- N05: boş şerit
BSC = .632                                             # boş şeridin ölçeği: 1752x361 parçanın yazı yeri 1108 px
def bos_yer(t):
    """x, y, sx, dönme: kenarından görünürken döner, yüzünü bize verir; sonra asılı durur; ip gıcırdayınca sallanır"""
    u = kis((t-tDN2)/1.25); s = 0.
    if t > tGIC: w = t-tGIC; s = .056*math.exp(-.46*w)*math.sin(2*math.pi*.56*w)*min(1., w*4)
    return 960-520*s, 540-118*(1-cik(u))+2.5*math.sin(t*.7), max(.02, math.sin(cik(u)*math.pi/2)), -.035*(1-cik(u))+.005*math.sin(t*.6)+s
def bos(K, t, a=1.):
    x, y, sx, r = bos_yer(t); koy(K, 's_serit_bos', x, y, (960., 540., 1.), sc=BSC*(1+.02*kis((t-t5)/8)), sx=sx, rot=r, a=a); F = K[0]; g = t*.35; F *= (.80+.10*sx+.12*np.exp(-((uu-1.3*math.sin(g))**2*2.2+(vv*1.6)**2)))[..., None]; return K
# ---------- N06: şerit atın kapağının aralığıymış
IK0, IK1 = (960., 829.0, 3.55), (960., 560., 1.10); AC0 = .318
def kam_son(t): return yol(t, [(tONU+.10, IK0), (tSUR-.10, IK1, io)])
@functools.lru_cache(1)
def serit_egri():
    """boş şeridin üst ve alt kenarı (kendi pikselinde, 2x): düzleştirmek için"""
    a = parca('s_serit_bos').d[0][1][..., 3]; X = np.arange(300, 3300, 30); q = [np.where(a[:, x] > 128)[0] for x in X]; return np.polyfit(X/3504, [v.min() for v in q], 6), np.polyfit(X/3504, [v.max() for v in q], 6)
def aralik(k, ac):
    KP = np.asarray(IC.KAPAK, np.float64); Q = np.asarray(IC._kanat(ac)[0], np.float64) if ac > .002 else KP; X, Y, z = k; return (np.array([KP[0], KP[1], Q[1], Q[0]])-(X, Y))*z*S+(W/2, H/2)
def isik_serit(F, t, P, e, renk, guc=1.):
    """aynı beyaz şerit: e 0'da asılı ad şeridi, 1'de kapağın aralığı (P). kenarları düzleşir, dokusu ışığa döner"""
    xc, yc, _, r = bos_yer(t); s_ = BSC*.5*(1+.02*kis((t-t5)/8))*S; xc *= S; yc *= S; A0, A1 = 30., 3442.; XL, XR = (xc+(A0-1800)*s_)*(1-e)+P[[0, 3], 0].mean()*e, (xc+(A1-1800)*s_)*(1-e)+P[[1, 2], 0].mean()*e; yt1, yb1 = P[0, 1], max(P[3, 1], P[0, 1]+1.6*S); pt, pb = serit_egri()
    y0, y1 = max(0, int(min(yt1, yc-150*S))-4), min(H, int(max(yb1, yc+150*S))+5); x0, x1 = max(0, int(XL)-4), min(W, int(XR)+5); X, Y = xx[y0:y1, x0:x1], yy[y0:y1, x0:x1]; u = (X-XL)/(XR-XL); sx = A0+u*(A1-A0); q = np.clip(sx[0]/3504, .02, .985); tp, bt = np.polyval(pt, q).astype(f32)[None], np.polyval(pb, q).astype(f32)[None]
    yt = (yc+(tp-476)*s_+(X[:1]-xc)*r)*(1-e)+yt1*e; yb = (yc+(bt-476)*s_+(X[:1]-xc)*r)*(1-e)+yb1*e; pay_ = .05*(1-e); v = (Y-yt)/(yb-yt); sy = tp+v*(bt-tp); R = parca('s_serit_bos').d[1 if S > .7 else 2][1]; f = 2. if S > .7 else 4.; o = cv2.remap(R, (sx/f).astype(f32), (sy/f).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT).astype(f32)/255
    ic_ = np.clip(np.minimum(X-XL, XR-X)+.5, 0, 1)*np.clip(np.minimum(Y-yt, yb-Y)+.5, 0, 1); al = o[..., 3]*(1-e)*((v > -pay_) & (v < 1+pay_))+ic_*e; c = o[..., :3]/np.maximum(o[..., 3:], .25); c = c*(1-.75*e)+np.array((1.02, 1.01, 1.), f32)*.75*e; c = c*renk*guc; al = al[..., None]; g = F[y0:y1, x0:x1]; g *= 1-al; g += c*al; return F
def son_kare(t):
    """şeridin beyazı kapağın aralığından giren ay ışığına döner; kapak kapanır, ışık çizgiye iner, içerideki gözler bize bakar; sürgü"""
    k = kam_son(t); e = float(sg(t, tONU-.04, tONU+.42)); v = kis((t-tONU-.22)/(tSUR-tONU-.22)); ac = AC0*(1-v**1.1)**1.30; ac = 0. if ac < .004 else ac; kap = t >= tSUR; ek = float(1-sg(t, tSUR+.34, tSUR+.46))
    F = IC.ic(t, olay=[(tONU-1, 'kapak'), (tALM-.05, 'biz')], isik=(.42 if not kap else .06)*float(sg(t, tONU+.35, tALM)), karanlik=float(1-.15*sg(t, tONU+.35, tALM+.1)*(not kap)), kam=k, kapak=ac, disari='gece', salla=0., pala=False, serit=.5, goz_isik=.60+.55*float(sg(t, tALM, tSUR-.2))); P = aralik(k, ac); sic = float(sg(v, .50, .97)); renk = np.array((1., 1., 1.), f32)*(1-sic)+np.array((.42, .74, 1.10), f32)*sic
    if not kap:
        q = P.mean(0)/S; en = (P[1, 0]-P[0, 0])/S; F += (np.exp(-((xx/S-q[0])/(en*.60))**2-((yy/S-q[1])/(24+70*(1-v)))**2)*.15*(1-.35*v))[..., None]*renk*e; isik_serit(F, t, P, e, renk*(1-e+e*(1+.15*v)) if False else renk, 1.+.10*e)
    else: F *= .92
    if e < 1: bg = kara()[0]; bg += 0; F *= (1-ek)*0+1
    return (F*ek, kara()[1]), k
# ---------- bitiş ekranı
TEPE = [(-60, 1010), (120, 968), (330, 925), (560, 893), (800, 880), (1040, 884), (1300, 905), (1560, 940), (1800, 985), (1990, 1022)]
@functools.lru_cache(1)
def _tepe():
    """önde koyu tepe: 166r meydanının çayırı, sırtında altın kenar"""
    P = egri(np.array(TEPE, np.float64), 200)*S; m = np.zeros((H, W), np.uint8); q = np.vstack([P, [(W+80, H+60), (-80, H+60)]]); cv2.fillPoly(m, [np.round(q*8).astype(np.int32)], 255, cv2.LINE_AA, 3); K = levha('166r_zs').ciz((410., 1100., 3.0)); return m.astype(f32)[..., None]/255, K[0], P
@functools.lru_cache(1)
def _ayli():
    """atın üstüne düşen ay ışığı: sağ üst aydınlık, sol alt mavi gölge (çarpan)"""
    M = kara(); x, y, sc = BAT; koy(M, 'l_at', x, y, (960., 540., 1.), sc, dolu=((1., 1., 1.), 1.)); m = np.clip(M[0][..., :1], 0, 1); g = sg((xx/S-700)/520*.75-(yy/S-560)/420*.5, -.55, .75)[..., None]; T = np.array((.80, .66, .56), f32)*(1-g)+np.array((1.0, .93, .87), f32)*g; return (1-m)+m*T
def bitis(t):
    k = ay.sigdir((597., 14., 1.63)); K = levha('166r_zs').ciz(k); koy(K, 'sK_yama', kam=k); ay.yildiz(K, k, t, bosluk=(700, -165, 80)); ay.ay(K, k, 716, -168, 50, t=t-tBIT); ay.yol(K, k, t, x=716, y=((1, 2, 1, 1), (1, 2, 1, 1)), n=(1, 1)); F, E = K; F *= np.array((.80, .74, .70), f32); m, T, P = _tepe(); F *= 1-m; F += T*np.array((.86, .74, .66), f32)*.62*m; E[..., 0] *= 1-m[..., 0]*.6; cizgi(F, P, 3.2*S, (.30, .56, .68), .9)
    BK = lambda: 0; kp = max(O.zarf(t, tBIT+c, .07, .05, .12) for c in (3.4, 6.9, 7.35, 10.2)); b = O.gec(t, [(tBIT, (0., 0.)), (tBIT+5.0, (-.8, .15)), (tBIT+8.3, (0., 0.))], .22, 0, .05)
    x, y, sc = BAT; g = parca('l_at'); kq = (960., 540., 1.); koy(K, 'l_at', x+6, y+6, kq, sc, dolu=((.02, .015, .012), 1.), a=.5, bul=9, sy=.98); at(K, kq, x, y, sc, bakis=b, kirp=kp, t=t); F *= _ayli(); return K, k
BAT = (944., 962., .455)
def kare(t, don=None):
    km = None
    if t < tIC: K, k = kapak_kare(t); km = kam_kapak; K = (K[0]*(1-float(sg(t, tIC-.13, tIC-.01))), K[1])
    elif t < tBIZ+.04: F, k = ic_kare(t); K = (F, None); km = kam_ic
    elif t < tKAP-.12: K, k = meydan(t); km = kam_in
    elif t < tTRU+.09: K, k = kapi_kare(t); km = kam_kapi
    elif t < tSEH+.02: K, k = bekci_uyan(t); km = kam_bek
    elif t < t3-.10: K, k = yanan(t); km = kam_yan
    elif t < t4-.30: K, k = eller(t); km = kam_el; isikla(K, t, .2, -.5, guc=.9, altin=.9, cam=.4)
    elif t < tONU-.04: K = ad_kare(t)
    elif t < tBIT: K, k = son_kare(t); km = kam_son
    else: K, k = bitis(t)
    if t3-.30 < t < t3+.4: K[0][:] = K[0]*(1-float(sg(t, t3-.24, t3-.11)) if t < t3-.10 else float(sg(t, t3-.10, t3+.30)))
    if t4-.8 < t < t4-.30: K[0][:] = K[0]*(1-float(sg(t, t4-.72, t4-.32)))
    F = K[0]; F = parla(F, .84, 16, .34)
    if km is not None: F = yolbul(F, km, t, 30, .5)
    if t >= tBIT: F = F*float(sg(t, tBIT, tBIT+1.3))
    return bitir(F, int(t*30))
BEKX = 423.
