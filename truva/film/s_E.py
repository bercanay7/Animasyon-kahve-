"""E: Esir. Kalabalık alayla başlar, atı unutarak biter. Bütün sahne tek bir derinlikli meydanda geçer (sahne birimi = levha birimi; X sağ, Y aşağı, yer Y=0, Z bizden uzağa; genç adam X=0 Z=0).
Vuruşlar (hepsi söze bağlı):
  E01 savrulma bağlı ellere oturur; "yakalamıştı"da çoban ipi asılır, düğüm sıkışır. "Elleri bağlı": omzundan iterler, elleri bağlı olduğu için tutunamaz, dizüstü çamura düşer; "üstü başı" sıçrar, cama da gelir.
  E02 "üşüştü": iki yandan koşup çevresini sararlar; "alay": biri onun duruşunu taklit eder; "birbiriyle yarışıyordu": taklitçi kendini yere atar, çocuk zıplar, parmaklar uzanır. Ortadaki kıpırdamaz.
  E03 kahkahanın içinden eğik başa giriş; "kaldırdı": göz ilk kez görünür. "toprak": ayağının altından ışık çekilir; "deniz": deniz, kale ve AT kararır. Yalnız yüzler kalır.
  E04 kahkahalar tek tek söner, en son çocuk ve taklitçi; bir saniye yalnız ip sallanır.
  E05 "Adını söyledi": üst kenarda şeridin alt yarısı; bütün gözler onu okur, biz okuyamayız. "Düşmanınızım": ayağa kalkar, kalabalık irkilir, sopalar kalkar. "anlatacağım": dudağından kıl gibi altın iplik; sopalar iner, gözler ipliğin ucunu izler. "yalan": iplik parlar, yüzler altına boyanır.
  E06 ışık geri gelir, kamera çekilir: at hep oradaymış, herkesin sırtında. "kimse": son baş da döner. "bakmıyordu": kapak bir parmak aralanır. DONMA 1: genç adam bize bakar.
  Sonra dünya kararır, yalnız portresi kalır (F'nin ilk karesi)."""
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
# ---------- kamera: (X, Y, q) genç adamın düzlemi (Z=0); başka derinlikte q küçülür/büyür
def kam_(t):
    y = [(T0-.12, (900, -470, 5.2)), (tCOB+.18, (34, -430, 6.0), cik), (tYAK-.10, (30, -428, 6.4), io), (tYAK+.16, (44, -430, 6.0), cik), (tELL-.42, (40, -430, 6.2), io), (tELL+.02, (20, -400, 1.55), git), (tDUSUS-.10, (-40, -330, 1.62), io), (tDUSUS+.36, (-60, -130, 2.7), cik), (tE1+.05, (-66, -122, 2.95), io),
         (tHER+.06, (0, -400, 1.10), git), (tUSU+.2, (0, -410, .98), io), (tBIR, (-20, -420, 1.03), io), (tE2, (-10, -430, 1.10), io), (tADM+.12, (-70, -510, 3.9), git), (tKAL+.5, (-62, -530, 4.1), io), (tBEN-.02, (-60, -532, 4.25), io), (tBEN+.50, (-10, -400, 1.02), git), (tE3, (-16, -430, 1.10), io), (tE4+.3, (-30, -470, 1.22), io),
         (tADI+.10, (-150, -600, 2.5), git), (tDUS-.08, (-150, -612, 2.6), io), (tDUS+.40, (-190, -680, 2.25), cik), (tNE-.05, (-180, -700, 2.4), io), (tANL+.1, (-140, -716, 3.1), git), (tBSM, (-170, -716, 3.05), io), (tYAL, (-240, -710, 2.5), io), (tE5-.10, (-240, -712, 2.55), io), (tART+.42, (-410, -872, 1.27), io), (tDON, (-410, -874, 1.33), io), (tDON+.001, (-410, -874, 1.33)), (tSON-.10, (38.6, -748.3, 4.5), git)]
    x, y_, z = yol(t, y); a, b = el(t, 2.2, 21); s = O.sars(t, [(tYAK, 15.), (tELL+.10, 8.), (tDUSUS, 26.), (tUSU, 9.), (tDUS, 12.)]); g = 1-float(sg(t, tSON-.35, tSON-.1)); return x+(a+s[0])*g/z, y_+(b+s[1])*g/z, z
