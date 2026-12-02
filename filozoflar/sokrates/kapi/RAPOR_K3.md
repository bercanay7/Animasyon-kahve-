# Sokrates: üslup kapısı K3 (vazo: kırmızı figür → beyaz zeminli lekythos)

Set sahibinin raporu, 2 Aralık 2026. Yönetmen doğrular; bulgular iddiadır.

## Kurulan düzen
- Kod: `filozoflar/sokrates/kapi/vazo/`. Temel `narkissos/kapi/vazo` (motor `lib/` kopyası; kaynağı `prometheus/lib` ← `sisifos/lib`).
- Zaman: `zaman.js` gerçek `../../timeline.js`'i okur (`window.CUES`, `window.WORDS`). Her olay `S()` / `Se()` / `Wd(id, kelime, n, son)` çapasına bağlı, sabit saniye yok. B05 çıkarıldıktan sonra yeniden üretilen zaman çizelgesiyle çalıştı (E13 artık 7:40,9; F02 9:42,2).
- Plan aralıkları (`ZAMAN.planlar`, çakışmaz):

| Plan | Ölçek | Aralık (çapa) | Kelimeye bağlı eylem |
|---|---|---|---|
| E | ayrıntı → orta | 0 → A03 − 0,25 | ilk kare kâse ve uzanan el; 'anlatan'da kamera kayar, 'yatağın'da ayak ucundaki yaşlı adama varır, 'ucunda'da küçük kırmızı ok kendini çizer |
| B | orta | D09 − 0,9 → D10 | Sokrates uyur (yavaş nefes, kapalı göz); 'oturup'ta Kriton tabureye oturur (ayaklar yerde sabit), şafak penceresi yavaşça açılır, kandil kıpırdar |
| A | geniş | E13 − 0,6 → E14 | 'batmak'tan sonra güneş tepelerin arkasına iner; 'Hapishanenin'de kapıda ışık, 'girdi'de kapanır; kamera yavaş yaklaşır |
| C | yakın | E18 − 0,7 → E19 | görevlinin kolu kâseyi getirir; 'kâseyi'de el kucaktan kalkar, 'aldı'da sapı kavrar, görevlinin kolu çekilir; el bir daha kıpırdamaz; 'dik dik'te baş hafif kalkar, kaş iner, göz açılır. Kâse dudağa gitmez (E19 planın dışında) |
| D | orta → ayrıntı | Se(F01) − 3,5 → S(F03) | Platon yazar; 'yazar'da kalem kalkar, 'mahkemede'de hokkaya uzanır, 'Üçüncüsü'nde yeni satıra iner; ΠΛΑΤΩΝ ikinci 'Platon'la biter, ΔΕ ΟΙΜΑΙ ΗΣΘΕΝΕΙ 'sanırım'ın sonuna kadar; **'hastaydı'da plan içinde beyaz zemine geçiş**; sonra kalem hokkaya döner, satır açıkta kalır |

