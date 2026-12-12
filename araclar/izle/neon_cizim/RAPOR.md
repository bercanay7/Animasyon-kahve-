# Neon ile referans analizi ve çizim deneyi (12 Aralık)

Kullanıcının merakı: "Beğendiğimiz işleri buna atsak, sahne sahne analiz edip arkasındaki kodu daha iyi görebilir gibi geliyor. O kodla nasıl bir çizim yapıyor, onu da merak ediyorum."

Deney Sisifos'la yapıldı. Neon (Gemini 4 Neon, Antigravity CLI) üç iş yaptı:
- videoyu izleyip kodunu tahmin etti;
- gerçek kodu okuyup eleştirdi;
- aynı planı sıfırdan çizdi ve 4 tur eleştiriyle düzeltti.

Kredi harcanmadı. Ortak dosyalara (`sisifos/`, `kanal/`, CLAUDE.md) dokunulmadı.

## Özet
| Soru | Cevap |
|---|---|
| Neon videodan planları çıkarabiliyor mu? | **Evet.** 1 sn'den uzun 19 planın 17'sinin sınırı doğru. Kelime bağlarının hepsi ±1 sn içinde doğru (itti, kaydı, titredi, zirveye, gürleyerek, 2. GÜN … 1000. YIL). |
| Arkasındaki kodu görebiliyor mu? | **Kısmen, ~%65.** Katman sırası, paralaks katsayıları ve cue tablosunu doğru tahmin etti. Figürün kazıma tekniğini, iskeletin kurulma yönünü ve adım üretecini kaçırdı. |
| Kendi kodumuza eleştirisi işe yarıyor mu? | **En verimli kısım bu.** Videoda göremediği gerçek bir hatayı koddan buldu: iç kesmelerde tek karelik iki plan harmanı. Karede doğrulandı. İzlerken bulduğu çift pozlamayı da koddaki nedenine bağladı. |
| Çizimi bizimkine göre nasıl? | **Teknik temeli güçlü, figür sanatı geride.** v1'de basış fazında ayak kayması 0,0 px ve belirlenimci, ama figür "masa/örümcek" okunuyordu. 4 tur somut eleştiriyle bizim figüre yakın bir siluete geldi (`kareler/evrim_v1_v5.jpg`). Kaya, ışık ve kamera bizimkine denk. Baş, el ve kol hâlâ bizimkinden kaba. |
| Süre | 75 sn'lik kesit okuması 4 dk. Kod incelemesi 4 dk. İlk çizim 6 dk. Her düzeltme turu 8–11 dk. |

## Adım 1: Sahne sahne analiz

**Malzeme.** 75 sn'lik kesit, 1280×720:
- 0:00–0:36: kanca (master 0:00–0:36).
- 0:36–1:15: ceza bölümü (master 4:07–4:46).

İstem: `istemler/adim1.txt`. Neon'un çıktısı: `neon_ciktilari/adim1_neon.md` (21 plan, iki planın kodlama tarifi, 12 zayıf yan).

**Doğrulama** gerçek çekim listesiyle yapıldı (`SHOTS`, `Wd()` zamanları kesit saatine çevrildi).

### Plan ve kelime isabeti
- **Plan sınırları:** 1 sn'den uzun 19 planın 17'si doğru.
  - 2 yanlış ek kesme: 0:14–0:18 ve 0:36–0:43. İkisi de kesintisiz kamera hareketi (kayayı izleyerek açılma, yukarı kayıp geri inme); Neon onları kesme sandı.
  - 3 kısa parçayı atladı: B01'in ilk 0,3 sn'si, F01'in 1,2 sn'lik kuyruğu (ona "hayalet" dedi), F08'in ilk 0,7 sn'si.
- **Kelime bağları:** ~18 bağın hepsi doğru, 1 kare/sn ölçüsünde ±1 sn.
  - F04'teki dört fiil (dayadı, itti, kaydı, titredi) ve "zirveye"de kameranın açılması doğru.
  - Neon bunu "her fiil bedensel karşılık buluyor, tutmanın nedeni bu" diye okudu.

