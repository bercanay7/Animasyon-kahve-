# Theodora: müzik, efekt ve ilk miks (13 Aralık)

Film 644,0 sn. Seslendirme `vo/vo.wav` (637,15 sn) olduğu gibi; sona 6,85 sn sessizlik eklendi. Zamanlar `zaman/film.json` (plan başları, birleşmiş planlar için geçişler) ve `timeline.js` (sözcükler).

## Çalıştırma
```
cd biyografi/theodora/ses
python3 muzik.py     # → $SES_CIKTI/muzik.wav  (~2 dk)
python3 efekt.py     # → $SES_CIKTI/efekt.wav  (~3 dk; kalabalık bağırışları ağır)
python3 miks.py      # → $SES_CIKTI/miks.wav + iz_*.wav (denetim için)   ayarlar: miks_ayar.json
python3 denetim.py   # düzey eğrisi, taşıyıcı noktalar, telefon bandı → denetim.json
```
`SES_CIKTI` öntanımlı: `/tmp/claude-0/s/844321680690/scratchpad/ses/`. Wav dosyaları depoya girmez. `vo.wav` ya da `film.json` değişirse dördü de sırayla yeniden çalıştırılır; bütün olaylar sözcüğe ya da plana bağlı.

## Yöntem
- **Yalnız numpy ile sentez** (bu makinede scipy yok). Örnek ses, CC0 dosya, kredili ya da çevrimiçi üretim yok. `ASSETS.md`'ye yazılacak dış varlık yok.
- **Müzik (`muzik.py`):** Bizans tonu, re Dor; kapanışlarda Frig rengi (mi bemol → re).
  - Çalgılar dosyada sentezlenir:
    - TEL: alçak yaylı tel ve dron; gövde rezonansı ve yay hışırtısı.
    - LİRA: yaylı ezgi çalgısı, gecikmeli vibrato.
    - PSALTER: mızraplı tel.
    - DEF: çerçeve davul, seyrek.
    - DERİN: doruk vuruşu.
  - TEMA kurye ve kum içindir; 2 × 8 ölçü, ikinci yarı mi bemolle kapanır. Kararan hali (TEMA_FRIG) isyanda ve P132'de çalar. Theodora'ya ayrı motif yok. Koro yok.
  - **Telefon için:** her dronun kök notasına bir oktav üstte yaylı, iki oktav üstte sinüs ağırlıklı katman eklendi (Frankenstein ve Sokrates dersi).
  - **Kesikler:** kesikten önce başlayan nota kesikte biter, kesiğin içinde başlayan atılır. Yankı bölge bölge hesaplanır; böylece kesikten önceki sesin kuyruğu kesikten sonra geri gelmez. İlk sürümde P045'te bu kuyruk −22 dB tepeyle geri geliyordu; düzeltildi. Kesikler: P008 `gemiye`, P044 sonu, P104, P111 sonu, P133 sonu, P140 sonu, iki `kefendir`.
- **Efekt (`efekt.py`):** iki iz.
  - Yatak (ortam): alev, kalabalık uğultusu, rüzgâr, dalga, oda, bugünün kenti, kandil.
  - Olay (tek sesler): sayfa, kâğıt kaldırma (yalnız ölümde), kâğıt kayması, yırtılma, kalem, damga, mühür, kapı, sürgü, tunç kapı, metal, kalkan, sikke, nal, çentik kazıma, çekiç, kepenk, pres, damla, kuş, yelken, halat, kumaş, fısıltı, fener yanması (yalnız P150).
  - Ortam yatağı sayfa çevirme sessizliklerinde (0,6 sn) susar, sayfa sesi o boşluğun içinde çalar.
