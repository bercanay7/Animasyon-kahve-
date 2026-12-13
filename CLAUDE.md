# Zaman Kuryesi: animasyonlu video üretim rehberi

Bu dosya her oturuma kendiliğinden yüklenir. Bu yüzden içinde yalnız **bugün geçerli kurallar** ve **neyin nerede durduğu** var.
- Geçmiş ölçümler, video video dersler ve eski yöntemler `kanal/` altında; gerektiğinde açılır.
- **Bu dosyayı kısa tut:**
  - Yeni bir ders önce o projenin `geriye_bakis.md` dosyasına yazılır.
  - Buraya yalnız birden çok videoda doğrulanmış ya da kullanıcının koyduğu kural girer.
  - Ölçüm kayıtları `analiz/` altına gider.
- Bir motoru ya da aracı yeniden kullanırken o projenin `geriye_bakis.md`'si ve `kanal/DERSLER.md`'deki bölümü okunur.
- Sadeleştirme: 23 Kasım 2026, eski metin satırı satırına `kanal/` içinde.
- **Kuralların ağırlığı (kullanıcının kararı, 28 Kasım; 3 Aralık güncellemesi):** iki katman.
  - **Esnemez (yalnız bunlar):** hukuk ve hassasiyet (telif ihtarı, 5816, bayrak, doğru bilgi, simge taraması), kredi onayı, git düzeni. Bunlar kanalın kapanma, para ve veri kaybı riskleridir; tavsiye değildir.
  - **Geri kalan her şey tavsiyedir (kullanıcının kararı, 3 Aralık):** senaryo, görüntü, kapak, iş akışı ve bakış bölümlerindeki "kural" sözcüğü bu dosyada "tavsiye" diye okunur. Geçmiş videolardan çıkmış iyi varsayılanlardır; daha iyi bir iş onları gerektirmiyorsa bırakılır. "Kural yüzünden daha iyisini yapamadık" kabul edilmez.
  - Tek beklenti: bir tavsiyeden sapılırsa `uretim_plani.md`'ye tek satır neden yazılır (ders çıkarabilmek için; izin almak için değil). Sınanabilir tahmin yazmak isteğe bağlı.
  - Tavsiyelerin hangi veriden geldiği ve ne kadar güçlü olduğu `kanal/KURAL_DENETIMI.md`'de. Denenip olmayanlar `kanal/IMKANSIZ.md`'ye yazılır; sınanmamış "yapılmaz" engel sayılmaz.

## Kanal ve kullanıcı
- **Kanal:** YouTube'da "Zaman Kuryesi" (@ZamanKuryesi). Türkçe animasyonlu anlatım: mit, tarih, felsefe, psikoloji, kitap, film.
  - Örnek aldığı kanal TED-Ed.
  - Kanalı bir arada tutan konu değil biçim: animasyonlu anlatım, tek büyük soru, Emrullah sesi, "geçmişten bugüne soru taşıyan kurye" fikri.
  - **Bakış (kullanıcının cevapları, 28 Kasım):** `kanal/BAKIS.md`. "Bilgi her yerde; bir başkasının gözü değil." Hikâye değil üstüne düşünülen şey (her videoda bir okuyucu), asıl kahraman başkası olabilir, bedel ve bedele verilen tepki, cevaplanmış soru ama açık kalan hüküm. Konu süzgeci oradaki üç soru. Anlatıcı birinci tekil kurye ("Ben bu hikâyede başka birine bakıyorum"; kullanıcının kararı, 28 Kasım); "ben" kancada ve bedel anında birer kez.
  - Kanal kullanıcının hobi alanı: amaç yalnız izlenme değil, ilgisini çeken fikirleri paylaşmak. Büyüme için konu ve kaliteden ödün verilmez; kaldıraç paketleme, düzenli yayın ve tek soru biçimi.
- **Oynatma listeleri** (kanaldaki adlarıyla): Mitoloji ve Felsefe · Tarihin Dönüm Noktaları · Kitapların Sorduğu Sorular · Ekrandaki Felsefe (ayrıca "Türk Tarihi", 2 video). Marka ve altyapı okuması: `analiz/2026-11-27-marka-altyapi.md`.
- **Kullanıcı:**
  - Türkçe yazar, kararlarını kısa verir ("Üret", "Devam edelim"). İşin baştan sona yapılmasını ister.
  - Önerilerini öneri olarak verir; uzman gözüyle tartılmalarını bekler ("karar sana ait", "sen patronsun").
  - Uymayan öneri gerekçesiyle geri çevrilir, uygunsa sonraki işe not edilir. Onu memnun etmek için öneri kabul edilmez.
