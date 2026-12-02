# SAHİP-1 raporu: A–C (kanca, soru soran adam, mahkeme), P001–P033

2 Aralık 2026. Bulgular iddiadır; yönetmen karede doğrular. Commit yok.

## Çizilen planlar (33/33; yer tutucu kalmadı)
| Dosya | Planlar | Not |
|---|---|---|
| `s1/akademi.js` | P022 | + SAHİP-1 ortak yardımcıları `window.S1` (s1 dosyalarının ilki olduğu için burada) |
| `s1/david.js` | P001, P002 | `sceneE` mantığı, film çekimlerine bölündü; doku yok (`post: {tex: 0}`), künye P001'de |
| `s1/platon.js` | P003, P005 | `dScene`'in kırmızı figür hâli; yazma zamanlaması A03/A04 sözcüklerine bağlı (sok.js'teki `dWrite` F02'ye bağlı olduğu için kendi sürümüm). P003: Phaidon 59b, ΠΛΑΤΩΝ ΔΕ ΟΙΜΑΙ ΗΣΘΕΝΕΙ ikinci "Platon"dan "sanırım"ın sonuna. P005: Phaidon'un açılışı 57a (ΑΥΤΟΣ Ω ΦΑΙΔΩΝ ΠΑΡΕΓΕΝΟΥ ΣΩΚΡΑΤΕΙ…: "o gün orada mıydın?"), 'eliyle'de satır biter |
| `s1/hucre.js` | P004 | Sokrates yakın, boş eller 'kitap'ta açılır; pencere yalnız dikey çubuk |
| `s1/atina.js` | P006, P015, P017, P029 | hapishane (`prison`), Akropolis, yanan pencere (işaretli canlandırma: yazan siluet); uzun sur sökülür + Otuzlar yarım halka; Pnyx + görevli kapıda; üç kent kapısı yakından uzağa kapanır |
| `s1/carsi.js` | P007–P014, P016 | stoa, tezgâh, dağınık kalabalık; komutan (kalkan önde yere dayalı, miğfer yerde); İskit atlı okçular friz (at motorda yoktu, `horse()` yazıldı; İskit başlığı); tiyatro önünde mangal; Tholos (yuvarlak, alçak kiremit dam) |
| `s1/ev.js` | P025 | Ksanthippe + üç oğul; 'getirmedi'de plan içinde kesme: mahkemede kürsüde yalnız Sokrates |
| `s1/mahkeme.js` | P018–P021, P023, P024, P026–P028, P030–P033 | ~240 yargıç (önbellekli figür), kürsü, oy kapları ve taşlar; P018 yazısı "MÖ 399" (etiket, y 140) |

Bütün eylemler planlar.json çapalarına (`S1.ev` = `PE`) ve sözcüklere (`Wd`) bağlı; sabit saniye yok. planlar.md'deki 5 sn listesindeki planlarıma sözcüklü ara eylemler eklendi (en uzun eylemsiz aralık hesapla ≤ 3,6 sn):
P002 'anlatan' kayma, 'değildi' varış, 'ama' itme · P008 'komutana', 'emin' · P013 'soru' (işaret parmağı göğüs hizasında), 'Bunlardan' Platon öne · P014 'tiyatronun' kamera iner, 'dinledi', 'yazdığı' · P016 'çağırdı', 'idam' ışık soğur · P017 'devrildi/demokrasi' ufuk ağarır + kalabalık belirir, 'birkaç' kamera kapıya · P029 'Sürgünü' yürür, 'Önermedi' durur, 'Gittiğim' kapı ışıkları, 'gençler' · P031 'para', 'arkadaşları' · P033 'öldürerek', 'Sizden'.
Her plan ilk kareden hareketli (yavaş kamera + nefes/idle + kandil/alev titremesi, kalabalıkta hafif kıpırtı).

