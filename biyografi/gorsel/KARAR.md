# Karar: biyografi serisinin görsel dili (12 Aralık; 12 tur)

**Seçilen dil: arşiv kolajı.** Her kare masaya yapıştırılmış kesik kâğıtlardan kurulur: sıcak arşiv paleti, her parçada ince açık kesim kenarı ve katman gölgesi, siyah kâğıttan kesilmiş koyu siluet figür (birleşik dış konturda fildişi kesim payı), tek vurgu rengi (film başına bir renk; giysi boyunda bir imza nesnesinde), belge zemini (silik okunmaz el yazısı), yer ve yıl için damga. Turların kaydı: `turlar/01`–`12` (Tur 7'den sonrası merkezin ve Fable'ın zenginlik okumasıyla: `turlar/07-fable-ve-merkez-okumasi.md`). Motor önerisi: `MOTOR_SECENEKLERI.md`. Araçlar: `ARACLAR.md`.

## 0. Tur 7–12: zenginlik katmanı (merkezin yeniden açtığı çalışma)
Başlangıç bulgusu (Fable ve merkez): dil Marcus ve Ölümsüzlük karelerinden belirgin yoksul. Ölçüt üç sabit kare oldu (532 açılış, saray içi, belge), her turda iki başvuruyla yan yana (`tools/zenginlik.py`). Son durum (`kareler/tur12/zenginlik_tur12.jpg`):

| kare | Ölümsüzlük P23 | Marcus C1_2 |
|---|---|---|
| 532 açılış | daha zengin | denk |
| saray içi | daha zengin | denk (bizde katman, doku, derinlik; onda tek sıcak odak ve karakterli figür) |
| belge | denk | (karşılaştırılabilir değil: yakın plan) |

Dilin yeni parçaları (her biri ilgili turun dosyasında):
- **Malzeme (Tur 7):**
  - kalın lifli kesim payı (figürde 11 px, mimaride ince ve soluk);
  - kâğıt lifi ve tram dokusu;
  - gerçek kamu malı malzeme: Met CC0, `VARLIKLAR.md`. Gravür gök, harita, el yazısı, mozaik taşı, 16. yy kadife.
- **Işık (Tur 7, 11, 12):**
  - plan başına tek ışık havuzu ve koyu ön plan çerçevesi;
  - figür gölgesi ışığın tersine düşer; zemin değeri sahneye göre değişir;
  - ateş için ikinci sıcak ton (`R.ates`);
  - siyah kâğıdın ışığa bakan kenarı yanar (`R.kenarIsik`);
  - kaynak parlar, hüzme ve toz (`havuz({ parla, huzme, kat })`). Havuz figür katmanından önce kesilebilir: figür koyu kalır.
- **Kit v2 (Tur 8):**
  - iç kesik çizgiler (kıvrım, yaka, kemer, yen, saç teli);
  - **el yok: yen (kol ağzı), gölge ya da kalem ucu**;
  - ayak etek içinde;
  - yaşla değişen etek ve başlık;
  - Bizans diademi + geniş mücevher yaka (`tac532`, `yaka`). Diadem bandı başın yuvarlağının içinde, taşlar vurgu renginde.
- **Derinlik ve kalabalık (Tur 9):**
  - 8 katman, `R.sis` ile atmosferik açılma;
  - `KALABALIK.serit`: kesik kâğıt şeritten kademeli kalabalık. Baş dalgası, profil burunları, eğik sopa, rüzgârla yatan meşale;
  - `BIZ.uzak` ufuk, `BSET.enfilad` iç içe odalar.
- **Renk (Tur 10):**
  - sıcak iç mekâna karşı tek serin alan (pencere göğü);
  - gerçek kumaş (kadife) ikinci renk;
  - dama döşeme.
- **Duruş (Tur 12):** zenginlik hedefi tuttu, getiri azaldı, fazlası tek odağı bozuyor. Kalan fark figür işçiliği; bkz. Açık kalanlar.
- Render 290 ms/kare dolayında (Tur 7 ölçümü). Senkron 532 açılışta 7/9 ±0,2 sn (`turlar/olcum/tur9_acilis_senkron.json`).

