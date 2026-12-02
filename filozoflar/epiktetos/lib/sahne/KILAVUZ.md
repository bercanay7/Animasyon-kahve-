# Sahne üretim kılavuzu (Epiktetos)

Set sahipleri için. Önce bunu oku, sonra şunları:
- `planlar.md`: plan listesi (zaman, ölçek, ne, eylemler, hassasiyet);
- kendi set dosyaların (iskelet);
- `lib/epk.js`: K3 kapısının vazo sahneleri ve yardımcıları (`sceneD` kanca, `sceneB` ders odası, `sceneC` yüz ve kandil, `kSlave`, `grabArm`, `bracelet`, `clayLamp`, `stool`, `tablet`, `longDrape`, `LK_KOLE`, `LK_EFE`, `LK_EPK`, `LK_EPA`, `STY_EPK`, `SK`);
- `lib/fresk.js`: Seneca'nın Roma freski (`frescoWall`, `mosaicFloor`, `plasterWipe`, `lampStand`, `STY_FR`);
- `kapi/RAPOR_K3.md`: tur 1 ve tur 2.

Kanal kuralları `CLAUDE.md`'de.

## Dosya düzeni ve sahiplik
| Sahip | Bölümler | Planlar | Dosyalar |
|---|---|---|---|
| **SAHİP-1** | A kanca, B efendi, C komplo | P001–P029 | `lib/sahne/s1/*.js` |
| **SAHİP-2** | D Nero'nun son gecesi, E sürgün, F okul | P030–P055 | `lib/sahne/s2/*.js` |
| **SAHİP-3** | G peki bacak?, H kandil ve bitiş | P056–P076 | `lib/sahne/s3/*.js` |

- Yalnız kendi `sN/` dosyalarına yaz.
- **Ortak dosyalara dokunma:** `lib/vazo/*`, `lib/film.js`, `lib/ilkel.js`, `lib/epk.js`, `lib/fresk.js`, `lib/main.js`, `lib/yer_tutucu.js`, `film.html`, `render.js`, `planlar.*`, `timeline.js`, `tools/*`. Motordan isteğin varsa raporuna yaz; başkan ekler. Gerekirse yardımcıyı kendi dosyana önekle kopyala.
- Genel adlar dosya önekiyle başlar (`s2ders_…`). Her şey `(() => { … })()` içinde olsun; `const` çakışması sayfayı durdurur.
- Geçici dosyalar scratchpad'e. Commit yapma. `pkill -f`, `playwright install`, `NODE_PATH` yok.

## Çekim sistemi (`lib/film.js`)
```js
plan('P053', (ctx, st) => { /* sahne: mantıksal 1920×1080 */ }, { over: (ctx, st) => { /* ekran yazıları */ }, mb: 8, post: { tex: .3 } });
```
- `st`: `{ t, lt, d, p, at, end, id }`. Çekim bir sonraki planın çapasına kadar sürer.
- Çapalar: `S('E04')`, `Se('E04')`, `Wd('E04','kelime')`, `A('E04@kelime+0.3')`, `PA('P053')`, `PE('P053', 1)`. Sonuncusu planlar.json'daki eylemlerdir.
- **Sabit saniye yazma**; her olayı bir kelimeye bağla.

## Üslup (K3, merkez onayı 2 Aralık)
- **Yunan dünyası açık zeminde vazo:** açık pişmiş toprak ya da krem zemin, kırmızı figür kili, koyu dış kontur (`STY_EPK`, `contourPx`). Beyaz zeminli lekythos geleneği bu. Kanca, köle, sürgün, Nikopolis, ev, kaynaklar ve kandil bu dilde. Karanlık zemin yok; kandil sıcak odaktır.
- **Roma sarayı ve Roma dışı Seneca'nın freskiyle:** Pompei kırmızısı, okra paneller, açık zemin, koyu siluet figürler (`fresk.js`). Roma'nın dışı gece de olsa açık tonda kalır. Vazodan freske geçiş P007'de, B01@sarayı sözcüğünde, plan içinde olur (`plasterWipe`, kapı A). P046 (E08) iki yarıdır: sol fresk söner, sağ vazo aydınlanır.
- **Figür:**
  - Uzuvlar tek kontur (`lk.smooth`): omuz-dirsek-bilek ve kalça-diz-bilek kesintisiz; eklem diski ve dikiş yok.
  - Kırmızı saç bandı yok (`noBand`): kan çizgisi okunuyor.
  - Göz küçük ve koyu sıcak; göz akı büyümez. Saç düz ya da dalgalı, top kıvırcık değil (karikatür birleşimi: koyu siluet + bembeyaz göz + kıvırcık yuvarlak baş).
  - Motor yalnız profil çizer.
