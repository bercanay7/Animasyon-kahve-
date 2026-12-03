# SAHİP-3 raporu: E (vasiyet) ve G (ayna, bitiş), P036–P054

3 Aralık 2026. Bulgular iddiadır; yönetmen doğrular. Yalnız `lib/sahne/s3/*.js` yazıldı, commit yok.
Özet tablo (her plandan bir kare, plan ortası): `/tmp/claude-0/-home-user-Animasyon-kahve-/e334ea22-9bba-5ad1-b88f-359ff33ac49f/scratchpad/ozet_s3.jpg`.

## Durum
- 19 plan da gerçek sahne. Yer tutucu kalmadı.
  - `iskelet_uret.py --denetle`: 54/54 plan kayıtlı; eksik, çift kayıt ve yanlış dosya yok.
  - `WD_EKSIK` boş. Sayfa hatası yok.
  - `alt_bant.js`: alt bant temiz.
- **P041 artık `ariPlan(sceneY)` değil.** K3 sahnesi `vasiyet.js` içinde parametreli kopya olarak duruyor (`oda()`): yatak, örtü, şal, kâtip, kapı, çıkan genç ve rulo aynı.
  - İki neden var:
    - planlar.md'nin boşluk listesindeki 5,5 sn için kelimeye bağlı ara eylem gerekiyordu, ama `ari.js`'e dokunulamaz;
    - P041 "orta", P038 "yakın"; sceneY'nin kamerası yakındı.
  - P038 (Y1) aynı odayı kullanıyor.
- Ortak yardımcılar `window.S3` altında, çizim anında kullanılıyor:
  - `S3.el`, `S3.rulo`, `S3.oda` (vasiyet.js);
  - `S3.pol`, `S3.POL` (politika.js);
  - `S3.lek` (lekythos.js).

## Plan plan
Tüm olaylar `PE()`, `Wd()` ya da `Se()`'ye bağlı; sabit saniye yok. Her plan ilk kareden yavaş kamerayla ve figürlerin canlılığıyla hareket eder.

