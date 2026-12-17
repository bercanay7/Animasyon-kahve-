# Odysseia: kapak adayları (17 Aralık 2026, ilk tur; motor çizimi)

Çizim: `kapak.html?k=A|A0|B|D|E|F` (motor kitaplıklarıyla, 1920×1080), çıktı `node cek.js` → `kapak_*.jpg` (1280×720, < 0,2 MB). Hepsi yan yana `tum.jpg`; 168×94 küçük boy `onizleme_168.jpg`.
Düzen `kanal/KAPAK_SISTEMI.md`: yazı solda ve üstte, Bebas fildişi, tek vurgu kelimesi görüntüdeki tek parlak nesnenin renginde, figür sağda, sağ alt köşe boş. Başlık: "Odysseus 12 Gemiyle Gitti. Neden Tek Döndü?"

| | Yazı (vurgu) | Vaat | Görüntü | Tek parlak nesne | Kancada karşılığı |
|---|---|---|---|---|---|
| **A** | ADIM **KİMSE** | hile: adını saklayan adam | karanlık mağara, uyuklayan dev, küçük adam kazıkla | kor uç | yok (kanca K-B′ sayaçla açılıyor): seçilirse ilk kareye ≤ 1 sn kor uç eklenir |
| **A0** | ADIM **KİMSE** (altın) | A'nın sıcak odaksız eşi (K4 sınaması) | aynı, kazık soğuk | yok | aynı |
| **B** | KİM **ÖDEDİ?** | bedel | ufukta batan güneş, önde boş kürek sıraları | güneş | 5. cümle ve boş kürek planı |
| **D** | **ADINI** BAĞIRDI | neden: haykırış | pruvada bağıran adam, belinden çeken tayfa, kayanın ardında kör dev | yok (vurgu altın) | 3. cümle "Bir cümle yüzünden." ve haykırış planı |
| **E** | 12 GEMİ. **1 ADAM.** | sayım | sönmüş on iki gemi izi, kıyıda tek adam, güneş | güneş | ilk iki cümle ve sayaç: birebir |
| **F** | KÖR ETTİ. **YETMEDİ.** | çelişki: zafer yetmedi | kör dev iki eliyle kaya kaldırmış, uzaklaşan gemi | güneş (küçük) | haykırış ve dev planı |

