"""D: RAHİP. Tek uyanık adam; hız. Bütün sahne tek dünyada geçer (levha_z + at + kesikler), kamera orada sıçrar; rahibin portresi kameraya yakın ayrı bir kattır.
Vuruşlar (kim ne istiyor):
  D01  kapaktan kaleye savrulma: mazgalların arkasında kukla gibi koşan minik adam -> burçta daha iri -> alttaki kapıyı açıp fırlar, iki sıçrayışta önümüze iner; adı arkasından flama gibi açılır
  D02  yüzü kareyi doldurur, bağırır; arkadakiler geri kaçar; "Gittiler mi" deyince hepsi denize bakar, "sandınız" deyince utanıp ona döner
  D03  omzunun üstünden atın karnı: mızrağının ucundan SİYAH mürekkep akar, içerideki dokuz adam çizilir; "adam"da hepsi gözünü AÇAR ve ona bakar. "başka bir hile"de çizgiler girdap olur, düğümlenir, çekilince çözülüp kaçar (imza an)
  D04  bize döner, fısıldar; "hediye"de arkadaki atın gözü ona kayar
  D05  kol geriye gerilir, herkes nefesini tutar; mızrak kareyi boydan boya geçer (kamera onunla), beyaza saplanır, sapı titrer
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
def dz(L, ara=.03):
    """anlar kayarsa sıra bozulmasın: her an bir öncekinden en az 'ara' sonra"""
    o = [L[0]]
    for q in L[1:]: o.append((max(q[0], o[-1][0]+ara), *q[1:]))
    return o
ap = lambda t, a, b: float(sg(t, a, b))
# ---------- kamera: tek dünya
YOL = dz([(TB, (1990, 3010, 4.0)), (d1-.02, (1992, 3006, 4.06), io), (d1+.42, (2590, 1150, 2.3), git), (dK+.10, (2740, 1170, 2.2), io), (dK+.36, (3110, 1500, 2.0), git), (dK1-.12, (3230, 1530, 1.98), io), (dK1+.08, (3275, 2240, 2.12), git), (dK2, (3150, 2380, 1.70), io), (dIn+.06, (2912, 2448, 1.205), git), (dR-.04, (2925, 2430, 1.24), io), (dL+.02, (3075, 2165, 1.72), git), (d1e+.12, (3066, 2160, 1.80), io),
          (d2-.04, (2790, 2215, 2.0), git), (d2e, (2760, 2210, 2.12), io), (d3-.08, (2010, 2893, 1.40), git), (dBas, (1995, 2890, 1.47), io), (d3e+.30, (1985, 2890, 1.52), io), (d4-.02, (1975, 2415, 2.05), git), (d4e, (1950, 2400, 2.25), io), (d5-.06, (2925, 2215, 1.80), git), (dKal, (2920, 2380, 1.26), io), (dAt+.34, (2650, 2560, .925), io), (tF, (2640, 2562, .935), io), (tS+.03, (2196, 2800, 2.15), gir), (d6-.03, (2175, 2826, 2.34), io),
          (dIn6+.02, (1960, 2700, 1.55), git), (dIn6+.34, (1752, 2378, 4.1), git), (d7-.14, (1746, 2370, 4.55), io), (d7+.22, (1068, 2850, 2.35), git), (dDuy-.06, (1080, 2846, 2.45), io), (dDuy+.24, (2760, 3066, 2.05), git), (dO-.10, (2790, 3062, 2.15), io), (dBiri-.02, (2060, 2830, 1.32), git), (dVur+.34, (2056, 2790, 1.42), io), (dTru-.10, (2060, 2780, 1.45), io), (dTru+.20, (2720, 1270, .98), git), (d7e+.20, (2790, 1240, 1.04), io),
          (d8-.05, (2209, 2560, .645), git), (dBag+.16, (2206, 2548, .66), io), (TE-.27, (2150, 2500, .72), io), (TE, (1000, 2330, 2.6), lambda u: u**2.2)])
def kam_(t):
    x, y, z = yol(t, YOL); a, b = el(t, 2.4, 11); s = O.sars(t, [(dIn+.02, 15.), (dR+.02, 5.), (tS, 20.), (dIn6+.02, 6.)]); return x+(a+s[0])/z, y+(b+s[1])/z, z
# ---------- kalabalık: kim nereye bakar
TABAN = {'01': -1, '02': -1, '03': -1, '04': 1, '05': -1, '06': 1, '07': -1, '08': -1, '09': 1, '10': 1, '11': 1, '12': 1, '13': 1, '14': 1, '15': 1, '16': 1, '17': -1, '18': 1, '19': 1, '20': -1, '21': -1, '22': -1, '23': -1}
BASX = {'01': 1680, '02': 1810, '03': 1940, '04': 2130, '05': 2240, '06': 2370, '07': 2470, '08': 2640, '09': 890, '10': 990, '11': 1186, '12': 1030, '13': 1216, '14': 1300, '15': 2300, '16': 2437, '17': 2500, '18': 2745, '19': 2900, '20': 3040, '21': 3230, '22': 3380, '23': 3520}
UST, ALT = ('02', '08', '06', '07', '05', '04', '03', '01'), ('11', '10', '14', '09', '13', '12', '16', '17', '22', '19', '15', '23', '21', '20', '18')
ATX, RAX = 1850., 3160.
BAKIS = dz([(TB-9, ATX, 0.), (dIn-.05, RAX, .22), (d3-.3, ATX, .2), (d4, RAX, .3), (tS, ATX, .07), (dBag, -9e3, 0.)])
def yon_(no, t):
    """(aynalı mı, daralma): baş hedefe döner; hepsinin gecikmesi ayrı, yalnız bağırışta sıfır"""
    b = TABAN[no]; r = O.hash_('d'+no) % 1; f0 = None
    for i, (t0, hx, jit) in enumerate(BAKIS):
        f = 1 if hx > BASX[no] else -1; tt = t0+jit*r
        if f0 is not None and t >= tt and f != f0:
            u = kis((t-tt)/(.13 if jit == 0 else .20)); son = (f if u >= .5 else f0) != b, max(.30, abs(1-2*u)**.6) if u < 1 else 1.
            f0 = f; c = son
        elif f0 is None or t >= tt: f0 = f if f0 is None else f0; c = (f0 != b, 1.) if f0 is not None and (i == 0 or t >= tt) else c
    return c
def irkil(t, L, no, g=1.):
    """L: [(an, güç)] -> geri kaçma 0..1 (hızlı gider, ağır döner)"""
    r = O.hash_('i'+no) % 1; return g*sum(k*O.vur(t, a+.10*r, .16, 0., .18)*(1-ap(t, a+.5+.3*r, a+1.3+.4*r)) for a, k in L)
def halk(K, kam, t, kim, **ortak):
    for no in kim:
        ay, sx = yon_(no, t); i = irkil(t, [(tS, .6), (dIn6, .35)], no); s = 1 if BASX[no] > 2050 else -1; kw = dict(ortak)
        if no in ('02', '06', '16', '19'): kw['ayna'] = ay
        else: kw['bas_ayna'], kw['bas_sx'] = ay, sx
        adam(K, no, kam, t, egil=s*.05*i, dx=s*10*i, bas_rot=(.05 if no in ('12', '14', '10') else 0)*(1 if not ay else -1), **kw)
KAP = lambda t: .03+.05*sum(max(0., O.yay(t-a, 7., 7.)) for a in (tS, dIn6))
def at_(K, kam, t, bakis=SAG, kirp=0., bas=0., sasir=0.): at(K, kam, bakis=bakis, kirp=kirp, bas=bas, ac=KAP(t), sasir=sasir, golge=.35, t=t)
# ---------- mızrak saplıyken
def sapli(K, kam, t):
    u = t-tS; r = .030*math.exp(-1.55*u)*math.sin(2*math.pi*8.2*u)+.010*math.exp(-5*u)*math.sin(2*math.pi*21*u) if u > 0 else 0.; koy_mizrak(K, kam, 2134, 2874, r)
def koy_mizrak(K, kam, ux, uy, rot, sc=1., **kw):
    c, s = math.cos(rot)*sc, math.sin(rot)*sc; p = parca('l_mizrak'); d = np.array(p.mil)-UC; koy(K, p, ux+d[0]*c-d[1]*s, uy+d[0]*s+d[1]*c, kam, sc=sc, rot=rot, golge=.4, **kw)
# ---------- D01: koşu
def kosu(K, kam, t):
    K0 = (K[0].copy(), K[1].copy()) if d1+.2 < t < dK2 else None
    a, b = d1+.34, dK+.16
    if a < t < b:      # mazgalın arkasında minik adam
        u = (t-a)/(b-a); x = 2452+u*400; h = abs(math.sin(u*math.pi*4.5)); lao(K, kam, t, x, 1176, .165, ayna=True, egil=.16+.05*math.sin(u*28), etek=-42, kalk=11*h, kol=None, agiz=.9, bakis=(-1, 0), yerg=0, golge=.2); ustu(K, K0, kam, [(2432, 1240), (2432, 1113), (2478, 1108), (2525, 1108), (2526, 1124), (2568, 1122), (2568, 1107), (2614, 1106), (2616, 1124), (2652, 1121), (2653, 1103), (2689, 1103), (2692, 1122), (2724, 1120), (2726, 1103), (2756, 1104), (2758, 1122), (2782, 1118), (2788, 1097), (2814, 1097), (2814, 900), (3000, 900), (3000, 1240)])
    a, b = dK+.20, dK1-.03
    if a < t < b:      # burçta: çıkar, koşar, atlar
        u = (t-a)/(b-a); x = 2995+u*330; cikis = 1-min(1., u/.16, (1-u)/.14); lao(K, kam, t, x, 1668+230*cikis**1.4, .31, ayna=True, egil=.17+.05*math.sin(u*24), etek=-46, kalk=20*abs(math.sin(u*math.pi*3.5)), kol=None, agiz=.9, yerg=0, golge=.25); ustu(K, K0, kam, [(2920, 1900), (2920, 1560), (2960, 1557), (2985, 1545), (3015, 1532), (3060, 1522), (3066, 1538), (3108, 1528), (3112, 1505), (3150, 1497), (3200, 1490), (3240, 1483), (3247, 1500), (3250, 1506), (3320, 1498), (3318, 1470), (3350, 1461), (3420, 1455), (3465, 1457), (3464, 1497), (3520, 1500), (3600, 1500), (3600, 1900)])
def rahip_boy(K, kam, t):
    """D01 inişinden D02 portresine, D05'te portreden atışa kadar bütün boy rahip"""
    if t < dK1-.04: return None
    DIK = dik(-math.pi/2+.03)
    if t < d2+.2:
        kapi_ac(K, kam, ap(t, dK1-.05, dK1+.05)-.0*t)
        N = [(dK1-.02, 3372, 2462, .40), (dK2+.0, 3318, 2640, .68), (dIn+.03, 3240, 2872, 1.)]
        if t < N[2][0]:
            i = 0 if t < N[1][0] else 1; (ta, xa, ya, sa), (tb, xb, yb, sb) = N[i], N[i+1]; u = kis((t-ta)/(tb-ta)); x, y, sc = xa+(xb-xa)*u, ya+(yb-ya)*u, sa*(sb/sa)**u; h = 4*u*(1-u)*(90 if i == 0 else 150)*sc
            m = (tb-t)/(tb-ta); r = lao(K, kam, t, x, y, sc, egil=-.14+.05*math.sin(u*math.pi), etek=62*math.sin(u*math.pi)+20, kalk=h, kol=.30+.25*math.sin(u*math.pi), miz=.42-.12*u, tut=720, agiz=1., nefes=0)
        else:
            u = t-N[2][0]; otur = math.exp(-7*u)*math.cos(2*math.pi*1.7*u); v = O.vur(t, dR, .20, .10, .10); mz = .30+(DIK-.30)*v; lao(K, kam, t, egil=-.075*otur+.02*O.zarf(t, dR-.05, .1, .1, .3), etek=-62*math.exp(-5*u)*math.cos(2*math.pi*1.4*u)*.9, kol=.12+.18*math.exp(-6*u)-.14*O.zarf(t, dR-.16, .10, .02, .12)*0+.05*v, miz=mz, tut=720+40*v, agiz=.25+.35*O.zarf(t, dIn, .1, .6, .5), nefes=2.2)
    return None
