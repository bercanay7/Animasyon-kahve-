"""D: RAHİP. Tek uyanık adam; hız. Bütün sahne tek dünyada geçer (levha_z + at + kesikler), kamera orada sıçrar; rahibin portresi kameraya yakın ayrı bir kattır.
Vuruşlar (kim ne istiyor):
  D01  kapaktan kaleye savrulma: mazgalların arkasında kukla gibi koşan minik adam -> burçta daha iri -> alttaki kapıyı açıp fırlar, iki sıçrayışta önümüze iner; adı arkasından flama gibi açılır
  D02  yüzü kareyi doldurur, bağırır; arkadakiler geri kaçar; "Gittiler mi" deyince hepsi denize bakar, "sandınız" deyince ona döner
  D03  omzunun üstünden atın karnı: mızrağının ucundan SİYAH mürekkep akar, içerideki dokuz adam çizilir; "adam"da hepsi gözünü AÇAR ve ona bakar. "başka bir hile"de çizgiler girdap olur, düğümlenir, çekilince çözülüp kaçar (imza an)
  D04  bize döner, fısıldar; "hediye"de arkadaki atın gözü ona kayar
  D05  kol geriye gerilir, herkes nefesini tutar; mızrak kareyi boydan boya geçer (kamera onunla), beyaza saplanır, mine çatlar, sapı titrer
  D06  inilti: saplandığı yerden halkalar, altınlar sırayla parlar; atın gözü büyür, sonra bize kayar
  D07  herkes birbirine bakar: sen de duydun mu? Beş sopa kalkar, yarı yolda durur. Şehir bir an öğle güneşinde ışıldar, sonra gölge geçer
  D08  sopalar hâlâ havada; bağırışta bütün başlar AYNI karede sola döner, yalnız rahip ata bakar. Kamera sola savrulur"""
from motor import *
from zaman import A, Z
import oyun as O, portre as PO
from at import at, BIZ, SAG, SOL
from s_D_kisi import *
from s_D_ront_oyna import ront, dugum
# ---------- anlar (hepsi söze bağlı)
TB, TE = Z['SAHNE']['D'], Z['SAHNE']['E']
d1, dK, dA, dK1, dK2, dIn, dR, dL, d1e = A('D01'), A('D01@kaleden'), A('D01@adam'), A('D01@koşa'), A('D01@koşa#2'), A('D01@indi'), A('D01@rahip'), A('D01@Laok'), A('D01$')
d2, dSiz, dGit, dSan, d2e = A('D02'), A('D02@siz'), A('D02@Gittiler'), A('D02@sandınız'), A('D02$')
d3, dIc, dAd, dVar, dBas, dHil, d3e = A('D03'), A('D03@içinde'), A('D03@adam'), A('D03@var'), A('D03@başka'), A('D03@hile'), A('D03$')
d4, dKor, dHed, dBil, d4e = A('D04'), A('D04@korkarım'), A('D04@hediye'), A('D04@bile'), A('D04$')
d5, dKal, dAt, dKar, dFir, d5e = A('D05'), A('D05@kaldırıp'), A('D05@atın'), A('D05@karnına'), A('D05@fırlattı'), A('D05$')
d6, dIn6, d6e = A('D06'), A('D06@inledi'), A('D06$')
d7, dDuy, dO, dBiri, dVur, dTru, dBug, dAya, d7e = A('D07'), A('D07@duydu'), A('D07@O'), A('D07@biri'), A('D07@vursaydı'), A('D07@Truva'), A('D07@bugün'), A('D07@ayaktaydı'), A('D07$')
d8, dSir, dBag, dKop = A('D08'), A('D08@sırada'), A('D08@bağırış'), A('D08@koptu')
tF = dFir+.02; tS = min(tF+.27, d6-.5)                # mızrak elden çıkar, saplanır
tGOZ = min(d6+.84, d7-1.0)                            # inilti göze varır
def dz(L, ara=.03):
    """anlar kayarsa sıra bozulmasın: her an bir öncekinden en az 'ara' sonra"""
    o = [L[0]]
    for q in L[1:]: o.append((max(q[0], o[-1][0]+ara), *q[1:]))
    return o
