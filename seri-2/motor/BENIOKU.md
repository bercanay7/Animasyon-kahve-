# Seri 2 motoru (K0, 14 Aralık 2026)

`lib/`: Aristoteles kapısının vazo motorunun kopyası (`filozoflar/aristoteles/kapi/vazo/lib`, ilk serinin en yeni hâli). Bölümler bu motoru okur, kopyalamaz (`seri-2/YONETIM_FARKLARI.md` §2).

## Üslup denemesi (`deneme/`; `seri-2/USLUP.md`)
15 sn, fırtına → ada, kredisiz ve sessiz. İki sürüm:
- `?v=a`: yalnız vazo dili. Tek düzlem, bütün kareye aynı yavaş itme; geçiş kil rengine 1,2 sn'lik kısa daralma.
- `?v=b`: vazo + sahneleme katmanı:
  - 3 katman paralaks ve ön plan bulanık dalga ya da kaya;
  - ön plan dalga silmesi: dev dalga alttan yükselir, sonra perde gibi kalkar;
  - tek ışık vurgusu: şimşeğin düştüğü yerde hale, adada güneş halesi;
  - ostrakon kaynak kartı.

- `?v=c` (14 Aralık, merkezin Neon ve Carbon okumasından sonra): B'nin vazo diline çekilmiş hâli.
  - Bulanıklık yok. Ön plan dalgası ve kayalar keskin konturlu; dalganın içinde kil rengi kazıma çizgisi var.
  - Geçiş dalgası vazodaki dalga frizinin dev hâli; kazıma yalnız dalganın içine düşüyor.
  - Hale yok: güneşte düz disk ve çizgisel ışın, şimşek yalnız çizgi.
  - Ostrakonun kırık kenarı düzensiz; yazı zemine boyanmış gibi (dipinto), daktilo gibi açılmıyor.
  - Kürek, kırık gövde tahtası ve iki kalasla birlikte enkaz olarak duruyor; parçalar birbirini kesmiyor, haç okunmasın.
  - Enkaz bütün sürümlerde aynı.

- `?v=d`: C'ye ek olarak üstte meander ve altta dil frizi, siyah figür. Figür içi kazıma yoğunluğu motorda henüz yok (K0 işi; `seri-2/USLUP.md`).

