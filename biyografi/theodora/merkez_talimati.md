# Theodora: merkeze yapım talimatı

Ana sohbetten merkeze, 12 Aralık 2026. Biyografi serisinin 1. bölümü. Senaryo 5 tur, çekim listesi 6 tur taslak → sert eleştiri → yeniden yazım döngüsünden geçti. Bağlayıcı görsel dil senin kararın: `biyografi/gorsel/KARAR.md` (arşiv kolajı) ve Tur 13 hükmü (üç kural). Bu dosya tek başına okunup işe başlanabilsin diye yazıldı. Çelişki olursa sıra: kullanıcının sözü > KARAR.md ve Tur 13 > çekim listesi > bu talimat.

**Kullanıcı kararları (12 Aralık 2026, 13:01, "Mor, devam"):** vurgu rengi **mor**; dosyaların depoya yazılması ve yapımın merkeze devri onaylandı. Seslendirme kredisi bu onaya dahil değil, harcamadan önce ayrıca sorulur.

**Kullanıcı onayı olmadan yapılmayanlar:** kredi harcayan her adım (seslendirme, ses modeli karşılaştırması), depoya yazım, Studio, yayın. Her biri için kullanıcıya önce tek satırla sorulur.

## 0. İlk gün: sıra

1. Kullanıcıya **tek mesaj** (vurgu rengi artık karar: mor): Jüstinyen (§5, 1–2; önerilerimizle), seslendirme kredisi (§2.2) ve §5'in kalan soruları.
2. Yanıtı beklerken **kredisiz** işler: ön sınamalar (§3.1; varsayılan renk mor, kehribar seçilirse yalnız renk değişkeni ve P003/P006 yeniden bakılır), talep ölçümü ve rakip akış (§6). Ses gereken denemeler `tools/ses_kes.py` ile depodaki hazır çekimlerden kurulur.
3. Kredi onayından sonra seslendirme (§2), hizalama, animatik ve render (§3).

## 1. Girdiler ve depodaki yerleri

Hepsi `/mnt/project-files/biyografi-serisi/` altında (depoda değil). Önerilen yerleşim, senin `biyografi/` yapına ve öteki projelerin düzenine göre (yazım kullanıcı onayından sonra):

| Dosya (bugün) | Depoda önerilen yol | Not |
|---|---|---|
| `FORMAT.md`, `ADAYLAR.md` | `biyografi/FORMAT.md`, `biyografi/ADAYLAR.md` | seri düzeyi |
| `theodora/senaryo_SON.md` | `biyografi/theodora/senaryo.md` | okunur metin, kaynak kodlarıyla |
| `theodora/senaryo.json` | `biyografi/theodora/senaryo.json` | 107 bölüm; `tts` (okunuş yazımlı: Teodora, Prokopyos, Hipatyos, Belizaryus) ve `alt` (altyazı) ayrı; "not" alanı `cekim.md` gösteriyor. |
| `theodora/cekim_SON.md` (tur 6 sonrası yerinde düzeltme; kesin) | `biyografi/theodora/cekim.md` | 156 plan, 13:14,1; "Ön sınamalar", "Render turunda bakılacaklar", "Açık sorular" bölümleri |
| `theodora/kaynak.md` | `biyografi/theodora/kaynak/kaynak.md` | K01–K65, A/B/C güven düzeyi |
| `theodora/baslik_kapak.md` | `biyografi/theodora/kapak/baslik_kapak.md` | başlık sırası, iki kapak, A/B planı |
| `theodora/turlar/` | `biyografi/theodora/yazim_turlari/` | R1–R5, C1–C6 (yazım turları; senin yapım turların ayrı klasörde) |
| (senin üreteceklerin) | `biyografi/theodora/vo/`, `timeline.js`, sahne dosyaları, `yapim_turlari/NN-*.md`, `RAPOR.md` | kitaplık `biyografi/gorsel/lib/` ortak kalır; bölüm yeni motor yazmaz |

`cekim_r0`–`r6` ve `senaryo_r0`–`r5` taslakları depoya girmez (turlar dosyaları değişiklikleri zaten kaydediyor).

## 2. Seslendirme

