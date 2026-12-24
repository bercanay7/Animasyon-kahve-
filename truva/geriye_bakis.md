# Truva Atı: geriye bakış (24 Aralık, teslimde tamamlanacak)

## İşleyen
- **Tek gerçek nesneden dünya kurmak.** Bütün film 1530-40 tarihli bir mine levhanın (CC0) içinde geçer; öteki levhalar ustanın kopyaladığı 1502 baskılarından aynı dille boyandı. Gerçek nesnenin fotoğrafı hem malzeme ölçüsü hem taze göz için referans oldu.
- **İş bölümü iki dalga:** önce varlık ekipleri (levha, kesik, portre, atın içi, altın masal), sonra sahne ekipleri. Her sahne ekibi aynı üç belgeyi okudu: `film/REHBER.md` (dünya), `film/SAHNE.md` (sözleşme, sahne sınırı tablosu), `film/SAHNELER.md` (sahnenin oyunu ve "imza an"). Sınır tablosu sayesinde komşu sahneler birbirini beklemeden yazıldı.
- **"Her sahne bir oyun olsun" cümlesi** kamera gezintisini bitirdi: bekçinin sakalı çentiklerle uzar, dev toynağa sopa vurulur, yıldızlar parmak uçlarından gemiye döner.
- **Söze bağlı zaman:** bütün anlar `A('E05@yalan')` biçiminde. Gerçek seslendirme gelince hiçbir sahne elle kaydırılmadı.
- **Kapakta iki aşama:** karanlıkta gözler telefonda hızlı okundu ama "çizgi film" bulundu; kalabalık yüzler iyi anlattı ama okunmadı. Kazanan ikisinin birleşimi: karanlık delikte tek büyük yüz ve tek hareket (parmak dudakta), 4-0.

## Pahalıya öğrenilen
- **On ekip aynı anda kullanım sınırını bir saatte doldurdu** (üç kez; üçüncüsünde bu satırı okumadan on iki ekip açtım ve üç saat kimse fark etmeden durdu). Bir dahaki sefere en çok dört beş ekip birden, önce bitmeye en yakın sahneler; uzun işte sınırın açılacağı saate kendini uyandıracak bir hatırlatma kurulur (`send_later`).
- **Kukla bükmesi mozaik yapıyordu:** `cv2.warpAffine` ara değeri 1/32 hücre adımıyla okur; kaba ızgara büyüyünce 6 piksellik kareler çıktı. Çözüm `motor.incelt`.
- **Hızlı dalışta basamak:** 6 örnekli yakınlaşma bulanıklığı kenarları çoğaltıyordu; 5x5 iki geçişle düzeldi.
- **Atın içi iki kez yapıldı:** ilk hali "plastik, mobil oyun" okundu. Fark parlaklıkta: geniş yumuşak parlama ucuz, tuğla tuğla altın ve tarama çizgisi mine gibi durur.
- **Sağrıdaki tek çizgi** küçük boyda kalça okundu; kapak ve taramayla hacme dönüştü. Aynı şey kapakta atın göğsünde çıktı, gölgeye alındı.

- **Saniyede bir kareli pafta tek karelik kusuru göstermez.** Sahne ekipleri "baktık, temiz" dedi; sayısal tarayıcı (`araclar/denetim/sicrama.py`) on iki gerçek kusur buldu: tek karelik zum bulanığı, bir karede tamamlanan tapınak, bir karede yok olan burgu, çocuk, kız ve kol, kadraja birden giren at. Ortak neden iki tane: iki planı `if t < an` ile bitiştirmek ve kalabalıktan kişiyi `continue` ile silmek. Yeni sahnede plan devri ya hızlı kamerayla ya erimeyle, kişinin çıkışı ya eğilerek ya kadraj dışına yürüyerek olur.
- **Kamera yakınlaştıkça bölünme sayısı değişen gövde titrer** (yılan): dilim sayısı ekrandaki boydan değil yolun boyundan hesaplanır. Dar kıvrımda (yarıçap gövde yarısından küçükse) doku katlanır, kıvrım açılır.
- **540p'de temiz görünen kare 1080p'de yama gösterebilir:** fısıltı planında figürler 8 kat büyüyünce tamamlanmış yerlerin dikişleri kare kare çıktı. Son çizimden önce her sahneden 1:1 kesit bakılır.
- **Düz kutu bulanıklığı parlak noktaları tireye çevirir;** hareket çekirdeği yumuşak pencere olunca hızlı kareler fotoğraf gibi durdu.

- **Bir hile fark edilmeye bağlıysa sessizde ve telefonda denenir.** Videonun "donması" filmin sürprizini taşıyordu; beş gözden üçü fark etmedi, çünkü donmadan önce zaten her şey durgundu ve 0,9 saniye sürüyordu. Donma sözcüğün ortasına, yarım kalmış bir hareketin üstüne ve 1,4-1,7 saniyeye taşındı.
- **Savrulma dili bir süre sonra çamur olur.** Filmin %14'ü okunmayan kareydi, ortalama üç saniyede bir. Tek tek planlarla uğraşmak yerine motor düzeltildi: hızlı geçiş en çok beş kare, uzak atlama düz kesme (`motor.yol`), ölçer `araclar/denetim/camur.py`.
- **İmza ses sentezle olmadı.** Kiplerden yapılan "metal" ne denenirse denensin gitar teli ya da davul duyuldu. Gerçek kayıtla (CC0 metal vuruşu, yavaşlatılmış, altında gerçek tahta gövde) ilk saatte çözüldü. Yargıç olarak yerel etiketleyici (AST ve CLAP) işe yaradı; küçük dil modeli iki sesten hep son dinlediğini seçiyordu.
- **Zemin bir karede bulanıyorsa kadraj kaynağın dışına taşmıştır.** Yanan şehir filmde üç saniye çamur gibi duruyordu ve üç kör göz de "yangın" diye geçti: kamera levhanın sol kenarını 1-10 piksel aşınca `Levha.sec` uygun düzeyi bulamayıp en kaba olanı seçiyordu. Çerçevedeki küçük tabloda da aynısı vardı. `sicrama.py`nin "tek karede geniş ama zayıf değişim" satırı ele verdi. Düzeltme `motor.py`de tek satır; tarama `film/arac/kenar_tara.py`.
- **Kısık söz telefonda kaybolur:** "Duydun mu?" ve "Sonu şu." çok alçaktı; satır başına kazanç (`miks.SOZ_KAZANC`) eklendi.

