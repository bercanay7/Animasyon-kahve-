# Sahne üretim kılavuzu (Seneca)

Bu kılavuz set sahipleri için. Okuma sırası:
1. bu dosya;
2. `planlar.md`: plan listesi (zaman, ölçek, ne, eylemler, hassasiyet);
3. kendi set dosyaların (iskelet);
4. `lib/sen.js`: fresk dünyası ve K3 kapısının sahneleri, tek `SEN` nesnesinde;
5. `kapi/RAPOR_K3.md`, tur 1–3 (kapı kararları ve simge bulguları).

Kanal kuralları `CLAUDE.md`'de. Sokrates'in dersleri `filozoflar/sokrates/geriye_bakis.md`'de.

## Dosya düzeni ve sahiplik
| Sahip | Bölümler | Planlar | Dosyalar |
|---|---|---|---|
| **SAHİP-1** | A–C: kanca, sürgün, saray, *De clementia*, senato | P001–P025 | `lib/sahne/s1/*.js` |
| **SAHİP-2** | D–E: servet, *Mutlu Yaşam*, çekilme, Nomentum | P026–P043 | `lib/sahne/s2/*.js` |
| **SAHİP-3** | F–H: son gece, banyo, Yunan pinaksı, Paulina, Tacitus, raf, bitiş | P044–P073 | `lib/sahne/s3/*.js` |

- **Yalnız kendi `sN/` dosyalarına yaz.** Bir set iki sahipte de varsa (SOFRA, SARAY, TABLET, DERSLIK, KIR, SON) her sahibin kendi dosyası vardır.
- **Ortak dosyalara dokunma** (yalnız başkan değiştirir):
  - `lib/fresk/*`, `lib/film.js`, `lib/ilkel.js`, `lib/sen.js`, `lib/main.js`, `lib/yer_tutucu.js`;
  - `film.html`, `render.js`, `planlar.*`, `timeline.js`, `tools/*`, `fonts*`.
- **Motordan ya da `SEN`'den isteğin** varsa raporuna yaz (`lib/sahne/RAPOR_<sahip>.md`); başkan ekler. Kopyalayıp kendi dosyanda değiştirmek serbest, ama önekli adla.
- **Ad çakışması (Sokrates dersi):** `sok.js`'teki `post` adlı yardımcı `film.js`'in `post`'unu ezmişti.
  - Her şey dosyanın `(() => { … })()` IIFE'sinin içinde kalır.
  - Dışarı bir ad çıkarman gerekirse önekli olur (`s2servet_…`).
  - `post`, `plan`, `shot`, `txt`, `S`, `A`, `W`, `H`, `E`, `C`, `FR`, `SEN` gibi genel adlar asla yeniden tanımlanmaz. `const` çakışması bütün sayfayı durdurur.
- Geçici dosyalar scratchpad'e gider. Commit yapma. `pkill -f`, `playwright install` ve `NODE_PATH` kullanılmaz.

## Çekim sistemi (`lib/film.js`, Sokrates'le aynı)
```js
plan('P027', (ctx, st) => { /* sahne: mantıksal 1920×1080 */ }, { over: (ctx, st) => { /* ekran yazısı */ }, mb: 8, post: { tex: .4 } });
```
- **`st`:** `{ t, lt, d, p, at, end, id }`. `p` plan ilerlemesidir (0..1); `SEN.*` sahneleri bunu `u` olarak alır. Çekim bir sonraki planın çapasına kadar sürer.
- **Çapalar:**
  - `S('F05')`, `Se('F05')`;
  - `Wd('F05','emri')`: n **0'dan** sayar; `Wd(id, w, 1)` ikinci geçiştir. Kapıdaki `zaman.js` 1'den sayıyordu, sen.js'e taşırken düzeltildi;
  - `A('F05@emri+0.3')`;
  - `PA('P048')`;
  - `PE('P048', 0)`: planlar.json'daki eylemin çapası. Eylem anlarını buradan al.
