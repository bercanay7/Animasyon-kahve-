# Dune Mesihi: gövde raporu (set sahibi, 3 Aralık)

Render yapılmadı (ses yok). Ortak dosyalar (`PLANLAR.md`, `timeline.js`) değiştirilmedi. Commit yok.

## Kurulum
| Dosya | Ne |
|---|---|
| `film.html` | `ran/film.html` düzeni: `lib/ink.bundle.js` → `../araclar/hareket/hareket.js` → `lib/dune_cizim.js` → `lib/dune_ek.js` → `./timeline.js` → `lib/film.js` → `lib/sahneler.js` → `lib/main.js` |
| `lib/ink.bundle.js`, `lib/film.js` | `kapi/lib`'den, değişmedi (`Wd` normalizasyonu Ran'daki gibi: küçük harf, Türkçe; `timeline.js` WORDS ile uyumlu, "kelime yok" uyarısı çıkmadı) |
| `lib/dune_cizim.js` | `kapi/lib`'den. Eklenenler: arka kol ve bacak gövdeyle aynı koyulukta (merkez K3 notu); `etek` (uzun elbise), `sac: 'uzun'` (açık, dalgalı, alnı örtmez), `bas: 'yuvarlak'` + `sakal` (Stilgar), Stilgar `egik` (efendim'de baş eğilir) |
| `lib/dune_ek.js` | yeni ilkeller: basamaklı alçak saray (dar yarık pencereli, kubbesiz), ev, kapı (altından ışık), masa, kitap, sayfa, el, gezegen, sepet beşik + kundaklar (yukarıdan), kın, okunmaz satırlar, satranç, piyon |
| `lib/sahneler.js` | 44 plan, `PLANLAR.md` ile aynı numara ve bağlar |
| `lib/main.js` | Ran'ınki + `window.OLC` (kare başı ölçüm) ve `PLANLAR()` |
| `fonts.css`, `fonts/` | Bebas + Cormorant (500, 600, italik 500) |
| `tools/kare.js` | `ozet` (her planın ortası → `kurgu/kareler/Pxx.jpg`, 960×540), `donma`, `tek`, `coklu` |
| `tools/ozet_yap.py` | `kurgu/ozet.png` kontak sayfası (plan no, bağ, ölçek) |

## Çıktılar
- `kurgu/ozet.png`: 44 planın orta karesi yan yana.
- `kurgu/kareler/P01.jpg` … `P44.jpg`.
- `kurgu/planlar_olcum.json`: kare başı ölçüm.
- `kurgu/donma.json`: donma ölçümü.

## Ölçümler
- Kare başı çizim (2D) medyan 22,8 ms, en çok 80 ms. Birleştirme (WebGL, SwiftShader) medyan 571 ms, en çok 748 ms.
- 351,6 sn × 30 fps ≈ 10.550 kare. Tek işçiyle ~1,8 sa; 4 işçiyle ~30–40 dk (tahmin, ölçülmedi).
- **Donma:** her plan 1 sn arayla örneklendi. Ölçüt: 240×135 küçültmede bir önceki örnekle değişen piksel oranı > %0,2 ya da yerel fark > 40. 5 sn'yi aşan eylemsiz aralık çıkmadı.
  - En uzunlar: P44 4,0 sn (bitiş ekranı; figür söndükten sonra yalnız kum akışı ve yavaş yaklaşma), P24/P27/P39/P40 1,0 sn.
  - Diğer bütün planlarda durgun aralık 0.
  - Kamera yaklaşması da değişim sayılıyor; bu ölçüt "ekranda bir şey hareket ediyor" demek, "olay oluyor" demek değil.

