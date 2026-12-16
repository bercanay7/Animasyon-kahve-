# Yapım turu 19: yeniden kurgu, ses kapısı (16 Aralık)

Karar dosyası `YENIDEN_KURGU.md`. Yeni seslendirme yok, kredi yok: bütün sıralar 13 Aralık'ta seçilmiş çekimlerden (`vo/secim.json`) aynı hatla kuruldu. `vo/vo.wav` ve `timeline.js` değişmedi; merkez onay verince seçilen sıra onlara yazılır.

## Hat
- `tools/build_vo.py` üç ortam değişkeni aldı:
  - `VO_SIRA` sıra dosyası (`bolumler`, `cikar`, `gap`, `kirp`);
  - `VO_OUT` ve `TL_OUT` çıktı yolları.
- Değişkensiz çalışınca bugünkü `timeline.js` ve `vo.wav` bit bit aynı çıkıyor (sha256 `e990115985ae…`).
- **Kırpma düzeltildi.** Eski kural "iki kelimenin ortası − 0,15 sn" idi. C07'de "orada"nın "-da"sını, D07'de "ve"nin başını klibe bırakıyordu. Kesim artık iki kelime arasındaki en sessiz 40 ms'nin ortasında. Ölçüm: iki klip de −88 ve −95 dB'den başlıyor.
- Alt güncellenmediyse altyazı sözcükleri atılan kelime sayısı kadar kaydırılıyor. SRT turunda `senaryo.json` `alt`'ı yeni başa göre düzeltilecek: C07 "Jüstinyen'le tanışıyor…", D07 "Ve yasa değişiyor: …".
- Merkezde yeniden üretim (girdilerin hepsi depoda):
  ```
  cd biyografi/theodora
  VO_SIRA=vo/sira_v2a.json VO_OUT=/tmp/vo_v2a.wav TL_OUT=/tmp/tl_v2a.js python3 tools/build_vo.py
  ```

## Dört sıra
Cümle dökümleri `ses_kapisi/dokum_*.md`'de.

