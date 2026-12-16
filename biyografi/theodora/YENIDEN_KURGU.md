# Theodora: yeniden kurgu (merkezin kararı, 16 Aralık 2026)

**Karar:** film yeniden dizilir ve bir kez, toplu yeniden render edilir. Eski teslim (15 Aralık, Banana açılışlı) yedek kalır; yeni kurgu kapıları geçemezse o yayımlanır. Yayın 4 Ocak 18:00, değişmez.

**Neden (kullanıcı, 16 Aralık: "sadece animasyon olarak düşünme; hook ya da temel kurgu baştan ayarlanmalı olabilir"; "yeni öğrendiklerimizle bir şeyler yapalım"):**
- Kanca 0:26'da bitiyor; 0:26–3:05 geri sarma (çocukluk, sahne, amca, evlilik yasası). 532'ye 3:05'te dönülüyor, kapağın vaadi ("KAÇIŞ / HAZIRDI") 5:07'de.
- Üç bulgumuza aykırı: hikâye en geç ~0:45; tanıtım ve ad listesi ilk üç dakikada en pahalı kayıp; kancadan sonra geri sarılmaz (`analiz/2026-12-16-dis-kaynaklar-kurgu/`).
- Studio (16 Aralık): 7 dakikalık videoda izleme bizde 2:50, popülerde 3:40 (`analiz/2026-12-16-studio-oneri-unsurlari.md`). Kayıp erken pencerede.

## Yeni sıra (taslak; ses kapısında kesinleşir)
1. **Kanca:** A01–A09 (aynen).
2. **İsyan:** E01–E04, **B05** (takımlar; "Biri Mavi, biri Yeşil"den hemen sonra), E05–E14.
3. **Hypatios:** F01–F08.
4. **Konsey:** G01–G03 ("Ve bir kadın söz alıyor.").
5. **Geri dönüş, "bu kadın kim?" cevabı (hedef ≤ 60 sn):** B01, B02, B03, B06, B07, B08, B09, C01, C02, C03, C07, D05, D06, D07, D09, D10.
6. **Söz ve sonrası:** G04–G12, H, I, J, K, L (aynen).

**Çıkanlar:** B04, B10, C04–C06, D01–D04, D08 (≈ 1:10–1:30 kısalma).

## Sınanacak düğümler (sert eleştiri; ses kapısında tek tek dinlenir)
- **Jüstinyen adı** ilk kez E12'de geçiyor, tanıtımı (C07) artık sonra. Çözüm adayı: E12'de ekran etiketi "JÜSTİNYEN · imparator" (y < 880).
- **Prokopios** F06'da tanıtımdan (B09) önce geçiyor. Çözüm adayı: F06'da ekran etiketi "Prokopios · tarihçi, çağdaşı"; olmuyorsa B09 kancadan hemen sonraya denenir.
- **C07 "Ve orada…"**: C06 çıkınca "orada" sahne dünyasına bağlanıyor; kulağa yanlışsa C07 çıkar, D05 tek başına taşır (o zaman D06'daki "amcanın karısı" da çıkar; D07'nin "iki engel"i sorun olur → D05 + D09 + D10 ile kısa sürüm).
- **Geri dönüş doruğu kesiyor mu?** G03'ten sonra 60 sn'yi aşarsa kısaltılır: B02, B07, C03 ilk gidecekler.
- **Göndermeler:** L02 "Kumda oturan kız kaldı", J03 "Kumdaki üç kız", D10 "Kumda oturan kız artık imparatoriçe" yeni sırada B01'den sonra geliyor; J02–J03, C04 olmadan duruyor mu?
- **Yeni cümle gerekiyorsa** (köprü): kullanıcı "ses için kredi harcanabilir" dedi (16 Aralık); yine de karakter × çekim hesabı ve çağrıdan hemen önce açık onay (esnemez). Hedef: yeni cümlesiz çözmek.
- Kesme yerlerinde Emrullah'ın tonlaması (cümle sonu inişi/çıkışı) yan yana dinlenir.

## Harmandan eklenen (16 Aralık, `analiz/2026-12-16-harman.md`)
- **Kancada ikinci soru (Sisifos'un yaptığı):** J–K perdesi kancada söz verilmemiş. Ses kapısında iki sürüm: (a) yeni cümlesiz; (b) kancaya tek yeni cümle (taslak: "O gün söylediği söz bugün hâlâ paylaşılıyor. Belki onun bile değil."; yeri A07'den sonra, kesin metin kaynak denetimiyle). (b) için kredi onayı merkezde.
- E ve F perdeleri 40–60 sn'lik kapalı olaylar olarak dinlenir; olaydan olaya bağlayan cümle eksikse işaretlenir.

## Aynı render'a girenler
- Sarkan dört plan (`test/donuk_kare.json`): P085, P123, P130, P140 → planın eylemine bağlı ikinci hareket ya da yavaş kamera kayması (ışık/rüzgâr dolgusu değil). Çok yavaş iki plan (P084, P139) hızlandırılır. Bilinçli üç duruş (P086, P113, P142) kalır.
- Çıkan cümlelerin planları kalkar; yeni komşuluklarda ölçek ve geçiş yeniden bakılır (ardışık iki plan aynı ölçekte olmaz).
- Müzik ve miks yeni süreye göre yeniden üretilir (numpy, kredisiz); SRT, bölüm damgaları, `yayin.md`, bitiş ekranı süresi.