## Neden bu dil (Tur 1'de üç aday, aynı ses ve aynı sahne)
- **Küçük boyda en okunur:** 480 genişlikte figür/zemin ayrımı ve vurgu alanı en yüksek (P2: kolaj 61 px, sessiz film 45, baskı 30; son dille 721 px).
- **Döneme bağlı değil:** kâğıt ve mürekkep 532 Konstantinopolis'e de 1922 Prag'ına da uyar. Sessiz film her dönemi "1920'ler filmi" gibi okutuyor ve 4:3 kapı ekranın dörtte birini harcıyor; gazete tramı 480'de hare yapıyor, küçük vurguyu yutuyor ve Çernobil'in imzası.
- **Biyografinin malzemesi üslubun kendisi:** belge, ad, mühür, afiş, damga.
- **En hızlı ve en küçük:** ≈200 ms/kare (Tur 2 sonrası), 36 sn = 15–19 MB (baskı 117 MB).
- **Seriye yeni ve tutarlı bir yüz:** son videolarla (Ölümsüzlük sessiz film) karışmaz.

## Ölçütlere göre son durum (aynı ses, Tur 1 → Tur 5/6)
| Ölçüt | Tur 1 | Son |
|---|---|---|
| Senkron ±0,2 sn | %60 | %86–94 (dört test) |
| Ortalama mutlak fark | 0,12 sn | 0,01–0,05 sn |
| Donma / eylemsiz > 5 sn | yok / yok | yok / yok (en uzun 2,5–4,3 sn) |
| Ardışık aynı ölçek | yok | yok |
| İmza nesnesi 480'de | 24–61 px (toka) | 540–1780 px (atkı, pelerin) |
| Render | 867 ms/kare | ≈200 ms/kare |

## 1. Kurulum (her bölüm için)
- Sayfa: `test/tur5/kolaj.html` örnek. Yükleme sırası: `lib/core.js`, `araclar/hareket/hareket.js`, `lib/kisi.js`, `timeline.js`, `lib/cekim.js`, `lib/motor_kolaj.js` (`RESSAM = KOLAJ`, `KOLAJ.VURGU = 'rgb(…)'`), `lib/setler.js`, bölümün sahne dosyası.
- Plan: `plan(id, çapa, ölçek, (R, st) => {...}, { eylem: [{at, ad, roiW, p}], kam: [[at, {x,y,z,r}, eğri]], tr: {type: 'zaman', dur}, ust })`. Her plan kendi sözcüğe bağlı eylemlerini ve ölçüm bölgesini taşır.
- Render: `node /mutlak/yol/biyografi/gorsel/tools/render.js <sayfa> <çıktı.mp4> <ses.wav>` (parçalar iş bitince silinir). Ölçüm: `tools/planlar.js` (plan kareleri + 480 kopyalar), `tools/olc.py` (donma, eylemsiz süre, ölçek, vurgu alanı: `--vurgu=r,g,b`), `tools/senkron.js` (piksel senkronu).
- Yeni ses gerekmeden deneme: `tools/ses_kes.py <ad> <ilk> <son> [--proje=olumsuzluk|ran|…]` depodaki hazır çekimden kredisiz kurar.

## 2. Karakter kiti (`lib/kisi.js`)
- **Yaş sürekli bir sayıdır:** `yas` 0 (≈7) · .15 (≈12) · .3 (≈17) · .45 (≈25) · .6 (≈40) · .8 (≈60) · 1 (≈75). Değişen: boy, baş oranı, omuz, kambur, baş öne uzanması, saç kütlesi (kadın: küt → uzun → topuz → küçük topuz; erkek: saç çekilir, sakal büyür), yaşlıda baston. **Yaş geçişi** = `yas`'ı 1–1,5 sn'de değiştirmek (`out2`); sürerken başka eylem verilmez (Tur 2: tahtta yaşlanan imparator; genç gölgesi duvarda kalır).
- **Dönem kostümü** `donem`: `532` (kadın sütun elbise; erkek tunik + chlamys), `1600`, `1816`, `1870`, `1920`, `cubbe` (erkek, baldırda biter: kadın elbisesi okunmasın), `cocuk`. Başlık `sapka`: `tac`, `tac532` (kısa sarkan inciler), `fotr`, `bere`.
- **Poz:** `dur`, `yuru`, `kos` (`araclar/hareket` çözücüsü, ayak kaymaz), `otur`, `yatak` (bacaklar yorgan altında düz, üst gövde `egim` ile yastığa); kollar `kolO`/`kolA` = [omuz, dirsek], dirsek hep biraz bükük.
- **İmza nesnesi** `imza`: **giysi boyunda olmalı** (Tur 3–4 ölçümü): `atki` (omuz + bele inen uçlar), `pelerin` (gövdenin ARKASINDA, `arka` katmanı), `sal`; küçük nesne (`toka`, `bros`) yalnız yakın planda ikinci işaret. Ad ilk geçtiğinde siluet + imza nesnesi (yazı levhası değil); imza sözcükte karanlıktan ışığa çıkar.
- **El gösterilmez (Tur 8):** `KISI.yen` (kol ağzı; nesne yen ağızları arasında), gölge ya da kalem ucu. `KISI.el` yalnız arşiv için duruyor (yakın planda kaba).
- **Gerçek kişiye benzeyen yüz yok:** yüz çizilmez; profilde küçük burun/çene çıkıntısı; göz yok.
- Kit sayfaları: `kareler/tur2/kit_kadin_yas.jpg`, `kareler/tur2/kit_erkek_otur_532_el.jpg` (canlı: `kit.html?v=yas|erkek|donem|yuru|tur2`).

