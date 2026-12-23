# Katalog: eldeki levhalar, parçalar, işlevler

Koordinat: `levha('levha')` dünyası gerçek levhanın pikseli (resmin içi 700..3870 x 700..4075); baskılar (156v, 162v, 164v, 166r, 170r, 178r) 1x baskı pikseli (~1055x1412). Geniş plan için `cerceve.genis(ad, kam)`: aynı kam, uzaklaşınca çerçeveli hâli.

## Merkezin notları (önce bunu oku)
- **At:** `from at import at, mizrak`; `yer = at(K, kam, bakis=SAG|SOL|BIZ, kirp=, bas=, ac=, gozler=)` gerçek levhadaki atı tek çağrıda oynatır. Gerçek levhanın üstünde başını oynatıyorsan `ard=True`. Mızrak sahnenin gerektirdiği yerde `mizrak(K, kam, ux, uy, rot)`. Kapağın karanlığında iri gözler: `delik.delik_goz(K, kam, L, bakis, kirp, a, ac=)` (örnek: s_M.py).
- **Portreler** `portre.py`: `sinon, priamos, laokoon, yeri, soz_agzi, surgu, uzanan, bas`. Portre arkasında zemin: koyu lacivert mine `K=kara(); K[0][:]=(.10,.045,.03)` ya da bulanık levha. Rahibin şapkasındaki kırmızı taşın ortasında kavisli parıltı var; çok yakın planda hilal gibi okunabilir, taşı kadrajın dışında ya da küçük tut.
- **Atın içi:** `ic2.py` (yeni, miğferli). Yoksa `ic.py` aynı arayüzle.
- **Temiz levha:** `levha('levha_z')` gerçek levhanın bütün figürleri silinmiş hâli (kale, deniz, çiçekli çayır); kalabalık `l_kisi_*` bunun üstünde oynar. `levha('levha')` figürlü özgün.
- **g_ parçaları** (166r) yalnız 166r zeminlerinde durur, gerçek levhada çıkartma gibi kalır.
- **Ses halkası** `oyun.halka`, halat `oyun.ip`, toz `oyun.toz`, hazırlıklı geçiş `oyun.vur/gec`, canlı figür `oyun.kisi`.
- Geniş plan: `cerceve.genis('164v', kam)`; önce `python cerceve.py AD` ile çerçevelisi kurulmuş olmalı (merkez kurar).
- **Hazır modüller (her birinin baş açıklamasını oku):** `masal.py` (altın masal; hazır sahneler firtina, tapinak, kiz, kahin, gunler, nefes, ip, sazlik, yelken, ev), `ates.py` (alevler), `ay.py` (gece göğü, pencereler, ay yolu), `y_deniz.py` → `levha('y_deniz')` (su düzeyinden deniz, ufukta Tenedos), `kal_bilgi.py` (kalabalık kesiklerinin göz yerleri: `parca('l_kisi_18_bas').j['goz']`).
- **Kalabalık:** `l_kisi_*` (gerçek levhadaki kişiler, bazılarının başı ayrı: `_bas`), `x_kisi_*` (aynı ustanın Met levhalarından kadın, çocuk, yaşlı). `l_bekci` ipi tutan çoban. Kimin ne olduğunu `ls ../parca/l_kisi_*.png x_kisi_*.png` ile listeleyip mor zemine dizerek gör.
- **156v, 162v** levhaları ve `k_*`, `y_*` parçaları hazır; ekiplerin yazılı raporu birazdan bu dosyaya eklenecek.


## levha: at ve karnı

**Zeminler**
- `ic (atın içi)`: Kendi dünyası 1920x1080 birim. Tahta karın, kapağın dört kenarından sızan ışık, dokuz adam (istenen yedi sekizdi; dokuzuncusu arkada, küçük). — Bütün kare kam=(960,540,1). Gözlerin ortası: suclu 1290,632 · asker 596,606 · usta 280,584 · reis 1672,560 · bitias 556,292 · genc 846,350 · basli 1150,322 · yarali 1452,312 · kaptan 1004,470. Kapak köşeleri 812,836 / 1098,828 / 1200,990 / 716,1002. Aralıktan dışarı çıkış: (965,832), z=26'ya kadar bakıldı. Kılıcın kabzası 1012,1022. Yüzlere en çok z=2'de baktım.
- `levha üstünde at`: Özgün levha + at(). Atın dışındaki mızrak sapı levhada boyalı kalır. — Bütün at (1890,3010,.57) · yüz (1720,2500,2.4) · iki göz tam ekran (1745,2370,8) · kapak (2010,3030,3.6) · sağrı ve mızrak (2260,2700,2.6). Bize bakarken yakın bebeğin ortası 1692.3,2361.7, uzak bebeğin 1810.1,2379.6; gözün içine girişin hedefi bu. Mızraksız ya da yer değiştirmiş at için levha_z gerekir; baktığımda piramidi henüz yoktu.

