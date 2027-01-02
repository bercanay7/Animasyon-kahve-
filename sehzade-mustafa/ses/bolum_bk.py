"""B'den K'ye sesler (on altıncı metin, gerçek sesin saati). Kimin hangi sazla konuştuğu, perdelerin ve uyguların anlamı bolum_a.py'nin başında.
Ezgiler anlatıcının sustuğu yerlerde öne çıkar; o konuşurken doku çalar. Soru sorulunca müzik çekilir.
Aydınlık perde (rast) babaya yakınken, uşşak uzakken, saba ölümden sonra. Bekleyen atın sahnesinde müzik yoktur; çadırın içinden ses gibi duyulabilecek hiçbir vuruş yoktur."""
from bolum_a import *
import calgi
def acil(t, s=1., g=.015):
    """Büyük kapı açılır: sürgünün iki tıkırtısı, sonra ağır kanadın pes yürüyüşü."""
    [hali_s(t+d_, g*2.2*w, .1) for d_, w in ((0, 1.), (.10, .6))]; tekerlek(t+.08, s*1.1, g*2.4, -.15, .15, lambda v: np.sin(np.pi*v)**.8)
def lerp_(a_, b_, u): return a_+(b_-a_)*u
BABAM = [((-1698, -814, 0, 386), 1), ((-1902, -702, 0, 498), 1), ((-2014, -498, 0, 386), 2.4)]                 # 'babam' dediği yerler: bas üç adım iner
OPUS = [(702, 2), (498, 1), (702, 1), (386, 3.4)]                                          # el öpülürken ikisinin birlikte çaldığı dört nota
MEK_U = [((-1902, -702, 0, 498), 1.5), ((-2014, -498, 0, 386), 1.2), ((-1902, -702, 0, 498), 1.)]
MEKTUP = [(498, 1.5), (702, 1.2), (498, 1)]                                                # 'Gözümün nuru, oğlum': yirmi yedi yıl sonra 'Merhum oğlum'da bir daha
def b():
    k = kel; R = rast(KASIK); a1, a2, a3 = s0('B01'), s0('B02'), s0('B03'); h_ = k('B02', "Hürrem'deydi"); bg = k('B02', 'Babasının')
    # yol: atın dört ayağıyla dönen dört nota; ezgi sofradan bir dörtlü uzağa taşınmıştır. Annesi yanında, mırıltısı da
    kok(SOL); mekan(1.15, 1.); q = .29; v0 = a1-1.4; yel(a1-1.4, 9.5, .030, 5); saka(a1+.5, .009, .6, 31); saka(a1+5.9, .007, -.6, 32); atyuru(v0, bg-v0+.3, .024, -.3, .2); yolcu(v0, bg-v0-.2, q, .046, ((0, 702, 1200, 702), (0, 702, 1200, 702), (-204, 498, 996, 498), (0, 702, 1200, 702)))
    [kudum(v0+4*q*i, .018, 'd', -.1) for i in range(int((bg-v0)/(4*q)))]; ezg(KASIK, a1-.2, 2*q, .088, 0, 13, p=-.15); ogulp([(498, 1), (294, 1), (498, 2.6)], s1('B01')-.5, .58, .052); ninni([(294, 1.5), (498, .5), (294, 1), (150, 1), (0, 2.5)], a2-.1, .62, .056, -.25)
    # pencerede yeni aile: sofranın dokusu bir duvarın ardından. Dışarıda neyin üç boş notası
    kok(0); mekan(1.9, 1.2); sofra_(bg-.1, .56, 12, .042, p=.35, e=lambda v: np.sin(np.pi*min(1, .15+.8*v))); kan(R, h_-.55, .56, .050, 0, 7, p=.40); mekan(1.2); ogulp([(702, 1.5), (498, .5), (204, 1.5), (0, 2.6)], k('B02', 'aile')-.1, .70, .050)
    # mektup: babasının eli yazar. Seslenişin üç notası; 'kavuşuruz' derken sevgi ezgisi, bu kez dört basamak
    mekan(.8); gz, og, y_ = k('B03', 'Gözümün'), k('B03', 'oğlum'), k('B03', 'Yakında'); kagit_s(a3-.9, .8, .012); kalem_s(a3+.2, 1.7, .009); kalem_s(y_-.1, 1.3, .008); baba(rast(MEKTUP), gz, .74, .064, son=.5); yatak(MEK_U, gz, .74, .009, son=.5, atak=.6); tanbur(386, og+.1, .15, 0, .9)
    q = .53; baba(rast(CEVAP[:5]), y_-.1, q, .066, son=.5); yatak(CEV[:3], y_-.1, q, .011, son=.9); [kanun(c, y_-.1+q*i, .038, .3, 3., yum=.25) for i, c in enumerate((204, 498, 996))]
    # gece, yalnız bir oda. Aynı üç nota, bir dörtlü uzaktan: mektuba cevap veriyor
    kok(SOL); mekan(1.35, 1.); a5, a7, z = s0('B05'), s0('B07'), s0('B14'); c_, uz = k('B14', 'çocuk'), k('B14', 'uzaklaşınca'); cirpi(a5-1.1, s1('B14')-a5+.8, .005); mum_c(a5-1, s1('B14')-a5+.6, .006); [kalem_s(x, d, .009, .15) for x, d in ((a5+.1, 1.3), (k('B05', 'yazayım')-.2, 1.5))]
    ud(0, a5-.25, .105, 0, 4., okt=-2); ogulp(MEKTUP+[(294, 2.4)], k('B05', 'Seni')-.05, .66, .062); ud(150, k('B05', 'izin')+.1, .13, 0); ud(0, k('B05', 'yazayım')+.1, .09, 0, okt=-2); ud(-498, a7+.1, .12, -.1, 1.6, okt=-1)
    # duvarda babasının gölgesi gelir: müzik re'ye döner. El, eğilen baş; sonra çocuk, yalnız üç kaşığın üç sesi kalır
    kok(0); mekan(1.5, 1.); ge, oz = k('B07', 'Gelip'), k('B07', 'özür'); uygu((-1200, -498, 0, 386), k('B07', 'seferden')-.1, oz-k('B07', 'seferden')+1.2, .010, 2.0, 1.6); ogulp(rast(CEVAP[:4]+[(702, 2.6)]), ge-.1, .56, .060, son=.9); kumas(k('B07', 'Gelip')-.2, .7, .008, -.2); kumas(oz-.1, .7, .008, .2)
    mekan(1.8, 1.); [kanun(c, t+.06, .060, -.2+.2*i, 3.) for i, (c, t) in enumerate(zip(U3, (c_, uz, k('B14', 'suçu'))))]; kumas(uz-.2, 1.4, .010, -.4); kasik_s(k('B14', 'suçu')+.35, .026, .1, .95); kok(SOL); ud(0, k('B14', 'yaşına')+.1, .14, 0, 4., okt=-2)
    # mektup dörtnala gider, sol'den re'ye iner; kapı yüzüne kapanır
    mekan(1.1); u0 = s1('B14')+.05; o = k('B08', 'Olmaz'); dortnal(u0, s0('B08')-u0-.2, .038, .6, -.3); ulak_(u0, s0('B08')-u0-.1, .044, .15, (0, 0, -204, -204, -498, -498, -498)); yel(u0-.3, 3.2, .026, 8, .2); kok(0); tanbur(0, s0('B08')+.05, .14, -.1, 3.); kapi_y(o+.37, .058)
    d_ = k('B15', 'Oysa'); kan([(294, 1), (150, 2)], k('B15', "Hürrem'den")+.1, .7, .042, p=.45); surgu(d_+.40, .030); [kanat_s(d_+x_, s_, g_, p_, h_) for x_, s_, g_, p_, h_ in ((1.50, .8, .013, -.45, 11), (1.82, .7, .010, -.30, 12), (2.52, .8, .011, -.15, 11), (3.12, .6, .007, .05, 12))]; ud(0, d_+.5, .13, 0, okt=-2); mekan(1.6); ogulp([(498, 1), (294, 1), (0, 2.4)], s1('B15')-.3, .68, .052, .1, son=.9)
    # eski sofra, karanlıkta: ince yaylı paşanın cümlesine başlar; 'öldürttü'de yay da uygu da ortada kesilir. Gerisi sessiz: gelmeyen nota
    mekan(1.5); x = s0('B13'); od = k('B13', 'öldürttü'); ik = k('B13', 'kaşığı'); oda(x-1, s0('B09')-x+.2, .008); mum_c(x-.5, od-x+.4, .007); t0 = k('B13', 'bir gece'); q = (od+.05-t0)/5.6; ibr(IBR[:5]+[(0, .6)], t0, q, .052, .25, son=.05); uygu((-1200, -498, 0, 294), t0-.3, od-t0+.1, .011, 1.2, .12); mekan(1.2); kasik_s(ik+.10, .045, .2, .95); tanbur(702, ik+.20, .15, .2, 5)
    # daha uzağa: do. Yol aynı dört nota, daha ağır; oradan da bir ulak, karda. Kapı zaten kapalıdır
    kok(DO_); mekan(1.25, 1.1); x = s0('B09'); o = k('B09', 'Oradan'); yn = k('B09', 'olmaz'); v0 = x-.9; q = .32; yel(v0, s0('B10')-v0, .028, 9, .1); atyuru(v0, o-v0-.1, .022, -.3, .5, 4*q); yolcu(v0, o-v0-.3, q, .042, ((0, 702, 1200, 702), (-204, 498, 996, 498)), e=lambda v: min(1, .5+v*3)*(1-.55*v)); ezg(KASIK, x-.1, 2*q, .080, 0, 6, p=-.1)
    dortnal(o-.15, yn-o+.5, .032, .6, -.2); ulak_(o-.1, yn-o+.25, .042, .2, (0, 0, 0, -204)); ogulp([(294, 1.5), (150, 1), (0, 3)], s1('B09')+.25, .70, .050, 0, son=1.)
    # her 'var' bir kaşık sesi, altında büyüyen bir uygu; 'babasını' deyince uygu çekilir, ney tek başına kalır
    mekan(1.); x = s0('B10'); sh, ak, m, ba = k('B10', 'şehri'), k('B10', 'askeri'), k('B10', 'çocukları'), k('B10', 'babasını'); [(tanbur(c, t+.06, .17, p, 1.5 if c == 386 else 4.5), uygu(C, t, d, g, .25, .45)) for c, t, p, C, d, g in zip(U3, (sh, ak, m), (-.2, .1, .3), ((-1200, -498, 0, 702), (-702, 0, 498, 906), (-1200, -498, 386, 702)), (ak-sh, m-ak, ba-m-.1), (.007, .009, .012))]
    [adim_tas(ak-.35+.38*i, .016, .5) for i in range(2)]; [hali_s(m+.20+.25*i, .028*(1 if i % 2 else .7), .25) for i in range(int((ba-m-.1)/.25))]; mekan(1.6); ogulp([(294, 1), (150, 1.2), (0, 2.4)], ba+.05, .70, .060, 0, son=.9)
    # kızdı mı: çocuğun cümlesi, kuru. Kalem bastırır, kırılır; leke büyürken davul sıklaşır, at olur
    kok(0); mekan(.7); x = s0('B16'); kr = k('B16', 'Kızmıştır')+.14; kan(rast(KUL), x+.1, .46, .060, 0, 5, p=-.2); [kir_s(kr-d, w_) for d, w_ in ((.62, .005), (.28, .011))]; kir_s(kr, .050); damla(kr+.50, .030)
    x = s0('B11'); y = k('B11', 'babasına'); x2 = s0('B12'); kok(DO_); mekan(.9); titrer(-1200, kr+.7, y-kr-1., .022, 0, 1.6, .2, 8.); hizlan(kr+.9, y-kr-.95, 11, .032, 0, .62)
    # atlar: oyun havası, üç cümlede do'dan sol'e, sol'den re'ye: atlar yaklaşır. 'Kendisi gidemiyordu'da oyun kesilir; ney do'da kalır, çözülmez
    O = (x2-.1-y)/27; aksak(y, 3, O, .036); at_nefes(y+.3, .018, .2); dortnal(y+.5, x2-y-.5, .018, -.5, .5); [(kok(K_), kan(OYUN, y+9*O*i, O, .072, 4*i, 4*i+4, p=.2, yum=.3), tanbur(0, y+9*O*i, .12, -.25, 2.4, okt=-1)) for i, K_ in enumerate((DO_, SOL, 0))]
    kok(DO_); mekan(1.5); ogul([(498, 1), (702, 1.6), (498, 1), (294, 1), (150, 2.6)], x2+.2, .66, .070, son=.9); dortnal(x2-.1, 3.4, .024, .5, .9, e=lambda v: (1-v)**.8); mekan(2.2, 1.5); kan([(0, 2), (150, 2), (294, 2), (498, 3)], k('B12', 'gidiyordu')+.2, O, .034, p=.6)
