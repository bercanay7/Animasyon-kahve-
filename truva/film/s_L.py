"""L: İTİRAF. Numara ağır çekimde yeniden yapılır; anlatıcı resmin önüne çıkar.
L01  Yüz bize bakar ve anlatıcıyla konuşur; geri çekilince gerçek levhadaki yerine oturur. "üç isim": üç şerit parlar. "İkisini okudum": B03'teki iki sıçramanın AYNISI, aynı kadraj.
     "birini sakladım": ışık kralın şeridinde kalır; karanlıkta, karenin sağ kenarında bir göz kraldan bize kayar. O kadrajda baştan beri o da varmış.
L02  Kamera iki santim sağa: SVNON. "Sinon.": her şey söner, yalnız şerit ve yüz kalır; harfler heceyle ışır; dudağından altın iplik çıkar. (İMZA)
L03  Kamera iplik boyunca sola savrulur. İplik ANLATICININ SESİ: duyulan her hecede titrer. Rahip, kral, Kassandra kendi sözlerini kendi ağızlarıyla söyler (sesleri beyaz çizgi), ipliği kıpırdatamazlar.
     "O genç adam": kamera ipliği izler, ses onun ağzından çıkıyormuş. (s_L_hafiza.py)
L04  Çayır: çobanlar dalgın yürür; o omzunun üstünden bakar, geri geri iki sekişte önlerine girer, bağlanmak için bileklerini uzatır; çobanlar birbirine çarpar. Resmin bildiğimiz hâli böyle kurulmuş.
     Altın Odysseus; "Kuzenimdi": lacivert mine pul pul dökülür, altından atın içi ve parmağı dudağında aynı adam çıkar. (s_L_cayir.py)
L05  O resmin önünde, sırtı olaya dönük. İki yılan arkasından geçip tanrıça heykelinin kalkanının altına girer (Vergilius, II. kitap); biri dönüp ona bakar, omuz silker: benim değil.
L06  Arkasındaki sura on altın çentik, altın donanma, altın Akhilleus çarpar, üçü de dökülür; o dönüp bakmaz, her çarpışta gözünü kırpar. Bir damla ağlar; damla düşer; Truvalılar duvarı içeriden kendileri söker.
     Gedikten atın başı girer; gözü gerçek levhadaki göze döner. (s_L_sur.py)"""
import kukla_ince
from motor import *
from zaman import A, Z
import oyun as O, portre
T0, T1 = Z['SAHNE']['L'], Z['SAHNE']['M']
tR = A('L01'); tIS = A('L01@üç'); tDE = A('L01@demiştim'); tIK = A('L01@İkisini'); tOK = A('L01@okudum'); tBI = A('L01@birini'); tSA = A('L01@sakladım'); t2 = A('L02'); tBE = A('L02@benim'); tSI = A('L02@Sinon'); tS2 = A('L02$'); t3 = A('L03'); t4 = A('L04')
import s_L_hafiza as HF, s_L_cayir as CY, s_L_sur as SR
LACI = np.array((.10, .045, .03), f32)
def lac(): return LACI*(1-.45*np.clip(uu**2*.5+vv**2*.6, 0, 1))[..., None]                      # K'nin son karesiyle aynı zemin
K0 = (1225., 1955-60/4.9, 4.9); TRO, PRI, SVN = (2253, 746), (926, 1667), (1249, 1738); tHAF = min(tS2+.12, t3-1.3)      # tHAF: levhadan hafızaya geçiş
def kam_lev(t):
    a = tR+.02; b = min(tIS+.10, a+1.0)
    y = [(T0, K0), (a, (1225, 1943.2, 4.84), io), (b, (1742, 1424, .645), lambda u: git(u, 2.0)), (tIK-.26, (1715, 1402, .665), io), (tIK+.14, (2256, 850, 3.02), git), (max(tIK+.32, tOK-.16), (2266, 846, 3.12), io), (tOK+.24, (930, 1850, 2.55), git), (tSA-.05, (936, 1848, 2.60), io),
         (tSA+.55, (978, 1846, 2.64), io), (t2-.14, (990, 1845, 2.67), io), (t2+.40, (1238, 1838, 2.74), git), (tSI-.10, (1240, 1839, 2.80), io), (tSI+.55, (1244, 1842, 3.0), io), (tHAF+.4, (1240, 1850, 3.12), io)]
    x, y_, z = yol(t, y); c, d = el(t, 1.6*float(sg(t, T0, T0+.6)), 3); return x+c/z, y_+d/z, z
