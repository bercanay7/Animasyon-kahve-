# Theodora kapakları: rapor (13 Aralık 2026)

Dosyalar: `kapak_A.jpg`, `kapak_B.jpg` (1280×720, ikisi de 0,11 MB). Kod: `kapak.html` (film kitaplıkları film.html ile aynı sırada, yalnız okunur), `kapak.js` (iki kapağın kendi `ciz` işlevi: `kapakA`, `kapakB`), `kapak_bas.js` (Playwright + `gorsel/tools/sunucu.js`; 1920×1080 PNG, yazılı ve yazısız).
Yeniden basmak: `node biyografi/theodora/kapak/kapak_bas.js <klasör>`, sonra her PNG için `ffmpeg -i X_1920.png -vf scale=1280:720:flags=lanczos -q:v 2 X.jpg`.
Test kareleri depoya girmedi: `/tmp/claude-0/s/844321680690/scratchpad/kapak/test/`.

## İki vaat
Fable'ın notuna göre ("ilk karede mor kadın olsaydı tıklardım") iki kapakta da Theodora mor mantoyla var. Ayrıştıran şey figür değil, kapağın vaat ettiği olay.

| | A "SÖZ ONDA" | B "KAÇIŞ HAZIR" |
|---|---|---|
| Vaat | İktidar: erkeklerin odasında söz kadına geçiyor | Karar: kaçış yolu hazır, kadın ona bakıyor |
| Kompozisyon | A, B'yi etkiliyor: derinde tahtta Jüstinyen ve iki danışman başlarını ona çevirmiş, o önde | Ortadan başlamak: sırttan Theodora, pencerede limanda iskelesi inmiş tek gemi, ufukta duman ve sıcak gri yangın |
| Figür | Diz üstü, kare yüksekliğinin ~3/4'ü, odaya dönük; baş pencere ışığına karşı koyu, yüz yok | Mor mantolu sırt silueti, baş pencereye dönük, yüz yok |
| Vurgu sözcüğü | ONDA (mor) | HAZIR (mor) |
| Filmde karşılandığı an | P003: 7,4 sn mor manto, 8,7 sn başlar döner (kapak karesi ~9,2-9,6 sn) | P002: 2,7 sn gemiler, 4,2 sn `hazır`da iskele iner; P003 `kaçış` 5,8 sn |

Yazılar `baslik_kapak.md`'nin kapak adaylarından alındı. Önerilen test eşleşmesi aynı dosyadaki gibi: başlık 1 "532'de Ayasofya Yandı. Gemiye Biner miydin?" sabit, A ile B karşılaştırılır. İki yazıda da başlığın sözcüğü yok ("gemi" B'de bilerek kullanılmadı).

## Sistem
- Yazı sol üstte, figür sağda. Bebas Neue, fildişi `#F3EAD7`, 330 px (1080 ölçeğinde). 2 satır, 2 sözcük. Türkçe büyük harf `trBuyuk` ile basıldı; kapakta yabancı ad yok.
- Vurgu rengi Theodora'nın moru, karedeki tek renkli nesne (manto ve diadem taşı `rgb(124,58,150)`). Koyu zeminde okunsun diye yazıda aynı tonun açık değeri kullanıldı: `rgb(176,108,206)`.
- Oda filmin BİZANS seti (`BIZANS.oda`, `BIZANS.sutun`, `BIZANS.taht`). Pencere `G_pencere` (sahne_g), gemi `G_gemi`, figürler `theo()` (tam değer, takılı), `just()` ve `R.kisi(DAN)`. Işık havuzu odayı karartıyor; ışık figürün çevresinde.