ap = lambda t, a, b: float(sg(t, a, b))
# ---------- kamera: tek dünya
KAPAK_ = (1990, 3010, 4.0)
YOL = dz([(TB, KAPAK_), (d1-.02, (1992, 3006, 4.06), io), (d1+.42, (2590, 1150, 2.3), git), (dK+.10, (2740, 1170, 2.2), io), (dK+.36, (3110, 1500, 2.0), git), (dK1-.12, (3230, 1530, 1.98), io), (dK1+.08, (3275, 2240, 2.12), git), (dK2, (3150, 2310, 1.66), io), (dIn+.08, (2912, 2440, 1.205), git), (dR-.04, (2925, 2430, 1.24), io), (dL+.02, (3075, 2165, 1.72), git), (d1e+.12, (3066, 2160, 1.80), io),
          (d2-.04, (2790, 2215, 2.0), git), (d2e, (2760, 2210, 2.12), io), (d3-.08, (2010, 2893, 1.40), git), (dBas, (1995, 2890, 1.47), io), (d3e+.30, (1985, 2890, 1.52), io), (d4-.02, (1985, 2420, 2.05), git), (d4e, (1960, 2405, 2.25), io), (d5-.06, (2935, 2212, 1.95), git), (dKal, (2935, 2330, 1.42), io), (dAt+.10, (2896, 2410, 1.16), io), (tF, (2912, 2396, 1.215), io), (tS+.02, (2210, 2800, 2.1), gir), (tS+.10, (2196, 2806, 2.2), cik), (d6-.03, (2182, 2830, 2.42), io),
          (d6+.52, (2010, 2740, 1.12), io), (d6+.86, (1756, 2380, 4.0), git), (d7-.38, (1746, 2370, 4.5), io), (d7-.02, (1068, 2850, 2.3), git), (dDuy+.22, (1080, 2846, 2.42), io), (dDuy+.52, (2745, 3060, 2.05), git), (dO-.10, (2775, 3056, 2.15), io), (dBiri-.02, (2060, 2830, 1.32), git), (dVur+.34, (2056, 2806, 1.40), io), (dTru-.10, (2058, 2800, 1.43), io), (dTru+.20, (2720, 1270, .98), git), (d7e+.20, (2790, 1240, 1.04), io),
          (d8-.05, (2342, 2505, .70), git), (dBag-.02, (2345, 2500, .725), io), (dBag+.20, (2338, 2495, .765), cik), (TE-.27, (2300, 2480, .79), io), (TE, (1112, 2345, 2.3), lambda u: u**2.2)])
def kam_(t):
    x, y, z = yol(t, YOL); a, b = el(t, 2.4, 11); s = O.sars(t, [(dIn+.02, 15.), (dR+.02, 5.), (tS, 24.), (dIn6+.02, 6.)]); return x+(a+s[0])/z, y+(b+s[1])/z, z
# ---------- kalabalık: kim nereye bakar, yüzü ne der
TABAN = {'01': -1, '02': -1, '03': -1, '04': 1, '05': -1, '06': 1, '07': -1, '08': -1, '09': 1, '10': 1, '11': 1, '12': 1, '13': 1, '14': 1, '15': 1, '16': 1, '17': -1, '18': 1, '19': 1, '20': -1, '21': -1, '22': -1, '23': -1}
BASX = {'01': 1680, '02': 1810, '03': 1940, '04': 2130, '05': 2240, '06': 2370, '07': 2470, '08': 2640, '09': 890, '10': 990, '11': 1186, '12': 1030, '13': 1216, '14': 1300, '15': 2300, '16': 2437, '17': 2500, '18': 2745, '19': 2900, '20': 3040, '21': 3230, '22': 3380, '23': 3520}
ES = {'01': '03', '02': '03', '03': '04', '04': '03', '05': '06', '06': '05', '07': '06', '08': '07', '09': '11', '10': '11', '11': '09', '12': '14', '13': '14', '14': '12', '15': '17', '16': '17', '17': '18', '18': '17', '19': '20', '20': '19', '21': '22', '22': '21', '23': '22'}
UST, ALT = ('02', '08', '06', '07', '05', '04', '03', '01'), ('11', '10', '14', '09', '13', '12', '16', '17', '22', '19', '15', '23', '21', '20', '18')
YB = lambda no: 1850. if no < '09' else 2800. if no in ('09', '10', '11') else 3080.
ATX, RAX = (1950., 2750.), (3120., 2230.)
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
        ay, sx, bk = yon_(no, t); i = irkil(t, [(tS, .8), (dIn6, .5), (dBag, .35)], no); s = 1 if BASX[no] > 2050 else -1; kw = dict(ortak); tek = no in ('02', '06', '16', '19')
        if tek: kw['ayna'] = ay
        else: kw['bas_ayna'] = ay
        yolac = 105*ap(t, dKal+.15, dAt+.25)*(no in ('08', '07', '05', '06')) if t < tS+1 else 0.      # atış yolunu açarlar
        adam(K, no, kam, t, egil=s*.07*i-(.05 if yolac else 0)*O.zarf(t, dKal+.15, .15, .2, .3), dx=s*16*i+s*dx_-yolac, bas_rot=(-.05*s*i), bas_sx=sx, ifade=ifade_(no, t, ay, bk), **kw)
