# Aristoteles: kapak hunisi (ilk deneme, 3 Aralık 2026)

Kapak sahibinin (alt ajan) raporu. Yönetmen doğrular; bulgular iddiadır. Commit yok. Film kodu (lib/, film.html) değişmedi.

## Düzen
- **Kare:** `film.html?render=1&notext=1&rs=2`, yani gerçek film, ekran yazısı yok, 3840×2160, mb=4.
  - Kare ölçeklenip kaydırılır; yazı solda ve üstte, figür sağda kalır.
  - Açıkta kalan kenar karenin kendi kenar şeridiyle uzatılır.
  - C ve D'de yazının altındaki kalabalık bölge karenin kendi zemin rengiyle örtülür.
  - A iki film karesinin parçasıdır (P035 lekythos + P004 kırmızı figür). Bu, plandaki "o zaman ve şimdi" kurgusu.
- **Kod:** `kod/huni.js` kareyi alır ve yazıyı çizer; `kod/adaylar.js` aday tarifleridir; `kod/olc.py` teslim boylarını üretir ve ölçer.
  ```
  node filozoflar/aristoteles/kapak/kod/huni.js <ana> [id…]
  python3 filozoflar/aristoteles/kapak/kod/olc.py <ana> filozoflar/aristoteles/kapak/adaylar --sayfa <küçük.png>
  ```
- **Çıktı:** `adaylar/<id>.jpg` (1280×720, 42–128 KB), `<id>_168.png` ve `<id>_120.png`.
  - Ara çıktılar scratchpad'de: 1920 yazılı ve yazısız kareler, odak haritaları, rakip akışlar. Rakip akışlar depoya girmez.
