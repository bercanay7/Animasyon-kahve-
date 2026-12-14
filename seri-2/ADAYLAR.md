# İkinci seri: adaylar ve ölçü (3 Aralık 2026, seri-2 planlama sohbeti)

Brif: `seri-2/BRIEF.md`. Bu belge kısa listedir; **seçim değildir**. Seçim 11–18 Aralık verisinden sonra, en geç 19 Aralık'ta merkeze sunulur (takvim son hâli, merkez 3 Aralık: Dune 9 Aralık, seri 13–25 Aralık) (aşağıda "Veri günlerinde ne değişir").

Ölçü: `araclar/talep/talep.py` (ilk 10 medyanı / son 12 ayın videoları: sayı, medyan), `iki_dil.py`. Bütün sorgular niyetli yazıldı ("… kimdir", "… hikayesi", "… deneyi"). Tek kanal uyarısı çıkanlar ayrıca işaretli. Ölçüm 3 Aralık 2026. Küçük örnek: sayı işaret koyar, karar vermez. Kontrol satırları: "sisifos" 71 B / 27 B, "sokrates hikayesi" 142 B / 106 B (merkezin ölçümü).

## Özet tablo

| # | Seri | Açılış | En güçlü kapı (ilk 10 / son 12 ay) | Süzgeç (3 soru) | Çizim | Kaynak | Hassasiyet | İlk seriyle bağ | Sonuç |
|---|---|---|---|---|---|---|---|---|---|
| A | **Odysseia: eve dönüşün bedeli** (mit serisinin yeniden kurulmuşu) | Kiklop | "odysseus kimdir" **135 B / 96 B (15 yeni video)**; "odysseus ve kiklop" 69 B / 69 B | 3/3 her bölümde | vazo motoru hazır; her bölüm tek mekân | Homeros Yunanca, kamu malı; Platon | düşük (talip katliamı ve asılan hizmetçiler ayrı not) | **en güçlü:** Sokrates *Savunma* 41c'de Odysseus'u ve Sisifos'u anar; Platon *Devlet* X'de Odysseus'un ruhu sıradan bir hayat seçer | **öneri** |
| A′ | Mit serisi, karma (Pandora, Psyche, Oidipus, Odysseus) | Pandora | Odysseus güçlü; **Pandora 2,2 B / 3,2 B, Psyche 1,3 B / 0,7 B zayıf** | 2–3/3 | vazo motoru | kamu malı | düşük | Prometheus–Pandora (Hesiodos) | A'ya dönüştü |
| B | **Karar anları** (Zweig, *Yıldızın Parladığı Anlar*) | Dostoyevski, 22 Aralık 1849 | "dostoyevski hayatı" 113 B / 66 B; "waterloo savaşı" 82 B / 437 B; "stefan zweig" 45 B / 48 B | 3/3 (Dostoyevski, Grouchy, Tolstoy) | çok dönem: gravür motoru (`milton/lib`) + fresk; Antarktika yeni | Zweig 1942'de öldü: Türkiye'de kamu malı; Almancadan bizim çevirimiz | orta (Tolstoy'da dinî ayrılık, Cicero'da kesik el) | bekleyen kullanıcı önerisi (Zweig, Dostoyevski); "Kitapların Sorduğu Sorular" | **ikinci** |
| C | **Modern Prometheuslar** (bilim insanının bedeli) | Einstein'ın 1939 mektubu | "einstein hayatı" 96 B / **791 B**; "oppenheimer kimdir" 161 B / yeni yok; "alfred nobel hayatı" 13 B / 90 B | 2–3/3 | gazete baskısı motoru (`cernobil/lib/baski.js`) | Einstein 1955'te öldü: 2026'dan beri kamu malı; Nobel'in vasiyeti; Oppenheimer'ın yazıları telifli (2037) | orta-yüksek (Hiroşima, nükleer siyaset, Tesla komplo kitlesi) | Prometheus → Frankenstein (6 Aralık) → Oppenheimer köprüsü; Popper (eğilim 12) | üçüncü |
| D | İtaat ve seyirci (psikoloji deneyleri) | Milgram | "milgram deneyi" 28,5 B / **2 B**; Asch 9 B / 0,2 B; Küçük Albert 17 B / 0,1 B; Harlow 19 B / 0,2 B | 2/3 | ekran motoru (`stanford/lib/ekran.js`) | makaleler telifli; olgular serbest | orta (çocuk ve hayvan deneyleri) | Stanford (26 Aralık) aynı rafta | **doygun**: seri değil; Stanford'un ölçümünden sonra tekil aday |
| E | Yazdığı için yargılananlar | Ovidius | hepsi zayıf: Ovidius 1,4 B, Wilde 0,7 B, Zola–Dreyfus 3,6 B, *Bovary* davası 5,7 B, Soljenitsin 1 B | 3/3 | çok dönem | çoğu kamu malı | Nazım Hikmet ve Sabahattin Ali'de 5816 ve güncel siyaset riski | eğilim 4 (kendi kalemi) | **elendi** (talep yok); fikir B'nin Dostoyevski bölümünde yaşar |