def goz_(t):
    """genç adamın bakışı: önce bize; küçükken resimdeki hâli; "birini"de karanlıkta kraldan bize kayar; "benim"de adına bir göz atar"""
    return O.gec(t, [(T0, (0., 0.)), (tIK, (-1., .1)), (tBI+.04, (0., 0.)), (tSA+.20, (-.15, -.9)), (tSA+.62, (0., 0.)), (tBE-.02, (-.1, -1.)), (tSI-.12, (0., 0.))], .15, 0, .05)
def kirp_(t): return max(O.zarf(t, t2-.95, .06, .02, .10), O.zarf(t, tDE+.1, .06, .02, .10), .22*float(sg(t, tSI+.2, tSI+.5)))
def tik(t, t0, s=.9): u = (t-t0)/s; return 0. if u < 0 or u > 1 else math.sin(math.pi*u**.6)**2
def serit_isi(F, k, yer, g, en=190, boy=95):
    if g <= .01: return
    X, Y, z = k; ex, ey = (yer[0]-X)*z*S+W/2, (yer[1]-Y)*z*S+H/2; F += (np.exp(-(((xx-ex)/(en*z*S+20*S))**2+((yy-ey)/(boy*z*S+16*S))**2)*1.3)*g*.42)[..., None]*np.array((.95, .97, 1.), f32)
