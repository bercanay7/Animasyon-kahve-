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
b('A01', K, 'Bir adam, kölesinin bacağını tutmuş, yavaş yavaş büküyor.', 'KEL 013. Görüntü: kapak A, iki el ve bacak; kırık yok; kollar gövdeye yakın (çarmıh okuması olmasın, Fable Ö14). Kapak A vaadi 0:00–0:05.', 'BEDEL 1')
b('A02', K, 'Köle gülümsüyor ve sakin bir sesle diyor ki: "Kıracaksın."', 'KEL 013–014 "smiling and unmoved". Gülümseme görüntüde (merkez notu 3).')
b('A03', K, 'Bacak kırılıyor. Köle yine konuşuyor: "Söylemiştim, kıracaksın."', 'KEL 014 "Did I not tell you that you would break it?" Dram ölçüsü: ses ve gölge.', 'TEPKİ 1')
b('A04', K, 'Bu sahneyi bugün herkes anlatıyor. Ama Epiktetos\'un kendisi, bize ulaşan derslerinde onu bir kez bile anlatmıyor.', 'Söylevler sekiz kitaptı, dördü elde (Long 1877 girişi); bacağın nasıl gittiği elde olanlarda yok. Kapak B vaadi ~0:13 (Fable Ö1: A04/A05 yer değişti).', 'T merak (D1)')
b('A05', K, 'Epiktetos, Hierapolis\'te, bugünkü Pamukkale\'de doğmuş; Roma\'da bir köle, sonra bir filozof.', 'Suda ε 2424 (Hierapolis); Gellius II.18.10 (kölelik). Kimlik cümlesi kancada tek cümle.')
b('A06', K, 'Ben bu hikâyede bacağı büken adama bakıyorum: efendisine. Gerçekten o mu kırdı?', 'Kurye "ben" 1. Başlığın sorusu.', 'T merak (başlık)')

B = 'Efendi'
b('B01', B, 'Roma, imparator Nero\'nun sarayı. Bir adam koridorlarda dilekçe tomarlarıyla dolaşıyor: Epaphroditos.', 'Suetonius Nero 49.3 "a libellis" (dilekçe yazmanı) (roma 012).')
b('B02', B, 'Kendisi de bir zamanlar köleydi. Şimdi azatlı ve Nero\'nun yazmanlarından biri.', 'Oldfather girişi "the freedman and administrative secretary of Nero" (oldfather 008). Azat edenin Nero olduğu söylenmez (Fable Ö5).')
b('B03', B, 'Epiktetos\'un efendisi bu adam. Peki nasıl bir efendi?', 'Suda ε 2424; Oldfather girişi. Nasıl köle olduğu bilinmiyor (Long).', 'T merak (D2)')
b('B04', B, 'Epiktetos yıllar sonra derslerinde onu iki sahneyle anlatacak.', 'SOY I.19, I.26.')
b('B05', B, 'Birinci sahne: efendi, işe yaramaz bulduğu ayakkabıcı kölesini satıyor.', 'SOY I.19.19 (oldfather 115).')
b('B06', B, 'Ayakkabıcıyı imparatorun adamları alıyor; adam imparatorun ayakkabıcısı oluyor.', 'SOY I.19.19 "cobbler to Caesar".')
b('B07', B, 'Artık evde biri efendiyi sorsa cevap hazır: "İşe yaramaz diye sattığı ayakkabıcıya danışıyor."', 'SOY I.19.21 "He is consulting about something with Felicion" (oldfather 118–119); "bizden biri" (ἡμῶν) Epiktetos\'un o evdeki izi. Ad (Felicion) verilmez. Görüntüde eğilme duruşu yok (Fable Ö21).')
b('B08', B, 'İkinci sahne: biri efendinin dizlerine kapanıp ağlıyor. Elinde yalnızca bir buçuk milyon kalmış.', 'SOY I.26.11 (oldfather 126–127). Birim söylenmez (Long denarii, Oldfather sesterces; Fable E6).')
b('B09', B, 'Epiktetos bunu derste anlatırken öğrencileri gülüyor. O soruyor: "Efendi de sizin gibi güldü mü? Hayır."', 'SOY I.26.12 "κατεγέλασεν ὡς ὑμεῖς; οὔ" (oldfather 130).')
b('B10', B, 'Efendi ise şaşkınlıkla sormuş: "Zavallı, buna nasıl dayandın?"', 'SOY I.26.12 "in a tone of amazement… How did you endure it?" (oldfather 128–129). "Elini tutmak" çıkarıldı (Fable E6).')
b('B11', B, 'Epiktetos efendisini alayla anlatıyor. Ama bu sahnelerin hiçbirinde bacağından söz etmiyor.', 'SOY I.19, I.26, I.1.20; bacak yok.', 'M (olaydan sonra tek cümle)')

