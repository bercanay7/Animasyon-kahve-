"""E: Esir. Kalabalık alayla başlar, atı unutarak biter. Bütün sahne tek bir derinlikli meydanda geçer (sahne birimi = levha birimi; X sağ, Y aşağı, yer Y=0, Z bizden uzağa; genç adam X=0 Z=0).
Güç el değiştirir: başta o diz çökmüş, herkes ayakta; sonda o ayakta, herkes dibine çökmüş, sırtı ata dönük.
Vuruşlar (hepsi söze bağlı):
  E01 savrulma bağlı ellere oturur; "yakalamıştı"da çoban ipi asılır. Kamera ellerden ağır ağır çekilir; "Elleri bağlı": ikinci çoban omzundan iter, tutunamaz, "üstü başı"nda dizlerinin üstüne çamura çöker, cama da sıçrar.
  E02 "üşüştü": iki yandan koşa koşa gelirler; "alay": biri onun bağlı duruşunu taklit eder; çocuk hoplar; "yarışıyordu": taklitçi iki ayağıyla çamura atlar. Kamera onlarla birlikte sokulur. Ortadaki kıpırdamaz.
  E03 parmak dürter; "kaldırdı": baş kalkar, göz ilk kez görünür. Geri çekilirken "toprak"ta ayağının altından, "deniz"de gökten ışık çekilir. Yalnız yüzler ve omuzlarda ince sıcak bir çizgi kalır.
  E04 kahkahalar tek tek söner, en son çocuk; bir saniye yalnız ip sallanır.
  E05 "Adını söyledi": üst kenarda şeridin alt ucu; herkes okur, biz okuyamayız. "Düşmanınızım": ayağa kalkar, irkilir, geri çekilirler. "anlatacağım": dudağından altın iplik çıkar, kulaktan kulağa atlar; kulağına değdiği kişi yere çöküp dinler.
  E06 ışık geri gelir: at hep oradaymış, herkesin sırtında. Son bakan kraldır. Arkada göremeyen çocuk hoplar, hoplar, kepi fırlar. DONMA 1 "bakmı|yordu": çocuk ve kep havada, iplik krala atlarken yarı yolda, kralın başı yarı dönmüş; genç adam BİZE bakar. Sonra hepsi kaldığı yerden tamamlanır.
  Sonra dünya kararır, yalnız portresi kalır (F'nin ilk karesi).
Yüzler: s_E_yuz.py. Bedenler, adım, omuz ışığı: s_E_beden.py. Boyanan parçalar: s_E_boya.py, s_E_parca.py."""
from motor import *
from zaman import A, Z as ZZ, DURMA
import oyun as O, portre, s_E_yuz as Y, s_E_beden as BD
from at import at, mizrak, SAG, SOL, BIZ
FO = 1000.
def sira(*L, ara=.04):                                     # sırayı korur: seslendirme kaysa da anlar üst üste binmez
    o = [L[0]]
    for v in L[1:]: o.append(max(v, o[-1]+ara))
    return o
T0, tSON, tDON = ZZ['SAHNE']['E'], ZZ['SAHNE']['F'], DURMA[0][0]
tCOB, tGEN, tYAK, tELL, tBAG, tUST, tCAM, tE1 = sira(A('E01'), A('E01@genç'), A('E01@yakala'), A('E01@Elleri'), A('E01@bağlı'), A('E01@üstü'), A('E01@çamur'), A('E01$'))
tHER, tBAS, tUSU, tALA, tBIR, tYAR, tE2 = sira(A('E02'), A('E02@başına'), A('E02@üşüş'), A('E02@alay'), A('E02@birbiriyle'), A('E02@yarış'), A('E02$'))
tADM, tKAL, tBEN, tTOP, tDEN, tE3 = sira(A('E03'), A('E03@kaldır'), A('E03@Beni'), A('E03@toprak'), A('E03@deniz'), A('E03$'))
tSUS, tE4 = sira(A('E04'), A('E04$'))
tADI, tSOY, tDUS, tSAK, tNE, tANL, tBSM, tGEL, tYAL, tE5 = sira(A('E05'), A('E05@söyledi'), A('E05@Düşman'), A('E05@saklamam'), A('E05@Ne'), A('E05@anlata'), A('E05@Başıma'), A('E05@gelirse'), A('E05@yalan'), A('E05$'))
tART, tKIM, tATA, tBAK, tE6 = sira(A('E06'), A('E06@kimse'), A('E06@ata'), A('E06@bakmı'), A('E06$'))
tDUSUS = tUST-.05                                          # dizler çamura değer
tATLA = tYAR+.45                                           # taklitçi iki ayağıyla çamura iner
tHOP = [tDON-.15-1.0, tDON-.15-.5, tDON-.15]               # arkadaki çocuğun üç hoplayışı; donma üçüncüyü havada yakalar
tDON_IP = tDON+.34                                         # iplik kralın kulağına değer
# ---------- kamera: (X, Y, q) genç adamın düzlemi (Z=0); başka derinlikte q küçülür/büyür
def duz(u, r=.18):                                         # uçları yumuşak, ortası eşit hızlı: uzun çekilmede hiçbir kare çamur olmaz
    u = kis(u); v = 1/(1-r); return v*u*u/(2*r) if u < r else 1-v*(1-u)**2/(2*r) if u > 1-r else v*(u-r/2)
KAM = [(T0-.12, (900, -470, 5.2)), (tCOB+.18, (40, -428, 4.5), cik), (tYAK-.06, (38, -427, 4.7), io), (tYAK+.16, (48, -428, 4.55), cik), (tYAK+.34, (46, -428, 4.5), io), (tELL+.62, (24, -444, 1.40), duz), (tDUSUS-.16, (14, -436, 1.41), io), (tDUSUS+.44, (-34, -238, 1.48), io), (tE1+.10, (-40, -246, 1.60), io),
       (tUSU-.05, (-24, -374, 1.13), io), (tALA+.10, (-34, -386, 1.16), io), (tADM-.32, (-66, -506, 2.20), lambda u: duz(u, .25)), (tADM+.42, (-44, -512, 3.45), io), (tBEN-.05, (-42, -520, 3.6), io), (tDEN+.25, (-34, -420, 1.17), duz), (tE3+.2, (-36, -430, 1.25), io), (tE4+.25, (-66, -486, 1.62), io),
       (tADI+.28, (-172, -560, 1.93), io), (tDUS-.10, (-182, -574, 1.98), io), (tDUS+.55, (-236, -716, 1.95), io), (tNE-.10, (-240, -722, 2.02), io), (tANL+.15, (-196, -728, 2.42), io), (tBSM+.10, (-206, -728, 2.40), io), (tYAL, (-268, -722, 2.06), io), (tE5-.05, (-290, -728, 2.02), io), (tKIM, (-322, -746, 1.97), io), (tDON+.55, (-262, -751, 2.25), duz), (tSON-.10, (38.6, -748.3, 4.5), git)]
SARS = [(tYAK, 13.), (tELL+.10, 9.), (tDUSUS, 24.), (tATLA, 9.), (tDUS, 10.)]
def kam_(t):
    x, y_, z = yol(t, KAM); a, b = el(t, 2.2, 21); s = O.sars(t, SARS); g = 1-float(sg(t, tSON-.35, tSON-.1)); return x+(a+s[0])*g/z, y_+(b+s[1])*g/z, z
