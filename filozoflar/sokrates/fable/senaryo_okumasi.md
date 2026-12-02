# Sokrates: seslendirmeden önce senaryo okuması (Fable, 3 Aralık 2026)

Okunan: `senaryo.json` (rev1, 98 cümle, seslendirme metni ≈ 8.300 karakter, ≈ 9,5 dk), `uretim_plani.md`, `kaynak/DOGRULAMA.md`, `kaynak/metin/*.txt` (Fowler 1914), `BRIEF.md`, `tahminler.md`, `CLAUDE.md` (dram ölçüsü dahil), `kanal/BAKIS.md`.
Puan yok. Her madde bir iddiadır; yönetmen doğrular ve karar verir.

**Bu okumada kendim baktığım kaynaklar**
- Depodaki dört Fowler metni, Stephanus numarasıyla (aşağıda AP, KR, PH, PHR).
- Depoda olmayan iki metni Perseus'un GitHub deposundan indirip okudum (depoya yazmadım):
  - [L] Platon'a atfedilen *Mektuplar*, Bury 1929 (`tlg0059.tlg036.perseus-eng2`): VII 324b–326a, II 314c.
  - [DL] Diogenes Laertios, Hicks 1925 (`tlg0004.tlg001.perseus-eng2`): I.16, II.18, II.35, II.42, III.1, III.5–7, VI.21.
- **Bakamadıklarım:** Met'in katalog sayfası (güvenlik duvarı) ve Wikipedia (hata sayfası). David'in tablosuyla ilgili her şey bu okumada da **doğrulanmadı**. Ksenophon ve ikincil literatür (Most 1993) bellekten; öyle işaretledim.

Süre hesabı (14,5 karakter/sn ile; "[calmly]" yavaşlatırsa uzar): Kanca 44 sn · Soru soran adam 77 sn · Mahkeme 71 sn · Hücre 110 sn · Son gün 143 sn · Platon 129 sn.

---

## Engelleyici (seslendirmeden önce düzeltilmeli)

### E1. A06 `tts`: yıl yanlış okunacak
- **Sorun:** `alt` "MÖ 399", `tts` "milattan önce **dört yüz** doksan dokuz". Seslendirme 499 diyecek.
- **Kanıt:** `senaryo.json` A06; [DL II.44] "first year of the 95th Olympiad" = MÖ 400/399.
- **Öneri:** "üç yüz doksan dokuz". (Yılın yeri için ayrıca Ö3.)

### E2. E12 `tts`: "bana" yerine "ona"
- **Sorun:** `alt` "Başkaları **bana** lanet ederdi", `tts` "Başkaları **ona** lanet ederdi". Seslendirmede cümlenin anlamı kopuyor (kime?).
- **Kanıt:** PH 116c "being angry and cursing **me**".
- **Öneri:** `tts` "bana". (Otomatik karşılaştırmada `alt` ile `tts` arasında sayı yazımı dışındaki tek fark bu.)

### E3. E21: ayağı sıkan kişi "görevli" değil; düzeltilen yanlış geri geliyor
- **Sorun:** senaryoda "görevli" E11–E12'de On Birler'in hizmetkârı için kullanıldı (ağlayıp çıkan adam). E21 "Görevli ayağına bastırıp sordu" deyince dinleyen, ağlayan adamın geri döndüğünü anlar. Bu, `DOGRULAMA.md` §2'de "yanlış birleştirme" diye düzeltilen şeyin ("zehri veren ağlayan gardiyan") aynısı.
- **Kanıt:** PH 116d "he burst into tears and turned and went away"; PH 117e "**The man who had administered the poison** laid his hands on him … pinched his foot hard". İki ayrı kişi.
- **Öneri:** E21 "Kâseyi getiren adam ayağını sıktı, sordu: Hissediyor musun?" ("bastırıp" da "pinched" değil.) E15'te bu adam "bir adam" diye geçiyor; aynı adlandırma sürsün.

### E4. D16: "Gidersen" bağlamda "kaçarsan" diye duyuluyor; anlam tersine dönüyor
- **Sorun:** D11–D15 boyunca konu kaçmak. D16 "Gidersen haksızlığa uğramış gidersin, ama bizden değil, insanlardan" cümlesindeki "gitmek" kaynakta **ölüme gitmek**. Türkçede, bu bağlamda, "kaçıp gidersen" anlaşılır; yasalar kaçışı onaylıyormuş gibi olur.
- **Kanıt:** KR 54b–c "Now, however, you will go away wronged, **if you do go away** [öbür dünyaya], not by us, the laws, but by men; **but if you escape** after so disgracefully requiting wrong with wrong…" Karşıtlık "go away" (ölmek) ile "escape" (kaçmak) arasında.
- **Öneri:** "Şimdi ölürsen haksızlığa uğramış olarak ölürsün. Ama sana haksızlık eden biz değiliz, insanlar."

