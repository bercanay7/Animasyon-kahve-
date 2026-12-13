# Tur 9: kalabalık ve derinlik modülü (Fable'ın üçüncü geliştirme turu)

Tarih: 12 Aralık 2026. Ses aynı (ran A01–A02 ve Ölümsüzlük kesitleri, kredisiz). Ortak dosyalara dokunulmadı.

## Ne eklendi
**Motor (`lib/motor_kolaj.js`, v4)**
- **Katman 6'dan 8'e:** dört paralaks düzlemi artı ön çerçeve ve damga yan yana sığıyor.
- **`R.sis(a, renk)`:** atmosferik açılma.
  - Katmanın bütün boyası (ton, kesim payı, siyah kâğıt, üst) uzak hava rengine çekilir.
  - Gölge hesabından önce uygulanır.
- **`R.havuz(..., { kat })`:** ışık havuzu istenen katmandan sonra basılır.
  - Ön plan havuzun "ekran" ısıtmasının dışında kalır.
  - Tur 8'e kadar en öndeki siyah kâğıt da ısınıp kahverengiye dönüyordu; ön plan karanlık çerçeve olamıyordu.
- **`R.koyu(P, { renk })`:** siyah kâğıdın tonu katmana göre seçilir (uzakta kahve, önde neredeyse siyah).

**Kalabalık (`lib/setler.js` → `KALABALIK.serit`)**
- Kesik kâğıt şeritten kademeli kalabalık:
  - her şerit bir zemin çizgisinde, tek ölçekte;
  - baş ve omuz kütleleri birleşik;
  - boy, aralık, düşey kayma (`yj`) ve gövde boyu (`alt`) tohumla değişir.
- Hareket: başlar ayrı fazlarla yalnız yukarı kalkar (`dalga`; coşku). Eşzamanlı eğilme yok.
- Ayrıntı: profil burunları başları farklı yönlere çevirir; eğik sopalar; meşaleler.
  - Meşale alevi rüzgârla yatan üç düzensiz dil.
  - İlk sürüm koniydi ve mum okunuyordu: mum alayı ya da nöbet riski.