def kd(k, Z): return (k[0], k[1], FO/(Z+FO/k[2]))
KAMB = [(T0-.12, (2100, 2480, 1.5)), (tCOB+.18, (1700, 2470, 1.45), cik), (tYAK+.34, (1698, 2470, 1.47), io), (tELL+.62, (1690, 2440, .98), duz), (tDUSUS-.16, (1690, 2446, .98), io), (tDUSUS+.44, (1680, 2590, 1.0), io), (tE1+.10, (1678, 2594, 1.04), io), (tUSU-.05, (1768, 2590, 1.0), io), (tALA+.10, (1766, 2588, 1.01), io), (tADM-.32, (1758, 2540, 1.18), lambda u: duz(u, .25)), (tADM+.42, (1752, 2500, 1.36), io), (tBEN-.05, (1752, 2496, 1.38), io), (tDEN+.25, (1810, 1990, .90), duz), (tE4+.3, (1812, 1980, .93), io),
        (tE5-.30, (2010, 1588, .80)), (tKIM, (2004, 1574, .77), io), (tDON+.55, (2034, 1572, .80), duz)]
def kam_b(t): return yol(t, KAMB)                          # arkadaki levha: çayır; "deniz" sözüne doğru başını kaldırır; E06'da deniz, gök ve kale
# ---------- ışık: "toprak"ta yerden, "deniz"de gökten çekilir; E06'da geri gelir
def karanlik(t): return float(sg(t, tDEN+.1, tE3+.25)*(1-sg(t, tE5-.20, tART+.25)))
def yer_karasi(t): return float(sg(t, tTOP-.02, tTOP+.9)*(1-sg(t, tE5-.20, tART+.15)))
LAC = np.array((.085, .040, .028), f32)
def u3(q): return (float(q),)*3 if np.isscalar(q) else tuple(float(v) for v in q)
# ---------- kalabalık. kim: (yüz tarifi ya da ham baş, gövde, boynun alındığı parça, gövde aynası, baş aynası, gövde ölçeği, başın oranı, boyun kayması)
KIM = {'09': ('09', 'l_kisi_09', 'l_kisi_09_bas', 0, 0, .80, 1., 0), '04': ('04', 'l_kisi_07', 'l_kisi_07_bas', 1, 0, 1.10, 1., 0), '18': ('18', 'l_kisi_18', 'l_kisi_18_bas', 0, 0, .84, 1., 0), '06': ('06', 'l_kisi_12', 'l_kisi_12_bas', 0, 0, .86, 1.26, 26), '11': ('11', 'x_kisi_02', 'x_kisi_02_bas', 0, 0, 1.0, .88, 0), '21': ('21', 'l_kisi_21', 'l_kisi_21_bas', 0, 0, .84, 1., 0),
       '03': ('03', 'l_kisi_03', 'l_kisi_03_bas', 0, 0, 1.12, 1., 0), '20': ('20', 'l_kisi_20', 'l_kisi_20_bas', 0, 0, .84, 1., 0), '23': ('23', 'l_kisi_23', 'l_kisi_23_bas', 0, 0, .86, 1., 0), '22': ('22', 'l_kisi_05', 'l_kisi_05_bas', 0, 0, 1.06, .80, 0), '17': ('17', 'l_kisi_17', 'l_kisi_17_bas', 0, 0, .85, 1., 0), 'c1': ('c1', 'x_kisi_01', 'x_kisi_01_bas', 0, 0, .86, 1.10, 0), 'k3': ('k3', 'x_kisi_03', 'x_kisi_03_bas', 0, 0, 1.05, 1., 0),
       '13': ('l_:l_kisi_13_bas', 'l_kisi_13', 'l_kisi_13_bas', 0, 0, .80, 1., -14), '15': ('l_:l_kisi_15_bas', 'l_kisi_15', 'l_kisi_15_bas', 0, 0, .84, 1., 0), '08': ('l_:l_kisi_08_bas', 'l_kisi_08', 'l_kisi_08_bas', 0, 0, 1.05, 1., 0), '05': ('l_:l_kisi_05_bas', 'l_kisi_05', 'l_kisi_05_bas', 0, 0, 1.06, 1., 0)}
KULAK = {'18': (2722, 3050), '09': (882, 2800), '04': (2093, 1866), '11': (1176, 2776), '06': (2339, 1812), '21': (3222, 3086)}      # başın kendi yerinde kulak
@functools.lru_cache(None)
def dogal(ad): _, gv, by, _, _, s0, _, dy = KIM[ad]; return (parca(gv).mil[1]-parca(by).mil[1]-dy)*s0      # boynun yerden yüksekliği
class Yer:                                                 # bir kişinin o andaki duruşu: çizmeden de sorulabilir (iplik kulağa buradan gider)
    def __init__(s, ad, X, Z, t, H_=None, dY=0., rot=0., bas=0., ayna=False, egil=0., yur=None):
        s.ad, s.X, s.Z, s.rot = ad, X, Z, rot; _, s.gv, by, ga, ba, s.s0, sb, ndy = KIM[ad]; s.sh = s.s0*sb; s.ga, s.ba = bool(ga) != ayna, bool(ba) != ayna; fx = -1 if s.ga else 1; s.yur = yur if yur and abs(yur[1]) > .015 and s.gv in BD.BACAK else None; s.adim = BD.adim(*s.yur) if s.yur else None; L = parca(s.gv).boy*.42*s.s0
        s.Y0 = dY+(0. if H_ is None else dogal(ad)-H_)+(s.adim[2]*L if s.adim else 0.); p, n = parca(s.gv), parca(by).mil; m = p.mil; s.PQ = O.omurga(p, t, egil*fx, 0., 1., O.hash_(ad)); nx, ny, na = O.tasi(*s.PQ, n[0], n[1]+ndy); dx, dy = (nx-m[0])*s.s0*fx, (ny-m[1])*s.s0; c, q = math.cos(rot), math.sin(rot); s.HX, s.HY, s.r = X+dx*c-dy*q, s.Y0+dx*q+dy*c, rot+na*fx+bas
    def nokta(s, x, y):                                    # başın kendi yerindeki nokta -> sahne
        b = parca(KIM[s.ad][2] if KIM[s.ad][0].startswith('l_:') else 'sE_y_'+KIM[s.ad][0]).mil; u, v = (x-b[0])*s.sh*(-1 if s.ba else 1), (y-b[1])*s.sh; c, q = math.cos(s.r), math.sin(s.r); return s.HX+u*c-v*q, s.HY+u*q+v*c
def temas(F, k0, X, Z, en, g=.5):                          # ayak dibinde temas karanlığı
    k = kd(k0, Z); a, b = en*.5*k[2]*S, max(2., en*.085*k[2]*S); x, y = (X-k[0])*k[2]*S+W/2, (6-k[1])*k[2]*S+H/2; x0, x1, y0, y1 = max(0, int(x-a*1.9)), min(W, int(x+a*1.9)), max(0, int(y-b*2.4)), min(H, int(y+b*2.4))
    if x1-x0 > 2 and y1-y0 > 2: d = ((xx[y0:y1, x0:x1]-x)/a)**2+((yy[y0:y1, x0:x1]-y)/b)**2; F[y0:y1, x0:x1] *= (1-g*np.exp(-d*1.3))[..., None]
