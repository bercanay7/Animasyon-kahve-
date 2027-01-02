"""Filmin sesleri (on dördüncü metin): açılış ve 1526 sofrası. Herkesin bir sesi var:
  ney Mustafa'nın soluğu: öldükten sonra, 1526'daki çocuk yeniden içeri girene kadar hiç duyulmaz · pes yaylı babası · ağzı kapalı mırıltı annesi
  ince yaylı İbrahim Paşa: adı her geçtiğinde yarıda kesilir · kanun çocukluk, atlar, masal · ud gece · tanbur anlatan
KASIK sofranın ezgisi. CEVAP babasının sevgisi: her seferinde bir yerde kesilir, yalnız sonda yere iner. GEL babanın çağrısı, iki nota; GITTI Mustafa'nın gidişi, çağrıyı içinde taşır.
YAPMAZ ikisinin de başkasına söylediği söz. Gece ikisi KASIK'ı paylaşır: biri bir notasını çalar, öbürü ötekini; birbirlerini duymazlar."""
import sys, os; from saz import *; import saz as _s
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film')); from saat import *
Q = .62; PS = s0('A01')-1.1; U3 = (702, 498, 386)
GEL = [(702, .8), (996, 2.6)]; GITTI = [(498, 1.2), (702, 1.2), (996, 3.2)]; KUL = [(702, 1), (792, 1), (996, 2), (792, .5), (702, 2.5)]; YAPMAZ = [(702, 1), (792, 1), (702, 1), (498, 3)]; IBR = [(150, 1), (294, 1), (150, 1), (0, 1.5), (150, .5), (0, 2)]
# nesne seslerinin genel düzeyi: küçük hoparlörde de duyulsun
def ruzgar(t, s, g=.02, a=260, b=900, tohum=1, yuk=.6): _s.ruzgar(t, s, g*1.9, a, b, tohum, yuk)
def kagit_s(t, s=.7, g=.01, p=0.): _s.kagit_s(t, s, g*1.5, p)
def kumas(t, s=.8, g=.01, p=0.): _s.kumas(t, s, g*1.3, p)
def mum_c(t, s, g=.006): _s.mum_c(t, s, g*1.8)
def cirpi(t, s, g=.005): _s.cirpi(t, s, g*1.5)
def kalem_s(t, s, g=.01, p=.2): _s.kalem_s(t, s, g*1.6, p)
def uultu(t, s, g=.01, tohum=3, p=.6, yukari=1.): _s.uultu(t, s, g*1.35, tohum, p, yukari)
def oda(t, s, g=.008): _s.oda(t, s, g*1.5)
def adim_kar(t, g=.02, p=0., y=.12): _s.adim_kar(t, g*1.6, p, y)
def atyuru(t, s, g=.04, *k, **w): _s.atyuru(t, s, g*2.8, *k, **w)
def dortnal(t, s, g=.05, *k, **w): _s.dortnal(t, s, g*2.0, *k, **w)
def ogul(E, t, q, g=.065, p=.20, **k): ney(E, t, q, g, p, **{'parlak': .52, **k})
def ogulp(E, t, q, g=.070, p=.20, **k): ney(E, t, q, g, p, **{'parlak': .50, 'okt': -1, **k})      # içinden
def baba(E, t, q, g=.060, p=-.20, **k): kemence(E, t, q, g, p, **{'okt': -1, **k})
def ibr(E, t, q, g=.042, p=.28, **k): kemence(E, t, q, g, p, **{'okt': 0, **k})
def uc_ses(t, d=.62, g=.16, cal=tanbur, **k): [cal(c, t+i*d, g, -.2+.2*i, **k) for i, c in enumerate(U3)]
def kanca():
    """Ok bezi deler, kâğıt açılır: 'gitme'. Perdenin önüne kadar yalnız birkaç tel; 'neden gitti' sorusu havada kalır."""
    k = kel; g = k('A20', 'gitme'); an, do = k('A22', 'Annesi'), k('A22', 'Dostları'); cirpi(.3, an-1.2, .0045); mum_c(.5, 9., .006); oksap(.10, .24, .25); ud(0, .13, .17, 0, 4., okt=-2); kumas(.26, .7, .014, .2); kagit_s(.66, .9, .011); dem(-204, .5, an-1.6, .020, atak=.8); tanbur(150, g+.04, .20, 0, 5); tanbur(0, k('A20', 'öldürtecek')+.05, .20, 0, 6)
    tanbur(294, k('A21', 'Şehzade')+.1, .12, -.2, 4.5, sert=.3); ogulp([(294, 1), (150, 1), (0, 2.2)], k('A21', 'okudu')-.1, .8, .046); kagit_s(k('A21', 'kesesine')-.5, .5, .009); kumas(k('A21', 'koydu')+.1, .6, .016, .1)
    ninni([(294, 1.5), (150, 2.6)], an+.1, .74, .060, -.35); tanbur(498, do+.1, .14, .4, 5); tanbur(294, do+.62, .10, .4, 5, sert=.3); kumas(s0('A23')-.55, .7, .012)
    x = s0('A23'); y = k('A23', 'gitti'); n = s0('A24'); ogul(rast(GITTI), x-.1, .72, .088, .1, son=.8); dem(0, x-.3, n-x+.1, .032, atak=.7, birak=.5); [adim_tas(y-.1+.42*i, .026*(1-.14*i), 0, .25) for i in range(4)]; kumas(y+.30, .9, .030, 0); tanbur(150, s1('A24')+.05, .15, 0, 4, sert=.35)
    kumas(PS-.55, 1.5, .020); akor([pr(0)-12, pr(702)-12, pr(386)], PS-.25, 2.4, .020, atak=1.1, birak=1.6)                                     # perdeden geçilir, yirmi yedi yıl öncesi