def kd(k, Z): return (k[0], k[1], FO/(Z+FO/k[2]))
def kam_b(t, k):                                          # arkadaki levha: çayır yakın planda, deniz ve kale geniş planda
    x, y, z = yol(t, [(T0-.12, (1900, 2480, 1.5)), (tCOB+.18, (1500, 2470, 1.55), cik), (tELL-.42, (1500, 2470, 1.6), io), (tELL+.02, (1500, 2330, 1.02), git), (tDUSUS+.36, (1480, 2420, 1.25), cik), (tE1+.05, (1478, 2424, 1.30), io), (tHER+.06, (2140, 1742, .72), git), (tE2, (2140, 1735, .73), io), (tADM+.12, (2060, 1700, .90), git), (tBEN-.02, (2060, 1700, .92), io), (tBEN+.50, (2140, 1742, .72), git), (tE4+.3, (2130, 1735, .74), io), (tART+.42, (2030, 1570, .75), io), (tDON, (2030, 1570, .765), io)]); return x+(k[0]-yol(t, [(0, (0, 0, 1))])[0])*0, y, z
# ---------- ışık: "toprak"ta yerden, "deniz"de gökten çekilir; E06'da geri gelir
def karanlik(t): return float(sg(t, tDEN+.1, tE3+.25)*(1-sg(t, tE5-.15, tART+.35)))
def yer_karasi(t): return float(sg(t, tTOP-.02, tTOP+.9)*(1-sg(t, tE5-.15, tART+.2)))
LAC = np.array((.085, .040, .028), f32)
# ---------- kalabalık. kim: (yüz tarifi | ham baş, gövde, boynun alındığı parça, gövde aynası, baş aynası, ölçek)
KIM = {'09': ('09', 'l_kisi_09', 'l_kisi_09_bas', 0, 0, 1.), '04': ('04', 'l_kisi_07', 'l_kisi_07_bas', 1, 0, 1.), '18': ('18', 'l_kisi_18', 'l_kisi_18_bas', 0, 0, 1.), '06': ('06', 'l_kisi_12', 'l_kisi_12_bas', 0, 0, 1.05), '11': ('11', 'x_kisi_02', 'x_kisi_02_bas', 0, 0, 1.), '19': ('19', 'x_kisi_03', 'x_kisi_03_bas', 1, 0, 1.),
       '03': ('03', 'l_kisi_03', 'l_kisi_03_bas', 0, 0, 1.05), '20': ('20', 'l_kisi_20', 'l_kisi_20_bas', 0, 0, .92), '23': ('23', 'l_kisi_23', 'l_kisi_23_bas', 0, 0, .92), '22': ('22', 'l_kisi_05', 'l_kisi_05_bas', 0, 0, 1.05), '17': ('17', 'l_kisi_17', 'l_kisi_17_bas', 0, 0, .95), 'c1': ('c1', 'x_kisi_01', 'x_kisi_01_bas', 0, 0, .78), 'k3': ('k3', 'x_kisi_03', 'x_kisi_03_bas', 0, 0, .98),
       'bk': ('l_:sE_bekci_bas', 'sE_bekci', 'sE_bekci_bas', 0, 0, 1.), '13': ('l_:l_kisi_13_bas', 'l_kisi_13', 'l_kisi_13_bas', 0, 0, .95), '15': ('l_:l_kisi_15_bas', 'l_kisi_15', 'l_kisi_15_bas', 0, 0, .95), '21': ('l_:l_kisi_21_bas', 'l_kisi_21', 'l_kisi_21_bas', 0, 0, .95), '08': ('l_:l_kisi_08_bas', 'l_kisi_08', 'l_kisi_08_bas', 0, 0, 1.1), '05': ('l_:l_kisi_05_bas', 'l_kisi_05', 'l_kisi_05_bas', 0, 0, 1.05)}
