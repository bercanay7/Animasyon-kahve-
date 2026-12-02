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
