# Yapım turu 14: Neon B–D v1 ve kanca v6 okumaları → B–D v2, kanca v7

Tarih: 13 Aralık 2026. Merkez her bulguyu karede doğruladı.

## Kanca v6
- **Tutanlar:** tribün kalabalığı, ton sıçraması.
- **Neon yanılgısı (merkez doğruladı):** "kümeler hâlâ zıplıyor" iddiası yanlış. 18,5–22,2 sn arasında altı üst ve beş alt küme aynı yerde duruyor. Hareketli kamerada Neon'un küme sayımı güvenilmez.
- **Üçüncü tekrar, yöntem değişti:** iz küçük boyda "su birikintisi, bulut" okunuyordu.
  - İz artık yatan kümenin kendi siluetinin kâğıttan kesilmiş boşluğu: önce kalın koyu kontur, sonra zeminden bir ton açık dolgu (.82). Yalnız birleşik dış hat kalıyor.
  - İlk denemede dolgu bembeyazdı (.93), hayalet okunuyordu; her figürün iç çizgileri de karalama gibiydi. İkisi düzeltildi.
  - Yandan tek figürde (P012 baba, P039 Euphemia) ayakta siluet boşluğu tur 01'deki "ayakta hayalet" okumasını geri getirir. Orada eski taban izi kaldı (`izTaban: true`). Merkeze soru.
- **Theodora ortada:** P009, P010, P011, P019b ve P020'de üç kızın ortasında.

## B–D v1 → v2
**Kritik:**
1. **Bayrak:**
   - Çizgili flama küçük boyda ülke bayrağı okunuyordu.
   - `HIPO.flama` artık çizgisiz, çerçevesiz düz kumaş, uçları dalgalı. Yeşiller açık tonlu kırlangıç kuyruğu, Maviler koyu düz uç.
   - Bütün film (kitaplık).
2. **Taç (P043, D):** `taç`ta iki sade diadem iniyor.
   - Theodora'nınki koyu bant, mor taş; Jüstinyen'inki koyu.
   - 150 px yukarıdan inen diadem hale okunuyordu; artık 20 px'ten iniyor ve belirerek geliyor.
3. **Theodora ortada:** yukarıda.
4. **P044 (D):**
   - Çocuk Theodora `dizKalkik` ile, açık bir yırtık kâğıtta ayrı katmanda oturuyor.
   - Loca, tribün ve pencere aynı uzaklıkta.
5. **P044 mor:** ilk kareden yarı değer, `imparatoriçe`de tam.

**Önemli:**
6. **P042 (D):** iki tam boy siluet yan yana; ışık aralarına düşüyor; `evleniyorlar`da manto kenarları birleşiyor.
7. **P028 (C):**
   - KONSTANTİNOPOLİS, İSKENDERİYE ve LİBYA etiketleri;
   - fener silueti;
   - rota 2,5 sn.
8. **P027 (C):** zikzak yerine lifli kâğıt yırtığı, üst kenardan alta.
9. **Donuk ya da zayıf anlar:**
   - P023 (C): jest ve seyircide baş dalgası.
   - P024 (C): kadınlar sırt dönüp uzaklaşıyor.
   - P029 (C): adım, baş kalkışı, baş eğişi.
   - P032 (D): iki aşama, kapı → muhafız.
10. **Söz–görüntü:**
    - P011 önden; çelenkler başta ve elde.
    - P013: başkası keseyi kendisi sekiye bırakıyor. Kese yayvan ve ağzı bağlı; ilk biçim anahtar deliği okunuyordu.
    - P032: kalkan okunur.
11. **P039 (D):** kapı tonu ve kalıplar P037–P040 boyunca aynı.
12. **Kurdele:** en küçük yarıçap 9 px; P020 kesiğinde de var.
13. **Ayı:** `HIPO.ayi` C'nin çift kulaklı siluetiyle aynı (`HIPO.ayiYol`).

**Dokunulmayanlar (Neon'un en güçlü anları):**
- P020 kalem ve damla;
- P037–P040 kapı ve sürgü;
- P025 kodeksin bağlanması;
- P043 morun ilk açılışı.

## Eleştiri
- **Benim gördüğüm:**
  - P043 diademleri küçük boyda çok ince; "taç" okunuyor mu?
  - P027 `yolda`: vali direğin dibinde, eğik serenin altında; darağacı düzenine yakın.
  - P028'deki fener kulesi 480'de basamaklı piramit gibi.
- **Kendi hatam (iki kez):** satır içi `//` yorumu, sonraki kodla aynı satıra yapışıp kodu yorum satırına aldı. Kesenin görünmemesi bundandı. Artık blok yorum (`/* */`) kullanıyorum.
- **Ortak kitaplık:** `R.kisi` taç taşı yalnız `vurgu: true` figürde mor (motor_kolaj v7).

## Ölçüm
- **Kanca v7:** donma yok; eylemsiz en uzun aralık 2,08 sn; senkron 6/12 (tasarımdan gelen sapmalar önceki turlarla aynı).
- **B–D v2:**
  - Senkron 44/64, ortalama mutlak fark 0,22 sn.
  - Donma yok; eylemsiz en uzun aralık 2,68 sn.
  - Ortalama plan 4,79 sn; 10 sn'de 6,1 eylem.
