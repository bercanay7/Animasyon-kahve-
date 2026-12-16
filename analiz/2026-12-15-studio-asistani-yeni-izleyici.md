# Studio asistanı: "Yeni izleyici sorunu" (15 Aralık 2026, 01:33; kullanıcının telefon ekranları)

Ekranlar: `analiz/ekran/studio_asistani_2026-12-15/`. Dönem: son 28 gün (16 Kasım – 13 Aralık); yeni/geri gelen izleyici son 2 günü kapsamıyor.

## Asistanın verdiği sayılar
- Yeni izleyici 4.839 (izleyicilerin %92,07'si); önceki 28 gün 14.341 (−%66). Gösterim 364.334 → 76.183 (−%79).
- Geri gelen izleyici 197 → 417 (+%112).
- Gösterimlerin %57,90'ı (44.112) önerilen videolardan; oradaki TO **%1,58**. Göz atma %3,54, arama %4,75.
- Kanal görüntülemelerinin %57,34'ü (9.615) Shorts akışından. Gılgamış Shorts: %59,96 izlemeye devam, %74,40 ortalama yüzde. Frankenstein Shorts: %47,05 / %59,45.

## Merkezin okuması
1. **"Gösterim %79 düştü" büyük ölçüde Sisifos dalgasının bitmesi.** Önceki pencere (19 Ekim – 15 Kasım) Sisifos'un ~200 B ve Prometheus'un ~100 B gösterimini içeriyor (`kanal/OLCUTLER_GECMIS.md`). Bu ikisi çıkarılınca önceki taban ~60 B; bu pencere 76 B. Yeni bir çöküş değil; dalga gelmemesi sorunu (bildiğimiz).
2. **Darboğaz önerilenlerdeki TO (%1,58).** Göz atma %3,54 iken önerilen %1,58: kapak ve başlık, izlenen videonun yanında (kenar çubuğu ya da video altı, ~168×94) seçilmiyor. Önerilende izleyici başka bir videonun içinde; tıklatan şey o videoyla bağ (tanıdık ad, aynı konu) ve küçük boyda okunur tek odak. "Eser adı başa yazılmaz" kuralımız göz atmada doğru olabilir ama önerilende bağı koparıyor olabilir → tahmin K5.
3. **Geri gelen izleyicinin ikiye katlanması seri biçimini destekliyor.** Seride sonraki bölüm önceki bölümün önerileninde çıkar ve geri gelen izleyici tıklar: önerilen TO'yu yükseltmenin en ucuz yolu.
4. **Shorts kanalın görüntüleme motoru.** Gılgamış Shorts'unun tutması (%74) uzun videolarımızdan iyi. Bilinmeyen: Shorts'tan uzun videoya geçiş ("ilgili video" bağlantısı görüntülemeleri). Bu ölçülmeden her videoya Shorts zorunlu olmaz; ama dikey kurulan bir bedel anı Shorts'u her uzun videonun yanında denenir (CLAUDE.md 12. adım zaten "dikey için kurulur").

## Kararlar
- Kiklop kapak hunisi önerilen boyunda (168×94, açık ve koyu kenar çubuğu) sınanır; `test_seti.py` bu boyu zaten çiziyor.
- K5 tahmini (`analiz/tahminler.md`).
- Kullanıcıdan istenecek tek ekran: Shorts analizinde "İlgili video" görüntülemeleri (Gılgamış ve Frankenstein Shorts'u için).
