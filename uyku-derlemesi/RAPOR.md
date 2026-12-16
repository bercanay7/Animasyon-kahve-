# Uyku derlemesi: animasyon ve montaj altyapısı (rapor, 10 Aralık)

Dal: `uyku-derlemesi`. Bu rapordaki her bulgu iddiadır; kaynak mp4'ler gelince ve kulakla dinlenince doğrulanır.

## Ne yapıldı
| Dosya | Ne |
|---|---|
| `gecis.html` | Sayfa: `?g=G0..G6` geçiş, `?kapak=A|B` kapak. `window.renderAt(t)` sözleşmesi. |
| `lib/gece.js` | Sade gece motoru (yeni, küçük): lacivert gök, tohumlu yıldızlar (yalnız nokta), sıcak ay, yamaç, kaya, siluet figür (gövde sivrilen şekil, kollar ayrı yol, burunlu baş, kısa saç, göz yok), ateş/köz/kıvılcım. Yürüyüş `araclar/hareket` ile (basan ayak yerde sabit; yamaçta her bilek yamaca göre düzeltiliyor). |
| `lib/sahneler.js` | Yedi geçiş ve iki kapak. Her olay sözcüğe bağlı (`Wd('G1','balmumundan')`). Mevcut motorlar (vazo, gravür) gece siluetine uymadığı için kullanılmadı; yalnız `araclar/hareket` alındı. |
| `tools/zaman.py` → `zaman.json`, `lib/zaman.js` | Sözcük zamanı: silencedetect ile konuşma parçaları (ölçüm) + parçalara sözcük dağıtımı (DP; parça içinde harf sayısıyla orantılı, ±0,2 sn tahmin). |
| `tools/ses.py` | Klip sesleri `cikti/ses/G*.wav`: konuşma −18 LUFS'a, altında pad (RMS ≈ −40 dBFS, konuşmada 3 dB kısılır), G6'da uyku müziği + sönen ateş çıtırtısı. Kendi sentezimiz (numpy), telifli ya da indirilen ses yok. |
| `render.js` | 1920×1080, 30 fps, H.264 High CRF 18, yuv420p, BT.709 etiketleri, AAC 256k, ses dili `tur`; mutlak yolla başlatılır. Çıktı `cikti/gecis/G*.mp4` (depoya girmez). |
| `tools/montaj.py` | Derleme montajı (aşağıda). |
| `kesim.json` | Beş videonun kesim taslağı (aşağıda). |
| `tools/kapak_seti.py`, `kapak/` | İki kapak + küçültmeler. |
| `tools/hareket_olc.py` | Donuk plan ve keskin kesme ölçümü. |
| `tools/kare.js`, `tools/sunucu.js` | Kare alma ve yerel sunucu (kök: depo). |
| `.gitignore` | `*.wav` ve `uyku-derlemesi/cikti/` eklendi. |

Sıra: `python3 uyku-derlemesi/tools/zaman.py` → `python3 uyku-derlemesi/tools/ses.py` → `node /…/uyku-derlemesi/render.js` → `python3 uyku-derlemesi/tools/montaj.py --kaynak …`.

## Geçiş klipleri
Her klip: 1,5 sn baş + ses + 2 sn son; kendi içinde kararıp açılır (açılış 1,2 sn, kapanış 1,6 sn).