- **Kalabalık bağırışları:** her ses ayrı sentezlenir.
  - Formant sentezi: n-i-k-a, a-f-e-t, h-i-p-a-t-i-o-s.
  - Her sesin perdesi ayrı (120–340 Hz rastgele, uyumlu perde yok). Gecikme ve hız da ayrı; sesin üstünde soluk ve pürüz var. Açık hava yankısı eklendi.
  - Uzatılmış ezgi, ilahi ya da koro yapısı yok; amaç stadyum bağırışı.
  - Nika! 220 ses. Affet iki tribün (sol / sağ), sonra hep birlikte. Hypatios! 110 ses. P015'in iki tezahüratı sola ve sağa ayrıldı.
  - Tunç kapının tınısı çabuk sönecek biçimde kısaltıldı, çan çağrışımı yapmasın diye.
- **Miks (`miks.py`, `miks_ayar.json`):**
  - Anlatıma yumuşak sıkıştırıcı uygulanır (RMS 10 ms, −24 dBFS, 3:1).
  - Müzik anlatımın 8,5 LU, efekt 13 LU altına oturtulur.
  - Konuşmanın altında anlatım zarfıyla kısma yapılır (atak ~60 ms, bırakma ~450 ms): müzik −4,5 dB, efekt −6 dB.
  - Bağırışlarda efekt kısması kalkar: Nika! +8 dB, affet ve Hypatios! +3 dB.
  - Sonra doğrusal kazançla −14 LUFS ve 4× üst örneklenmiş, ileriye bakan tepe sınırlayıcı uygulanır (−1,5 dBTP).
  - Ölçüm ffmpeg `ebur128` ile.

## Sonuç
- **miks.wav:**
  - −14,00 LUFS, −1,50 dBTP, LRA 3,9 LU.
  - 644,000 sn, 48 kHz stereo.
  - Sınırlayıcı en derin 4,7 dB'de çalıştı (anlatım tepeleri). Toplam 190 sn içinde çalıştı, bırakma kuyrukları dahil.
- **Müzik düzey eğrisi (ham `muzik.wav`):**
  - Medyan −26,3 dBFS, −60 dB üstü 618/644 sn.
  - Miksteki hali: medyan −33,2 dBFS, −60 dB üstü 617/644 sn.
  - Saniye saniye eğri: `$SES_CIKTI/muzik_duzey.txt` (ham) ve `muzik_duzey_miks.txt` (sütunlar: ham, miks, telefon bandı).

| Bölüm | Zaman | Medyan (ham) | −60 üstü |
|---|---|---|---|
| A Gemiler, kanca | 0:00–0:25,7 | −16,5 | 19/26 (0:00–0:07,9 bilerek müziksiz) |
| B Kumda üç kız | 0:25,7–1:16,9 | −26,9 | 52/52 |
| C Sahne | 1:16,9–1:55,0 | −25,7 | 40/40 |
| D Jüstinyen | 1:55,0–3:04,7 | −28,9 | 70/70 |
| E İsyan | 3:04,7–4:24,5 | −23,8 | 78/81 (P045 kesik) |
| F İncil ve gerdanlık | 4:24,6–5:07,3 | −25,8 | 44/44 |
| G Konsey | 5:07,3–6:17,3 | −18,0 | 62/71 (P076–P077 ve kefen sessizliği) |
| H Hipodrom | 6:17,3–7:34,3 | −26,2 | 74/78 (P104 sonrası) |
| I Otuz beş gün sonra | 7:34,3–7:57,6 | −23,1 | 24/24 |
| J Gizli kitap | 7:57,6–9:36,5 | −27,2 | 99/100 |
| K Kefen | 9:36,5–10:13,0 | −28,0 | 36/38 |
| L Kapanış | 10:13,0–10:44,0 | −27,6 | 31/31 |