**Parçalar**
- `l_at`: Bütün at, 2x. Mızrak, karnına değen el ve şapkanın örttüğü sağrı silinip mine ve taramayla tamamlandı; kapak kapalı. — Mil 1800,3870 (ön ayakların arası). Gövde sola dönük, yüz üç çeyrek sağa. Kapladığı yer x 1356-2376, y 2131-3934. Gözler: yakın 1702,2365, uzak 1820,2380. Gövdeye en çok z=2,6'da baktım, çok ötesi yumuşar.
- `l_at_bas`: Baş ve kulaklar, 8x, özgün bakışlı gözler içinde — Mil ense 1612,2290. Tek başına koyma, at() ya da at_yuz() ile çiz.
- `l_at_govde`: Başsız at, 2x; boynun arkası tamamlanmış — Mil 1800,3870. Boyun yakınında üstüne l_at_boyun (4x, mil ense) gelir; at() bunu kendisi yapar.
- `l_at_ard`: Özgün levhada başın arkasındaki giysi ve toprak (uydurma dolgu) — Yalnız at(..., ard=True) içinden kullan; tek başına kenarı ve içi çirkin.
- `l_at_delik`: Kapağın yeri: simsiyah açıklık, kenarında tahta kalınlığı, 4x — Mil 2004,2937. Köşeler: 1908,2964 / 2102,2916 / 2097,3088 / 1844,3171.
- `l_kapak`: Kapalı kapak, iki halkasıyla, 8x — Mil 2004,2937. Açılırken yerine l_kapi (halkasız), l_halka ve l_kapak_ic (tahta iç yüz) girer; kapak() yönetir.
- `l_mizrak`: Bütün mızrak, 3x. DOSYA BENİM DEĞİL: portre_kes.py 21:06'da benimkinin üstüne yazdı. — Onunkini bıraktım, çünkü l_laokoon_kol ile aynı mızrak. Mili sapın ortasında (2570,2391). Uç 2134,2874, kök 3104,1800. Görevdeki 2200,2790 ucun gövdesi. Ucundan yerleştirmek için at_kapak.mizrak() kullan.
- `l_el`: Karna değen el, 8x — Mil bilek 2164,3184. İşaret parmağı sola, 2086,3193'e uzanır. l_at'ta bu el yok.
- `i_* (suclu, asker, bitias, yarali, reis, usta, genc, basli, kaptan) + i_b_* + i_pala + i_zemin`: Atın içindeki dokuz adamın gözsüz yüzleri, beş gövde, kılıç, tahta karın — Yalnız ic.ic() kullanır, elle koyma.

**İşlevler**
- Hepsi /tmp/claude-0/s/168265060195/scratchpad/truvawt/truva/film/ altında.
- at.py: from at import *; yer = at(K, kam, x, y, sc, rot, bakis=SOL, kirp=0, bas=-.1, ac=0, gozler=0). Atın tamamı tek çağrıda. bas: başın dönmesi, - yukarı, + aşağı, sınır ±.12. ÖZGÜN levhada at kendi yerindeyken bas oynuyorsa ard=True ver. yer((x,y)) atın üstündeki noktanın yeni dünya yerini verir.
- at_goz.py: at_yuz(K, kam, bakis=SAG|SOL|BIZ|(bx,by), kirp=0..1). bakis -1..1 (sağ +, aşağı +); özgün bakış SAG=(.6,.3). bebek(bakis,'a'|'b') bebeğin ortasını verir ('a' yakın göz).
- at_kapak.py: kapak(K, kam, ac=0..1, gozler=0..1, bakis=(-.6,.2)). Üstteki halkalardan yukarı açılır, açıklıkta dört çift göz belirir. mizrak(K, kam, ux, uy, rot): ucu (ux,uy)'ye oturur, rot uç çevresinde titreme.
- ic.py: F = ic.ic(t, olay=[(0,'dinle'),(ses+.10,'suclu'),(t2,'biz')], ses=1.62, isik=1, serit=1, aci=None, karanlik=0, salla=1, kam=(960,540,1)); BGR float döner, sonra bitir(F, i). ses: kılıcın kapağa çarptığı an (.20 sn önce düşmeye başlar). karanlik=1: yalnız göz akları. salla=0: at durunca. Hedef 'kapak', bir adamın adı ya da (x,y) de olabilir.
- Açılış önerisi: karanlik 1'den 0'a, ses gelmeden en çok .3'e insin; .8'de dönen gözler telefonda zayıf okunuyor, 0'da açık.
- Gözler ortak goz() ile değil ic.boya_goz ile çizildi: fırça çizgisi, kapak kıvrımı ve burun yönü için.
- Süre: ic karesi yaklaşık 1-2,5 sn işlemci. At gözü yakında, bakış değişen karede 0,3-1,3 sn; bakış aynıysa saklanır.
- Üretim: at_yap.py (maske, temiz, tara, bas8, bas, govde, kapak, el, ard), ic_buyut.py, ic_yuz.py, ic_beden.py, ic_zemin.py, at_firca.py.
- Ortak kes.py'deki tabaka() OpenCV 5'te yazı satırında düşüyor; yerine at_tabaka.py yazdım.

**Zayıf yerler (kadraja sokma ya da küçük tut)**
- Atın içi gerçek Limoges minesi gibi durmuyor: yüzlerin yumuşak gri ışığı dijital resme kaçıyor. Kompozisyon ve bakışlar çalışıyor, malzeme hissi hedefin altında. Klasörde ic2_boya.py ile yeni bir içerisi yapılıyor; s_A.py, ic2.py varsa onu, yoksa benimkini kullanıyor.
- Arkadaki adamların gövdesi karanlıkta kayboluyor. Üçüne yaka boyadım, yine de küçük boyda havada duran baş gibi okunabilir.
- İki adam sarıklı, kılıç kıvrık (pala). Levhalardan geliyor ama bunlar Akha askeri; HASSASIYET açısından merkez karar vermeli.
- Atın gözleri özgün çizgi izlenerek yeniden boyandı; özgününden daha koyu ve temiz. Çıplak levhadan at_yuz'a aynı planda geçilirse göz sıçrar: planın ilk karesinden başlayarak at() ya da at_yuz kullan.
- Sağrıda ve arka bacakta tamamlanan tarama özgününden seyrek ve düzenli; z=2,6'da dikkatli bakan görür.
- Göğüsteki birkaç siyah nokta levhanın kendi lekesi, silmedim.
- Bakmadıklarım: sasir, ASAGI ve YUKARI bakışları, tek göz kırpma, golge, isikla() ile birlikte görünüm. Hareketi yalnız duran karelerde ve 360p kare şeridinde gördüm, video olarak izlemedim.
- Çalışırken makinede bellek bitti ve bir süreç öldürüldü. Benim dosyalarım tam; başka birinin işi yarım kalmış olabilir.

## 166r gece

