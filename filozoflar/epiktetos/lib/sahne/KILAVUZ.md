# Sahne üretim kılavuzu (Sokrates)

Set sahipleri için. Önce bunu, sonra `planlar.md` (plan listesi: zaman, ölçek, ne, eylemler, hassasiyet), sonra kendi set dosyalarını (iskelet), `lib/sok.js` (K3 kapısının sahneleri ve yardımcıları: `sceneA`–`sceneE`, `kylix`, `loneArm`, `lapDrape`, `prison`, `klineBed`, `stool`, `dScene`, `LK_SOK`, `LK_KRI`, `LK_PLA`, `LK_PLA_W`, `SK`, `STY_LEK`) ve `kapi/RAPOR_K3.md` oku. Kanal kuralları `CLAUDE.md`.

## Dosya düzeni ve sahiplik
- **SAHİP-1** (A–C: kanca, soru soran adam, mahkeme; P001–P034): `lib/sahne/s1/*.js`
- **SAHİP-2** (D ve E01–E12: hücre, Kriton, yasalar, son günün sabahı; P034–P064): `lib/sahne/s2/*.js`
- **SAHİP-3** (E13–E29 ve F: güneş batarken, kâse, ölüm, Platon, beyaz zemin, David, bitiş; P065–P100): `lib/sahne/s3/*.js`
- Yalnız kendi `sN/` dosyalarına yaz. **Ortak dosyalara dokunma:** `lib/vazo/*`, `lib/film.js`, `lib/ilkel.js`, `lib/sok.js`, `lib/main.js`, `lib/yer_tutucu.js`, `film.html`, `render.js`, `planlar.*`, `timeline.js`, `tools/*`. Motordan isteğini raporuna yaz; başkan ekler.
- Genel adlar dosya önekiyle: `s2hucre_…`. Tercihen her şey `(() => { … })()` içinde (`const` çakışması sayfayı durdurur).
- Geçici dosyalar scratchpad'de. Commit yapma. `pkill -f`, `playwright install`, `NODE_PATH` yok.

## Çekim sistemi (`lib/film.js`)
```js
plan('P053', (ctx, st) => { /* sahne: mantıksal 1920×1080 */ }, { over: (ctx, st) => { /* ekran yazıları */ }, mb: 8, post: { tex: .3 } });
```
- `st`: `{ t, lt, d, p, at, end, id }`. Çekim bir sonraki planın çapasına kadar sürer.
- Çapalar: `S('E04')`, `Se('E04')`, `Wd('E04','kelime')`, `A('E04@kelime+0.3')`, `PA('P053')`, `PE('P053', 1)` (planlar.json eylemleri). **Sabit saniye yazma**; her olayı kelimeye bağla.
- Geçiş planlar.json'dan; fade eşikli çözülmedir (gri ara kare yok).
- Hareket bulanıklığı render'da 4 alt kare; hızlı harekette `mb: 8`.

