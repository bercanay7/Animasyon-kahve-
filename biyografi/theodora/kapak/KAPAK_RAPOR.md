# Theodora kapakları: rapor (v5, 13 Aralık 2026; A v3'te kilitlendi)

**Dosyalar:**
- Kapaklar: `kapak_A.jpg` (0,11 MB) ve `kapak_B.jpg` (0,08 MB), ikisi de 1280×720.
- `kapak.html`: film kitaplıklarını film.html ile aynı sırada yükler (yalnız okunur).
- `kapak.js`: `kapakA` ve `kapakB` çizimleri, yazı.
- `kapak_bas.js`: Playwright ve `gorsel/tools/sunucu.js` ile 1920×1080 PNG basar, yazılı ve yazısız.

**Yeniden basmak:**
- `node biyografi/theodora/kapak/kapak_bas.js <klasör> [A|B|AB]`
- Ardından her PNG için `ffmpeg -i X_1920.png -vf scale=1280:720:flags=lanczos -q:v 2 X.jpg`.

Test kareleri depoya girmedi: `/tmp/claude-0/s/844321680690/scratchpad/kapak/test/`.

**Başlık (kesin):** `532'de Ayasofya Yandı, Bedeli Hipodrom Ödedi`. Kapak yazılarında başlığın sözcüğü yok.

## Tur geçmişi
- **v1:** iki kapak görselde aynı fikrin iki yazılışıydı (Neon, `yapim_turlari/kapak1_neon.md`).
- **v2:** A düzeltildi, B "bedel" vaadiyle baştan yapıldı.
- **v3** (Neon v2, `yapim_turlari/kapak2_neon.md`): iki ayrı vaat var; A açık ara tıklatır. Haç, hale, minare ve kan yok. Bu turda A'ya son rötuş yapıldı, B'nin hassasiyet bulguları giderildi.
- **v4** (Neon v3, `yapim_turlari/kapak3_neon.md`): A kilitli, dokunulmadı. B'de yazı ve izler değişti (aşağıda).
- **Satır aralığı:** `ara = px * .98` merkezin ayarı; korundu.

## Kapak A "SÖZ ONDA" (vurgu ONDA): iktidar ve karar
**Vaat:** erkeklerin odasında söz kadına geçiyor. Filmde P003'te karşılanıyor: 7,4 sn mor manto, 8,7 sn başlar döner.

**Görsel:**
- Sağda Theodora: diz üstü, odaya dönük, yüz yok. Başı mermer panonun önünde (kemer içinde değil). Manto tam değerde, diadem var.
- Solda tahtta tek Jüstinyen (`D_just`): koyu dolu siluet, başı Theodora'ya dönük.
- Sağda dikdörtgen değil kemerli pencere; baş bu pencerenin dışında kalıyor.

**v3 rötuşları:**
1. **Jüstinyen'in arkasındaki duvar yarım ton açıldı.** Taht ve Jüstinyen havuz karartmasının üstündeki katmana alındı; tahtın arkalığı ve oturağı seçiliyor. 120 px'te koyu oturan figür okunuyor.
2. **Pencere:**
   - Alev dilleri kaldırıldı.
   - Ufkun hemen üstüne turuncu yangın parıltısı eklendi (`rgba(255,140-150,40-50)` degrade; kırmızı yok).
   - Duman üç sütuna çıktı. Gün batımı değil, yanan şehir okunuyor.

## v5 notu (B; merkezin (b) kararı)
- **İzler:** v4'teki açık dolgu ve koyu kontur kaldırıldı; tebeşir ya da olay yeri konturu okunuyordu. Yerine filmin iz dili geldi: koyu çöküntü, kontursuz, yumuşak kenarlı.
  - Gövde %18 koyu örtüyle kumun kendi tonunun .82'sine iner (1,5 px bulanık). Üst kenarında 4 px yukarı kaymış hafif gölge payı var.
  - Ölçüldü: iz kendi çevresindeki kumdan koyu. Motorun düz `.61` tonu dokulu kumdan açık çıkıyordu, bu yüzden göreli karartma kullanıldı.
