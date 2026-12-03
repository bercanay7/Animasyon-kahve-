# Epiktetos: müzik ve efekt notları

Müzik ve efektler tamamen sentez: numpy, örnek ses yok, indirme yok, ücretli üretim yok, telifli müzik yok.
- Motor `sokrates/audio/score.py`'den alındı ve korundu: KS teli, tahta gövde, dron, tef, aulos, yankı, spektral kısma, sınırlayıcı.
- Beste bölümleri (`a_kanca` … `h_kandil`) ve efektler bu film için yazıldı.
- Her vuruş bir cümleye (`S('G15')`) ya da kelimeye (`W('A03','kırılıyor')`) bağlı. `timeline.js` değişirse yeniden çalıştırmak yeter. Son üretimde bulunamayan kelime yok.

## Üretim (film klasöründen: `filozoflar/epiktetos/`)
```
python3 audio/score.py                        # music.wav + motifler.txt + music_pk.json (ölçek)
STEM=ton python3 audio/score.py               # music_ton.wav: yalnız tonlu müzik, aynı ölçek (telefon denetimi)
STEM=efekt python3 audio/score.py             # efekt.wav (KIRIK=darbe, varsayılan)
KIRIK=sessiz STEM=efekt python3 audio/score.py   # efekt_sessiz.wav
python3 audio/mix_ffmpeg.py                   # mix.wav: anlatım + müzik (13 LU altı) + efekt (16 LU altı), -14 LUFS
KIRIK=sessiz python3 audio/mix_ffmpeg.py      # mix_sessiz.wav
python3 audio/olcum.py > audio/olcum.txt      # düzey eğrisi, telefon bandı, tonsuz aralıklar, miks
python3 audio/muzik_denetim.py                # stanford/tools/muzik_denetim.py kopyası (telefon bandı, ikinci görüş)
```
- Her biri ~1 dk sürer.
- `music.wav` yeniden üretilince `music_ton.wav` da üretilmeli, çünkü ölçek `music_pk.json`'dan okunur.
- wav'lar `audio/.gitignore`'da.
- **Kırılma seçeneği yalnız efekt izini değiştirir;** müzik iki hâlde aynıdır.

