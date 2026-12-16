### 1) [kapak_F1.jpg](file:///tmp/claude-0/agy/kapak5/kapak_F1.jpg) Yeni Puanı ve Düzeltmelerin Etkisi

**Puan: 8 / 10** (Sağlam bir 8; metin kancası ileri gitti ama görsel kütledeki yeni karışıklıklar puanın 8.5–9'a çıkmasını engelledi.)

* **İşe yarayanlar:** [akis4.jpg](file:///tmp/claude-0/agy/kapak5/akis4.jpg) şeridindeki beş alternatif arasında 168×94'te açık ara en güçlü tıklama kancası **`BİR GÜNDE / 30.000+`**. Başlıktaki *"Bedelini Hipodrom Ödedi"* vaadini tekrar etmeden bedelin korkunç boyutunu tek saniyede vuruyor. Çelik mızrak uçlarını büyütüp parlatmak da silahları küçük boyutta görünür kılmış; kalabalığın üst konturu tarak dişi tekdüzeliğinden kurtulmuş.
* **Bozulanlar / Geri çekenler:** Asker sayısı üçe çıkıp kalkanlar birbirine binince 168×94'te üç ayrı asker değil, **üç kafalı, altı bacaklı tek bir siyah leke (blob)** oluşmuş. Sağdaki mızrağın ters yöne (havaya) bakması saldırı vektörünü X şeklinde kırmış; kapı kanatları duvarla aynı koyulukta olduğu için küçük ekranda eriyip kaybolmuş; kalabalığa eklenen düz kollar ise sopa/silah gibi okunmaya başlamış.

---

### 2) F1'i 9+ Seviyesine Sıçratacak Üç Somut Değişiklik (Etki Sırasına Göre)

#### 1. Kapıyı Büyüt, İçini Tek Parça Akkor Ters Işık Yap ve Asker Siluetlerini Ayır
* **Ne değişir:** Sağdaki kemerli kapıyı %35–40 büyüt (kemer tepe noktası ekran yüksekliğinin %75–78'ine çıksın, üstteki ölü tuğla duvar daralsın; kapı `x = %52–%98` aralığına otursun). Askerlerin arkasındaki dikey çizgili sarı panelleri sil; kapı boşluğunu merkezde parlak sarı-beyazdan (`#FFF3C4`) kenarlarda ateş turuncusuna (`#D9531E`) giden tek parça bir ışık patlaması yap. Ahşap kapı kanatlarını tuğla kahvesinden çıkarıp iç ışığı kesen koyu siyaha (`#120B08`, iç kenarında 2 px turuncu ışık konturu) çek. Üç askerin gövde ve bacaklarını birbirinden kopar: aralarında **en az 15–20 px parlak kapı ışığı** görünsün (veya önde 1 büyük, arkada kapı ışığında kademeli 2 daha küçük siluet kullan).
* **168×94'te ne fark eder:** Küçük sarı bir delik önündeki tanımsız siyah kütle kaybolur; yerine dev bir parlak kapı ağzında **tek tek seçilen asker siluetleri** ve güçlü bir sağ-sol ışık kontrastı oluşur.
* **Riski:** Kapı sola fazla taşarsa (`x < %50`) parlak ışık yazının alanına girip `30.000` rakamıyla odak kavgasına tutuşur.

#### 2. Tüm Mızrakları Aynı Açıyla Paralelleştir ve Kalabalığı Yükseltip Asker Bacaklarını Ört
* **Ne değişir:** Sağdaki askerin sol üste (havaya) bakan mızrağını, miğfer tepesindeki dikey çubuğu ve sağ kapı yanındaki boş sapı sil. 3–4 mızrağın tamamını **sağ üstten sol alta aynı `~32°` açıyla paralel**, doğrudan kalabalığa saplanan tek bir diyagonal ok demeti yap; uçların soğuk mavi parlamasını sıcak çelik beyazına (`#FFF6E0`) çevir. En altta %12'lik ince bir şerit halinde kalan kalabalığı solda (`30.000`'in altındaki ölü siyah boşluğu dolduracak şekilde) ekran yüksekliğinin %28–30'una yükselen sıkışık bir baş-omuz duvarı yap; sağda ise kalabalığın ön plan silueti yükselerek askerlerin **bilek/kaval kemiği hizasını alttan örtsün** (böylece havada asılı duran yuvarlak çubuk-ayak uçları gizlensin). Kalabalıktaki düz çubuk kolların tamamını sil, kapı önündeki zemine koyu kan kızılı (`#6E1010`) bir gölge/ışık tonu kır.
* **168×94'te ne fark eder:** X çizen dağınık çizgiler yerine sağdan sola akan net bir ölüm vektörü okunur; askerler "boş zeminde duran çubuk adamlar" olmaktan çıkıp doğrudan köşeye sıkışmış insan yığınının içine dalar.
* **Riski:** Kalabalık solda fazla yükselirse `30.000` rakamının tabanına değip yazıyı boğar; zemindeki kızıllık aşırı doygun yapılırsa ucuz korku estetiğine kayar.

#### 3. `+` İşaretini Kaldır, Metin Bloğunu Sola Kilitle ve Rakamın Rengini Kapı Işığından Kopar
* **Ne değişir:** `30.000+` sonundaki küçük `+` sembolünü kaldır, açılan yatay payla `BİR GÜNDE` ve `30.000` ikilisini sol `%5–%46` sütununa hizalayıp dikeyde %5 aşağı (`y = %14–%62` bandına) indir. Şu an hem `30.000` hem kapı içi aynı kehribar sarısı (`~#F0A020`) olduğu için renk tekrarı var: kapı içi kızıl-turuncuya çekilirken `30.000` rakamını çok daha açık, keskin altın sarısına (`#FFE042`) çek ve altına sert siyah gölge ver.
* **168×94'te ne fark eder:** Yazıyı kapı kemerine yapıştıran ve küçük boyutta sarı bir çapak gibi duran `+` kalkar; sol yarı (sayı) ile sağ yarı (infaz kapısı) arasında net bir karanlık nefes koridoru ve renk ayrımı oluşur.
* **Riski:** `+` kalktığında "30 binden fazla" tarihsel nüansı yuvarlanmış olur (ancak kapak okunurluğu için kazancı kaybından çok büyüktür).

---

### 3) Bu Konu İçin 10/10 Kapak Tarifi

**F1'in çekirdek fikrinden (kilitli kapıdaki katliam + sayısal şok) türeyen, ancak kamerayı uzaktaki yan-cephe tiyatro açısından alıp doğrudan kurbanın göz hizasına indiren bambaşka bir yakın-plan kadraj:** Kamera kalabalığın içinde, alçak açıdan (low-angle) sağ yukarıya bakar; kadrajın sağ yarısını tavana kadar dolduran dev taş Hipodrom kemerinin arkasından yanan Ayasofya'nın kızıl-turuncu alev ve duman ışığı patlar; kapı ağzını bacakları görünmeyen (göğüs plan), kalkan ve miğfer kenarları kızıl ışıkla parlayan üç sıra zırhlı Roma askeri tamamen mühürlemiştir ve dört-beş çelik mızrak perspektifle büyüyerek doğrudan kameraya (sol alta) uzanır; sol alt köşede sırtı duvara sıkışmış, kızıl ışıkla aydınlanan dehşet içindeki bir-iki ön plan yüzü ve omuz yığını mızrak uçlarıyla burun burunadır; sol üstteki koyu duman boşluğunda ise keskin beyaz-altın **`BİR GÜNDE / 30.000`** asılıdır.

---

### 4) Dürüst Tavan ve 8'den 9'a Çıkmanın Tıklanmaya (CTR) Etkisi

* **Bu üslupta dürüst tavan: 9 / 10.** Kodla çizilen, yüz ifadesiz 2B koyu siluet üslubuyla 10/10'a çıkılamaz; çünkü son 1 puan insan beyninin 0.2 saniyede kilitlendiği **göz teması/yüz dehşeti**, **kameraya doğru büyüyen 3B perspektif kısaltması (foreshortening)** ve **malzeme dokusundan** gelir (2B siluette kameraya uzanan mızrak çizilemez, yalnızca yandan gösterilebilir). Buna karşılık bu üslubun büyük avantajı 168×94'te sıfır gürültülü poster netliği ve anında tanınan kanal kimliğidir; doğru kompozisyonla 9/10'a rahatlıkla vurur.
* **Tıklanma etkisi mi, azalan getiri mi?** Büyük ölçüde **azalan getiri** bölgesindesiniz. Tıklama kararının ~%80'ini konu + başlık + kapaktaki ana kanca (`BİR GÜNDE 30.000` + kapı/asker kontrastı) verir; F2/F3'ten F1'e geçmek (5–6'dan 8'e çıkmak) CTR'ı katlar, ama F1'i 8'den 9'a cilalamak CTR'a en fazla **+%0.4 ile +%1.0 puan** ekler. Kodda mızrak açısını, kapı ışığını ve sopa-kolları düzeltmek 1 saatinizi alacaksa kesinlikle yapın (kanalın görsel kalite algısını korur ve küçük CTR farkı algoritma eşiğinde iş yapar); ama günler harcayacaksanız o vakti videonun ilk 30 saniyesine yatırmak izlenmeyi kapaktan çok daha fazla artırır.

---

### 5) F2 ve F3 İçin Tek Satırlık Değerlendirme

* **[kapak_F2.jpg](file:///tmp/claude-0/agy/kapak5/kapak_F2.jpg) — 5.5/10:** Kanalın çizim üslubuyla çatışan ve 168×94'te düşük kontrastlı, donuk bir leke olarak kalan gerçek mozaik fotoğrafını kaldırıp arkadan alevle aydınlanan yüksek kontrastlı mor-altın taçlı keskin bir siluet portreye geçin.
* **[kapak_F3.jpg](file:///tmp/claude-0/agy/kapak5/kapak_F3.jpg) — 6.5/10:** Koyu lacivert zeminde tamamen kaybolan siyah Justinianus figürünü fener/deniz ışığıyla arkadan aydınlatıp büyütün ki 168×94'te sadece mor bir sırt değil, kaçan imparator ile ateşe dönen Theodora arasındaki çatışma okunsun.

---

### 6) [kapak_F1.jpg](file:///tmp/claude-0/agy/kapak5/kapak_F1.jpg) İçindeki Yanlış Okumalar

* **Çapraz mızraklar (Var):** Sağdaki mızrağın sol üste (havaya) bakıp ortadaki mızrakla **X** çizmesi, 168×94'te tek yönlü bir hücum yerine *"kapıyı kapatan çapraz bariyer"* veya *"kendi aralarında silah tokuşturan askerler"* gibi okunuyor; orta askerin miğferinden çıkan dikey çizgi kafasına saplanmış çubuk, sağ kapı dibindeki uçsuz çizgi ise boşta kalmış sopa gibi duruyor.
* **Kalkmış kollar (Var):** Kalabalıktan yukarı uzanan dirseksiz, elsiz, yuvarlak uçlu kalın siyah çubuklar çaresiz insan kolu değil, **kalabalığın salladığı sopa/cop/kılıç** gibi okunuyor ve sahneyi tek taraflı katliamdan karşılıklı sopalı kavgaya çeviriyor.
* **Kapı (Var):** Ahşap kanatlar tuğla duvarla aynı koyulukta olduğu için [akis4.jpg](file:///tmp/claude-0/agy/kapak5/akis4.jpg) boyutunda duvara karışıp yok oluyor (açılmış kapı değil, basık bir fırın/tünel deliği gibi duruyor); askerlerin bacakları arasındaki keskin dikey çizgili sarı dikdörtgenler ise dış mekan ışığı yerine arkada düz sarı bir paravan/koridor duvarı varmış hissi veriyor.
* **Ek yanlış okuma — Yapışık gövdeler ve mavi uçlar:** Üç askerin kalkanları tek bir siyah kütlede birleştiği için 168×94'te **altı kalın çubuk bacaklı tek bir gövde** gibi algılanıyor; mızrak uçlarındaki soğuk buz mavisi parlama da tarihsel çelikten çok lazer/oyun efekti çağrışımı yapıyor.