**Zeminler**
- `166r`: Bütün levha: at, krallar, şeritler, gemi, askerler, yanan şehir — Dört zeminde de tuval x 0..1193, y -320..1419 (üstüne boş gök ekledim). En küçük z 1.61: kare kenarı taşarsa görüntü bulanır ve aynalanır, ay.sigdir(kam) bunu önler. At başı (450,700), krallar x30-430 y980-1255, isim şeritleri x157-387 y797-985, AGAMENON şeridi (1060,860), gemidekiler (1040,970), kapıdaki askerler (985,1290), öndeki üç adam (370,1330).
- `166r_z`: Uyuyan şehir: figür ve alev yok, 40 pencere yanıyor — Meydan x90-730 y690-1300. Şehir y200-700. Deniz fenerine benzeyen kule (525,290), altın kubbe (870,215), kubbeli kule (963,170). İç kapı (447,640), büyük kapı kanadı (762,1310), yuvarlak kule (790,1040). Liman x920-1193 y690-1115, üst deniz x733-1193 y167-330, ada (900,145). Boş gök x380-1190 y-320..20, ay (1040,-70).
- `166r_zs`: EK: 166r_z'nin bütün pencereleri sönük eşi. K01'de pencerelerin tek tek sönmesi için — Yerler aynı. Doğrudan değil, ay.sehir_isigi üzerinden kullan.
- `166r_a`: Yanan şehir: 166r_z üstüne durağan alev ve duvarlara vuran ışık — Yerler aynı, meydan 166r_z ile özdeş. Alevler oynasın istersen bunun yerine 166r_z üstüne ates.sehir çağır.

**Parçalar**
- `g_at_acik`: Karnı açık beyaz at, içi simsiyah, içeri açılmış tahta kanat — Mil (520,1275) ön ayak. Bize dönük. Gözler (439,698) en 22 ve (483,698) en 17. Açıklık x509-585 y852-1003, ortası (555,945). Burun (465,785).
- `g_at_kapali`: EK: aynı at, karnı kapalı, kapak ve sürgü çizili — g_at_acik ile aynı ölçü ve yer: biri ötekine geçerken kaymaz. Kapak x546-568 y890-953, sürgü (561,921). Baskıda yok, ben çizdim. Sürgü ayrı parça değil, resmin içinde.
- `g_genc`: Adı yazmayan genç, elinde anahtar, meşale kolu yok — Mil (672,1130) ayak. Sağa bakar. Gözler (669.4,952.6) en 4.5 ve (675.9,952.3) en 3.2. Omzu kapalı, kolsuz tek başına da durur.
- `g_mesale`: Kol, yumruk ve meşale; alevsiz — Mil (690,981) omuz. -0.35 ile +0.45 radyan arasında denendi. Alevi ates.mesale çizer, ucu ates.uc() verir.
- `g_kral_1`: Adsız, miğferli, baltalı savaşçı — Mil (80,1255). Sağa bakar. Gözler (87,1050) (96.6,1051.3). Şeridi yok: baskıda beş zırhlının yalnız dördünün adı yazıyor.
- `g_kral_2`: STHENELAVS: sakallı, bordo başlık — Mil (152,1246). Sağa bakar. Gözler (179.9,1021) (187.3,1019.9).
- `g_kral_3`: PYRRHVS: turkuaz başlık — Mil (214,1252). Sağa bakar. Gözler (238.3,1027.3) (244.6,1027.5).
- `g_kral_4`: VLISSES (Odysseus): lacivert başlık — Mil (282,1246). Sola bakar. Gözler (297,1020.6) (288.4,1020.3). İsimleri, şeridin altına düşen başa göre eşledim.
- `g_kral_5`: MENELAVS: zeytin başlık — Mil (354,1240). Sola bakar. Gözler (359.3,1024.4) (350,1024.6). Tacındaki haça benzeyen iki süsü topuza çevirdim.
- `g_inen`: İpten inen zırhlı asker — Mil (545,1292) ayak. Sola, yukarı bakar. Gözler (556,1047.8) (547,1043.4). İpin y974-1012 arası parçanın içinde, üstünü sen çiz. Kol ayrı değil.
- `g_asker_1`: Kapıyı kıran baltalı asker — Mil (820,1419). Sola bakar. Alt kenarı düz kesik: kadrajın altına oturmalı. Vuran kollar ayrı değil.
- `g_asker_2`: Öne eğilen, kılıçlı asker — Mil (350,800). Sola bakar. Gözler (291.8,705.9) (287.6,703).
- `g_asker_3`: Mızrakla saldıran asker — Mil (692,838). Profil, sola bakar. Gözü çizilmedi, yakına uygun değil.
- `g_asker_4`: Mızrağını dik tutan asker — Mil (1145,1419). Sola bakar. Gözler (1146.3,1256.2) (1135.6,1255.5). Alt kenarı düz kesik.
- `g_asker_5`: ASKER DEĞİL: mızrakla saldırılan sivil — Mil (540,772). Gözü çizilmedi. Değneği çıkarıldı.
- `g_askerler`: EK: kapıdaki kalabalığın tamamı, tek parça — Mil (1010,1419). Sola bakarlar. x732-1196. Alt ve sağ kenarı düz kesik.
- `g_gemi`: Agamemnon'un gemisi, şeritsiz — Mil (1165,1079) su çizgisi, altı düz kesik. Pruva solda. Kıç feneri: koy(x,y,sc) için (x+171*sc, y-211*sc). Limana sc 0.5-0.56 ile sığıyor.
- `g_alev_1 .. g_alev_8`: Şehrin sekiz ayrı alevi, durağan kesik — Mil taban ortası: 1 (225,446), 2 (133,547), 3 (47,557), 4 (429,418), 5 (674,330), 6 (688,504), 7 (1133,386), 8 (23,935). 2 ve 4'ün tabanı eğri: düz yere koyunca diller havada kalır. Oynayan alev için ates.alev kullan.
- `g_alev_9`: Meşale alevi, durağan — Mil (716,928).
- `g_kadin`: EK: kıyıda kolunu kaldırmış kadın — Mil (888,1185). Tek kalkık kol küçük boyda selam gibi okunabilir ve elinde parmak yok: tek başına kullanma.

