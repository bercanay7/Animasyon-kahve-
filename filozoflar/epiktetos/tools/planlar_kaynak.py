"""Plan listesi kaynağı (Epiktetos; yönetmen: ana oturum). Çalıştır: python3 tools/planlar_kaynak.py
Çıktı: planlar.json, planlar.js (window.PLAN), planlar.md. Çapa yazımı film.js A() ile aynı: 'B02', 'B02@kelime', 'B02@kelime#1', '+0.4'.
Denetimler: çapa çözülüyor mu, planlar zaman sırasında mı, ardışık iki plan aynı ölçekte mi, 5 sn'yi aşan eylemsiz aralık.
Üslup (K3, merkez): Epiktetos'un dünyası kırmızı figür vazo, AÇIK pişmiş toprak/krem zemin + koyu dış kontur (kapi tur 2);
Nero'nun sarayı ve Roma Seneca'nın freski (kapi/vazo/fresk.js). Geçiş B01@sarayı'nda plan içinde sıva maskesi.
Görüntü kuralı: bacak her anlatıda başka çizilir; Epiktetos'un kendi cümlelerinde (G10–G15) bacak görünmez, yalnız yüz ve kandil.
Uzuvlar tek kontur (lk.smooth); kırmızı saç bandı yok (kan çizgisi okunuyordu)."""
import json, re, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tl = open(os.path.join(ROOT, 'timeline.js'), encoding='utf-8').read()
CUES = json.loads(re.search(r'window\.CUES = (\{.*?\});', tl, re.S).group(1))
WORDS = json.loads(re.search(r'window\.WORDS = (\[.*?\]);', tl, re.S).group(1))
DUR = float(re.search(r'window\.DUR\s*=\s*([\d.]+)', tl).group(1))

SETLER = {
 'KANCA': "Kelsos'un anlatısı (vazo, kapı D): oturan genç köle, karanlıktan giren efendinin iki kolu ve altın bilek halkası; efendinin yüzü hiç görünmez. Kırık, kan yok; 'kırılıyor' yalnız gölge, kesme, sarsıntı. Kollar gövdeye yakın (çarmıh yok)",
 'SARAY': "Nero'nun sarayı (Seneca freski: Pompei kırmızısı, okra paneller, açık zemin; figürler koyu siluet). Epaphroditos tomarlarla; ayakkabıcı; dizlere kapanan adam. Eğilen figür secde okunmasın (dizden, gövde dik)",
 'DERS': "Nikopolis ders odası (vazo, kapı B): yaşlı topal Epiktetos (gri sakal, değnek), öğrenciler dağınık ve dik oturur (saf yok), Arrianos tablete yazar; Epiktetos'un anlattığı sahneler bu odada bir duvar resmi/vazo frizi gibi açılır",
 'KOMPLO': "Komplo ve idam (fresk, Epiktetos'un anlatısı olarak): ihbarcı Nero'nun önünde; senatörün idamı yalnız siluet ve gölge (kan yok, kılıç vuruşu kesmeyle); sorgu: masa + karşılıklı iki figür + tepe ışığı birleşimi YOK",
 'ROMA': "Roma dışı gece (fresk dili, koyu değil: lacivert-gri alacakaranlık açık tonda): kaçan küçük grup, bir çiftlik evi, atlılar uzakta. Nero'nun ölümü yöntemsiz: kapı kapanır ya da ışık söner; hançer ve boğaz yok",
 'YOL': "Sürgün yolu (vazo): Roma'dan çıkan filozoflar dağınık, deniz, küçük gemi, Nikopolis kıyısı; topal adam değnekle (araclar/hareket). Zincir yok",
 'EV': "Epiktetos'un evi (vazo): ev tanrılarının köşesi (figürsüz, yalnız niş), demir kandil, pencere; toprak kandil; bebek kucakta (kucağında çocuklu figür + yuvarlak motif = ikona okunmasın: hale yok, figür erkek ve sakallı, profil)",
 'KAYNAK': "Kaynaklar (vazo dili + kanıt nesneleri): kayıp kitabın sayfaları/rulo, alıntılayan sonraki kitap (kodeks, haç ve süs YOK; yalnız Kelsos satırının karşılığı), Bizans sözlüğü sayfası, ostrakon ΥΠΟ ΡΕΥΜΑΤΟΣ; bacak sahnesi her anlatıda başka: Kelsos'ta efendinin elleri, şerhçide genç topal, sözlükte hasta yatağı (kefen okunmasın: örtü göğüste, yüz açık)",
 'KANDIL': "Kandil ve son (vazo): toprak kandil, alıcı ve hiciv yazarı (adsız), bacak sahnesinin son kez çizilişi (zalim ve hasta yatağı yan yana), Epaphroditos'un iki yüzü (köle ve saray adamı); bitiş ekranı: son 20 sn, orta-sağ ve üst boş",
}
SAHIP = {'A': 'SAHİP-1', 'B': 'SAHİP-1', 'C': 'SAHİP-1', 'D': 'SAHİP-2', 'E': 'SAHİP-2', 'F': 'SAHİP-2', 'G': 'SAHİP-3', 'H': 'SAHİP-3'}
CUT = {'type': 'cut'}
def FADE(d=.6): return {'type': 'fade', 'dur': d, 'end': True}

