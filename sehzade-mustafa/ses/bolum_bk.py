"""B'den K'ye sesler (on dördüncü metin). Kimin hangi sazla konuştuğu bolum_a.py'nin başında.
Aydınlık perde (rast) babaya yakınken çalar; uzakken uşşak; ölümden sonra saba. Bekleyen atın sahnesinde müzik yoktur; çadırın içinden ses gibi duyulabilecek hiçbir vuruş yoktur."""
from bolum_a import *
import calgi
def vur_(t, n, q=Q, g=.04, kal='dttt', p=.1, son=0):
    """Davul yürüyüşü; son: biterken kaç vuruşta uzaklaşır."""
    n = int(n); [kudum(t+i*q, g*(1, .5, .7, .5)[i % 4]*(min(1, (n-i)/(son+1)) if son else 1), kal[i % 4], p) for i in range(n)]
def kapan(t, g=.13, p=0.): kapi_s(t, g*.62, p, .7); gum(t, g*.34, 50, 1.7)                                              # sarayın kapısı
def acil(t, s=1., g=.015): gicir(t, s, g, 0, 185, .5); gicir(t+.22*s, s*.6, g*.6, .1, 250, .5)
def b():
    k = kel; R = rast(KASIK); a1, a2, a3 = s0('B01'), s0('B02'), s0('B03'); h_ = k('B02', "Hürrem'deydi")
    # yol: küçülen atlılar; sonra annesiyle yan yana
    ruzgar(a1-1.4, 9.5, .011, 260, 1100, 5); kus(a1+.9, .011, .5, 3); kus(a1+5.6, .007, -.5, 2); atyuru(a1-1.2, a2-a1+.3, .022, -.4, .3); dem(0, a1-1., a2-a1+.6, .020); ezg(KASIK, a1-.2, .66, .125, 0, 8, p=-.15); ogulp([(498, 1), (294, 1), (498, 3)], k('B01', 'orayı')-.1, .72, .050)
    atyuru(a2-.9, k('B02', 'Babasının')-a2+.6, .030, 0, .1); ninni(rast([(294, 1.5), (498, .5), (294, 1), (150, 1), (0, 2.5)]), a2-.7, .78, .052, -.25); dem(0, a2-.8, 4.5, .016)
    # pencerede yeni aile: aynı ezgi, başka bir evde
    kan(R, h_-.6, .46, .060, 0, 9, p=.45); ogulp([(498, 1.5), (400, .5), (294, 1.5), (150, 3)], k('B02', 'Onunla')-.1, .74, .046)
    # mektup: babasının eli yazar, kenardaki resimde çocuk koşar; 'kavuşuruz' derken cevap ezgisi
    y_ = k('B03', 'Yakında'); kagit_s(a3-.9, .8, .012); kalem_s(a3+.2, 3., .009); dem(0, a3-.6, s0('B05')-a3-.2, .022); kan(R, a3+.1, .7, .070, 0, 4, p=.3); baba(rast([(498, 1.5), (702, 1.2), (498, 1)]), k('B03', 'Gözümün'), .74, .062); tanbur(386, k('B03', 'oğlum')+.1, .14, 0, 4.5); baba(rast(CEVAP[:5]), y_-.1, .62, .066); [kanun(c, y_+.1+.16*i, .045, .3) for i, c in enumerate((0, 204, 386, 498, 702, 906, 702, 906, 996))]
    # gece, yalnız bir oda: Mustafa'nın sazı pes
    a5 = s0('B05'); a7 = s0('B07'); z = s0('B14'); c_ = k('B14', 'Babası'); cirpi(a5-1.3, s1('B14')-a5+1., .005); mum_c(a5-1, s1('B14')-a5+.6, .006); [kalem_s(x, d, .009, .15) for x, d in ((a5+.1, 1.6), (a7+.1, 1.6))]; ogulp([(498, 1.5), (400, .5), (294, 2), (150, 2.4)], k('B05', 'Seni'), .80, .062); ud(150, k('B05', 'Gelmeme')+.1, .13, 0); ud(0, k('B05', 'bari')+.1, .13, 0, okt=-2)
    ogulp([(294, 1), (498, 1), (702, 1.5), (498, 1), (294, 2.6)], k('B07', 'Gelip')-.1, .74, .066); ud(0, a7+.1, .12, -.1, okt=-2)
    # duvardaki gölge çocuk olur: üç kaşığın üç sesi, çok uzaktan
    dem(-204, c_-.4, s1('B14')-c_+1.2, .016); [kanun(c, c_+1.02*i, .060, -.2+.2*i, 3.) for i, c in enumerate(U3)]; kasik_s(k('B14', 'suçu')+.4, .030, .1, .95)
    # mektup dörtnala gider; kapı yüzüne kapanır
    u0 = s1('B14')+.05; o = k('B08', 'Olmaz'); dortnal(u0, s0('B08')-u0-.3, .050, .6, -.3); ruzgar(u0-.3, 3.4, .012, 260, 1400, 8); tanbur(498, s0('B08')+.1, .13, -.1, 4.5); acil(o-.2, .5, .012); kapan(o+.37, .15)
    d_ = k('B15', 'Oysa'); kan([(294, 1), (150, 2)], s0('B15')+.1, .7, .050, p=.45); surgu(d_+.40, .045); ud(0, d_+.5, .15, 0, okt=-2)
    # eski sofra: ince yaylı paşanın cümlesine başlar, 'öldürttü'de yay ortada kesilir
    x = s0('B13'); od = k('B13', 'öldürttü'); ik = k('B13', 'İlk'); oda(x-1, s0('B09')-x+.2, .007); mum_c(x-.5, od-x+.4, .007); q = (od+.05-x-.5)/6.5; ibr(IBR[:5]+[(0, .5)], x+.5, q, .050, .25, son=.05); dem(0, x-.4, od-x+.3, .018, birak=.3); kasik_s(ik+.15, .055, .2, .95); baba([(0, 5)], k('B13', 'Nedenini')+.3, .74, .044, -.1, son=1.)
    # daha uzağa; oradan da bir ulak, karda. Kapı zaten kapalıdır
    x = s0('B09'); o = k('B09', 'Oradan'); yn = k('B09', 'yine'); [atyuru(x-.9+.13*i, o-x+.4, .018, -.3, .5, 1.04+.07*i) for i in range(2)]; ezg(KASIK, x-.1, .64, .11, 0, 7, p=-.1); dortnal(o-.1, yn-o+.9, .036, .6, -.2); ruzgar(o-.4, s0('B10')-o+.2, .020, 260, 1400, 9); tanbur(0, yn+.15, .15, 0, 6); ogulp([(294, 1.5), (150, 1), (0, 3)], s1('B09')+.35, .70, .046, 0)
    # her 'var' bir kaşık sesi; 'izni yok'ta ses yok
    x = s0('B10'); sh, ak, m, ba = k('B10', 'şehri'), k('B10', 'askeri'), k('B10', 'çocukları'), k('B10', 'babasını'); kumas(sh-.35, .8, .014, .2); [tanbur(c, t+.06, .17, p, 4.5) for c, t, p in zip(U3, (sh, ak, m), (-.2, .1, .3))]; [adim_tas(ak-.35+.38*i, .018, .5) for i in range(2)]; [hali_s(m+.20+.25*i, .036*(1 if i % 2 else .7), .25) for i in range(int((ba-m-.1)/.25))]; ogulp([(294, 1), (150, 1.2), (0, 2.4)], ba+.05, .70, .052, 0)
    # kızdı mı: kalem titrer, kırılır (kırılan kaşığın sesi). Leke büyür, at olur
    x = s0('B16'); kr = k('B16', 'Kızmıştır')+.14; kan(KUL, x+.1, .50, .055, 0, 5, p=-.2); gicir(kr-1.0, .95, .010, 0, 420, .2); kir_s(kr, .075); damla(kr+.50, .050); gum(kr+.62, .022, 46, 2.4)
    x = s0('B11'); y = k('B11', 'Babasına atlar'); x2 = s0('B12'); O = .185; n = [x+.15]                                                                     # seyrek teller sıklaşır, oyun havasına varır
    while n[-1] < y-.22: n.append(n[-1]+max(.17, .42*(y-n[-1])/max(.4, y-x)+.06))
    [kanun((0, 204, 386, 498, 386, 498, 702)[i % 7], t, .050+.004*i, .1) for i, t in enumerate(n[:-1])]; at_nefes(x+1.0, .022, .2)
    # atlar: oyun havası; 'kendisi gidemiyordu'da oyun kesilir, yalnız soluk ve uzaklaşan nallar
    n_ = max(2, int((x2-y+.25)/(9*O))); aksak(y, n_, O, .034); kan(OYUN, y, O, .095, 0, 4*n_ if n_ < 4 else 17, p=.2); [tanbur((0, 702, 498, 386)[i % 4], y+i*9*O, .14, -.25, 3, okt=-1) for i in range(n_)]; dortnal(y+1.2, x2-y-.9, .030, -.5, .4); ogul([(498, 1), (702, 1.6), (498, 1), (294, 1), (150, 2.6)], x2-.1, .70, .066); dortnal(x2-.1, 3.6, .026, .2, .9, e=lambda v: (1-v)**.8); tanbur(0, k('B12', 'atları')+.2, .12, .1, 5)
