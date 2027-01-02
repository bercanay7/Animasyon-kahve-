"""Filmin sesleri (on altıncı metin, gerçek sesin saati): açılış ve 1526 sofrası.

Herkesin bir sesi var: ney Mustafa'nın soluğu (öldükten sonra, 1526'daki çocuk yeniden içeri girene kadar hiç duyulmaz) · pes yaylı babası · ağzı kapalı mırıltı annesi
ince yaylı İbrahim Paşa (adı her geçtiğinde yarıda kesilir) · kanun çocukluk ve masal · ud gece ve ulak · tanbur anlatan · kumru annesinin evi.
Her yerin bir perdesi var (kok): re babasının sofrası. Mustafa uzaklaştıkça karar dörtlü dörtlü uzaklaşır: Manisa ve Ereğli sol, Amasya do, Bursa fa. Babası ona yazınca, elini uzatınca müzik bir an re'ye döner.
SOFRA dokusu (sofra_, kanunda akan sekizlikler): çocuk mutluyken akar, yemediğinde durur; sonra başka çocuklara çalar, sonra Mustafa'nın kendi oğluna, bir düşte; en sonda yine ona.
KASIK sofranın ezgisi. CEVAP babasının sevgisi: altında basamak basamak inen bir bas yürür (CEV), her seferinde bir yerde kesilir; son basamak yalnız J06'da, 'gitti'de basılır.
GEL hep aynı iki nota; altındaki uygu her seferinde değişir: açık, boş, karanlık. GITTI Mustafa'nın gidişi, çağrıyı içinde taşır. YAPMAZ ikisinin de başkasına söylediği söz.
Gece ikisi KASIK'ı bölüşür: biri bir notasını çalar, öbürü ötekini; birbirlerini duymazlar. Babası solda, Mustafa sağda."""
import sys, os; from saz import *; import saz as _s
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film')); from saat import *
Q = .62; PS = s0('A01')-1.1; U3 = (702, 498, 386); SOL, DO_, FA = 5, -2, 3
GEL = [(702, .8), (996, 2.6)]; GITTI = [(498, 1.2), (702, 1.2), (996, 3.2)]; KUL = [(702, 1), (792, 1), (996, 2), (792, .5), (702, 2.5)]; YAPMAZ = [(702, 1), (792, 1), (702, 1), (498, 3)]; IBR = [(150, 1), (294, 1), (150, 1), (0, 1.5), (150, .5), (0, 2)]
KAS = [((-2400, -498, 0, 386), 3), ((-1902, -702, 0, 498), 1), ((-2014, -498, 0, 386), 3), ((-1698, -498, 0, 204), 1), ((-1494, -814, 0, 386), 3), ((-1698, -498, 0, 204), 1), ((-2400, -498, 0, 386), 4)]          # KASIK'ın altındaki uygular
# nesne seslerinin genel düzeyi: küçük hoparlörde de duyulsun, ama hiçbiri sözün önüne geçmesin (ölçüm: sözün 18–28 dB altı; kapı, ok, kaşık 15–18 dB altı)
import calgi; calgi.GN = 1.7
def kagit_s(t, s=.7, g=.01, p=0.): _s.kagit_s(t, s, g*.8, p)
def kumas(t, s=.8, g=.01, p=0.): _s.kumas(t, s, g*1.15, p)
def perde_(t, s=1.2, g=.02, p=0., otur=1.): _s.perde_(t, s, g*1.4, p, otur)
def altin_s(t, g=.03, p=0.): _s.altin_s(t, g*.8, p)
def mum_c(t, s, g=.006): _s.mum_c(t, s, g*4.)
def kalem_s(t, s, g=.01, p=.2): _s.kalem_s(t, s, g*3.6, p)
def yel(t, s, g=.05, tohum=1, parlak=0., **k): _s.yel(t, s, g*.90, tohum, parlak-.12, **k)
def uultu(t, s, g=.01, tohum=3, p=.6, yukari=1.): _s.uultu(t, s, g*1.35, tohum, p, yukari)
def mir(t, s, g=.01, *k, **w): _s.mir(t, s, g*2.2, *k, **w)
def ari_s(t, s, g=.005, *k, **w): _s.ari_s(t, s, g*1.9, *k, **w)
def cirpi(t, s, g=.005): _s.cirpi(t, s, g*3.)
def oda(t, s, g=.008): _s.oda(t, s, g*.55)
def adim_kar(t, g=.02, p=0., y=.12): _s.adim_kar(t, g*1.3, p, y)
def atyuru(t, s, g=.04, *k, **w): _s.atyuru(t, s, g*2.4, *k, **w)
def dortnal(t, s, g=.05, *k, **w): _s.dortnal(t, s, g*1.9, *k, **w)
def kapi_y(t, g=.1, p=0.): _s.kapi_y(t, g*.27, p)
def davul(t, g=.1, p=0., **k): _s.davul(t, g*.44, p, **k)
def kudum(t, g=.2, vur='d', p=0., **k): _s.kudum(t, g*.80, vur, p, **k)
def kasik_s(t, g=.16, p=0., tiz=1.): _s.kasik_s(t, g*.62, p, tiz)
def kase_s(t, g=.12, p=0.): _s.kase_s(t, g*.60, p)
def damla(t, g=.05, p=0.): _s.damla(t, g*.55, p)
def muhur_s(t, g=.05, p=0.): _s.muhur_s(t, g*.60, p)
def sondur(t, g=.04, p=0.): _s.sondur(t, g*.70, p)
def kilic_s(t, g=.05, p=.2): _s.kilic_s(t, g*.62, p)
def oksap(t, g=.15, p=.2): _s.oksap(t, g*.80, p)
def saka(t, g=.02, p=0., tohum=1): _s.saka(t, g*.70, p, tohum)
def kus(t, g=.01, p=0., n=3): _s.kus(t, g*.70, p, n)
def kumru(t, g=.03, p=0.): _s.kumru(t, g*.50, p)
def vur_(t, n, q=Q, g=.04, kal='dttt', p=.1, son=0):
    """Davul yürüyüşü; son: biterken kaç vuruşta uzaklaşır."""
    n = int(n); [kudum(t+i*q, g*(1, .5, .7, .5)[i % 4]*(min(1, (n-i)/(son+1)) if son else 1), kal[i % 4], p) for i in range(n)]