| Plan | Ölçek | Ne yapıldı | Kelimeye bağlı olaylar | En uzun boşluk |
|---|---|---|---|---|
| P036 | geniş | Khalkis evi gündüz: Euripos, karşı kıyı, kiremit dam, taş temel, açık kapıdan oda (turuncu örtü) | yazdırıyor: kamera kapıya dalar (z 1 → 5,2) | 2,1 |
| P037 | orta | Roma dönemi oda: krem duvar, kırmızı-okra panolar, masada pişmiş toprak kandil. Derleyici (ense saçı, zeytin-kahve himation) | derleyici: uzak el masadaki kapalı ruloya; Diogenes: baş kalkar; rastladığını: rulo kalkar ve açılır, sonra yazar; geçirir: yazılı yaprak kayar, kalem yeni yaprağa | 3,8 |
| P038 | yakın | Y1: yatakta dikte, kâtip yazar | kemikleri: susar, başı öne eğilir; çünkü: baş döner, dikte sürer; istemişti: kâtip başını kaldırır | 3,5 |
| P039 | ayrıntı | Kâtibin kucağında mumlu tablet; harf harf kazınan DL V.11 başı ve DL V.13 (Herpyllis); arkada kapalı kapı | ev: yeni satır; Gerekçesi: kalem durur; bana: yazar; davrandı: baş kalkar | 2,0 |
| P040 | ters açı | Yataktan kapıya: geniş kapı aralığında dört azat edilecek (Ambrakis ve üç genç). Önde örtü kenarı | hemen: Ambrakis eşiğe bir adım (araclar/hareket); üç: geride biri başını kaldırır; evlendiğinde: dışarı bakan başını odaya çevirir | 2,5 |
| P041 | orta | K3 Y2–Y4 aynen, kamera orta | bana: dikte; satılmasın: rulo açılır; **yaşa: kâtip yazmayı bırakıp bakar (yeni ara eylem)**; azat: kapı, genç geri bakar ve çıkar | 3,0 |
| P042 | ayrıntı | Tablet, yeni sayfa: DL V.15 Simon maddesi; arkada kapı açık | değil: kapı kapanır; mirasçılarına: yeni satır; köle (2. geçiş): kalem durur; istiyor: satır biter | 2,6 |
| P043 | yakın | Genç el (yen koyu kahve), kapalı rulo | Politika: rulo açılır, 1255a'nın ilk harfleri yazılır | 2,6 |
| P044 | ayrıntı | 1254b39 + 1255a1–2 sütunu, kamera aşağı kayar | köle: ΔΟΥΛΟΙ satırı ortada durur; kölelik → adildir: kalem ΚΑΙΔΙΚΑΙΟΝΕΣΤΙΝ'i yazar | 3,0 |
| P045 | orta | Friz: meander bantları ve altın-okra kontur. Herakles (yere dayalı sopa), Hermias, Akhilleus (eğik mızrak) | Erdemin: kenar ışığı; dostu: Hermias başını kaldırır; köleydi: duvarda açık toprak tonlu gölge, tezgâh ve sikke yığınları | 2,6 |
| P046 | geniş | Odada masa, Politika rulosu (küçük dipinto) ve mühürlü vasiyet | söylemiyor: Politika biraz kapanır; vasiyet: ışık lekesi vasiyete kayar, rulo ışığa döner | 2,6 |
| P047 | yakın | 1330a25–33 üç sütun | sonlarına: rulo sona açılır; cümle: kalem yazar; ödül: satırlar parlar, el kenara çekilir, ΑΘΛΟΝ kırmızı-okra görünür; anlatacağız: kalem satır sonunda durur | 3,7 |
| P048 | ayrıntı | Son sütun, boş sütun, yarım kesilmiş kenar (silindir yok) | yarım: kamera boş sütunda durur | 2,9 |
| P049 | orta | Kuryenin eli (`courierHand`), vasiyet yaprağı (DL V.15, son satır ΚΑΤΑΞΙΑΝ, mühür). Sağda Politika'nın son sütunu ve boş sütunu | hak: ΚΑΤΑΞΙΑΝ parlar; ödülün: yan yana, ΑΘΛΟΝ satırı parlar; sayfa: vasiyet boş sütunun üstüne kayar; cümle sonu: el bırakıp çekilir | 3,3 |
| P050 | geniş | Aynı ev akşam (şeftali gök, güneş diski yok), kapı kapalı, pencerede kandil | öldü: pencerenin ışığı söner; Altmış: kamera geri çekilir | 2,8 |
| P051 | orta | Lekythos: Sokrates ayakta, boş elli; genç Platon tabureye oturmuş, kucakta rulo | yazmadı: boş el iner; Kaldı: Sokrates oturur; Onu: Platon başını kaldırır; Platon: yazar (okunur harf yok, iz) | 2,2 |
| P052 | yakın | Yaşlı elin (soldan) mühürlü ruloyu kâtibin eline (sağdan) verişi; altta örtü | Gitti: el açılır ve kadrajdan çekilir; sayfa: kâtip ruloyu kendine çeker; yaptı: rulo elinde durur | 2,3 |
| P053 | geniş | İkiye bölünmüş kare: solda lekythos Sokrates ve kylix, sağda kırmızı figür Aristoteles (elde rulo), ortada boş zemin | çelişse: Aristoteles başını geriye çevirir; seni: Sokrates başını kaldırır; hatırlasınlar: yarılar yaklaşır (boşluk 440 → 150 px) | 2,8 |
| P054 | orta | Bitiş ekranı: lekythos Sokrates sol altta (x 250–550, y 475–880), kylix. Üst bant yok; orta-sağ ve üst boş | Sokrates: baş kalkar. Ardından ekranda +4 / +7 / +10 / +13 / +16,5 sn'de bakış, el ve baş eylemleri; ışık çok yavaş kayar | ≈ 4 (ekranda'ya dek), sonra ≤ 3,5 |

- Ardışık iki plan aynı ölçekte değil.
- planlar.md'deki boşluk listesindeki planlarım ara eylem aldı: P037, P038, P039, P041, P042, P044, P054. Hepsi artık ≤ 5 sn.

## Yunanca (kaynaktan programla)
- Aksan ve imler düşürüldü; büyük harf, bitişik (`scratchpad/s3/grc.py`).
- s3 dosyalarındaki 24 Yunanca dizi, `kaynak/*_grc.txt`'ten üretilen dizilerle kodla karşılaştırıldı. Kaynakta olmayan dizi: **0**.
- Kullanılan yerler:
  - POL 1254b39, 1255a1–2, 1255a3–4;
  - POL 1330a25–33;
  - DL V.11 (vasiyetin ilk cümlesi; P037, P039);
  - DL V.13 (Herpyllis);
  - DL V.15 (Simon maddesi, azat cümlesi ve κατʼ ἀξίαν).
