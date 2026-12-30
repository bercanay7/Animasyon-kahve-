# Ankara filmi: üretim planı

> Spoiler içerir; sohbete taşınmaz.

**Dal:** `video/ankara`. **Aşama (28 Aralık, gece):** ses tamam (7.280 ElevenLabs kredisi harcandı, tavan 8.000; artan pay yalnız bu filmin küçük düzeltmesi içindir). Bütün sahneler `film/s_*.py`, müzik ve efekt `ses/film_ses.py`, altyazı `altyazi.py`, kapaklar `film/kapak.py`, yayın metni `yayin.md`. Kaba film izleniyor; sırada iki dış göz, düzeltme turu, 1080p60 çizim, teslim denetimi.

## Yeniden başlangıç (28 Aralık akşamı; geçerli olan bu bölümdür)
Kullanıcı ilk denemenin karelerini görünce yönü beğenmedi: "şu an olduğu konumu sevmedim", "Sen bence böyle yapmazdın." Görsel dünya sıfırdan kurulur.
- **Kalan:** `KAYNAK_DOSYASI.md` (olgular), senaryo v2'nin sözü ve oyunu (söylenmeyen kelime), nefes yerleri, tek nefes fikri. Metin güçlü; yine de yapan isterse değiştirir.
- **Giden:** Siyah Kalem yolu mürekkep, boş aharlı kâğıt, iri başlı kısa figürler, RESİM satırlarının mürekkebe bağlı olanları. Kod `ilk_deneme/` klasöründe yalnız bakmak için duruyor; üstüne kurulmaz, film bitince silinir.
- Neden olmadığı resimle: `kanal/ornek/ankara_ilk_deneme.jpg` ile `kanal/ornek/alti_film_kareler.jpg` yan yana; açıklaması `kanal/FILM_YONTEMI.md` 3b.

**Önceki merkezin fikri (ben olsam buradan başlardım; kural değil, tek karede sınanır, daha iyisi varsa bırakılır): otağ bezi.**
- "Bu hikâyede bu neyden yapılmış?" sorusunun cevabı örtü. Kroniklerin yaptığının Türkçe adı **örtmece**: söylenmesi ağır olanın üstünü başka sözle örtmek (TDK'de edebikelam). Filmin oyunu bu; malzemesi de örtü olur. Çini "sır"rı Simurg'da nasıl çalıştıysa öyle.
- Hikâye zaten bezin içinde geçiyor: Bayezid'in perdeli tahtırevanı, Yakub'un girdiği çadır, Musa'nın gece yolundaki perdesi, Karamanoğlu'nun açtığı örtü, sandukaların örtüsü. Bir günde yıkılan devlet yıkılan otağdır, on bir yılda yeniden kurulur.
- **Görünüş:** kare uçtan uca bir otağ duvarı. Kesilip dikilmiş renkli kumaşlar (aplike), kordonla dikilmiş dış çizgiler, kemerli bölmeler, kızıl, lacivert, altın, zeytin; gündüz güneş bezin arkasından geçer, gece içeride kandil yanar, dışarıda ateşler. Boş kâğıt yok, her saatin kendi ışığı var. Yüzler büyük boyda insan gibi, ağırbaşlı; karikatür değil.
- **Fizik:** rüzgâr dalgası, kıvrım, gerilen ip, arkadan ışık, bezin ardında kalan gölge. Kordon sökülüp başka bir şeyin dış çizgisine akar; kumaş parçası katlanıp yeni parça olur; dalga geçer, arkasındaki resim değişmiştir; etek kalkar, içeride başka bir yer vardır.
- **Fil:** bezin arkasından önce ağır bir kabartı geçer, direkler titrer, sonra hortum eteği kaldırır. Kullanıcının istediği an tam burada: "Adam fil getirmiş a…" ve boru.
- **Tek kesme (K02):** film boyunca hiçbir örtünün arkası gösterilmez; yalnız orada açılır.
- **Dikkat:** (1) Küçük Deniz Kızı kesilmiş kâğıttı; fark kıvrımdan, arkadan gelen ışıktan, kadife ve sırmadan gelmeli, yoksa ona benzer. (2) Thor dokumaydı; burada ilmek değil dikiş var. (3) Çadır direği, ip ve gergi haç ya da darağacı gibi okunabilir. (4) Bugüne kalan Osmanlı otağları daha geç dönemden (17. yüzyıl ve sonrası); 1402 çadırının böyle göründüğü iddia edilmez. Clavijo'nun 1404'te Timur'un çadırlarını anlattığı bölüm kaynağında okunmadı, okunmadan kullanılmaz.
- **Bakılacak yerler:** Cleveland Museum of Art "Tent Wall Panel" (hak durumu eserin sayfasında doğrulanır); Heidelberg'deki Żygulski kitabı (kırmızı keçe üstüne ipek ve keten aplike, Ingolstadt); Viyana'daki devlet çadırı (ipek ve altın yaldızlı deri). Yalnız ışığına ve zanaatına bakılır, eser kopyalanmaz.

**Sıra:** 1) iki üç malzemeyi birer küçük kareyle yokla; 2) kazananla fil anının ve sakin bir gecenin tam boy, bitmiş gibi iki karesi; ikisi de `alti_film_kareler.jpg` yanında ezilmiyorsa geç; 3) bir geçişin sekiz karelik şeridi (`alti_film_gecisler.jpg` gibi); 4) bu ilk kareleri kullanıcıya göster (onay beklemeden sürdürerek); 5) RESİM satırlarını yeni malzemeye göre yaz; 6) pilot; 7) pilotla birlikte kredi sorusu.

