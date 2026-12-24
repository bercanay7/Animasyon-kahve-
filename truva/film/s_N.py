"""N: Sonu. Müziksiz, yakınlaşmadan; en sonunda kapak bizim üstümüze kapanır.
N01-N02 baskın ve yangın (s_N_baskin.py). N03 aynı kadraj, aynı ip: önce onun çözülen elleri, sonra Kassandra'nın bağlanan elleri. N04 kral, adı, kıyı (s_N_son.py). N05-N06 adı dökülmüş şerit (s_N_serit.py); şerit atın kapağının aralığıymış: biz içerideyiz; kapanır, sürgü. Bitiş: ay altında at.
Sesin okuduğu an adları (ses/muzik.py): TIK tPAR tACI tKON KON tKAP tACT tSEH tYAN tCOZ tBAG tOLD tDOK DUSS tKUM tBSZ tGIC tONU tSUR. Adı değiştirme, anı değiştir."""
from s_N_gece import *
from s_N_gece import _r
from zaman import A, Z
T0 = Z['SAHNE']['N']; DUR = Z['DUR']; tBIT = DUR-12.
tPAR = min(A('N01@şu')-.03, A('N02@Kapak')-1.0); tIC = A('N02@Kapak')-.04; tACI = A('N02@açıldı')-.10; tBIZ = A('N02@bizimkiler'); tKON = tBIZ+.10; KON = (0., .62); tKAP = A('N02@kapılarını'); tACT = A('N02@açtılar')+.25; tAKIN = A('N02@açtılar')-.08; tTRU = A("N02@Truva'yı"); tUYK = A('N02@uykusunda'); tBAS = A('N02@bastılar'); tSEH = A('N02@Şehir'); tYAN = A('N02@yandı')      # KON: yere basanlar; tACT: parmaklık tepeye dayanır; tAKIN: ordu yürür
tGOL = tBAS; tUYAN = A('N02@bastılar$')-.14; tKULE = tYAN+.95      # yüze düşen gölge, açılan göz, çöken kule
t3 = A('N03'); tCOZ = A('N03@çözmüştü'); tKAS = A('N03@Kassandranın'); tBAG = A('N03@bağladı'); t4 = A('N04'); tBZD = A('N04@bizdensin'); tKEN = A('N04@kendi'); tOLD = A('N04@öldürüldü'); tGOV = A('N04@Gövdesini'); tISM = A('N04@isimsiz'); tDOK = A('N04$')+.55; t5 = A('N05'); tGIC = A('N05$')+1.35; t6 = A('N06'); tONU = A('N06@onu'); tALM = A('N06@almışsın'); tSUR = A('N06$')+.62      # sürgünün oturduğu an
tCAT = A('N04@sunağında')+.10; tPUL = tOLD+.02; tASA = tPUL+.66; tSARIK = tPUL+.80      # kralın minesinde ilk çatlak, ilk pul; asanın ve sarığın taşa vuruşu
tKUM = A('N04@kumsalda'); tBSZ = A('N04@Başsız'); tDON5 = min(t5-.62, tDOK+3.1)      # dalga; şeridin ucu düşer; şerit bize yaklaşır
DUSS = {6: (0., 640, 838, -.4), 5: (.30, 930, 846, .42), 3: (.62, 424, 806, -.7), 2: (.92, 322, 846, .5), 7: (1.22, 1052, 832, -.55), 4: (1.62, 532, 850, -1.25), 1: (2.15, 214, 806, .8)}      # harf: (düşme sırası, x, y, dönüş)
TIK = (A('N01')-.03, A('N01')+.15); tYBIT = t3-.14
import s_N_baskin as BS, s_N_son as SN
from s_N_serit import *
import at_goz, sb_oynat as SB, ic2 as IC, at_kapak as AK
from at import at, mizrak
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
    if t < tYBIT: return bitir(BS.kare(t), int(t*30))
    if t < t4-.30: K, k = eller(t); km = kam_el; isikla(K, t, .2, -.5, guc=.9, altin=.9, cam=.4)
    elif t < tDON5: K = SN.ad_kare(t)
    elif t < tONU-.04: K = serit_kare(t)
    elif t < tBIT: K, k = son_kare(t); km = kam_son
    else: K, k = bitis(t)
    if t < t3+.3: K[0][:] = K[0]*float(sg(t, tYBIT, t3+.06))
    if t4-.8 < t < t4-.30: K[0][:] = K[0]*(1-float(sg(t, t4-.72, t4-.32)))
    F = K[0]; F = parla(F, .84, 16, .34)
    if km is not None: F = yolbul(F, km, t, 30, .5)
    if t >= tBIT: F = F*float(sg(t, tBIT, tBIT+1.3))
    return bitir(F, int(t*30))
