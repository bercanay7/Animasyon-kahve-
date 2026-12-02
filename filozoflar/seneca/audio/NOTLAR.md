# Seneca: müzik ve efekt notları

Tamamen sentez: numpy, örnek ses yok, indirme yok, ücretli üretim yok, telifli müzik yok. Motor `filozoflar/sokrates/audio/score.py`'den alındı: KS teli, tahta gövde, dron, tef, yankı, spektral kısma, sınırlayıcı. `dsp_shim.py` de oradan geliyor, çünkü kapta scipy yok. Beste bölümleri (`a_kanca` … `h_goruntu`) ve efektler bu film için yazıldı. Her vuruş bir cümleye (`S('C06')`) ya da kelimeye (`W('C06','mektup')`) bağlı. `timeline.js` değişirse yeniden çalıştırmak yeter.

## Üretim
```
python3 audio/score.py               # music.wav + motifler.txt + music_pk.json
STEM=ton python3 audio/score.py      # music_ton.wav: yalnız tonlu müzik, music.wav ile aynı ölçek (telefon denetimi)
STEM=efekt python3 audio/score.py    # efekt.wav: yalnız efektler
python3 audio/mix_ffmpeg.py          # mix.wav: anlatım + müzik (13 LU altı) + efekt (16 LU altı), -14 LUFS, TP -1,5
python3 audio/olcum.py > audio/olcum.txt
```
- Her adım 40–55 sn sürer.
- `music.wav` yeniden üretilirse `music_ton.wav` da yeniden üretilmeli.
- wav dosyaları `.gitignore`'da; `__pycache__` silinebilir.

## Ses dünyası
- **Çalgılar:** kithara (KS teli + tahta gövde), alçak yaylı dron (Re2–La2; telefon için bir ve iki oktav üstte katman), tef. Tef **yalnız askerlerde** çalar: A03, F04–F05.
- **Neron'un tonu:** soğuk, titreşimsiz sinüs, Mi♭6. İki sinüs 0,7 Hz vuruşla çalar. Yay, nefes ve vibrato yok.
- **Kullanılmayanlar:** koro, org, çan, timpani, zafer finali, aulos. Aulos Sokrates'in yas sesiydi; burada yas yok.
- **Ses kümesi:** Re merkezli, bugünkü Dor dizisi (Re Mi Fa Sol La Si Do). Neron'un Mi♭'i dizinin dışında, Re'nin yarım ses üstünde.
- **Servet (D01–D02):** Sol–Re–Si ostinatosu, yani Dor'un parlak IV'ü. "Hangi felsefeyle"de keser.

