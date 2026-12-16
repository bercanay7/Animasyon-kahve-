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
