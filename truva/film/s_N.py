"""N: Sonu. Müziksiz, yakınlaşmadan; en sonunda kapak bizim üstümüze kapanır.
N01 aralık kapak; karanlıktan parmaklar çıkar, kenarı tutar. N02 kapak kalkar; içerisi, "bizimkiler"; aralıktan aşağı; at karnından sırayla inerler; kapı içeriden açılır, ışık bekleyen ordunun yüzüne vurur; bekçi uyanır; K01'de sönen pencereler aynı sırayla bu kez alevle yanar.
N03 aynı kadraj, aynı ip: önce onun çözülen elleri, sonra Kassandra'nın bağlanan elleri. N04 kral, adının altında; ışığı kesilir, adı kalır; sabah, kumsal, uzakta gövde; harfler tek tek kuma düşer.
N05 karanlıkta boş şerit bize döner, ip gıcırdar. N06 şerit atın kapağının aralığıymış: biz içerideyiz; kapanır, sürgü. Bitiş: ay altında at."""
from s_K_gece import *
from s_K_gece import _r
from s_N_serit import *
from zaman import A, Z
import at_goz, sb_oynat as SB
from at import at, mizrak
import at_kapak as AK
try: import ic2 as IC
except ImportError: import ic as IC
T0 = Z['SAHNE']['N']; DUR = Z['DUR']; tBIT = DUR-12.
tPAR = min(A('N01@şu')-.03, A('N02@Kapak')-1.0); tIC = A('N02@Kapak')-.04; tACI = A('N02@açıldı')-.10; tBIZ = A('N02@bizimkiler'); tKON = tBIZ+.10; KON = (0., .31, .52, .93, 1.16); tKAP = A('N02@kapılarını'); tACT = A('N02@açtılar$')+.10; tTRU = A("N02@Truva'yı"); tUYK = A('N02@uykusunda'); tBAS = A('N02@bastılar'); tSEH = A('N02@Şehir'); tYAN = A('N02@yandı')      # KON: iniş sesleri (ses/muzik.py b_N)
t3 = A('N03'); tCOZ = A('N03@çözmüştü'); tKAS = A('N03@Kassandranın'); tBAG = A('N03@bağladı'); t4 = A('N04'); tBZD = A('N04@bizdensin'); tKEN = A('N04@kendi'); tOLD = A('N04@öldürüldü'); tGOV = A('N04@Gövdesini'); tISM = A('N04@isimsiz'); tDOK = A('N04$')+.55; t5 = A('N05'); tGIC = A('N05$')+1.35; t6 = A('N06'); tONU = A('N06@onu'); tALM = A('N06@almışsın'); tSUR = A('N06$')+.62      # sürgünün oturduğu an
# ---------- N01: kapak (gerçek levha). ilk kare M'nin son karesidir
def _mkam():
    try: import s_M; return s_M.kam_(T0), s_M.kapak_ac(T0-.001)
    except Exception as e: return (2002., 3043., 4.76), .33
_MK, _MA = _mkam(); GZ = (1919., 3112., 22.)       # karanlıktaki çift gözün yeri ve göz eni (levha birimi); sağ gözün bebeğine dalarız
def kam_kapak(t):
    x, y, z = yol(t, [(T0, _MK), (tIC-.40, (_MK[0]-6, _MK[1]+4, _MK[2]*1.04), io), (tIC, (GZ[0]+GZ[2]*.74, GZ[1], 44.), gir)]); a, b = el(t, 1.4*float(sg(t, T0, T0+.6)), 11); return x+a/z, y+b/z, z
