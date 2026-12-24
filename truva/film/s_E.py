"""E: Esir. Kalabalık alayla başlar, atı unutarak biter. Bütün sahne tek bir derinlikli meydanda geçer (sahne birimi = levha birimi; X sağ, Y aşağı, yer Y=0, Z bizden uzağa; genç adam X=0 Z=0).
Vuruşlar (hepsi söze bağlı):
  E01 savrulma bağlı ellere oturur; "yakalamıştı"da çoban ipi asılır, düğüm sıkışır. "Elleri bağlı": omzundan iterler, elleri bağlı olduğu için tutunamaz, dizüstü çamura düşer; "üstü başı" sıçrar, cama da gelir.
  E02 "üşüştü": iki yandan koşup çevresini sararlar; "alay": biri onun duruşunu taklit eder; "birbiriyle yarışıyordu": taklitçi de kendini dizlerinin üstüne atar, çocuk zıplar, parmak dürter. Ortadaki kıpırdamaz.
  E03 kahkahanın içinden eğik başa giriş; "kaldırdı": göz ilk kez görünür, parmak kaçar. "toprak": ayağının altından ışık çekilir; "deniz": deniz, kale ve AT kararır. Yalnız yüzler kalır.
  E04 kahkahalar tek tek söner, en son çocuk; bir saniye yalnız ip sallanır.
  E05 "Adını söyledi": üst kenarda şeridin alt ucu; bütün gözler onu okur, biz okuyamayız. "Düşmanınızım": ayağa kalkar, kalabalık irkilir, sopalar kalkar. "anlatacağım": dudağından kıl gibi altın iplik; sopalar iner, gözler ipliğin ucunu izler. "yalan": iplik parlar, yüzler altına boyanır.
  E06 ışık geri gelir, kamera çekilir: at hep oradaymış, herkesin sırtında. "kimse": son baş da döner. "bakmıyordu": kapak bir parmak aralanır. DONMA 1: genç adam bize bakar.
  Sonra dünya kararır, yalnız portresi kalır (F'nin ilk karesi).
Yüzler: s_E_yuz.py. Parçalar: s_E_parca.py."""
from motor import *
from zaman import A, Z as ZZ, DURMA
import oyun as O, portre, s_E_yuz as Y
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
tGEC = (tE4+.30, max(tADI+.08, tE4+.6))                    # karanlıkta yer değiştirme (halka -> dinleyenler)
# ---------- kamera: (X, Y, q) genç adamın düzlemi (Z=0); başka derinlikte q küçülür/büyür
KAM = [(T0-.12, (900, -470, 5.2)), (tCOB+.18, (34, -430, 6.0), cik), (tYAK-.10, (30, -428, 6.4), io), (tYAK+.16, (46, -430, 6.0), cik), (tELL-.42, (40, -430, 6.2), io), (tELL+.02, (30, -432, 1.24), git), (tDUSUS-.12, (0, -420, 1.30), io), (tDUSUS+.40, (-62, -150, 2.6), cik), (tE1+.05, (-66, -138, 2.85), io),
       (tHER+.06, (0, -430, .98), git), (tUSU+.25, (-6, -432, .90), io), (tBIR, (-20, -436, .95), io), (tE2-.05, (-10, -446, 1.02), io), (tADM+.10, (-96, -540, 3.5), git), (tKAL+.5, (-92, -556, 3.7), io), (tBEN-.02, (-88, -560, 3.85), io), (tBEN+.50, (-10, -430, .96), git), (tDEN+.15, (-16, -440, 1.0), io), (tSUS+.10, (-40, -590, 1.38), io), (tE4+.3, (-44, -600, 1.46), io),
       (tADI+.10, (-196, -606, 2.35), git), (tDUS-.08, (-196, -616, 2.45), io), (tDUS+.40, (-226, -672, 2.1), cik), (tNE-.05, (-216, -690, 2.25), io), (tANL+.1, (-170, -712, 2.95), git), (tBSM, (-196, -712, 2.9), io), (tYAL, (-262, -704, 2.4), io), (tE5-.10, (-262, -706, 2.45), io), (tART+.42, (-440, -872, 1.27), io), (tDON, (-440, -876, 1.33), io), (tDON+.001, (-440, -876, 1.33)), (tSON-.10, (38.6, -748.3, 4.5), git)]
def kam_(t):
    x, y_, z = yol(t, KAM); a, b = el(t, 2.2, 21); s = O.sars(t, [(tYAK, 15.), (tELL+.10, 8.), (tDUSUS, 26.), (tUSU, 9.), (tDUS, 12.)]); g = 1-float(sg(t, tSON-.35, tSON-.1)); return x+(a+s[0])*g/z, y_+(b+s[1])*g/z, z
def kd(k, Z): return (k[0], k[1], FO/(Z+FO/k[2]))
KAMB = [(T0-.12, (2100, 2480, 1.5)), (tCOB+.18, (1700, 2470, 1.55), cik), (tELL-.42, (1700, 2470, 1.6), io), (tELL+.02, (1720, 2370, 1.0), git), (tDUSUS-.12, (1715, 2372, 1.02), io), (tDUSUS+.40, (1700, 2470, 1.25), cik), (tE1+.05, (1698, 2474, 1.30), io), (tHER+.06, (1722, 1800, .98), git), (tE2-.05, (1722, 1796, 1.0), io), (tADM+.10, (1660, 1760, 1.2), git), (tBEN-.02, (1662, 1758, 1.22), io),
        (tBEN+.50, (1722, 1800, .98), git), (tE4+.3, (1722, 1796, 1.0), io), (tE5-.10, (2030, 1590, .86)), (tART+.42, (2030, 1575, .75), io), (tDON, (2030, 1572, .765), io)]
