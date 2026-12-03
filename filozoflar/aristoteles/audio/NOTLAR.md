# Aristoteles: müzik ve efekt notları

Müzik ve efektlerin hepsi numpy'de sentezlendi. Örnek ses, indirme, ücretli üretim ve telifli müzik yok.

Motor `sokrates/audio/score.py`'den alındı: KS teli ve tahta gövde, aulos, dron ve telefon katmanları, tef, yankı, spektral kısma, sınırlayıcı. Bu film için yazılanlar:
- beste bölümleri (`a_kanca`, `b_okul`, `c_dost`, `d_kacis`, `e_vasiyet`, `g_ayna`);
- motif yardımcıları;
- efektler: adım, deniz, kürek, çekiç, keski, stylus, kandil.

Her vuruş bir cümleye (`S('D05')`) ya da kelimeye (`W('D05','bırakıyor')`) bağlı. `timeline.js` değişirse betikleri yeniden çalıştırmak yeter. Son çalıştırmada eksik kelime yoktu.

## Üretim
```
python3 audio/score.py               # muzik.wav + motifler.txt + muzik_pk.json
STEM=ton python3 audio/score.py      # muzik_ton.wav: yalnız tonlu müzik, aynı ölçek (telefon denetimi)
STEM=efekt python3 audio/score.py    # efekt.wav
python3 audio/mix_ffmpeg.py          # mix.wav: anlatım + müzik (anlatımın 13 LU altı) + efekt (16 LU altı), -14 LUFS, TP -1,5
python3 audio/olcum.py > audio/olcum.txt
```
- Her adım 30–50 sn sürer.
- `muzik.wav` yeniden üretilince `muzik_ton.wav` da yeniden üretilmeli.
- Wav'lar `audio/.gitignore`'da, depoya girmez.

## Ses dünyası
- **Sokrates bölümüyle aynı aile:**
  - kithara/lir (KS teli + tahta gövde);
  - aulos, yalnız yas için: Hermias'ın ölümü ve suçlayanların "ilahi"si;
  - alçak dron ve telefon için bir ve iki oktav üstü katmanları;
  - çok seyrek tef.
- **Kullanılmayanlar:** koro, org, yaylı ve çan.
- **Ses kümesi:** yalnız beyaz tuşlar.
- **Merkezler:**
  - **La: Aristoteles.** Akademi'den gelen adam, Lykeion, yol. Sokrates bölümünde Akademi de La'daydı.
  - **Mi: Sokrates.** Kalan adam, suçlama, mahkeme. Antik Dor dizisi, yani bugünkü Frig rengi. Fa sürtünmesi çelişki ve suçlama anlarında gelir.
  - **Re: Hermias.** Ege kıyısının sıcaklığı.

