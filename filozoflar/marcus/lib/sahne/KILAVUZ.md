# Sahne üretim kılavuzu (Marcus Aurelius)

Set sahipleri için. Okuma sırası: bu dosya → `planlar.md` (plan listesi: zaman, ölçek, ne, eylemler, hassasiyet) → kendi set dosyaların (iskelet) → `lib/marcus.js` (fresk dünyası ve K3 kapısının sahneleri, tek `MAR` nesnesinde) → `kapi/RAPOR_K3.md` (tur 1–3: kapı kararları ve simge bulguları) → Seneca'nın kılavuzu ve setleri (aynı motor ve palet; örnek kod): `git show origin/filozof-seneca:filozoflar/seneca/lib/sahne/KILAVUZ.md`, `…/lib/sen.js`, `…/lib/sahne/s1/sofra.js`, `…/s3/sofra.js` (Roma figür duruşları, yaşlı/genç görünümler).
Kanal kuralları `CLAUDE.md`'de (Görüntü ve kurgu, Hassasiyet ve hukuk). Seri dersleri `filozoflar/sokrates/geriye_bakis.md`.

## Dosya düzeni ve sahiplik
| Sahip | Bölümler | Planlar | Dosyalar |
|---|---|---|---|
| **SAHİP-1** | A–C: kanca, filozof çocuk, veba ve savaş, ordugâh, defter | P001–P031 | `lib/sahne/s1/*.js` |
| **SAHİP-2** | D–E: ihanet, konuşma, okunmayan mektuplar, senato | P032–P053 | `lib/sahne/s2/*.js` |
| **SAHİP-3** | F–G: Atina, sekiz, ölüm döşeği, Commodus, Dio, defterin yolculuğu, son | P054–P076 | `lib/sahne/s3/*.js` |
- **Yalnız kendi `sN/` dosyalarına yaz.** Bir set birden çok sahipteyse (CADIR, DEFTER, DIO, MANGAL, ORDUGAH, ROMA, YOLCULUK, KONUSMA) her sahibin kendi dosyası vardır.
- **Ortak dosyalara dokunma** (yalnız başkan): `lib/fresk/*`, `lib/film.js`, `lib/ilkel.js`, `lib/marcus.js`, `lib/main.js`, `lib/yer_tutucu.js`, `film.html`, `render.js`, `planlar.*`, `timeline.js`, `tools/*`, `fonts*`. Motordan ya da `MAR`'dan isteğin varsa raporuna yaz (`lib/sahne/RAPOR_<sahip>.md`); kopyalayıp kendi dosyanda önekli adla değiştirmek serbest.
- **Ad çakışması:** her şey dosyanın `(() => { … })()` IIFE'sinin içinde; dışarı ad çıkarman gerekirse önekli (`s2isyan_…`). `post`, `plan`, `shot`, `txt`, `S`, `A`, `W`, `H`, `E`, `C`, `FR`, `MAR`, `SEN` gibi genel adlar asla yeniden tanımlanmaz.
- Geçici dosyalar scratchpad'e. Commit yapma. `pkill -f`, `playwright install`, `NODE_PATH` yok.

## Çekim sistemi (`lib/film.js`, Seneca ile aynı)
```js
plan('P027', (ctx, st) => { /* sahne: mantıksal 1920×1080 */ }, { over: (ctx, st) => { /* ekran yazısı */ }, mb: 8 });
```
- `st`: `{ t, lt, d, p, at, end, id }`; `p` plan ilerlemesi 0..1.
- Çapalar: `S('F05')`, `Se('F05')`, `Wd('F05','kelime')` (n **0'dan**), `A('F05@kelime+0.3')`, `PA('P048')`, `PE('P048', k)` (planlar.json'daki k. eylemin anı). **Sabit saniye yazılmaz;** her olay bir sözcüğe bağlı. `ramp(t, a, b, E.io2)`.
- **Zaman GEÇİCİ:** `timeline.js` seslendirmeden önce tahmini (`tools/gecici_timeline.py`); seslendirme gelince değişir, çapalar kendiliğinden kayar. Bu yüzden sözcüğe bağla, süreye değil.
- Geçişler planlar.json'dan; aynı sette fade kesmeye çevrilir. Ekran yazıları (künye) `over`'da: `kunye(ctx, s, st.lt, st.d)`.
- Hızlı harekette `mb: 8`.

