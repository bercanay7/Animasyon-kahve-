# Marcus Aurelius: üslup kapısı K3 (fresk, Tuna cephesi)

Bu rapor set sahibinin raporudur (2 Aralık 2026). Bulgular iddiadır, yönetmen doğrular. Commit yapılmadı. Yalnız `filozoflar/marcus/kapi/` altına yazıldı.

## Kurulan düzen
- Kod `filozoflar/marcus/kapi/fresk/` altında. Seneca K3 kopyasından şunlar değişmeden kalır: `lib/` (seri figür motoru), `render.js`, `kare.js`, `main.js` ve fontlar. Yalnız yorumlar ve ölçüm sözcükleri değişti.
- `sen.js` silindi, yerine `marcus.js` geldi. Ortak kısım `sen.js`'ten aynen alındı:
  - palet `FR`, `STY_FR`;
  - sıva dokusu, `brushRect`, `brushLine`, `frameLines`, `frescoWall`;
  - `lapDrape`, `castShadow`, sıva maskesi, `post`.
- Sahneler yeni yazıldı. `index.html` artık `marcus.js`'i yükler.
- Zaman: `zaman.js`, `../../timeline.js`'i okur. Bu dosya GEÇİCİ: `tools/gecici_timeline.py` ile tahminen üretildi. Her olay `S()`, `Se()` ya da `Wd()` çapasına bağlı; sabit saniye yok.
- Sunucu kökü `filozoflar/marcus`.
- Figür (`LK_MAR`) motorun siyah figür kipinde çiziliyor:
  - sakal `beard:'full'`;
  - kıvırcık saç: `efeb` bukle tümsekleri ve `bfHair`;
  - göz küçük (`eyeS` .78) ve okra kazımalı, bembeyaz değil; ağız düz (`mouthFlat`);
  - giysi tunika ve koyu kırmızı-kahve paludamentum (`#4E2A22`). Parlak kırmızı kullanılmadı, kan okunmasın diye.
- Ayrışma kuralı uygulandı:
  - Yazı yalnız defterde görünür; defter papirüs rulo. Satırlar Yunan büyük harfleriyle `DIP` fırça glifleriyle yazılıyor.
  - Önceki günlerin sütunları çok küçük ve soluk, okunaksıza yakın. Yeni satırlar koyu mürekkeple, ama yine küçük.
  - Mektuplar yalnız bağlı tomar ve kapalı tablet olarak görünür, hiçbir planda açılmaz.

### Plan tablosu
| Plan | Ölçek | Aralık (çapa; geçici saniye) | Kelimeye bağlı eylem |
|---|---|---|---|
| C1 çadır | orta | 0 → Se(A01)+0,3 (0–6,97) | **Mekân:** çadır içi, açık krem-okra bez, sıcak kahve kıvrım gölgeleri; sağda açık kanat, dışarıda Tuna akşamı (lacivert-krem). **Eylem:** 'Kandil'de kandil kısıktan tam alevine yükselir, çadır bezine ışık düşer. 'kendine'de baş biraz eğilir. **'yazıyor'da kalem iner** ve yazma kıpırtısı başlar. Kapı kanatları sürekli dalgalanır. |
| Y defter | yakın | Se(A01)+0,3 → Se(A02)+0,35 (6,97–12,86) | Masada papirüs, sağ üstte aynı kandil, kamış kalem. **Gelen kalem:** 'sen' ile 'Sakın'ın sonu arası. **ΟΡΑ ΜΗ:** 'Sakın'. **ΑΠΟΚΑΙΣΑΡΩΘΗΙΣ:** 'Sakın'ın sonundan 'Sezarlaşma'nın sonuna. **'Sezarlaşma'da kalem durur:** satır biter, kalem ~0,45 sn kıpırdamaz, sonra kalkar. **ΜΗ ΒΑΦΗΙΣ:** 'boyaya'dan 'boyanma'ya. Ardından kalem kalkar. Kamera ucu izler. |
| C2 çadır | orta | Se(A02)+0,35 → Wd(A03,'ihanet')−0,15 (12,86–18,80) | Aynı çadır, kamera daha yakın ve kaymış. İlk 0,6 sn'de kalem kalkar. **'Marcus'ta başını kaldırır**, gövdesi dikleşir. **'ihanet'te rüzgâr:** kapı kanatları şişer, kandil alevi eğilir. |
| E mangal | ayrıntı/yakın | Wd(A03,'ihanet')−0,15 → Se(A03)+0,5 (18,80–24,01) | Çadırın bezi önünde üç ayaklı bronz mangal. Izgarada mühürlü demet yatar: 3 tomar ve 1 kapalı tablet, kordonlu, pişmiş toprak mühürlü. **'mektuplarını'da korlar parlar. 'okumadan'da duman çıkar. 'yok'ta alev tomarın ucundan tutuşur**, uç kömürleşir. El yok. |
| R ordugâh | geniş | S(C05)−0,3 → Se(C05)+0,4 | Duvarda kırmızı çerçeveli fresk panosu. Kamera 'Tuna'da ırmağa doğru iter. **Sürekli hareket:** ırmak akıntı çizgileri sağa kayar, bulutlar kayar, flama dalgalanır, üç duman sütunu eğilir, iki asker iki ayrı yöne yürür. Ayaklar kaymaz (`walkScene`). Ek olarak bir nöbetçi ve ırmağa bakan biri var. |
| R2 Granua | geniş | Wd(C08,"Quadi'lerin")−0,4 → Se(C08)+0,4 | Aynı pano, kamera ırmak ve kıyıda (×1,55). |