**İşlevler**
- Bütün kod: /tmp/claude-0/s/168265060195/scratchpad/truvawt/truva/film/ . Kesikler ../parca/g_*, bölgeler ../boya/166r.json (405 bölge) ve 166r_temiz.json. Kesiklerin json'unda "goz" [[x,y,en]..] ve "bakis_yonu" var; göz yerlerini kesiklerin üstünde işaretleyip doğruladım.
- ates.py: ates.sehir(K, kam, t, g=1) bütün şehir, g 0..1 sırayla tutuşur, 1080p'de yaklaşık 0.7 sn/kare. ates.alev(K, kam, 'g_alev_6', t, x=900, y=300, olc=2, g=1) başka yere ya da levhaya taşır. ates.kivilcim(K, kam, t). ates.kor(K, kam, t) duvara vuran ışık (sehir bunu kendisi çağırır).
- Meşale: koy(K,'g_mesale',690,981,kam,rot=r); ates.mesale(K, kam, *ates.uc(690,981,r), t, boy=50). ruzgar=-1..1 alevi yatırır (denemedim).
- ay.py: kam=ay.sigdir(kam); K=ay.sehir_isigi(kam, u, guc=2) pencereler u 0'dan 1'e tek tek söner, u geri giderse aynı sırayla yanar; ay.pencereler() sıralı [(x,y,en,boy,parlaklık)] listesi. Sonra ay.yildiz(K,kam,t); ay.ay(K,kam,t=t); ay.yol(K,kam,t); en son parçalar.
- Ateşin sudaki kızıl yansıması: ay.yol(K, kam, t, x=1105, kay=1105, renk=(.16,.42,.95), y=((168,332,10,44),(1000,1118,14,26))). ay.yol yalnız 166r_z ve 166r_zs üstünde kullanılır: 166r'de geminin üstüne biner.
- g166_kare.py: hazır örnek kadrajlar. python g166_kare.py cikti.jpg ay gemi at yangin genc delik kral
- g166_levha.py: üretim sırası dosyanın başında. DİKKAT: 166r için boya.py boya ya da temiz ÇALIŞTIRMA, benim levhalarımın üstüne yazar; bölge dosyamdaki iki sınıfı da tanımıyor.
- Merkeze: ../parca/ henüz git'te değil (g_* 23 MB). g166_dene, g166_kirp, g166_t1..t5 benim deneme betiklerimdi, sildim; siz bu arada commit etmişsiniz, git'te silinmiş görünür. Ortak dosyalara dokunmadım, commit yapmadım.

**Zayıf yerler (kadraja sokma ya da küçük tut)**
- Gerçek levhanın üstünde tutmuyor: kesikleri Cleveland levhasına koyup baktım, kalın siyah kenar ve kabarık altın yüzünden çıkartma gibi duruyor. g_ parçalarını yalnız 166r zeminlerinde kullan. 'İzleyici gerçek mine sansın' hedefi bence geniş ve orta planda tutuyor, yakın planda tutmuyor. Dışarıdan bir göze sormadım.
- Seçtiğim kahramanların yüzleri baskıdan gelmiyor: baskıda yüz yaklaşık 25 piksel, gözler okunmuyordu, tek kalıptan yeniden çizdim. Bu yüzden birbirlerine benziyorlar, ifadeleri zayıf, ağızları oynamaz. K06'da gencin yakın yüzü ve konuşan ağzı için g_genc yetmez, portre kullan.
- Baskıda olmayıp benim eklediklerim (yayın metninde '1502 baskısı' denirken bilinsin): geminin x>1193 kıç bölümü ve feneri, pruva direğindeki çanaklık (kutu haç gibi okunuyordu), kapalı kapak ve sürgü, figürlerin arkasındaki ev, tepe, iç kapı ve dalgalar, y<0 gök, kralların bazı bacakları ve kılıç ağızları. Meşale eli, anahtar tutan yumruğun ters çevrilmişi. Yatan üç çıplak adamı giyimli boyadım.
- Alevlerin yeri ve ucu bu baskıdan, boyanışı Met levhasından. Yakında çizgili ve grafik duruyor.
- K04 için eksik: sürgüye uzanan el, ayrı sürgü ve 'üç parmak açılmış' ara kapak yok; yalnız kapalı ve açık hâl var.
- Rehberin istediği ayrı başlar ve vuran kollar yok: kral, asker ve inen adam tek parça, yalnız meşale kolu ayrı. kukla ile bükmeyi denemedim.
- Pencerelerin sönmesi geniş planda, özellikle telefonda, zor seçilir. guc=2 ve z 3 ya da üstü öneririm.
- Hareketi film olarak izlemedim. Bir alevin 1.5 saniyesinde ve ayın 1.3 saniyesinde kareler arası farkı ölçtüm, zıplama yok.
- 166r_z'de küçük kusur: x385-430 y1370-1395 arasında birkaç çapraz çizgi.
- Üretim zincirini baştan sona tek seferde çalıştırıp denemedim. Büyük levha dosyaları yalnız scratch klasöründe, depoda değil.

## levha: Sinon, Priamos, Laokoon

**Zeminler**
- `levha('levha') (gerçek levha, bana ait değil)`: Portreden levhaya geçiş: portre kam ile kendi yerine tam oturur, a ile erir. — genç esirin yüzü (1218,1949), bağlı elleri (1266,2262) · kral yüzü (912,1905) · çoban yüzü (1450,1945) · rahip yüzü (3010,2190), mızraklı eli (2770,2185) · şeritler TROIA (2253,746), PRIAMVS (926,1667), SVNON (1249,1738). Yüz yakın planı z 3.4-3.6.
- `surgu() / uzanan() dünyası`: Sürgü, el ve genç adamın yüzü tek koordinatta (K04-K06). Zemini sahne çizer; tahta=True ile kapak tahtası gelir. — (0,0) kavrama · bilekteki iz yaklaşık (70,26) + 74*acik · yüz ortası (340,-80) + 26*acik. Denenen kameralar: el (60,10,5.2), bilek (64,28,13), yüz (300,-60,4.6).

