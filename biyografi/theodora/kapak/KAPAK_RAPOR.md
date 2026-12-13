# Theodora kapakları: rapor (v2, 13 Aralık 2026)

**Dosyalar:**
- Kapaklar: `kapak_A.jpg` (0,11 MB) ve `kapak_B.jpg` (0,08 MB), ikisi de 1280×720.
- `kapak.html`: film kitaplıklarını film.html ile aynı sırada yükler (yalnız okunur).
- `kapak.js`: `kapakA` ve `kapakB` çizimleri, yazı.
- `kapak_bas.js`: Playwright ve `gorsel/tools/sunucu.js` ile 1920×1080 PNG basar, yazılı ve yazısız.

**Yeniden basmak:**
- `node biyografi/theodora/kapak/kapak_bas.js <klasör> [A|B|AB]`
- Ardından her PNG için `ffmpeg -i X_1920.png -vf scale=1280:720:flags=lanczos -q:v 2 X.jpg`.

Test kareleri depoya girmedi: `/tmp/claude-0/s/844321680690/scratchpad/kapak/test/`.

**Başlık:** `532'de Ayasofya Yandı. Gemiye Biner miydin?` (merkezin seçimi). Kapak yazılarında başlığın sözcüğü yok; "kaç-" ve "gemi" de yok.

## v1'den v2'ye
- **Neon'un okuması** (`yapim_turlari/kapak1_neon.md`): A daha çok tıklatır. Ama iki kapak görselde aynı fikrin iki yazılışıydı: aynı mor sırt, aynı pencere, aynı düzen. B'deki gemi terazi, mancınık ya da buhurdan okunuyordu.
- **A kaldı, üç düzeltme aldı.**
- **B baştan yapıldı.** Vaat artık filmin kendi bakışı: **bedel**.
- **Satır aralığı:** `ara = px * .98` merkezin ayarı; korundu.

## Kapak A "SÖZ ONDA" (vurgu ONDA): iktidar
**Vaat:** erkeklerin odasında söz kadına geçiyor. Kompozisyon "A, B'yi etkiliyor". Filmde P003'te karşılanıyor: 7,4 sn mor manto, 8,7 sn başlar döner.

**Düzeltmeler:**
1. **Danışmanlar:** ince açık konturlu üç danışman kalktı. Yerine tek, net Jüstinyen var:
   - tahtta oturuyor, koyu dolu siluet (`D_just`, tablion yanda);
   - başı Theodora'ya dönük;
   - arkasında sıcak duvar ışığı var, siluet zeminden ayrılıyor.
   - 120 px'te koyu oturan figür olarak seçiliyor.
2. **Pencere:** dumanlı gök, ufukta kehribar. Alevler uzakta, çatıların üstünde. Kubbe yok, kırmızı yok.
   - İlk denemede alevler çatı hattının altındaydı; pencere ocak gibi okunuyordu, alevler yukarı alındı.
3. **Baş:** ışıklı kemerin içinde değil, mermer panonun önünde. Pencere sağa kaydı.
   - Ara denemede sütun başın tam üstündeydi. 168–246 px'te uzun beyaz başlık (fes ya da kavuk gibi) okunuyordu; sütun sola alındı.

## Kapak B "O KALDI." (vurgu KALDI): bedel
**Vaat:** o kaldı; kalmanın bedelini kumdaki izler ödedi. Cevap (kim ödedi, kaç kişi) saklı. Başlık "Gemiye biner miydin?" diye soruyor, kapak onun kaldığını ve bedelin görüntüsünü veriyor.

**Görsel:**
- Hipodrom tepeden (`HIPO.tepe`). Kum P104'ün son hâli: `H_KUM` kümeleri `KAGIT.yat` ile yatmış, yerlerinde `H_cukur` izleri. Kan yok, yığın yok.
- Kamera arenanın sağ yarısına yakın: z 1,75. Dikilitaş kadraj dışında.
- Tribün boş. `H_tribunTepe` kullanılmadı: dolu baş sıraları canlı seyirci okunuyordu.
- Sağ üstte saray duvarı kâğıdı, dikdörtgen ışıklı pencere. Kemer yok (hale okunmasın).
- Pencerede bel üstü, mor mantolu, diademli Theodora; kuma, sola bakıyor. Karedeki tek renkli nesne o.

**Filmde karşılandığı yer:**
- P104 (7:12 civarı), P148 (10:17 civarı).
- Kancada P007a-b (0:19–0:27), yani ilk 30 sn. Theodora'nın kaldığını film açılışta söylemiyor, sonda veriyor; kapak bu cevabı önden veriyor (riskler).