- **Sabit saniye yazılmaz.** Her olay bir kelimeye bağlanır. `ramp(t, a, b, E.io2)` ile 0..1 ilerleme üretilir.
- **Geçişler:**
  - planlar.json'dan okunur. Aynı set içinde fade kesmeye çevrilir. Fade eşikli çözülmedir; gri ara kare oluşmaz.
  - P001 → P002 zaman sıçraması bir istisna: sıva maskesi (`SEN.villaFromClass`) çizimin içindedir, P002'nin geçişi `cut`'tır.
- **Hareket bulanıklığı:** render'da 4 alt kare. Hızlı harekette `mb: 8` verilir.
- **Ekran yazıları** `over`'da çizilir: `kunye(ctx, s, st.lt, st.d)`, `etiket`, `quote`, `buyukSoz`. Yazı tipleri: etiket Cinzel, alıntı Cormorant italik, büyük söz Bebas.

## Hazır `SEN` sahneleri (kapı K3, gerçek planlara bağlı)
| Yardımcı | Kapı | Kullanan plan | Uyarlanabileceği plan |
|---|---|---|---|
| `SEN.classroom(ctx, t, u, k, o)` + `SEN.kPose(t)` | K | P001, P009, P072 (boş derslik: `{figures: false}`) | P013, P014 (`k`: hand/look/grow/wreath, `o.cam`) |
| `SEN.villaFromClass`, `SEN.villaEvening`, `SEN.villaSoldiers`, `SEN.landscape(ctx, t, {ev, lit, birds, soldiers})` | M, T | P002, P004 | KIR: P033, P040, P041, P043, P065. SERVET: P026 |
| `SEN.dinnerA02`, `SEN.dinnerOrder(ctx, t, u, {door, give, drop, turn, sUp, pale, tablet, cam})`, `SEN.dinner` | D, U | P003, P047, P048 | P006, P007, P049–P052. Paulina solgunluğu: `pale` → `STY_FR_PALE` |
| `SEN.tablet(ctx, t, u, {times, t0, cam, z, reach, slide, shade, left, shine, hand})` | Y | P005, P008, P019, P020 | P011, P024, P029, P042, P055, P062, P064, P069 |

Ayrıca `SEN` içinde:
- **Duvar ve zemin:** `frescoWall(ctx, anahtar, {dado, base, top, phase, mod})` (önbellekli; anahtar başına bir kez çizilir; aynı anahtar aynı ölçülerle çağrılmalı), `mosaicFloor`.
- **Fresk boyama:** `brushRect`, `brushLine`, `frameLines`, `vista`, `vineFrieze`, `plasterWipe`.
- **Kişiler:** `castShadow`, `laurel`, `recliner`, `legCover`, `lapDrape`, `drape`.
- **Eşyalar:** `lampStand`, `cathedra`, `couch`, `roundTable`, `door`, `torch`, `umbrellaPine`, `cypressF`, `villa`.
- **Yazı:** `latin`, `waxTablet`, `writingHand`.
- **Palet ve görünüm:** `FR`, `STY_FR`, `STY_FR_PALE`, `LK_SEN`, `LK_NER_C`, `LK_NER_A`, `LK_PAU`, `LK_DO1`, `LK_DO2`, `LK_CEN`.

Gerçek planların kayıtlarına bak: `s1/derslik.js`, `s1/kirevi.js`, `s1/sofra.js`, `s1/tablet.js`, `s3/sofra.js`, `s3/derslik.js`. Her kaydın üstünde "Eksik:" satırı var. O işler set sahibine aittir.

## Üslup (K3, merkez onayı): Pompei IV. üslup fresk
- **Zemin AÇIK** (Sokrates dersi: koyu kapak kaybetti).
  - Kırmızı (`FR.red`) ve okra panolar, dar krem "vista" aralıkları (kapalı alınlıklı aedicula), üstte asma frizi.
  - Siyah yalnız alt bantta (dado) ve ince çizgilerde.
  - Sıva dokusu ve hafif vinyet `film.js` `post()`'tadır. Sahneye bir daha ekleme.
