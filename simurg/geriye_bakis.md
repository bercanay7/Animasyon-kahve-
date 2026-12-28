# Simurg: geriye bakış (28 Aralık 2026)

> Filmin oyununu açık eder.

## Ne işe yaradı
- **Malzemenin adı oyunun kendisiydi.** Çininin üstündeki ince kata sır denir, aynayı ayna yapan kata da. Üslup buradan çıktı ve son bölüm ("şu baktığın ekran da bir cam") başka malzemeyle kurulamazdı.
- **Sayı karoya yazılınca izleyici de sayabildi.** Kör izleyici küçük kuşun numarasız durduğunu kırk beş saniye önceden gördü ve bundan hoşlandı: oyun saklanmıyor, erken fark edene hediye oluyor.
- **Küçük kuş ilk dakikadan beri ekranda.** Sayfadan duvara konuyor, kalabalık gelince dalın altına kaçıyor; "beni saymayın" sözü böylece karakterinden çıkıyor.
- **Yitenler çizilmedi, boyanmamış bırakıldı.** Beyaz siluet ölümü göstermeden bedeli söyledi.
- **Ezgi yedinci notasını yedi dakika bekledi.** Yedinci nota ilk kez "otuz" sözünde çalar.

## Ne zaman yaktı
- **Dönüm noktası tabloya dönmüştü.** İlk kaba sürümde kamera altmış kuşu birden gösteriyordu; kör izleyici "otuz" denince sarı karoyu bir saniye aradı. Kural: sayım, liste ya da harita ne kadar kalabalık olursa olsun kamera kahramanın üstüne gelir, cevap söylenirken yalnız cevap ışıkta kalır.
- **Yakın planda komşunun sayısı kahramanın sayısı sanıldı.** Alttaki karonun 14'ü en duygulu cümlede kuşun altında duruyordu. Yakına girince öbür yazılar silinir.
- **İpucu erken gelince arıza sanılıyor.** Büyük kuşun kenar parçaları otuz saniye önceden görünüyordu, izleyici "görüntü bozuk" dedi. İpucu ancak anlamına bir iki saniye kala belirir.
- **Söz "güneş gibi parlıyor", resim soluk mavi tablo diyordu.** Cümledeki her benzetmenin karede karşılığı aranır.
- **"Kanatları yanık" sözü geniş planda görünmüyordu.** Bedel sözle değil yakın planla geçer: üç buçuk saniyelik kaydırma yetti.
- **Yüzsüz bekçi donuktu.** Siluet tasarruf gibi görünür ama konuşan kişi belli olmaz; sıradan bir insan yüzü sahneyi açtı.
- **Vadi adları kalabalığın üstünde eridi, kenara yapıştı.** Ad ya boş zemine ya kendi karolarına yazılır; kenardan en az yüzde altı içeride durur.
- **İlk kare bej duvardı.** Akışta ilk saniye boş geçmez: film gecenin ve tüyün içinden başlar.
- **İç içe sivri kemerler seccadeye benziyordu.** Çini, sivri kemer ve çiçek bordürü bir araya gelince kare dinî bir eşya gibi okunuyor. Yedi vadi, iç içe açılan yedi dağ yarığı oldu; cümleye de daha yakın.
- **Yuvarlak tepeli tek dağ, iki yanında iki tümsek.** Küçük boyda istenmeyen bir şekle dönüyordu; dağ köşeli, yarıklı ve kalabalık çizildi. Tek başına duran her dikey şekle telefon boyunda bir kez bakılır.
- **Sayılan kuşun arkasındaki sarı daire hale oldu.** Yerine rakam kondu, hem de söz ekranda görünür oldu.
- **Aynı kuşlar iki sahnede başka yerdeydi.** İki vadi arasındaki kesme tek karede dağı, baykuşu ve tavusu siliyordu. Sahne sınırında iki tarafın kuşları aynı işlevden (`f2_yeri`, `inen`) okunur.
- **Gece göğünde koyu kuş okunmuyor.** Çevresine ince ay ışığı kondu (`ucan_g`); ayın önünden geçen gölgeler de küçüldü ki tek tek seçilsin.
- **Dönen karoların arkası gri beton gibiydi.** Sıva açık kireç rengine çekildi (`cini.py`, `gm`).
- **Önbellek anahtarı eksikti.** `cevre` nokta sayısını anahtara katmadığı için film sekizinci vadide çöktü. Önbellekli her fonksiyonun anahtarında bütün girdiler durur.
- **Sahne değişiminde kamera, ışık ve yıldız tek karede sıçrıyordu.** `fark.py` on altı olay buldu, beşi gerçekti. Kaba filmden sonra bu tarama her seferinde yapılır.
- **15 karelik kaba filmde görünmeyen sıçrama 60 karede çıktı.** Tam boy filmin taraması altı yer daha buldu: kuşun boyu ve kanat anı sahne sınırında tutmuyor, kapı ışığı eşikte açılıp kapanıyordu. Sahne sınırlarının bir saniyesi kaba aşamada da küçük boy, 60 kare çizilip `fark.py` ile taranırsa tam boy çizim ikinci kez beklenmez. Düzeltmede yalnız değişen parçalar yeniden çizildi (`cek.py` dört saniyelik parçaları saklar): bir saat yerine beş dakika.
- **`skia.Image.toarray` kırmızı ile maviyi değişik sırayla veriyor.** Diziye çevrilip geri konan resimde kanallar elle yer değiştirir (`s_g.tek_parca`).

## Motor yeniden kullanılacaksa
- `cini.py` duvarı: her karonun kendi rengi, eğimi, dönüşü, parlaklığı vardır; ışık dalgası `dalga`, karartma `k.kar`, arka yüz `k.arka()`, öne çizim `k.ust()`.
- `kus.py` kuşları, `cizgi.py` çiçek ve dalı çizer. Yeni tür için `TUR_` sözlüğüne satır eklenir.
- Saat `film/zaman.json`; sahneler anları `kel('F05', 'Kim')` ile sözden alır. Nefes değişince resim, müzik ve altyazı birlikte kayar.
- `ses/film_ses.py` müziği aynı saatten üretir.