## Kapılar
1. **Ses kapısı:** yeni sırayla `vo.wav` (yalnız anlatım) + cümle dökümü → merkez dinler, Neon'a dinletir (yalnız ses; "nerede koptun, kim bu, neden şimdi?"). Düğümler burada çözülür.
2. **Animatik kapısı:** ilk 4 dakika düşük çözünürlük; eski açılışla yan yana Neon.
3. **Teslim kapısı:** tam render, Neon + Carbon, simge taraması (düzeltilen her plan yeniden), `donuk_kare.py`, `teslim_denetimi.py` video dosyasıyla.
Her kapıda merkeze (session_01DiDBPDJzKkjB1nbpMJzG3o) rapor; ortak karar dosyası bu dosya.

## Bilerek yapılmayan
- J–K (Prokopios'un iki portresi, "kefen" sözünün kaynağı) hikâyeden sonra ~2,5 dk sürüyor; "hikâye bitince izleyici gider" riskini taşıyor ama videonun bakışı orada. Bu turda dokunulmaz; 48. saat eğrisinde bakılır.
- Başlık ve kapak testi (M/K) değişmez.

## Karar: kancaya ikinci soru EKLENMİYOR (merkez, 16 Aralık; kullanıcı "sen analiz edip karar ver" dedi)
- **Söz zaten veriliyor, doğru yerde.** G04 "Sözlerini bize Prokopios aktarıyor. Büyük ihtimalle o odada değildi." konuşmadan hemen önce, izleyicinin ilgisinin en yüksek olduğu anda şüpheyi ekiyor. J–K bu tohumun cevabı; yani son bölüm söz verilmemiş değil, söz kancada değil hikâyenin içinde.
- **Sisifos'ta ikinci soru çalıştı çünkü izleyici Camus'yü ve "mutlu" sözünü tanıyordu.** "Hükümdarlık güzel bir kefendir" Türk izleyicide tanınan bir söz değil; kancada, söz henüz duyulmadan "o söz gerçekten onun mu?" demek soyut bir vaat (somut olay tutar, soyut düşürür).
- **Kanca dolu.** 25 saniyede bedel (on binlerce ölü), kurye ("ben") ve izleyiciye soru var. Neon 0:20–0:24'ü şimdiden "yapay kanca" diye işaretledi; araya bir soru daha girerse hikâye 0:26 yerine 0:33'te başlar ve üst üste üç üst-anlatı cümlesi olur.
- **Kanıt:** Sisifos'un 0:30 tutması (%61) tek sorulu Mary Stuart'tan (%70) yüksek değil; iki sorulu kancanın açılışta tuttuğuna dair verimiz yok. Değeri sondaydı, onu G04 karşılıyor.
- **Risk:** yeni çekimin tınısı 13 Aralık çekimlerinden farklı çıkarsa bunun en pahalı olacağı yer ilk 30 saniye.
- Sonuç: y1 düştü; yeni cümle yalnız geri dönüşte (y2 tanışma + yasa, y3 dönüş). Sınama: 48. saatte J başlangıcındaki (hikâyenin bittiği an) düşüş son 5 videonun aynı anındaki düşüşten büyükse karar yanlıştı.

## Sıra (kullanıcı, 16 Aralık: "ses en son; önce her şeyin planını yapalım"; "ses için ekstra onay isteme")
1. Sıra ve yeni cümle metinleri kilitlenir (y2 tanışma + yasa, y3 bugüne dönüş; kaynak denetimli).
2. Plan listesi ve animatik: yeni cümleler yer tutucu sessizlikle (build_vo `yeni` alanı); etiketler, çıkan planlar, sarkan planlar.
3. Animatik Neon'a (ilk 4,5 dk, eski açılışla yan yana); kapak kilidi (N1/N2, Neon + Carbon).
4. **En son seslendirme:** yalnız kilitlenmiş y2 ve y3, ikişer çekim. Ayrı onay sorulmaz; çağrıdan önce karakter × çekim kullanıcıya bildirilir. Çağrıyı merkez yapar.
5. Zaman hattı gerçek sese oturtulur → tam render → miks → teslim kapısı.

## Durum (16 Aralık, öğleden önce)
- **Animatik kapısı geçti.** Neon yeni ve eski açılışı ayrı izledi (`yapim_turlari/23-animatik-neon-*.md`): hikâye 3:04 yerine 0:35'te başlıyor, konuşma 3:42–4:28'de karşılanıyor. Yedi görüntü düzeltmesi yapım sohbetinde yapıldı (Prokopios planında kızlar yok, Jüstinyen etiketi locada, kayık flaşı çıktı, "18 OCAK 532" damgası, B05'te ayı kafesi yok).
- **Seslendirme yapıldı:** Y2 + Y3, iki çekim, 215 kredi, `vo/y/` (Neon: ikisi temiz, küçük farkla y_b).
- **Kapak kilidi:** kullanıcı F1 + F2 + F3'ü seçti (`kapak/yeni/`, `tabaka4.jpg`). Kapak yazısı "30.000+" Prokopios'un "otuz binden fazla"sı; açıklamada kaynak adıyla.
- **Kalan:** zaman hattı gerçek sese, tam render, miks, SRT, yayin.md, simge taraması, donuk_kare.py, teslim_denetimi.py; sonra Neon baştan sona, Carbon ikinci tarama.