- **Siluet:** 532 tuniği; küçük yürüyüş adımı. Etek ucu hafif yarık, iki ayak ucu seçiliyor. Pantolonlu bacak ayrımı (v4) kaldırıldı. Kollar gövde boyunca; kan ve yığın yok.
- **Pencere:** yazı hariç karenin en parlak bölgesi yeniden pencerenin içi (x%86 y%31, L ≥ 157).
  - `odak.py`: 1. tepe Theodora'nın başı (x%79 y%28). Öteki dört tepe yazıda (2./1. 0,74), rozette %0. İkinci beyaz leke yok.
- **Yazı:** "SARAY / KALDI" ve `.98` satır aralığı aynen kaldı. Harf yüksekliği kare %21,5; yazı/zemin farkı +142.
- **Kareler:** `yapim_turlari/kareler/kapak_v5/` altında `kapak_B_odak.png`, `kapak_B_246.png`, `kapak_B_168.png`, `kapak_B_120.png`.
- **Risk:** 120 px'te izler koyu, soluk, yatay lekeler; insan biçimi ancak 168 px ve üstünde seçiliyor. Bu, (b) seçeneğinin bilinen bedeli: ölçülü iz, okunurluktan önce geliyor.

## Kapak B "SARAY / KALDI" (vurgu KALDI): bedel
**Vaat:** saray kaldı, bedeli kumdaki izler ödedi. Başlıkla birleşince karşıtlık kuruluyor: "Saray kaldı, Hipodrom ödedi". Ortak sözcük yok.

**Görsel:**
- Hipodrom tepeden, ıssız kum (`HIPO.tepe`, tribün boş). Kamera yakın (z 1,75); dikilitaş kadraj dışında.
- Arenaya duman düşmüş (`HIPO.dumanPerde`, P007a dili).

**İzler (v4):** beden biçiminde kâğıttan kesilip alınmış boşluk (filmin `KAGIT.yat` iz dili).
- Zeminden açık dolgu (ton .9, kum ~.74), ince koyu kesik kenar.
- Yalnız birleşik dış hat çizildi, iç çizgi yok. İç çizgiler v4'ün ilk denemesinde iskelet ya da tebeşir çizimi okunuyordu.
- Siluet `KISI.yap`'ın pantolonlu yürüyüş duruşu (1920 kiti), 90° yatırılmış. Seçim nedeni:
  - bacak ayrımı, baş ve omuz net çıkıyor;
  - 532 tuniği yatınca "boş elbise / kefen kalıbı" okunuyordu, tırtıklı etek ucu da onunla birlikte gitti;
  - boşlukta giysi ayrıntısı görünmez.
- Kollar gövde boyunca. Kalkık kol ilk denemede selam ya da el sallama okunuyordu.
- Üç iz büyütüldü, ayrı açılarda; birbirine değmiyor, sıra yok. Kan, yığın, tümsek yok.

