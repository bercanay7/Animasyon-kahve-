# Dune Mesihi: müzik ve efekt notları

Müzik ve efektlerin hepsi numpy'de sentezlendi. Örnek ses, indirme, ücretli üretim ve telifli müzik yok.

Motor `filozoflar/aristoteles/audio/score.py`'den alındı (dal `filozof-aristoteles`): KS teli, dron ve telefon katmanları, timpani, yankı, spektral kısma, sınırlayıcı, `dsp_shim.py` (kapta scipy yok). Motorda koro, aulos ve org işlevleri de duruyor ama bu filmde **hiçbiri çağrılmıyor**.

Bu film için yazılanlar:
- beste bölümleri: `a_kanca`, `b_imparator`, `c_savas`, `d_goru`, `e_cani`, `f_tasyakici`, `g_dogum`, `h_col`, `i_herbert`, `j_son`;
- `cam()` tınısı, `goru()` motifi, `acik_besli()`, `ruzgar()`;
- efektler: `kum_adim`, `patlama`, `daktilo` (sayfa ve kapı motordan).

Her vuruş bir cümleye (`S('G03')`) ya da kelimeye (`W('G03','göstermişti')`) bağlı. Okuma `timeline.js`'den (CUES, WORDS, DUR). Çizelge şimdilik geçici (`tools/zaman_gecici.py`). Anlatım gelip çizelge yenilenince betikleri yeniden çalıştırmak yeter. Son çalıştırmada eksik kelime yoktu: betik bulamadığı kelimeyi `KELİME BULUNAMADI` diye basar.

## Üretim
```
python3 audio/score.py               # muzik.wav + motifler.txt + muzik_pk.json      (~47 sn)
STEM=ton python3 audio/score.py      # muzik_ton.wav: yalnız tonlu müzik, aynı ölçek (telefon denetimi)
STEM=efekt python3 audio/score.py    # efekt.wav
python3 audio/mix_ffmpeg.py          # mix.wav: anlatım + müzik (13 LU altı) + efekt (14 LU altı), -14 LUFS, TP -1,5
python3 audio/olcum.py > audio/olcum.txt
```
- `muzik.wav` yeniden üretilince `muzik_ton.wav` da yeniden üretilmeli, çünkü ölçek `muzik_pk.json`'dan gelir.
- `vo/vo.wav` gelince `score.py` konuşma maskesini anlatımdan da okur. Üç iz yeniden üretilir.
- Wav'lar `audio/.gitignore`'da, depoya girmez.

## Ses dünyası: gece çölü, kehanetin hapsi
- **Dron:** alçak Re-La (D2 A2). Her dron notası bir ve iki oktav üstte de çalar (D4 = 294 Hz, A4 = 440 Hz), çünkü telefon hoparlörü 300 Hz altını vermez (Frankenstein dersi).
  - Saray ve Chani anlarında Fa-Do'ya, imparatoriçede Do-Sol'e kayar.
  - E04 "öleceğini"de La-Mi'de asılı kalır.
- **Rüzgâr:** tonsuz doku (`ctx('tex')`). `muzik.wav`'da var, `muzik_ton.wav`'da yok. İki bant: alçak uğultu (140–900 Hz) ve ince, yüksek ıslık (1,6–4,2 kHz). Mineral ve soğuk.
- **Cam (`cam`):** "görü"nün tınısı. Yavaş açılan sinüs-çan (1, 2, 3 ve hafif uyumsuz 4,87 kısmisi; sağ-sol ±1,2 sent çırpınma). Başta kısa, parlak bir KS teli notaya tanım verir. Ayrı bir bus'ta (`GLS`) bol yankıyla çalar ve konuşmada daha derin kısılır.
- **Koyu tel:** seyrek, kuru KS koparmaları. Olay sözcüklerine bağlı.
- **Savaş nabzı:** C bölümünde alçak, yavaş timpani. Tek vuruş, ritim kalıbı yok, Batı orkestra davulu.
- **Açık beşli (`acik_besli`):** Re-La beş oktava yayılır, tam stereo. Ayrı bir bus'ta (`WIDE`) çalar. İlk kez H02–H03 çöl yürüyüşünde gelir, sonra yalnız bitiş ekranında.
- **Ses kümesi:** Re Mi Fa Sol La Do. Si, Sib ve Mib yok; bu yüzden Hicaz ya da çargâh dizisi kurulamaz. İki istisna var, ikisi de anlam taşır: G03'te Do#, J02'de Si.

### Hassasiyet denetimi (durdurucu)
- **Yok:** koro, gırtlak sesi, ezan ya da ilahi melizması, ney ya da kamış nefesli, org, çan, tef ya da darbuka kalıbı.
- **Makam rengi yok:** artık ikili ya da küçük ikili (b2) yok. Fremen'e "egzotik" bir renk verilmedi.
- **Filmin müziğinden uzak:** motif filmin (Hans Zimmer) temalarına benzemiyor. Beşli-ikili yükselişle başlayıp Re'ye dönen beş notalık bir kalıp; vokal çığlığı ya da büyük synth bas darbesi yok.
- **Kulakla dinlenecek:** cam tınısının çan sesi "kilise çanı" okunmuyor olmalı. Kısmileri sinüs, vuruşu yumuşak (50 ms açılış), çan çarpması yok.