def kisi(K, k0, w, t, f=None, hedef=None, ton=1., bton=None, bul=0., omuz=0., yan=None, golge=0.):
    """w: Yer. ton/bton: gövde ve baş ışığı; omuz: karanlıkta omuz ve yakada kalan sıcak kenar 0..1; yan: ışığın geldiği yan (varsayılan genç adamın yanı)"""
    k = kd(k0, w.Z)
    if k[2] <= 0 or k[2] > 40 or abs((w.X-k[0])*k[2]) > 960+330*k[2]: return
    bton = ton if bton is None else bton; p = parca(w.gv); q = dict(sc=w.s0, rot=w.rot, ayna=w.ga, bul=bul, kukla=w.PQ); tn = u3(ton)
    if golge > 0: temas(K[0], k0, w.X, w.Z, 250*w.s0, golge)
    if max(tn) > .012:
        if w.adim:
            ust, L = BD.bacakli(w.gv); fx = -1 if w.ga else 1; c, s = math.cos(w.rot), math.sin(w.rot)
            for (b, uz), th, ky in zip(L, w.adim[0], w.adim[1]): dx, dy = (b.mil[0]-p.mil[0])*w.s0*fx, (b.mil[1]-p.mil[1])*w.s0; koy(K, b, w.X+dx*c-dy*s, w.Y0+dx*s+dy*c-ky*w.s0, k, sc=w.s0, rot=w.rot+th, ayna=w.ga, ton=tn, bul=bul)
            koy(K, ust, w.X, w.Y0, k, ton=tn, **q)
        else: koy(K, p, w.X, w.Y0, k, ton=tn, **q)
    if omuz > .01:
        yn = (1 if w.X < 0 else -1) if yan is None else yan; koy(K, BD.isikli(w.gv, yn*(-1 if w.ga else 1)), w.X, w.Y0, k, a=omuz, **q)
    yz = KIM[w.ad][0]
    if yz.startswith('l_:'): b = parca(yz[3:])
    else:
        f = dict(f or Y.IF['duz'])
        if hedef is not None: gx, gy = kis((hedef[0]-w.HX)/170, -1, 1), kis((hedef[1]-(w.HY-60*w.s0))/170, -1, 1); c, s = math.cos(-w.r), math.sin(-w.r); gx, gy = gx*c-gy*s, gx*s+gy*c; f['bx'], f['by'] = gx*(-1 if w.ba else 1), gy
        b = Y.yuz(yz, f, k[2]*S*w.sh)
    koy(K, b, w.HX, w.HY, k, sc=w.sh, rot=w.r, ayna=w.ba, ton=u3(bton), bul=bul)
# ---------- genç adam: tek beden (s_E_beden/s_E_boya). i: 0 ayakta .. 5 dizlerinin üstünde
def sinon_yeri(t):
    """(X, düşüş payı 0..1, bütün gövdenin eğimi)"""
    cek = O.vur(t, tYAK, .10, 0, .3)*(1-float(sg(t, tYAK+.12, tYAK+.5))); it = float(sg(t, tELL+.06, tELL+.34)); d = kis((t-(tDUSUS-.34))/.34)**1.7; kalk = O.vur(t, tDUS-.04, .62, 0., .0); u = kis(d-kalk, 0, 1)
    return 14*cek-26*it-24*d+50*kalk, u, .012*cek-.075*it*(1-u)-.02*math.sin(math.pi*u)+.075*it*float(sg(t, tDUS, tDUS+.4))+.004*gur(t, 3, .7)
def sek(t): return 6*math.exp(-9*(t-tDUSUS))*math.sin(26*(t-tDUSUS)) if t > tDUSUS else 0.
def beden(t): X, u, rot = sinon_yeri(t); i = int(round(u*5)); f, r = BD.donustur(i, X, sek(t), rot); return i, X, rot, f, r
DURT = [tADM+.12, tADM+.34]                                # parmağın iki dürtüşü
def durtme(t): return max(O.zarf(t, q-.05, .05, .01, .12) for q in DURT)
def bas_egik(t): return 1.05*float(sg(t, tDUSUS-.25, tDUSUS+.2)*.35+.65)*(1-O.vur(t, tKAL, .55, .08, .05))-.14*durtme(t)
def goz_durumu(t, don):
    """(bakış, kırpma)"""
    if don is not None: return (0., 0.), max(0., 1-abs(don-.55)/.09)
    b = kf(t, [(tKAL, (-.35, 1.)), (tKAL+.42, (-1., -.15)), (tTOP-.12, (-1., -.1)), (tTOP+.06, (-.5, 1.)), (tDEN-.10, (-.5, 1.)), (tDEN+.08, (-.7, -.7)), (tE3, (-1., -.1)), (tADI, (-1., 0.)), (tNE, (-1., .1)), (tBSM, (-1., 0.))]); kap = 1-O.vur(t, tKAL+.10, .30, 0, .0); return b, max(kis(kap, 0, 1), O.kirpma(t, 2, 2.9, yasak=[(tKAL-.2, tKAL+1.), (tADI-.1, tDUS+.6), (tYAL-.2, tYAL+.9), (tART-.2, tDON+.6)]))
def agzi(t):
    if tBEN-.05 < t < tE3-.18: return .72*portre.soz_agzi(t, 'E03')
    if tSOY-.05 < t < tSOY+.42: return .45*abs(math.sin((t-tSOY)*15))
    if tDUS-.05 < t: return .72*portre.soz_agzi(t, 'E05')*(0. if A('E05@dedi')-.03 < t < A('E05@bunu')-.05 else 1.)
    return 0.
@functools.lru_cache(1)
def ust_camur(): im, j, k = BD.ham_('sE_sinon_camur', 4.); n = int((2246-j['y0'])*k); return BD.Turev('ust~c', im[:n], k, j['x0'], j['y0'], (1262., 2322.))      # pelerine sıçrayanlar
def sinon(K, k, t, don=None, camur=1., ton=1.):
    i, X, rot, f, r = beden(t); q = k[2]; sk = sek(t); tn = u3(ton); n = 1.2*math.sin(t*2.0)
    koy(K, f'sE_alt_{i}', X, sk, k, rot=rot, ton=tn)
    if camur > 0: koy(K, f'sE_camur_{i}', X, sk, k, rot=rot, a=camur, ton=tn)
    koy(K, 'sE_ust', *f(1262, 2322), k, rot=r, ton=tn)
    if q > 2.2: koy(K, 'sE_eller8', *f(1262, 2322), k, rot=r, ton=tn, a=float(sg(q, 2.2, 3.)))
    if q > 1.75 and t > tHER: koy(K, 'p_sinon_govde', *f(1256, 2008-1.4*n), k, rot=r, ton=tn, a=float(sg(q, 1.75, 2.1)))
    if camur > 0: koy(K, ust_camur(), *f(1262, 2322), k, rot=r, a=camur, ton=tn)
    bk, kr = goz_durumu(t, don); e = bas_egik(t); dr, dx, dy = portre._donus('sinon', e)
    if (f(1256, 2008)[1]-k[1])*q > -540-60*q: portre._koy(K, 'p_sinon_bas', portre.yuz_sinon(bk, kr, agzi(t)), *f(1256+dx, 2008+dy-1.0*n), k, 1., r+dr, dict(ton=tn))
    return f