| Sıra | Süre | Hikâyeye giriş (E01) | Konsey G02 | Geri dönüş | Söz (G05) | Not |
|---|---|---|---|---|---|---|
| eski | 10:37,2 | 3:04,9 | 5:14,0 | 158 sn (0:26'da) | 5:25,7 | |
| v1 taslak | 9:38,3 | 0:25,9 | 2:40,5 | 93 sn | 4:26,8 | G03 geri dönüşten önce |
| v2 | 9:37,3 | 0:25,9 | 2:40,5 | 92 sn | 4:26,0 | G03 geri dönüşten sonra; C07 kırpık |
| **v2a (öneri)** | **9:13,1** | **0:25,9** | **2:40,5** | **69 sn** | **4:01,6** | v2 + B02, C01, C03, D06 çıkar; D07 "Ve yasa değişiyor" diye kırpık |
| v2b | 8:57,5 | 0:25,9 | 2:40,5 | 53 sn | 3:46,1 | v2a + D05 ve D07 de çıkar (yasa hikâyesi yok) |

- Kapağın vaadi ("KAÇIŞ / HAZIRDI", gemiler) G02 ile 5:14'ten 2:40'a geliyor.
- Yeni eklemlerde düzey farkı en çok 2,8 dB (A09 → E01; kancanın son sorusu biraz önde). Öteki eklemler ±1,1 dB içinde.

## Önerim: v2a
1. **G03 geri dönüşten sonra.** Taslakta G03 ("Ve bir kadın söz alıyor.") geri dönüşten önce geliyordu. O zaman G04 "Sözlerini bize Prokopios aktarıyor" 70–90 sn sonra kimin sözü olduğu belirsiz bir zamirle açılıyor.
   - v2'de geri dönüş G02'nin askıda bıraktığı kararda açılıyor: "Kimi kalalım diyor, kimi gidelim." → 1,3 sn → "Otuz yıl kadar önce."
   - D10 "Hipodrom'daki imparator locası kocasının" ile kapanıyor. Hemen ardından G03 geliyor: "Ve bir kadın söz alıyor."
   - Bu loca az önce (F08) Hypatios'a verilmişti. Dönüş bu yüzden bir bağla oluyor; G04'ün zamiri de yerinde.
   - "Bu kadın kim?" sorusu yine açık: kanca A04–A06 onu zaten "imparatorun karısı, eski sahne oyuncusu" diye kurmuştu.
2. **Geri dönüş 69 sn, hedefin 9 sn üstünde.** 60'a inmek için yasa hikâyesinin gitmesi gerekiyor (v2b, 53 sn).
   - Yasa, "sahne kadını" sözünün bedelini gösteren tek olay. Jüstinyen'in onun için yasayı değiştirmesi, sonra konseyde onun sözünü dinlemesiyle aynalanıyor.
   - Bunu 9 sn için atmayı önermiyorum. Hikâye fikrin taşıyıcısı.
   - Neon "koptum" derse v2b hazır.
3. **v2a'da çıkanlar ve neden:**
   - B02 (çelenk ve yalvaranlar): görüntü B01'in üstünde kalabilir.
   - C01 (sahneye başlıyorlar): C02 "Theodora komedyen oluyor" ve kancadaki A05 bunu taşıyor.
   - C03 (kötü şöhret): yasa (D05) aynı damgayı olayla söylüyor.
   - D06 (amcanın karısı): "amca" kalan metinde hiç kurulmuyor. D07 "iki engel"i de bununla düşüyor.
   - B07 (Maviler iş veriyor) kalıyor. Theodora'nın Mavilerle bağı G12'deki altınla ve katliamla aynalanıyor.

## Sınanacak düğümler
- **Jüstinyen adı** ilk kez E12'de (1:28) geçiyor; A02 "imparator"u kurmuştu. Ses tek başına "Jüstinyen üçünü de görevden alıyor" diye kimin kim olduğunu söylemiyor.
  - Öneri: E12'de ekran etiketi "JÜSTİNYEN · imparator" (y < 880), animatikte.
  - F02 "Jüstinyen locasına çıkıyor" bağlamı zaten kuruyor.
- **Prokopios** ilk kez F06'da (2:15). B09 kancanın arkasına taşınamaz: "Bu sahneyi" B01'in kumdaki kızlarına bağlı.
  - Öneri: F06'da ekran etiketi "PROKOPİOS · tarihçi, çağdaşı". Tam tanıtım B09'da (geri dönüşte) kalır.
  - `YABANCI_AD` listesindeki ad etikette PROKOPIOS diye basılır; merkezin kuralıyla tutarlı.
- **C07 "Ve orada"** kırpıldı. Yeni hali: "Jüstinyen'le tanışıyor. Henüz imparator değil. İmparatorun yeğeni."
  - Özne C02'den (Theodora) geliyor.
  - Kesim sessizlikte; ama cümlenin ilk sözcüğü Emrullah'ın ortadan başlayan tonlamasıyla geliyor. Kulakla bakılacak birinci yer burası.
- **D07 "Ve yasa değişiyor: sahneyi bırakan bir kadın artık bir senatörle evlenebilir."** "ve" bağlaç olarak duyuluyor.
  - "ölüyor ve" ile "yasa" arasında duraklama yok, bu yüzden kesim "ve"den önce.
  - Olgu: yasa 520–524 arası (K19: Evans 520–523, WP-Th Euphemia ölümünden sonra), evlilik ~525 (D09). İmparatoriçenin ölümü artık anılmıyor; bu atlama, uydurma değil.
- **Göndermeler:**
  - D10 "Kumda oturan kız artık imparatoriçe", J03 "Kumdaki üç kız" ve L02 "Kumda oturan kız kaldı" hepsi B01'den sonra; bağlar duruyor.
  - J02–J03 C04 olmadan da yeterli: gizli kitabı kendisi tanıtıyor.
- **Tonlama:** sesle dinlenemedi; bu kapta Neon kurulu değil, kurulumu kullanıcıdan giriş kodu istiyor. Ölçülenler:
  - eklem düzeyleri (yukarıda);
  - eklemlerde boşluklar: 0,50–1,26 sn;
  - kırpılan iki klibin başında sessizlik.
- **Neon'a dinletilmesi gereken yerler** (v2a): 0:23–0:45 (kanca → idam), 1:25–1:32 (E12 Jüstinyen), 2:12–2:20 (F06 Prokopios), 2:38–2:50 (G02 → geri dönüş), 3:15–3:40 (C02 → C07 → D05 → D07), 3:48–4:05 (D10 → G03 → G04).

## Merkezin kararı bekleniyor
Kesin sıra (v2a önerim, v2b yedek); ardından animatik kapısı.

## Ek: harman (16 Aralık, `analiz/2026-12-16-harman.md`)

### (a) yeni cümlesiz: v2a (yukarıda)

### (b) kancada ikinci soru için yer: `vo/sira_v2a_y.json`
- Süre 9:20,1. Hikâyeye giriş E01 0:33,0, G02 2:47,5, G05 4:08,7. Döküm `ses_kapisi/dokum_v2a_y.md`.
- Hat: `build_vo.py` sıra dosyasındaki `yeni` alanını okuyor (`{id: {alt, sure}}`). Çekim gelene dek yerine sessizlik koyuyor. Çekim gelince cümle `senaryo.json`'a ve bir çekim bölümüne girer, `yeni` alanı silinir.
- **Önerdiğim metin (83 karakter):** "O günden kalan bir söz bugün hâlâ onun adıyla paylaşılıyor. Peki gerçekten onun mu?"
  - Taslaktaki "O gün söylediği söz" sözü Theodora'nın söylediğini önceden kabul ediyor; kaynak K15 (Prokopios odada değildi) ve K13 (söz önce Dionysios'a verilmişti) buna izin vermiyor. "Onun adıyla paylaşılıyor" senaryodaki K01 cümlesinin kendi iddiası.
  - Soru biçimi Sisifos'un ikinci sorusu gibi ("bir düşünür ona neden mutlu dedi?"). Cevabı bir olay: senaryodaki K02–K04 (Sicilya'daki tiran ve tek kelime farkı) ve K06 ("Kendi yazdığı tek bir satır elimizde yok"). J perdesi bu sorunun soruşturması oluyor: sözü bize kim yazdı, onu nasıl biri yazdı.
  - Taslaktaki "Belki onun bile değil" cevabı kancada veriyor; senaryodaki K01 cümlesini önden harcıyor.
