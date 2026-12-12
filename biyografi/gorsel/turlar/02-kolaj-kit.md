# Tur 2: kolaj motoru v2 + karakter kiti (12 Aralık)

## Ne denendi
- **Ses:** `olumsuzluk` B01–B05 (27,45–63,21 sn; 35,8 sn; kredisiz, `test/tur2/`). İçerik: yaşlanan imparator ve genç gölgesi, saray hekimi tarifi yazar, "önce kızında dene", "Kızı on altı yaşında. Adı Elina.", bir haftalık ateş.
- **Kolaj motoru v2** (`lib/motor_kolaj.js`):
  - **Kâğıt kenarı:** her ton parçasının dışında ince açık kesim kenarı (çizimde, ek geçiş yok). Kolaj kimliği tek bakışta okunur oldu (Tur 1 bulgusu).
  - **Hız:** yalnız kirli tuvaller temizlenir; siyah kâğıdın kesim payı 8 kaydırmalı kopya yerine çizimde kalın kontur; katman gölgesi 480×270'te bulanıklaştırılıp büyütülür; kâğıt dokusu kareye bir kez. **867 → 208 ms/kare** (render, 4 işçi, tek işçi eşdeğeri; 4,2 kat).
  - Vurgu rengi değiştirilebilir (`R.VURGU`; Theodora için mor gibi).