- **Yayın:** YouTube Studio'da kullanıcı elle yapar.
  - Dosyalar `SendUserFile` ile gönderilir; her video için adım adım bir `yayin.md` yazılır.
  - **Takvim (3 Aralık güncellemesi; kullanıcının önerisi):** dört günde bir uzun video, 18:00. Narkissos 24 Kasım, Dorian Gray 28 Kasım, Gılgamış 2 Aralık, Frankenstein 6 Aralık, ardından "Filozofların bedeli".
  - **Seri içinde üç günde bir (kullanıcının önerisi, başkanın kararı):** **9 Aralık *Dune Mesihi*** (seri dışı, seriden önce; film 18 Aralık'ta vizyonda; 10 Aralık Regaip Kandili olduğu için bir gün önce; `dune-mesihi/BRIEF.md`), **11 Aralık *Ölümsüzlük*** (izleyici isteği, tampondan; kullanıcının önerisi, 10 Aralık; iki 48 saatlik pencere de korunuyor), sonra seri: Sokrates 13 Aralık, Epiktetos 16, Seneca 19, Marcus Aurelius 22, Aristoteles 25 Aralık (kullanıcının kararı, 3 Aralık: seri üç gün kaydı, Dune araya değil öne). **Seri sonrası üç günde bir sürer (kullanıcının kararı, 3 Aralık: her şey üç gün kaydı):** 28 Aralık beş bölümün derlemesi (`filozoflar/DERLEME.md`) (kullanıcının önerisi, başkanın kararı, 4 Aralık: derleme seri biter bitmez ve yılbaşı tatili haftasına; DERLEME.md'nin ilk niyeti tatildi), 31 Aralık Stanford, 2 Ocak Lale Çılgınlığı (11 Aralık: kullanıcı Studio'daki 2 Ocak kalsın dedi), 7 Ocak ikinci serinin ilk bölümü, ardından üç günde bir (planlama `seri-2/BRIEF.md`). 72 saat, her bölümün 48 saatlik deneme penceresini bir sonraki bölümden önce kapatır.
  - **Tampon (bitmiş, tarihi belirsiz; kullanıcının kararı, 3 Aralık):** Çernobil (Stanford 31 Aralık, Lale 2 Ocak'a alındı). Seri sonrası yol merkezde kullanıcıyla planlanıyor; tarihler orada verilir. Seri bir bölüm kayarsa boşluk tampondan değil seriyi üç gün kaydırarak kapanır.
  - Önceki videonun 48. saat ölçümü yeni video yayına girmeden alınır.
- **Anlatıcı:** ElevenLabs'te **"Emrullah"**. Kanalın sesidir, değiştirilmez. `voice_id` her seferinde `creative_list_voices` ile bulunur, ezberden yazılmaz.
- **Kredi harcayan üretim** (ElevenLabs, Abracadabrax): yalnız kullanıcı açıkça istediğinde.
  - Önce karakter × çekim hesabı ve kalan kredi kullanıcıya bildirilir; onay çağrıdan hemen önce açık cümleyle alınır.
  - Aynı çağrı "yeniden dene" diye tekrarlanmaz; her tekrar yeniden ücretlendirilir.
  - Scribe'ın `estimate_only` tahmini ~16 kat düşük (gerçek ≈ 5,5 kredi/sn).
- **Süre:** sabit sınır yok; hikâye ne kadar gerektiriyorsa o kadar. Tutmayı sağlayan süre değil tempo.
- **Kitle:** telefon %47–61, TV %9–32 (uzun ve sakin videolar TV'de daha çok izleniyor: Mary Stuart %32). İzleyicilerin %24–44'ü Türkçe altyazıyla izliyor: her videoya doğru SRT şart. İngilizce dublaj düşük öncelik (dil denemesi askıda).

## Çalışma düzeni (kullanıcının kararları)
- **Başkan:** ana oturum yönetmendir. Kararları kendisi verir, kullanıcıya her adımda sormaz. Reddettiği öneriyi gerekçesiyle yazar.
- **Seri yönetimi (3 Aralık):** "Filozofların bedeli" serisinde merkez sohbet serinin sahibi ve yönetmenidir; her bölüm ayrı bir video sohbetinde, dört kapıyla ve iki Fable okumasıyla üretilir (`filozoflar/YONETIM.md`). Kullanıcıda kalan: kredi onayı ve yükleme.
- **Döngü ve dağıtım (kullanıcının kuralı, 12 Aralık; her iş için):** taslak → sert eleştiri → yeniden yazım; görüntüde render → izle → düzelt, iyileşme durana kadar. Merkez ve ana sohbet işin organizatörüdür: işi parçalara bölüp alt ajanlara ya da sohbetlere dağıtır, sonucu birbiriyle denetleyip geliştirir.
  - Model ve çaba seçimi merkezde: zor, yaratıcı ya da kritik iş (senaryo doruğu, sahne yönetimi, son kontrol) Fable ya da Opus, yüksek çaba; rutin iş (dosya düzeni, basit dönüşüm) düşük çaba. Fable kullanım limitini hızlı tükettiği için yalnız fark yaratacağı yerde. Seçimler `kanal/MODEL_SECIMI.md`'ye kısaca yazılır.
  - Kredi harcayan üretim ve yayın yine kullanıcıya sorulur.
- **Antigravity ile izleme (kullanıcının isteği, 12 Aralık):** video, ses ve görsel işlerinin her denetim kapısında (animatik, render, teslim, kapak, miks) video Gemini 4 Neon ya da Carbon'a görüntü ve sesiyle izletilir: `izle` becerisi, `araclar/izle/`. Flash yok. Bulgular iddiadır, karede doğrulanır.
- **Kurul ve puanlama yok (19 Kasım).**
- **Alt ajanlar başkanın takdirinde (23 Kasım):** işi hızlandırmak ya da derinleştirmek için gerektiğinde açılır. "Var" ya da "yok" diye bir kural yok; ihtiyaç ölçüdür.
  - Açılırsa:
    - her işin tek sahibi olur ve aynı ajan `SendMessage` ile sürdürülür;
    - ortak dosyaları (motor, `film.js`, plan listesi) yalnız ana oturum değiştirir;
    - ajanın bulgusu iddiadır, başkan doğrular.
  - Eski kurul düzeni: `kanal/KURUL_YONTEMI.md` (arşiv).
- **Fable:** isteğe bağlı danışman. Dorian, Mary Stuart ve Lale'de engelleyici bulgu yakaladı. Her bulgu iddiadır, karede ve kaynakta doğrulanır.
  - Lale'den gelen öneri (karar değil): iki kapı.
    - Seslendirmeden önce senaryo okuması (puansız bulgu listesi).
    - Render'dan sonra izleyici gözüyle okuma: üç izleyici kişiliği zamanlı izleme günlüğü yazar. Tek kişinin düşüşü zevktir, üçünün ortak düşüşü bulgudur.
    - Düzen: `lale-cilginligi/fable_son_okuma/`.
- **Deney (23 Kasım):** Lale Çılgınlığı ayrıntılı promptla, Gılgamış yalnız yönle üretiliyor (`analiz/2026-11-23-deney-yon-promptu.md`).
- **Git:**
  - Her video kendi dalında üretilir; video bitince dal `main`'e birleştirilir.
  - **Hatırlatıcılar (27 Kasım):** ölçüm hatırlatıcıları ana oturuma gelir, ana oturum `create_session` ile depoya bağlı yeni oturum açar (`kanal/hatirlaticilar/README.md`). Hatırlatıcının kendi açtığı oturum (create_new_session_on_fire) depoya yazamaz.
  - **Dal durumu (26 Kasım):** her oturum `main`'den başlar; başka dalda kalan iş görünmez. Oturum başı kancası (`.claude/hooks/dal_durumu.sh`) `main`'e birleşmemiş dalları bağlama yazar; işlerin aşaması `kanal/DURUM.md` panosunda. Her iş parçası bitince pano güncellenir.
  - Her iş parçasından sonra commit ve push. Commit mesajı Türkçe, sonunda oturumun atıf satırları.
  - PR yalnız kullanıcı isterse açılır.
  - `navitas-topkapi` deposuna ve kökteki eski Navitas dosyalarına dokunulmaz.

## İş akışı
1. **Konu ve talep kontrolü** (`uretim_plani.md`, senaryodan önce):
   - (a) Türk izleyici bu adı tanıyor mu? `python3 araclar/talep/talep.py "sorgu" …` (otomatik tamamlama + ilk 10 izlenme + son 12 ayın videoları: doygunluk). Kontrol satırı olarak kanalın eski konuları da aranır. Ne ölçtüğü: tanıdık ad başlıkta tıklamayı taşır; arama trafiği getirmez (trafiğin ~%80'i ana sayfa).
   - Türkçede boşluk, dünyada yankı: `araclar/talep/iki_dil.py "tr|en"`.
   - (b) Başlık ve kapak izleyiciye kendi hayatından bir soru soruyor mu?
   - (c) **Arama niyeti (28 Kasım):** bu kelimeyi arayan kişi bizim anlatımımızı mı istiyor? "Narsisizm" arayan psikoloji testi, "I. Elizabeth" arayan tarih özeti istiyordu; iki video da aramadan 5–7 görüntüleme aldı. Niyete uyan uzun kuyruklu ifade seçilir ("Narkissos efsanesi", "Pandora'nın kutusu nedir", "panik kelimesinin kökeni").
   - (d) **Konu süzgeci (28 Kasım, `kanal/BAKIS.md`):** asıl kahraman başkası olabilir mi, bedel anı var mı, hikâyeye başka bakan bir okuyucu var mı? İkisine "evet" demeyen konu zayıf adaydır; yine seçilirse gerekçesi plana yazılır.
   - Kontrol zayıfsa açı kullanıcıya önerilir; konuyu değiştirmek kullanıcının kararıdır.
   - Konu taramaları: `analiz/2026-11-1*-konu-adaylari*.md`, `2026-11-2*-turkce-*.md`, `2026-11-23-bosluk-2-ve-gilgamis.md`.
2. **Kullanıcının fikri sorulur (kullanıcının kararı, 22 Kasım):** konu seçildikten sonra, iskeletten önce kısa ve seçenekli sorular sorulur.
   - Amaç herkesin yaptığı anlatım değil, farklı bir bakış; ama sıkıcı olmamalı.
   - Öne alınacak üç bakış: kaybedenin ya da sıradan birinin gözünden; bir nesnenin yolculuğu; bildiğimiz hikâyeyi arşivle bozmak.
   - Konu taramasında adaylar bu üç bakışla da tartılır.
   - **Kullanıcının okuması (28 Kasım):** iskeletten önce kullanıcı kendi cümleleriyle 3–5 cümle yazar: bu hikâyede kime bakıyorum, bedel nerede, beni rahatsız eden ne? Başkan zenginleştirir ve sınar, yerine yazmaz. Okumalar birkaç video önden toplanır (darboğaz düşünme süresi). Kullanıcının vakti yoksa başkan bir okuma önerir, kullanıcı kendi cümlesiyle düzeltir.
   - **Okuma sesi (kullanıcının isteği, 3 Aralık):** `kanal/OKUMA_SESI.md`. Kullanıcının bakış eğilimleri ve okuma günlüğü burada tutulur. Sormadan önce başkan onun gözüyle bir okuma tahmin eder; gelen cevapla arasındaki fark günlüğe yazılır. Dışarıdan getirilen okuma da buraya işlenir; amaç dış kaynağa gerek bırakmamak. Art arda üç "tuttu" gelince tahmin varsayılan olur.
   - Her videonun bir okuyucusu olur (Camus, Azra Erhat gibi); okuyucu soyut ders değil, sahne olarak verilir. Özeti yetmez: kurye okumayı izleyicinin bugünkü sorusuna taşır.
3. **Paketleme taslağı ve iskelet** (senaryodan önce, `uretim_plani.md`):
   - **En az 10 başlık adayı.** Her biri şu sorularla elenir:
     - izleyiciye kendi hayatından soru soruyor mu?
     - tek nefeste okunuyor mu?
     - cevabı yarı tahmin ettiriyor ama ele vermiyor mu?
     - tanıdık kapı (izleyicinin aradığı kelime) içinde ve önde mi?
     - bağlamsız anlaşılıyor mu?
     - ≤ 45 karakter mi? Mobil 45–50 karakterde keser.
   - Art arda iki videoda aynı kalıp kullanılmaz.
   - **İki kapak taslağı:** aynı fikrin iki yazılışı değil, iki ayrı vaat.
     - Öneri: kapak merak açar, başlık tamamlar. Kapak yazısı başlığın sözcüklerini tekrar etmez.
     - Kapağın vaadi senaryoda en az bir cümleyle karşılanır; senaryo bitince kapakla yeniden karşılaştırılır.
   - **İskelet:** `yonetmenlik` becerisindeki tablodan seçilir (Kahramanın Yolculuğu, Harmon, Kişōtenketsu…). Yazılacaklar:
     - kahraman (her zaman başlıktaki karakter değildir) ve her adımın cümle numarası;
     - merak döngüleri (soru → cevap cümlesi);
     - bir önceki videonun iskeleti.
   - Kanalın imzası: "yolculuk nerede kırıldı?" Kırıldığı yerde bedel gelir; karakteri bedele verdiği tepki gösterir. Senaryoda bedel ve tepki cümleleri işaretlenir.
4. **Senaryo** (`senaryo.json`; `tts` seslendirme metni, `alt` altyazı):
   - Aşağıdaki "Senaryo ve kurgu kuralları"na uyar.
   - **Tempo kontrolü:** `python3 araclar/analiz/tempo_kontrol.py PROJE/senaryo.json --yazar "…"`. Seslendirmeden sonra `timeline.js` ile tekrarlanır.
     - Araç işaret koyar, karar vermez; her işaretli cümleye başkan "olay" ya da "soyut" der.
     - İşaretler: K köprü, M soyut, E erken soyut, T merak, A yeni ad, Y yazar.
   - **tts ↔ alt denetimi (3 Aralık):** `python3 araclar/analiz/tts_alt_denetim.py PROJE/senaryo.json`; seslendirmeden önce, sayı yazımı dışındaki her fark ya düzeltilir ya "bilerek" (okunuş) diye geçilir.
   - **Tempo tahminleri:** 3 sınanabilir tahmin **yayından önce** `analiz/tahminler.md`'ye yazılır, 48. saatte doldurulur.
5. **Kaynak denetimi seslendirmeden önce** (`kaynak/DOGRULAMA.md`): her tarih, sayı ve alıntı kaynağıyla.
   - Kamu malı özgün metin satır numarasıyla depoya alınır.
   - İç dünya uydurulmaz: kişinin kendi mektup, hatırat ve sözlerine dayanır.
   - Telifli kaynaktan fikir alınır; kısa alıntı künyeyle verilir (ölçü: "Hassasiyet ve hukuk" → Telif ölçüsü). Künye açıklamaya yazılır.
   - Kullanıcının hatırladığı sahne de kaynakla sınanır.
6. **Seslendirme:** her bölüm iki çekim; iyi olan seçilir.
   - Whisper varsa `tools/transcribe.py` + `tools/build_vo.py` (`milton/tools`).
   - Whisper yoksa cümle düzeyinde hizalama: `narkissos/tools/hizala_cumle.py`.
   - Tek cümle düzeltmesi tüm seslendirmeyi yenilemeden: `mary-stuart/tools/yama_vo.py`.
   - Kesim gerçek duraklamada yapılır.
7. **Üslup ve motor:** önce kendi motorlarımız (gravür `milton/lib`, vazo `sisifos/lib`/`prometheus`, kâğıt kesme `orfeus`, ağaç baskı `kafka`, mürekkep `ran`, sessiz film `mary-stuart`, karma üslup `dorian-gray`). Uymazsa cinecode tarifleri (`.claude/skills/cinecode/styles/`, önce `BIZIM_NOT.md`), sonra `araclar/lemo/KATALOG.md`.
   - Lemo belgeleri CC BY-NC: okunur, depoya kopyalanmaz. Kodu MIT.
   - Motor yazmak en pahalı aşama; hazır motor işe yarıyorsa yenisi yazılmaz.
   - **Üslup kapısı** tek kare değil: manzara + orta plan figür + yakın plan + 15 sn hareket.
   - Kodla çizimin zayıf yanı yüz, el ve karmaşık beden hareketi. Güçlü yanı siluet, profil, ışık, dönüşüm. Fikir görüntünün kuralı olabilir: Dorian'da yalnız tablo renkliydi, Kafka'da böcek hiç görünmedi.
8. **Animasyon:** Canvas 2D / WebGL2. Her çekim bir cümleye (`S('B04')`) ya da kelimeye (`Wd('B04','kelime')`) bağlanır; ses değişince görüntü kendiliğinden kayar (çekim sistemi `film.js`; en yenisi `lale-cilginligi/lib/film.js`). Görüntü kuralları aşağıda.
9. **Ses:** müzik her videonun tonuna göre o video için yazılır; seri ya da kategori kuralı yok (20 Kasım). Efektler ayrıca üretilir.
   - Miks: konuşmanın altında kısma; -14 LUFS, -1 dBTP.
   - **Her müzik üretiminden sonra saniye saniye düzey eğrisi basılır** (medyan, "−60 dB üstü saniye"). Miks LUFS'u müziğin yokluğunu göstermez: Mary Stuart neredeyse müziksiz teslim edilmişti.
   - Duyulması gerekenler kulakla dinlenecekler listesine yazılır.
   - Zaman çizelgesini kaydıran ses kararları render'dan önce biter.
10. **Render:** 1920×1080, 30 fps, H.264 CRF 18 + AAC, BT.709 renk etiketi ve ses dili etiketi.
   - `render.js` mutlak yolla başlatılır; depo kökünde ilgisiz eski bir `render.js` var.
   - Uzun render'dan önce tek karede çizim, birleştirme ve kodlama süreleri ayrı ölçülür.
11. **Kapak:** 1280×720 JPG (< 2 MB). İki kapak "Test ve karşılaştır" ile denenir. Kurallar aşağıda.
12. **Shorts:** dikey için kurulur (`narkissos/shorts_dikey.html` hattı: filmin planlarını 1080×1920'ye yeniden çizer, her filme taşınabilir) ya da hiç yapılmaz.
    - Kırpılmış yatay film akışta kaydırılıyor (Elizabeth Shorts'unda izlemeye devam eden %27).
    - Ölçüt: izlemeye devam eden ≥ %60.
    - En güçlü cümle ve kare ilk saniyede olur; 25–40 sn.
    - Yayın uzun videodan birkaç gün sonra; Shorts uzun videoya izleyici taşımaz, ayrı içerik sayılır.
    - Sonuç (27 Kasım): dikey Narkissos %43 (kanalın en iyisi, ölçütün altında); her Shorts ~1,2 B'de duruyor.
    - **Konu dışı Shorts yapılmaz:** Shorts sekmesi kanalın kimliğini taşır; ilgisiz bilgi Shorts'ları kanalı iki ayrı kanal gibi gösteriyordu (`analiz/2026-11-27-marka-altyapi.md`).
13. **Yayın paketi ve teslim:**
    - `yayin.md`: başlık, bölüm zaman damgalı açıklama, künye ve kaynaklar, etiketler, SRT, bitiş ekranı, kapak testi.
    - Arama: niyete uyan ana kelime açıklamanın ilk cümlesinde ve anlatımda geçer; bölüm damgalarının adları ikincil arama ifadeleriyle yazılır; yüklenen dosyanın adı ana kelimedir (etkisi küçük, maliyeti yok).
    - Bitiş ekranı tarifi son karenin kendisinden yazılır.
    - **Videolar birbirine bağlanır:** bitiş ekranında anlatımın adını verdiği video kalır, ikinci öğe aynı şeritteki komşu video ya da oynatma listesi olur; sabit yorum da ona bağlanır. Yeni video yayına girince bir önceki videonun bitiş ekranına eklenir. (27 Kasım öncesi bitiş ekranı payı %0,1.)
    - Üç kopya:
      - YouTube için yüksek kalite (≤ 400 MiB, `SendUserFile` sınırı);
      - telefon için H.265 küçük kopya (`libx265 -crf 26–33 -tag:v hvc1`, BT.709, `-c:a copy`);
      - gerekirse ≤ 50 MB'lık parçalar.
    - Uygulamada 100 MB'ı aşan dosyada indirme düğmesi çıkmayabilir.
    - İnce taramalı gravürde CRF kopyası şişer; 100 MB altı kopya iki geçişli sabit bit hızıyla üretilir (Lale: `-b:v 1150k`, 2 pass).

## Senaryo ve kurgu tavsiyeleri (yayın verisinden; esnek)
Kanıt sayıları `analiz/2026-11-22-genel-karsilastirma.md` dosyasında. Yeni video planlanırken önce o okunur.
- **Açılış:** ilk 5 saniye kapağın vaadini karşılar (ikinci kapağınki de). Merak sorusu ilk cümlede sorulur, cevabı sona saklanır. Kayıp ilk 10–15 saniyede.
- **Kancadan hikâyeye köprü sıfır cümle** (4 video). Kimlik bilgisi (ad, yıl) kancanın içinde tek cümle olabilir.
  - Hikâye en geç ~0:45'te başlar.
  - Yapım ve bağlam bilgisi kancanın arkasına değil, ilgili sahnenin yanına konur (Ran'ın yapım bölümü orada "Önemli an" oldu).
- **Somut olay tutar, soyut açıklama düşürür** (3 video, 8 nokta).
  - Bilgi bir olay, nesne ya da sahne olarak verilir. Karşılaştırma ya da çıkarım olaydan sonra tek cümle olur; art arda iki soyut cümle olmaz.
  - En pahalı kayıp ilk iki dakikadaki soyutluk (Mary Stuart 1:12–1:36).
  - Yazarın somut bir olay hakkındaki yargısı tutar; olaydan kopuk açıklama kaybettirir.
- **Merak sorusunun cevabı bir olaydır, kavram değil** (Ran, Mary Stuart). Merak sorusu izleyicinin göreceği somut bir şeyi vaat eder.
- **Doruğu taşıyacak kişiler ilk perdede** adıyla ve görüntüsüyle ekilir; ikinci yarıda yeni ad ve geçmiş kaybettirir (Ran, Medici).
- **Hikâye bitince izleyici gider** (3 video).
  - İksir, abone çağrısı ve bitiş ekranına yönlendirme hikâyenin son anının içinde verilir.
  - İfşadan sonra yorum kısa tutulur.
  - Hikâyeden sonra gerçek dünyaya geçiş somut bir sahneyle kurulursa tutar, kavram tarihiyle kurulursa düşürür (3 video: Dorian ve Gılgamış kuyruğu 0 puan/dk; Narkissos'un kavram tarihi gövdenin 2,4 katı).
  - Anlatım "… ekranda" diyorsa o kelime bitiş ekranının (son 20 sn) içinde olur; seslendirmeden sonra `süre − 20 ≤ "ekranda"` ölçülür (Sokrates'te 7 sn dışarıda kaldı, film kesildi).
- **Bakışın senaryo ilkeleri (kullanıcının kararı, 28 Kasım; `kanal/BAKIS.md`; katman: ilke):**
  - Hikâye fikrin taşıyıcısıdır: önce iyi anlatılır, okuma onun üstüne kurulur; fikre atlamak için hikâye aceleyle geçilmez.
  - Labirent yapıda olabilir (bölümler birbirini aynalar, son başa döner), cümlede olmaz: her cümle ilk duyuşta anlaşılır.
  - Belirsiz son: olay kapanır, hüküm açık kalır. Kapanmamış olay "boşa izledim" okunur.
  - Kötüyü anlamak aklamak değildir: anlatım onun gözünden bakar, hüküm vermez.
  - Klinik ya da bilimsel terim geçtiğinde ne olduğu ve ne olmadığı bir cümleyle söylenir; olgu ile yorum karışmaz, yorum "bence" ya da "bir okumaya göre" diye işaretlenir.
- **Uzunluk tutmayı bozmaz** (10 video). Her bölüm kendi küçük merak sorusuyla açılır; YouTube bölüm damgaları konur.
- **Sadelik:** her bölümün tek kahramanı, tek karşıtı, tek mekânı olur ("isimlerden beynim allak bullak", Medici).
- **Kahramanın Yolculuğu** kalıp değil, kontrol listesidir; uymayan aşama zorlanmaz (tablo: `kanal/arsiv/depo_akis_2026-11-23.md`).

## Görüntü ve kurgu tavsiyeleri (esnek)
- **Donuk plan yok:** her plan ilk saniyeden hareket eder (varsayılan yavaş yaklaşma + sözcüğe bağlı eylem). Kesmesiz ya da eylemsiz geçen en uzun süre ölçülür; 5 sn'yi aşan aralıklar listelenir.
- **Plan listesinde her plana ölçek yazılır** (geniş / orta / yakın / ayrıntı / ters açı); ardışık iki plan aynı ölçekte olmaz.
- **Yazı levhası:** plan başına ≤ 8 sn ve toplamda filmin beşte birini geçmez. Boş kâğıt ≤ 2 sn.
- **Geçiş:** aynı mekânda kesme. Yumuşak geçiş yalnız mekân ya da zaman sıçramasında, kısa ve sessizlikte. İki levha saydamlıkla karıştırılmaz (gri üretir).
- **Palet ya da geçiş değişimi** sözcüğe bağlanır ve plan içinde olur.
- **Ana figür koyu siluettir;** iç çizgisiz açık figür "kâğıt kesme" okunur.
  - Gövde kutu olmaz.
  - Kollar ayrı yolla çizilir.
  - Yakın planda baş kadrajın içinde kalır.
- **Karikatür okuması:** koyu siluet + bembeyaz göz + kıvırcık yuvarlak baş + çıkık ağız birleşimi kullanılmaz. Göz küçük ve sıcak tonda olur.
- **Yürüyen, koşan ya da bir şey taşıyan figür** `araclar/hareket/` ile çizilir (ayak kaymaz; `serit.js` kanıt şeridi).
- **Ekran yazısı ve künye alt banda (y > 880) konmaz;** orası altyazının yeri.
  - Kod taramasıyla değil ölçümle denetlenir: `lale-cilginligi/tools/alt_bant.js` her planda çizilen bütün yazıların y'sini ölçer.
- **Kurguya bakış:** render'dan önce bütün film her plandan bir kareyle yan yana görülür (`milton/tools/kurgu_ozet.py`, `ran/tools/ozet.js`).
  - Öneri: yazısız karelerle "sessiz okuma testi". Plan listesini görmemiş biri her karede ne olduğunu yazar.

## Hassasiyet ve hukuk (estetik oyla geçilmez)
- **Yanlış bilgi, telif ve 5816 bulguları düzeltilmeden iş bitmez.** Hassasiyet taraması sona bırakılmaz; üslup karesinde başlar ve görüntüye de bakar.
- **Telif ölçüsü (kullanıcının kararı, 27 Kasım):** hak talebi (Content ID: gelir hak sahibine gider) göze alınır; **telif ihtarı (kaldırma) riski alınmaz**, çünkü 90 günde 3 ihtar kanalı kapatır.
  - Serbest: künyeli kısa alıntı (FSEK m. 35), örneğin modern bir çeviriden birkaç dize. Eleştiri ve yorum için birkaç saniyelik film karesi ya da kesiti, modern bir eserin görseli; künyeyle, yorumun malzemesi olarak, tek başına içerik olarak değil.
  - Yok: uzun film klibi, eserin bütünü ya da ana kısmı, telifli müzik (filmin müziği dahil), oyuncuya benzeyen gerçekçi çizim, telifli karakter tasarımı kopyası.
  - Esnemez: 5816 ve bayrak kuralları, doğru bilgi, simge taraması.
- **Dram ölçüsü (kullanıcının kararı, 3 Aralık): bedel ve dram yumuşatılmaz.** Esneyen:
  - Ölüm, şiddet ve acı kaynak anlatıyorsa kaynağın ayrıntısıyla gösterilir (*Phaidon*'da ayaklardan yükselen uyuşma, Tacitus'ta Seneca). Sınır: gerçekçi yara ve kan yakın planı yok, üslupla verilir (siluet, gölge, vazo); yöntem tarifi yok; ölüm güzellenmez, özendirilmez.
  - Kan ve yara bedelin kendisiyse bilerek gösterilebilir; simge taraması yalnız kazara okunan şekillere bakar.
  - **İşaretli canlandırma:** kaynakta olmayan ama kaynakla çelişmeyen ara sahne (bakış, sessizlik, yürüyüş) görüntüde serbest. Anlatımda iç dünya "belki", "bence", "bir okumaya göre" ile verilir; tırnak içinde uydurma söz yok; açıklamaya "canlandırma" notu.
  - Kaynağın sert ya da rahatsız edici anı yumuşatılmaz.
  - Esnemeyen: 5816, bayrak, telif ihtarı, olgu uydurmak, gerçek kişiye tırnak içinde söz, dinî karşılaştırma.
- **Simge taraması:** kodla çizilen masum şekil küçük boyda başka bir şey okunabilir (namaz safı, haç, selam, kan, hale, darağacı…). Her video tam boy karede `kanal/HASSASIYET.md` listesiyle taranır; yeni yakalanan simge oraya eklenir.
- **Düzeltme yeni simge üretebilir:** düzeltilen her plan tam boy karede yeniden bakılır (Lale).
- **Dinî karşılaştırma yapılmaz;** eser kendi edebî bağlamında okunur (Milton kararı). Tanrı figürle çizilmez, ışıkla gösterilir. Kurgunun kendi dinî terimleri (Dune'da cihad, mesih, kutsal savaş) kurgunun dünyasında kitabın sözü olarak kullanılabilir; gerçek bir dinle, kişiyle ya da olayla kıyas yok, başlık ve kapakta yok (kullanıcının kararı, 3 Aralık).
- **Kapak yazısı da taranır.** Türkçe kelime tuzaklarına dikkat: "dönme" argo okunur, "ŞEYTAN AĞLADI" vaaz gibi okunur.
- **Atatürk:** 5816 ve saygı kuralları; ona söz ya da düşünce uydurulmaz. **Türk bayrağı** 2893'e göre çizilir: `cumhuriyet/lib/act6.js` → `a6_flagImg`.
- **Film videoları:** fikir kendi animasyonumuzla anlatılır. Film görüntüsü yalnız yorumlanan sahnenin birkaç saniyelik alıntısı olarak, künyeyle; filmin sesi ve müziği yok. Oyuncuya benzeyen gerçekçi çizim ve telifli karakter tasarımı kopyası yok.
- **Gerçek görseller** öncelikle CC0 ya da kamu malı. Telifli görsel yalnız yukarıdaki eleştiri amaçlı alıntı ölçüsünde ve künyeyle.
  - Kayıt yerleri: `araclar/ASSETS.md`, proje kaynak kaydı ve açıklamadaki künye.
  - Dışarıdan eklenen her varlıkta `lisans-kontrol` becerisi kullanılır.
  - Kaynaklar: Met Open Access API (`isPublicDomain`). Commons'ta oran sınırı var.
- **Türkçe çeviriler çoğunlukla telifli:** uzun pasajlar kamu malı özgün metinden ya da kamu malı çeviriden kendi Türkçemizle verilir; birkaç dizelik alıntı modern çeviriden künyeyle verilebilir.

## Kapak tavsiyeleri (esnek)
Ayrıntı ve kompozisyon menüsü (2 Aralık: "100 kapak biçimi" listesinden dokuz uyarlama): `kanal/KAPAK_DERSLERI.md`.
- **Kapak sistemi (kullanıcının isteği, 27 Kasım):** `kanal/KAPAK_SISTEMI.md`. Yazı solda ve üstte, figür sağda. Bebas fildişi, tek vurgu kelimesi; vurgu rengi görüntüdeki tek renkli nesneyle aynı. Yazı bir çelişki söyler, cevabı saklar. Rozet ya da çerçeve eklenmez.
- **Odak:** tek odak, karenin en parlak noktası orası. İkinci bir beyaz leke odağı böler.
- **Figür:** en iyi sonuç filmin ilk karesiyle aynı figür + tek vurgu rengi.
  - Küçük boyda profil okunmaz, ¾ yüz kullanılır. Tanınan bir yüz yoksa tanınan bir dönem nesnesi kullanılır (Mary Stuart'ta madalya).
- **Yazı:**
  - Bebas Neue; büyük harf yüksekliği karenin ≥ %18'i (1080 ölçeğinde font ≥ 290 px). Figürlere ≥ 30 px boşluk.
  - Sağ alt köşe süre rozetine ayrılır (önerilen listesinde x 1440–1874, y 829–1034).
  - En çok 2 satır, 2–4 kelime (kapak sistemi).
- **Test seti:**
  - tam boy; 246×138, 168×94, 120×68 küçültmeler;
  - odak ısı haritası (`araclar/kapak/odak.py`); gri değer;
  - koyu ve açık mobil akış taklidi; TV boyu; süre rozeti bölgesi;
  - rakip akış: aynı aramadaki gerçek kapakların arasında (`araclar/kapak/rakip_akis.py`; çıktı depoya girmez).
- **"Test ve karşılaştır":** kazananı izlenme süresi payına göre seçer. Test sürerken başlık değiştirilmez.

## Ölçüt çizgisi
- **Karşılaştırma:** yeni video tek bir videoyla değil, kanal medyanlarıyla ve aynı yaştaki veriyle karşılaştırılır (`analiz/2026-11-17-kanal-ortalamasi.md`).
  - **Kanal çizgisi (5 Aralık, kullanıcının isteği): son 5 uzun videonun 7. gün medyanı** (`analiz/2026-12-05-kanal-cizgisi.md`; her 7. gün ölçümünde güncellenir). Bugün: TO %2,8, ortalama izlenme %37,8, 0:30'da %63, gösterim 3,2 B (7. gün). 48. saat çizgisi (13 Aralık, son 5: Dorian–Ölümsüzlük): TO %1,5, gösterim 3,5 B, 0:30 %57, görüntüleme 161; gösterim arttıkça TO düşüyor, görüntüleme sabit, bu yüzden 48. saatte TO görüntüleme ve gösterim başına izlenmeyle birlikte okunur. Yanında genel çizgi: bütün uzun videoların aynı yaştaki TO medyanı %1,9 (uzun vadeli ilerleme için; karar son 5 ile). Eski çizgi (TO %1,8, ömür boyu, 17 Kasım) arşiv.
  - İlk 48 saatin 0:30 değeri sadık kitleden şişer.
- **Göz atma testi** 2. gün gelir ya da hiç gelmez; 48. saat karar noktasıdır.
  - Düşük TO'da 2–3 gün yeni dalga gelmezse paketleme yenilenir; yayından sonra kapak ve başlık düzeltmek ölü videoyu diriltebilir (Cumhuriyet).
  - TO iyi ama gösterim yoksa sorun paketleme değil gösterim havuzudur.
- **Hesaplar:** gösterim başına izlenme süresi = TO × ortalama izleme. Görüntüleme/gösterim TO değildir. Abone sayısı Studio gelişmiş moddan alınır.
- **Okuma araçları:** elde tutma eğrisi Studio ekran görüntüsünden `araclar/analiz/elde_tutma.py` ile okunur. Eğri ~100–400 izleyicilik; ±3 puanın altındaki fark yok sayılır.
- **Teşhis (27 Kasım):** kanalda geniş kitleye açılan tek video Sisifos oldu; onun havuzu söndükçe kanalın toplam gösterimi düşüyor, yeni videoların denemesi ise sabit (48 saatte 2–3 B).
  - Talep kontrolü TO'yu medyanın üstüne taşıyor, ama arama trafiği getirmiyor: "narsisizm" (Narkissos) ve "I. Elizabeth" (Mary Stuart) kapıları 7 günde aramadan 11 ve 7 görüntüleme getirdi (iki videoda doğrulandı, 1 Aralık): tanıdık ad tıklamayı taşır, aramayı arama niyeti taşır. Trafiğin ~%80'i ana sayfa.
  - Kalan açıklamalar: videolar birbirini beslemiyor (bitiş ekranı payı %0,1) ve kitle kimliği dağınık. Şerit denemesi ikisini sınıyor (`analiz/tahminler.md` Ş1–Ş2, sonuç 13 Aralık).
  - **Kanal denetimi (26 Kasım): ceza yok.** İhtar, kısıtlama, özgün olmayan içerik uyarısı yok; "değiştirilmiş içerik" ayarı gösterimi açıklamıyor. Kanalın haftalık gösterimi Sisifos'tan sonra her hafta yarıya yakın düşüyor (158 B → 64 B → 34 B); yeni videolar bu havuzda 48 saatte 2–3 B alıyor. Ayrıntı: `analiz/2026-11-26-narkissos-48saat.md`.
  - Video video kayıt: `kanal/OLCUTLER_GECMIS.md` ve `analiz/`.

## Teknik notlar ve tuzaklar
Projeye özel tuzaklar (SwiftShader, motor ayrıntıları, ses sentezi, kurulumsuz araçlar): `kanal/TEKNIK.md`.
- **Playwright:** `require('playwright')` her yerden çalışır. `NODE_PATH` ayarlanmaz (bozuyor), `playwright install` çalıştırılmaz.
- **Süreçler:** PID ile durdurulur, `pkill -f` kullanılmaz. Uzun render ve miks arka planda, uzun `timeout` ile.
  - İki iş aynı çekirdekleri paylaşırken öncelikli olan için ötekine `kill -STOP` / `-CONT`.
- **Ara parçalar ve render önbelleği** (`.parts*/`) iş bitince silinir; disk payı sınırlı.
  - Bitmiş video depoya girmez (`.gitignore`: `*.mp4`; 27 Kasım'da çıkarılanlar ve geri alma: `kanal/arsiv/cikarilan_videolar_2026-11-27.md`). Teslim kopyasının kalıcı yeri kullanıcının Drive arşivi.
- **file:// görselleri WebGL tuvalini kirletir:** render ve kare araçları yerel http sunucusuyla çalışır (`dorian-gray/tools/sunucu.js`).
- **Belirlenimcilik:** `Math.random` yerine tohumlu gürültü; işçiler arası aynı kare.
- **Sözdizimi denetimi:** `node -e "new Function(require('fs').readFileSync('dosya.js','utf8'))"`. Render işçileri sayfayı başta yükler; ortadaki değişiklik yalnız sonraki render'a geçer (gerekirse `ONLY=` ile parça).
- **Yeni videoda `film.js` Lale'den alınır.** Milton ve Dorian'ın `txt()`'si sola hizalı künyenin panelini kaydırıyordu; düzeltme `softBand`.
- **Fontlar:** `sisifos/fonts.css`, `orfeus/fonts.css` (Türkçe karakterli woff2 depoda).

## Depo dizini
| Yer | Ne |
|---|---|
| `stanford/` | Stanford Hapishane Deneyi, 1971 (ekran motoru `lib/ekran.js`: 1971 kapalı devre monitörü + belge kâğıdı; yön usulünün dördüncü videosu, senaryodan önce kanca araştırması `arastirma/`; telefon bandında tonlu müzik denetimi `tools/muzik_denetim.py`; bölüm çekiminin içine cümle yaması `tools/build_vo.py` + `vo/yama/`) |
| `cernobil/` | Çernobil'in çayı, 1986 (gazete baskısı motoru `lib/baski.js`: tram + tek renk; Milliyet arşivi aracı `tools/arsiv.py`; yön usulünün üçüncü videosu) |
| `lale-cilginligi/` | Lale Çılgınlığı (gravür + yalnız laleler el boyaması; Türkçe boşluk ölçütüyle seçilen ilk video; Fable'ın izleyici okuması; en yeni `film.js`) |
| `dorian-gray/` | *Dorian Gray'in Portresi* (karma üslup: gravür + yalnız portre yağlıboya; en yeni tam hat: film, müzik, kapak, render) |
| `narkissos/` | Narkissos → narsisizm (vazo; cümle düzeyinde hizalama; **ilk dikey Shorts hattı**) |
| `mary-stuart/` | Mary Stuart ve I. Elizabeth (sessiz film; seslendirme yaması `tools/yama_vo.py`) |
| `ran/` | Kurosawa, *Ran* (mürekkep; ilk film videosu; gerçek görsel araları) |
| `kafka/` | *Dönüşüm* (ağaç baskı) |
| `ikaros/` | İkaros (serigrafi afiş; kurulumsuz ses ve hizalama araçları) |
| `milton/` | *Kayıp Cennet* (gravür motoru, `lib/film.js` çekim sistemi, `tools/`, `lib/acts/KILAVUZ.md`) |
| `prometheus/`, `sisifos/`, `orfeus/` | vazo ve kâğıt kesme motorları; `sisifos/README.md` komutlar, `sisifos/yayin.md` |
| `cumhuriyet/`, `29-ekim/`, `cumhuriyet_kapak/` | 29 Ekim videosu (bayrak çizimi, donma denetimi `tools/donma.py`) |
| `shorts-sart/` | dikey mitoloji Shorts serisi "Şart" (Narkissos, Gılgamış): filmin sesinden kesit, dikey mercek ya da dikey kil sahneleri, Shorts'a özel müzik; `README.md` hat |
| `gunluk-shorts/` | Şarlken, Medici (Python motoru); dersler `DERSLER.md` |
| `analiz/` | Studio analizleri, konu taramaları, `tahminler.md`, **`2026-11-22-genel-karsilastirma.md`**, `2026-11-17-kanal-ortalamasi.md` |
| `araclar/` | `talep/` (talep ve iki dil), `analiz/` (tempo, elde tutma), `hareket/`, `kapak/odak.py` ve `rakip_akis.py`, `lemo/KATALOG.md`, `efekt/KAYNAKLAR.md` (dış depolardan geçiş, parçacık, 2.5D kamera tarifleri), `ASSETS.md`, `ADAYLAR.md` |
| `kanal/DURUM.md` | **durum panosu:** hangi iş hangi dalda, hangi aşamada, sıradaki adım |
| `kanal/` | `logo/` kanal kimliği (avatar, kapak, filigran, logo hareketi; `KIMLIK.md`, 26 Kasım) · bu dosyadan taşınan ayrıntı: `DERSLER.md` (video video dersler), `OLCUTLER_GECMIS.md`, `KANAL_YONU.md`, `KAPAK_DERSLERI.md`, `KAPAK_SISTEMI.md`, `HASSASIYET.md` (simge listesi), `TEKNIK.md` (projeye özel tuzaklar), `hatirlaticilar/`, `KURUL_YONTEMI.md` (arşiv), `arsiv/` (ayrıntılı eski depo tablosu ve iş akışı) |
| `.claude/skills/` | `yonetmenlik`, `cizim`, `karakter`, `ses`, `render`, `lisans-kontrol`; `cinecode` (yalnız `/cinecode` ile çalışır; kanal videolarında başvuru kütüphanesi) |
| kök dizin | eski Navitas kahve Story'si; kanalla ilgisiz |

## Bekleyen öneriler (kullanıcıdan)
- Psikolojik anlatım (Zweig, Dostoyevski): tek bir karar anı ve onu yaşayanın iç dünyası, kendi sözlerinden.
- Kendi sesini klonlamak (ertelendi): önce hızlı klon ve Emrullah'la kör karşılaştırma; ses değişimi yeni bir videoyla yapılır.
- Animasyon hiç durmasın.
- Prometheus'tan köprüler: *Frankenstein* ("Modern Prometheus"), *Oppenheimer* (*American Prometheus*).