def yuz_yeri(t, k0): _, _, _, f, _ = beden(t); x, y = f(1216, 1950); return (x-k0[0])*k0[2]+960, (y-k0[1])*k0[2]+540, 74*k0[2]      # yüzün ekran yeri ve genişliği (M sahnesi büyütür)
# ---------- ip ve çoban
@functools.lru_cache(1)
def pelerin():                                             # çobanın pelerini kolun üstünden geçer
    im, j, k = BD.ham_('sE_bekci', 4.); m = np.zeros(im.shape[:2], np.uint8); P = np.array([(1509, 2080), (1520, 2120), (1514, 2180), (1518, 2230), (1520, 2262), (1517, 2300), (1511, 2350), (1505, 2438), (1558, 2442), (1590, 2200), (1590, 2040), (1540, 2030)], np.float64); cv2.fillPoly(m, [np.round((P-(j['x0'], j['y0']))*k*16).astype(np.int32)], 255, cv2.LINE_AA, 4); im[..., 3] = (im[..., 3].astype(f32)*cv2.GaussianBlur(m, (0, 0), 1.2)/255).astype(np.uint8); return BD.Turev('bekci~p', im, k, j['x0'], j['y0'], j['mil'])
DUGUM = json.load(open(f'{KLASOR}/l_sinon_eller.json')).get('dugum', (1272., 2264.))      # bağlı ellerin düğümü
def coban_x(t): return kf(t, [(tE4, 246.), (tDUS+.2, 176.)])
def coban(K, k0, t, dugum, ton=1., bton=None, omuz=0., on=False):
    """on=False: gövde ve baş (genç adamın arkasında); on=True: ip, yumruk, kol, pelerin ucu (önünde)"""
    X = coban_x(t); Z = kf(t, [(tE4, 14.), (tDUS, 90.)]); k = kd(k0, Z); cek = O.vur(t, tYAK, .10, .25, .3)*(1-float(sg(t, tYAK+.25, tYAK+.8))); it = O.zarf(t, tELL-.02, .14, .06, .4); f, h = ifade('bk', t, .9); r = .02*cek-.05*it+.012*h; x = X+10*cek-20*it; tn = u3(ton); bl = 2.6*float(sg(k[2], 1.9, 3.6))
    if not on:
        temas(K[0], k0, x-20, Z, 190, .5*(1-karanlik(t))); koy(K, 'sE_bekci', x, 0, k, rot=r, ton=tn, bul=bl)
        if omuz > .01: koy(K, BD.isikli('sE_bekci', -1), x, 0, k, rot=r, a=omuz)
        if k[2] < 5: f['bx'], f['by'] = -.8, .5 if t < tDUS else 0.; koy(K, Y.yuz('bk', f, k[2]*S), x+44, -678-4*h, k, rot=r+.02*math.sin(t*1.7)-.06*h, ton=u3(ton if bton is None else bton), bul=bl*.6)
        return
    fx, fy = x-80+16*cek-30*it, -413+5*cek+4*it; ar = -.51-.05*cek+.10*it; ru = lambda a, b, s=.8: (fx+(a*math.cos(ar)-b*math.sin(ar))*s, fy+(a*math.sin(ar)+b*math.cos(ar))*s)
    g = kf(t, [(T0, .45), (tYAK-.02, .35), (tYAK+.05, 1.), (tELL-.2, .8), (tELL+.2, .3), (tDUSUS, .1), (tHER, .5), (tE4, .55), (tDUS, .3), (tART, .05)]); sl = math.sin(t*1.9)*(4+10*math.exp(-1.6*max(0., t-tE4-.28))*(t > tE4+.28)); ip = lambda P, **q: O.ip(K, kd(k0, min(6., Z)), P, kalin=5.8, t=t, renk=tuple(np.array((.30, .52, .67))*ton), koyu=(.07, .08, .11), **q)
    ip([ru(0, 30), ru(6, 52), (ru(6, 52)[0]+3+sl*.5, ru(6, 52)[1]+34), (ru(6, 52)[0]-2+sl, ru(6, 52)[1]+74)], gergin=1.); ip([dugum, ru(-2, -46)], gergin=g, titre=3.2*math.exp(-5*(t-tYAK)) if t > tYAK else .5*math.sin(t*1.3), sark=120); ip([ru(-2, -46), ru(0, 0)], gergin=1.)
    koy(K, 'sE_coban_el', fx, fy, k, sc=.8, rot=ar, ton=tn); koy(K, pelerin(), x, 0, k, rot=r, ton=tn, bul=bl)
# ---------- kalabalığın oyunu. Tek dizilim: gelir, çevresini sarar, karanlıkta yavaşça sokulur, kulağına iplik değince çöker
HALK = {     # halkadaki yer (X, Z) · geldiği X, vardığı an, süre · dinlerkenki yer (X, Z) · çökünce boyun yüksekliği · gülme evresi
 '18': ((-420, 110), (-1080, tHER+.72, 1.25), (-256, 90), 566, .0), '09': ((-645, 150), (-1330, tUSU+.10, 1.30), (-428, 130), 548, 1.3), '04': ((-225, 360), (-1150, tBAS+.55, 1.30), (-226, 330), 604, .7), '11': ((-545, 390), (-1350, tUSU+.18, 1.30), (-572, 360), 640, 2.9), '06': ((-800, 400), (-1500, tUSU+.32, 1.30), (-816, 420), 694, 2.1), '21': ((-860, 230), (-1560, tUSU+.45, 1.35), (-694, 300), 604, 1.0),
 '03': ((556, 150), None, (470, 170), None, 1.9), '20': ((590, 60), (1250, tHER+.80, 1.25), (600, 100), None, .4), '22': ((486, 330), (1300, tBAS+.62, 1.30), (520, 330), None, 2.5), 'k3': ((230, 420), (1020, tUSU+.20, 1.20), (600, 430), None, 1.1), '23': ((745, 190), (1420, tUSU+.05, 1.30), (760, 190), None, 3.3), '17': ((845, 260), (1500, tUSU+.38, 1.30), (850, 260), None, 3.6)}
SOL_ = ('18', '04', '09', '11', '21', '06')                # ipliğin sırası: kulaktan kulağa
EGIL = {'18': (-356, 60, 556), '03': (214, 66, 566), '04': (34, 372, 742), 'k3': (190, 420, 640)}      # E03 yakın planında yüzüne eğilenler
SUSMA = {'11': tBEN+.05, 'k3': tBEN+.35, '21': tBEN+.6, '06': tTOP-.05, '22': tTOP+.2, '04': tTOP+.55, '17': tTOP+.7, '09': tDEN-.1, '20': tDEN+.1, '03': tDEN+.35, 'bk': tDEN+.5, '18': tE3-.05, '23': tE3+.2, 'c1': tSUS+.40}
VAR = dict(zip(SOL_, sira(tANL+.50, tBSM+.06, tGEL+.04, min(tGEL+.62, tYAL-.42), tYAL+.05, tYAL+.64, ara=.30)))      # ipliğin kulağa değdiği an
def gulme(t, ev, g): h = .5+.5*math.sin(2*math.pi*4.9*t+ev*2.4); z = .5+.5*math.sin(2*math.pi*.9*t+ev*1.7); return g*(.35+.65*h)*(.6+.4*z), h
def ifade(ad, t, ev):
    """E02'de alay ve kahkaha, SUSMA anında donup kalma, sonra irkilme, kulağına iplik değince merak. -> (ifade, gülme sarsıntısı)"""
    ts = SUSMA.get(ad, tE3); s = float(sg(t, ts, ts+.16)); g = float(sg(t, tHER, tUSU))*(1-s) if ad != 'bk' else float(sg(t, tELL, tELL+.3))*(1-s); a, h = gulme(t, ev, g); f = Y.kar(Y.IF['alay'], Y.IF['kahkaha'], kis(a*1.15+.2*float(sg(t, tYAR-.1, tYAR+.2)))); f = Y.kar(f, Y.IF['sus'], s)
    if ad == 'bk' and t < tELL: f = dict(Y.IF['alay'], gul=.2, ag=0.)
    u = O.zarf(t, tDUS+.02, .08, .9, .5); f = Y.kar(f, Y.IF['irkil'], u); v = VAR.get(ad, tANL+.4); de = O.zarf(t, v-.02, .06, .22, .4); m = float(sg(t, v, v+.5)); f = Y.kar(f, Y.IF['merak'], m*(1-u)); f['ac'] = f['ac']*(1+.28*de); f['kas'] += .5*de; f['ac'] *= 1-O.kirpma(t, ev*3+.7, 3.1, yasak=[(tDUS-.1, tDUS+1.), (v-.1, v+.5), (tDON-.5, tDON+.1)])
    if ad == '09': q = O.zarf(t, tDON-.26, .20, .42, .3); f = Y.kar(f, Y.IF['irkil'], q)                      # donmadan hemen önce omuz yiyen
    return f, h*g