def parmak(K, k, x, y, aci, u, boy=46., en=15., ic=(-1., 0.), tohum=0):
    """karanlıktan çıkıp kapağın kenarını kavrayan parmak (levha birimi). (x,y): kenar; aci: kapağın üstüne doğru; ic: karanlığın yönü. İçeride kalan kısmı karanlıkta erir"""
    if u <= 0: return
    F, E = K; X, Y, z = k; q = z*S; c, s = math.cos(aci), math.sin(aci); nx, ny = -s, c; L = boy*min(1.12, max(.05, u)); kv = .16*L      # kv: boğumdan bükülme
    P = egri([(x-c*30, y-s*30-2), (x-c*4, y-s*4-1.5), (x+c*L*.36-nx*kv*.5, y+s*L*.36-ny*kv*.5), (x+c*L*.72-nx*kv*.10, y+s*L*.72-ny*kv*.10), (x+c*L+nx*kv*.55, y+s*L+ny*kv*.55)], 48); Q = (P-(X, Y))*q+(W/2, H/2); n_ = len(Q); v = np.linspace(0, 1, n_)
    w = en*q*(1.0-.20*v+.07*np.exp(-((v-.52)/.05)**2)+.05*np.exp(-((v-.80)/.05)**2)); pay = int(w.max()*1.2)+8; x0, y0, x1, y1 = max(0, int(Q[:, 0].min())-pay), max(0, int(Q[:, 1].min())-pay), min(W, int(Q[:, 0].max())+pay), min(H, int(Q[:, 1].max())+pay)
    if x1-x0 < 3 or y1-y0 < 3: return
    g = np.gradient(Q, axis=0); g /= np.maximum(np.linalg.norm(g, axis=1, keepdims=True), 1e-6); N = np.stack([-g[:, 1], g[:, 0]], 1); T = F.copy()
    r_ = np.random.default_rng(tohum+11); dal = 1+.035*np.sin(v*21+tohum*2.1)+.02*np.sin(v*47+tohum)      # elde çekilmiş kontur: kalınlığı oynar
    cizgi(F, Q+N*.35*q, w*dal+2.1*q, (.075, .06, .07), golge=.45); cizgi(F, Q, w, (.46, .44, .47)); cizgi(F, Q-N*w[:, None]*.09, w*.80, (.605, .59, .61), 1.); cizgi(F, (Q-N*w[:, None]*.19)[4:-3], (w*.46)[4:-3], (.715, .705, .715), .95, uc=(.2, .2)); cizgi(F, (Q-N*w[:, None]*.27)[14:-9], (w*.15)[14:-9], (.80, .79, .795), .8, uc=(.05, .05))
    for vv_ in np.linspace(.26, .97, 15):              # alt yanda grizay taraması
        i = min(n_-2, int((vv_+r_.normal()*.012)*(n_-1))); e = Q[i]; m = N[i]*w[i]*.5; l = .30+.45*r_.random(); cizgi(F, np.array([e+m*.94, e+m*(.94-l*.5)-g[i]*w[i]*.05, e+m*(.94-l)-g[i]*w[i]*.13]), max(.7, (.42+.25*r_.random())*q), (.15, .13, .15), .72, uc=(1., .1))
    for vv_, sg_ in ((.485, .8), (.515, 1.), (.545, .7), (.78, .8), (.80, .6)):      # boğum kırışıkları
        i = int(vv_*(n_-1)); e = Q[i]; m = N[i]*w[i]*.5; k_ = r_.normal()*.08; cizgi(F, np.array([e-m*(.80+k_), e-m*.25+g[i]*w[i]*.06, e+m*(.20+k_)]), max(.7, .55*q), (.15, .125, .145), .8*sg_, uc=(.15, .1))
    i = n_-3; e = Q[i]-g[i]*w[i]*.30-N[i]*w[i]*.05; t_ = lambda a_, b_: np.array([e-g[i]*w[i]*a_, e, e+g[i]*w[i]*b_]); cizgi(F, t_(.23, .24), w[i]*.56, (.17, .14, .165)); cizgi(F, t_(.23, .24), w[i]*.56-1.05*q, (.655, .635, .665)); cizgi(F, t_(.20, .12)-N[i]*w[i]*.10, w[i]*.12, (.80, .79, .80), .85); cizgi(F, t_(.24, -.12)+N[i]*w[i]*.03, w[i]*.30, (.55, .53, .56), .5)      # tırnak: ten renginin bir ton koyusu
    sl = (slice(y0, y1), slice(x0, x1)); d = ((xx[sl]-W/2)/q+X-x)*ic[0]+((yy[sl]-H/2)/q+Y-y)*ic[1]; m = (1-sg(d, 1., 19.))[..., None]**1.7; F[sl] = F[sl]*m+T[sl]*(1-m); E[..., 0][sl] *= .3
