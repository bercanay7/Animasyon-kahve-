# Truva Atı: geriye bakış (24 Aralık, teslimde tamamlanacak)

## İşleyen
- **Tek gerçek nesneden dünya kurmak.** Bütün film 1530-40 tarihli bir mine levhanın (CC0) içinde geçer; öteki levhalar ustanın kopyaladığı 1502 baskılarından aynı dille boyandı. Gerçek nesnenin fotoğrafı hem malzeme ölçüsü hem taze göz için referans oldu.
- **İş bölümü iki dalga:** önce varlık ekipleri (levha, kesik, portre, atın içi, altın masal), sonra sahne ekipleri. Her sahne ekibi aynı üç belgeyi okudu: `film/REHBER.md` (dünya), `film/SAHNE.md` (sözleşme, sahne sınırı tablosu), `film/SAHNELER.md` (sahnenin oyunu ve "imza an"). Sınır tablosu sayesinde komşu sahneler birbirini beklemeden yazıldı.
- **"Her sahne bir oyun olsun" cümlesi** kamera gezintisini bitirdi: bekçinin sakalı çentiklerle uzar, dev toynağa sopa vurulur, yıldızlar parmak uçlarından gemiye döner.
- **Söze bağlı zaman:** bütün anlar `A('E05@yalan')` biçiminde. Gerçek seslendirme gelince hiçbir sahne elle kaydırılmadı.
- **Kapakta iki aşama:** karanlıkta gözler telefonda hızlı okundu ama "çizgi film" bulundu; kalabalık yüzler iyi anlattı ama okunmadı. Kazanan ikisinin birleşimi: karanlık delikte tek büyük yüz ve tek hareket (parmak dudakta), 4-0.

## Pahalıya öğrenilen
- **On ekip aynı anda kullanım sınırını bir saatte doldurdu** (iki kez). İş kaybolmadı, ama gece yarısı durdu. Bir dahaki sefere en çok dört beş ekip birden; uzun geceye girerken önce bitmeye en yakın sahneler.
- **Kukla bükmesi mozaik yapıyordu:** `cv2.warpAffine` ara değeri 1/32 hücre adımıyla okur; kaba ızgara büyüyünce 6 piksellik kareler çıktı. Çözüm `motor.incelt`.
- **Hızlı dalışta basamak:** 6 örnekli yakınlaşma bulanıklığı kenarları çoğaltıyordu; 5x5 iki geçişle düzeldi.
- **Atın içi iki kez yapıldı:** ilk hali "plastik, mobil oyun" okundu. Fark parlaklıkta: geniş yumuşak parlama ucuz, tuğla tuğla altın ve tarama çizgisi mine gibi durur.
- **Sağrıdaki tek çizgi** küçük boyda kalça okundu; kapak ve taramayla hacme dönüştü. Aynı şey kapakta atın göğsünde çıktı, gölgeye alındı.

- **Saniyede bir kareli pafta tek karelik kusuru göstermez.** Sahne ekipleri "baktık, temiz" dedi; sayısal tarayıcı (`araclar/denetim/sicrama.py`) on iki gerçek kusur buldu: tek karelik zum bulanığı, bir karede tamamlanan tapınak, bir karede yok olan burgu, çocuk, kız ve kol, kadraja birden giren at. Ortak neden iki tane: iki planı `if t < an` ile bitiştirmek ve kalabalıktan kişiyi `continue` ile silmek. Yeni sahnede plan devri ya hızlı kamerayla ya erimeyle, kişinin çıkışı ya eğilerek ya kadraj dışına yürüyerek olur.
- **Kamera yakınlaştıkça bölünme sayısı değişen gövde titrer** (yılan): dilim sayısı ekrandaki boydan değil yolun boyundan hesaplanır. Dar kıvrımda (yarıçap gövde yarısından küçükse) doku katlanır, kıvrım açılır.
- **540p'de temiz görünen kare 1080p'de yama gösterebilir:** fısıltı planında figürler 8 kat büyüyünce tamamlanmış yerlerin dikişleri kare kare çıktı. Son çizimden önce her sahneden 1:1 kesit bakılır.
- **Düz kutu bulanıklığı parlak noktaları tireye çevirir;** hareket çekirdeği yumuşak pencere olunca hızlı kareler fotoğraf gibi durdu.

## Yeniden üretim
- Motor ve sahneler depoda (`film/`). Levha piramitleri ve kesikler depoda değil (toplam 9 GB); üretim komutları her `*_mine.py`, `*_yap.py` dosyasının başında. Kaynak görseller `VARLIKLAR.md`'de.
