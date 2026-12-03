# Aristoteles: üslup kapısı K3 (açık zeminde kırmızı figür vazo)

Set sahibinin raporu, 3 Aralık 2026. Yönetmen doğrular; bulgular iddiadır. Commit yok. Yalnız `filozoflar/aristoteles/kapi/` altına yazıldı.

## Kurulan düzen
- **Kod:** `filozoflar/aristoteles/kapi/vazo/`. Temeli Sokrates K3 düzeneği: `kare.js`, `render.js`, `main.js`, `lib/` ve fontlar.
  - `sok.js` yok. Yerine iki dosya var:
    - `ari.js`: dört plan, palet ve son işlem;
    - `bas34.js`: **¾ baş**. Motor yalnız profil çiziyordu (Sokrates K3 açık sorun 1).
  - `kapak.js` kapak B'yi çizer, `zaman.js` Aristoteles planlarını tutar.
- **`lib/figure.js`:** Epiktetos `lib/vazo/figure.js` kopyası (`lk.smooth`, `noBand`, `noInner`, sıcak küçük göz bebeği `sty.eye`). Üstüne üç küçük ek yaptım. Asıl motora dokunmadım.
  - `f.head34` kancası: baş yerine ¾ baş çizer.
  - `lk.beardPts`: kısa, düzgün sakal. Kırmızı figürde sakal hep uzun sivri `BEARD_RF` çiziliyordu.
  - `lk.noBelt` uzun giyside de geçerli: kuşaktaki ve himation kenarındaki kırmızı şerit çizilmez.
- **Yürüyüş:** `lib/hareket.js`, `araclar/hareket/hareket.js`'in değiştirilmemiş kopyası (MIT; yerel sunucunun kökü `filozoflar/aristoteles`, dışarıdaki dosyaya ulaşamıyor).
  - `ari.js`'teki `yurur()` ve `walkerFig()` hareket uzayını motor figürüne bağlar. Kalça ve iki bilek doğrudan `yuruyusYolu`ndan gelir. Ölçek s·45/46; motor bacağı 23+22, hareket bacağı 23+23.
  - Motorun IK'sı bileği tam hedefe koyar; erişim 44,2 < 45 olduğu için kırpma olmaz.
  - `serit.js`: `araclar/hareket/serit.js`'in yerel http sunucusuyla çalışan uyarlaması (aslı `file://` kullanıyordu).
- **Zaman:** `zaman.js` gerçek `../../timeline.js`'i okur (DUR 386,19). Her olay `S()`, `Se()` ya da `Wd()` çapasına bağlı; sabit saniye yok.
- **Palet (seri kararı):** açık pişmiş toprak / krem zemin, karanlık zemin yok.
  - Figür: kırmızı figür kili, 2,2 px koyu dış kontur (`STY_ARI.contourPx`).
  - **Mimari ve büst: beyaz zemin dili** (açık taş krem + seyreltik sepya çizgi). İlk denemede sütunlar kil rengindeydi; figür sütuna karışıp kayboluyordu.
- **Sokrates'e ait an:** bu dört planda yok (kâse ve örtülü figür kapak A'nın ve A02'nin işi).

