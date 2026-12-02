# Sokrates: müzik ve efekt notları

Tamamen sentez: numpy, örnek ses yok, indirme yok, ücretli üretim yok, telifli müzik yok. Motor `narkissos/audio/score.py`'den alındı (KS teli, tahta gövde, dron, tef, yankı, spektral kısma, sınırlayıcı). Beste bölümleri (`a_kase` … `f_platon`) ve efektler bu film için yazıldı. Her vuruş bir cümleye (`S('C13')`) ya da kelimeye (`W('C13','seçti')`) bağlı; `timeline.js` değişirse yeniden çalıştırmak yeter.

## Üretim
```
python3 audio/score.py               # music.wav + motifler.txt + music_pk.json (tonlu izin ölçeği)
STEM=ton python3 audio/score.py      # music_ton.wav: yalnız tonlu müzik, music.wav ile aynı ölçek ve aynı rastgelelik
STEM=efekt python3 audio/score.py    # efekt.wav: yalnız efektler
python3 audio/mix_ffmpeg.py          # mix.wav: anlatım + müzik (anlatımın 13 LU altı) + efekt (16 LU altı), -14 LUFS, TP -1,5
python3 audio/olcum.py > audio/olcum.txt
```
Her biri 1–2 dk sürer. `music.wav` yeniden üretilince `music_ton.wav` da üretilmeli; ölçek `music_pk.json`'dan okunur. `__pycache__` silinebilir; wav'lar `.gitignore`'da.

## Ses dünyası
- **Çalgılar:** kithara/lir (Karplus-Strong teli + tahta gövde), aulos (yeni: çift kamış, burun formantı ~1,35 kHz, nota başında aşağıdan kayma, nefes; isteğe bağlı bordun borusu), alçak dron (üstünde bir ve iki oktav katman), çok seyrek tef (`dum`/`tek`).
- **Kullanılmayanlar:** koro, org, yaylı takımı, çan ve timpani. Bunlar dinî ya da Batı orkestrası çağrışımı taşır. Motordaki fonksiyonlar duruyor ama çağrılmıyor.
- **Ses kümesi:** yalnız beyaz tuşlar.
  - Mi merkezli: antik "Dor" dizisi, bugünkü Frig rengi (Fa doğal). Mahkeme, hücre ve yas bu renkte.
  - Re merkezli (bugünkü Dor): çarşı.
  - La merkezli: Akademi, yani beyaz zemin ve yeni yer.
  - Motif La'ya taşınınca Si♭ yerine Si çalar.

## Motifler (`motifler.txt` her çalışı saniyesiyle listeler)
| Motif | Notalar | Nerede |
|---|---|---|
| **MÜZİK YAP** (ana motif) | Mi4 La4 · Sol4 Fa4 Mi4 (dörtlü atlayış + inen Dor dörtlüsü) | tohum A05 "öğrenciye bakıyorum", C08 "felsefeyi bırakmayacağım" (felsefe en büyük müzik); **D05** "müzik yap": bütün teller titrer, cümle bitince tam ve açık; D07 yarıda kalır (şiirler ulaşmadı); E11 "konuşması"; E29 alçakta "en adili"; **F02 "hastaydı"** Mi5'te; F07, F08, F09 "gençleşmiş" (yüksek, hızlı); **F15 "çoğaldı"** altı ses kanon; F17; kuyrukta iki kez |
| **Tohum** (iki ses, 3 nota) | Mi-La-Sol + La-Re-Do | C14 "çoğalacak": F15'teki çoğalmanın kehaneti |
| **PAİAN** | Mi La Si Do Re Mi, çıkan; tefte paion ritmi (– u u u) | D06 "Apollon'a" |
| **PLATON** | Mi→La (motifin ilk aralığı) | A03, B06, C03, C12, F19 "taşıyacak"; **eksik** (yalnız Mi, La gelmez): E02 "Platon aralarında değildi", F13 "orada değildi" |
| **YERİNDE** | Mi3 Si3 Mi4 açık beşli | B02 "cesur adam yerinde kalır" ↔ D18 "yerinde kaldı" |
| **İnen dörtlü** | La3 · Sol3 · Fa3, her cümlede bir nota; Mi gelmez | E22 "uzandı", E23 "hissetmiyordu", E24 "yüzü" → E25 sessizlik |
| **Aulos ağıtı** | Si-La-Sol-Fa-Mi, kaymalı | E04 Ksanthippe'nin haykırışı, E05, E12, E14, **E20–E21** (E21 "sessizlik" sözcüğünde kesilir), F14 iki notalık yankı |
| **Kulaktaki aulos** | Mi-Fa-Mi salınımı, uzak | D17 "yankılanıyor". Kriton 54d'de Sokrates yasaların sözlerini Korybantların kulağındaki aulos gibi duyar; bu bir yorum, anlatımda geçmiyor |
| **Tek tel** | Mi4 | ilk kare (kâse), A02–A04 nabız, B09 "evine döndü", C06 "getirmedi", D16 "insanlar", E01; F11 "hep aynı şeyi söyler" (aynı nota tekrar); **F16** Sokrates'in Mi'si ("Sokrates'in mi") ve öğrencinin La'sı ("öğrencinin mi") |