### E5. D10: "Yarın Sokrates ölecekti" anlatıcının olgusu olarak veriliyor; kaynakta Kriton'un tahmini ve Sokrates buna itiraz ediyor
- **Sorun:** cümle anlatıcının ağzından kesin. Kaynakta gemi henüz gelmemiş; "yarın" Kriton'un çıkarımı. Sokrates rüyasına dayanarak "bugün gelmez, yarın gelir" diyor; diyalog Sokrates'i haklı çıkaracak biçimde kurulu. Ardından E02 "Gemi akşam döndü" aynı günün akşamı gibi okunuyor.
- **Kanıt:** KR 43d "It has **not exactly come**, but I think it will come today … and so tomorrow, Socrates, your life must end." KR 44a "I think it will not come in today, but tomorrow" (rüya: "on the third day"). [DL II.35] aynı rüyayı "üçüncü gün öleceğim" diye aktarıyor.
- **Öneri:** "Haber kötüydü: gemi burnun ucunda görülmüştü. Limana girdiği günün ertesinde Sokrates ölecekti." E02: "Gemi bir akşam limana girdi." (Rüyayı anmaya gerek yok; yalnız "yarın" kesinliği kalksın.)

---

## Güçlü öneri

### Kanca ve kapak vaadi

**Ö1. A03–A04: "Platon hastaydı sanırım" cümlesinden "anlatan adam odada yoktu" sonucuna atlanıyor; kitabı Platon'un yazdığı söylenmedi**
- A03 "bu son günü anlatan kitapta tuhaf bir cümle var" diyor, yazarı vermiyor. A04 "Yani bu ölümü dünyaya anlatan adam…" diye başlıyor. Platon'un kim olduğunu ve kitabı onun yazdığını bilmeyen izleyici "yani"yi kuramaz. Kapak B'nin vaadi tam bu cümlede.
- A04 "Ama **en ünlü tablosunda**": kimin tablosu? İlk duyuşta "adamın tablosu" gibi.
- Kural: her cümle ilk duyuşta anlaşılır (`kanal/BAKIS.md`, eleştiri 3).
- Öneri: A03 "Son gününü öğrencisi Platon yazdı. Ve kitabına tuhaf bir cümle koydu: Platon hastaydı sanırım." A04 "Yani bu ölümü dünyaya anlatan adam o gün odada yoktu. Ama bu ölümün en ünlü tablosunda, yatağın ucunda oturuyor."

**Ö2. Kanca 44 saniye ve üç ayrı soru taşıyor; kapak B'nin vaadi ~0:20'de, "ilk 10 saniye"de değil**
- Sıra: kâse ve kaçmadı (0:00–0:07) → kitap yazmadı (0:07–0:13) → başkalarının kalemi + tuhaf cümle (0:13–0:23) → tablo (0:23–0:30) → "ben" (0:30–0:35) → yıl ve iki soru (0:35–0:44). `tahminler.md` SK1'in gerekçesi ("iki kapağın vaadi ilk 10 sn'de", "hikâye ~0:35'te") senaryoyla tutmuyor: B'nin vaadi A04'te, hikâye 0:44'te.
- Kural: ilk 5 saniye kapağın vaadini karşılar (ikinci kapağınki de); hikâye en geç ~0:45.
- A06 yeni bilgi vermiyor: "Sokrates neden kaçmadı" A01'i, "kitap yazmayan adamdan geriye ne kaldı" A02'yi tekrar ediyor. A05'ten sonra bir köprü cümlesi gibi çalışıyor.
- Öneri: A02'den "Felsefe tarihinin en bilinen adı" atılır (ayrıca doğrulanamaz üstünlük). A03'ün ilk cümlesi Ö1'deki gibi kısalır. A06 tek soruya iner ya da A05 ile birleşir: "Ben bu hikâyede Sokrates'e değil, o odada olmayan öğrenciye bakıyorum. Kitap yazmayan bir adamdan geriye ne kaldı?" Böylece kanca ~30 sn, B'nin vaadi ~0:12. SK1'in gerekçe metni düzeltilir.

**Ö3. A06 "Atina, MÖ 399" yanlış yerde: ardından gelen B bölümü 399'dan önce**
- A06 yılı veriyor, B01–B12 çarşıyı, Delfi'yi ve Otuzlar'ı (MÖ 404–403) anlatıyor, B13 "birkaç yıl sonra … mahkemeye çıkardı" diyor. Dinleyen davayı 399'dan birkaç yıl sonraya koyar.
- Öneri: yıl A01'e ("MÖ 399, Atina. Bir hücrede…") ya da C02'ye ("MÖ 399. Suçlama iki maddeydi") taşınır.

### Kaynak ve doğruluk

**Ö4. C06 ve D19: tırnağın içinden çıkarılan yan cümle, D19'daki "çelişki"yi kısmen üretiyor**
- AP 29d: "I respect and love you, **but I shall obey the god rather than you**, and while I live … I shall never give up philosophy." Senaryo ortadaki cümleyi "sadelik" için atıyor. Ama Sokrates'in kendi gerekçesi bu: 37e'de de susmayı "disobedience to the god" diye reddediyor; *Kriton* da "God leads us" (54e) diye bitiyor.
- D19 "Burada bir çelişki var" diyor: şehre boyun eğmeyen adam karara boyun eğiyor. Kaynaktaki Sokrates için ikisi aynı itaatin iki yüzü olabilir (tanrıya itaat; yasaya itaat). Gerekçe tırnaktan çıkınca çelişki olduğundan keskin görünüyor.
- D19 ayrıca yorum, ama olgu kipinde ("var"). Kural: yorum "bence" ya da "bir okumaya göre" diye işaretlenir (`CLAUDE.md`, bakışın senaryo ilkeleri). İki "ben" hakkı A05 ve E09'da kullanıldı.
- Dinî karşılaştırma riski görmüyorum: "tanrı" burada B04'te ekilen Delfi'nin tanrısı; bugünkü dinlerle kıyas yok.
- Öneri: C10'a bir cümle: "Susamam, dedi; bu, Delfi'deki tanrıya itaatsizlik olur." (AP 37e; B04'teki kehanet de böylece karşılığını bulur.) D19: "Bunu çelişki sayanlar var: düşüncesi için şehre boyun eğmeyen adam, onu öldüren karara boyun eğiyor." (Savunma–Kriton gerilimi literatürde bilinen bir tartışma; "sayanlar var" olgudur.)

