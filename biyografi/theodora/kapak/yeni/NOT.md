# Theodora: baştan üç kapak adayı (N1–N3), 16 Aralık 2026

Kullanıcı: "Kapağı da baştan yapabilirsiniz." Mevcut beş kapak (A, B, C, K, M) aynı fikrin çevresinde: mor mantolu kadın + yangın. Bu üçü harmanın 8. ilkesine göre kuruldu: **sakin koyu zemin, tek parlak/renkli nesne, iki kelimelik geçmiş zamanlı eylem**; yazı başlığın kelimelerini (Ayasofya, yandı, bedel, Hipodrom, ödedi) tekrarlamıyor. Kredi, ağ ve yeni görsel yok.

| | Yazı (vurgu) | Nesne | Vaat | Filmde karşılandığı yer |
|---|---|---|---|---|
| **N1** | **GEMİ** / HAZIRDI (kehribar) | iskelede boş gemi, fenerle aydınlanan yelken; ufukta kısık kor; iskele tahtası inmiş, binen yok | kaçış hazırdı; biri binmedi | **0:00–0:05** (P001–P002: "Şehir beş gündür yanıyor. İmparatorun gemileri hazır."), P008 0:27 |
| **N2** | **HAYIR** / DEDİ (altın) | Ravenna mozaiğinden yüz, düz koyu zemin, tek ince kor çizgisi | bir kadın karşı çıktı (kime, neye?) | kancada P003 ~0:07 (mor manto, başlar döner); söz konseyde G03–G04 (yeni kurguda saniyesi ses kapısında belli olur); mozaik yüz J12 |
| **N3** | **KEFENİ** / SEÇTİ (mor) | sehpada katlanmış mor manto, üstünde diadem; figür yok | kefen dediği şey hükümdarlık moru | mor manto kancada ~0:07; "kefen" sözü konseyde G04 sonrası (ilk 5 saniyede **değil**) |

Yedek: `kapak_N2b.jpg` = N2 görseli + tek kelime "KAÇMADI" (olgu olarak en güvenli yazı).

## Yazı adayları (N2) ve gerekçe
- **HAYIR DEDİ** (seçilen): iki kısa kelime, harf %24,7; eylem; cevabı saklıyor (kime, neye?); başlıkla çakışmıyor. Zayıf yanı: "hayır dedi" Prokopios'un aktardığı konuşmaya dayanıyor (tırnak yok, söz uydurulmuyor; yine de olgu değil kaynağın anlatısı).
- **KAÇMADI**: olgu (şehirden ayrılmadı), tek kelime; C ve M1'de kullanıldı; Ç çengeli tek satırda sorun değil. Yedek olarak basıldı (N2b).
- **KALMAYI SEÇTİ**: doğru ve sakin ama N3'le ikiz ("… SEÇTİ"); ikisi birlikte teste girmez.
- **İMPARATORU DURDURDU**: en güçlü eylem ama 10 + 8 harf: harf yüksekliği %14'e düşer, elendi.
- **KEFENİ SEÇTİ + yüz: yapılmadı.** Ortodoks kilisesinde aziz sayılan birinin mozaik yüzünün yanında "kefen" kelimesi "ölmüş azize / şehit / kutsal emanet" okumasını kurar; M'nin kabul edilen "ikona" riskini dinî bir cümleye çevirir (dinî bağlam esnemez). Bu yazı yalnız yüzsüz N3'te denendi.

## Küçük boy bakışı (168×94 ve 120×68; kendi gözümle, `tabaka.jpg`)
- **N1:** iki satır da 120'de okunuyor (İ'nin noktası seçiliyor). Tek odak sarı yelken; gövde ve fener 168'de seçiliyor, 120'de "ışıklı yelkenli tekne". Kor ufukta ince turuncu bant, ikinci odak değil. Simge: direk–seren kesişimi yelkenin arkasında (haç yok); iskele tahtası 120'de kürek gibi de okunabilir (zararsız).
- **N2:** yazı beş kapağın en okunaklısı. Tek odak yüz; kor çizgisi 120'de zor seçiliyor (zararsız). Simge: hale yok (yay, disk, altın zemin yok; arkadaki sıcaklık geniş ve kenarsız). **"İkona / Bizans mozaiği" okuması M'deki gibi duruyor** (kullanıcının kabul ettiği risk); taç tepesi kesik olduğu için dış hat kemerli pano gibi de okunabilir, omuzlar bunu azaltıyor.
- **N3:** yazı okunuyor (mor vurgu koyu zeminde fildişinden zayıf: yazı/zemin farkı +163, ötekiler +179–190). Nesne 168'de "mor kumaş + altın taç", 120'de "mor yığın + altın halka". Simge: beden biçimi yok (ilk taslakta tahta atılmış manto **örtülü beden** okundu, atıldı); uzun sandık yok (sanduka okunmasın diye alçak sehpa, iki ayak). Kalan okuma riski: "katlanmış havlu" ve zayıf bir "sunak/masa üstü emanet" çağrışımı (haç, mum, kitap yok).