def kos(t, ta, sure):                                      # koşu: eşit hız, sonunda yavaşlar -> (yol payı, hız payı)
    u = kis((t-(ta-sure))/sure); w = max(0., u-.7); return ((u if u < .7 else .7+w-w*w/.6)/.85, 1. if 0 < u < .7 else max(0., 1-w/.3) if 0 < u < 1 else 0.)
@functools.lru_cache(64)
def halk(ad, t):
    """bir kişinin o andaki Yer'i (çizmeden)"""
    (X, Z), g, (X2, Z2), H2, ev = HALK[ad]; y1 = 1 if X < 0 else -1; f, h = ifade(ad, t, ev); sag = X < 0; ay = ad == '21'; yur, dY, rot = None, 0., 0.
    if g:
        s, v = kos(t, g[1], g[2])
        if s <= 0: return None, f
        dn = 1 if X > g[0] else -1; gen = .33; C = 2*gen*parca(KIM[ad][1]).boy*.42*KIM[ad][5]/.55; yol_ = abs(X-g[0])*s; yur = (yol_/C+ev*.31, gen*dn*min(1., v*1.2)); X = g[0]+(X-g[0])*s; rot = .085*dn*v; dY = (-14*abs(math.sin(math.pi*2*(yol_/C+ev*.31)))*v if KIM[ad][1] not in BD.BACAK else -5*v)
    eg, H_ = 0., None
    if ad in EGIL: eg = O.vur(t, tYAR+.10, .72, .1, .03)*(1-float(sg(t, tBEN+.1, tBEN+1.1))); x1, z1, h1 = EGIL[ad]; X, Z = X+(x1-X)*eg, Z+(z1-Z)*eg; H_ = dogal(ad)+(h1-dogal(ad))*eg
    so = float(sg(t, tE4+.15, tDUS-.15)); X, Z = X+(X2-X)*so, Z+(Z2-Z)*so; dY += -4*abs(math.sin(so*math.pi*4))*(0 < so < 1)      # karanlıkta yavaşça sokulurlar
    ir = O.vur(t, tDUS+.02+.03*(ev % 2), .16, 0, .15)*(1-float(sg(t, tNE-.2, tANL+.2))); co = 0.
    if H2: v = VAR[ad]; co = O.vur(t, v+.10, .62, .0, .06); H_ = dogal(ad)+(H2-dogal(ad))*co; X += 14*co*(ad == '18')
    it = float(sg(t, tDON-.36, tDON+.26)) if ad in ('18', '09') else 0.      # öne sokulan komşusunu dirsekler
    X += -44*ir*y1+(-30*it if ad == '18' else -34*it if ad == '09' else 0.); Z += 70*ir
    w = Yer(ad, X, Z, t, H_, dY=dY-5*h, rot=rot-.06*ir*y1+.015*math.sin(t*.9+ev)*(1-.5*co)+(-.07*it if ad == '18' else -.15*it if ad == '09' else 0.), egil=(.10-.06*h+.05*co-.09*ir)*y1-(.16*co if ad == '18' else 0.), bas=((.06-.10*h+.05*eg-.05*ir+.03*co)*y1+.014*math.sin(t*1.7+ev*2)-(.18*co if ad == '18' else 0.)-(.10*it if ad == '09' else 0.)), ayna=ay, yur=yur); return w, f
def uclar(k0, t): return {ad: ek1(k0, *w.nokta(*KULAK[ad]), w.Z) for ad in SOL_ for w in (halk(ad, t)[0],) if w is not None}
def ek1(k0, x, y, Z): k = kd(k0, Z); return (x-k[0])*k[2]+960, (y-k[1])*k[2]+540, k[2]      # sahne noktası -> ekran (1080p)
def halk_ciz(K, k0, ad, t, ton, bton, omuz, uc, gol):
    w, f = halk(ad, t)
    if w is None: return
    b = beden(t)[3](1216, 1950); hd = (b[0], b[1]); v = VAR.get(ad)
    if tADI < t < tDUS-.05: hd = (b[0]-20, b[1]-460)        # şeridi okurlar
    elif uc is not None and v and v-.75 < t < v+.05: k = kd(k0, w.Z); hd = ((uc[0]-960)/k[2]+k[0], (uc[1]-540)/k[2]+k[1])      # gelen ipliğin ucunu izler
    gu = O.zarf(t, tYAL-.02, .12, .75, .8); bt = np.array(u3(bton))*(1+gu*np.array((-.16, .04, .20))); eg = ad in EGIL and tYAR < t < tBEN+1.; kisi(K, k0, w, t, f, hd, ton, bt, omuz=omuz, golge=gol, bul=1.1*float(sg(k0[2], 2.2, 3.2))*eg)
# ---------- taklitçi: onun bağlı duruşunu taklit eder, çamura atlar, sonra çekilir
def taklitci(K, k0, t, ton, omuz, gol):
    if t < tALA-1.0: return
    X1, X2 = -540., -760.; s, v = kos(t, tALA+.12, 1.05); s2 = float(sg(t, tATLA+.18, tATLA+1.15)); v2 = math.sin(math.pi*s2); X = -980+(X1+980)*s+(X2-X1)*s2; w = math.sin(2*math.pi*2.1*t)*float(sg(t, tALA+.1, tALA+.3)*(1-sg(t, tATLA-.45, tATLA-.35))); u = (t-(tATLA-.40))/.40; zy = 4*78*u*(1-u) if 0 < u < 1 else 0.; ez = .05*math.exp(-9*(t-tATLA))*math.cos(22*(t-tATLA)) if t > tATLA else 0.
    gen = .30; C = 2*gen*parca('l_kisi_13').boy*.42*.80/.55; yur = ((X+980)/C, gen*min(1., v*1.2)) if s2 <= 0 else ((X1-X)/C, -gen*min(1., v2*1.3)); wY = Yer('13', X, 24-60*s2, t, dY=-zy+40*ez, rot=.05*v-.05*v2-.035*w, egil=-.16*float(sg(t, tALA, tALA+.4))*(1-.5*s2), bas=-.26-.10*w, yur=yur); kisi(K, k0, wY, t, ton=ton, omuz=omuz, golge=gol*(1-min(1., zy/90)))
