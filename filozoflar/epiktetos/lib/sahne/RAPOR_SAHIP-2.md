# SAHİP-2 raporu: D Nero'nun son gecesi, E sürgün, F okul (P028–P053, 3:07–6:02)

2 Aralık 2026. Bulgular iddiadır; yönetmen karede doğrular. Commit yok. Yalnız `lib/sahne/s2/*.js` ve bu dosya yazıldı.

**Numara notu:** görevde "P030–P055" yazıyordu. `planlar.md`/`planlar.json` ve iskelet dosyalarında SAHİP-2'nin planları **P028–P053** (aynı süre aralığı, 3:07–6:02). Ben dosyadakileri çizdim. Görevdeki eşlemeler şöyle: "P032 Nero'nun ölümü" = **P030**, "P044 Epaphroditos'un ölümü" = **P040**, "P046 iki yarı" = **P041**.

## Dosyalar
- `s2/ders.js`: SAHİP-2'nin ortak yardımcıları `window.S2E` (s2 içinde ilk yüklenen dosya), DERS planları.
  - Yardımcılar: kamera, oturan ve ayakta duran figür, değnek, **topal yürüyüş `S2E.limp`**, ders odası, yaşlı Epiktetos, öğrenci, sıra, tablet, rulo, friz paneli.