# (çapa, set, ölçek, ne, [(çapa, eylem)], geçiş, ekran yazısı, hassasiyet)
P = [
 # ───── A · Kanca (kapak A 0–5 sn, kapak B ~0:17) ─────
 ('A01-0.5', 'KANCA', 'yakın', "İlk kare: oturan kölenin baldırı ve karanlıktan giren efendinin iki eli, bilekte altın halka (ilk kare testi: neye bakmalı = eller ve bacak)",
  [('A01@tutmuş', "eller inciği kavrar"), ('A01@büküyor', "bacak yavaşça bükülmeye başlar; kamera geri çekilir")], CUT, "", "Kan, kırık yok; ayak yukarı bakmaz (boynuz)"),
 ('A02', 'KANCA', 'orta', "Kölenin baş ve omzu (kapak A'nın yakın planına doğru): sakin yüz",
  [('A02@gülümsüyor', "dudak ucunda kapalı ağızlı tek kavis"), ('A02@kıracaksın', "baş hafif kalkar, göz efendiye")], CUT, "", "Sırıtış değil; efendinin yüzü kadraj dışı"),
 ('A03', 'KANCA', 'geniş', "Oda geniş: oturan köle, karanlıktan uzanan kollar, yerde kandil",
  [('A03@kırılıyor', "kesme + kısa sarsıntı; gölge plakası kayar (kırık görünmez)"), ('A03@söylemiştim', "aynı sakin yüz, kamera durur")], CUT, "", "Yalnız gölge ve ses; gerçekçi kırık yakın planı yok"),
 ('A04', 'KANCA', 'ayrıntı', "Sahne bir vazo yüzeyi gibi dönmeye başlar; aynı sahnenin farklı vazolarda tekrarları (herkes anlatıyor)",
  [('A04@herkes', "yan yana üç vazoda aynı sahne belirir"), ('A04@ama', "vazolardan biri ostrakon gibi çatlar"), ('A04@anlatmıyor', "kırık parça düşer: arkada boş krem zemin")], CUT, "", "Kırık çömlek mezar taşı ya da kalkan okunmasın"),
 ('A05', 'YOL', 'geniş', "Hierapolis/Pamukkale: beyaz traverten basamakları ve sıcak su havuzları (vazo dilinde krem-beyaz), uzakta antik kent; sonra Roma'ya giden yol",
  [('A05@Pamukkale', "kamera travertenlerden kente kayar"), ('A05@Roma', "yol uzaklaşır, küçük bir figür yürür"), ('A05@filozof', "figür durur")], CUT, "", "Bayrak, harita, güncel yapı yok"),
 ('A06', 'KANCA', 'orta', "Bacak sahnesine dönüş, ama bu kez kamera efendinin karanlık tarafına bakar: yalnız kolu ve halkası",
  [('A06@efendisine', "kamera karanlığa döner, halka parlar"), ('A06@kırdı', "karanlıkta kimse yok: yalnız kol")], CUT, "", "Efendinin yüzü yok"),
 # ───── B · Efendi (fresk; B01@sarayı geçiş) ─────
 ('B01', 'SARAY', 'geniş', "Vazo zemininden saraya: kapıdan dışa açılan sıva maskesi (kapı A); koridorda tomarlı Epaphroditos",
  [('B01@sarayı', "plan içinde fresk geçişi"), ('B01@tomarlarıyla', "koridorda yürüyen figür (walk.js)"), ('B01@Epaphroditos', "figür durur, profil")], CUT, "", "Gri ara kare yok"),
 ('B02', 'SARAY', 'yakın', "Epaphroditos'un siluet profili; bileğinde eski bir iz yerine altın halka (azatlı)",
  [('B02@köleydi', "kısa an: aynı profil bir an kil renginde (köle) sonra siluete döner"), ('B02@azatlı', "halka parlar")], CUT, "", "Pranga okunmasın: halka elde/kolda"),
 ('B03', 'DERS', 'orta', "Nikopolis ders odasının duvarında fresk gibi bir pano: Epaphroditos; yaşlı Epiktetos ona bakar",
  [('B03@efendisi', "pano belirir"), ('B03@nasıl', "Epiktetos öğrencilere döner")], CUT, "", ""),
 ('B04', 'DERS', 'geniş', "Ders odası geniş: Epiktetos anlatır, öğrenciler dağınık",
  [('B04@iki', "Epiktetos iki parmak kaldırır (yumruk değil, el yan)")], CUT, "", "Kalkık düz kol yok"),
 ('B05', 'SARAY', 'orta', "Saray avlusu: Epaphroditos ayakkabıcı köleyi bir alıcıya verir",
  [('B05@satıyor', "alıcı köleyi götürür (walk.js)")], CUT, "", ""),
 ('B06', 'SARAY', 'geniş', "Sarayın imparatorluk kanadı: ayakkabıcı şimdi imparatorun adamlarının arasında, elinde sandalet",
  [('B06@alıyor', "kapı açılır"), ('B06@ayakkabıcısı', "ayakkabıcı başı dik yürür")], CUT, "", ""),
 ('B07', 'SARAY', 'yakın', "Epaphroditos ayakkabıcıya saygıyla eğilir (dizden değil, baş eğer), elinde tomar",
  [('B07@sorsa', "bir köle kapıdan bakar"), ('B07@danışıyor', "Epaphroditos ayakkabıcının yanına oturur")], CUT, "", "Secde/rükû duruşu yok"),
 ('B08', 'SARAY', 'orta', "Bir adam Epaphroditos'un dizlerine kapanır, ağlar",
  [('B08@kapanıp', "adam diz çöker (gövde dik, eller dizlerde)"), ('B08@milyon', "elindeki kesenin ağzı açılır, para görünür")], CUT, "", "Diz çökme secde okunmasın: gövde dik"),
 ('B09', 'DERS', 'geniş', "Ders odası: öğrenciler gülüyor (omuz sarsılır), Epiktetos el kaldırır",
  [('B09@gülüyor', "öğrencilerin omuzları sarsılır"), ('B09@hayır', "Epiktetos başını iki yana sallar")], CUT, "", ""),
 ('B10', 'SARAY', 'yakın', "Epaphroditos'un şaşkın profili, adama eğilir",
  [('B10@zavallı', "el adamın omzuna değmeden durur")], CUT, "", ""),
 ('B11', 'DERS', 'orta', "Epiktetos'un yüzü ve değneği; bacak masanın/khitonun arkasında, görünmez",
  [('B11@alayla', "kaş kalkar"), ('B11@bacağından', "kamera bacağa inecekken durur, yukarı döner")], CUT, "", ""),
 # ───── C · Komplo (fresk, Epiktetos'un anlattığı) ─────
 ('C01', 'SARAY', 'geniş', "Saray koridoru gece; fısıldaşan iki siluet uzakta",
  [('C01@söz', "siluetler ayrılır")], CUT, "", ""),
 ('C02', 'KOMPLO', 'orta', "Epaphroditos bir adamı kolundan tutup tahttaki Nero'ya getirir (Nero siluet, defne tacı)",
  [('C02@komplo', "kapı açılır"), ('C02@getiren', "ihbarcı Nero'nun önünde durur (diz çökmez)")], CUT, "", "Nero oyuncu benzeri değil, siluet"),
 ('C03', 'KOMPLO', 'geniş', "Sarayın dışında kapılar birer birer kapanır; sonra bir mektup tomarı bir ulağa verilir",
  [('C03@öldürülüyor', "üç kapı sırayla kapanır"), ('C03@Seneca', "ulak tomarla yola çıkar; uzakta yaşlı bir figür, bir yazı masası")], CUT, "", "Seneca'nın ölümü gösterilmez (sonraki bölüm)"),
 ('C04', 'KOMPLO', 'yakın', "Senatörün profili, dik, togalı",
  [('C04@konsül', "başını kaldırır")], CUT, "", ""),
 ('C05', 'KOMPLO', 'orta', "İdam yeri: senatör diz çökmüş, boynu uzatılmış; cellat siluet; yalnız gölgeler duvarda",
  [('C05@vuruyor', "kesme: gölgede kısa hareket"), ('C05@çekiyor', "gölge baş geri çekilir"), ('C05@uzatıyor', "gölge baş yeniden uzanır; ışık söner")], CUT, "", "Kan, kesik, başsız beden yok; darağacı yok; yalnız gölge"),
 ('C06', 'KOMPLO', 'geniş', "Epaphroditos bir adama yaklaşır; ikisi ayakta, aralarında masa yok",
  [('C06@soruyor', "Epaphroditos eğilir"), ('C06@efendine', "adam başını çevirir, sırtını döner")], CUT, "", "Sorgu odası birleşimi (masa + karşılıklı iki figür + tepe ışığı) yok"),
 ('C07', 'KOMPLO', 'yakın', "Epaphroditos'un siluet profili donakalır",
  [('C07@efendin', "halka bileğinde parlar, sonra söner")], CUT, "", ""),
 ('C08', 'DERS', 'orta', "Ders odasına dönüş: Epiktetos ayağa kalkar (değnekle), bir öğrenciyi zorba gibi karşısına alır (oyun)",
  [('C08@zorba', "öğrenci kaşlarını çatıp öne çıkar (yumruk yok)")], CUT, "", ""),
 ('C09', 'DERS', 'yakın', "Epiktetos'un yüzü, sakin",
  [('C09@zincire', "kamera aşağı kayar: bacağın üstünde (görünmeyen) zincirin gölgesi"), ('C09@irademe', "kamera yüze döner"), ('C09@Zeus', "gülümser")], CUT, "", "Zincir yalnız gölge; pranga görüntüsü yok"),
 ('C10', 'DERS', 'geniş', "Öğrenciler ve Epiktetos; duvarda iki yarım daire: elinde olan / olmayan (yazısız simge: açık el ve kapalı kapı)",
  [('C10@hapse', "öğrenci 'zorba' güler, oyun biter"), ('C10@ayırmak', "Epiktetos iki eli ayrı tutar: biri açık, biri bırakır")], CUT, "", "İki el dua eder gibi birleşmez"),
 # ───── D · Nero'nun son gecesi (fresk, Roma dışı) ─────
 ('D01', 'SARAY', 'yakın', "Epaphroditos'un elinde tomar, kandil ışığı",
  [('D01@görevi', "tomar kapanır")], CUT, "", ""),
 ('D02', 'ROMA', 'geniş', "Gece Roma'dan çıkan küçük grup (4–5 figür), atlarla; uzakta çiftlik evi",
  [('D02@çöküyor', "sarayın ışıkları söner"), ('D02@kaçıyor', "grup yola çıkar (walk.js)"), ('D02@Epaphroditos', "grup içinde halkalı figür")], CUT, "", ""),
 ('D03', 'ROMA', 'orta', "Çiftlik evinin kapısı; içeride kandil; uzakta atlıların tozu",
  [('D03@atlıların', "toz yaklaşır"), ('D03@kıyıyor', "kapı kapanır, ışık söner (yöntem yok)"), ('D03@Epaphroditos', "kapı aralığında halkalı el")], CUT, "", "Hançer, boğaz, kan yok"),
 ('D04', 'ROMA', 'yakın', "Epaphroditos'un siluet profili, ay ışığı",
  [('D04@bedelini', "yüz karanlığa döner")], CUT, "", ""),
 ('D05', 'YOL', 'orta', "Vazoya dönüş: Epiktetos (genç yetişkin) bir kapıdan çıkar, değnekle",
  [('D05@özgürlüğüne', "kapı arkasında kapanır"), ('D05@söylemiyor', "omuz silker")], CUT, "", "Zincir, pranga yok"),
 ('D06', 'DERS', 'geniş', "Roma'da küçük bir ders: Epiktetos ve birkaç öğrenci bir revakta",
  [('D06@felsefe', "öğrenciler oturur")], CUT, "", "Dizi dik, saf yok"),
 # ───── E · Sürgün ─────
 ('E01', 'YOL', 'ayrıntı', "Bir tomar: ferman, mühür (Roma kartalı yok, yazısız)",
  [('E01@mal', "mühür basılır")], CUT, "", ""),
 ('E02', 'ROMA', 'geniş', "Domitianus siluet (defne tacı) senato önünde; filozoflar kapıdan çıkarılır",
  [('E02@Domitianus', "siluet döner"), ('E02@kovuyor', "kapı açılır, sakallı figürler dağınık çıkar")], CUT, "", "Askerî şiddet yok; zincir yok"),
 ('E03', 'YOL', 'yakın', "Epiktetos'un yüzü, kapı eşiğinde",
  [('E03@filozof', "başını kaldırır, yürür")], CUT, "", ""),
 ('E04', 'YOL', 'geniş', "Deniz ve küçük gemi; sonra Nikopolis kıyısı, topal adam değnekle iner",
  [('E04@denizi', "gemi denizde ilerler"), ('E04@Nikopolis', "kıyı belirir, figür iner (araclar/hareket, topal yürüyüş)")], CUT, "", ""),
 ('E05', 'DERS', 'orta', "Yaşlı Epiktetos derste, gülümseyerek anlatır",
  [('E05@sürgüne', "el yolu gösterir"), ('E05@gülerek', "gülümser (kapalı ağız)")], CUT, "", ""),
 ('E06', 'ROMA', 'geniş', "Fresk dünyası: saray koridoru, bu kez boş",
  [('E06@efendisine', "kapıda halkalı siluet görünür")], CUT, "", ""),
 ('E07', 'ROMA', 'orta', "Epaphroditos askerler arasında yürütülür (siluet), sonra kapı kapanır",
  [('E07@sürgüne', "yürür"), ('E07@öldürtüyor', "kapı kapanır, ışık söner (yöntem yok)"), ('E07@yirmi', "boş koridor")], CUT, "", "İdam gösterilmez"),
 ('E08', 'YOL', 'geniş', "İki yarım: solda fresk koridoru kararır, sağda vazo ders odası aydınlanır (sözcüğe bağlı palet değişimi, plan içinde)",
  [('E08@saraydan', "sol yarı söner"), ('E08@sürgünden', "sağ yarı aydınlanır")], CUT, "", "İki levha saydamlıkla karışmaz"),
 # ───── F · Okul ─────
 ('F01', 'DERS', 'ayrıntı', "Boş tablet ve kalem",
  [('F01@ulaştı', "kalem tablete değer")], CUT, "", ""),
 ('F02', 'DERS', 'geniş', "Nikopolis ders odası (kapı B): gençler gelir, topal ihtiyar konuşur",
  [('F02@gençler', "iki genç girer (walk.js)"), ('F02@konuşuyor', "Epiktetos el açar")], CUT, "", "Kırmızı saç bandı yok"),
 ('F03', 'DERS', 'yakın', "Arrianos tablete yazar (genç, profil)",
  [('F03@Arrianos', "başını kaldırır"), ('F03@tarihçi', "yeniden yazar")], CUT, "", ""),
 ('F04', 'DERS', 'orta', "Yıllar sonra Arrianos (sakallı, olgun) mektup yazar; masada eski tabletler",
  [('F04@mektupta', "mektup açılır"), ('F04@kelimeleriyle', "kalem durur")], CUT, "", ""),
 ('F05', 'DERS', 'ayrıntı', "El kitabının ilk sayfası (rulo): yazı satırları okunmaz",
  [('F05@elimizde', "rulo açılır")], CUT, "", "Okunur Yunanca gerekmiyor"),
 ('F06', 'DERS', 'geniş', "Simge sahnesi (vazo frizi): solda düşünen figür, sağda beden, mal ve ün nesneleri uzaklaşır (kese, defne tacı)",
  [('F06@düşündüğümüz', "sol figür belirir"), ('F06@bedenimiz', "sağ nesneler kayar")], CUT, "", ""),
 ('F07', 'EV', 'orta', "Gece Epiktetos'un evi: ev tanrılarının nişinin yanında demir kandil; pencerede gölge; kandil yok olur",
  [('F07@çalınıyor', "pencerede gölge, kandil kaybolur"), ('F07@toprak', "Epiktetos toprak kandili yerine koyar")], CUT, "", "Niş figürsüz"),
 ('F08', 'DERS', 'yakın', "Epiktetos anlatır, elinde toprak kandil",
  [('F08@hırsız#1', "kandili kaldırır")], CUT, "", "Kandil ışığı başın arkasında değil (hale)"),
 ('F09', 'DERS', 'geniş', "Ders odası, öğrenciler dinler",
  [('F09@bastırmak', "bir öğrenci elini yumruktan açar"), ('F09@ayırmak', "Epiktetos başını sallar")], CUT, "", ""),
 ('F10', 'EV', 'orta', "Epiktetos evinde yalnız; sonra kucağında kundak bebek, yanında bir kadın (dadı)",
  [('F10@yalnız', "kandil yanında oturur"), ('F10@bebeği#1', "bebeği alır, kucağında tutar (profil, sakallı)")], CUT, "", "İkona okunmasın: hale yok, yuvarlak motif yok"),
 ('F11', 'KAYNAK', 'ayrıntı', "Dört yüz yıl sonraki şerhin sayfası (rulo/kodeks; süssüz)",
  [('F11@yorumcudan', "sayfa çevrilir")], CUT, "", "Haç, süs yok"),
 ('F12', 'DERS', 'orta', "Ders odası duvarında Sokrates'in (kel, basık burun) vazo frizi; Epiktetos ona bakar",
  [('F12@Sokrates', "friz belirir")], CUT, "", ""),
 # ───── G · Peki bacak? ─────
 ('G01', 'KANCA', 'yakın', "Bacak sahnesinin donmuş karesi (A01'in karesi)",
  [('G01@bacak', "kare bir sayfaya dönüşür")], CUT, "", ""),
 ('G02', 'KAYNAK', 'orta', "Kelsos (adsız siluet yazıcı) yazar; bacak sahnesi onun rulosundan çıkar (efendinin elleri)",
  [('G02@Kelsos', "yazıcı belirir"), ('G02@yarım', "rulo uzar: aradaki yıllar (çizgiler)")], CUT, "", ""),
 ('G03', 'KAYNAK', 'ayrıntı', "Kelsos'un rulosu ufalanır; satırlar başka bir kitaba geçer (kodeks, süssüz)",
  [('G03@kayboldu', "rulo toza döner"), ('G03@kaldı', "iki satır yeni sayfada kalır")], CUT, "", "Origenes'in kitabının süsü, haç yok; yalnız 013–014. satırın karşılığı"),
 ('G04', 'KAYNAK', 'yakın', "Satırda boşluk: efendinin adının yeri boş; yalnız 'efendisi'",
  [('G04@adı', "boşluk parlar"), ('G04@efendisi', "kelime kalır")], CUT, "", ""),
 ('G05', 'KAYNAK', 'orta', "İkinci anlatı: genç, zayıf Epiktetos değnekle yürür (efendi yok)",
  [('G05@yorumcu', "sayfa"), ('G05@topal', "topal yürüyüş"), ('G05@nedenini', "figür durur")], CUT, "", ""),
 ('G06', 'KAYNAK', 'ayrıntı', "Bizans sözlüğünün sayfası ve ostrakon ΥΠΟ ΡΕΥΜΑΤΟΣ (kapak B)",
  [('G06@sözlüğü', "sayfa açılır"), ('G06@hastalık', "ostrakon belirir")], CUT, "", ""),
 ('G07', 'KAYNAK', 'geniş', "Üçüncü anlatı: hasta yatağında genç (örtü göğüste, yüz açık), yanında kandil",
  [('G07@işkence', "solda bacak sahnesi silinir"), ('G07@yatağı', "yatak belirir")], CUT, "", "Kefen okunmasın"),
 ('G08', 'KAYNAK', 'orta', "Üç anlatı yan yana: efendinin elleri / topal yürüyüş / hasta yatağı",
  [('G08@Kelsos', "sol parlar"), ('G08@hastalığa', "sağ parlar")], CUT, "", ""),
 ('G09', 'KAYNAK', 'yakın', "Tek satır (Kelsos) ve boş ad yeri; yanında Epaphroditos'un silueti soluklaşır",
  [('G09@tek', "satır"), ('G09@Epaphroditos', "siluet soluklaşır")], CUT, "", ""),
 ('G10', 'DERS', 'orta', "Yaşlı Epiktetos ders odasında; bacak görünmez (masa/khiton)",
  [('G10@birkaç', "Epiktetos konuşur"), ('G10@söylemeden', "susar")], CUT, "", "Bacak görünmez (görüntü kuralı)"),
 ('G11', 'DERS', 'geniş', "Duvardaki Sokrates frizi aydınlanır",
  [('G11@Sokrates', "friz"), ('G11@isteyerek', "frizdeki hücre kapısı açık")], CUT, "", ""),
 ('G12', 'DERS', 'yakın', "Kapı C: Epiktetos'un yüzü ve toprak kandil",
  [('G12@yakınıyor', "bir öğrencinin sesi (görünmez)"), ('G12@köle', "baş hafif kalkar, alev kıpırdar"), ('G12@kızacaksın', "sakin bakış")], CUT, "", "Bacak görünmez"),
 ('G13', 'DERS', 'ayrıntı', "Kandil alevi ve gölgesi duvarda",
  [('G13@iradenin', "alev sabitlenir")], CUT, "", ""),
 ('G14', 'DERS', 'orta', "Epiktetos yalnız, öğrenciler gitmiş; değneğine bakar",
  [('G14@köleydi', "değnek"), ('G14@bacağıyla', "eli dizine konar")], CUT, "", ""),
 ('G15', 'KANDIL', 'geniş', "Üç anlatı soluklaşır; ortada yalnız Epiktetos ve kandil",
  [('G15@efendi', "sol siluet söner"), ('G15@hastalık', "sağ söner"), ('G15@sorusu#1', "kamera kandile yaklaşır")], CUT, "", ""),
 # ───── H · Kandil ─────
 ('H01', 'KANDIL', 'ayrıntı', "Toprak kandil, alev",
  [('H01@kandil', "alev kıpırdar")], CUT, "", ""),
 ('H02', 'KANDIL', 'orta', "Bir alıcı keseyi verir, kandili alır; köşede hiciv yazarı not tutar",
  [('H02@yazarı', "yazar belirir"), ('H02@drahmi', "kese el değiştirir")], CUT, "", ""),
 ('H03', 'KANDIL', 'yakın', "Alıcı kandil ışığında rulo okur; hiciv yazarı güler",
  [('H03@ışığında', "rulo açılır"), ('H03@gülüyor', "yazarın omzu sarsılır")], CUT, "", "Kandil başın arkasında değil"),
 ('H04', 'KANCA', 'orta', "Bacak sahnesi son kez: efendinin elleri, altın halka",
  [('H04@zalim', "halka parlar")], CUT, "", ""),
 ('H05', 'KANDIL', 'geniş', "Ekran ikiye: solda efendinin elleri, sağda hasta yatağı; ortada aynı sakin yüz",
  [('H05@zalimin', "sol"), ('H05@hastalığın', "sağ"), ('H05@hayatıdır', "iki yan söner, yüz kalır")], CUT, "", "İki levha saydamlıkla karışmaz"),
 ('H06', 'SARAY', 'orta', "Epaphroditos'un iki hâli: kil renkli köle profili ve fresk siluet saray adamı yan yana",
  [('H06@köle', "sol"), ('H06@Nero', "sağ"), ('H06@söylemiyor', "ikisi de soluklaşır")], CUT, "", ""),
 ('H07', 'KANDIL', 'yakın', "Kandil ve boş tabure",
  [('H07@suçlusu', "alev kıpırdar"), ('H07@koyarsın', "kamera durur")], CUT, "", ""),
 ('H08-0.3', 'KANDIL', 'geniş', "Bitiş ekranı: krem zemin, kandil solda; orta-sağ ve üst YouTube öğelerine boş; fresk sarayın kapısı uzakta (Seneca köprüsü)",
  [('H08@Seneca', "uzakta fresk kapısı aralanır"), ('H08@ekranda', "kapı aralığında yaşlı bir figürün siluet profili (Seneca), sağdaki boş alana bakar")], CUT, "", "Son 20 sn; yazı y < 880"),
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
                    'yazi': yazi, 'hassasiyet': has, 'bolum': at[0], 'sahip': SAHIP[at[0]], 'levha': False}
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
L = ['# Epiktetos: plan listesi (tools/planlar_kaynak.py üretir)', '', '## Setler'] + [f'- **{k}**: {v}' for k, v in SETLER.items()]
L += ['', '| Plan | Zaman | Sahip | Set | Ölçek | Ne | Eylemler | Hassasiyet |', '|---|---|---|---|---|---|---|---|']
for pid, t, es in rows:
    p = planlar[pid]
    L.append(f"| {pid} | {mmss(t)} | {p['sahip']} | {p['set']} | {p['olcek']} | {p['ne'].replace('|','/')} | " + '; '.join(f"{e['at']}: {e['ne']}" for e in p['eylem']).replace('|','/') + f" | {p['hassasiyet']} |")
L += ['', '## 5 sn\'yi aşan eylemsiz aralıklar (sahip sözcüğe bağlı ara eylem ekler)', ''] + [f'- {pid}: en uzun boşluk {g} sn (plan {d} sn)' for pid, g, d in uzun]
open(os.path.join(ROOT, 'planlar.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
if hata: raise SystemExit(f'{hata} sıra hatası')
