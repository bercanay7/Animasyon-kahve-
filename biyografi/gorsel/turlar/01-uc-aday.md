# Tur 1: üç aday dil (12 Aralık)

## Ne denendi
- **Ses:** `olumsuzluk` B06–C02 (62,9–99,2 sn; 36,3 sn), depodaki Emrullah çekimlerinden kredisiz kuruldu (`tools/ses_kes.py`: `olumsuzluk/tools/build_vo.py` karalama kopyasında çalıştırıldı, zaman çizelgesi depodakiyle bayt bayt aynı çıktı, aralık kesildi). Zaman çizelgesi `test/tur1/timeline.js`.
- **Sahne bir kez yazıldı** (`lib/sahne_tur1.js`), üç motor kendi boyasıyla bastı (ressam sözleşmesi, `lib/cekim.js`). Böylece fark sahneden değil üsluptan geliyor. Figür üçünde de aynı karakter kiti (`lib/kisi.js`).
- **Plan listesi (6 plan, ölçek sırası):** P1 geniş (Prag tepesi, hekim kuleye: `hekimi` yürüyüş, `kuleye` pencere yanar, `attırıyor` kapı kararır) · P2 orta (Elina tomarı alır `alıp`, kaçar `kaçıyor`) · P3 ayrıntı (tarif; `kırılıyor` mühür çatlar, `imparator` taç gölgesi) · [zaman geçişi sessizlikte] · P4 geniş (yola düşer; gökyüzü gün/gece döner) · P5 orta (zaman şeridi: Elina yerinde yürür, çağ arkadan akar; her adda zemin ve giysi değişir, o yaşlanmaz; ad etiketi) · P6 ayrıntı (üç belge, `E` ve `M` damgası, `üç yüz yıl`da kamera geri çekilir: belge yığını).
- **Adaylar:**
  - **A arşiv kolajı** (`lib/motor_kolaj.js`, yeni ressam, Canvas 2B): her katman ayrı kâğıt parçası (doku + katman gölgesi), siluet siyah kâğıttan kesilmiş (birleşik dış kontura fildişi kesim payı), sıcak arşiv paleti, kehribar vurgu; zaman geçişi: yeni sayfa sağdan kayar.
  - **B sessiz film** (`olumsuzluk/lib/sessiz.bundle.js` içe aktarıldı, `lib/motor_sessiz.js` hattı uyarladı): Redraw + FilmPost, 4:3 kapı, kehribar tek renk, kare kayması, 15 kare/sn; zaman geçişi: iris.
  - **C tek renk baskı** (`cernobil/lib/baski.js` içe aktarıldı, `lib/motor_baski.js`): ton plakası tram, siluet düz mürekkep, bakır renk plakası; zaman geçişi: merdane.

## Kareler
- Telefon boyu karşılaştırma (sütunlar A · B · C): `kareler/tur1/karsilastirma_P1-P3_480.jpg`, `kareler/tur1/karsilastirma_P4-P6_480.jpg`
- Her plandan tam kare ve 480 kopyası: `kareler/tur1/{a,b,c}/P1..P6.jpg`, `P*_480.jpg`
- Videolar (depoya girmez): karalama klasöründe `tur1_{a,b,c}.mp4`.

