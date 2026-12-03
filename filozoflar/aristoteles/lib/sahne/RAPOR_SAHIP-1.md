# SAHİP-1 raporu: P001–P016 (bölüm A kanca, B okul)

3 Aralık 2026. Set sahibinin raporu. Bulgular iddiadır, yönetmen doğrular. Commit yok. Yalnız `lib/sahne/s1/*.js` yazıldı.

## Düzen
- Bütün planlar `plan(...)` ya da `ariPlan(...)` ile kayıtlı. `iskelet_uret.py --denetle`: 54/54, eksik yok, iki kez yok, yanlış dosya yok. Konsolda `kelime yok` uyarısı çıkmadı.
- Her eylem sözcüğe bağlı: `PE()`, `Wd()`, `Se()`. Sabit saniye yok. Kamera anahtarları da sözcük çapalı (`S1.camK`).
- **Ortak yardımcılar** `window.S1`'de (tanım `s1/atina.js`, yalnız çizimde kullanılır):
  - kamera ve yol: `camK` (anahtar kareli kamera), `run` (`araclar/hareket` 'kos', yetişkin bacağı), `pinned` (yolu bir anda bir x'e oturtur), `once` (plan başına önbellek);
  - kuryenin eli ve rulo: `hand` (`courierHand`'in konumlanabilir kopyası; yen rengi parametre), `roller`;
  - Sokrates ve nesneler: `LK_SOK_W` (lekythos Sokrates), `kylix` (`sokrates/lib/sok.js`'ten kopya + `warm`), `purse`, `shield`;
  - figürler: `LK_ATH(i)`, `LK_ULAK`, `stand`, `bag` (omuz askılı torba, `s1/kacis.js`).
- `s1/` dışında hiçbir dosyaya dokunulmadı.

## Plan plan

| Plan | Ölçek | Ne yapıldı | Sözcüğe bağlı eylemler |
|---|---|---|---|
| P001 | ayrıntı | `sceneK` korunur; üstüne ara eylem eklendi | kaçtı: rulo tam açılır (K) · **azat (yeni):** sıcak kil yıkaması azat satırının (ΕΛΕΥΘΕΡΑΝ…) altına soldan yayılır · Politika: büst belirginleşir, yıkama söner |
| P002 | yakın | Politika rulosu, dört sütun. Aynı kurye eli sol silindiri tutar. Yazı 1254a10-15, `kaynak/…politika_I…grc.txt` satır 21-23'ten programla kesildi (aksansız, bitişik) | plan başı: kamera sütunlarda kayar · sayıyordu: sağ silindir sola sarılır, rulo kapanır |
| P003 | orta | Lekythos (beyaz zemin, STY_LEK). Kline'da yatan Sokrates, örtü göğüste. Örtü yatağın önüne sarkar, kıvrımlar dikey, etek dalgalı, bordürlü. Baş ucunda trapeza üstünde kylix (iç yüz görünür). Sağda dikey tahtalı kapı | Sokrates: kâse gövdesi bir ton ısınır (halka yok) · saygısızlık: kamera kâseden kapıya kayar |
| P004 | geniş | Alacakaranlık (açık). Lykeion duvarı ve kapısı, denize inen yol, uzakta Akropolis ve deniz. Aristoteles eşikten çıkar; omzunda askılı torba (yumuşak ip, sopa yok), elinde rulo | **dedi (yeni):** rüzgâr, kapı kanadı kapanır, yapraklar savrulur, çınar salınır · ikinci: durur, başı geriye · istemiyorum: yürür |
| P005 | orta | Bölünmüş kare: solda lekythos Sokrates taburede, sağda kırmızı figür Aristoteles yürür. Ortada noktalı bölme bandı | plan başı: Aristoteles'in başı Sokrates'e dönük · kalmıştı: Sokrates başını eğer, Aristoteles öne döner · Aristoteles: sağ kenarı geçer, `Se(A04)`+0,2'de kadrajda yok |
| P006 | yakın | ¾ baş (`head34`), stoanın önünde; duvarda kayan çınar gölgesi, nefes, göz kırpma | kaçan: başını hafifçe kaldırır · bakıyorum: kamera yaklaşır |
| P007 | orta | Agora: stoa, Akropolis. Kalabalık sırasız: iki kişi karşılıklı konuşur, biri önde ve büyük, ikisi arkada ve küçük, biri sırtı dönük; arkada biri yürür. Ulak kısa khitonlu, koşar (`kos`). Yazı "MÖ 323" `etiket` ile | **ulak (yeni):** ulak kadraja girer, başlar döner, yürüyen durur · öldü: ulak durur, kalabalık ondan uzaklaştıkça gecikmeli geri çekilir (settle) |
| P008 | geniş | `sceneG` değiştirilmedi | likeyon: üç figür yürür |
| P009 | orta | `sceneO`'nun kopyası (`s1/lykeion.js`) | öğrencileriyle: Aristoteles başını çevirir · **Okulu (yeni):** sabit +2,4 sn yerine sözcüğe bağlı ikinci dönüş; el göğüs altında açılır · Peripatos: durup döner. 'anayasasını' jesti çıkarıldı |
| P010 | ayrıntı | Masa, rulolar, sillybos etiketleri: ΑΘΗΝΑΙΩΝ (DL V.2 s.9), ΣΑΜΙΩΝ (Athenaios XV s.25), ΘΗΒΑΙΩΝ (Diodoros XVIII s.38). Aristoteles'in eli (kil ten, himation yeni) sağdan, kurye eliyle aynı tutuşla rulonun ucundan | plan başı: el bir ruloyu yığına koyar · yüz: rulolar teker teker düşer · anayasasını: yığın masayı doldurur, el bir rulo daha koyar (P009'dan taşınan jest) |
| P011 | orta | Aynı stoa. Dört klismos kürsü basamak üstünde, aralar eşit değil. Marcus kırmızı figür: kısa kıvırcık saç, kısa sakal, diz boyu tunika ve koyu kırmızı-kahve pelerin, elinde iki kese. Dördüncü kürsünün basamağında ΠΕΡΙΠΑΤΗΤΙΚΟΙ (Plutarkhos Sulla 26, s.8), oturağında rulo | plan başı: soldan girer, birinci kürsüde durur · markus: keseyi arkalığa asar · **Aurelius (yeni):** döner, yürür · **maaşlı (yeni):** ikinci keseyi asar · okul: kamera dördüncü kürsüye yaklaşır. Eller bel ya da göğüs altı; avuç açık kalkık kol yok |
| P012 | geniş | Pnyx yamacı, uzakta Akropolis. Üç derinlikte 9 adam; ortada kalkan yığını ve dağıtıcı | plan başı: dağıtıcı bir kalkanı uzatır · öldü: kalkan alıcının elinde · savaşa: yere dayalı kalkanlar göğüs hizasına kalkar (sırayla, 0,09 sn arayla) |
| P013 | orta | Makedon sarayı: meander ve sütunlar. Kral tahtta oturur (yatakta değil; arkalık omuz altında, başın arkası boş). Hekim (adsız) | plan başı: hekim iki adım öne gelir · **babası (yeni):** kral başını hekime çevirir · hekimiydi: aryballosu uzatır |
| P014 | yakın | Mahkeme önü. Örtülü başlı, uzun sakallı rahip. Düz asa uzak elde, sırtın gerisinde, ucunda küçük topuz. Ayaklı mumlu tablette ΑΡΙΣΤΟΤΕΛΗΝ / ΑΣΕΒΕΙΑΣ (DL V.8, satır 51) | plan başı: kalem ikinci satırı harf harf kazır · suçluyor: son harf biter, kalem çekilir |
| P015 | ayrıntı | Mumlu tablette dize: ΑΡΕΤΑ (kırmızı) ΠΟΛΥΜΟΧΘΕ / ΓΕΝΕΙΒΡΟΤΕΙΩ / ΘΗΡΑΜΑΚΑΛΛΙΣΤΟΝΒΙΩ / ΣΑΣΠΕΡΙΠΑΡΘΕΝΕΜΟΡΦΑΣ (DL V.7, satır 33-35). Altında ΑΡΙΣΤΟΤΕΛΟΥΣ (Athenaios XV 696a, satır 6) | plan başı: ΑΡΕΤΑ'nın altına kırmızı çizgi çekilir, kamera kayar · kendi: kamera aşağı, ada iner; adın üstünden ışık geçer |
| P016 | geniş | Assos: güneş ufuktan yükselir (soluk disk, ışın yok), deniz, iki kayık, kayalık tepe, düz sur ve iki kule (mazgal yok), kıyı sekisinde iki katlı saray (tapınak cephesi değil), kapı kapalı | plan başı: güneş yükselir, dalgalar ve kayıklar oynar · gençliğine: kamera saray kapısına iner |

**Eylemsiz aralık** (5 sn listesindeki planlarım). Yeni en uzun boşluklar:
- P001: 3,7 sn
- P004: 2,8 sn
- P007: 3,3 sn (bu arada yürüyen ve konuşan kalabalık hareketli)
- P009: 2,8 sn
- P011: 2,9 sn

## Simge taraması
Her plan tam boy karede tarandı. Bakılanlar: HASSASIYET.md listesi ve KILAVUZ'un 14 maddesi. Düzeltilen her plana yeniden bakıldı.

| Bulgu | Plan | Düzeltme |
|---|---|---|
| Örtü (1. tur) kutu gibi: dik köşeler, düz yükseklik, nokta dizili etek. **Sanduka / tabut örtüsü** | P003 | Sol ucu göğüsten eğik iner, ayak ucu eğimle düşer, nokta dizisi kalktı |
| Örtü (2. tur) bedeni çapraz kıvrımlarla saran torba. **Kefen / sargı** | P003 | K3 Y dersine dönüldü: örtü yatağın önüne sarkar, kıvrımlar dikey, etek dalgalı, koyu bordürlü. Yeniden bakıldı: "yatağa atılmış örtü" okunuyor |
| Yukarıdan inen el + kısa paralel parmaklar. **Ayak** | P010 | El sağdan, rulonun ucunu kurye eliyle aynı tutuşla kavrıyor |
| Aryballos üstündeki kil yay. **Gülen surat** | P013 | Düz omuz bandına çevrildi |
| Kralın başındaki kırmızı bant. **Yara / kan** (K3 kuşak dersi) | P013 | Kaldırıldı (`noBand`). Krallık taht ve ayak taburesiyle okunuyor |
| Taht arkalığı gövdenin altında kalıyordu, taht okunmuyordu | P013 | Arkalık sırtın arkasında, omuz altında biter (başın arkası boş) |
| Kalabalık aynı boyda, aynı yöne bakan sıra. **Saf / kuyruk** | P007 | Derinlik farkı ±150 px ve ölçek .74–1.13; karşılıklı konuşan çift, sırtı dönük figürler, eşit olmayan aralık |
| Ulağın çene çizgisi profilde gülümseme okunuyordu (ölüm haberi) | P007 | `jaw: false`, ağız düz |
| Yazan kol omuz hizasında ileri gergin. **Selam / işaret** okunabilirdi | P014 | Tablet aşağı ve yakına alındı: dirsek bükük, el göğüs altında. Kalem yumruktan tablete ayrı çubuk |
| Asayı tutan uzak kol yukarı-geriye bükük, kanat gibiydi | P014 | Uzak el yanda sarkar, asa sırtın 9,5 birim gerisinde dik. Arşitrav y < 190, asanın ucu 266: yatay çizgi asayı kesmiyor (haç yok) |
| Kalkanlarda parlak kama yansıması. **Parlak yumurta / ayna** | P012 | Kaldırıldı. Kalkan düz kil + koyu kenar + iç halka, amblem yok |
| Saray sütunlu cephesiyle tapınak gibi okunuyordu | P016 | İki katlı taş yapı: pencereler, düz dam, kapalı kapı |
| Torba ipi himationla aynı koyulukta, görünmüyordu | P004, P005 | İp açık deri tonu ve kalın; sopa yok |

**Temiz bulunanlar:**
- Haç ve darağacı yok:
  - P003 kapısı yalnız dikey tahtalı;
  - P016 kapısı duvarın içinde ve kapalı;
  - P011 klismos arkalığı yandan kıvrık tek ayak.
- Hale yok:
  - P003'te yastık yok;
  - P013 arkalığı omuz altında;
  - P016 güneşi başla ilgisiz, ışınsız;
  - kalkanlar baş hizasının altında.
- Kalkık kol ve selam yok. P011'de keseler bel hizasında asılır; P012'de kalkanlar göğüste.
- Zincir ve halka yok. Kan yok. Mezar taşı dizisi yok (surda mazgal yok). Namaz safı yok. Çıplaklık yok: ulak ve Marcus diz boyu tunikalı.
- Karikatür birleşimi yok: göz küçük ve sıcak.
- Kâse kylix, iç yüzü siyah sır. Yandan "tava" okunması için kör okuma önerilir.

## Ölçümler
- **Kare başına çizim** (mb=4, sayfa içi, ilk ısınma karesi hariç):

  | Plan | Süre |
  |---|---|
  | P001 | 0,21–0,26 |
  | P002 | 0,17–0,24 |
  | P003 | 0,32–0,44 |
  | P004 | 0,22–0,26 |
  | P005 | 0,37–0,50 |
  | P006 | 0,58 (geçişte 0,83–1,13) |
  | P007 | 0,71–0,93 |
  | P008 | 0,42 |
  | P009 | 0,56–0,63 |
  | P010 | 0,16–0,18 |
  | P011 | 0,15–0,33 |
  | P012 | 0,98–1,07 (yumuşak geçişin içinde 1,19–1,26) |
  | P013 | 0,47–0,53 |
  | P014 | 0,51–0,61 |
  | P015 | 0,13–0,18 |
  | P016 | 0,15–0,38 |

  P012'nin ilk 0,5 sn'si P011'den gelen çözülmenin içinde. O anda iki plan ve 4 alt karede maske hesabı birlikte çiziliyor; sınırı 0,06 sn aşıyor. Kalabalık 14'ten 11 figüre indirildi.
- **Alt bant** (`tools/alt_bant.js`): temiz. Görüntü içi Yunanca kareden okundu:
  - P002: y 330–670;
  - P010 etiketleri: ~760–790;
  - P011 ΠΕΡΙΠΑΤΗΤΙΚΟΙ: duran kamerada alt kenar ~872, son yakın planda ~710;
  - P014: 730–810;
  - P015 adı: son karede ~630.

  Kamera hareketi sırasında P015'in adı alt banttan bir an geçer.
- **Özet:** `/tmp/claude-0/-home-user-Animasyon-kahve-/e334ea22-9bba-5ad1-b88f-359ff33ac49f/scratchpad/ozet_s1.jpg` (16 plan, oran 0,6).

## Başkandan istekler ve açık sorular
1. **Geçiş maliyeti (P012):** `maskFrom` her alt karede 480×270 piksel döngüsü yapıyor. Çözülme sırasında maskeyi kare başına bir kez hesaplamak (alt kareler arası paylaşmak) P012'yi sınırın altına indirir. Motor işi.
2. **P003 yorumu:** planlar.md "örtü göğüste, yüz açık değil uyku değil". Ben şöyle okudum: örtü göğüste, yüz açık, gözler kapalı, ağız düz, nefes yok. Ölüm, kâse ve kapı kurgusuyla okunuyor. Yüz de örtülsün isteniyorsa (Sokrates E24'ün aynısı) `top` dizisi baştan geçirilir.
3. **P013:** "kralın başında" plan metnini tahtta oturan kral olarak çizdim. Yatak P003'ü tekrar ederdi ve ölüm döşeği okunurdu.
4. **P011 etiketi:** ΠΕΡΙΠΑΤΗΤΙΚΟΙ kürsünün basamağında bir yazıt. Tarihî bir yazıt değil, yalnız işaret. Gerekmiyorsa çıkarılabilir; o zaman kürsüyü yalnız oturaktaki rulo ayırır.
5. **Kör okuma önerisi:**
   - P003: kâse tava gibi mi okunuyor, örtü kefen gibi mi?
   - P007: kalabalık saf gibi mi okunuyor?
   - P012: oval kalkanlar ayna gibi mi okunuyor?
   - P014: rahibin örtüsü kukuleta gibi mi okunuyor?
6. **`window.S1` adı:** kendi yardımcı nesnem. Başka sahipte aynı ad yok, ama çakışmayı önlemek için başkan bilsin.

## Tur 2 (koordinatörün kararları, 3 Aralık)
- **Kabul edilenler:**
  - P012'nin geçişteki 1,26 sn'si (motora dokunulmuyor);
  - P003'te yüzün açık kalması;
  - P013'te kralın tahtta oturması;
  - P011'deki ΠΕΡΙΠΑΤΗΤΙΚΟΙ.
- **P014 düzeltmesi (durdurucu simge):** kukuletalı baş ve uzun asa "ölüm meleği / Azrail" okunabiliyordu. Yapılanlar:
  - Kukuleta kaldırıldı. Baş açık: kır kısa saç ve kısa düzgün sakal (`BEARD_ARI` biçimi, saç ve sakal kır).
  - Alında krem bir şerit (strophion). Saçın içinde kalıyor; kırmızı değil, yani yara ya da kan okunmuyor. Başın çevresinde halka da değil.
  - Giysi uzun ama açık renkli: krem himation `#EADBB8` ve açık kil khiton `#D9B48A`.
  - Asa kısa ve düz, topuzsuz. Uzak elin hemen üstünden yere iniyor, başın yanına çıkmıyor; yatay bir çizgiyle kesişmediği için haç da okunmuyor.
  - Yazı bitince ("suçluyor") yazan el tabletin altına iniyor.
- **Yeniden bakış (tam boy):** P014 0,40 ve 0,97 karelerine bakıldı.
  - "Yazı yazan yaşlı rahip" okunuyor; ölüm meleği, kukuleta ve dinî simge okunmuyor.
  - Yazan kol göğüs altında.
  - 0,97'de inen kol ikinci satırın ilk iki harfini örtüyor. Satır yazılırken baştan sona görünür.
- **Ölçüm:** P014 kare başına 0,53–0,77 sn (mb=4).
- **Özet tablo:** `ozet_s1.jpg` yeniden üretildi.

## Tur 2 eki (koordinatörün iki notu)

### P004, P033 diliyle eşitlendi
P004 ile SAHİP-2'nin P033'ü aynı kaçış anının iki çekimi. P033'ün kodu `s1/kacis.js`'e kopyalandı; kopyalar düzenlenmedi.

| Parça | P033'teki kaynağı | P004'teki karşılığı |
|---|---|---|
| Omuz torbası | `K.bag` (`s2/atina.js`) | `bag`, `f.extra` olarak. Kayış yakın omuzdan uzak kalçaya çaprazdır, torba kalçanın arkasındadır, sopa yoktur. P005 de aynı torbayı kullanır (`S1.bag`) |
| Alacakaranlık göğü | `dusk` | `dusk` (önünde `lightGround`) |
| Alçak sıcak ışık | `duskLight` | `duskLight` (çarpma, denizden) |
| Kapının içi | duvar nişlerinde yatık rulolar | aynı nişler ve rulolar |
| Kapı kanadı | açık kalır | açık kalır |
| Duvar | yatay taş sıraları, kiremit dam | yatay taş sıraları, kiremit dam |

- Elde rulo (`rollHold`) zaten vardı.
- 'dedi' ara eylemi değişti. Kapı artık kapanmıyor (P033'te açık). Rüzgâr yalnız çınarı, himationu ve yaprakları oynatıyor.
- **Bakış:** P004'ün 0,1, 0,5 ve 0,75 karelerine tam boyda, P033'ün 0,3 karesiyle yan yana bakıldı. Torba ipi görünür ve yumuşak; sopa, haç ya da zincir okunmuyor.
- **Ölçüm:** P004 kare başına 0,27–0,33 sn.

### Rahibin çizimi: SAHİP-2'nin P027'si için
Fonksiyonlar `lib/sahne/s1/atina.js` içinde, global `window.S1` nesnesinde:

| Fonksiyon | Ne yapar |
|---|---|
| `S1.rahipFig(x, y, s, dir = 1, p = {}, ik = {})` | `figure()` tanımı döndürür. x, y pelvis noktasıdır. Ayaklar y + 44·s'de yerde. Alın şeridi `extra` kancasıyla kendiliğinden çizilir |
| `S1.rahipAsa(ctx, x, yTop, yBot)` | Kısa düz asa, topuzsuz. Figürden önce çizilir. Uzak elin hedefi `ik.hF` asanın üstüne konur |
| `S1.LK_RAH` | Görünüş: kır kısa saç, kısa sakal, açık renkli giysi |
| `S1.rahipSerit(G, J)` | Krem alın şeridi (strophion). Başka bir `extra` kancasıyla birleştirmek gerekirse ayrıca çağrılır |

- **Kullanım örneği:**

  ```js
  S1.rahipAsa(ctx, x - 12 * s + 4, y - 9 * s, zeminY);
  figure(ctx, S1.rahipFig(x, y, s, -1, { neck: .1 }, { hF: [x + 8 * s, y - 6 * s] }));
  ```

  `dir = -1` sola bakan rahiptir; asanın x'i bakış yönüne göre aynalanır.
- **Gölgede kullanım (P027 "rahibin gölgesi"):** figür bir katmanda çizilip koyu tonla `source-atop` boyanabilir; `shadedFigure(ctx, f, { tint })` hazır. Gölgede baş açık kalır, örtü ya da kukuleta yoktur.
- P014 artık bu fonksiyonları kullanıyor. Tam boy kare öncekiyle aynı çıktı.

## Tur 3 (durdurucu simge: elde, kalça hizasında, öne uzanan yatay rulo fallik okunuyor; Epiktetos K4 listesi)
Elde yatay rulo (`rollHold`) taşıyan her figür değişti. Planlarımda `rollHold` artık kullanılmıyor.

| Plan | Önce | Şimdi |
|---|---|---|
| P004 | Aristoteles'in yakın elinde rulo | Rulo torbada, eller boş; omuz torbası P033'teki gibi. Baş 'ikinci'den ('ikinci' − 0,05) 'istemiyorum' + 0,35'e dek geriye, kapıya dönük (`headBackA` .16, boyun hafif eğik); sonra öne döner. Tam boy kare 0,70'te gövde sağa, yüz kapıya bakıyor |
| P005 | Sağdaki Aristoteles'in elinde rulo | Rulo torbada, eller boş |
| P009 | Ortadaki öğrencinin elinde rulo | `S1.underRoll`: rulo koltuk altında ve göğüs hizasında eğik; ön ucu göğüste, öbür ucu yukarı ve geriye, omuz arkasına çıkar |
| P008 | `sceneG` (`lib/ari.js`) | `sceneG`'nin kopyası `s1/lykeion.js`'e alındı (`plan('P008', …)`); ortadaki öğrenci P009'daki gibi koltuk altında rulo taşır. Başka hiçbir şey değişmedi |

- `lib/ari.js`'e dokunulmadı; izin kullanılmadı, kopya yeterdi.
- **Yeni yardımcı:** `S1.underRoll` (`s1/atina.js`), `f.preArm` olarak verilir; yakın kol rulonun üstünden geçer.
- **Bakış (tam boy):** P004 0,40 ve 0,70 · P005 0,40 · P008 0,90 · P009 0,30 ve 0,85.
  - Kalça hizasında ya da öne uzanan uzun nesne kalmadı.
  - P008 ve P009'da rulo omuz arkasında kısa, açık papirüs renkli bir eğik çubuk olarak görünüyor. Silah ya da sadak okunuyor mu, kör okumada sorulmalı.
- **Ölçüm (mb=4):** P004 0,25–0,34 sn · P005 0,44 · P008 0,41–0,42 · P009 0,55–0,70.

## Tur 4 (Fable izleyici okumasından sonra)
- Kareler yeni `timeline.js` ile çizildi. `kare.js` zaman çizelgesini her çalışmada yeniden yüklüyor. `iskelet_uret.py --denetle` temiz.

1. **P008 ve P009 (simge):** sırttaki çapraz rulo ucu iki izleyicide kılıç ya da sadak okundu.
   - Ortadaki öğrenci ruloyu göğüs önünde dik tutuyor.
   - Tutuş SAHİP-2'nin `S2K.chest` ve `K.rollUp`'ının kopyası: `S1.chest` (shN .25, elN 2,6, yumruk) ve `S1.rollUp`, ikisi de `s1/atina.js`'te.
   - Omzun arkasında uzun nesne yok. `S1.underRoll` artık kullanılmıyor.
   - Tam boy bakış: P008 0,90 ve P009 0,30.
2. **P004:** kancanın en güçlü cümlesi en uzak karedeydi.
   - 'Atinalıların'da kamera figüre yaklaşır: geniş plandan orta-yakına (z ≈ 2,7). Figür kadrajın sol üçte birinde, baş üst üçte birinde.
   - 'istemiyorum'da en yakın (z ≈ 3,3). Kamera yürüyen figürü izler.
   - Yaklaşınca baş ¾ çizilir (`head34`): 'ikinci'den 'istemiyorum'a kadar aynalı, yani kapıya dönük; sonra öne bakar.
   - Rulo torbada (tur 3).
   - Tam boy bakış: 0,20 (geniş), 0,55 (yakın, ileri bakıyor), 0,75 (yakın, kapıya bakıyor), 0,97 (en yakın).
3. **P011:** Marcus keseli hizmetli okunuyordu.
   - Artık önde ve büyük: ölçek 6,4, zemin kürsülerin önünde.
   - Başında defne tacı: yapraklar saçın üstünde alından enseye; arkada halka ya da ışın yok.
   - Mor-kırmızı paludamentum `#6A2238`, eskisinden geniş.
   - Kese kalktı. Atama belgesini (rulo) yumrukta dik tutarak kürsülere uzatır; kol göğüs hizasının altında.
   - Eylemler:
     - plan başı: soldan gelir, rulo göğsünde;
     - markus: ruloyu uzatır;
     - Aurelius: başını kürsülere çevirir;
     - maaşlı: ruloyu iki elle göğsüne alır;
     - okul: kamera dördüncü kürsüye yaklaşır.
   - Kürsüler yeniden yerleşti: x 760, 1110, 1470, 1820.
   - **Bulgu (başkana):** planlar.json'daki `B05@okul` önek eşleşmesiyle ilk geçişe, 'okullarına'ya (67,1) düşüyor. Kastedilen 'bu okul' (70,2) ikinci geçiş.
     - P011 kendi içinde `Wd('B05', 'okul', 1)` kullanıyor.
     - planlar.json'da `B05@okul#1` yazılması önerilir.
   - Kamera dördüncü kürsüye geçerken sağda dekor bitiyordu; stoa ve zemin genişletildi.
   - Tam boy bakış: 0,10, 0,40, 0,70, 0,97.
- **Ölçüm (mb=4, kare başına):**

  | Plan | Süre |
  |---|---|
  | P004 | 0,28–0,46 sn |
  | P008 | 0,43 sn |
  | P009 | 0,54–0,64 sn |
  | P011 | 0,14–0,36 sn |
