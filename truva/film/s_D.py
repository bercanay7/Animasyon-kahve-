"""D: RAHİP (ikinci tur). Tek uyanık adam. Rahip ve üç vuracak adam her pozda baştan boyanmış çizimlerdir (s_D_poz.py), kesik parça oynatılmaz.
Vuruşlar (kim ne istiyor):
  D01  kapalı kapı, ardında koşan ayaklar; kapı patlar, eşikte rahip: atı görür, çöker, sıçrar, eteğini toplayıp bize doğru koşar, topuk vurup durur; mızrağını yere vurur, adı arkasından açılır (tek plan)
  D02  "Delirdiniz mi" iki eli havada, "siz" eliyle, "Gittiler mi" mızrağıyla denizi gösterir; öndeki üç adam irkilir, denize bakar, ona döner
  D03  mızrağını atın karnına çevirir, kamera ucundan karna atlar: ucundan karanlık yayılır, içeride miğferli adamlar gözünü açar; "ya başka bir hile"de aynı karın alevle dolar, sonra hiçbir şey olmamış gibi kapanır
  D04  bize döner, elini ağzına siper eder; "hediye"de atın gözü ona kayar
  D05  geri basar, yaylanır, bütün gövdesiyle atar; kamera mızrakla uçar
  D06  yarık tahtanın damarı boyunca uzar, kıymık dökülür, sap titrer, at inler
  D07  üç adam birbirine bakar; biri baltasını, öteki el baltasını, üçüncüsü mızrağını kaldırır ve DURUR. Şehir bir an gün ışığında, sonra gölge
  D08  hâlâ havada; baltalı son kez geriye yaylanır; bağırışta üç baş birden döner, kollar yavaşça iner. Kamera sola savrulur"""
from motor import *
from zaman import A, Z
import oyun as O, portre as PO
from at import at, BIZ, SAG, SOL
from s_D_kisi import adam, hafif, yer_golge, kapi_ac, maske, KAPI, flama, UC, KOK, _eyuz, EYUZ, DUZ, IF, kar
from s_D_rahip import *
from s_D_karin import karin
from s_D_mizrak import saplan3, dokul
# ---------- anlar (hepsi söze bağlı)
TB, TE = Z['SAHNE']['D'], Z['SAHNE']['E']; ADIM = 8/30                      # ADIM: iki ayak basışı arası
d1, dR, dL, d1e = A('D01'), A('D01@rahip'), A('D01@Laok'), A('D01$')
dIn = A('D01@indi'); dK2 = dIn+.02-4*ADIM; dK1 = max(d1+.25, dK2-.807)      # topuk vurup durur; sıçrayıştan sonra ilk basış; kapı patlar
dSic = dK2-.337                                                             # eşikten sıçrar
d2, dSiz, dGit, dSan, d2e = A('D02'), A('D02@siz'), A('D02@Gittiler'), A('D02@sandınız'), A('D02$')
d3, dIc, dAd, dVar, dBas, dHil, d3e = A('D03'), A('D03@içinde'), A('D03@adam'), A('D03@var'), A('D03@başka'), A('D03@hile'), A('D03$')
dYa = A('D03@ya#2'); dAlev = dBas-.03                                       # karnın içi birden tutuşur
d4, dKor, dHed, dBil, d4e = A('D04'), A('D04@korkarım'), A('D04@hediye'), A('D04@bile'), A('D04$')
d5, dKal, dAt, dKar, dFir, d5e = A('D05'), A('D05@kaldırıp'), A('D05@atın'), A('D05@karnına'), A('D05@fırlattı'), A('D05$')
d6, dIn6, d6e = A('D06'), A('D06@inledi'), A('D06$')
d7, dDuy, dO, dBiri, dVur, dTru, dBug, dAya, d7e = A('D07'), A('D07@duydu'), A('D07@O'), A('D07@biri'), A('D07@vursaydı'), A('D07@Truva'), A('D07@bugün'), A('D07@ayaktaydı'), A('D07$')
d8, dSir, dBag, dKop = A('D08'), A('D08@sırada'), A('D08@bağırış'), A('D08@koptu')
tF = dFir+.02; tS = min(tF+.27, d6-.5)                # mızrak elden çıkar, saplanır
tGOZ = min(d6+.84, d7-1.0)                            # inilti göze varır
dKes = d5-.30; dSeh = dTru-.06; dGer = d8-.34         # düz kesmeler: atış planı, şehir, yeniden üç adam
def dz(L, ara=.03):
    """anlar kayarsa sıra bozulmasın: her an bir öncekinden en az 'ara' sonra"""
    o = [L[0]]
    for q in L[1:]: o.append((max(q[0], o[-1][0]+ara), *q[1:]))
    return o
