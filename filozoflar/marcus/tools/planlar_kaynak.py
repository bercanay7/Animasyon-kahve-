"""Plan listesi kaynağı (Marcus; yönetmen: ana oturum). Çalıştır: python3 tools/planlar_kaynak.py
Çıktı: planlar.json, planlar.js (window.PLAN), planlar.md. Çapa yazımı film.js A() ile aynı: 'B02', 'B02@kelime', 'B02@kelime#1', '+0.4'.
Denetimler: çapa çözülüyor mu, planlar zaman sırasında mı, ardışık iki plan aynı ölçekte mi, 5 sn'yi aşan eylemsiz aralık, levha ≤ 8 sn.
Üslup (K3, merkez onayı 2 Aralık): Roma freski (Pompei kırmızısı, okra, açık zemin; koyu profil siluetler). Vazo kırmızı figür yalnız duvarda küçük çerçeveli Yunan resmi (F15–F16).
Görüntü kuralı: yazı yalnız Marcus'nın elinden çıkar (mumlu tablete kazınan Latince); "hayatın görüntüsü" duvar panelleri."""
import json, re, os, unicodedata
def norm(w):
    w = w.replace('I', 'ı').replace('İ', 'i').lower().replace('â', 'a').replace('î', 'i').replace('û', 'u')
    return re.sub(r'[^\wçğıöşü]', '', w)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tl = open(os.path.join(ROOT, 'timeline.js'), encoding='utf-8').read()
CUES = json.loads(re.search(r'window\.CUES = (\{.*?\});', tl, re.S).group(1))
WORDS = json.loads(re.search(r'window\.WORDS = (\[.*?\]);', tl, re.S).group(1))
DUR = float(re.search(r'window\.DUR\s*=\s*([\d.]+)', tl).group(1))
SETLER = {
 'CADIR': "Tuna ordugâhında Marcus'un çadırı (kapı C1/C2): açık krem bez, kandil tek sıcak odak, küçük masa, papirüs rulo; kapı aralığında akşam ırmağı. Marcus LK_MAR (küçük sıcak göz eyeLine, kısa bukle curlJit), kollar bükük, öne uzanmaz",
 'DEFTER': "Defter yakın planı (kapı Y): papirüs rulo, kamış kalem, kapalı avuç; Yunan büyük harfleri satır satır, kandil ışığında. Yazı yalnız burada (görüntü kuralı)",
 'MANGAL': "Mangal ve mühürlü bağlı tomar demeti (kapı E): üç tomar + bir kapalı tablet, kordonlu; hiç açılmaz. Alev tek renk. Kitap yakma okunmasın (az sayıda, kitap yok)",
 'ORDUGAH': "Tuna kıyısında ordugâh, duvarda çerçeveli fresk panosu (kapı R): ırmak, palisat, Roma çadırları, vexillum (kısa çubuk, haç değil), dağınık askerler (saf değil)",
 'ROMA': "Roma (fresk dünyası, Seneca'nın duvarları): çocukluk evinin odası (yerde yatan çocuk, küçük yatak, anne), saray, sokak ve meydan (veba arabaları uzakta; satışa çıkan eşyalar), dönüşte kalabalık. Kalabalık sırasız, siluetler değmez",
 'ISYAN': "Doğu: çöl kenarında ordu kampı ve yol (fresk panosu); general Avidius Cassius (sakallı, Marcus'tan ayrışan: kısa saç, miğfersiz pelerinli); haberci atlı; yüzbaşı ve subay uzak siluet. Kan yok",
 'KONUSMA': "Tuna ordugâhında askerlerin önünde Marcus elindeki yazılı konuşmayı okur (tablet ya da rulo iki elde, kollar bükük; kol öne UZANMAZ: Roma selamı); askerler dağınık",
 'SENATO': "Senatoya giden mektup: Marcus masada yazar (rulo mühürlenir), haberci götürür; senato salonu fresk panosu, sıralar dağınık",
 'DIO': "Tarihçi Dio'nun masası (bir kuşak sonra): rulolar, kandil, kendi elinden Yunanca yazı (yalnız künye satırı); Dio sakallı, yaşlı, Marcus'tan ayrışır. Okuyucu sahnesi",
 'ATINA': "Atina: stoa ve sütunlar, felsefe okullarının kürsüleri (dört kürsü: biri Aristoteles'in okulu, Peripatos: yürüyen hoca ve öğrenciler); fresk panosu",
 'OLUM': "Ordugâhta ölüm döşeği: çadır içi, yatak, örtü göğüste (yüz açık), nöbetçi subay kapıda, Commodus genç (sakalsız, kısa saç, karikatür kıvırcık yok). Ağızlar düz; sonunda baş örtülür (HA 28.9) ama yüz yakın planda örtülmez",
 'HERKUL': "Commodus'un Roma'sı (son fatura, kısa): Herkül kılığında genç imparator (aslan postu, lobut; Capitolium büstünün kompozisyonu, kendi çizimimiz), altın heykel kaidesi, takvim levhası. Arena YOK (film çağrışımı). Altın rengi burada pas tonuna döner",
 'YOLCULUK': "Defterin yolculuğu: (1) hatip kürsüsü (4. yy), (2) Bizanslı kitap meraklısının masası (kandil, eski dağılan nüsha + yeni nüsha; dinî simge yok: haç, hale, ikon yok), (3) 1559 Zürih baskı atölyesi (pres: vida ve kol haç okunmasın), (4) kayıp el yazması rafta boş yer, (5) bugün açık bir kitap sayfası (başlık ΤΑ ΕΙΣ ΕΑΥΤΟΝ, telifli kapak yok)",
 'SON': "Son: çadırda kandil ve defter; okunmadan yanan mektuplarla iç içe geçiş; son soru; son 20 sn bitiş ekranı (büyük öğe oynatma listesi; orta-sağ ve üst boş, alt bant temiz)",
}
SAHIP = {'A': 'SAHİP-1', 'B': 'SAHİP-1', 'C': 'SAHİP-1', 'D': 'SAHİP-2', 'E': 'SAHİP-2', 'F': 'SAHİP-3', 'G': 'SAHİP-3'}
CUT = {'type': 'cut'}
def FADE(d=.6): return {'type': 'fade', 'dur': d, 'end': True}

