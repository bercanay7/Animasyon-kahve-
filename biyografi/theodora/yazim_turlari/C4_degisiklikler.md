# Theodora: C4 eleştirisine göre değişiklikler (r4 → r5)

Girdi: `cekim_r4.md`, `turlar/C4_elestiri.md` (29 bulgu: 0 kritik, 12 önemli, 16 küçük, 1 kozmetik). Çıktı: `cekim_r5.md`. Senaryo (`senaryo_SON.md`, `senaryo.json`) değişmedi. Bağlayıcı: `gorsel_ref/KARAR.md`, tur 13, `HASSASIYET.md`, `ILK30_DERSLER.md`; kapak: `baslik_kapak.md`. Bütün sayımlar Python ile r5'in tablolarından yeniden yapıldı.

**Karar sayısı: kabul 27 · kısmen 2 · ret 0.**

Okunan dosyalarda talimat gibi görünen bir metin bulunmadı.

## Özet (denetim)

| Ölçü | r4 | r5 |
|---|---|---|
| Plan | 150 | 155 (P004 kalktı; P011, P013, P019, P083, P141, P144 ikiye bölündü) |
| Ortalama plan | 5,27 sn | 5,12 sn (KARAR 5,0-5,1; 0,02 sn üstünde, bulgu dışı bölme yapılmadı) |
| Film süresi | 13:11,0 (791,03 sn) | 13:14,1 (794,08 sn): yedi planlı sessizlik (+3,05 sn) modelde |
| En uzun plan | P150 10,66 | P150 10,66 (bitiş kartı dahil); sonra P047 8,71 |
| Sözcüğe bağlı eylem / 10 sn | 362 / 4,58 | 399 / 5,02 (KARAR 5-6) |
| Ekran yazısı ve sayfa geçişleri dahil | 388 / 4,91 | 429 / 5,40 |
| Eylemsiz en uzun (ekran yazısı sayılmadan) | P142 4,47 · P045 4,41 · P006 4,33 (özette yanlışlıkla "3,39") | 3,46 sn (P150, sessiz olay dahil); 4 sn'yi aşan plan 0 |
| İki eylem arası en kısa | 0,64 | 0,64 |
| Ardışık aynı ölçek | 0 | 0 |
| El / jest sözcüğü | 0 | 0 |
| Theodora baş yakını · bel üstü | 0 · 0 | 0 · 0 |
| Theodora nesne yakını | 5 (özet 4) | 6 (P011a, P042, P080, P082, P138, P140) |
| Yüzsüz erkek bel üstü | 7 | 2 (P103, P115; Ön sınama 25) |
| Renk adı (vurgu tonu için) | 0 | 0 |
| Hipodrom planı | 43 / 44 (çelişkili) | 47 (Sabit 9 ve Ön sınama 3 aynı liste) |
| Set · figür türü | 21 · 27 | 21 · 28 (+ kâtip) |
| İddia kaydı (plan · süre · görsel) | 43 · 223,64 · 136,27 | 45 · 227,57 · 120,41 |
| "Sabit" kamera | 19 (P004 dahil) | 0 |
| Render turuna bırakılan madde | — | 13 (`cekim_r5.md`, "Render turunda bakılacaklar") |

