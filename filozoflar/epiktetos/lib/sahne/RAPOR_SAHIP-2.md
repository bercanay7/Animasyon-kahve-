# SAHİP-2 raporu: D bölümü ve E01–E12 (P034–P064)

2 Aralık 2026. Yazdığım dosyalar: `lib/sahne/s2/atina.js`, `carsi.js`, `hucre.js`, `ruya.js` (git status'taki dört s2 değişikliğinin hepsi benim). Ortak dosyalara dokunmadım, commit yapmadım. Bulgular iddiadır, yönetmen doğrular.

## Çizilen planlar (31/31, yer tutucu kalmadı)
| Set | Planlar | Ne yapıldı |
|---|---|---|
| ATINA | P034, P035, P044, P053, P054 | Kutsal gemi (`holyShip`: pruva gözü, kıçtan sarkan yaprak çelengi, yelken dolma/boşalma/ters şişme), koşan spiral dalga frizi, kaçış yolu (perspektifli şerit) ve kese, gece hapishane (`prison` katmanda soğuk gölgede, kapı aralığı ışığı), limandan sabah kapısına plan içi eşikli geçiş |
| CARSI | P052 | İki metop yan yana (meander çerçeve): solda Otuzlar'a sırtını dönüp yürüyen Sokrates (walk.js), sağda hücrede oturan Sokrates; `boyun`da sol yarı söner |
| HUCRE | P036, P037, P040–P043, P045, P047, P050, P051, P055–P064 | Ortak oda (`S2.room`: duvar, yüksek pencere, gün ışığı lekesi, kapı + koridor ışığı + kapı aralığına kırpılı figür kancası, kandil), kline, tabure, oturan/ayakta figür kurucuları, Ksanthippe ve kundaklı bebek, öğrenciler, çocuklar |
| RUYA | P038, P039, P046, P048, P049 | Lir ve ışık (tanrı figürü yok), Ezop (tilki, zeytin ağacında peynirli karga; `çevirdi`de peynir düşer), kapı aralığından yere yelpaze açan sütun ve insan gölgeleri, duvarda gölge oyunu (kürsü, yargıçlar, `Seçmedin`de silinen sürgün yolu), tek çizgiye inen ışık |

**D09 (P042), merkez notu 3:** `sceneB` filmde çalışmıyor (`ZAMAN.planId` kapıda var, filmde yok). Mantığını `S2.sleeper`'a taşıdım ve st/Wd çapalarına bağladım. Örtünün üst kenarı koltuk altından başlıyor, yani göğüs açık. Yakın kol örtünün üstünde, gövde boyunca uzanıyor; tek konturlu (`S2.flatArm`), el kalçada. Göğüs, örtü kenarı ve el nefesle birlikte iniyor kalkıyor (`breath` 1,6, 1,25 rad/sn). Baş yassı yastıkta. `kıyamadı`da Kriton elini havada uzatıyor (değmeden) ve geri çekiyor. `bekledi`de pencere ağarıyor.

**Kollar:** yakın ve orta planlarda omuz ve üst kol `S2.sleeve` kumaşının altında kalıyor, yalnız ön kol ve el çıkıyor. Böylece eklem diski ve dikiş görünmüyor. Bu artık varsayılan (`sleeve: false` ile kapatılabilir). SAHİP-1'in `S1.arm`'ı yönetmen notundan sonra geldi, kullanmadım; iki çözümün birleştirilmesi başkanın kararı.

**Ortak yardımcılar:** `window.S2` (hucre.js'te tanımlı; öteki s2 dosyaları yalnız çizim anında kullanıyor): `room`, `door`, `bed`, `stool`, `seated`, `standing`, `lapHands`, `sleeve`, `sleeper`, `flatArm`, `walker`, `baby`, `mouth`, `bodyPt`, `dissolve` (plan içi eşikli çözülme), `students`, `emptyBed`, `tablet`.

## Sözcüğe bağlı eylemler
Eylemlerin hepsi planlar.json'dan alındı ve Wd ile kelimeye bağlandı. 5 sn listesindeki planlara eklediğim ara eylemler:
- P038: `rüya` lir ışıktan belirir, `Sokrates` uyuyan kıpırdar
- P040: `ulaşmadı` güneş tablete varır, `aktarır` izlerin yarısı silinmiş
- P041: `şafaktan` kapı aralanır, `kriton`/`girdi` Kriton yürüyerek girer
- P043: `görülmüştü` kaş çatılır, `limana` pencereye bakar, `olsun` Sokrates başını eğer
- P045: `Ya` kol iner ve avuç açılır
- P049: `ölürsen` aralık daralır, `Ama` aralığın önünden gölge geçer
- P052: `öldüren` baş kalkar, `eğiyor` baş eğilir
- P054: `toplandı` bir öğrenci boşluğa döner
- P057: `baktı`, `götürsün` (kapıda adamlar), `ağlıyor`
- P061: `gömelim` Kriton'un başı iner, `güldü` gülümseme açılır
- P062: `konuşan` baş kalkar, `benim` el göğse gider
- P063: `demekti` el açılır, `duyuyorum` öğrenci başını çevirir
- P064: `getirildi`, `kadınları`, `konuştu`, `söyledi`

Ayrıca her planda yavaş kamera, nefes ya da göz kırpma, kandil, ışık titremesi ya da dalga hareketi var. `tools/donma.py` ile ölçmedim; eylemsiz en uzun aralık ölçülmedi.

## Kare süreleri
mb=4, 1920×1080, kare başına (çizim + kodlama, kare.js): en az 0,14 sn (P040, P053), en çok 0,69 sn (P063, P058: 7–8 figür). 31 planın hepsi ≤ 1,2 sn. Ölçümler: `scratchpad/sahip2/sureler1.txt` ve `sureler2.txt`.

## Simge taraması (tam boy kareler; düzeltilen her plan yeniden çizildi ve yeniden bakıldı)
| Bulgu | Plan | Düzeltme |
|---|---|---|
| **Başın ardında büyük yuvarlak yastık: hale** | P042 (uyuyan) | Yassı yastık (ry 24) şiltenin üstünde, baş gövdeyle aynı hizada |
| Yatan figürün kolu dik kalkık, avuç yukarı (selam/dua) | P042 ilk deneme | Kol örtünün üstünde gövde boyunca, el kalçada |
| Kriton'un işaret kolu başın üstüne kalkık (selam) | P045 | El omuz hizasının altında, kapıya yatay |
| Kapı aralığında başsız figürler (kapının üst kenarı kırpıyordu) | P041, P057 | Kapı yükseltildi (üst y 372), içerideki figürler küçültüldü |
| Duvarda tavandan inen dikey ışık sütunu (ilahi ışık) | P047 | Işık yalnız figürün kapıya bakan yüzünde (`shadedFigure` light) |
| Kriton yatağın baş ucunu kavrıyor | P042 | El havada uyuyana doğru, değmeden |
| Oturan öğrenciler aynı yöne bakıyor, başlar eğik (saf) | P058, P063 | Yön, baş açısı ve duruş çeşitlendi; biri sırtı dönük pencereye bakıyor |
| Üç çocuk aynı yöne dizili (kuyruk) | P064 | Dağınık yerleşim (biri babasının dizinin dibinde); kapı kapanınca kanadın ardında kalıyorlar |
| Kapı önünde sıra hâlinde öğrenciler (dizi, kimlik sırası) | P054 | Konuşan ikili el açıyor, biri yaslanıyor, yönler karışık; duvar koyulaştırıldı |
| Gardiyan sakalsız, uzun saçlı (kadın okunuyordu) | P041 | Sakallı görünüş |
| Tablet arka yüzünde yatay damar (defter çizgisi, yazı) | P037 | Dikey damar. P040'taki izler harf değil, kıvrık çentik |
| Parlak dalgalı yol (yılan, şimşek) | P044 | Perspektifli şerit (aşağıda geniş) |
| Gece yapının üstünde koyu dikdörtgen kutu | P053 | Gölge yalnız yapının katmanında |
| Boş yatakta örtü yığını (kaya, ekmek) | P062 | Katlanıp yatağın ucundan sarkan örtü (beden biçimi yok) |
| Güneş lekesindeki demir gölgeleri kapkara çubuk (kafes) | P036, P055, P059 | Gölge alfası .55'ten .10'a indirildi, leke parlatıldı |
| Deniz düz kil alan | P035 | Koyu zemin üstünde kil spiral |
| Kalçada ve elde örtü (kucak örtüsü eli örtüyordu) | tüm oturanlar | Kucak örtüsü yakın koldan önce çiziliyor (`preArm`) |

Taranıp temiz bulunanlar:
- Haç: pencerede yalnız dikey demir var; lirin boyunduruğu kolların dışına taşmıyor; direk ve seren yelkenle T biçiminde.
- Secde ve diz çökme yok. Kan yok (kırmızı yalnız saç bandı ve kemer). Darağacı yok.
- Mezar taşı dizisi yok. Symposion yok (kâse bu sette yok). Meryem ikonası yok: Ksanthippe profilden, başında örtü ya da yuvarlak motif yok; topuz saçın parçası, bebek göğüste ve yana dönük.
- Melek ya da hayalet yok: yasalar yerde uzanan gölge, ayakta beden, kanat ve yüz yok.
- Zincir yalnız P036'da: bilekte yarım halka ve zemine kaybolan kesik çizgi.
- Sokrates'in sahnelerinde okunur yazı yok.

## Açık sorunlar
1. **P042, uyku ile ölüm:** Baş yastığa indirilince beden düz yatıyor ve *prothesis* (ölünün başında yas) okunması arttı. Uykuyu taşıyanlar: nefes, örtünün dışında gövde boyunca uzanan kol, kırık dizler ve Kriton'un uzanan eli. Tek karede belirsizlik sürüyor; kör okuma gerekli. Yan yatış motor işi.
2. **P046, yasaların gölgeleri** soyut kaldı. Yelpaze biçimli kara şeritler, uçlarında baş ve başlık var; "sütun ve insan" küçük boyda zor okunuyor.
3. **Ksanthippe'nin haykırışı (P056):** Kadın başında motor ağız açmıyor, kaş da yok. Ağız `S2.mouth` ile üstten çizildi; küçük ve zayıf.
4. **Yürüyen ve ayakta uzun khiton** bacak başına pilili pantolon gibi okunuyor (P041 Kriton, P052, P057, P064).
5. **Gündüz hücresi koyu kalıyor.** Güneş lekesi yarı saydam bir levha gibi.
6. **P054'teki boşluk** (Platon'un yokluğu) yalnız yerde soluk bir ışık; zayıf.
7. **P038** uyuyanın üstünde ışıklı lir: "görü" olarak bilerek seçildi. Tanrı figürü yok, ama ışık lekesi aşağı doğru yayılıyor.
8. Kucak örtüsünün altında uzak bacağın arkasından sarkan etek ucu süpürge gibi görünüyor (motor robe + lapDrape, K3'ten miras).

## Motordan istekler
1. **`sok.js`'teki `post` film.js'teki `post`'u eziyor** (aynı adlı fonksiyon bildirimi; sok.js sonra yükleniyor). Etkisi iki yerde:
   - `plan(..., {post})` ayarları yok sayılıyor.
   - Gren saniyeyi kare sayısı yerine kullanıyor (`fi = t`), bu yüzden 2 karede bir değil 2 saniyede bir değişiyor.

   `post.toString()` ile doğrulandı. sok.js'teki kapı fonksiyonları (`post`, `drawScene`, `sceneA`–`E`) yeniden adlandırılmalı ya da filmden çıkarılmalı.
2. `sceneB` vb. filmde `ZAMAN` olmadığı için çağrılamıyor. Kapı sahneleri `st` alacak biçime getirilirse SAHİP'ler kopya tutmaz.
3. **Tek konturlu kol** motorda (`lk.armMode: 'single'` ya da giysi kolluğu). Şimdilik `S2.sleeve` ve `S1.arm` iki ayrı çözüm.
4. Kadın başı için `mouthOpen`, `brow` ve `scowl`.
5. Yürürken uzun khiton: etek ucu iki ayak arasında tek parça kalsın.
6. Çocuk görünüşü (oran, baş); şimdilik efeb başı ve `headS`.
7. Yan yatan uyuyan figür (K3'ten süren istek).
8. `S2.dissolve` (plan içi eşikli çözülme) ve `S2.room`/`door` (kapı aralığına kırpılı figür kancası) ortak ilkel olabilir.

## Dosyalar (scratchpad, depo dışı)
- **Kurgu özeti** (31 plan, her plandan bir kare, oran 0,5, mb=4): `/tmp/claude-0/-home-user-Animasyon-kahve-/160559e0-f5d0-5ab7-a004-6be73aa43e8e/scratchpad/sahip2/SAHIP2_kurgu_ozeti.jpg` (sayfalar `.../scratchpad/sahip2/oz/sayfa01.jpg`, `sayfa02.jpg`)
- Tam boy tarama kareleri: `.../scratchpad/sahip2/s2/` (her plandan eylem anı) ve `.../scratchpad/sahip2/s2b/` (ikinci örnek: başlangıç ve son anları)

## Tur 2 (yönetmenin notları, 2 Aralık)
Düzeltilen her plana tam boyda yeniden bakıldı. Tarama kareleri: `scratchpad/sahip2/t2/`. Kurgu özeti: `scratchpad/sahip2/SAHIP2_kurgu_ozeti_tur2.jpg`.

| # | Not | Yapılan |
|---|---|---|
| 1 | P042: dışarıdaki kol dümdüz ve kaskatı, baş geriye düşmüş; ölü okunuyor | `S2.sleeper` yeniden kuruldu. Yakın kol dirsekten bükük: dirsek yastıkta, ön kol başın altına katlanıyor, avuç yastıkta başın ardında. Bu, uyku işareti olan "kol başın altında" duruşu. Baş öne ve göğse doğru (neck .3, head .2). Dizler kırık (hip .7, diz 1,15): örtü dizlerde tümsek yapıyor. Örtü göğüste, nefes sürüyor. Öbür kol örtünün altında. Yastık yassı kaldı. Kriton'un uzanan eli aynen korundu. P038 (rüyadaki küçük uyuyan) ve P041 de aynı yardımcıyı kullandığı için düzeldi. |
| 2 | P056: haykırış zayıf | Haykırış bedenle veriliyor: baş geriye ve yukarı (neck −.42, head −.32), gövde geri, hıçkırıkla küçük göğüs ve nefes atımı. Serbest el `son`da göğse gidiyor. Bebek öbür kolla göğse bastırılmış. Çene açık profil: ağız kesiği büyütüldü ve çeneye doğru açılıyor (`S2.mouth`). Kamera biraz geri çekildi, gövde kadrajda okunuyor. |
| 3 | P046: gölgeler soyut | Kapı sola alındı. Kapının sağındaki duvara aralıktan eğik bir ışık lekesi düşüyor. İçinde dört insanın uzun gölgesi var: farklı boy ve sakal, ikisi karşılıklı, ayakları zemin çizgisinde, hafif eğik. Arkada iki sütun gölgesi (gövde ve başlık). Yerde aynı insanların gölgeleri eşikten izleyiciye uzanıyor, baş aşağıda ve ışık kamasının içinde. İnsanların kendisi hiç görünmüyor. `yasaları`da gölgeler uzayıp koyulaşıyor, `kaçarken`de aralıktan bir gölge geçiyor. Gölgeler motor figürlerinin silüeti (`shadowFig`: tek katman, tek dolgu). |
| 4 | Uzun khiton pantolon gibi | Motor ayarı gerekmedi. `S2.wrap` (preArm, yakın koldan önce çiziliyor) iki şey ekliyor: kalçadan bileğe genişleyen tek parça A biçimli etek (ortada yarık yok, seyrek kıvrım) ve göğüs altından çapraz inip dizlerin hemen altında biten himation (kıvrımlı, kil kenarlı). Sarkan el kumaşın önünde kalıyor. Ayakta duran her figürde varsayılan (`S2.standing`; `wrap: false` ile kapanır). Yürüyenler için `walkScene`'in kopyası `S2.walk` yazıldı: preArm geçiriyor ve ayak kayması yok. Etkilenen planlar: P041, P045, P046, P048, P052, P054, P057, P058, P060, P063, P064. |

### Tur 2 taraması
- **P042:** Baş yastıkta, yastık yassı; başın ardında yuvarlak biçim yok. El yataktan sarkmıyor. İlk denemede el yatağın baş ucundan aşağı sarkıyordu (Marat'nın ölü kolu), ikincide parmaklar dik yukarı kalkıyordu (selam); ikisi de atıldı. Seçilen duruşta avuç yastıkta, başın ardında.
- **P056:** Baş geriye, göğüste el, pencereye bakıyor; yakarış ya da dua jesti olarak da okunabilir. Ağıt jesti olarak bilerek seçildi, ama kör okumada sorulmalı. Başın çevresinde halka yok. Topuz saçın parçası.
- **P046:** Gölgeler yere basıyor ve kenarları keskin; kanat yok, gövde yarı saydam değil. Melek ya da hayalet okunmuyor. Dört gölge sıra değil (ikisi karşılıklı).
- **Sarma:** Yeni simge çıkmadı. Kıvrımlar çapraz, haç ya da X yok.

### Tur 2 ölçümleri
Kare başına (mb=4): P046 0,94–1,05 sn (sekiz silüet), P058 0,82–0,86, P063 0,84, P064 0,83, P042 0,35, P056 0,34. Hepsi ≤ 1,2 sn. P046 sınıra yakın; gerekirse duvar gölgeleri 3'e indirilebilir.

### Tur 2'den sonra açık kalanlar
1. P056'da geriye atılmış baş ve göğüsteki el, ağıt kadar yakarış da okunabilir (kör okuma).
2. P046'daki gölgeler okunuyor, ama dört koyu insan silüeti küçük boyda "kalabalık gölgesi" gibi de görünebilir. Kanat ya da yüz yok.
3. `S2.wrap` motora `garment: 'himation'` (ayakta, dize kadar sarılı) olarak alınabilir. Oturan figürdeki `lapDrape`'in eşi olur.