**Parçalar**
- `p_sinon_govde + p_sinon_bas (portre.sinon)`: Genç esirin omuzdan yukarı portresi, 8x, baş ve gövde ayrı kat. — SOLA bakar. Mil boyunda (1256,2008). Göz (1214.9,1937.7), dudak (1187,1981), yanak (1222,1966), çene (1194,2006). Parçayı doğrudan koyma: göz akı ve bebek PNG'de yok, sinon() boyar. Alt kenar kadraj dışında kalsın: y+1.2*boy >= 1080.
- `p_priamos_govde + p_priamos_bas (portre.priamos)`: Kralın portresi: taç, kır sakal, turkuaz yaka, asa. Baş 8x, gövde 6x. — SAĞA bakar. Mil (893,1992). Yakın göz (928,1898), uzak göz (956.6,1900), dudak (931,1950). Göz ve ağzın içi priamos() ile boyanır. Alt kenar: y+1.03*boy >= 1080.
- `p_laokoon_govde + p_laokoon_bas + p_laokoon_kol (portre.laokoon)`: Bağıran rahip portresi; kaldırılmış kolu ayrı, mızrak l_mizrak. — SOLA bakar. Baş mili (3040,2262), kol mili omuzda (2946,2300). Yakın göz (3008,2171), uzak göz (2971.4,2181), dudak (3003,2228). Alt kenar: y+1.15*boy >= 1080.
- `l_sinon`: Genç esir tam boy, bağlı, 4x. İpi tutan adamın eli ve ipi silindi. — Mil ayakta (1262,2690). Sola bakar. Levhanın kendi (boş bakışlı) gözü durur; oynayan göz için l_sinon_govde + bas().
- `l_sinon_govde, l_sinon_bas`: Başsız gövde (boyun ve omuz tamamlandı) ve baş, 4x. — Gövde mili (1262,2690), baş mili (1256,2008). l_sinon_govde_bas aynı başın kopyası: oyun.kisi('l_sinon_govde') başı kendisi bulur. Gövde başsız gösterilmez, boyun kütüğü görünür.
- `l_sinon_eller`: Arkada bağlı eller, altın ip iki bileği sarıyor, düğüm ortada; yakın plan 8x. — Mil (1266,2262). Levhadaki yerinde. Örnek kam=(1262,2266,6.4). Üst ve alt kenarı yumuşak biter (y 2148-2158, 2366-2378).
- `l_sinon_eller_bos, l_ip_bag`: Aynı eller ipsiz, bileklerde kızıl altın iz; ip tek başına. — Mil ikisinde de (1266,2262). İp çözülmesi: eller_bos üstüne l_ip_bag koyup düşür.
- `l_bekci`: İpi tutan genç çoban, tam boy 4x. — Mil ayakta (1440,2700). Sola bakar. İpi elinde yok (yumruğu (1360,2287)). Atın örttüğü sağ etek ve ikinci bacak TAMAMLAMADIR.
- `l_priamos, l_priamos_govde, l_priamos_bas`: Kral tam boy, başsız gövde, baş; 4x. — Mil ayakta (860,2650), baş mili (893,1992). Sağa bakar. l_priamos_govde_bas kopyası kisi() için.
- `l_laokoon, l_laokoon_govde, l_laokoon_bas`: Rahip, kaldırılmış kolu olmadan; tam, başsız gövde, baş; 4x. — Mil etekte (3240,2880), baş mili (3040,2262). Sola bakar. Kolu her zaman ayrı koy, önce kol sonra gövde.
- `l_laokoon_kol, l_laokoon_kol_bos, l_mizrak`: Mızraklı kol (3x), mızraksız kol (4x), yalnız mızrak (3x). — Kol mili omuzda (2946,2300); el (2770,2185). Mızrak ucu (2134,2874), sapın sonu (3104,1800); l_mizrak mili (2570.5,2390.7), json'da uc ve kok yazılı. Atıştan sonra kol_bos.
- `l_el_goge`: Göğe kalkan açık el, beyaz mine, bilekte kızıl altın ip izi, yeşil altın yen; 8x. — Kendi birimi 190x364. Mil yenin altında (122.5,337.5), bilek (98.75,211.25), avuç (77.5,125). Örnek: koy(K,'l_el_goge',1010,1250,(960,540,1.),sc=3.3). DİK tut: kol boydan düz ve çapraz uzatılırsa selam okunur. Yıldızlar için parmak araları açık.
- `l_el_surgu`: Yandan uzanıp sürgüyü kavrayan yumruk, aynı ip izi, uzun yeşil yen; 8x. — (0,0) = mil = kavrama noktası. El solda, kol sağa ve aşağı iner. Bilek (70.4,26), dirsek (352.6,104.8).
- `l_surgu, l_surgu_kopru, l_surgu_tahta`: Altın çizgili demir sürgü ve kıvrık kolu, önündeki köprüler, arkadaki tahta (kirişle kapak arası yarık x=-186). — Üçünün mili (0,0). Sıra: tahta, sürgü, köprü, el; surgu() hepsini kurar. Sürgü SAĞA çekilir, 74 birim.
- `l_serit_troia, l_serit_priamvs, l_serit_svnon, l_serit_bos`: Ad şeritleri 8x, levhadaki yerlerinde; bos yazısız (N sahnesi). — Mil ortada: (2252.8,745.7), (926.4,1666.7), (1248.5,1737.7), bos priamvs ile aynı. json 'aci' yazının eğimi: rot=-aci ile yatay durur (-0.075, 0.062, -0.545).
- `l_harf_priamvs_0..6`: PRIAMVS'un harfleri tek tek (N04'te kuma düşen harfler). — Mil harfin ortasında, levhadaki yerinde. Altına l_serit_bos koy.