## Motifler (`motifler.txt` her çalışı saniyesiyle listeler)
| Motif | Notalar | Nerede |
|---|---|---|
| **TABLET** (yazan el) | Re4 Fa4 Mi4 Sol4 La4, sıcak alçak tel, yukarı açık | **A07** "kalemine" 0:42.9 · **C01** "yazıyor" 1:48.5 · C02 "ayna": aynada ters (Re5 Si4 Do5 La4 Sol4, tiz) · **C06** "mektup" 2:15.7: Re Fa **Mi♭** Re, Neron'un notasına bükülür ve kapanır · **E09** "yazıyor" 4:24.8: yavaş ve sıcak, Paulina pedinin üstünde · **F12** "yazdırıyor" 6:07.7: iki kâtip, iki ses, çok hafif · **H04** "yazan" 7:51.7: La'ya varmaz (yarım) · kuyrukta 8:30.1 son kez tam ve açık (Marcus'un kendine yazdığı notlara köprü) |
| **NERON** (soğuk ton) | Mi♭6 | A01 "Neron", A03 "öğrenci", A08 "Neron'u", B06 "tahta", C03 "hakemi benim", C06–C07 mektup, E04–E06 cevap ve sarılma, E10 zehir, F07 "hocasını", F13 "Paulina ölmeyecek" (çok ince) |
| **GÖRÜNTÜ** | Re3+La3 açık beşli; soruysa üstte askıda Mi5 | A05 "görüntüsü"; **A06 ↔ H03** "hangi görüntü": soru açık kalır; kuyrukta beşli, Mi5 sonra tek başına |
| **Sokrates'in teli** | Mi4, tek koparma | **F16** "Sokrates'in içtiği zehir" 6:35.7. Seri dikişi: Sokrates bölümünün tek teli |
| **Marcus'un ışığı** | La4 Mi5 yüksek ped | C04 "Marcus" ↔ H08 "Marcus" (üstüne Si5 eklenir) |
| Küçük figürler | | D03 "aynı beş yüz masa": aynı nota beş kez · D08 "aksayarak": uzun-kısa topal çizgi · E05 sarılma ve öpme: tiz Fa5 ve La5, bilerek hafif ekşi (sahte tatlılık) · E08–E09 Paulina'nın soluğu: Re-Fa-La pedi nefes gibi kabarıp iner |

## Bölüm haritası
- **A Kanca (0:00–0:52):**
  - Dron ve ilk karede tek tel; "Neron"da soğuk ton.
  - A02 kır evi: seyrek, sıcak teller.
  - **A03:** tefte ağır yürüyüş (0,62 sn adım) ve dronda Mi♭3 sürtünmesi; "öğrenci"de soğuk ton.
  - A04 "Vermiyorlar"da alçak tel; A05–A06 GÖRÜNTÜ; A07 TABLET.
- **B Hoca (0:52–1:46):**
  - Ada: geniş ve seyrek; efekt izinde dalga.
  - B03 geri çağrı: saray ostinatosu.
  - B06 "ölüyor"da Re2; "tahta"da soğuk ton. B07 cenaze: yavaş akor. B09'da iki kişi, iki tel.
- **C Ayna (1:46–2:26):**
  - TABLET, ardından aynada ters TABLET; C03'te soğuk ton; C04'te Marcus ışığı.
  - **C05:** yalnız alçak dron ve "öldürtüyor"da boğuk Re2; efekt izinde rüzgâr.
  - C06: soğuk ton ve bükülen TABLET. C07: dronda Mi♭3.
- **D Servet (2:26–3:29):** Sol renginde ostinato; "hangi felsefeyle"de keser; beş yüz masa; D04'te kalem bekler (uzun Fa4). D05–D08: savunmanın sade tek çizgisi.
- **E Gitmek (3:29–4:48):**
  - E02 "ölüyor"da Re2; "kapanmaya"da Fa2 gölgesi. E03 rica çizgisi yükselir.
  - E04–E06: soğuk ton, sahte tatlı üçlü.
  - E08–E09: Paulina pedi ve yavaş TABLET. E10: zehirde soğuk ton; meyve ve derede iki tel.
- **F Son gece (4:48–6:59):**
  - F02 komplo: Mi♭2 gölgesi.
  - **F04–F05:** subay ve yüzbaşıda tef adımları; "ölecek"te tek tok vuruş.
  - F06: sabit nabız (sarsılmıyor). F08: kısa sıcak ped.
  - **F10–F18 neredeyse sessizlik:** yalnız "iplik" (çok ince La4–Re5 + Re3), F12'de kâtiplerin fısıltı gibi TABLET'i, F16'da Sokrates'in teli.
  - F18 "ölüyor"da iplik söner; "cesedi"de daha da ince bir iplik başlar. **Bıçak sesi, yara sesi yok.**
  - F19 "Bence": dron döner, "faturası"nda Re2.
- **G Paulina (6:59–7:33):** söylentide huzursuz Fa–Mi fısıltı ostinatosu; "halk"ta durur. G03 solgunluk: tiz, soluk ped ve inen dört nota.
- **H Görüntü (7:33–8:40):**
  - H01 Tacitus: TABLET değil, tek teller (başka el). H02 "yok"ta Re3.
  - H03 GÖRÜNTÜ sorusu (A06'nın aynası). H04 yarım TABLET ve "buharın"da ışık. H05 raf: hafif ostinato; H06 "rafta"da keser.
  - **H07 temiz:** nota yok; yalnız alçak dron. Ayrıca `master_gain` müziği -12 dB'ye indirir.
  - H08 hafifçe açılır: Re-La-Mi, Marcus'ta Si5. Zafer yok.
  - **Kuyruk (8:22–8:40, bitiş ekranı):** yavaş arpej, son TABLET (8:30), açık beşli (8:32.8), askıda Mi5 (8:34.8). Son 4 sn kapanış.
  - Kuyruk film sonuna (520,8 sn) kadar sürüyor; bitiş ekranı ~18 sn. Brief "6–8 sn kuyruk" diyordu, ama timeline'ın kendisi H08'den sonra 18,5 sn bırakıyor; o yüzden müzik sonuna kadar uzatıldı.

## Efektler (`efekt.wav`, ayrı ve hafif; miks kazancı -21,3 dB)
| Ne | Nerede |
|---|---|
| asker adımları (iki akış) + meşale çıtırtısı | A03 (0:20.6–0:27) |
| kalem bal mumunda (boğuk kazıma, 900–4500 Hz) | A07 "kalemine", C01 "yazıyor", C06 "mektup" (2,2 sn), E09 "yazıyor", F12 "yazdırıyor" (iki kâtip), H04 "yazan" |
| dalgalar | B01 → B03 başı (0:51.5–1:09) |
| kalabalık fısıltısı | B08 (yaşlılar), G01 → G02 "halk" (söylenti) |
| rüzgâr (fener sahnesi) | C05; yalnız rüzgâr, fener ya da gemi sesi yok |
| kapı açılır + subay adımları | F04 (5:03.4); F05 başında yüzbaşının üç adımı |
| buhar | F10'dan çok ince; F17'den hafif; F18 "buharına"da kabarır. Ayrıca H04 "buharın"da kısa |
| su damlaları | F10–F16 çok seyrek (~5 sn); F17–F18 ~1,7 sn'de bir |
| **sesi olmayanlar** | F10 bıçak ve damar; kâse (F17 "içiyor"); yakma (F18 "yakılıyor") |

## Ölçümler (son üretim; ayrıntı `olcum.txt`)
- **mix.wav:** -14,2 LUFS entegre, gerçek tepe -1,5 dBTP (≤ -1), LRA 4,4 LU; 48 kHz stereo, 520,82 sn.
- **Kazançlar:** müzik -22,8 dB (anlatımın 13 LU altı), efekt -21,3 dB (16 LU altı).
- **music.wav düzey eğrisi:** tam bant medyan -18,1 dBFS, -60 dB üstü 519/520 sn. Bölüm medyanları (dBFS):

| Bölüm | Medyan | -60 dB üstü (sn) |
|---|---|---|
| A | -17,1 | 52/52 |
| B | -17,9 | 54/54 |
| C | -16,9 | 40/40 |
| D | -18,2 | 63/63 |
| E | -17,7 | 79/79 |
| F | -21,3 | 130/131 |
| G | -18,3 | 34/34 |
| H | -16,9 | 67/67 |

  - F10–F18 ölüm gecesi: -32,8 dBFS, yani müziğin geri kalanından ~15 dB alçak ama var (58/59 sn -60 üstü).
  - H07: -40,7 dBFS.
- **Telefon bandı:**
  - Tonlu müzik konuşmada anlatımın medyan 20,4 dB altında; en kötü %10'luk dilimde 27,7 dB altında.
  - Duyulduğu saniye 405/520 (%78). Bilerek kısılan ~65 sn dışında %89.
  - 5 sn'yi aşan tonsuz aralıklar 5 tane, hepsi bilerek: dördü F10–F18'de, biri H07.
- **Kısma:**
  - Motorun spektral kısması konuşmada 300–3800 Hz'de 4,5 dB, alçak bantta 2,5 dB.
  - Önemli cümlelerde daha derin: A06, F10, H03 ×1,3; H07 ×1,6, üstüne master -12 dB.
  - Saniye RMS'inde konuşma ile aralar arasındaki fark küçük çıkıyor (300 Hz üstünde 0,7 dB). Sebebi şu: anlatım neredeyse kesintisiz, ≤ 1 sn'lik boşluklarda müzik kabarmıyor (`binary_closing`), konuşmasız 45 saniyenin çoğu da besteyle zaten sakin kuyruk.

## Kulakla dinlenecekler
1. **F10–F18 (5:52–6:51):**
   - İplik ve buhar telefonda neredeyse hiç duyulmuyor; bu bilerek.
   - Kulaklıkta "müzik bitti, ses koptu" mu, yoksa "oda sustu" mu okunuyor?
   - F16'daki Mi4 teli Sokrates'i çağırıyor mu, yoksa rastgele bir nota mı?
   - Buhar tıslaması yılan ya da radyo paraziti gibi duyuluyor mu?
2. **Neron'un tonu (Mi♭6, ilk kez 0:09):** soğuk mu, yoksa kulak çınlaması ya da test sinyali gibi mi? TV hoparlöründe rahatsız ediyor mu? En uzunu E04–E06 (3:46–3:59).
3. **A03 (0:21–0:27):** tef yürüyüşü ve adımlar anlatımın altında kalıyor mu? Gerçek tepe efekt izinde -22,6 dB.
4. **C06 (2:15.7):** TABLET'in Mi♭'e bükülmesi duyuluyor mu? Yanlış nota gibi değil, bilerek gibi mi?
5. **E05 (3:56):** sahte tatlı üçlü (detune 9–12 sent) ekşi mi, yoksa yalnız akortsuz mu?
6. **H07 (8:04–8:09):** soru temiz mi? H08 başındaki Re-La-Mi akoru zamanında mı geliyor?
7. **Kuyruk (8:22–8:40):** bitiş ekranı öğeleriyle çakışan bir vurgu var mı? Son TABLET ve beşli kapanış zafer gibi okunmamalı.
- Ayrıca:
  - B01 dalgaları gürültü gibi mi, deniz gibi mi?
  - D01 servet ostinatosu anlatımı kalabalıklaştırıyor mu?
  - Kalem kazıması (A07, C01) duyuluyor mu? Miks tepesi -27 dB.
