# Seneca: birincil kaynak metinleri (kamu malı çeviriler)

2 Aralık 2026'da indirildi. Her dosyada satırlar numaralı (`NNN  metin`, 100 karakterde sarılı); başta künye bloğu var; bölüm işaretleri satır içinde (`[XV.63]`, `[61.10.2]`, `[104.2]`). Atıf biçimi: `dosya:satır`.

| Dosya | Eser ve bölümler | Çevirmen, baskı | URL | Kamu malı dayanağı |
|---|---|---|---|---|
| `01_tacitus_annales_church_brodribb.txt` | Tacitus, *Annales* XII.8; XIII.2–3, 42–43; XIV.2, 7, 11, 52–56; XV.45, 56, 60–65 | A. J. Church (ö. 1912) ve W. J. Brodribb (ö. 1905), Macmillan 1869/1876 | Perseus GitHub `phi1351.phi005.perseus-eng2.xml` | Çevirmenler 1912'den önce öldü. Perseus'un kodlaması CC BY-SA 4.0 |
| `02_tacitus_annales_jackson_XV60-65.txt` | *Annales* XV.60–65 (+ XIII.42), çapraz kontrol için | John Jackson, Loeb 1937 | LacusCurtius `Tacitus/Annals/15C*.html`, `13B*.html` | Thayer'a göre ABD'de kamu malı. Ölüm+70 ölçüsü için Jackson'ın ölüm yılı doğrulanmadı, uzun alıntı 01'den yapılmalı |
| `03_cassius_dio_cary.txt` | Dio 61.10, 61.12, 62.25 | Earnest Cary, Loeb vol. VIII, 1925 | LacusCurtius `Cassius_Dio/61*.html`, `62*.html` | 1925 yayını, ABD'de kamu malı (Thayer). Cary'nin ölüm yılı doğrulanmadı |
| `04_suetonius_nero_rolfe.txt` | Suetonius, *Nero* 7, 35 (Seneca 35.5'te), 52; ek olarak sonda 6.1 (İngilizce ve Latince, `04:71-87`) | J. C. Rolfe (ö. 1943), Loeb 1914 | LacusCurtius `Suetonius/12Caesars/Nero*.html` | 1914 yayını, ölüm+70 dolmuş |
| `05_seneca_de_vita_beata_stewart.txt` | *De vita beata* XVII–XVIII, XXI–XXIII | Aubrey Stewart (ö. 1918), *Minor Dialogues*, Bell 1889 | Gutenberg #64576 (ayna gutenberg.pglaf.org) | 1889, ölüm+70 dolmuş |
| `06_seneca_de_brevitate_vitae_stewart.txt` | *De brevitate vitae* I, III | Stewart 1889 | aynı | aynı |
| `07_seneca_de_clementia_stewart.txt` | *De clementia* I.1 | Stewart 1889 (aynı cilt) | aynı | aynı |
| `08_seneca_epistulae_gummere.txt` | Mektup 1 (tamamı); 13.14; 24.4; 67.7; 104.1–5; 104.27–28. Ep. 70 ve 77 için yalnız işaretçi var | R. M. Gummere, Loeb 1917/1920/1925 | Wikisource `Moral_letters_to_Lucilius/Letter_N` | ABD'de kamu malı (1929 öncesi). **Görevdeki "Gummere died 1930" yanlış:** Gummere 1883–1969. Ölüm+70 ölçüsüyle (TR/AB) 2039'a kadar korumada sayılabilir; anlatımda Latinceden kendi çevirimiz önerilir |
| `09_latince_anahtar_cumleler.txt` | Latince: Tac. XIII.42, XV.60–65 (Fisher 1906, Perseus); Suet. *Nero* 7.1, 35.5, 52 (LacusCurtius); *De vita beata* 17–18, *De brevitate* 1, *De clementia* I.1.1–4 (The Latin Library); mektuplar 1, 13.14, 24.4, 67.7, 104.1–5, 104.27–28 (Perseus, Gummere'nin Loeb Latincesi) | — | dosya içinde | Antik metin, 1906–1925 baskıları |
| `10_tacitus_annales_latince.txt` | Tacitus'un Latince tam metni: XII.8; XIII.2–3, 42; XIV.11, 52–56; XV.45, 56, 60–65 | C. D. Fisher, Oxford 1906 | Perseus `phi1351.phi005.perseus-lat2.xml` | Antik metin, 1906 baskısı. Alt bölüm numarası yok, yalnız bölüm numarası var |
| `11_seneca_latince.txt` | Seneca'nın Latince tam metni: *De vita beata* XVII–XVIII, XXI; *De clementia* I.1.1–2; Ep. 104.1–3; *Ad Helviam* 6–9 | The Latin Library (diyaloglar), Perseus/Gummere Loeb (mektuplar) | dosya içinde | Antik metin |
| `12_seneca_ad_helviam_stewart.txt` | *Ad Helviam* VI–IX, Stewart'ın dipnotlarıyla | Stewart 1889 | Gutenberg #64576 (ayna) | 1889, ölüm+70 dolmuş |
| `13_cassius_dio_60.txt` | Dio 60.8 (Seneca 60.8.5'te) | Cary, Loeb vol. VII, 1924 | LacusCurtius `Cassius_Dio/60*.html` | 1924 yayını, ABD'de kamu malı. Thayer'a göre sayfa "not yet been proofread" |

## Alınamayanlar ve sorunlar
- **Cassius Dio'nun Yunancası (61.10, 62.25) alınamadı.** Perseus `tlg0385` yalnız 36–55. kitapları içeriyor; LacusCurtius'ta 61–62 için Yunanca sayfa yok (404). Limon ağacı masaların Yunanca karşılığı doğrulanmadı. Boissevain baskısına (1901, archive.org) bakılmalı.
- Wikisource API'si 429 verdi (Church & Brodribb'in orada okunması denendi). Tacitus bu yüzden Perseus'tan alındı. Perseus'un notuna göre dijital metin, Church & Brodribb'in "1942 Modern Library" yeniden basımına dayanıyor ve bu basımda erken baskılardan farklar var. Doğrudan konuşmanın tırnakları dijital metinde yok.
- www.gutenberg.org 503 verdi; Stewart metni pglaf aynasından alındı.
- The Latin Library'deki mektup sayfalarında bitişik kelimeler vardı ("quidemsubrepentem"). Mektupların Latincesi bu yüzden Perseus'tan alındı.
- Ep. 24.6–8 (Cato'nun ölümü) yöntem tasviri içerdiği için alınmadı. Ep. 70 ve 77 alınmadı (görev gereği).
- Görevdeki "I must spare my life for her sake" cümlesi 104.1–5'te bu sözlerle **geçmiyor**. En yakın yer 104.2–3 (`08:90-103`).

## Doğrulanacak olgular (yalnız metinden)
- **Son sözler:** Tacitus, Seneca'nın kâtiplere yazdırdıklarını aktarmıyor: "dictated much to them which, as it has been published for all readers in his own words, I forbear to paraphrase" (`01:309-311`; Latincesi "quae in vulgus edita eius verbis invertere supersedeo", `09:78`). Metindeki tek doğrudan son söz libasyon cümlesi: "I offer this liquid as a libation to Jupiter the Deliverer" (`01:327`; Latincesi "libare se liquorem illum Iovi liberatori", `09:90`).
- **"İmago vitae":** "the pattern of his life" (`01:288-289`), "the image of his life" (`02:48-49`), Latincesi "imaginem vitae suae relinquere" (`09:61`). Tabletler konusunda iki çeviri ayrılıyor. Church & Brodribb "tablets on which to inscribe his will" diyor (`01:286`), Jackson "the tablets containing his will" (`02:46`). Latincesi "poscit testamenti tabulas" (`09:59`).
- **Atina zehri:** Seneca zehri Statius Annaeus'tan istiyor ve zehir "provided himself… the same drug which extinguished the life of those who were condemned by a public sentence of the people of Athens" diye anlatılıyor (`01:321-324`). Latincesi "provisum pridem venenum quo damnati publico Atheniensium iudicio extinguerentur" (`09:87-88`). Metinde "baldıran" (cicuta) kelimesi **yok**. Baldıranı Seneca kendisi anıyor: "Cicuta magnum Socratem fecit" (`09:258`), "Socrates was ennobled by the hemlock draught" (`08:52`).
- **XV.63–64'teki sıra:**
  1. Seneca ile Paulina bileklerini aynı darbeyle kesiyor (`01:304-305`).
  2. Kan yavaş aktığı için Seneca bacak ve diz damarlarını da kesiyor.
  3. Paulina'yı başka odaya gönderiyor (`01:307-309`).
  4. Kâtiplere yazdırıyor.
  5. XV.64'e geçerken anlatım Paulina'ya dönüyor: Nero ölümünü yasaklıyor, askerlerin isteğiyle kollarını sarıyorlar (`01:313-320`).
  6. "Seneca meantime": zehri içiyor ama etki etmiyor (`01:320-325`).
  7. Sıcak su havuzuna giriyor ve libasyon sözünü söylüyor (`01:325-327`).
  8. Hamama taşınıyor, buhardan boğuluyor ve törensiz yakılıyor; bunu vasiyetine ek bir notla kendisi istemişti (`01:327-330`).
- **Paulina:** ölmeye kendisi karar veriyor: "she too had decided to die" (`01:299-300`). Kalabalığın kuşkusu: "as the vulgar are ever ready to think the worst… she yielded to the charms of life" (`01:315-318`). Latincesi "ut est vulgus ad deteriora promptum" (`09:82`). Solgunluk ve sonraki yıllar: "a few subsequent years… countenance and frame white to a degree of pallor" (`01:318-320`; Latincesi `09:85`). Tacitus, kolların bağlanmasının onun bilgisiyle olup olmadığını "doubtful" diye bırakıyor (`01:315`).
- **Dio'nun farkı:** Dio'ya göre Paulina'nın ölmesini Seneca istiyor ve damarlarını da o açıyor ("It was his wish to end the life of his wife… So he opened her veins as well as his own", `03:56-58`). Ölümünü askerler hızlandırıyor ve Paulina sağ kalıyor (`03:58-59`). Bunun Tacitus'la (`01:299-304`) çeliştiği not edilmeli.
- **Para:** Suillius'a göre Seneca "within four years of royal favour amassed three hundred million sesterces" (`01:68-69`; Latincesi "intra quadriennium… ter milies sestertium", `09:27`). Dio da aynı rakamı veriyor: "300,000,000 sesterces… five hundred tables of citrus wood with legs of ivory, all identically alike" (`03:24-25`). Dio'nun 61. kitabı yalnız Bizans özetlerinden geliyor.
- **Emeklilik isteği:** Nero emekliliği reddediyor, ardından "To these words the emperor added embraces and kisses; for he was formed… to veil his hatred under delusive flattery" (`01:219-220`). Suetonius'ta Nero "had sworn most solemnly… he would rather die than harm him" (`04:54-56`).
- **Zehir söylentisi (XV.45):** Tacitus bunu "according to some writers" diye veriyor; azatlının adı Cleonicus. Seneca'nın yiyeceği "wild fruits, with water from a running stream" (`01:234-238`).
- **Ağrippina mektubu:** "it was… Seneca who was in ill repute, for having written a confession in such a style" (`01:145-146`). Dio ise Seneca'nın Nero'yu cinayete kışkırttığını yazıyor ama "or so many trustworthy men have stated" diye çekinceyle (`03:40-41`).
- **Yazım farkı:** Church & Brodribb XV.65'te "Sabrius Flavus" yazıyor (`01:332`); Latincesi ve Jackson "Subrius" (`02:93`). Dijital metindeki yazım hatası olabilir.

## Ek (K2): Korsika, sürgün, Nero'nun doğumu
- **Korsika adı:** *Ad Helviam*'ın Latincesinde (The Latin Library) "Corsica" kelimesi **geçmiyor**. 6.4'teki ada listesi "Sciathum et Seriphum, Gyaram et Cossuran" (`11:126-127`); Cossura bugünkü Pantelleria. Stewart aynı yeri "Gyarus and Corsica" diye çevirmiş (`12:34`), yani farklı bir okuma ya da düzeltme izliyor; başka bir Latin baskısıyla karşılaştırılmalı. Seneca adayı adını vermeden anıyor: "hoc saxum" 6.5'te (`11:128`), "haec ipsa insula" 7.8'de (`11:174`). Stewart burada "this very island[1]" (`12:95`) diyor ve dipnotuna "[1] Corsica." yazıyor (`12:185`). Tacitus XII.8 de adayı adlandırmıyor, yalnız "veniam exilii" diyor (`10` XII.8).
- **Sürgünün süresi:** bu dosyalardaki hiçbir kaynak süreyi açıkça vermiyor. Yalnız iki tarih var: Dio 60.8.5 sürgünü Claudius'un ilk yılında (MS 41) anlatıyor (`13:23-26`), Tacitus XII.8 geri çağrılmayı MS 49 olaylarında veriyor (`01:13-24`). "Sekiz yıl" bu iki tarihten yapılan bir çıkarım; metin bunu söylemiyor.
- **Nero'nun doğumu:** "born at Antium nine months after the death of Tiberius, on the eighteenth day before the Kalends of January, just as the sun rose" (`04:73-74`). Latincesi "XVIII. Kal. Ian." (`04:82`), yani 15 Aralık (MS 37). Yıl metinde açıkça yazmıyor.
- **Dio 60.8.5:** Messalina, Julia'yı sürgün ettiriyor: "trumping up various charges against her, including that of adultery (for which Annaeus Seneca was also exiled)" (`13:24-25`).