- `s2/roma.js`: fresk gece manzarası (açık ton), çiftlik evi, at (toynaklar adım çözücüyle), fresk koridoru, fresk yürüyüşçüsü + halka.
- `s2/saray.js`, `s2/yol.js`, `s2/ev.js`, `s2/kaynak.js`: kendi planları.
- Ortak dosyaya dokunulmadı. `epk.js`/`fresk.js` yalnız çağrıldı. `sceneB` doğrudan kullanılmadı (filmde olmayan `ZAMAN`'a bağlı); onaylı görünüm `S2E.room` + `oldSeat` + `wideRoom` ile yeniden kuruldu.
- Hiçbir planda ekran yazısı yok (planlar.json'da `yazi` boş). `over` verilmedi.
- Post:
  - vazo: `{tex .3, vig .5}`
  - fresk: `{tex .22, vig .4}` (film varsayılanı .55 kil dokusu açık zemini karartıyordu)

## Çizilen planlar (eylem → çapa)
| Plan | Ölçek | Ne / eylemler |
|---|---|---|
| P028 | yakın | Fresk, Epaphroditos tomarı göğüs hizasında tutar. Kandil ayağı önde. @görevi tomar sarılır; @olacak baş kalkar. Bilekte halka. |
| P029 | geniş | Fresk gece manzarası (açık gri-mavi gök, ay sağ üstte). Roma tepede; @çöküyor saray pencereleri birer birer söner. @kaçıyor dört kişi + yedekte at yola çıkar (walkScene; at toynakları `gait`). @Epaphroditos halkalı figürün bileği parlar. |
| P030 | orta | Çiftlik evi, içerisi kandil ışığı. @atlıların: ufukta toz + küçük atlılar yaklaşır. @kıyıyor: kapı kapanır, kapı ve pencere ışığı söner (yöntem yok). @Epaphroditos: kapı aralanır, aralıkta halkalı el. |
| P031 | yakın | Epaphroditos profil siluet, ay sağ üstte (başın önünde). @bedelini bulut ayı örter, kare bir ton koyulaşır, baş eğilir. |
| P032 | orta | Vazo. Epiktetos (kırk yaşında, diz boyu khiton: bacak görünsün) kapıdan topal adımla değnekle çıkar. @özgürlüğüne kapı arkasında kapanır. @kaynaklar durur, geriye bakar. @söylemiyor omuz silker (boş el yana açılır, baş eğilir). |
| P033 | geniş | Roma'da revak. Epiktetos ayakta, değnekli. @dersleri eli açılır. @felsefe iki genç ayaktan basamağa oturur (ayak sabit, IK). Üçüncü genç ayakta (saf yok). |
| P034 | ayrıntı | Yazısız ferman rulosu. El (motor kolu) yukarıdan iner. @mal balmumuna basar, kısa sarsıntı. @oldu el kalkar. İz: halka çerçeve + iki defne yaprağı, kartal yok. Mum koyu okra (kırmızı değil). |
| P035 | geniş | Fresk senato. Domitianus kürsüde, altın defne tacı. @Domitianus arkası dönükken döner (yatay ölçek çevrimi). @kararıyla tomarı göğüs hizasında tutar. @filozofları üç sakallı figür kapıya yürür. @kovuyor kapı açılır, geçen figür kapı aralığında kırpılır. Asker ve şiddet yok. |
| P036 | yakın | Kapı eşiğinde yüz. @suçu göz kırpar, baş yana. @filozof baş kalkar, sağa yürüyüp kadrajı geçer (bacak kadraj dışı). |
| P037 | geniş | Vazo denizi (dalga bantları) + gemi. @denizi gemi ilerler. @yunanistanın/@Nikopolis kamera kıyıya kayar, iskele uzanır, adam iskeleden kıyıya topal adımla iner. Ayak ve değnek ucu `groundOf(iskele)` üstünde sabit. |
| P038 | orta | Yaşlı Epiktetos ve bir genç. @sürgüne el yola uzanır (göğüs altı, açık avuç). @gülerek kapalı ağızlı gülümseme. @neşeyle el açılır. |
| P039 | geniş | Boş fresk koridoru, kandiller. @sıra alevler rüzgârla kıpırdar. @efendisine kapı aralığında Epaphroditos adım atar, durur, halka parlar. |
| P040 | orta | @gerekçesiyle iki miğferli asker (silahsız) soldan gelir. @epaphroditosu baş eğilir. @sürgüne üçü sağa yürür, kapıdan geçerken kırpılır. @öldürtüyor (+0,25 sn) çift kanat kapanır, kandil söner, duman. @yirmi boş koridor. |
| P041 | geniş | İki yarı, sert ayraç (x 956–964), saydam karışım yok, her yarı kendi kırpımında. Sol: fresk koridorunda Epaphroditos sola uzaklaşır; @saraydan kandil söner, sol yarıya gri örtü. Sağ: vazo ders odası; @sürgünden örtü kalkar, aydınlanır; @odasına bir genç girer. |
| P042 | ayrıntı | Boş diptikh tablet. Kalemi tutan el (motor kolu, sağ üstten) iner. @ulaştı tablete değer, ilk satırı çizer. |
| P043 | geniş | Kapı B görünümü. @gençler iki genç sağdan girer (walkScene), farklı anda durur. @konuşuyor Epiktetos el açar. Arrianos tablete yazar. Kimsede kırmızı saç bandı yok. |
| P044 | yakın | Arrianos (genç, profil) yazar. @Arrianos başını kaldırır. @tarihçi yeniden yazar. |
| P045 | orta | Olgun, sakallı Arrianos, masada eski tabletler ve kandil (önde). @mektupta rulo açılır. Ara eylemler: @söylediyse başını tabletlere çevirir, @elimden yeniden yazar. @kelimeleriyle kalem durur. |
| P046 | ayrıntı | Rulo baştan aralık. @cümleyle ilk sütun açılır. @elimizde ikinci sütun açılır. @bazıları sütun çizgisi belirir. Okunur yazı yok. |
| P047 | geniş | Açık zeminli vazo frizi. @düşündüğümüz sol figür boyanarak belirir (el çenede). @istediğimiz el dizine iner. @kaçındığımız baş döner. @elimizde sol pano ısınır. @bedenimiz aryballos + strigil + sandalet, @malımız kese, @ünümüz defne tacı: sırayla sağa kayar, küçülür. @değil sağ pano solar. |
| P048 | orta | Gece evi. Figürsüz dikdörtgen niş; demir kandil pencere pervazında. @demir pencerede baş-omuz gölgesi. @çalınıyor kol (pencere aralığında kırpılı) kandili alır, dışarı çeker. @kendine Epiktetos soldan topal gelir. @toprak toprak kandili pervaza koyar. |
| P049 | yakın | Kapı C görünümü. Kandil açık avuçta (yumruk değil). Ara eylemler: @hırsız(ilk) kaş kalkar + gülümseme, @benden baş yana, @ama alev kıpırdar. @hırsız#1 kandil yüzün önüne, çene altına kalkar. |
| P050 | geniş | Ders odası. @nereye Epiktetos'un eli açılır. @bastırmak sıradaki öğrencinin diz hizasındaki kapalı eli açılır, omuz gevşer. @ayırmak Epiktetos başını sallar. |
| P051 | orta | Epiktetos tabureli. @yalnız baş ve omuz düşer. @dostu sağdan kadın kundakla girer. @bebeği#1 kundak Epiktetos'un kucağına geçer (sakallı, profil, baş bebeğe eğik). @büyütüyor hafif gülümseme. Hale ve disk yok; kandiller yerde ve rafta, başların arkasında değil. |
| P052 | ayrıntı | Süssüz kodeks (düz koyu kapak, baş harf ve haç yok). @yorumcudan sayfa çevrilir (yatay ölçek), arkada yeni satırlar. |
| P053 | orta | Ders odası duvarında boş friz çerçevesi. Ara eylemler: @anıyor baş duvara döner, @beş kamera duvara kayar, @yazmamış el kalkar (göğüs altı). @Sokrates friz soldan boyanarak belirir: kel, basık burun, sakallı oturan figür. |

5 sn listesindeki planlar: P045, P049, P053. Üçüne de yukarıdaki sözcük çapalı ara eylemler kondu.

## Yürüyüş (ayak kayması)
- Yürüyen her figür `walkScene` ile ya da `S2E.limp` ile çiziliyor. `S2E.limp`, `walkScene`'in kopyası; adım `gait()` ile, ayak x'i yol integralinden geliyor.
  - Aksak bacak alçak ve kısa adım atar; faz kayması .42 (eşit olmayan ritim).
  - Aksak bacağa basışta gövde değneğe eğilir, kalça iner.
  - Değnek ucu da `gait` ile basar (yerde sabit).
- `araclar/hareket/hareket.js` kullanılmadı, çünkü `film.html`'e satır eklemek gerekiyordu (ortak dosya).
- Atın toynakları da `gait` ile çözülüyor.
- **Şerit kanıtı (`serit.js`) üretilmedi:** açık kalanlar arasında.

## Kare süresi (mb=4, 1920×1080, 52 kare)
- En yavaş: P043 0,90 sn, P050 0,86 sn, P033 0,72 sn, P038 0,74 sn.
- Fresk ve ayrıntı planları: 0,14–0,62 sn.
- Hepsi ≤ 1,2 sn. Konsolda hata ya da "kelime yok" uyarısı yok.

## Simge taraması (tam boy kareler; düzeltilen kareye ve komşuya yeniden bakıldı)
| Bulgu | Plan | Düzeltme |
|---|---|---|
| Uzanmış düz kol + yumruk ileri (selam/yumruk) | P028 | Tomar daraltıldı ve göğse alındı. Kol bükük, el rulonun ucunu tutar. |
| Kalkık yumruklu kol (yumruk + kalkık kol); gencin yüzü kadraja giriyordu | P042 | Gövde sağ üstte kadraj dışında, kol aşağı iner. Kalem önce, el üstte çizilir. |
| Yumrukta kandil (yumruk) | P049 | Kandil açık avucun üstünde (`wrN` ile el ileri). |
| Göğüs hizasında yukarı bakan açık avuç (dua eden el) | P047 | El çeneden dizine iner. |
| Dik, yuvarlak tepeli koyu himation nesnesi (mezar taşı / tabut) | P047 | Aryballos + strigil + sandalet, yerde yatık. |
| İple asılı yuvarlak şişe (darağacı / ip) | P047 (ara deneme) | Askı kaldırıldı, nesneler yerde. |
| Yatay, uzanmış düz kol (selam) | P053 | El göğüs altında, dirsek bükük (`way` jesti). |
| Uzun kırmızı dikey perde (kan çizgisi) | P039 | Kaldırıldı. Yerine alevler kıpırdar. |
| Halka parıltısı figürü bütün saran turuncu ışık (hale benzeri) | P039 | Parıltı yarıçapı 40·s'den 9·s'ye indi. |
| Kandil ayağının ışığı yürüyen figürün başının arkasında (hale) | P041 | Kandil x 980'den 1380'e (figürün arkasından uzak). |
| Domitianus'un tacı kırmızı bant (kan/saç bandı) | P035 | Taç rengi altın (`sty.red = FR.gold`). |
| Kadın figürde kırmızı saç bandı (motor fem başında hep `sty.red`) | P051 | `STW.red` koyu saç rengi. Motor isteği aşağıda. |
| Öğrencilerde kırmızı saç bandı (`lkGenc` tek indisler dışında bant çiziyor) | tüm DERS | `S2E.lkG` hep `noBand: true`. |
| Sırada üç özdeş oturan (saf) | P033 | Üçüncü genç ayakta. |
| Senatörler aynı duruşta sıra | P035 | Baş, gövde ve boyun açıları farklı (az. Kör okumada sorulmalı). |
| Hırsızın kolu duvar üstünde gri hortum gibi | P048 | Kandil pervaza alındı, kol pencere aralığında kırpılı. |
| Kölede/gençte çıplak bacak yok; topal adım uzun robda görünmüyordu | P032, P037 | Diz boyu khiton (`S2E.LK_WALK`). |

Taranıp temiz bulunanlar:
- **Hançer, boğaz, kan:** yok. P030 ve P040'ta ölüm yalnız kapı + ışık.
- **Zincir, pranga:** yok. Halka hep Epaphroditos'un ön kolunda.
- **Haç:** yok. Pencerelerde dikme yok. Gemide direk + seren T biçiminde, yelken altta. Kodeks süssüz.
- **İkona:** P051'de yok (hale, disk motifi ve cepheden yüz yok).
- **Mühür:** kartal yok.
- **Sorgu odası:** yok. P045'te tek figür + masa; P035'te masa yok.
- **Secde:** yok. Eğilen ya da diz çöken figür yok.
- **Karikatür:** göz küçük ve koyu, saçlar düz.

## Motordan istekler (başkan)
1. `figure.js`: kadın başı (`lk.fem`) `lk.noBand`'e uymuyor, saç bandını her zaman `sty.red` ile boyuyor. `noBand` fem'de de geçerli olmalı.
2. `epk.js` `lkGenc(i)`: tek indisler dışında kırmızı bant açık. Kılavuz "kırmızı saç bandı yok" diyor, `noBand: true` sabitlenmeli.
3. `sceneB` ve `sceneC` filmde olmayan `ZAMAN`'a bağlı. Film için `(ctx, t, {t0, t1})` imzalı bir sürüm yararlı olur.
4. Topal yürüyüş için ortak bir `limpScene` (benim `S2E.limp`) epk.js'e taşınabilir. SAHİP-3 (P058 topal yürüyüş) de kullanabilir.

## Açık kalanlar
- Yürüyüşlerin `serit.js` şerit kanıtı yok. Ayak sabitliği yapı gereği (`gait`) var, ama karede ölçülmedi.
- P040: kapıdan geçen figürler kapı kenarında düz kırpılıyor; kör izlemede "kesildi" okunabilir.
- P029: Roma tepesinin sol altında dik bir kenar var (küçük). At gövdesi basit.
- P044: yakın planda üstte boşluk fazla; çerçeve sıkılaştırılabilir.
- P051: kundak "somun" okunabilir; kör okumada sorulmalı.
- P033, P035: oturan dizilerde saf riski düşük ama kör okumada sorulmalı.
- Sokrates frizi P053'te yalnız son 3 sn görünüyor (çapa F12@Sokrates). Sahne P064'te (SAHİP-3) sürüyor.

## Kurgu özeti
`python3 tools/kurgu_ozet.py <scratchpad>/s2/s2oz 0.5 --sec='P0(3|4|5)'`. Regex P028–P029'u kapsamıyor; onlar tek karelerle bakıldı.
- `/tmp/claude-0/-home-user-Animasyon-kahve-/ad71ff4b-0495-52d0-975a-b5eb19af7b27/scratchpad/s2/s2oz/sayfa01.jpg`
- `/tmp/claude-0/-home-user-Animasyon-kahve-/ad71ff4b-0495-52d0-975a-b5eb19af7b27/scratchpad/s2/s2oz/sayfa02.jpg`
- `/tmp/claude-0/-home-user-Animasyon-kahve-/ad71ff4b-0495-52d0-975a-b5eb19af7b27/scratchpad/s2/s2oz/genel.jpg`

Denetim kareleri: `/tmp/claude-0/-home-user-Animasyon-kahve-/ad71ff4b-0495-52d0-975a-b5eb19af7b27/scratchpad/s2/k/` ve `/tmp/claude-0/-home-user-Animasyon-kahve-/ad71ff4b-0495-52d0-975a-b5eb19af7b27/scratchpad/s2/zam/`.

## Fable düzeltmeleri (2. tur; `fable/izleyici_sentezi.md`, `fable/mercek_hassasiyet.md`)
| Bulgu | Plan | Düzeltme |
|---|---|---|
| Asker Epaphroditos'un elini tutuyor, "el ele yürüyüş" okunuyor (mercek [4]) | P040 | Askerler arası 190 px. Askerlerin kolları kendi yanında (`shN/shF ≈ 0`). Epaphroditos'un elleri önde, bel altında; kimse tutmuyor. Mızrak ya da kalkan eklenmedi (şiddet yok). |
| Kundak "somun/ekmek" okunuyor, kadın kalça hizasında tek elle taşıyor; etekten çıplak bacak kıvrımı görünüyor (mercek [5]) | P051 | Yeni `baby()`: bantlı kundak, ince saçlı baş, kapalı göz, burun ve ağız çizgisi, kundaktan çıkan küçük el (×1,4). Kadın iki kolla göğüs hizasında taşıyor. Epiktetos alınca bebeğin başı omzuna doğru. Kısa ve alçak adım (stride 20): diz eteğin içinde. Hale ve disk motifi yok. |
| 5:52–5:58 boş çerçeve; Sokrates 6:00'da geliyor | P053 | Friz `anıyor`da başlıyor, dört aşamada doluyor (her biri sözcükte, soldan sağa fırça kenarıyla): (1) @anıyor kel, basık burunlu düz siluet; (2) @beş iç çizgiler, soluk; (3) @yazmamış yanında boş açık rulo; (4) @Sokrates tam renk. Kamera duvara `anıyor`da kayıyor. |
| İki soyut nesne art arda (P052 tam ekran sayfa, P053 friz) | P052 | P051'in odası yakın planda sürüyor (`S2E.ev51`). Şerhin kodeksi sol üstte köşe panosu olarak @dört'te açılıyor, @yorumcudan'da sayfa çevriliyor. Ölçek artık "yakın + pano" (P051 orta → P052 yakın → P053 orta). |
| El kitabında nesneler küçük | P046, P047 | P046: kamera 1,18→1,30 (rulo kareyi dolduruyor). P047: nesneler ×1,5. "Beden" artık Epiktetos'un değneği + sandalet (filmin motifi). Değnek, kese ve defne tacı her biri kendi sözcüğünde (@bedenimiz / @malımız / @ünümüz) 1,6 sn'de karenin dışına çıkıyor. Düşünen figürün yüzünün önünde üç kısa fırça işareti @düşündüğümüz / @istediğimiz / @kaçındığımız'da sırayla yanıyor (başın arkasında değil). |
| (ek, mercek [7]) Oturan Epiktetos'ta arkadaki açık renkli bacak görünüyor | P038, P043, P050, P053 (`S2E.oldSeat`) | Uzak ayak yakın ayakla aynı yere (`feet [26, 26]`). Bacak büyük ölçüde gizlendi; diz altında küçük bir çıkıntı kalıyor (açık). P041 ve P051 de aynı oturuşu kullanıyor. |

Düzeltmelerden sonraki tam boy kontrol P040, P046, P047, P050, P051, P052 ve P053'te yapıldı. Yeni simge bulunmadı:
- Haç, selam, kalkık yumruk yok.
- Hale yok: P052'de pano başın uzağında; P047'deki işaretler yüzün önünde.
- Kan yok, ikona okuması yok.

Kare süresi en çok 0,74 sn (P052, iki katman).

**Açık:**
- P053'ün siluet aşamasında khitonun bazı parçaları renkli kalıyor; tam düz siluet istenirse motor işi.
- P051'de kadının eteğinin arka kenarında ince bir çizgi var.
- P052'deki pano duvarda asılı bir levha gibi de okunabilir.