ap = lambda t, a, b: float(sg(t, a, b))
# ---------- kamera: beş plan, aralarında düz kesme
PLAN = [dz([(TB, (1990, 3010, 4.0)), (d1, (1992, 3006, 4.06), io)]),
    dz([(d1, (3352, 2262, 2.95)), (dK1-.02, (3356, 2258, 3.10), io), (dSic+.02, (3350, 2262, 3.0), io), (dIn-.22, (3015, 2470, 1.24), git), (dIn+.55, (2838, 2452, 1.13), cik), (dL+.10, (2850, 2430, 1.17), io), (d2+.35, (2775, 2264, 1.66), io), (dGit, (2745, 2252, 1.78), io), (d2e, (2722, 2248, 1.88), io), (d2e+.10, (2716, 2252, 1.88), io), (d2e+.36, (2005, 2890, 1.40), git), (dBas, (1985, 2880, 1.45), io), (d3e+.08, (1968, 2858, 1.46), io), (d4+.40, (1905, 2590, 1.42), io), (d4e+.05, (1890, 2560, 1.52), io)]),
    dz([(dKes, (2840, 2462, 1.05)), (dKal, (2850, 2455, 1.08), io), (tF-.02, (2835, 2450, 1.13), io), (tS+.01, (2016, 2640, 1.50), serbest(gir)), (tS+.11, (1996, 2646, 1.55), serbest(cik)), (d6-.62, (1978, 2636, 1.60), io), (d6+.78, (1892, 2566, 1.46), io), (d7-.55, (1886, 2562, 1.50), io), (d7+1.0, (2596, 2985, 1.55), io), (dBiri+.8, (2576, 2986, 1.74), io), (dSeh, (2572, 2986, 1.86), io)]),
    dz([(dSeh, (2720, 1290, .96)), (dGer, (2790, 1240, 1.02), io)]),
    dz([(dGer, (2560, 2986, 1.82)), (dBag-.02, (2580, 2982, 1.98), io), (dBag+.12, (2564, 2990, 1.88), cik), (TE-.26, (2540, 2986, 1.80), io), (TE, (1112, 2345, 2.3), lambda u: u**2.2)])]
def kam0(t): return yol(t, PLAN[max([0]+[i for i, p in enumerate(PLAN) if t >= p[0][0]-1e-6])])
def kam_(t):
    x, y, z = kam0(t); a, b = el(t, 2.4, 11); s = O.sars(t, [(dK1, 9.), (dK2, 5.), (dIn+.02, 12.), (dR+.02, 6.), (tS, 24.), (dIn6+.02, 5.)]); return x+(a+s[0])/z, y+(b+s[1])/z, z
# ---------- kalabalık: kim nereye bakar, yüzü ne der
TABAN = {'01': -1, '02': -1, '03': -1, '04': 1, '05': -1, '06': 1, '07': -1, '08': -1, '09': 1, '10': 1, '11': 1, '12': 1, '13': 1, '14': 1, '15': 1, '16': 1, '17': -1, '18': 1, '19': 1, '20': -1, '21': -1, '22': -1, '23': -1}
BASX = {'01': 1680, '02': 1810, '03': 1940, '04': 2130, '05': 2240, '06': 2370, '07': 2470, '08': 2640, '09': 890, '10': 990, '11': 1186, '12': 1030, '13': 1216, '14': 1300, '15': 2300, '16': 2437, '17': 2500, '18': 2745, '19': 2900, '20': 3040, '21': 3230, '22': 3380, '23': 3520}
ES = {'01': '03', '02': '03', '03': '04', '04': '03', '05': '06', '06': '05', '07': '06', '08': '07', '09': '11', '10': '11', '11': '09', '12': '14', '13': '14', '14': '12', '15': '17', '16': '17', '17': '18', '18': '17', '19': '20', '20': '19', '21': '22', '22': '21', '23': '22'}
UST, ALT, UCU_ = ('02', '08', '06', '07', '05', '04', '03', '01'), ('11', '10', '14', '09', '13', '12', '16', '17', '22', '19', '15', '23', '21', '20', '18'), ('17', '18', '19', '20', '16')
YB = lambda no: 1850. if no < '09' else 2800. if no in ('09', '10', '11') else 3080.
ATX, RAX = (1950., 2750.), (2850., 2230.)
BAKIS = dz([(TB-9, ATX, 0.), (dIn-.05, RAX, .22), (d3-.3, ATX, .2), (d4, RAX, .3), (tS, ATX, .07), (dDuy-.04, 'es', .30), (dO+.02, ATX, .12), (d8-.30, RAX, .20), (dBag, (-9e3, 2300.), 0.)])
def hedef(no, h): return (BASX[ES[no]], YB(ES[no])) if h == 'es' else h
def yon_(no, t):
    """(aynalı mı, daralma, bakış): baş hedefe döner; herkesin gecikmesi ayrı, yalnız bağırışta sıfır"""
    b = TABAN[no]; r = (O.hash_('d'+no)*7.3) % 1; f0, c, bk = None, None, (0., 0.)
    for i, (t0, h, jit) in enumerate(BAKIS):
        hx, hy = hedef(no, h); f = 1 if hx > BASX[no] else -1; tt = t0+jit*r if h != 'es' or BASX[no] > 1500 else d7+.10+.22*r; g = kis((hx-BASX[no])/420., -1, 1), kis((hy-YB(no))/420., -1, 1)
        if f0 is None: f0, c, bk = f, (f != b, 1.), g; continue
        if t < tt-.07: break
        u = ap(t, tt-.07, tt+.02); bk = tuple(p+(q-p)*u for p, q in zip(bk, g))
        if t >= tt and f != f0: u = kis((t-tt)/(.13 if jit == 0 else .20)); c = ((f if u >= .5 else f0) != b, max(.30, abs(1-2*u)**.6) if u < 1 else 1.); f0 = f
    return c[0], c[1], bk