## A. Odysseia: eve dönüşün bedeli

**Neden mit serisi bu biçimde:** Brifteki dört bölümün ikisi (Pandora, Psyche) niyetli sorguyla zayıf. Odysseus ise kanalın ölçtüğü en güçlü kapılardan biri ve yükseliyor: son 12 ayda 15 yeni video, medyan 96 B. Aramadaki öneriler ("penelope odysseus 2026", "The Odyssey – Sirens", "polyphemus epic the musical") 2026'daki film ve müzikal ilgisini gösteriyor. "Odysseus kimdir" diye arayan kişi hikâyeyi istiyor, yani arama niyeti anlatımımıza uyuyor. Dağınık beş mit yerine tek destanda beş durak, seriye ilk seridekinden de sıkı bir ip veriyor: aynı adam, aynı yol, her durakta bir bedel.

**Serinin sorusu (öneri):** **"Hayatta kalmak sana neye mal olur?"**
Odysseus kahraman değil, hayatta kalan biri: yalan söyler, saklar, kaçar, döner. Bu, kullanıcının Aristoteles'te sevdiği gri alanın ta kendisi (eğilim 2: kaçış, pragmatizm ve hayatta kalma içgüdüsü). Yedek soru: "Eve dönmek için neyi bırakırsın?"

