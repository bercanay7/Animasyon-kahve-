# Seneca film gövdesi hattı: kurulum raporu (2 Aralık 2026)

Sokrates hattının fresk motoruyla kopyası. Yazılan her şey `filozoflar/seneca/` altında. Commit yok. Bulgular iddiadır, yönetmen doğrular.

## Kurulanlar

### Ortak dosyalar (yalnız başkan değiştirir)
- **`film.html`:**
  - Motor `lib/fresk/*`, ardından `timeline.js`, `planlar.js`, `lib/film.js`, `ilkel.js`, `sen.js`, `yer_tutucu.js`, set dosyaları ve `main.js` yüklenir.
  - Fontlar: `kapi/fresk/fonts.css` (Bebas) ve `fonts_metin.css`.
- **`lib/fresk/`:** `kapi/fresk/lib`'in kopyası (`bfHair`/`noBand` eklemeleri dahil).
- **`lib/film.js`:** Sokrates kopyası. Değişenler:
  - `post()` fresk sıvası kullanıyor (`TEX.plaster` .55, `TEX.vigL` .8, gren .045; kapıyla aynı);
  - görsel listesi boş;
  - dipinto rengi fresk koyu kırmızısı.
- **`lib/ilkel.js`:** genel ilkeller. Kamera (`camAt`, `camMix`, `slowZoom`), `layer`, `jointPt`, `joints`, `headPt`, `placeNeck`, `shadedFigure`, ayrıca yeni `steam` (buhar) ve `motesN`. Vazo ilkelleri atıldı.
- **`lib/sen.js`:**
  - Kapının `sen.js`'i tek bir IIFE içinde. Dışarıya yalnız **`SEN`** nesnesi açılıyor, bu yüzden genel ad çakışması yok. Kapının `post`, `drawScene`, `Qs`, `baseView` ve `ZAMAN` adları alınmadı.
  - Yardımcı gövdeleri kapıdakiyle aynı. Sahne girişleri `u` (= `st.p`) alıyor.
  - Kapının `Wd(…, 1, true)` çağrıları film.js'in sıfırdan sayan `Wd(…, 0, true)` biçimine çevrildi.
  - Eklenen seçenekler: `waxTablet` (`left`, `shine`), `dinner` (`sUp`), `tablet` (`reach`, `slide`, `shade`, `cam`, `z`).
- **`lib/yer_tutucu.js`:** set'e göre fresk zemini (her set kendi duvar ritmiyle) ve plan kartı. Kartta kimlik, ölçek, set, çapa, "ne" metni, eylem ve yazı alanı var. Eylem anlarında okra halka çakar. Duvar anahtarları gerçek sahnelerle ortak (`K`, `D2`).
- **`lib/main.js`:** Sokrates kopyası. Ek olarak `SEN.buildPlaster()` çağrılıyor.
- **`fonts/` ve `fonts_metin.css`:** Cinzel ve Cormorant Garamond, milton/fonts'tan kopya. OFL, `araclar/ASSETS.md`'de zaten kayıtlı. Sokrates'te bu fontlar yüklenmiyordu ve yazılar yedek yazı tipine düşüyordu.

### İskelet
- **`tools/iskelet_uret.py`:** 22 set dosyası üretti (`lib/sahne/s1|s2|s3/<set>.js`). 73/73 plan kayıtlı; eksik, çift ya da yanlış dosyada plan yok.

### Gerçek (kapıdan bağlanan) 11 plan

| Plan | Çapa | Kapı | Not / eksik (set sahibinin işi) |
|---|---|---|---|
| P001 | A01 | K | Eksik: 'öğrenci'de çocuğun adımı |
| P002 | A02 | M0–M2 | İlk 0,55 sn P001'den sıva maskesi; geçiş `cut` (maske çizimde). Eksik: 'zengin'de teras masaları |
| P003 | A02@Kır | D | |
| P004 | A03 | T | Eksik: Roma'nın ışıkları |
| P005 | A04 | Y'den | 'istiyor'da el uzanır, 'Vermiyorlar'da tablet çekilir; künye Annales XV.62. Eksik: çeken "başka el" |
| P008 | A07 | Y'den | 'kalemine'de SCRIBERE DE yazılır, 'zorbanın'da gölge düşer |
| P009 | A08 | K'nin dönüşü | 'bırakamadı'da el omuzdan çekilir |
| P019 | C01 | Y1–Y2 | |
| P020 | C02 | Y2–Y3 | Daha geniş kadraj; 'ayna'da mum parlar; künye. Eksik: mumda imparatorun profili |
| P047 | F04 | U1 | 'subay'da kapı açılır, 'açık'ta Seneca başını dik tutar |
| P048 | F05 | U2 | 'ölecek'te tablet uzanır, dostların başı düşer; 'eliyle'de kol geri çekilir |
| P072 | H07 | K, boş derslik | Yalnız taçlı gölge; 'sen'de kamera yaklaşır |

**Görevdeki numaralar plan listesiyle uyuşmuyor; içeriğe göre bağlandı:**
- P046 SARAY'dır ("Neron'un eli mühür"). Yemek odası/yüzbaşı planları P047 ve P048.
- P007 SOFRA "hayatın panelleri"dir. Tablet planları P005, P008, P019 ve P020.
- P007 ve P046 yer tutucu olarak kaldı.