- Kapak A: `kapak.js` (1920×1080 çizilir, 1280×720'ye küçültülür).

## Dosyalar
- Kareler (1920×1080 PNG, mb=4): `filozoflar/sokrates/kapi/kareler/`
  - A: `A1_genis`, `A2_batmak`, `A3_girdi`
  - B: `B1_orta`, `B2_oturup`, `B3_bekledi`
  - C: `C1_yakin`, `C1b_uzanir`, `C2_aldi`, `C3_dikdik`
  - D: `D1_yazar`, `D2_hokka`, `D3_platon`, `D4_hastaydi` (geçişin ortası), `D5_beyaz`
  - E: `E1_ilkkare`, `E2_kayma`, `E3_ok`
  - Kapak: `kapak_A_yazili.png` / `kapak_A_yazisiz.png` (1920), `*_1280.jpg` (104 KB), `*_168.png`
  - Klasör 60 MB (PNG). Commit'e girecekse JPG'ye çevrilmesi önerilir.
- D klibi (15,0 sn, 1920×1080, 30 fps, H.264 CRF 18, BT.709 etiketli, AAC 192k, ses dili `tur`, yeni `vo/vo.wav`'ın aynı aralığı, 0,25/0,3 sn yumuşatma):
  `/tmp/claude-0/-home-user-Animasyon-kahve-/160559e0-f5d0-5ab7-a004-6be73aa43e8e/scratchpad/sokrates_kapi_D.mp4` (8,2 MB; aralık 9:37,8–9:52,8; 'hastaydı' 9:50,8, 'sanırım'ın sonundan 1,15 sn sonra biter).
- Görsel: `vazo/gorsel/david1787_met31.45.jpg` (Met `DP-13139-001.jpg`, 2400 px'e küçültüldü; kamu malı, Met 31.45). `lisans-kontrol` ve `araclar/ASSETS.md` kaydı yazma iznim dışında; **yönetmenin işi**.

## Komutlar
```
cd filozoflar/sokrates/kapi/vazo
node kare.js <klasör> C_aldi="Wd('E18','aldı.')+0.1|4" kapak=kapak:yazili    # ad=ifade[|mb]; ifade sayfada değerlendirilir
WORKERS=3 MB=4 node /home/user/Animasyon-kahve-/filozoflar/sokrates/kapi/vazo/render.js <çıktı.mp4>   # D klibi, sesli
ARALIK=470-475 node .../render.js <çıktı.mp4>                                 # başka aralık
```
Yerel http sunucusunun kökü `filozoflar/sokrates` (timeline ve gorsel için; file:// kullanılmaz).

## Ölçümler
- Kare başına çizim (sayfa içi, mb=4): A 0,06–0,07 sn; B 0,16–0,22; C 0,11–0,16; D 0,09–0,11 (geçiş karesi 0,47; beyaz zemin 0,22–0,26); E 0,05–0,06. PNG kodlamasıyla birlikte kare başına toplam 0,16–0,69 sn. Hedef ≤ 1,2 sn: **tutuyor**.
- D klibi render'ı: 450 kare, 3 işçi, 42 sn toplam, **0,28 sn/kare/işçi** (MB=4).
- D sesi: ortalama −26,4 dB, tepe −7,1 dB (ham seslendirme, miks değil).
- Kapak (yazısız ölçüm): en parlak %0,5'lik pikseller x 1023–1445, y 584–752, yani **kâsede** (tek odak). Ortalama parlaklık 21 (rakip akışın ortalaması 31'di: koyu). Rozet bölgesi (x 1440–1875, y 829–1035) ortalama 11,6, en çok 24,6: düz koyu. Bebas 300 px: büyük harf yüksekliği ≈ 210 px = karenin %19,4'ü (≥ %18). "KAÇMADI." kâsenin rengi `#F2A453`.

## Üslup kararı için gözlemler
- **Kırmızı figür + soğuk zemin + tek sıcak kâse** tutuyor: C ve kapakta kâse açık ara en parlak ve tek doygun nesne. Bunun için figürler C'de ve kapakta soğuk gölgeyle kısıldı (kil %55–60 parlaklıkta). Kırmızı figürün "açık figür, koyu zemin" hâli korunuyor ama C'de figür kâseden sönük.
- **Beyaz zemin geçişi:** iki levha saydamlıkla karışmıyor. Eşikli maske kalem ucundan dışa doğru açılıyor; maske yatay olarak gerilmiş gürültüyle "sır kazınıyor" gibi şeritler hâlinde ilerliyor (0,8 sn, kenar 1 px yumuşak). Kalem 'hastaydı'yı yazarken zemin yazının çevresinden değişiyor: "yazı yalnız Platon'un elinden çıkar" kuralı görüntüyle birleşiyor.
- **Beyaz zemin figür dili:** ten zeminin kremi, çizgi sepya, saç/sakal koyu sulandırılmış sır, khiton soluk mavi-gri, himation soluk kırmızı (lekythos boyaları). Okunuyor.
- **Yazı:** yalnız D'de, Platon'un rulosunda: *Phaidon* 59b'nin özgün Yunancası, büyük harf, bitişik (scriptio continua), 12 harflik dar sütun. Satırlar: odadakilerin listesi ("…ΚΑΙ ΑΝΤΙΣΘΕΝΗΣ ΗΝ ΔΕ ΚΑΙ ΚΤΗΣΙΠΠΟΣ Ο ΠΑΙΑΝΙΕΥΣ ΚΑΙ ΜΕΝΕΞΕΝΟΣ ΚΑΙ ΑΛΛΟΙ ΤΙΝΕΣ ΤΩΝ ΕΠΙΧΩΡΙΩΝ"), sonra yeni satırda "ΠΛΑΤΩΝ ΔΕ ΟΙΜΑΙ ΗΣΘΕΝΕΙ". Sokrates'in planlarında (A, B, C) yazı yok. Yazı y < 880.

## Simge taraması (her kare tam boyda; yakalanan ve düzeltilenler)
| Bulgu | Nerede | Düzeltme |
|---|---|---|
| Uyuyan Sokrates'in başı yataktan aşağı sarkıyor, ters (ölü / düşmüş) | B, ilk deneme | Boyun ve baş açısı ters işaretliydi; baş yastıkta, yüz yukarı |
| Yatan figürün kolu dik kalkık, açık el (el sallama / selam) | B, iki deneme | Kol gövde boyunca, avuç uylukta |
| Gövde yatağın içine gömülü, bacaklar havada (kıvrık "ceset") | B | Leğen yükseltildi; tek diz hafif kalkık, öteki düz |
| Bilekte kırmızı bant (khiton etek bordürü) yatan figürde **pranga / ayak zinciri** okunuyor | B, C, D | `lk.noHemBand` (motor kopyası); zincir hiç çizilmedi |
| Oturan figürde kalça ve uyluk çıplak okunuyor (khiton oturuşta uyluğu örtmüyor) | B Kriton, D Platon | Kucağa sarılı himation (`lapDrape`, `f.extra`) |
| Kırmızı figürde giysi tenle aynı kil: bacaklar çizgili çıplak bacak gibi | B, D | Khiton koyu seyreltik sır `#A85A33` |
| Görevlinin eli ilk denemede kahverengi çubuk: **bıçak** okunuyor | C | Motor profilleriyle tek kol (`loneArm`): koyu kol yeni, kil ön kol, açık avuç kâsenin ayağının altında |
| Görevlinin bütün figürü sağda: iki sakallı adam burun buruna, kâse arada (**symposion / kadeh tokuşturma**) | C | Görevlinin omzu kadraj dışında; yalnız kolu görünür |
| Sokrates'in boştaki eli öne uzanmış **yumruk** (siyasi selam / yumruk) | C başı | El başta kucakta ve açık; yalnız sapı kavrarken yumruk |
| Güneş: tepelerin üstünde tam, düz turuncu daire (bayrak / hedef çağrışımı) | A | Daha küçük, sönük ve yarı tepenin arkasında; halka ve ışın yok |
| Beyaz zemin Platon'un göğsünde ve bileğinde kırmızı leke (**kan**) | D beyaz | Beyaz zemin `red` kahverengi `#8E6A4E`; bilek bandı kaldırıldı |
| Geçişte kırmızı figürün sıvanmış turuncu izi (geçiş karesi) | D4 | Kabul: 0,8 sn'lik geçiş; kan kırmızısı değil, kil turuncusu |

Taranıp temiz bulunanlar: hale (başların arkasında ışık ya da halka yok; Platon'un ve Kriton'un saç bandı başın içinde), haç (pencere demiri üç dikey çubuk, yatay çubuk yok), secde ve diz çökme yok, selam yok (son hâlde), darağacı yok (masa ayakları, tabure düz), mezar taşı dizisi yok (A'daki kent damları düz dikdörtgen, yuvarlak tepe yok), namaz safı yok, Meryem ikonası yok, ölüm meleği yok, çıplaklık yok (çizimlerde).

**David tablosu (E):** tabloda Sokrates'in çıplak gövdesi, solda duvara kalkık iki el (yas jesti; selam okunabilir mi?), yatakta ve yerde zincir, ağlayan genç var. Kamu malı ünlü eser, ama E1 karesinde bunların hepsi görünüyor. DOGRULAMA §3'ün listesiyle aynı: **yönetmenin kararı**.

## Açık kalan sorunlar
1. **¾ yüz yok.** Motor yalnız profil çiziyor. Kapak ve C'de Sokrates profilden. 168 px'te kel baş, sakal ve kâse okunuyor, yüz ifadesi okunmuyor (kapak kuralı: "küçük boyda profil okunmaz, ¾ kullanılır"). Kapakta ¾ baş için motor işi gerekiyor (aşağıda).
2. **Uyku ile ölüm, durağan karede ayrışmıyor.** B'de yatan figür + başında oturan yaşlı adam, *prothesis* (ölünün başında yas) ikonografisine yakın. Uyku jestleri (kapalı göz, kalkık diz, yastık, avuç uylukta) var. Ayrıştıran asıl şey nefes hareketi; tek karede belirsiz. Kör okuma önerilir. Seçenek: Kriton'un elinde kandil, ya da Sokrates'in yan yatması (motor işi).
3. **Kâse ve symposion.** Elde düz tutulan kylix, vazo dilinde yine şölen kabıdır. Kapakta "KAÇMADI." ve karanlık, C'de anlatım ("zehir") bu okumayı kesiyor; tek başına bakan biri için risk sürüyor. Kâse ayrıntısız; içi koyu, sıvı görünmüyor.
4. **Kırmızı figür sakal/saç kırçıl (`hairCol` koyu gri)**, ak değil. Gerçek vazolarda yaşlılar için eklenmiş beyaz var, ama beyaz sakal C'de ve kapakta kâseyle parlaklık yarışına girer. Bilinçli tercih.
5. **Kapak karanlık** (ortalama 21). Rakip akış testinde akışta kaybolabilir. Kâse tek odak; zemin biraz açılabilir.
6. **D'de yakın kol yazıyı yer yer örtüyor.** Satır yazılırken el satırın üstünde (doğal), yazı bitince el hokkaya dönüyor ve satır açılıyor. Son durumda el çeneye yakın duruyor; alna gitmiyor ama kör okumada bakılmalı.
7. **Kriton'un oturuşu** tek 0,85 sn'lik geçiş. Ayak kaymıyor (IK ile yerde sabit), ama ara pozda leğen havada asılı gibi duruyor. `araclar/hareket/` kullanılmadı (yürüme yok).
8. **Gerçek görsel (E) künyesi** ekranda yok. Kapı karesi olduğu için konmadı; filmde künye alt bandın üstünde olmalı.
9. **Lisans kaydı** (`lisans-kontrol`, `araclar/ASSETS.md`) yazma alanım dışında; yapılmadı.

## Motordan istekler
1. **¾ baş** (kırmızı figür): kapak ve yakın planlar için; kel, basık burun, kıvırcık sakal; iki göz (yakın göz büyük).
2. **Yan yatan figür** (izleyiciye dönük ya da yüzü yana düşmüş): uyku okunsun, ölü okunmasın.
3. **Oturan figür giysisi:** `robe` oturuşta uyluğu örtmüyor. `lapDrape` bu kapıda `f.extra` ile yapıldı; motora `garment: 'seated'` olarak alınabilir.
4. **`noHemBand` ve `hairCol`** motor kopyasına eklendi; ayrıca `HAIR_BALD`, `lk.bald` (bantsız kel alın, iki alın çizgisi) ve `lk.snub` (basık, kalkık burun). Motor sürümü `filozoflar/sokrates/kapi/vazo/lib/figure.js`; asıl motora taşıma kararı yönetmenin.
5. **Tek kol (`loneArm`):** kadraj dışından giren kol için motor profilleriyle çizim. Ortak ilkel olabilir.
6. **Geçiş maskesi** (`sceneD`: yatay gerilmiş gürültü + uzaklık eşiği, çeyrek çözünürlük): filmin ortak `film.js` geçişlerine "kazıma" türü olarak alınabilir. Maliyeti geçiş karesinde iki sahne + 0,1 sn.
