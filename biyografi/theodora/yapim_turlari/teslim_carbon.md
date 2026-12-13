[video.mp4](file:///tmp/claude-0/agy/izle.K6pW/video.mp4) dosyasını doğrudan **görüntü + ses** olarak aldım (10:44 tam ses kuşağı ve `00:00`–`10:43` arasında **1 kare/sn** örneklenmiş görüntü kareleri). Görüntü 1 kare/sn örneklendiği için tam saniye aralarına düşebilecek saniye altı (tek karelik) görsel sıçrama/siyah kare ihtimalinden %100 emin olamam; ses kuşağını ise kesintisiz dinledim.

### Kanıt (Kelimesi Kelimesine)
* **İlk cümle (`00:01–00:02`):** *"Şehir beş gündür yanıyor."*
* **Son cümle (`10:28–10:32`):** *"Kalmanın bedelini başkaları ödeyecekse, sen gemiye biner miydin?"*

---

### Yayını Engelleyebilecek Bulgular

1. **`08:40–08:41` — Başsız gövde (Hassasiyet)**
   * **Ne:** *"Gece geç saatte imparator tahtından kalkıp dolaşırken başı bir anda kaybolmuş, sonra yerine gelmiş."* anlatımı sırasında Jüstinyen'in başı ~2 saniye boyunca kayboluyor ve karakter odada yürüyen **başsız bir gövde** silüeti olarak gösteriliyor (`08:42`'de başı geri geliyor).
   * **Neden:** Hassasiyet listesinde **"başsız gövde"** açıkça yasaklı sayılmış ve bilerek bırakılan istisnalar arasında belirtilmemiş.

2. **`09:59` (ve sınırda `09:18–09:19`) — Alt banda (altyazı yerine) giren ekran yazısı (Ekran yazıları)**
   * **Ne:** İki parşömen şeridinin karşılaştırıldığı sahnede alttaki şeridin altına yazılan **`hükümdarlık`** (`09:59` karesinde; 1 kare/sn örnekleme nedeniyle ~1 sn civarı ekranda kaldığı görülüyor) yatayda tam ortada ve dikeyde ekranın alt ~%15–21 bandında yer alıyor. Ayrıca `09:18–09:19`'daki **`1623`** damgasının alt kenarı da ekranın alt ~%16 seviyesine kadar iniyor.
   * **Neden:** **`hükümdarlık`** doğrudan YouTube altyazı bandının (`alt bant`) tam ortasına düştüğü için altyazı açıkken yazının üstü kapanacaktır (`1623` ise iki satırlı/geniş altyazıda alt kenardan çakışma sınırında).

3. **`06:30` — Bozuk/yanlış okunan özel ad (Anlatım)**
   * **Ne:** *"Belisarius locaya, Hipatios'a gitmek istiyor."* cümlesinde, videonun diğer tüm yerlerinde (`04:41`, `04:43`, `07:07`, `07:30`) net biçimde **"Hipatyos"** olarak okunan ad burada **"Hipatrus'a" / "Hipatyus'a"** gibi yuvarlanarak (`o` yerine `u` ve bulanık ünsüz geçişiyle) okunmuş.
   * **Neden:** Aynı adın videodaki diğer dört okunuşuyla tutarsız ve anlaşılması güç/hatalı duyuluyor.

4. **`00:51–01:00`, `01:13–01:16`, `03:35–03:37`, `03:44–03:50`, `06:12–06:16` — Bayrak/flama görselleri (Hassasiyet — kapsamından emin değilim)**
   * **Ne:** Hipodrom takımlarını (Yeşiller ve Maviler) temsilen gönder ucunda düz, sembolsüz açık ve koyu renkli bayrak/flamalar kullanılmış (özellikle `00:58–01:00` ve `01:13–01:16`'da büyük dikdörtgen ve çatal kuyruklu bayraklar; diğerlerinde kalabalığın salladığı üçgen flamalar).
   * **Neden:** Hassasiyet listesinde **"bayrak"** istisnasız yazılmış. Kural yalnızca ulusal/armalı bayrakları hedefliyorsa sorun olmayabilir; ancak gönderli her türlü bayrak görselini kapsıyorsa bu sahneler kurala takılır (kapsamından emin olmadığım için belirtiyorum).

*(Not: 1. Teknik kategorisinde ses-görüntü kayması, ses kopması/tık/bozulma, beklenmedik sessizlik veya 1 kare/sn örneklemede görünen siyah/donmuş kare saptanmadı; ekran yazılarında Türkçe harf veya yazım hatası yok.)*

---
## Merkezin doğrulaması (13 Aralık)
Son render: ca3a64cf (görüntü 084ad78a + HYPATIOS c1185135, son miks sha256 f1aaf72c…), 644,0 sn, −14,0 LUFS. Dört bulgunun dördü de engelleyici değil:
1. **P125 "başsız gövde": yanlış.** 5 fps'te (519,8–522,4 sn) figür bütün olarak, başıyla birlikte gölgeye karışıyor; koyu siluette baş seçiliyor. Dördüncü kez gelen iddia, her seferinde karede yanlış.
2. **Alt bant: yanlış.** `hükümdarlık` alt kenarı y=836 (599,3 sn), `1623` damgası y≈730–850; ikisi de 880'in üstünde.
3. **6:30 "Hipatios'a":** bilinen ses dokusu (yama ya da kesme yok); yeniden seslendirme kredi ister, bırakıldı (merkez kararı).
4. **Bayraklar:** düz, sembolsüz takım flamaları; bayrak kuralı ülke bayrağı okuması ve Türk bayrağı içindir. Kapsam dışı.
**Teslim taraması geçti.**