# ---------- çocuk: önce önde hoplayarak güler; sonra (karanlıkta arkaya dolanmış) göremediği için hoplar, kepi fırlar
def hop(tau, sure, h): u = tau/sure; return 4*h*u*(1-u) if 0 < u < 1 else 0.
def cocuk_yeri(t):
    """-> (X, Z, zıplama, kepin başa göre kayması (x,y,rot), arkada mı)"""
    if t < tDUS+.5:
        s, v = kos(t, tBIR+.05, .95); g = 1-float(sg(t, SUSMA['c1']-.15, SUSMA['c1']+.1)); f = (t-tBIR+.05)*2.2; z = abs(math.sin(math.pi*f))*58*g if t > tBIR-.95 else 0.; return 980+(168-980)*s+70*(1-g), -56., z, (0., -7*max(0., math.cos(math.pi*f*2))*g, -.10+.10*math.sin(t*14)*g), False
    z = max(hop(t-a, .46, h) for a, h in zip(tHOP, (120, 175, 262))); q = t-tHOP[2]; kx, ky, kr = 0., -.10*z, -.10      # arkada bir taşın üstünde durur (ayağı hiç görünmez)
    if q > 0: q = min(q, .95); kx, ky, kr = 46*q, -(690*q-1010*q*q), -.10+5.2*q
    elif t > tHOP[1]: ky -= hop(t-tHOP[1]-.04, .40, 26)
    return -588., 520., z+80.+85*min(1., z/100), (kx, ky, kr), True
def cocuk(K, k0, t, ton, bton, omuz, gol):
    if t < tBIR-.95: return
    X, Z, z, (kx, ky, kr), arka = cocuk_yeri(t); f, h = ifade('c1', t, .3); a = min(1., max(0., z-80*arka)/70)
    if arka: f = Y.kar(Y.IF['merak'], Y.IF['irkil'], .55*a); f['gul'], f['ag'] = .35, .25+.35*a; s = 0.
    else: s = 1-float(sg(t, SUSMA['c1']-.15, SUSMA['c1']+.1))
    b = beden(t)[3](1216, 1950); w = Yer('c1', X, Z, t, dY=-z+(30 if not arka else 0), rot=.05*math.sin(t*14)*s+(.05*math.sin(t*9) if arka else 0.), bas=-.05 if not arka else .05, ayna=not arka); kisi(K, k0, w, t, f, (b[0], b[1]), ton, bton, omuz=omuz, golge=gol*(1-.7*a))
    k = kd(k0, Z); fx = -1 if w.ba else 1; hx, hy = w.nokta(1343, 2992); koy(K, 'sE_sac', hx, hy, k, sc=.90, rot=w.r, ayna=w.ba, ton=u3(bton)); koy(K, 'sE_kep', hx+kx, hy+ky, k, sc=.90, rot=w.r+kr*fx, ayna=w.ba, ton=u3(bton))
def onde(K, k0, t):                                        # en önde bizim yanımızdaki başlar: iri, bulanık, koyu
    g = float(sg(t, tUSU-.35, tUSU+.25)*(1-sg(t, tBIR-.35, tBIR+.05)))
    if g <= 0: return
    k = kd(k0, -400)
    for ad, X, Y_, sc, r, ev, ay in (('l_kisi_22_bas', -610, 60, 1.05, .06, 0., True), ('l_kisi_20_bas', 590, 70, 1.0, -.04, 2., False)): _, h = gulme(t, ev, 1.); koy(K, ad, X, Y_+300*(1-g)-9*h, k, sc=sc, rot=r+.05*h, ton=(.30, .25, .25), bul=4.6, ayna=ay)
def parmak(K, k0, t):
    g = float(sg(t, tADM-.15, tADM+.06))*(1-O.vur(t, tKAL+.02, .16, 0, 0))
    if g > .01: d = durtme(t); x, y = beden(t)[3](1196, 1926); koy(K, 'sE_parmak', x-104-26*(1-d)-330*(1-g), y+36+30*(1-g)+4*math.sin(t*9), kd(k0, -30), sc=1.12, rot=-.34+.05*(1-d), ayna=True)
# ---------- altın iplik: dudaktan çıkar, kulaktan kulağa atlar (ekran noktaları, 1080p)
def dudak(k, t): _, _, _, f, r = beden(t); dr, dx, dy = portre._donus('sinon', bas_egik(t)); c, s = math.cos(dr), math.sin(dr); u, v = 1186.5-1256, 1986-2008; return ek1(k, *f(1256+dx+u*c-v*s, 2008+dy+u*s+v*c), 0)
def atla(a, b, yk, n=30, ilk=False):                       # kulaktan dik çıkar, öteki kulağa dik iner: hiçbir yüzün önünden geçmez
    u = np.linspace(0, 1, n)[:, None]; a, b = np.asarray(a, float), np.asarray(b, float); d = b[0]-a[0]; p, q = a+((.42*d, -.95*yk) if ilk else (.06*d, -1.33*yk)), b+(-.06*d, -1.33*yk); return a*(1-u)**3+3*p*u*(1-u)**2+3*q*u*u*(1-u)+b*u**3
def iplik_yolu(k, t):
    """-> görünen noktalar ya da None. Her atlayış bir yay; kulakta küçük bir kıvrım"""
    if t <= tNE+.05: return None
    U = uclar(k, t); o = [np.array([dudak(k, t)[:2]])]; onc = o[0][0]; q = k[2]/2.1; T1 = [VAR[a] for a in SOL_]+[tDON_IP]; T_ = [tNE+.05]+[v+.12 for v in T1[:-2]]+[tDON-.32]; HE = [np.array(U[a][:2]) for a in SOL_]+[np.array(kral_kulak(k, t)[:2])]
    for i, (t0, t1, b) in enumerate(zip(T_, T1, HE)):
        if t <= t0: break
        u = (t-t0)/(t1-t0); u = kis(.30*sg(u, 0, .55)+.70*sg(u, .45, 1.)) if i == 0 else kis(u)**1.25 if i < len(HE)-1 else kis(u); ds = math.hypot(*(b-onc)); yk = 138*q if i == 0 else float(np.clip(44*q+.34*ds, 62*q, 150*q)) if i < len(HE)-1 else 285*q; y0_ = y = atla(onc, b, yk, 44, i == 0); n = max(2, int(round(1+u*43))); y = y[:n]
        if 0 < u < 1: m = u*43; j = int(m); y = np.vstack([y[:j+1], [y0_[j]*(1-m+j)+y0_[min(43, j+1)]*(m-j)]])
        o.append(y[1:]); 
        if u < 1: break
        r = 7.5*q; th = np.linspace(-math.pi*.5, math.pi*1.5, 14); o.append(np.stack([b[0]+r*np.cos(th), b[1]+r+r*np.sin(th)], 1)); onc = b
    return np.vstack(o)