def flama_(F, t, kam):
    u = O.vur(t, dL-.04, .34, 0., .0)
    if t < dL-.04 or t > d2+.05: return
    X, Y, z = kam; q = z; x, y = (3108-X)*q+960, (1962-Y)*q+540; a = 1-ap(t, d2-.22, d2-.02); flama(F, x, y, 1.02*q, min(1., cik(kis((t-dL+.04)/.36))), t, rot=-.055, dal=.55+1.3*math.exp(-3.2*max(0, t-dL)), a=a)
# ---------- portre katı
def dunyadan(kam): X, Y, z = kam; return (LK['orta'][0]-X)*z+960, (LK['orta'][1]-Y)*z+540, 310*z
P0 = d1e+.12; P1 = d5-.06
def por(t):
    """(x, y, boy) portrenin ekran yeri"""
    a, b = dunyadan(yol(P0, YOL)), dunyadan(yol(P1, YOL)); L = dz([(P0, a), (d2-.04, (1215, 610, 905), git), (d2e, (1190, 604, 940), io), (d3-.06, (1640, 640, 1330), git), (d3e+.30, (1655, 632, 1360), io), (d4-.02, (1165, 612, 1150), git), (d4e+.02, (1140, 604, 1230), io), (P1, b, git)]); return kf(t, L)