**Seçilen malzeme (28 Aralık gecesi): otağ bezi.** Örtmecenin malzemesi örtü. Tek fizik: ışık kabarıklığa çarpar ya da bezin arkasından geçer. Kod `film/`: `bez.py` (motor), `kisi.py`, `at.py`, `fil.py`, `yer.py`, `esya.py`, `oyuncu.py` (sabit yüz ve renkler), `mekan.py`, `dunya.py` (ışık halleri, geçişler). Üslup kareleri `uslup_fil.py`, `uslup_gece.py`; altı filmin yanında duruyor, kullanıcıya gösterildi.

## Truva dersi (28 Aralık; kullanıcı: "En sevdiğim iş de bu arada truva. O da aklında bir yerde kalsın")
Truva'yı en sevilen yapan görünüşü değil: video gerçekten dört kez dondu, izleyici kandı, film bunu yüzüne söyledi ve geri sarıp gösterdi. Ankara'da karşılığı:
- **Güzel geçiş örtünün kendisidir.** Üç kardeşin gidişi (H02, I05, J05) her seferinde filmin en güzel geçişiyle kapanır: izleyici geçişe hayran kalırken biri örtülür. Bezin altında kabartısı bir an kalır, sonra düzleşir; üstünde küçük bir yama dikili kalır. Kullanıcının en sevdiği şey (geçişler) filmin hilesi olur.
- **Fil borusu anahtar.** E04'te boru bir kelimeyi örter, izleyici onu gülerek hemen tamamlar. K'da söylenir: onu bir anda tamamladın; üç kez daha bir kelime örttüm, onları sormadın. Kullanıcının tek ricası böylece filmin kilidi olur.
- **Geri sarma ve açma (K05-K07):** film o üç geçişe geri döner ve bu kez örtüyü kaldırır. K02 tek kesmedir, çünkü orada örtü yoktur.
- **Adil ipucu:** her örtmecede ekranda gerçekten bir yama dikilir; dördü de baştan sona görünür. Altyazıda örtülen söz yamayla gösterilir (yalnız fil anında; ötekilerde altyazı temiz kalır, ipucu resimdedir).
- **Bulunan karşılık (28 Aralık gecesi): her örtülen kardeş, manzaranın en güzel parçası olur.** İsa'nın kaftanı deniz, Süleyman'ınki sofradaki kızıl çiçek, Musa'nınki doğan güneş, Yakub'unki filmin açılışındaki turuncu gök, Mustafa'nınki surların dibindeki erguvan. J07'deki "güzel bitti" karesi gerçekten onlardan yapılmıştır. Yakub ile erguvan söylenmez. Senaryo v3 buna göre yazıldı; söz neredeyse aynı (yalnız K07-K08 yeni).
- **Pilotta sınanan:** malzeme, geçişler, yüzler, fil anı. **Pilotta olmayan:** üç örtü ve K; kullanıcıya oyunu bozmamak için söylenmez.