## Motif: GÖRÜ (`motifler.txt` her çalışı saniyesiyle listeler)
Re5 Mi5 La5 Sol5 → **Re5**: yükselir, en tepeden bir adım iner ve hep aynı Re'ye döner. Kaçamayan çizgiyi anlatır.

| Biçim | Notalar | Nerede (kelime bağı) |
|---|---|---|
| **tam** | Re Mi La Sol Re | A01 "görüyor"; A02 "kaçamadı" (dönüş notası kelimenin üstüne düşer); D01 "görü"; D04 "dar" ve "aynı" (bütün yollar aynı Re'ye; bir oktav altta tel); E03 "kız" (dönüş "kız"a düşer); F02 "oldu" ("olması gerektiği gibi oldu"); F05 "görü" ve "değilim" ("Ben kör değilim"; altta tel); F06 "hapsini" (iki kez üst üste: hapis); J02 "metresi" (öteki okuma: koridorun son metresi) |
| **/4** (soru, Sol'de asılı) | Re Mi La Sol | A04 "sen mi seçmiş"; F01 "görüsünde"; J01 "görmüş müydü" |
| **/3** (kaçma denemesi) | Re Mi La | D02 "kaçmayı" |
| **yanlış** (ilk kez çözülmez) | Re Mi La Sol → **Do#** | **G03 "göstermişti"**: "Görü yalnızca bir kız göstermişti". Dönüş yarım ton eksik kalır |
| **susar** | (motif yok) | G04 "kendi oğluydu" → H03 sonu. H02–H03 çöl yürüyüşünde yalnız rüzgâr ve tek uzun açık beşli (ilk kez geniş) |
| **yeni** | Re Mi La Sol → **Si** | **J02 "adımdı"**: "görünün göstermediği ilk adım". Si filmde ilk kez duyulur, dönüş yok. Hemen ardından "metresi"nde tam biçim: kitabın iki kapısı |

- **Yanlarındaki cam notaları:** A04 "soruya" ve J03 "seçmiş"te La sola, Mi sağa düşer (iki yol, P04/P43).
- **Işınsal yollar:** D01 "bütün yolları"nda La Re Mi La soldan sağa yayılır (P15).

## Bölüm haritası
- **A kanca (0–26):**
  - Rüzgâr ve Re dronu.
  - İlk karede tek alçak tel. "kör"de La2.
  - "görüyor"da GÖRÜ; "kaçamadı"da yeniden GÖRÜ, Re'ye döner.
  - "görmedi"de askıda tek cam (Mi5).
  - A04 "soruya"da iki yol; "sen mi seçmiş"te GÖRÜ/4 Sol'de asılı kalır.
- **B imparator (27–63):**
  - B01: çöl kaçağı; rüzgâr güçlenir, seyrek tel, "savaşmıştı"da timpani.
  - B02 saray: Fa-Do dronu, "imparatoru"nda timpani, "mesih"te tek uzak cam.
  - B03: Chani'de Fa5 cam, Stilgar'da tel.
  - B04 imparatoriçe: Do-Sol dronu, soğuk; "çocukları yok"ta askıda cam.
- **C savaş (63–109):**
  - Yavaş timpani nabzı (1,9 sn) ve Re dronu.
  - **C04 "altmış bir milyar": müzik çekilir.** Yaklaşık 2 sn tam sessizlik, "öldürdüm"den sonra C05'in başında döner.
  - C05: nabız dönmez; yalnız üç sayı ("doksan", "beş yüz", "kırk") birer timpani vuruşu, giderek güçlenir.
  - C06 "çölde"de uzak bir cam (eski yol arkadaşlığı), "efendim"de alçak tel.
- **D görü (109–143):**
  - D01 "bütün yolları"nda yollar ışınsal açılır; "görü"de motif ve ince ışık pedi.
  - D02 "kaçmayı"da GÖRÜ/3 çıkar, dönmez; "faydasız"da tel; "hayaletinin"de timpani.
  - D04 "dar geçit"te motif; "aynı yere"de motif altta tel ile Re'ye iner.
- **E Chani (143–169):**
  - E01 sıcak Fa-Do ve seyrek tel; "bedelini"de Re'ye döner.
  - E02 "gizlice": ince, soğuk yüksek teller.
  - E03 "bir kız"da GÖRÜ, Re'ye döner. E04 "öleceğini"de dron La-Mi'de asılı kalır.
- **F taş yakıcı (169–216):**
  - F01: yavaş timpani nabzı (2,2 sn); "görüsünde" GÖRÜ/4.
  - **F02 "patlama": müzik susar** (yaklaşık 2,5 sn). Efekt izinde kısa beyaz gürültü patlaması, alçak boom, 8 sn düşük uğultu ve yumuşak kulak çınlaması (3,5 kHz sinüs, 7 sn'de söner).
  - "olması gerektiği gibi oldu"da müzik döner ve motif Re'ye iner: görü doğrulandı.
  - F05 "görü sürüyor" ve "Ben kör değilim"de motif. F06 "hapsini"de motif iki kez döner.
- **G görünün sonu (216–254):**
  - G01 ince dron, bekleyiş.
  - **G02 "öldü": müzik susar, yaklaşık 3 sn tam sessizlik.** G03'ün başından 1,2 sn sonra yavaşça döner (2,3 sn'de).
  - **G03 "göstermişti": GÖRÜ ilk kez yanlış notada kalır (Do#).**
  - G04–G06: motif yok. Yalnız tel ve dron; "kafeste"de timpani.
- **H çöl (254–273):**
  - H01'de iki tel (iki çocuk).
  - **H02–H03: koridor açılır.** Tek uzun açık beşli (ilk kez geniş, tam stereo), rüzgâr ve kumda uzaklaşan adımlar. Motif yok.
- **I Herbert (273–306):**
  - Masa başı, sade: seyrek tel. "reddetti"de iki daktilo tuşu, sayfa.
  - I03 "felakettir"de timpani.
- **J kapanış (306–352):**
  - J01 "görmüş müydü"de GÖRÜ/4 askıda.
  - **J02 "adımdı"da yeni nota Si.** "metresi"nde tam motif, Re'ye döner.
  - J03'te iki yol camı.
  - J04 ve bitiş ekranı (son 20 sn): sakin açık beşli, rüzgâr, seyrek üç cam notası (Re La Re). Son 9 sn yavaş sönüş.

## Efektler (`efekt.wav`)
| Efekt | Bağ |
|---|---|
| kumda adım | A01 (P01, 0,3 sn → A01 sonu); H02 "tek" → H03 sonu (P36–P37, giderek uzaklaşır, sağa kayar); J01 "yürüdü" (P41, uzak) |
| sayfa | A03 "romanı" (P03), A04 "ben" (P04 kurye sayfa çevirir), I01 başı (P38), I03 "bin" (P40) |
| rüzgâr esintisi | F04 (P26, kum figürün üstüne) |
| patlama + uğultu + çınlama | F02 "patlama" (P24) |
| kapı | G02 başı (P30 asker gelir), G03 "içeri" (P31) |
| daktilo (iki tuş) | I01 "reddetti" (P38) |

## Kısma ve miks
- Konuşma altında spektral kısma, motordan: 220 Hz–3,8 kHz bandında 4,5 dB, cam bus'ında 1,5 katı.
- Kesin duyulması gereken cümlelerde (`PRIORITY`) kısma daha derin: A01, A02, A04, C04, F05, G03, J02, J03.
- Bilerek sessizliklerin altında −58 dB'lik boş oda sesi var, sessizlik kopukluk sanılmasın diye.
- `mix_ffmpeg.py`:
  - müzik anlatımın entegre ses yüksekliğinin 13 LU altına, efekt 14 LU altına ayarlanır;
  - iki geçişli loudnorm uygulanır: −14 LUFS, TP −1,5;
  - `vo/vo.wav` yoksa durur ve "miks yapılmadı" der.

## Durum (3 Aralık)
- `muzik.wav`, `muzik_ton.wav` ve `efekt.wav` geçici çizelgeyle üretildi. Ölçüm: `olcum.txt`.
- **Miks yapılmadı:** `vo/vo.wav` yok.
- Anlatım gelince sıra: build_vo → `timeline.js` → `score.py` (3 iz) → `mix_ffmpeg.py` → `olcum.py`.
- Telefon bandı ölçümü şimdilik tahminî müzik kazancıyla yapıldı (Aristoteles miksindeki 0,26). Anlatımla karşılaştırma miksten sonra yapılacak.
- **Kulakla dinlenecekler:**
  1. GÖRÜ'nün G03'teki Do#'u "yanlış" ama "oryantal" değil mi?
  2. J02'deki Si "açılış" gibi duyuluyor mu?
  3. Patlamanın şiddeti abartısız mı; çınlama rahatsız edici değil mi?
  4. G02 sessizliği kopukluk sanılıyor mu?
  5. Cam tınısı çan ya da kilise çağrıştırıyor mu?
  6. H02 açık beşlisi telefonda duyuluyor mu?
- **Başkan (3 Aralık):** B02 'mesih' sözcüğündeki cam notası kaldırıldı (çan/dinî çağrışım riski). C04 sessizliği gerçek anlatımla yeniden üretimde ~2,5 sn'ye çıkarılabilir; kulakla karar.