**Ö5. C08: "büyük ihtimalle kabul edilecekti" kaynaktan güçlü**
- AP 37c "**Perhaps** you would accept that." KR 52c "you **might** have offered exile". İkisi de "belki".
- Öneri: "Sürgünü önerse belki kabul edilecekti."

**Ö6. B05: "Sokrates inanmamış" kaynağın söylediği değil**
- AP 21b: "He certainly cannot be lying, for that is not possible for him. And for a long time I was at a loss as to what he meant." Şaşırıyor ve sınıyor; "inanmamak" değil. (21c "prove the utterance wrong" sınamanın yöntemi.)
- Öneri: "Sokrates şaşırmış. Kehaneti sınamak için, kendinden bilge birini bulmaya çıkmış."

**Ö7. B10: "darbe" hem tartışmalı hem bugüne çağrışımlı; cümle ilk duyuşta çözülmüyor**
- Otuzlar Sparta'ya yenilgiden sonra kuruldu; [L7 324c–d] "a revolution took place … Thirty were established as irresponsible rulers". "Darbe" 411 için söylenir; ayrıca Türkçede bugünün siyasetine çağrışımı güçlü, B13'teki "bu kez demokrasi mahkemeye çıkardı" ile birlikte yorumlarda güncel tartışma açabilir.
- Cümle bahçe yolu: "Akrabaları bir darbeyle şehri ele geçiren…" diye başlayınca özne akrabalar sanılıyor. "Otuzlar" da açıklanmadan geliyor.
- Öneri: "Atina savaşı kaybetti; yönetimi otuz kişilik bir kurul ele geçirdi. İçlerinde Platon'un akrabaları vardı. Onu da çağırdılar."

**Ö8. B11: "Ötekiler gitti" diyor ama ötekilerden söz edilmedi; "ölüme götürmek üzere getirmesini" dolaşık**
- AP 32c "sent for me **with four others** … ordered us to bring Leon … to be put to death"; 32d "the other four went … but I simply went home".
- Öneri: "Otuzlar Sokrates'i ve dört kişiyi çağırdı: bir adamı getireceklerdi, idam edilsin diye. Dördü gitti. Sokrates evine döndü."

**Ö9. F06: "bu ölümden sonra söndü" mektuptakinden hızlı; "atfedilen mektupta … yazar" özne çelişkisi**
- [L7 325c–326a]: ölümden sonra "the more I considered … and the more I advanced in years" işin zorlaştığını görür; "finally became dizzy"; yine de "kept constantly waiting for an opportune moment". Yani yıllara yayılan bir vazgeçiş.
- "Ona atfedilen mektupta … yazar": atfedilen mektubu "o" yazamaz.
- Öneri: "Ona atfedilen mektup şöyle anlatır: bu ölümden sonra, yıllar geçtikçe siyasete girme isteği söndü. Yasalar da gelenekler de çürüyordu. Başı dönmüştü."
- Aynı mektup B12'de Sokrates'e "hocası" demiyor, "yaşlı dostum" diyor ("my aged friend Socrates"); B12'nin tırnağı doğru, anlatıcının "hocası" sözü kalabilir (küçük).

**Ö10. F05: "Bildiğimiz şu" tek ve geç tanığa fazla**
- [DL III.6] "at the age of twenty-eight, **according to Hermodorus**, he withdrew to Megara". `DOGRULAMA.md` de KISMEN diyor. F04 "Bilmiyoruz"dan hemen sonra "Bildiğimiz şu" kesinlik vaat ediyor.
- Öneri: "Geç bir kaynağa göre, Sokrates'in ölümünden sonra, yirmi sekiz yaşında, Platon Atina'dan ayrıldı."

**Ö11. D04: "hayatında ilk kez yazmaya başladı" kaynaktan geniş**
- PH 60d "why you never wrote any **poetry** before". Kaynak şiir diyor, yazı değil.
- Öneri: "Ve hayatında ilk kez şiir yazmaya başladı." (Başlığın "kitap" inceliğiyle de uyumlu.)

**Ö12. A04, F13–F15: David'in tablosuna dair üç olgu hâlâ yalnız Wikipedia'da; seslendirme K4'ü beklemez**
- `DOGRULAMA.md` "K4'ten önce Met'le doğrulanacak" diyor. Ama A04, F13, F14, F15 seslendirilecek; kredi K2'de harcanıyor. Doğrulama seslendirmeden önce bitmeli. Kapak B de bu olguya dayanıyor.
- Ben de Met sayfasını açamadım. Belleğimde Met kataloğunun figürü Platon diye adlandırdığı var; bu doğrulama sayılmaz.
- Öneri: Met'in katalog metni (nesne 436105) ya da basılı bir kaynak (Met Bulletin; Crow, *Emulation*) kullanıcıdan ya da tarayıcıyla alınır. Alınamazsa F13 "genellikle Platon olarak tanımlanan" diye yumuşatılır; F15 (Ksanthippe) ve F14'teki "ressam odaya koymuş" kesinliği buna bağlanır.

