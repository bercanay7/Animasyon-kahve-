# Theodora kapakları: rapor (v3, son tur, 13 Aralık 2026)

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

## Kapak B "O / KALDI" (vurgu KALDI): bedel
**Vaat:** o kaldı; kalmanın bedelini kumdaki izler ödedi. Başlık "Bedeli Hipodrom Ödedi" diyor, kapak kalanı ve bedelin izini yan yana koyuyor.

**Görsel:**
- Hipodrom tepeden, ıssız kum (`HIPO.tepe`, tribün boş). Kamera yakın (z 1,75); dikilitaş kadraj dışında.
- Arenaya duman düşmüş (`HIPO.dumanPerde`, P007a dili).
- **İzler (v3):** dik baş-omuz kümeleri cemaat okunuyordu, kaldırıldı. Yerine yere yatmış beden biçiminde üç büyük iz var:
  - `KISI.yap` siluetinin 90° yatırılmış boşluğu, `H_cukur` çöküntüsü; alçak ve geniş, baş ve omuz yatay.
  - Üçü ayrı açıda (8°, −14°, 22°); sıra ya da saf yok.
  - Bacaklar ve kol ayrık, sarılı örtü (kefen, mumya) okunmasın diye.
  - Kan, yığın ya da tümsek yok.
- **Theodora (v3):** sağ üstte büyük dikdörtgen pencere (kemer yok).
  - Profilde, öne eğik, başı aşağıda, sola dönük; bakış çizgisi izlere düşüyor.
  - Önünde bakış payı bırakıldı, pencerenin sağ yarısında.
  - Pencerenin içi düz duvar değil: sağ arkada kandil ışığı, kenarlarda karanlık, sağda vela kıvrımı.
  - Mor karedeki tek renk.
- **Yazı (v3):**
  - Nokta kaldırıldı. İki satır, "O" ve "KALDI"; harf boyu A ile aynı (330 px, kare %21,5–21,7).
  - Tek başına Bebas O'su dar, küçük boyda "0 KALDI" (sıfır) okunuyordu. O yatayda 1,38 kat genişletildi; 120 px'te harf olarak okunuyor.
  - Yazı alanı ekrana sabit koyu degradeyle kararır.

**Filmde karşılandığı yer:**
- Kancada P007a-b (0:19–0:27).
- P104 (7:12 civarı), P148 (10:17 civarı).

## Sistem
- Yazı sol üstte, figür ya da odak sağda. Bebas Neue 330 px, iki satır. Büyük harfler `trBuyuk` ile basıldı; kapakta ad yok.
- Renkler: fildişi `#F3EAD7`. Vurgu, Theodora'nın morunun koyu zeminde okunan açık tonu `rgb(176,108,206)`; manto `rgb(124,58,150)`.

## Test sonuçları (`araclar/kapak/test_seti.py`, `odak.py`; başlık 13:05 süreyle akış taklidinde)
| Ölçüm | A | B |
|---|---|---|
| Dosya | 1280×720, 0,12 MB | 1280×720, 0,08 MB |
| Harf yüksekliği | kare %21,5 | kare %21,7 |
| Yazı/zemin farkı | +134 | +110 |
| Odak | 1. tepe Theodora'nın başı (x%63 y%28); 2. tepe pencerede yangın parıltısı (2./1. 1,00) | 1. tepe penceredeki Theodora (x%78 y%28); öteki tepeler yazı |
| Yazı hariç en parlak bölge | x%58 y%40: başın yanı | x%86 y%31: pencerenin içi (kandil) |
| Süre rozeti (x 1440-1874, y 829-1034) | boş (0 yazı pikseli, odak %0) | boş (0 yazı pikseli, odak %0,2) |
| 246 / 168 / 120 px | yazı, mor siluet ve tahtta Jüstinyen okunuyor | yazı, pencerede mor Theodora ve yatan insan izleri okunuyor |
| Gri değer, koyu ve açık mobil akış | okunuyor | okunuyor |

## Hassasiyet taraması (`kanal/HASSASIYET.md`, tam boy)
- **Hale ve ikon nişi:** A'da baş panonun önünde. B'de pencere dikdörtgen; baş pencerenin ortasında değil, öne ve aşağı eğik.
- **Uzun başlık:** sütun başın üstünde değil (A).
- **Haç:** yok. B'de pencerede kayıt yok, izlerde kollar düz açılmıyor.
- **Kan:** yok. A'daki yangın turuncu-kehribar; B'de izler kum tonunda koyu çöküntü.
- **Cemaat ve saf:** B'de dik küme yok. Üç iz ayrı açılarda; kalabalık ya da sıra okunmuyor.
- **Ceset, kefen, mumya, mezar:** izler bedenin kendisi değil, boşluğu (filmin ölüm dili). Bacaklar ayrık, sarılı örtü yok; tümsek ya da sopa yok.
- **Minare:** dikilitaş kadraj dışında; A'nın ufkunda kubbe ve kule yok.
- **Yazı:** "SÖZ ONDA" ve "O KALDI" argo, vaaz ya da cinsel okuma taşımıyor. "0 KALDI" (sıfır) okuması genişletilmiş O ile giderildi.
- **Doğru bilgi:**
  - "O kaldı" olgu: Theodora şehirden ayrılmadı.
  - Hipodrom'da ölenlerin sayısı kapakta yok; üç iz sembolik.
  - A, konseydeki sözü iddia etmiyor; çekince filmde G04'te.

## Riskler
- **A'da yangın parıltısı ikinci odak.** Odak aracında başla eşit güçte (2./1. 1,00). İstenen yangın kontrastının bedeli; göz yine önce mor siluete ve başa gidiyor.
- **B'deki izler yatan insan biçimi**, yani ölümün doğrudan imgesi. Ölçülü (boşluk, kansız) ama A'dan ağır. Neon'un 120 px'te yeniden bakması önerilir.
- **B'de Theodora'nın bakışı:** pencere içeriden görülüyor; aşağı eğik profil "dışarıya bakıyor" okunsun diye önünde boşluk bırakıldı. Mekân mantığı tam değil: dışarıdan bakan biri onun önünü görürdü.
- **"O" yatayda genişletildi;** Bebas'ın kendi O'su değil.
- **Kapak filmin karesinden birebir alınmadı;** filmin setlerinden yeniden kuruldu.