**İşlevler**
- /tmp/claude-0/s/168265060195/scratchpad/truvawt/truva/film/portre.py: sahnelerin kullanacağı tek dosya. x,y yüzün ortası, boy saç tepesinden omuza (1080p px). Ortak: bakis, kirp, agiz, bas (eğilme), nefes, rot, ayna, donus=(ayna,sx) (oyun.donus çıktısının ilk ikisi), kam, a, ton, golge, bul.
- sinon(K,900,560,980,bakis=(-1,0)) · bakış krala (-1,0), bize (0,0), yere (-.35,1) · yas 0-.10 göz dolar, sonra ALTIN damla süzülür · gulus 0-1 · omuz 0-1 silkme · agiz 0-1
- priamos(K,900,560,980,bakis=(1,0),yas=.5,bas=1) · bakış esire (1,0), bize (0,0), yere (.35,1) · yas 0-.28 göz dolar, sonra saydam damla · yansi=1 göz bebeğinde beyaz at
- laokoon(K,980,560,1300,bakis=(-1,0),agiz=1,kas=1,kol=.25) · agiz .4 özgündeki aralık, 1 haykırış · kol radyan, + geri gerilir, None kolsuz · mizrak=False
- yeri('sinon','dudak',x,y,boy,bas=..) -> (ekran x, ekran y, px/birim): altın iplik buradan başlar. Noktalar: dudak, goz, yanak, cene, tepe ya da dünya (x,y)
- soz_agzi(t,'F12') -> 0..1: zaman.json sözcüklerinden ağız açıklığı, agiz= olarak ver
- bas(K,'sinon',hx,hy,kam,sc,rot,bakis,kirp): orta planda gerçek levha başı + oynayan göz. Örnek: oyun.kisi(K,'l_sinon_govde',kam,t,goz_=lambda K,hx,hy,sc,r: portre.bas(K,'sinon',hx,hy,kam,sc,r,(0,0),0))
- surgu(K,900,540,3.4,acik=.5,el=1) · el 0..1 uzanma, tahta=False yalnız demir (beyaz atın üstüne)
- uzanan(K,(60,10,5.2),acik=.6,bakis=(0,0),agiz=..): elden yüze tırmanan tek dünya
- Üretici betikler (aynı klasörde): portre_boya.py, portre_kur.py, portre_kes.py, portre_sekil.py, portre_el.py, portre_serit.py. Ortak dosyalara dokunulmadı, commit yapılmadı.
- Hız: 1080p'de ikinci çizim 0,3-0,5 sn; ilk çizimde parça yüklemesi 1-9 sn. BOY=540 ve 3240'ta denendi; 3240'ta rahip 5 sn.

