"""Plan listesi kaynağı (Sokrates; yönetmen: ana oturum). Çalıştır: python3 tools/planlar_kaynak.py
Çıktı: planlar.json, planlar.js (window.PLAN), planlar.md. Çapa yazımı film.js A() ile aynı: 'B02', 'B02@kelime', 'B02@kelime#1', '+0.4'.
Denetimler: çapa çözülüyor mu, planlar zaman sırasında mı, ardışık iki plan aynı ölçekte mi, 5 sn'yi aşan eylemsiz aralık, levha ≤ 8 sn.
Üslup (K3, merkez onayı 3 Aralık): kırmızı figür vazo; F02@hastaydı'da plan içinde beyaz zeminli lekythos (F bölümü beyaz zemin).
Görüntü kuralı: yazı yalnız Platon'un elinden çıkar; Sokrates'in sahnelerinde okunur yazı yok."""
import json, re, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tl = open(os.path.join(ROOT, 'timeline.js'), encoding='utf-8').read()
CUES = json.loads(re.search(r'window\.CUES = (\{.*?\});', tl, re.S).group(1))
WORDS = json.loads(re.search(r'window\.WORDS = (\[.*?\]);', tl, re.S).group(1))
DUR = float(re.search(r'window\.DUR\s*=\s*([\d.]+)', tl).group(1))

SETLER = {
 'DAVID': "Gerçek görsel: J.-L. David, Sokrates'in Ölümü (1787, Met 31.45, kamu malı; kapi/vazo/gorsel). Kırpma, yavaş kayma, küçük kırmızı ok. Künye y < 880",
 'ATINA': "Atina dışı ve gece: Akropolis silueti, hapishane yapısı, yollar, liman (Pire), surlar, Akademi korusu yolu. Kırmızı figür, soğuk lacivert alacakaranlık",
 'CARSI': "Agora: stoa sütunları, tezgâhlar, dağınık kalabalık (sıra yok), Dionysos tiyatrosunun önü, Tholos. Yalınayak Sokrates (kel, basık burun, kırçıl sakal; lib/vazo HAIR_BALD, snub)",
 'MAHKEME': "Halk mahkemesi: basamaklı oturan yüzlerce yargıç (düzensiz, sıra değil), kürsü, oy taşları ve iki kap. Dinleyenler arasında genç Platon",
 'EV': "Sokrates'in evi: Ksanthippe ve üç oğul (işaretli canlandırma); hale ya da başın çevresinde yuvarlak motif yok",
 'HUCRE': "Hücre: taş duvar, küçük parmaklıklı pencere, ahşap yatak, tabure, kandil. Zincir yalnız D03'te ve belirsiz. Kriton (yaşıt, sakallı)",
 'RUYA': "Simgesel yüzey: siyah sır üstünde kırmızı figür; rüyadaki lir ve ışık (tanrı figürle çizilmez), Ezop hayvanları (tilki, karga) duvarda; yasaların gölgeleri kapı aralığında (figür değil, ölüm meleği okunmasın)",
 'PLATON': "Platon: rulo dizlerinde, taburede; yazı yalnız onun elinden çıkar (Yunanca büyük harf). F02@hastaydı'ya kadar kırmızı figür, sonra beyaz zeminli lekythos (kapi K3 D planı)",
 'AKADEMI': "Beyaz zemin: Akademi korusu (zeytin ağaçları), öğrenciler, raflarda değil sepetlerde rulolar; Ilissos kıyısı (Phaidros); Aristophanes'in sahnesi (sepette Sokrates, komedi maskesi)",
 'SON': "Bitiş: beyaz zemin üstünde Epiktetos'a köprü ve son soru; son 20 sn bitiş ekranı (orta-sağ ve üst YouTube öğelerine boş)",
}
SAHIP = {'A': 'SAHİP-1', 'B': 'SAHİP-1', 'C': 'SAHİP-1', 'D': 'SAHİP-2', 'E': 'SAHİP-2', 'F': 'SAHİP-3'}
CUT = {'type': 'cut'}
def FADE(d=.6): return {'type': 'fade', 'dur': d, 'end': True}

