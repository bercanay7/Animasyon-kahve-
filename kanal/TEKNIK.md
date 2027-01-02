# Teknik notlar ve tuzaklar (projeye özel)

CLAUDE.md'den taşındı (27 Kasım 2026). Bir motoru ya da aracı yeniden kullanırken okunur. Her videoda geçerli olanlar CLAUDE.md "Teknik notlar"da kaldı.

- **Piyano sentezi:** MIDI < ~37'de sönüm katsayısı negatife düşüyordu; düzeltme `dec = max(.3, …)` (`dorian-gray/audio/score.py`).
- **milton motoru:** iç içe `GR.frame` göreli değil, mutlak koordinata döner.
- **Karma üslupta renk katmanı örtüyle basılır.** Çarpma boyası katman sırası bilmez; önünden geçen figürü de boyar (`lale-cilginligi/lib/lale.js` örtü maskesi).
- **Kapta paket eksikse:** Whisper ve scipy olmadan çalışan yollar `ikaros/tools/hizala.py`, `ikaros/audio/dsp_shim.py`, `ikaros/tools/mix_ffmpeg.py`.
- **Dosya boyu:** ağaç baskı gibi karede değişen gürültü dosyayı şişirir; gürültü iki karede bir değiştirilir.
- **Yazılımsal WebGL (SwiftShader):** önce ölç, sonra hızlandır.
  - Konuma bağlı gürültü dokuya önceden yazılır.
  - Canvas `filter: blur` pahalıdır; düşük çözünürlüklü tuvale çizilip büyütülür.
  - Sessiz film 15 kare/sn.
