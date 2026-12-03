# SAHİP-2 raporu: P017–P035 (bölüm C: Hermias ve şiir, D: kaçış)

3 Aralık 2026. Bulgular iddiadır; yönetmen karede doğrular. Commit yok. Yalnız `lib/sahne/s2/*.js` yazıldı; ortak dosyalara dokunulmadı.

- **Özet tablo:** `/tmp/claude-0/-home-user-Animasyon-kahve-/e334ea22-9bba-5ad1-b88f-359ff33ac49f/scratchpad/ozet_s2.jpg` (`kurgu_ozet.py`, oran 0,6).
- **Denetim:** `iskelet_uret.py --denetle` 54/54 kayıtlı, eksik yok, iki kez yok, yanlış dosya yok. Yedi dosyanın sözdizimi temiz. `kelime yok` uyarısı 0. Sayfa hatası 0.

## Dosya düzeni
- `s2/atina.js`: dosyanın başında SAHİP-2'nin ortak takımı `S2K`. Tek global odur; geri kalan her şey IIFE içinde.
  - Kamera ve önbellek: `cam`, `memo`, `yol` (yürüyüş yolu plan başına bir kez kurulur).
  - Kişiler: `LK_HER` / `PAL_HER` (Hermias), `LK_GAR` / `PAL_GAR` (genç Aristoteles), `LK_ISK`, `LK_PYT` + `STY_FEM` (kil tenli kadın), `LK_ULK`.
  - Pozlar ve giysi: `seated`, `standing`, `skirt` (oturan uzun giysili figürde bileğe kadar örtü), `bag` (omuz kayışlı torba).
  - Mekân: `scrollFlat`, `floor`, `sea`, `boat` (direksiz; direk + seren haç okunur), `h34`.
  - Başka dosyaların eklediği iki kanca: `S2K.hand` (`lykeion.js`) ve `S2K.kylix` (`lekythos.js`).
  - Bunlar çizim anında çağrılır, yükleme sırası önemli değil.
- **Ekran yazısı:** P017–P035'te `yazi` alanı boş, `over` kaydedilmedi. Görüntünün içindeki Yunanca sahnenin parçası (aşağıda).

## Plan plan
Sabit saniye yok: her olay `PE()` ya da `Wd()` çapasına, plan sınırı `st.at` / `st.end`'e bağlı. Her planda ilk kareden kamera hareketi var (yaklaşma ya da kayma), ayrıca kumaş, dalga ve nefes hareket ediyor.