- **Yazı:**
  - Bebas Neue 300 px (A ve E'de 280).
  - Büyük harf yüksekliği ölçümle 211 px, yani %19,5 (280 px'te 197 px, %18,2). Hepsi ≥ %18.
  - Lacivert `#101B33` açık zeminde, fildişi `#F3EAD7` C'nin koyu tabletinde.
- **Vurgu rengi** görüntüdeki tek renkli nesneden ölçüldü:
  - mühür `#B3241D`;
  - ΑΡΕΤΑ'nın kırmızısı `#BE3727`;
  - ΣΑΘΛΟΝ satırı `#A04223`;
  - perde `#A0482E`;
  - kapı `#8E4A2A`.
  - Kırmızı figür kilinde motorun gölge tonu `#A24E2B` (style.js `clayD`) kullanıldı. Kilin kendi rengi `#C9703F` açık zeminde 168 px'te okunmuyor.
- Kapak yazılarının hiçbiri başlığın sözcüklerini (Aristoteles, Kaçtı, Sokrates, Kalmıştı) tekrar etmiyor.

## Ölçüm sütunları
- **168/120:** küçültmede yazı okunuyor mu (göz, `küçük.png`)?
- **Odak:** `odak.py`. Araç yazıyı da tepe sayar; burada yalnız görüntüdeki tepeler yorumlandı.
- **Rakip akış:** `rakip_akis.py`, "aristoteles kimdir" (ak) ve "sokrates hikayesi" (sh), `--sure 6:26`. Değer, ortalama renge en yakın rakibin uzaklığıdır; 30'un altı "renkte ayrışmıyor" işaretidir.
  - Rakip raflar koyu zeminde büst fotoğrafı ve büyük ad ("ARİSTO", "SOKRATES"). Bizim açık zeminli kapaklar parlaklıkta +20…+39 ayrışıyor.
  - sh rafındaki tek açık kapak (pembe zeminli Sokrates) yüzünden açık adayların çoğu sh'de 23–24 çıkıyor. Bu yalnız ortalama renk; kompozisyonda belirgin ayrışıyorlar. Tek sorguda <30 eleme sayılmadı, iki sorguda <30 sayıldı.
- **Rozet:** x 1440–1874, y 829–1034 bölgesinde parlaklık std'si ve kontur pikseli yüzdesi.
- **Simge ve kelime:** tam boy kare, `kanal/HASSASIYET.md` listesiyle tarandı.

## Tablo
| Aday | Kare | Vaat | Biçim (menü) | Tanıdık / beklenmedik / benimle ilgili | 168/120 | Odak (görüntü) | Rakip ak / sh | Rozet | Simge, kelime | Sonuç |
|---|---|---|---|---|---|---|---|---|---|---|
| **A** "İKİNCİ KEZ OLMASIN" (2. sürüm) | P035 (kâse) + P034:0.3 (teknede ¾ yüz) | Sokrates'in kâsesi ve gidiş: neyin ikincisi? (söz) | o zaman ve şimdi (#35) | Sokrates'in kâsesi · "ikinci kez" neyin? · biri kaldı, biri gitti; sen? | okunuyor; yüz 120'de de seçiliyor | 1. tepe yüz (x %67, y %44); kâse ikinci (iki yarı bilerek) | 73 / 33 | std 20, %0,6: yalnız omuz kenarı x 1440–1460 (bölgenin ilk 20 px'i), geri kalanı deniz | temiz: elde rulo yok, kâse mat kylix ve iç yüzü görünüyor, kol göğüste, haç yok | **geçti** |
| **B** "KÖLE DEDİ. AZAT ETTİ." | P001 (K3 kapısındaki kare) | kitap ↔ vasiyet çelişkisi | kuryenin eli (#59) | büst · köleliği savunan azat ediyor · yazdığın ile yaptığın | okunuyor | mühür + yazı; tek görüntü odağı mühür | 59 / 53 | std 10, %0 | temiz (K3 tur 3: ten rengi el, yen; siyah uzuv yok) | **geçti** |
| C "SUÇU BİR ŞİİRDİ" | P015 (ΑΡΕΤΑ tableti) | suçun dayanağı bir şiir | el yazmasında kırmızı işaret (#39) | — · şiir suç olur mu · — | yazı okunuyor; ΑΡΕΤΑ 168'de anlamsız kırmızı leke | yalnız yazı ve ΑΡΕΤΑ | **20 / 23** | boş | temiz | **elendi:** iki rafta renkte ayrışmıyor (koyu kahve), figür ve nesne yok |
| **D** "SONRA ANLATACAKTI" | P047 (Politika, kalem ΣΑΘΛΟΝ'da durur) | kitabın yarım kalan sözü | kanıt nesnesi | Politika · filozof açıklamayı sona bırakmış · — | okunuyor | tek: el ve kalem | 110 / 23 | std 5, %0 | temiz (kalem ve kol haç kurmuyor) | **geçti** |
| E "DOSTUNU ÖLDÜRDÜLER" | P022 (boş taht) | dostunun ölümü | spot ışığında nesne (#43) | — · — · kayıp | DOSTUNU 168'de zeminde eriyor | ulağın başı ve yazı; taht odak değil | 51 / 64 | std 2 | yazı sütunların üstünde (halkada 3449 kontur px) | **elendi:** odak taht değil ulak, vurgu kelimesi küçük boyda okunmuyor |
| F "HANGİSİ HAKLIYDI?" | P053 (lekythos Sokrates / kırmızı figür) | hüküm sorusu | hangisi? (#30) | iki filozof · — · sen hangisini | yazı okunuyor; figürler 120'de ~30 px, okunmuyor | Aristoteles | 91 / 23 | std 12 | soru kalıbı, hükmü kapatma riski | **elendi:** figürler küçük boyda okunmuyor |
| G "ÖLMEYİ SEÇMEDİ" | P034 (teknede ¾ yüz, arkada Atina) | ölüm karşısındaki seçim | ortadan başlamak | ¾ yüz · — · ölüm karşısında ne yapardın | okunuyor | tek: yüz | 64 / 43 | std 4,5 | **kelime:** "ölmeyi seçmek" Sokrates'in ölümünü intihar seçimi gibi çerçeveliyor. Hüküm veriyor (planın #7 "reddetti" gerekçesi). sh rafında "İlkeler uğruna ölmeye değer mi?" kapağına yakın. | **elendi:** kelime taraması. Görüntü (P034) en güçlü yüz karesi; başka yazıyla yeniden kullanılabilir. |
| **H** "OKULUNU BIRAKTI" | P006 (stoada ¾ yüz) | bedel: okul | kişi + karşıtlık (yazı "bıraktı", kare okulda) | ¾ yüz, Lykeion · filozof kendi okulunu bırakıyor · neyi bırakırdın | okunuyor | tek: yüz | 56 / 57 | std 28, %2,6: yalnız arka plan sütun kenarları; omuz bölgeden çıkarıldı | temiz; yazı sütunlara biniyor (yalnız arka plan) | **geçti** |
| J "AYNI SUÇLAMA" | P029 (ΔΙΚΗ ΑΣΕΒΕΙΑΣ tableti) | Sokrates'le aynı suç | kanıt nesnesi | — · aynı neyle · — | okunuyor | **tepe yok** (köşe gürültüsü) | **27** / 38 | kapı tahtası | temiz | **elendi:** tek odak yok; Yunanca tablet izleyiciye anlamsız; ak rafında renkte ayrışmıyor |

**Vaatlerin filmde karşılandığı yer** (senaryo.json):
- A: A02–A03 (0:13–0:28).
- B: A01 (0:00).
- D: E12, "sonra anlatacağız" (~5:10). İlk 5 sn'de yok; A01 yalnız *Politika*'nın adını veriyor.
- H: D05, "Okulunu öğrencilerine… bıraktı" (~3:25). İlk 5 sn'de değil; 0:20'de P004'te kapıdan çıkış var.

## Elenme gerekçeleri (uretim_plani.md için tek satır)
- C: iki rakip rafta renkte ayrışmıyor (20/23), görüntüde nesne yok; ΑΡΕΤΑ küçük boyda okunmuyor.
- E: odak tahtta değil ulakta; "DOSTUNU" 168 px'te zeminde eriyor; Hermias izleyiciye yabancı.
- F: iki figür 120 px'te okunmuyor; soru kalıbı hükmü izleyiciye bırakmak yerine kapatma riski.
- G: "ölmeyi seçmedi" Sokrates'i intihar seçimi gibi çerçeveliyor ve hüküm veriyor (kelime taraması).
- J: tek odak yok, Yunanca tablet anlamsız, ak rafında renkte ayrışmıyor (27).

## Son üçlü ve test sırası (merkezin kararı, 3 Aralık): B, A, H
- **Başkan:** B, H, A (aşağıda ilk sıralamam). **Fable** bağımsız sıraladı: B, A, H. **Test sırası: B, A, H.**
- Fable'ın gerekçesi merkezde; bana yalnız sırası iletildi, gerekçeyi merkez buraya ekler.
- **A yeniden kuruldu (2. sürüm):**
  - Sol yarı aynı (P035, lekythos kâsesi).
  - Sağ yarı yeni filmden P034:0.3: teknede ¾ yüz, kadrajın sağ yarısının çoğu (z 1,35), rulo yok.
  - Tek vurgu İKİNCİ.
  - Ayraç P035'in kendi bölme çizgisine (x 976) oturtuldu; ilk sürümde iki çizgi görünüyordu.
  - Sonuç: 1280 JPG 109 KB; 168 ve 120 px'te yazı ve yüz okunuyor.
  - Rakip akış ak 73 ve sh 33. İlk sürümde sh 24'tü, artık iki rafta da 30'un üstünde.
  - İlk sürümün rulo bulgusu kapakta yok. P004 için film bulgusu aşağıda duruyor.
- **Not:** P034 karesi 3 Aralık 11:05'te alındı (`lib/sahne/s2/kacis.js` son değişikliği 10:10, commit 28b3b9d). Set sahipleri P033–P034'ü yeniden değiştirirse kare yeniden alınır:
  `node filozoflar/aristoteles/kapak/kod/huni.js <ana> A_ikinci && python3 filozoflar/aristoteles/kapak/kod/olc.py <ana> filozoflar/aristoteles/kapak/adaylar`
  - Kadraj teknenin kenarı ve yüz konumuna bağlı (kaynak yüz merkezi x 1200, y 420). Kare değişirse `adaylar.js`'teki `c` yeniden ölçülür.

## İlk sıralamam (başkanın ve Fable'ın sıralamasından önce)
1. **B "KÖLE DEDİ. AZAT ETTİ."**
   - Kanalın iki testte kazanan kalıbı: çelişki, eylem fiili, cevap saklı. Tek renkli odak mühür.
   - Rakip rafta büst tanıdıklığı taşıyor ama açık zeminle ayrışıyor (59/53).
   - Vaat 0:00'da karşılanıyor. K3'te hassasiyet turundan geçti.
2. **H "OKULUNU BIRAKTI"**
   - Bedeli tek fiille söylüyor (30 Kasım test gözlemi: eylem ya da bedel söyleyen yazı yer gösteren yazıyı geçiyor).
   - ¾ yüz tek odak, iki rafta ayrışıyor (56/57).
   - B'den gerçekten ayrı bir vaat (kaçışın bedeli). Başlık "Kaçtı"yı söylüyor, kapak neyi bıraktığını.
   - Zayıf yanı: yazının altında sütunlar; vaat filmde 3:25'te.
3. **A "İKİNCİ KEZ OLMASIN"**, koşullu.
   - Başlıkla en sıkı ekip: kapak "ikinci kez ne?" diye sorar, başlık "Sokrates kalmıştı" diye tamamlar. Vaat ilk 30 sn'de.
   - Koşul: P004'teki rulo (kalça hizası, öne uzanan) düzeltilmeli. Bu filmde de geçerli bir simge bulgusu.
   - Rulo düzeltilmezse üçüncü sıra **D "SONRA ANLATACAKTI"** olur: tek odak el, iki rafta ayrışıyor. Zayıf yanı vaadin filmde geç (5:10) gelmesi.

## Başkana açık sorular ve bulgular
- **Film bulgusu (P004, 0:20–0:28; kapak A'nın 2. sürümünde artık yok, filmde duruyor):** kapıdan çıkan Aristoteles'in elindeki rulo yatay, kalça hizasında ve öne uzanıyor.
  - Epiktetos K4 listesindeki "kalça hizasında uzun yuvarlak nesne" bulgusu.
  - Öneri: rulo omuzdaki torbaya ya da göğüs hizasına.
  - Ayrıca plan figürün "geriye bakması"nı istiyor; karede profil ve önüne bakıyor.
- A'nın yazısı "İKİNCİ KEZ OLMASIN". Senaryo A03 sözü "bir anlatıya göre" çekincesiyle veriyor. Kapakta tırnaksız ve çekincesiz duruyor; söz Aelianus'tan, doğrulanmış (K2).
- H'nin rozet bölgesinde iki sütun kenarı var (std 28). Bunlar nesne değil, arka plan. Rozet onları örter, bir şey kaybolmaz.
- G'nin görüntüsü en güçlü yüz karesi. Geçen bir vaatle (ör. H'nin yazısı) bu kareye taşınması denenebilir; aynı vaat sayılacağı için hunide ayrı aday yapmadım.

Fable (bağımsız, `../fable/son_okuma/izleyici_sentezi.md`): 1) B: küçük boyda en okunur, tek odak, vaat 0:04'te (zayıf yanı: bu kapakla gelen izleyici asıl konuya 4:21'de kavuşuyor). 2) A: başlıkla en iyi çift, B'den ayrı bir vaat, 0:13–0:28'de karşılanıyor (koşul: rulo kalkmalı, figür büyümeli; yapıldı). 3) H: en iyi figür ama başlığın "Kaçtı"sını tekrar ediyor, vaadi ilk 30 sn'de karşılanmıyor. Başkan gerekçeyi kabul etti: test çiftinin iki ayrı vaat olması ve ikisinin de kancada karşılanması.
