# Ankara filmi: üretim planı

> Spoiler içerir; sohbete taşınmaz.

**Dal:** `video/ankara`. **Aşama (28 Aralık):** kaynaklar okundu, senaryo v2 yazıldı, üslup karesi ve motor sürüyor; kredi sorulmadı.

## Kullanıcının istedikleri
- "Kesinlikle tarih videosu", Osmanlı'nın kuruluşu gibi bir konu; "gerekirse 1 saatlik bile içerik yaparız". Konuyu bize bıraktı. Medici'de (19 dk) uzunluktan yorulduğunu söyledi: "Uzunluğu yordu kötü olduğundan değil."
- **Tek ricası:** Bayezid filleri görünce kısa bir canlandırma: "Adam fil getirmiş a…" Karar onun (28 Aralık, "Böyle kalsın, fil borusu bastırsın"): son sözün üstüne filin borusu biner. Hemen ardından anlatıcı ciddi sesle bunu hiçbir kroniğin yazmadığını, ama otuz iki fili yazan biri olduğunu söyler. Açıklamaya canlandırma notu girer. Altyazıda da son söz açık yazılmaz (bizim önerimiz; yoksa boru boşa çalar).
- Kullanıcıya söylenen: konu Ankara Savaşı, dört kardeşin on bir yılı ve Osmanlı'nın ikinci kuruluşu; önce kısa pilot, sonra ayrı kredi sorusu; pilotta fil sahnesi de olacak. Bunların dışında oyun, düğüm ve son söylenmedi.

## Kararlar (28 Aralık)
- **Oyun, dünya ve müzik:** `senaryo.md`'nin başında. Kısaca: söylenmeyen kelime; Siyah Kalem yolu mürekkep; renk yalnız kardeşlerde.
- **Tek nefes:** film kesilmez, her resim öncekinden doğar; tek kesme K02'de. Kullanıcı (28 Aralık): "Bütün kararlarında özgürsün dilediğin gibi yaratıcı olabilirsin hiçbir kuralımız yok sadece benim beğendiğim işlerde geçişler her şey birbirine falan dönüşüyordu takıldığın yerde eski merkeze sorabilirsin." Bu söz kredi onayı değildir; kredi pilotla ayrıca sorulur.
- **Ağaç baskı ↔ minyatür fikri bırakıldı:** kodla çizilen iki ayrı dünya birbirine dönüşemiyor; tek mürekkep her şeye dönüşebiliyor. Cem Sultan'a da benzemiyor.
- **Süre:** yaklaşık on dakika. Uzunluk hedefi yok; eklenen her satır "çıksa ne eksilir" diye soruldu. Medici'de 19 dakika yormuştu.
- **Başlık adayı:** "Ankara Savaşı: Bir Günde Yıkılan Osmanlı Nasıl Geri Geldi?" Kapak yazısı adayı: "OSMANLI BİTTİ" (fil ve karşısında tek adam). Talep: "ankara savaşı" ilk on ortancası 512 bin, son 12 ayın dört videosunda 201 bin.
- **Kör okur (v1):** üç örtük sözü birleştirmedi, K07 işledi. Süleyman'ın öldüğünü anladı ama lafın dolandırıldığını fark etmedi. Takıldığı yerler (Mustafa, Musa'nın Mehmed'in yanına gelişi, "dört kardeş" sayısı, rehin çocuklar) v2'de düzeldi.
- **Olgu denetimi (v1):** tek engel O01-O02'nin sırasıydı ("önce sakladılar sonra yazdılar" kaynağa uymuyor: Enverî ve Halilnâme kanundan önce düz yazıyor); düzeldi. Şahruh'un sözü ağırlaştırıldı, tırnaksız ve dolaylı.
- **Açıklamaya girecek notlar:** fil sözü canlandırma; kronik sözleri sadeleştirildi (Neşrî, Anonim, Âşıkpaşazâde); aynı olayları düz yazan kronikler de var; türbedeki sandukaların kime ait olduğu kesin değil.

## Sıradaki adımlar
1. Üslup karesi ve motor (`film/kalem.py`, `film/cizim.py`), dönüşüm aracı.
2. Spoilersız pilot: A01–A05, C01–C03, D03, E03–E05. Seslendirme yok, gömülü altyazı, müzik sentez.
3. Kullanıcıya pilotla birlikte **yeni** kredi sorusu (karakter × iki çekim ve tavan). Önceki filmlerin artan payı bu filme geçmez.

## Hassasiyet
- Timur ve Bayezid ulusal gurur konusu; ikisi de küçültülmez, fil şakası da Bayezid'i küçültmez.
- Toplu öldürme ve yara yakın plan gösterilmez. Bayezid'in ölümünde hastalık ve intihar görüşleri birlikte söylenir, yöntem anlatılmaz.
- Savaştan önceki mektupların aslı tartışmalı: tırnak içinde söz alınmaz. "Otuz iki fil" yalnız Schiltberger'e bağlanır. "Kanunname" için "Fatih'e ait sayılan" denir.
- Din karşılaştırması yok; dua ve ibadet kalabalığı, haç gibi okunan direk ve tuğ, darağacı gibi okunan çadır iskeleti küçük boyda taranır.