- Ekrandaki Yunanca y ≤ 880: Politika sütunlarında kameradan hesaplanan bir sınır var; ekranda 860'a yaklaşan satır söner (`S3.YMAX`). P048'in son satırı (ΕΡΟΥΜΕΝ) kamera indirilerek görünür tutuldu.

## Simge taraması
Her plan için en az bir tam boy kare (1920) incelendi. Düzeltilen her plana yeniden bakıldı.

| Bulgu | Plan | Düzeltme |
|---|---|---|
| Kâtibin çıplak uyluk ve kalçası kadrajda (çıplaklık) | P039, P042 | Kucak himationu dizlere dek iner; tablet kucakta |
| Kalem yumruğun kazıma çizgilerinin üstünden geçiyor, "#" gibi | P039, P042 | Kalem yumruğun arkasında, sapı örtülü |
| İki çift figür burun buruna, karşılıklı | P040 | Çoğu odaya bakar, biri dışarı. Ambrakis ile karşısındaki arasında ≥ 300 px. Derinlik, ölçek, aralık ve giysi tonu farklı (sıra yok) |
| Ambrakis'in açık avucu uzanıyor | P040 | Kollar iner |
| Kadın figürde motorun beyaz teni ve kırmızı saç bandı (kölelik karesinde ten serinin tonu olmalı; bant kan çizgisi okunur) | P040 | `STY_KAD`: kil ten, bant saç renginde |
| Açık el ve kalkık başparmak ("beğeni") | P052 | Başparmak üst parmağın üstünde yatay; ikinci el kaldırıldı |
| Üstten görünen yazan el ayak gibi okunuyor | P043, P044, P047 | Yandan, kalemi kavrayan el (kalem parmakların içinden) |
| Platon'da kırmızı saç bandı | P051 | `noBand` (LK_SOK_W ve LK_PLA_W) |
| Dik kapalı rulo yüz hizasında, kol yatay (haç) ve kalkık kol | P037 | Kapalı rulo masada yatay durur; yalnız açılırken kalkar; el omuz hizasının altında |
| Kalemli el yüze kalkıyor (yer gibi) | P037 | Yazmadan önce yaprağın üstünde dinlenir |
| Kylix küçükken tava gibi | P053, P054 | Büyütüldü, iç yüzü görünür (tilt .7) |
| Elle bağlantısız sopa ve mızrak | P045 | Bileğe bağlandı |
| Deniz fill'i kısa, alt köşe siyah | P036 | Uzatıldı |
| ΑΘΛΟΝ parlarken el üstünü örtüyor | P047 | 'ödül'de el kenara çekilir |

**Temiz bulunanlar:**
- Hale yok: baş arkasında daire ya da yastık yok; ışık hep yandan.
- Haç yok: pencerede kayıt yok.
- Darağacı, mezar taşı dizisi, sanduka ve yeşil örtü yok. Örtü turuncu.
- Zincir, halka ve bilek bandı yok (`noHemBand`, `noBelt`).
- Siyah uzuv yok: kuryenin eli kil, yeni lacivert-gri.
- P045'teki gölge açık toprak tonunda ve yarı saydam, koyu siluet değil.
- P050'de ölüm gösterilmiyor; yalnız pencerenin ışığı sönüyor.

## Ölçümler
- Kare başına çizim, mb=4: her planda 6 kare, sayfa içinde. Hepsi ≤ 1,2 sn.

  | Plan | sn |
  |---|---|
  | P036 | 0,12 |
  | P037 | 0,63 |
  | P038 | 0,88 |
  | P039 | 0,74 |
  | P040 | 0,64 |
  | P041 | 0,87 |
  | P042 | 0,91 |
  | P043 | 0,18 |
  | P044 | 0,20 |
  | P045 | 0,96 |
  | P046 | 0,17 |
  | P047 | 0,23 |
  | P048 | 0,20 |
  | P049 | 0,41 |
  | P050 | 0,21 |
  | P051 | 0,88 |
  | P052 | 0,16 |
  | P053 | 0,53 |
  | P054 | 0,28 |

- Oda sahnesi ilk ölçümde 1,06–1,38 sn çıktı. Aristoteles ve kâtipte `margin: 22` (varsayılan 34) ile ara katman alanı küçüldü; hiçbir şey kesilmiyor, karede bakıldı.
- Bitiş ekranı: "ekranda" 367,2'de, DUR − 20 = 366,2'nin içinde. P054'te ekran yazısı yok.