**Ö13. A02 için olumlu kaynak var: KISMEN, DOĞRU'ya yaklaşır**
- [DL I.16]: "others **wrote nothing at all**, as was the case according to some authorities with **Socrates**, Stilpo, …". `DOGRULAMA.md` "DL II eser saymaz" diye sessizlikten çıkarıyor; I.16 açık tanıklık.
- Karşı kayıt (bilinsin): [DL II.18] Sokrates'in Euripides'e oyunlarında yardım ettiği söylentisi (komedi şakası). "Kitap yazmadı"yı bozmaz.

### Hassasiyet ve dram ölçüsü

**Ö14. Kâsenin içinde ne olduğu hiç söylenmiyor: "zehir" kelimesi senaryoda yok**
- A01, E15, E16, E17 yalnız "kâse" diyor. Dram ölçüsü "yumuşatılmaz" diyor; burada örtmece var. İnfaz olduğu da bulanıyor: kâseyi getiren adamın cellat olduğu anlaşılmıyor.
- Kaynak: PH 117a "the man who was to administer the poison, which he brought with him in a cup".
- Öneri: E15 "Bir adam içeri girdi. Elindeki kâsede zehir vardı." Bitkinin adı ("baldıran") ölüm sahnesine konmasın: *Phaidon* adını vermiyor (adı [DL II.42] veriyor), ve ad + belirtilerin sırası (E20–E22) yöntem tarifine yaklaşır. "Baldıran" açıklamada ve etikette kalabilir.

**Ö15. E14 tek başına alıntılanınca özendiren cümleye dönüşebilir**
- "Hayata tutunursam kendi gözümde gülünç olurum." Bağlamı: idam hükmü kesin, kazanılacak olan en çok bir saat. Senaryoda bu sınır yok; cümle genel bir hayat hükmü gibi duruyor (Shorts'a ya da yoruma kesilirse daha da).
- Kaynak: PH 116e–117a "I should gain nothing by taking the poison **a little later**".
- Öneri: "Sokrates kabul etmedi: Bir saat kazanmak için hayata yapışırsam kendi gözümde gülünç olurum."
- Genel tablo: C12 ve D02 ölümün infaz olduğunu söylüyor; E18'de ağlayanlar, D12'de Kriton'un suçlaması dengeyi kuruyor. Yöntem tarifi yok (117a–b'deki "iç, yürü, uzan" talimatı ve "hazırladığımız kadar" alınmamış; doğru karar). Güzelleme görmedim. E17'de Fowler "very cheerfully and quietly"; "sakin sakin" yeterli, "neşeyle" eklenmesin.

**Ö16. E05: Ksanthippe'nin götürülüşü anlatımdan çıkmış; dram ölçüsü ve kullanıcının "geride kalanlar"ı bunu istiyor**
- Yönetmenin notu "anılır, ayrıntılanmaz" diyor; ama `alt`'ta hiç anılmıyor. `BRIEF.md` dram ölçüsü listesinde "Ksanthippe'nin feryadı" var; kural: "Kaynağın sert ya da rahatsız edici anı yumuşatılmaz."
- Kaynak: PH 60a–b "some of Crito's people took her away **wailing and beating her breast**".
- Öneri: E05'ten sonra bir cümle: "Kriton'un adamları onu götürdü. Ağlıyor, göğsünü dövüyordu." (Olay, görüntüsü var.)

**Ö17. Simge riski taşıyan görüntüler (plandaki listeye ek)**
- **E22 "Yüzü örtülmüştü" ve E25:** yatan, baştan ayağa örtülü beden, özellikle beyaz zeminli lekythos paletinde **kefen** okunur. Örtü pelerin (himation) olarak, renkli ve kıvrımlı çizilsin; tam boy karede bakılsın.
- **D13 "Atina'nın yasaları kapıda belirdi":** kişileştirilmiş yasalar cübbeli, yüzsüz figürler olarak çizilirse ölüm meleği ya da hayalet okunur; kanatlı çizilirse melek. Üstelik plan §6 "Sokrates'in sahnelerinde hiç yazı yok" diyor, yani yazıt taşı çözümü de kapalı. Karar K3'ten önce verilsin (öneri: kapı aralığında yalnız gölgeler ve ses; ya da Kriton'un bakışından boş kapı).
- **E16–E17:** kâsenin dudağa götürülüşü vazo profilinde **şarap içen symposion figürü** okunur (kylix vazoda kutlama kabıdır). Ö14'teki "zehir" kelimesi bu okumayı keser.
- **E03:** kucağında çocukla oturan kadın, baş çevresinde yuvarlak motif olursa Meryem ikonası okunur; hale benzeri şekil olmasın.
- **D06 "ilahi":** Türkçede İslami çağrışımı var. "Apollon'a bir övgü şiiri yazdı" daha nötr (paean).

### Yapı