## Ortak yardımcılar (`window.S1`, akademi.js) — yalnız SAHİP-1 kullanır
- `S1.F / S1.seat / S1.seatH`: ayakta (taban zemine) ve oturan figür (kucakta himation); `S1.man/youth/woman` görünüm çeşitleri; `S1.STF` kırmızı figür kadın stili (motor fem dalı teni `sty.white` ile boyuyor; kil yapıldı).
- `S1.arm`: **merkez notu 2 için tek konturlu yakın plan kolu**: motorun parçalı kolunun üstüne aynı profillerle %7 geniş, önce birleşik mürekkep çizgi sonra dolgu (iç dikiş yok, eklem yuvarlağı görünmez), el ve tek dirsek kıvrımı. P004, P005, P008 (kalkan eli), P009, P026'da.
- `S1.walk`: `walkScene` (lib/vazo/walk.js) `noCam`, düz zemin, x = x0 + yön·d (ayak kaymaz), `stand` ile durma; `tint` ile katmanda gölgelenir.
- `S1.spr / S1.stamp / S1.crowdSeats / S1.crowdFig`: kalabalık önbelleği (figür bir kez çizilir, basılır). Ölçek ve yakınlık basamaklı (önbellek şişmesin).
- `S1.stoa, stall, brazier, roll, terraces, shaft, floor`.
- mahkeme.js `S1.court`, `S1.bema` (ev.js'teki kesme kullanır).

## Kare süreleri (mb=4, 1920×1080, kare.js'in yazdığı süre)
- Sıcak (önbellek dolu): 0,14–0,85 sn; çoğu 0,2–0,6. En ağır: P019 0,83 (7 gerçek oturan figür), P033 0,6–0,7, P007/P012/P013 0,55–0,7 (yürüyenler + kalabalık).
- **Soğuk ilk kare** kalabalık planlarında 1,2 sn'yi aşıyor: P018 1,6, P020 2,1, P023 2,1, P024 1,24, P033 1,7 (sprite önbelleği o işçide ilk kez doluyor; aynı plandaki sonraki kareler 0,32–0,44). Render'da işçi başına plan başına bir kez. Hedef ≤ 1,2 sn **sıcak karede tutuyor**, soğuk ilk karede tutmuyor.

## Simge taraması (her plandan 0,15 / 0,55 / 0,92 kareleri, tam boy; yakalanan ve düzeltilen)
| Bulgu | Plan | Düzeltme |
|---|---|---|
| Seyirciler kolları öne-yukarı açık, havadaki figüre bakıyor: **dua/tapınma** | P022 | eller göğüs hizasında el çırpma, bakış düz, taş sıraya oturtuldu |
| Bacakları kadraj dışında oturan seyirciler **diz çökmüş** okunuyordu | P022 | önde taş sıra kenarı (bacaklar sıranın arkasında) |
| Karşılıklı seyirci çiftleri elleri değiyor (el sıkışma / burun buruna) | P022 | iki grup da sahneye döndü, aralar açıldı |
| Sepetteki figürün bacakları sepetin altından sarkıyor | P022 | bacaklar kıvrık, sepet derinleştirildi (ayak ucu dipte hâlâ görünür olabilir) |
| Kurul figürleri havada (sıra yok), kollar öne uzanık | P015 | yay şeklinde üç taş basamak, figürler basamak kenarına oturtuldu; kalabalık kol pozlarından öne uzanan kol çıkarıldı |
| Pnyx kalabalığı tek çizgide eşit aralıklı: **kuyruk/saf** | P017 | iki derinlik, düzensiz aralık |
| Görevlinin kolu kapıya düz uzanık, el omuz hizasında (**selam**) ve beklerken kalkık el | P017 | bekleyişte kollar aşağıda; varışta çağrıyı bel hizasında tutar |
| Fısıldaşanların elleri arada değiyor (alışveriş/el sıkışma) | P012 | fısıldayanın eli ağzında, dinleyenin kolları aşağıda |
| Tholos önündeki dört kişi eşit aralıkta aynı yöne: **sıra** | P016 | derinlik, ölçek ve aralık karıştırıldı |
| Tholos üçgen alınlıkla tapınak okunuyordu; kubbe yapılsa türbe okunabilirdi | P016 | alçak kiremit konik dam + kavisli basamak/arşitrav (yuvarlaklık), kubbe yok |
| At kafası kaplumbağa/deve okunuyordu | P010 | baş, kulak, yele, dizgin yeniden; bacaklar uzatıldı |
| Yargıçlardan çoğunun yumruğu çenede: küçük boyda **kalkık yumruk** | tüm mahkeme | o poz kaldırıldı (kollar aşağıda / dizde / kucakta) |
| Ön plandaki gençler aynı yöne, başlar önde, aynı hizada: **eğilen dizi** | P033 | boy/derinlik/yön karıştırıldı, en sağdaki ters yöne; başlar yalnız hafif önde |
| İki genç yüz yüze yakın (burun buruna) | P033 | yönler düzeltildi |
| P030'da Delfi tapınağı ve ışığı arka planın altında kalıyordu (görünmüyordu) | P030 | çizim sırası düzeltildi; ışık sağ üstte, başın uzağında (hale değil) |

Taranıp temiz bulunanlar: hale (hiçbir başın arkasında ışık/halka yok; P027'de ışık şeridi kürsünün solunda zemine düşüyor, P030'da tapınak ışığı karşı köşede), haç (pencere demirleri yalnız dikey; kapı kanatlarında yatay çubuk yok), darağacı (P022 ipleri kıvrımlı, kadrajın üstünden iner, vinç yok; P029 kapıları iki kuleli düz lento), kan (kırmızı leke yok; düşen ok kimseye saplanmıyor), mezar taşı dizisi yok (damlar düz), Meryem ikonası (P025: en küçük oğul kucakta değil, annesinin yanında; başın çevresinde yuvarlak motif yok), çıplaklık (bütün figürler khiton/himation; oturanlarda kucak örtüsü), symposion (kâse yok bu sette), sorgu odası (masa + karşılıklı iki figür + tepe ışığı yok; P008 masasız).
Kalkan (P008) önden görünen yuvarlak disk ama başın değil kalçanın hizasında, armasız.

## Açık sorunlar
1. **David (P001–P002):** P001 ayrıntıda (z 4,2–4,7) görsel 2400 px kaynaktan ~3,5 kat büyüyor, hafif yumuşak. Sonda Sokrates'in göğsünün kenarı kadrajın sağ ucunda kalıyor; P002 "geniş" olduğu için başta tablonun sol üçte ikisi (Sokrates'in çıplak gövdesi dahil) görünüyor, sonra yaşlı adama kayıyor. Kırpma kararı yönetmenin (KILAVUZ: klasik eser, kırp).
2. **Kalabalık mahkeme planları birbirine benziyor** (P018, P020, P021, P023, P024, P026, P027, P031, P033 aynı sıralar). Ölçek ve kadraj değişiyor ama arka plan aynı; kurgu özetinde tekdüze görünebilir.
3. **Soğuk ilk kare > 1,2 sn** (yukarıda). Render işçisinde plan başına bir kez.
4. **P028 "otuz taş" öbeği** iki kap arasında havada yay çiziyor; "öbür tarafa düşse" fikri soyut okunabilir. Kör okumada bakılmalı.
5. **Platon P013/P020/P033'te küçük ve kalabalığa karışıyor**; P020'de hafif ışık, P033'te kamera itişi var, yine de yüzü küçük. "Yüzü ilk kez" (P013) geniş planda zayıf okunuyor.
6. **İskit atlıları (P010)** profil motoruyla geriye dönük baş (`headBack`) + bükük çekme kolu; gövde dönmüyor. Yay ve kiriş el ile çizildi; okunuyor ama vazodaki "Part atışı" kadar zarif değil.
7. Mahkemede yargıçların "kalabalık susar" anı (P018) yalnız kıpırtının sönmesi ve dönük olanların kürsüye dönmesiyle veriliyor; ses yok, görsel etki küçük.
8. P022'de sepet dibinden ayak ucu bazı karelerde görünebilir.
9. Seyirci/ yargıç/ öğrenci figürlerinin hepsi motorun aynı gövdesi; yüz çeşitliliği sakal/saç ile sınırlı.