## Plan notları (PLANLAR.md'den sapmalar; başkanın onayına)
- **P04:** sayfadaki yol figürün önünden yerde sağa gider ve ikiye ayrılır. Planda yol başın üstünden yukarı doğru ayrılıyordu; başın üstünde "V" hale ya da boynuz gibi okunuyordu.
- **P15:** mavi yollar figürden değil, figürün sağındaki kumdan çıkıp ufka yayılıyor. Figürden ışınsal çıkan yollar "nur" okunuyordu.
- **P31 / P35:** "iki kundak" yukarıdan görülen yuvarlak örgü sepette, farklı açılarda yatan iki sarılı bohça. Başlar açık tonlu, yüz yok; nefesle kabarıyorlar. Ayrıntı aşağıda.
- **P35:** kın bebeklerin üstünde değil, sepetin yanında yerde duruyor. Kın kabzasız (haç okunmasın).
- **P34:** kafes gölgesi evin duvarına düşüyor. Yalnız dikey parmaklık ve üst/alt ray var; Paul'den uzakta, onu içine almıyor.
- **P08:** pencere geniş; imparatoriçe pencerenin önünde değil, yanında duruyor (koyu giysi + açık dikey şerit haç okunmasın).
- **P20:** kupa mat kil, ayaksız, parıltısız. El yandan geliyor: geniş yen, aralıklı kısa parmaklar. Ayrıntı aşağıda.
- **P21 / P31:** görüdeki kız aynı mavi kontur: baş, A biçimli elbise, iki kısa bacak.
- **P07, P25:** ölçek ve öne çıkma yalnız boy ve konumla. Soluklaştırılmış figür iskelet gibi okunuyordu.
- **P02, P18:** kuşbakışı figür omuz ovali + baş. Geçidin iki yanı kadraj dışına taşan uzun kaya sırtları. İlk denemedeki kapalı oval çift kahve çekirdeği / cinsel biçim, üst üste iki oval de "8" gibi okunuyordu.
- **P17:** ad sürekli dalga çizgisi değil, kopuk harf halkaları. Dalga yılan/solucan gibi okunuyordu; solucan hiç görünmeyecek.
- **P24:** "patlama"da 0,25 sn'de kâğıt beyazına çıkan tek flaş var, 2 sn'de iniyor. Işığa duyarlılık için tek ve yumuşak tuttum.

## Kendi hassasiyet taramam (tam boy, `kanal/HASSASIYET.md` listesi)
Yakalayıp düzelttiklerim:
1. **P17:** dalga biçimli "ad" yılan/solucan gibi okunuyordu; kopuk harf halkasına çevrildi.
2. **P02, P18:** kapalı oval çift (kahve çekirdeği / cinsel biçim, "8"); kadraj dışına taşan sırtlara çevrildi.
3. **P04:** başın üstünde "V" (hale, boynuz); yol yere alındı.
4. **P15:** figürden ışınsal mavi yollar (nur); kaynak yere ve figürden uzağa alındı.
5. **P20:** yukarıdan sarkan tek parça koyu el, parmak gibi okunuyordu (fallik). Yandan gelen, aralıklı parmaklı ele çevrildi. Tane düzensiz ve küçük; damla biçimi yok, kırmızı yok.
6. **P31 / P35:** üç ara deneme atıldı:
   - yandan görülen sepet: kayık, tabut, sanduka;
   - yatan iki bohça: sedye;
   - iki koyu baş + kavisli kenar: gülen yüz;
   - elips sepet içinde iki koyu baş: iki göz.
   Son hâl: yuvarlak sepet yukarıdan, başlar açık tonlu, bohçalar farklı açılarda.
7. **P31 (görüdeki kız):** üstü yuvarlak dikdörtgen kontur kemer ya da mezar taşı okunuyordu; insan konturuna çevrildi.
8. **P09:** gezegenler iki yayla çizilince göz biçimi oluyordu; tam daire yapıldı, tek kontur, halka tarama yok.
9. **P34:** kafes Paul'ün üstüne biniyordu ("tutsak Paul"); duvara ve uzağa alındı.
10. **P05, P06, P25:** figürler aynı boyda tek sıra hâlinde saf okunabiliyordu. Boy, derinlik ve yön karıştırıldı; hepsi dik, eğilen yok.
11. **P16, P23, P29, P30, P34:** ev ve saray duvarları gökle üst üste binip simsiyah blok oluyordu; önce gök siliniyor, sonra açık taş tonu ve taş sıraları çiziliyor.
12. **P07:** soluk Stilgar iskelet ya da zombi gibiydi; tam koyuluk.