- **Render önbelleği:** `.parts*/` kod ve ayar özetini (`KEY`) saklar; şüphede klasör elle silinir.
- **Plan içi kesme + hareket bulanıklığı (Neon'un kod okuması, 12 Aralık, Sisifos):** bir `shot()` içinde birden çok kesme varsa bulanıklığın ara kareleri kesmenin iki yanından alınır; kesme karesinde iki plan saydam üst üste biner (Sisifos 4:40.93: "3. GÜN" + "100. YIL", iki ay, iki kaya). Çözüm: her kesme ayrı `shot()`; ya da kesme anında mb=1. Denetim: kesme anlarındaki kareler tam boy açılıp bakılır (`araclar/izle/neon_cizim/kareler/dogrulama_ic_kesme_harman.jpg`). Aynı mekânda saydam geçiş de çift pozlama okunur (0:37).

> CLAUDE.md'den taşındı (13 Aralık 2026, sadeleştirme; kullanıcının onayı). Aşağıdaki bölüm aynen; CLAUDE.md'de kısa özeti ve bu dosyaya işaret var. Eski tam metin: `kanal/arsiv/CLAUDE_2026-12-13.md`.

## Teknik notlar ve tuzaklar
Projeye özel tuzaklar (SwiftShader, motor ayrıntıları, ses sentezi, kurulumsuz araçlar): `kanal/TEKNIK.md`.
- **Playwright:** `require('playwright')` her yerden çalışır. `NODE_PATH` ayarlanmaz (bozuyor), `playwright install` çalıştırılmaz.
- **Süreçler:** PID ile durdurulur, `pkill -f` kullanılmaz. Uzun render ve miks arka planda, uzun `timeout` ile.
  - İki iş aynı çekirdekleri paylaşırken öncelikli olan için ötekine `kill -STOP` / `-CONT`.
- **Ara parçalar ve render önbelleği** (`.parts*/`) iş bitince silinir; disk payı sınırlı.
  - Bitmiş video depoya girmez (`.gitignore`: `*.mp4`; 27 Kasım'da çıkarılanlar ve geri alma: `kanal/arsiv/cikarilan_videolar_2026-11-27.md`). Teslim kopyasının kalıcı yeri kullanıcının Drive arşivi.
- **file:// görselleri WebGL tuvalini kirletir:** render ve kare araçları yerel http sunucusuyla çalışır (`dorian-gray/tools/sunucu.js`).
- **Belirlenimcilik:** `Math.random` yerine tohumlu gürültü; işçiler arası aynı kare.
- **Sözdizimi denetimi:** `node -e "new Function(require('fs').readFileSync('dosya.js','utf8'))"`. Render işçileri sayfayı başta yükler; ortadaki değişiklik yalnız sonraki render'a geçer (gerekirse `ONLY=` ile parça).
- **Yeni videoda `film.js` Lale'den alınır.** Milton ve Dorian'ın `txt()`'si sola hizalı künyenin panelini kaydırıyordu; düzeltme `softBand`.
- **Fontlar:** `sisifos/fonts.css`, `orfeus/fonts.css` (Türkçe karakterli woff2 depoda).


- **Konuşmasız yerde gürültü (Epiktetos, 16 Aralık):** efekt izine uzun süren gürültü yatağı (alev, rüzgâr, oda) konmaz; en çok birkaç saniye. ffmpeg `loudnorm` çift geçişte de "dynamic" kipe düşebilir ve sessiz kuyruğu yükseltir: son düzey sabit kazanç + sınırlayıcıyla verilir (`filozoflar/epiktetos/audio/mix_ffmpeg.py`). Genel LUFS bunu göstermez; `teslim_denetimi.py` → `konusmasiz_ses` ölçer, bitiş ekranı kuyruğu her teslimde kulakla (Neon) dinlenir.
- **Önbellekli zemin kenarda biter (Şehzade Mustafa, 2 Ocak):** skia filmlerinde `sakla()` zemini yalnız −80…W+80 / −80…H+80 arasını tutar. Kamera uzaklaşınca ya da kayınca kenarda boyanmamış ince bir şerit kalır; küçük karede görünmez, tam boyda yırtık gibi durur. Ekrandaki alan `cx ± 960/z`, `cy ± 540/z` bu sınırın içinde kalmalı. Tarama: `sehzade-mustafa/film/bosluk.py` tuvalin altını eflatuna çevirip bütün filmi yarım saniyede bir arar; son render'dan önce bir kez koşulur.
- **Son render donmuş kopyadan (Şehzade Mustafa, 2 Ocak):** film kodu ayrı bir klasöre kopyalanıp render oradan alınır. Böylece saatler süren çizim sırasında depodaki kod düzeltilebilir; sonra yalnız değişen saniyelerin dilimleri silinip aynı komut yeniden çalıştırılır.
- **Tek karelik yerel sıçrama (Şehzade Mustafa, 2 Ocak):** biçimi bir karede değişen el, elden ele zıplayan nesne, bir anda koyulaşan gölge. Ne bakan göz ne de bütün kareyi ölçen `sicrama.py` görüyor; bu filmde izlenip beğenildikten sonra kırk beş tane çıktı. `araclar/denetim/yerel_sicrama.py VIDEO` bitmiş her filmde çalışır, **ilk tam çekimden önce** koşulur. Çıkan satır adaydır: kesme, göz kırpma ve ağız açılması da çıkar, ardışık kareler yan yana konup bakılır.
- **Her kare yalnız kendi zamanına bağlı olmalı (Şehzade Mustafa, 2 Ocak):** film parça parça çizilir; bir kare, kendinden önce ne çizildiğine bağlıysa (saklanan resim, ortak rastgele sayı üreteci, son konumu tutan değişken) parçaların sınırında kayma olur. Sınama: birkaç plan, biri baştan gelerek biri doğrudan o ana atlayarak iki kez çizilir, fark sıfır çıkmalıdır (`sehzade-mustafa/film/durum_bak.py`).
- **Müzik "hep aynı" denince ölç (Şehzade Mustafa, 2 Ocak):** `sehzade-mustafa/ses/renk.py` her cümlenin altındaki sesin ağırlık merkezini ve telefonda kalan düzeyini yazar. Arka arkaya on sahnede merkez 190–250 Hz çıkıyorsa kulak tek bir koyu uğultu duyar; çözüm düzeyi açmak değil, her sahneye ayrı saz vermek oldu.