**Ö18. Kriton ve Ksanthippe ilk perdede ekilmemiş; Ksanthippe'nin kim olduğu hiç söylenmiyor**
- Plan §5 "Kriton (kanca), Ksanthippe (Konfor'da bir cümle)" diyor. Senaryoda Kriton ilk kez D08'de (3:50 dolayı), Ksanthippe ilk kez E03'te geliyor. E03 "İçeride Ksanthippe…" diye başlıyor; karısı olduğu söylenmiyor.
- Kural: doruğu taşıyacak kişiler ilk perdede adıyla ve görüntüsüyle ekilir.
- Öneri: C11 "Arkadaşları otuz mina için kefil oldu. Biri yaşıtı Kriton'du, biri Platon." (AP 38b; 33e "of my own age and my own deme".) E03 "İçeride karısı Ksanthippe…". Görüntüde C04'te ("üç oğlu vardı") anne ve çocuklar gösterilebilir.
- D08 "en yakın arkadaşı": kaynak "yaşıt ve aynı mahalleden" diyor; "eski arkadaşı" güvenli.

**Ö19. A05'in vaadi ("öğrenciye bakıyorum") filmin ortasında 4,5 dakika kayboluyor**
- Platon C11'den F02'ye kadar (D ve E, 46 cümle, filmin yarısına yakın) hiç anılmıyor. Kanca "bu hikâyede ona bakıyorum" dedi; film bu sürede başka birine bakıyor.
- Öneri (kaynak içinde, tek cümle): E02'nin sonuna "Platon aralarında değildi." (PH 59b.) D2 döngüsünü bedel anından hemen önce yeniden açar ve F01'i hazırlar.

