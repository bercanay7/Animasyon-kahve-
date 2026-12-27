# Atlantis: üretim planı

> Spoiler içerir.

- **Oyun ve dünya:** `senaryo.md` başında. Kaynaklar `KAYNAK_DOSYASI.md`.
- **Üslup:** ebru. Bütün film bir ebru teknesinin üstünde yüzen boyadır. Neden: konu suyun yuttuğu şehir; ebru da suyun üstünde yapılan ve kâğıda yalnız bir kez geçen resimdir. Sonda kâğıda yalnız altın şehir geçer, öteki suda kalır.
- **Tek fizik:** damla boyayı iter, iğne ve tarak sürükler, batan boya dibe iner. Geçişler de bununla olur: yeni sahne bir damlanın içinde açılır, eskisi kenarda ince damar olur.
- **Malzeme = desen:** deniz gelgit ve dalga, toprak battal, kumaş ince tarak, duman bülbül yuvası, altın kumlu.
- **Şehirlerin dili:** Matrakçı Nasuh'un şehir minyatürleri gibi yukarıdan plan, binalar yandan (16. yüzyıl, kamu malı; kopya değil, bakış biçimi).

## Kör okur ve olgu denetimi (27 Aralık)
- Kör okur ikinci şehri seçti; en iyi iki an "Ben senden sakladım" ve "O şehrin adı da Atina". Sondaki "bana sıkıcı geliyor" iletiyi bulandırdı: çıktı, yerine C08'in sözü dönüyor.
- "Video yarıda kesildi sandım": kitabın yarım olduğu artık B01, F03 ve H04'te söyleniyor; son cümle yalın.
- Elden ele zinciri kısaltıldı; karanlık yargı sahnesine neden anlatıldığı eklendi (en güçlüler birbirine hesap verirdi).
- Olgu denetimi 16 düzeltme önerdi, hepsi işlendi. En önemlisi: evler "birbirinin aynı" değil, kuşaktan kuşağa aynı kalan sade evler; sayılar yalnız başkentin; zaferle yıkım aynı gün değil.
- Bırakılan: "Beş yılda bir, altı yılda bir, sırayla" → "birkaç yılda bir" (kulakta yormasın).

## Pilot (27 Aralık, gece)
- A01–A05 ve B02–B05, 1:35, 1080p 30 kare/sn, gömülü altyazı, seslendirme yok. Müzik ve su sesleri `ses/calgi.py` + `ses/pilot_ses.py` ile hesaplanıyor; anlatım gelince aynı çalgılar kullanılır.
- Tam boy çizim dört işlemde saniyede 11–17 kare: 8 dakikalık film yaklaşık 20 dakika. `cek.py` yarıda kalırsa biten dilimleri korur; kod değişince ilgili dilimler başka klasöre taşınır, yoksa eski kare kalır.
- Dersler: kol sahneye uzayarak değil kayarak girsin (kısa mesafede dirsek tek karede savruluyor); kat alfa ile çarpılmış okunmalı (yoksa gölge ışık gibi parlıyor); desenli zeminde altyazıya bulanık koyu gölge gerekiyor.
- Pilotta kredi harcanmadı.

## Seslendirme (27 Aralık, gece)
- Kullanıcı onayladı: en çok 6.200 kredi. Harcanan **5.408** (dokuz blok, iki çekim, `eleven_v4`). Anlatıcı Emrullah, yaşlı rahip "Dede Hasan" (yaşlı, sıcak, bilge; üç replik).
- On sekiz çekimin hepsi yazıya dökülüp metinle karşılaştırıldı: eksik ya da yanlış söz yok. Seçilenler `ses/secim.json`, saat `ses/zaman.json` (yalnız sayılar). Ham ses depoya girmedi.
- Film 8:34. En uzun sözsüz yer batış sahnesi (8 sn), sonda 11 sn sessizlik.

## İlk kaba film ve taze gözler (27 Aralık, gece)
- Saf izleyici ikinci şehri seçti ve oyunu kendi buldu ("beni baştan taraf yaptı"). Zayıf bulduğu üç yer: savaşın kazanılışı, batış ve son; üçü de `s_h.py` içinde yeniden kuruldu (`direnis`, `batis`, `ordu`, `sonsayfa`). Kral sahnesi kesintisiz bir yaklaşmaya çevrildi: ağır taç yerde, uzun bir bekleyişten sonra yine başa konur.
- Haritaya İtalya ve Mısır'ın adı kondu, sefer kalabalıklaştı, Solon'un "Atina" anı tekneden yükselen tepeyle söylendi.
- Damla geçişi on altı kezden sekize indi; Mısır'dan her çıkış ve dönüş artık aynı su kabından (`gecis.kap`).
- 60 kare/sn yapılmadı: ebru deseni suyla yavaş akıyor, hız 30 karede de akıcı okunuyor; çizim süresi iki katına çıkardı, tazelenen her kare denetimden bir tur çalardı.