YUZ_ = dz([(TB-9, 'merak', 0.), (dIn, 'sus', .2), (d3e, 'irkil', .3), (d4, 'sus', .3), (dKal, 'merak', .2), (tS, 'irkil', .06), (tS+.9, 'sus', .3), (dIn6, 'irkil', .08), (dDuy, 'merak', .3), (dVur, 'sus', .2), (d8-.3, 'merak', .2), (dBag, 'irkil', .0), (dBag+.7, 'merak', .3)])
def ifade_(no, t, ay, bk, L=YUZ_):
    if not IF or no not in EYUZ: return None
    r = (O.hash_('f'+no)*5.1) % 1; f = IF[L[0][1]]
    for t0, ad, jit in L[1:]:
        tt = t0+jit*r
        if t < tt: break
        f = kar(f, IF[ad], ap(t, tt, tt+.12))
    kp = O.kirpma(t, O.hash_(no), 2.9, .15, yasak=[(tS-.1, d7), (dBag-.2, TE)]); return {**f, 'bx': bk[0]*(-1 if ay else 1), 'by': bk[1]*.8, 'ac': f['ac']*(1-kp)}
def irkil(t, L, no, g=1.):
    """L: [(an, güç)] -> geri kaçma 0..1 (hızlı gider, ağır döner)"""
    r = (O.hash_('i'+no)*3.7) % 1; return g*sum(k*O.vur(t, a+.10*r, .16, 0., .18)*(1-ap(t, a+.5+.3*r, a+1.3+.4*r)) for a, k in L)
def halk(K, kam, t, kim, dx_=0., **ortak):
    for no in kim:
        ay, sx, bk = yon_(no, t); i = irkil(t, [(tS, .8), (dIn6, .5), (dBag, .35)], no); s = 1 if BASX[no] > 2050 else -1; kw = dict(golge=0., **ortak); tek = no in ('02', '06', '16', '19')
        if tek: kw['ayna'] = ay
        else: kw['bas_ayna'] = ay
        yolac = 105*ap(t, dKal+.15, dAt+.25)*(no in ('08', '07', '05', '06')) if t < tS+1 else 0.      # atış yolunu açarlar
        adam(K, no, kam, t, egil=s*.07*i-(.05 if yolac else 0)*O.zarf(t, dKal+.15, .15, .2, .3), dx=s*16*i+s*dx_-yolac, bas_rot=(-.05*s*i), bas_sx=sx, ifade=ifade_(no, t, ay, bk), **kw)