## 3. Zaman sıçraması geçişi: "yeni sayfa + yıl damgası"
- **Küçük sıçrama (plan içinde, ad ya da dönem değişimi):** adın sözcüğünde yeni çağ sayfası sağdan 0,35 sn'de kayar (`out3`), figürün giysisi değişir, yıl damgası 0,18 sn'de büyükten oturur; damga 112 px Bebas (480'de ≈28 px), ≤ 3 sn görünür. Figür aynı kalır (kimlik siluet + imza nesnesinden).
- **Büyük sıçrama (plan geçişi):** sessizlikte (0,6 sn) sayfa çevrilir (`tr: {type: 'zaman'}`), sonraki sözcükte damga basılır ("PRAG · 1922").
- **Kısa süre (gün, hafta):** yalnız küçük alanda (pencere, gök), ≤ 2 döngü/sn; bütün kare yanıp sönmez (eylemleri örtüyor ve saniyede 3'ü aşan geniş alan parlaklık değişimi ışığa duyarlılık sınırında).
- **Yıl yalnız kaynakta varsa** basılır; yoksa damgasız sayfa (Montez).
- Levha kullanılmaz. Örnek: `kareler/tur3/ozet_480.jpg` (1601 → 1816 → 1922).

## 4. Tempo kalıbı (ölçülmüş)
- **Plan:** ortalama 5,0–5,1 sn (3–9 sn aralık); ölçek sırası geniş → orta → (geniş) → ayrıntı → orta → yakın → geniş; ardışık aynı ölçek yok.
- **Sözcüğe bağlı eylem:** 10 sn'de 5–6 eylem; eylemsiz en uzun ≤ 4 sn (hedef ≤ 5).
- **Eylem eğrisi hızlı başlar** (`out3`, 0,2–0,5 sn); `io3` 0,3 sn geç görünür (Tur 1 ölçümü).
- **Kamera eylemden 0,35 sn önce durur ya da yavaşlar** (`once(at)`); kamera hareketinin kendisi eylemse eğrisi `out3` (`[at, {…}, E.out3]`).
- **Bir sözcük bir eylem; iki eylem arası ≥ 0,6 sn** ve aynı bölgede değil; uzun dönüşüm (yaş geçişi, akan yazı) sürerken ikinci eylem yok.
- **Eylem kadrajın içinde olur;** kadraj dışından kayan nesne geç okunur.
- **Renk olayı parlaklıkla gelir** (karanlıktan ışığa); eş parlaklıkta renk değişimi görünmez.
- **Her plan ilk saniyeden hareket eder** (yavaş yaklaşma varsayılan).
- **Kesme sözcükten ≤ 0,25 sn önce** iyi kurgudur.
- **İlk 30 sn** (`biyografi/ILK30_DERSLER.md`): ilk kare ilk cümlenin nesnesi, ilk 3 sn'de hareket ve tek odak, levha yok, yer/yıl tek damga.

## 5. Hassasiyet: bu turlarda yakalananlar (`kanal/HASSASIYET.md`'ye eklenmeli; dosya merkezin)
- Devrilip düşen insan siluetleri: ölüm/şiddet okunur. Kolajda "yok olma" = kesik kâğıdın sayfadan **kaldırılması**.
- Yere inen yatak eteği + yorgan: uzun örtülü sandık (sanduka). Yatakta sarkan kol: ceset. Eller göğüste.
- Uzun inci/boncuk dizisi (bizans tacı pendilia): tespih riski; 2 inciyle sınırlı.
- Düz tepeli sütun + duman: fabrika bacası (dönem hatası okuması); başlık + heykel.
- Yaprağı dökülen ağacın tepesinde kalan küçük top: direkte baş.
- Omuz hizasında öne uzanan düz kol (tomara, boş el): selam; kol bel/masa hizasında bükük.
- 532 için doğru bilgi: bugünkü kubbeli Ayasofya 537'de bitti; 532 siluetinde büyük kubbe çizilmez (Hipodrom, dikilitaş, bazilika çatıları).
- (Tur 7–12)
  - **İnce uzun sütun + tepede küçük kütle minare okunur:** Konstantin sütunu kalın porfir gövde, kaide ve heykel.
  - **Başı açık heykel + uzun asa ölüm meleği okunur:** asa yok.
  - **Bebas büyük harf yazıdır:** küçük "ş" küçük kalıyordu ("YAş"). Etiket ve damgada `toLocaleUpperCase('tr')`.
  - **Beyaz sivri alev dişi diş ya da bıçak okunur:** alev iki sıcak tonlu, yuvarlak dilli.
  - **Önde sık dikey korkuluk film şeridi okunur:** ön çerçeve çatı sırtı ya da kalabalık.
  - **Dikey giysi çizgisi + kemer haç okunur.**
  - **Köşeli düz tepe + nokta sırası ("Frankenstein başı", cıvata) okunur;** üç beyaz taş da "beyaz göz" okunur. Taç ve bant başın yuvarlağı içinde, taşlar renkli.
  - **Kalabalık + koni alev + binaya dönük sıra mum alayı ya da nöbet okunur:** alev yatık ve düzensiz, başlar farklı yönlere, sıra düzensiz, eğilme yok.
  - **Kadife madalyonu (dikey sap + halka) halkalı haç okunur:** kırpım dışı.
  - **Kazul (rahip giysisi) kumaşları malzeme olarak bile alınmaz.**

## 6. Açık kalanlar
- **Theodora'nın vurgu rengi:** imparatorluk moru (pelerin) mi, ilk karedeki yangının kehribarı mı? Tek renk kuralı ikisini birden taşımaz. Mor seçilirse alev açık kâğıt + ışık halesiyle verilir (Tur 3a: okunuyor ama zayıf). Karar senaryo tarafının (ilk kare ateş mi, kadın mı?).
- **Figür işçiliği (Marcus'a karşı kalan tek fark):** figüre yüz ayrıntısı ya da renkli giysi vermek dilin kendisini değiştirir. Dil şu an koyu siluet, göz yok, el yok. Merkezin ya da kullanıcının kararı; önerim:
  - siluet kalsın;
  - yalnız ana kişinin giysisinde vurgu rengi kumaş (gerçek malzeme dokusuyla) denensin.
  - El ve yüz için gerçek çözüm 3B manken yolu (`kanal/motorlar/manken-cizim.md`), ayrı karar.
- **Kalabalık** Tur 9'da kuruldu (Nika: yanan şehrin önünde üç kademe). Hipodromun içi (tribün + kathisma) ve kalabalığın içinden tek figüre iniş henüz sınanmadı.
- **Kadın 6. yy kostümü** yalnız kit sayfasında denendi (sahnede erkek imparator); Theodora'nın oturma/ayakta konuşma pozları ilk bölümde sınanmalı.
- **Fable izleyici okuması ve sessiz okuma testi** yapılmadı (bu çalışmada ajan açılmadı); kareleri plan listesini görmemiş biri okumalı.
- **Ses modeli karşılaştırması** (eleven_v4 / v3 / multilingual_v2) kredi ister: `ARACLAR.md`.
- **Müzik ve efekt** sınanmadı (testler yalnız anlatım sesiyle).
- Ortak çekim sistemi/ölçüm araçlarının bütün projeler için tek kitaplığa toplanması: kullanıcı kararı (`MOTOR_SECENEKLERI.md`).