| # | Bölüm | Bedel anı (kaynakta) | Asıl kahraman / göz | Okuyucu | Tanıdık kapı (ilk 10 / son 12 ay) | Ana kaynak (kamu malı) |
|---|---|---|---|---|---|---|
| 1 | **Kiklop** | Kurtulmuşken gemiden adını haykırır; Polyphemos babası Poseidon'a beddua eder: "eve dönerse geç, kötü, adamlarını yitirmiş dönsün" (*Od.* 9.502–535) | Odysseus'un kararı, bedelini tayfa öder (eğilim 3) | Adorno ve Horkheimer: "Kimse" adıyla kendini silerek kurtulmak (telifli, fikir ve kısa alıntı) | "odysseus ve kiklop" 69 B / 69 B; "odysseus kimdir" 135 B / 96 B | Homeros, *Odysseia* IX |
| 2 | **Ölüler ülkesi: Akhilleus** | Teiresias kehaneti tekrarlar ve uyarır: Helios'un sığırlarına dokunursanız yoldaşların ölür (11.100–137). Şan için kısa hayatı seçmiş adam (*İlyada* 9.410–416) ölüler ülkesinde: "ölülere kral olmaktansa yoksul birinin yanında ırgat olmayı yeğlerim" (*Od.* 11.488–491) | **Akhilleus** | **Milton'ın Şeytanı'nın tam tersi** ("cehennemde kral" / "toprakta ırgat"); Sokrates kalışını Akhilleus'la savunur (*Savunma* 28c–d) | "akhilleus" ilk 10 2 M (Madeline Miller romanıyla karışık; yeni video yok) | *Od.* XI; *İlyada* IX; Platon |
| 3 | **Sirenler** | Kendini direğe bağlatır; tayfanın kulağında balmumu: o duyar ama yapamaz, onlar yapar ama duymaz (*Od.* 12.37–54, 158–200) | dinleme hakkı yalnız liderde: güç ilişkisinin iki ucu (eğilim 3) | Adorno ve Horkheimer (kulağı tıkalı kürekçiler ile bağlı efendi); Elster, ön-taahhüt (psikoloji, eğilim 9) | "sirenler odysseus" 36 B / 97 B (film müziğiyle karışık) | *Od.* XII; Siren Vazosu (British Museum, MÖ ~480) |
| 4 | **Helios'un sığırları** | Odysseus Skylla'yı tayfadan saklar, altı adam ölür (12.223–259); aç tayfa yemin bozar, Eurylokhos: "açlıktan ölmek en acısı; dalgada bir anda ölmeyi yeğlerim" (12.340–351); hepsi ölür | **Eurylokhos** (kaybeden) | Homeros'un kendi açılışı tayfayı suçlar: "kendi körlükleriyle öldüler" (1.6–9). Biz saklanan Skylla'yı yanına koyarız: arşivle bozmak | zayıf ("helios sığırları" ölçülemedi, kirli); kapı Odysseus'un adı | *Od.* I, XII |
| 5 | **İthaka** | Yirmi yıl sonra eve döner; tanıyan ilk canlı köpek Argos ölür (17.290–327); Penelope onu yatak sırrıyla sınar (23.173–230); Teiresias'ın kehaneti: yine gidecek (11.119–137) | **Penelope**: kurnazlıkta onun dengi; gündüz dokuyup gece söken (2.93–110) | Platon, *Devlet* X 620c–d (Er miti): Odysseus'un ruhu hırstan arınmış, sıradan bir adamın hayatını seçer. Kavafis, "İthaka" (1911; Kavafis 1933'te öldü, kamu malı) | "penelope ve odysseus" 46 B / 25 B | *Od.* II, XVII, XXIII; Platon |

**Sıra destanın kendi sırası (5 Aralık, tek film ölçüsüyle düzeltildi):** IX Kiklop → XI ölüler ülkesi → XII Sirenler → XII Helios → XIII–XXIII İthaka. İlk sıra Akhilleus'u Helios'tan sonraya koyuyordu; destanda ölüler ülkesi Sirenlerden önce ve Teiresias'ın uyarısı Helios bölümünün merakını kuruyor.

**Süzgeç:** beş bölümün hepsi üç soruya "evet". Asıl kahraman dördünde Odysseus değil (tayfa, Eurylokhos, Akhilleus, Penelope).

**Labirent yapı:** seri Sokrates'in *Savunma*'sında başlar ve biter. Sokrates ölümden sonra Odysseus'u ve Sisifos'u sorgulamak istediğini söyler (41c). İlk seri bu cümleyle yeni seriye bağlanır. Son bölümde Odysseus'un ruhu sıradan bir hayat seçer (Er miti): kahramanlığın sonu, ilk serinin "bedel ödeyen kahraman değil, karar veren insan" okumasının aynası.

**Kanalın evreni:** Sisifos (*Savunma* 41c'de Odysseus'la aynı cümlede; mitte Odysseus'un babası olduğu da anlatılır), Milton (bölüm 4), Prometheus ve Azra Erhat (Erhat ile A. Kadir'in *Odysseia* çevirisi Türk okurun kapısı; telifli, en çok birkaç dize künyeyle), Narkissos (vazo).

**Çizim:** vazo motoru (`filozoflar/sokrates/lib`, açık zeminde kırmızı figür) birebir. Destanın en ünlü sahneleri antik vazolarda gerçekten var: Siren Vazosu, Eleusis amforasında Polyphemos'un kör edilmesi. Her bölüm tek mekân: mağara, güverte ve direk, ada kıyısı, ölüler ülkesinin çukuru, saray salonu. Zayıf yan deniz ve dalga. Prometheus'ta kartal ve kaya, Sisifos'ta yokuş çözüldüyse dalga da vazo dilinde çözülür: friz deseni dalgası.

**Banana güncellemesi (kullanıcının kararı, 15 Aralık; `kanal/BANANA.md`):** arka plan levhaları ve doku artık Banana'dan, figürler motorda. Bu adaylar tablosu yapay zekâ görsel üretimini hiç hesaba katmıyordu; "çizime uygunluk" ölçüsü yalnız motor maliyetiydi. Yeni durumda mekân maliyeti düşüyor. A'nın zayıf yanı deniz ve dalgaydı, motorda çözüldü; mağara ve kıyı levhayla zenginleşir. **B'nin** aleyhindeki "beş ayrı dönem, beş ayrı görsel dünya" maliyeti de azalıyor, çünkü mekân levhası her dönem için bir kez üretilir. Bu B'yi biraz güçlendirir, ama sıralamayı değiştirmez: B'de figürler (beş dönemin giysisi ve aracı) hâlâ motorda. Kalan sınır kota (pencere başına ~8–10 görsel) ve denetim (tarih, simge, telif).

**Hassasiyet:**
- Tanrılar mitin içinde, Prometheus'taki gibi edebî bağlamda. Dinî karşılaştırma yok.
- Kiklop'un yamyamlığı ve gözün oyulması: siluet ve gölge; dram ölçüsü yumuşatma istemez, yakın plan istemez.
- **İthaka'da talip katliamı ve on iki hizmetçinin asılması (22.465–473):** merkezin kararı (3 Aralık): dram ölçüsüyle verilir, yumuşatılmaz, gerçekçi yakın plan yok. Darağacı simgesi riski: ip ve direk tam boy karede taranır; siluet ve gölge.
- Telif (merkez, durdurucu): 2026 filmi ve *EPIC: The Musical*: karakter tasarımı, kostüm, görsel dünya taklidi ve müzik yok. Kapakta ya da başlıkta gönderme yalnız adla.
- Penelope ve Kalypso bölümlerinde romantizm riski (eğilim 2): aşk değil seçim anlatılır. Kalypso'nun ölümsüzlük teklifi (5.203–224) bölüm 5'in içine tek sahne olarak girer.

**Risk:** filmin dalgası Ocak'ta sönebilir. Yine de "odysseus kimdir" filmden önce de güçlü bir kapıydı: ilk 10'un en çok izleneni 599 B, eski videolar. Bir de seri boyunca aynı adın beş kez başlıkta durması "tekrar" okunabilir. Bu yüzden başlıklar Odysseus'u değil durağı öne koyar (Kiklop, Sirenler, Akhilleus, Penelope).

## B. Karar anları (Zweig'in *Yıldızın Parladığı Anlar*'ı)

Bekleyen kullanıcı önerisi: "tek bir karar anı ve onu yaşayanın iç dünyası, kendi sözlerinden (Zweig, Dostoyevski)." Zweig 1942'de öldü; Türkiye'de kamu malı. Her bölümün okuyucusu Zweig, ama kurye Zweig'in dramatize ettiği anı kişinin kendi mektubu ya da günlüğüyle sınar (eğilim 4 ve 7).

| # | Bölüm | Bedel anı | Kendi kalemi | Kapı |
|---|---|---|---|---|
| 1 | Dostoyevski | 22 Aralık 1849, Semenovski meydanı: kurşuna dizilmeyi beklerken son anda gelen af. Suçu yasak bir mektubu (Belinski'nin Gogol'e mektubu) yüksek sesle okumak | aynı gün kardeşine yazdığı mektup | "dostoyevski hayatı" 113 B / 66 B; "dostoyevski idam" 1 B (aranmıyor) |
| 2 | Grouchy, Waterloo | 18 Haziran 1815: mareşal topları duyar, emre uyar ve gitmez | Grouchy'nin sonradan yazdığı savunmalar | "waterloo savaşı" 82 B / 437 B |
| 3 | Tolstoy'un kaçışı | 82 yaşında, 1910'da yazdığı gibi yaşamak için evden kaçar, bir istasyonda ölür (söz–eylem, eğilim 10) | günlükleri | "tolstoy hayatı" 64 B / yeni 1 |
| 4 | Cicero | MÖ 43: *Philippica*'ları yazan el ve baş Forum'a çivilenir | konuşmaları, mektupları | "cicero kimdir" 9 B / 1 B |
| 5 | Scott | 1912: kutba ikinci gelir, dönüşte ölür | son günlüğü | zayıf ("scott güney kutbu" 0,2 B) |

Lehine: kullanıcının eğilimlerine en çok dokunan aday (karar veren özne, kendi kalemi, söz–eylem). Aleyhine: beş ayrı dönem, beş ayrı görsel dünya (motor yazmak en pahalı aşama). "Yıldızın parladığı anlar" bir arama ifadesi değil (öneriler başka şeye kayıyor). Zweig her bölümde okuyucu olunca okuma tek sese döner. Hassasiyet: Tolstoy'un kiliseden aforozu (dinî), Cicero'nun kesik eli (dram ölçüsü: üslupla verilir), Dostoyevski'de idam direkleri (haç simgesi riski).

## C. Modern Prometheuslar (bulduğu şeyin bedeli)

Bekleyen öneri: Prometheus köprüleri (*Frankenstein* 6 Aralık'ta çıkıyor; *Oppenheimer*). Sorusu: "Bulduğun şey kimin olur?"
Bölüm adayları:
- **Einstein:** barışçı adam 1939'da bomba mektubunu imzalar (söz–eylem). Mektup kamu malı.
- **Oppenheimer:** 1954 güvenlik duruşması, güvenlik izni elinden alınır.
- **Nobel:** dinamit ve vasiyet (1895). Kendi kalemi var ama "nobel vasiyeti" aranmıyor.
- **Lavoisier:** giyotin; "Cumhuriyetin bilginlere ihtiyacı yok" sözü uydurma, arşivle bozmak için malzeme.
- **Tesla:** kapısı güçlü (316 B / 217 B), ama kitlesi komploya meyilli; arama niyeti bizim anlatımımız değil.

Lehine: talep güçlü ("einstein hayatı" yeniler 791 B). **Okuyucu: Popper** (eğilim 12, kullanıcı doğruladı, 3 Aralık): yanlışlanabilirlik fikri kendi anlatımına göre 1919'da Einstein'ın riskli öngörüsünden doğdu. Popper 1994'te öldü, telifli: fikir ve kısa alıntı. A seçilirse C'nin ilk sırada kalan adayı. Motor hazır (gazete baskısı).
Aleyhine:
- Oppenheimer'ın Türkçe aramasında yeni video yok ve rafı film doldurmuş.
- Nükleer siyaset ve Hiroşima ağır.
- Turing seçilirse kendine zarar ve kimlik konusu ayrı titizlik ister.
- Seri bugünün siyasetine en yakın aday.

## Tek film ölçüsü (merkezin BRIEF eki, 5 Aralık)
Seri bölüm bölüm üretilip üç günde bir yayınlanır; konu baştan tek bir 40–50 dakikalık film olarak da ayakta durmalı. Film sürümü seri biter bitmez yayınlanır (derleme düzeni). Ölçünün verisi 4 Ocak'ta (Filozoflar derlemesinin 7. günü: DR1 TV payı, DR2 gösterim başına izlenme); seçimden sonra gelir.

| Aday | Tek kahraman / tek yay | Bölüm sonu bir sonrakine merak bağlıyor mu | Filmde tekrar edecek açılış ve kimlik | Sonuç |
|---|---|---|---|---|
| **A Odysseia** | **evet:** tek adam, tek yolculuk (Truva'dan İthaka'ya). Bölümlerin "asıl kahramanı" değişse de (tayfa, Akhilleus, Eurylokhos, Penelope) yay Odysseus'un | **evet, kaynağın kendisi bağlıyor:** Polyphemos'un bedduası (9.532–535) bütün filmin omurgası; her bölüm onun bir parçasını gerçekleştirir. Teiresias'ın uyarısı (11.104–115) Helios'u önceden kurar | az: her bölümde "Truva'dan dönen İthaka kralı" türü 1–2 kimlik cümlesi; filmde kesilir | **güçlü:** tek film ölçüsü A'yı güçlendiriyor |
| A′ karma mit | hayır: beş ayrı mit | hayır (antoloji) | her bölüm baştan kurulur | zayıf |
| B Karar anları | hayır: beş ayrı kişi; Zweig yalnız çerçeve | zayıf: dönemler arası bağ yok | her bölümde yeni dünya, yeni ad, yeni yıl | zayıf. **Ölçülmüş yön B′ "Dostoyevski"** tek film olur (aşağıda) |
| C Modern Prometheuslar | hayır: antoloji | zayıf | her bölüm yeni bilim insanı | zayıf. Ölçülmemiş yön C′ "Oppenheimer" (tek yay: Los Alamos, Trinity, Hiroşima, 1954 duruşması) tek film olabilir; telif ve siyaset yükü ağır, 2023 filminin gölgesi büyük |
| D psikoloji deneyleri | hayır | hayır | her deney yeni düzen | zayıf |

Okuma: ölçü, karma mit serisinden Odysseia'ya geçişi ikinci kez gerekçelendiriyor. Öteki adaylar ancak tek kişiye daraltılırsa (B′, C′) film olur; o zaman da seri olarak birbirine bağlı bölümler değil, bir hayatın kronolojisi olurlar.

### Ölçülmüş yön B′: Dostoyevski (5 Aralık; merkezin isteği, kullanıcının bekleyen önerisi)
Tek hayat, beş perde. Her perdede kendi kalemi var.

| Perde | Bedel anı | Kendi kalemi | Kapı (ilk 10 / son 12 ay) |
|---|---|---|---|
| 1 | 22 Aralık 1849: yasak bir mektubu okuduğu için idam meydanı, son anda gelen af | aynı akşam kardeşine yazdığı mektup | "dostoyevski kimdir" 113 B / 23 B; "dostoyevski hayatı" 113 B / 66 B |
| 2 | Omsk'ta dört yıl kürek | *Ölü Bir Evden Anılar* | "dostoyevski sibirya" 57 B / 29 B (karışık) |
| 3 | kumar borcu; *Kumarbaz*'ı 26 günde bir stenografa yazdırır. **Asıl kahraman Anna Snitkina:** stenograf, sonra eşi, borçları o çözer | Anna'nın anıları (Anna 1918'de öldü: kamu malı) | "dostoyevski kumar" 22 B / 0,9 B |
| 4 | *Suç ve Ceza*: borç içinde yazılan suç romanı | roman | "suç ve ceza özet" 48 B / 0,2 B (özet niyeti, doygun) |
| 5 | 1880 Puşkin konuşması, 1881 ölüm; *Karamazov* | konuşma, roman | "karamazov kardeşler" 54 B / 41 B |

- **Lehine:**
  - Talep Odysseus'a yakın.
  - Tek film ölçüsünü geçer.
  - Kullanıcının eğilimleri: kendi kalemi, karar veren özne, psikoloji. Freud'un "Dostoyevski ve baba katli" (1928) okuyucu olabilir; Freud 1939'da öldü, kamu malı.
  - Gravür motoru (`milton/lib`) 19. yüzyıla uygun.
- **Aleyhine:**
  - **İç veri:** kanalda kitap videoları dar kalıyor (Milton 5,8 B, Kafka 2,4 B, Dorian 0,04 dk/gösterim), mit havuz açtı.
  - **Hassasiyet:** Dostoyevski'nin 1876–77 *Yazarın Günlüğü*'ndeki Türk karşıtı yazıları Türk kitlede bilinen bir kapı ("Dostoyevski Türklerden nefret ediyordu" 895 B). Hikâye anlatılırsa bu yok sayılamaz; olgu olarak verilmesi gerekir. Ortodoks inancı eserin merkezinde: dinî karşılaştırma riski.
  - *Suç ve Ceza* ve *Kumarbaz* aramaları özet niyetli ve doygun.
- **Sonuç:** A'dan sonra ikinci. Kullanıcının bekleyen önerisi (Zweig/Dostoyevski) en iyi bu biçimde karşılanır: üçüncü seri adayı ya da tekil bir film.
Film iskeleti: `seri-2/FILM_ISKELETI.md`.

## Veri günlerinde ne değişir (seçim 19 Aralık)
- **11 Aralık, Dune Mesihi 48. saat** (seri dışı, kitap/film): tür sınaması, aşağıdaki tabloda.
- **15 Aralık, Sokrates 48. saat:** filozof serisinin ilk bölümü medyanı geçtiyse "antik dünya + vazo + bedel" biçimi tuttu demektir: A güçlenir (aynı motor, aynı kitle). Geçmediyse sorun biçimde mi konuda mı, ona bakılır; C ve B ayrı dünyalar olarak öne çıkar.
- **13 Aralık, şerit hükmü (Ş1–Ş2):** seri içi bitiş ekranı ve öneri bağı çalışıyorsa tek destanın sıkı ipi (A) en çok bundan yararlanır.
- **18 Aralık, Epiktetos 48. saat** (Seneca'nınki 21 Aralık, seçimden sonra): ritim kararı (aşağıda) ve küçük kapılı bölümün (Epiktetos 13 B) seride ne aldığı. A'nın zayıf kapılı bölümü (Helios'un sığırları) bu ölçüyle tartılır.

## Kanalın kendi verisi (iç veri; 19 Aralık'ta doldurulur, seçimde ağır basar)
Brif güncellemesi (3 Aralık): dış talep ile Studio verisi çelişirse ikisi de yazılır, iç veri ağır basar.

**Bugün eldeki iç veri** (`analiz/2026-11-17-kanal-ortalamasi.md`, ömür boyu gösterim):
- **Mit + vazo:** Sisifos 230 B (TO %2,6, kanalın tek geniş dalgası), Prometheus 53 B (gösterim başına 0,40 dk, kanalın en iyisi), Orfeus 24 B, İkaros 9,6 B (TO %0,8, zayıf kanca). Narkissos 48 saatte 2,4 B, TO %2,8.
- **Tarih:** Abdülhamid 27 B.
- **Kitap:** Milton 5,8 B, Kafka 2,4 B. Dorian 48 saatte 3,9 B ama TO %1,5 ve gösterim başına 0,04 dk.

Okuma: bu kanalda gösterim havuzu açan tek tür antik mit (Sisifos, Prometheus); kitap videoları dar kalıyor. **İç veri A'yı (mit, vazo) destekliyor, B'yi (kitap okuyucusu Zweig) zayıflatıyor.** Dış talep de aynı yönde, çelişki yok. Ama Sisifos'un dalgası tek olaydı. Son dört mit ve kitap videosu aynı 2–4 B havuzunda kaldı: konu türünden çok havuzun kendisi sorun olabilir.

**19 Aralık'ta tabloya girecekler:**
| Veri | Gün | A'yı güçlendirir | A'yı zayıflatır |
|---|---|---|---|
| Dune Mesihi 48. saat (seri dışı, 9 Aralık yayın) | 11 Ara | kitap/film türü Dune'da da 2–4 B'de kalırsa "havuzu açan tür mit" okuması güçlenir | Dune havuz açarsa tür değil tanıdık ad belirleyici: C (Einstein, Oppenheimer) yeniden tartılır |
| Sokrates 48. saat (gösterim, TO, 0:30, TV payı) | 15 Ara | gösterim ≥ 4 B ya da TO ≥ %2 (antik dünya + vazo yeniden havuz açıyor) | 2–3 B ve TO ≤ %1,8 (tür değil havuz sorunu: seçim dış talebe ve okumaya kalır) |
| Şerit hükmü Ş1–Ş2 | 13 Ara | önerilenlerde kendi videomuz, bitiş ekranı ≥ %0,5 (sıkı ipli tek destan bundan en çok yararlanır) | şerit işlemiyor: seri ipinin gösterime katkısı yok, karar bölüm bölüm kapıya kalır |
| Epiktetos 48. saat | 18 Ara | küçük kapılı bölüm (13 B) seride Sokrates'in ≥ %80'i | küçük kapı seride de küçük kalıyor: Helios bölümünün kapısı yeniden düşünülür |
| Seneca 48. saat | 21 Ara | (seçimden sonra; ritmi sınar) | |
| Abone kazancı ve trafik kaynakları | her ölçümde | göz atma payı yükseliyor | yalnız aboneler izliyor (Medici, Milton örüntüsü) |

## Ritim: üç günde bir (merkezin kararı, kullanıcının önerisi, 3 Aralık)
İlk bölüm **7 Ocak 2027 perşembe 18:00** (takvim, `kanal/MERKEZ_DEVIR.md` 5 Aralık: derleme 28 Aralık, Stanford 31 Aralık, Lale 4 Ocak). Bölümler: **7, 10, 13, 16, 19 Ocak.**

**Düzenin temeli: bir bölüm önde.** Bölüm N yayına girdiğinde bölüm N+1 teslim edilmiş olur. İlk serideki K4 sıkışmasının ilacı ritim değil bu tampon.

**Kapı takvimi** (seçim en geç 19 Aralık; üç kapı, `YONETIM_FARKLARI.md`):
| | K0 seri | K1 paketleme | K2 senaryo + Fable + seslendirme | K3 teslim | Yayın |
|---|---|---|---|---|---|
| Seri motoru + beş okuma | 19–23 Ara (deniz ilkelleri 13 Aralık'tan) | | | | |
| 1 Kiklop | | 24 Ara | 27 Ara | 2 Oca | 7 Oca |
| 2 Ölüler ülkesi | | 26 Ara | 30 Ara | 4 Oca | 10 Oca |
| 3 Sirenler | | 29 Ara | 2 Oca | 7 Oca | 13 Oca |
| 4 Helios | | 1 Oca | 5 Oca | 10 Oca | 16 Oca |
| 5 İthaka | | 4 Oca | 8 Oca | 13 Oca | 19 Oca |

Her bölüm sohbetinde K1'den teslime ~8–9 gün var; ilk serinin bölümleri dört kapıyı 1–4 günde geçti. Üç günlük kayma K0 ile Kiklop K1'inin çakışmasını çözdü: seçim 19 Aralık, seri motoru ve beş okuma 19–23 Aralık, Kiklop K1 24 Aralık. Kalan sıkışma K0 haftası: Aristoteles (yayın 25 Aralık) ve derleme (28 Aralık) aynı haftada. (Aristoteles ve derleme teslim edildi; 5 Aralık panosu.) **Önlem (merkez onayladı, 3 Aralık):** deniz ilkelleri (dalga, kürekli gemi, direk) 13 Aralık'tan sonra, seçimi beklemeden `seri-2/motor/` altında başlar. Kredisiz iş; A seçilmezse dalga ve gemi kanalın başka işlerinde kullanılır.

**Kayma:** bir bölüm kayarsa sonraki her şey üç gün öteye geçer, kapı takvimi de aynı aralıkla kayar.

**Kredi** (~150 B/ay):
- **Seri toplamı ~75 B:** bölüm başına ~15 B; Sokrates 21 B'nin üst sınırıyla 5 × 21 = 105 B.
- **Seslendirme günleri:** 27 Aralık – 8 Ocak; Aralık'ta 2 bölüm (~30 B), Ocak'ta 3 bölüm (~45 B).
- **Aralık'ın yükü:** Aralık'ta filozof serisi ~75 B harcadı (Sokrates 21 + Epiktetos 15 + Seneca 15 + Marcus 14 + Aristoteles 10). Kota takvim ayıyla yenileniyorsa Aralık'ta ~75 B kalıyor ve Odysseia'nın Aralık payı sığıyor.
- **Ocak:** seri dışında üç günde bir sürerse ayda ~10 video, ~150 B. Odysseia'nın Ocak payı (~45 B) ile seri sonrası 22, 25, 28, 31 Ocak videoları (~60 B) toplam ~105 B; sığıyor. Tampon videolar (Stanford, Lale, Çernobil) seslendirilmiş, ek kredi istemiyor.
- **Sıkışma noktası:** kotanın yenilenme günü bilinmiyor (`account_get_usage` izin istiyor). Yenilenme ayın ortasındaysa 27 Aralık – 8 Ocak seslendirmeleri tek döneme düşer: Aralık'ın 75 B'si + Odysseia 75 B = 150 B, sınırda ve 21 B'lik bir bölüm aşırır. **Önlem:**
  - Kalan krediyi ve yenilenme gününü merkez kullanıcıya soruyor (3 Aralık); cevap buraya işlenir.
  - Gerekirse çekim ölçümle seçilir (Marcus `secim.json`): hızı ölçü içinde olan bölümde ikinci çekim alınmaz. Bu bölüm başına ~%40 tasarruf eder; tekrar değil, çekim sayısının azalması.

**Yeniden konuşma eşiği** (dört gün varsayılan değil): Epiktetos'un 48 saatlik gösterimi (18 Aralık) Sokrates'inkinin %80'inin altındaysa ya da Sokrates'in günlük gösterimi Epiktetos çıkınca düşüyorsa, ritim kullanıcıyla yeniden konuşulur. Üç günlük aralıkta bölümler birbirinin denemesini yiyor olabilir.