def kisi(K, k0, ad, X, Z, t, Y_=0., rot=0., bas=0., f=None, hedef=None, ton=1., bton=1., bul=0., ayna=False, kuk=True, egil=0., sc=1., bas_sx=1., bas_ters=False, golge=.0):
    """bir kişi: gövde + baş. rot: ayaktan eğim; egil: belden (kukla); bas: başın ek dönmesi; f: ifade sözlüğü; hedef: baktığı sahne noktası; ton: gövde ışığı, bton: baş ışığı. Döner: başın ekran yeri"""
    yz, gv, by, ga, ba, s0 = KIM[ad]; s0 = s0*sc; k = kd(k0, Z); q = k[2]*S*s0; p = parca(gv); n = parca(by).mil; ga, ba = bool(ga) != ayna, bool(ba) != ayna; fx = -1 if ga else 1; m = p.mil
    if k[2] <= 0 or k[2] > 40: return
    ex = (X-k[0])*k[2]+960
    if ex < -420*k[2]*s0 or ex > 1920+420*k[2]*s0: return
    if kuk: P, Q = O.omurga(p, t, egil*fx, 0., 1., O.hash_(ad)); nx, ny, na = O.tasi(P, Q, *n); koy(K, p, X, Y_, k, sc=s0, rot=rot, ayna=ga, ton=(ton,)*3 if np.isscalar(ton) else ton, bul=bul, kukla=(P, Q), golge=golge)
    else: nx, ny, na = n[0], n[1], 0.; koy(K, p, X, Y_, k, sc=s0, rot=rot, ayna=ga, ton=(ton,)*3 if np.isscalar(ton) else ton, bul=bul, golge=golge)
    dx, dy = (nx-m[0])*s0*fx, (ny-m[1])*s0; c, s = math.cos(rot), math.sin(rot); HX, HY = X+dx*c-dy*s, Y_+dx*s+dy*c; r = rot+na*fx+bas
    if bas_ters: ba = not ba
    if yz.startswith('l_:'): b = parca(yz[3:])
    else:
        f = dict(f or Y.IF['duz'])
        if hedef is not None: gx, gy = kis((hedef[0]-HX)/170, -1, 1), kis((hedef[1]-(HY-60*s0))/170, -1, 1); c, s = math.cos(-r), math.sin(-r); gx, gy = gx*c-gy*s, gx*s+gy*c; f['bx'], f['by'] = gx*(-1 if ba else 1), gy
        b = Y.yuz(yz, f, q)
    koy(K, b, HX, HY, k, sc=s0, rot=r, sx=bas_sx, ayna=ba, ton=(bton,)*3 if np.isscalar(bton) else bton, bul=bul); return (HX-k[0])*k[2]+960, (HY-k[1])*k[2]+540, k[2]*s0
# ---------- genç adam
def sinon_yeri(t):
    """(X, Y, eğim): ayakta sürüklenir, itilir, dizüstü düşer; "Düşmanınızım"da kalkar"""
    cek = O.vur(t, tYAK, .10, 0, .3)*(1-float(sg(t, tYAK+.12, tYAK+.5))); it = float(sg(t, tELL-.02, tELL+.30)); d = gir(kis((t-(tDUSUS-.30))/.30)); sek = math.exp(-9*(t-tDUSUS))*math.sin(26*(t-tDUSUS)) if t > tDUSUS else 0.
    kalk = O.vur(t, tDUS, .42, .06, .05); X = 14*cek-22*it-46*d; Y_ = 196*d-7*sek-196*kalk; rot = .012*cek-.10*it-.10*d+.15*float(sg(t, tDUSUS, tDUSUS+.5))+.05*float(sg(t, tDUS, tDUS+.4))+.004*gur(t, 3, .7); X += 68*kalk; return X, Y_, rot
def bas_egik(t): return 1.15*(1-O.vur(t, tKAL, .55, .08, .05))
def goz_durumu(t, don):
    """(bakış, kırpma)"""
    if don is not None: return (0., 0.), max(0., 1-abs(don-.55)/.09)
    b = kf(t, [(tKAL, (-.35, 1.)), (tKAL+.42, (-1., -.15)), (tTOP-.12, (-1., -.1)), (tTOP+.06, (-.5, 1.)), (tDEN-.10, (-.5, 1.)), (tDEN+.08, (-.7, -.7)), (tE3, (-1., -.1)), (tADI, (-1., 0.)), (tNE, (-1., .1)), (tBSM, (-1., 0.))]); kap = 1-O.vur(t, tKAL+.10, .30, 0, .0); return b, max(kis(kap, 0, 1), O.kirpma(t, 2, 2.9, yasak=[(tKAL-.2, tKAL+1.), (tDON-.6, tDON+.6)]))
