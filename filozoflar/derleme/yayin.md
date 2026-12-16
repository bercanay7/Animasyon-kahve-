# Yayın talimatı: Derleme, "Filozofların bedeli" beş bölüm tek video

Yükleme YouTube Studio'da bilgisayardan yapılır. Zamanlamayı YouTube yaptığı için yükleme bitince bilgisayarın açık kalması gerekmez.

## Zamanlama (Europe/Istanbul)
- **Uzun video:** **28 Aralık 2026 pazartesi, 18:00** (4 Aralık; önce 4 Ocak). Ölçüm: 48. saat 30 Aralık 18:00, 7. gün 4 Ocak.
- Önce: Aristoteles'in 48. saat ölçümü (27 Aralık 18:00) alınır. Marcus ve Aristoteles'in 7. gün pencereleri derlemeyle örtüşür.
- **Ölçüm:** 48. saat 6 Ocak 18:00, 7. gün 11 Ocak. Tahminler `tahminler.md` (DR1–DR3); merkez `analiz/tahminler.md`'ye taşır.

## Dosyalar
| Dosya | Ne için |
|---|---|
| `teslim/filozoflarin-hayati.mp4` | **YouTube'a yüklenecek dosya** (43:00,7). 1920×1080, 30 fps, **H.265** iki geçiş (8 bit, hvc1), 1,08 Mbps; AAC 192k, Türkçe ses etiketi, BT.709; **396,4 MiB**; ses −14,1 LUFS, gerçek tepe −1,8 dBTP (teslim dosyasında ölçüldü). **16 Aralık: ses yenilendi** (efekt yatakları çıkmış bölüm sesleri, loudnorm yerine sabit kazanç); görüntü aynı, 3 Aralık kopyasının yerine bu yüklenir. Dosya adı ana arama ifadesi. Depoda değil, sohbette gönderildi |
| `teslim/filozoflarin-hayati-telefon.mp4` | Telefonda izlemek için küçük kopya (88 MiB; 720p H.265 CRF 30, AAC 96k; −15,1 LUFS, −1,4 dBTP; 16 Aralık sesi). Müziği telefon hoparlöründe bir kez dinle |
| `kapak/A.jpg` | Kapak A, "BİRİ KALDI. BİRİ KAÇTI." (vurgu "KALDI.", kâsenin turuncusu #E07E40). Sokrates'e kâse uzatılıyor (Sokrates bölümü P070, 8:12; aynalı). Vaat 0:00–0:06 ("Kaçabilirdi. Kaçmadı."); "biri kaçtı"nın cevabı 36:42'de Aristoteles |
| `kapak/B.jpg` | Kapak B, "İLKİ ZEHİRDİ" (vurgu "ZEHİRDİ"). Yalnız kâse ve uzatan el (aynı kare, yakın kırpım). Vaat 0:00–0:05 ("eline zehir dolu bir kâse veriliyor") |
| `kapak/C.jpg` | Kapak C, A ile aynı yazı ("BİRİ KALDI. BİRİ KAÇTI."), görüntü beş filozofun gerçek portresi yan yana (kullanıcının önerisi). Sokrates kartı kâsenin turuncusunda (vurgu). Epiktetos kartı 1715 gravürü (tasavvur; antik portresi yok), Seneca Berlin ikili hermesi. Künyeler açıklamada; kaynaklar `kapak/buste/KAYNAK.md`. Merkez notu: süre rozeti Aristoteles kartının sakalının altını örter (yüz açık); kabul edildi |
| `filozoflarin-hayati.tr.srt` | Türkçe altyazı (beş bölümün SRT'si kesimlere göre kaydırılıp birleştirildi; "ekranda" satırları çıktı) |
| `youtube.md` | Başlık, açıklama (bölüm damgaları, bölüm bağlantıları, kaynaklar, not, yapım), etiketler, sabit yorum |
| `kapak/test_A.jpg`, `kapak/test_B.jpg` | Kapak test sayfaları (tam boy, 246, 168, 120 px, gri). Yeniden üretmek: `python3 kapak/yap.py` |

## 1. Yükleme
1. Dosya adı `filozoflarin-hayati.mp4`. **Oluştur → Video yükle**.
2. **Ayrıntılar:**
   - Başlık: `Filozoflar Fikirleri İçin Ne Ödedi?`
   - Açıklama: `youtube.md` → "Açıklama" bölümünün tamamı. **Köşeli parantezli beş adresi ve liste adresini** bölümlerin YouTube adresleriyle değiştir (Studio → İçerik → video → bağlantıyı kopyala).
   - Küçük resim: `kapak/A.jpg`. **Test ve karşılaştır** ile ikinci `kapak/B.jpg`, üçüncü `kapak/C.jpg`. Test sürerken başlık değiştirilmez.
   - Oynatma listesi: **"Filozofların bedeli"** (en sona, derleme olarak) ve "Mitoloji ve Felsefe".
   - Kitle: "Hayır, çocuklara özel değil".
   - Daha fazla göster: etiketler (`youtube.md`), video dili Türkçe, kategori Eğitim.
   - "Değiştirilmiş veya yapay içerik": **Hayır.** Stilize vazo ve fresk animasyonu ve 1787 tarihli bir tablo; kimsenin sesi taklit edilmedi; anlatımın yapay zekâ sesi olduğu açıklamada yazılı.
   - Kanalın kendi videolarının derlemesi olduğu açıklamanın ilk paragrafında yazılı (yeni bir video gibi sunulmuyor).
3. **Video öğeleri:**
   - Altyazı ekle → Dosya yükle → "Zamanlamalı" → `filozoflarin-hayati.tr.srt`.
   - **Bitiş ekranı: son 20 saniye, 42:41'den sona.** Anlatım 42:35'te biter (Aristoteles'in son sorusu: "Yazdığın ile en son yaptığın çelişse, seni hangisiyle hatırlasınlar?"); son 25 sn yalnız müzik. Anlatımda "ekranda" yok.
     - Son kare: açık krem zemin; sol altta (x %12–28, y %44–81) taburede oturan Sokrates, ayağının dibinde kâse. Ortası ve sağı boş.
     - **Büyük öğe ortaya-sağa, küçük öğe onun altına.** "Abone ol" sağ alta. Sokrates figürü solda kalır, örtülmez.
   - **Büyük öğe:** 28 Aralık–7 Ocak "Belirli video: Sisifos'u Neden Mutlu Hayal Etmeliyiz?" (merkezin kararı). 7 Ocak'ta ikinci serinin ilk bölümüne çevrilir (merkezin işi, panoda).
   - **İkinci öğe:** oynatma listesi "Filozofların bedeli".
4. **Görünürlük:** Planla → 04.01.2027, 18:00 (GMT+3) → **Planla**.

## 2. Yayından sonra
- **Sabit yorum:** `youtube.md` → "Sabit yorum" (liste adresini ekle).
- **Bağlantılar:** Aristoteles'in sabit yorumuna "beş bölüm tek videoda" cümlesi ve bu videonun adresi eklenebilir (merkezin kararı).
- **Topluluk gönderisi (isteğe bağlı):** `youtube.md` → "Paylaşım cümlesi".
- **Yorumlarda beklenenler:** bölümlerin `yayin.md`'lerindeki cevaplar aynen geçerli (Sokrates'in son sözü, Epiktetos'un bacağı, Seneca, Marcus'un mektupları, Aristoteles ve kölelik). Din üzerine karşılaştırma yapılmaz.

## Kulakla bakılacaklar (kullanıcı)
Ses bölümlerin kendi hattından yeniden kuruldu (Sokrates'te teslimle bayt bayt aynı zaman çizelgesi); yeni seslendirme yok.
- **12:05 civarı (Sokrates F17 → F19):** "…bana zarar veremezler." ile "Senden geriye ne kalacak…" arasından bir cümle ("Epiktetos'un hikâyesi bir sonraki bölümde, ekranda") çıktı; ek 1,3 sn nefesle. Müzikte sıçrama duyuluyor mu?
- **Levhalar (12:10, 20:58, 29:11, 36:42):** önceki bölümün müziği levhanın altında 2,4 sn'de söner, ~1 sn sessizlik, yeni bölüm kancasıyla açılır. Sessizlik telefonda arıza gibi mi duyuluyor?
- **29:10 ve 36:41 (Seneca ve Marcus'un son soruları):** soru biter bitmez levhaya kesiliyor (sonraki cümlenin planı hemen başlıyordu); müzik levhanın altında sürüyor. Kesim aceleci mi?
- **0:41–0:44 seri levhası:** Sokrates'in çarşı planının üstünde "FİLOZOFLARIN BEDELİ · 1 / 5 · SOKRATES". Okunuyor mu, hikâyeyi kesiyor mu?
- **42:35–43:00 kapanış:** Aristoteles'in son cümlesi ("Seri burada başa dönüyor… ekranda") yalnız sesten çıkarıldı; müzik kendi kapanışını çalıyor. Boşluk mu, nefes mi?
- **Epiktetos bölümünde "Nero":** sonraki bölümler "Neron" diyor; açıklamanın notunda yazılı.
- **Okunuşlar:** bölümlerin `yayin.md`'lerindeki listeler.
