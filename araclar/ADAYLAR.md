# Açık kaynak adaylar (inceleme kaydı)

İncelenen depolar: alınanlar, alınmayanlar ve sonraki işe kalanlar. Bir şey alınmadan önce `lisans-kontrol` becerisi uygulanır ve `araclar/ASSETS.md`'ye yazılır.

**Ölçütler (sırayla):**
1. Ticari kullanıma izin veren lisans (kanal para kazanıyor).
2. Ücretli API'ye ya da yapay zekâ görsel/video üretimine bağlı olmamak.
3. Ağ çağrısı ve telemetri olmamak.
4. Hattımıza takılabilmek: Canvas 2D ya da tarayıcı, kare kare deterministik render, `S()`/`Wd()` çekim sistemi.
5. Bizde gerçekten eksik bir şeyi karşılamak.

## 22 Aralık 2026 turu (Opus 5.6 çıkışında dolaşan iki "20 depo" listesi)
Ölçü değişmedi: eksiğimizi kapatmayan araç kurulmaz, çünkü her araç bakım ister. Yıldız sayısı gerekçe değil.

| Araç | Karar | Gerekçe |
|---|---|---|
| Blender (`bpy`) | **Kuruldu, denendi** | Gerçek ışık ve malzeme bizde yoktu: `araclar/blender/` |
| Real-ESRGAN, anime modeli (BSD-3) | **Kuruldu, denendi** | Banana levhası yakın planda yumuşuyordu: `araclar/buyut/` |
| Three.js, Playwright, FFmpeg | zaten var | r160 sabit kalır; sürüm değişirse eski filmler aynı çıkmaz |
| Blender MCP (GPL) | alınmadı | Ekranı açık Blender ister; `bpy` aynı işi betikle yapıyor |
| HyperFrames, Remotion, Motion Canvas, Anime.js, Motion, Lottie, Theatre.js, R3F, Lenis | alınmadı | Kare kare render hattımız ve `film.js` aynı işi yapıyor; bunlar tanıtım ve web hareketi için. Remotion'ın lisansı ayrıca koşullu |
| Manim | bekler | Matematik ya da şema anlatan bir video olursa |
| Rapier | bekler | Çok parçalı yıkılma sahnesi olursa; bugün `matter-js` yetiyor |
| Infinigen (BSD-3) | bekler | Doğa levhası üretir, ama gerçekçi dili üslubumuza uymuyor ve ekran kartsız çok yavaş |
| MMAudio | **alınmaz** | Model CC BY-NC: ticari kullanıma kapalı |
| LYGIA | **alınmaz** | Prosperity lisansı: ticari kullanım 30 gün deneme |
| ComfyUI, Wan, HunyuanVideo, LTX, FramePack, HunyuanWorld, Spark | alınmadı | Güçlü ekran kartı ister; kanalın kimliği kodla çizim |
| SAM 2, ProPainter, RIFE, auto-editor, LosslessCut, OpenCut, video-use, OpenMontage, OpenFilm | alınmadı | Çekilmiş görüntü kurgusu için; bizde çekim yok. RIFE akıcılık için de kullanılmaz: ara kareyi doğrudan çizebiliyoruz |
| Tone.js | alınmadı | `audio.py` ve `lib/sfx.js` var |
| Tasarım kılavuzları (Apple, Material, Fluent…) | alınmadı | Uygulama arayüzü için; ekran yazımızın ölçüsü `TAVSIYELER.md`'de |

