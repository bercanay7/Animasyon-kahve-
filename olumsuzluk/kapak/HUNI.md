# Ölümsüzlük: kapak hunisi (9 Aralık)

Asıl başlık: **"Ölümsüz Salyangoz: Sonsuza Dek Kim Olurdun?"**. Kapak yazıları başlığın kelimelerini tekrar etmiyor. Bütün adaylar filmin motoruyla çizildi (`kapak/kapaklar.js`, film setleri `lib/sahneler.js`); filmde olmayan çizim dili yok.

Üretim: film karesinin 4:3 kapısından 16:9 kesit (y 135–945) → 1280×720 JPG. Yazı 2D tuvalde, keskin: Bebas 300 px (1080 ölçeği), fildişi `#F3EAD7`, tek vurgu kelimesi kehribar (görüntüdeki tek renkli nesneyle aynı: lamba, iz, parşömen). Yazı sol üstte, figür sağda.

Dosyalar: `kapak_A|B|C|F.jpg` · `levha.png` (tam boy, 246×138, 168×94, 120×68) · üretim `kapak.html`, `kapaklar.js`, `cek.js` (`node olumsuzluk/kapak/cek.js A B C F`).

| Aday | Yazı (vurgu) | Görüntü | Küçük boy | Odak (`odak.py`: sayı, 2./1., rozet) | Vaat → senaryo | Durdurma üçlüsü | Risk |
|---|---|---|---|---|---|---|---|
| **A** | 337 YIL. / **HİÇBİR ŞEY.** | (yeni motor, 9 Aralık) aynadaki profil yansıma: taç bandı, tarak, koyu incelen kol, etol; yüz yazıdan ≥30 px uzakta; kehribar nesne karede yok (lamba dışarıda) | 120×68'de yazı ve yüz okunur; Ş/Ç/İ seçilir | 2, 0,69, %1,1 (en temiz tek odak) | A03 (~9 sn) + D05–D07 | ✓ sayı / ✓ çelişki / ✓ yüz | Öndeki kol + tarak "ŞEY"e yakın; tarak silah okunmuyor (açık diş). |
| **B** | BİR GÜN / **DOKUNACAK.** | koyu taş zemin, sarmal kabuklu salyangoz, kehribar iz, sağda bacak ve çıplak ayak | 120'de salyangoz + iz seçilir | 7, 0,84, %0 | **ilk 5 sn** (A01–A02) + J01–J03 | ✓ nesne / ✓ tehdit / ✓ boşluk | Sarmal küçük boyda "hipnoz" okunabilir (zararsız). |
| **C** | KİMSE / **İSTEMEDİ.** | büroda geri çekilen üç erkek (biri bastonlu), sağda parşömen uzatan Elina; kehribar parşömen | 120'de figürler küçük; yazı okunur | 7, 0,96, %2,2 (dağınık) | G05–G09 (~5:04) | ✓ / ~ (parşömen küçük) / ✓ | Odak dağınık; vaat geç (5. dk). |
| **F** | ÖLÜMDEN / **KORKUYORDU.** | aynadaki yüz, yakın | okunur | 3, 0,96, %1,6 | F02 (~4:24) | ✓ / ✓ / ✓ | A ile aynı görüntü dili: test üçlüsünde ikisi birden olmaz. |
| E (elendi) | ONUN YERİNE / YAKTI. | yanan parşömen + eller | — | — | G11 | — | Parşömen yazının altına giriyor; C ile aynı an. |

**Test üçlüsü (başkanın seçimi): A, B, C.** A en temiz odak ve kapak A vaadi ilk 10 sn'de; B ilk 5 sn'yi karşılıyor ve aranan kapıyla ("ölümsüz salyangoz") aynı nesne; C ayrı bir vaat (eylem: ret). F yedek (A'nın aynası).
- Fable ayrı sıralama yapacak (K4 izleyici okumasıyla birlikte); bulgusu iddia.
- Rakip akış (`rakip_akis.py`) bu ortamda çalıştırılmadı (YouTube kapakları ağdan); K4 açığı.
- Kelime ve simge taraması: "ölüm" yalnız F'de ("ÖLÜMDEN"), sansasyon değil olay; hale yok (ayna dikdörtgen), haç yok, silah okuması yok.


**Yeni motorla yeniden çekim (9 Aralık):** A, B, C, F yeni kostüm kütüphanesi ve Y v3 aynasıyla yeniden üretildi. A ve F'de kamera yansıma profilini sağa alacak biçimde kaydırıldı (`yakinX` 230/280); A'da kehribar lamba artık karede değil, vurgu rengi yalnız yazıda: Test'te B ve C bu kuralı tutuyor, A sapma (neden: profil yüz + tarak, lamba eklenince odak bölünüyor). `levha.png` eski figürlerle; küçük boy okuması yeni karede yinelenmeli.

**K4 sonrası test üçlüsü: B, C, F** (başkanın kararı, Fable K4 sıralaması B > C > A). A çıktı: 168×94'te kalkık kol + tarak belirsiz okunuyor (filmde aynı duruş 'şakakta silah' okunup düzeltildi), vurgu renginin görüntüde karşılığı yok. F aynı aynanın taraksız, yüzü öne alan hâli; vaadi F02'de (~4:24) karşılanıyor.
