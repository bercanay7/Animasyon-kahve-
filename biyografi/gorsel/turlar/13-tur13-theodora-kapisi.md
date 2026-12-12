# Tur 13: Theodora'nın üslup kapısı, Bizans odası, uçlar ve ateş

Tarih: 12 Aralık 2026. İstek: `turlar/13-fable-ikinci-okuma.md`. Hüküm merkezin ve Fable'ın; bu dosya yalnız ne yapıldığını ve karede ne görüldüğünü betimler.

## Nasıl sınandı
- Theodora kapısı sessiz bir sınama: yeni seslendirme ve kredi yok.
  - Sayfa: `test/tur13/kolaj.html`; vurgu rengi `?vurgu=mor` ya da `?vurgu=kehribar` ile seçiliyor.
  - Plan dosyası: `lib/sahne_tur13.js`; eylemler saniyeye bağlı.
- 15 sn render: karalama klasöründe `theodora_kapi_mor.mp4` (7,4 MB). mp4 depoya girmez.
  - Depoda 0,5 sn arayla şerit var: `kareler/tur13/theodora_15sn_seridi.jpg`.

## 1. Theodora kapısı
Üç plan:

| plan | süre | ölçek | içerik |
|---|---|---|---|
| T1 | 0–5,4 sn | orta | Ayakta. 1,1 sn'de bir adım öne çıkar; kamera yavaş yaklaşır, perde salınır. |
| T2 | 5,4–10 sn | yakın plan baş ve omuz | 7,0 sn'de başını kaldırır (öne eğikten dik duruşa). |
| T3 | 10–15 sn | geniş, konsey | Justinianus tahtta, iki danışman ayakta. Theodora 10,6 sn'de öne çıkar; 13,4 sn'de danışmanlar ona döner. |

- **Konsey sahnesinin kaynağı:** Prokopios, *Savaşlar* I.24. Kaçış tartışması konseyde geçer; kathismada değil, bu yüzden sahne saray odasında.
- **Stemma (diadem):**
  - Alın çizgisinin üstünde, başın tepesini saran açık (altın-inci kâğıdı) bir bant.
  - Tek merkez taş, vurgu renginde. Üç taş "üç göz" okunuyordu.
  - Kısa pendilia boyun yanında, koyu. Başın üstündeki açık noktalar "göz" okunuyordu.
  - Bant başın yuvarlağını izliyor; köşeli düz tepe yok.
- **Manto ve yaka:**
  - Manto sırtı ve omuzları örtüyor; ön kenarı bele kadar dik, sonra çaprazlama arkaya iniyor. Elbisenin önü görünüyor.
  - Kollar mantonun altında: el yok, sosis kol yok.
  - Geniş mücevher yaka mantonun üstünde, ince inci sırasıyla.
  - Mantonun içinde koyu kıvrım kesikleri; açık bordür kesiği.
- **Kathisma (konsey) duruşu siluetle taşınıyor mu:** taşıyan iki şey var:
  - adım ve dik baş;
  - öteki figürlerin ona dönmesi.
  - El ve yüz yok. Konuşma jesti için denenen "mantodan çıkan ön kol" kısa ve yuvarlak bir çubuk okundu; kaldırıldı.
- **Vurgu rengi:** iki ayrı basım yan yana. Karar kullanıcının.
  - 480 genişlikte, altı kare: `kareler/tur13/theodora_iki_renk_480.jpg`.
  - Tam boy: `kareler/tur13/theodora_{mor,kehribar}_{4.8,8.0,14.5}.jpg`.
  - Mor `rgb(124,58,150)`, kehribar `rgb(206,132,44)`.
  - Betim:
    - Kehribar sıcak mermerin içinde öne daha az çıkıyor, ama 532 açılışındaki yangınla aynı aile.
    - Mor odada tek soğuk-doygun leke olarak daha ayrık duruyor.

## 2. Bizans saray odası (`BIZANS` modülü, `lib/setler.js`)
- **Mermer levhalar** (opus sectile): koyu çerçeve, damar.
- **Mozaik friz:** gerçek taş dokusu (Met 708074) üstüne krem örtü; doygunluk düşük. Baklava zinciri.
- **Sütunlar:** sepet başlık, damarlı gövde. Önde koyu siyah kâğıt sütun.
- **Perde (vela):** sütuna bağlı, salınıyor.
- **Döşeme:** perspektifte levhalar.
- **Tek doygun renk:** oda doygunluksuz. Doygun tek renk Theodora'nın mantosu.
  - Levhalardaki yuvarlak kakmalar bir ara başın arkasına düşüp hale okundu; kaldırıldı.
- **Tek parlak nokta:** ışık havuzu ve parıltı Theodora'nın üstünde, yalnız odaya uygulanıyor; figürler koyu kalıyor.
  - Göz betimi: en parlak küçük alanlar diadem bandı ve yaka incileri, ikisi de onun üstünde.
  - Perde ve sağdaki duvar da açık tonlu. Parıltı zayıf; tek parlak nokta okuması kesin değil.
  - İlk denemede parıltı başın üstündeydi (hale riski); göğüs hizasına indi.
- **Kesim payı** `R.PAY_W` ile sahneye göre: orta plan 4–5 px, yakın plan 7 px; mimaride kenar yok.
- **Taht:**
  - Açık tonlu (yaldızlı ahşap, doygunluksuz) ve figürden önce çiziliyor.
  - Oturak üstü kalça hizasında, ayaklar taburede (suppedaneum).
  - Arkalık düz tepeli: başın arkasında yuvarlak yok.
- **Prag 1601 odası:** Theodora'da kullanılmıyor. Enfilad Q5'ten de kaldırıldı; yerine düz ışıklı kapı.

