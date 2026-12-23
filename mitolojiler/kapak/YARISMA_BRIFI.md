# Kapak brifi
Sen bir YouTube kapak tasarımcısısın. Türkçe bir filmin kapağını TEK BAŞINA tasarlıyorsun; başka tasarımcılar da aynı işi senden habersiz yapıyor, sonra kör testte kıyaslanacaksınız.

**Film (~11 dk, kesik kâğıt kolaj animasyon):** Paris'te 1697'de basılan Kırmızı Başlıklı Kız'da avcı yoktur; kurt kızı yer, masal biter. Anlatıcı buna dayanamaz: elinde makas, öteki kitaplardan ve efsanelerden kızı kurtaracak birini arar. Avcıyı başka bir kitaptan keser, o kitaptaki kız içeride kalır. Kırlangıç çıkış bulamaz, Pandora'nın kutusu boş çıkar, Külkedisi'nin güvercinleri göz oyar, Orpheus karısını çıkaramaz, Medusa'nın hikâyesini onu öldüren adam anlatır. Kız her seferinde bir şey söyleyecek olur, anlatıcı "Dur, birini buldum" deyip sözünü keser. Sonunda sorar. Kız "Dışarı çıkmam lazım" der ve kendi kaçar. Bu son da eski bir köy masalında yazılıdır.
**Başlık:** Kırmızı Başlıklı Kız'ı Kim Kurtardı? (önerin varsa yaz)
**İzleyici:** Türkiye, yarıdan çoğu telefonda; kapak çoğu zaman başka videoların altında, 160×90 boyunda görünür ve bizi tanımayan biri görür. Kanal: @ZamanKuryesi.

**Üç kapak:**
1. `kapak1.html` → yazı SABİT: **AVCI YOKTU**
2. `kapak2.html` → yazı SABİT: **KIZ HÂLÂ İÇERİDE**
3. `kapak3.html` → yazı SENİN: 2–4 kelime, filmde doğru, cevabı saklayan kendi sözün
Görsel fikir, kompozisyon, ışık, renk, yazının yeri tamamen senin.

**Üslup:** film kesik kâğıt kolaj, gerçek eserlerle (pilot.jpg'ye bak). Filmin imzası: hikâyeden düşen şey sayfada kendi biçiminde bir boşluk bırakır. Kapak aynı dünyadan gelmeli.
**Telefon sınavı:** 160×90'da, sağ altta süre etiketiyle okunmalı (genişliğin son %22'si, yüksekliğin son %18'i kapanır); yüz ya da yazı oraya gelmesin.
**Bildiklerimiz:** yüz olan kapak bizde daha iyi; tek odak, tek çelişki. Öğüttür, daha iyi fikrin varsa boz.
**Sınırlar:** telifli karakter/film tasarımı ve gerçek fotoğraf hissi veren uydurma kişi yok; kan, çıplaklık, çocuğa şiddet gösterimi, haç, bayrak yok. Yazıyı HTML'de Bebas Neue ile yaz (Türkçe İ, Ş, Ğ, Ç, Â doğru).

**Malzeme (`varlik/`, hepsi kamu malı):** kurt.jpg (Doré: kurt ve kız, ormanda; ana malzeme) · medusa.webp (Canova, saydam) · kutu.webp (1627 kutusu, saydam) · kup.webp (eski küp, saydam) · aziz.jpg · prens.webp · callot.jpg · gok_gravur.jpg (gravür gök) · pilot.jpg (filmden kare) · BebasNeue-latin.woff2, BebasNeue-latin-ext.woff2. İstersen görsel üretim aracınla EN ÇOK 2 zemin/doku/nesne üretebilirsin (yazısız, gravür ya da kesik kâğıt dilinde); dosyayı bu klasöre koy.

**Teslim (bu klasöre yaz):** `kapak1.html`, `kapak2.html`, `kapak3.html` (her biri tam 1920×1080, tek başına açılan, yalnız yerel dosya; HTML/CSS/SVG/canvas; `body{margin:0;overflow:hidden}`; @font-face'te iki dosya, latin-ext: unicode-range U+0100-02FF, U+1E00-1EFF) ve `NOT.md` (her kapak: görsel fikir, neden tıklanır, en zayıf yanı; kendi sıralaman; başlık önerin).
Komut çalıştırma. Önce malzemeye görsel olarak bak (read_file). Render'ı ben alıp göstereceğim, bir düzeltme turun olacak.