### Kod tarifinin isabeti
| Neon'un tahmini | Gerçek kod | Sonuç |
|---|---|---|
| Katman sırası: gök → ay → 2 uzak dağ → tepe → toz → figür → kaya → grain/vinyet | aynı (`tartarosBG`, `tartarosHill`, `pushScene`, `post`) | doğru |
| Paralaks: ay 0,15, dağlar 0,3 ve 0,5 | ay 0,15, dağlar 0,3 ve 0,55 | doğru |
| Tepe tek analitik fonksiyon, eğim türevden | `hillY` (smoothstep^0,92), `hillAng` | doğru (formül Gauss tahmini, farklı) |
| 8 tabaka çizgisi | 8 (`k=1..8`, fbm dalgalı) | doğru |
| Kaya: tohumlu 12–14 noktalı organik yol, dönüş = yol/R, ışık dünyaya sabit | 14 nokta, `xr/R`, `light` açısı | doğru |
| Kollar ve bacaklar iki kemikli IK, ayak zemine, el kayaya kilitli | `ik2`, `onR()`, `footPos` | doğru |
| İskelet kalçadan kurulur | **ellerden geriye**: el → omuz → leğen | yanlış |
| Yürüyüş `sin(walkPhase)` | mesafeye bağlı `gait()`: basışta ayak sabit | yanlış (Neon'unki ayak kaydırır) |
| Kamera matrisi translate/scale/translate | `cam()` aynı | doğru |
| Kamera üstel takip (`cam.x += …*dt`) | t'nin saf fonksiyonu (`lerp`/`ramp`) | yanlış (durumlu; paralel render'ı bozar) |
| Kil dokusu önceden üretilir, grain karoları, radyal vinyet | `buildTextures()`: aynı | doğru |
| Kelime zamanlı cue tablosu (Whisper/hizalama) | `timeline.js` + `Wd()` | doğru |
| Alt kare biriktirmeli hareket bulanıklığı | 180° obtüratör, tüm kare 4–14 alt kare | kısmen (Neon nesne bazlı dedi) |
| Figür düz boya + iç çizgi | **iki geçiş: siluet + `destination-out` kazıma** | yanlış |
| Zincir Verlet simülasyonu | 3 noktalı yol + `lerp` | yanlış |

Sayım: 17 tahminin 11'i doğru, 1'i kısmen doğru, 5'i yanlış (~%65). Görünen şeyi iyi tahmin ediyor. Görünmeyen yapıyı (kurulma yönü, kazıma tekniği) ise genel geçer tariflerle dolduruyor, ve bu tariflerin ikisi bizim kuralımızı bozuyor (ayak kayması, durumlu kamera).

### "Zayıf yanlar" isabeti (12 iddia)
| # | İddia | Sonuç |
|---|---|---|
| 9 | 0:37'de çift pozlama | **Doğru.** F01→F02 aynı mekânda 0,4 sn saydam geçiş: iki kaya, iki ay (`kareler/dogrulama_gecis_cift_poz.jpg`). Bizim tavsiyemiz zaten "aynı mekânda kesme". |
| 6 | Başlık kartı donuk | **Doğru.** Saniyede piksellerin %0,6'sı değişiyor. |
| 8 | "mutlu?" cümleden sonra ~2 sn kalıyor, 1942 anlatımda yok | **Doğru.** |
| 2, 3, 7, 10 | I. pano tek başına, geniş planda figür-tepe kontrastı düşük, tanrılar katı, ayaklar siyah tepeye karışıyor | Kısmen doğru ya da zevk meselesi; makul. |
| 4 | Kaya figürün içinden geçiyor | Bilinçli bir hareket (figür yere kapanır, kaya sırtından seker). Ama 1 kare/sn'de "içinden geçme" okunması kendi başına bir bulgu. |
| 5 | İniş ve yeniden başlama planları tekrar | Doğru, ama döngü fikri gereği bilinçli. |
| 11 | Tepede figür ~3 sn aynı pozda | Kısmen doğru: doğrulduktan sonra yalnız nefes. |
| 1 | 0:02–0:03 donuk | **Yanlış.** Kamera yaklaşıyor, saniyede piksellerin %4–5'i değişiyor. |
| 12 | 1:13 çift kaya | **Yanlış.** 30 kare/sn taramada yok; 1 kare/sn örneklemede iki konumu birleştirmiş. |

3 kesin doğru, 7 kısmen doğru ya da makul, 2 yanlış.