**3,39 sn iddiasının düzeltmesi (C4 #29):** r4'ün özeti damga ve alıntıyı olay sayıyordu. Görsel eylemle ölçülünce r4'te P142 4,47, P045 4,41, P006 4,33 sn idi. r5'te ölçünün tanımı Sabit 1'e ve özete yazıldı: damga, etiket ve ekran alıntısı aralığı bölmez; bu çapalar (P043 `Nisan`, P112 `Aralık`, P113 `bugün`, P131 `kitabında`, P132 `kitapta`, P135 `altı`, P141a `Sicilya'da`) sayılmaz. Üç plan düzeldi: P006'ya `beş` ve `otuz` (en uzun aralık 2,9), P045'e `iki` (2,8), P142'ye `söylüyor` (2,5; durak sonrası 1,7 sn bilinçli sessizlik).

## Bulgular

| No | Önem | Karar | Ne yapıldı | Planlar |
|---|---|---|---|---|
| 1 | önemli | kabul | P004 kaldırıldı; A05a ("İmparatorun karısı") P003'ün içinde sürer: `söz`den sonra kamera geri çekilir, `karısı`nda tahttaki Jüstinyen'in başı ona döner (P003 6,8 sn, geniş → orta → geniş; ayrıca `kaçış`ta pencerede yelken çözülür). P005 kesmede sağdan kayan sayfayla girer; sahnedeki figür P003'ün `söz` anındaki Theodora ile aynı kadraj yerinde, aynı 3/4 profilde ve boyda (orta, eşleşme kesmesi); sonra geniş biter (ardışık ölçek kuralı için). P006 sayfa sola kayıp çekilerek döner (P114 dili). 0:10 ölçüm noktasında artık tek plan (P003) var. | P003, P004, P005, P006 |
| 2 | küçük | kabul | P006 `otuz`da pencerede duman sütununun ardında küçük alev kabarır (sağ üst; damgadan 1,9 sn sonra, ayrı bölge). Yoğunluk için ayrıca `beş`te manto kenarı kabarır (alt orta). Eylemsiz en uzun 4,33 → 2,9 sn. | P006 |
| 3 | küçük | kısmen | Ön sınama 2'nin yedeği yeniden yazıldı: "pencerede alev küçülür, doygunluğu VURGU'nun altına iner ama alev olarak okunur". Kapak karesi C4'ün önerdiği 8,0 sn yerine `baslik_kapak.md`'deki kararla P003'ün ~3,8-4,2. sn'si (filmde ~8,8-9,2 sn, `söz`den hemen sonra, danışmanlar dönmüşken) olarak yazıldı: "SÖZ ONDA" yazısının vaadi `söz` 8,7 sn'de karşılanıyor; 8,0 sn'de danışmanlar henüz dönmemiş. | P003; Ön sınama 2; Kapak vaatleri |
| 4 | önemli | kabul | P019 bölündü. P019a (2,9 sn, orta): yalnız atkı ve güneş, ad anı tek odak. P019b (4,8 sn, geniş): `sahneyi`de belge zemini, geri çekilme, `tarihçi`de kodeks kenarı, `Prokopios`ta kalem. [K: Gizli] P019b'de `tarihçi`den. | P019 → P019a, P019b |
| 5 | önemli | kabul | P013 bölündü: P013a (orta; yalnız anne ve üvey baba; `evlenip`, `kurtarmaya`), P013b (yakın, nesne yakını: seki üstünde kese ve yen ağzı, kafes kancasında anahtar, göğüs askısı; yüz ve baş yok; `rüşvetle` kese gölgeye kayar, `gitmiş` anahtar askıya geçer). P011 bölündü: P011a (yakın, kum düzeyi: üç çift yen ağzı arasında çelenk; *Theodora yakını*), P011b (geniş; `yere`de tribün başları kızlara döner). B'de yakın plan artık var; ardışık aynı ölçek 0. | P011 → P011a, P011b; P013 → P013a, P013b |
| 6 | önemli | kabul | Savaşlar/Binalar köşe kodu kaldırıldı; tek görsel kod Gizli Tarih kenarı. P021: temiz sayfa geçişi yok, yalnız "ruhun hastalığı" (tribünde iki flama birbirine sallanır, üstlerine gölge kâğıdı kayar). P072: köşe yerine meşaleli kümenin sopaları Hypatios'a yatar. P079: köşe yerine Prokopios'un kendisi (adsız kâtip figürü) kapının dışında ışığa çıkar, `ihtimalle` geri çekilir, `odada` kapı onun önünde kapanır: sözün kaynağı odada değil. P105: üç fiş aynı düz kâğıt. P120: köşe yerine `İkisinde` iki temiz cilt kenarı. P145: temiz şerit yerine anlatım. İki kitabın karşılaştırıldığı yerlerde nesne ve etiket kaldı (P119-P120, P131-P132, P136-P137, P140, P143). Sabit 5 ve Ön sınama 12 yeniden yazıldı. Savaşlar'ın görsel işaretli süresi 45,27 → 32,90 sn. | P021, P022, P072, P079, P105, P120, P145; Sabit 5; Ön sınama 12 |
| 7 | önemli | kabul | G10 ve K03'ün ardına kayıtta 1,25 sn sessizlik zaman modeline girdi; P086 6,7 → 7,6 sn, P142 6,1 → 7,0 sn. `kefendir`in bitiminden kesmeye ≈ 1,05 sn: ters durak ekranda ≈ 1,0 sn kalır; derin vuruş sessizliğin ucunda, P087'nin kesmesinde (P142'de yumuşak). Ses sütunları ve Açık soru 4 güncellendi. Tiranın alıntısı P142'nin içinde biter (3,6 sn), P143'e taşmaz. | P086, P087, P142, P143; Sabit 11; Açık soru 4; Ön sınama 16 |
| 8 | önemli | kabul | Adım yalnız P003 ve P078'de (kafiye). P083 bölündü: P083a (geniş) Theodora sabit, `imparatoriçe`de diadem taşı ışık alır, `görmeyeyim`de vela kapanır; P083b (orta) `imparator`da Jüstinyen'in başı pencereye döner, `zor`da sandık ışık alır. P081 `insan`da mum alevi yatar (baş dönmesi `ölür`e kaydı). P086'da adım ve baş dönüşü yok: `gelince` vela açılır, ışık yakaya düşer; `söze` bir danışman geri çekilir; `kefendir` ters durak. | P081, P083 → P083a, P083b, P086; Sabit 3 |
| 9 | önemli | kabul | Beşi nesne yakınına çevrildi: P053 (parapet + chlamys kenarı + tablion + çentikler), P061 (hüküm kâğıdı + görev kuşağı), P096 (chlamys omzu + isli tunç kapı), P099 (kabza + miğfer tüyü, arkadan), P142 (kalkan + pelerin + dostun gölgesi). Kalan P103 ve P115 için yeni Ön sınama 25 (ölçüt + yedek: omuz altından kırpım). | P053, P061, P096, P099, P142, P103, P115; Sabit 1; Ön sınama 25 |
| 10 | önemli | kabul | P024 gündüze alındı: sahne binasının perde saçaklı arka girişi (kanatsız), afiş kesiği, kısa sahne mantosu; `sahne` afiş ışık alır, `kötü` iki saygın kadın baş çevirip yolu genişletir. Gece, fener, sokak kodu yok; Sabit 7'ye cinsel ima maddesi eklendi. | P024; Sabit 2, 7; Ön sınama 22 |
| 11 | önemli | kabul | P139: baş koyu siluet, yüz çizilmez, niş yok; altın zemin yalnız başa uzak alt yan şeritlerde ışık alır, başın çevresi koyu taş. Ön sınama 8'e eklendi; yedek omuz hizasından aşağı kırpım. | P139; Ön sınama 8; Açık soru 5 |
| 12 | önemli | kabul | Ön sınama 3 karar noktası ve ilk sınanacak (önce P007 ve P104 tepeden). Yedek "iki açı (loca arkası yüksek + karşı tribün alçak) + kum düzeyi" olarak yazıldı. Hipodrom listesi set etiketinden yeniden sayıldı (47) ve Sabit 9 ile aynı. | Ön sınama 3; Sabit 9 |
| 13 | önemli | kabul | "Sabit" kamera kalmadı: 18 planda çok yavaş itme ya da kayma ilk saniyeden. K'de P140 ve P143 sayfa olarak kaldı; P145 `iğne`de kamera yırtığa iter (kamera eylemi), `övgü`de Theodora'nın yarısı ışık alır, `ince`de yırtık ilerler. | P053, P094, P096, P101, P105, P106, P109, P113, P123, P126, P131, P133, P135, P140, P143, P145, P146, P149; Sabit 1 |
| 14 | önemli | kabul | Tablion her yerde chlamys'in ön kenarında, yanda, bel-kalça hizasında yamuk pano (doygunluksuz sıcak ton); göğüste geniş pano ifadesi kalmadı. P041 mühür ve P037/P040 kapı kalıbı da yamuk. Ön sınama 10'un yedeği: aynı pano daha küçük + omuz tokası; dikey şerit yok. Kapak A'daki Jüstinyen de bu biçimle. | P003, P029, P034, P037, P040, P041, P042, P052, P053, P071, P077, P083b, P085, P096, P110; Sabit 2, 7; Ön sınama 10 |
| 15 | küçük | kabul | P096: tunç kapı isli, üstünde kömürleşmiş kirişler, kül tozu iniyor; kandil kaldırıldı. | P096 |
| 16 | küçük | kabul | Bohça koyu, sırtta, baş hizasının altında (P031, P035, Sabit 3). İp uçları düz, ilmiksiz (P045, P047). Bütün yuvarlak kalkanlar düz yüzlü (P032, P092, P094, P098, P100, P141a-P142). Sikkeler motifsiz (P084, P090). Konstantin heykelinin başı yalın (P001, Sabit 2). | P001, P031, P032, P035, P045, P047, P084, P090, P092, P094, P098, P100, P141a, P141b, P142; Sabit 3, 7 |
| 17 | küçük | kabul | P115: boşluklar kum tonunda, beyaz değil, ışık şeridinin dışında; `kadar`da ışık omuzlara kayar, boşluklara değmez. Ön sınama 20'ye eklendi. | P115; Sabit 4; Ön sınama 20 |
| 18 | küçük | kabul | P125: kazıma yerine başa koyu gölge kâğıdı kayar, `yerine`de çekilir. Ses "kâğıt kayma". Sabit 4 ve Ön sınama 19 güncellendi. | P125; Sabit 4, 7, 11; Ön sınama 19 |
| 19 | küçük | kabul | P023'ün taklit gölgesi ayıya döner (babanın mesleği, P012'nin ayısına kafiye). Ön sınama 21'e eklendi; yedek tüylü miğfer gölgesi. | P023; Ön sınama 21 |
| 20 | küçük | kabul | Sol kanattaki senatör şeridi yerine Jüstinyen'in öğretilmiş işareti: yamuk tablion kalıbı (P041'deki mühürle aynı). Sağ kanatta P005'in perde saçağı zaten vardı. | P037, P040 |
| 21 | küçük | kabul | P044: saray penceresi kadrajın üçte biri (480'de VURGU okunur). | P044 |
| 22 | küçük | kabul | P087: kandil kaldırıldı, `cesaret`te yalnız kalkış; kalkış Ön sınama 5'e eklendi. P104: her dalga ~0,65 sn, dalgalar arası boşluk ≥ 0,6 sn. | P087, P104; Ön sınama 5 |
| 23 | küçük | kabul | P141a sayfa çevirmeyle açılır (büyük sıçrama + damga); K01'in ardına kayıtta 0,6 sn sessizlik zaman modelinde (P140 0,25 sn uzadı). P141 bölündü: P141a (geniş; `yıl`, damga, `tiran`), P141b (orta; `kaçmayı`). | P140, P141 → P141a, P141b; Sabit 1, 4; Açık soru 4 |
| 24 | küçük | kabul | P063: kent kapısı yerine şehir içi yol ve sokak kemeri; imza `Belisarius` sözcüğünde (P063/P064 sınırı bir sözcük kaydırıldı: P064 `kalabalığa`dan başlar). `general`de adamlarının mızrak uçları kemerden çıkar. | P063, P064 |
| 25 | küçük | kabul | P120: saray penceresi boş; `İkisinde` iki temiz cilt kenarı şehri çerçeveler, `övülüyor`da temiz sayfada küçük VURGU portre (P136'nın habercisi). | P120 |
| 26 | küçük | kısmen | Öneri Sabit 2 ve Açık soru 1'e "önerimiz" olarak yazıldı (Jüstinyen'in chlamys'i VURGU'nun koyu, doygunluksuz hâli; yalnız Theodora'nınki ışığa çıkar). Renk kararı merkezin (Açık soru 1 o yüzden açık) ve Ön sınama 10'da render'da bakılır; tek doygun alan kuralı değişmedi. | Sabit 2; Açık soru 1; Ön sınama 10 |
| 27 | küçük | kabul | Ön sınama 24 "yalnız merkez kararıyla" diye işaretlendi; "geçerse P006 ve P086 bel üstüne itilebilir" cümlesi kaldırıldı. | Ön sınama 24 |
| 28 | küçük | kabul | P001 "merkezin 532 açılış karesinin uyarlaması (üretim işi)" diye yazıldı; Ön sınama 1 uyarlanmış kareyle. | P001; Sabit 2; Ön sınama 1 |
| 29 | kozmetik | kabul | P008'de P151 → P150. Theodora yakını sayısı her yerde 6 ve aynı liste. Hipodrom her yerde 47. Sabit 1'de kısa planlar "bir ya da iki eylem". Eylemsiz ölçünün ekran yazısını saymadığı özete ve Sabit 1'e yazıldı; 3,39 sn iddiası düzeltildi (yukarıda). | P008; özet; Sabit 1, 3, 9; Ön sınama 3, 6 |

### İlk 30 saniye tablosundan (bulgu numarası olmayan maddeler)

- P009: sayfa çevirme ≤ 0,5 sn yazıldı; ilk olay kamera dışı: üç küçük figürün gölgeleri kumda uzar. C4 `Otuz`u önerdi; `Otuz` kesmeden 0,2 sn sonra geldiği için (ilk çapa ≥ 0,5 sn kuralı) olay bir sözcük sonraya, `yıl`a (0,8 sn) kondu. r4'teki P011 gölge olayı buraya taşındı.
- P008: P151 → P150 (bulgu 29).

### Bulgu dışı: tempo (KARAR §4)

KARAR 10 sn'de 5-6 sözcüğe bağlı eylem ister; r4'te 4,58 idi. Dolgu yazmadan, sözcüğün içeriğini taşıyan eylemler eklendi (her biri ≥ 0,6 sn arayla ve komşusundan ayrı bölgede): P031 `köyünden`, P036 `Theodora'ya`, P038 `imparatoriçe`, P040 `kadın`, P042 `beş`, P043 `yirmi`, P045 `iki`, P048 `kıyısına`, P068 `cezalandırmayacak`, P069 `başka`, P073 `Başına`, P089 `kronikçiye`, P093 `Yolda`, P119 `yazıyor`, P121 `anlatan`, P132 `kadın`, P135 `yirmi` ve `kalıyor`, P006 `beş`, P025 `anlatıyor`, P026 `Libya'ya`, P047 `İki`, P076 `yalnızca`, P097 `yıkıntıları`, P098 `küçük` (kamera), P099 `kalabalığın`, P100 `gören`, P102 `tahttan`, P112 `beş`, P113 `İstanbul'da`, P125 `başı`, P143 `yazdığı`, P146 `tek`. Sonuç 10 sn'de 5,02. Ortalama plan 5,12 sn, hedefin (5,0-5,1) 0,02 sn üstünde: anlatım sabit olduğu ve görev plan sayısını yalnız bulgunun istediği yerde değiştirmeye izin verdiği için ek bölme yapılmadı.

## İddia kaydı denetimi

Ekran yazısı sütunundaki [K: …] işaretlerinden yeniden hesaplandı (`X sn'den` ya da `a-b sn` aralığı; "çerçevesiz" ya da "anlatım" notu görsel değil).

| Kayıt | r4 toplam / görsel (sn) | r5 toplam / görsel (sn) | Fark |
|---|---|---|---|
| Gizli Tarih | 93,21 / 93,21 | 93,42 / 93,42 | P019b'nin başlangıcı `tarihçi`ye bağlandı |
| Savaşlar | 105,99 / 45,27 | 112,51 / 32,90 | köşe kodu kalktı (P021, P072, P120 köşe, P145); P079 kâtip figürü görsel; P086 ve P142 uzadı |
| Binalar | 7,23 / 7,23 | 6,22 / 6,22 | P120'de `İkisinde`den |
| Öteki kronikçi | 37,36 / 10,71 | 38,29 / 10,75 | P141 bölündü, P142 uzadı |
| Birleşik | 43 plan · 223,64 / 136,27 | 45 plan · 227,57 (%28,7) / 120,41 | |

## Render turuna bırakılanlar

`cekim_r5.md`'nin "Render turunda bakılacaklar" bölümünde 13 madde: kanca sessiz animatiği (P001-P010); Ön sınama 3, 19, 20 (karar noktaları); 5; 7; 25; 4; 10 (tablion, Açık soru 1); 8 (P139); 12 (kâtip); 6 ve 22 (çocuk ve rüşvet nesne yakınları, P024); 16 ve Açık soru 4 (sessizliklerin seslendirmede bırakılması). Her birinin ölçütü ve yedeği ilgili ön sınamada.

## r4 → r5 plan eşlemesi

Numaralar kaydırılmadı; bölünen planlar a/b ekini aldı. Aşağıda olmayan her r4 planı r5'te aynı numarayla durur (içeriği değişmiş olabilir: bulgular tablosu).

| r4 | r5 | Not |
|---|---|---|
| P003 + P004 | P003 | P004 kaldırıldı; A05a P003'te (`karısı`) |
| P011 | P011a, P011b | `çelenkler` yakın · `yere` geniş |
| P013 | P013a, P013b | aile orta · rüşvet nesne yakını |
| P019 | P019a, P019b | ad anı · Gizli Tarih öğretimi |
| P063, P064 | P063, P064 | sınır bir sözcük kaydı (`adamlarıyla` P063'te) |
| P083 | P083a, P083b | Theodora sabit geniş · Jüstinyen orta |
| P141 | P141a, P141b | sayfa çevirme + damga · kaçış |
| P144 | P144a, P144b | okurun masası · iki yarı |

Süresi zaman modeli yüzünden değişen planlar: P008, P044, P111, P133, P140 (+0,25 sn, sayfa çevirme sessizliği); P086, P142 (+0,9 sn, doruk sessizliği). P009'dan sonraki bütün başlangıçlar buna göre kaydı.