def c():
    k = kel; R = rast(KASIK); CB = rast(CEVAP)
    # bir at daha içeri alınır, kapı kapanır; bir gün geçer; 'Gel' der, açılır
    a = s1('B12')+.75; kz = a+2.15; g = k('C01', 'Gel'); atyuru(a-.2, 2.5, .032, -.4, .4); cingirak(a+.4, .5, .18, .004, .2); acil(kz, .6, .009); kapan(kz+.68, .060); cirpi(kz+.9, max(.8, g-kz-1.2), .004); ud(0, kz+.9, .12, 0, okt=-2); acil(g-.05, 1.1, .015); baba(rast(GEL), g, .62, .078, 0, son=.9); akor([pr(0)-12, pr(702)-12, pr(386), pr(702)], g+.35, 2.0, .026, atak=.9, birak=1.5); kus(g+1.0, .012, .5, 3)
    m = k('C01', 'Padişah'); e2 = s0('C02'); q = .58; n = int((e2-m+.4)/q); dem(0, m-.3, e2-m, .026); vur_(m-.2, n, q, .046, son=5); uultu(m-.4, e2-m+.8, .010, 6); atyuru(m-.3, e2-m+.5, .026, -.5, .2); kan(R, m-.15, .58, .070, 0, 9, p=.25); ezg(R, m-.15, .58, .14, 0, 9, p=-.15); ogul(rast(GITTI), k('C01', 'oğlunu')-.15, .64, .074)
    x = k('C02', 'kılıcını'); tanbur(498, e2+.1, .14, 0, 4.5); kumas(x-.2, .8, .016); cingirak(x+.7, .35, .16, .006); hali_s(x+1.35, .040, .1); z = k('C02', 'Sonra'); tanbur(702, z+.1, .15, .1, 4.5); kumas(z+.5, 1.2, .026)
    # el: önce yalnız babası çalar, Mustafa öpünce ikisi aynı ezgiyi birlikte söyler. Öbür el omzuna konarken ezgi üçüncü kaşığın sesinde durur
    y = s0('C03'); op = k('C03', 'Mustafa')+.1; e1 = s1('C03'); kon = e1+5.75; qa = uyq(CEVAP, y-.1, op, 0, 4, .5, .95); baba(CB[:4], y-.1, qa, .070, 0, son=.25); qb = (kon-1.0-op)/4; B_ = [(702, 2), (498, 1), (702, 1), (386, 3.4)]; baba(B_, op, qb, .070, -.1, son=1.); ogul(B_, op, qb, .074, .1, son=1.); dem(0, y-.5, kon-y+1.5, .030, atak=2.)
    akor([pr(0)-12, pr(702)-12, pr(0), pr(386)], e1+1.0, kon-e1+.4, .030, atak=3.6, birak=2.4); akor([pr(0)-24, pr(0)-12, pr(702)-12, pr(386), pr(702)], kon-.5, 2.6, .030, atak=.7, birak=2.6); [tanbur(c, e1+.9+.92*i, .10+.008*i, .2*(-1)**i, 5) for i, c in enumerate((0, 386, 702, 498, 702))]; kumas(kon+.05, .5, .012, .1); [tanbur(c, kon+.1+.05*i, .15, -.2+.2*i, 6) for i, c in enumerate((0, 702, 386))]
    [kanun(c, k('C04', 'Yıllardır')+.1+.9*i, .050, -.2+.2*i, 3.) for i, c in enumerate(U3)]
    # iki at aynı adımla; sonra biri durur, öbürü gider
    x = s0('C05'); z = k('C05', 'Sonra'); be = k('C05', 'beklemeye'); [atyuru(x-.6, z-x+.5, .026, p, p) for p in (-.25, .25)]; ezg(R, x-.3, .60, .12, 0, 5, p=-.1); baba(rast([(498, 1), (702, 2)]), x+.1, .62, .044); atyuru(z, 6.5, .030, .2, .9, e=lambda v: (1-v)**.9); ruzgar(z-.2, 7, .012, 260, 1200, 12); ogulp([(498, 1), (294, 1), (150, 1.5), (0, 2.6)], k('C05', 'Mustafa')-.1, .74, .064, 0); ud(0, be+.25, .15, 0, okt=-2)