## Ölçüm (`araclar/kapak/test_seti.py`, başlık ve 11:40 rozetiyle)
| | N1 | N2 | N3 |
|---|---|---|---|
| Dosya | 1280×720, 0,14 MB | 0,24 MB | 0,12 MB |
| Harf yüksekliği | %21,5 | %24,7 | %21,5 |
| Yazı hariç en parlak bölge | x%72 y%54: yelken eteği/fener | x%77 y%87: göğüs incileri | x%74 y%53: diadem |
| Odak (yazı dahil) | 2 tepe (1. yazıda; 2./1. 0,60) | 5 tepe, 1. yüzde (x%76 y%31) | 2 tepe, 1. nesnede (x%73 y%51) |
| Rozete binen yazı | 0 | 0 | 0 |
| Rozet bölgesi (x 960–1249, y 553–689) | gövdenin altı, iskele tahtası ve sade rıhtım (odak payı %1,1) | omuz ve inciler (M'deki gibi; %6,1) | sehpa ayağı ve sarkan manto ucu (%4,4) |

## Turlar
1. **Tur 1:** N1'de gövde zeminde eriyordu, kor bandının sağında dikdörtgen kutu kenarı vardı; N2'de yüz fazla büyüktü (kemerli pano okuması), kor çizgisi masa kenarı gibiydi; N3 (tahta atılmış manto) örtülü ayakta beden okundu → **baştan**.
2. **Tur 2:** N1 gövde açık ton + ışık alan küpeşte, kor şeritlerle söndürüldü; N2 yüz küçüldü (M'nin ~1,2 katı), omuzlar girdi, kor çizgisi ince ve elips ışımalı, yazı 380 px; N3 katlanmış manto + diadem.
3. **Tur 3:** N1 gemi %8 büyüdü; N3'te diademin sarkan inci dizileri (kumaşta boncuk okunuyordu) kalktı, sarkan uç büyüdü ve okre şerit aldı.

## Doğru bilgi
- N1: gemilerin hazır olduğu Prokopios'ta (Savaşlar I.24) ve filmin ilk cümlesinde. Gece ışığı ve tek gemi üslup; kaynak "gemiler" der (çoğul).
- N2: mozaik 540'lar (isyandan sonra); "532'deki yüzü" iddiası yok. Yüz `kapak_M.jpg`'den geri kesildi (`yuz_kes.py`): kaynak aynı kamu malı Commons dosyası (`../mozaik_m/KAYNAK.md`), yeni indirme yok.
- N3: "hükümdarlık güzel bir kefendir" Prokopios'un Theodora'ya söylettiği eski bir söz; kapakta tırnak yok ama **yazı konuşmayı olmuş sayıyor** ve mecaz ("ölümü seçti" diye okunabilir; Theodora 548'e kadar yaşadı). Filmde çekince G04'te, tartışması J–K'da.
- Ölü sayısı hiçbir kapakta yok.

## Sıralamam
1. **N1 "GEMİ HAZIRDI"**: iyi üç kapağımızın kalıbına en yakın (sakin zemin, tek parlak nesne, figürsüz); vaadi filmin ilk 5 saniyesinde birebir karşılanıyor; hassasiyet riski en düşük. Zayıf yanı: "KAÇIŞ HAZIRDI" (M, K) ile aynı vaat; onlarla aynı teste girerse değişken yazı değil görüntü olur.
2. **N2 "HAYIR DEDİ"**: en güçlü durdurucu (yüz + en büyük yazı) ve kullanıcının tercihi (yüz). Studio verisi ise yüzsüz, tek nesneli kapakları öne koyuyor; ikona riski M ile aynı. M'nin yerine girerse test "yangınlı kalabalık zemin mi, sakin zemin mi" sorusunu da cevaplar.
3. **N3 "KEFENİ SEÇTİ"**: en özgün çelişki (yazı kefen diyor, görüntü taç ve mor), ama üç zaafı var: vaat ilk 5 saniyede karşılanmıyor, nesne küçük boyda "havlu yığını" kalabiliyor, yazı kaynağın konuşmasına yaslanıyor.
Test önerisi: **N1 + N2 + (K ya da M)**; üç ayrı görüntü dili, ikisi ayrı vaat.

## Emin olmadıklarım
- N2 ve N3'ün vaadinin yeni kurguda karşılandığı saniye (ses kapısından önce belli değil).
- N2'de "ikona" ve N3'te "sunak / havlu" okumaları yalnız kendi gözümle tarandı; Neon/Carbon okuması ve `rakip_akis.py` yapılmadı (ağ gerektirir).
- N3'ün katlanmış manto ve sehpası filmde birebir yok (motorun dili ve moru aynı; "kapak filmin üslubundan gelir" tavsiyesinden küçük sapma). N1'in gece tonu da filmdeki gündüz limanından koyu.
- "HAYIR DEDİ" ile "KAÇMADI" arasındaki seçim: merkezin kararı (ikisi de basılı).

## Yeniden basmak
`python3 yuz_kes.py` → `node bas.js [klasör] N1,N2,N2b,N3` (varsayılan `ara/`) → `python3 tabaka.py [adlar]` (JPG'ler + `tabaka.jpg`). `kapak_yeni.html` `kapak.html`'in kopyasıdır, sonuna `yeni.js` eklenir; `kapak.js` ve film dosyalarına dokunulmadı. `ara/` (1920 PNG'ler) iş bitince silindi.
