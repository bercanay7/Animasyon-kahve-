# izle: Gemini 4 Neon / Carbon ve Antigravity CLI araştırması (12 Aralık 2026)

Kapsam: yalnız açık web kaynakları okundu; hiçbir yere giriş yapılmadı, bir şey gönderilmedi.
- **[Resmî]**: Google belgesi, Google blogu, model kartı ya da Antigravity değişiklik günlüğü.
- **[Resmî depo]**: `google-antigravity/antigravity-cli` GitHub sürüm notları ve issue'ları. Bunlar resmî depoda ama issue içerikleri kullanıcı iddiasıdır.
- **[Anekdot]**: blog, forum ya da tek kişinin denemesi.
- **Erişilemeyenler:** Reddit (bu ajanın kullanıcı ajanına kapalı: arama da `.json` uç noktası da 403 verdi). X/Twitter'da konuyla ilgili işe yarar gönderi bulunamadı. Hacker News'te Neon başlıklarında video ya da ses üzerine somut ölçüm çıkmadı.

---

## Bizim için uygulanabilir öneriler

`izle.sh` ve istemler için, önem sırasıyla:

1. **Antigravity CLI'den kare hızı ya da çözünürlük ayarlanamıyor; yavaşlatma doğru yol.**
   - `read_file` yalnız `Path`, `StartLine`, `EndLine`, `ByteOffset` alıyor; `Fps`, `StartOffset` gibi argümanlar "invalid arguments" ile reddediliyor.
   - Video 1 kare/sn ve düşük çözünürlükte (~60 token/kare) örnekleniyor.
   - Kaynak: [issue #2057](https://github.com/google-antigravity/antigravity-cli/issues/2057) (açık, 30 Kasım, agy 1.5.20 üzerinde). Bu bir kullanıcı ölçümü; Google yanıt vermemiş.
   - Aynı issue'nun yazarı bizim bulduğumuz yolu doğruluyor: N kat yavaşlatma etkin N kare/sn veriyor (4 katta denemiş).
   - `settings.json` anahtarı, bayrak, eğik çizgi komutu ya da istem kalıbı yok. `--input-format stream-json` yalnız `text` bloğu kabul ediyor ([headless belgesi](https://antigravity.google/docs/cli/headless.md)). `@dosya` içerik değil yalnız yol gönderiyor ([mentions belgesi](https://antigravity.google/docs/at-mentions/?tab=cli)).
   - Sonuç: `yavas.sh` kalır.

2. **Yavaş kesitte bölmeyi modele değil betiğe yaptır.**
   - `istem_kayma.txt` farkı modelin 4'e bölmesini istiyor. Bunun yerine model yavaş videodaki ham zamanları `MM:SS` (yavaşlatılmışta `MM:SS.s`) olarak listelesin; bölmeyi ve ortalamayı betik yapsın.
   - Belgelerdeki biçim: 1 kare/sn ve altında `MM:SS`, üstünde `MM:SS.sss` ([Vertex video belgesi](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding)).
   - Bu bir çıkarımımızdır: modelin aritmetik hatasını denklemden çıkarır.

3. **Yapılandırılmış çıktı ve çıkış kodu.**
   - `--output-format json --json-schema SEMA.json` kullanılabilir ([CLI başvurusu](https://antigravity.google/docs/cli/reference/), [headless](https://antigravity.google/docs/cli/headless.md)).
   - Şemada her bulgu için şu alanlar zorunlu olsun: `zaman` (MM:SS), `kategori`, `ne_goruldu_ya_da_duyuldu` (kanıt cümlesi), `karede_yer` (sol üst, alt bant…), `guven` (kesin / olası). Ayrıca ayrı bir `emin_olmadiklarim` listesi.
   - JSON alanları: `status`, `response`, `structured_output`, `usage`.
   - Bugünkü `|| true` çıkış kodunu yutuyor. Kodu kaydet: zaman aşımında çıkış 3 (`DEADLINE_EXCEEDED`) ([Flavio Copes, 1 Aralık](https://flaviocopes.com/antigravity-subagent/) [Anekdot]; değişiklik günlüğü v1.5.0 [Resmî](https://antigravity.google/changelog?tab=cli)).
   - Dikkat: izin gerektiren eylem headless'ta "soft-deny" ediliyor. Koşu yine 0 ile çıkıyor ve yalnız stderr'e not düşüyor ([headless](https://antigravity.google/docs/cli/headless.md) [Resmî]). Yani `SUCCESS` tek başına "videoyu gerçekten izledi" demek değil. Betik stderr'i de tarasın.

4. **ffmpeg yasağını istemle değil izinle uygula.**
   - `agy_home/.gemini/antigravity-cli/settings.json` içine şunu yaz:
     ```json
     {"permissions": {"deny": ["command(*)", "write_file(*)"], "allow": ["read_file(/tmp/claude-0/agy)"]}}
     ```
   - Sözdizimi ve öncelik (Deny > Ask > Allow), ayrıca sandbox açıkken yolların mutlak olması gerektiği: [izin belgesi](https://antigravity.google/docs/permissions/) [Resmî].
   - `--sandbox` ya da `proceed-in-sandbox` kipinde sandbox içi komutlar onaysız çalışabildiği için ([best practices](https://antigravity.google/docs/cli/best-practices/) [Resmî]) istemdeki "komut çalıştırma" cümlesi tek başına güvence değil.
   - 1.5.29 "read_file, write_file, edit_file ve sandbox kurallarında dosya izni eşleşmesi" hatasını düzeltti ([sürüm notları](https://github.com/google-antigravity/antigravity-cli/releases) [Resmî depo]).

5. **Videoyu küçült, tek tur kullan.**
   - Model zaten ~60–70 token/kare görüyor ([#2057](https://github.com/google-antigravity/antigravity-cli/issues/2057); Gemini 3/4'te video karesi varsayılan 70 token: [media resolution](https://aistudio.google.com/docs/media-resolution) [Resmî]). 1080p göndermenin görüntüye katkısı büyük ihtimalle yok, maliyeti var.
   - Büyük medya her turda satır içi yeniden gönderiliyor. 25 MB'lık mp4 sonrası tur başına 184–468 sn ve 10 dakikalık zaman aşımları ölçülmüş ([#2094](https://github.com/google-antigravity/antigravity-cli/issues/2094), ayrıca [#2510](https://github.com/google-antigravity/antigravity-cli/issues?q=is%3Aissue+video), #1864) [Resmî depo, kullanıcı ölçümü].
   - Öneri: denetim kopyası 854×480 ya da 720p, küçük bit hızı. Her koşuda tek video, tek tur. `-r`/`--conversation` ile aynı video üzerinde devam edilmez.
   - 1.5.29'da satır içi ek sınırı 20 MB'tan 8 MiB'a indi. Notlar bunu `--remote-agent` bulut sohbetleri için söylüyor; yerel `read_file` için belirtmemiş ([1.5.29](https://github.com/google-antigravity/antigravity-cli/releases/tag/1.5.29)). Tedbir olarak denetim kopyasını ≤ 8 MiB tutmak ucuz.

6. **Yazım ve simge taraması için ayrı bir "metin geçişi": video değil durağan görüntü.**
   - Gemini 3/4'te API'de görüntü varsayılanı 1120 token, video karesi 70 token, yani ~16 kat ayrıntı ([media resolution](https://aistudio.google.com/docs/media-resolution) [Resmî]). Agy'nin görüntüye hangi çözünürlüğü geçtiği belgelenmemiş; görüntüler kenar başına en çok 2000 px'e küçültülüyor ([değişiklik günlüğü](https://antigravity.google/changelog?tab=cli) [Resmî]).
   - Öneri: altyazı ya da ekran yazısı değişim anlarından (zaman çizelgesinden biliyoruz) döşenmiş 1–2 PNG ver; alt bant ve yazılar okunur boyda olsun. Simge taraması için de tam boy kareler ya da kırpılmış bölgeler.
   - Bir koşuda az görüntü: 19+ görüntüde gecikme 168–245 sn'ye çıkmış, 33 görüntüde üç kez 10 dakikalık zaman aşımı ölçülmüş ([#2094 yorumu](https://github.com/google-antigravity/antigravity-cli/issues/2094) [Resmî depo, kullanıcı ölçümü]).
   - Bu öneri bizim çıkarımımızdır; kalibrasyon kopyasıyla sınanmalı.

7. **Carbon'un sahte simge iddialarına karşı istem kalıbı.** Google'ın çok kipli istem önerilerinden ([design multimodal prompts](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/design-multimodal-prompts) [Resmî]):
   - önce o karede ne gördüğünü betimlesin, sonra yargılasın;
   - ilgili bölgeyi adıyla göstersin;
   - çıktı biçimini sabitlesin.
   - Bizim eklememiz: "Varsayılan cevap 'yok'tur; yalnız karede gördüğün bir şekli, nerede olduğunu ve neden öyle okunabileceğini yazabiliyorsan bulgu say. Emin olmadıklarını ayrı listeye koy." Simge listesine her maddenin "okunduğu boy" kolonu da eklenebilir.

8. **Uzun filmlerde parçalama.**
   - Zaman damgası kayması uzun videoda raporlanmış: 2.5 Pro'da başı 00:00 olmayan parçalar kötü, "5 dk iyi, 3 dk daha iyi" ([AI forum](https://discuss.ai.google.dev/t/gemini-2-5-pro-severe-timestamp-timecode-jumping-issues-in-video-transcription-need-workarounds/87242) [Anekdot, eski model]). 3 Flash ve 3.1 Pro'da ilerleyen kayma raporu: [forum](https://discuss.ai.google.dev/t/bug-gemini-3-flash-and-3-1-pro-progressive-timestamp-drift-in-audio-transcription/129501) [Anekdot].
   - Öneri: 10–20 dk'lık filmi 3–5 dk'lık, başı 00:00 olan parçalara böl. Model yerel zaman versin, betik başlangıç saniyesini eklesin. Bu aynı zamanda 5. maddedeki boyut sorununu çözer.
   - Aynı başlıkta ekrana gömülü zaman kodu 2.5 Pro'da işe yaramamış [Anekdot]. Bizde sınanmadı; köşede küçük bir sayaç ucuz bir deneme (alt bant dışında).

9. **0,6 sn global kayma ve müzik/konuşma dengesi model işi değil.**
   - Google ses-görüntü senkronu için hiçbir yetenek iddia etmiyor. Resmî sınırlar: "konuşma olmayan sesleri tanımada hata yapabilir"; hızlı hareket 1 kare/sn'de kaybolabilir ([Vertex video belgesi](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding) [Resmî]).
   - Tek olumlu anekdot: 3.1 Pro bir demo videosunda 18–69 sn'lik büyük kaymaları bulmuş, bilerek konulan 1,5 sn'lik gecikmeyi "~2 sn geç" diye işaretlemiş ([dev.to](https://dev.to/javieraguilarai/i-made-a-product-demo-video-entirely-with-ai-e6h) [Anekdot]). Yani saniye mertebesi kabaca, saniye altı yalnız yavaşlatmayla.
   - Kalibrasyonumuz bununla uyumlu. Kesin ölçüm bizim araçlarımızda kalır (kelime zamanları, LUFS ve düzey eğrisi).

10. **Kota.**
    - Koşudan önce ve sonra `agy usage --json` (v1.5.22+, [CLI başvurusu](https://antigravity.google/docs/cli/reference/) [Resmî]); tüketimi `CIKTI.md`'nin yanına yaz.
    - Pro'da Gemini havuzu 5 saatte bir yenileniyor, üstünde haftalık sınır var; Google sayı yayımlamıyor ([Antigravity modeller](https://antigravity.google/docs/models/) [Resmî]).
    - Bir aracı firmanın ölçümü: 1 Aralık'tan beri Carbon token başına Neon'un ~4 katı kota yiyor; Pro'da haftalık ≈ 200 M token Neon'a karşı ≈ 49 M token Carbon ([wokey.ai](https://wokey.ai/antigravity-limits) [Anekdot, rakip satıcı]).
    - Carbon'u yalnız son teslim taramasında kullanma kararımız bununla da destekleniyor.

11. **Güncelleme.** Kurulu 1.5.29; 1.5.30 bugün (12 Aralık) çıktı. 1.5.28 "yavaş dosya sisteminde görüntü ya da ikili medya okurken turun sonsuza kadar takılması"nı düzeltmişti ([sürümler](https://github.com/google-antigravity/antigravity-cli/releases) [Resmî depo]). Kap yeniden kurulurken son sürüm alınmalı.

12. **Kare hızı ve çözünürlük gerçekten gerekirse: ücretli API yolu (kullanıcı kararı, para harcar).**
    - Google AI Pro ayda **10 $ Google Cloud kredisi** veriyor. Kredi ücretli bir API anahtarındaki isteklere uygulanıyor; önce en az 5 $'lık ön ödemeli faturalandırma gerekiyor ([Google AI plans](https://aistudio.google.com/docs/google-ai-plans) [Resmî]).
    - "Pro üyelik API'ye geçmiyor" notumuz bu yüzden yarı doğru: kota geçmiyor, kredi geçiyor.
    - Ücretli anahtarla Neon'a şunlar verilebilir: `fps` (0, 24], `start_offset`/`end_offset` kırpma, `media_resolution: high` (280 token/kare, metin ağırlıklı video için önerilen) ([video understanding](https://aistudio.google.com/docs/video-understanding?hl=en), [media resolution](https://aistudio.google.com/docs/media-resolution) [Resmî]).
    - Kaba hesap (bizim tahminimiz): 43 sn × 4 kare/sn × 280 token + 43 × 32 ses tokenı ≈ 50 B girdi token ≈ 0,15 $ (Neon 3 $/M). Düşünme çıktısı ayrıca 15 $/M.
    - CLAUDE.md'nin kredi kuralı gereği bu yol yalnız kullanıcının açık onayıyla açılır.

13. **Ücretsiz anahtarda Hydrogen var (Flash değil).**
    - Fiyat sayfası: Neon ve Carbon "Free tier'da yok", **Gemini 4 Hydrogen ücretsiz** ([pricing](https://aistudio.google.com/docs/pricing) [Resmî]). Resmî `gemini-api` CLI'ı ücretsiz katmanda `-m gemini-4-hydrogen` öneriyor ([README](https://raw.githubusercontent.com/google-gemini/gemini-api-cli/HEAD/README.md) [Resmî]).
    - Hydrogen API'den fps ve çözünürlük ayarıyla çağrılabilir: `gemini-api generate --body` ya da REST `videoMetadata.fps`.
    - Bir kullanıcı denemesinde Hydrogen 4 noktalık testte 3/3/3, Carbon ve Argon 4/4/4 aldı ([hyperlapse122 #196](https://github.com/hyperlapse122/dotfiles/issues/196) [Anekdot]).
    - Kalibrasyon kopyasıyla sınanmaya değer; ama `izle` becerisinin "yalnız Neon ya da Carbon" kuralı kullanıcının. Öneri olarak sunulur.

---

## 1. Gemini 4 Neon ve Gemini 4 Carbon nedir?

**Resmî tanımlar**
- **Carbon** (`gemini-4-carbon`). Genel kullanıma 10 Kasım 2026'da açıldı; öncesinde iki hafta Fairwind programındaki siber savunuculara verilmişti.
  - Google'ın tanımı: "uzun soluklu ajan iş akışlarında ve siber güvenlikte sınırda performans gösteren en güçlü modelimiz". Zorlu, çok adımlı işler için; düşünmek ve doğrulamak için daha çok token harcıyor.
  - Fiyat: giriş indirimi 2 $/10 $, 30 Kasım'dan sonra 4 $/20 $ (milyon token girdi/çıktı).
  - Antigravity'de çıkışta yalnız AI Ultra'ya açılıyordu ([blog](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)). Güncel model sayfası Carbon'u ücretli AI Pro, Ultra ve Enterprise'da gösteriyor; efor Low / Medium (varsayılan) / High ([Antigravity modeller](https://antigravity.google/docs/models/)).
  - Model kartı: girdi metin, görüntü, ses ve video; 1 M token bağlam; bilgi kesimi Mart 2026 ([model kartı](https://deepmind.google/models/model-cards/gemini-4-carbon/)).
  - Model kartının kabul ettiği sınırlar: halüsinasyon, "ara sıra yavaşlık ya da zaman aşımı", yüksek düşünme düzeyinde fazla token.
  - **Kartta hiçbir video ya da ses kıyaslaması yok**; çok kipli kıyaslar yalnız görüntü (Chartography, Blueprint-Bench 2).
- **Neon** (`gemini-4-neon`). 18 Kasım 2026'da duyuruldu ([blog](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)).
  - Google'ın tanımı: "karmaşık yazılım, bilgi işi ve bilim iş akışlarında hızlı uçtan uca görev tamamlama ile sınır düzeyinde zekâ". Carbon en zor ve uzun işler, Hydrogen hızlı gündelik işler; Neon "derinlik ve verimliliği dengeliyor".
  - Dört düşünme düzeyi: Low, Medium, High (API varsayılanı), XHigh (Antigravity'de "Extra" ya da `xhigh`).
  - Fiyat: 3 $/15 $.
  - Model kartı: **"Gemini 4 Neon, Gemini 4 Carbon'dan uyarlanmıştır"**. Girdi metin, görüntü, ses, video; bilgi kesimi Mart 2026 ([model kartı](https://deepmind.google/models/model-cards/gemini-4-neon/)).
  - Kartta bizim için en ilgili sayı: **LVBench (uzun video anlama) %89,0**, kartta öne çıkan sonuçlardan biri. Kartta ses ya da senkron ölçüsü yok.
  - Blog yalnız genel bir cümle kuruyor ("tablolar, PDF'ler, ses ve video… tek 1 M bağlamda sentezlenebilir") ve "şimdiye kadarki en düşük uydurma oranı" diyor.
  - Antigravity'de AI Pro ve Ultra'da var. Antigravity içinde bağlam 512 B, ve seçim yapılmamışsa varsayılan model ([Antigravity modeller](https://antigravity.google/docs/models/)).
- API model listesi ikisini de "Text, Image, Audio, Video, Documents" girdili, 1 M bağlamlı, 64 B (arka planda 1 M) çıktılı gösteriyor ([models](https://aistudio.google.com/docs/models)).
- Gemini 4 Argon kullanımdan kalkıyor (15 Aralık'tan sonra AI Studio'da seçilemiyor; istekler Carbon'a yönleniyor).

**Video ve ses için güçlü ve zayıf yanlar**
- Resmî kaynakta Neon ve Carbon'u video ya da ses anlamada kıyaslayan bir ölçüm bulunamadı.
- Dolaylı kanıtlar:
  - Neon kartındaki LVBench %89 [Resmî].
  - Bir kullanıcı testinde Carbon ve Argon 4 sn'lik klipte 4/4, Hydrogen her koşuda bir yanlış ayrıntı. Hiçbir model 1 sn'lik kareler arasındaki hareketi göremedi; ses sınanmadı ([#196](https://github.com/hyperlapse122/dotfiles/issues/196) [Anekdot]).
  - Analytics Vidhya incelemesi: Neon 13 sn'lik bir seste olay sırasını doğru buldu, ama zaman damgalarını "biraz erken" verdi ve darbe sayısını fazla saydı. Öneri: "zaman damgaları ve sayımlar kaynak sesle doğrulanmalı" ([inceleme](https://www.analyticsvidhya.com/blog/2026/11/gemini-4-neon-review/) [Anekdot]).
- Bizim kalibrasyonumuz (Neon daha az yanlış iddia, Carbon kaymayı biraz daha sezdi ama daha çok sahte simge) hiçbir kaynakla çelişmiyor. Carbon'un "doğrulamak için daha çok token harcayan, en zor işe yönelik" konumu ([blog](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)) fazla iddia üretmesini açıklamıyor; bu konuda kaynak bulunamadı.

## 2. Kare hızı, çözünürlük ve kırpma: API'de var, Antigravity CLI'de yok

**Gemini API [Resmî]**
- Etkileşimler (Interactions) API'sinde video parçasına `processing` nesnesi veriliyor: `{"type": "static", "fps": 0.5, "start_offset": "1200s", "end_offset": "1500s"}` ([video understanding](https://aistudio.google.com/docs/video-understanding?hl=en)).
  - `fps` aralığı (0, 24], varsayılan 1.
  - `end_offset` video sonunu aşarsa sona kırpılıyor; `start_offset` aşarsa `400 INVALID_ARGUMENT`.
  - Yalnız kırpılan aralık faturalanıyor.
  - `content_layers` seçenekleri `frames`, `audio`, `transcript`; varsayılan `frames` + `audio`.
- Eski generateContent API'sinde aynı alanlar `videoMetadata` altında: `"startOffset": "420s", "endOffset": "465s", "fps": 2.0, "contentLayers": ["FRAMES"]` ([generateContent sürümü](https://aistudio.google.com/docs/video-understanding?generate-content=true)).
- **Ajan kipi** (`"processing": "agentic"`): model zaman çizelgesinde gezinip gerekli yerde kare, ses ya da döküm yüklüyor. Carbon, Neon, Hydrogen, Argon ve bazı Flash'larda var.
  - Belge 5 dk altı klipte statik kipi, 5–10 dk üstü ya da "samanlıkta iğne" sorularında ajan kipini öneriyor; uzun içerikte %88'e kadar daha az token deniyor.
  - Bu kip CLI'de değil, yalnız API'de.
- **Medya çözünürlüğü (Gemini 3 ve 4)**: video karesi başına `unspecified`, `low` ve `medium` 70 token, `high` 280 token. `ultra_high` video için yok. Metin ağırlıklı videoda (OCR, küçük ekran yazısı) **`high` öneriliyor** ([media resolution](https://aistudio.google.com/docs/media-resolution)).
  - Eski modellerde 66/258 token geçerliydi; video sayfasındaki 66/258 rakamı eski tablo.
- Ses: tek kanal, 1 Kbps, saniyede 32 token. Statik kipte her saniyeye zaman damgası ekleniyor ([video understanding](https://aistudio.google.com/docs/video-understanding?hl=en)).

**Antigravity CLI**
- Belgelenmiş hiçbir yol yok:
  - CLI bayrakları ([başvuru](https://antigravity.google/docs/cli/reference/)): `--model`, `--effort`, `--sandbox`, `--print-timeout`, `--json-schema`, `--output-format`… Medya, fps ya da çözünürlük bayrağı yok.
  - `@` yalnız yol gönderiyor ([mentions](https://antigravity.google/docs/at-mentions/?tab=cli)).
  - Ctrl+V ile video ekleme yalnız etkileşimli kipte; MP4, MOV, WebM, AVI destekleniyor ([prompting](https://antigravity.google/docs/cli/prompting/)).
  - Headless girdi yalnız `text` bloğu ([headless](https://antigravity.google/docs/cli/headless.md)).
  - SDK'nın `Video` sınıfında yalnız `data`, `mime_type`, `description` var; fps ya da çözünürlük alanı yok ([SDK başvurusu](https://antigravity.google/docs/sdk/reference/)).
- `view_file` aracına sürüm 2.11.0'da (Uygulama, Ağustos) `StartPage`/`EndPage` ve görüntü için `MediaResolution` eklendi ([değişiklik günlüğü, Engine sekmesi](https://antigravity.google/changelog?tab=engine), açıklayan blog [Anekdot](https://antigravitylab.net/articles/tips/antigravity-view-file-page-range-resolution-floor)). Videoya uygulandığına dair kayıt yok; CLI'deki `read_file`'da bu argümanlar yok (#2057).
- 1.5.25 (5 Aralık) notu: tüketici ve Vertex kullandıkça öde hesaplarında "harici derlemelerin daha önce düşürdüğü video, ses… ve araç yanıtı medya işleme ve çözünürlük meta verisi" artık gönderiliyor ([1.5.25](https://github.com/google-antigravity/antigravity-cli/releases/tag/1.5.25) [Resmî depo]). Bu bir iç düzeltme; kullanıcıya açılmış bir ayar değil.
- Açık talepler:
  - [#2057](https://github.com/google-antigravity/antigravity-cli/issues/2057): `read_file` için `Fps`, offset ve çözünürlük.
  - [#1265](https://github.com/google-antigravity/antigravity-cli/issues/1265): yerel yoldan ajan kipi video anlama, headless destek; bir kullanıcı da low/medium/high istiyor.
  - İkisi de bir Google çalışanına atanmış ama yazılı yanıt yok.
- **Sonuç:** CLI'de tek kaldıraç girdiyi önceden işlemek: yavaşlatma, kırpma, büyütme ya da durağan görüntü. Ya da ücretli API (öneri 12).

## 3. Neon/Carbon'u Claude'un yanında denetçi olarak kullanmak

- **"Claude yazar, Antigravity denetler" düzeni:**
  - Bir Claude Code eklentisi kararları Claude'da tutuyor, Antigravity'ye ilk geçiş incelemesini veriyor; Claude iki görüşü uzlaştırıyor ([antigravity-for-claude-code](https://github.com/yuting0624/antigravity-for-claude-code) [Anekdot]).
  - Flavio Copes `agy -p … --model gemini-4-neon-low --output-format json --json-schema` ile tipli bulgu dizisi alıyor ([makale](https://flaviocopes.com/antigravity-subagent/) [Anekdot]).
  - Ölçtüğü süreler (salt okuma inceleme): hydrogen-low ≈ 7 sn, neon-low ≈ 33 sn, neon-medium ≈ 51 sn, neon-high ≈ 113 sn. `--print-timeout` önerisi: low 120 sn, medium 240 sn, high ≥ 300 sn. 120 sn'de high zaman aşımına düştü, çıkış 3.
  - Ayrıca: headless izin isteyemediği için komutları kendiliğinden reddediyor; reddedilmiş komutla da `"status": "SUCCESS"` dönebiliyor. "Salt okuma istemlerinde komut çalıştırmamasını söyle, reddedilenleri denetle."
- **Yanlış pozitifi azaltma** [Resmî, genel çok kipli öneriler] ([design multimodal prompts](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/design-multimodal-prompts)):
  - net ve ayrıntılı istek;
  - adım adım iş;
  - **önce medyayı betimletmek** (anladığını sınamak için);
  - ilgili bölgeyi göstermek;
  - çıktı biçimini sabitlemek;
  - örnek vermek (few-shot).
  - Tek video varsa video metinden önce gelmeli ([Vertex video](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding)). Uzun girdide soru sona konmalı ([Gemini 3 istem rehberi](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/start/gemini-3-prompting-guide)).
  - Sıcaklık önerileri çelişiyor: genel sayfa 0,4 ve "halüsinasyonda düşür" diyor, Gemini 3 rehberi 1,0'da bırakmayı "şiddetle" öneriyor. Agy sıcaklığı zaten açmıyor.
- **Zaman damgası:**
  - Resmî biçim `MM:SS`; 1 kare/sn üstünde `MM:SS.sss` ([Vertex video](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding)).
  - Forum anekdotlarına göre milisaniye doğruluğu beklenmemeli ve uzun videolar 3–5 dk'lık parçalara bölünmeli ([forum](https://discuss.ai.google.dev/t/gemini-2-5-pro-severe-timestamp-timecode-jumping-issues-in-video-transcription-need-workarounds/87242)).
- **Ses senkronu:** Resmî bir yetenek ya da yöntem belgesi yok. Tek anekdot (dev.to, 3.1 Pro) doğrudan "ses görüntüyle senkron mu?" diye sorup saniye mertebesinde kaymaları bulmuş, bilerek konulmuş 1,5 sn'yi yanlış pozitif saymış ([dev.to](https://dev.to/javieraguilarai/i-made-a-product-demo-video-entirely-with-ai-e6h)). Yazarın ipucu: işaretlenenleri bilinçli tasarım kararlarına karşı denetle, model fazla katı olabiliyor.

## 4. Antigravity CLI headless ipuçları

- **İzin sözdizimi** [Resmî] ([permissions](https://antigravity.google/docs/permissions/)):
  - Dosya: `~/.gemini/antigravity-cli/settings.json` → `permissions.allow | ask | deny`.
  - Eylemler: `command(önek)`, `command(regex:…)`, `command(*)`; `read_file(/yol)`, `read_file(*)`; `write_file(...)`, yazma izni okumayı da kapsar; `mcp(sunucu/araç)`; `read_url(alan)`, `execute_url(alan)`.
  - Öncelik Deny > Ask > Allow. Sandbox açıkken `read_file`/`write_file` yolları mutlak ya da `*` olmalı; bu izinler sandbox'ın okuma ve yazma listelerini de dolduruyor.
- **Kipler:**
  - `toolPermission`: `request-review` (varsayılan), `proceed-in-sandbox`, `strict` ([best practices](https://antigravity.google/docs/cli/best-practices/)).
  - 1.5.26'da ön ayarlar `proceed-in-sandbox` ve `always-proceed (turbo)` olarak sadeleşti ([sürümler](https://github.com/google-antigravity/antigravity-cli/releases)).
  - `--sandbox` "işletim sistemi kısıtlamalı terminal sandbox'ı" açar; `--dangerously-skip-permissions` her şeyi onaylar ([başvuru](https://antigravity.google/docs/cli/reference/)).
  - 1.5.10'dan beri sandbox `~/.config` okumasını engelliyor.
- **Print kipi:**
  - `--print-timeout` varsayılanı 0 (sınırsız).
  - 1.5.0'dan beri zaman aşımı yokken arka plan görevlerini bekliyor; yarıda kesilen tur çıkış 3.
  - 1.5.5'te `agy -p`'nin bazen çıkmaması düzeltildi.
  - 1.5.24'te `-p`'nin ilgisiz yarım sohbeti kendiliğinden sürdürmesi düzeltildi.
  - 1.5.27'den beri PreToolUse kancalarının "ask" kararları `-p`'de reddediliyor.
  - 1.5.29'da `-p` akışında yarım `<thought>` etiketi sızması düzeltildi.
  - Kaynak: [changelog](https://antigravity.google/changelog?tab=cli), [releases](https://github.com/google-antigravity/antigravity-cli/releases) [Resmî ve Resmî depo].
- **Model ve efor:**
  - `--model` (`agy models` listesi) ve `--effort`. Copes'un kullandığı kimlikler `gemini-4-neon-low|medium|high`; bizim kullandığımız "Gemini 4 Neon (High)" adı da kabul ediliyor.
  - Neon efor düzeyleri Low / Medium / High / Extra (`xhigh`), Carbon'da Low / Medium / High ([modeller](https://antigravity.google/docs/models/)).
- **Kota (Google AI Pro):**
  - Google sayı yayımlamıyor. Gemini modelleri ortak havuzda; 5 saatlik ve haftalık sınır; uygulamada "View Usage" ([modeller](https://antigravity.google/docs/models/)), CLI'de `/usage` ve `agy usage --json` (1.5.22+).
  - 1.5.10'dan beri harcama tavanı ve haftalık kota hatası turu hemen durduruyor; API'nin istediği ≤ 4 dk beklemeler yeniden deneniyor.
  - Sayısal tek kaynak satıcı ölçümü: Neon haftada ≈ 1.100 istek (≈ 179 B token/istek varsayımıyla), Carbon 1 Aralık'tan beri ≈ 4 kat pahalı ([wokey.ai](https://wokey.ai/antigravity-limits) [Anekdot]). **Günlük istek sayısı için resmî rakam bulunamadı.**
- **Beceriler ve ajanlar:**
  - `.agents/skills`, `skills.json`; 1.5.16'dan beri `~/.agents/skills` keşfi.
  - Markdown özel ajanlar `.agents/agents/`; eklentilerde `agents.json`.
  - `/skills reload` (1.2.4).
  - Kaynak: [changelog](https://antigravity.google/changelog?tab=cli).

## 5. Bilinen tuzaklar

- **1 kare/sn ve düşük çözünürlük:** hareket ve 1 sn'den kısa olaylar kaçar ([Vertex](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding) [Resmî]; [#2057](https://github.com/google-antigravity/antigravity-cli/issues/2057), [#196](https://github.com/hyperlapse122/dotfiles/issues/196)).
- **Konuşma dışı ses:** hatalı tanınabilir [Resmî]. Müzik/konuşma dengesi ve efekt yargıları zayıf.
- **Uydurma zaman damgası:**
  - eski modellerde video süresini aşan damgalar ve ilerleyen kayma raporlandı (forum, [1](https://discuss.ai.google.dev/t/gemini-2-5-pro-severe-timestamp-timecode-jumping-issues-in-video-transcription-need-workarounds/87242), [2](https://discuss.ai.google.dev/t/bug-gemini-3-flash-and-3-1-pro-progressive-timestamp-drift-in-audio-transcription/129501));
  - Neon'da seste "biraz erken" damga ([Analytics Vidhya](https://www.analyticsvidhya.com/blog/2026/11/gemini-4-neon-review/)) [Anekdot].
- **Büyük medya ve oturum şişmesi:** medya her turda yeniden gönderiliyor, önbellek 0'a düşüyor, 10 dk'lık akış zaman aşımı ([#2094](https://github.com/google-antigravity/antigravity-cli/issues/2094), #2510, #1864). Alt ajanların medya okuduktan sonra GB'larca RAM tutması (#2443). ~25 MB üstü sesin token bütçesinden okunamaması (#2245). Hepsi [Resmî depo, kullanıcı raporları].
- **Boyut sınırları:**
  - Agy 1.5.29: uzak ajan satır içi eki 8 MiB. 1.5.16: Remote Control görünümünde ses/video 200 MB'a kadar.
  - Gemini API: satır içi istek ~20 MB, Files API 2 GB (ücretsiz) / 20 GB (ücretli), resmî `gemini-api` CLI'ında satır içi ~14 MB ([video understanding](https://aistudio.google.com/docs/video-understanding?hl=en), [gemini-api CLI](https://aistudio.google.com/docs/cli?hl=en)).
  - Vertex'te Neon/Carbon için video süresi sesli ≈ 45 dk, sessiz ≈ 1 sa; istem başına 10 video, en iyisi bir ([Vertex](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding)).
- **Ücretsiz API anahtarı:** Neon ve Carbon "Free tier'da yok"; ücretsiz katmanda Hydrogen var ([pricing](https://aistudio.google.com/docs/pricing) [Resmî]). Bizim gördüğümüz "kota 0" bununla tutarlı.
- **"Başarılı" ama izlememiş koşu:** headless soft-deny 0 ile çıkar [Resmî]. Bu yüzden istemdeki "ilk ve son cümleyi kelimesi kelimesine yaz" kanıt kontrolü korunmalı.
- **Zayıf kanıtlı ya da bulunamayanlar:**
  - Neon ile Carbon'un video/ses başarısını karşılaştıran resmî ya da bağımsız ölçüm bulunamadı.
  - Pro'da günlük istek sayısı bulunamadı.
  - `read_file`'ın sesi nasıl işlediği belgelenmemiş. Neon'un "sesin tamamı" demesi modelin kendi beyanı; API'deki statik kipte ses varsayılan katman.