## Üslup (K3, merkez onayı)
- **Kırmızı figür vazo** (siyah sır zemin, pişmiş toprak figür, kazıma çizgi); soğuk lacivert alacakaranlık zemin, tek sıcak nesne.
- **F02@hastaydı**'dan sonra **beyaz zeminli lekythos** (`whiteGround`, `STY_LEK`, `LK_PLA_W`); geçiş yalnız P083'te, plan içinde (kapı D: `sceneD`).
- **Yazı yalnız Platon'un elinden çıkar** (Yunanca büyük harf dipinto). Sokrates'in sahnelerinde okunur yazı yok (D04'te tablet arkadan).
- Kapıdan hazır sahneler: `sceneA` (Atina alacakaranlık) → E13 (SAHİP-3) ve A05 (SAHİP-1) için temel; `sceneB` (uyuyan Sokrates, Kriton) → D09 (SAHİP-2); `sceneC` (kâse) → E17–E18 (SAHİP-3); `sceneD` (Platon yazar, geçiş) → A03, A04@Ondan (SAHİP-1), F01–F03, F16 (SAHİP-3); `sceneE` (David) → A01–A02 (SAHİP-1), F12–F14 (SAHİP-3). Plan kimlikleri planlar.md'de.

## Merkezin K3 notları (zorunlu)
1. **Kâse:** tava/tabak okunmasın. İç yüz görünsün: elips ağız + koyu iç + kenar kalınlığı; bakış biraz yukarıdan. Kutsal kâse/kupa da okunmasın: mat pişmiş toprak, parlama ve hale yok.
2. **Kollar (yakın ve ayrıntı planlarda):** omuz-dirsek-bilek tek kontur; eklem yuvarlakları ve dikişler görünmesin (manken/kukla okunuyor). Geniş planlarda sorun değil.
3. **Uyku ile ölüm:** D09 şafak sahnesinde (SAHİP-2) örtü göğüste, bir kol dışarıda, göğüs nefesle hareketli; E24 ölümde (SAHİP-3) örtü yüze çekili (himation, kıvrımlı, renkli kenar). İki sahne birbirini aynalar, karışmaz.
4. Motor yalnız profil çizer; ¾ yüz yok. Yakın planlarda profil kabul.

## Kurallar (her plan)
- **Ölçek:** planlar.md'deki ölçeğe uy (ardışık iki plan aynı ölçekte değil).
- **Donuk plan yok:** her plan ilk saniyeden hareketli (yavaş kamera + kandil, ışık, kumaş kıpırtısı) ve eylemleri sözcüğe bağlı. planlar.md'nin sonundaki listede 5 sn'yi aşan eylemsiz aralıklar var: o planlara kendi sözcük çapalı ara eylemlerini ekle.
- **Yürüyen ya da taşıyan figür** `walk.js` / `araclar/hareket/` ile (ayak kaymaz).
- **Dram ölçüsü:** ölüm sahnesi Phaidon'un sırasıyla; gerçekçi yakın plan yok, yöntem tarifi yok, güzelleme yok. Ağlama, azar, sessizlik gösterilir.
- **Hassasiyet (simge taraması, tam boy karede):** hale (başın çevresinde halka ya da ışık), haç, secde/diz çökme/dört ayak, selam (kalkık düz kol), yumruk, kan (kırmızı leke), darağacı (ters L, sarkan ip), kefen ve ceset torbası (baştan ayağa örtülü düz beden, kutu gibi örtü), mezar taşı (dik yuvarlak tepeli dizi), namaz safı (aynı yöne eğilen dizi), symposion (kâse dudakta, iki figür arası kâse), Meryem ikonası (kucağında çocuklu kadın + yuvarlak motif), ölüm meleği/hayalet (yasaların gölgeleri), kutsal kâse/kupa, sorgu odası (masa + karşılıklı iki figür + tepeden ışık), çıplaklık (himation/khiton örter; David'in tablosu klasik eser, kırp). `kanal/HASSASIYET.md` tam liste.
- **Dinî karşılaştırma yok;** tanrı figürle çizilmez, ışıkla gösterilir (Delfi, Apollon, Asklepios: tapınak, lir, horoz).
- **Yazı:** ekran yazısı ve künye y ≤ 880 (alt bant altyazının); x 120–1800; künye ≥ 40 px. Yazı metinleri planlar.json `yazi` alanından.
- **Belirlenimcilik:** `Math.random`, `Date.now` yok; `rng(tohum)`, `hash`, `noise1/2`.
- **Hız:** mb=4 ile kare başına ≤ 1,2 sn.

## Deneme
```
cd filozoflar/sokrates
node tools/kare.js <scratchpad>/k P043 P043:0.2 --mb=4 --jpg   # tek kareler
node tools/kare.js <scratchpad>/k P043 --notext --jpg          # yazısız
node -e "new Function(require('fs').readFileSync('lib/sahne/s2/hucre.js','utf8'))"   # sözdizimi
python3 tools/kurgu_ozet.py <scratchpad>/oz 0.5 --sec='P0(3[5-9]|[4-7])'           # setinin kurgu özeti
```
Raporunu `lib/sahne/RAPOR_<sahip>.md`'ye yaz: çizdiğin planlar, ölçülen kare süresi, kendi kare taraman (yakalayıp düzelttiğin simgeler), motordan istekler.