def iplik_ciz(K, k0, t, P, a=1.):
    if P is None or a <= 0 or len(P) < 3: return
    e = P*S; F, E = K; pr = O.zarf(t, tYAL-.02, .12, .75, .8)*a; kal = 3.0*S*(1+.45*pr)
    if pr > 0: G = np.zeros((H//4, W//4), f32); cv2.polylines(G, [np.round(e/4*16).astype(np.int32)], False, 1., 2, cv2.LINE_AA, 4); G = cv2.resize(cv2.GaussianBlur(G, (0, 0), 13*S), (W, H)); F += G[..., None]*np.array((.10, .34, .62), f32)*1.4*pr
    cizgi(F, e, kal*1.9, (.05, .06, .10), .55*a, uc=(.5, .35)); cizgi(F, e, kal, np.array(ALTIN)*(1.08+.5*pr), a, uc=(.5, .35)); isik_noktasi(F, *P[-1], 12, .85*a*(1-float(sg(t, tDON_IP, tDON_IP+.3))), (.45, .80, 1.))
    if 0 < t-tYAL < 1.: j = int(kis((t-tYAL)/.75)*(len(P)-1)); isik_noktasi(F, *P[j], 26, 1.1*math.sin(math.pi*kis((t-tYAL)/.9)), (.40, .78, 1.))
# ---------- kral: ata son bakan. Donma başını yarı dönmüş yakalar
KRAL_X, KRAL_Z = -792., 220.
def kral_hali(t): u = float(sg(t, tDON-.30, tDON+.26)); return u, -.27+.33*u+.01*math.sin(t*1.1), (.45+.55*u, -1.+1.05*u), max(O.kirpma(t, 9, 3.3, yasak=[(tDON-.9, tDON+.8)]), .36*math.sin(math.pi*u)**1.5)
def kral_kulak(k0, t): u, r, _, _ = kral_hali(t); c, s = math.cos(r), math.sin(r); dx, dy = 852-893, 1912-1992; return ek1(k0, KRAL_X+33+dx*c-dy*s, -658+dx*s+dy*c, KRAL_Z)
@functools.lru_cache(1)
def kral_ust(): im, j, k = BD.ham_('p_priamos_govde', 6.); h = im.shape[0]; g = np.interp(np.arange(h)/h, (0, .70, .97, 1), (1, 1, 0, 0)).astype(f32); g = g*g*(3-2*g); im = im.copy(); im[..., 3] = (im[..., 3]*g[:, None]).astype(np.uint8); return BD.Turev('kral~u', im, k, j['x0'], j['y0'], j['mil'])
def kral(K, k0, t, ton):
    if ton < .02: return
    k = kd(k0, KRAL_Z); n = math.sin(t*1.6); kw = dict(ton=u3(ton)); u, r, bk, kp = kral_hali(t); koy(K, 'l_priamos_govde', KRAL_X, 0, k, ton=(1.30*ton, 1.02*ton, 1.02*ton)); koy(K, kral_ust(), KRAL_X+33, -658, k, **kw); portre._koy(K, 'p_priamos_bas', portre.yuz_priamos(bk, kp, .10+.10*math.sin(math.pi*u)), KRAL_X+33, -658-n, k, 1., r, kw)
# ---------- çamur
@functools.lru_cache(1)
def damlalar(): r = np.random.default_rng(31); return r.uniform(0, 1, (110, 5))
def damla(F, X, Y_, r, n, aci, renk, a=1., yum=0.):
    R = int(r*n*1.3+4+yum*3); x0, y0, x1, y1 = max(0, int(X)-R), max(0, int(Y_)-R), min(W, int(X)+R+1), min(H, int(Y_)+R+1)
    if x1-x0 < 2 or y1-y0 < 2: return
    m = np.zeros((y1-y0, x1-x0), np.uint8); cv2.ellipse(m, (int((X-x0)*16), int((Y_-y0)*16)), (max(8, int(r*n*16)), max(8, int(r/n**.4*16))), aci, 0, 360, 255, -1, cv2.LINE_AA, 4); w = m.astype(f32)/255
    if yum > .3: w = cv2.GaussianBlur(w, (0, 0), yum)
    w = w[..., None]*a; F[y0:y1, x0:x1] = F[y0:y1, x0:x1]*(1-w)+w*np.asarray(renk, f32)
def sicrat(K, k0, t, t0=None, x0=-40., guc=1., n_=110):
    u = t-(tDUSUS if t0 is None else t0)
    if not 0 < u < 1.0: return
    F, E = K; k = kd(k0, -14)
    for a, b, c, d, e in damlalar()[:n_]:
        th = -math.pi*(.06+.88*a); h = (420+760*b)*guc; x, y = x0-180*(a-.5)*guc+math.cos(th)*h*.62*u, 12+math.sin(th)*h*u+750*u*u
        if y > 40+30*c: continue
        r = (2.4+8.5*d**2.2)*k[2]*S*(1-.35*u); X, Yy = (x-k[0])*k[2]*S+W/2, (y-k[1])*k[2]*S+H/2; vx, vy = math.cos(th)*h*.62, math.sin(th)*h+1500*u; L = math.hypot(vx, vy)
        if -40 < X < W+40 and -40 < Yy < H+40: damla(F, X, Yy, r, min(3.2, 1+L/700), math.degrees(math.atan2(vy, vx)), np.array((.06, .095, .15))*(.7+.9*e)); isik_noktasi(F, (X-r*.3)/S, (Yy-r*.35)/S, max(.8, r*.30/S), .5, (.8, .86, .9))
CAM = [(1590, 230, 50, .03), (300, 210, 34, .06), (1760, 640, 62, .10), (460, 420, 20, .05), (170, 560, 46, .13), (1440, 480, 17, .08), (1700, 110, 20, .02)]
def camda(F, t):                                           # minenin camına gelen iri damlalar, ağır ağır süzülür
    for i, (x, y, r, g) in enumerate(CAM):
        u = t-tDUSUS-g
        if u <= 0 or t > tHER: continue
        a = 1-float(sg(t, tHER-.55, tHER-.15)); y2 = y+26*u+r*1.2*math.sin(u*1.3)**2; b = r*(1+.25*math.exp(-9*u))*S
        if u > .25: cizgi(F, [((x)*S, (y+r*.2)*S), ((x+2)*S, (y2-r*.2)*S)], b*.75, (.075, .105, .155), .55*a)
        damla(F, x*S, y2*S, b, 1.12, 90, (.055, .085, .135), .94*a, 1.6*S); damla(F, (x-r*.30)*S, (y2-r*.42)*S, b*.22, 1.6, -30, (.72, .78, .82), .75*a, 1.4*S); damla(F, (x+r*.22)*S, (y2+r*.42)*S, b*.40, 1.7, 0, (.17, .25, .36), .6*a, 3*S)
# ---------- zemin: ışık yerden ve gökten çekilir
KIYI = np.array([(600, 1770), (780, 1772), (900, 1800), (1010, 1850), (1120, 1920), (1210, 1960), (1290, 1955), (1400, 1905), (1500, 1845), (1560, 1880), (1700, 1915), (1880, 1905), (2050, 1800), (2140, 1860), (2280, 1930), (2420, 1985), (2700, 1995), (2705, 2540), (2850, 2600), (3010, 2590), (3150, 2500), (3260, 2440), (3440, 2420), (3700, 2460), (4000, 2470)], np.float64)      # levhada çayırın üst sınırı
def zemin(t, k, kb):
    a, b = yer_karasi(t), karanlik(t)
    if b > .995: K = kara(); K[0][:] = LAC; return K
    K = levha('levha_z').ciz(kb, kenar=cv2.BORDER_REPLICATE); F, E = K
    if t < tE4: ex, ey = ek_(k, -20, -300); d = np.sqrt(((xx-ex)/(W*.46))**2+((yy-ey)/(H*.62))**2); F *= (1-.46*np.clip(d-.42, 0, 1)*float(sg(t, tELL, tUSU)))[..., None]      # genç adam ışıkta, çevresi bir ton koyu
    if a > 0 or b > 0:
        X = (xx[0]/S-960)/kb[2]+kb[0]; ks = ((np.interp(X, KIYI[:, 0], KIYI[:, 1])-kb[1])*kb[2]+540)*S; alt = np.clip((yy-ks[None])/(14*S)+.5, 0, 1); sx, sy = ek_(k, -20, 0); d = np.sqrt(((xx-sx)/1.9)**2+(yy-sy)**2)/(H*1.05); ka = np.clip((a*1.35-d)/.30, 0, 1)*alt; h = np.clip((ks[None]-yy)/(H*.62), 0, 1.2); m = np.maximum(ka, np.clip((b*1.5-h)/.30, 0, 1)*(1-alt))*.985; F *= (1-m)[..., None]; F += m[..., None]*LAC; E[..., 0] *= 1-m
    return K
AT_X, AT_Z, AT_SC = -700., 1500., 1.0
def atciz(K, k, t, g):
    if g < .01: return
    ka = kd(k, AT_Z); ac = .085*O.vur(t, tBAK, .55, .1, .10) if t > tBAK-.3 else 0.; F = K[0]; Fk = F.copy() if g < 1 else None
    yr = at(K, ka, AT_X, 0, AT_SC, bakis=O.gec(t, [(T0, SAG), (tATA, (.95, .55))], .3, 0, .05), kirp=O.kirpma(t, 5, 3.7, yasak=[(tDON-.7, tDON+.2)]), bas=.015*math.sin(t*.7)+.035*O.vur(t, tATA, .4, .1, .1), ac=kis(ac, 0, 1), t=t); ux, uy = yr((2134, 2874)); mizrak(K, ka, ux, uy, .012*math.sin(t*2.1), sc=AT_SC)
    if Fk is not None: F *= g; F += Fk*(1-g)
def serit_(K, k, t):
    """ad şeridi kareye tam iner ama bize arkasını döner: herkes okur, biz minenin içinden görünen bulanık lekeleri görürüz (F2'deki "Benim adımdı" şeridinin aynısı)"""
    u = O.vur(t, tSOY-.10, .32, 0, .14)*(1-float(sg(t, tDUS-.04, tDUS+.14))); q = 1.80/3.55; sx, sy = 1314., -150+318*u+3*math.sin(t*2.1); r = .10*(1-u)+.035+.012*math.sin(t*3); k0 = (960., 540., 1.); F = K[0]
    if u <= .01: return
    koy(K, 'l_serit_bos', sx, sy, k0, sc=3.55*q, rot=r, sx=-.86, golge=.5, gx=8, gy=14, gb=10); c, s = math.cos(r), math.sin(r); L = np.zeros((H//4, W//4), np.uint8)
    for dx, eg, h in ((-300, .3, 74), (-196, -.35, 82), (-150, .35, 82), (-52, 0, 78), (4, -.5, 84), (60, 0, 78), (150, .9, 70), (206, 0, 78), (296, 0, 80), (322, -.6, 84)): P_ = [((dx+eg*h*v)*q, h*q*v) for v in (-.5, .5)]; P_ = [(int((sx+a*c-b*s)*S*4), int((sy+a*s+b*c)*S*4)) for a, b in P_]; cv2.line(L, P_[0], P_[1], 255, max(1, int(17*q*S/4)), cv2.LINE_AA, 4)
    F *= 1-cv2.resize(cv2.GaussianBlur(L, (0, 0), 2.2*S), (W, H), interpolation=cv2.INTER_LINEAR).astype(f32)[..., None]/255*.62
def kare(t, don=None):
    k = kam_(t); kb = kam_b(t); kar_, yk = karanlik(t), yer_karasi(t); son = float(sg(t, tDON+.42, tSON-.14)); K = zemin(t, k, kb); F, E = K; gec_ = t > (tE4+tADI)/2
    ga = .76-.02*gec_; gt = (np.array((1.04, 1., .97))*ga*(1-.80*max(kar_, .75*yk))); bt = np.array((1.02, 1., .99))*(.86+.12*kar_+.06*gec_); om = .95*max(kar_, .55*yk); gol = .55*(1-max(kar_, yk)); genc = 1.05+.07*float(sg(t, tDON-.45, tDON-.08))
    L = []                                                  # (Z, çizim): uzaktan yakına
    if t > tE5-.35: atciz(K, k, t, 1-kar_)
    IP = iplik_yolu(k, t); uc = None if IP is None else IP[-1]
    if t > tHER-.6 or t > tE1: L += [(HALK[ad][0][1] if not gec_ else HALK[ad][2][1], lambda ad=ad: halk_ciz(K, k, ad, t, gt, bt, om, uc, gol)) for ad in HALK]
    elif t > tYAK: L += [(130, lambda: halk_ciz(K, k, '03', t, gt*1.1, bt, 0., None, gol))]
    if tALA-1.1 < t < tDUS: L += [(24, lambda: taklitci(K, k, t, gt, om, gol))]
    if tBIR-1. < t < tDUS+.5: L += [(-56, lambda: cocuk(K, k, t, gt*1.12, bt*1.05, om, gol))]
    if t > tE5-.3:
        g6 = 1-kar_; L += [(520, lambda: cocuk(K, k, t, np.array((1., 1., 1.))*.92*g6+.0, .98*g6, 0., 0.) if g6 > .05 else None), (KRAL_Z, lambda: kral(K, k, t, .90*g6))]
    def bas_():                                             # çamur birikintisi, çoban, ip, genç adam
        g = 1-.95*yk
        if t < tDUS+.3: koy(K, 'sE_golcuk_a', -34, 14, k, ton=u3(g)); temas(F, k, -20, 0, 330, .5*float(sg(t, tDUSUS-.1, tDUSUS))*g)
        d_ = beden(t)[3](*DUGUM); ct, cb = gt*1.12 if t > tE1 else np.array((1., 1., 1.))*(1-.14*float(sg(t, tELL, tE1))), bt if t > tE1 else np.array((1., 1., 1.))*.95; coban(K, k, t, d_, ct, cb, om)
        if son > 0: F[:] = F*(1-son)+son*(np.array((.10, .045, .03), f32)*(1-.45*np.clip(uu**2*.5+vv**2*.6, 0, 1))[..., None]); E[..., 0] *= 1-son
        sinon(K, k, t, don, camur=float(sg(t, tDUSUS-.01, tDUSUS+.10))*(1-son), ton=genc if t > tE1 else 1.)
        if son < .5: coban(K, k, t, d_, ct, cb, om, on=True)
        if t < tDUS+.3: koy(K, 'sE_golcuk_o', -34, 16, k, a=float(sg(t, tDUSUS-.12, tDUSUS)), ton=u3(g))
        if t < tE1: sicrat(K, k, t)
        if tATLA-.02 < t < tATLA+1.: sicrat(K, k, t, tATLA, -540., .55, 46)
    L += [(0, bas_)]
    for _, f in sorted(L, key=lambda q: -q[0]): f()
    iplik_ciz(K, k, t, IP, 1-son); parmak(K, k, t); onde(K, k, t); F, E = K
    if t < tHER: camda(F, t)
    isikla(K, t, kf(t, [(T0, .4), (tE1, -.3), (tE3, 0.), (tART, -.5), (tDON, -.2)]), -.45, guc=.85*(1-.45*kar_), altin=1., cam=.55*(1-kar_))
    if tADI-.1 < t < tNE: serit_(K, k, t)
    F = parla(F, .84, 16, .30); F = yolbul(F, kam_, t, 30, .16 if tYAK+.3 < t < tE1 or tALA < t < tE3 else .5);      # uzun çekilme ve sokulmada kısa enstantane: her kare okunur
    return bitir(F, int(t*30), ken=1.)
def _don_yuz(): x, y, w = yuz_yeri(tDON, kam_(tDON)); return (round(x, 1), round(y, 1), round(w, 1))
DON_YUZ = _don_yuz()