def agzi(t):
    if tBEN-.05 < t < tE3-.18: return .72*portre.soz_agzi(t, 'E03')
    if tSOY-.05 < t < tSOY+.42: return .45*abs(math.sin((t-tSOY)*15))
    if tDUS-.05 < t: return .72*portre.soz_agzi(t, 'E05')*(0. if A('E05@dedi')-.03 < t < A('E05@bunu')-.05 else 1.)
    return 0.
def sinon(K, k0, t, don=None, camur=1., ton=1.):
    X, Y_, rot = sinon_yeri(t); k = k0; q = k[2]; F, E = K; maske = None
    if Y_ > 6: yy0 = (0-k[1])*k[2]*S+H/2; maske = np.clip((yy0+(5*np.sin(xx/S/31+1)+3*np.sin(xx/S/13))*k[2]*S*.5-yy)/max(1., 1.6*S)+.5, 0, 1).astype(f32) if yy0 < H+20 else None
    n = 1.2*math.sin(t*2.0); tn = (ton,)*3
    koy(K, 'sE_sinon', X, Y_, k, rot=rot, maske=maske, ton=tn, golge=.35, gx=14, gy=6, gb=12)
    if camur > 0: koy(K, 'sE_sinon_camur', X, Y_, k, rot=rot, maske=maske, a=camur, ton=tn)
    c, s = math.cos(rot), math.sin(rot); don_ = lambda x, y: (X+(x-1262)*c-(y-2690)*s, Y_+(x-1262)*s+(y-2690)*c); bk, kr = goz_durumu(t, don); e = bas_egik(t); dr, dx, dy = portre._donus('sinon', e)
    if q > 3.2: koy(K, 'l_sinon_eller', *don_(1266, 2262), k, rot=rot, ton=tn) if t < tELL else None
    if q > 1.9 and t > tHER: koy(K, 'p_sinon_govde', *don_(1256, 2008-1.4*n), k, rot=rot, ton=tn)
    portre._koy(K, 'p_sinon_bas', portre.yuz_sinon(bk, kr, agzi(t)), *don_(1256+dx, 2008+dy-1.0*n), k, 1., rot+dr, dict(ton=tn)); return don_
def yuz_yeri(t, k0, don=None):                             # yüzün ekran yeri ve genişliği (M sahnesi büyütür)
    X, Y_, rot = sinon_yeri(t); c, s = math.cos(rot), math.sin(rot); u, v = 1216-1262, 1950-2690; return (X+u*c-v*s-k0[0])*k0[2]+960, (Y_+u*s+v*c-k0[1])*k0[2]+540, 74*k0[2]
# ---------- ip ve çoban
def coban(K, k0, t, X=190., Z=14., ton=1.):
    k = kd(k0, Z); cek = O.vur(t, tYAK, .10, .25, .3)*(1-float(sg(t, tYAK+.25, tYAK+.8))); it = O.zarf(t, tELL-.10, .16, .06, .4); tn = (ton,)*3
    r = .02*cek-.05*it; koy(K, 'sE_bekci', X+10*cek-20*it, 0, k, rot=r, ton=tn, golge=.3); ex, ey = X+10*cek-20*it+56, -428.; ra = -.10*cek+.16*it; p = parca('sE_bekci_kol'); koy(K, p, ex+16*cek-54*it, ey+4*it, k, rot=ra, ton=tn)
    gul = float(sg(t, tHER, tHER+.3)*(1-sg(t, tE3, tSUS))); koy(K, 'sE_bekci_bas', X+10*cek-20*it+44, -678, k, rot=r+.03*math.sin(t*1.7)-.05*gul*abs(math.sin(t*8)), ton=tn); return ex+16*cek-54*it-138, ey+20+14*cek