## Bu denemenin kararları ve nedenleri (28 Aralık gecesi)
- **Fil borusu gerçek kayıt** (CC0, USC Cinema arşivi): Truva'da imza ses sentezle olmamıştı; filmin anahtarı bu ses. Künye `VARLIKLAR.md`, üretim `ses/kayit.py`. Ham ses depoda yok.
- **Müzik:** özgün ezgi, Hüseyni, Türk aksağı (5/8): kopuz, zurna, def, davul, hepsi sentez. 1402'nin müziği diye sunulmaz.
- **Açılış yüzden başlar:** ilk taslakta atlı altı saniye uzakta kıpırdamadan duruyordu (ilk denemenin hatası). Kardeşler de sırayla yakından geçilir.
- **Simge taraması (pilot):** davulun iç içe halkaları (hedef tahtası) teke indi; sayfanın kızıl-ak-yeşil kenarı bayrak gibi duruyordu, hardal oldu; ön mızrakların renkli flamaları bayram süsü gibiydi, koyulaştı; Timur'un kalkık kolu bükük ve yumruklu, selam okunmuyor.
- **Pilotun kör gözü (28 Aralık akşamı; yalnız kare ve altyazı gördü):** hikâyeyi doğru anlattı, "izlerdim" dedi. Bulduğu ve düzeltilen: kızıl zeminde sarı güneşli sancak bugünkü bir ülkenin bayrağına benziyordu (üç benek oldu); fil örtüsü yuvarlak başlı sütun gibiydi (sırttaki sepetin köşeleri, iki okçunun külahı belli oldu, hortum örtünün altından çıkıyor); nedim kırmızı külah ve ak kürkle Noel Baba'ydı (hardal külah, koyu kürk); padişahın iki yanındaki şemseler kulak gibiydi (o iki panoda şemse yok); ferman havadaydı (kendi eli tutuyor, sonra bırakıyor); taşan su yüzde gözyaşı gibiydi (iki yana sıçrıyor); "esir düştü" sözünde esaret görünmüyordu (mızraklar çevresinde parmaklık gibi dikiliyor); Schiltberger'in iki tutamı zülüf gibiydi (omza inen saç); son dört saniye donuktu (uzaktan bir boru daha gelir, yamanın altındaki söz kıpırdar).
- **Tam filmde (önceki merkezin notu, karede doğrulandı):** pilotta örtü dalgası altı kez aynı perde gibi çekiliyor. Filmde dalga en çok iki üç yerde kalır; ötekileri ortak nesne taşır: davulun derisi hayal yolculuğunun güneşi olur, ferman yola döner, fil örtüsü Hindistan göğü olur, hortumun kıvrımı yazmanın harfi olur. Dalga seyrekleşince üç örtünün geçişi de özel kalır. 40-60 sn arasındaki otağ sahnesi tek kadraj: bir ters açı (nedimin omzundan Bayezid) ve davula yakın plan girer.
- **Ders:** bir satırı silerken aynı satırdaki `b.restore()` yakınlaşmayı bozmuş, yarım boy taslakta fark edilmemişti. Son çizimin tabakasına da bakılır, yalnız taslağınkine değil.
- **Çizim hızı:** tam boy kare 1,2-2 sn (tek çekirdek); on dakika 60 kare ≈ 4 saat.

## Kullanıcının istedikleri
- "Kesinlikle tarih videosu", Osmanlı'nın kuruluşu gibi bir konu; "gerekirse 1 saatlik bile içerik yaparız". Konuyu bize bıraktı. Medici'de (19 dk) uzunluktan yorulduğunu söyledi: "Uzunluğu yordu kötü olduğundan değil."
- **Tek ricası:** Bayezid filleri görünce kısa bir canlandırma: "Adam fil getirmiş a…" Karar onun (28 Aralık, "Böyle kalsın, fil borusu bastırsın"): son sözün üstüne filin borusu biner. Hemen ardından anlatıcı ciddi sesle bunu hiçbir kroniğin yazmadığını, ama otuz iki fili yazan biri olduğunu söyler. Açıklamaya canlandırma notu girer. Altyazıda da son söz açık yazılmaz (bizim önerimiz; yoksa boru boşa çalar).
- Kullanıcıya söylenen: konu Ankara Savaşı, dört kardeşin on bir yılı ve Osmanlı'nın ikinci kuruluşu; önce kısa pilot, sonra ayrı kredi sorusu; pilotta fil sahnesi de olacak. Bunların dışında oyun, düğüm ve son söylenmedi.