# (çapa, set, ölçek, ne, [(çapa, eylem)], geçiş, ekran yazısı, hassasiyet)
P = [
 # ── A · Kanca (kapak A 0:00–0:04 çadır + kendine; kapak B ~0:12 mangal) ──
 ('A01-0.3', 'CADIR', 'orta', "İlk kare (kapı C1): çadırda Marcus küçük masada papirüse yazıyor; kandil tek sıcak odak; kapı aralığında ırmak", [('A01@Kandil', "kandil parlar"), ('A01@yazıyor', "kalem iner, satır başlar")], CUT, "", "Kollar bükük; kandil başın önünde (hale değil)"),
 ('A02', 'DEFTER', 'yakın', "Defter (kapı Y): ΟΡΑ ΜΗ / ΑΠΟΚΑΙΣΑΡΩΘΗΙΣ / ΜΗ ΒΑΦΗΙΣ satır satır", [('A02@Sakın', "ikinci satır başlar"), ('A02@Sezarlaşma', "kalem durur (0,45 sn)"), ('A02@İmparator', "üçüncü satır")], CUT, "", ""),
 ('A03', 'CADIR', 'geniş', "Çadır, geri çekilmiş (kapı C2): Marcus başını kaldırır; kapı kanatları rüzgârla şişer", [('A03@Marcus', "baş kalkar"), ('A03@ihanet', "kapı kanatları şişer, alev eğilir")], CUT, "", ""),
 ('A03@mektuplarını-0.3', 'MANGAL', 'ayrıntı', "Mangal (kapı E): mühürlü demet korların üstünde", [('A03@okumadan', "duman yükselir"), ('A03@yok', "alev tutuşur")], CUT, "", "Kitap yakma okunmasın; el yok"),
 ('A04', 'MANGAL', 'yakın', "Alev demeti sarar; mühürler (kırmızı balmumu yok: koyu kordon düğümleri) kararır", [('A04@Adlarını', "kordon düğümü alevde kararır, açılmaz"), ('A04@istemeyecek', "kamera alevden yukarı kalkar, duman")], CUT, "", "Mühür kan damlası gibi okunmasın: kırmızı yok"),
 ('A05', 'DEFTER', 'ayrıntı', "Defterin kenarı, kandil; papirüs yavaşça sarılır", [('A05@defterine', "kalem bırakılır"), ('A05@okuyan', "papirüs sarılır, kandil kısılır")], FADE(.6), "", ""),
 ('A06', 'YOLCULUK', 'orta', "Bugün: masada açık bir kitap (sayfa başında ΤΑ ΕΙΣ ΕΑΥΤΟΝ), bir okurun eli sayfayı çevirir (koyu siluet, yüz kadraj dışı)", [('A06@Kendime', "sayfa çevrilir"), ('A06@nasıl', "kamera sayfadan kalkar, sayfadaki Yunanca satırlar papirüs çizgisine döner")], FADE(.6), "", "Telifli kapak ve çeviri metni yok"),
 # ── B · Filozof çocuk ──
 ('B01', 'ROMA', 'geniş', "Roma, Caelius tepesinde bir ev (fresk duvar panosu): avlu, sütunlar; içeride bir oda", [('B01@çocuk', "kamera odaya girer"), ('B01@pelerini', "çocuk kaba pelerini omzuna alır")], FADE(.6), "künye: Historia Augusta, Marcus 2.6", ""),
 ('B01@yerde', 'ROMA', 'orta', "Oda: on bir yaşında çocuk yerde, pelerine sarılı, yatar; yanında rulolar", [('B01@yatıyor', "çocuk yere uzanır, pelerini çeker")], CUT, "", "Yerde yatan figür ölü okunmasın: başı kalkık, gözü açık, rulo elinde"),
 ('B02', 'ROMA', 'yakın', "Anne kapıda (sıcak tenli kadın figürü), elinde post", [('B02@yalvarınca', "anne eğilir"), ('B02@post', "küçük yatağa post serilir, çocuk oturur")], CUT, "", "Figürler değmez"),
 ('B03', 'ROMA', 'orta', "Yıllar sonra: genç adam Marcus (ince sakal), yaşlı hoca (adsız) kitaplığından bir rulo uzatır", [('B03@armağan', "rulo el değiştirir (iki el rulonun iki ucunda; eller değmez)"), ('B03@Epiktetos', "rulo açılır: Yunanca satırlar")], CUT, "", "Uzatılan kol bükük, öne düz uzanmaz"),
 ('B04', 'DEFTER', 'ayrıntı', "Defterin ilk sayfası: kısa satırlar alt alta (teşekkür listesi), kandil", [('B04@unutmuyor', "kalem bir satırı bitirir"), ('B04@listesi', "kamera satırlar boyunca aşağı kayar")], CUT, "", ""),
 ('B05', 'ROMA', 'geniş', "Saray: imparatorun (adsız, sakallı yaşlı) önünde genç Marcus; arkada fresk duvar", [('B05@varisleri', "imparator başını Marcus'a çevirir"), ('B05@korkuyor', "Marcus bir adım geri çekilir, başını eğer")], CUT, "künye: HA, Marcus 5.3–6", "Taç koyma ve kutsama jesti yok"),
 ('B06', 'ROMA', 'orta', "161: tahtta Marcus (sakal dolgun); yerde hâlâ kaba pelerin katlı duruyor", [('B06@161', "defne tacı kendi elinde, başına koyar"), ('B06@çocuk', "kamera yerde katlı pelerine iner")], CUT, "", "Defne + kol: kol bükük, düz uzanmaz (selam)"),
 # ── C · Veba ve savaş ──
 ('C01', 'ROMA', 'yakın', "Saray terasında Marcus (profil, yakın), elinde rulo; arkada kent", [('C01@felsefe', "rüzgâr ruloyu elinden kaydırır, Marcus kente döner")], CUT, "", ""),
 ('C02', 'ROMA', 'orta', "Roma sokağı uzaktan (fresk panosu): kapılar kapalı, araba örtülü yükle yavaşça geçer", [('C02@salgın', "kapılar birer birer kapanır"), ('C02@arabalarla', "örtülü araba geçer (yük örtülü, beden görünmez)")], CUT, "künye: HA, Marcus 13.3", "Ceset görünmez; örtüler düz, kefen biçimi yok; kalabalık değmez"),
 ('C03', 'ORDUGAH', 'geniş', "Tuna panosu: karşı kıyıdan küçük siluetler sallarla geçer", [('C03@kuzeyden', "sallar suya iner"), ('C03@geçiyor', "sallar ırmağın ortasında")], CUT, "", "Silah kalkık değil"),
 ('C04', 'ROMA', 'orta', "Meydan: masalarda saray eşyaları (vazo, kandil, süs kutusu), alıcılar sırasız; Marcus kenarda", [('C04@vergi', "hazine sandığı açılır, boş"), ('C04@süslerini', "bir alıcı bir kolyeyi kaldırır"), ('C04@satışa', "Marcus başını çevirir")], CUT, "künye: HA, Marcus 17.4", ""),
 ('C05', 'ORDUGAH', 'geniş', "Ordugâh panosu (kapı R): kamera panodan ırmağa iter", [('C05@Tuna', "kamera iter"), ('C05@ordugâhlarda', "vexillum dalgalanır, duman")], FADE(.5), "", "Vexillum: haç okunmasın"),
 ('C06', 'DIO', 'orta', "Okuyucu ekimi: bir kuşak sonra Dio masasında yazar (kandil, rulolar)", [('C06@Dio', "Dio kalemi kaldırır"), ('C06@zayıf', "geçiş: rulodan çadıra")], CUT, "künye: Cassius Dio, Roma Tarihi 72.6", ""),
 ('C06@soğuğa', 'CADIR', 'yakın', "Çadırda Marcus pelerine sarınmış; masada az ekmek; kandil", [('C06@yiyor', "ekmekten küçük bir parça koparır"), ('C06@geceleri', "kapı aralığında gece mavisi koyulaşır (zemin açık kalır)")], CUT, "", "Karanlık zemin yok"),
 ('C07', 'KONUSMA', 'orta', "Ordugâh mahkemesi: Marcus oturur, önünde iki davacı (dağınık), katip", [('C07@davaları', "davacı tablet uzatır (kol bükük)"), ('C07@gün', "kandil yanar, gün kararır")], CUT, "", "Kollar bükük"),
 ('C08', 'DEFTER', 'ayrıntı', "Defter: bir bölümün sonunda kısa yer notu ΤΑ ΕΝ ΚΟΥΑΔΟΙΣ ΠΡΟΣ ΤΩΙ ΓΡΑΝΟΥΑΙ yazılır", [('C08@sonunda', "kalem son satıra iner"), ('C08@Granua', "satır biter")], CUT, "", ""),
 ('C09', 'ORDUGAH', 'geniş', "Pano: Carnuntum (taş kale duvarı, ırmak); köşede küçük harita işareti yok, yalnız manzara", [('C09@Carnuntum', "kamera kaleye kayar"), ('C09@Viyana', "ırmak boyunca uzanan uzak tepeler")], CUT, "", ""),
 ('C10', 'DEFTER', 'yakın', "Papirüste bir örümcek ağı çizimi değil: gerçek küçük örümcek çadır direği yok, masanın köşesinde ağ; kandil ışığında", [('C10@örümcek', "örümcek ağda iner")], CUT, "", "Ağ hedef/mandala gibi okunmasın: asimetrik"),
 ('C11', 'ORDUGAH', 'orta', "Fresk panosu üçlü: sinek ağda, avcı ve tavşan, avcı ve yaban domuzu; sonra Tuna kıyısında esir Sarmat siluetleri (uzak)", [('C11@tavşan', "panolar sırayla aydınlanır"), ('C11@domuzu', "ikinci pano"), ('C11@Sarmatları', "son pano: ordunun önünde Sarmatlar")], CUT, "", "Esir sahnesinde şiddet yok, zincir yok"),
 ('C12', 'CADIR', 'yakın', "Marcus kalemi kaldırır, başı hafif eğik", [('C12@soyguncu', "kalem durur, kandil kıpırdar")], CUT, "", "Ağız düz"),
 ('C13', 'ORDUGAH', 'geniş', "Ordunun başında atlı Marcus (yandan, profil; kol aşağıda dizginde)", [('C13@başında', "ordu yürür (araclar/hareket)"), ('C13@kendini', "Marcus durur, kamera yakınlaşır")], CUT, "", "Atlı heykel kompozisyonu yok; kol öne uzanmaz"),
 ('C14', 'ORDUGAH', 'orta', "Ordu ırmağa doğru ilerler; vexillum", [('C14@bırakmıyor', "Marcus atı yeniden yürütür")], CUT, "", ""),
 ('C15', 'DEFTER', 'yakın', "Defter: Epiktetos'un notlarından bir cümle kopyalanır (iki rulo yan yana)", [('C15@Epiktetos', "eski rulo açılır"), ('C15@öperken', "kalem yazar"), ('C15@öleceksin', "kalem durur")], CUT, "künye: Kendime Düşünceler XI.34", ""),
 ('C16', 'ROMA', 'geniş', "Saray bahçesi: küçük çocuk siluetleri birer birer solar; yalnız biri kalır ve büyür (çocuk Commodus)", [('C16@kaybetti', "siluetler solar (mezar, tabut yok)"), ('C16@Commodus', "kalan çocuk büyür: genç Commodus (sakalsız, kısa düz saç)")], CUT, "", "Mezar ve kefen yok; çocuk figüründe karikatür göz/saç yok"),
 # ── D · İhanet ──
 ('D01', 'CADIR', 'orta', "Çadır: Marcus rulosunu sarar; kapı aralığına bakar", [('D01@ihanetle', "kapı kanadı açılır, haberci gölgesi")], CUT, "", ""),
 ('D02', 'ISYAN', 'geniş', "Doğu: kum rengi tepeler, ordu kampı; general Avidius Cassius çadır önünde", [('D02@175', "kamera generale iter"), ('D02@Cassius', "general başını kaldırır")], FADE(.5), "", ""),
 ('D03', 'ISYAN', 'orta', "Atlı haberci gelir; general mor pelerin alır", [('D03@ölmüş', "haberci başını eğer"), ('D03@ilan', "askerler generalin çevresinde toplanır (sırasız); general pelerini omzuna alır")], CUT, "", "Kalabalıkta selam yok (kollar aşağıda)"),
 ('D04', 'ISYAN', 'yakın', "General ikinci haberciyi dinler; yüzü dönmez", [('D04@ölmemiş', "ikinci haberci gelir"), ('D04@dönmüyor', "general sırtını döner, kampa yürür")], CUT, "", ""),
 ('D05', 'KONUSMA', 'geniş', "Tuna ordugâhı: Marcus askerlerin önünde, iki elinde yazılı konuşma; askerler dağınık", [('D05@okuyor', "rulo açılır, okur"), ('D05@Dio', "geçiş: Dio'nun rulosu"), ('D05@kalemiyle', "Dio yazar")], CUT, "künye: Cassius Dio 72.23–26", "Kol öne UZANMAZ (Roma selamı); iki el ruloda"),
 ('D06', 'KONUSMA', 'orta', "Marcus okur; arkada askerler", [('D06@korktuğu', "Marcus başını rulodan kaldırır"), ('D06@öldürmesi', "rüzgâr ruloyu kıpırdatır")], CUT, "", ""),
 ('D07', 'KONUSMA', 'yakın', "Marcus'un yüzü (profil), sakal", [('D07@ödülü', "göz kapağı iner (ağır kırpış)")], CUT, "", "Göz küçük sıcak; ağız düz"),
 ('D07@kendisine', 'KONUSMA', 'geniş', "Askerler dinler; vexillum", [('D07@affetmeyi', "bir asker kalkanını indirir; kamera geri çekilir")], CUT, "", ""),
 # ── E · Okunmayan mektuplar ──
 ('E01', 'CADIR', 'orta', "Çadır: haberci kapıda; Marcus ayağa kalkar", [('E01@haber', "haberci içeri bir adım")], CUT, "", ""),
 ('E02', 'ISYAN', 'geniş', "Doğu yolu, uzak siluet: yaya general, iki atlı yaklaşır", [('E02@yüzbaşının', "atlı yaklaşır"), ('E02@bitirmiş', "toz bulutu; figürler toz içinde kaybolur")], CUT, "künye: Cassius Dio 72.27", "Şiddet görünmez: toz; kan yok"),
 ('E03', 'CADIR', 'orta', "Çadırın önü: iki asker örtülü bir sepetle gelir; Marcus kapıda başını çevirir", [('E03@götürüyorlar', "askerler yaklaşır"), ('E03@dayanamıyor', "Marcus başını çevirir"), ('E03@gömülmesini', "Marcus el işaretiyle durdurur (kol bükük, avuç aşağı); askerler geri döner")], CUT, "", "Baş görünmez; sepet örtülü; avuç aşağı (selam değil)"),
 ('E04', 'CADIR', 'yakın', "Marcus masada, yalnız; kandil; defter kapalı", [('E04@bedeli', "kandil alevi küçülür"), ('E04@alındı', "Marcus elini defterin üstüne koyar")], CUT, "", "Ağız düz"),
 ('E05', 'CADIR', 'geniş', "Askerler bir sandık getirir; sandık açılır: bağlı yazılar", [('E05@sandıklarında', "sandık açılır"), ('E05@getiriliyor', "yazılar masaya konur")], CUT, "", ""),
 ('E06', 'MANGAL', 'ayrıntı', "Mangal: yazılar ateşe gider (Dio: yok etti; görüntü yakmaz: demet korlara bırakılır, karartılır)", [('E06@okumuyor', "el demetin üstünde durur, açmaz"), ('E06@yok', "demet korlara bırakılır")], CUT, "", "El koyu siluet, avuç kapalı"),
 ('E07', 'DIO', 'yakın', "Dio yazar: 'nefret' satırı (yalnız künye)", [('E07@nedenini', "Dio kalemi mürekkebe batırır"), ('E07@nefret', "kalem durur")], CUT, "künye: Cassius Dio 72.29.2", ""),
 ('E08', 'ISYAN', 'orta', "Suriye'de bir komutan çadırda sandığı bulur, kapağı açmadan götürür", [('E08@komutanı', "komutan sandığı bulur"), ('E08@kaldırdı', "sandığı kapalı hâliyle taşır (araclar/hareket)")], CUT, "", ""),
 ('E08@İki', 'MANGAL', 'yakın', "Ammianus'un anlatısı: mühürlü demet açılmadan alevde (kapak B'nin karesi)", [('E08@mühürleri', "demet yakın"), ('E08@yakıldı', "alev demeti sarar")], CUT, "künye: Ammianus Marcellinus XXI.16.11", "Kitap yakma okunmasın"),
 ('E09', 'MANGAL', 'ayrıntı', "Kor ve kül; duman yükselir, boş mangal", [('E09@bilmiyoruz', "alev söner"), ('E09@bilmiyor', "son duman kıvrılır")], FADE(.6), "", ""),
 ('E10', 'SENATO', 'orta', "Çadırda Marcus mektup yazar; boş bir sedir örtülü (karısı adsız; yüz yok)", [('E10@karısı', "kamera örtülü boş sedire kayar"), ('E10@senatoya', "rulo mühürlenir"), ('E10@öldürülmesin', "haberci ruloyu alır")], CUT, "", "Örtü kefen değil: boş sedir, katlı örtü"),
 ('E11', 'SENATO', 'geniş', "Senato salonu (fresk panosu): senatörler sırasız; rulo okunur", [('E11@saltanatımda', "okuyan senatör ruloyu açar"), ('E11@sizinkiyle', "senatörler birbirine döner")], CUT, "", "Siluetler değmez"),
 ('E12', 'DIO', 'ayrıntı', "Dio'nun rulosunda tek bir kelime (künye düzeyinde, okunaksız Yunanca)", [('E12@nankör', "kalem kelimenin altını çizer")], CUT, "künye: Cassius Dio 72.27.1", ""),
 ('E13', 'DEFTER', 'yakın', "Defter: IX.42'den bir satır yazılır", [('E13@sayfa', "kalem iner"), ('E13@dön', "kalem durur, kamera Marcus'un eline kayar"), ('E13@sendin', "el kalemi bırakır")], CUT, "künye: Kendime Düşünceler IX.42", ""),
 # ── F · Doğan güneş ──
 ('F01', 'ATINA', 'geniş', "Atina (fresk panosu): Akropolis silueti, stoa", [('F01@Atina', "kamera stoaya iter")], FADE(.6), "", ""),
 ('F02', 'ATINA', 'orta', "Dört kürsü: biri Peripatos (yürüyen hoca ve öğrenciler)", [('F02@hocalar', "kürsülere birer hoca oturur"), ('F02@Aristoteles', "yürüyen hoca ve öğrenciler öne çıkar")], CUT, "künye: Cassius Dio 72.31; Philostratos, Sofistlerin Hayatları II.2", ""),
 ('F03', 'ROMA', 'geniş', "Roma, meydan: kalabalık (sırasız); Marcus kürsüde", [('F03@Sekiz', "kalabalıktan eller sekizi gösterir (parmak sayısı: açık avuçlar, yumruk yok)"), ('F03@altın', "kamera Marcus'a döner")], CUT, "künye: Cassius Dio 72.32", "Kalkık kollar selam okunmasın: dirsekler bükük, avuçlar açık, farklı yükseklikte"),
 ('F04', 'ROMA', 'yakın', "Marcus gülümser (tek gülümseme yeri: kaynakta var)", [('F04@gülümsüyor', "ağız hafif kıvrılır"), ('F04@veriyor', "kalabalık dağılır")], CUT, "", ""),
 ('F05', 'ORDUGAH', 'geniş', "Tuna yolu: Marcus ve yanında genç Commodus at üstünde", [('F05@Tuna', "ordu yürür"), ('F05@Commodus', "kamera Commodus'a kayar")], CUT, "", "Commodus: sakalsız, kısa düz saç, karikatür yok; film benzerliği yok"),
 ('F06', 'OLUM', 'orta', "Çadır, kış; Marcus yatakta, örtü göğüste", [('F06@Mart', "kar tanesi kapı aralığında"), ('F06@hastalanıyor', "kandil kısılır")], FADE(.6), "", "Zemin açık kalır"),
 ('F07', 'OLUM', 'geniş', "Nöbetçi subay kapıda tablet ile parola sorar", [('F07@parolasını', "subay bir adım öne")], CUT, "künye: Cassius Dio 72.34", "Kol bükük"),
 ('F08', 'OLUM', 'yakın', "Marcus'un yüzü yastıkta (profil); konuşur", [('F08@Doğan', "göz kapağı kalkar"), ('F08@batıyorum', "göz kapağı iner; yarım saniye sessiz tut")], CUT, "", "Ağız düz; ölüm güzellenmez"),
 ('F09', 'OLUM', 'orta', "Çadırın kapısında genç Commodus, arkasında gün doğuyor (soğuk sabah ışığı)", [('F09@güneş', "kapı aralığından ışık girer"), ('F09@Commodus', "Commodus içeri adım atar")], CUT, "", ""),
 ('F10', 'HERKUL', 'geniş', "Herkül kılığında Commodus (aslan postu, lobut); altın heykel kaidesi; takvim levhası ay adlarıyla (okunaksız Latin)", [('F10@Sezarlaşma', "geçiş: defterin satırı soluklaşır"), ('F10@Herkül', "aslan postu omza"), ('F10@ayların', "takvim levhasında adlar değişir")], CUT, "künye: Cassius Dio 73.15; HA, Commodus 8.6, 11.8", "Arena yok; kılıç kalkık değil; lobut omuzda"),
 ('F11', 'DIO', 'yakın', "Dio'nun masası: altın renkli bir mühür pasa döner (tek renk dönüşü sözcükte)", [('F11@altından', "altın parıltı"), ('F11@pas', "altın pas rengine döner")], CUT, "künye: Cassius Dio 72.36.4", ""),
 # ── G · Defterin yolculuğu ──
 ('G01', 'CADIR', 'orta', "Boş çadır: masada sarılı defter, kandil sönük", [('G01@defter', "kamera deftere iter")], FADE(.6), "", ""),
 ('G02', 'YOLCULUK', 'geniş', "4. yy: bir hatip kürsüde (adsız); kalabalık; defter yok", [('G02@hiç', "boş raflar"), ('G02@hatibin', "hatip konuşur (kol bükük)")], CUT, "künye: Themistios, Söylev VI (364)", ""),
 ('G03', 'YOLCULUK', 'orta', "Yüzyıllar: toz, rafta boşluk; ışık değişir", [('G03@sessizlik', "toz zerreleri")], CUT, "", ""),
 ('G04', 'YOLCULUK', 'yakın', "Bizanslı kitap meraklısı masada (adsız; dinî simge yok): dağılmak üzere eski nüsha, kandil", [('G04@mektup', "kalem mektuba yazar"), ('G04@dağılmak', "eski nüshanın sayfası kopar")], CUT, "künye: Arethas'ın Demetrios'a mektubu (~900)", "Haç, hale, ikon yok"),
 ('G05', 'YOLCULUK', 'ayrıntı', "İki nüsha yan yana; eski olan bağlanıp haberciye", [('G05@Yenisini', "yeni nüsha kapanır"), ('G05@gönderiyor', "eski nüsha el değiştirir")], CUT, "", ""),
 ('G06', 'YOLCULUK', 'geniş', "1559 Zürih baskı atölyesi: pres, mürekkep, asılı kurumakta sayfalar", [('G06@basılıyor', "pres iner"), ('G06@kayboluyor', "el yazması rafından kaybolur (boş yer)")], CUT, "", "Pres vidası ve kolu haç okunmasın"),
 ('G07', 'YOLCULUK', 'orta', "İki kaynak: basılı sayfa ve bir el yazması, yan yana; aralarında boş yer", [('G07@baskıya', "basılı sayfa"), ('G07@Vatikan', "el yazması")], CUT, "", "Vatikan simgesi yok (anahtar, haç); yalnız el yazması"),
 ('G08', 'DEFTER', 'yakın', "Defter: III.14 satırı yazılır (ΜΗΚΕΤΙ ΠΛΑΝΩ…)", [('G08@Oyalanma', "kalem iner"), ('G08@okumayacaksın', "kalem durur"), ('G08@acele', "papirüs sarılır")], CUT, "künye: Kendime Düşünceler III.14", ""),
 ('G09', 'SON', 'orta', "Bugün: açık kitap, okurun eli (siluet) sayfayı çevirir; sayfanın altında papirüs dokusu belirir", [('G09@yazılmamış', "sayfa çevrilir"), ('G09@bize', "basılı satırlar papirüs harflerine döner, okurun gölgesi sayfaya düşer")], CUT, "", ""),
 ('G10', 'SON', 'yakın', "İç içe geçiş: mangalda mühürlü demet ve çadırda sarılı defter, aynı kandil ışığı", [('G10@yok', "demet (açılmaz)"), ('G10@defteri', "sarılı defter"), ('G10@korumak', "kandil eli örter gibi titrer")], CUT, "", ""),
 ('G11', 'SON', 'ayrıntı', "Defter yakın: papirüs açık, kalem bırakılmış (son soru)", [('G11@herkes', "kandil ışığı papirüsün dışına taşar"), ('G11@yazar', "kalem durur: soru açık")], CUT, "", ""),
 ('G12', 'SON', 'geniş', "Bitiş: Atina panosu silik, ortada sönen kandil; son 20 sn bitiş ekranı (büyük öğe oynatma listesi; orta-sağ ve üst boş)", [('G12@Aristoteles', "pano: yürüyen hoca"), ('G12@ekranda', "bitiş ekranı alanları açılır")], FADE(.8), "", "Alt bant temiz"),
]

