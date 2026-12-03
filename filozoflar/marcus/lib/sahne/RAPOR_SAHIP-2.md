# SAHİP-2 raporu: P032–P053 (bölüm D–E)

Dosyalar: `lib/sahne/s2/{cadir,isyan,konusma,mangal,dio,senato,defter}.js`. Bütün yer tutucular kalktı; 22 planın hepsi çizildi.
Çapalar başkanın rev5 notuna göre (D08 yok; E08+E09 birleşik; E kimlikleri kaydı). Eylemler `PE()` ile planlar.json'dan okunur; ara eylemler `Wd()` ile. Kare aracında "kelime yok" uyarısı çıkmadı.

**Ortak takım:** `window.s2cadir_K` (cadir.js). İçinde:
- figür görünümleri: Cassius, haberci, asker (attic miğfer, göz okra çizgi), Suriye'deki komutan, Dio, dört senatör;
- ayakta ve yürüyen figür (`walkScene`; durunca kollar iner), mor pelerin;
- at ve atlı;
- örtülü sepet, sandık, bağlı demet, mühürlü demet kopyası (mühür ve kordon koyu toprak, kırmızı değil), boş sedir (katlı örtü), toz;
- Doğu panosu (çöl paleti, çerçeveli fresk);
- masa sahnesi (`MAR.marcusDesk` kopyası): rulo sarma, ayağa kalkma, el rulonun üstünde, kalem hokkaya, göz kapanması;
- kalemsiz yumruk.

Dio'nun rulosu `window.s2dio_rulo` / `s2dio_ruloSahne` (dio.js).