def d():
    k = kel; x = s0('D07'); K = x-3.4; ha = k('D07', 'haber'); u = k('D07', 'Asker')
    # bir kış önce: yürüyen karaltılar, mürekkep gibi yayılan haber
    ruzgar(K-.8, s0('D08')-K+.4, .018, 260, 1300, 15); [adim_kar(K-.2+.21*i, .010*min(1, .4+i/8), rg.uniform(-.8, .8)) for i in range(17)]; dem(-204, K-.2, s0('D08')-K-.6, .024); vur_(K+.1, 7, .62, .024, 'dtdt', 0, son=3); ud(-204, x-.05, .15, -.1, okt=-1); damla(ha-.05, .060); gum(ha+.15, .020, 48, 2.6); yayli(pr(-204)-12, ha+.1, 2.6, .030, .1, 1.6, 1.4, .6); kanat_s(u-.3, 1.7, .009, -.2, 6); ud(0, u+.1, .13, .1)
    # 'Hâşâ': babasının ilk sözü aydınlıktır
    h = k('D08', 'Hâşâ'); be = k('D08', 'Benim'); kumas(h-.35, .4, .014); tanbur(702, h+.05, .18, 0, 5); dem(0, s0('D08')-.2, s0('D14')-s0('D08')-.5, .026, atak=.9); baba(rast(YAPMAZ), be-.1, uyq(YAPMAZ, be-.1, s1('D08')+.5, 0, 99, .45, .7), .080, 0); [tanbur(c, be+.62*i, .11, .1) for i, c in enumerate((0, 386, 498))]
    # iki gölge, iki mum: ince yaylı iki nota çalar, parmaklar fitili sıkar
    x = s0('D14'); sv = k('D14', 'severdi')+.12; mum_c(x-.8, sv-x+.8, .008); ibr([(150, 1), (294, 1), (150, 1.4)], x-.1, (sv+.06-x)/3.3, .052, .3, son=.05); sondur(sv+.02, .050, .2)
    # kalabalık koşar, el öpülür: ordu ona babasının verdiğini verir, aynı dört nota
    x = s0('D02'); w = s0('D03'); uultu(x+1.2, w-x+.6, .014, 9); [adim_kar(x-.6+.24*i, .018*min(1, .35+i/10), rg.uniform(-.8, .6)) for i in range(int((w-x)/.24))]; ud(0, x-.1, .14, 0, okt=-2); ezg(KASIK, x+.3, .62, .115, 0, 8, p=-.15); as_ = k('D02', 'Askerin'); vur_(as_, int((w-as_)/.5), .5, .034, 'dtdt', son=3)
    ogul(rast([(702, 1.6), (498, .8), (702, .8), (386, 2.4)]), w-.1, .62, .066, .1); el_ = k('D03', 'Elini'); baba([(0, 1.5), (150, 2.6)], el_+.1, .74, .042, -.35)
    z = s0('D04'); q = k('D04', 'birer'); mum_c(z-.5, 3, .010); [kasik_s(z+d_, .014, p, 1.15) for d_, p in ((.25, -.4), (1.0, .3))]; kan(R_, z-.1, .56, .075, 0, 6, p=.15); kudum(z, .024, 'd'); kudum(z+1.12, .020, 't'); D4 = (s1('D04')+.9-q+.25)/2; [(kasik_s(q-.25+D4*(i+.34), .013, .1, 1.7), hali_s(q-.25+D4*(i+.60), .03, .1)) for i in range(2)]
    # tahtı istiyor muydu
    x = s0('D06'); y = k('D06', 'Taht,'); mum_c(x-.6, 6.5, .006); tanbur(498, k('D06', 'İstiyordu')+.05, .17, 0, 5); kalem_s(y-.1, 2., .008); ogulp([(498, 1.5), (702, 1), (498, 1), (294, 2.4)], y-.1, .68, .066); ud(0, k('D06', 'sonra')+.1, .15, 0, okt=-2)
    # hasta; duvarda gölge oyunu: davul, aşağı koşan teller, boş kalan yere doğrulan yeni gölge
    x = s0('D09'); yv, ak, ti, e = k('D09', 'Yavuz'), k('D09', 'askerle'), k('D09', 'tahttan'), s1('D09'); ruzgar(x-.6, 4.5, .010, 260, 1200, 16); baba([(294, 1.5), (150, 1), (0, 1.6)], x-.1, .66, .046); [nefes_s(k('D09', 'hasta')+d_, .016, -.1, .42) for d_ in (.02, .50)]
    bendir(k('D09', 'Babası')+.1, .060, -.2); bendir(yv+.05, .085, 0); akor([pr(0)-24, pr(0)-12, pr(702)-12], yv-.1, ti-yv+.5, .030, atak=.8, birak=.5); n = 9; [kudum(ak+(ti-ak)*(i/n)**.86, .020+.0035*i, 'dt'[i % 2], .2) for i in range(n)]; bendir(ti+.02, .095, 0); [ud(c, ti+.10+.115*i, .15-.008*i, .1-.12*i) for i, c in enumerate((996, 792, 702, 498, 294, 150, 0))]; hali_s(ti+.98, .050, -.3)
    yayli(pr(-204)-12, e+.5, 2.4, .034, .3, 1.5, 1.2, .7); baba([(-204, 2.4), (-102, 1)], e+.75, .8, .050, .3, son=.9)
    # kambur oğul şaka eder; babanın iç çekişi bir yay sesi, sonra sayılan korku
    x = s0('D16'); i_ = k('D16', 'Babası içini'); m = k('D16', 'Mustafa'); hp = k('D16', 'hepinizin'); mum_c(x-.6, s1('D16')-x+.6, .009); oda(x-.8, 13, .006); ud(0, x+.1, .13, 0, okt=-2); kan(rast([(498, 1), (702, 1), (498, 1), (386, 2)]), k('D16', 'Benden')-.1, .40, .070, p=.3); kan(rast([(702, 1), (792, 1), (702, 2)]), k('D16', 'Bana'), .40, .065, p=.3)
    baba([(498, .7), (294, 1.5), (150, 1.2)], i_+.05, .58, .058, -.2, son=.7); dem(-204, m-.2, s1('D16')-m+1.0, .024, atak=1.4); baba([(294, 1.5), (150, 1), (0, 1), (-204, 2.6)], m, uyq([(0, 6.1)], m, s1('D16')+.6, 0, 99, .5, .9), .048); kumas(hp-.2, .9, .012, .1)
    # beş kaşık: biri kalkar, ötekiler yüzüstü kapanır
    x = s0('D17'); t1, t2 = k('D17', 'tahta'), k('D17', 'ötekiler'); tanbur(702, t1+.15, .14, .2, 5); kasik_s(t1+.05, .05, .2, 1.1); [(hali_s(t2+.30*j+.20, .085-.010*j, (-.6, -.3, 0, .6)[j]), kasik_s(t2+.30*j+.24, .018, (-.6, -.3, 0, .6)[j], .8)) for j in range(4)]; ud(0, t2+1.75, .16, 0, 4., okt=-2)
    # gözler kapanır, o baba oluruz: bir kulakta Mustafa'nın soluğu, öbüründe korku
    x = s0('D11'); gz = k('D11', 'yerine')+.05; k1, k2 = k('D11', 'Bir yanın'), k('D11', 'Öbür'); oda(gz+.14, s1('D11')-gz+.3, .014); ogul(rast([(498, 1), (702, 1), (996, 2)]), k1, .56, .066, -.75); bendir(k2+.05, .055, .7); ud(-204, k2+.08, .17, .7, 4., okt=-2); yayli(pr(-204), k2+.1, 2.0, .024, .8, .8, 1., .6)
    # sahte mektup: kanun Mustafa'nın ezgisini taklit eder, son notası yanlıştır
    x = s0('D12'); m1, m2 = k('D12', 'Mustafa'), k('D12', 'Sahte'); dem(-204, x-.2, s1('D12')-x+.4, .020); kagit_s(x-.5, .7, .010, .3); kalem_s(m1-.1, m2-m1-.3, .010, .25); kan([(498, 1.2), (702, 1.2), (1050, 2.6)], m1, .70, .075, p=.35); kan([(498, 1.2), (702, 1.2), (1050, 2.6)], m2+.1, .56, .045, p=.35)