C = 'Komplo'
b('C01', C, 'Nero\'nun sarayında yanlış bir söz neye mal olur? Epiktetos derste bunu da iki sahneyle anlatacak.', 'Bölüm sorusu (Fable Ö6); cevap C05 ve C06 (olay).', 'T bölüm sorusu')
b('C02', C, 'Nero\'ya karşı bir komplo ortaya çıkıyor. Komployu ihbar eden adamı Nero\'nun önüne getiren Epaphroditos.', 'Tacitus Ann. XV.48 (MS 65), XV.55 (roma dosyası). Piso adı verilmez.')
b('C03', C, 'Komplocular birer birer öldürülüyor. Nero bir ölüm emrini kendi öğretmenine de gönderiyor: filozof Seneca\'ya.', 'Tacitus XV.60. Seneca\'nın ekimi (Fable Ö20: ikiz sahneleri bölmesin diye öne alındı).')
b('C04', C, 'Ölenlerden biri, konsül olmak üzere olan bir senatör.', 'Tacitus XV.49, XV.60; SOY I.1.19 (Lateranus; ad verilmez).')
b('C05', C, 'Epiktetos onun ölümünü yıllar sonra derste anlatacak: cellat vuruyor, darbe zayıf geliyor. Adam bir an boynunu çekiyor, sonra yeniden uzatıyor.', 'SOY I.1.19 "πάλιν ἐξέτεινεν" (oldfather 058–060). Dram ölçüsü: siluet, kan yok.')
b('C06', C, 'Aynı derste bir sahne daha: Epaphroditos birine yaklaşıp suçunun ne olduğunu soruyor. Adam diyor ki: "Bir şey söylemek istersem, efendine söylerim."', 'SOY I.1.20 (oldfather 061–062, 078); konuşan "biri" (τις).')
b('C07', C, 'Efendine, diyor. Nero\'nun en güçlü adamlarından birine: senin de bir efendin var.', 'Oldfather dipnotu "defiance of the officious but all-powerful freedman" (oldfather 063). Okuma.', 'M')
b('C08', C, 'Sonra Epiktetos derste hayalî bir sorgu kuruyor. Karşısında bir zorba var.', 'SOY I.1.21–24 (Fable Ö25).')
b('C09', C, 'Zorba tehdit ediyor: "Seni zincire vururum." Epiktetos cevap veriyor: "Bacağımı zincire vurursun. İrademe Zeus bile güç yetiremez."', 'SOY I.1.23 (oldfather 070–072). Fable E9: "zincire" sözcüğü cevapta da.')
b('C10', C, 'Tehdit sürüyor: "Seni hapse atarım." Cevap: "Bedenimi atarsın." Dersin özü bu: elinde olanla olmayanı ayırmak.', 'SOY I.1.24 "My paltry body, rather!"; I.1.21 (oldfather 065–067, 073). "İlk dersi" → "dersin özü" (Fable Ö7).')

D = "Nero'nun son gecesi"
b('D01', D, 'Efendinin son görevi ne olacak?', 'Bölüm sorusu.', 'T bölüm sorusu')
b('D02', D, 'Üç yıl sonra Nero\'nun gücü çöküyor. Bir gece kentten kaçıyor, bir azatlısının çiftliğine. Yanında birkaç kişi var; biri Epaphroditos.', 'Dio 63.27.3 "rode while it was yet night towards an estate of Phaon, an imperial freedman… Epaphroditus" (roma 020–021). MS 68.')
b('D03', D, 'Atlıların sesi yaklaşırken Nero kendi canına kıyıyor. Yanında, ona yardım eden adam: Epaphroditos.', 'Suetonius Nero 49.3 "iuvante Epaphrodito" (roma 007–013). Yöntem yok; görüntüde hançer ve boğaz yok.', 'BEDEL 3 tohumu')
b('D04', D, 'Epaphroditos bu yardımın bedelini yıllar sonra ödeyecek.', 'Suetonius Dom. 14.4; cevap E07.')
b('D05', D, 'Epiktetos bir gün özgürlüğüne kavuşuyor. Ne zaman, nasıl: kaynaklar söylemiyor.', 'Long 1877 "no evidence"; Oldfather girişi. Fable Ö30.')
b('D06', D, 'Bildiğimiz şu: Roma\'da felsefe dersleri vermeye başlıyor.', 'Gellius XV.11.5; Oldfather girişi.')

