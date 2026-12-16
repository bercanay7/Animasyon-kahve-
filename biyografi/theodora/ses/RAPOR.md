# Theodora: müzik, efekt ve miks (v2 + NİKA +3 dB; SES KİLİTLİ, 13 Aralık)

Film 644,0 sn. Seslendirme `vo/vo.wav` (637,15 sn) olduğu gibi; sona 6,85 sn sessizlik eklendi. Zamanlar `zaman/film.json` (plan başları, birleşmiş planlar için geçişler) ve `timeline.js` (sözcükler).

v2, Neon ve Carbon'un ilk miks dinlemesinden (`yapim_turlari/ses1/`) ve merkezin 12 maddelik listesinden geldi. Değişenler aşağıda "v2" başlığında.

## Çalıştırma
```
cd biyografi/theodora/ses
python3 muzik.py     # → $SES_CIKTI/muzik.wav  (~2 dk)
python3 efekt.py     # → $SES_CIKTI/efekt.wav  (~1,5 dk)
python3 miks.py      # → $SES_CIKTI/miks.wav + iz_*.wav (denetim için); ayarlar: miks_ayar.json
python3 denetim.py   # düzey eğrisi, taşıyıcı noktalar, telefon bandı → denetim.json
```
- `SES_CIKTI` öntanımlı: `/tmp/claude-0/s/844321680690/scratchpad/ses/`.
- Wav dosyaları depoya girmez.
- `vo.wav` ya da `film.json` değişirse dördü sırayla yeniden çalıştırılır.

## Yöntem
- **Yalnız numpy ile sentez** (scipy yok). Örnek ses, CC0 dosya, kredili ya da çevrimiçi üretim yok. `ASSETS.md`'ye yazılacak dış varlık yok.
- **Müzik (`muzik.py`):** Bizans tonu, re Dor; kapanışlarda Frig rengi (mi bemol → re).
  - Çalgılar:
    - TEL: alçak yaylı tel ve dron.
    - LİRA: yaylı ezgi.
    - PSALTER: mızraplı tel.
    - DEF: çerçeve davul.
    - DERİN: doruk vuruşu.
  - Tema kurye ve kum içindir. Theodora'ya ayrı motif ve koro yok.
  - Telefon bandı için dronların kök notasına bir oktav ve iki oktav üst katman eklendi.
  - Kesikte nota biter. Yankı bölge bölge hesaplandığı için kesikten önceki sesin kuyruğu kesikten sonra geri gelmez.
- **Efekt (`efekt.py`):** üç iz.
  - Yatak (ortam).
  - Olay (tek sesler).
  - Bağırış (kalabalık; kendi açık hava yankısıyla).
- **Miks (`miks.py`):**
  - Anlatıma yumuşak sıkıştırıcı (−24 dBFS, 3:1).
  - Müzik anlatımın 8,5 LU, efekt 13 LU altında.
  - Konuşmanın altında kısma: müzik −4,5 dB, efekt −6 dB.
  - Doğrusal kazançla −14 LUFS; 4× üst örneklenmiş, ileriye bakan sınırlayıcıyla −1,5 dBTP.