## Kararlar (28 Aralık; ilk deneme. Oyun ve olgu maddeleri geçerli, görünüş maddeleri geçersiz)
- **Oyun, dünya ve müzik:** `senaryo.md`'nin başında. Kısaca: söylenmeyen kelime; Siyah Kalem yolu mürekkep; renk yalnız kardeşlerde.
- **Tek nefes:** film kesilmez, her resim öncekinden doğar; tek kesme K02'de. Kullanıcı (28 Aralık): "Bütün kararlarında özgürsün dilediğin gibi yaratıcı olabilirsin hiçbir kuralımız yok sadece benim beğendiğim işlerde geçişler her şey birbirine falan dönüşüyordu takıldığın yerde eski merkeze sorabilirsin." Bu söz kredi onayı değildir; kredi pilotla ayrıca sorulur.
- **Ağaç baskı ↔ minyatür fikri bırakıldı:** kodla çizilen iki ayrı dünya birbirine dönüşemiyor; tek mürekkep her şeye dönüşebiliyor. Cem Sultan'a da benzemiyor.
- **Süre:** yaklaşık on dakika. Uzunluk hedefi yok; eklenen her satır "çıksa ne eksilir" diye soruldu. Medici'de 19 dakika yormuştu.
- **Başlık adayı:** "Ankara Savaşı: Bir Günde Yıkılan Osmanlı Nasıl Geri Geldi?" Kapak yazısı adayı: "OSMANLI BİTTİ" (fil ve karşısında tek adam). Talep: "ankara savaşı" ilk on ortancası 512 bin, son 12 ayın dört videosunda 201 bin.
- **Kör okur (v1):** üç örtük sözü birleştirmedi, K07 işledi. Süleyman'ın öldüğünü anladı ama lafın dolandırıldığını fark etmedi. Takıldığı yerler (Mustafa, Musa'nın Mehmed'in yanına gelişi, "dört kardeş" sayısı, rehin çocuklar) v2'de düzeldi.
- **Olgu denetimi (v1):** tek engel O01-O02'nin sırasıydı ("önce sakladılar sonra yazdılar" kaynağa uymuyor: Enverî ve Halilnâme kanundan önce düz yazıyor); düzeldi. Şahruh'un sözü ağırlaştırıldı, tırnaksız ve dolaylı.
- **Açıklamaya girecek notlar:** fil sözü canlandırma; kronik sözleri sadeleştirildi (Neşrî, Anonim, Âşıkpaşazâde); aynı olayları düz yazan kronikler de var; türbedeki sandukaların kime ait olduğu kesin değil.

## Sıradaki adımlar (ilk deneme; yukarıdaki "Sıra" geçerli)
1. Üslup karesi ve motor (`film/kalem.py`, `film/cizim.py`), dönüşüm aracı.
2. Spoilersız pilot: A01–A05, C01–C03, D03, E03–E05. Seslendirme yok, gömülü altyazı, müzik sentez.
3. Kullanıcıya pilotla birlikte **yeni** kredi sorusu (karakter × iki çekim ve tavan). Önceki filmlerin artan payı bu filme geçmez.

## Hassasiyet
- Timur ve Bayezid ulusal gurur konusu; ikisi de küçültülmez, fil şakası da Bayezid'i küçültmez.
- Toplu öldürme ve yara yakın plan gösterilmez. Bayezid'in ölümünde hastalık ve intihar görüşleri birlikte söylenir, yöntem anlatılmaz.
- Savaştan önceki mektupların aslı tartışmalı: tırnak içinde söz alınmaz. "Otuz iki fil" yalnız Schiltberger'e bağlanır. "Kanunname" için "Fatih'e ait sayılan" denir.
- Din karşılaştırması yok; dua ve ibadet kalabalığı, haç gibi okunan direk ve tuğ, darağacı gibi okunan çadır iskeleti küçük boyda taranır.

