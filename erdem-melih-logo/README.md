# Erdem Melih Tattoo Studio: logo

Hepsinin tek sayfada görünümü: `marka-rehberi.png`.

**Fikir:** Harfler bu logo için tek tek çizildi, hazır font değil. Kalın dikeyler ortada hafifçe bel verir; kıl inceliğindeki kollar gövdeye küçük bir kavisle bağlanır, uçlarında ince bir mahmuz taşır. Tek ayrıntı her şeyi taşıyor: M'nin ortası taban çizgisinin altına iner, iğne ucu gibi içbükey sivrilir. İ'nin noktası aynı ucun baklavası. Renk yok; siyah (#111111) ve kemik (#EFECE6).

| Klasör | Ne |
|---|---|
| `svg/`, `png/` | `logo-*` tek satır ana logo, `logo-dikey-*` monogram + isim, `monogram-*` EM, `muhur-*` yuvarlak mühür, `logo-kucuk-*` küçük boy kesimi. Her biri açık, koyu, siyah-şeffaf, beyaz-şeffaf. |
| `png/instagram-profil.png` | 1080×1080, daire kırpmaya göre |
| `favicon/` | site sekmesi: `.ico`, 180 px iPhone, SVG (küçük boy için kalın kesim) |
| `kaynak/` | `harf5.py` harflerin geometrisi; üretici `python3 kaynak/build6.py CIKTI` (gerekenler: shapely, fonttools, uharfbuzz); rehber `rehber.html` |

Alt satır yazısı Tenor Sans (SIL Open Font License).

## Küçük kesim (9 Aralık)
Tasarım skill'lerinin (ui-ux-pro-max `design`/`brand`) logo kontrol listesiyle denetlendi:
- `logo-kucuk-*`: kartvizit, e-posta imzası, damga için (120–400 px, 30–60 mm). Kıl çizgileri ve iğne ucu kalınlaştırıldı; ana logonun ince çizgileri bu boyda kayboluyordu.
- Koruma alanı: çevrede en az bir M yüksekliği boşluk. Ana logo ≥ 400 px / 60 mm, monogram ≥ 24 px.
- Rehberin gövde yazısı Instrument Sans (SIL OFL 1.1): Tenor Sans'ın küçük "ı" harfi noktalı çiziliyor (fontun hatası); Tenor yalnız büyük harfle kullanılır.
- Denenip bırakılan: 32 px için daha kalın favicon (M "V" okunuyordu); mevcut favicon kaldı. Skill'in önerdiği altın renk alınmadı: siyah-gri gerçekçilik işine tek renk uyuyor.

## Beşinci kesim (9 Aralık): daha özenli çizim
Kullanıcı "daha özenli" istedi. Fikir aynı kaldı, çizim inceltildi:
- Dikeyler ortada %8 bel verir; kollar gövdeye 2,6 birimlik kavisle bağlanır (harf başına morfolojik kapama, shapely).
- E ve L kollarının ucunda içbükey mahmuz; E'nin orta kolu kısa ve optik ortanın biraz üstünde.
- M'nin çaprazları düz üçgen değil, içbükey sivrilen iğne.
- İ'nin noktası baklava: iğne ucunu tekrar eder; mühürde yan ayraç olarak da kullanılır.
- Aralık optik: düz kenar, yuvarlak kenar (D) ve açık kenar (E, L, R) için ayrı yan boşluk.
- Yeni: `muhur-*` yuvarlak mühür (damga, ambalaj, kapı camı); 35 mm / 300 px altında kullanılmaz.
- Önceki kesim (`harf.py`, `build5.py`) git geçmişinde.