def katman_rahip(K, kam, t):
    if not P0-.08 <= t <= P1+.06: return
    x, y, boy = por(t); x0, y0, z0 = kam_(t); xs, ys, zs = yol(t, YOL); x += (xs-x0)*z0*1.1; y += (ys-y0)*z0*1.1; a = ap(t, P0-.08, P0)*(1-ap(t, P1-.02, P1+.06)); ag = PO.soz_agzi(t, ['D02', 'D03']); fis = PO.soz_agzi(t, 'D04'); bul = 5.5*ap(t, d2e+.05, d3-.08)*(1-ap(t, d4-.30, d4-.04))
    vr = O.zarf(t, d2-.03, .07, .10, .35)+.7*O.zarf(t, dSiz-.03, .07, .06, .3)+O.zarf(t, dGit-.03, .07, .12, .35)+.8*O.zarf(t, dSan-.03, .07, .10, .4); x -= 34*vr*(boy/900); boy *= 1+.035*vr; bx = kf(t, dz([(P0, (-.9, .1)), (dGit-.06, (-.9, .1)), (dGit+.04, (-1., -.25)), (dSan-.02, (-1., -.2)), (dSan+.08, (-.85, .25)), (d2e, (-.85, .2)), (d3-.1, (-1., .55)), (d4-.22, (-1., .5)), (d4-.06, (0., .02)), (dHed-.05, (0., .02)), (dHed+.05, (-1., .05)), (dBil-.10, (-1., .05)), (dBil+.0, (0., .0)), (P1, (-.9, .3))]))
    kir = max(O.zarf(t, d4-.24, .05, .02, .08), O.zarf(t, dKor+.25, .05, .02, .09), O.zarf(t, d4e+.16, .05, .02, .09)); kizgin = 1-.45*ap(t, d4-.3, d4); DIK = dik(-math.pi/2+.03); mz = kf(t, dz([(P0, DIK), (d2-.02, DIK), (dGit-.08, DIK), (dGit+.08, dik(math.pi*1.02)), (dSan+.1, dik(math.pi*1.02)), (d3-.10, dik(math.pi*.82)), (d3e+.3, dik(math.pi*.82)), (d4-.05, DIK), (P1, DIK)]))
    ko = kf(t, dz([(P0, .17), (dGit-.08, .17), (dGit+.08, .02), (d2e, .05), (d3-.1, .10), (d4, .17), (P1, .17)])); agz = max(.10+ag*1.0, .16+.10*vr) if t < d4-.2 else fis*.52
    rahip(K, x, y, boy, kol=ko, miz=mz, tut=760, bakis=bx, kirp=kir, agiz=min(1., agz), kas=kizgin, bas=.35*vr-.2+.5*ap(t, d4-.2, d4), nefes=.5+.5*math.sin(t*2.4), bul=bul, golge=.45, gx=-14, gy=16, gb=16, a=a, ton=(.80, .80, .82) if bul > 3 else None)