## Bölüm haritası
- **A kanca (0–41).**
  - Dron Mi2–Si2. İlk karede tek tel; "Kaçmadı"da alçak Si3.
  - Tek tel nabzı; Platon'un adında Mi→La; A05'te motifin ilk duyuluşu.
- **B çarşı (41–117).**
  - Re merkezli lir ostinatosu, La pedalıyla.
  - "İskitler"de tefte dörtnal (~2,3 sn, soldan sağa).
  - "Dağılıyor"da düzen dağılır: düşen teller.
  - Gençler: daha yüksek ve hafif ostinato.
  - "Ateşe": inen dörtlü, hızlı.
  - Otuzlar: Mi dronu ve 1,6 sn'de bir tok vuruş. "Dördü gitti"de dört hafif adım; "evine"de tek tel.
  - "Demokrasi"de Re açılır; "mahkemeye"de tok + derin vuruş.
- **C mahkeme (117–233).**
  - Dron yükselir: Mi2 Si2 → +Mi3; C10–C12'de üstte Fa3 (Frig gerilimi).
  - Aristophanes'te gülünç koşu.
  - Oylar: C09 girişinde tok, "Suçlu"da en tok vuruş, "otuz"da hafif tok. "Kovulurum"da üç kapanış vuruşu.
  - C11 "Sorgulanmamış … değmez"de Si4 ve Mi5.
  - **C13:** dron cümle başında çekilir; "seçti"de tek ağır vuruş (tef + derin gümbürtü + Mi2 teli). Ardından kısa sessizlik (aşağıda). C14'te dron döner.
- **D hücre (235–369).**
  - Seyrek, gece; D02 "rüzgâr"da hafif rüzgâr dokusu.
  - D05 rüya: yüksek ışık pedi, teller titrer, motif.
  - D06: paian, ardından Ezop (tilki ve karga: iki tiz koparma).
  - D08–D12: şafak, uyuyan Sokrates'e ninni gibi beş nota, Kriton'un planında atan lir.
  - D13–D16: yasalar. Dron derinleşir, 2,2 sn'de bir tok vuruş.
  - D17: aulos. D18: YERİNDE. D19: Mi–Fa sürtünmesi.
- **E son gün (370–575).**
  - E02 sabah arpeji; Platon yok (yalnız Mi).
  - E04–E05 aulos haykırış ve ağıt; E06–E11 lir sohbeti (E09 "güldü"de iki tiz not).
  - E12 ve E14 alçak aulos.
  - **E17–E19 müzik neredeyse çekilir:** yalnız çok ince, yüksek bir ped (müzik izi ≈ -47 dB).
  - E20–E21: tam aulos ağıtı. "Sessizlik"te kesilir.
  - E22–E24: inen dörtlü.
  - **E25–E27 tam sessizlik.** E28 "borcun"da dron döner; horoz efekt izinde.
  - E29: motif alçakta, "en adili"nde Mi'ye iner (dörtlünün eksik Mi'si burada).
- **F Platon (575–755).**
  - Kırmızı figürde seyrek ve alçak.
  - **F02 "hastaydı"da renk açılır:** yüksek ışık pedi (Mi4 Si4 Mi5), tiz tel serpintisi, "sanırım"ın ardından motif Mi5'te, yumuşak. F03 "susar"da tek tiz tel.
  - F04–F08 Akademi: La merkezli yürüyüş ostinatosu.
  - F09: Mi–Fa salınımı, "gençleşmiş"te hızlı ve yüksek motif.
  - F11: aynı notayı tekrarlayan tek tel.
  - F12–F14: sıcak ped.
  - **F15 "çoğaldı":** motif altı seste kanon (Mi4, La4, Mi5, Si4, Mi3, La5).
  - **F16: tek tel**, dron çekilir.
  - F17 "veremezler"de motif.
  - Bitiş kuyruğu (son ~22 sn): motif Mi4'te, arpej, motif Mi5'te, tek tel. Son 4 sn kapanış.

## Bilerek sessizlikler (`score.py` → `sessizlikler()`; altında -58 dB oda tonu, kopukluk sanılmasın)
1. **C13:** "seçti"deki vuruş ~1 sn çınlar, ~220–221,8 sn tam sessizlik, C14 başında 1,5 sn'de döner. Telefon listesine girmiyor (5 sn'den kısa). C13 cümlesinin başında dron zaten çekilmiş olur; vuruş tek başına duyulur.
2. **E25–E27:** E25'ten 1 sn önce düşer. ~536,3–557,2 sn arasında müzik ve efekt yok. E28 başında döner.
3. **E17–E19:** sessizlik değil, "neredeyse çekilme": ince ped, telefonda duyulmuyor.