def kam_b(t): return yol(t, KAMB)                          # arkadaki levha: çayır yakın planda, deniz ve kale geniş planda
# ---------- ışık: "toprak"ta yerden, "deniz"de gökten çekilir; E06'da geri gelir
def karanlik(t): return float(sg(t, tDEN+.1, tE3+.25)*(1-sg(t, tE5-.10, tART+.35)))
def yer_karasi(t): return float(sg(t, tTOP-.02, tTOP+.9)*(1-sg(t, tE5-.10, tART+.2)))
LAC = np.array((.085, .040, .028), f32)
# ---------- kalabalık. kim: (yüz tarifi ya da ham baş, gövde, boynun alındığı parça, gövde aynası, baş aynası, gövde ölçeği, başın oranı, boyun kayması)
KIM = {'09': ('09', 'l_kisi_09', 'l_kisi_09_bas', 0, 0, .80, 1., 0), '04': ('04', 'l_kisi_07', 'l_kisi_07_bas', 1, 0, 1.10, 1., 0), '18': ('18', 'l_kisi_18', 'l_kisi_18_bas', 0, 0, .84, 1., 0), '06': ('06', 'l_kisi_12', 'l_kisi_12_bas', 0, 0, .86, 1.26, 26), '11': ('11', 'x_kisi_02', 'x_kisi_02_bas', 0, 0, 1.0, .88, 0), '19': ('19', 'x_kisi_03', 'x_kisi_03_bas', 1, 0, 1.08, .80, 34),
       '03': ('03', 'l_kisi_03', 'l_kisi_03_bas', 0, 0, 1.12, 1., 0), '20': ('20', 'l_kisi_20', 'l_kisi_20_bas', 0, 0, .84, 1., 0), '23': ('23', 'l_kisi_23', 'l_kisi_23_bas', 0, 0, .86, 1., 0), '22': ('22', 'l_kisi_05', 'l_kisi_05_bas', 0, 0, 1.06, .80, 0), '17': ('17', 'l_kisi_17', 'l_kisi_17_bas', 0, 0, .85, 1., 0), 'c1': ('c1', 'x_kisi_01', 'x_kisi_01_bas', 0, 0, .86, 1.10, 0), 'k3': ('k3', 'x_kisi_03', 'x_kisi_03_bas', 0, 0, 1.05, 1., 0),
       'x9': ('x9', 'l_kisi_08', 'l_kisi_08_bas', 1, 0, 1.0, .92, 92), '13': ('l_:l_kisi_13_bas', 'l_kisi_13', 'l_kisi_13_bas', 0, 0, .86, 1., 0), '15': ('l_:l_kisi_15_bas', 'l_kisi_15', 'l_kisi_15_bas', 0, 0, .84, 1., 0), '21': ('l_:l_kisi_21_bas', 'l_kisi_21', 'l_kisi_21_bas', 0, 0, .84, 1., 0), '08': ('l_:l_kisi_08_bas', 'l_kisi_08', 'l_kisi_08_bas', 0, 0, 1.05, 1., 0), '05': ('l_:l_kisi_05_bas', 'l_kisi_05', 'l_kisi_05_bas', 0, 0, 1.06, 1., 0)}
@functools.lru_cache(None)
def dogal(ad):                                             # boynun yerden yüksekliği
    _, gv, by, _, _, s0, _, dy = KIM[ad]; return (parca(gv).mil[1]-parca(by).mil[1]-dy)*s0 if gv else 700.
def u3(q): return (float(q),)*3 if np.isscalar(q) else tuple(float(v) for v in q)
def kisi(K, k0, ad, X, Z, t, H_=None, dY=0., rot=0., bas=0., f=None, hedef=None, ton=1., bton=None, bul=0., ayna=False, kuk=True, egil=0., bas_sx=1., bas_ters=False, golge=0.):
    """bir kişi: gövde + baş. H_: boyun yüksekliği (verilmezse ayakta); rot: ayaktan eğim; egil: belden (kukla, sağ +); bas: başın ek dönmesi; f: ifade; hedef: baktığı sahne noktası; ton/bton: gövde ve baş ışığı"""
    yz, gv, by, ga, ba, s0, sb, ndy = KIM[ad]; k = kd(k0, Z); ga, ba = bool(ga) != ayna, bool(ba) != ayna; fx = -1 if ga else 1; Y0 = dY+(0. if H_ is None else dogal(ad)-H_); bton = ton if bton is None else bton
    if k[2] <= 0 or k[2] > 40 or abs((X-k[0])*k[2]) > 960+300*k[2]: return
    if gv:
        p = parca(gv); n = parca(by).mil; m = p.mil
        if kuk: P, Q = O.omurga(p, t, egil*fx, 0., 1., O.hash_(ad)); nx, ny, na = O.tasi(P, Q, n[0], n[1]+ndy); kw = dict(kukla=(P, Q))
        else: nx, ny, na, kw = n[0], n[1]+ndy, 0., {}
        if max(u3(ton)) > .012: koy(K, p, X, Y0, k, sc=s0, rot=rot, ayna=ga, ton=u3(ton), bul=bul, golge=golge, **kw)
        dx, dy = (nx-m[0])*s0*fx, (ny-m[1])*s0; c, s = math.cos(rot), math.sin(rot); HX, HY, r = X+dx*c-dy*s, Y0+dx*s+dy*c, rot+na*fx+bas
    else: HX, HY, r = X, Y0-dogal(ad), rot+bas
    if bas_ters: ba = not ba
    sh = s0*sb
    if yz.startswith('l_:'): b = parca(yz[3:])
    else:
        f = dict(f or Y.IF['duz'])
        if hedef is not None: gx, gy = kis((hedef[0]-HX)/170, -1, 1), kis((hedef[1]-(HY-60*s0))/170, -1, 1); c, s = math.cos(-r), math.sin(-r); gx, gy = gx*c-gy*s, gx*s+gy*c; f['bx'], f['by'] = gx*(-1 if ba else 1), gy
        b = Y.yuz(yz, f, k[2]*S*sh)
    koy(K, b, HX, HY, k, sc=sh, rot=r, sx=bas_sx, ayna=ba, ton=u3(bton), bul=bul); return HX, HY, r