- **Set kitaplığı** `lib/setler.js` (yeniden kullanılır): belge zemini (silik satır + okunmaz el yazısı), **damga** (yer/yıl: sözcükte basılır, büyükten oturur), saray içi, taht, masa, pencere (gün/gece), yatak + yorgan; Tur 1 setleri de buraya taşındı.
- **Karakter kiti** (`lib/kisi.js`): erkek cübbesi baldırda biter (bacak görünür: kadın elbisesi okunmasın), oturma (`otur`), yatakta yaslanma (`yatak`: bacaklar kalça hizasında, üst gövde `egim` ile geriye), dönemler `532` (kadın: sütun elbise; erkek: tunik + chlamys pelerini), `tac532` (sarkan inci dizili taç), imza `pelerin` (omuzdan yere tek renk pelerin), yakın plan **el** (`KISI.el`: ön kol + el kütlesi + başparmak + tüy kalem; parmak çizilmez), `donustur` (Parca'yı matrisle döndürme).
- **İlk 30 sn dersleri** (`biyografi/ILK30_DERSLER.md`) uygulandı: ilk kare ilk cümlenin nesnesi (Prag sarayı), ilk 3 sn'de hareket (kamera, bulut, pencereler sözcükte yanar, damga), levha yok; ad ilk geçtiğinde siluet + tek nesne (Rudolf: taç; Makropulos: bere + tüy kalem; Elina: kehribar toka, adının söylendiği sözcükte rengi yanar).
- **Tempo kuralları (Tur 1'den):** eylem eğrisi `out3` (hızlı başlar), kamera durakları eylemden 0,35 sn önce (`once()`), bir kelime bir eylem.

## Plan listesi
Q1 geniş (saray, pencereler `sarayı`da yanar, damga `bin`de) · Q2 orta (Rudolf tahtta, `yaşlanıyor`da sürekli yaş geçişi .50 → .97; `gençliğini`de duvarda genç gölgesi belirir; `geri`de uzanır) · Q3 geniş (hekim masada; `hekimi`de yazmaya başlar) · Q4 ayrıntı (kalem satırları yazar; `tarif`te kehribar mühür) · Q5 orta (`korkuyor`da geri çekilir; `kızı`da arka kapı açılır, eşikte Elina; `önce`de şişeyi kapı yönüne iter) · Q6 yakın (Elina; `on`da başını kaldırır, `Elina`da toka yanar) · Q7 geniş (`deniyor`da baba bardağı uzatır; `hafta`da pencere gün/gece döner; `yatıyor` geri yaslanır; `iyileşiyor` doğrulur).

## Kareler
`kareler/tur2/ozet_480.jpg` (telefon boyu, 9 kare), plan kareleri `kareler/tur2/Q*.jpg` + `_480`, kit sayfaları `kareler/tur2/kit_kadin_yas.jpg` (7 → 75 yaş, kadın) ve `kit_erkek_otur_532_el.jpg` (erkek yaş dizisi, oturan imparator yaş geçişi, 532 kostümleri, el).

## Ölçümler (Tur 1 → Tur 2)
| | Tur 1 (A) | Tur 2 |
|---|---|---|
| Render ms/kare | 867 | **208** |
| Dosya (≈36 sn) | 19 MB | 16 MB |
| Senkron ±0,2 sn içinde | 9/15 (%60) | **12/18 (%67)** |
| Ortalama mutlak fark | 0,12 sn | **0,06 sn** |
| Donma | yok | yok |
| Eylemsiz en uzun | 4,32 sn | **3,68 sn** |
| Eylem sıklığı | 4,1 / 10 sn | **5,0 / 10 sn** |
| Ortalama plan süresi | 6,05 sn | 5,11 sn |
| Ardışık aynı ölçek | yok | yok |

Ölçülen senkron sapmaları: `out3` + kamera durağı kuralından sonra GEÇ kalan eylem kalmadı (Tur 1'de 4). Kalan 6 sapmanın hepsi tasarım bulgusu (aşağıda).

## Bulgular (puansız; sert)
1. **Renk değişimi ışık değişimi değildir:** Q1'de pencereler soluk tenden kehribara döndü; parlaklık farkı ~30 olduğu için ölçüm hiç görmedi (tepe 0,3). İzleyici de az görür. Kural: sözcüğe bağlı renk olayı karanlıktan aydınlığa (ya da tersi) olur; vurgu rengi parlaklık değişimiyle birlikte gelir.
2. **Bütün kareyi gün/gece yanıp söndürmek hem eylemleri örtüyor hem tehlikeli:** Q7'de 7 gün 2,3 sn'de = ~3 yanıp sönme/sn; `yatıyor` ve `iyileşiyor` bu titreşimde görünmedi; ayrıca saniyede 3'ü aşan geniş alan parlaklık değişimi ışığa duyarlı epilepsi sınırında. Kural: zaman akışı yalnız pencere içinde ya da küçük bir nesnede (takvim, gölge), ≤ 2 döngü/sn; duvar sabit kalır.
3. **Kesme sözcükten ≤ 0,25 sn önce:** Q4 `yazıyor` "erken" çıktı ama bu iyi kurgu (kesme kelimenin hemen önünde). Ölçüm aracı kesmeyi ±0,25 içinde eylem sayacak şekilde düzeltildi.
4. **Üst üste binen eylemler:** Q2'de yaş geçişi 1,3 sn sürüyor; `gençliğini` (gölge) 1,1 sn sonra, `geri` (uzanma) 0,64 sn sonra: uzanma görünmedi. Uzun dönüşüm sürerken başka eylem verilmez; yaş geçişi tek başına bir "an"dır.
5. **Sürekli eylem içinde yeni eylem okunmaz:** Q4'te yazı sürekli akarken `üç`te yeni satır başlaması +0,33 geç ölçüldü. Yazı akışı kendisi hareket; sözcüğe bağlanacak ayrı bir vuruş (mühür, kalemin kalkması) gerekir.
6. **Yatak sahnesi en zayıf yer:** ilk denemede yatırılmış figürün bacakları yataktan taştı ve sarkan kol "ceset" okundu; yatak eteği yere indirilince yatak **uzun örtülü sandık** (sanduka, `kanal/HASSASIYET.md`) gibi okundu. Düzeltme Tur 3'te: kısa etek, görünür ayaklar, başlık; eller göğüste kalsın (yapıldı).
7. **El yakın planı hâlâ "sopa":** ön kol + el kütlesi 480'de sopa gibi; tüy kalem okunuyor. Kod için en iyi yol eli kadrajın kenarında küçük tutmak, kalemi ve yazıyı öne çıkarmak.
8. **Erkek/kadın ayrımı çözüldü:** cübbe baldırda bitip bacak görününce hekim ve Rudolf'un genç gölgesi erkek okunuyor (Tur 1 bulgusu 8).
9. **Yaş geçişi çalışıyor:** Q2'de kambur, sakal ve saç çekilmesi 1,3 sn'de görünür biçimde ilerliyor (ölçüm: `yaslan` +0,00). Genç gölge fikri "gençliğini geri istiyor"u sözsüz anlatıyor.
10. **Q6 (ad anı):** toka yalnız renk değiştiriyor (bulgu 1 burada da geçerli: ölçüm tepe 1,9, eşiğin hemen üstünde). Daha güçlü: toka koyu zeminden ışığa çıkar ya da baş çevrilirken görünür olur.

## Sonraki tur (Tur 3)
- Zaman sıçraması geçişi: yıl tek bakışta (damga + sayfa), ≤ 8 sn, 480'de okunur; geçiş sessizlikte.
- 6. yüzyıl Konstantinopolis sınaması (Theodora: mor pelerin imza, Hipodrom, yanan şehir), ilk 30 sn kuralları.
- Bulgu 1, 2, 6'nın düzeltmesi; tempo kalıbının yazılması.
