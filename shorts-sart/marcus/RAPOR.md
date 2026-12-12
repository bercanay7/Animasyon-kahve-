# Marcus Shorts: rapor (11 Aralık 2026)

"Marcus Aurelius Bunu Hiç Söylemedi": dikey Shorts, 43,4 sn, 1080×1920, 30 fps. Yayın 21 Aralık 20:00 (`yayin.md`). Kredi harcanmadı: ses hazırdı (`vo/vo.mp3`), müzik ve efektler numpy sentezi.

## Yapılanlar
- **Hat:** Sokrates dikey hattının iskeleti (`index.html`, `core_dikey.js`, `kurgu.js`, `zaman.js`, ortak `shorts-sart/lib/sart.js` ve `tools/`) + Marcus filminin fresk motoru (`filozoflar/marcus/lib`: fresk/, film.js, ilkel.js, marcus.js; `s1/cadir.js` yalnız `s1ortak` yardımcıları için, filmin plan kayıtları süzülür). `core_dikey.js` filmin `fresk/core.js`'i, yalnız W×H 1080×1920. Ortak dosyalara (sart.js, tools/, filmin lib'i) dokunulmadı.
- **Zaman:** `tools/zaman.py`. Cümle zamanları ve anahtar kelimeler `vo/cumleler.json`'dan; öteki kelimeler sesin enerji eğrisinden hece ağırlığıyla kestirildi (Whisper yok, Scribe kredi ister). Cümle sonları enerjiden (json'daki sonlar ardındaki duraklamayı da içeriyordu; son sözcük 42,91'de biter). Sapma ±0,15 sn mertebesinde; altyazı vurgusu ve sözcüğe bağlı eylemler için yeterli.
- **Planlar** (`sahneler.js`; hepsi dikey için kuruldu, hiçbiri kırpma değil; her plan ilk saniyeden kamerayla hareket eder, freezedetect 1 sn'lik donma bulmadı):

| Plan | Ölçek | Cümle / kelime | Ne |
|---|---|---|---|
| P01 | orta | S01 (ilk kare) | Roma duvarı, krem sıva pano: kazınmış "ASLAN, / KOYUNLARIN / FİKRİNİ / UMURSAMAZ" + "— MARCUS AURELIUS" + çocukça aslan |
| P02 | yakın | S02–S03 | kamera imzaya iter; "söylemedi"de kırmızı boya çizgisi imzanın üstünden; "Game"de altına kırmızı boyayla GAME OF THRONES, 2011 |
| P03 | orta | S04 | ikinci duvar (okra pano): güneş çizimi kazınır, "Sabah"tan itibaren söz kelime kelime kazınır |
| P04 | yakın | S05 | imzaya kesme: "Bu da"da kırmızı çizgi, "1914'te"de 1914, "Amerikan"da ABD'DE BİR DERGİ |
| P05 | geniş | S06 | şafak öncesi Tuna kıyısı, tek ışıklı çadır |
| P06 | orta | S07 | çadır (filmin A01'i dikey): Marcus taburede öne eğik; "tut"ta eli ruloya, "Bir insanın"da doğrulur, "kalkıyorum"da başı kalkar; künye KENDİME DÜŞÜNCELER V.1 |
| P07 | yakın | S08 | defter açılır: ilk sütun V.1'in bilinen açılışı, rulo açılınca ikinci sütun (devamı) |
| P08 | orta | S09 | iki fresk pano üst üste: sikke sayan ('Para'), boş basamaklara bakan şöhret meraklısı ('şöhret'), 'yemek'te ikisi birden: el sürülmemiş tabaklar, 'uyku'da gece koyulaşır |
| P09 | geniş | S10 | ordugâhta şafak: Marcus açık havada masada, tek davacı 'insanlar'da tableti bırakır; arkada kazan karıştıran, at ve seyis; 'ucuz'da Marcus başını kaldırır, ışık yayılır |
| P10 | ayrıntı | S11 | defter sarılır, kandil kısılır |
| P11 | orta | S11 'söylemediği' → son | duvar 1'e dönüş (imza çizgisiz); kamera ilk karenin kadrajına varır; "YARIN: / KİMSEYE AÇMADIĞI DEFTER" |

- **Duvar yazısı:** Cinzel (depodaki `fonts_metin.css`, latin-ext: İ noktası, Ş, Ç, Ğ, Ü doğru), %80 daraltılmış rustik büyük harf; harf harf küçük dönme ve kayma, oyuk koyu + alt kenarda ışık, aşınma beneği. Düzeltmeler taze kırmızı boya (#C2412A), Bebas. Yer adı yok. Yunanca satırlar filmin dipinto harfleriyle, Leopold 1908 (kamu malı) V.1'den (`kaynak/metin/...` 00260, 00262).
- **Altyazı:** sart.js (Bebas 96 px, y 1372, ≤ 3 sözcük, konuşulan sözcük vurgu renginde), metin cumleler.json ("1914'te" rakamla). Bilerek gizli: S01 (0–3 sn) ve S04 "Sabah"tan sonu (10,98–15,5 sn); o anda okunan söz duvarda yazılı.
- **Müzik:** `audio/score.py` (filmin motoru ve motifleri; beste ve efektler Shorts'a özgü). Re merkezli Dor: alçak dron, tek teller, her kırmızı düzeltmede boğuk beşli (DÜZELTME), kandil pedi, DEFTER "Bir insanın işine kalkıyorum"da tam, 'bilinir' ve 'geliyor?'da SORU, 'insanlar'da GÜNEŞ tohumu, 'ucuz'da ÖDÜL kesik, duvara dönüşte DEFTER yarım (Re'ye dönmez). Efektler: kazıma, fırça, ırmak, kandil, papirüs, sikke. Telifli müzik ve dizinin müziği yok. Döngü: ilk 20 ms'de açılır, son 0,8 sn'de söner. Motif çizelgesi `audio/motifler.txt`.
- **Kapak A:** `kapak/kapak_a.jpg` (1080×1920, 0,30 MB; `tools/kapak.js`): ilk kare 260 px aşağıda, üstte koyu bant ve Bebas "BUNU HİÇ / SÖYLEMEDİ" (fildişi + kırmızı vurgu). 270×480 ve 120×213'te okunuyor.
- **Kareler:** `kareler/P01…P11_*.jpg` (her plandan bir kare, render edilmiş mp4'ten).

## Süre ve render
- Süre 43,40 sn (ses 43,20 sn + 0,2 sn sessiz kuyruk: son sözcük 42,91'de biter, son yazı ve müziğin sönüşü için). 1302 kare.
- Render: `node /home/…/shorts-sart/tools/render.js shorts-sart/marcus shorts-sart/marcus/marcus_shorts.mp4` (3 işçi, mb 4): kareler 112 sn, kare başı ~0,07 sn (mb 1). Dosya 31,5 MB. H.264 CRF 18, BT.709 etiketleri, AAC 256k, ses dili tur.

## Ses ölçümü
- Anlatım −24,5 LUFS, müzik −15,4 LUFS → müzik kazancı −20,1 dB (anlatımın 11 LU altı; `tools/miks.py`).
- mix.wav −14,20 LUFS, örnek tepe −1,50 dBFS; mp4'te −14,2 LUFS, gerçek tepe −1,3 dBTP.
- Müziğin saniye saniye düzeyi (miksteki kazançla, dBFS): `-36 -37 -39 -38 -37 -38 -40 -40 -43 -39 -36 -36 -37 -37 -39 -39 -40 -40 -40 -40 -38 -39 -38 -37 -39 -38 -38 -39 -41 -38 -40 -41 -40 -39 -40 -41 -40 -40 -38 -38 -39 -40 -42`; medyan −38,8 dB; −60 dB üstü 43/43 sn. İlk sürümde 40–41. sn −50 dB'ydi (dronlar arası boşluk): S10 dronu sona dek uzatıldı.
- Kulakla dinlenecekler: "söylemedi"deki kırmızı çizgi (fırça + boğuk beşli) anlatımın üstüne binmiyor mu; DEFTER motifi "kalkıyorum"a sığıyor mu; döngü başında tıkırtı yok mu.

## Simge taraması (`kanal/HASSASIYET.md`; tam boy ve 270×480, yazısız ve yazılı, saniyede bir kare)
Bulunup düzeltilenler:
- **P09 ordugâh, ilk kurgu:** kazan-mangal yuvarlağı Marcus'un başının arkasındaydı (hale) ve davacının kalça hizasında yuvarlak kaldı (kalkan). Kazan küçük ateşle arka ortaya, başlardan uzağa alındı; mangal kaldırıldı.
- **P09:** kırmızı vexillum davacının başının yanındaydı (başın arkasında kırmızı kare): sol arkaya, başlardan uzağa.
- **P09:** at davacının arkasında başsız görünüyordu: sağa bakan, başı görünen ata çevrildi.
- **P09, ufuk:** güneş diski yok; şafak ışığı yatay şerit (yuvarlak ışık başın arkasına düşmez).
- **P06 ve P09:** oturan Marcus'un yakın kolu masaya düz uzanıyordu (uzanan kol / selam okuması, filmin tur 1 dersi): el hedefi masanın yakın kenarına alındı, dirsek bükük.
- **P05:** kapı ışığının zemine düşen yamuğu üçgen kapıyla birlikte geometrik bir işaret gibiydi: yumuşak yatay parıltı oldu. Ön plandaki ot dizisi küçük boyda çit/parmaklık okunuyordu: dağınık tutamlar.
- **P01 aslan, ilk sürüm:** düzenli zikzak yele ve yuvarlak yüz güneş okunuyordu: burunlu baş, kulaklar, düzensiz karalama yele. Dört ayağı yerde, sarı-kırmızı değil (Lannister arması okunmasın).
- **P10:** sarılan rulonun ardına satırlar taşıyordu (masada yazı): satırlar rulonun önünde kesilir.
Kontrol edilip temiz bulunanlar: hale yok (kandiller masa hizasında ve başın önünde-yanında; güneş çizimi yalnız başsız duvarda; ay yok); kalkık kol + ince koyu nesne yok (kazan çubuğu aşağı iner); sıra hâlinde asker yok (P09'da yalnız üç işçi, farklı yönler; palisat filmin kendi çiti); diz çöküş, secde yok; karikatür göz yok (göz küçük, sıcak); kırmızı yalnız boya düzeltmesi ve küçük sancak (kan lekesi okunmuyor); Game of Thrones yalnız yazı olarak (görsel, arma, logo, müzik yok); kapak yazısında kelime tuzağı yok.

## Neon döngüsü (12 Aralık)
Altı tur, kayıt `neon_turlari/`. Görüntüde değişenler: altyazıda yabancı adlar noktasız I (AURELIUS, TYWIN); duvar 1 yeniden düzen (aslan yazının üstünde, imza altyazı bandının üstünde); ilk karede imzanın yanında kırmızı "?" (ikinci duvarda 'değil'de boyanır; 'söylemedi' ve 'Bu da'daki çizgiler onun da üstünden); P01'de belirgin kamera inişi; P02/P03/P04 kadrajları (aslan ve güneş kesilmiyor, imza ve altyazı çakışmıyor; S05'te altyazı y 1282); künye "KENDİME DÜŞÜNCELER / V. KİTAP, İLK NOT"; şöhret meraklısına altın defne, sikkeler altın; P08'de altyazı panonun içinde, kayış 0,6 sn; ordugâhta Marcus davacıya 'Sana'dan bakar; P10 kamerası; kapanış 40,4'te, küçük, tepede koyu geçişle; TYWIN / LANNISTER'IN / REPLİĞİ vurgusu sese göre 0,24 sn geç (ses dalgasıyla doğrulandı). Kapak A yeni ilk kareyle yeniden üretildi.

## Açık kalanlar
- **Bağımsız okuma yapılmadı** (README dersi): yazısız kareler plan listesini görmemiş birine okutulmalı. Tarama yalnız benim gözümle; kareler `kareler/` ve `node shorts-sart/tools/kare.js shorts-sart/marcus <klasör> --her=1 --yazisiz` ile hazır.
- **Kulak denetimi:** müzik ve miks yalnız ölçümle denetlendi; telefon hoparlöründe bir kez dinlenmeli.
- Kelime zamanları kestirim (Scribe kullanılmadı); altyazı vurgusu bir hece erken ya da geç kayabilir.
- Altyazı S01 ve ikinci duvar kazınırken bilerek yok (yukarıda); brief "cümle cümle" diyordu, ölçüm sonrası tartılabilir.
- P03'ün ilk 1,5 saniyesinde (9,5–11,0) duvar 2'de yalnız güneş çizimi ve imza var; söz "Sabah"ta başlıyor (sesle eş zamanlı kazınsın diye).
- "İlgili video" alanı uzun video yayına girince (22 Aralık 18:00) bağlanır.
- `marcus_shorts.mp4`, `vo/vo.wav`, `audio/*.wav` depoya girmez (`.gitignore`); teslim kopyası kullanıcının Drive arşivine.