## Motordan / ortak dosyalardan istekler
1. **`S1.arm`'ı motora alın** (ya da `figure()`'a `f.armOneContour`): yakın planda tek konturlu kol bütün sahipler için gerekli (merkez notu 2). Şu an üstüne ikinci kol çiziliyor (ek maliyet ~0,03 sn).
2. **At (horse)** ve **İskit başlığı** motorda yok; `carsi.js`'teki `horse()` / `capExtra` ortak dosyaya taşınabilir (SAHİP-3'ün işine yaramaz, ama ileride).
3. **`sceneD`/`dWrite` sözcük çapaları parametreli olsun** (F02 sabit). P003/P005 için `dScroll`'un satır listesi alan hâlini kendim yazdım (`platon.js scroll`). Ortak `dScroll(G, Wm, prog, W2, s, lines = D_LINES)` olursa kopya kalkar.
4. **`sceneE`, `sceneA`, `sceneD` `ZAMAN.planId`'e bağlı; filmde `ZAMAN` tanımlı değil** (film.js çekim sistemi `st` veriyor). Doğrudan çağrılırsa ReferenceError verir. Ben kopyalayıp `st`'ye bağladım; SAHİP-3 de aynı sorunla karşılaşacak.
5. `walkScene`'e `tint` / katman seçeneği (ben `S1.walk` içinde katmanla yaptım).
6. Kalabalık önbelleği (`S1.spr`) ortak olursa SAHİP-2/3 (öğrenciler, Akademi) aynı yöntemi kullanabilir.
7. Paylaşılan scratchpad: başka bir sahip `scratchpad/sheet.py`'yi değiştirdi; kendi araçlarımı `scratchpad/sahip1/` altına taşıdım. Sahiplere ayrı alt klasör kuralı önerilir.