def hizlan(t, s, n, g=.03, p=0., us=.6, kal='dt'):
    """Küçük davul, gitgide sıklaşır ve büyür."""
    for i in range(n): kudum(t+s*(i/n)**us, g*(.3+.7*i/n), kal[i % len(kal)], p)
def ninni(E, t, q, g=.06, p=-.1, **k): _s.ninni(E, t, q, g*.87, p, **k)
def mirilti(E, t, q, g=.06, p=-.1, **k): _s.mirilti(E, t, q, g*.87, p, **k)
def ogul(E, t, q, g=.065, p=.20, **k): ney(E, t, q, g*.82, p, **{'parlak': .52, **k})
def ogulp(E, t, q, g=.070, p=.20, **k): ney(E, t, q, g*.92, p, **{'parlak': .50, 'okt': -1, **k})      # içinden
def baba(E, t, q, g=.060, p=-.20, **k): kemence(E, t, q, g*1.3, p, **{'okt': -1, **k})
def ibr(E, t, q, g=.042, p=.28, **k): kemence(E, t, q, g*1.35, p, **{'okt': 0, **k})
def uc_ses(t, d=.62, g=.16, cal=tanbur, s=5., son=None, **k): [cal(c, t+i*d, g, -.2+.2*i, s=son if son and i == 2 else d+.3 if i == 1 else s, **k) for i, c in enumerate(U3)]
def uygu(C, t, s, g=.014, atak=.9, birak=1.6, e=None, parlak=.75): yatak([(C, 1)], t, s, g, son=birak, atak=atak, e=e, parlak=parlak)                # tek uygu, yaylılar
def gel_(t, q=.60, g=.070, u=None, ug=.013, s=2.2, p=0., son=.8, birak=1.6, uz=2.6):
    """Babasının çağrısı: hep aynı iki nota. u: altındaki uygu."""
    baba([GEL[0], (GEL[1][0], uz)], t, q, g, p, son=son); uygu(u, t+.28, s, ug, birak=birak) if u else None
