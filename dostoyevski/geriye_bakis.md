# Dostoyevski: geriye bakış (31 Aralık 2026, film bitene kadar eklenir)

> Filmin oyununu açık eder.

## Ne işe yaradı
- **Zweig derinliği bir olaydan değil, bir sabahtan geldi.** Bir ömrü anlatmak yerine beş dakika, yaşandığı uzunlukta. İzleyici bilgiyi değil süreyi hissediyor.
- **Oyun sözün altında saklı durdu.** Son elli saniyede söz yok, beş küçük şey var; sonra sözün hiç değinmediği yerlerde yeniden geçiyorlar. Kör okur da dış izleyici de sonu kendi cümlesiyle doğru anlattı.
- **Film saati tek dosya.** Bütün planlar sözcüklere bağlıydı; gerçek ses gelince 122 planın hiçbiri elle taşınmadı.
- **Üç yüz saniye bağlı, gerisi serbest.** Beş dakikanın içindeki sözler T0'a göre sabit, dışındakiler sesin boyuna göre akıyor.

## Ne zaman yaktı
- **Kol ve el en zayıf yer.** Dirsekten görünen geniş kol ucuz duruyor; yakın planda, yandan ya da yukarıdan giren, yeni olan el inandırıyor. Yeni sahnede önce bu denenir.
- **Altın süs katın üstünden parlıyor.** Metal katmanı saydamlık dinlemez; solan resmin altında süslü zemin olmaz.
- **Söz bir duygu söylüyorsa yüz de onu söylemeli.** "Gülümsedi" derken durgun duran yüz ancak ikinci tam izlemede yakalandı. Metindeki her duygu sözü (gülümsedi, heyecanla, öfkeyle) için o anın karesi tek tek açılıp bakılır.
- **Kesitin ortasında başlayan parça dış izleyiciyi yanıltıyor.** Sahne başından sahne sonuna kesilir, yoksa "ses birden giriyor" gibi boş itiraz gelir.

## Ses
- **Eş yazılan söz seslendirmede sınanır.** "Karlı" iki çekimde de "kârlı" çıktı. Metin karşılaştırması bunu göremez, kulak ya da ölçüm görür. Kâr/kar, hâlâ/hala, ad/at gibi sözler seslendirmeden önce taranır; yerine başka söz konur ("karla kaplı").
- **Kitap adına ek getirilmez.** "Budala'da bir adam" bağlaç gibi okundu. "…: Budala. Orada bir adam" hem okuyana hem dinleyene açık.
- **[quietly] ve [softly] bölümün yalnız ilk cümlesini fısıltıya düşürüyor,** sonra ses 10–13 dB sıçrıyor. Alçak ses için [calmly] yeter; karışımda düzey ayarlanır.
- **Satır ortalaması yetmez.** Müzik satır boyunca 13 dB altta olsa da tek hece kaybolabiliyor. `miks.py` artık sözcük sözcük ölçüp yalnız o hecede çekiyor; yeni filmde aynı araç kullanılır.
- **Dış izleyiciye bir kez yalnız ses sorulur.** Görüntüyle birlikte sorulan üç izlemede fısıltının duyulmadığı hiç söylenmedi; "görüntüye bakma, dinle" denince ilk turda çıktı. Aynı istem iki kez koşulunca ikinci listenin çoğu ölçümde tutmuyor: iki tur yeter.
- **Uzun çekim sürerken ağır ses işi koşulmaz:** `film_ses.py` belleği doldurdu, çekimin bir işçisi öldürüldü. Dilimler kaldığı yerden sürüyor ama yarım dilimler yanıyor.
- **İki çekim gerçekten işe yaradı:** on iki bölümün beşinde bir çekim yanlış sözcük okumuştu, öteki temizdi.
- Bütün metin + düzeltme 11.444 kredi (10.970 harf × 2 + 480).

## Dış izleyici
- İki tam izlemenin toplamı yaklaşık iki yüz iddia; dörtte biri kadarı karede tuttu. Tutanların en değerlileri söz ile görüntünün ayrıldığı yerlerdi, en boşları "eklem çizgisi görünüyor" türünden üslup itirazları.
- **Ses iddiası ölçülmeden düzeltilmez, ama ölçüm başka bir şey bulabilir.** Trampet için açılan ölçüm asıl sorunu müzikte gösterdi.
- **Kendi denetim aracım da yanılır.** Altyazıyı karenin üstüne basan betik on sekiz saniyeye kadar kayıyordu; film doğruydu. Sonuç tuhafsa önce araç sınanır.
- **Teslimde "engel" diye yazılan yedi madde boş, dipnottaki beş madde doğru çıktı** (`araclar/izle/README.md`). Metinde adı geçen her nesne (yeni kalemler, araba, haç) için son çekimden önce kare açılıp "elinde mi, takılı mı, değiyor mu" diye bakılır; bu denetim çekimden önce yapılsaydı on sekiz dilim yeniden çizilmezdi.

## Çekim ve teslim
- **Uzun çekim iki saatlik süre sınırına çarpıyor.** 273 dilimlik film iki parçada çizildi; dilimler `.tamam` işaretiyle kaldığı yerden sürüyor. Çizim `skia` olan ortamla başlatılır (`/root/.venv-cam/bin/python`), sistem python'uyla açılmıyor.
- **Teslim kopyası, dış izleyicinin son okumasından önce kodlanmaz.** Bir kez boşuna başlatıldı.
- **Kapaklar 1280×720 teslim edilir;** 1920 boyunda çizilince teslim denetiminden kalıyor (`kapak.py` ölçek .6667).
- **Donuk plan denetimi 60 karelik filmde her ağır planı donuk sanıyor** (51 aralık). 12 kareye indirilmiş kopyada ikiye düştü, ikisi de bilerek duran an.