## Dosyalar
- Kod: `filozoflar/sokrates/lib/sahne/s1/*.js` (8 dosya, ~1200 satır).
- Kurgu özeti: `scratchpad/sahip1/oz1/genel.jpg` (33 plan, 8 sütun), `sayfa01.jpg`, `sayfa02.jpg` (kopya; asıl çıktı `scratchpad/oz1/`).
- Tarama kareleri: `scratchpad/s1/P0xx_{0.15,0.55,0.92}.jpg`; tarama sayfaları `scratchpad/sahip1/tarama_1..5.jpg`; süreler `scratchpad/sahip1/sureler.txt`.

## Tur 2 (yönetmenin notları, 2 Aralık)
Tur 1 dosya yolları değişti: bütün kareler, tarama ve kurgu özeti artık yalnız `scratchpad/sahip1/` altında (`k/`, `oz1/`); `scratchpad/s1/` ve `scratchpad/oz1/` silindi.

| # | Not | Yapılan |
|---|---|---|
| 1 | P022: göğüs önünde birleşik avuçlar dua okunuyor | Birleşik avuç pozu tamamen kalktı. Altı seyirci altı ayrı pozda: başını geriye atıp elleri dizinde gülen (iki kişi, biri yanındakine sırtı dönük), yanındakine dönmüş (aralık ≈ 300 px), sepetteki adamı **işaret parmağıyla gösterip gülen** (kol bükük), eli karnında öne gülen, 'saçma'da elini dizine vuran. "Tek el havada" denendi: açık avuç yüzün yanında kalınca tam boy karede **yemin/selam** okundu; yerine işaret eden bükük kol kondu. |
| 2 | Mahkeme planları birbirine benziyor | **P018** yüksek açı: kürsü ortada, çevresinde tepeden görülen 8 yarım halka tahta sıra (elips yaylar), ~300 yargıç kürsüye döner. **P020** alçak açı: kürsünün taş kenarı sol altta, ön sıra büyük ve kesik, üst sıralar küçülerek yükselir; ön sıra ortadan dışa bakar (yüz yüze gelmez). **P024** önde 5 yargıcın başı ve omzu (biri avucunda oy taşı tutar, 'merhamet'ten sonra bir yargıç başını çevirir); sanık ve çocukları başların arasından, arkada küçük. **P027** aynı. **P031** kalabalık yerine iki kefilin yakın grubu (s 7,2): Kriton 'para'da elini kucağındaki keseye koyar, iki kefil sırayla kalkar. **P033** arkada küçük Sokrates kürsüde; önde gençlerin başları büyük ve flu (katmanda `blur`), 'sert'te netlik Platon'a geçer ve kamera ona iter. |
| 2 | Platon kalabalıkta seçilsin | `S1.PLA` = LK_PLA + **soluk krem himation `#D6C3A0`**; SAHİP-1'deki bütün Platon planlarında (P003, P005, P006, P013, P014, P020, P031, P033) aynı. Kalabalık planlarında yüzüne kürsünün tarafından yumuşak ışık (`S1.faceLight`, yalnız figürün üstünde; başın arkasında ışık yok). `S1.walk`'a `light` seçeneği eklendi (P013). |
| 3 | P028: havada yay çizen taş öbeği soyut | Kaplar yan yana; soldaki kap kenarına kadar dolar (yoğun taş yığını). 'otuz'da yığının tepesinden otuz taşlık öbek kabın öbür kaba bakan dudağına kayar, orada sallanır, 'aklanacaktı'nın sonunda yığına geri yuvarlanır. Kamera yakınlaştı. |
| 4 | P006: penceredeki siluet çömelmiş/zıplıyor gibi | Pencere büyüdü (84×66). Taburede dik oturan profil; rulo dizlerinde iki elle tutulur (açık renk yaprak, iki koyu sarılı uç), eli satır boyunca kıpırdar. |