## v6: sıfırdan kuruluş (28-29 Aralık)
- **Neden:** v5 on beş ad, dört zaman sıçraması, doruktan sonra dört bölüm; soluk ve portre satırları sonradan yamanmıştı. Kullanıcının annesi "yaşatmıyorsun", kullanıcı "üst üste geliyor" ve "Zweig" dedi, sonra sıfırdan kurma yetkisini verdi.
- **Ne:** tek kişi (Musa), yaşandığı sırayla, tek iplik: bırakıp gitmek. Belirleyici anlar: tepe · yol · mezar başı · akçe · külah · çamur. Örtmece kalır, güçlenir: izleyici artık örtülen kişiyi tanıyor.
- **Atılan güzel şeyler (hizmet etmiyor):** Tuna ve ip (B), davullu nedim, Hindistan ve develer, terazi (G03), Şahruh mektubu, Timur'un torunları, Mustafa bölümü, Schiltberger'in dönüşü. Kodları modüllerde durur, filme girmez.
- **İki soğuk okur (v6 ilk taslak):** ikisi de aynı yerleri güçlü buldu (eve götüren oğul, "Kolay oluyormuş", Yakub). İtirazları: son bölüm uzun · altı yıl kullanılmıyor · ordugâh ve terzi ânı hızlı · "boğdu" sözü finalin boşluğunu dolduruyor · cenazeyi kim getirdi belirsiz. Hepsi ikinci taslakta düzeldi.
- **Üçüncü soğuk okur (ikinci taslak):** hikâyeyi, korkuyu ve finali doğru anlattı; "öldürdüler" sözcüğü kendiliğinden geldi. Atılanlar: altmış esir (I08), Mehmed'in iki küçük oğlu (N05-N08; güzel ama yarım kalıyor ve üç ayrı son yapıyordu). Baştaki "Kaça patlar?" artık son satırlarda açıkça geri gelir.

## v6: son turlar (29 Aralık)
- **Geçişler:** 19 savrulmanın onu nesneden nesneye dönüşüme çevrildi (`gecisler.bicim`): güneş → yeni sahnenin güneşi, tahtırevanın çatısı → ülke, taht → tahtırevan, sarık → pilav kâsesi, sofra örtüsü → bulut, kurbağa → ağaç, ay → bulut, portrenin penceresi → türbenin kapısı, boş sofradaki adam → atın üstündeki aynı adam; bir de tahtırevanın perdesinden içeri dalış. Neden: kullanıcı "her şeyin birbirine dönüşmesini" seviyor, savrulma ise hiçbir şey söylemiyordu. Dokuz savrulma kaldı: kovalamaca, atlı ve aynı masa boyunca kayan sahneler, orada hareketin kendisi.
- **Parça kameradan kaymasın:** `gecis_izi.py` sahnenin kendi kamerasını ölçer, `gecis_izi.json`'a yazar. Sahnenin saati ya da kamerası değişirse yeniden çalıştırılır.
- **Son bakışta düzelenler:** Musa'nın küt bıyık ucu küçük ekranda puro gibi okunuyordu (kapak B dahil); masada uzanan kollar; ilk planların sert kenarlı sisi; kılıcın ağzındaki yansıma kayık gibi duruyordu.
- Teslim denetiminin provası (29 Aralık, kaba görüntü + son ses): ses −14,6 LUFS çıktı, hedef −13,8'e alındı (ölçülen −14,3; denge aynı). Altyazı basılmış 212 kareye bakıldı, temiz. İlk cümle elle ölçüldü: 7 kelime, 4,4 saniye; 3 saniyelik öneriden uzun, bilerek: film yürüyüş hızında açılıyor.
- Yakub'un otağı boyanırken turuncu sivri dillerle tırmanıyordu ve çadır yanıyor gibi okunuyordu; yumuşak leke oldu. Yeşil çadırdaki gölgenin tek sivri sorgucu kedi kulağına benziyordu, tel tel oldu.