## 14 Kasım 2026 turu
| Depo | Karar | Gerekçe |
|---|---|---|
| JDhruv14/line-art-animation (MIT) | **Alındı** | Yürüyüş/koşu çözücüsü, yay ve sarkaç bizde yoktu. Ayak kayması sıfır. `araclar/hareket/` (uyarlama), `araclar/vendor/line-art-animation/` (özgün). SVG çizgi-sanat üslubu da yeni bir üslup seçeneği (kitap ve felsefe videoları). |
| lemomo-ai/lemo-opuscar 2.x | **Kısmen** | 38 yeni üslup ve güncel motorlar. Kod MIT; belgeler CC BY-NC (film yapma izniyle). Depo herkese açık olduğu için belgeler kopyalanmadı: `araclar/lemo/KATALOG.md` + `getir.sh` (sabit commit). |
| Anil-matcha/vox-ai-motion-graphics-generator (MIT) | **Alınmadı** | Bütün hat ücretli MuAPI'ye bağlı: görseller yapay zekâyla üretiliyor, hareket Veo ile, ses MiniMax TTS ile. Kanalın kodla çizim, Emrullah sesi ve kredi kurallarıyla çelişir. Hikâye iskeletleri `yonetmenlik` becerisinde zaten var; müzik kısma (sidechain ducking) `mix.py`'de zaten var. "Vox üslubu" da başka bir markanın görünümünü taklit eder. |
| iart-ai/motion-skills (MIT dizin) | **Paket paket** | Çoğu Remotion, After Effects ya da ücretli yapay zekâya dayanıyor ve alınmadı. `generative-illustration-skills` LICENSE dosyası yok; OpenRouter, Recraft ve Lyria kullanıyor; alınmadı. Değerli olan `javascript-animation-skills` (aşağıda). |

## Sonraki işe kalan adaylar (araştırma ajanının raporu; başkan doğrulaması gerekir)
| Aday | Lisans (rapora göre) | Ne işe yarar | Öneri |
|---|---|---|---|
| iart-ai/javascript-animation-skills | MIT | `soundtrack/scripts/sync-check.mjs`: kesme vuruşa ±100 ms içinde düşüyor mu, kesmede +6 dB'yi aşan "irkilten" ses sıçraması var mı. Ses/miks kurulunda eksik bir ölçüm. | **Ses kapısında uyarla.** `ai-music.md` (OpenRouter) alınmaz. |
| acamposuribe/p5.brush | MIT | Kurşun kalem, kömür, suluboya dolgu, tarama; tohum verilebilir. p5'siz sürümü var. | **Üslup karesinde dene.** WebGL2 zorunlu; başsız Chromium'da hız ve kare kare aynı sonucu verip vermediği test edilir. |
| MontrealCorpusTools/Montreal-Forced-Aligner | kod MIT; Türkçe model ve sözlük CC BY 4.0 | Whisper'sız zorunlu hizalama; metni bildiğimiz için daha kesin kelime zamanı verir. | **Al, ama kurulum kullanıcının ortamında** (conda). Model atfı açıklamaya yazılır. İkaros'taki `hizala.py`'nin yerini tutabilir. |
| KilledByAPixel/ZzFX, chr15m/jsfxr | MIT / Unlicense | Prosedürel küçük efektler (vuruş, tık, kıvılcım), WAV çıktısıyla. | **Al** (`lib/sfx.js` → `export_sfx.js` hattına). |
| abey79/vpype, LingDong-/fishdraw | MIT | Kalemli çizici tarama yöntemleri; prosedürel gravür benzeri çizim. | Yalnız fikir (gravür motoru için). |
| theatre-js/theatre | çekirdek Apache-2.0, studio AGPL | Anahtar kare ve kamera düzenleyici. | Yalnız fikir; bakımı durmuş, `film.js` ile çakışır. |
| readbeyond/aeneas | AGPL-3.0 | Cümle düzeyinde hizalama. | Alma: 2020'den beri bakımsız; MFA daha iyi. |
| MahmoudAshraf97/ctc-forced-aligner | kod BSD-2, model **CC BY-NC** | Hizalama. | **Alma:** model ticari kullanıma kapalı. |

Bulunamayanlar:
- **Lisansı doğrulanmış bir kapak/akış test aracı:** bizim `mkfeed.py` yeterli.
- **`figure.js`'ten güçlü bir 2D iskelet/IK:** Spine ücretli, Rive'ın düzenleyicisi kapalı kaynak.