def A(at):
    m = re.match(r'^([A-Z]\d+[a-z]?)(?:@([^#+-]+)(?:#(\d+))?)?([+-][\d.]+)?$', at)
    if not m: raise SystemExit('çapa bozuk: ' + at)
    sid, w, n, off = m.group(1), m.group(2), int(m.group(3) or 0), float(m.group(4) or 0)
    if sid not in CUES: raise SystemExit(f'cümle yok: {at}')
    if not w: return CUES[sid]['s'] + off
    nw = norm(w)
    k = 0
    for x in WORDS:
        if x['id'] == sid and x['w'].startswith(nw):
            if k == n: return x['s'] + off
            k += 1
    print(f'UYARI kelime yok: {at} (cümle başı kullanıldı)'); return CUES[sid]['s'] + off

planlar, rows = {}, []
for i, (at, st, ol, ne, ey, tr, yazi, has) in enumerate(P):
    pid = f'P{i+1:03d}'
    assert st in SETLER, st
    planlar[pid] = {'at': at, 'set': st, 'olcek': ol, 'ne': ne, 'eylem': [{'at': a, 'ne': n} for a, n in ey], 'tr': tr,
                    'yazi': yazi, 'hassasiyet': has, 'bolum': at[0], 'sahip': (SAHIP[at[0]]), 'levha': False}
    rows.append((pid, A(at), [A(a) for a, _ in ey]))
