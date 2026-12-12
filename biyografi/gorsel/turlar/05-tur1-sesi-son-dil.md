# Tur 5: Tur 1'in sesi, son dille (önce/sonra) (12 Aralık)

## Ne denendi
Tur 1'in sesi (olumsuzluk B06–C02) ve **aynı 6 planlık liste**, bütün turların kurallarıyla yeniden kuruldu (`lib/sahne_tur5.js`): atkı imzası, kamera eylemden önce durur, renk olayı karanlıktan ışığa, bir kelime bir eylem (`attırıyor` kapı eylemi `kuleye`yle birleşti), kol masaya bel altında uzanır, taç gölgesi kâğıda yerinde düşer, mevsim tek vuruşta, zaman şeridi sayfa + yıl damgası + şerit etiket, geri çekilme `out3`. Amaç: kuralların sahneden bağımsız genellenip genellenmediğini görmek.

## Önce / sonra (aynı ses, aynı plan listesi)
`kareler/tur5/once_sonra_tur1_tur5_480.jpg` (sol Tur 1, sağ Tur 5; telefon boyu).

| | Tur 1 (A) | Tur 5 |
|---|---|---|
| Render ms/kare | 867 | **200** |
| Senkron ±0,2 | %60 (9/15) | **%86 (12/14)** |
| Ortalama mutlak fark | 0,12 sn | **0,04 sn** |
| Donma | yok | yok |
| Eylemsiz en uzun | 4,32 sn | 4,32 sn (aynı plan listesi) |
| Vurgu alanı 480'de P2 / P5 | 61 / 24 px | **721 / 752 px** |
| Gri kontrast P2 | 36 | 36 |

Kalan iki sapma: `kaçıyor` (sesin kendisinde `alıp`tan 0,32 sn sonra; kol hareketi bölgeye taşıyor; tasarımda tek eylem sayıldı) ve `baş harfler` (ölçüm sınırı, Tur 4).

## Bulgular
1. **Kurallar genelleniyor:** yeni bir sahne yazmadan, aynı plan listesine kuralları uygulamak senkronu %60'tan %86'ya, ortalama farkı 0,12'den 0,04'e indirdi. Tur 4'teki düzeyle aynı (%83–89, 0,02–0,05): **iyileşme durdu, dil oturdu.**
2. **Kalan zayıflıklar dil değil sahne düzeyinde:** el yakın planı, geniş plandaki küçük renk olayı, iki sözcük arası 0,6 sn'den kısa olduğunda tek eylem seçmek.
3. **Yeni simge yakalandı ve düzeltildi:** yaprakları dökülen ağacın tepesinde küçük top kalınca "direkte baş" okunuyordu; yaprak kalmayınca top çizilmiyor.

## Durma kararı
Tur 4 → Tur 5 arasında ölçütlerde anlamlı iyileşme yok (senkron, fark, donma, eylemsiz süre aynı düzeyde). Tur 6 yalnız iki dil düzeyi açığa (ad olayı ölçülebilirliği, el yakın planı) bakar; o da anlamlı fark getirmezse çalışma durur.
