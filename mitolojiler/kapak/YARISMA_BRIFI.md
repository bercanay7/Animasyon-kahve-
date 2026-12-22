# Kapak brifi
Sen bir YouTube kapak tasarımcısısın. Türkçe bir filmin kapağını TEK BAŞINA tasarlıyorsun; başka bir tasarımcı da aynı işi senden habersiz yapıyor, sonra kör testte kıyaslanacaksınız. **Üç kapağın sözü ve yazısı SABİT; yarışan şey yalnız görsel yaratıcılık.**

**Film (16–18 dk, kesik kâğıt kolaj animasyon):** "Bir hikâyeyi yolda kim değiştirir?" Duraklar: Pandora'nın kutusu aslında küptü, 1508'de bir bilgin "kutu" yazdı · Avrupa'da anılan aziz Josafat hiç yaşamadı, hikâyesi Buda'nınkiydi, adını bir nokta değiştirdi · iki tufan anlatısından birinde kırlangıç var, ötekinde yok · Külkedisi: Grimm'lerin ilk baskısında kız kardeşler yalnız sararır, 7 yıl sonraki baskıda güvercinler gözlerini oyar · Kırmızı Başlıklı Kız'ın ilk basılan hâlinde (1697) avcı yok, kurt kızı yer · Tepegöz ile Polyphemos · Medusa'nın geçmişini Ovidius, onu öldüren Perseus'a anlattırır · Orpheus: anlatıcı bir cümleyi kendisinin kestiğini itiraf eder · Nasreddin Hoca: "Bilenler bilmeyenlere anlatsın."
**Başlık (değişebilir, önerin varsa yaz):** Bildiğin Hikâyeleri Kim Değiştirdi?
**İzleyici:** Türkiye, yarıdan çoğu telefonda. Kapak akışta 168×94 piksel görünür. Kanal: @ZamanKuryesi.

**Sabit üç söz (yazıyı aynen kullan, kelime ekleme ya da çıkarma):**
1. `kapak1.html` → **AVCI YOKTU** (Kırmızı Başlıklı Kız'ın 1697 baskısında kurt kızı yer, kurtaran yok)
2. `kapak2.html` → **MEDUSA'YI KATİLİ ANLATTI** (Medusa'nın geçmişini onu öldüren Perseus anlatır)
3. `kapak3.html` → **KİM SİLDİ?** (hikâyelerden yolda bir şey düşer; filmde düşen her şey sayfada kendi biçiminde bir boşluk bırakır)
Neyi, nasıl göstereceğin, kompozisyon, ışık, renk, yazının yeri ve biçimi tamamen senin.

**Üslup:** film kesik kâğıt kolaj, gerçek eserlerle (pilot.jpg'ye bak). Kapak aynı dünyadan gelmeli.
**Telefon sınavı:** kapak 160×90'da, sağ altta süre etiketiyle (genişliğin son %22'si, yüksekliğin son %18'i kapanır) okunmalı; yüzün ağzı, gözü ya da yazı oraya gelmesin.

**Bildiklerimiz:** yüz olan kapak bizde daha iyi; 2–4 kelime, tek odak, tek çelişki, cevabı saklar; sağ alt köşede süre etiketi durur. Bunlar öğüt, daha iyi fikrin varsa boz.
**Sınırlar:** iddia filmde doğru olmalı; telifli karakter/film tasarımı ve gerçek fotoğraf hissi veren uydurma kişi yok; peygamber yüzü, haç, bayrak, kan, çıplaklık, çocuk bedeni istismar çağrışımı yok. Yazıyı görsel üretimle değil HTML'de Bebas Neue ile yaz (Türkçe İ, Ş, Ğ, Ç doğru).

**Malzeme (`varlik/`, hepsi kamu malı):** medusa.webp (Canova'nın Medusa başı, zemini saydam) · prens.webp (Gandhara prens başı, saydam) · aziz.jpg (1326 tarihli altın haleli genç aziz; Josafat değil) · kurt.jpg (Doré: kurt ve kız, ormanda) · kutu.webp (1627 mücevher kutusu, saydam) · kup.webp (eski küp, saydam) · callot.jpg (Callot'nun Pandora gravürü) · gok_gravur.jpg (gravür gök dokusu) · pilot.jpg (filmden kare) · BebasNeue-latin.woff2 ve BebasNeue-latin-ext.woff2.
İstersen görsel üretim aracınla EN ÇOK 2 zemin/doku/nesne üretebilirsin (yazısız, gravür ya da kesik kâğıt dilinde); dosyayı bu klasöre koy.

**Teslim (bu klasöre yaz):**
- `kapak1.html`, `kapak2.html`, `kapak3.html`: her biri tam 1920×1080, tek başına açılan, yalnız yerel dosya kullanan HTML/CSS/SVG/canvas; `body{margin:0;overflow:hidden}`. @font-face'te iki dosyayı da tanımla (latin-ext: unicode-range U+0100-02FF, U+1E00-1EFF).
- `NOT.md`: her kapak için görsel fikrin, neden tıklanır, en zayıf yanı; kendi sıralaman; başlık önerin.
Komut çalıştırma. Önce malzemeye görsel olarak bak (read_file ile resimleri aç). Render'ı ben alıp sana göstereceğim, bir düzeltme turun olacak.
