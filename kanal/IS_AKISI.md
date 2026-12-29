# İş akışı (ayrıntı)

> CLAUDE.md'den taşındı (13 Aralık 2026, sadeleştirme; kullanıcının onayı). Metin aynen; CLAUDE.md'de kısa özeti ve bu dosyaya işaret var. Eski tam metin: `kanal/arsiv/CLAUDE_2026-12-13.md`.

## İş akışı

> **22 Aralık:** aşağıdaki adımlar neyin sırayla gerektiğini ve bizde nerede hata çıktığını anlatır; nasıl yapılacağı yapana açıktır. 7, 8 ve 11. adımlar (üslup, animasyon, kapak) `film-turu` becerisindeki döngüyle yürür. 48. saat ölçümü kalktı, tahminler 7. günde doldurulur.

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
   - **Tempo tahminleri:** 3 sınanabilir tahmin **yayından önce** `analiz/tahminler.md`'ye yazılır, 7. günde doldurulur.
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
    - **Her filmin sonunda tek cümlelik sesli abone çağrısı olur** (kullanıcı, 29 Aralık; Truva'dan beri atlanmıştı). Filmin son sözüne binmez: film biter, sonra o filmin kendi malzemesiyle 12-15 saniyelik ayrı bir kart gelir; içinde abone öğesi ve sıradaki video için yer ayrılır. Metni asıl seslendirmeyle birlikte okutulur. Örnek: `ankara/film/n_kapanis.py`, `ankara/ses/kapanis_ses.py`, `ankara/film/kapat.py`.
    - **Videolar birbirine bağlanır:** bitiş ekranında anlatımın adını verdiği video kalır, ikinci öğe aynı şeritteki komşu video ya da oynatma listesi olur; sabit yorum da ona bağlanır. Yeni video yayına girince bir önceki videonun bitiş ekranına eklenir. (27 Kasım öncesi bitiş ekranı payı %0,1.)
    - Üç kopya:
      - YouTube için yüksek kalite (≤ 400 MiB, `SendUserFile` sınırı);
      - telefon için H.265 küçük kopya (`libx265 -crf 26–33 -tag:v hvc1`, BT.709, `-c:a copy`);
      - gerekirse ≤ 50 MB'lık parçalar.
    - Uygulamada 100 MB'ı aşan dosyada indirme düğmesi çıkmayabilir.
    - İnce taramalı gravürde CRF kopyası şişer; 100 MB altı kopya iki geçişli sabit bit hızıyla üretilir (Lale: `-b:v 1150k`, 2 pass).
    - **Teslim denetimi (13 Aralık, kullanıcının onayı): betik geçmeden teslim yok.** `python3 araclar/denetim/teslim_denetimi.py VIDEO_KLASORU --video YOUTUBE_KOPYASI.mp4 --md teslim_denetimi.md`. Ölçülebilir kuralları tek seferde sınar: ilk ve ikinci cümle, başlık ≤ 45 karakter ve aday sayısı, kapak yazısının başlığı tekrar etmemesi, başlık ve kapak yazısında kelime tuzakları (`kanal/HASSASIYET.md` sonundaki liste), −14 LUFS ve ≤ −1 dBTP, 1920×1080 30 fps H.264+AAC BT.709, ses dili etiketi, ≤ 400 MiB, kapak 1280×720 JPG < 2 MB, SRT (sıra, biçim, okunma hızı, metnin `alt`'a eşitliği, sesle örtüşme), alt bant; `tempo_kontrol.py` ve `tts_alt_denetim.py`'yi de çağırır.
      - Sonuç KALDI ise teslim yok. UYARI teslimi durdurmaz, bakılır. ATLANDI olan denetim girdisi verilerek yeniden koşulur.
      - Tavsiyeden gerekçeli sapma klasördeki `denetim.json` → `sapmalar` ile yazılır (SAPMA görünür; neden `uretim_plani.md`'ye de); esnemez denetim (kelime tuzağı) sapmayla geçmez.
      - Projeye uyarlanmış `tools/alt_bant.js` yoksa alt bant elle ölçülür ve `denetim.json` → `alt_bant`'a kanıtıyla yazılır.
      - Rapor `teslim_denetimi.md` olarak video klasörüne girer.


- **Donuk plan denetimi (16 Aralık):** `araclar/denetim/donuk_kare.py` teslim denetimine bağlandı (UYARI). Ardışık kareler arasında en çok değişen hücre bile eşiğin altında kalırsa ≥ 1,5 sn "donuk aralık", hareket ortasında sıfır fark "takılma" sayılır. Render'dan sonra da tek başına koşturulabilir; "animasyon hiç durmasın" önerisinin ölçüsü. Fikir edit-motoru'ndan (lisanssız depo; kod alınmadı).
