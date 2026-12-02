# Durum panosu: hangi iş nerede

Her oturumun başında `.claude/hooks/dal_durumu.sh` çalışır ve `main`'e birleşmemiş dalları listeler. Bu pano onun yanında durur: dalın adı neyi kapsıyor, iş hangi aşamada, sıradaki adım ne.

**Kural (26 Kasım):**
- Her iş parçası bitince bu tablo o oturumda güncellenir (aşama, dal, sıradaki adım).
- Video teslim edilince dalı `main`'e birleştirilir; satırda dal sütunu `main` olur.
- Biten ya da yayına giren iş "Arşiv"e iner; tablo kısa kalır.

Son güncelleme: 2 Aralık 2026.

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
| Mit serisi (8 bölüm, 26 Aralık – 23 Ocak) | yok (plan) | — | plan onaylandı (28 Kasım): Medusa · Pygmalion · Odysseus · Psykhe · Pandora · Truva atı · Midas · Oidipus; plan belgesi https://claude.ai/artifact/EL8Q7Jnobb537eFQbWxMLu, talep `analiz/2026-11-28-seri-talep.md` | seri onayı 13 Aralık şerit hükmüne bağlı; sonra Medusa için kullanıcının fikri ve paketleme taslağı (doygunluk ölçüsü, 3 Aralık: Medusa doygunluğa en yakın, Pandora'da yer var; açılış Medusa-ayrışan açı mı Pandora mı, 13 Aralık'ta karar; Medusa uyarısı, 2 Aralık: "yanlış bilinen gerçek hikâye" açısı Türkçede 809 B izlenmeyle alınmış; okuyucu ve kapak ondan ayrışmalı, `analiz/2026-12-02-hikaye-ve-kapak-formatlari.md`; iki kapaktan biri `kanal/KAPAK_DERSLERI.md` "100 kapak biçimi" uyarlamalarından; uretim_plani.md'ye duygu eğrisi ve paylaşım cümlesi, 2 Aralık) |
| Shorts S5: Shorts'a özel seslendirme + yeni ilk kare (Gılgamış) | `shorts-sart/` | yeni sohbette (27 Kasım, kullanıcı başlatacak) | sırada | ölçüt izlemeye devam eden ≥ %55, tutmazsa Shorts'a ara; kredi onayı üretimden önce; yayın Gılgamış'tan 2–3 gün sonra |

| Kapak biçimi testi K1–K3 (kanıt nesnesi mi, eylem mi?) | `analiz/tahminler.md` | `claude/youtube-thumbnail-formats-380n0l` (main'e birleşmeyi bekliyor) | tahmin yazıldı (2 Aralık) | Frankenstein, Çernobil, Stanford kapak testleri bitince doldurulur |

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