## v7: aynı görüntü dünyası, yeni metin ve kurgu (29 Aralık)
- **Neden:** v6'yı ilk kez izleyen iki göz (Neon, Carbon) aynı yerde koptu, 5:50 ile 6:45 arası. Sebepleri: İsa'nın yenilgileri sırasız, Saruca ile Evrenos ihanetten önce hiç tanıtılmıyor, Karaman beyi "bu kimdi" dedirtiyor, Yakub en sonda yeni bir ad. Bunlar tek tek yamanacak şeyler değildi; kullanıcı da sıfırdan kurma yetkisini ve zamanı verdi.
- **Ne değişti:** olaylar yaşandığı sırayla. Terzi, ihanetten iki dakika önce kol diken adam olarak giriyor. Karaman beyinin sofrası, sonra yüzü tanıması için baştan gösteriliyor. Bir kişi uzun aradan sonra dönünce iki üç saniyelik bir hatırlama planı var (kenarları kreme erimiş). İki kardeş tek cümleyle seçtiriliyor: yeşil Mehmed, sarı Musa.
- **Güzel sahnelerdeki beyaz yama** artık bir sözün üstüne dikiliyor: harflerin ucu son dikişe kadar iki yandan görünüyor. Eskisinde yama ancak sonda anlam kazanıyordu.
- **Üç geçiş (son bakış):** boş sofradaki adam ile terziyi bekleyen adam aynı yerde duruyor, sofra onun çevresinde kısalıyor; dere kenarında çift görüntü veren eritme kalktı; sofraya girerken önceki sahnenin esiri görünmüyor.

## v7b (29 Aralık): ilk kez izleyen Neon'dan sonra
Neon öyküyü doğru anlattı, Musa'ya bağlandı, terzi ve perde sahnelerini en güçlü üçe koydu; anlaşılırlık 6,5, bağ 6, tempo 7, resim 8, ses 7,5. Alınanlar: kardeşlerin adı C05'te söylenir ve C08'de beşi adıyla durur; Yakub'un kolu L01'de görünür ("onu sona saklıyorum"), O08'de aynı kamera hareketi yüzüne varır; "Parada kimin adı varsa padişah odur"; "güneye, Karaman'a kaçtı"; "Konuğunun yüzünü unutmayacaktı"; "sormadın" yerine "kusur sende değil, örten benim". Kuşağın yılana benzeyen eğrisi iki elin arasında gergin, ortası tokalı kemer oldu. Alınmayanlar: Mustafa'yı çıkarmak (beş kardeşlik oda filmin yüreği), yamaların baştan açıklanması (oyunun kendisi), Yakub bölümünü kısaltmak (artık baştan hazırlandı). Yeni süre 15:07; seslendirme beş bölüm, 3.516 kredi.

## v7c (29 Aralık): ilk kez izleyen Carbon'dan sonra
Carbon öyküyü doğru anlattı; anlaşılırlık 7, bağ 8, tempo 7, resim 8, ses 7. Doğrulanıp düzeltilenler: "ikisini aklında tut, yeter" deyip ardından üç ad saymak çelişkiydi (şimdi "adları karışırsa renklerine bak"); paranın kimin adına basılacağı yanlış anlaşılıyordu (şimdi akçede önce Musa adı belirip düşüyor, yerine Mehmed işleniyor); Karaman'dan sonra birden deniz çıkması yolu koparıyordu (yeni sahne: aynı ülke haritasında sarı dikişle uzun yol, `n_harita.py`; gün batımındaki kayık sahnesi çıktı); yemin sahnesinde el çekilince dört parmak havada kalıyordu; yüzler telefonda kıpırtısızdı (kaş ve ağız kazancı arttı); boşluktaki dört vuruş sözün 4 dB üstündeydi. Yakub'un bölümü baştaki atın kısa hatırlamasıyla açılıyor. Pencere geçişlerinin keskin kenarı dikişli bez kenar oldu. Doğrulanmayan: "iki at ters yöne bakıyor" (ikisi de sağa bakıyor), "geçiş sesleri patlıyor" (0:14, 4:07, 8:16 ölçümde sözün altında).

## v7d (29 Aralık): ikinci Neon izlemesinden sonra
15:12'lik sürümde Neon üç yerde koptu: İsa'ya hiç bağlanmıyor, Karaman'dan denize geçiş neden belli değil, Yakub 14. dakikaya kadar unutuluyor. Üçü de yama ile değil sahneyle çözüldü:
- **İsa:** iki özet satır kalktı, yerine tek bir gece geldi (H07, `n_kapida.py`): kapıda güler, ister; ışıklar kaleye çekilir, kapının gözü kapanır, şehir yanar. Yangın bezin kendisini yakar (`gecisler.yanik`) ve delikten son kaçışı görünür.
- **Elçi:** Musa denizi artık bir davetle geçiyor (I14, `n_harita.kuzey/gecis_`, `n_elci.py`). Elçinin açtığı bezde kızın yanında sarı teyelli boş bir yer var: filmde ilk kez bir boş yer birini bekliyor.
- **Yakub ve oyun:** perdenin içi (F08, `n_iceride.py`). Bayezid tahta geçtiği günü anlatır, L01'in planı kumaşta dikili bir resim gibi yürür; turuncuya gelince ipi çeker, örtü resmi kapatır. Örtmece filmin ortasında bir babanın elinde başlar.
Bilerek bırakılanlar: fil şakasının sesi, kurbağa anı, sonun katmanlı oluşu, "babası gibi ettiler" (kronik sözü). Yeni süre 15:42; seslendirme üç bölüm, 1.587 kredi.

