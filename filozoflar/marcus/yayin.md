# Yayın talimatı: Marcus Aurelius (Filozofların bedeli, 4. bölüm)

Yükleme YouTube Studio'da bilgisayardan yapılır. Zamanlamayı YouTube yaptığı için yükleme bitince bilgisayarın açık kalması gerekmez.

## Zamanlama (Europe/Istanbul)
- **Uzun video:** **22 Aralık 2026 Salı, 18:00** (3 Aralık son güncelleme: Seneca 19, Marcus 22, Aristoteles 25 Aralık).
- **Ölçüm:** 48. saat 24 Aralık 18:00, 7. gün 29 Aralık. Tahminler: `tahminler.md` (MA1–MA3); merkez birleştirmede `analiz/tahminler.md`'ye taşır.
- Seneca'nın 48. saat ölçümü (21 Aralık) bu video yayına girmeden alınır.

## Dosyalar
| Dosya | Ne için |
|---|---|
| `teslim/marcus-aurelius-kimdir.mp4` | **YouTube'a yüklenecek dosya** (7:54,8; 4 Aralık A02 yaması, 16 Aralık ses düzeltmesi). 1920×1080, 30 fps, H.264 CRF 18, AAC 256k, Türkçe ses etiketi, BT.709; −14,2 LUFS, gerçek tepe −1,9 dBTP; bitiş ekranı kuyruğu anlatımın 12,1 dB altında. Dosya adı ana arama ifadesi ("Marcus Aurelius kimdir"). Depoya girmez; teslim kopyası kullanıcının Drive arşivinde |
| `teslim/marcus-telefon.mp4` | Telefonda izlemek için küçük kopya (41 MB; H.265 CRF 30, ses YouTube kopyasından). Müziği telefon hoparlöründe bir kez dinle |
| `kapak/A.jpg` | Kapak A, "KENDİNE YAZDI" (vurgu "KENDİNE", kandilin okra ışığı). Marcus'un koyu kahve baş silueti, içinde kandil ışığında çadırda yazan figür (filmin ilk karesi). Vaat filmde: 0:00–0:08 (A01–A02, "Kandil ışığında bir adam kendine yazıyor") |
| `kapak/B.jpg` | Kapak B, "ADLARINI BİLMEK İSTEMEDİ" (vurgu "İSTEMEDİ", alevin turuncusu). Mangalda mühürlü, bağlı tomar demeti, tek renk alev. Vaat filmde: 0:10–0:22 (A03–A04) ve 3:40–5:00 ("Okunmayan mektuplar"; alev Ammianus'un anlatısı) |
| `kapak/C.jpg` | Kapak C (deneme, 4 Aralık), A ile aynı yazı "KENDİNE YAZDI", görüntü baş silueti yerine **gerçek büst**: Glyptothek München (Marcus Aurelius büstü, Roma), foto Bibi Saint-Pol 2007, kamu malı; iki ton + gren, koyu kırmızı zemin. A ile C arasındaki tek fark görüntü: "tanınan yüz satar" iddiasının ikinci sınaması (`analiz/2026-12-04-otorite-yuzu.md`, tahmin OY1). Üretim: `python3 filozoflar/buste_kapak.py marcus` (fon mozaik olduğu için maske önceden: `kapak/kaynak_maske.png`, boyun yanındaki fon lekeleri elle çıkarıldı). Odak: ilk tepe yazı ("KENDİNE"nin İ'si), ikinci 0,92 "YAZDI"; büst yüzü yazının ardından. Süre rozeti bölgesinde yalnız toga kıvrımı. Simge taraması: omuzdaki yuvarlak toga tokası küçük boyda nötr; hale, haç, bayrak okuması yok |
| `marcus.tr.srt` | Türkçe altyazı (135 satır) |
| `youtube.md` | Başlık, açıklama (bölümler, kaynaklar, not, yapım), etiketler, sabit yorum, paylaşım cümlesi |
| `kapak/test_A.jpg`, `kapak/test_B.jpg`, `kapak/test_C.jpg` | Kapak test sayfaları (tam boy, 246, 168, 120 px, gri değer) |

**Kapak testi notu (3 Aralık):**
- **Yazı:** ikisinde de sol üstte, 2 satır, Bebas 300 px (1080 ölçeğinde). B üç kelime ve ilk satır geniş; figür (mangal) sağ altta, yazıdan ≥ 70 px uzakta.
- **Süre rozeti:** A'da baş siluetinin koyu kahvesi, B'de koyu döşeme; önemli öğe yok (rozet bölgesi parlaklığı en çok 32 / 39,5).
- **Odak haritası** (`araclar/kapak/odak.py`): ikisinde de ilk tepe yazı (A: "YAZDI", B: "ADLARINI"); ikinci tepeler A'da baş siluetinin kenarı, B'de alev. Kapak sistemi gereği göz yazıdan figüre iniyor.
- **Rakip akış** ("Marcus Aurelius", 8 kapak; çıktı depoda değil): rakiplerin hepsi mermer büst, yapay zekâ portresi ya da film karesi; İngilizce başlıklar. İki kapağımız da tek düz fresk yüzeyi; renk olarak ayrışıyor (en yakın komşu A 33, B 37 birim; eşik 30). Doygunluk rakip medyanından +19/+21.
- **Simge taraması:** A'da hale yok (ışık başın içindeki pencerede, kontur koyu); B'de yanan şey tomar ve kapalı tablet, kitap ya da sayfa yok, mühür koyu toprak (kırmızı değil).

## 1. Yükleme
1. Dosya adı `marcus-aurelius-kimdir.mp4`. **Oluştur → Video yükle**.
2. **Ayrıntılar:**
   - Başlık: `Marcus Aurelius'un Kimseye Açmadığı Defter`
   - Açıklama: `youtube.md` → "Açıklama" bölümünün tamamı (0:00 bölüm damgalarıyla).
   - Küçük resim: `kapak/A.jpg`. **Test ve karşılaştır** ile `kapak/B.jpg` ve `kapak/C.jpg` (üç kapak). Test sürerken başlık değiştirilmez. Sonuçta üç kapağın izlenme süresi payı `analiz/tahminler.md` OY1'e yazılır.
   - Oynatma listesi: **"Filozofların bedeli"**. Ayrıca "Mitoloji ve Felsefe".
   - Kitle: "Hayır, çocuklara özel değil".
   - Daha fazla göster: etiketler (`youtube.md`), video dili Türkçe, kategori Eğitim.
   - "Değiştirilmiş veya yapay içerik" sorusu: **Hayır**. Video gerçekçi görüntü içermiyor; stilize Roma freski animasyonu. Kimsenin sesi taklit edilmedi; anlatımın yapay zekâ sesi olduğu açıklamanın "Yapım" kısmında yazılı.
3. **Video öğeleri:**
   - Altyazı ekle → Dosya yükle → "Zamanlamalı" → `marcus.tr.srt`.
   - **Bitiş ekranı: son 20 saniye, 7:35'ten sona.**
     - Neden: anlatım 7:35,5'te "Seri, ekranda" diyor; "ekranda" bitiş ekranının içinde (süre − 20 = 7:34,9). Son soru ("Kimse okumasın diye yazdığın satırları…") bundan hemen önce.
     - Son kare: açık sıva duvar. Solda çerçeveli bir Atina manzarası (x %0–41, y %33–79), altında rafta sönük bir kandil. Sağ yarı düz duvar.
     - **Video öğesini sağ üstteki boş duvara (büyük), ikinci öğeyi altına koy.** "Abone ol" düğmesi sağ alta. Atina resmi ve kandil örtülmez.
   - **Video öğesi:**
     - 22–25 Aralık: "Belirli video: Seneca" (serinin bir önceki bölümü).
     - **25 Aralık'ta Aristoteles yayına girince video öğesi Aristoteles olur.** Anlatım "ekranda" derken Aristoteles'i vaat ediyor; ilk üç günün uyumsuzluğu kaçınılmaz.
   - **İkinci öğe:** oynatma listesi "Filozofların bedeli".
4. **Görünürlük:** Planla → 22.12.2026, 18:00 (GMT+3) → **Planla**.

## 2. Yayından sonra
- **Sabit yorum:** `youtube.md` → "Sabit yorum".
- **Bağlantılar (şerit):**
  - Seneca'nın bitiş ekranına bu video eklenir.
  - 25 Aralık'ta bu videonun bitiş ekranı ve sabit yorumu Aristoteles'e bağlanır.
- **Yorumlarda beklenenler:**
  - **"Mektupları yakmadı / yaktı":** videoda üç anlatı ayrı söyleniyor: Dio "okumadan yok etti" (72.29.2), bir başka anlatı bir komutanın ortadan kaldırdığını, Ammianus mühürleri açılmadan yakıldığını (XXI.16.11) yazar. Cevap verilecekse künye verilir.
  - **"Gladyatör'de böyle değildi":** filmin Commodus'u ve Marcus'un ölümü kurgudur; videodaki ölüm Dio 72.34 ve "doğan güneşe git" sözü oradan. Film üzerine tartışmaya girilmez.
  - **"Kendime Düşünceler'in başlığı":** başlığı Marcus koymadı; bilinen en eski anış Arethas'ta (900'ler), ilk baskı 1559 Zürih.

## Kulakla bakılacaklar (kullanıcı)
Dört bölümde (s00, s01, s03, s05) kelime zamanı ElevenLabs'ten geldi; üçü (s02, s04, s06) sessizlikten hizalandı. Seslendirme kelime kelime dinlenmedi; çekimler ölçümle seçildi.
- **A02 yaması (≈0:05–0:10, 4 Aralık):** "Sakın Sezarlaşma. İmparator moruna boyanma." ayrı bir çekimden yerleştirildi ("diyor:" sonrası duraklama 0,18 sn kısaltıldı; A03–A06 +0,15 sn kaydırıldı, A03 öncesi nefes 0,45 sn). Ton ve düzey komşu cümlelerle uyuşuyor mu, ek yeri duyuluyor mu?
- **Okunuşlar:** "Markus" (Marcus), "Kasius" (Cassius), "Kommodus", "Kuadi", "Karnuntum"; "Aurelius" olduğu gibi. Altyazı doğru yazımı veriyor.
- **G08 (≈7:02) "Oyalanma artık. Bu notlarını okumayacaksın. Sona doğru acele et.":** tırnak içi Marcus'un kendi sözü; anlatımdan ayrıldığı duyuluyor mu?
- **F08 (≈5:52) "Doğan güneşe git. Ben artık batıyorum.":** sonrasında yarım saniye tam sessizlik (bilerek); nefes mi, hata mı?
- **E02–E03 (≈3:42–3:56):** müzik yalnız ince dron; "sessizliğe yakın" mı, "müzik koptu" mu?
- **E04 (≈3:57) "bedeli":** ÖDÜL motifi Re5'te kesiliyor; bilerek mi duyuluyor?
- **F11 (≈6:14–6:21) "pas":** ses matlaşıyor; akortsuzluk gibi mi?
- **G11 (≈7:22) son soru:** müzik −12 dB kısılı; soru temiz mi?
- **Seçilen çekimler:** s00 a, s01 b, s02 b, s03 b, s04 b, s05 b, s06 a (`vo/secim.json`).
- **Müzik:** özgün sentez (`audio/NOTLAR.md`); −14,2 LUFS, tepe −1,9 dBTP (miks); telefon bandında saniyelerin %85'inde duyuluyor.
- **16 Aralık ses düzeltmesi (Epiktetos yayınındaki "cızırtı ve uğultu"):** kuyruktaki kandil ve rüzgâr yatakları kaldırıldı; 15 sn'den uzun beş efekt yatağı (0:15–0:31, 1:38–1:56, 2:27–2:47, 4:28–4:49, 5:22–5:57) ilk 8 sn'den sonra 8 dB kısılıyor; miks loudnorm yerine sabit kazanç + sınırlayıcı. Bitiş ekranı (7:35'ten sonra) artık neredeyse yalnız müzik: uğultu kaldı mı?
