# Erdem Melih: sıfırdan çizilen yeni EM işareti (onuncu yön)

Kullanıcının isteği (9 Aralık): mevcut logonun tarzında, ortak tasarım becerileriyle harmanlanmış, sıfırdan bir işaret. Bu klasördeki yeni işaret, bir üst klasördeki temizlenmiş mevcut logonun **yanında ikinci seçenek** olarak duruyor; hangisinin kullanılacağına stüdyo karar verir.

## Fikir
- **Harf:** klasik Roma harfi (Cormorant Garamond 600, sitenin yazı ailesi). Mevcut logodaki gibi basamaklı dizilir: E yukarıda solda, M aşağıda sağda.
- **Bağ:** E'nin orta kolu uzayıp M'nin sol üst tırnağı olur ("köprü"); M'nin sol bacağı E'nin alt kolunun üstünden geçer. Mevcut logodaki kıvrık kuyruklardan farklı, kendi kurgusu.
- **Kuyruk (kullanıcının isteği, 9 Aralık):** E'nin sol ayağından çıkan kıvrım iki harfin altından geçer, M'nin sağ ayağının altında iğne ucuyla biter. Harflere değdiği yerde arkalarından geçer; E'nin ayağıyla birleştiği köşe yuvarlatıldı.
- **Süs:** zambak yerine iğne yıldızı. Ortada baklava, üstte ve altta iğne ucu, iki yanda dövme iğnesi gibi incelen çizgiler.
- **Becerilerden alınan:** "Monogram Luxury" (özel serif, iç içe geçen harfler, sade incelik) ve logo ölçeklenebilirlik listesi (tek renk, 32 px'de okunur, süssüz küçük sürüm).
- **Renkler:** sitenin zemini `#0B0B0C`, kemik `#E6E3DD`, pirinç `#B8956A`.
- **Yazı:** isim Cinzel 500, alt satır Cormorant SC 500 (ikisi de SIL OFL).

## Dosyalar
| Yer | Ne |
|---|---|
| `marka-rehberi.png` | rehber: fikir, kurgu çizimi, düzenler, küçük boy, kurallar, renkler, iki seçeneğin karşılaştırması |
| `svg/`, `png/` | `logo-dikey`, `logo-yatay`, `isim`, `monogram` (süslü), `monogram-yalin` (süssüz); her biri `acik`, `koyu`, `pirinc`, `siyah-seffaf`, `beyaz-seffaf`; `instagram-profil`, `instagram-profil-pirinc` |
| `favicon/` | `favicon.svg`, `.png`, `-32`, `-180`, `.ico` |
| `kaynak/` | çizim betikleri, `isaret10.svg` (işaretin kendisi), fontlar, `rehber.html` |

Adlar mevcut logonun dosyalarıyla aynı: `acik` açık zeminde koyu mürekkep, `koyu` koyu zeminde kemik.

## Küçük boy
- 32 px sekme simgesinde EM rahat okunur.
- 16 px'de harfler seçilir ama ince çizgiler silikleşir.
- Süslü işaret 120 px ve üstünde kullanılır.

## Yeniden üretmek (`kaynak/` içinde)
1. `isaret10.py`: harf kurgusu. E ve M fontTools ile shapely geometrisine çevrilir; köprü ve bacak bölgesi temiz geometriyle yeniden kurulur.
2. `sus.py`: iğne yıldızı. `kuyruk3.py`: alt kıvrım (`alt_kivrim()` varsayılanları seçilen kıvrım).
3. `python3 isaret_svg.py`: `isaret10.svg` ve `isaret10.json` dosyalarını yazar.
4. `python3 build10.py CIKTI`: bütün düzenleri üretir.

`stag.py` ve `kol.py` deneme ızgaralarıdır; `isaret10.py` yardımcı işlevlerini bunlardan alır.

## Denenip bırakılanlar
- Aynı taban çizgisinde örgü: serifler çarpıştı.
- Bitişik harf (E'nin kolları M'ye kaynar): orta kol kırpık kaldı.
- C kıvrımlı süs: mevcut logonun zambağına fazla benzedi.
- M'nin sol bacağından kıvrılan kuyruk (`kuyruk.py`): "J" gibi okundu, işaret EJM'ye döndü.
