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
- Gerçek levhanın üstünde tutmuyor: kesikleri Cleveland levhasına koyup baktım, kalın siyah kenar ve kabarık altın yüzünden çıkartma gibi duruyor. g_ parçalarını yalnız 166r zeminlerinde kullan. 'Gerçek mineyle aynı dilde dursun' hedefi bence geniş ve orta planda tutuyor, yakın planda tutmuyor. Dışarıdan bir göze sormadım.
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

## levha: kalabalık ve temiz zemin

**Zeminler**
- `levha_z`: Levhanın insansız, atsız, mızraksız, gemisiz, PRIAMVS ve SVNON şeritsiz hâli; levha ile aynı koordinat, 4x'ten 0.06x'e piramit. Çerçeve ve kadife özgünle aynı (ölçüldü). TROIA şeridi ve kubbedeki altın heykel duruyor. — Resmin içi x 705-3713, y 702-4052. Deniz x 705-1960, ufuk y 1195-1235; kıyı çizgisi (705,1770) (1010,1864) (1205,1959) (1500,1846). Kaya x 1494-2062, tepesi 1780,1312. Büyük kapının açıklığı x 2592-2727 (y 1722'den aşağıda sağ sınır 2703), tepe y 1302, eşik y 1983; iyi kadraj (2600,1640,1.3). Sağ kulenin küçük kapısı x 3290-3440, y 2085-2440. TROIA şeridi x 2124-2404, y 710-784. Sağ kule x 2706-3712, dibi y 2440-2600. Figür için boş toprak x 720-3700, y 2000-4040. Ölçek: üst sıranın ayağı y 2530'da, boyu 740; alt sıranın ayağı y 3980'de, boyu 900-1000.
- `levha_zg`: levha_z ile aynı, yalnız gemi yerinde — Gemi x 1166-1514, y 1286-1436, ortası 1340,1400. İki levha yalnız x 1156-1524, y 1198-1462 kutusunda ayrılır; aralarında geçişle gemi kaybolur.

**Parçalar**
- `l_kisi_01 + _bas`: Yaşlı, uzun sakallı, bordo başlık, lacivert yaka, yumruğu sıkılı — Baş mili 1683,1965. Sola yukarı bakar, göz 1654,1892. Belden kesik: önünde biri ya da kadraj kenarı olsun.
- `l_kisi_02`: Orta yaşlı, kısa sakallı, yeşil kukuletalı — Yalnız baş ve boyun, arka sıra için. Sola öne bakar, gözler 1792,1864 ve 1817,1869.
- `l_kisi_03 + _bas`: Genç çoban: altın bere, sarı saç, belinde boynuz — Tam boy, ayak mili 1976,2536, baş mili 1958,1896. Sola bakar, gözler 1894,1846 ve 1929,1845. İkinci ayağı birinciden kopya. Başını aynalama.
- `l_kisi_04 + _bas`: Genç, bordo sivri şapka, sarı saç, eli göğsünde — Göğüsten kesik. Baş mili 2116,1936. Sağa aşağı bakar, gözler 2121,1856 ve 2157,1865.
- `l_kisi_05 + _bas`: Genç silahlı: dilimli altın yaka, kılıç, kese — Ayak mili 2290,2561, baş mili 2258,1880. Sola bakar, göz 2196,1810. Sağ kolu omuzdan yok (levhada 07 örtüyor): sağına biri dursun.
- `l_kisi_06`: Kel, altın sakallı yaşlı — Yalnız baş. Sağa aşağı bakar, gözler 2362,1793 ve 2392,1801.
- `l_kisi_07 + _bas`: Genç, sarı kukuleta, yeşil kuşak — Tam boy, ayak mili 2492,2499, baş mili 2478,1848. Sola bakar, göz 2432,1769. Başı aynalanabilir.
- `l_kisi_08 + _bas`: Yaşlı, uzun sakal, yeşil başlık, lacivert kaftan — Tam boy, ayak mili 2637,2528, baş mili 2646,1822. Sola bakar, gözler 2608,1794 ve 2582,1789. Sağ yanı (surun örttüğü yer) tamamlandı. Başı aynalanabilir.
- `l_kisi_09 + _bas`: Orta yaşlı, sakallı, koyu başlık, turuncu yakalık, elleri kavuşuk — Tam boy, ayak mili 902,3820, baş mili 890,2852. Sağa yukarı bakar, gözler 929,2792 ve 959,2786. Çerçeveye binmesin diye özgün yerinden 48 birim sağda. Sol yanı, eteğinin ortası ve ikinci çizmesi tamamlandı: alt yarısını yakın plan yapma, başını aynalama.
- `l_kisi_10 + _bas`: Tüysüz genç, bordo bere — Baş ve omuz. Baş mili 990,2808. Sağa yukarı bakar, göz 1027,2725.
- `l_kisi_11 + _bas`: KADIN: lacivert başörtü, bordo giysi, kaygılı yüz — Göğüsten kesik, altı kemer gibi oyuk: önüne biri gelsin. Baş mili 1186,2840. Sağa yukarı bakar, gözler 1206,2757 ve 1237,2747. En iyi kadın yakın planı.
- `l_kisi_12 + _bas`: Kel, sakallı, turkuaz yenli, avucu yukarı açık — Tam boy, ayak mili 995,3958, baş mili 1022,3092. Sağa yukarı bakar, göz 1046,3006. Başı aynalanabilir. Tek kolu uzanık: küçük boyda yalnız bırakma.
- `l_kisi_13 + _bas`: Sırtı dönük, sarıklı, turuncu giysili, elleri arkada kenetli — Tam boy, ayak mili 1246,3989, baş mili 1216,3114. Yüzü yok.
- `l_kisi_14 + _bas`: Sakallı, başı arkaya yatık — Yalnız baş, omuz ve el. Baş mili 1300,3116. Yukarı bakar, göz 1314,3034. Kafasının arkası 12'den tamamlandı: 13'ün arkasında kullan.
- `l_kisi_15 + _bas`: Yaşlı, sakallı, sarıklı, kılıçlı — Tam boy, ayak mili 2261,3989, baş mili 2292,3122. Sağa bakar, göz 2364,3073. Başı aynalanabilir.
- `l_kisi_16`: ÇOCUK, iri gözlü — Yalnız yüz (74x88 birim). Öne bakar, gözler 2429,3112 ve 2450,3112.
- `l_kisi_17 + _bas`: Tüysüz genç: broşlu altın başlık, lacivert uzun giysi; kadın sanılabilir — Tam boy, ayak mili 2491,3916, baş mili 2512,3098. Sola bakar, göz 2469,3014. Sırtı, kaftanının yarısı ve ikinci ayağı tamamlandı. Başı aynalanabilir.
- `l_kisi_18 + _bas`: Sarı sakallı, büyük altın pelerinli; grubun en gösterişlisi — Tam boy, ayak mili 2675,3983, baş mili 2738,3128. Sağa aşağı bakar, gözler 2766,3067 ve 2785,3091. En iyi yakın plan. Başı aynalanabilir.
- `l_kisi_19`: KADIN: turuncu başlık, uzun saç — Baş ve omuz. Sağa aşağı bakar, gözler 2905,3093 ve 2934,3108. 18 ile 20'nin arkasında kullan.
- `l_kisi_20 + _bas`: Tüysüz, tüylü broşlu başlık, eli konuşur gibi kalkık — Tam boy, ayak mili 2980,3980, baş mili 3052,3166. Sola bakar, göz 2990,3087. Sırtı, eteğinin sağı ve ikinci bacağı tamamlandı. Başı çok iyi aynalanır.
- `l_kisi_21 + _bas`: Yaşlı, uzun altın sakal, yaprak desenli kaftan, elinde kese — Tam boy, ayak mili 3216,4004, baş mili 3245,3140. Sola bakar, göz 3181,3070. Gövdesinin sol kenarı 20'nin sırtının biçiminde: 20'nin ardında dursun. Başı aynalanabilir.
- `l_kisi_22 + _bas`: Genç, sivri bordo külah — Baş ve boyun. Baş mili 3394,3152. Sola yukarı bakar, göz 3360,3066.
- `l_kisi_23 + _bas`: Kıvırcık saçlı, sakallı, yarı arkadan, turuncu tünik — Tam boy, ayak mili 3554,3994, baş mili 3535,3108. Sola yukarı bakar, göz 3470,3045.
- `x_kisi_01 + _bas`: ÇOCUK: sarı kıvırcık saç, bordo tünik, iki eli havada (ip çekmeye uygun) — 592 birim boy. Ayak mili 1330,3560, baş mili 1351,3073. Sağa yukarı bakar, gözler 1364,3015 ve 1390,3010. Kolları açık: küçük boyda yalnız bırakma.
- `x_kisi_02 + _bas`: KADIN: beyaz sarık, lacivert uzun elbise — 842 boy. Ayak mili 1850,3560, baş mili 1900,2842. Sağa aşağı bakar, gözler 1938,2799 ve 1960,2811. Başını aynalama.
- `x_kisi_03 + _bas`: Genç KADIN: beyaz sarık, sarı elbise, yeşil yen — 774 boy. Ayak mili 2260,3570, baş mili 2214,2918. Sola bakar, gözler 2191,2861 ve 2214,2874.
- `x_kisi_04`: Oturmuş ağlayan KADIN: altın taç, uzun saç, mendil — 742 boy, tek parça. Mil 2700,3560. Sağa aşağı bakar, gözler 2711,2885 ve 2738,2902. Kaynakta Dido; tacı yüzünden Kassandra sanılmasın.
- `x_kisi_05 + _bas`: Diz çökmüş KADIN: beyaz sarık, iki elini uzatıyor — 660 boy. Mil 3230,3560, baş mili 3188,3032. Sola aşağı bakar, göz 3120,2987. Başı en çok .10 radyan döner.
- `x_kisi_06`: Delikanlı, sırtında turuncu yük — 748 boy, tek parça. Mil 1010,3500. Sola bakar, gözler 970,2821 ve 1002,2821. Ayakları yok: dibini tepe ya da insanla ört.
- `x_kisi_07`: Genç, tüylü altın başlık, altın kumaş taşıyor — 818 boy, tek parça. Mil 1560,3500. Sağa aşağı bakar, gözler 1562,2884 ve 1598,2896. Ayakları yok.
- `x_kisi_08`: Çok YAŞLI rahip: sivri altın külah, uzun ak sakal — 844 boy, tek parça. Mil 3560,3500. Sola aşağı bakar, gözler 3533,2825 ve 3572,2826. Külahı piskopos başlığı, uzanan kolu selam sanılabilir: Laokoon yapma, kalabalık arkasında kullan.
- `x_kisi_09`: YAŞLI: beyaz sarık, ak sakal — Göğüsten kesik, 264 boy. Mil 3000,3150. Sağa bakar, gözler 3013,2962 ve 3044,2967.
- `l_sopa_1, l_sopa_2, l_sopa_3, l_sopa_4`: Üç altın sopa ve bir gürz (4) — Miller tutma ucunda: 1772,1826 / 2036,1818 / 1932,2000 / 2310,1764. Ağır uçları yukarıda, 3 sağa yatık. Kişilerin elinde sopa yok, ayrıca konur.
- `l_kemer, l_kemer_genis`: İstenen l_kapi: büyük şehir kapısının simsiyah açıklığı; genis olanı duvar yüzünü de açar — DİKKAT: l_kapi adı atın karın kapağında kullanılıyor (at_yap.py), bu yüzden adını l_kemer koydum. Kendi yerine oturur, mil 2660,1980. Doğrudan koyma, kapi.py ile kullan.
- `l_parmaklik`: Kapının inip kalkan altın parmaklığı — Mil 2660,1548 (dişlerin ucu). Eşiğe inik y=1960, levhadaki hâli y=1400, kalkık y=1370. kapi.py kemerin içine kırpar.
- `l_cicek_1 .. l_cicek_8`: 1 ve 3 beyaz çiçek; 2, 4, 7 mavi çiçek; 5, 6, 8 altın ot — Çiçeklerin mili ortada, otlarınki dipte. Boyları 76-262 birim.
- `l_kaya_1, l_kaya_2`: Bütün kaya kümesi; öndeki tek kaya — Miller dipte: 1780,1920 ve 1650,1912. Boyları 568x618 ve 303x382.
- `l_gemi`: Küçük gemi — 342x258, mil 1335,1405 (su çizgisi). Direk, halat ve flama levhada silinmişti, kodla çizildi. levha_z üstünde z 2.2'de denendi.

**İşlevler**
- ÖNCE BUNU YAP: film/kukla_ince.py. Her sahnenin başına `import kukla_ince` yaz. motor.py'deki koy(kukla=) yakın planda bütün canlı figürleri (oyun.kisi ile konan herkesi) yaklaşık 6 piksellik karelere bölüyor; bu satır düzeltiyor, figür başına yaklaşık 25 ms ekliyor. Ortak dosyaya dokunmadım. Kalıcı çözüm için ince_harita motor.py'ye alınabilir.
- film/kapi.py: from kapi import kapi; kapi(K, kam, ac=0..1). 0 parmaklık inik, .95 levhadaki hâli, 1 kalkık. genis=True geniş açıklık, ic=işlev(K, maske) karanlığın içine çizer.
- Kişi koymak: from oyun import *; kisi(K, 'l_kisi_18', kam, t, bas_rot=.1, bas_ayna=False, golge=.35). x,y verilmezse levhadaki yerine oturur, _bas kendiliğinden takılır. Bütün başlarda bas_rot en çok ±.16.
- Özgün kalabalığı kurmak için arkadan öne sıra: üst 02 08 06 07 05 04 03 01; sol 11 10 14 09 13 12; sağ 16 17 22 19 15 23 21 20 18.
- Göz, bakış, kimlik ve boy durumu dosyada da var: parca('l_kisi_18_bas').j['goz'], ['bakis'], ['kim'], ['boy'].
- Üretim: film/kal_*.py (kal_veri.py çokgenler, kal_kisi.py kesim, kal_x.py Met figürleri, kal_parca.py kalanlar, kal_zemin.py ve kal_toprak.py zemin). Bir kişi yeniden kesilirse ardından kal_dikis.py, sonra kal_bilgi.py çalışmalı. Ara dosyalar VERI/kal (1,7 GB), yalnız zemini yeniden üretmek için gerekli.

**Zayıf yerler (kadraja sokma ya da küçük tut)**
- Zemin istendiği gibi yalnız kopya yama değil. Figürsüz özgün toprak çok az olduğu için toprağın tarama çizgilerini ve denizde kapanan yerlerin çizgilerini, özgünün aralığını, kalınlığını ve rengini ölçüp kodla çizdim. Tuğla, kaya, çiçek ve otlar özgün levhadan kopya.
- Yaklaşık 200 süs, 26 özgün çiçek ve ottan döndürülerek çoğaltıldı. Geniş planda belli değil; z 1 dolayında dikkatli göz aynı uzun otu iki kez bulabilir.
- Kapının iki yanındaki duvar (x 2040-2710, y 1660-1980) ve kayanın dibi (x 1500-2060, y 1740-1930) yama işi. z 2'ye kadar temiz, daha yakında tuğla tekrarı seçilir.
- Met figürleri ana levhadan daha pürüzsüz, hafif çizgi film gibi duruyor. 06, 07 ve 08 düşük çözünürlüklü: z 1.6'yı geçme. Diğerlerinde sınır z 2.5. Ana levhanın kişileri z 3.4'e kadar denendi.
- Başı aynalamak yalnız 07, 08, 12, 15, 17, 18, 20, 21, x_01 ve x_03'te temiz. 01, 03, 09, 14, x_02 ve x_05'te boyunda boşluk ya da artık görünüyor.
- 02, 06, 10, 16, 19 ve 22 yalnız baş ya da omuz; 01, 04, 11 ve 14 yarım. Öne konamaz.
- Kişileri tek tek ve kalabalık içinde durağan karelerde denetledim; hareket hâlinde video olarak izlemedim.

## 156v (ekip raporu)

# 156v (kumsal) bitti

İki levha, geniş plan için çerçeveli hâlleri ve 40 kesik son hâliyle yazıldı. Kesikleri mor zeminde ve `156v_z` üstünde tek kare olarak gördüm. **Hareketi video olarak izlemedim, gerçek Cleveland levhasının üstünde de denemedim.**

Koordinatlar 1x baskı pikseli; levha 1067 x 1404.
- Kod: `/tmp/claude-0/s/168265060195/scratchpad/truvawt/truva/film/`
- Parçalar: `/tmp/claude-0/s/168265060195/scratchpad/truvawt/truva/parca/k_*`
- Bütün mil, yüz, göz ve kutu sayıları: aynı klasörde `k_yuzler.json`

## Nasıl çizilir
- **Levha:** `from k_levha import ciz; K = ciz('156v_z', kam)`. `levha(...).ciz` kullanma: kadraj levhayı aşınca (z<1.80 ya da kenara yakın) kare bulanıklaşıyor. `k_levha` bunu çözer, kenarda gerçek yaldızlı çerçeve görünür.
- **Göz:** `from k_goz import gozler, BIZ; gozler(K, 'k_truvali_4', kam, bakis=BIZ, kirp=0..1, x=, y=, sc=, rot=, kukla=)`. `koy()` ile verdiğin değerlerin aynısını ver. `bakis=None` özgün bakıştır. Ortak `goz()` bu yüzlerde yabancı duruyor.
- **Koyma sırası, arkadan öne:** truvali 8, 9, 3, 4, 1, 2, 6, 7, 5; at; inen; merdiven; asker 3, 6, 8, 7, 2, 1, 4, 5. Örnek: `k_sahne.py`.
- **Süre (1080p):** levha ve bütün figürler 0,43 sn.
- **Bir planda `156v` ile parçalar arasında geçme.** Tamamlanan yerler ve kılıçlar farklı, figür sıçrar. Oynayacaksa ilk kareden `156v_z` + parça kullan.

## Truvalılar
Mil ayaktadır.

| Parça | Mil | Yüz (x, y, en) | Bakış ve duruş |
|---|---|---|---|
| k_truvali_1 | 520,772 | 545,579,26 | sağa, profil |
| k_truvali_2 | 588,764 | 610,571,29 | sırtı dönük, yüzü sağa yukarı; gözü oynamaz |
| k_truvali_3 | 594,776 | 594,502,39 | kadın, sola aşağı (ata) |
| k_truvali_4 | 650,762 | 672,496,37 | genç, sola aşağı; filmdeki "genç adam" değil |
| k_truvali_5 | 735,790 | 682,566,22 | öne eğik, gözleri inik, oynamaz; eli sola uzanır |
| k_truvali_6 | 772,752 | 737,569,26 | sarıklı, sakallı; sola aşağı |
| k_truvali_7 | 808,780 | 793,575,41 | şapkalı yaşlı, değnekli; sola aşağı |
| k_truvali_8 | 716,592 | 716,431,23 | kapı önünde, sağa |
| k_truvali_9 | 760,592 | 734,432,20 | yüzü sola aşağı, kolu sağı gösterir |

9'un kolu ayrı oynar: `k_truvali_9_govde` (760,590) ve `k_truvali_9_kol` (omuz 763,444).

## Askerler

| Parça | Mil | Yüz (x, y, en) | Bakış ve duruş |
|---|---|---|---|
| k_asker_1 | 735,1330 | yok, kapalı miğfer (baş 680,1032) | sola, merdiveni tutar |
| k_asker_2 | 790,1330 | 760,1057,39 | sakallı, mızraklı; sola |
| k_asker_3 | 886,1380 | yok, başı dönük (822,1015) | kılıcı havada, sağ yukarı |
| k_asker_4 | 866,1400 | 798,1104,29 | sola yukarı |
| k_asker_5 | 935,1385 | 932,1095,35 | kalkanlı, sola |
| k_asker_6 | 980,1380 | 969,1043,43 | sola aşağı |
| k_asker_7 | 1026,1390 | 1004,1088,35 | sola |
| k_asker_8 | 1060,1160 | 1056,1060,24 | sola; yarım yüz, levha kenarında kesik |

`k_inen` (560,930): kapaktan inen adam, sırtı dönük, yüzü yok.

## At
- **Üç hâli var, milleri 395,1395:** `k_at_acik` (kapak kalkık, içi simsiyah), `k_at_kapaksiz` (yalnız delik), `k_at_kapali` (benim eklediğim menteşe ve sürgüyle).
- **Yüz:** 375,745, en 112. Gözler 345,712 (en 25) ve 405,717 (en 22). Bakış neredeyse bize, hafif aşağı.
- **`k_kapak_acik`** (549,910, menteşe): `k_at_kapaksiz` üstüne `koy(..., sy=)`. sy=1 tam açık, .55 yarı açık; ikisine de baktım.
- **Delik köşeleri:** 499,922 / 600,900 / 604,989 / 497,1004. Kapalı atta sürgü 597,947.

## Ada, gemiler, çadırlar, ağaçlar

| Parça | Mil | Not |
|---|---|---|
| k_ada | 160,560 | Tenedos, direklerle |
| k_ada_kara | 160,560 | direksiz ada |
| k_gemi_1..4 | 48,486 · 168,482 · 246,485 · 306,482 | direk ve gövde, tek tek |
| k_direk | 170,484 | dört gemi bir arada |
| k_ufuk_yama | kendi yeri | direklerin arkasındaki deniz ve dağ |
| k_kiyi_agac / k_agac | 380,520 / 412,498 | kıyı ağaçları / tek ağaç |
| k_cadir_1, 2, 3 | 868,862 · 1010,850 · 1015,640 | mavi, turkuaz, zeytin |
| k_merdiven | 749,1404 | üst ucu 532,1003 |
| k_serit_tenedos / k_serit_troia | 95,222 / 705,38 | ad şeritleri |

**Gemileri oynatma sırası:** `k_ufuk_yama`, `k_gemi_1..4`, `k_ada_kara`, `k_kiyi_agac`. Yama konmazsa levhadaki direkler yerinde kalır.

## Kamera yerleri
Hepsini motorda çizip gördüm.

| Yer | kam | Not |
|---|---|---|
| Bütün levha, çerçeveli | 533,702,.74 | |
| Yalnız deniz (B→C başlangıcı) | 72,627,13.4 | dikey ek izleri seçiliyor, hızla geri çekil |
| Deniz ve kıyı | 131,648,7.8 | yakın deniz x 0-262, y 577-718 |
| Uzak deniz | 395,395,9 | |
| Tenedos ve direkler (C01) | 165,400,5.9 | direk tepeleri y 297-340 |
| Tenedos gece (K02) | 240,470,4.05 | `gece(F,.92)`, `isikla guc=.35`; gemileri +30, +44, +62, +76 kaydırdım |
| Kapı | 708,425,6 | karanlık açıklık x 684-757, y 372-482; **parmaklık yok, sahne çizecek** |
| Sur taşı (çentikler) | 880,395,13 | en boş yüz x 887-904, y 355-435 |
| Kapıdan inen yol | 715,640,4.6 | |
| Çadırlar | 890,700,5.5 | |
| Boş kumsal | 533,1000,1.85 | |
| Ön düzlük | 560,1225,3.1 | |
| Truvalılar | 680,560,4.4 | |
| At yüzü / kapak | 375,740,5.4 / 560,925,5 | |
| Askerler | 800,1090,3.6 | |

Altın çizgi için boş yerler: yol 640-800 x 500-780, orta düzlük 300-690 x 860-960, ön düzlük 350-1060 x 1190-1400, denizde 0-200 x 585-670. Yüzler z=7'de temiz; z=8 üstü yumuşar.

## Zayıf yerler
- **Tamamlanan gövdeler sade.** Baskıda gizli kalan etek, bacak ve gövdeleri ben çizdim. En çok `k_truvali_3`, `k_truvali_6`, `k_asker_3` ve `k_asker_6`'da belli; tek başına büyük gösterme.
- **Levha kenarında kesik olanlar:**
  - Atın ön toynakları ve `k_asker_4`'ün ayağı alttan kesik, yukarı taşıma.
  - `k_asker_8`, `k_cadir_2` ve `k_cadir_3` sağdan kesik, sola taşıma.
- **Eksikler:** `k_asker_7` parçasında levhadaki flamalı mızrak yok, `k_asker_8`'de el ve bacak yok.
- **Gemi gövdeleri** adanın ve ağaçların arkasında kalıyor; "çıkış" yalnız ayrılan direklerle okunuyor. Gemiyi yakın denize koymayı denemedim.
- **Kapak yarı açıkken** sol ucunda (487,900) küçük siyah bir kıymık kalıyor. Sağrıda tamamlanan tarama z>4'te fark edilir.
- **Simge:** `k_asker_4`'ün kılıcı merdivenle X kuruyor (baskıda da öyle). Topuzlu ince kule (998,110) minare gibi okunabilir. İkisinde de oyalanma.
- **`gozler`'i** yalnız `k_truvali_3`, `k_truvali_4` ve atta denedim. `ayna` hiç denenmedi.

## Yorum ve kaynak
- Yüzleri baskıyı izleyerek yeniden çizdim. `k_truvali_1`'in profili benim yorumum, baskıda ense görünüyor.
- Haç gibi okunan iki çizgiyi sildim: soldaki kulenin tepesinden geçen gök çizgisi ve başörtüsündeki T kıvrımı.
- Çizgi: Vergilius 1502, Heidelberg UB, Public Domain Mark. Gök, deniz, çiçek dokusu ve çerçeve: Cleveland 1974.40, CC0.

## Dosyalar
- **`boya.py boya 156v` ya da `temiz 156v` çalıştırma:** piramidin üstüne düz sürümü yazar. Bu levha `k_mine.py` ile boyandı.
- Ara `.npy` dosyalarımı ve önbellekleri sildim, piramitler duruyor. Yeniden boyama adımları `k_boya.py`'nin başında yazılı.
- Ortak dosyalara dokunmadım, commit yapmadım.


## 162v (ekip raporu)

162v seti bitti: 4 levha, 53 kesik, yılan motoru ve örnek sahneler yazıldı. Commit yapmadım. Baktığım kareler 540p durağan karelerdi; 1080p hızını ve akan görüntüyü (titreme) denetlemedim.

**SYNON şeridi:** 162v, 162v_z ve 162v_b'de yakından baktım. Bant da yazı da yok, yerinde çalı sürüyor. Priamos'un yanındaki genç (`y_genc`) profilden sola bakıyor, bize değil.

Klasör: `/tmp/claude-0/s/168265060195/scratchpad/truvawt/truva/film`. Çalışan örnek çağrılar: `y_ornek.py` (`deniz, yuz, sunak, dolan, laokoon, fisilti`). Deneme: `BOY=540 python y_ornek.py dolan 1.4 3 -o x.jpg`

## Levhalar
162v'ler 1069x1405 birim, hepsi 4x.
- **`162v`**: tam levha, yılanlı.
- **`162v_z`**: tarifteki zemin. Kalabalık, Priamos'un çevresi, sunak, alev ve boğa duruyor. Laokoon, oğullar, yılanlar, kadın, at, üç adam ve LOOCOON şeridi silindi.
- **`162v_b`**: hiç figür yok (kapıdaki iki küçük figür hariç), kapıdan aşağı altın yol iner. Yılan sahnesinin asıl zemini. PRIAMVS şeridi de yok.
- **`y_deniz`**: 800x450. Su düzeyinden çarşaf deniz, ufuk y=150, Tenedos x 430..690, su y 152..450. İmza an için.

**Kamera kuralı:** pencere levhanın dışına taşarsa motor en kaba düzeye düşer, zemin bulanır ve aynalanır. kam x ≥ 960/z ve ≤ 1069-960/z olmalı; y için 540/z.

**Yerler (162v_b):**
- Sunak: üstü y 456, x 138..298, tabanı y 556. Alev x 88..364, y 285..479.
- Deniz: x 0..470, y 236..515. Gemi (52,290).
- Kapı: ortası (708,410), eşik (708,505).
- `162v` ve `162v_z`'de şeritler: TROIA (938,42), PRIAMVS (775,495).

## Yılanlar (`yilan.py`)
Gövdenin kesiği yok: `yilan()` verdiğin noktalardan çizer, yani **bükme noktaları P'nin kendisidir** (baştan kuyruğa, dünya birimi). Başlar kesik; mil (0,0) boyun eklemi, 10 birim = boynun yarı eni, ölçek = en/10.
- **Yandan baş** (sağa bakar): `y_yilan_ust`, `y_yilan_cene`, `y_yilan_dil`. Göz (13.4,-3), burun ucu (43,1), çene menteşesi (7.5,6.2).
- **Önden baş:** `y_yilan_on_ust`, `y_yilan_on_cene`. Gözler (±6.8,-2.2), ağız (0,9).

```
import yilan as Y
Y.kabarti(K,x,y,kam,r=46,g=1,t=t)                          # suyun altından gelen tümsek; g→0 sönen halkalar
Y.yukselen(K,x,su_y,kam,t,en=21,yuk=0..1.2,agiz=.5,dil=1)  # imza an: dikine yükselir, bize bakar; baş suyun yuk*7*en üstünde
P,bat = Y.yuzen(YOL,h,L,A=30,dalga=190,t=t); Y.yilan(K,P,kam,t,en,bat=bat)   # kıvrımlar görünüp kaybolur
C,d = Y.sarma((x,ayak_y),(x,omuz_y),r=33,tur=2.2,faz=.15)  # figüre dolanan yol + derinlik
P,dd = Y.yol_uzerinde(YOL,h,L,D)                           # h büyüdükçe yılan ilerler
Y.yilan(K,P,kam,t,en,derin=dd,hangi='arka',ton=(.62,.62,.66)); koy(figür); Y.yilan(...,derin=dd,hangi='on')
Y.bas(...) / Y.bas_on(...)                                 # yalnız baş
```
- Renk `'yesil'` ya da `'mavi'`. Boyut için: oğullar sc .58 iken en 7.4, Laokoon sc .80 iken en 11.5.
- Yerdeki yolun son noktası sarmalın başladığı kenara dışarıdan varmalı, kenarı geçip geri dönmemeli; yoksa gövde kırılır.
- `h ≥ L` ile başla, yoksa kuyruk yolun gerisine düz uzar.

## Figürler
Mil ayakta. Yerleşik göz ve yüz noktası: `X+(gx-milx)*sc`, `Y+(gy-mily)*sc`; `ayna`'da x farkının işareti döner. Göz: (x, y, en).

| Parça | Mil | Bakış | Yüz merkezi, en | Gözler | Bükme noktaları |
|---|---|---|---|---|---|
| `y_laokoon` | 92,700 | bize | 78,483 en 38 | (72,478,9.4) (87,479,7.6) | boyun 78,520 · bel 95,575 · sağ omuz 120,520 · el 40,548 |
| `y_laokoon_bas`, `y_laokoon_govde` | 78,520 · 92,700 | | | | baş ayrı: gövde mili + (-14,-180)*sc |
| `y_ogul1_ayakta`, `y_ogul2_ayakta` (turkuaz, zeytin) | -4,582 | bize | -12,291 en 36 | (-23,286,9.4) (-8,286,9.4) | boyun -20,312 · bel -6,408 · dizler -21,532 ve 12,532 |
| `y_ogul1_govde`, `y_ogul2_govde` + `y_ogul1_kol`, `y_ogul2_kol` | -4,582 · kol 256,584 | | aynı | aynı | omuz: gövde mili + (24,-250)*sc, kol rot .23; el 272,660 |
| `y_ogul1` (yatan) | 244,590 | bize | 287,574 en 39 | (292,563) (292,578) | |
| `y_ogul2` (yüzükoyun) | 98,780 | yüzü yok | | | |
| `y_kadin` (kaçan) | 318,905 | sola, bize | 332,664 en 39 | (322,666,8.6) (341,661,10.4) | boyun 334,700 · bel 320,755 |
| `y_priamos` | 792,944 | bize | 803,618 en 46 | (795,611,11) (815,612,9) | boyun 802,690 |
| `y_genc` | 944,954 | sola | 928,644 en 34 | (926,637,11.5) | boyun 935,675 |
| `y_muhafiz` | 862,912 | sola | 888,617 en 31 | (888,609,10) | |
| `y_adam_1` | 845,1394 | sağa | 868,1013 en 34 | (865,1006,8.8) | boyun 850,1045 |
| `y_adam_2` | 980,1394 | arkadan | yok | | uzanan el 920,1047 |
| `y_at` | 520,1392 | bize | baş 435,750 | (417,724,18.5) (475,727,14) | boyun 400,860 |

**Kalabalık ve kaçanlar:** `y_seyirci_1..10`. Fısıldaşan yüzler `y_bas_N`: 14x büst, aynı koordinat, mil göğüste.

| N | Boy mili | Büst mili | Bakış | Yüz merkezi, en | Göz |
|---|---|---|---|---|---|
| 1 | 556,660 | 560,560 | sağa | 582,499 en 33 | (581,493,8.6) |
| 2 | 540,740 | 538,610 | sağa | 536,567 en 29 | (533,566,11) |
| 3 | 486,800 | 486,650 | sağa | 493,600 en 24 | (491,594,8.4) |
| 4 | 406,800 | yok | arkadan | yok | |
| 5 | 622,900 | 612,640 | sola | 590,572 en 26 | (588,563,8.8) |
| 6 | 545,926 | 548,690 | sağa | 562,631 en 30 | (561,626,9.6) |
| 7 | 674,800 | 668,610 | sola | 640,561 en 25 | (634,555,6.6) |
| 8 | 982,800 | 982,650 | öne, gözü solda | 982,610 en 37 | (975,598,11) (994,603,8.4) |
| 9 | 1022,840 | 1022,716 | sola, 3/4 | 1023,673 en 49 | (1025,656,13) (1005,670,6.6) |
| 10 | 1064,800 | 1064,656 | sola | 1049,610 en 31 | (1051,600,10.6) |

- Öteki büstler: `y_bas_11` (= adam_1, mil 846,1050), `y_bas_12` (= muhafız, 888,660), `y_bas_priamos` (802,690), `y_bas_kadin` (334,700).
- Fısıltı eşleri: sağa bakanlar 1, 2, 3, 6, 11; sola bakanlar 5, 7, 10, 12.

**Sunak ve ötekiler:**
- `y_sunak` (218,556), `y_alev` (212,452), `y_boga` (214,450).
- `y_sunak_bos` (218,456): kendi yerine `koy(K,'y_sunak_bos',None,None,kam)` ile konunca alev ve boğa kalkar, boş sunak ve deniz görünür. H05 için tek başına; H01'de üstüne `y_alev` ve `y_boga` koyup oynat.
- `y_el_uzanan` (1040,1046): sola uzanan el ve kol, 14x.
- `y_serit_laokoon` (25,329): baskıdaki yazımla LOOCOON.

## Zayıf yerler
- **Laokoon'un eteği sivri biter, ayağı yok.** Alt ucu kadraj dışında ya da halkaların arkasında kalsın.
- **Yüzüş dikey yolda bozulur:** kıvrımlar direk gibi durur. 162v'nin koyu da dar. Yüzüşü `y_deniz`'de ya da gerçek levhanın denizinde, yataya yakın yolla kur.
- Seyirci 1, 2, 3, 4, 7, 8, 9 ve 10'un ayağı yok, pelerin yere iner; koşuyu `kukla` ile salla. 5, 6, kadın, genç ve adamlar bacaklı.
- Büstlerin altı düz kesik, kadrajla ya da öndekiyle gizle.
- `y_adam_3` (1058,1300) levha kenarında yarım figür, yalnız yerinde ve `y_adam_2`'nin arkasında kullan.
- H05'teki "devrilmiş kap" yapılmadı.

## Uyarı ve kaynak
- **`boya.py boya 162v` ya da `temiz 162v` çalıştırmayın:** piramitleri ortak boyacıyla ezer.
- Yeniden üretim:
  - Tam levha: `y_mine.py kur162 162v`, sonra `boya 162v` (30/30 olana dek), sonra `bitir 162v`.
  - Zeminler: `y_zemin.py kur|boya|bitir z|b`.
  - Kesik: `y_parca.py AD`. `boya/162v.json`'u `y_bolge.py` üretir.
- Çizgi, Heidelberg nüshasıyla aynı kitabın Münih nüshasının birleşimi: Bayerische Staatsbibliothek bsb00001879, yaprak CLXIIv, Public Domain Mark 1.0, iki kat büyük tarama.
- Gök ve çiçekler gerçek levhadan (Cleveland 1974.40, CC0).
- `y_deniz`'in denizi ve adası bizim çizimimiz. CC0 yılan gravürleri kullanılmadı.
- Ara `.npy` dosyaları silindi. `y162/tam_E.npz` kalmalı, `y_parca.py` onu okur.

## 164v (ekip raporu)

164v ve figürsüz 164v_z bitti; kesikler ve oynatma işlevleri hazır. Kareleri tek tek gözle denetledim, ama hareketi video olarak izlemedim. Commit yok, ortak dosyalara dokunmadım.

**İki ek istek**
- **Kalça ve kapak:** Kalçayı bölen çizgi kalktı, gövde taramayla tek hacim. Kapak menteşeli, sürgülü ve köşeli; sağında bir parmak karanlık aralık var. Kasa köşeleri 403,909 / 451,901 / 453,971 / 405,987.
- **Haç okunan uçlar:** Taç, asa ve kule tepelerinde kalmadı.

## Levhalar (birim: baskı pikseli, 1055x1416)
- `levha('164v')`: herkes yerinde.
- `levha('164v_z')`: gedik, moloz, şehir, tapınak ve heykel kaldı. Borazancılar ile TROYA, PRVAMVS ve CASSANDRA şeritleri de silindi, yerleri tamamlandı.
- İkisinin çerçeveli hâli kuruldu: `cerceve.genis('164v', kam)`.
- **Kadraj levhadan taşarsa** motor en düşük düzeye düşer; görüntü bulanık ve aynalı olur. z en az 1,82 olsun, x 960/z ile 1055-960/z, y 540/z ile 1416-540/z arasında kalsın. Daha geniş plan için `genis` kullan.
- `s_A.py` artık kendiliğinden 164v'yi seçer; o sahneyi çalıştırıp bakmadım.

## İşlevler
`film/kass_oyna.py`:
- **Ortak yüz ayarı:** `bakis=(bx,by)`, -1..1, sağ ve aşağı +; `BIZ` izleyici, `None` baskıdaki bakış. `kirp` 0..1, `agiz` 0..1, `kas` 1..1,6.
- **`kisi(K, ad, kam, t, x, y, bakis, kirp, agiz, egil, bas_rot, ziplama, ayna, celenk)`**: canlı figür. `oyun.kisi` de çalışır ama yüzü oynatmaz.
- **`yuz(K, 'c_cocuk_4_bas', kam, bakis=BIZ)`**: 164v üstünde yakın planda yalnız yüzü oynatır.
- **`kalabalik(K, kam, t, sarki_=0..1, bakis, salla, haric, ayar={ad: {...}})`**: bütün çocuk kalabalığı, doğru sırayla (`SIRA`).
- **`sarki(t, no)`**: şarkı söyleyen ağız değeri.
- **`at_arabali(K, kam, t, dx, dy, yol, salla, bakis, kirp, bas, ac, gozler, celenk)`**: at, araba ve dönen tekerlekler. `at`, `araba`, `teker`, `kapak` ayrı da çağrılır.
  - `ac`: 0 kapalı, `AR` levhadaki aralık, 1 açık. Yarıdan sonra tahta iç yüz döner.
  - `gozler`: açıklıktaki gözler. `bas`: başın dönüşü, sınır ±.10.
  - Dönen `yer(x,y)` atın noktasını dünyaya çevirir.
- **`kassandra(K, x, y, boy, bakis, kirp, agiz, kas, bas, celenk, kam)`**: yakın portre.
- **`kassandra_yuru(K, kam, t, x, y, yon=-1, adim, itil, agiz, celenk=BOYUN_DIBI)`**: yürüyen boy.
- **`IP_UCLARI`**: ipin bağlanacağı noktalar. Oynayan ip için `oyun.ip`.

`film/tugla.py`: `gedik(K, kam, t, VURUS)`, `VURUS=[(an,(x,y)),..]`. Zemin 164v_z olmalı. Önce sağlam sur ve molozsuz toprak, sonra tuğla tuğla yıkım ve toz. Hazır dizi `VURUS_ORNEK`, denenen kadraj (650,575,3).

1080p süre, kare başına: kalabalık .37 sn, at ve araba .15, Kassandra .14, yürüyüş .08, gedik .37.

## Parçalar ve milleri
- **At:** `c_at` ve `c_at_govde` 330,1262 · `c_at_bas` 438,716 · `c_at_celenk` 476,636 · `c_at_kapak`, `c_at_kapak_ic`, `c_at_delik` 408.6,946
- **Araba:** `c_araba` 270,1322 · `c_teker_1` 321.5,1356.5 · `_2` 521.5,1169 · `_3` 62,1353. Tekerlek yüzleri tam daire, yanları `_yan`; hep `teker()` ile çiz.
- **İp ve çelenk:** `c_halat` 479,1046 (kısa parça) · `c_celenk_on` (boyna), `c_celenk_halka`, `c_celenk_dal` (mil 0,0; x,y ile koy)
- **Şeritler:** `c_serit_troya` 445,18 · `c_serit_priamos` 832,946 · `c_serit_kassandra` 738,1181
- **Kassandra:** `c_kassandra` 752,1398 · `_bas` 752.5,1056 · `_el` 748,1150 (şeridin üstüne)
- **Kral:** `c_priamos` 880,1392 · `_bas` 880,1064
- **Borazancılar:** `c_borazan_1` 418,236 · `c_borazan_2` 504,196. Göz ve kirpik oynar, ağız boruda.
- **Çocuk gövdeleri:** 1: 508,1124 · 2: 612,1046 · 3: 644,1048 · 4: 512,1040 · 5: 606,1032 · 6: 716,980 · 7: 506,1018 · 8: 598,920 · 9: 743,878 · 10: 546,856
- **Çocuk başları (`c_cocuk_N_bas`):** 1: 538,880 · 2: 621,886 · 3: 664,772 · 4: 514,780 · 5: 605,768 · 6: 701,700 · 7: 532,676 · 8: 616,650 · 9: 739,646 · 10: 543,594
- **Ötekiler:** `c_kalabalik_arka` 640,860 · `c_kalabalik_on` 718,834 · `c_sarayli_1..4` 814,1388 / 924,1378 / 996,1376 / 1040,1350 · `c_adam_1..3` 28,1316 / 122,1306 / 184,1296 · `c_heykel` 975,906 · `c_sur`, `c_dip`, `c_tugla_0..7`

## Yüzler (merkez x,y, genişlik | gözler | yön)
| Parça | Merkez, genişlik | Gözler (yakın, uzak) | Yön |
|---|---|---|---|
| Kassandra | 764.8,1035.2, 38 | 752.8,1026.6 · 771.2,1031.6 | 3/4 sağ |
| Kral | 866,1037, 47 | 865.6,1029.4 | yandan sol; ağzı sakalda, oynamaz |
| At | baş 411-492 x 633-760 | 451.2,692 · 477.4,685.6 | sağ, bize |
| cocuk_1 (öndeki oğlan) | 542.8,855.8, 33 | 540.5,851.2 · 554.2,859.2 | 3/4 sağ |
| cocuk_2 | 620.8,866.8, 42 | 617.3,860.6 · 633.2,866 | 3/4 sağ |
| cocuk_4 | 520.2,753, 46 | 513,747.8 · 532,753.6 | 3/4 sağ |
| cocuk_5 | 600.2,741.2, 38 | 602.4,732.2 | yandan sağ |
| cocuk_6 | 690.5,673.5, 42 | 697,671.6 · 682.2,665.8 | 3/4 sol |
| cocuk_7 (çelengi takan) | 540.8,644.5, 43 | 545.4,627.4 | yandan sağ |
| cocuk_9 (çelenkli oğlan) | 738,627.8, 44 | 747.6,630 · 733.6,620.6 | 3/4 sol |
| borazan_1 | 412.2,91.8, 23 | 407,93.4 · 415.8,90.4 | önden |
| borazan_2 | 499.5,77.2, 21 | 499.2,77.6 | yandan sağ |
| sarayli_1 / 3 | 822,1019, 56 / 982,1013, 45 | | sol / sağ |
| adam_1 / 2 | 44.5,1011, 54 / 122,1000, 46 | | sağ |

- 3, 8 ve 10 arkadan görünür, yüzleri yok.
- **cocuk_6 çocuk değil, başörtülü yaşlı kadın.** "En küçük çocuk" için cocuk_1 ya da cocuk_9 uygun.

## Kamera
Kapak (431,945,6-8), karanlık aralık x≈449 · at yüzü (455,700,6) · yüzler z 8-10 · Kassandra (764,1040,7-10), elleri (755,1150,9) · kral (870,1010,9) · borazancılar (470,140,4) · gedik (650,575,3) · tapınak (950,720,3).

## Zayıf yerler
- cocuk_1'in elleri ile cocuk_3'ün kolu baskıdan geldiği gibi; z 6 üstünde parmaklar karışık.
- Eklenen etekler baskıdan düzgün durur; boydan çocuklar için z 4'ü geçme.
- Şeritsiz Kassandra'nın eteğinde y≈1238'de ince bir ek izi var.
- Baskıda atın yüzü kızın koluyla örtülüydü. Yerine aynı kitabın 166r baskısındaki at başını taktım, gözünü ve burnunu boyadım.
- `c_sarayli_3`, `c_sarayli_4` ve `c_adam_1..3` kesiklerine mor zeminde ayrıca bakmadım, yalnız kurulmuş levhada küçük gördüm.
- Kulelerde dört gözlü küçük pencereler duruyor.
- Üç cansız gövde yalnız 164v'de, solda x 0-356, y 585-855; toprak renginde.

**Kaynak:** 164v ve 166r baskıları Heidelberg UB, Public Domain Mark; gök dokusu Cleveland 1974.40, CC0.

**Temizlik:** Ara `.npy` dosyalarını sildim. Yalnız `b164/gok2.npy` (1,3 MB) kaldı; bölge betiği kullanıyor. Kesik yenilemek için `python kass_kes.py AD`; eksik etiket kendiliğinden kurulur.

**Merkezin eki:** `s_A_halk.halk(K, kam, t, dx, bak, sarki, cek, ac, salla, ...)` bütün 164v kalabalığını, atı, itenleri, kralı ve Kassandra'yı tek çağrıda doğru sırayla çizer (yalnız kadraja girenleri); `aralik_goz(...)` kapağın aralığında tek göz. s_A.py bunları kullanıyor, örnek olarak bak: A ile I aynı atı ve aynı insanları gösterir, tutarlı olsunlar.


## Atın içi, ic2 (ekip raporu, malzeme turu)

**Atın içi: malzeme turu bitti (22:36). Kompozisyon, bakış ve zamanlama aynı. Kör izleyici denemesini tekrarlamadım, videoyu oynatarak izlemedim; kare ve şeritle baktım.**

Bakman için, hepsi `/tmp/claude-0/s/168265060195/scratchpad/truva/ic2_is/` içinde:
- `eskiyeni.jpg`: solda eski, sağda yeni
- `yan_portre.jpg`: por.jpg ile yan yana
- `son_dinle`, `son_ses`, `son_suclu`, `son_biz`, `son_yakin`, `son_kapak` (.jpg, yenilendi)

## Ne değişti
1. **Altın ve cam:** Zırh ve dizliklerin zemini benekli amber cam, miğferler benekli kobalt, turkuaz ve yeşil. Hacmi kısa altın tuğlalar veriyor: ışığa bakan yerde büyüyüp varak gibi birleşiyor, kenarda noktaya iniyor. Geniş parlama ve mavi kenar ışığı kalktı.
2. **Yüz:** Ak zemin, gölgede gri yıkama ve ince yatık tarama. Işık perdesi geçerken taramalar aralanıyor.
3. **Saç ve sakal:** Tel tel altın, gri ve ak çizgi, arada mercek biçimli koyu boşluk. "yarali"nın saçındaki açık mavi boşluk kapandı.
4. **Pigment tanesi** her yüzeyde var. Tahta kehribar benekli, altını seyrek.
5. **Renk:** Işık bal rengi, tendeki mavi azaldı.
6. **Yüz farkı:** Gözler kişiye göre %7-13 küçüldü (suçlu aynı). Kaş rengi ve kalınlığı ile göz altı kişiye göre değişiyor, kirpik yalnız gençlerde. asker tıraşsız, basli benli, yarali çökük yanaklı. Burun ve ağız çizgilerine dokunmadım.

## Dosyalar ve arayüz
- Kod: `/tmp/claude-0/s/168265060195/scratchpad/truvawt/truva/film/` içinde `ic2.py`, `ic2_yer.py`, `ic2_boya.py`, `ic2_yuz.py`, `ic2_giyim.py`, `ic2_zemin.py`. Malzeme: `../parca/i2_*` (66 MB).
- `ic()` arayüzü `ic.ic` ile aynı, ekleri `kapak` ve `disari`. Köşeler, kılıcın düştüğü yer ve adlar `ic2.py`'nin başında.

## Denetim
- **Hız:** Aynı yükte eskiyle aynı.

| İşlemci süresi (1080p) | Eski | Yeni |
|---|---|---|
| z=1, duran kamera | 0,53-0,71 sn | 0,63-0,66 sn |
| z=1, kayan kamera | 0,69-0,81 sn | 0,76-0,77 sn |
| z=2,2, kayan kamera | 1,08-1,13 sn | 1,08 sn |

  Makine doluyken z=2,2'de kayan kamera bir kez 1,27 sn ölçüldü, yani 1,2 sınırını aştı.
- Aynı kare iki kez birebir aynı çıkıyor. 540 ve 1080 aynı görünüyor. Yavaş kamerada art arda altı karede desen titremiyor.
- **Dalış** (960, 806), z 26'ya kadar: boş ya da kırık yer yok, bulanıklıkla da ışıkta bitiyor (`dalis.jpg`, `dalis_bul.jpg`).
- **N** (`sN.jpg`): kapak 0→1 gece temiz. Açık kapaktan dışarı dalacaksan `pala=False` ver, yoksa kılıç ağzın önünde kalıyor.
- **I** (`sI.jpg`): sahne dosyasını bulamadım, dört duruşu kendim kurdum, temiz. z=2,4'te kamera x'i 1580'i geçmesin, sağda duvar aynalanıyor.

## Senin yapman gerekenler
- **`truva/parca/` git'te izlenmiyor**, ortam silinirse malzeme gider. Koddan yeniden kurmak bu yükte yaklaşık 10-15 dakika.
- **22:09-22:31 arasında ic2 ile alınan kareler yenilenmeli:** o sırada malzeme ve ışık kodu değişiyordu, karışık çıkmış olabilir.
- D sahnesi kendi eski kopyasını (`sahne_D/ic2_eski`) kullanıyor, etkilenmedi. Eski malzemenin yedeği `ic2_is/yedek`.

## Hâlâ zayıf
- Gözlerin hepsi aynı kalıptan. genc ile basli birbirine en yakın iki yüz.
- z=2 üstünde parmaklar biraz sosis gibi, suçlunun bukleleri halat gibi okunabiliyor.
- Göğüs zırhında orta ışıkta tuğla deseni hasır örgüyü andırabilir.
- En dıştaki iki yüz (usta, reis) telefonda loş.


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