ACIK, BOS = (-2400, -498, 0, 386), (-1200, -498, 0, 498)
OZLEM, KARA = (-1698, -498, 0, 386), (-1698, -498, 102, 386)                              # aynı çağrının iki uygusu: aralarında tek bir ses, o da yarım ses fark eder. KARA babasının korkusu
GIT_U = [((-2400, -702, 0, 498), 1.2), ((-2400, -498, 0, 386), 1.2), ((-1404, -702, 204, 498), 3.2)]                                                   # GITTI'nin altı: bas re'de bekler, son notada yerinden kalkar
HALE = [((498, 1404), 3), ((498, 1200), 1), ((702, 1200), 2), ((498, 1200), 2), ((702, 1200), 2), ((498, 906), 1), ((702, 906), 1)]                     # doruklarda CEV'in üstündeki ince yaylılar
def kanca():
    """Ok bezi deler, kâğıt açılır: 'gitme'. Perdenin önüne kadar yalnız birkaç tel; 'neden gitti' sorusu havada kalır."""
    k = kel; kok(0); mekan(1.); g = k('A20', 'gitme'); an, do = k('A22', 'Annesi'), k('A22', 'Dostları'); cirpi(.3, an-1.2, .0040); mum_c(.5, 9., .006); oksap(.10, .16, .25); ud(0, .13, .16, 0, 4., okt=-2); kumas(.26, .7, .012, .2); kagit_s(.66, .9, .011); dem(-204, .5, an-1.6, .018, atak=.8); tanbur(150, g+.04, .20, 0, 3.6); tanbur(0, k('A20', 'öldürtecek')+.05, .20, 0, 4)
    tanbur(294, k('A21', 'Şehzade')+.1, .12, -.2, 4.5, sert=.3); ogulp([(294, 1), (150, 1), (0, 2.2)], k('A21', 'okudu')-.1, .8, .050); kagit_s(k('A21', 'kesesine')-.5, .5, .008); kumas(k('A21', 'koydu')+.1, .6, .014, .1)
    ninni([(294, 1.5), (150, 2.6)], an+.1, .74, .060, -.35); tanbur(498, do+.1, .14, .4, 5); tanbur(294, do+.52, .10, .4, 5, sert=.3); kumas(s0('A23')-.55, .7, .012)
    x = s0('A23'); y = k('A23', 'gitti'); n = s0('A24'); ogul(rast(GITTI), x-.1, .72, .088, .1, son=.8); uygu((-1200, -498, 0), x-.3, n-x+.3, .010, .7, .5); [adim_tas(y-.1+.42*i, .024*(1-.14*i), 0, .25) for i in range(4)]; perde_(y+.30, .9, .022, 0); tanbur(150, s1('A24')+.05, .15, 0, 4, sert=.35)
    perde_(PS-.55, 1.5, .018); uygu((-1200, -498, 0, 386), PS-.25, 2.2, .010, 1.1, 1.6)                                     # perdeden geçilir, yirmi yedi yıl öncesi