def l2():
    """Gecenin babası: müftüye sorulan soru, eski ağıt, yazılan kelime."""
    k = kel; x = s0('D13'); ad = k('D13', 'Ama oğlunun'); e = s1('D13'); mum_c(x-.8, s1('D18')-x+1, .006); kalem_s(x-.3, 2.2, .008, -.1); ud(0, x-.1, .15, 0, 4., okt=-2); baba([(0, 2), (150, 1), (294, 1.5), (150, 1)], x+.2, uyq([(0, 5.5)], x+.2, ad-.1, 0, 99, .55, .95), .050, -.1, son=.2); baba([(294, 1), (400, 1.4)], ad, .72, .050, -.1, son=.35)
    # masal: kanunla anlatılır; 'canına göz dikse'de kararır, cevap tek kelimedir
    q0 = s0('D23'); em, cn, cz, cv, ol = (k('D23', s) for s in ('köleye', 'canına', 'cezası', 'Cevap', 'Ölüm')); O = .21; n = int((cn-q0-.1)/(5*O)); M_ = rast([(0, 1), (150, 1), (294, 1), (498, 2), (294, 1), (498, 1), (702, 1), (498, 2), (294, 1), (150, 1), (294, 1), (498, 2), (294, 1), (150, 1), (0, 1), (150, 2)]); t = q0
    for c, d_ in M_:
        if t > cn-.25: break
        kanun(c, t, .078, .2); t += d_*O
    [(kudum(q0+5*O*i, .026, 'd', .1), kudum(q0+5*O*i+3*O, .018, 't', .1)) for i in range(n)]; cingirak(em-.2, .3, .15, .005, .2); ud(-204, cn+.05, .17, 0, 4., okt=-2); kan([(400, 1), (294, 1), (150, 2)], cn+.1, .52, .060, p=.2); kalem_s(cv-.1, max(.4, ol-cv), .010, .2); ud(0, ol+.05, .24, 0, 4., okt=-2); tanbur(0, ol+.05, .22, 0, 6, sert=.3)
    # 'Ben kul mul bilmem': sofradaki ezgi, ağır
    x = s0('D24'); kan(rast(KUL), x+.1, .60, .080, p=-.2); bb = k('D24', 'babasının'); baba([(498, 1), (294, 1), (150, 1), (0, 2.4)], bb, .62, .052, -.1)
    # eski ağıt: saba ilk kez burada, ölen öbür oğlu için
    x = s0('D22'); ar = k('D22', 'ardından'); dem(0, x-.8, s0('D18')-x-.8, .022); baba(SABA[:7], x-.9, .78, .068, -.1, son=.9); kalem_s(ar+.1, 2.4, .009, .15); kan([(400, 1.5), (294, .5), (150, 3)], k('D22', 'ağıt'), .6, .050, p=.2)
    # aynı kelime iki kez: aydınlık, kararmış. Sonra yazılır; hiçbir saz yorum yapmaz
    x = s0('D18'); g1, oz, ol, g2 = k('D18', 'gel'), k('D18', 'Özleyen'), k('D18', 'öldürecek'), k('D18', 'Gel'); baba(rast(GEL), g1-.05, .50, .052, 0, son=.4); baba([(702, 1), (996, 1.5)], oz, .55, .060, -.6, son=.4); baba([(702, 1), (894, 1.5)], ol, .55, .060, .6, son=.4); ud(-204, ol+.05, .14, .5, okt=-2); kalem_s(g2-.75, 1.1, .013); tanbur(702, g2+.08, .19, 0, 5); tanbur(996, g2+.58, .15, 0, 6)
def e():
    k = kel; R = rast(KASIK); x = s0('E01'); g = k('E01', 'Gel'); a0, T5 = x-2.8, (g-.9)-(x-2.8)
    # kapalı kapının önünden beş yıl geçer: her yıla bir tel, biraz daha pes
    [(tanbur((702, 498, 294, 150, 0)[i], a0+T5*i/5+.08, .15, -.2+.1*i, 5), ruzgar(a0+T5*(i+.28)/5, T5*.16+.5, .018, 300, 1500, 21+i)) for i in range(5)]; [kus(a0+T5*i/5+.25, .008, (-.5, .5)[i % 2], 2) for i in range(4)]; dem(0, x-3.2, g-x+2.8, .016)
    acil(g-.1, 1.1, .015); baba(rast(GEL), g, .60, .078, -.1, son=.8); dortnal(g+.35, 1.9, .085, -.7, .8); dortnal(g+2.2, s0('E02')-g-2., .026, .5, .8, e=lambda v: 1-.7*v); kumas(g+.4, .8, .012); se = k('E01', 'Sefere'); vur_(se, int((s0('E02')-se-.2)/.56), .56, .024, son=3); ogul(rast(GITTI), k('E01', 'yanında')-.1, .66, .060)
    # mektubun kenarındaki el: bir yaz önceki ezgi
    x = s0('E02'); ba = k('E02', 'babası'); kagit_s(x-.5, .7, .011); baba(rast(CEVAP[:5]), ba-.25, .60, .058, -.1); ogul(rast([(702, 2.2)]), ba-.25+4*.60, .60, .044)
    # annesi: iki kez kâsenin üstüne kapanan el; üçüncüde bileği tutar
    x = s0('E03'); bk = k('E03', 'Bu kez'); m = lerp_(x, bk, .46); gi = k('E03', 'gitme'); [kumas(t-.05, .5, .013, -.1) for t in (lerp_(x-.4, m, .25), lerp_(m, bk-.35, .25))]; kasik_s(x+.2, .022, .1, .9); kasik_s(m+.35, .020, .1, .95); ninni([(294, 1.5), (150, 1), (294, 1)], x-.1, uyq([(0, 3.5)], x-.1, bk-.1, 0, 99, .55, .78), .055, -.3); ninni([(400, .8), (294, 2.4)], gi-.1, .70, .062, -.3); tanbur(150, gi+.06, .15, 0, 5)
    x = s0('E04'); bm = k('E04', 'Babam'); mir(x-.2, 1.5, .012, .5, 120, 3, True); tanbur(150, k('E04', 'gitme')+.06, .12, .4, 5, sert=.3); ogul(rast([(498, 1), (702, 1.5), (498, 1), (386, 2.6)]), bm-.05, .66, .072, .1); dem(0, bm-.3, 4., .018); ninni(rast([(294, 1.2), (498, 2)]), s1('E04')+.1, .7, .050, -.3)
    # at taşa yanaşmaz: her seferinde bir perde yukarı, çözülmez
    x = s0('E05'); y1, k2, y2 = k('E05', 'yanaşmadı'), k('E05', 'Başka'), k('E05', 'o da'); cirpi(x-1, 10, .0035); ud(0, x+.1, .13, 0, okt=-2); atyuru(x+.9, y1-x-1.0, .028, .8, .2); [ud(c, t, .17, 0) for c, t in ((150, x+1.6), (294, y1+.15), (400, y2+.25))]; at_nefes(y1+.25, .024, .2); [nal_kar(y1-.1+d_, .026, .2) for d_ in (0, .17, .42)]; atyuru(k2-.1, y2-k2-.2, .028, .8, .2); [nal_kar(y2-.1+d_, .028, .2) for d_ in (0, .13, .44)]; at_nefes(y2+.35, .022, .2)
    # alnını alnına koyar; üzengi; gider
    x = s0('E07'); w = k('E07', 'atına')+.35; at_nefes(x+.1, .012, .1); ogul(rast([(498, 1), (702, 1.4), (498, 1.8)]), x-.1, .68, .062); gicir(w-.20, .35, .010, 0, 300, .1); cingirak(w+.02, .2, .1, .006); dem(0, x+.8, 9, .020); tanbur(0, w+.8, .16, .1, 5); gs = s0('F01')-.5; atyuru(w+.8, gs-w-1.2, .034, 0, .8, e=lambda v: (1-v)**1.2)
    x = s0('E08'); q = k('E08', 'Bir de'); ninni(KASIK, x-.1, uyq(KASIK, x-.1, gs, 0, 99, .58, .86), .078, -.3); kan(R, q+.1, .62, .060, 0, 5, p=.3); [hali_s(q+.9+.3*i, .024, .25) for i in range(3)]
def f():
    k = kel; x = s0('F01'); si = k('F01', 'Sıra'); dd = (si-x+.6)/2; uultu(x-.8, 6, .008, 31); [(kumas(x-.8+dd*(j+.35), .5, .012, .1), tanbur(498, x-.8+dd*(j+.52), .13, 0, 4.5)) for j in range(2)]; tanbur(386, si+.1, .19, 0, 5.5)             # sıra: üçüncü kaşığın sesi
    # ovada akşam, iki ışık
    x = s0('F02'); o = k('F03', 'bir ok')+.42; ca = k('F02', 'Çadırını'); cirpi(x-.8, o-x+.6, .005); ruzgar(x-.8, o-x+.3, .010, 260, 1000, 33); uultu(x+.4, 6.5, .005, 32); dem(0, x-.4, o-x-1.4, .018); udk(KASIK, x+.1, .70, .14, 0, 5, p=-.1); baba([(0, 1.6), (150, 1), (0, 3)], ca-.1, .9, .040, -.55); ogulp([(294, 1), (498, 2.4)], k('F02', 'Yürüse')-.1, .8, .046, .5)
    # açılıştaki okun sesi, aynı teller
    fis(o-.30, .32, .009, .3, 500, 2200); oksap(o-.02, .19, .2); ud(0, o+.01, .16, 0, 4., okt=-2); kumas(o+.12, .6, .012, .2); kagit_s(k('F03', 'kâğıdı')-.25, 1.0, .011); tanbur(150, k('F03', 'gitme')+.04, .19, 0, 5); tanbur(0, k('F03', 'öldürtecek')+.05, .19, 0, 6)
    # sofrada ikinci yere başka biri oturur; duvarda iki gölge ayrılır
    x = s0('F12'); r = k('F12', 'Rüstem'); g = k('F12', 'Gitmezse'); udk(KASIK, x-.4, .62, .12, 0, 5, p=-.1); kasik_s(r+.35, .035, .35, .85); ud(-204, k('F12', 'oyunu')+.05, .15, 0, okt=-2); baba([(498, 1), (294, 1)], g-.1, .70, .054, -.15, son=.2); baba([(150, 1.5), (0, 2.6)], g+1.3, .70, .044, -.7, son=.9); ogulp([(150, 1.5), (0, 2.4)], k('F12', 'arası')+.2, .7, .044, .3)
