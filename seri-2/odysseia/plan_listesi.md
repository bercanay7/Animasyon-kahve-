# Odysseia: plan listesi ve K3 envanteri (17 Aralık 2026; taslak 4c)

Cümle → çekim eşlemesi oyun düzeyinde; cümle cümle bağ (kelime zamanı) seslendirmeden sonra `film.js`'te kurulur. Süreler ses tahmini (14,5 karakter/sn); sessiz planlar ayrı.
Durum: **var** (motorda çizili ve K0'da görülmüş), **uyarlanır** (parça var, plan kurulacak), **yok** (yazılacak).

## Sürekli öğeler
- **Sayaç frizi** (`dzSayac`): kancada tam kadraj; sonra üst köşede küçük şerit olarak her sayım cümlesinde geri gelir (C10, G11, H26, I15, J13, N10, R11, Z00). Omurganın görüntüsü.
- **Geçiş:** spiral dalga (var).
- **Kural:** kancada hiçbir plan 1,5 sn'den uzun hareketsiz kalmaz; gövdede donuk plan yok; ardışık iki plan aynı ölçekte olmaz.

## Oyun oyun
| # | Oyun (ID) | Süre | Çekimler | Levha | Motor | Durum |
|---|---|---|---|---|---|---|
| 0 | Kanca (K01–K05) | 7 sn + sessiz ~3 | sayaç söner, tek adam → haykırış yakın → dev kaya iki elde → boş sıralar geniş | yok (düz zemin) | `dzSayac`, `dzGemi`, `dzKiklop`, figür | uyarlanır: animatik `motor/deneme/kanca.html`; altı bulgu `uretim_plani.md` |
| 1 | Kal ya da git (A01–A13) | 54 sn | gece, sis, kuma oturan gemiler → tek gemi geçer → mağara ağzı (kuruluş) → içeride sepetler → yalvaran tayfa, dinlemeyen kaptan → dev girer, odun → kaya kapanır | L2 (sis), L3 (kuruluş), L4 (mağara içi), L5b (ağız, taş) | `dzMagara`, `dzKiklop`, `dzKoc`, tayfa kümesi | var; gece paleti L2 üstüne koyu kat (animatikte denendi) |
| 2 | Gemi nerede (B01–B14) | 52 sn | ateş yanar, dev adamları görür → soru-cevap (dev yakın / kaptan yakın, çapraz) → uzanan el, iki adam (gölgeyle, kadraj dışı) → uyuyan dev, kılıca giden el, duran el | L4 | `dzKiklop`, figür; el yakın planı | uyarlanır: el ve kılıç yakın planı yok. Ölüm üslupla: kavrama görülür, çarpma kadraj dışı ve gölgede |
| 3 | Kazık (C01–C10) | 42 sn | sabah, taş kapanır → zeytin gövdesi (ölçek: direk) → sivriltme, ateşte sertleştirme → kura → akşam, koçlar da içeri → sayaç: on iki → altı | L4 | sırık (kanca.html'de kaba), ocak (`dzMagara` ocak) | uyarlanır: sırık nesnesi motor kitaplığına alınacak |
| 4 | Şarap ve ad (D01–D09) | 36 sn | tas uzatan kaptan → içen dev (üç kez, hızlanan kurgu) → "Adım Kimse" (dipinto ΟΥΤΙΣ yazılır) → dev devrilir | L4 | figür, tas; `dipinto` | uyarlanır: tas nesnesi yok; dev "sırtüstü" yatmaz (ceset okuması): yana yığılır, başı kolunda |
| 5 | Kor uç (E01–E08) | 32 sn | köz, sırık ucu kızarır → dört adam kaldırır → kor uç yaklaşır (göz ile uç aynı karede değmeden; temas kadraj dışı, ışık ve ses) → haykıran dev, kaçışan adamlar | L4, koyu | sırık, kor ışığı | uyarlanır. Gerçekçi yara yok; cızırtı seste |
| 6 | Kimse (F01–F06) | 30 sn | dışarıda, kayanın önünde komşu devler (siluet, gece) → içeriden bağıran dev → giderler | L5b (dışarı) | `dzKiklop` × 2–3 (küçük, farklı duruş) | uyarlanır: eşit aralıklı özdeş dev sırası olmaz |
| 7 | Koçlar (G01–G13) | 75 sn | eşikte oturan kör dev, eli yoklar → koçları bağlayan kaptan → koç altında adam (yakın) → sırt yoklayan el → büyük koç, dev okşar (tek insani an) → dışarı → gemiye, kürekler iner | L5, L5b, L1 | `dzKoc({adam})`, `dzKiklop` oturur, `dzKurekci` | var (K0'da görüldü); oturan dev duruşu yeni |
| 8 | Ad (H01–H26) | 108 sn | açılan gemi, kıyıda dev → ilk seslenme → tepe doruğu, dalga geri sürükler → sırık, kürekçiler → **haykırış yakın planı** (yalvaran, kavrayan tayfa) → devin çağrısı → ikinci söz → **beddua** (dev denize döner; dua duruşu yok: bir el suda, öteki kayada) → Poseidon ışık ve dalga olarak (figür yok) → ikinci kaya → on bir geminin adası, sayaç tam | L6 (kaçış), L1 | `dzGemi`, figür yakın plan, `dzKiklop` + kaya (iki elde), `dzDalga` | **yok:** haykırış yakın planı ayrı çizim (kapak D+ da buradan). Kör göz yakın planda ayrıca çizilir |
| 9 | Tulum (I01–I15) | 64 sn | bekçi tulumu verir → dokuz gün, yelken ipi elde → İthaka'da ateşler → uyuyan kaptan → tuluma bakan tayfa → açılır, rüzgârlar (spiral çizgi) → küçülen kıyı → örtünüp yatan kaptan → kovulma | yok (deniz; L10 yerine motor) | **tulum, rüzgâr spirali, kıyı ateşleri** | yok: Aiolos sahnesi yazılacak (takvim: 22 Aralık'a) |
| 10 | Liman (J01–J14) | 47 sn | kürek, bitkinlik → dar liman, on bir gemi içeri → dışarıda bağlanan tek gemi → kayalıkların üstü devlerle dolar → kayalar, batan gemiler (sayaç on birini birden söndürür) → halat kesilir → tek gemi | L8 | `dzGemi` × 12, `dzSayac`; **Laistrygon siluetleri, kaya yağmuru, batış** | uyarlanır: L8 K0'da görüldü; batış ve devler yok |
| 11 | Uyarı (L01, L09–L12) | 24 sn | Kirke'nin adası (tek figür, ayakta, eli ufku gösterir; açık avuç değil) → sığırlar (uzak siluet) → bedduanın yankısı: kıyıdaki dev kısa geri dönüş karesi | yok | **Kirke figürü** (kadın, tek teknik: siyah figür, kil kazıma) | yok: kadın figürü `figure.js`'te denenmedi |
| 12 | Şarkı (M01–M10) | 46 sn | kemikli kıyı (uzak) → balmumu → direğe bağlanan kaptan → iki katlı friz: üstte duyan, altta çeken | yok | `dzGemiDirek`, `dzIpler`, `dzSiren`, `dzKurekci`, `dzSarki` | var (K0) |
| 13 | Boğaz (N01–N10) | 52 sn | boğaz: girdap ve kayalık → pruvada zırhlı kaptan, kayalığa bakar → herkes girdaba bakar → yukarıdan uzanan boyunlar, altı adam (siluet, yukarı çekilir) → altı boş kürek | L9 | `dzGemi`; **Skylla (altı boyun), girdap** | yok: Skylla yazılacak. L9'un oyuğu boş gösterilmez |
| 14 | Sığırlar (P01–P15) | 62 sn | ada, sığır sesleri → karşı çıkan Eurylokhos, yalnız kalan kaptan → yemin → ters rüzgâr, boş erzak → yürüyen ve uyuyan kaptan → kesim kadraj dışı: duman → uyanış → sürünen deriler, böğüren et (kaynağın kendi tekinsizliği; üslupla) | L10 yok → motor | **sığır, ada, duman** | yok |
| 15 | Yıldırım (R01–R11) | 40 sn | Helios ışık olarak (figür yok), Zeus bulut ve şimşek olarak → kara bulut → kırılan direk → yıldırım → dönen gemi, denize dökülenler (kuş benzetmesi: siluetler dalgada) → görünmez olurlar → omurga ve direğe sarılan adam → sayaç: on iki, bir, bir tahta | yok | `dzSimsek`, `dzBulutFriz`, `dzGemi`; **parçalanan gemi, sal/tahta** | uyarlanır |
| 16 | Kapanış (S01–S22) | 55 sn | ada, yedi yıl (tek plan, kıyıda oturan adam) → sal, fırtına → **denizden çıkan adam** (L1; ilk kancanın karesi) → kral sorar → ocak başında anlatan adam (S10) → **boş kürek sıraları** (S11–S11b) → direkteki adam, tek kare (S14) → başkasının gemisi, uyuyan adam → kuma bırakılır → uyanır → ev (L7 pencere), içeride yabancı siluetler | L1, L7; L11 yok → motor | figür, `dzPencere`; **sal, saray ocağı** | uyarlanır: sal ve ocak yok. Kuma bırakılan adam "yere yatık gövde" (ceset) okunmasın: kucakta taşınırken ve otururken gösterilir |
| 17 | Son (Z00–Z01) | 5 sn + bitiş ekranı | sayaç: on iki gemi izi, tek adam → boş kürek sıraları, soru | yok | `dzSayac`, boş sıralar | uyarlanır (kanca planlarının dönüşü) |

## Envanter özeti
- **Levhalar (10):** L1 kıyı, L2 sis, L3 kuruluş, L4 mağara içi, L5 ve L5b mağara ağzı, L6 kaçış kıyısı, L7 ev/pencere, L8 liman, L9 boğaz. Hepsi K0'da bağlı. **Eksik levha:** Helios adası (L10) ve ölüler kıyısı (L11) üretilmedi; ölüler ülkesi senaryodan çıktığı için L11 artık gerekmiyor. İstenebilecek yeni levhalar (Banana kotası ~22 Aralık, merkez üretir): Aiolos'un adası / açık deniz, Helios adası, saray ocağı. Hiçbiri zorunlu değil; motorda düz zeminle de kurulur.
- **Motorda var:** `dzSayac`, `dzGemi`, `dzGemiDirek`, `dzIpler`, `dzSiren`, `dzKurekci`, `dzSarki`, `dzKiklop`, `dzKoc`, `dzMagara`, `dzPencere`, `dzSimsek`, `dzBulutFriz`, `dzDeniz`, `dzDalga`, `dzDisk`, `dzLevha`, `dipinto`, figür (Odysseus görünüşü kilitli).
- **Yazılacak (öncelik sırasıyla):**
  1. Haykırış yakın planı (doruk; kapak D+ kaynağı): büyük ölçekli üst gövde, açık ağız, kavrayan eller.
  2. Kör göz yakın planı ve kaya (iki elde).
  3. Skylla ve girdap.
  4. Laistrygon limanı: kayalık üstü siluetler, kaya yağmuru, batış.
  5. Tulum ve rüzgâr spirali; kıyı ateşleri.
  6. Sığırlar, duman.
  7. Parçalanan gemi, tahta; sal.
  8. Kirke (kadın figürü), saray ocağı.
  9. Nesneler: sırık, tas, kılıç, halat.
- **Süre tahmini (motor işi):** sekiz yeni sahne; takvimde motor 22 Aralık'a kadar. Bugünkü hızla (K0'da sahne başına yarım gün) sıkışık: 1–4 animatikten önce, 5–8 animasyon haftasında (29 Aralık–2 Ocak) yazılabilir; animatikte düz yer tutucuyla gösterilir.

## Hassasiyet (plan düzeyinde; her plan karede yeniden bakılır)
- Ölüm sahneleri (B, C, J, N, R): kavrama ve sonuç görülür, darbe kadraj dışı ya da gölgede; yatık gövde yok; kan yakın planı yok.
- Dua duruşu yok (beddua: el suda ve kayada; yakarış: P08 yürüyen adam).
- Tanrılar figürle çizilmez: Poseidon dalga ve ışık, Zeus bulut ve şimşek, Helios disk.
- Direk + seren + bağlı adam: seren yok, kollar arkada (Sirenler K0 kuralı).
- Eşit aralıklı özdeş figür sırası yok (tayfa, komşu devler, Laistrygonlar): düzensiz küme.
- Kollar: öne-yukarı düz kol, açık avuç, başa giden el (asker selamı), tek başına kalkık yumruk yok.
- Başın ardında disk yok (hale); T biçimli direk ya da oturak sırası yok (haç).


## Animatik iskeleti (17 Aralık)
Plan → segment → sahne eşlemesi `film/plan.json`'da; durum ve eksikler `film/BENIOKU.md`'de. 74 planın 14'ü taslak yer tutucu.
