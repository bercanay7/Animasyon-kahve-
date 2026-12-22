---
name: film-turu
description: İzleyicinin göreceği bir işi (sahne, animatik, film, kapak, Shorts) kaba sürümden bitmiş hale getiren döngü. Yeni sahne ya da film yapılırken, bir render "tamam gibi" göründüğünde ve teslimden önce kullan. Küçük metin ya da tek plan düzeltmesinde gerekmez.
---

# Film turu

Amaç: işi bilen biri kareyi durdurduğunda "bunu kodla mı yaptınız?" desin. Zamanın çoğu yapmaya değil, bakıp düzeltmeye gider.

## Başlamadan
Üç şey yazılır, gerisi yapana kalır:
- **Sonuç:** izleyici ne görecek ve ne hissedecek, bir iki cümle.
- **Referans:** kaliteyi gösteren 3–6 görsel (müze fotoğrafı, tablo, gerçek yer, kendi en iyi karemiz). Tarif yerine görselin kendisi verilir. Birbirini tutmayan referans varsa söylenir. Referanstan ışık, malzeme, kompozisyon öğrenilir; telifli tasarım kopyalanmaz.
- **Ölçü:** işin bittiği nasıl anlaşılacak (süre, okunurluk, hangi an ne hissettirmeli) ve ne kadar vakit var.

## Döngü
1. **Kaba sürüm baştan sona.** Ayrıntıya girmeden bütün süre oynar. Hız için düşük çözünürlük.
2. **Bak.** Render edilir, her plandan kare yan yana konur, şüpheli yer tam boyda yakınlaştırılır ve referansın yanına konur. Hareket için ardışık karelere bakılır: titreme, kayma, donma, planlar arası ışık ve konum tutarlılığı.
3. **En kötü yeri düzelt,** yeniden bak. Birkaç denemede düzelmeyen parça yamanmaz, atılıp baştan yapılır.
4. **"Bitti" dediğin an ilk taslaktır.** İşi yapmamış bir göz bakar (aşağıda), sonra film baştan sona bir tur daha elden geçer.
5. **Kör karşılaştırma.** Büyük değişiklikte eski ve yeni sürüm, hangisinin yeni olduğu söylenmeden yan yana sorulur. Yeni kazanmazsa eski kalır.

Tur sayısı işe göre: film ve ana sahne için gelişme durana kadar, kapak ve kısa parça için en çok iki tur. Gelişme durdu demek: üst üste iki tur eskiyi kör karşılaştırmada yenemedi. Her turda ekleyerek büyüyen iş (Theodora çekim dosyası altı turda 27 KB'tan 184 KB'a çıktı) bir çıkarma turu alır: ne silinirse izleyici fark etmez? İkinci tur "güzelleştir" diye değil, ne isteniyorsa öyle tarif edilerek verilir ("tarak yakın planda kırılsın, kıvılcım yüzü aydınlatsın").

## Taze göz
Yeni bir alt ajan (ve ses varsa Neon, `izle` becerisi). Ona yalnız dışa aktarılmış kareler ya da video ile referanslar verilir. Üretim notu, niyet, önceki eleştiri ve beklenen cevap verilmez, çünkü niyeti bilen göz niyeti görür.

İstem:
> Bunlar bir animasyon filminin kareleri, şunlar kalite referansı. Kılı kırk yaran bir görüntü yönetmeni gibi bak. Bilgisayar işi, ucuz ya da yarım duran her yeri kare numarasıyla yaz; en kötü beşini sırala ve her biri için ne görmek istediğini söyle. Kareden anlamadığın bir şey varsa ne anladığını yaz. Övgü gerekmez.

Bulgular iddiadır: karede doğrulanan düzeltilir, doğrulanmayan nedeniyle geçilir.

## Eldeki araçlar
Figür ve sahne: kendi canvas motorlarımız. Gerçek ışık, malzeme, nesne: `araclar/blender/`. Zemin ve mekân levhası: `kanal/BANANA.md`, yakın plan için `araclar/buyut/`. Yürüyüş: `araclar/hareket/`. Hangisinin kullanılacağı sahneye göre seçilir.

## Teslim
`render` becerisindeki teslim denetimi ve `teslim_denetimi.py` geçer. Kullanıcıya üç şey söylenir: ne yapıldı, ne hâlâ zayıf, ne denetlenemedi.

Kaynak: Alex Albert'in sahne istemi ve "Getting the most out of Opus 5.6" (claude.dev, 21 Aralık 2026), kendi cümlelerimizle.
