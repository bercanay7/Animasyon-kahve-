# Simurg: üretim planı

> Spoiler içerir.

- **Oyun ve dünya:** `senaryo.md` başında. Kaynaklar `KAYNAK_DOSYASI.md`.
- **Üslup:** çini duvarı. Neden: "sır" sözü hem çininin camı hem aynanın arkasındaki kattır; film çininin yapılış sırasıyla ilerler (kömür tozu, çizgi, boya, ateş, sır) ve aynada biter.
- **Tek fizik:** her karo kendi eğimiyle ışığı yakalar. Dokunuş, kanat ve rüzgâr karoları kıpırdatır, parıltı duvarda dalga olur. Giden kuşun karosu beyaz kalır.
- **Kare hızı:** 60 (kanat çırpışı bunu istiyor; kullanıcının 22 Aralık dileği).

## Kör okur ve olgu denetimi (28 Aralık)
- Hiç bilmeyen okur omurgayı anladı; en çok şunlara takıldı: tüy ortadan kayboluyor, bahane bulanlar nasıl yola çıktı, "Birincisi, ikincisi" ders gibi, Zümrüdüanka en duygulu yerde sözlük bilgisi oluyor. Hepsi düzeltildi: tüyü hüthüt anıyor ve sonda tüy yine düşüyor; "Hüthüt hepsine cevap verdi, sonunda herkes kalktı"; her vadiye bir olay kondu; Zümrüdüanka başa alındı.
- Sayı oyunu fıkraya (bindiği eşeği saymayan Hoca) kaymasın diye "unuttu" yerine "kendini hiç saymamıştı"; bu bir dalgınlık değil, "beni saymayın"ın devamı.
- Farsça aslıyla karşılaştırma dört çelişki buldu (ördek, taht, yol sorma, susma) ve en önemlisi: "kral eksik" Attar'a ters. Eksik kalan artık kral değil, yalnız "sî murg" adı.