TIK = (A('N01')-.03, A('N01')+.15); _r2 = np.random.default_rng(4).random(len(PEN))
def tik(t): return sum(g*math.exp(-9*w)*math.sin(2*math.pi*3.3*w) for w, g in ((t-TIK[0], .085), (t-TIK[1], .13)) if w > 0)
def kapak_kare(t):
    """aralık kapak. "Sonu": içeriden iki kez dürtülür, tozu dökülür. "şu": dört parmak tek tek çıkar, kenarı tutar, kapağı kendine çeker; altlarında bir çift göz açılır, önce dışarıyı yoklar, sonra bize bakar"""
    k = kam_kapak(t); K = levha('levha').ciz(k); it = float(sg(t, tIC-.34, tIC-.02)); ac = _MA+tik(t)-.035*float(sg(t, tPAR+.44, tPAR+.56))*(1-it)+.07*it+.010*math.sin(t*31)*float(sg(t, tPAR+.45, tPAR+.6))*(1-it); gz = float(sg(t, tPAR+.34, tPAR+.46)); b = O.gec(t, [(T0, (.95, -.55)), (tPAR+.62, (0., .05))], .11, 0, .05)
    at(K, k, bakis=at_goz.BIZ, ac=ac, gozler=0., t=t); mizrak(K, k); X, Y, z = k; cift(K[0], (GZ[0]-X)*z+960, (GZ[1]-Y)*z+540, GZ[2]*z, .04, b, max(1-gz, O.zarf(t, tPAR+.80, .05, .02, .07)), a=.93) if gz > 0 else None; q = AK.acik(ac)[0]; A_, B_ = np.array(q[0]), np.array(q[3]); d = B_-A_; n = np.array((-d[1], d[0])); n = n/np.linalg.norm(n)*(1 if -d[1] < 0 else -1)
    for i in range(9):                                 # dürtülünce kenardan kıymık dökülür
        w = t-TIK[i % 2]-.02-.02*i; r1, r2 = _r2[i], _r2[i+9]
        if 0 < w < .55: c = A_+d*(.25+.7*r1)+n*3+np.array((-(10+26*r2)*w, -20*w+330*w*w)); c = (c-(X, Y))*z*S+(W/2, H/2); g = np.array((math.cos(9*w+i), math.sin(9*w+i)))*(3+4*r2)*S; cizgi(K[0], np.array([c-g, c, c+g]), (2.2+1.6*r1)*S, (.50, .66, .76), .9*(1-w/.55), uc=(.4, .4))
    for i, v in enumerate((.36, .50, .63, .755)): p = A_+d*v; u = O.vur(t, tPAR+(.0, .10, .19, .29)[i], .13, 0, .12); parmak(K, k, p[0], p[1], math.atan2(-.24, 1.)+(i-1.5)*.07, u, 43-4*abs(i-1.2), 14.5, tuple(n), i)
    isikla(K, t, .5*math.sin(t*.7), -.5, guc=.95, altin=.55, cam=.55); return K, k
# ---------- N02a: içerisi. kapak açılır, ışık yüzlere vurur
def kam_ic(t): x, y, z = yol(t, [(tIC-.02, (960, 640, 1.55)), (tIC+.50, (961, 556, 1.10), cik), (tBIZ-.16, (962, 564, 1.17), io), (tBIZ+.05, (962, 880, 15.), gir)]); a, b = el(t, 2.4, 4); return x+a/z, y+b/z, z
def ic_kare(t):
    k = kam_ic(t); ac = .22+.78*float(sg(t, tACI-.12, tACI+.62)); F = IC.ic(t, olay=[(tIC-1, 'kapak'), (tACI+.52, 'biz')], isik=1., karanlik=float(1-sg(t, tIC-.02, tIC+.16))*.95, kam=k, kapak=ac, disari='gece', salla=0.); return F, k
# ---------- N02b: meydan, inenler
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
    k = kam_in(t); K = zemin(k); koy(K, 'g_at_acik', kam=k, golge=.45); inen(K, k, t); ordu(K, k, 0., t) if k[0]+960/k[2] > 735 else None; u_ = float(sg(t, tKAP-.50, tKAP-.14)); isik(K[0], k, [(700, 1100, 150, .45*(1-u_))], .84-.20*u_); return K, k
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
def ordu(K, k, s, t):
    """bekleyen ordu: beş ayrı yüz. karanlıkta her biri başka yere bakar, biri ayakta uyur; ışık vurunca sırayla kapıya döner, kısar, kırpar"""
    X, Y, z = k; dx, dy = 52-120*s, 4-30*s+1.6*math.sin(t*9)*s; koy(K, 'sN_askerler', 1010+dx, 1419+dy, k, 1., golge=.35)
    if z < 2.3 or z > 5: return
    a = tKAP-.05; G = parca('sN_askerler').j['goz']; TEN = ((.66, .73, .82), (.80, .79, .82), (.61, .67, .78), (.72, .72, .76), (.70, .75, .82))
    for i, (L, isk, krp) in enumerate((                # bakış, ışığın vurduğu an, kırpmalar
        ([(a-9, (-.75, .55)), (a+.42, (-1., -.15))], a+.42, (a+.16, a+.98)),
        ([(a-9, (1., .05)), (a+.62, (-1., .1))], a+.60, (a+.34, a+1.28)),
        ([(a-9, (-.1, -1.)), (a+.55, (-.95, .55))], a+.55, (a+.88,)),
        ([(a-9, (-.6, .8)), (a+.86, (-1., 0.))], a+.70, (a+1.08, a+1.24)),
        ([(a-9, (1., -.35)), (a+.30, (.85, .5)), (tACT-.12, (-1., .2))], a+.90, (a+.52, tACT+.18)))):
        b = O.gec(t, L, .10, 0, .05); kp = max([O.zarf(t, q, .05, .02, .07) for q in krp]+[.42*O.zarf(t, isk, .06, .16, .22)]); kp = max(kp, 1-float(sg(t, a+.62, a+.70))) if i == 3 else kp      # dördüncü ayakta uyuyordu
        for n in (0, 1): x, y, en = G[2*i+n]; goz(K, (x+dx-X)*z+960, (y+dy-Y)*z+540, en*1.34*z, b, kp, rot=.03, acik=.60 if i != 3 else .46, ustkapak=TEN[i], ak=(.94, .94, .95), cizgi_=1.15)
