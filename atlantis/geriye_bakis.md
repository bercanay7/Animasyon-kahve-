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
- **Ağır anlar resimde karşılığını bulmamıştı.** İlk kaba sürümde savaşın kazanılması bir halka dalgayla, batış kuşbakışı dönen bir daireyle, final de boş denizle geçiyordu; taze göz üçünü de "olay olmadı" diye işaretledi. Kural: hikâyenin döndüğü yerde kamera insan boyuna iner, izleyicinin önceden tanıdığı kişi ya da yer değişir. Kalkan duvarı, içinden batan aynı liman, gözünü yuman dört tanıdık yüz ve yarım kalan satır böyle kuruldu (`s_h.py`).
- **Söz "kitap burada kesilir" derken resim bunu göstermiyordu.** Final artık yazılan satırın kendisi: kalem, ses ve müzik aynı anda durur.
- **Kalabalık yan yana kopyayla olmuyor.** Her at arabası 14 koşu anında bir kez çizilip resme alınır, yüz elliden fazlası ayrı hızda ve sıklıkta basılır (`_arabak`); kamera açıldıkça ordunun büyüklüğü görünür.
- **Damla geçişi on altı kez kullanılınca bıktırdı.** Yarısı değişti: su kabından açılan resim (`gecis.kap`) nesneyi nesneye bağladığı için en iyi çalışan geçiş oldu.
- **Kol gövdeye takılan kütük gibi duruyordu.** Omuz ucu kumaşın içinde eriyor, dirsek aşağı ve geriye bükülüyor (`kisi.kol`, `er=True`).

- **Geçişler durağan karelerde güzel, ortalarında çirkindi.** Simge gözü 13 nokta buldu, çoğu geçişin yarım saniyesinde bozulan yüzdü. Yeni kural: her geçişin %25, %50 ve %75 anı ayrıca bakılır (`gec.py` şeridi gibi).
- **Hareket söze göre değil, ele göre inandırıcı oluyor.** Taç kendiliğinden kalkıyordu; el ön kenarını tutup birlikte kalkınca sahne ağırlık kazandı. Nesne kalkıyorsa önce onu tutan el görünür.
- **Dipteki eşyalar baştan yerindeyken sahne resim gibi duruyordu.** Sallanarak inip çamur kaldırınca "yok oldular" sözü görüldü.
- **Kolun eriyen omuz ucu gövdenin dışına taşınca kol saydam görünüyor.** Omuz noktası su kabının üstüne denk geldiğinde kabın kenarı kolun içinden geçiyordu. Omuz her zaman elbisenin üstünde seçilir; bu ancak tam boy karede fark edildi.
- **Çizilirken yarım kalan şekil de taranır.** Kâğıttaki gemiler bitince gemiydi, çizilirken bir an haça benziyordu. Sıra değişti: gövde, yelken, en son direk.
- **Gürültü sözün üstüne değil arkasına konur.** Çatırtı ve dalga cümlenin son kelimesine denk gelince konuşma tanıyıcı "battı"yı "baktı" duydu. Vuruş cümle bitince gelir; karışımın kendisi bölüm bölüm tanıyıcıya okutulur, yalnız ham ses yetmez.

## Motor yeniden kullanılacaksa
- `su.py` desenleri ve suyu, `gecis.py` sahneler arası dönüşümü, `kisi.py` yüzleri, `sehir.py` şehirleri çizer. Desenler ilk seferde hesaplanıp geçici klasöre yazılır.
- `cek.py` biten dilimi yeniden çizmez: kod değişince o dilimler başka klasöre taşınır.
- Alt çizgiyle başlayan adlar `import *` ile gelmez; her sahne dosyasında ayrıca çağrılır.
- `ses/film_ses.py` sahne saatlerine bağlıdır: söz ya da sahne kayarsa müzik de kendiliğinden kayar.