## Planlar
| Plan | Ölçek | Ne çizildi | Sözcüğe bağlı eylemler | Eksik / not |
|---|---|---|---|---|
| P032 | orta | Çadır: Marcus rulosunu sarar, başı kapıya kalkar; kapıda haberci gölgesi (castShadow) | 'yazan' rulo sarılır, 'karşılaşınca' baş kalkar, **ihanetle** kanat şişer + gölge | |
| P033 | geniş | Doğu panosu, kamp; Cassius çadır önünde, elinde kapalı tablet | **175** kamera iter, **Cassius** baş kalkar | |
| P034 | orta | Atlı haberci gelir, durur; Cassius; askerler toplanır | 'haber' atlı gelir, **ölmüş** haberci başını eğer, **ilan** üç asker dağınık yürüyüp durur (kollar aşağıda), pelerin omza (el omza bükük gider) | |
| P035 | yakın | Cassius sırtı haberciye dönük; ikinci (yaya) haberci arkasında konuşur | **ölmemiş** haberci gelir, 'öğreniyor' baş iner, **dönmüyor** Cassius kampa yürür | |
| P036 | geniş | Tuna ordugâhı: Marcus alçak kürsüde, iki elde açık rulo; 11 asker dağınık (derinlik ve boy farklı, ikisi yana dönük). **Dio**'da sıva geçişi: Dio'nun rulosu, el yazar | 'toplayıp' son asker yerine yürür, **okuyor** rulo açılır, **Dio** sıva geçişi, **kalemiyle** yazı ilerler; künye Dio 72.23–26 | Rulo yazısı Dio 72.24 Yunancası (00650–00665) |
| P037 | orta | Marcus okur, arkada askerler | **korktuğu** baş kalkar, 'dostunun' baş iner, **öldürmesi** rüzgâr ruloyu dalgalandırır | |
| P038 | yakın | Marcus'un başı, profil, sakal (kürsüdeki figürün kendisi, kamera ×4,6–5) | **ödülü** göz kapağı iner (ağır kırpış), 'kaybedecek' baş iner | |
| P039 | geniş | Dinleyen askerler, vexillum | **affetmeyi** bir asker kalkanını yere indirir, kamera geri çekilir (sona doğru Marcus kadraja girer) | Çizim 1,05 sn/kare (mb=4): sınıra yakın |
| P040 | orta | Çadır: haberci kapıdan bir adım girer; Marcus ayağa kalkar | **haber** haberci adımı, 'geliyor' Marcus kalkar (kalça yükselir, gövde öne eğilip doğrulur) | Ayağa kalkınca kucak örtüsü kalkar, himation kalır |
| P041 | geniş | Doğu yolu: yaya general uzakta, iki atlı yaklaşır | **yüzbaşının** atlılar yaklaşır, 'saldırısına' durur, **bitirmiş** toz bulutu, figürler söner; künye Dio 72.27 | Kan yok, şiddet görünmez |
| P042 | orta | Çadırın önü: Marcus kapıda; iki asker örtülü hasır sepetle sağdan gelir | 'Başını' yürür, **dayanamıyor** Marcus başını öbür yana çevirir, **gömülmesini** el işareti (dirsek 90°, ön kol yatay, avuç aşağı), askerler döner, geri yürür | Sepet örtülü, içi görünmez |
| P043 | yakın | Bedel anı: Marcus masada yalnız, kandil, kapalı rulo | **bedeli** alev küçülür, 'hazırlanan' baş iner, **alındı** el kapalı rulonun üstüne, 'bilmemek' gözler kapanır | |
| P044 | geniş | İki asker sandığı kapıdan getirir, sehpaya koyar; biri kapağı açar, öbürü demeti masaya koyar | **sandıklarında** kapak açılır, 'yazılar' demet alınır, **getiriliyor** demet masada | Sandıkta yalnız bağlı tomarlar |
| P045 | ayrıntı | Mangal: kapalı yumruk demetin üstünde | 'Marcus' el iner, **okumuyor** el durur (açmaz), **yok** demet korlara itilir, 'ettiriyor' kararır, duman | Alev yok (görüntü yakmaz) |
| P046 | yakın | Dio fresk duvarlı odasında yazar (yaşlı, kel, uzun sakallı) | **nedenini** kalem hokkaya, 'adlarını' yazar, **nefret** kalem durur; künye Dio 72.29.2 | |
| P047 | orta | Suriye: komutan (sakalsız) çadıra girer, sehpadaki kapalı sandığa eğilir, kaldırır, kapıya taşır | **komutanı** bakar, **kaldırdı** sandık kapalı taşınır | Sandık hiç açılmaz (rev5) |
| P048 | yakın | Mühürlü demet mangalda, sonra alevde (kapak B) | 'tarihçiye' korlar canlanır, duman; **mühürleri** kamera mühre iter; **yakıldı** alev sarar; künye Ammianus XXI.16.11 | Alev yalnız son ~1,4 sn |
| P049 | ayrıntı | Kor, kül, son duman (geçiş: fade) | 'Hangisi' son alev, **bilmiyoruz** söner, 'okunmadan' kor parlar, 'adları' kül pulu kalkar, **bilmiyor** son duman | |
| P050 | orta | Çadır: Marcus senatoya yazar; solda boş sedir, ayak ucunda katlı örtü | **karısı** kamera sedire kayar, **senatoya** döner, rulo sarılır, mühür basılır; 'isyana' haberci girer, **öldürülmesin** ruloyu alıp çıkar | |
| P051 | geniş | Senato: fresk duvar, altı senatör (dördü ayakta, ikisi taburede, farklı derinlik) | 'ekliyor' okuyan öne çıkar, **saltanatımda** ruloyu açar, 'oyumla' biri baş eğer, **sizinkiyle** üçü birbirine döner | |
| P052 | ayrıntı | Dio'nun rulosu: Dio 72.27.1 dört satır; **ΑΧΑΡΙΣΤΟΝ** | 'isyancıdan' kamera kelimeye kayar, 'takıyordu' kalem iner, **nankör** altı çizilir | Künye yok (planda yok) |
| P053 | yakın | Defter (MAR.papyrus): IX.42 dört satır ΟΤΑΝ ΩΣ ΑΠΙΣΤΩΙ / Η ΑΧΑΡΙΣΤΩΙ ΜΕΜΦΗΙ / ΕΙΣ ΣΕΑΥΤΟΝ / ΕΠΙΣΤΡΕΦΟΥ (Leopold 00844) | **sayfa** kalem iner; 'birini'…'dön' satır satır; **dön** kalem durur, kamera ele kayar; **sendin** el kalemi bırakır (kalem kâğıtta yatar, yumruk çekilir); künye IX.42 | |

Denetim:
- Her plan 0,2 ve 0,8'de tam boy bakıldı (`--mb=4`), 0,5'te konsol temiz.
- Sözdizimi yedi dosyada temiz.
- Çizim süresi en çok 1,05 sn (P039), çoğu 0,25–0,6 sn.