### Gerçek kodu görünce: Neon'un kod incelemesi
Neon'a kodun özeti (`istemler/geri1_kod_ozeti.md`) ve altı dosya verildi. Çıktı: `neon_ciktilari/geri1_neon.md`.

Kendi tahminiyle gerçek kod arasındaki beş farkta gerçek kodu üstün buldu, gerekçesiyle:
- mesafeye bağlı adım;
- t'nin saf fonksiyonu olan kamera;
- `destination-out` kazıma;
- tüm kare obtüratör;
- ellerden kurulan iskelet.

Bulguları ve doğrulama sonucu:
| Bulgu | Doğrulama |
|---|---|
| **F06/F07 iç kesmeleri tek `shot()` içinde:** hareket bulanıklığının alt kareleri kesmeyi aşıyor, kesme karesinde iki plan harmanlanıyor | **Doğru, karede görüldü:** 4:40.93'te "3. GÜN" + "100. YIL", iki ay, iki kaya (`kareler/dogrulama_ic_kesme_harman.jpg`). Videoyu izlerken görmemişti; koddan buldu. |
| F02/F03 aynı mekânda `fade` | Doğru (yukarıdaki #9'un nedeni). |
| A03'te `dustBurst(ctx, t, t-1, …, Math.floor(t))`: toz donuk, saniyede bir yeni şekle sıçrıyor | Kodla doğru (`u` hep 1). Görünürlüğü düşük (6 parçacık, %29 saydamlık). |
| `pushScene` basış ayağında mikro kayma (leğen titreşimi ayağa geçiyor) | Mekanizma doğru, etkisi yok denecek kadar küçük: A03'te en çok 0,12 px/kare (dünya), oynar ama birikmez. |
| `inv(a,b,x)` a = b iken NaN | Kısmen doğru: yalnız x = a anında NaN, öbür anlarda 0/1'e kısılıyor. |
| F07 döngü sarmasında çift kaya | 30 kare/sn taramada görülmedi. |
| `Wd()` her çağrıda tam tarama, statik tepe her alt karede yeniden | Kodla doğru (performans). Ölçülmedi. |

Somut 6 önerisi `neon_ciktilari/geri1_neon.md` sonunda. Sisifos yayında olduğu için hiçbiri uygulanmadı. Motor yeniden kullanılırsa geçerli olanlar aşağıda.

## Adım 2: Neon çiziyor
**Plan:** A03, geniş plan, kayayı yokuş yukarı iten Sisifos (master 7,8–14,4 sn).

**Neon'a verilenler:**
- yalnız videodan 8 referans kare;
- 6 satırlık üslup notu (`istemler/adim2.txt`);
- teknik sözleşme: tek dosya, `renderFrame(t)`, `Math.random` yok, `?render=1` ile döngü yok, 9 sn, 6. sn'de zorlanma anı.

**Kod verilmedi.** Neon her sürümü tek HTML olarak yazdı. Sürümler Playwright'la çizildi (`araclar/cizdir.js`); her sürümde aynı t'nin aynı pikseli verdiği (belirlenimcilik) sınandı.

Ayak kayması ölçüldü (`araclar/ayak_kaymasi.js`): sahneye bir hata ayıklama satırı eklenir; basış fazında IK'nın çizdiği bilek konumu kareler arasında karşılaştırılır.

**v1:** 1617 satır, kare başı 45 ms, belirlenimci, hata yok. Basışta ayak kayması **0,0 px**, IK her karede hedefe ulaşıyor.
- Adım üreteci tepe eğrisinin yay uzunluğuna göre kurulmuş, basış oranı %62, kaya dönüşü yol/R.
- Kendi Adım 1 tarifindeki sinüs yürüyüşünü kullanmadı: sözleşmede "ayak kaymamalı" yazınca doğru yapıyı seçti.
- Görsel olarak zayıf: sırt yatay "masa", uzuvlar ince ve eklemleri halkalı (örümcek/robot), etek arkaya sivri üçgen, kaya iki yuvarlak leke ve yay taramayla **surat gibi** okunuyordu (simge riski).

## Adım 3: Geri bildirim döngüsü (4 tur)
Her turda Neon'a dört şey verildi:
- bizim plan ile onun sahnesi yan yana bir mp4'te;
- yakın kırpımlar;
- benim ölçüme dayalı eleştirim;
- kendi önceki kodu.

Önce kendini eleştirdi, sonra kodu düzeltti. Turların istem ve çıktıları: `istemler/tur1–4.txt`, `neon_ciktilari/tur1–4_neon.md`.

| Tur | Eleştiri | Neon'un düzeltmesi | Sonuç |
|---|---|---|---|
| 1 → v2 | masa gövde, çöp uzuv, sivri etek, kaya suratı, 6. sn görünmüyor, figür karanlıkta | organik gövde yolu, kalınlık profilli kaslı uzuvlar, saran tunik, düzensiz leke + düz tarama, 6. sn'de 8,5 px geri kayma + baş düşmesi + sarsıntı, kenar ışığı | büyük ilerleme; yeni sorun: tüm figürü saran turuncu kontur ("çıkartma" gibi), aşırı çömelme |
| 2 → v3 | tam kontur, çömelme, kaya çok büyük | kontur yerine örtüşmede kil renkli kazıma boşluğu, ışık yalnız ay tarafında, arka bacak düz itiş bacağı, kaya %17 küçük | siluet bizimkine yaklaştı; kollar düz çubuk, kaya yumurta |
| 3 → v4 | düz kollar, yumurta kaya, zayıf kamera | dirsekler bükük ve omuz kayada, 10 köşeli taş, son 3 sn'de belirgin yaklaşma | iyi; baş "kaplan desenli kask", kalça arkası şiş |
| 4 → v5 | baş okunmuyor, kalça şiş | koyu baş silueti + 4 saç çizgisi + küçük sıcak göz, burun-sakal profili, eller çene altında, kalça küçük | **en iyi sürüm**: `sahne_neon_en_iyi.html` |

- **Her turda:** belirlenimcilik korundu, ayak kayması 0,0 px kaldı, hata çıkmadı, kare başı ~44 ms.
- **Eleştirinin uygulanması:** Neon her turda maddelerin hepsini uyguladı. Ama bir düzeltme bazen yeni bir sorun getirdi: tur 1'deki kenar ışığı tam kontura dönüştü, kalçayı indirmek aşırı çömelme yaptı. Bu, CLAUDE.md'deki "düzeltme yeni simge üretebilir" dersinin aynısı.
- **Neden 4 turda durdu:** üst sınır 4'tü. v4 → v5'te iyileşme sürüyordu ama artık ayrıntıdaydı (baş, kalça).

### Yan yana
- `kareler/yanyana_v1.jpg` … `yanyana_v5.jpg`: üstte tam kare (4. sn), altta figür yakın planı; solda bizim A03, sağda Neon.
- `kareler/evrim_v1_v5.jpg`: beş sürüm, 4. ve 9. saniye.

**Neon v5'in bizimkine göre durumu:**
- **Bizimki daha iyi:**
  - baş ve sakal profili daha net;
  - el kayaya daha doğal oturuyor;
  - kaya daha düzensiz ve taş gibi;
  - kazıma çizgileri daha ince ve vazo resmine sadık.
- **Neon'unki daha iyi:**
  - kamera daha canlı: sürekli yaklaşma, son 3 sn'de belirgin itiş (bizim A03 6,6 sn boyunca yalnız %15 yaklaşıyor);
  - 6. sn'deki zorlanma anı okunuyor (bizim A03'te zorlanma kırılması yok, bilinçli olarak F04'e bırakılmış);
  - figürün sırt ve ay tarafında ince sıcak kenar ışığı var; geniş planda bacaklar tepeden ayrılıyor.
- **Eşit:** belirlenimcilik, ayak kilidi, gök/ay/dağ/tepe katmanları.

Neon'un kendi karşılaştırması da (her turun "ADIM A"sı) aynı yönde: figür, poz ve kayada bizimkini üstün buldu, kamera ve zorlanma anında kendini.

## Bunu üretimde nasıl kullanırız (öneriler)
1. **Kendi render'ımızı kodla birlikte okutmak, en verimli kullanım.**
   - Render kapısında Neon'a iki şey verilir: videonun ilgili kesiti ve o planların act dosyası (+ `film.js`).
   - Sorulacak soru: "izlerken gördüğün kusurun koddaki nedeni ne, kodda gördüğün ama videoda henüz görünmeyen kusur var mı".
   - Bu deneyde tek turda iki gerçek hata çıktı (aynı mekânda saydam geçiş, iç kesme harmanı). Biri videoda hiç görülmemişti.
   - Maliyet: 4 dk, kredi yok. Bulgular iddiadır, karede doğrulanır.
2. **Referans videodan plan tablosu çıkarmak.**
   - Beğenilen bir işin (TED-Ed ya da kendi en iyi videomuz) 60–90 sn'lik kesiti izletilir.
   - Çıktı: plan sınırları, ölçek, katmanlar, kamera, kelime bağları ve "neden tutuyor" sütunu. Plan ve kelime isabeti yüksek (17/19, hepsi).
   - Bu tablo yeni videonun plan listesine kalıp olarak alınabilir.
   - Kod tarifi (~%65 doğru) ilham olarak okunur, kopyalanmaz. İki tarifi bizim kurallarımızı bozuyordu (sinüs yürüyüşü ayak kaydırır, üstel kamera paralel render'ı bozar).
   - Telifli referansın kesiti depoya girmez; yalnız Neon'un yazılı tablosu girer.
3. **Yeni üslup ya da hareket için hızlı prototip ("üslup kapısı").**
   - Neon'a referans kareler + üslup notu + bizim sözleşme verilir (`istemler/adim2.txt`'deki teknik sözleşme bloğu aynen kullanılabilir).
   - 6 dk'da çalışan, belirlenimci, ayağı kaymayan tek dosya sahne gelir. 2–3 tur ölçümlü eleştiriyle bizim motorun yanına konacak kaliteye çıkıyor.
   - Motor yazmak en pahalı aşama; bu yol üslup kapısını ucuzlatır.
   - Üretim kodu yine kendi motorumuz olur, çünkü Neon her seferinde sıfırdan yazıyor, bizim `figure.js` rig'ini kullanmıyor.
4. **Eleştiriyi ölçüme bağlamak.**
   - Neon somut ve ölçülebilir maddeleri iyi uyguluyor ("sırt 30–40°", "kaya %15–20 küçük", "figür son karede ekranın %20–25'i").
   - Her turda ölçülecekler: ayak kayması (`araclar/ayak_kaymasi.js`), belirlenimcilik ve kare süresi (`araclar/cizdir.js`), kare farkıyla donukluk.
   - Düzeltme yeni sorun getirebildiği için her tur tam kareye yeniden bakılır (simge taraması dahil: v1'in kayası surat okunuyordu).
5. **Sisifos motoru yeniden kullanılırsa (merkezin kararı, ortak dosya):**
   - iç kesmeler ayrı `shot()`'a bölünür (alt kare harmanı biter);
   - aynı mekândaki F01→F02 ve F02→F03 geçişleri kesmeye çevrilir;
   - A03'teki toz düzeltilir;
   - başlık kartına hafif kamera yaklaşması eklenir.

   Bunlar `kanal/TEKNIK.md`'ye ders olarak yazılmaya aday. İç kesme harmanı her `film.js` motorunda olabilir: Lale'nin `film.js`'inde de bir plan içinde `if (t < …)` ile kesme yapılan yerler aranmalı.

## Dosyalar
- `sahne_neon_en_iyi.html`: Neon v5. Tarayıcıda açılınca oynar; `?render=1` ile `renderFrame(t)`.
- `kareler/`: yan yana karşılaştırmalar (v1–v5), sürümlerin evrimi, iki doğrulama karesi.
- `istemler/`: Neon'a verilen bütün istemler ve kod özeti.
- `neon_ciktilari/`: Neon'un ham cevapları. İçlerindeki `file:///tmp/...` bağlantıları çalışma klasörünü gösterir, artık yok.
- `araclar/cizdir.js`: Neon sahnesini kare kare PNG'ye çizer ve belirlenimciliği sınar.
- `araclar/ayak_kaymasi.js`: basış fazında ayak kaymasını ölçer.
- Depoda olmayanlar:
  - kesit videosu ve mp4'ler (`.gitignore`);
  - Sisifos ve Orfeus videoları kullanıcının yüklemesi olarak kaldı;
  - Orfeus karşılaştırması yapılmadı: Sisifos tek başına üç adımı doldurdu, süre ona harcandı.