| Klip | Süre | Sahne | Kare |
|---|---|---|---|
| G0 | 18,34 sn | Yıldızlı gece, yokuş, dipte kaya; figür yokuştan kayasına iner. "kayasını her gün yeniden iten bir adam"da ay parlar, sis kalkar, figür elini kayaya koyar. | `kareler/G0_16_5.jpg` |
| G1 | 16,25 sn | Kaya yokuştan yuvarlanıp dipte durur ("yuvarlandı"); "Şimdi denizin üstüne bakalım"da görüntü yukarı kayar, yumuşak geçişle deniz; "bir baba ve oğlu"nda iki kanatlı siluet girer, yavaş kanat çırpar. | `kareler/G1_14_0.jpg` |
| G2 | 15,70 sn | Deniz yüzeyinde üç yassı halka kapanır, iki tüy suya iner; "Başka bir yerde"de geçişle pınar ve sazlar; genç **yüzüstü, dirseklerine dayanmış, bir baldırı havada**; "eğildi"de başı suya eğilir, yansıma belirir; "Bu kez su bir yüz gösteriyor"da yansıma netleşir. | `kareler/G2_12_5.jpg` |
| G3 | 13,77 sn | Yansımanın yakın planı; su kararır, geçişle karanlıktan yukarı çıkan yol ve ucunda soluk ışık; "Orfeus"ta lirli figür yürür, arkasında soluk ikinci figür; "arkasına dönmemeli"de başı yarı döner, geri gelir. | `kareler/G3_11_0.jpg` |
| G4 | 18,10 sn | Orfeus durur, "baktı"da geriye döner; "karanlıkta kayboldu"da ikinci figür geriye kayarak silinir; geçişle kandil ışığında kil tablet (soyut kama izleri), kamera yavaşça kayar; "Ona verilen sınav"da geçişle gece oturan figür, başı yavaşça düşüp kalkar. | `kareler/G4_9_5.jpg`, `kareler/G4_15_5.jpg` |
| G5 | 16,67 sn | Yan yatmış, başı bükülü kolunda uyuyan figür (nefes alır); "her gün başucuna bir ekmek"te ekmekler birer birer belirir (ilkler koyu, sonuncular taze), başucunda yığın olur; "Son hikâye"de geçişle dağ yamacında küçük ateş, "insanlara ateşi"de büyür. | `kareler/G5_9_5.jpg` |
| G6 | 158,20 sn | Ateş; ses biter (8,2 sn); alev ~85 sn'de köze, köz karanlığa iner, yıldızlar söner; son 10 sn tam karanlık ve sessiz. | `kareler/G6_8_0.jpg`, `kareler/G6_90_0.jpg` |

Toplam geçiş: 257,0 sn (4:17).

**Hareket ölçümü** (`tools/hareket_olc.py`, 10 fps): hiçbir klipte karanlık dışı 2 sn'yi aşan donuk aralık yok (en uzun: G6 1,9 sn, köz evresinde); tek kare sıçraması (> 6/255) hiçbir klipte yok (en büyük fark 4,4); flaş ya da keskin kesme yok.

## Ses (üretimden sonra düzey eğrisi)
| Klip | Konuşma | Miks | Müzik/pad medyanı | −60 dB üstü saniye |
|---|---|---|---|---|
| G0 | −25,4 → −18 LUFS | −17,4 | −42,3 dBFS | 18/18 |
| G1 | −25,3 → −18 | −17,7 | −42,4 | 16/16 |
| G2 | −27,3 → −18 | −20,2 | −43,3 | 15/15 |
| G3 | −25,5 → −18 | −16,9 | −42,6 | 13/13 |
| G4 | −24,8 → −18 | −18,8 | −42,9 | 18/18 |
| G5 | −25,2 → −18 | −18,4 | −43,8 | 16/16 |
| G6 | −27,5 → −18 | −27,5 | −32,3 | 141/158 (son 10 sn sessiz) |

Pad çok hafif (konuşmanın ~22 dB altı). G6 müziği: D majör pentatonik, yavaş ve zamanla seyrekleşen lir notaları, uzun yankı, altında pad ve ateş çıtırtısı; ses bittikten sonra kabarır (~−30 dBFS), 90. saniyeden sonra karanlıkla söner. Saniye saniye eğri `python3 uyku-derlemesi/tools/ses.py` çıktısında.

**Kulakla dinlenecekler:** pad ve G6 müziği uykuya uygun mu (yüksek notalar tiz mi?), çıtırtı rahatsız ediyor mu, geçişlerin −18 LUFS konuşması kaynak videoların konuşmasıyla aynı yükseklikte mi.

