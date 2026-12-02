# Seneca: seslendirmeden önce senaryo okuması (Fable, 2 Aralık 2026)

Okunan: `senaryo.json` (87 cümle, 1000 kelime; 1,9 kelime/sn ile ≈ 8:46), `uretim_plani.md` (§1 kullanıcının okumasıyla yenilenmiş hâli), `BRIEF.md`, `RAPOR.md`, `kaynak/metin/README.md` ve `kaynak/metin/*.txt` (01–05, 07, 08, 13 tam; 09–11 ilgili bölümler; 06 ve 12 başlık ve arama düzeyinde), `CLAUDE.md`, `kanal/BAKIS.md`, `kanal/HASSASIYET.md`, biçim için Epiktetos'un okuması.
Puan yok. Her madde bir iddiadır; yönetmen doğrular ve karar verir.

**Baktıklarım ve bakamadıklarım**
- Okuma Paulina gözlü ilk taslakla başladı; senaryo okuma sırasında yeniden üretildi (göz: Seneca'nın kendi kalemi, karşıt Neron, Paulina ayna). Aşağıdaki her madde **yeni** metne göre. Not: `revizyon` alanı hâlâ "rev1" diyor; iki ayrı metin aynı etiketi taşıyor, "rev2" yapılmalı. A09'un kaynak notu da eski ("Paulina adıyla F07'de"; oysa A03 artık adını veriyor).
- Her olgu cümlesini depodaki satır numaralı metinle karşılaştırdım (`dosya:satır`).
- **`kaynak/DOGRULAMA.md` yok.** Senaryonun A06 ve H04 notları ona atıf yapıyor. Şu olguların depoda satırı yok, bellekten doğru görünüyor ama K2'de yazılmalı: Tacitus'un *Annales*'i ~50 yıl sonra yazdığı (A06, H02; depoda yalnız "c. 56–c. 120", `01:002`), son dikte metninin bugün kayıp olduğu (H04), Korsika (B01; antik metinlerde ad yok, yalnız Stewart'ın dipnotu `12:185`, README eki), Marcus'un 161'de tahta çıkışı (C05, H09), öğüt kitaplarının ne zaman yazıldığı (H07, bkz. E7).
- Dio'nun Yunancasını göremedim (README: alınamadı). YouTube'un kendine zarar politikasını bu oturumda açıp okumadım; o konudaki maddeler bellekten.
- `tts_alt_denetim.py` çalıştırdım: yalnız yedi yıl yazımı farkı, hepsi bilerek.

Süre hesabı (1,9 kelime/sn): Kanca 0:00–1:06 · Hoca –1:58 · Ayna –2:43 · Servet –3:45 · Gitmek –5:04 · Son gece –6:48 · Paulina –7:52 · Görüntü –8:46. Plan "~100 cümle, 11–13 dk" diyor; gerçek 8:46. Kusur değil; bölüm damgaları ve tahminler buna göre yazılsın. Seneca 6:34'te ölüyor; ardından 2:12 (filmin dörtte biri) var (bkz. E6, Ö9).

---

## Engelleyiciler (seslendirmeden önce düzeltilmeli)

### E1. G05: cümlenin öznesi Neron duyuluyor; söylenti Paulina hakkında
- **Sorun:** "…bir söylenti aktarıyor: Neron acımasızken ölümün şanını istedi, umut doğunca hayatın tatlılığına yenildi." Kulakta özne "Neron": ölümün şanını isteyen ve hayata yenilen Neron olur. 23 kelimelik cümlede Paulina'nın adı hiç geçmiyor. Bu, Paulina'nın "ayna" olduğu tek cümle; anlaşılmazsa G06 da boşa düşer.
- **Kanıt:** `01:315-318`; Latince `09:082-084` ("donec implacabilem Neronem timuerit, famam sociatae cum marito mortis petivisse").
- **Öneri:** "Roma'da bir söylenti dolaşıyor: Paulina, Neron'dan korktuğu sürece kocasıyla ölmenin şanını istedi; kurtulma umudu doğunca hayatın tatlılığına yenildi. Tacitus bunu aktarırken bir not düşüyor: halk hep en kötüsüne inanır."