# ---------- genç adam
def sinon_yeri(t):
    """(X, Y, eğim): ayakta sürüklenir, itilir, dizüstü düşer; "Düşmanınızım"da kalkar"""
    cek = O.vur(t, tYAK, .10, 0, .3)*(1-float(sg(t, tYAK+.12, tYAK+.5))); it = float(sg(t, tELL-.02, tELL+.30)); d = gir(kis((t-(tDUSUS-.30))/.30)); sek = math.exp(-9*(t-tDUSUS))*math.sin(26*(t-tDUSUS)) if t > tDUSUS else 0.
    kalk = O.vur(t, tDUS, .42, .06, .05); X = 14*cek-22*it-46*d; Y_ = 196*d-7*sek-196*kalk; rot = .012*cek-.10*it-.10*d+.15*float(sg(t, tDUSUS, tDUSUS+.5))+.05*float(sg(t, tDUS, tDUS+.4))+.004*gur(t, 3, .7); X += 68*kalk; return X, Y_, rot
DURT = [tADM+.12, tADM+.34]                                # parmağın iki dürtüşü
def durtme(t): return max(O.zarf(t, q-.05, .05, .01, .12) for q in DURT)
def bas_egik(t): return 1.15*(1-O.vur(t, tKAL, .55, .08, .05))-.14*durtme(t)
def goz_durumu(t, don):
    """(bakış, kırpma)"""
    if don is not None: return (0., 0.), max(0., 1-abs(don-.55)/.09)
    b = kf(t, [(tKAL, (-.35, 1.)), (tKAL+.42, (-1., -.15)), (tTOP-.12, (-1., -.1)), (tTOP+.06, (-.5, 1.)), (tDEN-.10, (-.5, 1.)), (tDEN+.08, (-.7, -.7)), (tE3, (-1., -.1)), (tADI, (-1., 0.)), (tNE, (-1., .1)), (tBSM, (-1., 0.))]); kap = 1-O.vur(t, tKAL+.10, .30, 0, .0); return b, max(kis(kap, 0, 1), O.kirpma(t, 2, 2.9, yasak=[(tKAL-.2, tKAL+1.), (tADI-.1, tDUS+.6), (tYAL-.2, tYAL+.9), (tART-.2, tDON+.6)]))
def agzi(t):
    if tBEN-.05 < t < tE3-.18: return .72*portre.soz_agzi(t, 'E03')
    if tSOY-.05 < t < tSOY+.42: return .45*abs(math.sin((t-tSOY)*15))
    if tDUS-.05 < t: return .72*portre.soz_agzi(t, 'E05')*(0. if A('E05@dedi')-.03 < t < A('E05@bunu')-.05 else 1.)
    return 0.
def sinon(K, k, t, don=None, camur=1., ton=1.):
    X, Y_, rot = sinon_yeri(t); q = k[2]; maske = None
    if Y_ > 6: yy0 = (0-k[1])*k[2]*S+H/2; maske = np.clip((yy0+(5*np.sin(xx/S/31+1)+3*np.sin(xx/S/13))*k[2]*S*.5-yy)/max(1., 1.6*S)+.5, 0, 1).astype(f32) if yy0 < H+20 else None
    n = 1.2*math.sin(t*2.0); tn = u3(ton); koy(K, 'sE_sinon', X, Y_, k, rot=rot, maske=maske, ton=tn, golge=.35, gx=14, gy=6, gb=12)
    if camur > 0: koy(K, 'sE_sinon_camur', X, Y_, k, rot=rot, maske=maske, a=camur, ton=tn)
    c, s = math.cos(rot), math.sin(rot); don_ = lambda x, y: (X+(x-1262)*c-(y-2690)*s, Y_+(x-1262)*s+(y-2690)*c); bk, kr = goz_durumu(t, don); e = bas_egik(t); dr, dx, dy = portre._donus('sinon', e)
    if q > 3.2 and t < tELL: koy(K, 'l_sinon_eller', *don_(1266, 2262), k, rot=rot, ton=tn)
    if q > 1.9 and t > tHER: koy(K, 'p_sinon_govde', *don_(1256, 2008-1.4*n), k, rot=rot, ton=tn)
    if (don_(1256, 2008)[1]-k[1])*q > -540-60*q: portre._koy(K, 'p_sinon_bas', portre.yuz_sinon(bk, kr, agzi(t)), *don_(1256+dx, 2008+dy-1.0*n), k, 1., rot+dr, dict(ton=tn))
    return don_