### Tur 2 taraması (düzeltilen her plan tam boyda yeniden bakıldı)
- P022: birleşik avuç yok; açık avuç yüz yanında 'selam/yemin' okundu, işaret eden kola çevrildi. Seyirciler arasında yüz yüze yakınlık yok.
- P018: yaylar ve oturan yargıçlar halka, kuyruk ya da saf okunmuyor (oturan, dik, kürsüye dönük). Kürsü tepeden yuvarlak açık taş disk: ayağın altında, başın çevresinde değil.
- P020: ilk denemede ön sıranın ortasında iki yargıç diz dize yüz yüzeydi; orta boşaltıldı, ön sıra dışa döndü.
- P024: oy taşını tutan el ilk denemede yumruktu (göğüs önünde **kalkık yumruk**); avuç yukarı açıldı, taş avuçta.
- P031, P033, P028, P006, P013, P003, P005, P014: yeni simge yok. P033'te ön plan baş dizisi yön ve boyca karışık, eğilen dizi yok.

### Tur 2 açık sorunları
1. **Platon'un krem himationu süreklilik sorusu:** kapı D'de ve SAHİP-3'ün P082'sinde (F01, kırmızı figür) Platon koyu himationlu (`LK_PLA`). P003/P005'te krem, P082'de koyu olursa aynı kişi iki farklı giysiyle görünür. Ya `LK_PLA.himCol` ortakta kreme çekilir ya da SAHİP-3 de `S1.PLA` kullanır. Karar sizin.
2. P003 ve P005'te krem himation büyük açık alan oluşturuyor; "tek sıcak nesne" kuralını bozmuyor (krem soğuk ve sönük) ama Platon'un ilk görünüşü daha parlak.
3. Kare süreleri (mb=4, ölçülen): sıcak kare P018 0,38, P024 0,92, P020 1,04, P033 1,02–1,06 sn (bulanıklık dörtte bir çözünürlükte yapıldı; tam boy `blur` 1,36 sn'ydi). Hepsi ≤ 1,2. Soğuk ilk kare (önbellek doluyor) 1,6–2,7 sn; render'da işçi başına plan başına bir kez.
4. P018'de kadrajın alt üçte biri boş zemin (tepeden yalnızlık için bilerek); isterseniz kamera aşağı alınır.