E = 'Sürgün'
b('E01', E, 'Düşüncesi ona neye mal oldu?', 'Bölüm sorusu (seri sorusu).', 'T bölüm sorusu (D3)')
b('E02', E, 'Yıllar sonra tahtta Domitianus var. Bir senato kararıyla bütün filozofları Roma\'dan kovuyor.', 'Suetonius Dom. 10.3 (roma 029–030); Gellius XV.11.4 (senato kararı). Yıl verilmez.', 'BEDEL 2')
b('E03', E, 'Epiktetos bir şey yapmış değil. Suçu filozof olmak.', 'Gellius XV.11.4–5 (meslek olarak filozoflar kovuldu; Fable Ö10).')
b('E04', E, 'Kırk yaşlarında, topal bir adam denizi geçiyor ve Yunanistan\'ın kıyısında Nikopolis\'e yerleşiyor.', 'Gellius XV.11.5 "Nicopolim Roma decessit"; Suda (Nikopolis). Yaş 35–45 (DOGRULAMA). Topal: Simplikios "gençliğinden".')
b('E05', E, 'Yıllar sonra derste şunu soracak: "Sürgüne mi gideceğim? Gülerek, neşeyle gitmeme kim engel olabilir?"', 'SOY I.1.22 (oldfather 068–069); genel öğreti, "yıllar sonra derste" olgu (Fable Ö22).', 'TEPKİ 2 (öğreti olarak)')
b('E06', E, 'Roma\'da ise sıra eski efendisine geliyor.', 'Geçiş.')
b('E07', E, 'Domitianus, Nero\'nun ölümüne yardım ettiği gerekçesiyle Epaphroditos\'u önce sürgüne yolluyor, sonra öldürtüyor. Nero öleli yirmi yedi yıl olmuş.', 'Suetonius Dom. 14.4 (sanıldığı için; roma 044–048); Dio 67.14.4 (önce sürgün, sonra idam, MS 95). 68 → 95 = 27 (Fable Ö9, E7).', 'BEDEL 3')
b('E08', E, 'İki eski köle: biri saraydan sürgüne ve ölüme, öteki sürgünden bir ders odasına.', 'Okuma: iki eğri (Fable E7: "efendisiyle birlikte düştü" çıktı).', 'M')

F = 'Okul'
b('F01', F, 'Hiç kitap yazmayan bir adamın sözleri bize nasıl ulaştı?', 'Bölüm sorusu. Arrianos\'un önsözü: Epiktetos yazmadı.', 'T merak (D4)')
b('F02', F, 'Nikopolis\'te bir ders odası. Gençler geliyor, topal ihtiyar konuşuyor.', 'Oldfather girişi "fairly large and well-regarded school" (oldfather 028); SOY I.16.20 "a lame old man". "Küçük" ve "sabahları" çıktı (Fable Ö11).')
b('F03', F, 'Gençlerden biri her söyleneni yazıyor. Adı Arrianos; yıllar sonra ünlü bir tarihçi olacak.', 'Arrianos\'un önsözü.')
b('F04', F, 'Bir mektupta bunu şöyle anlatacak: "Ne söylediyse, elimden geldiğince onun kendi kelimeleriyle yazdım."', 'Arrianos\'un önsözü "αὐτοῖς ὀνόμασιν".')
b('F05', F, 'El kitabı şu cümleyle açılıyor: "Bazı şeyler elimizde, bazıları değil."', 'ENC 1.1 (oldfather 143). Fable Ö7.')
b('F06', F, 'Ne düşündüğümüz, ne istediğimiz, neden kaçındığımız elimizde. Bedenimiz, malımız, ünümüz elimizde değil.', 'ENC 1.1 (oldfather 143–145). Fable Ö30.')
b('F07', F, 'Bir gece Epiktetos\'un evinden demir bir kandil çalınıyor. Kendine diyor ki: "Yarın toprak bir kandil bulursun."', 'SOY I.18.15 (oldfather 107–112). Öğretinin sahnesi (Fable Ö18: tanımdan önce).')
b('F08', F, 'Öğrencilerine de anlatıyor: "Hırsız uyanık kalmakta benden iyiydi. Ama bir kandil için hırsız oldu."', 'SOY I.29.21 (oldfather 136–140).')
b('F09', F, 'Epiktetos\'un Stoacılığı buradan başlar: duyguyu bastırmak değil, gücümüzün nereye yettiğini ayırmak.', 'Stoacılık nedir (ikincil arama ifadesi; ne olduğu ve ne olmadığı). Olaydan sonra tek cümle.', 'M (tanım)')
b('F10', F, 'Uzun yıllar yalnız yaşıyor. Yoksul bir dostu bebeğini sokağa bırakmak üzereyken, bebeği o alıp büyütüyor.', 'Simplikios Ench. 33.7 şerhi (simplikios 038–040; Dübner s. 116, 44–52).')
b('F11', F, 'Bunu dört yüz yıl sonra yazan bir yorumcudan biliyoruz.', 'Simplikios ~530; "geç kaynak" burada ekilir (Fable Ö24).')
b('F12', F, 'Derslerinde sık sık bir adı anıyor: kendisinden beş yüz yıl önce yaşamış, o da hiç kitap yazmamış Sokrates.', 'Söylevler\'de Sokrates sık; seri bağı. Sokrates MÖ 399 → ~MS 100.')