- `?v=e` (14 Aralık, Neon ve Carbon'un C okumasından): D'ye ek olarak
  - bütün siyah kütlelerde (geçiş dalgası, ön dalga, gemi) açık kil kazıma ve ince açık kontur;
  - güneş ışınsız düz disk;
  - ostrakon yok, "ODYSSEIA V" aralıklı harflerle doğrudan zemine (dipinto);
  - enkaz tek kalas ve kürek (palası sağ üstte, sapı sol altta), Odysseus'tan açık tonda, kesişmez;
  - adada ön plan kayası yok (vazonun tek zemin çizgisi);
  - **figür (merkezin kod önerisi, 14 Aralık):** motorun hazır kazımaları açıldı: `anat`, `noInner: false`, etek ve kenar bandı. `smooth` ve `noCurls` açık kaldı (kukla ve karikatür riski). Ölçek 5,5. Siyah figür, kısa khiton; khitonda kil rengi kıvrım çizgileri var;
  - figürün yanında dikey Yunanca ad yazıtı ΟΔΥΣΣΕΥΣ (`dipinto()`; vazo ressamları figürü adıyla yazardı);
  - ada kayası siyah, kil kazımalı.

- **F (14 Aralık, `?v=e`'nin son hâli; merkezin E bakışından):** geçiş dalgasının gövdesinde büyük, açık kil sarmallar var; çizgi kalınlığı ölçekle büyüyor. Tam örtme yalnız geçişin ortasında, yaklaşık 0,1 sn. Karanlık payı (parlaklık < 25) 7,2 sn'de %51, 7,4'te %65, 7,5'te %73 (sarmallarla), 7,6'da %60, 8,0'da %4.

- **F2 (14 Aralık; Neon ve Carbon'un E okumasından):**
  - baş: profil ve sivri sakal (`beard: 'pointed'`); kazıma kalın (`lineK` 1,35, `cutCol` #E39A62);
  - "ODYSSEIA V/VI" kalktı (kaynak açıklamaya); ΟΔΥΣΣΕΥΣ iri (38) ve figürden ~100 px uzakta;
  - zemin düz (degrade ve vinyet yok), bulut opak, güneş keskin kenarlı düz kil disk;
  - kürek çıktı, yalnız kazımalı kalas kaldı;
  - şimşek yerine stilize, çift uçlu, halesiz Zeus şimşeği (`bolt`).

Figür karşılaştırması: `Q='&fig=kirmizi' node deneme/kare.js e 11 x.jpg` kırmızı figür, `&fig=hip` hipwrap.
- Kırmızı figür açık zeminde zeminle aynı tona düşüyor.
- Hipwrap'in sarkan kuşak ucu küçük boyda kılıç ya da orak okunuyor.
- **Seçim: siyah figür, kısa khiton.**

Komutlar (depo kökünden):
- Video: `node seri-2/motor/deneme/render.js a <çıktı.mp4>` ve `... b <çıktı.mp4>`. Ortam değişkenleri `WORKERS=4 MB=4`; süre 45 sn (a) ve 104 sn (b).
- Tek kare: `node seri-2/motor/deneme/kare.js b 7.4 <çıktı.jpg>`.

Bilinen eksikler (deneme için kabul):
- Ada planı 6,8 sn boyunca yalnız itme ve deniz hareketiyle duruyor. Gerçek bölümde sözcüğe bağlı eylem gerekir.
- Ada kayası düz bir yığın gibi duruyor.
- Figür ayakta; destanda Odysseus kıyıya bitkin vurur.

## Deniz ilkelleri (`lib/deniz.js`, K0, 14 Aralık)
F2 denemesinden damıtıldı. Bölümler bunları çağırır, kopyalamaz. Sınama sayfası `deneme/deniz.html?t=1.3`.
- `dzKontur(c, fn)`: siyah kütleye ince açık kontur; 4 yönlü 2 px gölge, bulanıklık yok.
- `dzDalga(c, x0, x1, y, h, ph, o)`: kazımalı dalga bandı. Açık kontur ve tepe kazıması var; h ≥ 300'de gövdede büyük açık sarmallar çıkar (geçiş dalgası).
- `dzDeniz(c, x0, x1, y, rows, h, t)`: kazımalı deniz satırları.
- `dzGemi(c, x, y, s, t, { kurekci, dumen })`:
  - kaplama kazımalı, açık konturlu gemi;
  - profil kürekçiler: kambur gövde, burunlu baş, küreğe uzanan kol (kardan adam okunmasın);
  - `kurekci` seri boyunca azalır: tayfanın eksilmesi görünür.
- `dzSimsek(c, x, y, s, a)`: stilize, çift uçlu, halesiz Zeus şimşeği.
- `dzDisk(c, x, y, r, col)`: keskin kenarlı düz güneş ya da ay.

## Kiklop ilkelleri (`lib/kiklop.js`, K0 ilk tur, 14 Aralık)
Sınama sayfası `deneme/kiklop.html?t=1.3`, kare `deneme/kareler/kiklop_ilk.jpg`.
- `dzMagara(c, t, { agiz, tas, ocak, ates, zemin })`:
  - mağaranın içi kil zemin; koyu zemin siyah figürü yutuyordu;
  - kadraj kenarında koyu kaya kemeri ve ağzı çevreleyen kaya halkası;
  - ağızdan açık kil dışarısı görünür;
  - ağzı kapatan taş (`tas` 0–1);
  - tek zemin çizgisi;
  - halesiz ocak ateşi: tek sıcak ışık, kapak K4 adayı.
- `dzKiklop(c, x, y, s, dir, t, { kor, p, ik })`:
  - siyah figür; dalgalı uzun saç (kıvırcık top değil), uzun sakal;
  - alında tek küçük sıcak göz (`eyeY` -8.3, `sty.eye` #C9703F);
  - `kor` ile göz kapanır;
  - kısa khiton; hipwrap kuşağı kılıç okunuyordu.
- `dzKoc(c, x, y, s, dir, t, { yuru, adam, bas })`:
  - yünlü siyah gövde, kil rengi dalgalı tutamlar (yukarı açık yaylar "gülen yüz" okunuyordu);
  - kıvrık boynuz, küçük sıcak göz;
  - `adam`: karnının altında sırtüstü tutunan adam, yüzü yukarı, elleri yünde.

Bölüm sohbetine kalan açıklar:
- **Kiklop'un boyu:** Odysseus'la yan yana dev okunmalı, bu karede ölçek göstergesi yok.
- **Uzun düz çizgili saç:** Mısır başlığı (nemes) gibi okunabilir; dalga kıvrımı artmalı.
- **Koç altındaki adam:** küçük boyda kızak ya da tahta gibi okunuyor; kol ve baş daha belirgin olmalı.
- Kiklop'un başı mağara kemerinin lento hizasında değil (kemer üstte, baş altında). Sahne kurulurken korunur.

### Kiklop ikinci tur (merkezin kiklop_ilk notları, 14 Aralık; kareler `kiklop_2.jpg`, `koc_yakin.png`)
- **Kiklop:** dağınık dalgalı saç (`lk.dalgaliSac`, motor kopyasında yeni; düz çizgiler firavun ya da nemes okunuyordu). Dev ölçek: s 8,6, kadraj yüksekliğini dolduruyor, baş tavana sığmadığı için eğik. Yanında ölçek için küçük Odysseus (kilitli görünüş, s 2,4).
- **Koç:**
  - Kıvrık boynuz başın dışına taşıyor, içinde kil sarmal kazıma var. Enine çentikler sarmalla birlikte nişangâh okunduğu için çıktı.
  - Bacaklarda bilek kırığı var.
- **Altındaki adam:** açık konturla koçtan ayrılıyor. Baş karnın önünden taşıyor, kollar yukarıda; eller açık kil, yünü kavrıyor. Burun üçgeni kuş gagası okunduğu için çıktı.

## G notları (14 Aralık)
- `dzDalga` (h ≥ 300): her tepenin altında tek büyük sarmal, gövdede akış boyunca aşağı-geri kayan düzensiz boyda üç küçük sarmal (tohumlu). Düzenli iki sıra duvar kâğıdı okunuyordu.
- `dzSimsek`: kırık zikzak gövde, iki ucu üç çatallı, koyu tutamak; hale yok.
- `dzBulutFriz(c, x0, x1, y, h, ph)`: pofuduk bulut yerine gökte koyu sarmal şerit.
- Fırtına zemini düz kil (`deniz.html`), degrade yok. Kare: `deneme/kareler/deniz_g.jpg` (sol fırtına, sağ geçiş dalgası; `deniz.html?gecis=1`).

## Koçun altındaki adam, üçüncü tur (14 Aralık, merkezin notu)
- Kırmızı figür (kil `#C9703F`, mürekkep kontur); siyah koçtan ayrışır. Belinde siyah kısa khiton.
- Sırtüstü: tepe koçun başına, ense yere, yüz yukarı. Saç tepe ve ensede, burun yukarı, sakal çeneden göğse (öne uzanan sakal gaga okunuyordu).
- Gövde koçla paralel ve kısa; eller karnın iki ucundaki sarkan yün tutamlarında (göğüs ve böğür), bacaklar arka bacağa sarılı (koçun bacağı baldırın önünden geçer).
- Kareler: `deneme/kareler/kiklop_3.jpg`, `koc_yakin3.png`.
- Fırtına planında açık disk yok (ay okunuyordu); `dzDisk` yalnız bilerek ay ya da güneş gereken sakin planda. Merkez deniz_g'yi onayladı (14 Aralık).

## Koçun altındaki adam, dördüncü tur (14 Aralık, merkezin notu)
- Baş da kırmızı figür: kil profil, yukarı kalkık burun, dudak, kulak; göz kazıma çizgisi. Siyah olan yalnız kısa saç (tepe, ense), sakal (çeneden göğse) ve khiton. Koyu yuvarlak baş + açık nokta göz birleşimi yok (top ya da kukla başı okunuyordu).
- Gövde eklemli: göğüs kabarık, omuz kıvrımı, kalça çıkıntısı; khitonda gövde boyunca iki kıvrım. Dizler bükülü, baldırlar arka bacağın ardından dolanır (koçun bacağı yeniden çizilir), ayak önde.
- Adam karnın ~5 birim altında ve öne kaydırılmış: baş ön bacakların önünde (burun siyah bacağa karışıyordu).
- Yakın plan sınaması: `kiklop.html?yakin=1` (tek koç, s 11). Kareler: `koc_yakin4.jpg`, `kiklop_4.jpg`.
- **Beşinci tur (merkez, hassasiyet):** adam yerden yüksekte, karnına yapışık (sırtla zemin arasında gövde kalınlığından fazla boşluk; yerde düz yatan beden ceset okunur). Göz açık, yukarı bakar (badem + üst kenarda bebek). Adımla koçla birlikte salınır (`yuru` fazının iki katı). Merkez bu turla Kiklop K0'ı kapattı. Kare: `koc_yakin5.jpg`.

## Sirenler ilkelleri ve iki katlı panel (14 Aralık; `lib/sirenler.js`, `deneme/sirenler.html`)
- `dzGemiDirek(c, x, y, s, t, {direkH})`: yelkensiz gemi, direk çerçevenin üstünden taşar. **Seren yok** (direk + seren + bağlı adam küçük boyda çarmıh okunur); kaynakla uyumlu: rüzgâr kesildi, yelken indirildi (12.168–171).
- Direğe bağlı Odysseus: kilitli görünüş; kollar arkada (`p.shN .25, elN -1.2, shF .2, elF -1.2`), iki yana açık kol yok. `dzIpler(c, x, ayakY, boy, t)`: göğüste çapraz X, bel ve dizde gövde genişliğinde aşağı kavisli bantlar; burgu çentikleri ip boyunca eğik.
- `dzSiren(c, x, y, s, dir, t, {sar, kanat, faz})`: Siren Vazosu'ndaki gibi kadın başlı kuş. Siyah kuş gövdesi, eğik tüy kazımaları, kırmızı figür baş, uzun saç ve saç bandı, şarkıda ağız açılır. Kanat yarı açıktan fazla açılmaz (haç okunmasın), hale yok.
- `dzKurekci(c, x, y, s, t, i)`: kırmızı figür, oturur, profil; gözler ileri. Balmumu kulakta, gözden uzak ve koyu topak (açık iri topak monokl okunuyordu).
- Panel: üst şerit 46–520 (bağlı adam duyar, Sirenler kayada), alt şerit 560–1034 (kürekçiler çeker), arada `dzBulutFriz` şeridi. Kareler: `sirenler_1.jpg`, `sirenler_1_336.png`.
- **Hassasiyet adayı (Neon'a sorulacak):** küçük boyda yan yana oturan, öne eğilen beş özdeş figür namaz safı okunabilir. Önlem: kürek sapı ve küpeşte görünür, çekiş fazları kayık; gerekirse sayıyı üçe indirmek ya da kürekleri çaprazlamak.
- **İkinci tur (merkez, 14 Aralık):** alt şerit aynı geminin yakın planı (küpeşte, gövde kenarı, kürekler altından dalgaya); kürekçi üç, evreleri (`faz`), gövde (`egim`) ve baş (`bas`) açıları farklı. Balmumu görüntüde yok (topak kulaklık okunuyordu; anlatım söyler). Siren zarif oranda: küçük yumurta gövde, uzun ince kanat ve kuyruk, 1,6 kat büyük kadın başı, ince uzun boyun (iri gövde hindi ya da tavuk okunuyordu). Şeritleri bağlayan dikey çubuk çıktı (darağacı direği okunuyordu). Gemi büyüdü (s 2,25), güvertede üç tayfa: tek başına kazığa bağlı adam okunmasın. Kareler: `sirenler_2.jpg`, `sirenler_2_168.png`.
- **Üçüncü tur (tek teknik, esnemez):** kürekçiler, Siren başları ve koçun altındaki adam siyah figür + kil kazıma (bkz. `USLUP.md` "Tek teknik kuralı"). Kürekçinin uzuvları ve gövdesi kil ayırıcı konturlu, göz kazıma badem. Koçun altındaki adam açık kil rezerve kenarla (`#D99A68`) koçtan ayrılır; göz kazıma badem + halka. Bağlı Odysseus tayfaya yakın ölçekte (fs 2,3), güvertedeki tayfa büyüdü. Kareler: `sirenler_3.jpg`, `koc_yakin6.jpg`.
- **Dördüncü tur (merkez, Neon + Carbon sonrası; Sirenler K0 kapanışı):** Odysseus'un tuniği siyah, kazımalı bordürlü (kiremit tunik zeminde siliniyordu); kollar hiç görünmez (`figure` için yeni `noNearArm`, mevcut `noFarArm`): taşan el kılıç kabzası okunuyordu. Direğe ön ve arka istinga (`dzGemiDirek`): donanımsız direk kazık okunuyordu, seren yine yok. Siren saçı: tepede yuvarlak kütle, enseden omza üç ayrı dalgalı bukle, ince diadem; uçta top yok (yılan başı okunmasın). Alt şerit bordası kavisli, iki kuşak kazıması, kürek delikleri sırası. Koçun altındaki adam: kollar yukarı ve iki yana, eller göğüs ve böğür tutamlarında (göğüste yumruk mumya okunuyordu). Kareler: `sirenler_4.jpg`, `koc_yakin7.jpg`.

## Lib eklentileri: toplu döküm (K0 kapanışı, 14 Aralık)
Bölüm sohbetleri motoru buradan kopyalar; ortak dosyalara (`filozoflar/.../lib`) dokunulmadı.

**`lib/figure.js` (Aristoteles vazo motorundan kopya, üstüne):**
- `lk.sadeSakal`: yanak çizgisi yok, sakal ile boyun arasında tek ayırıcı kazıma (kask, balaklava okunuyordu).
- `lk.pilosYuvarlak`: yumurta biçimli pilos ve kırmızı bant (Odysseus'un kilitli görünüşü).
- `lk.dalgaliSac`: uzun saçta düz çizgiler yerine dalgalı zikzak kazıma (Kiklop; düz çizgi nemes ya da firavun okunuyordu).
- `f.noNearArm`: yakın kol çizilmez (`f.noFarArm` zaten vardı). Direğe bağlı Odysseus'ta iki kol da kapalı.

**Yeni dosyalar:**
- `lib/deniz.js`: `DZ` renkleri; `dzKontur`, `dzDalga` (büyük boyda düzensiz sarmal), `dzDeniz`, `dzGemi` (profil kürekçiler), `dzSimsek` (çatallı zikzak), `dzBulutFriz`, `dzDisk`.
- `lib/kiklop.js`: `dzMagara`, `dzKiklop`, `dzKoc` (`adam`: altında tutunan siyah figür, rezerve kenarlı).
- `lib/sirenler.js`: `dzGemiDirek` (yelkensiz, istingalı, serensiz), `dzIpler`, `dzSiren`, `dzKurekci` (siyah figür; `faz`, `egim`, `bas`, `kurek`).

**Sınama sayfaları:** `deneme/deniz.html` (`?gecis=1`), `deneme/kiklop.html` (`?yakin=1`), `deneme/sirenler.html` (`?kol=[...]`); kareler `deneme/kareler/`.

**Bağlayıcı kurallar** (USLUP.md): tek teknik (bütün insanlar siyah figür + kazıma, esnemez); seren yok; kollar iki yana açık değil; içi dolu açık nokta göz yok; hale yok; yerde düz yatan beden yok.

**Durum:** merkez K0'ı kapattı (14 Aralık): üslup, deniz, Kiklop, Sirenler onaylı. Ölüler ülkesi, Helios ve İthaka ilkelleri bölüm sohbetlerinde, bu motorun üstüne yazılır.
- `dzSarki(c, a, b, t, kv, {n, r})`: şarkının görünür akışı; Siren ağzından bağlı adamın kulağına kavisli sarmal zinciri, zamanla ilerler (kullanıcının referansı). Sınama: `sirenler.html` (`?sarki=0` kapatır). Kare: `sirenler_5.jpg`.
- `dzSarki` ikinci tur (merkez, hassasiyet): ayrık küçük sarmallar sırası el yazısı satırı okunuyordu (dua ya da büyü metni çağrışımı). Şimdi sürekli kurdele: karşıt evrede örülen iki ince dalgalı çizgi, üstünde 5 büyük sarmal; Odysseus'a yaklaştıkça büyür, en büyüğü yüzün önünde kalır. Tek tek harfe benzer kıvrım yok. Kare: `sirenler_6.jpg`.

## Banana levhaları (15 Aralık; `kanal/BANANA.md`, `seri-2/KIKLOP_LEVHALAR.md`)
- `levha/L4.jpg`: mağara içi, Banana L4_v2 (merkez üretti, abonelik, 15 Aralık; kaynak `analiz/2026-12-15-banana-kiklop/`). K0 geçti. `kiklop.html`'nin varsayılan levhası; `?levha=0` yalnız motor, `?levha=<yol>` başka levha, `?tas=0..1` taş.
- `dzLevha(c, img, t, {kirp, x0, x1, z0, z1, T})`: kadrajı örten yavaş kaydırma; `kirp` görüntünün kullanılan kısmı (L4'te levhanın kendi üst bandı kırpılır). Görüntü koordinatını ekrana çeviren fonksiyon döndürür.
- `DZ_L4 = {yol, kirp, agiz}`: levhaya bağlı motor öğeleri için. `dzMagara({levha, levhaBilgi})` taşı levhanın ağzına hizalar (ağızdan %12–15 geniş), kaydırmayı izler. Taşın ardında açık şerit kalmaz (merkezin notu).
- Levhalı karede friz kendi koyu zeminiyle (`friezeFrame({bandBg})`). Kare: `deneme/kareler/k0_L4v2.jpg`.
- `levha/L1.jpg` kıyı ve `levha/L5.jpg` mağara ağzı dıştan (Banana, merkez, 15 Aralık). Bağlantı noktaları `DZ_L1` (ufuk y 378, kıyı y 525; kırpma yok) ve `DZ_L5` (üst bant kırpılır, alt bant zemin şeridi; ağız 964, 452, ±160 × ±205). Sınama sayfası `deneme/levha.html?l=L1|L5` (`&tas=0..1`). L1'de `dzDeniz` yalnız levhanın deniz bandına kırpılır, kumu örtmez. Kareler: `k0_L1.jpg`, `k0_L5.jpg`, `k0_L1_L5_246.png`.
- **Pencere 4 levhaları (merkez, 15 Aralık):** `levha/L5b.jpg` (ağız v2, dev boyunda), `L6.jpg` (kaçış kıyısı), `L2.jpg` (sisli gece), `L7.jpg` (okuyucu odası); L3 reddedildi, mağara önü motorda kalır. Bağlantılar `DZ_L5b`, `DZ_L6` (`serbestX`: gemi ve figür siyah kıyı kayalarına girmez), `DZ_L2` (gemi sisin açık şeritlerinde; koyu deniz bandında siyah gemi kayboluyor), `DZ_L7` (pencere motorda örtülür ve `dzPencere` ile tek bölmeli çizilir: artı kayıt haç okunuyordu). Koyu ağız ya da kaya önünde siyah figür `dzKontur(..., '#D99A68')` rezerve kenarla (dev ve koçlar). Sınama `levha.html?l=L5b|L6|L2|L7`; kareler `k0_L5b.jpg`, `k0_L6.jpg`, `k0_L2.jpg`, `k0_L7.jpg`, `k0_p4_246.png`.
- `levha/L3.jpg` mağara önü (kullanıcının beğenisiyle geri alındı): `DZ_L3`, kuruluş planı; sınama `levha.html?l=L3` (`&kontur=0` karşılaştırma). Kalabalık düzensiz iki küme, kollar yanda. Kareler `k0_L3.jpg`, `k0_L3_246.png`, `k0_L2_L3_L4.jpg`.
- **L8 ve L9 (merkez, 16 Aralık):** `levha/L8.jpg` Laistrygon limanı (`DZ_L8`: liman içi ve ağız koordinatları), `levha/L9.jpg` Skylla–Kharybdis (`DZ_L9`: `ac` tonu, oyuk ve girdap yeri). `dzLevha({ac})`: koyu levhayı bir ton açar (lighten bileşimi); siyah yar ve deniz orta koyu kile çekilir, kazıma çizgileri kalır. `dzSayac(c, x, y, w, kalan, t)` (`lib/deniz.js`): 12 gemilik sayaç frizi, kesirli `kalan` ile sönme. Sınama `levha.html?l=L8` (`&kalan=1.4`), `?l=L9` (`&ac=0` karşılaştırma). Kareler `k0_L8.jpg`, `k0_L8b.jpg`, `k0_L9.jpg`, `k0_L8_L9_168.png`.

## Haykırış yakın planı (17 Aralık)
- `lib/haykir.js`: `dzHaykir(c, x, y, s, t, {a, cek, tayfa})`: elle çizilmiş büyük üst gövde; `a` bağırma (ağız, baş geriye), `cek` tayfanın çekişi, `tayfa` 0–2. `hyBas(c, {agiz, pilos, sakal, kas})` profil baş; `hyEl`, `hyAcikEl`.
- Deneme: `deneme/haykir.html?t=&a=&cek=&tayfa=`; kareler `deneme/kareler/haykir_v1.jpg`.
- Neden ayrı: `figure()` iskeleti s > 10'da kol ve el ayrıntısı vermiyor (kavrayan kol sopa okundu).
- Kanca animatiği: `deneme/kanca.html?v=F|B|G`; `render.js` artık `SAYFA=` ve `SURE=` alıyor.

## Kör dev ve kaya (17 Aralık)
- `lib/kordev.js`: `dzKorDev(c, x, y, s, t, {kal, at, son, agiz})`: elle çizilmiş dev (sola bakar); alnında kör tek göz (kapalı badem, verev kırmızı yarık, iki iz); kaya `kal` ile göğüsten başın üstüne iki elde kalkar, `at` ile elden çıkar, `son` ile kollar iner. `kdBas`, `kdKaya`.
- Deneme: `deneme/kordev.html?t=` (tek geçiş 6,8 sn, döngü yok: Neon 1 kare/sn). Kaya elden çıkınca uçuşu sahne çizer; geminin önüne düşer, dalga gemiyi geri iter (9.481–486). Kareler `deneme/kareler/kordev_v1.jpg`.
- Bilinen: sakal kısa okunuyor (ön kol örtüyor); atış sonrası dirsek açısı sert; gemi dalgada denizden kopuk yükseliyor.

## Skylla ve girdap (17 Aralık)
- `lib/skylla.js`: `dzSkylla(c, kok, hedefler, t, {uz, kap, cek, kil})`: oyuktan altı boyun (düzensiz kavis ve gecikme), uçta çeneli baş (göz kısık kazıma, nokta yok); `uz` iniş, `kap` kapma, `cek` yukarı çekme; kapılan adamlar çırpınan küçük siluet. `skBoyun` tek boyun. `dzGirdap(c, x, y, rx, ry, t)`: Kharybdis, figür değil su: dönen halkalar, dipte kara boğaz.
- Deneme: `deneme/skylla.html?t=` (tek geçiş 7,3 sn, L9): gemi boğaza girer, girdap sağda, boyunlar soldan-yukarıdan iner, altı adamı kapıp çeker. Kareler `deneme/kareler/skylla_v1.jpg`.
- Bilinen: boyunlar kökte ve çekişte düğüm gibi (tek kütle okunabilir); başlar küçük; "herkes girdaba bakıyordu" (12.244) davranışı yok; pruvada zırhlı kaptan yok; L9'un oyuğu Skylla inmeden önce 1 sn boş görünüyor (kural: boş gösterilmez).

## Laistrygon limanı (17 Aralık)
- `lib/liman.js`: `dzLaiDev(c, x, y, s, dir, t, {kal, at, son})`: kör dev çiziminden türetilir (`kdBas` `goz: false` ile sıradan göz); `laiKaya`. `figure()` iskeletiyle ilk deneme bırakıldı: kollar kayasız kalkıyordu, kaya elden kopuktu.
- Deneme: `deneme/liman.html?t=` (tek geçiş 8,6 sn, L8): on bir gemi içeride, biri dışarıda halatla bağlı → altı dev kayalıkların ardından yükselir, her biri kendi evresinde kaya kaldırıp atar → gemiler karışık sırayla yan yatıp batar, gökteki sayaç onlarla söner → halat kesilir, tek gemi sola çıkar. Kareler `deneme/kareler/liman_v1.jpg`.
- Bilinen: devler küçük ekranda üst kenara yakın ve sayaçla aynı bantta; batan gemilerde adam yok ("balık gibi zıpkınladılar" 10.124 gösterilmiyor: bilerek, üslup); son karede dışarıdaki gemi kadrajdan çıkmış; karaya yollanan üç adam ve kral yok (senaryoda da tek cümle).

## Kirke üslup karesi (17 Aralık)
- `lib/kirke.js`: `dzKirke(c, x, y, s, t, {isaret})`, `krBas`: ilk kadın figürü, elle çizim; sola bakar. Baş açık, saç örgülü ve bantlı, ensede topuz; uzun peplos, omuz iğneleri, kuşak; arka elde düz değnek (ucu yerde); ön kol dirsekten bükük, işaret parmağıyla ufku gösterir.
- Deneme: `deneme/kirke.html`; kare `deneme/kareler/kirke_uslup.jpg`.
- Kendi taramam: başörtüsü okuması yok (saç ve topuz görünür); değnek tek düz çizgi (haç, hilal yok); kol omuz hizasının altında ve bükük (selam yok); ten rengi farkı yok (tek teknik). Açık soru: Kirke kaynakta tanrıçadır (10.136 "δεινὴ θεός"); senaryo "büyücü" der. Kanalın kuralı tanrıyı ışıkla gösterir (Poseidon, Zeus, Helios burada öyle); Sirenler figürle çizildi. Kirke'nin figürle çizilmesi merkezin kararı.
- **v2 (merkezin taraması):** Kirke figürle kalır (karar merkezde: mitolojik kişi; ışık, hale, parıltı yok; senaryo "büyücü" der). Değnek çıkarıldı; işaret parmağı kısaldı (uzun koyu parmak bıçak doğrultma okunuyordu); Kirke denize dönük ve önü boş, kaptan arkasında, onun gösterdiği yere bakar, bir kolu önde bükük (esas duruş değil). Kural: güneş diski hiçbir karede Kirke'nin başının arkasına gelmez. Not: `figure()`'da `dir: -1` iken `shN` işareti ters çalışıyor (öne kol için pozitif `shN` ve pozitif `elN`).