- Her parça ayrı doldurulur. Tek yol olunca nonzero kuralı ters yönlü sopa ve burunlarda delik açıyor, gövdenin içinden açık kontur görünüyordu (Tur 2'deki hatanın aynısı).

**Sahne yardımcıları**
- `BIZ.uzak`: yedi tepe ufku. Kubbe ve çatı kümeleri, sisle ufka çekilir.
- `BSET.enfilad`: kapı açıklığından iç içe odalar.
  - Uzaktaki pervazlar açık ve düşük kontrastlı.
  - Döşeme çizgileri ufka koşar.

## Sahnelere uygulama
- **532 açılış (R1):** yedi düzlem.
  1. Gece göğü ve kamu malı gravür gök.
  2. Uzak tepeler (sis .62).
  3. Duman.
  4. Yanan şehir ve alevler.
  5. Yangının aydınlattığı meydan: sahneye bağlı zemin değeri, ufukta sıcak, öne doğru kararır.
  6. Nika kalabalığının üç kademesi, uzaktan öne 11 / 17 / 30 px baş, ton giderek koyulaşır. Ön kademe karenin alt çerçevesi.
  7. Damga.
  - Su ve çatı sırtı çerçevesi kalktı; kalabalık hem çerçeve hem anlatı (Nika).
  - Işık havuzu meydana kadar uygulanıyor.
- **Saray içi (Q5):**
  - Açılan kapıdan dört odalık enfilad.
  - Arka duvara hafif sis (figürlerden ayrılır).
  - Sağda ön sütun (p 1,22). Soldaki perdeyle sahneyi iki koyu dikeyle kuşatıyor.
- **Belge (Z3):** değişmedi; yakın planda derinlik modülü gerekmiyor.

## Doğrulanan düzeltmeler (bu tur görülen)
- **Hekimin öne uzanan kolu (Q5):** kol omuzdan öne-aşağı uzanıyor, işaret ya da selam gibi okunuyordu. Kol gövdeye alındı.
- **İmparator diademi (R2):** Tur 7–8 diademi küçük boyda "Frankenstein başı" okunuyordu: başın tepesinde köşeli düz bant ve beş beyaz nokta (cıvata).
  - Üç taşlı sürüm bu kez "beyaz göz" okundu; karikatür tavsiyesindeki bembeyaz göz.
  - Son hâl: bant başın yuvarlağının içinde, alın hizasında. Kenarları iç kesik, üç taş vurgu renginde (imparatorluk moru). Kare: `kareler/tur9/diadem_v4.jpg`.

## Yan yana zenginlik (dürüst)
Kâğıt: `kareler/tur9/zenginlik_tur9.jpg`. Başvurular: Marcus `C1_2_kandil`, Ölümsüzlük P23.

| kare | Tur 8 | Tur 9 | karar |
|---|---|---|---|
| 532 açılış | şehir + su; tek düzlem okunuyordu | yedi düzlem, üç kademe kalabalık, meşaleler | **daha zengin** (Ölümsüzlük'ten zengin; Marcus'la **denk**: Marcus'ta ışık ve figür işçiliği, bizde ölçek ve olay) |
| saray içi | Ölümsüzlük'ten biraz zengin, Marcus'tan yoksul | enfilad + ön sütun | küçük artış; Marcus'tan hâlâ **daha yoksul** (renk ve sıcak ışık yok, sepya tek ton) |
| belge | Ölümsüzlük'le denk | değişmedi | denk |

- 480 px'te 532 açılışı okunuyor: yanan şehir, kalabalık, meşaleler.
- Sayılar (480×270):
  - 532 açılış: kenar %13,0 (Tur 8: 11,0), doku 10,7 (9,3), aralık 126 (117).
  - Saray içi: sayıca Tur 8 ile aynı (ton 5,12, aralık 141).
  - Sayılar yalnız yardımcı; karar gözle.
- **Durma ölçütü:** bu turda yan yana karede zenginlik arttı (532 açılış). Ölçüt tetiklenmedi.

## Senkron (öncelik değil, korunuyor)
- 532 açılış: ±0,2 içinde 7/9, ortalama 0,11 sn (`olcum/tur9_acilis_senkron.json`). Tur 7–8 ile aynı.
- `kılıcı` görünmüyor: kol hareketi bilerek küçük.
- `yaklas` 0,6 sn geç: kamera eylemi, yavaş eğri.

## Simge taraması (`kanal/HASSASIYET.md`)
- **Namaz safı:** sıra hâlinde eğilen figür yok. Başlar ayrı fazlarla yalnız yukarı kalkar, sıralar düzensiz, burunlar farklı yönlere.
- **Toplu selam:** kalkık kol yok. Meşale ve sopa eğik direkte; kol çizilmedi.
- **Kukuleta:** koyu kalabalıkta beyaz sivri başlık yok. Keçe başlık koyu ve yuvarlak.
- **Mum alayı:** meşale alevi koni değil, rüzgârla yatan düzensiz dil.
  - Yeni madde önerisi: kalabalık + koni alev + binaya dönük sıra, nöbet ya da ayin okunur.
- **Değen siluetler:** kalabalık şeridi bilerek tek kütle (kesik kâğıt şerit); figür sahnelerinde kural geçerli.
- **Frankenstein başı:** yeni madde önerisi. Köşeli düz tepe + nokta sırası cıvata ya da dikiş okunur; taç ve bant başın yuvarlağının içinde kalır.
- Önerilen iki madde merkez `kanal/HASSASIYET.md`'ye işlerse kalıcı olur; bu dosyayı ben değiştirmedim.

## Süre
- 532 açılış kare çizimi ölçülmedi.
- Kalabalık üç şerit, yaklaşık 260 parça. Senkron ölçümü Tur 8'deki sürede bitti; belirgin yavaşlama yok.
