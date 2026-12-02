"""Plan listesi kaynağı (Seneca; yönetmen: ana oturum). Çalıştır: python3 tools/planlar_kaynak.py
Çıktı: planlar.json, planlar.js (window.PLAN), planlar.md. Çapa yazımı film.js A() ile aynı: 'B02', 'B02@kelime', 'B02@kelime#1', '+0.4'.
Denetimler: çapa çözülüyor mu, planlar zaman sırasında mı, ardışık iki plan aynı ölçekte mi, 5 sn'yi aşan eylemsiz aralık, levha ≤ 8 sn.
Üslup (K3, merkez onayı 2 Aralık): Roma freski (Pompei kırmızısı, okra, açık zemin; koyu profil siluetler). Vazo kırmızı figür yalnız duvarda küçük çerçeveli Yunan resmi (F15–F16).
Görüntü kuralı: yazı yalnız Seneca'nın elinden çıkar (mumlu tablete kazınan Latince); "hayatın görüntüsü" duvar panelleri."""
import json, re, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tl = open(os.path.join(ROOT, 'timeline.js'), encoding='utf-8').read()
CUES = json.loads(re.search(r'window\.CUES = (\{.*?\});', tl, re.S).group(1))
WORDS = json.loads(re.search(r'window\.WORDS = (\[.*?\]);', tl, re.S).group(1))
DUR = float(re.search(r'window\.DUR\s*=\s*([\d.]+)', tl).group(1))
SETLER = {
 'DERSLIK': "Saray dersliği: fresk duvar (kırmızı/okra paneller), sandalye, tabure. Seneca: kısa saç, sakalsız, ince yüz; çocuk Neron düz saç (karikatür kıvırcık yok). Duvarda gölge (kapı K3: defne taçlı gölge, kolları yanda)",
 'KIREVI': "Roma dışında kır evi, akşam; yol, çam ve servi, meşaleli askerler (araclar/hareket ile yürür). Manzara bir duvar paneli olarak açılabilir",
 'SOFRA': "Triclinium: açılı sedirler (kapı tur 3), Seneca dirseğe yaslanmış (göğüs dik), Paulina sedirin ucunda oturur, iki dost içe dönük, küçük yuvarlak masa, kandil. Son Akşam Yemeği dizilimi yok; yüzbaşı kapıda",
 'ADA': "Sürgün adası: çıplak kaya, deniz, kulübe; Seneca kıyıda yazar. Ad yazılmaz",
 'SARAY': "Saray salonları ve senato: sütunlar, kürsü, cenaze; genç imparator (sakalsız, dolgun yüz); kalabalık sırasız",
 'TABLET': "Seneca'nın kalemi: kucakta ya da masada mumlu ahşap diptik, bal rengi mum, kazınan Latince (kapı Y kareleri). Yazı yalnız onun elinden",
 'SERVET': "Servet: bahçe terasları, kır evleri, fildişi ayaklı yuvarlak masalar dizisi (kapak B), mahkemede yaşlı sanık senatör",
 'KITAP': "Mutlu Yaşam Üzerine: açık rulo; eleştirmenin soruları ruloda belirir, karşısında Seneca'nın cevabı. Eleştirmen gölge-profil, yüzsüz (hayalet okunmasın: zeminde ayakları)",
 'KIR': "Nomentum yolu ve kır evi: araba, hasta Seneca, Paulina; bahçe; meyve ve dere suyu",
 'BANYO': "Son gece iç mekân ve hamam: buhar, sıcak su havuzu, örtü, gölge. Yara, kan, yöntem görüntüsü yok; buhar ve gölge. Seneca ve Paulina mouthFlat",
 'YUNAN': "Fresk duvarında küçük çerçeveli kırmızı figür vazo resmi (Sokrates bölümüne görsel bağ)",
 'TACITUS': "Elli yıl sonra Tacitus'un masası: rulolar, kandil; duvarda 'hayatın görüntüsü' panelleri, biri boş",
 'RAF': "Bugün: kitapçı rafı, SENECA sırtlı kitaplar ve öğüt kitapları (telifli kapak tasarımı yok; kendi çizimimiz, başlıklar genel); fresk üslubunda",
 'SON': "Bitiş: fresk duvarı önünde Seneca ve yüz yıl sonraki tahtın gölgesi; son 20 sn bitiş ekranı (oynatma listesi büyük öğe + Epiktetos; orta-sağ ve üst boş)",
}
SAHIP = {'A': 'SAHİP-1', 'B': 'SAHİP-1', 'C': 'SAHİP-1', 'D': 'SAHİP-2', 'E': 'SAHİP-2', 'F': 'SAHİP-3', 'G': 'SAHİP-3', 'H': 'SAHİP-3'}
CUT = {'type': 'cut'}
def FADE(d=.6): return {'type': 'fade', 'dur': d, 'end': True}

