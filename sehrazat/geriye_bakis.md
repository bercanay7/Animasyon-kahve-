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

## Denetlenemeyen
- Neon ve Carbon bu ortamda kurulu değildi (giriş kodu gerekiyor); yerlerine filmi bilmeyen iki göz baktı. Sesi hiçbir göz dinlemedi, yalnız ölçüldü.
