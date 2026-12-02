"""Senaryo kaynağı: tek tabloda (id, bölüm, alt, kaynak, işaret, [tts]). tts verilmezse alt’tan üretilir:
tırnaklar atılır (konuşan sözden önce adıyla anılır, Sokrates dersi), [calmly] eklenir. Sayıların okunuşu tts’te elle yazılır.
Kullanım: python3 tools/senaryo_uret.py  → senaryo.json"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = []
def b(i, bolum, alt, kaynak, isaret=None, tts=None, **k):
    d = {'id': i, 'bolum': bolum,
         'tts': '[calmly] ' + (tts or re.sub(r'["“”]', '', alt)), 'alt': alt, 'kaynak': kaynak}
    if isaret: d['isaret'] = isaret
    d.update(k); S.append(d)

K = 'Kanca'
b('A01', K, 'Efendi, kölesinin bacağını tutmuş, yavaş yavaş büküyor.', 'KEL (Origenes VII.53, origenes_kelsos_VII53.txt 013). Görüntü: kapak A, iki el ve bacak; kırık yok. Kapak A vaadi 0:00–0:05.', 'BEDEL 1')
b('A02', K, 'Köle gülümsüyor ve sakin bir sesle diyor ki: "Kıracaksın."', 'KEL 013–014 "smiling and unmoved". Gülümseme görüntüde (merkez notu 3).', tts='Köle gülümsüyor ve sakin bir sesle diyor ki: kıracaksın.')
b('A03', K, 'Bacak kırılıyor. Köle yine aynı sesle konuşuyor: "Söylemiştim, kıracaksın."', 'KEL 014 "Did I not tell you that you would break it?" Dram ölçüsü: ses ve gölge, kırık görüntüsü yok.', 'TEPKİ 1')
b('A04', K, 'Bu kölenin adı Epiktetos; Hierapolis\'te, bugünkü Pamukkale\'de doğmuş, Roma\'da büyümüş bir filozof.', 'Suda ε 2424 (Hierapolis); Roma’da kölelik: Gellius II.18 (K2 ajanı). Kimlik cümlesi kancada tek cümle; ana kelime "Epiktetos kimdir" bu cümlenin cevabı.')
b('A05', K, 'Bu sahneyi ilk anlatan Kelsos adlı bir yazar; bugün herkes anlatıyor. Ama Epiktetos\'un kendisi onu bir kez bile anlatmadı.', 'Söylevler’de bacağın nasıl gittiği yok (SOY I.12.24, I.16.20, I.8.14 yalnız topallığı anar). Kapak B vaadi ~0:12 (görüntü: sahne vazo kırığı gibi yırtılır).', 'T merak (D1)')
b('A06', K, 'Ben bu hikâyede bacağı büken adama bakıyorum: efendisine. Gerçekten o mu kırdı?', 'Kurye "ben" 1. Başlığın sorusu.', 'T merak (başlık)')

B = 'Efendi'
b('B01', B, 'Roma, imparator Nero\'nun sarayı. Bir adam koridorlarda dilekçe tomarlarıyla dolaşıyor: Epaphroditos.', 'Suetonius Nero 49 "a libellis" (dilekçe yazmanı). Bölüm sorusu B03.')
b('B02', B, 'Kendisi de bir zamanlar köleydi. Nero onu azat etmiş, yanına almış.', 'Azatlı (libertus): Suetonius Nero 49; SOY I.1.20 Long notu "Nero’s freedman". K2 ajanı.')
b('B03', B, 'Epiktetos\'u satın alan efendi bu adam. Peki nasıl bir efendi?', 'SOY I.19.19–22, I.26.11–12 ("we slaves of Epaphroditus"). Epiktetos’un nasıl köle olduğu bilinmiyor (Long 1877: kaynak yok).', 'T merak (D2)')
b('B04', B, 'Epiktetos yıllar sonra öğrencilerine onu iki sahneyle anlatacak.', 'SOY I.19, I.26 (Arrianos’un notları). Arrianos’un adı F bölümünde.')
b('B05', B, 'Birinci sahne: efendi, işe yaramaz bulduğu bir ayakkabıcıyı satıyor.', 'SOY I.19.19.')
b('B06', B, 'Ayakkabıcıyı imparatorun adamları alıyor; adam imparatorun ayakkabıcısı oluyor.', 'SOY I.19.19 "became Caesar’s shoemaker". Hangi imparator olduğu yazmıyor: "imparatorun".')
b('B07', B, 'Ve Epaphroditos, sattığı adamın önünde eğilmeye başlıyor. "Bizim değerli ayakkabıcımız nasıl?" diye soruyor.', 'SOY I.19.20 "How does the good Felicion do, I pray?" Ad (Felicion) verilmez (merkez notu 1).')
b('B08', B, 'İkinci sahne: biri efendinin dizlerine kapanıp ağlıyor. Elinde yalnızca bir buçuk milyon dinar kalmış.', 'SOY I.26.11–12 "one hundred and fifty times ten thousand denarii".', tts='İkinci sahne: biri efendinin dizlerine kapanıp ağlıyor. Elinde yalnızca bir buçuk milyon dinar kalmış.')
b('B09', B, 'Epiktetos ve öteki köleler kapının arkasında gülüyor.', 'SOY I.26.12 "as we slaves of Epaphroditus did" (laugh).')
b('B10', B, 'Efendi ise adamın elini tutuyor ve soruyor: "Zavallı, buna nasıl dayandın?"', 'SOY I.26.12 "Poor man, how then did you keep silence, how did you endure it?"')
b('B11', B, 'Epiktetos efendisini anlatırken alay ediyor. Ama bu sahnelerin hiçbirinde bacağından söz etmiyor.', 'SOY I.19, I.26; bacak yok (K2 ajanı: Söylevler’in bütününde Epaphroditos geçen yerler).', 'M (olaydan sonra tek cümle)')

C = 'Komplo'
b('C01', C, 'Bir köle korkuyu nerede öğrenir? Epiktetos\'unki bir sorgu odasında başlıyor.', 'Bölüm sorusu.', 'T bölüm sorusu')
b('C02', C, 'Nero\'ya karşı bir komplo ortaya çıkmış. Suçlananlardan biri bir senatör.', 'Tacitus Ann. XV.49, 60 (Piso komplosu, MS 65; Lateranus konsul adayı). Adlar verilmez (merkez notu 1). K2 ajanı.')
b('C03', C, 'Onu sorgulamaya gelen adam Epaphroditos. Suçunun ne olduğunu soruyor.', 'SOY I.1.20 "asked him about the cause of offense".')
b('C04', C, 'Senatör tek cümle söylüyor: "Söyleyeceğim bir şey olursa, efendine söylerim."', 'SOY I.1.20 "If I choose to tell anything, I will tell your master."', tts='Senatör tek cümle söylüyor: söyleyeceğim bir şey olursa, efendine söylerim.')
b('C05', C, 'Efendine. Yani: sen de bir kölesin.', 'Bizim okuma cümlemiz (olaydan sonra tek cümle; "azatlı" olgusu B02). K2: Fable’a "aşırı yorum mu" sorusu.', 'M')
b('C06', C, 'Senatör idam ediliyor. Cellat vuruyor, darbe zayıf geliyor. Adam bir an boynunu çekiyor, sonra yeniden uzatıyor.', 'SOY I.1.19 "stretched out his neck, and received a feeble blow…stretched it out again". Dram ölçüsü: siluet, kan yok.')
b('C07', C, 'Aynı komplo yüzünden Nero bir ölüm emri daha gönderiyor: kendi öğretmeni, filozof Seneca\'ya.', 'Tacitus Ann. XV.60–64 (Seneca’ya ölüm emri; komplo ile bağı). Seneca’nın ekimi (bitiş ekranı köprüsü). K2 ajanı.')
b('C08', C, 'Epiktetos bu sorguyu yıllar sonra derste anlatıyor. Ve ardından kendi kendine bir konuşma kuruyor.', 'SOY I.1.21–24 sırası.')
b('C09', C, 'Biri tehdit eder: "Seni zincire vururum." Epiktetos cevap verir: "Bacağımı vurursun. İrademe Zeus bile güç yetiremez."', 'SOY I.1.23 "You may fetter my leg, but my will not even Zeus himself can overpower."')
b('C10', C, 'Tehdit sürer: "Seni hapse atarım." Cevap: "Bedenimi atarsın." İlk dersi bu: elinde olanla olmayanı ayırmak.', 'SOY I.1.23–24 "My poor body, you mean"; I.1.21 "What is mine, and what is not mine". "İlk dersi" = Söylevler’in ilk bölümü (I.1).')

D = "Nero’nun son gecesi"
b('D01', D, 'Efendinin son görevi ne olacak?', 'Bölüm sorusu.', 'T bölüm sorusu')
b('D02', D, 'Üç yıl sonra Nero\'nun askerleri onu terk ediyor. Senato onu düşman ilan ediyor.', 'Suetonius Nero 47–49 (MS 68). K2 ajanı.', tts='Üç yıl sonra Nero\'nun askerleri onu terk ediyor. Senato onu düşman ilan ediyor.')
b('D03', D, 'Nero kentin dışında küçük bir eve kaçıyor. Yanında birkaç kişi var; biri Epaphroditos.', 'Suetonius Nero 48–49 (Phaon’un villası). K2 ajanı.')
b('D04', D, 'Atlıların sesi yaklaşırken Nero kendi canına kıyıyor. Ona son anda yardım eden el Epaphroditos\'un.', 'Suetonius Nero 49 "iuvante Epaphrodito a libellis". Ayrıntısız (seri hassasiyeti: kendi eliyle ölüm, yöntem yok). K2 ajanı ifadeyi doğrulayacak.', 'BEDEL 3 tohumu')
b('D05', D, 'Bu yardımın bedelini yıllar sonra ödeyecek.', 'Suetonius Dom. 14.4. Cevap E11.')
b('D06', D, 'Epiktetos bu sırada özgür kalıyor. Nasıl, ne zaman: kaynaklar söylemiyor.', 'Long 1877: "I can find no evidence" (azat). Uydurma yok; çekince sahnenin başında bir kez.')
b('D07', D, 'Bildiğimiz şu: Roma\'da ders vermeye başlıyor. Topal bir adam, yanında birkaç öğrenci.', 'Long 1877 (Roma’da öğretti); Gellius XV.11 (Roma’dan sürülen filozoflar arasında). K2 ajanı.')

E = 'Sürgün'
b('E01', E, 'Düşüncesi ona neye mal oldu?', 'Bölüm sorusu (seri sorusu).', 'T bölüm sorusu (D3)')
b('E02', E, 'Nero\'dan sonra tahta oturanlardan biri, Domitianus, filozoflardan hoşlanmıyor.', 'Suetonius Dom. 10.3; Gellius XV.11.4. K2 ajanı.')
b('E03', E, 'Bir fermanla bütün filozofları Roma\'dan kovuyor.', 'Suetonius Dom. 10.3 "banished all philosophers"; Gellius XV.11.4. Yıl verilmez (kaynaklar arasında 89 / 93–95). K2 ajanı.', 'BEDEL 2')
b('E04', E, 'Epiktetos\'un suçu bir eylem değil: düşüncesi. Yaşlanmaya başlamış, topal bir adam yola çıkıyor.', 'Gellius XV.11.5 (Epiktetos da Roma’dan ayrıldı). "Yaşlanmaya başlamış" ~40 yaş: K2’de doğum tarihiyle sınanacak.')
b('E05', E, 'Denizi geçiyor, Yunanistan\'ın kıyısında Nikopolis adlı bir kente yerleşiyor.', 'Gellius XV.11.5; Suda ε 2424 (Nikopolis, Yeni Epir).')
b('E06', E, 'Sürgünü nasıl karşıladığını kendi sözlerinden biliyoruz.', 'SOY I.1.22.')
b('E07', E, 'Epiktetos der ki: "Sürgüne mi gideceğim? Gülerek, neşeyle gitmeme kim engel olabilir?"', 'SOY I.1.22 "I must go into exile. Does any man then hinder me from going with smiles and cheerfulness and contentment?"', 'TEPKİ 2')
b('E08', E, 'Roma\'da ise eski efendisinin sırası geliyor.', 'Geçiş: iki eğri kesişir.')
b('E09', E, 'Domitianus, Nero\'nun ölümüne yardım ettiği için Epaphroditos\'u önce sürüyor, sonra öldürtüyor.', 'Suetonius Dom. 14.4. "Önce sürgün" K2 ajanında doğrulanmazsa "öldürtüyor" kalır.', 'BEDEL 3')
b('E10', E, 'İki eski köle. Biri insanların efendisi oldu ve efendisiyle birlikte düştü.', 'Okuma: iki eğri (İkaros / çukurdaki adam). Olaydan sonra tek cümle.', 'M')
b('E11', E, 'Öteki sürgünde, kendi iradesinin efendisi olmaya çalışıyordu.', 'Okuma (C09 "irade"nin dönüşü).', 'M')

F = 'Okul'
b('F01', F, 'Hiç kitap yazmayan bir adamın sözleri bize nasıl ulaştı?', 'Bölüm sorusu. Arrianos’un önsözü: Epiktetos yazmadı.', 'T merak (D4)')
b('F02', F, 'Nikopolis\'te küçük bir ders odası. Sabahları gençler geliyor, topal ihtiyar konuşuyor.', 'Long 1877; SOY I.16.20 "a lame old man". Gellius II.18 (yaşlılığında Nikopolis). K2 ajanı.')
b('F03', F, 'Gençlerden biri her söyleneni yazıyor. Adı Arrianos; yıllar sonra ünlü bir tarihçi olacak.', 'Arrianos’un önsözü (Lucius Gellius’a mektup); Anabasis. K2 ajanı.')
b('F04', F, 'Bir mektupta bunu şöyle anlatacak: "Ne söylediyse, elimden geldiğince onun sözleriyle yazdım."', 'Arrianos’un önsözü: "whatever I heard him say, the same I attempted to write down in his own words as nearly as possible".', tts='Bir mektupta bunu şöyle anlatacak: ne söylediyse, elimden geldiğince onun sözleriyle yazdım.')
b('F05', F, 'Ders hep aynı yerden başlıyor. Bazı şeyler elimizde, bazıları değil.', 'ENC 1. K2 ajanı.')
b('F06', F, 'Düşüncemiz, isteğimiz, kaçındığımız elimizde. Bedenimiz, malımız, adımız elimizde değil.', 'ENC 1.1 "opinion, impulse, desire, aversion… body, property, reputation, office". K2 ajanı.')
b('F07', F, 'Stoacılık budur: duyguları bastırmak değil, gücün nereye yetip nereye yetmediğini ayırmak.', 'Stoacılık nedir (ikincil arama ifadesi; "ne olduğu ve ne olmadığı" kuralı). Ad: Atina’daki boyalı sütunlu galeri (Stoa Poikile) — gerekirse F08.', 'M (tanım; olaydan sonra tek cümle)')
b('F08', F, 'Bir gece ders odasından demir kandili çalınıyor. Epiktetos ertesi gün toprak bir kandil alıyor.', 'SOY I.18.15; I.29.21. K2 ajanı. D5’in tohumu (H bölümü).')
b('F09', F, 'Öğrencilerine diyor ki: "Hırsız benden daha uyanıktı. Kandil gitti; ben kaldım."', 'SOY I.18.15 "I lost my lamp because the thief was superior to me in vigilance". "Ben kaldım" yorumsal mı: K2 ajanının cümlesine göre düzeltilecek.', tts='Öğrencilerine diyor ki: hırsız benden daha uyanıktı. Kandil gitti; ben kaldım.')
b('F10', F, 'Ve sık sık bir adı anıyor: kendisinden beş yüz yıl önce yaşamış, o da hiç kitap yazmamış Sokrates.', 'Söylevler’de Sokrates sık geçer; seri bağı (1. bölüm). "Beş yüz yıl": Sokrates MÖ 399, Epiktetos ~MS 100 → ~500. K2.', tts='Ve sık sık bir adı anıyor: kendisinden beş yüz yıl önce yaşamış, o da hiç kitap yazmamış Sokrates.')

G = 'Peki bacak?'
b('G01', G, 'Peki bacak?', 'Bölüm sorusu; D1’e dönüş.', 'T')
b('G02', G, 'Sahneyi ilk anlatan Kelsos, Epiktetos\'un ölümünden yarım yüzyıl kadar sonra yazıyor.', 'Kelsos ~175–180; Epiktetos ö. ~135 (K2 ajanı: SEP/Britannica). Kelsos ilk kez burada adıyla: ekim sorunu → A05’e "bir yazarın aktardığına göre" eklenmeli mi? (Fable’a sor).')
b('G03', G, 'Kelsos\'un kitabı kayboldu. Sahne yalnızca başka bir yazarın onu aktardığı satırlarda yaşıyor.', 'Origenes VII.53 (Kelsos’un eseri yalnız Origenes’in alıntılarında). Dinî bağlam anılmaz (BRIEF). Fable ve hassasiyete sorulacak.')
b('G04', G, 'Ve o satırlarda efendinin adı yok. Yalnızca: "efendisi".', 'KEL 013 "when his master was twisting his leg". Ad yok.')
b('G05', G, 'Daha geç iki kaynak başka bir şey söylüyor.', 'Simplikios (6. yy), Suda (10. yy); adlar açıklamada (merkez notu 1).')
b('G06', G, 'Biri, Epiktetos\'un bedeninin küçüklüğünden beri zayıf ve topal olduğunu yazıyor.', 'Simplikios, Encheiridion şerhi (Long 1877 aktarımı; Yunancası K2 ajanı).')
b('G07', G, 'Öteki, bacağının romatizma yüzünden sakat kaldığını.', 'Suda ε 2424 satır 002 "ὑπὸ ῥεύματος".')
b('G08', G, 'Görüntü değişiyor: işkence odası yerine bir hasta yatağı.', 'Görüntü kuralı (bacak sahnesi her anlatıda başka çizilir). Kapak B’nin yırtığı.')
b('G09', G, 'Hiçbir kaynak efendinin adını vermiyor. İlk anlatan yarım yüzyıl sonra yazıyor. Daha geç iki kaynak hastalık diyor.', 'Merkez notu 2: olay olgu cümlesiyle kapanır. Başlığın cevabı: kaynaklar Epaphroditos’u suçlamıyor.', 'Cevap (başlık)')
b('G10', G, 'Epiktetos\'un kendisi ise bacağı hakkında yalnızca şunu söylüyor.', 'Geçiş; I.12.24.')
b('G11', G, 'Önce Sokrates\'i anıyor: "Sokrates hapiste değildi, çünkü orada isteyerek kalıyordu."', 'SOY I.12.23 "So Socrates was not in prison, for he was there willingly." Seri bağı.', tts='Önce Sokrates\'i anıyor: Sokrates hapiste değildi, çünkü orada isteyerek kalıyordu.')
b('G12', G, 'Sonra kendine dönüyor: "Bacağım sakat mı kalacak? Bir bacak yüzünden mi dünyaya kızacaksın?"', 'SOY I.12.24 "Must my leg then be lamed? Wretch, do you then on account of one poor leg find fault with the world?" ("Wretch" Yunanca ἀνδράποδον mu: K2 ajanı).', 'Cevap D1 / TEPKİ (kendi)', tts='Sonra kendine dönüyor: bacağım sakat mı kalacak? Bir bacak yüzünden mi dünyaya kızacaksın?')
b('G13', G, 'Kimin kırdığını söylemiyor. Belki de onun için soru bu değildi.', 'Okuma (işaretli: "belki"). Görüntü: yalnız yüz ve kandil, bacak görünmez.', 'M')
b('G14', G, 'Ben bu cümlede bir şey fark ediyorum: efendi suçlu olsa da, hastalık suçlu olsa da, bacak elinde olmayan bir şey.', 'Kurye "ben" 2 (bedel anında yargı). ENC 9 ("topallık bacağın engelidir, iradenin değil") K2 ajanı doğrularsa G15.', 'Okuma')
b('G15', G, 'Başka bir yerde açıkça söylüyor: "Topallık bacağın engelidir, iradenin değil."', 'ENC 9. K2 ajanı doğrulamazsa çıkar.')

H = 'Kandil'
b('H01', H, 'Peki ondan geriye ne kaldı?', 'Bölüm sorusu (D5).', 'T merak (D5)')
b('H02', H, 'Öldükten sonra o toprak kandil bir koleksiyoncuya üç bin drahmiye satılıyor.', 'Lukianos, Adv. Indoctum 13. K2 ajanı; doğrulanmazsa H02–H04 çıkar.', tts='Öldükten sonra o toprak kandil bir koleksiyoncuya üç bin drahmiye satılıyor.')
b('H03', H, 'Bir yazar ona gülüyor: kandilin ışığında okursa Epiktetos\'un bilgeliğine kavuşacağını sanmış.', 'Lukianos Ind. 13 (alay). Ad verilmez (merkez notu 1).')
b('H04', H, 'Bugün de onun sözlerini kandil gibi alıp satıyoruz: "Psikologdan daha güçlü on beş öğüt."', 'Rakip rafı (talep taraması; telif: başlık alıntısı kısa, kanal adı verilmez). Hassasiyet: rakibi küçümseme tonu Fable’a.', 'M (olaydan sonra)', tts='Bugün de onun sözlerini kandil gibi alıp satıyoruz: psikologdan daha güçlü on beş öğüt.')
b('H05', H, 'Ve kırılan bacak hikâyesini seviyoruz, çünkü içinde bir zalim var.', 'Okuma (kullanıcıya önerilen rahatsızlık).', 'M')
b('H06', H, 'Bir zalimin karşısında sakin kalmak kahramanlık gibi görünür. Bir hastalığın karşısında sakin kalmak ise yalnızca bir adamın hayatıdır.', 'Okuma ("bence" bağlamında; G14’ün devamı).', 'M')
b('H07', H, 'Belki hikâyeyi efendiye biz yükledik. Epaphroditos köle sahibiydi, Nero\'nun adamıydı; ama bu bacağı kırdığını hiçbir kaynak söylemiyor.', 'Kötüyü anlamak aklamak değildir: olgu + çekince yok, "belki" işaretli.')
b('H08', H, 'Hikâyenin sonunda iki adam var. Biri öfkesini koyacak bir efendi bulamadı; öteki ondan bir kötü adam yaptı: biz.', 'Kapanış imgesi. K2: "biz" yükü ağır mı (Fable).')
b('H09', H, 'Başına gelen kötülüğün bir suçlusu yoksa, öfkeni nereye koyarsın?', 'İzleyicinin sorusu (hüküm açık).', 'Son soru')
b('H10', H, 'Kendi öğretmenine ölüm emri gelen filozof Seneca\'nın hikâyesi ekranda. Ona o emri gönderen Nero\'nun yanındaki adamı artık tanıyorsun.', 'Bitiş ekranı köprüsü (C07 ekimi). "Ekranda" son 20 sn içinde (seslendirmeden sonra ölçülecek).', 'Bitiş')

json.dump({'voice': 'Emrullah (voice_id seslendirmeden önce creative_list_voices ile bulunacak)',
           'revizyon': 'rev1 (2 Aralık 2026): merkezin K1 notları işlendi; kaynak denetimi sürüyor',
           'not': 'Kısaltmalar: KEL Origenes, Kelsos\'a Karşı VII.53; SOY Söylevler; ENC Encheiridion. Alıntılar bizim Türkçemiz (Long 1877, Crombie 1885, Oldfather). İskelet: Kişōtenketsu + buzdağı.',
           'segments': S}, open(os.path.join(ROOT, 'senaryo.json'), 'w'), ensure_ascii=False, indent=1)
print(len(S), 'segment', sum(len(re.sub(r'\[[^\]]*\]', '', s['tts']).split()) for s in S), 'kelime')
