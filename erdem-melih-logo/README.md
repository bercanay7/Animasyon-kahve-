# Erdem Melih Tattoo Studio: logo

Black & grey realizm stüdyosu için logo (erdemmelihstudio.com). Bütün dosyaların tek sayfada görünümü: `marka-rehberi.png`.

**Fikir:** realizm gölgelemesinin ilk çalışması olan küre. Işık sol üstten geliyor, gölge yalnız noktalarla (dotwork) işlenmiş, gölge tarafının kenarında yansıyan ışık var. Monogram EM, isim Cormorant Garamond SemiBold, alt satır Archivo. Renkler sitenin kendi renkleri.

Koyu sürümde noktalar ışığı, açık sürümde gölgeyi çizer. İki sürümde de ışık aynı yerden gelir.

| Klasör | Ne |
|---|---|
| `svg/` | vektör: amblem, dikey logo, yatay logo, yalnız yazı. Her biri koyu, açık, siyah-şeffaf ve beyaz-şeffaf. Yazılar yola çevrildi, font gerekmez. |
| `png/` | aynı dosyalar 2 kat çözünürlükte; `instagram-profil.png` 1080×1080, daire kırpmaya göre |
| `favicon/` | site sekmesi için: `favicon.ico` (16/32/48), `favicon-180.png` (iPhone), `favicon.svg`. Küçükte noktalar griye döndüğü için favicon yalnız halka ve monogramdır. |
| `kaynak/` | üretici: `python3 kaynak/build.py CIKTI` (fonttools, uharfbuzz, Pillow, Playwright gerekir). Noktalar tohumlu üretilir, her seferinde aynı çıkar. |

Renkler: zemin #0B0B0C · fildişi #E6E3DD · pirinç #B8956A (yalnız halka ve çizgi) · açık zemin #F3F0EA.

Fontlar SIL Open Font License altındadır (Cormorant Garamond, Archivo). Logoda kullanılmaları ve yola çevrilmeleri serbesttir.
