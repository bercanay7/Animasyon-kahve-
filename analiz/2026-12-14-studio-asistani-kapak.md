# YouTube Studio'daki Gemini'nin kapak değerlendirmesi: merkezin tartısı (14 Aralık 2026)

Kaynak: kullanıcının Gemini ile konuşmasından (YouTube Studio içi), gönderdiği 11 ekran görüntüsü ("Kanal Performans Özeti", son 28 gün). Asistanın bulguları iddiadır; aşağıda her biri kapağın kendisinde (168×94 küçültme, `2026-12-14-kapak-168.png`) ve bizim verimizle tartıldı.

## Veri (asistanın verdiği, 28 gün)
- TO: Prometheus %4,02 · Gılgamış %3,41 · Narkissos %3,08 · Dorian %2,13 · Ölümsüzlük %1,71 · Frankenstein %1,60 · Dune %1,26 (6.808 gösterim) · İkaros %1,08 (8.436 gösterim).
- Kaynak başına TO: arama %4,65 · göz atma %3,57 · önerilen %1,52. Önceki döneme göre bildirim +%102, bitiş ekranı +%34, arama +%2,6.

## Tartı
| İddia | Kapakta ve veride | Karar |
|---|---|---|
| Sorun küçük ekranda kontrast | 168×94'te genel kontrast TO'yu açıklamıyor: en kontrastlı kapaklar Frankenstein (rms 77) ve Dune G (69), en düşük Prometheus (41). | **Genel hâliyle ret.** Yalnız iki kapakta yerel olarak doğru (aşağıda). |
| Dune: koyu mavi "KAÇAMADI." koyu zeminde kayboluyor | A'da doğru (lacivert yazı lacivert zeminde). Ama testte önde olan G ("KÖR.", fildişi, dev). | Kısmen doğru; 16 Aralık kuralı zaten G'yi seçiyor. Değişiklik yok. |
| Ölümsüzlük: gri üstüne gri, salyangoz seçilmiyor | Doğru: odak (salyangoz) küçük boyda 10 px, sıcak bir nokta yok. | Doğru. Test sürüyor (B/C/F), test bitmeden dokunulmaz; TO %1,71 > %1,5 yenileme eşiği. |
| İkaros: kapak yazısı başlığı tekrar ediyor | Doğru: "İKİ UYARI VARDI" ↔ "…Öteki Uyarı Neydi?". Başlık 50 karakter (sınır 45). | **Kabul; teste çevrildi:** `teslim_denetimi.py` → `kapak_baslik_tekrar` (ortak kök UYARI). Kural zaten vardı (KAPAK_SISTEMI 5), ölçüsü yoktu. |
| Frankenstein: "ELİNİ UZATTI" soyut | Kapak testi (K3) A'yı B'nin önünde bıraktı (%54/%45). Eylem söyleyen yazı bizim iki testte de önde. | Ret: veri aksini söylüyor. |
| Dorian: perde dokusu yüzü kapatıyor | 168×94'te portrenin yüzü seçiliyor; doku ince. | Zayıf; elle değiştirmeye değmez. |
| Tek parlak / sıcak odak | En yüksek üç TO'nun üçünde de sıcak ışık kaynağı odakta (meşale, ekmek üstü ışık, kandil). Düşük dördünde yok (Dune, Ölümsüzlük, İkaros: güneş arka planda; Frankenstein: düz sarı şerit). | **Güçlü ama karışık:** üç üst video aynı zamanda en tanıdık adlar ve gösterim arttıkça TO düşüyor. Kural değil, tahmin: K4. |
| Önerilende TO düşük (%1,52), bitiş ekranı arttı | Önerilen kapağı başka videonun yanında küçük gösterir; arama TO'su yüksek. Bitiş ekranı artışı %0,3 tabandan. | Bilgi; şerit kararına (21 Aralık) girer. |

## Sonuç
- Asistanın üç kontrolünden ikisi bizde zaten vardı (küçük boy testi `araclar/kapak/test_seti.py`, tek odak `odak.py`); üçüncüsü (başlıkla paslaşma) artık betikte ölçülüyor.
- Yeni olan tek gözlem sıcak ışık odağı: K4 olarak sınanır (`analiz/tahminler.md`).
- Asistanın "iki alternatif kapak üreteyim" önerisi kullanılmıyor: kapaklar filmin kendi karesinden ve kendi çizimimizle yapılıyor (KAPAK_SISTEMI 4).
