# Epiktetos: üslup kapısı K3 (vazo kırmızı figür + Roma sarayı için Seneca freski)

Set sahibinin raporu, 2 Aralık 2026. Yönetmen doğrular; bulgular iddiadır. Commit yok; yalnız `filozoflar/epiktetos/kapi/` altına yazıldı.

## Kurulan düzen
- Kod: `filozoflar/epiktetos/kapi/vazo/`. Temel Sokrates K3 düzeneği (`kare.js`, `render.js`, `main.js`, `lib/`, fontlar). Sokrates sahneleri (`sok.js`) silindi; yerine `epk.js` (sahneler A–D ve yardımcılar), `kapak.js` (iki kapak), `zaman.js` (Epiktetos planları).
- **Merkez kararı (kapı sırasında geldi):** Nero'nun sarayı için mor-siyah zemin denemesi **bırakıldı**. Saray, Seneca K3'ün Pompei freskiyle çiziliyor. `origin/filozof-seneca`'dan `git show` ile kopyalananlar (dal checkout edilmedi):
  - `vazo/fresk.js`: `seneca/kapi/fresk/sen.js` satır 21–170 (palet `FR`, `STY_FR`, `buildPlaster`, `brushRect`, `brushLine`, `frameLines`, `vista`, `vineFrieze`, `frescoWall`, `mosaicFloor`), 238–270 (`maskNoise`, `plasterWipe`, `lampStand`). Değiştirilmedi.
  - `vazo/lib/figure.js`: Seneca kapısının figür motoru (Sokrates kopyasının üst kümesi: `bfHair`, `noBand`, küçük sıcak göz bebeği `sty.eye`). Üstüne iki Epiktetos eki (aşağıda).
  - `frColumn` (`epk.js`): Seneca `lib/sahne/s1/saray.js`'teki krem yivli sütunun aynısı.
- Zaman: `zaman.js` gerçek `../../timeline.js`'i okur. Her olay `S()` / `Se()` / `Wd()` çapasına bağlı, sabit saniye yok. Yerel http sunucusunun kökü `filozoflar/epiktetos` (file:// yok).

| Plan | Ölçek | Aralık (çapa) | Kelimeye bağlı eylem |
|---|---|---|---|
| D kanca (Kelsos) | orta → ayrıntı (gölge) → yakın | 0 → Se(A03) + 0,6 | Köle tabureye oturmuş, sola bakar; efendinin iki kolu soldaki karanlıktan girer (gövde ve yüz kadrajda yok), biri bileği, biri inciği kavrar. 'yavaş'tan 'kırılıyor'a dek diz yavaşça geriye zorlanır (kırık yok). 'gülümsüyor'da kapalı ağızlı sakin gülümseme belirir (0,6). 'Kıracaksın'da dudak hafif aralanır. **'kırılıyor'da kesme:** duvardaki gölge plakası, dizin gölgesi 0,18 sn'de biraz daha geriye gider, kamera sarsılır (`settle`). **'Köle'de kesme:** yüze yakın plan, aynı gülümseme; 'Söylemiştim'de dudak kıpırdar. Kamera her çekimde yavaş yaklaşır, kandil alevi kıpırdar. |
| A Roma, saray | geniş | S(B01) − 0,5 → S(B02) − 0,1 | Açılış vazo dilinde: tepede kemerli iki katlı saray (Palatinus), kent damları, kapıda kandil ışığı; kamera yavaş yaklaşır. **'sarayı'nda sıva maskesi** saray kapısından dışa açılır (0,6 sn, düşük frekanslı tek parça kenar; saydam karışım ve gri ara kare yok) → Pompei freski koridor: kırmızı/okra panolar, vista aralıkları, önde sütun dizisi, kandil ayakları, açık mozaik zemin. 'adam'da Epaphroditos (fresk siyah figür kipi) sağdaki sütunun arkasından çıkar, kolunda dilekçe tomarlarıyla sola yürür (`walkScene`, ayak kaymaz); 'Epaphroditos'ta durur ve başını kaldırır. |
| B Nikopolis ders odası | orta | S(F02) − 0,4 → Se(F04) + 0,4 | Epiktetos solda oturur (sakallı, kır saçlı, sade khiton + himation; bacakları himationla ayak bileğine kadar örtülü, uzak bacak yakın etekin arkasında). Yanında değnek, önünde yerde toprak kandil. 'Gençler'de dördüncü genç sağdan girer (`walkScene`) ve ayakta durur. 'konuşuyor'da Epiktetos'un eli dizden göğüs altına kalkar, ağız konuşma ritminde. 'yazıyor'da Arrianos dizindeki mumlu tablete yazar (satırlar belirir); 'Arrianos'ta başını kaldırır, kamera ona kayar; 'söylediyse'de Epiktetos'un eli yeniden kalkar; 'elimden'–'yazdım'da Arrianos yeniden yazar. |
| C yakın: yüz ve kandil | yakın | S(G12) − 0,5 → Se(G12) + 0,5 | Epiktetos'un yüzü (omzunda himation) ve önünde alçak rafta toprak kandil. Bacak görünmez. 'Bacağım'da alev kıpırdar; **'Köle!'de baş hafif kalkar, kaş iner, alev sıçrar**; 'Epiktetos'ta (cevap) bakış öne; 'kızacaksın'da göz hafif kısılır. Kandil yüzün önünde ve çene hizasının altında (başın arkasında ışık yok). |