def a():
    kanca(); a1, a2, a3, a5, a6, a7, a8, a9, a10, a11 = (s0(i) for i in ('A01', 'A02', 'A03', 'A05', 'A06', 'A07', 'A08', 'A09', 'A10', 'A11')); k = kel; R = rast(KASIK)
    # sabah ışığı, üç kaşık: her kaşık bir ses
    oda(PS, a10-PS, .008); [kus(x, g, p, n) for x, g, p, n in ((PS+.5, .010, .6, 3), (PS+2.7, .008, -.5, 2), (a3-.9, .008, .6, 3))]; dem(0, PS+.2, k('A02', 'ilk kaşığı')-PS, .024, atak=1.4); kase_s(SOF_K, .13); kumas(SOF_K-.5, .6, .014, .1); kan(R, PS+.45, .60, .075, 0, 4, p=-.25)
    for i in range(3): T = SOF_U[i]; kasik_s(T, .15, -.3+.3*i, 1+.06*i); tanbur(U3[i], T+.12, .24, -.2+.2*i, 4.5)
    b1, u_ = k('A02', 'ilk kaşığı'), k('A02', 'uzattı'); kasik_s(b1+.05, .07, -.4, 1.2); kumas(b1+.3, .7, .016, -.3); kasik_s(u_+.30, .05, .2, 1.3); kumas(u_+.4, .7, .016, .4); kasik_s(u_+.62, .07, -.3, 1.15)
    ezg(R, a2+.3, Q*1.1, .125, 0, 8, p=-.15); kan(rast([(294, 2), (150, 3)]), k('A03', 'Mustafa')-.1, .8, .075, p=-.25); tanbur(386, s1('A03')+.3, .18, 0, 5)                # üçüncü kaşığın sesi: tek başına
    # babanın eli
    ka = k('A05', 'kaşığı'); dem(0, a5-.3, a6-a5-.3, .022); kasik_s(ka+.10, .08, 0, 1.05); kumas(ka+.3, .7, .016, .1); baba(rast(CEVAP[:5]), ka-.1, .66, .066, 0); tanbur(702, k('A05', 'Ye')+.1, .13, 0, 4.5)
    # kırılış: önce her şey susar
    kr = k('A06', 'Kırdı')+.18; at = max(kr+.42, k('A06', 'attı')+.05); ha = k('A06', 'attı')+.95; kumas(a6-.3, .5, .014); gicir(kr-.5, .42, .018, 0, 380, .2); kir_s(kr, .13); kumas(at-.1, .3, .012); [hali_s(ha+d, .11*g, p) for d, g, p in ((0, 1, -.3), (.16, .7, .3))]
    # paşa alttan alır, çocuk karşılık verir: iki saz konuşur
    dem(0, a7-.3, a9-a7, .020); ibr(rast(IBR), a7-.1, uyq(IBR, a7, k('A07', 'Ben babanın')+.6, 0, 99, .55, .78), .044); tanbur(0, k('A07', 'Ben babanın')+.1, .12, .25, 4); kb = k('A08', 'Ben kul'); kan(rast(KUL), kb-.05, .52, .095, p=-.25); [kudum(kb+i*.52, (.036, .018, .027, .018)[i % 4], 'dttt'[i % 4], -.1) for i in range(int((k('A08', 'bir de')-kb-.2)/.52))]; kan(R, k('A08', 'bir de')-.05, .52, .085, 4, 9, p=-.25); tanbur(386, s1('A08')+.25, .15, -.1, 5)
    # yeni kaşık: cevap
    z = k('A09', 'Çocuk'); kumas(a9+.2, .7, .016, -.4); baba(rast(CEVAP[:5]), a9-.1, uyq(CEVAP, a9-.1, z-.1, 0, 5, .42, .7), .064, 0); kan(rast(GITTI), z, .66, .085, p=-.25); ogul(rast([(996, 2.2)]), z+1.5, .75, .040, -.2, parlak=.8); kasik_s(z+1.02, .05, -.1, .8); kasik_s(z+1.95, .03, .2, 1.3)
    # rapor
    y = k('A10', 'Babası'); kagit_s(a10-1.4, 1.1, .014); kalem_s(a10+.4, 2.6, .011, .15); kalem_s(y-.1, s1('A10')-y-.3, .012, .2); dem(0, a10-1, a11-a10-.4, .022); tanbur(498, a10+.1, .12, -.2, 5); tanbur(702, a10+2.5, .11, .1, 5); baba(rast(CEVAP[:7]), y-.2, uyq(CEVAP, y-.2, a11-1., 0, 7, .5, .74), .066, -.1); [tanbur(c, k('A10', 'çok seviyor')+.2+.62*i, .14, -.1) for i, c in enumerate(U3)]
    # taht: aynı ezgi, kararmış perdeler; söz babasının eline gelince aydınlık geri döner
    t0 = a11-1.; am = k('A11', 'Ama'); e = s1('A11'); oda(t0, s0('B01')-t0-1, .008); dem(-204, t0, am-t0-.4, .028); udk(KASIK, a11-.5, .74, .13, 0, 6, p=-.1); kumas(am+.3, 1.0, .016, -.4); dem(0, am-.1, s0('B01')-am-1.2, .026); baba(rast([(498, 1), (702, 2)]), k('A11', 'babasının')-.3, .72, .050, 0); kan(rast([(498, 1), (386, 1), (498, 1), (702, 2.5)]), k('A11', 'Önce kime')-.1, .60, .070, p=-.2)
    akor([pr(0)-12, pr(702)-12, pr(0), pr(702)], e+.5, 2.6, .034, atak=.9, birak=2.2); uc_ses(e+.55, .62, .18, s=5.)