### Araçlar
Hepsi Sokrates'ten kopya; yollar düzeltildi.
- `render.js`: mutlak yolla başlatılır. Font klasörleri anahtara girer; çıktının adı `seneca.mp4`.
- `tools/sunucu.js`, `kare.js`, `ozet_kare.js`, `kurgu_ozet.py`, `alt_bant.js`.
- `srt.py`: çıktısı `seneca.tr.srt`; `merge.json` isteğe bağlı.
- `mix_ffmpeg.py`.
- `plan_zaman.py`: Sokrates'te olmayan `animatik/planlar.json`'u okuyordu; düzeltildi.
- `donma.py`, `yenilik.py`, `iskelet_uret.py`.

### Kılavuz
`lib/sahne/KILAVUZ.md`.

## Komutlar
```
cd filozoflar/seneca
node tools/kare.js <klasör> P001 P020:0.9 --mb=4 --jpg
python3 tools/kurgu_ozet.py <klasör> 0.5
node tools/alt_bant.js
python3 tools/srt.py
WORKERS=4 node /home/user/Animasyon-kahve-/filozoflar/seneca/render.js <çıktı.mp4>        # ARALIK=8-12, ONLY=, ANIMATIK=1
node tools/sunucu.js 8765   # canlı önizleme: http://127.0.0.1:8765/film.html
```

## Ölçümler
- **Sözdizimi:** bütün js dosyaları (`lib`, `lib/fresk`, 22 set dosyası, tools, render.js) `new Function` denetiminden geçti.
- **Konsol:** "kelime yok", "çapa bozuk" ya da "iki kez" uyarısı yok. Bütün kapı çapaları gerçek seslendirmede bulundu.
- **Tek kareler** (P001, P003, P020, P050, P073; mb=1): 0,06–0,23 sn.
- **mb=4 ile kare başına süre** (çizim ve JPG kodlama birlikte):

| Plan | Süre |
|---|---|
| P001 | 0,60 sn |
| P002 (sıva maskesi karesi) | 0,90 sn |
| P002 (manzara) | 0,20 sn |
| P003 | 0,63 sn |
| P004 | 0,61 sn |
| P005 | 0,26 sn |
| P008 | 0,28 sn |
| P009 | 0,81 sn |
| P019 / P020 | 0,22 sn |
| P047 / P048 | 0,53 / 0,54 sn |
| P072 | 0,59 sn |
| Yer tutucular | 0,16–0,20 sn |

  Hepsi 1,2 sn sınırının altında.
- **Render deneme:** `ARALIK=8-12 WORKERS=2`, 120 kare, 0,68 sn/kare/işçi, 41 sn.
  - Çıktıda H.264, BT.709 ve AAC (`tur`) ffprobe ile doğrulandı.
  - Ses `audio/mix.wav`'dan geldi. Bu dosya bu oturumda başka bir işçi tarafından oluşturulmuş; ben yazmadım.
  - Parça klasörü silindi.
- **Kurgu özeti** (73 kare, yarım çözünürlük, yaklaşık 4 sn):
  - genel bakış: `/tmp/claude-0/-home-user-Animasyon-kahve-/b6083348-97b6-5137-8628-558dde6d6f05/scratchpad/seneca_hat/ozet/genel.jpg`
  - sayfalar: aynı klasörde `sayfa01–04.jpg`.
- **`alt_bant.js`:** bütün planlarda %15, %50 ve %90 noktalarına bakıldı; alt bant temiz.
- **`seneca.tr.srt`:** 143 altyazı.
  - Kelime sayısı uyuşmazlığı yok.
  - Sıra ve zaman hatası yok.
  - En uzun altyazı 6,05 sn, en uzun satır 43 karakter, satır sayısı ≤ 2.
  - ffmpeg dosyayı okuyor.
- **`yenilik.py 5`:** 5 sn'yi aşan 17 eylemsiz aralık var (ör. P001 0:00,2–0:05,5; P006). Liste set sahiplerine.

## Sorunlar ve açık kalanlar
1. **Yaslanan Seneca** P003, P047 ve P048'de küçük boyda yüzüstü uzanmış gibi okunuyor (kapının açık sorunu 1). Kör okumaya sorulmalı.
2. **P005 sonu:** tablet çekildikten sonra kalemli el boşlukta, işaret parmağı uzanmış duruyor. "Gösteren el" okunabilir. Set sahibi eli geri çekmeli ya da "başka el"i çizmeli.
3. **P048:** yüzbaşının tableti uzatan kolu omuza yakın ve yatay. Kapı U2 ile aynı; tam boyda selam taraması yeniden yapılmalı.
4. **Yer tutucu kartının koyu yazı paneli** fresk zemininde uzun bir leke gibi duruyor. Yalnız animatikte görünür.
5. **P001 → P002 sıva maskesi** 0,55 sn sürüyor. A01'in sonundan A02'ye kadar (≈ 0,38 sn) sessizlik var ve maske anlatım başladıktan sonra oynuyor; kapı da böyleydi.
6. **Son altyazı 502,6 sn'de bitiyor, DUR 520,8.** Bitiş ekranında "ekranda" kontrolü (DUR − 20) set sahibi P073'ü kurarken yapılmalı.