## Pilot (28 Aralık)
- Kapsam: A01-A04 (ilk cümle), C01-C05, D01-D05, sonunda ad. Spoiler yok: sayı, küçük kuş, ayna, kapı gösterilmez.
- Kesme yok; geçişler: tüy → tüy kopyaları → kanatlar → dallar; lale → Kaf Dağı; yol = hüthütün ayağından çıkan dal; gül yaprağı → ördeğin başı; su halkası → yıkık kemer; mevsimler karo karo; sarmaşık → kaftan kolu; kaftanın dalga deseni → deniz; deniz karoları döner → gece ve ad.
- Dosyalar: `film/saat.py` (tek saat), `ortak.py`, `s_a.py`, `s_c.py`, `s_d.py`, `pilot.py`, `cek.py`, `bak.py`; ses `ses/calgi.py`, `ses/pilot_ses.py`.
- skia-python: `drawRect((a, b, c, d))` dörtlüyü sol-üst-sağ-alt değil x-y-en-boy sayar; her yerde `skia.Rect.MakeLTRB`.
- Baykuşun `bas` değeri radyan (derece sanılınca başı ters döndü).
- Konarken kanadın bir karede kaybolması `kus.kapan` ile giderildi (kanat 0,2 sn'de toplanır); yer değiştirme `kus.donus` ile (yon çarpanı).
- Pilotun ölçümleri: sıçrama taraması 9 olaydan 1'e indi (kalan, hızlı kanat çırpışı); ses −15,1 LUFS, tepe −2,3 dB. Müziği kimse kulakla dinlemedi, Neon izleyemedi.

## Seslendirme (28 Aralık, bitti)
- Kullanıcı onayladı: en çok 5.200 kredi. Harcanan **4.546** (on blok, iki çekim, `eleven_v4`, Emrullah). Kalan 654 yalnız bu filmin düzeltmesi içindir.
- Yirmi çekimin hepsi yazıya dökülüp metinle karşılaştırıldı: eksik ya da yanlış söz yok. Tanıyıcı ipucusuz dinleyince "Attar"ı iki yerde "Atlar" yazıyor, ipucuyla doğru yazıyor; B02'de ad ağır ağır söylendiği ve kavanozda yazdığı için yeniden okutulmadı.
- Seçim `ses/secim.json`, saat `film/zaman.json` (yalnız sayılar). Ham ses depoya girmedi.

## Film (28 Aralık, bitti)
- `film/film.py` bütün filmin sırası; `film/s_b.py`: kapı, adın değişmesi, aktar dükkânı, sayfadan duvara (kaba, bakıldı).
- Kapının nişleri rafların gözüne döner. Sayfadaki küçük kuş duvara konar, C'de kalabalık gelince dalın altına kaçar: izleyici onu en baştan görmüş olur, kimse saymaz.
- **Vadiler (`s_f1`, `s_f2`, `s_f3`):** her vadi duvarın bir özelliğinden çıkar. Arayış: iç içe yedi dağ yarığı, bırakılan yükler. Aşk: fırın ateşi ve parlayan sır. Bilgi: dönen karolarla yol örgüsü. İhtiyaçsızlık: karoları söken rüzgâr. Birlik: bütün kuşlar tek çizgi. Hayret: gece ve gündüz dama. Yokluk: beyazlayan karolar ve ses.
- **Yitenler** boyanmamış beyaz siluet; ölüm gösterilmez. Beşinci panodaki kuş renkli, çünkü o yaşıyor, yalnız unutmuş.
- **Rakam karoya yazılır** (G ve H): izleyici de sayabilsin. Yirmi dokuz karonun yanında küçük kuşun karosu rakamsız kalır; dikkatli izleyici oyunu önceden yakalayabilir, bu istenen bir şey.
- **Ayna solda gerçek kuşlar, sağda yansıma:** aynı otuz karo iki kez görünür, sağ taraf numaralanır, solda bir karo eksik kalır.
- **Büyük kuş** otuz karonun arka yüzüdür; içinde kuşlar beyaz çizgiyle durur, göz karosu küçük kuşa ayrılmıştır. Ayrı bir kuş olarak hiç çizilmez.
- **Son kare** 30 numaralı karo ve boş bir ayna karosu (31). Cümle "onu da say"; karo izleyicinindir.
- **Müzik (`ses/film_ses.py`):** ana ezgi yedi notadır, film boyunca altıncıda durur. Yedinci nota ilk kez "otuz" sözünde gelir. Yokluk ile son karanlıkta müzik bilerek susar.

## Taze gözler (28 Aralık)
- **Kör izleyici** omurgayı ve oyunu anladı; ayna sayımı, bekçi, yorgun kuşlar ve açılış onun notlarıyla yeniden kuruldu.
- **Titiz göz** seksene yakın an yazdı. Karede doğrulananlar düzeltildi: kemerler, hale, dağ, ördeğin gagası, kesik başlar, sıva rengi, hüthütün gölgesi, hayalet geçişler, iki vadi arasındaki sıçrama, ekranda kalmayan ad, uzun siyah ekran. Doğrulanmayanlar ve bilerek bırakılanlar: baykuşun nişi, geceleyin açık kalan karolar, aynadaki simetri.
- Siyah ekranda bir kez geçen yansıma: "şu baktığın ekran da bir cam" sözünün karşılığı.

## Teslim (28 Aralık)
- **60 kare/sn:** film kanat çırpan kuşlarla dolu; 60 karede kanat akıcı. Kullanıcı kuşta 60 kareyi 22 Aralık isteğinde de seçmişti (`kanal/ISTEKLER.md`).
- **Ses -14,2 LUFS, tepe -1,5.** 7:09'da ve son on bir saniyede müzik bilerek öne çıkar: eksik kalan ezgi orada tamamlanır.
- 3:06'daki iki saniyelik durgunluk bilerek: çağrı söylendikten sonra kalkıştan önce bir nefes.
- Neon ve Carbon izleyemedi (kota 29 Aralık'a kadar dolu); ses kulakla dinlenmedi, yazıya dökülerek ve ölçülerek denetlendi.