def l():
    """Mustafa'nın gecesi: iki kâğıt, iki kelime."""
    k = kel; x = s0('F14'); el_, g1, g2 = k('F14', 'Elinde'), k('F14', 'Gitme'), k('F14', 'Gel'); son = s0('D07')-3.6; cirpi(x-1.4, son-x, .005); mum_c(x-.5, s0('D20')-x-.8, .007); yan(x-.7, .016); ud(0, x-.1, .17, 0, 4., okt=-2); ud(498, x+.55, .11, .1); [kagit_s(t, .45, .008, p) for t, p in ((el_-.5, -.2), (el_-.2, .2))]; tanbur(150, g1+.04, .16, -.2, 5); tanbur(0, g1+.62, .14, -.2, 5); baba(rast(GEL), g2, .58, .066, 0, son=.9)
    x = s0('F17'); kt, ks = k('F17', 'katladı'), k('F17', 'kesesine'); kagit_s(kt-.4, .55, .009); kumas(ks, .6, .014, .1); ud(150, x+.1, .13, 0); ud(0, ks+.5, .13, 0)
    # 'gel'i üç kez okur: çağrı aydınlık, sonra tepesi düşer, sonra yalnız ilk notası kalır
    o, i2, ar = k('F15', 'bir daha'), k('F15', 'bir daha okudu'), k('F15', 'arkasında'); baba(rast([(702, .8), (996, 1.4)]), o-.35, .52, .056, 0, son=.3); baba([(702, .8), (996, .9), (930, 1.6)], i2-.05, .52, .054, 0, son=.3); baba([(702, 2.6)], ar, .7, .042, 0, son=.9)
    # iki çadır arası: uyuyan ordugâhın üstünden. Sağda oğlunun soluğu geride kalır, soldan babasının sesi yaklaşır
    x = s0('D20'); bb = k('D20', 'Babasının'); d1 = s0('D21'); ruzgar(x-1.2, d1-x+1, .010, 260, 900, 34); at_nefes(x+1.2, .007, .6); ogulp([(498, 1.5), (294, 1.5), (150, 2.5)], x-.8, .70, .050, .6); baba([(702, 1.5), (792, .5), (702, 1), (498, 1), (294, 1.5), (498, .5), (294, 2.4)], bb-.1, uyq([(0, 8.4)], bb-.1, d1+.3, 0, 99, .55, .9), .064, -.35); ud(0, d1-1.3, .15, -.2, 4., okt=-2)
    x = s0('D21'); yn, gc = k('D21', 'yeni'), k('D21', 'bu geceye'); mum_c(x-.9, son-x+1., .008); baba(rast(CEVAP[:4]), x-.1, uyq(CEVAP, x-.1, gc-.2, 0, 4, .45, .75), .060, -.15); kasik_s(yn+.35, .045, .2, 1.05); kanun(386, yn+.5, .070, .2, 3.); baba([(498, 1), (294, 1), (150, 2.6)], gc, .78, .050, -.15, son=1.)
def m2():
    """Mustafa'nın gecesi, ikinci yarı: üç yol, uyuyan çocuk, iki yüz, iki çadır."""
    k = kel; x = s0('F04'); h = s0('F10'); cirpi(x-1.2, s0('F19')-x+1, .0045); mum_c(x-.8, s0('F05')-x, .007); [mir(x+t, s, .010, p, f0, 3+j, True) for j, (t, s, p, f0) in enumerate(((1.6, 2.2, -.5, 120), (4.4, 2.6, -.2, 110), (7.2, 2.4, -.4, 125)))]; udk([(294, 1.5), (400, 1), (294, 1), (150, 2.5)], x-.1, .72, .14, p=-.1); ud(0, k('F04', 'O çadıra')+.1, .16, 0, okt=-2); ogulp([(294, 1), (498, 1), (702, 2), (498, 2.4)], h-.1, .74, .068, .1)
    # üç yol. Kaçış: nal ve rüzgâr, arkada fısıltılar
    kc, ck, x6, e5 = k('F05', 'kaçmayı'), k('F05', 'Ama'), s0('F06'), s1('F05'); ud(702, kc-.1, .17, -.3); dortnal(kc-.1, x6-kc-.2, .030, -.2, -.9); ruzgar(kc-.4, x6-kc+.4, .014, 300, 1500, 35); [mir(ck+.3+.9*i, 1.1, .007, (-.7, .7, 0)[i], 130, 40+i, True) for i in range(3)]; dem(-204, ck-.2, x6-ck, .016)
    # taht: uğultu, davul; 'yaşardı belki'de yaylılar açılır
    ak, c1, c2, e8 = k('F06', 'askeri'), k('F08', 'Ama'), k('F08', 'babasının')+.5, s1('F08'); K3 = c2+.75; ud(498, ak-.1, .17, .3); uultu(ak-.2, c1-ak-.2, .015, 36, .8); vur_(ak, int((c1-ak-.5)/.54), .54, .034, 'dttt', .3, son=4); bendir(k('F06', 'Yavuz')+.05, .060, .2); akor([pr(0)-12, pr(702)-12, pr(0), pr(702), pr(996)], s0('F08')-.4, c1-s0('F08')+.2, .030, atak=1.8, birak=.7)
    [(kumas(w, 1.1, .014, p), fis(w+.1, 1.1, .007, p, 260, 900)) for w, p in ((c1-.45, -.3), (c2, .3))]; ogulp([(498, 1), (294, 1), (150, 2)], c1, .66, .060, .1)
    # üçüncü yol: sofra. Çocukluğunun ezgisi, altında babasının yayı
    kan(rast(KASIK), K3+.05, .58, .080, 0, 6, p=-.1); baba(rast([(498, 1.2), (386, 3)]), K3+.5, .70, .052, -.15, son=.9); dem(0, K3, 3.2, .020, atak=.6)
    x = s0('F16'); bs = k('F16', 'babasız'); ninni(KASIK[:8], x-.5, uyq(KASIK, x-.5, bs, 0, 8, .5, .8), .056, -.25, son=.4); ud(0, bs+.1, .13, 0, okt=-2)
    # 'ya doğruysa': okun telleri; ince yaylı yine yarıda kesilir. Sonra yalnız onun soluğu
    x = s0('F11'); kg, ib, bi, cn = k('F11', 'kâğıt'), k('F11', 'İbrahim'), k('F11', 'biliyordu'), k('F11', 'Bu canı'); mum_c(x-.8, s0('F19')-x, .006); tanbur(150, kg+.04, .17, 0, 5); tanbur(0, kg+.62, .15, 0, 6); ibr([(150, 1), (294, 1), (150, .9)], ib, (bi+.1-ib)/2.9, .042, .4, son=.05); ogul(rast([(702, 1.5), (792, .5), (702, 1), (498, 1.5), (386, 2)]), cn-.1, uyq([(0, 6.5)], cn-.1, k('F11', 'İsterse')+.6, 0, 99, .45, .8), .078, 0, son=.4); ogul(rast([(498, 1), (204, 1), (0, 3)]), k('F11', 'o alır')-.1, .62, .066, 0, son=.9)
    # iki yüz, aynı söz: önce sağdan, sonra soldan
    bb, bj = k('F09', 'Babam'), k('F09', 'Benim'); ogul(rast(YAPMAZ), bb-.05, .50, .078, .55, son=.6); baba(rast(YAPMAZ), bj-.05, .50, .074, -.55, son=.8)
    # iki çadır: KASIK'ın notalarını bölüşürler; biri birini çalar, öbürü ötekini. Oğlunun mumu sönünce onun notaları eksilir, ezgi delik deşik sürer
    x = s0('F19'); so = s1('F19')+2.6; g = s0('G02'); E_ = rast(KASIK); q = (so-.15-x-.1)/sum(d_ for _, d_ in E_[:12]); cirpi(x-1, g-x-3, .004); mum_c(x-.5, so-x+.4, .005)
    def bolus(t0, oglu, qq, n):
        t = t0
        for i, (c, d_) in enumerate(E_[:n]):
            if i % 2 == 0 and oglu: ogul([(c, d_)], t, qq, .070, .60, son=.22); ud(c, t, .10, .60)
            if i % 2 == 1: baba([(c, max(.8, d_))], t, qq, .068, -.60, son=.22); ud(c, t, .10, -.60)
            t += d_*qq
        return t
    bolus(x+.1, True, q, 12); t = bolus(so+.25, False, .74, 12); baba([(0, 3)], t, .8, .050, -.5, son=1.2)
    [adim_kar(so+.9+.62*i, .0045*(1-.05*i), -.2+.09*i) for i in range(11)]; ruzgar(so, g-so, .008, 260, 900, 39); [kus(t, g_, p, n) for t, g_, p, n in ((g-4.4, .006, .5, 2), (g-2.9, .009, -.5, 3), (g-1.2, .010, .3, 3))]