**Zayıf yerler (kadraja sokma ya da küçük tut)**
- MERKEZ BAKSIN, motor.py 98. satır: kukla ile konan parçaların yanında 1 px dikey çizgi çıkıyor (başka ekiplerin l_kisi parçalarında da). Neden: kaba_harita'nın warpAffine'ındaki borderValue=(-9999,...). Yerine borderMode=cv2.BORDER_REPLICATE konunca denediğim dört figürde kayboldu; ortak dosya olduğu için değiştirmedim.
- Ad çakışması, benim hatam: l_mizrak adını at_yap.py de yazıyordu, fark etmeden üstüne yazdım. O ekip kendininkini l_mizrak_levha yaptı ve benimkini kullanılan sayıyor, at_kapak.mizrak() benimkiyle çalıştı. Ama l_mizrak_levha diskte yok; istenirse python at_yap.py mizrak üretir.
- Yönergeden sapma: portreler yakin/*.png üstüne kurulmadı. O model büyütmesi yüzleri düz lekeye çeviriyordu. Yüz tonu ham TIFF'ten geliyor; saç, sakal, giysi, çizgi ve gözler yeniden boyandı. Bu yüzden portre levhanın fotoğrafı değil, ondan yapılmış daha keskin ve daha dolu saçlı bir yorum; portre-levha erimesinde saçın değiştiği görülür.
- Yeşil sapma merceğin renk kaymasıymış; ölçülüp düzeltildi (R -0.19/+0.09, B -0.24/+0.03 px).
- Baş çevirme (donus) gerçek dönüş değil, daralıp aynalanma: ortası yakın planda ucuz durur, hızlı geç. Aynalı başta boyun biraz açıkta kalıyor.
- Genç adamın yandan ağzı agiz .8 üstünde kaba; konuşurken 0,7 ile çarp. Rahibin dişi 1080p'de düz bir şerit.
- Sürgü tek başına (el=0) kılıç kabzasını andırıyor; uzun gösterme, el hemen girsin.
- l_bekci'nin sağ eteği ve l_laokoon_govde'nin sakal altı düz renk dolgu; yakın planda gösterme.
- Kesiklerin eşleştiği levhada özgün figür durur: gövde yerinden oynarsa alttaki görünür, figürsüz levha gerekir (bu işte yok).
- Denetlenmeyen: hareket yalnız genç adamın 16 karelik kırpma-bakış-ağız şeridinde görüldü; kral ve rahip yalnız tek karelerde. Hiçbiri gerçek sahnede, sesle ya da telefonda izlenmedi. HASSASIYET.md açılıp madde madde taranmadı, yalnız haç ve selam benzerliğine bakıldı.

## 178r ve 170r son

**Zeminler**
- `178r_z`: Boş, geniş kumsal: solda yanan şehir, sağda deniz ve kayalar. İnsan, ev, silah yok. 1209x1079 birim. — Şehir (0..620, 0..425), kale kapısı (444,385), büyük kule (355,110), TROIA şeridi (395,40). Ufuk y=214, uzak ada (640..1209, 165..214), açık deniz (760..1209, 214..470). Kayalar: sivri (1094,300), iri (1108,490), küçük (952,525), orta (560,500), ön sol (100,930). Boş kum (400..1000, 620..900). Geniş plan (604, 340..740, 1.6). Gövde için (560,640,2.0). Gece gemisi için kam (925,300,3.1), gemi (932,332).
- `170r_z`: Yanan Truva: alev ve duman yerinde, insan ve şerit yok; at ve gemi ayrı kesik. 1164x1420 birim. Minareye benzeyen üç kule mazgallı burca, kubbeler kiremit rengine çevrildi. — Dağ (450,70), deniz (0..300,130..310) ve (660..1160,145..280), tepedeki kale (172..480,383..480), burçlar (621,440) (265,550) (1045,370), kubbeli saray (955,390), revak (925..1076,793..875). Meydan (200..940,880..1290), yol (730,892)->(690,1300), at (806,1060). İskele y=1000, rıhtım denizi (1000..1159,1010..1215): gemi (1060,1120) ölçek .6. Ön surlar y>1290. Kam: şehir (582,640,1.66), üst yarı (582,330,1.66), meydan (830,1050,2.6).
- `170r_s`: Aynı şehir gündüz: alevsiz, dumansız, açık mavi gök (uyanan şehir). — Koordinatlar 170r_z ile aynı; ikisi arasında geçiş yapılabilir. Alev konacak, denenmiş damlar: (738,538) (566,551) (764,658) (365,606) (513,566). Uzakta yelkenli için (120,250) ölçek .22.
- `178r`: Baskının tamamı: Priamos'un gövdesi, Polites, Aineias ailesi, ev, yanan şehir. Evin tepesindeki haça benzeyen alem silindi. — Gövde (262,640), PRIAMVS şeridi (337,551), Polites (200..630,830..1035), aile (585..1070,485..990), kuyruklu yıldız (1045,70..225). YAKIN PLAN YOK: kesik başlar (175,540) ve (160,748).
- `170r`: Baskının tamamı: meydanda dövüşenler, ad şeritleri, at, gemi, yanan şehir. — İnsanlar (140..940,840..1345), at (806,930), TROVA şeridi (612,315). (571,912)'de avucu açık kalkık el var: tek başına kadraja alma, selam okunur.

**Parçalar**
- `s_govde`: Priamos'un başsız gövdesi: lacivert üstüne altın kıvrımlı giysi, bordo pantolon. Boyun koyu gölge, kan yok. — 4x. Mil belde (262,640). Boyun (244,547), eller (145,655) ve (345,668), ayak (365,782). YATIK kullan: koy(K,'s_govde',520,668,kam,1.15,-.72,golge=.55). rot=0'da ayakta, iki kolunu açmış figür gibi okunur. Göz yok.
- `s_kilic`: Yerde duran kılıç; balçağı S biçimli, haç okunmaz. — 12x. Mil kabzada (242,656), uç sağ alta bakar. Denenen: koy(K,'s_kilic',640,760,kam,1.15,1.05,golge=.55).
- `s_serit_priamvs`: PRIAMVS şeridinin boş hâli: beyaz mine, altın kenar, arkaya kıvrılan uç. — 20x, 96x69 birim. Mil (337,551). Harflerle birlikte taşımak için sb_oynat.ad_seridi kullan.
- `s_harf_1..7`: P R I A M V S, tek tek siyah harfler. — 20x. Milleri kendi ortaları: (304,543) (316,547) (326,549) (334,550) (348,551) (360,554) (372,561). Siyah harf koyu kumda kaybolur; ad_seridi düşen harfi altına çevirir. V, M, I, R, S, A, P sırasıyla düşür: R ile I birlikte inerken bir an PARIS okunuyor.
- `s_serit_bos`: Filmin son görüntüsü: yazısız beyaz mine şerit, ince altın kenar, fırça izi, çizik ve iğne delikleri. — 2x, 1752x361 birim. Mil (900,238). kara() üstüne kam=(900,238,1.0) ile tam ekran oturur. 3.4 yakınlığa kadar baktım, kenarı temiz.
- `s_at_uzak`: Şehrin meydanındaki küçük beyaz at. — 4x, 160x251 birim. Mil ön ayakta (806,1060), 170r_z ve 170r_s'de kendi yerine oturur. Gövde sağa dönük, yüz bize bakar. Gözler (814.6,852) eni 12, (834,855) eni 6; ağız (826,889). Göz çizili, goz() gerekmez.
- `s_gemi / s_gemi_yelken`: Yelkeni toplu / yelken açmış gemi, kendi köpüklü su şeridiyle. — 4x, 356x394 birim. Mil su çizgisinin ortası (176,350). SAĞA bakar. Kıçtaki ateş sepeti (12,162). Suyu iki yana 180*sc birim taşar: kıyıdan ve kayadan o kadar uzağa koy.
- `s_duman_1..4`: 170r'nin duman sütunları: 1 sol büyük, 2 orta ince, 3 sağ büyük, 4 küçük. — 4x. Mil dipte: (326,372) (534,498) (738,484) (186,308). x,y vermezsen 170r'deki kendi yerine gelir. Dibi kızıl ve sönümlü; önüne alev koy.
- `s_alev_1..6`: Alevler: 1 geniş ocak 242x201, 2 yüksek 130x234, 3 küçük ocak 130x107, 4 sağa yatık 162x152, 5 ve 6 tek dil (88x138, 67x93). — 4x. Mil dibin ortasında. Dip son 3 birimde söner: y'yi damın 1-2 birim altına ver. Şehirde ölçek .45-.7.

**İşlevler**
- /tmp/claude-0/s/168265060195/scratchpad/truvawt/truva/film/sb_oynat.py: sahneden çağrılacak hazır işlevler (from sb_oynat import alev, duman, gemi, ad_seridi)
- alev(K, 1, 738, 538, kam, .55, t, tohum=1): dibi sabit, ucu salınır. duman(K, 3, kam=kam, t=t): kendi yerinde yavaş salınır
- gemi(K, 932, 332, (925,300,3.1), .40, t, isaret=1., gece_=.75): K03'ün ateş işareti. gece_ bütün kareyi gemi konduktan sonra karartır, ateşi sonra yakar; ayrıca gece() çağırma
- ad_seridi(K, kam, 610, 604, 1.25, -.08, {6:(u,690,694,-.4), 5:(u,742,668,1.), 3:(u,700,650,-.7), 2:(u,664,664,.5)}): şerit ve düşen harfler; u 0..1, her harfe ayrı zaman ver
- sb_goster.py: python sb_goster.py 178r_z cikti.jpg 560 640 2.0 s_govde@520,668,1.15,-0.72 -> filmin motoruyla tek kare (VERI/sb/ altına)
- sb_mine.py: bu levhaların boyası. python sb_mine.py boya AD | kesit AD x0 y0 x1 y1 | hizli AD | piramit AD. 178r ve 170r ailesini boya.py ile yeniden BOYAMA, üstüne yazar
- Yeniden üretim sırası: sb_178_bolge.py, sb_178z.py, sonra sb_mine.py boya 178r / 178r_z; sb_170_bolge.py, sb_170z.py, sonra sb_mine.py boya 170r / 170r_z / 170r_s
- Kesikler: sb_178_kesik.py, sb_170_kesik.py, sb_gemi.py, sb_serit.py. Ortak araçlar: sb_tuval.py, sb_parca.py, sb_alev.py, sb_bak.py. Bölgeler: ../boya/178r*.json, 170r*.json

**Zayıf yerler (kadraja sokma ya da küçük tut)**
- Kadraj levhayı 40 birimden çok aşarsa motor en kaba düzeye düşüyor ve kare bulanıklaşıyor (motor.py, Levha.sec; dokunmadım). 178r ailesinde x -40..1249, y -40..1119; 170r ailesinde x -40..1204, y -40..1460 içinde kal.
- O 40 birimlik pay ayna görüntüsüdür: sağ kenarda iskele babaları ve çizgiler simetrik görünür. 170r ailesinde kadrajı x 1159'da bitir.
- Hareket yalnız donuk karelerde denendi (alev ve duman dört an, harf düşüşü ve gemi birer ikişer an). Video olarak kimse izlemedi.
- 178r_z'nin kumu koyu. Gövde ve şerit iyi ayrılıyor ama telefon ekranında denemedim; gerekirse sahnede ton() ile aç.
- s_at_uzak'ın gövdesi, arka bacakları ve kuyruğu benim çizimim; geniş ve orta plan için. Yüz yakın planında gerçek levhadaki atı kullan.
- Geminin su şeridi zemindeki denizden biraz farklı tonda, çok yakın planda sınırı seçilir.
- 178r'de CREVSA'nın C'si ve ASCANIVS'in sonu okunmuyor; o şeritlere yakın plan verme.
- Bütün denetimi kendim yaptım; işi yapmamış bir göz henüz bakmadı.

## Altın masal seti (masal.py + çalışan örnek masal_ornek.py)
Deneme: `BOY=540 python masal_ornek.py x.jpg 154.9 174.1` (hikâye zamanı). Kullanım: `from masal import *; kam=KAM['firtina']; K=zemin(kam,t); firtina(K,kam,t,u=..,yelken_=..,kalk=..); F=isikla(K,t,-.2,-.6,guc=.6,altin=.8,cam=.8)[0]; F=parla(F,.72,16,.42)`. `u` 0→1 çizilme (küçük resim .8 sn, dolu 1,2-1,6 sn). z=1 tam kare, z 1,8'e kadar net. Işık değerlerini artırma, altın patlar.
| Söz | Çağrı | Giriş → çıkış (iplik ucu, ekran) |
|---|---|---|
| F01 | `odysseus(u, kahin_, kement, cek, dok)`; "ve…"de dok 1,3 sn, hepsi pul pul düşer | 1065,434 → 1738,116 |
| F04 | `firtina(u, yelken_, kalk, guc)`; yelken ve dalga .5'er sn, dalga iki kez | 554,814 → 1240,360 |
| F05 | `tapinak(u, isik)` "sorduk"ta ışınlar · `kiz(u, ruzgar_)` önce sunak, sonra yüz, saç, örtü | 948,758 → 960,42 · 284,670 → 1214,134 |
| F05-07 | `dizi(u, isik, gergin, geri, kalk, bas)`: altı adam, gezen ışın, tek kalan genç | 1126,1061 → 1115,241 |
| F06 | `kahin(u, gun, dugum, serit_)`; gun 0-10 on gün (`kol=` kullanma, kaba) | 920,655 → 1706,580 |
| F08 | `ip(u, ger, kop)` kop .5 sn · `sazlik(u, git)` · `yelken(u, ac, git, dur, dok)` | 74,579 → 1261,582 · → 695,666 · -190,580 → 960,1060 |
| F09 | `ev(u, toz_ev, toz_cocuk, toz_baba)` 2,4/2/3 sn; toz_baba .45-.72 arası havada babanın yüzü | 30,1060 → 1130,640 |
| G05 | `yelken` | |
| G06 | `adak`, `sehir(yik, tac)`, `olcu(olc, tasi)`; aynı anda yalnız biri. `cetvel` gerçek levhada da çalışır (denenmedi) | at 430,985 → 425,143 |
| M06 | `yelken(dur=1)` sonra dok 2,5 sn | |
Serbest: `ciz, dagit (toz; kip='pul'; cizili=.5), isin, halat, cetvel, uc(ad), yol(ad1,ad2), katman`. Resimden resme giden iplik ve kamera geçişi hiç denenmedi, sahne kurar.
Zayıf: figürlere z>1,8 yaklaşma; kâhinin omuz çizgileri gergin; dizideki genç esirin yüzü değil, "Benim adımdı"da `portre.sinon`'a erit; gemilerde yakından top ağzı seçilebilir; cetveli kapının ortasına koyma (haç okunur).