## Başkandan istekler ve açık sorular
1. **P045 = "C09 karesi":** SAHİP-2'nin P025 frizini görmeden çizdim. Kahramanların konumu ve giysisi P025 ile eşlenmeli. İstenirse frizi `S3`'ten SAHİP-2'nin çizimine bağlarım.
2. **P005, P035, P053 bölünmüş kare:** üç sahibin bölünmüş karesi aynı düzende olmalı (ayırma çizgisi, orta zemin rengi, figür boyu). Başkanın ortak bir `splitFrame` yardımcısı `ari.js`'e eklemesi önerilir.
3. **Motor (`figure.js`):** `lk.fem` kırmızı figürde ten için `sty.white`, saç bandı için `sty.red` kullanıyor. Kölelik karelerinde kil ten için `lk.skin` gibi bir seçenek önerilir; şimdilik `STY_KAD` ile aşıldı.
4. **Kör okuma önerisi:**
   - P040: dört figür kapıda; "kuyruk" okunuyor mu?
   - P045: duvardaki gölge figür.
   - P037: elde açık rulo + yazan el.
5. **P041 değişti:** sceneY'nin film kopyası artık `s3/vasiyet.js`'te. `ari.js`'teki `sceneY` yalnız kapı kareleri için kaldı.
6. Platon'un yazısı okunur harf değil, yazı izi; lekythosta küçük boyda Yunanca kaynağı bu projede yok.

## Tur 2: başkanın iki düzeltmesi (3 Aralık)
1. **P040 (durdurucu, simge).** Kapı aralığında yan yana ayakta bekleyen dört kişi "köle pazarı / satışa dizilmiş insanlar" okunabiliyordu. Şimdi üç kişi, üç ayrı iş:
   - eşikte alçak taburede oturan genç, kucağında sepet örer (eller gider gelir; örgü çapraz çizgiyle, halka tarama yok); 'üç'te başını kaldırıp odaya bakar;
   - Ambrakis 'hemen'de eşiğe bir adım atar (araclar/hareket); öne hafif eğik, kolları aşağıda;
   - geride yarı dönük biri: gövdesi dışarı, eli kapı kanadında, başı odaya döner; 'evlendiğinde' omzunun üstünden yeniden bakar.
   - Kimse cepheden dimdik ayakta değil; boylar, duruşlar ve derinlik ayrı.
   - Ten kil; zincir, halka ve bilek bandı yok.
   - Ara karede Ambrakis'in kolları açık avuçla öne, oturanın başının üstüne uzanıyordu ("sunan el"). Kollar indirildi; tam boyda yeniden bakıldı.
2. **P045.** SAHİP-2'nin P025 kurulumu `s3/siir.js`'e kopyalandı; s2 dosyası değiştirilmedi.
   - Kopyalananlar: friz zemini, aslan postlu Herakles, kayada oturan Akhilleus (Attika miğferi, kalkan), Boiotia kalkanlı Aias ve aralarında Hermias (`S2K.LK_HER`).
   - Aias 180 px sağa alındı; Hermias'ın ardında duvar resmine yer açıldı.
   - 'köleydi'de duvarda P019'un soluk resmi belirir: tezgâh, sikke yığını, sayan genç. Ten kil, saydam, ince okra pano çerçevesi var; siyah siluet yok. Sikke yığını yassı elips, halka tarama yok.
   - Değnek, sopa ve mızrak yok.
   - Kenar ışığı sağdan geliyor, hale yok.
   - Tam boyda bakıldı. Çerçeve ilk denemede Hermias'ın saçına değiyordu; resim ve çerçeve sağa alındı, yeniden bakıldı.
- **Ölçüm** (mb=4):

  | Plan | sn |
  |---|---|
  | P040 | 0,54 |
  | P045 | 0,99 |

- `iskelet_uret.py --denetle`: 54/54 plan, eksik yok.

## Tur 3: "kalça hizasında uzun yuvarlak nesne" (fallik) taraması (3 Aralık)
P036–P054'te elde ya da kucakta yatay rulo, sopa veya çubuk taşıyan her figür tarandı.

