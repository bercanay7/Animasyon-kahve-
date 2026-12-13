# Yapım turu 13: B–D animatiği v1 (P011–P044, 31,45–184,70 sn)

Tarih: 13 Aralık 2026.

## Hat
- **`test/film/film.html`:** tam film sayfası.
  - Kanca `../kanca/sahne.js`'ten aynen gelir.
  - Öteki bölümler `sahne_b.js`, `sahne_c.js`, `sahne_d.js` dosyalarında.
  - `?bas=&son=` ile bölüm render'ı; ölçüm araçları aralığın zamanını görür.
- **`ortak.js` `pf()`:** planı `zaman/film.js`'ten (birleşmiş liste, gerçek zaman) kurar.
  - Eylem adı çapa sözcüğüne en uzun ortak önekle eşlenir. İlk 4 harfle eşleme `kitapta`/`kitabı`yı karıştırıyordu.
  - Kamera anahtarları kesir ya da `@eylem±sn`.
- **İş bölümü:**
  - B (10 plan) benim.
  - C (8) ve D (15) iki alt ajanın (Opus). Her biri kendi içinde 3–4 render, eleştiri ve düzeltme turu yaptı.
  - Ajanların bulguları iddia; karede doğruladım (`kareler/13/bd_planlar.jpg`, plan başına tek kare).
- **Ortak kütüphane:** dokunulmadı. Ajanların önerdiği yardımcılar (`D_ust`, `D_kisi`, `C_kiz` kısa manto, `C_HAR` harita) şimdilik bölüm dosyalarında.

## B (benim)
- **P011:** çelenkli başlar arkadan, yakından genişe çekilme.
- **P012:** baba yatar (Sabit 4, `yan` .25), ayı ize döner.
- **P013:** anne, üvey baba, rüşvet; kafes kapısına itme.
- **P014:** şehir silueti ve tribünden tribün dibine iniş; Yeşiller ve Maviler etiketleri.
- **P016:** kızlardan Maviler ve kafese tek yanal kayma (dünya 5600 px).
- **P019a:** Theodora adıyla kalkar.
- **P019b:** Gizli Tarih kaydı öğretilir.
- **P020:** kodeks, kalem, damla.
- **P021:** iki flama, gölge kâğıdı.
- **Kendi turlarımda düzeltilenler:**
  - tribün kalabalığı kutu bloktan dağınık baş-omuz sırasına (saf okuması);
  - P011 kadrajı;
  - çocuk atkısı mor çiziliyordu, artık ton (Sabit 2);
  - flamalar küçüldü, çizgili olanlar kırlangıç kuyruklu (pankart okuması).

## C (alt ajan): öne çıkan kararlar
- **P026–P028 harita:** coğrafya doğru tutuldu (başkent sağ üst, Libya sol alt). cekim.md'deki yön tarifinden sapma; doğru bilgi esnemez.
- **P025:** kodeks ipi eğik; yatay ip ile dikey sırt şeridi haç kuruyordu.
- **P026–P027:** figür pruvada, serenin yüksek ucunun altında. Alçak serenin altında darağacı okunuyordu.

## D (alt ajan): öne çıkan kararlar
- **P039 `ölüyor`:** `KAGIT.yat`.
- **P043 `taç`:** kurdele söner, manto yarı değerden gelir. 1 NİSAN 527 damgası `trBuyuk` ile.
- **P044:** manto tam değer.
- **Hale riski:** P033'te başın arkasındaki ışık kalktı; P043 ve P044'te başların arkasında kemer yok.
- **Ortak kütüphane hatası (not):** `R.kisi`, Jüstinyen dışındaki erkeğin `tac532` taşını VURGU (mor) ile boyuyor. D bunu yerel `D_kisi` ile aşıyor. Ortak düzeltme önerisi merkeze.

## Ölçüm (v1, `olc.py`)
- **Senkron:** ±0,2 sn içinde 45/66, ortalama mutlak fark 0,20 sn.
- **Donma ve eylemsizlik:** donma yok; eylemsiz en uzun aralık 2,68 sn (P042–P043 dolayı).
- **Tempo:** ortalama plan 4,79 sn; 10 sn'de 6,1 eylem.
- **"Ardışık aynı ölçek" (P013, P016):** ölçüm yanılgısı. Araç birleşik planın yalnız başlangıç ölçeğine bakıyor; P012 orta → geniş biter, P014 geniş → orta biter.

## Eleştiri (benim gördüğüm; Neon okumasından önce)
- **P019a:** kalkış oturuştan duruşa sıçrıyor (iki evre); ara poz yok.
- **P011:** tribünün "kızlara dönüşü" yalnız sıraların aşağı kaymasıyla veriliyor, zayıf.
- **P016:** Yeşil yürüyenler kızlara göre büyük; kızlar uzakta küçük.
- **P028:** harita çok boş, figür ve fener küçük.
- **P044:** Theodora locada küçük, kızın kesiği altta daha küçük. İki ölçek bir karede okunuyor mu?
- **C sahne yılları:** kısa manto D'de imparatorluk mantosuyla aynı biçimde (D raporu). Kalçaya inen kısa manto görünmüyor.