def halat(K, k0, t, el_, dugum, ton=1.):
    g = kf(t, [(T0, .45), (tYAK-.02, .35), (tYAK+.05, 1.), (tELL-.2, .8), (tELL+.2, .3), (tDUSUS, .1), (tHER, .5), (tE4, .55), (tDUS, .3), (tART, .05)]); O.ip(K, kd(k0, 6), [dugum, el_], kalin=7.2, gergin=g, t=t, titre=3.2*math.exp(-5*(t-tYAK)) if t > tYAK else .5*math.sin(t*1.3), sark=120, renk=tuple(np.array((.34, .56, .70))*ton), koyu=(.07, .08, .11), altin=1)
# ---------- kalabalığın oyunu
RING = {      # E02 halkası: X, Z, yandan geliş (+1 sağdan), geliş anı, gülme evresi
 '18': (-500, 40, -1, tHER+.02, .0), '09': (-300, 90, -1, tBAS-.05, 1.3), '06': (-640, 190, -1, tHER+.22, 2.1), '04': (-410, 250, -1, tBAS+.16, .7), '11': (-190, 420, -1, tUSU-.1, 2.9),
 '03': (345, 120, 1, tHER+.05, 1.9), '20': (505, 50, 1, tBAS+.02, .4), '22': (430, 270, 1, tBAS+.20, 2.5), '23': (660, 150, 1, tHER+.30, 3.3), 'k3': (190, 430, 1, tUSU-.05, 1.1)}
SUSMA = {'11': tBEN+.05, 'k3': tBEN+.35, '06': tTOP-.05, '22': tTOP+.2, '04': tTOP+.55, '09': tDEN-.1, '20': tDEN+.1, '03': tDEN+.35, '18': tE3-.05, '23': tE3+.25, 'c1': tSUS+.42}
DINLE = {     # karanlıkta dinleyenler (E05-E06): X, Z, başın eğimi, ölçek
 '18': (-262, 96, .02, 1.), '04': (-425, 170, .05, 1.), '09': (-560, 120, .10, 1.), '11': (-128, 340, .06, 1.), '06': (-318, 380, .04, 1.), '19': (-470, 390, .0, 1.), '22': (-700, 330, .0, 1.)}
def gulme(t, ev, g): h = .5+.5*math.sin(2*math.pi*4.9*t+ev*2.4); z = .5+.5*math.sin(2*math.pi*.9*t+ev*1.7); return g*(.35+.65*h)*(.6+.4*z), h
def ifade(ad, t, ev):
    """E02'de alay ve kahkaha, SUSMA anında donup kalma, sonra irkilme, merak"""
    ts = SUSMA.get(ad, tE3); s = float(sg(t, ts, ts+.16)); g = float(sg(t, tHER, tUSU))*(1-s); a, h = gulme(t, ev, g); f = Y.kar(Y.IF['alay'], Y.IF['kahkaha'], kis(a*1.15+.2*float(sg(t, tYAR-.1, tYAR+.2)))); f = Y.kar(f, Y.IF['sus'], s)
    u = O.zarf(t, tDUS+.02, .08, .9, .5); f = Y.kar(f, Y.IF['irkil'], u); m = float(sg(t, tNE+.1, tANL+.2)); f = Y.kar(f, Y.IF['merak'], m*(1-u)); k = O.kirpma(t, ev*3+.7, 3.1, yasak=[(tDON-.5, tDON+.1)]); f['ac'] *= 1-k; return f, h*g
def halka_kisi(K, k0, ad, t, ton, bton):
    X, Z, yn, ti, ev = RING[ad]; u = cik((t-ti)/.62); x = X+yn*(1-u)*760; hop = abs(math.sin((t-ti)*11))*34*(1-u) if t > ti else 0.
    if t < ti-.02: return
    f, h = ifade(ad, t, ev); sag = X < 0; geri = .05*h*(-1 if sag else 1); don = .06*(1 if sag else -1); sx, sy, _ = sinon_yeri(t); kisi(K, k0, ad, x, Z, t, Y_=-hop-5*h, rot=(.10*(1-u))*(-yn)*-1+.02*math.sin(t*2+ev), egil=(.10 if sag else -.10)+geri, bas=don+geri*1.6+.02*math.sin(t*3.1+ev*2), f=f, hedef=(sx-20, sy-740), ton=ton, bton=bton, golge=.25)