def yuz_yeri(t, k0):                                       # yüzün ekran yeri ve genişliği (M sahnesi büyütür)
    X, Y_, rot = sinon_yeri(t); c, s = math.cos(rot), math.sin(rot); u, v = 1216-1262, 1950-2690; return (X+u*c-v*s-k0[0])*k0[2]+960, (Y_+u*s+v*c-k0[1])*k0[2]+540, 74*k0[2]
# ---------- ip ve çoban
def coban(K, k0, t, X=196., Z=14., ton=1., bton=None):
    k = kd(k0, Z); cek = O.vur(t, tYAK, .10, .25, .3)*(1-float(sg(t, tYAK+.25, tYAK+.8))); it = O.zarf(t, tELL-.10, .16, .06, .4); f, h = ifade('bk', t, .9); r = .02*cek-.05*it+.012*h; x = X+10*cek-20*it
    koy(K, 'sE_bekci', x, 0, k, rot=r, ton=u3(ton), golge=.3); ex, ey = x+56, -428.; ra = -.10*cek+.16*it; koy(K, 'sE_bekci_kol', ex+16*cek-54*it, ey+4*it, k, rot=ra, ton=u3(ton))
    if k[2] < 4: f['bx'], f['by'] = -.8, .5 if t < tDUS else 0.; koy(K, Y.yuz('bk', f, k[2]*S), x+44, -678-4*h, k, rot=r+.02*math.sin(t*1.7)-.06*h, ton=u3(ton if bton is None else bton))
    return ex+16*cek-54*it-138, ey+20+14*cek
def halat(K, k0, t, el_, dugum, ton=1.):
    g = kf(t, [(T0, .45), (tYAK-.02, .35), (tYAK+.05, 1.), (tELL-.2, .8), (tELL+.2, .3), (tDUSUS, .1), (tHER, .5), (tE4, .55), (tDUS, .3), (tART, .05)]); O.ip(K, kd(k0, 6), [dugum, el_], kalin=7.2, gergin=g, t=t, titre=3.2*math.exp(-5*(t-tYAK)) if t > tYAK else .5*math.sin(t*1.3), sark=120, renk=tuple(np.array((.30, .52, .67))*ton), koyu=(.07, .08, .11))
# ---------- kalabalığın oyunu: halka (E02-E04), sonra dinleyenler (E05-E06)
HALKA = {     # X, Z, geldiği yan (+1 sağ), geliş anı, gülme evresi
 '18': (-590, 40, -1, tHER+.02, .0), '09': (-790, 130, -1, tBAS-.05, 1.3), '06': (-372, 240, -1, tHER+.22, 2.1), '11': (-690, 340, -1, tUSU-.1, 2.9), '04': (-205, 380, -1, tBAS+.16, .7), 'x9': (-900, 330, -1, tUSU+.05, 1.0),
 '03': (398, 130, 1, tHER+.05, 1.9), '20': (560, 60, 1, tBAS+.02, .4), '22': (470, 300, 1, tBAS+.20, 2.5), '17': (850, 240, 1, tUSU, 3.6), 'k3': (190, 430, 1, tUSU-.05, 1.1), '23': (740, 180, 1, tHER+.30, 3.3)}
EGIL = {'18': (-318, 52, 590), '03': (232, 60, 560), '04': (4, 390, 735), '06': (-470, 300, 600), '11': (-600, 340, 620)}       # E03 yakın planında yüzüne eğilenler
DINLE = {     # karanlıkta dinleyenler: X, Z, boyun yüksekliği, başın eğimi, ayna
 'c1': (-232, 60, 528, -.05, False), '18': (-372, 116, 596, -.20, False), '09': (-592, 130, 610, .06, False), '04': (-470, 300, 690, .04, False), '11': (-232, 330, 672, .05, False), '06': (-722, 340, 716, .02, False), 'x9': (-845, 600, 790, .0, False), '22': (-215, 660, 800, .0, True), '03': (400, 160, 760, 0., False)}
SUSMA = {'11': tBEN+.05, 'k3': tBEN+.35, 'x9': tBEN+.6, '06': tTOP-.05, '22': tTOP+.2, '04': tTOP+.55, '17': tTOP+.7, '09': tDEN-.1, '20': tDEN+.1, '03': tDEN+.35, 'bk': tDEN+.5, '18': tE3-.05, '23': tE3+.2, 'c1': tSUS+.40}
def gulme(t, ev, g): h = .5+.5*math.sin(2*math.pi*4.9*t+ev*2.4); z = .5+.5*math.sin(2*math.pi*.9*t+ev*1.7); return g*(.35+.65*h)*(.6+.4*z), h
def ifade(ad, t, ev):
    """E02'de alay ve kahkaha, SUSMA anında donup kalma, sonra irkilme, merak. -> (ifade, gülme sarsıntısı)"""
    ts = SUSMA.get(ad, tE3); s = float(sg(t, ts, ts+.16)); g = float(sg(t, tHER, tUSU))*(1-s) if ad != 'bk' else float(sg(t, tELL, tELL+.3))*(1-s); a, h = gulme(t, ev, g); f = Y.kar(Y.IF['alay'], Y.IF['kahkaha'], kis(a*1.15+.2*float(sg(t, tYAR-.1, tYAR+.2)))); f = Y.kar(f, Y.IF['sus'], s)
    if ad == 'bk' and t < tELL: f = dict(Y.IF['alay'], gul=.2, ag=0.)
    u = O.zarf(t, tDUS+.02, .08, .9, .5); f = Y.kar(f, Y.IF['irkil'], u); m = float(sg(t, tNE+.1, tANL+.2)); f = Y.kar(f, Y.IF['merak'], m*(1-u)); f['ac'] *= 1-O.kirpma(t, ev*3+.7, 3.1, yasak=[(tDUS-.1, tDUS+1.), (tDON-.5, tDON+.1)]); return f, h*g
