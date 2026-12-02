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
| Lale Çılgınlığı | `lale-cilginligi/` | main | teslim | **tampon (3 Aralık): tarihsiz**; seri öne çekildi. Yayın tarihi seriden sonra verilir; tarih verilince 48. saat hatırlatıcısı yeniden kurulur |
| Frankenstein | `frankenstein/` | main | teslim | yayın 6 Aralık 18:00 (kullanıcı, 27 Kasım; şerit denemesi); 48. saat 8 Aralık |
| Çernobil'in çayı | `cernobil/` | main | teslim (Fable düzeltmeleriyle) | **tampon (3 Aralık): belirsiz süre ertelendi** (kullanıcının önerisi) |
| Stanford Hapishane Deneyi | `stanford/` | main (26 Kasım birleşti) | teslim: YouTube 360 MB, telefon 93 MB | **tampon (3 Aralık): tarihsiz**; seri sonrası 26 Aralık tampon yeri |
| Şart Shorts'ları | `shorts-sart/` | main (26 Kasım birleşti) | teslim; günlük takvim 26 Kasım – 4 Aralık, 20:00 | takvim ve ölçüm: `shorts-sart/yayin.md` |
| Topluluk gönderileri | `topluluk/` | main (26 Kasım birleşti) | hazır | 26 Kasım Dorian, 30 Kasım Gılgamış, 4 Aralık Frankenstein (28 Kasım yazıldı, `frankenstein.jpg`), 8 Aralık Lale (tarih düzeltildi); Çernobil ve Stanford gönderileri yok; `topluluk/gonderiler.md` |
| Kanal kimliği (logo, avatar, kapak) | `kanal/logo/` | main | bitti (`KIMLIK.md`); 1440p yükleme deneyi yapılmayacak (kullanıcı kararı) | Studio'ya yükleme kullanıcıda |
| Mektuplar: kanal tanıtımı (kurye, yağlıboya canlanan resim) + 3B manken aracı | `kurye/`, `araclar/manken/`, `araclar/tablo/` | `claude/3d-puppet-drawing-shader-4ca4y8` | **sürüyor** (v7, eleştiri turları) | bitince `main`'e birleşir; `CLAUDE.md`'de çakışma var, birleştirmede elle çözülür |
| **Filozofların bedeli** (5 bölüm, **10–22 Aralık, üç günde bir**; 3 Aralık öne çekildi) | `filozoflar/` | main | seri planı `filozoflar/seri_plani.md`, düzen `filozoflar/YONETIM.md`. **Sokrates: teslim, main'e birleşti (3 Aralık)**: yayın **10 Aralık perşembe** 18:00, `filozoflar/sokrates/yayin.md`; 48. saat 12 Aralık | **Epiktetos** sohbeti açıldı (`session_01DiDBP9n9qRLqG2avofr9B2`; brif `filozoflar/epiktetos/BRIEF.md`, dal `filozof-epiktetos`, yayın 13 Aralık, K4 en geç 11 Aralık); **Seneca** brifi yazıldı (`filozoflar/seneca/BRIEF.md`, yayın 16 Aralık, K4 en geç 14 Aralık), sohbeti açıldı (`session_01DiDBPDMXccq6yGpHuTobuf`, dal `filozof-seneca`); **Marcus Aurelius** brifi yazıldı (`filozoflar/marcus/BRIEF.md`, yayın 19 Aralık, K4 en geç 17 Aralık), sohbeti açıldı (`session_01DiDBPAep6Bib8SkSSLGi1s`, dal `filozof-marcus`); durum 3 Aralık: Epiktetos K2 geçti, seslendirildi (14.927 kredi), K3 tur 2 geçti (iki kapakta küçük düzeltme: A'da ayak ve gülümseme okunsun; B'de ostrakon pişmiş toprak + kırık çizgisi, yazı ile figür arası ≥ 30 px), K4'te · **Seneca: teslim, main'e birleşti (3 Aralık, sıkıştırılmış birleştirme)**: yayın 16 Aralık çarşamba 18:00, `filozoflar/seneca/yayin.md`, teslim dosyası 8:40, 353 MiB (yalnız Seneca oturumunun konteynerinde; kullanıcıya oradan gönderilir); 48. saat 18 Aralık · Marcus K2 geçti (rev6, kullanıcının okuması: göz defter ve onu okuyan biz), K3 geçti; **seslendirme durdu (3 Aralık): ElevenLabs kotası bitti, hesapta 253 kredi; Marcus ~13.970 + Aristoteles ~14.000 gerekiyor. Kullanıcı 3 Aralık'ta kredinin geldiğini bildirdi; Marcus seslendirmesi kullanıcının onayıyla başlayacak; Marcus'un seslendirmesi en geç ~14 Aralık'ta yapılmazsa 19 Aralık tutmaz, seri üç gün kayar**; **Aristoteles** brifi yazıldı (`filozoflar/aristoteles/BRIEF.md`, yayın 22 Aralık, K4 en geç 20 Aralık, dal `filozof-aristoteles`), sohbeti açıldı (`session_01DiDBPDF5BMJiihxAtBtKEZ`, takvim üç günlük aralığa geçince öne alındı); K1 geçti (3 Aralık): kullanıcının okuması kaçan Aristoteles + yazı/eylem çelişkisi, başlık "Aristoteles Kaçtı. Sokrates Kalmıştı.", Kişōtenketsu; K2'de; seri motoru `filozoflar/sokrates/lib/`. Epiktetos K2 geçti (3 Aralık): göz Epaphroditos, başlık "Epiktetos'un Bacağını Efendisi mi Kırdı?", senaryo 76 segment ~8,5 dk, kredi ~15.050 kullanıcı onayında. **13 Aralık'ta:** Sokrates'in sabit yorumuna *Söylevler* I.12.23 cümlesi + Epiktetos bağlantısı (merkez) |
| Mit serisi | yok (plan) | — | **bekletildi (3 Aralık)**: yerine filozof serisi. Güçlü bölümler (Pandora, Psyche, Oidipus, Odysseus) tekil ya da ikinci seri olarak kalır; Pandora açılış kararı ve Medusa notları `analiz/2026-12-03-seri-adaylari.md` | — |
| Shorts S5: Shorts'a özel seslendirme + yeni ilk kare (Gılgamış) | `shorts-sart/` | yeni sohbette (27 Kasım, kullanıcı başlatacak) | sırada | ölçüt izlemeye devam eden ≥ %55, tutmazsa Shorts'a ara; kredi onayı üretimden önce; yayın Gılgamış'tan 2–3 gün sonra |

| Kapak biçimi testi K1–K3 (kanıt nesnesi mi, eylem mi?) | `analiz/tahminler.md` | main (3 Aralık birleşti) | tahmin yazıldı (2 Aralık) | Frankenstein ve Sokrates (SK3) testleriyle doldurulur; Çernobil ve Stanford tampona alındı, K1–K2 onlar yayınlanınca |

| Van Gogh | yok | — | **depoda kaydı yok** (başka bir sohbette konuşulmuş olabilir); 3 Aralık: tarihsiz ertelendi | konu yeniden açılınca talep kontrolüyle başlar |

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
