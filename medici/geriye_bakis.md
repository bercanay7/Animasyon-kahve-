# Medici: geriye bakış (26 Aralık 2026)

> Filmin sonunu açık eder.

## Ne işe yaradı
- **Aile tarihi tek cümleye indi:** "Bu adamı bize ver." Yedi olay, aynı mektup. İzleyicinin üç yüz yıllık bir aileyi ezberlemesi gerekmiyor; her sayfada aynı üç soruya bakıyor: kim istendi, kim açtı, bedeli ne.
- **Oyun, izleyicinin kendi cevabı.** Açılıştaki soru iki kez soruluyor; ikinci sefer aynı sözler, başka adam. Kör okur "kandırıldım" demişti; araya "o mektup buydu, bir katili verdin" cümlesi girince ikinci kapı hak edilmiş oldu.
- **Taş kakma üslubu Medici'nin kendi zanaatı.** Bir sahnenin taşı öteki sahnenin taşı oluyor; verilen adamın yerinde kendi biçiminde siyah boşluk kalıyor. Üslup ile konu aynı şeyi söyleyince ayrıca simge aramaya gerek kalmadı.
- **Bitmiş parçadan bakmak:** kusur aramak için sahneyi yeniden çizmek yerine kaba filmin parçalarından kare toplandı (`tara.py`, `sayfa.py`: kare ve altında o anki söz). Yirmi sayfa yirmi saniyede çıktı.

## Ne zaman yaktı
- **Önbellek şişmesi:** `O = duvar(...)` önbellekteki listenin kendisini veriyor, `O += ...` onu her karede büyütüyordu. Üç sahnede eski kareler altta birikti; bir parça altı dakikada bitmedi. Şimdi `onbellek` her seferinde yeni liste veriyor. **Yeni motorda kural: önbellekten çıkan liste kopyalanır.** Sınama: aynı kare iki kez çizilince parça sayısı aynı kalmalı.
- **Varsayılan şekiller simge taşıyor:** dört kollu yıldız haç, sikkedeki altı köşeli yıldız Davut yıldızı (banker sahnesinde kabul edilemez), mühürdeki dönen kollar gamalı haça yakın okunuyordu. Sırasıyla sekiz kollu ışıltı, Floransa zambağı ve beş yapraklı çiçek oldu. Yeni üslupta süsler üslup karesinde bir kez simge taramasından geçirilmeli.

## Düzeltme turundan (iki taze göz, elliye yakın kusur)
- **Kopuk kol en çok görülen kusurdu.** El doğru yerdeydi ama kol havada başlıyordu. Çare: kolun omzu gövdeden hesaplanır (`uzan`), kol kişiye bağlanır (`kolla`); gövdesi görünmeyen kol kadrajın dışından girer. Yeni figür motorunda kol baştan böyle yazılmalı, sahnede elle konmamalı.
- **Geçişte dağılan insan rahatsız ediyordu.** Kullanıcı sahnelerin birbirine dönüşmesini seviyor; dağılan duvarlar olsun, insanlar tek parça kalsın. Motor artık kişiyi etiketinden tanıyor ve bir sonraki sahnedeki eşine çeviriyor.
- **Siyah gölge iki iş birden göremez.** Bu filmde siyah siluet "verilen adam" demek. Papayı da gölgeyle göstermek hem kukuletalı cellat gibi okunuyor hem dili bozuyordu. Papalar gerçek kişi oldu, boşluk yalnız verilenlere kaldı.
- **Aynı oda, aynı yüz karıştırıyor.** Üç yüz yılda üç papa, iki banker, birkaç saray var; adını söylemediğimiz kişinin kılığı, rengi, duvarı ayrı olmalı. Motor kurulurken "kim, hangi yüzyıl, hangi renk" çizelgesi çıkarılmalı.
- **Söz bir liste sayıyorsa resim de saymalı.** "Papa istedi, Macar kralı istedi…" ilk sürümde aynı kapıya gelen dört mektuptu; haritada dört ipin aynı adamı çekiştirmesi hem anlaşılır hem canlı oldu.
- **Geçişin yalnız ortasına bakmak yetmiyor.** Kusurların çoğu ilk ve son çeyrekteydi: eşya insanın önüne çıkıyor, geniş levha son karede sıçrıyordu. Motor kurulunca her geçişin son karesi ile sonraki sahnenin ilk karesi arasındaki fark ölçülmeli (`sicra.py`: iki küçük kare, tek sayı). Bunu bitmiş 1080p filmden sonra yaptığım için geçişlerin tamamını ikinci kez çizdim.
- **İnsan ile eşya tek sırada durmalı.** İki ayrı listeyi kendi sırasına göre dizmek, birinin ötekinin önüne geçmesi demek.
- **Taş üslubunda gülen yüz kolay bozulur.** Faunun ilk hâli internet şakasına benziyordu; filmdeki yüz çiziminin mermeri kullanılınca oturdu. Yeni yüz çizmeden önce eldeki yüz motoru denenmeli.