def kapi_kare(t):
    """dışarıda karanlıkta bekleyen ordu; kapı içeriden açılır, aralıktan taşan ışık miğferleri tek tek yakalar; açanın elinde anahtar"""
    k = kam_kapi(t); X, Y, z = k; K = zemin(k); m = kemer_maske(k); u = kis((t-tKAP+.10)/(tACT-tKAP+.10)); ac = .04*float(sg(t, tKAP-.10, tKAP))+.96*u**1.6; g = float(sg(ac, .0, .55)); fl = 1+.12*gur(t, 5, 6.); F, E = K
    koy(K, 'sN_kemer', kam=k); G = levha('166r_z').ciz((X-235, Y-70, z))[0]*(np.array((.30, .62, 1.05), f32)*1.75*fl); F[:] = F*(1-m[..., None])+(G*.8+F*.2)*m[..., None]; F0 = F.copy(); gs = .80; gx = 722+30*ac; gy = 1395+1.5*math.sin(t*7)*(ac < .95); koy(K, 'g_genc', gx, gy, k, gs, ton=(.72, .92, 1.10)); ux, uy = gx+18*gs, gy-149*gs; rt = -.08+.05*math.sin(t*3); koy(K, 'g_mesale', ux, uy, k, gs, rot=rt, ton=(.8, .95, 1.1)); fu = ates.uc(ux, uy, rt, gs); alevli(K, k, *fu, t, 30, 1.); F *= m[..., None]; F += F0*(1-m[..., None])
    kapi_kanat(K, k, kis(ac, 0, 1.03)); s = float(sg(t, tACT-.05, tTRU+.3)); L = 1-float(sg(t, tKAP-.3, tKAP+.2))
    ordu(K, k, s, t)
    isik(F, k, [(775-30*ac, 1330, 70+95*g, 1.45*g*fl), (905, 1290, 60+90*g, .75*g*fl)], .64-.10*g); return K, k
