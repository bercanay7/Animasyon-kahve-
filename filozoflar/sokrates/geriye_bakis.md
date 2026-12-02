# Sokrates: geriye bakış (Filozofların bedeli, 1. bölüm)

Bu dosya bu videonun dersleri. Birden çok videoda doğrulananı `CLAUDE.md`'ye taşımak merkezin kararı.

## Yöntem: seri yönetimi altında ilk bölüm
- **Dört kapı işledi.** Her kapıda RAPOR + commit + `send_message`. Merkezin kararları (B05'i çıkar, Platon'a krem himation, David'deki veda jesti) kapı raporlarının içinde verildi; video sohbeti beklemeden ilerledi.
- **Set sahipleri (üç alt ajan, A–C / D–E12 / E13–F):**
  - İşi hızlandırdı. Ortak dosyalara yalnız başkan dokundu.
  - Bir alt ajan başkanın bir hatasını buldu (`sok.js`'teki `post`, `film.js`'in `post`'unu eziyordu).
  - Ajanların simge taraması kendi işlerinde iyi. Başkanın tam boy taraması yine de her turda yeni simge yakaladı (dua eden eller P022, boğan el P079, hale gibi kâse P071). Düzeltme yeni simge üretti (Lale dersi tekrarlandı).
- **Fable senaryo okuması (K2'den önce):** beş engelleyici buldu ("dört yüz" yılı, "ona/bana" karışıklığı, zehri veren ile görevli, D16'nın anlamı, "yarın" kesinliği). Hepsi seslendirmeden önce, kredisiz düzeldi.

## Seslendirme
- **Kredi tahmini:** `[calmly]` gibi etiketler de ücretleniyor. Tahmin 19.200, gerçek 21.132. Onay sorusuna etiketli karakter sayısı yazılmalı.
- **`tts`'ten atılan tırnak:** konuşmayı anlatıcı cümlesine çeviriyor ("…dedi Kriton"). Konuşan, sözden önce adıyla anılır ("Yasalar ekler:"). Üretimden önce `tts`'te tırnak yerine virgül ve konuşan etiketi.
- **`merge_uret.py` (Stanford kopyası):** kısaltmada ve çok sözcüklü sayıda kayıyor ("MÖ 399", "1787'de Jacques-Louis"); `merge.json` elle düzeltildi.
- **Kredisiz kısaltma:** `build_vo.py`'de `"cikar": true`. Bir cümle, seslendirme yenilenmeden filmden çıkıyor; altyazı ve sayım denetimi buna göre.

## Görüntü
- **Kâse iki kez yanlış okundu:**
  - Önce parlak ayaklı kupa: kutsal kâse.
  - Sonra yassı: tava.
  - Doğrusu elips ağız, koyu iç yüz, kenar kalınlığı, mat pişmiş toprak, biraz yukarıdan bakış.
  - Simge listesine öneri: "kutsal kâse / kupa".
- **Uyku ile ölüm aynalanır:** D09'da örtü göğüste, kol dışarıda, nefes var; E24'te örtü yüzde. Kör okuma Fable'ın son okumasında.
- **Palet geçişi:** kırmızı figürden beyaz zemine geçiş sözcükte (F02 "hastaydı"), plan içinde, eşikli maskeyle. Gri ara kare yok.

## Kapak
- **İlk taslak koyuydu:** ortalama parlaklık 17,6, rakip medyanı 29–31. Kâse yassıydı, yazı kâsenin üstüne biniyordu.
- **Çözüm, filmin kendi karesi:**
  - P070 aynalandı; figür %72'ye küçüldü ve sağ alta yaslandı.
  - Zemin, karenin en koyu kenarından uzatılmış lacivert degrade.
  - Gölgeler laciverte kaldırıldı (parlaklık 28).
  - Kesip yapıştırmak işe yaramadı: gri sakal ve koyu khiton zeminle aynı tonda, maske delindi. Kesmek yerine bütün kareye tek bir gölge eğrisi uygulandı.
- **Rakip akış ("sokrates'in ölümü"):** aramadaki bütün kapaklar David tablosu ya da mermer büst. Vazo kapağı renkte ayrışıyor. David kapağı (B) ayrışmıyor; B'nin vaadi tablonun kendisinde, test sınayacak.

## Bitiş ekranı
- Anlatım "ekranda" dediğinde (F18, 12:08) film 12:34,8'de bitiyordu: kelime son 20 saniyenin 7 sn dışında kalıyordu.
- Teslim kopyası 747,4 sn'de bitirildi (son 3 sn'de ses sönüyor). P100 zaten bitiş ekranı için kurulmuştu: sağda iki boş alan.
- **Ders:** plan listesinde bitiş ekranı planının başlangıcı "ekranda" sözcüğüne değil, filmin son 20 saniyesine göre denetlenmeli. Seslendirmeden sonra `DUR − 20 ≤ ekranda` kontrolü yapılmalı.

## Fable son okuması (K4)
- **Üç izleyicinin ortak düşüşleri** kanalın bilinen derslerinin yerleriydi:
  - art arda belge ve çekince (10:40–11:09);
  - kancadan sonra yoğun ön hikâye (Otuzlar, 1:29–1:56);
  - karanlık;
  - açılan bir merakın yorumsuz kapanması (horoz borcu);
  - hikâye bittikten sonra yeni ad (Epiktetos).
  Seslendirme sabit olduğu için yalnız görüntüyle karşılanabilenler düzeldi; kalanlar bu derse yazıldı.
- **Çekince ölçüsü:** doğru bilgi kuralı çekinceyi gerektirir, ama aynı bölümde art arda üç çekince en çarpıcı cümleyi söndürüyor. Bir kez ve sahnenin başında söylenir.
- **Açılan merak bir okumayla kapanır:** "son cümlesi ne olur?" sorusu "tartışılıyor" ile bitmemeli; en az bir yorum, "bir okumaya göre" diye işaretli.
- **Hassasiyet merceğinin asıl bulguları listede yoktu:** yan yana konan figürlerin çakışması (kucağa giren bacak, karşılaşan profiller, karna gömülü yüz), dik rulo + kol = haç, kapı kirişinde başsız beden. Kural adayı (merkeze): hücre gibi kalabalık iç mekânlarda figür siluetleri birbirine değmez; değecekse ilişki (sarılma, omuz) bilerek çizilir.
- **Kulak da simge olabilir:** yatan başta kulağın "c" çizgisi gülümseme okundu. Sakalsız figürde motorun varsayılan ağzı hafif yukarı kıvrık; ölüm ve bedel sahnelerinde `mouthFlat`.
- **Düzeltme yeni çakışma üretir:** iki düzeltme ilk denemede komşu figürle çakıştı. Düzeltilen her plan ve aynı seti kullanan komşu planlar yeniden kareye bakıldı.

## Kaynak
- **Tablodaki Platon:** Met kaydı üç oturumda okunamadı (429). Almanca Wikipedia'nın dayandığı de Nanteuil monografisi ikinci kaynak oldu. Anlatımın temkinli cümlesi ("genellikle Platon olarak tanımlanır") bu belirsizliği karşılıyor.
- **"Otuz gün":** *Phaidon*'da yok, Ksenophon okunmadı, Diogenes Laertios "birkaç gün" diyor. Sayı verilmedi. Açıklamada da okunmamış kaynağa sayı atfedilmedi.
- **"Baldıran":** *Phaidon* zehrin adını vermiyor; anlatım "zehir" diyor. "Baldıran" yalnız etiket olarak, arama kapısı için kullanıldı.
- **Takvim:** 26 Aralık 2026 cumartesi; brif ve plan "Cuma" yazmıştı. Merkeze bildirildi.