def halkadaki(K, k0, ad, t, ton, bton):
    X, Z, yn, ti, ev = HALKA[ad]
    if t < ti-.02: return
    u = cik((t-ti)/.62); hop = abs(math.sin((t-ti)*11))*34*(1-u); f, h = ifade(ad, t, ev); sag = X < 0; y1 = 1 if sag else -1; H_ = None; sx, sy, _ = sinon_yeri(t); eg = 0.
    if ad in EGIL: eg = O.vur(t, tYAR+.05, .5, .1, .05)*(1-float(sg(t, tBEN-.05, tBEN+.45))); x1, z1, h1 = EGIL[ad]; X, Z = X+(x1-X)*eg, Z+(z1-Z)*eg; H_ = dogal(ad)+(h1-dogal(ad))*eg
    kisi(K, k0, ad, X+yn*(1-u)*760, Z, t, H_, dY=-hop-5*h, rot=.10*(1-u)*yn+.02*math.sin(t*2+ev), egil=(.10-.06*h)*y1, bas=(.06-.10*h+.05*eg)*y1+.02*math.sin(t*3.1+ev*2), f=f, hedef=(sx-20, sy-740), ton=ton, bton=bton, golge=.25, bul=2.2*eg*float(k0[2] > 2))
def dinleyen(K, k0, ad, t, ton, bton):
    X, Z, H1, e, ay = DINLE[ad]; ev = HALKA.get(ad, (0, 0, 0, 0, 1.7))[4]; f, h = ifade(ad, t, ev); ir = O.vur(t, tDUS+.02+.03*(ev % 2), .16, 0, .15)*(1-float(sg(t, tNE+.1, tANL+.5))); ya = float(sg(t, tNE+.2, tBSM+.6))+.55*O.vur(t, tKIM, .35, .1, .1); sx, sy, _ = sinon_yeri(t); hd = (sx-60, sy-740); y1 = 1 if X < 0 else -1
    if tNE+.15 < t < tYAL: P = iplik_yol(t); hd = tuple(P[min(len(P)-1, int(iplik_u(t)*(len(P)-1)))])
    if tADI < t < tDUS-.05: hd = (sx-20, sy-1200)           # şeridi okurlar
    gu = O.zarf(t, tYAL-.02, .12, .75, .8); bt = np.array(u3(bton))*(1+gu*np.array((-.16, .04, .20)))
    kisi(K, k0, ad, X-(46*ir-14*ya)*y1, Z+130*ir-14*ya, t, H1+26*ir-10*ya, rot=(-.07*ir)*y1+.015*math.sin(t*.9+ev), egil=(-.10*ir+.08*ya)*y1, bas=e+(-.06*ir+.05*ya)*y1+.012*math.sin(t*1.7+ev*2), f=f, hedef=hd, ton=ton, bton=bt, ayna=ay)
def taklitci(K, k0, t, ton):
    """onun duruşunu taklit eden adam: elleri arkada, başı eğik; sonra o da kendini yere atar"""
    if not tALA-.4 < t < tE4+.2: return
    u = cik((t-(tALA-.32))/.42); d = gir(kis((t-(tBIR+.02))/.26)); sek = math.exp(-8*(t-tBIR-.28))*math.sin(22*(t-tBIR-.28)) if t > tBIR+.28 else 0.; kac = float(sg(t, tTOP, tDEN)); w = math.sin(2*math.pi*2.1*t)*(1-kac)*float(sg(t, tALA, tALA+.2)); X = -286-560*(1-u)-170*kac; k = kd(k0, -70); dY = -abs(math.sin((t-tALA)*10))*26*(1-u)+205*d-9*sek
    yy0 = (0-k[1])*k[2]*S+H/2+30*k[2]*S; m = np.clip((yy0+4*S*np.sin(xx/S/27)-yy)/max(1., 1.6*S)+.5, 0, 1).astype(f32) if dY > 6 else None; p = parca('l_kisi_13'); koy(K, p, X, dY+70, k, sc=.76, rot=-.05-.05*w, ton=u3(ton), maske=m, golge=.35); c, s = math.cos(-.05-.05*w), math.sin(-.05-.05*w); n = parca('l_kisi_13_bas').mil; dx, dy = (n[0]-p.mil[0])*.76, (n[1]-p.mil[1])*.76; koy(K, 'l_kisi_13_bas', X+dx*c-dy*s-8, dY+70+dx*s+dy*c+12, k, sc=.76, rot=-.30-.10*w, ton=u3(ton))
