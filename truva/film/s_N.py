"""N: Sonu. Müziksiz, yakınlaşmadan; en sonunda kapak bizim üstümüze kapanır.
N01-N02 baskın ve yangın (s_N_baskin.py). N03 aynı kadraj, aynı ip: önce onun çözülen elleri, sonra Kassandra'nın bağlanan elleri. N04 kral, adı, kıyı (s_N_son.py). N05-N06 adı dökülmüş şerit (s_N_serit.py); şerit atın kapağının aralığıymış: biz içerideyiz; kapanır, sürgü. Bitiş: ay altında at.
Sesin okuduğu an adları (ses/muzik.py): TIK tPAR tACI tKON KON tKAP tACT tSEH tYAN tCOZ tBAG tOLD tDOK DUSS tKUM tBSZ tGIC tONU tSUR. Adı değiştirme, anı değiştir."""
from s_N_gece import *
from s_N_gece import _r
import el_oyna as EO
from zaman import A, Z
T0 = Z['SAHNE']['N']; DUR = Z['DUR']; tBIT = DUR-12.
tPAR = min(A('N01@şu')-.03, A('N02@Kapak')-1.0); tIC = A('N02@Kapak')-.04; tACI = A('N02@açıldı')-.10; tBIZ = A('N02@bizimkiler'); tKON = tBIZ+.10; KON = (0., .62); tKAP = A('N02@kapılarını'); tACT = A('N02@açtılar')+.25; tAKIN = A('N02@açtılar')-.08; tTRU = A("N02@Truva'yı"); tUYK = A('N02@uykusunda'); tBAS = A('N02@bastılar'); tSEH = A('N02@Şehir'); tYAN = A('N02@yandı')      # KON: yere basanlar; tACT: parmaklık tepeye dayanır; tAKIN: ordu yürür
tGOL = tBAS; tUYAN = A('N02@bastılar$')-.14; tKULE = tYAN+.95      # yüze düşen gölge, açılan göz, çöken kule
t3 = A('N03'); tCOZ = A('N03@çözmüştü'); tKAS = A('N03@Kassandranın'); tBAG = A('N03@bağladı'); t4 = A('N04'); tBZD = A('N04@bizdensin'); tKEN = A('N04@kendi'); tOLD = A('N04@öldürüldü'); tGOV = A('N04@Gövdesini'); tISM = A('N04@isimsiz'); tDOK = A('N04$')+.55; t5 = A('N05'); tGIC = A('N05$')+1.35; t6 = A('N06'); tONU = A('N06@onu'); tALM = A('N06@almışsın'); tSUR = A('N06$')+.62      # sürgünün oturduğu an
tCAT = A('N04@sunağında')+.10; tPUL = tOLD+.02; tASA = tPUL+.66; tSARIK = tPUL+.80      # kralın minesinde ilk çatlak, ilk pul; asanın ve sarığın taşa vuruşu
tKUM = A('N04@kumsalda'); tBSZ = A('N04@Başsız'); tDON5 = min(t5-.62, tDOK+3.1)      # dalga; şeridin ucu düşer; şerit bize yaklaşır
DUSS = {6: (0., 1262, 836, -.4), 5: (.30, 1140, 848, .42), 3: (.62, 936, 842, -.7), 2: (.92, 838, 846, .5), 7: (1.22, 1378, 838, -.55), 4: (1.62, 1036, 834, -.35), 1: (2.15, 734, 842, .8)}      # harf: (düşme sırası, x, y, dönüş)
TIK = (A('N01')-.03, A('N01')+.15); tYBIT = t3-.14
import s_N_baskin as BS, s_N_son as SN
from s_N_serit import *
import at_goz, sb_oynat as SB, ic2 as IC, at_kapak as AK
from at import at, mizrak
# ---------- N03: aynı kadraj, aynı ip, iki insan (parçalar eller ekibinin: l_sinon_eller, l_kass_eller)
tKES = tKAS-.06                                        # onun boş ellerinden Kassandra'nınkine eşleşme kesmesi
def kam_el(t): x, y, z = yol(t, [(tYBIT, (1255, 2270, 6.42)), (tKES, (1255, 2272, 6.62), lambda u: u), (tKES+.001, (1255, 2272, 6.42)), (t4-.3, (1255, 2275, 6.66), lambda u: u)]); a, b = el(t, 1.1, 15); s = O.sars(t, [(tBAG+.02, 11.), (tBAG+.30, 5.)]); return x+(a+s[0])/z, y+(b+s[1])/z, z
def eller(t):
    k = kam_el(t); K = kara(); F, E = K; fl = 1+.10*gur(t, 8, 6.)+.05*gur(t, 9, 13.)
    if t < tKES:                                       # Truvalılar çözmüştü: düğüm gevşer, ip düşer, izi kalır
        F[:] = np.array((.045, .050, .040), f32)
        if t < tCOZ-.04: koy(K, 'l_sinon_eller', kam=k)
        else: w = t-tCOZ; d = kis((w-.12)/.55); c = float(sg(w, -.04, .20)); koy(K, 'l_sinon_eller_bos', kam=k); koy(K, 'l_ip_bag', 1266+6*d, 2262+300*d*d-4*c, k, sc=1+.10*c, rot=.55*d+.05*c*math.sin(t*20)*(1-d), golge=.45) if d < 1 else None
        F *= np.array((.96, .94, .94), f32)*(.45+.55*float(sg(t, tYBIT, t3+.35))); return K, k
    F[:] = np.array((.060, .045, .035), f32); w = t-tBAG; EO.kass_bagla(K, k, float(np.interp(w, [-.80, -.10, .02, .12], [0., .76, .90, 1.])), t)      # iki zırhlı yumruk ipi iki yandan getirir, "bağladı"da çeker; parmaklar açılır
    ke = np.clip((np.abs(uu)-.52)/.48, 0, 1)**1.4*float(sg(t, tKES, tKES+.4)); F *= np.array((.96, .94, .94), f32)*(1-.30*ke[..., None])+(ke*fl)[..., None]*np.array((.04, .16, .42), f32); return K, k      # yangının rengi yalnız kenarda, ten aynı kalır