- **C (otorite yüzü, kamu malı vazo):** yapılmadı. Aday kaynak Eleusis amforası (Polyphemos'un kör edilişi) ya da Lakonia kyliksi; müze fotoğrafının lisansı `lisans-kontrol` ile bakılmadan indirilmez. Sıradaki tur.

## Tarama (tam boyda ve 168 px'te baktım)
| Kapak | Simge | Yazı | Küçük boy |
|---|---|---|---|
| A / A0 | ilk çizimde adamın kolları dümdüz öndeydi (selam); kazığı kavrar hâle getirildi. Kazık göze değmiyor. Dev ilk çizimde ayakta ve gözü açıktı; gözü kapalı, başı göğsünde | "ADIM KİMSE": tuzak yok | iki kelime ve kor okunuyor; dev sağ altta kesik, süre rozetine yakın |
| B | ilk animatikteki T biçimli oturaklar (haç sırası) yok; tahtalar direksiz | "KİM ÖDEDİ?": tuzak yok | yazı ve güneş okunuyor; borda soyut bir bant, "boş kürek" küçük boyda okunmuyor |
| D | çeken adamın kolları bükük, paralel uzanan kol yok. Kaptanın havadaki kolu yumruk: tek başına yumruk selamı okunabilir, zayıf nokta | "ADINI BAĞIRDI": tuzak yok | yazı yelkenin üstünde; yelken koyulaştırıldı, okunuyor ama kalabalık |
| E | ilk çizimde güneş başın tam arkasındaydı (hale); güneş ufka, figürden uzağa alındı | rakamla "12" ve "1": tuzak yok | en temiz küçük boy; sönmüş gemi izleri 168 px'te kayboluyor |
| F | ilk çizimde kaya elden kopuktu ve iki kol göğe açıktı (dua); kaya ellere oturtuldu. İlk yazı "HEPSİ OLDU" vaaz tonunda bulundu, değişti | "KÖR ETTİ. YETMEDİ.": tuzak yok; şiddet sözle, görüntüde yara yok | yazı ve dev okunuyor |

## Kendi sıram
1. **E** (başlık ve kancayla birebir, en temiz küçük boy; zayıflığı: başlığı tekrar ediyor, kapak yazısı başlığı tekrarlamaz tavsiyesine aykırı).
2. **F** (eylem ve çelişki, cevabı saklıyor; test gözlemi "eylem ya da bedel söyleyen yazı" ile uyumlu).
3. **A** (en güçlü tek odak; zayıflığı: kancada karşılığı yok).
- D'nin görüntüsü en çok şey anlatıyor ama küçük boyda kalabalık; B'nin görüntüsü küçük boyda soyut.
- Bunlar motor çizimi ilk tur; seçilenler Banana levhası ve yakın kadrajla yeniden yapılır (kota ~22 Aralık). Test seti (`araclar/kapak/odak.py`, `rakip_akis.py`) koşulmadı.

## İkinci tur (17 Aralık; merkezin okumasından sonra): A+, F+, D+
Merkezin elemesi: A0 (A'nın zayıfı), E (başlığı tekrar ediyor; baş eğik yalnız figür yas), B (küçük boyda soyut), D (kavga pozu). Kalan üçü levha arka planla yeniden çizildi (Banana kotası kilitli olduğu için **eldeki levhalarla**: A+ L4 mağara, F+ ve D+ L6 kıyı; yeni levha üretilmedi).
Dosyalar: `kapak_A2.jpg`, `kapak_F2.jpg`, `kapak_D2.jpg`; yan yana `tum2.jpg`; 168 px `onizleme2_168.jpg`.

| | Yazı | Değişen | Kalan kusur |
|---|---|---|---|
| **A+** | ADIM **KİMSE** | L4 mağarası; dev irkilmiş, başı kalkık, ağzı açık, alnında tek açık göz; adam büyüdü ve kazığı kavrıyor | akışta koyu ve düşük kontrast (aşağıda); tek göz küçük boyda "göz" olarak seçilmiyor |
| **F+** | KÖR ETTİ. **YETMEDİ.** | dev çok daha büyük, kaya iki elde ve ele değiyor; geminin yelkeni sarı = vurgu rengi; pruvada bağıran adam | pruvadaki adam 168 px'te nokta; kör göz okunmuyor |
| **D+** | KURTULDU. **SUSMADI.** | haykıran adamın yakın planı, arkadan bileğini kavrayan kol, uzakta kıyıda dev | **en zayıfı:** kavrayan kol sopa gibi, ağız yeterince açık değil, dev insan boyunda. Fikir doğru, çizim motorun figürüyle yakın planda yetmiyor; ayrı çizim ister |

- **Yazı taraması:** merkezin önerdiği "SUSAMADI" iki okunuyor (susmak / susamak: "susamadı" = "canı su istemedi"); kullanılmadı. "KURTULDU. SUSMADI." tek anlamlı. D+ çizilirken iki simge yakalandı: el başın arkasında = asker selamı; öne-yukarı düz kol = selam. İkisi de kaldırıldı.
- **Odak (`araclar/kapak/odak.py`):** A+ 3 tepe, birincisi x %24 y %38 (yazı), 2./1. 0,70; F+ 6 tepe, birincisi x %73 y %67 (dev), 0,81; D+ 4 tepe, 2./1. 0,96 (iki tepe eşit). Hiçbiri tek odak değil; A+ en yakını ama birinci tepe kor değil, yazı.
- **Rakip akış (`rakip_akis.py`, "odysseus hikayesi", 8 rakip; çıktılar depoya konmadı, başkalarının kapakları):**
  - A+: parlaklık 20 (rakip medyan 33), kontrast 14 (25), doygunluk %71 (%32); ortalama renge en yakın rakip 29 birim (30 altı "ayrışmıyor"). Koyu ama akışta sönük kalıyor.
  - F+ ve D+: baskın ton turuncu, aynı tonda 3 rakip; en yakın rakip 40 ve 38 birim.
  - Rakiplerin ortak yanı: büyük gerçekçi yüz ve kapakta "ODYSSEUS" adı. Bizimkilerde ad yok (başlıkta var), yüz küçük.
- **Sıram:** F+, A+, D+. A+ için bir sonraki adım koru büyütüp zemini açmak (kontrast); D+ için ayrı yakın plan çizimi. Üçü de hâlâ motor çizimi; Banana levhası kota açılınca.

## İkinci tur, rötuş (17 Aralık; merkezin kararı: F+ birinci, A+ ikinci, D+ üretimdeki haykırış planından alınacak)
- **F+:** zemin düzleştirildi (levha çıktı); bağıran adam sarı yelkenin önünde siluet; devin alnındaki tek göz koyu çukur, üstünde verev koyu kırmızı yarık ve yanağa inen iki iz (üslupla, gerçekçi yara yok; bedelin kendisi olduğu için bilerek). Odak 6 → 5 tepe, 2./1. 0,91: hâlâ tek odak değil (dev ile yazı eşit). Parlaklık %35, kontrast %17.
- **A+:** mağara bir kademe açıldı, kor büyütüldü, kazık koyulaştırıldı. Parlaklık %20 → %30 (rakip medyanı %33), kontrast %14 → %17 (rakip %25). Odak 3 tepe, 2./1. 0,70 → 0,60. Kontrast hâlâ rakiplerin altında.
- **D+:** dokunulmadı; K3'te haykırış planı ayrı çizilince o plandan kare alınır.
- **C (otorite yüzü):** lisans araştırması ayrı not olarak eklenecek; lisans netleşmeden görsel indirilmez.

## Üçüncü tur (17 Aralık): D+ ve C, haykırış yakın planı çiziminden
Yeni çizim `seri-2/motor/lib/haykir.js` (`dzHaykir`, `hyBas`): motorun iskelet figürü yakın planda yetmediği için baş, gövde, kol ve eller elle çizildi; teknik aynı (siyah figür, kil kazıma, rezerve kenar). Filmdeki doruk planı ve iki kapak aynı çizimden.
- **D+ `kapak_D2.jpg`:** "KURTULDU. **SUSMADI.**" Sağda bağıran kaptan (baş geride, ağız açık, açık el ağzın yanında siper), arkasında yüzü görünen tayfa iki eliyle omzuna ve koluna yapışmış. Odak 5 tepe, ilki yazıda, 2./1. 0,92.
- **C `kapak_C.jpg`:** "BİR **CÜMLE.** 12 GEMİ." Büyük piloslu profil kadrajın sağ yarısında, arkasında kor. **Bu "otorite yüzü"nün bizim üsluptaki karşılığıdır, gerçek portre testi değildir** (merkezin notu); lisanslı görsel kullanılmadı (`C_lisans.md`). Odak 3 tepe, ilki yüzde (x %65 y %47), 2./1. 0,88; süre rozeti bölgesine pay %8 (gövde sağ alta taşıyor).
- Dört aday yan yana `tum3.jpg`; 168 px `onizleme3_168.jpg`.
- **Tarama:** açık el yüzün yanında, ağza dönük (şakakta ya da öne uzanmış değil); ilk çizimde el bilekten kopuktu ve kalkık avuç okunuyordu, bileğe oturtulup yüze yatırıldı. Kavrayan eller omuzda ve kolda (boğazda değil). C'de başın ardındaki kor disk değil, kenarsız ışık; başı tam çevrelemiyor (hale okuması için küçük boyda ayrıca bakılmalı). "BİR CÜMLE. 12 GEMİ.": tuzak yok; "12 gemi" başlıkla ortak, "bir cümle" kancayla.
- **Sıram:** F+, D+, A+, C. D+ artık kullanıcının "en güçlü an"ını taşıyan aday.

## Dördüncü tur (17 Aralık; Neon'un haykırış okumasından sonra)
Merkezin sırası: F+, C, D+; A+ elendi.
- **Hassasiyet bulgusu (Neon, merkez karede doğruladı):** ağzın yanında siper olan açık el, küçük ekranda "elini yanağa/kulağa götürmüş sakallı, başlıklı adam" okundu (dua, tekbir jesti çağrışımı). `kanal/HASSASIYET.md`'ye eklenmeli (merkez): **başlıklı ve sakallı profilde yanağa ya da kulağa giden açık el**.
- **Çözüm (`haykir.js` v2):** el siperi tümüyle kalktı. Kaptan ön eliyle küpeşteye tutunup dışarı uzanıyor; ağız hep açık; tayfa geriye yaslanmış, iki eli kaptanın geriye uzanan kolunda (bilek ve dirsek), kollar gergin. Başka kol yok.
- **D+ `kapak_D2.jpg`** yeni çizimle. **C `kapak_C.jpg` → C2:** haykıran profil (ağız açık, baş geride); gövde süre rozeti bölgesinden çekildi.
- Yan yana `tum4.jpg` (F+, C2, D+); 168 px `onizleme4_168.jpg`.
- **Rötuş (Neon ikinci okuma):** ağız "küçük çentik" okunuyordu: `hyBas` v3'te alt çene sakalla birlikte menteşeden aşağı dönüyor, ağız boşluğu açık renkli büyük bir V (C2'de koyu zeminde de seçiliyor). D+'da tayfanın kolları dirsekten kırıldı, eller bileği ve dirseği sarıyor (üç paralel çubuk "kürek/sopa" okunuyordu). `tum4.jpg` ve `onizleme4_168.jpg` yenilendi.
- **Ağız v4 (merkezin okuması):** menteşeli çene levhası ve açık dolgu "maske / kukla çenesi" okundu. Baş artık tek dış hat: ağız siluetten oyulan V, boşluktan zemin görünüyor; dolgu ve iç kenar yok. C2'de kor ağzın önüne alındı ki V'nin içi ışıkla dolsun.

## Beşinci tur (17 Aralık; merkezin kapak deposu testleri)
- **Gri ton testi:** vurgu kelimesi renkle ayrışıyor, parlaklıkla ayrışmıyordu. Vurgu parlak sarıya (`#FFDD5A` / `#FFD45A`, parlaklık ~215/255), öteki satır kısık fildişine (`#B7AA92`, ~170/255) alındı: gri tonda fark ~45 birim. Sapma: kapak sisteminin fildişisi `#F3EAD7`; bu üç kapakta bilerek kısıldı (vurgu parlaklıkla da öne çıksın).
- **C2 yazısı:** "BİR CÜMLE. 12 GEMİ." başlıktaki "12 gemi"yi yineliyordu → **"BİR CÜMLE YETTİ."** (vurgu CÜMLE). Merkezin önerdiği "ON YIL"ı almadım: filmde "on yıl" denmiyor (yedi yıl ve sekizinci yıl geçiyor), kapak filmde karşılığı olmayan sayı vermesin. Kalıp, Dorian'da kazanan "BİRKAÇ CÜMLE YETTİ" (%59) ile aynı aileden. Tarama: tuzak yok.
- Dosyalar: `tum5.jpg` (F+, C2, D+), `onizleme5_168.jpg`.