- E09 'yaktırdı' için `mangal()` aynı işlevle çağrılır. Bu kapıda ayrı bir plan olarak kurulmadı.
- Ölçek sırası: orta → yakın → orta → ayrıntı. Ardışık iki plan aynı ölçekte değil, aynı mekânda kesmeyle geçiliyor. Yumuşak geçiş yok (`Z.trans` boş).

## Palet (`marcus.js`)
| Ad | Değer | Yeri |
|---|---|---|
| çadır bezi | `#E4D0A4` / açık `#EEDFBC` / koyu `#CDB283`, dikiş `#A9875A`, kenar `#B98E52` | çadır içi (zemin açık); gölge `rgba(110,70,35,.16)`: sıcak kahve, lacivert değil |
| toprak zemin | `#CDB58A`, hasır `#B9A26C` | çadır tabanı |
| Tuna akşamı (kapıdan) | `#8C88A0` → `#BDB0A4`, ırmak `#929EAA`, orman `#58604F` | kapı aralığı; siyah yok |
| kandil (vurgu A) | alev `#F6C66E`, çekirdek `#FFF1C4`, yazı vurgusu `#F4B54E` | tek sıcak odak; "KENDİNE" |
| alev (vurgu B) | `#EE7A26` / `#F8B24A` / `#FFE09A`, yazı vurgusu `#F08A2E` | yalnız mangal; "İSTEMEDİ" |
| Pompei (Seneca'dan) | kırmızı `#B4402F`, okra `#D7A851`, krem `#EDE1C6`, siyah `#1E1915` | ordugâh panosunun çerçevesi, kapak duvarı |
| figür | dolgu `#2B1E18`, kazıma `#D2A86E`, saç `#17100C`, pelerin `#4E2A22` | Seneca ile aynı figür dili |

## Kareler (`filozoflar/marcus/kapi/kareler/`, JPG 88, toplam ~3,9 MB)
- C1: `C1_1_cadir` (kandil kısık), `C1_2_kandil`, `C1_3_yaziyor`
- Y: `Y1_ora`, `Y2_sezarlasma` (kalem durmuş), `Y3_bafheis`
- C2: `C2_1_bas` (baş kalkmış), `C2_2_ihanet`
- E: `E1_mektuplar`, `E2_okumadan`, `E3_yok`
- R: `R1_pano`, `R2_tuna`, `R3_granua`
- Kapak: `kapak_A_yazili/yazisiz.jpg`, `kapak_B_yazili/yazisiz.jpg` (1920), `kapak_*_1280.jpg`, `kapak_*_168.jpg`
- Kontak tabakası: `ozet.jpg`

## Klip
`/tmp/claude-0/-home-user-Animasyon-kahve-/e6d5352d-4072-579d-b55a-c1132f977f08/scratchpad/marcus_kapi_klip.mp4`. 15,0 sn, sessiz (seslendirme yok, ses izi yok). 1920×1080, 30 fps, H.264 CRF 18, yuv420p, BT.709.
- **Aralık** 5,61–20,61 sn, yani `Wd('A01','yazıyor') − 0,3`'ten başlayıp 15 sn. Akış: C1 (kalem iner) → Y (üç Yunanca satır, 'Sezarlaşma'da durma) → C2 (baş kalkar, rüzgâr) → E. E'nin ilk 1,8 sn'si klipte: korlar 'mektuplarını'da parlıyor.
- **Sapma:** görevde istenen "A01'den başlayan 15 sn, 'mektuplarını'da mangal" geçici zaman çizelgesinde sığmıyor. A01 0,5 sn'de başlıyor, 'mektuplarını' 20,41 sn'de. Klip bu yüzden 'yazıyor'dan başladı ve A01'in ilk 5 sn'si dışarıda kaldı. Alev ('yok', 22,2 sn) klipte yok, `E3_yok` karesinde var. Seslendirme gelince `ZAMAN.klip` değiştirilir ya da `ARALIK=` ile başka bir aralık çıkarılır.

## Komutlar
```
cd filozoflar/marcus/kapi/fresk
node kare.js <klasör> Y2.jpg="Wd('A02','Sezarlaşma',1,true)+.2" kA.jpg=kapak:A:yazili     # ad=ifade[|mb]
WORKERS=3 MB=4 node /home/user/Animasyon-kahve-/filozoflar/marcus/kapi/fresk/render.js <çıktı.mp4>   # klip (ZAMAN.klip)
ARALIK=18.8-24 node .../render.js <çıktı.mp4>                                                        # başka aralık
```

## Ölçümler
- Kare başına süre (`kare.js`, mb=1, toplam): 0,07–0,12 sn.
- Klip: 450 kare, MB=4, 3 işçi, 48 sn toplam, 0,32 sn/kare/işçi. Dosya 12,9 MB. ffprobe ile doğrulandı: 1920×1080, 30/1, yuv420p, bt709 (alan, primaries, trc), 15,000 sn.
- Kapak parlaklığı (Rec.709 luma, 1920 kare):

| | ort. yazılı / yazısız | rozet bölgesi (x 1440–1875, y 829–1035) | en parlak %0,5 (yazısız) |
|---|---|---|---|
| A | 72,4 / 64,2 | ort 30,3, en çok 32,3: düz koyu omuz | x 1287–1504, y 352–503: başın içindeki kandil ve masa |
| B | 80,9 / 65,5 | ort 26,5, en çok 39,5: düz siyah alt bant | x 1028–1306, y 527–664: alev |

- Yazı: Bebas 300 px, büyük harf yüksekliği 211 px (%19,5).
  - A: "KENDİNE" 778 px, "YAZDI" 514 px. Sağ kenar ≈ x 856; baş x ≈ 1120'den başlıyor.
  - B: "ADLARINI BİLMEK" 1555 px (sağ kenar ≈ x 1633), "İSTEMEDİ" 837 px. Alev, birinci satırın altında ve ikinci satırın sağında.
  - B üç kelime: kapak sisteminin "2–4 kelime" sınırının içinde. Ama birinci satır sağa kadar uzanıyor ve "yazı solda, figür sağda" düzeni burada yazı üstte, figür sağ altta oluyor.
- 1280 kopyalar < 2 MB.
- **Bakılmadı:** odak ısı haritası (`odak.py`), rakip akış (`rakip_akis.py`), koyu ve açık mobil akış taklidi, TV boyu.

## Simge taraması (her kare tam boy; yakalanan ve düzeltilenler)
| Bulgu | Nerede | Düzeltme |
|---|---|---|
| İki kol da masaya paralel, düz ve ileri uzanıyordu (uzanan kol / selam; uyurgezer) | C1, C2, ilk deneme | Masa figüre yaklaştı (D0 x+190 → x+120). Yazan elin dirseği bükük, öteki el masanın kenarında ve dizin üstünde. C2'de baş kalkınca eller geri çekiliyor. Tam boyda bakıldı. |
| Yakın planda el ve kol çok büyüktü; kol kadrajın içinde yuvarlak bir uçla bitiyordu (manken / sopa) | Y | El 1,25'ten 0,82'ye küçüldü, ön kol kadraj dışına uzatıldı. Tam boyda bakıldı. |
| Eski sütunlar fazla iri ve okunur, yeni satırların altında dağınık bir blok vardı | Y | Eski sütunlar 11 px'e indi ve soldu; yeni satırların altındaki blok kaldırıldı. |
| Kapı aralığında gündüz göğü vardı (kandil gecesiyle çelişki) | C1, C2 | Akşam lacivert-kremine çekildi (siyah değil). |
| Kandilin parlaması büyük, beyaz dikey bir ışık sütunu oluşturuyordu (ikinci odak) | C1 | Parlama yarıçapı ve yumuşak ışık kısıldı. |
| Mangal ayakları ince ve uzundu, sehpa ya da tabure gibi okunuyordu | E | Ayaklar kalınlaştı, pençe uçlu oldu, altlarına bilezik eklendi. |
| Ordugâhtaki duman sütunları ince beyaz çizgiydi, çatlak gibi okunuyordu | R | Kalın ve yarı saydam yapıldı. |

Tasarımda baştan kaçınılanlar:
- **Haç:** Çadır direği çizilmedi. Dam dikişleri duvar dikişleriyle hizalı değil, kesişimler artı değil T. Flamada yatay kiriş yok (vexillum çapraz çubuğu yok). Palisatta yatay kiriş yok. Mangal ızgarası yalnız yatay çubuklu. Tabure X ayaklı değil.
- **Hale:** Kandil masada, başın önünde ve altında; C1 ve C2'de başın arkasında ışık yok. Kapak A'da ışık başın içindeki pencerede, konturda değil. Pencerenin kenarında ince açık bir hat var (iç sahnenin kenarı); halka gibi okunup okunmadığına kör okumada bakılmalı.
- **Roma selamı:** İmparatorun kolu hiçbir planda omuz hizasına kalkmıyor.
- **Namaz safı:** Ordugâhta 4 asker var, farklı yönlerde ve farklı işlerde. Çadırlar dağınık kümeler hâlinde, düz sıra değil.
- **Kitap yakma:** Yanan, 3 tomar ve 1 kapalı tablet; kodeks ya da kitap yok. Tomar uçları düz kapaklı, eş merkezli halka yok (hedef okunmasın).
- **Kan:** Kırmızı yalnız duvar panosunda ve flamada. Pelerin koyu kırmızı-kahve, mühür koyu pişmiş toprak.
- **Karikatür:** Kıvırcık baş ve koyu siluet var; bembeyaz göz ve çıkık ağız yok. Göz okra çizgi ve küçük koyu bebek.
- **Ağız:** C1 ve C2'de düz.
- **Alt bant:** Filmde ekran yazısı yok; yazı yalnız defterde, o da sahnenin içinde. `alt_bant.js` ölçümü çalıştırılmadı.

## Açık kalanlar
1. **Klip aralığı:** yukarıdaki sapma. A01'in başı ve alev klipte yok.
2. **Kapak A'daki baş ¾ değil, daha çok profil okunuyor.** Burun konturdan taşıyor, yüz sola dönük. Gerçek ¾ için ikinci göz çukuru ve yanak hattı gerekir; siluette bunlar zor. 168 px'te "baş ve içinde çadır" okunuyor (küçük kareye bakıldı), ama kör okumayla sınanmadı.
3. Kapak A'da iç sahnede figürün başı pencerenin kenarına yakın, kandil pencerenin ortasının sağında.
4. **Kapak B'de yazı üç kelime ve ilk satır geniş (1555 px).** Figür sağ altta küçük kalıyor. Seçenek: "ADLARINI / BİLMEDİ" gibi kısa bir yazı (ama anlam değişir), ya da font 290 px sınırında kalmak.
5. Mangal planında el yok; görev elsizliğe izin veriyordu. Tomarın ızgaraya bırakılışı da yok, demet baştan ızgarada.
6. Kıvırcık saç dış kenarda boncuk dizisi gibi duruyor; küçük boyda "taç ya da çelenk" okunup okunmadığı kör okumayla sınanmalı. Defne yok.
7. Ordugâh panosunda askerler çok küçük (~50–60 px), çadırlar basit beyaz üçgenler.
8. Kandil kapıdaki "Kandil ışığında" ile tutarlı, ama çadır içi gündüz gibi açık. Bu, kuralın bilinçli sonucu (zemin açık).

## Yönetmene sorular
1. Klip için seslendirmeden sonra A01'in başı mı (çadır → yazı), yoksa 'mektuplarını' dahil mi tercih edilir? İkisi 15 sn'ye sığmıyor.
2. Kapak B yazısı iki satıra ≥290 px'te sığmıyor. Olduğu gibi mi kalsın (yazı üstte), kısaltılsın mı?
3. E planında Marcus'un eli (koyu siluet, parmaksız) tomarı bırakmalı mı? Motorda yakın el yalnız yazan el olarak var.
4. R panosu C05 ve C08'de iki kez kullanılıyor. C08'de çadır içinde bir defter notuna kesmek daha iyi olabilir (bu kapıda yok).

## Lisans
Dış varlık yok. Fontlar seri kopyası (Bebas Neue, OFL). Yunanca metin Leopold 1908, kamu malı (`kaynak/metin/kendime_dusunceler_yunanca_leopold.txt`, VI.30, dosya satırı 00405). Görevde 00404 yazıyordu; o satır yalnız "[30]" başlığı.

## Tur 2 (yönetmenin notları, 2 Aralık)
Kareler aynı adlarla yeniden üretildi; yeni olarak `kapak_A2_*` eklendi. Klasör 4,2 MB. Klip, nota uyularak yeniden render edilmedi: eski klipte tur 1 görüntüsü duruyor.

| # | Not | Yapılan |
|---|---|---|
| 1 | Göz krem badem + koyu bebekti; saç boncuk dizisi | **Göz:** motor kopyasına `lk.eyeLine` eklendi (`lib/figure.js`). Göz tek sıcak okra üst kapak çizgisi (`#B8833F`) ve küçük okra nokta; badem zemin ve kazıma bebek yok. `eyeS` .7. **Saç:** `lk.curlJit` eklendi. Bukleler boyca (×0,75–1,35) ve yerce oynuyor, bazıları ikiz. Kesik çizgisi inceldi; bukleler tek tek boncuk değil, birleşik kütle. Enseden sakala dört bukle iniyor, kütlenin içinde altı kısa kıvrım kazıması var. |
| 2 | Y'de robot el, çizgili boru kol, koyu masa | `reedHand` yerine `fistPen` yazıldı. **El:** tek koyu siluet kapalı avuç; parmaklar ayrı çizilmedi, yalnız alt kenarda kıvrık parmak tümsekleri ve tek kazıma çizgisi var. Başparmak kalemin üstüne kapanıyor; işaret parmağı uzanmıyor. **Kol:** kısa bilek, ardından kumaşlı yen. Ağzı dalgalı, kenarları düz; ilk denemede spline taşması "sivri koni" yapıyordu. Kol sağ alttan giriyor. **Masa:** açık ahşap (`#B48E62`), papirüs daha açık (`#EFE0B4`). Kamera 1,62'den 1,45'e açıldı. Kandil yine sağ üstte, tek sıcak odak. |
| 3 | Sol sütunlarda anlamsız harf dizileri vardı | Rastgele diziler kaldırıldı. Yerine Leopold metninden gerçek Yunanca geldi: satır 00399 (VI.27), 00401 (VI.28) ve 00403 (VI.29). Hepsi büyük harfe çevrildi, aksan ve noktalama atıldı, iota subscriptum açıldı (ΩΙ, ΗΙ, ΑΙ). İki sütun hâlinde, 11 px, soluk. Yalnız Yunan glifleri kullanıldı (`MY_OLD`); Latin harfi yok. Yeni satırlar (VI.30) üçüncü sütun. |
| 4 | C1/C2'de kucakta açık avuç; defter rulo okunmuyordu | Öteki el masada, kapalı avuç (`handF:'fist'`), rulonun sol sarılı ucunu tutuyor. **Papirüs:** iki sarılı uç, derinliğe yatık silindirler ve önde açık uç yüzü. Aradaki açık yaprakta satır izleri var. Uç yüzünde halka ya da merkez nokta yok, tek yumuşak gölge var (hedef okunmasın). Mürekkep hokkası rulodan uzağa kaydı. |
| 5 | Kapak A: pencere kenarı açık halka; ¾ deneme | Açık kenar çizgisi kaldırıldı. Pencerenin içine bulanık (22 px), koyu siluet renginde kalın bir iç kenar çizildi; ışık koyuya yumuşakça geçiyor. İç sahne 29 px sağa kaydı, figür artık pencerede kesilmiyor. **A2 (`kapak_A2_*`):** burun konturdan taşmıyor. Sol konturda uzak kaş çıkıntısı, göz çukuru ve elmacık var, sağda kulak, sakal önde dolgun. 168 px'lik kopyalar: `kapak_A_168.jpg`, `kapak_A2_168.jpg`. |
| 6 | Kapak B: mangal büyüsün, yukarı çıksın | Mangal %18 büyüdü (k .78 → .92), tomar demeti .74 → .87. 30 px yukarı çıktı, x 1170 → 1200. Gerekçeler: 60 px çıkınca alev "BİLMEK" satırına (taban y 318) değiyordu; sola kayınca "İSTEMEDİ"ye 25 px kalıyordu. Şimdi alevin ucu ≈ y 350, "İSTEMEDİ"den ≈ 70 px uzakta. Duman kaldırıldı, yazının içine yükseliyordu. Rozet bölgesi ölçüldü: ort 26,8, en çok 39,5; mangalın sağ ayağı ≈ x 1430'da bitiyor. |

### Tur 2 ölçümleri
| Kapak | ort. yazılı / yazısız | rozet bölgesi | en parlak %0,5 (yazısız) |
|---|---|---|---|
| A | 70,8 / 62,6 | 30,3 / en çok 32,3 | x 1322–1538, y 358–503 (kandil ve iç sahne) |
| A2 | 70,4 / 62,2 | 30,3 / 32,3 | x 1322–1530, y 358–503 |
| B | 80,2 / 64,5 | 26,8 / 39,5 | x 1044–1359, y 504–628 (alev) |

**168 px:** üçüne de baktım.
- A ve A2'de "koyu baş ve içinde ışıklı çadır" okunuyor. A ile A2 bu boyda neredeyse aynı; ¾ farkı ancak büyük boyda seçiliyor.
- B'de yazı ve alev okunuyor.

### Tur 2 simge taraması (düzeltilen her kare tam boy)
- **C1, C2:**
  - Göz artık beyaz ya da krem değil; karikatür birleşimi yok.
  - Kapalı yumruk masada; kucakta açık avuç kalmadı.
  - Rulo ucu düz yüzlü, halka yok.
  - Kandil başın önünde ve altında; hale yok.
- **Y:**
  - İşaret parmağı uzanmıyor; "gösteren el" okuması yok.
  - Kol, kumaş yen içinde ve tek parça; manken ya da eklem okunmuyor.
  - İlk denemede yen ağzı sivri koniydi, düzeltildi.
  - Kollesis şeridi tek açık dikey şerit; artı oluşmuyor.
- **Kapak A ve A2:**
  - Pencere kenarı artık yumuşak. Sol altta saç teli inceliğinde bir antialias kenarı seçiliyor; kör okumada sorulmalı.
  - Işık başın içinde; halka okunmuyor.
- **Kapak B:**
  - Alev yazıya değmiyor.
  - Tomar sayısı az; kitap okunmuyor.

### Tur 2'den sonra açık kalanlar
1. Klip tur 1 görüntüsüyle duruyor (yeniden render edilmedi, not 7).
2. Kıvırcık saç daha düzensiz, ama küçük boyda yine "tümsekli kenar" okunuyor. Kör okumada sorulmalı.
3. A2'nin ¾ etkisi zayıf: siluette iç ayrıntı olmadan ¾ ancak konturla anlatılabiliyor.
4. Y'de yumruk büyük boyda biraz "eldiven" gibi duruyor; parmak tümsekleri yalnız alt kenarda.
5. C1/C2'de sol el rulonun sol ucunu tamamen örtüyor; o uç yalnız elin altında, sağ uç görünüyor.

## Tur 3 (merkezin notu, 2 Aralık)
Kapak A ve A2 ile ordugâh kareleri (R1–R3) yeniden üretildi. Klip yeniden render edilmedi. Klasör 4,3 MB.

| # | Not | Yapılan |
|---|---|---|
| 1 (zorunlu) | Kapak A ve A2: neredeyse siyah siluet, kıvırcık yuvarlak saç ve öne çıkan dudak birlikte karikatür birleşimi oluşturuyordu | **Renk:** siluet pişmiş toprak koyu kahvesi (`HEAD_COL #4A2C20`, siyah değil), iç çizgiler okra (`#B8833F`). Pencerenin yumuşak kenarı da aynı tonda. **Profil (A):** Roma büstü gibi; alından burun ucuna tek düz çizgi, burun altı kısa. Bıyıktan sakala kontur düz iniyor, dudak çıkıntısı yok. **Sakal:** bıyıktan yanağa giden kısa okra kenar ve sakal alanına dağınık kısa okra kıvrımlar. İlk denemede sakal kenarı pencerenin altını saran bir U çiziyordu (çene kayışı / maske okuması); kısa çizgiye indirildi. **Saç:** dış kenardaki tümsekler küçüldü (yarıçap 20–22 → 12–13), saç sıkı kısa bir bukle kütlesi oldu, top ya da topuz değil. İçeride okra bukle virgülleri iki düzensiz sırada; tek sıra taç gibi okunuyordu. **A2:** aynı renk ve çizgiler; ¾ kontur korundu. Pencere sahnesi ve yazı değişmedi. |
| 2 | Ordugâhtaki flama düz kırmızı bayrak gibi okunuyordu | **Roma vexillumu:** direğin tepesinde kısa yatay çubuk (64 px kumaşın içinde 54 px). Kumaş çubuğu iki uçtan örtüyor, çubuğun ucu görünmüyor. Direk çubuğun üstüne çıkmıyor, mızrak ucu yok; artı ya da haç oluşmuyor. **Kumaş:** kare, kırmızı (`#9A3426`), üstte okra kenar, altta okra saçak; kenarları ve alt kenar hafif dalgalı. Üstünde simge yok. |

### Tur 3 ölçümleri ve tarama
- **Rozet bölgesi (A ve A2):** ortalama 45,3, en çok 48,2, std 0,8. Düz kahve omuz, ayrıntı yok. Önceki koyu tonda ortalama 30 idi.
- **En parlak %0,5 (yazısız):** x 1322–1538, y 358–503. Yine başın içindeki kandil ve iç sahne.
- **168 px:** A'da sakallı, sıcak kahve bir büst başı ve içinde ışıklı çadır okunuyor. Bembeyaz göz, çıkık ağız ya da siyah yuvarlak baş yok.
- **Kapak A ve A2 tam boy:**
  - Saç bukle virgülleri taç ya da defne gibi dizilmiyor, düzensiz.
  - Hale yok; ışık pencerenin içinde.
  - Sakal kenarı maske ya da kayış gibi okunmuyor.
- **R tam boy (vexillum yakından kırpılarak da bakıldı):**
  - Haç ya da artı yok.
  - Düz kırmızı bayrak ya da bilinen bir ülke bayrağı okunmuyor: okra kenarlı, saçaklı, sarkık kumaş.
  - Küçük boyda direkte asılı "tabela" gibi okunabilir. Kör okumada sorulmalı.

### Tur 3'ten sonra açık kalanlar
1. A2'nin sol konturundaki kaş ve elmacık tümsekleri büyük boyda hafif dalgalı.
2. Filmdeki Marcus figürünün dolgusu (`STY_FR.fill #2B1E18`) kapaktaki büstten koyu kaldı. Not "filmdeki figürle aynı dolgu" diyordu; kapakta pişmiş toprak tonu tercih edildi. Film figürü de bu tona çekilsin mi, karar yönetmenin.
