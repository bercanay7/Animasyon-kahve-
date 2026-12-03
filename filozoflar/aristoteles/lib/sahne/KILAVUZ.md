# Sahne üretim kılavuzu (Aristoteles)

Bu kılavuz set sahipleri içindir. Şu sırayla oku:
1. Bu dosya.
2. `planlar.md`: plan listesi (zaman, ölçek, ne, eylemler, hassasiyet).
3. Kendi set dosyaların (iskelet).
4. `lib/ari.js`: K3 kapısının sahneleri ve yardımcıları.
   - Sahneler: `sceneK`, `sceneG`, `sceneO`, `sceneY`.
   - Figür ve yürüyüş: `ariPlan`, `yurur`, `walkerFig`, `shadedFigure`, `head34` (`lib/vazo/bas34.js`).
   - Kişiler ve stiller: `LK_ARI`, `lkOgr(i)`, `LK_KAT`, `LK_AZT`, `PAL_ARI`, `PAL_AZT`, `STY_ARI`, `STY_LEK`, `SK`, `ST`.
   - Mekân: `stoa`, `stoaColumn`, `planeTree`, `acropolis`, `skyLight`, `lightGround`, `door`.
   - Nesneler: `papyrusSheet`, `seal`, `courierHand`, `bust34`, `scrollY`, `tabletY`, `lapDrapeY`, `rollHold`, `sackHold`.
5. `kapi/RAPOR_K3.md` (tur 1–3).

Kanal kuralları `CLAUDE.md`'de.

