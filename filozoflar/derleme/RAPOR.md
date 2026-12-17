# Derleme: "Filozofların bedeli" beş bölüm tek video (RAPOR)

Video sohbeti: `session_01DiDBPD6wmLgr4ner5CHKhA`, dal `filozof-derleme`, yazdığı tek yer `filozoflar/derleme/`.
Plan: `filozoflar/DERLEME.md` (kurgu kuralları 1–10). Yayın 4 Ocak 2027 pazartesi 18:00, teslim en geç 2 Ocak. Kredi harcanmaz.

---

## K1 Paketleme ve kurgu planı (3 Aralık)

### Talep kontrolü (`araclar/talep/talep.py`, 3 Aralık)
| Sorgu | İlk 10 medyan | Son 12 ay (sayı / medyan) | Not |
|---|---|---|---|
| filozofların hayatı | 364 B | 3 / 186 B | 4'ü Entelgraf (uzun belgesel). **Niyet tam bizim biçimimiz:** derli toplu, uzun anlatım |
| filozofların hayat hikayeleri | 364 B | 3 / 186 B | aynı raf; öneriler "filozofların ilginç hikayeleri", "filozof hikayeleri" |
| sokrates platon aristoteles | 292 B | 3 / 3,6 B | yeni videolar düşük: eski raf doygun |
| sokrates hikayesi (kontrol) | 292 B | 4 / 187 B | 1. bölümün kapısı |
| felsefe tarihi | 229 B | 1 / 186 B | niyet ders/sesli kitap ("felsefe tarihi 1", "ilahiyat"): yarı uyumlu |
| antik yunan filozofları | 132 B | 1 / 16 B | niyet ders özeti; iki bölümümüz Roma'da |
| stoacılık / stoacı filozoflar | 18 B | 13–15 / 23–54 B | **kirli:** ilk 10'un 10'u "Stoacı Filozof" kanalı, içerik "50 yaşından sonra bu 10 şeyi bırak" türü öğüt. Niyet bize uymuyor; yalnız etiket ve damga adı |
| stoacılık nedir | 82 B | 3 / 101 B | Epiktetos damgası için ikincil ifade |
| filozofların bedeli (seri adı) | 48 B | 1 / 72 B | öneri yok; ad kapı değil |
| felsefe belgeseli | 160 B | 3 / 6,6 B | yeni olana yer yok |
| sisifos (kanal kontrol satırı) | 71 B | 3 / 71 B | |
İngilizce yankı ("stoic philosophers"): ilk 10 medyan 275 B; Türkçede bu raf öğüt kanallarına kaymış.

**Okuma:** ana kelime **"filozofların hayatı"** (açıklamanın ilk cümlesi, dosya adı `filozoflarin-hayati.mp4`). Başlıkta tanıdık kapı "Filozoflar" önde. "Stoacılık" başlığa girmez (arama niyeti öğüt; CLAUDE.md 1c, Narkissos/Elizabeth dersi), etiket ve Epiktetos–Seneca–Marcus damgalarında kalır.

### Başlık adayları (≤ 45 karakter; art arda kalıp: Lale 31 Aralık "X: … alır mısın?", Stanford "X: … olur muydun?" → "X: sana soru" kalıbı kullanılmaz)
| # | Aday | Kar. | Elenme / not |
|---|---|---|---|
| 1 | **Filozoflar Fikirleri İçin Ne Ödedi?** | 35 | **seçilen.** Kapı önde, tek nefes, cevabı yarı tahmin ettiriyor (bir bedel) ama ele vermiyor (ne?), bağlamsız anlaşılıyor; serinin sorusunun üçüncü kişiden hâli |
| 2 | Düşüncen Sana Neye Mal Olur? Beş Filozof | 39 | serinin sorusu, ama kapı sonda ve "X? Y" Lale/Stanford'a yakın |
| 3 | Beş Filozof, Beş Bedel | 22 | liste; soru sormuyor |
| 4 | Filozofların Hayatı: Düşünmenin Bedeli | 38 | ana kelime tam, ama "X: …" kalıbı ve soru yok |
| 5 | Sokrates Kaldı, Aristoteles Kaçtı: 5 Filozof | 44 | Aristoteles başlığının tekrarı (25 Aralık) |
| 6 | Bir Fikir İçin Ne Kadar Ödersin? | 32 | kapı yok |
| 7 | Antik Filozoflar Düşünceleri İçin Ne Ödedi? | 43 | 1'in uzunu; "antik" kapıyı arkaya itiyor |
| 8 | Filozofların Hayatı: Zehir, Sürgün, Kölelik | 43 | Marcus'un bedeli listede yok; "kölelik" Aristoteles'te yanlış vaat |
| 9 | Fikri Yüzünden Ölen, Kaçan, Susan Filozoflar | 44 | üç fiil, tek nefes değil |
| 10 | Filozoflar Neden Kaçmadı? | 25 | Aristoteles kaçtı: yanlış |
| 11 | Sokrates'ten Aristoteles'e Filozofların Bedeli | 47 | uzun, seri adı kapı değil |
| 12 | Filozoflar Düşündükleri İçin Neyi Kaybetti? | 43 | 1'in ağır hâli |