# ---------- N06: şerit atın kapağının aralığıymış
IK0, IK1 = (960., 829.0, 3.55), (960., 560., 1.10); AC0 = .318
def kam_son(t): return yol(t, [(tONU+.10, IK0), (tSUR-.10, IK1, io)])
def aralik(k, ac):
    KP = np.asarray(IC.KAPAK, np.float64); Q = np.asarray(IC._kanat(ac)[0], np.float64) if ac > .002 else KP; X, Y, z = k; return (np.array([KP[0], KP[1], Q[1], Q[0]])-(X, Y))*z*S+(W/2, H/2)
def son_kare(t):
    """şeridin beyazı kapağın aralığından giren ay ışığına döner; kapak kapanır, ışık çizgiye iner, içerideki gözler bize bakar; sürgü"""
    k = kam_son(t); e = float(sg(t, tONU-.04, tONU+.42)); v = kis((t-tONU-.22)/(tSUR-tONU-.22)); ac = AC0*(1-v**1.1)**1.30; ac = 0. if ac < .004 else ac; kap = t >= tSUR; ek = float(1-sg(t, tSUR+.86, tSUR+1.0))
    F = IC.ic(t, olay=[(tONU-1, 'kapak'), (tALM-.05, 'biz')], isik=(.80 if not kap else .06)*float(sg(t, tONU+.30, tALM-.1)), karanlik=float(1-.42*sg(t, tONU+.30, tALM-.05)*(1-sg(t, tSUR-.30, tSUR))*(not kap)), kam=k, kapak=ac, disari='gece', salla=0., pala=False, serit=.5, goz_isik=.70+.75*float(sg(t, tALM-.2, tSUR-.5))); P = aralik(k, ac); sic = float(sg(v, .50, .97)); renk = np.array((1., 1., 1.), f32)*(1-sic)+np.array((.42, .74, 1.10), f32)*sic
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
def _manzara(k):
    """bitişin göğü ve kıyısı. limandaki kubbeli kule silinir (küçük boyda başka şey okunuyor): deniz aynalanır, kara şeridi uzatılır"""
    K = levha('166r_zs').ciz(k); koy(K, 'sK_yama', kam=k); F = K[0]; p = lambda v: int(round(v*S))
    def yama(x0, y0, x1, y1, A, ky=6):                 # A: aynı boyda kaynak, kenarı yumuşar
        h_, w_ = y1-y0, x1-x0; m = np.zeros((h_, w_), f32); q = max(1, p(ky)); m[q:-q, q:-q] = 1; m = cv2.GaussianBlur(m, (0, 0), q*.5)[..., None]; F[y0:y1, x0:x1] = F[y0:y1, x0:x1]*(1-m)+A*m
    x0, x1, y0, y1 = p(1322), p(1630), p(789), p(952); w_ = min(x1-x0, W-x1); yama(x1-w_, y0, x1, y1, F[y0:y1, x1:x1+w_][:, ::-1].copy()); a, b, u = p(1490), p(1628), p(122); yama(a, p(742), b, p(797), F[p(735):p(735)+p(797)-p(742), a-u:b-u].copy(), 4)
    return F.copy(), K[1].copy()