## Dosya düzeni ve sahiplik
- **SAHİP-1** (A ve B: kanca, Lykeion, İskender'in ölümü, suçlama; P001–P016): `lib/sahne/s1/*.js`
- **SAHİP-2** (C ve D: Hermias, ilahi, Lykeion'a dönüş, kaçış; P017–P035): `lib/sahne/s2/*.js`
- **SAHİP-3** (E ve G: Khalkis, vasiyet, derleyici, Politika, ölüm ve ayna, bitiş; P036–P054): `lib/sahne/s3/*.js`
- Yalnız kendi `sN/` dosyalarına yaz.
- **Ortak dosyalara dokunma.** Bunlar başkanındır:
  - kod: `lib/vazo/*`, `lib/film.js`, `lib/ilkel.js`, `lib/ari.js`, `lib/main.js`, `lib/yer_tutucu.js`;
  - sayfa ve veri: `film.html`, `render.js`, `planlar.*`, `timeline.js`, `tools/*`.
  - Motordan isteğini raporuna yaz; başkan ekler.
- **Adlar:** genel adlar dosya önekiyle başlar (`s3vasiyet_…`). Tercihen her şey `(() => { … })()` içinde olsun; `const` çakışması sayfayı durdurur.
- **Hazır sahneler:** dört plan K3 kapısının sahnesiyle bağlı.

  | Plan | Set | Sahne | Sahip | Dosya |
  |---|---|---|---|---|
  | P001 | EL | `sceneK` | SAHİP-1 | `s1/el.js` |
  | P008 | LYKEION geniş | `sceneG` | SAHİP-1 | `s1/lykeion.js` |
  | P009 | LYKEION orta | `sceneO` | SAHİP-1 | `s1/lykeion.js` |
  | P041 | VASIYET (E06) | `sceneY` | SAHİP-3 | `s3/vasiyet.js` |

  Sahip bunları kendi `plan(...)` çizimiyle değiştirebilir; değiştirmeden önce `kapi/RAPOR_K3.md`'deki simge derslerini oku.
- **Geçici dosyalar** scratchpad'de. Commit yapma. `pkill -f`, `playwright install`, `NODE_PATH` yok.

## Çekim sistemi (`lib/film.js`)
```js
plan('P038', (ctx, st) => { /* sahne: mantıksal 1920×1080 */ }, { over: (ctx, st) => { /* ekran yazıları */ }, mb: 8, post: { tex: .3 } });
ariPlan('P038', (ctx, t) => sceneY(ctx, t));   // kapı sahnesini kullanmak: ARI_PL = {t0: st.at, t1: st.end} kurulur
```
- `st`: `{ t, lt, d, p, at, end, id }`. Çekim bir sonraki planın çapasına kadar sürer.
- **Çapalar:** `S('E04')`, `Se('E04')`, `Wd('E04','kelime')`, `A('E04@kelime+0.3')`, `PA('P038')`, `PE('P038', 1)` (planlar.json eylemleri).
  - **Sabit saniye yazma.** Her olayı bir kelimeye bağla.
- **`Wd()` normalizasyonu** `tools/build_vo.py` norm1 ile birebir aynı: küçük harf, â/î/û → a/i/u, kesme işareti atılır, harf ve rakam dışı her şey atılır.
  - Kelime önce `WORDS.w` (seslendirme biçimi: `likeyon`, `markus`, `halkise`), bulunmazsa `WORDS.d` (ekrandaki biçim: `Lykeion`, `Marcus`, `Khalkis'e`) içinde önek olarak aranır. İkisi de çalışır.
  - Bulunamayan çapa konsola `kelime yok: …` yazar ve `WD_EKSIK`'e eklenir.
  - Kurulumda planlar.json'daki 128 çapanın hepsi çözüldü (eksik 0). Seslendirmedeki 27 â/kesmeli/İ'li kelime iki biçimiyle de bulundu.
- **Geçiş** planlar.json'dan gelir. Fade eşikli çözülmedir; gri ara kare olmaz.
- **Son işlem** (açık zemin varsayılanı): kil dokusu .26, açık sıcak vinyet, gren .05. Bilinçli karanlık bir sahne için `post: { vigDark: true }`.
- **Hareket bulanıklığı:** render'da 4 alt kare; hızlı harekette `mb: 8`.

## Üslup (K3, merkez onayı)
- **Açık zeminde kırmızı figür vazo** (beyaz zeminli lekythos geleneği). **Karanlık zemin yok.**
  - Zemin `lightGround` (açık pişmiş toprak / krem) ya da `skyLight` (gök).
  - Figür kırmızı figür kili, koyu dış konturlu (`STY_ARI`, `contourPx` 2,2).
- **Mimari ve büst beyaz zemin dilinde** (açık taş krem + seyreltik sepya çizgi; `ST`, `stoa`). Mimari kil rengi olursa figür sütuna karışıyor (kapı dersi).
- **Sokrates'e ait her an lekythos** (LEKYTHOS seti ve SON'un sol yarısı): kâse, örtülü yatan figür, hücre.
  - `whiteGround` + `STY_LEK`.
  - Sokrates bölümünden `sokrates/lib/sok.js` (`kylix`, `klineBed`, `LK_SOK`) kopyalanabilir; kendi dosyana önekle al.
- **SIIR seti** açık zeminde frizdir: meander bantları, altın-okra çizgi. Karanlık zemin yok (Sokrates dersi).
  - Erdem kişileştirmesi tanrıça değil; ışıkla verilir.
- **Aristoteles'in görünüşü:** kısa düzgün sakal (`BEARD_ARI`), kısa kır saç (`HAIR_ARI`; kel değil), himation (`LK_ARI`).
  - Yakın planda ¾ baş: `f.head34 = (G, J) => G.at(J.neckT, J.headA, () => head34(G, { pal: PAL_ARI }))`.
  - Genç ve sakalsız biri için `{ young: true }`.
- **Göz** küçük, bebek sıcak koyu kahve. **Karikatür birleşimi yok:** koyu siluet + bembeyaz göz + kıvırcık yuvarlak saç + çıkık ağız birlikte kullanılmaz.

## Zorunlu kurallar (kapı dersleri; merkez)
1. **Kölelik geçen her karede ten serinin tonudur** (kil `#C9703F`, koyu kontur). Siyah ya da koyu siluet insan uzvu yok; "KÖLE" sözüyle ırk temelli köleliğe gönderme okunur (kapak tur 3, engelleyici).
   - Kuryenin eli de kil renginde; yeni koyu lacivert-gri kumaştır (`courierHand`).
2. **Zincir, pranga, halka yok.** Bilekte bant ya da halka da yok: `noHemBand`, `noBelt` açık.
   - Azat üslupla verilir: açılan kapı, bırakılan alet, elinde torbayla yürüyüp giden figür.
3. **Hermias'ın ölümü gösterilmez:** boş taht ve gölge. Devrilmiş kupa yok; kâse Sokrates'in simgesidir.
4. **Ölüm ve hastalık sahnesi (VASIYET, G01):**
   - düz ağız (`mouthFlat` / head34 taban düz);
   - yeşil örtü yok (sanduka); örtü pişmiş toprak turuncusu, dikey kıvrımlı, yatağın önüne sarkar (kefen ya da sargı okunmasın);
   - başın arkasında konturlu yastık yok (hale); sırt yuvarlak dürülmüş şala dayalı, omuz hizasının altında;
   - saçın çevresine açık çizgi çekilmez (hale).
5. **Kalabalıkta siluetler değmez.** Yakın ölçüde boşluk ölç; kapıda en küçük 40 px'ti.
6. **Saf okunan dizi yok.** Aynı yükseklikte, aynı yöne, eşit aralıkla yürüyen ya da duran figür dizisi olmasın. Bunu dört yolla kır:
   - derinlik: biri geride ve yukarıda, ölçek %92;
   - eşit olmayan aralık;
   - farklı bakışlar;
   - bir ton ayrı himation.
7. **Her figürün ayağı bir yüzeyde.** O1 dersi: geride yürüyen öğrenci havada kalıyordu. Geride olan stoa basamağının üstüne basar, önündekiler zemine. Zemin çizgisi olmayan yerde figür yükseltilmez.
8. **Kapıdan çıkan figür ölene benzemez** (Y dersi, "ruhun çıkışı" okunmasın).
   - Sakalsız genç, elinde torba; eşikte bir an geri bakar, sonra çıkar.
   - Dışarısı düz gündüz kremi, parlak beyaz ışık yok.
9. **Yürüyen ya da taşıyan figür** `araclar/hareket` ile (`yurur` + `walkerFig`): ayak kaymaz. Dönüş: önce baş (`headBack`), sonra gövde.
10. **Ekran yazısı y ≤ 880** (alt bant altyazının); x 120–1800; künye ≥ 40 px. Yazı metinleri planlar.json `yazi` alanından gelir. Görüntü içindeki Yunanca da y ≤ 880.
11. **Yunanca yazı** kaynaktan kopyalanır, ezberden yazılmaz.
    - Kaynak: `kaynak/*_grc.txt`.
    - Biçim: aksansız, büyük harf, bitişik (dipinto harfleri, `dipinto`).
    - Kapak ve EL'de DL V.14 (Ambrakis, azat), VASIYET 'satılmasın'da DL V.15.
12. **Kollar** yakın ve ayrıntı planlarda tek kontur (`lk.smooth`); manken dikişi görünmez.
13. **Dinî karşılaştırma yok.** Tanrı figürle çizilmez, ışıkla gösterilir. Delfi'de heykel ve yazıt.
14. **Kalkık kol yok** (selam ya da yemin). Jestler göğüs hizasının altında. İşaret parmağı kimseye uzanmaz.

**Hassasiyet taraması** tam boy karede yapılır, `kanal/HASSASIYET.md` listesiyle. Bakılacaklar:
- hale, haç, darağacı;
- secde ya da diz çökme, el ele yürüyüş, toplu selam;
- kan, sanduka, kefen, mezar taşı dizisi, namaz safı;
- symposion, kutsal kâse, çıplaklık.

## Kurallar (her plan)
- **Ölçek:** planlar.md'deki ölçeğe uy; ardışık iki plan aynı ölçekte olmaz.
- **Donuk plan yok:** her plan ilk saniyeden hareketlidir (yavaş kamera + kumaş, ışık, nefes) ve eylemleri sözcüğe bağlıdır.
- **Dram ölçüsü:** gerçekçi yara ya da kan yakın planı yok, yöntem tarifi yok, ölüm güzellenmez.
- **Belirlenimcilik:** `Math.random` ve `Date.now` yok; yalnız `rng(tohum)`, `hash`, `noise1/2`.
- **Hız:** mb=4 ile kare başına ≤ 1,2 sn. Kurulumda en ağır plan P041: 0,94 sn.

## Deneme
```
cd filozoflar/aristoteles
node tools/kare.js <scratchpad>/k P041 P041:0.2 --mb=4 --jpg     # tek kareler
node tools/kare.js <scratchpad>/k P041 --notext --jpg            # yazısız
node -e "new Function(require('fs').readFileSync('lib/sahne/s3/vasiyet.js','utf8'))"   # sözdizimi
python3 tools/iskelet_uret.py --denetle                          # her plan bir kez, doğru dosyada
python3 tools/kurgu_ozet.py <scratchpad>/oz 0.5 --sec='P0(3[6-9]|4|5)'   # setinin kurgu özeti
node tools/alt_bant.js …                                         # ekran yazısı y ölçümü (aracın başındaki kullanım)
```
Raporunu `lib/sahne/RAPOR_<sahip>.md`'ye yaz. İçinde şunlar olsun:
- çizdiğin planlar;
- ölçülen kare süresi;
- kendi kare taraman: yakalayıp düzelttiğin simgeler;
- motordan istekler.