G = 'Peki bacak?'
b('G01', G, 'Peki bacak?', 'Bölüm sorusu; D1\'e dönüş.', 'T')
b('G02', G, 'Kırılma sahnesini ilk kez Kelsos adlı bir yazarda okuyoruz. Epiktetos\'un ölümünden yarım yüzyıl kadar sonra yazıyor.', 'KEL 013; Kelsos 175–180, Epiktetos ö. ~120–135 (DOGRULAMA). Fable Ö1/Ö30.')
b('G03', G, 'Kelsos\'un kitabı kayboldu. Bu satırlar, onu alıntılayan daha sonraki bir yazarın kitabında kaldı.', 'Origenes; konu ve bağlam anılmaz (BRIEF, Fable Ö14). Görüntüde yalnız 013–014. satırların karşılığı.')
b('G04', G, 'Ve o satırlarda efendinin adı yok. Yalnızca: "efendisi".', 'KEL 013 "his master".')
b('G05', G, 'İki geç kaynak daha var. Biri bebeği anlatan yorumcu: Epiktetos\'un bedence güçsüz olduğunu, gençliğinden beri topal olduğunu yazıyor. Nedenini söylemiyor.', 'Simplikios Ench. 9 şerhi "χωλὸς ἐκ νέας ἡλικίας" (simplikios 008). Oldfather: iki hikâyeyle de uyar (oldfather 016–018).')
b('G06', G, 'Öteki, sekiz yüz yıl sonra bir Bizans sözlüğü: bacağının bir hastalık yüzünden sakat kaldığını yazıyor.', 'Suda ε 2424 "ὑπὸ ῥεύματος" (suda 002). "Romatizma" değil "hastalık" (Fable Ö13).')
b('G07', G, 'O zaman sahne bambaşka: bir işkence odası değil, bir hasta yatağı.', 'Kapak B\'nin karşılığı (Fable Ö23).')
b('G08', G, 'Bugünün uzmanları da ikiye bölünüyor. Kimi Kelsos\'a inanıyor, kimi hastalığa.', 'Oldfather 1925 efendi anlatısını olası bulur, Bentley ve "nowadays generally doubted" (oldfather 010–016); Long 1877 Simplikios\'u yeğler (long 011–013). Fable E2.')
b('G09', G, 'Bildiğimiz şu: bir efendinin kırdığını yazan tek kaynak Kelsos. O efendinin Epaphroditos olduğunu söyleyen eski bir kaynak yok.', 'Merkez notu 2 ve Fable E3: başlığın sorusunun olgu cevabı ("efendi" ile "Epaphroditos" ayrılır).', 'Cevap (başlık)')
b('G10', G, 'Epiktetos\'un kendisi ise bacağından birkaç kez söz ediyor. Nasıl sakat kaldığını bir kez bile söylemeden.', 'SOY I.8.14, I.12.24, I.16.20; ENC 9 (Fable E5).')
b('G11', G, 'Bir dersinde önce Sokrates\'i anıyor ve diyor ki: "Sokrates hapiste değildi, çünkü orada isteyerek kalıyordu."', 'SOY I.12.23 (oldfather 094). Seri bağı. Fable E9: konuşan sözden önce.')
b('G12', G, 'Sonra biri yakınıyor: "Bacağım sakat kaldı!" Epiktetos cevap veriyor: "Köle! Tek bir bacak yüzünden mi dünyaya kızacaksın?"', 'SOY I.12.24 (oldfather 095–099); ἀνδράποδον. Yakınan derste kurulan bir ses (Fable E4).', 'Cevap D1 / TEPKİ (kendi)')
b('G13', G, 'Başka bir yerde daha açık: "Topallık bacağın engelidir, iradenin değil."', 'ENC 9 (oldfather 159–160). Fable Ö18: iki alıntı arka arkaya.')
b('G14', G, 'Kendisi köleydi, kendisi topaldı. Bir okumaya göre, bu derslerde kendi bacağıyla konuşuyor.', 'İşaretli okuma (Fable E4).', 'M')
b('G15', G, 'Ben şunu düşünüyorum: efendi de kırmış olsa, hastalık da olsa, bacak onun elinde olmayan bir şeydi. Kimin kırdığı sorusu, onun sorusu değildi.', 'Kurye "ben" 2 (bedel anında yargı; "bence" yerine "ben şunu düşünüyorum").', 'Okuma')