### E2. F04–F10: "ölüm emri" ile "kendi eliyle" arasındaki bağ söylenmiyor
- **Sorun:** F04 "bir yüzbaşı ölüm emrini bildiriyor", F08 "Paulina: o da ölmeye karar vermiş", F10 "bir bıçakla kollarını açıyorlar". İlk kez duyan izleyici şunu çözemez: idam mı edildi, kendini mi öldürdü, askerler nerede? "O da karar vermiş" Seneca'nın da karar verdiğini ima ediyor; oysa emir aldı. Bu aynı zamanda hassasiyet çerçevesi: olay bir intihar değil, imparatorun emrettiği bir idam biçimi; bunu anlatım bir kez söylemeli.
- **Kanıt:** Kaynak bağı kendisi veriyor: Lateranus'a "kısa ölüm seçimi bile" tanınmadı (`01:253-254`, Latince `10:150` "mortis arbitrium"); Neron "Seneca gönüllü ölüme hazırlanıyor mu" diye soruyor (`01:276`, `10:167`); yüzbaşı "son zorunluluğu" bildiriyor (`09:056-057`). Paulina için Latince "sibi quoque destinatam mortem" (`09:070`): "karar verdim" değil, "ölüm bana da yazıldı".
- **Öneri:** F04 "Yine o kır evi, aynı gece. Bir yüzbaşı emri bildiriyor: Seneca ölecek. Roma'da soylulara tanınan tek ayrıcalık şu: nasıl öleceğini kendisi seçer." · F08 "Paulina cevap veriyor: kendisi de ölecek."

