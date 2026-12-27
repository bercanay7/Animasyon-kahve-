# Ölçüt çizgisi ve teşhis (ayrıntı)

> CLAUDE.md'den taşındı (13 Aralık 2026, sadeleştirme; kullanıcının onayı). Metin aynen; CLAUDE.md'de kısa özeti ve bu dosyaya işaret var. Eski tam metin: `kanal/arsiv/CLAUDE_2026-12-13.md`.

## Ölçüt çizgisi
- **Geçerli çizgi (27 Aralık 2026, `analiz/2026-12-27-pazar.md`; kaynak `VIDEO_OLCUM_TAKIBI.md`):** 7. gün, son beş uzun video (Dune, Salyangoz, Sokrates, Epiktetos, Neron): görüntüleme **251**, gösterim 6,3 B, TO %1,8, ortalama izleme 3:18 (%39,8). Önceki beş (Mary–Frankenstein) aynı kaynakla görüntüleme **366**, gösterim 3,2 B, TO %2,4, %37,7; aşağıda bu pencere için yazan 225, Gılgamış'ın eski "etkin izlenme" sayısından geliyordu. 48. saat, son beş (Salyangoz, Sokrates, Aristoteles, Son Soru, Kırmızı Başlıklı Kız): 136 görüntüleme, 1,1 B gösterim, TO %2,2, 0:30 %65. Aşağıdaki daha eski sayılar tarih kaydıdır.
- **23 Aralık'tan beri ölçüm her pazar topluca yapılır:** `kanal/PAZAR_ANALIZI.md`. Aşağıdaki çizgiler orada karşılaştırma için kullanılır.
- **Karşılaştırma:** yeni video tek bir videoyla değil, kanal medyanlarıyla ve aynı yaştaki veriyle karşılaştırılır (`analiz/2026-11-17-kanal-ortalamasi.md`).
  - **Kanal çizgisi (5 Aralık, kullanıcının isteği): son 5 uzun videonun 7. gün medyanı** (`analiz/2026-12-05-kanal-cizgisi.md`; her 7. gün ölçümünde güncellenir). Bugün: TO %2,8, ortalama izlenme %37,8, 0:30'da %63, gösterim 3,2 B (7. gün). 48. saat çizgisi (13 Aralık, son 5: Dorian–Ölümsüzlük): TO %1,5, gösterim 3,5 B, 0:30 %57, görüntüleme 161; gösterim arttıkça TO düşüyor, görüntüleme sabit, bu yüzden 48. saatte TO görüntüleme ve gösterim başına izlenmeyle birlikte okunur. Yanında genel çizgi: bütün uzun videoların aynı yaştaki TO medyanı %1,9 (uzun vadeli ilerleme için; karar son 5 ile). Eski çizgi (TO %1,8, ömür boyu, 17 Kasım) arşiv.
  - İlk 48 saatin 0:30 değeri sadık kitleden şişer.
- **Göz atma testi** 2. gün gelir ya da hiç gelmez; 48. saat karar noktasıdır.
  - Düşük TO'da 2–3 gün yeni dalga gelmezse paketleme yenilenir; yayından sonra kapak ve başlık düzeltmek ölü videoyu diriltebilir (Cumhuriyet).
  - TO iyi ama gösterim yoksa sorun paketleme değil gösterim havuzudur.
- **Hesaplar:** gösterim başına izlenme süresi = TO × ortalama izleme. Görüntüleme/gösterim TO değildir. Abone sayısı Studio gelişmiş moddan alınır.
- **Okuma araçları:** elde tutma eğrisi Studio ekran görüntüsünden `araclar/analiz/elde_tutma.py` ile okunur. Eğri ~100–400 izleyicilik; ±3 puanın altındaki fark yok sayılır.
- **Teşhis (27 Kasım):** kanalda geniş kitleye açılan tek video Sisifos oldu; onun havuzu söndükçe kanalın toplam gösterimi düşüyor, yeni videoların denemesi ise sabit (48 saatte 2–3 B).
  - Talep kontrolü TO'yu medyanın üstüne taşıyor, ama arama trafiği getirmiyor: "narsisizm" (Narkissos) ve "I. Elizabeth" (Mary Stuart) kapıları 7 günde aramadan 11 ve 7 görüntüleme getirdi (iki videoda doğrulandı, 1 Aralık): tanıdık ad tıklamayı taşır, aramayı arama niyeti taşır. Trafiğin ~%80'i ana sayfa.
  - Kalan açıklamalar: videolar birbirini beslemiyor (bitiş ekranı payı %0,1) ve kitle kimliği dağınık. Şerit denemesi ikisini sınıyor (`analiz/tahminler.md` Ş1–Ş2, sonuç 13 Aralık).
  - **Kanal denetimi (26 Kasım): ceza yok.** İhtar, kısıtlama, özgün olmayan içerik uyarısı yok; "değiştirilmiş içerik" ayarı gösterimi açıklamıyor. Kanalın haftalık gösterimi Sisifos'tan sonra her hafta yarıya yakın düşüyor (158 B → 64 B → 34 B); yeni videolar bu havuzda 48 saatte 2–3 B alıyor. Ayrıntı: `analiz/2026-11-26-narkissos-48saat.md`.
  - Video video kayıt: `kanal/OLCUTLER_GECMIS.md` ve `analiz/`.



## 13–17 Aralık özeti (22 Aralık'ta CLAUDE.md'den aynen taşındı)
- **Yalnız 7. gün ölçülür (kullanıcı, 17 Aralık); aşağıdaki 48. saat çizgisi geçmiş kayıt.**
- Yeni video tek videoyla değil, **son 5 uzun videonun aynı yaştaki medyanıyla** karşılaştırılır (`analiz/2026-12-05-kanal-cizgisi.md`).
  - **7. gün (13 Aralık, Mary–Frankenstein):** TO %2,4, ortalama izlenme %37,4, 0:30 %62, gösterim 3,2 B, görüntüleme 225 (pencere 18 Aralık'a dek yenilenir).
  - **48. saat (13 Aralık, Dorian–Ölümsüzlük):** TO %1,5, gösterim 3,5 B, 0:30 %57, görüntüleme 161. Gösterim arttıkça TO düşüyor, görüntüleme sabit: 48. saatte TO görüntüleme ve gösterim başına izlenmeyle birlikte okunur.
  - Genel çizgi (bütün videolar, 7. gün TO medyanı) %1,9.
- Paketleme yenileme eşiği: TO ≤ %1,5. Test sürerken başlık değiştirilmez. İlk 48 saatin 0:30'u abone payı yüksekse şişer; gövde eğimi de 48. saatte iyimser: 7. günde gelen yeni kitle gövdede daha hızlı gider (Gılgamış 1,3 → 2,5, Frankenstein 1,5 → 1,8 puan/dk), gövde tahmini 7. günde hükme bağlanır. Göz atma testi 2. gün gelir ya da hiç gelmez; 48. saat karar noktası.
- Hesaplar: gösterim başına izlenme = TO × ortalama izleme. Elde tutma eğrisi `araclar/analiz/elde_tutma.py`; ±3 puanın altı yok sayılır. Trafiğin ~%80'i ana sayfa; arama trafiği tanıdık adla da gelmiyor.