def a():
    kanca(); a1, a2, a3, a5, a6, a7, a8, a9, a10, a11 = (s0(i) for i in ('A01', 'A02', 'A03', 'A05', 'A06', 'A07', 'A08', 'A09', 'A10', 'A11')); k = kel; R = rast(KASIK); kok(0); mekan(.75)
    # sabah, üç kaşık: her kaşık bir ses. Altında hiçbir şey yok; oda yakın ve kuru
    oda(PS, a6-PS-.5, .007); [saka(x, g, p, n) for x, g, p, n in ((PS+.6, .012, .6, 3), (PS+3.1, .009, -.5, 11), (a2-1.2, .008, .6, 23))]; kase_s(SOF_K, .13); kumas(SOF_K-.5, .6, .013, .1); kan(R, PS+.45, .60, .060, 0, 4, p=-.25, yum=.25)
    for i in range(3): T = SOF_U[i]; kasik_s(T, .15, -.3+.3*i, 1+.06*i); tanbur(U3[i], T+.12, .24, -.2+.2*i, 1.9 if i == 1 else 4.5)
    # sofra akar: doku, üstünde ezgi. Ezgi son notasına varmadan durur; 'çocuk yemiyordu'da kimse çalmaz
    b1, u_, ck = k('A02', 'ilk kaşığı'), k('A02', 'uzattı'), k('A03', 'Çocuk'); q = .56; T0 = a2-.15; n = int((k('A03', 'duruyordu')+.2-T0)/q*2)/2
    sofra_(T0, q, n, .047, e=lambda v: 1-.55*max(0, (v-.72)/.28)); ezg(R, T0, q, .125, 0, 12, p=-.15); [kudum(T0+i*q, (.026, .010, .018, .010)[i % 4], 'dttt'[i % 4], .15) for i in range(12)]
    kasik_s(b1+.05, .07, -.4, 1.2); kumas(b1+.3, .7, .015, -.3); kasik_s(u_+.30, .05, .2, 1.3); kumas(u_+.4, .7, .015, .4); kasik_s(u_+.62, .07, -.3, 1.15); ibr(rast([(702, .5), (792, .5), (996, 1.4)]), k('A02', 'İbrahim')+.1, .52, .034)
    tanbur(386, s1('A03')+.3, .13, 0, 5, sert=.35)                                                                                    # üçüncü kaşığın sesi: tek başına
    # babanın eli: sevgisinin ezgisi ilk kez, basın ilk üç basamağı
    ka = k('A05', 'kaşığı'); kasik_s(ka+.10, .08, 0, 1.05); kumas(ka+.3, .7, .015, .1); baba(rast(CEVAP[:5]), ka-.1, .66, .070, 0, son=.7); yatak(CEV[:3], ka-.1, .66, .009, son=1.); tanbur(702, k('A05', 'Ye')+.1, .13, 0, 4.5)
    # kırılış: önce her şey susar
    mekan(.70); kr = k('A06', 'Kırdı')+.18; at = max(kr+.42, k('A06', 'attı')+.05); ha = k('A06', 'attı')+.95; kumas(a6-.3, .5, .013); [kir_s(kr-d, w_) for d, w_ in ((.50, .010), (.24, .022))]; kir_s(kr, .105); kumas(at-.1, .3, .012); [hali_s(ha+d, .085*g, p) for d, g, p in ((0, 1, -.3), (.16, .7, .3))]
    # paşa alttan alır: ince yay, tatlı ud. Çocuk karşılık verir: kanun ve küçük davul
    mekan(.75); oda(a7-1, a10-a7, .007); kb7 = k('A07', 'Ben babanın'); ibr(rast(IBR), a7-.1, uyq(IBR, a7, kb7+.6, 0, 99, .55, .78), .046); [ud(c, t, .12, .25, 3.) for c, t in ((0, a7), (-294, k('A07', 'Baban')), (0, kb7+.05), (-498, k('A07', 'senin')))]
    kb = k('A08', 'Ben kul'); bd = k('A08', 'bir de'); kan(rast(KUL), kb-.05, .52, .078, p=-.25, yum=.25); [kudum(kb+i*.52, (.038, .018, .028, .018)[i % 4], 'dttt'[i % 4], -.1) for i in range(int((bd-kb-.2)/.52))]; kan(R, bd-.05, .46, .056, 4, 9, p=-.25, yum=.4); tanbur(386, s1('A08')+.25, .15, -.1, 5)
    # yeni kaşık: cevap. Çocuk yer; sofra yeniden akar
    z = k('A09', 'Çocuk'); kumas(a9+.2, .7, .015, -.4); q = uyq(CEVAP, a9-.1, z-.05, 0, 5, .40, .7); baba(rast(CEVAP[:5]), a9-.1, q, .070, 0, son=.5); yatak(CEV[:3], a9-.1, q, .011, son=.8); sofra_(z-.05, .56, int((a10-.5-z)/.56*2)/2, .056, e=lambda v: 1-.5*v**2); ogul(rast([(702, 1), (996, 2.4)]), z+.5, .70, .046, -.2, parlak=.8); kasik_s(z+1.02, .05, -.1, .8); damla(z+1.08, .012, -.1); kasik_s(z+1.95, .03, .2, 1.3)
    # rapor: yalnız kalem ve iki tel; 'babası onu çok seviyor'da ezgi
    mekan(.9); y = k('A10', 'Babası'); kagit_s(a10-1.4, 1.1, .012); ys = (k('A10', 'yazmış', 1)-a10-.2)/4; satirlar([(a10+.2+ys*i, a10+.2+ys*(i+1), 430, 1370-60*(i == 3)) for i in range(4)], 30, 31, .036, .15, bati=True); yaz_s(y, s1('A10')-.1, 560, 1240, 40, 77, .042, .2, bati=True); oda(a10-.6, a11-a10, .006); tanbur(498, a10+.1, .13, -.2, 5); tanbur(702, a10+2.5, .12, .1, 5); q = uyq(CEVAP, y-.15, a11-.9, 0, 5, .46, .74); baba(rast(CEVAP[:5]), y-.15, q, .066, -.1, son=.7); yatak(CEV[:3], y-.15, q, .009, son=1.); tanbur(386, s1('A10')+.5, .13, 0, 5)
    # taht: aynı ezgi, kararmış perdeler, büyük boş oda
    mekan(1.5); t0 = a11-1.; am = k('A11', 'Ama'); e = s1('A11'); oda(t0, am-t0, .009); dem(-204, t0, am-t0-.6, .020); udk(KASIK, a11-.5, .74, .14, 0, 5, p=-.1)
    # çocuğun göz hizası: kuru, yakın. Kararsız elin iki teli: biri sağda, biri solda. 'Uzanacak'tan sonra sessizlik
    mekan(.55); oda(am-.3, s0('B01')-am-1, .008); kumas(am+.3, 1.0, .013, -.4); baba(rast([(498, 1), (702, 2)]), k('A11', 'babasının')-.1, .68, .056, 0); ob = k('A11', 'Önce kime'); [kanun((702, 498)[i % 2], ob-.9+.46*i, .060+.004*i, (-.6, .6)[i % 2], 1.) for i in range(5)]
    # filmin adı: gidişin üç notası, altında iki geniş uygu
    mekan(1.3); uc_ses(e+.50, .60, .18, son=1.1); ogul(rast(GITTI), e+.62, .64, .092, .05, son=1.1); yatak(GIT_U, e+.57, .64, .019, son=1.3, atak=.8); ud(0, e+.55, .17, 0, 5., okt=-2)
