# Erdem Melih Tattoo Studio: imza logosu

Hepsinin tek sayfada görünümü: `marka-rehberi.png`.

**Fikir:** Logo sanatçının imzası, bir ressamın tablonun köşesine attığı gibi. İmzanın altındaki çizgi sağa doğru incelir ve iğne ucu gibi sivrilerek biter. Yanında stüdyonun mevcut klasik EM monogramı durur: imza kişiyi, monogram stüdyoyu taşır. Siyah (#0E0E0E) ve kemik (#EFEBE3).

| Dosya | Ne |
|---|---|
| `imza-*` | imza + çizgi + TATTOO STUDIO (ana logo) |
| `imza-yalin-*` | yalnız imza ve çizgi (fotoğraf köşesi, filigran) |
| `imza-kucuk-*` | küçük boy kesimi: kıl çizgiler kalınlaştırılmış (kartvizit, e-posta imzası) |
| `monogram-imza-*` | mevcut EM monogramı + imza yan yana (tabela, web sitesi başlığı) |
| `monogram-*`, `instagram-profil`, `favicon/` | mevcut EM monogramı (sitedeki `header_mark.svg`, değiştirilmedi) |

Her biri açık, koyu, siyah-şeffaf, beyaz-şeffaf; `svg/` ve `png/` içinde.

**Yazılar:** İmza Mrs Saint Delafield (Alejandro Paul), alt satır Cormorant SC; ikisi de SIL Open Font License, logoda kullanımı serbest. İmza çizgisi logoya özel çizildi. Üretici: `python3 kaynak/build8.py CIKTI` (fonttools, uharfbuzz).

**Kullanım:** çevrede en az bir "E" yüksekliği boşluk. İmza ≥ 400 px / 60 mm; daha küçükte küçük kesim; 150 px altında yalnız monogram. İmza esnetilmez, eğilmez, renk ya da gölge almaz.

## Geçmiş
Yönler 1–7 git geçmişinde; karşılaştırmalar `yonler/`. Beşinci yön berber logosu gibi okundu; yedinci (Outfit, iğne uçlu M) sade ama stüdyonun estetik algısına uymadı. Kullanıcı: "imza vari olsa; mevcut logo onların estetik algısına uyuyor". Sekizinci yön bu yüzden mevcut monogramı koruyup yanına imza koyar. Alternatif imza yazıları (Herr Von Muellerhoff, Pinyon Script): `yonler/yon8-imza-secenekleri.png`.
