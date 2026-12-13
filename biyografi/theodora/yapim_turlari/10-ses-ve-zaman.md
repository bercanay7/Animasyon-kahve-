# Yapım turu 10: ses hattı, gerçek zaman ve sesli kanca

Tarih: 13 Aralık 2026. Seslendirme merkezden geldi (commit 4b917ae3; 12 bölüm × 2 çekim). `vo/secim.json` Neon karşılaştırmasından gelene kadar bütün bölümler `a` çekimiyle kuruldu.

## Ses hattı (kredisiz)
- `tools/build_vo.py` (Ölümsüzlük'ten) çekimleri `vo/plan.json` sessizlikleriyle birleştiriyor: `vo/vo.wav` (depoya girmez, `.gitignore`) ve `timeline.js` (CUES, WORDS, DUR). Sessizliklerin sözlüğü:
  - önce 0,4 sn; varsayılan 0,35; bölüm arası 0,25; son 5 sn;
  - nefes payı I01, J09, K01'de 0,6, G10 ve K03'te 1,25.
- **Kelime zamanları:**
  - ElevenLabs'in `kelimeler`i varsa ondan.
  - Yoksa (s04, s07b, s09) `tools/hizala_cumle.py` (Narkissos'tan) ile cümle düzeyinde hizalama.
  - `tools/merge.json` rakamla yazılmış ve tek okunuşta bölünen sözcükleri birleştiriyor (`525'te`, `527'de`, `537'de`, `27`).
- **Süre:** anlatım 628,68 sn, film 633,68 sn. Yazım modelinden %18 kısa: Emrullah modelden hızlı okuyor.

## Zaman: `tools/zamanla.py`
- **Ne yapıyor:** `cekim.md`'nin plan ve çapa sözcüklerini gerçek kelime zamanlarına metinle eşliyor.
  - Önce tam eşleşme, sonra önek. "Kapısı" bu sıra olmadan "kapıdan"a gidiyordu.
  - Cümle ortasında başlayan plan, ilk çapasından geriye doğru bulunuyor.
- **Çıktı:** `zaman/planlar.json` ve `zaman/planlar.js` (`window.ZAMAN`). Sayfalar plan başını, çapaları ve kamera anahtarlarını buradan alıyor; anahtarlar `sure/msure` oranıyla ölçekleniyor.
- **Sonuç:**
  - 156 plan, ortalama 4,06 sn.
  - 3 sn altı 40 plan: 6'sı kancada, 34'ü gövdede. 9 sn üstü 1 plan (P150, kapanış).
  - 404 çapa, yani 10 sn'de 6,43.
  - İhlaller: çapa arası < 0,6 sn 35, ilk çapa < 0,5 sn 17, son çapa ile kesme arası < 0,7 sn 8.
- **Merkeze öneri (cevap bekleniyor):**
  - Kanca hızlı kalsın.
  - Gövdedeki 34 kısa plan aynı setteki komşusuyla birleşsin.
  - Dolgu çapalar atılsın.
  - Hedef ≈ 120–125 plan, ortalama 4,7–5,0 sn.
  - Kararlar `cekim.md`'ye "Yapımdan gelen değişiklikler: zaman" diye yazılacak.

## Sesli kanca animatiği (P001–P010)
- **Sayfa:** `test/kanca/sesli.html`, `timeline.js` ve `zaman/planlar.js` ile çalışıyor. Süre `ZAMAN.P011a.bas + 0,4` = 31,9 sn.
- **Sessiz sürümden farkı:**
  - P003'te baş çevirme `alıyor`a taşındı; eski adım atıldı.
  - P008'de `biner` kalktı: gerçek sürede çapa arası 0,4 sn kalıyordu.
  - P009'da gölge `otuz`a bağlandı.
- **Kurdele (merkez kararı, Sabit 2 istisnası):**
  - P009 ve P010'da ayakta duran kızda (Theodora) küçük mor kurdele: `kurdele()`, renk `rgb(88,52,104)`.
  - Elipsler baş siluetinin dışına taşınmış; yakın planda seçiliyor, genişte seçilmiyor. Kare: `kareler/10/kurdele.jpg`.
  - P019a'dan P043 `taç`a kadarki taşıma tam film kurulurken yapılacak.
- **Render:** `WORKERS=4 CRF=22 PRESET=veryfast`, 1 dk 50 sn (456 ms/kare tek işçi eşdeğeri). Ses `vo.wav`'ın 0–31,93 sn kesiti.
- **Ölçüm (`gorsel/tools/olc.py`):**
  - Senkron ±0,2 sn içinde 10/14, ortalama mutlak fark 0,21 sn.
  - Dışarıda kalanlar:
    - P001 `yanıyor` +1,07 sn: alevin ilk karesi küçük, ölçüm bölgesi tabanı geç aşıyor.
    - P006 `Theodora` −0,40 sn: kamera itişi ölçüm bölgesine giriyor.
    - P009 `otuz` −0,48 sn ve P010 `kız` −0,49 sn: plan girişinin geçişi bölgeye düşüyor.
    - Görünmedi (4): P003 `bir`, `alıyor`; P007a `hipodrom`; P008 `gemiye`. Küçük ve yavaş eylemler eşiği aşmıyor.
    - Bu sapmalar ölçüm bölgesinin gürültüsü; karede eylemler kelimeyle birlikte (`kareler/10/*_480.jpg`, eylem + 0,35 sn).
  - Donma yok. En uzun eylemsiz aralık 2,08 sn. Ortalama plan 3,19 sn; 10 sn'de 5,6 eylem.
  - Ölçek sırası: P003→P005 genis→genis (sessiz sürümde de böyle, kancada bilerek; P005 sahne kapısı).
- **Kareler:** `kareler/10/` (plan ve eylem kareleri 480 px, `planlar.json`).

## Sıradaki
- Merkez: sesli kancayı Neon ve Fable'a okutmak (render komutu raporda).
- Gelecek kararlar:
  - `vo/secim.json` gelince `build_vo.py` ve `zamanla.py` yeniden çalışacak; yalnız değişen bölümler hizalanacak.
  - Plan birleştirme cevabından sonra tam film animatiği kurulacak.
  - three.js Hipodrom kararından sonra P007a-b, P009, P104 ve P148 3B'ye taşınacak.

## Çekim seçimi ve planlı sessizlikler (merkez, 13 Aralık)
- **Çekim seçimi:** `vo/secim.json` merkezden geldi; B'ye geçenler s01, s04, s05 ve s06.
  - `build_vo.py` artık `"s01": "b"` biçimini okuyor.
  - Dört bölümün kelime zamanları zaten vardı. s04_b cümle hizalamasıyla, ötekiler ElevenLabs kelimeleriyle.
  - Kanca (s00) A'da kaldı; P011a başı 31,45 sn (0,05 sn erken).
- **Planlı sessizlikler (toplam):**
  - H10 0,9; H11 1,2; G10 ve K03 1,5; L03 1,0.
  - I03 1,0: bölüm sonu olduğu için `plan.json`'da 0,75 + secGap.
  - F08 0,8: aynı nedenle 0,55 + secGap.
  - Bu boşluklarda görüntü donmayacak: ışık, duman ya da kum sürecek.
- **Düzey:** H11 `[softly]` cümlesi bölümün medyan sesli düzeyine çekildi (+5,5 dB; `plan.json` `esitle`, tavan +9 dB). L04 `[softly]` düşüşü yalnız 1,4 dB: kapanış sorusu yumuşak kalsın diye eşitlenmedi.
- **Süre:** film 637,15 sn (10:37), anlatım 632,15 sn.

## Plan birleştirme (merkez onayı, 13 Aralık)
- **Hat:**
  - `tools/birlestir.py` `zaman/planlar.json`'u ve `tools/birlesim.json`'daki kararları okuyor, birleşmiş listeyi `zaman/film.json` ve `zaman/film.js`'e (`window.FILM`) yazıyor; rapor `zaman/rapor.md`'de.
  - `zaman/planlar.json` cekim.md'nin planlarını ham hâliyle tutmaya devam ediyor; kanca sayfası onu kullanıyor.
- **Sonuç:**
  - 156 → 132 plan. 24 birleşme, P150 bölündü.
  - Ortalama 4,83 sn, kanca dışında 4,96 sn; 9 sn üstü plan yok; ardışık aynı ölçek yok.
  - Çapa 359 (10 sn'de 5,6); 45 çapa seyreltildi.
- **3 sn altında kalan 6 plan:**
  - P019a: ad anı ve kurdele.
  - P042, P070, P111, P112, P134: mekân ya da zaman sıçramasıyla çevrili.
  - Hepsinin gerekçesi cekim.md'de.
- **İki teknik ret:**
  - P103+P104 birleşmedi: yerden tepeye bakış değişimi 2B'de kamerayla kurulamıyor. P103 locadan aşağı inişle P102'ye katıldı.
  - P109+P110+P111 birleşmedi: toplamı 9,1 sn.
- **Bitiş kartı:** P150b'de eylemsiz 5,3 sn kalıyordu. Sözcüksüz bir eylem eklendi: 2,6 sn'de fener ışığı suya düşüyor.
- **cekim.md:** "Yapımdan gelen değişiklikler: zaman" bölümü her birleşmeyi ve atılan her çapayı tek satırla yazıyor.