## Motifler (`motifler.txt` her çalışı saniyesiyle listeler)
| Motif | Notalar | Nerede |
|---|---|---|
| **PERİPATOS** (Aristoteles'in kendi motifi) | La Mi Re Do Si Do La: beşliyle çıkar, adım adım iner ve başa döner. Ders yolunda yürüyüp geri dönmek (ἀνακάμπτοντα). Mi'ye taşınınca Sokrates'in Frig rengine döner: bağ var, kopya yok | A05 "bakıyorum", B03 "Peripatos", C12 "döndü ve okulunu kurdu", **D05 "bırakıyor"** (iki ses; en güçlü hâli), E06 "azat"ta La'ya döner |
| **PERİPATOS/3** (giden: ilk üç nota, dönüş yok) | La Mi Re | A04 "gitti" (sağa gider), B05 "okul olacak", D06 sonu, G03 "gitti" |
| **YARIM** | PERİPATOS Do'da kalır, La gelmez | **E12 "anlatacağız"**: *Politika* yarım biter. Ardından E13'te sessizlik |
| **Eksik La** | La4 + açık akor | **E14 "sayfa"**: "vasiyet, yazılmamış o sayfa". Motifin eksik notası vasiyetle tamamlanır |
| **ARETA** (Erdem ilahisi) | La Si Do · Si Do Re · Do Re Mi: dağ yolunda üç basamak ("çok emek çektiren av"). Doruk Mi5'te açık kalır, La'ya inmez: yücelik var ama ölçülü | B09 "şiir" (ilk üç nota, ön sezgi); C07 "erdemin"; C08 alıntının altında ve ardından; **C09 "kahramanların"** strum; E10 "erdemin kahramanı" (hatıra); C11 "ilahi"de aulosla Mi'de (Mi Fa Sol: suçlayanların gözüyle renk bozulur) |
| **MÜZİK YAP** (Sokrates bölümünden alıntı) | Mi La Sol Fa Mi | D02 "kaçabilirdi"de ilk üç nota (alçak); **G05 "başa dönüyor"**: serinin ilk motifi; kuyrukta bir kez daha |
| **YERİNDE** (Sokrates bölümünden) | Mi3 Si3 Mi4 açık beşli | "kaldı" sözleri: A04 "kalmıştı", D02 "kaldı", G02 "Kaldı." |
| **PLATON** (Sokrates bölümünden) | Mi→La | G02 "Platon yazdı". C02 "Platon ölünce"de yalnız Mi çalar, La gelmez |
| **İKİ YOL** | Mi solda (kalan), La sağda (giden) | D03 "iki yol"; G04 "hatırlasınlar"da ikisi birlikte, çözülmez; kuyrukta son kez |

## Bölüm haritası (duygu eğrisiyle)
Bölüm ortalamaları müzik izinin RMS'idir (dBFS). Bunlar konuşma altındaki kısma uygulanmış değerlerdir.

- **A kanca (0–36), merak, ortalama -20:**
  - La dronu. İlk karede tek tel (rulo açılır). "vasiyet" ve "azat"ta yüksek teller, "Politika"da Fa: çelişki.
  - A02'de Sokrates anılınca Mi dronu ve tek tel. "saygısızlık"ta tok.
  - "ikinci kez"de aynı tel iki kez.
  - "kalmıştı"da YERİNDE. "gitti"de PERİPATOS/3 sağa gider. A05'te motif tam ve yumuşak.
- **B okul (37–98):**
  - **Ulak:** koşu adımları (efekt), hafif tef nabzı. "öldü"de tok ve kalabalık dalgalanır.
  - **Lykeion, sakin ve aydınlık (-21/-22):** La dronu ve yüksek ışık. Akademi ostinatosunun akrabası olan lir arpeji yürüyüş temposunda. "Peripatos"ta motif.
  - **Roma sıçraması (B05):** Do–Sol ışığı ve Fa majör renkli strum.
  - **B06–B09:** Mi + Fa, 1,6 sn'de bir tok (savaş hazırlığı). "suçluyor"da en tok vuruş ve stylus. "şiir"de ARETA'nın ilk üç notası.
  - **B10:** soru askıda kalır (Si4). "gençliğine"de inen tiz serpinti, köprü dronu.
- **C dost (100–181):**
  - **Akademi:** La.
  - **Hermias, sıcaklık (-21/-24):** Re dronu. Kürek temposunda iki tel, sıcak strum, "evlendi"de Fa–Do–La–Re.
  - **C06 ölüm:** tok, ardından aulos çığlığı (Mi–Fa).
  - **C07–C09 şiir, yas ve yücelik ama ölçülü (-20):** ARETA'nın üç basamağı. Alıntının altında alçak, nefessiz aulos bordunu (La3). "kahramanların"da altı telli açık strum, "konuyor"da Mi5.
  - **C10 Delfi:** keski efekti.
  - **C11 suçlayanlar:** Frig (Mi + Fa). Aulosla Mi'de bozulmuş ARETA, "söylüyordu"da tok.
  - **C12:** PERİPATOS tam.
- **D kaçış, doruk (182–230):**
  - **D01:** "yazılmış"ta çekiç (tablet çakılır) ve tok.
  - **D02:** Sokrates alıntısı alçakta, "kaldı"da YERİNDE, "içti"de tek tiz tel.
  - **D03:** İKİ YOL.
  - **D04:** tok nabzı her vuruşta hızlanır (1,5 → 0,9 sn). "beklemedi"de kesilir; D05'ten önce bir nefeslik boşluk var (bilerek, aşağıda).
  - **D05 BEDEL (filmin en yüksek bölümü, -16):**
    - Dron La2 Mi3 La3. "bırakıyor"da PERİPATOS iki seste. "ayrılıyor"da açık strum ve tef, kapı kapanır.
    - "Halkis'e gidiyor"da deniz ve kürek (efekt). Müzikte kürek temposunda iki tel.
  - **D06 "ben":** yalnız dron ve kürek. En derin kısma bu cümlede (×1,35). Sonunda PERİPATOS/3 yüksekte.
  - **D07:** "ikinci"de La (giden), "Sokrates'in"de alçak Mi (kalan). Ardından vadiye iner.
- **E vasiyet (230–336):**
  - **E01–E04, Khalkis vadisi, sessiz (-34/-35, bilerek):**
    - yalnız ince ışık (La3 Mi4), seyrek yüksek tel ve uzak deniz;
    - derleyicinin kandili ve kalemi;
    - "kemikleri" ve "iyi davrandı"da sıcak iki nota (Do–Mi).
  - **E05–E06:** ikinci yükseliş. "azat"ta yüksek tel. "satılmasın"da strum. PERİPATOS'un La'sı tam "azat"ta döner, kapı aralanır.
  - **E07 "Hepsini değil":** tok ve Fa, kapı kapanır.
  - **E08–E09 *Politika*, soğuk:** Mi + Fa dronu, tel yok. Yalnız "adildir"de Fa→Mi.
  - **E10:** ARETA hatırası, "köleydi"de Fa.
  - **E12, ikinci doruk (şaşkınlık):** dron La3 Mi4'e çıkar, arpej sıklaşır. PERİPATOS "anlatacağız"da Do'da kalır (YARIM). Kalem orada durur.
  - **E13 sessizlik.**
  - **E14:** dron döner. "sayfa"da eksik La ve açık akor.
- **G ayna (337–386):**
  - **G01 "öldü":** alçak La teli ve ince dron, kandil söner.
  - **G02:** Mi teli, "Kaldı."da YERİNDE, "Platon"da Mi→La.
  - **G03:** "gitti"de PERİPATOS/3, "yaptı"da La.
  - **G04 açık hüküm:** "hatırlasınlar"da Mi ve La birlikte, çözülmez.
  - **G05:** "başa dönüyor"da MÜZİK YAP (serinin ilk motifi), "Sokrates"te tek tel Mi.
  - **Kuyruk (368–386, bitiş ekranı):** MÜZİK YAP Mi4'te; seyrek La arpeji; PERİPATOS/6 (yine Do'da kalır); son İKİ YOL; son 4 sn kapanış.
  - Akor çözülmez: Aristoteles bölümüne değil Sokrates'e, yani serinin başına doğru açık kalır.
  - "ekranda" 367,18 sn'de, bitiş ekranı sınırı (DUR − 20 = 366,19) içinde.