def cocuk(K, k0, t, ton, bton):
    if t < tBIR-.1: return                              # yer değiştirmeye kadar halkada kalır (tek karede kaybolmasın)
    u = cik((t-(tBIR-.05))/.4); f, h = ifade('c1', t, .3); s = float(sg(t, SUSMA['c1']-.15, SUSMA['c1']+.1)); hop = abs(math.sin(math.pi*2.3*(t-tBIR)))*62*(1-s); kisi(K, k0, 'c1', 158+520*(1-u)+24*s, -110, t, dY=-hop+30, rot=.05*math.sin(t*14)*(1-s), bas=-.05, f=f, hedef=(-40, -560), ton=ton, bton=bton, golge=.3, ayna=True)
def onde(K, k0, t):                                        # en önde bizim yanımızdaki başlar: iri, bulanık, koyu
    g = float(sg(t, tUSU-.15, tUSU+.25)*(1-sg(t, tE2-.1, tE2+.15)))
    if g <= 0: return
    k = kd(k0, -430)
    for ad, X, Y_, sc, r, ev, ay in (('l_kisi_22_bas', -520, -60, 1.05, .06, 0., True), ('l_kisi_20_bas', 520, -52, 1.0, -.04, 2., False)): _, h = gulme(t, ev, 1.); koy(K, ad, X, Y_+260*(1-g)-9*h, k, sc=sc, rot=r+.05*h, ton=(.34, .29, .29), bul=4.2, ayna=ay)
def parmak(K, k0, t):
    g = float(sg(t, tADM-.15, tADM+.06))*(1-O.vur(t, tKAL+.02, .16, 0, 0)); sx, sy, _ = sinon_yeri(t)
    if g > .01: d = durtme(t); koy(K, 'sE_parmak', sx-176-30*(1-d)-330*(1-g), sy-664+30*(1-g)+4*math.sin(t*9), kd(k0, -46), sc=1.12, rot=-.34+.05*(1-d), ayna=True, golge=.4)
# ---------- altın iplik: ağzından çıkan ilk tel (sahne noktaları)
def iplik_u(t): return kf(t, [(tNE+.05, 0.), (tANL, .14, io), (tANL+.7, .32, cik), (tBSM, .38), (tGEL+.3, .70, io), (tYAL, .92, io), (tE5, 1., cik)])
def iplik_yol(t):
    X, Y_, _ = sinon_yeri(t); g = lambda i: (9*math.sin(t*1.1+i*1.9), 8*math.cos(t*.9+i*2.3)); L = [(-75, -709), (-104, -716), (-140, -700), (-196, -668), (-262, -640), (-330, -650), (-392, -676), (-460, -670), (-530, -640), (-610, -645), (-700, -690)]; o = [(X+L[0][0], Y_+L[0][1])]
    for i, (x, y) in enumerate(L[1:], 1): a, b = g(i); w = min(1, i/3); o.append((x+a*w, y+b*w))
    return egri(o, 200)