## Taşıyıcı noktalar (miksteki izler, RMS / tepe dBFS)
| Nokta | Müzik | Efekt | Miks |
|---|---|---|---|
| P001 alev, müzik yok (0:00–0:02,9) | sessiz (dijital sıfır) | −25,4 / −9,5 | −18,2 |
| P003 `kadın`dan önce | sessiz | −37,4 | |
| P003 `kadın` (0:07,9) + 2 sn, alçak tel | −26,2 / −16,0 | | |
| P008 `gemiye` (0:24,1) → P009 | sessiz | −35,5 (dalga, yelken, sayfa) | |
| P009 ana tema (0:25,7), ilk 4 sn | −28,4 / −15,2 | | |
| P045 müzik kesik (3:04,7–3:08,2) | sessiz | −38,6 (soğuk rüzgâr) | |
| P056 Nika! (3:49,2–3:50,4) | −39,7 (bitiş dronu) | **−17,5 / −2,9** (anlatım −16,9) | −14,2 |
| P056 sonrası müzik girer (3:50,7), 2 sn | −23,7 / −13,3 | | |
| **P086 `kefendir` + 1,25 sn (5:58,83–6:00,08)** | **sessiz (dijital sıfır)** | **sessiz** | **−75,4 RMS** |
| P086 sözcük sonu → P087 kesmesi (5:58,83–6:00,67, 1,84 sn) | sessiz | sessiz | −76,9 RMS |
| P087 kesmesi derin vuruş (6:00,67), ilk 1 sn | −24,1 / −12,3 | | |
| P104 uğultu kesilir (7:12,6–7:16,7) | sessiz | −44,3 (üç kâğıt kaldırma) | |
| P112 tema yeniden (7:43,4), ilk 4 sn | −29,0 / −16,4 | | |
| **P142 `kefendir` + 1,25 sn (9:52,73–9:53,98)** | **sessiz** | **sessiz** | **−80,9 RMS** |
| P142 sözcük sonu → P143 kesmesi (9:52,73–9:54,49, 1,76 sn) | sessiz | sessiz | −82,0 RMS |
| P143 yumuşak vuruş (9:54,5), ilk 1 sn | −29,5 / −18,6 (P087'den 5 dB hafif) | | |
| P147 tema son kez (10:13,0), ilk 4 sn | −28,3 / −16,2 | | |
| Bitiş beklemesi 10:31,6–10:43,0 (su, fener, alçak dron) | −30,8 | −38,7 | −30,2 |
| Son saniye 10:43–10:44 (kararmayla söner) | −37,6 | −51,7 | −37,4; son 0,1 sn −79 |

**Kefen sessizlikleri:** müzik ve efekt pencerenin bütününde dijital sıfır. Miksteki tek ses, anlatımın kendi `kefendir` sönümü: sözcük sonundan sonraki ilk 0,1 sn'de tepe −45,6 ve −48,8 dBFS. Ondan sonra kesmeye kadar anlatım da dijital sıfır (`build_vo.py` sessizliği). Pencere RMS'i −75 ve −81 dB; ölçüt (−60 dB altı) karşılanıyor.

## Telefon bandı (300 Hz–8 kHz; `stanford/tools/muzik_denetim.py` ölçütü: tonlu müzik > −55 dBFS ve konuşmada anlatımın 24 dB'den fazla altında değil)
- **Ölçüm:**
  - Müzik medyanı −42,3 dBFS. Konuşmada anlatımın medyan 19,9 dB altında; en kötü %10 dilimde 28,7 dB altında.
  - **Duyulan saniye 475/644 (%73).** İlk sürüm %43'tü.
  - Düzeltmeler: oktav ve iki oktav üst katman, alçak yatak dronlarının yükseltilmesi, boşluklara seyrek tel, konuşma altı kısmanın 8 → 4,5 dB'ye inmesi, müzik farkının 11 → 8,5 LU'ya inmesi.
- **≥ 5 sn duyulmayan aralıklar: 5 (40 sn).**
  - Dördü bilerek:
    - 0:00–0:08: P001–P003, `kadın`dan önce müzik yok.
    - 3:05–3:14: P045 müzik kesik, P046'da yalnız tek tek def (alçak).
    - 5:08–5:19: P076–P077, telin P078'de dönüşünden önceki boşluk. Benim tercihim; merkez isterse ince dron eklenir.
    - 7:13–7:20: P104 sessizliği ve P105 dronunun yavaş girişi.
  - Biri tercih: 6:43–6:48, P095'in "gün kaybedildi" notası ile P097 dronunun girişi arası.

## Dinleme listesi
1. **0:00,6** `Şehir`de tek derin vuruş, alev ve uzak kalabalık. Müzik yok.
2. **0:07,9** `kadın`da alçak tek tel girer. **0:13,7** `Theodora`da tel yükselir. **0:14,7** `Yıl`da damga.
3. **0:19,5** `ölecek`te kâğıt kaldırma. **0:20,9** `Ben`de uğultu kısılır.
4. **0:24,1** `gemiye`de yelken hışırtısı, müzik keskin kesilir. **0:25,3–0:25,7** sessizliğin içinde sayfa sesi. **0:25,7** ana tema.
5. **0:50,5 / 0:51,4** iki tezahürat (Yeşiller sol, Maviler sağ). Kalabalık mı duyuluyor, koro mu?
6. **2:51,2** tema girer, **2:53,8** tam (def). **3:04,3** kesik ve sayfa. **3:04,7** yalnız soğuk rüzgâr.
7. **3:34,1–3:37,3** "affet": iki tribün sırayla, sonra hep birlikte. **3:38–3:44** nal ve çentik kazıma.
8. **3:49,2 "NİKA!" korosu:** en kritik nokta. Stadyum bağırışı gibi mi duyuluyor (dua, ilahi ya da kilise korosu çağrışımı olmamalı)? Anlatımın "nika" sözcüğüyle üst üste. **3:50,7** müzik girer (derin vuruş ve Frig tema), ardından alev.
9. **4:40,8** "Hypatios!" bağırışı.
10. **5:18,8** `kadın`da P003'ün teli döner. Tel P081, P083 ve P085'te kalınlaşır.
11. **5:58,8 `kefendir` sonrası 1,84 sn tam sessizlik, 6:00,7'de derin vuruş.** Sessizlik kopukluk gibi mi duyuluyor? Vuruş fazla mı sert?
12. **6:41,1** "gün kaybedildi" notası, **6:42,3** tunç kapı: çan gibi okunmamalı.
13. **7:04,8–7:12,6** uğultu sıkışır, **7:12,6** kesilir. Ardından üç kâğıt kaldırma ve sessizlik.
14. **7:43,4** sayfa ve tema yeniden.
15. **9:11,5** kepenk. **9:12,0–9:12,7** sessizlik ve sayfa. **9:17,8** pres. **9:20–9:22** iki nota.
16. **9:52,7 `kefendir` sonrası 1,76 sn sessizlik, 9:54,5'te yumuşak vuruş.**
17. **10:13,0** tema son kez. **10:31,7** fener yanması. **10:31,6–10:44** su ve fener, alçak dron. **10:43–10:44** kararmayla birlikte söner.
18. **Genel:** telefon hoparlöründe dronun üst katmanları anlatımı örtüyor mu? Konuşmada müzik anlatımın ~20 dB altında; Sokrates'te 17 dB'ydi.

## Kalan riskler
- **Kulakla dinlenmedi.** Bütün sesler sentez. En çok kuşku: kalabalık bağırışlarının gerçekçiliği, ayı hırıltısı (P013), kahkaha (P005, P023) ve fısıltı (P122, P124). Kötü duyulan sesin düzeyi düşürülür ya da ses çıkarılır.
- Sınırlayıcı anlatım tepelerinde 4,7 dB'e kadar iniyor, LRA 3,9 LU. Anlatım sıkıştırılmış duyulursa `SIKISTIR_ORAN` 3 → 2 yapılır ya da `SINIR_DB` gevşetilir.
- **Render'da miks yeniden `loudnorm`dan geçirilmemeli** (iki kez işlenir). Gerekirse yalnız doğrusal kazançla.
- "Alçak tek tel" artık oktav katmanlı (telefon için). Tını tek telden biraz daha dolu.
- Bu oturumda commit yapmadım. `ses/` altındaki .py ve .json dosyaları dalda (`biyografi-theodora`) başka bir oturumun "ara durum" commit'leriyle zaten depoya girmiş görünüyor; bu RAPOR.md commit'lenmedi.
