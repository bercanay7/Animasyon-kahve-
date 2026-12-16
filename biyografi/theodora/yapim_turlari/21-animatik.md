# Yapım turu 21: yeniden kurgu, animatik (16 Aralık)

## Yöntem: zaman eşlemesi, plan kodu değişmeden
Kilitli filmin verisi `zaman/eski/` altında donduruldu: timeline, planlar, film. Bu filmle 13 Aralık'ta kilitlenen film aynı.
`test/film/film.html` artık bu dondurulmuş veriyle planları kuruyor. `test/film/yeniden.js` ise yeni sıradaki her T anını kilitli filmin τ(T) anı olarak çiziyor.

- **Eşleme:** `tools/yeniden_diz.py` → `zaman/yeni.js`.
  - Konuşma bölümü hız 1 ile eşleniyor; aynı klip olduğu için sözcüğe bağlı eylemler aynı sözcükte kalıyor.
  - Cümle sonrası boşluk, eski boşluğa doğrusal gerilerek eşleniyor; donma yok.
  - Yeni cümleler (Y1–Y3) ve araya sokulan planlar `tools/yeniden.json`'da.
- **Geçişler:** yeni kesmede eski planın geçişi, yeni sıradaki önceki bloğun son karesinden yapılıyor.
  - Bir planın geçişi boşlukta erken başlıyor ve o plan yeni sırada hemen ardından gelmiyorsa, geçiş yapılmıyor; önceki plan sürüyor.
  - Bunun yazı katmanı da aynı kuralla.
- **Ölçüm araçları:** `shotList` yeni zamanı görüyor. Bir eski plan iki yerde kullanılıyorsa ikinci kullanım `~1` ekiyle ayrı plan olarak listeleniyor.
- **Doğrulama:**
  - `?eski=1` kilitli filmi veriyor.
  - Eşlemenin kayması olmayan bir anda (5 sn) iki sayfa piksel piksel aynı.
- **Yeniden üretim:**
  ```
  cd biyografi/theodora
  VO_SIRA=vo/sira_v3.json python3 tools/build_vo.py
  python3 tools/yeniden_diz.py vo/sira_v3.json
  ```
  - İlk komut `timeline.js` ve `vo/vo.wav`'ı yazar; ikincisi `zaman/yeni.js`'i.
  - Kilitli teslimin sesi: değişkensiz `build_vo.py`, ama `timeline.js`'i de eskiye döndürür; dikkat.

## Yeni sıradaki kesmeler ve ölçek (sıra v3)
| Yeni an | Kesme | Ölçek |
|---|---|---|
| 0:16,4 / 0:22,6 | A06 → **Y1** (P140: "o meşhur cümle") → A07 | orta → yakın → geniş |
| 0:32,0 | A09 (P008) → E01 (P045, "OCAK 532", zaman geçişi P008'den) | yakın → geniş |
| 0:47,9 / 0:53,4 | E04 → B05 (P014, takımlar) → E05 | geniş → orta / geniş |
| 1:09,9–1:11,2 | E07 "affet" → **P048 araya** (kayıkla kaçırılan iki adam) → E08 | orta → geniş → yakın |
| 1:39,6–1:41,1 | E12 "Jüstinyen" → **P003 araya** (konsey odasında tahttaki imparator, etiket **JÜSTİNYEN · imparator**) → P062 | orta → geniş → geniş (P003 orta'ya iner) |
| 2:23,7–2:25,4 | F06 "Prokopios'a göre" → **P020 araya** (tarihçinin kalemi, etiket **PROKOPIOS · tarihçi, çağdaşı**) → P072 | orta → ayrıntı → orta |
| 2:51,4 | G02 → B01 (P009, "OTUZ YIL ÖNCE" damgası) | orta → geniş |
| 2:56,1–2:57,2 | B01 → **P011 araya** (çelenkli kızlar, B02'nin planı; ölçek kırar) → B03 | orta → yakın → orta |
| 3:20,9–3:31,1 | **Y2:** P023 sahne → P029 tanışma → P041 yasa metni → P037 kapalı kapı → P040 kırık sürgü | geniş → orta → yakın → orta → orta (kapalı → açık kapı: eşleşen kesme, bilerek) |
| 3:44,7 / 3:48,0 | D10 → **Y3** (P076, geçidin kesiti; G01'in planı yeniden) → G03 | orta → geniş → orta |

- **Etiketler:** ad Bebas, `trBuyuk` kuralıyla (PROKOPIOS noktasız I, JÜSTİNYEN Türkçe ad); altında unvan italik. İkisi de araya sokulan planın içinde kalıyor; başka bir figürün üstüne düşmüyor.
  - Taslaktaki "E12'de etiket" uygulanmadı: E12'nin planında Jüstinyen yok, üç görevli var; etiket onlardan birini Jüstinyen gösterirdi.
  - Aynı sorun F06'da da vardı: Prokopios'un etiketi Hypatios'un üstüne düşerdi.
- **E14'teki ev:** P065'te yanan ev, Hypatios'un (P072) arka planından ayrı; kare bakılacak (Neon sorusu).
- **Y1, Y2, Y3:** çekim gelince gerçek sözcük zamanlarıyla yeniden eşlenecek. Tarif aynı kalır, yalnız süreler değişir.

## Bilinen
- P140 (sarkan plan listesinde) artık iki yerde: Y1 ve K01. Sarkma düzeltmesi ikisine de geçer.
- Yer tutucu süre tahmin; gerçek çekimle Y2'nin iç kesmeleri cümle sınırlarına oturtulacak (pay oranları değil sözcük zamanları).
