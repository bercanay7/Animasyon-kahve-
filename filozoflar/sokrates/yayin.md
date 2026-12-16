# Yayın talimatı: Sokrates (Filozofların bedeli, 1. bölüm)

Yükleme YouTube Studio'da bilgisayardan yapılır. Zamanlamayı YouTube yaptığı için yükleme bitince bilgisayarın açık kalması gerekmez.

## Zamanlama (Europe/Istanbul)
- **Önce (bir kez, seri için):** "Filozofların bedeli" listesi açıldı (3 Aralık); listenin herkese açık olduğundan emin ol; Sokrates'i ilk sıraya koy. Sonraki her bölüm yayına girince listeye eklenir; bitiş ekranlarının büyük öğesi bu liste olur.
- **Uzun video:** **13 Aralık 2026 Pazar, 18:00** (3 Aralık son güncelleme: önce 10 Aralık; seri üç gün kaydı, önüne 9 Aralık'ta Dune Mesihi çıkıyor).
- **Ölçüm:** 48. saat 15 Aralık 18:00, 7. gün 20 Aralık. Tahminler: `tahminler.md` (SK1–SK3); merkez birleştirmede `analiz/tahminler.md`'ye taşır.
- Bir önceki videonun 48. saat ölçümü bu video yayına girmeden alınır.

## Dosyalar
| Dosya | Ne için |
|---|---|
| `teslim/sokrates-hikayesi.mp4` | **YouTube'a yüklenecek dosya** (12:27,4, 380 MB). 1920×1080, 30 fps, H.264 iki geçiş 3,8 Mbps, AAC 256k, Türkçe ses etiketi, BT.709; −14,9 LUFS, tepe −1,5 dBTP. Render 12:34,8'di; kuyruk 7,4 sn kısaltıldı (aşağıda "Bitiş ekranı"). Teslim kodlamasında gölge eğrisi var (Fable izleyici okuması: karanlık geniş planlar seçilmiyordu) |
| `teslim/sokrates-telefon.mp4` | Telefonda izlemek için küçük kopya (55 MB; H.265 CRF 30, ses YouTube kopyasından). Müziği telefon hoparlöründe bir kez dinle |
| `kapak/A.jpg` | Kapak A, "KAÇABİLİRDİ. KAÇMADI." (vurgu "KAÇMADI.", kâsenin turuncusu #E07E40: görüntüdeki tek sıcak nesne). Filmin P070 karesi (kâse yakın planı), aynalı: yazı sol üstte, Sokrates sağda, yüzü yazıya dönük. Vaat filmde: kâse 0:00'da ilk karede, "Kaçabilirdi. Kaçmadı." A01'de 0:01–0:06 |
| `kapak/B.jpg` | Kapak B, "BU ADAM ORADA YOKTU" (vurgu "YOKTU", kırmızı #D2352B) ve ayak ucundaki Platon'a giden küçük kırmızı ok. David, *Sokrates'in Ölümü* (1787, Met 31.45, kamu malı). Vaat filmde: A02 0:07–0:14 ("o gün orada değildi… yatağın ucunda oturuyor"), F13 11:17–11:27 |
| `kapak/C.jpg` | Kapak C (deneme, 4 Aralık), A ile aynı yazı "KAÇABİLİRDİ. KAÇMADI.", görüntü filmin vazo figürü yerine **gerçek büst**: Louvre Ma 59 (Roma kopyası, Lysippos tipi), foto Eric Gaba 2005, kamu malı; iki ton + gren, lacivert zemin. A ile C arasındaki tek fark görüntü: "tanınan yüz satar" iddiasının sınaması (`analiz/2026-12-04-otorite-yuzu.md`, tahmin OY1). Üretim: `python3 filozoflar/buste_kapak.py sokrates`. Odak: ilk tepe "KAÇMADI.", ikinci 0,68 (A'da 0,97) |
| `sokrates.tr.srt` | Türkçe altyazı (200 satır; çıkarılan B05 yok) |
| `youtube.md` | Başlık, açıklama (bölümler, kaynaklar, not, yapım), etiketler, sabit yorum |
| `kapak/test_A.jpg`, `kapak/test_B.jpg`, `kapak/test_C.jpg` | Kapak test sayfaları (tam boy, 336, 168, 120 px). Kapakları yeniden üretmek: `python3 kapak/yap.py` |

**Kapak testi notu (4 Aralık):**
- **Yazı:** iki kapakta da sol üstte, 2 satır, Bebas 300/250 px (1080 ölçeğinde). A'da yazı ile figür arasında boşluk ≥ 30 px. Bunun için figür %72'ye küçültüldü ve sağ alta yaslandı; ilk taslakta "KAÇMADI." kâsenin üstüne biniyordu.
- **Süre rozeti:** A'da rozetin altında Sokrates'in gövdesi, B'de yatak ve bacak var; önemli öğe yok.
- **Odak haritası** (`araclar/kapak/odak.py`):
  - A: ilk tepe turuncu "KAÇMADI.", sonra kâsenin iki kulpu. Vurgu rengi ile nesne aynı renk, göz yazıdan kâseye iniyor.
  - B: ilk tepe kırmızı "YOKTU" ile ok; ikinci tepe neredeyse eşit (0.95). Ok gözü Platon'un başına götürüyor.
- **Rakip akış** ("sokrates'in ölümü", 8 kapak; çıktı depoda değil):
  - Rakiplerin hepsi David tablosu, mermer büst ya da yapay zekâ tablosu.
  - A tek resimli, lacivert zeminli kapak; renkte ayrışıyor (en yakın komşu 31 birim). Parlaklığı zemin açıldıktan sonra 28, rakip medyanı 29.
  - B üç David kapağının yanında renkçe ayrışmıyor (21 birim, eşik 30). Bilinen risk: B'nin vaadi tablonun kendisinde. Test bunu sınıyor (SK3).
- **Simge taraması:**
  - A: kâse elde, dudakta değil; hale ya da parlama yok.
  - B: tablonun çıplak sırtı ve bacağı klasik eser, kırpılmış. Merdivendeki el sallayan figür veda (P095'teki merkez kararı).

## 1. Yükleme
1. Dosya adı `sokrates-hikayesi.mp4` (ana arama ifadesi). **Oluştur → Video yükle**.
2. **Ayrıntılar:**
   - Başlık: `Sokrates Hiç Kitap Yazmadı. Geriye Ne Kaldı?`
   - Açıklama: `youtube.md` → "Açıklama" bölümünün tamamı (ilk satır 0:00 bölüm damgalarıyla).
   - Küçük resim: `kapak/A.jpg`. **Test ve karşılaştır** ile `kapak/B.jpg` ve `kapak/C2.jpg` (üç kapak). **8 Aralık: C yerine C2** (aynı yazı ve büst; zemin David tablosunun duvarı, büstün arkasında silik "?", yazı hiç örtülmüyor; odak haritası tek odak, eski C iki odaklıydı). Studio'ya C yüklendiyse C2 ile değiştirilir. Test sürerken başlık değiştirilmez. Sonuçta üç kapağın izlenme süresi payı `analiz/tahminler.md` OY1'e yazılır.
   - Oynatma listesi: **"Filozofların bedeli"** (yeni liste; açıklaması: "Düşüncen sana neye mal olur? Her bölüm bir filozofun fikrini değil, o fikrin ona çıkardığı faturayı anlatır."). Ayrıca "Mitoloji ve Felsefe".
   - Kitle: "Hayır, çocuklara özel değil".
   - Daha fazla göster: etiketler (`youtube.md`), video dili Türkçe, kategori Eğitim.
   - "Değiştirilmiş veya yapay içerik" sorusu: **Hayır**. Video gerçekçi görüntü içermiyor; stilize vazo animasyonu ve 1787 tarihli bir tablo. Kimsenin sesi taklit edilmedi; sözler kaynağın aktarımı olarak anlatıcının sesinden. Anlatımın yapay zekâ sesi olduğu açıklamanın "Yapım" kısmında yazılı.
3. **Video öğeleri:**
   - Altyazı ekle → Dosya yükle → "Zamanlamalı" → `sokrates.tr.srt`.
   - **Bitiş ekranı: son 20 saniye, 12:07'den sona.**
     - Neden 20 sn: anlatım 12:05–12:08'de "Epiktetos'un hikâyesi bir sonraki bölümde, ekranda" diyor. "Ekranda" kelimesinin bitiş ekranının içinde kalması için video 12:27,4'te biter. Son soru ("Senden geriye ne kalacak…") 12:09–12:12'de, bitiş ekranının içinde.
     - Son kare: beyaz zemin. Solda açık bir rulo ve kalemi rulonun üstünde tutan bir el; kalem değmez. Sağda iki soluk dikdörtgen alan: büyük olan sağ üstte (x %54–92, y %16–55), küçük olan altında (x %54–73, y %58–79).
     - **Video öğesini büyük alana, ikinci öğeyi küçük alana koy.** "Abone ol" düğmesi sağ alta, küçük alanın sağına. Rulo ve el solda kalır, örtülmez.
   - **Video öğesi:**
     - 13–16 Aralık: "Belirli video: Sisifos'u Neden Mutlu Hayal Etmeliyiz?" (Camus köprüsü: sonucu bildiği hâlde kalan adam).
     - **16 Aralık'ta Epiktetos yayına girince büyük alan Epiktetos olur**, Sisifos ikinci öğeye iner. Anlatım "ekranda" derken Epiktetos'u vaat ediyor; ilk üç günün uyumsuzluğu kaçınılmaz.
   - **İkinci öğe:** oynatma listesi "Filozofların bedeli".
4. **Görünürlük:** Planla → 13.12.2026, 18:00 (GMT+3) → **Planla**.

## 2. Yayından sonra
- **Sabit yorum:** `youtube.md` → "Sabit yorum".
- **Bağlantılar (şerit):**
  - Sisifos'un bitiş ekranına bu video eklenir (seri planı: Camus köprüsü).
  - Bir önceki yayının bitiş ekranına da bu video eklenir.
  - 16 Aralık'ta bu videonun bitiş ekranı ve sabit yorumu Epiktetos'a bağlanır.
- **Yorumlarda beklenenler:**
  - **"Son sözü yanlış":** internette dolaşan uydurma son sözler çok. Videodaki tek son söz *Phaidon* 118a'dan. Cevap verilecekse künye verilir, başka söz eklenmez.
  - **"Tablodaki o adam Platon değil":** videoda "genellikle Platon olarak tanımlanır" deniyor. Tanım Wikipedia'da ve de Nanteuil'ün David monografisinde var. Met kaydı okunamadı (`kaynak/DOGRULAMA.md`).
  - **Din üzerine tartışma:** suçlama "şehrin tanrılarını tanımamak" kendi tarihî bağlamında anlatıldı. Bugünkü dinlerle karşılaştırma yapılmaz, cevapta da yapılmaz.

## Kulakla bakılacaklar (kullanıcı)
Cümle hizalaması sessizlikten yapıldı (Whisper yok); seslendirme kelime kelime dinlenmedi.
- **Okunuşlar:** "Ksantipe" (Ksanthippe), "Faydon" (Phaidon), "Jak Lui David", "milattan önce üç yüz doksan dokuz", "bin yedi yüz seksen yedi". Altyazı doğru yazımı veriyor.
- **Tırnaklı sözler:** anlatıcının sesinden, önlerinde "Yasalar ekler:", "Sokrates sakindi:" gibi işaretler var. Konuşmanın anlatımdan ayrıldığı duyuluyor mu?
- **F03 (≈9:50) "Neden 'sanırım' diye yazdı?":** soru tonlaması.
- **E25 (≈8:57) son söz:** "Kriton, Asklepios'a bir horoz borçluyuz. Öde, unutma." Müzik altında çekiliyor; cümlenin tek başına duyulması gerek.
- **Seçilen çekimler:** s00 a, s01 a, s02 b, s03 a, s04 b, s05 b (`vo/secim.json`).
- **Müzik:** özgün sentez (`audio/NOTLAR.md`); −14,3 LUFS, tepe −1,4 dBTP; telefon bandında saniyelerin %90'ında duyuluyor.