KAP = lambda t: .03+.05*sum(max(0., yay(t-a, 7., 7.)) for a in (tS, dIn6))
def titre(u): return .034*math.exp(-1.5*u)*math.sin(2*math.pi*8.2*u)+.014*math.exp(-5*u)*math.sin(2*math.pi*21*u) if u > 0 else 0.
def buyuyen_goz(K, kam, t):
    """iniltide atın iki gözü büyür: göz çevresi içeriden dışarı şişer, sonra yarıya iner"""
    g = .34*O.vur(t, tGOZ, .14, 0., .30)*(1-.45*ap(t, tGOZ+.7, tGOZ+1.2)); X, Y, z = kam; q = z*S
    if g < .01: return
    a = -.05*ap(t, tGOZ-.10, tGOZ+.08); c, s = math.cos(a), math.sin(a)
    for gx, gy, r in ((1697, 2364, 44.), (1813, 2380, 32.)):
        dx, dy = gx-1612, gy-2290; ex, ey = (1612+c*dx-s*dy-X)*q+W/2, (2290+s*dx+c*dy-Y)*q+H/2; R = r*q; x0, y0, x1, y1 = max(0, int(ex-R)), max(0, int(ey-R)), min(W, int(ex+R)+1), min(H, int(ey+R)+1)
        if x1-x0 < 4 or y1-y0 < 4: continue
        u, v = xx[y0:y1, x0:x1]-ex, yy[y0:y1, x0:x1]-ey; k = 1/(1+g*np.clip(1-(u*u+v*v)/(R*R), 0, 1)**1.5); K[0][y0:y1, x0:x1] = cv2.remap(K[0], (ex+u*k).astype(f32), (ey+v*k).astype(f32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
# ---------- D01: kapıdan önümüze (yerdeki düz yol; ölçek perspektiften gelir)
HIZ = 2370.                                           # koşu hızı (birim/sn): basan ayak yerinde kalsın diye s_D_poz'daki adım boyundan
def yer3(d): D = 5950-.96*d; s = 2500/D; return 3060+(728.6-.26*d)*s, 2119+781*s, s
ON = yer3(3614.)                                      # durduğu yer (dünya x, y, ölçek)
def kosu(K, kam, t):
    """(ad, çizim sırası, yol) anına göre: eşik, sıçrayış, koşu, fren"""
    tb = dIn+.02
    if t < dK2:
        u = t-dK1; i = kac('kapi', u); c = bilgi('kapi')['c'][i]; d = 74-c['aS'][0] if u < .47 else 154-c['aG'][0] if u < .57 else 238+HIZ*(u-.57); ad = 'kapi'
    elif t < tb: p = (t-dK2)/(2*ADIM); i = int(p*16+.5) % 16; d = 800+HIZ*(t-dK2); ad = 'kos'
    else: u = t-tb; ad = 'fren'; i = kac('fren', u); d = 3524+150*cik(kis(u/.20))-bilgi('fren')['c'][i]['aS'][0]
    x, y, sc = yer3(d); u = t-dK1; w = 2*math.pi; kos_ = ap(t, dSic+.05, dK2)*(1-ap(t, tb-.02, tb+.08)); fr = t-tb; f_ = math.exp(-4.4*max(0, fr))*math.sin(w*1.55*max(0, fr))
    sk = (62*kos_+10*math.sin(w*t*3.75)*kos_-92*f_+22*ap(u, 0, .08)*math.exp(-6*max(0, u)), -26*kos_+15*math.sin(w*t*3.75+1)*kos_-34*abs(f_)); br = -.05*kos_+.045*math.sin(w*(t-dK2)/ADIM+.9)*kos_+.13*f_-.10*O.zarf(t, dK1+.10, .10, .22, .10)
    mm = None
    if t < dSic+.10:      # sapın arkası henüz kapının içinde
        mm = maske(kam, KAPI).astype(f32)/255; b = bilgi('kapi')['c'][i]; mm[:, :max(0, int((x+b['tutG'][0]*sc-kam[0])*kam[2]*S+W/2+4))] = 1.
    ton = tuple([.62+.38*ap(t, dK1, dK1+.22)]*3); goz = (-.9, .35) if t < dSic else (-.6, .55); ag = .28+.45*O.zarf(t, dK1+.08, .08, .30, .15)+.30*kos_*(.5+.5*math.sin(w*(t-dK2)/ADIM))+.35*O.zarf(t, tb, .06, .5, .4)
    rahip3(K, kam, x, y, sc, ad, i, bas_rot=br, bakis=goz, kirp=-.30*O.zarf(t, dK1+.06, .06, .35, .15), agiz=min(1., ag), kas=.6, sakal=sk, miz_maske=mm, tut=690, ton=ton if t < dK1+.25 else None, basd=(0, 0))
def dur_(t):
    """fren çiziminin sonuyla aynı duruş; üstü ayrı: (alt, üst)"""
    return ('por', kac('por', t-d2))
def konus(K, kam, t):
    """D01 sonu ve D02: yakın çizimler; söz ağızda, el ve mızrak sözün anlattığını gösterir"""
    x, y, sc = ON; ag = PO.soz_agzi(t, ['D02', 'D03']); vr = O.zarf(t, d2-.03, .07, .10, .35)+.7*O.zarf(t, dSiz-.03, .07, .06, .3)+O.zarf(t, dGit-.03, .07, .12, .35)+.8*O.zarf(t, dSan-.03, .07, .10, .4)
    bx = kf(t, dz([(dL-1, (-.9, .45)), (d2-.10, (-.9, .45)), (d2, (-1., .35)), (dGit-.06, (-1., .35)), (dGit+.06, (-1., -.2)), (dSan-.02, (-1., -.15)), (dSan+.08, (-.9, .4)), (d2e, (-.9, .4)), (d2e+.1, (-1., .7))])); ne = math.sin(t*5.2)*(1-ap(t, d1e, d2)); kp = max(O.zarf(t, dL-.05, .05, .02, .08), O.zarf(t, dGit-.12, .05, .02, .08))-.30*min(1., vr)
    sk = (10*math.sin(t*2.1)+26*vr*math.sin(t*9), -8*vr); agz = max(.10+ag*1.10, .16+.10*vr) if t > d2-.05 else .22+.14*(.5+.5*ne); br = -.03-.07*vr+.012*ne
    b_ = bilgi('por')['c'][kac('por', t-d2)]['sapG']; myon = b_+.05*math.pi*ap(t, dGit+.02, dGit+.16)*(1-ap(t, d2e+.02, d2e+.16))
    if t < d2-.14: rahip3(K, kam, x, y-1.6*ne, sc, 'dur', 0, bas_rot=br, bakis=bx, kirp=kp, agiz=agz, kas=.6, sakal=sk, tut=760)
    else: rahip3(K, kam, x, y, sc, 'dalt', 0, ust=dur_(t), bas_rot=br, bakis=bx, kirp=kp, agiz=min(1., agz), kas=.7, sakal=sk, tut=760-90*ap(t, dGit-.08, dGit+.08), miz_yon=myon, basd=(-5*vr, 3*vr))
def flama_(F, t, kam):
    if t < dL-.06 or t > d2+.06: return
    X, Y, q = kam; u = cik(kis((t-dL+.06)/.34))*(1-gir(kis((t-(d2-.16))/.20))); flama(F, (2926-X)*q+960, (2104-Y)*q+540, 1.25*q, u, t, rot=-.045, dal=.5+1.2*math.exp(-3.2*max(0, t-dL)))
# ---------- üç adam: gövde s_D_poz çizimi, baş E sahnesinin oynayan yüzleri. A: baltalı ('18'), B: el baltalı ('19'), C: mızraklı ('20')
UCLU = dict(A=('v1', '18', 2556., 3206., 1.05), B=('v2', '19', 2792., 3166., .98), C=('v3', '20', 3022., 3210., 1.02))
def bas_yonu(L, t):
    """L: [(an, yön -1 sol/+1 sağ, bx, by)] -> (yön, daralma, bakış)"""
    y, sx, b = L[0][1], 1., L[0][2:4]
    for t0, yn, bx, by in L[1:]:
        if t < t0-.05: break
        u = ap(t, t0-.05, t0+.05); b = (b[0]+(bx-b[0])*u, b[1]+(by-b[1])*u)
        if yn != y and t >= t0: u = kis((t-t0)/.10); sx = .74+.26*abs(1-2*u) if u < 1 else 1.; y = yn if u >= .5 else y
        elif t >= t0: sx = 1.
    return y, sx, b
def kisi3(K, kam, kim, x, y, sc, i, ifade, yon, sx, bakis, rot=0., bas_rot=0., ayna=False, silah=None, basd=(0., 0.), ton=None):
    """x, y: boynun dünya yeri. silah: (tür, yön, ölçek[, uçtan tutulan yere uzaklık]); yön ekran radyanı, yumrukların arkasından geçer"""
    ad, no = UCLU[kim][:2]; b = bilgi(ad)['c'][i]; s = -1 if ayna else 1; n = b['boyun']; c, r = math.cos(rot), math.sin(rot); T = lambda q: (x+((q[0]-n[0])*s*c-(q[1]-n[1])*r)*sc, y+((q[0]-n[0])*s*r+(q[1]-n[1])*c)*sc); ek = {} if ton is None else dict(ton=ton)
    if silah:
        tur, yn, ss = silah[:3]; g = T(b['tutG'])
        if tur == 'balta': e = T(b['tutS']) if kim == 'A' else g; m = ((g[0]+e[0])/2, (g[1]+e[1])/2) if kim == 'A' else g; d = np.array((math.cos(yn), math.sin(yn)))*(-34 if kim == 'A' else -52)*ss; koy(K, 'sD_balta', m[0]-d[0], m[1]-d[1], kam, sc=ss, rot=yn, sy=1., **ek)
        else: mizrak_(K, kam, g[0], g[1], ss, yn, silah[3], **ek)
    X, Y = T((0., 0.)); koy(K, cizim(ad, i), X, Y, kam, sc=sc, rot=rot, ayna=ayna, **ek); yz = _eyuz(no, {**ifade, 'bx': bakis[0]*(1 if yon == EYUZ[no]['yon'] else -1), 'by': bakis[1]}, kam[2]*S*sc); koy(K, yz, x+basd[0]*sc, y+basd[1]*sc, kam, sc=sc, rot=rot+bas_rot, sx=sx, ayna=yon != EYUZ[no]['yon'], **ek)
def karma(L, t):
    f = IF[L[0][1]]
    for t0, ad in L[1:]: f = kar(f, IF[ad] if isinstance(ad, str) else {**DUZ, **ad}, ap(t, t0, t0+.12))
    return f
KARAR = dict(ac=.80, kas=-.35, ic=-.55, ag=.10, gul=-.3)      # dişini sıkmış
def uclu(K, kam, t):
    """D07-D08"""
    in_ = lambda g: 1-kis((t-(dBag+.10+g))/1.15); n1, n2, n3 = [bilgi(q)['n'] for q in ('v1', 'v2', 'v3')]; T1 = bilgi('v1')['T']
    def sira_(ad, t0, son, son2=None):      # kalkış -> bekleme -> (son2: biraz daha geriye) -> ağır iniş
        T = bilgi(ad)['T']; u = t-t0; k = kac(ad, min(max(0, u), T[son]));
        if son2 is not None and t > dSir-.02: k = kac(ad, T[son]+(T[son2]-T[son])*cik(kis((t-dSir+.02)/.34)))
        return k
    ks = [sira_('v1', dBiri-.06, 6, 8), sira_('v2', dBiri+.16, 6), sira_('v3', dBiri+.30, 6)]
    if t > dBag:
        for j, (g, n) in enumerate(((.10, n1), (.0, n2), (.22, n3))): ks[j] = int(round((1-io(1-in_(g)))*(ks[j] if j == 0 else 6)))
    kalk = ap(t, dBiri+.4, dBiri+.6)*(1-ap(t, dBag, dBag+.15)); tit = .010*math.sin(t*38)*kalk*(1+1.2*ap(t, dSir, dBag)); si = irkil(t, [(dBag, 1.)], 'x')
    yC = bas_yonu([(TB, -1, -.8, -.1), (d7+.25, -1, -1., .0), (dO, -1, -.9, .3), (dVur+.35, -1, -1., .1), (dGer, -1, -.9, .3), (dBag, -1, -1., -.45)], t); yB = bas_yonu([(TB, -1, -.8, .3), (d7+.10, 1, .9, 0.), (dO+.05, -1, -.9, .3), (dVur+.30, 1, .8, .1), (dGer, 1, .9, .1), (dBag, -1, -1., -.5)], t); yA = bas_yonu([(TB, -1, -.8, .4), (dDuy-.05, 1, 1., -.1), (dO, -1, -.7, .7), (dVur+.18, -1, -.7, .7), (dVur+.42, 1, 1., -.05), (dGer, -1, -.7, .75), (dBag-.42, 1, 1., -.05), (dBag, -1, -1., -.55)], t)
    f = lambda L: karma([(TB, 'merak')]+L+[(dBag, 'irkil'), (dBag+.75, 'sus')], t); fA = f([(dDuy-.05, 'irkil'), (dO, 'sus'), (dBiri, KARAR), (dVur+.38, 'merak'), (dGer-.1, KARAR), (dBag-.40, 'merak')]); fB = f([(d7+.1, 'irkil'), (dO, 'sus'), (dBiri+.2, KARAR), (dVur+.3, 'merak'), (dSir, 'sus')]); fC = f([(dDuy, 'irkil'), (dBiri+.2, 'sus'), (dVur, KARAR), (dVur+.5, 'merak'), (dSir, KARAR)])
    ka = O.kirpma(t, 3.1, 2.4, .13, yasak=[(dBiri-.1, dVur+1.1), (dBag-.5, TE)]); fA = {**fA, 'ac': fA['ac']*(1-ka)}
    sA = -1.75+(-.80+1.75)*kis(ks[0]/5)+(.44*kis((ks[0]-6)/2)); sB = -1.9+.9*kis(ks[1]/5); kC = kis(ks[2]/5); sC = math.pi*(1.545-.505*kC)
    for kim, i, fy, (yn, sx, bk), sl, r in (('C', ks[2], fC, yC, ('mizrak', sC-tit, .72, 640+170*kC), -.3), ('B', ks[1], fB, yB, ('balta', sB+tit, .80), .2), ('A', ks[0], fA, yA, ('balta', sA+1.4*tit, 1.18), 0.)):
        ad, no, x, y, sc = UCLU[kim]; ne = math.sin(t*2.3+r*9); kisi3(K, kam, kim, x+10*si, y-2*ne-6*si, sc, i, fy, yn, sx, bk, rot=.045*si+tit*.3, bas_rot=.02*ne-.06*si, silah=sl, basd=BASD[kim])
BASD = dict(A=(2., -40.), B=(-6., 34.), C=(4., -32.))
def on_uclu(K, kam, t):
    """D02: aynı üç adam öne sokulur, ona bakar; bağırışta geri kaçar, denize bakar, ona döner"""
    a = d2-.42
    if t < a: return
    for j, (kim, x, y, sc) in enumerate((('C', 2272., 2440., 1.06), ('B', 2570., 2346., 1.06), ('A', 2412., 2478., 1.18))):
        u = cik(kis((t-a-.09*j)/.52)); r = irkil(t, [(d2, 1.), (dSiz, .35), (dGit, .5)], kim); ad = abs(math.sin(u*math.pi*2))*(1-u)*26; g_ = dGit+.10+.06*j; yn, sx, bk = bas_yonu([(TB, 1, .9, -.35), (g_, -1, -1., -.1), (dSan+.16+.06*j, 1, .9, -.4), (d2e+.12+.05*j, -1, -.6, .6)], t); f = karma([(TB, 'merak'), (d2, 'irkil'), (d2+.8, 'sus'), (g_, 'merak'), (dSan+.14, 'irkil')], t)
        eg = O.vur(t, dGit-.02+.04*j, .16, .04, .10)*(1-ap(t, dSan+.10, dSan+.45)); kisi3(K, kam, kim, x-560*(1-u)-44*r-22*eg, y+80*(1-u)-ad+12*r+92*eg, sc, 0, f, yn, sx, bk, rot=-.07*r-.05*eg, bas_rot=-.08*r, basd=BASD[kim])
# ---------- D04: fısıltı
EKR = (960., 540., 1.)
def fisilti(K, t):
    g = O.vur(t, d4-.30, .34, .05, .08)*(1-gir(kis((t-(dKes-.22))/.22)))
    if g < .01: return
    fis = PO.soz_agzi(t, 'D04'); i = kac('fis', max(0., min(t-d4+.10, d4e+.40-t)));      # el söz bitince aynı pozlardan geri iner (bir karede kaybolmaz)
    bx = kf(t, dz([(d4-.4, (-.9, .3)), (d4-.10, (-.6, .2)), (d4+.05, (.05, .02)), (dHed-.05, (.05, .02)), (dHed+.05, (-1., .05)), (dBil-.10, (-1., .05)), (dBil, (.05, .0)), (d4e+.3, (.05, .02))])); kp = max(O.zarf(t, d4-.02, .05, .02, .08), O.zarf(t, dKor+.25, .05, .02, .09), O.zarf(t, d4e+.10, .05, .02, .09))
    rahip3(K, EKR, 1500+620*(1-g)+3*math.sin(t*1.7), 2492+60*(1-g)+4*math.sin(t*2.4), 2.72, 'fis', i, bas_rot=.05+.03*fis, bakis=bx, kirp=kp, agiz=.05+fis*.40, kas=.45, sakal=(6*math.sin(t*2), 0), miz=False, yerg=0)
    X_, Y_ = 1500+620*(1-g)+3*math.sin(t*1.7), 2492+60*(1-g)+4*math.sin(t*2.4); h = bilgi('fis')['c'][i]['tutG']; m = np.clip((66*2.72-np.hypot(xx/S-(X_+h[0]*2.72), yy/S-(Y_+(h[1]-14)*2.72)))/6, 0, 1).astype(f32); koy(K, cizim('fis', i), X_, Y_, EKR, sc=2.72, maske=m)      # el başın önünde
# ---------- D05: atış
XA, YA = 3296., 2884.
def atis(K, kam, t):
    u = t-tF; i = kac('atis', u); ger = ap(t, dKal, dAt+.1)*(1-ap(t, tF-.1, tF)); tit = math.sin(t*41)*ap(t, dAt-.05, dAt+.2)*(1-ap(t, tF-.22, tF-.12)); f_ = math.exp(-3.6*max(0, u))*math.sin(2*math.pi*1.3*max(0, u)) if u > 0 else 0.; b = bilgi('atis')['c'][i]
    ag = .10+.18*ger+.80*O.zarf(t, tF-.05, .05, .35, .5); rahip3(K, kam, XA+1.5*tit, YA, 1., 'atis', i, bas_rot=-.10*ger+.10*ap(t, tF-.1, tF+.05)*math.exp(-2*max(0, u)), bakis=(-1., .45), kirp=.22*ger*(1-ap(t, dAt, dAt+.1)), agiz=ag, kas=.8, sakal=(14*ger-88*f_, -26*abs(f_)), miz=u < 0, tut=700, miz_yon=b['sapG']+.006*tit)
@functools.lru_cache(1)
def birakis(): b = bilgi('atis')['c'][kac('atis', -.001)]; h = XA+b['tutG'][0], YA+b['tutG'][1]; return h, b['sapG']
SY = math.atan2(*(UC-KOK)[::-1]) % (2*math.pi)
def ucan(K, kam, t):
    u = kis((t-tF)/(tS-tF)); (hx, hy), yn = birakis(); h1 = UC+(KOK-UC)*700/float(np.hypot(*(KOK-UC))); v = u**1.08; mizrak_(K, kam, hx+(h1[0]-hx)*v, hy+(h1[1]-hy)*v-26*math.sin(u*math.pi), 1., yn+(SY-yn)*u**.8+.02*math.sin(u*9)*(1-u), 700)
# ---------- D07: şehir bir an öğle ışığında, sonra gölge
def gun(K, t):
    if not dSeh <= t < dGer: return
    F, E = K; g = O.zarf(t, dTru-.02, .22, max(.05, dAya+.10-dTru-.22), .42); u = kis((t-dTru)/max(.3, dAya+.35-dTru)); lx = -1.25+2.4*u; los = np.exp(-(((uu-lx)*.8)**2+((vv+.30)*.7)**2)); F *= (1+g*(.26+.42*los))[..., None]*np.array((1-.08*g, 1., 1+.04*g), f32); K[1][..., 0] *= 1-.60*g
    isikla(K, 0., lx, -.6, guc=.42*g, altin=1., cam=2.4); golge = ap(t, dAya+.10, dAya+.60); F *= (1-.80*golge*np.clip(sg(uu, 1.9-3.4*ap(t, dAya+.05, dAya+.70), 2.7-3.4*ap(t, dAya+.05, dAya+.70)), 0, 1))[..., None]
def kare(t, don=None):
    kam = kam_(t); K = levha('levha_z').ciz(kam); X, Y, z = kam; kapida = d1 <= t < dSeh and X+960/z > 3270 and Y-540/z < 2440; adamlar = d7-.7 < t < dSeh or t >= dGer
    if kapida:
        r_ = max(0., math.sin(2*math.pi*3.75*(t-d1-.15)))**6*.055*(t > d1+.15) if t < dK1 else 0.; kapi_ac(K, kam, max(r_, ap(t, dK1-.10, dK1-.01)+.05*O.zarf(t, dK1+.02, .04, .02, .12)))
    if Y+540/z > 1700 and not (d2e+.24 < t < dKes or tS-.01 < t < dSeh): halk(K, kam, t, UST)      # yakın planlarda arka sıranın yalnız bacağı kalıyordu: tepeden asılmış okunur, çizilmez
    if X-960/z < 1200: O.kisi(K, 'l_priamos_govde', kam, t, golge=0.)
    # at
    sas = ap(t, tGOZ-.10, tGOZ+.08)*(1-.35*ap(t, d7-.6, d7)); bk = kf(t, dz([(TB, SAG), (d4+.5, (.4, .3)), (dHed+.02, (.4, .3)), (dHed+.22, (1., .1)), (d5, (1., .1)), (tS-.02, (.6, .2)), (tS+.1, (1., .5)), (d6, (1., .7)), (tGOZ+.42, (1., .8)), (tGOZ+.60, BIZ), (dBag, BIZ), (dBag+.08, SOL)])); at(K, kam, bakis=bk, kirp=O.zarf(t, tGOZ+.40, .05, .03, .09), bas=-.05*sas if t > d6 else 0., ac=KAP(t), sasir=sas, golge=.14, t=t)
    if d2e < t < d4:
        al_ = 1. if t >= dAlev else (1. if dYa+.02 <= t < dYa+.09 else 0.); karin(K, kam, kis((t-(d3-.03))/max(.3, dAd-.12-(d3-.03)))**.85, goz=ap(t, dAd-.01, dAd+.05), alev=al_, sol=gir(kis((t-(d3e-.06))/.24)), t=t, buyu=.55+.45*cik(kis((t-dAlev)/.22)) if t >= dAlev else .5)
        a, b = d2e+.14, d4-.34; u = O.vur(t, a+.10, .22, .05, .10)*(1-gir(kis((t-b)/.26))); q = np.array((2243., 2752.))+(KOK-UC)/float(np.hypot(*(KOK-UC)))*(6+620*(1-u))      # rahibin mızrağı: karanlık bu uçtan yayılır
        if u > .01: h = q+(KOK-UC)/float(np.hypot(*(KOK-UC)))*700; mizrak_(K, kam, h[0], h[1], 1., SY+.010*math.sin(t*5.1), 700)
    if tGOZ-.05 < t < d7+.6: buyuyen_goz(K, kam, t)
    if t > tS and not dSeh <= t < dGer: saplan3(K, kam, t-tS, titre(t-tS)+.55*titre(t-dIn6-.02), ap(t, dIn6, dIn6+.5))
    if d2-.4 < t < d2e+.3: g = .46*ap(t, d2-.35, d2+.1)*(1-ap(t, d2e+.12, d2e+.22)); K[0][:] *= 1-g*(.45+.55*np.clip(sg(uu, .55, -.15), 0, 1))[..., None]; K[1][..., 0] *= 1-g      # arkadaki kalabalık geri çekilir, konuşan öne çıkar
    izler = d1+.1 < t < dL-.06      # kamera koşanı izler: zemin akar, o net kalır
    if izler: K = tuple(yolbul(q, kam0, t, 30, .5) for q in K)
    if dK1-.04 <= t < dL-.06: kosu(K, kam, t)
    elif dL-.06 <= t < d2e+.40 and X+960/z > 2700: konus(K, kam, t)
    if dKes <= t < d6+.5: atis(K, kam, t)
    if t < d2e+.40 and Y < 2540: on_uclu(K, kam, t)
    if Y+540/z > 2790 and t >= d1: halk(K, kam, t, [q for q in ALT if not (adamlar and q in UCU_)], dx_=260*ap(t, d2e+.1, d3-.1)*(1-ap(t, d4-.2, d4)))
    if adamlar: uclu(K, kam, t)
    F, E = K
    if d1 < t < d2+.3:
        x_, y_, s_ = yer3(3480.); xk, yk, sk_ = yer3(800.); O.toz(F, kam, x_, y_, t, dIn+.03, en=520, yuk=70, n=26, guc=.32, renk=(.62, .74, .80), tohum=1); O.toz(F, kam, xk, yk, t, dK2, en=200, yuk=30, n=12, guc=.26, renk=(.62, .74, .80), tohum=2)
        for k in range(1, 4): a = yer3(800+HIZ*ADIM*k+150); O.toz(F, kam, a[0], a[1], t, dK2+ADIM*k, en=170*a[2], yuk=36*a[2], n=8, guc=.22, renk=(.62, .74, .80), tohum=5+k, sure=.9)
    gun(K, t); lx = kf(t, dz([(TB, -.3), (d1+.4, .4), (dIn, -.4), (d2, -.5), (d3, .3), (d4, -.6), (d5, -.2), (tS, .5), (d7, -.5), (dO, .4), (d8, -.3)])); isikla(K, t, lx, -.5, guc=.95, altin=1.0-.5*O.zarf(t, dIn6, .3, max(.1, d7-dIn6-.6), .3)-.75*O.zarf(t, dTru-.05, .2, max(.1, dAya+.1-dTru), .4), cam=.6); F = K[0]
    if d4-.3 < t < dKes: F *= 1-.26*ap(t, d4-.25, d4)
    yavas = d6-.7 < t < d6+.85 or d7-.6 < t < d7+1.05 or d3e < t < d4+.5; F = F if izler else yolbul(F, kam0, t, 30, .24 if yavas else .5); K = (F, K[1]); fisilti(K, t); flama_(K[0], t, kam)      # ağır kaymalarda deklanşör kısa: resim okunur kalsın
    if tF <= t < tS+.02: ucan(K, kam, t)
    if t > tS and t < dSeh: dokul(K, kam, t-tS); dokul(K, kam, t-dIn6-.06, n=9, hiz=.32, tohum=51, omur=1.3)
    return bitir(parla(K[0], .90, 14, .20), int(t*30), ken=.85)