Özel bakılanlar (görevdeki liste):
- **P06:** saray düz, basamaklı, kubbesiz; kalabalık dik ve dağınık; "mesih"te yalnız kollar hafifçe kımıldıyor (secde, el kaldırma yok).
- **P09:** sancak ve hilal yok; gezegenler tam daire; yürüyenler dağınık sütunlar.
- **P13:** yalnız nokta (delik) ışıklar; simge, haç ya da yıldız biçimi yok.
- **P16:** gölge ve iz koyu mürekkep, mavi değil; "hayaletinin"de uzuyor; kapı içeriden aydınlık.
- **P20:** kan okunmuyor (tane küçük ve gri, damla biçimi yok).
- **P24:** yara yok, silah biçimi yok; yalnız beyaz ışık ve kararma.
- **P26:** figür ayakta, zemine basıyor, üstünde hiçbir şey yok (ölü ya da asılı okunmuyor); rüzgâr ayaklarına kum taşıyor.
- **P31:** yukarıdaki son hâl.
- **P39:** el gölgesi yumuşak, parmak biçimi seçilmiyor; piyon kısa ve geniş tabanlı.

## Açık riskler
1. **P31/P35'in son hâli** de küçük boyda "iki ayakkabı tabanı" gibi okunabilir. Bir göz daha bakmalı (Fable).
2. **P21/P32:** kafatası içindeki açık oval K kapağıyla aynı dil; "açık kafatası" okuması tamamen sıfır değil (K3 Tur 2'de not edilmişti).
3. **P15:** yerden bir noktadan çıkan mavi yelpaze, figürden uzakta da olsa küçük boyda "ışın" gibi okunabilir.
4. **P42:** büyük ayak izi küçük boyda biçimsiz bir leke ya da el izi gibi.
5. **P43:** iki açık yol küçük boyda "V" ya da kuş gibi; perspektif zayıf.
6. **P44:** bitiş ekranı öğelerinin yeri (sol üst, sağ) boş bırakıldı; son 20 sn'nin tarifi son kareden yapılmalı.
7. **Görünürlük:** bazı sözcüğe bağlı eylemler (P21'de kız, P23'te ışıklı pencere, P30'da ışığın sönmesi) orta karede görünmüyor, çünkü sözcük planın ikinci yarısında. Ses gelince `timeline.js` yenilenir, planlar kendiliğinden kayar.
8. **Ölçek kuralı** `PLANLAR.md`'ye uyuyor. P31 ve P35 aynı çerçeveyi kullanıyor (ikisi de A, ardışık değil); tekrar gibi görünebilir.
9. **Figürler kaba:** Stilgar'ın başı ve sakalı küçük boyda belirsiz; Chani'nin saçı bazı açılarda pelerin gibi.
10. **P24 flaşı:** tek ve yumuşak; ışığa duyarlılık açısından yine de kontrol edilmeli.

## Tur 2 (başkanın bakışı, 3 Aralık)
Sapmaların hepsi kabul edildi (P04, P15, P31/P35 sepet, P34, P08, P17). Bu turda değişenler:

1. **P21 / P32 (engelleyiciydi):** görü artık başın içinde değil.
   - Paul'ün koyu başı ¾ olarak kadrajın solunda, sağa bakıyor.
   - Görü önündeki karanlıkta, mürekkep yıkamasıyla açılan yumuşak kenarlı ayrı bir pencerede (`goruPencere`). Pencere göz hizasının altında ve yanında; başa değmiyor, başın üstünde ışık yok.
   - Zemin orta koyu, başın silueti seçiliyor.
   - P21: pencerede mavi tek kız beliriyor ("görüsü"nden "kız"a kadar).
   - P32: mavi çizgiler titreyip sönüyor, sonra pencere kararıyor.
   - Kapak K'nin kafatası ovaline dokunulmadı.
2. **P31:** yukarıdan sepet kaldırıldı. Yan görünüş:
   - alçak, uzun, düz kenarlı beşik (`DE.besikYan`), iki ucu biraz yüksek, kısa ayaklı, dikme çubuklu;
   - içteki iki küçük koyu yuvarlak kütle ve battaniye kabarıklığı yalnız üst kenardan görünüyor (yüz yok, açık ton baş yok), nefesle hafifçe kalkıp iniyor;
   - kamera yakın (A); görüdeki mavi kız yanında.
3. **P35:** ayrı kompozisyon. Kamera yerde, önde büyük kın (kalın, hafif eğri, uç kapaklı, iki paralel bant, kabzasız). "babasının"da kadraja kayıyor. Beşik arkada soluk ve ıslak (flu).
4. **P17:** harfe benzeyen halkalar kaldırıldı. Yerine tek düzensiz uzun eğri, üstünde tek ilmek (düğüm) ve iki kısa kopuk kanca var. Yinelenen dalga ya da harf dizisi yok.
5. **P42:** açık bir insan ayak izi: topuk, daralan orta, geniş taban ve beş küçük parmak izi. Mürekkep, mavi değil. "başkasına"da yanına ikinci (sol) iz geliyor.
6. **P43:** üç deneme yaptım.
   - Tek gövdeden ayrılan iki kol "Y", balina kuyruğu ya da gülümseme gibi okundu.
   - İki yanda sivrilen kıvrık kollar boynuz ya da diş gibi okundu.
   - Son hâl: ayrım noktası kameranın arkasında. Kamera iki yolun arasındaki kumda, alçakta. İki yol iki yanda, uçları sivrilmeden ufka gidiyor; küçük boyda iki yol / şerit okunuyor.
7. **Eylem anı kareleri:** `kareler/P21_b.jpg` (kız tamamlanmış), `P23_b.jpg` (mavi kontur ev + yanan pencere), `P30_b.jpg` (kapının altındaki ışık sönmüş).
   - Kurgu özeti (`ozet.png`) yalnız 44 orta kareyi gösteriyor; `_b` kareleri ayrı dosyalarda.

**Donma (yeniden):** 5 sn'yi aşan durgun aralık yok. En uzunu yine P44 (4,0 sn).

**Tur 2'de açık kalanlar:**
- P31'in yan beşiği küçük boyda çit, sıra ya da sehpa gibi okunabilir; üstteki iki kütle "taş" gibi.
- P35'te kın küçük boyda kütük ya da sopa gibi okunabilir.
- P21/P32'deki parlak pencere, başın yanında bir "düşünce balonu" gibi okunabilir. Hale okumasını kaldırdığını düşünüyorum, ama Fable gözüyle bakılmalı.
- P17'deki ilmekli eğri imza ya da kurdele gibi; harf çağrışımı görmedim.

## Tur 3 (başkanın bakışı, 3 Aralık; P21/P32 kabul edildi)
1. **P35 (engelleyiciydi):** kın tamamen kaldırıldı; yerdeki uzun, koyu, sivrilen biçim yılan ya da solucan okunuyordu.
   - Yeni P35 (A ölçek): beşiğin üst kenarına yakın plan.
   - Paul'ün büyük koyu eli (`DE.elKenar`): yen sol üstten çapraz iniyor, elin sırtı kenarın üstünde yassı (avuç aşağı). Dört ayrık parmak kenarın önünden sarkıyor, başparmak kısa. Dua ya da kutsama pozu yok.
   - Arkada iki battaniye kabarığı.
   - "babasının"da parmaklar kısalıp içe kıvrılıyor: el kenarı hafifçe kavrıyor.
2. **P31:** beşik tek parça, düz yan panelli, alçak ahşap (`DE.besikYan`). Parmaklık ve dikme yok; yalnız iki yatay doku çizgisi ve kısa ayaklar var.
   - Bebekler, üst kenardan taşan iki yumuşak battaniye kabarığı (`DE.kabarik`): açık-orta ton, üç kıvrım çizgisi, sert kontur yok, aralarında küçük boşluk. Nefesle hafifçe kabarıyorlar.
   - Mavi kız yanda kaldı.
3. Kareler ve `ozet.png` yenilendi. Tam boyda ve 168×94'te baktım:
   - P35 küçük boyda "kenarı tutan el" okunuyor;
   - P31 "beşik ve iki battaniye" okunuyor;
   - çit, kafes, taş, yılan okuması görmedim.

**Tur 3'te açık kalanlar:**
- P35'in kavrama hareketi küçük, yalnız parmak boyu değişiyor; sözcüğe bağlı eylem ince.
- Mavi kız çizilirken (baş, sonra gövde) bir an soru işareti gibi duruyor. Tamamlanınca insan konturu.

## Tur 4 (merkezin simge taraması, 3 Aralık)
1. **P17 (durdurucuydu):** kumdaki "ad" ve bütün çizgi, halka ve kıvrımlar kaldırıldı. Yeni plan (A ölçek kaldı):
   - Yakın kum yüzeyine düşen tek insan gölgesi: iki ayrı bacak, gövdeye bitişik kollar, omuz, baş.
   - Gölge yatay, soluk (yoğunluk .32), yumuşak kenarlı. Alçak güneşte olduğu gibi uzun ve ince (eni boyunun .62 katı), baş gölgede uzamış.
   - Oran sabit; "büyümüştü"ye kadar boyu 1100 → 4200 px uzuyor ve kadrajı dolduruyor (orta karede iki bacak bandı).
   - Ara denemede sivri koni + top biçimi anahtar ya da fallik gibi okunduğu için atıldı.
2. **P31 (durdurucuydu):** uzun kasa kalktı. Yerine iki AYRI küçük beşik yan yana (`DE.besikKucuk`):
   - kısa, derin; üst kenar kavisli (iki ucu yüksek), alt köşeler yuvarlak;
   - altında sallanma kızağı, hafifçe sallanıyor;
   - içinde birer pürüzsüz battaniye kabarığı; aralarında belirgin boşluk.
   - Mavi kız sağdakinin yanında.
   - Ara denemede yarım küre gövde kâse gibi okunduğu için kutuya çevrildi.
3. **P35:** öndeki beşik kenarı kavisli (yay çiziyor, uzun düz kasa değil). El bu kenarda duruyor; arkada ikinci küçük beşik (aynı biçim) var.
4. **P43:** şerit ve bant kaldırıldı. Kameranın önünden iki ayak izi sırası (P42'deki iz biçimi, küçük, sol-sağ dönüşümlü) iki yöne ayrılıp ufka gidiyor.
   - İzler yay uzunluğuna göre aralıklı. Ara denemede üst üste binen izler zincir ya da dokunaç gibi okunuyordu.
   - Kalan risk: iki iz sırası aşağıdan yukarı açıldığı için küçük boyda yine geniş bir "V" çiziyor, ama kesik ve ince.
5. Kurgu özeti ve kareler yenilendi. Donma yeniden ölçüldü: 5 sn'yi aşan aralık yok, en uzun P44 4,0 sn.

**Tur 4'te açık kalanlar:**
- P17'deki yatay insan gölgesi, ilk saniyelerde küçükken "yerde yatan beden" gibi okunabilir (Stanford listesi). Soluk ton, yumuşak kenar ve uzun oran bunu azaltıyor ama sıfırlamıyor. Başkan bakmalı; gerekirse gölge kadraja ayak ucundan girsin ve baş hiç görünmesin.
- P43'te geniş "V" (yukarıda).

## Son okuma düzeltmeleri (Fable izleyici sentezi + başkanın doğrulaması, 3 Aralık)
Yalnız `lib/sahneler.js`, `lib/dune_ek.js`, `lib/dune_cizim.js` (yalnız seçenek ekleri: `sac: 'topuz'`, `etekTon`) değişti. `tools/kare.js`'e `PLAN=` süzgeci eklendi.

| Plan | Aralık (sn, güncel timeline) | Parça (CHUNK 24) | Ne değişti |
|---|---|---|---|
| P03 | 11,96–18,90 | 0 | Kitap kameraya yaklaşıyor (z 1→1,35). "romanı"da kapak sırttan dönerek açılıyor (kapak üç katmanı da örtüyor). İçeride okunmaz satırlar ve kumul çizimi var. Not büyüdü (52 px). |
| P04 | 18,90–29,76 | 0–1 | Sayfadaki Paul "soruya"ya kadar yürüyor; yol "soruya"da geniş açıyla, açıkça ikiye ayrılıyor. El kaldırıldı (pençe/kukla okunuyordu, S12); sayfa kendiliğinden çevriliyor. |
| P08 | 58,21–68,24 | 2 | **E3:** imparatoriçede topuz, görünür boyun, bel, gövdeden ayrı kollar, bilek üstünde biten bir ton açık etek (kenar çizgili). Siyah sütun okuması kalktı. |
| P09 | 68,24–76,01 | 2–3 | Gezegen kararması bütün diske eşit opaklık; kenardan dolmuyor, hilal evresi yok. |
| P16 | 128,66–138,95 | 5 | **E1:** kapı figürden ~%40 yüksek (lento başın çok üstünde). Paul kapının dışında, sağ yanında başlıyor. |
| P17 | 138,95–146,02 | 5–6 | Solda Paul'ün bacakları ve ayakları (ayakta); gölge ayaklardan kumda sağa uzuyor, baş yuvarlak; "büyümüştü"de kadrajı dolduruyor. |
| P21 | 174,14–180,91 | 7 | Mavi kızın kısa kolları ve saç çizgisi var (piktogram/piyon okunmasın). |
| P23 | 185,75–195,00 | 7–8 | Mavi kontur gerçek evin dış hattıyla aynı dikdörtgen, köşeli, üç ayrı kenar; kemer yok. |
| P25 | 203,72–211,22 | 8 | Körlük: ~1 sn neredeyse karanlık (fade .94), sonra Paul'ün silueti ve kör askerler soluk geri geliyor (fade .28). |
| P31 | 250,45–258,79 | 10 | Battaniyenin ucunda yarı kenar arkasında küçük yuvarlak baş (yüzsüz). "iki"de kamera ikinci beşiğe kayıyor. Mavi kız G03'ün başında (0,4 sn) beliriyor: büyük, soldaki beşiğin önünde, kadrajın içinde. |
| P33 | 262,98–267,42 | 10–11 | Beyaz simetrik zikzak kaldırıldı. Koyu, ince, asimetrik, dallanan çatlaklar (sol duvarda iki dallı, sağda tek kısa). |
| P35 | 281,62–286,55 | 11 | **E2:** el yakın planı ve kın tamamen kaldırıldı. Kamera iki küçük beşik ve yanında ayakta duran Paul'ün bel-aşağısında (A). "babasının"da eli beşiğe doğru hafifçe kalkıyor, dokunmuyor, avuç görünmüyor. |
| P39 | 311,67–323,56 | 12–13 | Piyon: tam yuvarlak küçük baş, yaka, geniş taban (fil okunmuyor). |
| P40 | 323,56–340,21 | 13–14 | Alt görüntüler: sayfa (geniş, ~5,1 sn) → "bilerek"te figüre yakın (2,4 sn) → "süper"de çöl yürüyüşü, küçük figür, mavi yok (5,4 sn) → "felakete"de sayfa; siluet koyu ince çatlakla iki parçaya ayrılıp kayıyor (3,7 sn). Beyaz zikzak yok. Hiçbiri 6 sn'yi geçmiyor. |

**Render parçaları (floor(t/24)):** 0, 1, 2, 3, 5, 6, 7, 8, 10, 11, 12, 13, 14.

**Ara denemede yakalayıp attıklarım:**
- P35'te duvara düşen dik, soluk Paul gölgesi kefen ya da mumya gibi okundu; kaldırdım. Başkanın "başı hafif eğilir" isteği bu yüzden baş yerine el hareketiyle karşılandı; A ölçekte baş kadraj dışında.
- P31/P35'te kenarın üstünde havada duran koyu baş + kavisli kenar "göz + gülen ağız" yüzü gibi okundu. Baş battaniyenin ucuna, yarısı kenarın arkasına alındı ve tonu açıldı.

**Donma (yalnız değişen planlar, 1 sn örnek):** 5 sn'yi aşan aralık yok. En uzunları P40 2,0 sn, P25 ve P39 1,0 sn.

**Açık riskler:**
- P35'te Paul'ün başı görünmüyor (A ölçek isteği). "babasının" eylemi elde, küçük.
- P40'ın çatlayan siluet parçaları kayınca figür kırık bir oyuncak gibi görünebilir; çatlak koyu ve ince.
- P03'te kapak açılırken (genişlik → 0) bir an ince dikey şerit oluyor (gerçek sayfa çevrilmesinin kenar anı).
