# Don Kişot: geriye bakış (27 Aralık 2026)

> Filmin oyununu açık eder.

## Ne işe yaradı
- **Üslup romanın içinden çıktı.** Don Kişot miğferini kartondan yapar; bütün film karton sahne oldu. Üslup kararı "hangisi güzel" diye değil "kitapta bu neyden yapılmış" diye verildi.
- **Tek kural bütün filmi taşıdı:** resim değişmez, söz ve ışık değişir. Han hep handır, leğen hep leğendir. İlk ve son çekim aynı koddan çıkar (`acilisF`), bu yüzden "aynı sahneyi yeniden gösteriyorum" cümlesi doğru.
- **Hikâye anlatanın üstünü harf kaplar.** Hiç söylenmeyen bu ikinci katman, yatak başı sahnesini tek kareyle anlattı: ortada bembeyaz bir adam, çevresinde yazılı insanlar.
- **Üç gün, üç karanlık.** "Üç gün sonra öldü" cümlesinde pencere üç kez ağarıp karardı, her karanlıktan sonra birkaç kişi eksildi. Ölümü çizmeden, yalnız boş yatakla anlattı.

## Ne zaman yaktı
- **Açılış dev gibi okunmuyordu.** Filmin oyunu buna bağlıydı ama kanatlar ince, gövdeler çoktu; iki bağımsız göz de "bunlar değirmen" dedi. Kamera ilk üç saniyede tek gövdeye yaklaştı, kollar dolu bezle kaplandı, iki pencere sisin üstünde kaldı. **Oyunu taşıyan kare, sahneler yazılmadan önce bilmeyen bir göze tek başına gösterilmeli.**
- **Aynı kukla iki kişi olunca hikâye karıştı.** Dulsinea ile ilk köylü kızı, komşu ile yardımcı aynı giysiyi giyiyordu. Kişi çizelgesine kılık da yazılmalı: aynı adamsa aynı, başka adamsa ayrı renk ve ayrı başlık.
- **Duman beyin gibi okundu.** Pembe-kahve renk ve iç kıvrımlar et çağrıştırıyordu. Duman gri-mavi, toz saman rengi oldu; kıvrım tek yaya indi.
- **Arkaya yatan kukla başını kaybediyor.** Yere yatan kartonun arka katları zemine, başı duvara giriyordu. Çare: yatarken biraz yükselir (`kalkY`), duvara yakınsa öne yatar.
- **Nesnenin biçimi adından önce gelir.** Leğen hasır şapka, örülen kapı beyaz şilte, aynalı giysi sahanda yumurta gibi görünüyordu. Boyun oyuğu, duvarla aynı renk ve tek sert parıltı yetti.
- **Birden kaybolan her şey fark ediliyor.** Pilotta öğrenmiştik, kaba filmde yedi yerde yine çıktı. `fark.py` tek karelik sıçramayı buluyor, sahneler biter bitmez çalıştırılmalı.

- **Simge gözü son çizimden önce gelmeli.** Bağımsız tarama tam boy çizim başladıktan sonra bitti; ayna kırığındaki yüz kesik baş gibi okunuyordu ve çizim baştan başladı. Bulgular `kanal/HASSASIYET.md`'de. Sıra: kaba film, taze göz, simge gözü, sonra tam boy.
- **`cek.js` var olan kareyi atlar.** Klasörde eski denemenin kareleri kalmıştı. Son çizimde `yaz` seçeneği verilir ya da boş klasör açılır.
- **Sıçrama listesine bakmak yetmez, karelere bakılır.** Kaba filmde listeyi "hızlı hareket" diye geçtim; tam boyda dört yerde sahne tek karede değişiyordu (avluya geçiş, gece yola çıkış, miğferden ata geçiş, kitabın ilk karesi) ve açılışta bir ot ekranın önünden fırlıyordu. `fark.py` artık her olayın çevresini sayfa olarak diziyor.
- **İki sahne işlevi arasında `kaynas` kullanılır.** Eski ve yeni sahne çeyrek saniye birlikte çizilip karışır; ikisinin kamerası ve kuklanın yeri aynı değilse çift görüntü çıkar, önce onlar eşitlenir. `cift` tam 1 olunca ağırlık bildirmez: dönüş değeri kullanılmazsa tek karelik boşluk kalır.
- **Kameraya bağlı gölge haritası eşikten geçince oda birden aydınlanır.** Tavan kirişi tepe haritasına girip çıkıyordu; `tepeY` ile iki hâl karıştırıldı.
- **Kukla yere batırılarak çıkarılmaz.** Batarken birkaç kare yalnız başı yerde kalıyor ve kesik baş gibi okunuyor. Sahne kapanırken kukla da çitle birlikte sayfa gibi yatırılır.

## Motor yeniden kullanılacaksa
- `film/motor.js` ışık ve gölgeyi gerçekten hesaplar; yarım boyda kare 0,12, tam boyda 0,33 saniye (dört tarayıcı).
- `cift(w)` karede tek ağırlık taşır, son çağrı kazanır: aynı anda iki yumuşak değişim istenirse biri ölçekle ya da yatırarak yapılır.
- `kamF` anahtarları arasında en az bir saniye olmalı; daha sıkısı kamçı gibi savuruyor.
- Koyu yüzeylerde gölge biraz kumlu; uzak tepeler sade.