## v7e (29 Aralık): 5:50-8:10 arası yeniden
Neon üçüncü izlemede öyküyü ve sonu doğru anlattı (7 / 7 / 6,5 / 8,5 / 7,5), ama aynı yerde yine hızlandı: Karaman, Romanya ve savaş üst üste biniyor, neden önce Karaman'a gittiği belli değil, kız ortada kalıyor, İsa'nın neden Bursa'ya döndüğü bilinmiyor. Üç satır yeniden yazıldı (H07, I13, I14), 1.006 kredi:
- **Neden uzun yol:** "Kısa yol Süleyman'ın elindeydi" artık görülüyor da: haritaya kızıl kollu bir el iner, yolu kapatır, at döner (`n_harita.kizil_el`).
- **Boş yer dolar:** Musa kronikteki cevabı verir, eli bezdeki sarı teyelli yere uzanır; sonra kıyıda aynı boş yer onu bekler, tekne varınca dolar, arkasından sarı sancaklar kalkar (`n_harita.karsila`). Kız böylece yarım kalmıyor; evlendiğini söylemiyoruz, çünkü kaynağı yok.
- **İsa:** "Bursa bir zamanlar onundu": dönüşün nedeni tek cümle.
- Nefesler uzadı: "Ama ilk savaşta"dan önce üç saniyeye yakın sessiz resim var. Yeni süre 15:57.
Bilerek bırakılanlar v7d ile aynı.

## v7f (29 Aralık): tek ortak neden
Neon v7e'de öyküyü yine doğru anlattı (7 / 7,5 / 6,5 / 8,5 / 8) ama 7:34-8:25 yine koptu: Karaman neden kapı açıyor, Romanya beyi neden yardım ediyor, "asıl istediğim buydu" kız mı fırsat mı? Kaynakta tek cevap vardı: ona kapı açan herkes Süleyman'dan çekiniyordu. I13 ve I14 buna göre yazıldı, 1.042 kredi (J09 ile).
- **Aynı el üç kez:** kısa yolu kapatır, gölgesi Karaman kapısına düşer (`n_fener.golge_el`), kolu denizin öte yanına uzanır (`n_harita.uzanan`). Neden sözden önce resimde anlaşılıyor.
- **Arka kapı:** Süleyman'ın ardında, kızıl toprağın kuzey kenarında küçük bir kapı aralanır (`n_harita.arka_kapi`); sarı teyel boş yerden o kapıya gider.
- **J09 "Bu örtüyü ilk kaldıran ben değilim":** sahte bitişten Karaman beyinin mezar sahnesine köprü. "Peki" ile kapanan örtünün ucu yeniden kalkar ve açık kalır.
- **Müzik:** 5:30-8:30 tekdüzeydi; elçi gelince dokuz sekizlik bir oyun havası girer (`film_ses.rom`), Musa'nın cevabında susar, kapı aralanınca geri gelir, karı duyunca kesilir.
Yeni süre 16:13. Tuzak: `ykel(id, söz, True)` sözün *son geçtiği yer* değil, ilk geçtiği yerin *bitişi*dir.