HARF = [(1181, 1774), (1207, 1750), (1248, 1728), (1290, 1711), (1335, 1688)]                    # S V N O N harflerinin levhadaki ortaları
def levha_kare(t):
    k = kam_lev(t); X, Y, z = k; K = levha('levha').ciz(k, kenar=cv2.BORDER_REPLICATE); F, E = K; g0 = float(sg(t, tR+.02, tR+.34)); q = lambda x, y: ((x-X)*z*S+W/2, (y-Y)*z*S+H/2)
    # genç adam: yakında portre, uzaklaşınca levhanın kendi başı (oynayan gözle)
    ag = portre.soz_agzi(t, ['L01', 'L02'])*.7; b = goz_(t); kr = kirp_(t); po = float(sg(z, 1.9, 3.6)) if t < tDE else 0.; bs = float(sg(z, 1.1, 1.6)); bas_ = .30*O.vur(t, tSI+.02, .22, 0, .1)*(1-float(sg(t, tSI+.35, tSI+.8)))
    if bs > 0 and po < 1 and abs(1225-X)*z < 1300: portre.bas(K, 'sinon', 1256+.6*bas_, 2008, k, rot=-.10*bas_, bakis=b, kirp=kr, agiz=ag, a=bs)
    # ışık: oda ve parmak gibi gezen huzme
    if t < tIK-.2 or z < 1.2:                          # uzakta: çevresi karanlık
        (a, b_), (c, d) = q(292, 252), q(4142, 4478); y = np.minimum(np.minimum(xx-a, c-xx), np.minimum(yy-b_, d-yy))/(max(6., 60*z)*S); F *= (.03+.97*np.clip(y+.5, 0, 1))[..., None]; E[..., 0] *= np.clip(y+.5, 0, 1)
    pr = float(sg(t, tOK+.15, tOK+.5)); ka = float(sg(t, tBI-.05, tBI+.30))                       # kralın karesinde sağ taraf karanlık kalır
    if t > tOK and t < tHAF+.6:
        sx = kf(t, [(tOK, PRI), (t2-.05, PRI), (t2+.42, (1240., 1800.))], git); ex, ey = q(*sx); r = kf(t, [(tOK, 420.), (tBI, 380.), (tBI+.35, 205.), (t2, 200.), (t2+.42, 420.), (tSI-.05, 420.), (tSI+.30, 215.)]); d = np.sqrt(((xx-ex)/(r*z*S))**2+((yy-ey)/(r*.86*z*S))**2); L = np.exp(-np.clip(d-.55, 0, None)**2*3.2)
        gx, gy = q(1214, 1945); yuz = np.exp(-(((xx-gx)/(62*z*S))**2+((yy-gy)/(74*z*S))**2)); kar = kf(t, [(tOK, .0), (tBI-.05, .05), (tBI+.35, .90), (t2, .93), (t2+.42, .22), (tSI-.05, .26), (tSI+.30, .88)]); L = np.maximum(L, yuz*(.30+.70*max(float(sg(t, tBI, tBI+.3))*.86, float(sg(t, t2, t2+.4))))); F *= (1-kar+kar*L)[..., None]; E[..., 0] *= (1-kar*.8+kar*.8*L)
    if g0 < 1: F *= g0; F += lac()*(1-g0); E[..., 0] *= g0
    if po > 0: portre.sinon(K, kam=k, bakis=b, kirp=kr, agiz=ag, a=po, nefes=.5+.5*math.sin(t*1.6)*float(sg(t, T0, T0+.8)), golge=.35, gx=6, gy=10, gb=10)
    isikla(K, t, kf(t, [(T0, 0.), (tIK, -.3), (tIK+.4, .3), (tOK+.2, -.5), (t2+.4, .15)]), -.5, guc=.9, altin=.9-.25*float(sg(t, tSI, tSI+.3)), cam=.4+.2*g0)
    for i, y in enumerate((TRO, PRI, SVN)): serit_isi(F, k, y, .85*tik(t, tIS+i*.17, .62))       # "üç isim"
    serit_isi(F, k, TRO, .50*tik(t, tIK+.02, .55)); serit_isi(F, k, PRI, .42*tik(t, tOK+.10, .8))
    for i, h in enumerate(HARF):                      # "Si-non": harfler heceyle birlikte sırayla tutuşur, sonra yine siyah
        u = t-tSI-.02-i*.11; g = 0. if u < 0 else min(1., u/.05)*math.exp(-2.6*max(0., u-.12))
        if g > .02: koy(K, f'sL_harf_{i}', kam=k, a=min(1., g*1.15)); ex, ey = q(*h); isik_noktasi(F, ex/S, ey/S, 26*z, .16*g, (.62, .88, 1.))
    return K, k
_bol = [None]
def bolum(b):                                          # bölüm değişince önceki bölümün parçaları bellekten atılır
    if _bol[0] not in (None, b):
        import gc, masal as MS, kass_oyna as KO, ic2 as IC, s_L_pul as PUL
        for f in (parca, MS.resim, KO._taban, KO._yuzlu, IC.duzey, PUL._hucre): f.cache_clear()
        MS._Z.clear(); gc.collect()
    _bol[0] = b
def kare(t, don=None):
    bolum(0 if t < tHAF else 1 if t < CY.tBAS else 2 if t < CY.tKUZ+1.6 else 3 if t < SR.tBAS else 4 if t < SR.tGOZ else 5)
    if t < tHAF: (F, E), k = levha_kare(t); F = parla(F, .84, 16, .34); F = yolbul(F, kam_lev, t, 30, .5); return bitir(F, int(t*30))
    if t < CY.tBAS: return bitir(HF.kare(t, levha_kare if t < tHAF+.5 else None, tHAF, kam_lev), int(t*30))
    if t < SR.tBAS: return bitir(CY.kare(t), int(t*30))
    return bitir(SR.kare(t), int(t*30))