def g():
    k = kel; R = rast(KASIK); x = s0('G02'); mu = k('G02', 'Mustafa')
    # kenara konan kaftan; ak. Açılıştaki ezgi aynen
    kumas(x-2.2, .8, .014); hali_s(x-1.6, .020); kumas(x-.25, .6, .010); ogul(rast(GITTI), mu-.15, .72, .090, .1, son=.9); dem(0, x-.2, 4.4, .032, atak=1.4); kumas(mu+.3, 1.0, .012, .1); kus(x+1.2, .010, -.5, 2)
    # atlar yine önden: oyun havası, ama ağır ve alçak
    x = s0('G01'); O = .235; kus(x+2.6, .012, .6, 3); atyuru(x-.9, s0('G04')-x+.2, .036, -.3, .3); cingirak(x-.4, 3.4, .5, .003); n = max(1, int((s0('G04')-x+.2)/(9*O))); aksak(x-.7, n, O, .020); kan(OYUN, x-.7, O, .070, 0, 4*n, p=.2); [tanbur((0, 702, 498)[i % 3], x-.7+9*O*i, .13, -.2, 3) for i in range(n)]; dem(0, x-.8, 6., .016)
    # ordugâh: binlerce göz. Kalabalık susar; ağaç çiçek açarken bütün sazlar
    x = s0('G04'); ar = k('G04', 'Aralarında'); y = k('G04', 'Çiçek'); e = s1('G04'); uultu(x-1.2, ar-x+1.6, .022, 41); uultu(ar, y-ar+.6, .009, 42); atyuru(x-.8, ar-x+1., .044, -.1, .1, 1.24); dem(0, x-.6, y-x+.4, .030); vur_(x-.5, int((y-x+.3)/.74), .74, .034, 'dttt', son=2); baba(rast([(0, 2), (386, 1), (498, 3)]), x-.1, .78, .046, -.2); ezg(R, x-.3, .74, .15, 0, 8, p=-.1)
    T = y-.1; akor([pr(0)-24, pr(0)-12, pr(702)-12, pr(0), pr(386), pr(702)], T-.3, 5.0, .036, atak=1.9, birak=2.4); ogul(rast(CEVAP[:7]), T+.1, .72, .096, .05, son=1.3, parlak=.72); [kanun((702, 906, 1200, 1402, 1200, 906)[i % 6]-1200*(i % 12 > 5), T+.15*i, .036*(.45+.55*np.sin(np.pi*i/30)), -.5+.034*i) for i in range(30)]; ezg(R, T+.1, .72, .13, 0, 6, p=-.2); [kudum(T+.1+1.44*i, .036, 'd') for i in range(3)]; ninni(rast([(702, 1.5), (906, .5), (702, 1), (498, 2.5)]), T+1.0, .72, .040, -.4)
    # dizgin; sonra her perdede dünyadan bir ses eksilir
    x = s0('G05'); d_ = k('G05', 'dizgini'); uultu(x-.6, 5, .010, 43); ruzgar(x-.4, s0('G07')-x-.2, .010, 260, 1000, 45); at_nefes(d_+1.2, .024, .2); ud(294, d_+.1, .15, 0); [nal_kar(x-.1+d, .020) for d in (0, .3)]
    for i, (q, gg) in enumerate(((s0('G06')-.9, .011), (s0('G07')-.9, .005), (s0('G08')-.9, .002))): uultu(q, 5.5 if i == 0 else 3.6, gg, 44+i); [adim_tas(q+.1+.52*j, .024*(1-.15*i), .04*(-1)**j, .25) for j in range(3 if i != 1 else 6)]; ud((498, 294, 150)[i], q+.9, .17, 0, 3.4); oda(q, 7, .006+.003*i)
    kumas(s0('G07')-2.1, 1.1, .022); kumas(s0('G07')-.5, 1., .018); cingirak(k('G06', 'Kılıcını')+.8, .3, .15, .006); kumas(s0('G09')-2.0, 1.1, .022); x = s0('G09'); [adim_tas(x-.9+.52*j, .020, 0, .2) for j in range(3)]; oda(x, s1('G12')-x+6, .010); tanbur(0, x+.2, .18, 0, 7); tanbur(0, s0('G11')-.6, .10, 0, 7, sert=.2); tanbur(0, s1('G12')+.10, .20, 0, 8, sert=.25, okt=-2); ud(0, s1('G12')+.10, .18, 0, 4.5, okt=-2)                       # 'Oturuyordu': tek pes tel; son planda bir daha duyulacak
    e_ = s1('G12'); kumas(e_+1.35, 1.2, .038, .1); [adim_tas(e_+2.6+.55*j, .024*(1-.22*j), 0, .2) for j in range(4)]; kumas(e_+4.15, .9, .024)                     # perde düşer; sonra hiçbir ses yok
    # bekleyen at: yalnız dünya. Rüzgâr ve kuşlar yavaşça duyulur; kuş havalanırken ses yok
    calgi.GN = 1.5; B, r0, r1 = BK, RZ0, RZ1; oda(r0-.5, r1-r0+3, .010); ruzgar(B-3.4, 7, .016, 260, 1000, 50); ruzgar(B+.6, r0-B+.4, .036, 260, 1100, 51); cirpi(B+.6, r0-B-.7, .006); uultu(B+.2, r0-B-2.7, .006, 52, .8); [kus(bq(d), g_, p, n) for d, g_, p, n in ((4.2, .009, .7, 2), (10.4, .013, -.5, 2), (16.2, .014, -.5, 3))]; ari_s(bq(4.6), 4.6, .005, -.8, -.1, 210); at_nefes(bq(22.7), .016, -.2)
    ruzgar(r1, s0('G14')-r1+6, .017, 260, 800, 53); ruzgar(s0('G14')-1, s0('G16')-s0('G14')+4, .013, 260, 800, 54); calgi.GN = 1.                                     # rüzgâr döner, kuşlar dönmez
    x = s0('G13'); kumas(x-.5, 1.1, .010, .3); [adim_kar(x+.2+.48*j, .005, .3) for j in range(4)]; [nefes_s(x+d, g_, .2, s_) for d, g_, s_ in ((1.6, .036, .5), (2.75, .044, 1.3), (4.3, .026, 1.))]
    x = s0('G14'); y = k('G14', 'dizgininden'); pb = k('G14', 'babasının')-.1; [adim_kar(x-.6+.42*j+rg.uniform(-.05, .05), .018, .7-.1*j) for j in range(6)]; atyuru(y+.9, 2.7, .050, -.1, .2, 1.34); atyuru(y+4.9, max(.6, pb-y-4.9), .050, .2, .4, 1.34); atyuru(pb, s0('G15')-pb+.4, .054, 0, .1, 1.30)
    uultu(pb-.6, 4.6, .008, 60, .8); [kumas(pb+.3+.9*i, .4, .010, rg.uniform(-.6, .6)) for i in range(6)]; atyuru(s0('G15')+.3, s0('G16')-s0('G15')-.2, .038, .1, .4, 1.32)        # at geçtikçe uğultu susar; yalnız nal ve rüzgâr kalır
    x = s0('G16'); z = k('G16', 'bir at'); atyuru(x-.6, z-x+1.2, .034, -.5, .2, 1.3); [ud((702, 498, 294)[i], z+.9+.62*i, .11, -.2+.2*i, 3.6) for i in range(3)]; at_nefes(z+2.4, .014, .4)