- **Yakın plan, uzak planın büyütülmüşü değildir.** Eşik sahnesinde ipi çekenler uzaktan iyi duruyordu; aynı kuklalar yakında kâğıt bebek oldu. Dört yakın plan levhanın kendi insanlarıyla (gövde, omuz, yaka, boyun aynı elden) ayrıca kuruldu ve filmin en iyi kalabalık planları oldu.
- **Önce kör bakış, sonra 1080p.** 176 dilimin hepsini çizdikten sonra üç göze baktırdım; bulduklarıyla dilimlerin yarısı yeniden çizildi. Son kör bakış 540p taslakta yapılır, tam çizim ondan sonra başlar.
- **Zaman tablosuna dokunmadan süre uzatmak:** donmaların kısa kaldığı en son anlaşıldı. `zaman.json` değişse bütün dilimler geçersiz olurdu; donmuş kare ve tam sessizlik kurguda eklendi (`film/uzat.py`), altyazı ve bölümler aynı tablodan kaydı.

## Kör eleştiri nasıl işe yaradı
- Filmi yapmamış beş göz 540p sessiz taslağa ayrı görevlerle baktı (görüntü yönetmeni, sıradan izleyici, telefon, hareket ve süreklilik, simge). Birbirini tutan bulgular karede doğrulandı, sahnelere bölünüp sahne ekiplerine "ne görmek istiyoruz" cümlesiyle verildi. Dördünün birden beğendiği yerler "dokunma" listesine girdi.
- **Üçüncü tur da boşa gitmedi.** İki turdan sonra "bitti" dediğim filmde yeni üç göz öpüşen gölge, kasık hizasında esir, sırıtan dinleyenler ve iki kafalı sarılma buldu. Yapanlar bu karelere defalarca bakmıştı; bulguların neredeyse hepsi ilk bakışta görülen yanlış okumalardı.
- **Dördüncü bakışta düzeltmelerin yarısı silmekti.** Sarmal bukle, bıçak gölgesi, babanın ayağındaki köpek, üçgen aralıktaki tek göz, çocuğun göğsündeki yeşil öbek: hepsi sonradan eklenmiş ya da baskıdan kalmış ayrıntılardı, kalkınca kare düzeldi. Yanlış okunan şeye yeni bir şey eklemeden önce o olmadan bak.
- **Yakın plan için uzak planı büyütme** dersi açılışta da çıktı: "Truvalılar aptal mıydı?" sorusunun üç yüzü baskının dokuz kat büyütülmüşüydü ve kâğıt maske duruyordu; levhanın iki insanı ve boyalı kral portresiyle yirmi dakikada düzeldi (`film/s_A_soru.py`).
- En iyi fikirlerin çoğu bu turda çıktı: resmin kaynağı olan 1502 sayfası (159r) araştırma klasöründe duruyordu, kimse onu sahne olarak görmemişti. **Kaynağın kendisi çoğu zaman en iyi sahnedir;** varlık toplarken sayfanın yazısına da bakılır.

- **Birleştirmeden önce paketi işi yapmamış gözler okudu** (24 Aralık gecesi): videoda değil pakette hata çıktı. Bir altyazı öbeği bir saniye erken kapanıyordu (süre milisaniyeye değil saniyeye yuvarlanmıştı), açıklamadaki bir cümle kaynağa bakılmadan yazılmıştı ("gece resminde herkesin adı var"), sabit yorum sürprizi ele veriyordu. Teslimden önce `araclar/denetim/altyazi_boslugu.py` çalıştırılır; açıklamadaki her olgu cümlesi filmdekiler gibi kaynağında görülür.

- **Kullanıcının tepkisi (25 Aralık gecesi):** "hayatımın şokunu yaşadım, inanılmaz olmuş". Donmalara gerçekten kandı: videonun takıldığını sanıp bildirecekti, sonra film "bu video dört kez durdu" deyince anladı. "Bir an bile bitsin istemedim, hem izlemesi hem dinlemesi süper." Ders: izleyicinin başına gerçekten bir şey getiren ve sonra onu söyleyen kurgu, anlatılan her sürprizden güçlü. Tek gerçek levhanın içinde gezme fikri zevk eşiğini geçti; izleyicinin tepkisi ayrı ölçülecek (pazar analizi).

## Yeniden üretim
- Motor ve sahneler depoda (`film/`). Levha piramitleri ve kesikler depoda değil (toplam 9 GB); üretim komutları her `*_mine.py`, `*_yap.py` dosyasının başında. Kaynak görseller `VARLIKLAR.md`'de.