## Bilerek sessizlikler (`score.py` → `sessizlikler()`; altında -58 dB oda tonu)
1. **D04 "beklemedi" → D05:** nabız kesilir. ~204,0 sn'de düşer, ~204,2–204,4 sn tam sessizlik, 204,65 sn'de tam döner. D05 (204,70) bu boşluktan girer. 1 sn'den kısa.
2. **E12 "anlatacağız" → E13 "Kitap yarım bitiyor":** motif Do'da kalır. ~320,6–324,7 sn arasında müzik ve efekt yok. E14 başında 1,2 sn'de döner.
3. **E01–E04 Khalkis vadisi:** sessizlik değil, "neredeyse çekilme". Telefonda iki kısa aralık duyulmuyor (aşağıda).

## Efektler (`efekt.wav`, az ve kelimeye bağlı; miksteki medyanı anlatımın ~26 dB altında)
| Ne | Nerede (plan) |
|---|---|
| ulak koşu adımları (soldan, yaklaşan) | B01 "bir ulak" → "öldü" (P007); "öldü"de kısa kalabalık |
| yürüyüş adımları, çok hafif | B03 "yürüyerek" (P009) |
| rulo/sayfa | B04 "yüz", "anayasasını" (P010); D04 "yazdı" (P032); E06 "satılmasın" (P041); E14 "sayfa" (P049); G03 "yaptı" (P052) |
| stylus (balmumu tablete kazıma) | B08 "suçluyor" (P014); E01 "yazdırıyor"; E04 kâtibin tableti (P039) |
| deniz + kürek (ıskarmoz gıcırtısı) | C02 "ayrıldı" → "Ege" (P018); **D05 "Halkis'e gidiyor" → D07 "ikinci"** (P033–P034); E01 Khalkis kıyısı, uzak |
| ulak adımları, kısa | C06 "haber geldi" (P022) |
| keski (taşa yazıt) | C10 "yazıt" (P026) |
| çekiç (tablet kapıya çakılır) | D01 "yazılmış", iki darbe (P029) |
| kapı | D05 "ayrılıyor" kapanır (P033); E06 "azat" aralanır (P041); E07 "değil" kapanır (P042) |
| tek adım | E05 "hemen" (P040) |
| kandil | E01 sonu → E03 başı (oda; E02 derleyici cümlesi filmden çıktı) |
| kalem (mürekkep) | E08 *Politika* (P043); E12 "ödül" → "anlatacağız"da durur (P047) |
| kandil söner (üfleme) | G01 "öldü" (P050) |
| kâse (D02) | **sesi yok:** Sokrates bölümünde olduğu gibi kâse yere değmez |