**Ö20. D2 döngüsü ("anlatan neden orada değildi?") yeni bir olayla kapanmıyor; F01–F04 kancayı tekrar edip "bilmiyoruz" diyor**
- F01 "Peki bu sahneyi kim yazdı?" sorusunun cevabını izleyici A03–A05'ten biliyor. F03 aynı cümleyi ("Platon hastaydı sanırım") yeniden veriyor; F04 "Bilmiyoruz. Metin susar."
- `kanal/BAKIS.md` ilke 4: "Cevabı vermedik" izleyiciyi aldatır; merak sorusu bir olayla cevaplanır.
- Elde kullanılmamış üç somut şey var:
  1. **Üç ad.** Plan §1'e göre Platon bütün kitaplarında kendi adını yalnız üç kez anar: ikisi mahkemede (AP 34a, 38b: "oradaydım"), üçüncüsü burada ("yoktum"). Senaryo C03 ve C11'de ikisini zaten gösteriyor ama sayıyı söylemiyor. (İddia yaygın kabul; yönetmen sınasın.)
  2. **"Sanırım".** Anlatıcı Phaidon emin değil; ama cümleyi yazan Platon, kendi hasta olup olmadığını biliyordu. Kendi hastalığına "sanırım" diyen bir yazar: olay bu.
  3. **Son sözle bağ (bir okumaya göre).** Asklepios şifa tanrısı; iyileşen ona horoz adar. Glenn Most'un okumasına göre (*Classical Quarterly* 43, 1993, "A Cock for Asclepius") borç, kitapta hasta olduğu söylenen tek kişinin, Platon'un iyileşmesi içindir. **Bellekten;** makale ve horoz adağı âdeti kaynakla doğrulanmadan kullanılmaz. Tutarsa D4 (son söz) ile D2 (Platon'un yokluğu) tek cümlede birbirine bağlanır ve E26 "insanlar tartışıyor" gibi boş bir cümle olmaktan çıkar.
- Öneri: F01–F04 şöyle kurulur: "Platon onlarca kitabında kendi adını yalnız üç kez yazar. İkisi mahkemede: oradaydım. Üçüncüsü bu satır: Platon hastaydı sanırım. Kendi hastalığını bilmeyen bir yazar olmaz. Neden 'sanırım' dedi? Metin susar." (Hüküm yine açık, ama izleyici yeni bir şey görmüş olur.)

**Ö21. Platon bölümü (F04–F09) özetle geçiyor: kahramanın tepkisi anlatılıyor, gösterilmiyor**
- F05–F09 beş cümlede elli yıl: ayrıldı, isteği söndü, yasalar çürüyordu, başı dönmüştü, siyasetin yerine felsefeyi koydu, okul açtı, yazdı, konuşmaya devam etti. Dokuz yargıdan yalnız ikisinin (ayrılış, Akademi) görüntüsü var. İskelet bu bölümü 7–8. adım (dönüş ve değişim) sayıyor; yazıldığı hâliyle hikâye sonrası yorum gibi duruyor. Kural: hikâye bitince izleyici gider; somut olay tutar.
- F06 art arda üç soyut cümle (istek söndü / çürüyordu / başı dönmüştü).
- Öneri: bir sahne. Platon'un masası, rulo, ilk satır "Sokrates dedi ki". Görüntüde işaretli canlandırma serbest; plan §6'daki "yazı yalnız Platon'un elinden çıkar" kuralı tam burada çalışır. F09 bu sahnenin cümlesi olur. F06 tek cümleye iner.
- Ek malzeme (isteğe bağlı, [DL III.5], "anlatılır ki"): genç Platon tragedya yazıyordu; Sokrates'i dinleyince şiirlerini ateşe attı. B08'de Platon'a bir giriş sahnesi verir ve D04'ü aynalar: öğrenci şiirlerini yakar, hoca hücrede şiire başlar. Geç anlatı; "anlatılır ki" ile.

**Ö22. Son 2 dakikada yeni ad yükü ve dağılan son: F15–F17**
- F02'den sonra gelen adlar: Phaidon (kitap adı), Akademi, Jacques-Louis David, Ksenophon, ikinci bir mektup, Antisthenes, Diyojen. Kural: ikinci yarıda yeni ad kaybettirir.
- **F16 (Ksenophon):** "onun Sokrates'i başka bir adam" soyut; nasıl başka? Gözümün önünde bir şey yok. Ya tek somut farkla verilir ya çıkarılır. (Somut fark adayı, **bellekten, kaynağı depoda yok:** Ksenophon'un *Savunma*'sında Sokrates ölümü yaşlılığın dertlerinden kurtuluş olarak da ister. Okunmadan kullanılmaz.) Çıkarılırsa F17 aynı işi görüyor.
- **F15 (merdivendeki Ksanthippe):** yeni bir görüntü, ama cümlenin söylediği bir şey yok. Ya bağlanır ("Kitapta sabah gönderilen kadın, tabloda hâlâ merdivende") ya çıkar. Ö12'ye de bağlı.
- **F17:** asıl cümleye gelmeden 17 kelime ön açıklama; ve B09, B12, F06'daki "mektup"la karışır. "Başka bir mektup var; büyük ihtimalle Platon'un değil. İçinde şu cümle geçer: …" diye bölünsün. Tırnak doğru: [L2 314c] "no treatise by Plato exists or will exist, but those which now bear his name belong to a Socrates become fair and young".
- **F10–F11 ile F12 arasındaki bağ kurulmamış:** Sokrates "yazı resme benzer, sorarsan susar" diyor; hemen ardından bir resim geliyor. "David'in tablosuna da soramayız: Platon orada mıydı?" türü tek yan cümle iki bloğu birbirine diker (labirent yapıda, cümlede değil).

**Ö23. F19: açık hüküm planlanandan bulanık; ikinci "bilmiyoruz"**
- Plan §1: "yaşayan kimin düşüncesi: Sokrates'in mi, Platon'un mu?" Senaryo: "onun düşüncesi mi, onu kaybeden öğrencinin **yası** mı?" "Yas" ilk kez burada geçiyor; düşünce ile yas aynı türden iki seçenek değil; ve Platon'un yası iç dünya iddiası.
- "Bunu bilmiyoruz" F04'teki "Bilmiyoruz"un tekrarı; iki açık hüküm (D19, F04) üstüne üçüncü.
- Öneri: "Ama bugün duyduğumuz ses kimin: Sokrates'in mi, onu yazan öğrencinin mi?" ("Bunu bilmiyoruz" atılır; soru yeter.)

### Kullanıcının okuması

**Ö24. "Geride bıraktığını düşündüğü şey düşünce mirası; aynen öyle de oldu": senaryo ikinci yarıyı taşıyor, birinci yarıyı taşımıyor. Kaynakta iki hazır sahne var, ikisi de kullanılmamış**
- Taşınan: "aynen öyle de oldu" (F08–F09, F18). Bedelin nedeni (C06, C10). Aile bir sahne (E10) ve bedelin merkezinde değil: doğru.
- Eksik: Sokrates'in **kendisinin** geride bir miras bıraktığını düşündüğü. Senaryoda bunu yalnız kurye söylüyor (E09), Sokrates değil. E09'un dayandığı 115c–d ise aslında başka bir şey söylüyor: "ben gidiyorum" (ruh). Kurye'nin okuması işaretli ("okuyorum") ama Sokrates'in kastı ile kurye'nin okuması ayrılmıyor.
- **Sahne 1, PH 115b (E07'nin hemen öncesi):** Kriton sorar: "Çocukların için ya da başka bir şey için bize bir isteğin var mı?" Sokrates: "Hep söylediğim şey, yeni bir şey değil: … **şimdiki ve geçmiş konuşmalarımızın çizdiği yolu izleyin**." Çocukları sorulan adam, konuşmaların yolunu vasiyet ediyor. Kullanıcının cümlesinin kaynaktaki tam karşılığı; ve bir olay.
- **Sahne 2, AP 39c–d (C12'nin hemen ardı):** hükümden sonra yargıçlara: "Beni öldürerek hesap vermekten kurtulacağınızı umdunuz. Tersine: **sizden hesap soranlar çoğalacak; şimdiye dek onları ben tutuyordum. Daha genç oldukları için daha sert olacaklar.**" Salonda yirmili yaşlarında Platon oturuyor (C03). "Aynen öyle de oldu"nun ekimi bu.
- Öneri: C12'den sonra bir cümle (39c–d), E07'den önce bir cümle (115b). E09 şöyle ayrışır: "Sokrates için bu, ruhun gideceği demekti. Ben başka bir şey de duyuyorum: geride kalacak olan bedeni değil, konuşması."
- **Kullanılmamış bir hediye, PH 115c:** "Sizi nasıl gömelim?" sorusuna ilk cevap: "Nasıl isterseniz; **yeter ki beni yakalayın, elinizden kaçmayayım**." Sonra güler. Kaçmayan adamın kaçma şakası; kapak A'nın ("KAÇABİLİRDİ. KAÇMADI.") yankısı. E08'in başına tek cümle.

**Ö25. Plandaki Sisifos köprüsü ve ana arama ifadesi senaryoda yok**
- Plan §1: "Sisifos köprüsü kalır: … tek bir cümle." Plan §2: ana kelime "Sokrates'in hikâyesi" anlatımda geçer. İkisi de `senaryo.json`'da geçmiyor ("hikâye" var, "Sokrates'in hikâyesi" yok).
- Öneri: ya eklenir ya plana "çıkarıldı, şu yüzden" diye yazılır. (Sisifos cümlesi F18–F21 zaten kalabalık olduğu için çıkarılabilir; bitiş ekranı öğesi yeter.)

---

## Küçük (Türkçe ve seslendirme)

Soyut ya da ilk duyuşta takılan cümleler:
- **B02** "bildiğini sandığı şeyi soruyor": neyi? Somut: "Bir devlet adamına 'bilgelik nedir' diye soruyor" kaynakta yok; güvenlisi: "Bilge diye tanınan bir devlet adamını sorguya çekiyor."
- **B04–B06** anlatı kipi -miş'e geçiyor, B07'de şimdiki zamana dönüyor, B10'da -di. -miş'in nedeni varsa söylensin: "Mahkemede kendisi anlatacaktı: her şey bir kehanetle başlamış."
- **B06** "kimse bilmiyordu": neyi? AP 21d: "ikimiz de güzel ve iyi bir şey bilmiyoruz; ama o bildiğini sanıyor, ben sanmıyorum." Öneri: "Vardığı sonuç: ötekiler bilmediklerini bildiklerini sanıyordu. O sanmıyordu."
- **C01** "yalnız soru sorduğu için": "yalnız" kulakta "tek başına" da duyulur. "Sadece".
- **C04** "ağlayan çocuklarını": kaynakta ağlayan sanık (AP 34c "with many tears, and brought forward his children"). "Sanıklar ağlar, çocuklarını mahkemeye getirip merhamet dilerdi."
- **C05** "bir varsayım sordu" Türkçe değil; sondaki "deseniz" seslendirmede havada kalıyor. Öneri (D13'teki "Diyelim ki" ile ayna): "Yargıçlara dedi ki: Diyelim beni bıraktınız, ama bir şartla: felsefeyi bırakacağım, bir daha yakalanırsam öleceğim." "Sonra" da atılsın: 29c, 34c'den önce.
- **C10** "Sus ve sessizce yaşa demek mi?": kim diyor, belli değil. "Peki gidip sussa, sessizce yaşasa?"
- **D01** "yola çıkmıştı": PH 58a–c geminin kıçına çelenk takıldı (sefer başladı). "Kutsal sefer başlamıştı" daha doğru.
- **D06** "Hücrede emin olmak istedi": neyden? "Rüyaya borçlu kalmak istemedi."
- **D07** "ama onların da onun olduğu şüphelidir": zamir yığını. "Onların bile Sokrates'e ait olduğu şüpheli." [DL II.42] iki örnek veriyor (ilahinin başı ve bir masalın başı); "birkaç dize" daha doğru.
- **D14** "kişiler bozarsa": "herkes kendi kafasına göre bozarsa".
- **E08** "sözlerini sıralayan": çeviri kokuyor. "Şu an sizinle konuşan, tartışan Sokrates benim."
- **E16** "gözlerini açarak baktı": "her zamanki gibi, iri gözleriyle dik dik baktı".
- **E18** "Öğrencileri artık tutamadı": nesne yok, "onu tutamadı" gibi duyuluyor. "Öğrencileri gözyaşlarını artık tutamadı." Ardına kaynağın olayı eklenebilir: "Utandılar, sustular" (PH 117e), E19'dan sonra.
- **E26** "iki bin yıldır": 2.400 yıl. "İki bin yılı aşkın süredir". (Ö20/3 tutarsa cümle zaten değişir.)
- **F04** "gidemedi mi, gidemeyeceğini mi anladı": kulakta karışıyor. "Gerçekten hasta mıydı, yoksa gitmeye dayanamadı mı?"
- **F08** "konuşmaların": nutuk gibi duyulur. "Diyalogların".
- **F11** "susar, hep aynı şeyi söyler": kulakta çelişki. PHR 275d'de susan resim, hep aynı şeyi söyleyen yazı. "Resimdeki insana soru sorarsan susar. Yazı da öyle: ne sorarsan sor hep aynı şeyi söyler, kendini savunamaz."
- **F18** üç yargılı özet cümle, ardından F19 soru: art arda iki soyut. F18 bir görüntüye bağlansın (rulolar, Akademi).
- **F20–F21** sırası: açık hüküm (F19) ile son soru (F21) arasına bölüm tanıtımı giriyor. F19 → F21 → F20 denenebilir; ama `kanal/BAKIS.md` "son cümle izleyiciye soru" dediği için şimdiki sıra da savunulur. "Ekranda" kelimesi her iki sırada da bitiş ekranının içinde.
- **F20** "fıçı": [DL VI.23] "tub" (küp, pithos). Diyojen bölümü "küp" diyecekse burada da öyle.

Kaynak ayrıntısı:
- **A02** "Felsefe tarihinin en bilinen adı": ölçülemez. "En bilinen adlarından" (ya da Ö2'deki gibi atılır).
- **B11** "masum bir adam": AP "unjust" diyor, [L7 324e] "one of the citizens". "Suçsuz bir yurttaş" savunulur; kalabilir.
- **B13** "bu kez demokrasi mahkemeye çıkardı": davayı üç yurttaş açtı; [L7 325b] "certain men of authority". Retorik olarak kalabilir.
- **C02** "iki madde": AP 24b üçüncü bir yan da sayıyor ("other new spiritual beings"). İki madde savunulur; açıklamada tam metin verilebilir.
- **C11** öncesinde Sokrates'in ilk "ceza" önerisi şehir konukevinde ömür boyu yemek (AP 36d; [DL II.42]). Somut, akılda kalan bir olay ve C12'yi ("ölümü seçti") açıklıyor. İsteğe bağlı tek cümle.

Seslendirme (`tts` alanı):
- **Özel adların yazımı Emrullah'ı şaşırtır:** Phaidon ("p-haidon" okunur; `tts` "Faydon"), Ksenophon ("Ksenofon"), Jacques-Louis David ("Jak Lui David"), Ksanthippe, Asklepios, Antisthenes. Tam çekimden önce bu altı adla tek cümlelik deneme istemek, yanlış okunan bölümü yeniden üretmekten ucuz (her tekrar ücretli).
- **Tırnaklar `tts`'te yok:** A03 "…tuhaf bir cümle var: Platon hastaydı sanırım." ve F03 iyi; ama **E05** "Sokrates Kriton'a baktı. Biri onu eve götürsün." tırnaksız ve "dedi"siz, anlatıcının emri gibi duyulur. "…baktı ve dedi ki: Biri onu eve götürsün." **B12** "hocası için, zamanının en adil insanı der": virgül duraklaması yetmeyebilir; "şöyle der:".
- **E24** `tts` "Kriton, ödenecek, dedi, başka bir şey var mı?": üç virgül, kim konuşuyor karışır. "Kriton cevap verdi: Ödenecek. Başka bir şey var mı?"
- **A06, F12** yıllar yazıyla: iyi (A06 için E1).

---

## Tutan ve dokunulmaması gerekenler
Kaynakla tek tek karşılaştırdım; şunlar tutuyor:
- A01 (PH 117a–b; KR 45a–c) · B01 (PHR 229a "you are so always"; AP 17c) · B03 (AP 21d) · B04 (AP 21a) · B07 (AP 23c) · B09–B12 ([L7 324b–e]) · C03 (AP 34a) · C07 (AP 36a) · C09 (AP 37d) · C10'un ikinci cümlesi (AP 38a) · C11 (AP 38b) · D02–D03 (PH 58b–c, 60a) · D05–D06 (PH 60e–61b) · D08–D09 (KR 43a–b) · D11–D15 (KR 45a–d, 50a–b, 52c) · D17–D18 (KR 54d) · E02–E04 (PH 59d–60a) · E07–E08 (PH 115c) · E10 (PH 116a–b) · E12'nin `alt`'ı ve "kim ağlıyor" ayrımı (PH 116c–d) · E13 (PH 116e) · E16–E17, E19–E20, E22–E25 (PH 117b–118a) · E27 (PH 118a) · F02–F03 (PH 59b) · F07 ([DL III.7] "a gymnasium outside the walls, in a grove") · F11'in içeriği (PHR 275d–e) · F14'teki yaş ([DL III.6]) · F17 ([L2 314c]) · F20 (PH 59b; [DL VI.21]).
- **C05–C06 varsayım olarak sunuluyor:** doğru (AP 29c "if you should say to me"). Gerçek teklif gibi anlatılmamış.
- **B06:** halk arasındaki "bildiğim tek şey…" kullanılmamış; doğru karar.
- **E23:** son söz tek ve doğru (PH 118a).
- **Dinî karşılaştırma:** görmedim. Suçlama, kehanet, Apollon, Asklepios kendi bağlamında; Kybele benzetmesinin ve 54e'nin çıkarılması yerinde.
- **Ölüm sahnesinin sırası** (E15–E25) kaynağın sırası; olay olay ilerliyor, yorum yok. Filmin en sağlam bölümü.
- **Hücre bölümü (D08–D18):** tek mekân, iki kişi, somut. D13'ün "Diyelim ki" kuruluşu iyi.
- **F21** son soru başlığa dönüyor.

---

## Özet
**Engelleyici (5):** E1 A06 `tts` yılı 499 okunacak · E2 E12 `tts` "ona" · E3 E21 "görevli" iki ayrı kişiyi birleştiriyor · E4 D16 "gidersen" ters anlaşılıyor · E5 D10 "yarın ölecekti" kaynakta Kriton'un tahmini.

**En önemli üç öneri:**
1. **Ö24:** kullanıcının okumasını Sokrates'in kendi ağzından verecek iki sahne kaynakta hazır ve kullanılmamış: AP 39c–d (hükümden sonra "sizden hesap soranlar çoğalacak, daha genç olacaklar") ve PH 115b (çocukları sorulunca "konuşmalarımızın yolunu izleyin"). Yanında 115c'nin kaçma şakası.
2. **Ö20 + Ö21:** Platon bölümü kancayı tekrar edip "bilmiyoruz" diyor ve elli yılı beş soyut cümlede geçiyor. D2'yi yeni bir olayla kapatın (üç ad; "sanırım"; doğrulanırsa Most'un horoz okuması) ve Platon'a yazarken bir sahne verin.
3. **Ö1 + Ö2 + Ö18:** kanca: kitabı Platon'un yazdığı söylenmeden "yani anlatan adam yoktu" denemez; kanca 44 sn ve üç soru. Kriton ve Ksanthippe ilk perdede ekilsin, Ksanthippe'nin kim olduğu söylensin.

Seslendirmeden önce ayrıca: **Ö12** (David'in tablosundaki Platon ve Ksanthippe hâlâ yalnız Wikipedia'ya dayanıyor) ve **Ö14** ("zehir" kelimesi senaryoda hiç yok).