# ---------- N02d: bekçi uyanır
def kam_bek(t): x, y, z = yol(t, [(tTRU+.08, (470, 1130, 3.7)), (tTRU+.32, (456, 1112, 4.7), cik), (tBAS+.1, (452, 1108, 5.0), io), (tSEH-.26, (450, 1108, 5.1), io), (tSEH+.10, (560, 800, 1.7), git)]); a, b = el(t, 1.8, 12); return ay.sigdir((x+a/z, y+b/z, z))
def bekci_uyan(t):
    """K01'deki kadraj: önce gölgeler geçer üstünden, sonra gözü açılır, başı kalkar; zırhlılar önünü kapatır"""
    k = kam_bek(t); X, Y, z = k; K = zemin(k); koy(K, 'g_at_acik', kam=k, golge=.45); a = tUYK+.26; w = O.vur(t, a, .20, 0, .14); kr = 1-float(sg(t, a-.06, a+.04)); bekci(K, k, t, BEKX, 1262, egil=.105-.11*w, bas=.23-.40*w, kirp=kr); g = float(sg(t, tTRU+.05, tUYK+.35)); fl = 1+.12*gur(t, 5, 6.)
    isik(K[0], k, [(640-60*g, 1110, 190, 1.25*g*fl)], .72)
    for i, ad in enumerate(('g_kral_2', 'g_kral_5', 'g_inen', 'g_kral_3', 'g_kral_5', 'g_inen', 'g_kral_2')):      # önden koşan zırhlılar: iri, bulanık, koyu; önce tek tük, sonra sık
        s0 = tTRU+.30+(0., .62, 1.02, 1.22, 1.40, 1.56, 1.70)[i]; v = (t-s0)/.55
        if 0 < v < 1: x = X+(1.35-2.7*v)*200; koy(K, ad, x, Y+262+12*abs(math.sin(v*13)), k, 2.0, rot=-.10+.05*math.sin(v*13), ayna=ad in ('g_kral_2', 'g_kral_3'), bul=4., ton=(.26, .30, .38))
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
def ser_yer(t): u = io((t-tOLD-.28)/max(.5, tGOV+.30-tOLD-.28)); return 800-262*u, 250-18*u, 880-290*u       # şeridin ekrandaki yeri ve eni (1080p): kralın üstünden kumsala, gövdenin ardından gider
tKUM = A('N04@kumsalda'); tBSZ = A('N04@Başsız')
def ser_rot(t): return .01*math.sin(t*.8)+.085*O.vur(t, tBSZ+.05, .26, 0, .45)      # "Başsız": şeridin bir ucu düşer
def ser_koy(K, t, dus=None): x, y, en = ser_yer(t); SB.ad_seridi(K, KAM1, x, y+4*math.sin(t*.9), en/96., ser_rot(t), dus)
DUSS = {6: (0., 772, 884, -.4), 5: (.30, 1030, 888, .42), 3: (.62, 520, 850, -.7), 2: (.92, 408, 900, .5), 7: (1.22, 1160, 872, -.55), 4: (1.62, 642, 902, -1.25), 1: (2.15, 290, 852, .8)}
def serit_dus(t): return {i: (float(kis((t-tDOK-a)/.62)), x, y-20*math.exp(-9*max(0, t-tDOK-a-.62))*abs(math.sin(13*max(0, t-tDOK-a-.62))), r) for i, (a, x, y, r) in DUSS.items() if t > tDOK+a}
def harfler(K, t, D, sol=1.):
    """"isimsiz": harfler yerinde gevşer, titrer; sonra tek tek düşer: iner, irileşir, siyahtan parlak altına döner, konunca bir kez seker. sol: yerdekilerin görünürlüğü"""
    X, Y, en = ser_yer(t); Y += 4*math.sin(t*.9); s = parca('s_serit_priamvs'); sc = en/96.; rt = ser_rot(t); c, n = math.cos(rt), math.sin(rt); g = float(sg(t, tISM, tISM+.6))
    for i in range(1, 8):
        u, xs, ys, rs = D.get(i, (0., 0., 0., 0.)); p = parca(f's_harf_{i}'); dx, dy = (p.mil[0]-s.mil[0])*sc, (p.mil[1]-s.mil[1])*sc; hx, hy = X+dx*c-dy*n, Y+dx*n+dy*c+9*g*abs(math.sin(t*4.6+i*1.3)); j = rt+g*.24*math.sin(t*(6.5+i*.6)+i*2.1)
        if u <= 0: koy(K, p, hx, hy, KAM1, sc, j)
        else: koy(K, p, hx+(xs-hx)*u, hy+(ys-hy)*u*u, KAM1, sc*(1+.55*u), j+(rs-j)*u, golge=.95*min(1, u*3)*sol, gx=4, gy=7, gb=5, a=sol if u >= 1 else 1., dolu=((.62, .88, 1.04), float(sg(u, .03, .5))))
YOK = lambda D: {i: (1., 0, 9000, 0) for i in D}
def kral(t):
    """F12'deki iki yüz: kral bana bakar, "bizdensin" der (ses yok, hatıra); ateşin rengi vurur, ışığı kesilir. ben gözümü indiririm"""
    K = kara(); F, E = K; F[:] = np.array((.10, .045, .03), f32)*(1-.45*np.clip(uu**2*.5+vv**2*.6, 0, 1))[..., None]; ag = max(O.zarf(t, tBZD+.02, .05, .05, .08), O.zarf(t, tBZD+.22, .05, .05, .08), O.zarf(t, tBZD+.42, .05, .05, .12))*.36; b = O.gec(t, [(t4-1, (1., .05)), (tKEN+.05, (.35, 1.))], .2, 0, .05)
    k = 1-float(sg(t, tOLD-.02, tOLD+.12)); a = float(sg(t, t4-.30, t4+.15)); fl = float(sg(t, tKEN, tKEN+.4)); ts = 1+.16*gur(t, 6, 7.)
    if k > 0 or t < tOLD+.5:
        G = kara(); portre.priamos(G, 760, 700, 760, bakis=b, agiz=ag, kirp=max(O.zarf(t, tBZD+.85, .06, .02, .10), float(sg(t, tOLD-.22, tOLD-.06))), nefes=1.); isikla(G, t, .1-.4*fl, -.5, guc=1., altin=1.); al = np.clip(G[0].max(2)*14, 0, 1)[..., None]; F *= k; F += (G[0]*(np.array((.98, 1., 1.02), f32)*(1-fl)+np.array((.38, .66, 1.12), f32)*ts*fl)-F*al)*k
        sn = kara(); bs = O.gec(t, [(t4-1, (-1., 0.)), (tKEN-.1, (-.35, 1.))], .22, 0, .05); portre.sinon(sn, 1440, 690, 760, bakis=bs, kirp=max(O.zarf(t, tBZD+.70, .06, .02, .10), .35*float(sg(t, tKEN, tKEN+.2))), nefes=1.); al = np.clip(sn[0].max(2)*14, 0, 1)[..., None]; ks = 1-float(sg(t, tOLD+.10, tOLD+.42)); F *= 1-al*ks; F += sn[0]*(np.array((.42, .32, .28), f32)*(1-fl)+np.array((.12, .24, .46), f32)*ts*fl*(.35+.65*k))*ks
    F *= a; ser_koy(K, t); return K