1. **Bölümleme:** `vo_sections.py` deseni (ör. `olumsuzluk/tools/`) → `vo/bolumler.json`. 12 bölüm (A–L), toplam ≈ 8.220 karakter (etiketsiz); en uzun J (≈ 1.330), en kısa L (≈ 230).
2. **Kredi (kullanıcıya tek satırla sor, yanıt gelmeden çağırma):** eleven_v4, Emrullah (voice_id `creative_list_voices` ile; bellekten değil), 12 bölüm × 2 çekim ≈ **16.500 kredi** (karakter başına ≈ 1, Dorian oranı; etiket karakterleri sayılırsa biraz fazla). Her üretim çağrısı bir kez; yeniden deneme için yeniden çağırma yok (ikinci ücret).
3. **Ses etiketleri:** json'da yalnız 6 etiket var: `[curious]` A09, `[firmly]` G05, `[thoughtful]` G10 ve K03, `[softly]` H11 ve L04. Kalan 101 cümle etiketsiz; kanalın bütün videolarında her cümle etiketli (çoğu `[calmly]`). **Önerimiz:** etiketsiz cümlelere `[calmly]` eklensin (karar senin; metin değişmez). `[softly]` iki cümlede düzey farkı yaratabilir (ARACLAR: `[whispers]` ~12 dB alçak); miksajda eşitlenir.
4. **Planlı sessizlikler** (`vo/plan.json`, `gap` = cümleden sonraki toplam boşluk):
   - sayfa çevirmesi öncesi **0,6 sn**: A09, D10, I01, J09, K01 (P009, P045, P112, P134, P141a'nın kesmesi);
   - `kefendir` sonrası **1,25 sn**: G10 ve K03 (P086, P142 doruk durakları; ekranda ≈ 1,0 sn durak, kesme sessizliğin ucunda);
   - çekim listesinin modeli cümle sonu 0,35 sn varsayar (`varsayilan: 0.35`) ve son kare için 5,0 sn bitiş bekletir (`sonra: 5.0`).
   - **Dikkat:** `build_vo.py` bölümün son cümlesine `gap + secGap` ekler. A09 ve D10 bölüm sonudur; `secGap` sıfır ya da bu iki cümlede toplam 0,6 sn kalacak biçimde ayarlanmazsa sayfa çevirmesi öncesi sessizlik uzar.
5. **Kayıttan sonra:** çekim seçimi (a/b, kulakla; özel adların okunuşu ve iki doruk), `build_vo.py` → `vo.wav` + `timeline.js`. Kelime zamanı gelmeyen bölüm cümle düzeyinde hizalanır (`narkissos/tools/hizala_cumle.py`).
6. **Yeniden hizalama:** çekim listesindeki bütün başlangıçlar, süreler ve çapa zamanları 94 sözcük/dk modelinden; gerçek sözcük zamanlarıyla yeniden hesaplanır (Açık soru 4). Kurallar aynı kalır: kesme ilk sözcükten 0,2 sn önce; ilk çapa kesmeden ≥ 0,5 sn sonra; son eylem kesmeden ≥ 0,7 sn önce; iki eylem arası ≥ 0,6 sn; eylemsiz aralık ≤ 4 sn (sınır 5). Özellikle bak: kanca P001–P010, doruklar P078–P088 ve P141a–P142, 8 sn'lik planlar P007, P037, P047, P130, P136. Bir planın süresi 9 sn'yi aşar ya da 3 sn altına düşerse (kanca ve vuruş planları hariç, çekim listesi Sabit 1) planı yeniden böl ya da birleştir ve kaydet. Toplam anlatım modeldeki 789 sn'den %5'ten çok saparsa ortalama plan süresini (hedef 5,0–5,1 sn) yeniden ölç.

## 3. Render döngüsü

**Sıra:**
1. **Ön sınamalar** (çekim listesi, 27 madde; her birinin ölçütü ve yedeği orada). Önce üç karar noktası: **3** (Hipodrom setleri, 48 plan; önce P007a-b ve P104 tepeden kadrajları), **19** (SAYFA seti ve kâğıt dili; P125 gölge kâğıdı), **20** (kaldırma, iz, P007b izi, P115 boşlukları). Sonra listedeki sıra (2, 11, 26, 27, 1, 16, 5, 7, 25), ardından "Render turunda bakılacaklar" listesinin kalanı. Geçmeyen sınamada yedek uygulanır, çekim listesindeki ilgili planlar yeniden yazılır ve bu değişiklik kayda girer.
2. **Kancanın sessiz animatiği** (P001–P010, sessiz, 480 px): planları görmemiş bir alt ajan okur (Render turunda bakılacaklar 1).
3. **Bütün filmin animatiği** gerçek sesle (plan kareleri + kamera, düşük ayrıntı): tempo ve senkron burada oturur.
4. **Bölüm bölüm render** (A–L), `tools/render.js`; her bölümden sonra `planlar.js` (tam kare + 480 kopya), `senkron.js` (±0,2 sn), `olc.py` (donma, eylemsiz süre, ardışık ölçek, `--vurgu` alanı). Altyazı `alt` alanından (srt); ekran yazısı alt banda girmez (`lale-cilginligi/tools/alt_bant.js`, y > 880). mp4 depoya girmez.
5. **İzle → kör eleştiri → düzelt**, iyileşme durana kadar.

**Kör eleştiri:** her turda ayrı bir alt ajan; önceki turları ve değişiklik kayıtlarını görmez. Girdisi: render (tam boy ve 480 kareler, eylem anı kareleri), ses, çekim listesi. Ölçütleri:
- `KARAR.md` (dil, tempo kalıbı §4, Tur 13 üç kuralı: Theodora'nın başı yakında yok; oturan erkek tam boy taranır; yaka incileri seyrek ve vurgu tonunda);
- `ILK30_DERSLER.md` (8 kural);
- `kanal/HASSASIYET.md` (tam boy ve 480'de, her ölçekte ayrı) ve çekim listesinin Sabit 7'si;
- çekim listesi (sözcük–eylem eşleşmesi, ölçek sırası, kapak vaatleri).
Her bulgu kritik / önemli / küçük diye derecelenir, plan numarası ve saniyesiyle.

**İlk 30 saniye** her turda kör eleştirinin ayrı ilk bölümüdür ve en sert değerlendirilir: buradaki her bulgu bir derece yukarı sayılır (küçük → önemli). Bakılacaklar:
- ilk kare ilk cümlenin nesnesi (yanan şehir, 0,0 sn) ve ilk 3 sn'de hareket, tek odak;
- kapak vaatleri ≤ 10 sn: A (VURGU mantolu kadın 7,4 sn, danışmanlar ona döner 8,7 sn), B (gemiler 2,7 sn, iskele 4,2 sn);
- damga tek (KONSTANTİNOPOLİS · 532, P006), levha yok;
- P005'te velanın perde gibi açılması "eski oyuncu" okutuyor mu (geriye sıçrama ve sayfa kayması yok; VURGU P003'ten P006'ya yarı değerde sürer, P006 `Theodora`da tek açılış); P009 sayfa çevirmesi ≤ 0,5 sn;
- ilk 60 sn'de en çok iki yeni ad (Theodora, Hipodrom).

**480 px kontrolü:** her plan karesinin 480 genişlik kopyası; figür/zemin ayrımı, imza nesnesi, damga ve etiketler (Türkçe büyük harf: İ, Ş, Ç, Ö, Ü, Ğ), simge taraması.

**Kayıt:** her tur `biyografi/theodora/yapim_turlari/NN-ad.md`: ne değişti, neden, hangi bulgu kapandı, ölçüm sayıları.

**Durma ölçütü:** bir turda kör eleştiri kritik ya da önemli bulgu bulmazsa döngü durur. Kalan küçük bulgular kayda yazılır. Sonra tek seferlik son izleyici okuması (aşağıda Fable).

## 4. Model ve çaba

| Adım | Model / çaba | Neden |
|---|---|---|
| Bölümleme, plan.json, dosya düzeni, srt, tur kaydı | düşük çaba | rutin |
| Seslendirme çağrıları ve indirme | düşük çaba | araç çağrısı; yaratıcılık yok |
| Çekim seçimi (a/b) ve okunuş dinleme | Opus, orta | kulak hükmü, iki doruk |
| Zaman çizelgesinin yeniden hizalanması | Opus, orta (betikle) | hesap belirlenimci; plan bölme kararı yargı ister |
| Ön sınamalar, özellikle karar noktaları 3, 19, 20 | Opus, yüksek | yedeğe geçiş kararı listeyi değiştirir |
| Animatik ve bölüm render, düzeltmeler | Opus (varsayılan) | uzun tekrarlı yapım (MODEL_SECIMI 12 Ara satırı gibi) |
| Her turun kör eleştirisi ve simge taraması | Opus, yüksek, ayrı alt ajan | kritik; her tur |
| Kancanın sessiz animatik okuması (bir kez) | **Fable**, yüksek (Antigravity/Gemini anahtarı varsa önce o, ARACLAR §5; Fable doğrulama için) | ilk 30 sn en büyük kayıp yeri |
| Konsey ve Hipodrom dorukları (G, H) okuması (bir kez, animatikte) | **Fable**, yüksek | doruk sahnesi |
| Son izleyici okuması (durma ölçütünden sonra, bir kez) | **Fable**, yüksek | kanalın kuralı |

Fable en çok üç kez. Gerisi Opus.

## 5. Kullanıcı kararı bekleyenler

Kullanıcıya tek mesajda, önerimizle sorulur (§0). Renk kararı bölüm render'ından önce gerekir; ön sınamalar morla başlayabilir.
1. **Vurgu rengi: mor mu, kehribar mı?** Önerimiz **mor** (merkezin Tur 13 önerisiyle aynı): anlatı iki kez "mor" diyor (G07 "Bu mordan hiç ayrılmayayım", J12 "sırtında mor"); kehribar seçilirse bu iki satırda ses ile görüntü çatışır. Mor odada tek doygun leke olarak ayrışıyor, kehribar yangının ailesine düşüp kişiyi yangının içinde kaybettiriyor.
2. **Jüstinyen'e vurgu verilsin mi?** Önerimiz **hayır, yalnız Theodora**: Jüstinyen'in chlamys'i vurgunun koyu, doygunluksuz hâli, ışığa çıkmaz. Senin 532_kapı karen imparatoru vurgu mantolu gösteriyordu; bu öneriyle o kare de değişir (Açık soru 1).
3. **Mundus'un adı, Ravenna fotoğrafı, bugünkü kubbe + payanda kırpması:** aşağıda Açık soru 3, 5 ve 2. Ravenna fotoğrafı kullanılırsa lisansı Commons dosyasında ayrıca kontrol edilir (kaynak.md K37: CC BY-SA olabilir, atıf ister).

**Çekim listesinin "Açık sorular" bölümü, olduğu gibi (`cekim_SON.md`, C6 sonrası; 6 ve 7 yeni):**

> 0. **VURGU ve senaryodaki "mor".** Liste mor varsayar (merkezin önerisi; tur 13). İki satır rengi adlandırır: P082 (G07, "Bu mordan hiç ayrılmayayım"; çapa `Bu`) ve P139 (J12, "sırtında mor"). Kehribar seçilirse görüntü ile ses bu iki satırda çatışır; ayrıca kehribar ateşin `R.ates` tonundan parlaklıkla ayrılmalıdır.
> 1. **Jüstinyen'in rengi.** Merkezin 532_kapı karesinde imparator VURGU mantolu. Önerimiz (C4 #26 ile): tek doygun renk kuralı korunur, ama Jüstinyen'in chlamys'i VURGU'nun koyu, doygunluksuz hâli olur; ikisi de aynı rengi giyer, yalnız Theodora'nınki ışığa çıkar (G07'deki "bu mor" ortak hükümranlığın işareti olarak okunur, "asıl hükümdar o" tezi kurulmaz). Tablion yanda yamuk pano (Sabit 2). Karar merkezin; Ön sınama 10'da bakılır.
> 2. **Bugünkü Ayasofya (P113).** Kubbe ve iki dış payandanın yakın kırpımı; minare ve alem kadraj dışında. Merkez bu kırpımı onaylarsa soru kapanır. **Seçenek (C6 #16):** dış kırpım yerine yalnız iç mekân kubbesi (kubbe eteğindeki pencere dizisinden ışık); minaresiz kırpımın fark edilip tepki çekmesi riski kalkar, ama bina dıştan tanınmaz ve P114'ün 537 içiyle iki iç mekân art arda gelir (P113'ün `Ayasofya` çapası aynı kalır: kubbeye ışık vurur).
> 3. **İkinci komutanın adı.** Kaynakta Mundus (K63); anlatım ad vermiyor, ekranda da ad yok. Ayrım konik miğfer + düz yüzlü yuvarlak kalkanla; Ön sınama 10 sonuç vermezse küçük ad etiketi gerekir mi?
> 4. **Kesin süreler ve sessizlikler.** Başlangıçlar 94 sözcük/dk modelinden, sayılar okunduğu gibi. **Sessizlikler artık modelin içinde** (C4 #7, #23): A09, D10, I01, J09 ve K01'in ardından 0,6 sn (sayfa çevirmeleri P009, P045, P112, P134, P141a), G10 ve K03'ün ardından 1,25 sn (P086, P142 doruk durakları). Seslendirmede bu yedi ara bırakılmalı, sonra liste sözcük zamanlarıyla yeniden hesaplanmalı (özellikle kanca, doruklar ve 8 sn'lik planlar P037, P047, P130, P136; P007 C5'te bölündü).
> 5. **Ravenna mozaiği (P138-P139).** Kamu malı mozaik fotoğrafından yalnız yaka ve taç şeridi ayrıntısı (hale ve niş kadraj dışı) kullanılabilir mi? Şimdilik kendi kâğıt çizimimiz: damga yok, hale, niş ve kadeh yok; P138'de yüz bölgesi ışığın kenarında kesilir, P139'da baş koyu siluet (Ön sınama 8). **C5 #21:** yüz yeri bilerek koyu taş bırakılır; izleyici San Vitale mozaiğini tanıyıp eksikliği görebilir. Anlatıma bu turda dokunulmadı; senaryo turu için not: J12'nin "Bugün bildiğimiz yüzü bile bir mozaik" cümlesi boş yüz yeriyle çatışıyor mu, "bildiğimiz yüzü" yerine yüzsüz kuruluşa uyan bir söz gerekir mi, merkez karar verir.
> 6. **Yeşiller ve Maviler'in tonu (C6 #3; Ön sınama 11, yedek 2).** Liste iki takımı değer ve desenle ayırır (Yeşiller çizgili açık, Maviler düz koyu); yedek 1 flama biçimini de ayırır (kırlangıç kuyruklu üç kalın şerit / dikdörtgen düz). İkisi 480'de yetmezse iki takıma doygunluksuz, değerce ayrı iki serin ton verilmesi önerilir; tek doygun renk kuralı korunur, ikisi de VURGU'dan ve `R.ates`'ten belirgin biçimde soluk kalır. Tonların seçimi merkezin; bu listede ton adı yazılmaz. Takım adları (Yeşiller, Maviler) anlatımın sözcükleridir, ekranda yalnız P015'te etiket olarak geçer.
> 7. **Başlık 1 ve ilk kare (C6 İ8).** Başlık 1'in vaadi (532'de Ayasofya'nın yanması) ilk karede adıyla ödenmiyor: P001'de eski bazilikanın yıkıntısı adsız tütüyor; ad filmde ilk kez P058'de (`eski`de ESKİ AYASOFYA etiketi, ~4:50) geçiyor. Bu çekimin değil paketin riski. Merkez seçer: (a) başlık 1'den vazgeçilir; (b) P001'e kısa bir yer etiketi konur (ESKİ AYASOFYA, ekran yazısı, eylem sayılmaz; P001'in 2,7 sn'sine sığması ve `yanıyor`daki çöküşle yarışmaması gerekir, Ön sınama 13 ile bakılır); (c) olduğu gibi kalır ve vaat 4:50'de ödenir (ILK30 kural 6'ya göre zayıf).

(Son kontrolde değişirse `cekim_SON.md`'deki metin geçerli.)

**Senin açık kalanların** (KARAR §6), bu bölümde kapanacak ya da kullanıcıya gidecek: Hipodrom içi ve kalabalıktan tek figüre iniş (Ön sınama 3 ve 4); kadın kiti pozları (Ön sınama 7); müzik ve efekt hiç sınanmadı (ses planı çekim listesi Sabit 11'de); ses modeli karşılaştırması (kredi; önerin "yapılmasın", kullanıcı ses değişimini düşünmedikçe).

## 6. Bu oturumdan yapılamayanlar: merkezde

- **Talep ölçümü** (`araclar/talep/talep.py`, ayrıca `--outlier`): "ayasofya", "nika isyanı", "theodora", "maviler yeşiller", "hipodrom", "sultanahmet dikilitaş". Sonuç başlık sırasını (baslik_kapak.md §4) değiştirebilir.
- **Rakip akış testi** (`araclar/kapak/rakip_akis.py`) "ayasofya" aramasında; iki kapak küçültmeleri (168×94, 120×68) ve `odak.py` ile tek odak (B'de iskele mi yangın mı).
- **Başlık ve kapak A/B planı:** baslik_kapak.md §6. Özet: başlık 1 "532'de Ayasofya Yandı. Gemiye Biner miydin?" sabit; kapak A "SÖZ ONDA" ile B "KAÇIŞ HAZIR" testi; 48. saatte TO < %2 ise test durur. Kapak kareleri: A P003 (~9,2–9,6 sn; hedef ≤ 9,5), B P002 (~4,3–5,0 sn). Yükleme günü önceki bölümün başlık kalıbı kontrol edilir (D6).
- **Tahminler** (yayından önce `analiz/tahminler.md`'ye, kullanıcı onayıyla): 7. gün 0:30 ≥ %63; B01 ± 15 sn'de düşüş ≤ 4 puan; ilk 60 sn'de en çok iki yeni özel ad; 48. saat TO ≥ %2,8; kapak testinde bir kol ≥ %60.

## 7. Onaysız yapılmayanlar
Yayın, Studio'daki her değişiklik, depoya yazım (bu dosyalar dahil) ve kredi harcayan her adım kullanıcının açık onayını bekler. Onay istenirken ne yapılacağı, nereye ve kaç kredi tek satırda söylenir.