### İki kapak taslağı (iki ayrı vaat; kapak sistemi aynen: yazı sol üst, figür sağ, Bebas fildişi, tek vurgu)
Başlık "Filozoflar… Ne Ödedi?" diye sorar; kapak merak açar, başlığın sözcüklerini tekrar etmez.
- **A, seçim zıtlığı: "BİRİ KALDI. BİRİ KAÇTI."** Vurgu "KALDI." kâsenin turuncusu (#E07E40, Sokrates kapağıyla aynı nesne rengi). Figür: Sokrates ¾, elinde mat pişmiş toprak kâse; filmin ilk karelerinden (A01, 0:00–0:05), Sokrates kapağının P070 karesinden **farklı** bir kare (akışta iki kapak aynı görünmesin). Vaat 0:00–0:06'da: "Kaçabilirdi. Kaçmadı." "Biri kaçtı"nın cevabı 36:52'de Aristoteles; merak videonun boyunca açık kalır (serinin labirent yapısı: ilk bölüm kalır, son bölüm kaçar).
- **B, bedel kataloğu: "İLKİ ZEHİRDİ"** Vurgu "ZEHİRDİ" aynı turuncu. Figür yok, yalnız kanıt nesnesi: kâse yakın planı, uzatılan el (menüde "kanıt nesnesi"). "İlki" bir dizi vaat eder (başlığın "ne ödedi?" sorusuna ilk cevap, öbür dördü merak). Vaat 0:00–0:05: "eline zehir dolu bir kâse veriliyor".
- İkisi de ilk beş saniyede karşılanıyor (aynı kanca). İkisi ayrı vaat: A bir seçim çatışması, B bir bedel listesi. Test ayrıca insanlı kapak / insansız nesne kapağını sınar (Marcus MA2 ile aynı soru, ikinci veri).
- Kapaklar K3'te gerçek film karesinden kurulur; test seti (küçültmeler, odak, rakip akış "filozofların hayatı"), simge ve kelime taraması K3'te. Kelime taraması şimdiden: "ZEHİRDİ" + kâse = içme vaadi değil, kaynaktaki olay; özendirme yok (Sokrates'te anlatı ayrıntısız). Rakip akış beklentisi: "filozofların hayatı" rafı mermer büst ve yağlıboya tablo.

### Açılış (DERLEME kural 4)
- **Seçilen (varsayılan): Sokrates'in kancasıyla doğrudan açılış.** 0:00.57 "Sokrates'in eline zehir dolu bir kâse veriliyor. Kaçabilirdi. Kaçmadı." İki kapağın vaadi ilk 6 sn'de karşılanıyor, hikâye köprüsüz başlıyor (CLAUDE.md: kancadan hikâyeye köprü sıfır cümle).
- **Önerilen ek (merkezin kararı): kancadan sonra tek bir seri levhası.** Sokrates'in kancası 0:39'da bitiyor, hikâye 0:41,5'te başlıyor; arada 2,3 sn boşluk var. Buraya 3 sn'lik "FİLOZOFLARIN BEDELİ · beş bölüm · 1 Sokrates" levhası. Gerekçe: 43 dakikalık derlemede izleyici yapıyı ilk dakikada öğrenir; TV izleyicisi (hedef kitle) için bölüm sayısı bir sözdür. Bedeli hikâyenin 3 sn gecikmesi. Müziğin o anda doğal bir kesiği yoksa (K2'de kulakla ve dalga biçimiyle bakılır) levha konmaz, ilk levha 2. bölümden önce olur.
- **Reddedilen: beş bedel anından sessiz ya da sesli dizi (~10–15 sn).** Sesli dizi mevcut seslendirmeden kurulabilirdi (Epiktetos "Kıracaksın", Seneca "gönderen, o öğrenci", Marcus "Sakın Sezarlaşma", Aristoteles "ikinci kez suç işletmeyeceğim") ve kredisizdir; ama hikâyenin başlangıcını ~0:55'e iter (tavsiye ~0:45), bağlamsız dört parça ilk 15 sn'de soyut okunur ve Sokrates'in kancası zaten iki kapağı karşılıyor. Merkez isterse K2'de denenir.

### "Ekranda" kesim noktaları (DERLEME kural 2; zamanlar bölümün `timeline.js`'inden)
Kural: "ekranda" cümlesi ve bitiş ekranı kuyruğu gerçek duraklamada kesilir; son soru kalır. Soru bittikten sonra ~2 sn müzik nefesi bırakılır, levhanın ilk saniyesinde söner.
| Bölüm | Kalan son cümle | Çıkan | Kesim (sn, bölüm içi) | Bölümün derlemedeki süresi |
|---|---|---|---|---|
| 1 Sokrates | F19 "Senden geriye ne kalacak, ve onu kim taşıyacak?" (729,4–732,6) | **F18** "Epiktetos'un hikâyesi bir sonraki bölümde, ekranda." (725,1–728,6) **ortadan** çıkar: F17 (Epiktetos'un el kitabı, köprü olarak kalır) → F19. Ek: 724,4–729,0 arası kesilir, ses 0,3 sn çapraz geçiş | 0–724,4 + 729,0–734,6 | ≈ 730 sn |
| 2 Epiktetos | H07 "…öfkeni nereye koyarsın?" (519,0–522,9) | H08 "Nero'nun öğretmeni Seneca'nın hikâyesi ekranda. Ölüm emrini ona öğrencisi gönderdi." | 0–524,9 | ≈ 525 sn |
| 3 Seneca | H07 "Peki sen? … hangi gün ortağı olursun?" (484,3–488,7) | H08 (Marcus köprüsü + "Seri, ekranda.") | 0–490,7 | ≈ 491 sn |
| 4 Marcus | G11 "Kimse okumasın diye yazdığın satırları…" (441,8–447,2) | G12 (Aristoteles köprüsü + "Seri, ekranda.") | 0–449,2 | ≈ 449 sn |
| 5 Aristoteles | G04 "Yazdığın ile en son yaptığın çelişse, seni hangisiyle hatırlasınlar?" (345,0–349,3) | G05 "Seri burada başa dönüyor… Sokrates, ekranda." **yalnız sesi** | 0–374,8 (tam) | ≈ 375 sn |
- **Aristoteles'in kuyruğu derlemenin bitiş ekranı olur.** Son karede solda taburede Sokrates, ortası ve sağı boş (zaten bitiş ekranı için kurulmuş). G05'in sesi anlatım izinde susturulur, müzik kalır; ezme (ducking) anlatım izinden geldiği için müzik o boşlukta kısılmaz (K2'de score.py'nin ezmesi denetlenir; anlatıma bağlıysa susturulmuş anlatım izi müziği de açar). Böylece G04'ten sonra 25,5 sn sessiz son kare + müzik: bitiş ekranı son 20 sn (≈ 42:47–43:07) içinde anlatım yok.
- Epiktetos, Seneca ve Marcus'un köprü cümleleri bir sonraki bölümün adını veriyordu; derlemede o işi levha yapıyor. Sokrates'in F17'si "ekranda" demeden Epiktetos'u getirdiği için kalıyor.
- Kesimden sonra görüntü: kesik anlarındaki planlar K2'de karede denetlenir (Sokrates F18 sırasında bitiş ekranı planı P100 başlıyor olabilir: iki boş dikdörtgen F19'da görünüyorsa kesim F19'dan sonra 2 sn yerine soru biter bitmez yapılır).

### Levhalar (DERLEME kural 3; ≤ 8 sn, toplam süre 43 dk'nın %1'i)
Krem zemin (serinin açık zemini, `#F3EAD7` yakını), lacivert `#101B33` Bebas Neue; ilk saniyede yavaş yaklaşma (%100 → %103) ve yazının yükselişi, hareketsiz kare yok. Önceki bölümün müziği levhanın ilk saniyesinde söner, son yarım saniyede sessizlik; yeni bölüm kendi kancasıyla açılır. Alt bant (y > 880) boş. Yeni çizim yok, yalnız yazı.
| Levha | Süre | Üst satır (küçük) | Ad (büyük) | Soru (yayın başlığından) |
|---|---|---|---|---|
| (1, öneri) | 3 sn | FİLOZOFLARIN BEDELİ · BEŞ BÖLÜM | 1 · SOKRATES | (yok: kanca soruyu sordu) |
| 2 | 3,5 sn | 2 / 5 | EPİKTETOS | Bacağını efendisi mi kırdı? |
| 3 | 3,5 sn | 3 / 5 | SENECA | Neron'u neden bırakamadı? |
| 4 | 3,5 sn | 4 / 5 | MARCUS AURELIUS | Kimseye açmadığı defterde ne vardı? |
| 5 | 3,5 sn | 5 / 5 | ARİSTOTELES | Sokrates kalmıştı. O neden kaçtı? |
(Sokrates başlığından türeyen soru "Geriye ne kaldı?" levhaya değil damgaya gider; Marcus'un başlığı soru değildi, soru ondan türedi.)

### Bölüm damgaları (tahmini; K3'te ölçülen kesimlerle kesinleşir)
Ana beş damga ikincil arama ifadeleriyle; bölümlerin kendi iç damgaları kaydırılıp altlarına eklenir (YouTube her damgada ≥ 10 sn ister, sorun yok).
```
0:00 Sokrates neden kaçmadı? (Sokrates hikayesi)
12:17 Epiktetos'un bacağı: köleden filozofa
21:06 Seneca ve Neron: zorbanın hocası
29:20 Marcus Aurelius'un defteri: Kendime Düşünceler
36:52 Aristoteles neden Atina'dan kaçtı?
```
Toplam süre tahmini **≈ 43:07** (bölümler 2.569 sn + dört levha 14 sn + isteğe bağlı açılış levhası 3 sn).

### Kurgu düzeni ve teknik plan (K2'de sınanır)
- Her bölüm kendi klasörünün bir kopyasından render edilir (kopya `filozoflar/derleme/is/<bölüm>/`, `.gitignore`'da): bölüm klasörlerine hiçbir dosya yazılmaz (`build_vo.py`, `score.py`, `mix_ffmpeg.py` ve `render.js` kendi klasörlerine yazıyor).
- Ses her bölümde yeniden kurulur: `build_vo.py` → `score.py` (müzik + efekt) → `mix_ffmpeg.py` (−14 LUFS). Görüntü `NOAUDIO=1` ve `ARALIK=0-<kesim>` ile, yalnız gereken saniyeler.
- Sokrates'e kendi teslimindeki gölge eğrisi uygulanır (`curves=all='0/0 0.06/0.085 0.2/0.27 0.45/0.53 0.75/0.8 1/1'`, Fable son okuma doğrulaması). Diğer bölümlerin teslimleri renk işlemsizdi.
- Birleşim: bölüm parçaları + levhalar tek akışta yeniden kodlanır (CRF 18, BT.709, AAC 256k, `tur`); ses tek iz olarak birleştirilip iki geçişli loudnorm (−14 LUFS) ve gerçek tepe sınırlayıcı (−1 dBTP). Teslim dosyasında yeniden ölçülür (Aristoteles ve Seneca dersi: AAC tepeyi yükseltiyor).
- Altyazı: beş SRT, kesimlere göre kaydırılıp birleştirilir; Sokrates F18 ve diğerlerinin "ekranda" satırları çıkar; her damgadan sonraki ilk satır denetlenir.
- Bitiş ekranı (DERLEME kural 5): büyük öğe ikinci serinin ilk bölümü (7 Ocak; derleme 4 Ocak'ta çıktığı için ilk üç gün yayında değil → o günlerde kanalın en güçlü videosu Sisifos), ikinci öğe "Filozofların bedeli" listesi. Anlatımda "ekranda" yok, kelime sınırı sorunu doğmaz.

### Merkeze sorular
1. Açılışta kancadan sonraki seri levhası (3 sn) konsun mu? Varsayılanım: K2'de müzik uygunsa evet.
2. Bitiş ekranının büyük öğesi 4–7 Ocak arası Sisifos mu, Aristoteles mi (seriyi bitiren bölüm, aynı izleyici)? Varsayılanım Sisifos (DERLEME kural 5: "kanalın en güçlü videosu").
3. Bölüm `yayin.md`'lerinde planlama tarihleri tutarsız: Sokrates "Planla → 26.12.2026", Epiktetos "13.12", Seneca "18.12", Marcus "19.12" yazıyor; üst bölümlerde doğru tarihler (13, 16, 19, 22 Aralık) var. Merkezin düzeltmesi için not; derlemeyi etkilemiyor.

---

## K2 Tek bölüm denemesi: Sokrates (3 Aralık)

### Merkezin K1 notunun işlenişi
- **Seri levhası:** boş kâğıt değil, Sokrates'in ilk hikâye planının (B01 çarşı, 41,5 sn) üstünde saydam katman; 41,4–44,4 sn, 3 sn. Zemin yok: fildişi "SOKRATES" + altın üst satır "FİLOZOFLARIN BEDELİ · 1 / 5" + ince çizgi, koyu yumuşak gölge. Ses ve hikâye kesintisiz (hiç gecikme yok). İlk taslakta yazının arkasına krem bulut koymuştum; karanlık sahnede ikinci beyaz leke oldu, kaldırıldı. Soru satırı figürlerin başına biniyordu, levha 1'den çıktı (serinin sorusu başlıkta ve açıklamada).
- Bitiş ekranı: büyük öğe Sisifos, ikinci öğe liste (yayin.md'ye K4'te).
- Kapak B'nin küçük boy kâse taraması K3'te (168×94).

### Ölçümler (CLAUDE.md render 10: çizim, birleştirme, kodlama ayrı)
| Ölçü | Değer | Not |
|---|---|---|
| Ses yeniden kurulumu | birebir | `build_vo.py` → `timeline.js` depodakiyle bayt bayt aynı; mix −14,30 LUFS / −1,4 dBTP (yayin.md'deki teslim değeriyle aynı) |
| Sayfa yükleme | 0,4 sn | `tools/olcum_kare.js` |
| Tek kare çizim (MB=4 + JPEG, tek işçi, boş makine) | 0,13–0,25 sn, ort. 0,19 sn | kanca planı hafif, hücre/akademi ağır |
| Tek kare kodlama (x264 slow CRF 18, tek süreç) | 0,058 sn | |
| Bölüm render'ı (4 işçi, 0–734,6 sn, 22.038 kare) | 59,9 dk (0,65 sn/kare/işçi) | aynı anda dört bölümün ses kurulumu çalışıyordu |
| Birleştirme + kodlama (Sokrates 4 parça + levha, 12:13, CRF 18 medium) | 35 dk, 10 kare/sn | render ile çekirdek paylaştı. Baştan çözüp atan `trim` yerine girişte `-ss` aramasına geçildi: aynı kesit 2× hızlı, kareler bayt bayt aynı (md5) |
| Deneme dosyası ses | −14,0 LUFS, gerçek tepe −1,2 dBTP (AAC sonrası) | hedef −14 / ≤ −1 |
**Takvim tahmini:** kalan dört bölüm sıralı render ~3 saat (`render_hepsi.sh`, arka planda; Epiktetos bitti), tam birleşim ~1–1,5 saat. K3 aynı gün ya da yarın sabah.

### Kesimde çıkanlar ve düzeltmeler
- **Sokrates F19 planı (P100) bitiş ekranı çerçevelerini taşıyordu:** iki boş dikdörtgen, derlemede anlamsız. Bölüm kopyasında (`is/sokrates/lib/sahne/s3/son.js`, yalnız `?derleme=1` ile) çerçeveler çizilmeden 729,4–734,6 yeniden render edildi (5 sn). Yeni çizim değil, bir öğenin çıkarılması; bölüm klasörüne dokunulmadı.
- **F17 → F19 arası:** ilk kesimde 0,66 sn kalıyordu; kesim 725,0'a alındı (F18 725,14'te başlıyor), nefes 1,26 sn.
- **Seneca H08 ve Marcus G12 son sorudan 0,4 sn sonra başlıyor:** müzik nefesi için kesim ileri alınamıyordu. Bu cümleler bölüm kopyasının anlatım izinde susturuldu (`sessizlestir.py`), müzik yeniden üretildi: kısma anlatım izinden okunduğu için o aralıkta müzik tam düzeyde. Aynısı Epiktetos H08 ve Aristoteles G05 için.
- **Bölümler arası sessizlik:** ilk denemede levha altında 3,25 sn tam sessizlik vardı (telefonda arıza gibi duyulabilir; Epiktetos 0:11 dersi). Şimdi önceki bölümün müziği levhanın altında sürüyor ve 2,4 sn'de sönüyor; yeni bölüm kendi kancasıyla açılıyor.
- Kesim kareleri karede denetlendi (F17 sonu → boş rulo → "2 / 5 EPİKTETOS" → kancanın ilk karesi); görüntüde ve seste sıçrama yok.

### Kararlar
- Teslim kopyası boyutu: 43 dakika ≤ 400 MiB (SendUserFile sınırı) ≈ 1,2 Mbps. K4'te iki seçenek ölçülecek: H.264 iki geçiş (Lale yolu) ve H.265 iki geçiş (YouTube kabul ediyor; aynı bit hızında belirgin daha iyi). Merkezin itirazı yoksa YouTube kopyası H.265 olur; `uretim_plani.md`'ye sapma olarak yazılır.

---

## K3 Tam render (3 Aralık)

### Süre ve parçalar
- Beş bölüm kendi hattından, yalnız gereken saniyelerle render edildi (sessiz, 4 işçi): Sokrates 59,9 dk, Epiktetos ~58 dk, Seneca ~45 dk, Marcus ~32 dk, Aristoteles ~26 dk (ilk ikisi ses kurulumu ve deneme kodlamasıyla çekirdek paylaştı). Parça önbellekleri silindi.
- **Tam süre 43:00,7** (77.422 kare): bölümler 725,0 + 5,2 (Sokrates) + 524,9 + 489,1 + 447,7 + 374,8 sn, dört ara levha 14 sn. Seri levhası Sokrates'in içinde (ek süre yok).
- Ara kopya `is/ara_master.mp4` (x264 ultrafast CRF 14, 6,5 GB, 9,8 dk): bütün teslim kopyaları buradan. Birleştirme hızı 132 kare/sn (girişte `-ss` aramasıyla).
- **Son kesim düzeltmesi:** Seneca ve Marcus'un köprü cümlelerinin planları (P073, P076: bitiş ekranı kareleri) sorudan 0,4 sn sonra başlıyordu; ilk kesim bu planlardan 1,2 sn gösteriyordu. Kesim plan sınırına alındı (Seneca 489,13, Marcus 447,67); müzik nefesi levhanın altında.

### Ses
| Aralık | Entegre | Gerçek tepe |
|---|---|---|
| Bütün derleme (`derleme_ses.wav`) | **−14,0 LUFS** | **−1,5 dBTP** |
| 1 Sokrates | −14,1 | −1,5 |
| 2 Epiktetos | −13,9 | −1,5 |
| 3 Seneca | −13,9 | −1,5 |
| 4 Marcus | −13,9 | −1,5 |
| 5 Aristoteles | −14,2 | −1,5 |
- Bölümler arasında düzey farkı 0,3 LU: birleşimde ayrıca eşitleme gerekmedi. Teslim dosyası AAC sonrası K4'te yeniden ölçülür.
- −60 dB altında kalan 5 saniye: üçü Sokrates'in kendi bilinçli sessizliği (9:04–9:16, ölümden sonra), ikisi levha sonları (~1 sn, yeni bölüm kancasından önce).

### Altyazı
- `filozoflarin-hayati.tr.srt`: 698 satır. Çıkanlar (10): Sokrates F18; Epiktetos H08 (2 satır); Seneca H08'in üç satırı; Marcus G12 (2); Aristoteles G05 (2). Seneca H08'in ilk satırı ("Seneca bir zorbanın yanında duran filozoftu") kesimin dışında kaldığı için o da çıktı (orta noktası kesimden sonra).
- Damgadan sonraki ilk satırlar denetlendi: 0:00 "Sokrates'in eline zehir…", 12:10 "Bir adam, kölesinin bacağını tutmuş,", 20:58 "Roma, MS 49.", 29:11 "Tuna kıyısında bir çadır.", 36:42 "Aristoteles hayatının sonunda".

### Simge ve kelime taraması (levhalar ve kapaklar; bölümlerin görüntüsü kendi K4'lerinde tarandı, yeni çizim yok)
- **Levhalar 2–5:** krem zemin, lacivert ad, pişmiş toprak çizgi ve sayı, italik soru. Şekil yok; tek öğe yatay çizgi (haç ya da işaret okunmuyor). "Bacağını efendisi mi kırdı?" sorusu bölümün başlığıyla aynı soru, hüküm değil.
- **Levha 1 (seri, saydam):** Sokrates'in çarşı planının üstünde, sütun kirişi hizasında; figürlerin başlarına binmiyor, alt bant (y > 880) boş.
- **Kapak A:** kâse mat pişmiş toprak kylix, iç yüzü koyu ve görünür; parlama ya da hale yok. Uzatan kol pişmiş toprak teni ve koyu yen (siyah çıplak uzuv değil; kölelik bağlamı da yok). Sokrates'in ağzı düz; avuç açık, aşağıda (selam değil).
- **Kapak B (merkezin durdurucu notu, 168×94 ve 120×68'de bakıldı):** kâse geniş ve sığ, iki yatay kulplu, ayak kısa: küçük boyda **tas ya da kâse** okunuyor, kadeh ya da kutsal kâse değil (kadehin dar gövdesi ve uzun sapı yok; parlak altın yok, renk mat turuncu). Kenarda Sokrates'in yüzü ve sakalı kırpıldı; sol altta kalan başparmak parçası ikinci kırpımla çıktı. Yalnız kâse ve onu uzatan el.
- **Kelimeler:** "KALDI / KAÇTI" (argo ya da çift anlam yok), "ZEHİRDİ" (kaynaktaki olay; içme anı, yöntem ya da özendirme yok). Başlıkta ve kapakta dinî terim yok.

### Kapak test seti (`kapak/test_*.jpg`; çıktı depoda değil: rakip akış)
| | A | B | Rakip medyan ("filozofların hayatı", 8 kapak) |
|---|---|---|---|
| Parlaklık | 34 | 32 | 33–34 |
| Kontrast | 17 | 10 | 23 |
| Doygunluk | %40 | %45 | %26–31 |
| Baskın ton | mavi (rakiplerde 0) | mavi (0) | kırmızı/turuncu (David, yağlıboya, büst) |
| En yakın rakibe renk uzaklığı | 34 | 35 | eşik 30 |
| Odak (`odak.py`) | 3 tepe: kâse kulpu → kâse → "KALDI." | 2 tepe: kâse | |
- İlk taslaklar koyuydu (parlaklık 18–19); gölgeler laciverte kaldırıldı (Sokrates kapağının yolu).
- **Bilinen sınır:** B'nin kontrastı düşük (düz lacivert zemin + tek nesne). Küçük boyda yine de tek odak ve yazı okunuyor; test bunu ölçecek (DR3).
- Süre rozeti bölgesi: A'da Sokrates'in gövdesinin ucu (%1,8), B'de boş.
- Sapma (`uretim_plani.md`): B'de nesne sağda değil sol-ortada, uzatan el sağdan giriyor (kâsenin yanında yazıya yer kalmıyordu; yazı tek satır, üstte).

---

## K4 Teslim (3 Aralık)

### Teslim dosyaları (kullanıcıya `SendUserFile` ile gönderildi; depoda değil)
| Dosya | Ölçüm |
|---|---|
| `filozoflarin-hayati.mp4` (YouTube) | 43:00,7; 1920×1080, 30 fps, **H.265 iki geçiş 1,08 Mbps**, 8 bit yuv420p, `hvc1`, BT.709 (renk etiketleri üçü de); AAC 192k, `tur`; **396,5 MiB** (≤ 400 MiB); ses **−14,5 LUFS, gerçek tepe −1,4 dBTP**; çözülme denetimi temiz (hata yok) |
| `filozoflarin-hayati-telefon.mp4` | 720p H.265 CRF 30, AAC 96k; 88 MiB (100 MB altı: uygulamada indirme düğmesi çıksın diye); −15,6 LUFS / −1,2 dBTP |
| Kapaklar, SRT, `yayin.md`, `youtube.md` | aynı gönderimde |
- **AAC tepeyi yükseltti (üçüncü kez: Seneca, Aristoteles):** ilk kodlamada −1,5 dBTP'lik miks AAC 192k'da −0,9'a çıktı. Ses −0,5 dB ile yeniden kodlanıp görüntüye kopyalandı: −14,5 LUFS / −1,4 dBTP. Telefonda 96k daha çok yükseltti (−0,4), −1,6 dB ile düzeldi.
- **Kodlama süreleri:** H.265 medium birinci geçiş ~32 kare/sn, ikinci geçiş ve telefon kopyasıyla toplam 79,5 dk.
- **Dokulu kare karşılaştırması (merkezin koşulu):** ara kopya (x264 CRF 14) ile teslim kopyası yan yana, 1:1 kırpım: Sokrates çarşısı (1:00, koyu zemin ve sakal çizgileri), Seneca'nın kır evi freski (23:32, su çizgileri, fıskiye damlaları), Aristoteles'in Lykeion'u (37:36, sütun yivleri ve giysi çizgileri). Fark gözle yalnız sakal çizgilerinde hafif yumuşama; bantlanma ya da blok yok. 60 sn'lik örnekte SSIM 0,977 (16,5 dB).
- **Bitiş ekranı:** son 20 sn 42:41–43:00,7; anlatım 42:35'te bitiyor, "ekranda" sözcüğü derlemede yok. Son kare Aristoteles'in kapanışı (solda Sokrates ve kâse, orta-sağ boş).
- **Kapak testi:** A ve B (K3 tablosu); B'de kol merkezin tavsiyesiyle opak (lacivert kaldırma koyu teni soluklaştırıyordu), parlaklık 30, tek odak kâse.

### Tahminler (`tahminler.md`, merkez `analiz/tahminler.md`'ye taşır)
- **DR1:** TV payı beş bölümün ortalamasından yüksek. **DR2:** gösterim başına izlenme süresi serinin en iyi bölümünden yüksek. **DR3:** kapak A, B'yi izlenme süresi payında ≥ %55 ile geçer.

### Kulak denetim listesi (kullanıcıya, `yayin.md` sonunda)
12:05 Sokrates'te çıkan cümlenin eki · levhalarda sönen müzik ve ~1 sn sessizlik · Seneca ve Marcus'un sorudan hemen sonra levhaya kesilmesi · 0:41 seri levhası · 42:35–43:00 sessiz kapanış · Epiktetos'taki "Nero".

### Merkeze (ortak dosyalar; derleme sohbeti dokunmadı)
- **Pano (`kanal/DURUM.md`):** derleme teslim edildi (3 Aralık), yayın 4 Ocak 18:00, dal `filozof-derleme`.
- **`analiz/tahminler.md`:** DR1–DR3.
- **`kanal/DERSLER.md` adayları:**
  1. *Derleme hattı:* bölüm klasörünün kopyası + `ARALIK` render + `birlestir.py` (kurgu listesi JSON) yeni çizim ve kredi olmadan ~4 saatte (render) + ~1,5 saatte (birleşim ve teslim) 43 dakikalık video çıkarıyor. Sonraki serinin derlemesi bu klasörden kurulabilir.
  2. *Köprü cümleleri derlemenin düşmanı:* bölüm sonundaki "sıradaki bölüm ekranda" cümleleri son sorudan 0,4 sn sonra başlıyor ve kendi bitiş ekranı planını getiriyor. Sonraki seride köprü cümlesi son sorudan ≥ 1,5 sn sonra ve kendi planında olsun; bölümün son planı bitiş ekranı çerçevesi çizmesin (Sokrates P100'de olduğu gibi), çerçeve ayrı bir katman olsun.
  3. *Anlatım izini susturup müziği yeniden üretmek:* müziğin kısması anlatım izinden okunduğu için bir cümleyi sesten çıkarmak kredisiz ve temiz (Aristoteles kapanışı, Seneca ve Marcus nefesi).
  4. *Uzun videoda 400 MiB sınırı:* 40 dakikayı aşan teslimde H.265 iki geçiş; AAC sonrası tepe yine ölçülür.
- **Dal:** `main`'e birleştirmeye hazır. Teslim kopyaları ve ara dosyalar (`is/`, `teslim/`) `.gitignore`'da.

---

## Ek: Kapak C (4 Aralık, kullanıcının önerisi)
- **İstek:** "Hepsinin büstünü yan yana koyduğumuz bir kapak". Başkanın tartımı: beş büst birebir olmaz (doğru bilgi): Epiktetos'un antik portresi yok, yaygın "Seneca" bronzu büyük olasılıkla Seneca değil. Kullanıcı Epiktetos için tasavvur görseli önerdi; kabul (açıklamada "tasavvur" notu). Seneca için Berlin ikili hermesi (adı yazılı) kullanıldı.
- **Kapak:** A ile aynı yazı, beş dikey kart (Sokrates, Epiktetos, Seneca, Marcus, Aristoteles; serinin sırası), iki ton + gren (`filozoflar/buste_kapak.py` dili). Vurgu: Sokrates kartı kâsenin turuncusunda ("KALDI." ile aynı renk). Araç `kapak/buste/yap_c.py`, kaynaklar ve lisanslar `kapak/buste/KAYNAK.md` (Seneca fotoğrafı CC BY-SA 3.0; Epiktetos taramasının lisansı doğrulanamadı, atıf verildi).
- **Test:** parlaklık 27 (rakip medyan 34), kontrast 20 (23), doygunluk %42 (%26); odak tek tepe yazıda. Rakip akışta en yakın rakibe 16 birim: "Antik Yunan Felsefesi" ve "Üç Büyük Filozof" kapakları aynı biçimde (yan yana büstler). Bilinen risk, DR4 ölçüyor. Üçlü "Test ve karşılaştır" (A, B, C).
- **Simge:** Epiktetos'un koltuk değneği T başı kırpım dışında; Seneca kartında arkadaki çıplak heykel çıkarıldı.
- **Merkeze:** `araclar/ASSETS.md`'ye üç yeni kaynak (KAYNAK.md), `analiz/tahminler.md`'ye DR4; OY1 denemesinin üçüncü videosu sayılabilir.

---

## Ses yenilemesi (16 Aralık, merkezin isteği)
- **Neden:** Epiktetos yayında "cızırtı ve uğultu": efekt izlerinde uzun gürültü yatakları ve bölüm mikslerinde loudnorm'un "dynamic" kipe düşüp anlatımsız yerleri 4–5 dB kaldırması. Dört bölüm main'de düzeltildi.
- **Yapılan:** beş bölüm kopyası main'den (Marcus: A02 yamasından önceki 00ce0679 seslendirmesi ve zaman çizelgesi, görüntü onunla render edildi; üstüne 3a3f3452'nin score.py ve mix_ffmpeg.py düzeltmesi, `EFEKT_DB=-19.6`). Sokrates'in miksi derleme kopyasında Marcus'un sabit kazanç kalıbıyla (bölümün kendi dosyasına dokunulmadı). Bütün zaman çizelgeleri ilk teslimdekiyle bayt bayt aynı. `birlestir.py`: birleşimde de loudnorm yerine sabit kazanç (+0,20 dB) + sınırlayıcı. Görüntü `-c:v copy` (yeniden kodlama yok).
- **Altyazı:** Marcus SRT'si de yama öncesi sürümden (`kaynak_srt/marcus_00ce0679.tr.srt`; main'deki yamalı SRT 29:17'den sonra 0,05–0,24 sn kayıktı). `ts()` yuvarlama hatası düzeldi (F19 12:04,000 → 12:05,000). 42 karakteri aşan dört satır yeniden bölündü; #650 (43 kar., bölme yok) sapma.
- **Ölçüm (teslim dosyası):** −14,1 LUFS, gerçek tepe −1,8 dBTP; 396,4 MiB. Telefon −15,1 LUFS / −1,4 dBTP. Bölüm miksleri −14,1…−14,2 LUFS.
- **Anlatımsız yerler** (anlatım medyanı −17,0 dB'ye göre; en yüksek 1 sn / medyan): 1→2 geçiş −12,7 / −17,5 · 2→3 −13,0 / −24,5 · 3→4 −18,6 / −27,0 · 4→5 −25,7 / −30,2 · **kuyruk (bitiş ekranı) −10,4 / −13,3**. Kuyrukta en yüksek saniye Aristoteles'in kapanış notaları (müzik, gürültü yatağı değil); medyan ≥ 11 dB altında.
- **Teslim denetimi** (`araclar/denetim/teslim_denetimi.py`, `denetim.json`): GEÇTİ (13 geçti, 2 uyarı: başlık adayları uretim_plani'nde, donuk plan bölümlerin kendi denetiminde; 2 sapma: H.265, #650). `konusmasiz_ses` GEÇTİ.