## Test sonuçları (`araclar/kapak/test_seti.py`, `odak.py`)
| Ölçüm | A | B |
|---|---|---|
| Dosya | 1280×720, 0,11 MB | 1280×720, 0,11 MB |
| Harf yüksekliği | kare %21,5 (≥ %18) | aynı yazı boyu, %21,5 (araç Ç/Ş çengelleri yüzünden iki satırı tek kutu sayıp %47,8 yazıyor; ölçüm hatası) |
| 1. odak | x%62 y%29: Theodora'nın başı | x%67 y%33: Theodora'nın başı |
| Öteki tepeler | yazı (2./1. 0,84) | yazı (2./1. 0,97) |
| Yazı hariç en parlak bölge | x%55 y%38: başın hemen solundaki pencere ışığı | x%74 y%48: omzunun sağında pencerede su |
| Süre rozeti (x 1440-1874, y 829-1034) | boş: yazı 0 piksel, odak %0 | boş: yazı 0 piksel, odak %0,1 |
| Yazı/zemin farkı | +150 | +159 |
| 246×138 / 168×94 / 120×68 | yazı ve mor siluet okunuyor; 120'de "SÖZ ONDA" okunuyor, danışmanlar leke | yazı ve mor siluet okunuyor; gemi 168'de seçiliyor, 120'de leke |
| Gri değer | figür koyu siluet, pencere ışığı ve yazı açık | aynı; sol yarı koyu, yazı en açık |
| Koyu ve açık mobil akış | ikisinde de okunuyor | ikisinde de okunuyor |

Figür ile yazı arasında ≥ 30 px boşluk var (A'da yazı x ≤ ~630, figür x ≥ ~1080; B'de yazı x ≤ ~680, figür x ≥ ~1050).

## Hassasiyet taraması (`kanal/HASSASIYET.md`, tam boy)
- **Hale:** ilk taslakta A'da pencerenin kemeri başı tam ortalayıp çevreliyordu. Pencere sağa kaydırıldı; baş kemerin sol kenarında, eş merkezli değil. Diadem alında düz okre bant; başın üstünde parlak oval yok.
- **Terazi:** ilk taslakta B'de öndeki geminin eğik sereninin iki yanında iki küçük gemi kefe gibi asılı duruyordu (filmin Neon/Fable bulgusu). Arka gemiler kaldırıldı, tek gemi kaldı.
- **Haç:** gemide yatay seren yok, eğik latin seren var. Sütunlarda ve pervazlarda çapraz şekil yok. Jüstinyen'in tablionu yanda, yamuk.
- **Minare ve kubbe:** pencerede Konstantin sütunu ve kubbe yok; ufukta düz ve kırma çatılar var (532'de kubbeli Ayasofya yok).
- **Kan:** kırmızı leke yok. Yangın filmdeki gibi sıcak gri; karedeki tek doygun alan mor.
- **Siyah örtülü kadın:** Theodora mor mantolu; topuz ve diadem bandı okunuyor.
- **Yazı:** "SÖZ ONDA" ve "KAÇIŞ HAZIR" argo, vaaz ya da cinsel okuma taşımıyor; "dönme" türü tuzak yok.
- **Doğru bilgi:** iki yazı da filmin ilk 10 saniyesinde olgu kipiyle söylediğini yineliyor (gemiler hazır, konseyde söz). Konseyin ayrıntısı Prokopios'un anlatısı; film bunu G04'te çekinceyle veriyor. Kapakta çekince yazılamıyor (riskler).

## Riskler
- **Vaatler yakın olabilir:** iki kapakta da aynı kadın ve aynı mor var. Fark olayda: A'da başlar ona dönük oda, B'de gemi. Gılgamış'taki gibi ayrışmazsa B'nin figürsüz liman sürümü (`baslik_kapak.md` §5) yedek kalır. O sürümde mor yok, Fable notuna aykırı.
- **En parlak nokta figürün kendisi değil**, hemen yanındaki pencere ışığı (A'da başın solu, B'de omzun sağı). Odak tepesi yine başta; ikinci bir beyaz leke yok. Siluet ışığa karşı okunuyor.
- **B'de iskele tahtası küçük boyda seçilmiyor:** "hazır"ı gemi taşıyor, inmiş iskele taşımıyor.
- **Yazıdaki mor**, mantonun morundan iki kademe açık. Aynı ton ailesi, ama birebir aynı değer değil.
- **Filmle fark:** filmin kapak karesinde (P003, ~9,4 sn) manto yarı değerde ve oda açık sepya. Kapakta manto tam değerde (P006 imzası), oda kararmış. Kare filmden birebir alınmadı; filmin setinden yeniden kuruldu.
- **Başlık 1 ile ilk 30 sn:** "Ayasofya" adı filmde ~4:51'de geçiyor (`baslik_kapak.md` §7); kapak bunu değiştirmez.