def h():
    """Ordunun akşamı, şairin iki satırı, geri verilen mühür, boş minder. Mustafa'nın sazı artık yok."""
    k = kel; x = s0('H01'); ruzgar(x-2.4, s0('H02')-x+4, .026, 260, 900, 71); oda(x-1.5, s0('H02')-x+3, .010); mum_c(x-1, s0('H02')-x+1, .012); kasik_s(x+2.3, .034, .4, .85); hali_s(x+2.5, .04, .4); x = s0('H02'); md, y, z = k('H02', 'Meded'), k('H02', 'Bu cihanın'), k('H02', 'yıkıldı'); kalem_s(x-.2, 1.6, .010, .2); dem(0, md-.4, z-md+.4, .022, birak=.8); udk(SABA[:5], md-.05, uyq(SABA, md, z-.1, 0, 5, .5, .85), .16, p=-.1); gum(z+.3, .030, 48, 2.8); yayli(pr(0)-12, z+.1, 1.0, .030, -.3, .3, .9, .6); yayli(pr(-102)-12, z+.9, 2.4, .034, -.5, .7, 2., .6); kumas(z+.3, 1.2, .010, -.3)
    # mühür geri gelir, avuca düşer
    x = s0('I05'); su, am, ba = k('I05', 'suçladı'), k('I05', 'Ama'), k('I05', 'Babasıydı'); uultu(x-1.0, am-x+.8, .016, 72, .7); vur_(x-.8, int((am-x+.6)/.5), .5, .026, 'dtdt', 0, son=1); muhur_s(am+1.70, .060); cingirak(am+1.70, .12, .06, .006); kumas(ba-.05, .4, .012); baba([(0, 4.5)], ba+.10, .85, .070, 0, son=1.2); ud(0, ba+.12, .18, 0, 4.5, okt=-2)
    x = s0('I10'); c = k('I10', 'Cihangir'); oda(x-1.2, 9.5, .007); mum_c(x-.8, 8, .007); baba([(294, 1.5), (150, .5), (294, 1), (150, 1), (0, 1.5), (-204, 2.8)], c-.1, .76, .056, -.15, son=1.); kumas(c+.4, 1.2, .009, .2)
def i():
    k = kel; x = s0('I01'); an = k('I01', 'Annesi'); w = s0('I02'); z = k('I02', 'öldürdüler'); a0 = s0('I03')-5.4
    # Amasya: uzakta bir atlı; kadının mırıltısı onu görünce kesilir
    kus(x-1., .010, .5, 2); ruzgar(x-1.2, 7.5, .009, 260, 1100, 81); at_yur(x-.9, an-x+1.6, .30, .020, -.5, -.1, e=lambda v: .3+.7*v); ninni(KASIK[:4], x-.9, .68, .056, -.3, son=.3); tanbur(150, k('I01', 'gitme')+.06, .15, 0, 6)
    # torunuyla sofrada: mırıltı, tahta atın tıkırtısı. Sonra hiçbir şey
    oda(w-1, a0-w+1, .007); [hali_s(w+.2+.30*j, .030*(1 if j % 2 else .65), .25) for j in range(int((z-1.3-w)/.30))]; ninni(KASIK[:7], w-.5, uyq(KASIK, w-.5, z-1.2, 0, 7, .5, .84), .046, -.35, son=.3); ud(0, z+.20, .12, 0, 4.5, okt=-2)
    # fidan, mevsimler; mırıltı ağaçla birlikte büyür. Bir bahar çiçek açar
    dk = a0+1.5; E2 = k('I03', 'ödeyemedi')-.2; so = k('I03', 'sonunda'); hali_s(dk-.2, .05, .1); hali_s(dk+.3, .035, .1); kumas(dk-.5, .6, .012, .1); ninni(KASIK, dk+.4, uyq(KASIK, dk+.4, E2+.4, 0, 99, .55, .84), .082, -.15); D = (E2-dk)/7; [ud((0, 498, 294, 150, 294, 498, 386)[j], dk+D*(j+.35), .13, .2*(-1)**j, 3.6) for j in range(7)]; [ruzgar(dk+D*(j+.55), .9, .011, 300, 1500, 82+j) for j in range(7)]; dem(0, dk+1.5, E2-dk-1., .018)
    akor([pr(0)-12, pr(702)-12, pr(0), pr(386)], E2-.1, max(1.6, so-E2+.2), .028, atak=.8, birak=1.6); [kanun((702, 386, 204, 0, 498, 386, 906)[j], E2+.1+.20*j, .034*(1-.03*j), -.3+.08*j) for j in range(7)]
    # iki kelime: genç babanın mektubundaki ezgi
    m, o2, e = k('I03', 'Merhum'), k('I03', 'oğlum', 0), s1('I03'); kagit_s(so-.3, .8, .011); kalem_s(so+.7, max(.5, m-so-1.), .009, .2); tanbur(498, m+.05, .15, -.1, 5.5, sert=.3); tanbur(386, o2+.10, .17, .1, 7, sert=.3); kagit_s(e+.1, .7, .008, -.3); baba(rast([(498, 1.5), (702, 1.2), (498, 1), (386, 3)]), e+.55, .74, .064, -.1, son=1.2)
def h2():
    """Defter, kese, kâğıdı okuyan baba, tek kişilik sofra: neredeyse sessiz. Cevap ezgisi kararmış perdede başlar, yarıda kalır."""
    k = kel; x = s0('H06'); T0, T1 = k('H06', "Mustafa'ya")-.1, k('H06', 'Bulamadım')+.25; oda(x-1, s0('I06')-x+.6, .008); mum_c(x-.8, s0('I06')-x, .005); baba(SABA[:4], x-.1, .74, .052, -.15, son=.5); [yaprak_s(T0+(T1-T0)*(j/6)**(1/.92), .30, .022*(1-.06*j), .2-.06*j) for j in range(6)]                       # sonra boş yaprak: ses yok
    x = s0('I06'); q = k('I06', 'bir kâğıt'); o = k('I06', 'Okun'); oda(x-2.2, s0('J03')-x+.6, .008); kumas(x+.5, .7, .010); kagit_s(q, .45, .008); kagit_s(o+.35, .9, .008); ud(150, k('I06', 'ucundaki')+.05, .14, 0); ud(0, s1('I06')+.15, .13, 0, 4., okt=-2)
    y = k('I07', 'okumuş'); w = k('I07', 'o yine'); T = s1('I07')+1.9; kagit_s(k('I07', 'Babası')-.1, .8, .009); [kagit_s(y+.7+.5*j, .18, .003, .1) for j in range(7)]; mum_c(x+7, T-x-6.5, .006); baba([(894, 1.5), (1098, .5), (894, 1.2), (792, 2.2)], w+.1, .78, .060, -.05, son=.35); kumas(T+.5, .6, .008); kagit_s(T+1.2, .35, .006); kasik_s(T+1.60, .020, .1, .9); tanbur(386, s1('J01')+.55, .14, .1, 7, sert=.25)        # soruya üçüncü kaşığın sesi karşılık verir