KAMK = (852., 420., 2.7); GOV = (905., 467., .92); KIYI = [(860, 324), (800, 369), (764, 398), (751, 414.5), (782, 429), (836, 438), (909, 443.6), (981, 447), (1036, 449)]
KIYI_Y = np.array([(-.03, .02), (-.1, .06), (-.55, .15), (-1., .35), (-.8, .85), (-.35, 1.), (0., 1.), (0., .8), (0., .3)])      # dalganın karaya yürüdüğü yön
def kumsal(t):
    """sabah: K02'de kara gemilerin süzüldüğü koy, şimdi boş. gövde kıyıda; dalga gelir gider. kamera yaklaşmaz"""
    a, b = el(t, 1.0, 21); X, Y, z = k = (KAMK[0]+a/KAMK[2], KAMK[1]+b/KAMK[2], KAMK[2]); K = levha('178r_z').ciz(k); dz = _deniz(KAMK); dalga(K, k, t, dz, 1.3, 90., .30); F, E = K; L = (F @ np.array([.114, .587, .299], f32))[..., None]
    F[:] = L+(F-L)*.74; F *= np.array((1.30, 1.22, 1.16), f32); F += (dz*(.04+.035*np.sin((yy/S)*.17+np.sin(xx/S*.011+t*.5)*2+t*1.1)))[..., None]*np.array((1., .95, .9), f32); wx, wy = (xx-W/2)/(z*S)+X, (yy-H/2)/(z*S)+Y
    F *= (1+.75*np.exp(-((wx-905)/150)**2-((wy-492)/46)**2)*(1-dz)-.50*np.exp(-((yy/S-892)/78)**2))[..., None]                      # gövdenin çevresindeki ıslak kum ışığı tutar; harflerin düşeceği yer koyu
    vur_ = float(zrf(t, tKUM+.05, .95, .15, 1.9)); hat = lambda o, v=0.: egri(np.array(KIYI, np.float64)+np.array((.75, -1.))*o*np.linspace(1., .55, len(KIYI))[:, None]+KIYI_Y*v, 90)
    if vur_ > .01: m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(((np.vstack([hat(3.), hat(0., 30*vur_)[::-1]])-(X, Y))*z*S+(W/2, H/2))*8).astype(np.int32)], 255, cv2.LINE_AA, 3); F += (cv2.GaussianBlur(m.astype(f32)/255, (0, 0), 3*S)*.24*vur_)[..., None]*np.array((1.05, .98, .92), f32)      # "bıraktılar": bir dalga gövdenin altına kadar gelir, çekilir
    for j in range(4):                                 # kıyıya vuran köpük: gelir, çekilir
        P = hat(1.5+5.5*j+3.4*math.sin(t*1.25-j*.85), 30*vur_*(1-.30*j)); P = P+np.stack([0*P[:, 0], (.9+.8*vur_)*np.sin(np.linspace(0, 26, len(P))+t*1.6+j*2)], 1); cizgi(F, (P-(X, Y))*z*S+(W/2, H/2), (2.6-.4*j+2.*vur_*(j == 0))*S, (.93, .92, .92), .62-.13*j+.25*vur_*(j == 0), uc=(.1, .1))
    koy(K, 's_govde', GOV[0]+.5, GOV[1]-1.1, k, GOV[2], -.72, dolu=((1.02, 1.0, .98), 1.), a=.75, golge=.7, gx=5, gy=9, gb=8); koy(K, 's_govde', GOV[0], GOV[1], k, GOV[2], -.72, ton=(1.42, 1.34, 1.30))
    F += (np.exp(-((yy/S-300)/120)**2)*(.09+.05*np.sin(xx/S*.004+t*.25+np.sin(yy/S*.02)*.8)))[..., None]*np.array((1., .97, .93), f32)      # denizden gelen sis
    return K
