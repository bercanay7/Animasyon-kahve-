# RAPOR · SAHİP-1 (P001–P031, bölümler A–C)

Durum: 31 planın hepsi gerçek çizimle kaydedildi, yer tutucu kalmadı. Her plan ilk kareden hareket ediyor, eylemler planlar.json'daki sözcüklere bağlı (`PE`, `Wd`). Sözdizimi temiz, `kelime yok` uyarısı yok, `tools/alt_bant.js`: alt bant temiz.
Çizim süresi (mb=4, kare başına): en ağır P017 0,59 sn, P028 0,56 sn, P022 0,52 sn; ötekiler ≤ 0,5 sn (sınır 1,2 sn).
Denetim kareleri: scratchpad `s1/` (P0xx_0.20 / 0.80 ve sayfalar `sheet_*.jpg`).

## Ortak yardımcılar (`s1/cadir.js` → `window.s1ortak`)
- Görünümler `LK.*`: CHILD (sakalsız, düz kısa saç, headS 1.16), YOUNG (ince kısa sakal), MOTHER (sıcak ten), HOCA, EMP, DIO (sivri sakal, yeşil-gri şal), COMM (sakalsız, düz kısa saç), MAN1–3, WOMAN. Hepsinde `eyeLine` + `eyeS` .72–.78: beyaz göz akı yok; ağız düz.
- `stand` (ayakta, kollar bükük), `desk` (MAR.marcusDesk kopyası: görünüm/konum/el hedefi/preArm), `panel` (çerçeveli fresk panosu), `papyrusN` (MAR.papyrus kopyası: satırlar parametre, sağdan sarılma), `bundle`+`mangal` (kırmızı mühürsüz demet: koyu kordon düğümü), `horse` + `rider` (yandan yürüyen at, dizginde bükük kollar).

## Planlar
| Plan | Ölçek | Ne çizildi | Sözcük çapaları | Eksik / not |
|---|---|---|---|---|
| P001 | orta | Kapı C1 (MAR.cadir) | A01@Kandil kandil parlar, @yazıyor kalem iner, @kendine baş eğilir | Kapıdaki `P.t1` tanımsızdı (satır ilerlemesi NaN): plan sonuna bağlandı |
| P002 | yakın | Kapı Y (MAR.sceneY) | A02@Sakın / @Sezarlaşma (0,45 sn durur) / @boyaya | — |
| P003 | geniş | Kapı C2, kamera C1'den geride (z .96→.90) | A03@Marcus baş kalkar, @ihanet kanatlar şişer, alev eğilir | — |
| P004 | ayrıntı | Mangal, demete yakın kamera | A03@mektuplarını kor, @okumadan duman, @yok alev | Mühür yerine düğüm (P005 hassasiyeti ile tutarlı) |
| P005 | yakın | Alev demeti sarar | A04@Adlarını düğüm kararır (açılmaz), @istemeyecek kamera dumanla kalkar | Kırmızı yok |
| P006 | ayrıntı | Defter kenarı, kandil | A05@defterine el kalemi masaya bırakıp çekilir, @okuyan papirüs sağdan sarılır, kandil kısılır | Kalem elden masaya geçerken tek karelik kayma var (el çizimi kalemli); göze batmıyor |
| P007 | orta | Bugün: açık kitap, okurun eli (koyu kazak, yüz yok) | A06@Kendime sayfa çevrilir, başlık sayfası ΤΑ ΕΙΣ ΕΑΥΤΟΝ görünür; @nasıl kamera kalkar, sayfa papirüse döner, baskı çizgileri Yunanca satıra (I.1) dönüşür | El basit; telifli metin/kapak yok |
| P008 | geniş | Caelius'ta ev (fresk panosu, revak), kapıdan oda | B01@çocuk kamera kapıdan girer, @pelerini çocuk pelerini omzuna alır (açık kahve yün) | Künye HA 2.6 |
| P009 | orta | Oda: çocuk yerde, rulolar | B01@yatıyor oturuştan dirseğine yaslanır, pelerin bacaklara çekilir | Ölü okunmaz: baş kalkık, göz açık, rulo elde, dirsek yastıkta |
| P010 | yakın | Anne kapıda, post; küçük yatak | B02@yalvarınca anne eğilir, @post post yatağa serilir, çocuk oturur | Figürler değmez |
| P011 | orta | Hoca ve genç Marcus, rulo dolabı (yalnız yatay raf) | B03@armağan rulo iki elin arasında el değiştirir (eller değmez), @Epiktetos Marcus'un elinde açılır | Satırlar okunmaz iz |
| P012 | ayrıntı | Defterin ilk sayfası (I.1–I.5 başları, Leopold) | B04@unutmuyor kalem ilk satırı bitirir, @listesi kamera aşağı kayar, alt satırlar sırayla belirir | Alt satırların belirmesi zaman atlaması (bilerek) |
| P013 | geniş | Saray: yaşlı imparator sandalyede, genç Marcus, uzak görevli | B05@varisleri imparator bakışını Marcus'a kaldırır, @korkuyor Marcus geri adım, baş eğik | Taç/kutsama yok; künye HA 5.3–6 |
| P014 | orta | 161: Marcus sandalyede, defne kendi elinde | B06@161 çelengi başına koyar (dirsek yanda, kol bükük), @çocuk kamera yerdeki katlı pelerine iner | — |
| P015 | yakın | Teras, Marcus profil, arkada kent | C01@felsefe rüzgâr ruloyu kaydırır, Marcus başını kaldırıp kente bakar | Korkuluk dolu duvar (ızgara yok) |
| P016 | orta | Sokak panosu: kapılar, örtülü araba | C02@salgın kapılar sırayla kapanır, @arabalarla araba çekilerek geçer (walkScene) | Yük düz örtü, beden yok, tekerlek dolu (parmaksız); künye HA 13.3 |
| P017 | geniş | Tuna panosu: sallar | C03@kuzeyden sallar suya iner, @geçiyor ırmağın ortasında | Sırıklar aşağı, silah yok |
| P018 | orta | Meydan satışı, revak | C04@vergi sandık açılır boş, @süslerini alıcı kolyeyi kaldırır, @satışa Marcus döner (yön değişimi) | Kandil sönük (ikinci sıcak odak yok); künye HA 17.4 |
| P019 | geniş | Kapı R (MAR.sceneR) + ikinci vexillum ve duman | C05@Tuna kamera iter, @ordugâhlarda vexillum dalgalanır, yeni duman | — |
| P020 | orta | Dio masasında (fresk odası, kandil, rulolar) | C06@Dio kalemi ve başı kalkar, @zayıf sıva geçişiyle (MAR.plasterWipe) çadıra | Künye Cassius Dio 72.6 (geçişte söner) |
| P021 | yakın | Marcus pelerine sarınmış, ekmek, tas, kandil | C06@yiyor ekmekten parça koparıp göğüs önüne, @geceleri kapı aralığı lacivertleşir | Pelerin preArm ile gövdeyi sarar |
| P022 | orta | Ordugâh mahkemesi: Marcus, iki davacı (dağınık), katip | C07@davaları davacı tableti uzatır (bükük), @gün kandil yanar, gün kararır | — |
| P023 | ayrıntı | I. kitabın sonu, yer notu ΤΑ ΕΝ ΚΟΥΑΔΟΙΣ ΠΡΟΣ ΤΩΙ ΓΡΑΝΟΥΑΙ | C08@sonunda kalem son satıra iner, @Granua satır biter | Kaynak satır 00061 |
| P024 | geniş | Carnuntum panosu: taş kale, ırmak, tepeler | C09@Carnuntum kamera kaleye kayar, @Viyana geri çekilir, uzak tepeler | Harita yok |
| P025 | yakın | Masa köşesi: tabla-ayak arasında ağ, örümcek, kandil | C10@örümcek ipliğiyle iner | Ağ köşede, merkez kaçık, sarmal kırık (hedef değil) |
| P026 | orta | Dört pano: örümcek-sinek, avcı-tavşan, avcı-domuz, esir Sarmatlar | C11@sinek, @tavşan, @domuzu, @Sarmatları panolar sırayla aydınlanır, kamera kayar | Zincir yok; mızraklar aşağı eğik |
| P027 | yakın | Çadır, Marcus kalemi kaldırır | C12@soyguncu kalem donar, kandil kıpırdar | Ağız düz |
| P028 | geniş | Atlı Marcus ordunun önünde (pano) | C13@başında ordu yürür (walkScene), @kendini Marcus durur, kamera yaklaşır | At yürür, şahlanmaz; kol dizginde |
| P029 | orta | Ordu ırmağa doğru, vexillum | C14@bırakmıyor duran at yeniden yürür | — |
| P030 | yakın | İki rulo: eski (Epiktetos) üstte açılır, defterde XI.34 kopyalanır | C15@Epiktetos rulo açılır, @öperken kalem yazar, @öleceksin kalem durur | Kaynak satır 01015 |
| P031 | geniş | Saray bahçesi freski, çocuk siluetleri | C16@kaybetti siluetler birer birer solar, @Commodus kalan çocuk büyür → genç Commodus | Mezar/tabut yok |

