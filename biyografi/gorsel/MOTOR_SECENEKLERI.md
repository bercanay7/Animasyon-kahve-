# Motor seçenekleri: biyografi serisi için (merkezin ek görevi, 12 Aralık)

Soru: mevcut motorları olduğu gibi mi kullanalım, üstlerine eklenti mi yazalım, yoksa sıfırdan yeni bir motor mu? Bu dosya önerimdir; **büyük yeniden yazıma geçilmedi, karar kullanıcının.** Kanıt denemeleri yalnız `biyografi/gorsel/` içinde; başka projelerin `lib/` ve `film.js` dosyalarına dokunulmadı (içe aktarıldı ya da kopyalandı).

## 1. Mevcut boru hattının somut sınırları

### Neyi çizemiyor
- **Yaşlanan kişi yok.** Her projenin figürü kendi döneminde ve tek yaşta: `olumsuzluk/lib/kostum.js` yalnız 1920'ler kostümü (kişi başına sabit siluet), `olumsuzluk/lib/boya.js` `figur()` yalnız 1560–1587, `stanford/lib/figur.js` 1971 tipleri, `filozoflar/marcus/lib/fresk/figure.js` antik siyah figür. Hiçbirinde "aynı kişi 7, 17, 40, 75 yaşında" parametresi yok. Biyografi serisinin en temel ihtiyacı bu.
- **Dönem değiştiren kostüm yok.** Bir hayat 8–12 dakikada birkaç on yıl ve bazen birkaç ülke gezer; mevcut figürlerin giysisi koda gömülü (ör. `kostum.js` KIM tablosu kişi = kostüm).
- **Yüz, el ve karmaşık beden hareketi** (kanalın bilinen zayıflığı): değişmedi. Yürüyüş ve koşu `araclar/hareket/` çözücüsüyle iyi; oturma, eğilme, bir şeyi alıp göğse bastırma gibi el işi pozları her sahnede elle kuruluyor.
- **Kalabalık:** Stanford ve Çernobil'de sıra ya da yığın olarak var, ama tek tek hareket eden kalabalık (Hipodrom, isyan) yok. Theodora'nın Nika isyanı bunu isteyecek.
- **Gerçek kamera derinliği yok:** her motor düz 2B kamera (kaydır + yakınlaş). Paralaks varsa sahnede elle kurulmuş.

### Nerede yavaş (bu turda ölçüldü, 4 işçi, SwiftShader, 1920×1080)
| Hat | ms/kare (tek işçi eşdeğeri) | Not |
|---|---|---|
| Kolaj (aday A, Canvas 2B, 6 katman + gölge + kesim payı) | 867 (Tur 1) → **196–237** (Tur 2+: kirli tuval, çizimde kesim payı, düşük çözünürlüklü gölge) | WebGL yok; 36 sn = 16–19 MB |
| Baskı (aday C, `cernobil/lib/baski.js`) | 376 | 36 sn = 117 MB (tram kodlayıcıyı şişirir); 3 plaka dokuya yüklenir, tek gölgelendirici |
| Sessiz film (aday B, `olumsuzluk` bundle) | 760 | 36 sn = 77 MB; Redraw + FilmPost iki WebGL geçişi + `getImageData` (GPU durması); 15 kare/sn güncellendiği için yarı kare çizilir |

### Nerede tekrar ediyor
- Depoda **24 `film.js`** (çekim sistemi), **19 `render.js`**, **11 `donma.py` / `alt_bant.js`** kopyası var; her video bir öncekini kopyalayıp küçük farkla değiştiriyor (`S/Wd/A` çapaları, `normTransitions`, geçişler). Bir düzeltme (ör. Lale'nin `softBand`, Ölümsüzlük'ün kare kayması) ötekilere elle taşınıyor.
- Her projede ayrı figür kurucusu (en az 7 tane: milton `siluet.js`, lale `insan.js`, stanford/çernobil `figur.js`, mary/olumsuzluk `boya.figur` + `kostum.js`, marcus `fresk/figure.js`). Hassasiyet dersleri (beyaz göz, düz kalkık kol, hale) her birine ayrı ayrı işleniyor.
- Sözcük eşleşmesi: `Wd()` önek eşleşmesi kullanıyor; bu turda "E." harfi "Elina"ya takıldı (P6 yanlış yerde başladı). Aynı hata 24 kopyada da var olabilir (`startsWith`). Burada tam eşleşme önce denenir diye düzeltildi (`lib/cekim.js`).
- Ölçüm araçları (donma, senkron) her projede yeniden yazılıyor; **senkron hiçbir yerde pikselden ölçülmüyor** (yalnız çapa yazımı denetleniyor). Bu turda `tools/olc.py` görünür eylem başlangıcını kareden ölçüyor.

## 2. Bu klasördeki kanıt eklentileri (küçük, motor değiştirmeden)
1. **Karakter rigi `lib/kisi.js`:** yaşı sürekli parametre (0 çocuk … 1 yaşlı) olan koyu siluet: boy, baş oranı, omuz, kambur, saç kütlesi (küt → uzun → topuz → küçük topuz; erkekte saç çekilmesi ve sakal), dönem kostümü (1600, 1816, 1870, 1920, cübbe, çocuk), ayrı yol kollar, `araclar/hareket` yürüyüş/koşu bacakları, elde nesne, tek imza nesnesi (vurgu rengi). Çıktısı motor bağımsız katmanlar (koyu / açık / vurgu); üç ayrı motorda değiştirilmeden kullanıldı.
2. **Kamera modülü (`lib/cekim.js` `kamera` + `katDonusum`):** sözcük çapalı anahtar kareli kamera ve katman başına paralaks payı. Aynı sahne kodu üç motorda 2.5B derinlikle çalıştı.
3. **Ressam sözleşmesi:** sahne bir kez yazılır (`lib/sahne_tur1.js`), motor yalnız boyayı verir (`motor_kolaj.js` 90 satır, `motor_baski.js` 50 satır, `motor_sessiz.js` 70 satır). Üç motorun karşılaştırması bu sayede bir günde yapılabildi.
4. **Eylem listesi + ölçüm:** her plan kendi sözcüğe bağlı eylemlerini ve ölçüm bölgesini taşır; `tools/olc.py` senkronu, donmayı, eylemsiz en uzun süreyi ve küçük boyda vurgu alanını ölçer.