## Ses dünyası: iki dünya, görüntüyle aynı
- **Yunan dünyası:** kanca, köle, sürgün, Nikopolis okulu, ev, kaynaklar ve kandil.
  - Çalgılar Sokrates'in ailesinden: kithara/lir teli, alçak Mi dronu (bir ve iki oktav üstte katman), çok seyrek tef.
  - Ses kümesi Mi merkezli "Dor" (bugünkü Frig rengi).
  - **Okul La merkezli** (Sokrates'te Akademi = "yeni yer") ve **aksak 7/8 (2+2+3)** ölçüde. "Aksak" Türkçede "topal" demek: topal adamın okulu kendi yürüyüşüyle çalar. Bu bir fikir; anlatımda geçmiyor.
- **Roma dünyası:** B01 "sarayı"ndan başlar; saray, komplo, Nero'nun son gecesi ve Domitianus.
  - Renk: parlak, tören gibi ama soğuk.
  - **Çift aulos:** ezgi borusu artı bir oktav altta ikinci çalgıcı (22 ms geriden), Fa bordunu, az vibrato.
  - **Çerçeve davul:** tören yürüyüşü (dum . tek tek) ya da yavaş nabız.
  - Zemin: Fa2–Do3 dronu ve üstte yüksek, boş bir beşli (Do5–Sol5, cam gibi).
  - Mod: Fa merkezli Lidya. Fa ile Si arasındaki tritone sarayın soğukluğu.
- **Kullanılmayanlar:** org (hydraulis dahil), koro, çan, yaylı takımı, timpani, metal zil. Hepsi dinî ya da Batı çağrışımı taşır. Motordaki fonksiyonlar duruyor ama çağrılmıyor.
  - Efekt izinde yalnız H02'deki kesede birkaç boğuk sikke var.
- **Geçişler sözcüğe bağlı:**
  - B01 "sarayı" (43,1 sn);
  - D05 Yunan'a dönüş;
  - E02 ve E06 saraya dönüş;
  - **E08 iki yarı:** "saraydan"da aulos iner (Do5 → Si3), "öteki/sürgünden"de lir çıkar (Mi3 → Si4). İki çizgi Si3 çevresinde kesişir: İkaros ile çukurdaki adam.

## Motifler (`motifler.txt` her çalışı saniyesiyle listeler)
| Motif | Notalar | Nerede |
|---|---|---|
| **BACAK** (ana motif) | Gergin tek tel: tremolo, perde Mi3'ten çeyrek seslerle yükselir. Si3'e varmadan (≈ La#3 + çeyrek) **kopar**. Hedefi Mi3 Si3 Mi4 | **A01 "tutmuş" → A03 "kırılıyor"** (2,3–11,3 sn). Telin bir oktav üstünde ince gerilim tonu eşlik eder. Kopuşta kısa bir "tıng" çalar, sonra ~1,5 sn sessizlik gelir. **A03 "söylemiştim"de aynı tel sakin, tek Mi4.** Anı olarak (kısa, yükselmeden): A06 "bacağı büken", B11 "bacağından", G01 "Peki bacak?", G07 "işkence". **G12:** "Bacağım sakat kaldı!"da gergin (yakınan), **"Köle!"de aynı tel gevşek Mi3**. **G15 "bacak … elinde olmayan bir şeydi"de çözülür:** Mi3 · Si3 · Mi4 (telin hiç varamadığı Si'ye varılır). Kuyrukta bir kez daha |
| **YERİNDE** (Sokrates'ten) | Mi3 Si3 Mi4 açık beşli | G11 "isteyerek kalıyordu". Bacağın çözülüşüyle aynı sesler, bilerek: Sokrates'in "yerinde kalması" ile Epiktetos'un bacağı aynı yere varır |
| **MÜZİK YAP** (seri bağı) | Mi4 La4 · Sol4 Fa4 Mi4 | F12 "Sokrates" cümle bitince tam; G11 "Sokrates'i"de iki ses |
| **EPAPHRODİTOS** (İkaros: çık, düş) | Fa4 La4 Si4 · Do5, çift aulos | **çıkar:** B01 adı, C02 "getiren Epaphroditos", D01 "son görevi" (doruk). **takılır** (Do gelmez): C06 "efendine söylerim". **alçakta iki ses:** D03 "yardım eden adam: Epaphroditos". **düşer:** E07 "sürgüne → öldürtüyor" (Do5 Si4 La4 Fa4, son Fa kesik). **soluk:** G09 "Epaphroditos olduğunu söyleyen … yok" |
| **SARAY** renkleri | aulos tek ton Si4 (tritone) ya da kısa tören ezgisi | A06 "efendisine" (ilk, uzakta), B06 alaylı tören, B08 sahte ağıt, C07 "halka söner", D02 "ışıklar söner", E02 Domitianus, G04 "efendisi" (adsız), H04 "zalim", H06 "Nero'nun adamı", G15 "efendi". Hepsi çok soluk |
| **AYIRMAK** | Mi4 tınlar (elimizde) · Fa4 boğulur (elimizde değil) | C10 "elinde olanla olmayanı", F05, F06 (önce üç tınlayan ses "düşündüğümüz / istediğimiz / kaçındığımız", sonra üç boğuk ses "bedenimiz / malımız / ünümüz"), F09 "ayırmak", G13 ("engelidir" boğuk, "iradenin" tınlar) |
| **KANDİL** | La3 Do4 Mi4 Re4 (açık biter); sonda + Mi4 | F07 toprak kandil, F10 bebek (ninni gibi), H01, H07 sonrası, bitiş kuyruğu (KANDİL/son) |
| **SENECA** | Re4 bordun üstünde aulos La4 → Sol4 | C03 "Seneca'ya" (ekim), H08 "Seneca'nın" (bitiş köprüsü, çok uzak) |
| **AKSAK** | La3 · Mi4 · Do4/Re4, 7/8 | F02 "ders odası" (tek yerde çok seyrek tef), F03–F04, F09; G05 "topal"da Mi'de iki ölçü; E04 ve G14 "topal"da iki adım (uzun-kısa) |
| **TEPKİ** | Mi4 Sol4 La4 Si4, hızlı ve hafif | E05 "gülerek, neşeyle" |

## Bölüm haritası
- **A kanca (0–41).** Ayrıntı:
  - İlk karede tek tel; 2,3 sn'den gergin tel ve gıcırtı.
  - **11,3 kopuş, sessizlik.** 12,9'da dron döner; "söylemiştim"de sakin Mi4.
  - A04: "herkes"te aynı nota üç yerden; "ama"da Fa3 ve çatlak; "anlatmıyor"da Si3.
  - A05 yürüyüş arpeji.
  - A06: "efendisine"de sarayın rengi uzakta, "kırdı?"da açık Si3.
- **B efendi (41–108).** Ayrıntı:
  - "Sarayı"nda çift aulos tören ezgisi ve soğuk zemin; tören davulu; EPAPHRODİTOS ilk kez çıkar.
  - Ders odası anlarında Yunan teli araya girer: B02 "köleydi", B03, B04 "iki", B09 gülüş ve "Hayır".
  - Saray sahneleri hafif alayla: ayakkabıcının töreni, sarkan "danışıyor", sahte ağıt, "milyon"da davul.
  - B11 "bacağından"da telin anısı.
- **C komplo (110–185).** Ayrıntı:
  - Saray gecesi: Fa–Si tritone pedi ve 1,4 sn'lik davul nabzı.
  - C03: üç kapanış (tok) ve SENECA.
  - **C05 idam:** müzik neredeyse çekilir, yalnız ince ped kalır. "Vuruyor"da yumuşak bir tok; kılıç sesi yok. "Uzatıyor"da tek tel Mi4: irade Yunan sesiyle duyulur.
  - C06–C07: EPAPHRODİTOS takılır, halka söner.
  - C08–C10 ders odası: zorbanın tehdidi davulda, Epiktetos'un cevabı telde, sonda AYIRMAK.
- **D Nero'nun son gecesi (187–224).** Ayrıntı:
  - EPAPHRODİTOS doruğa çıkar; "çöküyor"da saray ışıkları söner (inen aulos).
  - "Kaçıyor"dan sonra hızlanan davul nabzı (0,62 sn).
  - **"Kıyıyor"da kapı kapanır, müzik ~1 sn susar.** Ardından motif alçakta iki ses.
  - D05: Yunan'a dönüş; özgürlük, ders arpeji.
- **E sürgün (225–277).** Ayrıntı:
  - Domitianus (sert çift aulos ve tok); "filozof"ta tek tel.
  - E04 deniz: sallanan lir (6/8); "Nikopolis"te açık akor.
  - E05 TEPKİ.
  - E06–E07: saray döner, EPAPHRODİTOS düşer, "öldürtüyor"da kesilir. "Yirmi yedi"de iki tok.
  - **E08 kesişme.**
- **F okul (278–360).** Ayrıntı:
  - La dronu ve aksak okul; Arrianos.
  - AYIRMAK F05–F06.
  - F07 gece: KANDİL ilk kez. F08 hafif gülüş.
  - F10 bebek: KANDİL.
  - F12: MÜZİK YAP.
- **G peki bacak? (362–471).** Ayrıntı:
  - Kaynaklar seyrek ve alçak.
  - Saray yalnız G04 "efendisi"nde (adsız), soluk.
  - G07: "işkence"de telin anısı, "hasta yatağı"nda sıcak La akoru.
  - G08 iki yana bölünür.
  - G11 Sokrates; G12 gergin → gevşek; G13 AYIRMAK.
  - **G15 çözülüş.**
- **H kandil (473–547).** Ayrıntı:
  - Sıcak La dronu ve tek lir, az nota; saray yalnız soluk anı.
  - **H07'den sonra** ("koyarsın" +0,55 sn) KANDİL açık biter; notalar H08 başlamadan susar.
  - H08 boyunca yalnız dron ve uzakta SENECA.
  - **Bitiş ekranı kuyruğu** (H08 sonu 531 → 546,9): KANDİL/son, bacağın gerilimsiz çözülüşü, tek tel. Son 4 sn kapanış.

## Bilerek sessizlikler (`score.py` → `sessizlikler()`; altında -58 dB oda tonu)
1. **A03 "kırılıyor" (11,28):** tel kopar. Müzik 60 ms'de iner, 12,85'te dönmeye başlar, 13,6'da tam döner.
   - Tam sessizlik ~1,5 sn ve "Bacak kırılıyor. Köle yine konuşuyor" cümlesinin içine düşer.
   - Efekt izinde: KIRIK=darbe ise susma darbeden 0,75 sn sonra başlar; sessiz ise müzikle birlikte.
2. **D03 "kıyıyor" (203,3):** kapı kapanır, ışık söner. Müzik ~0,9 sn tam sessiz kalır; efekt kapının çınlamasını korur.
3. **Neredeyse çekilme (sessizlik değil):** C05 idam ve E07 "öldürtüyor" sonrası (yalnız çok ince ped).

## Efektler (`efekt.wav`, ayrı ve hafif)
Hepsi sözcüğe bağlı. Plan numaraları `planlar.md`'den.

**Not:** yönergedeki P021 / P032 / P044 numaraları plan listesiyle tutmuyor. İçeriğe göre eşledim:
- gölge idamı P022'dir (C05);
- "kapı kapanır, ışık söner" P030 (D03 Nero), P032 (D05 özgürlük) ve P040'tır (E07 Epaphroditos);
- P044 Arrianos'un yazdığı plandır.

| Ne | Nerede |
|---|---|
| bükülen bacak: kumaş sürtünmesi + eklem/tahta gıcırtısı (yapış-kay), yavaş sıklaşır, "kırılıyor"da kesilir | A01 "tutmuş" → A03 "kırılıyor" |
| **kırılma** | KIRIK=darbe: **boğuk tahta darbe** (150 → 72 Hz, 900 Hz alçak geçiren, 46 Hz sarsıntı; tiz çatırtı yok, kemik sesi değil). KIRIK=sessiz: hiçbir şey |
| ostrakon çatlar / parça düşer | A04 "ama" / A04 "anlatmıyor" +0,25 sn |
| kapı açılır | B06 "alıyor" (P012), C02 "komplo" (P019), E02 "kovuyor" (P035) |
| üç kapı sırayla kapanır | C03 "öldürülüyor" (P020) |
| gölge idamı: yumuşak, boğuk tok; kılıç yok. Ardından kandil söner (puff) | C05 "vuruyor"; C05 sonu (P022) |
| atlılar uzakta, yaklaşır (toprakta dörtnal) | D03 "atlıların" -1,6 sn → "kıyıyor" (P030) |
| kapı kapanır + ışık söner | D03 "kıyıyor" (P030), D05 "özgürlüğüne" (P032, yalnız kapı), E07 "öldürtüyor" (P040) |
| mühür | E01 "mal" (P034) |
| deniz ve gemi (dalga kabarması, köpük, gövde gıcırtısı ×3) | E04 "denizi" → "Nikopolis'e" (P037) |
| tablete kalem (stylus, balmumu) | F01 "ulaştı" (P042), F03 "yazıyor" ve "tarihçi" (P044), F04 "kelimeleriyle"de durur (P045) |
| kandil alevi (neredeyse sessiz kıpırtı) | F07 (demir kandil "çalınıyor"da biter; sonra toprak kandil), F10, G12–G13 ("Köle"de alev kıpırdar), H01 → sona |
| sayfa | F11 "yorumcudan", G06 "sözlüğü" |
| rulo toza döner | G03 "kayboldu" |
| ostrakon belirir (kil) | G06 "hastalık" |
| kese el değiştirir | H02 "drahmi" |

## Ölçümler (son üretim; ayrıntı `olcum.txt`)
- **mix.wav (KIRIK=darbe):** -14,2 LUFS entegre; gerçek tepe -1,5 dBTP (≤ -1); LRA 4,7 LU; 48 kHz stereo; 546,85 sn.
- **mix_sessiz.wav:** aynı değerler (-14,2 LUFS, -1,5 dBTP).
- **Kazançlar:**
  - müzik anlatımın 13 LU altında (-22,6 dB);
  - efekt 16 LU altında (-19,9 dB);
  - anlatım -24,5 LUFS.
- **music.wav düzey eğrisi** (saniye saniye eğri `olcum.txt`'de):
  - Tam bant: medyan **-18,4 dBFS**, **-60 dB üstü 545/546 sn**, -40 dB üstü 543.
  - 300 Hz üstü: medyan -23,4 dBFS, -60 dB üstü 545/546.
  - Tek -60 altı saniye A03 kopuşu (0:12). D03 sessizliği o saniyede -50.
- **Telefon bandı** (tonlu iz `music_ton.wav`, miksteki kazancıyla, 300 Hz–8 kHz):
  - Tonlu müzik medyanı -37,4 dBFS.
  - Konuşmada anlatımın medyan 16,1 dB altında; en kötü %10'luk dilim 21,4 dB altında.
  - **Duyulduğu saniye 533/546 (%98).** `muzik_denetim.py` aynı sonucu veriyor (%97).
  - 5 sn'yi aşan tonsuz aralık: **0**.
  - Sokrates'te bu oran %90'dı, konuşmada fark 17,2 dB.
- **Ara ölçüm (ders):** ilk üretimde A05 (0:27–0:32) 5 sn tonsuzdu. Dron A05 başında bitiyordu, A06 dronu ise 1 sn önce başlıyordu. G08 (6:49–6:53) ve F08→F09 (5:33) aralarında da kısa çukurlar vardı. Üç dron uzatıldı: %96 → %98, aralık 1 → 0.
- **Efekt izi:** -60 dB üstü 181/546 sn (alev ve deniz yüzünden; seyrek değil ama çok alçak).

## Kırılma seçeneği (A03 "kırılıyor", 0:11,3): yönetmenin kararı
- **İki hâlde ortak:** gergin tel 9 sn yükselir; kırılmada kısa bir tel "tıng"ı ile kopar, müzik susar.
- **darbe** (`mix.wav`): boğuk tahta darbe efekt izinde. 0:11,3'te ~-14 dB (250 ms RMS, efekt izi), ~0,5 sn'de söner, sonra sessizlik.
- **sessiz** (`mix_sessiz.wav`): yalnız kopuş ve sessizlik.
- **Önerim: darbe.**
  - Görüntüde "kesme + kısa sarsıntı" var; darbe sarsıntıyla eşleşir.
  - Darbe olmadan 0:11'deki ani susma telefonda kopukluk ya da hata sanılabilir. Videonun en pahalı saniyeleri bunlar.
  - Darbe boğuk ve alçak; tiz çatırtı yok, kemik okunmaz. Dram ölçüsü korunuyor: bedel yumuşatılmadı, gerçekçi kemik sesi yok.
  - Sessiz hâl daha soyut ve daha "kanal gibi". Kulakla karar verilmeli (aşağıda 1).

## Kulakla dinlenecekler
1. **0:00–0:15 kanca ve kırılma:**
   - Gergin tel tremolosu çeyrek seslerle yükseliyor. Gerilim mi, akort bozukluğu mu duyuluyor?
   - Gıcırtı abartılı mı?
   - 0:11,3'te kopuş: `mix.wav` ile `mix_sessiz.wav`'ı karşılaştırın. "Söylemiştim"deki (0:13,9) sakin Mi4 kopuşa cevap gibi duyuluyor mu?
2. **0:43 "sarayı":** çift aulos tören ezgisi ve soğuk beşli.
   - "Roma" diye ayrışıyor mu?
   - Aulos sentezi kamış gibi mi, sentezleyici gibi mi?
   - Org ya da kilise çağrışımı var mı? (Olmamalı; org yok, ama yüksek beşli ped kontrol edilmeli.)
3. **2:14–2:23 C05 idam:** müzik çekiliyor, "vuruyor"da yumuşak tok, "uzatıyor"da (2:22,5) tek tel. Fazla mı çıplak?
4. **3:20–3:27 D03:** uzaktan yaklaşan atlılar, "kıyıyor"da kapı ve ~1 sn sessizlik, sonra alçak iki nota.
5. **4:23–4:36 E07–E08:** EPAPHRODİTOS düşüşü "öldürtüyor"da kesiliyor. E08'de aulos iniyor, lir çıkıyor. Kesişme duyuluyor mu, karışık mı?
6. **4:44–5:05 aksak okul:** 7/8 topal ritim. Doğal mı, oyun havası mı? Tef çok seyrek (yalnız F02).
7. **7:12–7:50 G11–G15:** MÜZİK YAP iki ses ve YERİNDE; G12 "Köle!" (7:23,6) gerilimden gevşek tele geçiş; G15 "bacak" (7:45) çözülüşü.
8. **8:38–9:07 son:**
   - H07 sonrası KANDİL (8:43,5) H08'in ilk sözcüğünden önce susuyor mu?
   - H08 (8:45–8:51) anlaşılır mı? Uzaktaki SENECA aulosu konuşmayı örtüyor mu?
   - Bitiş ekranı kuyruğunun (8:51–9:07) yumuşaklığı.
9. **Telefonda ve TV'de genel:** konuşmada tonlu müzik anlatımın ~16 dB altında (Sokrates'te 17). Konuşma altı kısma 4,5 dB (Sokrates ayarı). Anlaşılırlık telefonda kontrol edilmeli; gerekirse `mix_ffmpeg.py 14` (müzik 1 LU daha alçak).
10. **Efekt düzeyi:** kandil alevi ve deniz çok alçak tutuldu. Duyulmuyorsa sorun değil; hışırtı gibi duyuluyorsa `alev()` hızını düşürün.