def bulan(F, b):
    if b <= .4: return F
    q = 2 if b > 2 else 1; k = cv2.GaussianBlur(cv2.resize(F, (W//q, H//q), interpolation=cv2.INTER_AREA), (0, 0), b*S/q); return cv2.resize(k, (W, H), interpolation=cv2.INTER_LINEAR)
# ---------- D02: arkadakiler (rahibe bakan beş kişi)
GRUP = [('10', 2500, 2085, 1.02), ('11', 2655, 2115, 1.0), ('09', 2395, 2190, 1.08), ('15', 2700, 2235, 1.02), ('12', 2540, 2290, 1.06)]
def grup(K, kam, t):
    if not P0 < t < d3: return
    for i, (no, hx, hy, sc) in enumerate(GRUP):
        b = parca(f'l_kisi_{no}_bas').mil; g = parca(f'l_kisi_{no}').mil; r = irkil(t, [(d2, 1.), (dSiz, .35), (dGit, .5)], no); dx, dy = hx-g[0]-(b[0]-g[0])*sc, hy-g[1]-(b[1]-g[1])*sc; ta, tb = dGit+.07+.05*i, dSan+.16+.06*i; ay = False; sx = 1.
        for t0, yeni in ((ta, True), (tb, False)):
            if t >= t0: u = kis((t-t0)/.17); ay = yeni if u >= .5 else not yeni; sx = max(.3, abs(1-2*u)**.6) if u < 1 else 1.
        adam(K, no, kam, t, dx=dx-46*r, dy=dy+10*r, sc=sc, egil=-.10*r, bas_rot=-.10*r, bas_ayna=ay, bas_sx=sx)
# ---------- D03: önde ürken karaltılar
ONDE = [('13', 150, 985, 3.0, -1), ('22', 560, 1090, 2.7, -1), ('14', 905, 1075, 2.6, 1), ('09', -40, 760, 3.0, 1)]
def onde(K, t):
    if not d2e < t < d4: return
    g = ap(t, d2e+.15, d3-.05)*(1-ap(t, d3e+.1, d4-.15))
    for i, (no, x, y, sc, f) in enumerate(ONDE):
        r = irkil(t, [(dAd, 1.)], no, 1.); p = hafif(f'l_kisi_{no}_bas'); koy(K, p, x-70*r+26*math.sin(t*1.1+i*2), y+260*(1-g)+70*r, EKR, sc=sc, rot=-.16*r+.03*math.sin(t*1.6+i), ayna=(TABAN[no] != f), bul=7, ton=(.42, .40, .42))
# ---------- D07: alttan kalkan sopalar
KOLLAR = [(235, 640, 1.75, -1.18, 1, 1, False), (640, 720, 1.55, -1.42, 0, 3, True), (1010, 760, 1.5, -1.62, 3, 4, False), (1390, 700, 1.6, -1.80, 2, 2, True), (1735, 640, 1.8, -2.02, 4, 0, True)]
def kollar(K, t, kam):
    if not dO < t < dTru+.3: return
    for i, (x, y, sc, ac, renk, sopa, ay) in enumerate(KOLLAR):
        t0 = dBiri-.06+(.0, .16, .30, .09, .22)[i]; u = O.vur(t, t0, .30, 0., .16); dur = 1-ap(t, dVur+.05+.05*i, dVur+.30+.05*i); tit = 6*math.sin(t*31+i*2)*ap(t, dVur, dVur+.2); sopa_kol(K, x+tit*.4, y+640*(1-u)-46*(1-dur)*0+tit*.5, sc, ac+(.20 if ac > -1.57 else -.20)*(1-u)+.012*tit, renk, sopa, ay, golge=.45)
# ---------- D07: şehir bir gün ışığında
def gun(K, t, kam):
    g = O.zarf(t, dTru-.02, .22, max(.05, dAya+.10-dTru-.22), .42)
    if t < dTru-.15 or t > d8+.1: return
    F, E = K; lx = -1.3+2.6*kis((t-dTru)/max(.3, dAya+.3-dTru)); gc = ap(t, dAya+.12, dAya+.62)*(1-ap(t, d8-.22, d8)); los = np.exp(-(((uu-lx)*.75)**2+((vv+.35)*.7)**2)); F *= (1+g*(.35+1.15*los))[..., None]*np.array((1-.10*g, 1., 1+.06*g), f32); isikla(K, 0., lx, -.6, guc=2.6*g, altin=1.25, cam=.9); F *= 1-.80*gc
def kare(t, don=None):
    kam = kam_(t); K = levha('levha_z').ciz(kam)
    if t < dK1: kosu(K, kam, t)
    inis = t > dIn-.4
    if inis or kam[1] > 1700: halk(K, kam, t, UST)
    por_ici = d2-.05 < t < P1
    if t >= dK1-.05 and (t < P0+.02 or P1-.06 < t): pass
    # D08'e kadar kral yerinde
    if kam[0]-960/kam[2] < 1200: O.kisi(K, 'l_priamos_govde', kam, t, golge=.35)
    ro = 0.
    sas = ap(t, dIn6-.02, dIn6+.16)*(1-.35*ap(t, d7-.6, d7)); bk = kf(t, dz([(TB, SAG), (d4+.5, (.4, .3)), (dHed+.02, (.4, .3)), (dHed+.22, (1., .1)), (d5, (1., .1)), (tS-.02, (.6, .2)), (tS+.1, (1., .5)), (d6, (1., .7)), (d6e+.15, (1., .8)), (d6e+.40, BIZ), (dBag, BIZ), (dBag+.08, SOL)])); at_(K, kam, t, bakis=bk, bas=-.05*sas if t > d6 else 0., sasir=sas, kirp=O.zarf(t, d6e+.10, .05, .03, .09))
    if d2e < t < d4: ront(K, kam, kis((t-(d3-.03))/max(.3, dAd-.10-(d3-.03)))**.9, goz=ap(t, dAd-.01, dAd+.05), don=6.4*gir(kis((t-dBas+.04)/max(.2, dHil-dBas)))**.8, buz=.78*io(kis((t-dBas-.02)/max(.2, dHil-dBas-.04))), sol=ap(t, dHil-.07, dHil+.05))
    if dHil-.09 < t < d4:
        X, Y, z = kam; sk = max(.0, min(1., .30*O.vur(t, dHil+.02, .16, 0, .1)+.70*O.vur(t, d3e-.10, .16, 0., .06))); dugum(K[0], (1868-X)*z+960, (2885-Y)*z+540, 205*z, sk, 58*z, a=ap(t, dHil-.09, dHil+.02), don=2.6*(1-cik(kis((t-dHil+.09)/.34))), t=t, kop=kis((t-d3e-.16)/.20))
    if t > tS: sapli(K, kam, t)
    if t > d6: O.halka(K, kam, 2134, 2874, t, d6+.02, hiz=900, en=85, bukme=9, altin=2.4, omur=2.0, sik=3); O.halka(K, kam, 2134, 2874, t, dIn6, hiz=1100, en=95, bukme=11, altin=2.6, omur=2.2, sik=3)
    if t >= dK1-.05 and t < P0+.02: rahip_boy(K, kam, t)
    if P1-.06 < t: atis(K, kam, t)
    grup(K, kam, t)
    if inis: halk(K, kam, t, ALT)
    F, E = K
    if t < d2: O.toz(F, kam, 3240, 2878, t, dIn+.03, en=520, yuk=150, n=20, guc=.42, renk=(.62, .74, .80)); O.toz(F, kam, 3318, 2645, t, dK2, en=260, yuk=80, n=10, guc=.35, renk=(.62, .74, .80), tohum=3); O.toz(F, kam, 3372, 2440, t, dK1, en=200, yuk=120, n=12, guc=.45, renk=(.62, .74, .80), tohum=5)
    gun(K, t, kam); lx = kf(t, dz([(TB, -.3), (d1+.4, .4), (dIn, -.4), (d2, -.5), (d3, .3), (d4, -.6), (d5, -.2), (tS, .5), (d7, -.5), (dO, .4), (d8, -.3)])); isikla(K, t, lx, -.5, guc=.95, altin=1.05, cam=.6)
    F = K[0]; arka = 2.2*ap(t, P0, d2)*(1-ap(t, d2e, d2e+.25))+7.*ap(t, d4-.28, d4-.04)*(1-ap(t, d4e, P1)); K[0][:] = F = bulan(F, arka)
    F = yolbul(F, lambda q: yol(q, YOL), t, 30, .5); K = (F, K[1]); onde(K, t); kollar(K, t, kam); katman_rahip(K, kam, t); flama_(K[0], t, kam); F = K[0]
    if tF <= t < tS+.02: ucan(K, kam, t); F = K[0]
    F = parla(F, .86, 14, .32)
    return bitir(F, int(t*30), ken=1.)
# ---------- D05: atış
XG = 3400.
def atis(K, kam, t):
    ger = O.vur(t, dKal-.10, .42, .16, .06); at = O.vur(t, tF-.05, .13, 0., .10); x = 3240+(XG-3240)*ap(t, d5+.05, dKal+.25); tit = .012*math.sin(t*37)*ap(t, dAt, dAt+.2)*(1-kis((t-tF+.05)/.05)); DIK = dik(-math.pi/2+.03)
    if t < tF: mz = DIK+(.085+2*math.pi-DIK if False else .085-DIK)*io(kis((t-d5)/max(.2, dKal+.12-d5)))
    else: mz = None
    lao(K, kam, t, x, 2872, egil=.15*ger-.34*at+tit, etek=-20*ger+75*at*math.exp(-3*max(0, t-tF)), kol=.17+1.02*ger-1.75*at+tit*2, miz=mz, tut=760-240*ger, bas_rot=-.10*ger+.12*at, bakis=(-1, .45), agiz=.0+.75*at*(1-ap(t, tF+.5, tF+1.1)), nefes=1.6*(1-ger), golge=.35)
def ucan(K, kam, t):
    u = kis((t-tF)/(tS-tF)); p0 = np.array((2836., 2392.)); p1 = UC; p = p0+(p1-p0)*u**1.1; p[1] -= 26*math.sin(u*math.pi); koy_mizrak(K, kam, p[0], p[1], .085*(1-u)+.02*math.sin(u*9))