def c():
    k = kel; R = rast(KASIK); CB = rast(CEVAP); kok(0); mekan(1.2)
    # bir at daha içeri alınır, kapı kapanır; gün geçer, aynı tel bekler. 'Gel': kapı da uygu da açılır
    a = s1('B12')+.75; kz = a+2.15; g = k('C01', 'Gel'); atyuru(a-.2, 2.5, .028, -.4, .4); acil(kz, .6, .008); kapi_y(kz+.68, .045); cirpi(kz+.9, max(.8, g-kz-1.3), .005); [ud(0, kz+.95+(g-kz-1.5)*i/3, .085-.008*i, 0, 1.8, okt=-1) for i in range(4)]
    acil(g-.05, 1.1, .012); gel_(g, .62, .080, ACIK, .015, k('C01', 'Padişah')-g-1.15, son=.35, birak=.8, uz=1.25); saka(g+1.0, .012, .5, 41); saka(g+1.9, .008, -.5, 42)
    # ordu: davul, uğultu; sofranın ezgisi yürüyüş olur
    kok(SOL); mekan(1.3, 1.); m = k('C01', 'Padişah'); e2 = s0('C02'); q = .56; n = int((e2-m+.2)/q); vur_(m-.2, n, q, .050, son=3); [davul(m-.2+4*q*i, .060, 0) for i in range((n+3)//4)]; uultu(m-.4, e2-m+.8, .010, 6); atyuru(m-.3, e2-m+.3, .024, -.5, .2, 4*q/2); kan(R, m-.2, q, .078, 0, 4, p=.25); ezg(R, m-.2, q, .15, 0, 4, p=-.15, okt=-1); og = k('C01', 'oğlunu')-.1; yatak(KAS[:2]+[(GIT_U[0][0], (og+.72-m+.2)/q-4), (GIT_U[1][0], .72/q), (GIT_U[2][0], 1.9/q)], m-.2, q, .011, son=.8, atak=.4); ogul(rast(GITTI), og, .60, .078)
    # âdet: her kuralda bir nota yukarı; son nota sevgi ezgisinin ilk notasıdır
    kok(0); mekan(1.); x = k('C02', 'kılıcını'); z = k('C02', 'Sonra'); tanbur(0, e2+.1, .15, 0, 4.); tanbur(498, k('C02', 'elini')+.05, .15, -.1, 4.); kumas(x-.35, .8, .012); kilic_s(x+.55, .050, .1); hali_s(x+1.45, .036, .1); tanbur(702, x+1.5, .15, .1, 4.5); tanbur(906, z+.1, .15, .1, 4.); perde_(z+.5, 1.2, .022); oda(z, s1('C03')-z, .006)
    # el: önce yalnız babası çalar; Mustafa öpünce ikisi aynı ezgiyi birlikte söyler. Basın beş basamağı. Öbür el omzuna konunca ezgi üçüncü kaşığın sesinde durur
    mekan(1.1); y = s0('C03'); op = k('C03', 'Mustafa'); e1 = s1('C03'); kon = e1+4.5; t0 = k('C03', 'elini')-.1; q = (op-.1-t0)/4; q2 = .96; B2 = [(702, 2), (498, 1), (702, 1)]; t1 = t0+4*q; t2 = t1+4*q2; baba(CB[:4], t0, q, .072, -.1, son=.25); baba(B2+[(386, 4.6)], t1, q2, .072, -.15, son=1.4); ogul(B2+[(386, 4.6)], t1, q2, .078, .15, son=1.4)
    yatak([((-1404, -702, 204, 498), 3*q), ((-1494, -702, 0, 498), q), ((-1698, -814, 0, 386), 2*q2), ((-1902, -702, 0, 498), 2*q2), ((-2014, -498, 0, 386), 4.6*q2)], t0, 1., .020, son=2.2, atak=1.4, e=lambda v: .55+.45*min(1, v*2)); [ud(c, t, .105, .2*(-1)**i, 2.2) for i, (c, t) in enumerate(((0, t1), (-702, t1+2*q2), (-814, t2), (0, t2+q2)))]
    kumas(k('C03', 'Babası')+.2, .8, .010, -.1); kumas(op-.2, .7, .010, .1); kumas(kon-.5, .5, .010, .1); [ud(c, kon+.06*i, .11, -.2+.2*i, 3.2) for i, c in enumerate((0, 386, 702))]
    [kanun(c, k('C04', 'Yıllardır')+.1+.82*i, .052, -.2+.2*i, 3.) for i, c in enumerate(U3)]
    # iki at aynı adımla: yolun dört notası, aydınlık. Sonra biri durur, öbürü gider; do'ya dönülür
    x = s0('C05'); z = k('C05', 'Sonra'); be = k('C05', 'beklemeye'); q = .29; mekan(1.15); [atyuru(x-.9, z-x+.7, .022, p, p, 4*q) for p in (-.25, .25)]; yolcu(x-.9, z-x+.6, q, .060, ((0, 702, 1200, 702), (-702, 498, 906, 498))); baba(rast([(498, 1), (702, 1.6)]), x+.3, .60, .046); ogul(rast([(996, 1), (702, 1.6)]), x+.3, .60, .050)
    kok(DO_); mekan(1.5); atyuru(z, 6.2, .028, .2, .9, 1.16, e=lambda v: (1-v)**.9); yel(z-.2, 7, .028, 12); ogulp([(498, 1), (294, 1), (150, 1.5), (0, 2.6)], k('C05', 'Mustafa')-.1, .74, .066, 0, son=.9); ud(0, be+.25, .15, 0, 4., okt=-2)
def d():
    """Bir kış önce: babasının korkusu. Haber, iki gölge, tahttan inen dede, kambur oğul, kaşıklar."""
    k = kel; kok(0); mekan(1.4); x = s0('D07'); K = x-3.4; ha = k('D07', 'haber'); u = k('D07', 'Asker')
    yel(K-.8, s0('D08')-K+.6, .034, 15, .2); [adim_kar(K-.2+.24*i, .008*min(1, .4+i/6)*min(1, (20-i)/9), rg.uniform(-.8, .8)) for i in range(20)]; sinsi_(K-.1, s0('D08')-.45, .31, .128, .15, 0, lambda v: .40+.60*min(1, v*1.5)); [kudum(K-.1+.31*(8*i+j), .050*min(1, .5+.25*i)*w, k_, -.1) for i in range(5) for j, w, k_ in ((0, 1, 'd'), (3, .45, 't'), (6, .62, 'd')) if K-.1+.31*(8*i+j) < s0('D08')-.5]; ud(-204, x-.05, .15, -.1, okt=-1); ud(-498, k('D07', 'Paşa')+.1, .14, .1, okt=-1); damla(ha-.05, .050); titrer(-1200, ha+.1, u-ha+.5, .022, 0, .9, .8, 7.); ud(0, ha+.05, .16, 0, 4., okt=-2); kanat_s(u-.3, 1.7, .007, -.2, 6); ogulp([(498, 1), (294, 2)], u+.1, .62, .040, .6)
    # 'Hâşâ': babasının ilk sözü aydınlıktır. 'Benim Mustafa'm böyle bir şey yapmaz': ezgi basını bulur
    mekan(1.); h = k('D08', 'Hâşâ'); be = k('D08', 'Benim'); ya = k('D08', 'yapmaz'); kumas(h-.35, .4, .012); [tanbur(c, h+.05+.03*i, .17, -.2+.2*i, 5) for i, c in enumerate((0, 386, 702))]; q = (ya-be+.1)/3; baba(rast(YAPMAZ), be-.05, q, .084, -.05, son=.9); yatak([((-1200, -498, 0, 386), 1), ((-1404, -702, 204, 498), 1), ((-1698, -498, 0, 386), 1), ((-1902, -702, 0, 498), 3)], be-.05, q, .014, son=1.2, atak=.3)
    # iki gölge, iki mum: ince yaylı paşanın cümlesine bir daha başlar; parmaklar fitili sıkar. Sonra hiçbir şey
    mekan(1.5); x = s0('D14'); sv = k('D14', 'severdi')+.12; mum_c(x-.8, sv-x+.8, .008); ibr([(150, 1), (294, 1), (150, 1.4)], x-.1, (sv+.06-x)/3.3, .056, .3, son=.05); uygu((-1200, -498, 0, 294), x-.3, sv-x+.3, .009, .8, .1); sinsi_(x-.55, sv-.05, .31, .070, -.35, 0); sondur(sv+.02, .045, .2)
    # haber yayılır; asker Mustafa'ya koşar: do'da canlı bir davul, sofranın ezgisi koşarak. Sonra babasının verdiği dört notayı ordu ona verir
    kok(DO_); mekan(1.1); x = s0('D02'); as_ = k('D02', 'Askerin'); w = s0('D03'); [mir(x+1.2+.9*i, 1.3, .010, p, 120+8*i, 50+i, True) for i, p in enumerate((-.6, .5, -.1))]; [ud((0, 0, -204, 0)[i], x+.1+1.1*i, .12, -.1, 1.6, okt=-2) for i in range(4)]; uultu(as_-.6, w-as_+1.2, .015, 9); [adim_kar(as_-.5+.22*i, .018*min(1, .35+i/10), rg.uniform(-.8, .6)) for i in range(int((w-as_+.3)/.22))]
    q = .46; n = int((w-as_)/q); vur_(as_-.1, n, q, .066, 'dtdt', son=2); [bendir(as_-.1+4*q*i, .026, .1) for i in range((n+3)//4)]; ezg(R_, as_-.1, q, .14, 0, 12, p=-.15); kan(R_, as_-.1, q, .080, 0, 12, p=.25); yatak(KAS[:6], as_-.1, q, .011, son=.5, atak=.3)
    mekan(1.); ek = k('D03', 'eli'); ogul(OPUS[:3]+[(386, 2.)], ek-.25, .62, .074, .1, son=.8); yatak([((-1698, -814, 0, 386), 2), ((-1902, -702, 0, 498), 2), ((-2014, -498, 0, 386), 2)], ek-.25, .62, .011, son=.9, atak=.5); el_ = k('D03', 'Elini'); kok(0); mekan(1.5); baba([(0, 1.5), (150, 2.4)], el_+.1, .70, .046, -.5, son=.9)
    # yemek, altın: sofranın dokusu bir de askere
    kok(DO_); mekan(.85); z = s0('D04'); q = k('D04', 'birer'); mum_c(z-.5, 3, .008); sofra_(z-.15, .50, 8, .060, 'DG', p=.15, e=lambda v: 1-.5*v**2); [kudum(z-.15+.5*i, (.030, .014, .022, .014)[i % 4], 'dttt'[i % 4]) for i in range(8)]; [kasik_s(z+d_, .016, p, 1.15) for d_, p in ((.25, -.4), (1.0, .3))]; D4 = (s1('D04')+.9-q+.25)/2; [(altin_s(q-.25+D4*(i+.34), .050, .1), hali_s(q-.25+D4*(i+.60), .018, .1)) for i in range(2)]; ogulp([(498, 1), (702, 2)], s1('D04')+.1, .6, .044, .3)
    # tahtı istiyor muydu: soru çıplak. 'Babamdan' deyince re
    mekan(1.1); x = s0('D06'); y = k('D06', 'Taht,'); bm = k('D06', 'babamdan'); tanbur(498, k('D06', 'İstiyordu')+.05, .17, 0, 5); kalem_s(k('D06', 'bir mektubunda')-.1, 2., .008); kok(0); ogulp(rast([(702, 1.2), (498, .8), (386, 2.6)]), y-.05, .72, .068, son=.9); baba([(0, 3)], bm, .7, .034, -.4, son=.9); ud(0, k('D06', 'sonra')+.1, .15, 0, 4., okt=-2)
    # hasta; duvarda gölge oyunu: tahttan inen dede. Davullar sıklaşır, teller aşağı koşar, boş kalan yere yeni bir gölge doğrulur: kendi oğlu
    mekan(1.5); x = s0('D09'); yv, ak, ti, e = k('D09', 'Yavuz'), k('D09', 'askerle'), k('D09', 'tahttan'), s1('D09'); yel(x-.6, 5., .022, 16); baba([(294, 1.5), (150, 1), (0, 1.8)], k('D09', 'hastaydı')+.5, .62, .050); [nefes_s(k('D09', 'hasta')+d_, .016, -.1, .42) for d_ in (.02, .50)]; ud(-204, k('D09', 'başına')+.1, .14, 0, okt=-1)
    davul(k('D09', 'Babası')+.1, .045, -.2); davul(yv+.05, .060, 0); titrer(-1200, yv, ti-yv+.1, .026, 0, 1.2, .15, 9.); uygu((-2400, -1200, -498, 294), yv-.1, ti-yv+.2, .013, 1.4, .2); hizlan(ak-.1, ti-ak, 11, .060, .2, .72); sinsi_(k('D09', 'Babası')-.1, ti-.15, .31, .105, .1, 0, lambda v: .35+.65*v); davul(ti+.02, .070, 0); [(ud(c, ti+.08+.11*i, .17-.008*i, .1-.12*i, 2.4 if c == 0 else .5), tanbur(c, ti+.08+.11*i, .12-.006*i, .1-.12*i, 2.4 if c == 0 else .5)) for i, c in enumerate((996, 792, 702, 498, 294, 150, 0))]; hali_s(ti+.95, .040, -.3)
    ogulp([(498, 1.2), (702, 1.2), (996, 3.)], e+.35, .68, .050, .4, son=1.); uygu(KARA, e+.6, 2.2, .012, 1.2, 1.2)                          # oğlunun gidiş ezgisi, karanlık bir uyguda: korku
    # kambur oğul şaka eder: kanun, kuru ve hafif. Babanın iç çekişi bir yay sesi. Sonra korku, oğlunun gidiş ezgisiyle sayılır
    mekan(.7); x = s0('D16'); i_ = k('D16', 'Babası içini'); m = k('D16', 'Mustafa'); hp = k('D16', 'hepinizin'); mum_c(x-.6, s1('D16')-x+.6, .008); ud(0, x+.1, .13, 0, okt=-2); ud(-204, k('D16', 'yeni')+.1, .12, 0, okt=-1); CHG = rast([(498, 1), (702, 1), (498, 1), (386, 2)]); kan(CHG, k('D16', 'Benden')-.1, .36, .056, p=.3, yum=.45); kan(rast([(702, 1), (792, 1), (702, 2)]), k('D16', 'Bana'), .36, .050, p=.3, yum=.45)
    mekan(1.3); baba([(498, .7), (294, 1.5), (150, 1.2)], i_+.05, .56, .062, -.2, son=.7); uygu((-2400, -1200, -498, 294), m-.2, hp-m, .009, 1., .7); uygu(KARA, hp-.2, 2.2, .013, .8, 1.3); baba([(498, 1.3), (702, 1.3), (996, 3)], m+.1, (s1('D16')-m)/5., .056, -.1, son=.8); kumas(hp-.2, .9, .010, .1)
    # dört kaşık: biri kalkar, notası çınlar; ötekiler sırayla yüzüstü kapanır, notaları kısık
    mekan(.9); x = s0('D17'); t1, t2 = k('D17', 'tahta'), k('D17', 'ötekiler'); kasik_s(t1+.05, .045, .2, 1.1); tanbur(702, t1+.15, .18, .2, 5); tanbur(1200, t1+.95, .10, .2, 5); [(hali_s(t2+.42*j+.34, .046, (-.5, 0, .5)[j]), ud((498, 386, 294)[j], t2+.42*j+.34, .085, (-.5, 0, .5)[j], .35)) for j in range(3)]; oda(t2+1.5, s0('D11')-t2-1., .007)
    # gözler kapanır, o baba oluruz. Bir kulakta Mustafa'nın soluğu, öbüründe korku; sonra ikisi bir arada
    x = s0('D11'); gz = k('D11', 'yerine')+.05; k1, k2, ik = k('D11', 'Bir yanın'), k('D11', 'öbür yanın'), k('D11', 'İkisi'); mekan(.45); oda(gz+.14, s1('D11')-gz+.3, .008); ogul(rast([(498, 1), (702, 1), (996, 2.2)]), k1, .54, .070, .80, son=.5); titrer(-1200, k2, ik-k2+.2, .026, -.80, .4, .5, 8., .3); kan(CHG, k2+.35, .42, .044, p=-.75, yum=.45); ogul([(702, 2.2)], ik, .7, .056, .8, son=.7); kanun(386, ik+.05, .060, -.75, 3., yum=.35)
    # sahte mektup: kanun Mustafa'nın gidiş ezgisini taklit eder, son notası yanlıştır
    mekan(1.); x = s0('D12'); m1, m2 = k('D12', 'ağzından'), k('D12', 'Sahte'); ud(0, x-.3, .14, 0, okt=-2); kagit_s(x-.5, .7, .010, .3); kalem_s(m1-.1, m2-m1-.3, .010, .25); sinsi_(x-.1, m2-.1, .31, .085, .25, 0); kan([(498, 1.2), (702, 1.2), (1050, 2.6)], m1, .70, .064, p=.35, yum=.25); ud(-102, k('D12', 'Düşmanla')+.1, .15, .1, okt=-1); kan([(498, 1.2), (702, 1.2), (1050, 2.6)], m2+.1, .52, .050, p=.35)
def l2():
    """Gecenin babası: müftüye sorulan soru, eski ağıt, yazılan kelime."""
    k = kel; kok(0); mekan(1.1); x = s0('D13'); ad = k('D13', 'Ama oğlunun'); e = s1('D13'); mum_c(x-.8, s1('D18')-x+1, .006); kalem_s(x-.3, 2.2, .008, -.1); ud(0, x-.1, .15, 0, 6., okt=-2); baba([(294, 1), (400, 1.6)], ad, .74, .054, -.1, son=.6)
    # masal: kanunda seyrek, yumuşak bir kaç nota. 'Canına kastetse'de perde kararır, sonuna varmadan durur; 'Ölüm' sessizliğe düşer
    mekan(.95); q0 = s0('D23'); cn, cv, ol = (k('D23', s) for s in ('canına', 'Cevap', 'Ölüm')); O = .37; M_ = rast([(0, 1), (294, 1), (498, 2), (702, 1), (498, 2), (294, 1), (498, 2), (294, 1), (150, 3)]); t = q0+.1; i = 0
    while t < cn-.45: kanun(M_[i % 9][0], t, .050, .2, 2.4, yum=.5); t += M_[i % 9][1]*O; i += 1
    [kanun(c, cn+.05+.62*i, .046-.006*i, .2, 2.8, yum=.5) for i, c in enumerate((400, 294, 150))]; kalem_s(cv-.1, max(.4, ol-cv-.3), .010, .2)
    # 'Ben kul mul bilmem': sofradaki ezgi, ağır. 'Babasının sorusunda': babası aynı cümleyi aşağıdan bitirir
    mekan(1.1); x = s0('D24'); kan(rast(KUL), x+.1, .50, .084, p=-.2); bb = k('D24', 'babasının'); baba([(498, 1), (294, 1), (150, 1), (0, 2.4)], bb, .66, .056, -.1, son=.9)
    # eski ağıt: saba ilk kez burada, ölen öbür oğlu için; altında iki pes yay
    mekan(1.5); x = s0('D22'); ar = k('D22', 'ona ağıt'); baba(SABA[:7], x-.9, .80, .070, -.1, son=.9); yatak([((-1200, -498, 0), 4), ((-1200, -906, 0), 3), ((-1200, -498, 0), 3)], x-.9, .80, .009, son=1.4); kalem_s(ar-1.05, 2.45, .009, .15); kan([(400, 1.5), (294, .5), (150, 3)], k('D22', 'ağıt'), .6, .052, p=.2)
    # aynı iki nota iki kez: altında aydınlık, sonra karanlık. Üçüncüsü yazılır; hiçbir saz yorum yapmaz
    mekan(1.1); x = s0('D18'); kl, oz, ol, g2 = k('D18', 'kelimeyi'), k('D18', 'Özleyen'), k('D18', 'öldürecek'), k('D18', 'Gel'); ud(0, x+.1, .13, 0, okt=-2); ud(498, kl+.1, .11, .1); gel_(oz, .50, .062, OZLEM, .013, 1.3, -.4, .3); gel_(ol, .50, .062, KARA, .015, 1.8, .4, .5); kalem_s(g2-.75, 1.1, .013); tanbur(702, g2+.08, .19, 0, 5); tanbur(996, g2+.58, .15, 0, 6)
def e():
    k = kel; R = rast(KASIK); kok(DO_); mekan(1.3); x = s0('E01'); g = k('E01', 'Gel'); a0, T5 = x-2.8, (g-.9)-(x-2.8)
    # kapalı kapının önünden beş yıl geçer: her yıla bir tel, biraz daha pes; baharda kuş, yazın böcek, güzün yel
    [(tanbur((702, 498, 294, 150, 0)[i], a0+T5*i/5+.08, .17, -.2+.1*i, 5), yel(a0+T5*(i+.28)/5, T5*.16+.8, .034, 21+i, .4)) for i in range(5)]; [saka(a0+T5*i/5+.15, .008, (-.5, .5)[i % 2], 60+i) for i in range(4)]; [cirpi(a0+T5*(i+.2)/5, .9, .004) for i in range(5)]
    # 'Gel': kapı açılır, ama uygunun ortası boştur. Ulak çıkar gider; sefer davulu
    kok(0); acil(g-.1, 1.1, .012); gel_(g, .60, .080, BOS, .013, 1.9, -.1, son=.8); dortnal(g+.35, 1.9, .060, -.7, .8); kumas(g+.4, .8, .012); se = k('E01', 'Sefere'); vur_(se, int((s0('E02')-se-.2)/.56), .56, .030, son=3); davul(se, .050); davul(se+4*.56, .040); uultu(se-.2, s0('E02')-se, .008, 17); ogul(rast(GITTI), k('E01', 'yanında')-.3, .62, .062, son=.6)
    # mektubun kenarındaki el: bir yaz önceki ezgi; babası başlar, o tamamlar, basın iki basamağı
    mekan(1.); x = s0('E02'); ba = k('E02', 'babası'); kagit_s(x-.5, .7, .011); q = .60; baba(rast(CEVAP[:4]), ba-.35, q, .064, -.15, son=.3); ogul(rast([(702, 2.6)]), ba-.35+4*q, q, .060, .15, son=.9); yatak(CEV[:2]+[(CEV[2][0], 2.6)], ba-.35, q, .011, son=1.)
    # annesi: iki kez kâsenin üstüne kapanan el, aynı mırıltı, ikincisi daha koyu; üçüncüde mırıltı bileği tutar
    kok(DO_); mekan(.75); x = s0('E03'); bk = k('E03', 'Bu kez'); m = lerp_(x, bk, .42); gi = k('E03', 'gitme'); a_, k_ = x-.45, bk-.35; buh = ((a_, m), (m, k_)); [(kumas(u+.30*(v-u), .4, .011, -.1), cek_(u+.55*(v-u), .45*(v-u), .030, -.2), kasik_s(u+.24*(v-u), .014, .2, .9)) for u, v in buh]; ninni(rast([(294, 1), (150, .6), (0, 1.5)]), a_+.5, .62, .062, -.3, son=.4); ninni([(294, 1), (150, .6), (0, 1.5)], m+.25, .62, .062, -.3, son=.4); kagit_s(k_-.05, .6, .010, .2); ninni([(400, .8), (294, 2.8)], gi-.1, .72, .072, -.3, son=1.); kumas(gi, .35, .014, .1); tanbur(150, gi+.06, .13, 0, 2.4)
    # dostlar fısıldar. 'Babam': re; çocukken 'kul mul bilmem' dediği ezgi, bu kez aşağı iner. Annesinin iki notası karşılık verir
    x = s0('E04'); bm = k('E04', 'Babam'); mir(x-.2, 1.9, .014, .5, 120, 3, True); mir(x+.6, 1.6, .010, -.6, 132, 8, True); kok(0); mekan(1.05); ogul(rast([(702, 1), (498, 1), (294, 2), (498, .5), (294, 2.6)]), bm-.05, .48, .078, .1, son=.9); yatak([(tuple(c+1200 if c < -1500 else c for c in ch), w) for ch, w in BABAM], bm-.05, .48, .010, son=.9, atak=.4); tanbur(0, s1('E04')-.1, .14, 0, 1.6); kok(DO_); ninni([(498, 1.2), (294, 2)], s1('E04')+.15, .62, .052, -.3)
    # at taşa yanaşmaz: yolun dört notası iki kez kurulur, iki kez ortasından kesilir; ikincisi yarım ses yukarıda
    mekan(1.2, 1.); x = s0('E05'); y1, k2, y2 = k('E05', 'yanaşmadı')-.42, k('E05', 'Başka')-.55, k('E05', 'o da')+.16; at1 = k('E05', 'Atını')-.75; cirpi(x-1, 10, .004); yolcu(x+.1, y1-x-.15, .29, .060, ((0, 702, 1200, 702), (-204, 498, 996, 498)), e=lambda v: .6+.4*v); atyuru(at1, y1-at1-.1, .026, .8, .2); [nal_kar(y1+d_, .026, .2) for d_ in (0, .15, .42)]; at_nefes(y1+.35, .024, .2); [nal_kar(y1+.95+d_, g_, .25) for d_, g_ in ((0, .012), (.31, .016), (.52, .009))]; kumas(y1+.05, .4, .012, .2); titrer(-1200, x+.2, y1-x+.3, .014, 0, 2.4, .25, 6.5)
    kok(DO_+1); yolcu(k2, y2-k2-.15, .27, .066, ((0, 702, 1200, 702),), e=lambda v: .6+.4*v); atyuru(k2, y2-k2-.1, .028, .8, .2); [nal_kar(y2+d_, .028, .2) for d_ in (0, .13, .40)]; at_nefes(y2+.40, .024, .2); kumas(y2+.05, .4, .012, .2); titrer(-1200, k2-.1, y2-k2+.4, .020, 0, 1.2, .3, 7.5)
    # üzengi; gider
    kok(DO_); mekan(1.2); x = s0('E07'); w = k('E07', 'atına')+.35; at_nefes(x+.1, .012, .1); ogul([(498, 1), (702, 1.4), (498, 2.)], x-.1, .68, .066, son=.8); gicir(w-.25, .35, .009, 0, 300, .1); kumas(w-.1, .5, .011, .1); kt = s1('E08')+1.4; atyuru(w+.55, kt-w-.6, .034, 0, .8, e=lambda v: (1-v)**1.1+.06)
    # arkada kalan iki kişi: annesinin mırıltısı; atlı gözden silinirken çocuğun tahta atı aynı adımla devam eder, atların ezgisini çocuk kendi ağzıyla mırıldanır
    mekan(.95); x = s0('E08'); ninni(KASIK[:8]+[(0, 1.6)], x-.3, .66, .082, -.3, son=1.); O = .185; t0 = kt+.3; gs = s0('F01')-.75; ninni(OYUN[:9], t0, O, .050, .3, son=.25); [hali_s(t0+O*(9*i+v), .030*w_, .3) for i in range(3) for v, w_ in ((0, 1.), (2, .6), (4, .8), (6, .7)) if t0+O*(9*i+v) < gs]
def f():
    k = kel; kok(SOL); mekan(1.1); x = s0('F01'); si = k('F01', 'Sıra'); dd = (si-x+.65)/2; uultu(x-.8, 6, .008, 31); [(kumas(x-.8+dd*(j+.24), .5, .012, .1), tanbur(U3[j], x-.8+dd*(j+.24)+.12, .16, -.2+.2*j, 4.5 if j == 0 else 1.6)) for j in range(2)]; tanbur(386, si+.1, .20, .2, 6)             # iki kardeş, iki kaşığın sesi; sıra üçüncüde
    # ovada akşam, iki ışık: sağda onun udu, solda uzaktan babasının yayı; arası bir dörtlü
    mekan(1.5, 1.1); x = s0('F02'); o = k('F03', 'bir ok')+.42; ca = k('F02', 'babasının'); yr = k('F02', 'yürüyüşlük'); cirpi(x-.6, o-x-.6, .006); yel(x-.8, o-x-.2, .022, 33); uultu(x+.4, 6.5, .005, 32); udk(KASIK, x+.1, .66, .15, 0, 6, p=.30); kok(0); baba([(702, 1.2), (498, .8), (702, 2.8)], ca-.1, .74, .050, -.65, son=.9); kok(SOL); ogulp([(294, 1), (498, 2.6)], yr-.1, .74, .054, .55, son=.9)
    # ok: açılıştaki ses, aynı teller, re. Ondan hemen önce böcekler susar
    kok(0); mekan(1.); oksap(o-.02, .150, .2); ud(0, o+.01, .16, 0, 4., okt=-2); kumas(o+.12, .6, .010, .2); kagit_s(k('F03', 'kâğıdı')-.25, .9, .008); tanbur(150, k('F03', 'gitme')+.04, .20, 0, 5); tanbur(0, k('F03', 'öldürtecek')+.05, .20, 0, 6)
    # sofrada ikinci yere başka biri oturur: doku udda, pes, kapalı. Duvarda iki gölge aynı notadan başlar, biri iner biri çıkar: arası açılır
    kok(SOL-12); mekan(.95); x = s0('F12'); r = k('F12', 'Rüstem'); g = k('F12', 'Gitmesin'); mk_ = k('F12', 'Mustafa'); sinsi_(x-.6, mk_-.1, .31, .115, .25, 0); uygu((0, 498, 702), x-.6, mk_-x+.2, .008, 1.6, .5); kasik_s(r+.35, .032, .35, .85); ud(0, k('F12', 'oyunu')+.05, .15, 0, okt=-1); kok(SOL); mekan(1.4); q = .66; baba([(498, 1), (294, 1), (150, 1.5), (0, 2.8)], g-.1, q, .058, -.45, son=.9); ogulp([(498, 1), (702, 1), (792, 1.5), (996, 2.8)], g-.1, q, .056, .45, son=.9)
def l():
    """Mustafa'nın gecesi: iki kâğıt, iki kelime. Sonra ovanın öbür ışığı."""
    k = kel; kok(SOL); mekan(1.2, 1.); x = s0('F14'); el_, g1, g2 = k('F14', 'Elinde'), k('F14', 'Gitme'), k('F14', 'Gel'); son = s0('D21')+1.; cirpi(x-1.4, son-x, .005); mum_c(x-.5, s0('D20')-x-.8, .007); ud(0, x-.1, .17, 0, 4., okt=-2); [kagit_s(t, .45, .007, p) for t, p in ((el_-.5, -.2), (el_-.2, .2))]; ud(498, el_+.1, .12, -.3); ud(702, k('F14', 'iki')+.1, .12, .3)
    kok(0); tanbur(150, g1+.04, .18, -.2, 5); tanbur(0, g1+.62, .15, -.2, 5); gel_(g2, .58, .074, None, son=.9); ud(0, g2+.9, .12, 0, 4., okt=-2)
    kok(SOL); x = s0('F17'); kt, ks = k('F17', 'katladı'), k('F17', 'kesesine'); kagit_s(kt-.4, .55, .008); kumas(ks, .6, .013, .1); ud(150, x+.1, .13, 0); ud(0, ks+.5, .14, 0, 4.)
    # iki çadır arası, uyuyan ordugâhın üstünden: sağda oğlunun soluğu geride kalır, solda babasının sesi yaklaşır; sol'den re'ye
    mekan(1.5, 1.1); x = s0('D20'); bb = k('D20', 'Babasının'); d1 = s0('D21'); yel(x-1.2, d1-x+1, .022, 34); at_nefes(x+1.2, .007, .6); ogulp([(498, 1.5), (294, 1.5), (150, 2.2)], x-.8, .66, .056, .6, son=.9); kok(0); E_ = [(702, 1.5), (792, .5), (702, 1), (498, 1), (294, 1.5), (498, .5), (294, 2.2)]; baba(E_, bb-.1, uyq([(0, 8.2)], bb-.1, d1-.3, 0, 99, .5, .9), .066, -.40, son=.8)
    # yeni kaşık getirten baba: sevgi ezgisi üç basamak; 'bu geceye' deyince aynı notalar kararır, soru çıplak kalır
    mekan(1.); x = s0('D21'); yn, gc = k('D21', 'kaşık'), k('D21', 'bu geceye'); mum_c(x-.9, s0('D07')-3.6-x+1., .008); q = uyq(CEVAP, x-.1, gc-.05, 0, 5, .45, .75); baba(rast(CEVAP[:5]), x-.1, q, .066, -.15, son=.3); yatak(CEV[:3], x-.1, q, .012, son=.5); kasik_s(yn+.30, .040, .2, 1.05); kanun(386, yn+.45, .070, .2, 3.); mekan(1.4); baba([(498, 1), (294, 1), (150, 2.4)], gc+.1, .66, .052, -.15, son=.8); uygu((-2400, -1200, -498, 294), gc+.1, 1.2, .010, .5, .9)
    # bir gece sonra, o kelimeye bir daha bakar: aynı iki nota. Arkasından bir uygu belirir: aynı kelimenin karanlığı
    kok(SOL); mekan(1.2, 1.); x = s0('F15'); gl, ar, v = k('F15', 'Gel'), k('F15', 'Arkasında'), s0('D25'); cirpi(x-1., v-x-.6, .005); mum_c(x-.8, v-x, .006); ud(0, x-.1, .14, .2, okt=-2); ogulp([(498, 1.5), (294, 2)], k('F15', 'belki')-.1, .7, .044, .4); kok(0); gel_(gl, .56, .066, None, son=.5); mekan(1.5); gel_(v-1.15, .50, .060, KARA, .018, 1.9, 0, 1.1); kalem_s(v-1.2, 1.6, .010); ud(-204, v+.06, .17, 0, 4., okt=-2)
def m2():
    """Mustafa'nın gecesi, ikinci yarı: yalvaranlar, üç yol, uyuyan çocuk, iki yüz, iki çadır."""
    k = kel; kok(SOL-12); mekan(1.1, 1.); x = s0('F04'); h = s0('F10'); oc = k('F04', 'O çadıra'); cirpi(x-1.2, s0('F05')-x+.8, .004); mum_c(x-.8, s0('F05')-x, .007); [mir(x+t, s, .008, p, f0, 3+j, True) for j, (t, s, p, f0) in enumerate(((3.0, 1.8, -.6, 120), (7.4, 2.0, -.5, 125)))]
    # yalvaran adamlar: aynı pes telin üstünde, her cümlede yarım perde yükselen iki nota
    ya = k('F04', 'yalvarıyordu'); titrer(0, ya-.3, oc-ya+.6, .020, 0, 1.6, .3, 7.); [ud(c, t, .110, -.2, 2.2, okt=0) for c, t in ((0, x+.1), (150, ya+.1), (294, k('F04', 'Babanla')+.1), (400, k('F04', 'at üstünde')+.1))]; ud(0, oc+.1, .17, 0, 4., okt=-1)
    kok(0); mekan(1.2); bb = k('F10', 'babama'); ogul(rast([(498, 1), (702, 2.2)]), h+.2, .64, .066, .1, son=.6); ogul(rast([(702, 1), (498, 1), (294, 2.8)]), bb-.1, .62, .066, .1, son=.9); yatak(BABAM, bb-.1, .62, .011, son=1., atak=.4)
    # üç yol. Kaçış: dörtnal, yel; 'Ama'da at uzaklaşır, arkada fısıltı kalır
    kok(SOL); mekan(1.3, 1.); kc, ck, x6, e5 = k('F05', 'kaçmayı'), k('F05', 'Ama'), s0('F06'), s1('F05'); dortnal(kc-.2, ck-kc+1.6, .038, .0, -.9, e=lambda v: min(1, v*5)*(1-v)**.5); ulak_(kc-.2, ck-kc+.1, .066, -.3, (0, 0, -204, 0)); yel(kc-.4, ck-kc+2.4, .034, 35, .5); ogulp([(702, 1), (792, 1), (996, 1.4)], kc, .46, .050, -.3, son=.3); [mir(ck+.3+.8*i, 1.1, .009, (-.7, .7, 0)[i], 130, 40+i, True) for i in range(3)]; ud(-204, ck+.1, .14, 0, okt=-1)
    # taht: uğultu, davul, pes uygu; 'belki padişah bile olurdu'da yaylılar basamak basamak açılır, 'Ama'da söner
    kok(0); mekan(1.4, 1.1); ak, c1, c2, e8, x8 = k('F06', 'askeri'), k('F08', 'Ama'), k('F08', 'babasının')+.5, s1('F08'), s0('F08'); K3 = c2+.7; q = .54; n = int((c1-ak+.1)/q); uultu(ak-.2, c1-ak, .016, 36, .8); vur_(ak-.1, n, q, .046, 'dttt', .3, son=2); [davul(ak-.1+4*q*i, .080, .1) for i in range((n+2)//4)]; yv = k('F06', 'Yavuz')
    uygu((-2400, -1200, -498, 0), ak-.1, yv-ak, .010, .8, .5); d8 = (c1-.1-x8)/3; yatak([((-2400, -1200, -498, 294), (x8-yv)), ((-1902, -702, 0, 498), d8), ((-1698, -498, 204, 702), d8), ((-1494, -294, 386, 906), d8)], yv, 1., .019, son=.55, atak=.6, e=lambda v: .55+.45*v); ezg(R_, ak-.1, q, .13, 0, 4, p=.2); kan(R_, x8-.1, q, .070, 0, 5, p=.3)
    [(kumas(w, 1.1, .013, p), fis(w+.1, 1.1, .006, p, 260, 900)) for w, p in ((c1-.45, -.3), (c2, .3))]; ogulp([(498, 1), (294, 1), (150, 2)], c1+.3, .62, .062, .1, son=.4)
    # üçüncü yol: sofra. Doku, ezgi, babasının yayı; parmakları beze değince hepsi birden yok
    mekan(.8); r0 = K3+1.5; sofra_(K3, .52, int((r0-K3)/.52*2)/2, .072); kan(R_, K3, .52, .100, 0, 4, p=-.1); baba(rast([(498, 1.2), (702, 1.8)]), K3+.15, .50, .060, -.15, son=.10); saka(K3+.4, .009, .6, 71)
    # uyuyan oğlu: annesinin mırıltısı, bu kez onun için. 'Babasız' deyince yarıda kalır
    kok(DO_); mekan(.9); x = s0('F16'); bs = k('F16', 'babasız'); ninni(KASIK[:8], x-.6, uyq(KASIK, x-.6, bs-.1, 0, 8, .5, .8), .070, -.1, son=.5); nefes_s(x+1.2, .007, .3, 1.5); nefes_s(x+4., .006, .3, 1.5); ud(0, bs+.2, .12, 0, 4., okt=-2)
    # 'ya doğruysa': okun telleri; ince yaylı yine yarıda. Sonra yalnız onun soluğu: 'bu canı bana babam verdi', altında basın üç basamağı
    kok(0); mekan(1.2); x = s0('F11'); kg, ib, bi, cn, iv, oa = k('F11', 'kâğıt'), k('F11', 'İbrahim'), k('F11', 'biliyordu'), k('F11', 'Bu canı'), k('F11', 'İsterse'), k('F11', 'o alır'); mum_c(x-.8, s0('F19')-x, .006); tanbur(150, kg+.04, .18, 0, 5); tanbur(0, kg+.62, .16, 0, 6); ibr([(150, 1), (294, 1), (150, .9)], ib, (bi+.1-ib)/2.9, .048, .4, son=.05)
    q = .56; ogul(rast([(702, 1.5), (792, .5), (702, 1), (498, .9)]), cn-.15, q, .084, .05, son=.12); ogul([(386, 1), (498, 1), (204, 1), (0, 3)], cn-.15+4*q, q, .078, .05, son=1.1); yatak([((-1698, -498, 0, 386), 3), ((-1902, -702, 0, 498), 1), ((-2014, -498, 0, 386), 1), ((-1902, -702, 0, 498), 1), ((-1698, -498, -294, 204), 1), ((-1494, -814, 0, 386), 3)], cn-.15, q, .012, son=1.3, atak=.6)          # son uygu eve değil, yanına iner
    # iki yüz, aynı söz: önce sağdan, sonra soldan; aynı notalar, aynı uygular
    mekan(1.1); bb, bj = k('F09', 'Babam'), k('F09', 'Benim'); [(cal(rast(YAPMAZ), t-.05, q_, g_, p_, son=.7), yatak([((-1200, -498, 0, 386), 1), ((-1404, -702, 204, 498), 1), ((-1698, -498, 0, 386), 1), ((-1902, -702, 0, 498), 2.2)], t-.05, q_, .010, son=.8, atak=.3)) for cal, t, q_, g_, p_ in ((ogul, bb, .44, .082, .55), (baba, bj, .44, .080, -.55))]
    # iki çadır: KASIK'ın notalarını bölüşürler; biri birini çalar, öbürü ötekini. Oğlunun mumu sönünce onun notaları eksilir, ezgi delik deşik sürer
    mekan(1.5, 1.1); x = s0('F19'); so = s1('F19')+2.6; g = s0('G02')-2.7; E_ = rast(KASIK); q = (so-.15-x-.1)/sum(d_ for _, d_ in E_[:12]); cirpi(x-1, g-x-3, .004); mum_c(x-.5, so-x+.4, .005)
    def bolus(t0, oglu, qq, n):
        t = t0
        for i, (c, d_) in enumerate(E_[:n]):
            if i % 2 == 0 and oglu: ogul([(c, d_)], t, qq, .074, .60, son=.22); ud(c, t, .11, .60, 1.5)
            if i % 2 == 1: baba([(c, max(.8, d_))], t, qq, .072, -.60, son=.22); ud(c, t, .11, -.60, 1.5)
            t += d_*qq
        return t
    bolus(x+.1, True, q, 12); t = bolus(so+.25, False, .62, 8); baba([(0, 2.4)], t, .8, .044, -.5, son=1.2); e9 = s1('F19')
    [adim_kar(e9+.2+.40*i+rg.uniform(-.02, .02), .019*(1-.5*abs(i/6-.9)), .5+.03*i, .3) for i in range(6)]; [adim_kar(e9+6.4+.46*i+rg.uniform(-.02, .02), .014*(1-.2*i), .5+.08*i, .3) for i in range(4)]; yel(so, g-so+1.5, .020, 39); saka(g-1.6, .005, .5, 81); saka(g-.3, .007, -.5, 82)                             # nöbetçinin feneri
def g():
    k = kel; R = rast(KASIK); kok(0); mekan(.9); x = s0('G02'); mu = k('G02', 'Mustafa'); a = x-2.7
    # kaftan serilir, kese alınır. Ak: açılıştaki ezgi, bu kez altında uygusu var. Düğmeler; çadır sabaha açılır
    kumas(a-.05, 1.1, .018); saka(a+.9, .009, .6, 83); kese = a+2.0; kumas(kese+.3, .4, .009, .3); kagit_s(kese+.9, .3, .004, .3); ogul(rast(GITTI), mu-.15, .72, .092, .1, son=1.1); yatak(GIT_U, mu-.18, .72, .017, son=1.6, atak=1.); w0 = mu-.3; [(kumas(w0-.35+.59*i, .22, .010, .1), hali_s(w0-.10+.59*i, .010, .1)) for i in range(3)]; saka(w0+3.0, .012, -.5, 84); saka(w0+3.9, .010, .5, 85)
    # atlar yine önden: oyun havası, ağırlaşmış; aynı üç perde, re'ye
    mekan(1.1, 1.); x = s0('G01'); g4 = s0('G04'); v0 = x-.9; O = (g4-v0-.1)/27; atyuru(v0, g4-v0+.1, .032, -.3, .3, 4*O*1.5); [(kok(K_), aksak(v0+9*O*b_, 1, O*c_, .030), kan(OYUN, v0+9*O*b_, O*c_, .066, 4*i, 4*i+4, p=.2, yum=.3), tanbur(0, v0+9*O*b_, .115, -.2, 2.4)) for i, (K_, b_, c_) in enumerate(((DO_, 0., 1.03), (SOL, 1.03, .955), (0, 1.985, 1.015)))]; kok(0); saka(x+2.6, .011, .6, 86)
    # ordugâh: binlerce göz, yürüyüş. 'Aralarından': uğultu susar, sevgi ezgisi bütün yaylılarla başlar; ağaç açarken doruğa varır, son notadan önce kesilir
    mekan(1.4, 1.1); x = g4; ar = k('G04', 'Aralarında'); y = k('G04', 'Çiçek'); e = s1('G04'); gv = s0('G05')-.6; uultu(x-1.0, ar-x+1.6, .022, 41); uultu(ar, y-ar+.6, .008, 42); atyuru(x-.8, ar-x+.8, .038, -.1, .1, 1.24); q = .62; n_ = int((ar-x)/q); vur_(x-.1, n_, q, .056, 'dttt', son=1); [davul(x-.1+2*q*i, .098 if i % 2 == 0 else .052, (-.15, .15)[i % 2]) for i in range(int(round((y-3.1-x)/(2*q)))+1)]; [bendir(x-.1+4*q*i, .040, 0) for i in range(2)]; yatak([((-3600, -2400, -1200, -498), (x+.2-v0)/q), ((-3600, -2400, -702, 0), (y-2.9-x)/q)], v0, q, .019, son=1.6, atak=3.2, e=lambda v: .22+.78*v); ezg(R, x-.1, q, .15, 0, 6, p=-.1); baba(rast([(0, 2), (386, 1), (498, 1), (702, 2)]), x-.1, q, .056, -.2); uygu((-2400, -498, 0, 702), x-.1, 4*q, .011, .6, .8)
    T0 = y-.15-4*.70; C = rast(CEVAP); up = lambda v: .36+.64*np.sin(np.pi*min(1., .03+.62*v)); q = .70; E_ = C[:10]+[(C[10][0], 1.)]; yatak(CEV[:-2]+[((-1698, -498, 0, 386), 1)], T0, q, .030, son=.9, atak=1.3, e=up); yatak(HALE[:-1]+[((386, 702), 1)], T0, q, .008, son=.7, atak=1.6, e=up, parlak=1.0); ogul(E_, T0, q, .100, .08, son=.8, parlak=.72); baba(E_, T0, q, .070, -.15, son=.8); ezg(C, T0, q, .11, 0, 11, p=-.2)
    [kanun((702, 906, 1200, 1402, 1200, 906)[i % 6]-1200*(i % 12 > 5), T0+4*q+q/3*i, .036*np.sin(np.pi*(i+2)/21), -.5+.056*i, yum=.25) for i in range(18)]; [davul(T0+q*i, .090+.040*(i == 4), 0) for i in (4, 6, 8)]; uygu((-3600, -2400, -1200), T0+4*q-.35, 4.4*q, .020, .5, 1.); [kudum(T0+q*(4+.5*i), (.040, .016, .026, .016)[i % 4], 'dttt'[i % 4], .1) for i in range(13)]
    # dizgin el değiştirir; alnını atın alnına koyar
    mekan(1.1); x = s0('G05'); d_ = k('G05', 'dizgini'); uultu(x-.2, 4.4, .008, 43); yel(x-.4, s0('G07')-x-.2, .022, 45); ogulp(rast([(498, 1), (386, 2.2)]), d_-.1, .66, .060, .05, son=.9); [nal_kar(x-.1+d, .018) for d in (0, .3)]; gicir(d_+.5, .28, .007, .1, 300, .1); at_nefes(d_+1.2, .024, .1); at_nefes(d_+2.4, .016, .1)
    # üç çadır: her perdede dünyadan bir ses eksilir, oda küçülür; udun üç notası, KASIK'ın sonu. Perde, adım, kılıç kendi anlarında
    x6, x7, x8, x9 = s0('G06'), s0('G07'), s0('G08'), s0('G09'); kc = k('G06', 'Kılıcını')-.15; o1 = x7-1.35; o2 = o1+5.65; uultu(x6-.9, o1-x6+1.5, .009, 44); uultu(o1+.9, 4., .004, 45); mekan(.9); adim = [x6-.8+.5*j for j in range(5)]+[o1+.35+.5*j for j in range(int((k('G08', 'Bekle')-.6-o1-.3)/.5))]; [adim_tas(t, .021*(1-.02*j), .04*(-1)**j, .25) for j, t in enumerate(adim)]; ud(498, x6+.1, .17, 0, 3.6); ud(294, x7+.1, .17, 0, 3.6); ud(150, x8+.1, .17, 0, 3.6); kumas(kc, .5, .010, .1); kilic_s(kc+.85, .048, .2)
    perde_(o1, 1.3, .020, .1); perde_(o2, 1.3, .020, -.1); titrer(-1200, o1+.6, x9-o1-.9, .012, 0, 5., .5, 6.); oda(x6-.9, x8-x6+1., .007); oda(x8-.4, x9-x8+1., .010); kumas(k('G08', 'Bekle')-.3, .4, .010, .2)
    # son perde: yalnız oda ve re. 'Oturuyordu': tek pes tel; filmin son planında bir daha duyulacak
    mekan(1.5, .8); [adim_tas(x9-.8+.5*j, .020, 0, .2) for j in range(4)]; oda(x9, s1('G12')-x9+4.6, .011); tanbur(0, x9+.25, .17, 0, 7); tanbur(0, k('G10', 'Ben')-.2, .11, 0, 7, sert=.2); otur_(s1('G12')+.10)
    e_ = s1('G12'); perde_(e_+1.30, 1.3, .026, .1, 0); [adim_tas(e_+2.6+.55*j, .024*(1-.22*j), 0, .2) for j in range(4)]; perde_(e_+4.05, 1.1, .020)                     # perde düşer; sonra hiçbir ses yok
    # bekleyen at: yalnız dünya. Kuyruk, sinek, kuş, gerilen ip. Sonra yel kesilir, kuş kaçar; hiçbir ses kalmaz
    mekan(1., 1.); B, r0, r1 = BK, RZ0, RZ1; SK = bq(9.4); ova_(B-2.6, r0-B+2.8, .098, 51, 3.2, 1.); cirpi(B+.4, r0-B-.6, .007); uultu(B+.2, r0-B-3., .005, 52, .8); [kumas(t, .5, .012, -.5) for t in (bq(3.2), bq(9.0), bq(17.4))]; ari_s(bq(4.8), 5.2, .006, -.8, .1, 205); ari_s(bq(14.2), 3.0, .005, .0, -.7, 212); kanat_s(SK-.45, .45, .014, -.35, 14); [kus(t, g_, -.3, n) for t, g_, n in ((SK+.9, .012, 2), (SK+6.3, .013, 2))]; saka(bq(5.2), .007, .8, 91); gicir(bq(12.2), bq(16.8)-bq(12.2), .011, .35, 260, .2); at_nefes(bq(7.4), .013, -.3); at_nefes(bq(21.6), .018, -.2); kanat_s(r0+.02, .6, .018, -.2, 16)
    ova_(r1, s0('G14')-r1+3, .046, 53, 3.6, 2.5); ova_(s0('G14')-1, s0('G16')-.5-s0('G14')+1, .050, 54, 2.5, 1.2)                                                                                                 # yel döner, kuşlar dönmez
    x = s0('G13'); perde_(x-1.25, 1.0, .007, .3, .5); [adim_kar(x+.0+.42*j, .007, .3) for j in range(5)]; icin_(x+1.5, .019, .2); icin_(x+4.3, .012, .2)
    # seyis gelir, at yürür, durur, geriye bakar, yine yürür; ordugâh susar
    x = s0('G14'); y = k('G14', 'dizgininden'); pb = k('G14', 'babasının')-.1; [adim_kar(x-.7+.42*j+rg.uniform(-.05, .05), .018, .7-.1*j) for j in range(6)]; gicir(y-.1, .25, .006, .1, 300, .1); atyuru(y+.8, 2.6, .046, -.1, .2, 1.34); at_nefes(y+3.9, .016, .1); atyuru(pb, s0('G15')-pb+.4, .046, 0, .1, 1.30); uultu(pb-.6, 4.4, .007, 60, .8); [kumas(pb+.3+.9*i, .4, .010, rg.uniform(-.6, .6)) for i in range(5)]; uz = s0('G15')+1.35; atyuru(s0('G15')+.4, uz-s0('G15')-.4, .036, .1, .2, 1.32); mekan(2.6); atyuru(uz, s0('G16')-uz-.2, .012, .2, .5, 1.32)          # geniş plan: nal uzakta kalır
    # üç at başını çevirir: atların ezgisi, saba perdede, parmak parmak; yarıda durur
    mekan(1.9, 1.1); x = s0('G16'); z = k('G16', 'bir at'); atyuru(x-.6, z-x+1.0, .032, -.5, .2, 1.3); [ud(c, z+.55+.55*i, .13-.01*i, -.3+.2*i, 3.6 if i == 3 else .95) for i, c in enumerate((0, 150, 294, 400))]; at_nefes(z+2.7, .014, .4)
def otur_(t): tanbur(0, t, .085, 0, 5.5, sert=.15, okt=-2); ud(0, t+.03, .040, 0, 5., okt=-2)
def h():
    """Ordunun akşamı, şairin iki satırı, geri verilen mühür, öbür oğlu. Mustafa'nın sazı artık yok; müzik saba, oda büyük ve boş."""
    k = kel; kok(0); mekan(1.9, 1.1); x = s0('H01'); yel(x-2.0, s0('H02')-x+3, .034, 71, -.2); mum_c(x-1, s0('H02')-x+1, .010); uultu(x-1.6, 5.2, .016, 73, .75); [(kasik_s if j % 3 == 0 else hali_s)(x-.5+t_, g_, p_) for j, (t_, g_, p_) in enumerate(((.0, .024, -.6), (.42, .030, .5), (.75, .022, .1), (1.3, .020, .7), (1.62, .026, -.35), (2.05, .020, -.8), (2.7, .018, .3), (2.95, .016, -.1), (3.7, .012, .6)))]; x = s0('H02'); md, y, z = k('H02', 'Meded'), k('H02', 'Bu cihanın'), k('H02', 'yıkıldı')
    # şairin iki satırı: ud saba çalar; 'yıkıldı'da iki pes yay aşağı kayar; altında bütün yaylılar ağır ağır yükselir, orada çöker
    kalem_s(x-.2, 2.4, .010, .2); yatak([((-1200, -498, 0, 294), 1), ((-1200, -906, 0, 294), 1)], md-.3, (z-md+.3)/2, .016, son=.3, atak=1.6, e=lambda v: .35+.65*v); yatak([((-2604, -1404, -204, 498), 1)], z, 2.6, .016, son=1.6, atak=.15, e=lambda v: 1-.5*v); davul(z+.03, .075); davul(z+.75, .040); udk(SABA[:6], md-.05, uyq(SABA, md, z-.1, 0, 6, .42, .8), .15, p=-.1); kemence([(0, .8), (-204, 2.6)], z+.05, .9, .050, -.35, okt=-1, son=1.2); kemence([(294, .8), (150, 2.6)], z+.05, .9, .036, .35, okt=-1, son=1.2); kumas(z+.2, 1.2, .009, -.3)
    # mühür geri gelir, avuca düşer, avuç kapanır. 'Babası': çağrının yalnız ilk notası
    mekan(1.5, 1.); x = s0('I05'); su, am, v, ba = k('I05', 'suçladı'), k('I05', 'Ama'), k('I05', 'vermemişti')+.28, k('I05', 'Babası'); uultu(x-1.0, am-x+.6, .016, 72, .7); vur_(x-.8, int((am-x+.5)/.5), .5, .034, 'dtdt', 0, son=1); sinsi_(x-.1, am-.1, .31, .105, .2, 0); muhur_s(v, .040); hali_s(v+.02, .030); kumas(ba-.05, .4, .012); baba([(702, 3.2)], ba+.05, .8, .060, 0, son=1.3)
    # kambur oğlunun şakası bir kez daha, yalnız; bitmeden kesilir
    mekan(1.7, 1.); x = s0('I10'); c = k('I10', 'Cihangir'); d_ = k('I10', 'öldü'); mum_c(x-.8, 8, .006); kan(rast([(498, 1), (702, 1), (498, 1)]), c+.1, .40, .075, p=.2); kumas(d_-.1, 1.1, .008, .2); baba([(150, 1), (-204, 2.6)], s1('I10')+.2, .7, .044, -.2, son=1.1)
AGAC = [((-2400, -498, 0, 294), 3), ((-1902, -702, 0, 498), 1), ((-2106, -498, 0, 294), 3), ((-1404, -702, -204, 498), 1), ((-1608, -906, 0, 294), 3), ((-1404, -702, -204, 498), 1), ((-2400, -498, 0, 386), 3.4)]          # ağaç büyürken: kararmış uygular; yalnız sonuncusu, çiçek açtığında, aydınlık
def pes_(A, t0, q, t):
    """Yürüyen yaylıların t anındaki pes sesi."""
    for C, d in A:
        t0 += d*q
        if t < t0: return C[0]
    return A[-1][0][0]
def i():
    k = kel; kok(DO_); mekan(1.4, 1.); x = s0('I01'); an = k('I01', 'Annesi'); w = s0('I02'); z = k('I02', 'öldürdüler'); a0 = s0('I03')-5.4
    # Amasya: kadının mırıltısı; uzaktaki atlıyı görünce kesilir. 'Gitme': yalnız kendi iki notası
    kumru(x-1.4, .018, .5); yel(x-1.2, 7.5, .020, 81); ninni(KASIK[:4], x-1., .58, .066, -.3, son=.2); at_yur(x-.6, an-x+1.2, .30, .018, -.5, -.1, e=lambda v: .3+.7*v); ninni([(400, .8), (294, 2.6)], k('I01', 'gitme')-.1, .7, .050, -.3, son=1.)
    # Bursa, torunuyla sofrada: mırıltı, tahta atın tıkırtısı. İkisi de aynı anda durur; sonra hiçbir şey
    kok(FA); mekan(.8); [hali_s(w+.1+.30*j, .034*(1 if j % 2 else .65), .25) for j in range(int((z-.7-w)/.30))]; mirilti(R_[:7], w-.4, uyq(KASIK, w-.4, z-.6, 0, 7, .5, .9), .060, -.35, son=.15); mirilti([(0, 2), (204, 2), (386, 2), (702, 3)], w+2.0, .20, .042, .3, son=.3)
    # fidan, yedi mevsim; mırıltı ağaçla birlikte büyür, altına yaylılar girer. Bir bahar çiçek açar
    mekan(1.1, 1.); dk = a0+1.5; E2 = k('I03', 'ödeyemedi')-.2; so = k('I03', 'sonunda'); hali_s(dk-.2, .05, .1); hali_s(dk+.3, .035, .1); kumas(dk-.5, .6, .012, .1); q = (E2-dk-.4)/12; ninni(KASIK, dk+.4, q, .088, -.15, son=1.2); D = (E2-dk)/7; [yel(dk+D*(j+.45), 1.1, .020, 82+j, .5) for j in range(7)]; [ud(pes_(AGAC, dk+.4, q, dk+D*(j+.35))+1200, dk+D*(j+.35), .13, .2*(-1)**j, 2.2) for j in range(7)]; kumru(dk+D*1.1, .012, .6); kumru(dk+D*5.1, .012, -.5)
    yatak(AGAC, dk+.4, q, .017, son=1.6, atak=3., e=lambda v: .25+.75*v); [kanun((702, 386, 204, 0, 702, 386, 906)[j], E2+.1+.20*j+.012*(j % 2)+.004*j*j, .040*(1-.03*j), -.3+.08*j) for j in range(7)]
    # iki kelime. Genç babanın mektubundaki seslenişin notaları: iki tel, yalnız. Sonra babasının yayı aynı üç notayı bir daha çalar; bas yine inmeye başlar, varmaz
    kok(0); mekan(1.5, 1.); m, o2, e = k('I03', 'Merhum'), k('I03', 'oğlum', 0), s1('I03'); kagit_s(so-.3, .8, .010); kalem_s(so+.7, max(.5, m-so-1.4), .009, .2); tanbur(498, m+.05, .17, -.1, round(o2-m+.40, 2), sert=.3); tanbur(386, o2+.10, .19, .1, 1.9, sert=.3); kagit_s(e+1.9, .6, .007, -.3); baba(rast(MEKTUP+[(386, 3)]), e+.85, .71, .076, -.1, son=1.4); yatak(MEK_U+[((-2014, -498, 0, 386), 3)], e+.85, .71, .011, son=1.6, atak=.8)
def h2():
    """Defter, kese, kâğıdı okuyan baba, tek kişilik sofra: neredeyse sessiz."""
    k = kel; kok(0); mekan(1.6, 1.); x = s0('H06'); T0, T1 = k('H06', "Mustafa'ya")-.1, k('H06', 'Bulamadım')+.25; mum_c(x-.8, s0('J03')-x, .005); baba(SABA[:4], x-.1, .74, .056, -.15, son=.5); [sayfa_s(T0+(T1-T0)*(j/6)**(1/.92), .38, .017*(1-.05*j), .2-.06*j) for j in range(6)]                       # sonra boş yaprak: ses yok
    x = s0('I06'); q = k('I06', 'bir kâğıt'); o = k('I06', 'Okun'); mekan(1.3, 1.); mum_c(x-2., 14., .005); kumas(x+.4, .6, .010); kagit_s(q, .45, .008); kagit_s(o+.35, .9, .007); ud(150, k('I06', 'ucundaki')+.05, .16, 0, 4.); ud(0, s1('I06')+.15, .15, 0, 4., okt=-2)
    # 'o yine de gelmiş': oğlunun gidiş ezgisini babasının yayı çalar. 'Yüzü nasıldı': müzik çekilir, yalnız elindeki kâğıt
    y = k('I07', 'okumuş'); w = k('I07', 'o yine'); T = s1('I07')+1.9; kagit_s(k('I07', 'Babası')-.1, .8, .008); baba([(498, 1.2), (702, 1.2), (996, 2.5)], w-.1, .72, .062, -.05, son=.9); [kagit_s(k('I07', 'Okurken')+.2+.62*j, .18, .0035, .1) for j in range(6)]; kumas(T+.5, .6, .008)
    j1 = s1('J01'); tanbur(386, j1+.55, .105, .1, 7, sert=.25)        # tek kişilik sofra. Soruya üçüncü kaşığın sesi karşılık verir
def j():
    k = kel; kok(0); mekan(1.2); x = s0('J03'); k3 = k('J03', 'bir satır'); R = rast(KASIK)
    # renk döner: sayfadaki sofra. Üç kaşığın üç sesi; üçüncüsü kâğıdın katı açılırken. Doku daha gelmez: çocuk girmedi
    x4 = s0('J04'); uc_ses(x-.55, 1.15, .125, s=5.5, sert=.3); kagit_s(k3-.05, 1.0, .011); uygu((-1200, -498, 0, 386), k3+.6, x4-k3-.9, .008, 1.4, .9)
    # perde açılır, çocuk girer: Mustafa'nın sazı geri gelir, altında neredeyse hiçbir şey yok
    mekan(1.); y = s0('J05'); saka(x4-1.0, .012, .6, 101); perde_(x4-.35, 1.2, .016); [adim_tas(x4+.35+.34*q, .014, 0, .2) for q in range(5)]; ogul(rast([(702, 1), (906, .5), (996, 1), (702, 1), (498, 2)]), x4+.1, .60, .088, .15, parlak=.8, son=.9); uygu((-1200, -498, 0), x4+.3, 2.0, .009, 1.1, .8); uygu((-1698, -814, 0, 386), y-.3, 2.2, .010, .8, 1.)
    # baba ayağa kalkar, çocuk koşar: sofranın dokusu ancak şimdi, onunla birlikte akar. Sevgi ezgisi bütün basamaklarıyla; son basamaktan önce bas la'da bekler
    mekan(1.35, 1.); z = k('J05', 'ayağa')-.5; e = s1('J05'); j6 = s0('J06'); gt = k('J06', 'gitti'); C = rast(CEVAP); t0 = z+.05; q = (e+6.3-t0)/11; E_ = C[:10]+[(C[10][0], 1.6)]; up = lambda v: .50+.50*np.sin(np.pi*min(1., .08+.70*v)); kumas(z, 1.4, .012)
    yatak(CEV[:-2], t0, q, .030, son=.5, atak=1.1, e=up); la = t0+11*q; yatak([((-1698, -498, -294, 204), 1)], la, gt-la, .017, son=.25, atak=.4, e=lambda v: 1-.45*v); yatak(HALE[:-1], t0, q, .009, son=.9, atak=1.4, e=up, parlak=1.0)
    baba(E_, t0, q, .080, -.15, son=1.0); ogul(E_, t0, q, .088, .15, parlak=.66, son=1.0); ezg(C, t0, q, .15, 0, 11, p=-.1); akan_(CEV_K, t0, q, 11, .060, p=.25, e=lambda v: min(1., .30+2.4*v)*(1-.35*v)); [kudum(t0+i*q*.5, (.040, .016, .026, .016)[i % 4], 'dttt'[i % 4], .1) for i in range(int(8.5/.5))]; [davul(t0+q*i, .055, 0) for i in (4, 6)]
    bi = e+1.66; [adim_tas(e+1.6+.30*q_, .015, .25-.05*q_, .2) for q_ in range(8)]; hali_s(bi+.64, .075, .3); hali_s(bi+.86, .035, .3); kumas(e+3.6, 1.1, .014); saka(e+1.5, .012, .6, 102); saka(e+5.2, .010, -.5, 103)          # tahta at düşer; kucaklaşma
    # J06: gidiş ezgisi; la'da bekleyen uygu 'gitti'de re'ye, eve iner
    mekan(1.5, 1.); be = k('J06', 'beyaz'); sb = k('J06', 'sabah'); hali_s(sb+.50, .030, -.2); ogul(rast([(498, be-j6-.35), (702, gt-be-.05), (996, 1.2), (792, .8), (702, 1.), (386, 1.), (0, 2.6)]), j6+.3, 1., .092, .1, son=1.5); baba([(204, 1.2), (0, .8), (-204, 1.), (-498, 1.), (0, 2.6)], gt-.02, 1., .060, -.15, son=1.5); kl = s1('J06')+2.4
    yatak([((-2400, -498, 0, 386), 1)], gt-.05, kl+.6-gt, .030, son=2.2, atak=.35, e=lambda v: 1.-.55*v); davul(gt, .045); ud(0, gt+.02, .15, 0, 4.5, okt=-2); [adim_tas(j6-.6+.60*i, .011, .05*(-1)**i, .2) for i in range(int((kl-.4-j6)/.60))]
    # perde aralanır: arkada oturan gölge. Re uygusu söner, yalnız 'Oturuyordu'nun teli kalır. Girer; kumaş durulur
    perde_(kl, 1.4, .022, 0, 0); otur_(kl+1.35); [adim_tas(kl+3.3+.56*i, .020*(1-.2*i), 0, .2) for i in range(4)]; perde_(kl+4.85, 1.1, .020); [perde_(kl+6.1+1.3*i, 1.1, .008*(1-.3*i), .1*(-1)**i, 0) for i in range(3)]; oda(s1('J06')+1, s0('K01')-s1('J06'), .008)
def k_son():
    """Kapalı perdenin önünde soru; üç kaşığın üç sesi, cevapsız. Sonra aynı yerde akşam olur: söz bitene kadar tek bir uygu. En sonda babasıyla oğlu sofranın ezgisini bir kez, yan yana söyler ve eve varır."""
    kok(0); mekan(1.2, 1.); x, e1, y, E = s0('K01'), s1('K01'), s0('K02'), s1('K02'); R = rast(KASIK); sn = kel('K01', 'sen'); oda(x-.6, y-x, .008); perde_(x+.6, 1.5, .006, 0, 0); perde_(sn-.1, 1.2, .007, 0, 0); uc_ses(e1+1.3, .66, .10, s=5., sert=.2)
    uygu((-1200, -498, 0, 386), y-1.0, E-y+1.4, .009, 1.8, 1.3); hali_s(KART_AT, .045, -.1); hali_s(KART_AT+.12, .020, -.1); kagit_s(KART_KAGIT-.35, .6, .007, .2); hali_s(KART_KAGIT, .022, .2)
    t1 = E+.10; q = (SONU-2.5-t1)/13; yatak(KAS, t1, q, .013, son=1.5, atak=1.6); baba(R, t1, q, .052, -.25, son=1.4); ogul(R, t1, q, .060, .25, son=1.4); [ud(c, t1+q*v, .070, -.1, 2.4) for c, v in ((0, 0), (-702, 3), (0, 4), (-498, 7), (0, 9), (0, 13))]
def taban():
    """Filmin altındaki oda tonu: hiçbir yer kopuk ses gibi ölü kalmasın. Perde indikten sonraki sessizlikte, yelin kesildiği anda ve çocuğun boş yerinde oda da soluğunu tutar: yarıya iner, ama hiç kesilmez (kesilince yayın koptu sanılıyordu)."""
    t = 0.; yok = [(s1('G12')+5.2, BK-1.2), (RZ0+.5, RZ1-.3), (kel('I02', 'öldürdüler')+.6, s0('I03')-5.2)]
    while t < SONU-1: d_ = min(24., SONU-t); (oda(t, d_+.8, .010) if not any(a_ < t+d_ and t < b_ for a_, b_ in yok) else [oda(u, v-u, .010) for u, v in dis(t, t+d_+.8, yok) if v-u > 1.7]); t += d_
    [oda(u-.5, v-u+1., .0055) for u, v in yok]
def dis(a_, b_, yok):
    L = [(a_, b_)]
    for u, v in yok: L = [q for x, y in L for q in ((x, min(y, u)), (max(x, v), y)) if q[1] > q[0]]
    return L
R_ = rast(KASIK)