- **Önerdiğim yer: A06 ile A07 arası** (taslakta A07'den sonra).
  - A07 "Gün bitmeden … on binlerce kişi ölecek" ile A08 "Ben o gün ölenlere bakıyorum" birbirine bağlı ("o gün ölenler"); araya cümle girince bağ kopar.
  - A06'dan sonra soru A04'ün "söz alıyor"una yaslanıyor. Kanca da birinci soruyla (A09, izleyicinin sorusu) bitiyor.
- Yer tutucu süre 6,7 sn (83 karakter / 12,3).
- Kredi: tek cümle × 2 çekim ≈ 170 karakter. Onay merkezde.

### E ve F perdeleri kapalı olaylar olarak (v2a zamanları)
| Olay | Cümleler | Süre | Kurulum → dönüş → sonuç | Sonrakine bağ |
|---|---|---|---|---|
| 1. İdam | E01–E04, B05, E05 | 28,5 sn (0:25,9–0:54,4) | idam → darağacı çöküyor → iki adam kilisede, kuşatma | E07 "affet": bağ ima; kimi affet, ses söylemiyor |
| 2. Nika | E06–E11 | 31,9 sn (0:55,3–1:27,3) | af isteği → cevap yok → "Nika!" → yangın, Ayasofya yıkıntı | E12 "Biri o idamı emreden şehir valisi": olay 1'e bağlanıyor ✓ |
| 3. Geri adım | E12–E14 | 22,2 sn (1:28,1–1:50,3) | üç adam görevden → "Yetmiyor." → Belisarius → "Öfke büyüyor." → imparator arayışı | E14 "Bulamadığı adamın evini yakıyor" → F01: kalabalığın imparatoru bulması (Hypatios) ✓ |
| 4. Hypatios | F01–F08 | 41,8 sn (1:51,2–2:33,0) | İncil'le yemin → "Hypatios!" → gerdanlık → "Jüstinyen'in yemin ettiği yere" | F08 → G01 "Locayla aralarında yalnızca bir geçit var" ✓ (en iyi bağ) |
- **Hüküm:** dört olayın dördü de kapanıyor, hepsi 40 sn'nin altında; tempo Sisifos'tan hızlı. Olay 1 ve 2 tek yayda birleşirse 60 sn (idam → affet → Nika → yangın) olur ve 40–60 sn ölçüsüne oturur. Ayrı cümle gerekmiyor.
- **Eksik bağlar** (yeni cümle istemiyor, animatikte görüntüyle çözülüyor):
  1. **E07 "affet":** kimin affedileceğini ses söylemiyor. Görüntü kilisedeki iki adama kesmeli (E05'in planı). Bağ görüntüde kurulursa "affet" doğrudan olay 1'in sonucuna dönüyor.
  2. **E14 "Bulamadığı adam":** adı yok (kaynak K06: Probos). Hemen ardından Hypatios geliyor; izleyici o adamın Hypatios olduğunu sanabilir. Görüntüde yanan ev yüzsüz, Hypatios'un evinden ayrı tutulmalı (F06'nın evi başka). Ses yine de "Hypatios onu bulduklarıdır" okumasına açık; bunu Neon'a özellikle sor: "E14'teki adam kim?"
  3. **E12'nin üç adamı:** "Biri o idamı emreden şehir valisi" bağı güçlü; öteki ikisi adsız ve önemsiz. Sadelik ilkesine uygun.
- Kaynak dozu (ilke 1): E ve F'de "Prokopios'a göre" bir kez geçiyor (F06); doz düşük. Geri dönüşte iki kez (B09, D05), konseyde G04 ve G11.