| Plan | Durum | Yapılan |
|---|---|---|
| P053 | **Bulgu:** sağdaki Aristoteles kapalı ruloyu (`rollHold`) yanda, kalça hizasında yatay tutuyordu | Rulo göğüs hizasında, kolun önünde eğik, üst ucu omza doğru (`chestRoll`, el IK ile göğüste). Tam boyda yeniden bakıldı (0,3 ve 0,9) |
| P052 | Gövde kadrajda yok, ama uzun yatay rulo iki el arasında bel hizası okunabilir | Rulo eğik (−0,2 → −0,28 rad), kâtip tarafı yukarıda; eller uçlarda eğimi izler; 'sayfa'da rulo yukarı çekilir. Yeniden bakıldı (0,3 ve 0,9) |
| P051 | Platon'un kucağındaki açık rulo dar, yatay bir şeritti (iki silindirli ince çubuk gibi) | Açık yaprak yükseltildi (54 px) ve izleyiciye eğik; sayfa okunuyor. Yeniden bakıldı |
| P038, P041 | Aristoteles ruloyu göğsünün önünde iki eliyle tutuyor (K3) | Temiz |
| P037 | Kapalı rulo masada yatıyor (elde değil), açılınca göğüs hizasında | Temiz |
| P043, P044, P047 | İnce kalem, yazı hizasında | Temiz |
| P039, P042, P040 | Kucakta tablet (yassı) ve sepet (yuvarlak) | Temiz |
| P045 | Sopa, mızrak ve değnek yok (Tur 2) | Temiz |
| P046, P049 | Rulolar masada ya da kuryenin elinde, gövde yok | Temiz |

- **Ölçüm** (mb=4):

  | Plan | sn |
  |---|---|
  | P053 | 0,44 |
  | P052 | 0,21 |
  | P051 | 0,53 |

- Önerim: `kanal/HASSASIYET.md`'deki Epiktetos K4 maddesine "elde ya da kucakta yatay kapalı rulo" da eklensin.

## Tur 4: Fable okuması ve yeni zaman çizelgesi (3 Aralık)
- **Zaman çizelgesi:** E02 çıktı, P037 filmde yok. `derleyici.js` olduğu gibi duruyor, film yüklemiyor. Planlar kelimeye bağlı olduğu için kendiliğinden kaydı.
  - Her planın yeni aralığı ölçüldü: P036 230,6–234,4 … P054 351,2–374,8.
  - `WD_EKSIK` boş, sayfa hatası yok, `iskelet_uret --denetle` temiz, `alt_bant` temiz.
  - Bitiş: 'ekranda' 355,9'da; DUR − 20 = 354,8. Son 20 sn'nin içinde.
- **Düzeltmeler** (hepsine tam boyda bakıldı):

| # | Plan | Yapılan |
|---|---|---|
| 1 (durdurucu) | P045 | Kalkandaki kiremit renkli hilal arması kaldırıldı; iç yüz düz koyu. Sorguçlar kırmızı değil, koyu (`STY_SIIR.red = #3A2418`). "Ay" okunmuyor |
| 2 | P047 | 'ödül' + 0,5 sn'den 'anlatacağız'a dek sütundan kopulur: kapıya yakın kare (`S3.kapiKare`), eşikteki azatlı genç (P041'in genci) geri bakar ve dışarı iki adım atar. 'anlatacağız'da yine sütun ve kalem. ΑΘΛΟΝ'un parlaması ilk 0,5 sn'de görünür |
| 2 | P049 | 'ödülün' + 0,45'ten + 2,0 sn'ye dek oda karesi: kâtip yazar, kapı kapalı. Sonra iki rulo; 'sayfa' olayı yerinde |
| 3 | P041 (Y) | Kapı `door()`'un kopyası `kapi()` oldu. Genç 'azat'ta eşikte geri bakar, sonra sokağın derinine iki adım atar: her adımda küçülür ve yükselir, yani uzaklaşır. Ardından kanat kapanmaya başlar (azat + 1,45). P042 yarı kapalı kanatla açılır, 'değil'de tam kapanır |
| 4 | P040 | Ambrakis'in adımı belirgin: avlunun derininden iki tam adım ('hemen' − 0,15 → + 1,25; ayaklar kalkar), gövde öne eğilir |
| 5 | P053 | Sol yarıda Sokrates'in yanında, alçak kaide üstünde Platon'un açık rulosu ve kamış kalemi (Sokrates'in elinde değil). Sağ yarıda Aristoteles'in elinde vasiyet rulosu, göğüs hizasında, eğik, kırmızı mühürlü |

- **Yan hata (yakalandı, düzeltildi):** Yeni `kapi()`'de `closeT = Infinity` iken kanat genişliği NaN oluyordu. Bu yüzden P038, P039 ve P049'un oda karesinde kapı açık görünüyordu. `isFinite` denetimi eklendi; P038 ve P049 karelerine yeniden bakıldı, kapı kapalı.
- **Kare süresi** (mb=4): en ağır P045 0,85 sn, P038 0,83 sn; hepsi ≤ 1,2.
