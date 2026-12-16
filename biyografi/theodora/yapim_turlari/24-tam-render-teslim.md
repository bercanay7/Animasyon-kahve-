# Yapım turu 24: yeniden kurgu, tam render ve teslim denetimi (16 Aralık)

## Dosya
- YouTube kopyası: 9:10,10, 1920×1080, 30 fps, H.264 CRF 18 + AAC 256k, BT.709, ses dili `tur`, 356,3 MiB.
  - Görüntü 26 dk'da render edildi (`render.js`, 3 işçi). Ses `ses/` hattından (`RAPOR.md`'nin son bölümü), ffmpeg ile birleştirildi.
- Merkezde yeniden kurma (girdilerin hepsi depoda; kilitli ses izlerinin kaynağı `ses/muzik.py`, `ses/efekt.py`):
  ```
  cd biyografi/theodora
  VO_SIRA=vo/sira_v3.json python3 tools/build_vo.py && python3 tools/yeniden_diz.py vo/sira_v3.json
  S=/tmp/th; SES_TL=zaman/eski/timeline.js SES_FILMJSON=zaman/eski/film.json SES_SURE=644 SES_CIKTI=$S/eski python3 ses/muzik.py && SES_TL=zaman/eski/timeline.js SES_FILMJSON=zaman/eski/film.json SES_SURE=644 SES_CIKTI=$S/eski python3 ses/efekt.py
  SES_ESKI=$S/eski SES_CIKTI=$S/yeni python3 ses/yeniden_ses.py && SES_CIKTI=$S/yeni SES_SURE=550.095 python3 ses/miks.py
  cd ../.. && WORKERS=4 node $PWD/biyografi/gorsel/tools/render.js "biyografi/theodora/test/film/film.html" $S/video.mp4
  ffmpeg -i $S/video.mp4 -i $S/yeni/miks.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -metadata:s:a:0 language=tur -shortest -movflags +faststart $S/theodora_youtube.mp4
  ```
  - Beklenen miks sha256: `b7e2bbc71a707745…`.
  - Süreler: müzik ≈ 2 dk, efekt ≈ 2 dk, render 4 çekirdekte ≈ 26 dk.

## teslim_denetimi.py: GEÇTİ (23 geçti, 3 uyarı, 0 kaldı)
- **srt_ses ilk turda KALDI:** rakamlı iki öbek ("Yıl 532.", "1623'te.") sesin ilk sözcüğünde bitiyordu. `tools/srt_yeniden.py` öbeği son sesli sözcükte bitirecek biçimde düzeltildi; 91/91 geçti.
- **Uyarılar:**
  - `tts_alt`: 34 okunuş farkı, bilerek (Teodora, Prokopyos, sayılar).
  - `erken_soyut`: E09 (1:09). "Nika!" olayın kendisi, soyut değil.
  - `donuk_plan`: aşağıda.

## donuk_kare.py (teslim kopyası; `test/donuk_kare_yeniden.json`)
| Aralık | Plan | Hüküm |
|---|---|---|
| 1:14,4–1:16,1 (1,73) | P056 | "NİKA!" yazısının çakıldığı an; kalabalık donar, yazı tutulur. Vuruş, bilinçli sayılabilir. Neon Nika'ya 5/5 verdi. |
| 4:00,5–4:02,1 (1,57) | P082 | Söz 3 (sehpada mor kumaş). Eşiğe yakın; kilitli filmde ölçülmemişti (eski teslimde bulunmadı). |
| 4:22,3–4:24,4 (2,10) | P086 | Bilinçli (söz doruğu). |
| 5:53,6–5:55,2 (1,63) | P107 → P108 | Sayıların planının sonu ve rıhtım avlusunun başı. Eşiğe yakın; eski teslimde bulunmadı. |
| 6:12,9–6:14,5 (1,57) | P113 | Bilinçli (sayfa geçişi). |
| 8:18,5–8:20,1 (1,53) | P142 | Bilinçli (kefendir sonrası). |
| 8:58,0–9:10,0 (12,0) | P150b | Bitiş ekranı (12,4 sn; fener ışığı suya düştükten sonra iki öğe). |
- Yeni kurgu yeni bir durgunluk getirmedi: üç eşik-yakını aralıkta eşleme hızı 1 (gerilen boşluk değil).
- Eski teslimdeki altı aralık (P084, P085, P123, P130, P139, P140) artık yok.
- Takılma 0.

## Simge taraması
- Her plandan bir kare: 121 plan, `zaman/yeni_planlar.md` sırasıyla, plan süresinin %60'ında. Kilitli filmle aynı planlar 13 Aralık taramasından geçmişti.
- Yeni ya da değişen kareler: Jüstinyen etiketi, Prokopios'un kızsız sayfası, P011'in araya girişi, Y2'nin beş penceresi, Y3 ve "18 OCAK 532", J'deki P079, B05'te kafessiz P014, sarkan altı plan.
- Yeni bir simge okuması görmedim. Kural değişikliği (16 Aralık) de not edildi: düzenli tribün sırası tek başına bulgu sayılmıyor.

## Neon ve Carbon sonrası son teslim (16 Aralık akşam)
- **Neon düzeltmeleri** (b517b268, 81e870de, 91b4eada):
  - J'deki araya giriş çıktı.
  - "532 – 548" damgası eklendi.
  - Kısa yazılar ≥ 1,5 sn.
  - Etiket alt satırları koyu zeminli.
  - ESKİ AYASOFYA alevden uzağa alındı.
  - Bitişte gemiler daha belirgin salınıyor.
  - Hipodrom kapasitesi notu eklendi; K34 güveni B'ye indi.
- **Carbon düzeltmesi** (cd27a2ae): P116 memurları dik, sıra bozuk; eğilen yok. Tam boyda yeniden tarandı.
- **Son dosya:** 9:10,10; YouTube 356,3 MiB; telefon H.265 53,2 MiB. Miks sha256 `ccf9ea0a2640518e…`, −14,0 LUFS, −1,3 dBTP.
  - teslim_denetimi GEÇTİ: 22 geçti, 3 uyarı, 0 kaldı.
  - `konusmasiz_ses` geçti: kuyruk anlatımın 11,4 dB altında.
- Kullanıcıya gönderildi: YouTube kopyası, telefon kopyası, üç kapak, SRT.