- **Zemin açık mozaiktir (`FR.floor`).** Figürün altına ya da çevresine kırmızı leke konmaz (kan okunur).
- **Figür motoru seri motoruyla aynı:** profil, koyu siluet (`STY_FR`: dolgu `#2B1E18`), sıva renginde iç çizgi. Göz küçük ve sıcak (`eyeS` ≈ .8). Bembeyaz göz yok (karikatür okunur).
- **Kişiler:**
  - Seneca sakalsızdır (`LK_SEN`).
  - Çocuk Neron'da büyük baş ve bukle var (`LK_NER_C`). Yetişkin Neron yalnız gölgede ya da profilde, gülümsemesiz görünür.
  - Paulina'nın teni sıcaktır. Son perdede (G03) yalnız teni değişir: `STY_FR_PALE`.
- **Vurgu renkleri tektir:**
  - altın (`FR.gold`) yalnız defnede;
  - kehribar (`FR.amber`) yalnız Seneca'nın masasında ve servet vurgusunda.
- **Yunan anıları (YUNAN seti):** kırmızı figür vazo resmi ayrı bir dünya olarak açılmaz. Fresk duvarında küçük çerçeveli bir **pinaks** olarak görünür. Motor `STY.red`'i taşır.
- **YAZI YALNIZ SENECA'NIN ELİNDEN.**
  - Sahnede okunur yazı yalnız Seneca'nın kalemiyle mumlu tablete kazınan Latince büyük harflerdir (`SEN.latin`, `SEN.waxTablet`). Kaynak: kamu malı özgün metin, `kaynak/metin/11_seneca_latince.txt`.
  - Başkalarının belgeleri (emir tableti, senatonun mektubu, Tacitus'un rulosu, raftaki kitaplar) **kapalı ya da okunmaz** çizilir: çizgi, mühür, düz kitap sırtı.
  - Ekran yazısı (künye, etiket) ayrı katmandır ve `over`'da çizilir.

## Merkezin K3 notları (zorunlu)
1. **Selam yok:**
   - Hiçbir figürde, özellikle defneyle birlikte, öne ya da yukarı düz uzanan kol ve açık avuç olmaz.
   - Defne taçlı gölgenin iki kolu da yanlarında durur.
   - Uzatılan nesne (emir tableti) omuz hizasının altında, dirsek bükük verilir.
2. **Yaslanan figürler** (triclinium, banyo):
   - Bacaklar ayrı; yakın diz kalkık, uzak bacak düz. Baldır ve ayaklar görünür.
   - Göğüs dirseğin üstünde yukarıda durur.
   - Örtü yalnız kalça ve uylukta olur, dizde biter. Baştan ayağa örtü kefen okunur.
   - Yüzüstü okunmamalı. Kapıda bu açık kaldı; durağan karede tam boy bak.
   - Bedenler arasında boşluk bırakılır: kucağa giren bacak ya da üst üste binen profil olmaz.
3. **El omuzda, başta değil:**
   - Dokunan el omzun üstüne (köprücük) iner. Boyun "boğan el", baş "kutsama", yüz "tokat" okunur.
   - Konuşan figürün eli kendi göğsünün önünde kalır.
4. **Kaçınılacak dizilimler:**
   - **Son Akşam Yemeği:** uzun masa, izleyiciye dönük sıra, ortada çerçevelenmiş figür, ekmek ya da kadeh yok. Masada yalnız kandil durur.
   - **Yahuda öpücüğü:** E05'te Neron'un sarılması tek kolla, omuzdan olur; yanağa öpücük uzaktan verilir ya da kesilir, iki profil yüz yüze yapışmaz.
   - **Pietà:** kucakta yatan beden olmaz; Paulina'nın sarılması oturur hâlde ve yan yana çizilir.
   - **Mezar taşı:** dik, yuvarlak tepeli tablet dizisi olmaz. Tabletler köşeli, menteşeli diptiklerdir ve yatık durur.
   - **Hale:** başın arkasında halka ya da ışık olmaz. Defne yapraktır ve başın yan yüzündedir.
   - **Kefen**, **haç** (kandil ayağında ya da vista'da yatay çubuk), **namaz safı** (aynı yöne eğilen dizi) olmaz.
5. **Ölüm gecesi (BANYO, F10–F18):**
   - **Yara, kan ve bıçak ekranda yok.** Yöntem tarifi de yok.
   - Anlatım buharla, gölgeyle, elle ve kandille verilir. Damar açılması ve zehir anlatımda kalır; görüntüde kâse ve buhar vardır.
   - Kaynağın sert anı yumuşatılmaz (dram ölçüsü). Gösterim üslupla yapılır, ölüm güzellenmez.
   - Paulina'nın sargısı (F14) beyaz bezdir; kırmızı leke olmaz.
   - **Paulina ve Neron ölüm sahnelerinde `mouthFlat: true`.** Motorun varsayılan sakalsız ağzı hafif gülümser; ölüm ve bedel sahnelerinde her figürde düz ağız kullanılır.
6. **Kollar (yakın ve ayrıntı planlarda):** omuz, dirsek ve bilek tek kontur olur. Eklem yuvarlağı görünmez (manken okunur). Yakın planda dirsek kadraj dışında kalır (`SEN.writingHand`). Yazan elde işaret parmağı uzanmaz: "gösteren el" okunur.

## Kurallar (her plan)
- **Ölçek:** `planlar.md`'deki ölçeğe uyulur; ardışık iki plan aynı ölçekte olmaz.
- **Donuk plan yok:**
  - Her plan ilk saniyeden hareket eder: yavaş kamera, kandil alevi, buhar, kumaş.
  - Eylemler sözcüğe bağlanır (`PE`, `Wd`).
  - `python3 tools/yenilik.py 5` 5 sn'yi aşan eylemsiz aralıkları listeler. O planlara kendi sözcük çapalı ara eylemini ekle.
- **Yürüyen ya da taşıyan figür** `walkScene` (`lib/fresk/walk.js`) ya da `araclar/hareket/` ile çizilir; ayak kaymaz.
- **Hassasiyet taraması:** her kare tam boyda ve 168 px'te `kanal/HASSASIYET.md` listesiyle taranır. Düzeltilen plan ile aynı seti kullanan komşu planlar yeniden bakılır: düzeltme yeni simge üretir.
- **Dinî karşılaştırma yapılmaz.**
- **Yazı yerleşimi:**
  - Ekran yazısı ve künye y ≤ 880'de kalır; alt bant altyazının yeridir.
  - x 120–1800 arası.
  - Künye ≥ 40 px.
  - Metinler planlar.json `yazi` alanından alınır.
  - Ölçümle denetlenir: `node tools/alt_bant.js`.
- **Bitiş (P073):** son 20 sn'de orta-sağ ve üst boş kalır (bitiş ekranı). "ekranda" sözcüğü DUR − 20'den sonra gelmelidir.
- **Belirlenimcilik:** `Math.random` ve `Date.now` kullanılmaz; `rng(tohum)`, `hash`, `noise1/2` kullanılır.
- **Hız:** mb=4 ile kare başına ≤ 1,2 sn. Kapı sahneleri 0,2–0,9 sn ölçüldü (`HAT_RAPORU.md`). Duvarlar `frescoWall` önbelleğiyle çizilir; her karede yeniden çizme.

## Deneme
```
cd filozoflar/seneca
node tools/kare.js <scratchpad>/k P027 P027:0.2 --mb=4 --jpg            # tek kareler (plan ortası / oranı); süre yazılır
node tools/kare.js <scratchpad>/k P027 --notext --jpg                    # yazısız
node -e "new Function(require('fs').readFileSync('lib/sahne/s2/servet.js','utf8'))"   # sözdizimi
python3 tools/kurgu_ozet.py <scratchpad>/oz 0.5 --sec='P0(2[6-9]|3|4[0-3])'           # kendi planlarının kurgu özeti
python3 tools/iskelet_uret.py --denetle                                  # her plan tam bir dosyada mı
node tools/alt_bant.js                                                   # yazılar alt bantta mı
```
Raporunu `lib/sahne/RAPOR_<sahip>.md`'ye yaz:
- çizdiğin planlar;
- ölçülen kare süresi;
- kendi kare taraman: yakalayıp düzelttiğin simgeler;
- motordan ve `SEN`'den istekler.
