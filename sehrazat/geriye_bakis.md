# Şehrazat: geriye bakış (26 Aralık 2026)

> Filmin sonunu açık eder.

## Ne işe yaradı
- **Tek kural her şeyi çözdü: kare kralın gözü.** Yüz yok, eller hep iki alt köşede. Kamera, ışık, göz kırpma, baş sallama kendiliğinden anlam kazandı; sondaki sürpriz için ayrıca bir şey kurmak gerekmedi.
- **Kullanıcının önerisi filmi büyüttü:** "geçişler birbirine dönebilirdi." Pilotta denendi, beğenildi, bütün filme taşındı. Artık kesme yok: her sahne bir öncekinin nesnesinden doğuyor. Zincir önce yazıyla kuruldu (`uretim_plani.md`), sonra çizildi; önce çizmek üç katı iş olurdu.
- **Dönüşüm motoru (`film/donus.py`)** yeniden kullanılır: `kontur` + `morf` (duvardaki ışık resmi), `tkontur` + `tmorf` (boyanmış nesne), `poli` + `ekran_cizgi` (sahnenin içinden sahne açmak), `savrul` (çevrede uçuşan benek).
- **Çizgi, benekten daha iyi dönüşüyor.** Bir adamın kenar çizgisi bir kadının kenar çizgisine akınca bağ görülüyor; aynı şey dağılan beneklerle yapılınca yılbaşı ağacına benziyordu.
- **Saniye saniye tablo (1 kare/sn, saatli)** en çok kusuru yakalayan araç oldu; ani parlaklık ölçümü (`olc.py`) gözün kaçırdığı tek kareyi buldu.

## Ne zaman yaktı
- Sahneler birbirinin karesini yeniden kullanıyor (sondaki hatırlama). Bir sahne değişince alıntı saatleri de elden geçti. Alıntı saatleri baştan **ada** bağlanmalı, saniyeye değil.
- Eller her sahnenin içinde çiziliyordu; sahne sahneye açılırken iki çift el çıktı. Çözüm: `ELSIZ` anahtarı. Yeni filmde ön plan baştan ayrı katman olsun.
- Parlayan renk iki kat verilince yeşil kanal önce dolmuyor, turuncu sarı-yeşile kayıyor. Işıkta renk, güç verilmeden önce koyu seçilir.
- `ss()` dizide çalışmaz, `a` adı hem saydamlık hem levha için kullanılmaz: ikisi de yarım saat yedi.

## Taze gözlerin öğrettiği
- **Nesnenin milleti var.** Yuvarlak tablalı, sarmalı kabzalı kılıç üç kişiye de "katana" dedirtti. Eğri kın, aşağı dönen boynuz kabza, S biçimli siper koyunca film yerine oturdu. Dönem eşyası üslup karesinde büyük boyda denetlenmeli, film bittikten sonra değil.
- **Elde ne olduğu bir hikâyedir.** Kral kılıcı bir yerde bırakıyor, yirmi saniye sonra kılıç açıklamasız elindeydi. Şimdi masal başlayınca kılıç geri geliyor, pişmanlıkta gerçekten düşüyor. Her filmde "baş kişinin elinde ne var" diye baştan sona tek satırlık bir çizelge tutulmalı.
- **Boş yer ölüm diye okunuyor.** Anlatıcının minderi gündüz boş kalınca izleyen "öldürüldü" sandı. Giden kişi yerinde solar, dönen kişi aynı yerde belirir.
- **Benek kalabalığı biçim çiziyor.** Saça konan bin benek sarı peruğa benzedi. Benek hedefe varınca söner; yalnız birkaçı kalır.
- **Söz "uyku girmiyor" derken göz kapanmaz.** Kapak ağır iner, yarıda birden açılır.
- Pencere içinde pencere en çok iki kez üst üste açılır; dördüncüde kimse neye baktığını bilmiyor.

## Denetlenemeyen
- Neon ve Carbon bu ortamda kurulu değildi (giriş kodu gerekiyor); yerlerine filmi bilmeyen iki göz baktı. Sesi hiçbir göz dinlemedi, yalnız ölçüldü.

### Son taze göz (tam boy çizimden hemen önce)
- Üçüncü göz bir engel buldu: vezirin eli gelinin göğsüne düşüyordu, gelinler de kız kardeş kadar kısaydı. İki eski göz ve biz bunu görmemiştik. El ele tutuşan iki figürde bilek hizası karakterlerin boyuyla birlikte denetlenir; "gelin" diye anılan herkes yetişkin boyunda çizilir.
- Sözde geçen malzeme resimde de o malzeme olmalı: "bakır küp" toprak rengindeydi. Dövme izi, kulp ve keskin parıltı bakırı anlattı.
- Doğu kitabı sağdan sola akar: dolu sayfa sağda, yarım kalan solda. Küçük bir resim, sessiz izleyene bunun bir masal kitabı olduğunu söyler.
- Ders: son taze göz tam boy çizimden önce gelir, çizim sürerken değil. Bu kez çizim başından durduruldu, kayıp on dakikaydı.

### Teslim (26 Aralık)
- Tam boy çizim 80 dakika sürdü (4 işçi, 96 parça). Teslim denetimi önce bir yerde kaldı: kapanış müziği bitiş ekranının altında fazla yüksekti; son sekiz saniye 4,5 dB kısıldı, denetim geçti.
- Telefon kopyasının 160 kb/s sesi 5:51'de sınırı aştı (+0,5 dBTP), 256 kb/s de 4:46'da taştı. Ana ses temizdi, kusur sıkıştırmadaydı. Artık iki kopyanın sesi de 384 kb/s (`film/teslim.py`).
- 384 kb/s'de üç anda (3:01, 4:46, 5:51) sıkıştırılmış ses ana sesten belirgin ayrılıyor. Duyulur mu, ölçülemedi; kulakla bakılacak.
- Neon ve Carbon izletmesi bu ortamda yapılamadı, sesi teslimde kimse dinlememişti. 
- Kullanıcı izledi: "Güzel olmuş eline sağlık." Ayrıntı vermedi: çıtırtı, kopma ya da şaşırma anı bildirmedi. Hangi anların tuttuğunu yayından sonra izlenme eğrisi gösterecek.