## 17 Kasım 2026: kapak araçları ve bir beceri
| Aday | Karar | Gerekçe |
|---|---|---|
| sybil-solutions/inference-optimisation-skill (MIT) | **Alınmadı** | Bilgisayarda çalışan dil modeli sunucusunu (vLLM, SGLang, llama.cpp) hızlandırır; hattımızda yerel model yok. Yöntemi ("önce tavanı hesapla, tek şey değiştir, ölç") Ran'ın "önce ölç, sonra hızlandır" dersinde zaten var. |
| Kapaktan tıklanma tahmini yapan modeller: TubeCLIP, z03 (Hugging Face), YT-ML, vortexv7/engagevision-yt | **Alınmadı** | TubeCLIP ve z03 ticari kullanıma kapalı (CC BY-NC). EngageVision MIT ama 2024'ten beri güncellenmeyen küçük bir deneme. Hepsi yüz ağırlıklı kanallarla eğitilmiş; siluet ve gravür kapağını doğru puanlamaz. |
| Akış önizleme eklentileri (PrevYou vb.) | **Gerek yok** | Asıl PrevYou deposu bulunamadı (GitHub aramasında yalnız boş kopyalar). Kapak test setindeki akış taklidi (`mkfeed.py` mantığı) aynı işi görüyor. |
| matthias-k/DeepGaze (göz izleme tahmini) | **Alınmadı** | Depoda LICENSE yok (`setup.py`'de MIT satırı yorumda), yani kullanım izni yok; büyük model ister. |
| Spektral artık belirginlik (Hou & Zhang, CVPR 2007) | **Yazıldı** | `araclar/kapak/odak.py`: eğitilmiş model yok, yalnız numpy + PIL; parlaklık + iki renk karşıtlığı kanalı. Kanalın 14 kapağında denendi: Sisifos'ta anahtar, Milton'da alev, Kafka'da elma 1. odak çıktı. Tıklanmayı tahmin etmez; "göz amaçladığımız yere mi gidiyor?" sorusunu ölçer. |

## 2 Aralık 2026
| Depo | Karar | Gerekçe |
|---|---|---|
| JamesDimachkie/make-the-film (Apache-2.0; 57 satırlık bir Agent Skill, kod yok) | **Kurulmadı; üç denetim uyarlandı** | Yöntem belgesi: "ne oluyor"u iki cümlede söyle, en büyük şüpheyi en küçük testle sına, erken bir iş kopyası (baştan sona, sesli, düşük çözünürlük), filmin kırıldığı yerlere bak, teslim dosyasını ölç. Bizim hattımız bunların çoğunu zaten, daha ayrıntılı yapıyor (üslup kapısı, kurgu özeti, tek kare süre ölçümü). Kurulsaydı genel talimatları kanalın kurallarıyla çakışırdı ("ne çekileceğine sen karar ver"), `npx skills add` de doğrulanmamış uzak kod çalıştırırdı. Alınanlar `render` becerisinde (Teslim öncesi QA 6–7): ölçüm teslim dosyasında (AAC tepeyi yükseltiyor; İkaros'ta −1,5 → −1,3 dBTP), çözülme denetimi, her kesmenin iki yanına bakış. GPU notları bizim CPU hattımıza uymuyor. Depo yalnız okundu (commit `95450e8`). |

## 9 Aralık 2026
| Depo | Karar | Gerekçe |
|---|---|---|
| XiaoyeCodes/code-animation-prompts (lisans SPDX değil: "ücretsiz; kurs ya da ücretli skill olarak satılamaz"; L, V, X dizileri MIT) | **Kurulmadı; yalnız başvuru olarak okunur, depoya kopyalanmaz** | 341 kod animasyonu tarifi (tek `index.html`, Canvas 2D, tohumlu, `draw(t)` saf fonksiyon, palet, hareket eğrisi, "yapma" listesi) ve `renderAt(t)` + Chromium + FFmpeg render: bizim hattımızın aynısı, cinecode'un (61 üslup) büyük kardeşi. Bize yakın tarifler: L53 1920'ler sessiz film, L31 bakır gravür, Z10/L30 ağaç baskı, Z1/L19/C1 mürekkep, Z7/L24 gölge oyunu, Z5/L26/K20 kâğıt kesme, L36/X17/K29 mavi baskı, L29 yarı ton dosya. Yok: kara film, Yunan vazosu, el yazması, Osmanlı minyatürü (bunlarda bizim motorlarımız önde). **Dikkat:** O dizisinin (98 Oscar filmi) "referans durağan kareleri" film karesi olabilir; lisans belirsiz, indirilmez. Kurulum README'si ağdan Chromium indirir (`playwright install`): bizde yasak (önceden kurulu). Kullanım: yeni videoda üslup kapısından önce ilgili tarif okunur, "yapma" listesi üslup kapısına eklenir. |

## Antigravity CLI (`agy`, Google) — kuruldu, Neon seçildi (12 Aralık)
- **Sonuç (12 Aralık akşam):** kullanıcı Google AI Pro hesabıyla giriş yaptı; Gemini 4 Neon `read_file` ile videoyu görüntü (1 kare/sn) + sesiyle izliyor. Bozuk kopya kalibrasyonunda donmayı ve sessizliği buldu, 0,6 sn kaymayı kaçırdı; Marcus Shorts'ta merkez ve Fable'ın kaçırdığı AURELİUS / TYWİN LANNİSTER yazım hatasını buldu. Ücretsiz Flash üçünü de kaçırdı. Araç ve kalibrasyon: `araclar/izle/`, beceri `.claude/skills/izle`. İlk gerçek kullanım: Theodora.
- (Aşağısı ilk deneme kaydı.)
- Kullanıcının isteği: render kontrolü (ses–görüntü–altyazı kayması, ekran yazısı hatası, sessiz/bozuk kare) Gemini'ye "izletip dinleterek". Yalnız deneme; akışa kural eklenmez.
- Kurulum: resmi betik `https://antigravity.google/cli/install.sh` okundu (ikiliyi Google'ın Cloud Run sunucusundan indirip SHA512 ile doğruluyor). `--dir` ile çalışma alanına kuruldu, sürüm 1.5.29. Kap yeniden başlarsa yeniden kurulur (~1 dk).
- Giriş: tarayıcısız makinede yol Gemini API anahtarı (`~/.gemini/antigravity-cli/settings.json` → `{"modelProvider":"gemini"}` + `GEMINI_API_KEY`). İstekler `generativelanguage.googleapis.com`'a gidiyor (deneme anahtarıyla doğrulandı). Anahtar ağ sırrı olarak girilir: host `generativelanguage.googleapis.com`, başlık `x-goog-api-key`, önek yok.
- Engel: güvenli anahtar formu telefondan onaylanamadı; kullanıcı bilgisayara geçince ya form yeniden açılır ya anahtar ortam ayarlarından (Network secrets) eklenir. Belgelerde mp4'ün `-p` ile video olarak okunduğu yazmıyor; ilk denemede bu da sınanacak.
- **Kapsam (kullanıcı, 12 Aralık):** deneme yayınlanmamış hazır videolarla yapılır: uyku derlemesi, Marcus Shorts, Stanford, Lale. Her biri için mevcut kontrolümüz (kare özetleri, kesim doğrulama, alt bant ölçümü, simge taraması, Fable izleyici okuması) ile Antigravity'nin bulduğu yan yana tabloya yazılır. İstenirse iyi performanslı benzer içeriklerle karşılaştırma. Çıktı yalnız düzeltme önerisi listesi: yeniden render, yayın ve Studio yok.
- **Elde olan dosyalar (12 Aralık):** uyku derlemesi (usta + YouTube kopyası) ve Marcus Shorts merkez kapta. Stanford ve Lale'nin mp4'ü kapta yok: kullanıcı yükler ya da depodan yeniden çizilir (İkaros'taki gibi; ses ve süre doğrulanarak). YouTube'dan indirme bot doğrulamasına takılıyor; rakip videolarla karşılaştırma bu yüzden ancak herkese açık bilgiyle (başlık, süre, bölüm yapısı) ya da kullanıcının verdiği dosyalarla yapılır.
