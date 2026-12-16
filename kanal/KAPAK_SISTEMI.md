# Kapak sistemi (27 Kasım 2026)

Kullanıcı "tek bir kapak sistemimiz olsun" dedi ve tasarımı başkana bıraktı. Başkanın ilk önerisi (her kapağa köşe rozeti: kanal avatarı) kendi eleştirisinde ve bağımsız bir gözden geçiricide **reddedildi**:
- Akışta avatar zaten başlığın yanında görünüyor. Telefonda rozet 10–15 px'lik bir nokta; 579 aboneli kanalın logosunu kimse tanımıyor.
- Koyu kapaklarda altın daire ikinci parlak leke olur ve "tek odak" kuralını çiğner.
- Yazının yerine göre köşe değiştirmek zorunda kaldı; değişen rozet sistem değildir.
- Bazı kapaklarda yazıya ya da seri etiketine bindi (Mary A, Medici).

## Neden farklı kanallar gibi görünüyoruz?
Fark üsluptan değil, yazıdan ve yerleşimden geliyor. Gravür, vazo ve ağaç baskı gibi her videonun ayrı üslubu kanalın imzasıdır.
- Üç yazı ailesi var:
  - altın degrade serif: Sisifos, Prometheus, Medici, Şarlken;
  - kırmızı slab: Abdülhamid;
  - fildişi Bebas: Milton'dan bu yana.
- En aykırı kapak Orfeus: doygun mavi-turuncu, karikatür yüz, sarı yazı.
- Yazı kapakların yarısında solda, yarısında sağda; vurgu rengi her videoda başka.

