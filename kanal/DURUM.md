# Durum panosu: hangi iş nerede

Her oturumun başında `.claude/hooks/dal_durumu.sh` çalışır ve `main`'e birleşmemiş dalları listeler. Bu pano onun yanında durur: dalın adı neyi kapsıyor, iş hangi aşamada, sıradaki adım ne.

**Kural (26 Kasım):**
- Her iş parçası bitince bu tablo o oturumda güncellenir (aşama, dal, sıradaki adım).
- Video teslim edilince dalı `main`'e birleştirilir; satırda dal sütunu `main` olur.
- Biten ya da yayına giren iş "Arşiv"e iner; tablo kısa kalır.

Son güncelleme: 5 Aralık 2026 — **merkez yeni sohbete devredildi, devir notu `kanal/MERKEZ_DEVIR.md`** (Dune 9 Aralık; seri 13–25 Aralık; derleme 28 Aralık, Stanford 31 Aralık, Lale 4 Ocak, ikinci seri 7 Ocak).

## Sürmekte olan
| İş | Klasör | Dal | Aşama | Sıradaki adım |
|---|---|---|---|---|
| Dorian Gray | `dorian-gray/` | main | teslim | yayın 28 Kasım; 48. saat ve **7. gün alındı** (`analiz/2026-11-30-dorian-48saat.md`): 7. günde 5,1 B gösterim, TO %2,0, 365 görüntüleme (4/10), 0:30 %56; D2, D3 tuttu, D1 tutmadı. Kapak testi kesin kazanansız bitti (A %45 / B %54, YouTube A'yı gösteriyor) → kapak elle B'ye çevrildi (5 Aralık, kullanıcı); 14. gün TO'ya bakılır. Şeridin izi yok |
| Gılgamış | `gilgamis/` | main | teslim | yayın 2 Aralık 18:00; 48. saat 4 Aralık |
| Lale Çılgınlığı | `lale-cilginligi/` | main | teslim | **yayın 4 Ocak 2027 pazartesi 18:00** (4 Aralık: derleme 28 Aralık'a alındı, Lale bir yuva kaydı; önce 31 Aralık); hatırlatıcılar 6 Ocak (48. saat) ve 11 Ocak (7. gün). Bitiş ekranı video öğesi: Stanford |
| Frankenstein | `frankenstein/` | main | teslim | yayın 6 Aralık 18:00 (kullanıcı, 27 Kasım; şerit denemesi); 48. saat 8 Aralık. **~22. saat (7 Aralık, kullanıcı):** ~2 B gösterim, TO %1,4, izlenmenin ~%90'ı abone: havuz açıldı, paket tutmadı. **48. saat kuralı (merkez):** TO < %2 ise kapak testi durdurulur, iyi olan kapak kalır, başlık aday 3'e döner ("Frankenstein: Canavarın Adı Neden Yok?"; talepte "frankenstein canavar değil / gerçek mi" kapısı); ≥ %2 ise dokunulmaz |
| Çernobil'in çayı | `cernobil/` | main | teslim (Fable düzeltmeleriyle) | **tampon: tarihi belirsiz** (kullanıcı, 3 Aralık: seri sonrası yol merkezde planlanacak); hatırlatıcılar kapalı |
| Stanford Hapishane Deneyi | `stanford/` | main (26 Kasım birleşti) | teslim: YouTube 360 MB, telefon 93 MB | **yayın 31 Aralık perşembe 18:00** (4 Aralık: derleme 28 Aralık'a alındı; önce 28 Aralık); hatırlatıcılar 2 Ocak (48. saat) ve 7 Ocak (7. gün). Yükleme günü Dune'un bitiş ekranına eklenir |
| **Dune Mesihi** (Herbert; film 18 Aralık vizyonda; kullanıcının önerisi) | `dune-mesihi/` | main (3 Aralık birleşti, tek commit) | **teslim:** 6:27,5, YouTube 190 MB, telefon 26 MB, SRT, kapak testi A/B/F, `dune-mesihi/yayin.md`; başlık "Dune Mesihi Özeti: Paul'ün Göremediği Tek Şey"; seslendirme 9.776 kredi (kullanıcının onayı); Fable izleyici okuması: 3 engelleyici düzeldi; tahminler DM1–DM3 `analiz/tahminler.md` | **yayın 9 Aralık çarşamba 18:00**; hatırlatıcılar 11 Aralık (48. saat), 16 Aralık (7. gün). **Yükleme günü kullanıcı:** Frankenstein'ın bitiş ekranına Dune eklenir. **13 Aralık merkez:** Dune'un ikinci bitiş öğesi Sokrates. **18 Aralık merkez:** film vizyonda, talep yeniden ölçülür (kapak testi bitmişse başlık güncellenebilir) |
| Şart Shorts'ları | `shorts-sart/` | main (26 Kasım birleşti) | teslim; günlük takvim 26 Kasım – 4 Aralık, 20:00 | takvim ve ölçüm: `shorts-sart/yayin.md` |
| Topluluk gönderileri | `topluluk/` | main (26 Kasım birleşti) | hazır | 26 Kasım Dorian, 30 Kasım Gılgamış, 4 Aralık Frankenstein (28 Kasım yazıldı, `frankenstein.jpg`), 8 Aralık Lale (tarih düzeltildi); Çernobil ve Stanford gönderileri yok; `topluluk/gonderiler.md` |
| Kanal kimliği (logo, avatar, kapak) | `kanal/logo/` | main | bitti (`KIMLIK.md`); 1440p yükleme deneyi yapılmayacak (kullanıcı kararı) | Studio'ya yükleme kullanıcıda |
| Mektuplar: kanal tanıtımı (kurye, yağlıboya canlanan resim) + 3B manken aracı | `kurye/`, `araclar/manken/`, `araclar/tablo/` | `claude/3d-puppet-drawing-shader-4ca4y8` | **sürüyor** (v7, eleştiri turları) | bitince `main`'e birleşir; `CLAUDE.md`'de çakışma var, birleştirmede elle çözülür |
| **Filozofların bedeli** (5 bölüm, **13–25 Aralık, üç günde bir; 3 Aralık'ta üç gün kaydı, önüne 9 Aralık'ta Dune**) | `filozoflar/` | main | seri planı `filozoflar/seri_plani.md`, düzen `filozoflar/YONETIM.md`, okuma sesi `kanal/OKUMA_SESI.md`. **Teslim ve main'de (her biri tek commit):** Sokrates (yayın **13 Aralık pazar**; önce 10), Epiktetos (**16 Aralık çarşamba**; 9:06,8; teslim kopyaları kullanıcıya gönderildi), Seneca (**19 Aralık cumartesi**; 8:40, dosya Seneca oturumunda), Marcus Aurelius (**22 Aralık salı**; 7:54,9, 360,5 MB, dosya Marcus oturumunda `session_01DiDBPAep6Bib8SkSSLGi1s`; **4 Aralık: açılış yaması** (Gılgamış dersi): A02 yeniden okundu, "Sakın Sezarlaşma. İmparator moruna boyanma." (278 kredi, kullanıcının onayı Marcus oturumunda); yama tamam ve main'de (4 Aralık; 7:54,8, bölüm damgaları değişmedi; dikiş ve nefes ölçüldü). Kapak C (büst, otorite yüzü denemesi) 4 Aralık'ta üretildi ve kullanıcıya ayrı gönderildi; test üç kapakla (A, B, C). Merkezin açtığı kredisiz kesim oturumu (`marcus-yama`) durduruldu, birleştirilmez; yeni dosya geldi). Her biri 18:00; yükleme adımları bölümün `yayin.md`'sinde. **Aristoteles** teslim ve main'de (3 Aralık, tek commit; `session_01DiDBPDF5BMJiihxAtBtKEZ`): yayın **25 Aralık cuma 18:00**, 6:14,8, başlık "Aristoteles Kaçtı. Sokrates Kalmıştı.", kapak testi B, A, H (`kapak/HUNI.md`); Fable son okuması: hukuk/olgu yok, E02 çıktı, okuyucu sahnesi açıklamaya künye olarak taşındı (gerekçe `uretim_plani.md` §14); teslim kopyaları kullanıcıya gönderildi; **kulak denetimi kullanıcıda** (`yayin.md` listesi); tahminler AR1–AR3 `analiz/tahminler.md`'de; ölçümler 27 Aralık (48. saat) ve 1 Ocak (7. gün) | **Yükleme günlerinde merkezin bağlantı işleri:** 16 Aralık Sokrates'in bitiş ekranı ve sabit yorumu → Epiktetos (*Söylevler* I.12.23 cümlesi); 19 Aralık Epiktetos → Seneca; 22 Aralık Seneca → Marcus; 25 Aralık Marcus → Aristoteles. Oynatma listesi "Filozofların bedeli" açıldı (kullanıcı, 3 Aralık); her bölüm yükleme gününde listeye eklenir |
| **Filozofların bedeli: derleme** (beş bölüm tek video, ~40 dk; kullanıcının önerisi) | `filozoflar/derleme/` | `filozof-derleme` (main, 3 Aralık birleşti, tek commit; sohbet `session_01DiDBPD6wmLgr4ner5CHKhA`) — **teslim edildi 3 Aralık:** 43:00,7, YouTube H.265 396,5 MiB, telefon 88 MiB, kapak testi A/B/C (C: beş gerçek portre, kullanıcının önerisi, 4 Aralık; DR4), `filozoflar/derleme/yayin.md`; başlık "Filozoflar Fikirleri İçin Ne Ödedi?"; tahminler DR1–DR3; hatırlatıcılar 30 Aralık (48. saat), 4 Ocak (7. gün); bitiş ekranı 28 Aralık–7 Ocak Sisifos, **7 Ocak merkezin bağlantı işi: büyük öğe → ikinci serinin ilk bölümü** | plan `filozoflar/DERLEME.md`; yayın **28 Aralık pazartesi 18:00** (4 Aralık, kullanıcının önerisi: seri biter bitmez, yılbaşı haftası; önce 4 Ocak) | merkez Aristoteles main'e girince (en geç 21 Aralık) derleme sohbetini açar; teslim edildi |
| **İkinci seri: planlama** | `seri-2/` | `seri-2-plan` | brif `seri-2/BRIEF.md` (3 Aralık); sohbet açıldı (`session_01DiDBPCbHZnzvvoHzM1mWau`) | kısa liste; seçim önerisi en geç 19 Aralık (Sokrates 15, Epiktetos 18 Aralık verisiyle); ilk bölüm **7 Ocak** (3 Aralık: üç gün kaydı), üç günde bir; önde giden aday Odysseia |
| Mit serisi | yok (plan) | — | **bekletildi (3 Aralık)**: yerine filozof serisi. Güçlü bölümler (Pandora, Psyche, Oidipus, Odysseus) tekil ya da ikinci seri olarak kalır; Pandora açılış kararı ve Medusa notları `analiz/2026-12-03-seri-adaylari.md` | — |
| Shorts S5: Shorts'a özel seslendirme + yeni ilk kare (Gılgamış) | `shorts-sart/` | yeni sohbette (27 Kasım, kullanıcı başlatacak) | sırada | ölçüt izlemeye devam eden ≥ %55, tutmazsa Shorts'a ara; kredi onayı üretimden önce; yayın Gılgamış'tan 2–3 gün sonra |
| **Gılgamış Shorts'u sonucu + Sokrates Shorts'u (yineleme)** | `shorts-sart/`, `filozoflar/sokrates/` | main (6 Aralık birleşti; dal `filozof-sokrates`) | Gılgamış "Yedi Ekmek": izlemeye devam eden **%60,5**, 1,7 B, 2 abone (S3 tuttu, 6 Aralık) | **Sokrates Shorts'u teslim (6 Aralık):** 38,4 sn, kredisiz, kullanıcıya gönderildi, paket `shorts-sart/sokrates/yayin.md`; yayın **15 Aralık 20:00** (kullanıcı yükler); S6 ≥ %55 tutarsa kalıp her filmde varsayılan olur |

| Doğrulama düzeni (3 Aralık; "10 kat hırs" yazısından) | `kanal/IMKANSIZ.md`, `kanal/KURAL_DENETIMI.md`, `kanal/KAPAK_SISTEMI.md` → Kapak hunisi | main | kuruldu | Aristoteles kapağında huni (KH1); her 48. saat ölçümü `KURAL_DENETIMI.md` sinyal satırını doldurur; genel kural kontrolü 10 Ocak 2027; İMKANSIZ yeniden deneme 3 Mart 2027 |
| Kapak biçimi testi K1–K3 (kanıt nesnesi mi, eylem mi?) | `analiz/tahminler.md` | main (3 Aralık birleşti) | tahmin yazıldı (2 Aralık) | Frankenstein ve Sokrates (SK3) testleriyle doldurulur; Çernobil ve Stanford tampona alındı, K1–K2 onlar yayınlanınca |

| Talep aracına outlier satırı (Hook Kütüphanesi araştırmasından; 5 Aralık) | `araclar/talep/talep.py`, `analiz/2026-12-05-hook-kutuphanesi.md` | main | bitti; dış bilgi (kullanıcı, 5 Aralık): iş akışına ve ölçüte girmez, `--outlier` ile isteğe bağlı | birleşti (5 Aralık) |

| Şerit kararı (kullanıcının 5 Aralık sorusu: "YouTube niye bizi göstermiyor?") | `analiz/tahminler.md` Ş1–Ş2, filozof bölümlerinin 48. saat notları | main | bekliyor | **21 Aralık** (Seneca'nın 48. saatinden sonra, hatırlatıcı kurulu): seri bölümden bölüme gösterim, önerilende kendi videolarımız ve abone payıyla kanalı besliyor mu? Besliyorsa Stanford/Lale yerine seri-2'yi derlemenin hemen ardına almak tartılır |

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