@functools.lru_cache(4)
def _deniz(k): X, Y, z = k; m = np.zeros((H, W), np.uint8); P = np.array(KIYI+[(1012, 440), (1000, 396), (1002, 350), (1040, 286), (1064, 261), (1090, 330), (1110, 364), (1250, 440), (1250, 214), (780, 214), (850, 262), (872, 300)], np.float64); cv2.fillPoly(m, [np.round(((P-(X, Y))*z*S+(W/2, H/2))*8).astype(np.int32)], 255, cv2.LINE_AA, 3); return cv2.GaussianBlur(m.astype(f32)/255, (0, 0), 2.5*S)
def ad_kare(t):
    if t < tOLD+.2: return kral(t)
    g = float(sg(t, tGOV-.25, tGOV+.55))*(1-float(sg(t, tDON5-.55, tDON5+.10))); K = kumsal(t) if g > 0 else kara(); F, E = K; F *= g; E[..., 0] *= g
    if t >= tDN2-.02: return bos(K, t)
    u = kis((t-tDON5)/(tDN2-tDON5))                    # adlı şerit: harfleri dökülür, sonra kendi ekseninde döner
    if u <= 0:                                         # yerdeki harfler kumla birlikte kararır, şerit kalır
        sol = 1-float(sg(t, tDON5-.50, tDON5-.04)); F *= sol
        if t < tISM: ser_koy(K, t)
        else: ser_koy(K, t, YOK(range(1, 8))); harfler(K, t, serit_dus(t), sol)
    else: q = kara(); ser_koy(q, t, YOK(range(1, 8))); x, y, _ = ser_yer(t); y += 4*math.sin(t*.9); v = io(u); b = 1+.45*u; sx = max(.02, math.cos(u*math.pi/2))*b; F += cv2.warpAffine(q[0], np.array([[sx, 0, (x+(960-x)*v-x*sx)*S], [0, b, (y+(422-y)*v-y*b)*S]], np.float64), (W, H))*(1-.45*u)
    return K
# ---------- N06: şerit atın kapağının aralığıymış
IK0, IK1 = (960., 829.0, 3.55), (960., 560., 1.10); AC0 = .318
def kam_son(t): return yol(t, [(tONU+.10, IK0), (tSUR-.10, IK1, io)])
def aralik(k, ac):
    KP = np.asarray(IC.KAPAK, np.float64); Q = np.asarray(IC._kanat(ac)[0], np.float64) if ac > .002 else KP; X, Y, z = k; return (np.array([KP[0], KP[1], Q[1], Q[0]])-(X, Y))*z*S+(W/2, H/2)
def son_kare(t):
    """şeridin beyazı kapağın aralığından giren ay ışığına döner; kapak kapanır, ışık çizgiye iner, içerideki gözler bize bakar; sürgü"""
    k = kam_son(t); e = float(sg(t, tONU-.04, tONU+.42)); v = kis((t-tONU-.22)/(tSUR-tONU-.22)); ac = AC0*(1-v**1.1)**1.30; ac = 0. if ac < .004 else ac; kap = t >= tSUR; ek = float(1-sg(t, tSUR+.34, tSUR+.46))
    F = IC.ic(t, olay=[(tONU-1, 'kapak'), (tALM-.05, 'biz')], isik=(.42 if not kap else .06)*float(sg(t, tONU+.35, tALM)), karanlik=float(1-.15*sg(t, tONU+.35, tALM+.1)*(not kap)), kam=k, kapak=ac, disari='gece', salla=0., pala=False, serit=.5, goz_isik=.60+.55*float(sg(t, tALM, tSUR-.2))); P = aralik(k, ac); sic = float(sg(v, .50, .97)); renk = np.array((1., 1., 1.), f32)*(1-sic)+np.array((.42, .74, 1.10), f32)*sic
    if not kap:
        q = P.mean(0)/S; en = (P[1, 0]-P[0, 0])/S; F += (np.exp(-((xx/S-q[0])/(en*.60))**2-((yy/S-q[1])/(24+70*(1-v)))**2)*.15*(1-.35*v))[..., None]*renk*e; KF = (F, kara()[1]); ipler(KF, t, (1-e)**2); isik_serit(F, t, P, e, renk, 1.+.10*e); dugum(KF, t, (1-e)**2)
    else: F *= .92
    return (F*ek, kara()[1]), k