def bulut(t): return 930+455*(t-tBIT)/12.              # bulutun ekrandaki yeri; ayın önünden (1154, 243) geçer
def ince_bulut(K, bx, by, t):
    """ayın önünden geçen ince, yatay bulut şeritleri: gövdesi göğün laciverdinden, ay arkasına gelince kenarı parlar; birkaç ince altın çizgi (levhanın bulutları gibi)"""
    F, E = K; X, Y = xx/S-bx, yy/S-by; m = np.zeros((H, W), f32); r = np.random.default_rng(6)
    for dx, dy, a, b, g in ((-150, 10, 300, 15, 1.), (120, -6, 250, 12, .95), (20, 26, 210, 9, .8), (-60, -22, 170, 7, .7), (270, 14, 190, 8, .75)):
        u = (X-dx)/a; m = np.maximum(m, g*np.clip(1.15-u*u-((Y-dy-5*np.sin(X*.013+dx)-2.5*np.sin(X*.037+dx*2))/(b*np.clip(1-.55*np.abs(u), .2, 1)))**2, 0, 1)**.7)
    m = cv2.GaussianBlur(m, (0, 0), 2.2*S)[..., None]; ayd = np.exp(-(((xx/S-1154)/150)**2+((yy/S-243)/95)**2))[..., None]; ken = np.clip(cv2.GaussianBlur(m, (0, 0), 3*S)[..., None]-m*.72, 0, 1)*2.2
    F *= 1-.90*m; F += m*np.array((.070, .046, .038), f32)*.90+(m*.10+ken*.55)*ayd*np.array((.95, .82, .72), f32); E[..., 0] *= 1-m[..., 0]*.7
    for dx, dy, l in ((-250, 4, 190), (-40, 15, 230), (150, -12, 170), (60, 30, 150), (300, 10, 130)): u = np.linspace(0, 1, 40); P = np.stack([bx+dx+l*u, by+dy+5*np.sin((dx+l*u)*.013+dx)+2*np.sin(u*9+dx)], 1)*S; cizgi(F, P, 1.5*S, (.20, .44, .60), .55, uc=(.35, .35))
