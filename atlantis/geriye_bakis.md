# Atlantis: geriye bakış (27 Aralık 2026)

> Filmin oyununu açık eder.

## Ne işe yaradı
- **Üslup konunun fiziğinden çıktı.** Suyun yuttuğu şehir, suyun üstünde yüzen boyayla anlatıldı. Damla iter, tarak sürükler, batan boya dibe iner; bu üç hareket hem dünyayı kurdu hem bütün geçişleri yaptı. Kullanıcı pilotu görür görmez onayladı.
- **Oyun ilk cümlede kuruluyor.** "İki şehir çizeceğim, birini seçeceksin" izleyiciyi baştan taraf yapıyor; sondaki soru cevabı ona geri veriyor.
- **Müzik de oyunu biliyor.** Birinci şehrin tek telli ezgisi ile ikincisinin parlak akorları filmin başında ayrı ayrı çalınıyor, "Aynı şehri iki kere anlattı" cümlesinde ilk kez üst üste geliyor. İki ezgi baştan birbirine otursun diye aynı dizide yazıldı.
- **Kitap nerede biterse film de orada kesiliyor.** Son cümlenin yarım kalışı dört kez önceden söylendi, çünkü ilk kör okur "video bozuldu" sanmıştı.

## Ne zaman yaktı
- **Kalem halkadan halkaya ışınlanıyordu.** Çizilen her şeyin ucunda bir el varsa, el kalkıp öteki çizgiye yürümeli (`esya.plan`, `ATLA`).
- **Ateşin önünde duran baş hale oldu.** On kişilik çemberde biri tam alta denk geliyordu; çember on sekiz derece döndü. Işık kaynağı ile kamera arasına baş konmaz.
- **Gökten inen el tanrı eli gibi okunuyordu.** Çocuğun eli artık aşağıdan geliyor.
- **Uzun saç, sakal ve mavi giysi yakın planda dinî tasviri çağrıştırdı.** Kralın saçı kısaldı.
- **Çıkıntılı renkli saçak pagoda okutuyor.** Kat silmesi duvarla aynı renk ve ince, tepede üçgen alınlık: şehir Akdenizli oldu.
- **Sınırsız önbellek dört işlemde belleği doldurdu.** Her desen 16 MB. `su._desen_im` 40, `sehir.kutup` 8 ile sınırlı; ses hesabı 32 bit ve yerinde. Çekim sürerken ağır başka iş açılmaz.
- **Kol gövdeye takılan kütük gibi duruyordu.** Omuz ucu kumaşın içinde eriyor, dirsek aşağı ve geriye bükülüyor (`kisi.kol`, `er=True`).

## Motor yeniden kullanılacaksa
- `su.py` desenleri ve suyu, `gecis.py` sahneler arası dönüşümü, `kisi.py` yüzleri, `sehir.py` şehirleri çizer. Desenler ilk seferde hesaplanıp geçici klasöre yazılır.
- `cek.py` biten dilimi yeniden çizmez: kod değişince o dilimler başka klasöre taşınır.
- Alt çizgiyle başlayan adlar `import *` ile gelmez; her sahne dosyasında ayrıca çağrılır.
- `ses/film_ses.py` sahne saatlerine bağlıdır: söz ya da sahne kayarsa müzik de kendiliğinden kayar.
