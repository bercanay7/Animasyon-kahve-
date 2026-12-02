# Durum panosu: hangi iş nerede

Her oturumun başında `.claude/hooks/dal_durumu.sh` çalışır ve `main`'e birleşmemiş dalları listeler. Bu pano onun yanında durur: dalın adı neyi kapsıyor, iş hangi aşamada, sıradaki adım ne.

**Kural (26 Kasım):**
- Her iş parçası bitince bu tablo o oturumda güncellenir (aşama, dal, sıradaki adım).
- Video teslim edilince dalı `main`'e birleştirilir; satırda dal sütunu `main` olur.
- Biten ya da yayına giren iş "Arşiv"e iner; tablo kısa kalır.

Son güncelleme: 3 Aralık 2026.

## Sürmekte olan
| İş | Klasör | Dal | Aşama | Sıradaki adım |
|---|---|---|---|---|
| Dorian Gray | `dorian-gray/` | main | teslim | yayın 28 Kasım; 48. saat alındı (`analiz/2026-11-30-dorian-48saat.md`): 3,9 B gösterim ama TO %1,5, 0:30 %53; D3 tuttu (somut kuyruk dümdüz). kapak testi A %40 / B %59 (sürüyor). 7. gün 5 Aralık |
| Gılgamış | `gilgamis/` | main | teslim | yayın 2 Aralık 18:00; 48. saat 4 Aralık |
| Lale Çılgınlığı | `lale-cilginligi/` | main | teslim | yayın 10 Aralık 18:00 (27 Kasım: Frankenstein'la yer değiştirdi); 48. saat 12 Aralık |
| Frankenstein | `frankenstein/` | main | teslim | yayın 6 Aralık 18:00 (kullanıcı, 27 Kasım; şerit denemesi); 48. saat 8 Aralık |
| Çernobil'in çayı | `cernobil/` | main | teslim (Fable düzeltmeleriyle) | yayın 14 Aralık 18:00 (öneri); 48. saat 16 Aralık |
| Stanford Hapishane Deneyi | `stanford/` | main (26 Kasım birleşti) | teslim: YouTube 360 MB, telefon 93 MB | yayın 18 Aralık 18:00 (öneri); `stanford/yayin.md` |
| Şart Shorts'ları | `shorts-sart/` | main (26 Kasım birleşti) | teslim; günlük takvim 26 Kasım – 4 Aralık, 20:00 | takvim ve ölçüm: `shorts-sart/yayin.md` |
| Topluluk gönderileri | `topluluk/` | main (26 Kasım birleşti) | hazır | 26 Kasım Dorian, 30 Kasım Gılgamış, 4 Aralık Frankenstein (28 Kasım yazıldı, `frankenstein.jpg`), 8 Aralık Lale (tarih düzeltildi); Çernobil ve Stanford gönderileri yok; `topluluk/gonderiler.md` |
| Kanal kimliği (logo, avatar, kapak) | `kanal/logo/` | main | bitti (`KIMLIK.md`); 1440p yükleme deneyi yapılmayacak (kullanıcı kararı) | Studio'ya yükleme kullanıcıda |
| Mektuplar: kanal tanıtımı (kurye, yağlıboya canlanan resim) + 3B manken aracı | `kurye/`, `araclar/manken/`, `araclar/tablo/` | `claude/3d-puppet-drawing-shader-4ca4y8` | **sürüyor** (v7, eleştiri turları) | bitince `main`'e birleşir; `CLAUDE.md`'de çakışma var, birleştirmede elle çözülür |
| **Filozofların bedeli** (5 bölüm, 26 Aralık – 11 Ocak) | `filozoflar/` | main (plan) | seri seçildi (kullanıcı, 3 Aralık): Sokrates · Epiktetos · Seneca · Marcus Aurelius · Aristoteles (Diyojen yedek: düzeltilmiş ölçümde zayıf kapı); plan `filozoflar/seri_plani.md` | **Sokrates** (`session_01DiDBPBTQ2ahgEiFsDXxE9m`, dal `filozof-sokrates`): **K2 geçti (3 Aralık)**: başlık "Sokrates Hiç Kitap Yazmadı. Geriye Ne Kaldı?", kapak A "KAÇABİLİRDİ. KAÇMADI." / B "BU ADAM ORADA YOKTU"; senaryo 96 segment ~10,5 dk, Fable'ın 5 engelleyicisi düzeltildi, seslendirme bitti (21.132 kredi, film 12:44; mahkeme 2:06, B05 Delfi kesimi değerlendiriliyor); sıradaki K3 üslup (kırmızı figür → ölümden sonra beyaz zeminli lekythos). Düzen: `filozoflar/YONETIM.md`. Epiktetos sohbeti Sokrates K2'yi geçince açılır |
| Mit serisi | yok (plan) | — | **bekletildi (3 Aralık)**: yerine filozof serisi. Güçlü bölümler (Pandora, Psyche, Oidipus, Odysseus) tekil ya da ikinci seri olarak kalır; Pandora açılış kararı ve Medusa notları `analiz/2026-12-03-seri-adaylari.md` | — |
| Shorts S5: Shorts'a özel seslendirme + yeni ilk kare (Gılgamış) | `shorts-sart/` | yeni sohbette (27 Kasım, kullanıcı başlatacak) | sırada | ölçüt izlemeye devam eden ≥ %55, tutmazsa Shorts'a ara; kredi onayı üretimden önce; yayın Gılgamış'tan 2–3 gün sonra |

| Kapak biçimi testi K1–K3 (kanıt nesnesi mi, eylem mi?) | `analiz/tahminler.md` | main (3 Aralık birleşti) | tahmin yazıldı (2 Aralık) | Frankenstein, Çernobil, Stanford kapak testleri bitince doldurulur |

## Yayında (ölçüm bekleyen)
| Video | Yayın | Ölçüm |
|---|---|---|
| Narkissos | 24 Kasım | 48. saat ve 4. gün alındı (`analiz/2026-11-26-narkissos-48saat.md`): tutma en iyi (%48,4, 0:30 %66), gösterim 2,8 B'de durdu; "Önemli an" kapağın vaadi (3:13–5:01). Bitiş ekranına Dorian eklendi (28 Kas, listenin yerine); 7. gün 1 Aralık |

## Video arşivi
Bitmiş videolar depoda tutulmaz (27 Kasım). Her teslimden sonra kullanıcı YouTube kopyasını Google Drive'daki "Zaman Kuryesi / teslim" klasörüne atar; YouTube'un sakladığı dosya yeniden sıkıştırılmış kopyadır, yüklenen dosya değil. Depodan çıkarılan eski çıktılar git geçmişinde: `kanal/arsiv/cikarilan_videolar_2026-11-27.md`.

## Kanalla ilgisiz dallar
`.claude/hooks/dal_yoksay.txt` içindekiler (Navitas, spa listesi, Erdem Melih). Kanca bunları listelemez; `CLAUDE.md` gereği dokunulmaz.

## Arşiv
Yayına girmiş eski videolar ve dersleri: `kanal/DERSLER.md`, `kanal/OLCUTLER_GECMIS.md`.