## Ölçümler: güncel üretim (E02 çıktı, DUR 374,83 sn; ayrıntı `olcum.txt`)
- **Değişiklik:** E02 cümlesi çıktı (~11,4 sn). Ona bağlı efektler taşındı ya da çıkarıldı:
  - Khalkis denizi S(E03)+1'e kadar sürer;
  - kandil E01 sonu → E03 başı;
  - derleyicinin sayfası ve kalemi çıktı.
  - Müzikte E02'ye bağlı vuruş yoktu. Beste kelimelere bağlı olduğu için kendiliğinden kaydı.
- **Efektler 2 dB açıldı:** artık anlatımın 14 LU altında. `mix_ffmpeg.py` varsayılanı 14 oldu.
- **mix.wav:**
  - -14,2 LUFS entegre, gerçek tepe -1,5 dBTP (≤ -1), LRA 5,6 LU. 48 kHz stereo, 374,83 sn.
  - Müzik -20,6 dB (anlatımın 13 LU altı), efekt -19,3 dB (14 LU altı).
- **muzik.wav düzey eğrisi:**
  - tam bant: medyan -21,3 dBFS; -60 dB üstü 370/374 sn; -40 dB üstü 366 sn;
  - 300 Hz üstü: medyan -25,8 dBFS; -60 dB üstü 372/374 sn;
  - kalan saniyeler E13 sessizliği ve kapanış.
- **Bölüm ortalamaları (dBFS):**
  - Kanca -20, Lykeion -21/-22, Hermias -21/-24, şiir -20;
  - **D05 -16 (en yüksek)**; Khalkis vadisi -33/-34;
  - vasiyet -20/-22; E13 -61; ayna -22/-25; G05 -19.
- **Telefon bandı:**
  - Tonlu müzik medyanı -37,5 dBFS.
  - Konuşmada anlatımın medyan 16,4 dB altında; en kötü %10'luk dilim 24,7 dB altında.
  - **Duyulduğu saniye: 338/374 (%90).**
- **5 sn'yi aşan tonsuz aralık: 1, bilerek.**
  - 5:10–5:15: E13 sessizliği. Tam sessizlik ~309,9–314,0 sn, dönüş E14'le (314,3).
  - Khalkis vadisindeki iki aralık E02 çıkınca 5 sn'nin altına indi.
  - D04 "beklemedi" boşluğu değişmedi: ~204,2–204,4 sn.
- **"ekranda"** 355,83 sn'de, bitiş ekranı sınırı (DUR − 20 = 354,83) içinde.
- **Dinleme zaman damgaları:** E01'den sonrası 11,4 sn öne kaydı. E12–E14 5:10'dan 5:23'e, ayna 5:26'dan, kuyruk 5:56–6:15 arası. Aşağıdaki listede eski zamanlar duruyor; E01 sonrasından 11 sn düşülmeli.