## Montaj (`tools/montaj.py`)
- Girdi: `--kaynak sisifos=… ikaros=… narkissos=… orfeus=… gilgamis=… prometheus=…`, `--kesim kesim.json`, isteğe bağlı `--srt orfeus=…`.
- Video ↔ geçiş sınırında 1,2 sn kararıp açılma (görüntü + ses); video içi kesimde 0,6 sn. Geçiş klipleri kendi içinde kararıp açıldığı için onlara ek kararma yok.
- Ses: her kaynağın tutulan aralığı R128 ile ölçülür ve doğrusal kazançla −18 LUFS'a çekilir (pompalayan loudnorm yok). Sonra bütün ses birlikte hafif kompresör (eşik −22 dB, oran 1,8, atak 25 ms, bırakma 350 ms) ve limiter'dan geçer; son ölçümle kazanç düzeltilir, tavan −1,5 dBTP (limiter 0,5 dB paylı).
- Prometheus'un son 240 sn'sinde görüntü yavaşça %60 kararır (siyah katman, alfa rampası), sonra 1,2 sn kararma ve G6'nın ateşi.
- SRT: her videonun SRT'si kesimlere göre kaydırılır (kesilen aralık düşer, sınırdaki kırpılır, 0,3 sn'den kısa kalan atılır), geçiş metinleri ölçülmüş ifade sınırlarından cümle cümle eklenir (satır ≤ ~42 karakter). Çıktı: `<çıktı>.tr.srt` ve `<çıktı>.cizelge.txt` (her parçanın derlemedeki başlangıcı: bölüm damgaları için).
- `--dogrula`: her kesim noktasından kare ve 6 sn ses örneği (`cikti/.montaj/dogrula/`).
- **Deneme:** sahte girdilerle uçtan uca çalıştı (testsrc2: 1080p30 ve sessiz 720p25 Orfeus, farklı düzeyde sinüsler, Narkissos'ta iç kesim, Prometheus'ta kararma). Çıktı 169,5 sn = plan; görüntü ve ses akış süreleri eşit; −18,0 LUFS; SRT doğru kaydı (kesilen aralıktaki altyazı düştü); kararma ölçüldü (parlaklık 126 → 89 → 56).
- Gerçek süre tahmini: ~66 dk 1080p yeniden kodlama, 4 çekirdekte `--preset medium` ile kabaca 40–70 dk.

## kesim.json (taslak; kaynaklar)
Saniyeler her projenin `timeline.js` CUES'u (cümle başı/sonu) + `senaryo.json` metni + `youtube.md` bölüm damgalarından. Yayımlanan süreler `timeline.js` DUR ile eşleşiyor, yani videoların başında ek giriş yok (varsayım; mp4 gelince `--dogrula` ile bakılır).

| Video | Tutulan | Çıkan | Gerekçe |
|---|---|---|---|
| Sisifos | 35,0–405,3 | 0–35 kanca (özet + soru), H04 yorum/veda, bitiş ekranı | Kanca ilk sahne değil; H01–H03 kapanış düşüncesi kalır. |
| İkaros | 0–320,1 | G09 "Yorumlarda yaz", H01 abone + Milton, bitiş ekranı | Kanca ("iki uyarı") hikâyenin kendi ilk sahnesi, kalır. |
| Narkissos | 32,9–496,0 | 0–32,9 kanca (izleyiciye soru), F11 yorum, F12 abone, bitiş ekranı | **Açık:** F05 "başta sorduğumuz soruya" der; kanca çıkınca gönderme boşa düşer. |
| Orfeus | boş | — | Senaryo, zaman çizelgesi ve SRT depoda yok; mp4 gelince doldurulur. `bitis` boşsa montaj videonun tamamını alır ve uyarır. |
| Gılgamış | 41,0–641,2 | 0–41 kanca (özet + "Sen de…"), H10 yorum, H11 abone, bitiş ekranı | **Açık:** H09 "o yabancının yerine geçti" kancadaki "yabancı"ya döner (H01 "kayıkçı" dediği için anlaşılır olabilir). |
| Prometheus | 0–1404,9 | M02 yorum, M03 abone + Sisifos, bitiş ekranı | Kanca zincirdeki Titan sahnesi ve Erhat'ın tanıtımı; B04 "Erhat'a göre" onsuz boşa düşer. **Açık:** G5'in son cümlesi ile A01 yakın. |