def iplik_ciz(K, k0, t, a=1.):
    u = iplik_u(t)
    if u <= .004 or a <= 0: return
    P = iplik_yol(t); n = max(3, int(len(P)*u)); P = P[:n]; s = np.linspace(0, 1, n)*u; q = FO/(24+90*s+FO/k0[2]); e = np.stack([(P[:, 0]-k0[0])*q*S+W/2, (P[:, 1]-k0[1])*q*S+H/2], 1); F, E = K; pr = O.zarf(t, tYAL-.02, .12, .75, .8)*a; kal = np.clip(.95*q, 1.7, 3.4)*S*(1+.5*pr)
    if pr > 0: G = np.zeros((H//4, W//4), f32); cv2.polylines(G, [np.round(e/4*16).astype(np.int32)], False, 1., 2, cv2.LINE_AA, 4); G = cv2.resize(cv2.GaussianBlur(G, (0, 0), 13*S), (W, H)); F += G[..., None]*np.array((.10, .34, .62), f32)*1.5*pr
    cizgi(F, e, kal, np.array(ALTIN)*(1.05+.5*pr), a, golge=.35, uc=(.5, .35))
    if u < .999: isik_noktasi(F, *(e[-1]/S), 11, .75*a, (.45, .80, 1.))
    if 0 < t-tYAL < 1.: j = int(kis((t-tYAL)/.75)*(n-1)); isik_noktasi(F, *(e[j]/S), 26, 1.1*math.sin(math.pi*kis((t-tYAL)/.9)), (.40, .78, 1.))
# ---------- çamur
@functools.lru_cache(1)
def damlalar(): r = np.random.default_rng(31); return r.uniform(0, 1, (110, 5))
def damla(F, X, Y_, r, n, aci, renk, a=1., yum=0.):
    R = int(r*n*1.3+4+yum*3); x0, y0, x1, y1 = max(0, int(X)-R), max(0, int(Y_)-R), min(W, int(X)+R+1), min(H, int(Y_)+R+1)
    if x1-x0 < 2 or y1-y0 < 2: return
    m = np.zeros((y1-y0, x1-x0), np.uint8); cv2.ellipse(m, (int((X-x0)*16), int((Y_-y0)*16)), (max(8, int(r*n*16)), max(8, int(r/n**.4*16))), aci, 0, 360, 255, -1, cv2.LINE_AA, 4); w = m.astype(f32)/255
    if yum > .3: w = cv2.GaussianBlur(w, (0, 0), yum)
    w = w[..., None]*a; F[y0:y1, x0:x1] = F[y0:y1, x0:x1]*(1-w)+w*np.asarray(renk, f32)
def sicrat(K, k0, t):
    u = t-tDUSUS
    if not 0 < u < 1.0: return
    F, E = K; k = kd(k0, -14)
    for a, b, c, d, e in damlalar():
        th = -math.pi*(.06+.88*a); h = 420+760*b; x, y = -70-180*(a-.5)+math.cos(th)*h*.62*u, 12+math.sin(th)*h*u+750*u*u
        if y > 40+30*c: continue
        r = (2.4+8.5*d**2.2)*k[2]*S*(1-.35*u); X, Yy = (x-k[0])*k[2]*S+W/2, (y-k[1])*k[2]*S+H/2; vx, vy = math.cos(th)*h*.62, math.sin(th)*h+1500*u; L = math.hypot(vx, vy)
        if -40 < X < W+40 and -40 < Yy < H+40: damla(F, X, Yy, r, min(3.2, 1+L/700), math.degrees(math.atan2(vy, vx)), np.array((.06, .095, .15))*(.7+.9*e)); isik_noktasi(F, (X-r*.3)/S, (Yy-r*.35)/S, max(.8, r*.30/S), .5, (.8, .86, .9))
CAM = [(1480, 250, 52, .03), (420, 180, 34, .06), (1720, 700, 66, .10), (900, 120, 22, .05), (190, 600, 46, .13), (1290, 520, 18, .08), (1610, 130, 20, .02)]
def camda(F, t):                                           # minenin camına gelen iri damlalar, ağır ağır süzülür
    for i, (x, y, r, g) in enumerate(CAM):
        u = t-tDUSUS-g
        if u <= 0 or t > tHER: continue
        a = 1-float(sg(t, tHER-.35, tHER-.1)); y2 = y+26*u+r*1.2*math.sin(u*1.3)**2; b = r*(1+.25*math.exp(-9*u))*S
        if u > .25: cizgi(F, [((x)*S, (y+r*.2)*S), ((x+2)*S, (y2-r*.2)*S)], b*.75, (.075, .105, .155), .55*a)
        damla(F, x*S, y2*S, b, 1.12, 90, (.055, .085, .135), .94*a, 1.6*S); damla(F, (x-r*.30)*S, (y2-r*.42)*S, b*.22, 1.6, -30, (.72, .78, .82), .75*a, 1.4*S); damla(F, (x+r*.22)*S, (y2+r*.42)*S, b*.40, 1.7, 0, (.17, .25, .36), .6*a, 3*S)
# ---------- zemin: ışık yerden ve gökten çekilir
KIYI = np.array([(600, 1770), (780, 1772), (900, 1800), (1010, 1850), (1120, 1920), (1210, 1960), (1290, 1955), (1400, 1905), (1500, 1845), (1560, 1880), (1700, 1915), (1880, 1905), (2050, 1800), (2140, 1860), (2280, 1930), (2420, 1985), (2700, 1995), (2705, 2540), (2850, 2600), (3010, 2590), (3150, 2500), (3260, 2440), (3440, 2420), (3700, 2460), (4000, 2470)], np.float64)      # levhada çayırın üst sınırı
def zemin(t, k, kb):
    a, b = yer_karasi(t), karanlik(t)
    if b > .995: K = kara(); K[0][:] = LAC; return K
    K = levha('levha_z').ciz(kb, kenar=cv2.BORDER_REPLICATE); F, E = K
    if a > 0 or b > 0:
        X = (xx[0]/S-960)/kb[2]+kb[0]; ks = ((np.interp(X, KIYI[:, 0], KIYI[:, 1])-kb[1])*kb[2]+540)*S; alt = np.clip((yy-ks[None])/(14*S)+.5, 0, 1); sx, sy = ek_(k, -20, 0); d = np.sqrt(((xx-sx)/1.9)**2+(yy-sy)**2)/(H*1.05); ka = np.clip((a*1.35-d)/.30, 0, 1)*alt; h = np.clip((ks[None]-yy)/(H*.62), 0, 1.2); m = np.maximum(ka, np.clip((b*1.5-h)/.30, 0, 1)*(1-alt))*.985; F *= (1-m)[..., None]; F += m[..., None]*LAC; E[..., 0] *= 1-m
    return K
SOPA = [(1, -560, 420, -.16), (2, -735, 460, -.20), (3, -362, 420, -.12), (2, -262, 700, -.10)]      # (parça, X, Z, eğim): yan yana, hiçbiri kesişmez (çarpı biçimi olmasın)
def atciz(K, k, t, g):
    if g < .01: return
    son = t > tE4; Z_, X_, sc_, dy = (1500, -700, 1.35, 132) if son else (2500, -560, 1.2, 0); ka = kd(k, Z_); ac = .08*O.vur(t, tBAK, .55, .1, .10) if t > tBAK-.3 else 0.; F = K[0]; Fk = F.copy() if g < 1 else None
    yr = at(K, ka, X_, dy, sc_, bakis=O.gec(t, [(T0, SAG), (tATA, (.95, .55))], .3, 0, .05), kirp=O.kirpma(t, 5, 3.7, yasak=[(tDON-.7, tDON+.2)]), bas=.015*math.sin(t*.7)+.035*O.vur(t, tATA, .4, .1, .1), ac=kis(ac, 0, 1), t=t); ux, uy = yr((2134, 2874)); mizrak(K, ka, ux, uy, .012*math.sin(t*2.1), sc=sc_)
    if Fk is not None: F *= g; F += Fk*(1-g)
def kral(K, k0, t, ton):
    k = kd(k0, 0); X = -862; n = math.sin(t*1.6); kw = dict(ton=u3(ton)); koy(K, 'l_priamos_govde', X, 0, k, **kw); koy(K, 'p_priamos_govde', X+33, -658, k, **kw); portre._koy(K, 'p_priamos_bas', portre.yuz_priamos((1., .05), O.kirpma(t, 9, 3.3, yasak=[(tDON-.6, tDON+.2)]), .10), X+33, -658-n, k, 1., .02+.05*float(sg(t, tKIM, tKIM+.3))+.01*math.sin(t*1.1), kw)
def serit_(K, k, t):                                       # üst kenarda ad şeridinin yalnız alt ucu: herkes okur, biz okuyamayız
    u = O.vur(t, tSOY-.10, .30, 0, .18)*(1-float(sg(t, tDUS-.02, tDUS+.16))); koy(K, 'l_serit_svnon', (1290-960)/k[2]+k[0], (-190+154*u-540)/k[2]+k[1], k, sc=1.05*2.4/k[2], rot=.545+.012*math.sin(t*3), golge=.4)
def kare(t, don=None):
    k = kam_(t); kb = kam_b(t); kar_, yk = karanlik(t), yer_karasi(t); son = float(sg(t, tDON+.02, tSON-.14)); K = zemin(t, k, kb); F, E = K; gt = 1-.90*max(kar_, .75*yk); bt = (1+.06*kar_)*(1-.94*math.exp(-((t-sum(tGEC)/2)/.105)**2))      # gövde ve baş ışığı; yer değiştirirken yüzlerin ışığı bir an söner
    if t > tHER-.25: atciz(K, k, t, 1-kar_)
    if t < tHER+.1:                                                         # E01: çamur, çoban, genç adam
        koy(K, 'sE_golcuk_a', -70, 20, k); el_ = coban(K, k, t); don_ = sinon(K, k, t, don, camur=float(sg(t, tDUSUS-.01, tDUSUS+.10))); halat(K, k, t, el_, don_(1272, 2264)); koy(K, 'sE_golcuk_o', -70, 20, k, a=float(sg(t, tDUSUS-.12, tDUSUS))); sicrat(K, k, t); camda(F, t)
    elif t < sum(tGEC)/2:                                                   # E02-E04: halka
        for ad in sorted(HALKA, key=lambda a: -HALKA[a][1]): halkadaki(K, k, ad, t, gt, bt)
        koy(K, 'sE_golcuk_a', -70, 20, k, ton=u3(1-.95*yk)); el_ = coban(K, k, t, ton=gt, bton=bt); don_ = sinon(K, k, t, don); halat(K, k, t, el_, don_(1272, 2264)); koy(K, 'sE_golcuk_o', -70, 20, k, ton=u3(1-.95*yk)); taklitci(K, k, t, 1-.96*max(kar_, yk*.8)); cocuk(K, k, t, gt, bt); parmak(K, k, t); onde(K, k, t)
    else:                                                                   # E05-E06: dinleyenler
        sa = 1-kar_*.94
        if kar_ < .97:
            for ad, X, Z_, ay in (('15', -1330, 760, False), ('20', -1190, 640, True), ('21', -1060, 700, True), ('08', -940, 780, True), ('05', -1420, 480, True), ('k3', -690, 760, True), ('17', -150, 800, True)):
                tr = ad == '08'; tz, sx_, _ = O.donus(t, tKIM, 1, -1, .24) if tr else (True, 1., 1.); kisi(K, k, ad, X, Z_, t, ton=sa, bton=sa, ayna=ay, kuk=False, rot=.012*math.sin(t*1.3+X), bas_ters=tr and not tz, bas_sx=sx_, f=ifade(ad, t, X)[0], hedef=(0, -760))
        up = O.vur(t, tDUS+.06, .2, 0, .2)*(1-float(sg(t, tNE+.2, tANL+.4)))
        if up > .01:
            for i, X, Z_, r in SOPA: koy(K, f'l_sopa_{i}', X, -560+430*(1-up), kd(k, Z_), rot=r+.02*math.sin(t*5+i), ton=u3(.75))
        for ad in sorted(DINLE, key=lambda a: -DINLE[a][1]): dinleyen(K, k, ad, t, gt, bt*(1. if DINLE[ad][1] < 500 else .8+.2*(1-kar_)))
        if t > tE5-.5: kral(K, k, t, 1-kar_*.7)
        coban(K, k, t, X=232, Z=60, ton=gt, bton=bt)
        if son > 0: F *= 1-son; F += son*(np.array((.10, .045, .03), f32)*(1-.45*np.clip(uu**2*.5+vv**2*.6, 0, 1))[..., None]); E[..., 0] *= 1-son
        sinon(K, k, t, don, camur=1-son); iplik_ciz(K, k, t, 1-son)
    isikla(K, t, kf(t, [(T0, .4), (tE1, -.3), (tE3, 0.), (tART, -.5), (tDON, -.2)]), -.45, guc=.85*(1-.45*kar_), altin=1., cam=.55*(1-kar_))
    if tADI-.1 < t < tNE: serit_(K, k, t)
    F = parla(F, .84, 16, .30); F = yolbul(F, kam_, t, 30, .5); return bitir(F, int(t*30), ken=1.)
def _don_yuz(): x, y, w = yuz_yeri(tDON, kam_(tDON)); return (round(x, 1), round(y, 1), round(w, 1))
DON_YUZ = _don_yuz()