## v7g (29 Aralık): dört kardeş, bir kapı
Neon v7f'e aynı notu verdi (7 / 7,5 / 6,5 / 8,5 / 8). Haklı olduğu yer: tahtın yanında dört, odada beş, sonra yine dört kardeş sayılıyordu; İsa da hiç tanınmadan harcanıyordu; J09'daki köprü cümlesi anlaşılmadı. 1.042 kredi.
- **Sayı dörtte kaldı:** Mustafa odadan çıktı, E06'da iki cümleyle anılıp bırakıldı. Mehmed ile Musa kitabın iki yanında, simetrik.
- **İsa'nın hareketi:** rüzgârın kapattığı kapıyı küçükler geçsin diye tutar (`s_cd.kanat`, `isa_kol`). Aynı el anıda döner (`n_ani.kapi`), sonra Bursa'nın kapısı ona açılmaz; oda geri geldiğinde (`n_oda5`) o silinince kapı kendi kendine kapanır. Söz söylemeden üç kez.
- **J09:** "Ama o günlerde soran biri çıkmıştı." "Soracağın bir şey var mı?" sorusuna bağlanıyor.
Süre 16:17. Bilerek bırakılan: sahte bitişten sonra Karaman beyine dönüş, açıklanmayan yamalar, düz anlatıcı sesi, filin yüksek borusu. Bundan sonra yalnız gerçek hata düzeltilir.

## v7h (29 Aralık): yarım kalan yan olay çıktı
Neon v7g'de öyküyü ve sonu yine doğru anlattı, dört kardeş artık karışmıyor (6,5 / 7,5 / 6 / 8,5 / 7). Üç okumadır aynı yer sarkıyordu, 7:38-8:30: evlenme önerisi geliyor, sonu gelmiyor. Kaynağı olmadığı için sonunu söyleyemeyiz, o yüzden önerinin kendisi çıktı. Elçinin bezi sahnesi (`n_elci.py`) güzeldi ama işe yaramıyordu; dosya git geçmişinde.
- **Tek plan:** iki harita planı kesintisiz birleşti (`n_harita.kuzey`): elçi, uzanan kızıl kol, beyin el edişi, arka kapı, sarı yelken, sancaklar.
- **Boş yer burada yok:** kıyıda bekleyen teyelli yer denendi, küçük boyda şişe gibi okundu; atıldı.
- **1:04'teki turuncu omuz** insan diye okunmuyordu: öteki eli atın burnunda (`s_l.yakub_`), sondaki aynı planda da öyle. L01 artık "Bayezid'in bir kardeşi" diyor.
- **Ses:** iki kısa parça yeniden okundu (315 karakter, ikişer çekim, 317 kredi), eski çekime `ses/yama.py` ile eklendi.
Süre 16:11. Bundan sonra yalnız gerçek hata düzeltilir.

## Son çizimden önceki tarama (29 Aralık)
- **Üç göz:** `sicrama.py` + `donuk_kare.py`, filmi görmemiş bir yardımcının 54 kontak sayfası taraması, Neon'un ilk beş dakikası. Bulunanlar karede doğrulanıp düzeltildi: elde durmayan kılıç, mektup, kova, makas; el sıkışma; perdedeki kopuk yumruk; müzedeki tek parmak; hale yapan iki güneş; darağacı gibi sehpa; haç gibi balçak; ters yöne koşan kaçanlar.
- **Yarım çizimi kurtarma:** çizim durduruldu, eski ve yeni kod aynı anlarda küçük boy çizilip karşılaştırıldı; yalnız değişen 41 dilim silindi, 47'si kaldı.
- **Ad okunuşu:** F09'daki "Timur" iki çekimde de "Temur" okunmuş, ilk kayıttaki "Timur" ile değişti; L01'deki "Bayezid'in" cümlesi öteki çekimden alındı. D02 denendi, eskisi daha iyi çıktı. Kredi harcanmadı. Son ses `miks15`.

## Kapanış kartı (29 Aralık, kullanıcının sorusu: "Videonun en sonuna abone ol çağrısı yapıyoruz di mi")
Filmde yoktu; Truva'dan beri hiçbir filmde sesli çağrı kalmamıştı. Filmin son sözüne dokunulmadı: "Bu sefer sen söyle"nin ardından gelen kararma cevabın yeri. Kart karanlıktan sonra başlar (970,78 sn; 17,5 sn; 30 Aralık'ta girişi yavaşlatıldı) ve filmin kendi dilinden konuşur: iğne, düğme, boş yer, mektup getiren kurye. Düğme YouTube'un abone öğesinin, kesik çizgili çerçeve sıradaki filmin yeridir. Bir cümle, iki çekim, 101 kredi; b çekimi ("Kuryesi'ne abone ol" arasız akıyor).
Ayrı çizilip eklenir, çünkü filmin süresi değişseydi biten bütün parçalar yeniden çizilecekti.