# ---------- bitiş ekranı
TEPE = [(-60, 1010), (120, 968), (330, 925), (560, 893), (800, 880), (1040, 884), (1300, 905), (1560, 940), (1800, 985), (1990, 1022)]
@functools.lru_cache(1)
def _tepe():
    """önde koyu tepe: 166r meydanının çayırı, sırtında altın kenar"""
    P = egri(np.array(TEPE, np.float64), 200)*S; m = np.zeros((H, W), np.uint8); q = np.vstack([P, [(W+80, H+60), (-80, H+60)]]); cv2.fillPoly(m, [np.round(q*8).astype(np.int32)], 255, cv2.LINE_AA, 3); K = levha('166r_zs').ciz((352., 1100., 3.4)); return m.astype(f32)[..., None]/255, K[0], P
@functools.lru_cache(1)
def _ayli():
    """atın üstüne düşen ay ışığı: sağ üst aydınlık, sol alt mavi gölge (çarpan)"""
    M = kara(); x, y, sc = BAT; koy(M, 'l_at', x, y, (960., 540., 1.), sc, dolu=((1., 1., 1.), 1.)); m = np.clip(M[0][..., :1], 0, 1); g = sg((xx/S-700)/520*.75-(yy/S-560)/420*.5, -.55, .75)[..., None]; T = np.array((.80, .66, .56), f32)*(1-g)+np.array((1.0, .93, .87), f32)*g; return (1-m)+m*T
@functools.lru_cache(1)
def _manzara(k):
    """bitişin göğü ve kıyısı. limandaki kubbeli kule silinir (küçük boyda başka şey okunuyor): deniz aynalanır, kara şeridi uzatılır"""
    K = levha('166r_zs').ciz(k); koy(K, 'sK_yama', kam=k); F = K[0]; p = lambda v: int(round(v*S))
    def yama(x0, y0, x1, y1, A, ky=6):                 # A: aynı boyda kaynak, kenarı yumuşar
        h_, w_ = y1-y0, x1-x0; m = np.zeros((h_, w_), f32); q = max(1, p(ky)); m[q:-q, q:-q] = 1; m = cv2.GaussianBlur(m, (0, 0), q*.5)[..., None]; F[y0:y1, x0:x1] = F[y0:y1, x0:x1]*(1-m)+A*m
    x0, x1, y0, y1 = p(1322), p(1630), p(789), p(952); w_ = min(x1-x0, W-x1); yama(x1-w_, y0, x1, y1, F[y0:y1, x1:x1+w_][:, ::-1].copy()); a, b, u = p(1490), p(1628), p(122); yama(a, p(742), b, p(797), F[p(735):p(735)+p(797)-p(742), a-u:b-u].copy(), 4)
    return F.copy(), K[1].copy()
def bitis(t):
    k = ay.sigdir((597., 14., 1.63)); K = tuple(q.copy() for q in _manzara(k)); ay.yildiz(K, k, t, bosluk=(700, -165, 80)); ay.ay(K, k, 716, -168, 50, t=t-tBIT); ay.yol(K, k, t, x=716, y=((1, 2, 1, 1), (1, 2, 1, 1)), n=(1, 1)); F, E = K; F *= np.array((.80, .74, .70), f32); m, T, P = _tepe(); F *= 1-m; F += T*np.array((.86, .74, .66), f32)*.62*m; E[..., 0] *= 1-m[..., 0]*.6; cizgi(F, P, 3.2*S, (.30, .56, .68), .9)
    kp = max(O.zarf(t, tBIT+c, .07, .05, .12) for c in (3.4, 6.9, 7.35, 10.2)); b = O.gec(t, [(tBIT, (0., 0.)), (tBIT+5.0, (-.8, .15)), (tBIT+8.3, (0., 0.))], .22, 0, .05)
    x, y, sc = BAT; kq = (960., 540., 1.); koy(K, 'l_at', x+6, y+6, kq, sc, dolu=((.02, .015, .012), 1.), a=.5, bul=9, sy=.98); ac = .17*(1-O.zarf(t, tBIT+6.95, .10, 1.3, .8)); at(K, kq, x, y, sc, bakis=b, kirp=kp, ac=ac, t=t); F *= _ayli()
    return K, k      # kapak hâlâ bir parmak aralık; at ikinci kez kırpınca kapanır, sonra yine aralanır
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
