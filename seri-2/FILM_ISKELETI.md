# Odysseia: film sürümünün iskeleti (öneri, 5 Aralık 2026)

Merkezin BRIEF eki (5 Aralık): seri bölüm bölüm üretilir ve üç günde bir yayınlanır, ama konu tek bir 40–50 dakikalık film olarak da ayakta durur. Film, yan yana dikilmiş bölümler değil gerçek bir film olur ve seri bitince yayınlanır (derleme düzeni, `filozoflar/DERLEME.md`). Bu belge filmi baştan, bölümler yazılmadan kurar. Her bölüm sohbeti kendi senaryosunu buna göre işaretler.

## Omurga: bir beddua, beş gerçekleşme
Polyphemos'un Poseidon'a duası (*Od.* 9.528–535): Odysseus eve dönmesin; dönecekse geç dönsün, kötü dönsün, bütün yoldaşlarını yitirmiş, başkasının gemisinde dönsün, evinde dert bulsun.
Film bu dört şartın bir bir gerçekleşmesidir. İzleyici bedduayı 1. perdenin sonunda duyar ve sonraki her perdede bir maddenin kapandığını görür. Kullanıcının okuması ("bedeli yanındakiler öder") omurgaya kendiliğinden oturuyor: "yoldaşlarını yitirmiş" maddesi filmin en uzun kapanan şartıdır.

## Tek kanca
**Kıyıya vuran adam:** bir adam çıplak ve yalnız, tuz içinde bir kıyıya vurur (V.453–VI). "On iki gemiyle yola çıktı (*Od.* 9.159; *İlyada* 2.637). Eve tek başına döndü."
Merak sorusu: **neden yalnız?** Kanca cümleleri ≤ 8 kelime, ilk 30 sn'de ad listesi yok (merkezin açılış tavsiyesi, 13 Aralık; yazımı Kiklop brifinde). Cevabı bir olaylar dizisi; son perdede tamamlanır.
- Kanca ayrıca kaydedilmez: **1. bölümün kancası filmin kancasıdır.** Bölüm 1 de aynı soruyla açılır ve onu Kiklop'ta ilk kez bir olayla cevaplar (beddua). Filmin kredisiz kurulmasının şartı bu. Kiklop brifine öneri olarak yazıldı; K1'de karar verilir.
- Destanda da Odysseus maceralarını Phaiak sarayında kendisi anlatır (IX–XII). Film bu çerçeveyi gizli bir labirent olarak kullanır: kıyıda açılır, Phaiakların gemisiyle ("başkasının gemisi") İthaka'ya varınca kapanır. Anlatıcının kendisi bilinen bir yalancı; bu, kullanıcının "kendi kalemi" eğilimine bir cümlelik göz kırpışı olur. Ana okuma yapılmaz.

## Perdeler
| Perde | Bölüm | Olay çizgisi | Bedduadan kapanan | Perde sonu: sonrakine bağlanan merak |
|---|---|---|---|---|
| I | Kiklop | mağara, altı ölü, "Kimse", kör edilen dev, gemiden haykırılan ad | beddua söylenir | Zeus kurbanı kabul etmez: "gemilerin ve yoldaşlarının yok olmasını düşünüyordu" (9.551–555) |
| geçiş | (2. bölümün ilk cümleleri) | Laistrygonların limanında on bir gemi batar (10.121–132) | "geç" ve "kötü" başlar | tek gemi kaldı |
| II | Ölüler ülkesi | Teiresias kehaneti tekrarlar; Akhilleus'un "ırgat olmayı yeğlerim"i | | Teiresias: Helios'un sığırlarına dokunursanız yoldaşların ölür (11.104–115) |
| III | Sirenler | direğe bağlanan adam, kulağı tıkalı kürekçiler | | Kirke iki tehlike söylemişti; Odysseus birini tayfaya söylemez (12.223–225) |
| IV | Helios'un sığırları | Skylla altı adamı alır; aç tayfa, Eurylokhos'un oylaması, sığırlar, fırtına; Odysseus bir omurgaya tutunur | **"yoldaşlarını yitirmiş"** | yedi yıl Kalypso'nun adasında (tek cümle); ölümsüzlük teklifi bekliyor |
| V | İthaka | Kalypso'nun teklifi reddedilir (5.203–224); Phaiak gemisi ("**başkasının gemisinde**"); Argos; talipler ("**evinde dert**"); Penelope'nin yatak sınavı; katliam ve hizmetçiler (dram ölçüsü); Teiresias: yine gidecek | bedduanın bütün şartları | **son:** Er miti. Odysseus'un ruhu sıradan bir hayat seçer (*Devlet* X 620c–d). Hüküm açık |