## Tavsiyeler (3 Aralık: zorunlu değil, kullanıcının kararı; sapma `uretim_plani.md`'ye tek satır)
1. **Yazı solda ve üstte, figür sağda.** Sağ alt köşe süre rozetine kalır. Yazının kenarı değişmez.
2. **Yazı:** Bebas Neue, fildişi `#F3EAD7` (açık zeminde lacivert `#101B33`), en fazla 2 satır ve 2–4 kelime. Yalnız tek kelime vurgu renginde olur.
3. **Tek vurgu rengi:** yazının vurgusu, görüntüdeki tek renkli nesneyle aynı renktir (Mary'nin kırmızısı, Lale'nin lalesi, Çernobil'in çayı). Böyle bir nesne yoksa altın `#E2B04F` kullanılır.
4. **Kapak filmin üslubundan gelir; karenin en parlak noktası odaktaki nesnedir.** (3 Aralık'ta değişti; önceki metin: "Zemin bastırılmış: lacivert, sepya ya da gri. Doygun ya da karikatür palet kullanılmaz.")
   - Neden değişti: "doygun palet yok" maddesi veriden değil, Orfeus kapağının aykırılığından çıkmıştı. Orfeus'un asıl sorunu doygunluk değil, filmde olmayan karikatür yüz ve sarı yazıydı (kapak filmin üslubundan sapmıştı). Madde vazo üslubuyla da çelişiyordu: Narkissos kapağı turuncu vazo, doygunluğu %74. Sisifos (en çok tıklanan) bu kuraldan önce, doygun vazo üslubuyla yapılmıştı.
   - Kalan: zemin odaktan sönük olur (tek odak kuralı), vurgu rengi tek kalır (kural 3), kapakta filmde olmayan bir çizim dili kullanılmaz.
   - Doygun mu sakin mi sorusu artık bir **test sorusudur**: rakip akış testi (`araclar/kapak/rakip_akis.py`) aramadaki kapaklara göre hangisinin ayrıştığını gösterir. Mitoloji aramasında rakipler turuncu-sepya (sakin kapak ayrışır); Stanford aramasında rakipler doygun (bizimkiler en sakin).
5. **Yazı tek bir çelişki söyler ve cevabı saklar.** Açık kazanan iki test de bu kalıptaydı: "NEDEN GÜLÜYOR?" %62,5 ve "ANLADI. YİNE DE GİDEMEDİ." %61.
6. **Tekrar eden öğe logo değil, düzenin kendisidir:** aynı kenar, aynı yazı, tek renk. Rozet, çerçeve ya da şerit eklenmez.

## Yayımlanmış videolar
- Sisifos'a dokunulmaz: hâlâ havuz taşıyan tek video ve A/B testinin galibi.
- Testi süren kapaklara (Narkissos, Mary Stuart) test bitmeden dokunulmaz.
- Yeniden yapılabilecekler: önce Orfeus, sonra istenirse Abdülhamid. Şarlken ve Medici kendi seri düzenleriyle kalabilir. Toplam iş bir saati geçerse bırakılır; o emek yeni videonun paketine harcanır.

## Beklenti
Kapak sistemi gösterim sorununun küçük bir parçasıdır. Tıklama oranı zaten medyanın üstünde. Asıl kaldıraçlar şunlardır (`analiz/2026-11-27-marka-altyapi.md`):
- şerit ve dizi;
- videolar arası bağlantı;
- ana sayfa sekmesi;
- konu dışı Shorts üretmemek.

- **Test gözlemi (30 Kasım, iki video; kural değil):** eylem ya da bedel söyleyen yazı, yer gösteren yazıyı geçti: Narkissos "ANLADI. YİNE DE GİDEMEDİ." %61 / "O BENİM" %38; Dorian "BİRKAÇ CÜMLE YETTİ" %59 / "GERÇEK YÜZÜ BURADA" %40 (48. saat, testler sürüyor). Üçüncü videoda da görülürse kapak yazısı kuralına girer.

## Kapak hunisi (3 Aralık 2026; deneme, ilk video Aristoteles)
Kullanıcı onayladı. Fikir şu: kapak çizmek ucuzladı ama tartışmak ucuzlamadı. İki taslak çizip aralarında karar vermek yerine çok taslak çizilir, ucuz testlerle elenir. Paketleme kanalın asıl darboğazı (Dorian: 3,9 B gösterim, TO %1,5). Trafik az olduğu için gerçek testte en çok 2–3 kapak ayrışır, bu yüzden eleme YouTube'dan önce yapılır.
1. **8–10 kapak**, her biri ayrı bir vaatle (ayrı kelime, ayrı nesne ya da ayrı an), gerçek film karesinden. Kurallar 1–6 geçerli. Aynı vaadin iki yazılışı ayrı kapak sayılmaz.
2. **Ucuz eleme**, test setiyle: 168×94 ve 120×68 küçültmede yazı okunuyor mu, odak haritasında (`araclar/kapak/odak.py`) tek odak var mı, rakip akışta (`rakip_akis.py`) ayrışıyor mu, simge ve kelime taraması temiz mi? Türkçe harfler doğru mu (İ'nin noktası, Ş/Ç çengeli, Ğ şapkası; 120×68'de de seçiliyor mu; 7 Aralık, Avenox kapak defterinden: üretim aracı büyük İ'yi I gibi çizebiliyor)? Geçemeyen kapak elenir; elenme gerekçesi tek satırla `uretim_plani.md`'ye yazılır.
3. **Üç kapak seçilir:** başkan ve Fable ayrı ayrı sıralar, gerekçesiyle. Fable'ın bulgusu yine iddiadır.
4. **YouTube "Test ve karşılaştır"**: üç kapakla (YouTube üçe izin veriyor).
- Bu bir **sapmadır** ("iki kapak taslağı" varsayılanından). Sınanabilir tahmini `analiz/tahminler.md` → KH1. Tutarsa varsayılan "huni" olur, tutmazsa iki taslağa dönülür.

## Yeni biçim adayı: derinlik yazısı (8 Aralık 2026; kullanıcının getirdiği afiş örneklerinden)
Kamu malı tablo ya da büst + dev yazı **figürün arkasında** (figür maskeyle yazının önüne alınır); isteğe göre gri + tek kırmızı vurgu.
- **Yapılabilir:** David *Sokrates'in Ölümü* ile deneme yapıldı (maske `rembg`, `isnet-general-use`; kodu MIT; model lisansı ve araç `lisans-kontrol` ile üretimden önce kaydedilir; araç yalnız maske çıkarır, görsel kamu malı).
- **Denemenin dersleri:** (1) yazının en çok üçte biri örtülür; Türkçe harfin ayırt edici parçası (Ç çengeli, İ noktası, Ğ şapkası) asla figürün arkasında kalmaz (denemede "KAÇMADI" "KACMADI" okundu); (2) kalabalık tablo küçük boyda tek odağı bozar; en iyi aday tek figür ya da büst (Sokrates C kapağı, Marcus büstü); (3) maskenin yarı saydam kenarları yazıyı hayalet gibi gösterir, maske eşiklenir.
- **Büst sürümü (8 Aralık, Sokrates C yazısıyla, ölçüt örneği):** büst sağda, dev vurgu kelimesi solda; büstün arkasına yalnız noktalama girer (üç turda bulundu: kelimenin ortasını örtmek "KA..DI", son harfi örtmek "KAÇMAD" okutuyor). Yayındaki testte kullanılmadı.
- **Kapak hunisinde bir aday olarak girer** (ikinci seriden; Odysseia'da kamu malı vazo resmi ya da gravür). Kural 1–6 ve test seti aynen geçerli.

## Yerleşim menüsü: Vane kapak kataloğundan (8 Aralık 2026; kullanıcının getirdiği skill)
Kaynak: github.com/VaneAi888/vane-gpt-image-skills, `skills/versatile-cover-designer/references/style-catalog.md` (MIT). Skill bir görsel üretim modeline fotoğraf düzenletiyor; **o yolu kullanmıyoruz** (görüntü kendi çizimimiz ya da kamu malı eser). Yalnız yerleşim fikirleri alındı, metin depoya kopyalanmadı; uygulanan yerleşim bizim kodumuz.
Kapak hunisine aday olarak (16:9'a uyarlanır; kural 1–6, Türkçe harf ve küçük boy testi aynen):
- **Heykel/büst arkasında dev işaret** (katalog 26 ve SCULPT örneği): dev harf ya da "?" büstün arkasında, okunacak yazı ayrı ve açıkta. Sokrates büst v2'de denendi.
- **Dikey dar başlık** (17, 35): kenarda dikey tek kelime; yanında figür. Uzun Türkçe kelimede küçük boyda zayıf, kısa kelimeyle.
- **Çapraz bölme çizgisi** (07, 94): kareyi bölen ince çizgi ya da renk bandı; iki an karşı karşıya (öncesi/sonrası).
- **Büyük renk alanı + küçük görüntü** (12): tek renk zemin, küçük ama keskin nesne (Gılgamış ekmeği, Sokrates kâsesi).
- **Yarı saydam dev harfler bütün karenin üstünde** (45): yalnız arka plan dokusu olarak; okunacak yazı ayrıca.
- **Oyuk/kesik dev harf içinden görüntü** (75): harfin içinden tablo görünür (bkz. "1917", "ROMAN" örnekleri).
Gerçek kişi + tanınan gerçek eser + bu yerleşimler: kullanıcının beğendiği "klas" C kapaklarının devamı.