## Ölçümler
Araçlar: `tools/render.js` (süre), `tools/senkron.js` (piksel senkronu: ölçüm kipinde gren yok, kamera eylem anında sabit; bölge eylem anındaki ekran konumu), `tools/olc.py` (donma, eylemsiz en uzun süre, ölçek sırası, 480'de vurgu alanı, gri kontrast).

| | A kolaj | B sessiz film | C baskı |
|---|---|---|---|
| Render (ms/kare, tek işçi eşdeğeri) | 867 | 760 | **376** |
| Dosya (36 sn, CRF 18) | **19 MB** | 77 MB | 117 MB (tram kodlayıcıyı şişiriyor) |
| Senkron ±0,2 sn içinde | 9/15 | 8/15 | 10/15 |
| Ortalama mutlak fark | 0,12 sn | 0,16 sn | 0,10 sn |
| Donma (1 sn arayla, eşik 0,6) | yok | yok | yok |
| Eylemsiz en uzun süre | 4,32 sn (P3) | aynı | aynı |
| Vurgu alanı 480'de, P2 / P5 (toka) | **61 / 24 px** | 45 / 26 px | 30 / 10 px |
| Gri kontrast (std, P2) | 36 | 76 | 68 |

Senkron sapmalarının çoğu üç motorda aynı: sahne kaynaklı (aşağıda). Motor farkı: B'de küçük gri figürün yürüyüşü +0,40 sn geç görünüyor (düşük kontrast); C'de P4'te yürüyüş görünmedi (tram küçük figürün hareketini yutuyor).

## Bulgular (puansız; sert)
**Sahne (üç adayda ortak, Tur 2'de düzelir):**
1. **Yavaş başlayan eğri geç görünüyor.** Kamera geri çekilmesi (`üç`) ve taç gölgesi (`imparator`) +0,27…+0,33 sn geç: `io3` ilk 0,3 sn'de neredeyse kıpırdamıyor. Kural: eylem eğrisi hızlı başlar (`out3`), görüntüye kadrajın İÇİNDE girer; kadraj dışından kayan nesne geç okunur.
2. **İki eylem 0,32 sn arayla** (`alıp` 7,44 ve `kaçıyor` 7,76): ölçüm `kaçıyor`u "erken" buluyor çünkü kol hareketi bölgeye taşıyor; izleyici için de iki ayrı eylem okunmuyor. Bir kelime, bir eylem; arada ≥ 0,6 sn.
3. **Kamera eylemi örtüyor:** P3'te kamera tam `kırılıyor`a doğru yaklaşırken mühür çatlıyor; serbest kamerada (render) çatlama ölçülemedi bile. Kural: kamera eylemden 0,3 sn önce durur ya da çok yavaşlar; eylem sabit kadrajda olur.
4. **Zayıf eylemler:** ağacın mevsimi (yavaş sinüs) ve P5'te baş harflerin renk değişimi (`baş harfler`) hiçbir adayda görünmedi. Küçük alan + yumuşak geçiş = görünmez.
5. **P2'de omuz hizasında düz uzanan kol** (tomara uzanırken): "havaya kalkmış düz kol (selam)" okuması riski; ayrıca el masaya değil havaya uzanıyor. Kol aşağı ve dirsekten bükük uzanmalı, tomar göğse çekilmeli.
6. **Tomar ilk hâlinde beyaz elips:** tabak/yumurta okundu; kapsül + bağ olarak düzeltildi (render bu düzeltmeyle).
7. **1870 kabarık etek** yürürken arkada yumru: 480'de "karın" okumasına yakın; küçültüldü, yine de dönem eteği yürüyüşte en zayıf parça.
8. **P1 figürleri** (170 px) 480'de 42 px: muhafız ile hekim ayırt edilmiyor (cübbe kadın elbisesi gibi okunuyor). Erkek cübbesi ayrı biçim ister (düz, geniş omuz, belsiz).
9. **Zaman şeridi (P5) çalışıyor:** çağ değişimi (sivri çatı → sütun → gaz lambası) ve ad etiketi her adayda tek bakışta okunuyor; Elina'nın yaşlanmaması fikri görüntüye oturdu. Ama yıl yalnız ilk adda var (Montez'in yılı kaynakta yok, uydurulmadı).

**A kolaj:**
- Artı: 480'de figür en net (fildişi kesim payı zeminden ayırıyor; gri kontrast düşük olmasına rağmen figür/zemin ayrımı en yüksek), vurgu en büyük (P2 61 px), dosya en küçük, yeni bir seri kimliği; "belge, mektup, mühür, ad" biyografinin kendi malzemesi.
- Eksi: **en yavaş** (867 ms/kare: katman başına 8 yönlü kesim payı + gölge); kolaj kimliği zayıf: düz vektör "kâğıt resim" gibi, arşiv dokusu (yırtık kenar, harita, belge zemini) yok; zemin paleti düz ve kahverengi, gece/gündüz farkı az.
**B sessiz film:**
- Artı: kanalın tanıdık dili, film dokusu canlı (donma riski yok), iris geçişi dönemi kendiliğinden söylüyor.
- Eksi: 4:3 kapı yatay alanın dörtte birini kullanmıyor; figür koyu değil orta gri (çekim filmi soldurur: "koyu siluet" ilkesi zayıflar); 480'de en düşük figür ayrımı; seri, son video Ölümsüzlük'le aynı görünür; 1600'den 1922'ye her dönem "1920'ler filmi" gibi okunur (biyografi farklı yüzyılları gezecek).
**C baskı:**
- Artı: en hızlı (376 ms/kare); merdane geçişi zaman sıçramasını iyi söylüyor; ton yapısı net.
- Eksi: 480'de tram hareli (P1, P4, P6 zeminleri benek), küçük vurgu kayboluyor (toka 10 px), dosya en büyük (117 MB/36 sn), gazete baskısı Çernobil'in imzası; 6. yüzyıl Konstantinopolis'e gazete tramı dönem olarak yanlış sinyal.

## Seçim: A (arşiv kolajı), koşullu
Gerekçe: biyografinin en önemli iki ölçütünde (küçük boyda kişi ve imza nesnesi okunur mu; kimliği taşıyan tek renk görünür mü) A önde; dönemden bağımsız (kâğıt ve mürekkep her yüzyıla uyar), seriye yeni ve tutarlı bir görünüm veriyor; biyografinin malzemesi (belge, ad, mühür, harita) üslubun kendisi. Koşullar (Tur 2'de sınanır): (1) kolaj kimliği güçlenmeli (yırtık kâğıt kenarı, belge/harita zeminleri, damga), (2) render süresi düşmeli (hedef ≤ 500 ms/kare), (3) sahne bulguları 1–8 düzelmeli.

## Sonraki tur (Tur 2)
- Kolaj motoru: kâğıt kenarı (yırtık, ince açık kenar), belge zemini, yıl damgası; kesim payının hızlandırılması.
- Karakter kiti: kol koreografisi (uzan → al → göğse), erkek cübbesi, yaş geçişi planı (yaşlanan imparator), 6. yüzyıl kostümü (Theodora sınaması için).
- Zaman sıçraması: yıl tek bakışta okunsun (damga ≥ 120 px, ≤ 1,5 sn).
- Tempo: eylem eğrisi `out3`, kamera eylemden önce durur, bir kelime bir eylem.
- Ses: `olumsuzluk` B01–B05 (yaşlanan imparator, "on altı yaşında", bir haftalık ateş: yaş ve kısa zaman sıçraması).