## 3. Seçenekler: kazanç / iş yükü / risk
| Seçenek | Kazanç | İş yükü | Risk |
|---|---|---|---|
| **(1) Mevcut motorları olduğu gibi kullanmak** (ör. Ölümsüzlük sessiz film motoru, `kostum.js` ile) | Sıfır motor işi; kanıtlanmış hat | Her biyografide figürler ve kostüm yeniden elle (yaş yok) | Seri görünümü son videolarla aynı (Ölümsüzlük); yaş ve dönem geçişi her bölümde yeniden icat edilir; 4:3 kapı ekranın %25'ini kullanmaz |
| **(2) Mevcut motorların üstüne eklenti** (karakter rigi + kamera + ressam sözleşmesi + ölçüm; motor dosyalarına dokunmadan) | Yaş ve dönem tek parametre; aynı sahne her üslupta; senkron ölçülebilir; seri boyunca tekrar kullanılır | Orta: kit ve sözleşme hazır (bu tur), her bölümde yalnız setler ve planlar | Ressam sözleşmesi her motorun inceliğini taşımaz (ör. gravür motorunun yama tarama alanları sözleşmede yok); kit erkek figürü ve oturma pozu henüz zayıf |
| **(3) Sıfırdan yeni motor** (ör. `kanal/motorlar/manken-cizim.md`: 3B manken + çizim gölgelendiricisi) | Yüz/el/beden zayıflığını kökten çözme şansı; gerçek kamera | Büyük: model lisansı (CC0), iskelet, IK, gölgelendirici, SwiftShader'da hız; haftalar | Yüz ve el gerçekçileşirse "gerçek kişiye benzeyen yüz" ve "oyuncuya benzeyen çizim" çizgisine yaklaşır; hız riski; bir ay stok hedefini yer |

## 4. Öneri
**(2): eklenti yolu.** Kanıt (6 tur): aynı sahne üç motorda basılabildi; seçilen kolaj ressamı 90 satırlık bir eklenti ve en hızlı hat oldu (≈200 ms/kare); karakter kiti yaş, dönem, oturma, yatma ve el için tek parametre setiyle çalıştı; senkron %60'tan %86–94'e çıktı. Gerekçe: biyografinin istediği iki şey (yaş ve dönem) motorun değil figürün sorunu; figür rigi motor bağımsız yazılabildi ve üç motorda çalıştı. Sıfırdan motor bugün gerekli değil: biyografi dilinin zor kısmı yüz değil kimlik (siluet + imza nesnesi + dönem), ve yüzsüz siluet zaten kanalın kuralı. 3B manken, kalabalık ya da yakın plan beden hareketi bir bölümde gerçekten tıkandığında (ör. Hipodrom kalabalığı) ayrı bir karar olarak yeniden açılmalı.

Ortak çekim sistemi ve ölçüm araçlarının (24 kopya) tek bir ortak kitaplığa toplanması da büyük kazanç getirir, ama bu "mevcut motorların kapsamlı değişikliği" sayılır: **yapılmadı, kullanıcının kararına bırakıldı.** Önerilen sıra: önce biyografi serisinde `biyografi/gorsel/lib/` kitaplığı kullanılır; iki bölüm sorunsuz çıkarsa öteki videolar için ortak kitaplığa taşınması tartılır.

## 5. En büyük kalite farkını yaratan eklentiler (ölçülen etkiyle)
1. **Piksel senkron ölçümü + eylem listesi** (`tools/senkron.js`): yavaş başlayan eğri, kadraj dışından gelen nesne, kameranın örttüğü eylem, üst üste binen eylem gibi hataları sayıyla buldu; senkron %60 → %86–94.
2. **Karakter rigi** (`lib/kisi.js`): yaş geçişi (1,3 sn'de sürekli), dönem kostümü, imza nesnesi katmanı (`arka`/`vurgu`); imza nesnesinin boyu 480'de 24 px'ten 721–754 px'e çıktı.
3. **Kolaj ressamı v2** (`lib/motor_kolaj.js`): kâğıt kenarı ve katman gölgesi kolaj kimliğini verdi; 4,2 kat hız.
4. **Kamera modülü** (eğrili anahtar kare + paralaks): eylemden önce duran kamera; "kamera eylemi örtüyor" bulgusunu kapattı.

5. **Zenginlik eklentileri (Tur 7–12, aynı ressam sözleşmesi içinde, motor değiştirmeden):**
   - atmosferik sis;
   - katmana göre kesilen ışık havuzu;
   - ışık kenarı;
   - hüzme ve parıltı;
   - kademeli kalabalık şeridi;
   - gerçek kamu malı malzeme (`R.resim`).
   
   Yan yana karşılaştırmada üç karenin üçü Marcus ve Ölümsüzlük başvurularından en az biriyle denk ya da daha zengin; başlangıçta üçü de yoksuldu. Öneri (2) değişmedi. Tur 9'da kalabalık kesik kâğıt şeritle 2B'de çözüldü; 3B manken gerekmedi.

Ölçümler ve tur ayrıntısı: `turlar/`, `KARAR.md`, araç karşılaştırması `ARACLAR.md`.