hata = 0
for k in range(1, len(rows)):
    if rows[k][1] <= rows[k-1][1]: print('SIRA HATASI', rows[k-1][0], rows[k][0]); hata += 1
    if planlar[rows[k][0]]['olcek'] == planlar[rows[k-1][0]]['olcek']: print('AYNI ÖLÇEK', rows[k-1][0], rows[k][0], planlar[rows[k][0]]['olcek'])
uzun = []
for k, (pid, t, es) in enumerate(rows):
    end = rows[k+1][1] if k + 1 < len(rows) else DUR
    isaret = sorted([t] + [e for e in es if t <= e < end] + [end])
    gap = max(b - a for a, b in zip(isaret, isaret[1:]))
    if gap > 5: uzun.append((pid, round(gap, 1), round(end - t, 1)))
print(f'{len(rows)} plan, film {DUR:.1f} sn; ortalama plan {DUR/len(rows):.1f} sn')
print('5 sn\'yi aşan eylemsiz aralık:', uzun)
json.dump(planlar, open(os.path.join(ROOT, 'planlar.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
open(os.path.join(ROOT, 'planlar.js'), 'w', encoding='utf-8').write('// tools/planlar_kaynak.py tarafından üretildi\nwindow.PLAN = ' + json.dumps({k: {'id': k, **v} for k, v in planlar.items()}, ensure_ascii=False) + ';\n')
def mmss(t): return f'{int(t//60)}:{t%60:04.1f}'
L = ['# Marcus: plan listesi (tools/planlar_kaynak.py üretir)', '', '## Setler'] + [f'- **{k}**: {v}' for k, v in SETLER.items()]
L += ['', '| Plan | Zaman | Sahip | Set | Ölçek | Ne | Eylemler | Hassasiyet |', '|---|---|---|---|---|---|---|---|']
for pid, t, es in rows:
    p = planlar[pid]
    L.append(f"| {pid} | {mmss(t)} | {p['sahip']} | {p['set']} | {p['olcek']} | {p['ne'].replace('|','/')} | " + '; '.join(f"{e['at']}: {e['ne']}" for e in p['eylem']).replace('|','/') + f" | {p['hassasiyet']} |")
L += ['', '## 5 sn\'yi aşan eylemsiz aralıklar (sahip sözcüğe bağlı ara eylem ekler)', ''] + [f'- {pid}: en uzun boşluk {g} sn (plan {d} sn)' for pid, g, d in uzun]
open(os.path.join(ROOT, 'planlar.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
if hata: raise SystemExit(f'{hata} sıra hatası')