- **Görüntü kuralı:** bacak her anlatıda başka çizilir:
  - Kelsos'ta efendinin elleri ve altın halka;
  - şerhçide değnekle topal yürüyüş;
  - sözlükte hasta yatağı.

  Epiktetos'un kendi cümlelerinde (G10–G15) bacak görünmez, yalnız yüz ve kandil görünür.
- Efendinin yüzü kanca sahnesinde hiç görünmez.

## Kurallar (her plan)
- **Ölçek:** planlar.md'deki ölçeğe uy; ardışık iki plan aynı ölçekte olmaz.
- **Donuk plan yok:** her plan ilk saniyeden hareket eder (yavaş kamera, kandil, kumaş). Eylemler sözcüğe bağlıdır. planlar.md'nin sonunda 5 sn'yi aşan eylemsiz aralıklar listeli: o planlara sözcük çapalı ara eylem ekle.
- **Yürüyen ya da taşıyan figür** `walk.js` ya da `araclar/hareket/` ile çizilir (ayak kaymaz). Topal yürüyüşte değnek ve aksak adım.
- **Dram ölçüsü:**
  - Bacak sahnesi yumuşatılmaz ama kırık ve kan çizilmez; "kırılıyor" anı gölge, kesme ve sarsıntıyla verilir.
  - İdam (P021) yalnız gölge.
  - Nero'nun ölümü (P032) ve Epaphroditos'un ölümü (P044) yöntemsiz: kapı kapanır ya da ışık söner. Hançer, boğaz ve kan yok.
- **Hassasiyet (simge taraması, tam boy karede).** Bakılacaklar:
  - çarmıh ya da haç (açık kollar), secde, rükû ya da öne eğilen dizi (namaz safı), selam (kalkık düz kol), dua eden ya da yerden çıkan eller, yumruk;
  - kan (kırmızı leke ya da çizgi), darağacı (ters L, ip), zincir ve pranga (bilekte bant ya da halka!), kefen ya da ceset torbası (hasta yatağı: örtü göğüste, yüz açık);
  - hale (kandil ışığı başın arkasında!), ikona (kucağında çocuklu figür + yuvarlak motif: F10'da Epiktetos sakallı, profil, hale yok), kodeks üstünde haç ya da süs (G03: Kelsos'u alıntılayan kitap süssüz), mezar taşı (dik yuvarlak tepeli dizi, kırık çömlek);
  - sorgu odası (masa + karşılıklı iki figür + tepe ışığı: P022), sopa ya da silah okunan düz silindir + yumruk, kütük gibi bacak, çıplaklık, karikatür yüz.
  - Tam liste `kanal/HASSASIYET.md`'de.
- **Dinî karşılaştırma yok:**
  - Kelsos'un metnindeki karşılaştırma ima bile edilmez.
  - G03'teki "sonraki yazarın kitabı" süssüz bir kodekstir; yalnız iki satırın karşılığı görünür, adı ya da konusu görünmez.
  - Ev tanrılarının nişi figürsüzdür.
- **Yazı:** ekran yazısı ve künye y ≤ 880 (alt bant altyazının); x 120–1800. Okunur yazı yalnız ostrakon (ΥΠΟ ΡΕΥΜΑΤΟΣ) ve gerekirse kaynak sayfalarında, kısa olur.
- **Belirlenimcilik:** `Math.random` ve `Date.now` yok; `rng(tohum)`, `hash`, `noise1/2` kullanılır.
- **Hız:** mb=4 ile kare başına ≤ 1,2 sn.

## Deneme
```
cd filozoflar/epiktetos
node tools/kare.js <scratchpad>/k P043 P043:0.2 --mb=4 --jpg   # tek kareler
node tools/kare.js <scratchpad>/k P043 --notext --jpg          # yazısız
node -e "new Function(require('fs').readFileSync('lib/sahne/s2/ders.js','utf8'))"   # sözdizimi
python3 tools/kurgu_ozet.py <scratchpad>/oz 0.5 --sec='P0(3|4|5)'                  # setinin kurgu özeti
```
Raporunu `lib/sahne/RAPOR_<sahip>.md`'ye yaz. İçinde şunlar olsun:
- çizdiğin planlar;
- ölçülen kare süresi;
- kendi kare taraman: yakaladığın ve düzelttiğin simgeler. Her düzeltilen kareye ve aynı seti kullanan komşu planlara tam boyda yeniden bak;
- motordan isteklerin.
