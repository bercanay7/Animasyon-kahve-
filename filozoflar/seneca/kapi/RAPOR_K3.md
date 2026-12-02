# Seneca: üslup kapısı K3 (fresk: Pompei duvar resmi)

Set sahibinin raporu, 2 Aralık 2026. Yönetmen doğrular; bulgular iddiadır. Commit yok; yalnız `filozoflar/seneca/kapi/` altına yazıldı.

## Kurulan düzen
- Kod: `filozoflar/seneca/kapi/fresk/`. Temel: Sokrates K3 düzeneği (`filozoflar/sokrates/kapi/vazo/`): `kare.js`, `render.js`, `main.js`, `zaman.js`, `lib/` (seri figür motoru) ve fontlar kopyalandı. Sahne dosyası yeni: `sen.js`; kapak: `kapak.js`.
- **Figür motoru aynı:** profil, koyu siluet, iç çizgi. Figürler siyah figür kipinde çiziliyor (`rf` yok). Ten koyu sıcak toprak, iç çizgiler sıva rengi fırça (kazıma rengi). Paulina'nın teni sıcak; son perde için `STY_FR_PALE` (fildişi-gri) hazır.
- **Zemin fresk:**
  - Pompei IV. üslup duvarı: kırmızı ve okra panolar, ince boyalı çerçeve çizgileri (krem ve koyu kırmızı), dar krem "vista" aralıkları (iki sütun, arşitrav, kapalı alınlık, yeşil çelenk), üstte okra asma frizi.
  - Siyah yalnız alt bantta (dado) ve ince çizgilerde.
  - Kuru fresk kenarı: pano kenarları gürültüyle titrer, içte yarı saydam fırça izleri (`brushRect`, `brushLine`).
  - Sıva dokusu (`buildPlaster`): benek, mala/fırça izi, seyrek kılcal çatlak. `post`'ta çarpma .55. Vinyet hafif (`TEX.vigL`).
  - Duvarlar sahne başına bir kez çizilip önbelleğe alınıyor (`frescoWall`, `WALLC`).
- **Zaman:** `zaman.js` `../../timeline.js`'i okur (GEÇİCİ, tahmini; Sokrates'le aynı biçim). Her olay `S()` / `Se()` / `Wd()` çapasına bağlı, sabit saniye yok. Seslendirme gelince planlar kendiliğinden kayar.

| Plan | Ölçek | Aralık (çapa) | Kelimeye bağlı eylem |
|---|---|---|---|
| K sınıf (MS 49) | orta | 0 → Se(A01) + 0,35 | Seneca cathedra'da, çocuk Neron karşısında. 'yaşında'da Seneca'nın eli çocuğun omzuna iner (omzun üstü). 'çocuk'ta çocuk başını kaldırır. **'Neron'da duvardaki gölgesi büyür:** çocuk → yetişkin (toga, çene havada). Sonra defne yaprakları alından enseye tek tek belirir, sonunda kurdeleler. |
| M kır evi | geniş | Se(A01) + 0,35 → Wd(A02,'Kır') − 0,1 | İlk 0,55 sn zaman sıçraması geçişi: sıva maskesi, saydam karışım yok. Manzara duvarda çerçeveli bir pano olarak açılır, kamera panonun içine iter. Kuşlar, baca dumanı, bulutlar hareketli. 'zengin'de villanın pencereleri sırayla yanar. |
| D akşam yemeği | orta | Wd(A02,'Kır') − 0,1 → S(A03) − 0,2 | Uzun masa yok, iki sedir. Önde (alçakta, büyük) Paulina ve Seneca sağa bakar; geride (yüksekte, küçük) iki dost sola bakar. Kandil ayağı solda. 'Paulina'da Paulina başını kaldırır, 'dostuyla'da dost 1 göğüs hizasında konuşur, 'akşam'da Seneca'nın eli kalkar (omuz altı). |
| T meşaleler | geniş | S(A03) − 0,2 → Se(A03) + 0,45 | Aynı manzara alacakaranlıkta. 'Askerler'de altı asker meşaleyle yoldan gelir (motorun adım çözücüsü `walkScene`; x mesafesi = faz, ayak kaymaz). 'sarıyor'da ikisi yoldan ayrılıp evin iki yanına geçer. |
| Y yakın: kalem | yakın | S(C01) − 0,5 → Se(C02) + 0,4 | Mumlu tablet (açık diptik, masada yatar). Sol kanatta başlık DE CLEMENTIA / AD NERONEM / CAESAREM. Sağ kanatta *De clementia* I.1.1'in özgün Latincesi satır satır kazınır: SCRIBERE DE ('yazıyor' → 'Merhamet', C01), CLEMENTIA (C01 sonu), NERO CAESAR ('Neron Sezar', C02), INSTITVI VT, QVODAM MODO, SPECVLI VICE ('ayna'). 'İlk cümlesi'nde kamera ilk satıra kayar. Satır aralarında kalem kalkar. |
| U yüzbaşı | orta | S(F05) − 0,4 → Se(F05) + 0,3 | Aynı yemek odası. 'yüzbaşı'da kapı açılır, yüzbaşı kapıda durur. 'emri'de katlanmış tableti (emir) ön koluyla uzatır (omuz altı). 'ölecek'te dostların başı düşer. Dost 1 kapıya dönük, dost 2 ayakta. Herkesin ağzı düz. |