def dinleyen(K, k0, ad, t, ton, bton):
    X, Z, e, s_ = DINLE[ad]; ev = RING.get(ad, (0, 0, 0, 0, 1.7))[4]; f, h = ifade(ad, t, ev); ir = O.vur(t, tDUS+.02+.03*(ev % 2), .16, 0, .15)*(1-float(sg(t, tNE+.1, tANL+.5))); ya = float(sg(t, tNE+.2, tBSM+.6)); sx, sy, _ = sinon_yeri(t)
    ip_u = iplik_u(t); hd = (sx-60, sy-740)
    if tNE+.15 < t < tYAL: P = iplik_yol(t); q = P[min(len(P)-1, int(ip_u*(len(P)-1)))]; hd = (q[0], q[1])
    if t < tDUS-.05 and t > tADI: hd = (-10, -960)          # şeridi okurlar
    kisi(K, k0, ad, X-46*ir+16*ya, Z+130*ir-14*ya, t, rot=-.07*ir+.02*math.sin(t*.9+ev), egil=-.10*ir+.09*ya, bas=e-.06*ir+.05*ya+.012*math.sin(t*1.7+ev*2), f=f, hedef=hd, ton=ton, bton=bton, sc=s_)
# ---------- altın iplik: ağzından çıkan ilk tel (sahne noktaları)
def iplik_u(t): return kf(t, [(tNE+.05, 0.), (tANL, .16, io), (tANL+.7, .34, cik), (tBSM, .40), (tGEL+.3, .70, io), (tYAL, .92, io), (tE5, 1., cik)])
def iplik_yol(t):
    X, Y_, _ = sinon_yeri(t); g = lambda i: (9*math.sin(t*1.1+i*1.9), 8*math.cos(t*.9+i*2.3)); L = [(-75, -709), (-104, -716), (-140, -700), (-196, -668), (-262, -640), (-330, -655), (-392, -684), (-460, -676), (-530, -640), (-610, -648), (-700, -690)]; o = [(X+L[0][0], Y_+L[0][1])]
    for i, (x, y) in enumerate(L[1:], 1): a, b = g(i); w = min(1, i/3); o.append((x+a*w, y+b*w))
    return egri(o, 200)