# (çapa, set, ölçek, ne, [(çapa, eylem)], geçiş, ekran yazısı, hassasiyet)
P = [
 # ───── A · Kanca (kapak A ilk 5 sn, kapak B ~12 sn) ─────
 ('A01-0.5', 'DAVID', 'ayrıntı', "İlk kare kâse: David'in tablosunda kâseye uzanan el ve kâse, sıcak ışık; kamera çok yavaş geri çekilir (ilk kare testi: neye bakmalı = kâse)",
  [('A01@Kaçabilirdi', "kamera Sokrates'in kalkık eline doğru kayar"), ('A01@Kaçmadı', "kayma durur; kâse karenin ortasında")], CUT, "künye: J.-L. David, Sokrates'in Ölümü, 1787 (Met)", "Tabloda çıplak gövde ve yerde zincir: kırp, kâse ve el odakta"),
 ('A02', 'DAVID', 'geniş', "Kamera tablonun soluna, yatağın ayak ucunda başı önüne düşmüş yaşlı adama kayar",
  [('A02@tablosunda', "küçük kırmızı ok yaşlı adamı gösterir"), ('A02@oturuyor', "ok durur, adamın çevresi hafifçe aydınlanır")], CUT, "", ""),
 ('A03', 'PLATON', 'orta', "Genç Platon (kırmızı figür) taburede, rulo dizlerinde; yazar. Yazı onun elinden çıkar",
  [('A03@yazarken', "kalem ruloya değer"), ('A03@hastaydı', "son satır yazılır: ΠΛΑΤΩΝ ΔΕ … (okunur değil, fırça)")], FADE(.5), "", ""),
 ('A04', 'HUCRE', 'yakın', "Sokrates profil (kel, kırçıl sakal), elleri boş ve açık önünde; yazı yok",
  [('A04@kitap', "boş eller hafifçe açılır")], CUT, "", "Kalkık düz kol ya da yumruk yok"),
 ('A04@Ondan', 'PLATON', 'ayrıntı', "Platon'un eli ve kalem: satır satır yazı çıkar",
  [('A04@eliyle', "kalem bir satırı bitirir")], CUT, "", ""),
 ('A05', 'ATINA', 'orta-yakın', "Gece Atina: hapishane bir yanda; kamera uzaktaki bir evin yanan penceresine (Platon) kayar (işaretli canlandırma)",
  [('A05@öğrenciye', "kamera pencerede durur, lamba titrer")], FADE(.5), "", ""),
 # ───── B · Soru soran adam ─────
 ('B01', 'CARSI', 'geniş', "Çarşı: stoa, tezgâhlar, dağınık kalabalık; yalınayak Sokrates yürür (araclar/hareket)",
  [('B01@durduruyor', "bir tezgâhçının önünde durur, adam dönüp bakar")], CUT, "", "Kalabalık sırasız; eğilen dizi yok"),
 ('B02', 'CARSI', 'orta', "Sokrates ve miğferli komutan (Lakhes, ad yok) karşılıklı ama yan yana; komutan kalkanına dayanır",
  [('B02@kalır', "komutan kalkanı yere sağlam basar"), ('B02@kaçmaz', "başını iki yana sallar")], CUT, "", "Masa + iki figür + tek ışık konisi (sorgu) yok"),
 ('B03', 'CARSI', 'yakın', "Sokrates sorar (profil, el açık)",
  [('B03@İskitler', "sözcükte geçiş: yakın plandan çıkılır")], CUT, "", ""),
 ('B03@İskitler', 'CARSI', 'geniş', "Vazo frizi gibi: İskit atlı okçular geri çekilirken dönüp ok atar (kırmızı figürün bilinen motifi)",
  [('B03@korkak', "atlılar çerçeveden çıkar")], CUT, "", "Kalkık kol selam okunmasın: yay gergin, kol bükük"),
 ('B04', 'CARSI', 'ters açı', "Komutanın yüzü: kaşları çatılır, susar",
  [('B04@Devlet', "geçiş: devlet adamları")], CUT, "", ""),
 ('B04@Devlet', 'CARSI', 'orta', "Bir devlet adamı Sokrates'ten öfkeyle uzaklaşır; çevredekiler fısıldaşır",
  [('B04@nefret', "adam elini savurur, döner gider")], CUT, "", ""),
 ('B06', 'CARSI', 'geniş', "Sokrates'in peşinde gençler; içlerinden biri öne çıkar",
  [('B06@Platon', "genç Platon başını kaldırır (yüzü ilk kez)")], CUT, "", ""),
 ('B07', 'CARSI', 'orta', "Dionysos tiyatrosunun önünde Platon, kolunda rulolar; Sokrates konuşur, Platon dinler",
  [('B07@ateşe', "Platon ruloları mangala bırakır; alev yükselir (renk tek sıcak nokta)")], CUT, "", "Alev küçük ve mangalda"),
 ('B08', 'ATINA', 'geniş', "Savaşın sonu: uzun surların taşları sökülür; kent sönük",
  [('B08@otuz', "basamakta oturan otuz kişilik kurul belirir (yarım daire, sırasız)"), ('B08@akrabaları', "kuruldan iki figür hafifçe aydınlanır")], CUT, "", "Otuz figür sıra değil, yarım daire ve farklı pozlar"),
 ('B09', 'CARSI', 'orta', "Tholos (yuvarlak yapı) önünde beş adam; görevli bir yönü gösterir",
  [('B09@Dördü', "dördü bir yöne yürür"), ('B09@evine', "Sokrates ters yöne, tek başına yürür (araclar/hareket)")], CUT, "", "İşaret eden kol bükük; selam okunmasın"),
 ('B10', 'ATINA', 'orta-yakın', "Pnyx: halk yeniden toplanır; gökyüzü açılır",
  [('B10@mahkemeye', "bir görevli Sokrates'in kapısına gelir, elinde çağrı (yazısız)")], FADE(.5), "", ""),
 # ───── C · Mahkeme ─────
 ('C01', 'MAHKEME', 'geniş', "Halk mahkemesi: basamaklarda yüzlerce yargıç, ortada kürsü; kamera yaklaşır",
  [('C01@mahkemeye', "kalabalık susar")], CUT, "MÖ 399", "Yargıçlar düzensiz, farklı pozlar; namaz safı okunmasın"),
 ('C02', 'MAHKEME', 'orta', "Suçlayan konuşur; yargıçlar başlarını çevirir",
  [('C02@tanrıları', "suçlayanın eli göğe değil kürsüye"), ('C02@gençleri', "bakışlar gençlere döner")], CUT, "", ""),
 ('C03', 'MAHKEME', 'ters açı', "Dinleyenler arasında genç Platon",
  [('C03@Platon', "Platon öne eğilir")], CUT, "", ""),
 ('C04', 'MAHKEME', 'orta', "Sokrates kürsüde konuşur",
  [('C04@Aristophanes', "geçiş: komedi sahnesi")], CUT, "", ""),
 ('C04@Aristophanes', 'AKADEMI', 'geniş', "Tiyatro sahnesi (kırmızı figür): sepette havada asılı, maskeli bir 'Sokrates'; seyirciler güler",
  [('C04@havada', "sepet sallanır"), ('C04@saçma', "seyirciler el çırpar")], CUT, "", "Komedi maskesi karikatür sınırında; sepet ip darağacı okunmasın (ip kıvrımlı, vinç yok)"),
 ('C05', 'MAHKEME', 'yakın', "Yaşlı bir yargıç: gülümser, hatırlar",
  [('C05@çocukken', "bakışı aşağı kayar")], CUT, "", ""),
 ('C06', 'MAHKEME', 'orta', "Başka bir sanık çocuklarını öne iter, yalvarır (geçmişten bir sahne)",
  [('C06@Evde', "geçiş: ev")], CUT, "", ""),
 ('C06@Evde', 'EV', 'geniş', "Ev: Ksanthippe ve üç oğul (biri neredeyse yetişkin, ikisi çocuk); kapı aralık",
  [('C06@getirmedi', "kesme: mahkemede Sokrates yalnız")], CUT, "", "Kucağında çocuklu kadın: başın çevresinde yuvarlak motif yok (Meryem ikonası okunmasın)"),
 ('C07', 'MAHKEME', 'yakın', "Sokrates yargıçlara konuşur (profil)",
  [('C07@felsefeyi', "eli açık, avuç yukarı")], CUT, "", ""),
 ('C08', 'MAHKEME', 'geniş', "Sokrates kürsüde, karşısında basamaklar dolusu yargıç; tek başına",
  [('C08@tanrıya', "gökten tek ışık şeridi (tanrı figürle çizilmez)"), ('C08@Nefes', "kamera Sokrates'e yaklaşır")], CUT, "", "Işık şeridi başın çevresinde hale olmasın"),
 ('C09', 'MAHKEME', 'ayrıntı', "Oy taşları iki kaba düşer; biri doluyor",
  [('C09@Suçlu', "son taş düşer"), ('C09@otuz', "küçük bir taş öbeği öbür kaba kayar ve geri döner")], CUT, "", ""),
 ('C10', 'ATINA', 'geniş', "Simgesel: kent kapıları; yolda yaşlı bir adam (canlandırma)",
  [('C10@kovulurum', "kapılar birer birer kapanır")], CUT, "", ""),
 ('C11', 'MAHKEME', 'yakın', "Sokrates başını kaldırır",
  [('C11@Delfi', "arka planda uzak bir tapınağın ışığı"), ('C11@Sorgulanmamış', "ışık söner, Sokrates yargıçlara döner")], CUT, "", ""),
 ('C12', 'MAHKEME', 'orta', "İki kefil ayağa kalkar: yaşlı Kriton ve genç Platon",
  [('C12@Kriton', "Kriton kalkar"), ('C12@Platon', "Platon kalkar")], CUT, "", ""),
 ('C13', 'MAHKEME', 'ayrıntı', "Oy kapları yeniden: taşlar tek kaba",
  [('C13@ölümü', "kap dolar")], CUT, "", ""),
 ('C14', 'MAHKEME', 'orta', "Sokrates yargıçlara son sözünü söyler; ön planda gençlerin başları",
  [('C14@çoğalacak', "kalabalıktan gençler başını kaldırır"), ('C14@sert', "kamera genç Platon'a")], FADE(.6), "", ""),
 # ───── D · Hücre ─────
 ('D01', 'ATINA', 'geniş', "Pire limanı: kıçı çelenkli kutsal gemi açılır",
  [('D01@sefer', "yelken dolar")], CUT, "", ""),
 ('D02', 'ATINA', 'ayrıntı', "Ufukta gemi; rüzgâr ters, dalgalar",
  [('D02@ters', "yelken boşalır")], FADE(.5), "", ""),
 ('D03', 'HUCRE', 'orta', "Hücre: Sokrates oturur, ayak bileğinde belirsiz bir halka",
  [('D03@bekledi', "pencereden ışık kayar")], CUT, "", "Zincir belirsiz; pranga yakın planı yok"),
 ('D04', 'HUCRE', 'yakın', "Sokrates balmumu tableti dizine koyar; tablet arkadan görünür, yazı görünmez",
  [('D04@şiir', "kalem tablete değer")], CUT, "", "Sokrates'in sahnesinde okunur yazı yok"),
 ('D05', 'RUYA', 'geniş', "Rüya: siyah sır üstünde bir lir ve ışık; uyuyan Sokrates'in silueti",
  [('D05@müzik', "lirin telleri titrer")], CUT, "", "Tanrı figür değil ışık"),
 ('D06', 'RUYA', 'orta', "Duvarda Ezop hayvanları belirir: tilki, karga; bir yanda Apollon'un lir motifi",
  [('D06@Apollon', "lir belirir"), ('D06@Ezop', "tilki ve karga")], CUT, "", ""),
 ('D07', 'HUCRE', 'ayrıntı', "Tablet: balmumu güneşte yumuşar, iz silinir",
  [('D07@şüpheli', "tablet boşalır")], FADE(.5), "", ""),
 ('D08', 'HUCRE', 'geniş', "Şafak öncesi: gardiyan kapıyı açar, Kriton girer",
  [('D08@iyilik', "gardiyan başını eğip geri çekilir")], CUT, "", ""),
 ('D09', 'HUCRE', 'orta', "Kapı B planı: Sokrates yana dönük uyur, örtü göğsünde, bir kol dışarıda, göğüs nefesle iner kalkar; Kriton taburede, elleri dizinde (merkez notu 3: E24'teki örtüden ayrışır)",
  [('D09@kıyamadı', "Kriton elini uzatır, geri çeker"), ('D09@bekledi', "pencere ağarır")], CUT, "", "Uyku mu ölüm mü: örtü göğüste, kol dışarıda, nefes"),
 ('D10', 'HUCRE', 'yakın', "Kriton'un yüzü: endişe",
  [('D10@Sokrates', "Sokrates uyanmış, sakin (yakına kesme yok; Kriton'un yüzünden Sokrates'e yatay kayma)")], CUT, "", ""),
 ('D11', 'ATINA', 'geniş', "Kaçış yolu: dağlar arasından kuzeye giden yol; bir kese para (ayrıntı aynı planda büyür)",
  [('D11@Para', "kese parlar"), ('D11@Tesalya', "yol aydınlanır")], CUT, "", ""),
 ('D12', 'HUCRE', 'orta', "Kriton ayağa kalkar, kapıyı gösterir",
  [('D12@büyütecektin', "Kriton oturur, başı önde")], CUT, "", ""),
 ('D13', 'RUYA', 'geniş', "Kapı aralığında ışık; kapıda uzun gölgeler belirir (yasalar: figür değil gölge)",
  [('D13@yasaları', "gölgeler büyür")], CUT, "", "Gölgeler kanatsız, yüzsüz ama melek/hayalet değil: sütun ve insan karışımı"),
 ('D14', 'HUCRE', 'yakın', "Sokrates kapıya bakar",
  [('D14@şehir', "gözleri kısılır")], CUT, "", ""),
 ('D15', 'RUYA', 'orta', "Duvarda gölgeler mahkeme sahnesini oynar: kürsü ve sürgün yolu",
  [('D15@Seçmedin', "sürgün yolu silinir")], CUT, "", ""),
 ('D16', 'RUYA', 'ayrıntı', "Kapı aralığındaki ışık daralır",
  [('D16@insanlar', "ışık tek çizgiye iner")], CUT, "", ""),
 ('D17', 'HUCRE', 'yakın', "Sokrates Kriton'a döner",
  [('D17@duyamıyorum', "gözlerini kapar")], CUT, "", ""),
 ('D18', 'HUCRE', 'geniş', "Kriton başı önde; Sokrates yerinde oturur (B02'deki komutanın duruşunun aynası)",
  [('D18@kaçmadı', "kapı yavaşça kapanır"), ('D18@yerinde', "kamera durur")], CUT, "", ""),
 ('D19', 'CARSI', 'orta', "Ayna kompozisyon: solda çarşıda Otuzlar'a sırtını dönen Sokrates, sağda hücrede oturan Sokrates (iki kare yan yana, tek plan)",
  [('D19@boyun', "sol yarı söner")], FADE(.6), "", ""),
 # ───── E · Son gün ─────
 ('E01', 'ATINA', 'geniş', "Gece hapishane; kapı aralığında ışık",
  [('E01@son', "ışık titrer")], CUT, "", ""),
 ('E02', 'ATINA', 'orta', "Limana giren gemi; sabah hapishane kapısında öğrenciler",
  [('E02@Ertesi', "geçiş aynı planda: kapıdaki öğrenciler"), ('E02@Platon', "öğrencilerin arasında bir boşluk")], CUT, "", ""),
 ('E03', 'HUCRE', 'orta-yakın', "İçeride Ksanthippe, kucağında küçük oğul, Sokrates'in yanında",
  [('E03@oturuyordu', "Ksanthippe başını kaldırır")], CUT, "", "Hale ve yuvarlak motif yok"),
 ('E04', 'HUCRE', 'yakın', "Ksanthippe haykırır (profil, ağız açık)",
  [('E04@son', "eli göğsüne")], CUT, "", ""),
 ('E05', 'HUCRE', 'orta', "Sokrates Kriton'a bakar; Kriton'un adamları Ksanthippe'yi götürür, göğsünü döver",
  [('E05@götürdü', "kapı kapanır")], CUT, "", "Dövme jesti kol bükük, kendine zarar okunmasın"),
 ('E06', 'HUCRE', 'geniş', "Öğrenciler hücrede dağınık oturur, gün ışığı kayar (zaman geçer)",
  [('E06@ruha', "ışık turuncuya döner")], CUT, "", "Halka hâlinde diz çökmüş dizi yok"),
 ('E07', 'HUCRE', 'orta', "Kriton sorar",
  [('E07@isteğin', "Kriton öne eğilir")], CUT, "", ""),
 ('E08', 'HUCRE', 'yakın', "Sokrates cevap verir",
  [('E08@yolu', "eli kapıyı değil öğrencileri gösterir")], CUT, "", ""),
 ('E09', 'HUCRE', 'orta', "Sokrates güler",
  [('E09@kaçmayayım', "omuzları sarsılır")], CUT, "", ""),
 ('E10', 'HUCRE', 'yakın', "Sokrates kendi göğsüne dokunur",
  [('E10@cesedi', "geçiş aynı planda: boş yatak")], CUT, "", ""),
 ('E11', 'HUCRE', 'geniş', "Öğrenciler dinler; konuşan Sokrates (kurye'nin yorumu)",
  [('E11@konuşması', "kamera öğrencilerin yüzlerine kayar")], CUT, "", ""),
 ('E12', 'HUCRE', 'orta', "Çocuklar ve ailenin kadınları gelir; Sokrates konuşur; giderler",
  [('E12@gönderdi', "kapı kapanır")], CUT, "", "Hale yok"),
 ('E13', 'ATINA', 'geniş', "Kapı A planı: alacakaranlıkta Atina, güneş tepelerde",
  [('E13@görevlisi', "hapishane kapısında ışık")], CUT, "", ""),
 ('E14', 'HUCRE', 'orta', "Görevli ağlar, döner, çıkar",
  [('E14@çıktı', "kapı aralığı")], CUT, "", ""),
 ('E15', 'HUCRE', 'yakın', "Kriton pencereyi gösterir: tepelerde güneş",
  [('E15@acele', "Kriton'un eli iner")], CUT, "", ""),
 ('E16', 'HUCRE', 'orta', "Sokrates başını iki yana sallar",
  [('E16@gülünç', "ellerini dizine koyar")], CUT, "", ""),
 ('E17', 'HUCRE', 'geniş', "BEDEL: bir adam elinde kâseyle girer",
  [('E17@zehir', "kâse tek sıcak nokta")], CUT, "", ""),
 ('E18', 'HUCRE', 'yakın', "Kapı C planı: Sokrates kâseyi alır; kâse derin, iç yüzü görünür (merkez notu 1); kol tek kontur (notu 2)",
  [('E18@Titremedi', "el sabit"), ('E18@baktı', "göz adama")], CUT, "", "Kutsal kâse/kupa/tava okunmasın; kol manken gibi parçalı olmasın"),
 ('E19', 'HUCRE', 'orta', "Arkadan: Sokrates kâseyi kaldırır ve içer (siluet; dudağa yakın plan yok)",
  [('E19@içti', "kâse iner, boş")], CUT, "", "Symposion okunmasın: tek figür, arkadan, kâse sade"),
 ('E20', 'HUCRE', 'geniş', "Öğrenciler ağlar; Kriton kalkıp çıkar; biri yüzünü örter",
  [('E20@Kriton', "Kriton kapıya"), ('E20@ağlamaya', "bir öğrenci başını eğer")], CUT, "", ""),
 ('E21', 'HUCRE', 'orta', "Sokrates azarlar; öğrenciler susar",
  [('E21@sustular', "herkes başını kaldırır")], CUT, "", ""),
 ('E22', 'HUCRE', 'geniş', "Sokrates hücrede yürür, sonra uzanır",
  [('E22@uzandı', "yatağa uzanır")], CUT, "", ""),
 ('E23', 'HUCRE', 'ayrıntı', "Zehri veren adamın eli Sokrates'in ayağına",
  [('E23@Hissetmiyordu', "el çekilir")], CUT, "", "Yalnız ayak ve el; gerçekçi ayrıntı yok"),
 ('E24', 'HUCRE', 'orta', "Yatakta Sokrates; örtü yüzüne çekili (himation, kıvrımlı, renkli; D09'dan ayrışır)",
  [('E24@örtülmüştü', "ışık soğur")], CUT, "", "Kefen okunmasın: himation kıvrımlı, kenarı renkli"),
 ('E25', 'HUCRE', 'yakın', "Örtü açılır; son söz (profil)",
  [('E25@horoz', "dudaklar kıpırdar"), ('E25@unutma', "baş yastığa döner")], CUT, "", ""),
 ('E26', 'HUCRE', 'orta', "Kriton eğilir, sorar; cevap yok",
  [('E26@gelmedi', "sessizlik")], CUT, "", ""),
 ('E27', 'HUCRE', 'ayrıntı', "Kriton'un eli: gözleri kapar (yüz kadrajın dışında)",
  [('E27@kapadı', "el iner")], FADE(.7), "", ""),
 ('E28', 'ATINA', 'orta', "Asklepios tapınağı önünde bir horoz (vazo motifi); tanrı figürü yok",
  [('E28@tartışılıyor', "horoz kanat çırpar")], CUT, "", ""),
 ('E29', 'HUCRE', 'geniş', "Hücre kararır; öğrenciler kapıda",
  [('E29@adili', "son ışık söner")], FADE(.7), "", ""),
 # ───── F · Platon (F02@hastaydı'dan sonra beyaz zemin) ─────
 ('F01', 'PLATON', 'orta', "Kapı D planı: Platon rulo dizlerinde yazar (kırmızı figür)",
  [('F01@anlattırır', "kalem satır sonuna")], CUT, "", ""),
 ('F02', 'PLATON', 'yakın', "Rulo ve el; 'hastaydı' sözcüğünde plan içinde beyaz zemine geçiş (sır kazınır)",
  [('F02@mahkemede', "rulo üstünde iki satır parlar"), ('F02@hastaydı', "GEÇİŞ: kırmızı figür → beyaz zeminli lekythos")], CUT, "", ""),
 ('F03', 'PLATON', 'ayrıntı', "Rulodaki 'ΟΙΜΑΙ' (sanırım) sözcüğü; kalem havada durur",
  [('F03@susar', "kalem iner")], CUT, "", ""),
 ('F04', 'AKADEMI', 'geniş', "Platon Atina'dan yolla çıkar (beyaz zemin; araclar/hareket)",
  [('F04@ayrıldı', "kent arkada kalır")], FADE(.5), "", ""),
 ('F05', 'AKADEMI', 'orta', "Boş bir kürsü (Pnyx); Platon önünden geçer, durmaz",
  [('F05@söndüğünü', "kürsünün gölgesi uzar")], CUT, "", ""),
 ('F06', 'AKADEMI', 'geniş', "Akademi korusu: zeytin ağaçları, öğrenciler; sepetlerde rulolar",
  [('F06@Akademi', "öğrenciler oturur"), ('F06@yazdı', "rulolar çoğalır")], CUT, "", ""),
 ('F07', 'AKADEMI', 'orta', "Rulodan Sokrates figürü yazı satırlarından yeniden çizilir (kural: yazı Platon'un elinden)",
  [('F07@Sokrates', "figür tamamlanır"), ('F07@devam', "figür konuşur gibi el açar")], CUT, "", ""),
 ('F08', 'AKADEMI', 'geniş', "İki tanık yan yana: solda tiyatroda sepetteki gülünç Sokrates, sağda rulodaki bilge Sokrates",
  [('F08@Aristophanes', "sol yarı aydınlanır"), ('F08@bilge', "sağ yarı aydınlanır")], CUT, "", ""),
 ('F09', 'AKADEMI', 'ayrıntı', "Bir mektup rulosu; bir satır parlar (künye: İkinci Mektup 314c, sahteliği tartışmalı)",
  [('F09@mektup', "rulo açılır"), ('F09@yoktur', "satır yazılır gibi belirir"), ('F09@gençleşmiş', "satır sepya renge döner")], CUT, "künye: Platon'a atfedilen İkinci Mektup, 314c", ""),
 ('F10', 'AKADEMI', 'orta', "Ilissos kıyısı: Sokrates konuşur (Phaidros); yanında genç",
  [('F10@güvenmez', "eli yazıyı değil ağzını gösterir")], CUT, "", ""),
 ('F11', 'AKADEMI', 'yakın', "Bir duvar resmindeki figür: soru sorulur, resim susar",
  [('F11@savunamaz', "resim solar")], FADE(.5), "", ""),
 ('F12', 'DAVID', 'geniş', "David'in tablosunun tamamı",
  [('F12@orada', "kamera tablonun soluna kayar")], CUT, "künye: J.-L. David, Sokrates'in Ölümü, 1787 (Met)", "Çıplak gövde klasik eser; kısa"),
 ('F13', 'DAVID', 'ayrıntı', "Ayak ucundaki yaşlı adam; kırmızı ok",
  [('F13@değildi', "ok söner")], CUT, "", ""),
 ('F14', 'DAVID', 'yakın', "Merdivende geri dönüp bakan kadın",
  [('F14@sabah', "çevresi aydınlanır")], FADE(.5), "", "Kalkık el selam okunmasın: kırpma"),
 ('F15', 'AKADEMI', 'geniş', "Beyaz zemin: Akademi'den çıkan öğrenciler, ellerinde rulolar, farklı yönlere dağılır (hesap soranlar çoğaldı)",
  [('F15@çoğaldı', "figürler çoğalır")], CUT, "", "Sıra ya da yürüyen dizi namaz safı değil; dağınık"),
 ('F16', 'PLATON', 'yakın', "Platon yazar (beyaz zemin); rulodaki Sokrates figürü kalemin altında",
  [('F16@öğrencinin', "kalem durur")], CUT, "", ""),
 ('F17', 'SON', 'orta', "Beyaz zemin: yaşlı, değnekli bir filozof (Epiktetos) küçük bir kitapçığı kapatır; arkada boş kâse",
  [('F17@Kriton', "kâse belirir"), ('F17@veremezler', "kitapçık kapanır")], CUT, "", ""),
 ('F18', 'SON', 'geniş', "Bitiş ekranı: beyaz zemin, sağ üstte boş alanlar; sol altta küçük kâse ve rulo",
  [('F18@ekranda', "alanlar açılır")], CUT, "", ""),
 ('F19', 'SON', 'ayrıntı', "Boş rulo; kalem havada (izleyiciye soru)",
  [('F19@taşıyacak', "kalem ruloya yaklaşır, değmez")], CUT, "", ""),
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
                    'yazi': yazi, 'hassasiyet': has, 'bolum': at[0], 'sahip': ('SAHİP-3' if at[0] == 'E' and int(re.match(r'E(\d+)', at).group(1)) >= 13 else SAHIP[at[0]]), 'levha': False}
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
L = ['# Sokrates: plan listesi (tools/planlar_kaynak.py üretir)', '', '## Setler'] + [f'- **{k}**: {v}' for k, v in SETLER.items()]
L += ['', '| Plan | Zaman | Sahip | Set | Ölçek | Ne | Eylemler | Hassasiyet |', '|---|---|---|---|---|---|---|---|']
for pid, t, es in rows:
    p = planlar[pid]
    L.append(f"| {pid} | {mmss(t)} | {p['sahip']} | {p['set']} | {p['olcek']} | {p['ne'].replace('|','/')} | " + '; '.join(f"{e['at']}: {e['ne']}" for e in p['eylem']).replace('|','/') + f" | {p['hassasiyet']} |")
L += ['', '## 5 sn\'yi aşan eylemsiz aralıklar (sahip sözcüğe bağlı ara eylem ekler)', ''] + [f'- {pid}: en uzun boşluk {g} sn (plan {d} sn)' for pid, g, d in uzun]
open(os.path.join(ROOT, 'planlar.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
if hata: raise SystemExit(f'{hata} sıra hatası')