## Hazır `MAR` sahneleri (kapı K3)
| Yardımcı | Kapı | Kullan |
|---|---|---|
| `MAR.sceneC1(ctx, t, u, t0)`, `MAR.sceneC2(…)`; parça: `MAR.cadir(ctx, t, {br, write, nod, up, gust, lines})`, `MAR.tentInterior`, `MAR.marcusDesk`, `MAR.oilLamp`, `MAR.stool`, `MAR.scrollOnDesk` | C1/C2 | CADIR, OLUM, KONUSMA (çadır içi) |
| `MAR.sceneY(ctx, t, u, t0)`; parça: `MAR.papyrus`, `MAR.fistPen`, `MAR.oldColumn`, `MAR.myPl` | Y | DEFTER (yeni satırlar için `MY_LINES` benzeri kendi dizini kur; Yunan büyük harf DIP glifleri) |
| `MAR.sceneE(ctx, t, u, t0)`; parça: `MAR.mangal(ctx, t, {heat, smoke, fire, char})`, `MAR.brazier`, `MAR.sealedBundle`, `MAR.flame`, `MAR.smoke` | E | MANGAL, SON |
| `MAR.sceneR/sceneR2`; parça: `MAR.campLandscape(ctx, t, {soldiers})`, `MAR.campSoldiers(t)`, `MAR.rTent`, `MAR.pennant` (vexillum), `MAR.cypressF` | R | ORDUGAH, ISYAN (çöl paleti) |
| `MAR.frescoWall`, `MAR.mosaicFloor`, `MAR.brushRect`, `MAR.brushLine`, `MAR.frameLines`, `MAR.vista`, `MAR.vineFrieze`, `MAR.plasterWipe`, `MAR.castShadow`, `MAR.drape`, `MAR.lapDrape` | — | ROMA, SENATO, DIO, ATINA, HERKUL, YOLCULUK |
| Palet ve görünüm: `MAR.FR`, `MAR.STY_FR`, `MAR.LK_MAR` (Marcus), `MAR.LK_SOL` (asker), `MAR.LAMP`, `MAR.FIRE`, `MAR.TN` (çadır bezi) | | |

## Üslup (K3, merkez onayı): Roma freski, Seneca'nın paleti
- **Zemin AÇIK.** Çadır krem bez; Roma kırmızı/okra panolar; siyah yalnız dado ve ince çizgide. Gece bile lacivert-krem, siyah değil. Sıva ve vinyet `film.js` post'ta; sahneye bir daha ekleme.
- **Tek sıcak odak:** kandil (LAMP) ya da alev (FIRE). İkinci parlak leke yok.
- **Görüntü kuralı:** yazı yalnız Marcus'un defterinde (papirüs, Yunan büyük harf, kandil ışığında) ve tarihçilerin masasında künye düzeyinde. **Mektuplar hiçbir planda açılmaz.**
- **Figür:** seri motoru, profil, koyu siluet (`STY_FR` dolgu `#2B1E18`). **Merkezin notu (zorunlu): bütün figürlerde göz küçük ve sıcak (`eyeLine` ya da `eyeS` ≈ .7–.8, beyaz akı yok); saç kısa bukle (`curlJit`) ya da düz; bembeyaz göz + kıvırcık yuvarlak baş + çıkık ağız birleşimi yasak.** Marcus `LK_MAR` (sakallı). Commodus genç, sakalsız, kısa düz saç. Avidius Cassius sakallı ama Marcus'tan ayrışan (kısa saç, farklı pelerin). Dio yaşlı, sakallı, masada. Çocuk Marcus sakalsız, düz kısa saç.
- **Kollar bükük; kol ÖNE DÜZ UZANMAZ** (Roma selamı: defne + düz kol Seneca'da yakalandı). El işaretleri avuç aşağı ya da yanda.
- Kalabalıkta siluetler değmez; asker dizisi saf okunmasın (dağınık, farklı yönler).
- **Ölüm ve şiddet:** kan yok, yara yok; kesik baş görünmez (örtülü sepet); öldürme uzak tozda; ölüm döşeğinde ağız düz, ölüm güzellenmez.
- Vurgu renkleri tek: kandil sıcak (LAMP) A setlerinde; alev turuncusu (FIRE) yalnız MANGAL/SON; altın yalnız HERKUL ve Dio'nun "altın → pas" anında.

## Hassasiyet (her planda tam boy bak; `kanal/HASSASIYET.md`)
Bu bölüme özgü: düz uzanan kol (selam), kandil + baş (hale), yanan kâğıt (kitap yakma: az sayıda bağlı tomar, kitap yok), çadır direği + kiriş / vexillum / baskı presi (haç), asker sırası (namaz safı), örtülü yatan figür ve örtülü sedir (kefen), Bizans masası (haç, hale, ikon yok), Vatikan (anahtar, haç yok), Herkül (arena yok: film çağrışımı), esir Sarmatlar (zincir yok), yerde yatan çocuk (ölü okunmasın: başı kalkık, gözü açık). Düzeltme yeni simge üretir: düzelttiğin her plana ve komşusuna yeniden bak.

## Denetim ve teslim
- Kare: `node tools/kare.js <klasör> --jpg P012 P012:0.2 …` (scratchpad'e). Kurgu özeti: `node tools/ozet_kare.js` (varsa). Alt bant: `node tools/alt_bant.js` (yazılar y ≤ 880).
- Sözdizimi: `node -e "new Function(require('fs').readFileSync('lib/sahne/s1/roma.js','utf8'))"`.
- Donuk plan yok: her plan ilk saniyeden hareket; 5 sn'yi aşan eylemsiz aralık `planlar.md` sonunda listeli, sözcüğe bağlı ara eylem ekle.
- Rapor: `lib/sahne/RAPOR_SAHIP-N.md`: her plan bir satır (ne çizildi, hangi sözcüğe bağlı, eksik), simge taraması, başkana istekler.