def iplik_ciz(K, k0, t):
    u = iplik_u(t)
    if u <= .004: return
    P = iplik_yol(t); n = max(3, int(len(P)*u)); P = P[:n]; s = np.linspace(0, 1, n)*u; Z = 24+90*s; q = FO/(Z+FO/k0[2]); e = np.stack([(P[:, 0]-k0[0])*q*S+W/2, (P[:, 1]-k0[1])*q*S+H/2], 1); F, E = K; pr = O.zarf(t, tYAL-.02, .12, .75, .8); kal = np.clip(.95*q, 1.7, 3.4)*S*(1+.5*pr)
    if pr > 0: G = np.zeros((H//4, W//4), f32); cv2.polylines(G, [np.round(e/4*16).astype(np.int32)], False, 1., 2, cv2.LINE_AA, 4); G = cv2.resize(cv2.GaussianBlur(G, (0, 0), 26*S/4*2), (W, H)); F += G[..., None]*np.array((.10, .34, .62), f32)*1.5*pr
    cizgi(F, e, kal, np.array(ALTIN)*(1.05+.5*pr), 1., E=E, golge=.35, uc=(.5, .35))
    if u < .999: isik_noktasi(F, *(e[-1]/S), 11, .75, (.45, .80, 1.))
    if 0 < t-tYAL < 1.: j = int(kis((t-tYAL)/.75)*(n-1)); isik_noktasi(F, *(e[j]/S), 26, 1.1*math.sin(math.pi*kis((t-tYAL)/.9)), (.40, .78, 1.))
# ---------- çamur sıçraması
@functools.lru_cache(1)
def damlalar(): r = np.random.default_rng(31); return r.uniform(0, 1, (110, 5))
def sicrat(K, k0, t):
    u = t-tDUSUS
    if not 0 < u < 1.0: return
    F, E = K; k = kd(k0, -14)
    for a, b, c, d, e in damlalar():
        th = -math.pi*(.06+.88*a); h = 420+760*b; x, y = -70+300*(a-.5)*-1*.6+math.cos(th)*h*.62*u, 12+math.sin(th)*h*u+1500*u*u*.5
        if y > 40+30*c: continue
        r = (2.4+8.5*d**2.2)*k[2]*S*(1-.35*u); X, Y__ = (x-k[0])*k[2]*S+W/2, (y-k[1])*k[2]*S+H/2; vx, vy = math.cos(th)*h*.62, math.sin(th)*h+1500*u; L = math.hypot(vx, vy); n = min(3.2, 1+L/700)
        if -40 < X < W+40 and -40 < Y__ < H+40: ang = math.degrees(math.atan2(vy, vx)); R = int(r*n+3); x0, y0, x1, y1 = max(0, int(X)-R), max(0, int(Y__)-R), min(W, int(X)+R+1), min(H, int(Y__)+R+1); m = np.zeros((max(1, y1-y0), max(1, x1-x0)), np.uint8); cv2.ellipse(m, (int((X-x0)*16), int((Y__-y0)*16)), (max(8, int(r*n*16)), max(8, int(r/n**.4*16))), ang, 0, 360, 255, -1, cv2.LINE_AA, 4); w = m.astype(f32)[..., None]/255; F[y0:y1, x0:x1] = F[y0:y1, x0:x1]*(1-w)+w*np.array((.06, .095, .15), f32)*(.7+.9*e); isik_noktasi(F, (X-r*.3)/S, (Y__-r*.35)/S, max(.8, r*.30/S), .55, (.8, .86, .9))
# ---------- zemin: ışık yerden ve gökten çekilir
@functools.lru_cache(1)
def yer_maskesi():
    """levha dünyasında çayır (1) / deniz, gök, kale (0): kıyı çizgisi"""
    return np.array([(600, 1770), (780, 1772), (900, 1800), (1010, 1850), (1120, 1920), (1210, 1960), (1290, 1955), (1400, 1905), (1500, 1845), (1560, 1880), (1700, 1915), (1880, 1905), (2050, 1800), (2140, 1860), (2280, 1930), (2420, 1985), (2700, 1995), (2705, 2540), (2850, 2600), (3010, 2590), (3150, 2500), (3260, 2440), (3440, 2420), (3700, 2460), (4000, 2470)], np.float64)
def zemin(t, k, kb):
    K = levha('levha_z').ciz(kb, kenar=cv2.BORDER_REPLICATE); F, E = K; a, b = yer_karasi(t), karanlik(t)
    if a > 0 or b > 0:
        P = yer_maskesi(); X = (xx[0]/S-960)/kb[2]+kb[0]; ks = ((np.interp(X, P[:, 0], P[:, 1])-kb[1])*kb[2]+540)*S; alt = np.clip((yy-ks[None])/(14*S)+.5, 0, 1); sx, sy = ek_(k, -20, 0); d = np.sqrt(((xx-sx)/(1.9))**2+(yy-sy)**2)/(H*1.05)
        ka = np.clip((a*1.35-d)/.30, 0, 1)*alt; h = np.clip((ks[None]-yy)/(H*.62), 0, 1.2); kb_ = np.clip((b*1.5-h)/.30, 0, 1)*(1-alt); m = np.maximum(ka, kb_)*.985; F *= (1-m)[..., None]; F += m[..., None]*LAC; E[..., 0] *= 1-m
    return K
SOPA = [(1, -470, 420, .10, .0), (2, -640, 380, -.12, .05), (3, -300, 520, .16, .09), (4, -150, 560, -.05, .03)]
def kare(t, don=None):
    k = kam_(t); kb = kam_b(t, k); x, y, z = k; kar_, yk = karanlik(t), yer_karasi(t); son = float(sg(t, tDON+.02, tSON-.12)); K = zemin(t, k, kb); F, E = K
    gt = 1-.90*max(kar_, .75*yk); bt = 1-.08*kar_                          # gövde ve baş ışığı
    if t > tHER-.25:                                                        # at: hep arkada
        g = 1-kar_
        if g > .01:
            ka_ = kd(k, 1800); ac = .072*O.vur(t, tBAK, .55, .1, .10) if t > tBAK-.3 else 0.; Fk = F.copy() if g < 1 else None
            yr = at(K, ka_, -671, 0, 1.3, bakis=O.gec(t, [(T0, SAG), (tATA, (.95, .55))], .3, 0, .05), kirp=O.kirpma(t, 5, 3.7, yasak=[(tDON-.7, tDON+.2)]), bas=.02*math.sin(t*.7), ac=kis(ac, 0, 1), t=t); ux, uy = yr((2134, 2874)); mizrak(K, ka_, ux, uy, .012*math.sin(t*2.1), sc=1.3)
            if Fk is not None: F *= g; F += Fk*(1-g)
    if t < tHER+.1:                                                         # E01: çamur, çoban, genç adam
        koy(K, 'sE_golcuk_a', -70, 20, k, a=1.); don_ = None; el_ = coban(K, k, t); don_ = sinon(K, k, t, don, camur=float(sg(t, tDUSUS-.01, tDUSUS+.10))); halat(K, k, t, el_, don_(1272, 2264)); koy(K, 'sE_golcuk_o', -70, 20, k, a=float(sg(t, tDUSUS-.12, tDUSUS))); sicrat(K, k, t)
    elif t < tE4+.55:                                                       # E02-E04: halka
        for ad in sorted(RING, key=lambda a: -RING[a][1]): halka_kisi(K, k, ad, t, gt, bt)
        koy(K, 'sE_golcuk_a', -70, 20, k, ton=(1-.95*yk,)*3); el_ = coban(K, k, t, ton=1-.7*yk); don_ = sinon(K, k, t, don); halat(K, k, t, el_, don_(1272, 2264)); koy(K, 'sE_golcuk_o', -70, 20, k, ton=(1-.95*yk,)*3)
    else:                                                                   # E05-E06: dinleyenler
        sa = 1-kar_*.9
        for ad, X, Z_, ay in (('08', -800, 700, True), ('21', -1010, 620, True), ('05', -610, 660, True), ('15', -900, 420, False)):
            if kar_ < .97: kisi(K, k, ad, X, Z_, t, ton=sa, bton=sa, ayna=ay, kuk=False, rot=.012*math.sin(t*1.3+X))
        up = O.vur(t, tDUS+.06, .2, 0, .2)*(1-float(sg(t, tNE+.2, tANL+.4)))
        for i, X, Z_, r, g_ in SOPA:
            if up > .01: koy(K, f'l_sopa_{i}', X, -560+430*(1-up), kd(k, Z_), rot=r+.02*math.sin(t*5+i), ton=(.75,)*3)
        for ad in sorted(DINLE, key=lambda a: -DINLE[a][1]): dinleyen(K, k, ad, t, gt, bt)
        if t > tE5-.5: kisi_kral(K, k, t, 1-kar_*.6)
        if t > tDUS: coban(K, k, t, X=225, Z=60, ton=gt)
        don_ = sinon(K, k, t, don); iplik_ciz(K, k, t)
    F, E = K; isikla(K, t, kf(t, [(T0, .4), (tE1, -.3), (tE3, 0.), (tART, -.5), (tDON, -.2)]), -.45, guc=.85*(1-.45*kar_)*(1-son), altin=1., cam=.55)
    if tADI-.1 < t < tNE: serit_(K, k, t)
    F = parla(F, .84, 16, .30); F = yolbul(F, kam_, t, 30, .5)
    return bitir(F, int(t*30), ken=1.)
def serit_(K, k, t):                                       # üst kenarda ad şeridinin yalnız alt yarısı: herkes okur, biz okuyamayız
    u = O.vur(t, tSOY-.10, .30, 0, .18)*(1-float(sg(t, tDUS-.02, tDUS+.16))); koy(K, 'l_serit_svnon', (1330-960)/k[2]+k[0], (-128+118*u-540)/k[2]+k[1], k, sc=1.05, rot=.545+.012*math.sin(t*3), golge=.4)
def kisi_kral(K, k0, t, ton):
    k = kd(k0, 0); X = -850; koy(K, 'l_priamos_govde', X, 0, k, ton=(ton,)*3); koy(K, 'l_priamos_bas', X+33, -658, k, ton=(ton,)*3, rot=.01*math.sin(t*1.1))
def _don_yuz(): x, y, w = yuz_yeri(tDON, kam_(tDON)); return (round(x, 1), round(y, 1), round(w, 1))
DON_YUZ = _don_yuz()