### E3. A04 ve F04: Tacitus'un sırası sıkıştırılırken yanlışlanıyor
- **Sorun:** A04 "Askerler evi sarıyor. **Getirdikleri** ölüm emrini öğrencisi göndermiş." Evi saran subay ölüm emri değil bir **soru** getiriyor (komplocuyla ne konuştun?); Seneca cevap veriyor, subay Neron'a dönüyor, ölüm hükmü ikinci gelişte bir yüzbaşıyla geliyor. F04 "Yine o akşam yemeği": ikinci gelişte hâlâ sofrada oldukları kaynakta yok.
- **Kanıt:** `01:263-268` (ilk geliş, soru, sofra), `01:270-278` (cevap, Neron'a dönüş, hüküm), `01:283-284` (yüzbaşı).
- **Öneri:** A04 "Askerler evi sarıyor. Gece bitmeden bir ölüm emri gelecek; gönderen, o öğrenci." F04 için E2'deki cümle ("yine o kır evi, aynı gece").
- **Fırsat (isteğe bağlı, +6 sn):** Seneca'nın o soruya cevabı başlığın sorusuna kaynağın içinden bir cevap: "Neron benim yaltaklanmamı değil, açık sözümü daha çok görmüştür" (`01:273-274`). Göz "Seneca'nın kendi savunması" ise bu onun son savunması.

### E4. A06 ile F19 çelişiyor: "vasiyetini yazmak için tablet" ↔ "yıllar önce vasiyetine eklemiş"
- **Sorun:** A06 Seneca'ya o gece vasiyet yazdırmak istiyor; F19 vasiyetin yıllardır var olduğunu söylüyor. Latince "poscit testamenti tabulas": **vasiyet tabletlerini** istiyor (var olan vasiyetini). İki çeviri ayrılıyor; RAPOR "K2'de anlatım Latinceye göre kurulur" demişti, senaryo Church & Brodribb'in yorumunu almış.
- **Kanıt:** `09:059`; `02:046` (Jackson "the tablets containing his will") ↔ `01:286`; vasiyetin önceden yazıldığı `01:328-330`, `09:091-092` ("codicillis praescripserat").
- **Öneri:** "Tarihçi Tacitus anlatıyor: Seneca vasiyet tabletlerini istiyor. Vermiyorlar." ("Elli yıl sonra yazan" kancadan çıkar, H02'de zaten sahnesi var; 9 kelimelik çekince kancanın ortasında fiili geciktiriyor.)

### E5. Okumanın sorusu tek kefeli: "cesaret mi, ortaklık mı?" diyor, cesaret tarafına tek olay yok
- **Sorun:** Kullanıcının rahatsızlığı "zorbayı yumuşatmak için kalmak: cesaret mi, ortaklık mı". F18 "içeriden yumuşatabileceğine **inandı**" diyor. Ama film Seneca'nın Neron'u bir kez bile frenlediğini göstermiyor: cenaze konuşması, kitap, cinayet mektubu, servet. Kefede yalnız ortaklık var; H08'in "hüküm açık" sorusu izleyiciye kapalı gelir, F18'deki "inandı" da dayanaksız iç dünya olur (kendi sözü yok).
- **Kanıt:** Tacitus XIII.2 depoda ve senaryoda kullanılmamış: "yeni cinayetlere gidiliyordu; Burrus ile Seneca karşı durmasa" (`01:025-030`). Merkezin K1 notu da bunu anmıştı (plan §4: "ilk yıllarda Neron'u frenleyen o").
- **Öneri (B09'dan sonra ya da C03'ün ardına, C04'ün yerine):** "Tacitus'a göre ilk yıllarda sarayda yeni cinayetleri iki kişi durduruyor: Seneca ve muhafız komutanı." Yan kazanç: E02'nin "öteki danışmanı" artık tanıdık biri olur (şu an "öteki" neye göre, belli değil). E02: "Milattan sonra altmış iki. O komutan ölüyor. Saray Seneca'ya kapanmaya başlıyor."
- **F18:** "on altı yıl boyunca inandı" filmin kendisiyle de çelişiyor: on üçüncü yılda gitmek istiyor (E03), on beşincide yine (E11). Öneri: "Bence Seneca yıllarca bir zorbayı içeriden yumuşatabileceğine inandı. O gece, o inancın faturası geldi."

### E6. F01: yeni okumada cevapsız kalan ve kullanıcının "klişe" dediği soruyu soruyor
- **Sorun:** "Yazdığı hayatı bir gece yaşayabilecek mi?" eski F18'in ("bir geceliğine yaşadı") kurulumuydu. Yeni F18 başka bir şey söylüyor; soru açık kalıyor ve "iyi ölüm her şeyi temize çıkarır mı" çerçevesini geri getiriyor (plan §1: klişe). Gözü kapalı da soyut: "yazdığı hayat" bir buçuk dakika önceki D08'e bakıyor.
- **Öneri:** "Neron hocasını nasıl bırakır?" Cevabı olay (ölüm emri), başlıktaki "bırakamadı"yı ters çevirir, bölümün hepsine yeter.

### E7. H05–H07: bitişin üç cümlesi ilk duyuşta çözülmüyor, biri olguda sallanıyor
- **H05 "zorbanın sofrasındaki hoca":** film Seneca'yı hiç Neron'un sofrasında göstermedi; Dio tersini söylüyor (öğrencisiyle aynı sofrada yemekten muafiyet istemiş, `03:029-030`). Görüntü filmde görülmüş bir şey olmalı.
- **H06 "yalnızca birincisinin kitapları":** iki görüntü aynı adam; "birincisinin kitapları" ne demek? Üstelik H07 rafta sarayın **olmadığını** söylüyor; H06 ise rafta saraydaki hocanın kitaplarının olduğunu. İkisi birbirini siliyor.
- **H07 "o öğütlerin yazıldığı saray":** H06'nın örneği "zamanını boşa harcama" en çok Mektup 1'dir (`08:015-027`); mektuplar saraydan çekildikten sonra yazıldı (senaryonun kendi E09'u: "bu yıllardan bir mektubunda", yani 62 sonrası). "Öğütler sarayda yazıldı" her öğüt için doğru değil (tarihler depoda yok; bellekten).
- **A08 ile H05 aynı çifti kurmuyor:** A08 "yoksulluğu yazan zengin mi, zorbanın hocası mı" (ikisi de suçlama); H05 "saraydaki hoca ve buhardaki adam". D2 sorulduğu terimlerle kapanmıyor.
- **Öneri:** A08 "Hangi görüntü?" (iki kelime; gerisini film gösterir.) · H05 "Elde iki görüntü kalıyor: bir zorba için yazan el ve buharın içindeki yaşlı adam." · H06 "Bugün raflarda onun öğütleri satılıyor: sakin ol, zamanını boşa harcama." · H07 "O öğütleri yazan adamın on altı yılı ise rafta yok."

### E8. "Yazıcılarını çağırıyor" (F13): bugünkü Türkçede yazıcı = printer
- **Öneri:** "Sonra kâtiplerini çağırıyor ve onlara uzun uzun yazdırıyor." (README de "kâtip" diyor.)

### E9. H08: son soru dilbilgisinde tökezliyor
- **Sorun:** "Kötü bir yerde, onu düzeltmek için kalan biri, hangi gün ortağı olur?" "Onu" neyi, "ortağı" neyin? İnsan bir yerin ortağı olmaz. Filmin son sorusu iki kez dinlenmeden anlaşılmıyor; "Peki sen?" deyip üçüncü kişiyle devam ediyor.
- **Öneri:** "Peki sen? Düzeltirim diye kaldığın yerin, hangi gün ortağı olursun?"

---

## Öneriler

### Kanca ve kapak vaadi

**Ö1. Kapak A (0:00–0:12) yerinde; adlar 0:09–0:12'de geliyor.** İlk 10 saniyeye sığması için A01–A02 tek cümle olabilir: "Roma, milattan sonra kırk dokuz. Filozof Seneca'ya bir öğrenci getiriliyor: on bir yaşında bir çocuk. Adı Neron." (≈ 0:00–0:09.) "Sürgünden yeni dönmüş" kancadan çıkar; B01–B03 zaten anlatıyor. "Yeni bir hoca"daki "yeni" kaynakta yok. Yaş doğru (15 Aralık 37, `04:073-074`); plan kapak A'da "12 yaşındaki" diyor, senaryonun 11'i doğru, plan düzeltilsin.

**Ö2. Kapak B'nin vaadi 0:15'te değil 0:26–0:32'de (A05); masalar 2:56'da (D03).** A05 ayrıca sahneyi bölüyor (askerler kapıda → geçmiş zamanlı kimlik cümlesi → tabletler). Öneri: A05'i kaldır, vaadi A03'e göm ve kapağın fiilini kullan: "On altı yıl sonra. Yoksulluğu öğütleyen o filozof artık Roma'nın en zengin adamlarından biri. Kır evinde, karısı Paulina ve iki dostuyla akşam yemeğinde." (≈ 0:09–0:21; görüntüde masa dizisi bir saniye görünebilir.) "Yoksulluğu öven kitaplar" için depoda en yakın dayanak `05:052-053` ve Dio `03:023`; "öğütleyen" hem kapakla hem bunlarla daha uyumlu.

**Ö3. Kancanın kuyruğu (A08–A10, 0:47–1:06) art arda üç olaysız cümle:** soru, bakış, soru. Hikâye 1:06'da başlıyor (kural ~0:45). Ö1, Ö2, E4 ve A08'in kısalması ile kanca ≈ 0:50'ye iner. Köprü cümlesi yok; bu iyi.

**Ö4. A09: göz "Seneca'nın kalemi" ama cümlede kalem yok; "ölüm gecesine değil" de filmin oranıyla çelişiyor** (ölüm gecesi + sonrası 5:04–8:10, filmin %35'i; film o geceyle açılıp kapanıyor). Öneri: "Ben bu hikâyede Seneca'nın kalemine bakıyorum: on altı yıl boyunca bir zorbanın yanında yazdıklarına." Görülecek bir nesne verir ve filmin omurgasını tek ipe dizer: övgü kitabı (B02), cenaze konuşması (B08), ayna kitabı (C01), cinayet mektubu (C08), kendi savunması (D05), son dikte (F13), kayıp metin (H04), raf (H06).

**Ö5. A07 ilk duyuşta ağır** ("bırakabileceği tek şeyin, ama en güzelinin, hayatının görüntüsü olduğunu"; üç tamlama iç içe). Senaryo E03'te Tacitus'un dolaylı sözünü zaten "diyor" ile veriyor; aynısı: "Dostlarına dönüyor: Size bırakabileceğim tek şey kaldı, diyor; ama en güzeli: hayatımın görüntüsü." (`09:060-061`.)

**Ö6. Planın iki arama vaadi senaryoda yok:** "stoacı/stoacılık" ve "yaşamın kısalığı" hiç geçmiyor (plan §2: tek cümlelik tanım ve tanıma işareti). H06'nın rafı da kancada ekilmemiş. Öneri: A01'de "Stoacı filozof Seneca'ya…" ve H06'daki "zamanını boşa harcama" yeter; raf kancaya girmesin, sonda sürpriz kalsın.

**Ö7. Başlığın cevabı olay olarak var (E03–E05, E11), en iyi cümlesi E04.** Ama aynı gerekçenin G03'te geri döndüğü duyulmuyor: Neron Seneca'yı "gidersen benim zalimliğimi konuşurlar" diye bırakmıyor (`01:215-217`), Paulina'yı da "zalimliğinin kötü ünü büyümesin" diye yaşatıyor (`01:313-314`). İkisi aynı adamın aynı hesabı; karşıt Neron'un tek cümlelik portresi. G03 öneri: "Nedeni tanıdık: Neron zalimliğinin daha çok konuşulmasını istemiyor. Hocasını bırakmadığı gün de bunu söylemişti."

### Kaynağın söylediğinden fazlası ya da azı

**Ö8. D02 "Bir senatör mahkemede bağırıyor":** Suillius yargılanan taraf; sözleri Seneca'ya başkalarınca **taşınıyor** (`01:055-063`, `01:075`). "Mahkemede bağırma" yok. Suçlayanın kendisi sanık ve Seneca'nın düşmanı; Dio'ya "geç" kaydı düşülürken buna hiçbir kayıt düşülmemiş. Öneri: "Yargılanan yaşlı bir senatör herkese soruyor: Hangi felsefeyle, dört yılda üç yüz milyon sesters?" ("Sestertius" yerine tts'te "sesters": Emrullah için daha güvenli.)

**Ö9. Paulina bölümü Tacitus'un sırasında değil ve kahraman öldükten sonra 64 saniye sürüyor.** Tacitus kurtarılışı Seneca'nın zehrinden **önce** anlatır ("Seneca interim", `01:313-320` → `01:320`); senaryo notu da bunu kabul ediyor (G02). Paulina artık göz değil ayna; "hikâye bitince izleyici gider". Öneri: sırayı kaynağa döndür: F12 (öteki odaya) → F13 (dikte) → **G02–G04** (öteki oda: emir, sargı) → F14–F17 (zehir, buhar, ölüm) → **F19 → F18** → G05–G06 (söylenti ve ayna) → G09 → H. "Ya Paulina?" (G01) gerekmez. Ölümden sonra kalan Paulina süresi ≈ 20 sn olur.

**Ö10. F18 ile F19'un yeri:** kurye yargısı (F18) ölüm ile yakılma arasına sıkışmış; olay bitsin, yargı sonra gelsin (F19 → F18).

**Ö11. G04 "Paulina'nın bilgisiyle mi, bilinmiyor":** Latince "incertum an ignarae" (`09:082`): kendinde olup olmadığı belirsiz. "Bilgisiyle mi" kulakta bürokratik ve bulanık. Öneri: "Askerlerin isteğiyle köleleri kollarını sargıyla bağlıyor. Paulina o sırada kendinde miydi, Tacitus bilmiyor." ("Kollarını sarıyor" tek başına "sarılıyor" ile karışıyor: E05, F07, F05/F12 "sarsıl-" ile birlikte aynı kökten beş fiil.)

**Ö12. G06 Paulina'ya oturmuyor:** "söylediği gibi yaşamamak" kocasının suçu; Paulina'ya söylenen "öleceğim dedi, yaşadı". Cümle soyut ve "bir okumaya göre" kimin okuması belli değil (kuryenin; üçüncü bir gizli "ben"). Olgu olarak söylenebilir: "Söz başka, yapılan başka: Roma aynı suçlamayı önce kocasına yöneltmişti."

**Ö13. F07:** "yaşamasını söylüyor" çıkarım; Tacitus'ta yasını sonsuza dek taşımamasını istiyor. Asıl kayıp: "iyi geçmiş bir hayat" değil **"erdemle geçmiş bir hayat"** (`09:069` "vitae per virtutem actae"). D07'de "ben bilge değilim" diyen adam son gece hayatına erdemli diyor; söylem-eylem okumasının kaynaktaki en iyi cümlesi yumuşatılmış. Öneri: "Sonra Paulina'ya sarılıyor. Yasını ömür boyu taşımamasını, erdemle geçmiş bir hayatın hatırasıyla avunmasını istiyor."

**Ö14. F10 "Aynı anda, bir bıçakla kollarını açıyorlar":** "kollarını açmak" Türkçede kucak açmaktır; F07'deki sarılmanın hemen ardından ilk duyuşta yanlış anlaşılabilir. Kaynağın dili "eodem ictu brachia ferro exolvunt" (`09:073-074`). İki seçenek, ikisi de tek sefer ve tarifsiz: (a) "Tek bir darbeyle ikisi de kollarına demiri vuruyor." (b) "Aynı anda, aynı bıçakla damarlarını açıyorlar." (b) daha açık ama yöntemi daha çıplak söyler; karar yönetmende.

**Ö15. E10:** "gidip geliyor" Gummere'nin ifadesi ("comes and goes", `08:091`; Gummere TR'de 2039'a kadar korumalı, RAPOR). Latince "spiritum illius in meo verti" (`09:281`). "Onun için" kulakta "bu yüzden" duyulur. Öneri: "Seneca yazıyor: Biliyorum, onun soluğu benimkine bağlı. Onu kollamak için kendimi kollamaya başladım."

**Ö16. E11–E12:** Tacitus ikisini de çekinceyle veriyor ("ferebatur", "tradidere quidam", `10:132-134`); senaryo ilkini olgu, ikincisini "kimi yazarlara göre" yapıyor. Tek çekince başa: "Milattan sonra altmış dört. Anlatılana göre Seneca bir kez daha izin istiyor: uzak bir kır evine çekilmek. Yine bırakılmıyor. Neron onu zehirletmeyi deniyor; Seneca artık yalnızca yabani meyve yiyor, dereden su içiyor." (Zehri Tacitus XV.60'ta kendi ağzıyla olgu sayıyor, `01:258-259`.)

**Ö17. E03 "On dört yıldır":** Tacitus "on dördüncü yıl" diyor (`10:080-081`); 49'dan 62'ye on üç yıl. Yorumcu sayar. "Bu, yanındaki on dördüncü yılım, diyor."

**Ö18. Küçükler:**
- C02 "ilk cümlesi şöyle" diyorsa aslına yakın olsun: "Merhamet üzerine yazmaya karar verdim, Neron Sezar; sana ayna olayım diye." (`11:067`.)
- D08 "çok gerisinden": neyin? "Erdemin çok gerisinden, aksayarak da olsa." (`05:043-044`.)
- D06 "karının küpeleri": metin Paulina'yı kastetmiyor (not doğru), ama izleyici Paulina'yı düşünecek; görüntüde Paulina'ya küpe takılmasın.
- H02 "geliyor ve duruyor": Tacitus'un durduğu kaynakta yok; H03 ile birleşsin: "Elli yıl sonra Tacitus masasında bu geceyi yazıyor. Seneca'nın yazdırdıklarını aktarmıyor."
- B05'in cevabına Suetonius'tan bir olay var: annesi felsefeyi yasaklıyor, "hükmedecek birine zarar" (`04:061-062`). "Bir filozof bir çocuğa ne öğretir? Felsefe değil." Kapak A'yı inceltir; +5 sn, isteğe bağlı.
- F06 "kardeşini öldürdü": filmde kardeş hiç geçmedi; söz kaynağın, kalabilir.

### İlk duyuş, soyutluk, tekrar

**Ö19. C04–C06 art arda üç olaysız cümle (2:13–2:28):** C04 soyut ve gözü kapalı ("gücün büyüklüğünü merhametin gerekçesi yapıyor"), C05 soyut ("tahtta oturan bir filozof umudu" Türkçe de kurulmuyor), C06 köprü. Öneri: C04 yerine kitabın kendi görüntüsü: "Ve devam ediyor: Kılıcım kınında." (`07:030-031`, Latince `09:213` "Conditum…"; F03'teki "kılıçla bitirmek" ile kendiliğinden bağlanır.) C05: "Tahta gerçekten bir filozof ancak yüz yıl sonra oturacak: Marcus Aurelius." C06 çıkar; C07 "Ama" ile başlar.

**Ö20. Çekince ve atıf sayısı:** "Tacitus" 9, "göre" 8 kez. Bir sahnede birden çok olan yerler: Gitmek (E06 "Tacitus ekliyor", E07 "Tacitus'a göre", E12 "kimi yazarlara göre"), Paulina (G03, G05, G06, G07, G10: beş işaret). Öneri: E07 "Seneca teşekkür ediyor. Bir zorbayla her konuşma böyle biter, diye yazıyor Tacitus." deyip E06'daki adı düşür ("Nefretini sahte okşayışlarla örtmek onun huyuydu."). Paulina'da başta bir kez: "Sonrasını yalnız Tacitus'tan biliyoruz."; G03, G10'dan ad çıkar.

**Ö21. "O geç tarihçi" (D03, G07):** B02'de adsız tanıtılan biri bir buçuk ve altı dakika sonra "o" diye çağrılıyor; G07'de kimse hatırlamaz. Her seferinde kendi başına anlaşılsın: "Yüz elli yıl sonra yazan o tarihçi…". G07 kesilirse (aşağıda) sorun D03'e iner.

**Ö22. Tekrar eden kalıplar:** "X yıl sonra" yedi kez (A03, A06, B02, B03, C05, H02, H09); "ekliyor" üç (D08, E06, F06); "cevap veriyor" üç (D07, E04, F08). A06 ve C05'teki öneriler ikisini düşürür.

**Ö23. B03–B04 kancayı tekrar ediyor** (hoca getirildiğini A01'den biliyoruz). Tek cümle: "Sekiz yıl sonra imparatorun yeni karısı onu geri çağırıyor: oğlunu tahta hazırlıyor, ona ünlü bir hoca istiyor." B02 yeni okumada değerli (kalemin ilk işi: övgü, sonra utanç); kalsın.

### Hassasiyet

**Ö24. Yöntem "bir kez" değil, üç araç sırayla anlatılıyor** (F10 bıçak, F14–F16 zehir, F17 buhar). Hiçbiri tarif edilmiyor, kaynağın sırası bu, dram ölçüsü içinde. İki düzeltme: F16 "işe yaramıyor" ölümü başarılacak bir iş gibi kuruyor; kaynağın sözcüğü "frustra": "İçiyor. Boşuna; bedeni çoktan soğumuş." Ve E2'deki idam çerçevesi. Bölüm damgası, başlık, etiket ve kapakta "intihar" sözcüğü olmasın ("Seneca'nın ölümü"); açıklamaya "imparator emriyle idam; ara sahneler canlandırma" notu.

**Ö25. Birlikte ölüm:** anlatım yüceltmiyor; söylenti (G05) ve sargı (G04) dengeliyor. Tek riskli yer F09: eylemden hemen önceki son söz "sen ölümün onurunu seçiyorsun". Tacitus ikinci, soğuk bir gerekçe de veriyor: sevdiği kadını ardında hakarete açık bırakmamak (`01:300-302`). Öneri: alıntıyı çıkar: "Seneca karşı çıkmıyor." "Şan" sözcüğü G05'te söylentinin ağzından zaten geliyor (orada küçültücü).

**Ö26. Dinî okuma:** metin temiz (Jüpiter yok, karşılaştırma yok). Metinden doğan risk görüntüde: "öğrenci + akşam yemeği + öpücük + ölüm emri" dizisi kendi başına Yahuda okumasına açık (E05, A03–A04). Bölüm damgası "Son gece" kalsın, "son akşam yemeği" yazılmasın; E05 görüntüsü plandaki gibi omuzdan. Agrippina tek cümle (C07): yerinde.

**Ö27. Sayım:** "ben" iki kez (A09, F18) ✓; G06'daki "bir okumaya göre" gizli bir üçüncü (Ö12 ile kalkar). Adıyla anılan altı kişi ✓ (Seneca, Neron, Paulina, Tacitus, Sokrates, Marcus Aurelius). İkinci yarıda yeni ad yalnız Sokrates (F15, seri dikişi) ✓.

### Bitiş

**Ö28. H04'ten sonra beş olaysız cümle, 36 saniye** (H05–H09). Raf görülebilir bir sahne, bu iyi; E7 ve E9'daki kısaltmalarla ≈ 28 sn. H04 (kayıp metin) filmin en iyi vuruşu ve kalem okumasının doğal sonu; raf ona bağlansın: son yazdığı kayıp, öğütleri rafta, on altı yıl hiçbirinde yok.

**Ö29. "Ekranda":** son kelime, yani son 20 saniyenin içinde ✓. İki not: (a) bitiş ekranının 20 saniyesi 8:26'da başlar, yani H08'deki izleyici sorusu kartların altında kalır; ses bittikten sonra 6–8 sn kuyruk bırakılırsa soru temiz duyulur. (b) Marcus bölümü 22 Aralık'ta; 18–22 Aralık arasında "ekranda" denen video yok (48. saat ölçümü bu aralıkta). Merkeze soru: o dört gün ekranda ne duracak? Her iki günde de doğru kalan söyleyiş: "…Marcus Aurelius. Onun kendine yazdığı notlar serinin sıradaki bölümünde. Seri, ekranda."

---

## Film 30 saniye kısalacaksa (öncelik sırasıyla)
1. **G07 + G08** (Dio: "kimin kararıydı?"): Paulina gözü okumasından kalan yan dal; ≈ 13 sn.
2. **F09'un alıntısı** ("Seneca karşı çıkmıyor." kalır): ≈ 6 sn; hassasiyet kazancı da var.
3. **C04 ve C06** (soyut cümle ve köprü): ≈ 6 sn.
4. **D09** ("kendi eliyle yazmış bir adam"; D07–D08 zaten gösteriyor): ≈ 5 sn.
5. **A05** (vaat A03'e taşınınca) ve A08'in ikinci cümlesi: ≈ 8 sn.
6. Yedek: G10'un ikinci yarısı, B03–B04 birleşimi, H02–H03 birleşimi: ≈ 9 sn.