Bu kesimlerle tahmini toplam: 370 + 320 + 463 + Orfeus (~270) + 600 + 1405 + 257 (geçişler) ≈ 3.690 sn ≈ 61,5 dk.

## Simge taraması (`kanal/HASSASIYET.md` listesiyle; tam boy ve 320×180 küçük boy, her klipten saniyede bir kare, G6'da 8 sn'de bir)
| Klip | Bakılan | Sonuç |
|---|---|---|
| Hepsi | dört kollu yıldız (haç), başın arkasında yuvarlak ışık (hale), kalkık düz kol (selam), kalkık kol + ince koyu nesne (silah), kırmızı leke (kan), karikatür göz | Yıldızlar yalnız nokta. Ay hiçbir karede bir başın arkasına gelmiyor (G0, G2, G4, G5'te figürden uzak). Kalkık kol yok; G0'daki kol öne ve göğüs hizasında, kayaya dokunuyor. Kırmızı yok (ateş turuncu-sarı). Göz çizilmiyor (siluet). Temiz. |
| G1 | simetrik açık kanatlı kuş (amblem kartalı) | Kanatlılar yandan, kanatlar sırttan yukarı-geriye; simetrik önden görünüş yok. Temiz. |
| G2 | yüzüstü yaslanan figür (ceset), secde, halka tarama (hedef tahtası) | İstek gereği diz çöken figür yok. Genç yüzüstü ama göğsü dirseklerle kalkık, başı yukarıda, bir baldırı havada ve sallanıyor: canlı okunuyor. Halkalar en çok üç, yassı (1:6), düşük alfa, iki saniyede sönüyor; hedef tahtası okunmuyor. **İnsan gözüyle ikinci bakış önerilir** (Seneca K4: yüzüstü figür = ceset). |
| G3, G4 | uzun örtülü kadın (çarşaf/kefen), dik rulo + yatay kol (haç), ayaklı/asılı kandil | Evridiki soluk mavi-gri, diz boyu chiton, kolları ve bacakları görünüyor; siyah değil, sarılmış değil. Lir U çerçeve + üstte köprü: ortadan dikey çubuk yok, haç okunmuyor. Kandil yerde duran alçak pişmiş toprak kandil (asılı değil, ayaklı değil). Tablet çentikleri soyut kama izi, gerçek yazı taklidi değil. Oturan figür dizlerini sarmış, eğilme/secde yok. Temiz. |
| G5 | yatak + mumlar (ritüel), yerde düz uzanan beden (ceset), sıra hâlinde dik yuvarlak tepeli nesneler (mezar taşı) | Mum yok, yatak yok. Figür yan yatmış (kalça tümseği, başı bükülü kolunda), yavaş nefes alıyor. Ekmekler yassı somun, başucunda üst üste yığın (sıra değil). **Risk:** küçük boyda (Kapak B 168×94) uyuyan figür koyu bir yumru gibi; ceset okuması tam dışlanamaz. İnsan gözüyle bakılmalı. |
| G6 | çapraz iki odun (haç), kan, darağacı | Üç kısa kütük çadır biçiminde, çapraz değil. Temiz. |
| Kapak A/B | yazı tuzakları, Türkçe harfler | "UYKU İÇİN / MİTLER", "TEK SINAV: / UYUMAMAK": argo ya da vaaz okunuşu yok. İ'nin noktası ve Ç'nin çengeli 120×68'de de seçiliyor; SINAV noktasız I (doğru). |

## Kapaklar (`kapak/`)
- **A** `kapak/kapak_A.jpg` (0,06 MB): lacivert gece, sağda dağ yamacında küçük ateş, solda "UYKU İÇİN / MİTLER"; vurgu "UYKU" ateş turuncusu `#FF9A3C`, gerisi fildişi `#F3EAD7`, Bebas 206 px (büyük harf yüksekliği ≈ %20).
- **B** `kapak/kapak_B.jpg` (0,07 MB): yerde uyuyan Gılgamış ve başucunda ekmek yığını, solda "TEK SINAV: / UYUMAMAK"; vurgu "UYUMAMAK" altın `#E2B04F` = ekmeklerin rengi. Vaat: kolay görünen sınav + uyuyan adam (çelişki, sonuç saklı).
- Test seti: `kapak/test/kapak_{A,B}_{246x138,168x94,120x68}.png`, koyu akış taklidi `kapak/test/akis_koyu.png`. Süre rozeti bölgesi (sağ alt) boş.
- **Sapma (tek satır):** B'de önerilen "UYUMAMASI GEREKİYORDU" yerine "TEK SINAV: UYUMAMAK": 11 harfli "GEREKİYORDU" figürle aynı karede %18 büyük harf yüksekliğine sığmıyor (≈ %14'e düşüyordu); anlam aynı (G4'ün cümlesi: "Ona verilen sınav ise yalnızca uyanık kalmak").
- Yapılmayanlar: odak ısı haritası (`araclar/kapak/odak.py`), rakip akış testi, açık mobil akış ve TV boyu.

## Tavsiyeden sapmalar (neden)
- **G0:** figür kayayı itmiyor, yokuştan inip elini kayaya koyuyor. Kaya yokuşun dibinde ve figür yokuştan iniyor; yukarı itmek için kayanın öbür yanına geçmesi gerekirdi (ani dönüş). İnişin kendisi Camus'nün "dönüş yolu", Sisifos videosunun kapanışıyla da uyumlu.
- **Plan ölçeği:** geçişlerde figürler çoğunlukla geniş planda küçük (uyku: sakin, yavaş); yakın plan yalnız G3 başı (yansıma) ve G4 tablet.
- **Geçiş içinde yumuşak geçiş:** mekân sıçramalarında 1,8–2 sn çapraz geçiş + hafif kararma; aynı mekânda kesme yok (zaten kesme kullanılmadı).
- **Tek çekim seslendirme** (önceden kayıtlı, `uretim_plani.md`).

## Açık kalanlar
1. Kaynak mp4'ler gelince `montaj.py --dogrula` ile her kesim noktası gözle ve kulakla doğrulanır; Orfeus'un `kesim.json` alanları ve SRT'si doldurulur.
2. Narkissos F05 ve Gılgamış H09 göndermeleri (kanca çıkınca): kulakla karar; gerekirse `baslangic` 0.
3. G5 son cümlesi ile Prometheus A01'in yakınlığı: kulakla karar.
4. Sözcük zamanları yaklaşık (Whisper yok): görüntünün sözcüğe oturuşu render'da bir kez izlenmeli (özellikle G1 "baba", G2 "eğildi", G4 "baktı").
5. Yüzüstü genç (G2–G3) ve uyuyan figür (G5, Kapak B) için insan gözüyle simge bakışı; Fable izleyici okuması isteğe bağlı.
6. −18 LUFS hedefi uyku için tartılacak (plan: "daha düşük hedef tartılır"); `--hedef` parametresiyle değişir.
7. Kapak testleri: odak haritası, rakip akış ("uyku için hikayeler" araması), TV boyu.
8. `cikti/` klasörü (klipler 37 MB, sesler) depoya girmez; teslimde Drive'a.