## Efektler (`efekt.wav`, ayrı ve hafif; miksteki tepe anlatımın ~15–25 dB altında)
| Ne | Nerede |
|---|---|
| çarşı uğultusu (biçimlendirilmiş gürültü sesleri) | B01 (+B02 başı); mahkeme mırıltısı C03, uzak |
| kalem rulo üstünde | A03 "yazarken", A04 (P005), D04 "şiir" (balmumu tablet), F01, F06 "yazdı", F16 "öğrencinin"de durur |
| mangal ateşi | B07 "ateşe" (~3 sn) |
| oy taşları (tık + kil kabın tınısı) | C09 başından "Suçlu"ya dokuz taş, son taş "Suçlu"da, "otuz"da küçük öbek; C13 başından "ölümü"ne kap dolar |
| zincir | D03 "zincir", çok hafif |
| kapı | D08 açılır (gardiyan); D18 "kaçmadı" kapanır; E05 "götürdü", E12 "gönderdi", E14 "çıktı" kapanır; E17 "bir adam içeri girdi" çok hafif açılış |
| horoz | E28 "tartışılıyor"da kanat çırpışı; cümle bitince uzak, hafif ötüş (~564 sn) |
| **kâse** | **sesi yok:** kâse yere değmez (E19 "içti"de de) |

## Ölçümler (son üretim; ayrıntı `olcum.txt`)
- **mix.wav:**
  - -14,3 LUFS entegre. loudnorm TP -1,5 sınırında 0,3 LU altında kaldı.
  - Gerçek tepe -1,4 dBTP (≤ -1). LRA 4,8 LU.
  - 48 kHz stereo, 754,83 sn.
- **Kazançlar:** müzik anlatımın 13 LU altına (-17,2 dB), efekt 16 LU altına (-23,0 dB).
- **music.wav düzey eğrisi:**
  - Tam bant: medyan -25,0 dBFS; -60 dB üstü 729/754 sn.
  - 300 Hz üstü: medyan -30,5 dBFS; -60 dB üstü 728/754 sn.
  - Kalan ~25 sn sessizlikler ve kapanış.
- **Telefon bandı** (tonlu iz `music_ton.wav`, miksteki kazancıyla, 300 Hz–8 kHz):
  - Tonlu müzik medyanı -39,0 dBFS.
  - Konuşmada anlatımın medyan 17,2 dB altında; en kötü %10'luk dilim 24,4 dB altında.
  - **Duyulduğu saniye 677/754 (%90).**
- **5 sn'yi aşan tonsuz aralıklar: 2, ikisi de bilerek.**
  - 8:16–8:23 (E17–E19 neredeyse çekilme).
  - 8:56–9:22 (E25–E27 tam sessizlik).
- **Ara ölçümler (ders):**
  - İlk sürüm %30'du: 40 aralık, 391 sn. Dron 300 Hz altında kalıyordu; konuşmada kısma 9 dB'di.
  - Düzeltme:
    - alçak dron %60'a indi;
    - bir oktav üstündeki katman güçlendi (×1,3, kesim 1,6 kHz);
    - **iki oktav üstünde sinüs ağırlıklı katman** eklendi;
    - lir veri yolu 0,6 → 0,8;
    - konuşma bandında kısma 9 → 4,5 dB;
    - boşluklara seyrek tel eklendi.
  - Sonuç: %61 → %64 → %90. Asıl sıçramayı iki oktav üstündeki katman yaptı: Mi2–Si2 dronunun bir oktav üstü bile (165 / 247 Hz) telefon bandının altında.
- **Sapma (gerekçeli):**
  - Motorun konuşma altı kısması 9 dB'den 4,5 dB'ye indi. Gerekçe: telefon ölçütü.
  - Anlatımla tonlu müzik arası konuşmada medyan 17 dB. Anlaşılırlık için kulakla kontrol edilmeli (aşağıda 2).

## Kulakla dinlenecekler
1. **C13–C14 (3:38–3:43):** dronun cümle başında çekilmesi, "seçti"deki tek ağır vuruş ve ardından ~1 sn sessizlik. Vuruş fazla mı sert, sessizlik kopukluk gibi mi duyuluyor? (Müzik izinde vuruş tepe -9,5 dB.)
2. **E17–E29 (8:07–9:33):**
   - E17–E19'da müzik yalnız ince bir ped; E20–E21'de aulos ağıtı "sessizlik" sözcüğünde kesiliyor.
   - İnen dörtlü La-Sol-Fa, ardından E25–E27 tam sessizlik.
   - E28 sonunda horoz: hafif ve uzak mı, gülünç mü?
   - Aulos sentezi kamış gibi mi, yoksa sentezleyici gibi mi duyuluyor?
3. **F02 "hastaydı" → F16 (9:50–11:48):**
   - Beyaz zemin geçişinde yüksek motif; F15'te altı sesli kanon.
   - F16'da her şeyin çekilip tek telin kalması.
   - Telefon hoparlöründe iki oktav üstündeki dron katmanı anlatımı örtüyor mu? Konuşma altı kısma 4,5 dB'ye indi; telefonda ve TV'de dinlenmeli.
- Ayrıca:
  - D05–D06 (4:16–4:31): "müzik yap" motifi ve paian. Rüya duygusu var mı?
  - B03 (1:01): İskit dörtnalı 2,3 sn. Kısa mı, yeterli mi?
  - Bitiş kuyruğu (12:15–12:35): bitiş ekranı öğeleriyle çakışan bir vurgu yok.