## Sistem
- Yazı sol üstte, figür ya da odak sağda.
- Bebas Neue 330 px: A'da 2 satır, B'de tek satır. Büyük harfler `trBuyuk` ile basıldı; kapakta ad yok.
- Renkler: fildişi `#F3EAD7`. Vurgu, Theodora'nın morunun koyu zeminde okunan açık tonu `rgb(176,108,206)`; manto `rgb(124,58,150)`.
- B'de yazı alanı ekrana sabit koyu degradeyle kararır. Kum üstünde değil, gölgede okunur.

## Test sonuçları (`araclar/kapak/test_seti.py`, `odak.py`)
| Ölçüm | A | B |
|---|---|---|
| Dosya | 1280×720, 0,11 MB | 1280×720, 0,08 MB |
| Harf yüksekliği | kare %21,5 | kare %21,5 |
| Yazı/zemin farkı | +138 | +119 |
| Odak | baş 1. tepe (x%63 y%28); öteki tepeler yazı | 1. tepe yazı (KALDI); yazı dışındaki tepe pencerede Theodora |
| Yazı hariç en parlak bölge | x%62 y%40: başın yanı, pano ışığı | x%75 y%29: saray penceresi |
| Süre rozeti (x 1440-1874, y 829-1034) | boş: yazı 0 piksel, odak %0 | boş: yazı 0 piksel, odak %0 |
| 246 / 168 / 120 px | yazı, mor siluet ve oturan Jüstinyen okunuyor | yazı okunuyor; pencere ve mor leke 120'de seçiliyor; izler doku olarak kalıyor |
| Gri değer, koyu ve açık mobil akış | okunuyor | okunuyor |

## Hassasiyet taraması (`kanal/HASSASIYET.md`, tam boy)
- **Hale ve ikon nişi:**
  - A'da baş panonun önünde; kemer başı çevrelemiyor.
  - B'de pencere dikdörtgen, baş pencerenin sol yarısında. Başın üstünde parlak oval yok.
- **Uzun başlık:** sütun başın üstünden alındı (A, ara deneme).
- **Haç:** A'da sütun ve pano çizgileri başın arkasında artı kurmuyor. B'de pencere kayıtsız, düz.
- **Kan:** yok. A'daki kehribar turuncu-sarı, kırmızı değil. İzler kum tonunda koyu çöküntü.
- **Mezar, ceset, yığın:** yok. İzler kümelerin kendi siluet boşluğu; tümsek, sopa ya da yatan beden yok.
- **Minare:** dikilitaş kadraj dışında. Ufukta kubbe ve sütun yok.
- **Cemaat:** izler dağınık öbekler; aynı yöne dizili sıra yok.
- **Yazı:** "SÖZ ONDA" ve "O KALDI." argo, vaaz ya da cinsel okuma taşımıyor.
- **Doğru bilgi:**
  - "O kaldı" olgu: Theodora şehirden ayrılmadı.
  - Konseydeki söz Prokopios'un anlatısı. A bunu iddia etmiyor, sözün ona geçtiğini gösteriyor; çekince filmde G04'te.

## Riskler
- **B'de izler 120 px'te bulut, taş ya da koyun okunabilir.** İzleri filmdekinden bir kademe koyu yaptım (`H_cukur` .5), çöküntü gibi dursunlar diye. Tam boyda baş ve omuz çıkıntıları seçiliyor, küçükte doku kalıyor. Merkezin ve Neon'un küçük boyda bakması gerekir. Yedek: kamerayı daha yakına almak (daha az, daha büyük iz).
- **B'de Theodora 120 px'te küçük bir mor leke.** Bu bilerek: bedel önde, o uzakta. Ama Fable'ın "ilk karede mor kadın" notunu A daha güçlü karşılıyor.
- **B'de odak yazıda toplanıyor.** Yazı dışındaki odak ve en parlak nokta penceredeki Theodora. Kum ortası ikinci açık alan; havuzla karartıldı ama boş değil.
- **"O KALDI." başlığın sorusunun cevabını önden veriyor.** Saklı kalan, bedeli kimin ödediği. Kapak sisteminin "cevabı sakla" ilkesine A daha yakın.
- **A'da kehribar, morun yanında ikinci renk alanı.** Merkezin isteğiyle eklendi; doygunluğu manto morunun altında tutuldu.
- **Kapak filmin karesinden birebir alınmadı.** A'da manto tam değerde, odada tek Jüstinyen var. Filmin setinden yeniden kuruldu.