H = 'Kandil'
b('H01', H, 'Ya toprak kandil?', 'Bölüm sorusu (D5); "Peki" tekrarı ve "geriye ne kaldı" kalıbı çıktı (Fable Ö28).', 'T merak (D5)')
b('H02', H, 'Çağdaşı bir hiciv yazarı not ediyor: biri, Epiktetos\'un toprak kandiline üç bin drahmi ödemiş.', 'Lukianos, Adv. Indoct. 13 (Harmon 1921; lukianos 006–009). "Öldükten sonra" çıktı; F07\'deki kandille aynı olduğu söylenmez, "Epiktetos\'un toprak kandili" (Fable Ö12).')
b('H03', H, 'O kandilin ışığında okursa Epiktetos\'un bilgeliğine kavuşacağını sanmış. Hiciv yazarı ona gülüyor.', 'Lukianos Ind. 13.')
b('H04', H, 'Kırılan bacak hikâyesini de belki bu yüzden seviyoruz: içinde bir zalim var.', 'Okuma (işaretli "belki").', 'M')
b('H05', H, 'Bir zalimin karşısında sakin kalmak kahramanlık gibi görünür. Bir hastalığın karşısında sakin kalmak ise yalnızca bir adamın hayatıdır.', 'Okuma (kullanıcıya önerilen rahatsızlık).', 'M')
b('H06', H, 'Epaphroditos da bir zamanlar köleydi; sonra köle sahibi oldu, Nero\'nun adamı oldu. Ama bu bacağı onun kırdığını hiçbir eski kaynak söylemiyor.', 'Olgular yan yana; aklama yok (Fable Ö16). H07 eski hâli çıkarıldı (Fable E8).')
b('H07', H, 'Başına gelen kötülüğün bir suçlusu yoksa, öfkeni nereye koyarsın?', 'İzleyicinin sorusu (hüküm açık).', 'Son soru')
b('H08', H, 'Nero\'nun öğretmeni Seneca\'nın hikâyesi ekranda. Ölüm emrini ona öğrencisi gönderdi.', 'Bitiş ekranı (C03 ekimi; Fable E1). "Ekranda" son 20 sn içinde: seslendirmeden sonra ölçülecek.', 'Bitiş')

json.dump({'voice': 'Emrullah (voice_id seslendirmeden önce creative_list_voices ile bulunacak)',
           'revizyon': 'rev3 (2 Aralık 2026): kaynak denetimi (DOGRULAMA) ve Fable senaryo okuması (fable/senaryo_okumasi.md: 9 engelleyici, 30 öneri) işlendi',
           'not': 'Kısaltmalar: KEL Origenes, Kelsos\'a Karşı VII.53; SOY Söylevler; ENC Encheiridion. Alıntılar bizim Türkçemiz (Long 1877, Crombie 1885, Oldfather). İskelet: Kişōtenketsu + buzdağı.',
           'segments': S}, open(os.path.join(ROOT, 'senaryo.json'), 'w'), ensure_ascii=False, indent=1)
print(len(S), 'segment', sum(len(re.sub(r'\[[^\]]*\]', '', s['tts']).split()) for s in S), 'kelime')