**Theodora (v3'ten):**
- Büyük dikdörtgen pencere, kemer yok.
- Profilde, öne eğik, başı aşağıda, sola dönük; bakış izlere düşüyor.
- Pencerenin içinde kandil ışığı ve perde kıvrımı var. Mor karedeki tek renk.

**Yazı (v4):**
- "SARAY" (fildişi) ve "KALDI" (mor), iki satır, 330 px; A ile aynı harf boyu.
- O genişletmesi kaldırıldı.
- Bebas'ın Y'sinde kuyruk yok. Satırlar arasında gölge dahil ~89 px boşluk ölçüldü (yazılı ve yazısız karenin farkından): SARAY y 66–304, KALDI y 393–624.

**Filmde karşılandığı yer:** kancada P007a-b (0:19–0:27), P104 (7:12 civarı), P148 (10:17 civarı).

## Sistem
- Yazı sol üstte, figür ya da odak sağda. Bebas Neue 330 px, iki satır. Büyük harfler `trBuyuk` ile basıldı; kapakta ad yok.
- Renkler: fildişi `#F3EAD7`. Vurgu, Theodora'nın morunun koyu zeminde okunan açık tonu `rgb(176,108,206)`; manto `rgb(124,58,150)`.

## Test sonuçları (`araclar/kapak/test_seti.py`, `odak.py`; başlık 13:05 süreyle akış taklidinde)
| Ölçüm | A | B |
|---|---|---|
| Dosya | 1280×720, 0,12 MB | 1280×720, 0,10 MB |
| Harf yüksekliği | kare %21,5 | kare %21,5 |
| Yazı/zemin farkı | +134 | +143 |
| Odak | 1. tepe Theodora'nın başı (x%63 y%28); 2. tepe pencerede yangın parıltısı (2./1. 1,00) | 1. tepe penceredeki Theodora (x%78 y%29); öteki tepeler yazı ve izler |
| Yazı hariç en parlak bölge | x%58 y%40: başın yanı | x%42 y%65: açık izler (pencere içi ikinci) |
| Süre rozeti (x 1440-1874, y 829-1034) | boş (0 yazı pikseli, odak %0) | boş (0 yazı pikseli, odak %0) |
| 246 / 168 / 120 px | yazı, mor siluet ve tahtta Jüstinyen okunuyor | yazı ve pencerede mor Theodora okunuyor; 246 ve 168'de yatan insan izi seçiliyor, 120'de açık soluk biçimler |
| Gri değer, koyu ve açık mobil akış | okunuyor | okunuyor |

## Hassasiyet taraması (`kanal/HASSASIYET.md`, tam boy)
- **Hale ve ikon nişi:** A'da baş panonun önünde. B'de pencere dikdörtgen; baş pencerenin ortasında değil, öne ve aşağı eğik.
- **Uzun başlık:** sütun başın üstünde değil (A).
- **Haç:** yok. B'de pencerede kayıt yok, izlerde kollar düz açılmıyor.
- **Kan:** yok. A'daki yangın turuncu-kehribar; B'de izler kum tonunda koyu çöküntü.
- **Cemaat ve saf:** B'de dik küme yok. Üç iz ayrı açılarda; kalabalık ya da sıra okunmuyor.
- **Ceset, kefen, mumya, mezar:** izler bedenin kendisi değil, açık kâğıt boşluğu (filmin ölüm dili). Bacaklar ayrık, sarılı örtü yok, etek kalıbı yok; tümsek ya da sopa yok.
- **Selam:** kollar gövde boyunca; kalkık kol yok.
- **Minare:** dikilitaş kadraj dışında; A'nın ufkunda kubbe ve kule yok.
- **Yazı:** "SÖZ ONDA" ve "SARAY KALDI" argo, vaaz ya da cinsel okuma taşımıyor. "0 KALDI" (sıfır) okuması yazı değişince ortadan kalktı.
- **Doğru bilgi:**
  - "O kaldı" olgu: Theodora şehirden ayrılmadı.
  - Hipodrom'da ölenlerin sayısı kapakta yok; üç iz sembolik.
  - A, konseydeki sözü iddia etmiyor; çekince filmde G04'te.

## Riskler
- **A'da yangın parıltısı ikinci odak.** Odak aracında başla eşit güçte (2./1. 1,00); göz yine önce mor siluete gidiyor. A kilitli.
- **B'de yazı hariç en parlak bölge izler**, pencere değil. Izlerin okunsun diye zeminden açık olması istendi. Odak aracının 1. tepesi yine Theodora'da. İzler .82'ye indirilirse pencere en parlak olur, ama 120 px'te izler daha da solar.
- **B'de izler 120 px'te soluk açık biçimler.** 246 ve 168'de yatan insan izi açık seçik okunuyor. Konturları tebeşir çizimine yakın; ölçülü, kansız.
- **İz siluetinin kaynağı 1920 kitinin pantolonlu duruşu.** Boşlukta giysi ayrıntısı görünmüyor; dönem okuması beklenmez, ama kaynağı bu.
- **B'de mekân mantığı tam değil:** pencere dışarıdan görülüyor; aşağı eğik profil "dışarı bakıyor" okumasını taşıyor.
- **Kapaklar filmin karesinden birebir alınmadı;** filmin setlerinden yeniden kuruldu.