- Görüntü kuralı uygulandı: bacak yalnız Kelsos'un anlatısında (D) ve kapaklarda; Epiktetos'un kendi cümlesinde (C, G12) bacak hiç görünmüyor, yalnız yüz ve kandil.

## Dosyalar
- Kareler (1920×1080, JPG kalite 88, mb=4): `filozoflar/epiktetos/kapi/kareler/` (toplam ≈ 2,8 MB)
  - D: `D1_ilkkare`, `D2_bukuyor`, `D3_gulumsuyor`, `D4_kiracaksin`, `D5_kiriliyor_golge`, `D6_soylemistim`
  - A: `A1_roma` (vazo), `A2_sarayi_gecis` (sıva maskesinin ortası), `A3_adam`, `A4_epaphroditos`
  - B: `B1_gencler`, `B2_konusuyor`, `B3_arrianos`, `B4_yazdim`
  - C: `C1_bacagim`, `C2_kole`, `C3_kizacaksin`
  - Kapak: `kapak_A_yazili/yazisiz.jpg`, `kapak_B_yazili/yazisiz.jpg` (1920), `kapak_A_1280.jpg` (58 KB), `kapak_B_1280.jpg` (56 KB), `kapak_A_168.jpg`, `kapak_B_168.jpg`
- D klibi (16,4 sn, 1920×1080, 30 fps, H.264 CRF 18, BT.709 etiketli, AAC 192k, ses dili `tur`, `vo/vo.wav`'ın aynı aralığı, 0,25/0,3 sn yumuşatma): `/tmp/claude-0/-home-user-Animasyon-kahve-/ad71ff4b-0495-52d0-975a-b5eb19af7b27/scratchpad/epiktetos_kapi_D.mp4` (7,5 MB; aralık 0:00–0:16,4, 'kıracaksın'dan 0,6 sn sonra biter). İstenen "≈15 sn" yerine A01'in ilk sözcüğünden A03'ün sonuna kadar 16,4 sn: kanca kesilmesin diye.
- Dışarıdan varlık eklenmedi (fontlar ve kod depodaki kapılardan). `lisans-kontrol` gerekmedi.

## Komutlar
```
cd filozoflar/epiktetos/kapi/vazo
node kare.js <klasör> C2.jpg="Wd('G12','Köle!')+0.25|4" kA.jpg=kapak:A:yazili     # ad=ifade[|mb]; kapak:A|B:yazili|yazisiz
WORKERS=3 MB=4 node /home/user/Animasyon-kahve-/filozoflar/epiktetos/kapi/vazo/render.js <çıktı.mp4>   # D klibi (ZAMAN.klipD), sesli
ARALIK=40.6-49.1 node .../render.js <çıktı.mp4>                                              # başka aralık (ör. A)
ffmpeg -i kapak_A_yazili.jpg -vf scale=1280:720:flags=lanczos -q:v 3 kapak_A_1280.jpg      # küçültmeler (168: scale=168:94)
```

## Ölçümler
- **Kare başına çizim** (sayfa içi, mb=4): D 0,12–0,29 sn; A 0,07–0,26 (sıva geçiş karesi 0,26); B 0,38–0,53 (beş figür + iki yürüyüş/IK; ölçüm D render'ıyla aynı anda alındı); C 0,15–0,18; kapak 0,05–0,07 (mb=1). Hepsi ≤ 1,2 sn.
- **D klibi render'ı:** 493 kare, 3 işçi, MB=4, 53 sn toplam, **0,32 sn/kare/işçi**. ffprobe: h264 1920×1080 30/1, bt709 ×3, aac `tur`, 16,43 sn.
- **D sesi:** ortalama −26,4 dB, tepe −4,4 dB (ham seslendirme).
- **Kapak parlaklığı** (Rec.709 luma, 1920 kare):

| | ort. (yazılı / yazısız) | en parlak %0,5 (yazısız) | rozet bölgesi (x 1440–1875, y 829–1035) |
|---|---|---|---|
| A | 43,3 / 29,3 | %89'u kölenin yüzünde (x 1280–1600, y 120–360); kalan %11 efendinin bileğindeki altın halkada (x 800–1100, y 600–840) | ort. 11,9, en çok 20,9: düz koyu |
| B | 48,5 / 32,3 | yırtığın içi (x 1207–1331, y 531–648) | ort. 11,1, en çok 14,8: düz koyu |

- **Bebas:** 300 px, "ACIYA"nın büyük harf yüksekliği ölçümle **215 px = karenin %19,9'u** (≥ %18). A'da yazı x 82–1087, figürün dizi x ≈ 1180 (≥ 30 px boşluk). B'de "BELKİ HİÇ" x ≈ 90–930.
- Kapak A vurgusu `#E2B04F` (GÜLÜMSEDİ ve halka); B vurgusu `#D2693F` (HİÇ ve yırtıktaki Yunanca satır `#B5532F`, aynı aile).

## Üslup kararı için gözlemler
- **Saray paleti:** mor-siyah + altın sır denemesi merkezin kararıyla yapılmadı. Yerine Seneca freski kuruldu. **Gözlemim: fark çok güçlü okunuyor, karikatür değil.** Vazonun sıcak koyu sırrı ile freskin açık kırmızı/okra duvarı arasındaki geçiş, "Epiktetos'un dünyası ↔ Roma'nın sarayı" ayrımını tek bakışta kuruyor. Figür dili de değişiyor: vazoda kil figür, freskte koyu siluet (Seneca'nınki). Geçiş sözcükte ('sarayı'), plan içinde, sıva maskesiyle oluyor; A2 karesinde maskenin kenarı koyu bulut gibi görünüyor ama 0,6 sn sürüyor.
- **Açık zemin:** vazo sırrı `#231B17` + sıcak ışık lekesi (Sokrates'in `#0B0A0C` + soğuk ışığından açık ve sıcak). Geniş ve orta planlarda gölgeler okunuyor; Sokrates'teki gibi gölge eğrisi gerekmiyor gibi. Rakip akışta ölçülmedi.
- **Seri kimliği:** D, B, C ve kapaklar kırmızı figür. Seneca bölümüyle aynı Roma dili yalnız sarayda.
- **Gülümseme:** sakalsız genç köle (kazıma ağız çizgisi `smile` .6). Tam boyda "sakin, kapalı ağızlı" okunuyor. Yakın planda (D6) köşe yanağa doğru kalkıyor, hafif "bilmiş" okunabilir; kör okumada sorulmalı. 168 px'te gülümseme **okunmuyor** (aşağıda).
- **Efendi:** tam figür denemesinde (tur 1) ya yüzü kadraja giriyordu ya da eller bacağa yetişmiyordu. Son hâlde yalnız iki kol, kökleri soldaki karanlıkta (efendi gölgede); yüz yok, gülümseme yok.

## Simge taraması (her kare tam boyda; yakalanan ve düzeltilenler)
| Bulgu | Nerede | Düzeltme | Düzeltilen kare tam boyda yeniden bakıldı mı |
|---|---|---|---|
| **Altın halka kölenin ayak bileğinin üstüne düşüyordu: pranga / köle halkası** okunuyordu | D1, D2 (bileği kavrayan elin bileğinde) | Halka incikteki elin ön koluna, bileğin bir karış üstüne (`bracelet` u=.62) alındı; kölenin bacağına değmiyor | evet (D1, D3, kapak A) |
| Efendinin tam figürü: başı ve yüzü kadraja giriyor, iki yüz yan yana | D, tur 1 | Efendi kaldırıldı; yalnız karanlıktan giren iki kol | evet |
| Kadrajın altından yükselen iki kol ve büyük açık eller: **yerden çıkan eller / dua eden eller** | kapak A, tur 1 | Kollar soldan, yazının altından, karanlıktan; eller küçük ve bacağı kavrar | evet |
| Kol parçalı (omuz, dirsek yuvarlağı ayrı): **manken kol** | D, kapak A | `grabArm`: omuz-dirsek-bilek tek kontur, kolluk dirseğe kadar | evet |
| Kısa khitonlu oturan kölede kalça arkası **çıplak** okunuyordu | D1, kapak A (tur 1) | `seatPatch`: khiton renginde kalça örtüsü | evet |
| Kucağa himation (lapDrape) eklenince köle **etekli/kadın** okundu | D (tur 2) | Kaldırıldı; yalnız `seatPatch` | evet |
| Kölede ense hizasında açık kil çıkıntı + havada asılı saç çizgileri | D6 yakın | `hairPts: HAIR_MOD`, `hair` anahtarı yok, `lk.noInner` (motor eki) | evet |
| Kırmızı saç bandı (herkeste): kan/yara çizgisi okunabilir, köleye uymaz | D, C, B | `lk.noBand` kırmızı figürde de geçerli (motor eki); köle, efendi, Epiktetos ve iki gençte bant yok | evet |
| Saray (vazo) Yunan tapınağı / Parthenon okunuyordu | A1 | İki katlı kemerli Roma cephesi, düz dam | evet |
| Epaphroditos'un tomarları tabak/krep yığını gibi | A3 | Uzun ince çubuklar, uçta okra elips | evet |
| Kapak B: yıldız biçimli kırık **patlama/konuşma balonu**, sonra düz levha **pankart/kalkan** okundu | kapak B | Çapraz, dişli kenarlı yarık + lifli açık kenar | evet; **hâlâ "etiket / şerit" okunabilir** (açık sorun) |
| B'de sıradaki iki genç aynı yöne öne eğik: **saf** riski | B | İkisi de dik, başlar farklı açıda; biri sakallı; Arrianos tabureyle daha alçak; dördüncü ayakta | evet |
| B'de Epiktetos'un bacak ve incikleri çıplak görünüyordu (kural: bacak ayrıntısı yok) | B2 | `longDrape`: himation dizden ayak bileğine; uzak bacak yakın etekin arkasında | evet |
| C'de yakın planda üst kol dikiş çizgileri (manken) ve uzanan açık avuç (dilenme/dua) | C | El kadraj altına; omza atılı himation (`shoulderCloak`) | evet |

Taranıp temiz bulunanlar:
- **Hale yok:** C'de kandil yüzün önünde ve altında; B'de kandil yerde; D'de kandil sağ alt köşede. Başın arkasında ışık ya da halka yok. Seneca kandil ayaklarında yatay çubuk yok (haç değil).
- **Haç / çarmıh yok:** kölenin kolu gövdeye yakın, tabureye iner; açık kollar yok. Sütunlarda ve pencerede yatay kiriş yok.
- **Secde, diz çökme yok:** efendi görünmüyor; öğrenciler oturuyor ya da ayakta.
- **Selam yok:** kalkık düz kol yok. Epiktetos'un eli göğüs altında.
- **Yumruk yok:** kavrayan eller bacağın üstünde (kavrama). Boşta yumruk yok.
- **Kan yok:** kırılma yalnız gölge plakasında; kırmızı leke yok. Kırık, yara ve kemik yok.
- **Darağacı yok:** değnek tek düz çubuk, tabure ve sıra düz.
- **Zincir / pranga yok:** (halka düzeltmesinden sonra) bileklerde bant yok.
- **Kefen / hasta yatağı yok:** B kapağında hasta yatağı yerine Suda'nın Yunanca satırı seçildi.
- **Namaz safı:** yukarıda; kör okumada sorulmalı.
- **Çıplaklık yok** (düzeltmeden sonra); khiton ve himation örtüyor.
- **Sorgu odası yok:** masa ve tepeden ışık yok.
- **Karikatür taraması (ayrı satır):** kırmızı figürde göz bebeği küçük ve koyu sıcak (`STY_EPK.eye #2A140A`), göz akı bembeyaz değil; saçlar düz (ense saçı / kısa düz saç), sıkı kıvırcık top saç yok; ağız çıkık değil. Fresk figüründe (Epaphroditos) göz küçük ve okra (Seneca motoru). **Karikatür okuması bulunmadı.**

## Açık kalan sorunlar
1. **168 px'te gülümseme okunmuyor.** Kapak A'nın vaadi (gülümseme) küçük boyda görünmüyor: yüz profilde ve küçük. Motor yalnız profil çiziyor (¾ yok). Seçenek: kapakta yüzü büyütmek (köle yakın plan + kadraj altında eller) ya da ¾ baş (motor işi).
2. **Kapak B'nin yırtığı** tam boyda "üstüne yapıştırılmış etiket/şerit" gibi okunabiliyor; "yırtık yüzey" net değil. Üst katmanın kıvrılan kâğıt dudakları ya da gerçek çömlek kırığı (iki parçalı, aralık) denenmeli. 168 px'te Yunanca satır okunmuyor, krem şerit + kırmızı yazı okunuyor.
3. **Efendinin elleri** küçük ve köşeli ("kutu" gibi). Kavrama okunuyor ama parmak yok. El motoru (kavrayan el) istenebilir.
4. **D gölge plakası (D5):** iki figürün koyu siluetleri, bacağın geriye zorlanması gölgede görünüyor. Kırık okunmuyor (istenen bu), ama "kırıldı" bilgisi yalnız kesme + sarsıntı + anlatımda. Ses efekti (kuru çatırtı değil, boğuk darbe) eklenirse daha güçlü olur; kanca sertliği yönetmenin kararı.
5. **Gülümsemenin tonu:** yakın planda (D6) "bilmiş/alaycı" okunabilir. Kör okumada sorulmalı. Daha düz bir değer (.45) denenebilir.
6. **A2 geçiş karesi:** maskenin kenarı koyu bulut lekeleri bırakıyor (vazo sırrı). 0,6 sn; kör izlemede bakılmalı.
7. **B'de üç oturan öğrenci aynı yöne bakıyor** (derste doğal). Saf okuması düşük ama kör okumada sorulmalı.
8. **Kölenin oturan duruşunda** yakın kolun dirsek çizgisi orta planda görünüyor (kapakta da). Geniş/orta planda kabul; kapak yakınlaşırsa `shoulderCloak` benzeri bir çözüm gerekir (köle khitonlu: kısa kollu khiton kolluğu uzatılabilir).

## Motor kopyasına eklenenler
- `lib/figure.js` (Seneca sürümü üstüne): `lk.noBand` kırmızı figürde de kırmızı saç bandını kapatır; `lk.noInner` iç saç buklelerini kapatır (kısa saçlı figürde havada asılı çizgiler).
- `epk.js`: `grabArm` (karanlıktan giren tek kontur kol, kavrayan küçük el, `shadow` kipi), `darkness` (kol kökünü yutan gölge), `bracelet` (ince altın halka, kol üstünde konumlu), `seatPatch` (kısa khitonda kalça örtüsü), `longDrape` (oturan figürde dizden bileğe himation), `shoulderCloak` (yakın planda omza atılı himation), `clayLamp` (toprak kandil, kelimeye bağlı alev sıçraması `flick`), `epkGlaze` (açık sıcak vazo sırrı), `frColumn` (Seneca sütunu), `STY_EPK` (küçük koyu göz bebekli kırmızı figür stili), gölge plakası (`kDraw(..., {shadow:true})` + eğik dönüşüm).
- `fresk.js`: Seneca K3'ün fresk ilkellerinin değiştirilmemiş kopyası. Asıl seri motoruna (`filozoflar/epiktetos/lib/`) taşıma kararı yönetmenin.

## Tur 2 (merkezin zorunlu düzeltmeleri, 2 Aralık)
Kareler aynı adlarla yeniden üretildi (JPG 88, mb=4). Ek: `kareler/ozet_tur2.jpg` (kapak A ve B yarım boy + 168 px gerçek boy + 168 px ×2 + D3). D klibi aynı yola yeniden render edildi.

### 1. Karanlık → açık zemin
- Vazo dünyasının zemini (D, B, C ve A'nın vazo açılışı) açık pişmiş toprak / krem: ortada `#EFDDBE`, kenarda `#C9A078`, döşeme `#B4835A` (`epkGlaze`, `epkFloor`).
- Figürler kırmızı figür kili ve koyu kazıma olarak kaldı. Açık zeminde kaybolmasınlar diye `STY_EPK.contourPx = 2.2` (Sokrates lekythos'undaki sepya dış kontur mekanizması, burada mürekkep).
- Meander bandı koyu kil. Kandil ışığı `lighter` yerine sıcak bir leke (açık zemini beyaza yakmasın); kandil hâlâ tek sıcak nesne.
- `post`: kil dokusu .28 + sıva dokusu .35, açık vinyet (`TEX.vigL`).
- D'de efendi soldaki kapı gölgesinde. Önceki koyu daire bir leke gibi duruyordu; yerine soldan gelen doğrusal gölge kondu ve kolların kökü onun içinde eriyor. Gölge plakası (D5) krem duvarda kahverengi siluet.
- **Ortalama parlaklık** (Rec.709 luma, 0–255):

| | tur 1 | tur 2 | Seneca K3 (karşılaştırma, `origin/filozof-seneca` kareleri) |
|---|---|---|---|
| D (orta/yakın) | 34–40 (gölge 28) | 128–163 (gölge 149) | K1 orta 137, D1 orta 124, U1 orta 123 |
| B (orta) | 36–38 | 159–161 | M1 geniş 150, T1 geniş 153 |
| C (yakın) | 38–40 | 159–160 | Y1 yakın 135 |
| A vazo açılışı (geniş) | 37 | 145 | |
| A fresk | 134–151 | 150–151 | |
| Kapak A (yazılı / yazısız / 168) | 43 / 29 / 44 | **101 / 91 / 102** | Seneca kapak A 78 |
| Kapak B (yazılı / yazısız / 168) | 49 / 32 / 49 | **85 / 72 / 85** | Seneca kapak B 96 |

Hedef sağlandı: geniş ve orta planlar Seneca düzeyinde ya da biraz üstünde, iki kapak ≥ 30 (rakip akış medyanı 31).

### 2. Manken eklemi → tek kontur
- Motor kopyasına `lk.smooth` eklendi (`lib/figure.js`: `smoothLimbPts`). Bacak kalça-diz-bilek, kol omuz-dirsek-bilek boyunca tek kesintisiz kapalı yol. Diz/dirsek diski, diz kapağı ve baldır kazıması ile dirsek kıvrımı çizilmiyor. Ayak ve el ayrı parça kalıyor; ayakta yalnız iki parmak çizgisi var.
- `lk.smooth` köleye (D, kapaklar), Epiktetos'a (B, C) ve gençlere (B, yürüyen genç dahil) verildi. Epaphroditos (fresk) Seneca motoruyla aynı kaldı.
- Efendinin elleri: kutu biçimi yerine yuvarlak avuç, başparmak çıkıntısı ve bacağın üstüne kıvrılan iki parmak çizgisi (`grabArm`).
- Tam boyda D1–D4 ve kapak A'da eklem yuvarlağı ve dikiş görülmedi.
- **Kalan:** khitonun kısa kolunun omuzdaki üst kenarında küçük bir çentik (kolluk ile gövde birleşimi); D1'de görünür, kukla okunmuyor.

### 3. Kapak A (baş + omuz)
- Köle sağda, sola (yazıya) bakıyor. Gülümseme `smile .55`, dudak ucunda tek kavis, kapalı ağız, `jaw` çizgisi kaldırıldı (tur 2 ilk denemede `.95` + çene hattı sırıtış okunuyordu), `faceW 2.6`.
- **168 px'te gülümseme okunuyor** (`ozet_tur2.jpg` ×2 büyütme).
- Alt kenarda kölenin bacağı kadrajın altından girer. Efendinin iki eli soldan aşağıdan gelip inciği kavrar; bilekte altın halka var. Efendinin yüzü yok.
- Zemin: yazının arkası koyu toprak (fildişi yazı okunsun), figürün arkası açık terrakotta. Omuz rozet köşesinde zemin rengine eriyor.
- Ölçüm (yazısız): en parlak %0,5 neredeyse tümüyle yüzde (x 1120–1440, y 240–480; eşik 175). Halka ikinci, eşiğin altında. Rozet ortalaması 131, std 3,0 (düz).
- Bebas 300 px, "ACIYA" büyük harf yüksekliği 215 px = %19,9. Yazının sağ kenarı x ≈ 1087, burun ucu x ≈ 1240 (≥ 30 px).

### 4. Kapak B (ostrakon)
- Bacak sahnesinin (D'nin ilk çekimi) önünde siyah sırlı bir pişmiş toprak kırığı var. Kırık kenarı düzensiz ve dişli, alt kenarda kil kesit (kalınlık) görünüyor. Üst kenarda vazonun kendi meander süsünden kalan bir şerit, kırığın bir vazodan koptuğunu gösteriyor.
- Üstüne ΥΠΟ ΡΕΥΜΑΤΟΣ kazınmış; kazıma kilin rengini gösteriyor (`#E39A5C`). **HİÇ aynı renkte.**
- Arka plan kahverengi örtüyle bastırıldı. En parlak bölge kırığın yazısı (x 960–1600, y 360–720). Rozet ortalaması 72, std 1,7 (düz).

### 5. A2 geçiş kenarı
Vazo zemini artık açık olduğu için sıva maskesinin kenarında koyu bulut kalmadı. Kenar açık terrakotta ile fresk arasında. Maskenin kendisine dokunulmadı.

### Tur 2 simge taraması (düzeltilen her kare tam boyda)
| Bulgu | Nerede | Düzeltme |
|---|---|---|
| Efendinin kök gölgesi yuvarlak koyu leke (lekeli zemin / kara delik) | D, ilk açık zemin denemesi | Soldan doğrusal kapı gölgesi |
| Kapak A: inciği kavrayan iki yumruk + düz açık silindir: **sopa / beyzbol sopası tutan eller** (silah) | kapak A, ara deneme | Bacak kadrajın altından giriyor, incik kemiği hattı, diz kadraj dışında, ayak var |
| Kapak A: bacak gövdeden çıkıyordu: **kölenin kolu** okunuyordu | kapak A, ara deneme | Bacağın kökü kadrajın altına alındı |
| Kapak A: ayak yukarı bakıyordu: **başparmak / boynuz** okunuyordu | kapak A, ara deneme | Ayak aşağı-sola döndü. Son hâlde ayağın çoğu kolların altında (açık kalan) |
| Kapak A: gülümseme .95 + çene çizgisi: **sırıtış** | kapak A, ilk deneme | .55, çene çizgisi yok |
| Kapak A: altın halka yüz kadar parlak (ikinci odak) | kapak A | Yüze düşen ışık artırıldı; halka eşiğin altında |
| Kapak B: altıgen siyah levha **tabela / plaka** | kapak B, ilk deneme | Dişli, düzensiz kırık kenar + kil kesit + meander parçası |

Taranıp temiz bulunanlar:
- **Hale yok:** C'de kandil yüzün önünde ve altında. Açık zeminde ışık lekesi kandilin üstünde, başın arkasında değil. Kapak A'da ışık yalnız yüzün üstünde, zeminde değil.
- **Mezar taşı yok:** ostrakon yatay, düzensiz, yuvarlak tepeli dik taş değil.
- **Kalkan yok:** ostrakon simetrik ve oval değil.
- **Pranga yok:** halka efendinin ön kolunda, kölenin bileğinden ayrı (D1–D4, kapak A).
- **Haç, secde, selam, kan yok.**
- **Karikatür okuması yok:** göz küçük ve koyu sıcak, saç düz, ağız çıkık değil.

### Tur 2 ölçümleri
- D klibi yeniden render: 493 kare, 3 işçi, MB=4, 112 sn, 0,68 sn/kare/işçi (tur 1: 0,32; dış kontur maliyeti). ffprobe: h264 1920×1080 bt709, aac `tur`, 16,43 sn; aynı yol `epiktetos_kapi_D.mp4`.
- Kare başına çizim (mb=4; D render'ıyla aynı anda ölçüldü, işlemci paylaşılıyordu): D 0,48–0,63 sn, A 0,09–0,37, B 0,82–0,95, C 0,54–0,60, kapak 0,13–0,16. Artışın nedeni dış kontur (12 kaydırmalı çizim) ve eşzamanlı render. Hepsi ≤ 1,2 sn.
- Motor kopyasına tur 2'de eklenen: `lk.smooth` + `smoothLimbPts` (`lib/figure.js`), `epkFloor`, açık zemin `epkGlaze`, doğrusal `darkness`, kavrayan el (`grabArm`), `ostrakon`, `kapakLeg`, `rozetFlat` (`kapak.js`).

### Tur 2'den sonra açık kalanlar
1. Kapak A'da ayağın çoğu efendinin kollarının altında kalıyor; bacak, incik hattıyla okunuyor. Kör okumada "bacak mı?" sorulmalı.
2. Ostrakon tam boyda vazo kırığı okunuyor; 168 px'te "siyah levha" olarak da okunabilir.
3. C'de kandil küçük; sıcak odak zayıf. Kandil büyütülebilir.
4. Açık zeminde kırmızı figür, gerçek vazodan çok "beyaz zeminli" bir ara dil oldu. Seri kimliği açısından kararı yönetmen verir.

## Tur 3 (kapaklar)
Film karelerine (D ve ötekiler) dokunulmadı. Yalnız `vazo/kapak.js` değişti, `lib/figure.js`'e de tek bir ek yapıldı: `p.mouthW` yalnız ağız çizgisini kalınlaştırır; filmde kullanılmıyor. Kapak dosyaları aynı adlarla yeniden yazıldı. Yeni küçültmeler: `kapak_A/B_246.jpg`, `kapak_A/B_120.jpg`. Özet: `kareler/ozet_tur3.jpg` (iki kapak yarım boy + 168, 120 ve 246 gerçek boyda).

### Kapak A: yapılanlar
1. **Ayak:** bacak 60 px yukarı (bilek y 880 → 820). Ayak bilekte belirgin bir açıyla aşağı-sola kırılıyor; topuk, taban, dört parmak çizgisi ve bilek kemiği kadrajın içinde. Kol artık sağ alttan geliyor, ayağın önünü kapatmıyor.
2. **Tek el** bileğin hemen üstünden inciği kavrayıp büküyor. İki yumruk kalktı.
3. **Altın halka** kavrayan kolda, vurgu rengi GÜLÜMSEDİ ile aynı (`#E2B04F`).
4. **Ağız** çizgisi 1,7 kat kalın (`p.mouthW`). İlk denemede 2 kat bıyık gibi koyu bir leke okundu; 1,7'de kaldı.
   - Yanak kıvrımı: tur 2'de sırıtış okunduğu için çene/yanak çizgisi (`jaw`) kaldırılmıştı; yeniden eklenmedi.
   - Göz büyütülmedi: küçük, koyu bebek; göz akı yok.

### Kapak B: yapılanlar
1. **Ostrakon pişmiş toprak** (`#E39C64` yüz, açık kil kırık kenarı, koyu kesit). Harfler koyu kazıma (`#3A1A0C`). Üst kenarda dış yüzden kalan siyah sırlı meander şeridi, vazo kırığı olduğunu gösteriyor. **HİÇ aynı koyu renkte.** Okunsun diye yazının arkası orta terrakotta; fildişi BELKİ/OLMADI da okunuyor.
2. **Kırık çizgisi:** ostrakonun sol kenarından çıkıyor, dişli bir hatla kölenin inciğinin üstünden geçip döşemeye iniyor (koyu çizgi + hafif açık kenar).
3. **Arkadaki sahne netleşti:** üstteki kahverengi örtü sağda .55'ten .36'ya indi; figür, eller ve halka okunuyor.
4. **Baş ile yazı arası:** sahne 260 px sağa kaydırıldı. Kölenin başı x ≈ 1230'da, "HİÇ"in Ç'si x ≈ 930'da bitiyor: ≈ 300 px (≥ 30).
- Rozet bölgesi döşeme renginde düz.
- Kod hatası düzeltmesi: iki satırda araya eklenen yorum, arkasındaki kodu yutmuştu. Biri ostrakonun kırpma bölgesini kapatan `restore`, öteki rozet gradyanıydı. Rozet bu yüzden boyanmıyordu; düzeltildi ve ölçüldü.

### Ölçümler
- **Ortalama parlaklık** (Rec.709 luma 0–255):

| | yazılı | yazısız | rozet bölgesi ort. / std |
|---|---|---|---|
| A | 101,4 | 90,9 | 131,4 / 3,3 (düz) |
| B | 119,0 | 111,9 | 98,7 / 2,4 (düz) |

- **En parlak %0,5** (yazısız):
  - A: tümüyle yüzde (x 1256–1353, y 303–438; eşik 174). Halka eşiğin altında.
  - B: ostrakonun sol yarısı (x 1052–1227, y 375–561).
- **Odak haritası** (`araclar/kapak/odak.py`, spektral belirginlik):

| Kapak | odak sayısı | 1. odak | 2./1. |
|---|---|---|---|
| A yazılı | 10 | x %39 y %46 (yazı) | 1,00 |
| A yazısız | 5 | x %38 y %88 (kavrayan el + altın halka) | 1,00; ikincisi saç/başın arkası |
| B yazılı | 3 | x %70 y %40 (ostrakon) | 0,72 |
| B yazısız | 3 | x %71 y %42 (ostrakon) | 0,78 |

  - Rozet payı ikisinde de %0.
  - **A'da bulgu:** parlaklık odağı yüz, ama belirginlik odağı el + halka ile koyu saç kütlesi; ikisi eşit. Göz önce eli ve halkayı bulabilir. Bu "A, B'yi etkiliyor" biçimine uygun, ama yüz tek odak değil. Seçenek: saçın açık zemine karşı kontrastını yumuşatmak, ya da halkayı küçültmek.
  - **B:** tek odak ostrakon (≥ %60 kuralıyla 3 tepe, en güçlüsü açık ara).
- **Rakip akış** (`araclar/kapak/rakip_akis.py`, 8 rakip; aracın kendi ölçeği; çıktılar scratchpad'de, depoya girmedi):

| Arama | Kapak | parlaklık biz / rakip med. | kontrast biz / med. | doygunluk biz / med. | baskın ton | aynı tonda rakip | ortalama renge en yakın rakip |
|---|---|---|---|---|---|---|---|
| "epiktetos kimdir" | A | 40 / 29 (+10) | 17 / 26 (−9) | %60 / %32 (+28) | turuncu | 3 | 61 birim |
| "epiktetos kimdir" | B | 47 / 29 (+17) | 15 / 26 (−10) | %51 / %32 (+19) | turuncu | 3 | 46 birim |
| "stoacılık nedir" | A | 40 / 29 (+11) | 17 / 26 (−9) | %60 / %40 (+20) | turuncu | 2 | **27 birim (< 30: renkte ayrışmıyor)** |

  - "epiktetos kimdir" rakipleri: altısı mermer büst ya da beyaz sakallı yaşlı adam (koyu zemin), biri çizgi film bilge, biri gravür. **Büst ya da yaşlı yüz göstermeyen tek kapak bizimki.** Yazı kalıbı rakiplerle aynı aile (sarı/turuncu Bebas, "İYİ YAŞAMA SANATI", "KAYBEDEN OLUN").
  - **Kontrast iki kapakta da medyanın 9–10 altında:** terrakotta zemin üstünde terrakotta figür, düşük kontrast. Akışta sakin ama silik görünebilir.
  - "stoacılık nedir"de A'nın ortalama rengi bir rakibe 27 birim (kırmızı-turuncu kapak): renk olarak ayrışmıyor.
- Kare başına çizim (kapak, mb=1): 0,12–0,17 sn.

### Tur 3 simge taraması (son kareler tam boyda)
| Bulgu | Nerede | Düzeltme |
|---|---|---|
| Bacak + yatay ayak tek kütük: **timsah ağzı / balık başı** | A, ara deneme | Ayak bilekte aşağı kırıldı; bilek kemiği ve parmak çizgileri |
| Ağız çizgisi 2 kat kalın: **bıyık** okunuyordu | A, ara deneme | 1,7 kat |
| Ostrakon başta sol üst köşeye fırladı (dönüşüm sırası hatası) | B, ara deneme | Düzeltildi |
| Rozet köşesinde duvar/döşeme çizgisi (kırpma bölgesi açık kalmıştı) | B | `restore` düzeltildi, rozet düz |

Taranıp temiz bulunanlar:
- Ostrakon yatay, düzensiz ve asimetrik; **mezar taşı ya da kalkan değil**.
- Kırık çizgisi ince ve dişli; **yıldırım ya da ok değil**: ucu yok, ostrakona bağlı.
- Pranga yok: halka efendinin kolunda, kölenin bileğinden ayrı.
- Hale yok: kapak A'da ışık yalnız yüzün üstünde.
- Sopa/silah okunmuyor: tek el, ayağı görünen bir bacağı kavrıyor.
- Karikatür yok: göz küçük ve koyu, saç düz.

### Tur 3'ten sonra açık kalanlar
1. **Kapak A'nın belirginlik odağı** el + halka ile saç (yüz değil). Parlaklıkta yüz önde.
2. **İki kapağın da kontrastı** rakip medyanının altında.
3. **"stoacılık nedir"de A renkte bir rakibe yakın** (27 birim).
4. **168 px'te ayak** küçük ama ayak biçimi okunuyor (`ozet_tur3.jpg`). Kör okumada yeniden sorulmalı.

## Son düzeltme (kapaklar, K3 kapanış)
Yalnız `vazo/kapak.js` ve `epk.js`'teki `grabArm`'a `o.lw` (kontur kalınlığı) seçeneği eklendi; film karesi değişmedi. Kapaklar aynı adlarla, özet: `kareler/ozet_tur4.jpg` (iki kapak yarım boy + 168 + 120).

### Kapak A
- **Ayak kadrajdan çıktı.**
- Alt sol köşede yalnız incik var; iki ucu da kadraj dışında (bilek sol kenarın, diz alt kenarın dışında). Baldır şişkinliği verildi.
- Sağ ucu kölenin khitonunun altına giriyor (koyu sır etek kenarı, kıvrımlar): kesik uzuv okunmasın diye.
- Efendinin tek eli inciğin üstüne kapanıyor; kol alt kenardan, bilekte altın halka.
- Yüz ve gülümseme aynen kaldı.
- Kontrast için zemin: yazı tarafı koyu (`#42200F`), figür tarafı açık (`#D29C70`). Rozet bu açık tonda düz.

### Kapak B
Kontur kalınlaştı (figür `contourPx` 4,6, ostrakon kenarı 6 px). Başka değişiklik yok.

### Ölçümler

| | ort. (yazılı / yazısız) | luma std (yazılı) | rozet ort. / std | en parlak %0,5 (yazısız) |
|---|---|---|---|---|
| A | 102,0 / 90,5 | 51,3 (tur 3: 44,6) | 147,2 / 3,6 | yüz (x 1258–1352, y 304–434) |
| B | 118,4 / 111,3 | 43,2 | 98,7 / 2,4 | ostrakon (x 1054–1228, y 375–560) |

- `odak.py`:
  - A yazılı: 9 odak, 1. odak x %39 y %44 (yazı), 2./1. = 1,00.
  - A yazısız: 1. odak x %52 y %99 (alt kenar: el, halka, khiton), 2./1. = 1,00. Merkezin kabulüne uygun: belirginlikte ilk durak el ve halka, parlaklıkta yüz.
  - B: 3 odak, 1. odak x %99 y %43 (ostrakonun sağ ucu, kalın konturla), 2./1. = 0,74–0,76.
  - Rozet payı ikisinde de %0.
- Rakip akış ("epiktetos kimdir", 8 rakip):

| Kapak | parlaklık biz / medyan | kontrast biz / medyan | doygunluk biz / medyan | aynı tonda (turuncu) rakip | en yakın renk |
|---|---|---|---|---|---|
| A | 40 / 29 (+11) | **19 / 26 (−6; tur 3: 17)** | %59 / %32 | 3 | 58 |
| B | 46 / 29 (+17) | 16 / 26 (−10; tur 3: 15) | %51 / %32 | 3 | 47 |

  Parlaklık rakiplerin üstünde kaldı.

### Simge taraması (tam boy)
- Tek el + incik: ilk denemede kol ve yuvarlak elin ucu yukarı bakıyordu ("direkte yumruk", fallik okunabilir). El, inciğin üstüne kapanacak biçimde yatırıldı.
- Düz incik şeridi tam boyda bacak okunuyor: baldır şişkinliği ve khiton kenarı var. **168 px'te ise alt kenarda ince bir şerit + el; "sopa tutan el" okuması tamamen kalkmadı** (açık).
- Hale, pranga, haç, kan, karikatür: yok. Halka efendinin kolunda; kölenin bileği kadrajda değil.

### Açık kalanlar
1. **Kapak A, 168 px:** el + incik küçük ve kesin okunmuyor. Vaat ("acı") büyük boyda taşınıyor, küçük boyda yalnız yazı ve gülümsemeyle taşınıyor.
2. **Kapak B'nin kontrastı** medyanın 10 altında. Koyu "HİÇ"in okunması için yazı arkası orta tonda tutuldu; kontrast bunun bedeli.