- Latin metin kaynağı: `kaynak/metin/11_seneca_latince.txt:67` ([Clem.I.1.1], kamu malı). Latin büyük harfleri `DIP`'e eklendi (C D L Q R S V); ötekiler Yunan glifleriyle ortak.
- **Klip (15,0 sn, sessiz, ses izi yok; seslendirme henüz yok):** `/tmp/claude-0/-home-user-Animasyon-kahve-/b6083348-97b6-5137-8628-558dde6d6f05/scratchpad/seneca_kapi_klip.mp4` (9,9 MB).
  - Teknik: 1920×1080, 30 fps, H.264 CRF 18, yuv420p, BT.709 etiketli (ffprobe ile doğrulandı).
  - Aralık 6,57–21,57 sn ('yaşında' − 0,4'ten 15 sn): el omza, 'Neron'da gölge ve defne, sıva maskesiyle zaman sıçraması, kır evi ('zengin'de pencereler), 'Kır'da kesmeyle sofra ('Paulina', 'dostuyla').
  - `render.js`: `vo/vo.wav` varsa sesi ekler (AAC, `tur`), yoksa sessiz çıkarır.

## Palet (`sen.js` → `FR`, `STY_FR`)
| Ad | Değer | Yeri |
|---|---|---|
| Pompei kırmızısı | `#B4402F` (açık `#C2503C`, koyu `#8E2E22`) | panolar, manzara panosunun çerçevesi |
| sarı okra | `#D7A851` (açık `#E6C07A`, koyu `#B0812F`) | panolar, friz, sütun çizgileri |
| sıva kremi | `#EDE1C6` / `#D9C8A4` | vista aralıkları, üst bölge, ince çerçeve |
| yeşil toprak | `#7F8C63` / `#55603F` | çelenk, asma, manzara |
| siyah | `#1E1915` / `#2C2520` | yalnız dado ve ince çizgi |
| zemin | `#D8C7A3` | açık mozaik (kırmızı değil: figürün çevresinde kan okunmasın) |
| figür | dolgu `#2B1E18`, iç çizgi `#D2A86E`, saç `#17100C`, kadın teni `#D49A73` (solgun: `#CFC6B6`) | koyu siluet; göz küçük (`eyeS` .8) ve sıcak tonda |
| vurgu A | altın `#E3AE3C` / `#8C6418` | yalnız defne ve "ZORBAYI" |
| vurgu B | kehribar `#C9792C` / `#E09A4A` | yalnız Seneca'nın masası ve "YOKSULLUĞU" |

## Kareler (`filozoflar/seneca/kapi/kareler/`, JPG kalite 88, toplam 4,3 MB)
- K: `K1_orta` ('öğrenci'), `K2_omuz` (el omuzda), `K3_neron` (gölge büyüyor), `K4_defne` (yetişkin gölge + defne)
- M: `M0_gecis` (sıva maskesi geçişin ortası), `M1_genis` (çerçeveli pano), `M2_zengin` (pencereler yanmış)
- D: `D1_paulina`, `D2_dostuyla`
- T: `T1_askerler`, `T2_sariyor`
- Y: `Y1_yaziyor`, `Y2_ilk` (ilk satır), `Y3_ayna`
- U: `U1_kapi`, `U2_emri`
- Kapak: `kapak_A_yazili/yazisiz.jpg` ve `kapak_B_yazili/yazisiz.jpg` (1920), `kapak_A_1280.jpg` (≈115 KB), `kapak_B_1280.jpg` (≈128 KB), `kapak_*_168.jpg`

## Komutlar
```
cd filozoflar/seneca/kapi/fresk
node kare.js <klasör> K4.jpg="Wd('A01','Neron')+.95" kA.jpg=kapak:A:yazili     # ad=ifade[|mb]; kapak:A|B:yazili|yazisiz
WORKERS=3 MB=4 node /home/user/Animasyon-kahve-/filozoflar/seneca/kapi/fresk/render.js <çıktı.mp4>   # klip (ZAMAN.klip)
ARALIK=136-150 node .../render.js <çıktı.mp4>                                              # başka aralık (ör. Y)
```
Yerel http sunucusunun kökü `filozoflar/seneca`: `timeline.js` buradan okunur, file:// kullanılmaz.

## Ölçümler
- **Kare başına süre** (`kare.js`, mb=1, çizim + JPG kodlama): K 0,16–0,22 sn; M 0,05–0,07 (geçiş karesi 0,25); D 0,14–0,18; T 0,08–0,14; Y 0,07–0,10; U 0,13–0,17; kapak 0,06–0,18. Sayfa içi `performance.now` M ve Y'de 0,00 gösteriyor (çizim GPU kuyruğunda, toDataURL'de boşalıyor), bu yüzden "toplam" esas alındı.
- **Klip render'ı:** 450 kare, MB=4, 3 işçi, 85 sn toplam, 0,56 sn/kare/işçi. İlk 300 karede 0,34–0,36; sonda aynı makinede kapak ve rakip akış işleri çalıştığı için yükseldi. Hedef ≤ 1,2 sn: tutuyor.
- **Kapak parlaklığı** (0–255, Rec.709 luma, 1920 kare):