# (çapa, set, ölçek, ne, [(çapa, eylem)], geçiş, ekran yazısı, hassasiyet)
P = [
 # ── A · Kanca (kapak A 0:00–0:08, kapak B ~0:10) ──
 ('A01-0.4', 'DERSLIK', 'orta', "İlk kare: oturan Seneca, eli önünde duran çocuğun omzunda (kapak A'nın kompozisyonu, yazısız); duvarda çocuğun gölgesi", [('A01@öğrenci', "çocuk adım atıp öğretmenin önüne gelir"), ('A01@Neron', "gölge büyür, defne tacı belirir, kolları yanda (kapı K4)")], CUT, "", "Gölgede düz uzanan kol yok (selam); tac yaprak, hale değil"),
 ('A02', 'KIREVI', 'geniş', "Sıva yırtığıyla geçiş: kır evi, akşam; pencerelerde ışık (kapı M0–M2)", [('A02@zengin', "kamera bahçe terasına kayar, bahçede sıra sıra masa"), ('A02@akşam', "pencereler yanar")], {'type': 'fade', 'dur': .5, 'end': True}, "", ""),
 ('A02@Kır', 'SOFRA', 'orta', "Triclinium: Seneca, Paulina, iki dost (kapı D1)", [('A02@Paulina', "Paulina başını Seneca'ya çevirir")], CUT, "", "Son Akşam Yemeği dizilimi yok"),
 ('A03', 'KIREVI', 'geniş', "Meşaleli askerler yoldan eve yürür, evi sarar (kapı T1–T2)", [('A03@sarıyor', "askerler evin çevresine dağılır"), ('A03@öğrenci', "uzakta Roma'nın ışıkları")], CUT, "", "Meşaleler ateş topu değil; askerler sırasız"),
 ('A04', 'TABLET', 'ayrıntı', "Seneca'nın eli boş tablete uzanır; bir başka el tabletleri geri çeker", [('A04@istiyor', "el uzanır"), ('A04@Vermiyorlar', "tabletler kadrajdan çekilir")], CUT, "künye: Tacitus, Annales XV.62", "Tabletler ahşap diptik, mezar taşı gibi yuvarlak tepeli değil"),
 ('A05', 'SOFRA', 'yakın', "Seneca dostlarına döner (profil); arkadaki fresk panelleri hafifçe parlar", [('A05@görüntüsü', "duvardaki paneller birer birer aydınlanır: hayatının sahneleri (silik)")], CUT, "", ""),
 ('A06', 'SOFRA', 'geniş', "Duvar: hayatın panelleri yan yana, hepsi silik", [('A06@görüntü', "kamera panellerin üstünde kayar")], CUT, "", ""),
 ('A07', 'TABLET', 'ayrıntı', "Kalem mumda bir satır kazır: SCRIBERE…", [('A07@kalemine', "kalem mumu keser"), ('A07@zorbanın', "satırın üstüne bir gölge düşer")], CUT, "", ""),
 ('A08', 'DERSLIK', 'orta', "İlk karenin dönüşü: hoca ve çocuk; gölge duvarda", [('A08@bırakamadı', "Seneca elini çocuğun omzundan çeker; gölge kalır")], FADE(.6), "", "Gölgenin kolu yanda"),
 # ── B · Hoca ──
 ('B01', 'ADA', 'geniş', "Sürgün adası: çıplak kaya, deniz; tek başına Seneca kıyıda", [('B01@suçlama', "dalga kıyıyı döver"), ('B01@sürgün', "kamera yavaşça yaklaşır")], CUT, "", ""),
 ('B02', 'TABLET', 'yakın', "Seneca kulübede yazar; rulo bir gemiye verilir", [('B02@kitap', "rulo mühürlenir"), ('B02@utanıp', "rulo kandil alevine tutulur, kıvrılır")], CUT, "", "Alev küçük, kandilde"),
 ('B03', 'ADA', 'ters açı', "Kıyıya bir gemi yanaşır; haberci tablet uzatır", [('B03@geri', "Seneca tableti açar, başını kaldırır"), ('B03@hoca', "gemi yelken açar")], CUT, "", ""),
 ('B04', 'DERSLIK', 'geniş', "Saray dersliği: fresk duvar, boş sandalye ve küçük tabure", [('B04@ne', "kapıdan çocuk girer")], CUT, "", ""),
 ('B05', 'DERSLIK', 'orta', "Seneca konuşur, çocuk dinler, sonra aynı jestle tekrarlar (söz sanatı)", [('B05@söz', "çocuk elini kaldırır, bükük kol, hatip jesti")], CUT, "", "Kalkık düz kol yok; bükük kol"),
 ('B06', 'SARAY', 'geniş', "Saray: imparatorun yatağı boş, defne tacı yastıkta; sonra tahtta genç Neron", [('B06@ölüyor', "kandil söner"), ('B06@tahta', "genç imparator tahta oturur, taç başına konur")], CUT, "", "Tac konuşu kutsama gibi değil: tacı kendi alır"),
 ('B07', 'SARAY', 'orta', "Cenazede kürsüde genç imparator, arkasında perde arkasında Seneca", [('B07@hocası', "kamera perdenin arkasına kayar: Seneca tableti tutar")], CUT, "", "Kalabalık sırasız"),
 ('B08', 'SARAY', 'yakın', "Kalabalıktan iki yaşlı adam fısıldaşır", [('B08@başkasının', "biri gülümser, öteki başını sallar")], CUT, "", ""),
 ('B09', 'SARAY', 'orta-geniş', "Saray koridoru: bir muhafız elinde hançer ilerler; önünde Seneca ve muhafız komutanı durur", [('B09@durduruyor', "muhafız durur, hançeri indirir"), ('B09@komutanı', "komutan Seneca'nın yanında başını eğer")], CUT, "", "Hançer kınında ya da aşağıda; kan yok"),
 # ── C · Ayna ──
 ('C01', 'TABLET', 'ayrıntı', "Mumlu tablete başlık kazınır (kapı Y1–Y3)", [('C01@Merhamet', "DE CLEMENTIA kazınır")], CUT, "", ""),
 ('C02', 'TABLET', 'yakın', "Tabletin yüzeyi ayna gibi parlar; içinde genç imparatorun profili", [('C02@ayna', "mumun yüzeyi parlar, yüz belirir")], CUT, "künye: Seneca, De Clementia I.1", ""),
 ('C03', 'SARAY', 'orta', "Genç imparator bir aynaya bakar (bronz ayna); arkasında hoca", [('C03@hakemi', "imparator kılıcın kabzasına dokunur"), ('C03@kınında', "kılıç kında kalır; el çekilir")], CUT, "", "Kılıç kalkmaz"),
 ('C04', 'SON', 'geniş', "Fresk duvarında uzak bir panel: tahtta oturan bir filozofun gölgesi (Marcus ekimi)", [('C04@Marcus', "panel bir an aydınlanır, söner")], CUT, "", "Taç ve ışık hale olmasın"),
 ('C05', 'SARAY', 'ayrıntı', "Gece denizde bir geminin feneri (annenin ölümü: yalnız fener)", [('C05@annesini', "geminin feneri söner")], CUT, "", "Cinayet gösterilmez; tek cümle, uzak plan"),
 ('C06', 'TABLET', 'ayrıntı', "Senatoya giden mektup: kalem hızlı yazar, mühür basılır", [('C06@mektup', "mühür mumda"), ('C06@talihiymiş', "mektup katlanır")], CUT, "", "Mühür kırmızısı kan okunmasın: koyu kahve"),
 ('C07', 'SARAY', 'orta', "Senato: senatörler mektubu dinler; başlar Seneca'ya döner", [('C07@kınanan', "Neron'un tahtı boş görünür"), ('C07@yazan', "bütün başlar Seneca'ya döner")], CUT, "", "Senatörler sırasız"),
 # ── D · Servet ──
 ('D01', 'SERVET', 'geniş', "Bahçe terasları, kır evleri; kamera yukarıdan kayar", [('D01@bahçeler', "çeşmeler akar"), ('D01@paralar', "terasların ardında gemiler ve keseler")], CUT, "", ""),
 ('D02', 'SERVET', 'orta', "Mahkemede yaşlı sanık senatör, yüzü öfkeli; çevresi dinler", [('D02@felsefeyle', "senatör parmağıyla uzağı gösterir (bükük kol)"), ('D02@sestertius', "dinleyenler fısıldaşır")], CUT, "", "Masa + karşılıklı iki figür + tepeden ışık (sorgu odası) yok"),
 ('D03', 'SERVET', 'geniş', "Kapak B: fildişi ayaklı yuvarlak masalar dizisi, sonu görünmez", [('D03@masa', "kamera dizinin içine kayar"), ('D03@zorbanın', "en öndeki masada Seneca yazar")], CUT, "künye: Cassius Dio 61.10", ""),
 ('D04', 'TABLET', 'ayrıntı', "Seneca'nın kalemi durur", [('D04@savunur', "kalem havada bekler")], CUT, "", ""),
 ('D05', 'KITAP', 'orta', "Açık rulo: Mutlu Yaşam Üzerine; rulonun kenarında eleştirmenin gölgesi", [('D05@eleştirmeni', "gölge rulodan çıkıp yanında durur")], CUT, "", "Gölgenin ayakları yerde (hayalet okunmasın)"),
 ('D06', 'KITAP', 'yakın', "Eleştirmenin her sorusunda bir nesne: şarap testisi, küpe, masa", [('D06@şarabın', "eski bir amfora"), ('D06@küpeleri', "bir çift küpe (Paulina'ya takılmaz)")], CUT, "", "Küpe Paulina'nın görüntüsünde yok"),
 ('D07', 'KITAP', 'ters açı', "Seneca eleştirmene döner, rulo elinde", [('D07@bilge', "Seneca rulodan başını kaldırır")], CUT, "künye: Seneca, De Vita Beata XVII–XVIII", ""),
 ('D08', 'KIR', 'geniş', "Simgesel: önde erdem yolu; çok önde yürüyen biri, gerisinde aksayarak yürüyen Seneca (araclar/hareket)", [('D08@aksayarak', "Seneca aksar ama yürür")], CUT, "", "Önde yürüyen ışıklı figür değil (melek okunmasın); yalnız uzak bir gölge"),
 # ── E · Gitmek ──
 ('E01', 'SARAY', 'orta', "Saray kapısının önünde Seneca bekler", [('E01@izin', "kapı aralanır")], CUT, "", ""),
 ('E02', 'SARAY', 'geniş', "Komutanın cenazesi: örtülü sedye uzaklaşır; Seneca yalnız kalır", [('E02@ölüyor', "sedye çerçeveden çıkar"), ('E02@kapanmaya', "saray kapıları birer birer kapanır")], CUT, "", "Örtülü beden kefen/ceset torbası okunmasın: uzak, sedye kıvrımlı kumaş"),
 ('E03', 'SARAY', 'yakın', "Seneca imparatorun karşısında, profil; elinde tablet listesi (servet)", [('E03@yılım', "tableti uzatır"), ('E03@bırak', "başını eğer")], CUT, "", ""),
 ('E04', 'SARAY', 'ters açı', "Neron'un yüzü (profil), gülümsemesiz", [('E04@sen', "imparator tableti iter"), ('E04@zalimliğimi', "gözlerini kısar")], CUT, "", "mouthFlat"),
 ('E05', 'SARAY', 'orta', "Neron Seneca'ya sarılır (tek kol, omuzdan), yanağa öpücük uzaktan", [('E05@öpüyor', "baş baş yanında bir an")], CUT, "", "Yahuda öpücüğü okunmasın: dudak görünmez, tek kol, omuz"),
 ('E06', 'SARAY', 'yakın', "Seneca'nın yüzü sarılmanın içinde; gözler açık", [('E06@teşekkür', "başını eğer"), ('E06@Tacitus', "kamera geri çekilir")], CUT, "", ""),
 ('E07', 'KIR', 'geniş', "Kır evi: kapıda bekleyen kalabalık; kapı kapanır; Seneca içerde kitaplarla", [('E07@kapıda', "kapı kapanır"), ('E07@kitaplarına', "pencerede kandil")], CUT, "", "Kalabalık sırasız"),
 ('E08', 'KIR', 'orta', "Araba yolda; Paulina arabanın yanında elini uzatıp durdurmaya çalışır", [('E08@Paulina', "Paulina'nın eli arabanın kenarında"), ('E08@tutmaya', "araba yürür")], CUT, "", ""),
 ('E09', 'TABLET', 'ayrıntı', "Mektup: kalem yazar; yanında Paulina'nın elinin gölgesi", [('E09@soluğu', "kandil alevi soluk gibi kıpırdar"), ('E09@kollamak', "kalem durur")], CUT, "künye: Seneca, Epistulae 104", ""),
 ('E10', 'KIR', 'yakın', "Seneca dereden suyu avucuyla içer; yanında yabani meyve", [('E10@bırakılmıyor', "uzakta saraydan bir haberci döner"), ('E10@zehirletmeyi', "sofradaki bir kâse geri itilir"), ('E10@dereden', "su avuçta")], CUT, "", "Kâse ve meyve kutsal sofra okunmasın; kadeh yok"),
 # ── F · Son gece ──
 ('F01', 'SARAY', 'geniş', "Saray gece: Neron'un penceresinde ışık", [('F01@nasıl', "ışık söner")], CUT, "", ""),
 ('F02', 'SARAY', 'orta', "Sorgu: zincirli bir sanık konuşur (yüz göstermez), muhafızlar", [('F02@komplo', "muhafızlar yaklaşır"), ('F02@adını', "sanık başını kaldırır")], CUT, "", "Masa + iki figür + tepeden ışık yok; zincir belirsiz"),
 ('F03', 'SARAY', 'yakın', "Neron'un eli bir mührü kaldırır", [('F03@kılıçla', "mühür basılır")], CUT, "", "Mühür izi kan gibi değil: koyu"),
 ('F04', 'SOFRA', 'geniş', "Kır evi gece: subay kapıda soru sorar; Seneca sedirde (kapı U1)", [('F04@soru', "subay içeri adım atar"), ('F04@açık', "Seneca başını dik tutar")], CUT, "", ""),
 ('F05', 'SOFRA', 'orta', "Yüzbaşı emri bildirir (kapı U2)", [('F05@ölecek', "yüzbaşı tableti uzatır"), ('F05@eliyle', "yüzbaşı geri çekilir, kapıda kalır")], CUT, "", "Yüzbaşının kolu bükük, tablet yakın"),
 ('F06', 'SOFRA', 'yakın', "Seneca sakin, dostlar ağlar", [('F06@öğütleri', "Seneca elini dostunun omzuna koyar"), ('F06@hazırlık', "dost başını kaldırır")], CUT, "", "El başın üstünde değil (kutsama yok)"),
 ('F07', 'SOFRA', 'ters açı', "Dostların yüzleri; ön planda Seneca'nın omzu", [('F07@hocasını', "kandil alevi eğilir")], CUT, "", ""),
 ('F08', 'SOFRA', 'orta', "Seneca Paulina'ya sarılır (oturur hâlde)", [('F08@erdemle', "Paulina'nın başı onun omzunda")], CUT, "", "Pietà okunmasın: Paulina onu kucağında tutmaz; yan yana"),
 ('F09', 'SOFRA', 'yakın', "Paulina'nın profili; başını kaldırır", [('F09@ölecek', "gözler Seneca'ya"), ('F09@çıkmıyor', "Seneca başını eğer")], CUT, "", "mouthFlat"),
 ('F10', 'BANYO', 'ayrıntı', "Kandil ve gölge: iki gölge duvarda yan yana; buhar başlar", [('F10@damarlarını', "kandil söner gibi kısılır; gölgeler kıpırdamaz")], CUT, "", "Yara, kan, bıçak görüntüsü yok"),
 ('F11', 'BANYO', 'orta', "Seneca yatar, Paulina'yı kapıya yönlendirir; köleler Paulina'yı öteki odaya götürür", [('F11@gecikiyor', "Seneca'nın eli yavaşça kalkar"), ('F11@odaya', "kapı kapanır")], CUT, "", "Yatan beden kefen gibi değil: örtü göğüste, kol dışarıda (Sokrates aynası)"),
 ('F12', 'TABLET', 'yakın', "Kâtipler hızla yazar; Seneca konuşur (gölge)", [('F12@kâtiplerini', "iki kâtip oturur"), ('F12@yazdırıyor', "tabletler dolar")], CUT, "", "Kâtipler sırasız"),
 ('F13', 'BANYO', 'geniş', "Öteki oda: haberci koşarak gelir; köleler Paulina'nın yanında", [('F13@ölmeyecek', "haberci durur"), ('F13@söylemişti', "kısa geri dönüş: E05'in sarılması bir panelde")], CUT, "", ""),
 ('F14', 'BANYO', 'yakın', "Paulina'nın kolları sargıyla bağlanır; yüzü yana dönük, gözler kapalı", [('F14@sargıyla', "sargı dolanır"), ('F14@kendinde', "Paulina'nın parmakları kıpırdar")], CUT, "", "Sargı beyaz değil keten rengi; kan yok"),
 ('F15', 'YUNAN', 'ayrıntı', "Fresk duvarında küçük çerçeveli kırmızı figür vazo resmi: kâse ve oturan yaşlı adam", [('F15@Atina', "çerçeve aydınlanır")], CUT, "", "Kâse kupa/kutsal kâse değil (Sokrates dersi)"),
 ('F16', 'YUNAN', 'yakın', "Vazo resminin içinde kâse", [('F16@Sokrates', "kâse hafifçe parlar")], CUT, "", ""),
 ('F17', 'BANYO', 'orta', "Seneca kâseyi içer (profil), kâse aşağı iner", [('F17@Boşuna', "eli düşer"), ('F17@soğumuş', "nefesi buhar olur")], CUT, "", ""),
 ('F18', 'BANYO', 'geniş', "Hamam: buhar her şeyi kaplar; yalnız gölge", [('F18@buharına', "buhar yükselir"), ('F18@yakılıyor', "buharın içinden alev değil kor: uzak plan"), ('F18@vasiyetine', "duvardaki panellerden biri kararır")], FADE(.8), "", "Ceset gösterilmez; yakma uzak kor ışığı"),
 ('F19', 'TABLET', 'ayrıntı', "Boş mumlu tablet; kalem yanında yatar (kurye 'ben' 2)", [('F19@inandı', "mumun yüzeyi yavaşça düzleşir"), ('F19@faturası', "kalem yuvarlanıp durur")], FADE(.6), "", ""),
 # ── G · Paulina ──
 ('G01', 'SARAY', 'orta', "Roma sokağı: kadınlar ve adamlar fısıldaşır; uzakta Paulina'nın evi", [('G01@korktuğu', "fısıltı yayılır"), ('G01@yenildi', "bir kapı kapanır")], CUT, "", "Kalabalık sırasız"),
 ('G02', 'TABLET', 'ayrıntı', "Tacitus'un rulosunda bir not (ileride TACITUS setinin eli)", [('G02@halk', "kalem bir satırın altını çizer"), ('G02@kocasına', "D03 masa dizisi bir panelde kısa")], CUT, "", ""),
 ('G03', 'KIR', 'yakın', "Paulina yaşlı, solgun (ten fildişi-gri; renk geri çekilir); bahçede oturur", [('G03@solgundu', "yüzünün rengi son kez söner")], FADE(.6), "", "Hale yok; başın çevresi boş"),
 # ── H · Görüntü ──
 ('H01', 'TACITUS', 'orta', "Elli yıl sonra Tacitus masasında yazar; rulolar", [('H01@aktarmıyor', "kalemini kaldırır, yazmaz"), ('H01@okuyabiliyor', "rulo kapanır")], CUT, "künye: Tacitus, Annales XV.63", ""),
 ('H02', 'TACITUS', 'geniş', "Duvardaki paneller; biri boş kalır (kayıp metin)", [('H02@yok', "boş panelin sıvası dökülür")], CUT, "", ""),
 ('H03', 'TACITUS', 'yakın', "İki panel yan yana yaklaşır", [('H03@görüntü', "kamera iki panelin arasında durur")], CUT, "", ""),
 ('H04', 'TABLET', 'ayrıntı', "Sol panel: zorba için yazan el (C06 mektubu); sağ panel: buhar", [('H04@yazan', "el yazar"), ('H04@buharın', "sağ panelde buhar")], CUT, "", ""),
 ('H05', 'RAF', 'geniş', "Bugün: kitapçı rafı; SENECA sırtlı kitaplar, öğüt kitapları", [('H05@raflarda', "kamera raf boyunca kayar"), ('H05@sakin', "bir kitap öne çıkar")], CUT, "", "Gerçek yayınevi, kitap ya da kanal adı yok"),
 ('H06', 'RAF', 'yakın', "Rafta bir boşluk: bir kitap yeri boş", [('H06@rafta', "boşluk aydınlanır")], CUT, "", ""),
 ('H07', 'DERSLIK', 'orta', "İlk karenin dönüşü: boş derslik; duvarda yalnız gölge (kolları yanda)", [('H07@sen', "kamera izleyiciye döner gibi yaklaşır"), ('H07@ortağı', "gölge kıpırdamaz")], CUT, "", "Gölgede selam yok"),
 ('H08', 'SON', 'geniş', "Bitiş: fresk duvarında Seneca'nın paneli ve uzakta tahta oturan bir filozofun gölgesi (Marcus); sağ ve üst boş (bitiş ekranı)", [('H08@Marcus', "uzak panel aydınlanır"), ('H08@ekranda', "kamera durur; bitiş ekranı alanı boş")], FADE(.8), "", "Son 20 sn: YouTube öğeleri için orta-sağ ve üst boş"),
]