| Plan | Ölçek | Ne yapıldı | Kelimeye bağlı eylemler |
|---|---|---|---|
| P017 | orta | Akademi korusu, çınar altında taş sıra. Genç Aristoteles (koyu sakal ve saç) kucağındaki rulodan okur. Arka planda sürekli yaprak düşer. | 'okulunda'da ruloyu ilerletir. **'yirmi'de** öne büyük bir yaprak düşer; ardından zemindeki gölgeler kayar, ışık serinler (yıllar). |
| P018 | geniş | Ege kıyısı, karşıda Midilli. Sağda Hermias'ın sarayı ve basamakları. | Plan başından 'gitti'ye tekne kürekle kıyıya süzülür ve karaya oturur. **'ege'de** Aristoteles iner, kumda yürür (araclar/hareket) ve 'Hermias'tan önce durur. **'Hermias'ta** Hermias yalnız yakın elini öne uzatır: göğüs hizası, avuç aşağı, kollar açılmaz. |
| P019 | yakın | Hermias'ın ¾ yüzü (açık kahve saç, öne çıkık kısa sakal, yüz %6 geniş). Duvarda soluk kil resim. | 'bankacının'da baş duvara döner. **'kölesiydi'de** resim belirir: tezgâhta sikke sayan genç; yığın büyür. **'yerine'de** tezgâh ve sikkeler söner; taht ve himationlu, dik oturan aynı figür belirir. Efendi ve ölüm yok. |
| P020 | orta | Kıyıda bahçe, iki zeytin ağacı. Kadın tabureye dik oturur. | **'kadınla'da** kadın başını geriye, ona çevirir; Aristoteles yarım adım yaklaşır. **'evlendi'de** arkasında duran Aristoteles çelengi iki eliyle (göğüs hizası) saçına koyar. |
| P021 | ters açı | Makedon sarayı: alçak kamera, tavan kirişleri, iki sütun arasında kornişe tutturulmuş perde. Genç İskender tabureye oturmuş, masadaki ruloyu okur; Aristoteles ayakta. Silah, at, harita yok. | 'çağırdı'da Aristoteles masaya bir rulo bırakır, kolu iner. **'İskender'de** İskender başını kaldırıp hocasına bakar. |
| P022 | geniş | Atarneus portiği. Boş taht: dolu arkalık pano, kavisli bacak, ayak taburesi. | Plan başından ulak soldan yürür; **'haber'de** durur ve yalnız başını eğer. 'hermias'ta perdeler rüzgârla şişer. **'öldürülmüştü'de** tahtın gölgesi zeminde sola uzar. |
| P023 | orta | SIIR frizi: krem zemin, altın-okra meander, figürlerin dış konturu okra (`STY_SIIR`). Solda Aristoteles tablete yazar, sağda çerçeveli pano. | 'şiir'de kalem yürür, satırlar çoğalır; Erdem'in çizgisi belirmeye başlar, ışık sağ kenardan gelir. **'erdemin'de** Erdem tam belirir. |
| P024 | yakın | Erdem: bakire, kil ten, taç, taht, kanat ve hale yok. Yakın eli göğüs altında açık, avuç aşağı; işaret parmağı yok. | 'erdem'de el yola döner ve zikzak dağ yolu çizilmeye başlar. 'emek'te yamaçtan taş yuvarlanır. **'avı'da** yol tepeye varır, üst friz bandına uzanır. |
| P025 | geniş | Saf okunmasın diye yönler ve duruşlar ayrı, aralıklar eşit değil: Herakles (aslan postu başlık ve sırtta post; sopa yok) sağa bakar; Akhilleus (Attika miğferi) kayaya oturmuş, düşünceli, yuvarlak kalkanı yere dayalı; Aias (Boiotia kalkanı) sola bakar. | **'Hermias'ta** Hermias Akhilleus ile Aias arasına yukarıdan iner ve belirir. **'kahramanların'da** soldan sağa ışık geçer, üst bantta okra şerit tamamlanır. |
| P026 | ayrıntı | Delfi: taş kaide, üstte heykelin bronz eteği. Sağ alttan gelen yaşlı el keskiyle kazır, ucunda taş tozu. | Harfler plan başından tek tek kazınır; **'yazıt'ta** son harf. |
| P027 | orta | Ortak sofra: dört kişi masanın çevresinde, sıra değil (ikisi arkada %88–90, ikisi önde). Masada ekmek ve üzüm, kupa ya da kâse yok. Biri eğik tutulmuş lir çalar. | 'değildi'de şarkı başlar (ağızlar açılır, teller titrer). 'ölümlüye'de rahip gölgeden belirir (örtülü baş, düz uzun asa). **'ilahi'de** rahibin kendi şeklindeki gölgesi duvarda sofraya doğru uzar. **'söylüyordu'da** kamera sofradan rahibe kayar. |
| P028 | geniş | Lykeion'un ilk günü: stoa, uzakta Akropolis. Aristoteles (kır saç) ayakta. | 'döndü'de elindeki ruloyu sepete bırakır. **'kurdu'da** üç öğrenci sağdan, ayrık zamanlarla gelir (biri geride, %92). |
| P029 | orta | Dikey tahtalı kapı, yatay kayıt yok. Tek çividen sarkan mumlu tablet (ip yok), üzerinde ΔΙΚΗΝ / ΑΣΕΒΕΙΑΣ. | 'suçlama'da rüzgâr iki yaprak sürükler, tablet kıpırdar. **'yazılmış'ta** tablet sönümlü sallanır, gölgesi kayar. |
| P030 | yakın | Lekythos: beyaz zemin, `STY_LEK`. Sokrates (kel, dolu sakal, soluk himation) oturur. Kylix `sok.js`'ten `s2Kylix` adıyla kopyalandı, rengi soluk. Görevlinin kolu `loneArm`'ın lekythos sürümü. | 'sokrates'te görevlinin eli kâseyi sağdan getirir. **'kaldı'da** Sokrates'in eli kâseyi kavrar, görevlinin eli kadraj dışına çekilir. **'içti'de** kâse kucağa iner, kamera sağa, boşluğa kayar ve kâse kadrajdan çıkar. Kâse dudağa gitmez. |
| P031 | ters açı | İçeriden bakış: solda kürsü (taş sıra, üstünde rulo), sağda açık kapı (gündüz kremi). Aristoteles ortada durur. | 'önünde'de başı geriye, kürsüye döner; 'iki'de kapıya. **'yol'da** ayağından iki açık ışık şeridi sola ve sağa ayrılır. |
| P032 | ayrıntı | Masada Savunma rulosu (Athenaios'taki parça). Yaşlı el: yen bileğe kadar, avuç bilekten geniş, dört ayrık parmak. | Plan başından son satır yazılır. 'konuşma'da kalem bırakılır. **'yazdı'da** el rulonun sağ ucunu sarıp kapatır. **'beklemedi'de** el kadraj dışına çekilir, rulo kalır. |
| P033 | geniş | BEDEL. Alacakaranlık (açık zemin, sıcak alçak ışık). Okulun duvarı ve kapısı; içerideki nişlerde paralel yatık rulolar. Kıyı ve tekne. Aristoteles'in omzunda kayışlı torba (sopa yok), elinde rulo. | Eşikten çıkar, durur. **'bırakıyor'da** başı kapıya, geriye döner (önce baş). Sonra kıyının ucuna yürür ve teknenin kıçına biner; sıçrama yok. **'halkis'te** tekne kıyıdan ayrılır, uzaklaşır. |
| P034 | yakın | Teknede ¾ yüz (kır saç `PAL_ARI`). Eller kucakta, omuzlar düşük, düz ağız; kahramanlık pozu yok. Ön planda küpeşte, arkada küçülen Akropolis. | Başta baş geriye, Atina'ya dönük (¾ ters). 'kahramanlık'ta tekne dalgaya kalkar, Akropolis ufka biraz daha iner. **'aklını'da** baş ileri, gidilen yöne döner. |
| P035 | orta | İkiye bölünmüş kare. Solda lekythos: taburede kâse. Sağda kırmızı figür: deniz ve teknede Aristoteles. | 'söz'de iki yarı arasındaki aralık kapanır, ayraç oturur. **'ikinci'de** tekne ufka uzaklaşıp küçülür. **'Sokrates'te** kâsenin rengi çekilir, yalnız sepya çizgisi kalır (söner). |

**5 sn'yi aşan eylemsiz aralık listesindeki planlara eklenen ara eylemler:**
- P018: 'gitti' ve 'ege'.
- P024: 'erdem' ve 'emek'.
- P027: 'değildi' ve 'ölümlüye'.
- P030: 'sokrates'.
- P034: 'kahramanlık'.

## Görüntü içi Yunanca
Hepsi kaynaktan programla kesildi: NFD ile aksanlar ve imler düşürüldü, büyük harf, bitişik yazı. Ezberden yazılan yok.
- **P029:** DL V.5 `δίκην ἀσεβείας` → ΔΙΚΗΝ ΑΣΕΒΕΙΑΣ.
- **P026:** DL V.6 yazıtının ilk dizesi (`diogenes_laertios_V_1-35_grc.txt` satır 25) → ΤΟΝΔΕΠΟΤΟΥΧΟΣΙΩΣ / ΠΑΡΑΒΑΣΜΑΚΑΡΩΝ / ΘΕΜΙΝΑΓΝΗΝ.
- **P032:** Athenaios XV, Aristoteles'in *Savunma*sı → ΟΥΓΑΡΑΝΠΟΤΕΕΡΜΕΙΑ / ΘΥΕΙΝΩΣΑΘΑΝΑΤΩ / ΠΡΟΑΙΡΟΥΜΕΝΟΣ / ΩΣΘΝΗΤΩΜΝΗΜΑ / ΚΑΤΕΣΚΕΥΑΖΟΝ.
  - Athenaios bu parçayı "εἰ μὴ κατέψευσται ὁ λόγος" ("konuşma sahte değilse") kaydıyla veriyor. Anlatım da "bir anlatıya göre" diyor; görüntü bununla uyumlu.
- Bütün yazılar y 360–760 arasında (kamera yaklaşınca en çok ~800), yani y ≤ 880. `alt_bant.js` çalıştırılmadı, çünkü ekran yazısı yok; değerler çizim koordinatından ve kareden okundu.

## Simge taraması
Her plan tam boy kareyle tarandı (`kanal/HASSASIYET.md` listesi). Düzeltilen her plan yeniden çizilip yeniden bakıldı.

| Bulgu | Plan | Düzeltme |
|---|---|---|
| Hermias'ın uzattığı el omuz hizasında, avuç açık: kalkık kol okunabilir | P018 | Kol göğüs hizasına indi (shN 1,05 → 0,8) |
| Oturan uzun giysili figürlerde (kadın, İskender, tahttaki genç, Akademi'deki Aristoteles) uyluk ve kalça çıplak, robe yalnız şerit çizgi | P019, P020, P021, P017, P023, P027 | `S2K.skirt`: kalçadan bileğe örtü. Kısa khitonlu köleye `lapDrapeY` |
| P020 tur 1: kadın önde, Aristoteles'in elleri kadının başında, kol omuz hizasında; kadının açık avucu adamın kasık hizasında | P020 | Yeniden kuruldu |
| P020 tur 2: alçak tabure + öne eğik baş, ayaktaki figürün önünde **diz çökme** okundu | P020 | Yeniden kuruldu |
| P020 tur 3: başlangıçta eller kadının ensesindeydi (**boğma** okunabilir) | P020 | Son hâl: kadın dik oturur ve sola bakar, Aristoteles arkasında ayakta. Çelenk başta onun kendi göğsünün önünde, yalnız 'evlendi'de başa iner |
| Çelenk | P020 | Saçın üst konturu boyunca yatar, başın arkasına taşmaz; hale okunmuyor |
| Perde etek spline'ı yolu yeniden başlatıyordu; perde **üçgen bayrak** gibi kırık şekil oldu | P021, P022 | Etek noktaları doğrudan çizgiyle birleşiyor |
| Taht gölgesi kaidenin ön yüzüne düşüyordu (ışık huzmesi gibi) | P022 | Taht zeminde, gölge zeminde uzuyor |
| Ön kol + yuvarlak uç **fallik** okundu | P032 (ve P026'daki el) | El yeniden çizildi: yen bileğe kadar, ayrık parmaklar, başparmak |
| Sepet içinde dik rulolar **mum** gibi | P028 | Yatık rulolar |
| Nişteki kısa rulolar yan yana, birbirine geçiyordu: **zincir** okundu (kölelik bağlamında engelleyici olurdu) | P033 | Paralel, ayrık, uzun yatık rulolar |
| Rahibin gölgesi biçimsiz eğik leke, sonra yanlış yöne (sağa) uzadı | P027 | Gölge rahibin kendi şekli: kahve, %26; ayaktan sola, sofraya uzar |
| Rahibin asası eli tutmuyordu | P027 | Asa elden geçiyor |
| Masadaki iki yuvarlak meyve **gözlük / göz** gibi | P027 | Beş taneli üzüm salkımı |
| Lir oyuncunun yüzünü kesiyordu | P027 | Lir aşağı alındı |
| Arkadaki iki kişinin elleri masanın ortasında neredeyse değiyordu | P027 | Aralık açıldı (680 / 1075) |
| Görevlinin boş, düz eli Sokrates'e doğru **işaret eden el** gibi uzanıyordu | P030 | Kâse alınınca kol kadraj dışına çekilir |
| Kâse | P030 | Dudağa gitmez: kucağa iner, kamera ayrılır |
| P018 tur 1: kıyı ile kum arasında boş siyah kama | P018 | `lightGround` zemini eklendi |
| P018 tur 1: Aristoteles suyun içinde yürüyordu | P018 | Kıyı ve tekne yeniden yerleşti; teknede ayaklar teknenin içinde |
| P033: iniş noktasında 200 px **ışınlanma**; tekne karada | P033 | Yürüyüş kıyının ucunda biter, tekne suda |

**Temiz bulunanlar:**
- Haç ve darağacı yok:
  - teknelerde direk yok;
  - P029 kapısında yatay kayıt yok;
  - P022 tahtının arkalığı dolu, perdeler bütün korniş boyunca, asılı ip yok;
  - P026 keskisi eğik;
  - P027'de asa tek ve düz, lir eğik.
- Hale yok:
  - Erdem'de ışık sağ kenardan;
  - P019'da başın arkasında düz duvar;
  - P025'te ışık yatay geçer.
- Kölelik karesi (P019): ten serinin kili, saydam soluk resim. Siyah uzuv ya da siyah siluet insan yok; zincir, halka, bilek bandı yok.
- Hermias'ın ölümü gösterilmiyor (P022): boş taht ve gölge, devrilmiş kupa yok.
- Dinî karşılaştırma yok: rahip örtülü başlı ve asalı, taç yok, sunak yok. Ortak sofra symposion değil: uzanma yok, kupa yok.
- Karikatür birleşimi yok: göz küçük, bebek sıcak koyu kahve.
- Kalabalık temasları:
  - P028 öğrencileri ayrık;
  - P025'te figürler değmez;
  - P027 düzeltmeden sonra temas yok.
- P034: düz ağız, kahramanlık pozu yok.

**Kör okumada sorulmalı (açık):**
1. **P025 Herakles:** aslan postu başlığı küçük boyda "altın miğfer" okunabilir. Yele tutamı ve kulak var; postta diş yok.
2. **P019:** soluk duvar resmi "anı" diye mi okunuyor, yoksa duvarda bir fresk diye mi?
3. **P033:** Aristoteles kapıdan kıyıya ~400 px yürüyor; yapının kapısı kıyıya yakın. "Okulun kapısı" okunuyor mu?
4. **P020:** arkadan çelenk koyan erkek. Düğün işareti olarak mı okunuyor, yoksa "taç giydirme" olarak mı?
5. **P035:** sönen kâse beyaz konturlu kalıyor. "Söndü" mü, "boşaldı" mı okunuyor?

## Ölçümler
Kare başına çizim, mb = 4, her plan 0,02 / 0,3 / 0,6 / 0,9 noktalarında (`tools/kare.js`):

| Plan | sn | Plan | sn | Plan | sn |
|---|---|---|---|---|---|
| P017 | 0,34–0,43 | P024 | 0,41–0,55 | P031 | 0,29–0,37 |
| P018 | 0,32–0,39 | P025 | 0,54–0,88 | P032 | 0,14–0,16 |
| P019 | 0,52–0,62 | P026 | 0,15–0,18 | P033 | 0,22–0,36 |
| P020 | 0,45–0,67 | P027 | 0,69–1,04 | P034 | 0,47–0,57 |
| P021 | 0,50–0,65 | P028 | 0,21–1,00 | P035 | 0,18–0,78 |
| P022 | 0,20–0,31 | P029 | 0,16–0,20 | | |
| P023 | 0,52–0,95 | P030 | 0,30–0,80 | | |

- **Sınıra en yakın an: P027 → P028 çözülmesi.** Bu sırada iki plan birden çiziliyor.
  - İlk ölçüm 1,39 sn'ydi, sınırın üstündeydi.
  - Arkadaki iki figür plan başına bir kez önbelleğe çiziliyor: `still`, sabit poz, `FIG_T`'den bağımsız, işçiler arasında aynı.
  - Rahibin katman işlemleri yalnız onun kutusunda yapılıyor.
  - Sonuç 1,00 sn. P027 tek başına mb=1'de ~170 ms.
- Çözülmeli diğer başlangıçlar: P023 0,95, P035 0,78. Sınırın altında.

## Başkandan istekler
1. **Motor (`figure.js`):** `lk.fem` başında `sty.white` ten kullanılıyor; kırmızı figürde kil ten için `STY_FEM` (`white: SK.clay`) kopyası açtım. Ayrıca kadın başındaki kırmızı saç bandı (`sty.red`) kan çizgisi riski taşıyor; `STY_FEM.red` koyu yapıldı. Motorda `lk.noBand` kadın başına da uygulanırsa bu geçici çözüm gereksiz kalır.
2. **Motor:** oturan uzun giysili figür bacakları çıplak bırakıyor. `S2K.skirt` bunu set düzeyinde çözüyor. SAHİP-1 ve SAHİP-3 de oturan figür çiziyorsa `lib/ari.js`'e taşınmasını öneririm.
3. **Tutarlılık (başkan kararı):** P004 (SAHİP-1, kanca) ile P033 aynı anın iki çekimi. P033'te torba kayışla omuzda (`S2K.bag`), elde `rollHold`, LK_ARI, alacakaranlık paleti. P004 aynı dili kullanırsa süreklilik tutar.
4. **SAHİP-3 için:** P045 "frizdeki Hermias'a dönüş (C09 karesi)" P025'in karesini istiyor. Friz kişileri, `STY_SIIR` ve Hermias'ın frizdeki yeri (x 1160) `s2/siir.js`'te. İsterlerse P025'in çizimi ortak bir işleve çıkarılabilir.
5. Geçişlerde (`planlar.json` tr) değişiklik yapmadım. P028'in fade'i en ağır anı üretiyor, ama önbellekle sınırın altında.

## Tur 2 (koordinatör, durdurucu simge: P027 rahibi)
- **Bulgu:** kukuletalı baş + uzun asa + duvarda uzun gölge "ölüm meleği / Azrail" okunabiliyordu.
- **Düzeltme:** rahip P014 ile aynı dilde (`s1/atina.js` `LK_RAH` görünüşü `s2/siir.js`'e kopyalandı):
  - kukuleta yok, başı açık;
  - kır kısa saç, kısa sakal;
  - alında krem strophion (kırmızı değil);
  - açık renk giysi: krem himation, açık kil khiton;
  - gölgede koyulaştırma %32'den %12'ye indi.
- **Asa:** kısa, düz, topuzsuz (baston boyu). Sırtın gerisinde uzak elde, başın yanına çıkmaz.
- **Yakın el:** gövdeye yakın ve aşağıda. Sofraya uzanan yumruk okunmuyor.
- **Gölge:** rahibin kendi şekli, asasız (asa ayrı çiziliyor, gölge katmanına girmiyor). Eğim en çok 0,8, yani gölge boyu ≤ 1,3 × figür boyu. 'ilahi'de sofraya doğru eğilmesi korunuyor.
- **Yeniden bakıldı:** P027 0,5 / 0,75 / 0,97, tam boy. Haç ve darağacı okunmuyor, hale yok (strophion saçın üstünde kalıyor, başın çevresinde halka değil).
- **Ölçüm** (sayfa içinde 4 tekrar ortalaması, mb=4): P027 ~0,69 sn; P027 → P028 çözülmesi ~0,99 sn.
- **Not:** `kare.js` tek ölçümde ilk çağrıda 1,3–1,6 sn gösterebiliyor (soğuk önbellek ve yük). Ortalama sınırın altında.
- **Koordinatörün kararları:**
  - `S2K.skirt` ari.js'e taşınmayacak.
  - P004–P033 sürekliliği SAHİP-1'e iletildi.

## Tur 3 (koordinatör, durdurucu simge: kalça hizasında öne uzanan yatay rulo, fallik)
**Tarama.** P017–P035'te elde tutulan her uzun nesneye bakıldı.
- Bulgu olan planlar:
  - P018: yürüyen Aristoteles;
  - P021: masaya rulo taşıma;
  - P028: sepete rulo taşıma;
  - P031: duran Aristoteles;
  - P033: yürüyen ve teknedeki Aristoteles.
- Temiz bulunanlar:
  - P017: açık rulo kucakta, geniş yaprak, çubuk değil;
  - P026: keski çapraz, yazı hizasında;
  - P027: lir eğik, göğüs hizasında;
  - P030: kâse;
  - P032: kalem masada;
  - P035: elde nesne yok.

**Düzeltme.** Yeni `S2K.chest` + `S2K.rollUp`.
- Ön kol göğse katlanır (shN .25, elN 2,6). Rulo ön kol boyunca dik durur ve yumruğun altından dirseğe doğru uzanır: uçlar yukarı ve aşağı, öne değil, göğüs hizasında.
- Bu tutuş P018, P031 ve P033'e (yürürken ve teknede) uygulandı.
- **P028:** taşıma sırasında ön kol yataylaşıyordu, rulo yine kalça hizasında öne uzanıyordu. Taşıma kaldırıldı.
  - Rulo göğüste kalır; sepet yalnız dekor ve figürden uzağa alındı.
  - 'döndü' ara eylemi: Aristoteles başını stoaya, geriye çevirir.
- **P021:** aynı sebeple masaya taşıma kaldırıldı.
  - Aristoteles'in rulosu göğüste dik kalır.
  - 'çağırdı' ara eylemi: İskender masadaki ruloyu bir sütun açar.

**Yeniden bakıldı (tam boy ve kırpıntı):**
- P018: 0,2 / 0,7
- P021: 0,2 / 0,5 / 0,9; taşıma anı (130,4–130,95) eski hâlde bulgu üretiyordu, şimdi yok
- P028: 0,16–0,5
- P031: 0,5
- P033: 0,3 / 0,6 / 0,95

Kalça hizasında öne uzanan çubuk kalmadı. Dik rulo yumruğun altında, çeneye değmiyor.

**Ölçüm (mb=4):** P018 0,39–0,42; P021 0,53–0,69; P028 0,25–0,31; P031 0,37; P033 0,26–0,30 sn.

## Tur 4 (Fable izleyici okumasından sonra; zamanlar değişmedi)
1. **P025 (durdurucu simge):** Akhilleus'un kalkanındaki kiremit renkli hilal arma ve kırmızı sorguç "ay" okunuyordu.
   - Kalkan artık düz kil yüz ve tek koyu kenar çizgisi: arma yok, iç halka yok, koyu iç yüz yok.
   - Akhilleus ve Aias'ın sorgucu koyu kahve (`STY_WAR.red` `#3A2418`).
   - Yeniden bakıldı (0,9; tam boy ve kırpıntı): hilal, ay, yıldız ya da hedef okunmuyor.
2. **P023 / P024:** Erdem P020'deki gelinden ayrıştı.
   - Topuz yok: dalgalı kenarlı, açık kahve, tel çizgili uzun saç omuza iniyor. Düz blok değil, Mısır başlığı okunmasın diye.
   - Peplos açık okra-krem (`#E6CC98` / `#D2AE6E`).
   - Kontur altın-okra ve kalın (3,6 px), boyu %10 uzun (P023).
   - Işık kenardan geliyor, hale yok.
3. **P019:** Hermias'ın ¾ başı ayrıştı (yeni `S2K.h34her`).
   - Saç ve sakal açık kahve (`#8A6244`); ensede yüzün arkasında uzun saç kütlesi.
   - Yüz %12 dolgun.
   - Sakalın sivri alt ucu ten rengiyle kesilerek kısa ve yuvarlak yapıldı.
   - Himation krem (zaten öyleydi).
4. **P033:** bina okul olarak okunsun diye düz duvar yerine stoa cephesi kuruldu.
   - Dört Dor sütunu; kapı sütun aralığında.
   - Triglifli arşitrav, kiremit sıralı saçak, sütunların gerisinde gölgede duvar.
5. **P035:** teknede artık iki kişi oturuyor.
   - Arkada kürekçi: adsız, geriye bakar, kürek çeker.
   - Önde Aristoteles, gidilen yöne bakar. Bacaklar gövdenin içinde kalıyor (kırpma).
   - Kâse silinmiyor, yalnız söner: renk en çok %45 kremle karışır, kâse görünür kalır.

**Yeniden bakıldı (tam boy):** P019 0,4 · P023 0,9 · P024 0,6 · P025 0,9 · P033 0,3 · P035 0,2 / 0,6 / 0,95.

**Ölçüm (mb=4):** P019 0,58–0,72 · P023 0,49–0,64 · P024 0,48–0,61 · P025 0,77 · P033 0,25 · P035 0,23–0,37 sn.

## Tur 5 (koordinatör: P023/P024 Erdem'in saçı başörtüsü okunuyordu)
Erdem'in saçı yeniden çizildi:
- **Renk:** koyu kestane (`#4A2818`), tenden belirgin ayrı. Motorun saç kütlesi de, topuzu dahil, aynı kestaneye boyanıyor.
- **Alın ve kulak:** alındaki saç çizgisi görünüyor, alın açık; tepede ortadan ayrık çizgisi var. Kulak açık (kil, ince kontur).
- **Akış:** saç yüzü çerçevelemiyor. Tepeden arkaya ve sırta akıyor, kenarı dalgalı, açık tel çizgileri var; omuzun önüne düşmüyor.
- **Kenar:** saçın kendi dış kenar çizgisi yok. Yalnız bütün figürü saran altın-okra siluet konturu kalıyor; o da bütün bedende aynı.

**Yeniden bakıldı (tam boy):** P023 0,9, P024 0,6. Örtü ya da başörtüsü okunmuyor.

**Ölçüm (mb=4):** P023 0,68 sn, P024 0,53 sn.