Süre: beş bölüm × ~9 dk ≈ 45 dk; kesimlerle ~42 dk.

## Bölüm girişleri filmde nasıl kısalır
Her bölüm senaryosunda ilk 1–4 cümle `"film": "kes"` ya da `"film": "tut"` diye işaretlenir. Bu, `senaryo.json`'a eklenecek alandır; derleme sohbeti kesimi bununla yapar.
- **Tut:** bölümün kancası bir olaysa ve perde açılışı olarak çalışıyorsa (ör. II'nin Laistrygon cümlesi, III'ün direk anı). Perde açılışında olay tutar, özet düşürür.
- **Kes:**
  - kimlik cümleleri ("Odysseus, Truva'dan dönen İthaka kralı");
  - önceki bölümü özetleyen her cümle;
  - bölümün kendi merak sorusu filmin sorusunu tekrar ediyorsa o soru;
  - bölümlerin bitiş ekranı kuyruğu (anlatımsız; bölümlerde çağrı cümlesi yok).
- **Yazım kuralı:** kimlik ve özet cümleleri bölümün başında tek bir blokta toplanır, olay cümlelerinin arasına serpiştirilmez. Tek nefeslik blok, gerçek duraklamada kesilebilir.
- **Bölüm sonu:** her bölümün son olay cümlesi perde sonu merakıdır (tabloda). Bölümlerde "ekranda" ya da abone çağrısı yok (merkez, 14 Aralık); bitiş ekranı son anın içinde açılır, filmde bitiş ekranı görüntüsü kesilir. Kesilecek ayrı bir cümle kalmadığı için birleştirme kolaylaşır.
- **Perde levhası:** 3–4 sn, perde numarası ve bedduanın o perdede kapanan maddesi ("YOLDAŞSIZ"). Levha ≤ 8 sn ve sessizlikte. Bu, ekranda bölüm adlarından daha güçlü bir ip olur.
- **Müzik:** her bölümün müziği kendi tonunda yazılır, ama perde sonlarında ortak bir motif (bedduanın motifi) çalar. Filmde perdeleri bağlayan ses budur. Seri sohbetinin ses kararı; K0'da müzik sahibine not.

## Kurye (merkezin BRIEF eki, 7 Aralık)
Bölümlerde kurye her bitiş ekranında mektubu teslim eder. Filmde bitiş ekranları kesildiği için kurye yalnız bir kez görünür: **filmin son 20 saniyesinde**, Er miti sorusundan sonra. Perde geçişlerinde kurye yok, levha yeter. Teslimi bölüm sohbetleri ayrı plan olarak çizer, böylece filmde tek bir planla kullanılır.

## Takvim ve kredi
- Film, 5. bölümün 48. saat ölçümünden sonra yayınlanır: İthaka 19 Ocak, ölçüm 21 Ocak 18:00, film öneri **22 Ocak 2027 cuma 18:00** (merkez: yayın saati 18:00 kalır, Ocak sonunda yeniden bakılır; `analiz/2026-12-05-yayin-saati.md`). Kesin tarih merkezin.
- **Yeni seslendirme yok:** kanca 1. bölümde kaydedilir, levhalar yazıdır. Ek kredi 0. Kanca bölüm 1'de kullanılmazsa tek cümlelik ek kayıt yaklaşık 300–400 kredi tutar (Kiklop seslendirmesinin içinde).
- İş: kesim, levhalar, ortak müzik motifi, birleşik SRT, kapak, yükleme paketi. Yeni çizim yok; derlemedeki gibi ~1 sohbet.

## Ölçü ve tahmin (4 Ocak verisinden sonra)
- Filozoflar derlemesi (28 Aralık) DR1 ve DR2'yi tutarsa (TV payı bölümlerin ortalamasından yüksek; gösterim başına izlenme en iyi bölümden yüksek) film sürümü kesinleşir.
- Tutmazsa film yine yapılır (maliyeti düşük), ama "derleme değil film" farkı sınanır. Tahmin F1 (merkez yazdı, `analiz/tahminler.md`; Odysseia seçilirse geçerli): Odysseia filminin ortalama izleme yüzdesi Filozoflar derlemesininkinden en az 3 puan yüksek, çünkü tek omurga.

- **Kanca eki (merkez, 15 Aralık):** filmin açılışı Kiklop bölümününkiyle aynı. 0,0–1,0 sn karanlıkta kızgın kazık ucu, sesi kor cızırtısı; 1,0 sn'de "Denizden bir adam çıktı." Kor uç I. perdede mağarada gerçek yerinde döner (döngü kapanışı).