## Tam boy çizim ve teslim (27 Aralık)
- **Düzeltilen geçişi bütün filme yeniden çizdirmek gerekmiyor.** `gecyama.py` yalnız değişen aralıkları çiziyor (133 geçiş 23 dakika; bütün film bir buçuk saat), `dik.py` onları on saniyelik parçaların içine yerleştiriyor.
- **Kareyi renge çevirip geri yazmak her seferinde iki basamak koyulaştırıyor.** `dik.py` kareleri olduğu gibi (yuv420p) taşıyor; ölçülen kayma sıfıra yakın. Yeni birleştirme aracında ilk iş yamasız karenin farkına bakmak.
- **Kişi etiketi her figürde olmalı.** Yüzü geçişte eriyen, çizgisi hayalet gibi kalan dört yerin dördü de etiketsiz figürdü (diz çöken, yıldızlı beden, gölge, boşluğun çizgisi). Yeni figür işlevi `tek(...)` ile bitmeli.
- **Kelimeye bağlı zaman, ilk benzer kelimeyi buluyordu.** "Papa" arayınca "papalığın", "Bu" arayınca "Buraya" çıktı; kamera sıçradı, kapı üç saniye erken açıldı. Bir cümlede aynı kökle başlayan iki kelime varsa kaçıncısı olduğu yazılmalı. Kaba filmde bütün belirsiz bağlar bir kez listelenmeli.
- **`tekkare.py` kaba filmde çalıştırılmalı.** Bir karede olup biten sıçramayı kareden kareye bakan göz görmüyor, ölçüm dört dakikada sekizini de buldu. Bunu birleşmiş 1080p filmden sonra yaptığım için üç sahne ikinci kez çizildi.
- **Uzun filmin YouTube kopyası yarım saat sürüyor** (iki geçiş, 11 + 19 dakika). Arka plan süresi baştan uzun verilmeli; yarıda kalırsa `teslim.py --ikinci` ilk geçişi tekrarlamaz. Telefon kopyası ile YouTube kopyası aynı anda değil sırayla çıkar.
- **Altyazı bandı yerleşim çizilirken düşünülmeli.** Defterin alt sırası (kapıyı açan) altyazı açıkken kısmen kapanıyor; bunu bitmiş filme altyazı basınca gördüm. Tablo gibi duran sahnede en alttaki yazı karenin alt altıda birinin üstünde kalmalı.

## Kullanıcı izledikten sonra (27 Aralık)
- **"Güzel olmuş ama biraz da yoruldum izlerken … uzunluğu yordu, kötü olduğundan değil."** 19:21 yordu. Ölçünce: on altı bölümün on üçü dakikada 100–112 kelimeyle akıyor, on dokuz dakikada en uzun sessizlik 3,4 saniye, sahneler baştan sona ortalama sekiz saniyede bir değişiyor. Belki yalnız dakika değil, hiç değişmeyen tempo da yordu (benim yorumum, sınanmadı).
- **Sonraki uzun filmde:** senaryo kilitlenmeden "bu olay çıksa ne eksilir" sorusu her satıra sorulsun; on dakikayı geçen filmde iki üç yerde sözsüz, tek görüntüyle duran bir nefes yazılsın. Kural değil, denenecek şey.
- **"Çok yaratıcı ve güzel olmuş, özellikle animasyonlar için kullandığın tekniğe bayıldım."** Tutan şey: taş kakma üslubu ve bir sahnenin taşlarının ötekine dönüşmesi. Motor `film/tas.py`, `film/tezgah.py`, `film/plan.py`; yeniden kullanılacaksa önce bu dosyanın "Ne zaman yaktı" bölümü okunur.