| Plan | Ölçek | Aralık (çapa) | Kelimeye bağlı eylem |
|---|---|---|---|
| K | ayrıntı | 0 → S(A02) − 0,2 | Kuryenin koyu siluet eli vasiyet rulosunun sarılı ucunu yandan kavrar: dört parmak silindirin önünde. Yaprak A01'in başından 'vasiyet'e dek açılır. Kırmızı mühür yaprak açılınca görünür; ilk 5 sn'de kapak B'nin vaadi var. 'Politika'da arkadaki büst bir ton belirginleşir. Kamera yavaş yaklaşır. |
| G | geniş | S(B02) − 0,5 → S(B03) − 0,15 | Lykeion'un stoası (sütunlu gezinti yolu), uzakta Akropolis kayası ve Parthenon, çınarlar, açık gün ışığı (güneş diski yok). **'Lykeion'da** stoanın önündeki üç küçük figür yürümeye başlar. Kamera yavaş yaklaşır (1,12 → 1,20). |
| O | orta | S(B03) − 0,15 → S(B05) | 'Dersleri'nde kesme. Aristoteles önde, iki öğrenci arkada sağa yürür. **'öğrencileriyle'de** Aristoteles başını öğrencilere çevirir; konuşurken eli göğüs altında açılır kapanır. **'Peripatos'tan 0,75 sn önce** durur, başı geriye döner, gövde döner (ἀνακάμπτοντα). Öğrenciler 0,2 ve 0,4 sn arayla aynısını yapar. Dönüş yolunda en öndeki önce yürür, Aristoteles en son; aralık kapanmaz. **'anayasasını'da** Aristoteles'in eli göğüs hizasına kalkar (açıklama jesti; işaret parmağı yok, kimseye uzanmaz). |
| Y | yakın | S(E06) − 0,45 → Se(E06) + 0,55 | Khalkis. Yaşlı Aristoteles ¾ yüz, yatakta yarı doğrulmuş; sırtı katlanmış himationa dayalı, örtü belden ayak ucuna. Kapalı ruloyu iki eliyle göğsünün önünde tutar. **'bana'dan** cümle sonuna dudak hafifçe kıpırdar (dikte); taban düz ağız. Kâtip (adsız) sağda tablete yazar. **'satılmasın'da** rulo açılır (yazı DL V.15'in özgün dizisi, bitişik yazı). **'azat'ta** arkadaki kapı aralanır; dışarıda gündüz sokağı görünür. Kısa iş khitonlu bir figür (adsız) eşikten adım atar, sağa yürür ve kasanın arkasında kaybolur. Zincir, halka ve pranga yok. |

- **Orta klip** (`ZAMAN.klipO`) = [S(B05) − 15, S(B05)] = 47,15–62,15 sn.
  - Başında geniş planın son 1,8 sn'si var ('Lykeion' ve yürümeye başlama); 'Dersleri'nde kesme.
  - B05'in ilk sözcüğünde biter.

## Dosyalar
- **Kod:** `filozoflar/aristoteles/kapi/vazo/`: `index.html`, `ari.js`, `bas34.js`, `kapak.js`, `zaman.js`, `main.js`, `kare.js`, `render.js`, `serit.js`, `lib/`, `fonts/`, `fonts.css`.
- **Kareler** (1920×1080, JPG kalite 88, mb=4; toplam 2,4 MB): `filozoflar/aristoteles/kapi/kareler/`
  - K: `K1_ilkkare`, `K1b_acilir`, `K2_vasiyet`, `K3_politika`
  - G: `G1_genis`, `G2_lykeion`
  - O: `O1_ders`, `O2_peripatos`, `O3_donus`; ayrıca `O_serit_adim` (adım şeridi, 1 sn, 8 kare)
  - Y: `Y1_yazdiriyor`, `Y2_satilmasin`, `Y3_azat`
- **Kapak** (`filozoflar/aristoteles/kapi/kapak/`):
  - 1920 boyda: `kapak_B_yazili.jpg`, `kapak_B_yazisiz.jpg`
  - 1280 boyda: `kapak_B_yazili_1280.jpg` (70 KB), `kapak_B_yazisiz_1280.jpg`
  - 168 boyda: `kapak_B_168.png`
- **Orta plan klibi:** `/tmp/claude-0/-home-user-Animasyon-kahve-/e334ea22-9bba-5ad1-b88f-359ff33ac49f/scratchpad/aristoteles_kapi_orta.mp4`
  - 10,0 MB, 15,0 sn, 1920×1080, 30 fps, H.264 CRF 18, BT.709 ×3.
  - AAC 192k, ses dili `tur`; `vo/vo.wav`'ın aynı aralığı, 0,25 / 0,3 sn yumuşatma.
- **Dışarıdan varlık eklenmedi.** Fontlar ve kod depodaki kapılardan, büst kendi çizimimiz. `lisans-kontrol` gerekmedi.

## Komutlar
```
cd filozoflar/aristoteles/kapi/vazo
node kare.js <klasör> Y3.jpg="Wd('E06','azat')+0.6|4" kB.jpg=kapak:yazili     # ad=ifade[|mb]; kapak:yazili|yazisiz
WORKERS=3 MB=4 node /home/user/Animasyon-kahve-/filozoflar/aristoteles/kapi/vazo/render.js <çıktı.mp4>   # orta klip (ZAMAN.klipO), sesli
ARALIK=269.6-280.3 node .../render.js <çıktı.mp4>                                   # başka aralık (ör. Y)
node serit.js <çıktı.png> 50.0 51.0 8 --kutu 300x420                              # adım şeridi (odak: Aristoteles)
ffmpeg -i kapak_B_yazili.jpg -vf scale=1280:720:flags=lanczos -q:v 3 kapak_B_yazili_1280.jpg   # 168: scale=168:94
```

## Ölçümler
- **Kare başına çizim** (sayfa içinde, mb=4): hepsi ≤ 1,2 sn.

  | Plan | Süre |
  |---|---|
  | K | 0,09–0,11 sn |
  | G | 0,25–0,34 sn |
  | O | 0,49–0,55 sn |
  | Y | 0,89–1,01 sn (dört figür + kapı + ¾ baş) |
  | kapak | 0,01 sn (mb=1) |

  Y sınıra en yakın plan.
- **Orta klip render'ı:** 450 kare, 3 işçi, 91 sn toplam, 0,61 sn/kare/işçi.
  - ffprobe: h264 1920×1080 30/1, bt709 ×3, aac `tur`, 15,000 sn.
  - Ses: ortalama −25,5 dB, tepe −5,7 dB (ham seslendirme).
- **Siluet boşluğu (O):** figürler ayrı katmanda çizildi, her 0,1 sn'de alfa sınırları ölçüldü. Ölçümde Aristoteles'in kolu en öndeki jest pozundaydı.
  - En küçük yatay boşluk **72 px** (t = 55,1, durup dönerken). Değme yok.
- **Ayak kayması:** `O_serit_adim.jpg`. Bilekler `yuruyusYolu`ndan doğrudan IK hedefi olduğu için basan ayak yerde sabit. Kamera çok yavaş kaydığı için şeritte birkaç piksellik kayma görünür; bu kameradan.
- **Kapak B** (1920 kare, Rec.709 luma):

  | | Yazılı | Yazısız |
  |---|---|---|
  | Ortalama parlaklık | 159,7 | 170,7 |

  - Rakip medyanı ~30'du. Kapak açık zeminde, Sokrates'in 17,6'sının tersi.
  - **En parlak %0,5'lik pikseller** x 815–1346, y 669–762: yaprağın mühüre yakın üst yarısı. Tek odak: yaprak + mühür.
  - Doygun kırmızı yalnız mühürde (x 1176–1267) ve AZAT'ta.
  - **Rozet bölgesi** (x 1440–1875, y 829–1035): ortalama 173, std 9,1, en az 152, en çok 193. Yalnız zemin degradesi ve doku; nesne yok.
  - **Bebas 300 px:** "AZAT"ın büyük harf yüksekliği ölçümle **210 px = %19,4** (≥ %18). "KÖLE"nin ince noktalarıyla satır 257 px.
  - Yazı x 91–1030; büstün sol kenarı x 1243, yani **213 px boşluk** (≥ 30).
  - Vurgu rengi: mühür kırmızısı `#B3241D`. Lacivert `#101B33`.
- **Yazı (y ≤ 880):**
  - Ekran yazısı yalnız kapakta var.
  - Görüntünün içindeki Yunanca yazı Y'de y ≈ 500–620, K'de y ≈ 640–800 (kamera yaklaşınca ~840).
  - `alt_bant.js` ile ölçülmedi. Değerler çizim koordinatı ve kareden okundu.

## Simge taraması (her kare tam boyda; yakalanan ve düzeltilenler)
| Bulgu | Nerede | Düzeltme | Düzeltilen plan yeniden bakıldı mı |
|---|---|---|---|
| Kuryenin başparmağı yukarı dik: **"beğeni / başparmak yukarı"** | K, kapak (tur 1) | El yeniden çizildi: sol alttan çapraz ön kol; avuç silindirin arkasında, dört parmak önünde | evet |
| Parmaklar uzun ince şeritler, yaprağın üstüne taşıyor: **pençe** | kapak (tur 2) | Dört kısa, kalın, yuvarlak uçlu boğum, silindirin sağ kenarında biter | evet; 168 px'te "elde rulo" okunuyor |
| Büst saydamlıkla basılınca saç ve sakal yüzün içinden görünüyordu (hayalet) | kapak | Büst ayrı katmanda tam örtücü çiziliyor, sonra %80 saydamlıkla basılıyor | evet |
| Kâtipten bacaklar örtünün dışına uzanmış çıplak ayaklar, ruloya uzanan düz kol | Y (tur 1) | Yeniden yerleşim: kollar dirsekten bükük, rulo göğsün önünde; örtü ayak ucunu da kapatıyor | evet |
| Sırtın arkasındaki katlanmış şal beşgen + dikey çizgili: **mezar taşı / kalkan** | Y (tur 2) | Yuvarlak, yatay kıvrımlı dürülmüş şal; omuz hizasının altında, başın arkasında hiçbir şey yok | evet |
| Örtü uçları kapalı, bedeni saran yatay şeritler: **kefen / sargı** | Y (tur 3) | Üst kenar bacakları izliyor, ön kenar yatağın önüne dalgalı etekle sarkıyor, kıvrımlar dikey | evet |
| Yatağın baş ucu (fulcrum) tek başına kıvrık **bıçak / çizme** gibi | Y | Kaldırıldı (sırt şala dayalı) | evet |
| Saçın çevresindeki ayrılmış açık kil çizgi: başın çevresinde **açık halka (hale)** | Y, ¾ baş | Çizgi kaldırıldı; saçın yalnız koyu dış konturu kalıyor | evet |
| Kuşaktaki ve himation kenarındaki kırmızı şerit: **yara / kan** | O, Y, G | `lk.noBelt` (uzun giysiye genişletildi) | evet |
| Kapıdan çıkan uzun khitonlu figür **kadın elbisesi** okunuyordu | Y | Kısa iş khitonu, kısa sakal | evet |
| 'anayasasını'da Aristoteles'in işaret eden eli öndeki öğrencinin kalçasına değiyordu (**temas + kaba jest**) | O3 (tur 1) | İşaret parmağı yok, açık el göğüs hizasında. Dönüş yolunda öndeki önce yürüyor. Durup dönerken el iniyor. Ölçüm: en küçük boşluk 72 px | evet |
| Üç figür aynı yöne bakan eşit aralıklı sıra: **kuyruk / saf** riski | O, G | O'da derinlik ve boy farkı (y +16 / −12, boy ×1,03 / ×0,97). Aristoteles başını öğrencilere çeviriyor ve el jesti yapıyor. Duruş zamanları farklı | evet; kör okumada sorulmalı (açık soru 4) |
| Ön planda büyük çınar tacı **kaya kütlesi**; yol kenarındaki taş bloklar **arayüz düğmesi** gibi | G | İkisi de kaldırıldı | evet |

**Taranıp temiz bulunanlar:**
- Haç yok. Kapı kasası duvarın içinde; kanat ve eşik var. Darağacı okunmuyor ama kör okumada bakılmalı (açık soru 3).
- Namaz safı, diz çöken figür ve el ele yürüyüş yok. Selam yok: avuçlar aşağı ya da yanda, kol omuz üstüne kalkmıyor.
- Hale yok: Y'de başın arkasında düz duvar; G'de güneş diski yok.
- Pranga, halka ve zincir yok: kimsenin bileğinde bant yok, `noHemBand` ve `noBelt` açık.
- Yeşil örtü yok: örtü pişmiş toprak turuncusu `#B0643A`.
- Karikatür birleşimi yok: göz küçük, bebek sıcak koyu kahve, bembeyaz göz akı yok; ağız düz.
- Mühürde damla ya da akıntı yok, amblem yok. Kenarda sırt ışığı, içte basılı halka ve nokta halkası.
- 168 px'te mühür kırmızı yuvarlak bir nokta; yaprağın üstünde, "kan" değil "mühür" okunuyor.

## Üslup kararı için gözlemler
- **Açık zemin + kırmızı figür + beyaz zemin mimari** tutuyor. Kil figürler açık taş sütunların önünde net ayrışıyor (O1). Mimari kil olunca figür kayboluyordu.
- **¾ baş** (`bas34.js`) Y'de yakın planda okunuyor: kısa düzgün sakal, kısa kır saç, düz burun, ince düz dudak, alında iki çizgi, iki göz (yakın göz iri).
  - Gövde profil, baş ¾: vazo resminde ¾ yüzler var; Y'de rahatsız etmiyor.
  - Kapakta aynı baş büst olarak lekythos çizgisiyle bastırılmış.
- Profil planlarda (G, O) Aristoteles'i kır saç (`#3E322B` kütle), kısa sakal ve öndeki yer ayırıyor. Öğrencilerden biri de sakallı; ayrım küçük boyda zayıf.
- Ortalama parlaklık 160'ın üstünde. Rakip akış testi (`rakip_akis.py`) yapılmadı; yönetmenin işi.

## Açık kalan sorular
1. **Kapakta büst `bastırılmış` ama hâlâ büyük** (sağ yarının çoğu). 168 px'te "sakallı yaşlı adam" okunuyor, "Aristoteles büstü" olduğu tartışmalı. Lysippos tipine benzerlik çizim düzeyinde.
2. **Kuryenin eli koyu siluet, kolluğu kadraj dışında.** Kapakta tek koyu kütle; "kurye" kimliği yalnız seriyi bilene geçer.
3. **Kapı + kapıdan çıkan figür, ölüm döşeği sahnesinde.** "Ruhun çıkışı / öteye geçiş" okunabilir mi? Önlemler alındı:
   - kapı dikdörtgen;
   - dışarısı parlak ışık değil, zeminle aynı krem gündüz sokağı (karşı evin duvarı, toprak yol);
   - figür katı kil renginde, yürüyor ve kasanın arkasında kayboluyor.

   Kör okuma önerilir. 'azat'tan plan sonuna 1,5 sn var; figür ancak birkaç adım atıyor.
4. **O'da üç kişilik yürüyüş** donmuş karede hâlâ "sıra" okunabilir; derinlik ve jest farkı var. Kör okuma.
5. **Aristoteles'in dönüş yolunda önde olmaması:** Dönüşte öğrenciler önde, Aristoteles arkadan konuşarak yürüyor. Öndekinin içinden geçmesi silueti değdirirdi. İstenen "dönüş yolunda geri döner" tutuyor; "önde" yalnız ilk kolda.
6. **Kâtip (genç, `HAIR_ARI` kısa saç)** yakın planda kâse gibi yuvarlak saçla biraz "miğfer" okunabilir.
7. **Y'de çizim süresi ~1,0 sn/kare (mb=4).** Sınırın (1,2) altında ama filmde başka katman eklenirse aşar.
8. **Motordan istekler:** `head34` kancası, `beardPts`, uzun giyside `noBelt`. Asıl motora (`epiktetos/lib/vazo`, `sokrates/lib/vazo`) taşıma kararı yönetmenin.
9. `alt_bant.js` ölçümü bu düzenekte çalıştırılmadı. Görüntü içi yazı y < 880 hesapla ve kareden doğrulandı.

## Tur 2 (yönetmenin dört düzeltmesi, 3 Aralık)
Kareler yeniden üretildi: G1, G2, O1, O2, O3, Y1, Y2, K1, K1b, K2, K3. Y3_azat'ın anı değişti (azat + 0,3). **Y4_cikis** (azat + 1,2) yeni. Kapak dört biçimde yeniden çıkarıldı (yazılı ve yazısız, 1920 ve 1280) ve 168 px'i yeniden üretildi. Orta klip aynı aralıktan yeniden render edildi (`aristoteles_kapi_orta.mp4`, 15,0 sn, 9,97 MB, 0,61 sn/kare/işçi). Önceki tablolarda `K: kuryenin eli … sol alttan çapraz` ve `Y: … kısa iş khitonlu bir figür` tarifleri bu turla değişti.

| # | Düzeltme | Yapılan |
|---|---|---|
| 1 | Yürüyüş dizisi "saf" okunuyordu (G1, O2) | **Derinlik:** öğrencilerden biri geride ve yukarıda (zemin çizgisi O'da 44 px, G'de 36 px yukarı; ölçek %92), biri önde (O'da 18 px, G'de 14 px aşağı; %104). Geride olan önce çizilir. **Aralık eşit değil:** O'da 330 / 390 px, G'de 150 / 190 px. **Bakışlar:** Aristoteles öğrencilere geriye döner (O'da iki kez; ikincisi 'öğrencileriyle'den 2,4 sn sonra). Öndeki öğrenci başını hafif kaldırıp ona bakar, geride olan yere bakıp düşünür (baş .34). **Himation tonları** bir ton ayrıştı: Aristoteles `#5E2C18`, öğrenciler `#7A3A1E` ve `#3E2016`. Siluetler değmez: aynı ölçümle en küçük yatay boşluk **40 px** (t = 55,1, durup dönerken). |
| 2 | Y'de kapıdan çıkan genç Aristoteles'e benziyordu ("ruhun çıkışı") | **Sakalsız genç**, kısa kıvrım kenarlı saç, kısa iş khitonu, elinde ağzı bağlı **torba** (`sackHold`). **Kapı 'hak ettiklerince' sırasında** aralanır (azat − 0,9 → − 0,2). **'azat'ın başında** genç eşikte durur ve başı ¾ geriye, odaya döner. ¾ baş `bas34.js`'te yeni `young` seçeneği: sakal, bıyık, alın ve yaş çizgileri yok. 0,65 sn sonra baş profile, öne döner; eşikten dışarı adım atar, sağa yürür ve kasanın arkasında kaybolur (araclar/hareket). Dışarısı düz gündüz krem `#ECDCBC`; parlak beyaz yok. |
| 3 | Kâtibin saçı miğfer gibi okunuyordu | `HAIR_KAT`: kısa saç, alt kenarı dalgalı (kıvrımlı), kulağın üstünde biter; kulak görünür. Kapıdan çıkan gençte de aynı saç. |
| 4 | Kapakta kol çerçevenin alt kenarından yükseliyordu ("yerden çıkan el") | Ön kol ve kolluk **çerçevenin sol kenarından, hafif yukarıdan yatay** girer: sol kenarda y 799–959, alt kenarda koyu piksel 0. El ruloyu aynı biçimde tutar: avuç arkada, dört parmak silindirin önünde. Mühür, yazı ve büst yerinde. Aynı değişiklik K planında da var (K1–K3). |

### Tur 2 simge taraması (düzeltilen her plan tam boyda yeniden bakıldı)
- **G1, O1, O2, O3:** Üç figür artık aynı yükseklikte değil; aralıklar ve bakışlar farklı. O1'de "hoca geriye dönmüş konuşuyor, biri dinliyor, biri düşünüyor" okunuyor. Temas yok (40 px). Geride olanın ayakları stoanın basamak çizgisine yakın; kör okumada "havada" sorusu sorulmalı.
- **Y3 / Y4:** Çıkan figür sakalsız ve torbalı. Eşikte geriye bakarken yüzü ¾ ve sakin, düz ağızlı. Aristoteles'e benzemiyor. Dışarısı ev duvarı ve toprak yol, ışık düz. Zincir, halka, pranga yok; torba bilekte değil, elde sarkıyor.
- **Y kâtip:** saç kenarı kıvrımlı, kulak açık; miğfer okunmuyor.
- **Kapak / K:** Kol yatay ve soldan; yerden çıkan el, dikey yumruk ve başparmak yukarı yok. 168 px'te "soldan uzatılan belge, kırmızı mühür" okunuyor. Kol kalın düz bir bant gibi; "kurye" kimliği yine seriyi bilene geçer.

### Tur 2 ölçümleri
- **Kare başına çizim (mb=4):** hepsi ≤ 1,2 sn.

  | Plan | Süre |
  |---|---|
  | G | 0,25–0,30 sn |
  | O | 0,45–0,47 sn |
  | Y | 0,81–0,97 sn |
  | K | 0,07–0,12 sn |

- **Kapak:**
  - Ortalama parlaklık yazılı 156,4, yazısız 167,4.
  - En parlak %0,5'lik pikseller değişmedi: yaprak, x 815–1346, y 669–762.
  - Rozet bölgesi değişmedi: ortalama 173, std 9,1, nesne yok.
  - Büyük harf yüksekliği %19,4.

## Tur 3 (yönetmenin üç düzeltmesi, 3 Aralık)
**Yeniden üretilenler:**
- kareler K1, K1b, K2, K3, G1, G2, O1, O2, O3;
- kapak yazılı ve yazısız (1920 ve 1280) ile `kapak_B_168.png`;
- orta klip, aynı ad ve aynı aralıkla (15,0 sn, BT.709, sesli, 0,61 sn/kare/işçi).

| # | Düzeltme | Yapılan |
|---|---|---|
| 1 (engelleyici) | Kapak ve K: soldan giren düz siyah çıplak kol, "KÖLE DEDİ." altında ırk temelli köleliğe gönderme okunabilirdi | Saf siyah uzuv kaldırıldı. **El** serinin kırmızı figür kili `#C9703F`; koyu dış kontur var, parmaklarda boğum çizgisi. **Kol** kuryenin giysisi: koyu lacivert-gri yün yen `#3B4352` (kıvrım çizgili) ve bilekte daha koyu manşet `#262C38`. Kol yine çerçevenin sol kenarından yatay girer. El ruloyu aynı biçimde tutar: avuç silindirin arkasında, dört parmak önünde. Dua ya da yemin eli değil, açık avuç yok. Kapakta L < 35 olan pikseller yalnız ince kontur çizgileri. |
| 2 | Kapak "AZAT" diyor, rulo "satılmasın" diyordu | Kapak ve K rulosu artık DL V.14'ün azat satırı. Metin `kaynak/diogenes_laertios_V_1-35_grc.txt` satır 79'dan programla kesildi, aksan ve imler düşürüldü, büyük harf ve bitişik yazıldı: εἶναι δὲ καὶ Ἀμβρακίδα ἐλευθέραν καὶ δοῦναι αὐτῇ, ὅταν ἡ παῖς ἐκδοθῇ, πεντακοσίας δραχμάς → `ΕΙΝΑΙΔΕΚΑΙΑΜΒΡΑΚΙΔΑ / ΕΛΕΥΘΕΡΑΝΚΑΙΔΟΥΝΑΙ / ΑΥΤΗΟΤΑΝΗΠΑΙΣΕΚΔΟ / ΘΗΠΕΝΤΑΚΟΣΙΑΣΔΡΑΧΜΑΣ`. Birleşik dizinin kaynaktan çıkan diziyle aynı olduğu kodla denetlendi. Y planının rulosu DL V.15 ("satılmasın") olarak kaldı. |
| 3 | O1: geride yürüyen öğrencinin ayakları zeminden ~55 px yukarıda, havadaydı | **Seçim: ayak zemine iner.** Stoanın basamağı (stylobat) arka bir yürüme düzlemi oldu: üstü O_FL − 84. Geride yürüyen öğrenci (y −44, %92) tam onun üstüne basıyor. Aristoteles ve öndeki öğrenci basamağın önündeki açık zeminde (O_FL − 60'tan başlıyor). G'de de aynı ilke: geride olan stoa basamağının üstünde (y 0), Aristoteles (+20) ve öndeki (+34) önündeki zeminde. Kimse havada değil. Siluet boşluğu yeniden ölçüldü: en küçük **40 px** (t = 55,1). |

### Tur 3 bakışı
- **Kapak 1280 ve 168 px:**
  - Soldan uzanan koyu mavi-gri yen, kil renkli el, kırmızı mühürlü belge okunuyor.
  - Siyah uzuv yok; yen kumaş olarak okunuyor (kıvrım çizgisi, manşet).
  - Ortalama parlaklık yazılı 157, yazısız 168.
  - En parlak %0,5 yine yaprakta (x 817–1345, y 669–765).
  - Rozet bölgesi değişmedi (ortalama 173, std 9,1).
- **O1 ve G1:** Üç figürün de ayağı bir yüzeyde: geride olan basamakta, ikisi zeminde. Derinlik ve bakış farkı korunuyor.
- **Kare başına çizim (mb=4):** hepsi ≤ 1,2 sn.

  | Plan | Süre |
  |---|---|
  | K | 0,09–0,11 sn |
  | G | 0,24–0,27 sn |
  | O | 0,40–0,51 sn |