def bitis(t):
    """ay altında tepede beyaz at: ay arkadan kenarına vurur, önü gölgede, gölgesi tepeye uzar. bulut ayı örtünce kararır. at arada kırpar; en sonda kapağın aralığında bir göz açılıp kapanır. sağı solu boş"""
    from ic import boya_goz
    k = ay.sigdir((597., 14., 1.63)); K = tuple(q.copy() for q in _manzara(k)); ay.yildiz(K, k, t, bosluk=(700, -165, 80)); ay.ay(K, k, 716, -168, 50, t=t-tBIT); bx = bulut(t); ort = math.exp(-((bx-1160)/130.)**2)
    ince_bulut(K, bx, 246, t)
    ay.yol(K, k, t, x=716, y=((1, 2, 1, 1), (1, 2, 1, 1)), n=(1, 1)); F, E = K; isk = 1-.34*ort; F *= np.array((.80, .74, .70), f32)*isk; m, T, P = _tepe(); F *= 1-m; F += T*np.array((.86, .74, .66), f32)*.62*m*isk; E[..., 0] *= 1-m[..., 0]*.6; cizgi(F, P, 3.2*S, (.30*isk, .56*isk, .68*isk), .9); F += (m[..., 0]*np.exp(-(((xx/S-1010)/430)**2+((yy/S-925)/75)**2)))[..., None]*np.array((.105, .088, .066), f32)*isk; x, y, sc = BAT
    koy(K, 'l_at', x-6, y-2, KAM1, sc, sy=-.46, egim=.85, dolu=((.010, .008, .006), 1.), a=.72, bul=6, maske=m[..., 0])      # uzun gölge bize doğru
    w = t-(DUR-3.6); goz_ = float(zrf(w, .35, .16, 1.25, .16)); kp = max(O.zarf(t, tBIT+c, .07, .05, .12) for c in (3.4, 6.9, 7.35)); b = O.gec(t, [(tBIT, (0., 0.)), (tBIT+4.4, (-.8, .15)), (tBIT+7.9, (0., 0.))], .22, 0, .05); ac = .17+.13*O.vur(t, DUR-3.6, .30, 0, .05)
    G = kara(); D = kara(); at(G, KAM1, x, y, sc, bakis=b, kirp=kp, ac=ac, t=t); koy(D, 'l_at', x, y, KAM1, sc, dolu=((1., 1., 1.), 1.)); al = np.maximum(np.clip(D[0][..., 0], 0, 1), np.clip(G[0].max(2)*9, 0, 1)); kn = lambda n: al*(1-np.roll(al, (int(n*.8*S), int(-n*S)), (0, 1))); g = sg((xx/S-700)/520*.75-(yy/S-560)/420*.5, -.55, .95)[..., None]
    C = G[0]*(np.array((.40, .315, .26), f32)*(1-g)+np.array((.60, .51, .45), f32)*g)*isk; F *= 1-al[..., None]; F += C*al[..., None]; F += (cv2.GaussianBlur(kn(5), (0, 0), 1.2*S)*1.05+cv2.GaussianBlur(kn(16), (0, 0), 7*S)*.42)[..., None]*np.array((1.0, .90, .80), f32)*isk*al[..., None]      # ay kenar ışığı
    if goz_ > 0:                                       # aralıkta bir göz
        en = 40.*S; gx, gy = 984*S, 596*S; r = int(en)+3; q = np.zeros((4*r, 4*r, 4), f32); gb = O.gec(t, [(DUR-4, (.9, -.2)), (DUR-2.6, (0., 0.))], .12, 0, .05); boya_goz(q, 2*r, 2*r, en*2, .12, gb[0], gb[1], 1-goz_, 1., -.1, 1); q = cv2.resize(q, (2*r, 2*r), interpolation=cv2.INTER_AREA); X0, Y0 = int(gx)-r, int(gy)-r; f = F[Y0:Y0+2*r, X0:X0+2*r]; kr = np.clip((.16-f.max(2))*9, 0, 1)[..., None]; f *= 1-q[..., 3:]*kr; f += q[..., :3]*kr*np.array((1., .93, .86), f32); isik_noktasi(F, 984, 596, 12, .16*goz_, (.8, .85, .95))
    return K, k      # kapak hâlâ aralık
BAT = (944., 962., .455)
def kare(t, don=None):
    km = None
    if t < tYBIT: return bitir(BS.kare(t), int(t*30))
    if t < t4-.30: K, k = eller(t); km = kam_el; isikla(K, t, .2, -.5, guc=.9, altin=.9, cam=.4)
    elif t < tDON5: K = SN.ad_kare(t)
    elif t < tONU-.04: K = serit_kare(t)
    elif t < tBIT: K, k = son_kare(t); km = kam_son
    else: K, k = bitis(t)
    if t4-.8 < t < t4-.30: K[0][:] = K[0]*(1-float(sg(t, t4-.72, t4-.32)))
    F = K[0]; F = parla(F, .84, 16, .34)
    if km is not None: F = yolbul(F, km, t, 30, .5)
    if t >= tBIT: F = F*float(sg(t, tBIT, tBIT+1.3))
    return bitir(F, int(t*30))