| | yazılı | yazısız | en parlak %0,5 (yazısız) | rozet bölgesi (x 1440–1875, y 829–1035) |
|---|---|---|---|---|
| A | 77,8 | 67,3 | x 1012–1720, y 72–1041 (defne, figürlerin çizgileri) | ort 26,9, en çok 39,1: düz siyah dado |
| B | 89,3 | 75,2 | x 800–1144, y 753–1013: öndeki masa | ort 118, std 7,9: boş zemin (nesne yok, düz değil) |
| Sokrates K3 (karşılaştırma) | | 17,6 | | |

- **Rakip akış** (`araclar/kapak/rakip_akis.py`, 8 rakip, aracın kendi ölçeğiyle; çıktılar scratchpad'de `rakip1/`, `rakip2/`, depoya girmedi):

| Arama | Kapak | Parlaklık biz / rakip medyanı | Kontrast | Doygunluk | En yakın rakip rengi |
|---|---|---|---|---|---|
| "seneca" | A | 31 / 27 (+3) | 18 / 25 | %63 / %36 | 40 birim |
| "seneca" | B | 35 / 27 (+8) | 20 / 25 | %53 / %36 | **23 birim (< 30: renkte ayrışmıyor)** |
| "seneca kimdir" | A | 31 / 27 (+3) | 18 / 25 | %63 / %39 | 32 birim |
| "seneca kimdir" | B | 35 / 27 (+8) | 20 / 25 | %53 / %30 | 35 birim |

  - Rakiplerin hepsi büst ya da yaşlı adam portresi (beyaz sakal, koyu zemin), biri yemek masası resmi ("Seneca: The Stoic Philosopher of Rome").
  - A akışta kırmızı zemin ve sahneyle ayrışıyor. Kontrast medyanın altında; küçük boyda figürler küçük kalıyor.
  - B'nin ortalama rengi bir rakibe yakın (kahverengi-turuncu).
- **Odak** (`araclar/kapak/odak.py`):
  - A yazısız: 1. odak x%57 y%65, Seneca'nın eli ve çocuğun omzu. 2. odak defne (oran 0,69). Defne en parlak renkli nesne ama gözün ilk durağı el-omuz.
  - B yazısız: tek odak öndeki kehribar masa (2./1. = 0,00).
  - B yazılı: 2. tepe neredeyse eşit (0,92), "YOKSULLUĞU"nun üst kenarı.
- Kapak yazısı: Bebas 300 px, büyük harf yüksekliği ≈ %19 (Sokrates'le aynı ölçü). Yazının sağ kenarı A'da ≈ x 1018, B'de ≈ x 902. Figürler yazının sağında ve altında.

## Simge taraması (her kare tam boyda; yakalanan ve düzeltilenler)
| Bulgu | Nerede | Düzeltme |
|---|---|---|
| Seneca'nın kolu yatay ve düz, avuç açık, eli çocuğa yetişmiyor (**selam**) | K, ilk deneme | Çocuk yaklaştırıldı; el omza iniyor |
| Seneca'nın eli çocuğun boğazında (**boğan el**) | K, ikinci deneme | Hedef boyun değil omzun üstü (`shoulder + [-1.8, .2]`); K4'te tam boyda doğrulandı |
| Seneca'nın oturan gölgesi: bacaksız, havada asılı gövde (**hayalet**) | K | Kaldırıldı; yalnız çocuğun gölgesi var |
| Vista aralığında iki sütun + açık çatı çizgisi **yukarı ok** (⇑) okunuyordu | bütün duvarlar | Kapalı alınlıklı küçük tapınakçık (aedicula); ortada dikey çizgi yok, haç oluşmuyor |
| Siyah figür başında motorun "modern saç" çizgileri **sargı / türban** gibiydi | Seneca, dostlar | Motor kopyasına `lk.bfHair` eklendi (ayrı koyu saç kütlesi, kazıma kenar) ve bu dal kapandı |
| Çocuğun alnında üç küçük halka **süs / ∞** okunuyordu | K | `noCurls` siyah figür dalına da bağlandı |
| Sıva geçişinde kırmızı çerçeve düzensiz lekeler hâlinde açılıyordu (**kan sıçraması**); yatay denemede "bozuk görüntü" şeritleri | M0 | Düşük frekanslı, tek parça kenarlı maske; manzara merkezden açılıyor, kırmızı çerçeve en sonda, kenarda. 0,55 sn |
| Yakın planda kol beyzbol sopası / manken gibiydi (**manken kol**) | Y, iki deneme | Dirsek kadraj dışında; tek parça ön kol, üstünde toga kıvrımı |
| Tablet ve kalem, karatahtayı **çubukla gösteren öğretmen** okunuyordu | Y | Harfler kazınmış oluk (koyu gölge + açık kenar, ince); kalem kısaldı; işaret parmağı uzanmıyor, kalemin üstüne kıvrık |
| Dostlardan biri kapıya dönünce iki dost yüz yüze, çok yakın (**öpücük / symposion**) | U | Dost 2 ayağa kalktı, sedirin önünde, ayrık |
| Dört oturan figür aynı yöne, tek sırada (**saf**) | D, U | Önde (alçak, büyük) ve geride (yüksek, küçük) iki ayrı sedir; U'da biri ayakta |
| Kapak A'da en parlak nokta krem çerçeve çizgileriydi (**ikinci beyaz leke**) | kapak A | Çerçeve kısıldı (`#B98466`); dado çizgisi rozet bölgesinden çıkarıldı |

Taranıp temiz bulunanlar:
- **Son Akşam Yemeği yok:** uzun masa yok, figürler izleyiciye dönük değil, ortada çerçevelenmiş merkez figür yok, ekmek ya da kadeh yok. Ortada boş mozaik zemin var, ışık kaynağı solda.
- **Hale yok:** defne yapraklardan, başın yan yüzünde alından enseye; başın arkasında halka ya da ışık yok, parlama yok. Kapakta 168 px'te "başta altın dal" okunuyor. Kör okumada sorulmalı.
- **Yahuda öpücüğü yok:** sarılma sahnesi bu kapının dışında.
- **Kutsama eli yok:** el omzun üstünde, aşağı bakıyor, havada değil.
- **Mezar taşı / iki levha yok:** tablet köşeli, menteşeli tahta diptik, masada yatık. Dik ve yuvarlak tepeli değil.
- **Kefen yok:** bu kapıda yatan figür yok.
- **Haç yok:** kandil ayağında yatay çubuk yok, vista'da merkez dikme yok.
- **Kan yok:** zemin açık mozaik. Kırmızı yalnız duvarda, figürün altında ya da çevresinde kırmızı leke yok. Kandilin sıcak hâlesi turuncu ve yumuşak.
- **Düz ağız:** bütün figürlerde `mouthFlat`. Paulina ve Neron ölüm gecesinde de düz ağızlı.
- **Karikatür okuması yok:** göz küçük ve okra. Çocuğun bukleli başı + koyu siluet var ama bembeyaz göz ve çıkık ağız yok.

## Açık kalan sorunlar
1. **Gölgenin dönüşümü:** büyümenin ortasında (g = .5) giysi kısa tunikadan togaya tek karede geçiyor; 0,9 sn'lik büyümede bir sıçrama görünebilir. Seçenek: gölgede yalnız tunikayla kalmak ya da togayı alttan "uzayan etek" olarak açmak.
2. **Kol ve el, motorun zayıf yanı:** K'deki uzanan kolda dirsek ayrı parça gibi duruyor (Sokrates'teki manken uyarısı). Y'deki yazan el elle çizildi. Okunuyor ama "işaret eden el" okuması tam bitmedi; kör okumaya sorulmalı.
3. **Sedirler bank gibi** okunuyor (yandan, dayanaklı). Triclinium'da uzanmak motorla yapılmadı; oturuş kullanıldı (görev izin veriyor).
4. **Villa** küçük boyda modern bir otel gibi okunabilir: beyaz duvar, düz revak. Gerekirse kiremit ağırlığı, pergola ve bahçe heykeli eklenir.
5. **T'de "sarma"** zayıf: askerler küçük (≈ 50–110 px) ve ikisi yana ayrılıyor. Meşaleler okunuyor.
6. **Kapak A:** figürler küçük boyda ufak, kontrast rakip medyanının altında. Odak eli gösteriyor, defne ikinci. Vaat (çocuk → taçlı gölge) 168 px'te okunuyor mu? Kör okumayla sınanmalı.
7. **Kapak B:**
   - Masa dizisi küçük boyda "mantar/tabure tarlası" okunabilir (yuvarlak tepeli dizi, ama yatık ve ayaklı: mezar taşı değil).
   - Rozet bölgesi boş ama düz değil (zemin dokusu).
   - Rakiplerden birine renkte yakın (23 birim, "seneca").
   - Kaynak düşmanca (Dio): plandaki çekince geçerli.
8. **¾ yüz yok:** kapak planı "¾ yaşlı Seneca" istiyordu; profil kullanıldı (görev izin verdi). Seneca sakalsız (Neron çağı Roma'sı, yazıtlı Berlin hermi). Pseudo-Seneca büstünün sakalı bilerek alınmadı; rakip büstlerden de ayrışıyor.
9. `timeline.js` geçici: klip ve kare zamanları tahminî. Seslendirmeden sonra aynı komutlarla yeniden üretilir.

## Yönetmene sorular
1. **Yunan anıları için kırmızı figür vazo kalsın mı?** Önerim: evet, ama ayrı bir dünya olarak değil, fresk duvarında küçük çerçeveli bir **pinaks** (Roma evlerinde Yunan sahnelerinin pano resmi olarak asılması gerçek bir gelenek) içinde. Örnek: F15–F16 "Atina'nın zehri / Sokrates'in içtiği zehir". Sokrates bölümünün kırmızı figür karesi, Seneca'nın duvarında bir resim olarak görünür; seri dikişi görüntüde de olur. Motor iki stili zaten taşıyor (`STY.red` kopyada duruyor).
2. Paulina'nın solgunluğu (`STY_FR_PALE`) G03'te paletin kuralı olarak kullanılsın mı? Önerim evet: tek değişen ten rengi olsun.
3. Kapak A'da odak eli mi göstersin, defneyi mi? Defne öne çıkacaksa gölge ve defne büyür, figürler küçülür.
4. B'nin görüntüsü düşmanca kaynağa dayanıyor; plandaki yedek (Tacitus XIII.42, senatörün suçlaması) çizilsin mi?

## Motordan istekler / motor kopyasına eklenenler
- `lib/figure.js` (kopya):
  - `lk.bfHair`: siyah figürde ayrı saç kütlesi; efebde bukleler, ötekilerde kısa tel çizgileri.
  - `lk.noBand`: siyah figürde saç bandı çizgisi yok.
  - `noCurls` siyah figür alın buklelerine de bağlandı.
  - "Modern saç" dalı `bfHair` varken kapalı.
- Asıl motora taşıma kararı yönetmenin.
- İstek 1: yazan el / tutan el ilkeli (kalem, stylus, tablet). Yakın planlarda tekrar gelecek: Tacitus'un masası, Seneca'nın yazdırması.
- İstek 2: uzanan (yaslanan) figür pozu (triclinium, buhar sahnesi).
- İstek 3: `castShadow` + `laurel` ortak ilkel olabilir (gölge ve taç kapakta ve filmde).
- Lisans: dış varlık yok. Fontlar seri kopyası (Bebas Neue, OFL; zaten kayıtlı). Gerçek görsel kullanılmadı.

## Tur 2 (yönetmenin notları, 2 Aralık)
Kareler yeniden üretildi (aynı adlar, JPG 88, klasör 4,4 MB). Klip aynı aralıktan, sessiz, aynı yere yeniden render edildi: `/tmp/claude-0/-home-user-Animasyon-kahve-/b6083348-97b6-5137-8628-558dde6d6f05/scratchpad/seneca_kapi_klip.mp4` (15,0 sn, 9,8 MB, H.264 CRF 18, BT.709). Render 450 kare, MB=4, 3 işçi, 85 sn, 0,56 sn/kare/işçi.

| # | Not | Yapılan |
|---|---|---|
| 1 | Sofra: dört figür düz bankta tek yöne, bekleme salonu ve "aynı yöne dizi" okunuyordu | **Triclinium kuruldu** (`dinner`, `couch`, `recliner`, `legCover`, `roundTable`). Duvar alçaldı (dado 600, taban 700), bakış 3/4 yüksekten, sedirlerin şilte üstü derinlikli paralelkenar. İki açılı sedir var. Önde, alçakta solda olan: Seneca iç uçta sol dirseği yeşil yastıkta yaslanır, gövdesi öne-yukarı, bacakları sedir boyunca geriye, örtülü (motor pozuyla: gövde .9–.95, kalça −1.5). Paulina aynı sedirin ayak ucunda oturur, sağa (ona ve masaya) bakar. Geride, yüksekte sağda olan: iki dost içe (sola) dönük yaslanır; biri daha dik. İç uçların arasında küçük yuvarlak üç ayaklı masa ve üstünde yalnız pişmiş toprak kandil. Uzun masa yok, ekmek ya da kadeh yok, merkez figür yok (masa ortada ve boş, figürler iki yanda). Kapı sağ arkada; U'da yüzbaşı kapıya göre ölçeklendi (s 4,5). |
| 2 | Yakın plan karatahta + gösterme çubuğu (öğretmen) okunuyordu | **Duvar ve masa kalktı:** tablet kucakta, beyaz yün toga üstünde, çapraz kıvrımlar. Düzlem döndürüldü (−9°) ve yukarıdan basık (sy .58). Mum koyu bal rengi (`#8E5E1E`, donuk parıltı). Kanatların kalın tahta yan yüzü görünür, menteşe ipleri var. Harfler kazınmış oluk: koyu kenar + açık bal rengi çizgi. El büyüdü (k 1,7), kamera ×2; sol kanadın yalnız kenarı görünür. Kalemin parmaktan taşan ucu kısaldı (TIP 130). |
| 3 | Kapak B'de masalar mantar/tabure okunuyordu | `tableAt` yeniden çizildi. Kalın yuvarlak limon ağacı tabla: yan kalınlık + dalgalı damar; eş merkezli halka yok, hedef okunmasın. Üç kıvrık fildişi hayvan bacağı: diz dışa, bilek içe, pençe dışa. Daha az ve daha büyük masa (16 sıra × 6, aralık 760). Kaçış noktası sağ üste (1150, 170) taşındı. Yazı kutusunun ve rozet bölgesinin arkasına masa konmuyor. Öndeki masa kehribar (`#C9792C`), ötekiler soluk ve sisle kararır. |
| 4 | Kapak A'da kol sert yatay çubuk | Figürler %20 büyük (Seneca s 10,3, çocuk 7,6). Seneca oturur (sandalye kadraj altında), hafif öne eğik, çocuğa bakar; çocuk dizinin yanında. Dirsek bükük, el çocuğun omzunda doğal yükseklikte. Defne yine yaprak; halka ya da ışık yok. |
| 5 | Gölgede tunika → toga sıçraması | `castShadow(…, { over })`: aynı pozla toga sürümü tunikalı gölgenin üstüne çiziliyor; saydamlığı büyümeyle sürekli artar (`smooth((g − .2)/.7)`). Baş oranı (`headS` 1,16 → 1,0) sürekli. Tek renkli gölge katmanında iki giysi birleşir; ara karede çift çizgi yok. Klipte 2,0–3,9 sn aralığına 4 kare/sn bakıldı: sıçrama yok. |

### Tur 2 simge taraması
- **Sofra:**
  - Yaslanan figürlerin bacakları ilk denemede şiltenin üstünde havada asılı, örtüleri aşağı sarkıyordu ("uçan beden"): kalça açısı −1.5 ve pelvis şilte hizasına indi.
  - Dost 1'in 'dostuyla' jesti ilk denemede açık avuçla Seneca'nın yüzüne uzanıyordu (yüze dokunma / tokat okuması): el kendi göğsünün önünde kalır.
  - Yaslanan figürler vazo dilinde symposion kalıbıdır, ama kadeh yok: masada yalnız kandil var.
  - Uzun masa ya da merkezde çerçevelenmiş figür yok. Figürler iki yana bakıyor; aynı yöne dizi yok.
  - Paulina'nın ağzı düz.
- **Kapak A:**
  - İlk büyütmede Seneca'nın başı çocuğun başının üstüne biniyordu (yanak yanağa / fısıltı) ve eli çocuğun yüzüne kalkıyordu (kutsama). Seneca sağa, çocuk aşağı alındı.
  - Sonra el çocuğun ensesinde ve boynundaydı (boğan el). Hedef omzun arka üstüne, sonra omuz eklemine indirildi (`shoulder + [−2.2, 3.4]`). Tam boyda doğrulandı.
  - Rozet bölgesine Seneca'nın sırtı giriyordu (en çok 81,5): x 1325'e kaydı (en çok 39,1).
- **Yakın:**
  - Dikey toga kıvrımları perde ya da çizgili duvar okunuyordu: kıvrımlar dizlerin üstünden çapraz.
  - Tablet yatık ve köşeli, yuvarlak tepeli iki levha okunmuyor.
- **Kapak B:** masa tablasında damar dalgalı, halka yok (hedef okunmasın). Masalar ayaklı ve yatık; dik yuvarlak tepeli dizi (mezar taşı) okunmuyor.

### Tur 2 ölçümleri
- **Kare süresi** (mb=1, toplam): K 0,14–0,24 sn; D 0,12–0,15; U 0,14; Y 0,06–0,07; kapak 0,09–0,15.
- **Kapak parlaklığı** (0–255):
  - A yazılı 78,2, yazısız 67,7. Rozet bölgesi ortalaması 26,9, en çok 39,1 (düz siyah dado).
  - B yazılı 88,3, yazısız 73,6. Rozet bölgesi 118 ±7,7 (boş zemin).
- **Rakip akış** (8 rakip, aracın ölçeğiyle):

| Arama | Kapak | Parlaklık biz / medyan | Kontrast | Doygunluk | En yakın rakip rengi |
|---|---|---|---|---|---|
| "seneca" | A | 31 / 27 | 18 / 25 | %63 / %36 | 40 |
| "seneca" | B | 35 / 27 | 19 / 25 | %53 / %36 | **22 (< 30)** |
| "seneca kimdir" | A | 31 / 26 | 18 / 25 | %63 / %39 | 45 |
| "seneca kimdir" | B | 35 / 26 | 19 / 25 | %53 / %39 | 34 |

- **Odak:**
  - A yazısız: 1. odak x%68 y%51, el ve omuz grubu ile gölgenin arası. 2. odak defne (0,74).
  - B yazısız: tek odak kehribar masa (2./1. = 0).
- **168 px:**
  - A: başta altın dal, grup (yaşlı + çocuk) ve taçlı gölge okunuyor. Halka okunmuyor.
  - B: yazı ve kehribar masa okunuyor. Arka masalar küçükte hâlâ küçük tabure gibi duruyor; yakın sıradakiler masa.

### Tur 2'den sonra açık kalanlar
1. B'nin ortalama rengi "seneca" aramasında bir rakibe yakın (22 birim). Zemin daha soğuk ya da açık yapılabilir.
2. Yazan el kalemi tutuyor, ama işaret parmağı uzun: kör okumada "gösteren el" sorusu sorulmalı.
3. Triclinium'da figürler profilden ve sedirler yandan; 3/4 bakış yalnız şilte üstünde ve sedir yüksekliklerinde.
4. K'deki Seneca'nın uzanan kolu (sınıf) tur 2'de değişmedi. Dirseği bükük ama ayrı parça gibi duruyor; motor işi.

## Tur 3 (seri yönetmeninin engelleyici bulgusu ve notlar, 2 Aralık)

### Değişenler
Kareler değişti: K1–K4, D1, D2, U1, U2, kapak A ve B (1920, 1280, 168). Yeni özet: `kareler/ozet_tur3.jpg`, 2×3: D1_paulina, U2_emri, Y2_ilk, K4_defne, kapak_A_yazili, kapak_B_yazili. Klasör 5,0 MB.

Klip yeniden render edildi, aynı yer: `…/scratchpad/seneca_kapi_klip.mp4`. 15,0 sn, 9,8 MB, BT.709, 95 sn, 0,63 sn/kare/işçi.

| # | Bulgu | Yapılan |
|---|---|---|
| 1 | **ENGELLEYİCİ:** defne taçlı gölgenin kolu omuz hizasında öne düz uzanmış, avuç açık (K4, kapak A). Roma bağlamı + defne + düz kol = "Roma selamı", bugün faşist selamı (`kanal/HASSASIYET.md`: selam) | Yetişkin gölgenin iki kolu da yanlarında sarkar (`shN .04, elN .12, shF .05, elF .14`; kapakta da). Büyüme boyunca kol hedefi çocuğun duruşundan (.12/.35) yanlara iniyor; hiçbir karede öne uzanan düz ön kol yok. Klipte 2,2–3,5 sn'ye 3 kare/sn bakıldı. |
| 2 | Yaslanan figürler kefen gibi okunuyor | Yaslananlar kısa tunikayla çiziliyor (`recliner`: `garment 'short'`). Örtü (`legCover`) artık yalnız kalça ve uyluklarda, dizde kıvrımlı etekle biter, üstünde altı kıvrım çizgisi var. Yakın diz kalkık, uzak bacak düz: iki bacak ayrı, baldırlar ve ayaklar görünür. Bedenler arasında boşluk: Seneca'nın ayakları ile Paulina'nın dizleri ayrık. Dost 2 sağ sedirin dış ucunda ayakları yerde oturur, dost 1'in ayaklarından ayrık. Kapı ve yüzbaşı birlikte sola kaydı (x 1560 / 1645). |
| 3 | Sınıf karelerinde Seneca'nın kolu sert ve yatay | Çocuk Seneca'ya yaklaştı (x 935), Seneca'nın ayakları geri alındı. Dirsek bükük, el omzun üstünde. |
| 4 | Kapaklarda figürler rozet bölgesinde (x 1440–1874, y 829–1034) | A: gölgenin ayakları dado çizgisine çıktı (y ≈ 815); rozet bölgesi ortalaması 27,1, en çok 39,1, std 2,5, düz siyah. B: masa ve Seneca sola alındı (x 930 / 1195); rozet bölgesine masa konmuyor; ortalama 127, std 7,4, boş zemin. İkisi tam boyda rozet çerçevesiyle denetlendi. |
| 5 | B'nin zemini bir rakibe yakın (22 birim); uzak masalar tabure gibi | Zemin degradesi daha açık ve kırmızı (`#4A1C14 → #7A3526 → #D29A7C`). Tabla daha geniş ve kalın (R 150k, kalınlık 30k), ayak kısa (L 105k): masa oranı. |

### Tur 3 simge taraması
Değişen her kare ve iki kapak hem tam boyda hem 168 px'te tarandı.
- **D1:** Dost 1'in açık eli Seneca'nın başına değiyordu (başa dokunma / kutsama). El gövdesine yakın alındı (`sh + 38`, 'dostuyla'da + 50), dost 1 sağa kaydı. Son hâlde eller kendi önlerinde.
- **U2:**
  - Dost 2 kapıdaki yüzbaşının önünde, ona çok yakın oturuyor; yüz yüze değiller, ikisi de sola bakıyor. Bakılmalı: kalabalık ama simge değil.
  - Yüzbaşının tableti tutan kolu omuz altında. Defne yok, selam okunmuyor.
- **Kapak A:**
  - Gölge: kollar yanda, çene havada, başta yaprak defne. 168 px'te altın dal okunuyor; halka ya da selam yok.
  - Seneca'nın eli çocuğun omzunda; boyun ya da yüz değil.
- **Kapak B:** masalar damarlı ve kalın tablalı; halka yok, dik yuvarlak tepeli dizi yok. Seneca yumrukla yazıyor; masaya vuruyor gibi değil, kalem görünür.
- **K2–K4:** el omuzda (köprücük kemiğinin üstü). Gölgenin tunika → toga geçişi sürekli.

### Tur 3 ölçümleri
- **Kapak parlaklığı** (0–255): A yazılı 78,3 / yazısız 67,8; B yazılı 95,9 / yazısız 82,6.
- **Rakip akış:**
  - B "seneca": biz 38, rakip medyanı 25; en yakın rakip **36 birim** (tur 2'de 22; artık ayrışıyor).
  - B "seneca kimdir": 38 / 27, en yakın 49 birim.
  - A "seneca": 31 / 25, en yakın 40 birim.
- **Odak:**
  - A yazısız: 1. odak x%67 y%51, gölge ile grubun arası; defne 2. odak (0,77).
  - B yazısız: 1. odak öndeki kehribar masa (x%50 y%72); 2. odak 0,61.
- **Kare süresi** (mb=1): K 0,17–0,28 sn; D 0,15–0,17; U 0,14; kapak 0,08–0,19.

### Açık kalanlar
1. Yaslanan figür motorda gövde öne-yukarı kurulu. Durağan karede "yüzüstü uzanmış" da okunabilir; kör okumaya sorulmalı.
2. U'da kapı, yüzbaşı ve oturan dost 2 aynı köşede toplanıyor. Yüzbaşı kapıdan bir adım içeri alınabilir.
3. Uzak masalar 168 px'te hâlâ küçük yuvarlak lekeler; yakın sıralar masa okunuyor.