def A(at):
    m = re.match(r'^([A-Z]\d+[a-z]?)(?:@([^#+-]+)(?:#(\d+))?)?([+-][\d.]+)?$', at)
    if not m: raise SystemExit('çapa bozuk: ' + at)
    sid, w, n, off = m.group(1), m.group(2), int(m.group(3) or 0), float(m.group(4) or 0)
    if sid not in CUES: raise SystemExit(f'cümle yok: {at}')
    if not w: return CUES[sid]['s'] + off
    nw = w.lower().replace('i̇', 'i').replace('I', 'ı')
    k = 0
    for x in WORDS:
        if x['id'] == sid and x['w'].startswith(nw.replace('İ', 'i').lower()):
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
L = ['# Seneca: plan listesi (tools/planlar_kaynak.py üretir)', '', '## Setler'] + [f'- **{k}**: {v}' for k, v in SETLER.items()]
L += ['', '| Plan | Zaman | Sahip | Set | Ölçek | Ne | Eylemler | Hassasiyet |', '|---|---|---|---|---|---|---|---|']
for pid, t, es in rows:
    p = planlar[pid]
    L.append(f"| {pid} | {mmss(t)} | {p['sahip']} | {p['set']} | {p['olcek']} | {p['ne'].replace('|','/')} | " + '; '.join(f"{e['at']}: {e['ne']}" for e in p['eylem']).replace('|','/') + f" | {p['hassasiyet']} |")
L += ['', '## 5 sn\'yi aşan eylemsiz aralıklar (sahip sözcüğe bağlı ara eylem ekler)', ''] + [f'- {pid}: en uzun boşluk {g} sn (plan {d} sn)' for pid, g, d in uzun]
open(os.path.join(ROOT, 'planlar.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
if hata: raise SystemExit(f'{hata} sıra hatası')