## Ölçümler: önceki üretim (E02 dahil, DUR 386,19 sn)
- **mix.wav:** -14,2 LUFS entegre, gerçek tepe -1,5 dBTP (≤ -1), LRA 5,5 LU. 48 kHz stereo, 386,19 sn.
- **Kazançlar:** müzik anlatımın 13 LU altında (-20,7 dB), efekt 16 LU altında (-21,3 dB).
- **muzik.wav düzey eğrisi (saniye saniye RMS):**
  - tam bant: medyan -21,5 dBFS; -60 dB üstü 382/386 sn; -40 dB üstü 379 sn;
  - 300 Hz üstü: medyan -25,9 dBFS; -60 dB üstü 381/386 sn;
  - kalan 4 sn E13 sessizliği ve kapanış.
- **Bölüm ortalamaları (dBFS), duygu eğrisine göre:**
  - Kanca -20, Lykeion -21/-22, Hermias -21/-24, şiir -20;
  - **kaçış doruğu D03–D05: -18 / -18 / -16**; D07 -26;
  - **Khalkis vadisi -34/-35**; vasiyet -22/-21; E13 -61 (sessizlik);
  - ayna -25 → -21, G05 -18.
- **Telefon bandı** (tonlu iz `muzik_ton.wav`, miksteki kazancıyla, 300 Hz–8 kHz):
  - Tonlu müzik medyanı -37,7 dBFS.
  - Konuşmada anlatımın medyan 16,7 dB altında; en kötü %10'luk dilim 26,2 dB altında.
  - **Duyulduğu saniye: 336/386 (%87).**
- **5 sn'yi aşan tonsuz aralıklar: 3, üçü de bilerek.**
  - 3:58–4:04 ve 4:13–4:18: Khalkis vadisi.
  - 5:21–5:27: E13 sessizliği.
- **Ara ölçümler:**
  - İlk sürüm: %81, bilerek olmayan 3 aralık (B10→C01 köprüsü, C05 Makedon sarayı, C10 Delfi).
  - Köprü dronları ve seyrek tel eklenince %88'e çıktı.
  - Ardından kanca kısıldı, D05 ve E12 yükseltildi: kaçış doruğu kancanın üstüne çıksın diye. Sonuç %87.

## Kulakla dinlenecekler
1. **D03–D07 (3:14–3:50), doruk:**
   - "beklemedi"den sonraki kısa boşluk kopukluk gibi mi duyuluyor?
   - D05 "bırakıyor"da PERİPATOS anlatımı örtüyor mu? D05'te kısma normal düzeyde (öncelik yok).
   - D06 "Ben … görüyorum" kürek ve dron altında rahat anlaşılıyor mu?
   - Deniz ve kürek fazla mı, az mı?
2. **E12–E14 (5:10–5:34):**
   - "anlatacağız"da motifin Do'da kalması "yarım" diye duyuluyor mu?
   - E13'te ~4 sn sessizlik.
   - "sayfa"da La'nın gelişi kapanış gibi mi, fazla mı tatlı?
   - E12 ikinci doruk olarak yeterince yükseliyor mu? Bölüm ortalaması E05–E11'le aynı düzeyde (-22).
3. **C06–C09 (2:14–2:43), Hermias'ın ölümü ve şiir:**
   - Aulos çığlığı ölçülü mü?
   - C08 alıntısının altındaki alçak aulos bordunu kamış gibi mi, sentezleyici gibi mi duyuluyor?
   - "kahramanların"daki strum ölçülü bir yücelik mi, yoksa fazla mı?
4. **E01–E04 (3:50–4:20), Khalkis vadisi:** sessiz mi, boş mu? Telefonda 5–6 sn'lik iki tonsuz aralık var (bilerek).
5. **G04–kuyruk (6:00–6:26):**
   - "hatırlasınlar"daki Mi + La açık kalıyor mu?
   - "başa dönüyor"daki Sokrates motifi Sokrates bölümünü hatırlatıyor mu?
   - Bitiş ekranı öğeleriyle çakışan vurgu var mı?
- Ayrıca:
  - **A04 (0:29–0:31):** YERİNDE'den hemen sonra PERİPATOS/3'ün sağa gidişi.
  - **B01 (0:39–0:43):** ulak adımları ayak sesi gibi mi, davul gibi mi?
  - **D01 (3:05):** çekiç.
  - **Efektler genel:** anlatımın medyan ~26 dB altındalar. Sokrates'te 15–25 dB altındaydılar. Fazla gizli kalıyorsa `python3 audio/mix_ffmpeg.py 13 14` ile 2 dB açılabilir.
