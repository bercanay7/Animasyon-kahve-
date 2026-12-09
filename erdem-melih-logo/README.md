# Erdem Melih Tattoo Studio: logo (mevcut logonun temizlenmiş hali)

Hepsinin tek sayfada görünümü: `marka-rehberi.png`.

**Ne yapıldı:** Stüdyonun mevcut logosu (iç içe EM, üstte süsleme; `kaynak/eski-isaret.svg`) korundu. Elle çizilip otomatik izlenmiş eski çizimin dalgalı kenarları düzeltildi, serif uçları keskinleştirildi, süsleme tam simetrik yapıldı (`kaynak/once-sonra/`). Yanına aynı Roma harfi karakterinde isim ve alt satır eklendi. Renkler sitenin değişkenleri: zemin #0B0B0C, kemik #E6E3DD, pirinç #B8956A.

| Dosya | Ne |
|---|---|
| `logo-dikey-*` | ana düzen: işaret, altında ERDEM MELİH ve TATTOO STUDIO |
| `logo-yatay-*` | işaret solda, isim sağda (site başlığı, tabela, kartvizit) |
| `isim-*` | yalnız isim ve alt satır |
| `monogram-*` | süslü işaret |
| `monogram-yalin-*` | süssüz EM (120 px altı, filigran) |
| `instagram-profil`, `instagram-profil-pirinc`, `favicon/` | profil resmi ve site sekmesi |

Renk sürümleri: açık, koyu, pirinç (siyah zeminde), siyah-şeffaf, beyaz-şeffaf; `svg/` ve `png/` içinde.

**Yazılar:** isim Cinzel, alt satır Cormorant SC (sitenin Cormorant'ıyla aynı aile); ikisi de SIL Open Font License.

**Yeniden üretmek:** `kaynak/duzle.py` eski işareti 4 kat büyüklükte okuyup (`alpha.npy`: `eski-isaret.svg`'nin 2940×3608 alfa kanalı) potrace (potracer) ile izler ve konturları köşeler sabit kalacak şekilde düzler → `isaret.svg`. `python3 kaynak/build9.py CIKTI` bütün düzenleri üretir.

## Geçmiş
Yönler 1–8 git geçmişinde, karşılaştırmalar `yonler/`. Kullanıcı: sıfırdan yönler stüdyonun estetik algısına uymadı; imza yalnız bir öneriydi; iş mevcut logodan yürümeli. Dokuzuncu yön bu yüzden mevcut işareti yeniden çizmez, temizler.

## Yeni işaret (ikinci seçenek, 9 Aralık)
Mevcut tarzda sıfırdan çizilen yeni EM işareti `yeni/` klasöründe, kendi rehberi ve bütün dosyalarıyla (`yeni/README.md`). Bu klasördeki temizlenmiş mevcut logo yerinde duruyor; ikisinden biri seçilecek.

## Dövme sürümü (üçüncü seçenek, 9 Aralık)
Yeni işaretin dövmeyle bağdaştırılmış sürümü `dovme/` klasöründe: M'nin kalın çaprazı dış çizgi ve siyah-gri nokta gölgesiyle, süsün iğnesinden mürekkep damlası (`dovme/README.md`).