KAP = lambda t: .03+.05*sum(max(0., yay(t-a, 7., 7.)) for a in (tS, dIn6))
def at_(K, kam, t, bakis=SAG, kirp=0., bas=0., sasir=0.): at(K, kam, bakis=bakis, kirp=kirp, bas=bas, ac=KAP(t), sasir=sasir, golge=.35, t=t)
def koy_mizrak(K, kam, ux, uy, rot, sc=1., golge=.4, **kw):
    c, s = math.cos(rot)*sc, math.sin(rot)*sc; p = parca('l_mizrak'); d = np.array(p.mil)-UC; koy(K, p, ux+d[0]*c-d[1]*s, uy+d[0]*s+d[1]*c, kam, sc=sc, rot=rot, golge=golge, **kw)
def titre(u): return .034*math.exp(-1.5*u)*math.sin(2*math.pi*8.2*u)+.014*math.exp(-5*u)*math.sin(2*math.pi*21*u) if u > 0 else 0.
def buyuyen_goz(K, kam, t):
    """iniltide atın iki gözü büyür: göz çevresi içeriden dışarı şişer, sonra yarıya iner"""
    g = .34*O.vur(t, tGOZ, .14, 0., .30)*(1-.45*ap(t, tGOZ+.7, tGOZ+1.2)); X, Y, z = kam; q = z*S
    if g < .01 or z < 2: return
    a = -.05*ap(t, tGOZ-.10, tGOZ+.08); c, s = math.cos(a), math.sin(a)
    for gx, gy, r in ((1697, 2364, 44.), (1813, 2380, 32.)):
        dx, dy = gx-1612, gy-2290; ex, ey = (1612+c*dx-s*dy-X)*q+W/2, (2290+s*dx+c*dy-Y)*q+H/2; R = r*q; x0, y0, x1, y1 = max(0, int(ex-R)), max(0, int(ey-R)), min(W, int(ex+R)+1), min(H, int(ey+R)+1)
        if x1-x0 < 4 or y1-y0 < 4: continue
        u, v = xx[y0:y1, x0:x1]-ex, yy[y0:y1, x0:x1]-ey; k = 1/(1+g*np.clip(1-(u*u+v*v)/(R*R), 0, 1)**1.5); K[0][y0:y1, x0:x1] = cv2.remap(K[0], (ex+u*k).astype(f32), (ey+v*k).astype(f32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
# ---------- D01: koşu (kukla tiyatrosu: mazgalın, burcun, kapının ardından)
MAZGAL = [(2432, 1240), (2432, 1113), (2478, 1108), (2525, 1108), (2526, 1124), (2568, 1122), (2568, 1107), (2614, 1106), (2616, 1124), (2652, 1121), (2653, 1103), (2689, 1103), (2692, 1122), (2724, 1120), (2726, 1103), (2756, 1104), (2758, 1122), (2782, 1118), (2788, 1097), (2814, 1097), (2814, 900), (3000, 900), (3000, 1240)]
BURC = [(2920, 1900), (2920, 1560), (2960, 1557), (2985, 1545), (3015, 1532), (3060, 1522), (3066, 1538), (3108, 1528), (3112, 1505), (3150, 1497), (3200, 1490), (3240, 1483), (3247, 1500), (3250, 1506), (3320, 1498), (3318, 1470), (3350, 1461), (3420, 1455), (3465, 1457), (3464, 1497), (3520, 1500), (3600, 1500), (3600, 1900)]
KOS1, KOS2 = (d1+.34, dK+.16), (dK+.20, dK1-.03)
def kosan(t):
    """koşan minik adamın dünya yeri (ışık onu izler)"""
    if t < KOS1[1]: return 2452+kis((t-KOS1[0])/(KOS1[1]-KOS1[0]))*400, 1100
    if t < KOS2[1]: return 2995+kis((t-KOS2[0])/(KOS2[1]-KOS2[0]))*330, 1480
    return 3340, 2280
def kosu(K, kam, t):
    F = K[0]; X, Y, z = kam; px, py = kosan(t); g = ap(t, d1+.1, d1+.5)*(1-ap(t, dK1, dK2)); ex, ey = (px-X)*z*S+W/2, (py-Y)*z*S+H/2; F *= (1-g*.62*(1-np.exp(-(((xx-ex)/(330*S))**2+((yy-ey)/(230*S))**2))))[..., None]; K[1][..., 0] *= 1-.45*g      # ışık koşanı izler, altın susar
    K0 = (K[0].copy(), K[1].copy()) if d1+.2 < t < dK1 else None; a, b = KOS1
    if a < t < b: u = (t-a)/(b-a); h = abs(math.sin(u*math.pi*4.5)); lao(K, kam, t, 2452+u*400, 1176, .175, ayna=True, egil=.16+.06*math.sin(u*28), etek=-46, kalk=11*h, kol=None, agiz=.9, bakis=(-1, 0), yerg=0, golge=.2, ton=(1.25, 1.25, 1.2)); ustu(K, K0, kam, MAZGAL)
    a, b = KOS2
    if a < t < b: u = (t-a)/(b-a); cikis = 1-min(1., u/.16, (1-u)/.14); lao(K, kam, t, 2995+u*330, 1668+230*cikis**1.4, .33, ayna=True, egil=.17+.06*math.sin(u*24), etek=-50, kalk=20*abs(math.sin(u*math.pi*3.5)), kol=None, agiz=.9, yerg=0, golge=.25, ton=(1.2, 1.2, 1.15)); ustu(K, K0, kam, BURC)
DIK = dik(-math.pi/2+.03); KOL0 = .17; IKI = 2*math.pi
def rahip_boy(K, kam, t):
    """D01: kapıdan fırlayış, iki sıçrayış, iniş, mızrağı yere vuruş"""
    N = [(dK1-.02, 3372, 2462, .40), (dK2, 3318, 2640, .68), (dIn+.03, 3240, 2872, 1.)]
    if t < N[0][0]: return
    if t < N[2][0]:
        i = 0 if t < N[1][0] else 1; (ta, xa, ya, sa), (tb, xb, yb, sb) = N[i], N[i+1]; u = kis((t-ta)/(tb-ta)); sc = sa*(sb/sa)**u
        lao(K, kam, t, xa+(xb-xa)*u, ya+(yb-ya)*u, sc, egil=-.14+.05*math.sin(u*math.pi), etek=62*math.sin(u*math.pi)+20, kalk=4*u*(1-u)*(80 if i == 0 else 105)*sc, kol=.30+.25*math.sin(u*math.pi), miz=.42-.12*u, tut=720, agiz=1., nefes=0)
    else: u = t-N[2][0]; otur = math.exp(-7*u)*math.cos(2*math.pi*1.7*u); v = O.vur(t, dR, .20, .10, .10); lao(K, kam, t, egil=-.075*otur+.02*O.zarf(t, dR-.05, .1, .1, .3), etek=-62*math.exp(-5*u)*math.cos(2*math.pi*1.4*u)*.9, kol=.12+.18*math.exp(-6*u)+(KOL0-.12)*v, miz=.30+(DIK+IKI-.30)*v, tut=720+40*v, agiz=.25+.35*O.zarf(t, dIn, .1, .6, .5), nefes=2.2*(1-ap(t, d1e, P0)))
def flama_(F, t, kam):
    if t < dL-.04 or t > d2+.05: return
    X, Y, q = kam; flama(F, (3108-X)*q+960, (1962-Y)*q+540, 1.02*q, min(1., cik(kis((t-dL+.04)/.36))), t, rot=-.055, dal=.55+1.3*math.exp(-3.2*max(0, t-dL)), a=1-ap(t, d2-.22, d2-.02))
# ---------- portre katı
def dunyadan(kam): X, Y, z = kam; return (LK['orta'][0]-X)*z+960, (LK['orta'][1]-Y)*z+540, 310*z
P0 = d1e+.12; P1 = d5-.06
def por(t):
    """(x, y, boy): portrenin ekran yeri"""
    a, b = dunyadan(yol(P0, YOL)), dunyadan(yol(P1, YOL)); return kf(t, dz([(P0, a), (d2-.04, (1215, 610, 905), git), (d2e, (1190, 604, 940), io), (d3-.10, (1830, 700, 1560), git), (dBas, (1846, 690, 1600), io), (d3e+.30, (1838, 696, 1610), io), (d4-.02, (1250, 612, 1180), git), (d4e+.02, (1215, 600, 1270), io), (P1, b, git)]))
G0 = P0+.48*(d2-.04-P0); G1 = P1-.17                  # iki çizimin değiştiği anlar (hareketin en hızlı yeri)
def kam_por(t):
    """portrenin yerine karşılık gelen kamera: bütün boy figür bununla çizilince portreyle birebir örtüşür"""
    x, y, boy = por(t); z = boy/310; return LK['orta'][0]-(x-960)/z, LK['orta'][1]-(y-540)/z, z
def katman_rahip(K, kam, t):
    if P0 <= t < G0+.06: lao(K, kam_por(t), t, kol=KOL0, miz=DIK, tut=760, agiz=.25, nefes=0)
    if G1-.06 < t <= P1: lao(K, kam_por(t), t, kol=KOL0, miz=DIK, tut=760, agiz=.05, nefes=0)
    if not G0-.05 <= t <= G1+.05: return
    x, y, boy = por(t); a = ap(t, G0-.05, G0+.05)*(1-ap(t, G1-.05, G1+.05)); ag = PO.soz_agzi(t, ['D02', 'D03']); fis = PO.soz_agzi(t, 'D04'); bul = 8.*ap(t, d2e+.05, d3-.10)*(1-ap(t, d4-.30, d4-.04))
    vr = O.zarf(t, d2-.03, .07, .10, .35)+.7*O.zarf(t, dSiz-.03, .07, .06, .3)+O.zarf(t, dGit-.03, .07, .12, .35)+.8*O.zarf(t, dSan-.03, .07, .10, .4)+.8*O.zarf(t, d3-.03, .07, .08, .3)+O.zarf(t, dAd-.04, .07, .10, .4)+O.zarf(t, dHil-.04, .07, .10, .4); x -= 34*vr*(boy/900); boy *= 1+.035*vr
    bx = kf(t, dz([(P0, (-.9, .1)), (dGit-.06, (-.9, .1)), (dGit+.04, (-1., -.25)), (dSan-.02, (-1., -.2)), (dSan+.08, (-.85, .25)), (d2e, (-.85, .2)), (d3-.1, (-1., .55)), (d4-.22, (-1., .5)), (d4-.06, (0., .02)), (dHed-.05, (0., .02)), (dHed+.05, (-1., .05)), (dBil-.10, (-1., .05)), (dBil+.0, (0., .0)), (P1, (-.9, .3))]))
    kir = max(O.zarf(t, d4-.24, .05, .02, .08), O.zarf(t, dKor+.25, .05, .02, .09), O.zarf(t, d4e+.16, .05, .02, .09))-.32*min(1., vr)*(1-ap(t, d4-.3, d4))-.14*ap(t, d4-.05, d4+.05); kizgin = 1-.45*ap(t, d4-.3, d4); mz = kf(t, dz([(P0, DIK), (d2-.02, DIK), (dGit-.08, DIK), (dGit+.08, dik(-math.pi*.985)), (dSan+.1, dik(-math.pi*1.0)), (d3-.10, dik(-math.pi*1.2))]))
    iner = ap(t, d2e, d2e+.22)*(1-ap(t, G1-.34, G1-.05)); ko = KOL0-.15*O.zarf(t, dGit-.08, .14, max(.05, dSan-dGit-.02), .3)-1.5*iner; mz = mz if t < d3 else DIK-.9*iner; agz = max(.10+ag*1.12, .16+.10*vr) if t < d4-.2 else fis*.52
    rahip(K, x, y, boy, kol=ko if iner < .995 else None, miz=mz, tut=760, bakis=bx, kirp=kir, agiz=min(1., agz), kas=kizgin, bas=(.35*vr-.2+.5*ap(t, d4-.2, d4))*ap(t, G0+.05, G0+.3)*(1-ap(t, G1-.3, G1-.06)), nefes=(.5+.5*math.sin(t*2.4))*ap(t, G0+.05, G0+.3)*(1-ap(t, G1-.3, G1-.06)), bul=bul, golge=.45, gx=-14, gy=16, gb=16, a=a, ton=tuple(1-.42*min(1, bul/8)*v for v in (.9, 1., 1.)))
def mizrak_ucu(K, kam, t):
    """D03: rahibin mızrağı omzunun üstünden karna uzanır; mürekkep bu uçtan akar"""
    a, b = d2e+.16, d4-.34
    if not a < t < b+.3: return
    u = O.vur(t, a+.16, .20, .06, .10)*(1-gir(kis((t-b)/.26))); vr = O.zarf(t, d3-.03, .07, .08, .3)+O.zarf(t, dAd-.04, .06, .06, .3)+O.zarf(t, dHil-.04, .06, .06, .3); q = np.array((2243., 2752.))+EKS*(6+620*(1-u)-9*vr); koy_mizrak(K, kam, q[0], q[1], .012*math.sin(t*5.1)+.010*math.sin(t*23)*vr)
def bulan(F, b):
    if b <= .4: return F
    q = 2 if b > 2 else 1; k = cv2.GaussianBlur(cv2.resize(F, (W//q, H//q), interpolation=cv2.INTER_AREA), (0, 0), b*S/q); return cv2.resize(k, (W, H), interpolation=cv2.INTER_LINEAR)
# ---------- D02: arkadakiler (rahibe bakan beş kişi)
GRUP = [('10', 2500, 2085, 1.02), ('11', 2655, 2115, 1.0), ('09', 2395, 2190, 1.08), ('15', 2700, 2235, 1.02), ('12', 2540, 2290, 1.06)]; GSON = d2e+.52*(d3-.08-d2e)
def grup(K, kam, t):
    if not d1e-.35 < t < GSON: return
    for i, (no, hx, hy, sc) in enumerate(GRUP):
        b = parca(f'l_kisi_{no}_bas').mil; g = parca(f'l_kisi_{no}').mil; r = irkil(t, [(d2, 1.), (dSiz, .35), (dGit, .5)], no); dx, dy = hx-g[0]-(b[0]-g[0])*sc, hy-g[1]-(b[1]-g[1])*sc; ay = False; sx = 1.; gl = cik(kis((t-(d1e-.32+.075*((i*3) % 5)))/.50)); dx -= 640*(1-gl)      # sokulurlar
        for t0, yeni in ((dGit+.07+.05*i, True), (dSan+.16+.06*i, False)):
            if t >= t0: u = kis((t-t0)/.17); ay = yeni if u >= .5 else not yeni; sx = max(.3, abs(1-2*u)**.6) if u < 1 else 1.
        f = None
        if IF and no in EYUZ: v = max(ap(t, d2, d2+.1)*(1-ap(t, d2+.7, d2+1.1)), ap(t, dSan+.1, dSan+.3)); f = {**kar(IF['sus'], IF['irkil'], v), 'bx': .9, 'by': .0}
        adam(K, no, kam, t, dx=dx-46*r, dy=dy+10*r, sc=sc, egil=-.10*r, bas_rot=-.10*r, bas_ayna=ay, bas_sx=sx, ifade=f)
# ---------- D03: önde karaltılar, mürekkep akınca çekilirler
ONDE = [('13', 120, 1075, 2.7, -1), ('22', 480, 1190, 2.4, -1), ('14', 850, 1175, 2.3, 1), ('09', 1190, 1130, 2.3, -1)]
def onde(K, t):
    if not d2e < t < dAd+.4: return
    g = ap(t, d2e+.12, d3-.05)
    for i, (no, x, y, sc, f) in enumerate(ONDE): r = O.vur(t, dIc-.04+.05*i, .34, .10, .0); p = hafif(f'l_kisi_{no}_bas'); koy(K, p, x-60*r+20*math.sin(t*1.1+i*2), y+260*(1-g)+620*r, EKR, sc=sc, rot=-.22*r+.03*math.sin(t*1.6+i), ayna=(TABAN[no] != f), bul=7, ton=(.42, .40, .42))
# ---------- D07-D08: dört yandan uzanan yumruklar
KOLLAR = [  # x, y, ölçek, sopanın yönü, renk, sopa, ayna, kolun dönmesi, geldiği yön, sopa ölçeği
    (262, 392, 1.9, -.98, 1, 1, True, 0., (-620, 330), 1.55), (330, 846, 2.1, -.70, 3, 3, True, .10, (-660, 380), 1.35), (842, 968, 2.2, -1.42, 0, 4, False, 1.12, (40, 700), 1.5), (1560, 858, 2.1, -2.36, 2, 2, False, -.06, (660, 380), 1.55), (1716, 420, 1.9, 2.80, 4, 0, False, 0., (620, 300), 1.5)]
def kollar(K, t, kam):
    if not dO < t < TE: return
    d8_ = ap(t, d8-.25, d8-.05)
    if t > dTru+.12 and t < d8-.24: return
    for i, (x, y, sc, ac, renk, sopa, ay, ka, yon, ss) in enumerate(KOLLAR):
        if t > dTru+.12 and i in (1, 2, 4): continue
        t0 = dBiri-.06+(.0, .30, .16, .09, .22)[i]; u = O.vur(t, t0, .26, .10, .14); cek = O.vur(t, dBag+.05+.04*i, .42, .0, .0); u = u*(1-ap(t, dTru-.08, dTru+.12)) if t < dTru+.2 else ap(t, d8-.22-.0*i, d8+.06)*(1-cek); tit = math.sin(t*31+i*2)*ap(t, dVur, dVur+.2); sag = 1 if math.cos(ac) > 0 else -1; bek = O.zarf(t, dSir-.05, .5, max(.05, dBag-dSir-.5), .1)
        ger = O.vur(t, dVur-.02+.03*i, .34, 0., .10)*(1-ap(t, d8-.3, d8-.1)); ea = ac+sag*(-.42*(1-u)+.10*bek-.27*ger)+.013*tit
        if u < .02: continue
        sopa_kol(K, x+yon[0]*(1-u)+2.4*tit, y+yon[1]*(1-u)+2*tit, sc, ea, renk, sopa, ay, golge=.45, kol_aci=ka, sopa_sc=ss, bul=4.5*d8_, ton=tuple(1-.38*d8_ for _ in range(3)))
# ---------- D07: şehir bir an öğle ışığında, sonra gölge
def gun(K, t):
    if t < dTru-.15 or t > d8+.1: return
    F, E = K; g = O.zarf(t, dTru-.02, .22, max(.05, dAya+.10-dTru-.22), .42); u = kis((t-dTru)/max(.3, dAya+.35-dTru)); lx = -1.25+2.4*u; gc = ap(t, dAya+.12, dAya+.62)*(1-ap(t, d8-.22, d8)); los = np.exp(-(((uu-lx)*.8)**2+((vv+.30)*.7)**2)); F *= (1+g*(.26+.42*los))[..., None]*np.array((1-.08*g, 1., 1+.04*g), f32); K[1][..., 0] *= 1-.60*g
    isikla(K, 0., lx, -.6, guc=.42*g, altin=1., cam=2.4); golge = ap(t, dAya+.10, dAya+.60) if t < d8-.2 else 1-ap(t, d8-.22, d8)
    if golge > 0: F *= (1-.84*golge*np.clip(sg(uu, 1.9-3.4*ap(t, dAya+.05, dAya+.70), 2.7-3.4*ap(t, dAya+.05, dAya+.70)), 0, 1))[..., None] if t < d8-.3 else 1-.84*golge
# ---------- D05: atış
def durus(t):
    """atışın her anında rahibin duruşu (lao anahtarları): kol şapkasının yanında gerilir, gövde geriye yatar, bir an durur; sonra bütün beden öne savrulur"""
    ger = O.vur(t, dKal-.08, .46, .22, .05); at_ = O.vur(t, tF-.04, .11, 0., .10); tit = .010*math.sin(t*37)*ap(t, dAt, dAt+.2)*(1-kis((t-tF+.05)/.05)); hz = O.zarf(t, tF-.12, .07, .0, .05); dus = ap(t, dBag+.25, dBag+1.1)
    return dict(x=3240+150*ap(t, d5+.02, dKal+.30)+18*hz-70*at_, y=2872, egil=.21*ger+.05*hz-.42*at_+tit+.03*dus, etek=-26*ger+95*at_*math.exp(-3*max(0, t-tF)), kol=KOL0+(.62-KOL0)*ger+.12*hz-1.55*at_+tit*3-.55*dus, miz=None if t >= tF else DIK+(.085-IKI-DIK)*io(kis((t-d5-.05)/max(.2, dKal+.10-d5))), tut=760-300*ger-40*hz, bas_rot=-.17*ger+.17*at_, bakis=(-1, .45), agiz=.75*at_*(1-ap(t, tF+.5, tF+1.1))+.05+.55*ap(t, d8-.3, d8)*(1-dus), nefes=1.6*(1-ger)*ap(t, P1+.1, P1+.4))
def atis(K, kam, t): lao(K, kam, t, golge=.35, **durus(t))
@functools.lru_cache(1)
def birakis(): return np.array(lao(None, None, tF-.001, **durus(tF-.001))['uc'])
def ucan(K, kam, t): u = kis((t-tF)/(tS-tF)); p0 = birakis(); p = p0+(UC-p0)*u**1.12; koy_mizrak(K, kam, p[0], p[1]-22*math.sin(u*math.pi), .085*(1-u)+.02*math.sin(u*9))
def kare(t, don=None):
    kam = kam_(t); K = levha('levha_z').ciz(kam); inis = t > dIn-.4; orta = P0 < t < P1
    if t < dK1: kosu(K, kam, t)
    if t > dK1-.05 and kam[0]+960/kam[2] > 3270 and kam[1]-540/kam[2] < 2450: kapi_ac(K, kam, ap(t, dK1-.05, dK1+.05))      # kapı ardına kadar açık kalır
    g8 = ap(t, d8-.3, d8-.05)*(1-ap(t, TE-.25, TE-.1)); K[0][:] *= 1-.42*g8; K[1][..., 0] *= 1-.55*g8      # D08: zemin geri çekilir, yüzler ve at kalır
    if inis or kam[1] > 1700: halk(K, kam, t, UST)
    if kam[0]-960/kam[2] < 1200: O.kisi(K, 'l_priamos_govde', kam, t, golge=.35)
    # at
    sas = ap(t, tGOZ-.10, tGOZ+.08)*(1-.35*ap(t, d7-.6, d7)); bk = kf(t, dz([(TB, SAG), (d4+.5, (.4, .3)), (dHed+.02, (.4, .3)), (dHed+.22, (1., .1)), (d5, (1., .1)), (tS-.02, (.6, .2)), (tS+.1, (1., .5)), (d6, (1., .7)), (tGOZ+.42, (1., .8)), (tGOZ+.60, BIZ), (dBag, BIZ), (dBag+.08, SOL)])); at_(K, kam, t, bakis=bk, bas=-.05*sas if t > d6 else 0., sasir=sas, kirp=O.zarf(t, tGOZ+.40, .05, .03, .09))
    if d2e < t < d4: ront(K, kam, kis((t-(d3-.03))/max(.3, dAd-.10-(d3-.03)))**.9, goz=ap(t, dAd-.01, dAd+.05), don=6.4*gir(kis((t-dBas+.04)/max(.2, dHil-dBas)))**.8, buz=.86*io(kis((t-dBas-.02)/max(.2, dHil-dBas-.04))), sol=ap(t, dHil-.05, dHil+.03))
    if dHil-.09 < t < d4:
        X, Y, z = kam; b_ = O.vur(t, dHil-.07, .15, 0., .16); sk = max(0., min(1., .26*O.vur(t, dHil+.10, .14, 0, .1)+.74*O.vur(t, d3e-.06, .16, 0., .06))); dugum(K[0], (1868-X)*z+960, (2885-Y)*z+540, 205*z*(.30+.70*b_), sk, 58*z*(.5+.5*b_), a=ap(t, dHil-.08, dHil-.04), don=2.6*(1-cik(kis((t-dHil+.09)/.30))), t=t, kop=kis((t-d3e-.18)/.20))
    if tGOZ-.05 < t < d7: buyuyen_goz(K, kam, t)
    mizrak_ucu(K, kam, t)
    if t > tS: saplanmis(K, kam, t-tS, titre(t-tS))
    if tS < t < tS+.8: O.halka(K, kam, 2160, 2846, t, tS-.02, hiz=1300, en=70, bukme=8, altin=.8, omur=.75, sik=2)
    if t > d6: inilti(K, kam, 2160, 2846, t-d6+.03); inilti(K, kam, 2160, 2846, t-dIn6-.18, hiz=1250, guc=.6)
    if dK1-.05 <= t < P0: rahip_boy(K, kam, t)
    if t > P1: atis(K, kam, t)
    grup(K, kam, t)
    if inis: halk(K, kam, t, ALT, dx_=260*ap(t, d2e+.1, d3-.1)*(1-ap(t, d4-.2, d4)))
    F, E = K
    if t < d2: [O.toz(F, kam, x, y, t, t0, en=en, yuk=yu, n=n, guc=g, renk=(.62, .74, .80), tohum=i) for i, (x, y, t0, en, yu, n, g) in enumerate(((3240, 2890, dIn+.03, 640, 62, 30, .34), (3318, 2650, dK2, 330, 38, 16, .30), (3372, 2452, dK1, 240, 44, 14, .32)))]
    gun(K, t); lx = kf(t, dz([(TB, -.3), (d1+.4, .4), (dIn, -.4), (d2, -.5), (d3, .3), (d4, -.6), (d5, -.2), (tS, .5), (d7, -.5), (dO, .4), (d8, -.3)])); isikla(K, t, lx, -.5, guc=.95, altin=1.0-.45*O.zarf(t, d1, .3, max(.1, dK1-d1-.3), .4)-.5*O.zarf(t, dIn6, .3, max(.1, d7-dIn6-.6), .3)-.75*O.zarf(t, dTru-.05, .2, max(.1, dAya+.1-dTru), .4), cam=.6); F = K[0]
    if d4-.3 < t < P1+.1: F *= 1-.30*ap(t, d4-.25, d4)*(1-ap(t, d4e, P1))
    K[0][:] = bulan(F, 2.2*ap(t, P0, d2)*(1-ap(t, d2e, d2e+.25))+6.5*ap(t, d4-.28, d4-.04)*(1-ap(t, d4e, P1))); F = yolbul(K[0], lambda q: yol(q, YOL), t, 30, .5); K = (F, K[1]); onde(K, t); kollar(K, t, kam); katman_rahip(K, kam, t); flama_(K[0], t, kam)
    if tF <= t < tS+.02: ucan(K, kam, t)
    if t > tS: kirik(K[0], kam, t-tS)
    return bitir(parla(K[0], .90, 14, .20), int(t*30), ken=.85-.30*O.zarf(t, d3-.3, .3, max(.1, d3e-d3+.3), .3))