## Simge taraması (tam boy)
Yakalanıp düzeltilenler:
- **Düz uzanan kol:**
  - P032'de rulo sararken kol ileri düz uzanıyordu: el rulonun en çok x+250'sine gidiyor.
  - P043'te kol masa boyunca düz uzanıyordu (kapalı rulo yanlış yerdeydi): el gövdeye yakın.
  - P044'te kapağı açan askerin kolu göğüs hizasında açık avuçla ilerideydi: el kapağın ön kenarına iner ve geri döner.
  - P042'deki el işareti önce açık avuç yukarı, "sunma" gibi okunuyordu: bilek aşağı (avuç aşağı), dirsek 90°.
- **Yürürken öne sallanan açık el** duran figürlerde selam / uzanan el gibi kalıyordu. Yürüme sarmalayıcısında `stand` ile kollar iner. Taşıyanların elleri yumruk.
- **Saf / sıra:**
  - P036'daki ilk dizilimde askerler tek çizgide ve aynı yöne bakıyordu: 11 asker beş derinlikte, farklı boyda, ikisi ters yöne.
  - P034'te asker atın arkasında değiyordu: başka yere alındı.
  - P051'de taburedeki senatör ayaktakinin arkasında değiyordu: aralandı.
- **Çift vexillum** (P036–P039): kendi eklediğim kaldırıldı, yalnız MAR'ınki kaldı. At başının önünde duran flama P033–P035'te arkaya alındı.
- **Kara dado önünde kaybolan figürler** (P051): ayaklar mozaik zemine indirildi.

Bakılıp temiz bulunanlar:
- Haç: sandık bantları yalnız yatay, sehpa iki ayaklı, çadır dikişleri tepeden ışınsal. Kalkan (scutum) yalnız kenar ve oval göbek, çizgi yok.
- Kan: kırmızı yalnız miğfer tepeliği ve vexillum kumaşı. Sepet örtüsü keten krem. Mühür koyu toprak. Toz bulutu kum rengi.
- Kesik baş: hiçbir karede yok; sepet hep örtülü, Marcus başını çeviriyor.
- Kefen: sedirde yalnız katlı dikdörtgen yığın, beden biçimi yok, figür yok.
- Kitap yakma: yalnız üç bağlı tomar ve kapalı tablet; sayfa ya da kitap yok.
- Hale: P043, P046 ve P050'de kandil masanın ucunda, başın önünde ve altında.
- Göz: bütün figürlerde `eyeLine` okra ve `eyeS` 0,7. Askerlerde göz deliksiz attic miğfer; MAR.LK_SOL'un helmet'i yakın planda krem bir göz deliği açıyordu, kullanılmadı. Atın gözü küçük okra nokta.
- Saç: Marcus kapının bukleli saçı; Cassius, haberci, komutan ve senatörler düz kısa saç (HAIR_MOD); Dio kel.
- Karikatür birleşimi: yok.
- Yazı: yalnız defterde (P053) ve Dio'nun masasında (P036 ikinci yarı, P052). Mektuplar hiçbir planda açılmıyor.

Kör okumaya bırakılanlar:
- P045'te kararma lekesi koyu bir elips; "gölge" gibi de okunabilir.
- P043'teki 'press' eli küçük boyda pençe gibi okunabilir.
- P038'de baş arka planı büyütülmüş ordugâh (çit); düz duruyor.

## Başkana istekler
1. **P052 künyesi:** planda yazı yok. Öneri: "Cassius Dio 72.27.1" (ἀχάριστον, dio:00682). Ekranda gerçek Yunanca altı çizili olarak görünüyor.
2. **MAR.LK_SOL** (helmet) yakın ve orta planda krem göz deliği açıyor, beyaz göz akına yakın okunuyor. Öbür sahiplere de `headgear:'attic'` + `eyeLine` öneririm (benim LK_SOL'um `s2cadir_K.LK_SOL`'da).
3. **MAR.sealedBundle** mührü `#7A3A24` kırmızımsı kahve. Merkezin "mühür kırmızı değil" notuna göre benim kopyam `#4E3A2A` / `#6A5038`. Kapak B ve P004–P005 (SAHİP-1) için de aynı ton önerilir; kapak karesi P048 ile tutarlı olsun.
4. **Ortak takım** (`s2cadir_K`) başka sahiplere de yarar: at, atlı, sandık, toz, ayakta / yürüyen figür. İsterseniz MAR'a taşınabilir.
5. **P039** mb=4'te 1,05 sn. Render süresi sorun olursa asker sayısı 11'den 8'e iner.
6. **P041'de general atlıların arkasında kalıyor** (0,5 civarı). Kasıtlı (uzak siluet, şiddet görünmez), ama izleyici okumasında sorulabilir.