## 3. Uçlar ve ateş
- **Kit v3 (`lib/kisi.js`), 532 erkek:**
  - Tunik baldıra iniyor. Bacak yalnız kalın, kısa çizme; çöp bacak ve çubuk ayak yok.
  - Pelerin sırtı ve omuzları örtüyor, kollar içinde.
  - Eski arka pelerin kalktı: oturan figürde arkada yere inen kütle "diz çökmüş" okutuyordu.
  - Kit karesi: `kareler/tur13/kit_532_v3.jpg`.
- **Oturan figür:** taht figürden önce; oturak üstü kalça, ayak taburede. Tahtın önünde asılı durmuyor.
- **Ateş binanın içinden (`BIZ.yangin`):**
  - Alev kütlesi şehrin arkasındaki katmanda; taban çatı çizgisinin altında kalıyor, bina önde örtüyor.
  - Pencerelerden cepheyi yalayan diller var (`BIZ.pencereAlev`).
  - Çatıdaki koni kümesi kalktı. Dil uçları iki noktayla yuvarlatıldı.
  - Betim: büyük basilikanın arkasındaki diller hâlâ sivri ve uzun okunuyor.
- **Kalabalık:**
  - Siperli/keçe başlık kalktı.
  - Orta kademe eylem içinde:
    - figürler tabandan öne eğik (makaslama);
    - şerit saraya doğru akıyor;
    - kavisle uçan taşlar ve meşaleler var.
  - Kol çizilmedi: toplu selam okunmasın.
- **532_kapı (R2) yeniden kuruldu:**
  - Mermer duvar, kemerli kapı; içi avludaki yangının ışığı. Yangın duvarın arkasından yükseliyor.
  - İmparator mor mantoda, yaka ve diademle. "kılıcı"nda başı düşüyor. Kol açma kalktı, çünkü kol yok.
  - Muhafızlar imparatordan ~400 px aralıklı, kolları pelerin altında.

## Simge taraması (tam boy)
- **532_kapı:**
  - El ele tutuşma okuması yok: kimsenin kolu görünmüyor, figürler değmüyor.
  - Gövdedeki çıkıntı (Tur 9 karesinde arka kol ve yen) yok.
  - Erkek pelerininin ön kenarında belde küçük bir içe kıvrım var; gözle "çıkıntı" değil, kumaş kenarı okunuyor.
- **Theodora:**
  - Başın üstündeki açık bant küçük boyda (480) hale okunur mu: bant başın içinde ve tepeyi sarıyor; arkasında ayrık bir halka yok. Merkezin gözüyle bakılmalı.
  - Başın arkasında yuvarlak yok: duvar kakmaları kaldırıldı, taht düz tepeli.
- **Kalabalık:**
  - Kasket yok, kalkık kol yok.
  - Uçan meşale + kalabalık şiddet sahnesi okunuyor. Kaynak isyanı anlatıyor; dram ölçüsü içinde, kan yok.
- **Oda:**
  - Kemer ortasında asılı kandil yok (mihrap), haç yok.
  - Baklava zinciri ve sütun başlığı oymaları nötr.

## Yan yana kâğıtlar (hükümsüz betim)
- **`kareler/tur13/zenginlik_tur13.jpg`:** 532 açılış, saray içi (artık Bizans konseyi), belge; Marcus ve Ölümsüzlük P23 ile.
  - Saray içi Prag odasından daha sade: kadife yok, enfilad yok, tek doygun renk. Kenar %12,6, değer aralığı 130.
  - 532 açılışında alevler binaların arkasında; kalabalığın orta kademesi eğik.
- **`kareler/tur13/zenginlik_tur13_theodora.jpg`:** Theodora orta, Theodora yakın, 532 kapı; aynı başvurularla.
  - Yakın planda arka plan bilerek düz ve flu (kenar %3).
  - 532 kapı karanlık: değer aralığı 77.

## Hareket ölçümü (15 sn)
- 0,5 sn arayla ortalama kare farkı: en düşük 0,25. T2'nin sonu en sakin yer; kamera yaklaşması sürüyor, kare donmuyor.
- Kesmeler 5,4 ve 10,0 sn'de.
- Render 336 ms/kare (tek işçi eşdeğeri).

## Merkezin hükmü (12 Aralık)
- **Üslup kapısı geçti, yapıma başlanabilir; üç kuralla.** Geniş ve orta plan (532 açılış, 532 kapı, konsey) dilin güçlü yeri. Bizans odası bilerek sade ve tek doygun renk Theodora'da duruyor; Marcus'un sıcak tek odağı kadar zengin değil, ama telefon boyunda okunuyor.
  1. **Theodora'nın yakın planı baştan yapılmaz.** Yüzsüz siluetin arka kafası boş bir kütle okunuyor (`theodora_*_8.0`). Yakın planda kişi nesneyle verilir: mantonun kıvrımı, diadem (yastıkta ya da gölgede), duvara düşen gölge, yaka incileri. Baş yalnız orta planda.
  2. **Oturan erkek figürü yeniden bakılır:** konseydeki Justinianus tahttan kayıyor gibi (bacak çaprazı). Yapımda oturuş planı tam boy taranır.
  3. **Yaka incileri** (siyah bant + beyaz noktalar) küçük boyda düğme ya da göz dizisi okunabilir; sayı azaltılır, vurgu tonunda verilir. Diadem bandı başın içinde; hale okunmuyor (merkez 480'de baktı).
- **Vurgu rengi önerisi: mor** (kullanıcının kararı bekleniyor). Gerekçe: odada tek doygun leke olarak ayrışıyor; açılıştaki yangının turuncusundan ayrı durduğu için Theodora ile yangın ayrı iki renk olur. Kehribar yangınla aynı aileye düşüyor, kişiyi yangının içinde kaybettiriyor.