## v2: ne değişti
1. **Kalabalık bağırışları (dinî çağrışım; esnemez).** `ses_tek` baştan yazıldı.
   - Uyarım gürültü ağırlıklı (soluk). Perdeli katman yaklaşık −10 dB'de kaldı; titrek (±%6), boğaz pürüzlü (35–70 Hz kesik genlik), perdesi sonda %28 düşüyor.
   - Atak 5 ms; ünlüler kısa.
   - Perdeler 170–420 Hz arasında rastgele, bir merkeze oturmuyor (müziğin re'sinden koptu).
   - Her ses ±120 ms içinde dağınık geliyor (σ 80–90 ms).
   - Katedral kuyruğu kaldırıldı. Yerine kısa açık hava yankısı (0,6 sn) ve taş tribünden iki geri sekme (110 ve 235 ms, tizi kırpılmış) kondu.
   - "affet": yedi küçük öbek (14–24 kişi) iki tribünden düzensiz aralıklarla kısa "af-FET!" haykırıyor, sonda hep birlikte bir kez. Uzun ünlü yok.
   - "NİKA!": 200 ses, kısa "ni-KA!". "Hypatios!": 110 ses, kısaltılmış heceler.
2. **NİKA! kuyruğu "yani yen"i örtmüyor.**
   - `yani`de (3:49,99) bağırış izi 0,3 sn içinde −9 dB çekiliyor ve 1–3 kHz'te −6 dB çukur açılıyor.
   - Miksteki öne çıkarma (+12 dB) `yani`den 0,2 sn önce biter.
3. **Tunç kapı (6:42,3):** çınlayan kısmi yok. 80–300 Hz boğuk gövde darbesi, ardından kapı hareketine yayılan ağır taş-metal sürtünmesi (6:42,3–6:44,2) ve alçak gürleme.
4. **6:43–6:48 köprüsü:** "gün kaybedildi"den (6:41,6) P097'ye kadar −8 dB'lik re dronu (üst katmanlarıyla). 6:45 dış kesmesinde kül rüzgârı ve yangın uğultusu 1,5 sn'de yükselir.
5. **Kefen sessizlikleri:**
   - `kefendir`den sonra müziğin kendi 0,3 sn sönüşü (dronlar 0,3 sn bırakmayla, kesik sözcük sonu +0,3 sn'de).
   - Boşluk boyunca −55 dBFS oda tonu (kanal başına; kahverengi gürültü, 900 Hz altı). Artık dijital sıfır yok.
   - Derin vuruşlar yerinde.
6. **Fısıltı (P122, P124) kaldırıldı.**
7. **Kahkahalar kaldırıldı.** P023'te boğuk salon uğultusu var; P024 kesmesinden 0,55 sn önce (≈1:26,6) biter. P005'te odanın dışından boğuk uğultu. 0:30 ve 1:40'ta kahkaha katmanı yoktu.
8. **Ayı:** 0:39'daki kaldırıldı. Tek hırıltı B07 `ayı` sözüyle (1:01,05), kafes planı P018'in içinde, −3 dB. Nefesli gürültü ağırlıklı; altındaki titreşim pürüzlü ve düzensiz.
9. **Alev:**
   - Çıtırtı 14/sn'den 4/sn'ye indi; alçak (500–3000 Hz) ve yumuşak.
   - 150–520 Hz hava çekişi önde; 200–350 Hz'te −6 dB oyuk.
   - Darağacı çatırtısı (3:14) −3 dB.
10. **Bitiş dalgası:**
    - Tiz köpük %35'e indi (3–8 kHz yumuşak).
    - −2,5 dB; giriş 2,5 sn'de açılıyor.
    - Son dron +2 dB, suyun önünde.
    - Son saniyede müzik ve efekt üstel eğriyle −60 dB'e söner.
11. **Müzik:**
    - 2:51–3:04: lir ve mızrap −2 dB, dron +2 dB.
    - Tel dronundaki kısmi titreşimi (döngü gibi duyulan nabız) %15'ten %6'ya indi.
    - Üç çıplak dron penceresi: 2:05–2:12, 8:49–8:57 (P129 notası kaldırıldı), 9:13–9:19.
    - Ayasofya kabarması (7:43) %25 ölçülü: lira −2,5 dB, mızrap −2,5 dB; dron aynı.
12. **5:08–5:19:** müzik yok. Duvar arkası Hipodrom uğultusu +2,5 dB ve `kadın`a (5:18,8) kadar asılı.

Reddedilen yok; 5:50–5:58 konuşma yükselişine dokunulmadı.

## Sonuç (v2)
- **miks.wav:**
  - −14,00 LUFS, −1,50 dBTP, LRA 3,8 LU.
  - 644,000 sn, 48 kHz stereo.
  - Sınırlayıcı en derin 4,7 dB'de çalıştı (anlatım tepeleri).
- **Müzik düzey eğrisi (ham `muzik.wav`):**
  - Medyan −25,4 dBFS, −60 dB üstü 620/644 sn.
  - Miksteki hali: medyan −32,5 dBFS, −60 dB üstü 618/644 sn.
  - Saniye saniye eğri: `$SES_CIKTI/muzik_duzey.txt` ve `muzik_duzey_miks.txt` (sütunlar: ham, miks, telefon bandı).

| Bölüm | Zaman | Medyan (ham) | −60 üstü |
|---|---|---|---|
| A Gemiler, kanca | 0:00–0:25,7 | −16,0 | 19/26 (0:00–0:07,9 bilerek müziksiz) |
| B Kumda üç kız | 0:25,7–1:16,9 | −26,5 | 52/52 |
| C Sahne | 1:16,9–1:55,0 | −25,2 | 40/40 |
| D Jüstinyen | 1:55,0–3:04,7 | −25,6 | 70/70 |
| E İsyan | 3:04,7–4:24,5 | −22,3 | 78/81 (P045 kesik) |
| F İncil ve gerdanlık | 4:24,6–5:07,3 | −26,9 | 44/44 |
| G Konsey | 5:07,3–6:17,3 | −18,2 | 63/71 (P076–P077, kefen) |
| H Hipodrom | 6:17,3–7:34,3 | −24,8 | 74/78 (P104 sonrası) |
| I Otuz beş gün sonra | 7:34,3–7:57,6 | −23,1 | 24/24 |
| J Gizli kitap | 7:57,6–9:36,5 | −26,4 | 99/100 |
| K Kefen | 9:36,5–10:13,0 | −24,6 | 37/38 |
| L Kapanış | 10:13,0–10:44,0 | −24,8 | 31/31 |

## Taşıyıcı noktalar (miksteki izler, RMS / tepe dBFS)
| Nokta | Müzik | Efekt | Anlatım | Miks |
|---|---|---|---|---|
| P001 alev, müzik yok (0:00–0:02,9) | sessiz | −26,4 / −12,4 | −19,1 | −18,3 |
| P003 `kadın` (0:07,9) + 2 sn | −25,8 / −15,5 | | | |
| P008 `gemiye` → P009 | sessiz | −35,4 | | |
| P009 ana tema (0:25,7), 4 sn | −27,8 / −14,7 | | | |
| P045 müzik kesik | sessiz | −40,1 (rüzgâr) | | |
| P056 NİKA! penceresi (3:49,2–3:50,4) | −40,2 | −22,0 / −4,8 | −16,2 | −15,2 |
| **NİKA! kuyruğu 229,4–230,8 sn** | −31,4 | **−22,6** | **−17,4** | −16,1 |
| **`yani yen` üstü (229,99–230,42)** | −48,7 | **−30,3** | **−16,3** | −16,2 |
| `yani` öncesi 0,2 sn → `yani` +0,3–0,5 sn (bağırış izi) | | **−17,9 → −30,2 (12,3 dB düşüş)** | | |
| P056 sonrası müzik girer (3:50,7), 2 sn | −24,1 / −14,5 | | | |
| P086 `kefendir` sonu → +0,3 sn (müziğin sönüşü) | −24,7 / −16,0 | sessiz | | −24,7 |
| **P086 sönüşten kesmeye (5:59,2–6:00,7)** | sessiz | sessiz | −88,6 | **oda tonu −58,0 (kanal başına −55)** |
| P087 derin vuruş (6:00,67), 1 sn | −23,7 / −12,2 | | | |
| P096 tunç kapı (6:42,3–6:44,2) | −30,7 | −35,7 / −19,3 | | |
| 6:43–6:48 köprü | −34,3 / −22,4 | −35,0 (kül rüzgârı, yangın) | | |
| 5:08–5:19 duvar arkası | −55,8 (bilerek müziksiz) | −37,7 | | |
| P104 uğultu kesilir (7:12,6–7:16,7) | sessiz | −43,8 | | |
| P112 tema yeniden (7:43,4), 4 sn | −29,3 / −18,7 | | | |
| P142 `kefendir` sonu → +0,3 sn | −32,5 / −23,1 | sessiz | | −32,5 |
| **P142 sönüşten kesmeye (9:53,1–9:54,5)** | sessiz | sessiz | −90,8 | **oda tonu −58,7 (kanal başına −55)** |
| P143 yumuşak vuruş (9:54,5), 1 sn | −29,1 / −18,5 | | | |
| P147 tema son kez (10:13,0), 4 sn | −25,3 / −13,2 | | | |
| Bitiş beklemesi 10:31,6–10:43,0 | −28,2 | −41,9 (dalga −2,5 dB) | | −28,1 |
| Son saniye (üstel kararma) | −38,7 | −51,1 | | −38,7; son 0,1 sn −88,9 |

- **NİKA! / anlatım:** 229,4–230,8'de efekt anlatımın 5,2 dB altında; v1'de 1,4 dB üstündeydi. "yani yen" üstünde 14 dB altında. Bağırış izi `yani`den sonra 0,3 sn içinde 12,3 dB düşüyor; istenen en az 8 dB.
- **Bağırışın gücü:** "nika" sözcüğü boyunca efekt −23,4 dB, anlatım −13,7 dB (miks öne çıkarması +12 dB). Bağırış artık anlatımın altında. Az duyulursa `miks_ayar.json`'da `ONE_NIKA_DB` yükseltilir; bu yalnız `yani`den önceki pencereyi etkiler.
- **Kefen pencereleri:** `kefendir`den sonra müzik 0,3 sn kendi sönüşüyle iner, sonra müzik ve efekt dijital sıfır. Miksin tabanı oda tonu: −55 dBFS kanal başına, iki kanalın ortalamasında −58.

## Telefon bandı (300 Hz–8 kHz; `stanford/tools/muzik_denetim.py` ölçütü)
- Müzik medyanı −42,2 dBFS. Konuşmada anlatımın medyan 19,8 dB altında; en kötü %10 dilimde 29,7 dB altında.
- **Duyulan saniye 474/644 (%73)**, v1 ile aynı.
- **≥ 5 sn duyulmayan aralıklar: 7 (54 sn); hepsi bilerek.**
  - 0:00–0:08: soğuk açılış.
  - 3:05–3:14: P045 kesik.
  - 5:08–5:19: duvar arkası.
  - 7:13–7:20: katliam sessizliği.
  - 2:06–2:11, 8:53–9:00, 9:12–9:19: v2'nin "yalnız çıplak dron" pencereleri. Kök dron 300 Hz altında olduğu için telefonda duyulmuyor; televizyonda ve kulaklıkta duyulur.
- 6:43–6:48 aralığı köprüyle kapandı.

## Dinleme listesi (v2)
1. **0:00–0:04** alev: hava çekişi önde, çıtırtı seyrek. Plak pıtırtısı kalmadı mı?
2. **0:07,9** `kadın`da tel. **0:24,1** `gemiye` kesik. **0:25,7** tema.
3. **1:01,05** ayı hırıltısı (kafes planı, `ayı bakıcısı`): nefesli mi, bas osilatör mü?
4. **1:23–1:26,6** boğuk salon uğultusu kesmeden önce bitiyor mu?
5. **2:05–2:12** yalnız çıplak dron. **2:51–3:04** evlilik ve taç: dron baskın mı?
6. **3:14** darağacı çatırtısı anlatımın altında mı?
7. **3:34–3:38 "affet":** kısa, kopuk tribün haykırışları. Yakarış ya da manastır uğultusu kalmadı mı? (En riskli nokta.)
8. **3:49,2 "NİKA!":** stadyum bağırışı mı, koro mu? **3:49,99 "yani yen"** açık mı?
9. **4:40,8 "Hypatios!"** koro cevabı gibi değil, bağırış gibi mi?
10. **5:08–5:19** duvar arkası uğultu, gerilim asılı.
11. **5:58,8 `kefendir`:** 0,3 sn sönüş, oda tonu, **6:00,7** derin vuruş. "Ses koptu" hissi gitti mi?
12. **6:42,3–6:44,2** tunç kapı: gövde darbesi ve sürtünme. Çan ya da gong okunmuyor mu? **6:43–6:48** re köprüsü; **6:45** kül rüzgârı yükselir.
13. **7:13–7:20** katliam sessizliği, değişmedi. **7:43** Ayasofya kabarması ölçülü mü?
14. **8:25–8:36** fısıltı yok. **8:49–8:57** ve **9:13–9:19** çıplak dron.
15. **9:52,7 `kefendir`:** sönüş, oda tonu, **9:54,5** yumuşak vuruş.
16. **10:31–10:44** dalga yumuşak, dron önde, **10:43–10:44** üstel kararma.

## Kalan riskler
- v2 de kulakla dinlenmedi; değişiklikler ölçümle doğrulandı. Bağırışların (özellikle "affet") dinî çağrışım taşıyıp taşımadığı ancak dinleyerek kesinleşir.
- Bağırışlar gürültü ağırlıklı oldu ve öne çıkarma sınırlı. NİKA! v1'den belirgin biçimde alçak (anlatımın ~10 dB altında); "tek büyük bağırış" zayıf kalırsa `ONE_NIKA_DB` yükseltilir.
- Telefonda üç çıplak dron penceresi duyulmuyor; istek doğrultusunda bilerek.
- Sınırlayıcı anlatım tepelerinde 4,7 dB'e kadar iniyor; LRA 3,8.
- Render'da `miks.wav` yeniden `loudnorm`dan geçirilmemeli.
- Commit yapılmadı.

## Son ayar ve kilit (13 Aralık)
Neon ve Carbon v2'yi dinledi; 8 maddenin 8'i tuttu, koro, ayin ya da dua çağrışımı kalkmış. Merkezin kararıyla yalnız tek değişiklik yapıldı: `miks_ayar.json` → `ONE_NIKA_DB` 12 → **15** (+3 dB). Bu ayar yalnız `yani`den 0,2 sn önce biten NİKA! penceresini etkiler. `muzik.py` ve `efekt.py` yeniden çalıştırılmadı; yalnız `miks.py` ve `denetim.py` çalıştı. Bundan sonra ses kilitli.

**Son ölçümler**
- miks.wav: **−14,00 LUFS, −1,50 dBTP**, LRA 3,8 LU; sınırlayıcı en derin 4,7 dB; telefon bandı 474/644 sn (%73).
- 3:48,8–3:49,5 atak: efekt −25,5 dB.
- "nika" sözcüğü: efekt −20,4 dB, anlatım −13,8 dB.
- NİKA! penceresi 229,4–230,8 sn: efekt −20,0 dB, anlatım −17,5 dB. Efekt anlatımın 2,5 dB altında; v2'de 5,2 dB altındaydı.
- **`yani yen` üstü (229,99–230,42): efekt −30,3 dB, anlatım −16,3 dB → fark 14,0 dB.** Koşul (en az 8 dB) karşılanıyor; v2 ile aynı.

**sha256**
- `miks.wav`: `f1aaf72c0b948ae5e3b4422efd5095fb61d5764fafb4db17931ccde5a3e121bf`
- Girdiler (numpy 2.5.3 ile üretildi):
  - `muzik.wav`: `3a624b0d21745f7d998b5620c6911479a2e02e6063debe1927ca2218cd28eb51`
  - `efekt.wav`: `52a17caa81202d6debaa06cb636f108623239a303689243a5164dba114ee9d97`

**Belirlenimcilik**
- Bütün rastgelelik tohumlu (`default_rng`: müzik 532, efekt 1453, oda tonu 55; yankılar sabit tohumlu). Saat ya da ağ girdisi yok.
- `miks.py` bu makinede iki kez art arda çalıştırıldı; iki çıktı bayt bayt aynı (sha256 yukarıda).
- Sıra: `muzik.py` → `efekt.py` → `miks.py`. `miks.py`, `muzik.wav` ve `efekt.wav`'ı okur; o yüzden önce bu iki dosyanın sha256'sı karşılaştırılır.
- Uyarı: kayan noktalı FFT sonuçları başka bir makinede, başka numpy sürümünde ya da başka bir CPU'da en son bitte değişebilir. 16 bit nicemlemede bu ender olarak birkaç örneği değiştirir. sha256 tutmazsa önce `muzik.wav`/`efekt.wav` hash'lerine bakılmalı, sonra ölçümlerle (LUFS, dBTP, düzeyler) karşılaştırılmalı.

## Yeniden kurgu (16 Aralık): izler yeni sıraya taşındı, yeniden miks
- **Yöntem:** müzik ve efekt yeniden bestelenmedi. Kilitli izler, görüntüyle aynı zaman eşlemesiyle yeni sıraya taşındı (`ses/yeniden_ses.py`, `zaman/yeni.js`). Ses ve görüntü aynı eşlemede, senkron korunuyor.
  - **Kaynak izler:** `ortak.py` artık `SES_TL`, `SES_FILMJSON` ve `SES_SURE` ortam değişkenlerini okuyor. `zaman/eski/` ile çalıştırınca kilitli izler bit bit aynı çıkıyor: muzik `3a624b0d…`, efekt `52a17caa…`.
  - **Müzik:**
    - her parça hız 1 ile alınıyor, perde değişmiyor;
    - eski zamanda > 0,5 sn sıçrayan eklemde 0,45 sn eşit güçlü çapraz geçiş var (10 eklem);
    - araya sokulan kısa planlarda (Prokopios, P011, J'deki P079) müzik sıçramıyor, çevresiyle sürüyor;
    - Y2'de beş görüntü penceresi yerine P029'dan (tanışma) tek parça sürüyor.
  - **Efekt:** görüntüyle birebir (19 eklem, 0,04 sn geçiş). Araya sokulan planın sesi de birlikte geliyor (ör. Prokopios'un kalemi).
- **Miks** (`SES_CIKTI=… SES_SURE=550.095 python3 ses/miks.py`):
  - `miks_ayar.json` `VO_KAZANC`: G05 −2,0 dB (merkezin notu; [firmly] cümlesi komşularından +3,5 dB öndeydi).
  - `ortak.py` `SESSIZ`: kefen pencereleri artık plan yerine sonraki cümleden (`S('G11') − 0,2`, `S('K04') − 0,2`). Kilitli filmde aynı değerler (360,667 ve 594,487).
- **Sonuç** (550,10 sn): **−14,00 LUFS, −1,50 dBTP**, LRA 4,1 LU; sınırlayıcı en derin −4,7 dB.
  - Müzik −60 dB üstü 525/550 sn, medyanı −25,4 dB.
  - Müzik eklemlerinde tık yok: en büyük örnek farkı 0,040, izin 99,99. yüzdeliği 0,036, sıçrama yok.
  - sha256 `miks.wav` `b7e2bbc71a707745…`.
- **Dinlenecekler:** 0:26 (kanca → idam), 2:45 (G02 → geri dönüş), 3:15–3:26 (Y2, tek müzik parçası), 3:40 (Y3 → konsey), 6:33 (J'deki P079).
