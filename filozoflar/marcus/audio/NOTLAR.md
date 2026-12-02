# Marcus Aurelius: müzik ve efekt notları

Tamamen sentez: numpy, örnek ses yok, indirme yok, ücretli üretim yok, telifli müzik yok. Motor Seneca bölümünden aynen alındı (`filozoflar/seneca/audio/score.py`, o da Sokrates'ten): KS teli, tahta gövde, dron, yankı, spektral kısma, sınırlayıcı. `dsp_shim.py` de oradan, çünkü kapta scipy yok. Beste bölümleri (`a_kanca` … `g_defter`) ve efektler bu film için yazıldı. Her vuruş bir cümleye (`S('E04')`) ya da kelimeye (`W('E04','bedeli')`) bağlı; sabit saniye yok. `W()` artık `'marcus|markus'` gibi seçenek alır: seslendirme gelince kelime yazımı değişirse çapa düşmesin diye.

**Durum (2 Aralık):** `timeline.js` GEÇİCİ (senaryo rev5, seslendirmesiz). Bütün çapalar rev5'e göre: D08 yok (ÖDÜL D07 "affetmeyi"), E08 iki anlatıyı birleştiriyor ("yakıldı"), E09–E13 kaydı, G09–G11 yeni metin. Seslendirme gelince `vo/vo.wav` ve yeni `timeline.js` ile aşağıdaki dört komutu yeniden çalıştırmak yeter. `KELİME BULUNAMADI` satırı çıkarsa o çapa cümle başına düşmüştür: düzeltilmeli.

## Üretim
```
python3 audio/score.py               # music.wav + motifler.txt + music_pk.json
STEM=ton python3 audio/score.py      # music_ton.wav: yalnız tonlu müzik, music.wav ile aynı ölçek (telefon denetimi)
STEM=efekt python3 audio/score.py    # efekt.wav: yalnız efektler
python3 audio/mix_ffmpeg.py          # vo varsa mix.wav: anlatım + müzik (13 LU altı) + efekt (16 LU altı), -14 LUFS, TP -1,5
                                     # vo yoksa mix_onizleme.wav: müzik + efekt, -14 LUFS (yalnız dinleme; müzik ~13 dB yüksek)
python3 audio/olcum.py > audio/olcum.txt
```
- Her adım 40–60 sn. `music.wav` yeniden üretilirse `music_ton.wav` da yeniden üretilmeli (ölçeği `music_pk.json`'dan alır).
- `olcum.py` vo yoksa **tahmin kipinde** çalışır: anlatımın telefon bandı saniye düzeyi "müzik LUFS + 13 − 2" sabiti sayılır. Seneca'da aynı motor ve aynı düzeyler gerçek anlatımla −20,4 dB verdi; buradaki −23,1 tahmini muhtemelen kötümser. Gerçek sayı vo gelince.
- wav dosyaları `.gitignore`'da; `__pycache__` silinebilir.

## Ses dünyası
- **Tuna kışı ve çadır.** Alçak yaylı dron (Re2–La2; telefon için bir ve iki oktav üstte katman), seyrek kithara teli, **kandil**: küçük sıcak ped (Re4–La4, altta Fa4 gölgesi), alev gibi nefes alır. Kış: titreşimsiz, çok ince La5–Mi6 pedi (C05–C07 ordugâh, F06–F08 ölüm döşeği).
- **Kullanılmayanlar:** koro, org, çan, timpani, tef, zafer finali. Tef Seneca'da askerlerin sesiydi; burada ordu yalnız efekt izinde uzak adım ve at.
- **Ses kümesi:** Re merkezli Dor (Re Mi Fa Sol La Si Do), Seneca ile aynı: seri tek odada sürüyor. Atina (F01–F02) Si'li parlak ostinato; Cassius'un Doğu'su (D02–D03) kuru La–Si♭ sürtünmesi.
- **Tarihçi Dio:** DEFTER değil, başka el: La3+Mi4 tek koparış (C06, D05, E07, F11). Seneca'da Tacitus'un tek telleri neyse o.

## Motifler (`motifler.txt` her çalışı saniyesiyle listeler; aşağıdaki saniyeler geçici timeline'a göre)
| Motif | Notalar | Nerede |
|---|---|---|
| **DEFTER** (kendine yazan el) | Re4 Fa4 Mi4 **Do4 Re4**: Seneca'nın TABLET'i (Re Fa Mi Sol La, yukarı açık) ile aynı başlar, Do'ya inip Re'ye döner: kendine dönen çizgi | **A01** "yazıyor" 0:05.9 · **A02** "Sakın"da Re Fa Mi, kalem "Sezarlaşma"da durur, "boyaya"da Do Re ile satır biter · **B04** "unutmuyor" yavaş · **C08** "sonunda" → "Granua"ya sığar · **C15** "öperken" → "öleceksin"e sığar, bir oktav altta Re Fa Mi gölgesi (Epiktetos'tan kopya: iki rulo) · **E13** "sayfa" → "dön"de Re'ye döner · F10 "Sezarlaşma": Re Fa Mi soluk (babanın satırı) · G01 "defter": Re Fa (soru) · **G08** "oyalanma" → "okumayacaksın": Re Fa Mi **Do'da kalır** · G09 "bize": dağılır (Re5 Fa5 Mi5 Do5 Re4, notalar stereoda saçılır: kartlara koparılan cümleler) · G10 "defteri": Re Fa Mi · **G11 sonrası** ve kuyrukta: Re Fa Mi, Mi'de askıda |
| **MÜHÜR** (okunmayan mektuplar) | La2–Mi3 boğuk, kısa beşli + üstte Re4 asılı (sus4); çözülmesi gereken Do#4 hiç gelmez | **A03** "mektuplarını" → A04 sonu · **E05** "yazılar" · **E08** "mühürleri" · **E09** "okunmadan" · **G10** "mektupları" (G10 "aynı"da MÜHÜR'ün asılı Re4'ü ile DEFTER'in evi Re4 tek telde buluşur: "aynı işti") |
| **ÖDÜL** | Fa4 → Re5 açık sıcak altılı, Do5'e yaslanır, altında Fa–La–Re pedi | D07 "ödülünü": yalnız Fa4 (askıda) · **D07 "affetmeyi"** 4:52.8 açık · **E04 "bedeli"** 5:19.6: Fa4 → Re5 başlar, 0,2 sn'de kesilir, Do5 gelmez · E10 "öldürülmesin": Fa4 + La4 (ödülden kalan, küçük bir üçlü) |
| **DOĞAN GÜNEŞ** | La3 Re4 Mi4 La4 yükselen (tel + ince yay) | tohum (La3 Re4): **C16 "Commodus"**, **F05 "Commodus"** · **F08 "doğan"** 7:53.5 tam; altında dron Re2'den La1'e batar ("batıyorum"a kadar) · "batıyorum"dan sonra **0,45 sn tam sessizlik** (ölçüldü) · F09 "Commodus'tu": güneşin tepe notası La4 ince ve soğuk |
| **ALTIN → PAS** | La5 Mi6 | F11 "altından" 8:25.6 parlak teller + parlak ped · "pas" 8:28.7: ped ±38 sent detune, alçak geçirgenle kararır, bir oktav altta mat katman · "iniyor": La3 Fa3 Re3 iner |
| SORU | Re3+La3 beşli, askıda Mi5 | A06 "nasıl" (bize nasıl geldi?) |
| Küçük figürler | | A01 ilk karede tek tel · C10 örümcek: üç kuru tiz tel · C11 avlar büyüdükçe nota iner (sinek La4 → Sarmatlar La3) · C16 çocuklar: inen dört nota, her biri daha hafif · F03–F04 "sekiz": dört küçük La4 · F04 tek gülümseme: Fa4 La4 · F10 "Herkül": gösterişli, hafif akortsuz boş akor |

## Bölüm haritası (geçici timeline)
- **A Kanca (0:00–0:46):** dron + kandil + çok ince kış; DEFTER (A01), kalem duruşu (A02); A03 MÜHÜR A04 sonuna kadar askıda; A05 kurye "ben" tek tel; A06 SORU.
- **B Çocuk (0:46–1:44):** seyrek sıcak teller; B02 post: sıcak ped; B03 Epiktetos'un notları: Re Mi Fa; **B04 DEFTER yavaş** (teşekkür listesi); B05 "korkuyor": Fa2 gölgesi; B06 taht akoru, "çocuk"ta tiz tek tel.
- **C Ordugâh (1:44–3:55):** salgın: Fa2 gölgesi ve araba tekeri gibi ağır Re3; hazine "boş": boğuk tel; C05 Tuna kışı; C06 Dio; C07 sabırlı ostinato; **C08 DEFTER**; örümcek; C13 ağır beşli nabız (ordu); **C15 DEFTER + gölge**; C16 GÜNEŞ tohumu.
- **D İhanet (3:55–4:55):** D02–D03 Doğu kampı (La–Si♭); "ölmüş"te Re2; D05 konuşma: seyrek; **D07 ÖDÜL açık**.
- **E Bedel (4:55–6:59):**
  - **E02–E03 sessizliğe yakın:** yalnız ince Re2 dron (+ Mi♭2 gölgesi); "gömülmesini"de yavaş Re–Fa–La akoru. **Şiddet sesi yok.**
  - E04 "Bence": tek tel; **"bedeli"nde ÖDÜL kesilir**; "bilmemek"te Re2; kandil.
  - E05–E09 MÜHÜR (üç kez vurulur, hiç çözülmez); E07 "nefret"te Mi♭3 gölgesi.
  - E10 karısı: Fa–La–Re; "öldürülmesin"de ödülden kalan üçlü; E12 "nankör" Mi3; **E13 DEFTER "kendine dön"**.
- **F Güneş (6:59–8:32):** Atina ostinatosu (Si); F02 "Aristoteles'in" B4 (sonraki bölüme iz); "sekiz"; gülümseme; F05 GÜNEŞ tohumu; F06–F07 kış + kandil; **F08 DOĞAN GÜNEŞ + batan dron + yarım saniye sessizlik**; F10 Herkül; **F11 ALTIN → PAS**.
- **G Defter (8:32–10:11):** G01 DEFTER soru; G03 "yine sessizlik": yalnız alçak dron (bilerek); G04 Bizans: kandil, kırılgan teller; G06 pres "basılıyor"ta Re2; **G08 DEFTER yarım**; G09 DEFTER dağılır; G10 MÜHÜR + DEFTER Re4'te buluşur.
  - **G11 son soru temiz:** nota yok, yalnız alçak dron; ayrıca `master_gain` müziği -12 dB'ye indirir (miks düzeyi -35…-39 dBFS). Soru bitince DEFTER yarım: Re Fa Mi, Mi'de askıda.
  - **G12 + kuyruk (10:11–10:32, bitiş ekranı ~20,6 sn):** kandil, dron, yavaş Re–La–Mi ostinato; son DEFTER yine Re Fa Mi (askıda, kendine dönmez: hüküm açık); tiz Mi5; son 4 sn kapanış. Zafer yok, kuyruk filmin sonuna kadar.

## Efektler (`efekt.wav`, ayrı ve hafif; miks kazancı `mix_ffmpeg.py`'de, anlatımın 16 LU altı)
| Ne | Nerede |
|---|---|
| kandil cızırtısı (çok seyrek, çok küçük) | çadır, Dio ve Bizans masası planları: A01–A02, A05, C06, C12, C15, D01, E01, E04, E10, E13, F06–F08, G01, G04–G05, G08, G10–G11, kuyruk |
| ırmak (akış + seyrek şıpırtı) | A01–A03 (kapı aralığında akşam ırmağı), C03, C05, C08 "ırmağının"–C09, C14, F05 |
| çadır kanadı rüzgârla şişer | **A03 "ihanet"**; D01, E01 (haberci) daha hafif |
| mangal: kor ve alev (çatırtı ölçülü) | A03 "okumadan" kor → "yok" alev → A04 sonu; E06 "okumuyor" kor → "yok" alev; E08 "mühürleri" kor → "yakıldı" alev → E09 "bilmiyoruz" kor ve kül; G10 "mektupları" kısa kor |
| kış rüzgârı | C05–C06, F06–F07, kuyrukta çok hafif |
| at adımları | C13 (ordunun başında), C14 "bırakmıyor", F05; D03 haberci atlı (uzak) |
| uzak ordu adımları | C13, F05 |
| toz ve rüzgâr | **E02 "bitirmiş"**: Cassius'un ölümünün tek sesi |
| sandık | E05 açılır; E08 "kaldırdı" kapanır |
| kalabalık "sekiz" uğultusu | F03 (üç "sekiz"de kabarır) – F04 |
| kalem (kamış kalem papirüste) | DEFTER planları: A01, A02 (iki parça: duruş arada), B04, C08, C15, E13, G08; Dio C06, D05, E07; E10 senato mektubu; E12 "nankör"ün altı çizilir; G04 Bizans mektubu |
| papirüs / sayfa | A05 "okuyan" (sarılır), A06 "Kendime" (bugünkü kitap), B03 (rulo açılır), G05, G08 "acele", G09 "okuyoruz" |
| baskı presi | G06 "basılıyor" (tahta vida gıcırtısı + basma tokluğu) |
| **sesi olmayanlar** | yüzbaşının saldırısı, subayın "işini bitirmesi", kesik baş (E02–E03); Marcus'un ölümü; kitap yakma (demet yalnız korda) |

## Ölçümler (son üretim, geçici timeline, vo yok; ayrıntı `olcum.txt`)
- **music.wav düzey eğrisi:** tam bant medyan **-18,1 dBFS**, **-60 dB üstü 632/632 sn** (-40 üstü 630). 300 Hz üstü medyan -26,9. Seneca ile aynı düzey (-18,1 / -27,3).

| Bölüm | Medyan (dBFS) | 300 Hz üstü | -60 dB üstü (sn) |
|---|---|---|---|
| A Kanca | -17,2 | -25,4 | 46/46 |
| B Çocuk | -18,2 | -26,9 | 58/58 |
| C Ordugâh | -17,4 | -26,5 | 131/131 |
| D İhanet | -18,0 | -27,9 | 60/60 |
| E Bedel | -17,8 | -27,2 | 124/124 |
| F Güneş | -19,0 | -27,7 | 93/93 |
| G Defter | -19,3 | -27,4 | 99/99 |
| kuyruk | -14,8 | -20,9 | 21/21 |

- **Bilerek sessizlikler:** E02–E03 -26,1 dBFS (yalnız ince dron, ama var); F08 sonrası 0,45 sn -60 dB altı; G11 -39 dBFS (miks önizlemesinde -35…-39).
- **En sessiz 10 sn aralıklar:** 5:02–5:12 (-26,2), 5:12–5:22 (-23,4), 7:18–7:28 (-21,1), 8:39–8:49 (-21,2), 9:53–10:03 (-34,5: G11).
- **Telefon bandı (TAHMİN):** tonlu müzik konuşmada anlatımın medyan 23,1 dB altında (en kötü %10: 26,5); duyulduğu saniye 449/632 (%71). 5 sn'yi aşan tonsuz aralıklar 4: üçü bilerek (E02–E03, G03, G11), biri sınırda: F02 7:10–7:15 (Atina ostinatosu konuşmada inceliyor). Vo gelince gerçek değer ölçülecek; Seneca'daki %78'in altında kalırsa F02 ve E04 sonu ilk bakılacak yerler.
- **mix_onizleme.wav:** -14,0 LUFS, gerçek tepe -1,5 dBTP, LRA 5,3 LU. efekt.wav tepe -1 dBFS (kendi ölçeğinde; mikste 16 LU altına iner), -60 dB üstü 316/632 sn (kandil ve ırmak yatağı).
- **Kısma:** motorun spektral kısması konuşmada 300–3800 Hz'de 4,5 dB. Daha derin cümleler (`PRIORITY`): A01, A05, A06, D07 ×1,2; E04, F08 ×1,3; G08, G10, G12 ×1,2; G11 ×1,6 + master -12 dB. Saniye RMS'inde konuşma ile aralar farkı ~0 dB: anlatım neredeyse kesintisiz ve ≤ 1 sn'lik aralarda müzik kabarmıyor (Seneca'daki gibi).

## Kulakla dinlenecekler
1. **DEFTER ↔ TABLET:** A01 (0:05.9) Seneca'nın kuyruğundaki TABLET'in cevabı gibi duyuluyor mu? Do'ya iniş "kendine dönüş" mü, yoksa yalnız "kapanış" mı?
2. **A02 kalem duruşu (0:09–0:12):** Re Fa Mi'den sonraki duruş "Sezarlaşma"da kalemin durduğunu taşıyor mu?
3. **MÜHÜR (0:20, 5:34, 6:03, 6:11, 9:45):** sönük ve kapalı mı, yoksa çamurlu mu? Telefonda Re4 askısı duyuluyor mu?
4. **E02–E03 (4:59–5:18):** "sessizliğe yakın" mı, "müzik koptu" mu? Toz/rüzgâr şiddet sesi gibi okunuyor mu (okunmamalı)?
5. **E04 "bedeli" (5:19.6):** ÖDÜL'ün Re5'te kesilmesi bilerek mi duyuluyor, yoksa bozuk nota mı? D07'deki açık hâlini hatırlatıyor mu?
6. **F08–F09 (7:53–8:02):** batan dron ile yükselen çizgi aynı anda net mi? Yarım saniye sessizlik kesik/hata gibi mi, nefes gibi mi?
7. **F11 "pas" (8:28.7):** detune "matlaşma" mı, akortsuz/arızalı mı? Altın kısmı çan gibi okunmamalı.
8. **G11 (9:53–10:01):** soru temiz mi? Soru bitince gelen yarım DEFTER bitiş ekranıyla çakışıyor mu?
9. **Kuyruk (10:11–10:32):** askıda biten Re Fa Mi "hüküm açık" mı, "eksik" mi? Zafer gibi okunmamalı.
- Ayrıca: ırmak gürültü gibi mi? Kandil cızırtısı fark ediliyor mu (çok hafif olmalı)? C13 at adımları ve uzak ordu anlatımı kalabalıklaştırıyor mu? F03 "sekiz" uğultusu sözsüz kalabalık gibi mi?