## Simge taraması (tam boy kareler)
- Düzeltilen: P026 esir Sarmatlar karşılıklı ikişer duruyordu (burun buruna) → dağınık, çoğu aynı yöne. P022 iki davacı sırt sırta değiyordu → aralandı. P024 kale kulesinin tepesindeki flama kırmızı blok gibi okunuyordu → kaldırıldı. P021 ekmeğe uzanan kol öne düz uzanıyordu → ekmek yaklaştırıldı, kol bükük. P028 askerler ve at üst üste biniyordu → aralık ve derinlik verildi.
- Bilerek: P005/P004 demette kırmızı mühür yok (koyu kordon düğümü). P018 masadaki kandil sönük. P016 tekerlek parmaksız (haç yok). P011 rulo dolabında dikey bölme yok. P015 korkuluk dolu duvar.
- Bakılacak (başkan gözü): P009 yatan çocuk (baş kalkık, göz açık, rulo elde: canlı okunuyor bence); P025 ağ (köşeye kaçık, düzensiz; yine de "ağ" ikonu); P031 kalan çocuğun büyümesi (görünüm %55'te çocuktan Commodus'a geçiyor: tek karede küçük sıçrama).

## Başkana istekler
1. `MAR.sceneC1`: `P.t1` tanımsız (`lines` NaN, ilk satır çizilmiyor). Ben P001'de kopyaladım; MAR'da düzeltilirse yer tutucu da düzelir.
2. `MAR.sealedBundle`'daki pişmiş toprak mühür P005 hassasiyetiyle çelişiyor (kırmızımsı disk). s1ortak.bundle (düğüm) MAR'a taşınabilir; s3 SON seti de aynı demeti kullanacaksa tutarlı olur.
3. `s1ortak.horse/rider` ve `desk` (görünüm parametreli) MAR'a alınırsa s2 (ISYAN atlı haberci) ve s3 (DIO) da kullanabilir.
4. Timeline geçici: seslendirme kesinleşince P012 (liste belirme hızı), P028 (durma anı) ve P020 (geçiş) yeniden bakılmalı; hepsi sözcüğe bağlı, sabit saniye yok.