def j():
    k = kel; x = s0('J03'); sf, k3 = k('J03', 'sofrayı'), k('J03', 'bir satır')
    # renk döner: sayfadaki minyatür. Kâğıdın katı açılır
    dem(0, x-1.2, s0('J04')-x+1., .022, atak=2.2); kan(rast(KASIK), x-.9, .66, .066, 0, 6, p=-.2); ezg(rast(KASIK), x-.9, .66, .10, 0, 6, p=.1); kagit_s(k3-.05, 1.0, .013); kanun(906, k3+1.0, .045, .2); kanun(1200, k3+1.25, .045, .25)
    # perde açılır, çocuk girer: Mustafa'nın sazı geri gelir
    x = s0('J04'); y = s0('J05'); kus(x-1.6, .012, .6, 3); kumas(x-.35, 1.2, .024); [adim_tas(x+.4+.34*q, .014, 0, .2) for q in range(5)]; ogul(rast([(702, 1), (906, .5), (996, 1), (702, 1), (498, 2)]), x+.25, .58, .066, -.2, parlak=.8, son=.5); kan(rast([(0, 1), (386, 1), (702, 1), (386, 1), (702, 2)]), x+.25, .58, .055, p=-.3); dem(0, x-1, y-x+1.2, .026, atak=1.4)
    # baba ayağa kalkar, çocuk koşar. Ezgi ilk kez sonuna yaklaşır; son notası gelmez
    z = k('J05', 'ayağa')-.5; e = s1('J05'); j6 = s0('J06'); C = rast(CEVAP); kumas(z, 1.4, .012); dem(0, y-.4, j6-y+.2, .032, atak=2.); baba([(498, 1), (702, 1.4)], y+.2, .7, .050, -.1, son=.4); t0 = z+.2; q = (j6-.9-t0)/13.2; E_ = C[:10]+[(C[10][0], 3.2)]; baba(E_, t0, q, .070, -.15, son=1.2); ogul(E_, t0, q, .074, .15, parlak=.6, son=1.2); ezg(C, t0, q, .12, 0, 11, p=-.1); [kanun(c+1200*(c < 300), t0+q*(.5+i), .042, .25) for i, c in enumerate((702, 498, 386, 702, 906, 702, 498, 386, 498, 386, 702))]; [kudum(t0+i*q*.5, (.036, .014, .022, .014)[i % 4], 'dttt'[i % 4], .1) for i in range(int((j6-1.6-t0)/(q*.5)))]
    akor([pr(0)-12, pr(0), pr(702), pr(386)+12], e+.6, j6-e-1.0, .026, atak=2.0, birak=1.8); [titrek(c, e+t_, 1.5, .032, p_) for c, t_, p_ in ((702, 1.9, -.3), (996, 3.6, .3))]; [adim_tas(e+1.6+.36*q_, .013, 0, .2) for q_ in range(7)]; hali_s(e+2.12, .11, -.2); hali_s(e+2.36, .05, -.2); kumas(e+3.7, 1.1, .012)          # tahta at düşer; kucaklaşma
    # J06: gidiş ezgisi; ezginin eksik son notası 'gitti'de yere iner
    gt = k('J06', 'gitti'); ou = k('J06', 'o sabah'); be = k('J06', 'beyaz'); dem(0, j6-.9, gt-j6+4.4, .030, atak=1.2); ogul(rast([(498, be-ou-.1), (702, gt-be-.05), (996, 1.3), (386, .9), (0, 3.4)]), ou-.1, 1., .084, .1, son=1.3); baba(rast([(498, gt-be), (386, 2.2), (0, 3.4)]), be, 1., .060, -.15, son=1.3); tanbur(0, gt+2.25, .18, 0, 7); [adim_tas(j6-.6+.60*i, .011, .05*(-1)**i, .2) for i in range(int((s1('J06')+2.2-j6)/.60))]; hali_s(k('J06', 'sabah')+.52, .05, -.2)
    # perde kendiliğinden aralanır: arkada oturan gölge. 'Oturuyordu'nun teli. Girer; kumaş durulur
    kl = s1('J06')+2.4; kumas(kl, 1.3, .026); tanbur(0, kl+1.0, .20, 0, 8, sert=.25, okt=-2); ud(0, kl+1.0, .18, 0, 4.5, okt=-2); [adim_tas(kl+3.4+.56*i, .020*(1-.2*i), 0, .2) for i in range(4)]; kumas(kl+4.9, .9, .022); [kumas(kl+6.1+1.3*i, 1.0, .010*(1-.3*i), .1*(-1)**i) for i in range(3)]; oda(s1('J06')+1, s0('K01')-s1('J06'), .008)
def k_son():
    """Kapalı, sallanan perdenin önünde soru. Sonra kart: üç kaşık, iki saz aynı ezgide."""
    x, e1, y, E = s0('K01'), s1('K01'), s0('K02'), s1('K02'); R = rast(KASIK); sn = kel('K01', 'sen'); oda(x-.6, y-x, .008); kumas(x+.6, 1.5, .008); kumas(sn-.1, 1.0, .010); akor([pr(0), pr(702), pr(906)], sn, 2.6, .014, atak=1.2, birak=2.2); [tanbur(c, y-3.0+.62*i, .11, -.2+.2*i, 6.5, sert=.2) for i, c in enumerate(U3)]; q = .74
    dem(0, y+.4, SONU-y-2.4, .016, atak=2.5); kagit_s(y-.6, .7, .008); ezg(R, y+.3, .84, .10, 0, 4, p=-.1); ezg(R, E+.3, .80, .11, 0, 13, p=-.1); baba(rast(KASIK), E+.3, .80, .036, -.2, son=1.2); ogul(rast(KASIK), E+.3, .80, .040, .2, son=1.2); [kasik_s(SONU-2.4+.5*i, .05, -.2+.2*i, 1+.06*i) for i in range(3)]
def taban():
    """Filmin altındaki oda tonu: hiçbir yer kopuk ses gibi ölü kalmasın. Perde indikten sonraki sessizlik ve çocuğun boş yeri bunun dışındadır."""
    t = 0.; yok = [(s1('G12')+4.6, BK-1.2), (kel('I02', 'öldürdüler')+.6, s0('I03')-5.2)]
    while t < SONU-1: d_ = min(24., SONU-t); (_s_oda(t, d_+.8, .010) if not any(a_ < t+d_ and t < b_ for a_, b_ in yok) else [_s_oda(u, v-u, .010) for u, v in dis(t, t+d_+.8, yok) if v-u > 1.7]); t += d_
def dis(a_, b_, yok):
    L = [(a_, b_)]
    for u, v in yok: L = [q for x, y in L for q in ((x, min(y, u)), (max(x, v), y)) if q[1] > q[0]]
    return L
def _s_oda(t, s, g): oda(t, s, g)
def lerp_(a_, b_, u): return a_+(b_-a_)*u
R_ = rast(KASIK)
