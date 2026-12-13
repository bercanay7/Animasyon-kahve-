# Yapım turu 07: Neon okuması 2 (v6, cea451d5) ve düzeltmeler (v7)

Tarih: 12 Aralık 2026.
- Okuyucu: Neon, merkezin kabında; merkez karede doğruladı.
- **Düzelenler (Neon 2'ye göre):** kızların yakın planı (üç ayrı duruş okunuyor), Jüstinyen'in oturağı, gemi gövdeleri.

| # | Bulgu | Değişiklik (v7) |
|---|---|---|
| 1 | P001 alevleri hâlâ doygun; mordan önce bakışı çalıyor. | Alevin ateş katmanları alfası düştü (dış .24, çekirdek .34). P001'de pencereden yalayan alev dilleri kalktı, pencere ışıkları söndü. Ölçüm aşağıda. |
| 2 | **Kritik:** 31–33 sn kuşbakışı üç figür yan yana, aynı yöne dönük diz çökmüş; yanındaki simsiyah dikilitaşla "cami" çağrışımı. | P009 kuşbakışında da üç ayrı duruş (biri alçak taşta, biri kumda bacakları önde, biri ayakta), farklı yön ve aralık. Dikilitaş taş tonunda (koyu gri-kahve), küt. |
| 3 | 25–27 sn (P007b) eğik çubuk, soluk kare ve bulut anlaşılmıyor; "küçük darağacı / asılı levha" riski; sol üstte kırpık siyah dikilitaş tabanı. | Tek okunur nesne: eğik duran flama `ölenlere`de kuma düşer, bezi kıvrılır (düşüş hareketi). Kadraj dikilitaşı dışarıda bırakır. Dikilitaşın kumdaki uzun gölgesi kalktı (yakında eğik çubuk okunuyordu). |
| 4 | 28–30 sn (P008) kalın direk kadrajı ikiye bölüyor. | Gemi sağa kaydı, direk sağ üçte birde. |
| 5 | 05–11 sn pencere gemilerinin direkleri çubuk ya da mızrak gibi. | Pencere gemilerinde yelken gevşek ve koyu: sarılı yelken kütlesi okunur. |
| 6 | 19–24 sn kümeler belirsiz. | Dokunulmadı (merkez: sesli animatikte bakılacak). |

## Doygunluk ölçümü (480 px; S·V'nin 98. yüzdeliği; tonlara göre)
| Kare | v6 turuncu | v7 turuncu | mor |
|---|---|---|---|
| 2 sn (P001) | 0,38 | 0,29 | — |
| 10 sn (P003, yarı değer manto) | 0,18 | 0,18 | 0,09 |
| 16,5 sn (P006, tam değer) | 0,21 | 0,19 | **0,35** |
| 29 sn (P008) | 0,21 | 0,18 | — |

- **Okuma:**
  - Tam değer mor (0,35) kancanın her yangın karesinden doygun. P001 0,38'den 0,29'a indi.
  - Turuncu tondaki ölçüme sepya kâğıt zemini de giriyor (alan sayısı bu yüzden büyük). Yalnız alevin değeri daha düşük olabilir; ölçüm üst sınır.
- **Kalan:** P003'te yarı değer manto (0,09) penceredeki turuncu tondan (0,18) soluk.
  - Ön sınama 2'nin ölçütü "pencerede `R.ates` yarı değerin de altında".
  - Bu ölçümle sağlanmıyor, ama ölçümün çoğu sepya duvar.
  - Merkez isterse pencere yangını tümüyle sıcak griye iner.

## Ölçüm, v7
- Senkron ±0,2 sn içinde 10/13 eylem (eski plan listesiyle). Eylemsiz en uzun aralık 3,6 sn. Donma yok.

## Ek (merkez kararı, P003): pencere yangını sıcak gri; yarı değer manto yeniden ayarlandı
- **Pencere yangını:** `pencere()` artık yangını yalnız sıcak gri kâğıtla çiziyor (`griAtes`, varsayılan açık). Ateş tonu ve kıvılcım yok. P003, P005 ve P006 pencerelerini kapsıyor.
- **Ölçüm bulgusu:** v7'deki 0,18'lik "turuncu" yangın değildi.
  - En doygun noktalar karenin en üst sırasında: altın mozaik friz ve sepya oda zemini (≈ 0,18–0,19).
  - Asıl sorun yarı değer mantonun (0,09) odanın kendi zemininden soluk olmasıydı.
- **Yarı değer:** rgb(62,42,68) → rgb(92,50,110).
  - P003'te mor 0,20, oda 0,19 (7 ve 10 sn).
  - P006'da tam değer 0,31; 15. saniyedeki sıçrama korunuyor (0,20 → 0,31).
  - Mor, 15. saniyeye kadar kadrajdaki en doygun öğe. Fark küçük; Neon ya da kör okuma "mor ikinci planda" derse yarı değer bir kademe daha açılır.
