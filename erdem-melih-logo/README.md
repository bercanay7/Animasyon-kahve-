# Erdem Melih Tattoo Studio: logo

Hepsinin tek sayfada görünümü: `marka-rehberi.png`.

**Fikir:** Harfler bu logo için tek tek çizildi, hazır font değil: kalın dikeyler, kıl inceliğinde yataylar. Tek ayrıntı her şeyi taşıyor: M'nin ortası taban çizgisinin altına iner, iğne ucu gibi sivrilir. İsimde iki kez, EM monogramında bir kez görünür. Renk yok; siyah (#111111) ve kemik (#EFECE6).

| Klasör | Ne |
|---|---|
| `svg/`, `png/` | `logo-*` tek satır ana logo, `logo-dikey-*` monogram + isim, `monogram-*` EM. Her biri açık, koyu, siyah-şeffaf, beyaz-şeffaf. |
| `png/instagram-profil.png` | 1080×1080, daire kırpmaya göre |
| `favicon/` | site sekmesi: `.ico`, 180 px iPhone, SVG (küçük boy için kalın kesim) |
| `kaynak/` | `harf.py` harflerin geometrisi; üretici `python3 kaynak/build5.py CIKTI` |

Alt satır yazısı Tenor Sans (SIL Open Font License).

## Küçük kesim (9 Aralık)
Tasarım skill'lerinin (ui-ux-pro-max `design`/`brand`) logo kontrol listesiyle denetlendi:
- `logo-kucuk-*`: kartvizit, e-posta imzası, damga için (120–400 px, 30–60 mm). Kıl çizgileri ve iğne ucu kalınlaştırıldı; ana logonun ince çizgileri bu boyda kayboluyordu.
- Koruma alanı: çevrede en az bir M yüksekliği boşluk. Ana logo ≥ 400 px / 60 mm, monogram ≥ 24 px.
- Rehberin gövde yazısı Instrument Sans (SIL OFL 1.1): Tenor Sans'ın küçük "ı" harfi noktalı çiziliyor (fontun hatası); Tenor yalnız büyük harfle kullanılır.
- Denenip bırakılan: 32 px için daha kalın favicon (M "V" okunuyordu); mevcut favicon kaldı. Skill'in önerdiği altın renk alınmadı: siyah-gri gerçekçilik işine tek renk uyuyor.
